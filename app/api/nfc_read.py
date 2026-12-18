"""Endpoints de LEITURA das Tags NFC (feature 255) e das entregas anexadas a elas (feature 261).

Dois mundos no mesmo arquivo, de propósito separados pelo gate:

- `GET /api/nfc/<code>` e `GET /api/nfc/<code>/entregas/<id>/media` são **públicos** (sem login,
  padrão `catalogo_read.py`): é o que a página `/nfc/<code>` da vitrine consome quando a cliente
  encosta o celular na luminária. A resolução tem SEMPRE o mesmo shape — código inexistente é
  indistinguível de tag desativada; a mídia responde 404 idêntico para código errado, tag
  desativada e entrega inexistente/inativa — nada aqui pode confirmar existência.
- `GET /api/3d/nfc` é a lista de gestão do ERP. Gate: `ARTISTA_3D`, `MARKETING` ou `SUPERADMIN`
  (`require_nfc_access`, feature 389 — antes era o `require_3d_access` da feature 200; o Marketing
  grava os vídeos, tira as fotos e muda as campanhas, e entrou em toda a área das tags).
- `GET /api/nfc/<code>/fotos` e `GET /api/nfc/<code>/fotos/<id>` (feature 389) são **públicos**: a
  galeria da festa e o download de cada foto, repassado do Drive em fluxo, sem gravar em disco.
- `GET /api/3d/nfc/<tag_id>/entregas/<id>/media` (feature 265) é o espelho ADMIN da mídia:
  mesmo gate da lista, serve inclusive tag desativada e NUNCA toca `access_count` — é como a
  equipe revisa um vídeo sem inflar a métrica de acessos das clientes.
"""

import os
from typing import Any
from urllib.parse import quote

from flask import Response, jsonify, send_file, stream_with_context
from flask_login import current_user

from app import limiter
from app.api import api_bp
from app.api.agenda_read import client_of_event
from app.api_utils import api_login_required, json_error
from app.constants import MANTO_INSTAGRAM_URL, MANTO_SPOTIFY_URL, RoleName
from app.impressoes3d import fotos_drive_ops, nfc_ops, nfc_recados_ops
from app.models import NfcTag, NfcTagDelivery

#: Quem cuida das tags NFC (feature 389): o Artista 3D, o Marketing e o Superadmin. É mais largo que o
#: módulo 3D (`has_3d_access`): fila de impressão e acervo seguem só com o Artista 3D.
_PAPEIS_NFC = {RoleName.ARTISTA_3D, RoleName.MARKETING, RoleName.SUPERADMIN}


def has_nfc_access(user: Any) -> bool:
    """True se o usuário pode ver e gerir as tags NFC da luminária."""
    return any(r.name.upper() in _PAPEIS_NFC for r in user.roles)


def require_nfc_access() -> Any:
    """Devolve a resposta 403 quando o usuário não cuida das tags NFC, ou `None`."""
    if not has_nfc_access(current_user):
        return json_error("Sem permissão", 403)
    return None


@api_bp.route("/nfc/<code>")
def api_nfc_resolve(code: str) -> Any:
    """Resolve o código de uma tag NFC — público, sem login, sempre 200.

    Todo o conteúdo da página pública nasce aqui (até o link do Instagram): a URL gravada na
    tag física é imutável, então o servidor é quem evolui o que ela mostra. `campaign` é o
    gancho para o sistema futuro de campanhas — hoje sempre `null`. `deliveries` (feature 261)
    é a lista de vídeo/foto/link anexados — hoje só vídeo, no máximo um.
    """
    payload = nfc_ops.resolve_code(code)
    # Os três links e o vídeo de abertura viajam TAMBÉM no payload vazio (código inexistente, tag
    # desativada): o menu genérico precisa dos dois botões externos, e qualquer diferença entre os
    # payloads viraria um oráculo de quais códigos existem (SC-006 da feature 255).
    payload["instagram_url"] = MANTO_INSTAGRAM_URL
    payload["spotify_url"] = MANTO_SPOTIFY_URL
    payload["intro_video_url"] = nfc_ops.url_publica_da_abertura()
    payload["aceita_recado"] = True
    return jsonify(payload)


@api_bp.route("/nfc/abertura/video")
@limiter.limit("120 per minute")
def api_nfc_abertura_video() -> Any:
    """Serve o vídeo de abertura da página da tag — PÚBLICO, sem login (feature 297).

    Um arquivo só, o mesmo para todas as luminárias. Não conflita com `GET /api/nfc/<code>`: são
    três segmentos contra dois. O `?v=` que a página manda é ignorado aqui — ele existe só para
    furar o cache do navegador quando o dono troca o arquivo, que tem nome fixo.

    `max_age` curto de propósito: o arquivo é sobrescrito no lugar, então cache longo mostraria a
    abertura antiga por um dia inteiro.
    """
    caminho = nfc_ops.abertura_path()
    if not caminho:
        return json_error("Arquivo não encontrado", 404)
    return send_file(caminho, mimetype="video/mp4", conditional=True, max_age=3600)


@api_bp.route("/3d/nfc/moldura")
@api_login_required
def api_3d_nfc_moldura() -> Any:
    """Serve a moldura PNG para a PRÉVIA no ERP (feature 297). Gate ARTISTA_3D/MARKETING/SUPERADMIN."""
    denied = require_nfc_access()
    if denied:
        return denied
    caminho = nfc_ops.moldura_path()
    if not caminho:
        return json_error("Arquivo não encontrado", 404)
    return send_file(caminho, mimetype="image/png", conditional=True, max_age=300)


@api_bp.route("/nfc/<code>/entregas/<int:delivery_id>/media")
@limiter.limit("120 per minute")
def api_nfc_delivery_media(code: str, delivery_id: int) -> Any:
    """Serve o arquivo de uma entrega — público, revalidado a cada requisição (feature 261).

    Espelha `GET /api/virtuais/pedidos/<token>/video` (feature 205): o arquivo mora fora de
    `UPLOAD_FOLDER`, então este endpoint é o ÚNICO caminho até ele. Código errado, tag inativa,
    entrega de outra tag e entrega inativa devolvem o MESMO 404 genérico — nenhum deles pode
    revelar mais que o outro (mesmo espírito do SC-006 de `resolve_code`). `conditional=True` dá
    suporte a `Range`, essencial para o vídeo tocar no celular sem baixar tudo de uma vez.
    """
    clean_code = (code or "").strip().upper()
    tag = NfcTag.query.filter_by(code=clean_code).first() if clean_code else None
    if tag is None or not tag.is_active:
        return json_error("Arquivo não encontrado", 404)

    # `entrega_pronta` (feature 297) inclui a checagem de `is_active` e acrescenta a de conversão:
    # entrega em fila ou que falhou responde o MESMO 404 genérico de sempre, e não um vídeo pela
    # metade.
    delivery = next(
        (d for d in tag.deliveries if d.id == delivery_id and nfc_ops.entrega_pronta(d)), None
    )
    if delivery is None:
        return json_error("Arquivo não encontrado", 404)

    caminho = nfc_ops.delivery_media_path(delivery)
    if not caminho or not os.path.exists(caminho):
        return json_error("Arquivo não encontrado", 404)

    # `max_age`: sem ele o Flask manda `no-cache` e cada revisita rebaixa o vídeo inteiro pelo
    # Python, segurando uma thread do gunicorn a cada vez. Trocar o vídeo cria uma entrega nova
    # (id novo na URL), então cache velho não existe. O limite de taxa acima é folgado de
    # propósito: um player pede muitos `Range` ao arrastar a barra — 120/min nunca alcança gente
    # de verdade, só script martelando.
    return send_file(
        caminho,
        mimetype=nfc_ops.delivery_mime_type(delivery),
        conditional=True,
        max_age=86400,
    )


@api_bp.route("/nfc/<code>/fotos")
@limiter.limit("60 per minute")
def api_nfc_fotos(code: str) -> Any:
    """Galeria das fotos da festa (feature 389) — pública, sem login.

    Código errado, tag desativada, tag sem pasta e pasta que falhou no Drive devolvem o MESMO
    `{"fotos": []}` com 200: a página só esconde o botão, e nada aqui confirma que um código existe.
    """
    return jsonify({"fotos": nfc_ops.fotos_publicas(code)})


@api_bp.route("/nfc/<code>/fotos/<file_id>")
@limiter.limit("300 per hour")
def api_nfc_foto_download(code: str, file_id: str) -> Any:
    """Baixa uma foto da festa, repassada do Drive em fluxo (feature 389) — pública, sem login.

    Só sai uma foto que está na pasta DESTA tag ativa; qualquer outra coisa (código errado, tag
    desativada, id de fora da pasta, arquivo acima do teto, Drive falhando) é o mesmo 404 genérico.
    Os bytes passam em pedaços e nunca tocam o disco. Mesmo domínio da página é o que deixa o
    celular salvar sem abrir a tela do Google (research R2).
    """
    foto = nfc_ops.foto_para_download(code, file_id)
    if foto is None:
        return json_error("Arquivo não encontrado", 404)
    try:
        pedacos, tamanho = fotos_drive_ops.abrir_download(foto)
    except (fotos_drive_ops.PastaInacessivel, fotos_drive_ops.DriveIndisponivel):
        return json_error("Arquivo não encontrado", 404)
    cabecalhos = {
        "Content-Disposition": f"attachment; filename*=UTF-8''{quote(foto.name)}",
        "Cache-Control": "private, max-age=3600",
    }
    if tamanho is not None:
        cabecalhos["Content-Length"] = str(tamanho)
    return Response(stream_with_context(pedacos), mimetype=foto.mime_type, headers=cabecalhos)


@api_bp.route("/3d/nfc/<int:tag_id>/entregas/<int:delivery_id>/media")
@api_login_required
def api_3d_nfc_delivery_media(tag_id: int, delivery_id: int) -> Any:
    """Serve o arquivo de uma entrega para REVISÃO no ERP — nunca toca `access_count` (265).

    Existe porque revisar pelo link público (`/nfc/<code>`) incrementava a métrica de acesso
    das clientes (o contador mora em `resolve_code`, que a página pública sempre chama).
    Diferenças do endpoint público: gate ARTISTA_3D/MARKETING/SUPERADMIN, busca por `tag_id` (não por
    código) e serve MESMO com a tag desativada — tag inativa com vídeo continua auditável por
    dentro. `max_age`/`conditional` pelo mesmo motivo do público: substituir o vídeo cria uma
    entrega nova (URL nova), então cache velho não existe, e `Range` deixa arrastar a barra.
    """
    denied = require_nfc_access()
    if denied:
        return denied

    delivery = NfcTagDelivery.query.filter_by(id=delivery_id, tag_id=tag_id).first()
    if delivery is None:
        return json_error("Entrega não encontrada", 404)

    caminho = nfc_ops.delivery_media_path(delivery)
    if not caminho or not os.path.exists(caminho):
        return json_error("Arquivo não encontrado", 404)

    return send_file(
        caminho,
        mimetype=nfc_ops.delivery_mime_type(delivery),
        conditional=True,
        max_age=86400,
    )


def _serialize_admin_tag(tag: NfcTag, contagens: dict[int, dict[str, int]] | None = None) -> dict[str, Any]:
    """Linha da lista do ERP: payload do ops + nome da cliente resolvido.

    Precedência: cliente DIRETA da tag (campanha/brinde sem show) → contratante do evento.
    O `client_name` entra AQUI (e não em `nfc_ops.serialize_tag`) porque `client_of_event`
    mora na camada de API — ops não importa de `app.api`. `client_direct` diz à UI se o nome
    veio do vínculo direto (editável na tag) ou de carona do evento.
    """
    entry = nfc_ops.serialize_tag(tag)
    if tag.client is not None:
        entry["client_name"] = tag.client.name
        entry["client_direct"] = True
    else:
        client_name, _phone = client_of_event(tag.event) if tag.event else (None, None)
        entry["client_name"] = client_name
        entry["client_direct"] = False
    # Feature 297: o selo de recados no card. As contagens chegam prontas de UMA consulta agregada
    # feita pela listagem — sem isso seriam 35 consultas para desenhar uma tela.
    numeros = (contagens or {}).get(tag.id) or {"total": 0, "nao_lidos": 0}
    entry["messages_count"] = numeros["total"]
    entry["messages_unread"] = numeros["nao_lidos"]
    return entry


@api_bp.route("/3d/nfc")
@api_login_required
def api_3d_nfc_list() -> Any:
    """Lista de tags NFC para a tela de gestão (`/3d/tags`), ordenada por item + nº."""
    denied = require_nfc_access()
    if denied:
        return denied
    contagens = nfc_recados_ops.contagens_por_tag()
    return jsonify(
        {"tags": [_serialize_admin_tag(t, contagens) for t in nfc_ops.list_tags()]}
    )


@api_bp.route("/3d/nfc/<int:tag_id>/recados")
@api_login_required
def api_3d_nfc_recados(tag_id: int) -> Any:
    """Recados que as clientes escreveram na página desta tag (feature 297).

    Conteúdo privado de quem recebeu a luminária: gate ARTISTA_3D/MARKETING/SUPERADMIN, os mesmos papéis que
    o sino avisa.
    """
    denied = require_nfc_access()
    if denied:
        return denied
    tag = NfcTag.query.get(tag_id)
    if tag is None:
        return json_error("Tag NFC não encontrada", 404)
    recados = nfc_recados_ops.listar_recados(tag_id)
    return jsonify(
        {
            "items": [nfc_recados_ops.serializar(r) for r in recados],
            "unread_count": sum(1 for r in recados if r.read_at is None),
        }
    )
