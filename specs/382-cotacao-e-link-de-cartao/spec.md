# Feature 382 — Cartão pelo sistema: a cotação sai na hora e o link nasce na venda

**Branch**: `382-cotacao-e-link-de-cartao` (da `main` em `67122d01`) · **Created**: 2026-12-08 · **Status**: Entrega 1 pronta na branch (09/12/2026, sem push); Entrega 2 só especificada ·
**Migration**: Entrega 1 nenhuma (a tabela de taxas mora no `pricing_config`, que já é JSON); Entrega 2 uma,
aditiva (o link de cartão da venda) · **Nível**: 1 (feature: endpoint novo, dois domínios — orçamento e venda do
evento — e, na Entrega 2, integração com a operadora) — constituição, Princípio VI

**Input**: pedido do dono em 08/12/2026, por voz, e três respostas no mesmo dia.

## O pedido, nas palavras do dono

> Os pagamentos que são feitos por cartão, a gente precisa abrir o celular, aí ele vai lá, cria um link e gera.
> Será que não tem como fazer uma integração para gerar pelo sistema, ligado com o InfinitePay? Aí já consegue
> fazer direto a integração por lá, e aí gera, e já dá pra ver se foi pago direto pelo sistema. Às vezes as
> pessoas pedem só uma cotação, quanto ficaria? Aí a gente vai, gera o link, manda pra ela, só pra ela falar,
> não, eu vou pagar no Pix mesmo. Isso já é um trabalho que é meio chato.

Respostas do dono (08/12):

1. "Taxa do cartão sempre repassada para a cliente. Não há parcelas sem juros."
2. "Plano básico, costumo receber no dia seguinte."
3. "Acho que isso deve estar na página da calculadora e na página do evento."

O sintoma de hoje, como a equipe vive: para responder "quanto fica no cartão?", alguém pega o celular, abre o app
da InfinitePay, cria um link de verdade e manda, e a cliente responde que vai pagar no Pix. Quando ela paga no
cartão, o sistema não fica sabendo: o dinheiro aparece dias depois como um repasse sem nome na conta, e o
Financeiro precisa adivinhar de qual venda é (dívida 157 do `docs/05`).

## O que se constrói, em duas entregas

- **Entrega 1 — Cotação do cartão, sem link.** A calculadora de orçamento e a página do evento mostram quanto a
  cliente paga no cartão, de 1x a 12x, e deixam copiar a resposta pronta. Não fala com a operadora, não depende
  de chave e não muda banco. Histórias 1 a 3.
- **Entrega 2 — Link de cartão gerado na venda.** A página do evento gera o link, mostra a situação dele e, quando
  a cliente paga, o pagamento entra sozinho na venda certa. Depende de o dono criar a chave de API da InfinitePay.
  Histórias 4 a 6. Esta spec fixa o comportamento; o plano técnico da Entrega 2 é feito depois de a Entrega 1
  estar em uso.

## Cenários e Verificação

### História 1 — A Comercial responde "quanto fica no cartão?" na tela do orçamento (Prioridade: P1) 🎯

A Comercial gera o orçamento. Na tela do resultado, cada duração (1h, 2h, 3h, 4h) mostra, além do total e do Pix
à vista, o valor no cartão. Ela abre "Ver parcelas", lê a tabela de 1x a 12x e copia a resposta pronta para colar
na conversa. Nenhum link é criado.

**Por que esta prioridade**: é a pergunta que hoje custa um link jogado fora. Resolve o incômodo sem depender de
nada externo.

**Verificação**: cenários 1 a 4 do `verify_382.py` — a conta da cotação ao centavo, contra a tabela de taxas.

**Cenários de aceite**:

1. **Dado** um orçamento com total de R$ 2.000,00 em uma duração, **Quando** a Comercial abre as parcelas dessa
   duração, **Então** vê doze linhas, de "1x de R$ 2.087,69" a "12x de R$ 199,99 (total R$ 2.399,88)", cada uma
   com o total que a cliente paga.
2. **Dado** a tabela aberta, **Quando** ela toca em "Copiar valores do cartão", **Então** a área de transferência
   recebe um texto curto com as opções de parcelamento, pronto para o WhatsApp, e o botão confirma "Valores
   copiados".
3. **Dado** um orçamento com desconto negociado, **Quando** a cotação aparece, **Então** a base é o valor final
   com o desconto negociado, sem o desconto de Pix à vista (o desconto de Pix é só de quem paga no Pix).
4. **Dado** a mensagem de WhatsApp e o PDF do orçamento, **Quando** a cotação é mostrada, **Então** nenhum dos
   dois muda: a cotação é uma resposta à parte, que a Comercial copia quando a cliente pergunta.

---

### História 2 — Na página do evento, a cotação do que falta pagar (Prioridade: P1)

Quem cuida da venda abre o evento. No bloco dos comprovantes, ao lado de "Recebido X de Y — falta Z", há "Quanto
fica no cartão": a cotação já vem calculada sobre o que falta e a pessoa pode trocar o valor (o sinal, uma
parcela, outro valor combinado) para cotar outra quantia.

**Por que esta prioridade**: depois que a venda fecha, a pergunta volta no sinal e no saldo. É o mesmo cálculo,
no lugar onde a cobrança acontece.

**Verificação**: cenários 5 e 6 do `verify_382.py` — a cotação por valor informado e as recusas (valor zero,
negativo, ilegível); conferência de tela na página do evento.

**Cenários de aceite**:

1. **Dado** uma venda de R$ 3.000,00 com R$ 1.000,00 recebidos, **Quando** a pessoa abre "Quanto fica no cartão",
   **Então** a cotação vem sobre R$ 2.000,00 e diz sobre qual valor foi feita.
2. **Dado** a cotação aberta, **Quando** ela digita R$ 900,00 no campo do valor, **Então** a tabela se refaz para
   R$ 900,00 sem recarregar a página.
3. **Dado** um evento quitado, cortesia ou permuta, ou sem valor de venda, **Quando** a pessoa abre a cotação,
   **Então** o campo do valor vem zerado ("0,00") e a tela pede o valor a cotar, sem mostrar conta sobre zero.
4. **Dado** um evento que faz parte de um grupo, **Quando** a cotação abre, **Então** o valor sugerido é o que
   falta da venda do grupo (a mesma conta da cobrança).

---

### História 3 — O Superadmin corrige a taxa quando a InfinitePay muda (Prioridade: P2)

A tabela de taxas (uma por número de parcelas, de 1x a 12x) aparece em "Config. Preços". O Superadmin altera um
percentual e salva; a partir dali toda cotação usa o valor novo.

**Por que esta prioridade**: a operadora muda a tabela sem avisar o sistema. Sem isso, cada mudança de taxa
exigiria uma publicação. Não bloqueia o uso da cotação: a tabela nasce com as taxas de hoje.

**Verificação**: cenários 7 e 8 do `verify_382.py` — gravar a tabela, a cotação seguinte usa a nova, e a recusa
de percentual fora do intervalo.

**Cenários de aceite**:

1. **Dado** a tabela padrão, **Quando** o Superadmin troca a taxa de 3x de 7,01% para 7,50% e salva, **Então** a
   próxima cotação de 3x usa 7,50%.
2. **Dado** o campo de uma taxa, **Quando** alguém digita 0, negativo, 50 ou mais, ou texto, **Então** o sistema
   recusa, aponta o campo e mantém o que estava digitado nos outros.
3. **Dado** uma instalação que nunca gravou a tabela, **Quando** a cotação é pedida, **Então** vale a tabela
   padrão (a do plano "Em 1 dia útil" de 08/12/2026).

---

### História 4 — Gerar o link de cartão na página do evento (Entrega 2, Prioridade: P2)

Na página do evento, quem cuida da venda toca em "Gerar link de cartão", confirma o valor (o que falta, por
padrão) e recebe o link para copiar, junto com a mensagem pronta. O link vale por um pagamento só e tem validade.
O evento passa a listar os links gerados, com a situação de cada um: aguardando pagamento, pago, vencido ou
cancelado.

**Por que esta prioridade**: tira o celular do fluxo e liga o link à venda desde o nascimento.

**Verificação**: cenários do `verify_382.py` da Entrega 2, com a operadora simulada (a trava de ambiente proíbe
chamada real fora da produção).

**Cenários de aceite**:

1. **Dado** uma venda com R$ 2.000,00 a receber, **Quando** a pessoa gera o link, **Então** o link é criado para
   R$ 2.000,00 (a taxa do parcelamento é somada pela operadora no checkout, por conta da cliente), fica listado
   como "Aguardando pagamento" e pode ser copiado.
2. **Dado** um link aguardando, **Quando** a pessoa gera outro para a mesma venda, **Então** o sistema avisa que
   já existe um link aberto e pergunta se quer cancelar o anterior, para a cliente não pagar duas vezes.
3. **Dado** a operadora fora do ar, **Quando** a pessoa tenta gerar, **Então** nada é gravado como link válido e a
   tela diz que não conseguiu falar com a InfinitePay e que pode tentar de novo.
4. **Dado** um ambiente de teste ou cópia local, **Quando** alguém gera um link, **Então** nenhuma chamada sai
   para a operadora.

---

### História 5 — O cartão pago entra sozinho na venda (Entrega 2, Prioridade: P2)

A cliente paga pelo link. O sistema recebe o aviso, confirma com a operadora e registra o pagamento na venda,
pelo valor da venda (sem os juros que a cliente pagou à operadora), na conta InfinitePay. O link passa a "Pago" e
a equipe é avisada no sino.

**Por que esta prioridade**: é o "já dá pra ver se foi pago direto pelo sistema" do pedido, e o fim do repasse
sem nome.

**Verificação**: cenários da Entrega 2 — aviso verdadeiro efetiva uma vez; aviso repetido não duplica; aviso com
segredo errado não efetiva nada (deve falhar); valor pago menor que o do link não quita.

**Cenários de aceite**:

1. **Dado** um link de R$ 2.000,00 aguardando, **Quando** a operadora confirma o pagamento em 6x (a cliente pagou
   R$ 2.214,12), **Então** a venda recebe um pagamento de R$ 2.000,00, com o número de parcelas e o recibo da
   operadora, e o que falta da venda diminui em R$ 2.000,00.
2. **Dado** o mesmo aviso chegando duas vezes, **Quando** o segundo é processado, **Então** a venda continua com
   um pagamento só.
3. **Dado** um aviso que a operadora não confirma na reconsulta, **Quando** ele é processado, **Então** nada é
   registrado na venda e o link continua aguardando.
4. **Dado** o backend fora do ar durante uma publicação, **Quando** o aviso chega, **Então** ele espera na caixa
   de avisos e é processado quando o backend volta (o mesmo caminho da loja, feature 340).

---

### História 6 — O repasse da InfinitePay não vira pagamento em dobro (Entrega 2, Prioridade: P3)

Quando o dinheiro do cartão é transferido da conta InfinitePay para a conta do banco, o aviso de Pix recebido
(feature 318) reconhece que aquele valor já está na venda pelo link e não sugere lançar de novo.

**Por que esta prioridade**: sem isso, a Entrega 2 troca um problema (repasse sem nome) por outro (pagamento
contado duas vezes).

**Verificação**: cenário da Entrega 2 — repasse que bate com link pago não gera sugestão "É esta?" para a mesma
venda.

**Cenários de aceite**:

1. **Dado** uma venda paga por link, **Quando** chega o repasse correspondente no banco, **Então** o repasse é
   tratado como transferência entre contas próprias e o recebido da venda não muda.

---

### Casos de borda

- **Valor pequeno**: a operadora tem valor mínimo por parcela, que ela não publica. A cotação mostra as doze
  linhas e avisa, abaixo de R$ 100,00, que parte das parcelas pode não aparecer no checkout.
- **Arredondamento**: a parcela é arredondada ao centavo **para cima**, como o app da operadora faz (conferido
  pelo dono em 09/12/2026), e o total mostrado é a parcela vezes o número de parcelas. A diferença para a conta
  exata é de centavos e a Manto nunca recebe menos que o valor.
- **Taxa que muda no meio de uma negociação**: a cotação é uma estimativa do dia. A tela e o texto copiado dizem
  que o valor final aparece no checkout no momento do pagamento.
- **Evento cancelado**: a cotação é só leitura e continua disponível; gerar link (Entrega 2) é recusado no
  cancelado, como as demais escritas da tela.
- **Dois toques em "Gerar link"** (Entrega 2): o segundo não cria outro link.
- **Link pago depois de cancelado ou vencido** (Entrega 2): o pagamento confirmado pela operadora nunca é
  descartado; entra na venda e é sinalizado para conferência.
- **Estorno** (Entrega 2): a operadora não oferece estorno por integração. Segue pelo app dela, e a devolução é
  lançada na venda como hoje.

## Requisitos

### Requisitos funcionais — Entrega 1 (cotação)

- **FR-001**: O sistema DEVE calcular, para um valor em reais, o que a cliente paga no cartão de 1x a 12x, com a
  taxa inteira repassada a ela: total = valor ÷ (1 − taxa da parcela); parcela = total ÷ número de parcelas,
  arredondada ao centavo para cima; o total mostrado é a parcela vezes o número de parcelas, para a soma fechar
  com o que a cliente lê (R$ 2.000,00 em 12x: 12 × R$ 199,99 = R$ 2.399,88).
- **FR-002**: A conta DEVE existir em um lugar só. A calculadora e a página do evento usam o mesmo cálculo e a
  mesma tabela de taxas.
- **FR-003**: A tabela padrão DEVE ser a do plano "Em 1 dia útil" da InfinitePay para link de pagamento, lida em
  08/12/2026: 1x 4,20% · 2x 6,09% · 3x 7,01% · 4x 7,91% · 5x 8,80% · 6x 9,67% · 7x 12,59% · 8x 13,42% · 9x 14,25%
  · 10x 15,06% · 11x 15,87% · 12x 16,66%.
- **FR-004**: A tela do resultado do orçamento DEVE mostrar, em cada duração exibida, o acesso à cotação do
  cartão sobre o valor final daquela duração (com o desconto negociado, sem o desconto de Pix).
- **FR-005**: A página do evento DEVE oferecer a cotação no bloco dos comprovantes, sugerindo o que falta da
  venda (a conta da cobrança, que considera o grupo) e aceitando outro valor digitado.
- **FR-006**: A cotação DEVE poder ser copiada como texto pronto para o WhatsApp, com as opções de parcelamento,
  o total de cada uma e o aviso de que o valor final aparece no momento do pagamento.
- **FR-007**: O sistema DEVE recusar valor ausente, zero, negativo ou ilegível com mensagem que aponta o campo,
  sem apagar o que a pessoa digitou.
- **FR-008**: O Superadmin DEVE poder alterar cada taxa em "Config. Preços"; cada percentual aceito fica entre
  0,01 e 49,99 e a tabela tem sempre doze linhas.
- **FR-009**: A cotação NÃO DEVE criar link, falar com a operadora nem gravar nada.
- **FR-010**: A mensagem de WhatsApp e o PDF do orçamento NÃO mudam.
- **FR-011**: A cotação DEVE funcionar no celular a 390 px sem rolagem lateral.

### Requisitos funcionais — Entrega 2 (link)

- **FR-020**: Quem pode inserir comprovante no evento DEVE poder gerar um link de cartão para a venda, com o
  valor sugerido igual ao que falta e editável, maior que zero e nunca acima do que falta.
- **FR-021**: O link DEVE nascer ligado à venda (ao principal do grupo), aceitar um pagamento só, ter validade e
  repassar a taxa inteira à cliente em todas as parcelas, independentemente da configuração geral da conta.
- **FR-022**: O evento DEVE listar seus links com valor, quem gerou, quando, e a situação: aguardando pagamento,
  pago, vencido ou cancelado.
- **FR-023**: O sistema DEVE permitir cancelar um link aguardando e DEVE avisar antes de gerar um segundo link
  aberto para a mesma venda.
- **FR-024**: Nenhum pagamento DEVE ser registrado a partir do aviso sozinho: o aviso é gatilho e a reconsulta à
  operadora é a prova (a regra da loja, feature 205).
- **FR-025**: O pagamento confirmado DEVE entrar na venda pelo valor do link (sem os juros pagos à operadora),
  pela mesma porta de todo comprovante (a trava do grupo e o recálculo do recebido), na conta InfinitePay, com o
  número de parcelas e o recibo da operadora.
- **FR-026**: O registro DEVE ser idempotente por restrição de banco: o mesmo pagamento da operadora nunca entra
  duas vezes.
- **FR-027**: Indisponibilidade da operadora significa "não sei": nada é efetivado nem cancelado, e a
  confirmação é tentada de novo.
- **FR-028**: Fora da produção, nenhuma chamada sai para a operadora (a trava de ambiente que a loja já usa).
- **FR-029**: A Comercial e o Financeiro DEVEM ser avisados no sino quando um link é pago.
- **FR-030**: O repasse da InfinitePay ao banco que corresponde a links pagos NÃO DEVE gerar sugestão de novo
  pagamento para a mesma venda.
- **FR-031**: A chave de API da operadora é segredo de ambiente: nunca trafega pela API, nunca vai para o banco
  nem para o espelho. Sem a chave, "Gerar link de cartão" não aparece.

### Entidades

- **Tabela de taxas do cartão** (Entrega 1): doze percentuais, um por número de parcelas. Mora na configuração de
  preços que já existe; sem tabela nova.
- **Link de cartão da venda** (Entrega 2): a qual venda pertence, valor, identificador que volta no aviso da
  operadora, endereço do link, validade, situação, quem gerou, quando, e o pagamento que ele originou — modelo
  em `app/models.py`, migration à mão, aditiva.

### RBAC

- Entrega 1 — `GET /api/cartao/cotacao` (cotação por valor): COMERCIAL, FINANCEIRO, SUPERADMIN. São os papéis
  que já enxergam o bloco comercial do evento (`show_comercial`); a calculadora é da Comercial e do Superadmin, e
  o Financeiro só chega à cotação pela página do evento. Linha nova em `docs/01` §4.3.
- Entrega 1 — gravar a tabela de taxas: SUPERADMIN, pela porta que já grava a configuração de preços.
- Entrega 2 — gerar e cancelar link: o gate de hoje de inserir comprovante (`can_edit_pagamentos`), mais a regra
  do cancelado. O endereço que recebe o aviso da operadora é público e protegido por segredo, como o da loja.

## Verificação (`verify_382.py`)

Arquivo: `specs/382-cotacao-e-link-de-cartao/verify_382.py`, contra `manto_local` (`DATABASE_URL` de
`.local-db-url`, `FLASK_ENV=development`, `MANTO_SEM_THREADS=1`). Login só por `POST /api/auth/login`; escrita
conferida por conexão separada; limpeza no `finally`.

Entrega 1:

| # | Cenário | O que prova | Deve falhar? |
|---|---|---|---|
| 1 | cotação de R$ 2.000,00 pelo núcleo | doze linhas; 1x = 2.087,69; 12x = 12 × 199,99 (os dois valores lidos no app da operadora); conta exata não sobe | não |
| 2 | cada linha: total × (1 − taxa) devolve o valor ou até 1 centavo por parcela a mais, nunca menos (a parcela arredonda para cima) | a cliente paga a taxa inteira | não |
| 3 | centavos quebrados (R$ 1.234,57) | arredondamento ao centavo, sem `float` | não |
| 4 | `GET /api/cartao/cotacao?valor=2000` como Comercial | 200 com as doze linhas e a base | não |
| 5 | o mesmo como Financeiro e como Superadmin | 200 | não |
| 6 | valor ausente, zero, negativo, texto | 400 com o campo `valor` apontado | **sim** |
| 7 | Superadmin grava a taxa de 3x = 7,50 e cota de novo | a linha de 3x muda; conferido por conexão separada; tabela restaurada no `finally` | não |
| 8 | taxa 0, 50, texto, ou tabela com onze linhas | 400 com o campo apontado; nada gravado | **sim** |
| 9 | Casting pede a cotação; ninguém logado pede | 403 e 401 | **sim** |
| 10 | Comercial tenta gravar a tabela de taxas | 403 | **sim** |
| 11 | limpeza | usuários descartáveis apagados (`roles.clear()` antes); `pricing_config` igual ao de antes | — |

Entrega 2 (cenários escritos no plano dela): gerar link com a operadora simulada; aviso verdadeiro efetiva uma
vez; aviso repetido; segredo errado (**deve falhar**); reconsulta "não sei" retém; valor a mais que o que falta
(**deve falhar**); cancelado recusa (**deve falhar**); repasse que bate com link pago não sugere a venda.

Conferência de tela: resultado do orçamento (as quatro durações, tabela aberta, texto copiado), página do evento
(venda com saldo, venda quitada, evento de grupo) e "Config. Preços" — as três a 390 px e em tela larga.

## Critérios de sucesso

- **SC-001**: Responder "quanto fica no cartão?" leva menos de 15 segundos a partir da tela do orçamento ou do
  evento, sem pegar o celular e sem criar link.
- **SC-002**: A cotação do sistema bate ao centavo com o que o checkout da InfinitePay mostra para o mesmo valor,
  conferida em pelo menos dois valores e três parcelamentos antes de a Entrega 1 ir para a equipe.
  *Conferido em parte (09/12/2026): o dono simulou R$ 2.000,00 no app — 1x de R$ 2.087,69 e 12x de R$ 199,99 —,
  um centavo acima da primeira versão nos dois; a parcela passou a arredondar para cima e bate nos dois. Falta
  um segundo valor e uma parcela do meio.*
- **SC-003**: Zero links criados só para cotar, a partir do aviso à equipe.
- **SC-004** (Entrega 2): Todo pagamento feito por link gerado no sistema aparece na venda certa em até 5
  minutos, sem ninguém lançar à mão.
- **SC-005** (Entrega 2): Nenhuma venda com pagamento contado duas vezes por causa do repasse.

## Fora de escopo

- Pôr a cotação do cartão dentro da mensagem de WhatsApp ou do PDF do orçamento.
- Parcela sem juros, desconto por meio de pagamento no link, cartão de débito, boleto.
- Estorno pelo sistema (a operadora não oferece).
- Link para a loja virtual (já existe, features 205 e 310) e qualquer mudança nela.
- Trocar de operadora ou de plano de recebimento.
- Registrar os juros pagos pela cliente como receita ou a taxa como despesa: a venda conta o valor da venda.
- Calculadora do EducaManto.

## Docs a atualizar

`docs/01` §3 (endpoint) e §4.3 (gate); `docs/02` (resultado do orçamento, página do evento, Config. Preços);
`docs/03` (entrada no topo); `docs/regras-de-negocio/agenda-e-eventos.md` (cotação no bloco dos comprovantes; na
Entrega 2, o pagamento por link e o repasse) e a nota do orçamento em `demais-dominios.md`; `docs/05` (a dívida
157 é quitada pela Entrega 2; registrar o valor mínimo por parcela desconhecido). Na Entrega 2, nota em
`docs/decisoes/` para o link de cartão da venda (identificador próprio, separado do pedido da loja).

Lidos antes desta spec: `docs/00` §4–§6 e §9 · `docs/regras-de-negocio/agenda-e-eventos.md` (invariantes 12 e
12b) · `docs/regras-de-negocio/loja-virtual.md` · decisões "Aviso de pagamento em serviço próprio", "Dinheiro só
pelo `@manto/money`", "Núcleo em `*_ops.py`" e "Variável de ambiente nova nasce com default real" ·
`specs/310-pagamento-loja-virtual/` (o que a pesquisa de 19/10 achou sobre a InfinitePay) · documentação pública
do Checkout da InfinitePay e a tabela de taxas, relidas em 08/12/2026.

## Premissas

- **A fórmula do repasse.** A InfinitePay não publica a conta. A premissa é que a cliente paga o bastante para a
  Manto receber o valor inteiro: total = valor ÷ (1 − taxa). O SC-002 confere isso contra o checkout real antes
  de a equipe usar; se o checkout usar outra conta (valor × (1 + taxa)), troca-se a fórmula, que mora em um
  lugar só. **Confirmada em 09/12/2026** pelos dois valores que o dono leu no app (a outra conta daria R$ 2.084,00
  em 1x), com um ajuste: a parcela arredonda para cima.
- **"Plano básico, recebe no dia seguinte"** é o plano "Em 1 dia útil" da tabela pública. Se a conta estiver em
  outro plano, a tabela se corrige em "Config. Preços", sem publicação.
- **Base da cotação no orçamento**: o valor final da duração, com o desconto negociado e sem o desconto de Pix à
  vista. **Confirmada pelo dono em 09/12/2026** ("valor cheio mesmo").
- **Quem vê**: os papéis que já veem o dinheiro da venda (Comercial, Financeiro, Superadmin).
- **Todas as bandeiras** usam a mesma taxa (é o que a tabela do plano diz).
- **Entrega 2 exige a chave de API.** Sem ela o link aceitaria mais de um pagamento, não venceria e seguiria a
  configuração geral da conta para os juros. O dono gera a chave no painel da InfinitePay e a cadastra no Render;
  o sistema nunca a mostra.
- **Entrega 2: o pagamento conta o valor da venda**, não o que a cliente pagou à operadora com os juros.
- **Validade do link** (Entrega 2): 7 dias, ou até a véspera do evento, o que vier primeiro. **Confirmada pelo
  dono em 09/12/2026** ("essa sua regra de duração está boa").
