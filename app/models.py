import logging

from flask_login import UserMixin

logger = logging.getLogger(__name__)
import re as _re
from datetime import datetime, time

from werkzeug.security import check_password_hash, generate_password_hash

from . import db, login_manager
from .constants import (
    FIGURINO_ANEXO_FOTO,
    FIGURINO_KIND_COMPRA,
    FIGURINO_KIND_MANUTENCAO,
    FIGURINO_KIND_PRODUCAO,
    FIGURINO_PROD_ABERTOS,
    FIGURINO_PROD_SOLICITADO,
    FIGURINO_SEV_IMPEDE,
    GIFT_3D_STATUS_PENDENTE,
    SITUACAO_CANCELADO,
    SITUACAO_EXCLUSAO_SOLICITADA,
    SITUACAO_SUMIU_DO_GOOGLE,
    VIRTUAL_CAMPAIGN_STATUS_PUBLICADA,
    VIRTUAL_CAMPAIGN_STATUS_RASCUNHO,
    VIRTUAL_ORDER_STATUS_RESERVADO,
    VIRTUAL_PRODUCTION_STATUS_PENDENTE,
    VIRTUAL_REFUND_STATUS_PENDENTE,
    VIRTUAL_SLOT_STATUS_LIVRE,
    VIRTUAL_SLOT_STATUS_TRAVADO,
    RoleName,
    now_sp,
)

user_roles = db.Table(
    "user_roles",
    db.Column("user_id", db.Integer, db.ForeignKey("users.id"), primary_key=True),
    db.Column("role_id", db.Integer, db.ForeignKey("roles.id"), primary_key=True),
)

role_permissions = db.Table(
    "role_permissions",
    db.Column("role_id", db.Integer, db.ForeignKey("roles.id"), primary_key=True),
    db.Column("permission_id", db.Integer, db.ForeignKey("permissions.id"), primary_key=True),
)

class Role(db.Model):
    __tablename__ = "roles"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), unique=True, nullable=False)

    permissions = db.relationship(
        "Permission",
        secondary=role_permissions,
        backref=db.backref("roles", lazy="dynamic"),
        lazy="joined",
    )

class Permission(db.Model):
    __tablename__ = "permissions"
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(120), unique=True, nullable=False)  # ex: "user.manage"


class User(db.Model, UserMixin):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    # email/senha são nulos para pessoas "apenas pagamento" (has_access=False)
    email = db.Column(db.String(120), unique=True, nullable=True)
    name = db.Column(db.String(120), nullable=False)
    password_hash = db.Column(db.String(255), nullable=True)
    has_access = db.Column(db.Boolean, nullable=False, default=True, server_default="1")
    is_active = db.Column(db.Boolean, default=True)
    must_change_password = db.Column(db.Boolean, default=True)
    birth_date = db.Column(db.Date, nullable=True)
    profile_photo = db.Column(db.String(255), nullable=True)
    receives_commission = db.Column(db.Boolean, nullable=False, default=True, server_default="1")
    pix_key = db.Column(db.String(120), nullable=True)
    pix_key_type = db.Column(db.String(30), nullable=True)

    # ── RH (feature 363) ─────────────────────────────────────────────────────
    # A ficha de artista da MESMA pessoa: quem é da equipe e também trabalha em evento. É o que
    # permite conferir a escala na batida do ponto no evento. `unique` = uma ficha por pessoa (vários
    # NULL não colidem no Postgres). Sem backref em `Talent`: excluir a ficha só anula a ligação,
    # pelo `ON DELETE SET NULL` do banco.
    talent_id = db.Column(
        db.Integer, db.ForeignKey("talents.id", ondelete="SET NULL"), nullable=True, unique=True
    )
    # Data de início na empresa e dias de férias por ano completo. O controle de férias da pessoa só
    # existe com os dois preenchidos.
    admitido_em = db.Column(db.Date, nullable=True)
    ferias_dias_por_ano = db.Column(db.Integer, nullable=True)
    # Quando a pessoa leu o aviso de coleta da localização (hora de parede de SP).
    ponto_ciencia_em = db.Column(db.DateTime, nullable=True)
    # Feature 376: a pessoa quer os lembretes do ponto no celular. Só tem efeito com aparelho
    # registrado; desligar não remove o aparelho (quem atende as Conversas segue com os avisos de lá).
    ponto_lembretes = db.Column(db.Boolean, nullable=False, default=True, server_default="true")

    roles = db.relationship(
        "Role",
        secondary=user_roles,
        backref=db.backref("users", lazy="dynamic"),
        lazy="joined",
    )
    salary_histories = db.relationship(
        "SalaryHistory",
        backref=db.backref("user", lazy=True),
        lazy="dynamic",
        order_by="SalaryHistory.start_date.desc()",
    )

    def set_password(self, password: str):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        if not self.password_hash:
            return False
        return check_password_hash(self.password_hash, password)

    def has_permission(self, code: str) -> bool:
        # SUPERADMIN pode tudo
        if any(r.name == RoleName.SUPERADMIN for r in self.roles):
            return True

        # Caso contrário, verifica permissões normais
        return any(
            code == p.code
            for r in self.roles
            for p in r.permissions
        )


class Talent(db.Model):
    __tablename__ = "talents"
    __table_args__ = (
        db.Index("ix_talents_status", "status"),
    )

    id = db.Column(db.Integer, primary_key=True)

    # básicos
    full_name = db.Column(db.String(160), nullable=False)
    artistic_name = db.Column(db.String(160), nullable=True)

    phone = db.Column(db.String(30), nullable=True)
    email_contact = db.Column(db.String(160), nullable=True)

    # Confirmação do email do cadastro público (feature 219). O talento digita o email errado
    # (`hotmail.con`) e ninguém descobre até um convite voltar; aqui ele confirma logo após enviar
    # o formulário, com o cadastro **já gravado** — nada do que preencheu depende disso.
    email_verified_at = db.Column(db.DateTime, nullable=True)
    # Token do link de confirmação. Serve também de credencial da tela de sucesso para corrigir o
    # email e reenviar; é zerado ao confirmar, o que fecha os dois caminhos de uma vez.
    email_verify_token = db.Column(db.String(80), nullable=True, unique=True)
    email_verify_sent_at = db.Column(db.DateTime, nullable=True)

    birth_date = db.Column(db.Date, nullable=True)
    languages = db.Column(db.String(300), nullable=True)
    race = db.Column(db.String(60), nullable=True)

    # controle do fluxo A + C
    status = db.Column(db.String(20), default="pending", nullable=False)  # pending | active
    source = db.Column(db.String(30), default="google_form", nullable=False)
    source_row = db.Column(db.Integer, nullable=True)  # linha da planilha (auditoria)

    # tags/skills
    tags = db.Column(db.String(300), nullable=True)  # "talento,coordenador,cantor"
    skills = db.Column(db.Text, nullable=True)

    # infos gerais
    height_cm = db.Column(db.Integer, nullable=True)
    clothing_size_top = db.Column(db.String(20), nullable=True)
    clothing_size_bottom = db.Column(db.String(20), nullable=True)
    shoe_size = db.Column(db.String(10), nullable=True)

    # passaporte/visto: 'visa' = passaporte+visto EUA | 'passport' = só passaporte | 'none' = nenhum | None = não informado
    passport_status = db.Column(db.String(20), nullable=True)
    passport_visa_text = db.Column(db.String(120), nullable=True)  # resposta bruta do formulário (mantido para histórico)
    has_visa = db.Column(db.Boolean, nullable=True)  # deprecated — usar passport_status

    # sensíveis (depois controlamos por permissão)
    rg = db.Column(db.String(30), nullable=True)
    # CPF é único, mas opcional: talentos estrangeiros não têm CPF (feature 092).
    # No Postgres, múltiplos NULL não violam UNIQUE — por isso estrangeiro grava cpf=None (nunca "").
    cpf = db.Column(db.String(20), unique=True, nullable=True)
    is_foreigner = db.Column(db.Boolean, default=False, nullable=False, server_default="0")
    pix_key = db.Column(db.String(120), nullable=True)
    pix_key_secondary = db.Column(db.String(120), nullable=True)

    # fotos / arquivos (links do Drive ou caminhos locais)
    photo_face_path = db.Column(db.String(300), nullable=True)
    photo_full_path = db.Column(db.String(300), nullable=True)

    cnh_file_path = db.Column(db.String(300), nullable=True)
    cnh_expiration = db.Column(db.Date, nullable=True)

    # carro
    car_model = db.Column(db.String(80), nullable=True)
    car_brand = db.Column(db.String(80), nullable=True)
    car_year = db.Column(db.String(10), nullable=True)
    car_plate = db.Column(db.String(20), nullable=True)

    # campos extras do forms
    gender = db.Column(db.String(30), nullable=True)
    doc_photo_path = db.Column(db.String(300), nullable=True)
    pix_key_type = db.Column(db.String(60), nullable=True)
    worked_before = db.Column(db.Boolean, nullable=True)
    how_found_us = db.Column(db.String(300), nullable=True)

    # anotações internas + nível de alerta (uso interno; nunca exibir no portal do talento)
    notes = db.Column(db.Text, nullable=True)
    warning_level = db.Column(db.String(20), nullable=True)  # None/"" | leve | moderado | grave

    # portal do talento
    password_hash = db.Column(db.String(255), nullable=True)
    must_change_password = db.Column(db.Boolean, default=True, nullable=True)
    password_reset_token = db.Column(db.String(100), nullable=True, unique=True)
    password_reset_expires = db.Column(db.DateTime, nullable=True)
    terms_accepted_at = db.Column(db.DateTime, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    media_items = db.relationship("TalentMedia", back_populates="talent",
                                  cascade="all, delete-orphan", lazy=True,
                                  order_by="TalentMedia.created_at")

    def set_password(self, password: str):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        if not self.password_hash:
            return False
        return check_password_hash(self.password_hash, password)

    @property
    def phone_digits(self) -> str:
        """Retorna só os dígitos do telefone (para link WhatsApp)."""
        return _re.sub(r"\D", "", self.phone or "")

    @property
    def whatsapp_number(self) -> str:
        """Número para links wa.me: dígitos **com** código de país, sem o ``+``.

        A partir da feature 092 os telefones são gravados com DDI (ex.: ``+55 ...``), então os dígitos já
        incluem o código do país. Para registros antigos/editados que ainda venham só com DDD (sem ``+`` e
        com até 11 dígitos), assume Brasil (prefixa ``55``) — assim o link não fica sem país.
        """
        digits = self.phone_digits
        if not digits:
            return ""
        if not (self.phone or "").strip().startswith("+") and len(digits) <= 11:
            return "55" + digits
        return digits


class CalendarEvent(db.Model):
    __tablename__ = "calendar_events"
    __table_args__ = (
        db.Index("ix_calendar_events_start_at",  "start_at"),
        db.Index("ix_calendar_events_seller_id", "seller_id"),
        # Feature 303: declarado aqui e na migration a7c3e91f4d28, para um autogenerate futuro não
        # propor o drop do índice parcial.
        db.Index(
            "ix_calendar_events_google_missing_since", "google_missing_since",
            postgresql_where=db.text("google_missing_since IS NOT NULL"),
            sqlite_where=db.text("google_missing_since IS NOT NULL"),
        ),
    )

    id = db.Column(db.Integer, primary_key=True)
    google_event_id = db.Column(db.String(128), unique=True, nullable=False)
    # Link direto do evento no site do Google Calendar (feature 117) — vem pronto em todo
    # payload da API ("htmlLink"), capturado na sincronização; usado só pelo botão
    # "Editar no Google Agenda" (nenhuma escrita do Manto pro Google).
    google_html_link = db.Column(db.String(500), nullable=True)
    # 500 e não 200 (feature 254): o título lista o elenco inteiro por prática da casa, e o
    # estouro do varchar matava a criação DEPOIS do insert no Google (órfão lá, 500 aqui).
    title = db.Column(db.String(500), nullable=False)
    description = db.Column(db.Text, nullable=True)
    location = db.Column(db.String(500), nullable=True)
    start_at = db.Column(db.DateTime, nullable=True)
    end_at = db.Column(db.DateTime, nullable=True)
    event_type = db.Column(db.String(30), nullable=True)  # 'SHOW', 'CORP', 'R&I', 'ENSAIO', etc.
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # financeiro
    sale_value = db.Column(db.Numeric(12, 2), nullable=True)
    # valor antes do desconto (preço cheio); desconto = sale_value_gross - sale_value
    sale_value_gross = db.Column(db.Numeric(12, 2), nullable=True)
    sale_date = db.Column(db.Date, nullable=True)  # data em que a venda foi fechada
    with_invoice = db.Column(db.Boolean, default=False, nullable=False)  # exige nota fiscal ("Emitir Nota")
    # Cortesia/permuta: venda tratada como 0 e cachê dos talentos vira "Custo de Marketing"
    is_cortesia_permuta = db.Column(db.Boolean, default=False, nullable=False, server_default="0")
    seller_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    commission_rate = db.Column(db.Float, nullable=True)  # null = usa SiteSetting.default_commission_rate

    # cliente associado (feature 094) — opcional; eventos passados podem ficar sem cliente.
    client_id = db.Column(db.Integer, db.ForeignKey("clients.id"), nullable=True, index=True)

    # Confirmação do evento (feature 116): registro simples de quem confirmou e quando —
    # independente da mensagem de WhatsApp copiada pelo botão "Confirmar dados do evento".
    confirmed_at = db.Column(db.DateTime, nullable=True)
    confirmed_by_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)

    # Link público de avaliação da cliente (feature 130): token aleatório, gerado só na
    # primeira vez que alguém pede o link — nunca o id sequencial, para não ser adivinhável.
    feedback_token = db.Column(db.String(43), unique=True, nullable=True)

    # Cancelamento (features 224 e 306). Evento que já tem venda, pagamento, contrato ou elenco
    # escalado não é apagado: vira cancelado. Sai da agenda e das métricas do evento, mas o
    # registro fica: é a ele que a devolução se refere, e o retido (pago − devolvido) entra na
    # DRE e no Comercial pelo mês do cancelamento (`cancel_ops.resumo_cancelado`). Excluir de
    # verdade continua valendo para evento vazio (criado por engano).
    cancelled_at = db.Column(db.DateTime, nullable=True)
    cancelled_by_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    cancellation_reason = db.Column(db.Text, nullable=True)

    # Solicitação de exclusão (feature 224): o Comercial pede, o Superadmin decide. Os três
    # campos são zerados quando a solicitação é recusada.
    deletion_requested_at = db.Column(db.DateTime, nullable=True)
    deletion_requested_by_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    deletion_request_reason = db.Column(db.Text, nullable=True)
    # Feature 315: o pedido de cancelamento grava também o alcance numa venda de vários dias
    # (`ALCANCE_TODOS` | `ALCANCE_SO_ESTE_DIA`, o vocabulário do cancelar da 306; nulo = pedido de
    # antes do deploy ou pelo caminho velho, lido como "todos") e a devolução combinada com a
    # cliente (JSON em texto, `solicitacao_ops`). Só `solicitacao_ops` escreve as cinco colunas, e
    # sempre por `UPDATE` condicional — dois pedidos ao mesmo tempo não se sobrescrevem.
    deletion_request_scope = db.Column(db.String(16), nullable=True)
    deletion_request_refund = db.Column(db.Text, nullable=True)

    # Marca "Sumiu do Google Agenda" (feature 303): quando o sync percebeu que o evento não está
    # mais no Google e o manteve porque tem dinheiro preso. Horário de parede de São Paulo, sem
    # fuso (`now_sp()`), como `cancelled_at`; NULL = não marcado. Só `sumico_ops.marcar` e
    # `sumico_ops.desmarcar` escrevem aqui. Não reusa `deletion_requested_*`: o Comercial
    # sobrescreveria a marca ao pedir exclusão, e o "Recusar" a zeraria.
    google_missing_since = db.Column(db.DateTime, nullable=True)

    # ensaios / origem
    parent_event_id = db.Column(db.Integer, db.ForeignKey("calendar_events.id"), nullable=True)
    needs_rehearsal = db.Column(db.Boolean, default=False, nullable=False)
    source = db.Column(db.String(20), nullable=False, default="google_calendar", server_default="google_calendar")
    # source: 'google_calendar' | 'platform'

    # agrupamento comercial: evento satélite aponta para o evento principal do grupo.
    # Distinto de parent_event_id (vínculo de Ensaios) — não reutilizar.
    group_leader_id = db.Column(db.Integer, db.ForeignKey("calendar_events.id"), nullable=True)
    # nome do grupo comercial, preenchido apenas no evento principal (feature 055).
    group_name = db.Column(db.String(200), nullable=True)

    # logística
    makeup_time = db.Column(db.String(5), nullable=True)       # "HH:MM"
    makeup_location = db.Column(db.String(200), nullable=True) # "manto" | "local" | endereço livre
    departure_time = db.Column(db.String(5), nullable=True)    # "HH:MM"
    departure_location = db.Column(db.String(300), nullable=True)  # local de saída (padrão exibido: "Manto Produções")
    travel_time_minutes  = db.Column(db.Integer, nullable=True)   # cache da estimativa Google Maps
    travel_distance_km   = db.Column(db.Float,   nullable=True)   # km de ida (rota mais curta)
    is_outside_sp        = db.Column(db.Boolean, nullable=True)   # True=fora de SP | False=dentro | None=desconhecido

    # pagamento
    payment_method       = db.Column(db.String(30), nullable=True)   # 'avista'|'pix_parcelado'|'faturado'|'cartao'
    payment_installments = db.Column(db.Integer, nullable=True)       # parcelas (pix_parcelado)
    payment_due_date     = db.Column(db.Date, nullable=True)          # data de vencimento (faturado)
    transport_value      = db.Column(db.Numeric(12, 2), nullable=True)  # valor transporte separado (R$)
    acrescimo_value      = db.Column(db.Numeric(12, 2), nullable=True)  # acréscimo separado (R$)
    # Feature 338: a comissão do vendedor que entrou no preço pela calculadora EducaManto. Vai
    # inteira para o vendedor do evento (linha própria de comissão) e sai da base do responsável.
    # Campo de venda: só no principal (`group_ops.SATELLITE_FIELDS_CLEARED`).
    educamanto_seller_commission = db.Column(db.Numeric(12, 2), nullable=True)
    orcamento_history_id = db.Column(db.Integer, db.ForeignKey("orcamento_history.id"), nullable=True)
    # Feature 348 — de onde a venda veio. A conversa (do orçamento enviado por ela, ou da criação pela
    # conversa) e o contato de origem CONGELADO no momento da ligação (`conversas/origem_ops`): a
    # conversa é uma por telefone, e sem congelar a segunda festa da cliente herdaria o anúncio da
    # primeira. Nunca se liga pela ficha. A frente é escolhida na aba Comercial; nula = ninguém
    # escolheu e vale a sugestão pelo título (`calendar/frente_ops`, a única leitura).
    conversa_id = db.Column(
        db.Integer, db.ForeignKey("conversas.id", ondelete="SET NULL"), nullable=True, index=True
    )
    origem_contato_id = db.Column(
        db.Integer, db.ForeignKey("conversa_anuncios.id", ondelete="SET NULL"), nullable=True
    )
    frente = db.Column(db.String(16), db.ForeignKey("marketing_frentes.slug"), nullable=True)
    invoice_file         = db.Column(db.String(255), nullable=True)   # filename em uploads/invoices/
    invoice_due_date     = db.Column(db.Date, nullable=True)          # data prevista de emissão da NF (feature 065)
    # Dados da nota (feature 323): são da VENDA, não de cada nota — o cliente pede uma vez, por
    # WhatsApp, e a 069 já divide a venda em várias notas. Documento vazio = vale o do cliente.
    nota_tomador_doc     = db.Column(db.String(14), nullable=True)    # só dígitos: CNPJ (14) ou CPF (11)
    nota_iss_retido      = db.Column(db.Boolean, nullable=True)       # ISS retido pelo tomador
    # Feature 342: nulo em `nota_iss_retido` = ninguém informou (o formulário da cliente pode
    # preencher); o município vale com ou sem ISS retido — é onde o ISS do 17.10 é devido.
    nota_municipio       = db.Column(db.String(120), nullable=True)   # município do evento ("Cidade - UF")
    nota_email           = db.Column(db.String(200), nullable=True)   # para onde a nota é enviada; vazio = o do cadastro
    nota_referencia      = db.Column(db.String(120), nullable=True)   # AF, pedido de compra do cliente
    nota_observacoes     = db.Column(db.Text, nullable=True)          # o que o cliente pediu na discriminação

    roles = db.relationship("EventRole", backref="event", lazy=True, cascade="all, delete-orphan")
    installments = db.relationship(
        "EventInstallment", backref="event", lazy=True,
        cascade="all, delete-orphan", order_by="EventInstallment.due_date",
    )
    invoices = db.relationship(
        "EventInvoice", backref="event", lazy=True,
        cascade="all, delete-orphan", order_by="EventInvoice.issue_date",
    )
    observations = db.relationship("EventObservation", backref="event", lazy=True,
                                   cascade="all, delete-orphan",
                                   order_by="EventObservation.created_at")
    seller = db.relationship("User", lazy=True, foreign_keys=[seller_id])
    confirmer = db.relationship("User", lazy=True, foreign_keys=[confirmed_by_id])
    client = db.relationship("Client", back_populates="events", lazy=True, foreign_keys=[client_id])
    acrescimos = db.relationship(
        "EventAcrescimo", backref="event", lazy=True,
        cascade="all, delete-orphan", order_by="EventAcrescimo.id",
    )
    # Feature 100: múltiplos clientes por evento, cada um com um tipo de relação.
    event_clients = db.relationship(
        "EventClient", backref="event", lazy=True,
        cascade="all, delete-orphan", order_by="EventClient.id",
    )
    parent = db.relationship(
        "CalendarEvent",
        remote_side="CalendarEvent.id",
        backref=db.backref("ensaios", lazy=True, cascade="all, delete-orphan"),
        foreign_keys=[parent_event_id],
    )
    ensaio_materials = db.relationship(
        "EnsaioMaterial",
        back_populates="cal_event",
        lazy=True,
        cascade="all, delete-orphan",
        order_by="EnsaioMaterial.created_at.asc()",
    )
    group_leader = db.relationship(
        "CalendarEvent",
        remote_side="CalendarEvent.id",
        backref=db.backref("satellites", lazy=True),
        foreign_keys=[group_leader_id],
    )

    @property
    def is_educamanto(self) -> bool:
        """True se o evento é EducaManto (feature 109): título começa com "(EDU".

        Cobre "(EDU)" e "(EDUCAMANTO)", sem diferenciar maiúsculas. Equivalente SQL:
        ``CalendarEvent.title.ilike("(EDU%")``.
        """
        from app.constants import EDUCAMANTO_TITLE_PREFIX
        return bool(self.title) and self.title.upper().startswith(EDUCAMANTO_TITLE_PREFIX)

    @property
    def is_cancelled(self) -> bool:
        """True se o evento foi cancelado (feature 224) — o registro existe; só o retido conta.

        Cancelado não aparece em lista nenhuma do sistema — agenda (todas as visões), busca, Home,
        fichas, listas de escolha, filas e métricas (feature 312); vê-se na página de
        Cancelamentos, no card do período e na tela dele, que é só consulta. O dinheiro que a Manto
        reteve (pago − devolvido) entra na DRE, no Comercial e na comissão pelo mês do cancelamento
        (feature 306, `cancel_ops.resumo_cancelado`); a venda e o cachê do evento, não. Equivalente
        SQL: ``CalendarEvent.cancelled_at.isnot(None)``.
        """
        return self.cancelled_at is not None

    @property
    def has_pending_deletion_request(self) -> bool:
        """True se alguém pediu a exclusão e o Superadmin ainda não decidiu (feature 224)."""
        return self.deletion_requested_at is not None and self.cancelled_at is None

    @property
    def is_google_missing(self) -> bool:
        """True se o evento está marcado "Sumiu do Google Agenda" (feature 303).

        Marcado = marca preenchida E não cancelado: a marca nunca aparece em evento cancelado.
        Equivalente SQL: ``google_missing_since IS NOT NULL AND cancelled_at IS NULL`` — o
        predicado de consulta mora em ``sumico_ops.filtro_marcados()``; esta propriedade serve a
        objeto já carregado (situação, detalhe, portal).
        """
        return self.google_missing_since is not None and self.cancelled_at is None

    @property
    def situacao(self) -> str | None:
        """A situação única do evento (feature 303), com precedência resolvida aqui.

        cancelado > sumiu do Google > exclusão solicitada > ``None``. As telas leem este valor e
        nunca recombinam ``cancelled_at``, a marca e o pedido de exclusão.
        """
        if self.cancelled_at is not None:
            return SITUACAO_CANCELADO
        if self.google_missing_since is not None:
            return SITUACAO_SUMIU_DO_GOOGLE
        if self.deletion_requested_at is not None:
            return SITUACAO_EXCLUSAO_SOLICITADA
        return None

    @property
    def situacao_desde(self) -> datetime | None:
        """Desde quando vale a `situacao` (o carimbo do campo que a decidiu), ou ``None``."""
        if self.cancelled_at is not None:
            return self.cancelled_at
        if self.google_missing_since is not None:
            return self.google_missing_since
        return self.deletion_requested_at

    @property
    def is_satellite(self) -> bool:
        """True se este evento é satélite de um grupo (campos comerciais herdados do principal)."""
        return self.group_leader_id is not None

    @property
    def is_group_leader(self) -> bool:
        """True se este evento é principal de pelo menos um evento satélite."""
        return len(self.satellites) > 0

    @property
    def group_display_name(self) -> str:
        """Rótulo do grupo para exibição: o nome do grupo, ou o título do evento (fallback)."""
        return self.group_name or self.title


class FigurinoSheet(db.Model):
    __tablename__ = "figurino_sheets"

    id = db.Column(db.Integer, primary_key=True)
    character_name = db.Column(db.String(200), nullable=False)
    character_name_norm = db.Column(db.String(200), nullable=True)  # lowercase sem acentos

    # Quantos figurinos IGUAIS a Manto tem desta ficha (feature 235). Não confundir com o `qty`
    # de dentro de `pieces` — aquele é "2 luvas" DENTRO de um figurino; este é "temos 3 Gatunos".
    # 0 é válido: ficha de um figurino que ainda não foi produzido (ver `FigurinoProducao`).
    quantity = db.Column(db.Integer, nullable=False, default=1, server_default="1")

    # Native fields (created inside the platform)
    photo_filename = db.Column(db.String(300), nullable=True)
    pieces = db.Column(db.Text, nullable=True)       # JSON: ["Blazer azul", "Calça preta"]
    tags = db.Column(db.Text, nullable=True)         # JSON: ["anjo", "natal"] (feature 183)
    notes = db.Column(db.Text, nullable=True)
    updated_at = db.Column(db.DateTime, nullable=True)

    # Drive sync fields (kept for backward compat)
    drive_file_id = db.Column(db.String(200), nullable=True, unique=True)
    drive_url = db.Column(db.String(500), nullable=True)
    thumbnail_url = db.Column(db.String(500), nullable=True)
    last_synced_at = db.Column(db.DateTime, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    @property
    def pieces_list(self):
        """Returns list of dicts: [{"name": str, "qty": int}].
        Handles both legacy string format and current dict format."""
        import json as _json
        if not self.pieces:
            return []
        try:
            data = _json.loads(self.pieces)
            result = []
            for item in data:
                if isinstance(item, str):
                    result.append({"name": item, "qty": 1})
                elif isinstance(item, dict):
                    result.append({
                        "name": item.get("name", ""),
                        "qty": int(item.get("qty", 1) or 1),
                    })
            return result
        except Exception as exc:  # noqa: BLE001 — JSON de peças corrompido não pode quebrar a tela
            logger.warning("pieces JSON inválido na FigurinoSheet %s: %s", self.id, exc)
            return []

    @property
    def pieces_count(self):
        return len(self.pieces_list)

    @property
    def tags_list(self):
        """Returns list of tag strings (feature 183). Corrupted/empty JSON returns []."""
        import json as _json
        if not self.tags:
            return []
        try:
            data = _json.loads(self.tags)
            return [str(t) for t in data if str(t).strip()]
        except Exception as exc:  # noqa: BLE001 — JSON de tags corrompido não pode quebrar a tela
            logger.warning("tags JSON inválido na FigurinoSheet %s: %s", self.id, exc)
            return []

    @property
    def photo_url(self):
        if self.photo_filename:
            # Novo formato: URL completa (local ou S3)
            if self.photo_filename.startswith(("/", "http://", "https://")):
                return self.photo_filename
            # Legado: só o nome do arquivo
            return f"/uploads/figurino_photos/{self.photo_filename}"
        return self.thumbnail_url  # Drive sync fallback


class FigurinoMissingDismissal(db.Model):
    """Descarte de alerta de "personagem sem ficha" (feature 183).

    Guarda os `EventRole.id` cobertos pelo descarte no momento em que ele foi feito — um
    `EventRole` novo criado depois (id fora deste conjunto) faz o personagem reaparecer na
    lista de faltantes (ver `app/figurino/figurino_ops.py::list_sheets`).
    """

    __tablename__ = "figurino_missing_dismissals"
    __table_args__ = (
        db.Index("ix_figurino_missing_dismissals_norm", "character_name_norm"),
    )

    id = db.Column(db.Integer, primary_key=True)
    character_name_norm = db.Column(db.String(200), nullable=False)
    event_role_ids = db.Column(db.Text, nullable=False)  # JSON: [101, 102]
    dismissed_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    dismissed_by = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)

    dismisser = db.relationship("User", lazy=True, foreign_keys=[dismissed_by])


class EventRole(db.Model):
    __tablename__ = "event_roles"
    __table_args__ = (
        db.Index("ix_event_roles_event_id",  "event_id"),
        db.Index("ix_event_roles_talent_id", "talent_id"),
    )

    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(db.Integer, db.ForeignKey("calendar_events.id"), nullable=False)
    character_name = db.Column(db.String(120), nullable=False)
    role_type = db.Column(db.String(20), nullable=False, default="character", server_default="character")
    # role_type: 'character' (personagens do evento) | 'extra' (transporte, maquiador, etc.)
    talent_id = db.Column(db.Integer, db.ForeignKey("talents.id"), nullable=True)
    cache_value = db.Column(db.Numeric(10, 2), nullable=True)
    cache_cap   = db.Column(db.Numeric(10, 2), nullable=True)   # valor máximo pré-calculado (do orçamento)
    # Feature 239 — a conta do teto EM VALORES, como texto pronto ("Ator cara-limpa: base 2h
    # R$ 300 + noturno R$ 50 + fora-SP R$ 67 = R$ 417"). Gravada na criação quando o evento
    # nasce de um orçamento; NULL quando o papel foi criado à mão (sem orçamento vinculado).
    # Só o superadmin lê esse campo pela API (`_serialize_role`).
    cache_cap_note = db.Column(db.Text, nullable=True)
    travel_cache = db.Column(db.Numeric(10, 2), nullable=True)  # adicional fora de SP
    assigned_at = db.Column(db.DateTime, nullable=True)
    figurino_done_at = db.Column(db.DateTime, nullable=True)
    figurino_sheet_id = db.Column(db.Integer, db.ForeignKey("figurino_sheets.id"), nullable=True)
    payment_status = db.Column(db.String(20), nullable=False, default="nao_pago", server_default="nao_pago")
    invite_status = db.Column(db.String(20), nullable=True)
    # invite_status: None (não enviado) | 'pending' (enviado) | 'accepted' | 'rejected'

    # Lembrete de confirmação (feature 231): quando saiu o último e quantos já saíram para ESTE
    # convite. É o que segura o spam — a regra pede 3 dias de intervalo e para no segundo.
    invite_reminder_at = db.Column(db.DateTime, nullable=True)
    invite_reminder_count = db.Column(db.Integer, nullable=False, default=0, server_default="0")
    event_changed_at    = db.Column(db.DateTime, nullable=True)
    change_description  = db.Column(db.Text, nullable=True)
    # event_changed_at/change_description: set when event changes after acceptance; cleared on "Ciente"

    needs_makeup  = db.Column(db.Boolean, nullable=True)  # pré-preenchido do orçamento
    is_singer     = db.Column(db.Boolean, nullable=True)  # pré-preenchido do orçamento

    # Feature 239 — "carrinho": este integrante leva um veículo no evento fora de SP. Marcador
    # puro (True | NULL, como needs_makeup/is_singer): não guarda valor. O efeito é no TETO do
    # cachê (assign_role soma a parcela de UM veículo do orçamento); o que se paga continua
    # sendo um número só em `cache_value`.
    does_transport = db.Column(db.Boolean, nullable=True)

    # Feature 322 — o que o casting precisa saber para fechar a vaga sem abrir o orçamento.
    # `perfil_vendido`: o tipo que o orçamento vendeu, pronto para ler ("Cantor · show · com
    # maquiagem"); antes só existia dentro de `cache_cap_note`, que só o superadmin lê. NULL = vaga
    # sem orçamento. Vínculo e edição nunca o apagam.
    perfil_vendido = db.Column(db.String(200), nullable=True)
    # Marcadores puros (True | NULL, como `needs_makeup`): a vaga nasceu de uma regra do sistema
    # (coordenador/técnico garantidos, extras do orçamento, maquiador da 322) — e o talento ATUAL
    # entrou pelo formulário do evento, a ferramenta da comercial. O segundo acompanha o talento:
    # `assign_role` (card do casting) o desliga ao trocar ou tirar a pessoa.
    criada_pelo_sistema = db.Column(db.Boolean, nullable=True)
    escalado_pelo_comercial = db.Column(db.Boolean, nullable=True)

    # Dispensa de tarefa de casting obsoleta (feature 108): o cargo continua existindo (por
    # isso a sincronização com o Google Agenda não o recria) mas para de contar como pendente.
    dismissed_at = db.Column(db.DateTime, nullable=True)
    dismissed_by = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)

    # Feature 339 — teto autorizado pelo Superadmin, DA VAGA. Antes (238) o valor acima do cap só
    # valia enquanto estava gravado no `cache_value` da pessoa: tirar e pôr outro artista zerava o
    # cachê e o Casting não conseguia salvar de novo o que o dono tinha autorizado (evento 1423).
    # Fica fora do `cache_cap` porque o recálculo da troca de tipo e o vínculo de orçamento
    # reescrevem o cap — e não podem apagar uma autorização. Por NULL com valor = anterior à 339.
    teto_autorizado = db.Column(db.Numeric(10, 2), nullable=True)
    teto_autorizado_por = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    teto_autorizado_em = db.Column(db.DateTime, nullable=True)  # hora de parede de SP (now_sp)
    # Feature 339 — o título passou a pedir este personagem menos vezes e as vagas dele estavam todas
    # ocupadas: nenhuma sai sozinha, o Casting tira alguém da escala. Limpa quando título e vagas
    # voltam a bater (`titulo_ops.resolver_sobra`). Persistido porque a régua é "o que SAIU do
    # título", que só se vê no momento da troca.
    sobrando_desde = db.Column(db.DateTime, nullable=True)  # hora de parede de SP
    # Feature 383 — o que o item DA VAGA vale na Planilha depois que o cachê mudou com a vaga No banco
    # ou Paga: o que foi lançado. A falta vira `DiferencaDeCache`. NULL = o item vale o `cache_value`
    # (todo o histórico e toda vaga que nunca mudou depois do banco). Quem grava é só
    # `app/financeiro/diferenca_cache_ops.py`; custo, DRE e teto continuam lendo o `cache_value`.
    cache_lancado = db.Column(db.Numeric(10, 2), nullable=True)
    # Feature 401 — a vaga é paga por um valor fechado da pessoa, não pelo cachê dela. O `cache_value`
    # segue gravado (é a parte da divisão, que custo e DRE leem), mas só `valor_fechado_ops` o muda.
    valor_fechado_pessoa_id = db.Column(
        db.Integer, db.ForeignKey("valores_fechados_pessoas.id", ondelete="SET NULL"),
        nullable=True, index=True,
    )
    # O que o pacote fez para a pessoa estar aqui, e por isso o que desmarcar a casa desfaz:
    # 'criada' (vaga de apoio nova) | 'escalada' (vaga vazia que ele preencheu) | NULL (já era dela).
    valor_fechado_origem = db.Column(db.String(10), nullable=True)

    talent = db.relationship("Talent", lazy=True)
    valor_fechado_pessoa = db.relationship("ValorFechadoPessoa", lazy=True)
    figurino_sheet = db.relationship("FigurinoSheet", lazy=True)
    dismisser = db.relationship("User", lazy=True, foreign_keys=[dismissed_by])
    # Dois FKs para `users` na mesma tabela: sem `foreign_keys` o mapper quebra no boot.
    autorizador = db.relationship("User", lazy=True, foreign_keys=[teto_autorizado_por])


class ValorFechado(db.Model):
    """Um combinado de cachê por pessoa que cobre vários eventos (feature 401) — "Natal 2026".

    Nasceu do Natal de 2026: o dono fecha um valor por pessoa pelo trabalho inteiro dos dois dias
    (deslocamento, espera, quantidade de casas), e o sistema só aceitava cachê por vaga. O período só
    sugere quais eventos aparecem na tela; quem diz o que o pacote cobre são as vagas ligadas a cada
    `ValorFechadoPessoa`. Núcleo: `app/financeiro/valor_fechado_ops.py`.
    """
    __tablename__ = "valores_fechados"
    __table_args__ = (db.CheckConstraint("fim >= inicio", name="ck_valores_fechados_periodo"),)

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(80), nullable=False)
    inicio = db.Column(db.Date, nullable=False)
    fim = db.Column(db.Date, nullable=False)
    # NULL = cada pessoa recebe no último evento dela.
    data_pagamento = db.Column(db.Date, nullable=True)
    criado_por = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    criado_por_nome = db.Column(db.String(120), nullable=False)
    criado_em = db.Column(db.DateTime, nullable=False)  # hora de parede de SP (now_sp)
    atualizado_em = db.Column(db.DateTime, nullable=False)

    pessoas = db.relationship(
        "ValorFechadoPessoa", back_populates="pacote", lazy=True,
        cascade="all, delete-orphan", passive_deletes=True,
    )


class ValorFechadoPessoa(db.Model):
    """O valor fechado de uma pessoa num pacote (feature 401). O id é o do item na Planilha.

    `valor` é o combinado: só muda por ato do Superadmin (e pela hora extra da 374, que soma). A parte de
    cada vaga é gravada em `EventRole.cache_value`, e a soma delas é sempre igual a `valor` enquanto
    nada foi para o banco. A situação de pagamento é derivada das vagas, nunca gravada aqui.
    """
    __tablename__ = "valores_fechados_pessoas"
    __table_args__ = (
        db.UniqueConstraint(
            "valor_fechado_id", "talent_id", name="uq_valores_fechados_pessoas_pacote_talent"
        ),
        db.CheckConstraint("valor > 0", name="ck_valores_fechados_pessoas_valor"),
    )

    id = db.Column(db.Integer, primary_key=True)
    valor_fechado_id = db.Column(
        db.Integer, db.ForeignKey("valores_fechados.id", ondelete="CASCADE"), nullable=False
    )
    talent_id = db.Column(db.Integer, db.ForeignKey("talents.id"), nullable=False, index=True)
    valor = db.Column(db.Numeric(10, 2), nullable=False)
    observacao = db.Column(db.String(300), nullable=True)
    # O dono corrigiu a divisão à mão: as partes atuais viram o peso da próxima divisão.
    divisao_manual = db.Column(db.Boolean, nullable=False, default=False, server_default=db.false())
    # Quantas vagas a pessoa tinha quando o Superadmin salvou por último: menos que isso é aviso no
    # pacote (casa cancelada, evento excluído, pessoa trocada), sem o valor mudar sozinho.
    casas = db.Column(db.Integer, nullable=False, default=0, server_default="0")
    autor_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    criado_em = db.Column(db.DateTime, nullable=False)
    atualizado_em = db.Column(db.DateTime, nullable=False)

    pacote = db.relationship("ValorFechado", back_populates="pessoas", lazy=True)
    talent = db.relationship("Talent", lazy=True)


class AlteracaoDeCache(db.Model):
    """Mudança numa vaga que já tinha ido ao banco ou sido paga (feature 368).

    Nasceu do domingo das princesas (30/11/2026): o Casting trocou os cachês da Karen e da Sambra
    depois de a Planilha ter mandado os dois ao banco, e o Financeiro só descobriu procurando a
    diferença. Uma linha por mudança — valor alterado, pessoa trocada, pessoa tirada ou vaga
    excluída —, com o antes e o depois em texto, porque a vaga pode não existir mais. Fica pendente
    (`conferido_em IS NULL`) até um Superadmin clicar "Conferido" na Planilha.

    Sem relationship com `EventRole` de propósito: ao excluir a vaga, quem anula `event_role_id` é
    o `ON DELETE SET NULL` do banco, e o ORM não tenta apagar nem reescrever o rastro. O índice
    parcial de pendentes está aqui E na migration `f368a1b2c3d4`. Núcleo:
    `app/financeiro/alteracao_cache_ops.py`.
    """
    __tablename__ = "alteracoes_de_cache"
    __table_args__ = (
        db.Index("ix_alteracoes_de_cache_event_role_id", "event_role_id"),
        db.Index(
            "ix_alteracoes_de_cache_pendentes", "criado_em",
            postgresql_where=db.text("conferido_em IS NULL"),
            sqlite_where=db.text("conferido_em IS NULL"),
        ),
    )

    id = db.Column(db.Integer, primary_key=True)
    event_role_id = db.Column(
        db.Integer, db.ForeignKey("event_roles.id", ondelete="SET NULL"), nullable=True
    )
    event_id = db.Column(
        db.Integer, db.ForeignKey("calendar_events.id", ondelete="SET NULL"), nullable=True
    )
    # valor_alterado | pessoa_trocada | pessoa_tirada | vaga_excluida
    tipo = db.Column(db.String(20), nullable=False)
    # Situação ANTES da mudança: no_banco | pago. A da vaga hoje se lê na própria vaga.
    situacao = db.Column(db.String(20), nullable=False)
    personagem = db.Column(db.String(120), nullable=False)
    evento_titulo = db.Column(db.String(255), nullable=True)
    evento_data = db.Column(db.Date, nullable=True)
    valor_antes = db.Column(db.Numeric(10, 2), nullable=True)
    valor_depois = db.Column(db.Numeric(10, 2), nullable=True)
    talento_antes_id = db.Column(
        db.Integer, db.ForeignKey("talents.id", ondelete="SET NULL"), nullable=True
    )
    talento_antes_nome = db.Column(db.String(200), nullable=True)
    talento_depois_id = db.Column(
        db.Integer, db.ForeignKey("talents.id", ondelete="SET NULL"), nullable=True
    )
    talento_depois_nome = db.Column(db.String(200), nullable=True)
    autor_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    autor_nome = db.Column(db.String(120), nullable=False)
    criado_em = db.Column(db.DateTime, nullable=False)  # hora de parede de SP (now_sp)
    conferido_em = db.Column(db.DateTime, nullable=True)
    conferido_por = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )

    conferente = db.relationship("User", lazy=True, foreign_keys=[conferido_por])


class DiferencaDeCache(db.Model):
    """O que falta pagar a uma pessoa depois que o cachê subiu com a vaga No banco ou Paga (383).

    Nasceu da semana de 03 a 05/12/2026: quatro acertos de cachê (Débora, Raul, Giovanny, Zentais)
    chegaram por WhatsApp depois de o pagamento sair, e o único jeito de pagar era subir o cachê da
    vaga — que já estava paga — e lembrar de fazer um Pix por fora. Esta linha é a falta, com ciclo de
    pagamento próprio: aguarda a aprovação de um Superadmin (`aprovada_em IS NULL`), depois Não pago →
    No banco → Pago, como um item de cachê.

    No máximo uma em aberto (`payment_status = 'nao_pago'`) por vaga — índice único parcial aqui E na
    migration `f383a1b2c3d4`. Sem relationship com `EventRole`/`CalendarEvent` (padrão da
    `AlteracaoDeCache`): a linha paga é histórico de caixa e sobrevive à vaga pelo `SET NULL`. Nunca é
    custo: DRE e custo do evento leem o `cache_value`. Núcleo: `app/financeiro/diferenca_cache_ops.py`.
    """
    __tablename__ = "diferencas_de_cache"
    __table_args__ = (
        db.Index("ix_diferencas_de_cache_event_role_id", "event_role_id"),
        db.Index("ix_diferencas_de_cache_evento_data", "evento_data"),
        db.Index(
            "uq_diferencas_de_cache_aberta_por_vaga", "event_role_id", unique=True,
            postgresql_where=db.text("payment_status = 'nao_pago'"),
            sqlite_where=db.text("payment_status = 'nao_pago'"),
        ),
    )

    id = db.Column(db.Integer, primary_key=True)
    event_role_id = db.Column(
        db.Integer, db.ForeignKey("event_roles.id", ondelete="SET NULL"), nullable=True
    )
    event_id = db.Column(
        db.Integer, db.ForeignKey("calendar_events.id", ondelete="SET NULL"), nullable=True
    )
    talento_id = db.Column(db.Integer, db.ForeignKey("talents.id", ondelete="SET NULL"), nullable=True)
    talento_nome = db.Column(db.String(200), nullable=True)
    personagem = db.Column(db.String(120), nullable=False)
    evento_titulo = db.Column(db.String(255), nullable=True)
    evento_data = db.Column(db.Date, nullable=True)  # mês da Planilha (o do evento)
    valor = db.Column(db.Numeric(10, 2), nullable=False)
    # nao_pago | no_banco | pago
    payment_status = db.Column(db.String(20), nullable=False, default="nao_pago", server_default="nao_pago")
    aprovada_em = db.Column(db.DateTime, nullable=True)  # NULL = aguardando aprovação
    aprovada_por = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    aprovada_por_nome = db.Column(db.String(120), nullable=True)
    autor_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    autor_nome = db.Column(db.String(120), nullable=False)
    criado_em = db.Column(db.DateTime, nullable=False)  # hora de parede de SP (now_sp)
    atualizado_em = db.Column(db.DateTime, nullable=False)


class CobrancaDeMaterial(db.Model):
    """O que uma pessoa deve à Manto por um material que perdeu ou danificou (feature 399).

    Nasceu em 21/12/2026: uma coordenadora perdeu um figurino e não havia onde registrar a cobrança
    nem como acompanhar se ela foi paga. A cobrança é contra a ficha de artista (é nela que o cachê
    mora), espera a aprovação de um Superadmin (`aprovada_em IS NULL` = aguardando) e é quitada por
    lançamentos (`CobrancaMaterialLancamento`): desconto em cachê e/ou pagamento direto.

    Saldo e situação são **derivados** dos lançamentos, nunca gravados — duas colunas que poderiam
    divergir. Sem relationship com `Talent`/`CalendarEvent`: nomes guardados em texto e `SET NULL`,
    porque a cobrança é histórico de caixa e sobrevive à ficha e ao evento. Nunca é custo nem
    receita: DRE e custo do evento leem o `cache_value` cheio.
    Núcleo: `app/financeiro/cobranca_material_ops.py`.
    """
    __tablename__ = "cobrancas_de_material"
    __table_args__ = (
        db.Index("ix_cobrancas_de_material_talento_id", "talento_id"),
        db.Index("ix_cobrancas_de_material_situacao", "aprovada_em", "cancelada_em"),
        db.CheckConstraint("tipo IN ('perdido', 'danificado')", name="ck_cobrancas_de_material_tipo"),
        db.CheckConstraint(
            "forma IN ('desconto_cache', 'pagamento_direto')", name="ck_cobrancas_de_material_forma"
        ),
        db.CheckConstraint("valor > 0", name="ck_cobrancas_de_material_valor"),
        db.CheckConstraint(
            "valor_por_cache IS NULL OR valor_por_cache > 0",
            name="ck_cobrancas_de_material_valor_por_cache",
        ),
    )

    id = db.Column(db.Integer, primary_key=True)
    talento_id = db.Column(db.Integer, db.ForeignKey("talents.id", ondelete="SET NULL"), nullable=True)
    talento_nome = db.Column(db.String(160), nullable=False)
    material = db.Column(db.String(160), nullable=False)
    tipo = db.Column(db.String(12), nullable=False)  # perdido | danificado
    event_id = db.Column(
        db.Integer, db.ForeignKey("calendar_events.id", ondelete="SET NULL"), nullable=True
    )
    evento_titulo = db.Column(db.String(255), nullable=True)
    evento_data = db.Column(db.Date, nullable=True)
    valor = db.Column(db.Numeric(12, 2), nullable=False)
    forma = db.Column(db.String(20), nullable=False)  # desconto_cache | pagamento_direto
    valor_por_cache = db.Column(db.Numeric(12, 2), nullable=True)  # NULL = o cachê inteiro
    observacao = db.Column(db.Text, nullable=True)
    fotos = db.Column(db.Text, nullable=True)  # JSON: ["cobrancas_material/ab12.jpg", …]
    autor_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    autor_nome = db.Column(db.String(120), nullable=False)
    criado_em = db.Column(db.DateTime, nullable=False)  # hora de parede de SP (now_sp)
    atualizado_em = db.Column(db.DateTime, nullable=False)
    aprovada_em = db.Column(db.DateTime, nullable=True)  # NULL = aguardando aprovação
    aprovada_por = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    aprovada_por_nome = db.Column(db.String(120), nullable=True)
    cancelada_em = db.Column(db.DateTime, nullable=True)
    cancelada_por = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    cancelada_por_nome = db.Column(db.String(120), nullable=True)
    cancelamento_motivo = db.Column(db.Text, nullable=True)
    ciente_em = db.Column(db.DateTime, nullable=True)  # "Estou ciente" do Portal do Artista

    @property
    def fotos_list(self) -> list[str]:
        """Caminhos das fotos, ou ``[]`` se o JSON estiver ausente ou corrompido."""
        import json as _json

        try:
            dados = _json.loads(self.fotos) if self.fotos else []
        except (ValueError, TypeError):
            return []
        return [f for f in dados if isinstance(f, str)] if isinstance(dados, list) else []


class CobrancaMaterialLancamento(db.Model):
    """Cada valor que abate o saldo de uma `CobrancaDeMaterial` (feature 399).

    `desconto`: tirado de um cachê. Nasce quando a vaga sai de Não pago e é apagado quando ela volta
    — enquanto a vaga está Não paga o desconto é só *previsto* (calculado a cada leitura). Guarda
    evento, personagem e data em texto e sobrevive à vaga pelo `SET NULL`: o Pix líquido já saiu.
    `pagamento`: a pessoa pagou direto à Manto, com comprovante.

    No máximo um desconto por cobrança em cada vaga — índice único parcial aqui E na migration
    `f399a1b2c3d4` (segunda barreira do clique duplo; a primeira é a trava da cobrança).
    """
    __tablename__ = "cobranca_material_lancamentos"
    __table_args__ = (
        db.Index("ix_cobranca_material_lancamentos_cobranca_id", "cobranca_id"),
        db.Index("ix_cobranca_material_lancamentos_event_role_id", "event_role_id"),
        db.Index(
            "uq_cobranca_material_lancamentos_cobranca_vaga", "cobranca_id", "event_role_id",
            unique=True,
            postgresql_where=db.text("event_role_id IS NOT NULL"),
            sqlite_where=db.text("event_role_id IS NOT NULL"),
        ),
        db.CheckConstraint(
            "tipo IN ('desconto', 'pagamento')", name="ck_cobranca_material_lancamentos_tipo"
        ),
        db.CheckConstraint("valor > 0", name="ck_cobranca_material_lancamentos_valor"),
        db.CheckConstraint(
            "tipo = 'desconto' OR event_role_id IS NULL",
            name="ck_cobranca_material_lancamentos_vaga_so_no_desconto",
        ),
    )

    id = db.Column(db.Integer, primary_key=True)
    cobranca_id = db.Column(
        db.Integer, db.ForeignKey("cobrancas_de_material.id", ondelete="CASCADE"), nullable=False
    )
    tipo = db.Column(db.String(12), nullable=False)  # desconto | pagamento
    valor = db.Column(db.Numeric(12, 2), nullable=False)
    data = db.Column(db.Date, nullable=False)
    event_role_id = db.Column(
        db.Integer, db.ForeignKey("event_roles.id", ondelete="SET NULL"), nullable=True
    )
    event_id = db.Column(
        db.Integer, db.ForeignKey("calendar_events.id", ondelete="SET NULL"), nullable=True
    )
    evento_titulo = db.Column(db.String(255), nullable=True)
    evento_data = db.Column(db.Date, nullable=True)
    personagem = db.Column(db.String(120), nullable=True)
    comprovante = db.Column(db.String(255), nullable=True)
    autor_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    autor_nome = db.Column(db.String(120), nullable=False)
    criado_em = db.Column(db.DateTime, nullable=False)  # hora de parede de SP (now_sp)


class HoraExtraDoEvento(db.Model):
    """Uma conta de hora extra pedida no dia do evento (feature 374).

    Nasceu do show de 06/12/2026: vendido por 2h, virou 4h no local, e ninguém sabia quanto passar ao
    elenco nem quanto cobrar. A linha guarda a conta inteira — tempo, totais, os dois números das
    Configurações usados e o valor do cliente — em quatro situações: `aguardando` (o Casting marcou
    "Elenco confirmado" e espera a cliente), `aplicada`, `descartada` e `desfeita`. Nada é apagado.

    Sem relationship a partir de `CalendarEvent`: quem apaga com o evento é o `ON DELETE CASCADE` do
    banco (padrão da `AlteracaoDeCache`). O índice único parcial (no máximo uma `aguardando` por
    evento) está aqui E na migration `f374a1b2c3d4`. Núcleo: `app/calendar/hora_extra_ops.py`.
    """
    __tablename__ = "horas_extras_do_evento"
    __table_args__ = (
        db.Index("ix_horas_extras_do_evento_event_id", "event_id"),
        db.Index(
            "uq_horas_extras_aguardando_por_evento", "event_id", unique=True,
            postgresql_where=db.text("situacao = 'aguardando'"),
            sqlite_where=db.text("situacao = 'aguardando'"),
        ),
    )

    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(
        db.Integer, db.ForeignKey("calendar_events.id", ondelete="CASCADE"), nullable=False
    )
    # aguardando | aplicada | descartada | desfeita
    situacao = db.Column(db.String(20), nullable=False)
    minutos = db.Column(db.Integer, nullable=False)
    # Hora de parede de SP, como `CalendarEvent.end_at`; preenchidos ao aplicar.
    termino_antes = db.Column(db.DateTime, nullable=True)
    termino_depois = db.Column(db.DateTime, nullable=True)
    mexeu_no_termino = db.Column(db.Boolean, nullable=False, default=False, server_default=db.false())
    total_caches = db.Column(db.Numeric(12, 2), nullable=False)
    total_funcoes = db.Column(db.Numeric(12, 2), nullable=False)
    ajuste = db.Column(db.Numeric(6, 3), nullable=False)
    markup = db.Column(db.Numeric(6, 3), nullable=False)
    imposto_nota = db.Column(db.Numeric(12, 2), nullable=True)
    valor_cliente = db.Column(db.Numeric(12, 2), nullable=False)
    venda_antes = db.Column(db.Numeric(12, 2), nullable=True)
    venda_depois = db.Column(db.Numeric(12, 2), nullable=True)
    confirmado_por_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    confirmado_por_nome = db.Column(db.String(120), nullable=True)
    confirmado_em = db.Column(db.DateTime, nullable=True)
    aplicado_por_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    aplicado_por_nome = db.Column(db.String(120), nullable=True)
    aplicado_em = db.Column(db.DateTime, nullable=True)
    encerrado_por_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    encerrado_por_nome = db.Column(db.String(120), nullable=True)
    encerrado_em = db.Column(db.DateTime, nullable=True)
    criado_em = db.Column(db.DateTime, nullable=False)  # hora de parede de SP (now_sp)

    linhas = db.relationship(
        "HoraExtraLinha", lazy=True, cascade="all, delete-orphan", passive_deletes=True,
        order_by="HoraExtraLinha.id",
    )


class HoraExtraLinha(db.Model):
    """Uma pessoa numa conta de hora extra (feature 374): a vaga, a função e os dois valores.

    `hora_funcao` é a hora extra da função vendida (dela sai o valor do cliente); `hora_pessoa`, a da
    pessoa (igual, ou a linha de ator quando o cachê foi combinado abaixo da tabela). Pessoa e
    personagem ficam em texto porque a vaga pode ser excluída depois (`ON DELETE SET NULL`).
    """
    __tablename__ = "horas_extras_linhas"
    __table_args__ = (
        db.Index("ix_horas_extras_linhas_hora_extra_id", "hora_extra_id"),
    )

    id = db.Column(db.Integer, primary_key=True)
    hora_extra_id = db.Column(
        db.Integer, db.ForeignKey("horas_extras_do_evento.id", ondelete="CASCADE"), nullable=False
    )
    event_role_id = db.Column(
        db.Integer, db.ForeignKey("event_roles.id", ondelete="SET NULL"), nullable=True
    )
    talento_id = db.Column(db.Integer, db.ForeignKey("talents.id", ondelete="SET NULL"), nullable=True)
    talento_nome = db.Column(db.String(200), nullable=True)
    personagem = db.Column(db.String(120), nullable=False)
    funcao = db.Column(db.String(200), nullable=False)
    # tabela | padrao_ator
    referencia = db.Column(db.String(20), nullable=False)
    hora_funcao = db.Column(db.Numeric(10, 2), nullable=False)
    hora_pessoa = db.Column(db.Numeric(10, 2), nullable=False)
    valor_funcao = db.Column(db.Numeric(10, 2), nullable=False)
    valor_pessoa = db.Column(db.Numeric(10, 2), nullable=False)
    # Preenchidos ao aplicar; `cap_*` nulo = vaga sem limite.
    cache_antes = db.Column(db.Numeric(10, 2), nullable=True)
    cache_depois = db.Column(db.Numeric(10, 2), nullable=True)
    cap_antes = db.Column(db.Numeric(10, 2), nullable=True)
    cap_depois = db.Column(db.Numeric(10, 2), nullable=True)


class EventLog(db.Model):
    __tablename__ = "event_logs"
    __table_args__ = (
        db.Index("ix_event_logs_event_id", "event_id"),
    )

    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(db.Integer, db.ForeignKey("calendar_events.id"), nullable=False)
    actor_name = db.Column(db.String(120), nullable=False)
    actor_role = db.Column(db.String(60), nullable=True)
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    event = db.relationship("CalendarEvent", lazy=True)


class AuditLog(db.Model):
    """Log geral de ações do sistema (não vinculadas a um evento específico)."""
    __tablename__ = "audit_logs"
    __table_args__ = (
        db.Index("ix_audit_logs_entity",     "entity_type", "entity_id"),
        db.Index("ix_audit_logs_created_at", "created_at"),
    )

    id          = db.Column(db.Integer, primary_key=True)
    actor_name  = db.Column(db.String(120), nullable=False)
    actor_role  = db.Column(db.String(60), nullable=True)
    entity_type = db.Column(db.String(30), nullable=True)   # "talent","user","figurino","payment","settings"
    entity_id   = db.Column(db.Integer, nullable=True)
    entity_name = db.Column(db.String(500), nullable=True)  # nome legível do objeto (500: recebe event.title — feature 254)
    action      = db.Column(db.String(60), nullable=False)  # "create","edit","delete","approve","payment"
    detail      = db.Column(db.Text, nullable=True)
    created_at  = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)


class Notification(db.Model):
    """Notificação interna por destinatário (feature 272) — o aviso que substituiu o e-mail.

    Registro derivado de um fato já gravado, endereçado a pessoas concretas (resolvidas por papel
    na emissão e congeladas como `user_id`), com texto pronto e caminho relativo da SPA. **Uma linha
    por destinatário**: o estado "lida" é por pessoa, o sino é um COUNT indexado e o dedupe é uma
    constraint. Referência ao objeto é **fraca** (`entity_type`/`entity_id`, sem FK): a tabela é
    transversal a todos os domínios.

    `dedupe_key` (`<kind>:<entity_id>[:<marcador>]`) + `user_id` é a UNIQUE que faz dois workers
    emitindo o mesmo fato produzirem uma linha só. `created_at` é `now_sp` (horário de parede de
    São Paulo), não o `utcnow` do `AuditLog` — comparar as duas tabelas erra 3 h.

    O índice parcial `(user_id, id) WHERE read_at IS NULL` está declarado aqui E na migration
    `b7d2e4f1a9c3`: um `flask db migrate` que não o visse no modelo proporia `drop_index`.
    Emissão e leitura: `app/notificacoes/notificacoes_ops.py`.
    """
    __tablename__ = "notifications"
    __table_args__ = (
        db.UniqueConstraint("user_id", "dedupe_key", name="uq_notifications_user_dedupe"),
        db.Index("ix_notifications_user_id", "user_id", "id"),
        db.Index(
            "ix_notifications_user_unread", "user_id", "id",
            postgresql_where=db.text("read_at IS NULL"),
            sqlite_where=db.text("read_at IS NULL"),
        ),
        db.Index("ix_notifications_entity", "entity_type", "entity_id"),
    )

    id          = db.Column(db.Integer, primary_key=True)
    user_id     = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    kind        = db.Column(db.String(40), nullable=False)
    severity    = db.Column(db.String(10), nullable=False, default="info", server_default="info")
    title       = db.Column(db.String(200), nullable=False)
    body        = db.Column(db.String(500), nullable=True)
    link_path   = db.Column(db.String(300), nullable=True)   # caminho RELATIVO da SPA interna
    entity_type = db.Column(db.String(30), nullable=True)    # "form_response","client_feedback","event_role"
    entity_id   = db.Column(db.Integer, nullable=True)
    dedupe_key  = db.Column(db.String(120), nullable=False)
    created_at  = db.Column(db.DateTime, default=now_sp, nullable=False)
    read_at     = db.Column(db.DateTime, nullable=True)      # NULL = não lida (o estado do SINO)
    # Feature 339 — "Ciente" na faixa do evento, por pessoa e separado do `read_at`: abrir o item no
    # sino grava `read_at` (`NotificacoesPanel.abrir`), e a faixa não pode sumir só por isso. Só os
    # `kind` de `notificacoes_ops.KINDS_COM_CIENTE` usam; hora de parede de SP, como `created_at`.
    ciente_em   = db.Column(db.DateTime, nullable=True)


class EventContract(db.Model):
    __tablename__ = "event_contracts"
    __table_args__ = (
        db.Index("ix_event_contracts_event_id", "event_id"),
    )

    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(db.Integer, db.ForeignKey("calendar_events.id"), nullable=False)
    file_path = db.Column(db.String(300), nullable=False)
    amount = db.Column(db.Integer, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    is_signed = db.Column(db.Boolean, default=False, nullable=False)

    event = db.relationship("CalendarEvent", lazy=True)


class EventPayment(db.Model):
    __tablename__ = "event_payments"
    __table_args__ = (
        db.Index("ix_event_payments_event_id", "event_id"),
        db.CheckConstraint(
            "file_path IS NOT NULL OR origem IN ('pix_email','link_cartao','credito')",
            name="ck_event_payments_arquivo_ou_aviso",
        ),
    )

    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(db.Integer, db.ForeignKey("calendar_events.id"), nullable=False)
    # Feature 318: NULL só no pagamento de origem PIX ainda sem arquivo — a prova é o aviso
    # autenticado do banco (`PixRecebido`). Feature 382: também no pagamento que veio de um link de
    # cartão (`LinkCartao`) — a prova é a reconsulta à operadora. O CHECK do banco impede NULL em
    # qualquer outra origem.
    file_path = db.Column(db.String(300), nullable=True)
    amount = db.Column(db.Numeric(12, 2), nullable=True)  # aceita centavos
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    # Feature 318: conta da empresa que recebeu o dinheiro (pergunta do contador sobre o MEI).
    # Preenchida pelo PIX lido do e-mail; opcional no comprovante manual.
    conta_id = db.Column(
        db.Integer, db.ForeignKey("contas_recebimento.id", ondelete="SET NULL"), nullable=True
    )
    # "comprovante" (anexado à mão), "pix_email" (criado/conciliado pelo PIX lido do e-mail) ou
    # "link_cartao" (lançado pelo link de cartão pago, feature 382). "credito" (feature 400): o crédito
    # da cliente — negativo na festa de origem, positivo na que o usou; não é dinheiro que entrou.
    origem = db.Column(
        db.String(20), nullable=False, default="comprovante", server_default="comprovante"
    )
    # Feature 397: ISS que o tomador reteve NESTE pagamento (shopping paga a nota já sem o imposto
    # e o recolhe). NULL = sem retenção; nunca zero nem negativo. Não é dinheiro que entrou: fica
    # fora do `amount` e conta só para o saldo da venda (`cobranca_ops.VendaResumo.coberto`). O
    # cancelado não lê esta coluna.
    iss_retido = db.Column(db.Numeric(12, 2), nullable=True)

    event = db.relationship("CalendarEvent", lazy=True)
    conta = db.relationship("ContaRecebimento", lazy=True)


class EventReimbursement(db.Model):
    """Valor que a Manto adiantou num evento (bagagem, alimentação etc.) e precisa cobrar
    de volta da cliente — separado do valor de venda e de EventPayment (feature 136).
    """
    __tablename__ = "event_reimbursements"
    __table_args__ = (
        db.Index("ix_event_reimbursements_event_id", "event_id"),
    )

    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(db.Integer, db.ForeignKey("calendar_events.id"), nullable=False)
    description = db.Column(db.String(200), nullable=False)
    amount = db.Column(db.Numeric(12, 2), nullable=False)  # valor a cobrar da cliente
    invoice_file_path = db.Column(db.String(300), nullable=True)  # nota fiscal do gasto original
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    created_by_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)

    # Preenchidos só quando cobrado (feature 136) — collected_at nulo = pendente.
    collected_at = db.Column(db.DateTime, nullable=True)
    collected_amount = db.Column(db.Numeric(12, 2), nullable=True)
    receipt_file_path = db.Column(db.String(300), nullable=True)  # comprovante do reembolso recebido
    collected_by_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)

    event = db.relationship("CalendarEvent", lazy=True)
    created_by = db.relationship("User", foreign_keys=[created_by_id], lazy=True)
    collected_by = db.relationship("User", foreign_keys=[collected_by_id], lazy=True)

    @property
    def is_collected(self) -> bool:
        return self.collected_at is not None


class EventInstallment(db.Model):
    """Parcela de recebimento planejada de um evento (cronograma data + valor) — feature 065.

    Distinta de EventPayment (comprovante de prova): aqui é o recebimento previsto, com data de
    vencimento, valor e marcação de recebida (para a visão de fluxo de caixa do painel).
    """
    __tablename__ = "event_installments"
    __table_args__ = (
        db.Index("ix_event_installments_event_id", "event_id"),
    )

    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(db.Integer, db.ForeignKey("calendar_events.id"), nullable=False)
    due_date = db.Column(db.Date, nullable=True)
    amount = db.Column(db.Numeric(12, 2), nullable=True)
    received = db.Column(db.Boolean, default=False, nullable=False, server_default="0")
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)


class EventInvoice(db.Model):
    """Nota fiscal de um evento (feature 069).

    Um evento "com nota" pode ter várias notas, cada uma com valor e data próprios. Notas em
    ``status='a_emitir'`` viram tarefa de emissão para o super admin; subir o arquivo e marcar
    emitida conclui a tarefa. O custo de nota (``tax_rate``%) é reconhecido pelo mês de ``issue_date``.
    """
    __tablename__ = "event_invoices"
    __table_args__ = (
        db.Index("ix_event_invoices_event_id", "event_id"),
    )

    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(db.Integer, db.ForeignKey("calendar_events.id"), nullable=False)
    amount = db.Column(db.Numeric(12, 2), nullable=True)        # valor da nota
    issue_date = db.Column(db.Date, nullable=True)             # data de emissão (prevista/real)
    status = db.Column(db.String(12), nullable=False, default="a_emitir", server_default="a_emitir")
    file = db.Column(db.String(300), nullable=True)           # arquivo da nota
    issued_at = db.Column(db.DateTime, nullable=True)        # quando marcada emitida
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    # Pedido de emissão (feature 323). Os dois carimbos são `now_sp()` — nunca compare com
    # `created_at`, que é UTC. `aviso_enviado_em` é reivindicado por UPDATE condicional: é ele que
    # impede o segundo e-mail da mesma nota. Nota sem `pedida_por_id` (legado) nunca avisa.
    pedida_por_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    pedida_em = db.Column(db.DateTime, nullable=True)
    aviso_enviado_em = db.Column(db.DateTime, nullable=True)

    pedida_por = db.relationship("User", lazy=True, foreign_keys=[pedida_por_id])


class EventObservation(db.Model):
    """Observação do evento — texto, link ou imagem enviada pela vendedora."""
    __tablename__ = "event_observations"
    __table_args__ = (
        db.Index("ix_event_observations_event_id", "event_id"),
    )

    id           = db.Column(db.Integer, primary_key=True)
    event_id     = db.Column(db.Integer, db.ForeignKey("calendar_events.id"), nullable=False)
    obs_type     = db.Column(db.String(10), nullable=False)   # 'text' | 'link' | 'image'
    content      = db.Column(db.Text, nullable=True)          # texto ou URL
    file_path    = db.Column(db.String(500), nullable=True)   # relativo a UPLOAD_FOLDER
    label        = db.Column(db.String(200), nullable=True)   # descrição opcional
    created_at   = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)


class EventGroupNotice(db.Model):
    """Aviso que a equipe copia como imagem e cola no WhatsApp (feature 392).

    É o registro do que foi enviado aos grupos (Casting, Figurino, Manto Produções): título,
    personagens, figurino escolhido e observações, num `payload` JSON validado em
    `app/calendar/aviso_grupo_ops.py`. Nunca carrega dinheiro. Fica no evento para quem não estava
    no grupo encontrar o último aviso no painel "Aviso para a equipe".
    """

    __tablename__ = "event_group_notices"
    __table_args__ = (db.Index("ix_event_group_notices_event_id", "event_id"),)

    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(
        db.Integer, db.ForeignKey("calendar_events.id", ondelete="CASCADE"), nullable=False
    )
    payload = db.Column(db.JSON, nullable=False)
    created_by_user_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    # Nome no momento do aviso: o painel continua dizendo quem avisou se o usuário sair.
    created_by_name = db.Column(db.String(120), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)


class TalentMedia(db.Model):
    """Foto de atuação ou link de apresentação do talento (até 3 fotos + links ilimitados)."""
    __tablename__ = "talent_media"
    __table_args__ = (
        db.Index("ix_talent_media_talent_id", "talent_id"),
    )

    id           = db.Column(db.Integer, primary_key=True)
    talent_id    = db.Column(db.Integer, db.ForeignKey("talents.id"), nullable=False)
    media_type   = db.Column(db.String(10), nullable=False)  # 'photo' | 'link'
    label        = db.Column(db.String(200), nullable=True)
    file_path    = db.Column(db.String(500), nullable=True)   # relativo a UPLOAD_FOLDER
    url          = db.Column(db.String(500), nullable=True)
    created_at   = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    talent = db.relationship("Talent", back_populates="media_items", lazy=True)


class EnsaioMaterial(db.Model):
    """Arquivo ou link de referência para ensaio de um evento."""
    __tablename__ = "ensaio_materials"
    __table_args__ = (
        db.Index("ix_ensaio_materials_event_id", "event_id"),
    )

    id            = db.Column(db.Integer, primary_key=True)
    event_id      = db.Column(db.Integer, db.ForeignKey("calendar_events.id"), nullable=False)
    user_id       = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    material_type = db.Column(db.String(10), nullable=False)  # 'file' | 'link'
    label         = db.Column(db.String(200), nullable=True)  # nome legível
    file_path     = db.Column(db.String(500), nullable=True)  # relativo a UPLOAD_FOLDER
    url           = db.Column(db.String(500), nullable=True)  # link Google Drive / YouTube
    created_at    = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    user  = db.relationship("User", lazy=True)
    cal_event = db.relationship("CalendarEvent", back_populates="ensaio_materials", lazy=True)


class SiteSetting(db.Model):
    __tablename__ = "site_settings"

    id = db.Column(db.Integer, primary_key=True)
    logo_path = db.Column(db.String(300), nullable=True)
    primary_color = db.Column(db.String(20), nullable=True)
    secondary_color = db.Column(db.String(20), nullable=True)
    accent_color = db.Column(db.String(20), nullable=True)
    default_commission_rate = db.Column(db.Float, nullable=True)  # % padrão de comissão (default 2.5)
    # Responsável EducaManto (feature 109): beneficiário das comissões de eventos "(EDU…".
    # NULL = sem responsável (a comissão EDU segue a regra comum, do vendedor).
    educamanto_seller_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    # % da comissão do responsável EducaManto sobre o LUCRO do evento (venda − BV − cachês).
    # Era uma constante no código; virou configuração para não exigir deploy ao mudar o acordo.
    # NULL = usa o padrão de 5%.
    educamanto_commission_rate = db.Column(db.Float, nullable=True)
    tax_rate = db.Column(db.Float, nullable=True)            # % provisionamento de imposto (default 16.0)
    fator_r_threshold = db.Column(db.Float, nullable=True)   # % corte do Fator R (default 28.0)
    manto_address = db.Column(db.String(300), nullable=True)       # endereço base para cálculo de rota
    departure_margin_minutes = db.Column(db.Integer, nullable=True)  # margem de antecedência (default 60)
    google_maps_api_key = db.Column(db.String(100), nullable=True)   # API key para Distance Matrix
    # ClickSign
    clicksign_token   = db.Column(db.String(100), nullable=True)
    clicksign_sandbox = db.Column(db.Boolean, default=False, nullable=False)
    # Notificações por email (desligar durante testes)
    email_notifications_enabled = db.Column(db.Boolean, default=True, nullable=False)
    # Modo anônimo total das avaliações: quando True, a autoria fica oculta até para o
    # super admin na página /talents/avaliacoes (feature 056).
    ratings_fully_anonymous = db.Column(db.Boolean, default=False, nullable=False, server_default="0")
    # Data de início do sistema (eventos anteriores são ignorados nas tasks)
    release_date = db.Column(db.Date, nullable=True)
    # Token OAuth do Google Calendar — persistido no banco para sobreviver a redeploys
    google_token = db.Column(db.Text, nullable=True)
    # Pricing config for the quote calculator (JSON)
    pricing_config = db.Column(db.Text, nullable=True)
    # TTL cache: {ym: iso_datetime} — last successful sync per month
    calendar_sync_cache = db.Column(db.Text, nullable=True)
    # Marcador da última sincronização automática da agenda (cron interno).
    # Serve de "lock" de execução única entre workers e de visibilidade do último ciclo.
    calendar_auto_sync_at = db.Column(db.DateTime, nullable=True)
    # Número WhatsApp (só dígitos, com DDI) que recebe as respostas dos formulários de
    # pré-contrato (feature 118). NULL = usa o padrão em app/formularios/routes.py.
    whatsapp_form_number = db.Column(db.String(20), nullable=True)
    # Link de avaliação no Google mostrado à cliente que dá 5 estrelas no feedback público.
    # NULL = usa DEFAULT_GOOGLE_REVIEW_URL em app/api/feedback_write.py.
    google_review_url = db.Column(db.String(300), nullable=True)
    # ── Loja de Interações Virtuais (feature 205) ────────────────────────────
    # "InfiniteTag" da conta InfinitePay — identifica o vendedor em toda chamada da API.
    infinitepay_handle = db.Column(db.String(100), nullable=True)
    # Segredo do endereço que recebe as notificações de pagamento
    # (`/api/webhooks/infinitepay/<token>`). A InfinitePay não assina seus webhooks, então este
    # token é a única barreira de entrada — e fica no banco justamente para ser revogável sem
    # deploy: trocar a linha invalida o endereço antigo na hora.
    infinitepay_webhook_token = db.Column(db.String(64), nullable=True)
    # Feature 310 (R-12): regerar o segredo derrubava o aviso de todo link já aberto. O anterior
    # continua aceito por `VIRTUAL_TOKEN_ANTERIOR_HORAS`, e então deixa de valer sozinho.
    infinitepay_webhook_token_anterior = db.Column(db.String(64), nullable=True)
    infinitepay_webhook_token_anterior_ate = db.Column(db.DateTime, nullable=True)
    # Feature 310 (R-18): salvar a InfiniteTag ligava a venda de toda campanha publicada. O
    # interruptor nasce DESLIGADO; desligado, não nasce link novo, mas aviso, retorno e reconsulta
    # de pedidos já abertos seguem — pedido aberto precisa fechar.
    virtuais_pagamento_ativo = db.Column(
        db.Boolean, nullable=False, default=False, server_default="0"
    )
    # Feature 344: ID do Pixel da Meta da loja. Nulo = desligado — sem ele a loja não mostra aviso
    # de cookies nem carrega nada da Meta. O ID não é segredo (vai no HTML de quem aceita).
    meta_pixel_id = db.Column(db.String(30), nullable=True)
    # Feature 345: quem recebe os pedidos de criativo da rotina — foto/arte e vídeo.
    marketing_resp_foto_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    marketing_resp_video_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    # Marcador do último ciclo da varredura de reservas virtuais. Serve de "lock" de execução única
    # entre os workers do gunicorn — mesmo papel de `calendar_auto_sync_at` (FR-057a): dois
    # processos expirando a mesma reserva ao mesmo tempo é a corrida que o soft lock existe para
    # evitar.
    virtual_sweep_at = db.Column(db.DateTime, nullable=True)
    # Marcador da última rodada de lembrete de confirmação de convite (feature 231). Mesmo papel
    # de lock dos dois acima — aqui ele é o que impede os 3 workers de mandarem o mesmo e-mail
    # três vezes, que é exatamente o spam que a feature existe para evitar.
    invite_reminder_run_at = db.Column(db.DateTime, nullable=True)
    # ── Contratos da ClickSign (feature 317) ─────────────────────────────────
    # O TOKEN da API não mora aqui (só na env `CLICKSIGN_ACCESS_TOKEN`): esta tabela vai inteira
    # para o backup e para o `manto_local`. O segredo do aviso pode morar porque o aviso nunca
    # decide nada — ele só dispara uma sincronização que reconsulta a ClickSign (research R-05).
    clicksign_webhook_id = db.Column(db.String(36), nullable=True)
    clicksign_webhook_secret = db.Column(db.String(64), nullable=True)
    # O segredo anterior vale 24 h depois de recadastrar o aviso (molde da 310).
    clicksign_webhook_secret_anterior = db.Column(db.String(64), nullable=True)
    clicksign_webhook_secret_anterior_ate = db.Column(db.DateTime, nullable=True)
    # Lock de execução única da sincronização entre os 3 workers (molde `invite_reminder_run_at`).
    clicksign_sync_at = db.Column(db.DateTime, nullable=True)
    # Maior `modified` já processado: a próxima passada pede "o que mudou desde aqui" (com folga).
    clicksign_sync_cursor = db.Column(db.DateTime, nullable=True)
    # Aviso que chegou com uma passada em curso: a passada repete antes de soltar o lock, para a
    # assinatura não esperar a conferência de 30 min.
    clicksign_sync_pendente = db.Column(db.Boolean, default=False, nullable=False, server_default="0")
    # Fim da última passada: a periódica dos 3 workers pula se outra acabou de rodar.
    clicksign_sync_fim = db.Column(db.DateTime, nullable=True)
    # ── Tags NFC: moldura e vídeo de abertura (feature 297) ──────────────────
    # Dois arquivos ÚNICOS do sistema, guardados em `nfc_media/sistema/` com nome fixo, no mesmo
    # molde de `logo_path` acima: o banco guarda o caminho, o disco guarda o arquivo.
    # `nfc_frame_path` NULL = nenhuma moldura cadastrada; todo envio sai sem moldura, com aviso.
    # `nfc_intro_video_path` NULL = a página da tag pula a capa e abre direto no menu.
    nfc_frame_path = db.Column(db.String(300), nullable=True)
    nfc_intro_video_path = db.Column(db.String(300), nullable=True)
    # ── PIX recebido por e-mail (feature 318) ────────────────────────────────
    # Interruptor da leitura: nasce DESLIGADO; o Superadmin liga depois do ensaio. Só entram na
    # fila avisos recebidos depois de `pix_email_ativo_desde` — o passado é do ensaio, não da fila.
    pix_email_ativo = db.Column(db.Boolean, nullable=False, default=False, server_default="0")
    pix_email_ativo_desde = db.Column(db.DateTime, nullable=True)
    # Um nome por linha: transferência entre contas da empresa (nunca é venda).
    pix_pagadores_proprios = db.Column(db.Text, nullable=True)
    # Último erro da rodada (login IMAP recusado, caixa fora do ar) — a tela mostra como alerta,
    # para a equipe não achar que está coberta quando não está.
    pix_email_ultimo_erro = db.Column(db.Text, nullable=True)
    pix_email_ultimo_erro_em = db.Column(db.DateTime, nullable=True)
    # ── Ponto da equipe (feature 363) ────────────────────────────────────────
    # Posição da sede e raios aceitos na batida. Enquanto a posição for NULL ninguém bate ponto na
    # sede. A posição nunca vai ao navegador de quem bate: quem decide dentro ou fora é o servidor.
    ponto_sede_lat = db.Column(db.Numeric(9, 6), nullable=True)
    ponto_sede_lng = db.Column(db.Numeric(9, 6), nullable=True)
    ponto_raio_sede_m = db.Column(db.Integer, nullable=False, default=300, server_default="300")
    ponto_raio_evento_m = db.Column(db.Integer, nullable=False, default=500, server_default="500")
    # Feature 376. Acima desta diferença (minutos) para o previsto, entrada e saída na sede pedem o
    # motivo; e o horário único em que o celular lembra do almoço.
    ponto_justificar_apos_min = db.Column(
        db.Integer, nullable=False, default=15, server_default="15"
    )
    ponto_lembrete_almoco = db.Column(
        db.Time, nullable=False, default=time(12, 0), server_default="12:00"
    )
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)


class SalaryHistory(db.Model):
    __tablename__ = "salary_history"
    __table_args__ = (
        db.Index("ix_salary_history_user_id", "user_id"),
    )

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    salary = db.Column(db.Integer, nullable=False)       # valor em reais
    payment_type = db.Column(db.String(20), nullable=False)  # "semanal" | "quinzenal" | "comissao"
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=True)          # null = vigente atualmente
    notes = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)


class CommissionPayment(db.Model):
    """Rastreamento individual de comissões de vendedores.

    status:
      a_pagar   — pendente de pagamento no próximo ciclo (dia 5)
      no_banco  — enviado ao banco, aguardando confirmação de compensação (feature 199)
      pago      — marcado como pago pelo financeiro
      cancelado — linha que deixou de valer; sem movimentação financeira

    Linha paga ou no banco nunca é reescrita. Quando o valor devido muda depois dela (evento
    cancelado com retido, correção, exclusão — feature 306), nasce um AJUSTE: linha nova a pagar,
    positiva ou negativa, ligada à liquidada por `original_id`, no primeiro repasse aberto do
    beneficiário, com o motivo no prefixo da nota (`constants.MOTIVOS_AJUSTE_COMISSAO`). O ajuste
    continua ligado ao evento; só a exclusão o deixa sem evento (o estorno órfão).
    """
    __tablename__ = "commission_payments"
    __table_args__ = (
        db.Index("ix_commission_payments_seller_id", "seller_id"),
        db.Index("ix_commission_payments_event_id",  "event_id"),
        db.Index("ix_commission_payments_status",    "status"),
    )

    id          = db.Column(db.Integer, primary_key=True)
    event_id    = db.Column(db.Integer, db.ForeignKey("calendar_events.id"), nullable=True)
    event_title = db.Column(db.String(500), nullable=False)  # cópia: persiste mesmo se evento for deletado (500: feature 254)
    seller_id   = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    # Ajuste e estorno (feature 306): `sale_date` = `payable_from` = o primeiro repasse aberto.
    sale_date   = db.Column(db.Date, nullable=True)          # data da venda (herda do evento)
    # Feature 109: comissões EducaManto só entram no ciclo de pagamento após a realização do
    # evento — esta é a data da realização. NULL = comissão comum (ciclo pela sale_date).
    payable_from = db.Column(db.Date, nullable=True)
    amount      = db.Column(db.Numeric(12, 2), nullable=False)  # positivo ou negativo (ajuste ou estorno)
    status      = db.Column(db.String(20), nullable=False, default="a_pagar", server_default="a_pagar")
    paid_at     = db.Column(db.Date, nullable=True)
    notes       = db.Column(db.Text, nullable=True)
    original_id = db.Column(db.Integer, db.ForeignKey("commission_payments.id"), nullable=True)
    created_at  = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    # Feature 338: de que fonte a linha é. NULL = a comissão do evento (a de sempre: vendedor ou
    # responsável EducaManto, e os ajustes dela); `ORIGEM_VENDEDOR_EDUCAMANTO` = a comissão do
    # vendedor EducaManto. Cada trilha se sincroniza e se reconcilia sozinha.
    source      = db.Column(db.String(30), nullable=True)

    seller   = db.relationship("User", foreign_keys=[seller_id], lazy=True)
    event    = db.relationship(
        "CalendarEvent",
        foreign_keys=[event_id],
        backref=db.backref("commission_payments", lazy=True),
        lazy=True,
    )
    original = db.relationship("CommissionPayment", remote_side="CommissionPayment.id", lazy=True)


class SalaryPayment(db.Model):
    """Registro gerado automaticamente de pagamento de salário.

    Criado preguiçosamente ao carregar a planilha de pagamentos do mês.
    payment_type herdado do SalaryHistory vigente:
      semanal   → gerado para cada segunda-feira do mês
      quinzenal → gerado para os dias 5 e 20 do mês
    """
    __tablename__ = "salary_payments"
    __table_args__ = (
        db.Index("ix_salary_payments_user_id",   "user_id"),
        db.Index("ix_salary_payments_month_ref",  "month_ref"),
        db.UniqueConstraint("user_id", "due_date", name="uq_salary_payment_user_due"),
    )

    id                = db.Column(db.Integer, primary_key=True)
    user_id           = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    salary_history_id = db.Column(db.Integer, db.ForeignKey("salary_history.id"), nullable=True)
    due_date          = db.Column(db.Date, nullable=False)
    amount            = db.Column(db.Numeric(12, 2), nullable=False)
    payment_status    = db.Column(db.String(20), nullable=False, default="nao_pago", server_default="nao_pago")
    paid_at           = db.Column(db.Date, nullable=True)
    notes             = db.Column(db.Text, nullable=True)
    month_ref         = db.Column(db.String(7), nullable=False)  # YYYY-MM
    created_at        = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    # Adiantamento (feature 067): valor já pago antecipadamente + comprovante. Reduz o valor a
    # pagar (líquido = amount − advance_amount); NÃO reduz o custo de salário do balanço.
    advance_amount    = db.Column(db.Numeric(12, 2), nullable=True)   # legado (feature 067) — migrado p/ SalaryAdvance
    advance_proof     = db.Column(db.String(300), nullable=True)      # legado (feature 067)

    user           = db.relationship("User", backref=db.backref("salary_payments", lazy="dynamic"))
    salary_history = db.relationship("SalaryHistory", lazy=True)
    advances       = db.relationship(
        "SalaryAdvance", backref="payment", lazy=True,
        cascade="all, delete-orphan", order_by="SalaryAdvance.created_at",
    )

    @property
    def advance_total(self):
        """Soma de todos os adiantamentos deste salário (feature 089)."""
        from decimal import Decimal as _D
        return sum((a.amount or _D("0") for a in self.advances), _D("0"))


class SalaryAdvance(db.Model):
    """Um adiantamento de salário (valor + comprovante) — feature 089.

    Vários por ``SalaryPayment``; o líquido a pagar = salário − soma dos adiantamentos. Não reduz o
    custo de salário do balanço (apenas o valor a pagar).
    """
    __tablename__ = "salary_advances"
    __table_args__ = (db.Index("ix_salary_advances_payment_id", "salary_payment_id"),)

    id                = db.Column(db.Integer, primary_key=True)
    salary_payment_id = db.Column(db.Integer, db.ForeignKey("salary_payments.id"), nullable=False)
    amount            = db.Column(db.Numeric(12, 2), nullable=False)
    proof             = db.Column(db.String(300), nullable=True)
    # Data do adiantamento (feature 120) — escolhida pelo financeiro no lançamento, default
    # hoje; diferente de created_at (timestamp de quando o registro foi gravado no sistema).
    advance_date      = db.Column(db.Date, nullable=False)
    created_at        = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)


class SpecialExpense(db.Model):
    """Gasto especial/extra da empresa (figurino, escritório, marketing, etc.).

    Fluxo: qualquer colaborador registra (status 'pendente'); só impacta o balanço
    financeiro quando um super admin aprova (status 'aprovado'). O impacto ocorre no
    período/mês da `expense_date` (regime de competência). Exceções do cancelamento (feature
    306): a devolução e a multa nascem aprovadas pelo `cancel_ops`, e a devolução de evento
    cancelado não pesa na DRE pela `expense_date` — já está descontada no retido, que conta no
    mês do cancelamento.
    """
    __tablename__ = "special_expenses"
    __table_args__ = (
        db.Index("ix_special_expenses_status", "status"),
        db.Index("ix_special_expenses_expense_date", "expense_date"),
    )

    # "Devolução a cliente" (feature 224) é o dinheiro que volta para a cliente quando um evento
    # já pago é cancelado. Entra aqui, e não numa entidade própria, porque Gasto Extra já carrega
    # tudo que uma devolução precisa — aprovação, comprovante, PIX do destinatário, status de
    # pago — e já é somado pela Planilha de Pagamentos. Na feature 306, a devolução ligada a evento
    # cancelado sai dos gastos extras da DRE (o retido entra pelo mês do cancelamento) e só
    # `cancel_ops` escreve valor, data, categoria e vínculo dela (as portas de Gastos Extras travam).
    # "Multa de cancelamento" (feature 306) é a multa ao elenco do cancelado, uma por escalação;
    # sem estar na lista, a primeira edição em Gastos Extras a remapearia para "Outros".
    CATEGORIES = [
        "Figurino", "Escritório", "Marketing", "Manutenção", "Devolução a cliente",
        "Multa de cancelamento", "Outros",
    ]
    CATEGORY_DEVOLUCAO = "Devolução a cliente"
    CATEGORY_MULTA_CANCELAMENTO = "Multa de cancelamento"
    STATUSES = ["pendente", "aprovado", "rejeitado"]
    DISBURSEMENT_TYPES = ["reembolso", "fornecedor", "cliente"]

    id             = db.Column(db.Integer, primary_key=True)
    description    = db.Column(db.String(200), nullable=False)
    category       = db.Column(db.String(30), nullable=False, default="Outros")
    amount         = db.Column(db.Numeric(10, 2), nullable=False)    # valor em R$
    expense_date   = db.Column(db.Date, nullable=False)             # data do gasto (competência)
    receipt_path   = db.Column(db.String(300), nullable=True)       # ex.: "expenses/arquivo.pdf"
    status         = db.Column(db.String(20), nullable=False, default="pendente", server_default="pendente")
    notes          = db.Column(db.Text, nullable=True)             # observações / motivo da rejeição
    created_by_id  = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    created_at     = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    approved_by_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    approved_at    = db.Column(db.DateTime, nullable=True)

    # Desembolso: como o gasto será pago (entra na lista de pagamentos quando aprovado)
    disbursement_type = db.Column(db.String(20), nullable=True)   # "reembolso" | "fornecedor" | "cliente"
    reimburse_user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)  # funcionário a reembolsar
    supplier_name     = db.Column(db.String(200), nullable=True)  # nome do fornecedor
    supplier_pix      = db.Column(db.String(120), nullable=True)  # chave PIX do fornecedor
    payment_status    = db.Column(db.String(20), nullable=False, default="nao_pago", server_default="nao_pago")
    # True quando o desembolso já foi pago no ato do registro (ex.: PIX direto da conta
    # da Manto) — nunca entra na Planilha de Pagamentos, mesmo com payment_status="pago"
    # (feature 128).
    paid_at_creation  = db.Column(db.Boolean, default=False, nullable=False)

    # Fornecedor do cadastro (feature 352), só no desembolso "fornecedor". O gasto continua guardando
    # `supplier_name`/`supplier_pix`: o PIX é aquele para o qual se pagou, e a Planilha de
    # Pagamentos, a DRE e o auditor leem daqui. Renomear ou juntar no cadastro reescreve só o nome.
    # SET NULL: o fornecedor que deixa de existir nunca leva o lançamento junto.
    fornecedor_id     = db.Column(
        db.Integer, db.ForeignKey("fornecedores.id", ondelete="SET NULL"), nullable=True, index=True
    )

    # Vínculo opcional a um evento: gasto aprovado entra como custo do evento vivo
    # (lucro = venda − cachês − gastos extras aprovados dos dias vivos); a devolução e a multa de
    # um dia cancelado ficam fora do lucro do contrato (feature 306)
    event_id          = db.Column(db.Integer, db.ForeignKey("calendar_events.id"), nullable=True)

    # Vínculo opcional a um pedido de produção de figurino (feature 225). Responde "quanto custou
    # o figurino das Cartas?", que hoje exige ler oito descrições soltas e adivinhar quais são do
    # mesmo trabalho. SET NULL: apagar o pedido não pode apagar o lançamento contábil.
    figurino_producao_id = db.Column(
        db.Integer,
        db.ForeignKey("figurino_producoes.id", ondelete="SET NULL"),
        nullable=True,
    )

    # True quando um gestor (FINANCEIRO/SUPERADMIN) editou os dados do gasto na mesma operação
    # em que ele está/ficou "aprovado" (migração 179). Não é um status novo — os cálculos que já
    # filtram status=="aprovado" (DRE, planilha de pagamentos, custo de evento) continuam
    # somando esses gastos normalmente; a flag só adiciona transparência visual na tela React.
    # Na devolução de cancelado (feature 306) ela nunca acende: quem a edita é `cancel_ops`.
    approved_with_edits = db.Column(
        db.Boolean, default=False, nullable=False, server_default="false"
    )

    created_by     = db.relationship("User", foreign_keys=[created_by_id], lazy=True)
    approved_by    = db.relationship("User", foreign_keys=[approved_by_id], lazy=True)
    reimburse_user = db.relationship("User", foreign_keys=[reimburse_user_id], lazy=True)
    event          = db.relationship("CalendarEvent", foreign_keys=[event_id], lazy=True)
    figurino_producao = db.relationship(
        "FigurinoProducao", foreign_keys=[figurino_producao_id], lazy=True,
        backref=db.backref("gastos", lazy=True, order_by="SpecialExpense.expense_date"),
    )
    fornecedor = db.relationship(
        "Fornecedor", foreign_keys=[fornecedor_id], lazy=True,
        backref=db.backref("gastos", lazy=True, passive_deletes=True),
    )
    # Parcelas do pagamento (feature 353). Com parcelas, `amount` é a soma delas e a Planilha de
    # Pagamentos mostra uma linha por parcela, na data dela; a DRE segue a `expense_date`.
    # `selectin`: a lista de Gastos Extras serializa todas sem uma consulta por gasto.
    parcelas = db.relationship(
        "GastoParcela", lazy="selectin", order_by="GastoParcela.numero",
        cascade="all, delete-orphan", passive_deletes=True,
        back_populates="gasto",
    )

    @property
    def receipt_url(self):
        """URL para visualizar o comprovante, ou None se não houver."""
        if not self.receipt_path:
            return None
        return f"/uploads/{self.receipt_path}"

    @property
    def payee_name(self):
        """Nome de quem recebe o desembolso (funcionário, fornecedor ou cliente devolvida)."""
        if self.disbursement_type == "reembolso":
            return self.reimburse_user.name if self.reimburse_user else "—"
        # "cliente" (feature 224) guarda nome e PIX nos mesmos campos do fornecedor: a forma do
        # dado é idêntica (nome livre + chave PIX) e duplicar colunas só para trocar o rótulo
        # obrigaria a mexer em toda query que já lê `supplier_*`.
        if self.disbursement_type in ("fornecedor", "cliente"):
            return self.supplier_name or "—"
        return "—"

    @property
    def payee_pix(self):
        """Chave PIX do destinatário do desembolso, ou ''."""
        if self.disbursement_type == "reembolso":
            return (self.reimburse_user.pix_key or "").strip() if self.reimburse_user else ""
        if self.disbursement_type in ("fornecedor", "cliente"):
            return (self.supplier_pix or "").strip()
        return ""

    @property
    def is_devolucao_cliente(self) -> bool:
        """True se este gasto é uma devolução de dinheiro à cliente (feature 224).

        Reconhece pelo tipo de desembolso, que a tela edita e não tem uso. Não use: a devolução se
        reconhece pela categoria, pelo evento e pela aprovação — `cancel_ops.filtro_devolucao`
        (feature 306).
        """
        return self.disbursement_type == "cliente"


class GastoParcela(db.Model):
    """Uma parcela do pagamento de um gasto extra (feature 353).

    Cada parcela tem a sua data e a sua situação de pagamento: é ela, e não o gasto inteiro, que a
    Planilha de Pagamentos mostra e marca. O gasto guarda a soma em `amount` e a situação derivada
    em `payment_status` (`parcela_ops.situacao_derivada`), para quem já lê esses campos. Parcela
    paga ou "no banco" não muda pela edição do gasto.
    """

    __tablename__ = "gasto_parcelas"
    __table_args__ = (
        db.UniqueConstraint("special_expense_id", "numero", name="uq_gasto_parcelas_gasto_numero"),
        db.CheckConstraint("valor > 0", name="ck_gasto_parcelas_valor_positivo"),
        db.Index("ix_gasto_parcelas_data", "data"),
    )

    id = db.Column(db.Integer, primary_key=True)
    special_expense_id = db.Column(
        db.Integer, db.ForeignKey("special_expenses.id", ondelete="CASCADE"), nullable=False, index=True
    )
    numero = db.Column(db.Integer, nullable=False)
    data = db.Column(db.Date, nullable=False)
    valor = db.Column(db.Numeric(10, 2), nullable=False)
    payment_status = db.Column(db.String(20), nullable=False, default="nao_pago", server_default="nao_pago")
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    gasto = db.relationship("SpecialExpense", back_populates="parcelas")


class Fornecedor(db.Model):
    """Fornecedor do cadastro usado no preenchimento dos gastos extras (feature 352).

    Nasce de três jeitos: pela importação dos gastos antigos (migration `f352a1b2c3d4`, sem
    `criado_por`), pelo próprio gasto quando o nome digitado não existe, ou pela tela do Financeiro.
    ``nome_normalizado`` (sem acento, minúsculas, pontuação vira espaço — `fornecedor_ops.
    normalizar_nome`) é ÚNICO: é o banco, não a tela, que impede "ADAO" e "Adão" de virarem dois.
    O PIX daqui só PREENCHE o gasto; o gasto guarda o seu (`SpecialExpense.supplier_pix`).
    """

    __tablename__ = "fornecedores"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(200), nullable=False)
    nome_normalizado = db.Column(db.String(200), nullable=False, unique=True)
    pix = db.Column(db.String(120), nullable=True)
    categoria_padrao = db.Column(db.String(30), nullable=True)
    # Arquivado some das sugestões; o gasto que digitar o nome dele ainda liga (não nasce duplicado).
    ativo = db.Column(db.Boolean, nullable=False, default=True, server_default="true")
    criado_por_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    criado_por = db.relationship("User", foreign_keys=[criado_por_id], lazy=True)


class RecurringExpense(db.Model):
    """Gasto recorrente da empresa (feature 110): conta de luz, advogado, assinaturas.

    Diferente do gasto extra (``SpecialExpense``): não passa por aprovação, é restrito a
    FINANCEIRO/SUPERADMIN e repete todo mês. Três tipos:

    - ``variavel``: valor muda dentro de uma faixa (``amount_min``–``amount_max``); a partir
      do ``due_day`` a home alerta até o lançamento do mês ser preenchido e pago.
    - ``debito_automatico``: valor fixo debitado sozinho — lançamento mensal automático
      "registrado", sem ação de pagamento.
    - ``assinatura``: valor fixo no cartão de crédito (``card_name``) — idem.
    """
    __tablename__ = "recurring_expenses"

    # Feature 121: "programado" não segue ciclo automático — parcelas com data e valor
    # próprios, criadas de uma vez no cadastro (ver RecurringExpenseEntry).
    TYPES = ["variavel", "debito_automatico", "assinatura", "programado"]
    TYPE_LABELS = {
        "variavel": "Conta variável",
        "debito_automatico": "Débito automático",
        "assinatura": "Assinatura (cartão)",
        "programado": "Pagamento programado",
    }
    # Feature 112: frequência da cobrança.
    FREQUENCIES = ["mensal", "semanal", "quinzenal", "anual"]
    FREQUENCY_LABELS = {
        "mensal": "Mensal",
        "semanal": "Semanal",
        "quinzenal": "Quinzenal",
        "anual": "Anual",
    }
    # Feature 113: dia da semana da cobrança semanal (índice = weekday() do Python).
    WEEKDAY_LABELS = ["segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo"]

    id            = db.Column(db.Integer, primary_key=True)
    name          = db.Column(db.String(200), nullable=False)
    expense_type  = db.Column(db.String(20), nullable=False)
    amount        = db.Column(db.Numeric(10, 2), nullable=True)   # valor fixo (fixos)
    amount_min    = db.Column(db.Numeric(10, 2), nullable=True)   # faixa esperada (variável)
    amount_max    = db.Column(db.Numeric(10, 2), nullable=True)
    due_day       = db.Column(db.Integer, nullable=False)         # 1–31; clampado no fim do mês
    default_pix   = db.Column(db.String(120), nullable=True)
    card_name     = db.Column(db.String(100), nullable=True)      # assinaturas
    notes         = db.Column(db.Text, nullable=True)
    is_active     = db.Column(db.Boolean, nullable=False, default=True, server_default="1")
    # Feature 112: frequência da cobrança e vigência (end_date NULL = eterna).
    frequency     = db.Column(db.String(20), nullable=False, default="mensal", server_default="mensal")
    start_date    = db.Column(db.Date, nullable=False, default=lambda: datetime.utcnow().date())
    end_date      = db.Column(db.Date, nullable=True)
    # Feature 113: dia da semana (0=segunda … 6=domingo) — só para frequência semanal.
    weekday       = db.Column(db.Integer, nullable=True)
    created_by_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    created_at    = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    created_by = db.relationship("User", foreign_keys=[created_by_id], lazy=True)
    entries    = db.relationship(
        "RecurringExpenseEntry", backref="recurring", lazy=True,
        order_by="RecurringExpenseEntry.month_ref.desc()",
    )

    @property
    def is_fixed(self) -> bool:
        """True para tipos de valor fixo (débito automático/assinatura)."""
        return self.expense_type in ("debito_automatico", "assinatura")

    @property
    def expected_label(self) -> str | None:
        """Rótulo da referência da conta variável (feature 111): faixa ou valor exato.

        Variável com ``amount`` preenchido = valor exato esperado; com min/max = faixa;
        sem nada = None (sem referência). Não se aplica aos tipos fixos.
        """
        if self.expense_type != "variavel":
            return None
        from app.money import format_brl
        if self.amount is not None:
            return f"esperado {format_brl(self.amount, prefix=True)}"
        if self.amount_min is not None or self.amount_max is not None:
            lo = format_brl(self.amount_min or 0, prefix=True)
            hi = format_brl(self.amount_max or 0, prefix=True)
            return f"faixa {lo} – {hi}"
        return None

    @property
    def parcelas_summary(self) -> str:
        """Resumo do pagamento programado (feature 121): "N parcelas · R$ total"."""
        from app.money import format_brl
        n = len(self.entries)
        total = sum((e.amount or 0 for e in self.entries), 0)
        plural = "s" if n != 1 else ""
        return f"{n} parcela{plural} · {format_brl(total, prefix=True)} no total"

    def occurrences_in_month(self, year: int, month: int) -> int:
        """Quantas cobranças a conta tem no mês (feature 112). 0 = fora do ciclo/vigência.

        Regras: fora de [start_date, end_date] → 0; anual → 1 só no mês de aniversário da
        data de início; quinzenal → janelas 1–15 e 16–fim que intersectam a vigência no mês;
        semanal → nº de ocorrências do dia da semana da data de início dentro da interseção
        mês × vigência; mensal → 1.
        """
        import calendar as cal_mod
        from datetime import date as _date
        _, last_day = cal_mod.monthrange(year, month)
        month_start = _date(year, month, 1)
        month_end = _date(year, month, last_day)
        if self.start_date and self.start_date > month_end:
            return 0
        if self.end_date and self.end_date < month_start:
            return 0
        lo = max(month_start, self.start_date or month_start)
        hi = min(month_end, self.end_date or month_end)
        freq = self.frequency or "mensal"
        if freq == "anual":
            anchor = self.start_date or month_start
            return 1 if month == anchor.month else 0
        if freq == "quinzenal":
            n = 0
            if lo.day <= 15 and hi.day >= 1:          # janela 1–15 intersecta a vigência
                n += 1
            if hi.day >= 16:                          # janela 16–fim intersecta a vigência
                n += 1
            return n
        if freq == "semanal":
            return sum(
                1 for d in range(lo.day, hi.day + 1)
                if _date(year, month, d).weekday() == self.anchor_weekday
            )
        return 1

    @property
    def anchor_weekday(self) -> int:
        """Dia da semana da cobrança semanal (feature 113): escolhido, ou o da data de início."""
        if self.weekday is not None:
            return self.weekday
        return self.start_date.weekday() if self.start_date else 0

    @property
    def dia_label(self) -> str:
        """Rótulo do "dia" da conta: "dia N" ou, na semanal, "toda semana (quarta)"."""
        if self.frequency == "semanal":
            return f"toda semana ({self.WEEKDAY_LABELS[self.anchor_weekday]})"
        return f"dia {self.due_day}"

    @property
    def vigencia_label(self) -> str:
        """Rótulo da vigência: "desde dd/mm/aaaa" + "até dd/mm/aaaa" ou "eterna"."""
        desde = self.start_date.strftime("%d/%m/%Y") if self.start_date else "—"
        if self.end_date:
            return f"desde {desde} até {self.end_date.strftime('%d/%m/%Y')}"
        return f"desde {desde} · eterna"


class RecurringExpenseEntry(db.Model):
    """Lançamento mensal de um gasto recorrente (feature 110) — um por conta/mês.

    Estados: ``a_pagar`` (variável preenchida, entra na planilha de pagamentos) → ``no_banco``
    (enviado ao banco, aguardando compensação — feature 199) → ``pago``; ``registrado`` (fixos,
    criado automaticamente, nunca vira pendência); ``pulado`` (variável cujo boleto não veio no
    mês — sem valor). "Aguardando valor" não é linha no banco: é a ausência de lançamento no mês
    para conta variável ativa.
    """
    __tablename__ = "recurring_expense_entries"
    __table_args__ = (
        # Sem UNIQUE (recurring_id, month_ref) de propósito: a migration d5e6f7a8b9c0 (feature 121,
        # pagamento programado) derrubou `uq_recurring_entry_month` para permitir 2 lançamentos por
        # conta/mês. Declarar a restrição aqui (como ficou até a 271) faria um `flask db migrate`
        # recriá-la — e o `flask db upgrade` do startCommand falharia em produção nas contas que
        # já têm dois. A corrida da geração é tratada por advisory lock em `gastos_ops`.
        db.Index("ix_recurring_entries_month_ref", "month_ref"),
        db.Index("ix_recurring_entries_status", "status"),
    )

    STATUSES = ["a_pagar", "no_banco", "pago", "registrado", "pulado"]

    id           = db.Column(db.Integer, primary_key=True)
    recurring_id = db.Column(db.Integer, db.ForeignKey("recurring_expenses.id"), nullable=False)
    month_ref    = db.Column(db.String(7), nullable=False)   # "YYYY-MM"
    amount       = db.Column(db.Numeric(10, 2), nullable=True)  # NULL só em "pulado"
    pix          = db.Column(db.String(120), nullable=True)
    due_date     = db.Column(db.Date, nullable=True)
    status       = db.Column(db.String(20), nullable=False, default="a_pagar")
    filled_by_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    filled_at    = db.Column(db.DateTime, nullable=True)
    paid_at      = db.Column(db.Date, nullable=True)
    created_at   = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    filled_by = db.relationship("User", foreign_keys=[filled_by_id], lazy=True)

    @property
    def out_of_range(self) -> bool:
        """True se o valor preenchido fugiu da referência da conta (só destaque visual).

        Feature 111: a referência da conta variável pode ser uma faixa (min–max) ou um
        valor exato esperado (``recurring.amount``) — qualquer diferença do exato destaca.
        """
        if self.amount is None or not self.recurring:
            return False
        if self.recurring.expense_type == "variavel" and self.recurring.amount is not None:
            return self.amount != self.recurring.amount
        lo, hi = self.recurring.amount_min, self.recurring.amount_max
        if lo is not None and self.amount < lo:
            return True
        return hi is not None and self.amount > hi


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# ══════════════════════════════════════════════════════════════════
#  EducaManto — Motor de Orçamentos por Pacote
# ══════════════════════════════════════════════════════════════════

class EducaMantoMusical(db.Model):
    """Musical do EducaManto (feature 235) — substitui o antigo pacote por nível.

    Uma linha por espetáculo (ex.: Uma Aventura Animal). Os antigos níveis
    Master/Intermediário/Econômica viraram RESPONSABILIDADES escolhidas por orçamento
    (som/iluminação/alimentação por conta da Manto ou da contratante); os custos de
    cada bloco vivem em colunas próprias e só entram na conta quando o bloco é da Manto.
    Cenário saiu na 4ª rodada: não há custo adicional nem diferença Manto×contratante hoje.
    Ids preservados dos pacotes Master de origem (o "Recalcular" de snapshots antigos depende).
    """
    __tablename__ = "educamanto_musicals"

    id              = db.Column(db.Integer, primary_key=True)
    name            = db.Column(db.String(200), nullable=False)
    # Equipe declarada do musical (aparece no PDF e deriva os headcounts). Regra do dono
    # (4ª rodada): personagens = Cara Limpa + Bonecos (+ Papai Noel); produção = item
    # "Produção" — Cenógrafo/Maquiador ficam fora das contagens.
    num_personagens = db.Column(db.Integer, nullable=False, default=0, server_default="0")
    num_producao    = db.Column(db.Integer, nullable=False, default=0, server_default="0")
    # Nº de ensaios do pacote — mínimo de negócio 2 (validação em musical_ops).
    num_ensaios     = db.Column(db.Integer, nullable=False, default=2, server_default="2")
    margin_1s       = db.Column(db.Float, nullable=False, default=1.41)
    margin_2s       = db.Column(db.Float, nullable=False, default=1.70)
    margin_1s_days  = db.Column(db.Float, nullable=False, default=1.50)
    margin_2s_days  = db.Column(db.Float, nullable=False, default=1.80)
    # Default 3 = paridade com produção (todos os musicais reais usam 3; o default antigo 2
    # fazia pacote novo nascer descontando diferente dos existentes).
    discount_days    = db.Column(db.Integer, nullable=False, default=3)
    discount_pct     = db.Column(db.Float, nullable=False, default=0.05)
    # Cachê do ensemble (figurante extra) por cenário — somado por ensemble no orçamento.
    ensemble_1s      = db.Column(db.Float, nullable=False, default=350, server_default="350")
    ensemble_2s      = db.Column(db.Float, nullable=False, default=600, server_default="600")
    ensemble_1s_days = db.Column(db.Float, nullable=False, default=300, server_default="300")
    ensemble_2s_days = db.Column(db.Float, nullable=False, default=550, server_default="550")
    # Som/iluminação NÃO ficam aqui: são a tabela única por combinação em
    # `pricing_config['educamanto_som_luz']` (3ª rodada, valores reais — os preços não são
    # aditivos e a equipe técnica já está dentro). Cenário não tem custo (4ª rodada).
    # Alimentação do DIA DO EVENTO, POR PESSOA (headcount do evento) — migrada do item
    # "Catering apresentação" (55 em 1 sessão, 73 em 2 sessões; diárias usam os mesmos valores).
    custo_alimentacao_1s = db.Column(db.Float, nullable=False, default=55, server_default="55")
    custo_alimentacao_2s = db.Column(db.Float, nullable=False, default=73, server_default="73")
    # Custos POR PESSOA POR ENSAIO (headcount de ensaio × num_ensaios) — migrados dos itens
    # "Catering ensaio" (28) e "Ajuda de custo ensaio" (50).
    custo_catering_ensaio_pp = db.Column(db.Float, nullable=False, default=28, server_default="28")
    custo_ajuda_ensaio_pp    = db.Column(db.Float, nullable=False, default=50, server_default="50")
    created_at       = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    items = db.relationship(
        "EducaMantoMusicalItem",
        backref="musical",
        cascade="all, delete-orphan",
        lazy=True,
        order_by="EducaMantoMusicalItem.sort_order",
    )

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "num_personagens": self.num_personagens,
            "num_producao": self.num_producao,
            "num_ensaios": self.num_ensaios,
            "margin_1s": self.margin_1s,
            "margin_2s": self.margin_2s,
            "margin_1s_days": self.margin_1s_days,
            "margin_2s_days": self.margin_2s_days,
            "discount_days": self.discount_days,
            "discount_pct": self.discount_pct,
            "ensemble_1s": self.ensemble_1s,
            "ensemble_2s": self.ensemble_2s,
            "ensemble_1s_days": self.ensemble_1s_days,
            "ensemble_2s_days": self.ensemble_2s_days,
            "custo_alimentacao_1s": self.custo_alimentacao_1s,
            "custo_alimentacao_2s": self.custo_alimentacao_2s,
            "custo_catering_ensaio_pp": self.custo_catering_ensaio_pp,
            "custo_ajuda_ensaio_pp": self.custo_ajuda_ensaio_pp,
            "items": [item.to_dict() for item in self.items],
        }

    def to_dict_basico(self) -> dict:
        """Payload SEM custos/margens — listagem da calculadora e visão de papel não-superadmin."""
        return {
            "id": self.id,
            "name": self.name,
            "num_personagens": self.num_personagens,
            "num_producao": self.num_producao,
            "num_ensaios": self.num_ensaios,
        }


class EducaMantoMusicalItem(db.Model):
    """Linha de custo sempre inclusa de um musical (elenco, produção, gráfica…)."""
    __tablename__ = "educamanto_musical_items"

    id           = db.Column(db.Integer, primary_key=True)
    musical_id   = db.Column(db.Integer, db.ForeignKey("educamanto_musicals.id"), nullable=False)
    name         = db.Column(db.String(200), nullable=False)
    qty          = db.Column(db.Integer, nullable=False, default=1)
    cost_1s      = db.Column(db.Float, nullable=False, default=0)
    cost_2s      = db.Column(db.Float, nullable=False, default=0)
    cost_1s_days = db.Column(db.Float, nullable=False, default=0)
    cost_2s_days = db.Column(db.Float, nullable=False, default=0)
    sort_order   = db.Column(db.Integer, nullable=False, default=0)
    # Quanto a quantidade do item cresce por ensemble adicionado (0 = não cresce).
    ensemble_add = db.Column(db.Integer, nullable=False, default=0, server_default="0")

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "qty": self.qty,
            "cost_1s": self.cost_1s,
            "cost_2s": self.cost_2s,
            "cost_1s_days": self.cost_1s_days,
            "cost_2s_days": self.cost_2s_days,
            "ensemble_add": self.ensemble_add,
        }


class EducaMantoQuote(db.Model):
    """Orçamento PDF gerado no EducaManto (feature 077) — histórico por usuário.

    Guarda um instantâneo (``snapshot``) da configuração e dos valores por pacote no momento da
    geração, para reproduzir o mesmo PDF depois (valores congelados, como o histórico da calculadora).
    """
    __tablename__ = "educamanto_quotes"
    __table_args__ = (
        db.Index("ix_educamanto_quotes_user_id", "user_id"),
    )

    id             = db.Column(db.Integer, primary_key=True)
    user_id        = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    created_at     = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    client_name    = db.Column(db.String(200), nullable=True)
    packages_label = db.Column(db.String(300), nullable=True)   # nomes p/ a lista do histórico
    snapshot       = db.Column(db.Text, nullable=True)          # JSON: dias/ensemble/transporte + pacotes

    user = db.relationship("User", lazy=True)


class ImportState(db.Model):
    __tablename__ = "import_state"

    id = db.Column(db.Integer, primary_key=True)
    key = db.Column(db.String(60), unique=True, nullable=False)  # ex: "talents_form"
    last_row = db.Column(db.Integer, default=1, nullable=False)  # começa 1 (header)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    last_checked_at = db.Column(db.DateTime, nullable=True)
    last_import_count = db.Column(db.Integer, default=0, nullable=False)


class OrcamentoHistory(db.Model):
    """Histórico de orçamentos gerados, persistido por usuário."""
    __tablename__ = "orcamento_history"
    __table_args__ = (
        db.Index("ix_orcamento_history_user_id", "user_id"),
    )

    id             = db.Column(db.Integer, primary_key=True)
    user_id        = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    created_at     = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    client_name    = db.Column(db.String(200), nullable=True)
    event_location = db.Column(db.String(300), nullable=True)
    event_date     = db.Column(db.String(20), nullable=True)   # ISO date string
    total_1h       = db.Column(db.Numeric(10, 2), nullable=True)
    total_2h       = db.Column(db.Numeric(10, 2), nullable=True)
    total_3h       = db.Column(db.Numeric(10, 2), nullable=True)  # feature 098
    total_4h       = db.Column(db.Numeric(10, 2), nullable=True)
    has_show       = db.Column(db.Boolean, default=False, nullable=False)
    form_snapshot  = db.Column(db.Text, nullable=True)  # JSON com todo o estado do form
    # Snapshot do RESULTADO (totais, multiplicadores, mensagem) — congela o orçamento:
    # "Ver" mostra exatamente o que foi cotado, imune a mudanças de preço posteriores.
    result_snapshot = db.Column(db.Text, nullable=True)  # JSON do quote gerado
    # Feature 333: a ficha da cliente, gravada no primeiro envio pela conversa e nunca trocada por
    # envio seguinte. Apagada a ficha, fica vazio.
    client_id = db.Column(
        db.Integer, db.ForeignKey("clients.id", ondelete="SET NULL"), nullable=True, index=True
    )
    # Feature 348: a conversa do primeiro envio e o contato de origem daquele momento, congelados
    # (`conversas/origem_ops.ligar_orcamento`). O evento criado a partir do orçamento herda os dois.
    conversa_id = db.Column(
        db.Integer, db.ForeignKey("conversas.id", ondelete="SET NULL"), nullable=True, index=True
    )
    origem_contato_id = db.Column(
        db.Integer, db.ForeignKey("conversa_anuncios.id", ondelete="SET NULL"), nullable=True
    )

    user = db.relationship("User", lazy=True)
    cliente = db.relationship("Client", foreign_keys=[client_id], lazy=True)


# ══════════════════════════════════════════════════════════════════
#  Avaliações de eventos (via portal do artista)
# ══════════════════════════════════════════════════════════════════

class EventRating(db.Model):
    """Avaliação geral de um evento, submetida pelo talento via portal."""
    __tablename__ = "event_ratings"
    __table_args__ = (
        db.UniqueConstraint("event_id", "talent_id", name="uq_event_rating"),
        db.Index("ix_event_ratings_event_id",  "event_id"),
        db.Index("ix_event_ratings_talent_id", "talent_id"),
    )

    id                  = db.Column(db.Integer, primary_key=True)
    event_id            = db.Column(db.Integer, db.ForeignKey("calendar_events.id"), nullable=False)
    talent_id           = db.Column(db.Integer, db.ForeignKey("talents.id"), nullable=False)
    score               = db.Column(db.Integer, nullable=False)   # 1–5
    comment             = db.Column(db.Text, nullable=True)
    submitted_at        = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    detail_submitted_at = db.Column(db.DateTime, nullable=True)   # quando etapa 2 foi enviada
    edited_at           = db.Column(db.DateTime, nullable=True)   # última edição após o envio
    edit_count          = db.Column(db.Integer, nullable=False, default=0, server_default="0")

    event       = db.relationship("CalendarEvent", lazy=True)
    talent      = db.relationship("Talent", foreign_keys=[talent_id], lazy=True)
    sub_ratings = db.relationship(
        "EventSubRating", backref="rating", lazy=True, cascade="all, delete-orphan"
    )
    versions    = db.relationship(
        "EventRatingVersion", backref="rating", lazy=True,
        cascade="all, delete-orphan", order_by="EventRatingVersion.replaced_at.desc()",
    )


class EventSubRating(db.Model):
    """Sub-avaliação por categoria dentro de um EventRating."""
    __tablename__ = "event_sub_ratings"
    __table_args__ = (
        db.Index("ix_event_sub_ratings_rating_id", "rating_id"),
        db.Index("ix_event_sub_ratings_subject",   "subject_talent_id"),
    )

    id                = db.Column(db.Integer, primary_key=True)
    rating_id         = db.Column(db.Integer, db.ForeignKey("event_ratings.id"), nullable=False)
    category          = db.Column(db.String(20), nullable=False)
    # category: 'som' | 'figurino' | 'texto' | 'coordenacao' | 'maquiagem' | 'artista'
    subject_talent_id = db.Column(db.Integer, db.ForeignKey("talents.id"), nullable=True)
    # null para categorias gerais (som, figurino, texto); preenchido para avaliações de pessoa
    score             = db.Column(db.Integer, nullable=False)    # 1–5
    comment           = db.Column(db.Text, nullable=True)

    subject_talent = db.relationship("Talent", foreign_keys=[subject_talent_id], lazy=True)


class EventRatingVersion(db.Model):
    """Versão anterior de uma avaliação, guardada quando ela é editada (substituída).

    snapshot: JSON com {score, comment, subs:[{category, subject_talent_id, score, comment}]}
    do estado que deixou de ser vigente.
    """
    __tablename__ = "event_rating_versions"
    __table_args__ = (
        db.Index("ix_event_rating_versions_rating_id", "rating_id"),
    )

    id          = db.Column(db.Integer, primary_key=True)
    rating_id   = db.Column(db.Integer, db.ForeignKey("event_ratings.id"), nullable=False)
    snapshot    = db.Column(db.Text, nullable=False)              # JSON
    replaced_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    @property
    def data(self) -> dict:
        """Snapshot desserializado."""
        import json as _json
        try:
            return _json.loads(self.snapshot)
        except (ValueError, TypeError):
            return {}


class ClientFeedback(db.Model):
    """Avaliação da cliente sobre a experiência com a equipe da Manto (feature 130).

    Distinta de ``EventRating`` (avaliação do artista sobre o evento, via portal do
    talento, com login): aqui quem avalia é a cliente, sem login, através do link público
    gerado a partir de ``CalendarEvent.feedback_token``. Sem identificação de quem
    responde, então cada envio vira uma linha própria — não há "atualizar" uma avaliação
    anterior.
    """
    __tablename__ = "client_feedbacks"
    __table_args__ = (
        db.Index("ix_client_feedbacks_event_id", "event_id"),
    )

    id           = db.Column(db.Integer, primary_key=True)
    event_id     = db.Column(db.Integer, db.ForeignKey("calendar_events.id"), nullable=False)
    score        = db.Column(db.Integer, nullable=False)  # 1–5
    tags         = db.Column(db.Text, nullable=True)      # JSON: lista de cards marcados
    comment      = db.Column(db.Text, nullable=True)
    # Nome de quem respondeu (feature 132) — obrigatório no formulário público a partir
    # dessa feature; nulo em avaliações enviadas antes dela (nunca retroativamente exigido).
    client_name  = db.Column(db.String(200), nullable=True)
    submitted_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    event = db.relationship("CalendarEvent", lazy=True)

    @property
    def tags_list(self) -> list[str]:
        """Cards marcados, desserializados."""
        import json as _json
        try:
            return _json.loads(self.tags) if self.tags else []
        except (ValueError, TypeError):
            return []


class SyncLog(db.Model):
    """Log global de sincronização da agenda — persiste mesmo após exclusão do evento."""
    __tablename__ = "sync_logs"
    __table_args__ = (
        db.Index("ix_sync_logs_created_at", "created_at"),
    )

    id              = db.Column(db.Integer, primary_key=True)
    created_at      = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    # action: 'google_created' | 'platform_created' | 'google_updated' | 'auto_deleted' | 'manual_deleted'
    action          = db.Column(db.String(30), nullable=False)
    event_title     = db.Column(db.String(300), nullable=True)
    google_event_id = db.Column(db.String(200), nullable=True)
    event_id        = db.Column(db.Integer, nullable=True)   # sem FK — evento pode ter sido deletado
    details         = db.Column(db.Text, nullable=True)      # mudanças ou motivo
    actor           = db.Column(db.String(120), nullable=True)  # "Sistema" ou nome do usuário


class ReviewSpace(db.Model):
    """Espaço de revisão de mídia estilo Vimeo Review (feature 088)."""
    __tablename__ = "review_spaces"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)
    created_by = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    creator = db.relationship("User", lazy=True, foreign_keys=[created_by])
    assets = db.relationship(
        "ReviewAsset", backref="space", lazy=True,
        cascade="all, delete-orphan", order_by="ReviewAsset.position",
    )
    reviewers = db.relationship(
        "ReviewReviewer", backref="space", lazy=True, cascade="all, delete-orphan",
    )

    @property
    def reviewer_ids(self) -> set:
        return {r.user_id for r in self.reviewers}


class ReviewAsset(db.Model):
    """Material (vídeo/áudio/imagem/PDF) dentro de um espaço de revisão (feature 088)."""
    __tablename__ = "review_assets"
    __table_args__ = (db.Index("ix_review_assets_space_id", "space_id"),)

    id = db.Column(db.Integer, primary_key=True)
    space_id = db.Column(db.Integer, db.ForeignKey("review_spaces.id"), nullable=False)
    file_path = db.Column(db.String(400), nullable=False)   # URL no nosso armazenamento
    original_name = db.Column(db.String(300), nullable=True)
    media_type = db.Column(db.String(10), nullable=False)   # 'video' | 'audio' | 'image' | 'pdf'
    position = db.Column(db.Integer, default=0, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    # Arquivos temporários (feature 090): expiram em 7 dias; o arquivo é removido do armazenamento
    # (registro e comentários permanecem). 'finalized' = aprovado pelo criador (arquivo removido na hora).
    expires_at   = db.Column(db.DateTime, nullable=True)
    finalized_at = db.Column(db.DateTime, nullable=True)
    file_removed = db.Column(db.Boolean, default=False, nullable=False, server_default="0")
    version      = db.Column(db.Integer, default=1, nullable=False, server_default="1")
    # Quem enviou a versão ATUAL do arquivo (feature 104) — copiado para o snapshot na substituição.
    uploaded_by  = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    # Status de aprovação (feature 182): 'em_revisao' | 'aprovado' | 'precisa_ajustes' | 'rejeitado'.
    # Redefinido para 'em_revisao' a cada nova versão enviada (ver review_ops.replace_asset).
    status = db.Column(db.String(20), nullable=False, default="em_revisao", server_default="em_revisao")

    uploader = db.relationship("User", lazy=True, foreign_keys=[uploaded_by])
    comments = db.relationship(
        "ReviewComment", backref="asset", lazy=True,
        cascade="all, delete-orphan", order_by="ReviewComment.created_at",
    )
    versions = db.relationship(
        "ReviewAssetVersion", backref="asset", lazy=True,
        cascade="all, delete-orphan", order_by="ReviewAssetVersion.version_number",
    )

    @property
    def is_available(self) -> bool:
        """True se o arquivo ainda está no armazenamento (não expirado nem finalizado)."""
        return not self.file_removed

    @property
    def days_left(self):
        """Dias restantes (arredondados p/ cima) até a expiração; None se sem prazo/removido."""
        if self.file_removed or not self.expires_at:
            return None
        import math
        secs = (self.expires_at - datetime.utcnow()).total_seconds()
        return math.ceil(secs / 86400) if secs > 0 else 0

    @property
    def history(self) -> list:
        """Snapshots de versões anteriores, da mais recente para a mais antiga."""
        return sorted(self.versions, key=lambda v: v.version_number, reverse=True)


class ReviewAssetVersion(db.Model):
    """Snapshot de uma versão ANTERIOR de um material de revisão (feature 104).

    Criado no momento da substituição do arquivo: a versão atual continua vivendo no próprio
    ``ReviewAsset``; aqui fica o histórico navegável. O arquivo do snapshot herda o
    ``expires_at`` que tinha quando era atual (não renova) e é removido pelo cleanup da
    feature 090 quando vence.
    """
    __tablename__ = "review_asset_versions"
    __table_args__ = (db.Index("ix_review_asset_versions_asset_id", "asset_id"),)

    id = db.Column(db.Integer, primary_key=True)
    asset_id = db.Column(db.Integer, db.ForeignKey("review_assets.id"), nullable=False)
    version_number = db.Column(db.Integer, nullable=False)  # número que tinha quando era atual
    file_path = db.Column(db.String(400), nullable=False)
    original_name = db.Column(db.String(300), nullable=True)
    uploaded_by = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    expires_at = db.Column(db.DateTime, nullable=True)
    file_removed = db.Column(db.Boolean, default=False, nullable=False, server_default="0")

    uploader = db.relationship("User", lazy=True, foreign_keys=[uploaded_by])

    @property
    def is_available(self) -> bool:
        """True se o arquivo do snapshot ainda está no armazenamento."""
        return not self.file_removed


class ReviewReviewer(db.Model):
    """Usuário autorizado a revisar um espaço (feature 088)."""
    __tablename__ = "review_reviewers"
    __table_args__ = (
        db.UniqueConstraint("space_id", "user_id", name="uq_review_reviewer"),
        db.Index("ix_review_reviewers_space_id", "space_id"),
    )

    id = db.Column(db.Integer, primary_key=True)
    space_id = db.Column(db.Integer, db.ForeignKey("review_spaces.id"), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    user = db.relationship("User", lazy=True, foreign_keys=[user_id])


class ReviewComment(db.Model):
    """Comentário ancorado num material (feature 088).

    Âncora conforme o tipo: ``timecode`` (segundos) em vídeo/áudio; ``page`` em PDF;
    ``pos_x``/``pos_y`` (0–1, relativos) em imagem.
    """
    __tablename__ = "review_comments"
    __table_args__ = (db.Index("ix_review_comments_asset_id", "asset_id"),)

    id = db.Column(db.Integer, primary_key=True)
    asset_id = db.Column(db.Integer, db.ForeignKey("review_assets.id"), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    body = db.Column(db.Text, nullable=False)
    timecode = db.Column(db.Float, nullable=True)   # segundos (vídeo/áudio)
    page = db.Column(db.Integer, nullable=True)     # página (PDF)
    pos_x = db.Column(db.Float, nullable=True)       # 0–1 (imagem)
    pos_y = db.Column(db.Float, nullable=True)       # 0–1 (imagem)
    resolved = db.Column(db.Boolean, default=False, nullable=False, server_default="0")
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    # Feature 104: versão do material vigente quando o comentário foi criado, e registro
    # transparente de conclusão (quem concluiu e quando — visível a todos os envolvidos).
    version_number = db.Column(db.Integer, default=1, nullable=False, server_default="1")
    resolved_by = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    resolved_at = db.Column(db.DateTime, nullable=True)

    user = db.relationship("User", lazy=True, foreign_keys=[user_id])
    resolver = db.relationship("User", lazy=True, foreign_keys=[resolved_by])


class EventAcrescimo(db.Model):
    """Acréscimo tipado de um evento/orçamento (feature 099).

    Cada acréscimo tem um ``tipo`` (lista fixa + BV + Outro) e um valor em R$ ou %. O valor efetivo em
    reais fica congelado em ``amount_brl`` (fonte estável para lucro/comissão/pagamento). O tipo **BV** é
    um repasse: não é lucro da Manto nem entra na comissão da vendedora, e vira um pagamento (com PIX do
    recebedor) na planilha de pagamentos.
    """

    __tablename__ = "event_acrescimos"
    __table_args__ = (db.Index("ix_event_acrescimos_event_id", "event_id"),)

    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(db.Integer, db.ForeignKey("calendar_events.id"), nullable=False)
    tipo = db.Column(db.String(40), nullable=False)
    descricao = db.Column(db.String(200), nullable=True)   # usado quando tipo = "Outro"
    is_percent = db.Column(db.Boolean, nullable=False, default=False, server_default="0")
    value = db.Column(db.Numeric(12, 2), nullable=True)     # número informado (R$ ou % base)
    amount_brl = db.Column(db.Numeric(12, 2), nullable=True)  # valor efetivo em R$ (congelado no save)
    is_bv = db.Column(db.Boolean, nullable=False, default=False, server_default="0")

    # Dados do repasse BV (preenchidos na tela comercial do evento)
    bv_recipient = db.Column(db.String(200), nullable=True)
    bv_pix = db.Column(db.String(140), nullable=True)
    bv_payment_status = db.Column(db.String(20), nullable=False, default="nao_pago",
                                  server_default="nao_pago")

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    @property
    def display_label(self) -> str:
        """Rótulo do acréscimo: a descrição (para 'Outro') ou o próprio tipo."""
        if self.tipo == "Outro" and self.descricao:
            return self.descricao
        return self.tipo


class EventClient(db.Model):
    """Associação evento↔cliente com tipo de relação (feature 100).

    Um evento pode ter vários clientes (contratante, assessora, mãe/pai, familiar, outros). Substitui o
    vínculo único ``CalendarEvent.client_id`` como fonte de verdade; ``client_id`` é mantido de forma
    denormalizada apontando para o contratante (compat com telas que mostram "o cliente").
    """

    __tablename__ = "event_clients"
    __table_args__ = (
        db.Index("ix_event_clients_event_id", "event_id"),
        db.Index("ix_event_clients_client_id", "client_id"),
    )

    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(db.Integer, db.ForeignKey("calendar_events.id"), nullable=False)
    client_id = db.Column(db.Integer, db.ForeignKey("clients.id"), nullable=False)
    relationship_type = db.Column(db.String(30), nullable=False, default="Contratante",
                                  server_default="Contratante")
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    client = db.relationship("Client", lazy=True, foreign_keys=[client_id])


class Client(db.Model):
    """Cliente da base de relacionamento/marketing (feature 094).

    Importado do Kommo CRM (CSV) ou criado manualmente pelo vendedor. A identidade é o **telefone
    normalizado** (``phone``, só dígitos) — chave única usada para deduplicar a base. Um cliente
    relaciona-se a zero ou mais ``CalendarEvent`` via ``CalendarEvent.client_id``.
    """

    __tablename__ = "clients"
    __table_args__ = (
        db.Index("ix_clients_name", "name"),
    )

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    # telefone normalizado (apenas dígitos, com DDI/DDD) — chave de identidade/dedup
    phone = db.Column(db.String(20), nullable=False, unique=True, index=True)
    phone_display = db.Column(db.String(30), nullable=True)  # telefone como exibir/formatar
    email = db.Column(db.String(200), nullable=True)
    company = db.Column(db.String(200), nullable=True)
    # CPF (pessoa física) / CNPJ (empresa) e endereço — texto livre, como capturado no
    # formulário de pré-contrato (feature 119) ou digitado manualmente na ficha do cliente.
    cpf = db.Column(db.String(20), nullable=True)
    cnpj = db.Column(db.String(20), nullable=True)
    address = db.Column(db.Text, nullable=True)

    # Valores em circulação: 'kommo_import' (importador), 'whatsform_import' (carga histórica),
    # 'formulario' (criado a partir de uma resposta, feature 266), 'conversa' (criado pela conversa,
    # feature 333) e 'manual' (digitado na tela).
    # Chave nova aqui exige entrada no mapa de `client_ops.client_metrics` — lá o `get` tem
    # fallback silencioso para "manual" e a origem nova sumiria do gráfico.
    source = db.Column(db.String(20), nullable=False, default="manual",
                       server_default="manual")

    # ── Metadados de marketing (agregados do Kommo) ──────────────────
    kommo_lead_id = db.Column(db.String(40), nullable=True)   # lead mais recente do telefone
    responsible = db.Column(db.String(120), nullable=True)    # "Usuário responsável"
    tags = db.Column(db.String(300), nullable=True)           # "Tags" agregadas
    lead_stage = db.Column(db.String(120), nullable=True)     # "Etapa do lead" mais recente
    funnel = db.Column(db.String(120), nullable=True)         # "Funil de vendas"
    lead_value = db.Column(db.Numeric(12, 2), nullable=True)  # "Lead venda R$" (maior/agregado)
    kommo_created_at = db.Column(db.DateTime, nullable=True)  # "Criado em" no Kommo
    # Atribuição de marketing (feature 256): "Origem do Lead" e utms do export do Kommo —
    # é por `utm_campaign` que o auditor liga lead e evento à campanha paga.
    lead_origin = db.Column(db.String(120), nullable=True)
    utm_source = db.Column(db.String(200), nullable=True)
    utm_medium = db.Column(db.String(200), nullable=True)
    utm_campaign = db.Column(db.String(200), nullable=True)
    # Feature 348: o id da campanha de origem (do anúncio da Meta consultado, ou do `gad_campaignid`/
    # `utm_id` do clique no site). O Desempenho casa o lead por ele: o nome muda, o id não.
    utm_campaign_id = db.Column(db.String(80), nullable=True)
    # Feature 334: o anúncio da Meta que trouxe a cliente (o primeiro, nunca sobrescrito) e o mais
    # recente (a repescagem). UTC. A campanha de cada um está em `anuncios_meta`.
    anuncio_origem_id = db.Column(db.String(64), nullable=True)
    anuncio_origem_em = db.Column(db.DateTime, nullable=True)
    anuncio_recente_id = db.Column(db.String(64), nullable=True)
    anuncio_recente_em = db.Column(db.DateTime, nullable=True)
    notes = db.Column(db.Text, nullable=True)
    # Feature 344: último "sim" para receber novidades (LGPD, consentimento) e de onde veio
    # ("Loja: <campanha>"). Nulo = não há aceite registrado — não prospectar por WhatsApp/e-mail.
    marketing_opt_in_at = db.Column(db.DateTime, nullable=True)
    marketing_opt_in_source = db.Column(db.String(160), nullable=True)
    # Feature 350: a versão do texto aceito e a última retirada. Os quatro carimbos do aceite são
    # horário de parede de SP (`now_sp`), como o da loja (344) — aceite e retirada se comparam.
    # Com aceite ⇔ `marketing_opt_in_at` preenchido: a retirada zera os três `opt_in_*` e grava os
    # `opt_out_*`. A história completa está em `cliente_consentimentos` (`ClienteConsentimento`).
    marketing_opt_in_version = db.Column(db.String(20), nullable=True)
    marketing_opt_out_at = db.Column(db.DateTime, nullable=True)
    marketing_opt_out_source = db.Column(db.String(160), nullable=True)
    # Feature 350: quem indicou (outra ficha, nunca ela mesma) e o parceiro que trouxe a cliente.
    indicado_por_id = db.Column(
        db.Integer, db.ForeignKey("clients.id", ondelete="SET NULL"), nullable=True, index=True
    )
    parceiro_id = db.Column(
        db.Integer, db.ForeignKey("parceiros.id", ondelete="SET NULL"), nullable=True, index=True
    )

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    events = db.relationship(
        "CalendarEvent", back_populates="client", lazy=True,
        foreign_keys="CalendarEvent.client_id",
    )
    # Só o lado "muitos para um": sem backref, o ORM nunca tenta anular a FK das indicadas ao excluir
    # a ficha (quem faz isso é o ON DELETE SET NULL do banco).
    indicado_por = db.relationship("Client", remote_side=[id], foreign_keys=[indicado_por_id], lazy=True)
    parceiro = db.relationship("Parceiro", foreign_keys=[parceiro_id], lazy=True)

    @property
    def event_count(self) -> int:
        """Número de eventos associados a este cliente."""
        return len(self.events)

    @property
    def whatsapp_number(self) -> str:
        """Número para links wa.me: dígitos com DDI, sem ``+`` (assume Brasil se vier sem país)."""
        digits = _re.sub(r"\D", "", self.phone or "")
        if not digits:
            return ""
        if len(digits) <= 11:
            return "55" + digits
        return digits


class Parceiro(db.Model):
    """Buffet, assessoria ou agência que traz clientes, com a comissão declarada (feature 350).

    A comissão é só **declarada** (a pesquisa de 17/11 recomenda nunca oculta): nada aqui paga
    ninguém — o repasse de um evento continua sendo o BV do acréscimo. Não se exclui: desativa-se, e
    as fichas ligadas mantêm o nome. Carimbos em horário de SP (`now_sp`).
    """

    __tablename__ = "parceiros"
    __table_args__ = (db.Index("ix_parceiros_nome", "nome"),)

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(160), nullable=False)
    tipo = db.Column(db.String(20), nullable=False)  # chave de PARCEIRO_TIPOS
    contato = db.Column(db.String(120), nullable=True)
    telefone = db.Column(db.String(30), nullable=True)
    email = db.Column(db.String(200), nullable=True)
    comissao_percentual = db.Column(db.Numeric(5, 2), nullable=False, default=0, server_default="0")
    observacao = db.Column(db.Text, nullable=True)
    ativo = db.Column(db.Boolean, nullable=False, default=True, server_default="1")
    criado_em = db.Column(db.DateTime, nullable=False, default=now_sp)
    atualizado_em = db.Column(db.DateTime, nullable=False, default=now_sp, onupdate=now_sp)


class ClienteConsentimento(db.Model):
    """Histórico de aceites e retiradas de uma ficha (feature 350, LGPD art. 8º §2º).

    Append-only: uma linha por aceite ou retirada, com o **texto completo** exibido, a versão, a
    origem, a referência (``conversa:<id>``, ``mensagem:<id>``, ``evento:<id>``, ``pedido:<id>``) e
    quem registrou (nulo = a própria cliente ou o sistema). Nunca recebe UPDATE. A retirada de
    aniversário não leva o nome nem a data da criança — esses somem com a linha da criança.
    """

    __tablename__ = "cliente_consentimentos"
    __table_args__ = (
        db.Index("ix_cliente_consentimentos_client", "client_id", "registrado_em"),
    )

    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(
        db.Integer, db.ForeignKey("clients.id", ondelete="CASCADE"), nullable=False
    )
    tipo = db.Column(db.String(20), nullable=False)   # novidades | aniversario
    acao = db.Column(db.String(10), nullable=False)   # aceite | retirada
    texto = db.Column(db.Text, nullable=False)
    versao = db.Column(db.String(20), nullable=False)
    origem = db.Column(db.String(160), nullable=False)
    referencia = db.Column(db.String(80), nullable=True)
    registrado_por_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    registrado_em = db.Column(db.DateTime, nullable=False, default=now_sp)

    registrado_por = db.relationship("User", foreign_keys=[registrado_por_id], lazy=True)


class ClienteCrianca(db.Model):
    """Criança cuja responsável autorizou guardar o aniversário (feature 350, LGPD art. 14 §1º).

    A linha só existe com o aceite (um por criança — irmãos são aceites separados). Remover apaga a
    linha; o histórico guarda só a retirada. Primeiro nome e data, nada mais.
    """

    __tablename__ = "cliente_criancas"
    __table_args__ = (db.Index("ix_cliente_criancas_client", "client_id"),)

    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(
        db.Integer, db.ForeignKey("clients.id", ondelete="CASCADE"), nullable=False
    )
    primeiro_nome = db.Column(db.String(60), nullable=False)
    nascimento = db.Column(db.Date, nullable=False)
    aceite_em = db.Column(db.DateTime, nullable=False, default=now_sp)
    aceite_versao = db.Column(db.String(20), nullable=False)
    aceite_origem = db.Column(db.String(160), nullable=False)
    registrado_por_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )

    cliente = db.relationship("Client", foreign_keys=[client_id], lazy=True)


class PosEvento(db.Model):
    """O pós-evento único de um evento: copiado ou enviado pela conversa (feature 350).

    Um por evento (``UNIQUE(event_id)``). ``registrado_em`` é atualizado a cada cópia; depois de
    enviado pela conversa, uma cópia não rebaixa o canal. Horário de SP (`now_sp`).
    """

    __tablename__ = "pos_eventos"

    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(
        db.Integer, db.ForeignKey("calendar_events.id", ondelete="CASCADE"),
        nullable=False, unique=True,
    )
    client_id = db.Column(
        db.Integer, db.ForeignKey("clients.id", ondelete="SET NULL"), nullable=True
    )
    fotos_url = db.Column(db.String(500), nullable=True)
    canal = db.Column(db.String(12), nullable=False)  # copiado | conversa
    mensagem_id = db.Column(
        db.Integer, db.ForeignKey("conversa_mensagens.id", ondelete="SET NULL"), nullable=True
    )
    registrado_por_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    registrado_em = db.Column(db.DateTime, nullable=False, default=now_sp)


class FormResponse(db.Model):
    """Resposta de um formulário público de pré-contrato (feature 118).

    Substitui o WhatsForm: a cliente preenche o formulário hospedado no Manto, a resposta é
    salva aqui ANTES de abrir o WhatsApp dela com a mensagem formatada. ``data`` guarda o
    JSON completo (rótulo→valor, na ordem do formulário); as colunas extraídas cobrem
    busca, sugestão de cliente por telefone e ordenação.
    """

    __tablename__ = "form_responses"

    id = db.Column(db.Integer, primary_key=True)
    form_type = db.Column(db.String(20), nullable=False)  # 'comum' | 'corporativo'
    # JSON: [{"secao":..., "campos": [[chave, rotulo, valor], ...]}] (feature 123 — chave
    # estável de FormFieldDefinition.field_key; respostas anteriores à 123 têm campos com só
    # [rotulo, valor], sem chave — lidas normalmente, só não participam de busca por chave)
    data = db.Column(db.Text, nullable=False)
    contact_name = db.Column(db.String(200), nullable=False)  # contratante / razão social
    # WhatsApp normalizado (só dígitos, com DDI) — usado para sugerir cliente existente
    contact_phone = db.Column(db.String(20), nullable=True, index=True)
    contact_phone_display = db.Column(db.String(30), nullable=True)
    event_date = db.Column(db.Date, nullable=True, index=True)
    client_id = db.Column(db.Integer, db.ForeignKey("clients.id"), nullable=True, index=True)
    # Origem do vínculo com a cliente (feature 266): 'auto_phone' (deduzido pelo telefone no
    # envio) | 'manual' (associado pela tela) | 'evento' (veio do evento ligado — feature 298) |
    # None (sem vínculo, ou anterior à 266). Existe porque telefone compartilhado — a mãe que
    # reserva pela amiga — produz match único e errado: sem a origem, a comercial não sabe qual
    # vínculo merece conferência.
    client_link_source = db.Column(db.String(20), nullable=True)
    event_id = db.Column(db.Integer, db.ForeignKey("calendar_events.id"), nullable=True, index=True)
    # Vínculo automático de evento (feature 126): 'auto_date' | 'auto_client' | 'manual' | None.
    event_link_source = db.Column(db.String(20), nullable=True)
    # True quando a tentativa automática ficou ambígua/conflitante — aparece no aviso da home.
    event_link_ambiguous = db.Column(db.Boolean, default=False, nullable=False)
    # True assim que um humano decide (associa OU desvincula manualmente) — a automação
    # nunca mais tenta vincular essa resposta sozinha depois disso (não sobrescreve decisão).
    event_link_locked = db.Column(db.Boolean, default=False, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    # Encerramento com motivo (feature 298): o destino do formulário que NÃO virou evento — a
    # cliente desistiu, preencheu repetido ou errado. `closed_at` é a coluna que define
    # "encerrado"; invariante: encerrado nunca tem `event_id` (ligar a um evento limpa as quatro).
    # UTC, como `created_at` desta tabela — o serializador manda as duas com `+00:00`.
    closed_reason = db.Column(db.String(30), nullable=True)
    closed_note = db.Column(db.String(300), nullable=True)
    closed_by_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    closed_at = db.Column(db.DateTime, nullable=True)

    # Índice PARCIAL da fila "sem destino" (a lista da Home, feature 298): a fila é minúscula perto
    # do histórico importado. Espelha a migration — um `flask db migrate` que não o visse aqui
    # proporia `drop_index`.
    __table_args__ = (
        db.Index(
            "ix_form_responses_sem_destino", "created_at",
            postgresql_where=db.text("event_id IS NULL AND closed_at IS NULL"),
            sqlite_where=db.text("event_id IS NULL AND closed_at IS NULL"),
        ),
    )

    client = db.relationship("Client", lazy=True)
    event = db.relationship("CalendarEvent", lazy=True, backref=db.backref("form_responses", lazy=True))
    closed_by = db.relationship("User", lazy=True, foreign_keys=[closed_by_id])

    @property
    def data_sections(self) -> list:
        """Seções decodificadas do JSON de ``data`` (lista vazia se corrompido)."""
        import json

        try:
            return json.loads(self.data or "[]")
        except (ValueError, TypeError):
            return []

    @property
    def form_type_label(self) -> str:
        """Rótulo amigável do tipo de formulário."""
        return "Corporativo" if self.form_type == "corporativo" else "Pré-contrato"


class FormResponseDismissedEvent(db.Model):
    """Sugestão "parece ser este evento" que a comercial descartou (feature 298, FR-010).

    O par formulário↔evento descartado nunca volta como sugestão — o descarte é definitivo por
    decisão do dono (a ligação à mão continua possível pela tela Formulários).

    **Sem backref, de propósito**: a exclusão de evento (`calendar/routes._delete_event`) e a de
    formulário (`formularios_ops.delete_response`) contam com o `ON DELETE CASCADE` do banco. Um
    backref comum faria o ORM tentar anular as FKs NOT NULL antes do DELETE e quebraria as duas.
    """

    __tablename__ = "form_response_dismissed_events"
    __table_args__ = (
        db.UniqueConstraint(
            "form_response_id", "event_id", name="uq_form_response_dismissed_event"
        ),
    )

    id = db.Column(db.Integer, primary_key=True)
    form_response_id = db.Column(
        db.Integer, db.ForeignKey("form_responses.id", ondelete="CASCADE"), nullable=False
    )
    event_id = db.Column(
        db.Integer, db.ForeignKey("calendar_events.id", ondelete="CASCADE"), nullable=False
    )
    dismissed_by_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    dismissed_at = db.Column(db.DateTime, default=now_sp, nullable=False)


class ClicksignDocumento(db.Model):
    """Um envelope da conta ClickSign, espelhado pela sincronização (feature 317).

    É a fonte da situação do contrato da venda: a ClickSign é a verdade, e esta linha é a cópia
    que a Home e o evento leem sem chamar a API. Cada envelope dos fluxos com formulário da Manto
    tem um documento e um signatário; por isso documento e envelope moram na mesma linha.

    ``event_id`` aponta sempre o **principal** da venda (ou o avulso) na hora do vínculo; a busca
    do documento vigente olha o grupo inteiro, porque agrupar não move linhas (analyze R1).

    **Sem backref, de propósito** (molde `FormResponseDismissedEvent`): a exclusão de evento passa
    por `_clear_event_side_tables`, que devolve o documento a "a conferir" antes do DELETE; um
    backref faria o ORM mexer na FK por conta própria.
    """

    __tablename__ = "clicksign_documentos"
    __table_args__ = (
        db.UniqueConstraint("envelope_id", name="uq_clicksign_documentos_envelope"),
        db.Index("ix_clicksign_documentos_event_id", "event_id"),
        db.Index("ix_clicksign_documentos_data_lida", "data_lida"),
        db.Index(
            "ix_clicksign_documentos_a_conferir",
            "vinculo",
            postgresql_where=db.text("vinculo = 'a_conferir'"),
            sqlite_where=db.text("vinculo = 'a_conferir'"),
        ),
    )

    id = db.Column(db.Integer, primary_key=True)
    envelope_id = db.Column(db.String(36), nullable=False)
    document_id = db.Column(db.String(36), nullable=True)
    nome = db.Column(db.Text, nullable=True)
    tipo = db.Column(db.String(12), nullable=False)
    status = db.Column(db.String(12), nullable=False)
    recusado = db.Column(db.Boolean, default=False, nullable=False, server_default="0")
    prazo = db.Column(db.DateTime, nullable=True)
    criado_em = db.Column(db.DateTime, nullable=True)
    modificado_em = db.Column(db.DateTime, nullable=True)
    assinado_em = db.Column(db.DateTime, nullable=True)
    cancelado_em = db.Column(db.DateTime, nullable=True)
    # Do signatário só o necessário para ligar e cobrar (spec, Premissas — LGPD).
    signatario_nome = db.Column(db.String(200), nullable=True)
    signatario_telefone = db.Column(db.String(20), nullable=True)
    signatario_email = db.Column(db.String(200), nullable=True)
    canal = db.Column(db.String(10), nullable=True)
    # O que o leitor tirou do nome do envelope (data do evento, WhatsApp de quem assina, tema).
    data_lida = db.Column(db.Date, nullable=True)
    telefone_lido = db.Column(db.String(20), nullable=True)
    tema_lido = db.Column(db.String(200), nullable=True)
    event_id = db.Column(
        db.Integer, db.ForeignKey("calendar_events.id", ondelete="SET NULL"), nullable=True
    )
    vinculo = db.Column(db.String(12), nullable=False)
    vinculo_origem = db.Column(db.String(10), nullable=True)
    vinculo_motivo = db.Column(db.String(40), nullable=True)
    vinculado_por_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    vinculado_em = db.Column(db.DateTime, nullable=True)
    contrato_anexo_id = db.Column(
        db.Integer, db.ForeignKey("event_contracts.id", ondelete="SET NULL"), nullable=True
    )
    # Liga quando o documento fecha ligado; o anexo feito (ou recusado) desliga. Excluir o anexo
    # não religa: o Superadmin que apagou o PDF não o vê voltar sozinho (analyze R11).
    anexo_pendente = db.Column(db.Boolean, default=False, nullable=False, server_default="0")
    sincronizado_em = db.Column(db.DateTime, default=now_sp, nullable=False)


class ClicksignDesvinculo(db.Model):
    """Par documento × venda que a comercial desligou: a sincronização não religa sozinha.

    Molde de `FormResponseDismissedEvent` (298): CASCADE nas duas pontas, sem backref.
    """

    __tablename__ = "clicksign_desvinculos"
    __table_args__ = (
        db.UniqueConstraint("documento_id", "event_id", name="uq_clicksign_desvinculo"),
    )

    id = db.Column(db.Integer, primary_key=True)
    documento_id = db.Column(
        db.Integer, db.ForeignKey("clicksign_documentos.id", ondelete="CASCADE"), nullable=False
    )
    event_id = db.Column(
        db.Integer, db.ForeignKey("calendar_events.id", ondelete="CASCADE"), nullable=False
    )
    por_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    em = db.Column(db.DateTime, default=now_sp, nullable=False)


class ClicksignCobranca(db.Model):
    """Cada "Cobrar contrato": quem copiou a mensagem e quando (FR-011).

    ``usuario_nome`` é copiado na hora para o histórico sobreviver à exclusão do usuário.
    """

    __tablename__ = "clicksign_cobrancas"
    __table_args__ = (
        db.Index("ix_clicksign_cobrancas_documento_em", "documento_id", "em"),
    )

    id = db.Column(db.Integer, primary_key=True)
    documento_id = db.Column(
        db.Integer, db.ForeignKey("clicksign_documentos.id", ondelete="CASCADE"), nullable=False
    )
    event_id = db.Column(
        db.Integer, db.ForeignKey("calendar_events.id", ondelete="CASCADE"), nullable=False
    )
    usuario_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    usuario_nome = db.Column(db.String(120), nullable=False)
    em = db.Column(db.DateTime, default=now_sp, nullable=False)


class FormFieldDefinition(db.Model):
    """Definição editável de um campo de formulário público (feature 123).

    Substitui os campos hardcoded que existiam em ``app/formularios/routes.py``. Cada linha é
    um campo de um dos dois formulários (``form_type``: ``'comum'`` | ``'corporativo'``),
    agrupado visualmente por ``section_name`` e ordenado por ``order`` (a seção muda quando
    ``section_name`` muda ao percorrer os campos em ordem — não existe tabela de seção
    separada). Campos com ``is_system=True`` alimentam outras partes do sistema (extração de
    contratante/telefone/data do evento, preenchimento automático de CPF/CNPJ/endereço do
    cliente na feature 119, autopreenchimento por CEP) e por isso não podem ser removidos nem
    ter ``field_type``/``field_key`` alterados pelo editor.
    """

    __tablename__ = "form_field_definitions"

    FIELD_TYPES = (
        "texto_curto", "texto_longo", "selecao", "data", "hora",
        "telefone", "email", "cpf", "cnpj", "cep", "sim_nao",
        "cpf_cnpj",  # feature 342: um campo só, validado pelos dígitos verificadores
    )

    id = db.Column(db.Integer, primary_key=True)
    form_type = db.Column(db.String(20), nullable=False)
    section_name = db.Column(db.String(100), nullable=False)
    field_key = db.Column(db.String(60), nullable=False)
    field_type = db.Column(db.String(20), nullable=False)
    label = db.Column(db.String(200), nullable=False)
    help_text = db.Column(db.String(300), nullable=True)
    placeholder = db.Column(db.String(200), nullable=True)
    required = db.Column(db.Boolean, default=False, nullable=False)
    options = db.Column(db.Text, nullable=True)  # JSON list[str] — só para field_type='selecao'
    order = db.Column(db.Integer, nullable=False)
    is_system = db.Column(db.Boolean, default=False, nullable=False)
    # Feature 342 — campo condicional: só aparece (e só vale) quando o campo `show_if_key` do mesmo
    # formulário foi respondido com `show_if_value`. Os dois nulos = aparece sempre. Um nível só.
    show_if_key = db.Column(db.String(60), nullable=True)
    show_if_value = db.Column(db.String(200), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(
        db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    __table_args__ = (db.UniqueConstraint("form_type", "field_key", name="uq_form_field_key"),)

    @property
    def options_list(self) -> list[str]:
        """Opções decodificadas do JSON de ``options`` (lista vazia se corrompido/ausente)."""
        import json

        try:
            return json.loads(self.options or "[]")
        except (ValueError, TypeError):
            return []


# ── Catálogo público de personagens (feature 133) ───────────────────────────

catalog_item_categories = db.Table(
    "catalog_item_categories",
    db.Column("item_id", db.Integer, db.ForeignKey("catalog_items.id"), primary_key=True),
    db.Column("category_id", db.Integer, db.ForeignKey("catalog_categories.id"), primary_key=True),
)


class CatalogCategory(db.Model):
    """Seção/categoria do catálogo (ex.: "Natal", "Princesas") — importada do WordPress."""
    __tablename__ = "catalog_categories"

    id   = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    slug = db.Column(db.String(120), nullable=False, unique=True)


class CatalogItem(db.Model):
    """Item do catálogo público (personagem/show) — importado do export do WordPress.

    ``wp_product_id`` é a chave de deduplicação: reimportar o mesmo CSV não duplica itens
    já trazidos. Sem tela de edição nesta feature (feature 133) — ``is_active`` já existe
    para que uma futura tela de gestão não precise de uma migration nova só pra isso.
    """
    __tablename__ = "catalog_items"

    id                      = db.Column(db.Integer, primary_key=True)
    wp_product_id           = db.Column(db.Integer, nullable=True, unique=True)
    name                    = db.Column(db.String(200), nullable=False)
    slug                    = db.Column(db.String(220), nullable=False, unique=True)
    short_description_html = db.Column(db.Text, nullable=True)
    tags                    = db.Column(db.Text, nullable=True)  # JSON: lista de strings, só para busca
    is_active               = db.Column(db.Boolean, default=True, nullable=False)
    imported_at             = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    video_url               = db.Column(db.String(500), nullable=True)  # feature 185 — Drive/MP4/Vimeo
    # Ficha do figurino deste item quando ele é contratado SOZINHO (item avulso).
    #
    # Até a fase 1 da reestruturação do catálogo, só `CatalogCharacter` podia apontar para uma
    # ficha — então, para dar figurino a um item sem elenco (Coringa, Arlequina, Abóbora
    # Maldita…), alguém criava um "elenco" de um personagem só, com o mesmo nome do item, dentro
    # dele mesmo. Eram 12 itens nesse estado, e a vitrine mostrava um "Elenco Individual"
    # redundante repetindo a própria capa. Com esta coluna, item avulso veste ficha direto.
    #
    # INVARIANTE: item COM elenco (um tema) não tem ficha própria — num tema, a ficha pertence a
    # cada personagem. Garantido em `catalog_ops.set_item_figurino` e nas ops que criam elenco.
    figurino_sheet_id       = db.Column(
        db.Integer, db.ForeignKey("figurino_sheets.id", ondelete="SET NULL"), nullable=True
    )
    # Feature 345: licença do tema para anúncio. A origem (autoral/licenciado) é um fato; o
    # "liberado" é a decisão — licenciado pode ser liberado caso a caso pelo Superadmin. Só
    # `liberado_anuncio == "sim"` vai para anúncio; "nao_decidido" vale como não (risco jurídico).
    licenca_origem          = db.Column(
        db.String(16), nullable=False, default="nao_classificado", server_default="nao_classificado"
    )
    liberado_anuncio        = db.Column(
        db.String(12), nullable=False, default="nao_decidido", server_default="nao_decidido"
    )
    licenca_por_id          = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    licenca_em              = db.Column(db.DateTime, nullable=True)
    # Sugestão da rotina semanal (nunca confirmada sozinha): uma pessoa confirma em lote.
    licenca_sugestao        = db.Column(db.String(16), nullable=True)
    licenca_sugestao_motivo = db.Column(db.Text, nullable=True)

    figurino_sheet = db.relationship("FigurinoSheet", lazy=True)
    licenca_por    = db.relationship("User", foreign_keys=[licenca_por_id], lazy=True)
    categories = db.relationship("CatalogCategory", secondary=catalog_item_categories, lazy=True)
    images     = db.relationship(
        "CatalogItemImage", backref="item", lazy=True,
        cascade="all, delete-orphan", order_by="CatalogItemImage.position",
    )
    # `foreign_keys` explícito: CatalogCharacter tem DOIS FKs para catalog_items desde a
    # feature 209 (o tema pai e a página própria `own_item_id`) — sem isto o mapper falha
    # com AmbiguousForeignKeysError no boot.
    characters = db.relationship(
        "CatalogCharacter", backref="tema", lazy=True,
        foreign_keys="CatalogCharacter.catalog_item_id",
        cascade="all, delete-orphan", order_by="CatalogCharacter.position",
    )

    @property
    def tags_list(self) -> list[str]:
        import json as _json
        try:
            return _json.loads(self.tags) if self.tags else []
        except (ValueError, TypeError):
            return []

    @property
    def cover_image(self) -> "CatalogItemImage | None":
        return self.images[0] if self.images else None


class CatalogItemImage(db.Model):
    """Uma foto de um item do catálogo — posição 0 é a capa (usada no Open Graph)."""
    __tablename__ = "catalog_item_images"
    __table_args__ = (
        db.Index("ix_catalog_item_images_item_id", "item_id"),
    )

    id               = db.Column(db.Integer, primary_key=True)
    item_id          = db.Column(db.Integer, db.ForeignKey("catalog_items.id"), nullable=False)
    url              = db.Column(db.String(500), nullable=False)
    original_url     = db.Column(db.String(500), nullable=True)
    position         = db.Column(db.Integer, default=0, nullable=False)
    file_size_bytes  = db.Column(db.Integer, nullable=True)


class CatalogCharacter(db.Model):
    """Personagem filho de um Tema do catálogo (feature 185).

    Entidade vendável independente do Tema pai: tem foto, vídeo e link direto opcionais, e pode
    ser vinculada a uma ``FigurinoSheet`` para auto-preencher o elenco de um evento (ver
    ``app/admin/catalog_character_ops.py`` e ``specs/185-catalogo-vitrine-completo/``).
    """
    __tablename__ = "catalog_characters"
    __table_args__ = (
        db.Index("ix_catalog_characters_catalog_item_id", "catalog_item_id"),
    )

    id                 = db.Column(db.Integer, primary_key=True)
    catalog_item_id    = db.Column(
        db.Integer, db.ForeignKey("catalog_items.id", ondelete="CASCADE"), nullable=False
    )
    name               = db.Column(db.String(200), nullable=False)
    slug               = db.Column(db.String(240), nullable=False, unique=True)
    photo_url          = db.Column(db.String(500), nullable=True)
    video_url          = db.Column(db.String(500), nullable=True)
    figurino_sheet_id  = db.Column(
        db.Integer, db.ForeignKey("figurino_sheets.id", ondelete="SET NULL"), nullable=True
    )
    # Página própria do personagem (feature 209, caso "Coelho Branco" dentro do tema Alice):
    # aponta para o CatalogItem que É a página/busca deste personagem. UNIQUE — um item só
    # pode ser página de um personagem. NULL = personagem só existe no elenco do tema.
    own_item_id        = db.Column(
        db.Integer,
        db.ForeignKey("catalog_items.id", ondelete="SET NULL"),
        nullable=True,
        unique=True,
    )
    position           = db.Column(db.Integer, default=0, nullable=False)
    is_active          = db.Column(db.Boolean, default=True, nullable=False)
    created_at         = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    figurino_sheet = db.relationship("FigurinoSheet", lazy=True)
    # `as_character` no CatalogItem: o personagem cuja página própria é este item (ou None).
    own_item = db.relationship(
        "CatalogItem",
        foreign_keys=[own_item_id],
        backref=db.backref("as_character", uselist=False),
        lazy=True,
    )


# ── Conferência de personagens do catálogo (feature 360) ────────────────────


class CatalogConferencia(db.Model):
    """A leitura das fotos de um item do catálogo e o que a conferência decidiu sobre ele (360).

    Uma linha por item lido. As colunas ``*_lido`` / ``*_sugerida`` guardam o que a leitura propôs
    e nunca mudam; as irmãs sem sufixo são o decidido por quem confere e nascem iguais. Nada aqui
    altera o catálogo: gravar o conferido é outra feature, que lê esta tabela.

    Os relacionamentos existem SÓ deste lado. ``CatalogItem.images`` usa ``delete-orphan``; um
    backref faria o ORM tentar anular a FK antes do banco, e a exclusão de item, foto ou ficha
    passaria a depender desta tabela. Quem resolve é o ``ON DELETE`` do banco.
    """

    __tablename__ = "catalog_conferencias"
    __table_args__ = (
        db.UniqueConstraint("catalog_item_id", name="uq_catalog_conferencias_item"),
        db.CheckConstraint(
            "tipo_lido IN ('tema','dupla','avulso','generico')", name="ck_catalog_conferencias_tipo_lido"
        ),
        db.CheckConstraint(
            "tipo IN ('tema','dupla','avulso','generico')", name="ck_catalog_conferencias_tipo"
        ),
    )

    id = db.Column(db.Integer, primary_key=True)
    catalog_item_id = db.Column(
        db.Integer, db.ForeignKey("catalog_items.id", ondelete="CASCADE"), nullable=False
    )
    tipo_lido = db.Column(db.String(10), nullable=False)
    tipo = db.Column(db.String(10), nullable=False)
    nota = db.Column(db.Text, nullable=True)
    acao = db.Column(db.Text, nullable=True)
    grupo = db.Column(db.String(120), nullable=True)
    ficha_sugerida_id = db.Column(
        db.Integer, db.ForeignKey("figurino_sheets.id", ondelete="SET NULL"), nullable=True
    )
    # Só vale com `tipo == "avulso"`; fica guardada se o tipo mudar e volta a valer se voltar.
    ficha_id = db.Column(
        db.Integer, db.ForeignKey("figurino_sheets.id", ondelete="SET NULL"), nullable=True
    )
    observacao = db.Column(db.Text, nullable=True)
    lote = db.Column(db.String(10), nullable=True)
    # UTC, como o resto da tabela (um relógio só); a API entrega em horário de São Paulo.
    conferido_em = db.Column(db.DateTime, nullable=True)
    conferido_por_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    # Quando o conferido foi gravado no catálogo (feature 364). NULL = ainda não gravado.
    gravado_em = db.Column(db.DateTime, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    item = db.relationship("CatalogItem", lazy=True)
    ficha_sugerida = db.relationship("FigurinoSheet", foreign_keys=[ficha_sugerida_id], lazy=True)
    ficha = db.relationship("FigurinoSheet", foreign_keys=[ficha_id], lazy=True)
    conferido_por = db.relationship("User", foreign_keys=[conferido_por_id], lazy=True)
    personagens = db.relationship(
        "CatalogConferenciaPersonagem",
        backref="conferencia",
        lazy=True,
        cascade="all, delete-orphan",
        passive_deletes=True,
        order_by="CatalogConferenciaPersonagem.position, CatalogConferenciaPersonagem.id",
    )


class CatalogConferenciaPersonagem(db.Model):
    """Um personagem proposto pela leitura (ou acrescentado à mão) na conferência de um item (360).

    ``origem == "leitura"`` nunca se exclui (marca-se ``decisao = "nao_criar"``, para o que a leitura
    viu não se perder); ``"manual"`` é o acrescentado por quem confere e não tem foto.
    """

    __tablename__ = "catalog_conferencia_personagens"
    __table_args__ = (
        db.Index("ix_catalog_conferencia_personagens_conferencia_id", "conferencia_id"),
        db.CheckConstraint("origem IN ('leitura','manual')", name="ck_catalog_conf_personagens_origem"),
        db.CheckConstraint("decisao IN ('criar','nao_criar')", name="ck_catalog_conf_personagens_decisao"),
    )

    id = db.Column(db.Integer, primary_key=True)
    conferencia_id = db.Column(
        db.Integer, db.ForeignKey("catalog_conferencias.id", ondelete="CASCADE"), nullable=False
    )
    position = db.Column(db.Integer, nullable=False, default=0, server_default="0")
    origem = db.Column(db.String(10), nullable=False, default="leitura", server_default="leitura")
    nome_lido = db.Column(db.String(200), nullable=True)
    nome = db.Column(db.String(200), nullable=False)
    imagem_id = db.Column(
        db.Integer, db.ForeignKey("catalog_item_images.id", ondelete="SET NULL"), nullable=True
    )
    recorte = db.Column(db.Text, nullable=True)  # JSON: [x, y, largura, altura] em % da foto
    foto_largura = db.Column(db.Integer, nullable=True)
    foto_altura = db.Column(db.Integer, nullable=True)
    ficha_sugerida_id = db.Column(
        db.Integer, db.ForeignKey("figurino_sheets.id", ondelete="SET NULL"), nullable=True
    )
    ficha_id = db.Column(
        db.Integer, db.ForeignKey("figurino_sheets.id", ondelete="SET NULL"), nullable=True
    )
    aviso = db.Column(db.Text, nullable=True)
    sem_foto_lido = db.Column(db.Boolean, nullable=False, default=False, server_default="false")
    sem_foto = db.Column(db.Boolean, nullable=False, default=False, server_default="false")
    decisao = db.Column(db.String(10), nullable=False, default="criar", server_default="criar")
    observacao = db.Column(db.Text, nullable=True)
    # O personagem do catálogo que esta linha gerou na gravação (feature 364): é o que impede a
    # gravação repetida de criar em dobro. SET NULL: excluir o personagem no gerenciador não trava.
    catalog_character_id = db.Column(
        db.Integer, db.ForeignKey("catalog_characters.id", ondelete="SET NULL"), nullable=True
    )
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    imagem = db.relationship("CatalogItemImage", lazy=True)
    ficha_sugerida = db.relationship("FigurinoSheet", foreign_keys=[ficha_sugerida_id], lazy=True)
    ficha = db.relationship("FigurinoSheet", foreign_keys=[ficha_id], lazy=True)

    @property
    def recorte_list(self) -> list[int]:
        """``[x, y, largura, altura]`` ou ``[]`` se o JSON estiver ausente ou corrompido."""
        import json as _json

        try:
            dados = _json.loads(self.recorte) if self.recorte else []
        except (ValueError, TypeError):
            return []
        if isinstance(dados, list) and len(dados) == 4 and all(isinstance(v, int) for v in dados):
            return dados
        return []

    @property
    def tem_foto(self) -> bool:
        """A leitura deixou foto utilizável: a imagem ainda está na galeria e o recorte é válido."""
        return self.imagem_id is not None and bool(self.recorte_list)


# ── Impressões e Acervo 3D (feature 200) ────────────────────────────────────


class Acervo3DItem(db.Model):
    """Modelo 3D base do acervo — o "catálogo de peças" do Artista 3D (feature 200).

    A foto (``photo_url``) é obrigatória porque toda seleção de peça 3D é visual (Princípio X.2 —
    miniatura quadrada ao lado do nome, tanto na busca quanto no valor já selecionado).

    Os arquivos 3D ficam em ``Acervo3DFile`` (1:N, feature 201): um mesmo presente costuma ser
    fatiado em várias partes (corpo, argola, base), e cada parte é um arquivo próprio. A regra de
    negócio exige **pelo menos um** arquivo — uma peça sem arquivo não é imprimível.
    """

    __tablename__ = "acervo_3d_items"

    id         = db.Column(db.Integer, primary_key=True)
    name       = db.Column(db.String(200), nullable=False)
    # URL pública da foto de preview (JPG/PNG) — sempre presente.
    photo_url  = db.Column(db.String(500), nullable=False)
    # Feature 255: não-nulo = item sai com tag NFC embutida; o valor é o prefixo do código
    # (ex.: "01" → códigos "01-K7M3QF"). Alterar depois só afeta tags futuras — código é imutável.
    nfc_prefix = db.Column(db.String(10), nullable=True)
    is_active  = db.Column(db.Boolean, default=True, nullable=False, server_default="1")
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    files = db.relationship(
        "Acervo3DFile", back_populates="item", lazy="joined",
        cascade="all, delete-orphan", order_by="Acervo3DFile.position",
    )


class Acervo3DFile(db.Model):
    """Um arquivo 3D bruto (``.stl``/``.3mf``/``.zip``) de uma peça do Acervo (feature 201).

    Existe porque um presente raramente é um arquivo só: o modelo vem fatiado em partes, e o
    Artista 3D precisa baixar todas. ``original_name`` guarda o nome que o usuário enviou — o
    caminho salvo é um UUID, e "corpo.stl"/"argola.stl" é o que diz qual parte é qual.
    """

    __tablename__ = "acervo_3d_files"
    __table_args__ = (
        db.Index("ix_acervo_3d_files_item_id", "item_id"),
    )

    id            = db.Column(db.Integer, primary_key=True)
    item_id       = db.Column(
        db.Integer, db.ForeignKey("acervo_3d_items.id", ondelete="CASCADE"), nullable=False
    )
    file_path     = db.Column(db.String(500), nullable=False)
    original_name = db.Column(db.String(255), nullable=True)
    position      = db.Column(db.Integer, nullable=False, default=0, server_default="0")
    created_at    = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    item = db.relationship("Acervo3DItem", back_populates="files", lazy=True)


class Event3DGift(db.Model):
    """Presente 3D vinculado a um evento (relação 1:N com ``CalendarEvent``, feature 200).

    Um evento SHOW pode ter vários presentes; cada linha aponta para uma peça do
    ``Acervo3DItem`` e carrega a quantidade, o prazo e o estado de produção. ``status`` percorre
    ``GIFT_3D_STATUSES`` (``pendente`` → ``imprimindo`` → ``finalizado`` → ``entregue``); só o
    que ainda não está ``entregue`` aparece na Fila de Impressão.
    """

    __tablename__ = "event_3d_gifts"
    __table_args__ = (
        db.Index("ix_event_3d_gifts_event_id", "event_id"),
        db.Index("ix_event_3d_gifts_item_id",  "item_id"),
        db.Index("ix_event_3d_gifts_status",   "status"),
    )

    id            = db.Column(db.Integer, primary_key=True)
    event_id      = db.Column(
        db.Integer, db.ForeignKey("calendar_events.id", ondelete="CASCADE"), nullable=False
    )
    item_id       = db.Column(
        db.Integer, db.ForeignKey("acervo_3d_items.id"), nullable=False
    )
    status        = db.Column(
        db.String(20), nullable=False,
        default=GIFT_3D_STATUS_PENDENTE, server_default=GIFT_3D_STATUS_PENDENTE,
    )
    deadline_date = db.Column(db.Date, nullable=True)
    quantity      = db.Column(db.Integer, nullable=False, default=1, server_default="1")
    notes         = db.Column(db.Text, nullable=True)
    created_at    = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at    = db.Column(
        db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )

    event = db.relationship(
        "CalendarEvent", lazy=True,
        backref=db.backref(
            "presentes_3d", lazy=True, cascade="all, delete-orphan",
            order_by="Event3DGift.id",
        ),
    )
    item = db.relationship("Acervo3DItem", lazy="joined", backref=db.backref("gifts", lazy=True))


class Event3DDismissal(db.Model):
    """Dispensa da pendência "show sem presente 3D" de um evento (feature 202).

    Todo evento SHOW futuro sem nenhum ``Event3DGift`` vira uma tarefa na Fila de Impressão —
    é o evento que gera o trabalho, não o presente. Nem todo show leva presente, então esta
    tabela registra "este aqui não leva", tirando a tarefa da fila sem inventar um presente
    fantasma. Mesmo padrão de ``FigurinoMissingDismissal`` (feature 183) e de
    ``EventRole.dismissed_at`` (feature 108).

    A dispensa é reversível (basta apagar a linha) e é descartada automaticamente quando alguém
    vincula um presente ao evento — se leva presente, a decisão anterior deixou de valer.
    """

    __tablename__ = "event_3d_dismissals"

    id           = db.Column(db.Integer, primary_key=True)
    event_id     = db.Column(
        db.Integer, db.ForeignKey("calendar_events.id", ondelete="CASCADE"),
        nullable=False, unique=True,
    )
    dismissed_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    dismissed_by = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)

    event     = db.relationship(
        "CalendarEvent", lazy=True,
        backref=db.backref("dispensa_3d", uselist=False, cascade="all, delete-orphan"),
    )
    dismisser = db.relationship("User", lazy=True, foreign_keys=[dismissed_by])


class ClientCredit(db.Model):
    """O que a cliente já pagou e deixou para outra festa (feature 400).

    O saldo não é coluna: é a soma de `ClientCreditMove.amount`. `payment_id` é o lançamento negativo
    na festa de origem (`EventPayment.origem = "credito"`). `sale_base` e `commissions`
    (`[{user_id, cheia}]`) são a venda e as comissões cheias de quando o crédito nasceu: o encerramento
    paga a comissão na proporção delas. Horários em São Paulo sem fuso (`now_sp`).
    """

    __tablename__ = "client_credits"
    __table_args__ = (
        db.UniqueConstraint("numero", name="uq_client_credits_numero"),
        db.CheckConstraint("amount > 0", name="ck_client_credits_amount"),
        db.Index("ix_client_credits_client_id", "client_id"),
        db.Index("ix_client_credits_origin_event_id", "origin_event_id"),
    )

    id = db.Column(db.Integer, primary_key=True)
    numero = db.Column(db.Integer, nullable=False)
    client_id = db.Column(db.Integer, db.ForeignKey("clients.id"), nullable=False)
    origin_event_id = db.Column(
        db.Integer, db.ForeignKey("calendar_events.id", ondelete="SET NULL"), nullable=True
    )
    # Cópias: o certificado repete a festa de origem mesmo se o título mudar depois.
    origin_title = db.Column(db.String(500), nullable=False)
    origin_date = db.Column(db.Date, nullable=True)
    kind = db.Column(db.String(14), nullable=False)
    amount = db.Column(db.Numeric(12, 2), nullable=False)
    valid_until = db.Column(db.Date, nullable=False)
    payment_id = db.Column(
        db.Integer, db.ForeignKey("event_payments.id", ondelete="SET NULL"), nullable=True
    )
    sale_base = db.Column(db.Numeric(12, 2), nullable=True)
    commissions = db.Column(db.JSON, nullable=True)
    created_by_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    created_by_name = db.Column(db.String(120), nullable=True)
    created_at = db.Column(db.DateTime, default=now_sp, nullable=False)

    client = db.relationship("Client", lazy=True)
    origin_event = db.relationship("CalendarEvent", lazy=True)
    moves = db.relationship(
        "ClientCreditMove", lazy=True, order_by="ClientCreditMove.id", back_populates="credit"
    )

    @property
    def codigo(self) -> str:
        return f"CR-{self.numero:04d}"


class ClientCreditMove(db.Model):
    """Uma linha do extrato do crédito (feature 400). `amount` tem sinal; a prorrogação vale 0."""

    __tablename__ = "client_credit_moves"
    __table_args__ = (
        db.UniqueConstraint("reverses_id", name="uq_client_credit_moves_reverses_id"),
        db.Index("ix_client_credit_moves_credit_id", "credit_id"),
        db.Index("ix_client_credit_moves_event_id", "event_id"),
        db.Index("ix_client_credit_moves_expense_id", "special_expense_id"),
    )

    id = db.Column(db.Integer, primary_key=True)
    credit_id = db.Column(
        db.Integer, db.ForeignKey("client_credits.id", ondelete="CASCADE"), nullable=False
    )
    kind = db.Column(db.String(14), nullable=False)
    amount = db.Column(db.Numeric(12, 2), nullable=False, default=0, server_default="0")
    event_id = db.Column(
        db.Integer, db.ForeignKey("calendar_events.id", ondelete="SET NULL"), nullable=True
    )
    payment_id = db.Column(
        db.Integer, db.ForeignKey("event_payments.id", ondelete="SET NULL"), nullable=True
    )
    special_expense_id = db.Column(
        db.Integer, db.ForeignKey("special_expenses.id", ondelete="SET NULL"), nullable=True
    )
    reverses_id = db.Column(
        db.Integer, db.ForeignKey("client_credit_moves.id", ondelete="CASCADE"), nullable=True
    )
    valid_from = db.Column(db.Date, nullable=True)
    valid_to = db.Column(db.Date, nullable=True)
    reason = db.Column(db.Text, nullable=True)
    commission_total = db.Column(db.Numeric(12, 2), nullable=True)
    created_by_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    created_by_name = db.Column(db.String(120), nullable=True)
    created_at = db.Column(db.DateTime, default=now_sp, nullable=False)

    credit = db.relationship("ClientCredit", lazy=True, back_populates="moves")
    event = db.relationship("CalendarEvent", lazy=True)
    payment = db.relationship("EventPayment", lazy=True)


class EventSaleReduction(db.Model):
    """A festa que diminuiu: o pedido do Comercial e o ato do Superadmin na mesma linha (feature 400).

    `status`: `pendente` (só pedido), `aprovado` (a venda mudou) ou `recusado`. Um pendente por evento
    (índice único parcial). `special_expense_id` é a devolução por PIX do ato, que a DRE não conta: a
    venda nova já não tem esse dinheiro.
    """

    __tablename__ = "event_sale_reductions"
    __table_args__ = (
        db.Index("ix_event_sale_reductions_event_id", "event_id"),
        db.Index("ix_event_sale_reductions_expense_id", "special_expense_id"),
        db.Index(
            "uq_event_sale_reductions_pendente",
            "event_id",
            unique=True,
            postgresql_where=db.text("status = 'pendente'"),
            sqlite_where=db.text("status = 'pendente'"),
        ),
    )

    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(
        db.Integer, db.ForeignKey("calendar_events.id", ondelete="CASCADE"), nullable=False
    )
    status = db.Column(db.String(10), nullable=False)
    sale_before = db.Column(db.Numeric(12, 2), nullable=False)
    sale_after = db.Column(db.Numeric(12, 2), nullable=False)
    credit_amount = db.Column(db.Numeric(12, 2), nullable=False, default=0, server_default="0")
    credit_valid_until = db.Column(db.Date, nullable=True)
    refund_amount = db.Column(db.Numeric(12, 2), nullable=False, default=0, server_default="0")
    refund_name = db.Column(db.String(200), nullable=True)
    refund_pix = db.Column(db.String(120), nullable=True)
    reason = db.Column(db.Text, nullable=False)
    requested_by_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    requested_at = db.Column(db.DateTime, nullable=True)
    decided_by_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    decided_at = db.Column(db.DateTime, nullable=True)
    refusal_reason = db.Column(db.Text, nullable=True)
    credit_id = db.Column(
        db.Integer, db.ForeignKey("client_credits.id", ondelete="SET NULL"), nullable=True
    )
    special_expense_id = db.Column(
        db.Integer, db.ForeignKey("special_expenses.id", ondelete="SET NULL"), nullable=True
    )

    requested_by = db.relationship("User", lazy=True, foreign_keys=[requested_by_id])


class EventCancellation(db.Model):
    """O dinheiro congelado no ato do cancelamento (feature 306).

    Uma linha por evento cancelado por esta entrega ou depois dela; cancelado **sem** linha é
    `legado` (o de antes do deploy, FR-003). Guarda o que a conta do retido precisa e não pode ser
    relido ao vivo depois: a venda, a comissão cheia com a taxa, o BV e o custo do ato, o
    beneficiário, a nota e o imposto. Pago e devolvido **não** ficam aqui — são lidos ao vivo, do
    grupo por consulta (`cancel_ops.ids_do_grupo`), porque o Superadmin ainda pode corrigir os
    comprovantes e a devolução (FR-002).

    `regime` (`REGIME_*`) e `refund_mode` (`MODO_*`) nunca mudam. Só a `venda` congela dinheiro;
    `satelite` e `dia` apontam o principal em `group_leader_id`, e o `dia` guarda a venda do
    principal antes e depois do corte. Horários em São Paulo sem fuso (`now_sp`), como
    `cancelled_at`.
    """

    __tablename__ = "event_cancellations"
    __table_args__ = (
        db.UniqueConstraint("event_id", name="uq_event_cancellations_event_id"),
        db.Index("ix_event_cancellations_group_leader_id", "group_leader_id"),
    )

    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(
        db.Integer, db.ForeignKey("calendar_events.id", ondelete="CASCADE"), nullable=False
    )
    regime = db.Column(db.String(12), nullable=False)
    refund_mode = db.Column(db.String(8), nullable=True)
    sale_value = db.Column(db.Numeric(12, 2), nullable=True)
    commission_full = db.Column(db.Numeric(12, 2), nullable=True)
    commission_rate = db.Column(db.Numeric(6, 3), nullable=True)
    # EducaManto com responsável: a base de custo da comissão no ato. É o "com os cachês, como no
    # ato" da FR-049 — o custo é lido ao vivo, e o Casting pode esvaziar a escala depois.
    commission_cost = db.Column(db.Numeric(12, 2), nullable=True)
    # Sem `ondelete`: o beneficiário e o vendedor congelados bloqueiam a exclusão do usuário (FR-073).
    commission_seller_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    seller_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    # Feature 338: a comissão do vendedor EducaManto no ato — quem e quanto. O alvo dele no
    # cancelado é este valor × retido ÷ venda, como o do responsável. Sem `ondelete` (FR-073).
    educamanto_seller_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    educamanto_seller_commission = db.Column(db.Numeric(12, 2), nullable=True)
    with_invoice = db.Column(db.Boolean, nullable=False, default=False, server_default="false")
    retained_tax = db.Column(db.Numeric(12, 2), nullable=True)
    group_leader_id = db.Column(
        db.Integer, db.ForeignKey("calendar_events.id", ondelete="SET NULL"), nullable=True
    )
    # True só no antigo 1º dia que passou a venda ao novo principal (FR-058).
    sale_handed_over = db.Column(
        db.Boolean, nullable=False, default=False, server_default="false"
    )
    sale_value_before = db.Column(db.Numeric(12, 2), nullable=True)
    sale_value_after = db.Column(db.Numeric(12, 2), nullable=True)
    sale_value_gross_before = db.Column(db.Numeric(12, 2), nullable=True)
    sale_value_gross_after = db.Column(db.Numeric(12, 2), nullable=True)
    created_at = db.Column(db.DateTime, default=now_sp, nullable=False)
    updated_at = db.Column(db.DateTime, default=now_sp, onupdate=now_sp, nullable=False)
    updated_by_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )

    # `foreign_keys=` em toda relação: duas FKs para `calendar_events` e três para `users`; sem
    # isso o `configure_mappers` levanta `AmbiguousForeignKeysError` e o `create_app()` não sobe.
    event = db.relationship(
        "CalendarEvent",
        foreign_keys=[event_id],
        lazy=True,
        backref=db.backref("cancelamento", uselist=False, cascade="all, delete-orphan"),
    )
    group_leader = db.relationship("CalendarEvent", foreign_keys=[group_leader_id], lazy=True)
    seller = db.relationship("User", foreign_keys=[seller_id], lazy=True)
    commission_seller = db.relationship("User", foreign_keys=[commission_seller_id], lazy=True)
    educamanto_seller = db.relationship("User", foreign_keys=[educamanto_seller_id], lazy=True)
    updated_by = db.relationship("User", foreign_keys=[updated_by_id], lazy=True)


class EventCancellationBv(db.Model):
    """Um BV do evento no ato do cancelamento (feature 306).

    `original_amount` é o BV cheio (`amount_brl` no ato) e `paid_at_cancellation` diz se ele já
    estava pago ou no banco, lido sob a trava do evento. `paid_amount` é o valor que conta enquanto
    o BV está pago ou no banco (decisão (a)): só `cancel_ops.marcar_status_do_bv` o escreve, e ele
    volta a `NULL` no desfazer. Linha com `acrescimo_id` NULL é órfã, e nenhum leitor a soma.
    """

    __tablename__ = "event_cancellation_bvs"
    __table_args__ = (
        db.UniqueConstraint("acrescimo_id", name="uq_event_cancellation_bvs_acrescimo_id"),
        db.Index("ix_event_cancellation_bvs_cancellation_id", "cancellation_id"),
    )

    id = db.Column(db.Integer, primary_key=True)
    cancellation_id = db.Column(
        db.Integer, db.ForeignKey("event_cancellations.id", ondelete="CASCADE"), nullable=False
    )
    acrescimo_id = db.Column(
        db.Integer, db.ForeignKey("event_acrescimos.id", ondelete="SET NULL"), nullable=True
    )
    recipient = db.Column(db.String(200), nullable=True)
    pix = db.Column(db.String(140), nullable=True)
    original_amount = db.Column(db.Numeric(12, 2), nullable=False)
    paid_at_cancellation = db.Column(
        db.Boolean, nullable=False, default=False, server_default="false"
    )
    paid_amount = db.Column(db.Numeric(12, 2), nullable=True)

    cancelamento = db.relationship(
        "EventCancellation",
        foreign_keys=[cancellation_id],
        lazy=True,
        backref=db.backref(
            "bvs", cascade="all, delete-orphan", order_by="EventCancellationBv.id", lazy=True
        ),
    )
    acrescimo = db.relationship("EventAcrescimo", foreign_keys=[acrescimo_id], lazy=True)


class EventCancellationElenco(db.Model):
    """Uma escalação (vaga × dia) dos dias que o ato do cancelamento alcança (feature 306).

    Escalação, não artista: quem está em dois dias, ou em duas vagas do mesmo dia, tem duas linhas
    e, se lançadas, duas multas. Ficam fora a vaga recusada e a de presença (FR-070). A linha nunca
    é apagada por mudança na escala; "na vaga" é `role_id` não nulo com o mesmo talento.
    `cache_reference` é só referência: nunca entra em custo, DRE ou multa.
    """

    __tablename__ = "event_cancellation_elenco"
    __table_args__ = (
        db.UniqueConstraint(
            "special_expense_id", name="uq_event_cancellation_elenco_special_expense_id"
        ),
        db.Index("ix_event_cancellation_elenco_cancellation_id", "cancellation_id"),
        db.Index("ix_event_cancellation_elenco_talent_id", "talent_id"),
        db.Index("ix_event_cancellation_elenco_role_id", "role_id"),
        db.Index("ix_event_cancellation_elenco_day_event_id", "day_event_id"),
    )

    id = db.Column(db.Integer, primary_key=True)
    cancellation_id = db.Column(
        db.Integer, db.ForeignKey("event_cancellations.id", ondelete="CASCADE"), nullable=False
    )
    # Sem `ondelete`: artista com multa não some.
    talent_id = db.Column(db.Integer, db.ForeignKey("talents.id"), nullable=False)
    role_id = db.Column(
        db.Integer, db.ForeignKey("event_roles.id", ondelete="SET NULL"), nullable=True
    )
    # CASCADE e NOT NULL: dia cancelado não se exclui (FR-021); se a regra for furada, a linha sai
    # com o dia em vez de ficar sem dia.
    day_event_id = db.Column(
        db.Integer, db.ForeignKey("calendar_events.id", ondelete="CASCADE"), nullable=False
    )
    character_name = db.Column(db.String(120), nullable=False)
    cache_reference = db.Column(db.Numeric(12, 2), nullable=True)
    special_expense_id = db.Column(
        db.Integer, db.ForeignKey("special_expenses.id", ondelete="SET NULL"), nullable=True
    )

    cancelamento = db.relationship(
        "EventCancellation",
        foreign_keys=[cancellation_id],
        lazy=True,
        backref=db.backref(
            "elenco", cascade="all, delete-orphan", order_by="EventCancellationElenco.id", lazy=True
        ),
    )
    talent = db.relationship("Talent", foreign_keys=[talent_id], lazy=True)
    role = db.relationship("EventRole", foreign_keys=[role_id], lazy=True)
    day_event = db.relationship("CalendarEvent", foreign_keys=[day_event_id], lazy=True)
    special_expense = db.relationship("SpecialExpense", foreign_keys=[special_expense_id], lazy=True)


class NfcTag(db.Model):
    """Tag NFC embutida numa peça 3D entregue à cliente (feature 255).

    Cada linha é UMA unidade física: a URL pública gravada na tag
    (``/nfc/<code>``) é imutável e eterna — depois que a luminária está na casa da cliente,
    ninguém regrava. Todo o conteúdo da página é decidido pelo servidor a cada acesso, por isso
    a linha nunca é apagada (só ``is_active=False``) e ``code`` nunca muda.

    ``sequence`` é a numeração humana por item (nº 1, 2, 3… da luminária v1): é o rótulo que a
    equipe anota na tagzinha ao gravar em lote, para depois alocar "nº X → cliente Y" sem
    depender do código aleatório. ``event_id`` é o único vínculo mutável — o cliente vem de
    carona pelo evento (``EventClient``); evento apagado deixa a tag órfã de evento, nunca a
    derruba (``ondelete="SET NULL"``).
    """

    __tablename__ = "nfc_tags"
    __table_args__ = (
        db.UniqueConstraint("item_id", "sequence", name="uq_nfc_tags_item_sequence"),
        db.Index("ix_nfc_tags_item_id", "item_id"),
        db.Index("ix_nfc_tags_event_id", "event_id"),
        db.Index("ix_nfc_tags_client_id", "client_id"),
    )

    id               = db.Column(db.Integer, primary_key=True)
    code             = db.Column(db.String(20), nullable=False, unique=True, index=True)
    sequence         = db.Column(db.Integer, nullable=False)
    item_id          = db.Column(
        db.Integer, db.ForeignKey("acervo_3d_items.id"), nullable=False
    )
    event_id         = db.Column(
        db.Integer, db.ForeignKey("calendar_events.id", ondelete="SET NULL"), nullable=True
    )
    # Cliente DIRETA (2ª rodada): campanha de marketing/brinde para cliente em potencial, sem
    # show nenhum. Independente de `event_id`; na exibição, a direta ganha da contratante do
    # evento. Mesmo `SET NULL`: apagar a cliente nunca derruba a tag.
    client_id        = db.Column(
        db.Integer, db.ForeignKey("clients.id", ondelete="SET NULL"), nullable=True
    )
    is_active        = db.Column(db.Boolean, default=True, nullable=False, server_default="1")
    notes            = db.Column(db.Text, nullable=True)
    access_count     = db.Column(db.Integer, default=0, nullable=False, server_default="0")
    last_accessed_at = db.Column(db.DateTime, nullable=True)
    created_at       = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    item   = db.relationship("Acervo3DItem", lazy="joined", backref=db.backref("nfc_tags", lazy=True))
    event  = db.relationship("CalendarEvent", lazy=True)
    client = db.relationship("Client", lazy=True)


class NfcTagDelivery(db.Model):
    """Uma "entrega" anexada a uma tag NFC — o conteúdo extra que a cliente vê ao encostar o
    celular (feature 261).

    O nome é proposital: não é "o vídeo da tag" porque o vídeo é só a primeira espécie. Uma
    tabela nasce em vez de colunas soltas em `NfcTag` porque a próxima entrega (foto com link,
    por exemplo) não pode exigir migração nova — só uma linha nova com `kind` diferente. Hoje
    `kind` só assume `"video"`; `link_url` já existe para quando uma entrega for "abra este
    link" em vez de um arquivo hospedado aqui.

    `file_path` guarda só o NOME do arquivo em disco (não o caminho completo, não a URL) — mora
    em `NFC_MEDIA_FOLDER`, que é **irmão** de `UPLOAD_FOLDER` pelo mesmo motivo da feature 205:
    a rota `/uploads/<path>` exige login (`@login_required`) e a página da tag é pública, sem
    sessão. O arquivo só sai por `GET /api/nfc/<code>/entregas/<id>/media`, que revalida a cada
    requisição que a tag (e a entrega) seguem ativas.

    Por ora **1 vídeo ativo por tag**: `add_delivery` substitui a entrega de vídeo anterior (apaga
    linha e arquivo antigos) em vez de acumular — é a tabela que é extensível, não o comportamento
    ainda. `is_active` e `sort_order` já preparam o dia em que isso deixar de ser verdade (várias
    entregas por tag, mostradas em ordem) sem precisar de migração nova.
    """

    __tablename__ = "nfc_tag_deliveries"
    __table_args__ = (
        db.Index("ix_nfc_tag_deliveries_tag_id", "tag_id"),
        # A fila de conversão (feature 297) é sempre minúscula perto da tabela; o índice parcial
        # existe para o claim atômico não varrer tudo a cada 20 segundos, em cada worker.
        db.Index(
            "ix_nfc_tag_deliveries_fila", "processing_status",
            postgresql_where=db.text("processing_status <> 'pronto'"),
            sqlite_where=db.text("processing_status <> 'pronto'"),
        ),
    )

    id         = db.Column(db.Integer, primary_key=True)
    tag_id     = db.Column(
        db.Integer, db.ForeignKey("nfc_tags.id", ondelete="CASCADE"), nullable=False
    )
    kind       = db.Column(db.String(20), nullable=False)
    # Título exibido na página pública acima do conteúdo. `None` → a página usa a copy padrão
    # ("Um vídeo especial para você") em vez de mostrar um título vazio.
    title      = db.Column(db.String(200), nullable=True)
    file_path  = db.Column(db.String(500), nullable=True)
    link_url   = db.Column(db.String(500), nullable=True)
    is_active  = db.Column(db.Boolean, default=True, nullable=False, server_default="1")
    sort_order = db.Column(db.Integer, default=0, nullable=False, server_default="0")
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(
        db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )

    # ── Conversão e moldura (feature 297) ────────────────────────────────────
    # Até aqui a tabela não sabia NADA sobre o arquivo que apontava: nem peso, nem duração, nem
    # tipo. Foi por isso que ninguém percebeu que a equipe vinha subindo arquivos crus de câmera
    # (4K, até 76 Mbps, 147 MB) que celular nenhum conseguia carregar. As colunas abaixo existem
    # tanto para converter quanto para que o defeito seja VISÍVEL na tela da próxima vez.
    #
    # `source_file_path` é o arquivo cru recebido, em `nfc_media/entrada/`. Vive só entre o envio
    # e o fim da conversão. Fica em coluna, e não em memória, porque um deploy no meio do caminho
    # mata o processo e alguém precisa saber o que sobrou para limpar.
    source_file_path = db.Column(db.String(500), nullable=True)
    # `master_file_path` é a versão 1080p SEM moldura, em `nfc_media/mestres/`. É a origem de todo
    # reprocessamento: trocar a moldura depois não pede o vídeo de volta à equipe. Guardamos o
    # mestre e não o arquivo cru porque o cru custaria de 42 a 147 MB por vídeo e estouraria a cota
    # do backup no Drive, que já usa 6,5 GB dos 15 GB da conta de serviço.
    master_file_path = db.Column(db.String(500), nullable=True)
    mime_type = db.Column(db.String(60), nullable=True)
    file_size_bytes = db.Column(db.BigInteger, nullable=True)
    duration_seconds = db.Column(db.Numeric(7, 2), nullable=True)
    width = db.Column(db.Integer, nullable=True)
    height = db.Column(db.Integer, nullable=True)
    # A moldura está GRAVADA neste arquivo (decisão do dono em 09/09), não desenhada pela página.
    has_frame = db.Column(db.Boolean, default=False, nullable=False, server_default="0")
    # `pendente` → `processando` → `pronto` | `falhou`. O default é `pronto` para que as entregas
    # que já existiam quando esta migration rodou continuem visíveis sem nenhum UPDATE de linha:
    # elas são vídeos crus que funcionam mal, não vídeos ausentes. Quem as converte é o comando
    # `flask nfc reprocessar`, rodado à mão depois do deploy.
    processing_status = db.Column(
        db.String(20), default="pronto", nullable=False, server_default="pronto"
    )
    processing_error = db.Column(db.String(500), nullable=True)
    processed_at = db.Column(db.DateTime, nullable=True)

    tag = db.relationship(
        "NfcTag", lazy=True,
        backref=db.backref("deliveries", lazy=True, cascade="all, delete-orphan"),
    )


class NfcTagMessage(db.Model):
    """O recado que a cliente escreve de volta, na página da tag (feature 297).

    É a primeira via de volta do presente: até aqui a luminária só falava. A cliente assiste à
    mensagem especial, escreve, e o sistema agradece na hora.

    `client_id` é uma FOTOGRAFIA do vínculo no instante do envio, não uma referência viva. A tag
    pode ser reassociada a outra cliente depois (o `PATCH` de gestão permite), e o recado pertence
    a quem o recebeu naquele dia — reler o vínculo pela tag mentiria sobre o passado.

    O que esta tabela NÃO guarda, de propósito: IP, impressão do navegador, e-mail e telefone. É a
    menor superfície de dado pessoal que ainda cumpre o pedido; o controle de abuso é o limite de
    taxa da rota pública, que o flask-limiter faz em memória sem persistir nada.
    """

    __tablename__ = "nfc_tag_messages"
    __table_args__ = (
        db.Index("ix_nfc_tag_messages_tag", "tag_id", "created_at"),
        db.Index("ix_nfc_tag_messages_client", "client_id"),
    )

    id = db.Column(db.Integer, primary_key=True)
    tag_id = db.Column(
        db.Integer, db.ForeignKey("nfc_tags.id", ondelete="CASCADE"), nullable=False
    )
    client_id = db.Column(
        db.Integer, db.ForeignKey("clients.id", ondelete="SET NULL"), nullable=True
    )
    author_name = db.Column(db.String(120), nullable=True)
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=now_sp, nullable=False)
    # NULL = não lido. Mesma convenção de `notifications` (feature 272) — data em vez de booleano,
    # porque saber QUANDO a equipe leu vale mais do que saber apenas que leu.
    read_at = db.Column(db.DateTime, nullable=True)

    tag = db.relationship(
        "NfcTag", lazy=True,
        backref=db.backref("messages", lazy=True, cascade="all, delete-orphan"),
    )
    client = db.relationship("Client", lazy=True)


# ── Gestão de Marketing e Frequência (feature 204) ──────────────────────────


marketing_post_temas = db.Table(
    "marketing_post_temas",
    db.Column(
        "post_id", db.Integer,
        db.ForeignKey("marketing_posts.id", ondelete="CASCADE"), primary_key=True,
    ),
    db.Column(
        "catalog_item_id", db.Integer,
        db.ForeignKey("catalog_items.id", ondelete="CASCADE"), primary_key=True,
    ),
    db.Index("ix_marketing_post_temas_catalog_item_id", "catalog_item_id"),
)
"""Tabela de associação N:N entre ``MarketingPost`` e ``CatalogItem`` (feature 204+).

Um post pode falar de vários Temas ao mesmo tempo (ex.: um Reels que junta "15 Anos" e "Debutante"
no mesmo vídeo) — por isso a relação nasceu N:N em vez de uma segunda FK direta em
``marketing_posts``. ``ondelete="CASCADE"`` dos dois lados: a linha de associação não tem sentido
sem o post nem sem o Tema."""


class MarketingPost(db.Model):
    """Postagem planejada pela equipe de marketing — o card do Kanban (feature 204).

    ``status`` percorre ``MARKETING_STATUSES`` (``ideia`` → ``producao`` → ``revisao`` →
    ``pronto`` → ``agendado`` → ``publicado``); ``publish_date`` é a data em que o post foi (ou será)
    publicado e é o que alimenta o cálculo de frequência de ``MarketingFrequencyGoal``.

    Os três vínculos existem para o post não virar uma ilha:
    - ``temas`` — os **Temas** do catálogo de que o post fala (N:N — é por eles que a meta de
      frequência sabe que "15 Anos" foi postado, mesmo quando o post junta vários assuntos);
    - ``review_space_id`` — vínculo **1:1** com o módulo de Revisão de Mídia (feature 088): o
      material do post é aprovado lá, não numa segunda ferramenta paralela;
    - ``assignee_id`` — quem está com o card na mão.

    ``drive_folder_url`` é só texto de propósito: o acervo bruto (raw de filmagem) continua no
    Google Drive do time; o sistema guarda o atalho, não o arquivo.
    """

    __tablename__ = "marketing_posts"
    __table_args__ = (
        db.Index("ix_marketing_posts_status", "status"),
        db.Index("ix_marketing_posts_publish_date", "publish_date"),
    )

    id               = db.Column(db.Integer, primary_key=True)
    title            = db.Column(db.String(200), nullable=False)
    status           = db.Column(
        db.String(20), nullable=False, default="ideia", server_default="ideia",
    )
    deadline_date    = db.Column(db.Date, nullable=True)
    publish_date     = db.Column(db.Date, nullable=True)
    platform         = db.Column(db.String(40), nullable=True)
    drive_folder_url = db.Column(db.Text, nullable=True)
    # Link do post publicado (feature 256): chave que casa o card com as métricas reais do
    # export da Meta. Opcional — sem ele o auditor tenta por data + plataforma.
    permalink        = db.Column(db.String(500), nullable=True)
    notes            = db.Column(db.Text, nullable=True)

    assignee_id      = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    review_space_id  = db.Column(
        db.Integer, db.ForeignKey("review_spaces.id", ondelete="SET NULL"),
        nullable=True, unique=True,
    )
    # Feature 345: o card vira pedido de criativo. `tipo="anuncio"` só aceita tema liberado para
    # anúncio; `origem="rotina"` marca o pedido aberto pela rotina semanal. Card antigo continua
    # `post`/`pessoa` — nada muda para o que já existe.
    tipo              = db.Column(db.String(10), nullable=False, default="post", server_default="post")
    frente            = db.Column(db.String(16), nullable=True)
    formato           = db.Column(db.String(16), nullable=True)
    briefing_objetivo = db.Column(db.Text, nullable=True)
    briefing_mostrar  = db.Column(db.Text, nullable=True)
    briefing_letreiro = db.Column(db.Text, nullable=True)
    origem            = db.Column(db.String(10), nullable=False, default="pessoa", server_default="pessoa")
    # Feature 351: o ângulo da peça ("mãe que surpreende", "bastidores"). É por ele que o funil
    # compara custo por conversa entre ideias, não entre arquivos.
    conceito          = db.Column(db.String(120), nullable=True)

    created_at       = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at       = db.Column(
        db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )

    assignee     = db.relationship("User", lazy="joined", foreign_keys=[assignee_id])
    temas        = db.relationship("CatalogItem", secondary=marketing_post_temas, lazy="joined")
    review_space = db.relationship("ReviewSpace", lazy="joined")
    # `selectin`: a lista do Kanban carrega os vínculos de todos os cards numa consulta só.
    anuncios     = db.relationship(
        "MarketingPostAnuncio", backref="post", lazy="selectin",
        cascade="all, delete-orphan", order_by="MarketingPostAnuncio.id",
    )


class MarketingFrequencyGoal(db.Model):
    """Meta de frequência de postagem — "postar sobre 15 Anos a cada 15 dias" (feature 204).

    O motor de metas não guarda estado de cumprimento: ``last_posted_date`` e o status derivado
    (``on_track``/``delayed``) são **calculados na leitura** a partir dos ``MarketingPost`` já
    publicados (ver ``app/marketing/marketing_ops.py``). Assim nada precisa ser recalculado por
    job noturno, e mover um card para "publicado" já conserta a saúde da meta na hora.

    ``catalog_item_id`` é opcional: com Tema vinculado, o casamento é exato (o post aponta para o
    mesmo Tema); sem Tema, cai no casamento por ``name`` no título do post — é o caso de assunto
    que não existe como item do catálogo (ex.: "Bastidores").
    """

    __tablename__ = "marketing_frequency_goals"
    __table_args__ = (
        db.Index("ix_marketing_frequency_goals_catalog_item_id", "catalog_item_id"),
    )

    id                  = db.Column(db.Integer, primary_key=True)
    name                = db.Column(db.String(200), nullable=False)
    target_interval_days = db.Column(db.Integer, nullable=False)
    catalog_item_id     = db.Column(
        db.Integer, db.ForeignKey("catalog_items.id", ondelete="SET NULL"), nullable=True
    )
    created_at          = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    catalog_item = db.relationship("CatalogItem", lazy="joined")


# ── Auditor de marketing (feature 256) ──────────────────────────────────────
#
# Histórico do que a rotina semanal lê dos exports da Meta/Google. Duas granularidades
# convivem de propósito: post é FOTOGRAFIA (o export traz totais acumulados até a data do
# export), campanha e conta são POR PERÍODO/DIA. O lote de reembolso liga o gasto de anúncios
# de um mês civil ao Gasto Extra que o agente cria para o titular do cartão.


class MarketingAgentRun(db.Model):
    """Uma execução da rotina semanal do auditor de marketing (feature 256).

    ``run_id`` é o carimbo gerado na máquina do dono; repetir o mesmo ``run_id`` devolve o
    ``result_json`` guardado em vez de reprocessar (idempotência do ``POST /run``).
    """

    __tablename__ = "marketing_agent_runs"

    id = db.Column(db.Integer, primary_key=True)
    run_id = db.Column(db.String(40), nullable=False, unique=True)
    mode = db.Column(db.String(10), nullable=False)  # prod | local
    window_start = db.Column(db.DateTime, nullable=False)
    window_end = db.Column(db.DateTime, nullable=False)
    executed_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    files_accepted = db.Column(db.Integer, nullable=False, default=0, server_default="0")
    files_rejected = db.Column(db.Integer, nullable=False, default=0, server_default="0")
    posts_upserted = db.Column(db.Integer, nullable=False, default=0, server_default="0")
    campaigns_upserted = db.Column(db.Integer, nullable=False, default=0, server_default="0")
    account_upserted = db.Column(db.Integer, nullable=False, default=0, server_default="0")
    findings_json = db.Column(db.Text, nullable=True)
    result_json = db.Column(db.Text, nullable=True)
    report_sent = db.Column(db.Boolean, nullable=False, default=False, server_default="0")

    files = db.relationship(
        "MarketingImportFile", backref="run", lazy=True, cascade="all, delete-orphan"
    )


class MarketingImportFile(db.Model):
    """Um export lido da pasta de entrada; ``sha256`` único impede reprocessar o mesmo conteúdo."""

    __tablename__ = "marketing_import_files"

    id = db.Column(db.Integer, primary_key=True)
    run_id = db.Column(
        db.Integer, db.ForeignKey("marketing_agent_runs.id", ondelete="CASCADE"), nullable=False
    )
    filename = db.Column(db.String(300), nullable=False)
    sha256 = db.Column(db.String(64), nullable=False, unique=True)
    kind = db.Column(db.String(30), nullable=False)
    period_start = db.Column(db.Date, nullable=True)
    period_end = db.Column(db.Date, nullable=True)
    status = db.Column(db.String(10), nullable=False)  # accepted | rejected
    reason = db.Column(db.Text, nullable=True)
    row_count = db.Column(db.Integer, nullable=False, default=0, server_default="0")


class MarketingPostMetric(db.Model):
    """Fotografia de um post numa plataforma na data do export (feature 256).

    ``marketing_post_id`` liga ao card do painel; ``link_method`` registra como o vínculo foi
    feito (``permalink`` > ``date`` > ``none``) e nunca piora de uma rodada para outra.
    """

    __tablename__ = "marketing_post_metrics"
    __table_args__ = (
        db.UniqueConstraint(
            "platform", "platform_post_id", "snapshot_date",
            name="uq_marketing_post_metrics_snapshot",
        ),
        db.Index("ix_marketing_post_metrics_post", "marketing_post_id"),
        db.Index("ix_marketing_post_metrics_published", "published_at"),
    )

    id = db.Column(db.Integer, primary_key=True)
    platform = db.Column(db.String(20), nullable=False)
    platform_post_id = db.Column(db.String(80), nullable=False)
    permalink = db.Column(db.String(500), nullable=True)
    post_type = db.Column(db.String(40), nullable=True)
    caption = db.Column(db.String(300), nullable=True)
    published_at = db.Column(db.DateTime, nullable=True)
    snapshot_date = db.Column(db.Date, nullable=False)
    reach = db.Column(db.Integer, nullable=True)
    impressions = db.Column(db.Integer, nullable=True)
    likes = db.Column(db.Integer, nullable=True)
    comments = db.Column(db.Integer, nullable=True)
    saves = db.Column(db.Integer, nullable=True)
    shares = db.Column(db.Integer, nullable=True)
    views = db.Column(db.Integer, nullable=True)
    extra_json = db.Column(db.Text, nullable=True)
    marketing_post_id = db.Column(
        db.Integer, db.ForeignKey("marketing_posts.id", ondelete="SET NULL"), nullable=True
    )
    link_method = db.Column(db.String(10), nullable=False, default="none", server_default="none")
    run_id = db.Column(db.Integer, db.ForeignKey("marketing_agent_runs.id"), nullable=False)

    marketing_post = db.relationship("MarketingPost", lazy="joined")


class MarketingCampaignMetric(db.Model):
    """Métrica de uma campanha paga num período (diário quando ``period_start == period_end``)."""

    __tablename__ = "marketing_campaign_metrics"
    __table_args__ = (
        db.UniqueConstraint(
            "platform", "campaign_id", "period_start", "period_end",
            name="uq_marketing_campaign_metrics_period",
        ),
        db.Index("ix_marketing_campaign_metrics_platform_start", "platform", "period_start"),
    )

    id = db.Column(db.Integer, primary_key=True)
    platform = db.Column(db.String(20), nullable=False)
    campaign_id = db.Column(db.String(80), nullable=False)
    campaign_name = db.Column(db.String(200), nullable=False)
    period_start = db.Column(db.Date, nullable=False)
    period_end = db.Column(db.Date, nullable=False)
    is_daily = db.Column(db.Boolean, nullable=False, default=True, server_default="1")
    spend = db.Column(db.Numeric(12, 2), nullable=False)
    currency = db.Column(db.String(3), nullable=False, default="BRL", server_default="BRL")
    impressions = db.Column(db.Integer, nullable=True)
    reach = db.Column(db.Integer, nullable=True)
    clicks = db.Column(db.Integer, nullable=True)
    results = db.Column(db.Integer, nullable=True)
    conversions = db.Column(db.Integer, nullable=True)
    result_type = db.Column(db.String(80), nullable=True)
    # Feature 345: conversas iniciadas (Click-to-WhatsApp) e cadastros — o que o painel por frente
    # mostra. "Clique" não entra no painel de propósito: foi a métrica que enganou em 2026.
    conversations = db.Column(db.Integer, nullable=True)
    leads = db.Column(db.Integer, nullable=True)
    run_id = db.Column(db.Integer, db.ForeignKey("marketing_agent_runs.id"), nullable=False)


class MarketingAccountMetric(db.Model):
    """Seguidores/alcance da conta por dia e plataforma (feature 256)."""

    __tablename__ = "marketing_account_metrics"
    __table_args__ = (
        db.UniqueConstraint("platform", "metric_date", name="uq_marketing_account_metrics_day"),
    )

    id = db.Column(db.Integer, primary_key=True)
    platform = db.Column(db.String(20), nullable=False)
    metric_date = db.Column(db.Date, nullable=False)
    followers = db.Column(db.Integer, nullable=True)
    reach = db.Column(db.Integer, nullable=True)
    profile_views = db.Column(db.Integer, nullable=True)
    extra_json = db.Column(db.Text, nullable=True)
    run_id = db.Column(db.Integer, db.ForeignKey("marketing_agent_runs.id"), nullable=False)


class MarketingAdSpendBatch(db.Model):
    """Lote de reembolso de anúncios: uma plataforma × um mês civil → um Gasto Extra (feature 256).

    Enquanto o gasto está ``pendente`` o lote é atualizado a cada rodada (valor + linhas);
    quando o gasto deixa de estar pendente, ``frozen_at`` é carimbado e o lote não muda mais —
    diferenças posteriores viram achado no relatório, nunca alteração silenciosa.
    """

    __tablename__ = "marketing_ad_spend_batches"
    __table_args__ = (
        db.UniqueConstraint("platform", "month_ref", name="uq_marketing_ad_spend_batches_month"),
    )

    id = db.Column(db.Integer, primary_key=True)
    platform = db.Column(db.String(20), nullable=False)
    month_ref = db.Column(db.String(7), nullable=False)  # YYYY-MM
    special_expense_id = db.Column(
        db.Integer, db.ForeignKey("special_expenses.id", ondelete="CASCADE"),
        nullable=False, unique=True,
    )
    reported_total = db.Column(db.Numeric(12, 2), nullable=False)
    last_run_id = db.Column(db.Integer, db.ForeignKey("marketing_agent_runs.id"), nullable=False)
    frozen_at = db.Column(db.DateTime, nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    expense = db.relationship("SpecialExpense", lazy="joined")
    last_run = db.relationship("MarketingAgentRun", foreign_keys=[last_run_id], lazy="joined")
    lines = db.relationship(
        "MarketingAdSpendLine", backref="batch", lazy="joined",
        cascade="all, delete-orphan", order_by="MarketingAdSpendLine.amount.desc()",
    )


class MarketingAdSpendLine(db.Model):
    """Quanto cada campanha pesou no lote do mês — o detalhe que o financeiro vê ao abrir o gasto."""

    __tablename__ = "marketing_ad_spend_lines"

    id = db.Column(db.Integer, primary_key=True)
    batch_id = db.Column(
        db.Integer, db.ForeignKey("marketing_ad_spend_batches.id", ondelete="CASCADE"),
        nullable=False,
    )
    campaign_name = db.Column(db.String(200), nullable=False)
    amount = db.Column(db.Numeric(12, 2), nullable=False)
    clicks = db.Column(db.Integer, nullable=True)
    results = db.Column(db.Integer, nullable=True)


# ── Marketing integrado (feature 345) ───────────────────────────────────────


class MarketingFrente(db.Model):
    """Uma frente de negócio e o teto de custo por venda dela (feature 345).

    `teto_custo_venda` nulo = usa o padrão calculado (25% da margem bruta mediana da frente no
    último ano, `comando_ops.teto_padrao`). As 5 linhas nascem na migration.
    """

    __tablename__ = "marketing_frentes"

    slug = db.Column(db.String(16), primary_key=True)
    teto_custo_venda = db.Column(db.Numeric(12, 2), nullable=True)
    # Feature 351: o padrão do mês (o calendário vence mês a mês). Meta = todas as vendas da
    # frente no mês; verba = gasto em anúncio da frente no mês.
    meta_vendas_mes = db.Column(db.Integer, nullable=True)
    verba_mes = db.Column(db.Numeric(12, 2), nullable=True)
    updated_by_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    updated_at = db.Column(db.DateTime, nullable=True)


class MarketingCalendario(db.Model):
    """O calendário do ano por frente: meta, verba e foco de cada mês (feature 351).

    Era prosa na skill da rotina; virou dado para a rotina ler no contexto da semana e para a
    tela mostrar o mês corrente. `meta_vendas`/`verba` nulos = vale o padrão da frente. As 60
    linhas (5 frentes × 12 meses) nascem na migration.
    """

    __tablename__ = "marketing_calendario"
    __table_args__ = (
        db.UniqueConstraint("frente", "mes", name="uq_marketing_calendario_frente_mes"),
        db.CheckConstraint("mes BETWEEN 1 AND 12", name="ck_marketing_calendario_mes"),
    )

    id = db.Column(db.Integer, primary_key=True)
    frente = db.Column(
        db.String(16), db.ForeignKey("marketing_frentes.slug", ondelete="CASCADE"), nullable=False
    )
    mes = db.Column(db.SmallInteger, nullable=False)
    meta_vendas = db.Column(db.Integer, nullable=True)
    verba = db.Column(db.Numeric(12, 2), nullable=True)
    foco = db.Column(db.Text, nullable=True)
    updated_by_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    updated_at = db.Column(db.DateTime, nullable=True)


class MarketingCampanhaFrente(db.Model):
    """Correção manual da frente de uma campanha — vence o prefixo do nome (feature 345)."""

    __tablename__ = "marketing_campanha_frentes"
    __table_args__ = (
        db.UniqueConstraint("platform", "campaign_id", name="uq_marketing_campanha_frentes"),
    )

    id = db.Column(db.Integer, primary_key=True)
    platform = db.Column(db.String(20), nullable=False)
    campaign_id = db.Column(db.String(80), nullable=False)
    frente = db.Column(db.String(16), nullable=False)
    updated_by_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    updated_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)


class MarketingAdMetric(db.Model):
    """Desempenho de um anúncio num dia (feature 345) — o que mede cada peça do criativo.

    Upsert idempotente por (plataforma, anúncio, dia). O resumo por campanha continua em
    `marketing_campaign_metrics` (é ele que alimenta o reembolso da 256 e o painel por frente).
    """

    __tablename__ = "marketing_ad_metrics"
    __table_args__ = (
        db.UniqueConstraint("platform", "ad_id", "metric_date", name="uq_marketing_ad_metrics_day"),
        db.Index("ix_marketing_ad_metrics_campaign", "platform", "campaign_id", "metric_date"),
    )

    id = db.Column(db.Integer, primary_key=True)
    platform = db.Column(db.String(20), nullable=False)
    ad_id = db.Column(db.String(80), nullable=False)
    ad_name = db.Column(db.String(300), nullable=True)
    adset_id = db.Column(db.String(80), nullable=True)
    campaign_id = db.Column(db.String(80), nullable=True)
    campaign_name = db.Column(db.String(200), nullable=True)
    metric_date = db.Column(db.Date, nullable=False)
    spend = db.Column(db.Numeric(12, 2), nullable=False)
    currency = db.Column(db.String(3), nullable=False, default="BRL", server_default="BRL")
    impressions = db.Column(db.Integer, nullable=True)
    reach = db.Column(db.Integer, nullable=True)
    clicks = db.Column(db.Integer, nullable=True)
    conversations = db.Column(db.Integer, nullable=True)
    leads = db.Column(db.Integer, nullable=True)
    results = db.Column(db.Integer, nullable=True)
    updated_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)


class MarketingPostAnuncio(db.Model):
    """Vínculo card de marketing ↔ anúncio montado a partir dele (feature 345).

    `UNIQUE(platform, ad_id)`: um anúncio pertence a um card só — é o que permite somar o
    resultado da peça sem contar duas vezes.
    """

    __tablename__ = "marketing_post_anuncios"
    __table_args__ = (
        db.UniqueConstraint("platform", "ad_id", name="uq_marketing_post_anuncios_ad"),
    )

    id = db.Column(db.Integer, primary_key=True)
    post_id = db.Column(
        db.Integer, db.ForeignKey("marketing_posts.id", ondelete="CASCADE"), nullable=False
    )
    platform = db.Column(db.String(20), nullable=False)
    ad_id = db.Column(db.String(80), nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)


class MarketingProposta(db.Model):
    """Mudança na Meta/Google que a rotina propõe e só o Superadmin aprova (feature 345).

    Ciclo: `pendente` → `aprovada` | `recusada` | `expirada` (7 dias); `aprovada` → `executada` |
    `falhou` (só o agente marca). A rotina executa apenas o que está `aprovada`.
    """

    __tablename__ = "marketing_propostas"
    __table_args__ = (db.Index("ix_marketing_propostas_situacao", "situacao"),)

    id = db.Column(db.Integer, primary_key=True)
    tipo = db.Column(db.String(12), nullable=False)
    platform = db.Column(db.String(20), nullable=False)
    alvo_tipo = db.Column(db.String(10), nullable=False)
    alvo_id = db.Column(db.String(80), nullable=False)
    alvo_nome = db.Column(db.String(300), nullable=True)
    valor_antes = db.Column(db.String(200), nullable=True)
    valor_depois = db.Column(db.String(200), nullable=True)
    custo_dia_estimado = db.Column(db.Numeric(12, 2), nullable=True)
    # Feature 351: o valor em número (verba por dia) para somar o impacto do mês, e a frente
    # para mostrar o teto ao lado. O texto continua sendo o que a rotina escreveu.
    frente = db.Column(db.String(16), nullable=True)
    valor_antes_num = db.Column(db.Numeric(12, 2), nullable=True)
    valor_depois_num = db.Column(db.Numeric(12, 2), nullable=True)
    motivo = db.Column(db.Text, nullable=False)
    evidencia = db.Column(db.Text, nullable=True)
    post_id = db.Column(
        db.Integer, db.ForeignKey("marketing_posts.id", ondelete="SET NULL"), nullable=True
    )
    situacao = db.Column(db.String(10), nullable=False, default="pendente", server_default="pendente")
    criada_em = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    decidida_por_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    decidida_em = db.Column(db.DateTime, nullable=True)
    decisao_obs = db.Column(db.Text, nullable=True)
    executada_em = db.Column(db.DateTime, nullable=True)
    resultado_execucao = db.Column(db.Text, nullable=True)

    decidida_por = db.relationship("User", foreign_keys=[decidida_por_id], lazy="joined")
    post = db.relationship("MarketingPost", foreign_keys=[post_id], lazy="joined")


class MarketingDiario(db.Model):
    """Entrada do diário de decisões de marketing (feature 345).

    "A reavaliar" = `reavaliar_em <= hoje (SP)` e `avaliado_em` nulo. Proposta executada gera
    exatamente uma entrada (`proposta_id` único).
    """

    __tablename__ = "marketing_diario"

    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    motivo = db.Column(db.Text, nullable=False)
    evidencia = db.Column(db.Text, nullable=True)
    resultado_esperado = db.Column(db.Text, nullable=True)
    reavaliar_em = db.Column(db.Date, nullable=False)
    resultado_observado = db.Column(db.Text, nullable=True)
    veredito = db.Column(db.String(14), nullable=True)
    avaliado_em = db.Column(db.DateTime, nullable=True)
    origem = db.Column(db.String(10), nullable=False, default="pessoa", server_default="pessoa")
    proposta_id = db.Column(
        db.Integer, db.ForeignKey("marketing_propostas.id", ondelete="SET NULL"),
        nullable=True, unique=True,
    )
    autor_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    criado_em = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    # Feature 351: o teste estruturado. Com alvo + métrica, o servidor calcula o antes e o
    # depois na leitura; a linha de base é congelada na criação (o número que justificou a
    # mudança não pode andar depois). O controle é um alvo que ficou igual no mesmo período.
    alvo_platform = db.Column(db.String(20), nullable=True)
    alvo_tipo = db.Column(db.String(10), nullable=True)
    alvo_id = db.Column(db.String(80), nullable=True)
    alvo_nome = db.Column(db.String(300), nullable=True)
    metrica = db.Column(db.String(20), nullable=True)
    mudou_em = db.Column(db.Date, nullable=True)
    janela_dias = db.Column(db.SmallInteger, nullable=True)
    linha_base = db.Column(db.Numeric(14, 4), nullable=True)
    controle_tipo = db.Column(db.String(10), nullable=True)
    controle_id = db.Column(db.String(80), nullable=True)
    controle_nome = db.Column(db.String(300), nullable=True)

    autor = db.relationship("User", foreign_keys=[autor_id], lazy="joined")
    proposta = db.relationship("MarketingProposta", foreign_keys=[proposta_id], lazy="joined")


# ── Loja de Interações Virtuais (feature 205) ───────────────────────────────
#
# Canal B2C self-service que vende chamadas de vídeo de 10 min e vídeos gravados com Personagens
# do catálogo. Duas regras atravessam todas as tabelas abaixo:
#
# 1. **Dinheiro é sempre Numeric(12, 2)** (Princípio IX). A InfinitePay conta em centavos inteiros,
#    mas isso é característica do fornecedor: a conversão vive só em
#    `app/integracoes/infinitepay_client.py`. Nenhuma coluna aqui representa centavos.
# 2. **Nada é decidido pelo aviso de pagamento.** O webhook da operadora não é assinado, então ele
#    serve de gatilho; a verdade vem da reconsulta da cobrança. É por isso que existem
#    `VirtualPaymentNotification` (auditoria + idempotência) e `recheck_attempts`.


virtual_campaign_acervo = db.Table(
    "virtual_campaign_acervo",
    db.Column(
        "campaign_id", db.Integer,
        db.ForeignKey("virtual_campaigns.id", ondelete="CASCADE"), primary_key=True,
    ),
    db.Column(
        "acervo_3d_item_id", db.Integer,
        db.ForeignKey("acervo_3d_items.id", ondelete="CASCADE"), primary_key=True,
    ),
)
"""Peças do Acervo 3D liberadas para oferta numa campanha (feature 205, FR-006).

``CASCADE`` dos dois lados: a linha de associação não faz sentido sem a campanha nem sem a peça.
Liberar uma peça é decisão por campanha — o Acervo inteiro nunca é ofertado por padrão."""


class VirtualCampaign(db.Model):
    """A oferta publicada de um Personagem do catálogo (feature 205).

    Guarda tudo que a família lê antes de comprar (textos, capa, FAQ, prazo) e o estoque de vídeos
    gravados; os horários das chamadas vivem em ``VirtualCampaignSlot``. O vínculo é com
    ``CatalogCharacter`` — esta feature não cria cadastro paralelo de personagens (Princípio I).

    ``talent_id``/``figurino_sheet_id`` são o que a automação usa para pré-escalar o elenco quando
    a venda se efetiva; o padrão sugerido vem do figurino já vinculado ao personagem no catálogo.
    """

    __tablename__ = "virtual_campaigns"
    __table_args__ = (
        db.Index("ix_virtual_campaigns_status", "status"),
    )

    id                   = db.Column(db.Integer, primary_key=True)
    catalog_character_id = db.Column(
        db.Integer, db.ForeignKey("catalog_characters.id"), nullable=False
    )
    slug                 = db.Column(db.String(160), nullable=False, unique=True)
    status               = db.Column(
        db.String(20), nullable=False,
        default=VIRTUAL_CAMPAIGN_STATUS_RASCUNHO, server_default=VIRTUAL_CAMPAIGN_STATUS_RASCUNHO,
    )
    title                = db.Column(db.String(200), nullable=False)
    intro_html           = db.Column(db.Text, nullable=True)
    tolerance_terms      = db.Column(db.Text, nullable=True)
    # JSON: [{"pergunta": ..., "resposta": ...}] — renderizado só no fim da landing (FR-013).
    faq_json             = db.Column(db.Text, nullable=True)
    cover_url            = db.Column(db.String(500), nullable=True)
    whatsapp_phone       = db.Column(db.String(20), nullable=True)

    # Dinheiro em Numeric — ver a nota do bloco (Princípio IX).
    price_live           = db.Column(db.Numeric(12, 2), nullable=False)
    price_recorded       = db.Column(db.Numeric(12, 2), nullable=False)
    price_gift           = db.Column(db.Numeric(12, 2), nullable=False, server_default="0")

    recorded_capacity      = db.Column(db.Integer, nullable=False, server_default="0")
    recorded_sold          = db.Column(db.Integer, nullable=False, server_default="0")
    recorded_delivery_days = db.Column(db.Integer, nullable=False, server_default="7")
    # Feature 341: data em que todo vídeo vendido até ela fica pronto ("até 13/12"). A equipe grava
    # depois do dia das chamadas; "pagamento + dias" fazia um vídeo comprado em novembro vencer antes
    # de ser gravado. Nula = vale `recorded_delivery_days` (`virtuais_ops.prazo_do_video`).
    recorded_delivery_until = db.Column(db.Date, nullable=True)

    talent_id            = db.Column(db.Integer, db.ForeignKey("talents.id"), nullable=True)
    figurino_sheet_id    = db.Column(
        db.Integer, db.ForeignKey("figurino_sheets.id", ondelete="SET NULL"), nullable=True
    )

    max_reservations_per_origin = db.Column(db.Integer, nullable=False, server_default="5")
    reservation_window_minutes  = db.Column(db.Integer, nullable=False, server_default="60")
    # Feature 310 (R14): campanha publicada fora da vitrine, acessível só pelo link — para o teste
    # real de baixo valor não aparecer para o público, e para ofertas fechadas.
    listada = db.Column(db.Boolean, nullable=False, default=True, server_default="1")

    created_at = db.Column(db.DateTime, default=now_sp, nullable=False)
    updated_at = db.Column(
        db.DateTime, default=now_sp, onupdate=now_sp, nullable=False
    )

    character      = db.relationship("CatalogCharacter", lazy="joined")
    talent         = db.relationship("Talent", lazy="joined")
    figurino_sheet = db.relationship("FigurinoSheet", lazy=True)
    acervo_items   = db.relationship("Acervo3DItem", secondary=virtual_campaign_acervo, lazy=True)
    slots          = db.relationship(
        "VirtualCampaignSlot", back_populates="campaign", lazy=True,
        cascade="all, delete-orphan", order_by="VirtualCampaignSlot.start_at",
    )

    @property
    def faq_items(self) -> list:
        """Itens do FAQ decodificados (lista vazia se o JSON estiver corrompido)."""
        import json

        try:
            data = json.loads(self.faq_json or "[]")
        except (ValueError, TypeError):
            return []
        return data if isinstance(data, list) else []

    @property
    def recorded_available(self) -> int:
        """Quantos vídeos gravados ainda cabem na campanha (nunca negativo)."""
        return max((self.recorded_capacity or 0) - (self.recorded_sold or 0), 0)

    @property
    def is_public(self) -> bool:
        """True quando a campanha aceita novas reservas (FR-007)."""
        return self.status == VIRTUAL_CAMPAIGN_STATUS_PUBLICADA


class VirtualCampaignVisit(db.Model):
    """Quantas vezes a página de uma campanha foi aberta, por dia e origem (feature 344).

    É um CONTADOR, não um registro por visita: não guarda IP, aparelho nem nada de quem abriu — por
    isso não precisa de aviso de cookies. A linha única por campanha + dia + origem é o alvo do
    upsert (`virtuais_ops.registrar_visita`), que soma 1 sem ler antes.
    """

    __tablename__ = "virtual_campaign_visits"
    __table_args__ = (
        db.UniqueConstraint(
            "campaign_id", "day", "origem", name="uq_virtual_visit_campaign_day_origem"
        ),
    )

    id          = db.Column(db.Integer, primary_key=True)
    campaign_id = db.Column(
        db.Integer, db.ForeignKey("virtual_campaigns.id", ondelete="CASCADE"), nullable=False
    )
    day         = db.Column(db.Date, nullable=False)      # dia em São Paulo
    origem      = db.Column(db.String(20), nullable=False)  # uma de `VIRTUAL_ORIGENS`
    visits      = db.Column(db.Integer, nullable=False, default=0, server_default="0")


class VirtualCampaignSlot(db.Model):
    """Um horário de 10 minutos vendável de uma campanha (feature 205).

    ``UNIQUE(campaign_id, start_at)`` é o que torna a geração de horários idempotente: reexecutar a
    mesma janela não duplica nada (FR-004).

    Um slot está disponível quando ``status == 'livre'`` **ou** quando está ``'travado'`` com
    ``locked_until`` já vencido. A segunda condição é o que faz a expiração funcionar mesmo se a
    varredura atrasar — quem abre a landing já vê o horário livre, sem depender de job.
    """

    __tablename__ = "virtual_campaign_slots"
    __table_args__ = (
        db.UniqueConstraint("campaign_id", "start_at", name="uq_virtual_slot_campaign_start"),
        db.Index("ix_virtual_campaign_slots_status", "status"),
        db.Index("ix_virtual_campaign_slots_start_at", "start_at"),
    )

    id           = db.Column(db.Integer, primary_key=True)
    campaign_id  = db.Column(
        db.Integer, db.ForeignKey("virtual_campaigns.id", ondelete="CASCADE"), nullable=False
    )
    start_at     = db.Column(db.DateTime, nullable=False)
    status       = db.Column(
        db.String(20), nullable=False,
        default=VIRTUAL_SLOT_STATUS_LIVRE, server_default=VIRTUAL_SLOT_STATUS_LIVRE,
    )
    locked_until = db.Column(db.DateTime, nullable=True)
    order_id     = db.Column(db.Integer, db.ForeignKey("virtual_orders.id"), nullable=True)
    created_at   = db.Column(db.DateTime, default=now_sp, nullable=False)

    campaign = db.relationship("VirtualCampaign", back_populates="slots", lazy=True)

    def is_available(self, now=None) -> bool:
        """True se o horário pode ser reservado agora (livre, ou travado com lock vencido).

        ``now`` deve vir em **naive São Paulo** (use ``virtuais_ops.agora()``), a mesma convenção
        de ``start_at`` e ``locked_until``. O padrão existe só para chamadas soltas; quem compara
        contra horário de slot sempre passa o valor explicitamente.
        """
        moment = now or now_sp()
        if self.status == VIRTUAL_SLOT_STATUS_LIVRE:
            return True
        if self.status == VIRTUAL_SLOT_STATUS_TRAVADO:
            return self.locked_until is not None and self.locked_until <= moment
        return False


class VirtualOrder(db.Model):
    """A intenção de compra de uma família (feature 205).

    ``order_nsu`` é o identificador que viaja até a InfinitePay e volta em todo aviso — é a chave
    que liga notificação a pedido e a base da idempotência. ``public_token`` é o endereço não
    adivinhável da página de acompanhamento; sozinho ele só mostra status e horário: qualquer dado
    da criança exige também o telefone da compradora (FR-044a).

    Os valores são congelados na reserva (FR-022) — alterar o preço da campanha depois não mexe em
    pedido nenhum. Todos em ``Numeric``, ver a nota do bloco.
    """

    __tablename__ = "virtual_orders"
    __table_args__ = (
        db.Index("ix_virtual_orders_status", "status"),
        db.Index("ix_virtual_orders_campaign_id", "campaign_id"),
        db.Index("ix_virtual_orders_contact_phone", "contact_phone"),
        db.Index("ix_virtual_orders_created_at", "created_at"),
    )

    id          = db.Column(db.Integer, primary_key=True)
    campaign_id = db.Column(db.Integer, db.ForeignKey("virtual_campaigns.id"), nullable=False)
    slot_id     = db.Column(db.Integer, db.ForeignKey("virtual_campaign_slots.id"), nullable=True)
    modality    = db.Column(db.String(12), nullable=False)
    status      = db.Column(
        db.String(16), nullable=False,
        default=VIRTUAL_ORDER_STATUS_RESERVADO, server_default=VIRTUAL_ORDER_STATUS_RESERVADO,
    )
    order_nsu    = db.Column(db.String(64), nullable=False, unique=True)
    public_token = db.Column(db.String(43), nullable=False, unique=True)

    # Ficha da criança — dados sensíveis, só saem sob validação dupla (FR-044a).
    child_name            = db.Column(db.String(120), nullable=False)
    child_age             = db.Column(db.Integer, nullable=False)
    behavior_notes        = db.Column(db.Text, nullable=True)
    contact_phone         = db.Column(db.String(20), nullable=False)
    contact_phone_display = db.Column(db.String(30), nullable=True)
    contact_email         = db.Column(db.String(180), nullable=False)
    delivery_address      = db.Column(db.String(300), nullable=True)

    # Feature 344. `buyer_name` é de quem COMPRA (vai para o cadastro de clientes); os `child_*`
    # acima são de quem RECEBE e nunca saem da loja. O aceite de novidades é consentimento (LGPD,
    # art. 7º, I): nulo = não marcou; a versão diz qual texto a pessoa viu. `origem` é de onde veio
    # a visita que gerou o pedido (`VIRTUAL_ORIGENS`) — o funil da campanha soma por ela.
    buyer_name               = db.Column(db.String(120), nullable=True)
    marketing_opt_in_at      = db.Column(db.DateTime, nullable=True)
    marketing_opt_in_version = db.Column(db.String(20), nullable=True)
    origem                   = db.Column(db.String(20), nullable=True)

    gift_item_id = db.Column(db.Integer, db.ForeignKey("acervo_3d_items.id"), nullable=True)

    price_interaction = db.Column(db.Numeric(12, 2), nullable=False)
    price_gift        = db.Column(db.Numeric(12, 2), nullable=False, server_default="0")
    total_value       = db.Column(db.Numeric(12, 2), nullable=False)

    locked_until    = db.Column(db.DateTime, nullable=True)
    # 310b: Text, não String(500). O link da InfinitePay leva a cobrança inteira codificada num
    # parâmetro só (`lenc`) e cresce com o título, o e-mail e o segredo do aviso — em 11/11/2026
    # passou de 500 e a gravação falhava: a reserva dava erro 500 e o pedido ficava sem botão de
    # pagar. O tamanho é da operadora, não nosso; não há teto que valha.
    payment_url     = db.Column(db.Text, nullable=True)
    invoice_slug    = db.Column(db.String(120), nullable=True)
    transaction_nsu = db.Column(db.String(120), nullable=True)
    paid_at         = db.Column(db.DateTime, nullable=True)

    event_id = db.Column(db.Integer, db.ForeignKey("calendar_events.id"), nullable=True)
    # Link da SALA (Google Meet) — é o que a família recebe. Distinto de
    # `CalendarEvent.google_html_link`, que abre o Calendar e exige login no calendário.
    meet_url     = db.Column(db.String(500), nullable=True)
    meet_pending = db.Column(db.Boolean, nullable=False, default=False, server_default="0")
    # Progresso da política de retry da sala (FR-056/FR-057). `meet_pending` diz *que* falta sala;
    # estes dois dizem *onde a política parou* — e precisam ser coluna, não memória, porque a
    # varredura decide num ciclo e volta no seguinte, possivelmente em outro worker.
    meet_attempts        = db.Column(db.Integer, nullable=False, default=0, server_default="0")
    meet_last_attempt_at = db.Column(db.DateTime, nullable=True)

    origin_hash = db.Column(db.String(64), nullable=True)
    # Token do navegador que criou a reserva. Existe para o duplo clique devolver o mesmo pedido
    # em vez de travar um segundo horário (FR-026). Não dá para usar `origin_hash` no lugar: duas
    # famílias atrás do mesmo NAT compartilham origem, e uma receberia o pedido da outra.
    client_token = db.Column(db.String(64), nullable=True)
    # Tolerância quando a operadora não responde na expiração (FR-018a, FR-056).
    grace_until        = db.Column(db.DateTime, nullable=True)
    recheck_attempts   = db.Column(db.Integer, nullable=False, default=0, server_default="0")
    expired_unverified = db.Column(
        db.Boolean, nullable=False, default=False, server_default="0"
    )
    # Feature 310. Por que o liberado sem prova foi liberado: `nao_sei` = operadora fora (entra em
    # "a conferir"); nulo com `expired_unverified` = legado da 205. Abandono não marca nada (R-07).
    unverified_reason = db.Column(db.String(24), nullable=True)
    # Código da recusa da operadora ao criar o link (`external_checkout_not_enabled`…): é o que a
    # equipe precisa ver, e o que tira o pedido do teto por origem (FR-026).
    payment_link_error = db.Column(db.String(200), nullable=True)
    # Comprovante da operadora, quando chega por aviso ou retorno (FR-033).
    receipt_url = db.Column(db.String(500), nullable=True)
    # "A conferir" resolvido pela equipe (R-07): irreversível e auditado.
    conferido_em  = db.Column(db.DateTime, nullable=True)
    conferido_por = db.Column(db.String(120), nullable=True)
    # Tentativas de telefone na página do pedido (FR-044b).
    access_attempts      = db.Column(db.Integer, nullable=False, default=0, server_default="0")
    access_blocked_until = db.Column(db.DateTime, nullable=True)

    created_at = db.Column(db.DateTime, default=now_sp, nullable=False)
    updated_at = db.Column(
        db.DateTime, default=now_sp, onupdate=now_sp, nullable=False
    )

    campaign  = db.relationship("VirtualCampaign", lazy="joined")
    slot      = db.relationship("VirtualCampaignSlot", foreign_keys=[slot_id], lazy=True)
    gift_item = db.relationship("Acervo3DItem", lazy="joined")
    event     = db.relationship("CalendarEvent", lazy=True)


class VirtualPaymentNotification(db.Model):
    """Cada aviso de pagamento recebido da operadora (feature 205).

    Existe por três motivos inseparáveis:

    * **idempotência** — ``UNIQUE(transaction_nsu)`` faz a reentrega do mesmo aviso falhar na
      inserção, e é isso que impede evento, escala, presente e baixa de estoque duplicados
      (FR-028);
    * **segurança** — registra se o segredo do endereço conferia e o que a reconsulta na operadora
      respondeu; a decisão nunca vem do corpo do aviso (FR-027a/FR-027b);
    * **auditoria** — nada é descartado, nem aviso órfão, nem chamada com segredo errado (FR-034).
    """

    __tablename__ = "virtual_payment_notifications"
    __table_args__ = (
        db.Index("ix_virtual_payment_notifications_order_id", "order_id"),
    )

    id              = db.Column(db.Integer, primary_key=True)
    order_id        = db.Column(db.Integer, db.ForeignKey("virtual_orders.id"), nullable=True)
    order_nsu       = db.Column(db.String(64), nullable=True)
    transaction_nsu = db.Column(db.String(120), nullable=True, unique=True)
    raw_payload     = db.Column(db.Text, nullable=True)
    secret_ok       = db.Column(db.Boolean, nullable=False, default=False, server_default="0")
    # 'paid' | 'unpaid' | 'divergent' | 'unavailable' | 'error'
    recheck_result  = db.Column(db.String(20), nullable=True)
    recheck_payload = db.Column(db.Text, nullable=True)
    # Desfechos em `constants.VIRTUAL_AVISO_*` (feature 310; os da 205 continuam nas linhas antigas).
    outcome         = db.Column(db.String(24), nullable=True)
    message         = db.Column(db.Text, nullable=True)
    # Feature 310 (R2): a rota só grava e responde; o processamento roda fora da requisição. `state`
    # é o claim por linha (pendente → processando → decidido) e o par attempts/last_attempt_at é a
    # política de reprocessamento (R-06).
    state           = db.Column(db.String(12), nullable=False, default="pendente",
                                server_default="pendente")
    attempts        = db.Column(db.Integer, nullable=False, default=0, server_default="0")
    last_attempt_at = db.Column(db.DateTime, nullable=True)
    resolvido_em    = db.Column(db.DateTime, nullable=True)
    resolvido_por   = db.Column(db.String(120), nullable=True)
    created_at      = db.Column(db.DateTime, default=now_sp, nullable=False)

    order = db.relationship(
        "VirtualOrder", lazy=True, backref=db.backref("notifications", lazy=True)
    )


class VirtualPaymentInbox(db.Model):
    """O aviso de pagamento como chegou ao ``manto-avisos``, antes de qualquer decisão (feature 340).

    Quem escreve é o receptor (``servicos/avisos/app.py``), um serviço sem disco que não cai num push;
    quem drena é o backend (``virtuais_ops.drenar_caixa_de_avisos``), que passa o corpo para
    ``registrar_aviso`` — a mesma porta do aviso direto da 310. A caixa existe porque a InfinitePay só
    reenvia com 400: um 502 de deploy perdia o aviso.

    Guarda o corpo e o resultado da conferência do segredo **na chegada** (``secret_ok``), nunca o
    segredo. Relógio de São Paulo, como as demais ``virtual_*``.
    """

    __tablename__ = "virtual_payment_inbox"
    __table_args__ = (
        db.Index(
            "ix_virtual_payment_inbox_pendentes", "id",
            postgresql_where=db.text("drained_at IS NULL"),
        ),
    )

    id              = db.Column(db.Integer, primary_key=True)
    received_at     = db.Column(db.DateTime, default=now_sp, nullable=False)
    body            = db.Column(db.Text, nullable=False)
    secret_ok       = db.Column(db.Boolean, nullable=False, default=False, server_default="0")
    # Arrendamento do dreno: reivindicada há mais de `VIRTUAL_CAIXA_ARRENDAMENTO_MIN` sem dreno, a
    # linha volta a ser elegível (processo morto no meio). Trava de linha não serve aqui: as funções
    # da 310 fazem commit e a soltariam no meio do trabalho.
    claimed_at      = db.Column(db.DateTime, nullable=True)
    attempts        = db.Column(db.Integer, nullable=False, default=0, server_default="0")
    error           = db.Column(db.Text, nullable=True)
    # Registrado na fila da 310: daqui em diante quem responde é a `reprocessar_avisos`.
    drained_at      = db.Column(db.DateTime, nullable=True)
    notification_id = db.Column(
        db.Integer,
        db.ForeignKey("virtual_payment_notifications.id", ondelete="SET NULL"),
        nullable=True,
    )
    alerted_at      = db.Column(db.DateTime, nullable=True)


class VirtualMediaDelivery(db.Model):
    """A unidade de trabalho da Fila de Produção de Mídia (feature 205).

    Nasce de um pedido pago (1:1) e percorre ``pendente`` → ``gravando`` → ``finalizado``, os três
    únicos estados (FR-048a). Enviar o vídeo é a **ação** que permite chegar a ``finalizado``,
    nunca um estado próprio.

    ``video_path`` é caminho interno de armazenamento e **não é divulgável**: o vídeo só sai por um
    endpoint que valida o acesso a cada requisição (FR-038e). Um vídeo em que o nome da criança é
    dito em voz alta não pode depender de o endereço não vazar.
    """

    __tablename__ = "virtual_media_deliveries"
    __table_args__ = (
        db.Index("ix_virtual_media_deliveries_status", "status"),
        db.Index("ix_virtual_media_deliveries_due_date", "due_date"),
    )

    id       = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(
        db.Integer, db.ForeignKey("virtual_orders.id", ondelete="CASCADE"),
        nullable=False, unique=True,
    )
    status   = db.Column(
        db.String(16), nullable=False,
        default=VIRTUAL_PRODUCTION_STATUS_PENDENTE,
        server_default=VIRTUAL_PRODUCTION_STATUS_PENDENTE,
    )
    due_date = db.Column(db.Date, nullable=True)

    video_path         = db.Column(db.String(500), nullable=True)
    video_mime         = db.Column(db.String(60), nullable=True)
    video_size_bytes   = db.Column(db.BigInteger, nullable=True)
    video_published_at = db.Column(db.DateTime, nullable=True)
    last_upload_error  = db.Column(db.Text, nullable=True)
    # Quando a equipe foi alertada do prazo se aproximando (FR-057). Marcador de idempotência, não
    # de status: sem ele a varredura alertaria a cada ciclo, e alerta de minuto em minuto é alerta
    # que ninguém lê.
    deadline_alert_at  = db.Column(db.DateTime, nullable=True)

    updated_by_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    created_at    = db.Column(db.DateTime, default=now_sp, nullable=False)
    updated_at    = db.Column(
        db.DateTime, default=now_sp, onupdate=now_sp, nullable=False
    )

    order = db.relationship(
        "VirtualOrder", lazy="joined",
        backref=db.backref("media_delivery", uselist=False, cascade="all, delete-orphan"),
    )
    updated_by = db.relationship("User", lazy=True)


class VirtualRefundRequest(db.Model):
    """Devolução a executar quando um pagamento cai em horário indisponível (feature 205).

    Existe porque a InfinitePay não publica API de estorno: o sistema garante que a devolução seja
    aberta, rastreada e cobrada até a conclusão, mas quem devolve o dinheiro é uma pessoa, no
    painel da operadora (FR-042/FR-043). ``invoice_slug`` e ``transaction_nsu`` estão aqui para a
    equipe achar a cobrança sem sair procurando.
    """

    __tablename__ = "virtual_refund_requests"
    __table_args__ = (
        db.Index("ix_virtual_refund_requests_status", "status"),
    )

    id              = db.Column(db.Integer, primary_key=True)
    order_id        = db.Column(db.Integer, db.ForeignKey("virtual_orders.id"), nullable=False)
    amount          = db.Column(db.Numeric(12, 2), nullable=False)
    reason          = db.Column(db.String(40), nullable=False, server_default="conflito_horario")
    status          = db.Column(
        db.String(16), nullable=False,
        default=VIRTUAL_REFUND_STATUS_PENDENTE, server_default=VIRTUAL_REFUND_STATUS_PENDENTE,
    )
    invoice_slug    = db.Column(db.String(120), nullable=True)
    transaction_nsu = db.Column(db.String(120), nullable=True)
    resolved_by_id  = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    resolved_at     = db.Column(db.DateTime, nullable=True)
    created_at      = db.Column(db.DateTime, default=now_sp, nullable=False)

    order       = db.relationship("VirtualOrder", lazy="joined")
    resolved_by = db.relationship("User", lazy=True)


class VirtualOrderNotification(db.Model):
    """Registro de cada aviso automático enviado à família (feature 205).

    **É a trava de idempotência do aviso**, não só um log: ``UNIQUE(order_id, kind)`` garante que
    cada tipo saia no máximo uma vez por pedido (FR-028a). A linha é gravada na mesma transação que
    decide enviar, **antes** do disparo — a violação de unicidade é o que impede o segundo envio
    quando a operadora reentrega o mesmo aviso de pagamento (FR-028b).

    Reenvio deliberado pela equipe apaga a linha; nunca burla a restrição.
    """

    __tablename__ = "virtual_order_notifications"
    __table_args__ = (
        db.UniqueConstraint("order_id", "kind", name="uq_virtual_order_notification_kind"),
    )

    id            = db.Column(db.Integer, primary_key=True)
    order_id      = db.Column(
        db.Integer, db.ForeignKey("virtual_orders.id", ondelete="CASCADE"), nullable=False
    )
    kind          = db.Column(db.String(24), nullable=False)
    sent_ok       = db.Column(db.Boolean, nullable=False, default=False, server_default="0")
    error_message = db.Column(db.Text, nullable=True)
    created_at    = db.Column(db.DateTime, default=now_sp, nullable=False)
    # Progresso da entrega deste aviso (FR-056). A **trava** é do aviso (`UNIQUE(order_id, kind)`,
    # um por pedido e tipo); o **retry** é da entrega dele. Separar os dois é o que permite
    # retentar o envio sem nunca abrir brecha para um segundo e-mail.
    attempts        = db.Column(db.Integer, nullable=False, default=0, server_default="0")
    last_attempt_at = db.Column(db.DateTime, nullable=True)

    order = db.relationship(
        "VirtualOrder", lazy=True,
        backref=db.backref("sent_notifications", lazy=True, cascade="all, delete-orphan"),
    )


class EmailBounce(db.Model):
    """Uma devolução de email detectada na caixa do remetente (feature 219).

    O talento se cadastra com o email errado (``hotmail.con``) ou com a caixa lotada, e a falha só
    aparece como um aviso do Mail Delivery Subsystem na caixa de quem enviou — invisível para o
    sistema. Uma varredura IMAP periódica lê essas devoluções, extrai o destinatário e o motivo do
    bloco ``message/delivery-status``, e vira fila de contato para o casting.

    **Só grava quando o destinatário casa com um talento ou usuário da plataforma.** Devolução de
    email pessoal de quem opera a conta não entra no banco — o escopo é a comunicação da Manto.

    Uma linha por mensagem de devolução (``message_id`` único = idempotência: reler a caixa não
    duplica). O agrupamento por endereço é feito na leitura, em `bounce_ops.pending_queue`.
    """

    __tablename__ = "email_bounces"
    __table_args__ = (
        db.Index("ix_email_bounces_email", "email"),
        db.Index("ix_email_bounces_talent_id", "talent_id"),
        db.Index("ix_email_bounces_resolved_at", "resolved_at"),
    )

    id = db.Column(db.Integer, primary_key=True)

    # `Message-Id` da devolução — a trava de idempotência da varredura.
    message_id = db.Column(db.String(300), nullable=False, unique=True)

    # Endereço que falhou, sempre minúsculo (`Final-Recipient`).
    email = db.Column(db.String(200), nullable=False)
    talent_id = db.Column(db.Integer, db.ForeignKey("talents.id", ondelete="CASCADE"), nullable=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"), nullable=True)

    # Classificação derivada do código estendido — a ação do casting muda com ela:
    # caixa_cheia → avisar para liberar espaço; endereco_invalido/dominio_invalido → pegar o
    # email certo; bloqueado/outro → investigar.
    kind = db.Column(db.String(24), nullable=False)
    # `Action:` do DSN — "failed" (definitivo) ou "delayed" (o servidor ainda vai retentar).
    is_permanent = db.Column(db.Boolean, nullable=False, default=True, server_default="1")

    status_code = db.Column(db.String(12), nullable=True)   # "5.1.2", "4.2.2"…
    diagnostic = db.Column(db.Text, nullable=True)          # `Diagnostic-Code`, para depurar
    original_subject = db.Column(db.String(300), nullable=True)  # qual mensagem voltou

    occurred_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    # Resolução é por **endereço**, não por mensagem: marcar resolvido carimba todas as linhas
    # daquele email (ver `bounce_ops.resolve_email`).
    resolved_at = db.Column(db.DateTime, nullable=True)
    resolved_by_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    resolution_note = db.Column(db.Text, nullable=True)

    talent = db.relationship("Talent", lazy="joined", foreign_keys=[talent_id])
    user = db.relationship("User", lazy="joined", foreign_keys=[user_id])
    resolved_by = db.relationship("User", lazy=True, foreign_keys=[resolved_by_id])


class FigurinoProducao(db.Model):
    """Pedido de produção de uma peça de figurino (feature 225).

    É a entidade que faltava entre o catálogo e o caixa. ``FigurinoSheet`` descreve o figurino
    **pronto** de um personagem (a peça é uma string dentro de um JSON, sem identidade);
    ``SpecialExpense`` registra o dinheiro **depois** que saiu. No meio — o trabalho de produzir,
    com responsável, prazo e evolução — não havia nada, e por isso os oito lançamentos do figurino
    das Cartas (Alice/Cuiabá) ficam soltos, sem nada dizendo que são um trabalho só.

    O vínculo com evento e com ficha é **opcional** de propósito: cinco dos 40 gastos de figurino
    de hoje são produção de acervo, sem show ("Mascotes Copa 4/4", "SAPATO GABBY HUMANA").
    """

    __tablename__ = "figurino_producoes"
    __table_args__ = (
        db.Index("ix_figurino_producoes_status", "status"),
        db.Index("ix_figurino_producoes_responsible_id", "responsible_id"),
        db.Index("ix_figurino_producoes_event_id", "event_id"),
        db.Index("ix_figurino_producoes_due_date", "due_date"),
    )

    id          = db.Column(db.Integer, primary_key=True)
    title       = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)
    status      = db.Column(
        db.String(20), nullable=False,
        default=FIGURINO_PROD_SOLICITADO, server_default=FIGURINO_PROD_SOLICITADO,
    )
    quantity    = db.Column(db.Integer, nullable=False, default=1, server_default="1")

    # `producao` cria o que não existe; `manutencao` mexe no que já existe (feature 225b) —
    # conserto de defeito relatado no evento, ajuste para uma data, adaptação. Boa parte da
    # manutenção não tem compra nenhuma: é trabalho manual que hoje se combina por voz e some.
    kind = db.Column(
        db.String(20), nullable=False,
        default=FIGURINO_KIND_PRODUCAO, server_default=FIGURINO_KIND_PRODUCAO,
    )
    # Só faz sentido em `manutencao`: a peça pode ir para o próximo evento assim, ou não pode?
    # É a única informação da manutenção que muda uma decisão — a de escalar ou não aquele boneco.
    severity = db.Column(db.String(20), nullable=True)

    # SET NULL, não CASCADE: excluir o evento não pode apagar o pedido — o trabalho existiu e o
    # dinheiro saiu. Mesma regra que a feature 224 teve que aplicar a `special_expenses.event_id`
    # (lá o NO ACTION original quebrava a exclusão do evento com violação de chave estrangeira).
    event_id = db.Column(
        db.Integer, db.ForeignKey("calendar_events.id", ondelete="SET NULL"), nullable=True
    )
    figurino_sheet_id = db.Column(
        db.Integer, db.ForeignKey("figurino_sheets.id", ondelete="SET NULL"), nullable=True
    )

    requested_by_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    responsible_id  = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    approved_by_id  = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    approved_at     = db.Column(db.DateTime, nullable=True)

    due_date       = db.Column(db.Date, nullable=True)
    estimated_cost = db.Column(db.Numeric(10, 2), nullable=True)

    done_at             = db.Column(db.DateTime, nullable=True)
    cancelled_at        = db.Column(db.DateTime, nullable=True)
    cancellation_reason = db.Column(db.Text, nullable=True)

    # Compromisso criado na agenda da empresa com a pessoa responsável como convidada (FR-022).
    # Guardado para poder mover (mudou o prazo), reconvidar (mudou o responsável) e apagar
    # (pedido pronto ou cancelado) sem depender de busca por título.
    google_event_id = db.Column(db.String(200), nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(
        db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )

    event          = db.relationship("CalendarEvent", lazy="joined", foreign_keys=[event_id])
    figurino_sheet = db.relationship("FigurinoSheet", lazy="joined")
    requested_by   = db.relationship("User", lazy="joined", foreign_keys=[requested_by_id])
    responsible    = db.relationship("User", lazy="joined", foreign_keys=[responsible_id])
    approved_by    = db.relationship("User", lazy=True, foreign_keys=[approved_by_id])

    anexos = db.relationship(
        "FigurinoProducaoAnexo", back_populates="producao",
        cascade="all, delete-orphan", order_by="FigurinoProducaoAnexo.created_at",
    )
    logs = db.relationship(
        "FigurinoProducaoLog", back_populates="producao",
        cascade="all, delete-orphan", order_by="FigurinoProducaoLog.created_at.desc()",
    )

    @property
    def is_open(self) -> bool:
        """True enquanto o pedido ainda dá trabalho a alguém."""
        return self.status in FIGURINO_PROD_ABERTOS

    @property
    def is_manutencao(self) -> bool:
        return self.kind == FIGURINO_KIND_MANUTENCAO

    @property
    def is_compra(self) -> bool:
        """True quando o pedido é de compra (feature 225c) — ninguém produz, alguém compra."""
        return self.kind == FIGURINO_KIND_COMPRA

    @property
    def impede_uso(self) -> bool:
        """True quando a peça **não pode** ir para um evento até isto ser resolvido.

        É o que alimenta o aviso na ficha e no elenco do evento: sem ele, o defeito relatado numa
        festa vira uma conversa que ninguém lembra na hora de separar o figurino da próxima.
        """
        return (
            self.is_open
            and self.is_manutencao
            and self.severity == FIGURINO_SEV_IMPEDE
        )

    @property
    def prazo_efetivo(self):
        """Prazo do pedido, caindo na data do evento quando ninguém informou um (FR-004)."""
        if self.due_date:
            return self.due_date
        if self.event and self.event.start_at:
            return self.event.start_at.date()
        return None

    @property
    def dias_para_prazo(self) -> int | None:
        """Dias até o prazo (negativo se venceu); None quando não há prazo."""
        prazo = self.prazo_efetivo
        if not prazo:
            return None
        return (prazo - now_sp().date()).days

    @property
    def is_late(self) -> bool:
        """True quando o prazo já passou e o pedido continua aberto."""
        dias = self.dias_para_prazo
        return self.is_open and dias is not None and dias < 0

    @property
    def total_gasto(self):
        """Soma dos gastos extras **aprovados** vinculados ao pedido.

        Só aprovados: é o mesmo recorte da DRE e da planilha de pagamentos, e um pedido não pode
        exibir um total que o financeiro ainda não reconheceu.
        """
        from decimal import Decimal

        return sum(
            (g.amount or Decimal("0")) for g in self.gastos if g.status == "aprovado"
        ) or Decimal("0")


class FigurinoProducaoAnexo(db.Model):
    """Foto de evolução ou orçamento de fornecedor anexado a um pedido (feature 225).

    Uma tabela só, com ``kind`` discriminando, porque a forma do dado é a mesma (arquivo + nome
    original + quem subiu). ``supplier_name``/``amount`` só fazem sentido em ``kind="orcamento"``,
    e existem para o que o cliente pediu: colocar as propostas lado a lado antes de decidir.
    """

    __tablename__ = "figurino_producao_anexos"
    __table_args__ = (
        db.Index("ix_figurino_producao_anexos_producao_id", "producao_id"),
    )

    id         = db.Column(db.Integer, primary_key=True)
    producao_id = db.Column(
        db.Integer, db.ForeignKey("figurino_producoes.id", ondelete="CASCADE"), nullable=False
    )
    kind          = db.Column(db.String(20), nullable=False, default=FIGURINO_ANEXO_FOTO)
    file_path     = db.Column(db.String(500), nullable=False)
    original_name = db.Column(db.String(255), nullable=True)
    caption       = db.Column(db.String(300), nullable=True)

    # Só para kind="orcamento".
    supplier_name = db.Column(db.String(200), nullable=True)
    amount        = db.Column(db.Numeric(10, 2), nullable=True)

    uploaded_by_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    producao    = db.relationship("FigurinoProducao", back_populates="anexos")
    uploaded_by = db.relationship("User", lazy="joined", foreign_keys=[uploaded_by_id])


class FigurinoProducaoLog(db.Model):
    """Uma linha do histórico de evolução de um pedido de produção (feature 225).

    Mesma forma de ``EventLog`` (autor + papel + texto), porque é a mesma coisa: a narrativa que
    alguém lê depois para entender o que aconteceu. A diferença é ``photo_path`` — aqui a foto faz
    parte do relato ("ficou assim hoje"), que é exatamente o "mini histórico de evolução" pedido.
    ``status_from``/``status_to`` ficam preenchidos quando a linha nasceu de uma mudança de estado.
    """

    __tablename__ = "figurino_producao_logs"
    __table_args__ = (
        db.Index("ix_figurino_producao_logs_producao_id", "producao_id"),
    )

    id          = db.Column(db.Integer, primary_key=True)
    producao_id = db.Column(
        db.Integer, db.ForeignKey("figurino_producoes.id", ondelete="CASCADE"), nullable=False
    )
    actor_name  = db.Column(db.String(120), nullable=False, default="Sistema")
    actor_role  = db.Column(db.String(120), nullable=True)
    message     = db.Column(db.Text, nullable=False)
    photo_path  = db.Column(db.String(500), nullable=True)
    status_from = db.Column(db.String(20), nullable=True)
    status_to   = db.Column(db.String(20), nullable=True)
    created_at  = db.Column(db.DateTime, default=now_sp, nullable=False)

    producao = db.relationship("FigurinoProducao", back_populates="logs")


class ContaRecebimento(db.Model):
    """Conta bancária da empresa que recebe dinheiro de cliente (feature 318).

    O aviso de PIX do Inter diz "na conta <número>"; é por esse número que o PIX sabe em qual conta
    entrou (Inter MEI × Inter Prime). As linhas nascem na migration **sem número** — número de conta
    não vai para o repositório — e o Superadmin preenche na tela. Responde a pergunta do contador:
    quanto entrou no MEI.
    """

    __tablename__ = "contas_recebimento"

    id = db.Column(db.Integer, primary_key=True)
    apelido = db.Column(db.String(60), nullable=False, unique=True)
    titular_tipo = db.Column(db.String(10), nullable=False)  # "mei" | "pj"
    banco = db.Column(db.String(30), nullable=False)  # "inter" | "infinitepay" | "cora"
    numero_conta = db.Column(db.String(30), nullable=True, unique=True)
    ativa = db.Column(db.Boolean, nullable=False, default=True, server_default="1")
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)


class LinkCartao(db.Model):
    """Link de pagamento no cartão gerado para uma venda (feature 382, Entrega 2).

    Nasce na InfinitePay pelo valor que a Manto quer receber: a taxa do parcelamento é da cliente e é
    somada pela operadora no checkout. Pertence ao **principal** da venda. Carimbos no relógio de São
    Paulo (`now_sp`), como as tabelas da loja: `valido_ate` é comparado com o mesmo relógio.

    Três restrições são a regra, não otimização:

    * ``order_nsu`` único — é por ele que o aviso da operadora acha o link;
    * ``transaction_nsu`` único e ``pagamento_id`` único — o mesmo pagamento da operadora nunca vira
      dois lançamentos, e um link origina um lançamento só (FR-026);
    * ``chave`` única — dois toques em "Gerar link" devolvem o mesmo link.

    "Vencido" não é gravado: é ``aguardando`` com ``valido_ate`` no passado. A operadora não oferece
    cancelamento: ``cancelado`` vale só aqui, e o pagamento que chegar depois entra com ``pendencia``.
    Sem relacionamento a partir de ``CalendarEvent``: excluir o evento apaga os links pelo CASCADE.
    """

    __tablename__ = "links_cartao"
    __table_args__ = (
        db.Index("ix_links_cartao_event_id", "event_id"),
        db.CheckConstraint("valor > 0", name="ck_links_cartao_valor"),
        db.CheckConstraint(
            "situacao IN ('aguardando','pago','cancelado')", name="ck_links_cartao_situacao"
        ),
    )

    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(
        db.Integer, db.ForeignKey("calendar_events.id", ondelete="CASCADE"), nullable=False
    )
    order_nsu = db.Column(db.String(64), nullable=False, unique=True)
    chave = db.Column(db.String(40), nullable=True, unique=True)
    valor = db.Column(db.Numeric(12, 2), nullable=False)
    situacao = db.Column(
        db.String(12), nullable=False, default="aguardando", server_default="aguardando"
    )
    payment_url = db.Column(db.Text, nullable=False)
    valido_ate = db.Column(db.DateTime, nullable=False)
    criado_em = db.Column(db.DateTime, default=now_sp, nullable=False)
    criado_por_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    cancelado_em = db.Column(db.DateTime, nullable=True)
    cancelado_por_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    pago_em = db.Column(db.DateTime, nullable=True)
    # O que a cliente pagou à operadora (com a taxa). O lançado na venda é `valor`.
    valor_pago = db.Column(db.Numeric(12, 2), nullable=True)
    parcelas = db.Column(db.Integer, nullable=True)
    forma = db.Column(db.String(20), nullable=True)  # `capture_method`: credit_card | pix
    # Identificadores da operadora: gravados só depois de a reconsulta provar o pagamento.
    transaction_nsu = db.Column(db.String(120), nullable=True, unique=True)
    invoice_slug = db.Column(db.String(120), nullable=True)
    receipt_url = db.Column(db.Text, nullable=True)
    pagamento_id = db.Column(
        db.Integer, db.ForeignKey("event_payments.id", ondelete="SET NULL"), nullable=True, unique=True
    )
    pendencia = db.Column(db.String(30), nullable=True)
    # O PIX de repasse (InfinitePay → banco) que este link explicou: não serve a outro repasse.
    repasse_pix_id = db.Column(
        db.Integer, db.ForeignKey("pix_recebidos.id", ondelete="SET NULL"), nullable=True
    )

    event = db.relationship("CalendarEvent", lazy=True)
    criado_por = db.relationship("User", foreign_keys=[criado_por_id], lazy=True)
    pagamento = db.relationship("EventPayment", lazy=True)


class PixRecebido(db.Model):
    """Um aviso de PIX recebido lido da caixa de e-mail (feature 318).

    Uma linha por e-mail (`message_id` único = idempotência: reler a caixa não duplica). O corpo do
    e-mail NÃO é guardado — só o que a regra de vínculo precisa. O estado diz o que o sistema fez:
    ligou sozinho, pôs para conferir ("É esta?"), ignorou (sem venda, conta própria, devolução) ou
    não entendeu o aviso (contado na saúde da leitura). Detalhes: `specs/318-…/data-model.md`.
    """

    __tablename__ = "pix_recebidos"
    __table_args__ = (
        db.Index("ix_pix_recebidos_estado", "estado"),
        db.Index("ix_pix_recebidos_recebido_em", "recebido_em"),
        db.Index("ix_pix_recebidos_pagador_norm", "pagador_norm"),
    )

    id = db.Column(db.Integer, primary_key=True)
    origem = db.Column(db.String(20), nullable=False)
    message_id = db.Column(db.String(300), nullable=False, unique=True)
    # Reservado a fontes que tragam o id E2E do PIX (o aviso do Inter não traz).
    e2e_id = db.Column(db.String(64), nullable=True, unique=True)
    tipo = db.Column(db.String(12), nullable=False)  # pix | devolucao | desconhecido
    conta_id = db.Column(
        db.Integer, db.ForeignKey("contas_recebimento.id", ondelete="SET NULL"), nullable=True
    )
    numero_conta_lido = db.Column(db.String(30), nullable=True)
    # Saudação do aviso ("JOAO", "PRIME"): reconhece a Prime antes de o número ser cadastrado.
    titular_lido = db.Column(db.String(30), nullable=True)
    valor = db.Column(db.Numeric(12, 2), nullable=True)
    pagador_nome = db.Column(db.String(200), nullable=True)
    pagador_norm = db.Column(db.String(200), nullable=True)
    # Horário de parede de São Paulo (naive), como `CalendarEvent.start_at`.
    recebido_em = db.Column(db.DateTime, nullable=False)
    # DKIM do Inter aprovado pelo servidor que recebeu. Sem isso, nunca liga sozinho.
    autenticado = db.Column(db.Boolean, nullable=False, default=False, server_default="0")
    estado = db.Column(db.String(20), nullable=False, default="novo", server_default="novo")
    tipo_sugestao = db.Column(db.String(25), nullable=True)
    # [{"event_ids": [...], "motivos": [...], "valor_alvo": "…", "pontos": n}] — até 3 sugestões.
    candidatos = db.Column(db.JSON, nullable=True)
    descartados = db.Column(db.JSON, nullable=False, default=list)
    motivo = db.Column(db.Text, nullable=True)
    event_payment_id = db.Column(
        db.Integer,
        db.ForeignKey("event_payments.id", ondelete="SET NULL"),
        nullable=True,
        unique=True,
    )
    # Repasse da InfinitePay que cobriu mais de uma venda: os demais pagamentos criados.
    pagamentos_extra = db.Column(db.JSON, nullable=False, default=list)
    decidido_por_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    decidido_em = db.Column(db.DateTime, nullable=True)
    # Só para aviso não entendido: o bastante para diagnosticar sem guardar o corpo.
    assunto = db.Column(db.String(200), nullable=True)
    remetente = db.Column(db.String(200), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    conta = db.relationship("ContaRecebimento", lazy=True)
    pagamento = db.relationship("EventPayment", lazy=True, foreign_keys=[event_payment_id])
    decidido_por = db.relationship("User", lazy=True, foreign_keys=[decidido_por_id])


# ── Conversas: WhatsApp na Plataforma (feature 325) ─────────────────────────────
# Relógio: UTC naive em todas as colunas de horário destas tabelas (como `Client.created_at`).
# A API serializa com `+00:00` explícito (`leitura_ops._iso_utc`) — armadilha 1 do `docs/00` §6.


class WhatsappAviso(db.Model):
    """Um POST da Meta, cru, gravado ANTES de qualquer processamento (feature 325, FR-003).

    A Meta reenvia por até 7 dias o que não teve 200, e o deploy mata as threads: gravar antes
    torna a perda impossível e o reenvio inofensivo (a idempotência mora nas mensagens). Máquina de
    estados em ``data-model.md``: ``pendente`` → ``processando`` (claim atômico) → ``processado``
    ou ``descartado`` (48 h ou 10 tentativas).
    """

    __tablename__ = "whatsapp_avisos"

    id = db.Column(db.Integer, primary_key=True)
    corpo = db.Column(db.Text, nullable=False)
    estado = db.Column(db.String(20), nullable=False, default="pendente", server_default="pendente", index=True)
    tentativas = db.Column(db.Integer, nullable=False, default=0, server_default="0")
    erro = db.Column(db.String(500), nullable=True)
    recebido_em = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    # Último claim: é por ele que a varredura resgata o `processando` parado (thread morta).
    tentado_em = db.Column(db.DateTime, nullable=True)
    processado_em = db.Column(db.DateTime, nullable=True)


class Conversa(db.Model):
    """Um contato num canal (feature 325). Unicidade por (canal, contato_id).

    ``contato_id`` é o ``wa_id`` exatamente como a Meta mandou — é o endereço que ela aceita na
    resposta, inclusive o celular brasileiro sem o nono dígito. Sem ``wa_id`` (pessoa só com nome
    de usuário, desde abr/2026), é o BSUID. ``telefone`` é a forma com o nono dígito, a mesma de
    ``Client.phone``, e serve à busca e ao vínculo. ``ultima_recebida_em`` é a base da janela de
    24 h: só a mensagem da cliente a reabre.
    """

    __tablename__ = "conversas"
    __table_args__ = (
        db.UniqueConstraint("canal", "contato_id", name="uq_conversas_canal_contato"),
        db.Index("ix_conversas_ultima_mensagem_em", "ultima_mensagem_em"),
    )

    id = db.Column(db.Integer, primary_key=True)
    canal = db.Column(db.String(20), nullable=False)
    contato_id = db.Column(db.String(64), nullable=False)
    contato_bsuid = db.Column(db.String(64), nullable=True)
    telefone = db.Column(db.String(20), nullable=True, index=True)
    nome_perfil = db.Column(db.String(255), nullable=True)
    client_id = db.Column(
        db.Integer, db.ForeignKey("clients.id", ondelete="SET NULL"), nullable=True, index=True
    )
    # Feature 333: a ficha (ou a falta dela, depois de "Remover vínculo") foi escolhida à mão — a
    # ligação automática pelo telefone não age, senão a próxima mensagem religaria a ficha errada.
    ficha_manual = db.Column(db.Boolean, nullable=False, default=False, server_default=db.false())
    ultima_recebida_em = db.Column(db.DateTime, nullable=True)
    ultima_mensagem_em = db.Column(db.DateTime, nullable=True)
    ultima_previa = db.Column(db.String(200), nullable=True)
    # Contagem da EQUIPE (um número, uma caixa — clarify de 30/10), não de cada pessoa.
    nao_lidas = db.Column(db.Integer, nullable=False, default=0, server_default="0")
    # Feature 328 — fila livre: nulo = ninguém atende ainda; quem responde primeiro pela Plataforma
    # vira o responsável (UPDATE condicional, para a segunda resposta quase simultânea não "roubar").
    responsavel_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True
    )
    # UTC. Marca a vez do responsável atual: é a identidade do aviso de transferência.
    assumida_em = db.Column(db.DateTime, nullable=True)
    # UTC. A primeira mensagem da cliente ainda sem resposta; nulo = ninguém esperando. Guardado (e
    # não recalculado das mensagens) para o alerta de 15 min ser um SELECT indexado.
    aguardando_desde = db.Column(db.DateTime, nullable=True, index=True)
    # Feature 330 — Instagram: o @usuário (sem a arroba; vazio no WhatsApp) e a última busca do
    # perfil (UTC). Sem nome e com o carimbo de mais de 24 h, o perfil é buscado de novo.
    usuario = db.Column(db.String(64), nullable=True)
    perfil_em = db.Column(db.DateTime, nullable=True)
    # Feature 349 — o tempo da primeira resposta (UTC). A primeira mensagem da cliente (sem reação) só anda
    # para trás; a primeira resposta é a primeira da equipe depois dela. Guardadas, e não derivadas na
    # leitura, para o funil de um ano não varrer as mensagens. O eco do celular/outro app entra SEM autor
    # (coexistência): a origem diz de onde veio e a tela mostra o caso, em vez de esconder.
    primeira_recebida_em = db.Column(db.DateTime, nullable=True)
    primeira_resposta_em = db.Column(db.DateTime, nullable=True)
    primeira_resposta_por_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    primeira_resposta_origem = db.Column(db.String(12), nullable=True)
    # Perda com motivo (no molde do encerramento de formulário, 298): `perdida_em` define "perdida";
    # reabrir apaga as quatro. Mensagem nova da cliente NÃO reabre (clarify de 17/11).
    perdida_em = db.Column(db.DateTime, nullable=True)
    perdida_motivo = db.Column(db.String(30), nullable=True)
    perdida_nota = db.Column(db.String(300), nullable=True)
    perdida_por_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    # A decisão da vendedora sobre a qualificação; nula = segue a pontuação por regras (calculada na leitura).
    qualificacao = db.Column(db.String(20), nullable=True)
    qualificacao_em = db.Column(db.DateTime, nullable=True)
    qualificacao_por_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    # "Lembrar amanhã": um por conversa; a varredura avisa no sino quando vence e apaga.
    lembrar_em = db.Column(db.DateTime, nullable=True, index=True)
    lembrar_para_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    cliente = db.relationship("Client", lazy=True, backref=db.backref("conversas", lazy=True))
    responsavel = db.relationship("User", lazy=True, foreign_keys=[responsavel_id])
    primeira_resposta_por = db.relationship("User", lazy=True, foreign_keys=[primeira_resposta_por_id])
    perdida_por = db.relationship("User", lazy=True, foreign_keys=[perdida_por_id])
    qualificacao_por = db.relationship("User", lazy=True, foreign_keys=[qualificacao_por_id])
    lembrar_para = db.relationship("User", lazy=True, foreign_keys=[lembrar_para_id])


class PushAssinatura(db.Model):
    """Um aparelho com os avisos no celular ligados (feature 332, Web Push).

    ``endpoint`` é o endereço do serviço de avisos para aquele navegador e identifica o aparelho
    (UNIQUE): registrar de novo o mesmo aparelho o passa para a pessoa logada. ``p256dh`` e ``auth``
    são as chaves do aparelho para cifrar o aviso (RFC 8291). Apagado quando o serviço diz 404/410.
    """

    __tablename__ = "push_assinaturas"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True
    )
    endpoint = db.Column(db.Text, nullable=False, unique=True)
    p256dh = db.Column(db.String(255), nullable=False)
    auth = db.Column(db.String(64), nullable=False)
    navegador = db.Column(db.String(255), nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    ultimo_aviso_em = db.Column(db.DateTime, nullable=True)


class ConversaAnuncio(db.Model):
    """Um contato da cliente pelo anúncio (ou publicação) da Meta, na conversa (feature 334).

    Vem do `referral` do aviso: no WhatsApp, junto da mensagem; no Instagram, também ao abrir a
    conversa. ``chave`` (UNIQUE) é o wamid/mid ou ``ref:{igsid}:{timestamp}``: o reenvio não duplica.
    Só ``tipo = anuncio`` é consultado na Meta e vira origem da ficha.
    """

    __tablename__ = "conversa_anuncios"

    id = db.Column(db.Integer, primary_key=True)
    conversa_id = db.Column(
        db.Integer, db.ForeignKey("conversas.id", ondelete="CASCADE"), nullable=False, index=True
    )
    canal = db.Column(db.String(20), nullable=False)
    chave = db.Column(db.String(255), nullable=False, unique=True)
    tipo = db.Column(db.String(20), nullable=False)
    anuncio_id = db.Column(db.String(64), nullable=True, index=True)
    titulo = db.Column(db.String(255), nullable=True)
    link = db.Column(db.Text, nullable=True)
    momento = db.Column(db.DateTime, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False)
    # Feature 348: o identificador do clique no anúncio de WhatsApp (`referral.ctwa_clid`) — é o que a
    # Conversions API pede para devolver a venda à Meta. Só existe no aviso: o que não for guardado se
    # perde. E, no tipo `site`, o código da mensagem pronta que trouxe o clique.
    ctwa_clid = db.Column(db.String(512), nullable=True)
    codigo_id = db.Column(
        db.Integer, db.ForeignKey("origem_codigos.id", ondelete="SET NULL"), nullable=True
    )


class AnuncioMeta(db.Model):
    """O que a Meta disse de um anúncio (feature 334): o nome e a campanha. Um por anúncio.

    ``consultado_em`` vazio = nunca consultado. ``definitivo`` = a Meta disse que não existe: não
    tenta de novo. Falha de permissão ou de rede fica em ``erro`` e volta depois de 24 h.
    """

    __tablename__ = "anuncios_meta"

    anuncio_id = db.Column(db.String(64), primary_key=True)
    nome = db.Column(db.String(255), nullable=True)
    campanha_id = db.Column(db.String(64), nullable=True)
    campanha_nome = db.Column(db.String(255), nullable=True)
    consultado_em = db.Column(db.DateTime, nullable=True)
    erro = db.Column(db.String(255), nullable=True)
    definitivo = db.Column(db.Boolean, nullable=False, default=False, server_default=db.false())
    # Feature 348: o conjunto de anúncios, na mesma consulta.
    conjunto_id = db.Column(db.String(64), nullable=True)
    conjunto_nome = db.Column(db.String(255), nullable=True)


class OrigemCodigo(db.Model):
    """Um clique de campanha que chegou ao site (feature 348).

    O site público guarda os marcadores da URL (``gclid``/``gbraid``/``wbraid``, ``fbclid``,
    ``utm_*``) e pede este código curto, que vai na mensagem pronta dos botões de WhatsApp ("Código do
    site: #A7K2Q"). Quando a mensagem chega, o código liga o clique à conversa — é o único jeito de o
    ``gclid`` encontrar o telefone, porque o clique sai do site para o ``wa.me``. Vale 90 dias e liga
    uma conversa só (``UPDATE … WHERE conversa_id IS NULL``). UTC naive.
    """

    __tablename__ = "origem_codigos"

    id = db.Column(db.Integer, primary_key=True)
    codigo = db.Column(db.String(8), nullable=False, unique=True)
    gclid = db.Column(db.String(512), nullable=True)
    gbraid = db.Column(db.String(512), nullable=True)
    wbraid = db.Column(db.String(512), nullable=True)
    fbclid = db.Column(db.String(512), nullable=True)
    utm_source = db.Column(db.String(200), nullable=True)
    utm_medium = db.Column(db.String(200), nullable=True)
    utm_campaign = db.Column(db.String(200), nullable=True)
    utm_content = db.Column(db.String(200), nullable=True)
    utm_term = db.Column(db.String(200), nullable=True)
    # `gad_campaignid` (o Google acrescenta à URL final) ou, na falta, `utm_id`.
    campanha_id = db.Column(db.String(80), nullable=True)
    # Só o caminho (sem a query, que repete os marcadores) e só o host de quem mandou a visita.
    pagina = db.Column(db.String(500), nullable=True)
    procedencia = db.Column(db.String(200), nullable=True)
    created_at = db.Column(db.DateTime, nullable=False)
    conversa_id = db.Column(
        db.Integer, db.ForeignKey("conversas.id", ondelete="SET NULL"), nullable=True, index=True
    )
    usado_em = db.Column(db.DateTime, nullable=True)
    form_response_id = db.Column(
        db.Integer, db.ForeignKey("form_responses.id", ondelete="SET NULL"), nullable=True
    )


class OrcamentoEnvio(db.Model):
    """Um orçamento mandado pela conversa (feature 333): mensagem pronta em partes e o PDF.

    ``chave_envio`` é a chave do pedido (UNIQUE): as partes usam ``{chave}:n`` e ``{chave}:pdf`` em
    ``conversa_mensagens``, e repetir o pedido não cria outro registro. Guarda a primeira parte do
    texto e o PDF; o resto se acha pela chave.
    """

    __tablename__ = "orcamento_envios"

    id = db.Column(db.Integer, primary_key=True)
    orcamento_id = db.Column(
        db.Integer, db.ForeignKey("orcamento_history.id", ondelete="CASCADE"), nullable=False, index=True
    )
    conversa_id = db.Column(
        db.Integer, db.ForeignKey("conversas.id", ondelete="CASCADE"), nullable=False, index=True
    )
    autor_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    chave_envio = db.Column(db.String(64), nullable=False, unique=True)
    texto_mensagem_id = db.Column(
        db.Integer, db.ForeignKey("conversa_mensagens.id", ondelete="SET NULL"), nullable=True
    )
    pdf_mensagem_id = db.Column(
        db.Integer, db.ForeignKey("conversa_mensagens.id", ondelete="SET NULL"), nullable=True
    )
    created_at = db.Column(db.DateTime, nullable=False)

    orcamento = db.relationship("OrcamentoHistory", lazy=True)
    conversa = db.relationship("Conversa", lazy=True)
    autor = db.relationship("User", lazy=True)


class ConversaNota(db.Model):
    """Nota interna da equipe numa conversa (feature 328). Nunca sai para a cliente.

    É registro, como a observação do evento: nesta fase não se edita nem se exclui — corrigir é
    escrever outra nota. Vale com a janela de 24 h fechada (não fala com a Meta).
    """

    __tablename__ = "conversa_notas"

    id = db.Column(db.Integer, primary_key=True)
    conversa_id = db.Column(
        db.Integer, db.ForeignKey("conversas.id", ondelete="CASCADE"), nullable=False, index=True
    )
    autor_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    texto = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    conversa = db.relationship(
        "Conversa", lazy=True,
        backref=db.backref("notas", lazy="dynamic", cascade="all, delete-orphan", passive_deletes=True),
    )
    autor = db.relationship("User", lazy=True, foreign_keys=[autor_id])


class RespostaRapida(db.Model):
    """Texto pronto da equipe para a caixa de envio (feature 328). Uma lista só, de todo o Comercial.

    ``titulo`` é único sem distinguir caixa (índice em ``lower(titulo)``, na migration): "Pagamento"
    e "pagamento" não convivem. ``atalho`` é opcional, gravado em minúsculas, sem "/" nem espaço, e
    também único. ``texto`` pode ter ``{nome}``, trocado na tela pelo primeiro nome do contato —
    aqui fica o texto cru. Excluir apaga de verdade: é configuração, não histórico.
    """

    __tablename__ = "respostas_rapidas"
    __table_args__ = (
        db.Index("uq_respostas_rapidas_titulo", db.text("lower(titulo)"), unique=True),
        db.Index("uq_respostas_rapidas_atalho", "atalho", unique=True),
    )

    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(80), nullable=False)
    atalho = db.Column(db.String(30), nullable=True)
    texto = db.Column(db.Text, nullable=False)
    criado_por_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    alterado_por_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)


class ConversaMensagem(db.Model):
    """Uma mensagem de uma conversa (feature 325).

    ``externo_id`` (o wamid) é UNIQUE: o reenvio da Meta não duplica. ``chave_envio`` é UNIQUE: o
    clique duplo devolve a mensagem já gravada em vez de mandar de novo (FR-018). A situação da
    enviada só avança (``constantes.ORDEM_DA_SITUACAO``); ``falhou`` nunca cobre entregue/lida.
    """

    __tablename__ = "conversa_mensagens"
    __table_args__ = (
        db.Index("ix_conversa_mensagens_conversa_momento", "conversa_id", "momento"),
    )

    id = db.Column(db.Integer, primary_key=True)
    conversa_id = db.Column(
        db.Integer, db.ForeignKey("conversas.id", ondelete="CASCADE"), nullable=False
    )
    direcao = db.Column(db.String(10), nullable=False)
    tipo = db.Column(db.String(20), nullable=False)
    texto = db.Column(db.Text, nullable=True)
    # 255: o `mid` do Instagram (feature 330) passa de 128 caracteres.
    externo_id = db.Column(db.String(255), nullable=True, unique=True)
    chave_envio = db.Column(db.String(64), nullable=True, unique=True)
    situacao = db.Column(db.String(12), nullable=False)
    erro_codigo = db.Column(db.Integer, nullable=True)
    erro_motivo = db.Column(db.String(500), nullable=True)
    autor_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    origem = db.Column(db.String(12), nullable=False)
    modelo_nome = db.Column(db.String(255), nullable=True)
    resposta_a = db.Column(db.String(255), nullable=True)
    # Item cru do aviso (JSON em texto): ler por `dados_dict`, nunca `json.loads` direto.
    dados = db.Column(db.Text, nullable=True)
    momento = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    conversa = db.relationship(
        "Conversa", lazy=True,
        backref=db.backref("mensagens", lazy="dynamic", cascade="all, delete-orphan", passive_deletes=True),
    )
    autor = db.relationship("User", lazy=True, foreign_keys=[autor_id])
    midia = db.relationship(
        "ConversaMidia", uselist=False, lazy=True, back_populates="mensagem",
        cascade="all, delete-orphan", passive_deletes=True,
    )

    @property
    def dados_dict(self) -> dict:
        """O item cru do aviso, tolerante a JSON corrompido (armadilha 11 do `docs/00` §6)."""
        import json

        try:
            valor = json.loads(self.dados or "{}")
        except (ValueError, TypeError):
            return {}
        return valor if isinstance(valor, dict) else {}


class ConversaMidia(db.Model):
    """O arquivo de uma mensagem (feature 325), guardado em ``CONVERSAS_MEDIA_FOLDER``.

    Pasta irmã de ``uploads`` (research R7): nunca bucket público. ``caminho`` é relativo à pasta;
    o arquivo só sai por ``GET /api/conversas/midia/<id>``. ``pendente`` é retentado pela
    varredura (o id da Meta vale 7 dias; a url de download, 5 minutos).
    """

    __tablename__ = "conversa_midias"

    id = db.Column(db.Integer, primary_key=True)
    mensagem_id = db.Column(
        db.Integer, db.ForeignKey("conversa_mensagens.id", ondelete="CASCADE"),
        nullable=False, unique=True,
    )
    externo_id = db.Column(db.String(128), nullable=True)
    mime = db.Column(db.String(120), nullable=True)
    tamanho = db.Column(db.Integer, nullable=True)
    nome_original = db.Column(db.String(255), nullable=True)
    caminho = db.Column(db.String(500), nullable=True)
    estado = db.Column(db.String(10), nullable=False, default="pendente", server_default="pendente", index=True)
    tentativas = db.Column(db.Integer, nullable=False, default=0, server_default="0")
    erro = db.Column(db.String(500), nullable=True)
    tentado_em = db.Column(db.DateTime, nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    mensagem = db.relationship("ConversaMensagem", lazy=True, back_populates="midia")


# ── RH: jornada, ponto, ausência e férias (feature 363) ─────────────────────────────────────────
# Toda coluna de data e hora destas tabelas é hora de parede de São Paulo (`now_sp`), um relógio só.
# O dono do registro (`user_id`) não tem `ondelete`: excluir quem tem histórico de ponto é barrado em
# `user_ops.delete_user`. Autor e quem decidiu são `SET NULL`: nunca travam a exclusão de ninguém.


class JornadaTrabalho(db.Model):
    """A jornada de uma pessoa da equipe, com vigência (FR-001, FR-002).

    Mudar a jornada cria outra linha a partir de uma data e fecha a anterior na véspera: os dias
    passados seguem calculados pela jornada da época. ``dias_json`` é a lista dos dias trabalhados,
    ``[{"dia": 0, "entrada": "10:00", "saida": "17:00", "intervalo_min": 60}]`` com ``dia`` de 0
    (segunda) a 6 (domingo). A carga semanal é calculada, nunca gravada.
    """

    __tablename__ = "rh_jornadas"
    __table_args__ = (
        db.Index("ix_rh_jornadas_user_id", "user_id"),
        # Uma vigente por pessoa. Declarado aqui e na migration f363a1b2c3d4, para um autogenerate
        # futuro não propor o drop do índice parcial.
        db.Index(
            "uq_rh_jornadas_vigente", "user_id", unique=True,
            postgresql_where=db.text("fim_em IS NULL"),
            sqlite_where=db.text("fim_em IS NULL"),
        ),
    )

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    inicio_em = db.Column(db.Date, nullable=False)
    fim_em = db.Column(db.Date, nullable=True)  # NULL = vigente
    dias_json = db.Column(db.Text, nullable=False, default="[]", server_default="[]")
    criado_por = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=now_sp)

    @property
    def dias(self) -> list[dict]:
        """Os dias trabalhados; ``[]`` se o JSON estiver ausente ou corrompido."""
        import json as _json

        try:
            dados = _json.loads(self.dias_json) if self.dias_json else []
        except (ValueError, TypeError):
            return []
        return [d for d in dados if isinstance(d, dict)] if isinstance(dados, list) else []


class PontoPedidoAjuste(db.Model):
    """O pedido de ajuste de marcação: o único caminho de quem foi barrado ou esqueceu (FR-018).

    Só o RH decide. Aceito, nasce uma ``PontoMarcacao`` de origem ``ajuste`` apontando para cá.
    """

    __tablename__ = "ponto_pedidos_ajuste"
    __table_args__ = (
        db.Index("ix_ponto_pedidos_ajuste_user_dia", "user_id", "dia"),
        db.CheckConstraint(
            "tipo IN ('entrada','almoco_saida','almoco_volta','saida')", name="ck_ponto_pedidos_tipo"
        ),
        db.CheckConstraint(
            "situacao IN ('a_decidir','aceito','recusado','cancelado')",
            name="ck_ponto_pedidos_situacao",
        ),
    )

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    dia = db.Column(db.Date, nullable=False)
    tipo = db.Column(db.String(20), nullable=False)
    hora = db.Column(db.Time, nullable=False)
    motivo = db.Column(db.Text, nullable=False)
    event_id = db.Column(
        db.Integer, db.ForeignKey("calendar_events.id", ondelete="SET NULL"), nullable=True
    )
    evento_titulo = db.Column(db.String(500), nullable=True)
    situacao = db.Column(db.String(20), nullable=False, default="a_decidir", server_default="a_decidir")
    decidido_por = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    decidido_em = db.Column(db.DateTime, nullable=True)
    motivo_recusa = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=now_sp)

    # Duas FKs para `users` na mesma tabela: sem `foreign_keys` o mapper quebra no boot.
    user = db.relationship("User", lazy=True, foreign_keys=[user_id])


class PontoMarcacao(db.Model):
    """Uma batida de ponto, ou o ajuste que o RH aceitou (FR-006 a FR-015, FR-020).

    A pessoa não edita nem apaga. Correção nunca apaga: anula a antiga (``anulada_*``) e cria a nova
    com ``substitui_id``. ``dia`` é gravado, não derivado de ``marcado_em``: a saída depois da
    meia-noite pertence ao dia da entrada. ``evento_titulo`` é cópia: sobrevive à exclusão do evento.
    """

    __tablename__ = "ponto_marcacoes"
    __table_args__ = (
        db.Index("ix_ponto_marcacoes_user_dia", "user_id", "dia"),
        db.Index("ix_ponto_marcacoes_event_id", "event_id"),
        # A idempotência da batida (FR-014) e a garantia de uma batida de cada tipo por dia. Também
        # na migration f363a1b2c3d4.
        db.Index(
            "uq_ponto_marcacao_viva", "user_id", "dia", "tipo", unique=True,
            postgresql_where=db.text("anulada_em IS NULL"),
            sqlite_where=db.text("anulada_em IS NULL"),
        ),
        db.CheckConstraint(
            "tipo IN ('entrada','almoco_saida','almoco_volta','saida')", name="ck_ponto_marcacoes_tipo"
        ),
        db.CheckConstraint("origem IN ('batida','ajuste')", name="ck_ponto_marcacoes_origem"),
    )

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    dia = db.Column(db.Date, nullable=False)
    tipo = db.Column(db.String(20), nullable=False)
    marcado_em = db.Column(db.DateTime, nullable=False)
    origem = db.Column(db.String(10), nullable=False, default="batida", server_default="batida")
    lat = db.Column(db.Numeric(9, 6), nullable=True)
    lng = db.Column(db.Numeric(9, 6), nullable=True)
    precisao_m = db.Column(db.Integer, nullable=True)
    distancia_m = db.Column(db.Integer, nullable=True)
    event_id = db.Column(
        db.Integer, db.ForeignKey("calendar_events.id", ondelete="SET NULL"), nullable=True
    )
    evento_titulo = db.Column(db.String(500), nullable=True)
    pedido_id = db.Column(
        db.Integer, db.ForeignKey("ponto_pedidos_ajuste.id", ondelete="SET NULL"), nullable=True
    )
    substitui_id = db.Column(
        db.Integer, db.ForeignKey("ponto_marcacoes.id", ondelete="SET NULL"), nullable=True
    )
    motivo = db.Column(db.Text, nullable=True)
    # Feature 376: o que a pessoa escreveu ao bater a entrada ou a saída da sede fora do horário
    # previsto. Não é o `motivo`, que é do ajuste lançado pelo RH.
    justificativa = db.Column(db.Text, nullable=True)
    criado_por = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=now_sp)
    anulada_em = db.Column(db.DateTime, nullable=True)
    anulada_por = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    anulada_motivo = db.Column(db.Text, nullable=True)
    # O RH viu a marcação que pedia revisão (evento mudou depois; batida em dia de férias).
    revista_em = db.Column(db.DateTime, nullable=True)
    revista_por = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)


class PontoTentativa(db.Model):
    """A batida recusada pela localização ou pelo horário do evento (FR-013).

    Não é marcação e não entra em conta nenhuma: existe para o RH ver, ao lado do pedido de ajuste,
    a que horas e a que distância a pessoa tentou.
    """

    __tablename__ = "ponto_tentativas"
    __table_args__ = (db.Index("ix_ponto_tentativas_user_dia", "user_id", "dia"),)

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    dia = db.Column(db.Date, nullable=False)
    tentado_em = db.Column(db.DateTime, nullable=False)
    tipo = db.Column(db.String(20), nullable=False)
    lat = db.Column(db.Numeric(9, 6), nullable=True)
    lng = db.Column(db.Numeric(9, 6), nullable=True)
    precisao_m = db.Column(db.Integer, nullable=True)
    distancia_m = db.Column(db.Integer, nullable=True)
    event_id = db.Column(
        db.Integer, db.ForeignKey("calendar_events.id", ondelete="SET NULL"), nullable=True
    )
    motivo_recusa = db.Column(db.String(30), nullable=False)


class PontoLembrete(db.Model):
    """O lembrete de ponto que saiu para o celular da pessoa (feature 376).

    A linha é a trava contra o envio em dobro: o servidor roda mais de um processo, cada um com a
    própria rotina de minuto, e só quem consegue inserir ``(user_id, dia, tipo)`` manda. Reservado e
    não entregue (serviço de avisos fora do ar) não é reenviado.
    """

    __tablename__ = "ponto_lembretes"
    __table_args__ = (
        db.UniqueConstraint("user_id", "dia", "tipo", name="uq_ponto_lembretes_pessoa_dia_tipo"),
        db.CheckConstraint(
            "tipo IN ('entrada','almoco','almoco_volta','saida')", name="ck_ponto_lembretes_tipo"
        ),
    )

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    dia = db.Column(db.Date, nullable=False)
    tipo = db.Column(db.String(20), nullable=False)
    enviado_em = db.Column(db.DateTime, nullable=False)


class Ausencia(db.Model):
    """A ausência avisada pela pessoa (FR-022) ou a falta mantida pelo RH (FR-020a).

    Aceita, abona: dia inteiro zera as horas previstas; trecho (``hora_inicio``/``hora_fim``, só com
    um dia) abate os minutos que caem na jornada. A falta mantida é ``tipo="falta"``, já nascida
    ``recusada``: o mesmo fato da ausência que o RH não abonou.
    """

    __tablename__ = "rh_ausencias"
    __table_args__ = (
        db.Index("ix_rh_ausencias_user_inicio", "user_id", "inicio"),
        db.CheckConstraint(
            "tipo IN ('atestado','combinada','outro','falta')", name="ck_rh_ausencias_tipo"
        ),
        db.CheckConstraint(
            "situacao IN ('a_decidir','aceita','recusada','cancelada')", name="ck_rh_ausencias_situacao"
        ),
        db.CheckConstraint("fim >= inicio", name="ck_rh_ausencias_periodo"),
    )

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    tipo = db.Column(db.String(20), nullable=False)
    inicio = db.Column(db.Date, nullable=False)
    fim = db.Column(db.Date, nullable=False)
    hora_inicio = db.Column(db.Time, nullable=True)
    hora_fim = db.Column(db.Time, nullable=True)
    motivo = db.Column(db.Text, nullable=True)
    situacao = db.Column(db.String(20), nullable=False, default="a_decidir", server_default="a_decidir")
    decidido_por = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    decidido_em = db.Column(db.DateTime, nullable=True)
    motivo_recusa = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=now_sp)

    user = db.relationship("User", lazy=True, foreign_keys=[user_id])
    anexos = db.relationship(
        "AusenciaAnexo",
        backref="ausencia",
        lazy=True,
        cascade="all, delete-orphan",
        passive_deletes=True,
        order_by="AusenciaAnexo.id",
    )


class AusenciaAnexo(db.Model):
    """O atestado ou outro anexo de uma ausência. Dado de saúde: só o dono e o RH abrem (FR-025).

    ``path`` é ``atestados/<arquivo>``, relativo a ``instance/uploads/`` — a string que
    ``/uploads/<path>`` compara para decidir quem é o dono.
    """

    __tablename__ = "rh_ausencia_anexos"
    __table_args__ = (db.Index("ix_rh_ausencia_anexos_path", "path"),)

    id = db.Column(db.Integer, primary_key=True)
    ausencia_id = db.Column(
        db.Integer, db.ForeignKey("rh_ausencias.id", ondelete="CASCADE"), nullable=False, index=True
    )
    path = db.Column(db.String(300), nullable=False)
    nome_original = db.Column(db.String(200), nullable=True)
    enviado_em = db.Column(db.DateTime, nullable=False, default=now_sp)


class DiaSemExpediente(db.Model):
    """Feriado ou recesso: vale para toda a equipe e não consome férias de ninguém (FR-005)."""

    __tablename__ = "rh_dias_sem_expediente"

    id = db.Column(db.Integer, primary_key=True)
    dia = db.Column(db.Date, nullable=False, unique=True)
    nome = db.Column(db.String(120), nullable=False)
    criado_por = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=now_sp)


class FeriasLancamento(db.Model):
    """Um movimento no saldo de férias de uma pessoa (FR-038 a FR-043).

    ``dias`` leva o sinal do efeito no saldo: ``periodo`` = −(dias corridos), ``falta`` = −1,
    ``ajuste`` = ± o informado. Lançamento não se edita: remove-se (``removido_*``, o registro fica)
    e lança-se outro.
    """

    __tablename__ = "rh_ferias_lancamentos"
    __table_args__ = (
        db.Index("ix_rh_ferias_lancamentos_user_id", "user_id"),
        # Uma falta não é descontada duas vezes. Também na migration f363a1b2c3d4.
        db.Index(
            "uq_ferias_falta_viva", "user_id", "inicio", unique=True,
            postgresql_where=db.text("tipo = 'falta' AND removido_em IS NULL"),
            sqlite_where=db.text("tipo = 'falta' AND removido_em IS NULL"),
        ),
        db.CheckConstraint("tipo IN ('periodo','falta','ajuste')", name="ck_rh_ferias_tipo"),
    )

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    tipo = db.Column(db.String(20), nullable=False)
    inicio = db.Column(db.Date, nullable=True)
    fim = db.Column(db.Date, nullable=True)
    dias = db.Column(db.Integer, nullable=False)
    motivo = db.Column(db.Text, nullable=True)
    criado_por = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=now_sp)
    removido_em = db.Column(db.DateTime, nullable=True)
    removido_por = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True)

    autor = db.relationship("User", lazy=True, foreign_keys=[criado_por])


class EventoPosicao(db.Model):
    """A coordenada do endereço de um evento, para não consultar o mapa a cada batida (FR-030).

    Tabela à parte, e não colunas em ``calendar_events``, para não tocar o model mais consumido do
    sistema. Vale enquanto ``endereco`` for igual a ``CalendarEvent.location``; ``lat``/``lng`` NULL
    quer dizer que o mapa não achou. O ``ON DELETE CASCADE`` cobre a exclusão do evento sem depender
    de ``_clear_event_side_tables``.
    """

    __tablename__ = "evento_posicoes"

    event_id = db.Column(
        db.Integer, db.ForeignKey("calendar_events.id", ondelete="CASCADE"), primary_key=True
    )
    endereco = db.Column(db.String(500), nullable=True)
    lat = db.Column(db.Numeric(9, 6), nullable=True)
    lng = db.Column(db.Numeric(9, 6), nullable=True)
    consultado_em = db.Column(db.DateTime, nullable=False, default=now_sp)
