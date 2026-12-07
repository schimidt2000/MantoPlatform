"""verify_376 — batida fora do horário pede o motivo, e o celular lembra a hora de bater.

Cenários (spec §Verificação; "DEVE falhar" = a recusa é o que se prova):
 1. Função pura: diferença e sentido nos quatro casos, no limite e um minuto além.
 2. Saída 60 min antes, sem motivo (e entrada antes, entrada depois, saída depois).  (DEVE falhar)
 3. A mesma saída com motivo: 201 e o motivo gravado.
 4. Saída 10 min antes com motivo (de 501 caracteres) enviado: 201 e o motivo NÃO é gravado.
 5. Motivo só com espaços (409) e com 501 caracteres fora do limite (400).          (DEVE falhar)
 6. Ausência de trecho aceita desloca o previsto.
 7. Saída no evento e almoço fora de qualquer horário não pedem motivo.
 8. Fora do local e fora do horário: a recusa é a do local, com tentativa.           (DEVE falhar)
 9. Pendências do RH: batida a ver com o motivo; marcada como vista, some.
10. Mês da pessoa: o motivo vem na marcação, para o RH e para a própria pessoa.
11. Limite configurável: 5 passa a pedir; 3 e 200 recusados (400); não RH, 403.     (DEVE falhar)
12. Função pura dos lembretes: a tabela de casos.
13. Janela de 20 minutos.
14. Ciclo com relógio trocado: um envio dublado por lembrete devido; linha gravada.
15. Segundo ciclo no mesmo minuto e inserção em dobro.                              (DEVE falhar)
16. Horário do almoço configurável; hora inválida recusada.                         (DEVE falhar)
17. Registro do aparelho por quem tem jornada e não é das Conversas.
18. Registro por quem não tem jornada nem papel das Conversas.                      (DEVE falhar)
19. Entrega por público: lembrete chega ao Figurino; aviso de conversa, não.
20. Desligar e religar os lembretes.
21. Almoço descontado à vista no dia.
22. Limpeza.

Reaproveita a semente, os dublês (relógio do RH e mapa) e a limpeza do ``verify_363.py`` (pessoas
``__v363_*``), como o ``verify_363b.py``; por isso os verifies do ponto nunca rodam ao mesmo tempo.
Nada sai da máquina: ``webpush.enviar`` é um dublê que registra cada envio, o ``requests`` do webpush
levanta, e um disjuntor derruba qualquer conexão que não seja local. Os aparelhos de teste têm
endpoint ``https://fcm.googleapis.com/fcm/send/__v376_*``. Funções e módulos que ainda não existem
são importados dentro do cenário, para cada um falhar sozinho.

Rodar (PowerShell, na raiz da worktree)::

    $env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'
    $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
    .venv\\Scripts\\python.exe specs\\376-ponto-justificativa-lembretes\\verify_376.py

``--manter`` pula a limpeza final (as regras do ponto voltam ao que eram mesmo assim).
"""

from __future__ import annotations

import os
import socket
import sys
import types
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import replace
from datetime import date, datetime, time, timedelta
from pathlib import Path

# ── disjuntor de rede: só o Postgres local ──────────────────────────────────────────────────────
_ESCAPES: list[str] = []
_LOCAIS = ("localhost", "127.0.0.1", "::1")
_connect_original = socket.socket.connect
_create_connection_original = socket.create_connection


def _host_de(endereco) -> str:
    return str(endereco[0]) if isinstance(endereco, tuple) and endereco else str(endereco)


def _connect_local(self, endereco):
    if _host_de(endereco) not in _LOCAIS:
        _ESCAPES.append(_host_de(endereco))
        raise OSError(f"verify 376: conexão de saída bloqueada para {_host_de(endereco)}")
    return _connect_original(self, endereco)


def _create_connection_local(endereco, *args, **kwargs):
    if _host_de(endereco) not in _LOCAIS:
        _ESCAPES.append(_host_de(endereco))
        raise OSError(f"verify 376: conexão de saída bloqueada para {_host_de(endereco)}")
    return _create_connection_original(endereco, *args, **kwargs)


socket.socket.connect = _connect_local
socket.create_connection = _create_connection_local

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "363-ponto-digital"))

import verify_363 as v  # noqa: E402
from cryptography.hazmat.primitives import serialization  # noqa: E402
from cryptography.hazmat.primitives.asymmetric import ec  # noqa: E402
from sqlalchemy import text  # noqa: E402
from sqlalchemy.exc import IntegrityError  # noqa: E402

from app import db  # noqa: E402
from app.push import webpush  # noqa: E402
from app.rh import constantes as K  # noqa: E402
from app.rh import ponto_calculo  # noqa: E402
from app.rh.ponto_calculo import AusenciaNoDia, Batida, Contexto, Previsto  # noqa: E402

PREFIX = "__v376_"
ENDPOINT = "https://fcm.googleapis.com/fcm/send/" + PREFIX
A_2_KM = (-23.568000, -46.630000)
MOTIVO = "Consulta do meu filho, combinei com o João"
REGRAS_PADRAO = (K.JUSTIFICAR_APOS_PADRAO_MIN, K.LEMBRETE_ALMOCO_PADRAO)

app = v.app
_garante = v._garante
estado: dict = {}

# ── push destravado só dentro dos cenários de lembrete; a entrega é um dublê ─────────────────────
# A trava que o banco local deriva sozinho (FR-020), lida antes de o verify mexer na configuração.
SUPRESSAO_DERIVADA = app.config.get("WEB_PUSH_SUPPRESS")
VAPID_PUBLICA, VAPID_PRIVADA = webpush.gerar_chaves()
app.config.update(
    WEB_PUSH_VAPID_PUBLICA=VAPID_PUBLICA,
    WEB_PUSH_VAPID_PRIVADA=VAPID_PRIVADA,
    WEB_PUSH_SINCRONO=True,
    WEB_PUSH_SUPPRESS=True,
)

ENVIOS: list[dict] = []
_REAIS = {"enviar": webpush.enviar, "requests": webpush.requests}


def _enviar_dublado(aparelho, corpo, chaves, *, ttl=None, urgencia=None, **_resto) -> None:
    """O serviço de avisos de mentira: registra o que seria entregue e aceita."""
    ENVIOS.append(
        {
            "endpoint": aparelho["endpoint"],
            "user_id": aparelho.get("user_id"),
            "corpo": dict(corpo),
            "ttl": ttl,
        }
    )


def _rede_proibida(url, *args, **kwargs):
    _ESCAPES.append(str(url))
    raise OSError(f"verify 376: POST real bloqueado para {url}")


webpush.enviar = _enviar_dublado
webpush.requests = types.SimpleNamespace(
    post=_rede_proibida, RequestException=_REAIS["requests"].RequestException
)


@contextmanager
def _push_ligado() -> Iterator[None]:
    app.config["WEB_PUSH_SUPPRESS"] = False
    try:
        yield
    finally:
        app.config["WEB_PUSH_SUPPRESS"] = True


# ── ajudantes ───────────────────────────────────────────────────────────────────────────────────


def _escrever(sql: str, **params) -> None:
    with v._externo.begin() as conn:
        conn.execute(text(sql), params)


def _hhmm(quando: datetime) -> str:
    return quando.strftime("%H:%M")


def _em(dia: date, hora: str, segundos: int = 0) -> datetime:
    h, m = (int(p) for p in hora.split(":"))
    return datetime.combine(dia, time(h, m, segundos))


def _erro(r) -> dict:
    return (r.get_json() or {}).get("error") or {}


def bater(chave: str, tipo: str, posicao=v.DENTRO_DA_SEDE, *, motivo=None, evento=None):
    corpo = {"tipo": tipo, "precisao_m": 20}
    if posicao is not None:
        corpo["lat"], corpo["lng"] = float(posicao[0]), float(posicao[1])
    if motivo is not None:
        corpo["justificativa"] = motivo
    if evento is not None:
        corpo["event_id"] = evento
    return v.api(chave, "POST", "/api/ponto/marcacoes", json=corpo)


def _bate(dia: date, hora: str, tipo: str, **kw):
    """Bate como a luci às ``hora`` de ``dia``, esperando 201."""
    v.agora_e(dia, hora)
    r = bater("luci", tipo, **kw)
    _garante(
        r.status_code == 201,
        f"{tipo} às {hora} de {dia}: esperava 201, veio {r.status_code} "
        f"{r.get_data(as_text=True)[:200]}",
    )
    return r.get_json()["marcacao"]


def _pede_motivo(r, rotulo: str) -> dict:
    _garante(
        r.status_code == 409 and v.codigo(r) == K.RECUSA_JUSTIFICATIVA,
        f"{rotulo}: esperava 409 {K.RECUSA_JUSTIFICATIVA}, veio {r.status_code} {v.codigo(r)}",
    )
    return _erro(r)


def _marcacoes(dia: date) -> list:
    return v._no_banco(
        "SELECT id, tipo, marcado_em, justificativa, event_id FROM ponto_marcacoes "
        "WHERE user_id = :u AND dia = :d AND anulada_em IS NULL ORDER BY marcado_em, id",
        u=v.estado["luci"],
        d=dia,
    )


def _justificativa(marcacao_id: int):
    return v._um("SELECT justificativa FROM ponto_marcacoes WHERE id = :i", i=marcacao_id)[0]


def _regras_no_banco() -> tuple:
    return tuple(
        v._um(
            "SELECT ponto_justificar_apos_min, ponto_lembrete_almoco FROM site_settings WHERE id = 1"
        )
    )


def _por_regras(justificar: int, almoco: time) -> None:
    _escrever(
        "UPDATE site_settings SET ponto_justificar_apos_min = :j, ponto_lembrete_almoco = :a "
        "WHERE id = 1",
        j=justificar,
        a=almoco,
    )


def _chaves_do_aparelho() -> dict:
    privada = ec.generate_private_key(ec.SECP256R1())
    ponto = privada.public_key().public_bytes(
        serialization.Encoding.X962, serialization.PublicFormat.UncompressedPoint
    )
    return {"p256dh": webpush.b64_codificar(ponto), "auth": webpush.b64_codificar(os.urandom(16))}


def _aparelho_no_banco(pessoa: str, sufixo: str) -> None:
    """Grava um aparelho direto no banco (não depende do gate do cenário 17)."""
    chaves = _chaves_do_aparelho()
    _escrever(
        "INSERT INTO push_assinaturas (user_id, endpoint, p256dh, auth, created_at) "
        "VALUES (:u, :e, :p, :a, now()) ON CONFLICT (endpoint) DO UPDATE SET user_id = :u",
        u=v.estado[pessoa],
        e=ENDPOINT + sufixo,
        p=chaves["p256dh"],
        a=chaves["auth"],
    )


def _aparelhos_da_luci() -> int:
    return v._um("SELECT count(*) FROM push_assinaturas WHERE user_id = :u", u=v.estado["luci"])[0]


def _lembretes(dia: date) -> list[str]:
    linhas = v._no_banco(
        "SELECT tipo FROM ponto_lembretes WHERE user_id = :u AND dia = :d ORDER BY id",
        u=v.estado["luci"],
        d=dia,
    )
    return [t for (t,) in linhas]


def _pessoas_de_teste() -> list[int]:
    return [v.estado[p] for p in ("rh", "luci", "colega", "semjornada")]


def _ciclo(dia: date, hora: str, *, push: bool = True) -> tuple[int, list[dict]]:
    """Uma passada da rotina dos lembretes com o relógio em ``dia`` às ``hora``, push destravado
    (ou não) e entrega dublada, olhando só as pessoas de teste (``user_ids``: o espelho pode ter
    aparelhos e jornadas reais). Devolve o que o ciclo diz ter mandado e os envios à luci."""
    from app.rh import lembrete_ops

    agora = v.agora_e(dia, hora)
    antes = len(ENVIOS)
    with app.app_context():
        if push:
            with _push_ligado():
                n = lembrete_ops.ciclo(agora=agora, user_ids=_pessoas_de_teste())
        else:
            n = lembrete_ops.ciclo(agora=agora, user_ids=_pessoas_de_teste())
    novos = ENVIOS[antes:]
    return n, [e for e in novos if e["user_id"] == v.estado["luci"]]


def _tags(envios: list[dict]) -> list[str]:
    return [e["corpo"].get("tag") for e in envios]


def _dia_de(meu_ou_rh: dict, dia: date) -> dict:
    return next(d for d in meu_ou_rh["mes"]["dias"] if d["dia"] == dia.isoformat())


def _a_ver_da_luci(dia: date) -> list[dict]:
    return [
        i
        for i in v.pendencias()
        if i["tipo"] == K.PENDENCIA_BATIDA_A_REVER
        and i["pessoa"]["id"] == v.estado["luci"]
        and i["dia"] == dia.isoformat()
    ]


# ── preparação e limpeza ────────────────────────────────────────────────────────────────────────


def _dias_da_jornada() -> list[dict]:
    """Todos os dias das 9h às 17h com 1 h de intervalo, menos o dia da semana do evento: ali a
    saída prevista é 1 h depois do início do evento, longe da saída no evento (cenário 7)."""
    inicio = v.estado["inicio"]
    do_evento = {
        "entrada": _hhmm(inicio - timedelta(hours=6)),
        "saida": _hhmm(inicio + timedelta(hours=1)),
        "intervalo_min": 60,
    }
    comum = {"entrada": "09:00", "saida": "17:00", "intervalo_min": 60}
    return [{"dia": n, **(do_evento if n == v.D().weekday() else comum)} for n in range(7)]


def _limpar_376() -> None:
    """O que é só deste verify: aparelhos de teste, lembretes gravados na rodada e pessoas
    ``__v376_*``. O resto (pessoas ``__v363_*`` e tudo delas) é do ``v.limpar``."""
    _escrever("DELETE FROM push_assinaturas WHERE endpoint LIKE :p", p=ENDPOINT + "%")
    _escrever(
        "DELETE FROM ponto_lembretes WHERE user_id IN "
        "(SELECT id FROM users WHERE email LIKE :a OR email LIKE :b)",
        a=f"{v.PREFIX}%",
        b=f"{PREFIX}%",
    )
    if "lembretes_ate" in estado:
        _escrever("DELETE FROM ponto_lembretes WHERE id > :i", i=estado["lembretes_ate"])
    with app.app_context():
        from app.models import User

        db.session.rollback()
        for user in User.query.filter(User.email.like(f"{PREFIX}%")).all():
            user.roles.clear()
            db.session.delete(user)
        db.session.commit()


def _restaurar_regras() -> None:
    if "regras_antes" in estado:
        _por_regras(*estado["regras_antes"])


def preparar() -> None:
    with app.app_context():
        _garante(app.config.get("MAIL_SUPPRESS_SEND") is True, "MAIL_SUPPRESS_SEND desligado")
    _garante(SUPRESSAO_DERIVADA is True, "o banco local não travou o aviso no celular sozinho")
    _limpar_376()
    v.preparar()
    estado["regras_antes"] = _regras_no_banco()
    estado["lembretes_ate"] = v._um("SELECT coalesce(max(id), 0) FROM ponto_lembretes")[0]
    _por_regras(*REGRAS_PADRAO)
    v.api(
        "rh",
        "PUT",
        "/api/rh/sede",
        esperado=200,
        json={"lat": v.SEDE[0], "lng": v.SEDE[1], "raio_sede_m": 300, "raio_evento_m": 500},
    )
    v.api(
        "rh",
        "POST",
        f"/api/rh/pessoas/{v.estado['luci']}/jornadas",
        esperado=201,
        json={"inicio_em": v.D(-60).isoformat(), "dias": _dias_da_jornada()},
    )
    # A ficha da luci é a que assumiu a vaga livre do evento (v.preparar): ela está na escala.
    v.api(
        "rh",
        "PATCH",
        f"/api/rh/pessoas/{v.estado['luci']}",
        esperado=200,
        json={"talent_id": v.estado["talento"]},
    )
    _aparelho_no_banco("luci", "luci")
    # Um dia por cenário, nunca no dia da semana do evento (lá a jornada é outra).
    uteis = [v.D(-k) for k in range(1, 30) if k % 7]
    for chave, dia in zip(
        ("A", "B", "C", "E", "F", "G", "N", "N2", "N3", "N4", "N5", "N6", "N7", "H"),
        uteis,
        strict=False,
    ):
        estado[chave] = dia


# ───────────────────────────── História 1 — o motivo na batida ─────────────────────────────


def cen_01_funcao_pura_fora_do_horario() -> None:
    from app.rh.ponto_calculo import fora_do_horario

    dia = date(2026, 11, 10)
    ctx = Contexto(dia=dia, hoje=dia, previsto=Previsto(time(9), time(17), 60))
    nove, cinco = datetime.combine(dia, time(9)), datetime.combine(dia, time(17))
    casos = [
        (K.TIPO_ENTRADA, _em(dia, "08:44"), (nove, 16, K.SENTIDO_ANTES)),
        (K.TIPO_ENTRADA, _em(dia, "08:45"), None),
        (K.TIPO_ENTRADA, _em(dia, "09:15"), None),
        (K.TIPO_ENTRADA, _em(dia, "09:16"), (nove, 16, K.SENTIDO_DEPOIS)),
        (K.TIPO_SAIDA, _em(dia, "16:44"), (cinco, 16, K.SENTIDO_ANTES)),
        (K.TIPO_SAIDA, _em(dia, "16:45"), None),
        # Hora truncada no minuto: 16:45:59 está a 15 minutos, não a 14 (research R-2).
        (K.TIPO_SAIDA, _em(dia, "16:45", 59), None),
        (K.TIPO_SAIDA, _em(dia, "17:15"), None),
        (K.TIPO_SAIDA, _em(dia, "17:16"), (cinco, 16, K.SENTIDO_DEPOIS)),
        (K.TIPO_SAIDA, _em(dia, "16:00"), (cinco, 60, K.SENTIDO_ANTES)),
    ]
    for tipo, quando, esperado in casos:
        r = fora_do_horario(ctx, tipo, quando, 15)
        if esperado is None:
            _garante(r is None, f"{tipo} às {quando:%H:%M:%S} não devia pedir motivo: {r}")
            continue
        previsto, diferenca, sentido = esperado
        _garante(
            r is not None
            and r.previsto == previsto
            and r.diferenca_min == diferenca
            and r.sentido == sentido,
            f"{tipo} às {quando:%H:%M}: esperava {esperado}, veio {r}",
        )
    # O limite é parâmetro (FR-008).
    r = fora_do_horario(ctx, K.TIPO_SAIDA, _em(dia, "16:50"), 5)
    _garante(
        r is not None and r.diferenca_min == 10 and r.sentido == K.SENTIDO_ANTES,
        f"limite 5: {r}",
    )
    _garante(fora_do_horario(ctx, K.TIPO_SAIDA, _em(dia, "16:50"), 15) is None, "limite 15")
    # Almoço nunca pede (FR-005).
    for tipo in (K.TIPO_ALMOCO_SAIDA, K.TIPO_ALMOCO_VOLTA):
        _garante(fora_do_horario(ctx, tipo, _em(dia, "06:00"), 15) is None, f"{tipo} pediu motivo")
    # Sem previsto e dia coberto: nada a comparar.
    cobertos = {
        "sem previsto": replace(ctx, previsto=None),
        "férias": replace(ctx, em_ferias=True),
        "sem expediente": replace(ctx, sem_expediente=True),
        "ausência de dia inteiro": replace(ctx, ausencias=[AusenciaNoDia(True)]),
    }
    for rotulo, coberto in cobertos.items():
        r = fora_do_horario(coberto, K.TIPO_ENTRADA, _em(dia, "06:00"), 15)
        _garante(r is None, f"{rotulo}: não devia pedir motivo: {r}")
    # Ausência de trecho aceita desloca o previsto (FR-003).
    trecho = replace(ctx, ausencias=[AusenciaNoDia(True, time(9), time(11))])
    _garante(fora_do_horario(trecho, K.TIPO_ENTRADA, _em(dia, "11:05"), 15) is None, "trecho")
    r = fora_do_horario(trecho, K.TIPO_ENTRADA, _em(dia, "09:00"), 15)
    _garante(
        r is not None and r.previsto == datetime.combine(dia, time(11)) and r.diferenca_min == 120,
        f"o previsto do trecho devia ser 11:00: {r}",
    )


def cen_02_saida_antes_sem_motivo() -> None:
    dia = estado["A"]
    v.agora_e(dia, "08:00")
    _pede_motivo(bater("luci", K.TIPO_ENTRADA), "entrada às 08:00 sem motivo")
    v.agora_e(dia, "09:40")
    _pede_motivo(bater("luci", K.TIPO_ENTRADA), "entrada às 09:40 sem motivo")
    _bate(dia, "09:00", K.TIPO_ENTRADA)
    v.agora_e(dia, "17:40")
    _pede_motivo(bater("luci", K.TIPO_SAIDA), "saída às 17:40 sem motivo")
    v.agora_e(dia, "16:00")
    erro = _pede_motivo(bater("luci", K.TIPO_SAIDA, motivo=None), "saída às 16:00 sem motivo")
    extras = {k: erro.get(k) for k in ("previsto", "agora", "diferenca_min", "sentido")}
    _garante(
        extras == {"previsto": "17:00", "agora": "16:00", "diferenca_min": 60, "sentido": "antes"},
        f"extras da recusa: {extras}",
    )
    _garante(
        [m[1] for m in _marcacoes(dia)] == [K.TIPO_ENTRADA], "a batida recusada virou marcação"
    )
    _garante(v._tentativas("luci", dia) == [], "a recusa do motivo virou tentativa")


def cen_03_saida_com_motivo() -> None:
    dia = estado["A"]
    v.agora_e(dia, "16:00")
    r = bater("luci", K.TIPO_SAIDA, motivo=MOTIVO)
    _garante(r.status_code == 201, f"saída com motivo: {r.status_code} {v.codigo(r)}")
    marcacao = r.get_json()["marcacao"]
    estado["justificada"] = marcacao["id"]
    _garante(
        marcacao.get("justificativa") == MOTIVO, f"a resposta devia trazer o motivo: {marcacao}"
    )
    _garante(_justificativa(marcacao["id"]) == MOTIVO, "o motivo não foi gravado no banco")


def cen_04_motivo_desnecessario() -> None:
    dia = estado["B"]
    _bate(dia, "09:00", K.TIPO_ENTRADA)
    # Motivo dispensável e longo demais: o tamanho só é validado quando o motivo é exigido.
    marcacao = _bate(dia, "16:50", K.TIPO_SAIDA, motivo="x" * (K.JUSTIFICATIVA_MAXIMO + 1))
    estado["sem_motivo"] = marcacao["id"]
    _garante(_justificativa(marcacao["id"]) is None, "motivo desnecessário foi gravado (FR-007)")
    _garante(
        "justificativa" in marcacao and marcacao["justificativa"] is None,
        f"a marcação devia trazer justificativa nula: {marcacao}",
    )
    # Toque duplo: devolve a mesma, com ou sem motivo no segundo envio.
    v.agora_e(dia, "16:51")
    r = bater("luci", K.TIPO_SAIDA, motivo="de novo")
    _garante(
        r.status_code == 200 and r.get_json()["marcacao"]["id"] == marcacao["id"],
        f"toque duplo: {r.status_code}",
    )


def cen_05_motivo_invalido() -> None:
    dia = estado["C"]
    _bate(dia, "09:00", K.TIPO_ENTRADA)
    v.agora_e(dia, "16:00")
    _pede_motivo(bater("luci", K.TIPO_SAIDA, motivo="    "), "motivo só com espaços")
    r = bater("luci", K.TIPO_SAIDA, motivo="x" * (K.JUSTIFICATIVA_MAXIMO + 1))
    _garante(
        r.status_code == 400 and "justificativa" in (_erro(r).get("fields") or {}),
        f"motivo com 501 caracteres: esperava 400 em fields.justificativa, veio {r.status_code} "
        f"{_erro(r)}",
    )
    _garante([m[1] for m in _marcacoes(dia)] == [K.TIPO_ENTRADA], "a recusa gravou a saída")
    _garante(v._tentativas("luci", dia) == [], "a recusa do motivo virou tentativa")
    marcacao = _bate(dia, "16:00", K.TIPO_SAIDA, motivo="y" * K.JUSTIFICATIVA_MAXIMO)
    _garante(_justificativa(marcacao["id"]) == "y" * 500, "500 caracteres devia caber")


def cen_06_trecho_desloca_o_previsto() -> None:
    dia = estado["E"]
    v.agora_e(dia, "08:00")
    ausencia = v.api(
        "luci",
        "POST",
        "/api/ponto/ausencias",
        esperado=201,
        content_type="multipart/form-data",
        data={
            "tipo": K.AUSENCIA_COMBINADA,
            "inicio": dia.isoformat(),
            "fim": dia.isoformat(),
            "hora_inicio": "09:00",
            "hora_fim": "11:00",
            "motivo": "consulta",
        },
    ).get_json()["ausencia"]["id"]
    v.api(
        "rh", "POST", f"/api/rh/ausencias/{ausencia}/decidir", esperado=200, json={"aceitar": True}
    )
    # Controle: com o previsto já em 11:00, a entrada às 09:00 está 2 h antes.
    v.agora_e(dia, "09:00")
    erro = _pede_motivo(bater("luci", K.TIPO_ENTRADA), "entrada às 09:00 com o trecho aceito")
    _garante(erro.get("previsto") == "11:00", f"o previsto devia ser 11:00: {erro}")
    marcacao = _bate(dia, "11:05", K.TIPO_ENTRADA)
    _garante(_justificativa(marcacao["id"]) is None, "entrada no fim do trecho guardou motivo")


def cen_07_sem_motivo_no_evento_e_no_almoco() -> None:
    fim = v.estado["fim"]
    v.agora_e(v.D(), _hhmm(fim + timedelta(minutes=5)))
    r = bater("luci", K.TIPO_SAIDA, v.LOCAL_DO_EVENTO, evento=v.estado["evento"])
    _garante(
        r.status_code == 201,
        f"saída no evento devia entrar sem motivo: {r.status_code} {v.codigo(r)}",
    )
    marcacao = r.get_json()["marcacao"]
    _garante(
        "justificativa" in marcacao and marcacao["justificativa"] is None,
        f"a marcação devia trazer justificativa nula: {marcacao}",
    )
    linhas = _marcacoes(v.D())
    _garante(
        [m[1] for m in linhas] == [K.TIPO_SAIDA] and linhas[0][4] == v.estado["evento"],
        f"marcações do dia do evento: {linhas}",
    )
    # Almoço fora de qualquer horário (jornada 09:00–17:00): a regra do motivo é só da entrada e da
    # saída, então a saída para o almoço às 09:20 e a volta às 16:40 entram sem motivo.
    dia = estado["H"]
    _bate(dia, "09:00", K.TIPO_ENTRADA)
    for hora, tipo in (("09:20", K.TIPO_ALMOCO_SAIDA), ("16:40", K.TIPO_ALMOCO_VOLTA)):
        v.agora_e(dia, hora)
        r = bater("luci", tipo)
        _garante(
            r.status_code == 201,
            f"{tipo} às {hora} devia entrar sem motivo: {r.status_code} {v.codigo(r)}",
        )
        marcacao = r.get_json()["marcacao"]
        _garante(
            marcacao.get("justificativa") is None and _justificativa(marcacao["id"]) is None,
            f"{tipo} às {hora}: a justificativa devia ser nula: {marcacao}",
        )


def cen_08_fora_do_local_e_do_horario() -> None:
    dia = estado["F"]
    _bate(dia, "09:00", K.TIPO_ENTRADA)
    v.agora_e(dia, "16:00")
    r = bater("luci", K.TIPO_SAIDA, A_2_KM)
    _garante(
        r.status_code == 409 and v.codigo(r) == K.RECUSA_FORA_DO_LOCAL,
        f"longe e fora do horário: esperava fora_do_local, veio {r.status_code} {v.codigo(r)}",
    )
    tentativas = v._tentativas("luci", dia)
    _garante([t[0] for t in tentativas] == [K.RECUSA_FORA_DO_LOCAL], f"tentativas: {tentativas}")
    # Na sede, a mesma batida passa da conferência do local e esbarra no motivo (sem tentativa).
    _pede_motivo(bater("luci", K.TIPO_SAIDA), "na sede, fora do horário")
    _garante(len(v._tentativas("luci", dia)) == 1, "a recusa do motivo virou tentativa")
    _garante([m[1] for m in _marcacoes(dia)] == [K.TIPO_ENTRADA], "a recusa gravou a saída")


# ───────────────────────────── História 2 — o RH lê ─────────────────────────────


def cen_09_pendencias_do_rh() -> None:
    dia = estado["A"]
    _garante("justificada" in estado, "a batida do cenário 3 não existe")
    v.agora_e(dia + timedelta(days=1), "09:00")
    itens = _a_ver_da_luci(dia)
    _garante(len(itens) == 1, f"a batida justificada devia estar nas pendências: {itens}")
    item = itens[0]
    _garante(item["motivo"] == K.REVER_FORA_DO_HORARIO, f"motivo da pendência: {item['motivo']}")
    _garante(estado["justificada"] in item["marcacao_ids"], f"marcação da pendência: {item}")
    justificativas = item.get("justificativas") or []
    esperado = {
        "marcacao_id": estado["justificada"],
        "tipo": K.TIPO_SAIDA,
        "hora": "16:00",
        "texto": MOTIVO,
        "previsto": "17:00",
        "diferenca_min": 60,
        "sentido": K.SENTIDO_ANTES,
    }
    achadas = [{k: j.get(k) for k in esperado} for j in justificativas]
    _garante(esperado in achadas, f"justificativas da pendência: {justificativas}")
    v.api("rh", "POST", f"/api/rh/marcacoes/{estado['justificada']}/revista", esperado=200)
    _garante(not _a_ver_da_luci(dia), "a batida vista seguiu nas pendências")


def cen_10_mes_da_pessoa() -> None:
    dia = estado["A"]
    _garante("justificada" in estado, "a batida do cenário 3 não existe")
    v.agora_e(dia + timedelta(days=1), "09:05")

    def _da_marcacao(dias_do_mes: dict) -> dict:
        return next(m for m in _dia_de(dias_do_mes, dia)["marcacoes"] if m["tipo"] == K.TIPO_SAIDA)

    pelo_rh = v.api(
        "rh", "GET", f"/api/rh/pessoas/{v.estado['luci']}/ponto?mes={dia:%Y-%m}", esperado=200
    ).get_json()
    _garante(_da_marcacao(pelo_rh).get("justificativa") == MOTIVO, "o RH não vê o motivo no mês")
    entrada = next(m for m in _dia_de(pelo_rh, dia)["marcacoes"] if m["tipo"] == K.TIPO_ENTRADA)
    _garante(
        "justificativa" in entrada and entrada["justificativa"] is None,
        f"a entrada no horário devia vir com justificativa nula: {entrada}",
    )
    meu = v.api("luci", "GET", f"/api/ponto/meu?mes={dia:%Y-%m}", esperado=200).get_json()
    _garante(_da_marcacao(meu).get("justificativa") == MOTIVO, "a pessoa não vê o próprio motivo")
    r = v.api("colega", "GET", f"/api/rh/pessoas/{v.estado['luci']}/ponto?mes={dia:%Y-%m}")
    _garante(r.status_code == 403, f"colega lendo o motivo de outra pessoa → {r.status_code}")


def cen_11_limite_configuravel() -> None:
    try:
        r = v.api(
            "rh",
            "PUT",
            "/api/rh/regras-do-ponto",
            json={"justificar_apos_min": 5, "lembrete_almoco": "12:00"},
        )
        _garante(r.status_code == 200, f"PUT regras-do-ponto como RH → {r.status_code}")
        _garante(
            r.get_json().get("regras") == {"justificar_apos_min": 5, "lembrete_almoco": "12:00"},
            f"resposta: {r.get_json()}",
        )
        _garante(_regras_no_banco()[0] == 5, "o limite não foi gravado")
        painel = v.api("rh", "GET", "/api/rh/dashboard", esperado=200).get_json()
        _garante(
            (painel.get("regras") or {}).get("justificar_apos_min") == 5,
            f"o painel do RH devia trazer as regras: {painel.get('regras')}",
        )
        dia = estado["G"]
        _bate(dia, "09:00", K.TIPO_ENTRADA)
        v.agora_e(dia, "16:50")
        erro = _pede_motivo(bater("luci", K.TIPO_SAIDA), "10 min antes com limite 5")
        _garante(erro.get("diferenca_min") == 10, f"diferença: {erro}")
        # A batida já registrada (cenário 4) não muda.
        if "sem_motivo" in estado:
            _garante(_justificativa(estado["sem_motivo"]) is None, "a batida antiga mudou")
        for valor in (3, 200, 7.5, "10", None):
            r = v.api(
                "rh",
                "PUT",
                "/api/rh/regras-do-ponto",
                json={"justificar_apos_min": valor, "lembrete_almoco": "12:00"},
            )
            _garante(
                r.status_code == 400 and "justificar_apos_min" in (_erro(r).get("fields") or {}),
                f"limite {valor!r}: esperava 400 em fields.justificar_apos_min, veio "
                f"{r.status_code} {_erro(r)}",
            )
        for chave in ("colega", "luci"):
            r = v.api(
                chave,
                "PUT",
                "/api/rh/regras-do-ponto",
                json={"justificar_apos_min": 60, "lembrete_almoco": "12:00"},
            )
            _garante(r.status_code == 403, f"{chave} mudando o limite → {r.status_code}")
        _garante(_regras_no_banco()[0] == 5, "uma recusa mudou o limite")
    finally:
        _por_regras(*REGRAS_PADRAO)


# ───────────────────────────── História 3 — lembretes ─────────────────────────────


def _ctx(dia: date, *batidas: tuple[str, str], previsto=None, **extra) -> Contexto:
    previsto = previsto or Previsto(time(8), time(16), 60)
    return Contexto(
        dia=dia,
        hoje=dia,
        previsto=previsto,
        batidas=[Batida(tipo, _em(dia, hora)) for tipo, hora in batidas],
        **extra,
    )


def cen_12_funcao_pura_dos_lembretes() -> None:
    from app.rh import lembrete_ops

    d = date(2026, 11, 10)
    E, AS, AV, S = K.TIPO_ENTRADA, K.TIPO_ALMOCO_SAIDA, K.TIPO_ALMOCO_VOLTA, K.TIPO_SAIDA
    eventual = Previsto(time(8), time(16), 60, eventual=True)
    sem_intervalo = Previsto(time(8), time(16), 0)
    casos = [
        ("entrada na hora", _ctx(d), "08:00", [K.LEMBRETE_ENTRADA]),
        ("entrada já batida às 07:58", _ctx(d, (E, "07:58")), "08:00", []),
        ("almoço em expediente", _ctx(d, (E, "08:00")), "12:00", [K.LEMBRETE_ALMOCO]),
        ("almoço já batido", _ctx(d, (E, "08:00"), (AS, "11:50")), "12:00", []),
        (
            "volta 60 min depois",
            _ctx(d, (E, "08:00"), (AS, "12:10")),
            "13:10",
            [K.LEMBRETE_ALMOCO_VOLTA],
        ),
        ("volta antes da hora", _ctx(d, (E, "08:00"), (AS, "12:10")), "13:09", []),
        ("volta já batida", _ctx(d, (E, "08:00"), (AS, "12:10"), (AV, "13:05")), "13:10", []),
        ("saída em expediente", _ctx(d, (E, "08:00")), "16:00", [K.LEMBRETE_SAIDA]),
        ("saída sem entrada", _ctx(d), "16:00", []),
        ("saída já batida", _ctx(d, (E, "08:00"), (S, "15:55")), "16:00", []),
        ("em almoço na hora da saída", _ctx(d, (E, "08:00"), (AS, "15:30")), "16:00", []),
        ("férias", _ctx(d, em_ferias=True), "08:00", []),
        ("dia sem expediente", _ctx(d, sem_expediente=True), "08:00", []),
        ("ausência de dia inteiro", _ctx(d, ausencias=[AusenciaNoDia(True)]), "08:00", []),
        ("dia eventual sem batida", _ctx(d, previsto=eventual), "08:00", []),
        (
            "dia eventual trabalhado",
            _ctx(d, (E, "08:00"), previsto=eventual),
            "16:00",
            [K.LEMBRETE_SAIDA],
        ),
        ("intervalo zero: almoço", _ctx(d, (E, "08:00"), previsto=sem_intervalo), "12:00", []),
        (
            "intervalo zero: volta",
            _ctx(d, (E, "08:00"), (AS, "12:10"), previsto=sem_intervalo),
            "12:10",
            [],
        ),
        ("sem previsto", Contexto(dia=d, hoje=d, previsto=None), "08:00", []),
    ]
    for rotulo, ctx, hora, esperado in casos:
        r = lembrete_ops.devidos(ctx, _em(d, hora), hora_almoco=time(12))
        _garante(
            sorted(r) == sorted(esperado), f"{rotulo} às {hora}: esperava {esperado}, veio {r}"
        )
    # O almoço só é devido com ``hora_almoco`` dentro da janela prevista (08:00–16:00).
    cedo = _ctx(d, (E, "07:00"))
    r = lembrete_ops.devidos(cedo, _em(d, "07:30"), hora_almoco=time(7, 30))
    _garante(r == [], f"almoço às 07:30, fora da janela prevista, não é devido: {r}")
    tarde = _ctx(d, (E, "08:00"))
    r = lembrete_ops.devidos(tarde, _em(d, "16:30"), hora_almoco=time(16, 30))
    _garante(r == [], f"almoço às 16:30, fora da janela prevista, não é devido: {r}")


def cen_13_janela_de_20_minutos() -> None:
    from app.rh import lembrete_ops

    d = date(2026, 11, 10)
    ctx = _ctx(d)
    for hora, deve in (("07:59", False), ("08:00", True), ("08:19", True), ("08:21", False)):
        r = lembrete_ops.devidos(
            ctx, _em(d, hora), hora_almoco=time(12), janela_min=K.LEMBRETE_JANELA_MIN
        )
        _garante(
            (K.LEMBRETE_ENTRADA in r) is deve,
            f"entrada devida às 08:00, olhada às {hora}: {'devia' if deve else 'não devia'} sair ({r})",
        )
    _garante(
        K.LEMBRETE_ENTRADA not in lembrete_ops.devidos(ctx, _em(d, "08:21"), hora_almoco=time(12)),
        "a janela padrão devia ser de 20 minutos",
    )
    _garante(
        K.LEMBRETE_ENTRADA
        in lembrete_ops.devidos(ctx, _em(d, "08:21"), hora_almoco=time(12), janela_min=30),
        "a janela devia ser parâmetro",
    )


def _confere_envios(n: int, envios: list[dict], tipo: str, dia: date, rotulo: str) -> None:
    aparelhos = _aparelhos_da_luci()
    tag = f"ponto-{tipo}-{dia.isoformat()}"
    _garante(n == 1, f"{rotulo}: o ciclo devia mandar 1 lembrete, mandou {n}")
    _garante(
        len(envios) == aparelhos and set(_tags(envios)) == {tag},
        f"{rotulo}: esperava {aparelhos} envio(s) com a tag {tag}, veio {_tags(envios)}",
    )
    _garante(all(e["corpo"].get("link") == "/ponto" for e in envios), f"{rotulo}: link do aviso")
    # Lembrete atrasado não serve: o serviço de avisos guarda por pouco tempo, não 24 h.
    ttl = getattr(K, "LEMBRETE_TTL_S", None)
    _garante(ttl is not None, "falta K.LEMBRETE_TTL_S")
    _garante(
        all(e["ttl"] == ttl for e in envios),
        f"{rotulo}: TTL {[e['ttl'] for e in envios]}, esperava {ttl}",
    )


def cen_14_ciclo_com_relogio() -> None:
    dia = estado["N"]
    # Push parado (o padrão do local): o ciclo sai sem reservar nada (FR-020).
    n, envios = _ciclo(dia, "09:00", push=False)
    _garante(n == 0 and not envios, f"push parado, saiu lembrete: {n} {_tags(envios)}")
    _garante(_lembretes(dia) == [], f"push parado, o ciclo reservou: {_lembretes(dia)}")
    n, envios = _ciclo(dia, "09:00")
    _confere_envios(n, envios, K.LEMBRETE_ENTRADA, dia, "entrada às 09:00")
    _garante(_lembretes(dia) == [K.LEMBRETE_ENTRADA], f"linhas gravadas: {_lembretes(dia)}")
    n, envios = _ciclo(dia, "10:00")
    _garante(n == 0 and not envios, f"às 10:00 nada era devido: {n} {_tags(envios)}")
    _bate(dia, "09:03", K.TIPO_ENTRADA)
    n, envios = _ciclo(dia, "12:00")
    _confere_envios(n, envios, K.LEMBRETE_ALMOCO, dia, "almoço às 12:00")
    _bate(dia, "12:10", K.TIPO_ALMOCO_SAIDA)
    n, envios = _ciclo(dia, "13:10")
    _confere_envios(n, envios, K.LEMBRETE_ALMOCO_VOLTA, dia, "volta às 13:10")
    _bate(dia, "13:12", K.TIPO_ALMOCO_VOLTA)
    n, envios = _ciclo(dia, "17:00")
    _confere_envios(n, envios, K.LEMBRETE_SAIDA, dia, "saída às 17:00")
    _garante(
        sorted(_lembretes(dia)) == sorted(K.TIPOS_DE_LEMBRETE),
        f"os quatro lembretes deviam estar gravados: {_lembretes(dia)}",
    )
    # Dia de evento na escala: sem lembrete de saída (FR-013). A saída do cenário 7 é anulada e a
    # entrada lançada pelo RH, para a pessoa estar em expediente na hora da saída prevista.
    inicio, fim = v.estado["inicio"], v.estado["fim"]
    v.agora_e(v.D(), _hhmm(fim + timedelta(minutes=10)))
    for marcacao_id, tipo, *_ in _marcacoes(v.D()):
        if tipo == K.TIPO_SAIDA:
            v.api(
                "rh",
                "POST",
                f"/api/rh/marcacoes/{marcacao_id}/anular",
                esperado=200,
                json={"motivo": "verify 376: lembrete no dia do evento"},
            )
    if K.TIPO_ENTRADA not in [m[1] for m in _marcacoes(v.D())]:
        v.api(
            "rh",
            "POST",
            f"/api/rh/pessoas/{v.estado['luci']}/marcacoes",
            esperado=201,
            json={
                "dia": v.D().isoformat(),
                "tipo": K.TIPO_ENTRADA,
                "hora": _hhmm(inicio - timedelta(hours=6)),
                "motivo": "verify 376",
            },
        )
    _n, envios = _ciclo(v.D(), _hhmm(inicio + timedelta(hours=1)))
    _garante(
        f"ponto-saida-{v.D().isoformat()}" not in _tags(envios)
        and K.LEMBRETE_SAIDA not in _lembretes(v.D()),
        f"dia de evento na escala não devia ter lembrete de saída: {_tags(envios)}",
    )


def cen_15_sem_envio_em_dobro() -> None:
    # A restrição única é a trava entre processos (R-7): a segunda inserção tem de estourar.
    linha = (
        "INSERT INTO ponto_lembretes (user_id, dia, tipo, enviado_em) "
        "VALUES (:u, :d, 'entrada', now())"
    )
    _escrever(linha, u=v.estado["luci"], d=estado["N2"])
    try:
        _escrever(linha, u=v.estado["luci"], d=estado["N2"])
    except IntegrityError as exc:
        _garante(
            "uq_ponto_lembretes_pessoa_dia_tipo" in str(exc.orig), f"outra violação: {exc.orig}"
        )
    else:
        raise AssertionError("a segunda inserção do mesmo lembrete passou")
    dia = estado["N"]
    for hora in ("17:00", "17:10"):
        n, envios = _ciclo(dia, hora)
        _garante(
            n == 0 and not envios, f"ciclo repetido às {hora}: {n} lembrete(s), {_tags(envios)}"
        )
    _garante(_lembretes(dia).count(K.LEMBRETE_SAIDA) == 1, f"linhas: {_lembretes(dia)}")


def cen_16_horario_do_almoco() -> None:
    try:
        r = v.api(
            "rh",
            "PUT",
            "/api/rh/regras-do-ponto",
            json={"justificar_apos_min": 15, "lembrete_almoco": "11:30"},
        )
        _garante(r.status_code == 200, f"PUT regras-do-ponto como RH → {r.status_code}")
        _garante(
            r.get_json().get("regras") == {"justificar_apos_min": 15, "lembrete_almoco": "11:30"},
            f"resposta: {r.get_json()}",
        )
        _garante(_regras_no_banco()[1] == time(11, 30), "o horário do almoço não foi gravado")
        for valor in ("25:00", "11h30", "", None):
            r = v.api(
                "rh",
                "PUT",
                "/api/rh/regras-do-ponto",
                json={"justificar_apos_min": 15, "lembrete_almoco": valor},
            )
            _garante(
                r.status_code == 400 and "lembrete_almoco" in (_erro(r).get("fields") or {}),
                f"almoço {valor!r}: esperava 400 em fields.lembrete_almoco, veio {r.status_code}",
            )
        r = v.api(
            "colega",
            "PUT",
            "/api/rh/regras-do-ponto",
            json={"justificar_apos_min": 15, "lembrete_almoco": "10:00"},
        )
        _garante(r.status_code == 403, f"colega mudando o almoço → {r.status_code}")
        _garante(_regras_no_banco()[1] == time(11, 30), "uma recusa mudou o horário do almoço")
        dia = estado["N3"]
        _bate(dia, "09:00", K.TIPO_ENTRADA)
        n, envios = _ciclo(dia, "11:30")
        _confere_envios(n, envios, K.LEMBRETE_ALMOCO, dia, "almoço às 11:30")
        n, envios = _ciclo(dia, "12:00")
        _garante(n == 0 and not envios, f"às 12:00 o almoço já tinha saído: {_tags(envios)}")
    finally:
        _por_regras(*REGRAS_PADRAO)


# ───────────────────────────── História 4 — o aparelho ─────────────────────────────


def cen_17_aparelho_de_quem_tem_jornada() -> None:
    v.agora_e(v.D(), "10:00")
    eu = v.api("luci", "GET", "/api/auth/me", esperado=200).get_json()
    _garante(eu.get("bate_ponto") is True, "a luci devia bater ponto")
    chave = v.api("luci", "GET", "/api/push/chave").get_json()
    _garante(
        chave == {"ligado": True, "chave_publica": VAPID_PUBLICA},
        f"chave pública para quem bate ponto: {chave}",
    )
    r = v.api(
        "luci",
        "POST",
        "/api/push/aparelhos",
        json={"endpoint": ENDPOINT + "luci-api", "keys": _chaves_do_aparelho()},
    )
    _garante(r.status_code == 201, f"registro pelo Figurino com jornada → {r.status_code}")
    dono = v._um(
        "SELECT user_id FROM push_assinaturas WHERE endpoint = :e", e=ENDPOINT + "luci-api"
    )
    _garante(dono is not None and dono[0] == v.estado["luci"], f"o aparelho não é da luci: {dono}")
    v.api(
        "luci",
        "POST",
        "/api/push/aparelhos",
        esperado=201,
        json={"endpoint": ENDPOINT + "luci-tchau", "keys": _chaves_do_aparelho()},
    )
    r = v.api("luci", "DELETE", "/api/push/aparelhos", json={"endpoint": ENDPOINT + "luci-tchau"})
    sobrou = v._um(
        "SELECT count(*) FROM push_assinaturas WHERE endpoint = :e", e=ENDPOINT + "luci-tchau"
    )[0]
    _garante(r.status_code == 204 and sobrou == 0, f"remover o aparelho → {r.status_code}")


def cen_18_aparelho_sem_jornada() -> None:
    v.agora_e(v.D(), "10:05")
    eu = v.api("colega", "GET", "/api/auth/me", esperado=200).get_json()
    _garante(eu.get("bate_ponto") is False, "o colega não devia ter jornada")
    r = v.api("colega", "GET", "/api/push/chave")
    _garante(r.status_code == 403, f"chave pública sem jornada nem Conversas → {r.status_code}")
    r = v.api(
        "colega",
        "POST",
        "/api/push/aparelhos",
        json={"endpoint": ENDPOINT + "colega", "keys": _chaves_do_aparelho()},
    )
    _garante(r.status_code == 403, f"registro sem jornada nem Conversas → {r.status_code}")
    _garante(
        v._um("SELECT count(*) FROM push_assinaturas WHERE endpoint = :e", e=ENDPOINT + "colega")[0]
        == 0,
        "o aparelho barrado foi gravado",
    )
    r = v.api("colega", "PUT", "/api/ponto/lembretes", json={"ligado": False})
    _garante(r.status_code == 403, f"lembretes do ponto sem jornada → {r.status_code}")


def cen_19_entrega_por_publico() -> None:
    from app.push import push_ops

    dia = estado["N4"]
    n, envios = _ciclo(dia, "09:00")
    _confere_envios(n, envios, K.LEMBRETE_ENTRADA, dia, "lembrete ao Figurino")
    _garante(
        all(set(e["corpo"]) == {"titulo", "corpo", "link", "tag"} for e in envios),
        f"o corpo do lembrete leva só título, corpo, link e tag: {[e['corpo'] for e in envios]}",
    )
    # Aviso de conversa endereçado à luci e a alguém das Conversas: só o das Conversas recebe.
    _aparelho_no_banco("semjornada", "comercial")
    antes = len(ENVIOS)
    with _push_ligado(), app.app_context():
        aviso = push_ops.Aviso(
            titulo="v376", corpo="trecho de cliente", link="/conversas", tag="v376-conversa"
        )
        entregues = push_ops.entregar([v.estado["luci"], v.estado["semjornada"]], aviso)
    destinos = [e["endpoint"] for e in ENVIOS[antes:] if e["corpo"].get("tag") == "v376-conversa"]
    _garante(
        entregues == 1 and destinos == [ENDPOINT + "comercial"],
        f"aviso de conversa: {entregues} entregue(s) para {destinos}",
    )


def cen_20_desligar_lembretes() -> None:
    dia = estado["N5"]
    v.agora_e(dia, "08:55")
    r = v.api("luci", "PUT", "/api/ponto/lembretes", json={"ligado": False})
    _garante(r.status_code == 200, f"desligar os lembretes → {r.status_code}")
    _garante(r.get_json() == {"lembretes": {"ligado": False}}, f"resposta: {r.get_json()}")
    pref = v._um("SELECT ponto_lembretes FROM users WHERE id = :u", u=v.estado["luci"])[0]
    _garante(pref is False, "a preferência não foi gravada")
    meu = v.api("luci", "GET", "/api/ponto/meu", esperado=200).get_json()
    _garante(meu.get("lembretes") == {"ligado": False}, f"meu ponto: {meu.get('lembretes')}")
    aparelhos = _aparelhos_da_luci()
    n, envios = _ciclo(dia, "09:00")
    _garante(n == 0 and not envios, f"desligado, saiu lembrete: {_tags(envios)}")
    _garante(_lembretes(dia) == [], "desligado, o ciclo reservou o lembrete")
    _garante(_aparelhos_da_luci() == aparelhos, "desligar os lembretes mexeu nos aparelhos")
    v.agora_e(dia, "09:02")
    v.api("luci", "PUT", "/api/ponto/lembretes", esperado=200, json={"ligado": True})
    n, envios = _ciclo(dia, "09:05")
    _confere_envios(n, envios, K.LEMBRETE_ENTRADA, dia, "religado")
    r = v.api("luci", "PUT", "/api/ponto/lembretes", json={"ligado": "nao"})
    _garante(
        r.status_code == 400 and "ligado" in (_erro(r).get("fields") or {}),
        f"ligado inválido → {r.status_code}",
    )
    r = v.api("colega", "PUT", "/api/ponto/lembretes", json={"ligado": False})
    _garante(r.status_code == 403, f"sem jornada mudando lembretes → {r.status_code}")


# ───────────────────────────── História 5 — o almoço à vista ─────────────────────────────


def cen_21_almoco_descontado() -> None:
    sem, com = estado["N6"], estado["N7"]
    _bate(sem, "09:00", K.TIPO_ENTRADA)
    _bate(sem, "17:00", K.TIPO_SAIDA)
    _bate(com, "09:00", K.TIPO_ENTRADA)
    _bate(com, "12:00", K.TIPO_ALMOCO_SAIDA)
    _bate(com, "13:00", K.TIPO_ALMOCO_VOLTA)
    _bate(com, "17:00", K.TIPO_SAIDA)
    v.agora_e(v.D(), "09:00")
    dia = v.dia_no_rh("luci", sem)
    _garante(dia.get("almoco_descontado_min") == 60, f"sem almoço batido, para o RH: {dia}")
    dia = v.dia_no_rh("luci", com)
    _garante(dia.get("almoco_descontado_min") == 0, f"com almoço batido, para o RH: {dia}")
    meu = v.api("luci", "GET", f"/api/ponto/meu?mes={sem:%Y-%m}", esperado=200).get_json()
    _garante(
        _dia_de(meu, sem).get("almoco_descontado_min") == 60,
        f"sem almoço batido, para a pessoa: {_dia_de(meu, sem)}",
    )
    # Meio período (até 4 h) não desconta: a regra que já vale, agora à vista.
    meio = ponto_calculo.calcular_dia(
        _ctx(
            sem,
            (K.TIPO_ENTRADA, "09:00"),
            (K.TIPO_SAIDA, "12:30"),
            previsto=Previsto(time(9), time(17), 60),
        )
    )
    _garante(meio.almoco_descontado_min == 0, f"meio período: {meio}")


# ───────────────────────────── limpeza ─────────────────────────────


def cen_22_limpeza() -> None:
    _restaurar_regras()
    _limpar_376()
    v.cen_31_limpeza()
    _garante(
        v._um("SELECT count(*) FROM push_assinaturas WHERE endpoint LIKE :p", p=ENDPOINT + "%")[0]
        == 0,
        "sobrou aparelho de teste",
    )
    _garante(
        v._um("SELECT count(*) FROM ponto_lembretes WHERE id > :i", i=estado["lembretes_ate"])[0]
        == 0,
        "sobrou lembrete gravado na rodada",
    )
    _garante(
        v._um("SELECT count(*) FROM users WHERE email LIKE :p", p=f"{PREFIX}%")[0] == 0,
        "sobrou pessoa __v376_",
    )
    _garante(
        _regras_no_banco() == tuple(estado["regras_antes"]),
        f"as regras do ponto não voltaram: {_regras_no_banco()} ≠ {estado['regras_antes']}",
    )


def main() -> int:
    print("Feature 376 — o motivo da batida fora do horário e os lembretes do ponto")
    passos = [
        ("1. função pura: fora do horário", cen_01_funcao_pura_fora_do_horario),
        ("2. saída 60 min antes sem motivo (DEVE falhar)", cen_02_saida_antes_sem_motivo),
        ("3. a mesma saída com motivo", cen_03_saida_com_motivo),
        ("4. saída 10 min antes com motivo enviado", cen_04_motivo_desnecessario),
        ("5. motivo em branco e com 501 caracteres (DEVE falhar)", cen_05_motivo_invalido),
        ("6. ausência de trecho desloca o previsto", cen_06_trecho_desloca_o_previsto),
        (
            "7. saída no evento e almoço fora do horário sem motivo",
            cen_07_sem_motivo_no_evento_e_no_almoco,
        ),
        ("8. fora do local e fora do horário (DEVE falhar)", cen_08_fora_do_local_e_do_horario),
        ("9. pendências do RH", cen_09_pendencias_do_rh),
        ("10. o motivo no mês da pessoa", cen_10_mes_da_pessoa),
        ("11. limite configurável (DEVE falhar: 403 e 400)", cen_11_limite_configuravel),
        ("12. função pura dos lembretes", cen_12_funcao_pura_dos_lembretes),
        ("13. janela de 20 minutos", cen_13_janela_de_20_minutos),
        ("14. ciclo com relógio trocado", cen_14_ciclo_com_relogio),
        ("15. ciclo repetido e inserção em dobro (DEVE falhar)", cen_15_sem_envio_em_dobro),
        ("16. horário do almoço configurável (DEVE falhar: 400)", cen_16_horario_do_almoco),
        ("17. aparelho de quem tem jornada", cen_17_aparelho_de_quem_tem_jornada),
        ("18. aparelho sem jornada nem Conversas (DEVE falhar)", cen_18_aparelho_sem_jornada),
        ("19. entrega por público", cen_19_entrega_por_publico),
        ("20. desligar e religar os lembretes", cen_20_desligar_lembretes),
        ("21. almoço descontado à vista", cen_21_almoco_descontado),
    ]
    try:
        preparar()
        for nome, fn in passos:
            v.cenario(nome, fn)
    finally:
        _restaurar_regras()
        if v.MANTER:
            print("  --manter: semente deixada no banco (a próxima rodada limpa antes de começar)")
        else:
            v.cenario("22. limpeza", cen_22_limpeza)
        webpush.enviar = _REAIS["enviar"]
        webpush.requests = _REAIS["requests"]
    ok = sum(1 for _, passou, _ in v.resultados if passou)
    fora = [e["endpoint"] for e in ENVIOS if not e["endpoint"].startswith(ENDPOINT)]
    print(
        f"\n{ok}/{len(v.resultados)} OK · escapes de rede: {len(_ESCAPES)}"
        f" · envios a aparelhos que não são de teste: {len(fora)}"
    )
    for nome, passou, erro in v.resultados:
        if not passou:
            print(f"  ✗ {nome}: {erro}")
    return 0 if ok == len(v.resultados) and not _ESCAPES and not fora else 1


if __name__ == "__main__":
    raise SystemExit(main())
