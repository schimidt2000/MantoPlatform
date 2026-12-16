"""Verificação da feature 386 — aplicativo de celular (Entregas 1 e 2: aparelho, sessão, entrada direta
e avisos).

Cenários (spec §Verificação; os de exclusão entram com a Entrega 3):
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
 9. Registrar o identificador de aviso (equipe e artista): uma linha por celular; o mesmo
    identificador com outra conta troca de dono; identificador inválido é recusado.
10. Aviso de conversa e de ponto com aparelhos do app: cada aviso só ao público dele; quem tem o app
    não recebe em dobro pelo navegador de celular do mesmo sistema; o computador continua.
11. Remetente de mentira: texto e destino chegam; "aparelho não existe mais" apaga o identificador;
    a mensagem montada segue o contrato.
12. Trava fora da produção: com o banco local, nenhum remetente é chamado.
13. Avisos do artista: convite, lembrete, evento alterado e remoção chegam ao app do artista pelas
    funções de e-mail, mesmo sem e-mail de contato; texto neutro, sem número no ícone, nada ao
    navegador nem à equipe; artista bloqueado não recebe.                          (DEVE recusar)
14. Aviso do artista não atrapalha o e-mail: com a trava, nada sai; com o aviso quebrado, a função
    de e-mail segue; artista sem app não gera envio.
15. Para que servem os avisos: a situação do aparelho diz o que a pessoa recebe (Conversas, ponto
    pela jornada vigente, Portal); quem não recebe nada ganha lista vazia e não vê a oferta.
22. Sem sessão: ligar, desligar, consultar e ligar avisos respondem 401; sair responde 204.
                                                                                     (DEVE recusar)
23. Sessão presa ao aparelho: depois de sair ou de o aparelho ser cancelado, o cookie antigo responde
    401 em `/api/auth/me` e não abre `/uploads`.                                      (DEVE recusar)
24. Repetir a mesma troca (resposta perdida): entra de novo, sem girar outra vez.
25. Segredo já trocado com outro próximo (cópia): cancela o aparelho e a sessão.     (DEVE recusar)
26. Ligar a entrada direta em sessão aberta pelo segredo, ou 10 min depois da senha: 403.  (DEVE recusar)
27. Entrada direta ligada e 12 h sem conferir: o cookie sozinho responde 401; o segredo reabre.
28. Novo login com senha na mesma instalação: a linha antiga é cancelada e a sessão dela cai.
29. Limpeza.

Nada aqui fala com Google, e-mail ou serviço de avisos: e-mail suprimido (conferido no início), e nos
cenários 9 a 12 os dois remetentes de aviso (`fcm.enviar` e `webpush.enviar`) são trocados por
gravadores; o par VAPID e a credencial do FCM são de mentira. Usuários e artistas descartáveis com o prefixo `__v386_`. Requisições FORA do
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
        == {
            "registrado": True,
            "entrada_direta": True,
            "avisos": False,
            "pode_ligar": True,
            # O espelho local não tem a credencial do Firebase: o canal do app aparece desligado.
            "avisos_configurados": False,
            # COMERCIAL atende as Conversas; o usuário de teste não tem jornada.
            "avisos_para": ["conversas"],
        },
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


def c15_para_que_servem_os_avisos() -> None:
    """A oferta dos avisos depois do login (FR-027) só aparece a quem recebe algum, e o texto diz o
    quê: a situação do aparelho traz ``avisos_para``."""

    def para(c) -> list:
        situacao = c.get("/api/app/aparelhos/atual").get_json()
        _garante("avisos_para" in situacao, f"a situação não traz avisos_para: {situacao}")
        return situacao["avisos_para"]

    c, _ = _login_equipe("av1", "i15a")
    _garante(para(c) == ["conversas"], f"atendente → {para(c)}")
    c, _ = _login_artista("artav", "i15b")
    _garante(para(c) == ["portal"], f"artista → {para(c)}")
    c, _ = _login_equipe("fig", "i15c")
    _garante(para(c) == [], f"figurino sem jornada → {para(c)}")
    # Com jornada vigente hoje, o figurino recebe os lembretes do ponto.
    _escreve(
        "INSERT INTO rh_jornadas (user_id, inicio_em, dias_json, created_at) "
        "VALUES (:u, current_date - 1, '[]', now())",
        u=estado["fig"],
    )
    _garante(para(c) == ["ponto"], f"figurino com jornada → {para(c)}")
    # Jornada encerrada ontem não conta.
    _escreve("UPDATE rh_jornadas SET fim_em = current_date - 1 WHERE user_id = :u", u=estado["fig"])
    _garante(para(c) == [], f"figurino com jornada encerrada → {para(c)}")


def c22_sem_sessao() -> None:
    c = app.test_client()
    antes = _no_banco("SELECT count(*) FROM app_aparelhos WHERE revogado_em IS NOT NULL")[0][0]
    r = _ligar(c, _segredo())
    _garante(r.status_code == 401, f"ligar sem sessão → {r.status_code}")
    r = c.delete("/api/app/aparelhos/atual/entrada-direta")
    _garante(r.status_code == 401, f"desligar sem sessão → {r.status_code}")
    r = c.get("/api/app/aparelhos/atual")
    _garante(r.status_code == 401, f"consultar sem sessão → {r.status_code}")
    r = c.put("/api/app/aparelhos/atual/avisos", json={"token": "x" * 40, "tipo": "fcm"})
    _garante(r.status_code == 401, f"ligar avisos sem sessão → {r.status_code}")
    r = c.post("/api/app/sair", json={})
    _garante(r.status_code == 204, f"sair sem sessão → {r.status_code}")
    depois = _no_banco("SELECT count(*) FROM app_aparelhos WHERE revogado_em IS NOT NULL")[0][0]
    _garante(antes == depois, "sair sem sessão revogou alguma coisa")

    # Sessão que não é do app (login de navegador) não liga a entrada direta.
    nav, _ = _login_equipe("eq2")
    r = _ligar(nav, _segredo())
    _garante(r.status_code == 409, f"ligar em sessão de navegador → {r.status_code}")
    r = nav.put("/api/app/aparelhos/atual/avisos", json={"token": "x" * 40, "tipo": "fcm"})
    _garante(r.status_code == 409, f"ligar avisos em sessão de navegador → {r.status_code}")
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


# ── avisos (Entrega 2) ───────────────────────────────────────────────────────

_UA_ANDROID = "Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 Chrome/131.0 Mobile Safari/537.36"
_UA_WINDOWS = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36"


def _token_de_aviso(chave: str) -> str:
    return f"{PREFIX}tok_{chave}_" + "a" * 40


def _ligar_avisos(c, token: str | None, tipo: str = "fcm"):
    corpo = {"token": token} if token is None else {"token": token, "tipo": tipo}
    return c.put("/api/app/aparelhos/atual/avisos", json=corpo)


def _aviso_da_linha(inst: str):
    return _no_banco(
        "SELECT id, aviso_token, aviso_tipo, aviso_token_em, ultimo_aviso_em FROM app_aparelhos "
        "WHERE instalacao_id = :i AND revogado_em IS NULL",
        i=f"{PREFIX}{inst}",
    )[0]


def _assinatura_do_navegador(user_id: int, chave: str, ua: str) -> str:
    """Assinatura de Web Push de mentira (o envio é trocado por um gravador)."""
    endpoint = f"https://fcm.googleapis.com/fcm/send/{PREFIX}{chave}"
    _escreve(
        "INSERT INTO push_assinaturas (user_id, endpoint, p256dh, auth, navegador, created_at) "
        "VALUES (:u, :e, 'p', 'a', :n, now())",
        u=user_id,
        e=endpoint,
        n=ua,
    )
    return endpoint


class _Remetentes:
    """Troca os dois remetentes de aviso por gravadores e liga os dois canais com chaves de mentira.

    ``travado`` decide a trava do banco local: o padrão do verify é destravar (só os gravadores
    existem); o cenário 12 deixa travado e confere que ninguém foi chamado.
    """

    def __init__(self, travado: bool = False, sumidos: tuple[str, ...] = (), falhas: tuple[str, ...] = ()):
        self.travado = travado
        self.sumidos = set(sumidos)
        self.falhas = set(falhas)
        self.app_chamadas: list[dict] = []
        self.web_chamadas: list[dict] = []

    def __enter__(self) -> _Remetentes:
        import tempfile

        from app.push import fcm, webpush

        self._fcm, self._webpush = fcm, webpush
        self._originais = (fcm.enviar, webpush.enviar)
        self._config = {
            k: app.config.get(k)
            for k in (
                "WEB_PUSH_SUPPRESS",
                "WEB_PUSH_SINCRONO",
                "WEB_PUSH_VAPID_PUBLICA",
                "WEB_PUSH_VAPID_PRIVADA",
                "FCM_CREDENCIAIS_ARQUIVO",
            )
        }
        publica, privada = webpush.gerar_chaves()
        self._arquivo = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False)
        self._arquivo.write("{}")
        self._arquivo.close()
        app.config.update(
            WEB_PUSH_SUPPRESS=self.travado,
            WEB_PUSH_SINCRONO=True,
            WEB_PUSH_VAPID_PUBLICA=publica,
            WEB_PUSH_VAPID_PRIVADA=privada,
            FCM_CREDENCIAIS_ARQUIVO=self._arquivo.name,
        )

        def enviar_app(token, tipo, plataforma, aviso, sem_ler=None, ttl_s=None):
            self.app_chamadas.append(
                {"token": token, "tipo": tipo, "plataforma": plataforma, "aviso": aviso, "sem_ler": sem_ler}
            )
            if token in self.sumidos:
                raise fcm.AparelhoSumiu("UNREGISTERED")
            if token in self.falhas:
                raise fcm.NaoEntregue("UNAVAILABLE")

        def enviar_web(aparelho, dados, par, ttl, urgencia):
            self.web_chamadas.append({"endpoint": aparelho["endpoint"], "user_id": aparelho["user_id"], "dados": dados})

        fcm.enviar = enviar_app
        webpush.enviar = enviar_web
        return self

    def __exit__(self, *_exc) -> None:
        self._fcm.enviar, self._webpush.enviar = self._originais
        app.config.update(self._config)
        os.unlink(self._arquivo.name)

    def tokens(self) -> set[str]:
        return {c["token"] for c in self.app_chamadas}

    def endpoints(self) -> set[str]:
        return {c["endpoint"] for c in self.web_chamadas}


def _despachar(ids: list[int], publico: str, tag: str):
    from app.push import push_ops

    aviso = push_ops.Aviso(
        titulo=f"{PREFIX}título", corpo=f"{PREFIX}corpo", link="/conversas/1", tag=tag, publico=publico
    )
    with app.app_context():
        push_ops.despachar(ids, aviso)
    return aviso


def c9_registrar_aviso() -> None:
    with _Remetentes():
        c1, _ = _login_equipe("av1", "i9a")
        t1 = _token_de_aviso("9a")
        r = _ligar_avisos(c1, t1)
        _garante(r.status_code == 200, f"ligar avisos (equipe) → {r.status_code}")
        _garante(r.get_json() == {"avisos": True, "configurado": True}, f"resposta {r.get_json()}")
        linha = _aviso_da_linha("i9a")
        _garante(linha.aviso_token == t1 and linha.aviso_tipo == "fcm", "o identificador não foi gravado")
        _garante(linha.aviso_token_em is not None, "o carimbo do identificador não foi gravado")
        situacao = c1.get("/api/app/aparelhos/atual").get_json()
        _garante(situacao.get("avisos") is True, f"a situação não mostra os avisos ligados: {situacao}")
        _garante(situacao.get("avisos_configurados") is True, "a situação não diz que os avisos existem")

        ca, _ = _login_artista("artav", "i9b")
        r = _ligar_avisos(ca, _token_de_aviso("9b"))
        _garante(r.status_code == 200, f"ligar avisos (artista) → {r.status_code}")
        _garante(_aviso_da_linha("i9b").aviso_token == _token_de_aviso("9b"), "artista sem identificador")

        # O mesmo identificador com outra conta (outra instalação): troca de dono, não duplica.
        c2, _ = _login_equipe("av2", "i9c")
        r = _ligar_avisos(c2, t1)
        _garante(r.status_code == 200, f"ligar avisos com identificador repetido → {r.status_code}")
        com_t1 = _no_banco("SELECT instalacao_id FROM app_aparelhos WHERE aviso_token = :t", t=t1)
        _garante(
            [x.instalacao_id for x in com_t1] == [f"{PREFIX}i9c"],
            f"o identificador ficou em {[x.instalacao_id for x in com_t1]}",
        )
        # Renovar com o mesmo identificador não duplica nem falha.
        r = _ligar_avisos(c2, t1)
        _garante(r.status_code == 200, f"renovar o identificador → {r.status_code}")

        # Recusas: vazio, grande demais, tipo fora da lista. Nada muda.
        for corpo, onde in (
            ({"token": "", "tipo": "fcm"}, "vazio"),
            ({"token": "x" * 4097, "tipo": "fcm"}, "grande demais"),
            ({"token": "x" * 40, "tipo": "apns"}, "tipo fora da lista"),
        ):
            r = c2.put("/api/app/aparelhos/atual/avisos", json=corpo)
            _garante(r.status_code == 400, f"identificador {onde} → {r.status_code}")
        _garante(_aviso_da_linha("i9c").aviso_token == t1, "uma recusa mudou o identificador")

        # Desligar.
        r = _ligar_avisos(c2, None)
        _garante(r.status_code == 200 and r.get_json().get("avisos") is False, f"desligar → {r.status_code}")
        _garante(_aviso_da_linha("i9c").aviso_token is None, "desligar não apagou o identificador")

        # Sair apaga o identificador do aparelho (FR-004 e FR-033).
        _garante(_ligar_avisos(ca, _token_de_aviso("9b")).status_code == 200, "religar o artista")
        ca.post("/api/app/sair", json={})
        restos = _no_banco(
            "SELECT count(*) FROM app_aparelhos WHERE aviso_token = :t", t=_token_de_aviso("9b")
        )[0][0]
        _garante(restos == 0, "sair deixou o identificador de aviso gravado")


def c10_publico_e_aviso_em_dobro() -> None:
    from app.push import constantes as PK

    with _Remetentes() as rem:
        cc, _ = _login_equipe("conv", "i10c")
        cf, _ = _login_equipe("fig", "i10f")
        tc, tf = _token_de_aviso("10c"), _token_de_aviso("10f")
        _garante(_ligar_avisos(cc, tc).status_code == 200, "ligar avisos (comercial)")
        _garante(_ligar_avisos(cf, tf).status_code == 200, "ligar avisos (figurino)")
        web_android = _assinatura_do_navegador(estado["conv"], "w10a", _UA_ANDROID)
        web_pc = _assinatura_do_navegador(estado["conv"], "w10p", _UA_WINDOWS)
        web_fig = _assinatura_do_navegador(estado["fig"], "w10f", _UA_WINDOWS)
        _escreve(
            "INSERT INTO notifications (user_id, kind, severity, title, dedupe_key, created_at) "
            "VALUES (:u, 'verify', 'info', :t, :d1, now()), (:u, 'verify', 'info', :t, :d2, now())",
            u=estado["conv"],
            t=f"{PREFIX}sino",
            d1=f"{PREFIX}sino1",
            d2=f"{PREFIX}sino2",
        )

        _despachar([estado["conv"], estado["fig"]], PK.PUBLICO_CONVERSAS, "conversa-v386")
        _garante(rem.tokens() == {tc}, f"aviso de conversa no app foi para {rem.tokens()}")
        _garante(
            rem.endpoints() == {web_pc},
            "aviso de conversa no navegador: esperava só o computador de quem atende, "
            f"veio {sorted(rem.endpoints())}",
        )
        chamada = rem.app_chamadas[0]
        _garante(chamada["sem_ler"] == 2, f"o número do ícone devia ser 2, veio {chamada['sem_ler']}")
        _garante(chamada["plataforma"] == "android" and chamada["tipo"] == "fcm", "plataforma ou tipo errado")

        rem.app_chamadas.clear()
        rem.web_chamadas.clear()
        _despachar([estado["conv"], estado["fig"]], PK.PUBLICO_PONTO, "ponto-v386")
        _garante(rem.tokens() == {tc, tf}, f"lembrete do ponto no app foi para {rem.tokens()}")
        _garante(
            rem.endpoints() == {web_pc, web_fig},
            f"lembrete do ponto no navegador foi para {sorted(rem.endpoints())}",
        )
        _garante(web_android not in rem.endpoints(), "o navegador do celular Android recebeu em dobro")

        # Sem aparelho do app com avisos, o navegador do celular volta a receber.
        _garante(_ligar_avisos(cc, None).status_code == 200, "desligar avisos do app")
        rem.web_chamadas.clear()
        _despachar([estado["conv"]], PK.PUBLICO_CONVERSAS, "conversa-v386b")
        _garante(web_android in rem.endpoints(), "sem o app, o navegador do celular deixou de receber")

        entregue = _aviso_da_linha("i10f").ultimo_aviso_em
        _garante(entregue is not None, "a entrega no app não gravou o último aviso")


def c11_remetente_de_mentira() -> None:
    from app.push import constantes as PK
    from app.push import fcm

    ts, tn, tok = _token_de_aviso("11s"), _token_de_aviso("11n"), _token_de_aviso("11k")
    with _Remetentes(sumidos=(ts,), falhas=(tn,)) as rem:
        for chave, inst, tok_ in (("av1", "i11s", ts), ("av2", "i11n", tn), ("av3", "i11k", tok)):
            c, _ = _login_equipe(chave, inst)
            _garante(_ligar_avisos(c, tok_).status_code == 200, f"ligar avisos ({chave})")
        aviso = _despachar([estado["av1"], estado["av2"], estado["av3"]], PK.PUBLICO_PONTO, "ponto-v386c")
        _garante(rem.tokens() == {ts, tn, tok}, f"o remetente recebeu {rem.tokens()}")
        dados = next(c["aviso"] for c in rem.app_chamadas if c["token"] == tok)
        _garante(
            dados == {"titulo": aviso.titulo, "corpo": aviso.corpo, "link": aviso.link, "tag": aviso.tag},
            f"o aviso chegou diferente: {dados}",
        )
        _garante(_aviso_da_linha("i11s").aviso_token is None, "aparelho que sumiu manteve o identificador")
        _garante(_aviso_da_linha("i11n").aviso_token == tn, "falha passageira apagou o identificador")
        _garante(_aviso_da_linha("i11k").ultimo_aviso_em is not None, "entrega sem o carimbo")

    # A mensagem segue o contrato (contracts/api.md §2), sem rede.
    msg = fcm.montar_mensagem(
        "tok", {"titulo": "T", "corpo": "C", "link": "/x", "tag": "g"}, sem_ler=3, ttl_s=60
    )["message"]
    _garante(msg["token"] == "tok" and msg["notification"] == {"title": "T", "body": "C"}, "notification")
    _garante(msg["data"] == {"link": "/x", "tag": "g"}, f"data {msg['data']}")
    _garante(msg["android"]["notification"]["channel_id"] == "avisos", "canal do Android")
    _garante(msg["android"]["notification"]["tag"] == "g" and msg["android"]["ttl"] == "60s", "android")
    _garante(msg["apns"]["headers"]["apns-collapse-id"] == "g", "apns-collapse-id")
    _garante(msg["apns"]["payload"]["aps"]["badge"] == 3, "badge da equipe")
    sem_badge = fcm.montar_mensagem("tok", {"titulo": "T", "corpo": "C", "link": "/x", "tag": "g"})
    _garante("badge" not in sem_badge["message"]["apns"]["payload"]["aps"], "badge para o artista")

    # Erros do serviço: "não existe mais" apaga; o resto só registra.
    nao_existe = {"error": {"status": "NOT_FOUND", "details": [{"errorCode": "UNREGISTERED"}]}}
    token_ruim = {
        "error": {
            "status": "INVALID_ARGUMENT",
            "details": [{"fieldViolations": [{"field": "message.token"}]}],
        }
    }
    outro_invalido = {"error": {"status": "INVALID_ARGUMENT", "details": []}}
    _garante(isinstance(fcm.erro_do_envio(404, nao_existe), fcm.AparelhoSumiu), "404 UNREGISTERED")
    _garante(isinstance(fcm.erro_do_envio(400, token_ruim), fcm.AparelhoSumiu), "400 do token")
    _garante(isinstance(fcm.erro_do_envio(400, outro_invalido), fcm.NaoEntregue), "400 de outro campo")
    _garante(isinstance(fcm.erro_do_envio(503, {}), fcm.NaoEntregue), "503")


def c12_trava_fora_da_producao() -> None:
    from app.config import _suppress_push
    from app.push import constantes as PK
    from app.push import push_ops

    _garante(_suppress_push() is True, "o banco do verify não é local: a trava não vale")
    with _Remetentes(travado=True) as rem:
        c, _ = _login_equipe("av4", "i12")
        _garante(_ligar_avisos(c, _token_de_aviso("12")).status_code == 200, "registrar com a trava ligada")
        with app.app_context():
            _garante(push_ops.parado() is True, "parado() devia ser verdadeiro com a trava")
        _assinatura_do_navegador(estado["av4"], "w12", _UA_WINDOWS)
        _despachar([estado["av4"]], PK.PUBLICO_PONTO, "ponto-v386d")
        _garante(not rem.app_chamadas and not rem.web_chamadas, "com a trava, um remetente foi chamado")


def _vaga_existente():
    """Uma vaga que já existe no espelho, só pelos ids: nada é escrito nela (nunca semear elenco)."""
    linhas = _no_banco(
        "SELECT id, event_id FROM event_roles WHERE talent_id IS NULL ORDER BY id DESC LIMIT 1"
    )
    _garante(bool(linhas), "o espelho não tem vaga sem artista")
    return linhas[0]


def _papel_de_mentira(talent_id: int):
    """Objetos simples no lugar de `Talent`/`EventRole`/`CalendarEvent`: as funções de e-mail só
    leem atributos. Sem e-mail de contato, cada função volta antes de montar o e-mail."""
    from types import SimpleNamespace

    vaga = _vaga_existente()
    talento = SimpleNamespace(
        id=talent_id, email_contact=None, artistic_name=None, full_name=f"{PREFIX}artista"
    )
    evento = SimpleNamespace(id=vaga.event_id, title=f"{PREFIX}evento secreto", start_at=None)
    papel = SimpleNamespace(id=vaga.id, event_id=vaga.event_id, talent=talento, event=evento)
    return vaga, talento, evento, papel


def _os_quatro_emails(talento, evento, papel) -> None:
    from app import email_service

    with app.app_context():
        email_service.send_invite_email(papel)
        email_service.send_invite_reminder_email(talento, [papel])
        email_service.send_event_changed_email(papel, ["Horário"])
        email_service.send_removal_email(talento, evento, f"{PREFIX}personagem")


def c13_avisos_do_artista() -> None:
    vaga, talento, evento, papel = _papel_de_mentira(estado["artav"])
    tok = _token_de_aviso("13")
    with _Remetentes() as rem:
        c, _ = _login_artista("artav", "i13")
        _garante(_ligar_avisos(c, tok).status_code == 200, "ligar avisos (artista)")
        # A equipe com o app ligado não pode receber aviso de artista.
        ce, _ = _login_equipe("av1", "i13e")
        _garante(_ligar_avisos(ce, _token_de_aviso("13e")).status_code == 200, "ligar avisos (equipe)")
        _assinatura_do_navegador(estado["av1"], "w13", _UA_ANDROID)
        _os_quatro_emails(talento, evento, papel)
        esperados = [
            {
                "titulo": "Novo convite",
                "corpo": "Você tem um convite para responder.",
                "link": "/portal/convites",
                "tag": f"convite-{vaga.id}",
            },
            {
                "titulo": "Convite esperando resposta",
                "corpo": "Você tem convites para responder.",
                "link": "/portal/convites",
                "tag": "convites-pendentes",
            },
            {
                "titulo": "Evento alterado",
                "corpo": "Um evento da sua agenda mudou. Toque para ver.",
                "link": "/portal/agenda",
                "tag": f"evento-{vaga.event_id}",
            },
            {
                "titulo": "Escala atualizada",
                "corpo": "Você não está mais na escala de um evento.",
                "link": "/portal/agenda",
                "tag": f"evento-{vaga.event_id}",
            },
        ]
        recebidos = [ch["aviso"] for ch in rem.app_chamadas]
        _garante(recebidos == esperados, f"os avisos chegaram assim: {recebidos}")
        _garante(rem.tokens() == {tok}, f"aviso de artista foi para {rem.tokens()}")
        _garante(all(ch["sem_ler"] is None for ch in rem.app_chamadas), "número no ícone do artista")
        _garante(not rem.web_chamadas, "aviso de artista saiu pelo navegador")
        textos = " ".join(f"{a['titulo']} {a['corpo']}" for a in recebidos)
        _garante(PREFIX not in textos, "o aviso levou nome de evento ou de personagem")

        # Artista bloqueado não recebe (DEVE recusar).
        _escreve("UPDATE talents SET acesso_bloqueado_em = now() WHERE id = :t", t=estado["artav"])
        try:
            antes = len(rem.app_chamadas)
            _os_quatro_emails(talento, evento, papel)
            _garante(len(rem.app_chamadas) == antes, "artista bloqueado recebeu aviso")
        finally:
            _escreve("UPDATE talents SET acesso_bloqueado_em = NULL WHERE id = :t", t=estado["artav"])


def c14_aviso_nao_atrapalha_o_email() -> None:
    from app import email_service
    from app.push import push_ops

    _, talento, evento, papel = _papel_de_mentira(estado["artav"])
    c, _ = _login_artista("artav", "i14")
    with _Remetentes(travado=True) as rem:
        _garante(_ligar_avisos(c, _token_de_aviso("14")).status_code == 200, "ligar avisos (artista)")
        _os_quatro_emails(talento, evento, papel)
        _garante(not rem.app_chamadas, "com a trava, o aviso do artista saiu")

    with _Remetentes() as rem:
        original = push_ops.despachar_para_artistas

        def quebrado(*_a, **_k):
            raise RuntimeError("aviso quebrado de propósito")

        push_ops.despachar_para_artistas = quebrado
        try:
            with app.app_context():
                # Não pode levantar: o e-mail é o caminho de hoje e não depende do aviso.
                email_service.send_invite_email(papel)
                email_service.send_removal_email(talento, evento, f"{PREFIX}personagem")
        finally:
            push_ops.despachar_para_artistas = original
        _garante(not rem.app_chamadas, "o aviso quebrado chegou a enviar")

        _, sem_app, evento2, papel2 = _papel_de_mentira(estado["art3"])
        _os_quatro_emails(sem_app, evento2, papel2)
        _garante(not rem.app_chamadas, "artista sem app gerou envio")


# ── preparação e limpeza ─────────────────────────────────────────────────────


def limpar() -> None:
    db.session.rollback()
    db.session.execute(
        text("DELETE FROM app_aparelhos WHERE instalacao_id LIKE :p"), {"p": f"{PREFIX}%"}
    )
    db.session.execute(
        text("DELETE FROM push_assinaturas WHERE endpoint LIKE :p"), {"p": f"%/{PREFIX}%"}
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
        db.session.execute(text("DELETE FROM rh_jornadas WHERE user_id = :u"), {"u": u.id})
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
        for chave in ("eq1", "eq2", "eq3", "eq4", "conv", "av1", "av2", "av3", "av4"):
            estado[chave] = _usuario(chave, RoleName.COMERCIAL)
        estado["fig"] = _usuario("fig", RoleName.FIGURINO)
        for chave in ("art1", "art2", "art3", "artav"):
            estado[chave] = _artista(chave)


def main() -> int:
    print("verify_386 — aplicativo de celular (Entregas 1 e 2)")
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
        cenario("9  registrar o identificador de aviso", c9_registrar_aviso)
        cenario("10 público e aviso em dobro", c10_publico_e_aviso_em_dobro)
        cenario("11 remetente de mentira", c11_remetente_de_mentira)
        cenario("12 trava fora da produção", c12_trava_fora_da_producao)
        cenario("13 avisos do artista", c13_avisos_do_artista)
        cenario("14 aviso não atrapalha o e-mail", c14_aviso_nao_atrapalha_o_email)
        cenario("15 para que servem os avisos", c15_para_que_servem_os_avisos)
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
