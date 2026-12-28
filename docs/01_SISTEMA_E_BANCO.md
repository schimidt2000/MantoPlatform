# 01 — Sistema e Banco de Dados

> **Documento vivo.** Atualizado obrigatoriamente ao fim de cada feature (ver regra em
> `CLAUDE.md` → "REGRA OBRIGATÓRIA DE DOCUMENTAÇÃO VIVA").
>
> **Não comece por aqui.** O documento de entrada é `docs/00_MAPA_DO_SISTEMA.md` (topologia, RBAC,
> convenções e "qual arquivo abrir para cada tarefa"). Este 01 é a referência de **schema (§2),
> endpoints (§3), RBAC (§4) e deploy (§5)** — consulte por seção, não do começo ao fim.
>
> Última atualização: **2026-12-28** · **401-valor-fechado-de-cache** (EM PRODUÇÃO 28/12 ~16h00): migration
> **`f401a1b2c3d4`** (aditiva, sobre `f400a1b2c3d4`): tabelas `valores_fechados` e `valores_fechados_pessoas` e duas
> colunas em `event_roles` (§2.6); endpoints `/api/financeiro/valores-fechados*` e o item `valor_fechado` da Planilha
> (§3.6.3); gates no §4.3.
> Antes: **2026-12-21** · **399-cobranca-de-material** (em produção desde 23/12): migration
> **`f399a1b2c3d4`** (aditiva, sobre `f392a1b2c3d4`): tabelas `cobrancas_de_material` e
> `cobranca_material_lancamentos` (§2.6); endpoints `/api/cobrancas-de-material*` (§3.6.2) e
> `/api/portal/cobrancas-de-material*` (§3.15); campos novos de `GET /api/financeiro/pagamentos` e das escritas de
> situação de cachê (§3.6.2); gates no §4.3.
> Antes: **2026-12-21** · **397-iss-retido-no-comprovante** (PRONTA NA BRANCH; migration
> **`f397a1b2c3d4`**, aditiva, sobre `f392a1b2c3d4`): coluna `event_payments.iss_retido` (§2); `iss_retido` no
> `POST /api/events/<id>/payments` e no `PATCH /api/payments/<id>`, e as chaves novas do detalhe do evento, da
> Home, do Painel Financeiro e do Dashboard Comercial (§3, "Feature 397"); gates sem mudança (§4.3).
> Antes: **2026-12-18** · **391-horarios-separados** (PRONTA NA BRANCH, sem migration; `turnos` no corpo,
> no `quote` e no `snapshot` de `/orcamento/calcular` e no prefill do Novo evento — §3.13, "Feature 391").
> Antes: **2026-12-10** · **383-diferenca-cache-pago** (EM PRODUÇÃO 10/12 ~13h30; head **`f383a1b2c3d4`**): migration
> **`f383a1b2c3d4`** (aditiva, sobre `f374a1b2c3d4`): coluna `event_roles.cache_lancado` e tabela
> `diferencas_de_cache` (§2.2); campos novos de `GET /api/financeiro/pagamentos` e do portal, e
> `POST /api/financeiro/diferencas-de-cache/<id>/aprovar` (§3); gate no §4.3.
> Antes: **2026-12-09** · **374-calculadora-hora-extra** (EM PRODUÇÃO 09/12 ~23h27; head
> **`f374a1b2c3d4`**): hora extra no dia do evento. Migration **`f374a1b2c3d4`** (aditiva, sobre `f382a1b2c3d4`):
> tabelas `horas_extras_do_evento` e `horas_extras_linhas` (§2.2, "Feature 374"); seis endpoints (§3.3,
> "Feature 374"); bloco `hora_extra` na configuração de preços (§3.13, "Feature 374"); gates no §4.3.
> Antes, no mesmo dia: **382-cotacao-e-link-de-cartao, Entregas 1 e 2** (EM PRODUÇÃO 09/12 ~23h17; head **`f382a1b2c3d4`**).
> Entrega 2: migration **`f382a1b2c3d4`** sobre `f376a1b2c3d4` (tabela `links_cartao`, CHECK
> `ck_event_payments_arquivo_ou_aviso`, §2); `POST /api/events/<id>/links-cartao`,
> `POST /api/links-cartao/<id>/cancelar` e o bloco `links_cartao` no detalhe do evento (§3.13, "Feature 382,
> Entrega 2"); gate `_can_edit_event` (§4.3). Entrega 1, sem migration: bloco `cartao` no `pricing_config`,
> §2.10; `GET /api/cartao/cotacao` e o bloco `cartao` em `/orcamento/settings`, §3.13; gate `_pode_cotar`, §4.3.
> Antes: **2026-12-07** · **lote de 07/12 (~05h46) em produção**; head **`f376a1b2c3d4`**, pela fila
> f363 → f368 → f369 → f376 (as três migrations nasceram sobre `f363a1b2c3d4` e foram reencadeadas no lote).
> **376-ponto-justificativa-lembretes** (migration **`f376a1b2c3d4`**, aditiva: `ponto_marcacoes.justificativa`,
> duas colunas em `site_settings`, `users.ponto_lembretes` e a tabela `ponto_lembretes`, §2.10.3; rotas novas e
> alteradas e a rotina dos lembretes em §3.2; `/api/push/*` aberto a quem tem jornada, §3.13.7 e §4.3).
> **363b-sabado-eventual** (sem migration: o dia da jornada ganha a chave opcional `eventual` no `dias_json`).
> **375-cliente-nao-informou-horario** (sem migration; `horario_nao_informado` no corpo, no `quote` e no
> `snapshot` de `/orcamento/calcular` e no prefill do Novo evento, e o noturno do teto das vagas pelo início real
> do evento — §3.13, "Feature 375"; nenhum gate muda, §4.3). **369-frentes-por-ocasiao** (migration
> **`f369a1b2c3d4`**) e **368-cache-alterado-no-banco** (migration **`f368a1b2c3d4`**): cada uma na sua seção.
> Antes: **2026-12-01** · lote de 01/12 (~03h02) em produção; head **`f363a1b2c3d4`**.
> **363-ponto-digital** (migration **`f363a1b2c3d4`**, aditiva, sobre `f364a1b2c3d4`: nove tabelas de RH e
> colunas em `users` e `site_settings`, §2.10.3; rotas `/api/ponto/*` e `/api/rh/*` em §3.2; gates
> `_require_ponto` e `_require_rh` e a pasta `atestados` conferida por dono em §4.3).
> **365-catalogo-e-licenca-juntos** (sem migration; `GET /api/admin/catalogo` ganha licença, filtros e `pagina`;
> rotas de lote e de fotos perdidas em §3.10; lote de licença em §4.3). **362-coral-terceirizado** (sem
> migration; bloco `coral` no `pricing_config` e no quote).
> Antes: **2026-11-27** · **364-gravar-conferido-no-catalogo** (migration **`f364a1b2c3d4`**, aditiva,
> sobre `f360a1b2c3d4`: `catalog_conferencias.gravado_em` e `catalog_conferencia_personagens.catalog_character_id`;
> rotas `…/conferencia/gravacao` e `…/conferencia/gravar` em §3.10).
> Antes: **2026-11-24** · **360-conferencia-de-personagens** (migration **`f360a1b2c3d4`**, aditiva,
> sobre `f353a1b2c3d4`: `catalog_conferencias` e `catalog_conferencia_personagens`, §2; rotas em §3.10; gate em
> §4.3). Antes: **2026-11-17** · **350-base-autorizada** (migration **`a350b1c2d3e4`**, aditiva,
> **encadeada em `d334b2c4e6f8` na branch** — o reencadeamento com 348, 349 e 351 fica para o lote de
> merge: consentimentos, crianças, parceiros e pós-evento, §2.7.1; rotas em §3.8; gates em §4.3).
> Antes: **2026-11-16** · **344-loja-visitas-e-privacidade** (migration **`e344a1b2c3d4`** —
> Última atualização: **2026-11-17** · **348-origem-completa** (na branch, sem merge; migration **`a348c0d1e2f3`**
> sobre `d334b2c4e6f8` — a 349, a 350 e a 351 encadeiam na mesma head e o reencadeamento é do lote de merge;
> `origem_codigos`, conversa e contato de origem na venda, frente no evento, §2.7 "Origem completa"; rota nova
> em §3.14; campos novos em §3.3). Antes: **2026-11-16** · **344-loja-visitas-e-privacidade** (migration **`e344a1b2c3d4`** —
> head: contador de visitas, aceite de novidades, pixel, §2.10.0c; rotas novas em §3.13.4). Antes:
> **2026-11-11** · **310b-link-de-pagamento-longo** (migration **`f310b2a4c6e8`** —
> head: `virtual_orders.payment_url` vira `text`, §2.10.0b). Antes: **2026-11-10** ·
> **341-papai-noel-para-todos** (migration **`e341a1b2c3d4`**,
> aditiva — head: `virtual_campaigns.recorded_delivery_until`, §2.10.0; o campo nas rotas da campanha
> e as mensagens novas da ficha, §3.13.4). Antes: **2026-11-10** · **340-caixa-de-avisos** (migration **`e340c1a2b3d4`**, aditiva
> — head: tabela `virtual_payment_inbox`, §2.10.2; o serviço novo `manto-avisos` e a rota dele,
> §3.13.4 "Feature 340" e §4.3; o `webhook_url` dos links novos aponta para ele; `render.yaml` com
> quatro recursos, healthcheck no frontend e filtro de caminhos no backend, §5.3).
> Antes: **2026-10-28** · **322-o-que-o-casting-fecha** (migration **`c322a7e1b9d4`**,
> aditiva — head: `event_roles.perfil_vendido`, `criada_pelo_sistema` e `escalado_pelo_comercial`, §2;
> `perfil`/`criada_pelo_sistema`/`escalado_pelo_comercial` em cada item de `elenco`, §3 "Feature 322";
> a maquiagem só muda por superadmin em `PATCH /api/events/<id>`, §4.3).
> Antes: **2026-10-23** · **310-pagamento-loja-virtual** (lote de 23/10;
> migration **`e8b4a1c7d310`**, aditiva — head: interruptor `virtuais_pagamento_ativo` e o segredo
> anterior do aviso em `site_settings`, §2.10; colunas novas da loja em `virtual_*`, §2.10.1; o aviso
> que grava e responde, o retorno do checkout, "pagamentos a conferir", cancelar pedido pago e os 503/
> 400 novos, §3.13.4; `virtuais_pagamento_ativo`/`virtuais_pedidos_aguardando` e o 400 com campo em
> `/api/admin/settings`, §3.11; `INFINITEPAY_SUPPRESS_CALLS`, `INFINITEPAY_API_KEY`,
> `X-Manto-Client-Ip` e a máscara do segredo, §3.13.4 e §5.2.1; gate dos endpoints novos, §4.3).
> Antes: **2026-10-22** · **315-pedido-de-cancelamento** (migration **`d8b4e15f2c31`** — head:
> `calendar_events.deletion_request_scope` e `deletion_request_refund`, §2.2; `POST/DELETE
> /api/events/<id>/pedido-cancelamento` com o caminho velho `/solicitar-exclusao` nas mesmas views, a chave `pedidos` da
> faixa, o bloco do pedido com corte por papel no detalhe e na fila, a herança do pedido de "todos" no dia da venda, §3.3;
> kinds `evento.pedido_cancelamento` e `evento.pedido_decidido`, §3.13.5; `em_confirmacao` com o pedido, §3.15; gates e
> recusas, §4.3). Antes: **2026-10-21** · **313-desconto-e-pix-na-calculadora** (EM PRODUÇÃO desde 22/10/2026 ~04:58; sem migration; o desconto
> negociado e o PIX que vale o maior em `/orcamento/calcular`, a ordem da conta da Q7 marcada por `versao_conta: 2` no
> snapshot, o cheio e o final no prefill, no Novo evento e no vínculo 273, `duracoes_do_desconto` no 400 — §3.13,
> "Feature 313"; nenhum gate muda, §4.3). Antes: **2026-10-20** · **312-cancelado-fora-das-listas** (sem migration; o cancelado sai do Dia, da busca, das
> fichas, dos seletores, das filas e do painel do grupo; a trava `exigir_evento_vivo` e as recusas de vínculo com `codigo:
> "cancelado"`; `GET /api/events/cancelamentos` também para o FINANCEIRO, com `mes`/`devolucao`; o card `cancelamentos` no
> pipeline; `casting.cancelados_a_avisar`; a avaliação pública 410 — §4.3, "O cancelado fora das listas"). Antes: **2026-10-20** · **306b-motivo-editavel** (sem migration; `PATCH /api/events/<id>/motivo-cancelamento`, §3.3; `pode_editar_motivo_do_cancelado` e a flag
> `can_edit_motivo_cancelado`, §4.3). Antes: **2026-10-20** · **306-dinheiro-do-cancelamento** (EM PRODUÇÃO desde 20/10/2026 ~09:30; migration
> **`c5d2f7a9e306`** — head: as tabelas `event_cancellations`, `event_cancellation_bvs` e
> `event_cancellation_elenco`, §2.2; o ajuste e o `no_banco` das comissões, a categoria "Multa de
> cancelamento" e a devolução de cancelado travada, §2.6; a cobrança desconta a devolução, §3.2;
> `PATCH /api/events/<id>/devolucao`, `POST /api/events/<id>/multas`, o cancelar reescrito e o
> cancelar do marcado liberado, §3.3; o retido na DRE, no Comercial e na Planilha, §3.6; Gastos
> Extras, §3.7; o bloqueio `cancelamentos` na exclusão de usuário, §3.11; kinds `evento.cancelado`
> e `evento.cancelado_escala`, §3.13.5; a regra única do cancelado, o gate e o 409 de cada porta e
> os 18 códigos de 409, §4.3; a trava `CALENDAR_SUPPRESS_EVENT_WRITES` passa a cobrir a remoção do
> Google no cancelamento, §2.4.1 e §5.4). Antes: **2026-11-24** · **362-coral-terceirizado** (sem migration; bloco `coral` no `pricing_config`, §2.10; `coral` no payload, `quote` e `snapshot` de `/orcamento/calcular`, com `produtos_total` passando a ser a parte fixa — produtos + coral —, e validação do bloco em `/orcamento/settings`, §3.13). Antes: **2026-10-20** · **309-produtos-de-tabela** (EM PRODUÇÃO desde 20/10/2026 ~09:15, a pedido do dono; sem migration — head
> continua `a7c3e91f4d28`; blocos `produtos` e `produtos_estimativa` no `pricing_config` e "Papai Noel"/
> "Ajudante do Noel" de volta a 600/270, §2.10; `produtos` no payload, `quote` e `snapshot` de
> `/orcamento/calcular`, validação do bloco em `/orcamento/settings`, teto das vagas do produto no
> prefill/criação/vínculo, §3.13). Antes: **2026-10-16** · **307-natal-papai-noel-calculadora** (EM PRODUÇÃO desde
> 16/10/2026 ~01:25; sem migration — head continua `a7c3e91f4d28`; bloco `datas_especiais` no `pricing_config`, §2.10;
> `data_especial` no quote de `/orcamento/calcular` e validação do bloco em `/orcamento/settings`,
> §3.13; gate de `orcamento_write` na tabela, §4.3). Antes: **2026-10-14/15** · **305-bv-do-orcamento-no-evento**
> (sem migration; em produção desde 15/10 ~02:49). Antes: **2026-09-30** · Em branch: **303-sync-nao-apaga-venda** (migration
> **`a7c3e91f4d28`** — head: coluna `calendar_events.google_missing_since` e o índice parcial
> `ix_calendar_events_google_missing_since`, §2.2; `GET /api/events/sumidos-google`, `POST
> /api/events/<id>/devolver-ao-google` e as mudanças de `/sync`, `PATCH`, `cancelar`, `DELETE`,
> agenda e detalhe, §3.3; números novos do `cleanup_past`, §3.11; produtor `evento.sumiu_google`,
> §3.13.5; `em_confirmacao` e avaliação de cancelado no portal, §3.15; gates e a trava
> `CALENDAR_SUPPRESS_EVENT_WRITES`, §4.3). Antes: **2026-09-11** · **298-formulario-vira-evento**
> (migration **`e5a1c7d93b20`**: encerramento em `form_responses` e a tabela
> `form_response_dismissed_events`, §2; bloco `formularios` do `/api/dashboard` reescrito, §3.2;
> endpoints de destino do formulário e guarda de 409 antes do Google, §3.14; RBAC, §4.3). Antes:
> **2026-09-08** · **296-revisao-harness** (sem migration; §5 reescrita para o
> Render — serviços, disco, backup, acesso ao servidor, `/health` público; `railway.json`/`nixpacks.toml`
> removidos, o validador lê o `render.yaml`). Antes: **2026-09-03** · Em branch: **292-fotos-que-somem** + **293-atualizacao-cadastral**
> (sem migration; `<Foto>` com fallback de 404, variante por largura em `figurino_photos`, `pillow-heif`
> convertendo HEIC, os 9 caminhos de upload cru passando por `save_file`, `MANTO_SEM_THREADS`, e os
> comandos `midia-orfa`/`fix-heic`/`campanha-fotos`). Antes: **272-notificacoes-internas** (tabela
> `notifications`, migration **`b7d2e4f1a9c3`** — head; endpoints `/api/notificacoes*`; o e-mail de
> resposta de formulário da 266 saiu). Antes: **270-miniaturas-catalogo** (variantes de miniatura por
> largura — sem migration) e **261-nfc-entregas-video** (entregas anexadas
> a tags NFC; migration **`e08e454c4780`** — head: tabela `nfc_tag_deliveries`; endpoints
> `POST`/`DELETE /api/3d/nfc/<id>/entregas*` e `GET /api/nfc/<code>/entregas/<id>/media`
> público; ver §2.2.1 e §3.13.2b). Anterior:
> Última atualização: **2026-08-21** · Feature **258**: `POST /api/clientes/quick-create`
> aceita `cpf`, `cnpj` e `address` (opcionais, só na criação — telefone já cadastrado devolve a
> ficha existente intocada), usados pelo cadastro manual da tela de Clientes. Antes:
> Última atualização: **2026-08-21** · Hotfix **257** em produção: os cinco POSTs de anexo do
> evento (`payments`, `contracts`, `reimbursements`, `invoices`,
> `reimbursements/<id>/collect`) ganharam o `db.session.commit()` que faltava — respondiam 2xx
> sem gravar; e `GET /api/audit-agent/<token>/orphan-attachments` (somente leitura) lista os
> arquivos órfãos que o bug deixou no volume. Antes:
> Última atualização: **2026-08-21** · Em branch: **256-auditor-marketing** (auditor de marketing
> semanal; migration **`c4d1e7b2a9f3`** — head: 7 tabelas `marketing_*` + `marketing_posts.permalink` +
> `clients.lead_origin/utm_*`; endpoints `/api/marketing-agent/<token>/{context,run,report}` por env
> `MARKETING_AGENT_TOKEN` e `GET /api/marketing/desempenho` (MARKETING/SA); ver bloco "Agente de
> marketing" abaixo do agente auditor financeiro). Anterior:
> Última atualização: **2026-08-18** · Em branch: **239-backlog-agosto** (rodada de 11 itens do
> backlog de agosto/2026 — ver `specs/239-backlog-agosto/`). Schema: `event_roles` ganhou
> `does_transport` (Boolean, nullable — "leva o carrinho de transporte fora de SP") e
> `cache_cap_note` (Text, nullable — a conta do teto em valores, só para superadmin); migrations
> **`d1c7b93a2f60`** → **`e2d8ca4b3071`** (head atual; confirme com `flask db heads`). Endpoints
> novos `POST`/`DELETE /api/roles/<id>/transporte` (gate `_can_edit_event()`; o `POST` recusa com
> 400 fora de `event.is_outside_sp`). Regras de negócio novas: **teto com carrinho** —
> `teto_efetivo = max(cache_cap + parcela_do_veículo_quando_marcado, valor_já_salvo)`, a parcela
> somada **dentro** do `max` (nunca por cima, para não virar catraca a cada "Salvar") —
> `casting_ops.valor_transporte_papel`/`set_transporte`; **vaga "Técnico de Som (Presença)"**
> travada sem valor no servidor (`assign_role`/`add_role` forçam `cache_value=None`) e fora de
> todos os somatórios de dinheiro (custo de evento, KPI, DRE, dashboard, planilha de pagamentos);
> **troca de tipo de evento** reage automaticamente ao entrar/sair de SHOW
> (`event_ops.aplicar_troca_de_tipo`), com o título novo empurrado ao Google **antes** da parte
> destrutiva (cancelar ensaios, remover vagas de som) — falha do Google nessa troca vira **409**
> `EventTypeChangeBlocked` e a troca é desfeita, nada é removido. Ver §2.2 (regras) e §3.3
> (endpoints/payload) para o detalhe completo. Scripts retroativos em `scripts/db/`
> (`cleanup_presenca_239.py`, `cleanup_show_nao_show_239.py`, `cleanup_titulos_239.py`) — só
> `--dry-run` até aqui, execução real fica para depois do deploy.
>
> Última atualização: **2026-08-14** · Em branch: **235-educamanto** (EducaManto por responsabilidades: pacotes por nível viram musicais, snapshot v2 recalculado no servidor, Jinja do EducaManto desligado; migration **`b7e3a91d5c24`**). Na main: Última atualização: **2026-08-14** · Feature **237-solicitar-ficha** (branch): kind novo `ficha` em `figurino_producoes` (sem migração; fluxo curto sem aprovação = manutenção), `POST /api/figurino/producoes/solicitar-ficha` (login, gate `pode_abrir`), e transição para `pronto` de kind=ficha exige `figurino_sheet_id`. Antes: **236-cache-por-duracao** (branch): criação de evento aceita `duracao` inteira ≥ 1 (fim do fallback que dava cachê de 1h a durações fora de 1–4h); com `orcamento_history_id`, `cache_value`/`cache_cap` são RECALCULADOS no servidor pela duração real — >4h usa a régua (base de 4h ÷ 4 × horas + adicionais fixos). Anterior: · Estado do repositório: pós-feature **225c (Pedido de
> Compra — terceiro `kind` de `figurino_producoes`, fluxo `solicitado → aprovado → comprado →
> recebido`, **sem migration**; nav: "Revisão" saiu de Produção e foi para Marketing, e nasceu
> `/compras`. Endpoint mudado: `GET /api/figurino/producoes/responsaveis?tipo=compra`)**. Antes
> dela, **235 (o mesmo
> personagem em vários temas — a identidade é a ficha de figurino, e duas linhas de
> `catalog_characters` com o mesmo `figurino_sheet_id` são o mesmo personagem em temas
> diferentes; migration `f4a8d61c9e27`: `figurino_sheets.quantity`, quantos figurinos iguais
> existem, 0 válido. Endpoints novos: `GET /api/admin/catalogo/personagens` e
> `POST /api/admin/catalogo/<id>/personagens/reaproveitar`). Antes dela, 234 (fotos do catálogo:
> `apply_photos` sempre regrava `position` — antes só regravava quando havia capa explícita, e uma
> edição que só reordenava era descartada em silêncio; `photo_order` passa a aceitar tokens
> `new:<i>` para intercalar foto nova entre as antigas; sem schema). Antes dela, 233 (convite
> automático ao escalar + `get_figurino` na regra `nao_recusada()`; sem schema). Antes dela, 232
> (avaliação por
> partes volta a ser o caminho padrão — só frontend, sem endpoint novo). Antes dela, 231 (confirmações
> pendentes — migration `e3f7c25a8b90`: `event_roles.invite_reminder_at`/`invite_reminder_count`
> e `site_settings.invite_reminder_run_at`; `GET /api/dashboard` ganhou `casting.unconfirmed`).
> Antes dela, 230 (portal segue a
> escala: `get_agenda`/`get_historico` passaram de `invite_status="accepted"` para
> `portal_ops.nao_recusada()`, e `_role_summary` expõe `invite_status`; sem schema). Antes dela, 229
> (avaliar do histórico da Agenda, só frontend). Antes dela, 228 (`ConfirmDialog` no `@manto/ui`,
> frontend) e 227 (foto do portal e figurino do coordenador: `GET
> /api/portal/events/<id>/figurino` ganhou `is_coordinator` e `talent_name`, e a agenda do portal
> ganhou `has_figurino`). Nenhuma das quatro tem schema ou migration** · Head de
> migration: **`e2d8ca4b3071`** (*explicação do teto do cachê, feature 239 — encadeada em
> `d1c7b93a2f60` → `c8f4d92e17ab`*) — confirme com `flask db heads`; este cabeçalho é a **única**
> menção ao head neste documento. (Nota: este campo ficou parado em `e3f7c25a8b90`, da feature 231,
> por várias rodadas — 235, 236, 237, 238 e catalogo-fase-1 já não estavam refletidas aqui antes
> desta correção; §2.11 tem a mesma ressalva.)
>
> **Edição por recorte (215).** `PATCH /api/events/<id>` (feature 184) é **edição em bloco**: ele
> reconcilia elenco e **substitui** os clientes. Para editar um dado isolado use os endpoints
> estreitos da 215 (`/basico`, `/comercial`, `/clients`, `/form-response`) — cada um grava só o seu
> conjunto de campos. Nunca reaproveite o PATCH em bloco para salvar um campo solto: o corpo
> incompleto apaga o elenco e os clientes que não vieram nele.
>
> **Contrato de horário (210, não-negociável).** `CalendarEvent.start_at`/`end_at` são **horário de
> parede de São Paulo**, gravados naive (`service.py::parse_event_datetime`) e serializados com
> `.isoformat()` — o ISO que a API devolve **não tem fuso e não é um instante UTC**. No React, para
> preencher formulário ou comparar datas, use `lib/horaLocal.ts` (recorte de string); passar por
> `new Date(iso).toISOString()` desloca +3h e regrava o evento errado no banco e no Google Agenda.
>
> **Cache do frontend (210d).** `frontend/server.js` declara `Cache-Control: no-cache` para HTML e
> `public, max-age=31536000, immutable` para `assets/*`. Sem isso o `serve-handler` não manda
> cabeçalho nenhum, o navegador guarda o `index.html` por heurística e o usuário fica no bundle
> antigo mesmo com o deploy no ar — "verifiquei em produção" ≠ "o usuário está com isso".
>
> **RBAC do detalhe do evento (210c).** `pagamentos` e `reembolsos` são do bloco **`show_comercial`**
> (COMERCIAL/FINANCEIRO/SUPERADMIN) — paridade com o Jinja, onde os painéis ficavam dentro de
> `{% if show_comercial %}`. Só `kpi` e `gastos` são exclusivos de `show_financeiro`. As ações
> destrutivas (editar valor/excluir comprovante e reembolso) continuam SUPERADMIN, no endpoint.
>
> **Consumo de rota do Flask pelo React (210b).** Use **sempre** `/api/*`. O servidor do frontend
> só repassa ao Flask os prefixos de `BACKEND_PREFIXES`/`BACKEND_PATTERNS` (`frontend/server.js`);
> qualquer outro caminho cai no fallback da SPA e devolve o `index.html` **com status 200** — a
> chamada "funciona", o JSON estoura e o erro vira lista vazia em silêncio. Prefixo que colide com
> rota do React Router (`/formularios`, `/figurinos`) só entra por regex restrito ao sub-path.
>
> Hotfix 210: sem migration e sem endpoint novo. `POST /api/orcamento/calcular` e
> `GET /api/orcamento/historico/<id>` passaram a incluir `quote.memoria` (detalhamento linha a
> linha do cálculo; ausente em orçamentos salvos antes da 210). Rota React nova:
> `/orcamento/:id` (orçamento gerado — WhatsApp, PDF, e-mail), declarada depois das rotas fixas
> de `/orcamento/*`.
>
> Rotas novas da 207: `GET /api/agenda/search?q=` (busca textual; nome/telefone da cliente só
> para vendas; desde a 336, `q` que é data — `07/11`, `7/11/26`, `2026-11-07` — filtra só pelo dia do evento; desde a 336b, `futuros=1` traz só de hoje em diante, em ordem crescente, e não vale para `q` que é data; `so_festas=1` tira título começando com 🟧/🟠, em texto e em data), `POST /api/admin/catalogo/personagens/<id>/adotar-foto` (SUPERADMIN),
> `DELETE /api/clientes/avaliacoes/<id>` (SUPERADMIN, auditado). Mudanças de payload:
> `GET /api/avaliar/<token>` ganhou `google_review_url`; `GET /api/clientes/avaliacoes` ganhou
> `can_delete`; `GET /api/admin/settings` ganhou `google_review_url`; no detalhe do evento a
> chave `logs` passou a ser condicional a SUPERADMIN. Sanitização de descrição do catálogo com
> `nh3` (novo em requirements.txt). Proxies (vite + server.js) ganharam
> `/figurinos/print-event/<id>`.

---

## 1. Visão geral da arquitetura

A Plataforma Manto é um ERP para gestão de eventos, talentos, figurino, financeiro, catálogo e
agenda da Manto Produções.

```
┌──────────────────────────────┐        ┌──────────────────────────────┐
│ frontend/apps/internal (SPA) │        │ frontend/apps/public (SPA)   │
│ staff autenticado            │        │ visitante anônimo            │
│ React 18 + Vite + TS         │        │ React 18 + Vite + TS         │
└──────────────┬───────────────┘        └──────────────┬───────────────┘
               │  fetch  credentials:"include"         │
               └──────────────┬────────────────────────┘
                              ▼
               ┌──────────────────────────────┐
               │ Flask — blueprint `api_bp`   │  url_prefix = /api
               │ app/api/*.py (JSON estrito)  │
               └──────────────┬───────────────┘
                              ▼
               ┌──────────────────────────────┐
               │ app/<blueprint>/<dom>_ops.py │  núcleo de negócio (funções puras)
               └──────────────┬───────────────┘
                              ▼
               ┌──────────────────────────────┐
               │ app/models.py (SQLAlchemy)   │  → PostgreSQL (Render)
               └──────────────────────────────┘
```

**Regra de dependência** (Princípio de arquitetura da constituição): a camada só pode depender da
camada abaixo. Rotas (API e Jinja legado) **não** contêm regra de negócio — apenas validam RBAC,
chamam `*_ops` e serializam.

| Camada | Stack |
|---|---|
| Backend | Python 3 · Flask · Flask-Login · Flask-Migrate (Alembic escrito à mão) · SQLAlchemy |
| Banco | PostgreSQL (produção no Render — serviço `manto-postgres`, `render.yaml`; cópia local `manto_local`); SQLite só faz o app subir |
| Frontend | React + TypeScript + Vite + Tailwind CSS + shadcn/ui + Framer Motion + TanStack Query |
| Pacotes internos | `@manto/ui` (design system), `@manto/api-client` (`apiFetch`/`assetUrl`), `@manto/money` (`formatBRL`/`parseBRL`) |
| Integrações | Google Calendar API (OAuth 2.0), Google Sheets API (service account), Google Maps Distance Matrix, ClickSign (API v3, só leitura + aviso — feature 317, §3.13.6), InfinitePay, Vimeo/Drive (mídia) |
| Storage | `app/storage.py` — `instance/uploads/` local e o disco persistente do `manto-backend` em produção (`USE_S3=false`; não há S3/R2) |

### 1.1 Escopo migrado vs. legado

- **React + API (completo)**: tudo que staff autenticado usa (`apps/internal`), as superfícies
  públicas anônimas (`apps/public`) e o **Portal do Artista** (`apps/portal`) — este último
  concluído pela feature 191 (fatia 176 entregou 5 telas; a 191 fechou conta, perfil, avaliações
  e histórico).
- **Jinja legado paralelo**: os `routes.py` dos blueprints já migrados continuam existindo
  (padrão strangler-fig), **incluindo `app/talent_portal`**. Decomissioná-los é limpeza futura.
- **A raiz não é mais Jinja (feature 206)**: `GET /` no Flask responde 301 para
  `https://app.mantoproducoes.com.br`, onde o `frontend/server.js` serve os três bundles e faz
  proxy reverso do que ainda é do backend (§5.2.1). O React é a interface primária de fato — o
  Flask só é alcançado por `/api`, mídia e a ficha de impressão.

---

## 2. Schema e Models (PostgreSQL)

Fonte única: `app/models.py` (~2,6k linhas). **~68 tabelas** — 63 models + 5 tabelas de associação
(`user_roles`, `role_permissions`, `catalog_item_categories`, `marketing_post_temas`,
`virtual_campaign_acervo`). *Números aproximados de propósito: contagem exata em prosa envelhece a
cada feature. Confira com `grep -c __tablename__ app/models.py`.*

### 2.1 Identidade, acesso e RBAC

| Tabela | Model | Colunas relevantes | Relacionamentos |
|---|---|---|---|
| `users` | `User` | `email` (unique, nullable), `name`, `password_hash`, `has_access`, `is_active`, `must_change_password`, `birth_date`, `profile_photo`, `receives_commission`, `pix_key`, `pix_key_type` | M:N `roles` via `user_roles`; 1:N `salary_histories` |
| `roles` | `Role` | `name` (unique) | M:N `permissions` via `role_permissions` |
| `permissions` | `Permission` | `code` (unique, ex.: `user.manage`) | — |
| `user_roles` | *(association)* | PK composta (`user_id`, `role_id`) | FK → `users.id`, `roles.id` |
| `role_permissions` | *(association)* | PK composta (`role_id`, `permission_id`) | FK → `roles.id`, `permissions.id` |

> `User.has_permission(code)` retorna `True` incondicionalmente para `SUPERADMIN`.
> Usuários "apenas pagamento" (`has_access=False`) têm `email`/`password_hash` nulos.

### 2.2 Agenda e Eventos (núcleo do sistema)

| Tabela | Model | Destaques | FKs |
|---|---|---|---|
| `calendar_events` | `CalendarEvent` | `google_event_id` (unique), `google_html_link`, `title`, `start_at`/`end_at`, `event_type` (`SHOW`/`CORP`/`R&I`/`ENSAIO`…), `source` (`google_calendar`\|`platform`), `sale_value`, `sale_value_gross`, `sale_date`, `with_invoice`, `is_cortesia_permuta`, `commission_rate`, `confirmed_at`, `feedback_token` (unique), `needs_rehearsal`, `group_name`, `makeup_time`/`makeup_location`, `departure_time`/`departure_location`, `travel_time_minutes`, `travel_distance_km`, `is_outside_sp`, `payment_method`, `payment_installments`, `payment_due_date`, `transport_value`, `acrescimo_value`, **`educamanto_seller_commission`** (feature 338 — `Numeric(12,2)` nullable: a comissão do vendedor que entrou no preço pela calculadora EducaManto; só conta no EducaManto com responsável, vira a linha `source = vendedor_educamanto` do vendedor do evento e sai da base do responsável; campo de venda — `group_ops.SATELLITE_FIELDS_CLEARED`, some do satélite e passa na passagem), `invoice_file`, `invoice_due_date`, **`cancelled_at`/`cancellation_reason`** (feature 224 — preenchido = evento cancelado: sai da agenda e das métricas de venda e de casting, mas o registro fica porque é a ele que a devolução ao cliente se refere; desde a **306** o retido (pago − devolvido do grupo) entra na DRE, no Comercial e na comissão pelo mês do cancelamento (`cancel_ops.resumo_cancelado`), e o cancelado não se exclui; índice parcial `ix_calendar_events_cancelled_at`), **`deletion_requested_at`/`deletion_request_reason`** (pedido de cancelamento do Comercial aguardando o Superadmin), **`deletion_request_scope`** (feature 315 — `String(16)`, `todos`\|`so_este_dia`; nulo = pedido de antes da 315 ou pelo caminho velho, lido como "todos") e **`deletion_request_refund`** (feature 315 — `Text` JSON `{"devolucao": {modo, valor, nome, pix}, "venda_nova"}`, valores em texto decimal; nulo na venda virtual, no caminho velho e nos pedidos de antes) — só `app/calendar/solicitacao_ops.py` escreve as cinco: pedir e recusar por `UPDATE` condicional (claim), o cancelamento as zera em `ao_cancelar` e a exclusão as leva com a linha, **`google_missing_since`** (feature 303 — `DateTime` nullable, horário de parede de São Paulo como `cancelled_at`: quando o sync percebeu que o evento sumiu do Google Agenda e o manteve porque tinha dinheiro preso; `NULL` = não marcado; "marcado" = preenchida **e** `cancelled_at` nulo; só `sumico_ops.marcar`/`desmarcar` escrevem; não muda venda, comissão nem escala; índice parcial `ix_calendar_events_google_missing_since`) | `seller_id`→`users`, `client_id`→`clients`, `confirmed_by_id`→`users`, `cancelled_by_id`→`users`, `deletion_requested_by_id`→`users`, `parent_event_id`→`calendar_events` (ensaios), `group_leader_id`→`calendar_events` (agrupamento comercial), `orcamento_history_id`→`orcamento_history`; feature 348: `conversa_id`→`conversas`, `origem_contato_id`→`conversa_anuncios`, `frente`→`marketing_frentes` (§2.7, "Origem completa") |
| `event_roles` | `EventRole` | `character_name`, `role_type` (`character`\|`extra`), `cache_value`, `cache_cap`, **`cache_cap_note`** (Text, nullable — feature 239: a conta do teto EM VALORES, ex. "Ator cara-limpa: base 2h R$ 300 + noturno R$ 50 = R$ 350"; só sai pela API para superadmin), `travel_cache`, **`does_transport`** (Boolean, nullable — feature 239: marcador puro "leva o carrinho de transporte fora de SP", mesma semântica `True`\|`NULL` de `needs_makeup`/`is_singer`; não guarda valor), `payment_status`, `invite_status` (`pending`\|`accepted`\|`rejected`), `figurino_done_at`, `event_changed_at`, `needs_makeup`, `is_singer`, `dismissed_at`, **`perfil_vendido`** (String 200, nullable — feature 322: o tipo que o orçamento vendeu e o "show", ex. "Cantor · show" — "cantor" e "com maquiagem" NÃO são gravados, vêm das flags na leitura; gravado na criação do orçamento (pareado pelo nome) e no vínculo 273 só onde está vazio; NULL = vaga sem orçamento), **`criada_pelo_sistema`** e **`escalado_pelo_comercial`** (Boolean, nullable — feature 322: marcadores puros `True`\|`NULL`; o primeiro diz que a vaga nasceu de regra do sistema, o segundo que o talento ATUAL entrou pelo formulário do evento e sai quando o casting troca ou tira pelo card), **`teto_autorizado`** (Numeric 10,2), **`teto_autorizado_por`** e **`teto_autorizado_em`** (feature 339: o teto que o Superadmin autorizou acima do orçamento PARA A VAGA — gravado em `assign_role` só pelo Superadmin, com artista e cachê > 0; não muda quando a pessoa sai; recálculo de tipo e vínculo não o tocam; `teto_efetivo = max(cache_cap + parcela do carrinho, teto_autorizado, cache_value atual)` em `app/calendar/teto_ops.py`; autor NULL com valor = preenchimento da migration), **`sobrando_desde`** (feature 339: o título passou a pedir o personagem menos vezes e as vagas dele estavam ocupadas — limpa quando título e vagas batem, `titulo_ops.resolver_sobra`), **`cache_lancado`** (Numeric 10,2, nullable — feature 383: o que já foi para a Planilha como item de cachê, gravado na primeira mudança de valor com a vaga `no_banco`/`pago`; o item de cachê vale `coalesce(cache_lancado, cache_value)`; limpo na troca/tirada da pessoa; NULL = a vaga nunca mudou depois do banco) | `event_id`→`calendar_events`, `talent_id`→`talents`, `figurino_sheet_id`→`figurino_sheets`, `dismissed_by`→`users`, `teto_autorizado_por`→`users` (SET NULL) |
| `event_observations` | `EventObservation` | observações de evento (texto/foto) | `event_id` |
| `event_group_notices` | `EventGroupNotice` | **Feature 392** (migration `f392a1b2c3d4`, aditiva, sobre `f383a1b2c3d4`) — aviso à equipe ("Avisar grupo"): `payload` (JSON com `titulo`, `evento_titulo`, `blocos`, `data_texto`, `local_texto`, `sobre`, `observacao` e `personagens[{nome, quantidade, ficha_nome, foto_url, foto_fonte, observacao}]`), `created_by_name` (cópia), `created_at` (SP). Nunca guarda valor nem dado da cliente. Índice `ix_event_group_notices_event_id`. Núcleo: `app/calendar/aviso_grupo_ops.py`; apagado em `_clear_event_side_tables` | `event_id` (CASCADE), `created_by_user_id`→`users` (SET NULL) |
| `client_credits` | `ClientCredit` | **Feature 400** (migration `f400a1b2c3d4`, aditiva, sobre `f392a1b2c3d4`) — crédito da cliente: `numero` (único; o código é `CR-0001`), `origin_title`/`origin_date` (cópias), `kind` (`cancelamento`\|`reducao`), `amount` (> 0), `valid_until`, `sale_base` e `commissions` (JSON `[{user_id, cheia}]`, a base da comissão do encerramento). **O saldo não é coluna**: é a soma de `client_credit_moves.amount`. Núcleo: `app/financeiro/credito_ops.py` | `client_id`, `origin_event_id`→`calendar_events` (SET NULL), `payment_id`→`event_payments` (SET NULL) |
| `client_credit_moves` | `ClientCreditMove` | **Feature 400** — extrato do crédito: `kind` (`criacao`\|`uso`\|`estorno_uso`\|`devolucao`\|`prorrogacao`\|`encerramento`), `amount` com sinal (a prorrogação vale 0), `valid_from`/`valid_to`, `reason`, `commission_total`; `reverses_id` único (um uso só se desfaz uma vez) | `credit_id` (CASCADE), `event_id`, `payment_id`, `special_expense_id` (SET NULL) |
| `event_sale_reductions` | `EventSaleReduction` | **Feature 400** — a festa que diminuiu, pedido e ato na mesma linha: `status` (`pendente`\|`aprovado`\|`recusado`), `sale_before`/`sale_after`, `credit_amount`, `refund_amount`, `reason`. Um pendente por evento (índice único parcial) | `event_id` (CASCADE), `credit_id`, `special_expense_id` (SET NULL) |
| `event_contracts` | `EventContract` | arquivo + flag assinado | `event_id` |
| `event_payments` | `EventPayment` | comprovantes de pagamento com valor. Feature 318: `origem` (`comprovante` \| `pix_email`; desde a **382**, também `link_cartao`), `conta_id` (conta que recebeu, opcional) e `file_path` **NULL só nas origens `pix_email` e `link_cartao`** (CHECK `ck_event_payments_arquivo_ou_aviso`, que na 382 substituiu o `ck_event_payments_arquivo_ou_pix`): o pagamento criado pelo aviso do banco ou pelo link de cartão nasce sem arquivo. **Feature 397** (migration `f397a1b2c3d4`, aditiva): `iss_retido` `Numeric(12,2)` NULL — o ISS que a cliente reteve **naquele pagamento** (NULL = sem retenção; nunca zero nem negativo). Não é dinheiro: `amount` segue sendo só o que entrou | `event_id`, `conta_id` |
| `event_installments` | `EventInstallment` | parcelas (`due_date`) | `event_id` |
| `event_invoices` | `EventInvoice` | notas fiscais (`issue_date`). Feature 323: `pedida_por_id` (FK `users`, `SET NULL`), `pedida_em` e `aviso_enviado_em` (os dois em `now_sp()`); o aviso é reivindicado por UPDATE condicional (`aviso_enviado_em IS NULL`) — uma nota, um e-mail; nota sem `pedida_por_id` (legado) nunca avisa. Os dados da nota moram na venda: `calendar_events.nota_tomador_doc` (só dígitos, 11/14; vazio = o do cliente contratante), `nota_iss_retido`, `nota_municipio`, `nota_referencia`, `nota_observacoes` | `event_id`, `pedida_por_id` |
| `event_acrescimos` | `EventAcrescimo` | acréscimos tipados (`BV`, `Taxa de urgência`, `Outro`…) | `event_id` |
| `event_clients` | `EventClient` | múltiplos clientes por evento com tipo de relação (`Contratante`, `Assessora`, `Mãe/Pai`, `Familiar`, `Outros`) | `event_id`, `client_id` |
| `event_reimbursements` | `EventReimbursement` | reembolso de despesa da cliente | `event_id`, `created_by_id`, `collected_by_id` |
| `event_cancellations` | `EventCancellation` | **Feature 306** — o dinheiro congelado no ato do cancelamento, **uma linha por evento** (`UNIQUE(event_id)`, a segunda barreira do clique duplo: estourar vira 409 `ja_cancelado`). `regime` (`venda`\|`satelite`\|`dia`\|`virtual`; cancelado **sem** linha é `legado`, o de antes do deploy, e esse valor nunca é gravado), `refund_mode` (`tudo`\|`parte`\|`nada`; nulo em `satelite` e `virtual`), `sale_value`, `commission_full`, `commission_rate` (`Numeric(6,3)`), `commission_cost` (a base de custo da comissão EducaManto no ato; desde a **338**, cachês + gastos extras aprovados + comissão do vendedor dos dias vivos — o imposto é refeito pela venda congelada), `commission_seller_id` (o beneficiário) e `seller_id`, **`educamanto_seller_id`/`educamanto_seller_commission`** (feature 338 — o vendedor e a comissão do vendedor EducaManto no ato; o alvo dele é o valor × retido ÷ venda; o valor `0,00` marca o ato da regra da 338, `NULL` o de antes — só no ato da 338 o imposto sai da base congelada), `with_invoice`, `retained_tax` (NULL = não se aplica), `sale_handed_over` (o antigo 1º dia que passou a venda), `sale_value_before`/`_after` e `sale_value_gross_before`/`_after` (a venda do principal antes e depois do corte, no `dia`), `created_at`/`updated_at` em `now_sp()`, `updated_by_id`. Só a `venda` congela comissão e BV; **pago e devolvido não ficam aqui**: são lidos ao vivo, do grupo, por consulta (`cancel_ops.ids_do_grupo`), porque o Superadmin ainda corrige comprovantes e devolução. Regimes e modos em `app/constants.py` (`REGIME_*`, `MODO_*`); só `cancel_ops` escreve. Índice `ix_event_cancellations_group_leader_id` | `event_id`→`calendar_events` (**CASCADE**), `group_leader_id`→`calendar_events` (**SET NULL**; o principal, no `satelite` e no `dia`), `commission_seller_id`/`seller_id`/`educamanto_seller_id`→`users` (**sem `ondelete`**: bloqueiam a exclusão do usuário, §3.11), `updated_by_id`→`users` (SET NULL) |
| `event_cancellation_bvs` | `EventCancellationBv` | **Feature 306** — cada BV do evento no ato: `original_amount` (o BV cheio, `amount_brl` no ato), `recipient`, `pix`, `paid_at_cancellation` (já estava pago ou no banco, lido sob a trava) e `paid_amount` (o valor que conta enquanto o BV está pago ou no banco; só `cancel_ops.marcar_status_do_bv` escreve, e ele volta a NULL no desfazer). `UNIQUE(acrescimo_id)`; linha com `acrescimo_id` NULL é órfã e nenhum leitor a soma. Índice em `cancellation_id` | `cancellation_id`→`event_cancellations` (**CASCADE**), `acrescimo_id`→`event_acrescimos` (SET NULL) |
| `event_cancellation_elenco` | `EventCancellationElenco` | **Feature 306** — a lista do elenco do ato, para a multa: **uma linha por escalação** (vaga × dia), sem a vaga recusada e sem a de presença (`cancel_ops.elenco_do_ato`). `character_name`, `cache_reference` (só referência: nunca entra em custo, DRE nem multa). A linha nunca é apagada por mudança na escala; "na vaga" = `role_id` não nulo com o mesmo talento. No "todos", as linhas de todos os dias moram no congelado do principal; no corte e na passagem, no do dia; a Loja Virtual não tem lista. `UNIQUE(special_expense_id)` (uma multa por linha); índices em `cancellation_id`, `talent_id`, `role_id` e `day_event_id` | `cancellation_id`→`event_cancellations` (**CASCADE**), `talent_id`→`talents` (**sem `ondelete`**: artista com multa não some), `role_id`→`event_roles` (SET NULL), `day_event_id`→`calendar_events` (**CASCADE**, NOT NULL), `special_expense_id`→`special_expenses` (SET NULL) |
| `event_logs` | `EventLog` | trilha por evento (`actor_name`, `actor_role`, `message`) | `event_id` |
| `ensaio_materials` | `EnsaioMaterial` | materiais de ensaio (upload/link) | `event_id`, `user_id` |
| `audit_logs` | `AuditLog` | trilha global de auditoria (usada por `app.utils.audit`) | — |
| `notifications` | `Notification` | notificações internas por destinatário (feature 272): `kind`, `severity` (`info`\|`urgent`), texto pronto (`title`/`body`/`link_path`), referência fraca (`entity_type`/`entity_id`, sem FK), `dedupe_key`, `read_at` (NULL = não lida — o estado do sino), **`ciente_em`** (feature 339: "Ciente" na faixa do evento, por pessoa e separado do `read_at`; só os `KINDS_COM_CIENTE` — `evento.tipo_show`, `evento.vaga_sobrando` —; pendente de Ciente conta como não lida na retenção). `UNIQUE(user_id, dedupe_key)` é a trava de idempotência; índice **parcial** `(user_id, id) WHERE read_at IS NULL` serve o polling. `created_at` em `now_sp()`. Emissão/leitura em `app/notificacoes/notificacoes_ops.py` | `user_id` (CASCADE) |
| `sync_logs` | `SyncLog` | histórico de sincronização com o Google Calendar | — |
| `import_state` | `ImportState` | estado da importação de planilhas | — |

**Semântica importante de `CalendarEvent`**
- `parent_event_id` = vínculo **Ensaio → evento pai**.
- `group_leader_id` = **agrupamento comercial** (evento satélite → evento principal). São coisas
  distintas — nunca reutilizar um pelo outro.
  Desde a **306** o principal pode mudar: cancelar só o 1º dia passa a venda ao dia vivo mais cedo
  (`group_ops.passar_venda`), e o antigo 1º dia, cancelado, vira dia do novo principal. O dia
  cancelado continua no grupo (não se desagrupa nem se solta).
- `cancelamento` (backref de `EventCancellation`, `uselist=False`) = o dinheiro congelado no ato
  (feature 306); `None` no evento vivo e no cancelado `legado`. ⚠️ `EventCancellation` tem duas FKs
  para `calendar_events` e três para `users`: toda relação declara `foreign_keys=`, senão o
  `configure_mappers` levanta `AmbiguousForeignKeysError` e o `create_app()` não sobe.
- `is_educamanto` (property) = título começa com `(EDU` (`EDUCAMANTO_TITLE_PREFIX`).
- `event_requires_client(event)` (em `app/constants.py`): eventos com início ≥ **2026-06-29**
  (`CLIENT_REQUIRED_FROM`) exigem cliente para salvar a venda; anteriores são grandfathered.

**Feature 239 — regras de negócio novas do Casting/Agenda.**

- **Carrinho de transporte fora de SP** (`app/calendar/casting_ops.py`). `EventRole.does_transport`
  marca quem leva um veículo no evento (só existe com `event.is_outside_sp` — e, desde o hotfix
  239b, também quando a classificação é **desconhecida** (`NULL`): marcar grava
  `is_outside_sp=True` e tenta a estimativa de trajeto; só `False` recusa. A classificação vem de
  `_lookup_sp_status`: CEP → ViaCEP; senão **Geocoding do Google** (`maps.cidade_do_endereco`);
  senão texto; e é refeita nas edições React quando o endereço muda ou estava desconhecida
  (`event_ops.reclassificar_fora_de_sp`). Gate de quem marca =
  `_can_edit_event()`, mesmo de quem escala). O valor **nunca** é gravado à parte: o teto do cachê
  sobe pela parcela e o que se paga fica todo em `cache_value` (um número só), então planilha de
  pagamentos, custo do evento, KPI e DRE seguem sem qualquer mudança de código.
  `valor_transporte_papel(event)` calcula a parcela de **um** veículo (cada marcado tem direito à
  parcela de um, mesmo com vários carros no orçamento) numa cascata: 1) recálculo do orçamento que
  gerou o evento (`_parcela_veiculo_do_orcamento`, só a rodagem — **nunca**
  `event.transport_value` cheio, que já inclui o adicional fora-SP por pessoa somado dentro do
  `cache_cap` de todo mundo e pagaria esse adicional duas vezes); 2) `travel_distance_km × 2 ×
  tarifa do carro` quando não há orçamento; 3) zero. Em `assign_role`, o enforcement é
  `teto_efetivo = max(role.cache_cap + parcela_transporte, old_cache_value or 0)` — a parcela entra
  **dentro** do `max`, nunca somada por cima dele: somá-la depois faria cada "Salvar" render mais
  um degrau do tamanho da parcela (catraca que a revisão adversarial pegou antes do merge — ver
  `docs/03`). `app/api/agenda_read.py::_serialize_role` espelha a mesma fórmula em
  `cache_cap_efetivo`, para a tela nunca mostrar um teto diferente do que o servidor vai realmente
  aplicar.
- **"Técnico de Som (Presença)" nunca tem valor** (`casting_ops.e_vaga_de_presenca`, testa
  `character_name == PRESENCE_CHARACTER and role_type == "extra"`). `assign_role`/`add_role`
  forçam `cache_value=None`/`travel_cache=None` para essa vaga no servidor (a UI não tem campo de
  dinheiro nela, mas a trava real é aqui) e ela sai de **todos** os somatórios de dinheiro: custo de
  evento (`app/api/agenda_read.py::_compute_kpi`, `app/financeiro/routes.py::_event_cost`),
  planilha de pagamentos (`_pagamentos_query`), dashboard de performance (`money_total`) e o
  dashboard financeiro (`financeiro_read.py`). Continua visível no casting como **somente leitura**
  (quem recebe o PIX do som é a outra vaga, "Técnico de Som" — Nivaldo); designar quem vai
  fisicamente ao evento é tarefa do painel de Ensaio.
- **Troca de tipo do evento** (`app/calendar/event_ops.py::aplicar_troca_de_tipo`, chamada por
  `update_event_core` e `update_event_basics`, fonte única). Entrar em SHOW recria as vagas de som e
  liga `needs_rehearsal` (mesma regra da criação). Sair de SHOW **cancela/remove tudo
  automaticamente**: ensaios já agendados (inclusive no Google Calendar, via `delete_ensaio`),
  as duas vagas automáticas de som (mesmo preenchidas) e desliga `needs_rehearsal` — tudo registrado
  em `EventLog` com o que existia, e devolvido como `warnings` não-bloqueantes na resposta do PATCH.
  **A ordem é obrigatória**: o título com o prefixo `(TIPO)` novo (`event_ops.build_gc_title`) vai
  ao Google **antes** da parte destrutiva rodar (`_sincronizar_e_trocar_tipo`) — é o prefixo que o
  `sync_events` lê de volta para saber o tipo, então aplicar a automação antes do push arriscava
  apagar ensaio de verdade e o sync seguinte reimpor SHOW num evento que já não tem mais ensaio
  nenhum. Se o push falhar numa troca com automação (entrando ou saindo de SHOW), a troca inteira é
  desfeita (`_desfazer_troca_de_tipo`) e o endpoint devolve **409** `EventTypeChangeBlocked` — o
  resto do salvamento (data, local, descrição, valores) fica gravado, só a troca de tipo é
  revertida. Troca sem automação (ex.: CORP → R&I) continua best-effort, como toda sincronização.
- **Nomes de equipe nunca no título** (`RESERVED_TITLE_NAMES` em `app/calendar/routes.py`:
  Coordenador, Técnico de Som, Técnico de Som (Presença), Maquiador). Denylist normalizada
  (sem acento/caixa) aplicada em três pontas: `ElencoBlock.tsx` (não gera o nome no título),
  `parse_characters`/`_strip_reserved_title_segments` (o sync do Google ignora esses segmentos,
  inclusive numa edição manual do título feita direto na Agenda), e a reconciliação de roles a
  partir do título **migra** o role reservado para `role_type="extra"` em vez de apagá-lo — apagar
  dispararia e-mail de "você foi removido" para quem estava escalado sem ninguém tê-lo removido de
  verdade (achado da revisão adversarial, ver `docs/03`).

**Feature 374 — hora extra no dia do evento** (migration `f374a1b2c3d4`, aditiva,
`down_revision = "f376a1b2c3d4"`; detalhe em `specs/374-calculadora-hora-extra/data-model.md`; regras em
[agenda-e-eventos](regras-de-negocio/agenda-e-eventos.md), "Hora extra no dia do evento"):

- **`horas_extras_do_evento`** (`HoraExtraDoEvento`): uma conta por linha. `event_id` (FK `calendar_events`,
  `ON DELETE CASCADE`), `situacao` (`aguardando` · `aplicada` · `descartada` · `desfeita`), `minutos`,
  `termino_antes`/`termino_depois`/`mexeu_no_termino`, `total_caches`, `total_funcoes`, `ajuste`, `markup`,
  `imposto_nota`, `valor_cliente`, `venda_antes`/`venda_depois`, e três trios quem/quando
  (`confirmado_`, `aplicado_`, `encerrado_` + `por_id`/`por_nome`/`em`; o id é `SET NULL`, o nome fica em texto).
  Índice único parcial `uq_horas_extras_aguardando_por_evento` (`WHERE situacao = 'aguardando'`): no máximo uma
  conta aguardando por evento.
- **`horas_extras_linhas`** (`HoraExtraLinha`): uma pessoa por linha. `hora_extra_id` (FK, `CASCADE`),
  `event_role_id` e `talento_id` (`SET NULL`; `talento_nome` e `personagem` em texto, para a conta sobreviver à
  exclusão da vaga), `funcao`, `referencia` (`tabela` · `padrao_ator`), `hora_funcao`/`hora_pessoa`,
  `valor_funcao`/`valor_pessoa`, `cache_antes`/`cache_depois`, `cap_antes`/`cap_depois`.
- Nenhuma coluna existente muda. A hora extra aplicada vira uma linha em `event_acrescimos` (tipo "Hora extra") e
  soma em `sale_value`/`sale_value_gross`, `event_roles.cache_value`, `cache_cap` e `teto_autorizado`.

### 2.2.1 Impressões e Acervo 3D (features 200, 201, 202, 255 e 261)

| Tabela | Model | Destaques | FKs |
|---|---|---|---|
| `acervo_3d_items` | `Acervo3DItem` | catálogo de peças base: `name`, `photo_url` (**NOT NULL** — foto JPG/PNG de preview), `nfc_prefix` (feature 255 — não-nulo habilita a peça para tags NFC; é o prefixo do código, ex. `01`), `is_active`, `created_at` | — |
| `nfc_tags` | `NfcTag` | tag NFC física embutida numa peça entregue (feature 255): `code` (**UNIQUE**, imutável, `<prefixo>-<6 chars aleatórios sem ambiguidade>` via `secrets`), `sequence` (nº humano por item — **UNIQUE `(item_id, sequence)`** — rótulo físico da equipe), `is_active`, `notes`, `access_count`, `last_accessed_at`, `created_at`; índices em `code`, `item_id`, `event_id`, `client_id`. **Nunca é apagada** | `item_id`→`acervo_3d_items`, `event_id`→`calendar_events` e `client_id`→`clients` (ambos **ON DELETE SET NULL** — `client_id` é a cliente DIRETA, p/ campanha/brinde sem show; tem precedência sobre a contratante do evento na exibição) |
| `acervo_3d_files` | `Acervo3DFile` | arquivos 3D da peça (**1:N**, feature 201 — o modelo vem fatiado em partes): `file_path`, `original_name` (nome enviado, ex.: `corpo.stl`), `position`, `created_at` | `item_id`→`acervo_3d_items` (**ON DELETE CASCADE**) |
| `event_3d_gifts` | `Event3DGift` | presente 3D vinculado a um evento (1:N): `status` (`pendente`\|`imprimindo`\|`finalizado`\|`entregue`), `deadline_date`, `quantity`, `notes`, `created_at`/`updated_at`; índices em `event_id`, `item_id` e `status` | `event_id`→`calendar_events` (**ON DELETE CASCADE**), `item_id`→`acervo_3d_items` |
| `event_3d_dismissals` | `Event3DDismissal` | dispensa da pendência "show sem presente" (feature 202): `dismissed_at`, `dismissed_by`. `event_id` é **UNIQUE** — uma dispensa por evento | `event_id`→`calendar_events` (**ON DELETE CASCADE**), `dismissed_by`→`users` |

**Semântica importante**
- **Foto obrigatória** (sem ela a peça não é selecionável visualmente — Princípio X.2) e
  **pelo menos um arquivo 3D** (sem arquivo ela não é imprimível). Na **edição**, não enviar
  foto significa *manter a atual*; os arquivos 3D são **cumulativos** (`files` acrescenta,
  `remove_file_ids[]` remove) e o servidor recusa deixar a peça com zero arquivos.
- Só evento com `event_type == 'SHOW'` (`EVENT_TYPE_SHOW`, em `app/constants.py`) aceita presente
  3D — a API recusa com 400 em qualquer outro tipo, e o detalhe do evento só serializa a chave
  `presentes_3d` nesse caso.
- **A pendência nasce do evento (feature 202)**: todo SHOW com `start_at >= hoje` e **nenhum**
  `Event3DGift` é uma tarefa aberta na Fila de Impressão — um show novo entrando na agenda já
  aparece lá, sem depender de alguém lembrar de cadastrar. Só olha para frente: show passado não
  tem mais o que imprimir e afogaria a fila em linhas mortas.
- `Event3DDismissal` é o "este show não leva presente": tira a tarefa da lista sem inventar um
  presente fantasma. É reversível (DELETE) e **descartada automaticamente** quando alguém vincula
  um presente ao evento — se leva presente, a decisão anterior deixou de valer.
- `GIFT_3D_STATUSES` (`app/constants.py`) é a fonte única do ciclo de vida. `entregue` é estado
  final: sai da Fila de Impressão.
- `CalendarEvent.presentes_3d` é o backref (`cascade="all, delete-orphan"`) — excluir o evento
  leva junto os vínculos, mas **nunca** as peças do Acervo.
- Peça do Acervo com evento vinculado **não pode ser excluída** (400 com orientação de inativar):
  preserva o histórico de quantas vezes o modelo já foi impresso.
- Núcleo de negócio em `app/impressoes3d/impressoes3d_ops.py`. *(Nomenclatura: a proposta original
  era `app/3d_impressions/3d_ops.py`, impossível em Python — identificador não pode começar com
  dígito. As URLs públicas mantêm o `3d`.)*
- **Tags NFC (feature 255)** — contrato central: a URL gravada na tag física
  (`app.mantoproducoes.com.br/nfc/<code>`) é **imutável e eterna**; todo o conteúdo da página é
  decidido pelo servidor a cada acesso (gancho `campaign: null` no payload para campanhas
  futuras sem regravar tags). Geração automática: `add_event_gift`/`update_event_gift` chamam
  `nfc_ops.sync_event_gift_tags(event, item)` na MESMA transação — alvo é a soma das
  `quantity` dos presentes do par `(evento, item)`; cria só a diferença positiva e **nunca
  apaga** (reduzir quantidade/remover presente não toca nas tags). Lote avulso e edição
  (evento/situação/notas) em `app/impressoes3d/nfc_ops.py`; não existe DELETE de TAG em camada
  nenhuma — desativar (`is_active=False`) faz a página pública responder o payload genérico,
  **indistinguível de código inexistente** (sempre 200, mesmo shape — requisito de privacidade).
- **Entregas da tag NFC — `nfc_tag_deliveries` (feature 261)**: tabela (não coluna) do que a
  página pública mostra além do produto — hoje só vídeo ("Um vídeo especial para você"), mas o
  schema já é extensível para foto/link futuros sem migração nova. Colunas: `tag_id` (FK
  `nfc_tags.id`, `ondelete=CASCADE` — apagar a tag levaria as entregas, embora tag nunca seja
  apagada na prática), `kind` (`String(20)`, só `"video"` por ora), `title` (nullable — `None` ⇒
  a página usa a copy padrão), `file_path` (nullable — só o NOME do arquivo, nunca o caminho
  completo nem URL), `link_url` (nullable, gancho para entrega futura por link direto),
  `is_active`, `sort_order`. **1 vídeo ativo por tag por ora**: `nfc_ops.add_delivery` substitui
  a entrega anterior do mesmo `kind` (apaga arquivo + linha antigos) em vez de acumular —
  comportamento de hoje, não limite do schema. Arquivo mora em `Config.NFC_MEDIA_FOLDER`
  (`instance/nfc_media/`, env-overridable), **irmã de `UPLOAD_FOLDER`, nunca dentro dela** —
  mesmo motivo da feature 205 (`VIRTUAL_VIDEO_FOLDER`): a rota `/uploads/<path>` exige login
  (`app/__init__.py:733`) e a página `/nfc/<code>` é pública, sem sessão; o arquivo só sai por
  `GET /api/nfc/<code>/entregas/<id>/media`, que revalida tag ativa + entrega ativa a cada
  requisição (`conditional=True` → suporte a `Range`/`206`, essencial pro vídeo tocar no
  celular). Extensão aceita SEMPRE por `app.storage.extension_of` sobre o nome do arquivo
  (nunca `Content-Type`): `NFC_DELIVERY_VIDEO_EXTENSIONS` = `.mp4`/`.mov`/`.webm`/`.m4v`
  (`app/constants.py`); limite `NFC_DELIVERY_VIDEO_MAX_BYTES` = 250 MB (espelha
  `VIRTUAL_VIDEO_MAX_BYTES` da 205). Nome no disco é sempre `<uuid4>.<ext>` — nunca o nome
  original enviado (evita path traversal e colisão).

### 2.3 Talentos e Casting

| Tabela | Model | Destaques | FKs |
|---|---|---|---|
| `talents` | `Talent` | `full_name`, `artistic_name`, `phone`, `email_contact`, `birth_date`, `status` (`pending`\|`active`, indexado), `source`, `tags`, `skills`, medidas (`height_cm`, `clothing_size_top/bottom`, `shoe_size`), `passport_status`, `rg`, `cpf` (unique, nullable — estrangeiro grava `NULL`), `is_foreigner`, `pix_key`/`pix_key_secondary`, fotos (`photo_face_path`, `photo_full_path`, `doc_photo_path`), CNH, dados de carro, `notes`, `warning_level`, credenciais do portal (`password_hash`, `password_reset_token`, `terms_accepted_at`), confirmação de email da 219 (`email_verified_at`, `email_verify_token` **unique**, `email_verify_sent_at`) | 1:N `media_items` |
| `email_bounces` | `EmailBounce` | devoluções de email lidas por IMAP (feature 219). `message_id` **unique** = idempotência da varredura; `email`, `kind` (`caixa_cheia`\|`endereco_invalido`\|`dominio_invalido`\|`bloqueado`\|`outro`), `is_permanent` (`Action: failed` vs `delayed`), `status_code` (RFC 3463), `diagnostic`, `occurred_at`, `resolved_at`/`resolved_by_id`. **Só grava endereço que casa com talento/usuário** — devolução de contato alheio é descartada. Índices em `email`, `talent_id`, `resolved_at` | `talent_id`, `user_id`, `resolved_by_id` |
| `talent_media` | `TalentMedia` | mídia do portfólio do talento | `talent_id` |
| `event_ratings` | `EventRating` | avaliação de talento por evento | `event_id`, `talent_id` |
| `event_sub_ratings` | `EventSubRating` | notas por critério/sujeito | `rating_id`, `subject_talent_id` |
| `event_rating_versions` | `EventRatingVersion` | versionamento das avaliações | `rating_id` |

### 2.4 Figurino

| Tabela | Model | Destaques | FKs |
|---|---|---|---|
| `figurino_sheets` | `FigurinoSheet` | `character_name`, `character_name_norm` (lowercase sem acentos), `photo_filename`, `pieces` (JSON `[{name, qty}]`), **`quantity`** (feature 235 — quantos figurinos IGUAIS existem; padrão 1, 0 = ficha de figurino ainda não produzido; **não confundir com o `qty` de dentro de `pieces`**, que é "2 luvas" dentro de UM figurino), `tags` (JSON `["anjo","natal"]`, feature 183), `notes`, campos de sync do Drive (`drive_file_id` unique, `drive_url`, `thumbnail_url`, `last_synced_at`) | referenciada por `event_roles.figurino_sheet_id` e `catalog_characters.figurino_sheet_id` |
| `figurino_missing_dismissals` | `FigurinoMissingDismissal` | descarte de alerta "personagem sem ficha"; guarda os `event_role_ids` cobertos (JSON) — um `EventRole` novo faz o alerta reaparecer | `dismissed_by`→`users` |

Properties úteis: `pieces_list`, `pieces_count`, `tags_list`, `photo_url` (aceita URL absoluta,
caminho `/uploads/figurino_photos/...` ou fallback para `thumbnail_url` do Drive).

#### 2.4.1 Produção de Figurinos (feature 225) e Pedido de Compra (225c)

`figurino_sheets` descreve o figurino **pronto**; `special_expenses` registra o dinheiro **depois**
que saiu. Estas três tabelas são o que existe no meio — o trabalho de produzir.

| Tabela | Model | Destaques | FKs |
|---|---|---|---|
| `figurino_producoes` | `FigurinoProducao` | `title`, `description`, `status` (`solicitado`\|`aprovado`\|`em_producao`\|**`comprado`**\|`pronto`\|**`recebido`**\|`cancelado`), **`kind`** (`producao`\|`manutencao`, 225b \| **`compra`**, 225c), **`severity`** (`impede_uso`\|`pode_esperar`, só em manutenção), `quantity`, `due_date`, `estimated_cost`, `approved_at`, `done_at`, `cancelled_at`, `cancellation_reason`, `google_event_id` (o compromisso do prazo na agenda) | `event_id`→`calendar_events` (**SET NULL**), `figurino_sheet_id`→`figurino_sheets` (**SET NULL**), `requested_by_id`→`users`, `responsible_id`/`approved_by_id`→`users` (**SET NULL**) |
| `figurino_producao_anexos` | `FigurinoProducaoAnexo` | `kind` (`foto`\|`orcamento`), `file_path`, `original_name`, `caption`; `supplier_name`/`amount` só em `orcamento` (para comparar propostas) | `producao_id`→`figurino_producoes` (**CASCADE**), `uploaded_by_id`→`users` (SET NULL) |
| `figurino_producao_logs` | `FigurinoProducaoLog` | histórico narrativo no formato de `EventLog` (`actor_name`, `actor_role`, `message`) + `photo_path` e `status_from`/`status_to` | `producao_id`→`figurino_producoes` (**CASCADE**) |

`special_expenses.figurino_producao_id` (**SET NULL**) é o vínculo com o dinheiro.

**Invariantes.**

- **`SET NULL` para fora, `CASCADE` para dentro.** Excluir o evento não apaga o pedido; apagar o
  pedido não apaga o gasto (o dinheiro saiu de verdade). Anexos e histórico, sim, vão junto.
- **`total_gasto` conta só gasto `aprovado`** — mesmo recorte da DRE.
- **`prazo_efetivo`** cai na data do evento quando ninguém informou `due_date`.
- **O compromisso no Google carrega `extendedProperties.private.manto_kind`**, e `sync_events`
  pula todo item que a tenha (`_is_manto_task_item`). Sem isso o prazo viraria um `CalendarEvent`
  fantasma: o calendário é o mesmo dos shows e o sync importa tudo que encontra.
- **`CALENDAR_SUPPRESS_INVITES`** (`config._suppress_calendar_invites`) impede um processo local
  de escrever na agenda real — `manto_local` traz o token de produção e o calendário é fixo. A
  trava irmã da feature 303, **`CALENDAR_SUPPRESS_EVENT_WRITES`**
  (`config._suppress_calendar_event_writes`; escape `CALENDAR_ALLOW_LOCAL_EVENT_WRITES=true`), cobre
  **só** estas escritas: a devolução de evento marcado ao Google e, desde a feature 306, a remoção
  do Google no cancelamento (os dias e os ensaios do ato, `cancel_ops._remover_do_google`;
  travada, o ato cancela no sistema e só avisa na tela) — ver §5.4. Desde a 310 cobre também o
  evento de venda da loja virtual (criar na venda, apagar no cancelamento de pedido pago; §3.13.4).
- **O fluxo depende do tipo** (225b): `FIGURINO_PROD_FLUXOS` define a ordem por `kind` e
  `producao_ops._transicoes_do_fluxo` **deriva** as transições dela — nunca escrever duas
  tabelas. Manutenção pula `aprovado`; nem SUPERADMIN consegue aprovar uma.
- **Manutenção exige `figurino_sheet_id` e `severity`.** É sempre sobre uma peça que existe, e a
  gravidade é o que decide se ela pode ir para o próximo evento.
- **`alertas_por_ficha()` é a fonte única do aviso**, consumida por `figurino_ops.list_sheets`
  (lista de Figurinos) e por `agenda_read` (elenco do evento) — uma consulta por tela, não uma
  por ficha. Manutenção resolvida sai do dicionário e o aviso some sozinho.
- **`kind="compra"` é o Pedido de Compra (225c)** — mesma tabela, terceiro fluxo:
  `solicitado → aprovado → comprado → recebido`. **Sem migration**: `kind` e `status` são
  `String(20)` sem CHECK, e todo o resto (prazo, responsável, histórico, anexos, vínculo com
  Gasto Extra, convite na agenda) já existia. Ficha e evento são **opcionais** — a compra pode
  não ter nada a ver com figurino (tinta de cenário, material de escritório).
- **`comprado` está em `FIGURINO_PROD_ABERTOS`**: o dinheiro saiu, mas a coisa não chegou, e é
  esse intervalo que se perde hoje. O estado final feliz de cada tipo é o **último do fluxo**
  (`_fluxo_de(p)[-1]`) — é dele que sai o carimbo de `done_at`, para não ser preciso listar
  estados finais em dois lugares.
- **`pode_executar_pedido(user, p)`** abre a execução ao **responsável pela própria compra**,
  além de FIGURINO/SA. Sem isso um pedido entregue ao Comercial travaria em "aprovado" para
  sempre. Vale **só** em `kind="compra"`; produção e manutenção continuam sendo da oficina.
- **Aprovar continua sendo só de SUPERADMIN**, inclusive na compra — é o único ponto em que
  alguém olha o dinheiro antes de sair.
- **`responsaveis_elegiveis(kind)`**: em compra devolve a equipe interna inteira (`pode_abrir`);
  nos outros tipos, só FIGURINO/SUPERADMIN.
- **Compra sem dono avisa só o SUPERADMIN** (`equipe_figurino(kind)`) e entra na caixa de
  entrada do setor apenas para quem aprova (`resumo_setor`) — mandar tinta de cenário para a
  costureira transformaria o aviso em ruído.

### 2.5 Catálogo (vitrine pública + gerenciador interno)

| Tabela | Model | Destaques | FKs |
|---|---|---|---|
| `catalog_items` | `CatalogItem` | **Tema** — `wp_product_id` (unique, dedupe da importação WordPress), `name`, `slug` (unique), `short_description_html`, `tags` (JSON), `is_active`, `imported_at`, **`video_url`** (feature 185 — Drive/MP4/Vimeo) | M:N `categories`; 1:N `images`, `characters` |
| `catalog_characters` | `CatalogCharacter` | **Personagem filho** (feature 185) — `name`, `slug` (unique, prefixado pelo slug do Tema), `photo_url`, `video_url`, `position`, `is_active`. Cada linha é uma **aparição**: duas linhas com o MESMO `figurino_sheet_id` são o mesmo personagem em temas diferentes (feature 235 — a ficha é a identidade), e duas no mesmo tema são dois performers do mesmo figurino (caso "Astronauta 1"/"Astronauta 2"). Sem ficha, o personagem existe só dentro do tema dele | `catalog_item_id`→`catalog_items` (**ON DELETE CASCADE**), **`figurino_sheet_id`→`figurino_sheets` (ON DELETE SET NULL)**, **`own_item_id`→`catalog_items` (UNIQUE, ON DELETE SET NULL)** |
| `catalog_item_images` | `CatalogItemImage` | `url`, `original_url`, `position` (**posição 0 = capa**, usada no Open Graph), `file_size_bytes` | `item_id` |
| `catalog_categories` | `CatalogCategory` | `name` (unique), `slug` (unique) | — |
| `catalog_item_categories` | *(association)* | PK composta | `item_id`, `category_id` |
| `catalog_conferencias` | `CatalogConferencia` | **Conferência de personagens (feature 360)** — uma linha por item lido: `tipo_lido`/`tipo` (`tema`·`dupla`·`avulso`·`generico`, CHECK), `nota`, `acao`, `grupo`, `observacao`, `lote`, `conferido_em` (UTC; NULL = a conferir). O par `*_lido`/`*_sugerida` é o que a leitura propôs e nunca muda; o irmão sem sufixo é o decidido. **Não altera o catálogo.** | `catalog_item_id`→`catalog_items` (**UNIQUE**, **ON DELETE CASCADE**), `ficha_sugerida_id`/`ficha_id`→`figurino_sheets` (SET NULL), `conferido_por_id`→`users` (SET NULL) |
| `catalog_conferencia_personagens` | `CatalogConferenciaPersonagem` | personagem proposto: `origem` (`leitura`·`manual`), `nome_lido`/`nome`, `recorte` (JSON `[x, y, largura, altura]` em % da foto, lido por `recorte_list`), `foto_largura`/`foto_altura`, `aviso`, `sem_foto_lido`/`sem_foto`, `decisao` (`criar`·`nao_criar`), `observacao`, `position` | `conferencia_id`→`catalog_conferencias` (CASCADE), `imagem_id`→`catalog_item_images` (SET NULL), `ficha_sugerida_id`/`ficha_id`→`figurino_sheets` (SET NULL) |

> **`catalog_characters.own_item_id` (feature 209, `app/models.py:1915`)** aponta para o `CatalogItem`
> que **é** a página própria deste personagem (caso "Coelho Branco" dentro do tema Alice). `NULL` = o
> personagem só existe no elenco do Tema; preenchido = ele tem página própria de catálogo. É UNIQUE —
> um item só pode ser página de um personagem. Relacionamento `own_item` com backref `as_character`.
>
> ⚠️ **Com isso `CatalogItem` passou a ter DOIS FKs vindos de `CatalogCharacter`**
> (`catalog_item_id` e `own_item_id`). Sem `foreign_keys` explícito nos relacionamentos o mapper
> quebra no boot com `AmbiguousForeignKeysError` — ver o comentário em `app/models.py:1853`.

> **`catalog_characters.figurino_sheet_id` é a coluna que materializa o vínculo bidirecional
> Catálogo ↔ Figurino** (feature 186). Não existe coluna espelho do lado de `figurino_sheets` — o
> "personagem vinculado" de uma ficha é derivado por busca inversa nessa mesma coluna.

### 2.6 Financeiro

| Tabela | Model | Destaques | FKs |
|---|---|---|---|
| `commission_payments` | `CommissionPayment` | `event_title` (**cópia**, sobrevive à exclusão do evento), `sale_date`, `payable_from` (EducaManto: só entra no ciclo após a realização), `amount` (`Numeric(12,2)`, **pode ser negativo** = estorno ou ajuste), `status` (`a_pagar`\|`no_banco`\|`pago`\|`cancelado`), `paid_at`, `notes`. **Feature 306**: linha paga ou no banco nunca é reescrita; quando o valor devido muda depois dela (cancelamento com retido, correção da venda do cancelado, corte de dia, exclusão), nasce um **ajuste** — linha nova `a_pagar`, positiva ou negativa, com `original_id` na liquidada, `sale_date` = `payable_from` = o primeiro repasse aberto do beneficiário (`DIA_DO_REPASSE` = 5) e o motivo no prefixo de `notes` (`MOTIVOS_AJUSTE_COMISSAO`, `app/constants.py`). O ajuste continua ligado ao evento; só a exclusão deixa a linha sem evento (o estorno **órfão**). **Feature 338**: `source` (`String(30)` nullable) — `NULL` = a comissão do evento (vendedor, ou responsável EducaManto), `vendedor_educamanto` = a comissão do vendedor EducaManto, segunda linha no mesmo evento; cada trilha se sincroniza (`_sync_commission_payment` é a casca das duas) e se reconcilia (`reconciliar_comissao_do_cancelado(…, fonte=)`) sozinha; o ajuste e o estorno herdam a fonte. Índices em `seller_id`, `event_id`, `status` | `event_id`→`calendar_events` (nullable), `seller_id`→`users`, `original_id`→`commission_payments` (auto-referência do estorno e do ajuste) |
| `salary_history` | `SalaryHistory` | `salary`, `payment_type` (`semanal`\|`quinzenal`\|`comissao`), `start_date`, `end_date` (`NULL` = vigente) | `user_id` |
| `salary_payments` | `SalaryPayment` | `due_date`, `amount`, `payment_status`, `paid_at`, `month_ref` (`YYYY-MM`); **UNIQUE (`user_id`,`due_date`)**; `advance_amount`/`advance_proof` são legado migrado para `salary_advances` | `user_id`, `salary_history_id` |
| `salary_advances` | `SalaryAdvance` | adiantamentos (N por pagamento) — reduzem o líquido a pagar, **não** o custo de salário do balanço | `salary_payment_id` |
| `special_expenses` | `SpecialExpense` | gastos extras com fluxo de aprovação e reembolso a funcionário. `CATEGORIES`: Figurino, Escritório, Marketing, Manutenção, **Devolução a cliente** (224, `CATEGORY_DEVOLUCAO`), **Multa de cancelamento** (306, `CATEGORY_MULTA_CANCELAMENTO`) e Outros — categoria fora da lista vira "Outros" na primeira edição em Gastos Extras. `disbursement_type` ∈ `reembolso`\|`fornecedor`\|`cliente`. **Feature 306**: a devolução e a multa do cancelamento nascem **aprovadas** pelo `cancel_ops`, nunca por `create_expense`. A devolução se reconhece pela categoria, pelo evento e pela aprovação (`cancel_ops.filtro_devolucao`), não pelo `disbursement_type`; a de evento cancelado sai dos gastos extras da DRE (já está descontada no retido) e fica **travada** em Gastos Extras (§3.7). A multa é uma por escalação, `fornecedor`, a pagar ao artista (nome e `Talent.pix_key`), ligada ao dia, e conta como gasto do mês da `expense_date` (o dia do ato, ou o do lançamento depois dele). **Feature 352**: `fornecedor_id` liga o gasto a fornecedor ao cadastro (`supplier_name` = nome do cadastro; `supplier_pix` fica o do lançamento); devolução e multa nunca ligam | `created_by_id`, `approved_by_id`, `reimburse_user_id`, `event_id`, `fornecedor_id`→`fornecedores` (SET NULL) |
| `fornecedores` | `Fornecedor` | **Feature 352** — cadastro que preenche o gasto extra. `nome`, `nome_normalizado` (**UNIQUE**: sem acento, minúsculas, pontuação vira espaço — `fornecedor_ops.normalizar_nome`), `pix`, `categoria_padrao` (das cinco escolhíveis), `ativo` (arquivado some das sugestões), `created_at`/`updated_at` UTC. Nasce da importação (migration `f352a1b2c3d4`, `criado_por_id` nulo), do gasto ou da tela do Financeiro | `criado_por_id`→`users` (SET NULL) |
| `gasto_parcelas` | `GastoParcela` | **Feature 353** — as parcelas do pagamento de um gasto extra: `numero` (1..N pela data, **UNIQUE** com o gasto), `data` (quando sai na Planilha), `valor` (`Numeric(10,2)`, **CHECK > 0**), `payment_status` (`nao_pago`\|`no_banco`\|`pago`, marcado na Planilha). Com parcelas, `special_expenses.amount` = soma e `payment_status` = derivado (`parcela_ops.situacao_derivada`); a DRE segue a `expense_date`. Não parcelam: sem desembolso, devolução, multa, `paid_at_creation` e o reembolso do auditor de marketing | `special_expense_id`→`special_expenses` (**CASCADE**) |
| `alteracoes_de_cache` | `AlteracaoDeCache` | **Feature 368** (migration `f368a1b2c3d4`, aditiva) — uma linha por mudança em vaga que estava `no_banco`/`pago`: `tipo` (`valor_alterado`\|`pessoa_trocada`\|`pessoa_tirada`\|`vaga_excluida`), `situacao` (a de **antes**), `personagem`, `evento_titulo`/`evento_data` (cópias), `valor_antes`/`valor_depois` (`Numeric(10,2)`), `talento_antes_*`/`talento_depois_*` (id + nome copiado), `autor_id`/`autor_nome`, `criado_em` (SP), `conferido_em`/`conferido_por` (NULL = pendente). Índice parcial `ix_alteracoes_de_cache_pendentes (criado_em) WHERE conferido_em IS NULL`. Sem relationship com `EventRole`: a exclusão da vaga anula `event_role_id` pelo banco. Núcleo: `app/financeiro/alteracao_cache_ops.py` | `event_role_id`, `event_id`, `talento_*_id`, `autor_id`, `conferido_por` — todas `ON DELETE SET NULL` |
| `diferencas_de_cache` | `DiferencaDeCache` | **Feature 383** (migration `f383a1b2c3d4`, aditiva) — o que falta pagar de uma vaga cujo cachê subiu depois de ir ao banco: `valor` (`Numeric(10,2)`, sempre > 0), `payment_status` (`nao_pago`\|`no_banco`\|`pago`), `aprovada_em`/`aprovada_por`/`aprovada_por_nome` (NULL = aguardando aprovação), cópias `talento_nome`, `personagem`, `evento_titulo`, `evento_data`, `autor_id`/`autor_nome`, `criado_em`/`atualizado_em` (SP). Índices `ix_diferencas_de_cache_event_role_id`, `ix_diferencas_de_cache_evento_data` e o único parcial `uq_diferencas_de_cache_aberta_por_vaga (event_role_id) WHERE payment_status = 'nao_pago'` (uma aberta por vaga). Núcleo: `app/financeiro/diferenca_cache_ops.py` | `event_role_id`, `event_id`, `talento_id`, `aprovada_por`, `autor_id` — todas `ON DELETE SET NULL` |
| `cobrancas_de_material` | `CobrancaDeMaterial` | **Feature 399** (migration `f399a1b2c3d4`, aditiva) — a cobrança de um material perdido ou danificado contra a ficha de artista: `material`, `tipo` (`perdido`\|`danificado`), `valor` (`Numeric(12,2)`, > 0), `forma` (`desconto_cache`\|`pagamento_direto`), `valor_por_cache` (NULL = o cachê inteiro), `observacao`, `fotos` (JSON de caminhos em `/uploads`), cópias `talento_nome`, `evento_titulo`, `evento_data`, `autor_id`/`autor_nome`, `aprovada_em`/`aprovada_por`/`aprovada_por_nome` (NULL = aguardando aprovação), `cancelada_em`/`cancelada_por`/`cancelada_por_nome`/`cancelamento_motivo`, `ciente_em` (o "Estou ciente" do Portal), `criado_em`/`atualizado_em` (SP). **A situação não é gravada**: sai de `aprovada_em`, `cancelada_em` e do saldo. Núcleo: `app/financeiro/cobranca_material_ops.py` | `talento_id`, `event_id`, `autor_id`, `aprovada_por`, `cancelada_por` — todas `ON DELETE SET NULL` |
| `cobranca_material_lancamentos` | `CobrancaMaterialLancamento` | **Feature 399** — o que já quitou a cobrança: `tipo` (`desconto` = saiu de um cachê; `pagamento` = pagamento direto), `valor` (> 0), `data`, `comprovante` (só no pagamento), cópias `evento_titulo`, `evento_data`, `personagem`, `autor_id`/`autor_nome`, `criado_em`. Único parcial por (`cobranca_id`, `event_role_id`) `WHERE event_role_id IS NOT NULL` (um desconto de cada cobrança por vaga). O desconto **previsto** não tem linha aqui: é calculado na leitura | `cobranca_id` (`ON DELETE CASCADE`); `event_role_id`, `event_id`, `autor_id` (`ON DELETE SET NULL`) |
| `valores_fechados` | `ValorFechado` | **Feature 401** (migration `f401a1b2c3d4`, aditiva) — o pacote de uma data especial: `nome`, `inicio`/`fim` (até 62 dias; só sugerem eventos), `data_pagamento` (NULL = o último evento de cada pessoa), `criado_por_nome`, `criado_em`/`atualizado_em` (SP) | `criado_por`→`users` (SET NULL) |
| `valores_fechados_pessoas` | `ValorFechadoPessoa` | **Feature 401** — o combinado com a pessoa: `valor` (`Numeric(10,2)`, **CHECK > 0**), `observacao` (a pessoa vê), `divisao_manual`, `casas` (vagas no último salvar, para o aviso). **UNIQUE** (`valor_fechado_id`, `talent_id`). O `id` é o do item na Planilha. A situação não é gravada: sai das vagas. Em `event_roles`: `valor_fechado_pessoa_id` (SET NULL, índice; não nulo = vaga coberta, e `cache_value` é a parte dela) e `valor_fechado_origem` (`criada`\|`escalada`\|NULL: o que desfazer ao desmarcar) | `valor_fechado_id`→`valores_fechados` (**CASCADE**), `talent_id`→`talents` (**sem `ondelete`**), `autor_id`→`users` (SET NULL) |
| `recurring_expenses` | `RecurringExpense` | contas recorrentes | `created_by_id` |
| `recurring_expense_entries` | `RecurringExpenseEntry` | parcelas geradas da conta recorrente | `recurring_id`, `filled_by_id` |
| `contas_recebimento` | `ContaRecebimento` | feature 318: as contas da empresa que recebem de cliente (Inter MEI, Inter Prime, InfinitePay Prime, Cora Monta), semeadas **sem número**; `numero_conta` (UNIQUE) é o "na conta …" do aviso do Inter, preenchido pelo Superadmin em `/pix` — número de conta não vai para o repositório | — |
| `pix_recebidos` | `PixRecebido` | feature 318: um aviso "Pix recebido" lido da caixa por linha (`message_id` UNIQUE = idempotência; o corpo do e-mail **não** é guardado). `estado`: `novo` · `ligado_auto` · `ligado_confirmado` · `para_conferir` · `sem_venda` · `conta_propria` · `ignorado` · `nao_entendido`; `tipo_sugestao` `venda`\|`repasse_infinitepay`; `candidatos`/`descartados`/`pagamentos_extra` em JSON; `autenticado` = DKIM do Inter aprovado pelo `mx.google.com`; `recebido_em` em horário de parede de SP | `conta_id`, `event_payment_id` (UNIQUE, SET NULL), `decidido_por_id` |
| `links_cartao` | `LinkCartao` | feature 382 (migration `f382a1b2c3d4`): um link de cartão da InfinitePay por linha, ligado ao **principal** da venda. `order_nsu` (`venda-<id do evento>-<hex>`, UNIQUE: é o que volta no aviso), `chave` (UNIQUE, a do toque: dois toques, um link), `valor` (o que a Manto recebe; CHECK > 0), `situacao` (`aguardando` · `pago` · `cancelado`; "vencido" é calculado na leitura por `valido_ate`), `payment_url`, `valido_ate`, `criado_em`, `cancelado_em`; do pagamento: `pago_em`, `valor_pago` (com a taxa da cliente), `parcelas`, `forma`, `transaction_nsu` (UNIQUE: o mesmo pagamento não entra duas vezes), `invoice_slug`, `receipt_url`; `pendencia` (`pago_apos_cancelar` · `pago_apos_vencer` · `evento_cancelado` · `acima_do_que_falta`); datas em horário de parede de SP | `event_id` (CASCADE), `criado_por_id`, `cancelado_por_id` (SET NULL), `pagamento_id` (UNIQUE, SET NULL → `event_payments`), `repasse_pix_id` (SET NULL → `pix_recebidos`: o repasse que este link já explicou) |

### 2.7 Clientes, Formulários, Feedback e Orçamento

| Tabela | Model | Destaques | FKs |
|---|---|---|---|
| `clients` | `Client` | cadastro comercial; identidade = `phone` normalizado (`NOT NULL UNIQUE`, só dígitos com DDI). `source` ∈ `kommo_import` \| `manual` \| `whatsform_import` (feature 193) \| `conversa` (feature 333: a ficha criada
pela conversa; balde próprio em `client_metrics`) | 1:N `events` |
| `form_responses` | `FormResponse` | respostas dos formulários públicos de pré-contrato (`form_type` ∈ `comum` \| `corporativo`) **e** o histórico do WhatsForm importado na feature 193. **Feature 298**: encerramento em `closed_reason` (`desistiu` \| `repetido` \| `preenchido_errado` \| `teste` \| `outro`), `closed_note` (≤ 300, obrigatória em `outro`), `closed_by_id`, `closed_at` (UTC ingênuo, como `created_at`); índice parcial `ix_form_responses_sem_destino` (`created_at` onde `event_id IS NULL AND closed_at IS NULL`). Invariante: `closed_at IS NOT NULL ⇒ event_id IS NULL` | `client_id`, `event_id` (ambos indexados e nullable); `closed_by_id` (`users`, `SET NULL`); `client_link_source` (feature 266: `auto_phone` \| `manual` \| `NULL`, espelha `event_link_source`; 298: `evento` quando a cliente veio do evento ligado) |
| `form_response_dismissed_events` | `FormResponseDismissedEvent` | **Feature 298**: sugestão "parece ser este evento" descartada — o par nunca volta (definitivo, decisão do dono). `UNIQUE(form_response_id, event_id)`; **sem backref** de propósito (as exclusões de evento e de formulário contam com o `ON DELETE CASCADE`) | `form_response_id` e `event_id` (`CASCADE`), `dismissed_by_id` (`SET NULL`) |
| `form_field_definitions` | `FormFieldDefinition` | editor de campos dos formulários (ordem, tipo, obrigatoriedade) | — |
| `client_feedbacks` | `ClientFeedback` | avaliação pública da cliente via `feedback_token` do evento | `event_id` |
| `orcamento_history` | `OrcamentoHistory` | histórico da calculadora de orçamento (vira `calendar_events.orcamento_history_id`) | `user_id`; `client_id` → `clients` (feature 333, `SET NULL`: a ficha do primeiro envio pela conversa, nunca trocada por envio seguinte); `conversa_id` → `conversas` e `origem_contato_id` → `conversa_anuncios` (feature 348, `SET NULL`: a conversa do primeiro envio e o contato de origem congelado) |

#### Estado do banco de leads (pós-feature 193)

A base comercial tem **duas origens históricas** consolidadas na mesma tabela `clients`, mais o
cadastro manual do dia a dia:

Números de **produção**, medidos após a carga de 2026-07-28:

| `clients.source` | Volume | Origem |
|---|---|---|
| `kommo_import` | 5.492 | CSV do Kommo CRM (feature 094) |
| `whatsform_import` | 665 | Histórico do WhatsForm (feature 193) |
| `manual` | 41 | Cadastro pela ficha do cliente |
| **Total** | **6.198** | |

`form_responses` foi para **1.473** linhas (1.374 `comum` + 99 `corporativo`): as 28 respostas
nativas do formulário do Manto mais as **1.445 respostas históricas do WhatsForm**
(2023-09-04 a 2026-07-09), carregadas pelo script CLI
`scripts/db/import_whatsform_history.py`.

> A mesma carga rodou antes contra `manto_local` (cópia mais antiga) e criou **693** clientes em
> vez de 665: a produção já tinha mais clientes cadastrados, então 28 linhas casaram com cliente
> existente em vez de criar duplicata. Diferença de volume entre os dois ambientes é esperada —
> o que não muda é o total de 1.445 respostas.

Pontos que valem para quem for ler esses dados:

- **Deduplicação em 2 níveis** — telefone normalizado (`normalize_phone` de
  `app/clientes/importer.py`, fonte única) e, na sequência, CPF/CNPJ com comprimento válido
  (11/14 dígitos). Documentos truncados/digitados errado ficam gravados em `cpf` mas **não**
  deduplicam. Das 1.445 respostas, 767 caíram em cliente que já existia (majoritariamente base
  Kommo) e 665 criaram cliente novo.
- **Cliente existente nunca é sobrescrito** — a carga só preenche colunas que estavam nulas
  (`email`, `cpf`, `cnpj`, `company`, `address`, `phone_display`): 415 clientes foram
  completados assim. `name` jamais é alterado.
- **32 respostas ficam com `client_id` nulo** (13 novas da carga + 19 anteriores): a linha não
  tinha telefone normalizável e `clients.phone` é `NOT NULL UNIQUE`. Elas aparecem normalmente
  em `/formularios` e podem ser associadas à mão pela tela.
- **Padrão B2B dos corporativos** — `contact_name`/`clients.name` das planilhas corporativas
  seguem `"Nome do Responsável (Empresa)"` (ex.: `Priscila da Silva (OCESP)`), com o WhatsApp de
  quem preencheu, não o telefone fixo da empresa. A razão social completa fica em
  `clients.company`.
- **`created_at` é histórico**, não a data da carga — tanto nas respostas quanto nos clientes
  criados por ela, para a base refletir a linha do tempo real de captação.
- **`FormResponse.data`** foi montado no mesmo formato da feature 123
  (`[{"secao", "campos": [[chave, rótulo, valor], …]}]`), com as colunas de controle do
  WhatsForm (`Response`, `Time`, `Delivered to`) removidas e as chaves-sistema (`cpf`, `cnpj`,
  `endereco_contratante`, `endereco_empresa`) preservadas — então
  `formularios_ops.fill_client_from_response` continua funcionando nessas respostas.
- **Conversas — WhatsApp** (feature 325, migration `e325a7c1d9f2`, aditiva). Horário: **UTC ingênuo** nas quatro
  tabelas (a API serializa com `+00:00`). Campos e máquinas de estado em `specs/325-crm-whatsapp-fundacao/data-model.md`.
  - `whatsapp_avisos`: o POST cru da Meta (`corpo` Text ≤ 256 KB), com `estado` `pendente` → `processando` →
    `processado`/`descartado`, `tentativas`, `tentado_em` (resgate do processando parado) e `erro`.
  - `conversas`: um contato num canal. `UNIQUE(canal, contato_id)` (`uq_conversas_canal_contato`). `contato_id` é o
    `wa_id` como veio ou, sem ele, o BSUID. Também `contato_bsuid`, `telefone` (com o nono dígito, a forma de
    `clients.phone`), `nome_perfil`, `client_id` → `clients` (SET NULL), `ultima_recebida_em` (base da janela de 24 h),
    `ultima_mensagem_em`, `ultima_previa` e `nao_lidas` (da equipe).
  - `conversa_mensagens`: `conversa_id` (CASCADE), `direcao`, `tipo`, `texto`, `externo_id` (wamid,
    `uq_conversa_mensagens_externo_id`), `chave_envio` (`uq_conversa_mensagens_chave_envio`), `situacao`,
    `erro_codigo`, `erro_motivo`, `autor_id` → `users` (SET NULL), `origem`
    (`contato`/`plataforma`/`celular`/`outro`), `modelo_nome`, `resposta_a`, `dados` (item cru) e `momento`.
  - `conversa_midias`: `mensagem_id` (CASCADE, UNIQUE), `externo_id` (id da mídia na Meta), `mime`, `tamanho`,
    `nome_original`, `caminho` (relativo a `CONVERSAS_MEDIA_FOLDER`) e `estado` `pendente`/`guardada`/`falhou`.
- **Conversas em equipe** (feature 328, migration `f328b2d4e6a1`, aditiva sobre `e325a7c1d9f2`; UTC ingênuo). Detalhe
  em `specs/328-crm-equipe-na-caixa/data-model.md`.
  - `conversas` ganha `responsavel_id` → `users` (SET NULL, index; nulo = fila livre), `assumida_em` (a vez do
    responsável atual: é a identidade do aviso de transferência) e `aguardando_desde` (index; a primeira mensagem da
    cliente ainda sem resposta; nulo = ninguém esperando).
  - `conversa_notas`: `conversa_id` (CASCADE), `autor_id` → `users` (SET NULL), `texto` (1–2.000) e `created_at`. Só se
    acrescenta.
  - `respostas_rapidas`: `titulo` (80; único sem caixa, índice `uq_respostas_rapidas_titulo` em `lower(titulo)`),
    `atalho` (30, opcional, minúsculas, sem "/" nem espaço; `uq_respostas_rapidas_atalho`), `texto` (≤ 4.096, pode ter
    `{nome}`), `criado_por_id`/`alterado_por_id` → `users` (SET NULL) e horários.
- **Instagram Direct** (feature 330, migration `a330c4e8f1b2`, aditiva sobre `f328b2d4e6a1`). Detalhe em
  `specs/330-crm-instagram-direct/data-model.md`.
  - `conversas` ganha `usuario` (o @usuário do Instagram, sem a arroba) e `perfil_em` (UTC, a última busca do
    perfil). No canal `instagram`, `contato_id` é o IGSID e `telefone`/`client_id` ficam vazios.
  - `conversa_mensagens.externo_id` e `resposta_a` vão para 255: o `mid` do Instagram passa de 128. O anexo n de
    uma mensagem usa `"{mid}#{n}"`, e a reação usa `"reacao:{mid}:{ts}:{acao}"`. O eco de outro app tem
    `origem = outro`.
  - O aviso cru do Instagram mora na mesma `whatsapp_avisos` (`"object": "instagram"`).
- **Avisos no celular** (feature 332, migration `b332d5f7a9c1`, aditiva sobre `a330c4e8f1b2`). Detalhe em
  `specs/332-crm-avisos-no-celular/data-model.md`.
  - `push_assinaturas`: um aparelho com os avisos ligados. `user_id` → `users` (CASCADE, indexado), `endpoint`
    (Text, `uq_push_assinaturas_endpoint`: o mesmo navegador registrado de novo fica com quem registrou por
    último), as chaves do aparelho `p256dh` (255) e `auth` (64), `navegador` (User-Agent, 255) e os horários
    `created_at`/`ultimo_aviso_em`. Apagado quando o serviço de avisos responde 404/410. Desde a 376 o aparelho
    pode ser também de quem tem jornada (lembretes do ponto); quem recebe cada aviso é decidido na entrega, pelo
    público do aviso (§3.13.7).
- **Orçamento pela conversa** (feature 333, migration `c333e1a5b7d9`, aditiva sobre `b332d5f7a9c1`). Detalhe em
  `specs/333-crm-orcamento-na-conversa/data-model.md`.
  - `orcamento_envios`: cada orçamento mandado pela conversa. `orcamento_id` e `conversa_id` (CASCADE, indexados),
    `autor_id` (SET NULL), `chave_envio` (64, `uq_orcamento_envios_chave`: a chave do pedido; as partes usam
    `{chave}:n` e `{chave}:pdf` em `conversa_mensagens`), `texto_mensagem_id` e `pdf_mensagem_id` (SET NULL) e
    `created_at` (UTC).
  - `conversas.ficha_manual` (Boolean, `server_default false`): a ficha (ou a falta dela, depois de "Remover
    vínculo") foi escolhida à mão; a ligação automática pelo telefone não age.
  - `orcamento_history.client_id` (SET NULL, indexado).
- **Origem do anúncio** (feature 334, migration `d334b2c4e6f8`, aditiva sobre `c333e1a5b7d9`). Detalhe em
  `specs/334-crm-origem-do-anuncio/data-model.md`.
  - `conversa_anuncios`: cada contato pelo anúncio (ou publicação) da Meta, do `referral` do aviso. `conversa_id`
    (CASCADE, indexado), `canal`, `chave` (255, `uq_conversa_anuncios_chave`: o wamid/mid ou
    `ref:{igsid}:{timestamp}` na abertura do Instagram sem mensagem), `tipo` (`anuncio` \| `publicacao` \|
    `outro`), `anuncio_id` (64, indexado), `titulo`, `link`, `momento` e `created_at` (UTC).
  - `anuncios_meta`: um por anúncio (`anuncio_id` PK), o que a Graph respondeu (`nome`, `campanha_id`,
    `campanha_nome`), `consultado_em` (vazio = na fila), `erro` e `definitivo` (a Meta disse que não existe: 404
    ou código 803).
  - `clients.anuncio_origem_id`/`anuncio_origem_em` (o primeiro anúncio, nunca sobrescrito) e
    `anuncio_recente_id`/`anuncio_recente_em` (o mais recente, a repescagem). UTC.
- **O comercial mede e fecha** (feature 349, migration `a349c0e1f2a3`, aditiva sobre `d334b2c4e6f8`; as features 348,
  350 e 351 encadeiam na mesma head e são reencadeadas no lote de merge). Só em `conversas`, todas anuláveis, UTC.
  Detalhe em `specs/349-comercial-mede-e-fecha/data-model.md`.
  - Primeira resposta: `primeira_recebida_em` (a mensagem da cliente mais antiga, sem reação; só anda para trás),
    `primeira_resposta_em`, `primeira_resposta_por_id` → `users` (SET NULL; nulo no eco do celular/outro app) e
    `primeira_resposta_origem` (`plataforma` \| `celular` \| `outro`). A migration preenche as conversas que já existem.
  - Perda: `perdida_em` (define "perdida"), `perdida_motivo` (30, lista fechada `MOTIVOS_DE_PERDA`), `perdida_nota`
    (300) e `perdida_por_id` → `users` (SET NULL).
  - Qualificação: `qualificacao` (`qualificada` \| `nao_qualificada`; nulo = segue a pontuação por regras, calculada
    na leitura), `qualificacao_em` e `qualificacao_por_id` → `users` (SET NULL).
  - Lembrete: `lembrar_em` (index `ix_conversas_lembrar_em`) e `lembrar_para_id` → `users` (SET NULL).
- **Origem completa** (feature 348, migration `a348c0d1e2f3`, aditiva sobre `d334b2c4e6f8`). Detalhe em
  `specs/348-origem-completa/data-model.md`.
  - `origem_codigos` (nova): o clique de campanha que chegou ao site. `codigo` (8, `uq_origem_codigos_codigo`: 5
    caracteres de `ABCDEFGHJKMNPQRSTUVWXYZ23456789`), `gclid`/`gbraid`/`wbraid`/`fbclid` (512), `utm_source`,
    `utm_medium`, `utm_campaign`, `utm_content`, `utm_term` (200), `campanha_id` (80: `gad_campaignid` ou
    `utm_id`), `pagina` (só o caminho), `procedencia` (só o host), `created_at` (UTC; vale 90 dias),
    `conversa_id` (SET NULL, indexado: o primeiro uso, por `UPDATE … WHERE conversa_id IS NULL`), `usado_em`,
    `form_response_id` (SET NULL). Nenhum dado pessoal.
  - `conversa_anuncios` ganha `ctwa_clid` (512: o clique do anúncio de WhatsApp, do `referral`; retroativo na
    migration) e `codigo_id` (SET NULL → `origem_codigos`), e o tipo `site` (chave `site:{codigo}`). Os tipos
    `anuncio`, `publicacao` e `site` são os **contatos de origem** de uma venda.
  - `anuncios_meta` ganha `conjunto_id` (64) e `conjunto_nome` (255).
  - `orcamento_history` e `calendar_events` ganham `conversa_id` (SET NULL → `conversas`, indexado) e
    `origem_contato_id` (SET NULL → `conversa_anuncios`): a conversa da venda e o contato de origem
    **congelado** no momento em que ela foi ligada. `calendar_events.frente` (16, FK → `marketing_frentes.slug`):
    a frente escolhida na venda; nula = ninguém escolheu.
  - `clients.utm_campaign_id` (80): o id da campanha de origem.
  - **Contrato para a 349 e a 351** (quem cria venda pela conversa e quem soma venda atribuída):
    - ligar uma venda à conversa só por `app/conversas/origem_ops.py`: `ligar_orcamento(entry, conversa)`
      (condicional: o primeiro envio vence), `ligar_evento(evento, conversa_id)` (levanta
      `ConversaNaoEncontrada`) ou `POST /api/events` com `conversa_id` (§3.3). Nunca grave as colunas à mão e
      **nunca ligue pela ficha**: a conversa é uma por telefone, e o contato congelado é o que separa as
      vendas da cliente recorrente;
    - o contato de origem é o `conversa_anuncios` mais recente da conversa, de tipo `anuncio`, `publicacao` ou
      `site`, nos 90 dias anteriores à ligação (`origem_ops.contato_de_origem`). `conversa_id` preenchido e
      `origem_contato_id` nulo = venda orgânica; os dois nulos = venda sem conversa;
    - a frente do evento só por `app/calendar/frente_ops.py`: `frente_do_evento(evento)` (`frente`, `rotulo`,
      `definida`, `sugestao`, `sugestao_certa`, `sugestao_origem` (369: `titulo`/`formulario`/`null`), `opcoes`;
      o satélite responde com o principal) ou `frente_sql()` (`COALESCE(frente, sugestão)`, com a sugestão pelo
      título e, desde a 369, pelo formulário ligado mais recente numa subconsulta em `form_responses`; filtre
      `group_leader_id IS NULL`).
      `comando_ops.frente_venda_sql()` (345) devolve a mesma expressão;
    - a origem legível da venda: `origem_ops.origem_da_venda(evento, user)`; o lead casa com a campanha por
      `clients.utm_campaign_id`.

### 2.7.1 Base autorizada — consentimentos, crianças, parceiros e pós-evento (feature 350)

Migration **`a350b1c2d3e4`** (`down_revision = d334b2c4e6f8`), aditiva. **Relógio**: todo carimbo das
tabelas abaixo e das colunas novas de `clients` é **horário de parede de São Paulo** (`now_sp()`), o
mesmo do aceite da loja (344) — aceite e retirada se comparam (`docs/00` §6 item 2).

- **`parceiros`** (`Parceiro`): `nome` (160), `tipo` (`buffet` | `assessoria` | `agencia` | `outro`,
  `PARCEIRO_TIPOS`), `contato`, `telefone`, `email`, `comissao_percentual` (`Numeric(5,2)`, 0–100,
  **declarada** — não paga nada; o repasse de um evento segue sendo o BV), `observacao`, `ativo`
  (não se exclui: desativa-se), `criado_em`/`atualizado_em`.
- **`clients`**: `marketing_opt_in_version` (versão do texto aceito), `marketing_opt_out_at` /
  `marketing_opt_out_source` (última retirada), `indicado_por_id` (FK `clients`, `SET NULL`, nunca a
  própria ficha) e `parceiro_id` (FK `parceiros`, `SET NULL`). **Com aceite ⇔
  `marketing_opt_in_at` preenchido**: a retirada zera os três `opt_in_*` e grava os `opt_out_*`.
- **`cliente_consentimentos`** (`ClienteConsentimento`, append-only): `client_id` (`CASCADE`), `tipo`
  (`novidades` | `aniversario`), `acao` (`aceite` | `retirada`), `texto` (o texto **completo**
  exibido), `versao`, `origem` (160), `referencia` (`conversa:<id>`, `mensagem:<id>`, `evento:<id>`,
  `pedido:<id>`, `instagram:<mid>`), `registrado_por_id` (nulo = a própria cliente ou o sistema),
  `registrado_em`. A retirada de aniversário **não** guarda nome nem data da criança.
- **`cliente_criancas`** (`ClienteCrianca`): `client_id` (`CASCADE`), `primeiro_nome` (60),
  `nascimento` (date, não futuro, até 17 anos), `aceite_em`, `aceite_versao`, `aceite_origem`,
  `registrado_por_id`. A linha só existe com o aceite; remover = apagar a linha.
- **`pos_eventos`** (`PosEvento`): um por evento (`UNIQUE(event_id)`, FK `CASCADE`), `client_id`
  (`SET NULL`), `fotos_url`, `canal` (`copiado` | `conversa`), `mensagem_id` (FK `conversa_mensagens`,
  `SET NULL`), `registrado_por_id`, `registrado_em`. Depois de `conversa`, uma cópia não rebaixa o
  canal.

Textos e versões dos dois aceites, origens e palavras de saída: `app/constants.py`
(`CONSENTIMENTO_*`, `PALAVRAS_DE_SAIDA`, `VIRTUAL_ACEITE_TEXTO`). Núcleo: `app/clientes/`
(`consentimento_ops`, `indicacao_ops`, `parceiro_ops`, `aniversario_ops`, `pos_evento_ops`).

### 2.8 EducaManto

| Tabela | Model | Destaques | FKs |
|---|---|---|---|
| `educamanto_musicals` | `EducaMantoMusical` | feature 235 (rename de `educamanto_packages`, ids preservados): 1 linha por musical; `num_personagens`/`num_producao` derivados dos itens (Cara Limpa+Bonecos+Papai Noel / item Produção — 4ª rodada) e `num_ensaios (≥2)`; alimentação por pessoa (`custo_alimentacao_1s/2s`) e ensaio por pessoa (`custo_catering_ensaio_pp`, `custo_ajuda_ensaio_pp`); som/iluminação NÃO ficam aqui (tabela única `pricing_config['educamanto_som_luz']`); cenário sem custo/coluna (removido na 4ª rodada); `commission_rate` (campo morto) removido | 1:N `items` |
| `educamanto_musical_items` | `EducaMantoMusicalItem` | rename de `educamanto_items` (`package_id`→`musical_id`); itens sempre inclusos — Som/Catering apresentação/Caterings de ensaio/Transporte viraram colunas ou regra na migração | `musical_id` |
| `educamanto_quotes` | `EducaMantoQuote` | `snapshot` versionado: **v2** = `{version: 2, configs: [...]}` com entradas + resultado **recalculado no servidor**; sem `version` = v1 (legado por pacote, re-render intacto) | `user_id` |

### 2.9 Revisão de Mídia

| Tabela | Model | Destaques | FKs |
|---|---|---|---|
| `review_spaces` | `ReviewSpace` | espaço de revisão | `created_by` |
| `review_assets` | `ReviewAsset` | asset com status de aprovação | `space_id`, `uploaded_by` |
| `review_asset_versions` | `ReviewAssetVersion` | versionamento (replace) | `asset_id`, `uploaded_by` |
| `review_reviewers` | `ReviewReviewer` | revisores atribuídos ao espaço | `space_id`, `user_id` |
| `review_comments` | `ReviewComment` | comentários com resolução | `asset_id`, `user_id`, `resolved_by` |

### 2.9.1 Gestão de Marketing e Frequência (feature 204, temas múltiplos na 204b)

| Tabela | Model | Destaques | FKs |
|---|---|---|---|
| `marketing_posts` | `MarketingPost` | card do Kanban de planejamento: `title`, `status` (`ideia`\|`producao`\|`revisao`\|`agendado`\|`publicado`), `deadline_date`, `publish_date`, `platform` (lista fixa `MARKETING_PLATFORMS`), `drive_folder_url` (texto — o acervo bruto segue no Drive), `notes`, `created_at`/`updated_at`; índices em `status` e `publish_date` | `assignee_id`→`users`, `review_space_id`→`review_spaces` (**UNIQUE**) — **ON DELETE SET NULL** |
| `marketing_post_temas` | (tabela de associação, sem model próprio) | **N:N** entre post e Tema (feature 204b) — um post pode falar de vários Temas ao mesmo tempo (ex.: Reels que junta "15 Anos" e "Debutante"). PK composta `(post_id, catalog_item_id)` | `post_id`→`marketing_posts`, `catalog_item_id`→`catalog_items` — os dois **ON DELETE CASCADE** |
| `marketing_frequency_goals` | `MarketingFrequencyGoal` | regra de frequência ("15 Anos a cada 15 dias"): `name`, `target_interval_days`, `created_at` | `catalog_item_id`→`catalog_items` (**ON DELETE SET NULL**, opcional) |

**Semântica importante**
- **`assignee_id`/`review_space_id` são `SET NULL` de propósito**: apagar um usuário ou um espaço
  de revisão **não pode** apagar o planejamento de marketing junto. `review_space_id` é **UNIQUE** —
  o vínculo com a Revisão de Mídia é 1:1 por definição. Já `marketing_post_temas` é **CASCADE** dos
  dois lados: a linha de associação não faz sentido sem o post nem sem o Tema.
- **Um post pode ter 0, 1 ou vários Temas** (`MarketingPost.temas`, relationship N:N via
  `marketing_post_temas`, `lazy="joined"`). A API expõe `catalog_item_ids`/`catalog_items`
  (plural) em vez do antigo `catalog_item_id`/`catalog_item` singular.
- **A meta não guarda estado de cumprimento.** `last_posted_date`, `next_due_date`, `days_late` e
  o status derivado (`on_track`/`delayed`) são **calculados na leitura** por
  `marketing_ops.goal_health()` a partir dos posts publicados — nada de job noturno, e mover um
  card para "publicado" conserta a saúde da meta na hora.
- **Casamento meta ↔ post, em dois modos**: com `catalog_item_id` na meta, casa se **qualquer um**
  dos Temas do post for o Tema da meta (`MarketingPost.temas.any(...)` — um post multi-Tema conta
  para cada meta que ele toca); sem Tema na meta, casa pelo `name` da meta contido no título do
  post (`ILIKE`, com os curingas escapados) — serve para assunto que não existe no catálogo (ex.:
  "Bastidores"). Só entram posts com `status = 'publicado'` **e** `publish_date` preenchida.
- Meta **sem nenhum post publicado** é `delayed` com `never_posted = True`: nunca ter postado é o
  atraso máximo, não "em dia".
- **Regra de negócio do `publish_date`**: marcar um post como `publicado` sem data preenche a data
  de hoje automaticamente (`_autofill_publish_date`) — sem isso o post não contaria para a
  frequência. Sair de "publicado" **não** apaga a data.
- Excluir um post **não** exclui o `ReviewSpace` vinculado: materiais e comentários da revisão têm
  vida própria. Núcleo de negócio em `app/marketing/marketing_ops.py`; a criação do espaço reusa
  `review_ops.create_space` (Princípio I).

### 2.10 Configuração global

`site_settings` (`SiteSetting`, **linha única id=1**) concentra: identidade visual
(`logo_path`, cores), `default_commission_rate`, `educamanto_seller_id`,
`educamanto_commission_rate` (% do responsável EducaManto sobre o **lucro** do evento — feature
223; `NULL` = 5%, o antigo `EDUCAMANTO_COMMISSION_RATE` do código, que virou só o piso de
fábrica; `event.commission_rate` continua sobrepondo os dois),
`infinitepay_handle`/`infinitepay_webhook_token` (conta que recebe as vendas da Loja de
Interações Virtuais e o segredo que autentica o aviso de pagamento — editáveis em Configurações
desde a 224f. O token é gerado pelo sistema e
nunca sai pela API: a leitura devolve só `infinitepay_webhook_configured`. **Desde a 310** a tag é
validada (`config_ops._INFINITETAG`, `^[a-z0-9][a-z0-9_.-]{1,62}$`, depois de tirar o `$` e passar
para minúsculas — URL colada ou espaço viram 400 no campo) e a troca grava auditoria com o valor
antigo e o novo; regerar o token move o atual para `infinitepay_webhook_token_anterior`, aceito até
`infinitepay_webhook_token_anterior_ate` (**24 h**, `VIRTUAL_TOKEN_ANTERIOR_HORAS`), porque trocar
derrubava o aviso de todo link já aberto; e `virtuais_pagamento_ativo` é o **interruptor** da loja,
que nasce **desligado** (migration `server_default false`): a venda só abre com tag, token **e**
interruptor ligados (`virtuais_ops._pagamento_ligado`). Desligado ou sem configuração, a reserva
responde **503** "As reservas estão fechadas por enquanto." sem travar horário e publicar campanha é
recusado; aviso, retorno e reconsulta de pedidos já abertos continuam fechando. Ligar e desligar o
interruptor, regerar o segredo e trocar a tag ficam no `AuditLog`), `tax_rate`,
`fator_r_threshold`, `manto_address`, `departure_margin_minutes`, `google_maps_api_key`,
`clicksign_token`/`clicksign_sandbox` (**inertes** desde a 021 — o token da 317 vem só da env), os
`clicksign_webhook_id`/`_secret`/`_secret_anterior(_ate)` e `clicksign_sync_at`/`_cursor`/`_pendente`
da feature 317 (§3.13.6), `email_notifications_enabled`, `ratings_fully_anonymous`,
`release_date`, `google_token` (OAuth persistido para sobreviver a redeploy), `pricing_config`
(JSON da calculadora — schema em `app/orcamento/settings.py`; desde a **307** tem o bloco
`datas_especiais` `{<chave>: {rotulo, dias["MM-DD"], markup[4], cache{especial: [4]},
coordenador[4], piso[4], nota_mensagem}}`, com a faixa `natal` (24 e 25/12) garantida na carga;
`_migrate` injeta "Ajudante do Noel" salvo se estiver em `especiais_excluidos` e descarta
sobrescrita de especial que não existe na tabela. Desde a **309** tem o bloco `produtos`
`{<chave>: {rotulo, descricao, detalhes, ativo, preco, por_faixa{<faixa>: {preco}}, vagas[{label, tipo
especial|ator|coordenador|maquiador, cache: null|R$, needs_makeup}], inclui_noturno}}` (`detalhes` =
"o que inclui", uma linha até 300, desde a **309b**; `_migrar_309b` troca a descrição antiga exata
"visita padrão, até 1h" por "visita de até 30 minutos" e dá o texto da arte a Visita salva sem a chave) (preço FIXO
por visita, fora do markup; `cache: null` = pela tabela vigente na data do evento; labels de
coordenador/maquiador forçados a "Coordenador"/"Maquiador") e `produtos_estimativa {fator_cache,
markup}` (produto sem preço numa faixa: Σ cachês × fator × markup, marcado "estimativa"); desde a **362** tem o bloco `coral` `{ativo, cache_por_cantor, fixo_producao, min_cantores, max_cantores, markup, microfone, pedestal, retorno, retornos_qtd}` (coral terceirizado: preço = (cantores × cachê + fixo + [técnica nossa] cantores × (microfone + pedestal) + retornos × retorno) × markup, UM valor por apresentação; padrão 600/3.500/8–14/2,5/100/40/180×3; `_migrate` normaliza campo a campo); desde a **382** tem o bloco `cartao` `{taxas: [12 números]}` (taxa da operadora, em %, de 1x a 12x, usada só na cotação "Quanto fica no cartão"; padrão = tabela "Em 1 dia útil" do link de pagamento da InfinitePay, 4,20 … 16,66, em `app/orcamento/cartao.py`; `_migrate` troca um bloco defeituoso pela tabela padrão inteira); os dois
produtos padrão "Visita Mágica — Papai Noel" (2.500; natal 5.000; vagas Papai Noel com make,
Coordenador, Maquiador) e "… + Ajudante" (3.600; natal 6.500; + Ajudante do Noel) entram pelo
`setdefault` só quando a chave está AUSENTE; `_migrar_309` normaliza o bloco na defensiva e DESFAZ a
engenharia reversa da 307 — "Papai Noel" `[712, 800, 850, 900]` → `[600, 650, 675, 700]` e "Ajudante
do Noel" `[423, 480, 510, 540]` → `[270, 320, 345, 370]`, só quando estiverem exatamente nesses
valores; a troca 600→712 de `_migrar_307` foi removida: cachê é cachê, o preço da Visita vem do
produto), `calendar_sync_cache`, `calendar_auto_sync_at`, `whatsapp_form_number`.

Desde a **310**, `config_ops.update_settings` só muda o que veio no envio para
`educamanto_seller_id`, `email_notifications_enabled`, `whatsapp_form_number` e `release_date`: o
upload do logo manda só o arquivo, e as atribuições incondicionais desligavam de carona todos os
e-mails (a confirmação de compra da loja inclusive), o WhatsApp e a data de corte.

### 2.10.0 Data de entrega dos vídeos (feature 341)

Migration **`e341a1b2c3d4`** (`down_revision = e340c1a2b3d4`), aditiva: `virtual_campaigns.
recorded_delivery_until` (date, nulo). Preenchida e não passada na hora do pagamento, é o `due_date`
da `VirtualMediaDelivery` do vídeo; senão vale pagamento + `recorded_delivery_days`
(`virtuais_ops.prazo_do_video`, a única regra).

### 2.10.0b Link de pagamento sem teto (hotfix 310b)

Migration **`f310b2a4c6e8`** (`down_revision = d342a7c1e9f3`): `virtual_orders.payment_url` passa de
`varchar(500)` a `text` (no PostgreSQL, só metadado). O link da InfinitePay leva a cobrança inteira num
parâmetro só (`lenc`) e cresce com o título da campanha, o e-mail e o segredo do aviso; o do Papai Noel
mede ~500 e o da campanha de teste chegou a 513 em 11/11/2026. O `downgrade` volta a `varchar(500)` e
anula os links mais longos.

### 2.10.0c Visitas, aceite de novidades e pixel da loja (feature 344)

Migration **`e344a1b2c3d4`** (`down_revision = f310b2a4c6e8`), aditiva:

- **`virtual_campaign_visits`** (`VirtualCampaignVisit`): contador anônimo — `campaign_id` (FK, `ON DELETE
  CASCADE`), `day` (date, São Paulo), `origem` (varchar 20, uma de `VIRTUAL_ORIGENS`), `visits` (int).
  `UNIQUE(campaign_id, day, origem)` (`uq_virtual_visit_campaign_day_origem`) é o alvo do upsert
  (`INSERT … ON CONFLICT DO UPDATE`, `virtuais_ops.registrar_visita`). Sem IP, sem cookie, sem aparelho.
- **`virtual_orders`**: `origem` (varchar 20), `buyer_name` (varchar 120, "Seu nome" de quem compra),
  `marketing_opt_in_at` (timestamp, nulo = não marcou) e `marketing_opt_in_version` (varchar 20,
  `VIRTUAL_ACEITE_VERSAO` — qual texto a pessoa viu).
- **`clients`**: `marketing_opt_in_at` (último aceite) e `marketing_opt_in_source` (varchar 160, "Loja:
  <campanha>"). `source` ganha o valor `loja_virtual` (balde `loja` em `client_metrics`).
- **`site_settings`**: `meta_pixel_id` (varchar 30; nulo = pixel desligado).

### 2.10.1 Loja de Interações Virtuais — colunas de pagamento (feature 310)

Migration **`e8b4a1c7d310`** (`down_revision = c5d2f7a9e306`), aditiva: todas as colunas têm default
ou aceitam nulo, e o código anterior lê e grava no banco migrado.

| Tabela | Coluna | Para quê |
|---|---|---|
| `virtual_campaigns` | `listada` bool not null default `true` | campanha publicada **fora da vitrine** (só pelo link) — teste real de baixo valor e oferta fechada; `listar_vitrine` filtra |
| `virtual_orders` | `unverified_reason` varchar(24) | por que o pedido foi liberado sem prova: `nao_sei` (operadora não respondeu nas 3 tentativas) ou `divergente` (pago com valor menor); nulo com `expired_unverified` = legado da 205. Abandono de checkout não marca nada |
| | `payment_link_error` varchar(200) | código da recusa da operadora ao criar o link (`external_checkout_not_enabled`…; `travado_neste_ambiente` no local). Pedido com ele não conta no teto por origem |
| | `receipt_url` varchar(500) | comprovante da operadora, gravado só depois de a reconsulta provar o pagamento |
| | `conferido_em`, `conferido_por` | o "a conferir" do pedido resolvido pela equipe (irreversível, auditado) |
| `virtual_payment_notifications` | `state` varchar(12) not null default `'pendente'` | `pendente` → `processando` → `decidido`: claim por linha do processamento fora da requisição |
| | `attempts` int not null default 0, `last_attempt_at` | política de reprocessamento (0/1/2 min, depois a cada 10 min, até 48 h) |
| | `resolvido_em`, `resolvido_por` | o "a conferir" do aviso resolvido |

- **Backfill** na própria migration: aviso antigo com `outcome` vira `state='decidido'`, para a
  varredura não reprocessar o histórico da 205.

### 2.10.2 Caixa de avisos de pagamento (feature 340)

Migration **`e340c1a2b3d4`** (`down_revision = d323b5a1c0e7`), aditiva. Tabela nova
`virtual_payment_inbox` (`VirtualPaymentInbox`): o aviso da InfinitePay como chegou ao serviço
`manto-avisos`, antes de qualquer decisão. Quem escreve é o receptor; quem drena é o backend
(`virtuais_ops.drenar_caixa_de_avisos`). Relógio de São Paulo, como as demais `virtual_*`.

| Coluna | Tipo | Para quê |
|---|---|---|
| `id` | serial | ordem de chegada |
| `received_at` | timestamp not null | idade da linha (sino de 1 h) |
| `body` | text not null | corpo como veio (≤ 64 KB; ≤ 2000 caracteres quando o segredo não confere) |
| `secret_ok` | bool not null default false | resultado da conferência do segredo **na chegada**; o segredo nunca é gravado |
| `claimed_at` | timestamp | arrendamento do dreno (5 min): linha de processo morto volta a ser elegível |
| `attempts` | int not null default 0 | voltas que tentaram drenar |
| `error` | text | última falha ao registrar (≤ 500) |
| `drained_at` | timestamp | registrada na fila da 310 (`virtual_payment_notifications`) |
| `notification_id` | int FK → `virtual_payment_notifications.id` `ON DELETE SET NULL` | o registro que nasceu; nulo quando o aviso já estava decidido |
| `alerted_at` | timestamp | sino de linha parada já tocado |

Índice parcial `ix_virtual_payment_inbox_pendentes (id) WHERE drained_at IS NULL`. Sem limpeza
periódica (o volume é o de `virtual_payment_notifications`).
- `transaction_nsu` continua `UNIQUE`, e o aviso com **segredo errado** grava `transaction_nsu = NULL`
  (outcome `token_invalido`): gravar o NSU deixava um aviso legítimo posterior cair como "duplicado".
- Desfechos do aviso em `constants.VIRTUAL_AVISO_*`: finais `efetivado`, `devolucao_aberta`,
  `conflito`, `duplicado`, `divergente`, `orfao`, `token_invalido`; não finais `retido` e
  `pendente_prova`. Motivos novos de devolução: `pagamento_em_dobro`, `pagamento_sem_pedido_ativo`,
  `horario_passou`, `sem_vaga_de_video`, `desistencia` (rótulos em `VIRTUAL_REFUND_REASON_LABELS`).
- Constantes de prazo: `VIRTUAL_ANTECEDENCIA_RESERVA_HORAS = 2` (reservar),
  `VIRTUAL_MIN_MINUTOS_NO_PAGAMENTO = 30` (pagar), `VIRTUAL_SALA_ALERTA_HORAS = 6`,
  `VIRTUAL_SALA_RETRY_LONGO_MIN = 10`, `VIRTUAL_AVISO_REPROCESSA_HORAS = 48`.

### 2.10.3 Ponto, ausência e férias (feature 363)

Migration `f363a1b2c3d4`, aditiva. Toda coluna de data e hora destas tabelas é **hora de parede de São Paulo**
(`app/rh/relogio.py`, sobre `now_sp()`). O dono do registro (`user_id`) não tem `ON DELETE`: `user_ops.delete_user`
barra a exclusão de quem tem histórico ("ponto e RH"). Autor e quem decidiu são `SET NULL`. Regras de cálculo:
`docs/04` §RH e `specs/363-ponto-digital/data-model.md`.

| Tabela | Model | O que guarda | Chaves e restrições |
|---|---|---|---|
| `rh_jornadas` | `JornadaTrabalho` | jornada com vigência: `inicio_em`, `fim_em` (NULL = vigente), `dias_json` (lista `{dia 0–6, entrada, saida, intervalo_min}`, lida por `dias`; desde a 363b o dia que não é de toda semana leva também `"eventual": true`, e a chave só existe nele) | `user_id`→`users`; **índice parcial único** `uq_rh_jornadas_vigente (user_id) WHERE fim_em IS NULL` |
| `ponto_marcacoes` | `PontoMarcacao` | a batida ou o ajuste: `dia` (gravado, não derivado), `tipo` (`entrada`·`almoco_saida`·`almoco_volta`·`saida`), `marcado_em`, `origem` (`batida`·`ajuste`), `lat`/`lng` `Numeric(9,6)`, `precisao_m`, `distancia_m`, `evento_titulo` (cópia), `motivo`, `anulada_*`, `revista_*` | `event_id`→`calendar_events` (SET NULL), `pedido_id`→`ponto_pedidos_ajuste` (SET NULL), `substitui_id`→a própria tabela; **índice parcial único** `uq_ponto_marcacao_viva (user_id, dia, tipo) WHERE anulada_em IS NULL` (a idempotência do toque duplo) |
| `ponto_tentativas` | `PontoTentativa` | batida recusada pela localização ou pelo horário do evento: `tentado_em`, `tipo`, posição lida, `distancia_m`, `motivo_recusa` | `event_id` (SET NULL); não é marcação e não entra em conta nenhuma |
| `ponto_pedidos_ajuste` | `PontoPedidoAjuste` | pedido de ajuste: `dia`, `tipo`, `hora`, `motivo`, `evento_titulo`, `situacao` (`a_decidir`·`aceito`·`recusado`·`cancelado`), `decidido_*`, `motivo_recusa` | `event_id` (SET NULL) |
| `rh_ausencias` | `Ausencia` | ausência avisada (`atestado`·`combinada`·`outro`) ou falta mantida pelo RH (`falta`, já `recusada`): `inicio`, `fim`, `hora_inicio`/`hora_fim` (trecho), `motivo`, `situacao` (`a_decidir`·`aceita`·`recusada`·`cancelada`) | CHECK `fim >= inicio` |
| `rh_ausencia_anexos` | `AusenciaAnexo` | atestado: `path` = `atestados/<arquivo>`, `nome_original` | `ausencia_id`→`rh_ausencias` (CASCADE) |
| `rh_dias_sem_expediente` | `DiaSemExpediente` | feriado ou recesso, para toda a equipe: `dia`, `nome` | `dia` UNIQUE |
| `rh_ferias_lancamentos` | `FeriasLancamento` | movimento no saldo de férias: `tipo` (`periodo`·`falta`·`ajuste`), `inicio`, `fim`, `dias` **com sinal**, `motivo`, `removido_*` (remoção lógica) | **índice parcial único** `uq_ferias_falta_viva (user_id, inicio) WHERE tipo = 'falta' AND removido_em IS NULL` |
| `evento_posicoes` | `EventoPosicao` | coordenada do endereço do evento (cache do mapa): `endereco`, `lat`/`lng` (NULL = o mapa não achou), `consultado_em` | PK `event_id`→`calendar_events` (**CASCADE**) |

Colunas novas: `users.talent_id` (FK `talents`, SET NULL, **UNIQUE**: a ficha de artista da mesma pessoa),
`users.admitido_em`, `users.ferias_dias_por_ano`, `users.ponto_ciencia_em`; `site_settings.ponto_sede_lat`,
`ponto_sede_lng`, `ponto_raio_sede_m` (default 300) e `ponto_raio_evento_m` (default 500). `calendar_events` e
`event_roles` não foram tocadas: o ponto só as lê.

**Feature 376** (migration `f376a1b2c3d4`, aditiva, `down_revision = "f363a1b2c3d4"`; detalhe em
`specs/376-ponto-justificativa-lembretes/data-model.md`; regras em
[regras do RH](regras-de-negocio/rh.md)):

| Tabela | Coluna | Tipo | O que guarda |
|---|---|---|---|
| `ponto_marcacoes` | `justificativa` | `Text`, NULL | o motivo da batida fora do horário, escrito pela pessoa (até 500 caracteres, validado no núcleo). Só em `origem = 'batida'`, entrada ou saída, sem evento. Não confundir com `motivo`, que é o do ajuste do RH |
| `site_settings` | `ponto_justificar_apos_min` | `Integer` NOT NULL, default 15 | de 5 a 120: acima desta diferença para o previsto a batida pede o motivo |
| `site_settings` | `ponto_lembrete_almoco` | `Time` NOT NULL, default `12:00` | horário único do lembrete do almoço |
| `users` | `ponto_lembretes` | `Boolean` NOT NULL, default `true` | a pessoa quer os lembretes do ponto; só tem efeito com aparelho em `push_assinaturas` |

Tabela nova `ponto_lembretes` (`PontoLembrete`): o lembrete que saiu, e a trava contra o envio em dobro. `id`,
`user_id` → `users` (**CASCADE**), `dia` (`Date`, a data de São Paulo em que o lembrete é devido), `tipo`
(`String(20)`, CHECK `ck_ponto_lembretes_tipo`: `entrada`·`almoco`·`almoco_volta`·`saida`) e `enviado_em` (hora do
servidor na reserva). **UNIQUE** `uq_ponto_lembretes_pessoa_dia_tipo (user_id, dia, tipo)`: o ciclo insere com
`ON CONFLICT DO NOTHING` e só quem inseriu manda. Sem retenção (dívida 272).

Calculado, nunca gravado: a diferença para o previsto (`ponto_calculo.fora_do_horario`), a pendência "batida a
rever" por `fora_do_horario` (`justificativa IS NOT NULL AND revista_em IS NULL`), o almoço descontado
(`Resultado.almoco_descontado_min`) e os lembretes devidos (`lembrete_ops.devidos`).

### 2.11 Migrations

- Alembic via Flask-Migrate, **sempre escritas à mão** (`migrations/versions/`).
- Head atual: **rode `flask db heads`** — head único. O head vigente no momento desta revisão está
  **só no cabeçalho deste documento** — versionar o head em dois lugares foi o que produziu a
  divergência corrigida em 2026-08-06 (esta seção declarava `b7d4f81a6e0c`, da 204b, enquanto o
  head real já era `e7a1c94f20b3`, da 209). **A mesma divergência se repetiu**: entre a 209 e esta
  revisão (239) a cadeia recente abaixo não foi atualizada a cada feature (235, 236, 237, 238 e
  catalogo-fase-1 têm migration própria e não aparecem listadas) — só o cabeçalho do documento
  vinha sendo corrigido. Não confie na lista "Cadeia recente" para o head; confie só no cabeçalho.
- Cadeia recente (histórico até a 209; **não é exaustiva a partir daí** — ver nota acima):
  `27acb021e8d6` → `aa1bb2cc3dd4` (review asset status) → `7c2d9e4f1a3b`
  (figurino_missing_dismissals) → `4e6f8a1c2d5b` (figurino_sheet tags) → `9f1c3a7b5e2d`
  (catalog characters) → `c8d2f4a6b013` (impressões 3D) → `d9e3a5b7c124` (multi-arquivos)
  → `e4f7b2c9a350` (pendência 3D por evento) → `a3c7e1d59f42` (marketing) → `b7d4f81a6e0c`
  (marketing multi-Tema) → … → `c8f4d92e17ab` (catalogo-fase-1) → `d1c7b93a2f60`
  (`event_roles.does_transport`, feature 239) → `e2d8ca4b3071` (`event_roles.cache_cap_note`,
  feature 239, **head atual**).
- Features **186**, **187**, **199** e **203** não geraram migration (reusaram colunas existentes).
- Os papéis `ARTISTA_3D` e `MARKETING` **não** vêm por migration: papéis são linhas de `roles`
  semeadas por `seed.py` (mesmo tratamento de `REVENDEDOR_EDUCAMANTO`), e o Render roda
  `flask db upgrade && python seed.py` no start.
- Produção aplica `flask db upgrade && python seed.py` no start (`startCommand` do `render.yaml`).

---

## 3. Mapeamento de APIs e Endpoints

Blueprint único `api_bp` com `url_prefix="/api"` (`app/api/__init__.py`). Cada módulo de rotas é
importado por efeito colateral. Autenticação por **cookie de sessão HttpOnly** (Flask-Login) —
o frontend sempre usa `credentials:"include"` via `apiFetch`. Erros seguem o envelope
`json_error(msg, status, fields=...)` de `app/api_utils.py`.

### 3.1 Autenticação e sessão — `app/api/auth.py`
| Método | Rota | Observação |
|---|---|---|
| POST | `/api/auth/login` | |
| POST | `/api/auth/logout` | |
| GET | `/api/auth/me` | devolve papéis, `impersonating`, `is_educamanto_responsavel` |
| POST/DELETE | `/api/auth/impersonate` | "Ver como" — só superadmin **real** (`_require_real_superadmin`) |

### 3.2 Dashboard e RH
`GET /api/dashboard` (`dashboard.py` + `dashboard_service.py`) · `GET /api/rh/dashboard`.

> **Feature 363 — ponto, ausência e férias** (33 rotas; contrato completo em
> `specs/363-ponto-digital/contracts/api.md`). Núcleo em `app/rh/` (`ponto_ops`, `ponto_calculo`, `jornada_ops`,
> `ausencia_ops`, `ferias_ops`, `cadastro_ops`, `apuracao`, `rh_leitura`). A recusa do núcleo (`RhRecusa`) sai por
> `json_recusa_rh`: 400 com `fields`, 404, ou 409/403 com `codigo` para a tela agir. `GET /api/auth/me` ganhou
> `bate_ponto` e `pode_gerir_rh` (opcionais no React).
>
> | Quem | Método | Rota |
> |---|---|---|
> | a própria pessoa | GET | `/api/ponto/meu?mes=` (hoje, semana, mês, pedidos, férias; desde a 363b `hoje.previsto` traz `eventual`) · `/api/ponto/ausencias` · `/api/ponto/eventos?dia=` (os eventos do dia em que a pessoa está na escala, para vincular ao pedido de ajuste) |
> | a própria pessoa | POST | `/api/ponto/ciencia` · `/api/ponto/marcacoes` (`{tipo, lat, lng, precisao_m, event_id?}`; a hora é do servidor; 201, ou 200 no reenvio) · `/api/ponto/pedidos` · `/api/ponto/ausencias` (multipart) · `/api/ponto/ausencias/<id>/anexos` |
> | a própria pessoa | DELETE | `/api/ponto/pedidos/<id>` · `/api/ponto/ausencias/<id>` (só enquanto `a_decidir`) |
> | RH | GET | `/api/rh/dashboard` (ganhou `sede` e `pendencias_total`) · `/api/rh/pendencias` · `/api/rh/equipe` (363b: `jornada.comeca_em` na jornada que começa depois de hoje) · `/api/rh/pessoas/<id>` · `/api/rh/pessoas/<id>/ponto?mes=` · `/api/rh/ausencias?situacao=&pessoa=` · `/api/rh/pessoas/<id>/ferias` · `/api/rh/dias-sem-expediente?ano=` · `/api/rh/folgas?inicio=&fim=` (396: férias vivas, ausência aceita de dia inteiro exceto `falta`, dias sem expediente; janela até 100 dias; nunca o motivo) |
> | RH | POST | `/api/rh/pessoas/<id>/jornadas` · `/api/rh/jornadas/<id>/encerrar` · `/api/rh/pedidos/<id>/decidir` · `/api/rh/pessoas/<id>/marcacoes` · `/api/rh/pessoas/<id>/faltas` · `/api/rh/marcacoes/<id>/anular` · `/api/rh/marcacoes/<id>/revista` · `/api/rh/ausencias/<id>/decidir` · `/api/rh/pessoas/<id>/ferias` · `/api/rh/pessoas/<id>/folgas` (396: ausência `combinada` já `aceita`, `decidido_por` = RH; 409 `em_ferias`) · `/api/rh/sede/do-endereco` · `/api/rh/dias-sem-expediente` |
> | RH | PATCH, PUT, DELETE | `PATCH /api/rh/pessoas/<id>` (`talent_id`, `admitido_em`, `ferias_dias_por_ano`) · `PUT /api/rh/sede` · `DELETE /api/rh/ferias/<id>` (remoção lógica) · `DELETE /api/rh/dias-sem-expediente/<id>` |
>
> Recusas da batida (`POST /api/ponto/marcacoes`), todas 409 com `codigo`, salvo indicação: `sem_localizacao`,
> `imprecisa` (`precisao_m`, `raio_m`), `fora_do_local` (`distancia_m`, `raio_m`), `evento_sem_local`,
> `fora_do_horario_do_evento` (`a_partir_de`, `ate`) — estas cinco gravam `ponto_tentativas` antes de responder —,
> `sede_nao_definida`, `ordem` (`proximas`), `sem_jornada_no_dia`, `evento_fora_do_dia`, `evento_cancelado` e
> `nao_escalado` (403). A posição da sede nunca vai na resposta de quem bate.

> **Feature 376 — motivo da batida fora do horário e lembretes do ponto** (em produção desde 07/12/2026; contrato completo
> em `specs/376-ponto-justificativa-lembretes/contracts/api.md`; regras em
> [regras do RH](regras-de-negocio/rh.md)). Campos novos de leitura são opcionais no React (backend e bundle
> trocam em minutos diferentes no deploy).
>
> | Quem | Método | Rota | O que muda |
> |---|---|---|---|
> | a própria pessoa | POST | `/api/ponto/marcacoes` | corpo ganha `justificativa?`. Entrada ou saída na sede com diferença para o previsto **maior** que `ponto_justificar_apos_min` e sem motivo (ausente ou só espaços) → **409** `codigo: "justificativa_obrigatoria"`, extras `previsto` ("HH:MM"), `agora` ("HH:MM"), `diferenca_min` e `sentido` (`antes`·`depois`); não grava marcação nem tentativa. Motivo exigido com mais de 500 caracteres → **400** `fields.justificativa`. Dentro do limite o motivo enviado é descartado. 201 como antes |
> | a própria pessoa | GET | `/api/ponto/meu` | ganha `lembretes: {ligado}`; cada dia de `mes.dias` ganha `almoco_descontado_min` |
> | a própria pessoa | PUT | `/api/ponto/lembretes` (**novo**) | `{ligado: boolean}` → 200 `{lembretes: {ligado}}`; 400 `fields.ligado` se não for booleano. Grava só `users.ponto_lembretes`; não mexe nos aparelhos |
> | RH | GET | `/api/rh/dashboard` | ganha `regras: {justificar_apos_min, lembrete_almoco}` |
> | RH | GET | `/api/rh/pendencias` | só dias até ontem, como antes. `batida_a_rever` aceita `motivo: "fora_do_horario"` e leva `justificativas: [{marcacao_id, tipo, hora, texto, previsto, diferenca_min, sentido}]` sempre que houver (`previsto`, `diferenca_min` e `sentido` nulos quando o dia já não tem previsto) |
> | RH | GET | `/api/rh/pessoas/<id>/ponto` | cada marcação traz `justificativa`; cada dia, `almoco_descontado_min`; `rever` pode ser `{motivo: "fora_do_horario", marcacao_ids, justificativas}` |
> | RH | PUT | `/api/rh/regras-do-ponto` (**novo**) | `{justificar_apos_min, lembrete_almoco: "HH:MM"}`, os dois obrigatórios → 200 `{regras}`; 400 `fields.justificar_apos_min` (fora de 5 a 120 ou não inteiro) e `fields.lembrete_almoco` (fora do formato) |
>
> Toda marcação serializada ganha `justificativa` (texto ou `null`). "Marcar como vista" usa o
> `POST /api/rh/marcacoes/<id>/revista` que já existia. Erro de campo do RH é 400, não 422 (`app/rh/erros.py`).
>
> - **Thread** `_start_ponto_lembretes` (376; atrás de `MANTO_SEM_THREADS`; não sobe no processo pai do reloader;
>   dorme 75 s antes da primeira passada; a cada 60 s chama `lembrete_ops.ciclo()`). Sai sem tocar o banco quando o
>   envio está parado (sem as chaves de aviso ou travado no local). Pode rodar em mais de um processo do gunicorn; a trava
>   contra o envio em dobro é a restrição única de `ponto_lembretes`. A entrega é uma chamada a
>   `push_ops.despachar_varios` por passada, com o público `ponto` e prazo de 20 minutos no serviço de avisos.
> - **Notificação** (corpo entregue ao service worker, contrato da 332 sem mudança): `titulo`, `corpo`,
>   `link: "/ponto"`, `tag: "ponto-<tipo>-<AAAA-MM-DD>"`. Textos em `research.md` §R-10.

> **Feature 323**: `GET /api/dashboard` ganhou `notas_a_emitir: {itens: [...]} | null` — toda nota `a_emitir`,
> a pedida há mais tempo primeiro (legado no fim, pela data do evento), com `amount`, `tomador {nome, doc, email,
> endereco}`, `iss_retido`, `municipio`, `referencia`, `observacoes`, `pedida_por`, `pedida_em` (SP),
> `vencimento`, `discriminacao` (texto pronto; o bloco bancário vem de `NOTA_DADOS_BANCARIOS`, `app/config.py`,
> default real) e `cancelado`. Só o **Superadmin real sem "Ver como"**; para os demais, `null`. As três portas da
> venda (`POST /api/events`, `PATCH /api/events/<id>`, `PATCH /api/events/<id>/comercial`) aceitam a chave
> opcional `nota: {tomador_doc, iss_retido, municipio, referencia, observacoes}` (ausente = não mexe; 400
> `fields.nota_tomador_doc` / `nota_municipio` / `nota_observacoes`; na criação, valida antes do Google). O detalhe
> traz `venda.nota` (com `doc_do_cliente`) e `notas_fiscais[].pedida_por`/`pedida_em`. Ligar o chip em qualquer
> porta cria a nota a emitir (antes só a criação); desligar (na transição) exclui só as a emitir. Contrato completo:
> `specs/323-nota-pedida-ao-superadmin/contracts/api.md`.

> **Feature 342** (na branch, sem merge): migration `d342a7c1e9f3` — `calendar_events.nota_email` (String 200), `form_field_definitions.show_if_key`/`show_if_value` (campo condicional) e cinco campos do sistema na seção "Nota fiscal" de cada formulário (`precisa_nota`, `nota_doc`, `nota_email`, `nota_iss`, `nota_referencia`). `nota_municipio` passa a valer com ou sem ISS retido e `nota_iss_retido` nulo = ninguém informou. `GET /api/formularios/<tipo>/schema` manda `show_if: {key, value}` e `only_for_cnpj_of` por campo e o tipo novo `cpf_cnpj`; o `POST` descarta o valor de campo escondido. A chave `nota` das três portas aceita `email` (ausente = não mexe) e ganha os 400 `fields.nota_tomador_doc` ("CNPJ ou CPF inválido…" e "Informe o CNPJ ou CPF de quem recebe a nota.") e `fields.nota_email`. `venda.nota` traz `email`, `municipio_sugerido` e `do_formulario`; o item do painel traz `municipio_sugerido`. O editor (`POST`/`PATCH …/formularios/editor/…`) aceita `show_if_key`/`show_if_value`. Nenhum endpoint nem gate novo. Contrato: `specs/342-nota-nasce-com-dados/contracts/api.md`.
> **Hotfix 342b** (27/11): o `POST /api/formularios/<tipo>` aceita `versao_nota` (`com-nota` / `sem-nota`) e fixa a resposta de `precisa_nota` (`Sim` / `Não`) pela versão, ignorando a caixa; versão desconhecida = 404. `GET /api/conversas/<id>/formularios` passa a devolver quatro itens (cada formulário com e sem nota), com a chave nova `versao` e o link `/f/<slug>/<versao>`. Sem migration.

> **Feature 239**: `GET /api/dashboard` ganhou `portal_url` (raiz do Portal do Artista, mesma
> fonte de `_portal_url()` em `app/email_service.py`; `null` quando a env `PORTAL_URL` não está
> setada). O card "Confirmações pendentes" usa para incluir o link do portal na mensagem de
> cobrança pelo WhatsApp — sem a env, o link é omitido em vez de sair quebrado.

> **Feature 266**: ganhou `formularios` — os cinco contadores de `formularios_ops.count_status()`
> (`total`, `sem_evento`, `sem_cliente`, `ambiguos`, `futuros_sem_evento`), **a mesma fonte dos
> cartões de `/formularios`**, para os dois números não poderem divergir. Gate: o mesmo
> `show_comercial` (COMERCIAL ∪ FINANCEIRO ∪ SUPERADMIN); fora dele a chave vem `null` e a seção
> não renderiza. Embutido aqui, e não consumido de `GET /api/formularios/respostas`, por dois
> motivos: aquele endpoint carrega 200 respostas inteiras para devolver 5 inteiros, e o
> `_require_vendas` dele lê `current_user.roles` **cru** — ignora impersonação, então um SUPERADMIN
> em "Ver como CASTING" continuaria vendo o card.

> **Feature 298**: o bloco `formularios` deixou de ser os cinco contadores. Agora é
> `{contagens, pode_criar_evento, motivos_encerramento, a_chegar[], ja_passou[]}`, montado por
> `destino_ops.listar_sem_destino()`: os formulários que chegaram desde o corte (meia-noite de SP da
> `release_date`, ou 01/06/2026) sem evento e sem encerramento, **uma linha por telefone**
> (representada pelo que chegou por último), com `severidade` (`vermelho` 0–7 dias · `amarelo` 8–30
> e todo "já passou" · `cinza` > 30 dias ou data suspeita), `dias_ate_a_data` pelo "hoje" de SP,
> marcas `repetido`/`outro_com_evento`/`data_suspeita` e `sugestao` (evento livre da cliente a até 3
> dias). `contagens` são as partições por destino (`sem_destino`, `com_evento`, `encerrados`,
> `historico`, que somam `total`) mais `corte` — a mesma fonte dos cartões de `/formularios`.
> `pode_criar_evento` = papel efetivo em `_CAN_CREATE` (respeita "Ver como"). Contrato:
> `specs/298-formulario-vira-evento/contracts/dashboard-formularios.md`; todos os campos são
> opcionais no tipo TS.

> **Feature 299**: o bloco `comercial` deixou de ser só `{pending_payments}`. Agora é
> `{corte, pode_editar_venda, pending_payments[], cobrancas_resumo, sem_valor}`, montado por
> `app/financeiro/cobranca_ops.py` — núcleo novo e puro, **fonte única da Home e da página do
> evento**. O grupo é uma venda só: valor do principal, recebido de todos os eventos do grupo
> (cancelados inclusive; desde a **306** o saldo, a quitação, o sinal e a parcela descoberta contam o
> recebido **menos** as devoluções à cliente aprovadas do grupo, que saem à parte em `devolvido` —
> `pending_payments[]` e o `cobranca` do detalhe ganham a chave; o `recebido` mostrado continua o
> bruto); vencimento = data combinada > 1ª parcela que o recebido não cobre > 2 dias
> antes do 1º evento vivo e sem 🟧/🟠 (os dois últimos nunca antes da data da venda); folga de
> centavos de R$ 1,00; sinal pendente só sem data combinada e sem cronograma. `pending_payments`
> continua sendo a lista de cobranças, com as chaves antigas (bundle em cache) mais `cliente`,
> `data_evento`, `vencimento(_origem)`, `dias_ate_vencimento`, `sinal_pendente`, `severidade`
> (`vermelho` ≤ 2 dias · `amarelo` 3–30 ou sinal pendente · `cinza` > 30), `selo` em pt-BR, `nota`
> e `grupo_comercial`; `severity` passa a ser derivada da cor. `sem_valor` traz
> `a_acontecer[]`/`ja_aconteceu[]` (vazio, zero ou abaixo de R$ 1,00, desde a data de início, fora
> cortesia, ensaio, 🟧/🟠, Loja Virtual e outro evento de grupo; régua da 298) com `por_cor` e
> `para_agir`; `cobrancas_resumo` traz `por_cor`, `para_agir` e `total_em_aberto`. Falha interna
> **nunca** vira `comercial: null`: a lista que falhou vem `null` e a tela mostra o aviso; `null` no
> bloco continua significando "sem permissão". `formularios` ganhou `para_agir`. Contrato:
> `specs/299-sem-valor-cobrancas/contracts/dashboard-comercial.md`.

### 3.2.1 Busca geral — `busca_read.py` (feature 395)

`GET /api/busca?q=<termo>` — um endpoint, só leitura, sem tabela nova. Núcleo em `app/busca/`:
`texto.py` (a regra de texto), `acesso.py` (o `Leitor`, papel efetivo), `base.py` (`Fonte`, `linha`,
`colher`), `fontes_*.py` (uma fonte por tipo), `fontes.py` (o registro `FONTES`) e `busca_ops.buscar`.
Contrato completo: `specs/395-busca-geral/contracts/busca.md`.

- **Resposta** `{q, minimo, tipos, grupos}`. `tipos` são os tipos que a pessoa recebe (vem mesmo com o
  termo vazio; a tela usa para a dica e para filtrar os Recentes). Cada grupo: `{tipo, rotulo, melhor,
  total, ver_todos, itens}`, com até **5** itens e o `total` real. Cada item tem o mesmo formato em
  todos os tipos: `{tipo, id, titulo, contexto, quando, numero, selos, miniatura:{forma,url}, motivo,
  href, qualidade}`.
- **Termo**: mínimo de 2 caracteres úteis (ou um número, ou uma data); cortado em 200; até 6 palavras.
  Sem acento nem caixa; palavras em qualquer ordem e em campos diferentes; número de 4+ dígitos também
  casa telefone, CPF e CNPJ só pelos dígitos; `1574` encontra o evento 1574 (primeiro da resposta) e o
  que mais contiver 1574; **`#1574` é só o evento**; `22/08` e `22/08/2027` buscam por dia e só nos
  tipos que têm dia (eventos e pré-contratos).
- **Ordem**: grupos pelo melhor acerto (0 igual, 1 começa com, 2 uma palavra começa com, 3 contém; −1
  é o número exato do evento); dentro do grupo, o que está de pé antes do cancelado ou inativo, depois
  a qualidade, depois o desempate do tipo (evento: o próximo mais perto de hoje, depois o passado mais
  recente).
- **Nunca 403**: sem sessão, 401; tipo que a pessoa não recebe fica fora de `tipos` e de `grupos`. Uma
  fonte que estoura é omitida (savepoint por fonte, `logger.warning` sem o termo) e as outras respondem.
- **Não grava nada** (nem `audit_logs`), e o termo não vai para log: o gunicorn registra só o caminho e
  o `server.js` mascara a query de `/api/busca` na linha de erro do proxy.
- Quem tem só `REVENDEDOR_EDUCAMANTO` passa pelo guard (`/api/busca` em `_REVENDEDOR_ALLOWED_API`) e
  recebe só eventos, sem dado de cliente.

### 3.3 Agenda e Eventos — `agenda.py` (leitura) / `agenda_write.py` (escrita)
| Método | Rota |
|---|---|
| GET | `/api/agenda`, `/api/agenda/day/<date_str>`, `/api/talents`, `/api/events/<id>`, `/api/events/new/options`, `/api/events/new/prefill` |
| GET | `/api/events/<id>/casting-options` *(feature 215)* |
| GET | `/api/events/sumidos-google` *(feature 303 — a faixa: `{pode_ver, total, limit, items: [{id, title, start_at}]}`; quem não vê recebe 200 vazio; a 315 soma a chave opcional `pedidos: {total, items}` com os pedidos de cancelamento pendentes, na mesma ordem — `total`/`items` seguem só do sumiço)* |
| POST, DELETE | `/api/events/<id>/pedido-cancelamento` *(feature 315 — pedir: Comercial ou Superadmin real, corpo `{motivo, alcance?, devolucao: {modo, valor?, nome?, pix?}, venda_nova?}`; recusar: só Superadmin real, `{motivo?}`; os dois respondem o detalhe. Alias `/api/events/<id>/solicitar-exclusao` nas mesmas views — o bundle de antes do deploy; pelo alias o corpo só com `motivo` vale, sem devolução e com alcance nulo. Recusas em §4.3; o 409 `cache_pago` traz `dias: [{id, titulo, data}]` e a frase com os dias)* |
| POST | `/api/events/<id>/devolver-ao-google` *(feature 303 — só Superadmin; responde o detalhe + `devolucao_google: {resultado}`; erros com `codigo`)* |
| POST | `/api/events/<id>/cancelar` *(feature 224; corpo, resposta e recusas reescritos na 306 — ver "Feature 306" abaixo)* |
| GET | `/api/events/<id>/impacto-exclusao` *(224; a 306 soma as chaves do ato e a prévia `?devolucao=`)*, `/api/events/cancelamentos` *(224; a 306 soma `resumo` a cada cancelado; a 312 abre ao FINANCEIRO e filtra por `mes` e `devolucao` — §4.3)* |
| PATCH | `/api/events/<id>/devolucao` *(feature 306 — "Alterar devolução" do cancelado; só Superadmin real; responde `{ok, resumo}`)* |
| PATCH | `/api/events/<id>/motivo-cancelamento` *(feature 306b — "Editar motivo" do cancelado; Superadmin ou Comercial pelo papel real; corpo `{motivo}`; o texto vale para os dias do grupo cancelados com o mesmo motivo e troca o antigo no `EventLog` e no `AuditLog` `event_cancelled`; 409 `nao_cancelado`, 400 `fields.motivo`; responde `{ok, motivo, eventos}`)* |
| POST | `/api/events/<id>/multas` *(feature 306 — multa ao elenco depois do ato; só Superadmin real; responde `{ok, resumo, gastos}`)* |
| POST | `/api/events`, `/api/events/<id>/confirm`, `/api/events/<id>/observations`, `/api/events/<id>/sync`, `/api/events/<id>/roles`, `/api/events/<id>/invoices`, `/api/events/<id>/contracts`, `/api/events/<id>/payments`, `/api/events/<id>/reimbursements` *(feature 349: `POST /api/events` aceita `conversa_id` opcional — conversa inexistente ou não inteiro → **400** `fields.conversa_id` (a validação da 348, junto com os outros campos; era 422 na branch da 349), **antes do Google**; depois do núcleo, `fechamento_ops.ligar_evento_a_conversa` põe a ficha da conversa entre as clientes (Contratante se não houver nenhuma, senão Outros) e apaga a perda, numa transação curta. É ali que a 348 grava `calendar_events.conversa_id`)* |
| POST | `/api/roles/<id>/mesmo-personagem` *(feature 390; corpo `{"nome"}`; Casting e Superadmin pelo `_can_casting`; renomeia a vaga marcada como sobrando para um nome do título sem artista, tirando a vaga vazia desse nome; recusa da regra = 409 com o motivo; sem Google e sem e-mail)* |
| POST | `/api/roles/<id>/assign`, `/api/roles/<id>/invite`, `/api/roles/<id>/figurino-done`, `/api/roles/<id>/dismiss`, `/api/roles/<id>/restore` *(feature 368: `assign` e `DELETE /api/roles/<id>` devolvem em `warnings` a frase "Este pagamento já estava no banco. …" quando a vaga estava `no_banco`/`pago` e mudou de valor ou de pessoa, ou foi excluída; o `assign` só põe `payment_status = nao_pago` quando a pessoa **muda**)* |
| POST | `/api/roles/<id>/payment-status`, `/api/roles/<id>/figurino-sheet` *(feature 192)* |
| POST\|DELETE | `/api/roles/<id>/transporte` *(feature 239 — marca/desmarca o carrinho de transporte; `POST` recusa com 400 só quando `event.is_outside_sp` é `False` — desconhecido vira `True` ao marcar (hotfix 239b); `DELETE` não tem essa guarda para permitir limpar marcação de evento que deixou de ser fora de SP)* |
| POST | `/api/events/<id>/travel-estimate` *(desde o hotfix 239b também reclassifica dentro/fora de SP)*, `/api/events/<id>/materials`, `/api/events/<id>/feedback-link` *(feature 192)* |
| POST | `/api/contracts/<id>/toggle-signed`, `/api/reimbursements/<id>/collect` |
| PATCH | `/api/events/<id>`, `/api/events/<id>/logistics`, `/api/payments/<id>` |
| PATCH | `/api/events/<id>/basico`, `/api/events/<id>/comercial`, `/api/events/<id>/form-response` *(feature 215)* |
| PUT | `/api/events/<id>/clients` *(feature 215)* |
| PATCH | `/api/events/<id>/orcamento` *(feature 273: vincula/desvincula orçamento; aplica fora de SP, equipe e — sem venda — valores de 1h a 4h; 409 `event_id` se o orçamento está preso a outro evento vivo, 409 `orcamento_de_outro` se o vínculo atual é de outro vendedor; `POST /api/events` responde o mesmo 409 `event_id`)* |
| DELETE | `/api/events/<id>`, `/api/roles/<id>`, `/api/observations/<id>`, `/api/contracts/<id>`, `/api/payments/<id>`, `/api/reimbursements/<id>` |
| DELETE | `/api/roles/<id>/figurino-done` (desmarcar), `/api/materials/<id>` *(feature 192)* |
| GET, POST | `/api/events/<id>/aviso-grupo` *(feature 392 — `app/api/agenda_aviso_grupo.py`; gate `_can_edit_event` → 403; 404; POST em cancelado → 409 (`trava_do_cancelado`); payload inválido → 400 `fields`; 201 `{aviso}`. GET devolve as opções: `titulo_padrao`, `evento_titulo`, `data_texto`, `local_texto`, `sobre_padrao` (descrição limpa, sem o formulário da cliente), `personagens` com `fichas` sugeridas (`vaga`·`nome`·`parecido`) e `catalogo`, `ultimo` e `limites`. O detalhe `GET /api/events/<id>` traz `avisos_grupo` (até 10, mais novo primeiro). A imagem é desenhada no navegador)* |

> **`GET /api/events/<id>` é o payload único da tela de detalhe** (feature 192): além dos blocos
> antigos, traz `event.description`/`google_html_link`/`travel`, `materiais`, `ratings`,
> `client_feedbacks` e — sob os gates comercial/financeiro já existentes — `acrescimos`,
> `gastos`, `mensagens`, `reembolsos_pendentes_total` e `feedback_link_pendente`. Cada item de
> `elenco` inclui `talent` completo (medidas de figurino, WhatsApp com DDI), `role_type`,
> `payment_status`, `availability` (conflito de agenda) e a ficha de figurino vinculada.
> Os cargos são ordenados por `id` — `CalendarEvent.roles` não tem `order_by` e o Postgres
> reordenava a lista a cada UPDATE.
> **RBAC das escritas novas**: `_CAN_EDIT_EVENT` (payment-status, figurino-sheet,
> figurino-done DELETE, travel-estimate, **transporte** — feature 239) · `_CAN_ENSAIO_MATERIAL`
> (materials) · Comercial/Superadmin (feedback-link).
>
> **Payload do detalhe do evento — adições da feature 239.** Cada item de `elenco` ganhou
> `is_presence` (sempre presente, define a anatomia do card — vaga de presença não recebe NENHUM
> campo de dinheiro no payload), `does_transport`, `transporte_valor` (parcela de UM veículo, o
> mesmo número em todos os papéis do evento) e `cache_cap_efetivo` (o teto já calculado pelo
> servidor, `max(cache_cap + parcela quando marcado, cache_value)` — a tela não refaz essa conta).
> `cache_cap`/`cache_cap_note` **só saem para superadmin** (antes `cache_cap` ia para
> `show_casting` inteiro); o casting comum continua sem ver o número do teto, só o aviso de que
> passou dele. O evento ganhou `data.maquiagem` (`{precisa, fechado}` — decisão 17: `fechado` exige
> vaga extra com nome ~"maquiad" **e** talento atribuído) e `venda.orcamento_history_id`, que só
> vem preenchido quando quem lê consegue de fato abrir o orçamento (superadmin, ou o comercial
> dono daquele orçamento) — demais papéis (ex.: FINANCEIRO) recebem `null` e o React omite o link
> "Orçamento de origem" na aba Comercial.
> **⚠️ A parte "o comercial dono daquele orçamento" foi SUPERADA pela feature 301 (21/09/2026)**:
> não há mais checagem de dono aqui — `venda.orcamento_history_id` e `venda.orcamento` saem para
> quem tem o módulo de Orçamento (COMERCIAL ou SUPERADMIN), seja o orçamento de quem for. O que
> depende de autoria é a chave `pode_gerir`, que diz se a pessoa pode mexer no vínculo. FINANCEIRO
> continua com `null` e só `tem_orcamento`. A regra vigente está em §3.13. `characters` (usado por telas legadas) passou a vir da
> tabela `EventRole` (fonte de verdade) quando o evento já tem roles de personagem, caindo para o
> parse do título só em evento sem nenhuma — decisão 6, para o texto livre do título nunca mais ser
> a única fonte de quem é personagem.
>
> **Feature 322 — o que o casting fecha.** Cada item de `elenco` ganhou, para TODO papel que lê o
> elenco (nenhum carrega dinheiro): `perfil` (texto pronto — `perfil_vendido` seguido das marcas que as
> flags dizem AGORA, "cantor" e "com maquiagem"; sem orçamento, só as marcas, "Cantor · com
> maquiagem"; `null` em vaga `extra` e quando não há nada — `agenda_read._perfil_da_vaga`), `criada_pelo_sistema` e `escalado_pelo_comercial` (booleanos). A fonte do perfil é a
> mesma da conta do teto: `_perfil_do_performer` (`calendar/routes.py`) e `produtos._perfil_da_vaga`;
> o separador é `constants.SEPARADOR_PERFIL`. Criação (`POST /api/events`), edição (`PATCH
> /api/events/<id>`, e também `…/basico` e `…/comercial`) e vínculo (`PATCH /api/events/<id>/orcamento`,
> relatório `maquiador_criado`) chamam `casting_ops.garantir_vaga_de_maquiador`: personagem com
> `needs_makeup` e nenhuma vaga de APOIO com "maquiad" no nome → vaga `Maquiador` (extra, sem talento, sem teto, `criada_pelo_sistema`) e um
> `EventLog` do Sistema; nunca em cancelado, nunca por script (sem retroativo). Vagas marcadas como do
> sistema: `_ensure_coordinator`, `_ensure_sound_technician` (as duas), `_create_extra_roles_from_orcamento`,
> os extras de `aplicar_equipe_do_orcamento` e o maquiador acima — a partir de 28/10/2026.
>
> **Feature 305 — o BV do orçamento no evento.** `GET /api/events/new/prefill` ganha
> `acrescimos_do_orcamento` (`{personalizado, linhas: [{tipo, descricao, is_bv, percentual,
> valores_brl: {"1".."4", custom}}]}`, o BV cheio por duração). `POST /api/events` aceita
> `bv_recipient`/`bv_pix` e **ignora a lista `acrescimos`** (em toda criação); com orçamento cujo
> BV vai nascer, sem os dois → **400** com `fields` e a mensagem do PIX, **antes do Google**. O BV
> nasce em reais, na proporção da venda (`orcamento_evento_ops.gravar_acrescimos_do_orcamento`).
> `PATCH /api/events/<id>/orcamento` aceita os mesmos dois campos (400 depois da autoria da 301) e o
> `relatorio_orcamento` ganha `acrescimos_criados`, `bv_total`, `acrescimos_ignorados`.
> `PUT /api/events/<id>/acrescimos`: item com `id?` (herança só da mesma linha), `descricao`
> ausente = mantém, `value` número (a tela nova manda número) ou texto pt-BR; recusa a lista inteira
> com **400** e `fields` `items.<i>.<campo>` (BV sem quem recebe/PIX; valor ilegível ou ambíguo —
> "1.500" sem vírgula, "1,309.52", ≥ 10¹⁰; BV sem valor, zero ou negativo; o mesmo `id` duas vezes
> → `items.<i>.id`; BV pago removido ou retipado), sem apagar nada; sincroniza a comissão; a troca
> de quem recebe ou do PIX num BV pago vai ao `AuditLog` (`entity_type="event_bv"`, PIX mascarado).
> O detalhe ganha `acrescimos[].descricao`/`bv_pix`, `venda.orcamento.bv` e
> `venda.bv_do_orcamento_pendente` (`{valor, percentual, duracao}`; só para evento criado/ligado
> depois de `CORTE_ALERTA_BV` — com a constante vazia, nenhum). `PATCH …/comercial` devolve
> `aviso_bv`; a edição completa põe os avisos do BV em `warnings`; o `relatorio_orcamento` do vínculo
> ganha `bv_acompanhou` (a B10 quando o "Vincular e aplicar" põe a venda num evento que já tinha BV).
> `POST /api/financeiro/pagamentos/set-status` com `item_type="bv"` aceita `valor_esperado` (o
> valor que a Planilha mostrou; opcional): diferente do gravado, ao marcar pago ou no banco → **409**.
> No PUT de acréscimos, a linha BV em R$ aceita `valor_visto` (o valor que o editor abriu): o BV a
> pagar com outro valor (a venda o mudou depois) → 400 na linha. O `acrescimos_do_orcamento` do
> prefill ganha `nota_do_orcamento` e `divisor_da_nota` (a tela compara líquidos, como o servidor).
>
> **Hotfix 215b — taxa e vendedor da comissão.** `PATCH /api/events/<id>/comercial` e
> `PATCH /api/events/<id>` recusam com **403** (`fields.commission_rate` / `fields.seller_id`) a
> mudança que quem pede não pode fazer, comparando com o que está gravado
> (`event_ops.taxa_e_vendedor_negados`): a **taxa** só o Superadmin muda; o **vendedor** já gravado
> só Financeiro e Superadmin trocam — a Comercial preenche o vazio. Reenviar o valor de sempre
> passa. O detalhe ganha `venda.pode_mudar_taxa` e `venda.pode_trocar_vendedor`, que a tela usa
> para travar os campos. Paridade com `_handle_update_comercial` (Jinja).
>
> **Feature 338 — comissão do vendedor EducaManto.** `PATCH /api/events/<id>/comercial` aceita
> `educamanto_seller_commission` (opcional: **chave ausente não mexe** no valor — o bundle antigo
> salva o card sem apagá-lo; `null`, `""` e `0` = sem comissão do vendedor; cortesia grava `NULL`).
> 400 em `fields.educamanto_seller_commission` (`event_ops.erros_da_comissao_do_vendedor`): não
> numérico ou negativo; evento que não é EducaManto com responsável; acima da venda quando a venda
> tem valor (a "a definir" aceita). No cancelado, valor diferente do gravado → **409 `cancelado`
> para todos**, o Superadmin inclusive (o valor é do ato e a porta não o recongela); o mesmo valor
> passa. O detalhe ganha `venda.educamanto_seller_commission`, `venda.mostra_comissao_do_vendedor`
> (EducaManto com responsável), `kpi.commission_beneficiary` (quem recebe `kpi.commission`) e
> `kpi.seller_commission`/`kpi.seller_commission_name` (a linha do vendedor, ou a estimativa) —
> `kpi.commission` passa a ser **só** a trilha da comissão do evento (antes somaria as duas). A
> prévia do cancelamento (`…/impacto-exclusao?devolucao=`) ganha `comissao_vendedor` e
> `comissao_vendedor_retido` no EducaManto com comissão do vendedor. `GET /api/financeiro/comissoes`
> (`entries[].origem`) e `GET /api/financeiro/pagamentos` (`commission_lines[].origem`) dizem a fonte
> da linha; `by_seller[].sale_count` conta eventos distintos.
>
> **Feature 348 — frente e origem da venda.** `PATCH /api/events/<id>/comercial` aceita `frente` (um slug de
> `marketing_frentes`). **Chave ausente não mexe** (bundle antigo) e não é exigida; `null`/`""` não apagam a
> gravada; fora da lista → 400 `fields.frente = "Selecione uma frente da lista."`; chave presente, venda > 0, sem
> cortesia e nenhuma frente (nem no corpo nem gravada) → 400 `fields.frente = "Selecione a frente da venda."`.
> Segue o gate e a regra do cancelado da porta (só o Superadmin corrige). `POST /api/events` aceita `frente`
> (mesma validação; ausente grava só a sugestão **certa** pelo título) e `conversa_id` (inteiro de conversa
> existente; senão 400 `fields.conversa_id = "Conversa não encontrada."`, **antes** do Google). Com
> `conversa_id`, o evento grava a conversa e congela o contato de origem; sem ele, herda os dois do orçamento
> (`orcamento_history_id`). `PATCH …/orcamento` leva junto a conversa do orçamento ao ligar, trocar e desligar,
> sem apagar a ligação feita pela conversa. O detalhe ganha, dentro de `venda` (só `show_comercial`),
> `venda.frente` (`frente_ops.frente_do_evento`) e `venda.origem` (`{conversa_id, conversa_nome, canal,
> pode_abrir, contato: {tipo, titulo, anuncio_id, campanha, campanha_id, conjunto, codigo, quando} | null}` ou
> `null`; `pode_abrir` = quem lê usa as Conversas). Contrato: `specs/348-origem-completa/contracts/`.
>
> **Feature 299 — valor da venda e cobrança do grupo.** `POST /api/events` e
> `PATCH /api/events/<id>` aceitam `valor_a_definir` (não gravado): com ele, sem cortesia, a venda
> grava `NULL` e os erros de valor não saem. Sem ele, valor vazio, zero ou abaixo de R$ 1,00 → 400
> em `sale_value`/`sale_value_gross`, com a exceção do valor simbólico que o evento já tinha, campo a
> campo (`event_ops.erros_de_valor_de_venda`). No outro evento de um grupo, a edição completa não
> valida nem grava nada da venda. `PATCH /api/events/<id>/comercial` recusa o valor novo entre
> R$ 0,01 e R$ 0,99 (vazio = "a definir"). `PATCH /api/events/<id>/orcamento` trata valor abaixo de
> R$ 1,00 como "sem venda". No detalhe, `cobranca` sai do mesmo núcleo da Home: `outstanding` =
> saldo do grupo, `due` = vencimento, `enabled` só no principal ou avulso, a qualquer momento (299b),
> fora cortesia, simbólico e sem valor. Chaves novas, opcionais: `valor`, `recebido`, `quitado`,
> `cortesia`, `sem_valor`, `valor_simbolico`, `sinal_pendente`, `vencimento_origem`, `escopo`,
> `grupo_tamanho`; a cortesia nunca é `quitado` (a página diz "cortesia ou permuta").
> `venda` ganha `sem_valor`/`a_definir`/`valor_simbolico`; `pagamentos` ganha `outros_do_grupo`.
> A comissão que nasce quando o valor chega depois (evento cadastrado e vendido num mês anterior)
> entra no ciclo do mês do valor (`payable_from`). Contratos: `specs/299-sem-valor-cobrancas/contracts/`.
>
> **Feature 303 — evento que sumiu do Google Agenda.** Contrato completo, com a tabela de erros e
> os textos fixos: `specs/303-sync-nao-apaga-venda/contracts/api-endpoints.md`. O que muda aqui:
> `POST /api/events/<id>/sync` confere o próprio evento no Google antes de mexer — ausência
> confirmada → **409** "Este evento não está mais no Google Agenda. Nada foi alterado." (marcado ou
> não; nada é tocado), sem resposta → 502 como antes, presente e marcado → a marca sai (histórico
> com quem clicou) e sincroniza. `PATCH /api/events/<id>` e `…/basico` de evento marcado não
> escrevem no Google e nunca dão 409 por isso. `DELETE /api/events/<id>` de
> evento marcado → **409** `codigo: "sumiu_do_google"` (a recusa mora em `_delete_event_flow`; a
> rota Jinja `POST /events/<id>/delete` recusa pela mesma regra). **Corrigido na 306**: o
> `POST …/cancelar` de evento marcado deixou de dar 409 — o ato tira a marca
> (`sumico_ops.desmarcar`, motivo `MOTIVO_CANCELADO`, que dá o aviso do sino como lido) antes de
> gravar `cancelled_at`, e não tenta remover do Google o dia marcado, que já não está lá; o impacto
> responde `acao: "cancelar"` para todo marcado. A mensagem do `DELETE` passou a oferecer as duas
> saídas: devolver ao Google Agenda ou cancelar. Toda
> exclusão passa a limpar o histórico do ensaio-filho e os avisos do sino do evento. Resumo da
> agenda (mês, dia, busca): `situacao?` (`cancelado` > `sumiu_do_google` > `exclusao_solicitada`)
> e `situacao_desde?`. Detalhe: `event.situacao?`, `event.sumiu_do_google?: {desde}` (só marcado e
> não cancelado) e `event.google_html_link` nulo em evento marcado ou cancelado.
>
> **Feature 306 — o dinheiro do cancelamento.** Contrato completo, com o corpo, a resposta e a
> ordem das recusas de cada porta: `specs/306-dinheiro-do-cancelamento/contracts/api.md`. Gate e
> 409 de cada porta, e os 18 códigos: §4.3. O que muda aqui:
> - **`POST /api/events/<id>/cancelar`**: corpo `{motivo, devolucao: {modo, valor?, nome?, pix?,
>   observacao?}, imposto_retido?, bvs?: [{acrescimo_id, recebedor, pix}], multas?: [{role_id,
>   valor, talent_id?}], alcance?, novo_principal_id?, venda_nova?, venda_esperada?}`, com `modo` em
>   `tudo`, `parte` ou `nada`; sai `bv_negociado`, e o corpo antigo sem `modo` leva 400
>   `devolucao_modo`. Resposta `{ok, resumo, aviso, google_removido, gasto_id, dias_cancelados,
>   venda_passou_para, ensaios_cancelados, avisados: {email, ensaio, casting}}` (`google_removido` e
>   `gasto_id` ficam um ciclo). Os 400 de campo saem todos de uma vez e **depois** da trava, porque
>   dependem do pago, do regime e da nota relidos nela. O núcleo (`cancel_ops.cancelar_evento`)
>   trava, grava e commita; o Google (os dias e os ensaios) e os e-mails ao elenco saem depois do
>   commit. Grupo: no 1º dia, `alcance` escolhe entre `todos` (o principal em `venda`, os outros
>   dias em `satelite`) e `so_este_dia` (a venda passa ao dia vivo mais cedo, `novo_principal_id`,
>   com `venda_nova`); um dia que não é o 1º se cancela sozinho pelo corte (`dia`, com `venda_nova`:
>   a venda do grupo diminui). Sai a 409 de líder. Venda da Loja Virtual é `virtual`, sem devolução
>   nem multa.
> - **`GET …/impacto-exclusao`** ganha `regime`, `sumiu_do_google`, `pago`, `ja_devolvido` e
>   `max_devolucao` do **grupo** (`total_recebido` continua o do próprio evento), `com_nota`,
>   `imposto_aliquota`, `bvs[]`, `comissao {beneficiario, cheia, paga, a_pagar}`, `grupo?`,
>   `venda_do_grupo`, `ensaios[]`, `cache_pago`, `faltam_dias` e `comprovantes_sem_valor`; cada
>   item de `elenco[]` (uma escalação, sem quem recusou e sem a vaga de presença) ganha `role_id`,
>   `day_event_id`, `talent_id`, `talent_pix_informado` e `talent_email_informado`, com o PIX só
>   para `show_financeiro`. Com `?devolucao=` (e `&venda_nova=`) é a **prévia**: a mesma conta da
>   execução, sem trava e sem gravar, que responde só `{efeito}`. `devolucao_sugerida` e
>   `is_group_leader` ficam um ciclo.
> - **Detalhe** (`GET /api/events/<id>`): `event.cancelamento` (o `ResumoCancelado`,
>   `cancel_ops.serializar_resumo_cancelado`) só com `show_comercial`; comissão, BVs, imposto,
>   taxa e PIX só com `show_financeiro`; `limites_devolucao {piso, teto, atual, refaz_retido}` e
>   `elenco[]` só com `flags.can_edit_venda_cancelado`. Flags novas `can_edit_venda_cancelado` e
>   `can_edit_pagamentos` (`agenda_read.flags_do_detalhe`). No cancelado, `kpi` não sai, `bv_pix` só
>   sai com a flag de correção e `venda.pode_mudar_taxa`/`pode_trocar_vendedor` exigem a flag; os
>   `gastos` são os dos dias do ato (`cancel_ops.dias_dos_gastos`). No vivo, o KPI e os gastos
>   contam só os dias vivos. Novos: `cobranca.devolvido` e `group.satellites[].cancelado`.
> - **`PATCH …/devolucao`** `{devolucao_total, nome?, pix?, observacao?, imposto_retido?}` →
>   `{ok, resumo}`: no `venda` e no `legado`, o novo total devolvido do grupo; no `dia`, o total
>   daquele dia. **`POST …/multas`** `{multas: [{elenco_id, valor}]}` → `{ok, resumo, gastos}`: um
>   Gasto Extra aprovado por escalação, com a data do lançamento; vazio ou 0 é ignorado, e nada com
>   valor > 0 dá 400 `fields.multas`.
> - **O Superadmin corrige o cancelado** e o retido, a comissão e o BV do retido se refazem na mesma
>   transação: `PATCH …/comercial` (o gancho de comissão vira despachante —
>   `cancel_ops.recongelar_do_comercial` no cancelado, `_sync_commission_payment` no vivo), `PUT
>   …/acrescimos` (grava no lugar pelo `id`, `comercial_ops.alterar_acrescimos_do_cancelado`; lista
>   não vazia sem nenhum `id` num evento com acréscimos → 400 "Recarregue a página"; BV novo em % →
>   400) e os três comprovantes (`cancel_ops.gravar_comprovante_no_grupo`, que trava o grupo também
>   no vivo e, no `POST`, recusa antes de salvar o arquivo). As três respondem o detalhe, com
>   `event.cancelamento`.
> - **Jinja gêmeo**: a tela antiga do evento recusa no cancelado, com aviso e para todo papel,
>   `update_comercial`, `update_sale` e as ações de comprovante e de reembolso
>   (`_ACOES_RECUSADAS_NO_CANCELADO`, `app/calendar/routes.py`); agrupar, desagrupar e excluir
>   recusam o cancelado; na Planilha antiga, o BV passa por `marcar_status_do_bv` e a devolução de
>   cancelado trava o evento; `set_commission_status` recusa linha de evento cancelado.
> - **Escala**: no cancelado, tirar o artista da vaga não manda o e-mail de remoção
>   (`casting_ops._manda_email_de_remocao`) — o ato já avisou o elenco. Vale para a API e o Jinja.

> **Feature 400 — crédito da cliente** (em produção desde 23/12/2026; núcleo em
> `app/financeiro/credito_ops.py` e `app/calendar/reducao_ops.py`; views em
> `app/api/creditos_read.py` e `creditos_write.py`). Papel real, não o "Ver como".
>
> - **Comercial e Superadmin**: `GET /api/creditos`, `GET /api/creditos/<id>`,
>   `GET /api/clientes/<id>/creditos`, `GET /api/events/<id>/credito`,
>   `POST /api/events/<id>/reducao/previa`, `POST /api/events/<id>/reducao/pedido`,
>   `POST /api/creditos/<id>/usar` `{event_id, valor}` e `POST /api/creditos/usos/<id>/desfazer`.
> - **Só Superadmin**: `POST /api/events/<id>/reducao` (reduz, ou aprova o pedido),
>   `DELETE …/reducao/pedido` (recusa) e `POST /api/creditos/<id>/{prorrogar,devolver,encerrar}`.
> - **`POST /api/events/<id>/cancelar`** e o pedido de cancelamento aceitam
>   `credito: {valor, validade?}`; a prévia aceita `&credito=`. Recusa de estado: 409 `credito`.
> - `event_payments.origem` ganha `credito`: valor **negativo** na festa de origem e positivo na que
>   usou. Quem soma dinheiro que entrou na conta tem de excluir essa origem; quem soma o pago da
>   venda, não ([decisão](decisoes/2026-12-22-credito-em-partida-dobrada.md)).
> - `commission_payments.source` ganha `credito_encerrado`, trilha que a reconciliação do cancelado
>   não toca.

> **Feature 374 — hora extra no dia do evento** (em produção desde 09/12/2026; contrato completo em
> `specs/374-calculadora-hora-extra/contracts/api.md`; núcleo em `app/calendar/hora_extra_ops.py`; views em
> `app/api/hora_extra_read.py` e `hora_extra_write.py`).
>
> | Método | Rota | Quem | O que faz |
> |---|---|---|---|
> | `POST` | `/api/events/<id>/hora-extra/calcular` | Casting, Comercial, Financeiro, Superadmin | Corpo `{minutos, role_ids?}`. Devolve a conta, sem gravar: `linhas` (pessoa, função, `valor_hora`, `valor_a_mais`, `abaixo_da_tabela`), `fora` (com o motivo), `total_caches`, `texto_elenco`, `assinatura`, `ja_no_banco`. `cache_atual`/`cache_novo` só com `show_casting`; `valor_hora_funcao`, `valor_funcao` e o bloco `cliente` só com `show_comercial` (para o Casting as chaves não existem). 409 `antes_do_dia` ou `fora_do_escopo` |
> | `POST` | `/api/events/<id>/hora-extra/elenco-confirmado` | Casting, Superadmin | Corpo `{minutos, role_ids, assinatura}`. Guarda (ou regrava) a conta `aguardando` e avisa Comercial e Superadmin (`evento.hora_extra_elenco`). Não mexe em venda, cachê nem horário |
> | `POST` | `/api/events/<id>/hora-extra/aplicar` | Comercial, Superadmin | Corpo `+ manter_termino`. Sobe a venda, cria o acréscimo "Hora extra", soma cachê e limite de cada vaga, estende o término (salvo `manter_termino`), sincroniza a comissão, registra a alteração de cachê das vagas no banco (368) e avisa o Casting (`evento.hora_extra_decidida`). `warnings` leva o que não acompanha sozinho (comissão paga, nota emitida, contrato assinado, falha do Google) |
> | `POST` | `/api/horas-extras/<id>/descartar` | Comercial, Superadmin | Encerra a conta `aguardando` sem mexer no evento; avisa o Casting |
> | `POST` | `/api/horas-extras/<id>/desfazer` | Comercial, Superadmin | Devolve venda, acréscimo, cachês, limites e término. 409 com o motivo: `situacao`, `cache_no_banco`, `cache_mudou`, `acrescimo_mudou`, `venda_mudou` |
>
> - As quatro escritas respondem o detalhe do evento (`_event_detail_json`). Gravar com a `assinatura` de uma conta
>   que não vale mais devolve 409 `conta_mudou` com `conta` (a conta refeita), e nada é gravado.
> - **Detalhe do evento** (`GET /api/events/<id>`): chave `hora_extra` para quem tem `show_casting` ou
>   `show_comercial`: `{disponivel, codigo, motivo, pode_confirmar_elenco, pode_aplicar, ve_cliente, registros[]}`
>   (mais novo primeiro; `valor_cliente`, `total_funcoes`, `markup` e os valores de função só com `show_comercial`).
> - A ida do novo término ao Google respeita `CALENDAR_SUPPRESS_EVENT_WRITES`; falha do Google vira `warnings`.

### 3.4 Talentos — `talents_read.py` / `talents_write.py`
`GET /api/talents/directory`, `/api/talents/character-suggestions`, `/api/talents/<id>`,
`/api/talents/<id>/ratings` · `PATCH /api/talents/<id>` ·
`POST /api/talents/<id>/{approve,reject,notes,photo}` · `DELETE /api/talents/<id>/photo`.
**Feature 274** (sem migration): `POST /api/talents/<id>/reset-senha` manda ao talento o link de
redefinição de senha do portal (gate `_can_edit_talent`; 400 quando o cadastro não tem e-mail;
grava `AuditLog`), e `GET /api/talents/<id>` ganha o bloco `portal`
(`tem_senha`, `reset_pendente`, `reset_expira_em` **em horário de São Paulo**) apenas para quem
gere talento. O token nasce em `portal_account_ops.emitir_token_de_reset`, fonte única deste
caminho e do "Esqueci minha senha" do artista — enviar de novo invalida o link anterior.
Avaliações: `GET /api/ratings` · `POST /api/ratings/modo-anonimo`.
Fila de emails devolvidos (feature 219, gate `_can_edit_talent`):
`GET /api/talents/bounces` (agrupada por endereço, `?resolvidos=1` inclui as fechadas) ·
`POST /api/talents/bounces/resolve` (resolve **por endereço**, não por mensagem).
Alimentada pela thread `email-bounce` (30 min, claim atômico em `import_state`), que lê a caixa do
remetente por IMAP em modo somente leitura — ver `app/integracoes/imap_client.py`.

### 3.5 Figurino — `figurino_read.py` / `figurino_write.py`
`GET /api/figurino` · `POST /api/figurino` · `PATCH|DELETE /api/figurino/<id>` ·
`POST|DELETE /api/figurino/<id>/photo` · `POST /api/figurino/<id>/photo/rotate` ·
`POST /api/figurino/faltantes/dispensar` · `POST /api/figurino/faltantes/associar`.

### 3.5.1 Produção de Figurinos e Pedido de Compra — `figurino_producao_read.py` / `_write.py` (features 225 e 225c)

| Método | Rota | Gate | Nota |
|---|---|---|---|
| GET | `/api/figurino/producoes` | interno | Filtros `status`, **`tipo`**, `abertos`, `responsavel`, `evento`, `ficha`, `busca`. Devolve `flags` (`can_create`/`can_execute`/`can_approve`), `kind_labels`, `status_abertos` |
| POST | `/api/figurino/producoes` | interno | Abre pedido (`kind`: `producao`\|`manutencao`\|`compra`) |
| GET | `/api/figurino/producoes/<id>` | interno | Detalhe + `anexos`, `logs`, `gastos` e `transicoes` válidas. **`flags.can_execute` é avaliado PARA ESTE pedido** (o responsável por uma compra recebe `true`) |
| PATCH | `/api/figurino/producoes/<id>` | `pode_executar_pedido`, ou quem abriu enquanto ninguém assumiu (e, em compra, enquanto está `solicitado`) | `responsible_id` só é aceito de quem executa — **ou de quem abriu, se for compra** |
| DELETE | `/api/figurino/producoes/<id>` | FIGURINO/SA | Gastos vinculados sobrevivem |
| POST | `/api/figurino/producoes/<id>/status` | `pode_executar_pedido`; **aprovar só SA** | `motivo` obrigatório ao cancelar. Falta de permissão volta **403**, não 400 |
| POST | `/api/figurino/producoes/<id>/comentarios` | interno | Nota no histórico |
| POST\|DELETE | `/api/figurino/producoes/<id>/anexos[/<anexo_id>]` | `pode_executar_pedido` | multipart: `file`, `kind` (`foto`\|`orcamento`), `supplier_name`, `amount` |
| POST\|DELETE | `/api/figurino/producoes/<id>/gastos[/<gasto_id>]` | `pode_executar_pedido` | Vincula/desvincula `SpecialExpense` existente |
| GET | `/api/figurino/producoes/<id>/gastos-vinculaveis` | interno | Gastos do mesmo evento + categoria Figurino |
| GET | `/api/figurino/producoes/responsaveis` | interno | Usuários FIGURINO/SUPERADMIN, com `tem_email`. **`?tipo=compra`** devolve a equipe interna inteira |

"interno" = qualquer papel menos `REVENDEDOR_EDUCAMANTO` sozinho (`producao_ops.pode_abrir`).
As mutações devolvem `{producao, warning?}` — `warning` é falha do Google Agenda, **nunca** erro:
o pedido foi salvo.

### 3.6 Financeiro — `financeiro_read.py` / `financeiro_write.py`
| Método | Rota | Nota |
|---|---|---|
| GET | `/api/vendas/pipeline` | **Dashboard Comercial** (feature 196 — o payload plano do "pipeline" da 156 deixou de existir). Aceita `period` (`este_mes`/`mes_anterior`/`30d`/`custom`+`start`/`end`) e `seller_id`. Devolve `kpis` (`total_vendido`, `ticket_medio`, `eventos_fechados`, `comissao_prevista`, `desconto_concedido`), `eventos[]` (venda, cliente, contrato, cobrança, vendedor — **sem custo e sem lucro**), `can_filter_seller`, `scope_label` e `sellers` (só gestor). Núcleo em `app/financeiro/vendas_ops.py`. **Feature 205**: vendas da Loja Virtual (`event_type='VIRTUAL'`) saem do funil por padrão e voltam com `?incluir_loja_virtual=1`; o consolidado do canal vem em `loja_virtual` **só para gestor** (`can_filter_seller`) |
| POST | `/api/virtuais/pedidos/<id>/avisos/<kind>/reenviar` | **Feature 205f**: reentrega um aviso automático que falhou (FR-039c). Só age sobre aviso já registrado e **falhado** — reenviar um entregue dá 400, para não mandar um segundo e-mail à família. Gate: `COMERCIAL`/`SUPERADMIN` |
| GET | `/api/financeiro/dashboard` | DRE / KPIs — **feature 189**: `kpis` inclui `margem_bruta`, `margem_ebitda`, `tax_rate` (alíquota do `SiteSetting`, rótulo dos impostos provisionados) e as faixas do Fator R (`fator_r_rate_low`/`fator_r_rate_high`); cada item de `eventos[]` inclui `receita` e `event_type`. **Feature 205**: a receita virtual continua na cascata da DRE (Fator R e break-even exatos) mas sai de `ticket_medio` e `a_receber_clientes`; `paineis.loja_virtual` traz o consolidado do canal e `?incluir_loja_virtual=1` reincorpora o canal aos indicadores de evento (FR-055) |
| GET | `/api/financeiro/comissoes` | **feature 187** — KPIs + `by_seller` + `entries` + `can_manage` + `sellers` |
| GET | `/api/financeiro/pagamentos` | planilha de pagamentos. **Correção 331**: sempre `mes_atual` (`AAAA-MM` de hoje em SP), `atrasados_desde` (`"2026-05"`, `PLANILHA_ATRASADOS_DESDE`) e `totals.anteriores`; todo item ganha `de_mes_anterior`. Só quando `month == mes_atual`, `items[]` soma o que está `nao_pago`/`no_banco` e vencido nas planilhas de `atrasados_desde` até o mês passado (`app/financeiro/atrasados_ops.py`), com o id, a data e a situação do mês dele e mais `mes_origem` e `dias_em_atraso`; os totais do mês contam esses itens. Só leitura: nada muda no banco. **Feature 368**: `alteracoes_pendentes[]` (todas as não conferidas, de qualquer mês, `alteracao_cache_ops.serializar`), `pode_conferir_alteracoes` (Superadmin) e, no item `cache` com pendência, `alteracao = {era_valor, era_pessoa, situacao, desde, quantidade}` (a pendência mais antiga da vaga). **Feature 383**: o item `cache` vale `coalesce(cache_lancado, cache_value)` e leva `cache_atual` e, quando o cachê caiu abaixo do que já saiu, `pago_a_mais`; itens novos `type = "diferenca_cache"` (um por diferença: as aprovadas e as aguardando do mês, e as abertas de meses anteriores nos atrasados), com `status = "aguardando_aprovacao"` até a aprovação e `diferenca = {id, cache_atual, ja_saiu, aprovada, aprovada_por_nome, autor_nome, role_id}`; `totals.aguardando` (fora do total); `alteracoes_pendentes[].pago_a_mais`; `pode_aprovar_diferencas` (Superadmin). `set-status` do tipo novo e `bulk-action` com `diferenca_ids` recusam a aguardando (409 `aguardando_aprovacao`; no lote, vai para `skipped`); `outra_em_aberto` (409) ao reabrir uma paga com outra aberta. O CSV leva o valor lançado e as linhas de diferença |
| POST | `/api/financeiro/alteracoes-de-cache/<id>/conferido` | **Feature 368** — só **Superadmin** (403 para os demais, inclusive Financeiro). Grava `conferido_em`/`conferido_por` por UPDATE condicional e lê os avisos do sino da alteração; 404 inexistente; 409 `ja_conferida` quando outro Superadmin conferiu antes. Não muda vaga, valor nem situação |
| POST | `/api/financeiro/diferencas-de-cache/<id>/aprovar` | **Feature 383** — só **Superadmin** (403 para os demais). Corpo `{valor}` (o valor que a tela mostrou; 400 sem ele). Grava `aprovada_em`/`aprovada_por` com `FOR UPDATE` e confere as alterações 368 pendentes da vaga; 404 inexistente; 409 `ja_aprovada`; 409 `valor_mudou` quando a diferença foi refeita depois de a tela carregar |
| POST | `/api/financeiro/comissoes/pagar-mes` | **feature 187** — liquidação em lote atômica |
| POST | `/api/financeiro/pagamentos/set-status`, `/bulk-action` | Status válidos: **`nao_pago` \| `pago` \| `no_banco`** (`_VALID_PAYMENT_STATUS`) — não existem `pendente`/`agendado`. **Feature 199**: os 3 status valem para TODOS os tipos de item (`cache`/`salary`/`expense`/`expense_parcela`/`bv`/`commission`/`recurring`), inclusive `bulk-action`; **feature 353**: o item `expense_parcela` (id = id da parcela) tem ramo próprio no set-status ANTES do `else` que cai no cachê de mesmo id, e o lote recebe `parcela_ids: number[]` ("excluir" pula as parcelas); `_build_commission_items`/`_build_recurring_items` (`app/financeiro/routes.py`) passaram a incluir `no_banco` no filtro de leitura — antes esses itens sumiam da planilha ao virar `no_banco` |
| POST | `/api/financeiro/pagamentos/salary/<sp_id>/advance`, `/salary/advance/<adv_id>/delete` | |
| GET | `/api/financeiro/pagamentos/export` | CSV dos cachês do mês. **Correção 331**: no mês atual, os cachês em aberto de meses anteriores vêm antes, com a data deles; colunas iguais |

**Feature 306 — o cancelado nos relatórios e na Planilha** (gates sem mudança; contrato em
`specs/306-dinheiro-do-cancelamento/contracts/api.md` §17–§19). O cancelado sai das métricas do
mês do evento, e o **retido** (pago − devolvido do grupo; só `venda` e `legado` com dinheiro) entra
pelo **mês do cancelamento**, por uma fonte só: `cancel_ops.cancelados_do_periodo`.
- `GET /api/financeiro/dashboard`: `dre.{realizado,projetado,total}.retido_cancelamentos` e
  `.n_cancelados` sempre (o retido entra no Realizado e no Total, nunca no Projetado);
  `paineis.cancelamentos` sempre (`{quantidade, pago, devolvido, devolucao_a_pagar, retido,
  comissao_retido, bv_retido, imposto, efeito_resultado, itens[]}`); a barra "Retido de
  cancelamentos" em `receita_por_tipo` (`dre_ops.ROTULO_RETIDO`); `monthly_trend[].retido?`,
  `top_sellers[].retido?` e `notas_fiscais[].cancelado?`/`retido?`. Os gastos extras do período e a
  tendência saem de `app/financeiro/dre_ops.py`, a mesma fonte do Jinja, **sem** a devolução de
  evento cancelado (já está no retido).
- `GET /api/vendas/pipeline`: `kpis.retido_cancelamentos?`, `n_cancelados?` e `comissao_retido?`; o
  retido entra em `total_vendido` do vendedor congelado e a comissão do retido em
  `comissao_prevista` do beneficiário congelado.
- `GET /api/financeiro/comissoes`: `status` pode ser `no_banco` ("No banco"); cada linha ganha
  `tipo?` (`comissao`, `ajuste` ou `estorno`), `original_id?`, `evento_cancelado?`, `ciclo?` e
  `motivo?` (o código lido do prefixo da nota, `MOTIVOS_AJUSTE_COMISSAO`); `kpis.total_no_banco?`
  (`total_month` = pago + no banco + a pagar); quem só tem `no_banco` aparece em `by_seller`.
- `GET /api/financeiro/pagamentos`: o item `bv` sai com `amount = cancel_ops.bv_da_planilha` (no
  cancelado, o BV do retido) e some quando ele é `None`; o item `commission` ganha
  `commission_lines?` (`{id, tipo, event_id, event_title, amount, ciclo, status}`).
- `POST /api/financeiro/pagamentos/set-status`: o `bv` passa por `cancel_ops.marcar_status_do_bv`, a
  função única das duas Planilhas — trava o evento e o acréscimo, compara `valor_esperado` com
  `bv_da_planilha` (409 `valor_mudou`, com `atual`; 409 `bv_nao_esta_a_pagar`) e guarda o valor pago
  em `event_cancellation_bvs.paid_amount`. O `expense` que é devolução de cancelado passa por
  `cancel_ops.marcar_status_da_devolucao`: trava o evento e o gasto e confere `valor_esperado` (409
  `valor_mudou`). A tela manda `valor_esperado` no BV e na devolução; `bulk-action` segue sem
  conferência de valor (`docs/05`).
- `GET /api/admin/desempenho` (rota em §3.11): o cancelado sai do mês do evento; entram
  `vendas[].retido?`, `vendas[].cancelados?` e `totals.retido?`, pelo nome do vendedor congelado.
  `GET /api/clientes/<id>`: `total_sales` inclui o retido, `event_count` não conta cancelado e cada
  item de `events[]` ganha `cancelado`; "Com evento" e "Recorrentes" (`/metricas`) e a lista não
  contam cancelado. `GET /api/dashboard`: a Performance ignora o cancelado.

**Agente auditor financeiro — `audit_agent.py` (feature 221).** Endpoints para o auditor
semanal que roda FORA do servidor (Claude Code na máquina do dono): `GET
/api/audit-agent/<token>/file/<path>` (download read-only de comprovante; escopo
`payments/expenses/invoices/contracts` + allowlist de extensão; `safe_join`) e `POST
/api/audit-agent/<token>/report` (envia o relatório por e-mail — destinatários restritos a
usuários internos ativos). `GET /api/audit-agent/<token>/orphan-attachments` (hotfix 257): arquivos das pastas
`payments`/`contracts`/`invoices` sem linha no banco, com data de envio, tamanho e eventos
candidatos — somente leitura, não re-vincula nada. Token via env `AUDIT_AGENT_TOKEN` (painel do Render, `sync: false` — **ausente desde a migração de
28/08/2026**, ver `docs/05`); inválido/ausente → **404** (molde do webhook InfinitePay; 404 aqui é
configuração, não bug de rota). Nenhum endpoint escreve no banco. Pipeline do auditor em
`scripts/auditor/` (ver `specs/221-agente-auditor-financeiro/spec.md`).

#### Agente de marketing (feature 256) — `app/api/marketing_agent.py` + `app/marketing/desempenho_ops.py`

Mesmo molde do agente auditor financeiro (token de ambiente, 404 para token errado/ausente), mas
este agente **escreve** — e só o que `desempenho_ops` permite:

- `GET /api/marketing-agent/<token>/context?window_start&window_end&card_holder_email` — posts
  publicados (90 dias, com `permalink`), metas (`goal_health`), clientes novos por mês
  (`client_metrics`), gastos de Marketing do mês corrente/anterior (com `batch`), clientes com
  utm na janela e seus eventos. 403 se o titular não for usuário interno ativo.
- `POST /api/marketing-agent/<token>/run` — ingestão idempotente por `run_id`: registra a
  rodada e os arquivos (`sha256` único), faz upsert das fotografias de post, campanhas e conta,
  vincula posts aos cards (permalink > data > nenhum) e mantém o **Gasto Extra de reembolso por
  plataforma × mês civil** (`sync_ad_spend`: created / updated / frozen_ok / frozen_divergent /
  skipped_manual / skipped_currency). `mode=local` só em `FLASK_ENV=development`.
- `POST /api/marketing-agent/<token>/report` — envia o HTML por e-mail (destinatários restritos a
  usuários internos ativos; `send_audit_report_email(..., preheader=…)`) e marca `report_sent`.
- Env **`MARKETING_AGENT_TOKEN`** (painel do Render, serviço `manto-backend`, `sync: false`) = arquivo
  local `.marketing-agent-token`. Sem o env, tudo responde 404 (interruptor geral — 404 aqui é
  configuração, não bug de rota). **Ausente no painel desde a migração de 28/08/2026**: a rodada
  semanal está parada (`docs/05`).

Schema (migration `c4d1e7b2a9f3`): `marketing_agent_runs`, `marketing_import_files`,
`marketing_post_metrics` (única por plataforma+post+`snapshot_date`), `marketing_campaign_metrics`
(única por plataforma+campanha+`period_start`+`period_end`), `marketing_account_metrics`
(plataforma+dia), `marketing_ad_spend_batches` (plataforma+`month_ref`, 1:1 com
`special_expenses`), `marketing_ad_spend_lines`; `marketing_posts.permalink`;
`clients.lead_origin/utm_source/utm_medium/utm_campaign` (preenchidos pelo importador do Kommo e, desde a feature
334, pela conversa que veio de anúncio: `utm_source=meta`, `utm_medium=anuncio`, `utm_campaign` = campanha do
primeiro anúncio). O lead do período conta pela data em que a ficha entrou na base, no horário de São Paulo:
`kommo_created_at` (já de São Paulo) ou, na ficha criada na Plataforma, `created_at` convertido de UTC (a do Kommo
sem data fica de fora). Cada campanha ganha `returns` e
`return_events`: fichas que já estavam na base e voltaram por anúncio dela no período (334).

Leitura para a tela: `GET /api/marketing/desempenho?weeks=4|12|26` ou `?start&end` (gate
MARKETING/SUPERADMIN, `marketing_read.py`). `GET /api/gastos` passa a devolver `marketing_batch`
(null nos gastos comuns). `PATCH /api/marketing/posts/<id>` aceita `permalink` (http(s), sem
querystring).

#### Painel de comando de marketing (feature 345) — `app/marketing/comando_ops.py`

Contrato completo: `specs/345-marketing-integrado/contracts/api-345.md`.

**Agente** (mesmo token, 404 sem ele):
- `GET …/comando?start&end` — o contexto da rodada.
- `POST …/anuncios` — métrica por anúncio e dia, idempotente.
- `POST …/licencas/sugestoes` — nunca confirma.
- `POST …/pedidos` — cards `origem=rotina`.
- `POST …/posts/<id>/anuncios` — vínculo; 409 se o anúncio é de outro card.
- `POST …/propostas` — nascem `pendente`.
- `POST …/propostas/<id>/execucao` — só de `aprovada`; gera o diário.
- `POST …/diario/<id>/resultado`.
- O `POST …/run` da 256 aceita `conversations` e `leads` em `campaign_metrics`.
- **345b**: o `POST …/run` aceita `diario` (lista opcional de `{titulo, motivo, evidencia?,
  resultado_esperado?, reavaliar_em?}`), para as mudanças que o dono aprovou no chat. Cada item vira
  `marketing_diario` com `origem = "rotina"` e autor = titular do cartão; a resposta traz `diario: [ids]`.
  Tudo é validado antes de a rodada escrever (item inválido → 400 com `fields["diario[i].campo"]`, nada
  gravado) e o `run_id` repetido não duplica.
- **Google Ads (345b)**: sem conector MCP. `scripts/marketing/google_ads.py` fala com a API REST (OAuth "App
  para computador" do projeto Cloud `manto-marketing`, conta `4115580695`, token em `~/.google-ads/`, fora do
  repositório): `coletar` devolve `campaign_metrics` e `items` prontos, com a conversão do Google ("Contato por
  Whatsapp" = toque no botão) em `results` e **nunca** em `conversations`; `ler`/`pausar`/`ativar`/`verba` vão
  em ensaio (`validateOnly`) sem `--aplicar`.

**Tela** (`marketing_comando_read.py` / `_write.py`):

| Rota | Papéis |
|---|---|
| `GET/PATCH /api/marketing/frentes` | ler: MARKETING, SUPERADMIN · gravar: só SUPERADMIN |
| `PATCH /api/marketing/campanhas/frente` | MARKETING, SUPERADMIN |
| `GET /api/marketing/temas-licenca`, `POST …/confirmar` | MARKETING, SUPERADMIN |
| `POST …/temas-licenca/lote` (feature 365 — `{ids, licenca_origem?, liberado_anuncio?}`; tudo ou nada) | MARKETING, SUPERADMIN; liberar licenciado só SUPERADMIN (403 `so_superadmin`) |
| `PATCH …/temas-licenca/<id>` | MARKETING, SUPERADMIN; liberar licenciado só SUPERADMIN (403 `so_superadmin`) |
| `GET /api/marketing/propostas` | MARKETING, SUPERADMIN |
| `POST …/propostas/<id>/decidir` | **só SUPERADMIN**; 409 `ja_decidida`/`expirada` |
| `GET/POST /api/marketing/diario` | MARKETING, SUPERADMIN |

`GET /api/marketing/desempenho` ganha `frentes`, `sem_frente`, `plataformas` e `frente_opcoes`. `POST/PATCH
/api/marketing/posts` aceita `tipo`, `frente`, `formato` e `briefing_*`, com 422 `tema_nao_liberado` em card de
anúncio.

**Schema** (migration `f345c0a1b2d3`):
- Colunas novas:
  - `catalog_items`: `licenca_origem`, `liberado_anuncio`, `licenca_por_id`, `licenca_em`, `licenca_sugestao*`;
  - `marketing_posts`: `tipo`, `frente`, `formato`, `briefing_*`, `origem`;
  - `marketing_campaign_metrics`: `conversations`, `leads`;
  - `site_settings`: `marketing_resp_foto_id`, `marketing_resp_video_id`.
- Tabelas novas:
  - `marketing_frentes` — 5 linhas, teto nulo = padrão (desde a 369, migration `f369a1b2c3d4`: sete — `festas`
    (Festa infantil), `quinze_anos`, `casamento`, `corporativo`, `adulta`, `educamanto`, `loja`; `social` saiu);
  - `marketing_campanha_frentes`;
  - `marketing_ad_metrics` — única por plataforma + anúncio + dia;
  - `marketing_post_anuncios` — única por plataforma + anúncio;
  - `marketing_propostas`;
  - `marketing_diario` — `proposta_id` único.

#### Painel atribuído (feature 351) — `app/marketing/atribuicao_ops.py`

Contrato completo: `specs/351-painel-atribuido/contracts/api-351.md`. A regra da venda atribuída mora numa função
só (`atribuir_vendas`); a frente do evento continua em `comando_ops.frente_venda_sql` (a 348 troca pela coluna).

| Rota | Papéis |
|---|---|
| `GET /api/marketing/atribuicao?weeks\|start&end&dividir=frente\|anuncio\|peca\|conceito` | MARKETING, SUPERADMIN; o `valor` de cada venda só para SUPERADMIN real (`pode_ver_valor`) |
| `GET /api/marketing/calendario` | MARKETING, SUPERADMIN |
| `PATCH /api/marketing/calendario` | **só SUPERADMIN** real (403) |

Campos novos nos endpoints de antes (todos opcionais no React):
- `GET /api/marketing/desempenho`: cada frente ganha `vendas_atribuidas`, `faturamento_atribuido`,
  `custo_venda_atribuida`, `custo_venda_atribuida_desconto`, `estado_atribuido` e `mes_corrente`; a resposta ganha
  `atribuicao` (regra, `parcial`, `sem_frente`); `cac` ganha `new_clients_ads` e `value` passa a ser gasto ÷ clientes
  novos **de anúncio**.
- `GET|PATCH /api/marketing/frentes`: `meta_vendas_mes`, `verba_mes` (escrita: `metas`, `verbas`, só SUPERADMIN).
- `GET /api/marketing/propostas`: `frente`, `frente_nome`, `valor_*_num`, `impacto_mensal`, `teto`, `verba_mes`; a
  resposta ganha `impacto_aprovado_mes`.
- `GET|POST /api/marketing/diario`: o teste (`alvo_*`, `metrica`, `mudou_em`, `janela_dias`, `linha_base`,
  `controle_*`) e, na leitura, `teste` com o antes e o depois.
- `GET|POST|PATCH /api/marketing/posts`: `conceito`; cada anúncio ganha `no_ar`/`ultimo_gasto_em`; `resultado` ganha
  `conversas_reais`, `orcamentos`, `eventos`, `vendas`, `faturamento`, `custo_conversa_real`, `anuncios_no_ar`,
  `ultima_leitura`.
- `GET /api/marketing/temas-licenca`: `?pagina=` e `total`, `pagina`, `paginas`, `por_pagina` (50).
- `GET /api/conversas/funil`: `dividir` aceita também `frente`, `anuncio`, `peca`, `conceito` — sem dinheiro.
- Agente (rotas sem mudança): `…/comando` ganha `calendario`, `metas_do_mes` e `atribuicao`; `…/pedidos` aceita
  `conceito`; `…/propostas` aceita `frente`, `valor_antes_num`, `valor_depois_num` (ou lê o número do texto); a
  execução leva o alvo e a métrica para o diário; a fila `cards_prontos_sem_anuncio` inclui Agendado e Publicado.
- Sino: `notifications.kind = marketing.proposta` para cada SUPERADMIN ativo, na transação da proposta.

**Schema** (migration `a351b0c1d2e3`, aditiva, sobre `d334b2c4e6f8`):
- `marketing_frentes`: `meta_vendas_mes`, `verba_mes`;
- `marketing_calendario` (nova): frente × mês (`UNIQUE(frente, mes)`, `CHECK mes 1–12`), `meta_vendas`, `verba`,
  `foco`; 60 linhas semeadas com o foco da pesquisa de 17/11;
- `marketing_posts.conceito`;
- `marketing_propostas`: `frente`, `valor_antes_num`, `valor_depois_num`;
- `marketing_diario`: `alvo_platform`, `alvo_tipo`, `alvo_id`, `alvo_nome`, `metrica`, `mudou_em`, `janela_dias`,
  `linha_base`, `controle_tipo`, `controle_id`, `controle_nome`.

Núcleo de negócio de comissões: `app/financeiro/comissoes_ops.py`
(`resolve_month`, `get_month_entries`, `get_month_summary_by_seller`, `get_month_kpis`,
`pay_seller_month`). O Jinja legado `app/financeiro/routes.py` **não** importa deste módulo
(decisão explícita da 187).

### 3.6.2 Cobrança de material — `cobrancas_material_read.py` / `cobrancas_material_write.py` (feature 399)

Núcleo: `app/financeiro/cobranca_material_ops.py` (puro). Contrato completo, com corpos e erros:
`specs/399-cobranca-de-material/contracts/api.md`. Regras: [financeiro](regras-de-negocio/financeiro.md);
decisão: [previsto e gravado](decisoes/2026-12-21-desconto-de-material-previsto-e-gravado.md).
"Equipe" = `FIGURINO`, `CASTING`, `FINANCEIRO`, `SUPERADMIN` (403 para os demais).

| Método e rota | Papéis | O quê |
|---|---|---|
| `GET /api/cobrancas-de-material?situacao=` | equipe | `{items, totais, pode}`. `totais` (`em_aberto`, `aguardando` e as quantidades) é da casa inteira, não segue o filtro. `pode` = `{aprovar, cancelar, registrar_pagamento, ver_lancamentos}` de quem pede |
| `GET /api/cobrancas-de-material/<id>` | equipe | a cobrança com `fotos`, `sem_cache_a_pagar` e `pode_alterar`/`pode_excluir`; `lancamentos` só para `FINANCEIRO`/`SUPERADMIN` |
| `GET /api/cobrancas-de-material/pessoas?q=` · `…/pessoas/<talento_id>/eventos` | equipe | busca de artista para o formulário (sem acento) e os eventos em que a pessoa está escalada |
| `POST /api/cobrancas-de-material` | equipe | registra. De `SUPERADMIN` já nasce aprovada e avisa a pessoa; dos demais nasce aguardando e avisa os Superadmins (aviso interno `cobranca_material.aguardando`) |
| `PATCH` · `DELETE /api/cobrancas-de-material/<id>` | ver "O quê" | aguardando: o autor e o `SUPERADMIN` alteram e excluem. Em aberto: `FINANCEIRO`/`SUPERADMIN` alteram só a forma, o valor por cachê e a observação (valor, material e pessoa só o `SUPERADMIN`); não se exclui, cancela-se |
| `POST …/<id>/aprovar` | `SUPERADMIN` | corpo `{valor}` (o valor conferido na tela, pode ser diferente do registrado); 409 `ja_aprovada` |
| `POST …/<id>/cancelar` | `SUPERADMIN` | corpo `{motivo}` obrigatório; o que já foi quitado fica como histórico e o que falta deixa de ser cobrado; 409 `encerrada` se quitada ou já cancelada |
| `POST …/<id>/pagamentos` (multipart `valor`, `data`, `comprovante`) · `DELETE …/pagamentos/<pid>` | `FINANCEIRO`, `SUPERADMIN` | pagamento direto: comprovante obrigatório, valor até o saldo, data até hoje. Excluir reabre o saldo. Desconto de cachê não se exclui por aqui: volta-se a vaga a "Não pago" |
| `POST` · `DELETE …/<id>/fotos` | equipe (regra de `pode_alterar`) | até 6 fotos em `uploads/cobrancas_material/` (lidas pela equipe); comprovantes em `uploads/cobrancas_material_comprovantes/` (lidos por `FINANCEIRO`/`SUPERADMIN`), pelos papéis de `UPLOADS_ROLE_BY_SUBFOLDER` |

**Planilha de Pagamentos e página do evento (alterados pela 399).**
- `GET /api/financeiro/pagamentos`: item de cachê com desconto traz `amount` **líquido**, `cache_cheio` e
  `desconto_material: {valor, previsto, cobrancas: [{id, material, valor}]}`; `totals.desconto_material` soma o mês.
  O CSV (`/export`) e o lote do Cora usam o líquido.
- `POST /api/financeiro/pagamentos/set-status` (item `cache`) ganha `desconto_esperado`; o lote
  (`bulk-action`) ganha `role_descontos: [{id, desconto_esperado}]`. Ausente = 0. Se o servidor calcular outro
  desconto: 409 `desconto_mudou` na linha; no lote a vaga vai para `skipped` e as outras seguem.
- `POST /api/roles/<id>/payment-status` (página do evento) não conhece o desconto: vaga com desconto previsto
  saindo de "Não pago" devolve 409 `desconto_material` ("Marque o pagamento pela Planilha de Pagamentos").
- As três portas gravam por `cobranca_material_ops.marcar_caches`.

### 3.6.3 Valores fechados — `valores_fechados.py` (feature 401)

Núcleo: `app/financeiro/valor_fechado_ops.py`. Contrato completo: `specs/401-valor-fechado-de-cache/contracts/api.md`.
Regras: [financeiro](regras-de-negocio/financeiro.md); decisão:
[combinado no pacote, custo na vaga](decisoes/2026-12-28-valor-fechado-combinado-no-pacote-custo-na-vaga.md).

| Método e rota | Papéis | O quê |
|---|---|---|
| `GET /api/financeiro/valores-fechados` · `…/<id>` | `CASTING`, `FINANCEIRO`, `SUPERADMIN` | lista de pacotes; detalhe com pessoas, vagas, eventos do período e avisos. Limite, tabela, venda e elenco só para o `SUPERADMIN` |
| `POST` · `PATCH` · `DELETE …/<id>` | `SUPERADMIN` (papel real) | o pacote: `{nome, inicio, fim, data_pagamento?}`; 409 `no_banco` ao excluir com item pago |
| `POST …/<id>/pessoas` · `PATCH` · `DELETE …/pessoas/<pid>` | `SUPERADMIN` (papel real) | `{talent_id, valor, observacao?, vagas, divisao?}`; `vagas` = `{role_id}` ou `{event_id, funcao}` |

**Alterados pela 401.** `GET /api/financeiro/pagamentos` troca os itens `cache` das vagas cobertas por um item
`valor_fechado` por pessoa, no mês da data de pagamento dela; `set-status` e `bulk-action` aceitam esse item
(`valor_esperado`, `fechados`) e recusam a vaga coberta. A vaga do detalhe do evento ganha `valor_fechado`. As escritas de
elenco (`assign`, "Editar tudo", hora extra, `payment-status`) devolvem 409 `valor_fechado` ao tentar mudar o cachê dela.
No Portal, `valor_fechado` substitui o cachê, e os campos de cachê da vaga saem zerados.

### 3.6.1 PIX recebido — `pix_read.py` / `pix_write.py` (feature 318)

Núcleo: `app/financeiro/pix_ops.py` (regra de vínculo e respostas do "É esta?"),
`app/financeiro/pix_email_ops.py` (rodada da thread, claim, reavaliação, saúde), `app/financeiro/pix_aviso.py`
(leitor puro do aviso do Inter). Contrato: `specs/318-pix-recebido-por-email/contracts/api-318.md`.

| Método e rota | Papéis | O quê |
|---|---|---|
| `GET /api/pix?aba=conferir\|ligados` | COMERCIAL, FINANCEIRO, SUPERADMIN | fila "É esta?" ou ligados de 30 dias; o repasse da InfinitePay só para FINANCEIRO/SUPERADMIN; `flags` |
| `GET /api/pix/sem-comprovante` | COMERCIAL, FINANCEIRO, SUPERADMIN | a tarefa (23/10): pagamentos de PIX sem arquivo; incluir = `POST /api/events/<id>/payments` com `anexar_a` (só COMERCIAL, FINANCEIRO, SUPERADMIN); o sino `pix.sem_comprovante` vai ao FINANCEIRO e é marcado lido quando o arquivo entra |
| `GET /api/pix/saude` | COMERCIAL, FINANCEIRO, SUPERADMIN | última leitura, lidos/não entendidos/conta não cadastrada em 7 dias, contas vistas, `alerta` (`parada`\|`erro`) |
| `GET /api/pix/resumo-por-conta?meses=6` | FINANCEIRO, SUPERADMIN | Σ `event_payments.amount` por conta e mês (mês de SP) |
| `POST /api/pix/<id>/confirmar` `{event_id\|event_ids, novo?}` | COMERCIAL, FINANCEIRO, SUPERADMIN; repasse só FINANCEIRO/SUPERADMIN | liga pelo núcleo de comprovante; com comprovante manual do mesmo valor, `novo=false` concilia e `novo=true` cria outro; repasse só numa combinação sugerida |
| `POST /api/pix/<id>/descartar` `{event_id}` · `POST /api/pix/<id>/nao-e-venda` | idem | tira a venda das sugestões / tira o PIX da fila |
| `POST /api/pix/<id>/desfazer` | FINANCEIRO, SUPERADMIN | pagamento de PIX sem arquivo sai; com arquivo ou conciliado vira manual; o PIX volta a "para conferir" |
| `GET`/`PATCH /api/pix/config` | SUPERADMIN | interruptor (ligar grava `pix_email_ativo_desde`), pagadores próprios, número das contas |

Alterados: `POST /api/events/<id>/payments` ganha `conta_id`, `anexar_a` (arquivo no pagamento de PIX sem
arquivo) e `forcar_novo`; sem eles, comprovante do mesmo valor de um PIX que já entrou volta **409
`possivel_duplicata`** (checado no núcleo, sob a trava do grupo). `DELETE /api/payments/<id>` recusa com **409
`pagamento_de_pix`** o pagamento ligado a PIX (sai pelo "Desfazer"; o Jinja recusa com flash). `GET /api/events/<id>`
traz `pagamentos.items[].origem/conta_id/conta/pix` e `pagamentos.contas`. `/api/dashboard` → `comercial.pix_para_conferir`.

**Feature 397 — ISS retido no comprovante** (núcleo `app/financeiro/iss_retido_ops.py`; regra em
[financeiro](regras-de-negocio/financeiro.md), "ISS retido pela cliente"). Tudo aditivo e opcional:

- `POST /api/events/<id>/payments` (multipart) aceita `iss_retido` (decimal com ponto; vazio, ausente ou zero =
  sem retenção). Vale também com `anexar_a`: o valor vai para o pagamento de PIX que já existia, e campo
  vazio não apaga o que havia.
- `PATCH /api/payments/<id>` aceita `iss_retido` no corpo JSON, junto de `amount` ou sozinho. **Chave ausente
  = mantém o gravado** (bundle em cache não apaga retenção); `null`, `""` ou `0` retiram.
- Recusas, todas **400** com `error.fields.iss_retido` e nada gravado (nem o arquivo): valor inválido ou
  negativo; evento cancelado; cortesia ou permuta; venda sem valor; soma do ISS retido da venda (grupo
  inteiro) acima de `ISS_ALIQUOTA_MAXIMA` (5%) do valor dela. Mensagens em `app/constants.py`
  (`MSG_ISS_RETIDO_*`).
- `GET /api/events/<id>`: `cobranca.iss_retido` (o da venda, grupo inteiro), `pagamentos.items[].iss_retido`
  e `pagamentos.iss_retido_total` (os deste evento). `cobranca.recebido` segue sendo só dinheiro;
  `cobranca.outstanding`, `quitado`, `sinal_pendente` e o vencimento já contam o ISS retido.
- `GET /api/dashboard`: cada linha de `comercial.pending_payments[]` ganha `iss_retido`; `saldo` já o desconta
  e `received` não o inclui. Venda coberta por recebido + ISS retido sai da lista.
- `GET /api/financeiro/dashboard`: `paineis.a_receber_clientes` e a situação de cada evento contam o ISS
  retido como coberto; `dre.{realizado,projetado,total}.iss_retido` sempre (zero sem retenção) e `impostos`
  pela regra do maior (provisão × ISS retido, por venda).
- `GET /api/vendas/pipeline`: `payment_status` conta o ISS retido como coberto (o payload não leva o recebido).
- O histórico do evento cita o ISS retido ao inserir, anexar e corrigir.

**Thread `pix-email`** (`app/__init__.py`, 900 s): claim em `import_state` (`key='pix_email'`), lê por IMAP só
leitura a caixa `MAIL_USERNAME` (`fetch_messages`, `FROM no-reply@inter.co SUBJECT "Pix recebido"`, 3 dias),
guarda cada aviso num commit próprio e decide em outro (um aviso que quebra fica `novo`, volta na próxima rodada e
o erro vai para `site_settings.pix_email_ultimo_erro`); reavalia por 7 dias o PIX sem venda. Config:
`PIX_EMAIL_SWEEP_ENABLED` (default `"false" if _suppress_mail() else "true"`), `PIX_EMAIL_SWEEP_INTERVAL=900`,
`PIX_EMAIL_LOOKBACK_DAYS=3`; e o interruptor da tela `site_settings.pix_email_ativo` (nasce desligado). A Prime chega
à caixa por um filtro do Gmail de joao@primedreams (criado em 22/10/2026).

### 3.7 Gastos — `gastos_read.py` / `gastos_write.py`
`GET /api/gastos`, `/api/gastos/eventos`, `/api/gastos/funcionarios`, `/api/gastos/recorrentes` ·
`GET /api/gastos/recorrentes/<id>/historico` (**feature 189**) ·
`POST /api/gastos` (+ `/<id>/aprovar`, `/rejeitar`, `/vincular-evento`) · `PATCH|DELETE /api/gastos/<id>` ·
recorrentes: `POST /api/gastos/recorrentes` (+ `/<id>/toggle`, `/preencher`, `/pular`),
`PATCH|DELETE /api/gastos/recorrentes/<id>`,
`POST /api/gastos/recorrentes/entry/<id>/{pagar,reabrir}`, `DELETE .../entry/<id>`.

**Fornecedores (feature 352).** `GET /api/gastos/fornecedores` → `{fornecedores, categorias, can_manage}`; cada fornecedor `{id, nome, pix, categoria_padrao, ativo, gastos, total_aprovado, ultimo_gasto}` — os três totais só para Financeiro/Superadmin (`null` para os demais, que também não recebem os arquivados); totais numa consulta agregada. `POST /api/gastos/fornecedores` (201) e `PATCH /api/gastos/fornecedores/<id>` (nome, pix, categoria_padrao, ativo): 400 `fields.nome` ("Informe o nome do fornecedor." / "Já existe um fornecedor com este nome."), `fields.categoria_padrao`; renomear reescreve `supplier_name` dos gastos ligados. `POST /api/gastos/fornecedores/<id>/juntar` `{destino_id}` → `{fornecedor, gastos_movidos}`; 400 `fields.destino_id` para o próprio ou inexistente; a origem é apagada. `POST /api/gastos` (multipart) e `PATCH /api/gastos/<id>` aceitam `fornecedor_id`; o gasto liga pelo id, senão pelo nome normalizado, senão cadastra (`fornecedor_ops.resolver_para_gasto`). `_expense_dict` ganha `fornecedor_id`. Contrato: `specs/352-fornecedores-gastos-extras/contracts/api.md`.

**Parcelas (feature 353).** `POST /api/gastos` aceita `parcelas` (texto JSON `[{data, valor}]`, 2 a 24) e `PATCH /api/gastos/<id>` aceita `parcelas` (`[{id?, data, valor}]`): **ausente** = intocadas (e o `amount` tem de ser a soma, senão 400 `fields.amount`), **`[]`** = volta a um pagamento, **lista** = substitui. Com parcelas o `amount` enviado é ignorado (vale a soma). Parcela `pago`/`no_banco` não muda nem sai: 400 em `fields["parcelas.N.data|valor"]` ou `fields.parcelas`. Outros 400: `parcelas` (menos de 2, mais de 24, "Este gasto não pode ser parcelado."), `parcelas.N.data`, `parcelas.N.valor`. O gasto (`_expense_dict`) ganha `parcelas: [{id, numero, data, valor, payment_status}]`. Núcleo `app/gastos/parcela_ops.py`; contrato: `specs/353-gasto-extra-parcelado/contracts/api.md`.

**Feature 306 — a devolução de cancelado travada.** As seis portas de gasto avulso (`POST
/api/gastos`, `…/aprovar`, `…/rejeitar`, `PATCH`, `DELETE` e `…/vincular-evento`) mantêm o gate e
a ordem de hoje e, depois deles, travam o evento da devolução (no vínculo trocado, os dois, por id)
e relêem o gasto. Devolução à cliente ligada a evento cancelado → **409** `codigo:
"devolucao_travada"` (`gastos_ops.GastoLockedError`), com o `event_id` e, em `fields`, o campo que
chegou diferente do gravado (`amount`, `expense_date`, `category` ou `event_id`; `status` no
aprovar e no rejeitar; `id` no excluir): valor, data, categoria e vínculo só mudam pelo "Alterar
devolução" (§3.3). Nome, PIX e descrição ficam livres, e `approved_with_edits` nunca acende. O
caminho inverso também é 409: criar devolução ligada a evento cancelado, ou mudar a categoria ou o
vínculo de um gasto para que vire uma. Criar com `disbursement_type: "cliente"`, ou converter para
ele, → **400** `fields.disbursement_type` ("Devolução à cliente nasce pelo cancelamento do
evento"). `GET /api/gastos` ganha `locked` e `event_cancelled` em cada gasto, e `categories` traz
"Multa de cancelamento".

**`GET /api/gastos` (feature 314).** Cada gasto ganha `situacao`, que diz onde ele está, numa palavra:
`aguardando_aprovacao` · `a_pagar` · `no_banco` · `pago` · `rejeitado`. Também vem nas respostas de escrita que usam
o mesmo `_expense_dict`. A regra é uma só, `gastos_ops.situacao_do_gasto`, e a primeira que casa vence:

1. rejeitado;
2. pendente (mesmo com `paid_at_creation`);
3. **pago**: `payment_status = "pago"`, **ou** `paid_at_creation`, **ou** sem `disbursement_type`;
4. `no_banco`;
5. `a_pagar`.

Os dois últimos casos do "pago" nunca entram na Planilha de Pagamentos (`api_financeiro_pagamentos` só leva o
aprovado com desembolso e sem `paid_at_creation`), então só a regra os resolve. Gate, parâmetros e `totals` não
mudam. `totals` (gestão) segue com as chaves `todos`/`pendente`/`aprovado`/`rejeitado` e, desde a 314, a tela não o
lê: os cartões somam a lista recortada (dívida 165). Sem parâmetros: busca, categoria, desembolso, mês e situação
recortam na tela.

**`GET /api/gastos/recorrentes` (payload, feature 189).** Além de `grupos`/`month_ref`/
`is_current_month`/`type_labels`/`frequency_labels`/`alerts`, devolve `ref_year`, `ref_month`,
`weekday_labels`, `somas` (estimativa mensal por tipo, só contas ativas) e
`programado_pendente_total`. Cada conta em `grupos[<tipo>]` traz, além das colunas do model, os
rótulos derivados `expected_label`, `dia_label`, `vigencia_label`, `parcelas_summary` (só
`programado`), `estimated_monthly`, `has_entries` (bloqueia exclusão), `occurrences`
(cobranças no mês de referência; **`0` = fora do ciclo/vigência**) e `entries` (todas as
parcelas — só `programado`).

**`GET /api/gastos/recorrentes/<id>/historico` (feature 189).** Todos os
`RecurringExpenseEntry` da conta, do `month_ref` mais recente para o mais antigo:
`{conta_id, conta_name, entries[]}`. Gate `gastos_ops.is_financeiro`; 404 para conta inexistente.
Equivale ao painel `?conta=<id>` da tela Jinja legada.

**Núcleo de negócio (`app/gastos/gastos_ops.py`).** `estimate_monthly_cost(conta)` normaliza a
frequência para custo mensal (semanal ×4, quinzenal ×2, anual ÷12; conta variável usa o teto da
faixa; `programado` retorna 0) e `recurring_summary(contas)` monta `somas` +
`programado_pendente_total`. Fonte única: a view Jinja `app/gastos/routes.py::recorrentes` e o
endpoint da API chamam as mesmas funções (feature 189 — antes a lógica vivia inline na view).

### 3.8 Clientes — `clientes_read.py` / `clientes_write.py`
`GET /api/clientes/`, `/api/clientes/search`, `/api/clientes/<id>`, `/api/clientes/avaliacoes`,
`/api/clientes/metricas` · `POST /api/clientes/quick-create` · `PATCH|DELETE /api/clientes/<id>`.

**Feature 220**: `GET /api/clientes/<id>` inclui `form_history[]` (`{id, form_type_label,
event_date, created_at, event_id, event_title}`) — festas registradas em formulário, inclusive as
anteriores à agenda de 2026 (fonte: `client_ops.list_client_form_history`). Novo
`GET /api/clientes/metricas` → `{new_by_month: [{month, total, formulario, kommo, manual}] (12m,
cronológico; Kommo conta por kommo_created_at), recurring_clients, clients_with_event}`
(`client_ops.client_metrics`).

**`GET /api/clientes/avaliacoes`** (feature 197) — cada item de `feedbacks[]` e `attention[]` vem
com o relacionamento aninhado: `{id, score, comment, tags[], submitted_at, event: {id, title,
event_date} | null, client: {id, full_name} | null}`, mais o bloco `kpis: {media_geral,
total_avaliacoes, percentual_5_estrelas}` calculado sobre o recorte filtrado. `client.full_name`
cai para `ClientFeedback.client_name` (nome digitado no formulário público) quando o evento não
tem cliente vinculada — nesse caso `client.id` é `null`. O núcleo continua em
`client_ops.summarize_feedback`, que carrega evento+cliente com `joinedload` (evita N+1) e casa a
tag pelas **duas** formas do JSON (escapada e literal) com `ESCAPE '!'` — o `LIKE` do PostgreSQL
consome a barra invertida de `\uXXXX` como escape, e por isso o filtro por tag não funcionava.

**Feature 350 — base autorizada** (`clientes_base_read.py` / `clientes_base_write.py`; contrato completo
em `specs/350-base-autorizada/contracts/api.md`):

- `GET /api/clientes/<id>` ganha `pode_prospectar`, `consentimentos` (`novidades`, `historico[]`,
  `textos`, `origens` e — só Comercial/Superadmin — `criancas[]`), `indicado_por`, `indicacoes[]`,
  `parceiro` e `flags.pode_editar_base`; `GET /api/clientes/` ganha `flags`.
- `POST|DELETE /api/clientes/<id>/consentimentos/novidades` `{origem, referencia?}` — origem da lista
  fechada (`Conversa`, `Resposta ao orçamento`, `Telefone`, `Pessoalmente`); idempotente.
- `POST /api/clientes/<id>/criancas` `{primeiro_nome, nascimento, aceite: true, origem}` → 201;
  `DELETE /api/clientes/<id>/criancas/<cid>` (criança de outra ficha → 404).
- `PATCH /api/clientes/<id>/indicacao` `{indicado_por_id?, parceiro_id?}` — só as chaves enviadas.
- `GET /api/clientes/aniversarios?dias=60` (1–120) — crianças com os **dois** aceites.
- `GET /api/parceiros?inativos=1`, `POST /api/parceiros`, `PATCH /api/parceiros/<id>` (inclui `ativo`).
- `GET /api/pos-evento` (últimos 7 dias até agora, sem satélite nem ensaio);
  `GET /api/events/<id>/pos-evento?fotos_url=` (prévia; gera o token de avaliação na primeira
  leitura); `POST /api/events/<id>/pos-evento` `{canal: copiado|conversa, fotos_url?}` — cancelado
  409 `cancelado`; conversa: 503 `nao_configurado`, 409 `sem_conversa` / `janela_fechada` /
  `envio_travado`, 502 `envio_falhou`. Envio por `envio_ops.enviar_texto` com chave
  `pos-evento-<id>-<tentativa>`.
- Público: `GET /api/avaliar/<token>` ganha `consentimento` (ausente sem contratante);
  `POST /api/avaliar/<token>/consentimento` (10/h) `{novidades: aceitar|retirar|null, versao_novidades,
  crianca?, versao_aniversario}` → 409 `sem_ficha` / `texto_mudou`, 410 cancelado.
- `POST /api/conversas/<id>/modelo`: modelo de categoria `MARKETING` sem aceite na ficha da conversa →
  **409 `sem_aceite`** (a Meta não é chamada). `cliente.aceite_novidades` na conversa.
- Saída automática (sem endpoint): o aviso do WhatsApp com a mensagem inteira igual a uma palavra de
  saída (`aviso_ops._gravar_recebida`; Instagram em `instagram_ops`) e o erro **131050** (status em
  `_aplicar_status`, recusa síncrona em `envio_ops._registrar_falha`) retiram o aceite da ficha.
- `POST /api/orcamento/calcular`: `quote.message` termina com o convite "Responda *QUERO*" (o PDF não).

### 3.9 Catálogo público (anônimo) — `catalogo_read.py`
`GET /api/catalogo`, `/api/catalogo/categorias`, `/api/catalogo/categoria/<slug>`,
`/api/catalogo/<slug>` · **`GET /api/catalogo/elenco-busca`** (autenticado —
`COMERCIAL`/`FIGURINO`/`SUPERADMIN`; devolve Temas + Personagens com `photo_url` e
`figurino_sheet_id`; alimenta a busca visual de elenco e o vínculo pelo lado da Ficha).
Desde a 381, cada item de `GET /api/catalogo` traz **`personagens`**: nomes dos personagens ativos do
tema, na ordem do elenco (`[]` em item sem elenco). Só na grade geral; `/categoria/<slug>` e os
`related` do detalhe não trazem o campo.

### 3.10 Gerenciador de catálogo — `admin_catalogo_read.py` / `admin_catalogo_write.py`
| Método | Rota |
|---|---|
| GET | `/api/admin/catalogo`, `/api/admin/catalogo/<item_id>`, `/api/admin/catalogo/tags`, **`/api/admin/catalogo/personagens`** (feature 235 — personagens por identidade, com os temas de cada um), **`/api/admin/catalogo/categorias`** (feature 300 — só a lista de categorias, para o seletor do formulário de edição; antes ele chamava a listagem inteira, 458 produtos com todo o elenco, para desenhar 39 opções. SUPERADMIN, mesmo gate do `POST` no mesmo caminho) |
| POST | `/api/admin/catalogo`, `/api/admin/catalogo/categorias`, `/api/admin/catalogo/<item_id>/toggle-ativo` |
| PATCH/DELETE | `/api/admin/catalogo/<item_id>` |
| POST | `/api/admin/catalogo/<item_id>/personagens` · **`/api/admin/catalogo/<item_id>/personagens/reaproveitar`** (feature 235 — `{"figurino_sheet_id"}`: põe no elenco deste tema um personagem que já existe; 400 se a ficha já estiver no tema) |
| PATCH/DELETE | `/api/admin/catalogo/personagens/<character_id>` |
| POST | **`/api/admin/catalogo/personagens/mover-em-massa`** (feature 186) |
| GET | **`/api/admin/catalogo/conferencia`** (feature 360 — fila da conferência de personagens; `tipo`, `situacao`, `q`; contadores sempre da fila inteira) · **`/api/admin/catalogo/conferencia/<item_id>`** (fotos, proposta da leitura, decisões, `na_fila`, vizinhos a conferir) |
| POST | **`/api/admin/catalogo/conferencia/carregar`** (carga idempotente da leitura versionada) · **`…/conferencia/<item_id>/conferir`** · **`…/conferencia/<item_id>/reabrir`** · **`…/conferencia/<item_id>/personagens`** (acrescenta) |
| PATCH | **`/api/admin/catalogo/conferencia/<item_id>`** (`tipo`, `ficha_id`, `observacao`) · **`/api/admin/catalogo/conferencia/personagens/<id>`** (`nome`, `ficha_id`, `decisao`, `sem_foto`, `observacao`) |
| DELETE | **`/api/admin/catalogo/conferencia/personagens/<id>`** (só personagem acrescentado à mão; o da leitura devolve 409 `da_leitura`) |
| GET | **`/api/admin/catalogo/conferencia/gravacao`** (feature 364 — quanto do conferido falta gravar) |
| GET | **`/api/admin/catalogo`** *(feature 365)* — campos novos por item: `licenca_origem`, `liberado_anuncio`, `licenca_sugestao`, `licenca_sugestao_motivo`; filtros novos `licenca`, `anuncio`, `sugestao=1`; com `pagina` devolve 60 por página e `total`, `pagina`, `paginas`, `por_pagina`; sempre devolve `resumo` (`fichas`, `licenca`, `com_sugestao` do recorte inteiro) e `pode_liberar_licenciado` |
| POST | **`/api/admin/catalogo/lote`** e **`/api/admin/catalogo/personagens/lote`** (feature 365 — `{ids, acao: inativar|ativar|excluir}` numa transação; devolve `{feitos, ignorados}`; SUPERADMIN) |
| GET | **`/api/admin/catalogo/personagens/fotos-perdidas`** (feature 365 — `{perdidas, com_leitura, sem_leitura}`: personagens cuja foto não existe no disco; SUPERADMIN) |
| POST | **`/api/admin/catalogo/personagens/recuperar-fotos`** (feature 365 — trata até 40 por chamada: recorta da galeria quem tem leitura em `app/admin/dados/fotos_recuperadas.json`, limpa a foto dos demais; devolve `{recuperadas, sem_foto, restantes}`; só toca foto que não existe no disco; SUPERADMIN) |
| POST | **`/api/admin/catalogo/conferencia/gravar`** (feature 364 — grava no catálogo um lote de até 10 itens conferidos e devolve `restantes`; **é a única rota da conferência que escreve no catálogo**: cria `catalog_characters` com foto recortada e liga `catalog_items.figurino_sheet_id` do avulso; idempotente por `gravado_em` + `catalog_character_id`) |

> **Conferência de personagens (feature 360)** — módulos `admin_catalogo_conferencia_read.py` / `_write.py`, núcleo
> `app/admin/catalog_conferencia_ops.py`. Recusas: 400 com `fields`; 404 para item inexistente ou sem leitura; 409
> `conferido` / `nao_conferido` / `da_leitura`. Toda rota de decisão devolve `{conferencia, situacao}`. **Nenhuma
> destas rotas escreve em `catalog_items`, `catalog_characters`, fotos ou fichas.** Contrato completo:
> `specs/360-conferencia-de-personagens/contracts/conferencia-api.md`.

Ops: `app/admin/catalog_ops.py`, `app/admin/catalog_character_ops.py`
(`unique_character_slug`, `create_character`, `update_character`, `delete_character`,
`move_characters`, validação de `video_url` e de extensão de foto).

### 3.11 Administração — usuários e configuração
`admin_users_read/write.py`: `GET /api/admin/users`, `/api/admin/users/<id>` ·
`POST /api/admin/users` (+ `/<id>/salary`, `/grant-access`, `/reset-password`) ·
`PATCH /api/admin/users/<id>`, `/<id>/pix` · `DELETE /api/admin/users/<id>` ·
**`PATCH`/`DELETE /api/admin/users/<id>/salary/<salary_id>`** (feature 218 — corrigir/excluir faixa
do histórico salarial; **só SUPERADMIN**, enquanto registrar salário é SUPERADMIN ou FINANCEIRO).
As duas devolvem `payments_resynced`: o núcleo (`user_ops._rechain_salary_history` +
`_resync_salary_payments`) reencadeia os `end_date` e realinha os `SalaryPayment` **não pagos** ao
valor corrigido, reatando só a FK dos já pagos e preservando os `SalaryAdvance`.

`DELETE /api/admin/users/<id>` ganhou o bloqueio `cancelamentos` (feature 306): quem é vendedor ou
beneficiário congelado de um cancelamento (`event_cancellations.seller_id`/`commission_seller_id`,
FKs sem `ondelete`) não se exclui. Mesmo status e formato dos outros bloqueios: `400 {error:
{message, blockers}}` (`user_ops.UserDeletionBlockedError`).

`admin_config_read/write.py`: `GET /api/admin/settings`, `/logs`, `/desempenho`, `/sync-status`,
`/migrar-arquivos/status`, `/importar-catalogo/status` · `PATCH /api/admin/settings` ·
`POST /api/admin/sync/run`, `/portal-announcement`, `/migrar-arquivos/start`,
`/importar-catalogo/start`.

Feature 310: `GET /api/admin/settings` acrescenta `virtuais_pagamento_ativo` e
`virtuais_pedidos_aguardando` (pedidos `reservado`/`aguardando` — a tela mostra o número antes de
regerar o segredo). `PATCH /api/admin/settings` aceita `virtuais_pagamento_ativo` (bool); InfiniteTag
inválida → **400** com `fields.infinitepay_handle` (`config_ops.ConfigValidationError`, com rollback);
`infinitepay_regenerate_token` passa o atual a `_anterior` por 24 h; e `educamanto_seller_id`,
`email_notifications_enabled`, `whatsapp_form_number` e `release_date` só mudam se vierem no envio
(§2.10).

`POST /api/admin/sync/run` com `action: "cleanup_past"` (feature 303): cada linha de `results[]`
traz `removed`, `marcados`, `movidos`, `desmarcados`, `inconclusivos` e `falhas` (números), com
`ok` falso quando há falha ou erro de consulta (`err`); a `message` diz as seis somas no texto fixo
do contrato da 303. `sync_now` não muda (não limpa).

### 3.12 Revisão de mídia — `revisao_read.py` / `revisao_write.py`
`GET /api/revisao`, `/api/revisao/reviewer-options`, `/api/revisao/<space_id>`,
`/api/revisao/<space_id>/asset/<asset_id>`, `/api/revisao/asset/<id>/comments` ·
`POST /api/revisao`, `/<space_id>/upload`, `/asset/<id>/replace`, `/asset/<id>/finalize`,
`/asset/<id>/comment`, `/comment/<id>/resolve` · `PATCH /api/revisao/<space_id>/reviewers`,
`/api/revisao/asset/<id>/status` · `DELETE` de espaço, asset e comentário.

### 3.13 Orçamento e EducaManto
Orçamento: `GET /api/orcamento/{opcoes,personagens-no-dia,distancia,settings,historico,historico/<id>}` ·
`POST /api/orcamento/{calcular,salvar,settings,settings/especiais}` ·
`GET /api/orcamento/historico/<id>/pdf` · `POST .../enviar-email` · `DELETE .../historico/<id>` e
`/settings/especiais/<nome>`.
`GET /api/orcamento/historico/<id>` retorna, desde a feature 190, também `form_snapshot` (estado
bruto de entrada do formulário) além do `quote` congelado — usado pela tela de histórico para a
ação "Recalcular" (mudança aditiva, retrocompatível).
**Feature 262 (sem migration)**: payload de `/calcular`, `form_snapshot` e `quote` ganham
`deslocamento_responsavel: "manto"|"cliente"` ao lado de `fora_sp` — chave ausente ≡ `"manto"`
(comportamento antigo). No modo `"cliente"` o veículo sai da conta (só adicionais fora-SP/show),
a mensagem/PDF ganham a frase de responsabilidade, `_build_orcamento_prefill` grava
`transport_value` sem o veículo e o carrinho (`casting_ops.valor_transporte_papel`) vale zero.
**Feature 307 (sem migration) — data especial pela data do evento.** `POST /calcular` resolve
`settings.faixa_especial(event_date)` (recorte `MM-DD` ∈ `datas_especiais.<faixa>.dias`): com
faixa, o markup é o dela (receptivo e show), os especiais com sobrescrita levam o cachê da faixa,
o coordenador usa a lista `coordenador` (com e sem show) e todo outro performer sobe ao `piso`
(`pricing.cache_na_faixa`, fonte única com o teto das vagas) — tudo ANTES de brinde, noturno,
técnico, maquiador, transporte, acréscimos e NF, que seguem iguais. O `quote` ganha
`data_especial: {chave, rotulo, markup[4], nota_mensagem} | null` (a nota vai junto porque o PDF e o
orçamento congelado não releem a tabela) e `markup_used` passa a ser o markup aplicado; a memória
marca "cachê da data especial"/"piso da data especial" e a linha "× Markup" leva o detalhe
`"<rótulo> · DD/MM"`; mensagem e PDF trazem a nota em itálico após a frase de deslocamento. Sem
faixa (data vazia, snapshot antigo, EducaManto — que remove `event_date` em `_totais_contratacao`)
a conta é byte a byte a de antes (fora "Papai Noel"/"Ajudante do Noel", que mudaram na tabela
normal). `GET /orcamento/opcoes` (`_require_vendas`) e `GET /orcamento/settings` devolvem
`settings` inteiro já migrado — `datas_especiais` e os especiais com "Ajudante do Noel" — e a
calculadora lê os dias de lá para a dica com a data vazia: **não enxugar o bloco do `/opcoes`**.
`POST /settings` aceita `datas_especiais` validado no núcleo (`settings.validar_datas_especiais` →
`SettingsValidationError`; 400 `"Datas especiais inválidas."` com `fields`): `datas_especiais` →
"bloco inválido"; `datas_especiais.<faixa>` → "faixa inválida" (chave `^[a-z0-9_]{1,30}$`);
`.rotulo` → "informe o rótulo" / "rótulo com mais de 60 caracteres"; `.dias` → "informe os dias
(DD/MM)" / "dia inválido: <MM-DD>" / "dia repetido: <DD/MM>" / "<DD/MM> já está na faixa <outra>"
(lista vazia = faixa desligada); `.markup` → "4 valores entre 1 e 6 (coeficiente)" (gravado com 2
casas HALF_UP); `.coordenador`/`.piso` → "4 valores em R$" (≥ 0 por `parse_brl`, finito); `.cache`
→ "sobrescritas inválidas"; `.cache.<nome>` → "especial desconhecido: <nome>" / "4 valores em R$
maiores que zero (remova a sobrescrita para usar o piso)" — zero é recusado porque a sobrescrita
passa por fora do piso e viraria cachê zero na venda E no teto da vaga; `.nota_mensagem` → "nota
com mais de 200 caracteres" (quebras de linha viram espaço). O bloco enviado substitui o salvo e
corpo inválido não grava nada. Desligar a faixa é `dias: []`; **remover a chave `natal` não
desliga** — a carga seguinte (`_migrar_307`) recria a faixa padrão com 24 e 25/12. "Ajudante do
Noel" é injetado na tabela normal salvo se estiver em `especiais_excluidos`; sobrescrita de
especial que não existe na tabela (excluído ou renomeado) é descartada na carga, e `DELETE
/settings/especiais/<nome>` tira a sobrescrita do especial das faixas. O teto das vagas
(`_compute_performer_caches(snapshot, horas_extra, data_evento)`) honra a faixa pela data do
**evento** na criação (`_create_event_core`) e no vínculo 273 (`orcamento_evento_ops.data_do_evento`)
e pela data do orçamento no prefill.
**Feature 309 (sem migration) — produtos de tabela.** `POST /calcular` aceita `produtos: [{chave}]`
ao lado de `performers` (lista, repetição permitida, ausente = conta de hoje; chave desconhecida ou
produto apagado → 400 `fields.produtos` 'O produto "X" não está mais na tabela de preços…'). Fonte
única `app/orcamento/produtos.py`: o preço do produto (`preco` ou `por_faixa.<faixa>.preco` pela
faixa da 307; sem preço na faixa → estimativa `Σ cachês das vagas × fator_cache × markup`, marcada)
entra DEPOIS de "= Após markup" e ANTES de brinde, noturno, técnico, maquiador, transporte,
acréscimos e NF — igual nas 4 colunas e fixo na régua >4h (`produtos.total_na_duracao`, também no
prefill e em `_total_da_duracao`/`fator_regua`); o coordenador do produto não é cobrado em dobro
(`split_coordenadores`: `total = max(qty, inclusos)`, só `total − inclusos` na fórmula); UM
Maquiador por orçamento (`incremento_make`); noturno só com `inclui_noturno: false`; personalizado
"valor final" vence tudo e "multiplicador" não multiplica o produto. O `quote` traz SEMPRE
`produtos: [{chave, rotulo, descricao, detalhes, preco_aplicado, faixa_chave, estimado, vagas[labels]}]`,
`produtos_total`, `coordenadores_inclusos`, `avisos: [str]` (deduplicados) e `valor_unico: bool` (só
produto, sem avulso e sem coordenador da fórmula — a tela e o PDF rotulam "Preço de tabela" por ela;
vazios/false sem produto — a presença das chaves é o sinal de backend novo para o React), linhas
`tipo: "produto"` + "= Após produtos" na
`memoria`, os personagens do produto em `team_lines`, o bloco "🎅 *rótulo* (descrição): *R$ X*" na
`message`, com `_detalhes_` em itálico na linha de baixo (309b; uma vez por texto — no PDF, até 3 linhas) (só produto = UM valor: `show_1h` apenas, `total_custom` null, PIX único — e, quando NF,
transporte, BV ou noturno por fora mudam o total, ou há dois exemplares, o bloco "Total da visita" com
VALOR TOTAL e logística); o `snapshot` grava `produtos` com preço E vagas congelados e `produtos_total`
(0 no personalizado "valor final": o produto não está dentro do digitado — régua do evento linear; no
multiplicador a régua não reaplica % nem NF). Acima de 4h, `acrescimos_do_orcamento` refaz as linhas
UMA a uma (fixa × h ÷ 4; % sobre a base da duração com o produto fixo — `produtos.base_na_duracao`). Sem produto a conta é byte a byte a
de antes (gabarito `specs/309-…/verify_309_golden.json`). `GET /orcamento/opcoes` e `GET
/orcamento/settings` devolvem `produtos` e `produtos_estimativa` já migrados (**não enxugar**).
`POST /settings` aceita `produtos` e `produtos_estimativa` (ramo DEPOIS de `datas_especiais`;
`settings.validar_produtos` → 400 `"Produtos de tabela inválidos."` com `fields`): `produtos` →
"bloco inválido"; `produtos.<chave>` → "produto inválido" (`^[a-z0-9_]{1,30}$`); `.rotulo` →
"informe o rótulo" / "rótulo com mais de 60 caracteres"; `.descricao` → "descrição com mais de 120
caracteres" (parênteses externos são tirados — mensagem, PDF e tela já os põem); `.detalhes` → "texto
com mais de 300 caracteres" (quebra de linha vira espaço — quebraria o itálico do WhatsApp); `.preco` → "preço
em R$ maior que zero e até 100.000"; `.por_faixa.<faixa>.preco` → idem (faixa inexistente é
DESCARTADA com aviso em `avisos` do 200, não 400); `.vagas` → "de 1 a 10 vagas"; `.vagas.<i>.label`
→ "informe o nome da vaga"; `.vagas.<i>.tipo` → "tipo de vaga desconhecido: <tipo>"; `.vagas.<i>.cache`
→ "cachê em R$ maior que zero e até 100.000, ou vazio para usar a tabela"; `.vagas.<i>.needs_makeup`
→ "verdadeiro ou falso" (só em especial/ator; nos demais o campo é ignorado); label de especial fora
da tabela → aviso (a vaga nasce sem teto); `produtos_estimativa.fator_cache` → "fator maior que
zero"; `.markup` → "markup entre 1 e 6 (coeficiente)". Chave `produtos` AUSENTE no corpo = mantém o
salvo; corpo inválido não grava nada. Teto das vagas: `_compute_performer_caches` emite primeiro as
vagas `character` dos produtos a partir das vagas CONGELADAS do snapshot (flat nas 4 colunas, cachê
pela tabela vigente na data do evento — 600 / 270 / 250 / 250; 1.000 / 650 / 500 / 250 na faixa —,
`cap_notes` "cachê da tabela · produto …", `origem: "produto"`; produto apagado ou especial fora da
tabela → `cache_Nh: null` com nota, nunca 0; snapshot sem vagas congeladas de um produto apagado →
fantasma sem vagas, nunca exceção), depois `performers`, depois extras (coordenadores do produto → da
fórmula → Técnico → UM Maquiador — nunca 0: a vaga do produto sem make contada vale a 1ª maquiagem, e um
cachê FIXO digitado na vaga maquiador do produto é honrado); prefill = criação (pareamento posicional) e
o vínculo 273 casa por nome — os itens de coordenador são consumidos em sequência (os primeiros às
vagas existentes, as sobras viram vagas novas), porque desde a 309 o do produto (250 flat) e o da
fórmula (show/régua) diferem. `resumo_do_orcamento` conta os personagens e as makes do produto. O
EducaManto remove `produtos` em `_totais_contratacao`. CLI pós-deploy:
`specs/309-produtos-de-tabela/rebaixar_tetos_noel_309.py` (dry-run; `--execute` rebaixa pela
DIFERENÇA da coluna — 712→600, 800→650, 423→270… — lendo a base na nota do teto da 239 (cobre 762 =
712 + noturno, fora de SP e 2h–4h) só em "Papai Noel"/"Ajudante do Noel" sem cachê e sem artista, em
eventos desde 16/10/2026; nome diferente ou base fora da lista só no relatório).
**Feature 313 (sem migration) — desconto negociado, PIX que vale o maior e a ordem da conta.** Chaves e tipos em
`specs/313-desconto-e-pix-na-calculadora/data-model.md`; o contrato em `contracts/api.md`. `POST /calcular` aceita
`desconto_pct` (0 ≤ d < 100) **ou** `desconto_valor` + `desconto_duracao` (`"1h".."4h"|"extra"`: o valor final de uma
duração; o servidor acha o % exato sobre o cheio dela e ignora `desconto_pct`; igual ao cheio ± R$ 0,005 = sem
desconto). 400 com `fields.desconto_pct` (fora da faixa, não numérico) ou `fields.desconto_valor` (só um dos dois, ≤ 0,
acima do cheio, duração que o resultado não mostra — esta com `duracoes_do_desconto: [...]` no objeto de erro, para a
tela trocar o seletor). **A ordem da conta** (uma função, `quote_ops.aplicar_acrescimos(base, acrescimos, nota)`): base
(apresentação + transporte + produto) → acréscimos em R$ **uma vez** → os % que não são BV sobre a base → o BV em %
sobre tudo isso (o BV em R$ entra uma vez, no passo do BV) → a nota → o desconto, o último passo, sobre o total. Acima
de 4h, `_preco_extra`: a base de 4h ÷ 4 × horas (produto fixo), os acréscimos pela mesma função — sem parte fixa fica
o `round(bruto_4h ÷ 4 × h, 2)` de antes. O snapshot novo leva `versao_conta: 2`, `bases`, `brutos` e o desconto
digitado (`desconto_pct_digitado`/`desconto_valor`/`desconto_duracao`) e o aplicado (`desconto_aplicado`, o que os
leitores leem); `total_1h..4h` do `OrcamentoHistory` passam a ser o **final**. Snapshot sem a marca (todo orçamento de
antes) segue o caminho de antes em toda leitura — histórico, PDF, prefill, evento, 305 (`snapshot_v2` cruza `bases` ×
`brutos` e, inválido, também cai no de antes). O `quote` ganha `bruto_*`, `base_4h`, `desconto_pct`/`_texto`/`_modo`,
`pix_pct = max(5, d)` e `pix_*` (sobre o **cheio**: vale o maior), `bv_*`/`bv_pix_*` (o BV a repassar com o desconto e
no PIX, por `bv_que_acompanha`; `null` sem BV); o texto do % é `texto_do_percentual` (uma casa, **para baixo**, vírgula,
sem ",0"). Mensagem e PDF: "de R$ X por R$ Y" + "_(desconto de N% aplicado)_" por duração; com d ≥ 5% o PIX diz "o
mesmo valor — o desconto de N% já está aplicado", abaixo disso o bloco de 5% de sempre; sem desconto, byte a byte a de
antes. A memória ganha "Desconto (N%)" e "BV a repassar a quem indicou" só com desconto. `GET /historico` traz
`desconto_pct` por item. **Prefill** (`_build_orcamento_prefill`, só orçamento v2): `bruto_1h..4h`, `bruto_custom`,
`desconto_pct`, `extra_por_horas: {"5".."24": {bruto, total}}` (no personalizado, a régua sobre o cheio de 4h) e, em cada
`acrescimos_do_orcamento.linhas[]`, `valores_final` (o que a linha vale com o desconto; `valores_brl` segue o cheio).
**Evento**: a tela manda `sale_value_gross` = cheio e `sale_value` = final; o BV gravado (305) e `deduzir_duracao`
usam o **cheio** da duração como denominador (cheio primeiro, depois o final); o vínculo 273
(`aplicar_valores_do_orcamento`) grava o mesmo par. O EducaManto tira `desconto_*` do payload em `_totais_contratacao`.
**Feature 374 — hora extra na configuração de preços.** `pricing_config["hora_extra"] =
{"ajuste": 1.0, "markup": 1.5}` (`HORA_EXTRA_PADRAO`, `app/orcamento/settings.py`; `_migrate` completa a
configuração antiga). `POST /api/orcamento/settings` aceita o bloco e valida por campo (`hora_extra.ajuste` de 0,5
a 3,0; `hora_extra.markup` de 1,0 a 3,0): fora da faixa, 400 e nada é salvo. `POST /api/orcamento/hora-extra/previa`
(Superadmin; corpo `{ajuste, markup}`) devolve `linhas[{funcao, valor_hora, cliente_hora}]` das seis funções mais
comuns com os números em teste, sem gravar.
**Feature 391 (sem migration) — Horários separados.** `POST /calcular` aceita `turnos: [{inicio, fim}]` (`HH:MM`) e
`performers[].turno` (índice). Com dois turnos ou mais: cada personagem com o cachê e o markup das horas do turno;
coordenador da fórmula e técnico de som com os do período (menor início → maior fim); hora quebrada = a cheia de cima;
`event_time` = início do primeiro turno (a caixa da 375 é ignorada); `modo_duracao` "horas" e sem `duracao_custom`;
as quatro colunas iguais; algum turno às 19h ou depois liga o noturno de todos, na venda e em
`teto_ops.noturno_do_teto`. O `quote` ganha `valor_unico: true`, `rotulo_valor_unico` e `turnos: {turnos[{inicio, fim,
horas}], inicio, fim, horas, rotulo}`; o `snapshot` ganha `turnos` (só com turnos; sem eles, byte a byte). Recusa 400
no campo `turnos`: horário inválido, fim ≤ início, turno ou período acima de 4h, personagem avulso sem turno válido,
`personalizado` junto. `preco_na_duracao` devolve `None` acima de 4h para esses orçamentos. **Prefill** ganha
`turnos`, `start_time`/`end_time` do período, `duracao_turnos` e `descricao_turnos`. **Teto das vagas**:
`_compute_performer_caches` repete nas quatro chaves o limite das horas de cada pessoa (nota com o turno; `perfil`
com o horário). Leitura em `app/orcamento/turnos.py`.
**Feature 375 (sem migration) — "Cliente não informou o horário".** `POST /calcular` aceita
`horario_nao_informado` (só `true` liga; ausente, `false` ou outro tipo = a conta de sempre). Com a marca o servidor
descarta o `event_time` enviado junto, cobra o adicional noturno como às 19h (mesma regra de quem soma: avulso,
coordenador da fórmula e pessoa de produto sem `inclui_noturno`), põe "· horário não informado pela cliente" no detalhe
da linha "Adicional noturno" da memória e tira a linha "• Horário" da mensagem (o PDF já omite horário vazio).
`quote.horario_nao_informado: true` e `snapshot.horario_nao_informado: true` existem **só** com a marca; o snapshot
grava `event_time: ""`. A tela trava o "Gerar orçamento" se mandou a caixa e a resposta não traz a chave (janela de
deploy). **Prefill** (`_build_orcamento_prefill`): `horario_nao_informado: true` só com a marca, `start_time` vazio e
`caches` sem o noturno. **Teto das vagas**: `_compute_performer_caches(..., inicio_evento=)` decide o noturno por
`teto_ops.noturno_do_teto(snapshot, inicio_evento)` — com a marca, R$ 50 só se `CalendarEvent.start_at.hour >= 19`;
sem a marca, pelo `event_time` do snapshot, como antes. Passam o início: a criação (`POST /api/events`), o vínculo
273 (`PATCH /events/<id>/orcamento`) e o recálculo por tipo (339). **Horário que muda depois**:
`event_ops.ajustar_tetos_pelo_horario` (chamada por `PATCH /events/<id>`, `PATCH /events/<id>/basico` e `sync_events`)
sobe ou desce o `cache_cap` das vagas casadas com o orçamento quando o início cruza as 19h, grava uma linha no
`EventLog` e devolve um aviso em `warnings` (nas duas rotas; o sync só registra, com autor "Sistema"). Não toca
`cache_value` nem `teto_autorizado`, não age em cancelado nem em evento de orçamento sem a marca. Regra:
[agenda e eventos](regras-de-negocio/agenda-e-eventos.md), invariante 11b; decisão:
[o noturno do limite segue o horário real](decisoes/2026-12-06-noturno-do-limite-pelo-horario-real.md).
**Feature 382, Entrega 1 (sem migration) — cotação do cartão.** `GET /api/cartao/cotacao?valor=<reais>`
(`app/api/cartao_read.py`; gate `_pode_cotar`: `COMERCIAL`, `FINANCEIRO`, `SUPERADMIN` pelo papel real) devolve
`{valor, linhas: [{parcelas, taxa_pct, parcela, total}] × 12, mensagem}`. A conta mora só em
`app/orcamento/cartao.py` (puro, `Decimal`): total = valor ÷ (1 − taxa), parcela = total ÷ n ao centavo
para cima (`ROUND_CEILING`, como o app da InfinitePay), `total` devolvido = parcela × n; `mensagem` é o texto pronto para o WhatsApp. `valor` aceita
`2000`, `2000.00` e `2.000,00`; ausente, zero, negativo, texto ou acima de R$ 1.000.000 → 400 com
`fields.valor`. Nada é gravado e a InfinitePay não é chamada. `GET /orcamento/settings` devolve o bloco `cartao`
já normalizado; `POST /orcamento/settings` valida o bloco quando ele vem (`cartao.validar`: doze taxas de 0,01 a
49,99; erro em `fields` `cartao.taxas.<n>` ou `cartao.taxas`; inválido não grava nada) e mantém o salvo quando a
chave não vem. Contrato: `specs/382-cotacao-e-link-de-cartao/contracts/api-382.md`; decisão:
[a conta do cartão existe só no servidor](decisoes/2026-12-08-cotacao-do-cartao-so-no-servidor.md).
**Feature 382, Entrega 2 (migration `f382a1b2c3d4`) — link de cartão da venda.** Núcleo em
`app/financeiro/link_cartao_ops.py`; rotas em `app/api/link_cartao_write.py`, gate `_can_edit_event` (o de
inserir comprovante), papel real. `POST /api/events/<id>/links-cartao` com `{valor, chave, confirmar_outro}`
cria o link na InfinitePay (`options`: `assured_installments: 0`, `single_payment: true`, `valid_until`; sem
`customer` e sem `redirect_url`) e responde **201** com o detalhe do evento; a mesma `chave` de novo → **200**
sem criar outro. Recusas: 400 `fields.valor` (zero, abaixo de R$ 1,00, acima do que falta); 409 `cancelado`,
`link_aberto` (com `error.link`; `confirmar_outro: true` cancela o anterior e cria o novo na mesma transação),
`link_indisponivel` (sem `INFINITEPAY_API_KEY`, InfiniteTag ou segredo do aviso), `grupo_mudou`; 502
`operadora_recusou`; 503 `operadora_indisponivel` e `travado` (fora da produção nenhuma chamada sai). A chamada
à operadora acontece **antes** da trava do grupo; depois dela a validação se repete.
`POST /api/links-cartao/<id>/cancelar` → 200 com o detalhe; 409 `estado_mudou` se não está mais aguardando (a
operadora não cancela link: é só no sistema). `GET /api/events/<id>` ganhou, com `show_comercial`, o bloco
`links_cartao` `{disponivel, pode_gerar, falta, valido_ate_sugerido, items[]}` e, em `pagamentos.items[]`, a
chave `link_cartao` `{id, parcelas, forma, recibo_url, valor_pago, pago_em}` no lançamento de origem
`link_cartao`. **Não há rota nova de aviso**: o link manda o aviso para `/api/webhooks/infinitepay/<token>` (o
da loja, no `manto-avisos`) e `virtuais_ops.processar_aviso` roteia pelo `order_nsu` — pedido da loja, link de
venda (`venda-…`) ou órfão; o ramo do link reconsulta (`payment_check`) e chama `link_cartao_ops.efetivar`, que
lança o **valor do link** por `gravar_comprovante_no_grupo` (origem `link_cartao`, sem arquivo, conta
InfinitePay) e emite os sinos `cartao.link_pago` (Comercial, Financeiro) e `cartao.link_a_conferir` (Financeiro,
Superadmin). `pix_ops.vincular`: repasse "Prime Dreams" que corresponde a links pagos vira `conta_propria`
(`candidatos = [{"links_cartao": [ids]}]`). Regra: [agenda e eventos](regras-de-negocio/agenda-e-eventos.md),
invariante 12d; decisões: [aviso pela caixa da loja](decisoes/2026-12-09-aviso-do-link-de-cartao-pela-caixa-da-loja.md)
e [pagamento pela porta do comprovante](decisoes/2026-12-09-pagamento-do-link-pela-porta-do-comprovante.md).
**Feature 273 (sem migration)**: cada item de `GET /api/orcamento/historico` traz `event_id` /
`event_title` do evento **não cancelado** que aponta para ele (uma consulta para a página inteira);
`DELETE .../historico/<id>` responde **409 + `event_id`** enquanto houver evento vivo vinculado — a
FK `calendar_event.orcamento_history_id` não tem `ondelete`, e apagar estourava `IntegrityError`;
eventos **cancelados** que ainda apontem para o orçamento são soltos (FK nula + `EventLog`) antes
de apagar.
O vínculo posterior é `PATCH /api/events/<id>/orcamento` (§3.3), que aplica ao evento o que o
orçamento vendeu (`app/calendar/orcamento_evento_ops.py`).

**Feature 301 (sem migration) — escopo do histórico, escrito aqui para não se perder de novo.**
O histórico de orçamentos é **do time inteiro**: quem passa em `_require_vendas()` de
`orcamento_read.py` (COMERCIAL ou SUPERADMIN) lista, abre, recalcula, baixa o PDF e reenvia o
e-mail de **qualquer** orçamento, seja de quem for. Não há checagem de dono na listagem nem no
detalhe (`_get_entry` confere só existência), e `GET /api/orcamento/historico` devolve
`user_name` e `pode_excluir` por linha, mais `users` sempre populada para o filtro por vendedor;
a chave `is_superadmin` **saiu** do payload. Sobra **uma** trava de autoria: o
`DELETE .../historico/<id>`, por `_get_entry_para_excluir` — e nele a autoria é resolvida
**antes** da guarda 409 de evento vivo, de propósito (quem não é autor leva 404 e não confirma a
existência do registro, Princípio XIII). Reenviar o orçamento **de outra pessoa** grava uma linha
em `audit_logs` (`entity_type="orcamento"`), com commit próprio e em `try/except`: o e-mail já
saiu, então falha de auditoria não vira falha de envio.

Isso restaura o que o commit `6b191e4` (20/05/2026) havia decidido e a migração 177 desfez sem
querer, ao copiar de um contrato desatualizado — a restrição viveu dois meses e contaminou a aba
Comercial do evento (239) e o vínculo orçamento↔evento (273). **Quem reescrever o módulo não deve
reintroduzir o filtro por `user_id`.**

EducaManto (feature 235 — contrato novo por responsabilidades): `GET /api/educamanto/{historico,musicals,textos,distancia,personagens-no-dia}` ·
`POST /api/educamanto/calcular` (uma configuração; **breakdown só na resposta de SUPERADMIN** — corte no servidor), `/musicals`, `/musicals/<id>/duplicate`, `/orcamento/gerar` (**recalcula tudo no servidor**, snapshot v2, PDF por configuração) ·
`PATCH|DELETE /api/educamanto/musicals/<id>` · `GET /api/educamanto/musicals/<id>` (só superadmin) · `GET /api/educamanto/orcamento/<id>/pdf`.
`GET /api/educamanto/musicals?gestao=1` (Comercial+Superadmin) devolve custos/margens **apenas** para superadmin. Os endpoints `/packages*` morreram com os pacotes. As rotas Jinja `/educamanto/*` viraram redirects 301 para o SPA.
**Novo na feature 190**: `GET /api/educamanto/historico/<id>` — snapshot bruto (`d1`, `d2`,
`ensemble`, `acrescimo`, `transporte`, `client_name`, `packages`) de um orçamento salvo em JSON
(mesmo dado já usado para regerar o PDF, agora também exposto para "Ver" e "Recalcular"); mesmo
RBAC de uso do EducaManto (`_require_use`), sem restrição por dono.

### 3.13.1 Google Maps — `maps_read.py` (feature 195)
`GET /api/maps/address-autocomplete?q=<termo>&session_token=<opcional>` — proxy do **Google Places
Autocomplete**, restrito ao Brasil (`components={"country": ["br"]}`) e em pt-BR. Devolve
`{"items": [{"description": "Rua Tuiuti - Tatuapé, São Paulo - SP, Brasil", "place_id": "…"}]}`,
no máximo 5 itens, descartando predições sem `description`.

- **RBAC**: qualquer usuário autenticado do staff (`api_login_required`). Não expõe nenhum dado do
  sistema — só o retorno público do Google. As telas que o consomem já têm RBAC próprio.
- **Segurança da chave (Princípio X.4)**: a `SiteSetting.google_maps_api_key` (com fallback para a
  env `GOOGLE_MAPS_API_KEY`) **nunca** vai para o navegador — o React só fala com este endpoint.
- **Economia de quota (Princípio X.5)**: termo com menos de 3 caracteres devolve `{"items": []}`
  com 200, **sem** chamar o Google; o cliente ainda aplica debounce de 350ms.
- **Erros**: `503` se a chave não está configurada ("Configure a API Key em Admin →
  Configurações"), `502` se o Google falha (o erro real vai para o log via `logger.warning`, o
  usuário vê "Não foi possível buscar endereços no Google Maps agora").
- A regra vive em `app/maps.py` → `address_autocomplete()`, mesmo módulo de `distance_km_ida()`
  (feature 076) — fonte única da integração com o Maps.

> **`GET /api/events/new/options` mudou (aditivo)**: cada item de `assignable_talents` passou a
> incluir `photo_face_path`, que alimenta o avatar circular do combobox de pré-escala e de
> coordenador. `figurino_sheets` já trazia `photo_url`. O Jinja legado ignora a chave extra.

### 3.13.2 Impressões 3D — `impressoes3d_read.py` / `impressoes3d_write.py` (feature 200)

| Método | Rota | O que faz |
|---|---|---|
| `GET` | `/api/3d/acervo` | Catálogo de peças com `usage_count` (nº de eventos que já usaram a peça). `?ativos=1` esconde as inativas. |
| `POST` | `/api/3d/acervo` | Cadastra peça (**multipart**): `name`, `photo` (JPG/PNG) e um ou mais `files` (`.stl`/`.3mf`/`.zip`) — **todos obrigatórios**; falta de qualquer um devolve 400 com o campo em `fields` (`name`/`photo`/`files`). |
| `PATCH` | `/api/3d/acervo/<id>` | Edita nome/`is_active`, troca a foto (upload novo apaga a antiga) e **acrescenta** arquivos via `files` / **remove** via `remove_file_ids[]` (**multipart**). 400 se a operação deixaria a peça sem nenhum arquivo. |
| `DELETE` | `/api/3d/acervo/<id>` | Exclui a peça e seus arquivos. **400** se houver evento vinculado. Com **`?force=true`** (só `SUPERADMIN`, senão **403**) apaga mesmo assim, removendo antes os `Event3DGift` da peça — o presente some dos eventos e da Fila de Impressão. A cascata é explícita no ops: `Event3DGift.item_id` não tem `ondelete`. Auditoria registra de quantos eventos desvinculou (feature 213). |
| `GET` | `/api/3d/fila` | Fila de Impressão, **dois blocos**: `items` (presentes com `status != 'entregue'` de eventos SHOW, ordenados por prazo — sem prazo vai para o fim) e `sem_presente` (SHOWs futuros ainda sem presente vinculado). `?dispensados=1` inclui os marcados como "não leva presente". |
| `POST` | `/api/events/<id>/3d-dismissal` | Marca o SHOW como "não leva presente 3D" (idempotente). 400 em evento não-SHOW. |
| `DELETE` | `/api/events/<id>/3d-dismissal` | Desfaz a dispensa, devolvendo o show às pendências (idempotente). |
| `POST` | `/api/events/<id>/3d-gifts` | Vincula peça ao evento (JSON: `item_id`, `quantity`, `deadline_date`, `notes`, `status`). **400** em evento não-SHOW. |
| `PATCH` | `/api/events/<id>/3d-gifts/<gift_id>` | Edita status/quantidade/prazo/observações/peça. É o endpoint do seletor rápido de status da Fila. |
| `DELETE` | `/api/events/<id>/3d-gifts/<gift_id>` | Remove o vínculo (a peça do Acervo continua existindo). |

- **RBAC**: todos os endpoints acima exigem `ARTISTA_3D` **ou** `SUPERADMIN`
  (`require_3d_access()` em `impressoes3d_read.py`, chamada no início de cada view — função, não
  decorator, conforme §4.3). Sem sessão → 401; papel errado → 403.
- **Inteligência de negócio da Fila**: cada item traz aninhados o `event`, a lista de `roles`
  (personagens contratados, com o talento escalado) e `form_response` — o extrato do formulário
  de pré-contrato **já normalizado** (as duas formas históricas de `FormResponse.data`,
  `[chave, rótulo, valor]` e `[rótulo, valor]`, viram um formato único) e **filtrado só aos
  campos preenchidos**. É assim que o Artista 3D lê idade e quantidade de aniversariantes sem
  abrir evento por evento.
- **`GET /api/events/<id>` mudou (aditivo)**: eventos SHOW passaram a serializar `presentes_3d`
  (lista de presentes) e **todo** evento ganhou a flag `can_manage_3d` em `flags`. Quem não é
  Artista 3D lê a lista, mas a UI de edição não aparece. A chave `presentes_3d` **não existe** em
  evento não-SHOW — a ausência é o sinal para o React não renderizar a seção.
- **Uploads**: `app.storage.save_file` nas subpastas `acervo_3d_photos` (a foto passa pela
  compressão automática do Pillow) e `acervo_3d_files` (arquivos brutos, sem compressão). Como o
  caminho salvo é um UUID, `Acervo3DFile.original_name` guarda o nome enviado — é o que diz qual
  parte do modelo é qual (`corpo.stl`, `argola.3mf`).
- **Feature 255**: `POST`/`PATCH` do Acervo aceitam o campo opcional `nfc_prefix` (normalizado:
  trim, MAIÚSCULAS, sem `-`; string vazia = desabilitar; ausente no PATCH = não alterar) e
  `serialize_acervo_item` devolve `nfc_prefix`. Criar/editar presente 3D dispara a geração
  automática de tags (ver §2.2.1) — sem mudança de contrato nos endpoints de presente.

### 3.13.2b Tags NFC — `nfc_read.py` / `nfc_write.py` (feature 255; entregas na 261; espelho admin da mídia na 265)

| Método | Rota | O que faz |
|---|---|---|
| `GET` | `/api/nfc/<code>` | **PÚBLICO, sem login** (padrão `catalogo_read.py`). Resolve o código gravado na tag física. **Sempre 200, mesmo shape**: tag ativa → `{product: {name, photo_url}, campaign: null, deliveries: [...], instagram_url}` + incrementa `access_count`/`last_accessed_at` (melhor-esforço, falha não derruba a resposta); inexistente **ou** desativada → `{product: null, campaign: null, deliveries: [], instagram_url}` — indistinguíveis de propósito. Lookup case-insensitive. `instagram_url` vem de `MANTO_INSTAGRAM_URL` (`app/constants.py`). `deliveries` (feature 261) é `[{kind, title, media_url, width, height}]` das entregas ativas **e com conversão PRONTA** (feature 297 — entrega em fila ou que falhou não existe para o mundo lá fora); `media_url` já no formato `/api/nfc/<code>/entregas/<id>/media`, pronto para `assetUrl()`; `width`/`height` deixam a página reservar a altura do palco antes de o vídeo carregar. A feature 297 acrescentou ao payload `spotify_url` (`MANTO_SPOTIFY_URL`), `intro_video_url` (o vídeo de abertura, `null` quando não cadastrado) e `aceita_recado` — os três viajam **também no payload vazio**, porque o menu genérico precisa dos botões externos e qualquer diferença viraria oráculo de existência. TODO o conteúdo da página é do servidor. |
| `GET` | `/api/nfc/<code>/entregas/<id>/media` | **PÚBLICO, sem login** (feature 261). Serve o arquivo da entrega — espelha `GET /api/virtuais/pedidos/<token>/video` (feature 205): `send_file(conditional=True)` (suporte a `Range`/`206`). Código inexistente, tag desativada, entrega de outra tag, entrega inativa **e entrega ainda em conversão** (feature 297) devolvem o **mesmo 404 genérico** — nenhum vaza mais que o outro. |
| `GET` | `/api/3d/nfc` | Lista de gestão (ordem: item + `sequence`), cada linha com `item` aninhado, `event` resumido, `client` (vínculo direto), `client_name`/`client_direct` resolvidos (**cliente direta → contratante do evento**, `client_of_event` de `agenda_read.py`) e `video_delivery` (feature 261: `{id, kind, title, file_name, created_at}` ou `null`). |
| `POST` | `/api/3d/nfc/lote` | Gera lote avulso (JSON `{item_id, quantity}` 1–999), tags sem evento (estoque). 400 com `fields` se o item não tem `nfc_prefix`. |
| `PATCH` | `/api/3d/nfc/<id>` | Edita **só** os mutáveis: `event_id` e `client_id` (`null` desassocia; sentinela = não alterar; independentes entre si), `is_active`, `notes`. `code` e `sequence` são imutáveis por contrato. |
| `POST` | `/api/3d/nfc/<tag_id>/entregas` | **Feature 261.** Multipart `file` + `kind` (só `"video"` por ora) + `title` opcional. Substitui a entrega ativa do mesmo `kind`, se houver (apaga arquivo + linha antigos). 400 com `fields` se faltar arquivo, extensão fora da allowlist ou acima de 250 MB. Devolve `{tag: ...}` (mesmo shape de `GET /api/3d/nfc`). |
| `DELETE` | `/api/3d/nfc/<tag_id>/entregas/<id>` | **Feature 261.** Remove a entrega (linha + arquivo do disco). Sem confirmação no servidor — a UI confirma antes de chamar. |
| `GET` | `/api/3d/nfc/<tag_id>/entregas/<id>/media` | **Feature 265 — espelho ADMIN da mídia.** Mesmo `send_file(conditional=True, max_age=86400)` do público, mas: gate `ARTISTA_3D`/`SUPERADMIN`, busca por `tag_id` (não por código), serve **inclusive tag desativada** (auditável por dentro) e **NUNCA incrementa `access_count`** — o incremento mora só em `resolve_code`, que este endpoint não chama. É o `src` de todos os players do ERP (`adminNfcVideoUrl` em `apps/internal/src/lib/nfc.ts`); revisar pela URL pública inflava a métrica das clientes. 404 genérico para entrega inexistente/de outra tag. Sem `audit()` (leitura) e sem limiter próprio (autenticado). |

| `POST` | `/api/3d/nfc/<tag_id>/entregas/<id>/reprocessar` | **Feature 297.** Devolve o vídeo à fila de conversão. JSON `{com_moldura?}` — omitido mantém a escolha atual da entrega. Parte do MESTRE sem moldura; nas entregas anteriores à 297 (que não têm mestre) parte do próprio arquivo entregue. `409` com `fields` se já estiver `pendente`/`processando`. |
| `PUT`/`DELETE` | `/api/3d/nfc/moldura` | **Feature 297.** Cadastra (multipart `file`) ou remove a moldura PNG **única do sistema**, gravada na borda de todo vídeo enviado com a caixinha marcada. `400` com `fields` para extensão fora de `.png` e para **PNG sem transparência real** (`imaging.tem_transparencia_real`) — moldura opaca cobriria o vídeo inteiro. Nome fixo `moldura.png` em `nfc_media/sistema/` (molde de `logo_path`). |
| `GET` | `/api/3d/nfc/moldura` | **Feature 297.** Serve a moldura para a prévia no ERP; `max_age` de 5 min porque o arquivo é sobrescrito no lugar. |
| `PUT`/`DELETE` | `/api/3d/nfc/abertura` | **Feature 297.** Cadastra ou remove o vídeo de abertura da página pública. Passa pela MESMA conversão dos vídeos de tag (sem moldura): é servido a todo mundo que encosta o celular numa luminária. Nome fixo `abertura.mp4`. |
| `GET` | `/api/3d/nfc/<tag_id>/recados` | **Feature 297.** Recados que as clientes escreveram nessa tag: `{items: [{id, message, author_name, created_at, read_at}], unread_count}`. Conteúdo privado de quem recebeu a peça. |
| `POST` | `/api/3d/nfc/<tag_id>/recados/lidos` | **Feature 297.** Marca todos como lidos; devolve `{marcados}`. |
| `POST` | `/api/nfc/<code>/recados` | **Feature 297 — PÚBLICO, sem login**, `@limiter.limit("10 per hour")`. JSON `{message, author_name?}`. `400` com `fields` para texto vazio ou acima de 1000 caracteres. **Responde `201` mesmo para código inexistente ou tag desativada, sem gravar nada** — a leitura já é indistinguível por contrato (SC-006 da 255) e uma escrita que respondesse diferente viraria oráculo de quais códigos existem. Notifica o sino em transação própria, melhor-esforço. |
| `GET` | `/api/nfc/<code>/fotos` | **Feature 389 — PÚBLICO, sem login**, `60 per minute`. `{fotos: [{id, name, width, height, thumb_url, preview_url, download_url}]}` das imagens que estão **direto** na pasta do Drive ligada à tag (sem subpasta; vídeo e PDF ficam de fora; ordem natural do nome; teto `NFC_FOTOS_MAX` = 500). `thumb_url`/`preview_url` são do próprio Google (`drive.google.com/thumbnail?id=…&sz=w480`/`w1600`, exigem a pasta "qualquer pessoa com o link"); `download_url` é o endpoint abaixo. Tag sem pasta, inexistente, desativada, pasta apagada ou Drive fora do ar: **`{fotos: []}` com 200** — nunca erro, nunca o link da pasta. A lista fica em cache por processo: 10 min (1 min quando a leitura falha). `GET /api/nfc/<code>` ganhou `tem_fotos` (do banco, sem ir ao Drive; `false` no payload vazio) e não lista a pasta em `deliveries`. |
| `GET` | `/api/nfc/<code>/fotos/<file_id>` | **Feature 389 — PÚBLICO, sem login**, `300 per hour`. Repassa o arquivo ORIGINAL em fluxo (pedaços de 64 KB pela conta de serviço, `drive.readonly`; **nada é gravado em disco**), com `Content-Disposition: attachment; filename*=UTF-8''<nome>` e `Cache-Control: private, max-age=3600`. Só serve `file_id` que está na lista em cache **daquela** tag; o resto (outro arquivo do Drive, tag desativada, acima de `NFC_FOTO_MAX_BYTES` = 60 MB) é o mesmo 404 genérico. |
| `PUT` | `/api/3d/nfc/<tag_id>/fotos` | **Feature 389.** JSON `{link}`. Aceita `…/folders/<id>`, `…/drive/u/N/folders/<id>` e `open?id=<id>`; guarda o link canônico em `nfc_tag_deliveries` com `kind="fotos"` e `link_url` (uma por tag; trocar substitui; **sem migration**). Antes de gravar confere a pasta: existe, é pasta, tem ao menos uma imagem e abre sem credencial (sonda anônima da miniatura). Recusa em `400` com `fields.link` (link de arquivo/documento, pasta não encontrada, sem foto, não compartilhada); Drive sem resposta = `502`. Devolve `{tag}`; `serialize_tag` ganhou `fotos: {id, link, situacao: ok\|vazia\|inacessivel\|erro, total, created_at}` ou `null`. |
| `DELETE` | `/api/3d/nfc/<tag_id>/fotos` | **Feature 389.** Desliga a pasta da tag (idempotente); nada é apagado no Drive. Devolve `{tag}`. |
| `GET` | `/api/nfc/abertura/video` | **Feature 297 — PÚBLICO, sem login.** Serve o vídeo de abertura (`send_file(conditional=True, max_age=3600)`); `404` no envelope quando nenhum foi cadastrado. Três segmentos, então não conflita com `GET /api/nfc/<code>`. O `?v=` é ignorado — existe só para furar cache do navegador. |

- **RBAC**: os `/api/3d/nfc*` (tag, entregas, mídia admin, moldura, abertura, recados e, desde a
  389, fotos) exigem `ARTISTA_3D`, `MARKETING` ou `SUPERADMIN` (`require_nfc_access` em
  `nfc_read.py`, feature 389 — antes era o `require_3d_access` da 200). `GET /api/3d/acervo` aceita
  os dois gates, porque o lote de tags escolhe a peça do acervo; o resto do módulo 3D (fila, acervo
  de escrita, presentes) segue só com o Artista 3D. **Não existe DELETE de
  tag** — tag física entregue é eterna; entregas (vídeo/foto/link) SÃO removíveis — são conteúdo
  anexado, não a tag. As duas únicas rotas públicas de ESCRITA do domínio são o recado (acima) e
  nada mais.
- **Onde o vídeo mora**: `Config.NFC_MEDIA_FOLDER` (padrão `instance/nfc_media`), irmã de
  `uploads`, nunca dentro — mesmo racional de `VIRTUAL_VIDEO_FOLDER` (§3.13, feature 205). Ver
  §2.2.1 para o schema completo de `nfc_tag_deliveries`. **Desde a feature 297 há três subpastas**
  (todas dentro de `nfc_media`, para entrarem sozinhas no backup de mídia): `entrada/` guarda o
  arquivo cru entre o envio e o fim da conversão; `mestres/` guarda a versão 1080p **sem** moldura,
  que é a origem de todo reprocessamento; `sistema/` guarda os dois arquivos únicos da plataforma,
  `moldura.png` e `abertura.mp4`. O arquivo ENTREGUE continua na raiz, com os nomes de sempre.
- **Conversão de vídeo (feature 297)**: todo vídeo enviado é convertido para 1080 de largura,
  H.264 + AAC com índice no início, ~15 MB por 30 s. Roda numa thread de fundo (`nfc-video`,
  `app/__init__.py`), **um vídeo por vez**, com `nice -n 19` e uma linha de execução só — o
  contêiner tem UMA CPU, dividida com os três workers do gunicorn. O claim entre workers é um
  `UPDATE ... WHERE processing_status = 'pendente'` na própria linha da entrega. O `ffmpeg` vem da
  imagem base do runtime Python do Render e **não está declarado no `render.yaml`** (dívida em
  `docs/05`): sem ele, o vídeo é entregue como veio e o motivo fica em `processing_error`.
- **Serving da página**: `frontend/server.js` serve `/nfc/*` com o bundle da vitrine **sem
  reescrever a URL** (`NFC_PREFIX`, mesmo mecanismo de `CADASTRO_PREFIX`); o React Router roda
  sem o basename `/catalogo` (`isRootSurface` em `apps/public/src/App.tsx`).

### 3.13.3 Marketing e Frequência — `marketing_read.py` / `marketing_write.py` (feature 204, multi-Tema na 204b)

| Método | Rota | O que faz |
|---|---|---|
| `GET` | `/api/marketing/posts` | Planejamento completo. `?status=` (validado — status inválido devolve 400) e `?responsavel=<user_id>` filtram. Ordena por prazo mais apertado (sem prazo vai para o fim). Devolve também `statuses` e `plataformas` — a interface monta as colunas do Kanban e o seletor a partir do servidor. |
| `GET` | `/api/marketing/posts/<id>` | Detalhe de uma postagem (mesmo payload da lista). |
| `POST` | `/api/marketing/posts` | Cria postagem (JSON). Campos: `title` (obrigatório), `status`, `deadline_date`, `publish_date`, `platform`, `drive_folder_url`, `notes`, `assignee_id`, `catalog_item_ids` (**lista** de ids do catálogo, feature 204b — ausente/`[]` = sem Tema). |
| `PATCH` | `/api/marketing/posts/<id>` | Edição **parcial** (campo ausente = não alterar; `null` = limpar). É o endpoint da troca de coluna do Kanban. |
| `DELETE` | `/api/marketing/posts/<id>` | Exclui a postagem — o `ReviewSpace` vinculado **sobrevive**. |
| `POST` | `/api/marketing/posts/<id>/create-review` | **Ponte com a Revisão de Mídia**: cria um `ReviewSpace` com o título do post (via `review_ops.create_space`), vincula 1:1 e devolve `{review_space_id, post}` para o frontend redirecionar a `/revisao/<id>`. **400** se já houver espaço vinculado. |
| `GET` | `/api/marketing/goals` | Metas com a saúde calculada: `last_posted_date`, `last_post_id`, `next_due_date`, `days_since_last_post`, `days_late`, `never_posted` e `status` (`on_track`\|`delayed`), mais `delayed_count` no topo. |
| `POST` | `/api/marketing/goals` | Cria meta (`name`, `target_interval_days` 1–1825, `catalog_item_id` opcional). |
| `PATCH` | `/api/marketing/goals/<id>` | Edita a meta; a resposta já vem com a saúde recalculada. |
| `DELETE` | `/api/marketing/goals/<id>` | Exclui a meta (as postagens seguem intactas). |
| `GET` | `/api/marketing/opcoes` | Opções dos `Combobox`: `temas` (Temas **ativos** do catálogo com `cover_url`), `usuarios` (ativos e com acesso, com `photo_url`) e `plataformas`. Existe porque `/api/admin/catalogo` é exclusivo de `SUPERADMIN` — `MARKETING` precisa dos Temas sem ganhar acesso à gestão do catálogo. |

- **RBAC**: todos exigem `MARKETING` **ou** `SUPERADMIN` (`require_marketing_access()` em
  `marketing_read.py`, chamada no início de cada view — função, não decorator, conforme §4.3).
  Sem sessão → 401; papel errado → 403.
- **Validação com campo culpado**: `MarketingValidationError(field, message)` vira
  `json_error(msg, 400, fields={campo: msg})` — o React destaca o campo exato (Princípio V).
  Casos cobertos: título vazio, status fora do fluxo, plataforma fora da lista fixa,
  `drive_folder_url` que não começa com `http(s)` (um `javascript:` iria para um `target="_blank"`),
  data fora de `AAAA-MM-DD`, Tema/responsável inexistentes, intervalo de meta fora de 1–1825.
- **`publish_date` automática**: `PATCH {"status": "publicado"}` sem data preenche hoje — é o que
  faz o post contar para as metas de frequência (ver §2.9.1).

### 3.13.4 Loja de Interações Virtuais — `virtuais_*.py` (feature 205; pagamento ligado na 310)

Canal B2C que vende chamadas de vídeo de 10 min e vídeos gravados com Personagens do catálogo.
Núcleo em `app/marketing/virtuais_ops.py`; cliente da operadora em
`app/integracoes/infinitepay_client.py`.

| Método | Rota | O que faz |
|---|---|---|
| `GET` | `/api/virtuais/campanhas` | Lista campanhas com vendidos, faturado, horários restantes e capacidade de vídeo consumida. |
| `POST` | `/api/virtuais/campanhas` | Cria campanha (JSON ou multipart com `cover`). Nasce em `rascunho`. |
| `GET` | `/api/virtuais/campanhas/<id>/admin` | Detalhe completo + `slots` + `available_gift_items` (o Acervo 3D ativo inteiro, para o seletor). |
| `PATCH` | `/api/virtuais/campanhas/<id>` | Edição parcial (campo ausente = não alterar). Desde a 310 aceita `listada` (bool): desligado, a campanha publicada some da vitrine e só abre pelo link. Desde a 341 aceita `recorded_delivery_until` (`AAAA-MM-DD`; vazio ou `null` limpa; inválida → 400 com `fields.recorded_delivery_until`), também no `POST`; a campanha pública e a da gestão devolvem o campo (ISO ou `null`). Mensagens da ficha na reserva: "Informe o nome de quem vai receber." e "Informe a idade." |
| `POST` | `/api/virtuais/campanhas/<id>/publicar` | `{"status": "publicada"\|"pausada"\|"rascunho"}`. Publicar exige preços, capa, prazo e termos — falta de qualquer um vira **400** com o campo culpado. Desde a 310 também exige o pagamento configurado **e ligado** (tag, token e interruptor): senão **400** no campo `pagamento` — publicar com o pagamento desligado punha no ar uma campanha em que a família preenchia a ficha para receber erro no fim. |
| `PUT` | `/api/virtuais/campanhas/<id>/acervo` | `{"item_ids": [...]}` — substitui a seleção inteira. Peça inativa é recusada. |
| `POST` | `/api/virtuais/campanhas/<id>/horarios` | `{date, start, end}` → `{created, skipped}`. **Idempotente**: reexecutar a mesma janela devolve tudo em `skipped`. Teto de 500 slots por chamada. |
| `DELETE` | `/api/virtuais/horarios/<id>` | Remove horário **livre** (desde a 341c também o **indisponível**, que não tem família); reservado/vendido devolve **409**. A tela pede confirmação antes. |
| `PATCH` | `/api/virtuais/horarios/<id>` | **341c.** `{indisponivel: true\|false}` — tira um horário livre da venda à mão (reserva combinada fora do site) ou devolve. Só `livre` ↔ `indisponivel`, com a linha travada (`FOR UPDATE`); em pagamento ou vendido → **409** "Este horário tem uma reserva em pagamento ou uma venda e não pode mudar por aqui."; sem o booleano → **400**. Devolve o horário serializado. Comercial, Superadmin. |
| `GET` | `/api/virtuais/campanhas/<slug>` | **Público.** Landing. Rascunho → 404; pausada → **410**. |
| `GET` | `/api/virtuais/campanhas/<slug>/horarios` | **Público.** `slots`: só horários disponíveis que começam **a mais de 2 h** (`VIRTUAL_ANTECEDENCIA_RESERVA_HORAS`, desde a 310 — a equipe lê as dicas e o artista se prepara); nunca revela quem reservou. Desde a 341c, `indisponiveis: [{start_at}]` — os da mesma janela que não dá para escolher (vendido, em pagamento, marcado à mão), sem id e sem motivo; a loja mostra riscados. |
| `POST` | `/api/webhooks/infinitepay/<token>` | **Público, com segredo no path.** Reescrita na 310 — ver o bloco "Pagamento ligado com segurança" abaixo. |

- **RBAC**: os endpoints administrativos exigem `COMERCIAL` **ou** `SUPERADMIN`
  (`require_virtuais_access()` em `virtuais_read.py`, chamada no início de cada view conforme §4.3).
- **Dinheiro**: todas as colunas são `Numeric(12,2)` e o JSON trafega **reais decimais**
  (`"150.00"`), nunca centavos. A InfinitePay exige centavos inteiros, e a conversão vive
  exclusivamente em `infinitepay_client.py` — que recusa `float` com `TypeError` de propósito
  (Princípio IX).
- **Indisponível ≠ não pago**: `consultar_pagamento()` levanta `InfinitePayIndisponivel` em
  timeout/5xx/resposta ilegível (timeout 10s conexão, 30s leitura). Confundir os dois faria uma
  queda da operadora liberar produto ou cancelar venda paga.
**Reserva e soft lock (US2)** — acrescentados na 205b:

| Método | Rota | O que faz |
|---|---|---|
| `POST` | `/api/virtuais/campanhas/<slug>/reservar` | **Público.** Cria o pedido, trava o horário por 15 min e devolve o link de pagamento (desde a 310 com `seconds_left`). `400` validação (com campo culpado) · `409` horário/vaga tomada (vem com a lista atualizada; desde a 310 também "Este horário fecha 2 horas antes. Escolha outro.") · `429` limite anti-abuso · **`503`** "As reservas estão fechadas por enquanto." com o pagamento desligado ou sem configuração (310; nada é travado) · `502` operadora fora, recusa da operadora ("Não conseguimos abrir o pagamento. A equipe já foi avisada…", código gravado em `payment_link_error`, sino para a equipe) ou "Pagamento travado neste ambiente (cópia de teste)." — em todos a reserva já foi desfeita. |
| `GET` | `/api/virtuais/pedidos/<public_token>` | **Público.** Resumo do pedido: situação, horário, valor e dica do telefone. Nenhum dado de criança. Desde a 310: `seconds_left` (segundos até a trava vencer, calculados no servidor — `locked_until` é hora de parede sem fuso e o aparelho em Manaus contava 75 min) e `confirming` (há aviso de pagamento deste pedido ainda sem decisão). `locked_until` continua no payload para o bundle antigo em cache. |
| `GET` | `/api/virtuais/enderecos/autocomplete` | **Público, com teto por origem.** Variante sem login de `/api/maps/address-autocomplete`; reusa `app.maps.address_autocomplete`. |
| `POST` | `/api/virtuais/campanhas/<slug>/visita` | **Público, 30/min por IP** (feature 344). `{origem}` → `204`; soma 1 no contador do dia (São Paulo) e da origem reduzida (`normalizar_origem`: lista fechada, desconhecida = `outro`, vazia = `direto`). Mesmo critério de campanha da landing: rascunho/inexistente `404`, pausada `410`. Não lê nem grava IP. |
| `GET` | `/api/virtuais/rastreamento` | **Público** (344). `{meta_pixel_id: "…" \| null}` — com `null` a loja não mostra aviso de cookies nem carrega nada da Meta. |
| `GET` | `/api/virtuais/campanhas/<id>/funil` | **Comercial, Superadmin** (`require_virtuais_access`, 344). `{public_url, links[], totais, por_origem[], por_dia[14]}`: visitas (contador), reservas (pedidos criados com origem), vendas (pedidos `pago`), conversão = vendas ÷ visitas × 100. Pedido sem origem (de antes da 344) fica fora. Links no domínio `LOJA_PUBLIC_BASE_URL` (default `https://alo.mantoproducoes.com.br`). |

Desde a 344 o `reservar` aceita três campos opcionais — `buyer_name`, `marketing_opt_in` (só `true`
vale) e `origem` — e a venda efetivada cria/completa a ficha do comprador no CRM
(`_cliente_da_venda`, num SAVEPOINT: falha não desfaz a venda). `PATCH /api/admin/settings` aceita
`meta_pixel_id` (só dígitos, 6–20; vazio desliga; outra coisa → `400` no campo) e o `GET` o devolve.
`GET /api/clientes/<id>` devolve `source`, `marketing_opt_in_at` e `marketing_opt_in_source`;
`GET /api/clientes/metricas` ganha `new_by_month[].loja`.

- **Concorrência**: toda mudança de posse do slot passa por `with_for_update()`. Dois visitantes
  simultâneos entram em fila no banco; o segundo recebe 409. Coberto por `verify_205.py` V2.7/V2.8
  com **duas conexões reais**.
- **Anti-abuso**: uma reserva ativa por telefone (devolve o pedido existente para a família
  retomar) e teto por origem na janela da campanha. `origin_hash` é SHA-256 com sal de IP +
  User-Agent — **nunca o IP cru**.
- **Um relógio só**: `constants.now_sp()` (naive São Paulo) governa horário de slot, soft lock,
  janela do anti-abuso e os `created_at` das tabelas `virtual_*`. Misturar com `datetime.utcnow()`
  custa 3 horas de erro — foi bug real, pego na tela.
- **Varredura**: `_start_virtual_sweep` em `create_app()`, thread daemon no padrão de
  `_start_calendar_sync`, com claim atômico (`virtual_sweep_at`) para não rodar em dois workers.
  Antes de liberar um horário vencido, reconsulta a cobrança; se paga, não libera.
**Efetivação da venda (US3)** — acrescentada na 205c:

| Método | Rota | O que faz |
|---|---|---|
| `POST` | `/api/webhooks/infinitepay/<token>` | **Público, com segredo no path.** Na 205c validava, processava e respondia na mesma requisição; desde a 310 grava e responde (bloco abaixo). |
| `GET` | `/api/virtuais/devolucoes?status=` | Devoluções a executar no painel da operadora. |
| `PATCH` | `/api/virtuais/devolucoes/<id>` | `{"status": "concluida"}` depois de devolver o dinheiro. |
| `POST` | `/api/virtuais/pedidos/<id>/sala` | Tenta obter a sala que ficou pendente no Google. |

- **O aviso não decide nada.** O corpo só identifica o pedido; quem prova é a **reconsulta da
  cobrança** na operadora. Na 205c, `processar_notificacao_pagamento()` fazia tudo na requisição; desde
  a 310 ela é só um atalho de compatibilidade (scripts e verifies antigos) e a decisão é de
  `decidir_pagamento` (bloco abaixo). Desfechos gravados em `virtual_payment_notifications` (§2.10.1).
- **A efetivação é atômica no banco**: evento (`event_type='VIRTUAL'`, `source='platform'`,
  `sale_value`), ficha, `EventRole` pré-escalado, `VirtualMediaDelivery`, presente 3D na fila
  existente e baixa de estoque nascem num commit só. Desde a 310 o evento nasce com id local
  (`virtual-local-<nsu>`) e sala pendente, e o Google e o e-mail vêm **depois** do commit
  (`_pos_venda`): a disputa se decide no banco e o perdedor não deixa evento órfão no Google.
- **Sala do Meet** vem da Calendar API (`conferenceData` + `conferenceDataVersion=1`) e fica em
  `VirtualOrder.meet_url`. **Não confundir** com `CalendarEvent.google_html_link`, que abre o
  Calendar e exige login. Criação pendente → `meet_pending=True`, venda válida, pendência
  sinalizada.
- **Sincronização blindada**: `sync_events` e `_cleanup_stale_events` ignoram eventos `VIRTUAL`.
  Edição ou remoção feita direto no Google vira log `virtual_divergente`, nunca propagação — um
  pedido pago não pode ser desfeito por alguém mexendo no calendário.
**Fila de produção, vídeo e validação dupla (US4/US5)** — acrescentados na 205d:

| Método | Rota | O que faz |
|---|---|---|
| `POST` | `/api/virtuais/pedidos/<token>/verificar` | **Público.** Confere o telefone da compra e abre a sessão de acesso. `401` com `attempts_left`; `429` com `blocked_until` após 5 erros. |
| `GET` | `/api/virtuais/pedidos/<token>/completo` | **Público, sob sessão.** Ficha da criança, presente, endereço e o endereço do vídeo. |
| `GET` | `/api/virtuais/pedidos/<token>/video` | **Público, sob sessão.** Serve o arquivo com `Range` (`206`). |
| `GET` | `/api/virtuais/producao` | Fila de Produção, com filtros de campanha, data e status. |
| `PATCH` | `/api/virtuais/producao/<id>` | `pendente` \| `gravando` \| `finalizado` — nenhum outro. |
| `POST` | `/api/virtuais/producao/<id>/video` | Recebe o vídeo, finaliza a entrega e avisa a família. |

- **RBAC da fila**: `require_producao_access()` — `COMERCIAL`, `CASTING` ou `SUPERADMIN`.
- **Onde o vídeo mora**: `Config.VIRTUAL_VIDEO_FOLDER` (padrão `instance/virtual_videos`), **irmão
  de `uploads`, nunca dentro**. A rota `/uploads/<path>` serve qualquer coisa que caia lá e, com
  `USE_S3=true`, `save_file` devolveria URL de bucket público. `video_path` é caminho interno e
  **nunca** sai em payload (FR-038e).
- **Validação dupla**: o resumo do pedido mostra só situação, horário e valor; nome, idade, dicas,
  endereço e vídeo exigem o telefone da compra. A sessão vive no cookie e expira por 30 min de
  inatividade. A **sala** é exceção deliberada — aparece com o pedido pago, porque uma etapa a mais
  antes de uma chamada de 10 minutos custaria a experiência.
- **Vídeo gravado não tem sala**: `conferenceData` só é pedido na modalidade `ao_vivo`, e
  `meet_pending` idem — senão a fila alertaria sobre uma sala que nunca existirá.
- **Segregação financeira (FR-052–055): implementada** na feature 205e. `app/api/financeiro_read.py`
  trata `incluir_loja_virtual` e `resumo_loja_virtual` tanto no pipeline de vendas quanto na DRE
  (`:155`, `:172`, `:276`, `:282`, `:332`, `:521`). Ver §3.6.

**Feature 340 — o aviso entra pelo `manto-avisos`.** Desde a 340 o `webhook_url` de todo link novo
é `{INFINITEPAY_AVISO_BASE_URL}/api/webhooks/infinitepay/<token>` (`app/config.py`: default
`AVISOS_BASE_URL = https://manto-avisos.onrender.com`, por `_url_para_fora`). O serviço
`servicos/avisos/app.py` (WSGI puro, sem importar `app/`; contrato em
`specs/340-caixa-de-avisos/contracts/manto-avisos.md`) responde a **mesma rota**:

| Método | Rota (no `manto-avisos`) | O que faz |
|---|---|---|
| `POST` | `/api/webhooks/infinitepay/<token>` | **Público, segredo no path, 60/min por IP** (último item do `X-Forwarded-For`) → **429**. Corpo > 64 KB, com ou sem `Content-Length` → **413**. Segredo conferido contra `site_settings` com o critério de `token_do_aviso_valido` (atual, ou anterior até `…_anterior_ate` em São Paulo; `hmac.compare_digest`). Certo → grava o corpo em `virtual_payment_inbox` e responde **200** `{"success": true, "message": null}` — **não decide nada**. Errado → **404** e resumo de 2000 caracteres com `secret_ok = false`, até 120/h. Banco fora ao conferir ou gravar, ou qualquer exceção inesperada → **400** `{"success": false, "message": "Try again"}`, para a operadora reenviar (diferente da rota do backend, que responde 200: aqui reenviar conserta; e exceção que subisse ao gunicorn logaria a URI com o segredo). Log `[avisos] <código> id=<linha> bytes=<n> ms=<n>`, sem a URL |
| `GET` | `/health` | `200 {"ok": true}` sempre que o processo responde — o healthcheck do Render, que não toca o banco |
| `GET` | `/health/banco` | `200 {"ok": true}` se `SELECT 1` responde em 3 s; senão **503** — a sonda de produção |

O backend drena a caixa a cada 10 s (thread `caixa-de-avisos`, `VIRTUAL_CAIXA_INTERVAL`) e como
**primeira rotina** de `ciclo_de_varredura` (antes de `expirar_reservas`): `registrar_aviso` /
`registrar_aviso_invalido` → `drained_at` → `processar_aviso`. A rota do backend abaixo continua
registrada para os links criados antes da 340 e como plano B (env `INFINITEPAY_AVISO_BASE_URL`
apontada para `https://app.mantoproducoes.com.br` devolve os links novos a ela).

**Pagamento ligado com segurança** — feature 310 (pronta, aguardando deploy). A máquina de estados
e as invariantes estão em `docs/04` §4; a tela, em `docs/02`.

| Método | Rota | O que faz |
|---|---|---|
| `POST` | `/api/webhooks/infinitepay/<token>` | **Público, segredo no path, `60 per minute` por IP do cliente.** Corpo acima de **64 KB** → **413** antes do parse. O token vale se for o atual **ou** o anterior dentro das 24 h (`token_do_aviso_valido`, `hmac.compare_digest`); sem segredo configurado nada é aceito. Token certo: `registrar_aviso` grava o aviso como `pendente`, dispara `processar_aviso` numa thread curta e responde **200** `{"success": true, "message": null}` — a reconsulta, a decisão, o Google e o e-mail levam segundos e a InfinitePay pede resposta em menos de 1 s. Reentrega de aviso sem desfecho final volta para a fila (antes caía como "duplicado"). Token errado → **404** (403 confirmaria o endereço) e `registrar_aviso_invalido` grava um resumo de até 2 KB **com `transaction_nsu = NULL`**, para não ocupar o NSU de um aviso legítimo. Erro ao gravar → 200 mesmo assim (500 faria a operadora reenviar em loop). Se a thread morre, a varredura reprocessa o que ficou `pendente` |
| `POST` | `/api/virtuais/pedidos/<public_token>/retorno` | **Público, `20 per minute` por IP do cliente.** A página do pedido manda os identificadores que a InfinitePay põe na URL de retorno (`order_nsu`, `slug`, `transaction_nsu`, `capture_method`, `receipt_url`). `order_nsu` diferente do do token → **404** "Pedido não encontrado." (nada gravado). Sem `slug`/`transaction_nsu`, ou pedido já pago → **200** com o resumo atual. Com eles → reconsulta + `decidir_pagamento` (`origem=retorno`) → **200** com o resumo, que pode já vir `pago` ou `cancelado`. Operadora fora, travada ou cobrança ainda não achada → 200 com o resumo, e os identificadores ficam num registro de aviso PRÓPRIO (`"origem": "retorno"` no corpo; nunca no pedido; no máximo um pendente por pedido) que a varredura de avisos reconsulta; retorno com valor divergente nasce decidido em "a conferir" com sino. Se o aviso autenticado da mesma transação chegar depois, ele sobrescreve esse registro (um retorno forjado com o NSU de outra família não sequestra o aviso dela). É a segunda prova de pagamento além do aviso: sem os identificadores a reconsulta não distingue "não pago" de "não achei" (teste 0 em produção) |
| `POST` | `/api/virtuais/pedidos/<public_token>/abandonar` | **Público, `20 per minute`.** A família desiste de uma reserva ainda não paga (FR-020a da 205, que mandava "abandonar" sem existir como; 310). Exige `{"client_token"}` da aba que criou a reserva (`prova_da_aba`, tempo constante) — sem ela **404**: o link do pedido circula, e só ele não desfaz a reserva de ninguém. Antes de liberar, reconsulta a cobrança como a varredura: "pago" ou operadora fora → **409**. Sem sinal de pagamento (nenhum identificador provado e nenhum aviso ou retorno esperando decisão) → `_liberar_reserva` e **200** com o resumo (`expirado`). Com sinal → **409** "Já recebemos um sinal de pagamento deste pedido…". Pedido que já não está ativo → 200 sem efeito |
| `GET` | `/api/virtuais/vitrine` | **Público.** Desde a 310 lista só campanhas publicadas com `listada = true`; a fora da vitrine abre normalmente pelo link |
| `GET` | `/api/virtuais/pagamentos-a-conferir` | `{"itens": [...]}` dos últimos 30 dias, não resolvidos, mais recentes primeiro (`listar_a_conferir`). Três origens: aviso `divergente`/`orfao` ou esgotado em 48 h sem desfecho (`tipo: "aviso"`); pedido liberado sem prova, `unverified_reason` `nao_sei`/`divergente`, enquanto seguir `expirado` — se o pagamento atrasado virou venda ou devolução, sai da lista (`tipo: "pedido"`); recusa da operadora ao criar o link, agrupada por código com `ocorrencias` (`tipo: "falha_link"`). Cada item traz `order_nsu`, campanha, motivo, valor do pedido e o pago (quando o aviso informou), `invoice_slug`, `transaction_nsu`, `receipt_url` e `criado_em` — o que a equipe precisa para achar a cobrança no app. Abandono de checkout nunca entra |
| `PATCH` | `/api/virtuais/pagamentos-a-conferir/<tipo>/<id>` | `{"resolvido": true, "nota"?}` → grava `resolvido_em/por` (aviso) ou `conferido_em/por` (pedido; na `falha_link` resolve o grupo inteiro do mesmo código) + `AuditLog`. Irreversível. Sem `resolvido: true` → 400 com campo; id ou tipo inexistente → 404 |
| `POST` | `/api/virtuais/pedidos/<id>/cancelar` | `{"motivo": "…"}` (obrigatório → 400 no campo; cortado em 300). Só pedido `pago` (senão **409**); presente 3D que já saiu de `pendente` na fila → **409** "combine com a produção antes". Trava pedido → horário; o horário volta a `livre` só se começar depois de 2 h, senão fica vendido sem dono; saem presente, entrega, escala e evento local (a venda some dos relatórios), o evento do Google é apagado depois do commit respeitando `CALENDAR_SUPPRESS_EVENT_WRITES`; nasce a devolução `desistencia` pendente e a família recebe o e-mail de cancelamento. Resposta `{"refund": …}` |

- **RBAC**: `pagamentos-a-conferir` (GET e PATCH) e `cancelar` usam `require_virtuais_access()` —
  `COMERCIAL`, `SUPERADMIN`, o mesmo gate das devoluções. O retorno é público por token não
  adivinhável e só aceita identificadores do próprio pedido.
- **Sino**: `notificacoes_ops.notificar_virtual_atencao` (kind `virtual.atencao`, para `COMERCIAL` e
  `SUPERADMIN`, link `/virtuais/devolucoes`) avisa devolução nova (dedupe por pedido e motivo), item
  "a conferir" novo (por item), recusa de link (por código e hora) e venda sem sala a menos de 6 h
  da chamada (por pedido).
- **Pacote à operadora** (`_gerar_link_pagamento`): descrição "<título> — pedido <order_nsu>" e
  `customer` só com `email` e `phone_number` (dígitos). O nome da criança deixou de ir como comprador
  e na descrição — dado de menor a terceiro sem necessidade. Recusa (4xx) não é repetida; só
  indisponibilidade entra no retry.
- **Trava fora da produção**: `INFINITEPAY_SUPPRESS_CALLS` (`config._suppress_infinitepay`) é
  verdadeira com banco em localhost/sqlite ou com `INFINITEPAY_SUPPRESS_CALLS=true`; escape
  `INFINITEPAY_ALLOW_LOCAL_CALLS=true` (cobra de verdade). Travado, o cliente levanta
  `InfinitePayTravada` (subclasse de "não sei") antes de qualquer requisição: o link não nasce (o
  `webhook_url` local apontaria para a produção), a reconsulta não sai, nada é efetivado nem
  cancelado. A camada `_ops` lê a chave a cada chamada e a passa ao cliente, que não importa Flask;
  chave ausente = travado. `CALENDAR_SUPPRESS_EVENT_WRITES` passa a cobrir também a criação do evento
  de venda da loja (`_criar_evento_google`) e a remoção no cancelamento de pedido pago: travada, a
  venda existe com id local e sala pendente.
- **`INFINITEPAY_API_KEY`** (opcional, segredo, `sync: false` no `render.yaml`; nunca no
  `SiteSetting`, que vai para o backup e o espelho). Com ela o link leva `X-Api-Key` e
  `options{valid_until: fim da trava com -03:00, single_payment: true}` — vence junto com a reserva
  e aceita um pagamento só. Sem ela, o pacote provado no teste A. O `create_app()` registra no log do
  deploy `[infinitepay] travada=… api_key=configurada|ausente (link sem validade)`.
- **IP do cliente**: o `frontend/server.js` põe `X-Manto-Client-Ip` = último item do
  `X-Forwarded-For` que recebe (o IP que a borda do Render viu — lido ANTES do `proxy.web`, porque o
  `xfwd` do http-proxy acrescenta o socket ao cabeçalho), sobrescrevendo o que o cliente mandar com
  esse nome (§5.2.1), e `X-Manto-Proxy-Secret` = `MANTO_PROXY_SECRET`. `api_utils.ip_do_cliente()`
  só aceita o IP informado junto com a prova certa (`hmac.compare_digest`); sem ela, `remote_addr`.
  Sem `MANTO_PROXY_SECRET` no backend o cabeçalho é aceito sem prova e o boot avisa `[proxy]` no
  log — o backend tem URL pública, e quem o chamasse direto trocando o cabeçalho escapava de todo
  limite, o de login inclusive (achado da revisão da 310). A reserva loga `[virtuais] origem:
  hash=<8> publico=sim|nao`, sem o IP. `ip_do_cliente()` e é a `key_func` do `Limiter` — portanto de **todo** `@limiter.limit` do
  sistema (login, portal, cadastro, formulários, NFC, loja) — e a origem anti-abuso da reserva. Antes o
  limitador via o IP da infraestrutura — o `ProxyFix(x_for=1)` confia em um salto e o caminho tem
  pelo menos dois — e o limite valia para a loja inteira (e o do login, para a empresa inteira). Só
  vale com o `MANTO_PROXY_SECRET` igual nos dois serviços.
- **Segredo fora dos logs**: o caminho do aviso **é** o segredo. `_MascaraSegredoDoAviso`
  (`app/__init__.py`) filtra `gunicorn.access` e `werkzeug` trocando o trecho depois de
  `/webhooks/infinitepay/` por `***` (`api_utils.mascarar_url_webhook`), sem tocar no
  `startCommand`; o `server.js` mascara o mesmo trecho no `console.error` do proxy.
- **Costura de verificação**: `VIRTUAIS_AVISO_SINCRONO` na config faz a rota processar o aviso na
  própria requisição (só o `verify_205` e o `verify_310` ligam).

### 3.13.5 Notificações internas — `notificacoes_read.py` / `notificacoes_write.py` (feature 272)

RBAC: só `@api_login_required`; **nenhum gate por papel** — o RBAC aconteceu na emissão (quem foi
endereçado) e a leitura filtra sempre por `Notification.user_id == current_user.id`. "Ver como" não
troca a caixa. REVENDEDOR_EDUCAMANTO nem chega aqui (guarda de perfil restrito da 078 → 403).

- `GET /api/notificacoes/nao-lidas` → `{unread_count}` — **o endpoint do polling** (60 s por aba
  visível; `refetchOnWindowFocus`): um COUNT no índice parcial, zero join.
- `GET /api/notificacoes?antes_de=<id>&limite=30&somente_nao_lidas=1` → `{items, next_before,
  unread_count}` — keyset por `id`, nunca offset; `limite` 1..100.
- `POST /api/notificacoes/<id>/lida` → `{id, read_at, unread_count}` — idempotente; id alheio → 404.
- `POST /api/notificacoes/<id>/ciente` (feature 339) → `{notificacao, unread_count}` — "Ciente" na faixa do evento, só da pessoa; grava `ciente_em` (e `read_at` se vazio); idempotente; id alheio ou de `kind` sem faixa → 404.
- `POST /api/notificacoes/lidas` `{ate_id}` → `{marcadas, unread_count}` — `ate_id` obrigatório
  (400 sem ele): "marcar todas" nunca engole o aviso que chegou depois de a lista ser desenhada.

Produtores da v1 (`notificacoes_ops.notificar_*`, textos junto do catálogo de `kind`): resposta de
formulário público (`formularios_write._notificar_comercial`, regime best-effort depois do fato —
**substituiu o e-mail da 266**; `send_form_response_email` foi removida), avaliação da cliente
(`feedback_write`, mesma transação do fato; nota ≤ 2 = `urgent`) e recusa de convite pelo talento
(`portal_ops.reject_invite`, mesma transação; `urgent` se o evento é em ≤ 7 dias; chave por dia).
Efeitos colaterais: `GET /api/formularios/respostas/<id>` marca lidas as notificações daquela
resposta **para quem abriu** (um GET que escreve, de propósito); `delete_response` apaga as da
resposta. Retenção (lida > 30 d, não lida > 180 d) no laço do review-cleanup e em `flask
notificacoes-limpar [--execute]`.

Produtor da feature 303: `notificar_evento_sumiu_google` (kind `evento.sumiu_google`, entidade
`calendar_event`, `urgent`, COMERCIAL e SUPERADMIN), chamado por `sumico_ops.marcar` na mesma
transação da marca; `dedupe_key` com o carimbo da marca (um aviso por sumiço, aviso novo se sumir
de novo). Toda saída da marca dá o aviso como lido para todos; a exclusão do evento apaga os avisos
dele (`_delete_event`).

Produtores da feature 306, chamados pelo ato do cancelamento (`cancel_ops._avisar_no_sino`) na
transação do ato, com a `dedupe_key` pronta (`cancel_ops._chave_do_sino`, sempre pelo evento da URL:
dois atos no mesmo grupo dão dois avisos) — o `notificacoes_ops` não importa o cancelamento. Nenhum
dos dois avisa o Superadmin, que é quem cancela:
- `notificar_evento_cancelado` (kind `evento.cancelado`, ENSAIO, `info`, entidade
  `calendar_event`): só quando algum dia cancelado tinha ensaio; um por pessoa por ato, com os
  ensaios que caíram no corpo e link para o evento; chave `evento.cancelado:<id da URL>`.
- `notificar_cancelamento_na_escala` (kind `evento.cancelado_escala`, CASTING): um por dia
  cancelado com escalados, contando pessoas e não vagas ("tire o artista da escala e avise cada um
  pelo WhatsApp"); `urgent` quando o dia é em até 7 dias, como a recusa de convite; link para a aba
  Produção do dia (`/events/<dia>?aba=producao`); chave `evento.cancelado_escala:<id da URL>:<dia>`.

Produtores da feature 315 (o pedido de cancelamento), chamados por `solicitacao_ops`:
- `notificar_pedido_cancelamento` (kind `evento.pedido_cancelamento`, SUPERADMIN ativos, entidade
  `calendar_event`, link `/events/<id>`): na transação do pedido (regime A); `urgent` quando o evento é em até 7 dias ou
  já passou; o corpo diz data · venda · recebido · escalados nos dias que o pedido alcança · alcance · quem pediu e o
  motivo — nunca nome nem PIX de quem recebe a devolução; chave `evento.pedido_cancelamento:<id>:<carimbo>`. Toda
  decisão o marca lido (sempre com o kind); a exclusão o apaga.
- `notificar_pedido_decidido` (kind `evento.pedido_decidido`, **só o autor**, por lista explícita): "Pedido recusado —
  <título>: <motivo>", "Evento cancelado — <título> (dd/mm)", "Dia dd/mm cancelado — <título>: a venda segue nos outros
  dias" ou "…: a venda passou para o dia dd/mm; os outros dias seguem", e "Evento excluído — <título>" (sem entidade e
  sem link, depois do commit da exclusão, regime B). O produtor não responde a quem perdeu o acesso nem a quem decidiu
  o próprio pedido; chave `evento.pedido_decidido:<id>:<decisão>:<carimbo do pedido>`.

Os ensaios que o ato apaga levam junto os avisos do sino deles (`event_ops._apagar_ensaio_no_banco`,
o mesmo caminho do botão e da troca de tipo). O e-mail de remoção ao elenco, um por talento com
e-mail, sai depois do commit.

**Feature 298**: formulário que ganha destino (ligado a evento por qualquer caminho, ou encerrado)
tem os avisos marcados como lidos **para todos** (`notificacoes_ops.marcar_lidas_por_entidade`, sem
filtro de usuário, na transação do fato); reabrir não reacende; formulário que já chega ligado não
gera aviso. Correções únicas pós-deploy, dry-run por padrão e com `MANTO_SEM_THREADS=1`:
`flask formularios-avisos-resolvidos [--execute]` (FR-019: avisos acesos de formulário com destino,
em lote via `marcar_lidas_por_entidades`) e `flask formularios-cliente-do-evento [--execute]`
(FR-020: formulários desde o corte ligados a evento com cliente e ainda sem cliente).

### 3.13.6 Contratos da ClickSign — `contratos_read.py` / `contratos_write.py` / `clicksign_webhook.py` (feature 317)

A Manto **lê** a conta ClickSign (PRIME DREAMS LTDA, API v3) e liga cada contrato de cliente à venda
(principal do grupo ou avulso). Fluxo e regras de domínio em `docs/04` §Contratos da ClickSign.

- **Cliente HTTP** `app/integracoes/clicksign_client.py` (sem Flask; `Authorization: <token>` puro,
  JSON:API, `page[size]` ≤ 50, `filter[status|created|modified]` com `AAAA-MM-DD,AAAA-MM-DD`; respeita
  `X-Rate-Limit-Remaining`). Exceções: `ClicksignRecusou` (4xx) × `ClicksignIndisponivel` ("não sei":
  timeout, 5xx, 429) × `ClicksignTravada`. Pré-condição da conta: **"E-mail do usuário da API"**
  preenchido em Configurações › API (sem ele, todo GET dá 403).
- **Núcleo**: `app/contratos/contratos_ops.py` (puro: leitor do nome, classificação, escolha da venda,
  documento vigente, situação, régua), `sincronizar_ops.py` (passada incremental, vínculo, anexo do PDF
  assinado, ligar/desligar/descartar/cobrança) e `situacao_ops.py` (leitura em lote para evento, Home e
  `/vendas`).
- **Tabelas** (migration `d3c7a1e5b317`, aditiva): `clicksign_documentos` (um envelope; UNIQUE
  `envelope_id`; `event_id` = principal, SET NULL; `vinculo` ligado/a_conferir/descartado/fora;
  `contrato_anexo_id` → `event_contracts`), `clicksign_desvinculos` (par documento × venda que a
  comercial desligou; CASCADE), `clicksign_cobrancas` (quem cobrou e quando; CASCADE).
- **Config** (`app/config.py`): `CLICKSIGN_ACCESS_TOKEN` (só env, `render.yaml` `sync: false`; vazio =
  integração desligada, aviso na subida), `CLICKSIGN_API_BASE` (default produção), trava
  `_suppress_clicksign()` (`CLICKSIGN_SUPPRESS_CALLS` / `CLICKSIGN_ALLOW_LOCAL_CALLS`; banco local =
  travado), `CLICKSIGN_SYNC_ENABLED`/`CLICKSIGN_SYNC_INTERVAL` (1800 s), `CLICKSIGN_AVISO_SINCRONO`
  (costura do verify).
- **Thread** `_start_clicksign_sync` (atrás de `MANTO_SEM_THREADS`; dorme 90 s; lock
  `site_settings.clicksign_sync_at`; repete se `clicksign_sync_pendente`).

| Método | Rota | O que faz |
|---|---|---|
| `POST` | `/api/webhooks/clicksign` | **Público, assinado.** `Content-Hmac: sha256=<hex>` = HMAC-SHA256 do corpo bruto com `site_settings.clicksign_webhook_secret` (ou o `_anterior` por 24 h), `compare_digest`; inválido ou sem segredo → **404**; corpo > 64 KB → 413; `60/min`. Válido → **200** e uma passada incremental fora da requisição. **O conteúdo do aviso não é lido** — só a reconsulta à ClickSign decide. |
| `GET` | `/api/contratos/a-conferir` | Lista completa de documentos a conferir, com motivo e vendas sugeridas. |
| `POST` | `/api/contratos/<id>/cobranca` | Registra o "Cobrar contrato" (a tela copia a mensagem). 201 `{ultima_cobranca}` · 409 `nao_cobravel` (assinado, vencido, satélite, venda cancelada, não vigente). |
| `POST` | `/api/contratos/<id>/ligar` | `{event_id}` → liga à venda do evento (sempre o principal). 409 `ja_ligado` / `tipo_fora` / `cancelado` (trava 312 no núcleo, `exigir_evento_vivo`). |
| `POST` | `/api/contratos/<id>/desligar` | Volta a "a conferir" e grava o par em `clicksign_desvinculos` (não religa sozinho). 409 `nao_ligado`. |
| `POST` | `/api/contratos/<id>/descartar` | "Não é de nenhuma venda": sai da conferência para sempre. 409 `ja_ligado`. |

Leitura embutida: `GET /api/events/<id>` ganha o bloco `contrato` (dentro de `show_comercial`, num
savepoint — falha vira `null`) e `mensagens.contrato_canal`/`contrato_prazo`; `GET /api/dashboard`
ganha `comercial.contratos` (`None` na volta cedo de falha das vendas); a coluna Contrato de `/vendas`
(`contract_status_map`) passa a ler a situação da venda com a integração ligada (FR-019).

**Comandos** (Shell do Render, `MANTO_SEM_THREADS=1`): `flask clicksign-sincronizar [--desde AAAA-MM-DD]
[--ate] [--aplicar]` (sem `--desde`, começa em `corte_dia_sp()` = 01/06/2026; sem `--aplicar` lê, conta
e desfaz — nem lock, nem marco; envelope que falha é pulado e o marco para nele; todo anexo pendente é varrido
em toda passada) e `flask clicksign-webhook --listar | --registrar | --remover <id> [--aplicar]` (a URL
sai de `PUBLIC_BASE_URL` + `/api/webhooks/clicksign` — Princípio XIV; grava `clicksign_webhook_id` e o
segredo; recadastrar guarda o anterior 24 h; travado numa cópia local). Roteiro em `specs/317-contratos-clicksign/quickstart.md` §3.

### 3.13.7 Conversas (WhatsApp e Instagram) — `whatsapp_webhook.py` / `instagram_webhook.py` / `conversas_read.py` / `conversas_write.py` / `conversas_equipe_write.py` (features 325, 328 e 330)

A Plataforma recebe e envia WhatsApp pela Cloud API da Meta (Fase 1 do `docs/specs/PLANO_CRM_PROPRIO.md`).

- **Fluxo e invariantes**: `docs/04` §6, linha "Conversas".
- **Contrato completo**: `specs/325-crm-whatsapp-fundacao/contracts/api.md`.
- **Cliente HTTP** `app/integracoes/whatsapp_client.py`: sem Flask, `ConexaoMeta` por parâmetro, Graph `v26.0`,
  `Authorization: Bearer`.
- **Núcleo** `app/conversas/` (puro).
- **Comando** `flask whatsapp-reprocessar [--aplicar]` (Shell do Render, `MANTO_SEM_THREADS=1`): sem `--aplicar`,
  só conta.
- **Thread** `_start_whatsapp_sweep` (atrás de `MANTO_SEM_THREADS`; sobe só com o módulo ligado; a cada 60 s).

| Método | Rota | O que faz |
|---|---|---|
| `GET` | `/api/webhooks/whatsapp` | **Público.** Desafio da Meta: com `hub.mode=subscribe` e `hub.verify_token` = `WHATSAPP_VERIFY_TOKEN` (`compare_digest`) → 200 `text/plain` com o `hub.challenge`; senão, ou com o módulo desligado → **404**. `60/min`. |
| `POST` | `/api/webhooks/whatsapp` | **Público, assinado.** `X-Hub-Signature-256: sha256=<hex>` = HMAC-SHA256 do corpo bruto com `WHATSAPP_APP_SECRET`; inválido, sem assinatura ou desligado → **404**; corpo > 256 KB → 413. Válido → grava `whatsapp_avisos` e responde **200** sempre; processa fora da requisição (`WHATSAPP_AVISO_SINCRONO` = na hora, costura do verify). `300/min`. |
| `GET` | `/api/conversas` | Lista: `busca` (≥ 2 caracteres; nome de perfil, ficha ou telefone), `antes` (cursor ISO), `filtro` (328: `todas` · `minhas` · `sem_responsavel`; outro → 422 `fields.filtro`). Devolve `configurado`, `envio_travado`, `poll_segundos`, `conversas[]` e `proximo`. Cada conversa traz `responsavel` (`{id, nome}` ou `null`), `responsavel_ativo` e `aguardando_desde`. (349) `recorte` (`esperando` · `orcamento_parado` · `anuncio`; outro → 422 `fields.recorte`) e `dias` (2 · 5 · 9, padrão 2; outro → 422 `fields.dias`); cada conversa ganha `venda` `{anuncio, etapa, etapa_rotulo, qualificada, perdida{motivo, rotulo}\|null, lembrete_em}`, em lote. |
| `GET` | `/api/conversas/<id>` | Conversa e as 50 últimas mensagens (`antes=<mensagem_id>` pagina para trás), mais `tem_mais` e `notas` (328: as 200 mais recentes, em ordem). Não zera as não lidas. |
| `GET` | `/api/webhooks/instagram` | (330) **Público.** Desafio da Meta com o `WHATSAPP_VERIFY_TOKEN` (o app é o mesmo); senão, ou com o Instagram desligado → **404**. `60/min`. |
| `POST` | `/api/webhooks/instagram` | (330) **Público, assinado** com o `WHATSAPP_APP_SECRET`. Inválido ou desligado → **404**; > 256 KB → 413. Grava na mesma fila crua e responde 200. `300/min`. |
| `POST` | `/api/conversas/<id>/orcamento` | (333) `{orcamento_id, chave_envio, cliente?, somente_pdf?}` (`somente_pdf`: o reenvio do PDF recusado, sem a mensagem) → 201 (novo) ou 200 (a mesma chave), com `envio`, `mensagens` (as partes do texto e o PDF) e `conversa`. 404 conversa/orçamento; 422 `fields.orcamento` (sem a mensagem pronta), `fields.cliente`/`nome`/`telefone` (a ficha), `fields.chave_envio`; 409/503 do envio comum, **antes** de criar ficha ou registro. |
| `POST`/`DELETE` | `/api/conversas/<id>/ficha` | (333) Liga à ficha (`{client_id}`) ou cria (`{nome, telefone}`) → 200 `{conversa, reaproveitada}`; remove o vínculo sem apagar → 200 `{conversa}`. As duas marcam `ficha_manual`. |
| `GET` | `/api/conversas/<id>/formularios` | (333) Os formulários públicos (`comum` Pré-contrato, `corporativo`) com o link curto (`PLATFORM_BASE_URL/f/<slug>`) e o texto pronto. |
| `GET` | `/api/conversas/funil` | (335) `?inicio&fim` (datas de São Paulo; padrão o mês corrente; até 366 dias), `canal`, `campanha` (o nome, `__sem_anuncio__` ou `__desconhecida__`), `dividir` (`vendedor`\|`campanha`\|`canal`; 351: também `frente`\|`anuncio`\|`peca`\|`conceito`, pelo primeiro anúncio da conversa, sem dinheiro) → `{periodo, total, etapas[{chave, rotulo, quantidade, sobre_chegou, passagem}], dividir, grupos[{chave, rotulo, quantidades, conversao}], campanhas[{valor, rotulo, quantidade}]}`; 422 com `fields`. |
| `GET` | `/api/conversas/funil/parados` | (335) os mesmos filtros + `etapa` → `{etapa, rotulo, total, conversas[{id, nome, canal, vendedor, primeiro_contato, campanha}]}` (até 200, do primeiro contato mais novo para o mais antigo). |
| `GET` | `/api/conversas/funil` | (335) `?inicio&fim` (datas de São Paulo; padrão o mês corrente; até 366 dias), `canal`, `campanha` (o nome, `__sem_anuncio__` ou `__desconhecida__`), `dividir` (`vendedor`\|`campanha`\|`canal`) → `{periodo, total, etapas[{chave, rotulo, quantidade, sobre_chegou, passagem}], dividir, grupos[{chave, rotulo, quantidades, conversao}], campanhas[{valor, rotulo, quantidade}]}`; 422 com `fields`. (349) Ganha `primeira_resposta {respondidas, sem_resposta, sem_autor, mediana_minutos, ate_15_min}`, `qualificadas`, `perdidas` e `motivos_de_perda[{codigo, rotulo, quantidade}]`; cada grupo ganha `qualificadas`, `perdidas`, `mediana_minutos` e `ate_15_min`. |
| `GET` | `/api/conversas/funil/parados` | (335) os mesmos filtros + `etapa` → `{etapa, rotulo, total, conversas[{id, nome, canal, vendedor, primeiro_contato, campanha}]}` (até 200, do primeiro contato mais novo para o mais antigo). (349) Cada conversa ganha `perdida`, `qualificada`, `primeira_resposta_minutos`, `primeira_resposta_sem_autor`, `primeira_resposta_pendente` e `lembrete_em`; a perdida continua na lista, com o motivo. |
| `GET` | `/api/conversas/<id>/venda` | (349) O painel da venda: `etapa`, `anuncio`, `primeira_resposta` (com `autor` nulo e `origem` no eco), `perda`, `qualificacao` (`qualificada`, `pela` regra\|decisao, `pontos`, `corte`, `sinais[]`, quem decidiu), `lembrete`, `parado` (`orcamento_em`, `dias`), `fechamento` (`orcamento_id`, `cliente`, `vendedor`) e `motivos_de_perda[{codigo, rotulo, pede_frase}]`. 404. |
| `POST`/`DELETE` | `/api/conversas/<id>/perdida` | (349) `{motivo, frase?}` (motivo da lista; frase obrigatória no `outro`, até 300) → 200 `{venda}`; 422 `fields.motivo`/`frase`. Marcar apaga o lembrete. `DELETE` reabre (idempotente). |
| `POST` | `/api/conversas/<id>/qualificacao` | (349) `{decisao: qualificada \| nao_qualificada \| null}` → 200 `{venda}`; `null` volta para a regra; 422 `fields.decisao`. |
| `POST`/`DELETE` | `/api/conversas/<id>/lembrete` | (349) "Lembrar amanhã" (9h de São Paulo do próximo dia, para quem tocou; um por conversa) / cancelar → 200 `{venda}`. Nada sai para a cliente. |
| `GET` | `/api/clientes/<id>/linha-do-tempo` | (335) `{marcos[{tipo, quando, titulo, detalhe, link}]}`, do mais novo para o mais antigo, até 300; `quando` em ISO com o fuso. |
| `GET` | `/api/push/chave` | (332) `{ligado, chave_publica}`; sem o par VAPID, `ligado: false` e chave `null`. (376) As três rotas `/api/push/*` passam a aceitar também quem tem jornada vigente (§4.3); corpo e respostas iguais. Na entrega, cada `Aviso` tem um público (`app/push/constantes.py`: `conversas`, o padrão, ou `ponto`) e `push_ops._aparelhos` filtra por ele: Conversas = quem é da equipe de atendimento (`e_da_equipe`); ponto = pessoa ativa e com acesso. `Aviso.ttl_s` (vazio = as 24 h de antes) é o prazo no serviço de avisos; `publico` e `ttl_s` não vão no corpo entregue ao aparelho. |
| `POST` | `/api/push/aparelhos` | (332) O `PushSubscription.toJSON()` do navegador → 201 `{ok}` (upsert pelo `endpoint`, da pessoa logada). Endpoint fora dos serviços de aviso conhecidos, sem https ou chaves de tamanho errado → 422 `fields.aparelho`; sem o par → 503 `nao_configurado`. Funciona com o envio travado. |
| `DELETE` | `/api/push/aparelhos` | (332) `{endpoint}` → 204; só apaga o aparelho da própria pessoa. |
| `GET` | `/api/conversas/equipe` | (328) Para quem se pode transferir: `{equipe: [{id, nome}]}` — ativos, com acesso e papel COMERCIAL/SUPERADMIN, por nome. |
| `POST` | `/api/conversas/<id>/responsavel` | (328) `{acao: assumir · transferir · devolver, responsavel_id?}` → 200 `{conversa}`. 409 `ja_assumida` (com o nome; também para quem perde a corrida do "Assumir") e `alterada` (corrida na transferência ou na devolução); 422 `fields.responsavel_id` (destino fora da equipe) e `fields.acao`; 404. Transferir avisa o destino no sino. |
| `POST` | `/api/conversas/<id>/notas` | (328) `{texto}` → 201 `{nota}`. Vazio ou > 2.000 → 422 `fields.texto`. Nunca fala com a Meta. |
| `GET`/`POST` | `/api/conversas/respostas-rapidas` | (328) Lista por título / cria `{titulo, atalho?, texto}` → 201. 422 por campo (vazio, longo, repetido, atalho com espaço). |
| `PATCH`/`DELETE` | `/api/conversas/respostas-rapidas/<id>` | (328) Altera só os campos enviados → 200; exclui → 204; 404. |
| `GET` | `/api/conversas/midia/<id>[/<nome>]` | O arquivo (`send_file`, `conditional`). Sem papel, inexistente ou não `guardada` → **404**. O `<nome>` só serve à extensão do visualizador. |
| `GET` | `/api/conversas/modelos` | Modelos aprovados e suportados (só variáveis no corpo), com cache de 5 min por processo; falha → 503. |
| `POST` | `/api/conversas/<id>/mensagens` | JSON `{texto, chave_envio}` ou multipart `arquivo`, `legenda`, `chave_envio`. 201 (nova) ou 200 (mesma chave), com `mensagem`. 409 `janela_fechada` / `envio_travado`; 503 `nao_configurado`; 422 `invalido` + `fields`. Falha da Meta = 201 com `situacao: "falhou"` e motivo. |
| `POST` | `/api/conversas/<id>/modelo` | `{nome, idioma, variaveis[], chave_envio}`; vale com a janela fechada; 422 se o modelo não é aprovado ou o número de variáveis não confere. |
| `POST` | `/api/conversas/<id>/lida` | Zera `nao_lidas` e marca a última recebida como lida na Meta (melhor esforço). 204. |

`GET /api/auth/me` ganha `conversas_ligadas` (papel real COMERCIAL/SUPERADMIN **e** módulo ligado), que controla o
item do menu.

**Instagram Direct (feature 330, Fase 2b do plano).** Ligado **pela Página do Facebook** (mensageria do Instagram
na Graph API, `graph.facebook.com/v26.0`), no mesmo app Meta do WhatsApp. Fluxo e invariantes em `docs/04` §6;
contrato em `specs/330-crm-instagram-direct/contracts/api.md`.
- **Núcleo**: `instagram_ops` (aviso → conversa, mensagem por anexo, eco, reação, visto, apagada, perfil depois do
  commit) e `canais` (pré-condições, janela, tipos, envio e motivo). O `aviso_ops.processar_aviso` despacha pelo
  `object`; o `envio_ops` desvia pelo canal da conversa (`_concluir` comum). Cliente `app/integracoes/instagram_client.py`
  sobre o mesmo transporte (`whatsapp_client.requisitar`, agora público, e `WhatsappRecusou.subcode`).
- **Lista**: `GET /api/conversas?canal=whatsapp|instagram` (outro → 422 `fields.canal`); a resposta ganha
  `canais_ligados`, e `configurado` vale com qualquer canal. Cada cartão ganha `usuario` e `janela`
  (`aberta`/`humana`/`fechada`).
- **Envio no Instagram** (`POST /{INSTAGRAM_PAGE_ID}/messages`):
  - a janela é de 24 h normal, até 7 dias com `MESSAGE_TAG`/`HUMAN_AGENT`, e depois 409 `janela_fechada`;
  - o texto vai até 1.000 bytes;
  - os arquivos aceitos são foto até 8 MB e vídeo, áudio e PDF até 25 MB, com upload direto (`filedata`);
  - o áudio gravado (webm/ogg) vira m4a (`midia_ops.audio_para_m4a`);
  - o modelo responde 409 `sem_modelos`, e a lida não chama a Meta;
  - recusa da marca humana (código 10/200 com a tag) ou do roteamento (subcódigos de outro app no controle)
    vira "não entregue" com o motivo próprio.
- **Mídia recebida**: o link do anexo vem no `dados` da mensagem e é baixado sem token; o MIME sai da assinatura dos
  bytes.

**O comercial mede e fecha (feature 349).** Rotas novas em `app/api/conversas_venda.py`. Fluxo e invariantes em
`docs/04` §6; contrato em `specs/349-comercial-mede-e-fecha/contracts/api.md`.
- **Primeira resposta** (`primeira_resposta_ops`): UPDATE condicional nos pontos que já abrem e encerram a espera da 328
  — `aviso_ops._gravar_recebida`/`instagram_ops._chegou_da_cliente` (primeira mensagem), `equipe_ops.resposta_da_equipe`
  (Plataforma, com autor), `aviso_ops._gravar_eco` (celular) e `instagram_ops._gravar_eco` (outro app), sem autor. O
  `failed` depois do aceite recalcula pelas mensagens.
- **Pontuação** (`pontuacao_ops`, só leitura e em lote): formulário +3, data do evento até 90 dias +2 (mais longe +1),
  orçamento +1, recompra +2; corte 3. Constantes em `app/conversas/constantes.py`.
- **Lista** (`venda_ops.resumos_da_lista`): reusa `funil_ops._etapas` e a pontuação para a página inteira — ~10 consultas
  por página de 50, nunca uma por conversa. O recorte `orcamento_parado` é o mesmo SQL da régua (`parado_ops`).
- **Lembrete e régua** (`parado_ops.avisar_lembretes`, última rotina da `whatsapp-sweep`): sino `conversa.lembrete`
  (quem marcou; sem acesso, quem atende ou a equipe) e `conversa.orcamento_parado` (degraus 2/5/9 dias, `dedupe_key =
  conversa.orcamento_parado:{id}:{epoch do orçamento}:{degrau}`, só o degrau atual, até o 10º dia), das 9h às 21h;
  push com a tag `lembrete-{id}` depois do commit. Nada escreve na conversa.
- **Criar evento**: `POST /api/events` aceita `conversa_id` (abaixo) e o ponto único `fechamento_ops.ligar_evento_a_conversa`.

**Linha do tempo e funil (feature 335, Fase 3c do plano).** Só leitura, sem tabela nova. Fluxo e invariantes em
`docs/04` §6; contrato em `specs/335-crm-linha-do-tempo/contracts/api.md`.
- **Funil** (`app/conversas/funil_ops.py`): a coorte são as conversas cujo primeiro contato — a menor data entre as
  mensagens recebidas e os contatos por anúncio, numa agregação só (`UNION ALL` + `GROUP BY` + `HAVING`) — caiu no
  período (datas de São Paulo convertidas para UTC). Cada conversa fica na etapa mais avançada que alcançou depois
  do primeiro contato: orçamento (envio pela conversa ou orçamento ligado à ficha), formulário (`client_id`),
  evento vivo (`EventClient`), pagamento (`event_payments` ou parcela recebida, no evento ou no principal do grupo)
  e avaliação. Uma consulta por fato, em lote (`= ANY(:ids)`), com o máximo do momento por chave comparado ao
  primeiro contato.
- **Linha do tempo** (`app/clientes/linha_do_tempo_ops.py`): entrada, primeiro contato de cada conversa da ficha,
  anúncios, orçamentos (um por orçamento, no primeiro envio), formulários, eventos vivos, pagamentos (a hora do PIX
  quando há) e avaliações; os links de conversa e de orçamento só para quem abre essas telas.

**Origem do anúncio (feature 334, Fase 3b do plano).** Nenhum endpoint novo. Fluxo e invariantes em `docs/04` §6;
contrato em `specs/334-crm-origem-do-anuncio/contracts/api.md`.
- **Captura** (`anuncio_ops`, dentro da transação do aviso, sem chamada externa): `messages[].referral` do WhatsApp
  (`source_type` `ad` = anúncio, `post` = publicação) em `aviso_ops._gravar_recebida`; no Instagram, o
  `referral` do item (a abertura `OPEN_THREAD`, que cria a conversa), da mensagem ou do botão, em
  `instagram_ops`. Só `anuncio` entra na fila da consulta e vira origem.
- **Campanha**: `anuncio_ops.consultar_pendentes()` depois do commit de cada aviso (por último, depois do celular e
  das mídias) e `reconsultar()` na varredura, que refaz a falha depois de 24 h. `GET /{ad_id}?fields=name,campaign`
  pelo `whatsapp_client.requisitar` (`meta_anuncios_client`); claim por linha (`FOR UPDATE SKIP LOCKED`), até 10
  por vez. A resposta propaga o `utm_campaign` para as fichas que esse anúncio trouxe. Nunca levanta.
- **Ficha**: `anuncio_ops.aplicar_na_ficha` na captura e sempre que a conversa ganha ficha (`ficha_ops.ligar`,
  `ficha_para_envio`, `aviso_ops._vincular_cliente`); `ao_ganhar_ficha` dá o canal ("WhatsApp"/"Instagram") à
  ficha criada agora sem anúncio.
- **Leitura**: `GET /api/conversas/<id>` ganha `anuncio` (o contato mais recente por anúncio ou publicação: `tipo`,
  `titulo`, `campanha`, `link`, `quando`; só no detalhe, a lista não muda); `GET /api/clientes/<id>` ganha `origem`
  (`lead_origin`, `campanha`, `primeiro`, `recente`); `GET /api/marketing/desempenho` ganha `returns` e
  `return_events` por campanha.

**Orçamento e formulário pela conversa (feature 333, Fase 3a do plano).** O portão da Fase 3 é "um orçamento de
verdade vai da conversa à venda sem copiar e colar". Fluxo e invariantes em `docs/04` §6; contrato em
`specs/333-crm-orcamento-na-conversa/contracts/api.md`.
- **Núcleo**: `costura_ops.enviar_orcamento` não fala com a Meta. Ordem:
  - `envio_ops.conferir_envio` (canal, trava, janela) antes de tudo;
  - a ficha (`ficha_ops.ficha_para_envio`) e o registro em `orcamento_envios`;
  - cada parte da mensagem pronta por `envio_ops.enviar_texto` (`{chave}:n`; no Instagram, até 1.000 bytes,
    quebradas entre parágrafos) e o PDF por `enviar_arquivo` (`{chave}:pdf`, gerado só se ainda não saiu, com o
    nome de `quote_ops.nome_do_pdf`, o mesmo do download).
  - A mesma chave refaz só o que faltou.
- **Ficha**: `ficha_ops.ficha_pelo_telefone` é a regra da 325 (com e sem o nono dígito; com duas, a exata), agora
  fonte única também da `_vincular_cliente`, que respeita a `ficha_manual`. No envio, sem ficha:
  - no WhatsApp, a do telefone ou uma nova com origem `conversa`. O nome é o do orçamento só se ele ainda não tem
    ficha; senão, o do perfil.
  - no Instagram (ou com a ficha removida à mão), 422 `fields.cliente` até o vendedor escolher.
- **Ficha nova**: com `phone_display` legível; a do WhatsApp guarda o wa_id como veio (E.164, sem o "55" do
  `normalize_phone` em número estrangeiro); a do orçamento é gravada por `UPDATE … WHERE client_id IS NULL`.
- **Orçamento**: `GET /api/orcamento/historico` ganha `enviado_em` e `cliente` por linha (um SELECT agrupado e o
  `joinedload`); o detalhe ganha
  `cliente` e `envios`; `GET /api/events/new/prefill` ganha `cliente` com o orçamento ligado.

**Avisos no celular (feature 332, Fase 2c do plano).** Web Push padrão (Chrome, Edge, Firefox e Safari; no iPhone
só com a Plataforma na Tela de Início, iOS 16.4+), **sem biblioteca de Web Push**: a cifra `aes128gcm` (RFC 8291) e
o token VAPID ES256 (RFC 8292) moram em `app/push/webpush.py`, sobre o `cryptography` (fixado `==46.0.7` no
`requirements.txt`, a mesma versão da 329) e o `requests`. O verify confere a cifra contra o vetor oficial do RFC
8291 (apêndice A), byte a byte, e um serviço de avisos falso confere o token e decifra cada aviso. Fluxo e invariantes em `docs/04` §6;
contrato em `specs/332-crm-avisos-no-celular/contracts/api.md`.
- **Núcleo**: `app/push/push_ops.py` (registro, remoção, `despachar` numa thread própria e `entregar`) fica
  embaixo; quem decide o quê e para quem é `conversas/celular_ops.py` (mensagem nova) e `equipe_ops` (alerta de
  15 min e transferência), sempre **depois do commit**. Os processadores do aviso da Meta juntam num conjunto
  `chegadas` as conversas com mensagem nova da cliente; depois do commit, perfil → celular → mídia. Uma thread por
  rodada; os aparelhos são lidos e a conexão volta ao pool **antes** da rede, e o 410 e o `ultimo_aviso_em` entram
  numa transação curta depois. Um aparelho com problema nunca corta a entrega dos outros.
- **Registro**: só serviços de aviso conhecidos em https e chave do aparelho na curva P-256. Par VAPID que não
  confere (pública que não é da privada) = desligado, com aviso na subida.
- **O aviso**: `{titulo, corpo, link, tag}` cifrado (o corpo é a última mensagem da cliente, não a prévia da lista); `tag` `conversa-{id}` / `espera-{id}` / `transferida-{id}`
  (avisos da mesma conversa se substituem); TTL de 1 dia; urgência `high` na mensagem; timeout (5, 10) s.
- **Navegador**: `frontend/apps/internal/public/` (`manifest.webmanifest`, `sw.js`, ícones), servido na raiz pelo
  `server.js` com `no-cache`. O service worker só mostra e abre o aviso: sem cache de página, de propósito.

**Equipe na caixa (feature 328, Fase 2a do plano).** Fluxo e invariantes em `docs/04` §6; contrato em
`specs/328-crm-equipe-na-caixa/contracts/api.md`.
- **Núcleo**: `equipe_ops` (responsável, espera, alerta, notas) e `respostas_ops`. `equipe_ops` fica embaixo e nunca
  importa `aviso_ops`/`envio_ops`; por isso `relogio.agora_utc` e `recusa.Recusa` são módulos próprios
  (`EnvioRecusado` herda de `Recusa`).
- **Sino**: `conversa.esperando` (severidade `urgent`, `dedupe_key = conversa.esperando:{id}:{epoch do início}`; para o
  responsável da equipe, senão para COMERCIAL/SUPERADMIN pelo catálogo; apagado quando a espera acaba, por
  `apagar_por_entidade(..., kind=)`) e `conversa.transferida` (`info`, só para o destino, `dedupe_key` com o epoch de
  `assumida_em`). Os dois com entidade `("conversa", id)` e link `/conversas?c={id}`.
- **Alerta**: `equipe_ops.alertar_esperas` na passada da `whatsapp-sweep` (60 s), depois dos avisos refeitos. Só das
  9h às 21h de São Paulo (`HORARIO_DE_ALERTA`, constante), para esperas de mais de 15 min com a janela de 24 h aberta
  e ainda sem aviso, das mais antigas, até 50 por passada. O título diz "há 16 min" ou, a partir de uma hora, "há 12 h".
- **Espera**: aberta e encerrada por UPDATE condicional (`aguardando_desde`), na ordem das mensagens; reação não abre
  nem encerra; o eco sem texto (áudio, foto) conta como resposta.
- **Áudio gravado**: `POST /mensagens` aceita `audio/webm` (Chrome/Edge) e o converte para ogg com
  `midia_ops.webm_para_ogg` (ffmpeg `-c:a copy`, arquivo temporário, 60 s; o binário vem de
  `video_ops.caminho_do_ffmpeg()`), depois das pré-condições. Sem ffmpeg ou na falha → 422 `fields.arquivo` "Não foi
  possível preparar o áudio. Envie o arquivo pelo clipe.". Áudio ogg com Opus (`OpusHead` na primeira página) sai com `voice: true` (nota de voz); o ogg/vorbis do clipe vai como
  áudio comum.

### 3.14 Superfícies públicas (sem login)
**Catálogo — item avulso × tema (fase 1, migration `c8f4d92e17ab`).** `catalog_items.figurino_sheet_id`
guarda a ficha do item quando ele se contrata SOZINHO. INVARIANTE: item com elenco (um tema) tem
esse campo `NULL` — num tema a ficha é de cada `CatalogCharacter`. Endpoints:
`POST /api/admin/catalogo/<id>/figurino` (vincula/desvincula; 400 em tema) ·
`POST /api/admin/catalogo/<id>/virar-avulso` (tema de 1 personagem → avulso herdando a ficha).
O tipo do item não é coluna: `kind` = `"tema"` se tem elenco, senão `"avulso"`.

`GET /api/cadastro/check-cpf` · `POST /api/cadastro` (devolve `id`, `email` e `verify_token`) ·
`POST /api/cadastro/confirmar` (token do link; consome o token) ·
`POST /api/cadastro/reenviar` (autenticado pelo par `id` + `verify_token`; corrige **só** o email
e reenvia — feature 219) ·
`GET /api/formularios/<form_type>/schema` · `POST /api/formularios/<form_type>` ·
`GET|POST /api/avaliar/<token>` (feedback da cliente) ·
`GET /api/virtuais/campanhas/<slug>` e `.../horarios` (feature 205) ·
`POST /api/origem/codigo` (feature 348, `origem_public.py`).

**Feature 348 — o código do site.** `POST /api/origem/codigo` recebe os marcadores da URL (`gclid`, `gbraid`,
`wbraid`, `fbclid`, `gad_campaignid`, `utm_id`, `utm_*`), `pagina` e `procedencia` (só texto; o resto é
ignorado) e devolve **201** `{codigo, linha, validade_dias}` — a `linha` ("Código do site: #A7K2Q") é a fonte
única do texto da mensagem; sem marcador → 400. `20 per hour` por endereço. O app público chama uma vez por
clique novo (`lib/origem.ts`, fora da loja). `POST /api/formularios/<tipo>` aceita `origem_codigo`: código vivo
(≤ 90 dias) põe a linha no fim da mensagem do `wa_link` e liga a resposta ao código; inválido ou ausente, a
resposta de hoje. No aviso do WhatsApp, `#XXXXX` em qualquer mensagem de texto da cliente liga o código à
conversa (o primeiro uso vence) e cria o contato de origem `site`.
Admin dos formulários: `formularios_admin_read/write.py`
(`/api/formularios/respostas*`, `/api/formularios/editor/*`). O `_response_summary` de
`GET /api/formularios/respostas` e `…/respostas/search` inclui **`client_name`** (nome do cliente
vinculado ou `null`) — a coluna "Situação" da tela `/formularios` mostra o badge
"Cliente: `<nome>`" sem abrir o detalhe; `list_responses`/`search_responses` fazem `joinedload`
do cliente para não gerar N+1.

**Feature 220**: `GET /api/formularios/respostas` aceita `?filtro=sem_evento|sem_cliente|
ambiguos|futuros_sem_evento` (`formularios_ops.STATUS_FILTERS`; `futuros_sem_evento` ordena por
`event_date` asc) e devolve sempre `counts` (`formularios_ops.count_status`, 1 query com `FILTER`)
para os cartões da tela. O vínculo automático (`_attempt_auto_link`) só vincula com **data +
telefone confirmados**; `formularios_ops.ensure_event_client` garante a linha em `event_clients`
(e o `client_id` denormalizado) em todo vínculo manual/associação com cliente conhecido.

**Feature 298 — o formulário vira evento** (contratos em `specs/298-formulario-vira-evento/contracts/`):
- `GET /api/formularios/respostas?filtro=` aceita as partições por destino (`sem_destino`,
  `com_evento`, `encerrados`, `historico`; filtro antigo cai em "todas", sem erro); `counts` são as
  partições + `corte` (AAAA-MM-DD, SP); `truncado` avisa quando o filtro passa de 200. O resumo
  ganha `destino`, `tipo_rotulo`, `closed_reason`/`closed_reason_label`/`closed_note`/
  `closed_by_name`/`closed_at`; `created_at` e `closed_at` saem com `+00:00`.
- O detalhe ganha `motivos_encerramento` (`[{codigo, rotulo, pede_frase}]` — a tela não tem cópia),
  `sugestao`, `divergencia_cliente` (recalculada a cada leitura) e `flags` (`pode_encerrar`,
  `pode_reabrir`, `pode_criar_evento`).
- Novos, em `formularios_admin_write`: `POST …/<id>/encerrar` `{motivo, frase}` (400 com `fields`,
  409 destino já dado, 422 formulário do histórico) · `…/reabrir` (409 "Este formulário não está
  mais encerrado.") · `…/manter-entre-repetidos` (encerra como `repetido` os outros sem destino do
  mesmo telefone, uma `audit()` por formulário; 422 sem telefone) · `…/sugestao/<event_id>/confirmar`
  (404 sugestão que não vale mais; 409) · `…/sugestao/<event_id>/descartar` (`ON CONFLICT DO
  NOTHING`: idempotente e definitivo) · `…/usar-cliente-do-evento` (409 sem evento com cliente; o
  evento nunca muda). Em `formularios_admin_read`: `GET …/para-evento` (o formulário traduzido para o
  cadastro — `contracts/pre-evento.md`; 409 se já tem evento; só leitura, não apaga aviso).
- `POST …/vincular-evento` **não sobrescreve mais**: 409 "Este formulário já tem destino." e a
  resposta vira `{response, divergencia_cliente, event_id, event_title}`.
- **Núcleo único de vínculo**: tela, sugestão, criar evento, aba Comercial, edição do evento, envio
  público e reprocessamento do sync passam por `formularios_ops.apply_event_link` — desfaz o
  encerramento, leva a cliente nos dois sentidos sem trocar ninguém quando divergem, grava
  `event_link_locked` só em decisão humana e apaga o aviso para todos.
- `POST /api/events` com `form_response_id` bloqueia o formulário (`FOR UPDATE`) **antes** do Google
  e responde 409 sem tocar a agenda se ele já tem evento; `PATCH /api/events/<id>` e
  `…/form-response` respondem 409 com a mesma mensagem (antes: silêncio no primeiro, outra frase no
  segundo).
- Envio público (`POST /api/formularios/<tipo>`): a cliente pelo telefone vem antes do vínculo de
  evento (preserva `auto_phone` e o preenchimento da ficha); formulário que já chega ligado não
  gera aviso.

`GET /api/gastos/eventos?date=YYYY-MM-DD` (seletor de vínculo de evento, consumido tanto por
Gastos Extras quanto pelo detalhe de resposta em `/formularios`) respondia **500 no Postgres** até
a feature 188 — `gastos_ops.search_events_by_date` comparava `func.date(start_at)` com uma string.
Corrigido para comparar com o objeto `date`.

### 3.15 Portal do Artista (API completa, UI em React — feature 191)

O portal é um SPA próprio (`frontend/apps/portal`), servido em produção sob `/portal/*` pelo
mesmo serviço estático dos demais bundles (`frontend/server.js`). As rotas Jinja de
`app/talent_portal` continuam registradas em paralelo (strangler-fig, ver §3.16) — a UI React é
o caminho oficial desde a 191.

**Sessão.** Chave própria `session["talent_id"]`, separada do Flask-Login do staff. Os dois
logins fazem `session.clear()`, então as sessões são mutuamente exclusivas: um cookie de talento
não autentica na API de staff e vice-versa (auditado em
`scripts/security/overnight_security_audit.py`).

**RBAC.** "É o dono do recurso" — toda consulta parte do `talent_id` da sessão; nenhum endpoint
aceita um id de talento vindo do cliente. Não há papéis dentro do portal.

**Autenticação e conta**
`POST /api/portal/auth/login`, `/logout` · `GET /api/portal/auth/me` (devolve
`must_change_password`, `terms_accepted`, `terms_accepted_at` — horário de parede de São Paulo em
ISO ingênuo, `null` sem aceite, desde a 311 — e `pending_steps`) ·

> `must_redirect_to_classic` **saiu do payload do login na 206**. Virou sempre `false` na 191
> (troca de senha e aceite de termos passaram a ser telas React, guiadas por `pending_steps`) e
> foi removido junto com `portal_ops.needs_classic_portal_flow`, que já era código morto — o
> talento entra sempre no portal React.

`POST /api/portal/auth/first-access` (senha temporária por e-mail) ·
`POST /api/portal/auth/forgot-password` (silencioso — nunca revela se a conta existe; cobre
também talento sem senha ainda, feature 259 — o link também serve pra definir a primeira) ·
`GET /api/portal/auth/reset-password/<token>` (valida o token) ·
`POST /api/portal/auth/reset-password` · `POST /api/portal/auth/change-password` ·
`POST /api/portal/auth/accept-terms`.

**Agenda, convites e figurino**
`GET /api/portal/agenda` · `POST /api/portal/invites/<role_id>/{accept,reject}` ·
`POST /api/portal/roles/<role_id>/ack-change` ·
`GET /api/portal/events/<event_id>/figurino`.

**Feature 399 — cobranças de material** (`app/api/portal_cobrancas.py`):
`GET /api/portal/cobrancas-de-material` devolve `{items, em_aberto}` só com as cobranças **aprovadas** da pessoa
(em aberto, quitadas e canceladas depois de aprovadas), sem fotos, sem comprovante e sem nomes da equipe;
`POST /api/portal/cobrancas-de-material/<id>/ciente` grava `ciente_em` (idempotente). Cada escalação da agenda e
do histórico ganha `cache_descontado` (o desconto gravado) e `cache_desconto_previsto` (o da vaga ainda "Não
paga"); `cache_recebido` e `cache_a_receber` descontam só o **gravado**.

**Feature 383**: cada escalação ganha `cache_recebido` e `cache_a_receber` (`diferenca_cache_ops.recebido_da_vaga`: o lançado e as diferenças No banco/Pagas contam como recebidos), e os somatórios do histórico somam por eles. Cada escalação de `GET /api/portal/agenda` e de `GET /api/portal/historico` sai do **mesmo**
serializador (`portal_ops._role_summary`) e carrega, desde a feature 302, mais duas chaves:

- **`role_type`** — `"character"` ou `"extra"`. É o **código do modelo**, não o rótulo pronto
  (mesma convenção de `payment_status` e `invite_status`): a tela escolhe entre "Personagem:" e
  "Função:".
- **`before_event`** — o bloco "Antes do evento", ou **`null`** quando não há nada a mostrar.
  Shape: `{makeup: {time, location} | null, departure: {time, location} | null, rehearsals: [{start_at, end_at, location}]}`.
  `makeup`/`departure` só existem quando há **horário** — local sem hora é resíduo do formulário
  interno, que pré-preenche "Local de saída". `makeup.location` sai **traduzido**
  (`"manto"` → `Manto Produções`, `"local"` → `No local do evento`, outro → verbatim, por
  `calendar.event_ops.makeup_location_label`): o código do banco nunca chega ao artista.
  `rehearsals` é **lista sempre** (um evento pode ter mais de um ensaio), ordenada por início, sem
  ensaio cancelado, sem ensaio **já realizado** e **sem a `description` do ensaio** — aquele campo
  guarda endereço, não observação. O bloco vai em `pending_invites` e `upcoming`; no `history` é
  sempre `null`.
- **`em_confirmacao`** (feature 303) — booleano, verdadeiro quando o evento está marcado "Sumiu do
  Google Agenda" e não cancelado, ou (feature 315) tem pedido de cancelamento pendente — dele ou do 1º dia da venda,
  quando o pedido é de "todos os dias" (lote `solicitacoes_da_venda`, uma consulta por lista). Vai o código, nunca o motivo: a tela escreve "Evento em
  confirmação — entre em contato com a produção". Em `pending_invites`, `upcoming` e `history` da
  agenda e em `items` do histórico; opcional no TypeScript, como as duas acima.
- **`cliente`** (correção 327) — o **nome** da cliente, ou `null`. Só vem preenchido em `upcoming`, na escalação de
  **cargo Coordenador** (`role_type="extra"`, nome "Coordenador") com **convite aceito**: convite pendente, convite
  nunca enviado, elenco e outros cargos levam `null`, e `pending_invites`/`history` e o `GET /api/portal/historico`
  também. Nome por `vendas_ops.contratante_name`; dia de venda agrupada sem cliente usa o do principal. Telefone,
  e-mail e documento da cliente nunca vão ao portal. Lote `portal_ops._cliente_para_o_coordenador` (chave por
  escalação, sem N+1); opcional no TypeScript.

> **`history` continua no payload da agenda de propósito**, embora a tela tenha parado de usá-lo na
> 302. `manto-backend` e `manto-frontend` são serviços separados no `render.yaml` e não trocam de
> contêiner juntos: na janela de servidor novo com bundle velho, `agenda.history.map(...)` derruba
> a tela do artista. Remover é tarefa de um ciclo de deploy depois (`docs/05`). Pelo mesmo motivo
> ao contrário, `role_type` e `before_event` nascem **opcionais** no TypeScript.

`GET /api/portal/events/<id>/figurino` **não mudou de payload** na 302 (a tela é que passou a
desenhar `title` e `start_at`, que já vinham). O módulo ganhou a declaração de RBAC no topo, que
era o único dos cinco do portal sem ela.

**Perfil e portfólio**
`GET|PATCH /api/portal/profile` (PATCH parcial: só as chaves enviadas mudam) ·
`POST /api/portal/profile/{photo,document}` ·
`POST /api/portal/profile/media/{photo,link}` · `DELETE /api/portal/profile/media/<media_id>`
(limite de 3 fotos de atuação, links ilimitados).

**Histórico e avaliações**
`GET /api/portal/historico` (lista + somatórios pago/pendente/total) ·
`GET /api/portal/ratings/pending` · `GET|POST /api/portal/events/<event_id>/rate` (nota geral) ·
`POST /api/portal/events/<event_id>/rate/detail` (sub-notas).
Janelas: **7 dias** para avaliar e **30 dias** para editar, contadas do mais recente entre o fim
do evento e `EventRole.assigned_at` (feature 085). Nota abaixo de 4 exige comentário. Toda edição
que muda conteúdo grava a versão anterior em `EventRatingVersion` (feature 181). Evento cancelado
(feature 303): `rateable_event_ids` e `editable_event_ids` de `ratings/pending` nunca o trazem
(`rated_event_ids` não muda), e `GET|POST …/rate` e `POST …/rate/detail` respondem **400** "Este
evento foi cancelado e não recebe avaliação." — depois do 404 de quem não está escalado.

**Núcleo de negócio** (fonte única, reusada pelo Jinja legado): `app/talent_portal/portal_ops.py`
(agenda, convites, figurino, uploads, perfil, portfólio, histórico),
`portal_account_ops.py` (credenciais e termos) e `portal_rating_ops.py` (avaliações).

### 3.16 Rotas Jinja legadas ainda registradas
`app/__init__.py` registra, além de `api_bp`: `auth_bp` (`/auth`), `rh_bp` (`/rh`),
`admin_bp` (`/admin`), `calendar_bp`, `talents_bp`, `financeiro_bp`, `figurino_bp`,
`portal_bp`, `orcamento_bp`, `educamanto_bp`, `gastos_bp`, `revisao_bp`,
`clientes_bp`, `formularios_bp`, `feedback_bp`, `catalogo_bp`. (`cadastro_bp` foi apagado no
hotfix cadastro-raiz — o formulário público é 100% React e só `/api/cadastro/*` fica no Flask.)

Rotas legadas que **ainda têm uso real** (não são só resíduo):
- `GET /figurinos/<id>/print` e `GET /figurinos/print-event/<event_id>` — impressão de ficha.
  Só a **primeira** é linkada pelo React (`FigurinoListPage.tsx`) e, por isso, só ela está no
  proxy de `server.js`; a `print-event` continua sendo link interno de página Jinja.
- `GET /catalogo/midia/campanhas/<path:filename>` — capa das campanhas da Loja de Interações
  Virtuais, **sem login** (feature 224b). Serve só de `virtual_covers`. Existe porque quem abre
  a landing é a família comprando: pela rota geral `/uploads/*` (que é `login_required`) ela
  caía na tela de login do staff e a capa não carregava. Fica sob `/catalogo/midia/` porque esse
  prefixo já é repassado pelo `frontend/server.js` e proxiado pelos três vite configs — e é
  declarada **antes** da rota abaixo, senão o `<path:filename>` dela engoliria o caminho.
- `GET /catalogo/midia/<path:filename>` — serve as fotos do catálogo público **sem login**
  (`Cache-Control: public, max-age=31536000, immutable` desde a 268 — o nome é UUID).
- `GET /catalogo/midia/t/<int:largura>/<filename>` — **variante por largura** da foto do catálogo
  (feature 270), gerada sob demanda pelo motor de `app/catalogo/og_ops.py` (`resolve_variante`) e
  cacheada em `uploads/catalog_thumbs/<largura>/`. Allowlist fechada `LARGURAS_PERMITIDAS =
  (128, 320, 480, 640)`: fora dela, ou arquivo ausente, é 404 **sem gravar nada**. Declarada antes da
  rota acima (o `<path:filename>` engoliria `t/128/x.jpg`). Mesmo `immutable` de 1 ano. Quem pede
  é `assetUrl(path, { largura })`/`assetSrcSet()` do `@manto/api-client` — a regra de "quem tem
  variante" é a mesma nos dois lados (`pastas_da_variante`).
- `GET /uploads/t/<int:largura>/<path:filename>` (`app/__init__.py`, `login_required`) — variante
  de **foto de talento** (270) e de **figurino** (292). A allowlist de subpasta é
  `og_ops.SUBPASTAS_COM_VARIANTE` (`talent_photos`, `figurino_photos`); `talent_docs` fica de fora
  de propósito — miniatura de RG é PII espalhada. Cache em `uploads/talent_thumbs/<largura>/` e
  `uploads/figurino_variantes/<largura>/` (**não** `figurino_thumbs`, que é o legado das
  miniaturas do Drive e candidata a `rm -rf` de limpeza).
  `Cache-Control: private, max-age=31536000, immutable` (**`private`**: a rota exige login, e
  `public` deixaria um cache compartilhado servir a foto a quem não logou). Os originais em
  `/uploads/talent_photos/*` e `/uploads/figurino_photos/*` ganharam o mesmo cabeçalho; o resto de
  `/uploads` segue sem cache longo — lá o arquivo pode ser regravado no mesmo caminho.
  ⚠️ O `immutable` no figurino só é seguro porque a **rotação passou a gravar caminho novo**
  (`figurino_ops.rotate_figurino_photo`): regravar por cima serviria a orientação antiga por um ano.
- `flask warm-thumbnails [--familia catalogo|talento|figurino|todas] [--largura N]` — pré-aquece as
  variantes: catálogo a 128 e capas/personagens a 320/480/640; **talento a 128** (o avatar da
  produção e dos comboboxes — a largura que faltava) e 320/480/640; **figurino** nas quatro.
  Idempotente; rodar depois de cada deploy que mude a receita e depois do `compress-images
  --execute`. `--familia` existe para não competir com o app pela CPU logo após um deploy.
- `flask midia-orfa [--familia …] [--csv] [--rapido]` — inventário que cruza **banco × disco** e
  diz, por arquivo, **por que** a foto não aparece: `sumiu` · `não é imagem` · `formato ilegível` ·
  `URL externa` · `campo vazio`. Roda igual no `manto_local` e no Shell do Render, e é a resposta
  para "isto está consertado em todos os ambientes?".
- `flask fix-heic [--execute]` — converte para JPEG o que já está em disco num formato que o
  navegador não abre (HEIC/HEIF/AVIF/TIFF/BMP, extensão que mente), **atualiza a coluna**, apaga o
  original e invalida as variantes. O `compress-images` **não** resolve isso: ele mantém o formato
  de propósito, e reescrever um `.heic` produz um JPEG dentro de um arquivo `.heic`.
- `flask campanha-fotos [--enviar] [--limite N] [--pausa S] [--id N]` — pede aos talentos o reenvio
  do que se perdeu (293). Dry-run por padrão; dedup no `AuditLog` (`action="campanha_fotos_292"`);
  pula devolução permanente em aberto e entrega essas pessoas como lista de WhatsApp; uma conexão
  SMTP para o lote.
- `flask campanha-prazo-pagamento [--enviar] [--limite N] [--pausa S] [--id N]` — avisa os
  talentos ativos de que o cachê sai em até 3 dias úteis (311). Mesmo molde do `campanha-fotos`
  (dedup em `action="campanha_prazo_pagamento_311"`). Duas versões: quem aceitou o termo recebe a
  data do aceite e o link `/termos`; quem não aceitou recebe o link de criar senha de 7 dias com
  `?destino=/termos` (sem senha, ou só a temporária) ou o `/termos` (com senha própria).
- ⚠️ **`MANTO_SEM_THREADS=1`** na frente de qualquer `flask <comando>` no Shell do Render: sem
  isso, `create_app()` sobe o auto-import de talentos (que **escreve no banco** a partir da
  planilha), o sync da agenda e o backup para o Drive.
- `GET /portal/photo/<path:filename>` — foto de figurino que `GET /api/portal/events/<id>/figurino`
  devolve para o portal React; é rota Jinja, mas checa a mesma sessão de talento **e**, desde a
  feature 216, só serve as subpastas de `PORTAL_PHOTO_SUBFOLDERS` (`app/talent_portal/routes.py:41`).
  Ver §4.3 → *RBAC de arquivo*.
- Todo o resto do `app/talent_portal` — Portal do Artista Jinja. ⚠️ Das 21 rotas do `portal_bp`,
  **só `/portal/photo` é alcançável pelo proxy de produção** (`frontend/server.js:175-187`); as
  outras 20 seguem registradas e continuam acessíveis batendo direto no host do Flask, com validação
  mais fraca que a da API. Ver `docs/05_DIVIDA_TECNICA.md` §9.3.

**A `home()` Jinja saiu (feature 206).** A rota `/` do Flask não renderiza mais `home.html`:
devolve **301 para `PLATFORM_BASE_URL`** (`app/config.py`), para capturar acesso residual direto
ao serviço do backend. Quem serve `/` é o `frontend/server.js`. O `dashboard_service.py` continua
sendo fonte única — agora com um consumidor só, `/api/dashboard`.

> ⚠️ **Blocos de tarefa que existiam só na home Jinja não têm equivalente em `/api/dashboard`**:
> reembolsos pendentes, ensaios pendentes/agendados/órfãos, presença pendente, notas fiscais a
> emitir, eventos sem cliente e pré-contratos sem cliente / que precisam de
> revisão. O template `app/templates/home.html` ficou órfão. Reconstruí-los no React é trabalho
> em aberto, não coberto pela 206. (Os eventos sem valor voltaram na feature 299, no painel "Sem
> valor"; o ensaio voltou na 206.)

---

## 4. Estrutura de Permissões e RBAC

### 4.1 Papéis (`app/constants.py` → `RoleName`)

| Papel | Escopo |
|---|---|
| `SUPERADMIN` | Acesso total; `has_permission()` sempre `True`; único que administra catálogo, configurações, logs, desempenho, sincronização e preços |
| `COMERCIAL` | Vendas: criar/editar evento, clientes, pipeline, comissões (só as próprias), orçamento, formulários, catálogo público |
| `FINANCEIRO` | Painel financeiro, pagamentos, gastos recorrentes, comissões (visão gerencial e liquidação), usuários |
| `CASTING` | Banco de Talentos (aprovar/rejeitar/editar), escalação de elenco, avaliações de casting |
| `FIGURINO` | Fichas de figurino (CRUD, fotos, vínculo com Personagem do catálogo) |
| `ENSAIO` | Agenda + EducaManto (leitura/uso) + **bloco de ensaio do evento** (`show_ensaio`, `app/api/agenda_read.py:141`), **painel próprio no dashboard** (`app/api/dashboard_service.py:451`) e **materiais de ensaio** (`_CAN_ENSAIO_MATERIAL`, `app/calendar/routes.py:3627`) — feature 208 |
| `MARKETING` | Cria espaços de revisão de mídia e opera o **módulo de Marketing** (feature 204): painel de postagens e metas de frequência, com leitura dos Temas ativos do catálogo (via `/api/marketing/opcoes`, sem acesso à gestão do catálogo) |
| `ARTISTA_3D` | Gestão total do módulo 3D (Acervo + Fila + presentes do evento) e **leitura** dos eventos — precisa do elenco e do formulário de pré-contrato para saber o que imprimir |
| `REVENDEDOR_EDUCAMANTO` | Perfil restrito: **só** Agenda (visualização) + EducaManto |

**Guard do perfil restrito (`_revendedor_guard`, feature 078 · corrigido na 214).** Roda em
`before_request` e vale só para quem tem **apenas** esse papel (multi-perfil não é restrito). Duas
respostas diferentes por superfície:
- **`/api/*`** → passa nos prefixos `/api/auth`, `/api/agenda`, `/api/events`, `/api/educamanto`
  (o espelho exato das páginas permitidas) e, desde a 395, `/api/busca` (que para ele só devolve
  eventos); fora deles devolve **403 JSON**. Nunca redirect: um
  302 para HTML chega no `apiFetch` como 200 + `index.html` e explode no `JSON.parse` — foi o que
  derrubou o app inteiro para esse perfil depois da migração 206.
- **demais caminhos** → allowlist de páginas (`/agenda`, `/events/`, `/educamanto`, `/auth`,
  `/uploads`, `/static`, `/health`), com `redirect("/agenda")` no resto.

Regra especial: o **responsável EducaManto** (`SiteSetting.educamanto_seller_id`) ganha acesso de
leitura a Vendas/Comissões mesmo sem papel Financeiro — mas continua tratado como **vendedor
comum** na tela de comissões (só vê as próprias, sem ações de pagamento).

### 4.2 "Ver como" (impersonação)
`IMPERSONABLE_ROLES = [CASTING, FIGURINO, COMERCIAL, FINANCEIRO, ENSAIO]`. Só um **superadmin
real** pode ativar. Com impersonação ativa, o usuário conta **apenas** com o papel simulado
(`effectiveRoles()` no frontend; `session["impersonate_role"]` no backend).

### 4.3 Como o RBAC é implementado

> **Regra de arquitetura**: em endpoint de API o RBAC é uma **função chamada no início da view**,
> nunca um decorator Flask. Os decorators legados (`@require_superadmin` etc.) dependem de sessão
> de página; a API reimplementa o mesmo check e valida por **paridade de comportamento**.

Gates por módulo (todos em `app/api/`):

| Gate | Onde | Papéis aceitos |
|---|---|---|
| `_require_superadmin()` | `admin_catalogo_*` (desde a 360, também `admin_catalogo_conferencia_*`, que importam o gate de `admin_catalogo_read`), `admin_config_*`, `orcamento_read` (`GET /orcamento/settings`), `orcamento_write` (`POST /orcamento/settings` — desde a 307 com o bloco `datas_especiais`, desde a 309 com `produtos`/`produtos_estimativa`, desde a 382 com `cartao` —, `POST`/`DELETE /orcamento/settings/especiais*`) | `SUPERADMIN` |
| `_pode_cotar()` (feature 382) | `cartao_read` (`GET /cartao/cotacao`) | `COMERCIAL`, `FINANCEIRO`, `SUPERADMIN` — papel real; não reusa o `_require_vendas` do orçamento porque o Financeiro também cota na página do evento |
| `_require_users_access()` | `admin_users_*` | `SUPERADMIN`, `FINANCEIRO` |
| `acesso.ler_leitor()` + `Fonte.pode(leitor)` (feature 395) | `busca_read`: `GET /api/busca` | qualquer logado, **papel efetivo** (segue o "Ver como"), nunca 403. Por tipo: **eventos** todos (nome e telefone da cliente só pesquisáveis e mostrados a `COMERCIAL`, `FINANCEIRO`, `SUPERADMIN`); **talentos**, **figurinos** e **pedidos de figurino** todo papel interno (não o revendedor-só; CPF do talento só pesquisável por `CASTING`, `SUPERADMIN`); **clientes** e **pré-contratos** `COMERCIAL`, `FINANCEIRO`, `SUPERADMIN`; **orçamentos** `COMERCIAL`, `SUPERADMIN`; **conversas** `COMERCIAL`, `SUPERADMIN` com canal ligado; **fornecedores** `FINANCEIRO`, `SUPERADMIN`; **usuários** `SUPERADMIN`, `FINANCEIRO`; **temas** `SUPERADMIN`. A matriz é provada linha a linha pelo `verify_395` (cenário 7) |
| `_tem_papel(*_PODEM_CALCULAR)` (feature 374) | `hora_extra_read`: `POST /api/events/<id>/hora-extra/calcular` | `CASTING`, `COMERCIAL`, `FINANCEIRO`, `SUPERADMIN` (papel real) → 403 nos demais. O que cada um recebe segue `_role_flags` e o "Ver como": sem `show_comercial` a resposta não tem valor de função nem o bloco `cliente` |
| `_tem_papel(*_PODEM_CONFIRMAR_ELENCO)` (feature 374) | `hora_extra_write`: `POST /api/events/<id>/hora-extra/elenco-confirmado` | `CASTING`, `SUPERADMIN` (papel real) |
| `_tem_papel(*_PODEM_APLICAR)` (feature 374) | `hora_extra_write`: `POST /api/events/<id>/hora-extra/aplicar`, `POST /api/horas-extras/<id>/descartar` e `/desfazer` | `COMERCIAL`, `SUPERADMIN` (papel real). O Casting calcula e confirma o elenco, mas não aplica: 403 |
| `_tem_papel(SUPERADMIN)` (feature 374) | `hora_extra_read`: `POST /api/orcamento/hora-extra/previa` | `SUPERADMIN` |
| `_require_rh()` → `app/rh/acesso.pode_gerir_rh(user)` (feature 363) | `rh_read`, `rh_write` (as 23 rotas `/api/rh/*`; 24 com o `PUT /api/rh/regras-do-ponto` da 376); também o item "RH" do menu (`pode_gerir_rh` em `/api/auth/me`) e o arquivo do atestado | `SUPERADMIN` pelo **papel real** (`user.roles`): o "Ver como" não abre nem fecha o RH. Os demais → 403. Substitui o `has_permission("rh.view")`, que nunca foi semeado |
| `_require_ponto()` → `app/rh/acesso.bate_ponto(user)` (feature 363) | `ponto_read`, `ponto_write` (as 10 rotas `/api/ponto/*`; 11 com o `PUT /api/ponto/lembretes` da 376) | qualquer usuário com acesso e **jornada vigente hoje**, sempre sobre os próprios dados: a pessoa vem da sessão (`current_user`), nunca de id do cliente, e o "Ver como" não muda de quem é o ponto. Sem jornada → 403; pedido ou ausência de outra pessoa → 404 |
| `_require_ponto()` (feature 376) | `POST /api/ponto/marcacoes` (aceita `justificativa`; recusa `justificativa_obrigatoria`), `GET /api/ponto/meu` (`lembretes`, `justificativa`, `almoco_descontado_min`) e o novo `PUT /api/ponto/lembretes` | o gate de sempre: jornada vigente, sobre si. O motivo de uma batida só sai para a própria pessoa e para o RH |
| `_require_rh()` (feature 376) | o novo `PUT /api/rh/regras-do-ponto`; `GET /api/rh/dashboard` (`regras`), `GET /api/rh/pendencias` e `GET /api/rh/pessoas/<id>/ponto` (pendência `fora_do_horario`, motivo e almoço descontado) | `SUPERADMIN` pelo papel real, como as demais rotas do RH; os demais → 403 |
| `_require_vendas()` / `_require_financeiro()` / `_require_superadmin()` de `pix_read` (feature 318) | `pix_read`, `pix_write` | fila, saúde e respostas ao "É esta?": `COMERCIAL`, `FINANCEIRO`, `SUPERADMIN` (repasse da InfinitePay: `ve_repasse()` = `FINANCEIRO`, `SUPERADMIN`); resumo por conta e Desfazer: `FINANCEIRO`, `SUPERADMIN`; config: `SUPERADMIN` — sempre pelo papel real |
| `_can_create_event()` / `_can_edit_event()` | `agenda_write` (delegam para `_CAN_CREATE`/`_CAN_EDIT_EVENT` de `app/calendar/routes.py`); desde a **382**, `link_cartao_write` importa `_can_edit_event` para gerar e cancelar link de cartão; desde a **392**, `agenda_aviso_grupo` (`GET`/`POST /api/events/<id>/aviso-grupo`) | `COMERCIAL`, `SUPERADMIN` (criar); `_CAN_EDIT_EVENT` (editar) |
| `_can_delete()` | `agenda_write` (delega para `_CAN_DELETE`): excluir, cancelar (e o `GET …/impacto-exclusao` com a prévia `?devolucao=`), recusar solicitação e — feature 303 — `POST /api/events/<id>/devolver-ao-google`, sempre depois do 404. Os dois endpoints da 306, `PATCH /api/events/<id>/devolucao` e `POST /api/events/<id>/multas`, usam a mesma régua por `cancel_ops.pode_editar_venda_do_cancelado` (linha abaixo) | `SUPERADMIN` (papel real; desde a 224 o Comercial só **solicita**) |
| `cancel_ops.pode_editar_venda_do_cancelado(user)` — **a regra única do cancelado** (feature 306) | gate de `PATCH /api/events/<id>/devolucao` e `POST /api/events/<id>/multas`, depois do 404 (os demais → 403); nas portas de dinheiro do evento, a recusa **depois** do gate de hoje — quem passa nele e não passa na regra leva **409 `codigo: "cancelado"`** (`EventoCanceladoError`), em geral por `cancel_ops.recusar_se_cancelado`, que trava o evento e relê antes de decidir. Porta a porta em "RBAC do evento cancelado", abaixo | `SUPERADMIN` pelo **papel real** (`user.roles`; o "Ver como" não conta) — a régua de `_can_delete()` e `_is_superadmin()` |
| `cancel_ops.pode_editar_motivo_do_cancelado(user)` (feature 306b) | gate de `PATCH /api/events/<id>/motivo-cancelamento`, depois do 404 (os demais → 403): só o **texto** do motivo; o dinheiro do cancelado segue com a regra acima. A flag `can_edit_motivo_cancelado` do detalhe segue o "Ver como" | `SUPERADMIN` ou `COMERCIAL` pelo **papel real** |
| `_ve_faixa_sumidos()` | `agenda.py`, `GET /api/events/sumidos-google` (feature 303) | `SUPERADMIN` ou `COMERCIAL` pelo **papel efetivo** (respeita o "Ver como"); os demais recebem **200** com `pode_ver: false` e a lista vazia — nunca 403 |
| — (sem gate de papel) | `POST /api/events/<id>/sync` | qualquer usuário interno logado, como sempre; desde a 303 ele confere o evento no Google antes de mexer e pode **retirar a marca** "Sumiu do Google Agenda" de um evento que voltou |
| `_can_casting()` | `agenda_write` (remover cargo) | `CASTING`, `SUPERADMIN` |
| — (sem gate de papel; escopo por dono) | `notificacoes_write`: `POST /api/notificacoes/<id>/ciente` (feature 339) | qualquer usuário interno logado, só na **própria** linha; id alheio, inexistente ou de `kind` sem faixa (`KINDS_COM_CIENTE`) → **404**. Desde a 339, `POST /api/events/<id>/roles` e `DELETE /api/roles/<id>` (gates de hoje) ajustam o título e devolvem `warnings`; `POST /api/roles/<id>/assign` grava o teto autorizado só para `SUPERADMIN`; `PATCH /api/events/<id>`, `/basico` e `/orcamento` (gates de hoje) recalculam teto e emitem os avisos |
| `_can_manage_sale()` | `agenda_write` (nota fiscal; `PUT /api/events/<id>/acrescimos` e `/parcelas` — na 305 o PUT de acréscimos passa a recusar BV sem quem recebe/PIX e a sincronizar a comissão) | `COMERCIAL`, `FINANCEIRO`, `SUPERADMIN` |
| `_can_manage_sale()` | `PATCH /api/events/<id>/orcamento` (feature 273; na 299 o valor simbólico passou a contar como "sem venda") | `COMERCIAL`, `FINANCEIRO`, `SUPERADMIN`. **Autoria (feature 301)**: *vincular* em evento sem orçamento é livre para quem tem o módulo de Orçamento (COMERCIAL/SUPERADMIN) — FINANCEIRO passa neste gate mas leva **404** ao apontar orçamento que não é dele; *trocar, desvincular ou re-aplicar* sobre vínculo de outra pessoa → **409 `orcamento_de_outro`**, nomeando o autor. Os três verbos: `aplicar` escreve `sale_date`, que decide o mês da comissão |
| superadmin **real** sem "Ver como" (`is_superadmin` do `dashboard_service`) | `GET /api/dashboard` — bloco `notas_a_emitir` (feature 323; os outros papéis recebem `null`). Inserir o PDF pelo painel usa `PATCH /api/events/<id>/invoices/<id>` (`_can_manage_sale`, sem mudança) | `SUPERADMIN` |
| `show_comercial` (papel efetivo, respeita "Ver como") | `GET /api/dashboard` — blocos `comercial` e `formularios` (feature 299: o conteúdo mudou, o gate não); o detalhe do evento usa o mesmo corte para `cobranca`/`venda`/`pagamentos`. **Feature 301**: passado este gate, `venda.orcamento` e `orcamento_history_id` saem para quem tem o **módulo de Orçamento** (COMERCIAL ou SUPERADMIN), sem checagem de dono; FINANCEIRO passa no gate mas fica só com `tem_orcamento`. A chave `pode_gerir`, essa sim, depende da autoria do orçamento vinculado | `COMERCIAL`, `FINANCEIRO`, `SUPERADMIN` |
| `_can_confirm()` | `agenda_write` | `COMERCIAL`, `SUPERADMIN` |
| `_require_cobrar()` (feature 317) | `contratos_write`: cobrar, ligar, desligar e descartar contrato da ClickSign; no detalhe, `contrato.pode_cobrar`/`pode_conferir` seguem `can_confirm` (zerado no cancelado) e, na Home, `contratos.pode_cobrar` o papel efetivo | `COMERCIAL`, `SUPERADMIN` (papel real) — FINANCEIRO leva **403** (vê a situação, não age: decisão do dono) |
| papéis de `show_comercial` (feature 317) | `contratos_read`: `GET /api/contratos/a-conferir`; o bloco `contrato` do detalhe e `comercial.contratos` da Home vêm no mesmo `show_comercial` | `COMERCIAL`, `FINANCEIRO`, `SUPERADMIN` — CASTING e os demais: 403 / sem a chave |
| HMAC do aviso (sem papel) | `POST /api/webhooks/clicksign` | público; vale só com `Content-Hmac` correto (404 nos demais) |
| assinatura / token da Meta (sem papel) (feature 325) | `GET`/`POST /api/webhooks/whatsapp` | público; o GET vale só com `hub.verify_token` correto e o POST só com `X-Hub-Signature-256` correto; desligado → 404 |
| `pode_conversas()` (`app/conversas/acesso.py`, papel **real**) (feature 325) | `conversas_read` (lista, conversa, modelos) e `conversas_write` (mensagens, modelo, lida) | `COMERCIAL`, `SUPERADMIN` → 403 nos demais |
| `pode_conversas()` (feature 325) | `GET /api/conversas/midia/<id>` | `COMERCIAL`, `SUPERADMIN` → **404** nos demais (não confirma existência) |
| assinatura do app Meta (sem papel) (feature 330) | `GET`/`POST /api/webhooks/instagram` | público; o GET vale só com o `WHATSAPP_VERIFY_TOKEN` e o POST só com o `X-Hub-Signature-256` do `WHATSAPP_APP_SECRET`; Instagram desligado → 404 |
| `pode_conversas()` (feature 335) | `conversas_funil` (`GET /api/conversas/funil`, `GET /api/conversas/funil/parados`) | `COMERCIAL`, `SUPERADMIN` (papel real) → 403 nos demais |
| `pode_conversas()` (feature 349) | `conversas_venda` (`GET /api/conversas/<id>/venda`, `POST`/`DELETE …/perdida`, `POST …/qualificacao`, `POST`/`DELETE …/lembrete`); `recorte`/`dias` e `venda` em `GET /api/conversas`; campos novos do funil | `COMERCIAL`, `SUPERADMIN` (papel real) → 403 nos demais |
| `_can_create_event()` (feature 349) | `conversa_id` em `POST /api/events` | o gate de sempre (`COMERCIAL`, `SUPERADMIN`); a conversa só precisa existir (400 `fields.conversa_id`, pela validação da 348) |
| `_require_vendas()` (feature 335) | `clientes_read` (`GET /api/clientes/<id>/linha-do-tempo`) | `COMERCIAL`, `FINANCEIRO`, `SUPERADMIN`; os links de conversa e de orçamento só para `COMERCIAL`/`SUPERADMIN` (papel real) |
| `pode_conversas()` / `_require_vendas()` / `require_marketing_access` (feature 334) | `conversas_read` (`anuncio` em `GET /api/conversas/<id>`), `clientes_read` (`origem` em `GET /api/clientes/<id>`), `marketing_read` (`returns` em `GET /api/marketing/desempenho`) | os gates de antes, sem mudança: campos novos em endpoints que já existiam |
| `_negado()` de `clientes_base_write` (feature 350) | `POST`/`DELETE /api/clientes/<id>/consentimentos/novidades`, `POST /api/clientes/<id>/criancas`, `DELETE /api/clientes/<id>/criancas/<cid>`, `PATCH /api/clientes/<id>/indicacao`, `POST /api/parceiros`, `PATCH /api/parceiros/<id>`, `POST /api/events/<id>/pos-evento` | `COMERCIAL`, `SUPERADMIN` (papel real) → 403 nos demais, o Financeiro inclusive |
| `_negado(_EQUIPE_COMERCIAL)` de `clientes_base_read` (feature 350) | `GET /api/clientes/aniversarios`, `GET /api/pos-evento`, `GET /api/events/<id>/pos-evento` | `COMERCIAL`, `SUPERADMIN` → 403 (dado de criança: minimização, LGPD art. 14) |
| `_negado(_LEITORES_DE_PARCEIRO)` de `clientes_base_read` (feature 350) | `GET /api/parceiros` | `COMERCIAL`, `FINANCEIRO`, `SUPERADMIN`; `flags.pode_editar` só para Comercial/Superadmin |
| `_require_vendas()` + `_pode_editar_base()` (feature 350) | `GET /api/clientes/<id>`: a chave `consentimentos.criancas` só sai para `COMERCIAL`/`SUPERADMIN` (ausente para o Financeiro); `flags.pode_editar_base` idem | gate de hoje (`COMERCIAL`, `FINANCEIRO`, `SUPERADMIN`) |
| token do evento + `10 per hour` (feature 350) | `POST /api/avaliar/<token>/consentimento` | público, como a avaliação; grava só na ficha contratante do evento (sem ficha → 409 `sem_ficha`) |
| `pode_conversas()` + aceite (feature 350) | `POST /api/conversas/<id>/modelo` | gate de hoje; modelo `MARKETING` sem aceite na ficha → **409 `sem_aceite`** (o papel passa, o consentimento recusa) |
| `pode_conversas()` (feature 333) | `conversas_costura` (`POST /api/conversas/<id>/orcamento`, `POST`/`DELETE /api/conversas/<id>/ficha`, `GET /api/conversas/<id>/formularios`) | `COMERCIAL`, `SUPERADMIN` (papel real) → 403 nos demais; o orçamento de qualquer colega pode ser mandado (o histórico é do time, 301), e o registro guarda quem mandou |
| `pode_conversas()` (feature 332) | `push` (`GET /api/push/chave`, `POST`/`DELETE /api/push/aparelhos`) | `COMERCIAL`, `SUPERADMIN` (papel real) → 403 nos demais; no envio, só os aparelhos de quem ainda é da equipe (`e_da_equipe`). **Desde a 376, ver a linha abaixo** |
| `_negado()` de `push` = `pode_conversas(user) or bate_ponto(user)` (feature 376) | `GET /api/push/chave`, `POST`/`DELETE /api/push/aparelhos` | `COMERCIAL`, `SUPERADMIN` (papel real) **ou** quem tem jornada vigente → 403 nos demais. No envio o filtro é pelo público do aviso: aviso de conversa só para quem é da equipe de atendimento (um aparelho do Figurino nunca recebe), lembrete do ponto para a pessoa ativa e com acesso ([decisão](decisoes/2026-12-07-aviso-no-celular-tem-publico.md)) |
| `pode_conversas()` (feature 328) | `conversas_read` (`GET /api/conversas/equipe`) e `conversas_equipe_write` (responsável, notas, respostas rápidas) | `COMERCIAL`, `SUPERADMIN` → 403 nos demais; o destino da transferência também precisa ser ativo, com acesso e um desses papéis (422) |
| `_is_superadmin()` | dispensar/restaurar cargo, excluir ficha | `SUPERADMIN` |
| `_can_edit_figurino()` | `figurino_write` | `FIGURINO`, `SUPERADMIN` |
| `_can_edit_talent()` | `talents_read/write` | `CASTING`, `SUPERADMIN` |
| `_can_view_vendas(settings)` | `financeiro_read` | `COMERCIAL`, `FINANCEIRO`, `SUPERADMIN` **ou** responsável EducaManto |
| `_require_financeiro()` | `financeiro_write`, `gastos_*` | `FINANCEIRO`, `SUPERADMIN` |
| `_has_role(SUPERADMIN)` (feature 368) | `financeiro_write`: `POST /api/financeiro/alteracoes-de-cache/<id>/conferido` | só `SUPERADMIN` — o Financeiro vê as alterações na Planilha mas não confere (decisão do dono, 01/12/2026) |
| `_has_role(SUPERADMIN)` (feature 383) | `financeiro_write`: `POST /api/financeiro/diferencas-de-cache/<id>/aprovar` | só `SUPERADMIN` — o Financeiro vê a diferença aguardando mas não aprova (regra do dono, 09/12/2026) |
| leitura e escrita de valores fechados (feature 401) | `valores_fechados`: `/api/financeiro/valores-fechados*` | ler: `CASTING`, `FINANCEIRO`, `SUPERADMIN`; escrever: só `SUPERADMIN`, pelo papel **real** |
| `exigir_equipe()` (feature 399) | `cobrancas_material_read` e `_write`: lista, detalhe, busca de pessoa, registrar, alterar, excluir e fotos de `/api/cobrancas-de-material` | `FIGURINO`, `CASTING`, `FINANCEIRO`, `SUPERADMIN`; dentro disso o núcleo decide por situação e autoria (`pode_alterar`, `pode_excluir`). Os lançamentos (`lancamentos`) só saem para `FINANCEIRO`/`SUPERADMIN` |
| `_exigir(SUPERADMIN)` (feature 399) | `cobrancas_material_write`: `POST …/<id>/aprovar` e `POST …/<id>/cancelar` | só `SUPERADMIN` (regra do dono, 21/12/2026: a equipe registra, o Superadmin aprova). As rotas leem o papel **real**: o "Ver como" muda o menu, não libera nem tira a aprovação |
| `_exigir(FINANCEIRO, SUPERADMIN)` (feature 399) | `cobrancas_material_write`: `POST …/<id>/pagamentos` e `DELETE …/pagamentos/<pid>` | `FINANCEIRO`, `SUPERADMIN` |
| dono do recurso (feature 399) | `portal_cobrancas`: `GET /api/portal/cobrancas-de-material`, `POST …/<id>/ciente` | o talento da sessão; cobrança de outra pessoa devolve 404 |
| `_require_financeiro()` (feature 352) | `gastos_write`: `POST /api/gastos/fornecedores`, `PATCH /api/gastos/fornecedores/<id>`, `POST /api/gastos/fornecedores/<id>/juntar` | `FINANCEIRO`, `SUPERADMIN` (papel real) → 403 nos demais; quem lança gasto cadastra pelo próprio `POST /api/gastos` |
| — (sem gate de papel; escopo pelo papel) (feature 352) | `gastos_read`: `GET /api/gastos/fornecedores` | qualquer usuário interno logado (é quem lança gasto) vê os ativos; `FINANCEIRO`/`SUPERADMIN` (papel real) também os arquivados e os totais |
| `_require_vendas()` | `clientes_read.py:24`, `clientes_write.py:25`, `formularios_admin_read.py:34` (importado por `formularios_admin_write`) | `COMERCIAL`, `FINANCEIRO`, `SUPERADMIN` |
| `_require_vendas()` — endpoints da 298 | `formularios_admin_write`: `…/encerrar`, `…/reabrir`, `…/manter-entre-repetidos`, `…/sugestao/<id>/confirmar`, `…/sugestao/<id>/descartar`, `…/usar-cliente-do-evento` | `COMERCIAL`, `FINANCEIRO`, `SUPERADMIN` (papel real — o "Ver como" não se aplica, dívida §3.5) |
| `_pode_criar_evento()` | `formularios_admin_read`: `GET …/para-evento` e a flag do detalhe (delega para `_CAN_CREATE`, sem repetir a lista) | `COMERCIAL`, `SUPERADMIN` — FINANCEIRO leva 403 |
| `_require_vendas()` ⚠️ **homônimo, regra diferente** | `orcamento_read.py` (importado por `orcamento_write.py`) | `COMERCIAL`, `SUPERADMIN` — **FINANCEIRO leva 403**. Gate de **módulo**: passado ele, **não há** checagem de dono (feature 301) — exceto no `DELETE .../historico/<id>`, por `_get_entry_para_excluir` (autor ou SUPERADMIN). A regra de escopo está em §3.13. A 313 não muda gate: o desconto vive no mesmo `POST /calcular` (Financeiro, Casting e Revendedor continuam 403 — `verify_313` cenário 15) |
| `_has_role(COMERCIAL, FIGURINO, SUPERADMIN)` | `catalogo_read.api_catalogo_elenco_busca` | busca visual de elenco / vínculo de ficha |
| `_require_use()` / `_require_manage()` | `educamanto_*` | uso: `COMERCIAL`, `SUPERADMIN`, `ENSAIO`, `REVENDEDOR_EDUCAMANTO`; gestão: `COMERCIAL`, `SUPERADMIN` |
| `require_3d_access()` | `impressoes3d_read/write` | `ARTISTA_3D`, `SUPERADMIN` |
| `require_nfc_access()` (389) | `nfc_read/write` — todos os `/api/3d/nfc*`; `GET /api/3d/acervo` aceita este ou o de cima | `ARTISTA_3D`, `MARKETING`, `SUPERADMIN` |
| `require_marketing_access()` | `marketing_read/write` | `MARKETING`, `SUPERADMIN` |
| `require_marketing_access()` + `eh_superadmin()` (345) | `marketing_comando_read/write` | `MARKETING`, `SUPERADMIN`; tetos, decidir proposta e liberar licenciado: só `SUPERADMIN` (o "Ver como" não conta) |
| `require_marketing_access()` + `eh_superadmin()` (351) | `GET /api/marketing/atribuicao`, `GET\|PATCH /api/marketing/calendario`, `PATCH /api/marketing/frentes` (`metas`, `verbas`) | `MARKETING`, `SUPERADMIN`; valor de cada venda atribuída, calendário, meta e verba: só `SUPERADMIN` real (403) |
| `require_virtuais_access()` | `virtuais_read/write`: campanhas, horários, devoluções e, desde a 310, `GET /api/virtuais/pagamentos-a-conferir`, `PATCH /api/virtuais/pagamentos-a-conferir/<tipo>/<id>` e `POST /api/virtuais/pedidos/<id>/cancelar` (a ação mora na Fila de Produção, mas o gate é o das devoluções); desde a 344, `GET /api/virtuais/campanhas/<id>/funil`; desde a 341c, `PATCH /api/virtuais/horarios/<id>` | `COMERCIAL`, `SUPERADMIN` |
| `require_producao_access()` | `virtuais_read/write`: Fila de Produção de Mídia (`/api/virtuais/producao*`) | `COMERCIAL`, `CASTING`, `SUPERADMIN` |
| — (público, por token) | `POST /api/virtuais/pedidos/<token>/retorno` (310): token não adivinhável, `order_nsu` precisa conferir, `20 per minute`; `POST /api/virtuais/pedidos/<token>/abandonar` (310): token + `client_token` da aba que criou a reserva, `20 per minute`, 409 havendo sinal de pagamento; o `429` do mesmo telefone só devolve `existing_order_token` para a mesma origem (aparelho e rede); `POST /api/webhooks/infinitepay/<token>`: segredo no path (atual ou anterior por 24 h), `60 per minute`; a mesma rota no serviço `manto-avisos` (340), com a mesma regra de segredo e 60/min por IP, e `GET /health`, `/health/banco` ali, públicos e sem dado. `PATCH /api/admin/settings` com o interruptor e o segredo segue em `_require_superadmin()` (desde a 344 também o `meta_pixel_id`); `POST /api/virtuais/campanhas/<slug>/visita` (344): anônimo, só campanha publicada, `30 per minute`, sem IP gravado; `GET /api/virtuais/rastreamento` (344): público, só o ID do pixel; `POST /api/origem/codigo` (348): anônimo, `20 per hour`, só marcadores da URL, caminho e host de procedência (sem IP nem dado pessoal) | — |
| `_CAN_ENSAIO` (`app/calendar/routes.py:50`) | criar/editar/excluir ensaio | `ENSAIO`, `CASTING`, `SUPERADMIN` |
| `_CAN_ENSAIO_MATERIAL` (`app/calendar/routes.py:3627`) | materiais de ensaio | `ENSAIO`, `CASTING`, `SUPERADMIN` |
| `portal_api_login_required` ⚠️ **exceção declarada à regra do decorator** | todos os `app/api/portal_*.py` | **nenhum papel** — o Portal do Artista não tem papéis. O modelo é "é o dono do recurso": o decorator só confere a sessão de talento (401 sem ela), e cada consulta parte do `talent_id` da sessão, nunca de um id vindo do cliente. Cada módulo declara isso no topo; `portal_figurino.py` era o único dos cinco sem a declaração e a ganhou na **302**. Onde o recurso é de outra pessoa, o portal recusa — a ficha de figurino de evento em que o talento não está escalado devolve **403**, e não o 404 que o Princípio XIII pediria (decisão registrada na 302, `docs/05`) |

> **Terceiro padrão (feature 272): RBAC na emissão, escopo por dono na leitura.** `/api/notificacoes*`
> não tem gate de papel: quem podia agir no fato foi decidido quando ele aconteceu
> (`notificacoes_ops.DESTINATARIOS_POR_KIND`), e cada um lê só a própria caixa (`user_id ==
> current_user.id`, 404 para id alheio). Não é "ausência de chave" nem `flags.<nome>` — ver §3.13.5.
>
> ⚠️ Estes gates **não cobrem tudo**: 83 das 288 rotas de `app/api/` não têm gate de papel além de
> `api_login_required` (a maioria por design — leitura aberta a staff autenticado, ou RBAC por posse
> do recurso). A intenção está declarada na **docstring de topo do módulo**, não na view. E o nome do
> gate pode mentir: veja as duas linhas de `_require_vendas` acima.

#### RBAC do evento cancelado (feature 306)

Nenhum papel novo. Cada porta mantém o gate de hoje e a ordem de hoje (401 → 404 → 403); a regra
única do cancelado (`pode_editar_venda_do_cancelado`, na tabela acima; a regra em `docs/00` §4)
entra **depois** do gate. Onde a porta não recongela o cancelado, o 409 `cancelado` vale **para
todos os papéis, o Superadmin inclusive**. Toda recusa sai pelo envelope de `json_error` com
`codigo` e os extras do caso (`fields`, `dias`, `max_devolucao`, `piso`, `teto`, `pago`,
`devolvido`, `atual`, `event_id`, `novo_principal`, `venda_do_grupo`); a tela lê pela união
`CodigoRecusaCancelamento` (`lib/eventOps.ts`). Deadlock (40P01) nas portas que travam o grupo vira
rollback e 409 `tente_de_novo` (`cancel_ops.traduzir_erro_de_banco`).

| Porta | Gate (papéis) | No cancelado e 409 novos |
|---|---|---|
| `POST /api/events/<id>/cancelar` | `_can_delete()`: `SUPERADMIN` real, depois do 404 | Trava o grupo → `ja_cancelado` → `ensaio` → 400 `alcance` → `sem_outro_dia_vivo` → `grupo_mudou` → `cache_pago` (`dias`) → `devolucao_pendente` (`dias`) → 400 com todos os `fields` → `max_devolucao_mudou` (`max_devolucao`). O `UNIQUE(event_id)` que estoura vira `ja_cancelado`. Sai a 409 de líder de grupo, e o marcado deixa de ser recusado |
| `GET /api/events/<id>/impacto-exclusao` | `_can_delete()`, sem mudança | Sem trava. Na prévia (`?devolucao=`): 400 `fields.devolucao` ou `fields.venda_nova`; evento já cancelado → `ja_cancelado` |
| `PATCH /api/events/<id>/devolucao` **(novo)** | `pode_editar_venda_do_cancelado`: `SUPERADMIN` real, depois do 404 | 400 `devolucao_total` (falta ou não é número), antes da trava → trava → `nao_cancelado` → `regime_sem_retido` (`satelite`, `virtual`) → 400 com os `fields` → `abaixo_do_piso` (`piso`) → `acima_do_teto` (`teto`, só no `dia`) |
| `POST /api/events/<id>/multas` **(novo)** | `pode_editar_venda_do_cancelado`: `SUPERADMIN` real, depois do 404 | Trava → `nao_cancelado` → 400 `fields.multas` ou `fields.multa_<elenco_id>` |
| `GET /api/events/cancelamentos` | `_can_read_cancelamentos()` (feature 312: `SUPERADMIN` ou `FINANCEIRO`, papel real) | Só contrato: `resumo` em cada cancelado, com o PIX só para `show_financeiro`; filtros da 312 abaixo; feature 315: cada pendente com `alcance`, `devolucao` e `venda_nova`, com o corte do detalhe |
| `POST /api/events/<id>/pedido-cancelamento` (e o alias `…/solicitar-exclusao`) **(315)** | `_can_request_delete()`: `COMERCIAL` ou `SUPERADMIN` real, depois do 404 | `cancelado` (trava da 312) → `ensaio` → `cache_pago` do próprio dia → 400 com todos os `fields` (`motivo`, `alcance`, `devolucao_modo`, `devolucao_valor`, `devolucao_nome`, `devolucao_pix`, `venda_nova`) → `cache_pago` dos outros dias que "todos" alcança (`dias`) → claim → `pedido_pendente` ("Já existe um pedido de <nome>…"). Não confere dinheiro (máximo e mínimo são do cancelar) |
| `DELETE /api/events/<id>/pedido-cancelamento` (e o alias) **(315)** | `_can_delete()`: só `SUPERADMIN` real — o autor do pedido também leva 403 | claim pelo carimbo lido → `sem_pedido` quando outra decisão fechou o pedido antes |
| `GET /api/events/<id>` — bloco `deletion_request` **(315)** | sem mudança no gate | Todos veem `requested_at`, `alcance` e `alcance_texto` (texto pronto; ausente no avulso); `sem_devolucao_informada: true` no pedido sem devolução fora da venda virtual (com o motivo); `requested_by(_id)`, `reason`, `devolucao.modo/valor` e `venda_nova` com `show_comercial`; `devolucao.nome/pix` também com `show_financeiro` ou para o autor sem "Ver como". `pedido_bloqueado` e `escolha_do_alcance` só com `can_request_delete` |
| `GET /api/events/<id>` | sem mudança | Só contrato: `event.cancelamento` só com `show_comercial` (§3.3) |
| `PATCH /api/events/<id>/comercial` | `_can_create_event()` (`COMERCIAL`, `SUPERADMIN`), sem mudança | Depois do 409 de satélite e antes do 400 de data e do 403 da 215b: Comercial → `cancelado`; o Financeiro segue fora do gate (403). O Superadmin grava e recongela; o evento que mudou de estado entre a leitura e a trava → `estado_mudou`. **338**: `educamanto_seller_commission` diferente do gravado → `cancelado` **para todos, o Superadmin inclusive**; igual passa |
| `PATCH /api/events/<id>` ("Editar tudo") | `_can_create_event()`, sem mudança | Depois do 400 de validação: `sale_value`, `sale_value_gross`, `commission_rate`, `seller_id`, `is_cortesia_permuta` ou `with_invoice` **diferente** do gravado → `cancelado` **para todos, o Superadmin inclusive** (a porta não recongela; `event_ops.venda_mudaria`). Campo igual ao gravado passa |
| `PUT /api/events/<id>/acrescimos` | `_can_manage_sale()` (`COMERCIAL`, `FINANCEIRO`, `SUPERADMIN`), sem mudança | Depois do 409 de satélite e antes do 400 `items`: Comercial e Financeiro → `cancelado`. O Superadmin grava no lugar e recongela; cancelado entre a leitura e a trava → `estado_mudou` |
| `PUT /api/events/<id>/parcelas`; `POST`/`PATCH`/`DELETE /api/events/<id>/invoices[/<id>]` | `_can_manage_sale()`, sem mudança | Trava o evento e relê: Comercial e Financeiro → `cancelado`; Casting e Figurino seguem no 403. O congelado não muda |
| `PATCH /api/events/<id>/orcamento` | `_can_manage_sale()`, sem mudança | Depois do 409 de satélite: `cancelado` **para todos os que passam no gate, o Superadmin inclusive** ("O orçamento de um evento cancelado não se aplica nem se troca."), antes do 400 do corpo, da autoria da 301 e da B8 |
| `POST /api/events/<id>/payments` | `_can_edit_event()` (`CASTING`, `FIGURINO`, `COMERCIAL`, `FINANCEIRO`, `SUPERADMIN`), sem mudança | Trava o grupo (também no vivo) e relê: quem não é Superadmin real → `cancelado`, **antes** de salvar o arquivo; `grupo_mudou` (o arquivo novo é removido) |
| `PATCH`/`DELETE /api/payments/<id>` | `_is_superadmin()`, sem mudança | O Superadmin grava, e o principal cancelado em `venda` se refaz pelo pago do grupo; pago do grupo abaixo do devolvido → `pago_abaixo_do_devolvido` (`pago`, `devolvido`); `grupo_mudou` |
| `POST /api/events/<id>/reimbursements`, `POST /api/reimbursements/<id>/collect` | `_can_edit_event()`, sem mudança | Trava o evento e relê: quem não é Superadmin real → `cancelado` (no `collect`, antes do 400 "já cobrado"). `DELETE /api/reimbursements/<id>` (`_is_superadmin()`) não muda |
| `DELETE /api/events/<id>` | `_can_delete()`, sem mudança | `cancelado` antes do "use o cancelamento": o cancelado não se exclui; o núcleo relê sob trava e recusa de novo |
| `POST`/`DELETE /api/events/<id>/grupo`, `DELETE /api/events/<leader>/grupo/satelites/<sat>` | `_can_group()` (`COMERCIAL`, `FINANCEIRO`, `SUPERADMIN`), sem mudança | Agrupar cancelado, desagrupar ou soltar dia cancelado → `cancelado` para todos (soltar pela tela do principal virava 500); no desagrupar e no soltar, o principal que mudou entre a leitura e a trava → `grupo_mudou` |
| Gastos Extras: `POST /api/gastos`, `…/aprovar`, `…/rejeitar`, `PATCH`/`DELETE /api/gastos/<id>`, `…/vincular-evento` | os de hoje (`POST` sem gate de papel; `DELETE` para Financeiro ou o dono do gasto pendente; os demais `_require_financeiro()`) | Devolução de evento cancelado → `devolucao_travada` (`fields`, `event_id`); `disbursement_type: "cliente"` novo → 400. Ver §3.7 |
| `POST /api/financeiro/pagamentos/set-status` | `_require_financeiro()` (`FINANCEIRO`, `SUPERADMIN`), sem mudança | BV → `bv_nao_esta_a_pagar` ou `valor_mudou` (`atual`); devolução de cancelado → `valor_mudou`. Ver §3.6 |
| `POST /api/roles/<id>/assign` | `_can_edit_event()`, sem mudança | No cancelado, tirar da vaga não manda e-mail de remoção |
| `DELETE /api/admin/users/<id>` | sem mudança | Bloqueio novo `cancelamentos` (400, §3.11) |
| `GET /api/financeiro/dashboard`, `/api/financeiro/comissoes`, `/api/financeiro/pagamentos`, `/api/vendas/pipeline`, `/api/admin/desempenho`, `/api/clientes*`, `/api/dashboard`, `/api/notificacoes` | sem mudança | Só contrato (§3.2, §3.6, §3.13.5) |

O Jinja não recongela: a tela antiga do evento recusa no cancelado as ações de dinheiro para todo
papel, o Superadmin inclusive (§3.3).

**Os 18 códigos de 409** (`CODIGOS_RECUSA_DO_CANCELAMENTO`, `app/constants.py`; nenhuma view
escreve o texto do código à mão):

| `codigo` | Onde nasce |
|---|---|
| `cancelado` | a regra única nas portas acima; para todos em `PATCH /api/events/<id>`, orçamento, exclusão e grupo |
| `ja_cancelado` | `POST …/cancelar` (inclusive o `UNIQUE` que estoura) e a prévia do impacto |
| `ensaio` | `POST …/cancelar` num evento do tipo Ensaio |
| `grupo_mudou` | `POST …/cancelar` (a composição relida na trava mudou; `novo_principal_id` que já não é o dia vivo mais cedo, com `novo_principal`; a venda do grupo mudou desde que o diálogo abriu, com `venda_do_grupo`); `PATCH …/devolucao`, `POST …/multas` e comprovantes (a trava do grupo); desagrupar e soltar dia |
| `sem_outro_dia_vivo` | `POST …/cancelar` com `"so_este_dia"` num principal sem outro dia vivo |
| `cache_pago` | `POST …/cancelar`, com `dias` (os dias alcançados com cachê pago ou no banco) |
| `devolucao_pendente` | `POST …/cancelar`, com `dias` (a pendente de qualquer dia do grupo) |
| `max_devolucao_mudou` | `POST …/cancelar` com "tudo" divergente do máximo relido, com `max_devolucao` |
| `tente_de_novo` | deadlock residual em `…/cancelar`, `…/devolucao`, `…/multas`, `…/comercial`, `…/acrescimos` e nos três comprovantes |
| `nao_cancelado` | `PATCH …/devolucao` e `POST …/multas` em evento vivo |
| `regime_sem_retido` | `PATCH …/devolucao` em `satelite` e `virtual` |
| `abaixo_do_piso` | `PATCH …/devolucao`, com `piso` |
| `acima_do_teto` | `PATCH …/devolucao` no `dia`, com `teto` |
| `pago_abaixo_do_devolvido` | editar ou excluir comprovante, com `pago` e `devolvido` |
| `bv_nao_esta_a_pagar` | set-status do BV |
| `valor_mudou` | set-status do BV e da devolução de cancelado, com `atual` |
| `devolucao_travada` | as seis portas de Gastos Extras, com `fields` e `event_id` |
| `estado_mudou` | `PATCH …/comercial` e `PUT …/acrescimos`, quando o evento muda de estado entre a leitura e a trava |

⚠️ `"cancelado"` (`CODIGO_EVENTO_CANCELADO`) tem homônimos de outros fluxos —
`sumico_ops.CODIGO_CANCELADO` (recusa da devolução ao Google), `SITUACAO_CANCELADO` e
`MOTIVO_FORA_CANCELADO`: nunca compare um com o outro.

#### O cancelado fora das listas e a tela só de consulta (feature 312)

A regra de leitura (o invariante em `docs/04`): **o cancelado não é item de lista nenhuma**. Todo filtro olha só
`cancelled_at` (pedido de exclusão e a marca da 303 não escondem nem travam nada) e nenhum parâmetro o traz de volta
(`incluir_cancelados` não existe). Contratos que mudaram de conteúdo, sem chave nova: `GET /api/agenda/day/<data>`,
`GET /api/agenda/search` (o filtro vem antes do limite de 30, e com ela saem do vínculo de ensaio, da tag NFC e de
`grupo/candidatos`), `GET /api/gastos/eventos?date=`, `GET /api/talents/<id>` (histórico e os quatro números), a Fila
3D e as pendências de presente (`GET /api/3d/fila`), `GET /api/events/<id>` (`group.satellites[]` do principal **vivo**
sem o dia cancelado; `ensaios[]` sem ensaio cancelado), o rótulo `group_label` "(N eventos)" do pipeline e da DRE (só os
dias vivos, `group_ops.dias_vivos`, e só com dois ou mais — um principal vivo cujo único dia caiu é avulso na lista,
a régua de `cobranca_ops._grupo_comercial`), os candidatos automáticos do formulário, o "Agendados" da Home do Ensaio,
a lista de faltantes do figurino (`figurino_ops.list_sheets`; o "associar" também não grava em vaga de cancelado), o
filtro "personagem" do diretório de talentos, o selo "já trabalhou com a Manto" (`routes.ids_de_quem_trabalhou`) e,
no Jinja, o Dia, o conflito de agenda, a disponibilidade do `event_detail`, a lista de shows do vínculo de ensaio, a
de eventos para agrupar, o painel do grupo do principal vivo e os ensaios do show (faixa, tabela e o "primeiro
ensaio" da mensagem).

| Endpoint | Mudança | RBAC |
|---|---|---|
| `GET /api/clientes/<id>` | `events[]` e `event_count` sem o cancelado (sai `events[].cancelado`); **novo** `cancelamentos: {quantidade, retido}`; `form_history[].event_situacao` | inalterado |
| `GET /api/events/cancelamentos[?mes=AAAA-MM][&devolucao=nao_pago\|no_banco\|pago\|sem]` | **novos** `total_retido`, `total_retido_escopo` (`periodo`\|`listados`), `filtros`; sai o `devolucao` legado. Com `mes`, sem limite; sem, os 200 mais recentes. `devolucao` pelo estado das devoluções do **resumo** (o do grupo), antes do corte; no satélite do "todos", só as do próprio dia; `sem` = nenhuma. `mes`/`devolucao` inválidos (ano fora de 2000–2999 inclusive) → 400 `fields`. `reason`/`cancelled_by` só com `show_comercial` | `_can_read_cancelamentos()`: `SUPERADMIN` ou `FINANCEIRO` real; demais 403. Excluir, cancelar e alterar devolução seguem só `_can_delete()` |
| `GET /api/vendas/pipeline` | **novo** `cancelamentos` (sempre; `quantidade: 0` sem cancelado) — `cancel_ops.painel_de_cancelamentos`, a mesma forma do `paineis.cancelamentos` da DRE: `quantidade, pago, devolvido, devolucao_a_pagar, retido, comissao_retido, bv_retido, imposto?, efeito_resultado?, itens[]` (itens com `event_date, seller_name, pago, devolvido, devolucao_a_pagar, comissao_retido`). Comissão pela régua do KPI (`commission_target_id`) | `imposto`/`efeito_resultado` só com a flag `show_financeiro` (SUPERADMIN, FINANCEIRO; segue o "Ver como") |
| `GET /api/financeiro/dashboard` | `paineis.cancelamentos` sai da mesma função, com os totais da cascata (números iguais) e os itens enriquecidos | inalterado |
| `GET /api/events/<id>` do cancelado | `flags.somente_consulta`; `can_edit_event`, `can_edit_core`, `can_confirm`, `can_group`, `can_manage_3d`, `can_request_delete` falsas; `desfazer_presente_3d`/`desfazer_formulario` com o que as duas seriam. `cancellation_reason` e `cancelled_by` só com `show_comercial` (Q9); o "Log de atividades" do Jinja idem (também o do `ensaio_detail`). Documento e nascimento do elenco seguem para Comercial e Superadmin (`show_pii` não lê a `can_confirm` zerada) | inalterado |
| `GET /api/dashboard` | `casting.cancelados_a_avisar?: [{role_id, event_id, event_title, character_name, start_at, cancelled_at, talent_id, talent_name, whatsapp}]` — derivada da escala (`cancel_ops.elenco_dos_dias`), some com a vaga vazia | painel de casting (CASTING, SUPERADMIN) |
| `POST /api/roles/<id>/assign` numa vaga de cancelado | só a remoção: talento no corpo, ou cachê/transporte diferentes dos gravados → 409 `cancelado`; a vaga fica com o cachê e o adicional de transporte; sem e-mail de remoção (306); o último a sair marca lido o `evento.cancelado_escala` do dia | `_can_casting()` (CASTING, SUPERADMIN); FIGURINO, COMERCIAL e FINANCEIRO → 403 "Evento cancelado: quem tira da escala é o Casting." |
| `GET`/`POST /api/avaliar/<token>` (público) | evento cancelado → **410** "Este evento foi cancelado — não há avaliação a fazer.", sem título nem data; nada gravado | público |
| `GET /api/portal/events/<id>/figurino` | depois do 403 "não escalado" e do 404: cancelado → 400 "Este evento foi cancelado." | portal |
| `POST /api/portal/invites/<role_id>/accept` | cancelado → 400, nada gravado | portal |
| `POST /api/portal/invites/<role_id>/reject` | livre; no cancelado não emite `convite.recusado` e, se era o último a avisar, fecha o `evento.cancelado_escala` do dia | portal |
| tags (`serialize_tag`), `GET /api/formularios/respostas/<id>`, pedidos de figurino | `event.situacao` / `event_situacao` (o selo) | inalterados |

**A trava** (`cancel_ops.exigir_evento_vivo`, traduzida por `api_utils.trava_do_cancelado`): toda escrita na tela de
um evento cancelado, **para todo papel, o Superadmin inclusive**, depois do 404 e do 403 de cada rota → **409**
`{codigo: "cancelado", message: "Este evento foi cancelado — a tela fica só para consulta."}`, nada gravado. Alcança:
`PATCH /api/events/<id>`, `…/basico`, `…/confirm`, `…/logistics`, observações, `…/clients`, contratos, `…/travel-estimate`,
materiais, `…/presenca`, `PATCH …/grupo`, `POST …/sync`, `POST …/roles`, as escritas de vaga (`DELETE /roles/<id>`,
transporte, figurino feito e ficha, dismiss/restore, `payment-status`), `PATCH …/3d-gifts/<id>`, `…/3d-dismissal`,
`DELETE /api/clientes/avaliacoes/<id>`, `PATCH`/`DELETE /api/ensaios/<id>` e `POST /api/ensaios/<id>/vincular` de
ensaio cancelado, `POST …/solicitar-exclusao`; no Jinja, **toda**
ação do despachante `POST /events/<id>` (substitui as 8 de venda da 306), as rotas fora dele que escrevem no evento
(o `link-parent` do próprio ensaio cancelado inclusive) e "Imprimir fichas" (`flash` + volta). **Fica livre**: o que a 306 e a 306b gateiam por regra própria (dados de venda,
`PATCH …/devolucao`, `POST …/multas`, `PATCH …/motivo-cancelamento`) e os desfazer (desligar formulário, soltar presente
e tag, tirar da escala). Rota nova que escreve num evento cai na trava por padrão: o cenário 9b do `verify_312` lista
toda regra de escrita com id e falha com uma sem classificação.

**As recusas de vínculo** (`cancel_ops.recusar_se_cancelado_para_ligar`, no núcleo, antes de e-mail ou Google; código
`cancelado`): com campo → **400** `fields` — vincular ensaio (`parent_event_id`), tag NFC nova (`event_id`; o mesmo id
passa), pedido de figurino novo ou troca de evento (`event_id`); sem campo → **409** — agendar ensaio (API e Jinja),
presente 3D novo, ligar formulário (painel, `/formularios`, edição em bloco), escalar, vaga com talento, convidar,
`feedback-link`.

#### RBAC de arquivo — `/uploads/<path>` e `/portal/photo/<path>` (feature 216)

Não é só `@login_required`. `GET /uploads/<path>` (`app/__init__.py:611`) despacha pelo **primeiro
segmento** do caminho, via `UPLOADS_ROLE_BY_SUBFOLDER` (`app/__init__.py:66-71`):

| Subpasta | Quem lê |
|---|---|
| `contracts/`, `payments/`, `invoices/` | `COMERCIAL`, `FINANCEIRO`, `SUPERADMIN` |
| `talent_docs/` | `CASTING`, `SUPERADMIN` |
| `expenses/` | o **dono** do gasto **ou** financeiro (`_can_read_expense_receipt`, `app/__init__.py:94`) |
| `atestados/` (feature 363) | o **dono** da ausência **ou** quem gere o RH pelo papel real (`_can_read_atestado`). É dado de saúde: qualquer outro papel recebe 404. As pastas conferidas por dono ficam no dicionário `_UPLOADS_POR_DONO` |
| demais subpastas | qualquer usuário autenticado |
| `talent_photos/` e `figurino_photos/` | qualquer usuário autenticado — são as **únicas** subpastas com cache longo (`private, immutable`, features 270 e 292) e com variante; `GET /uploads/t/<largura>/<subpasta>/<arq>` gera pela mesma checagem. A lista é `og_ops.SUBPASTAS_COM_VARIANTE`, e o `client.ts` espelha a MESMA regra — o `verify_292` lê os dois e compara |

Devolve **404, não 403**, para não confirmar a existência do arquivo. `GET /portal/photo/<path>`
(`app/talent_portal/routes.py:78`) é restrito às subpastas de `PORTAL_PHOTO_SUBFOLDERS`
(`routes.py:41`) — sem essa allowlist a rota entregava a árvore inteira de `uploads/` ao usuário de
menor privilégio.

**Feature 322 — a maquiagem depois que o evento existe.** `PATCH /api/events/<id>` (gate inalterado,
`_can_create_event()`) ignora `characters[].needs_makeup` quando quem salva não é superadmin: a vaga
existente mantém o valor e a nova nasce sem maquiagem, sem erro (`event_ops._reconcile_characters`; a
tela trava a caixa). Criação e vínculo de orçamento continuam marcando — o vínculo é o orçamento
falando, qualquer que seja o papel de quem liga.

### 4.4 Escopo de dados no servidor (não confiar no cliente)

Padrão consolidado na feature 187 e que deve ser replicado: **o servidor decide o escopo**.
Em `GET /api/financeiro/comissoes`, `seller_filter = requested_seller_id if can_manage else
current_user.id` — um vendedor comum recebe apenas os próprios dados, independentemente do
`seller_id` enviado na querystring. `POST /api/financeiro/comissoes/pagar-mes` responde **403**
para quem não é `FINANCEIRO`/`SUPERADMIN`, inclusive para o próprio ID.

A feature **196** replicou o padrão em `GET /api/vendas/pipeline` (Dashboard Comercial), com três
escopos resolvidos por `_resolve_vendas_scope()` em `app/api/financeiro_read.py`:

| Quem | O que enxerga | `commission_target_id` |
|---|---|---|
| `FINANCEIRO`/`SUPERADMIN` | Empresa toda; pode filtrar por `seller_id` | o vendedor filtrado, ou `None` (= comissão da equipe) |
| `COMERCIAL` sem papel de gestão | **Só as próprias vendas** — o `seller_id` da querystring é ignorado | ele mesmo |
| Responsável EducaManto sem papel comercial | Só eventos EducaManto (`(EDU…`) | ele mesmo |

### 4.5 RBAC no frontend
`frontend/apps/internal/src/lib/navigation.tsx` é a config declarativa da navegação, portada de
`app/templates/base.html`, com `isVisible(user)` por item. **Isso é apenas conveniência de UI** —
a autorização real está sempre no servidor.

---

## 5. Arquitetura de Build e Deploy (Render)

### 5.1 Monorepo do frontend
```
frontend/                       npm workspaces
├── apps/internal/              ERP (staff)         → dev: npm run dev:internal (porta 5173)
├── apps/portal/                Portal do Artista   → dev: npm run dev:portal   (porta 5174)
├── apps/public/                Vitrine anônima     → dev: npm run dev:public   (porta 5175)
├── packages/{ui,api-client,money}   consumidos direto do TS-fonte (sem build próprio)
└── server.js                   servidor estático único dos TRÊS SPAs
```

Os pacotes compartilhados não têm build próprio: são resolvidos por alias do Vite + `paths` do
`tsconfig.base.json` e compilados junto com cada app — não há ordem de build a orquestrar.

**Novos no design system (feature 195)** — `frontend/packages/ui/src/components/`:
- `AvatarThumb` — miniatura circular (pessoas) ou quadrada (figurinos/personagens), tamanhos
  `sm|md|lg`, com placeholder de iniciais ou ícone quando não há foto. Recebe a URL **já
  resolvida** — quem chama aplica `assetUrl()`, mantendo `@manto/ui` sem dependência de
  `@manto/api-client`.
- `Combobox` — campo de seleção pesquisável que substitui `<select>` nativo em qualquer lista com
  mais de 10 itens (Princípio X.1). Filtro local ignorando acentos (`José` casa com `jose`) ou
  busca remota via `onQueryChange` + `loading`; navegação por setas/Enter/Esc; miniatura por opção;
  botão de limpar; modo `freeSolo` (o valor é o texto digitado, as opções são apenas sugestões —
  usado por endereços). Dropdown animado com Framer Motion respeitando `useReducedMotion()`.

### 5.2 Três SPAs em um único serviço (feature 186 US6; portal na 191)

`frontend/server.js` substitui o antigo `serve --single` (que só conhece **um** `index.html` de
fallback). Usa `serve-handler` programaticamente, uma vez por app, cada um com seu próprio
fallback de SPA — deep link e refresh funcionam nos três. Os apps montados sob prefixo são
avaliados antes do app da raiz, e o prefixo é removido de `req.url` antes de delegar:

| URL pública | Diretório servido | Fallback |
|---|---|---|
| `/catalogo`, `/catalogo/*`, `/catalogo?*` | `frontend/apps/public/dist` | `index.html` do público |
| `/portal`, `/portal/*`, `/portal?*` | `frontend/apps/portal/dist` | `index.html` do portal |
| `/*` (qualquer outra) | `frontend/apps/internal/dist` | `index.html` do interno |

Coerência de assets: cada app montado usa `base` igual ao seu prefixo **apenas em produção** —
`apps/public/vite.config.ts` (`/catalogo/`) e `apps/portal/vite.config.ts` (`/portal/`) — e passa
o mesmo valor como `basename` ao React Router (`apps/public/src/App.tsx` usa
`import.meta.env.PROD ? "/catalogo" : undefined`; `apps/portal/src/App.tsx` usa
`import.meta.env.BASE_URL`). Em dev tudo continua na raiz.

> O Flask também expõe `/portal/*` (Jinja legado), mas em **outro serviço e outro domínio** — não
> há colisão.

### 5.2.1 Proxy reverso para o Flask (feature 206)

`frontend/server.js` deixou de ser só um servidor estático: com o React consolidado como interface
primária, ele é a **única porta de entrada** (`app.mantoproducoes.com.br`) e repassa ao Flask, via
`http-proxy`, as rotas que ainda são do backend — **antes** de qualquer fallback de SPA. Alvo em
`BACKEND_URL` (envVar `sync: false` do serviço `manto-frontend` no Render — `render.yaml`; default
`http://localhost:5000`).

| Filtro | Por que existe |
|---|---|
| `/api/*` | toda a API JSON (`@manto/api-client`) |
| `/uploads/*` | mídia de `app/storage.py`; é o que `assetUrl()` devolve |
| `/catalogo/midia/*` | fotos públicas do catálogo — casa **antes** do mount `/catalogo`; cobre também as variantes `/catalogo/midia/t/<largura>/*` (feature 270) sem entrada nova |
| `/catalogo/og/*` | miniatura da prévia de link (`app/catalogo/routes.py:og_image`) — feature 216 |
| `/portal/photo/*` | foto de figurino do portal (Jinja, mesma sessão do talento) — **antes** do mount `/portal` |
| `/google/*` | callback do OAuth do Google Calendar (`app/calendar/routes.py`), rota Jinja com `redirect_uri` fixo no Google Console |
| `/avaliar/*` | superfície pública por link já distribuído (feedback da cliente) — hotfix 206b; sem ela o link caía no login do ERP |
| `/cadastro/*` | **não vai ao Flask** (hotfix cadastro-raiz): servido pelo bundle da vitrine SEM reescrever a URL — endereço canônico do cadastro de talento nos hosts `app.` e `portal.`; `/catalogo/cadastro/*` segue vivo para os e-mails de confirmação antigos |
| `/f/*` | **não vai ao Flask**: endereço canônico dos formulários públicos, 302 → `/catalogo/f/<slug>` (formulário React da vitrine), query preservada |
| `/static/*` | CSS/JS das páginas Jinja públicas acima (bundles Vite usam `/assets` — sem colisão) |
| `/figurinos/<id>/print`, `/figurinos/print-event/<id>` | páginas Jinja de impressão que a SPA interna linka; regex restrito ao sub-path |

> ⚠️ **`/health` NÃO está nesta lista.** Na URL pública ele cai no fallback da SPA e devolve
> `index.html` com 200 mesmo com o Flask morto; o `healthCheckPath` do `render.yaml` funciona porque o
> Render bate direto no serviço. Sonda de backend vivo é um endpoint sob `/api/` devolvendo JSON (§5.3).

> ⚠️ **`BACKEND_URL` precisa do esquema.** Um valor sem `https://` (como o painel do Railway exibia o
> domínio privado) fazia o `http-proxy` estourar `TypeError` **síncrono** dentro de `proxy.web`, fora
> do callback de erro — exceção não capturada que **matava o processo a cada chamada de API**.
> `resolveBackendUrl` normaliza e valida, e `proxy.web` roda em `try/catch`; valor inválido vira 502
> com os SPAs de pé. A **fonte de verdade** do valor é o envVar `BACKEND_URL` do serviço
> `manto-frontend` no painel do Render (`sync: false` no `render.yaml`) — hoje a URL pública do
> `manto-backend`, `https://manto-backend.onrender.com`; se o serviço for renomeado, o valor muda no
> painel e esta linha fica velha. No Render o frontend fala com o backend pela URL pública; não há
> rede privada configurada, e o bind do gunicorn (`--bind 0.0.0.0:$PORT`) mora dentro do
> `startCommand` do `render.yaml`.

> ⚠️ **O proxy solta o Flask quando o cliente some (hotfix 263b, 11/09/2026).** O http-proxy só
> desliga o upstream em `req.on('aborted')`, que em Node ≥ 16 não dispara para um GET cujo cliente
> some durante a resposta; sem os ganchos de `res 'close'` do `server.js` (`proxyReq.destroy()` e
> `res.on('pipe') → origem.destroy()`; e o inverso, `proxyReq 'close' → res.destroy()`, para o
> cliente não ficar mudo quando o Flask some), cada vídeo/foto abandonado deixava um socket em CLOSE_WAIT
> com até 6 MB de fila no kernel — 432 MB de `sock` no cgroup e o contêiner morto por memória em
> 08/09 e 10/09. **O gráfico de memória do Render conta buffer TCP do kernel**, não só o processo:
> RSS baixo com memória em 100% é socket preso. `proxyTimeout` é prazo de INATIVIDADE do socket
> com o Flask (180 s em rota normal, 10 min em mídia — nunca zero), e `server.requestTimeout` é
> 30 min porque o default de 5 min do Node respondia 408 a upload longo. A linha `[vida]` do log
> (a cada 5 min) traz `conexoes`, `sumiram`, `rss`, `cgroup` e `sock`; por SSH,
> `egrep "^(sock|anon) " /sys/fs/cgroup/memory.stat` é a leitura direta.

### 5.2.2 Domínios e roteamento por host (feature 206)

Os domínios customizados ativos (`app`, `portal`, `alo`) são custom domains do serviço `manto-frontend`
no Render — CNAME para `manto-frontend.onrender.com`, DNS na Hostinger, TLS emitido pelo Render. O
serviço do Flask não tem domínio próprio: é alcançado só pela URL pública `manto-backend.onrender.com`,
que o proxy usa como `BACKEND_URL`. O `beta.*` não foi migrado (está fora do ar) — e deixou um cookie
para trás (abaixo).

| Domínio | Raiz entrega | Observação |
|---|---|---|
| `app.mantoproducoes.com.br` | `apps/internal` (ERP) | URL principal da plataforma |
| `beta.mantoproducoes.com.br` | — | **fora do ar** desde a migração (não cadastrado no Render); só história |
| `portal.mantoproducoes.com.br` | **302 → `/portal/`** | endereço que os talentos conhecem |
| `alo.mantoproducoes.com.br` | **302 → `/catalogo/v/<caminho>`** | Loja de Interações Virtuais (224d) — `alo.…/<slug>` abre a campanha; a **raiz vai para `/catalogo/v`**, a landing da loja (224e). Já apontou para `/catalogo/`, o catálogo de eventos, e isso entregava outro produto a quem chegava pelo endereço da loja |

> ⚠️ **O `beta.*` deixou um cookie para trás (feature 295).** O endereço histórico está fora do ar,
> mas a feature 144 ligou `SESSION_COOKIE_DOMAIN=".mantoproducoes.com.br"` para ele compartilhar
> sessão com o `app.*`. Desligar a variável **não recolhe** o cookie que ela já gravou: quem logou
> naquele período continua mandando DOIS `session` na mesma requisição, e o Werkzeug entrega o
> primeiro — com o mesmo `Path`, o mais antigo (RFC 6265 §5.4), que é o órfão. O login grava o
> cookie bom, a requisição seguinte é lida pelo órfão e responde 401 **para sempre**, porque o
> servidor não escreve mais naquele domínio e não tem como sobrescrevê-lo. O `after_request`
> `_recolhe_cookie_de_sessao_orfao` (`app/__init__.py`) recolhe o órfão quando chegam dois
> `session` e ninguém se autenticou — na própria resposta 401, antes de a pessoa conseguir logar.
> **Trocar o domínio do cookie de sessão é mudança de duas partes:** muda-se `SESSION_COOKIE_DOMAIN`
> e inscreve-se o domínio antigo em `Config.SESSION_COOKIE_DOMINIOS_OBSOLETOS`.

`ALO_HOSTS` (env do serviço frontend, default `alo.mantoproducoes.com.br`) faz o mesmo pela loja
virtual: é o endereço curto que vai em story e link de bio, no lugar de
`app.mantoproducoes.com.br/catalogo/v/<slug>`. Vale a mesma mecânica e as mesmas ressalvas do
`PORTAL_HOSTS` abaixo — inclusive a de que o prefixo aparece na barra de endereço **depois** do
redirect; deixar a raiz limpa exigiria um segundo build de `apps/public` com `base: "/"`.
Infra: nenhum serviço novo — é domínio custom no serviço de frontend que já serve `app.` e
`portal.`, mais o CNAME.

`PORTAL_HOSTS` (env do serviço frontend, default `portal.mantoproducoes.com.br`) marca os hosts em
que a raiz é o Portal do Artista. Sem essa regra, `portal.*` entregaria `apps/internal/dist` e o
talento cairia na tela de login do staff — o bundle do portal é compilado com `base: "/portal/"` e
o React Router usa `basename={import.meta.env.BASE_URL}`, então **precisa** do prefixo na URL.

Dois detalhes que não são negociáveis nessa regra:
1. É **redirect**, não reescrita de `req.url`. O React Router lê a URL do browser; sem o prefixo
   visível, o bundle certo seria servido e nenhuma rota casaria — tela em branco.
2. **Preserva caminho e query.** O link de redefinição de senha que sai por e-mail é
   `<PORTAL_URL>/reset-password/<token>`; um redirect seco para `/portal/` descartaria o token.

O bloco de proxy roda antes, então `/api` e mídia continuam indo ao Flask também nesse host.

> ⚠️ **Domínio não cadastrado no host = certificado errado + HSTS.** Aprendido no Railway: quando
> `portal.*` deixou de estar cadastrado, a borda passou a apresentar o certificado curinga do
> provedor, que não cobre o hostname — e, com HSTS ativo, o browser nem oferece exceção. O
> diagnóstico rápido é ler o **SAN** do certificado: curinga do provedor significa "o host não
> reconhece este hostname" (cadastro ausente ou CNAME apontando para o alvo antigo), não
> "certificado ainda emitindo". Ao (re)cadastrar um domínio no Render, o CNAME precisa apontar para
> `manto-frontend.onrender.com`.

Os filtros espelham os `server.proxy` dos três `vite.config.ts`, inclusive `changeOrigin: true` —
sem ele, um `BACKEND_URL` de domínio público faria o roteador de borda do host devolver a
requisição para o próprio serviço frontend, em laço. `xfwd: true` envia os `X-Forwarded-*`. Falha
de conexão com o backend responde **502**, sem derrubar os SPAs.

Desde a **310**, o `proxyReq` põe **`X-Manto-Client-Ip`** = último item do `X-Forwarded-For` recebido
(ou `req.socket.remoteAddress`), sobrescrevendo o que o cliente mandar com esse nome: é a chave do
limitador do Flask (`ip_do_cliente()`, §3.13.4). Sem ele o Flask via o IP da infraestrutura e todo
limite valia para todo mundo junto. O IP é lido no handler, antes do `proxy.web` (o `xfwd` acrescenta
o socket ao `X-Forwarded-For` antes do `proxyReq`), e vai junto `X-Manto-Proxy-Secret` =
`MANTO_PROXY_SECRET` — sem a prova o Flask ignora o IP informado, porque o backend também tem URL
pública. A variável precisa do MESMO valor nos dois serviços. O `console.error` do proxy mascara `/webhooks/infinitepay/<segredo>` como
`***` (`mascararUrl`).

> ⚠️ **O proxy só entra em ação com `VITE_API_BASE_URL` vazia no build.** Com ela preenchida,
> `API_BASE`/`assetUrl()` geram URL absoluta do Flask e o browser fura o proxy — inclusive para
> `/uploads` e `/figurinos/<id>/print`.

### 5.3 Serviços no Render (`render.yaml`)

O deploy é o blueprint `render.yaml` na raiz — o **único** arquivo que descreve produção. Os
arquivos `railway.json`/`nixpacks.toml` (raiz e `frontend/`) foram removidos na feature 296; o que
eles ensinavam está abaixo. Quatro recursos, todos em Oregon: `manto-postgres` (basic-1gb),
`manto-backend` (python, plano standard), `manto-frontend` (node, starter) e, desde a 340,
`manto-avisos` (python, starter). `autoDeploy: true` nos três serviços web — **push na `main` é o
deploy** (~60s), mas só de quem mudou: `rootDir` (frontend e avisos) e `buildFilter.ignoredPaths`
(backend) decidem; mudança no próprio `render.yaml` é processada sempre. Os envVars com
`sync: false` são preenchidos um a um no painel pelo dono, nunca copiando o `.env` inteiro (hotfix
269b); `PORTAL_URL`, `PUBLIC_BASE_URL` e `SESSION_COOKIE_DOMAIN` **não se definem** (o default do
código é o endereço público real; cookie host-only basta e funciona também na URL `*.onrender.com`).

**Serviço backend** — `manto-backend`: `rootDir: .`, `buildCommand: pip install -r requirements.txt`,
`startCommand`:
```
flask db upgrade && python seed.py && gunicorn run:app \
  --workers 3 --worker-class gthread --threads 12 --bind 0.0.0.0:$PORT \
  --timeout 120 --graceful-timeout 120 --max-requests 800 --max-requests-jitter 100 \
  --access-logfile - --access-logformat '%(h)s %(m)s %(U)s %(s)s %(b)s %(D)s'
```

- **Filtro de caminhos** (340): `buildFilter.ignoredPaths` = `docs/**`, `specs/**`, `frontend/**`,
  `servicos/**`, `.claude/**`, `.specify/**` (caminhos da raiz). Push só dessas pastas não reinicia
  o backend. O Flask não lê nenhuma delas em tempo de execução — se um dia ler, tire a pasta da
  lista.
- **Healthcheck**: `healthCheckPath: /health` — o Render bate **direto no serviço**, sem passar pelo
  Node; é ele que gateia a troca de container. Devolve JSON com `threads` e
  `db_pool_em_uso`/`db_pool_disponivel` e é sempre 200 por construção (healthcheck que falha sob
  carga só antecipa a queda). ⚠️ **Na URL pública `/health` não prova nada**: não está em
  `BACKEND_PREFIXES` (§5.2.1), cai no fallback da SPA e responde 200 com `index.html` mesmo com o
  Flask morto. Backend vivo se prova por um endpoint `/api/` devolvendo JSON — ex.:
  `/api/formularios/comum/schema`; como o start é `flask db upgrade && …`, JSON também prova que a
  migration aplicou.
- **Disco persistente**: 10 GB montados em `/opt/render/project/src/instance` — **só no backend**. É
  o único caminho que sobrevive a um deploy: `uploads/` (mídia, comprovantes, contratos),
  `nfc_media/`, `virtual_videos/`, `catalog_thumbs/`, `talent_thumbs/`, `.secret_key`,
  `backup_drive_folder.txt`. Não há S3/R2 em produção (`USE_S3=false`). O conjunto de arquivos local
  é outro: comandos de mídia (`fix-heic → compress-images → warm-thumbnails`, `midia-orfa`) rodam LÁ.
- **Container efêmero**: todo deploy troca o container — mata processos `nohup`, limpa `/tmp`, e
  `/tmp` é tmpfs (RAM): um tar grande ali estourou 2 GB e o kernel matou o container (exit 137).
  Temporário grande vai para a raiz de `instance/` (`_tmp_no_disco()`, `app/backup_drive.py`).
  Rodada longa só quando não há push na fila.
- **Backup da produção**: o próprio backend sobe uma thread (`app/backup_drive.py`) que manda
  `pg_dump` 2×/dia (05h/17h UTC) e mídia 1×/dia (06h UTC; full no dia 1, incremental nos demais)
  para um **Drive compartilhado** do Workspace (`BACKUP_DRIVE_FOLDER_ID` ou
  `instance/backup_drive_folder.txt`; sem id = desligado com log). Conta de serviço não tem cota no
  My Drive — só Shared Drive. Retenção pela lixeira do Drive. Além disso a máquina do dono dumpa o
  banco toda noite (02:00) em `backups/` (`scripts/db/backup-railway.ps1`, nome herdado).
- **Acesso ao servidor**: `ssh -i ~/.ssh/render_manto_ed25519 srv-da8o06on74is73ehf4q0@ssh.oregon.render.com`
  (backend; o frontend é `srv-da8nvsgn74is73ehe9a0`, sem disco). A sessão já vem com as env vars do
  serviço. Comando de app: `cd /opt/render/project/src && MANTO_SEM_THREADS=1 PYTHONPATH=$PWD
  .venv/bin/flask <cmd>` — `MANTO_SEM_THREADS=1` desliga as threads de fundo (auto-import de
  talentos, sync, backup) e `PYTHONPATH` é necessário porque o Python 3.11 (safe-path) não põe o CWD
  no `sys.path`. Plano B quando o classificador bloqueia um script por SSH: Shell do painel do Render.
- **Access log** (desde 26/08/2026): `IP MÉTODO CAMINHO STATUS BYTES MICROSSEGUNDOS`. Antes disso
  nenhuma requisição de produção era registrada; `%(b)s` (bytes) é o campo que nomeia o culpado num
  incidente de lentidão. O caminho do aviso de pagamento carrega o segredo: desde a 310 um filtro
  de logging no processo (`_MascaraSegredoDoAviso`, `app/__init__.py`) o troca por `***` — tirar o
  `%(U)s` do formato exigiria mexer no `startCommand`.
- **Concorrência**: teto `workers × threads` = **36 requisições simultâneas**. Cada download de mídia
  segura uma thread do primeiro ao último byte, na velocidade de quem assiste — com 4 threads, dois
  ou três vídeos travavam um worker inteiro e o site parava **sem gerar um único 5xx** (incidente
  de 26/08). `--timeout 120` **não é deadline de requisição** com `gthread` (o heartbeat sai da
  thread principal). Subir `--threads` **exige** subir o pool do SQLAlchemy junto (`app/config.py`,
  `SQLALCHEMY_ENGINE_OPTIONS`, hoje `pool_size 10 + max_overflow 10` = 20 por worker; cada worker
  consome pelas 12 threads de requisição MAIS as 6 de background) — `scripts/validar_startcommand.py`
  confere. As 6 threads de fundo sobem uma vez por worker (3 cópias de cada; desperdício conhecido).
  ⚠️ O "6" está desatualizado: o `create_app` sobe 10 `_start_*` hoje, a 340 acrescentou a 11ª
  (`caixa-de-avisos`) e a 376 a 12ª (`ponto-lembretes`, uma volta por minuto; sem as chaves de aviso
  sai sem tocar o banco). Cada uma só segura conexão durante a própria volta, então o teto prático não
  estourou; a conta do validador está registrada como dívida no `docs/05`.
  Assinatura de diagnóstico: **CPU plana + p99 alto + 0% de erro = requisição presa segurando
  thread, não carga**; o 502 nasce no proxy Node quando o Flask não responde.

> ⚠️ **Mexer no `startCommand` derruba a produção quando dá errado.** Em 26/08/2026 (ainda no
> Railway) a flag `--access-log-format` — que **não existe**; o certo é `--access-logformat` — fez o
> gunicorn recusar os argumentos e nunca subir; o healthcheck falhou por 4min51s. No Render a
> mecânica é a mesma: (1) **gunicorn não RODA no Windows**, mas o parser roda —
> `scripts/validar_startcommand.py` lê o `startCommand` do `render.yaml` e reproduz a recusa; rode-o
> **antes de todo push** que mexa nessa linha; (2) **o serviço tem disco**, então o container antigo
> cai antes de o novo responder: start que falha não "mantém a versão anterior" — deixa fora. Regra:
> mudança no `startCommand` vai **sozinha**, num commit só dela, fora do horário, com os Events do
> Render abertos. (Política de retry do Render não conferida; não conte com ela.)

**Serviço frontend** — `manto-frontend`: `runtime: node`, `rootDir: frontend`,
`buildCommand: npm install && npm run build` (compila os **três** SPAs — `frontend/package.json`),
`startCommand: npm run start` → `node server.js`. Variáveis: `BACKEND_URL` (origem pública do
Flask, `sync: false` — §5.2.1), `VITE_API_BASE_URL` **vazia** no build, `PORTAL_HOSTS`/`ALO_HOSTS`
(§5.2.2). **`healthCheckPath: /`** desde a 340: sem disco e com healthcheck, o Render só troca o
container depois de o novo responder — push de tela não abre mais 502. `/` não passa pelo Flask (host
desconhecido, como o do healthcheck, serve o index do app interno). O `rootDir: frontend` já fazia
o deploy daqui acontecer só quando `frontend/` muda. (`npm install` está no blueprint; `npm ci`
seria mais seguro — `docs/05`.)

**Serviço de avisos** — `manto-avisos` (340): `rootDir: servicos/avisos`, `buildCommand: pip install
-r requirements.txt` (`gunicorn`, `psycopg[binary]` 3), `startCommand: gunicorn app:aplicacao
--workers 1 --threads 8 --timeout 30 …`, log de acesso **sem** `%(U)s`/`%(r)s` (o segredo mora no
caminho), `healthCheckPath: /health`, **sem disco**, `DATABASE_URL` do `manto-postgres`. Recebe o aviso
da InfinitePay e só guarda (contrato em §3.13.4 "Feature 340"). Plano `starter`: o `free` dorme após
15 min sem tráfego e perderia o aviso. Sonda: `GET https://manto-avisos.onrender.com/health/banco`
→ 200. O `startCommand` dele não passa pelo `validar_startcommand.py` (que lê só o backend); o
`verify_340.py` o valida com o mesmo parser.

**Variáveis que sobrevivem da migração** (`docs/decisoes/CONTINGENCIA_RENDER.md`, passo 4):
`GOOGLE_OAUTH_REDIRECT_URI` recebe a URL pública registrada no Google Cloud Console +
`/google/callback`, nunca a local; `AUDIT_AGENT_TOKEN` e `MARKETING_AGENT_TOKEN` **não foram
preenchidos** na migração — os agentes semanais respondem 404 desde 28/08 (`docs/05`); `TALENTS_*`,
`FIGURINO_DRIVE_FOLDER_ID` e `GOOGLE_SHEETS_CREDENTIALS` ficaram vazios de propósito (integrações
de planilha aposentadas). `INFINITEPAY_API_KEY` (310) é opcional e também `sync: false`: ausente, a
loja funciona com o link sem validade (`docs/05`). Rate limit em memória por worker e threads de
background ×3 são trade-offs herdados, documentados acima.

**Conversas / WhatsApp (feature 325)** — `sync: false` no `manto-backend`, vazios por padrão (= módulo desligado,
aviso `[whatsapp] Conversas desligado: faltam …` na subida; `docs/05` 178):
- os quatro mínimos: `WHATSAPP_ACCESS_TOKEN` (token de System User), `WHATSAPP_APP_SECRET` (assina o webhook),
  `WHATSAPP_VERIFY_TOKEN` (desafio do GET) e `WHATSAPP_PHONE_NUMBER_ID`;
- `WHATSAPP_WABA_ID`, só para os modelos.

**Conversas / Instagram Direct (feature 330)** — `sync: false`, vazios por padrão (= canal desligado, aviso
`[instagram] Direct desligado: faltam …` na subida; `docs/05` 186): `INSTAGRAM_ACCESS_TOKEN` (token da Página ou
de usuário do sistema com a Página atribuída), `INSTAGRAM_PAGE_ID` (envio) e `INSTAGRAM_ACCOUNT_ID` (filtro do
aviso). Usa também o `WHATSAPP_APP_SECRET` e o `WHATSAPP_VERIFY_TOKEN` (mesmo app) e a mesma trava.

**Origem do anúncio (feature 334)** — `META_ANUNCIOS_TOKEN`, `sync: false`, vazio por padrão: a consulta da
campanha usa então o `WHATSAPP_ACCESS_TOKEN`, que precisa de `ads_read` sobre a conta de anúncios da Manto
(`docs/05` 194). Sem os dois, ou com a trava `WHATSAPP_SUPPRESS_SEND`, a consulta fica desligada e o anúncio
espera na fila; o contato é registrado do mesmo jeito. Log na subida: `[anuncios] consulta da campanha ligada=…`.

**Avisos no celular (feature 332)** — `WEB_PUSH_VAPID_PUBLICA` e `WEB_PUSH_VAPID_PRIVADA`, `sync: false`, vazias
por padrão (= desligado, aviso `[push] Avisos no celular desligados: faltam …` na subida; `docs/05` 190). O par sai
de `flask webpush-chaves`, que imprime só no terminal de quem roda; trocar o par obriga cada aparelho a ativar de
novo. Com default real: `WEB_PUSH_CONTATO=mailto:contato@mantoproducoes.com.br` (vai no token VAPID). Trava:
`_suppress_push()` derivada do host do banco (`WEB_PUSH_SUPPRESS=true` trava em qualquer ambiente;
`WEB_PUSH_ALLOW_LOCAL=true` libera o local). `WEB_PUSH_SINCRONO=true` entrega sem a thread (só o verify). Par que
não confere: aviso `[push] … a WEB_PUSH_VAPID_PUBLICA não é a da WEB_PUSH_VAPID_PRIVADA` e desligado.

Com default real em `app/config.py`:
- `WHATSAPP_GRAPH_VERSION=v26.0` (revisão anual) e `WHATSAPP_GRAPH_BASE`;
- `WHATSAPP_POLL_SEGUNDOS=5`;
- `CONVERSAS_MEDIA_FOLDER` = `instance/conversas_midia`, no disco persistente, irmã de `uploads` e incluída no
  backup (`_MEDIA_SUBDIRS`).

Trava: `_suppress_whatsapp()` (`WHATSAPP_SUPPRESS_SEND` / `WHATSAPP_ALLOW_LOCAL_SEND`). Banco local = nada sai para a
Meta (envio, lida, modelos e download).

### 5.4 Dev local

| Alvo | Comando |
|---|---|
| Backend (SQLite casual) | `python run.py` |
| Backend contra a cópia real | `$env:MANTO_SEM_THREADS='1'; $env:FLASK_ENV='development'; .\scripts\db\run-local.ps1` (aponta `DATABASE_URL` para `manto_local`). ⚠️ **O espelho traz o token do Google e as credenciais de e-mail reais** — sem as duas variáveis o `create_app()` sobe as threads de fundo e escreve na agenda da empresa; as travas `_suppress_mail`/`_suppress_calendar_invites` (`app/config.py`) cobrem só e-mail e convite, e `_suppress_calendar_event_writes` (`CALENDAR_SUPPRESS_EVENT_WRITES`, feature 303; escape `CALENDAR_ALLOW_LOCAL_EVENT_WRITES=true`) cobre só a devolução ao Google (303), a remoção do Google no cancelamento (306; travada, o ato cancela no sistema e avisa na tela) e o evento de venda da loja virtual (310: criar e apagar) — e `_suppress_infinitepay` (`INFINITEPAY_SUPPRESS_CALLS`, feature 310; escape `INFINITEPAY_ALLOW_LOCAL_CALLS=true`, que cobra de verdade) impede link e reconsulta na InfinitePay com a tag e o segredo reais do espelho — o sync, a limpeza e o "Sincronizar" continuam LENDO o Google real no local, e criar, editar e excluir evento continuam escrevendo. `/scripts/db/` é gitignored (entrada `/scripts/db/`): contém caminhos e credenciais locais; o conteúdo esperado está em `DEVELOPMENT.md`. Verificação funcional = `specs/NNN-nome/verify_NNN.py` (versionado; os anteriores à 266 em `scripts/db/`) — não há `tests/` nem pytest |
| Frontend staff | `cd frontend && npm run dev:internal` |
| Frontend público | `cd frontend && npm run dev:public` |
| Frontend portal | `cd frontend && npm run dev:portal` |
| Typecheck | `cd frontend && npm run typecheck` — **um comando, cobre os três apps**. Não rode `npx tsc --noEmit` app a app: esquece o `apps/portal`, que é buildado em produção |

Proxies do Vite dev — **cada app do monorepo precisa da sua própria entrada por prefixo de mídia; o
proxy de um não vale para o outro** (é o gap que se repete a cada app novo):
- `apps/internal`: `/api` e `/uploads` → `http://localhost:5000`; `^/figurinos/\d+/print$`
  (regex escopada — **nunca** proxiar o prefixo `/figurinos` inteiro, senão a rota SPA homônima
  é sequestrada).
- `apps/public` (`vite.config.ts:16-29`): `/api`, `/catalogo/midia`, `/catalogo/og` e `/uploads`.
- `apps/portal` (`vite.config.ts:32-38`): `/api`, `/portal/photo` e `/uploads`.

> **Regra de teste**: produção é PostgreSQL. Toda verificação funcional roda contra `manto_local`
> (Postgres), **nunca** contra o SQLite vazio — o SQLite não pega bugs Postgres-only
> (ex.: `float − Decimal` no financeiro).
