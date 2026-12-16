"""O aparelho do aplicativo: registro, entrada direta, troca do segredo e revogação (feature 386).

Núcleo puro: não conhece ``flask.request`` nem o cookie. Quem prende a sessão ao aparelho é
``app.app_celular.sessao``; quem valida RBAC é ``app.api.app_celular_write``.

O segredo da entrada direta nunca é guardado: só o SHA-256 dele. Não leva sal porque não é senha de
gente, são 32 bytes de acaso gerados pelo aparelho, e a troca precisa achar a linha pelo resumo.
"""

from __future__ import annotations

import hashlib
import logging
import re
from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Any

from sqlalchemy import text
from sqlalchemy.exc import IntegrityError

from app import db
from app.app_celular import constantes as K
from app.conversas.relogio import agora_utc
from app.models import AppAparelho, Talent, User

logger = logging.getLogger(__name__)

_BASE64URL = re.compile(r"^[A-Za-z0-9_-]+$")
# O identificador do FCM é base64url com ":" no meio; o ponto fica por folga.
_IDENTIFICADOR_DE_AVISO = re.compile(r"^[A-Za-z0-9_:.-]+$")
TIPOS_DE_AVISO = ("fcm",)


class AparelhoInvalido(ValueError):
    """Dado do aparelho ou do segredo fora do contrato. ``campo`` aponta o que corrigir."""

    def __init__(self, campo: str, mensagem: str) -> None:
        super().__init__(mensagem)
        self.campo = campo
        self.mensagem = mensagem


@dataclass(frozen=True)
class Dono:
    """De quem é o aparelho: alguém da equipe ou um artista. Nunca os dois."""

    user_id: int | None = None
    talent_id: int | None = None

    @property
    def lado(self) -> str:
        return K.LADO_SISTEMA if self.user_id is not None else K.LADO_PORTAL


@dataclass(frozen=True)
class DadosDoAparelho:
    instalacao_id: str
    plataforma: str
    nome: str | None
    versao_casca: str | None


@dataclass(frozen=True)
class Conferencia:
    """O que a conferência por requisição precisa saber da linha."""

    vale: bool
    entrada_direta: bool = False
    # O "último uso" já tem mais de uma hora: vale a escrita que renova o prazo de 90 dias.
    renovar: bool = False


def resumo_do_segredo(segredo: str) -> str:
    """SHA-256 em hexadecimal: é só isto que o banco guarda do segredo."""
    return hashlib.sha256(segredo.encode("utf-8")).hexdigest()


def validar_segredo(valor: Any, campo: str = "segredo") -> str:
    """Confere o formato do segredo gerado pelo aparelho (base64url, 43 caracteres ou mais)."""
    if (
        not isinstance(valor, str)
        or not K.SEGREDO_MINIMO <= len(valor) <= K.SEGREDO_MAXIMO
        or not _BASE64URL.match(valor)
    ):
        raise AparelhoInvalido(campo, K.TEXTO_SEGREDO_INVALIDO)
    return valor


def validar_aparelho(dados: Any) -> DadosDoAparelho:
    """Lê o campo ``aparelho`` do login. Levanta ``AparelhoInvalido`` com o campo apontado."""
    if not isinstance(dados, dict):
        raise AparelhoInvalido("aparelho", K.TEXTO_APARELHO_INVALIDO)
    instalacao = dados.get("instalacao_id")
    if (
        not isinstance(instalacao, str)
        or not instalacao.strip()
        or len(instalacao) > K.INSTALACAO_MAXIMO
    ):
        raise AparelhoInvalido("aparelho.instalacao_id", K.TEXTO_APARELHO_INVALIDO)
    plataforma = dados.get("plataforma")
    if plataforma not in K.PLATAFORMAS:
        raise AparelhoInvalido("aparelho.plataforma", K.TEXTO_APARELHO_INVALIDO)
    return DadosDoAparelho(
        instalacao_id=instalacao.strip(),
        plataforma=plataforma,
        nome=_texto_curto(dados.get("nome"), K.NOME_MAXIMO),
        versao_casca=_texto_curto(dados.get("versao_casca"), K.VERSAO_MAXIMO),
    )


def _texto_curto(valor: Any, maximo: int) -> str | None:
    if not isinstance(valor, str) or not valor.strip():
        return None
    return valor.strip()[:maximo]


def _limite_de_uso(agora: datetime) -> datetime:
    return agora - timedelta(days=K.ENTRADA_DIRETA_DIAS)


def _revogar_instalacao(instalacao_id: str, agora: datetime) -> None:
    db.session.execute(
        text(
            "UPDATE app_aparelhos SET revogado_em = :agora, revogado_motivo = :motivo, "
            "aviso_token = NULL WHERE instalacao_id = :inst AND revogado_em IS NULL"
        ),
        {"agora": agora, "motivo": K.MOTIVO_NOVO_LOGIN, "inst": instalacao_id},
    )


def registrar(dono: Dono, dados: DadosDoAparelho) -> AppAparelho:
    """Cria a linha do aparelho para um login com senha feito no aplicativo.

    A linha ativa daquela instalação é revogada, de quem for: um celular, uma conta por vez, e quem
    roubou um segredo perde a sessão quando o dono entra de novo com a senha. Dois logins
    simultâneos da mesma instalação disputam o índice único parcial; o que perde tenta de novo, e
    vence o último.
    """
    for tentativa in (1, 2):
        agora = agora_utc()
        _revogar_instalacao(dados.instalacao_id, agora)
        aparelho = AppAparelho(
            user_id=dono.user_id,
            talent_id=dono.talent_id,
            instalacao_id=dados.instalacao_id,
            plataforma=dados.plataforma,
            nome=dados.nome,
            versao_casca=dados.versao_casca,
            criado_em=agora,
            ultimo_uso_em=agora,
        )
        db.session.add(aparelho)
        try:
            db.session.commit()
            return aparelho
        except IntegrityError:
            db.session.rollback()
            if tentativa == 2:
                raise
    raise RuntimeError("inalcançável")  # pragma: no cover


def buscar(aparelho_id: int) -> AppAparelho | None:
    """A linha ativa do aparelho, ou ``None``."""
    aparelho = db.session.get(AppAparelho, aparelho_id)
    if aparelho is None or aparelho.revogado_em is not None:
        return None
    return aparelho


def situacao(aparelho: AppAparelho | None) -> dict[str, bool]:
    """O que as telas mostram do aparelho: registrado, entrada direta e avisos."""
    return {
        "registrado": aparelho is not None,
        "entrada_direta": bool(aparelho and aparelho.segredo_hash),
        "avisos": bool(aparelho and aparelho.aviso_token),
    }


def validar_aviso(token: Any, tipo: Any) -> tuple[str, str]:
    """Confere o identificador de aviso que o aparelho recebeu do serviço e o tipo dele."""
    if (
        not isinstance(token, str)
        or not 1 <= len(token) <= K.AVISO_TOKEN_MAXIMO
        or not _IDENTIFICADOR_DE_AVISO.match(token)
    ):
        raise AparelhoInvalido("token", K.TEXTO_AVISO_INVALIDO)
    if tipo not in TIPOS_DE_AVISO:
        raise AparelhoInvalido("tipo", K.TEXTO_AVISO_INVALIDO)
    return token, tipo


def gravar_aviso(aparelho_id: int, token: Any, tipo: Any) -> bool:
    """Liga, renova ou desliga os avisos deste aparelho (``token`` nulo desliga). Devolve se ficou
    ligado. Comita.

    O identificador é do aparelho físico, não da conta: se outra linha o tinha (outra pessoa entrou
    neste celular antes, ou uma linha antiga), ele sai de lá, para um celular receber só os avisos
    de quem está logado nele (FR-033). O índice único parcial garante isso no banco.
    """
    if token is None:
        db.session.execute(
            text(
                "UPDATE app_aparelhos SET aviso_token = NULL, aviso_tipo = NULL, "
                "aviso_token_em = NULL WHERE id = :id"
            ),
            {"id": aparelho_id},
        )
        db.session.commit()
        return False
    token, tipo = validar_aviso(token, tipo)
    for tentativa in range(2):
        try:
            db.session.execute(
                text("UPDATE app_aparelhos SET aviso_token = NULL WHERE aviso_token = :t AND id <> :id"),
                {"t": token, "id": aparelho_id},
            )
            gravou = db.session.execute(
                text(
                    "UPDATE app_aparelhos SET aviso_token = :t, aviso_tipo = :tipo, "
                    "aviso_token_em = :agora WHERE id = :id AND revogado_em IS NULL"
                ),
                {"t": token, "tipo": tipo, "agora": agora_utc(), "id": aparelho_id},
            ).rowcount
            db.session.commit()
            return bool(gravou)
        except IntegrityError:
            # Dois registros do mesmo identificador ao mesmo tempo: o segundo refaz a troca.
            db.session.rollback()
            if tentativa:
                raise
    return False


def ligar_entrada_direta(aparelho_id: int, segredo: str) -> bool:
    """Guarda o resumo do primeiro segredo. Devolve falso se a linha não vale mais."""
    resumo = resumo_do_segredo(validar_segredo(segredo))
    try:
        achou = db.session.execute(
            text(
                "UPDATE app_aparelhos SET segredo_hash = :h, segredo_anterior_hash = NULL, "
                "segredo_trocado_em = :agora WHERE id = :id AND revogado_em IS NULL"
            ),
            {"h": resumo, "agora": agora_utc(), "id": aparelho_id},
        ).rowcount
        db.session.commit()
    except IntegrityError as exc:
        # O segredo é único entre os aparelhos. Só repete se o aplicativo mandou um valor que não
        # gerou: recusa, sem dizer que o valor existe em outra linha.
        db.session.rollback()
        raise AparelhoInvalido("segredo", K.TEXTO_SEGREDO_INVALIDO) from exc
    return achou == 1


def desligar_entrada_direta(aparelho_id: int) -> None:
    """Apaga os dois resumos. A sessão continua; a linha segue valendo."""
    db.session.execute(
        text(
            "UPDATE app_aparelhos SET segredo_hash = NULL, segredo_anterior_hash = NULL, "
            "segredo_trocado_em = NULL WHERE id = :id"
        ),
        {"id": aparelho_id},
    )
    db.session.commit()


def dono_vale(aparelho: AppAparelho) -> bool:
    """O dono ainda pode entrar: usuário ativo e com acesso, ou artista que existe e não está bloqueado."""
    if aparelho.user_id is not None:
        user = db.session.get(User, aparelho.user_id)
        return bool(user and user.is_active and user.has_access)
    talento = db.session.get(Talent, aparelho.talent_id)
    return bool(talento and talento.acesso_bloqueado_em is None)


def trocar(segredo: str, novo: str) -> AppAparelho | None:
    """Troca o segredo vigente pelo próximo e devolve o aparelho, ou ``None`` em toda recusa.

    Sem janela de tempo. O ``UPDATE`` só acha a linha pelo resumo do vigente, então dois pedidos
    simultâneos não giram duas vezes. Zero linhas tem três leituras: a mesma troca repetida
    (resposta perdida no caminho), que entra de novo sem gravar; um segredo já trocado apresentado
    com outro próximo, que é cópia e revoga o aparelho; ou um segredo que não vale.
    """
    h_atual = resumo_do_segredo(segredo)
    h_novo = resumo_do_segredo(novo)
    agora = agora_utc()
    try:
        linha = db.session.execute(
            text(
                "UPDATE app_aparelhos SET segredo_anterior_hash = segredo_hash, "
                "segredo_hash = :novo, segredo_trocado_em = :agora, ultimo_uso_em = :agora "
                "WHERE segredo_hash = :atual AND revogado_em IS NULL AND ultimo_uso_em >= :limite "
                "RETURNING id"
            ),
            {"novo": h_novo, "atual": h_atual, "agora": agora, "limite": _limite_de_uso(agora)},
        ).first()
        if linha is not None:
            db.session.commit()
            return _se_o_dono_vale(linha.id)
    except IntegrityError:
        # O próximo segredo já é de outro aparelho: o aplicativo não gerou este valor.
        db.session.rollback()
        return None

    db.session.rollback()
    anterior = db.session.execute(
        text(
            "SELECT id, segredo_hash FROM app_aparelhos WHERE segredo_anterior_hash = :atual "
            "AND revogado_em IS NULL AND ultimo_uso_em >= :limite"
        ),
        {"atual": h_atual, "limite": _limite_de_uso(agora)},
    ).first()
    if anterior is None:
        return None
    if anterior.segredo_hash == h_novo:
        return _se_o_dono_vale(anterior.id)
    logger.warning("[app] segredo já trocado reapareceu: aparelho %s revogado", anterior.id)
    revogar(anterior.id, K.MOTIVO_REUSO)
    return None


def _se_o_dono_vale(aparelho_id: int) -> AppAparelho | None:
    aparelho = buscar(aparelho_id)
    if aparelho is None or not dono_vale(aparelho):
        return None
    return aparelho


def revogar(aparelho_id: int, motivo: str) -> None:
    """Cancela um aparelho: o segredo, a sessão presa a ele e o identificador de aviso."""
    db.session.execute(
        text(
            "UPDATE app_aparelhos SET revogado_em = :agora, revogado_motivo = :motivo, "
            "aviso_token = NULL WHERE id = :id AND revogado_em IS NULL"
        ),
        {"agora": agora_utc(), "motivo": motivo, "id": aparelho_id},
    )
    db.session.commit()


def revogar_pelo_segredo(segredo: str) -> None:
    """Cancela o aparelho que tem este segredo (vigente ou o que acabou de ser trocado)."""
    resumo = resumo_do_segredo(segredo)
    db.session.execute(
        text(
            "UPDATE app_aparelhos SET revogado_em = :agora, revogado_motivo = :motivo, "
            "aviso_token = NULL WHERE revogado_em IS NULL "
            "AND (segredo_hash = :h OR segredo_anterior_hash = :h)"
        ),
        {"agora": agora_utc(), "motivo": K.MOTIVO_SAIU, "h": resumo},
    )
    db.session.commit()


def revogar_todos(dono: Dono, motivo: str, menos: int | None = None, salvar: bool = True) -> None:
    """Cancela todos os aparelhos de uma pessoa, menos (se informado) o que ela está usando.

    ``salvar=False`` deixa o ``commit`` para quem chama, quando a revogação faz parte de uma
    operação maior (a troca de senha tem de valer junto com ela, ou não valer).
    """
    coluna = "user_id" if dono.user_id is not None else "talent_id"
    db.session.execute(
        text(
            f"UPDATE app_aparelhos SET revogado_em = :agora, revogado_motivo = :motivo, "
            f"aviso_token = NULL WHERE {coluna} = :dono AND revogado_em IS NULL "
            f"AND id IS DISTINCT FROM :menos"
        ),
        {
            "agora": agora_utc(),
            "motivo": motivo,
            "dono": dono.user_id if dono.user_id is not None else dono.talent_id,
            "menos": menos,
        },
    )
    if salvar:
        db.session.commit()


def conferir(aparelho_id: int, dono: Dono) -> Conferencia:
    """Uma consulta: a linha ainda vale para este dono?

    Usada a cada requisição de uma sessão do aplicativo. Não vale quando a linha não existe, foi
    revogada, é de outro dono, passou dos 90 dias sem uso, ou o dono não pode mais entrar.
    """
    agora = agora_utc()
    linha = db.session.execute(
        text(
            "SELECT a.user_id, a.talent_id, a.revogado_em, a.ultimo_uso_em, "
            "a.segredo_hash IS NOT NULL AS direta, u.is_active, u.has_access, "
            "t.id AS talento, t.acesso_bloqueado_em "
            "FROM app_aparelhos a "
            "LEFT JOIN users u ON u.id = a.user_id "
            "LEFT JOIN talents t ON t.id = a.talent_id "
            "WHERE a.id = :id"
        ),
        {"id": aparelho_id},
    ).first()
    if linha is None or linha.revogado_em is not None:
        return Conferencia(vale=False)
    if linha.user_id != dono.user_id or linha.talent_id != dono.talent_id:
        return Conferencia(vale=False)
    if linha.ultimo_uso_em < _limite_de_uso(agora):
        return Conferencia(vale=False)
    if linha.user_id is not None:
        dono_ok = bool(linha.is_active and linha.has_access)
    else:
        dono_ok = linha.talento is not None and linha.acesso_bloqueado_em is None
    parado = agora - linha.ultimo_uso_em > timedelta(minutes=K.INTERVALO_DO_ULTIMO_USO_MIN)
    return Conferencia(vale=dono_ok, entrada_direta=bool(linha.direta), renovar=parado)


def tocar_ultimo_uso(aparelho_id: int) -> None:
    """Renova o prazo de 90 dias, no máximo uma vez por hora, numa transação própria e curta.

    Fora da sessão do ORM de propósito: roda antes da view, e um ``commit`` na sessão da requisição
    aqui mexeria na transação de quem ainda nem começou.
    """
    agora = agora_utc()
    limite = agora - timedelta(minutes=K.INTERVALO_DO_ULTIMO_USO_MIN)
    with db.engine.begin() as conexao:
        conexao.execute(
            text(
                "UPDATE app_aparelhos SET ultimo_uso_em = :agora "
                "WHERE id = :id AND ultimo_uso_em < :limite"
            ),
            {"agora": agora, "id": aparelho_id, "limite": limite},
        )
