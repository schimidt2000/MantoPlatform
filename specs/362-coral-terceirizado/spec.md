# Feature 362 — Coral terceirizado na calculadora de orçamentos

**Branch**: `362-coral-terceirizado` (da `main` `c2e8a5ca`, worktree `C:\tmp\mp362`) · **Created**: 2026-11-24 ·
**Status**: Pronta na branch, sem merge (verify 10/10 no espelho `manto_362`; typecheck limpo; telas conferidas a 390 px) · **Migration**: nenhuma (bloco novo `coral` no JSON `pricing_config` + chave nova
`coral` no payload e no snapshot do orçamento; chave ausente = conta de hoje) · **Nível**: 1 (feature — orçamento,
tela da calculadora e tela de Configurações de Preços) — constituição, Princípio VI

**Input**: pedido do dono (24/11/2026): "Preciso que insira essa possibilidade na calculadora de orçamentos, por
favor. Com o markup de 2,5", depois de calcular um coral de 12 cantores com o fornecedor de coral e o orçamento
técnico do Panda (técnico de som da casa).

## O pedido, nas palavras do dono *(obrigatório)*

Fornecedor do coral (terceirizado):

> 600 por cantor · 3500 valor fixo de produtor + diretor · mínimo 8 cantores · máximo 14 cantores · parte técnica
> ou pela contratante ou por nós

Orçamento técnico do Panda (para o coral):

> 12 Microfones com fio — R$ 100,00 (unitário) · 12 Pedestais de microfones — R$ 40,00 (unitário) · 03 Retornos
> frontais — R$ 180,00 (unitário) · Valor Total Adicional: R$ 2.220,00

## Clarifications

### Session 2026-11-24 (perguntas ao dono antes da spec)

- Q: A parte técnica, quando é nossa, é fixa ou depende do número de cantores? → A: **Por cantor + retornos**:
  microfone R$ 100 + pedestal R$ 40 por cantor, mais 3 retornos de R$ 180. 12 cantores = R$ 2.220 (bate com o
  Panda); 8 = R$ 1.660; 14 = R$ 2.500.
- Q: O markup de 2,5 vale sobre a técnica também? → A: **2,5 em tudo**: (cantores + produtor/diretor + técnica) ×
  2,5.
- Q: O preço muda com a duração do evento (colunas 1h–4h)? → A: "esse valor é por apenas uma apresentação" — **o
  mesmo valor em todas as colunas**; não escala com a duração (nem na duração extra acima de 4h).
- Q: Os cantores contam no adicional noturno, nos coordenadores e no transporte da Manto? → A: **Não, é
  terceirizado**: o coral é um pacote fechado do fornecedor.

## Cenários e Verificação *(obrigatório)*

### História 1 — Vender um coral sozinho (P1)

A vendedora liga "Coral terceirizado", escolhe 12 cantores e "parte técnica por nossa conta".

- **Dado** a tabela padrão, **quando** calcula, **então** o preço é R$ 32.300,00 (R$ 12.920 × 2,5) e é UM valor
  ("por apresentação"), como a Visita Mágica: a mensagem não lista 1h–4h.
- **E** não entra coordenador da Manto, adicional noturno nem técnico de som da fórmula.
- **E** com "parte técnica pela contratante" o preço é R$ 26.750,00 (R$ 10.700 × 2,5) e a mensagem avisa que a
  sonorização do coral é por conta da contratante.

### História 2 — Coral junto com personagens (P1)

- **Dado** um orçamento com personagens avulsos, **quando** o coral é ligado, **então** o preço do coral soma
  depois do markup da fórmula, igual nas quatro durações; acréscimos em %, BV e nota fiscal incidem sobre ele
  (como no produto de tabela); a duração extra (>4h) mantém o coral fixo.

### História 3 — Limites e tabela editável (P2)

- Fora de 8 a 14 cantores o cálculo é recusado com mensagem no campo do coral.
- O Superadmin edita, em Configurações de Preços, cachê por cantor, valor fixo de produção, mínimo e máximo de
  cantores, markup, microfone, pedestal, retorno e quantidade de retornos, e pode desligar o coral.
- "Recalcular" um orçamento salvo com coral reabre o coral com os mesmos cantores e a mesma opção de técnica.

## Requisitos

- **FR-001** O bloco `coral` da tabela de preços nasce com os valores do pedido (600 · 3.500 · 8–14 · markup 2,5 ·
  microfone 100 · pedestal 40 · retorno 180 × 3), default real em código; config salva sem o bloco recebe o
  padrão.
- **FR-002** Preço = (cantores × cachê + fixo de produção + [se técnica nossa] cantores × (microfone + pedestal) +
  retornos × retorno) × markup, em `Decimal`, HALF_UP a 2 casas (Princípio IX).
- **FR-003** O coral entra na conta como **parte fixa**, no mesmo ponto do produto de tabela (depois do markup da
  fórmula, antes de brinde/noturno/técnico/transporte/acréscimos/NF). O personalizado "multiplicador" não o
  multiplica; o "valor final digitado" o substitui (como o produto).
- **FR-004** Coral sem personagens nem produto: sem coordenador, valor único.
- **FR-005** Memória de cálculo mostra a linha do coral com a conta do custo e o markup; a mensagem e o PDF mostram
  o coral no elenco e no investimento.
- **FR-006** O snapshot guarda o coral vendido (cantores, técnica, custo, preço, markup) e o evento criado do
  orçamento enxerga o coral como parte fixa na régua de duração.

## Fora de escopo

- Vaga do coral no evento (o coral é terceirizado: não nasce vaga, não entra no casting nem no teto de cachê).
- Gasto do fornecedor/Panda no financeiro do evento (lançado à mão, como hoje).
- EducaManto (não manda a chave `coral`; conta inalterada).
