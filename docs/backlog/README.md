# Backlog — onde estamos

> **Atualizado em** 13/10/2026 à noite (nona rodada, 14/10) · **Fonte das decisões** `docs/specs/PLANO_BACKLOG_SETEMBRO.md`
> (D1–D36 e os blocos de respostas de 06/10 e 13/10) · **Esta pasta** tem um plano por item
> pendente, escrito e revisado por agentes contra o código (`main` em `f6ad283`) e o espelho de 30/09,
> **antes** do `/speckit-specify` de cada um.

## Em uma tela

As dez notas do Google Keep viraram dezessete entregas: **duas em produção**, catorze planejadas e
revisadas, e **dois hotfixes** de defeitos que os agentes acharam em produção. Nenhuma está pela
metade no código. Você respondeu **95 dúvidas em nove rodadas**; todas aplicadas, conferidas e
costuradas entre os planos. **Nenhuma resposta trava as noites 1 a 7**: cancelamento, BV, calculadora,
comissão, pedido de cancelamento e EducaManto estão fechados. O marketing (noite 8) tem **quatro**
abertas, que nasceram da nona rodada; o resto é operação do evento (noite 9) e luminária (noite 10).

| Item | O que você ganha | Tamanho | Migration | Dúvidas | Plano |
|---|---|---|---|---|---|
| 302 | O artista vê no portal o horário final, o ensaio, a maquiagem e a saída | — | — | **em produção** desde 22/09 | `specs/302-…` |
| 303 | O sync não apaga mais evento com venda: marca, faixa + sino, devolver ao Google | — | — | **em produção** desde 01/10 | `specs/303-…` |
| hotfix 1 | Só o Superadmin muda a taxa de comissão; a Comercial só preenche vendedor vazio | P (~5–8) | não | só o seu OK | botão "Hotfix: Comercial muda taxa…" |
| hotfix 2 | Comissão paga não volta mais a "a pagar" com o valor cheio; desfazer só por engano, só o Superadmin | P (~8–10) | não | **liberado** | botão "Hotfix: comissão paga volta…" |
| 1b | Cancelar com devolução; BV e comissão proporcionais ao retido; todos os dias ou só alguns; multa ao elenco; sino ao Casting; saldo negativo do vendedor antigo | G (~258) | 3 tabelas | **nenhuma** | [1b](1b-dinheiro-do-cancelamento.md) |
| 1c | O cancelado some de tudo e se vê na página de Cancelamentos; a tela dele só consulta, menos os dados de venda; o Casting exclui e avisa pelo WhatsApp | M (~77) | não | **nenhuma** | [1c](1c-sinalizar-e-filtrar-cancelados.md) |
| 1d | Idade do aniversariante e telefone da assessoria do WhatsForm entram no evento | P (~9) | não | **nenhuma** | [1d](1d-sinonimos-do-formulario-298b.md) |
| 1e | Comissão auditável: valor pago travado; Pago, No banco, A pagar e a conta de hoje; descontos e saldos com evento e motivo; taxa pela data de venda; EducaManto pela data de realização | M–G (~63; ~55 com o hotfix 2 antes) | 2 tabelas + 4 colunas | **nenhuma** | [1e](1e-comissao-acompanha-a-venda.md) |
| 2a | Pedido de cancelamento com a devolução combinada; faixa só para Comercial e Superadmin; só o Superadmin fecha | M (~89) | 2 colunas | **nenhuma** | [2a](2a-solicitar-cancelamento-pelo-sistema.md) |
| 2b | EducaManto pela plataforma: dias juntos e agrupados, vagas do orçamento (técnicos como presenças sem valor + a vaga paga do fornecedor, como no SHOW), comissão do vendedor = o acréscimo, "precisa ensaio" e **o ensaio compartilhado entre quaisquer eventos** | G (~129) | 5 colunas + 1 tabela | **nenhuma** | [2b](2b-educamanto-tipo-e-equipe-do-musical.md) |
| 3a | O BV chega ao evento sozinho e certo; no evento, em reais ou %, acompanhando a venda; PIX de quem recebe obrigatório | M (~25) | não | **nenhuma** | [3a](3a-bv-do-orcamento-no-evento-099b.md) |
| 3b | Desconto bilateral sobre o total; 5% do PIX automático; acréscimo uma vez e BV sobre tudo; vários dias | G (~106, duas noites) | talvez 1 coluna | **nenhuma** | [3b](3b-calculadora-desconto-e-dias.md) |
| 4a | A comercial confere nome e idade do aniversariante; o elenco que aceitou lê no portal | M (~48) | 3 colunas | 5 abertas | [4a](4a-aniversariantes-no-evento-e-no-portal.md) |
| 4b | A lista do coordenador, escrita uma vez, marcada no celular | G (~80) | 2 tabelas | 7 abertas | [4b](4b-checklist-do-coordenador.md) |
| 4c | Ficha de acessórios, primeira folha de "Imprimir fichas" | M (~36) | 3–4 colunas | 7 abertas | [4c](4c-ficha-de-acessorios-do-show.md) |
| 5a | Até 3 vídeos por luminária, "Recados especiais", recados que não somem | M (~38) | não | 8 abertas | [5a](5a-luminaria-recados-e-varios-videos.md) |
| 6a | "Como conheceu a Manto?" vem da resposta da cliente no formulário (pergunta obrigatória para ela) e chega ao evento; a calculadora não pergunta; filtro por canal na tela Formulários | M (~63) | 4 colunas | 1 aberta · 9 respondidas | [6a](6a-marketing-canal-do-cliente.md) |
| 6b | Canal (opcional) no Gasto Extra de Marketing e a aba "Por canal": formulários → eventos → faturamento, BV no canal parceiro, permutas como canal; R$ só para o Superadmin | G (~84; M + P3 separado) | 1–2 colunas | 3 abertas · 5 respondidas | [6b](6b-marketing-gasto-por-canal-e-desempenho.md) |

**Somando**: ~1.112 tarefas (a 303 inteira teve 148), **126 dúvidas: 95 respondidas, 31 abertas**, 9
migrations numa fila só, 11 noites na ordem recomendada.

## O que os agentes acharam em produção

- **A DRE perde o cachê dos outros dias de uma permuta de vários dias**: o dia que entra no grupo perde
  a marca de permuta e sai das outras linhas (não aparece em lugar nenhum). Hoje não há nenhum caso; fica
  registrado como dívida no 6b.
- **A comissão paga volta a "a pagar" com o valor cheio** (o que você descreveu) — hotfix 2, liberado.
- **A Comercial muda a taxa de comissão e troca o vendedor de qualquer evento** na tela nova — hotfix 1.
- **Comissão em dobro**: o evento 288 tem R$ 137,50 a pagar pela mesma venda já paga no 287. Conferir em
  produção antes do próximo repasse.
- **Não mudar a taxa padrão de comissão nas Configurações** até a regra "taxa pela data de venda" subir.

## O que você faz agora

1. **Dar o OK aos dois hotfixes** (botões nesta conversa).
2. **Responder as próximas** no [`DUVIDAS.md`](DUVIDAS.md), "Responda agora" — as **quatro do
   marketing**, que nasceram das suas respostas de hoje:
   - a resposta da cliente e o canal que a equipe escolheu divergem: qual fica? (6a-Q10);
   - o cachê da permuta pesa em qual canal: "Vi um show da Manto em outra festa" ou um canal novo? (6b-Q6);
   - como a cliente aponta a festa em que viu a Manto? (6b-Q7);
   - o que a aba mostra por permuta? (6b-Q8).
   Depois, operação do evento (4a, 4b, 4c) e luminária (5a).
3. **Conversa sua**: repensar a comissão EducaManto sobre o lucro (1e-Q1, 1e-Q7).

A ordem continua a **A, "dinheiro primeiro"** ([`ENCAVALAMENTO.md`](ENCAVALAMENTO.md)):

| Noite | Sobe |
|---|---|
| 1 | hotfix 1 + hotfix 2 + 1d + 3a |
| 2 | 1b (dá para dividir em duas) |
| 3 | 1c |
| 4 | 3b — desconto e PIX |
| 4½ | 1e |
| 5 | 2a (4c e 5a de carona) |
| 6 | 3b — dias adicionais (constrói o "criar os dias juntos" que o 2b reusa) |
| 7 | 2b |
| 8 | 6a + 6b (canal no gasto) |
| 9 | 4a + 4b + 4c |
| 10 | 5a + 6b (aba "Por canal") |

## Leituras minhas que você pode contestar

- **6a-Q3 = B**: como o orçamento não pergunta mais o canal, a sugestão "Indicação do buffet…" pelo BV
  vale só no evento.
- **6b-Q4**: li a permuta como **custo de um canal** e o seu objetivo como medir o retorno de **cada**
  evento de permuta — daí as três perguntas novas (6b-Q6 a Q8).
- **2b-Q19**: li a sua regra ("um ensaio só = vale para todos; vários associados = cada um os seus
  dias") também para o **musical**, não só para o SHOW de vários dias. O grupo de palcos no mesmo dia
  (corporativo) fica como hoje.
- **2b-Q13**: li a sua resposta como a opção C — o fornecedor entra como **vaga paga** "Técnico de Som",
  uma por dia, igual ao SHOW, ao lado das presenças sem valor. Isso desfez a minha leitura anterior da
  2b-Q6 (pagar o fornecedor como Gasto Extra), que estava errada.
- **1e (premissa 29)**: com a comissão do vendedor já paga e a do responsável ainda não, os 5% descontam
  o valor **pago** ao vendedor (porque, pela 1e-Q9, paga ela não muda mais).
- **3a-Q8**: você disse o caso de a venda **diminuir** (o BV cai junto); li que ele acompanha também
  quando a venda **sobe**, enquanto não foi pago.
- **1e-Q5**: só o **Superadmin** desfaz um pagamento; **2b-Q10 "sim então"** = a recomendada C.
- **1b-Q12 "sim"** = acerta só quando a venda sobe; **1c-Q6** = o botão "Mostrar cancelados" sai de
  todas as telas; **1c-Q10** = no cancelado, só o Casting (e o Superadmin) tira artista da escala.
- **Saíram por já estarem respondidas pelas suas palavras**: nome e PIX obrigatórios no pedido de
  cancelamento; "em confirmação" também no histórico do portal; vendedor trocado depois do repasse não
  move comissão (venda viva); o ensaio do 1º dia cancelado sozinho cai junto.

## Como cada plano foi feito, e o quanto confiar

Cada arquivo segue o [`MODELO.md`](MODELO.md) e registra na seção 11 cada etapa: escrita; conferência de
código; revisão de negócio; crítica de completude; e, a cada rodada de respostas, um agente que aplica,
um revisor que confere se a sua resposta foi seguida à letra (e transforma em pergunta toda decisão de
dinheiro que o agente tentou tomar sozinho) e uma costura entre planos. **Limites**: números do espelho
de 30/09 (recontar em produção antes do specify); linhas de código de `f6ad283`; nenhum plano virou spec.

Ferramentas: `docs/backlog/ferramentas/sql_ro.py` (contagem só de leitura) e
`docs/backlog/ferramentas/gerar_duvidas.py` (regera a lista; a fila fica em `ferramentas/proximas.txt`).

## O que é seu, sem código

- **Teste da 303 comigo** (T143).
- **Conferir o adiantamento de salário** lançado por volta de 11:17 de 01/10.
- **Relançar a venda do evento 1287** (CORP FLORES JARDIM ENCANTADO, 22/10).
- **Avisar a equipe**: apagar no Google um evento com venda não o apaga mais do sistema.
- **Até a 1b subir**: reter à mão a comissão de evento marcado.
- **Criar a pergunta "Como você conheceu a Manto?"** nos formulários comum e corporativo.
- **Criar à mão as vagas do Jundiaí** (1321); **caso 1246** (extrato e PIX de R$ 940,00); **reclassificar
  o Google Ads de 14/07** para "Marketing".

## Estado do repositório

- `main` local está **um commit à frente** do GitHub (`f6ad283`, a nota "303 em produção").
- Esta pasta e o `PLANO_BACKLOG_SETEMBRO.md` **não estão commitados**; commit só quando você pedir.
- Nenhum código do sistema alterado desde o deploy da 303.
