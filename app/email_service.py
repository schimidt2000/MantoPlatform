"""Serviço de email da Plataforma Manto.

Usa Flask-Mail com Gmail Workspace (SMTP).
Configure as variáveis MAIL_PASSWORD (App Password) e PORTAL_URL no .env.
"""
from __future__ import annotations

import logging
import re
import smtplib
import threading
from html import escape
from zoneinfo import ZoneInfo

import flask_mail
from flask import current_app
from flask_mail import Mail, Message

from app.config import PLATFORM_BASE_URL, host_e_local
from app.constants import DEPARTURE_DEFAULT_LOCATION
from app.money import format_brl

log = logging.getLogger(__name__)
mail = Mail()

#: Prazo da conversa com o SMTP (feature 310, FR-016). O flask-mail 0.10 abre `smtplib.SMTP` sem
#: timeout: um servidor de e-mail parado prendia para sempre quem esperava o envio — na loja, a
#: thread do aviso de pagamento e o retorno do checkout, com a família olhando a tela.
SMTP_TIMEOUT_S = 20


class _ConexaoComPrazo(flask_mail.Connection):
    def configure_host(self):  # noqa: ANN201 — mesma assinatura do flask-mail
        state = self.mail
        if state.use_ssl:
            host = smtplib.SMTP_SSL(state.server, state.port, timeout=SMTP_TIMEOUT_S)
        else:
            host = smtplib.SMTP(state.server, state.port, timeout=SMTP_TIMEOUT_S)
        host.set_debuglevel(int(state.debug))
        if state.use_tls:
            host.starttls()
        if state.username and state.password:
            host.login(state.username, state.password)
        return host


# `Mail.connect()` instancia `Connection` pelo nome do módulo do flask-mail: trocar o nome lá é o
# que faz TODO envio (não só o da loja) ter prazo.
flask_mail.Connection = _ConexaoComPrazo

_TZ = ZoneInfo("America/Sao_Paulo")


def send_async(fn, *args) -> None:
    """Dispara fn(*args) em background thread com app context. Não bloqueia o request.

    Objetos SQLAlchemy são convertidos em (classe, pk) antes da thread iniciar e
    recarregados com sessão limpa dentro da thread, evitando acesso concorrente
    à sessão da thread principal (erro InvalidRequestError em gthread workers).
    """
    from sqlalchemy import inspect as sa_inspect

    from app import db

    app = current_app._get_current_object()

    def _pack(arg):
        if isinstance(arg, db.Model):
            identity = sa_inspect(arg).identity  # tuple de PKs — não expira após commit
            return ("orm", type(arg), identity)
        if isinstance(arg, list):
            return ("list", [_pack(item) for item in arg])
        return ("val", arg)

    def _unpack(packed):
        if packed[0] == "orm":
            _, cls, pk = packed
            return cls.query.get(pk[0] if len(pk) == 1 else pk)
        if packed[0] == "list":
            return [_unpack(item) for item in packed[1]]
        return packed[1]  # "val"

    packed = [_pack(a) for a in args]

    def _run():
        with app.app_context():
            try:
                fn(*[_unpack(p) for p in packed])
            except Exception:
                log.exception("Erro ao enviar email em background: %s", fn.__name__)

    threading.Thread(target=_run, daemon=True).start()


def _sender():
    name  = current_app.config.get("MAIL_DEFAULT_SENDER_NAME", "Manto Produções")
    email = current_app.config.get("MAIL_USERNAME", "")
    return (name, email)


def _portal_url() -> str:
    """Base do Portal do Artista para os links dos e-mails.

    O saneamento mora em `app.config._url_para_fora` (hotfix 269b): o que chega aqui já é um
    endereço público, mesmo que a variável de ambiente do serviço esteja errada.
    """
    return current_app.config.get("PORTAL_URL", "").rstrip("/")


#: Qualquer URL absoluta no corpo; o host é julgado por `config.host_e_local` (269c).
_RX_URL_ABSOLUTA = re.compile(r"https?://(\[[^\]]+\]|[^/\s\"\'>:]+)(?::\d+)?", re.IGNORECASE)


def _link_local_no_corpo(*textos: str) -> str | None:
    """Primeiro link local encontrado no corpo do e-mail, ou ``None``.

    Segunda linha de defesa do hotfix 269b: a config já saneia as bases conhecidas, mas um
    caminho novo pode montar URL de outro jeito (`url_for(_external=True)`, host do request,
    string colada à mão). E-mail com link local é inútil para quem recebe — e ainda revela o
    endereço interno de quem enviou —, então não sai.

    O julgamento do host é o **mesmo** da config (`host_e_local`), inclusive faixas privadas: na
    269b esta lista era mais curta e deixava passar `http://192.168.0.14:5000` (269c).
    """
    for texto in textos:
        for achado in _RX_URL_ABSOLUTA.finditer(texto or ""):
            if host_e_local(achado.group(1)):
                return achado.group(0)
    return None


def _bloqueia_link_local(to: str, subject: str, *corpos: str) -> bool:
    """`True` (e registra o motivo) quando este e-mail não pode sair por carregar link local.

    Vale para **todo** e-mail que vai para fora, inclusive os que montam a `Message` por conta
    própria para anexar arquivo — `send_quote_email` fazia isso e escapava da trava (269c).
    """
    link_local = _link_local_no_corpo(*corpos)
    if not link_local or current_app.config.get("MAIL_ALLOW_LOCAL_SEND"):
        return False
    log.error(
        "Email BARRADO para %s (%s): o corpo carrega o link local %s. "
        "Confira PORTAL_URL/PUBLIC_BASE_URL no ambiente deste serviço.",
        to, subject, link_local,
    )
    return True


# ── HTML email base ────────────────────────────────────────────────────────────

#: Cores do e-mail padrão da plataforma (roxo Manto) — o que todo e-mail usa quando não pede tema.
_TEMA_PADRAO = {
    "fundo": "#f0eff6",
    "cabecalho": "#2d1f6e",
    "marca": "#ffffff",
    "submarca": "rgba(255,255,255,0.55)",
    "enfeite": "",
    "botao": "#2d1f6e",
    "botao_texto": "#ffffff",
    "botao_borda": "#2d1f6e",
}

#: Tema da Loja de Interações Virtuais na estação atual (feature 304: Natal) — o mesmo verde,
#: vermelho e dourado da loja (`alo.*` em `frontend/apps/public/tailwind.config.ts`). Trocar de
#: estação é trocar estes valores junto com a paleta e a copy da loja.
TEMA_LOJA_VIRTUAL = {
    "fundo": "#0c2219",
    "cabecalho": "#143728",
    "marca": "#e6c47e",
    "submarca": "#c9bfa5",
    "enfeite": "✦",
    "botao": "#8f1d24",
    "botao_texto": "#fbf3e4",
    "botao_borda": "#e6c47e",
}


def _html_wrap(content_html: str, preheader: str = "", tema: dict | None = None) -> str:
    """Envolve o conteúdo em um template HTML de email responsivo.

    ``tema`` troca só as cores da moldura (fundo, cabeçalho); o corpo continua branco em qualquer
    tema, porque cliente de e-mail com modo escuro forçado estraga texto claro sobre fundo escuro.
    """
    t = tema or _TEMA_PADRAO
    enfeite = (
        f'<div style="font-size:12px;color:{t["marca"]};margin-top:10px;letter-spacing:.6em;">'
        f'{t["enfeite"]}</div>'
        if t["enfeite"]
        else ""
    )
    return f"""<!DOCTYPE html>
<html lang="pt-br">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Manto Produções</title>
  <!--[if mso]><style>* {{font-family: Arial, sans-serif !important;}}</style><![endif]-->
</head>
<body style="margin:0;padding:0;background:{t["fundo"]};font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Arial,sans-serif;">
  {f'<div style="display:none;max-height:0;overflow:hidden;color:{t["fundo"]};">{preheader}</div>' if preheader else ''}
  <table width="100%" cellpadding="0" cellspacing="0" style="background:{t["fundo"]};padding:32px 16px;">
    <tr><td align="center">
      <table width="100%" cellpadding="0" cellspacing="0" style="max-width:540px;">

        <!-- HEADER -->
        <tr>
          <td style="background:{t["cabecalho"]};border-radius:12px 12px 0 0;padding:28px 32px;text-align:center;">
            <div style="font-size:28px;font-weight:900;color:{t["marca"]};letter-spacing:-1px;line-height:1;">Manto</div>
            <div style="font-size:11px;font-weight:600;color:{t["submarca"]};letter-spacing:.15em;text-transform:uppercase;margin-top:4px;">Produções</div>{enfeite}
          </td>
        </tr>

        <!-- BODY -->
        <tr>
          <td style="background:#ffffff;padding:32px;border-radius:0 0 12px 12px;">
            {content_html}
            <div style="margin-top:28px;padding-top:20px;border-top:1px solid #eeecf8;font-size:12px;color:#aaa;text-align:center;line-height:1.6;">
              Este e-mail foi enviado automaticamente pela plataforma Manto Produções.<br>
              Em caso de dúvidas, fale com nossa equipe.
            </div>
          </td>
        </tr>

      </table>
    </td></tr>
  </table>
</body>
</html>"""


def _info_row(label: str, value: str) -> str:
    return (
        f'<tr>'
        f'<td style="padding:5px 0;font-size:13px;color:#888;white-space:nowrap;padding-right:12px;">{label}</td>'
        f'<td style="padding:5px 0;font-size:13px;color:#1a1a2e;font-weight:600;">{value}</td>'
        f'</tr>'
    )


def _btn(text: str, url: str, tema: dict | None = None) -> str:
    t = tema or _TEMA_PADRAO
    # A borda só aparece quando difere do fundo do botão (no padrão as duas são o mesmo roxo).
    borda = (
        f'border:1px solid {t["botao_borda"]};' if t["botao_borda"] != t["botao"] else ""
    )
    return (
        f'<div style="text-align:center;margin:24px 0 8px;">'
        f'<a href="{url}" style="display:inline-block;background:{t["botao"]};color:{t["botao_texto"]};'
        f'{borda}text-decoration:none;padding:13px 32px;border-radius:8px;font-weight:700;'
        f'font-size:14px;letter-spacing:.02em;">{text}</a>'
        f'</div>'
    )


def _greeting(first_name: str) -> str:
    return f'<p style="font-size:18px;font-weight:700;color:#1a1a2e;margin:0 0 12px;">Olá, {first_name}!</p>'


def _paragraph(text: str) -> str:
    return f'<p style="font-size:14px;color:#555;line-height:1.7;margin:0 0 16px;">{text}</p>'


def _info_box(rows_html: str) -> str:
    return (
        f'<table cellpadding="0" cellspacing="0" style="width:100%;background:#f7f6fb;'
        f'border-left:3px solid #2d1f6e;border-radius:0 8px 8px 0;padding:14px 16px;margin:16px 0;">'
        f'{rows_html}</table>'
    )


def _alert_box(content_html: str, color: str = "#fffbea", border: str = "#f0d060", text: str = "#7a5800") -> str:
    return (
        f'<div style="background:{color};border:1px solid {border};border-radius:8px;'
        f'padding:14px 16px;margin:16px 0;font-size:13px;color:{text};line-height:1.6;">'
        f'{content_html}</div>'
    )


# ── Email de convite ───────────────────────────────────────────────────────────

def send_invite_email(role) -> bool:
    talent = role.talent
    if not talent or not talent.email_contact:
        return False

    event = role.event
    first_name = (talent.artistic_name or talent.full_name or "").split()[0]
    start_str = (
        event.start_at.strftime("%d/%m/%Y às %H:%M")
        if event.start_at else "a confirmar"
    )
    portal_url = _portal_url()

    # Import local: `app.calendar.event_ops` importa ESTE módulo no topo (send_async e os e-mails
    # de alteração), então importá-lo aqui em cima fecharia o ciclo. A tradução mora lá de
    # propósito, colada à função que CODIFICA o mesmo valor (feature 302).
    from app.calendar.event_ops import makeup_location_label

    rows = _info_row("Evento", event.title)
    # 40% das escalações são cargo (Coordenador, Técnico de Som, Maquiador, Foto/Vídeo,
    # Transporte) e o e-mail chamava todas de "Personagem" — e o e-mail é o PRIMEIRO contato do
    # artista com a escalação, antes do portal (feature 302).
    rows += _info_row(
        "Função" if role.role_type == "extra" else "Personagem", role.character_name
    )
    rows += _info_row("Data", start_str)
    if event.location:
        rows += _info_row("Local", event.location)
    # Logística (só inclui o que estiver definido — sem linhas vazias)
    if event.departure_time:
        saida = f"{event.departure_time} — {event.departure_location or DEPARTURE_DEFAULT_LOCATION}"
        rows += _info_row("Saída", saida)
    if event.makeup_time:
        maq = event.makeup_time
        # Sem a tradução, o artista recebia literalmente "Maquiagem: 14:00 — manto".
        local_maq = makeup_location_label(event.makeup_location)
        if local_maq:
            maq += f" — {local_maq}"
        rows += _info_row("Maquiagem", maq)
    if role.valor_fechado_pessoa_id:
        # Feature 401: quem combinou um valor fechado nunca vê a parte de cada evento.
        from app.financeiro.valor_fechado_ops import frase_do_convite

        fechado = frase_do_convite(role)
        if fechado:
            rows += _info_row("Valor fechado", fechado)
    elif role.cache_value:
        cache_str = f"R$ {role.cache_value:,.0f}"
        if role.travel_cache:
            cache_str += f" + R$ {role.travel_cache:,.0f} transporte"
        rows += _info_row("Cachê", cache_str)

    content = (
        _greeting(first_name)
        + _paragraph("Você foi selecionado(a) para um novo evento! Acesse o portal para ver todos os detalhes e confirmar sua participação.")
        + _info_box(rows)
        + _btn("Acessar portal e confirmar →", f"{portal_url}/")
        + _paragraph(f'Se o botão não funcionar, copie e cole: <a href="{portal_url}/" style="color:#2d1f6e;">{portal_url}</a>')
    )

    return _send(
        to=talent.email_contact,
        subject=f"🎭 Novo convite: {event.title}",
        html=_html_wrap(content, preheader=f"Você foi selecionado(a) para {event.title} — acesse o portal para confirmar."),
    )


# ── Email de lembrete de confirmação ──────────────────────────────────────────

def send_invite_reminder_email(talent, roles) -> bool:
    """Cobra a confirmação de convites que o talento recebeu e não respondeu (feature 231).

    **Um e-mail por pessoa**, listando todos os eventos dela sem resposta — nunca um e-mail por
    evento. Quem tem três convites pendentes recebe uma mensagem com os três; a regra que decide
    quem entra e quando mora em `app/calendar/invite_reminders.py`.

    Args:
        talent: Talento que vai receber (precisa ter `email_contact`).
        roles: Cargos dele sem confirmação, já filtrados pela regra e ordenados por data.

    Returns:
        `True` se o e-mail saiu.
    """
    if not talent or not talent.email_contact or not roles:
        return False

    first_name = (talent.artistic_name or talent.full_name or "").split()[0]
    portal_url = _portal_url()
    um_evento = len(roles) == 1

    linhas = ""
    for role in roles:
        event = role.event
        quando = event.start_at.strftime("%d/%m às %H:%M") if event and event.start_at else "data a confirmar"
        titulo = event.title if event else "—"
        linhas += _info_row(quando, f"{titulo} — {role.character_name or 'sem personagem'}")

    chamada = (
        "Falta a sua confirmação neste evento:"
        if um_evento
        else f"Faltam as suas confirmações nestes {len(roles)} eventos:"
    )
    content = (
        _greeting(first_name)
        + _paragraph(chamada)
        + _info_box(linhas)
        + _paragraph(
            "Confirmar é rápido: entre no portal, abra <strong>Convites</strong> e responda "
            "<strong>Aceitar</strong> ou <strong>Recusar</strong>. Se não puder ir, recusar também "
            "ajuda — é assim que a produção consegue chamar outra pessoa a tempo."
        )
        + _btn("Confirmar no portal →", f"{portal_url}/")
        + _paragraph(
            f'Se o botão não funcionar, copie e cole: <a href="{portal_url}/" style="color:#2d1f6e;">{portal_url}</a>'
        )
    )

    # Título de evento aqui chega com 140 caracteres ("TURMA DO PETER RABBIT - GORRO VERDE +
    # TURMA DO PETER RABBIT - BLUSA AZUL + ..."), e o cliente de e-mail corta o assunto por volta
    # de 60 — sem o corte, o que sobra na caixa de entrada é o nome do personagem no meio da
    # frase, e não o pedido.
    if um_evento and roles[0].event:
        titulo = roles[0].event.title or ""
        curto = titulo if len(titulo) <= 42 else titulo[:41].rstrip() + "…"
        assunto = f"Confirme sua presença: {curto}"
    else:
        assunto = f"Confirme sua presença em {len(roles)} eventos"
    return _send(
        to=talent.email_contact,
        subject=f"🙋 {assunto}",
        html=_html_wrap(
            content,
            preheader="Sua confirmação ainda não chegou — responda pelo portal.",
        ),
    )


# ── Email de remoção de elenco ────────────────────────────────────────────────

def send_removal_email(talent, event, character_name: str) -> bool:
    if not talent or not talent.email_contact:
        return False

    first_name = (talent.artistic_name or talent.full_name or "").split()[0]
    start_str = (
        event.start_at.strftime("%d/%m/%Y")
        if event.start_at else "a confirmar"
    )

    rows = _info_row("Evento", event.title)
    rows += _info_row("Personagem", character_name)
    rows += _info_row("Data", start_str)

    content = (
        _greeting(first_name)
        + _alert_box(
            "<strong>Sua participação neste evento foi cancelada.</strong><br>"
            "Se isso for inesperado, entre em contato com a equipe da Manto.",
            color="#fff5f5", border="#fca5a5", text="#7f1d1d",
        )
        + _info_box(rows)
        + _paragraph("Em caso de dúvidas, fale diretamente com nossa equipe de casting.")
    )

    return _send(
        to=talent.email_contact,
        subject=f"Atualização de elenco — {event.title}",
        html=_html_wrap(content, preheader=f"Sua participação em {event.title} foi cancelada."),
    )


# ── Email de cobrança de material (feature 399) ───────────────────────────────

def send_cobranca_material_email(talent, cobranca) -> bool:
    """Avisa a pessoa de que uma cobrança de material foi aprovada em nome dela.

    Sai uma vez, na aprovação (ou no registro feito por Superadmin). Diz o que foi, quanto é e
    como será quitada; o saldo e os descontos ficam no Portal. O desconto não espera a leitura.
    """
    if not talent or not cobranca or not talent.email_contact:
        return False

    first_name = (talent.artistic_name or talent.full_name or "").split()[0]
    if cobranca.forma == "pagamento_direto":
        como = "Pagamento direto à Manto (Pix)"
    elif cobranca.valor_por_cache is None:
        como = "Desconto nos seus próximos cachês, até quitar"
    else:
        como = (
            f"Desconto de {format_brl(cobranca.valor_por_cache, prefix=True)} em cada um dos seus "
            "próximos cachês, até quitar"
        )

    rows = _info_row("Material", escape(cobranca.material or ""))
    rows += _info_row("O que houve", "Perdido" if cobranca.tipo == "perdido" else "Danificado")
    if cobranca.evento_titulo:
        quando = f" · {cobranca.evento_data:%d/%m/%Y}" if cobranca.evento_data else ""
        rows += _info_row("Evento", escape(cobranca.evento_titulo) + quando)
    rows += _info_row("Valor", format_brl(cobranca.valor, prefix=True))
    rows += _info_row("Como será quitada", como)

    content = (
        _greeting(escape(first_name))
        + _paragraph(
            "Registramos uma cobrança referente a um material da Manto que estava sob a sua "
            "responsabilidade."
        )
        + _info_box(rows)
        + _paragraph(
            "No portal você acompanha quanto já foi quitado e quanto falta. Se algo não estiver "
            "certo, fale com a nossa equipe antes do próximo pagamento."
        )
        + _btn("Ver no portal →", f"{_portal_url()}/cobrancas")
    )

    return _send(
        to=talent.email_contact,
        subject=f"Cobrança de material — {cobranca.material}",
        html=_html_wrap(
            content, preheader=f"Cobrança de {format_brl(cobranca.valor, prefix=True)} registrada."
        ),
    )


# ── Email de alteração de evento ──────────────────────────────────────────────

def send_event_changed_email(role, changes: list[str]) -> bool:
    talent = role.talent
    if not talent or not talent.email_contact:
        return False

    event = role.event
    first_name = (talent.artistic_name or talent.full_name or "").split()[0]
    start_str = (
        event.start_at.strftime("%d/%m/%Y às %H:%M")
        if event.start_at else "a confirmar"
    )
    portal_url = _portal_url()

    changes_html = "".join(f'<div style="margin-bottom:4px;">• {c}</div>' for c in changes)

    content = (
        _greeting(first_name)
        + _paragraph(f'O evento <strong>{event.title}</strong> ({start_str}) teve alterações importantes:')
        + _alert_box(changes_html)
        + _paragraph("Acesse o portal para ver todas as informações atualizadas e clique em <strong>Ciente</strong> para confirmar que você viu as mudanças.")
        + _btn("Ver detalhes no portal →", f"{portal_url}/")
    )

    return _send(
        to=talent.email_contact,
        subject=f"⚠️ Alteração no evento: {event.title}",
        html=_html_wrap(content, preheader=f"O evento {event.title} foi atualizado — verifique as mudanças."),
    )


# ── Email de anúncio do portal (envio em massa) ───────────────────────────────

def send_portal_announcement_email(talent) -> bool:
    """Anuncia o portal para um talento. Retorna True se enviado."""
    if not talent or not talent.email_contact:
        return False

    portal_url = _portal_url()
    login_url  = f"{portal_url}/" if portal_url else "#"
    first_name = (talent.artistic_name or talent.full_name or "").split()[0]

    bullets = "".join([
        '<div style="display:flex;gap:10px;margin-bottom:10px;align-items:flex-start;">'
        f'<span style="font-size:18px;line-height:1.3;">{icon}</span>'
        f'<div><div style="font-weight:700;font-size:14px;color:#1a1a2e;">{title}</div>'
        f'<div style="font-size:13px;color:#666;margin-top:2px;">{desc}</div></div></div>'
        for icon, title, desc in [
            ("📅", "Seus próximos eventos", "Veja datas, horários, locais e instruções de cada evento em que você estará."),
            ("💰", "Cachê e pagamentos", "Acompanhe o valor do seu cachê e se o pagamento já foi processado."),
            ("✅", "Confirme sua presença", "Receba convites e confirme ou recuse diretamente pelo portal."),
            ("📋", "Histórico completo", "Consulte todos os eventos que você já realizou com a Manto."),
        ]
    ])

    content = (
        _greeting(first_name)
        + _paragraph(
            "A <strong>Manto Produções</strong> lançou o seu portal exclusivo — um espaço pensado para você "
            "acompanhar tudo sobre o seu trabalho conosco de qualquer lugar, pelo celular, computador ou tablet."
        )
        + f'<div style="margin:20px 0;">{bullets}</div>'
        + _paragraph(
            'O acesso é feito com o seu <strong>CPF</strong> e uma senha que você cria no '
            'primeiro acesso. É rápido e seguro.'
        )
        + _btn("Acessar o portal agora →", login_url)
        + _paragraph(
            # O texto sai da MESMA variável do href: escrito à mão, ele dizia o endereço certo
            # enquanto o link levava para o localhost (269c).
            f'Ou copie o endereço: <a href="{login_url}" style="color:#2d1f6e;">{login_url}</a>'
        )
        + _alert_box(
            "Em caso de dúvidas para acessar, responda este e-mail ou fale com nossa equipe — vamos te ajudar.",
            color="#f0f9ff", border="#bae6fd", text="#0c4a6e",
        )
    )

    return _send(
        to=talent.email_contact,
        subject="Conheça o seu portal exclusivo — Manto Produções",
        html=_html_wrap(
            content,
            preheader="Acompanhe eventos, cachês e pagamentos de qualquer lugar com internet.",
        ),
    )


# ── Email de alerta para equipe de ENSAIO ────────────────────────────────────

def send_ensaio_alert_email(event, users: list) -> int:
    """Notifica usuários ENSAIO sobre evento que precisa de ensaio (email interno)."""
    if not users:
        return 0

    start_str = (
        event.start_at.strftime("%d/%m/%Y às %H:%M")
        if event.start_at else "a confirmar"
    )
    # Este e-mail é INTERNO: quem recebe abre o evento na plataforma, não no Portal do Artista
    # (até a 269c o botão mandava o staff para o portal — herança de copiar o e-mail do convite).
    base_plataforma = (current_app.config.get("PUBLIC_BASE_URL") or PLATFORM_BASE_URL).rstrip("/")
    evento_url = f"{base_plataforma}/events/{event.id}"

    rows = _info_row("Evento", event.title)
    rows += _info_row("Data", start_str)
    if event.location:
        rows += _info_row("Local", event.location)

    sent = 0
    for user in users:
        if not user.email:
            continue
        first_name = user.name.split()[0]
        content = (
            _greeting(first_name)
            + _paragraph("Um evento marcado como <strong>PRECISA DE ENSAIO</strong> entrou na agenda:")
            + _info_box(rows)
            + _alert_box(
                "Você é responsável por agendar o ensaio. Abra o evento na plataforma e clique em "
                "<strong>Criar ensaio</strong>.",
                color="#f0f9ff", border="#bae6fd", text="#0c4a6e",
            )
            + _btn("Abrir o evento na plataforma →", evento_url)
        )
        html = _html_wrap(content, preheader=f"{event.title} precisa de ensaio — agende pela plataforma.")
        if _send(to=user.email, subject=f"[Ensaio necessário] {event.title}", html=html):
            sent += 1
    return sent


# ── Email de reset de senha ────────────────────────────────────────────────────

def send_password_reset_email(talent, reset_url: str) -> bool:
    if not talent.email_contact:
        return False

    first_name = (talent.artistic_name or talent.full_name or "").split()[0]

    content = (
        _greeting(first_name)
        + _paragraph("Recebemos uma solicitação para redefinir sua senha no portal da Manto Produções.")
        + _btn("Criar nova senha →", reset_url)
        + _paragraph(f'Se o botão não funcionar, copie e cole: <a href="{reset_url}" style="color:#2d1f6e;">{reset_url}</a>')
        + _alert_box(
            "Este link é válido por <strong>1 hora</strong>. Se você não solicitou a redefinição, ignore este e-mail — sua senha não será alterada.",
            color="#f0f9ff", border="#bae6fd", text="#0c4a6e",
        )
    )

    return _send(
        to=talent.email_contact,
        subject="🔐 Redefinição de senha — Portal Manto",
        html=_html_wrap(content, preheader="Clique para criar uma nova senha no portal Manto."),
    )


# ── Reenvio de fotos perdidas na migração (feature 293) ───────────────────────

def send_foto_pendente_email(talent, *, faltas: list[str], acao_url: str, validade_dias: int) -> bool:
    """Pede ao artista que reenvie pelo portal os arquivos perdidos na migração de agosto.

    O tom é deliberado: a mensagem **assume a causa** ("na mudança do nosso servidor alguns
    arquivos se perderam") em vez de pedir uma "atualização cadastral". A campanha de 28/08/2026
    usou o segundo tom, saiu em texto puro, sem botão e com um link de senha que valia uma hora —
    e nenhuma das 42 pessoas respondeu. Aqui o e-mail diz o que faltou **daquela pessoa**, tem um
    botão só, e o link já leva à tela de envio depois de criar a senha.

    Args:
        talent: Dono da conta.
        faltas: Rótulos em pt-BR do que sumiu (vêm de `midia_ops.ARQUIVOS_DO_TALENTO`).
        acao_url: Link pronto — de redefinição, com `?destino=/fotos-documentos`.
        validade_dias: Validade real do link, para o texto nunca mentir sobre o prazo.

    Returns:
        `True` se a mensagem saiu.
    """
    if not talent.email_contact:
        return False

    first_name = (talent.artistic_name or talent.full_name or "").split()[0]
    itens = "".join(f'<li style="margin:2px 0;">{falta}</li>' for falta in faltas)
    # Import local: `portal_links` é a fonte única da base do portal, e nunca `url_for(_external)`
    # (ver o cabeçalho daquele módulo — o host vem do request e é escolhível pelo atacante).
    from app.talent_portal.portal_links import portal_base_url

    base = portal_base_url()

    content = (
        _greeting(first_name)
        + _paragraph(
            "Na mudança do nosso servidor, em agosto, alguns arquivos do seu cadastro se "
            "perderam. <strong>Tudo o que você preencheu continua salvo</strong> — só os "
            "arquivos abaixo precisam ser reenviados."
        )
        + _info_box(
            '<tr><td style="padding:2px 0;font-size:13px;color:#1a1a2e;">'
            f'<strong>O que falta no seu cadastro:</strong><ul style="margin:8px 0 0;'
            f'padding-left:18px;color:#555;">{itens}</ul></td></tr>'
        )
        + _paragraph(
            "É rápido: o botão abaixo abre o portal, você cria sua senha e vai direto para a tela "
            "de envio das fotos."
        )
        + _btn("Enviar minhas fotos →", acao_url)
        + _paragraph(
            f'Se o botão não funcionar, copie e cole: <a href="{acao_url}" style="color:#2d1f6e;">{acao_url}</a>'
        )
        + _alert_box(
            f"Este link vale por <strong>{validade_dias} dias</strong>. Se ele expirar, entre em "
            f'<a href="{base}" style="color:#0c4a6e;">{base}</a> e toque em '
            "<strong>Esqueci minha senha</strong> para receber um novo.",
            color="#f0f9ff", border="#bae6fd", text="#0c4a6e",
        )
    )

    return _send(
        to=talent.email_contact,
        subject="📸 Faltam arquivos no seu cadastro da Manto",
        html=_html_wrap(
            content,
            preheader="Alguns arquivos do seu cadastro se perderam na mudança de servidor.",
        ),
    )


# ── Aviso do prazo de pagamento (feature 311) ─────────────────────────────────

_MESES = (
    "janeiro", "fevereiro", "março", "abril", "maio", "junho",
    "julho", "agosto", "setembro", "outubro", "novembro", "dezembro",
)


def send_prazo_pagamento_email(
    talent, *, aceite, acao_url: str, validade_dias: int | None = None
) -> bool:
    """Avisa que o cachê sai em até 3 dias úteis e mostra onde está o termo que diz isso.

    O prazo não é novo — está no Termo de Consentimento desde a primeira versão (06/04/2026) —,
    mas a equipe costuma pagar em 2 dias úteis, e quando o banco atrasa para o terceiro a base
    estranha. O texto é do dono: direto, sem juridiquês.

    Há duas versões porque **nem todo mundo aceitou o termo** (128 de 309 em 20/10/2026). Para
    quem aceitou, o e-mail diz quando; para quem não aceitou, ele não pode dizer "você aceitou" e
    leva ao primeiro acesso, onde o portal pede o aceite antes de qualquer outra tela.

    Args:
        talent: Destinatário.
        aceite: Data do aceite em São Paulo (`aceite_do_termo_para_exibir`), ou `None`.
        acao_url: Link do botão — `/termos` do portal, ou o de criar senha com `?destino=/termos`.
        validade_dias: Validade do link de criar senha, quando é ele que vai no botão. `None`
            quando o link é o do portal, que não expira.

    Returns:
        `True` se a mensagem saiu.
    """
    if not talent.email_contact:
        return False

    first_name = (talent.artistic_name or talent.full_name or "").split()[0]
    link = f'<a href="{acao_url}" style="color:#2d1f6e;">{acao_url}</a>'

    if aceite is not None:
        data = f"{aceite.day} de {_MESES[aceite.month - 1]} de {aceite.year}"
        sobre_o_termo = (
            _paragraph(
                "Isso não é regra nova. Esse prazo está no Termo de Consentimento do portal do "
                "artista desde que ele foi criado, em abril de 2026, e todo mundo que entra no "
                f"portal lê e aceita o termo no primeiro acesso. <strong>Você aceitou em {data}.</strong> "
                "A gente só está reforçando pra ninguém ser pego de surpresa."
            )
            + _btn("Ver o termo que aceitei →", acao_url)
            + _paragraph(
                "Se o botão não funcionar, copie e cole: "
                f"{link}. Dentro do portal ele fica em <strong>Perfil → Termo de uso de imagem</strong>."
            )
        )
    else:
        if validade_dias:
            como_entrar = (
                "O botão abaixo abre o portal, você cria sua senha e o termo aparece logo em "
                "seguida pra você ler e aceitar."
            )
            rodape = _alert_box(
                f"Este link vale por <strong>{validade_dias} dias</strong>. Se ele expirar, entre "
                "no portal e toque em <strong>Esqueci minha senha</strong> com este e-mail.",
                color="#f0f9ff", border="#bae6fd", text="#0c4a6e",
            )
        else:
            como_entrar = (
                "O botão abaixo abre o portal. Entre com o seu e-mail e a sua senha (esqueceu? "
                "toque em <strong>Esqueci minha senha</strong>) e o termo aparece pra você ler e "
                "aceitar."
            )
            rodape = ""
        sobre_o_termo = (
            _paragraph(
                "Isso não é regra nova. Esse prazo está no Termo de Consentimento do portal do "
                "artista desde que ele foi criado, em abril de 2026, e todo mundo que entra no "
                "portal lê e aceita o termo no primeiro acesso. Pelo nosso cadastro, "
                "<strong>você ainda não aceitou</strong>: leva um minuto."
            )
            + _paragraph(como_entrar)
            + _btn("Entrar no portal e ler o termo →", acao_url)
            + _paragraph(f"Se o botão não funcionar, copie e cole: {link}")
            + rodape
        )

    content = (
        _greeting(first_name)
        + _paragraph("Quero passar um recado rápido sobre o prazo de pagamento dos cachês.")
        + _paragraph(
            "Na maioria das vezes a gente paga em 2 dias úteis depois do evento, e muita gente se "
            "acostumou com isso. Só que de vez em quando o banco dá problema, o pagamento cai no "
            "terceiro dia útil e a gente precisa sair mandando mensagem pra avisar. Não é bom pra "
            "ninguém."
        )
        + _info_box(
            '<tr><td style="padding:2px 0;font-size:14px;color:#1a1a2e;line-height:1.6;">'
            "<strong>O prazo de pagamento é de até 3 dias úteis depois do evento.</strong><br>"
            '<span style="color:#555;font-size:13px;">Exemplo: evento no sábado, pagamento até '
            "quarta. Feriado não conta como dia útil. Se cair antes, ótimo, mas o compromisso é "
            "esse.</span></td></tr>"
        )
        + sobre_o_termo
        + _paragraph(
            "Qualquer dúvida, é só responder este e-mail.<br><br>"
            "Valeu por fazer parte do time!<br>João — Manto Produções"
        )
    )

    return _send(
        to=talent.email_contact,
        subject="Prazo de pagamento: até 3 dias úteis",
        html=_html_wrap(
            content,
            preheader="O cachê sai em até 3 dias úteis depois do evento — está no termo do portal.",
        ),
    )


# ── Confirmação do email do cadastro público ──────────────────────────────────

def send_cadastro_confirmation_email(talent, confirm_url: str) -> bool:
    """Pede ao talento recém-cadastrado que confirme o próprio email (feature 219).

    É a primeira mensagem que sai para quem se cadastra — antes disso, o primeiro contato só
    acontecia no convite de um evento, semanas depois, quando o email errado já tinha custado uma
    escalação. Quando esta mensagem volta, a devolução alimenta a fila de contato do casting.
    """
    if not talent or not talent.email_contact:
        return False

    first_name = (talent.artistic_name or talent.full_name or "").split()[0]

    content = (
        _greeting(first_name)
        + _paragraph(
            "Recebemos seu cadastro no <strong>banco de talentos da Manto Produções</strong> — "
            "está tudo salvo, você não precisa preencher nada de novo."
        )
        + _paragraph(
            "Falta só confirmar que este é mesmo o seu e-mail. É por ele que enviamos os convites "
            "de trabalho, então um endereço errado significa perder oportunidade."
        )
        + _btn("Confirmar meu e-mail →", confirm_url)
        + _paragraph(
            f'Se o botão não funcionar, copie e cole: '
            f'<a href="{confirm_url}" style="color:#2d1f6e;">{confirm_url}</a>'
        )
        + _alert_box(
            "Não se cadastrou na Manto? Pode ignorar esta mensagem — sem a confirmação, nada "
            "acontece.",
            color="#f0f9ff", border="#bae6fd", text="#0c4a6e",
        )
    )

    return _send(
        to=talent.email_contact,
        subject="✅ Confirme seu e-mail — Cadastro Manto Produções",
        html=_html_wrap(
            content, preheader="Um clique para confirmar seu e-mail e receber nossos convites."
        ),
    )


# ── Email de boas-vindas com senha temporária ──────────────────────────────────

def send_welcome_email(talent, temp_password: str) -> bool:
    if not talent or not talent.email_contact:
        return False

    portal_url = _portal_url()
    first_name = (talent.artistic_name or talent.full_name or "").split()[0]
    login_url = f"{portal_url}/" if portal_url else "#"

    rows = _info_row("Usuário (CPF)", talent.cpf or "—")
    rows += _info_row("Senha temporária", temp_password)

    content = (
        _greeting(first_name)
        + _paragraph("Seja bem-vindo(a) ao <strong>Portal Manto Produções</strong>! Seus dados de acesso estão prontos.")
        + _info_box(rows)
        + _alert_box(
            "No primeiro acesso, você vai <strong>criar uma nova senha</strong>.",
            color="#f0f9ff", border="#bae6fd", text="#0c4a6e",
        )
        + _btn("Acessar o portal →", login_url)
    )

    return _send(
        to=talent.email_contact,
        subject="🎉 Bem-vindo(a) ao Portal Manto!",
        html=_html_wrap(content, preheader="Seus dados de acesso ao portal Manto Produções estão prontos."),
    )


# ── Email de orçamento para cliente ───────────────────────────────────────────

def send_quote_email(to: str, client_name: str, pdf_bytes: bytes) -> bool:
    """Envia orçamento em PDF para o email do cliente.

    Args:
        to:          Email do destinatário (cliente).
        client_name: Nome do cliente (para personalizar a saudação).
        pdf_bytes:   PDF gerado como bytes — será anexado ao email.

    Returns:
        True se enviado com sucesso, False caso contrário.
    """
    first_name = client_name.split()[0] if client_name else "prezado(a)"

    content = (
        _greeting(first_name)
        + _paragraph(
            "É um prazer apresentar nossa proposta para o seu evento! "
            "Segue em anexo o orçamento preparado com carinho pela equipe da "
            "<strong>Manto Produções</strong>."
        )
        + _paragraph(
            "Caso tenha alguma dúvida ou queira ajustar algum detalhe, fique à vontade para responder "
            "este e-mail ou entrar em contato pelo WhatsApp — estamos aqui para tornar o seu evento especial."
        )
        + _alert_box(
            "Proposta válida por <strong>7 dias</strong> a contar desta data.",
            color="#f0f9ff", border="#bae6fd", text="#0c4a6e",
        )
        + _paragraph(
            '<strong>Manto Produções</strong><br>'
            '📞 +55 (11) 97057-0577<br>'
            '✉️ contato@mantoproducoes.com.br'
        )
    )

    html = _html_wrap(content, preheader="Seu orçamento Manto Produções está pronto — confira em anexo.")

    try:
        from flask_mail import Message as _Message
        plain = _strip_html(html)
        msg = _Message(
            subject="Proposta Comercial — Manto Produções",
            sender=_sender(),
            recipients=[to],
            body=plain,
            html=html,
        )
        msg.attach(
            filename="Orcamento_Manto_Producoes.pdf",
            content_type="application/pdf",
            data=pdf_bytes,
        )
        if not _emails_enabled():
            log.info("Email desativado nas configurações — pulando envio de orçamento para %s", to)
            return False
        # Este e-mail monta a `Message` sozinho por causa do PDF anexo, então precisa chamar a
        # trava explicitamente — em 269b ele era o único caminho para fora sem ela (269c).
        if _bloqueia_link_local(to, "Proposta Comercial", html, plain):
            return False
        mail.send(msg)
        log.info("Orçamento enviado para %s", to)
        return True
    except Exception as exc:
        log.error("Falha ao enviar orçamento para %s: %s", to, exc)
        return False


# ── Email de alerta de gasto extra para Financeiro/Superadmin ────────────────

#: Tamanho máximo da descrição no assunto: o aviso do celular corta o assunto perto daqui (319).
_ASSUNTO_DESCRICAO_MAX = 50


def _primeiro_nome(user) -> str:
    return (user.name or "").split()[0] if user and user.name else ""


def _pagamento_do_gasto(expense) -> str | None:
    """Quem recebe o dinheiro do gasto, em uma frase curta; ``None`` se não foi informado."""
    if expense.paid_at_creation:
        return "já pago"
    if expense.disbursement_type == "reembolso":
        nome = _primeiro_nome(expense.reimburse_user)
        return f"reembolsar {nome}" if nome else "reembolso"
    if expense.disbursement_type == "fornecedor":
        return f"pagar {expense.supplier_name}" if expense.supplier_name else "pagar fornecedor"
    if expense.disbursement_type == "cliente":
        return "devolver ao cliente"
    return None


def send_new_expense_alert_email(expense, users: list) -> int:
    """Notifica FINANCEIRO/SUPERADMIN sobre um novo gasto extra pendente de aprovação.

    O aviso do celular mostra só o assunto e a prévia (o preheader); até a 319 os dois eram
    genéricos e dois gastos do mesmo evento chegavam como avisos idênticos. Agora o assunto leva
    valor e descrição, e a prévia leva o resto do que decide a aprovação.
    """
    if not users:
        return 0

    event = expense.event
    amount_str = f"R$ {expense.amount:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")
    descricao = expense.description or ""
    autor = _primeiro_nome(expense.created_by)
    pagamento = _pagamento_do_gasto(expense)
    comprovante = "com comprovante" if expense.receipt_path else "sem comprovante"
    evento_str = None
    if event:
        evento_str = event.title
        if event.start_at:
            evento_str += f" — {event.start_at.strftime('%d/%m')}"

    descricao_assunto = descricao
    if len(descricao_assunto) > _ASSUNTO_DESCRICAO_MAX:
        descricao_assunto = descricao_assunto[: _ASSUNTO_DESCRICAO_MAX - 1].rstrip() + "…"
    subject = f"Gasto extra {amount_str} · {descricao_assunto}"

    # Ordem da prévia: o que cabe na tela bloqueada primeiro; o título do evento, que costuma ser
    # longo, vai por último para não empurrar o resto para fora.
    partes = [expense.category]
    if autor:
        partes.append(f"lançado por {autor}")
    if pagamento:
        partes.append(pagamento)
    partes.append(comprovante)
    partes.append(evento_str or "sem evento")
    # O enchimento invisível no fim impede o celular de completar a prévia com o cabeçalho e a
    # saudação do corpo ("Manto Produções Olá, João!"), que não dizem nada.
    preheader = escape(" · ".join(p for p in partes if p)) + "&#847;&zwnj;&nbsp;" * 90

    rows = _info_row("Valor", amount_str)
    rows += _info_row("Descrição", escape(descricao))
    rows += _info_row("Categoria", escape(expense.category or ""))
    if expense.expense_date:
        rows += _info_row("Data do gasto", expense.expense_date.strftime("%d/%m/%Y"))
    if autor:
        rows += _info_row("Lançado por", escape(expense.created_by.name))
    if pagamento:
        rows += _info_row("Pagamento", escape(pagamento[0].upper() + pagamento[1:]))
    rows += _info_row("Comprovante", "Anexado" if expense.receipt_path else "Não anexado")
    rows += _info_row("Evento", escape(evento_str) if evento_str else "Sem evento vinculado")
    if expense.notes:
        rows += _info_row("Observações", escape(expense.notes))

    # Interno, como o aviso de ensaio: o botão abre a plataforma, não o Portal do Artista.
    base_plataforma = (current_app.config.get("PUBLIC_BASE_URL") or PLATFORM_BASE_URL).rstrip("/")
    gastos_url = f"{base_plataforma}/gastos"

    sent = 0
    for user in users:
        if not user.email:
            continue
        content = (
            _greeting(_primeiro_nome(user))
            + _paragraph("Um gasto extra novo está aguardando a sua aprovação.")
            + _info_box(rows)
            + _btn("Revisar gasto →", gastos_url)
        )
        html = _html_wrap(content, preheader=preheader)
        if _send(to=user.email, subject=subject, html=html):
            sent += 1
    return sent


# ── Email da nota fiscal pedida (feature 323) ────────────────────────────────

_ASSUNTO_TOMADOR_MAX = 40


def _assunto_da_nota(valor_str: str | None, tomador_nome: str | None, quem: str) -> str:
    """`Nota R$ 2.127,98 · Esporte Clube Sírio · pedida por Thaís` — o que fazer, sem abrir."""
    nome = (tomador_nome or "").strip() or "cliente não informado"
    if len(nome) > _ASSUNTO_TOMADOR_MAX:
        nome = nome[: _ASSUNTO_TOMADOR_MAX - 1].rstrip() + "…"
    partes = [f"Nota {valor_str}" if valor_str else "Nota (valor a definir)", nome]
    if quem:
        partes.append(f"pedida por {quem}")
    return " · ".join(partes)


def _linhas_da_nota(nota, tomador: dict, valor_str: str | None, evento_str: str) -> str:
    """A caixa de dados do e-mail da nota pedida, na ordem em que o site da prefeitura pede."""
    from app.calendar.pedido_de_nota_ops import formatar_doc

    event = nota.event
    rows = _info_row("Valor", valor_str or "A definir")
    rows += _info_row("Tomador", escape(tomador["nome"] or "Cliente não informado"))
    doc = formatar_doc(tomador["doc"])
    # Sem documento a nota não sai: o destaque é o mesmo do painel da Home.
    rows += _info_row(
        "CNPJ/CPF", escape(doc) if doc else '<span style="color:#c0392b;">Não informado</span>'
    )
    if tomador["email"]:
        rows += _info_row("E-mail", escape(tomador["email"]))
    if tomador["endereco"]:
        rows += _info_row("Endereço", escape(tomador["endereco"]))
    iss = f"Retido pelo tomador — {event.nota_municipio}" if event.nota_iss_retido else "Não retido"
    rows += _info_row("ISS", escape(iss))
    if event.nota_referencia:
        rows += _info_row("Referência", escape(event.nota_referencia))
    if event.nota_observacoes:
        rows += _info_row("Observações", escape(event.nota_observacoes))
    rows += _info_row("Evento", escape(evento_str))
    return rows


def send_nota_pedida_email(nota, users: list) -> int:
    """Avisa os Superadmins de que uma nota fiscal foi pedida (feature 323), no formato da 319.

    O assunto diz valor, cliente e quem pediu; a prévia, evento, ISS e vencimento; o corpo traz os
    dados do tomador e a discriminação pronta para colar no site da prefeitura.
    """
    from app.calendar.pedido_de_nota_ops import discriminacao, tomador, vencimento

    if not users or nota is None or nota.event is None:
        return 0
    event = nota.event
    dados_tomador = tomador(event)
    valor_str = format_brl(nota.amount, prefix=True) if nota.amount is not None else None
    quem = _primeiro_nome(nota.pedida_por or event.seller)
    subject = _assunto_da_nota(valor_str, dados_tomador["nome"], quem)

    evento_str = event.title or "Evento"
    if event.start_at:
        evento_str += f" — {event.start_at.strftime('%d/%m')}"
    partes = [evento_str]
    if event.nota_iss_retido:
        partes.append(f"ISS retido ({event.nota_municipio})")
    venc = vencimento(event)
    if venc:
        partes.append(f"vencimento {venc.strftime('%d/%m')}")
    # Mesmo enchimento invisível da 319: impede o celular de completar a prévia com a saudação.
    preheader = escape(" · ".join(partes)) + "&#847;&zwnj;&nbsp;" * 90

    texto_nota = escape(discriminacao(event))
    bloco_discriminacao = (
        '<p style="font-size:13px;color:#888;margin:16px 0 6px;">Discriminação</p>'
        '<pre style="white-space:pre-wrap;font-family:inherit;font-size:13px;color:#1a1a2e;'
        f'background:#f7f6fb;border-radius:8px;padding:12px 14px;margin:0;">{texto_nota}</pre>'
    )
    base_plataforma = (current_app.config.get("PUBLIC_BASE_URL") or PLATFORM_BASE_URL).rstrip("/")
    pedido = f"{escape(quem)} pediu a emissão de uma nota fiscal." if quem else "Uma nota fiscal foi pedida."

    sent = 0
    for user in users:
        if not user.email:
            continue
        content = (
            _greeting(_primeiro_nome(user))
            + _paragraph(pedido)
            + _info_box(_linhas_da_nota(nota, dados_tomador, valor_str, evento_str))
            + bloco_discriminacao
            + _btn("Emitir nota →", f"{base_plataforma}/")
        )
        if _send(to=user.email, subject=subject, html=_html_wrap(content, preheader=preheader)):
            sent += 1
    return sent


# ── Email de pedido de figurino designado (feature 225) ──────────────────────

def send_figurino_producao_email(producao, user) -> bool:
    """Avisa a pessoa que ela ficou responsável por produzir uma peça de figurino.

    O convite do Google Agenda cobre o prazo; este e-mail cobre o *conteúdo* — o que é, para qual
    evento, quanto está previsto gastar. Os dois são independentes de propósito: o convite pode
    falhar (conta sem permissão, pessoa sem e-mail no Google) sem que o aviso se perca.

    Args:
        producao: O ``FigurinoProducao`` já commitado.
        user: A pessoa responsável.

    Returns:
        True se o e-mail saiu.
    """
    if not user or not user.email:
        return False

    from app.constants import FIGURINO_KIND_COMPRA

    # Feature 225c: o mesmo e-mail serve à compra, e um pedido de compra que chega dizendo
    # "você ficou responsável por produzir" manda a pessoa fazer a coisa errada.
    e_compra = producao.kind == FIGURINO_KIND_COMPRA
    verbo = "comprar" if e_compra else "produzir"
    assunto = (
        f"Compra para fazer: {producao.title}" if e_compra
        else f"Figurino para produzir: {producao.title}"
    )

    prazo = producao.prazo_efetivo
    rows = _info_row("O que comprar" if e_compra else "Peça", producao.title)
    if producao.quantity and producao.quantity > 1:
        rows += _info_row("Quantidade", str(producao.quantity))
    if producao.figurino_sheet:
        rows += _info_row("Figurino", producao.figurino_sheet.character_name)
    if producao.event:
        rows += _info_row("Evento", producao.event.title)
        if producao.event.start_at:
            rows += _info_row("Data do evento", producao.event.start_at.strftime("%d/%m/%Y"))
    if prazo:
        rows += _info_row("Prazo", prazo.strftime("%d/%m/%Y"))
    if producao.estimated_cost is not None:
        valor = f"R$ {producao.estimated_cost:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")
        rows += _info_row("Custo previsto", valor)

    corpo = _paragraph(
        f"Você ficou responsável por {verbo} <strong>{producao.title}</strong>."
    )
    if producao.description:
        corpo += _paragraph(producao.description)

    aviso = (
        "O prazo também foi para a sua agenda — você deve ter recebido o convite."
        if prazo
        else f"Ainda não há prazo definido para {'esta compra' if e_compra else 'esta peça'}."
    )

    content = (
        _greeting(user.name.split()[0] if user.name else "equipe")
        + corpo
        + _info_box(rows)
        + _alert_box(aviso, color="#fffbea", border="#f0d060", text="#7a5800")
    )
    html = _html_wrap(
        content, preheader=f"Você é responsável por {verbo}: {producao.title}"
    )
    return _send(to=user.email, subject=assunto, html=html)


def send_figurino_pedido_setor_email(producao, users: list) -> int:
    """Avisa o setor de figurino que entrou um pedido novo (feature 225b).

    Existe por causa da manutenção: quem relata "tem uma peça solta dentro do boneco" é quem
    recebeu o feedback do evento, não quem vai consertar — o pedido nasce sem dono. Sem este
    aviso, ele ficaria esperando alguém lembrar de abrir a fila.

    Args:
        producao: O ``FigurinoProducao`` já commitado.
        users: Equipe de figurino + super admins (já filtrados por e-mail).

    Returns:
        Quantidade de e-mails efetivamente enviados.
    """
    if not users:
        return 0

    from app.constants import (
        FIGURINO_KIND_COMPRA,
        FIGURINO_KIND_LABELS,
        FIGURINO_KIND_MANUTENCAO,
        FIGURINO_SEV_IMPEDE,
        FIGURINO_SEV_LABELS,
    )

    e_manutencao = producao.kind == FIGURINO_KIND_MANUTENCAO
    e_compra = producao.kind == FIGURINO_KIND_COMPRA
    rotulo = FIGURINO_KIND_LABELS.get(producao.kind, producao.kind)
    # Compra não é "de figurino" — pode ser tinta de cenário ou material de escritório. O
    # assunto do e-mail é o que a pessoa lê antes de abrir; chamar tudo de figurino faria o
    # Superadmin arquivar como assunto da oficina.
    contexto = "" if e_compra else " de figurino"
    prazo = producao.prazo_efetivo

    rows = _info_row("Tipo", rotulo)
    rows += _info_row("O que", producao.title)
    if producao.figurino_sheet:
        rows += _info_row("Figurino", producao.figurino_sheet.character_name)
    if producao.severity:
        rows += _info_row("Situação da peça", FIGURINO_SEV_LABELS.get(producao.severity, "—"))
    if producao.event:
        rows += _info_row("Evento", producao.event.title)
    if prazo:
        rows += _info_row("Prazo", prazo.strftime("%d/%m/%Y"))
    rows += _info_row("Aberto por", producao.requested_by.name if producao.requested_by else "—")

    corpo = _paragraph(
        f"Entrou um pedido de <strong>{rotulo.lower()}</strong>{contexto} e "
        "ainda está sem responsável."
    )
    if producao.description:
        corpo += _paragraph(producao.description)

    if e_manutencao and producao.severity == FIGURINO_SEV_IMPEDE:
        aviso = (
            "Esta peça está marcada como <strong>não pode ir para evento</strong> até o conserto. "
            "O aviso aparece na ficha e no elenco de quem escalar este personagem."
        )
        cores = {"color": "#fdecec", "border": "#e45858", "text": "#8a1f1f"}
    elif e_compra:
        aviso = "Abra os pedidos de compra para aprovar e definir quem vai comprar."
        cores = {"color": "#fffbea", "border": "#f0d060", "text": "#7a5800"}
    else:
        aviso = "Abra a fila da oficina para assumir o pedido e definir o prazo."
        cores = {"color": "#fffbea", "border": "#f0d060", "text": "#7a5800"}

    assunto = f"{rotulo}{contexto}: {producao.title}"
    sent = 0
    for user in users:
        if not user.email:
            continue
        content = (
            _greeting(user.name.split()[0] if user.name else "equipe")
            + corpo
            + _info_box(rows)
            + _alert_box(aviso, **cores)
        )
        html = _html_wrap(content, preheader=assunto)
        if _send(to=user.email, subject=assunto, html=html):
            sent += 1
    return sent


# ── Helper interno ─────────────────────────────────────────────────────────────

def send_audit_report_email(
    subject: str,
    content_html: str,
    users: list,
    preheader: str = "Relatório semanal da auditoria financeira.",
) -> int:
    """Envia o relatório semanal de um agente auditor (financeiro, feature 221; marketing, 256).

    O corpo já chega montado pelo auditor (tabelas de achados, sumário); aqui ele só ganha a
    moldura padrão dos e-mails da plataforma. O `preheader` existe porque o auditor de marketing
    sempre o mandou: sem o parâmetro, o `POST /report` dele quebrava com 500 antes de enviar (256b).

    Args:
        subject: Assunto do e-mail.
        content_html: HTML interno do relatório (vai dentro de ``_html_wrap``).
        users: Usuários internos destinatários (já validados pelo endpoint).
        preheader: Linha de prévia da caixa de entrada.

    Returns:
        Quantidade de e-mails efetivamente enviados.
    """
    sent = 0
    for user in users:
        if not user.email:
            continue
        html = _html_wrap(content_html, preheader=preheader)
        if _send(to=user.email, subject=subject, html=html):
            sent += 1
    return sent


def _emails_enabled() -> bool:
    # Trava de ambiente vem ANTES da configuração do banco: `email_notifications_enabled` mora no
    # próprio banco, então a cópia local herda o valor da produção (ligado) e um processo de
    # desenvolvimento acaba com permissão de escrever para artista e cliente de verdade.
    if current_app.config.get("MAIL_SUPPRESS_SEND"):
        log.info("Envio de e-mail suprimido neste ambiente (MAIL_SUPPRESS_SEND).")
        return False
    try:
        from app.models import SiteSetting
        settings = SiteSetting.query.first()
        return bool(settings and settings.email_notifications_enabled)
    except Exception as exc:  # noqa: BLE001 — sem acesso à config: assume desabilitado
        log.warning("falha ao ler configuração de notificações: %s", exc)
        return False


def _send(to: str, subject: str, body: str = "", html: str = "") -> bool:
    if not _emails_enabled():
        log.info("Email desativado nas configurações — pulando envio para %s: %s", to, subject)
        return False
    # Hotfix 269b: nenhum e-mail sai com link que só existe na máquina de quem enviou. Quem pediu
    # explicitamente `MAIL_ALLOW_LOCAL_SEND=true` está testando o próprio fluxo e é o destinatário.
    if _bloqueia_link_local(to, subject, html, body):
        return False
    try:
        plain = body or _strip_html(html)
        msg = Message(
            subject=subject,
            sender=_sender(),
            recipients=[to],
            body=plain,
            html=html or None,
        )
        mail.send(msg)
        log.info("Email enviado para %s: %s", to, subject)
        return True
    except Exception as exc:
        log.error("Falha ao enviar email para %s (%s): %s", to, subject, exc)
        return False


def _strip_html(html: str) -> str:
    """Remove tags HTML para gerar fallback plain text."""
    text = re.sub(r"<br\s*/?>", "\n", html, flags=re.IGNORECASE)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


# ── Loja de Interações Virtuais (feature 205) ────────────────────────────────
#
# Os avisos da loja falam com a **família compradora**, não com o time. Por isso o tom é direto e
# sem jargão, e nenhum deles carrega dado da criança além do primeiro nome: o e-mail leva à página
# do pedido, onde o acesso exige o telefone da compra (FR-044a).
#
# A trava de "no máximo um por pedido e tipo" **não** está aqui: é a restrição
# `UNIQUE(order_id, kind)` de `virtual_order_notifications`, aplicada em
# `virtuais_ops._enviar_aviso` antes do disparo (FR-028a/FR-028b).


def _virtuais_saudacao() -> str:
    """Saudação dos e-mails da loja — mesmo estilo de ``_greeting``, sem nome.

    O e-mail vai para o ADULTO que comprou, e a reserva não guarda o nome dele; a 205 saudava a
    criança ("Olá, Maria!") pelo primeiro nome dela (304).
    """
    return '<p style="font-size:18px;font-weight:700;color:#1a1a2e;margin:0 0 12px;">Olá!</p>'


def _virtuais_order_url(order) -> str:
    """Endereço público de acompanhamento do pedido."""
    base = (current_app.config.get("PUBLIC_BASE_URL") or "").rstrip("/")
    return f"{base}/catalogo/v/pedido/{order.public_token}"


def _virtuais_valor(order) -> str:
    """Valor total no padrão brasileiro (Princípio IX)."""
    valor = order.total_value or 0
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def send_virtual_order_confirmed_email(order) -> bool:
    """Confirma a compra de uma interação virtual (FR-035)."""
    if not order.contact_email:
        return False

    campanha = order.campaign
    ao_vivo = order.modality == "ao_vivo"
    # O prazo do vídeo é o da entrega (`virtuais_ops.prazo_do_video`, feature 341): a mesma data da
    # página do pedido e da Fila de Produção — "até 13/12/2026", não "em até 7 dias".
    prazo = getattr(getattr(order, "media_delivery", None), "due_date", None)
    if order.slot and order.slot.start_at:
        quando = order.slot.start_at.strftime("%d/%m/%Y às %H:%M") + " (horário de Brasília)"
    elif prazo:
        quando = f"até {prazo.strftime('%d/%m/%Y')}"
    else:
        quando = f"em até {campanha.recorded_delivery_days} dias"
    formato = "Chamada ao vivo (10 minutos)" if ao_vivo else "Vídeo gravado"

    rows = _info_row("Reserva", campanha.title)
    rows += _info_row("Formato", formato)
    rows += _info_row("Para", order.child_name)
    rows += _info_row("Quando", quando)
    rows += _info_row("Valor", _virtuais_valor(order))

    url = _virtuais_order_url(order)
    proximo_passo = (
        "No dia, abra a página do pedido alguns minutos antes: o link da chamada fica lá. "
        "Se for uma criança, deixe a cartinha por perto para ela mostrar na câmera."
        if ao_vivo
        else "Assim que o vídeo ficar pronto, mandamos outro e-mail. Ele fica na página do pedido."
    )
    content = (
        _virtuais_saudacao()
        + _paragraph("Recebemos seu pagamento e a reserva está confirmada!")
        + _info_box(rows)
        + _btn("Ver meu pedido →", url, tema=TEMA_LOJA_VIRTUAL)
        + _paragraph(proximo_passo)
        + _paragraph(
            "Para ver os dados do pedido na página, pedimos o telefone da compra — "
            "assim eles não ficam abertos a quem só tiver o link. Guarde este e-mail."
        )
    )

    return _send(
        to=order.contact_email,
        subject=f"🎄 Reserva confirmada — {campanha.title}",
        html=_html_wrap(
            content, preheader=f"Pagamento confirmado — {quando}.", tema=TEMA_LOJA_VIRTUAL
        ),
    )


def _motivo_da_devolucao_virtual(order) -> str | None:
    """Motivo da devolução mais recente do pedido, ou ``None`` (fonte do corpo e do assunto)."""
    from app.models import VirtualRefundRequest

    # Pedido sem id (pré-visualização do e-mail com objeto montado na mão) cai na frase padrão.
    order_id = getattr(order, "id", None)
    devolucao = (
        VirtualRefundRequest.query.filter_by(order_id=order_id)
        .order_by(VirtualRefundRequest.id.desc())
        .first()
        if order_id
        else None
    )
    return devolucao.reason if devolucao else None


def _motivo_do_cancelamento_virtual(order) -> str:
    """A frase do porquê, pelo motivo da devolução mais recente (feature 310).

    Antes havia uma frase só ("o horário foi confirmado para outra família"), e a 310 criou
    cancelamentos por outros motivos — dizer à família um motivo falso é pior que não dizer.
    """
    from app.constants import (
        VIRTUAL_REFUND_REASON_DESISTENCIA,
        VIRTUAL_REFUND_REASON_HORARIO_PASSOU,
        VIRTUAL_REFUND_REASON_SEM_VAGA_VIDEO,
    )

    motivo = _motivo_da_devolucao_virtual(order)
    if motivo == VIRTUAL_REFUND_REASON_DESISTENCIA:
        return "Seu pedido foi cancelado, como combinado com a nossa equipe."
    if motivo == VIRTUAL_REFUND_REASON_HORARIO_PASSOU:
        return (
            "Precisamos te dar uma notícia chata: o seu pagamento chegou quando o horário da "
            "chamada já estava começando, e não dava mais tempo de preparar tudo."
        )
    if motivo == VIRTUAL_REFUND_REASON_SEM_VAGA_VIDEO:
        return (
            "Precisamos te dar uma notícia chata: os vídeos esgotaram antes de o seu pagamento "
            "chegar até nós."
        )
    return (
        "Precisamos te dar uma notícia chata: o horário que você escolheu acabou sendo "
        "confirmado para outra família antes do seu pagamento chegar até nós."
    )


def send_virtual_order_cancelled_email(order) -> bool:
    """Avisa o cancelamento por horário indisponível e a devolução em andamento (FR-043a).

    **Não promete prazo** de devolução: quem executa é uma pessoa no painel da operadora, e o
    sistema não controla esse tempo. Prometer o que não se controla é como a confiança se perde.
    """
    if not order.contact_email:
        return False

    campanha = order.campaign
    content = (
        _virtuais_saudacao()
        + _paragraph(_motivo_do_cancelamento_virtual(order))
        + _paragraph(
            f"Seu pedido foi cancelado e a devolução de {_virtuais_valor(order)} já está em "
            "andamento. Assim que ela for concluída, o valor volta pelo mesmo meio de pagamento."
        )
        + _alert_box(
            "Se quiser tentar outro horário, é só voltar à página da campanha — e qualquer "
            "dúvida, fale com a gente pelo WhatsApp."
        )
        + _btn(
            "Ver outros horários →",
            f"{(current_app.config.get('PUBLIC_BASE_URL') or '').rstrip('/')}/catalogo/v/{campanha.slug}",
            tema=TEMA_LOJA_VIRTUAL,
        )
    )

    # Assunto e preheader seguem o mesmo motivo do corpo (feature 310): a família que desistiu
    # não pode ler na caixa de entrada que "o horário foi confirmado para outra família".
    assunto, preheader = _cabecalho_do_cancelamento_virtual(order)
    return _send(
        to=order.contact_email,
        subject=assunto,
        html=_html_wrap(content, preheader=preheader, tema=TEMA_LOJA_VIRTUAL),
    )


def _cabecalho_do_cancelamento_virtual(order) -> tuple[str, str]:
    """(assunto, preheader) do e-mail de cancelamento, pelo motivo da devolução (feature 310)."""
    from app.constants import (
        VIRTUAL_REFUND_REASON_DESISTENCIA,
        VIRTUAL_REFUND_REASON_HORARIO_PASSOU,
        VIRTUAL_REFUND_REASON_SEM_VAGA_VIDEO,
    )

    motivo = _motivo_da_devolucao_virtual(order)
    andamento = "a devolução está em andamento."
    if motivo == VIRTUAL_REFUND_REASON_DESISTENCIA:
        return "Seu pedido foi cancelado", f"Cancelamos como combinado; {andamento}"
    if motivo == VIRTUAL_REFUND_REASON_HORARIO_PASSOU:
        return ("Sobre a sua reserva — precisamos remarcar",
                f"O pagamento chegou em cima da hora da chamada; {andamento}")
    if motivo == VIRTUAL_REFUND_REASON_SEM_VAGA_VIDEO:
        return ("Sobre o seu vídeo — a devolução está em andamento",
                f"Os vídeos esgotaram antes de o seu pagamento chegar; {andamento}")
    return ("Sobre a sua reserva — precisamos remarcar",
            f"O horário foi confirmado para outra família; {andamento}")


def send_virtual_video_ready_email(order) -> bool:
    """Avisa que o vídeo gravado está disponível na página do pedido (FR-039).

    O vídeo **não** vai anexo nem por link direto: o e-mail leva à página do pedido, que exige o
    telefone da compra. Um vídeo em que o nome da criança é dito em voz alta não pode depender de
    o link não vazar (FR-038e).
    """
    if not order.contact_email:
        return False

    url = _virtuais_order_url(order)
    primeiro_nome = order.child_name.split()[0] if order.child_name else ""
    content = (
        _virtuais_saudacao()
        + _paragraph("O vídeo ficou pronto! É só abrir a página do seu pedido para assistir.")
        + _btn("Assistir agora →", url, tema=TEMA_LOJA_VIRTUAL)
        + _paragraph(
            "Vamos pedir o telefone da compra antes de mostrar o vídeo — é assim que garantimos "
            "que só você tem acesso."
        )
    )

    return _send(
        to=order.contact_email,
        subject=(
            f"🎄 O vídeo para {primeiro_nome} ficou pronto!"
            if primeiro_nome
            else "🎄 O seu vídeo ficou pronto!"
        ),
        html=_html_wrap(
            content, preheader="O seu vídeo já está disponível.", tema=TEMA_LOJA_VIRTUAL
        ),
    )
