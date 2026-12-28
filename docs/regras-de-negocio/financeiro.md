# Financeiro — regras de negócio

> **Origem:** `docs/04_GUIA_DE_DOMINIOS.md` §2, movido pela feature 359 em 23/11/2026 com o texto
> original (só as remissões internas a outra seção do 04 viraram link). A numeração de dentro
> ("invariante 18", "armadilha 3") continua valendo para quem cita "`docs/04` §2".
>
> Fluxos, invariantes e armadilhas do domínio. Schema e endpoints: [docs/01](../01_SISTEMA_E_BANCO.md);
> telas: [docs/02](../02_MAPA_DE_PAGINAS_E_UX.md); por que foi assim: [decisões](../decisoes/README.md)
> e o [docs/03](../03_HISTORICO_MUTACOES.md). Arquitetura (§0), núcleo do backend (§7) e frontend
> (§8) continuam no [docs/04](../04_GUIA_DE_DOMINIOS.md).

## 2. Financeiro

**Arquivos:** `routes.py` (1.690), `comissoes_ops.py` (405), `vendas_ops.py` (352),
`app/api/financeiro_read.py` (738), `financeiro_write.py` (532).

`routes.py` **não é um arquivo de rotas**: é o núcleo de cálculo do sistema com 3 views Jinja
penduradas, e é importado por `app/api/financeiro_read.py`, `financeiro_write.py`,
`app/calendar/routes.py` e `app/financeiro/vendas_ops.py`.

### A regra de comissão, completa (`routes.py:120-150`)

Nunca esteve escrita em lugar nenhum. São 9 ramos, em ordem:

1. Sem `sale_value` → **0**.
2. Venda da Loja Virtual (`event_type == 'VIRTUAL'`) → **0**, e a linha `CommissionPayment` **nem
   nasce** (`:155-160`). Provisionar comissão para uma venda que se fecha sozinha reservaria caixa
   para um beneficiário inexistente.
3. Beneficiário: evento EducaManto (título começa com `(EDU`) com responsável configurado em
   `SiteSetting.educamanto_seller_id` → o responsável; senão → o vendedor do evento
   (`_commission_beneficiary`, `:107`).
4. Beneficiário com `receives_commission = False` → **0**.
5. **Base EducaManto**: 5% (`EDUCAMANTO_COMMISSION_RATE`, `:30`) sobre o **LUCRO** = venda − BV −
   cachês − **gastos extras aprovados** dos dias vivos (fora a devolução, que no cancelado já sai do
   retido) − **comissão do vendedor** (quando há quem a receba) − **imposto da nota** (venda ×
   `SiteSetting.tax_rate`, padrão 16%, só com nota) — feature 338, decisões do dono de 06/11/2026; o
   custo (sem o imposto) é `comissoes_ops.custo_da_base_educamanto`. **Base comum**: 2,5%
   (`DEFAULT_COMMISSION`, `:27`) ou override do evento, sobre venda − BV. **BV sempre sai da base**
   porque é repasse a terceiro, não receita.

   **Comissão do vendedor EducaManto (feature 338).** O valor que quem vende insere na calculadora do
   EducaManto (o "Comissão do vendedor" do orçamento) é posto no card Comercial do evento
   (`calendar_events.educamanto_seller_commission`) e vai **inteiro** ao vendedor do evento, numa
   segunda linha de comissão (`commission_payments.source = 'vendedor_educamanto'`), com liberação
   no dia do evento (o ciclo do mês do evento, como a do responsável). Só no EducaManto com
   responsável, com venda, sem cortesia e com vendedor que comissiona — senão o valor fica como lucro
   e não sai da base. As duas linhas são **trilhas** separadas: a sincronização
   (`_sync_commission_payment` = `_sync_comissao_do_evento` + `_sync_comissao_do_vendedor_edu`) e a
   reconciliação da 306 (`fonte=`) cuidam de uma por vez. A DRE e a comissão prevista do Comercial
   somam as duas. O orçamento da calculadora (`educamanto_quotes`) **não** tem vínculo com o evento:
   o valor é digitado no card.
6. Base negativa vira 0; arredondamento `ROUND_HALF_UP` em 2 casas.
7. **Ciclo de pagamento**: comissão comum entra pelo mês da **venda** (`sale_date`); comissão
   EducaManto entra pelo mês da **realização** (`payable_from = event.start_at.date()`, `:184`).
   `coalesce(payable_from, sale_date, date(created_at))` (`comissoes_ops.ciclo_de_pagamento_expr`) é
   a expressão canônica do "mês da comissão" — o terceiro degrau entrou no hotfix 267b: comissão
   de venda gravada sem `sale_date` caía fora de TODO mês da Planilha de Pagamentos (38 linhas,
   R$ 5.162,26, em agosto/2026). A regra de negócio "venda tem data" mora em
   `event_ops.resolver_data_da_venda` (venda nova sem data → hoje em São Paulo; venda antiga sem
   data não ganha data inventada — é caso do backfill em `specs/267b-hotfix-data-da-venda/`).
8. Comissão já **paga** ou **no banco** nunca é reescrita — é histórico (`_sync_commission_payment` só
   regrava a `a_pagar`). Desde a 306, a diferença que o cancelamento, uma correção do cancelado ou o
   corte de um dia pedem nasce numa linha nova de ajuste, no primeiro repasse aberto de quem recebeu
   (invariantes 8 e 10, abaixo). Valor e datas dela nunca mudam; o vínculo (`event_id`) só muda em dois
   caminhos: a passagem da venda ao novo 1º dia (`group_ops.passar_venda`) e a exclusão do evento, que
   a desvincula e gera o estorno.
9. Se o evento é líder de grupo, o custo somado inclui os satélites **vivos**
   (`comissoes_ops._group_cost`): desde a 306 o dia cancelado sai do custo, da base da EducaManto e do
   CPV, porque o corte já tirou o dia da venda do grupo (a régua de `group_ops.dias_vivos`).

**Estorno** = o **órfão**: `CommissionPayment` `a_pagar`, negativo, sem evento e ligado à paga que
estorna (`original_id`) — o que a exclusão de um evento pago deixa (`comissoes_ops.filtro_estorno_orfao`,
predicado único desde a 306). Desde a 306 ele nasce no **primeiro repasse aberto** do vendedor, com o
motivo "Exclusão do evento" e sem copiar as datas da venda; os de antes (151, 211) herdaram o `sale_date` da
venda original, por isso `_pending_reversals_query` lista o órfão **sem filtro de
mês** e `_estornos_do_mes` o resgata no mês corrente — senão um estorno de março sumiria da tela em
abril. **Só o órfão** é resgatado: o **ajuste** do cancelado (linha ± com `original_id`, ainda ligada
ao evento) entra pelo próprio ciclo, e resgatá-lo o mostraria duas vezes. `comissoes_ops.tipo_da_linha`
diz de cada linha se é comissão, ajuste ou estorno, e o motivo sai do prefixo da nota
(`MOTIVOS_AJUSTE_COMISSAO`); Comissões e a Planilha mostram tipo e ciclo. ⚠️ Nos dias 1 a 5, o órfão
novo que caiu no repasse do mês anterior aparece duas vezes na tela de Comissões (no mês anterior, pela
data, e no corrente, pelo resgate); a Planilha o mostra uma vez (dívida no `docs/05`).

### A cascata da DRE Gerencial (`_compute_drg`, `routes.py:351`)

Nesta ordem, e **cada exclusão tem razão**:

`receita_bruta` (só eventos não-permuta e **não-satélite**, para não contar a venda do grupo duas
vezes) → `− impostos` (`DEFAULT_TAX_RATE = 16%`, só sobre eventos `with_invoice`) → `receita_liquida`
→ `− CPV` (cachês do grupo + BV) → `lucro_bruto` → `− marketing` (o cachê das permutas entra **aqui**,
fora do CPV, para não distorcer a margem) → `− comissões` → `− pessoal` → `EBITDA` → `− gastos
extras` → `− gastos recorrentes` → `resultado_liquido`.

**Com cancelado no período (feature 306)**, a cascata ganha quatro parcelas, todas pelo mês do
**cancelamento** e da mesma fonte na API e no Jinja (`cancel_ops.cancelados_do_periodo` →
`totais_cancelamentos`, passadas a `_compute_drg(…, cancelamentos=)` só no Realizado e no Total): o
**retido** soma na `receita_bruta` (linha própria "Retido de cancelamentos", logo abaixo), o **imposto
informado** no ato soma em `impostos` (nunca alíquota × retido), o **BV do retido** soma no `CPV` e a
**comissão do retido** em `comissões`. Os `gastos extras` saem de `dre_ops.gastos_extras_do_periodo`,
sem a devolução de evento cancelado, que já está descontada no retido. A condição é a **quantidade**
de cancelados, nunca o valor: somar `Decimal("0.00")` muda o expoente, e a DRE dos meses sem cancelado
deixaria de sair idêntica à de antes. `retido_cancelamentos` e `n_cancelados` saem sempre; `n_eventos`,
`n_normais` e `n_permutas` não contam o cancelado.

- **Regime: competência pela data do evento** (`start_at`), não pela venda nem pelo recebimento —
  salvo o cancelado, que sai do mês do evento e entra pelo do cancelamento (parágrafo acima).
  Recebimentos previstos (`:602-621`) são informativos de caixa e **não** alteram receita reconhecida.
- **Fator R** (`:481-484`): folha ÷ faturamento; acima de 28% a empresa fica no Anexo III (rótulo 6%),
  abaixo cai para o Anexo V (rótulo 15,5%). São **rótulos de exibição**, não entram em conta.
- **Custo de pessoal** (`_salary_cost`, `:327`): mês cheio → soma real dos `SalaryPayment` se já
  gerados; período fracionado ou mês não gerado → pro-rata do salário vigente ÷ 30. Salários com
  `payment_type == 'comissao'` são excluídos, senão a comissão contaria duas vezes.
- O dashboard calcula três visões: realizado (eventos ocorridos, com custo fixo), projetado (futuros,
  **sem** custo fixo) e total (`:459-462`).

### ISS retido pela cliente (feature 397)

Shopping e associação de lojistas pagam a nota já sem o ISS (em geral 2,5%): o
imposto fica "retido pelo tomador", que o recolhe no lugar da Manto. O dinheiro que entra é menor que
a venda, e a diferença **não é dívida da cliente nem desconto**: é imposto nosso, pago por ela.
Decisão: [o ISS retido mora no comprovante](../decisoes/2026-12-21-iss-retido-mora-no-comprovante.md).

- **Onde mora**: `event_payments.iss_retido`, um valor por comprovante (NULL = sem retenção). Informa-se
  ao inserir o comprovante, ao anexar o arquivo a um PIX que já entrou, ou na correção do comprovante
  (Superadmin). Núcleo: `app/financeiro/iss_retido_ops.py`; escrita só pela porta única
  `cancel_ops.gravar_comprovante_no_grupo`, sob a trava do grupo.
- **A conta do que falta**: `VendaResumo.coberto` = recebido − devolvido + ISS retido, somando o grupo
  inteiro. Saldo, "Quitado", sinal pendente, parcela descoberta, vencimento e o PIX esperado
  (`pix_ops._alvos`) usam o **coberto**; `recebido` e `recebido_liquido` continuam sendo dinheiro.
  Mesma conta na página do evento, na Home, no "A receber de clientes" do Painel Financeiro e na
  situação de recebimento do Dashboard Comercial.
- **Limites** (recusa 400 no campo, nada gravado): o ISS retido da venda inteira não passa de 5% do valor
  dela (`ISS_ALIQUOTA_MAXIMA`, o teto da LC 116/2003); não se informa em cortesia ou permuta, em venda sem
  valor nem em evento cancelado. Valor zero ou vazio é "sem retenção".
- **DRE**: a receita bruta fica cheia. O imposto de cada venda é **o maior** entre a provisão (alíquota ×
  venda, só nas vendas "com nota") e o ISS retido dela: na venda com nota a provisão de 16% já cobre o
  ISS e nada muda; na venda **sem** a marca "com nota", o ISS retido entra como imposto (é imposto pago
  de verdade). `iss_retido` sai sempre no payload, como linha informativa. Como no retido de
  cancelamento, só se soma quando há excesso: somar `Decimal("0.00")` mudaria o expoente da DRE dos meses
  sem retenção.
- **O que não é ISS retido**: desconto à vista ou comercial (corrige-se o valor da venda e guarda-se a
  tabela em `sale_value_gross`), outras retenções (IRRF, INSS, CSRF — fora do escopo) e o campo "ISS
  retido" sim/não dos dados da nota (`nota_iss_retido`, feature 342), que descreve a nota a emitir e não
  entra em conta nenhuma.
- **Fora da conta, de propósito**: o evento cancelado (a régua dele é o retido do cancelamento, invariante
  6) e a comissão (segue sobre a venda cheia).

### Planilha de Pagamentos (`pagamentos()`, `routes.py:1120`)

Une 6 fontes num único `items[]` com formato comum (`type`, `id`, `date`, `amount`, `status`,
`pix_key`, `is_future`): cachês de `EventRole`, salários, desembolsos de gastos, BV, comissões
agregadas por vendedor e contas recorrentes. Duas sutilezas: gastos com `paid_at_creation=True`
**nunca** entram (`:1139`); lançamento recorrente com status `registrado` (débito automático /
assinatura) nunca vira pendência (`:1075-1081`).

**Gasto parcelado (feature 353).** O gasto com parcelas sai do item `expense` (`_pagamentos_gastos_entre` filtra
`~parcelas.any()`) e entra como um item `expense_parcela` por parcela, pela **data da parcela**
(`parcela_ops.parcelas_da_planilha_entre`/`itens_da_planilha`, na API e nos atrasados). A DRE continua somando o gasto
inteiro pela `expense_date` (decisão do dono, 17/11): a parcela muda o caixa, não a competência. A situação do gasto é
derivada das parcelas. ⚠️ A página Jinja de pagamentos (não servida em produção) tem cópia própria do filtro e mostra o
parcelado inteiro.

**Cachê alterado depois do banco (feature 368).** Vaga No banco ou Paga cujo cachê muda, cuja pessoa é
trocada ou tirada, ou que é excluída, pelo card do Casting, pelo "Remover vaga" ou pelo "Editar tudo":
a mudança vale, a situação **não** muda quando a pessoa é a mesma (quem entra numa troca começa Não
pago), e nasce uma linha em `alteracoes_de_cache` na mesma transação. Os Superadmins recebem o aviso no
sino, menos o autor (`urgent` se estava No banco). Quem salvou vê "Este pagamento já estava no banco.
Os Superadmins foram avisados da alteração.". A Planilha traz `alteracoes_pendentes` de **qualquer
mês** e marca o item de cachê com o "era" da pendência mais antiga da vaga. A marca só sai com o
"Conferido" do **Superadmin** (`POST /api/financeiro/alteracoes-de-cache/<id>/conferido`), que nunca
muda valor nem situação. Núcleo único: `app/financeiro/alteracao_cache_ops.py` (foto antes, `registrar`
depois). Decisão: [2026-12-01](../decisoes/2026-12-01-alteracao-de-cache-depois-do-banco.md).

**Só a diferença vai para a Planilha (feature 383).** Na primeira mudança de valor de uma vaga No banco ou Paga,
a vaga guarda em `cache_lancado` o que já foi para a Planilha, e o item de cachê continua com esse valor
(`coalesce(cache_lancado, cache_value)`). O que falta vira um item próprio, `diferenca_cache` (selo "Diferença"):
- **Valor.** O item vale `cache_value` menos o que já saiu (`diferenca_cache_ops.ja_saiu`: o lançado mais as
  diferenças pagas). Há no máximo uma diferença aberta por vaga (índice único parcial). Uma nova mudança refaz
  a aberta. Se o cachê cair abaixo do que já saiu, nenhum item nasce: o cachê mostra "Pago a mais: R$ X" e o
  aviso ao Superadmin diz o mesmo.
- **Aprovação.** A diferença nasce `aguardando_aprovacao`. Nesse estado não soma nos totais (o cartão próprio
  "Aguardando aprovação" mostra o valor), não entra no lote do Cora e não pode ser marcada (409
  `aguardando_aprovacao`). Só o **Superadmin** aprova (`POST /api/financeiro/diferencas-de-cache/<id>/aprovar`,
  com o valor que viu; 409 `valor_mudou`). Aprovar também confere as alterações 368 pendentes da vaga. Se quem
  altera é Superadmin, a diferença já nasce aprovada.
- **Troca, tirada e exclusão.** Trocar ou tirar a pessoa, ou excluir a vaga ou o evento, apaga a diferença
  aberta e limpa `cache_lancado`. O "era" da alteração 368 passa a ser o que já saiu.
- **Custo.** A diferença é caixa, não custo: DRE, custo do evento e teto continuam no `cache_value`.
- **Portal.** O artista vê "Pago em parte" com "R$ X recebidos · R$ Y a receber"
  (`diferenca_cache_ops.recebido_da_vaga`).

Núcleo: `app/financeiro/diferenca_cache_ops.py`, chamado pelo `registrar` da 368. Decisão:
[2026-12-10](../decisoes/2026-12-10-diferenca-de-cache-linha-propria.md).

**O mês de cada item e o que ficou para trás (correção 331).** Cada item pertence a um mês da
planilha: cachê e BV pelo mês do evento, salário e conta recorrente pelo `month_ref`, gasto pela
`expense_date`, comissão pelo mês do **repasse** (o ciclo de outubro é o item de 05/11). Na API, o
mês **atual** (hoje em São Paulo) soma o que está Não pago ou No banco, já vencido, nas planilhas de
`PLANILHA_ATRASADOS_DESDE` (maio/2026) até o mês passado — `atrasados_ops.itens_em_aberto_anteriores`.
Invariantes:
- **A tela traz o item; o banco não muda.** A DRE soma cada custo pela data de origem (cachê e BV
  pelo evento, salário pelo `month_ref` em `_salary_cost`, gasto pela `expense_date`): mover a data
  levaria o custo de um mês para outro. Por isso o atraso nunca chama `_ensure_salary_payments` nem
  `ensure_recurring_entries` dos meses passados — só lê o que existe.
- **É o mesmo item**: sai dos mesmos `_build_*`, com o mesmo id; cachê, gasto e BV filtram pelas
  mesmas funções que o mês (`_pagamentos_roles_entre`, `_pagamentos_gastos_entre`,
  `_pagamentos_bvs_entre`). Marcar pago no mês atual grava no item de origem; a comissão leva o
  ciclo no id.
- **O corte existe por causa de dado velho**: antes de maio/2026 há salários "não pagos" gerados
  por quem abriu janeiro e abril (R$ 104 mil) e comissões de ciclos que nunca passaram pela
  planilha. Mudar o corte é mudar a constante em `app/constants.py`.
- ⚠️ Abrir um mês passado **regera** os salários não pagos dele com id novo (`_ensure_salary_payments`
  apaga e recria os que não têm adiantamento). Quem estava com o mês atual aberto e marca um desses
  salários recebe "Item não encontrado" até recarregar. É anterior à 331; ela só torna o caso mais
  provável (dívida 188 do `docs/05`).

**Lote de Pix do Cora (correção 378).** O Cora recebe Pix em lote como CSV `nome,chave,valor,descricao`
(descrição opcional), até 100 linhas — regra dada pelo assistente do Cora Web em 05/12/2026. A Planilha monta o
arquivo no navegador (`frontend/apps/internal/src/lib/coraCsv.ts`, fonte única do formato). Invariantes:
- **Pago nunca entra; No banco e futuro só entram selecionados.** Sem seleção, o lote é o que está Não pago e
  vencido na lista visível. No banco já foi lançado no banco: exportar de novo é pagar duas vezes.
- **Um Pix por chave**, somado em centavos (nunca somando reais em ponto flutuante).
- **A chave sai no formato do DICT**: telefone `+55…`, CPF e CNPJ só dígitos e com dígito verificador certo,
  e-mail e chave aleatória em minúsculas. O tipo gravado manda; sem tipo (gasto, BV, recorrente), 11 dígitos é
  CPF se o dígito fecha, senão celular. Chave impossível fica de fora e a tela diz quem.
- **Nada do lote muda a situação.** O financeiro marca No banco depois de enviar no Cora.
- O cabeçalho é lido pelo nome da coluna: não se traduz nem se acentua (constituição XV).

**Toda linha da Planilha tem caixa de seleção (correção 387).** A seleção serve ao lote de situação
(`POST /api/financeiro/pagamentos/bulk-action`) e ao lote do Cora. Só a diferença de cachê aguardando
aprovação fica sem caixa (383). Invariantes:
- **O lote usa a mesma função da linha.** O BV passa por `cancel_ops.marcar_status_do_bv`, com o valor que a
  Planilha mostrou (`bv_itens: [{id, valor_esperado}]`); se o BV mudou desde então, ele fica de fora e o aviso
  pede para recarregar. A conta recorrente passa por `_marcar_recorrente` (grava `a_pagar` no lugar de
  `nao_pago`; o "Pago" carimba `paid_at`).
- **Excluir em lote não apaga BV nem conta recorrente.** O BV se remove no evento; a conta recorrente, em
  Gastos recorrentes. O lote pula os dois e diz por quê.

### Valor fechado de cachê por pessoa (feature 401)

Núcleo: `app/financeiro/valor_fechado_ops.py`. Contrato: `specs/401-valor-fechado-de-cache/contracts/api.md`.
Decisão: [combinado no pacote, custo na vaga](../decisoes/2026-12-28-valor-fechado-combinado-no-pacote-custo-na-vaga.md).

**O fluxo.** O Superadmin cria um **pacote** (nome e período, ex. "Natal 2026", 24 a 25/12) e insere cada pessoa com um
valor só, uma observação e as vagas que ele cobre. Vaga vazia marcada escala a pessoa; quem não tem vaga entra por
"Outra função neste evento", que cria a vaga de apoio. O sistema divide o valor entre as vagas. O Financeiro paga um
item por pessoa.

**Invariantes.**
- **A soma das partes é igual ao valor fechado, ao centavo**, enquanto nada foi para o banco. A divisão é proporcional
  ao limite (`cache_cap`) de cada vaga; vaga sem limite pesa a média das outras; sem limite nenhum, partes iguais. O
  dono pode corrigir à mão, e as partes corrigidas viram o peso.
- **O valor fechado nunca muda sozinho.** Evento cancelado, vaga excluída ou pessoa trocada refazem a divisão e geram
  um aviso no pacote. Só a hora extra (374) soma no valor.
- **Vaga coberta recusa cachê e situação por outra porta** (409 `valor_fechado`), para todos os papéis.
- **As vagas da pessoa andam juntas**: Não pago, No banco ou Pago vale para todas, na mesma transação. A Planilha envia
  o valor que mostrou; se mudou, recusa (`valor_mudou`).
- **Depois do banco** só mudam o valor e a observação. A diferença cai inteira na última vaga, e segue a 368 (rastro) e
  a 383 (só a diferença vira item novo).
- **A data do pagamento** é a do último evento da pessoa, ou a data única do pacote. É ela que decide o mês da Planilha;
  a DRE continua pela data de cada evento.
- **A pessoa nunca vê a divisão.** Portal e convite mostram o valor fechado e por quantos eventos ele é.
- Tirar a pessoa ou excluir o pacote não apaga nada: cada vaga fica com a parte dela como cachê.
- Só o Superadmin escreve (papel real). Casting e Financeiro leem, sem limite nem venda.

**Armadilhas.**
- Quem recebe precisa de ficha de artista aprovada (maquiagem e som inclusive).
- O período do pacote só sugere eventos: um evento comum do mesmo dia aparece na lista com o cachê próprio e não é
  marcado sozinho (no Natal de 2026, o corporativo do Thermas).

### Cobrança de material perdido ou danificado (feature 399)

Núcleo: `app/financeiro/cobranca_material_ops.py`. Contrato: `specs/399-cobranca-de-material/contracts/api.md`.
Decisão: [previsto e gravado](../decisoes/2026-12-21-desconto-de-material-previsto-e-gravado.md).

**O fluxo.** Figurino, Casting ou Financeiro registram a cobrança contra a ficha de artista (o que foi,
perdido ou danificado, evento opcional, valor, fotos). Ela fica **aguardando aprovação** e os Superadmins
recebem um aviso interno. O Superadmin confere o valor e **aprova** (cobrança registrada por Superadmin já
nasce aprovada). Aprovada, a pessoa é avisada pelo e-mail da ficha, vê a cobrança no Portal do Artista e o
saldo é quitado por **desconto nos cachês** e/ou **pagamento direto** com comprovante. Regras do dono
(21/12/2026): o valor por cachê é definido em cada cobrança; nada desconta antes de um Superadmin aprovar;
o desconto não espera o "Estou ciente" da pessoa.

**Situação** não é coluna: aguardando aprovação (sem `aprovada_em`), em aberto (aprovada com saldo),
quitada (saldo zero), cancelada (`cancelada_em`). Saldo = valor menos a soma dos lançamentos.

**Invariantes.**
- **A soma dos lançamentos nunca passa do valor da cobrança.** Toda escrita trava a linha da cobrança
  (`FOR UPDATE`) antes de somar; duas marcações simultâneas não descontam duas vezes o mesmo saldo.
- **O desconto previsto não existe no banco.** Enquanto a vaga está "Não pago", ele é calculado a cada
  leitura (`prever`): por pessoa, do cachê mais antigo para o mais novo (a partir de
  `PLANILHA_ATRASADOS_DESDE`), `valor_por_cache` de cada cobrança em aberto (ou o cachê inteiro), sem passar
  do cachê nem do saldo. Só desconta a cobrança aprovada, não cancelada e com a forma "Desconto nos
  cachês" (a de "Pagamento direto" não mexe em cachê); com duas cobranças, a aprovada primeiro desconta
  primeiro. A base é a do item da Planilha: `cache_lancado`, senão `cache_value`.
- **O desconto é gravado quando a vaga sai de "Não pago"** (No banco ou Pago) e apagado quando ela volta.
  Quem grava a situação de uma vaga chama `marcar_caches`: linha e lote da Planilha, e a página do evento.
- **O valor do Pix é o que a tela mostrou.** A Planilha envia o desconto de cada vaga (`desconto_esperado`,
  `role_descontos`); se o servidor calcular outro, recusa (`desconto_mudou`) e nada é gravado. A página do
  evento, que não conhece o desconto, recusa a vaga com desconto previsto (`desconto_material`).
- **O desconto é caixa, nunca custo.** DRE, custo do evento, teto de cachê e comissão leem o `cache_value`
  cheio. Só o item de cachê da Planilha (`amount` líquido, `cache_cheio`, `desconto_material`), o CSV e o
  lote do Cora valem o líquido. O valor recuperado **não entra na DRE** (pendente de decisão do dono).
- **Pagamento direto**: só Financeiro e Superadmin, com comprovante obrigatório, até o saldo, com data até
  hoje. Excluir o pagamento reabre o saldo. Desconto de cachê não se exclui pela cobrança: volta-se a vaga
  a "Não pago".
- **Cancelar** é do Superadmin, com motivo, e não tem volta. O que já foi quitado fica como histórico; o
  que falta deixa de ser cobrado e o desconto previsto some. Excluir só existe enquanto a cobrança aguarda
  aprovação (o autor e o Superadmin).
- **Vaga excluída ou com pessoa trocada depois de descontada**: o lançamento fica na cobrança e solta a
  referência à vaga (`soltar_da_vaga`). O dinheiro já saiu descontado.
- **Auditoria**: registrar, alterar valor ou forma, aprovar, cancelar, excluir, pagamento e exclusão de
  pagamento vão para o log (`entity_type = "cobranca_de_material"`).

**Armadilhas.**
- Cachê com desconto não pode ser marcado "Fora do banco" pela página do evento (a porta recusa). Quem
  paga em dinheiro marca pela Planilha.
- "Ver como" muda o menu, não o papel: aprovar e cancelar leem o papel real do usuário.
- O e-mail de aprovação só sai para quem tem e-mail na ficha; sem e-mail, a pessoa descobre pelo Portal.
- Desconto em salário (CLT) está fora: a cobrança é só contra ficha de artista e só desconta cachê.
- Risco que não é de sistema: descontar de cachê sem um combinado escrito com a pessoa pode ser
  contestado. A tela não exige termo assinado; a ciência do Portal é só um registro de leitura.

### Armadilhas

- ✅ **Hotfix 267c — comissão paga não volta pelo lote.** `liquidar_periodo` mexe só nas linhas
  abertas (`a_pagar`, `no_banco`) e as trava (`with_for_update`); a Planilha mostra o que já foi pago
  num item à parte (`<vendedor>:<AAAA-MM>:pago`, "— pago"). As quatro portas (API e Jinja, individual
  e em massa) passam por `comissoes_ops.liquidar_item_de_comissao`: o item pago só sai de `pago` pelo
  "Não pago" do **Superadmin**, com **motivo** (vai ao histórico de cada evento); em massa e no Jinja,
  nunca. A tela antiga de Comissões (por linha) também não tira de `pago`. Antes, o "Não pago" de um
  item misto devolvia a "a pagar" o que já tinha saído, e a ressincronização o recalculava pela venda
  de hoje — o vendedor aparecia devendo o valor cheio. O valor pago gravado e o lote são da 1e.
- ✅ **Feature 267 fechou os quatro defeitos abaixo.** Hoje a comissão exibida no evento vem de
  `comissoes_ops.comissao_exibida_do_evento` (0 se cancelado → linha real → regra canônica), a
  mesma função na API e no Jinja; e a liquidação, das quatro cópias, vem de
  `comissoes_ops.liquidar_periodo`, que usa a **mesma** expressão de ciclo que monta o item. O que
  segue documentado é o estado ANTERIOR — mantido porque explica o porquê das funções existirem.
  **No cancelado (feature 306)** o número da tela não sai desta função: o detalhe da API não manda
  `kpi` (ele contaria a devolução como custo e o BV cheio) e mostra a comissão do retido, do bloco
  `cancelamento` (`cancel_ops.resumo_cancelado`). O zero continua na função, porque sem ele o fallback
  inventaria a comissão cheia de uma venda que não houve; a tela Jinja do evento cancelado mostra esse
  0 (P-28, dívida no `docs/05`). A linha real ignora a comissão própria do novo 1º dia, marcada na
  passagem (`NOTA_COMISSAO_PROPRIA_DO_DIA`).
- **A comissão tem 4 implementações divergentes.** `routes.py:120` (a completa),
  `app/api/agenda_read.py:245` (`_compute_kpi` — desconta BV mas ignora EducaManto, Loja Virtual e
  `receives_commission`, e usa **2%** de padrão), `app/calendar/routes.py:1752` (idem) e o filtro SQL
  de `comissoes_ops.py:183`. **A tela de detalhe do evento pode mostrar um número que o Financeiro
  nunca vai pagar.**
- **O "mês da comissão" muda conforme quem pergunta** — e isso é um **bug ativo**: a montagem do item
  usa `coalesce(payable_from, sale_date)` (`:1029`) mas a marcação de pago filtra só por `sale_date`
  (`:1245-1247` e `app/api/financeiro_write.py:213-215`). Comissão EducaManto vendida em janeiro com
  evento em março aparece no ciclo de março e, ao ser marcada como paga, atualiza **0 linhas**: o
  botão clica e nada acontece.
- **`set_payment_status` está duplicada linha a linha** entre `routes.py:1206` (108 l.) e
  `app/api/financeiro_write.py:52` (139 l.) — mesma árvore de 6 tipos de item, mesmos textos de
  auditoria com "(API)" no fim. E o docstring de `financeiro_write.py:3` afirma o contrário
  ("Reusa, sem duplicar…").
- **A view Jinja `comissoes()` (`:1603`) não aplica o filtro `_sem_loja_virtual`** que a API aplica
  (`comissoes_ops.py:166`): a tela Jinja lista comissões de Loja Virtual que a tela React esconde.
- **Dois relógios no mesmo módulo:** `dashboard()` usa `datetime.now(TZ_SP).date()` (`:412`) enquanto
  `set_payment_status` grava `paid_at = date.today()` (`:1251`) e `comissoes()` usa `date.today()`
  (`:1607`). Em produção (UTC), depois das 21h de Brasília a data sai um dia à frente.
- **Constantes fiscais moram no meio do arquivo de rotas** (`:258-261`: `DEFAULT_TAX_RATE`,
  `DEFAULT_FATOR_R`, `FATOR_R_RATE_LOW/HIGH`), longe de `app/constants.py`, e nada diz de onde vem o
  corte de 28% nem quando revisar.

### A nota pedida (feature 323)

- **Chip ligado ⇒ a venda tem nota.** Ligar "Precisa de nota fiscal" numa venda sem nenhuma nota cria uma
  `a_emitir` com o valor da venda e "pedida por" — em qualquer porta (criação, "Editar tudo", card Comercial), com
  o evento travado (`estado_da_venda` → `travar_evento`), então o clique duplo não duplica. Núcleo único:
  `app/calendar/pedido_de_nota_ops.acompanhar_pedido`.
- **Desligar exclui só as `a_emitir`, e só na transição** ligado → desligado (a venda que nunca teve o chip pode
  ter nota lançada à mão pelo Financeiro); nota emitida é documento contábil e fica. O Jinja legado
  (`sincronizar_notas`) apaga tudo — divergência registrada, o Jinja não muda.
- **Nota única a emitir acompanha a venda**: enquanto for a única e não tiver arquivo, o valor segue `sale_value`.
- **Cancelado e satélite não ganham pedido** (o cancelado segue a 306; o satélite não tem venda).
- **Um aviso por nota**: depois do commit da venda, `avisar_notas_pedidas` reivindica `aviso_enviado_em` por UPDATE
  condicional e só então manda o e-mail aos Superadmins; falha no envio só loga.
- Os dados da nota são da **venda** (`calendar_events.nota_*`): documento em branco vale o CNPJ (senão o CPF) do
  cliente contratante; documento informado completa o cadastro do cliente só se estiver vazio.

#### Os dados da nota vêm do formulário (feature 342, na branch)

- **Só campo vazio, nunca o chip.** No vínculo formulário → evento (`apply_event_link`),
  `nota_do_formulario_ops.levar_para_o_evento` completa `nota_tomador_doc`, `nota_email`, `nota_referencia` e
  `nota_iss_retido` quando estão vazios. Não liga `with_invoice`, não cria nota, não avisa. Satélite e cancelado
  não recebem.
- **`nota_iss_retido` nulo = ninguém informou.** "Sim"/"Não" da cliente gravam; "Não sei" não. Depois que a
  vendedora salva o bloco, o valor é dela.
- **Pedido de nota exige documento**, na venda ou no cadastro da contratante, quando o pedido nasce ou quando a
  gravação apagaria o documento que existia (`pedido_de_nota_ops.erro_de_documento`). O pedido antigo sem
  documento continua salvando.
- **Município do evento** (`nota_municipio`) é onde o ISS do 17.10 é devido; a sugestão
  (`municipio_sugerido`: formulário, depois endereço) nunca é gravada sozinha. A emissão direta (329) decide
  por `is_outside_sp`, não por este texto.
- **Campo condicional dos formulários**: `campo_visivel` é a régua única do servidor (validação e gravação);
  a tela só esconde.

### O crédito da cliente (feature 400)

O que a cliente já pagou e deixou para outra festa. Nasce num cancelamento ou numa redução, sempre por
decisão de alguém: **recebido maior que a venda nunca vira crédito sozinho**.

- **Divisão livre**: o pago se reparte entre crédito, devolução por PIX e o que fica com a Manto. O
  retido do cancelado é pago − devolvido − crédito.
- **Partida dobrada** em `event_payments` (`origem = 'credito'`): negativo na origem, positivo na festa
  que usou ([decisão](../decisoes/2026-12-22-credito-em-partida-dobrada.md)). Não se edita nem se exclui
  pelas portas de comprovante: o uso sai por "Desfazer".
- **Receita e comissão**: o crédito não é receita nem comissão ao nascer. Conta na festa nova, pela
  venda dela. Se a comissão da festa antiga já foi paga, a diferença sai do próximo pagamento.
- **Validade**: 12 meses, editável. O sistema avisa 30 dias antes. Vencido, nada acontece sozinho: o
  Superadmin prorroga, devolve por PIX ou encerra.
- **Encerrar** transforma o saldo em receita do mês e **gera comissão**, na proporção da venda de
  origem, no primeiro repasse aberto (`source = 'credito_encerrado'`).
- **Quem faz**: Comercial e Superadmin veem, usam e desfazem o uso; criar, prorrogar, devolver e
  encerrar é do Superadmin.

### Invariantes que valem para todo relatório financeiro

1. **Satélites nunca são linha própria.** Venda e comissão vivem só no líder; os cachês entram via
   `_group_cost`. Esquecer o filtro `not e.is_satellite` conta a venda várias vezes.
2. **Permuta/cortesia não gera receita, mas gera custo** — o cachê sai do CPV e entra em Marketing.
3. **BV é repasse a terceiro**, nunca receita.
4. **Loja Virtual não comissiona.**
5. **Comissão paga (ou no banco) é histórico** — nunca reescrita por recálculo.
6. **O cancelado entra pelo que ficou, no mês do cancelamento** (feature 306). O **retido** (pago −
   devolvido do grupo, nunca negativo) entra na receita, o imposto informado nos impostos, o BV do
   retido no custo e a comissão do retido nas comissões — nas DREs Realizado e Total, na API e no
   Jinja, ao centavo (a cascata, acima) —, e o retido soma na Tendência do mês do cancelamento. A venda,
   os cachês e o evento do cancelado não aparecem no mês do evento, e o Projetado não muda. Fonte única
   da DRE, do Dashboard Comercial, de `/admin/desempenho` e da página de Cancelamentos:
   `cancel_ops.cancelados_do_periodo` (pela data de `cancelled_at`, fora a Loja Virtual) sobre o resumo
   em lote `resumos_cancelados`; nenhuma tela refaz a conta. Só o regime `venda` e o `legado` (cancelado
   de antes da 306: comissão 0, imposto 0, BV só o pago) trazem dinheiro; `satelite` e `dia` entram com
   zero e não contam em `n_cancelados`, que conta vendas, não dias — o que a Manto retém do dia cortado
   já está na venda nova do principal, no mês do evento. Cancelado sem venda, sem pago e sem devolvido
   fica fora; o de venda sem pagamento conta (na contagem, no painel e no BV pago do custo). O
   retido conta como venda do **vendedor congelado** (total vendido, Top Vendedores, desempenho, ficha
   da cliente) e a comissão do retido na comissão prevista do **beneficiário congelado**; ticket médio,
   eventos fechados e desconto concedido contam só venda viva.
7. **A devolução de cancelado nunca é gasto na DRE.** `dre_ops.gastos_extras_do_periodo` (a conta única
   da API e do Jinja) tira dos gastos extras toda devolução ligada a evento cancelado, de qualquer
   regime — a do dia cortado e a lançada antes do ato inclusive —, porque ela já está descontada no
   retido; a multa ao elenco e a devolução de evento vivo continuam gasto. A devolução é reconhecida por
   categoria + evento + aprovação (`cancel_ops.filtro_devolucao`), nunca pelo tipo de destinatário, que
   a tela edita. Ela nasce como Gasto Extra **aprovado** e a pagar e fica **travada** nas seis portas de
   Gastos Extras: valor, data, categoria, vínculo e exclusão só mudam pelo "Alterar devolução" (409
   `devolucao_travada`, `gastos_ops.GastoLockedError`); nome, PIX e descrição são livres, e o estado de
   pagamento é da Planilha.
8. **Comissão do cancelado = cheia × retido ÷ venda, com teto na cheia** — e, no EducaManto, a
   **comissão do vendedor** = valor congelado × retido ÷ venda, com teto no valor (feature 338: o ato
   congela `educamanto_seller_id`/`educamanto_seller_commission`; a trilha do vendedor se reconcilia
   numa chamada própria, no ato, em `reaplicar_cancelado` e na troca de vendedor; o valor no
   cancelado não muda pelo card — 409 `cancelado` para todos)
   (`comissoes_ops.comissao_do_retido`, pela mesma conta de proporção do BV, `quote_ops.bv_que_acompanha`:
   retido a um centavo da venda vale a cheia). A cheia tem uma definição só, `comissao_cheia_do_evento`:
   o portão do beneficiário (Loja Virtual, sem beneficiário, `receives_commission` falso ou
   cortesia/permuta → 0) sobre `_base_da_comissao`, o corpo intocado de `_event_commission` — a comissão
   do evento vivo não mudou número. A **taxa** do ato fica congelada e não acompanha a padrão das
   Configurações; só a correção da taxa do próprio cancelado a troca. A reconciliação
   (`reconciliar_comissao_do_cancelado`) mantém, por beneficiário, Σ(a pagar + no banco + pago) = alvo —
   a comissão do retido para o beneficiário congelado, 0 para todo outro com linha viva no evento: a
   `a_pagar` mais antiga recebe a falta no lugar, sem mudar de data, e as outras são canceladas; sem
   `a_pagar`, nasce uma linha de ajuste (±, `original_id` = a paga que ela acerta, o motivo de
   `MOTIVOS_AJUSTE_COMISSAO` no começo da nota) no **primeiro repasse aberto** de quem recebeu
   (`primeiro_repasse_aberto`: nos dias 1 a 5, o mês anterior, se ele ainda tem ali linha que abre
   ciclo; senão o corrente; nunca reabre ciclo liquidado). A sincronização (`_sync_commission_payment`)
   relê `cancelled_at` e não toca linha de evento cancelado, e nunca toma um ajuste (nem a comissão
   própria marcada na passagem) por "a comissão do evento".
9. **BV do retido.** O BV a pagar do cancelado vale BV cheio congelado × retido ÷ venda, com teto no
   cheio — calculado na leitura, nunca gravado; zero some da Planilha. BV pago ou no banco **nunca é
   reescrito nem escondido**, em regime nenhum: fica pelo valor pago (`event_cancellation_bvs.paid_amount`,
   gravado no ato ou quando a Planilha o marca) e, desfeito o pago, volta ao proporcional. Fonte única:
   `cancel_ops.bv_da_planilha` (Planilha nova e antiga, resumo e custo da DRE). Na **Planilha** o BV
   fica no mês do **evento**; na **DRE**, entra no mês do cancelamento. Marcar BV, nas duas Planilhas,
   passa por `cancel_ops.marcar_status_do_bv`, que trava o evento antes do acréscimo: valor esperado
   diferente → 409 `valor_mudou`; BV que não está a pagar → 409 `bv_nao_esta_a_pagar`. A multa ao elenco
   não mexe no BV, e corrigir a venda ou a taxa não muda o BV cheio congelado.
10. **Congelado: nada se recalcula da venda viva.** No ato, `event_cancellations` guarda venda, cheia,
    taxa, custo de cachês da EducaManto (`commission_cost`), beneficiário, vendedor, nota e imposto, e
    `event_cancellation_bvs`, recebedor, PIX e BV cheio de cada BV. Pago e devolvido **nunca** são
    congelados: são lidos ao vivo, somando os ids do grupo por consulta (`cancel_ops.ids_do_grupo`,
    nunca `leader.satellites`), para que corrigir comprovante ou devolução refaça as contas. Toda
    correção do Superadmin refaz retido, comissão e BV do retido na mesma transação, a partir do
    congelado (`reaplicar_cancelado`; na aba Comercial e nos acréscimos, `recongelar_do_comercial`
    recalcula a cheia pelos insumos congelados); o comprovante não recalcula a cheia, para que
    Configurações mudadas depois do ato não alcancem o cancelado. Trocar o vendedor passa o retido e a
    comissão do retido ao novo; o antigo devolve o que recebeu, no primeiro repasse aberto dele.
11. **ISS retido pela cliente cobre a venda, mas não é dinheiro nem desconto** (feature 397). O que
    falta de uma venda é **venda − (recebido − devolvido + ISS retido)**; "recebido" continua sendo só o
    que entrou no caixa, em toda tela e relatório. A receita não diminui e a comissão não muda (seguem
    sobre a venda cheia). Regra completa na seção "ISS retido pela cliente", acima.
