"""Verificação da feature 363 — ponto pelo celular, ausência e férias.

Cenários (spec §Verificação; "DEVE falhar" = a recusa é o que se prova):
 1. Jornada com vigência: trocar a partir de uma data não reescreve o passado.
 2. Entrada dentro do raio da sede: hora do sistema, posição e distância.
 3. Entrada a 2 km: recusa, nenhuma marcação, tentativa guardada.            (DEVE falhar)
 4. Sem posição, e com imprecisão maior que o raio: recusa nos dois.         (DEVE falhar)
 5. Almoço batido de duas horas: o dia desconta o intervalo real.
 6. Almoço não batido: o dia desconta o intervalo previsto.
 7. Dois envios iguais: uma marcação só.
 8. Atrasos de 4 e de 20 minutos: só o de 20 pesa.
 9. Sem jornada, e em dia fora da jornada: recusa, nada gravado.             (DEVE falhar)
10. Pendências do RH; o dia mantido como falta sai da lista e segue com débito.
11. Pedido de ajuste aceito, com a tentativa recusada à vista.
12. Pedido de ajuste recusado: nenhuma marcação; a pessoa é avisada.
13. Usuário comum nas telas do RH e no recurso de outra pessoa.              (DEVE falhar)
14. Ausência de dia inteiro aceita: dia abonado.
15. Ausência recusada: o dia segue com débito.
16. Colega tenta abrir o atestado pelo endereço.                             (DEVE falhar)
17. Entrada na sede, saída no evento: dia cumprido, "em evento" fora do saldo (e o espelho).
18. Evento em que não está escalada.                                         (DEVE falhar)
19. Evento cancelado.                                                        (DEVE falhar)
20. Saída no evento a 3 km do endereço.                                      (DEVE falhar)
21. Evento com endereço que o mapa não acha.                                 (DEVE falhar)
22. Saída no evento duas horas e meia antes do término.                      (DEVE falhar)
23. Pedido de ajuste vinculado a evento, aceito.
24. Férias: início em 01/03/2024, 30 dias por ano, em 25/11/2026 → 60 dias.
25. Período de férias de 15 dias: baixa o saldo e tira os dias das pendências.
26. Falta descontada das férias, e desfeita.
27. Ajuste de saldo com motivo.
28. Período de férias que cruza outro.                                       (DEVE falhar)
29. Usuário comum tenta lançar férias e ler as de outra pessoa.              (DEVE falhar)
30. "Ver como" ligado: a marcação é do usuário real.
31. Limpeza.

O relógio do núcleo (`app.rh.relogio`) e a consulta ao mapa (`app.maps.coordenadas_do_endereco`) são
substituídos: o verify não espera a hora de parede e não chama o Google. Para o evento, assume uma
vaga existente sem artista (`talent_id IS NULL`) e a devolve no fim; nunca cria vaga com personagem
inventado. Requisições HTTP FORA do `app_context`; toda asserção de escrita lê por conexão separada.

Rodar contra o espelho da feature (PowerShell, na raiz da worktree)::

    $env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'
    $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
    .venv\\Scripts\\python.exe specs\\363-ponto-digital\\verify_363.py

`--manter` pula a limpeza final e deixa a semente (usuários `__v363_*@manto.local`) para conferir
as telas; a próxima rodada limpa antes de começar.
"""

from __future__ import annotations

import io
import os
import sys
import traceback
from collections.abc import Callable
from datetime import date, datetime, time, timedelta
from decimal import Decimal
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))
os.environ.setdefault("FLASK_ENV", "development")
os.environ.setdefault("MANTO_SEM_THREADS", "1")
if not os.environ.get("DATABASE_URL"):
    os.environ["DATABASE_URL"] = (REPO_ROOT / ".local-db-url").read_text(encoding="utf-8").strip()

from sqlalchemy import create_engine, text  # noqa: E402

from app import create_app, db, limiter, maps  # noqa: E402
from app.models import Role, SiteSetting, Talent, User  # noqa: E402
from app.rh import constantes as K  # noqa: E402
from app.rh import ponto_calculo, relogio  # noqa: E402
from app.rh.ponto_calculo import Batida, Contexto, Previsto  # noqa: E402

PREFIX = "__v363_"
SENHA = "verify-363-senha"
MANTER = "--manter" in sys.argv

SEDE = (-23.550000, -46.630000)
DENTRO_DA_SEDE = (-23.550400, -46.630000)  # ~44 m
A_2_KM = (-23.568000, -46.630000)
LOCAL_DO_EVENTO = (Decimal("-23.600000"), Decimal("-46.700000"))
A_3_KM_DO_EVENTO = (-23.627000, -46.700000)
PDF = b"%PDF-1.4\n%%EOF\n"

app = create_app()
app.config["TESTING"] = True
limiter.enabled = False

resultados: list[tuple[str, bool, str]] = []
estado: dict = {}
clientes: dict = {}
mapa: dict = {"resposta": LOCAL_DO_EVENTO}
_externo = create_engine(os.environ["DATABASE_URL"], future=True)

# ── dublês: o relógio e o mapa ──────────────────────────────────────────────────────────────────
relogio.agora = lambda: estado["agora"]
maps.coordenadas_do_endereco = lambda endereco: mapa["resposta"]


def agora_e(dia: date, hora: str) -> datetime:
    """Põe o relógio do núcleo em ``dia`` às ``hora`` ("HH:MM")."""
    h, m = (int(p) for p in hora.split(":"))
    estado["agora"] = datetime.combine(dia, time(h, m))
    return estado["agora"]


def _no_banco(sql: str, **params):
    with _externo.connect() as conn:
        return conn.execute(text(sql), params).fetchall()


def _um(sql: str, **params):
    linhas = _no_banco(sql, **params)
    return linhas[0] if linhas else None


def cenario(nome: str, fn: Callable[[], None]) -> None:
    try:
        fn()
        resultados.append((nome, True, ""))
        print(f"  OK     {nome}")
    except Exception as exc:  # noqa: BLE001
        with app.app_context():
            db.session.rollback()
        resultados.append((nome, False, traceback.format_exc().strip().splitlines()[-1]))
        print(f"  FALHA  {nome}: {exc}")


def _garante(cond: bool, msg: str) -> None:
    if not cond:
        raise AssertionError(msg)


# ── HTTP ────────────────────────────────────────────────────────────────────────────────────────


def _cliente(chave: str):
    if chave not in clientes:
        c = app.test_client()
        r = c.post(
            "/api/auth/login", json={"email": f"{PREFIX}{chave}@manto.local", "password": SENHA}
        )
        _garante(r.status_code == 200, f"login {chave} → {r.status_code}")
        clientes[chave] = c
    return clientes[chave]


def api(chave: str | None, metodo: str, caminho: str, *, esperado: int | None = None, **kw):
    """Uma requisição como ``chave`` (ou anônima). ``esperado`` confere o status."""
    c = _cliente(chave) if chave else app.test_client()
    r = c.open(caminho, method=metodo, **kw)
    if esperado is not None:
        _garante(
            r.status_code == esperado,
            f"{metodo} {caminho} como {chave} → {r.status_code} {r.get_data(as_text=True)[:300]}",
        )
    return r


def codigo(r) -> str | None:
    return ((r.get_json() or {}).get("error") or {}).get("codigo")


def bater(
    chave: str,
    tipo: str,
    posicao=DENTRO_DA_SEDE,
    *,
    precisao=20,
    evento=None,
    esperado=None,
    justificativa=None,
):
    corpo = {"tipo": tipo, "precisao_m": precisao}
    if posicao is not None:
        corpo["lat"], corpo["lng"] = float(posicao[0]), float(posicao[1])
    if evento is not None:
        corpo["event_id"] = evento
    # Feature 376: entrada ou saída na sede além do limite (15 min) só entra com o motivo.
    if justificativa is not None:
        corpo["justificativa"] = justificativa
    return api(chave, "POST", "/api/ponto/marcacoes", json=corpo, esperado=esperado)


def dia_no_rh(pessoa: str, dia: date) -> dict:
    """O dia de uma pessoa como o RH vê (``GET /api/rh/pessoas/<id>/ponto``)."""
    r = api("rh", "GET", f"/api/rh/pessoas/{estado[pessoa]}/ponto?mes={dia:%Y-%m}", esperado=200)
    return next(d for d in r.get_json()["mes"]["dias"] if d["dia"] == dia.isoformat())


def pendencias() -> list[dict]:
    return api("rh", "GET", "/api/rh/pendencias", esperado=200).get_json()["pendencias"]


def ferias(pessoa: str = "luci") -> dict:
    return api("rh", "GET", f"/api/rh/pessoas/{estado[pessoa]}/ferias", esperado=200).get_json()[
        "ferias"
    ]


def _marcacoes(user: str, dia: date, *, vivas: bool = True) -> list:
    filtro = "AND anulada_em IS NULL" if vivas else ""
    return _no_banco(
        f"SELECT id, tipo, marcado_em, origem, distancia_m, event_id, substitui_id, pedido_id, criado_por "
        f"FROM ponto_marcacoes WHERE user_id = :u AND dia = :d {filtro} ORDER BY marcado_em, id",
        u=estado[user],
        d=dia,
    )


def _tentativas(user: str, dia: date) -> list:
    return _no_banco(
        "SELECT motivo_recusa, distancia_m, event_id FROM ponto_tentativas WHERE user_id = :u AND dia = :d "
        "ORDER BY id",
        u=estado[user],
        d=dia,
    )


# ── preparação e limpeza ────────────────────────────────────────────────────────────────────────


def _usuario(sufixo: str, nome: str, papel: str) -> int:
    user = User(name=nome, email=f"{PREFIX}{sufixo}@manto.local", is_active=True, has_access=True)
    user.set_password(SENHA)
    user.must_change_password = False
    user.roles.append(Role.query.filter_by(name=papel).one())
    db.session.add(user)
    db.session.commit()
    return user.id


def _escolher_evento() -> None:
    """Uma vaga livre num evento de dia e hora que cabem no roteiro, o mais perto de hoje."""
    linha = _um(
        """
        SELECT r.id, e.id, e.start_at, e.end_at
        FROM event_roles r JOIN calendar_events e ON e.id = r.event_id
        WHERE r.talent_id IS NULL AND e.cancelled_at IS NULL
          AND coalesce(e.event_type, '') <> 'ENSAIO'
          AND e.start_at IS NOT NULL AND e.end_at IS NOT NULL
          AND e.end_at >= e.start_at + interval '2 hours'
          AND e.start_at::time BETWEEN time '08:00' AND time '18:00'
          AND e.end_at::date = e.start_at::date AND e.end_at::time <= time '21:30'
          AND coalesce(e.location, '') <> ''
        ORDER BY abs(extract(epoch FROM (e.start_at - (now() AT TIME ZONE 'America/Sao_Paulo')))) LIMIT 1
        """
    )
    _garante(linha is not None, "nenhum evento com vaga livre serve de base")
    estado["vaga"], estado["evento"], estado["inicio"], estado["fim"] = linha
    estado["D"] = linha[2].date()
    outro = _um(
        "SELECT id FROM calendar_events WHERE cancelled_at IS NULL AND start_at IS NOT NULL AND id <> :e "
        "ORDER BY id DESC LIMIT 1",
        e=linha[1],
    )
    cancelado = _um(
        "SELECT id FROM calendar_events WHERE cancelled_at IS NOT NULL AND start_at IS NOT NULL LIMIT 1"
    )
    _garante(
        outro is not None and cancelado is not None, "faltam eventos de apoio (outro, cancelado)"
    )
    estado["outro_evento"], estado["evento_cancelado"] = outro[0], cancelado[0]


def D(n: int = 0) -> date:
    """O dia do evento base, mais ``n`` dias."""
    return estado["D"] + timedelta(days=n)


def _hhmm(quando: datetime) -> str:
    return quando.strftime("%H:%M")


def preparar() -> None:
    estado["agora"] = datetime(2026, 11, 25, 9, 0)
    with app.app_context():
        limpar()
        cfg = db.session.get(SiteSetting, 1)
        estado["sede_antes"] = (
            cfg.ponto_sede_lat,
            cfg.ponto_sede_lng,
            cfg.ponto_raio_sede_m,
            cfg.ponto_raio_evento_m,
        )
        estado["rh"] = _usuario("rh", f"{PREFIX}RH", "SUPERADMIN")
        estado["luci"] = _usuario("luci", f"{PREFIX}Lucimara", "FIGURINO")
        estado["colega"] = _usuario("colega", f"{PREFIX}Colega", "CASTING")
        estado["semjornada"] = _usuario("semjornada", f"{PREFIX}Sem Jornada", "COMERCIAL")
        talento = Talent(full_name=f"{PREFIX}Lucimara", status="pending", source="verify")
        db.session.add(talento)
        db.session.commit()
        estado["talento"] = talento.id
    _escolher_evento()
    with app.app_context():
        # Posição guardada por uma rodada que caiu no meio: o roteiro precisa consultar o mapa.
        db.session.execute(
            text("DELETE FROM evento_posicoes WHERE event_id = :e"), {"e": estado["evento"]}
        )
        # Assume a vaga livre existente; `limpar` a devolve.
        db.session.execute(
            text("UPDATE event_roles SET talent_id = :t WHERE id = :r AND talent_id IS NULL"),
            {"t": estado["talento"], "r": estado["vaga"]},
        )
        db.session.commit()
    agora_e(D(-12), "08:00")


def _apagar_arquivos() -> None:
    pasta = Path(app.config["UPLOAD_FOLDER"]) / K.PASTA_ATESTADOS
    caminhos = db.session.execute(
        text(
            "SELECT x.path FROM rh_ausencia_anexos x JOIN rh_ausencias a ON a.id = x.ausencia_id "
            "JOIN users u ON u.id = a.user_id WHERE u.email LIKE :p"
        ),
        {"p": f"{PREFIX}%"},
    ).fetchall()
    for (caminho,) in caminhos:
        (pasta / Path(caminho).name).unlink(missing_ok=True)


_DO_USUARIO = (
    "ponto_marcacoes",
    "ponto_tentativas",
    "ponto_pedidos_ajuste",
    "rh_ausencias",
    "rh_ferias_lancamentos",
    "rh_jornadas",
)


def limpar() -> None:
    db.session.rollback()
    meus = "(SELECT id FROM users WHERE email LIKE :p)"
    p = {"p": f"{PREFIX}%"}
    _apagar_arquivos()
    db.session.execute(
        text(
            "DELETE FROM notifications WHERE kind IN ('ponto.pedido_ajuste', 'ponto.pedido_decidido') "
            f"AND entity_id IN (SELECT id FROM ponto_pedidos_ajuste WHERE user_id IN {meus})"
        ),
        p,
    )
    db.session.execute(
        text(
            "DELETE FROM notifications WHERE kind IN ('rh.ausencia_nova', 'rh.ausencia_decidida') "
            f"AND entity_id IN (SELECT id FROM rh_ausencias WHERE user_id IN {meus})"
        ),
        p,
    )
    db.session.execute(text(f"DELETE FROM notifications WHERE user_id IN {meus}"), p)
    for tabela in _DO_USUARIO:
        db.session.execute(text(f"DELETE FROM {tabela} WHERE user_id IN {meus}"), p)
    db.session.execute(text("DELETE FROM rh_dias_sem_expediente WHERE nome LIKE :p"), p)
    db.session.execute(
        text(
            "UPDATE event_roles SET talent_id = NULL WHERE talent_id IN "
            "(SELECT id FROM talents WHERE full_name LIKE :p)"
        ),
        p,
    )
    if estado.get("evento"):
        db.session.execute(
            text("DELETE FROM evento_posicoes WHERE event_id = :e"), {"e": estado["evento"]}
        )
    if "sede_antes" in estado:
        cfg = db.session.get(SiteSetting, 1)
        (cfg.ponto_sede_lat, cfg.ponto_sede_lng, cfg.ponto_raio_sede_m, cfg.ponto_raio_evento_m) = (
            estado["sede_antes"]
        )
    db.session.flush()
    for user in User.query.filter(User.email.like(f"{PREFIX}%")).all():
        user.roles.clear()
        user.talent_id = None
        db.session.delete(user)
    db.session.flush()
    Talent.query.filter(Talent.full_name.like(f"{PREFIX}%")).delete(synchronize_session=False)
    db.session.commit()
    clientes.clear()


# ───────────────────────────── História 1 — ponto na sede ─────────────────────────────


def _dias_da_luci() -> list[dict]:
    """Todos os dias menos o dia da semana de D+1 (o "dia fora da jornada" do cenário 9). No dia da
    semana do evento, a jornada acompanha o evento: 6 horas antes do início até 1 hora depois."""
    inicio = estado["inicio"]
    do_evento = {
        "entrada": _hhmm(inicio - timedelta(hours=6)),
        "saida": _hhmm(inicio + timedelta(hours=1)),
        "intervalo_min": 60,
    }
    comum = {"entrada": "10:00", "saida": "17:00", "intervalo_min": 60}
    return [
        {"dia": n, **(do_evento if n == D().weekday() else comum)}
        for n in range(7)
        if n != D(1).weekday()
    ]


def cen_01_jornada_com_vigencia() -> None:
    api(
        "rh",
        "PUT",
        "/api/rh/sede",
        esperado=200,
        json={"lat": SEDE[0], "lng": SEDE[1], "raio_sede_m": 300, "raio_evento_m": 500},
    )
    api(
        "rh",
        "POST",
        f"/api/rh/pessoas/{estado['luci']}/jornadas",
        esperado=201,
        json={"inicio_em": D(-12).isoformat(), "dias": _dias_da_luci()},
    )
    todos = [
        {"dia": n, "entrada": "10:00", "saida": "17:00", "intervalo_min": 60} for n in range(7)
    ]
    api(
        "rh",
        "POST",
        f"/api/rh/pessoas/{estado['colega']}/jornadas",
        esperado=201,
        json={"inicio_em": D(-14).isoformat(), "dias": todos},
    )
    novos = [
        {"dia": n, "entrada": "09:00", "saida": "16:00", "intervalo_min": 30} for n in range(7)
    ]
    api(
        "rh",
        "POST",
        f"/api/rh/pessoas/{estado['colega']}/jornadas",
        esperado=201,
        json={"inicio_em": D(-10).isoformat(), "dias": novos},
    )
    linhas = _no_banco(
        "SELECT inicio_em, fim_em FROM rh_jornadas WHERE user_id = :u ORDER BY inicio_em",
        u=estado["colega"],
    )
    _garante(len(linhas) == 2, f"esperava 2 vigências, há {len(linhas)}")
    _garante(linhas[0][1] == D(-11), f"a antiga devia fechar na véspera, fechou em {linhas[0][1]}")
    _garante(linhas[1][1] is None, "a nova devia estar vigente")
    agora_e(D(), "09:00")
    _garante(dia_no_rh("colega", D(-12))["previsto_min"] == 360, "o passado mudou de jornada")
    _garante(
        dia_no_rh("colega", D(-9))["previsto_min"] == 390,
        "a jornada nova não vale a partir da data",
    )
    r = api(
        "rh",
        "POST",
        f"/api/rh/pessoas/{estado['colega']}/jornadas",
        json={"inicio_em": D(-20).isoformat(), "dias": todos},
    )
    _garante(
        r.status_code == 400, f"data anterior à vigente devia ser recusada, veio {r.status_code}"
    )
    # Dia sem expediente vale para todos e não cobra batida (FR-005).
    feriado = {"dia": D(3).isoformat(), "nome": f"{PREFIX}Feriado"}
    api("rh", "POST", "/api/rh/dias-sem-expediente", esperado=201, json=feriado)
    r = api("rh", "POST", "/api/rh/dias-sem-expediente", json=feriado)
    _garante(r.status_code == 409 and codigo(r) == "dia_repetido", "dia repetido devia dar 409")
    dia = dia_no_rh("luci", D(3))
    _garante(dia["situacao"] == "sem_expediente" and dia["previsto_min"] == 0, f"feriado: {dia}")
    eu = api("luci", "GET", "/api/auth/me", esperado=200).get_json()
    _garante(
        eu.get("bate_ponto") is True and eu.get("pode_gerir_rh") is False, f"flags da luci: {eu}"
    )


def cen_02_entrada_no_local() -> None:
    quando = agora_e(D(-5), "10:00")
    r = bater("luci", "entrada", esperado=201)
    _garante("hoje" in r.get_json(), "a resposta devia trazer o bloco hoje")
    linhas = _marcacoes("luci", D(-5))
    _garante(len(linhas) == 1 and linhas[0][1] == "entrada", f"marcações: {linhas}")
    _garante(linhas[0][2] == quando, f"hora gravada {linhas[0][2]} ≠ hora do sistema {quando}")
    _garante(linhas[0][3] == "batida" and 0 < linhas[0][4] <= 300, f"origem/distância: {linhas[0]}")
    posicao = _um("SELECT lat, lng, precisao_m FROM ponto_marcacoes WHERE id = :i", i=linhas[0][0])
    _garante(
        float(posicao[0]) == DENTRO_DA_SEDE[0] and posicao[2] == 20, f"posição gravada: {posicao}"
    )
    proximas = r.get_json()["hoje"]["proximas"]
    _garante(proximas == ["almoco_saida", "saida"], f"próximas: {proximas}")
    meu = api("luci", "GET", "/api/ponto/meu", esperado=200).get_json()
    _garante("lat" not in str(meu.get("hoje")), "a posição não devia voltar para a tela")


def cen_03_entrada_longe() -> None:
    agora_e(D(-4), "10:02")
    r = bater("luci", "entrada", A_2_KM)
    _garante(r.status_code == 409 and codigo(r) == "fora_do_local", f"{r.status_code} {codigo(r)}")
    erro = r.get_json()["error"]
    _garante(1900 < erro["distancia_m"] < 2100 and erro["raio_m"] == 300, f"extras: {erro}")
    _garante(_marcacoes("luci", D(-4)) == [], "a batida recusada virou marcação")
    tentativas = _tentativas("luci", D(-4))
    _garante(
        len(tentativas) == 1 and tentativas[0][0] == "fora_do_local", f"tentativas: {tentativas}"
    )
    _garante(1900 < tentativas[0][1] < 2100, f"distância da tentativa: {tentativas[0][1]}")


def cen_04_sem_posicao_e_imprecisa() -> None:
    agora_e(D(-4), "10:03")
    r = bater("luci", "entrada", None)
    _garante(
        r.status_code == 409 and codigo(r) == "sem_localizacao", f"{r.status_code} {codigo(r)}"
    )
    r = bater("luci", "entrada", DENTRO_DA_SEDE, precisao=5000)
    _garante(r.status_code == 409 and codigo(r) == "imprecisa", f"{r.status_code} {codigo(r)}")
    _garante(_marcacoes("luci", D(-4)) == [], "a batida recusada virou marcação")
    motivos = [t[0] for t in _tentativas("luci", D(-4))]
    _garante(motivos == ["fora_do_local", "sem_localizacao", "imprecisa"], f"tentativas: {motivos}")


def cen_05_almoco_batido() -> None:
    agora_e(D(-5), "12:00")
    bater("luci", "almoco_saida", esperado=201)
    r = bater("luci", "saida")
    _garante(r.status_code == 409 and codigo(r) == "ordem", "saída em almoço devia ser recusada")
    agora_e(D(-5), "14:00")
    bater("luci", "almoco_volta", esperado=201)
    agora_e(D(-5), "17:00")
    bater("luci", "saida", esperado=201)
    agora_e(D(), "09:00")
    dia = dia_no_rh("luci", D(-5))
    _garante(dia["situacao"] == "fechado", f"situação: {dia['situacao']}")
    _garante(dia["feito_min"] == 300 and dia["saldo_min"] == -60, f"almoço de 2h: {dia}")


def cen_06_almoco_nao_batido() -> None:
    agora_e(D(-3), "10:00")
    bater("luci", "entrada", esperado=201)
    agora_e(D(-3), "17:00")
    bater("luci", "saida", esperado=201)
    agora_e(D(), "09:00")
    dia = dia_no_rh("luci", D(-3))
    _garante(dia["feito_min"] == 360 and dia["saldo_min"] == 0, f"intervalo previsto: {dia}")
    # Meio período: sem almoço batido e até 4 horas, nada é descontado (regra 2).
    meio = ponto_calculo.calcular_dia(
        Contexto(
            dia=D(-3),
            hoje=D(),
            previsto=Previsto(time(10), time(17), 60),
            batidas=[
                Batida("entrada", datetime.combine(D(-3), time(10))),
                Batida("saida", datetime.combine(D(-3), time(13, 30))),
            ],
        )
    )
    _garante(meio.feito_min == 210, f"meio período descontou almoço: {meio.feito_min}")


def cen_07_dois_envios() -> None:
    agora_e(D(-2), "10:00")
    primeiro = bater("luci", "entrada", esperado=201).get_json()["marcacao"]["id"]
    agora_e(D(-2), "10:01")
    segundo = bater("luci", "entrada", esperado=200).get_json()["marcacao"]["id"]
    _garante(primeiro == segundo, "o reenvio devia devolver a mesma marcação")
    _garante(len(_marcacoes("luci", D(-2))) == 1, "duas marcações para o mesmo toque")
    agora_e(D(-2), "17:00")
    bater("luci", "saida", esperado=201)
    r = bater("luci", "entrada")
    _garante(
        r.status_code == 200, "reenvio de entrada com o dia fechado devia devolver a existente"
    )


def _semana_da_luci() -> dict:
    return api("luci", "GET", "/api/ponto/meu", esperado=200).get_json()["semana"]


def _resumo_da_semana_ao_vivo() -> None:
    """O atraso de hoje entra na conta antes da saída, e o dia fechado deixa de ser projeção."""
    agora_e(D(-1), "12:00")
    semana = _semana_da_luci()
    _garante(len(semana["dias"]) == 7, f"a semana devia trazer sete dias: {len(semana['dias'])}")
    _garante(semana["dias"][0]["dia"] == semana["inicio"], "a semana devia começar na segunda")
    hoje = next(d for d in semana["dias"] if d["dia"] == D(-1).isoformat())
    _garante(hoje["situacao"] == "hoje" and hoje["saldo_min"] is None, f"dia aberto: {hoje}")
    projecao = semana["hoje_projetado"]
    _garante(
        projecao == {"dia": D(-1).isoformat(), "saida": "17:00", "saldo_min": -20},
        f"projeção de hoje: {projecao}",
    )
    _garante(
        semana["saldo_projetado_min"] == semana["saldo_min"] - 20,
        f"o atraso de hoje devia entrar na conta: {semana}",
    )


def _saida_que_zera_a_semana() -> None:
    """O exemplo do dono, pelo núcleo: segunda −10, terça −20, quarta no horário → sair às 17h30."""
    quarta = Contexto(
        dia=D(),
        hoje=D(),
        previsto=Previsto(time(10), time(17), 60),
        batidas=[Batida("entrada", datetime.combine(D(), time(10)))],
    )
    meio_dia = datetime.combine(D(), time(12))
    saida = ponto_calculo.saida_para_zerar(quarta, meio_dia, -30)
    _garante(saida == datetime.combine(D(), time(17, 30)), f"saída para zerar: {saida}")
    _garante(ponto_calculo.projetar_hoje(quarta, meio_dia).saldo_min == 0, "quarta no horário")
    _garante(
        ponto_calculo.saida_para_zerar(quarta, meio_dia, 10) is None, "sem débito, sem sugestão"
    )
    _garante(ponto_calculo.saida_para_zerar(quarta, meio_dia, -300) is None, "débito grande demais")
    em_almoco = Contexto(
        dia=D(),
        hoje=D(),
        previsto=Previsto(time(10), time(17), 60),
        batidas=[
            Batida("entrada", datetime.combine(D(), time(10))),
            Batida("almoco_saida", datetime.combine(D(), time(12))),
        ],
    )
    _garante(ponto_calculo.projetar_hoje(em_almoco, meio_dia) is None, "em almoço não se projeta")
    # Ficou até mais tarde: a referência passa a ser agora, e o que passou vira crédito.
    as_18 = datetime.combine(D(), time(18))
    _garante(ponto_calculo.projetar_hoje(quarta, as_18).saldo_min == 60, "depois da saída prevista")


def cen_08_tolerancia() -> None:
    agora_e(D(-8), "10:04")
    bater("luci", "entrada", esperado=201)
    agora_e(D(-8), "17:00")
    bater("luci", "saida", esperado=201)
    agora_e(D(-1), "10:20")
    # 20 minutos de atraso passam do limite da 376: a batida leva o motivo; a conta não muda.
    bater("luci", "entrada", esperado=201, justificativa="verify 363: atraso de 20 minutos")
    _resumo_da_semana_ao_vivo()
    agora_e(D(-1), "17:00")
    bater("luci", "saida", esperado=201)
    semana = _semana_da_luci()
    fechado = next(d for d in semana["dias"] if d["dia"] == D(-1).isoformat())
    _garante(
        fechado["situacao"] == "fechado" and fechado["saldo_min"] == -20, f"dia fechado: {fechado}"
    )
    _garante(semana["hoje_projetado"] is None, "dia fechado não se projeta")
    _garante(semana["saldo_projetado_min"] == semana["saldo_min"], "sem projeção, vale o saldo")
    _saida_que_zera_a_semana()
    agora_e(D(), "09:00")
    _garante(dia_no_rh("luci", D(-8))["saldo_min"] == 0, "4 minutos deviam ser desprezados")
    _garante(dia_no_rh("luci", D(-1))["saldo_min"] == -20, "20 minutos deviam pesar")


def cen_09_sem_jornada() -> None:
    agora_e(D(-5), "10:00")
    r = bater("semjornada", "entrada")
    _garante(r.status_code == 403, f"sem jornada devia dar 403, veio {r.status_code}")
    _garante(api("semjornada", "GET", "/api/ponto/meu").status_code == 403, "meu ponto sem jornada")
    eu = api("semjornada", "GET", "/api/auth/me", esperado=200).get_json()
    _garante(eu.get("bate_ponto") is False, "bate_ponto devia ser falso")
    _garante(_marcacoes("semjornada", D(-5)) == [], "gravou marcação de quem não tem jornada")
    agora_e(D(-6), "10:00")
    r = bater("luci", "entrada")
    _garante(
        r.status_code == 409 and codigo(r) == "sem_jornada_no_dia", f"{r.status_code} {codigo(r)}"
    )
    _garante(_marcacoes("luci", D(-6)) == [] and _tentativas("luci", D(-6)) == [], "gravou algo")


# ───────────────────────────── História 2 — o RH ─────────────────────────────


def _da_luci(itens: list[dict], tipo: str, dia: date | None = None) -> list[dict]:
    return [
        i
        for i in itens
        if i["tipo"] == tipo
        and i["pessoa"]["id"] == estado["luci"]
        and (dia is None or i["dia"] == dia.isoformat())
    ]


def cen_10_pendencias() -> None:
    # O dia que não fecha: sai para o almoço e não volta (no dia da semana do evento, a jornada
    # acompanha o evento).
    entrada = estado["inicio"] - timedelta(hours=6)
    agora_e(D(-7), _hhmm(entrada))
    bater("luci", "entrada", esperado=201)
    agora_e(D(-7), _hhmm(entrada + timedelta(hours=2)))
    bater("luci", "almoco_saida", esperado=201)
    agora_e(D(-4), "10:10")
    pedido = api(
        "luci",
        "POST",
        "/api/ponto/pedidos",
        esperado=201,
        json={
            "dia": D(-4).isoformat(),
            "tipo": "entrada",
            "hora": "10:00",
            "motivo": "GPS não pegou",
        },
    ).get_json()["pedido"]
    estado["pedido_entrada"] = pedido["id"]
    r = api(
        "luci",
        "POST",
        "/api/ponto/pedidos",
        json={
            "dia": D(-4).isoformat(),
            "tipo": "entrada",
            "hora": "10:00",
            "motivo": "de novo",
        },
    )
    _garante(
        r.status_code == 409 and codigo(r) == "pedido_repetido", "pedido repetido devia dar 409"
    )
    agora_e(D(), "09:00")
    itens = pendencias()
    pedidos = _da_luci(itens, "pedido_ajuste")
    _garante(
        len(pedidos) == 1 and pedidos[0]["pedido"]["id"] == pedido["id"], f"pedidos: {pedidos}"
    )
    _garante(_da_luci(itens, "dia_sem_batida", D(-9)), "faltou o dia sem batida")
    incompleto = _da_luci(itens, "dia_incompleto", D(-7))
    _garante(
        incompleto and incompleto[0]["falta"] == "almoco_volta", f"dia incompleto: {incompleto}"
    )
    _garante(
        not [
            i
            for i in itens
            if i["pessoa"]["id"] == estado["luci"] and i["dia"] == D(-3).isoformat()
        ],
        "dia normal apareceu nas pendências",
    )
    _garante(
        not [i for i in itens if i["dia"] == D().isoformat() and i["tipo"] != "pedido_ajuste"],
        "hoje não pode gerar pendência",
    )
    # Manter como falta: sai da lista, o débito fica (FR-020a).
    api(
        "rh",
        "POST",
        f"/api/rh/pessoas/{estado['luci']}/faltas",
        esperado=201,
        json={"dia": D(-9).isoformat()},
    )
    _garante(not _da_luci(pendencias(), "dia_sem_batida", D(-9)), "a falta mantida seguiu pendente")
    dia = dia_no_rh("luci", D(-9))
    _garante(dia["situacao"] == "falta" and dia["saldo_min"] == -360, f"débito da falta: {dia}")
    r = api(
        "rh", "POST", f"/api/rh/pessoas/{estado['luci']}/faltas", json={"dia": D(-9).isoformat()}
    )
    _garante(
        r.status_code == 409 and codigo(r) == "falta_ja_registrada", "falta repetida devia dar 409"
    )
    r = api(
        "rh", "POST", f"/api/rh/pessoas/{estado['luci']}/faltas", json={"dia": D(-3).isoformat()}
    )
    _garante(r.status_code == 400, "dia com batida não é falta")
    total = api("rh", "GET", "/api/rh/dashboard", esperado=200).get_json()["pendencias_total"]
    _garante(total == len(pendencias()), "o total do painel não bate com a lista")


def cen_11_pedido_aceito() -> None:
    agora_e(D(), "09:05")
    item = _da_luci(pendencias(), "pedido_ajuste")[0]
    recusas = [t["motivo_recusa"] for t in item["tentativas"]]
    _garante("fora_do_local" in recusas, f"o pedido devia mostrar a tentativa barrada: {recusas}")
    _garante(any(t.get("distancia_m") for t in item["tentativas"]), "tentativa sem distância")
    avisado = _um(
        "SELECT count(*) FROM notifications WHERE kind = 'ponto.pedido_ajuste' AND entity_id = :i AND user_id = :u",
        i=estado["pedido_entrada"],
        u=estado["rh"],
    )[0]
    _garante(avisado == 1, "o RH devia ter sido avisado do pedido")
    r = api(
        "rh",
        "POST",
        f"/api/rh/pedidos/{estado['pedido_entrada']}/decidir",
        esperado=200,
        json={"aceitar": True},
    )
    _garante("marcacao" in r.get_json(), "aceitar devia devolver a marcação")
    linhas = _marcacoes("luci", D(-4))
    _garante(len(linhas) == 1 and linhas[0][3] == "ajuste", f"marcação de ajuste: {linhas}")
    _garante(
        linhas[0][2] == datetime.combine(D(-4), time(10, 0)), f"hora do ajuste: {linhas[0][2]}"
    )
    _garante(
        linhas[0][7] == estado["pedido_entrada"] and linhas[0][8] == estado["rh"], "pedido/autor"
    )
    pedido = _um(
        "SELECT situacao, decidido_por FROM ponto_pedidos_ajuste WHERE id = :i",
        i=estado["pedido_entrada"],
    )
    _garante(pedido == ("aceito", estado["rh"]), f"pedido: {pedido}")
    motivo = _um("SELECT motivo FROM ponto_marcacoes WHERE id = :i", i=linhas[0][0])[0]
    _garante(motivo == "GPS não pegou", "o ajuste devia guardar o motivo")
    r = api(
        "rh", "POST", f"/api/rh/pedidos/{estado['pedido_entrada']}/decidir", json={"aceitar": True}
    )
    _garante(
        r.status_code == 409 and codigo(r) == "ja_decidido", "decidir duas vezes devia dar 409"
    )
    avisos = _um(
        "SELECT count(*) FROM notifications WHERE kind = 'ponto.pedido_decidido' AND user_id = :u",
        u=estado["luci"],
    )[0]
    _garante(avisos == 1, "a pessoa devia ter sido avisada da decisão")


def cen_12_pedido_recusado() -> None:
    agora_e(D(), "09:10")
    pedido = api(
        "luci",
        "POST",
        "/api/ponto/pedidos",
        esperado=201,
        json={
            "dia": D(-4).isoformat(),
            "tipo": "saida",
            "hora": "17:00",
            "motivo": "esqueci",
        },
    ).get_json()["pedido"]["id"]
    estado["pedido_saida"] = pedido
    r = api("rh", "POST", f"/api/rh/pedidos/{pedido}/decidir", json={"aceitar": False})
    _garante(
        r.status_code == 400 and "motivo" in r.get_json()["error"]["fields"], "recusa sem motivo"
    )
    api(
        "rh",
        "POST",
        f"/api/rh/pedidos/{pedido}/decidir",
        esperado=200,
        json={"aceitar": False, "motivo": "Você saiu às 15h."},
    )
    _garante([m[1] for m in _marcacoes("luci", D(-4))] == ["entrada"], "a recusa criou marcação")
    situacao = _um(
        "SELECT situacao, motivo_recusa FROM ponto_pedidos_ajuste WHERE id = :i", i=pedido
    )
    _garante(situacao == ("recusado", "Você saiu às 15h."), f"pedido: {situacao}")
    avisos = _um(
        "SELECT count(*) FROM notifications WHERE kind = 'ponto.pedido_decidido' AND user_id = :u AND entity_id = :i",
        u=estado["luci"],
        i=pedido,
    )[0]
    _garante(avisos == 1, "a pessoa devia ter sido avisada da recusa")
    _garante(
        dia_no_rh("luci", D(-4))["pendencias"] == ["falta_saida"], "o dia devia seguir sem saída"
    )


def cen_13_comum_no_rh() -> None:
    agora_e(D(), "09:15")
    luci = estado["luci"]
    for metodo, caminho in (
        ("GET", "/api/rh/dashboard"),
        ("GET", "/api/rh/pendencias"),
        ("GET", "/api/rh/equipe"),
        ("GET", f"/api/rh/pessoas/{luci}"),
        ("GET", f"/api/rh/pessoas/{luci}/ponto"),
        ("GET", "/api/rh/ausencias"),
        ("GET", "/api/rh/dias-sem-expediente"),
        ("PUT", "/api/rh/sede"),
        ("POST", f"/api/rh/pessoas/{luci}/jornadas"),
        ("POST", f"/api/rh/pessoas/{luci}/marcacoes"),
        ("POST", f"/api/rh/pessoas/{luci}/faltas"),
        ("POST", f"/api/rh/pedidos/{estado['pedido_saida']}/decidir"),
        ("PATCH", f"/api/rh/pessoas/{luci}"),
    ):
        r = api("colega", metodo, caminho, json={})
        _garante(r.status_code == 403, f"{metodo} {caminho} como colega → {r.status_code}")
        _garante("pendencias" not in (r.get_json() or {}), "vazou dado")
    pedido = api(
        "luci",
        "POST",
        "/api/ponto/pedidos",
        esperado=201,
        json={
            "dia": D(-7).isoformat(),
            "tipo": "almoco_volta",
            "hora": "13:00",
            "motivo": "esqueci a volta",
        },
    ).get_json()["pedido"]["id"]
    r = api("colega", "DELETE", f"/api/ponto/pedidos/{pedido}")
    _garante(r.status_code == 404, f"cancelar pedido de outra pessoa → {r.status_code}")
    _garante(
        _um("SELECT situacao FROM ponto_pedidos_ajuste WHERE id = :i", i=pedido)[0] == "a_decidir",
        "o pedido de outra pessoa foi alterado",
    )
    api("luci", "DELETE", f"/api/ponto/pedidos/{pedido}", esperado=200)
    _garante(api(None, "GET", "/api/ponto/meu").status_code == 401, "anônimo devia receber 401")
    _garante(api(None, "GET", "/api/rh/pendencias").status_code == 401, "anônimo devia receber 401")


# ───────────────────────────── História 3 — ausência ─────────────────────────────


def _avisar(chave: str, dia: date, *, com_anexo: bool = True, esperado: int | None = 201, **extra):
    form = {
        "tipo": "atestado",
        "inicio": dia.isoformat(),
        "fim": dia.isoformat(),
        "motivo": "consulta",
        **extra,
    }
    if com_anexo:
        form["anexos"] = (io.BytesIO(PDF), "atestado.pdf")
    return api(
        chave,
        "POST",
        "/api/ponto/ausencias",
        data=form,
        content_type="multipart/form-data",
        esperado=esperado,
    )


def cen_14_ausencia_aceita() -> None:
    agora_e(D(), "09:30")
    ausencia = _avisar("luci", D(-12)).get_json()["ausencia"]
    estado["ausencia"], estado["atestado"] = ausencia["id"], ausencia["anexos"][0]["url"]
    _garante(ausencia["situacao"] == "a_decidir" and len(ausencia["anexos"]) == 1, f"{ausencia}")
    arquivo = Path(app.config["UPLOAD_FOLDER"]) / estado["atestado"][len("/uploads/") :]
    _garante(arquivo.exists(), "o atestado não foi gravado no disco")
    corpo = _um(
        "SELECT body FROM notifications WHERE kind = 'rh.ausencia_nova' AND entity_id = :i AND user_id = :u",
        i=ausencia["id"],
        u=estado["rh"],
    )
    _garante(
        corpo is not None and "consulta" not in (corpo[0] or ""), "aviso ausente ou com o motivo"
    )
    _garante(_da_luci(pendencias(), "ausencia"), "a ausência devia estar nas pendências")
    r = _avisar("luci", D(-12), com_anexo=False, tipo="falta", esperado=None)
    _garante(r.status_code == 400, "a pessoa não pode registrar o tipo falta")
    ruim = api(
        "luci",
        "POST",
        "/api/ponto/ausencias",
        content_type="multipart/form-data",
        data={
            "tipo": "outro",
            "inicio": D(-11).isoformat(),
            "fim": D(-11).isoformat(),
            "motivo": "x",
            "anexos": (io.BytesIO(b"<html>"), "pagina.html"),
        },
    )
    _garante(
        ruim.status_code == 400 and "anexos" in ruim.get_json()["error"]["fields"], "aceitou .html"
    )
    api(
        "rh",
        "POST",
        f"/api/rh/ausencias/{ausencia['id']}/decidir",
        esperado=200,
        json={"aceitar": True},
    )
    dia = dia_no_rh("luci", D(-12))
    _garante(
        dia["situacao"] == "ausencia" and dia["previsto_min"] == 0 and dia["saldo_min"] == 0,
        f"{dia}",
    )
    _garante(not _da_luci(pendencias(), "dia_sem_batida", D(-12)), "o dia abonado seguiu pendente")
    r = api("luci", "DELETE", f"/api/ponto/ausencias/{ausencia['id']}")
    _garante(r.status_code == 409 and codigo(r) == "ja_decidida", "cancelar ausência decidida")
    # Trecho do dia: só as horas do trecho são abonadas (regra 1).
    trecho = ponto_calculo.previsto_do_dia(
        Contexto(
            dia=D(-12),
            hoje=D(),
            previsto=Previsto(time(10), time(17), 60),
            ausencias=[ponto_calculo.AusenciaNoDia(True, time(10), time(12))],
        )
    )
    _garante(trecho == 240, f"trecho de 2h devia deixar 240 min, deixou {trecho}")


def cen_15_ausencia_recusada() -> None:
    agora_e(D(), "09:40")
    ausencia = _avisar("luci", D(-11), com_anexo=False).get_json()["ausencia"]["id"]
    r = api("rh", "POST", f"/api/rh/ausencias/{ausencia}/decidir", json={"aceitar": False})
    _garante(r.status_code == 400, "recusa sem motivo devia dar 400")
    api(
        "rh",
        "POST",
        f"/api/rh/ausencias/{ausencia}/decidir",
        esperado=200,
        json={"aceitar": False, "motivo": "Sem comprovante."},
    )
    dia = dia_no_rh("luci", D(-11))
    _garante(dia["situacao"] == "falta" and dia["saldo_min"] == -360, f"dia recusado: {dia}")
    avisos = _um(
        "SELECT count(*) FROM notifications WHERE kind = 'rh.ausencia_decidida' AND user_id = :u",
        u=estado["luci"],
    )[0]
    _garante(avisos == 2, f"a pessoa devia ter dois avisos de decisão, tem {avisos}")
    # Cancelar enquanto não há decisão.
    outra = _avisar("luci", D(-10), com_anexo=False).get_json()["ausencia"]["id"]
    api("luci", "DELETE", f"/api/ponto/ausencias/{outra}", esperado=200)
    _garante(
        _um("SELECT situacao FROM rh_ausencias WHERE id = :i", i=outra)[0] == "cancelada",
        "cancelar",
    )
    _garante(_da_luci(pendencias(), "dia_sem_batida", D(-10)), "o dia devia voltar a pedir batida")


def cen_16_atestado_de_outro() -> None:
    url = estado["atestado"]
    _garante(api("colega", "GET", url).status_code == 404, "o colega abriu o atestado")
    _garante(api("semjornada", "GET", url).status_code == 404, "outro papel abriu o atestado")
    _garante(api(None, "GET", url).status_code in (302, 401), "anônimo abriu o atestado")
    _garante(api("luci", "GET", url).status_code == 200, "a dona não abriu o próprio atestado")
    _garante(api("rh", "GET", url).status_code == 200, "o RH não abriu o atestado")
    r = api(
        "colega",
        "POST",
        f"/api/ponto/ausencias/{estado['ausencia']}/anexos",
        data={"anexos": (io.BytesIO(PDF), "x.pdf")},
        content_type="multipart/form-data",
    )
    _garante(r.status_code == 404, f"anexar na ausência de outra pessoa → {r.status_code}")
    r = api("colega", "GET", "/api/ponto/ausencias", esperado=200)
    _garante(r.get_json()["ausencias"] == [], "o colega viu ausência de outra pessoa")


# ───────────────────────────── História 4 — ponto no evento ─────────────────────────────


def _contagem_do_dia() -> tuple[int, int]:
    return len(_marcacoes("luci", D(), vivas=False)), len(_tentativas("luci", D()))


def cen_18_fora_da_escala() -> None:
    api(
        "rh",
        "PATCH",
        f"/api/rh/pessoas/{estado['luci']}",
        esperado=200,
        json={"talent_id": estado["talento"]},
    )
    r = api(
        "rh", "PATCH", f"/api/rh/pessoas/{estado['colega']}", json={"talent_id": estado["talento"]}
    )
    _garante(
        r.status_code == 400 and "talent_id" in r.get_json()["error"]["fields"],
        "ficha em duas pessoas",
    )
    agora_e(estado["fim"].date(), _hhmm(estado["fim"] + timedelta(minutes=5)))
    antes = _contagem_do_dia()
    r = bater("luci", "saida", LOCAL_DO_EVENTO, evento=estado["outro_evento"])
    _garante(r.status_code == 403 and codigo(r) == "nao_escalado", f"{r.status_code} {codigo(r)}")
    _garante(_contagem_do_dia() == antes, "gravou algo para evento fora da escala")
    r = bater("colega", "saida", LOCAL_DO_EVENTO, evento=estado["evento"])
    _garante(r.status_code == 403 and codigo(r) == "nao_escalado", "sem ficha ligada devia dar 403")
    meu = api("colega", "GET", "/api/ponto/meu", esperado=200).get_json()
    _garante("eventos" not in meu["hoje"], "quem não tem ficha ligada não vê evento")
    r = bater("luci", "almoco_saida", LOCAL_DO_EVENTO, evento=estado["evento"])
    _garante(r.status_code == 400, "almoço não se bate em evento")


def cen_19_evento_cancelado() -> None:
    antes = _contagem_do_dia()
    r = bater("luci", "saida", LOCAL_DO_EVENTO, evento=estado["evento_cancelado"])
    _garante(
        r.status_code == 409 and codigo(r) == "evento_cancelado", f"{r.status_code} {codigo(r)}"
    )
    _garante(_contagem_do_dia() == antes, "gravou algo para evento cancelado")
    eventos = api("luci", "GET", "/api/ponto/meu", esperado=200).get_json()["hoje"]["eventos"]
    _garante(
        [e["id"] for e in eventos] == [estado["evento"]], f"lista de eventos do dia: {eventos}"
    )
    _garante(eventos[0]["batidas"] == ["saida"] and eventos[0]["local_conferivel"], f"{eventos[0]}")
    r = bater("luci", "saida", LOCAL_DO_EVENTO, evento=999999999)
    _garante(r.status_code == 404, "evento inexistente devia dar 404")


def cen_20_longe_do_evento() -> None:
    r = bater("luci", "saida", A_3_KM_DO_EVENTO, evento=estado["evento"])
    _garante(r.status_code == 409 and codigo(r) == "fora_do_local", f"{r.status_code} {codigo(r)}")
    erro = r.get_json()["error"]
    _garante(2900 < erro["distancia_m"] < 3100 and erro["raio_m"] == 500, f"extras: {erro}")
    _garante(_marcacoes("luci", D()) == [], "a batida longe do evento virou marcação")
    ultima = _tentativas("luci", D())[-1]
    _garante(ultima[0] == "fora_do_local" and ultima[2] == estado["evento"], f"tentativa: {ultima}")


def cen_21_endereco_nao_localizado() -> None:
    with app.app_context():
        db.session.execute(
            text("DELETE FROM evento_posicoes WHERE event_id = :e"), {"e": estado["evento"]}
        )
        db.session.commit()
    mapa["resposta"] = None
    try:
        r = bater("luci", "saida", LOCAL_DO_EVENTO, evento=estado["evento"])
        _garante(
            r.status_code == 409 and codigo(r) == "evento_sem_local", f"{r.status_code} {codigo(r)}"
        )
        _garante(_marcacoes("luci", D()) == [], "bateu sem conferir o local")
        _garante(_tentativas("luci", D())[-1][0] == "evento_sem_local", "tentativa não guardada")
        eventos = api("luci", "GET", "/api/ponto/meu", esperado=200).get_json()["hoje"]["eventos"]
        _garante(
            eventos[0]["local_conferivel"] is False, "a tela devia saber que não dá para conferir"
        )
    finally:
        mapa["resposta"] = LOCAL_DO_EVENTO
        with app.app_context():
            db.session.execute(
                text("DELETE FROM evento_posicoes WHERE event_id = :e"), {"e": estado["evento"]}
            )
            db.session.commit()


def cen_22_antes_do_termino() -> None:
    agora_e(D(), _hhmm(estado["fim"] - timedelta(minutes=150)))
    r = bater("luci", "saida", LOCAL_DO_EVENTO, evento=estado["evento"])
    _garante(
        r.status_code == 409 and codigo(r) == "fora_do_horario_do_evento",
        f"{r.status_code} {codigo(r)}",
    )
    _garante("a_partir_de" in r.get_json()["error"], "faltou dizer a partir de quando")
    _garante(_marcacoes("luci", D()) == [], "bateu a saída antes do término")
    _garante(
        _tentativas("luci", D())[-1][0] == "fora_do_horario_do_evento", "tentativa não guardada"
    )


def _em_evento_esperado() -> int:
    saida_prevista = estado["inicio"] + timedelta(hours=1)
    return int((estado["fim"] + timedelta(minutes=5) - saida_prevista).total_seconds() // 60)


def cen_17_saida_no_evento() -> None:
    agora_e(D(), _hhmm(estado["inicio"] - timedelta(hours=6)))
    bater("luci", "entrada", esperado=201)
    quando = agora_e(D(), _hhmm(estado["fim"] + timedelta(minutes=5)))
    bater("luci", "saida", LOCAL_DO_EVENTO, evento=estado["evento"], esperado=201)
    linhas = _marcacoes("luci", D())
    _garante([m[1] for m in linhas] == ["entrada", "saida"], f"marcações: {linhas}")
    _garante(
        linhas[1][5] == estado["evento"] and linhas[1][2] == quando, f"saída no evento: {linhas[1]}"
    )
    titulo = _um("SELECT evento_titulo FROM ponto_marcacoes WHERE id = :i", i=linhas[1][0])[0]
    _garante(bool(titulo), "o título do evento devia ficar copiado na marcação")
    meu = api("luci", "GET", f"/api/ponto/meu?mes={D():%Y-%m}", esperado=200).get_json()
    dia = next(d for d in meu["mes"]["dias"] if d["dia"] == D().isoformat())
    _garante(dia["situacao"] == "em_evento" and dia["saldo_min"] == 0, f"dia de evento: {dia}")
    _garante(dia["feito_min"] == dia["previsto_min"] == 360, f"jornada cumprida: {dia}")
    _garante(dia["em_evento_min"] == _em_evento_esperado(), f"em evento: {dia['em_evento_min']}")
    _garante(
        meu["semana"]["em_evento_min"] >= dia["em_evento_min"], "a semana devia somar o em evento"
    )
    _garante(
        meu["hoje"]["situacao"] == "fechado" and meu["hoje"]["proximas"] == [],
        f"hoje: {meu['hoje']}",
    )
    vaga = _um("SELECT talent_id, cache_value FROM event_roles WHERE id = :r", r=estado["vaga"])
    _garante(vaga[0] == estado["talento"], "o ponto mexeu na escala")
    # O espelho: entrada no evento de manhã, saída na sede (núcleo puro, mesma regra 4).
    espelho = ponto_calculo.calcular_dia(
        Contexto(
            dia=D(),
            hoje=D(1),
            previsto=Previsto(time(10), time(17), 60),
            batidas=[
                Batida("entrada", datetime.combine(D(), time(8)), event_id=1, com_evento=True),
                Batida("saida", datetime.combine(D(), time(15))),
            ],
        )
    )
    _garante(
        (espelho.situacao, espelho.saldo_min, espelho.em_evento_min) == ("em_evento", 0, 120),
        f"espelho: {espelho}",
    )
    # O caso da Lucimara pelo núcleo: 10h–17h, saída no evento às 19h05 (SC-003).
    luci = ponto_calculo.calcular_dia(
        Contexto(
            dia=D(),
            hoje=D(1),
            previsto=Previsto(time(10), time(17), 60),
            batidas=[
                Batida("entrada", datetime.combine(D(), time(10))),
                Batida("saida", datetime.combine(D(), time(19, 5)), event_id=1, com_evento=True),
            ],
        )
    )
    _garante((luci.saldo_min, luci.em_evento_min) == (0, 125), f"caso da Lucimara: {luci}")


def cen_23_ajuste_com_evento() -> None:
    hora = _hhmm(estado["fim"] + timedelta(minutes=10))
    corpo = {"dia": D().isoformat(), "tipo": "saida", "hora": hora, "motivo": "saí mais tarde"}
    r = api(
        "luci", "POST", "/api/ponto/pedidos", json={**corpo, "event_id": estado["outro_evento"]}
    )
    _garante(r.status_code in (400, 403), f"pedido em evento fora da escala → {r.status_code}")
    # O pedido feito depois escolhe o evento do dia: a lista traz só os da escala da própria pessoa.
    do_dia = api(
        "luci", "GET", f"/api/ponto/eventos?dia={D().isoformat()}", esperado=200
    ).get_json()
    _garante(
        [e["id"] for e in do_dia["eventos"]] == [estado["evento"]],
        f"eventos do dia para o ajuste: {do_dia}",
    )
    do_colega = api("colega", "GET", f"/api/ponto/eventos?dia={D().isoformat()}", esperado=200)
    _garante(
        do_colega.get_json()["eventos"] == [], "quem não tem ficha ligada viu evento para vincular"
    )
    pedido = api(
        "luci",
        "POST",
        "/api/ponto/pedidos",
        esperado=201,
        json={**corpo, "event_id": estado["evento"]},
    ).get_json()["pedido"]
    _garante(pedido["evento"]["id"] == estado["evento"], f"pedido sem evento: {pedido}")
    antiga = _marcacoes("luci", D())[1][0]
    api(
        "rh",
        "POST",
        f"/api/rh/pedidos/{pedido['id']}/decidir",
        esperado=200,
        json={"aceitar": True},
    )
    vivas = _marcacoes("luci", D())
    _garante([m[1] for m in vivas] == ["entrada", "saida"], f"vivas: {vivas}")
    nova = vivas[1]
    _garante(
        nova[3] == "ajuste" and nova[5] == estado["evento"] and nova[6] == antiga, f"ajuste: {nova}"
    )
    anulada = _um("SELECT anulada_em, anulada_por FROM ponto_marcacoes WHERE id = :i", i=antiga)
    _garante(
        anulada[0] is not None and anulada[1] == estado["rh"],
        "a antiga devia ficar anulada, não apagada",
    )
    _garante(
        dia_no_rh("luci", D())["situacao"] == "em_evento", "o dia devia seguir como dia de evento"
    )
    _garante(len(dia_no_rh("luci", D())["anuladas"]) == 1, "o RH devia ver a marcação anulada")
    # Tirada da escala depois da batida: a marcação fica e vira pendência do RH (FR-034).
    with app.app_context():
        db.session.execute(
            text("UPDATE event_roles SET talent_id = NULL WHERE id = :r"), {"r": estado["vaga"]}
        )
        db.session.commit()
    agora_e(D(2), "09:00")
    rever = _da_luci(pendencias(), "batida_a_rever", D())
    _garante(rever and rever[0]["motivo"] == "fora_da_escala", f"batida a rever: {rever}")
    api("rh", "POST", f"/api/rh/marcacoes/{rever[0]['marcacao_id']}/revista", esperado=200)
    _garante(not _da_luci(pendencias(), "batida_a_rever", D()), "a batida revista seguiu pendente")
    _garante(len(_marcacoes("luci", D())) == 2, "a marcação sumiu")
    agora_e(D(), "23:00")


# ───────────────────────────── História 5 — férias ─────────────────────────────


def cen_24_direito() -> None:
    agora_e(date(2026, 11, 25), "12:00")
    sem = ferias()
    _garante(sem is None, "sem regra não devia haver bloco de férias")
    r = api(
        "rh",
        "POST",
        f"/api/rh/pessoas/{estado['luci']}/ferias",
        json={"tipo": "ajuste", "dias": 1, "motivo": "x"},
    )
    _garante(r.status_code == 409 and codigo(r) == "sem_regra_de_ferias", "lançar sem regra")
    detalhe = api(
        "rh",
        "PATCH",
        f"/api/rh/pessoas/{estado['luci']}",
        esperado=200,
        json={"admitido_em": "2024-03-01", "ferias_dias_por_ano": 30},
    ).get_json()
    _garante(
        detalhe["ferias_dias_por_ano"] == 30 and detalhe["admitido_em"] == "2024-03-01",
        f"{detalhe}",
    )
    bloco = ferias()
    _garante(bloco["direito"] == 60 and bloco["saldo"] == 60, f"direito: {bloco}")
    _garante(
        bloco["proximo_direito_em"] == "2027-03-01",
        f"próximo direito: {bloco['proximo_direito_em']}",
    )
    r = api("rh", "PATCH", f"/api/rh/pessoas/{estado['luci']}", json={"admitido_em": "2030-01-01"})
    _garante(r.status_code == 400, "data de início futura devia ser recusada")


def cen_25_periodo() -> None:
    agora_e(D(), "12:00")
    antes = ferias()["saldo"]
    periodo = {"tipo": "periodo", "inicio": D(10).isoformat(), "fim": D(24).isoformat()}
    depois = api(
        "rh", "POST", f"/api/rh/pessoas/{estado['luci']}/ferias", esperado=201, json=periodo
    ).get_json()["ferias"]
    _garante(
        depois["saldo"] == antes - 15 and depois["tirados"] == 15,
        f"saldo: {antes} → {depois['saldo']}",
    )
    _garante(depois["lancamentos"][0]["autor"], "o lançamento devia guardar o autor")
    dia = dia_no_rh("luci", D(12))
    _garante(dia["situacao"] == "ferias" and dia["previsto_min"] == 0, f"dia de férias: {dia}")
    r = _avisar("luci", D(11), com_anexo=False, esperado=None)
    _garante(
        r.status_code == 409 and codigo(r) == "em_ferias",
        "ausência sobre férias devia ser recusada",
    )
    # Batida em dia de férias é aceita e vira "batida a rever" para o RH (núcleo puro).
    veio = ponto_calculo.calcular_dia(
        Contexto(
            dia=D(12),
            hoje=D(13),
            previsto=Previsto(time(10), time(17), 60),
            em_ferias=True,
            batidas=[
                Batida("entrada", datetime.combine(D(12), time(10))),
                Batida("saida", datetime.combine(D(12), time(17))),
            ],
        )
    )
    _garante(veio.rever == "dia_de_ferias" and veio.previsto_min == 0, f"batida em férias: {veio}")
    agora_e(D(26), "09:00")
    itens = _da_luci(pendencias(), "dia_sem_batida")
    nas_ferias = [i for i in itens if D(10).isoformat() <= i["dia"] <= D(24).isoformat()]
    _garante(not nas_ferias, f"dia de férias virou pendência: {nas_ferias}")
    _garante(
        any(i["dia"] == D(25).isoformat() for i in itens),
        "o dia depois das férias devia cobrar batida",
    )
    agora_e(D(), "12:10")
    meu = api("luci", "GET", "/api/ponto/meu", esperado=200).get_json()
    _garante(meu["ferias"]["saldo"] == depois["saldo"], "a pessoa devia ver o próprio saldo")
    _garante("autor" not in meu["ferias"]["lancamentos"][0], "a pessoa não precisa ver o autor")


def cen_26_falta_descontada() -> None:
    agora_e(D(), "12:20")
    antes = ferias()["saldo"]
    _garante(dia_no_rh("luci", D(-10))["saldo_min"] == -360, "o dia devia ser uma falta com débito")
    bloco = api(
        "rh",
        "POST",
        f"/api/rh/pessoas/{estado['luci']}/ferias",
        esperado=201,
        json={"tipo": "falta", "dia": D(-10).isoformat()},
    ).get_json()["ferias"]
    _garante(bloco["saldo"] == antes - 1 and bloco["descontados"] == 1, f"desconto: {bloco}")
    dia = dia_no_rh("luci", D(-10))
    _garante(dia["saldo_min"] == 0 and dia["falta_descontada"] is True, f"dia descontado: {dia}")
    _garante(
        not _da_luci(pendencias(), "dia_sem_batida", D(-10)), "a falta descontada seguiu pendente"
    )
    r = api(
        "rh",
        "POST",
        f"/api/rh/pessoas/{estado['luci']}/ferias",
        json={"tipo": "falta", "dia": D(-10).isoformat()},
    )
    _garante(r.status_code == 409 and codigo(r) == "falta_ja_descontada", "descontar duas vezes")
    r = api(
        "rh",
        "POST",
        f"/api/rh/pessoas/{estado['luci']}/ferias",
        json={"tipo": "falta", "dia": D(-3).isoformat()},
    )
    _garante(
        r.status_code == 400 and "dia" in r.get_json()["error"]["fields"],
        "dia com batida não é falta",
    )
    lancamento = next(f for f in bloco["lancamentos"] if f["tipo"] == "falta")["id"]
    desfeito = api("rh", "DELETE", f"/api/rh/ferias/{lancamento}", esperado=200).get_json()[
        "ferias"
    ]
    _garante(desfeito["saldo"] == antes, "desfazer devia devolver o dia")
    _garante(dia_no_rh("luci", D(-10))["saldo_min"] == -360, "desfazer devia devolver o débito")
    removido = _um(
        "SELECT removido_em, removido_por FROM rh_ferias_lancamentos WHERE id = :i", i=lancamento
    )
    _garante(
        removido[0] is not None and removido[1] == estado["rh"], "a remoção devia ficar registrada"
    )
    r = api("rh", "DELETE", f"/api/rh/ferias/{lancamento}")
    _garante(r.status_code == 409 and codigo(r) == "ja_removido", "remover duas vezes")


def cen_27_ajuste_de_saldo() -> None:
    antes = ferias()["saldo"]
    r = api(
        "rh",
        "POST",
        f"/api/rh/pessoas/{estado['luci']}/ferias",
        json={"tipo": "ajuste", "dias": -20},
    )
    _garante(
        r.status_code == 400 and "motivo" in r.get_json()["error"]["fields"], "ajuste sem motivo"
    )
    bloco = api(
        "rh",
        "POST",
        f"/api/rh/pessoas/{estado['luci']}/ferias",
        esperado=201,
        json={"tipo": "ajuste", "dias": -20, "motivo": "férias de julho de 2025"},
    ).get_json()["ferias"]
    _garante(bloco["saldo"] == antes - 20 and bloco["ajustes"] == -20, f"ajuste: {bloco}")
    motivo = _um(
        "SELECT motivo, criado_por FROM rh_ferias_lancamentos WHERE user_id = :u AND tipo = 'ajuste'",
        u=estado["luci"],
    )
    _garante(motivo == ("férias de julho de 2025", estado["rh"]), f"motivo/autor: {motivo}")


def cen_28_periodo_em_conflito() -> None:
    quantos = _um(
        "SELECT count(*) FROM rh_ferias_lancamentos WHERE user_id = :u", u=estado["luci"]
    )[0]
    r = api(
        "rh",
        "POST",
        f"/api/rh/pessoas/{estado['luci']}/ferias",
        json={"tipo": "periodo", "inicio": D(20).isoformat(), "fim": D(30).isoformat()},
    )
    _garante(
        r.status_code == 409 and codigo(r) == "periodo_em_conflito", f"{r.status_code} {codigo(r)}"
    )
    _garante(
        r.get_json()["error"]["periodo"]["inicio"] == D(10).isoformat(), "faltou apontar o conflito"
    )
    r = api(
        "rh",
        "POST",
        f"/api/rh/pessoas/{estado['luci']}/ferias",
        json={"tipo": "periodo", "inicio": D(100).isoformat(), "fim": D(300).isoformat()},
    )
    _garante(r.status_code == 409 and codigo(r) == "passa_do_saldo", f"{r.status_code} {codigo(r)}")
    _garante(r.get_json()["error"]["faltam"] > 0, "faltou dizer quantos dias passam")
    r = api(
        "rh",
        "POST",
        f"/api/rh/pessoas/{estado['luci']}/ferias",
        json={"tipo": "periodo", "inicio": D(40).isoformat(), "fim": D(39).isoformat()},
    )
    _garante(r.status_code == 400, "fim antes do início")
    agora = _um("SELECT count(*) FROM rh_ferias_lancamentos WHERE user_id = :u", u=estado["luci"])[
        0
    ]
    _garante(agora == quantos, "a recusa gravou lançamento")


def cen_29_comum_nas_ferias() -> None:
    luci = estado["luci"]
    quantos = _um("SELECT count(*) FROM rh_ferias_lancamentos WHERE user_id = :u", u=luci)[0]
    r = api(
        "colega",
        "POST",
        f"/api/rh/pessoas/{luci}/ferias",
        json={"tipo": "ajuste", "dias": 5, "motivo": "quero"},
    )
    _garante(r.status_code == 403, f"lançar férias como colega → {r.status_code}")
    r = api(
        "luci",
        "POST",
        f"/api/rh/pessoas/{luci}/ferias",
        json={"tipo": "ajuste", "dias": 5, "motivo": "quero"},
    )
    _garante(r.status_code == 403, f"a própria pessoa lançando férias → {r.status_code}")
    _garante(
        api("colega", "GET", f"/api/rh/pessoas/{luci}/ferias").status_code == 403,
        "ler férias de outro",
    )
    _garante(
        api("colega", "DELETE", "/api/rh/ferias/1").status_code == 403, "remover férias como colega"
    )
    meu = api("colega", "GET", "/api/ponto/meu", esperado=200).get_json()
    _garante("ferias" not in meu, "o colega (sem regra) não devia ver bloco de férias")
    agora = _um("SELECT count(*) FROM rh_ferias_lancamentos WHERE user_id = :u", u=luci)[0]
    _garante(agora == quantos, "alguém sem permissão lançou férias")


def cen_30_ver_como() -> None:
    agora_e(D(), "10:00")
    todos = [
        {"dia": n, "entrada": "10:00", "saida": "17:00", "intervalo_min": 60} for n in range(7)
    ]
    api(
        "rh",
        "POST",
        f"/api/rh/pessoas/{estado['rh']}/jornadas",
        esperado=201,
        json={"inicio_em": D().isoformat(), "dias": todos},
    )
    eu = api(
        "rh", "POST", "/api/auth/impersonate", esperado=200, json={"role": "CASTING"}
    ).get_json()
    _garante(eu["impersonating"] == "CASTING" and eu["is_superadmin"] is False, f"ver como: {eu}")
    _garante(eu["pode_gerir_rh"] is True and eu["bate_ponto"] is True, "o papel real devia valer")
    marcacao = bater("rh", "entrada", esperado=201).get_json()["marcacao"]["id"]
    dono = _um("SELECT user_id, criado_por FROM ponto_marcacoes WHERE id = :i", i=marcacao)
    _garante(dono == (estado["rh"], estado["rh"]), f"a marcação não é do usuário real: {dono}")
    _garante(api("rh", "GET", "/api/rh/pendencias").status_code == 200, "o Ver como fechou o RH")
    _garante(
        api("rh", "GET", estado["atestado"]).status_code == 200, "o Ver como fechou o atestado"
    )
    api("rh", "DELETE", "/api/auth/impersonate", esperado=200)


def cen_31_limpeza() -> None:
    with app.app_context():
        limpar()
    p = f"{PREFIX}%"
    for tabela in (*_DO_USUARIO, "notifications"):
        sobrou = _um(
            f"SELECT count(*) FROM {tabela} WHERE user_id IN (SELECT id FROM users WHERE email LIKE :p)",
            p=p,
        )[0]
        _garante(sobrou == 0, f"sobrou linha em {tabela}")
    _garante(_um("SELECT count(*) FROM users WHERE email LIKE :p", p=p)[0] == 0, "usuário sobrou")
    _garante(
        _um("SELECT count(*) FROM talents WHERE full_name LIKE :p", p=p)[0] == 0, "talento sobrou"
    )
    _garante(
        _um("SELECT talent_id FROM event_roles WHERE id = :r", r=estado["vaga"])[0] is None,
        "a vaga não foi devolvida",
    )
    _garante(
        _um("SELECT count(*) FROM rh_dias_sem_expediente WHERE nome LIKE :p", p=p)[0] == 0,
        "feriado sobrou",
    )
    sede = _um(
        "SELECT ponto_sede_lat, ponto_sede_lng, ponto_raio_sede_m, ponto_raio_evento_m FROM site_settings WHERE id = 1"
    )
    _garante(tuple(sede) == tuple(estado["sede_antes"]), f"a sede não voltou ao que era: {sede}")
    if estado.get("atestado"):
        arquivo = Path(app.config["UPLOAD_FOLDER"]) / estado["atestado"][len("/uploads/") :]
        _garante(not arquivo.exists(), "o atestado de teste ficou no disco")
    orfas = _um(
        "SELECT count(*) FROM notifications WHERE kind IN "
        "('ponto.pedido_ajuste', 'ponto.pedido_decidido', 'rh.ausencia_nova', 'rh.ausencia_decidida') "
        "AND title LIKE :p",
        p=f"%{PREFIX}%",
    )[0]
    _garante(orfas == 0, f"{orfas} avisos do verify ficaram para usuários reais")


def main() -> int:
    print("Feature 363 — ponto pelo celular, ausência e férias")
    passos = [
        ("1. jornada com vigência", cen_01_jornada_com_vigencia),
        ("2. entrada dentro do raio", cen_02_entrada_no_local),
        ("3. entrada a 2 km (DEVE falhar)", cen_03_entrada_longe),
        ("4. sem posição e imprecisa (DEVE falhar)", cen_04_sem_posicao_e_imprecisa),
        ("5. almoço batido de duas horas", cen_05_almoco_batido),
        ("6. almoço não batido", cen_06_almoco_nao_batido),
        ("7. dois envios iguais", cen_07_dois_envios),
        ("8. tolerância de 4 e de 20 minutos", cen_08_tolerancia),
        ("9. sem jornada e dia fora da jornada (DEVE falhar)", cen_09_sem_jornada),
        ("10. pendências do RH e falta mantida", cen_10_pendencias),
        ("11. pedido de ajuste aceito", cen_11_pedido_aceito),
        ("12. pedido de ajuste recusado", cen_12_pedido_recusado),
        ("13. usuário comum no RH (DEVE falhar)", cen_13_comum_no_rh),
        ("14. ausência aceita abona", cen_14_ausencia_aceita),
        ("15. ausência recusada não abona", cen_15_ausencia_recusada),
        ("16. atestado de outra pessoa (DEVE falhar)", cen_16_atestado_de_outro),
        ("18. evento fora da escala (DEVE falhar)", cen_18_fora_da_escala),
        ("19. evento cancelado (DEVE falhar)", cen_19_evento_cancelado),
        ("20. longe do evento (DEVE falhar)", cen_20_longe_do_evento),
        ("21. endereço que o mapa não acha (DEVE falhar)", cen_21_endereco_nao_localizado),
        ("22. antes do término (DEVE falhar)", cen_22_antes_do_termino),
        ("17. entrada na sede, saída no evento", cen_17_saida_no_evento),
        ("23. ajuste vinculado a evento", cen_23_ajuste_com_evento),
        ("24. direito a férias", cen_24_direito),
        ("25. período de férias", cen_25_periodo),
        ("26. falta descontada e desfeita", cen_26_falta_descontada),
        ("27. ajuste de saldo", cen_27_ajuste_de_saldo),
        ("28. período em conflito (DEVE falhar)", cen_28_periodo_em_conflito),
        ("29. usuário comum nas férias (DEVE falhar)", cen_29_comum_nas_ferias),
        ("30. Ver como", cen_30_ver_como),
    ]
    try:
        preparar()
        for nome, fn in passos:
            cenario(nome, fn)
    finally:
        if MANTER:
            print("  --manter: semente deixada no banco (a próxima rodada limpa antes de começar)")
        else:
            cenario("31. limpeza", cen_31_limpeza)
    ok = sum(1 for _, passou, _ in resultados if passou)
    print(f"\n{ok}/{len(resultados)} OK")
    for nome, passou, erro in resultados:
        if not passou:
            print(f"  ✗ {nome}: {erro}")
    return 0 if ok == len(resultados) else 1


if __name__ == "__main__":
    raise SystemExit(main())
