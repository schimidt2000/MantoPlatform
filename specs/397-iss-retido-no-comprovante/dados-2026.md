# 397 — O que preencher em produção (ISS retido de 2026)

**Situação**: lista para depois do deploy. **Nada foi escrito em produção**; os números abaixo foram
lidos do banco em modo somente leitura em 21/12/2026 (produção em `f392a1b2c3d4`, ainda sem a coluna).

**Como preencher** (pela tela, quando o dono mandar): evento → aba **Comercial** → bloco
**Comprovantes de pagamento** → **Editar** no comprovante indicado → campo **ISS retido** → **Salvar**.
Corrigir comprovante já lançado é ação de **Superadmin**. O valor recebido não muda.

Depois de cada um, o bloco tem de mostrar **Quitado ✓** e "Recebido X + ISS retido Y de Z" (menos nos
dois casos da tabela 2, que seguem com saldo de verdade).

## 1. Vendas que fecham com o preenchimento

| Evento | Venda | Recebido | Falta hoje | Comprovante (valor) | ISS retido a informar | Nota no sistema | Marcado "com nota"? |
|---|---|---|---|---|---|---|---|
| #1490 | R$ 186.220,00 | R$ 181.564,50 | R$ 4.655,50 | 578 (R$ 125.698,50) | **R$ 3.223,04** | nº 30, R$ 186.220,00 | sim |
| | | | | 579 (R$ 55.866,00) | **R$ 1.432,46** | | |
| #1533 | R$ 35.715,00 | R$ 34.822,12 | R$ 892,88 | 580 (R$ 34.822,12) | **R$ 892,88** | nº 32, R$ 35.715,00 | sim |
| #1327 (grupo com #1328) | R$ 46.640,00 | R$ 45.474,00 | R$ 1.166,00 | 581 (R$ 45.474,00) | **R$ 1.166,00** | não anexada | **não** |
| #1321 (grupo com #1322 e #1323) | R$ 44.800,00 | R$ 43.680,00 | R$ 1.120,00 | 582 (R$ 43.680,00) | **R$ 1.120,00** | não anexada | **não** |
| #1243 | R$ 45.063,00 | R$ 43.936,42 | R$ 1.126,58 | 583 (R$ 21.968,21) | **R$ 563,29** | nº 6, R$ 45.063,00 | **não** |
| | | | | 584 (R$ 21.968,21) | **R$ 563,29** | | |
| #1572 | R$ 75.000,00 | R$ 73.125,00 | R$ 1.875,00 | 585 (R$ 73.125,00) | **R$ 1.875,00** | nº 35, R$ 75.000,00 | sim |
| #1539 | R$ 3.085,71 | R$ 3.008,57 | R$ 77,14 | 575 (R$ 3.008,57) | **R$ 77,14** | nº 31, R$ 3.085,71 | sim |
| #1326 | R$ 27.000,00 | R$ 26.325,00 | R$ 675,00 | 477 (R$ 12.825,00) | **R$ 675,00** | não anexada | **não** |

Soma do ISS retido das oito vendas: **R$ 11.588,10**. Em todas, o que falta é exatamente 2,5% da venda.

Como o valor foi repartido quando há dois comprovantes:

- **#1490**: 2,5% do bruto de cada pagamento (R$ 128.921,54 e R$ 57.298,46, que somam a nota).
- **#1243**: metade em cada (dois pagamentos iguais).
- **#1326**: tudo no 477. O 476 é R$ 13.500,00 redondo (metade da venda, sem desconto); o 477 é a outra
  metade menos R$ 675,00.

## 2. Parcelas já pagas de vendas que seguem em aberto

| Evento | Venda | Comprovante (valor) | ISS retido a informar | Como fica depois |
|---|---|---|---|---|
| #1504 (grupo com #1505, #1506 e #1552) | R$ 150.000,00 em 4 parcelas (30 + 40 + 40 + 40 mil) | 588 (R$ 38.250,00) | **R$ 1.750,00** | recebido R$ 68.250,00 + ISS retido R$ 1.750,00; **falta R$ 80.000,00** (as duas parcelas de 10/01 e 30/01/2027). O 587 (R$ 30.000,00) fica sem retenção. |
| #1534 (grupo com #1535) | R$ 24.750,00 | 590 (R$ 10.450,00) | **R$ 550,00** | recebido R$ 21.450,00 + ISS retido R$ 550,00; **falta R$ 2.750,00** (ver a pergunta abaixo). O 589 (R$ 11.000,00) fica sem retenção. |

- **#1504**: os R$ 1.750,00 são 2,5% sobre R$ 70.000,00 (as duas primeiras parcelas): a retenção das
  duas veio descontada na segunda. As próximas parcelas devem chegar com R$ 1.000,00 a menos cada; o
  ISS retido delas se informa no próprio "Inserir comprovante".
- **#1534**: a nota nº 38 é de **R$ 22.000,00**, mas a venda está em R$ 24.750,00. Os R$ 550,00 são
  2,5% da nota. Os R$ 2.750,00 que sobram não são imposto: ou a venda foi fechada por R$ 22.000,00
  (aí corrige-se o valor da venda) ou falta mesmo receber. **O dono confere.**

Soma do ISS retido das duas tabelas: **R$ 13.888,10**.

## 3. O que a conferência mostrou além do pedido

- **Cinco das dez vendas não estão marcadas "Precisa de nota fiscal"** (#1327, #1321, #1243, #1326 e
  #1534), embora tenham nota emitida fora ou anexada. Sem a marca, a DRE não provisiona os 16% delas;
  com a 397, o ISS retido informado passa a aparecer como imposto dessas vendas (o mínimo certo), mas a
  provisão completa só volta com a marca. Marcar agora abre a tarefa "nota a emitir" (feature 323) nas
  que não têm nota anexada: melhor anexar a nota junto.
- **O campo "ISS retido" dos dados da nota** (sim/não, da feature 342) está "Não retido" em #1572,
  #1539 e #1504, que tiveram retenção. Ele descreve a nota a emitir e não entra em nenhuma conta; a
  397 não o usa nem o corrige.
- **Três das dez vendas não têm a nota anexada** no sistema (#1327, #1321 e #1326).

## 4. Desconto de 5% à vista (não é ISS)

| Evento | Venda no sistema | Recebido | Falta hoje | O que fazer |
|---|---|---|---|---|
| #1172 | R$ 16.125,00 | R$ 15.318,75 | R$ 806,25 (5%) | corrigir o valor da venda para R$ 15.318,75 (a tabela já guarda R$ 16.125,00) |
| #276 | R$ 1.170,00 | R$ 1.111,50 | R$ 58,50 (5%) | corrigir o valor da venda para R$ 1.111,50 e pôr R$ 1.170,00 como valor de tabela (hoje vazio) |

Desconto é preço menor, não imposto: a receita verdadeira é o que a cliente pagou. Lançar no campo de
ISS retido deixaria receita, imposto e comissão maiores do que foram. Corrigir o valor da venda fecha a
cobrança e mantém o desconto visível (venda × tabela). A comissão já paga não é refeita (é histórico):
foi calculada sobre o valor cheio, cerca de R$ 20 a mais no #1172 e R$ 1,50 no #276.
