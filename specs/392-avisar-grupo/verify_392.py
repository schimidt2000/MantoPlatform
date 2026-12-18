"""Verificação da 392 — Avisar grupo (imagem do evento para o WhatsApp da equipe).

Cenários (spec, seção Verificação):

 1. Comercial lê as opções: vaga ligada a ficha com foto → `ficha` (origem `vaga`, 2×); vaga sem
    ficha com ficha de mesmo nome → `ficha` (origem `nome`); personagem só no catálogo → `catalogo`.
 2. Texto padrão sem CPF, e-mail, telefone e "R$"; local sem `*Número:*`; data com dia da semana.
 3. Nenhuma chave de dinheiro no payload das opções.
 4. Comercial grava aviso com observações: 201; conferido por conexão separada (autor, conteúdo).
 5. Casting abre o detalhe: `avisos_grupo` traz o aviso, mais novo primeiro.
 6. Payload inválido (título vazio, observação longa, foto externa) → 400 com `fields`.
 7. Papel sem edição de evento (Ensaio) lê/grava → 403, nada gravado.              (DEVE falhar)
 8. Evento cancelado → 409.                                                         (DEVE falhar)
 9. Limpeza: eventos, avisos e usuários descartáveis apagados.

Cria eventos próprios (`google_event_id` com prefixo, fora do Google) e apaga no fim.

    $env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'
    $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
    .venv\\Scripts\\python.exe specs\\392-avisar-grupo\\verify_392.py
"""

from __future__ import annotations

import os
import sys
import traceback
import uuid
from collections.abc import Callable
from datetime import datetime
from pathlib import Path

import psycopg

sys.stdout.reconfigure(encoding="utf-8")
REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))
os.environ.setdefault("FLASK_ENV", "development")
os.environ.setdefault("MANTO_SEM_THREADS", "1")
if not os.environ.get("DATABASE_URL"):
    os.environ["DATABASE_URL"] = (REPO_ROOT / ".local-db-url").read_text(encoding="utf-8").strip()

if "localhost" not in os.environ["DATABASE_URL"] and "127.0.0.1" not in os.environ["DATABASE_URL"]:
    sys.exit("Recuso rodar fora de um banco local.")

from app import create_app, db, limiter  # noqa: E402
from app.constants import RoleName  # noqa: E402
from app.figurino.drive_service import normalize_name  # noqa: E402
from app.models import (  # noqa: E402
    CalendarEvent,
    CatalogCharacter,
    EventRole,
    FigurinoSheet,
    Role,
    User,
)

PREFIX = "__v392_"
SENHA = "verify-392-senha"
DSN = os.environ["DATABASE_URL"].replace("postgresql+psycopg://", "postgresql://")

DESCRICAO = (
    "Tem que ser o Dornelles<br>Levar saco vermelho para os presentes<br>"
    "*INFORMAÇÕES PARA PRÉ-CONTRATO — MANTO PRODUÇÕES*<br>*— Dados do Contratante —*<br>"
    "*Nome Completo Contratante:* Fulana de Tal<br>*CPF:* 123.456.789-09<br>"
    "*E-mail:* fulana@example.com<br>*Número de WhatsApp:* +55 (11) 97099-4286<br>"
    "*Tema do Evento:* Natal<br>*Valor:* R$ 1.500,00<br>*Nome do Aniversariante:* Joana"
)
LOCAL = (
    "Rua Visconde de Ouro Preto *Número:* 51 *Complemento:* 202 *Bairro:* Consolação "
    "*Cidade:* São Paulo *Estado:* SP"
)

app = create_app()
app.config["TESTING"] = True
limiter.enabled = False

resultados: list[tuple[str, bool, str]] = []
estado: dict = {}


def cenario(nome: str, fn: Callable[[], None]) -> None:
    try:
        fn()
        resultados.append((nome, True, ""))
        print(f"  OK     {nome}")
    except Exception as exc:  # noqa: BLE001 — o verify relata a falha e segue para a limpeza
        with app.app_context():
            db.session.rollback()
        resultados.append((nome, False, traceback.format_exc().strip().splitlines()[-1]))
        print(f"  FALHA  {nome}: {exc}")


def _garante(cond: bool, msg: str) -> None:
    if not cond:
        raise AssertionError(msg)


def _sql(consulta: str, *args):
    # Conexão separada: o autoflush da sessão do app esconderia falta de commit.
    with psycopg.connect(DSN, autocommit=True) as conn:
        cur = conn.execute(consulta, args)
        return cur.fetchall() if cur.description else None


def _limpar() -> None:
    with app.app_context():
        ids = [e.id for e in CalendarEvent.query.filter(CalendarEvent.title.like(f"{PREFIX}%"))]
        if ids:
            _sql("DELETE FROM event_group_notices WHERE event_id = ANY(%s)", ids)
            _sql("DELETE FROM event_roles WHERE event_id = ANY(%s)", ids)
            _sql("DELETE FROM event_logs WHERE event_id = ANY(%s)", ids)
            _sql("DELETE FROM calendar_events WHERE id = ANY(%s)", ids)
        for user in User.query.filter(User.email.like(f"{PREFIX}%")).all():
            user.roles.clear()
            db.session.delete(user)
        db.session.commit()


def _escolher_dados() -> None:
    """Ficha A e B com foto (nomes distintos) e um personagem do catálogo sem ficha com foto."""
    with app.app_context():
        com_foto = (
            FigurinoSheet.query.filter(FigurinoSheet.photo_filename.isnot(None))
            .order_by(FigurinoSheet.id)
            .all()
        )
        _garante(len(com_foto) >= 2, "precisa de 2 fichas com foto no banco local")
        normas_com_foto = {f.character_name_norm for f in com_foto}
        todas_normas = {f.character_name_norm for f in FigurinoSheet.query.all()}
        a, b = (
            com_foto[0],
            next(
                f for f in com_foto[1:] if f.character_name_norm != com_foto[0].character_name_norm
            ),
        )
        estado["ficha_a"] = (a.id, a.character_name)
        estado["ficha_b"] = (b.id, b.character_name)
        cat = None
        for c in CatalogCharacter.query.filter(CatalogCharacter.photo_url.isnot(None)).all():
            sheet_tem_foto = c.figurino_sheet_id and any(
                f.id == c.figurino_sheet_id for f in com_foto
            )
            if normalize_name(c.name) not in todas_normas and not sheet_tem_foto:
                cat = c
                break
        _garante(cat is not None, "precisa de personagem do catálogo com foto e sem ficha")
        estado["catalogo"] = (cat.name, cat.photo_url)
        _garante(normalize_name(cat.name) not in normas_com_foto, "catálogo colide com ficha")


def _usuario(papel: str) -> None:
    user = User(
        name=f"{PREFIX}{papel}",
        email=f"{PREFIX}{papel.lower()}@manto.local",
        is_active=True,
        has_access=True,
        must_change_password=False,
    )
    user.set_password(SENHA)
    user.roles.append(Role.query.filter_by(name=papel).one())
    db.session.add(user)


def _evento(sufixo: str, *, cancelado: bool = False) -> int:
    inicio = datetime(2027, 12, 20, 13, 0)  # segunda-feira
    ev = CalendarEvent(
        title=f"{PREFIX}{sufixo}",
        start_at=inicio,
        end_at=inicio.replace(hour=14),
        google_event_id=f"{PREFIX}{uuid.uuid4().hex[:10]}",
        location=LOCAL,
        description=DESCRICAO,
        cancelled_at=datetime.utcnow() if cancelado else None,
    )
    db.session.add(ev)
    db.session.flush()
    ficha_a_id, _ = estado["ficha_a"]
    _, nome_b = estado["ficha_b"]
    nome_cat, _ = estado["catalogo"]
    for _i in range(2):
        db.session.add(
            EventRole(event_id=ev.id, character_name=f"{PREFIX}Papai", figurino_sheet_id=ficha_a_id)
        )
    db.session.add(EventRole(event_id=ev.id, character_name=nome_b))
    db.session.add(EventRole(event_id=ev.id, character_name=nome_cat))
    return ev.id


def _preparar() -> None:
    _limpar()
    _escolher_dados()
    with app.app_context():
        for papel in (RoleName.COMERCIAL, RoleName.CASTING, RoleName.ENSAIO):
            _usuario(papel)
        estado["ev"] = _evento("EVENTO")
        estado["ev_cancelado"] = _evento("CANCELADO", cancelado=True)
        db.session.commit()


def _cliente(papel: str):
    client = app.test_client()
    resp = client.post(
        "/api/auth/login",
        json={"email": f"{PREFIX}{papel.lower()}@manto.local", "password": SENHA},
    )
    _garante(resp.status_code == 200, f"login {papel}: {resp.status_code}")
    return client


def _fields(resp) -> dict:
    """`fields` do envelope de `json_error` (`{"error": {"message", "fields"}}`)."""
    return (resp.get_json() or {}).get("error", {}).get("fields") or {}


def _payload_valido() -> dict:
    ficha_a_id, nome_a = estado["ficha_a"]
    return {
        "titulo": "Entrou evento",
        "blocos": {
            "personagens": True,
            "data": True,
            "local": True,
            "sobre": True,
            "observacao": True,
            "figurino": True,
        },
        "sobre": "Levar saco vermelho",
        "observacao": "Casa cheia de câmeras: chegar pronto",
        "data_texto": "Domingo, 20/12 · 13:00–14:00",
        "local_texto": "Rua Visconde de Ouro Preto, 51",
        "personagens": [
            {
                "nome": f"{PREFIX}Papai",
                "quantidade": 2,
                "fonte": "ficha",
                "ficha_id": ficha_a_id,
                "ficha_nome": nome_a,
                "foto_url": "/uploads/figurino_photos/x.jpg",
                "observacao": "Tem que ser o Dornelles",
            }
        ],
    }


def c1_opcoes() -> None:
    resp = _cliente(RoleName.COMERCIAL).get(f"/api/events/{estado['ev']}/aviso-grupo")
    _garante(
        resp.status_code == 200,
        f"GET opções: {resp.status_code} {resp.get_data(as_text=True)[:200]}",
    )
    dados = resp.get_json()
    estado["opcoes"] = dados
    por_nome = {p["nome"]: p for p in dados["personagens"]}
    papai = por_nome.get(f"{PREFIX}Papai")
    _garante(papai is not None and papai["quantidade"] == 2, f"Papai 2×: {papai}")
    _garante(papai["sugestao"] == "ficha", f"Papai sugestão: {papai['sugestao']}")
    _garante(papai["fichas"][0]["id"] == estado["ficha_a"][0], "Papai: ficha da vaga primeiro")
    _garante(papai["fichas"][0]["origem"] == "vaga", "Papai: origem vaga")
    _garante(bool(papai["fichas"][0]["foto_url"]), "Papai: foto da ficha")
    b = por_nome.get(estado["ficha_b"][1])
    _garante(b is not None and b["sugestao"] == "ficha", f"ficha por nome: {b}")
    _garante(b["fichas"][0]["origem"] == "nome", "ficha B: origem nome")
    c = por_nome.get(estado["catalogo"][0])
    _garante(c is not None and c["sugestao"] == "catalogo", f"catálogo: {c}")
    _garante(c["catalogo"][0]["foto_url"] == estado["catalogo"][1], "catálogo: foto individual")


def c2_textos() -> None:
    dados = estado["opcoes"]
    sobre = dados["sobre_padrao"]
    for proibido in ("123.456.789-09", "fulana@example.com", "97099", "R$", "Fulana de Tal"):
        _garante(proibido not in sobre, f"'{proibido}' vazou no texto padrão: {sobre!r}")
    _garante("Dornelles" in sobre, f"observação útil sumiu: {sobre!r}")
    _garante("Natal" in sobre, f"tema do evento sumiu: {sobre!r}")
    local = dados["local_texto"]
    _garante("*" not in local and "Número" not in local, f"local com rótulos: {local!r}")
    _garante("51" in local and "Consolação" in local, f"local perdeu dado: {local!r}")
    _garante(dados["data_texto"].lower().startswith("segunda"), f"data: {dados['data_texto']!r}")


def c3_sem_dinheiro() -> None:
    proibidas = ("cache", "price", "valor", "bv", "pag", "sale", "comiss")

    def varrer(no, caminho: str = "") -> None:
        if isinstance(no, dict):
            for k, v in no.items():
                _garante(
                    not any(p in k.lower() for p in proibidas), f"chave de dinheiro: {caminho}.{k}"
                )
                varrer(v, f"{caminho}.{k}")
        elif isinstance(no, list):
            for i, v in enumerate(no):
                varrer(v, f"{caminho}[{i}]")

    varrer(estado["opcoes"])


def c4_gravar() -> None:
    resp = _cliente(RoleName.COMERCIAL).post(
        f"/api/events/{estado['ev']}/aviso-grupo", json=_payload_valido()
    )
    _garante(
        resp.status_code == 201, f"POST: {resp.status_code} {resp.get_data(as_text=True)[:300]}"
    )
    estado["aviso_id"] = resp.get_json()["aviso"]["id"]
    linha = _sql(
        "SELECT event_id, created_by_name, payload->>'observacao',"
        " payload->'personagens'->0->>'observacao'"
        " FROM event_group_notices WHERE id = %s",
        estado["aviso_id"],
    )
    _garante(bool(linha), "aviso não está no banco (falta commit?)")
    event_id, autor, obs_geral, obs_personagem = linha[0]
    _garante(event_id == estado["ev"], "evento errado")
    _garante(autor == f"{PREFIX}{RoleName.COMERCIAL}", f"autor: {autor}")
    _garante(
        obs_geral == "Casa cheia de câmeras: chegar pronto", f"observação geral: {obs_geral!r}"
    )
    _garante(obs_personagem == "Tem que ser o Dornelles", f"observação: {obs_personagem!r}")


def c5_detalhe() -> None:
    # Segundo aviso, para provar a ordem (mais novo primeiro).
    segundo = _payload_valido() | {"titulo": "Mudança no evento"}
    resp = _cliente(RoleName.COMERCIAL).post(
        f"/api/events/{estado['ev']}/aviso-grupo", json=segundo
    )
    _garante(resp.status_code == 201, f"segundo POST: {resp.status_code}")
    resp = _cliente(RoleName.CASTING).get(f"/api/events/{estado['ev']}")
    _garante(resp.status_code == 200, f"detalhe: {resp.status_code}")
    avisos = resp.get_json().get("avisos_grupo")
    _garante(isinstance(avisos, list) and len(avisos) == 2, f"avisos_grupo: {avisos!r}"[:300])
    _garante(avisos[0]["titulo"] == "Mudança no evento", "ordem: mais novo primeiro")
    _garante(avisos[1]["id"] == estado["aviso_id"], "o primeiro aviso continua lá")
    _garante(avisos[0]["autor"] == f"{PREFIX}{RoleName.COMERCIAL}", "autor no detalhe")


def c6_invalido() -> None:
    client = _cliente(RoleName.COMERCIAL)
    url = f"/api/events/{estado['ev']}/aviso-grupo"
    resp = client.post(url, json=_payload_valido() | {"titulo": "  "})
    _garante(resp.status_code == 400 and "titulo" in _fields(resp), "título vazio")
    resp = client.post(url, json=_payload_valido() | {"observacao": "x" * 301})
    _garante(resp.status_code == 400 and "observacao" in _fields(resp), "obs longa")
    ruim = _payload_valido()
    ruim["personagens"][0]["foto_url"] = "https://exemplo.com/a.jpg"
    resp = client.post(url, json=ruim)
    _garante(resp.status_code == 400 and "personagens" in _fields(resp), "foto externa")
    total = _sql("SELECT count(*) FROM event_group_notices WHERE event_id = %s", estado["ev"])[0][0]
    _garante(total == 2, f"inválido gravou algo: {total}")


def c7_sem_papel() -> None:
    client = _cliente(RoleName.ENSAIO)
    url = f"/api/events/{estado['ev']}/aviso-grupo"
    _garante(client.get(url).status_code == 403, "Ensaio leu as opções")
    _garante(client.post(url, json=_payload_valido()).status_code == 403, "Ensaio gravou")
    total = _sql("SELECT count(*) FROM event_group_notices WHERE event_id = %s", estado["ev"])[0][0]
    _garante(total == 2, f"Ensaio gravou: {total}")


def c8_cancelado() -> None:
    resp = _cliente(RoleName.COMERCIAL).post(
        f"/api/events/{estado['ev_cancelado']}/aviso-grupo", json=_payload_valido()
    )
    _garante(resp.status_code == 409, f"cancelado: {resp.status_code}")


def main() -> int:
    print("verify_392 — Avisar grupo")
    try:
        _preparar()
        cenario("1. opções: sugestão por vaga, por nome e catálogo", c1_opcoes)
        cenario("2. texto padrão sem dado da cliente; local e data legíveis", c2_textos)
        cenario("3. nenhuma chave de dinheiro nas opções", c3_sem_dinheiro)
        cenario("4. Comercial grava (conexão separada)", c4_gravar)
        cenario("5. Casting vê avisos_grupo no detalhe, mais novo primeiro", c5_detalhe)
        cenario("6. payload inválido → 400 com fields", c6_invalido)
        cenario("7. Ensaio sem permissão → 403 (DEVE falhar)", c7_sem_papel)
        cenario("8. evento cancelado → 409 (DEVE falhar)", c8_cancelado)
    finally:
        try:
            _limpar()
            resultados.append(("9. limpeza", True, ""))
            print("  OK     9. limpeza")
        except Exception as exc:  # noqa: BLE001
            resultados.append(("9. limpeza", False, str(exc)))
            print(f"  FALHA  9. limpeza: {exc}")
    falhas = [r for r in resultados if not r[1]]
    print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} cenários OK")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
