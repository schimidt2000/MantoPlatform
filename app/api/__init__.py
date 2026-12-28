"""Camada de API JSON (`/api/*`) — Fundação da migração para SPA (feature 144).

Blueprint único com prefixo `/api`; os módulos de rotas (`auth`, `dashboard`) são
importados por efeito colateral no final para registrar suas rotas neste blueprint.
"""

from flask import Blueprint

api_bp = Blueprint("api", __name__, url_prefix="/api")

# Importa os módulos de rotas para registrá-los no blueprint (ordem após a criação do bp).
from app.api import auth as _auth  # noqa: E402,F401
from app.api import dashboard as _dashboard  # noqa: E402,F401
from app.api import agenda as _agenda  # noqa: E402,F401
from app.api import agenda_write as _agenda_write  # noqa: E402,F401
from app.api import talents_read as _talents_read  # noqa: E402,F401
from app.api import talents_write as _talents_write  # noqa: E402,F401
from app.api import figurino_read as _figurino_read  # noqa: E402,F401
from app.api import figurino_write as _figurino_write  # noqa: E402,F401
from app.api import financeiro_read as _financeiro_read  # noqa: E402,F401
from app.api import financeiro_write as _financeiro_write  # noqa: E402,F401
from app.api import catalogo_read as _catalogo_read  # noqa: E402,F401
from app.api import cadastro_write as _cadastro_write  # noqa: E402,F401
from app.api import formularios_write as _formularios_write  # noqa: E402,F401
from app.api import feedback_write as _feedback_write  # noqa: E402,F401
from app.api import clientes_read as _clientes_read  # noqa: E402,F401
from app.api import clientes_write as _clientes_write  # noqa: E402,F401
from app.api import clientes_base_read as _clientes_base_read  # noqa: E402,F401
from app.api import clientes_base_write as _clientes_base_write  # noqa: E402,F401
from app.api import rh_read as _rh_read  # noqa: E402,F401
from app.api import rh_write as _rh_write  # noqa: E402,F401
from app.api import ponto_read as _ponto_read  # noqa: E402,F401
from app.api import ponto_write as _ponto_write  # noqa: E402,F401
from app.api import admin_users_read as _admin_users_read  # noqa: E402,F401
from app.api import admin_users_write as _admin_users_write  # noqa: E402,F401
from app.api import admin_config_read as _admin_config_read  # noqa: E402,F401
from app.api import admin_config_write as _admin_config_write  # noqa: E402,F401
from app.api import admin_catalogo_read as _admin_catalogo_read  # noqa: E402,F401
from app.api import admin_catalogo_write as _admin_catalogo_write  # noqa: E402,F401
from app.api import admin_catalogo_conferencia_read as _admin_catalogo_conferencia_read  # noqa: E402,F401
from app.api import admin_catalogo_conferencia_write as _admin_catalogo_conferencia_write  # noqa: E402,F401
from app.api import revisao_read as _revisao_read  # noqa: E402,F401
from app.api import revisao_write as _revisao_write  # noqa: E402,F401
from app.api import educamanto_read as _educamanto_read  # noqa: E402,F401
from app.api import educamanto_write as _educamanto_write  # noqa: E402,F401
from app.api import portal_auth as _portal_auth  # noqa: E402,F401
from app.api import portal_agenda as _portal_agenda  # noqa: E402,F401
from app.api import portal_figurino as _portal_figurino  # noqa: E402,F401
from app.api import portal_profile as _portal_profile  # noqa: E402,F401
from app.api import portal_ratings as _portal_ratings  # noqa: E402,F401
from app.api import gastos_read as _gastos_read  # noqa: E402,F401
from app.api import gastos_write as _gastos_write  # noqa: E402,F401
from app.api import orcamento_read as _orcamento_read  # noqa: E402,F401
from app.api import orcamento_write as _orcamento_write  # noqa: E402,F401
from app.api import cartao_read as _cartao_read  # noqa: E402,F401
from app.api import link_cartao_write as _link_cartao_write  # noqa: E402,F401
from app.api import notificacoes_read as _notificacoes_read  # noqa: E402,F401
from app.api import notificacoes_write as _notificacoes_write  # noqa: E402,F401
from app.api import ratings_read as _ratings_read  # noqa: E402,F401
from app.api import ratings_write as _ratings_write  # noqa: E402,F401
from app.api import formularios_admin_read as _formularios_admin_read  # noqa: E402,F401
from app.api import formularios_admin_write as _formularios_admin_write  # noqa: E402,F401
from app.api import maps_read as _maps_read  # noqa: E402,F401
from app.api import impressoes3d_read as _impressoes3d_read  # noqa: E402,F401
from app.api import impressoes3d_write as _impressoes3d_write  # noqa: E402,F401
from app.api import nfc_read as _nfc_read  # noqa: E402,F401
from app.api import nfc_write as _nfc_write  # noqa: E402,F401
from app.api import marketing_read as _marketing_read  # noqa: E402,F401
from app.api import marketing_write as _marketing_write  # noqa: E402,F401
from app.api import marketing_comando_read as _marketing_comando_read  # noqa: E402,F401
from app.api import marketing_comando_write as _marketing_comando_write  # noqa: E402,F401
from app.api import virtuais_public as _virtuais_public  # noqa: E402,F401
from app.api import virtuais_read as _virtuais_read  # noqa: E402,F401
from app.api import virtuais_write as _virtuais_write  # noqa: E402,F401
from app.api import virtuais_webhook as _virtuais_webhook  # noqa: E402,F401
from app.api import clicksign_webhook as _clicksign_webhook  # noqa: E402,F401
from app.api import contratos_read as _contratos_read  # noqa: E402,F401
from app.api import contratos_write as _contratos_write  # noqa: E402,F401
from app.api import audit_agent as _audit_agent  # noqa: E402,F401
from app.api import marketing_agent as _marketing_agent  # noqa: E402,F401
from app.api import figurino_producao_read as _figurino_producao_read  # noqa: E402,F401
from app.api import figurino_producao_write as _figurino_producao_write  # noqa: E402,F401
from app.api import pix_read as _pix_read  # noqa: E402,F401
from app.api import pix_write as _pix_write  # noqa: E402,F401
from app.api import whatsapp_webhook as _whatsapp_webhook  # noqa: E402,F401
from app.api import conversas_read as _conversas_read  # noqa: E402,F401
from app.api import conversas_write as _conversas_write  # noqa: E402,F401
from app.api import conversas_equipe_write as _conversas_equipe_write  # noqa: E402,F401
from app.api import instagram_webhook as _instagram_webhook  # noqa: E402,F401
from app.api import push as _push  # noqa: E402,F401
from app.api import conversas_costura as _conversas_costura  # noqa: E402,F401
from app.api import conversas_funil as _conversas_funil  # noqa: E402,F401
from app.api import conversas_venda as _conversas_venda  # noqa: E402,F401
from app.api import origem_public as _origem_public  # noqa: E402,F401
from app.api import hora_extra_read as _hora_extra_read  # noqa: E402,F401
from app.api import hora_extra_write as _hora_extra_write  # noqa: E402,F401
from app.api import agenda_aviso_grupo as _agenda_aviso_grupo  # noqa: E402,F401
from app.api import creditos_read as _creditos_read  # noqa: E402,F401
from app.api import creditos_write as _creditos_write  # noqa: E402,F401
from app.api import cobrancas_material_read as _cobrancas_material_read  # noqa: E402,F401
from app.api import cobrancas_material_write as _cobrancas_material_write  # noqa: E402,F401
from app.api import portal_cobrancas as _portal_cobrancas  # noqa: E402,F401
from app.api import busca_read as _busca_read  # noqa: E402,F401
from app.api import valores_fechados as _valores_fechados  # noqa: E402,F401
