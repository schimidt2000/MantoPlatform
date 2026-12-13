"""Verificação da feature 386 — aplicativo de celular (Entrega 1: aparelho, sessão e entrada direta).

Cenários (spec §Verificação; os de avisos e de exclusão entram com as Entregas 2 e 3):
 1. Login da equipe com `aparelho`, depois ligar a entrada direta: nasce a linha do aparelho; o banco
    guarda só o resumo do segredo.
 2. Entrar com o segredo (equipe): abre sessão da pessoa certa e o segredo gira.
 3. Ligar e entrar como artista.
 4. Segredo errado, vencido (91 dias) ou cancelado: mesma resposta, sem sessão.      (DEVE recusar)
 5. Segredo de artista não abre sessão de equipe, e o contrário.                     (DEVE recusar)
 6. Sair deste celular: o segredo dele deixa de entrar; o outro celular continua.
 7. Senha redefinida pelo Superadmin, usuário desativado, artista bloqueado; o artista troca a própria
    senha (pede a atual; o celular em uso fica, os outros saem).
 8. Entrar repetidas vezes com segredo errado: 429.                                   (DEVE recusar)
22. Sem sessão: ligar, desligar e consultar respondem 401; sair responde 204.        (DEVE recusar)
23. Sessão presa ao aparelho: depois de sair ou de o aparelho ser cancelado, o cookie antigo responde
    401 em `/api/auth/me` e não abre `/uploads`.                                      (DEVE recusar)
24. Repetir a mesma troca (resposta perdida): entra de novo, sem girar outra vez.
25. Segredo já trocado com outro próximo (cópia): cancela o aparelho e a sessão.     (DEVE recusar)
26. Ligar a entrada direta em sessão aberta pelo segredo, ou 10 min depois da senha: 403.  (DEVE recusar)
27. Entrada direta ligada e 12 h sem conferir: o cookie sozinho responde 401; o segredo reabre.
28. Novo login com senha na mesma instalação: a linha antiga é cancelada e a sessão dela cai.
29. Limpeza.

Sem dublê de serviço de fora: nada aqui fala com Google, e-mail ou avisos (e-mail suprimido, conferido
no início). Usuários e artistas descartáveis com o prefixo `__v386_`. Requisições FORA do
`app_context`; toda escrita conferida por conexão separada. O limite de tentativas fica desligado e é
ligado só no cenário 8.

Rodar (PowerShell, a partir do worktree)::

    $env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'
    $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
    C:\\Users\\schim\\Desktop\\Manto_Platform\\.venv\\Scripts\\python.exe specs\\386-app-celular\\verify_386.py
"""

from __future__ import annotations

import hashlib
import os
import secrets
import sys
import time
import traceback
from collections.abc import Callable
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))
os.environ.setdefault("FLASK_ENV", "development")
os.environ.setdefault("MANTO_SEM_THREADS", "1")
if not os.environ.get("DATABASE_URL"):
    os.environ["DATABASE_URL"] = (REPO_ROOT / ".local-db-url").read_text(encoding="utf-8").strip()

from sqlalchemy import create_engine, text  # noqa: E402

from app import create_app, db, limiter  # noqa: E402
from app.constants import RoleName  # noqa: E402
from app.models import Role, Talent, User  # noqa: E402

PREFIX = "__v386_"
SENHA = "Verify-386-senha!"
SENHA_NOVA = "Verify-386-outra!"
RECUSA = "Entre com a sua senha."

app = create_app()
app.config["TESTING"] = True
limiter.enabled = False

resultados: list[tuple[str, bool, str]] = []
estado: dict = {}
_externo = create_engine(os.environ["DATABASE_URL"], future=True)
_COOKIE = app.config.get("SESSION_COOKIE_NAME") or "session"


# ── utilitários ──────────────────────────────────────────────────────────────


def _no_banco(sql: str, **params):
    with _externo.connect() as conn:
        return conn.execute(text(sql), params).fetchall()


def _escreve(sql: str, **params) -> None:
    with _externo.begin() as conn:
        conn.execute(text(sql), params)


def cenario(nome: str, fn: Callable[[], None]) -> None:
    try:
        fn()
        resultados.append((nome, True, ""))
        print(f"  OK     {nome}")
    except Exception as exc:  # noqa: BLE001 — o relatório precisa de todos os cenários
        with app.app_context():
            db.session.rollback()
        resultados.append((nome, False, traceback.format_exc().strip().splitlines()[-1]))
        print(f"  FALHA  {nome}: {exc}")


def _garante(cond: bool, msg: str) -> None:
    if not cond:
        raise AssertionError(msg)


def _email(chave: str) -> str:
    return f"{PREFIX}{chave}@manto.local"


def _usuario(chave: str, *papeis: str) -> int:
    user = User(name=f"{PREFIX}{chave}", email=_email(chave), is_active=True, has_access=True)
    user.set_password(SENHA)
    user.must_change_password = False
    for p in papeis:
        user.roles.append(Role.query.filter_by(name=p).one())
    db.session.add(user)
    db.session.commit()
    return user.id


def _artista(chave: str) -> int:
    talento = Talent(
        full_name=f"{PREFIX}{chave}", email_contact=_email(chave), status="active", source="verify"
    )
    talento.set_password(SENHA)
    talento.must_change_password = False
    db.session.add(talento)
    db.session.commit()
    return talento.id


def _resumo(segredo: str) -> str:
    return hashlib.sha256(segredo.encode()).hexdigest()


def _segredo() -> str:
    return secrets.token_urlsafe(32)


def _aparelho(inst: str, plataforma: str = "android") -> dict:
    return {
        "instalacao_id": f"{PREFIX}{inst}",
        "plataforma": plataforma,
        "nome": "Aparelho do verify",
        "versao_casca": "0.0.1",
    }


def _login_equipe(chave: str, inst: str | None = None, senha: str = SENHA):
    c = app.test_client()
    corpo = {"email": _email(chave), "password": senha}
    if inst:
        corpo["aparelho"] = _aparelho(inst)
    r = c.post("/api/auth/login", json=corpo)
    _garante(r.status_code == 200, f"login equipe {chave} → {r.status_code}")
    return c, r.get_json()


def _login_artista(chave: str, inst: str | None = None, senha: str = SENHA):
    c = app.test_client()
    corpo = {"login": _email(chave), "password": senha}
    if inst:
        corpo["aparelho"] = _aparelho(inst, "ios")
    r = c.post("/api/portal/auth/login", json=corpo)
    _garante(r.status_code == 200, f"login artista {chave} → {r.status_code}")
    return c, r.get_json()


def _linha(inst: str):
    """A linha mais nova daquela instalação (ativa ou não)."""
    linhas = _no_banco(
        "SELECT id, user_id, talent_id, segredo_hash, segredo_anterior_hash, revogado_em, "
        "revogado_motivo FROM app_aparelhos WHERE instalacao_id = :i ORDER BY id DESC LIMIT 1",
        i=f"{PREFIX}{inst}",
    )
    _garante(bool(linhas), f"nenhuma linha de aparelho para {inst}")
    return linhas[0]


def _ligar(c, segredo: str):
    return c.post("/api/app/aparelhos/atual/entrada-direta", json={"segredo": segredo})


def _com_entrada_direta(login: Callable, chave: str, inst: str):
    """Login com aparelho e entrada direta ligada. Devolve (cliente, segredo)."""
    c, _ = login(chave, inst)
    segredo = _segredo()
    r = _ligar(c, segredo)
    _garante(r.status_code == 204, f"ligar a entrada direta ({inst}) → {r.status_code}")
    return c, segredo


def _entrar(segredo: str, novo: str | None = None):
    c = app.test_client()
    r = c.post("/api/app/entrar", json={"segredo": segredo, "novo": novo or _segredo()})
    return c, r


def _recusada(r, onde: str) -> None:
    _garante(r.status_code == 401, f"{onde}: esperava 401, veio {r.status_code}")
    msg = ((r.get_json() or {}).get("error") or {}).get("message")
    _garante(msg == RECUSA, f"{onde}: mensagem de recusa diferente ({msg!r})")


def _cookie(c) -> str:
    biscoito = c.get_cookie(_COOKIE)
    _garante(biscoito is not None, "o cliente não tem cookie de sessão")
    return biscoito.value


def _so_com_cookie(valor: str, caminho: str):
    """Repete um cookie antigo: cliente sem pote, cabeçalho montado à mão."""
    c = app.test_client(use_cookies=False)
    return c.get(caminho, headers={"Cookie": f"{_COOKIE}={valor}"})


class _Relogio:
    """Adianta o relógio da sessão (`app.app_celular.sessao._agora`) dentro de um `with`."""

    def __init__(self, segundos: int) -> None:
        self.segundos = segundos

    def __enter__(self) -> None:
        from app.app_celular import sessao

        self._sessao = sessao
        self._original = sessao._agora
        sessao._agora = lambda: int(time.time()) + self.segundos

    def __exit__(self, *_exc) -> None:
        self._sessao._agora = self._original


# ── cenários ─────────────────────────────────────────────────────────────────


def c1_login_e_liga() -> None:
    c, corpo = _login_equipe("eq1", "i1")
    _garante(
        corpo.get("app") == {"entrada_direta": False, "avisos": False},
        f"a resposta do login não trouxe `app`: {corpo.get('app')!r}",
    )
    linha = _linha("i1")
    _garante(linha.user_id == estado["eq1"] and linha.talent_id is None, "dono errado na linha")
    _garante(linha.revogado_em is None and linha.segredo_hash is None, "linha nasceu errada")
    a = _segredo()
    r = _ligar(c, a)
    _garante(r.status_code == 204, f"ligar → {r.status_code}")
    linha = _linha("i1")
    _garante(linha.segredo_hash == _resumo(a), "o banco não guardou o resumo do segredo")
    em_claro = _no_banco(
        "SELECT count(*) FROM app_aparelhos WHERE segredo_hash = :s OR segredo_anterior_hash = :s "
        "OR aviso_token = :s OR nome = :s OR instalacao_id = :s",
        s=a,
    )[0][0]
    _garante(em_claro == 0, "o segredo aparece em claro no banco")
    situacao = c.get("/api/app/aparelhos/atual").get_json()
    _garante(
        situacao
        == {"registrado": True, "entrada_direta": True, "avisos": False, "pode_ligar": True},
        f"situação do aparelho: {situacao!r}",
    )
    estado["s1"] = a


def c2_entra_pelo_segredo() -> None:
    b = _segredo()
    c, r = _entrar(estado["s1"], b)
    _garante(r.status_code == 200, f"entrar → {r.status_code}")
    corpo = r.get_json()
    _garante(corpo.get("lado") == "sistema", f"lado: {corpo.get('lado')!r}")
    _garante(corpo.get("perfil", {}).get("id") == estado["eq1"], "perfil de outra pessoa")
    me = c.get("/api/auth/me")
    _garante(me.status_code == 200 and me.get_json()["id"] == estado["eq1"], "/api/auth/me errado")
    linha = _linha("i1")
    _garante(linha.segredo_hash == _resumo(b), "o segredo não girou")
    _garante(linha.segredo_anterior_hash == _resumo(estado["s1"]), "o anterior não foi guardado")
    estado["s1"] = b


def c3_artista() -> None:
    c, a = _com_entrada_direta(_login_artista, "art1", "i3")
    linha = _linha("i3")
    _garante(linha.talent_id == estado["art1"] and linha.user_id is None, "dono errado (artista)")
    b = _segredo()
    c2, r = _entrar(a, b)
    _garante(r.status_code == 200, f"entrar (artista) → {r.status_code}")
    _garante(r.get_json().get("lado") == "portal", "lado do artista errado")
    me = c2.get("/api/portal/auth/me")
    _garante(
        me.status_code == 200 and me.get_json()["id"] == estado["art1"], "perfil do Portal errado"
    )
    estado["s3"] = b


def c4_recusas_iguais() -> None:
    c_errado, r_errado = _entrar(_segredo())
    _recusada(r_errado, "segredo errado")

    _, vencido = _com_entrada_direta(_login_equipe, "eq2", "i4a")
    _escreve(
        "UPDATE app_aparelhos SET ultimo_uso_em = now() - interval '91 days' WHERE id = :i",
        i=_linha("i4a").id,
    )
    _, r_vencido = _entrar(vencido)
    _recusada(r_vencido, "segredo vencido")

    _, cancelado = _com_entrada_direta(_login_equipe, "eq2", "i4b")
    _escreve(
        "UPDATE app_aparelhos SET revogado_em = now(), revogado_motivo = 'saiu' WHERE id = :i",
        i=_linha("i4b").id,
    )
    _, r_cancelado = _entrar(cancelado)
    _recusada(r_cancelado, "segredo cancelado")

    _garante(
        r_errado.get_data() == r_vencido.get_data() == r_cancelado.get_data(),
        "as três recusas não respondem igual",
    )
    _garante(c_errado.get("/api/auth/me").status_code == 401, "a recusa abriu sessão")
    _garante(_linha("i4a").segredo_hash == _resumo(vencido), "o segredo vencido girou")


def c5_lados_nao_se_misturam() -> None:
    novo = _segredo()
    c, r = _entrar(estado["s3"], novo)
    _garante(r.status_code == 200, f"entrar (artista) → {r.status_code}")
    estado["s3"] = novo
    _garante(c.get("/api/auth/me").status_code == 401, "segredo de artista abriu sessão de equipe")
    _garante(c.get("/api/portal/auth/me").status_code == 200, "o artista ficou sem sessão")

    novo = _segredo()
    c, r = _entrar(estado["s1"], novo)
    _garante(r.status_code == 200, f"entrar (equipe) → {r.status_code}")
    estado["s1"] = novo
    _garante(
        c.get("/api/portal/auth/me").status_code == 401, "segredo de equipe abriu sessão de artista"
    )


def c6_sair_deste_celular() -> None:
    c, s6 = _com_entrada_direta(_login_equipe, "eq1", "i6")
    r = c.post("/api/app/sair", json={})
    _garante(r.status_code == 204, f"sair → {r.status_code}")
    linha = _linha("i6")
    _garante(linha.revogado_em is not None and linha.revogado_motivo == "saiu", "sair não revogou")
    _garante(c.get("/api/auth/me").status_code == 401, "sair não encerrou a sessão")
    _, r = _entrar(s6)
    _recusada(r, "segredo do celular que saiu")

    novo = _segredo()
    _, r = _entrar(estado["s1"], novo)
    _garante(r.status_code == 200, "o outro celular da mesma pessoa parou de entrar")
    estado["s1"] = novo


def c7_senha_desativacao_bloqueio() -> None:
    sa, _ = _login_equipe("sa")

    # (a) Superadmin redefine a senha: todos os aparelhos da pessoa saem.
    c_eq1, _ = _login_equipe("eq1", "i7a")
    r = sa.post(
        f"/api/admin/users/{estado['eq1']}/reset-password", json={"temp_password": SENHA_NOVA}
    )
    _garante(r.status_code == 200, f"reset-password → {r.status_code}")
    ativos = _no_banco(
        "SELECT count(*) FROM app_aparelhos WHERE user_id = :u AND revogado_em IS NULL",
        u=estado["eq1"],
    )[0][0]
    _garante(ativos == 0, f"senha redefinida deixou {ativos} aparelho(s) ativo(s)")
    _garante(_linha("i1").revogado_motivo == "senha", "motivo da revogação errado")
    _, r = _entrar(estado["s1"])
    _recusada(r, "segredo depois da senha redefinida")
    _garante(c_eq1.get("/api/auth/me").status_code == 401, "a sessão do celular sobreviveu")

    # (b) Usuário desativado pela tela de Usuários: revoga. Desativado por outro caminho: recusa.
    c_eq3, s_eq3 = _com_entrada_direta(_login_equipe, "eq3", "i7b")
    r = sa.patch(
        f"/api/admin/users/{estado['eq3']}",
        json={
            "name": f"{PREFIX}eq3",
            "email": _email("eq3"),
            "is_active": False,
            "receives_commission": False,
            "role_ids": [],
        },
    )
    _garante(r.status_code == 200, f"desativar → {r.status_code}")
    _garante(_linha("i7b").revogado_motivo == "desativado", "desativar não revogou o aparelho")
    _, r = _entrar(s_eq3)
    _recusada(r, "segredo de usuário desativado")

    c_eq4, s_eq4 = _com_entrada_direta(_login_equipe, "eq4", "i7c")
    _escreve("UPDATE users SET is_active = false WHERE id = :u", u=estado["eq4"])
    _garante(c_eq4.get("/api/auth/me").status_code == 401, "usuário inativo seguiu logado")
    _, r = _entrar(s_eq4)
    _recusada(r, "segredo de usuário inativo")
    _escreve("UPDATE users SET is_active = true WHERE id = :u", u=estado["eq4"])

    # (c) Artista bloqueado: a sessão cai, o segredo não entra e a senha não entra.
    c_art2, s_art2 = _com_entrada_direta(_login_artista, "art2", "i7d")
    _garante(c_art2.get("/api/portal/auth/me").status_code == 200, "artista sem sessão")
    _escreve("UPDATE talents SET acesso_bloqueado_em = now() WHERE id = :t", t=estado["art2"])
    _garante(
        c_art2.get("/api/portal/auth/me").status_code == 401, "artista bloqueado seguiu logado"
    )
    _garante(
        c_art2.get("/portal/photo/talents/nada.jpg").status_code == 403,
        "a foto do Portal abriu para artista bloqueado",
    )
    _, r = _entrar(s_art2)
    _recusada(r, "segredo de artista bloqueado")
    r = app.test_client().post(
        "/api/portal/auth/login", json={"login": _email("art2"), "password": SENHA}
    )
    _garante(r.status_code == 401, f"artista bloqueado entrou com a senha ({r.status_code})")

    # (d) O artista troca a própria senha: pede a atual; fica o celular em uso, saem os outros.
    c_a, s_a = _com_entrada_direta(_login_artista, "art1", "i7e")
    _, s_b = _com_entrada_direta(_login_artista, "art1", "i7f")
    troca = {"new_password": SENHA_NOVA, "confirm_password": SENHA_NOVA}
    r = c_a.post("/api/portal/auth/change-password", json=troca)
    _garante(r.status_code == 400, f"trocou a senha sem a atual ({r.status_code})")
    _garante(
        "senha_atual" in ((r.get_json() or {}).get("error") or {}).get("fields", {}),
        "o erro não apontou o campo da senha atual",
    )
    r = c_a.post("/api/portal/auth/change-password", json={**troca, "senha_atual": "errada"})
    _garante(r.status_code == 400, f"trocou a senha com a atual errada ({r.status_code})")
    r = c_a.post("/api/portal/auth/change-password", json={**troca, "senha_atual": SENHA})
    _garante(r.status_code == 200, f"troca de senha → {r.status_code}")
    _garante(c_a.get("/api/portal/auth/me").status_code == 200, "o celular em uso perdeu a sessão")
    _garante(_linha("i7e").revogado_em is None, "o celular em uso foi revogado")
    _garante(_linha("i7f").revogado_motivo == "senha", "o outro celular não foi revogado")
    _garante(_linha("i3").revogado_motivo == "senha", "o celular mais antigo não foi revogado")
    _, r = _entrar(s_b)
    _recusada(r, "segredo do outro celular depois da troca de senha")
    s_a2 = _segredo()
    _, r = _entrar(s_a, s_a2)
    _garante(r.status_code == 200, "o segredo do celular em uso parou de entrar")

    # (e) Senha redefinida pelo link do e-mail: saem todos, inclusive o celular em uso.
    token = f"{PREFIX}token"
    _escreve(
        "UPDATE talents SET password_reset_token = :k, "
        "password_reset_expires = (now() at time zone 'utc') + interval '30 minutes' WHERE id = :t",
        k=token,
        t=estado["art1"],
    )
    r = app.test_client().post(
        "/api/portal/auth/reset-password",
        json={"token": token, "new_password": SENHA, "confirm_password": SENHA},
    )
    _garante(r.status_code == 200, f"redefinir pelo link → {r.status_code}")
    _garante(_linha("i7e").revogado_motivo == "senha", "o link de senha não revogou o celular")
    _garante(c_a.get("/api/portal/auth/me").status_code == 401, "a sessão sobreviveu ao link")
    _, r = _entrar(s_a2)
    _recusada(r, "segredo depois da senha redefinida pelo link")


def c8_limite_de_tentativas() -> None:
    limiter.enabled = True
    try:
        c = app.test_client()
        codigos = []
        for _ in range(70):
            r = c.post("/api/app/entrar", json={"segredo": _segredo(), "novo": _segredo()})
            codigos.append(r.status_code)
            if r.status_code == 429:
                break
        _garante(429 in codigos, f"70 tentativas erradas e nenhum 429 ({set(codigos)})")
        _garante(codigos.count(401) >= 50, "o limite travou cedo demais para uma rede de evento")
    finally:
        limiter.enabled = False
        limiter.reset()


def c22_sem_sessao() -> None:
    c = app.test_client()
    antes = _no_banco("SELECT count(*) FROM app_aparelhos WHERE revogado_em IS NOT NULL")[0][0]
    r = _ligar(c, _segredo())
    _garante(r.status_code == 401, f"ligar sem sessão → {r.status_code}")
    r = c.delete("/api/app/aparelhos/atual/entrada-direta")
    _garante(r.status_code == 401, f"desligar sem sessão → {r.status_code}")
    r = c.get("/api/app/aparelhos/atual")
    _garante(r.status_code == 401, f"consultar sem sessão → {r.status_code}")
    r = c.post("/api/app/sair", json={})
    _garante(r.status_code == 204, f"sair sem sessão → {r.status_code}")
    depois = _no_banco("SELECT count(*) FROM app_aparelhos WHERE revogado_em IS NOT NULL")[0][0]
    _garante(antes == depois, "sair sem sessão revogou alguma coisa")

    # Sessão que não é do app (login de navegador) não liga a entrada direta.
    nav, _ = _login_equipe("eq2")
    r = _ligar(nav, _segredo())
    _garante(r.status_code == 409, f"ligar em sessão de navegador → {r.status_code}")
    situacao = nav.get("/api/app/aparelhos/atual").get_json()
    _garante(situacao.get("registrado") is False, "sessão de navegador apareceu como registrada")


def c23_sessao_presa() -> None:
    c, _ = _login_equipe("eq2", "i23a")
    antigo = _cookie(c)
    _garante(c.get("/api/auth/me").status_code == 200, "login com aparelho sem sessão")
    arquivo = f"/uploads/{PREFIX}nada.png"
    _garante(
        _so_com_cookie(antigo, arquivo).status_code in (403, 404),
        "com sessão, o arquivo que não existe deveria responder 403 ou 404",
    )
    _garante(c.post("/api/app/sair", json={}).status_code == 204, "sair falhou")
    _garante(
        _so_com_cookie(antigo, "/api/auth/me").status_code == 401,
        "o cookie de antes do sair ainda entra",
    )
    _garante(
        _so_com_cookie(antigo, arquivo).status_code in (302, 401),
        "o cookie de antes do sair ainda abre /uploads",
    )

    c2, _ = _login_equipe("eq2", "i23b")
    _garante(c2.get("/api/auth/me").status_code == 200, "segundo login sem sessão")
    _escreve(
        "UPDATE app_aparelhos SET revogado_em = now(), revogado_motivo = 'senha' WHERE id = :i",
        i=_linha("i23b").id,
    )
    _garante(c2.get("/api/auth/me").status_code == 401, "aparelho cancelado seguiu logado")
    _garante(c2.get("/api/auth/me").status_code == 401, "a sessão voltou na segunda requisição")


def c24_troca_repetida() -> None:
    _, a = _com_entrada_direta(_login_equipe, "eq2", "i24")
    b = _segredo()
    c1, r1 = _entrar(a, b)
    _garante(r1.status_code == 200, f"primeira troca → {r1.status_code}")
    c2, r2 = _entrar(a, b)
    _garante(r2.status_code == 200, f"a mesma troca repetida → {r2.status_code}")
    linha = _linha("i24")
    _garante(linha.segredo_hash == _resumo(b), "a repetição girou o segredo de novo")
    _garante(linha.segredo_anterior_hash == _resumo(a), "a repetição perdeu o anterior")
    _garante(linha.revogado_em is None, "a repetição revogou o aparelho")
    _garante(c2.get("/api/auth/me").status_code == 200, "a repetição não abriu sessão")
    estado["c24"] = (c1, a, b)


def c25_copia() -> None:
    c1, a, b = estado["c24"]
    _, r = _entrar(a, _segredo())
    _recusada(r, "segredo já trocado com outro próximo")
    linha = _linha("i24")
    _garante(linha.revogado_motivo == "reuso", f"motivo: {linha.revogado_motivo!r}")
    _, r = _entrar(b)
    _recusada(r, "segredo vigente depois da cópia")
    _garante(c1.get("/api/auth/me").status_code == 401, "a sessão do aparelho copiado sobreviveu")


def c26_ligar_pede_senha_recente() -> None:
    _, a = _com_entrada_direta(_login_equipe, "eq2", "i26a")
    b = _segredo()
    c, r = _entrar(a, b)
    _garante(r.status_code == 200, f"entrar → {r.status_code}")
    r = _ligar(c, _segredo())
    _garante(r.status_code == 403, f"sessão aberta pelo segredo ligou de novo ({r.status_code})")
    _garante(_linha("i26a").segredo_hash == _resumo(b), "o segredo foi trocado sem a senha")
    situacao = c.get("/api/app/aparelhos/atual").get_json()
    _garante(situacao.get("pode_ligar") is False, "pode_ligar verdadeiro sem senha recente")

    c2, _ = _login_equipe("eq2", "i26b")
    with _Relogio(11 * 60):
        r = _ligar(c2, _segredo())
    _garante(r.status_code == 403, f"ligou 11 minutos depois da senha ({r.status_code})")
    _garante(_linha("i26b").segredo_hash is None, "gravou segredo sem senha recente")


def c27_doze_horas() -> None:
    c, a = _com_entrada_direta(_login_equipe, "eq2", "i27a")
    c_sem, _ = _login_equipe("eq2", "i27b")
    with _Relogio(13 * 3600):
        _garante(
            c_sem.get("/api/auth/me").status_code == 200,
            "sem entrada direta, a sessão não deveria vencer em 12 horas",
        )
        _garante(
            c.get("/api/auth/me").status_code == 401,
            "com a entrada direta ligada, o cookie de 13 horas ainda entrou",
        )
    _garante(_linha("i27a").revogado_em is None, "vencer as 12 horas revogou o aparelho")
    c2, r = _entrar(a)
    _garante(r.status_code == 200, "o segredo não reabriu depois das 12 horas")
    _garante(c2.get("/api/auth/me").status_code == 200, "reabriu sem sessão")


def c28_novo_login_na_instalacao() -> None:
    c1, _ = _login_equipe("eq2", "i28")
    primeira = _linha("i28").id
    c2, _ = _login_equipe("eq4", "i28")
    antiga = _no_banco(
        "SELECT revogado_em, revogado_motivo FROM app_aparelhos WHERE id = :i", i=primeira
    )[0]
    _garante(
        antiga.revogado_em is not None and antiga.revogado_motivo == "novo_login",
        "o novo login não cancelou a linha antiga da instalação",
    )
    nova = _linha("i28")
    _garante(nova.id != primeira and nova.user_id == estado["eq4"], "a linha nova está errada")
    _garante(c1.get("/api/auth/me").status_code == 401, "a sessão antiga da instalação sobreviveu")
    _garante(c2.get("/api/auth/me").status_code == 200, "o novo login ficou sem sessão")
    ativas = _no_banco(
        "SELECT count(*) FROM app_aparelhos WHERE instalacao_id = :i AND revogado_em IS NULL",
        i=f"{PREFIX}i28",
    )[0][0]
    _garante(ativas == 1, f"{ativas} linhas ativas na mesma instalação")


# ── preparação e limpeza ─────────────────────────────────────────────────────


def limpar() -> None:
    db.session.rollback()
    db.session.execute(
        text("DELETE FROM app_aparelhos WHERE instalacao_id LIKE :p"), {"p": f"{PREFIX}%"}
    )
    db.session.execute(
        text("DELETE FROM pedidos_de_exclusao WHERE nome LIKE :p OR identificacao LIKE :p"),
        {"p": f"{PREFIX}%"},
    )
    db.session.execute(
        text("DELETE FROM audit_logs WHERE actor_name LIKE :p OR entity_name LIKE :p"),
        {"p": f"{PREFIX}%"},
    )
    db.session.execute(text("DELETE FROM talents WHERE full_name LIKE :p"), {"p": f"{PREFIX}%"})
    db.session.commit()
    for u in User.query.filter(User.email.like(f"{PREFIX}%")).all():
        db.session.execute(text("DELETE FROM notifications WHERE user_id = :u"), {"u": u.id})
        u.roles.clear()
        db.session.delete(u)
    db.session.commit()


def preparar() -> None:
    with app.app_context():
        _garante(
            app.config.get("MAIL_SUPPRESS_SEND") is True,
            "MAIL_SUPPRESS_SEND desligado — o verify poderia mandar e-mail de verdade",
        )
        limpar()
        estado["sa"] = _usuario("sa", RoleName.SUPERADMIN)
        for chave in ("eq1", "eq2", "eq3", "eq4"):
            estado[chave] = _usuario(chave, RoleName.COMERCIAL)
        for chave in ("art1", "art2"):
            estado[chave] = _artista(chave)


def main() -> int:
    print("verify_386 — aplicativo de celular (Entrega 1)")
    try:
        preparar()
        cenario("1  login com aparelho e liga a entrada direta", c1_login_e_liga)
        cenario("2  entra pelo segredo (equipe)", c2_entra_pelo_segredo)
        cenario("3  liga e entra como artista", c3_artista)
        cenario("4  segredo errado, vencido ou cancelado (401 igual)", c4_recusas_iguais)
        cenario("5  os lados não se misturam", c5_lados_nao_se_misturam)
        cenario("6  sair deste celular", c6_sair_deste_celular)
        cenario("7  senha, desativação e bloqueio", c7_senha_desativacao_bloqueio)
        cenario("8  limite de tentativas (429)", c8_limite_de_tentativas)
        cenario("22 sem sessão (401) e sair (204)", c22_sem_sessao)
        cenario("23 sessão presa ao aparelho", c23_sessao_presa)
        cenario("24 troca repetida", c24_troca_repetida)
        cenario("25 cópia cancela o aparelho", c25_copia)
        cenario("26 ligar pede senha recente (403)", c26_ligar_pede_senha_recente)
        cenario("27 doze horas sem conferir", c27_doze_horas)
        cenario("28 novo login na mesma instalação", c28_novo_login_na_instalacao)
    finally:
        with app.app_context():
            limpar()
        resto = (
            _no_banco("SELECT count(*) FROM users WHERE email LIKE :p", p=f"{PREFIX}%")[0][0]
            + _no_banco("SELECT count(*) FROM talents WHERE full_name LIKE :p", p=f"{PREFIX}%")[0][
                0
            ]
            + _no_banco(
                "SELECT count(*) FROM app_aparelhos WHERE instalacao_id LIKE :p", p=f"{PREFIX}%"
            )[0][0]
        )
        resultados.append(("29 limpeza", resto == 0, f"{resto} restos"))
        print(f"  {'OK   ' if resto == 0 else 'FALHA'}  29 limpeza")
    falhas = [r for r in resultados if not r[1]]
    print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} cenários OK")
    for nome, _, msg in falhas:
        print(f"  ✗ {nome}: {msg}")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
