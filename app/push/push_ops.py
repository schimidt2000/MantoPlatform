"""Os aparelhos com aviso no celular e a entrega do aviso (feature 332).

Camada de baixo: daqui só se registra o aparelho e se entrega o aviso. Quem decide O QUE avisar e
PARA QUEM são `conversas.celular_ops` (mensagem nova) e `conversas.equipe_ops` (alerta e
transferência), e eles chamam ``despachar``/``despachar_varios`` sempre depois do próprio commit
(FR-006). Desde a 376, ``rh.lembrete_ops`` também (lembretes do ponto, ``Aviso.publico`` = ponto).

Desde a 386 há dois canais: o Web Push do navegador (``webpush``) e o aplicativo de celular
(``fcm``, tabela ``app_aparelhos``). Quem chama não muda: o mesmo aviso vai aos dois, depois do mesmo
filtro de público. Quem tem o app com avisos num sistema deixa de receber pelo navegador de celular
do mesmo sistema (research D10); o computador continua. O público ``portal`` é do artista e só tem o
canal do app (``despachar_para_artistas``).

A entrega roda numa thread por rodada: é chamada externa (Google/Apple/Mozilla/Microsoft) e não
pode atrasar o webhook nem a tela, nem segurar conexão do banco enquanto espera a rede. Aviso que se perde num deploy não volta — o sino e a lista continuam
valendo (spec, casos de borda). ``WEB_PUSH_SINCRONO`` entrega na hora, para o verify.
"""

from __future__ import annotations

import logging
import re
import threading
from collections import defaultdict
from collections.abc import Iterable
from dataclasses import asdict, dataclass, replace
from datetime import timedelta
from functools import lru_cache
from typing import Any
from urllib.parse import urlsplit

from flask import current_app
from sqlalchemy import func
from sqlalchemy.dialects.postgresql import insert as pg_insert

from app import db
from app.app_celular import constantes as KA
from app.conversas.acesso import e_da_equipe
from app.conversas.recusa import Recusa, campo
from app.conversas.relogio import agora_utc
from app.models import AppAparelho, Notification, PushAssinatura, Talent, User
from app.push import constantes as K
from app.push import fcm, webpush

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class Aviso:
    """O que o service worker mostra (contrato em ``contracts/api.md``).

    ``publico`` (376) diz a quem o aviso pode chegar, conferido na entrega (``_aparelhos``): o das
    Conversas leva nome e trecho de cliente e só vai a quem atende. ``ttl_s`` é o prazo no serviço
    de avisos; ``None`` = ``K.TTL_S``. Nenhum dos dois, nem a urgência, vai ao aparelho.
    """

    titulo: str
    corpo: str
    link: str
    tag: str
    urgencia: str = K.URGENCIA_AVISO
    publico: str = K.PUBLICO_CONVERSAS
    ttl_s: int | None = None

    def para_o_aparelho(self) -> dict[str, str]:
        """O corpo cifrado que o service worker recebe: só título, corpo, link e tag."""
        dados = asdict(self)
        for interno in ("urgencia", "publico", "ttl_s"):
            dados.pop(interno)
        return dados


@lru_cache(maxsize=4)
def _par_confere(publica: str, privada: str) -> bool:
    return webpush.par_valido(publica, privada)


def chaves() -> webpush.ChavesVapid | None:
    """O par VAPID da Plataforma, ou ``None`` = recurso desligado (FR-009, Princípio XIV).

    Par que não confere (pública que não é da privada, texto truncado no painel) também desliga:
    ligado, todo aviso seria recusado pelo serviço e só sobraria um aviso no log.
    """
    cfg = current_app.config
    publica = (cfg.get("WEB_PUSH_VAPID_PUBLICA") or "").strip()
    privada = (cfg.get("WEB_PUSH_VAPID_PRIVADA") or "").strip()
    if not publica or not privada or not _par_confere(publica, privada):
        return None
    contato = (cfg.get("WEB_PUSH_CONTATO") or "").strip() or "mailto:contato@mantoproducoes.com.br"
    return webpush.ChavesVapid(publica=publica, privada=privada, contato=contato)


def situacao() -> dict[str, Any]:
    """O que a tela precisa para assinar: se está ligado e a chave pública."""
    par = chaves()
    return {"ligado": par is not None, "chave_publica": par.publica if par else None}


# ── Registro do aparelho (História 1) ────────────────────────────────────────────────────────────


def _servico_conhecido(endpoint: str) -> bool:
    partes = urlsplit(endpoint)
    host = (partes.hostname or "").lower()
    if partes.scheme != "https" or not host:
        return False
    return any(host == s.lstrip(".") or host.endswith(s) for s in K.SERVICOS_DE_AVISO)


def _chave_valida(texto: Any, tamanho: int, maximo: int) -> bool:
    if not isinstance(texto, str) or not texto or len(texto) > maximo:
        return False
    try:
        return len(webpush.b64_decodificar(texto)) == tamanho
    except ValueError:
        return False


def _aparelho_valido(dados: Any) -> tuple[str, str, str]:
    """O ``PushSubscription.toJSON()`` do navegador, conferido; senão a recusa 422 do campo."""
    dados = dados if isinstance(dados, dict) else {}
    endpoint = dados.get("endpoint")
    keys = dados.get("keys") if isinstance(dados.get("keys"), dict) else {}
    p256dh, auth = keys.get("p256dh"), keys.get("auth")
    ok = (
        isinstance(endpoint, str)
        and len(endpoint) <= K.ENDPOINT_MAXIMO
        and _servico_conhecido(endpoint)
        # p256dh é um ponto P-256 sem compressão (65 bytes) e na curva; auth, 16 bytes (RFC 8291 §3).
        and _chave_valida(p256dh, 65, 255)
        and webpush.ponto_valido(p256dh)
        and _chave_valida(auth, 16, 64)
    )
    if not ok:
        raise campo("aparelho", K.TEXTO_APARELHO_INVALIDO)
    return endpoint, p256dh, auth


def registrar(user_id: int, dados: Any, navegador: str | None) -> None:
    """Grava o aparelho para a pessoa logada (FR-002). Comita.

    O ``endpoint`` é UNIQUE: o mesmo navegador registrado de novo, por qualquer pessoa, continua um
    registro só e passa a ser de quem registrou por último (quem está logado é quem está com ele).
    Funciona com o envio travado, para a tela poder ser conferida no local.

    Raises:
        Recusa: 503 ``nao_configurado`` sem as chaves; 422 ``fields.aparelho`` com dado inválido.
    """
    if chaves() is None:
        raise Recusa("nao_configurado", K.TEXTO_DESLIGADO, 503)
    endpoint, p256dh, auth = _aparelho_valido(dados)
    navegador = (navegador or "")[: K.NAVEGADOR_MAXIMO] or None
    db.session.execute(
        pg_insert(PushAssinatura)
        .values(
            user_id=user_id,
            endpoint=endpoint,
            p256dh=p256dh,
            auth=auth,
            navegador=navegador,
            created_at=agora_utc(),
        )
        .on_conflict_do_update(
            constraint="uq_push_assinaturas_endpoint",
            set_={"user_id": user_id, "p256dh": p256dh, "auth": auth, "navegador": navegador},
        )
    )
    db.session.commit()


def remover(user_id: int, endpoint: Any) -> None:
    """Desativa o aparelho. Só o da própria pessoa: o de outra é ignorado em silêncio. Comita."""
    if not isinstance(endpoint, str) or not endpoint:
        return
    PushAssinatura.query.filter_by(user_id=user_id, endpoint=endpoint).delete()
    db.session.commit()


# ── Entrega (Histórias 2 e 3) ────────────────────────────────────────────────────────────────────

Lote = tuple[Iterable[int], Aviso]


def despachar(user_ids: Iterable[int], aviso: Aviso) -> None:
    """Um aviso só; ver ``despachar_varios``."""
    despachar_varios([(user_ids, aviso)])


def despachar_para_artistas(talent_ids: Iterable[int], aviso: Aviso) -> None:
    """Aviso ao artista no aplicativo (feature 386, D9). Os ids são de ``talents``; o público é
    sempre ``portal``, mesmo que quem chamou tenha esquecido de marcar."""
    if aviso.publico != K.PUBLICO_PORTAL:
        aviso = replace(aviso, publico=K.PUBLICO_PORTAL)
    despachar_varios([(talent_ids, aviso)])


def despachar_varios(lotes: Iterable[Lote]) -> None:
    """Entrega os avisos de uma rodada numa thread só, fora do caminho de quem chamou. Nunca levanta.

    Chamar DEPOIS do commit do fato (FR-006): o aviso de algo que deu rollback não pode tocar. Uma
    thread por rodada, não por aviso: às 9h o alerta da espera chega em lote, e cada thread presa num
    serviço de avisos lento seguraria uma conexão do pool.
    """
    try:
        pedidos = [
            (sorted({int(uid) for uid in ids if uid is not None}), aviso) for ids, aviso in lotes
        ]
        pedidos = [(ids, aviso) for ids, aviso in pedidos if ids]
        if not pedidos:
            return
        if parado():  # travado ou sem chaves: nada sai, nem vale abrir a thread
            logger.info("[push] travado ou desligado: %s não saiu", [a.tag for _, a in pedidos])
            return
        if current_app.config.get("WEB_PUSH_SINCRONO"):
            entregar_lotes(pedidos)
            return
        app = current_app._get_current_object()  # noqa: SLF001 — a thread precisa do app real
        threading.Thread(
            target=_entregar_em_segundo_plano, args=(app, pedidos), daemon=True
        ).start()
    except Exception:  # noqa: BLE001 — o aviso nunca derruba quem chamou (a transferência já gravou)
        logger.exception("[push] falha ao despachar")


def parado() -> bool:
    """True quando nada sai: travado (``WEB_PUSH_SUPPRESS``, o padrão do banco local) ou sem nenhum
    dos dois canais (sem o par VAPID e sem a credencial do FCM). Só lê a configuração, nunca o
    banco: a rotina de minuto dos lembretes (376) pergunta isto antes de qualquer consulta."""
    if current_app.config.get("WEB_PUSH_SUPPRESS"):
        return True
    return chaves() is None and not fcm.configurado()


def _entregar_em_segundo_plano(app: Any, pedidos: list[tuple[list[int], Aviso]]) -> None:
    with app.app_context():
        try:
            entregar_lotes(pedidos)
        finally:
            db.session.remove()


def entregar(user_ids: list[int], aviso: Aviso) -> int:
    """Um aviso, agora; ver ``entregar_lotes``."""
    return entregar_lotes([(user_ids, aviso)])


def entregar_lotes(pedidos: list[tuple[list[int], Aviso]]) -> int:
    """Entrega agora e devolve quantas entregas o serviço aceitou. Nunca levanta (FR-006)."""
    try:
        return _entregar(pedidos)
    except Exception:  # noqa: BLE001 — o aviso nunca derruba quem chamou
        db.session.rollback()
        logger.exception("[push] falha ao entregar %s", [a.tag for _, a in pedidos])
        return 0


def _pode_entrar(user: User) -> bool:
    """Ativo e com acesso: o critério de "pode entrar no sistema" (o mesmo de ``rh.acesso``)."""
    return bool(user.is_active and user.has_access)


# A quem cada público pode chegar. Público desconhecido não chega a ninguém.
_FILTRO_DO_PUBLICO = {
    K.PUBLICO_CONVERSAS: e_da_equipe,
    K.PUBLICO_PONTO: _pode_entrar,
}


def _donos_que_recebem(ids: list[int], publico: str) -> list[int]:
    """Quem ainda pode receber o aviso deste público.

    Filtro no envio: quem perdeu o papel ou foi desativado não recebe, mesmo com aparelho. O aviso
    das Conversas só chega a quem atende (``e_da_equipe``), mesmo endereçado por engano a um
    aparelho registrado para os lembretes do ponto (376, FR-022). O artista com o acesso bloqueado
    (386) não recebe.
    """
    if publico == K.PUBLICO_PORTAL:
        return [
            t.id
            for t in Talent.query.filter(
                Talent.id.in_(ids), Talent.acesso_bloqueado_em.is_(None)
            ).all()
        ]
    filtro = _FILTRO_DO_PUBLICO.get(publico)
    if filtro is None:
        logger.warning("[push] público desconhecido %r: nada sai", publico)
        return []
    return [u.id for u in User.query.filter(User.id.in_(ids)).all() if filtro(u)]


def avisos_para(user: User | None = None, talent: Talent | None = None) -> list[str]:
    """O que esta pessoa recebe no celular, para a oferta dos avisos depois do login (386, FR-027).

    A equipe: ``conversas`` (o mesmo filtro do envio) e ``ponto`` para quem tem jornada vigente hoje,
    que é quem recebe os lembretes (376). O pedido de ajuste do ponto, que vai ao RH, não entra: o
    RH liga os avisos pela tela do ponto. O artista não bloqueado: ``portal``. Lista vazia = nada
    a oferecer.
    """
    if talent is not None:
        return [K.PUBLICO_PORTAL] if talent.acesso_bloqueado_em is None else []
    if user is None or not _pode_entrar(user):
        return []
    # Import local: o RH já importa este módulo (lembrete do ponto).
    from app.rh import jornada_ops, relogio

    para = []
    if e_da_equipe(user):
        para.append(K.PUBLICO_CONVERSAS)
    if jornada_ops.jornada_em(user.id, relogio.hoje()) is not None:
        para.append(K.PUBLICO_PONTO)
    return para


def _aparelhos(user_ids: list[int]) -> list[dict[str, Any]]:
    """As assinaturas de navegador destas pessoas, como dados simples (sem objeto preso à sessão)."""
    if not user_ids:
        return []
    return [
        {
            "id": a.id,
            "user_id": a.user_id,
            "endpoint": a.endpoint,
            "p256dh": a.p256dh,
            "auth": a.auth,
            "navegador": a.navegador,
        }
        for a in PushAssinatura.query.filter(PushAssinatura.user_id.in_(user_ids)).all()
    ]


def _aparelhos_do_app(donos: list[int], publico: str) -> list[dict[str, Any]]:
    """Os aparelhos do aplicativo destas pessoas com avisos ligados: linha ativa, com identificador
    e renovado nos últimos 90 dias (o app reenvia a cada abertura; parado assim, não é mais usado)."""
    if not donos:
        return []
    coluna = AppAparelho.talent_id if publico == K.PUBLICO_PORTAL else AppAparelho.user_id
    desde = agora_utc() - timedelta(days=KA.AVISO_VALIDADE_DIAS)
    return [
        {
            "id": a.id,
            "user_id": a.user_id,
            "token": a.aviso_token,
            "tipo": a.aviso_tipo,
            "plataforma": a.plataforma,
        }
        for a in AppAparelho.query.filter(
            coluna.in_(donos),
            AppAparelho.revogado_em.is_(None),
            AppAparelho.aviso_token.isnot(None),
            AppAparelho.aviso_token_em >= desde,
        ).all()
    ]


_IPHONE = re.compile(r"iPhone|iPad|iPod")


def _sistema_do_navegador(navegador: str | None) -> str | None:
    """O sistema do celular de uma assinatura de navegador, pelo User-Agent gravado no registro.
    ``None`` = computador ou desconhecido (sempre recebe)."""
    if not navegador:
        return None
    if "Android" in navegador:
        return "android"
    return "ios" if _IPHONE.search(navegador) else None


def _sem_ler(user_ids: set[int]) -> dict[int, int]:
    """Avisos do sino sem ler, por pessoa: o número do ícone do app (só a equipe tem sino)."""
    if not user_ids:
        return {}
    linhas = (
        db.session.query(Notification.user_id, func.count(Notification.id))
        .filter(Notification.user_id.in_(user_ids), Notification.read_at.is_(None))
        .group_by(Notification.user_id)
        .all()
    )
    return {uid: int(n) for uid, n in linhas}


def _planejar(
    pedidos: list[tuple[list[int], Aviso]], par: Any, app_ligado: bool
) -> tuple[list[tuple[dict[str, Any], Aviso]], list[tuple[dict[str, Any], Aviso]]]:
    """Os envios de cada canal. Quem tem o app com avisos num sistema não recebe pelo navegador de
    celular do mesmo sistema (D10): não há como saber que um registro do Chrome e um do app são o
    mesmo aparelho, e a regra é simples e reversível."""
    web: list[tuple[dict[str, Any], Aviso]] = []
    no_app: list[tuple[dict[str, Any], Aviso]] = []
    for ids, aviso in pedidos:
        donos = _donos_que_recebem(ids, aviso.publico)
        if not donos:
            continue
        do_app = _aparelhos_do_app(donos, aviso.publico) if app_ligado else []
        no_app.extend((aparelho, aviso) for aparelho in do_app)
        if par is None or aviso.publico == K.PUBLICO_PORTAL:
            continue
        sistemas: dict[int, set[str]] = defaultdict(set)
        for aparelho in do_app:
            sistemas[aparelho["user_id"]].add(aparelho["plataforma"])
        web.extend(
            (assinatura, aviso)
            for assinatura in _aparelhos(donos)
            if _sistema_do_navegador(assinatura["navegador"]) not in sistemas[assinatura["user_id"]]
        )
    return web, no_app


def _entregar(pedidos: list[tuple[list[int], Aviso]]) -> int:
    if current_app.config.get("WEB_PUSH_SUPPRESS"):
        logger.info("[push] travado: %s não saiu (ambiente local)", [a.tag for _, a in pedidos])
        return 0
    par = chaves()
    app_ligado = fcm.configurado()
    if par is None and not app_ligado:
        return 0
    web, no_app = _planejar(pedidos, par, app_ligado)
    sem_ler = _sem_ler({a["user_id"] for a, _ in no_app if a["user_id"] is not None})
    # Devolve a conexão ao pool antes da rede: um serviço lento não pode prender o banco.
    db.session.commit()
    vezes = 0
    entregues, sumidos = _entregar_no_navegador(web, par) if web else (set(), set())
    vezes += len(entregues)
    app_entregues, app_sumidos = _entregar_no_app(no_app, sem_ler) if no_app else (set(), {})
    vezes += len(app_entregues)
    # Transação curta, depois da rede.
    if sumidos:
        PushAssinatura.query.filter(PushAssinatura.id.in_(sumidos)).delete(
            synchronize_session=False
        )
    if entregues - sumidos:
        PushAssinatura.query.filter(PushAssinatura.id.in_(entregues - sumidos)).update(
            {"ultimo_aviso_em": agora_utc()}, synchronize_session=False
        )
    for aparelho_id, token in app_sumidos.items():
        # Só apaga se o identificador ainda é o que sumiu: o app pode ter registrado outro no meio.
        AppAparelho.query.filter(
            AppAparelho.id == aparelho_id, AppAparelho.aviso_token == token
        ).update({"aviso_token": None}, synchronize_session=False)
    if app_entregues - set(app_sumidos):
        AppAparelho.query.filter(AppAparelho.id.in_(app_entregues - set(app_sumidos))).update(
            {"ultimo_aviso_em": agora_utc()}, synchronize_session=False
        )
    db.session.commit()
    return vezes


def _entregar_no_navegador(
    plano: list[tuple[dict[str, Any], Aviso]], par: Any
) -> tuple[set[int], set[int]]:
    entregues: set[int] = set()
    sumidos: set[int] = set()
    for aparelho, aviso in plano:
        if aparelho["id"] in sumidos:
            continue
        try:
            webpush.enviar(
                aparelho,
                aviso.para_o_aparelho(),
                par,
                ttl=aviso.ttl_s or K.TTL_S,
                urgencia=aviso.urgencia,
            )
        except webpush.AparelhoSumiu as exc:
            logger.info(
                "[push] aparelho %s de user %s sumiu (%s): apagado",
                aparelho["id"],
                aparelho["user_id"],
                exc,
            )
            sumidos.add(aparelho["id"])
            continue
        except Exception as exc:  # noqa: BLE001 — um aparelho ruim não corta a entrega dos outros
            logger.warning(
                "[push] aviso %s não entregue no aparelho %s: %s",
                aviso.tag,
                aparelho["id"],
                str(exc)[: K.ERRO_MAXIMO],
            )
            continue
        entregues.add(aparelho["id"])
    return entregues, sumidos


def _entregar_no_app(
    plano: list[tuple[dict[str, Any], Aviso]], sem_ler: dict[int, int]
) -> tuple[set[int], dict[int, str]]:
    entregues: set[int] = set()
    sumidos: dict[int, str] = {}
    for aparelho, aviso in plano:
        if aparelho["id"] in sumidos:
            continue
        equipe = aparelho["user_id"] is not None
        try:
            fcm.enviar(
                aparelho["token"],
                aparelho["tipo"],
                aparelho["plataforma"],
                aviso.para_o_aparelho(),
                sem_ler=sem_ler.get(aparelho["user_id"], 0) if equipe else None,
                ttl_s=aviso.ttl_s or K.TTL_S,
            )
        except fcm.AparelhoSumiu as exc:
            logger.info("[push] aparelho do app %s sumiu (%s): identificador apagado", aparelho["id"], exc)
            sumidos[aparelho["id"]] = aparelho["token"]
            continue
        except Exception as exc:  # noqa: BLE001 — um aparelho ruim não corta a entrega dos outros
            logger.warning(
                "[push] aviso %s não entregue no aparelho do app %s: %s",
                aviso.tag,
                aparelho["id"],
                str(exc)[: K.ERRO_MAXIMO],
            )
            continue
        entregues.add(aparelho["id"])
    return entregues, sumidos
