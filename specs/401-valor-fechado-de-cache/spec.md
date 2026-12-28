# Feature 401 — Valor fechado de cachê por pessoa (Natal e outras datas especiais)

**Branch**: `401-valor-fechado-de-cache` (da `main`, `1938d997`, worktree `C:\tmp\mp401`) · **Created**: 2026-12-22 ·
**Status**: Confirmada em 28/12/2026 (seção "Decisões") · **Migration**: sim, aditiva (`f401a1b2c3d4`) · **Nível**: 1 (feature: migration, tela nova, agenda + financeiro + portal) —
constituição, Princípio VI

## O pedido

Dono, 21 e 22/12/2026, montando a logística do Natal: "não tem como colocar esses valores todos no sistema da forma
como ele é hoje. Precisamos implementar algo para que eu consiga colocar tudo isso no sistema." E sobre a conta:
"Pensamos em um valor fechado levando em conta o deslocamento, como no ano passado. […] Não dá pra ser tão direto
tipo… fez 10 casas e agora fez 3, aí só faz o proporcional."

## O que o Natal de 2026 mostra

- **O combinado é por pessoa, não por vaga.** 18 pessoas com valor fechado, R$ 34.100 no total; faltam o Panda (som)
  e a maquiagem (sugestão de R$ 1.750 por 7 makes). Fonte: `C:\tmp\natal-2026\artefato\dados.js`, constante `FECH`.
- **Um valor cobre várias casas, funções e dois dias.** Dornelles: R$ 5.000 por 4 casas no dia 24 e 1 no dia 25.
  Will: R$ 2.300 por Papai Noel numa casa no dia 24, coordenar a Minnie e ser Papai Noel em outra no dia 25.
  Matheus: R$ 2.300 por coordenar duas casas em Bertioga no dia 24, fazer a Minnie e coordenar no dia 25.
- **O valor embute o que a tabela não mede**: deslocamento (Débora, R$ 2.000 "com transporte", cerca de 230 km;
  Sarah, R$ 1.300 até a Fazenda Boa Vista), espera entre casas (Jesus e Grinch) e dirigir o carro da equipe.
- **Tem gente sem vaga própria no evento.** Coordenador e motorista acompanham casas que venderam só o Papai Noel
  (regra do dono: onde há ajudante que dirige, não precisa coordenador; onde não há, alguém vai sem ter sido
  vendido).
- **O combinado não segue a contagem de casas.** A casa das 22h de Santana de Parnaíba foi cancelada e o dono
  renegociou à mão (Will de 3.000 para 2.300, Diogo para 1.100). Nenhuma regra automática chegaria nesses números.
- **Em 2025 saiu da planilha, não do sistema**: uma linha "Visitas Mágicas" por pessoa em "Pagamentos Manto"
  (13 pessoas + maquiagem, R$ 54.450). O sistema ficou sem o custo desses eventos.

## Por que o sistema de hoje não comporta

O cachê mora na vaga (`event_roles.cache_value`), limitado por vaga (`cache_cap`, `teto_autorizado`), e a Planilha de
Pagamentos gera **um item por vaga**. Lançar o Natal assim obriga o dono a inventar a divisão de cada valor fechado
entre as vagas, uma a uma, passando do limite em várias delas, criando vaga para quem não foi vendido, e ainda
deixa o Financeiro com cinco linhas para pagar um Pix só. A pessoa, no Portal, veria cinco valores que ninguém
combinou com ela.

## O desenho proposto

**A ideia central: o combinado é do pacote, o custo continua na vaga.** O dono informa um valor por pessoa; o
sistema grava a divisão nas vagas dessa pessoa. Tudo o que hoje lê o cachê da vaga (DRE, custo e margem do evento,
histórico do talento, exportação do elenco) continua lendo o mesmo campo, sem saber do pacote. O pacote só muda
duas coisas: **quem pode mexer no valor** e **como ele é pago e mostrado**.

### 1. Criar o valor fechado

- Tela nova, "Valores fechados" (onde fica no menu: plano; pela regra da 367 é aba de um item existente).
- O Superadmin cria um **pacote**: nome ("Natal 2026") e o período (24/12 a 25/12). A tela lista os eventos vivos
  do período com o elenco escalado; ele marca os que entram. Evento fora do período pode ser acrescentado à mão
  (ensaio pago junto, por exemplo).
- A lista de **pessoas** nasce de quem está escalado nos eventos marcados. Para cada uma: o **valor fechado**, uma
  **observação** livre ("com transporte", "dirige cerca de 230 km", "com espera") e, por evento, se ela participa.
- **Pessoa que vai sem vaga** (coordenador, motorista, som, maquiagem): o dono acrescenta a pessoa ao evento ali
  mesmo, escolhendo a função. O sistema cria a vaga de apoio no evento, marcada como criada pelo pacote. A vaga
  aparece no evento como qualquer outra de apoio, para o Casting, o figurino e o Portal saberem que a pessoa vai.
- Pessoa ainda sem nome ("Cantor 1", "Coordenador da Rosa") não entra no pacote: entra quando for escalada. O
  pacote avisa "2 vagas dos eventos deste pacote estão sem pessoa".
- O pacote pode ser criado **depois** dos eventos, enquanto os cachês não foram para o banco (o Natal de 2026
  aconteceu antes de a feature existir).
- **Vaga vazia também entra.** Em 28/12/2026 quase todas as vagas dos dias 24 e 25 estavam sem pessoa, porque o
  Casting esperou os valores. Marcar uma vaga vazia para a pessoa a escala ali, na mesma gravação. O convite por
  e-mail só sai se o evento ainda não aconteceu.

### 2. A divisão entre os eventos (rateio)

- O valor fechado de cada pessoa é dividido entre as vagas dela no pacote e gravado no cachê de cada vaga. A soma
  das vagas é sempre igual ao valor fechado, ao centavo (a sobra do arredondamento vai para a última vaga).
- **Regra padrão**: proporcional ao valor de tabela de cada vaga (o limite que a vaga já tem); vaga sem
  limite entra com peso igual à média das outras, ou todas iguais se nenhuma tiver. Assim o show pesa mais que a
  visita, e Bertioga mais que o Tatuapé, sem o dono digitar nada.
- O dono pode **corrigir a divisão de uma pessoa à mão** (valores por evento que somem o fechado). Divisão corrigida
  não é refeita sozinha.
- A divisão é refeita quando muda o valor fechado, quando um evento entra ou sai do pacote e quando a pessoa entra
  ou sai de um evento do pacote. O valor fechado **nunca muda sozinho**: evento cancelado só redistribui o mesmo
  valor entre os que ficaram, e a tela avisa "A casa das 22h saiu. O valor do Will continua R$ 3.000." para o dono
  decidir.
- A divisão passa do limite da vaga quando precisar: quem cria o pacote é o Superadmin, o único que ultrapassa o
  limite. O teto autorizado da vaga (339) **não** é gravado: a autorização é do pacote, e um teto gravado
  sobreviveria a ele e valeria para quem entrasse na vaga depois.

### 3. Convivência com o cachê por vaga

- Vaga dentro de um pacote mostra, no card do Casting e no "Editar tudo", "Valor fechado · Natal 2026" no lugar do
  campo de cachê, com link para o pacote. Tentar salvar cachê nela é recusado com o motivo (409 próprio), para
  todos os papéis: o valor se muda no pacote.
- Vaga com cachê já lançado à mão, **Não paga**: ao entrar no pacote o valor antigo é substituído pela divisão. A
  tela nunca a marca sozinha: mostra "cachê de R$ X" ao lado dela, e o dono marca se quiser.
- Vaga **No banco ou Paga** não entra em pacote: a tela diz qual e por quê. (Quem já recebeu por fora, o dono
  desconta no valor fechado e escreve na observação.)
- Tirar a pessoa de uma vaga do pacote, trocar a pessoa ou excluir a vaga: a vaga sai do pacote, a divisão da
  pessoa é refeita, o valor fechado fica. Quem entra no lugar começa sem cachê e fora do pacote.
- Eventos do mesmo período com gente **fora** do pacote seguem com cachê por vaga, normalmente. Uma mesma pessoa
  pode ter vagas dentro e fora (um evento corporativo no dia 23, por exemplo).
- **Desmarcar uma casa** da pessoa desfaz o que o pacote fez ali: a vaga de apoio criada por ele é excluída, a vaga
  vazia que ele preencheu volta a ficar vazia, e quem já estava escalado continua escalado, sem cachê.
- **Tirar a pessoa ou excluir o pacote** não apaga nada: as vagas voltam ao cachê por vaga **com o valor da
  divisão**, e a escala fica. Recusado se algo já foi para o banco.

### 4. Pagamento

- Na Planilha de Pagamentos, a pessoa aparece **uma vez**: um item "Valor fechado", com o nome do pacote, o valor
  fechado, a observação e a lista dos eventos (data e título) ao abrir. As vagas cobertas deixam de sair como itens
  de cachê (mesmo caminho do gasto parcelado da 353: o item de origem sai, o item novo entra).
- A data do item é a do **último evento** do pacote para aquela pessoa; "futuro" enquanto esse evento não terminou.
- Marcar o item (Não pago, No banco, Pago) marca todas as vagas cobertas, na mesma transação. A situação das vagas
  é derivada do item; ninguém marca vaga de pacote separadamente.
- No lote de Pix do Cora entra como uma linha por pessoa, descrição "Natal 2026" (a soma por chave da 378 já junta
  com o que mais ela tiver a receber).
- **Depois de No banco ou Pago**, mudar o valor fechado segue as mesmas regras do cachê da vaga: o Superadmin
  altera, fica o rastro (368) e, se subiu, só a diferença vai para a Planilha como item próprio (383). A mudança
  cai inteira na **última casa** da pessoa, para nascer uma linha só; as outras partes não mudam.
- O desconto de material perdido (399) continua valendo: ele é calculado por vaga e o item mostra o líquido.

### 5. Custo, margem e DRE

- Nada muda nas contas: o custo de cada evento é a soma dos cachês das vagas dele, que agora inclui a parte de
  cada valor fechado. A DRE segue por competência pela data de cada evento (um pacote que atravessa dois meses
  divide o custo entre eles pela divisão).
- O detalhe do evento mostra, para quem vê custo, quais cachês vêm de valor fechado.
- A tela do pacote mostra o que o dono olha hoje na planilha: total fechado, total por tabela (soma dos limites),
  venda dos eventos do pacote e "Venda menos cachês" (sem transporte e outros gastos, que não são do pacote).

### 6. O que a pessoa vê (Portal do Artista e convite)

- No Portal, os eventos do pacote aparecem na agenda e no histórico como hoje, **sem valor por evento**. No lugar
  do cachê, cada um mostra "Valor fechado · Natal 2026", o valor combinado e quantos eventos ele cobre. Nos totais
  do histórico, o valor fechado entra uma vez.
- O convite (e-mail e Portal) dos eventos do pacote mostra "Valor fechado do Natal 2026" no lugar do cachê do
  evento. Nunca mostra a divisão: ela é conta interna.

### 7. Quem pode

| Ação | Quem |
|---|---|
| Criar, alterar e excluir pacote; informar e alterar valor fechado; corrigir a divisão | Superadmin (papel real; "Ver como" não conta) |
| Ver o pacote e os valores | Superadmin, Casting e Financeiro (os três já veem cachê), somente leitura. Venda e margem: só o Superadmin |
| Ver e marcar o item na Planilha, exportar o lote | Financeiro e Superadmin, como hoje |
| Ver "Valor fechado" na vaga, sem número | os papéis que hoje veem a vaga e não veem cachê |

Todo ato grava no histórico dos eventos tocados ("Entrou no valor fechado Natal 2026", "Valor fechado de Will
alterado de R$ 3.000,00 para R$ 2.300,00").

### 8. A logística fica fora

Equipes por cor, fila de maquiagem, horário de chegada e saída da sede, figurinos por carro, rota, telefone da
cliente e a página por equipe **não entram nesta feature**. Motivos: é outro domínio (agenda e figurino, não
financeiro), tem outro público (a equipe na rua, com link público) e outra urgência; e o valor fechado resolve
sozinho o que hoje não cabe no sistema. O que esta feature deixa pronto para a outra: o pacote já diz **quais
eventos e quais pessoas** formam a data especial. A logística vira feature própria ("Roteiro do dia especial"),
desenhada a partir das dez páginas montadas à mão neste Natal.

## Requisitos

- **RF-01** O Superadmin cria um pacote com nome e período, escolhe eventos e pessoas e informa um valor fechado e
  uma observação por pessoa.
- **RF-02** A soma dos cachês das vagas cobertas de uma pessoa é sempre igual ao valor fechado dela.
- **RF-03** O valor fechado só muda por ato do Superadmin; nenhuma mudança de evento, escala ou vaga o altera.
- **RF-04** Vaga coberta recusa alteração direta de cachê e de situação de pagamento, com motivo legível.
- **RF-05** A Planilha traz um item por pessoa e pacote, e nenhum item de cachê das vagas cobertas; os totais da
  Planilha não mudam em relação à soma das vagas.
- **RF-06** Marcar o item muda a situação de todas as vagas cobertas na mesma transação.
- **RF-07** DRE, custo e margem do evento saem iguais aos de um evento cujas vagas tivessem os mesmos cachês
  lançados à mão.
- **RF-08** Pessoa sem vaga no evento pode ser incluída pelo pacote, que cria a vaga de apoio.
- **RF-09** Portal e convite nunca mostram a divisão por evento; mostram o valor fechado uma vez.
- **RF-10** Vaga No banco ou Paga não entra em pacote; pacote com item No banco ou Pago não pode ser excluído.
- **RF-11** Evento cancelado ou excluído sai do pacote, a divisão é refeita e o dono é avisado no pacote.
- **RF-12** Mudança de valor fechado depois do banco deixa rastro e manda só a diferença para a Planilha.

## Casos de borda

- Pessoa com uma vaga só no pacote: a divisão é o próprio valor. Vale: é assim que se registra "R$ 1.300 com
  deslocamento" acima do limite, com observação.
- Pessoa com duas vagas no mesmo evento (Gabriel Lara de Rubi e de Ketchup): as duas entram na divisão.
- Todas as vagas da pessoa saem do pacote (cancelaram tudo): o valor fechado fica sem onde pousar. O pacote mostra
  a pessoa em vermelho, o item não vai para a Planilha, e o dono decide (zerar, ou pagar como gasto).
- Evento do pacote que é permuta: a parte dele cai onde o cachê de permuta já cai (marketing, fora do CPV).
- Vaga de presença (239) não recebe parte da divisão.
- A mesma vaga em dois pacotes: recusado.
- Evento agrupado ou de vários dias: cada dia é um evento na divisão; a margem do grupo segue somando os dias.
- Hora extra no dia (374) em vaga coberta: soma no valor fechado da pessoa e na parte daquele evento, pelo mesmo
  caminho de alteração depois do banco quando for o caso.

## Critérios de sucesso

- O dono lança o Natal de 2026 inteiro (todas as pessoas e casas dos dois dias) em menos de 15 minutos, sem abrir evento por evento.
- O Financeiro paga o Natal com um item por pessoa e um arquivo de lote.
- A soma do custo dos eventos do pacote na DRE bate com o total fechado, ao centavo.
- Nenhuma pessoa vê, no Portal ou no e-mail, valor diferente do que combinou.

## Decisões

Em 28/12/2026 o dono respondeu "Fazer a 401 antes" à escolha entre lançar o Natal pela tela de hoje ou construir a
feature. As outras perguntas do rascunho não tiveram resposta expressa: vale a proposta que estava na spec, e
cada uma pode mudar sem refazer o resto.

| # | Pergunta | Decisão | De quem |
|---|---|---|---|
| 1 | Divisão padrão | Proporcional ao limite de cada vaga; partes iguais quando nenhuma tem limite | proposta |
| 2 | Natal de 2026 | O pagamento espera a feature; vaga já paga continua recusada | **dono, 28/12** |
| 3 | Quem cria | Só o Superadmin, pelo papel real | proposta |
| 4 | Data do pagamento | Último evento da pessoa; o pacote aceita uma data única, opcional | proposta, com a data opcional |
| 5 | Pessoa sem vaga | O pacote cria a vaga de apoio no evento | proposta |
| 6 | Maquiagem e som | Entram como pessoas do pacote, se tiverem ficha de artista | proposta |
| 7 | O que a pessoa vê | Só o valor fechado, nunca a divisão | proposta |
| 8 | Nome na tela | "Valor fechado" | proposta |
| 9 | Logística | Feature própria, depois | proposta |

Definidos no plano: o período do pacote só sugere eventos (para incluir um ensaio de outro dia, aumenta-se o
período); o artista confirmado não recebe e-mail quando o valor fechado muda (o dono negocia direto com ele).

## Fora de escopo

- Logística do dia (item 8 do desenho).
- Mudança na tabela de cachê, nos limites por vaga ou na calculadora de orçamento.
- Venda: o que a cliente paga por casa não muda.
- Valor fechado para funcionário de salário (folha) e para fornecedor (gasto extra).
- Sugestão automática do valor fechado a partir de quilômetros ou horas: o valor é negociado, o sistema só guarda.

## O que ler antes do plano

`docs/regras-de-negocio/financeiro.md` (Planilha de Pagamentos, 353, 368, 378, 383, 387) ·
`docs/regras-de-negocio/agenda-e-eventos.md` (limite e teto autorizado, 339, 356, 374) ·
`docs/decisoes/2026-12-01-alteracao-de-cache-depois-do-banco.md` ·
`docs/decisoes/2026-12-10-diferenca-de-cache-linha-propria.md` · `docs/00` §4 e §6 ·
`app/financeiro/routes.py` (`_build_payment_items`, `_pagamentos_roles_entre`) · `app/calendar/teto_ops.py` ·
`app/calendar/casting_ops.py` · `app/talent_portal/portal_ops.py` (`_role_summary`).
