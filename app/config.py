import logging
import os
import re
import secrets
from urllib.parse import urlsplit

_WEAK_SECRET = "dev-secret-key"

# Endereço único da plataforma. Com o React consolidado como interface primária, `app.*` é o
# serviço Node (`frontend/server.js`) que serve os três bundles e faz proxy reverso de `/api`,
# `/uploads`, `/catalogo/midia`, `/portal/photo` e `/figurinos/<id>/print` para este Flask —
# não existe mais um segundo endereço "do backend" para o usuário final.
PLATFORM_BASE_URL = "https://app.mantoproducoes.com.br"

# Endereço do Portal do Artista. É o que os talentos — pessoas de FORA — recebem por e-mail e
# por WhatsApp, então tem valor fixo e não pode depender de a env estar setada.
PORTAL_BASE_URL = "https://portal.mantoproducoes.com.br"

# Endereço do `manto-avisos` (feature 340): o serviço sem disco que recebe o aviso de pagamento da
# InfinitePay e só guarda. Ele não cai num push do backend; é para ele que vai o `webhook_url` de
# todo link novo. O Render deriva o subdomínio do nome do serviço — se um dia ele der outro, esta
# constante muda ANTES de a loja ser ligada (quickstart da 340).
AVISOS_BASE_URL = "https://manto-avisos.onrender.com"

# Endereço curto da Loja de Interações Virtuais (feature 224d): `alo.mantoproducoes.com.br/<slug>`
# redireciona para a landing levando a query junto. É a base dos links por canal da 344
# (`?origem=instagram`) que a equipe cola no story, no grupo e no anúncio.
LOJA_BASE_URL = "https://alo.mantoproducoes.com.br"

# Bloco bancário das notas fiscais (feature 323) — o texto exato das NFS-e 99 a 103.
NOTA_DADOS_BANCARIOS_PADRAO = (
    "Esses são os dados da minha conta no Inter:\n"
    "INTER - 077\n"
    "PRIME DREAMS EVENTOS LTDA\n"
    "CNPJ: 60.708.296/0001-21 (PIX)\n"
    "Agência: 0001\n"
    "Conta: 44689668-3"
)

#: Hosts que só existem dentro da máquina/rede de quem roda o processo. Link com qualquer um
#: deles é lixo para quem está do outro lado do e-mail.
_HOST_LOCAL = re.compile(
    r"^(?:localhost"
    r"|127(?:\.\d{1,3}){3}"
    r"|0\.0\.0\.0"
    r"|::1"
    r"|10(?:\.\d{1,3}){3}"
    r"|192\.168(?:\.\d{1,3}){2}"
    r"|172\.(?:1[6-9]|2\d|3[01])(?:\.\d{1,3}){2}"
    r"|host\.docker\.internal"
    r"|.+\.local"
    r")$",
    re.IGNORECASE,
)

def host_e_local(host: str | None) -> bool:
    """`True` quando o host só existe na máquina ou na rede de quem roda o processo.

    Fonte única da pergunta "este endereço serve para alguém de fora?" — usada pela config e pela
    trava de corpo do `email_service`. A 269b tinha duas listas parecidas em lugares diferentes, e
    a do e-mail era a mais curta: um link `http://192.168.0.14:5000` passava (269c).
    """
    return bool(host) and bool(_HOST_LOCAL.match(host.strip("[]").strip()))


#: Valores de env recusados por não serem alcançáveis de fora — `create_app` grita cada um no log
#: do deploy, porque config errada que ninguém vê é a origem deste hotfix (269b).
AVISOS_DE_URL: list[str] = []


def _url_para_fora(valor: str | None, padrao: str, nome: str, *, permitir_local: bool) -> str:
    """Base de URL destinada a **gente de fora** — endereço local nunca passa.

    A 269 deu default real a `PORTAL_URL`/`PUBLIC_BASE_URL` e resolveu o lado das mensagens
    copiadas por humano, mas manteve a env como fonte dos e-mails do servidor "porque um ambiente
    de teste precisa apontar para si". O que faltava: **em produção a env estava errada**
    (`PORTAL_URL=http://localhost:5000` no painel do Render, valor igual ao do `.env.example`), e
    todo convite, lembrete e link de redefinição de senha saiu para artista de verdade apontando
    para o computador de quem enviou.

    A trava usa o mesmo sinal que já decide se este processo pode falar com pessoas reais
    (`_suppress_mail`): quem **não** envia e-mail de verdade (ambiente local) continua podendo
    apontar para si mesmo; quem envia só monta link público. Assim a necessidade legítima que a
    269 registrou é preservada sem deixar a produção depender de a variável estar certa.

    Args:
        valor: Conteúdo da variável de ambiente (pode ser ``None`` ou vazio).
        padrao: Constante pública deste repositório, usada quando `valor` não serve.
        nome: Nome da variável, para a mensagem de log.
        permitir_local: ``True`` num processo que não alcança pessoas reais (dev/local).

    Returns:
        A URL base sem barra final: `valor` quando for pública (ou local em ambiente local),
        senão `padrao`.
    """
    bruto = (valor or "").strip().rstrip("/")
    if not bruto:
        return padrao
    partes = urlsplit(bruto)
    host = partes.hostname or ""
    publica = partes.scheme in ("http", "https") and bool(host) and not host_e_local(host)
    if publica or permitir_local:
        return bruto
    AVISOS_DE_URL.append(
        f"{nome}={bruto!r} não é um endereço alcançável de fora e foi IGNORADA; "
        f"os links vão sair com {padrao}. Corrija (ou apague) essa variável no painel do serviço."
    )
    logging.getLogger(__name__).error("[config] %s", AVISOS_DE_URL[-1])
    return padrao


def _db_url() -> str:
    url = os.getenv("DATABASE_URL", "sqlite:///manto.db")
    # Provedores de Postgres entregam `postgres://` (o Railway entregava; a normalização fica) e o
    # SQLAlchemy 2.x exige `postgresql://`
    if url.startswith("postgres://"):
        url = url.replace("postgres://", "postgresql://", 1)
    return url


def _suppress_mail() -> bool:
    """Decide se este processo está proibido de enviar e-mail de verdade.

    Existe porque a única trava anterior era a `SiteSetting.email_notifications_enabled` — que
    vive **no banco**. Como a cópia local (`manto_local`) é um espelho fiel da produção, essa
    flag chega ligada, e qualquer processo de desenvolvimento apontado para o espelho consegue
    disparar e-mail para o endereço real dos artistas. Não é hipotético: uma reconciliação de
    casting rodando local chegou a enviar "sua participação foi cancelada".

    Regra: ambiente local (banco em localhost) não envia, a menos que alguém peça explicitamente
    com ``MAIL_ALLOW_LOCAL_SEND=true``. ``MAIL_SUPPRESS_SEND=true`` cala o envio em qualquer
    ambiente, útil para staging e para rodar scripts de verificação com segurança.
    """
    if os.getenv("MAIL_SUPPRESS_SEND", "").lower() == "true":
        return True
    if os.getenv("MAIL_ALLOW_LOCAL_SEND", "").lower() == "true":
        return False
    db_url = _db_url()
    return "localhost" in db_url or "127.0.0.1" in db_url or db_url.startswith("sqlite")


def _suppress_calendar_invites() -> bool:
    """Decide se este processo está proibido de escrever compromissos no Google Agenda real.

    Mesma armadilha do e-mail (`_suppress_mail`), por um caminho diferente: o token do Google
    também vive **no banco** (``SiteSetting.google_token``) e o calendário de destino é fixo
    (``eventos@mantoproducoes.com.br``). Um processo de desenvolvimento apontado para a cópia
    local herda as duas coisas e cria compromisso de verdade na agenda da empresa — com convite
    de verdade para o e-mail pessoal de quem for designado.

    Não é hipotético: aconteceu ao verificar a feature 225 na tela, e um convite chegou à
    responsável real antes de ser cancelado.

    Vale só para os compromissos internos criados pela plataforma (prazo de figurino). A
    sincronização dos eventos de show não passa por aqui — ela precisa continuar funcionando
    localmente, e não convida ninguém.
    """
    if os.getenv("CALENDAR_SUPPRESS_INVITES", "").lower() == "true":
        return True
    if os.getenv("CALENDAR_ALLOW_LOCAL_INVITES", "").lower() == "true":
        return False
    db_url = _db_url()
    return "localhost" in db_url or "127.0.0.1" in db_url or db_url.startswith("sqlite")


def _suppress_calendar_event_writes() -> bool:
    """Decide se este processo está proibido de escrever eventos de show no Google Agenda real.

    Feature 303 (Princípio XIV): a devolução ao Google de um evento marcado "Sumiu do Google
    Agenda" é a primeira escrita de evento de show que nasce com trava. O token do Google vem do
    banco espelhado, então um processo local recriaria o evento na agenda da empresa — e a
    produção o importaria 5 minutos depois.

    Cobre a devolução e, desde a feature 306, a remoção do cancelamento (os dias e os ensaios do
    ato, ``cancel_ops._remover_do_google``; travado, o ato só avisa na tela). Desde a 310, também
    a criação e a remoção do evento de venda da loja virtual (``virtuais_ops._criar_evento_google``
    e o cancelamento de pedido pago): travado, a venda existe com id local e sala pendente. A sincronização, a
    limpeza e o "Sincronizar" de um evento continuam lendo o Google real no ambiente local, e
    criar, editar e excluir evento continuam escrevendo sem trava (dívida registrada no
    ``docs/05``). O núcleo lê a chave de
    ``current_app.config`` a cada chamada, para o verify poder ligá-la e desligá-la no mesmo
    processo; chave ausente = travado.

    ``CALENDAR_SUPPRESS_EVENT_WRITES=true`` trava em qualquer ambiente;
    ``CALENDAR_ALLOW_LOCAL_EVENT_WRITES=true`` libera o local — e então o evento é criado de
    verdade na agenda da empresa.
    """
    if os.getenv("CALENDAR_SUPPRESS_EVENT_WRITES", "").lower() == "true":
        return True
    if os.getenv("CALENDAR_ALLOW_LOCAL_EVENT_WRITES", "").lower() == "true":
        return False
    db_url = _db_url()
    return "localhost" in db_url or "127.0.0.1" in db_url or db_url.startswith("sqlite")


def _suppress_clicksign() -> bool:
    """Decide se este processo está proibido de falar com a ClickSign real (feature 317).

    O token não vem do banco (só da env), mas o ``.env`` da máquina do dono tem o token de
    produção, e a cópia local (``manto_local``) tem as vendas de verdade: sem a trava, um verify
    ou uma sincronização local leria a conta real e anexaria PDF de cliente no espelho — e o
    comando de cadastro do aviso apontaria a ClickSign para uma URL local. Princípio XIV: a
    trava nasce no mesmo commit do cliente HTTP.

    ``CLICKSIGN_SUPPRESS_CALLS=true`` trava em qualquer ambiente;
    ``CLICKSIGN_ALLOW_LOCAL_CALLS=true`` libera o local (o ensaio só leitura do quickstart §2).
    O núcleo relê a chave de ``current_app.config`` a cada chamada; chave ausente = travado.
    """
    if os.getenv("CLICKSIGN_SUPPRESS_CALLS", "").lower() == "true":
        return True
    if os.getenv("CLICKSIGN_ALLOW_LOCAL_CALLS", "").lower() == "true":
        return False
    db_url = _db_url()
    return "localhost" in db_url or "127.0.0.1" in db_url or db_url.startswith("sqlite")


def _suppress_infinitepay() -> bool:
    """Decide se este processo está proibido de falar com a InfinitePay (feature 310, XIV).

    O `manto_local` é espelho da produção e traz a InfiniteTag e o segredo do aviso reais; o
    `PUBLIC_BASE_URL` local resolve para a produção. Sem esta trava, reservar na cópia local criava
    um link de pagamento de verdade, com o aviso apontando para a produção, e a varredura local
    reconsultava e efetivava pedidos reais. Cobre criar link e reconsultar; o cliente lê a chave a
    cada chamada (chave ausente = travado).

    ``INFINITEPAY_SUPPRESS_CALLS=true`` trava em qualquer ambiente;
    ``INFINITEPAY_ALLOW_LOCAL_CALLS=true`` libera o local — e então cobra de verdade.
    """
    if os.getenv("INFINITEPAY_SUPPRESS_CALLS", "").lower() == "true":
        return True
    if os.getenv("INFINITEPAY_ALLOW_LOCAL_CALLS", "").lower() == "true":
        return False
    db_url = _db_url()
    return "localhost" in db_url or "127.0.0.1" in db_url or db_url.startswith("sqlite")


def _suppress_whatsapp() -> bool:
    """Decide se este processo está proibido de enviar pelo WhatsApp real (feature 325, XIV).

    O `manto_local` é espelho da produção: as conversas e os telefones são de clientes de
    verdade, e o `.env` do dono pode ter o token do número. Sem a trava, um verify ou um teste
    local mandaria mensagem para cliente. Cobre tudo que escreve na Meta: texto, mídia, modelo e
    "marcar como lida" (o tique azul também é efeito externo). Ler modelos e baixar mídia também
    passam por ela — o local não fala com a Meta sem a liberação.

    ``WHATSAPP_SUPPRESS_SEND=true`` trava em qualquer ambiente;
    ``WHATSAPP_ALLOW_LOCAL_SEND=true`` libera o local (o teste com o número de teste da Meta,
    quickstart §3). O núcleo relê a chave de ``current_app.config`` a cada chamada; ausente = travado.
    """
    if os.getenv("WHATSAPP_SUPPRESS_SEND", "").lower() == "true":
        return True
    if os.getenv("WHATSAPP_ALLOW_LOCAL_SEND", "").lower() == "true":
        return False
    db_url = _db_url()
    return "localhost" in db_url or "127.0.0.1" in db_url or db_url.startswith("sqlite")


def _suppress_push() -> bool:
    """Decide se este processo está proibido de mandar aviso ao celular (feature 332, XIV).

    O aviso sai para o serviço do Google/Apple/Mozilla e toca no celular de gente de verdade; o
    `manto_local` tem os aparelhos registrados da equipe. ``WEB_PUSH_SUPPRESS=true`` trava em qualquer
    ambiente; ``WEB_PUSH_ALLOW_LOCAL=true`` libera o local (teste com o próprio celular).

    Desde a 386 vale para os dois canais: o navegador (Web Push) e o aplicativo (FCM). O espelho da
    produção traz também os identificadores dos aparelhos do app (FR-035).
    """
    if os.getenv("WEB_PUSH_SUPPRESS", "").lower() == "true":
        return True
    if os.getenv("WEB_PUSH_ALLOW_LOCAL", "").lower() == "true":
        return False
    db_url = _db_url()
    return "localhost" in db_url or "127.0.0.1" in db_url or db_url.startswith("sqlite")


def _resolve_secret_key() -> str:
    """Resolve a SECRET_KEY de forma segura (feature 074).

    - Usa ``SECRET_KEY`` do ambiente quando definida e forte.
    - Em desenvolvimento, aceita o default fraco (conveniência local).
    - Em produção, **nunca** usa a chave fraca conhecida: se ausente/fraca, gera uma chave forte e a
      persiste em ``instance/.secret_key`` (compartilhada entre workers e estável durante o deploy).
      Se não for possível gravar, usa uma chave aleatória em memória (sessões caem em restart, mas
      sem a chave fraca conhecida).
    """
    env_key = os.getenv("SECRET_KEY", "").strip()
    is_prod = os.getenv("FLASK_ENV", "development") == "production"

    if env_key and (env_key != _WEAK_SECRET or not is_prod):
        return env_key
    if not is_prod:
        return _WEAK_SECRET  # dev: conveniência

    # Produção sem chave forte: gera e persiste em instance/.secret_key
    key_path = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "instance", ".secret_key")
    )
    try:
        if os.path.exists(key_path):
            with open(key_path, encoding="utf-8") as fh:
                saved = fh.read().strip()
            if saved:
                return saved
        os.makedirs(os.path.dirname(key_path), exist_ok=True)
        new_key = secrets.token_hex(32)
        # Escrita atômica + permissões restritas quando suportado.
        with open(key_path, "w", encoding="utf-8") as fh:
            fh.write(new_key)
        try:
            os.chmod(key_path, 0o600)
        except OSError:
            pass
        return new_key
    except OSError:
        # Último recurso: chave aleatória em memória (melhor que a chave fraca conhecida).
        return secrets.token_hex(32)


class Config:
    SECRET_KEY = _resolve_secret_key()
    SQLALCHEMY_DATABASE_URI = _db_url()
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Segurança de sessão (074): válidas em qualquer ambiente. 'Secure' é ligado só em produção
    # (ProductionConfig), pois o dev roda em HTTP.
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"

    # Domínios em que ESTA instalação já gravou cookie de sessão e não grava mais (feature 295).
    # Um cookie assim vira fantasma: o servidor não tem como sobrescrevê-lo (não escreve mais
    # naquele domínio) e o navegador o envia junto do cookie bom, na frente dele. Ver o
    # recolhimento em `app/__init__.py` e a história em `ProductionConfig.SESSION_COOKIE_DOMAIN`.
    # Lista separada por vírgula; vazio desliga o recolhimento.
    SESSION_COOKIE_DOMINIOS_OBSOLETOS = [
        dominio.strip()
        for dominio in os.getenv(
            "SESSION_COOKIE_DOMINIOS_OBSOLETOS", ".mantoproducoes.com.br"
        ).split(",")
        if dominio.strip()
    ]

    # Limite global de upload/requisição (defesa contra DoS por arquivo gigante).
    # 512 MB para acomodar vídeos do módulo de Revisão (feature 088); as demais rotas
    # mantêm limites menores por arquivo (10–20 MB) validados nelas próprias.
    MAX_CONTENT_LENGTH = 512 * 1024 * 1024  # 512 MB

    # Email — Gmail Workspace via App Password
    MAIL_SERVER   = os.getenv("MAIL_SERVER", "smtp.gmail.com")
    MAIL_PORT     = int(os.getenv("MAIL_PORT", "587"))
    MAIL_USE_TLS  = os.getenv("MAIL_USE_TLS", "true").lower() == "true"
    MAIL_USE_SSL  = os.getenv("MAIL_USE_SSL", "false").lower() == "true"
    MAIL_USERNAME = os.getenv("MAIL_USERNAME", "joao@mantoproducoes.com.br")
    MAIL_PASSWORD = os.getenv("MAIL_PASSWORD", "")
    MAIL_DEFAULT_SENDER_NAME = os.getenv("MAIL_SENDER_NAME", "Sistema Manto")

    # Trava de ambiente: impede que um processo local/de teste apontado para o espelho da
    # produção envie e-mail real para artista e cliente. Ver `_suppress_mail`.
    MAIL_SUPPRESS_SEND = _suppress_mail()
    # Pedido explícito de "quero enviar de verdade daqui" (hotfix 269b): além de destravar o
    # envio local, é o único jeito de deixar sair um e-mail com link local — de propósito, para
    # quem testa o fluxo contra o próprio ambiente e é o próprio destinatário.
    MAIL_ALLOW_LOCAL_SEND = os.getenv("MAIL_ALLOW_LOCAL_SEND", "").lower() == "true"

    # A mesma trava, para o Google Agenda: o token também vem do banco espelhado e o calendário
    # é fixo, então um processo local cria compromisso — e convite — de verdade. Ver
    # `_suppress_calendar_invites` (feature 225).
    CALENDAR_SUPPRESS_INVITES = _suppress_calendar_invites()

    # Trava das escritas de evento de show no Google Agenda: a devolução (feature 303) e a remoção
    # no cancelamento (feature 306). Separada da de convites: liberar uma não pode liberar a outra.
    # Ver `_suppress_calendar_event_writes`.
    CALENDAR_SUPPRESS_EVENT_WRITES = _suppress_calendar_event_writes()

    # Varredura das devoluções de email (feature 219). Lê a MESMA conta que envia, por IMAP e em
    # modo somente leitura, com a App Password já configurada acima — sem credencial nova. Só
    # roda em produção por padrão: um processo local apontado para o espelho leria a caixa real.
    EMAIL_BOUNCE_SWEEP_ENABLED = os.getenv(
        "EMAIL_BOUNCE_SWEEP_ENABLED",
        "false" if _suppress_mail() else "true",
    ).lower() == "true"
    EMAIL_BOUNCE_SWEEP_INTERVAL = int(os.getenv("EMAIL_BOUNCE_SWEEP_INTERVAL", "1800"))
    # Janela de busca. Reprocessar é inofensivo (`message_id` é único), então a janela pode ser
    # larga o bastante para o passivo entrar na primeira execução.
    EMAIL_BOUNCE_LOOKBACK_DAYS = int(os.getenv("EMAIL_BOUNCE_LOOKBACK_DAYS", "90"))

    # PIX recebido por e-mail (feature 318). Mesma conta e mesma App Password do bounce, por IMAP e
    # só leitura. Mesma guarda: DESLIGADO onde o e-mail é suprimido (banco local), senão um processo
    # apontado para o espelho leria a caixa real e ligaria PIX a vendas do espelho. Em produção
    # ainda depende do interruptor da tela (`SiteSetting.pix_email_ativo`, nasce desligado).
    PIX_EMAIL_SWEEP_ENABLED = os.getenv(
        "PIX_EMAIL_SWEEP_ENABLED",
        "false" if _suppress_mail() else "true",
    ).lower() == "true"
    PIX_EMAIL_SWEEP_INTERVAL = int(os.getenv("PIX_EMAIL_SWEEP_INTERVAL", "900"))
    # Janela da busca na caixa. Reler é inofensivo (`message_id` é único).
    PIX_EMAIL_LOOKBACK_DAYS = int(os.getenv("PIX_EMAIL_LOOKBACK_DAYS", "3"))

    # Cobrança automática de confirmação de convite (feature 231). Mesma guarda do bounce: fica
    # DESLIGADA quando o ambiente já suprime e-mail (banco local), senão um processo apontado para
    # o espelho cobraria artista de verdade por evento que já aconteceu. A regra de quem recebe e
    # quando está em `app/calendar/invite_reminders.py`.
    INVITE_REMINDERS_ENABLED = os.getenv(
        "INVITE_REMINDERS_ENABLED",
        "false" if _suppress_mail() else "true",
    ).lower() == "true"
    INVITE_REMINDERS_INTERVAL = int(os.getenv("INVITE_REMINDERS_INTERVAL", "3600"))

    # URL base do portal, para os links dos e-mails do servidor (reset de senha, convite,
    # aviso de ensaio). Default REAL, não vazio (feature 269): no Render a variável é
    # `sync: false` — vive só no painel —, e se alguém esquecer de setá-la os e-mails saem sem
    # link, falhando em silêncio. Mesmo raciocínio de `PUBLIC_BASE_URL` logo abaixo.
    # **Hotfix 269b**: default real não bastava — a variável estava *setada com valor local* na
    # produção, e o convite do artista saía apontando para `http://localhost:5000`. Agora um
    # endereço não-alcançável só é aceito em processo que não envia e-mail de verdade; ver
    # `_url_para_fora`. O ambiente local continua podendo apontar para si.
    PORTAL_URL = _url_para_fora(
        os.getenv("PORTAL_URL"), PORTAL_BASE_URL, "PORTAL_URL", permitir_local=MAIL_SUPPRESS_SEND
    )

    # URL base pública (feature 205) — usada para montar o `redirect_url` do checkout, o endereço
    # do webhook que a InfinitePay chama e o destino do 301 da raiz do Flask. Precisa ser
    # alcançável pela internet: sem ela, a operadora não tem para onde devolver a família nem
    # para onde avisar o pagamento. Passou a apontar fixo para `PLATFORM_BASE_URL` (antes o
    # default era vazio, o que gerava URL quebrada em qualquer ambiente sem o env definido);
    # continua sobrescritível por `PUBLIC_BASE_URL` para dev/staging (ex.: túnel ngrok) — que é
    # público e passa na checagem do hotfix 269b; endereço local aqui quebraria o retorno do
    # checkout e o webhook da operadora do mesmo jeito que quebrou o link do portal.
    PUBLIC_BASE_URL = _url_para_fora(
        os.getenv("PUBLIC_BASE_URL"), PLATFORM_BASE_URL, "PUBLIC_BASE_URL",
        permitir_local=MAIL_SUPPRESS_SEND,
    )

    # Base do endereço do aviso de pagamento (feature 340). Separada de `PUBLIC_BASE_URL` porque o
    # aviso não pode passar pelo frontend nem pelo backend, que caem ~1 min em todo push: vai para o
    # `manto-avisos`. Saída sem deploy de código: apontar a env para `PLATFORM_BASE_URL` devolve os
    # links novos à rota antiga do backend, que continua registrada.
    INFINITEPAY_AVISO_BASE_URL = _url_para_fora(
        os.getenv("INFINITEPAY_AVISO_BASE_URL"), AVISOS_BASE_URL, "INFINITEPAY_AVISO_BASE_URL",
        permitir_local=MAIL_SUPPRESS_SEND,
    )

    # Feature 344: base dos links por canal mostrados na tela da campanha. Só exibição — nenhum
    # efeito externo —, então a env sobrepõe sem a checagem de endereço local.
    LOJA_PUBLIC_BASE_URL = (os.getenv("LOJA_PUBLIC_BASE_URL") or LOJA_BASE_URL).rstrip("/")

    # Dados bancários que fecham a discriminação de toda nota fiscal (feature 323), copiados das
    # notas que o dono emite. Default real no código (Princípio XIV): sem ele a discriminação
    # sairia sem conta para o cliente pagar. A env só sobrepõe (troca de banco), com "\n" literal
    # para quebra de linha — o painel do Render não aceita valor em várias linhas.
    NOTA_DADOS_BANCARIOS = (
        os.getenv("NOTA_DADOS_BANCARIOS", "").replace("\\n", "\n").strip()
        or NOTA_DADOS_BANCARIOS_PADRAO
    )

    # Intervalo (segundos) da varredura que expira as reservas virtuais (feature 205, FR-057).
    VIRTUAL_SWEEP_INTERVAL = int(os.getenv("VIRTUAL_SWEEP_INTERVAL", "60"))
    # Intervalo (s) do dreno da caixa de avisos (feature 340). Curto de propósito: antes da caixa o
    # aviso era decidido na hora; esperar a varredura de 60 s seria regressão para a família que não
    # volta pelo "Continuar".
    VIRTUAL_CAIXA_INTERVAL = int(os.getenv("VIRTUAL_CAIXA_INTERVAL", "10"))

    # ClickSign (feature 317). O token SÓ vem da env (`render.yaml`, `sync: false`): o
    # `SiteSetting` vai inteiro para o backup no Drive e para o `manto_local`, então segredo de API
    # não mora lá (a coluna antiga `clicksign_token` fica inerte). Sem token, a integração fica
    # desligada e a subida avisa no log. O host vai junto do token: token de sandbox com host de
    # produção dá 401 em silêncio.
    CLICKSIGN_ACCESS_TOKEN = os.getenv("CLICKSIGN_ACCESS_TOKEN", "").strip()
    CLICKSIGN_API_BASE = os.getenv("CLICKSIGN_API_BASE", "https://app.clicksign.com/api/v3").rstrip("/")
    CLICKSIGN_SUPPRESS_CALLS = _suppress_clicksign()
    # Conferência periódica (cobre aviso perdido em deploy): 30 min, 1–2 requisições por passada.
    CLICKSIGN_SYNC_ENABLED = os.getenv("CLICKSIGN_SYNC_ENABLED", "true").lower() == "true"
    CLICKSIGN_SYNC_INTERVAL = int(os.getenv("CLICKSIGN_SYNC_INTERVAL", "1800"))
    # Costura do verify: processa o aviso na própria requisição em vez de numa thread.
    CLICKSIGN_AVISO_SINCRONO = os.getenv("CLICKSIGN_AVISO_SINCRONO", "").lower() == "true"
    # Trava da InfinitePay fora da produção (feature 310). Ver `_suppress_infinitepay`.
    INFINITEPAY_SUPPRESS_CALLS = _suppress_infinitepay()
    # API Key da InfinitePay (feature 310, R12). Opcional e SEGREDO: só por variável de ambiente
    # (`render.yaml` com `sync: false`), nunca no SiteSetting, que vai para o backup e para o
    # espelho. Vazia = fluxo legado provado em produção (link sem validade); com valor, o link vence
    # junto com a reserva e aceita um pagamento só.
    INFINITEPAY_API_KEY = os.getenv("INFINITEPAY_API_KEY", "").strip()
    # Segredo entre o Node e o Flask (feature 310, revisão): só a requisição que traz este valor
    # em `X-Manto-Proxy-Secret` tem o `X-Manto-Client-Ip` aceito. O backend tem URL pública
    # (*.onrender.com); sem a prova, quem chamasse direto trocava o cabeçalho a cada requisição e
    # escapava de todo limite — o de login inclusive. Mesmo valor nos dois serviços do Render.
    MANTO_PROXY_SECRET = os.getenv("MANTO_PROXY_SECRET", "").strip()

    # WhatsApp pela Cloud API da Meta (feature 325 — Conversas). Os quatro primeiros são o
    # mínimo para o módulo existir; vazios = webhook 404, envio recusado, menu oculto, aviso no
    # log da subida (Princípio XIV). Segredos só por env (`render.yaml`, `sync: false`), nunca no
    # `SiteSetting`, que vai para o backup e para o espelho. O WABA_ID só serve para listar modelos.
    WHATSAPP_ACCESS_TOKEN = os.getenv("WHATSAPP_ACCESS_TOKEN", "").strip()
    WHATSAPP_APP_SECRET = os.getenv("WHATSAPP_APP_SECRET", "").strip()
    WHATSAPP_VERIFY_TOKEN = os.getenv("WHATSAPP_VERIFY_TOKEN", "").strip()
    WHATSAPP_PHONE_NUMBER_ID = os.getenv("WHATSAPP_PHONE_NUMBER_ID", "").strip()
    WHATSAPP_WABA_ID = os.getenv("WHATSAPP_WABA_ID", "").strip()
    # Versão fixa da Graph API (research R1): revisar uma vez por ano, nunca "a mais nova" solta.
    WHATSAPP_GRAPH_VERSION = os.getenv("WHATSAPP_GRAPH_VERSION", "v26.0").strip()
    WHATSAPP_GRAPH_BASE = os.getenv("WHATSAPP_GRAPH_BASE", "https://graph.facebook.com").rstrip("/")
    WHATSAPP_SUPPRESS_SEND = _suppress_whatsapp()
    # Costura do verify: processa o aviso na própria requisição em vez de numa thread.
    WHATSAPP_AVISO_SINCRONO = os.getenv("WHATSAPP_AVISO_SINCRONO", "").lower() == "true"
    # Intervalo da consulta periódica da tela (s): devolvido no payload, a tela obedece.
    WHATSAPP_POLL_SEGUNDOS = int(os.getenv("WHATSAPP_POLL_SEGUNDOS", "5"))
    # Instagram Direct pela Página do Facebook (feature 330). O app da Meta é o MESMO do WhatsApp:
    # o aviso usa o WHATSAPP_APP_SECRET e o WHATSAPP_VERIFY_TOKEN. Aqui só o token da Página (ou de
    # um usuário do sistema do portfólio com a Página atribuída) e os ids da Página e da conta.
    # Vazios = canal desligado (webhook 404, envio recusado, filtro oculto) — Princípio XIV.
    INSTAGRAM_ACCESS_TOKEN = os.getenv("INSTAGRAM_ACCESS_TOKEN", "").strip()
    INSTAGRAM_PAGE_ID = os.getenv("INSTAGRAM_PAGE_ID", "").strip()
    INSTAGRAM_ACCOUNT_ID = os.getenv("INSTAGRAM_ACCOUNT_ID", "").strip()
    # Feature 334: a consulta da campanha do anúncio (Graph `/{ad_id}?fields=campaign`). Vazio usa o
    # WHATSAPP_ACCESS_TOKEN (o usuário do sistema do portfólio, que precisa de `ads_read`); sem os dois,
    # a consulta fica desligada e só o anúncio é registrado.
    META_ANUNCIOS_TOKEN = os.getenv("META_ANUNCIOS_TOKEN", "").strip()
    # Avisos no celular (feature 332, Web Push com VAPID). O par de chaves é da Plataforma, gerado
    # por `flask webpush-chaves` e colado no painel; vazio = desligado (Princípio XIV). O contato
    # vai no token VAPID para o serviço de avisos saber a quem reclamar.
    WEB_PUSH_VAPID_PUBLICA = os.getenv("WEB_PUSH_VAPID_PUBLICA", "").strip()
    WEB_PUSH_VAPID_PRIVADA = os.getenv("WEB_PUSH_VAPID_PRIVADA", "").strip()
    WEB_PUSH_CONTATO = os.getenv("WEB_PUSH_CONTATO", "mailto:contato@mantoproducoes.com.br").strip()
    WEB_PUSH_SUPPRESS = _suppress_push()
    # Entrega na hora, sem a thread própria (para o verify, como o WHATSAPP_AVISO_SINCRONO).
    WEB_PUSH_SINCRONO = os.getenv("WEB_PUSH_SINCRONO", "").lower() == "true"
    # Avisos no aplicativo de celular (feature 386): o JSON da conta de serviço do Firebase, subido
    # pelo dono como Secret File `fcm.json` no `manto-backend` (o Render põe o arquivo em
    # `/etc/secrets/`). Arquivo ausente = canal do app desligado, Web Push segue (Princípio XIV). A
    # trava `WEB_PUSH_SUPPRESS` vale para os dois canais.
    FCM_CREDENCIAIS_ARQUIVO = (
        os.getenv("FCM_CREDENCIAIS_ARQUIVO", "").strip() or "/etc/secrets/fcm.json"
    )
    # Pasta da mídia das conversas — irmã de `UPLOAD_FOLDER` pelo mesmo motivo da 205/261: foto,
    # áudio e comprovante de cliente nunca viram URL de bucket público; só saem pelo endpoint com
    # gate. Default em `create_app` (`instance/conversas_midia`).
    CONVERSAS_MEDIA_FOLDER = os.getenv("CONVERSAS_MEDIA_FOLDER", "")

    # Token do agente auditor financeiro (feature 221). Sem valor configurado, os endpoints
    # `/api/audit-agent/*` respondem 404 para tudo — mesmo racional do webhook da InfinitePay.
    AUDIT_AGENT_TOKEN = os.getenv("AUDIT_AGENT_TOKEN", "")
    # Agente de marketing (feature 256): mesmo molde — sem o env, os endpoints
    # `/api/marketing-agent/*` respondem 404 (interruptor geral).
    MARKETING_AGENT_TOKEN = os.getenv("MARKETING_AGENT_TOKEN", "")

    # Pasta dos vídeos gravados (feature 205, FR-038e). **Fora** de `UPLOAD_FOLDER` de propósito:
    # `/uploads/<path>` é uma rota servida (ainda que com login de staff) e, com `USE_S3=true`,
    # `save_file` devolveria uma URL de bucket público. Um vídeo em que o nome da criança é dito em
    # voz alta não pode depender de o endereço não vazar — ele só sai pelo endpoint que valida.
    VIRTUAL_VIDEO_FOLDER = os.getenv("VIRTUAL_VIDEO_FOLDER", "")

    # Pasta das entregas de mídia das tags NFC (feature 261) — mesmo motivo do
    # `VIRTUAL_VIDEO_FOLDER` da 205: **fora** de `UPLOAD_FOLDER` de propósito. `/uploads/<path>`
    # exige login (`@login_required`) e a página `/nfc/<code>` é pública, sem sessão — o arquivo só
    # pode sair pelo endpoint que revalida tag e entrega ativas a cada requisição.
    NFC_MEDIA_FOLDER = os.getenv("NFC_MEDIA_FOLDER", "")

    # Object Storage — AWS S3 ou Cloudflare R2
    USE_S3           = os.getenv("USE_S3", "false").lower() == "true"
    S3_BUCKET        = os.getenv("S3_BUCKET", "")
    S3_REGION        = os.getenv("S3_REGION", "auto")
    AWS_ACCESS_KEY   = os.getenv("AWS_ACCESS_KEY_ID", "")
    AWS_SECRET_KEY   = os.getenv("AWS_SECRET_ACCESS_KEY", "")
    # Cloudflare R2: preencha os dois abaixo. Para AWS S3: deixe vazios.
    S3_ENDPOINT_URL  = os.getenv("S3_ENDPOINT_URL", "")   # https://<id>.r2.cloudflarestorage.com
    S3_PUBLIC_URL    = os.getenv("S3_PUBLIC_URL", "")      # https://pub-<id>.r2.dev

    # Google OAuth — URL de callback para produção
    GOOGLE_OAUTH_REDIRECT_URI = os.getenv("GOOGLE_OAUTH_REDIRECT_URI", "")

    # Google Maps — distância para calculadora de orçamento (opcional)
    GOOGLE_MAPS_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY", "")

    # Google Sheets — importação de talentos via formulário
    TALENTS_SPREADSHEET_ID = os.getenv("TALENTS_SPREADSHEET_ID", "1A_bXqUP21HR1RWS8AVBmj1oPgjhIWBaFfYxeqX17Ric")
    TALENTS_SHEET_NAME     = os.getenv("TALENTS_SHEET_NAME", "Respostas")
    TALENTS_SYNC_INTERVAL  = int(os.getenv("TALENTS_SYNC_INTERVAL", "900"))  # segundos (padrão: 15 min)

    # Sincronização automática da agenda com o Google Calendar (cron interno)
    CALENDAR_SYNC_INTERVAL = int(os.getenv("CALENDAR_SYNC_INTERVAL", "600"))  # segundos (padrão: 10 min)

    # Google Drive — pasta de figurinos para sync
    FIGURINO_DRIVE_FOLDER_ID = os.getenv("FIGURINO_DRIVE_FOLDER_ID", "")


class DevelopmentConfig(Config):
    DEBUG = True
    SESSION_COOKIE_SECURE = False


class ProductionConfig(Config):
    DEBUG = False
    SESSION_COOKIE_SECURE   = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    PREFERRED_URL_SCHEME    = "https"

    # Domínio do cookie de sessão (feature 144). Para a SPA React em outro subdomínio
    # (ex.: beta.mantoproducoes.com.br) autenticar contra a API (app.mantoproducoes.com.br),
    # o cookie precisa valer para todo o domínio registrável — defina o env
    # SESSION_COOKIE_DOMAIN=".mantoproducoes.com.br". Como app.* e beta.* são o MESMO site
    # (mesmo eTLD+1), SameSite="Lax" já deixa o cookie ser enviado no fetch entre eles — NÃO
    # é preciso SameSite="None". Ausente (ex.: dev/localhost) = cookie host-only, como hoje.
    # ATENÇÃO: definir isto amplia o alcance do cookie de sessão do ERP atual para todos os
    # subdomínios — só use subdomínios confiáveis sob este domínio.
    #
    # ATENÇÃO MAIOR (feature 295): DESLIGAR esta variável não recolhe o cookie que ela já criou.
    # O beta saiu do ar, a variável foi removida do painel, e todo navegador que tinha logado
    # naquele período continuou guardando um `session` de domínio `.mantoproducoes.com.br` que o
    # servidor nunca mais conseguiu sobrescrever. Ele viaja junto do cookie host-only e chega
    # ANTES dele, e o Werkzeug lê o primeiro — a pessoa loga, a requisição seguinte responde 401,
    # e não há login que resolva. Só apagar cookie no inspetor do navegador, o que nenhum artista
    # do portal vai fazer. Por isso trocar o domínio do cookie de sessão é mudança de duas partes:
    # muda-se aqui E inscreve-se o domínio antigo em `Config.SESSION_COOKIE_DOMINIOS_OBSOLETOS`.
    SESSION_COOKIE_DOMAIN = os.getenv("SESSION_COOKIE_DOMAIN") or None

    # PostgreSQL — obrigatório em produção
    # DATABASE_URL deve ser definida no .env
    # pool_size/max_overflow explícitos: sem eles valem os defaults do SQLAlchemy (5 + 10), que
    # ficam APERTADOS depois que o gunicorn passou a 12 threads por worker (`startCommand` do render.yaml). Cada
    # worker consome conexões por 12 threads de requisição MAIS as 6 threads de background
    # (`_start_*` no fim de create_app), ou seja até 18 usuários simultâneos do pool. 10 + 10 = 20
    # cobre isso com folga; × 3 workers = 60 conexões no pior caso. Um download de mídia segura a
    # conexão durante TODA a transferência (a sessão só é devolvida no teardown, que roda depois
    # do último byte) — por isso o pool tem que acompanhar as threads.
    # `scripts/validar_startcommand.py` confere esta coerência automaticamente.
    SQLALCHEMY_ENGINE_OPTIONS = {
        "pool_pre_ping": True,
        "pool_recycle": 300,
        "pool_size": 10,
        "max_overflow": 10,
    }


_env = os.getenv("FLASK_ENV", "development")
Config = ProductionConfig if _env == "production" else DevelopmentConfig
