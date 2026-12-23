---
data: 2026-12-21
situacao: vigente
feature: "399"
dominio: financeiro
---

# O desconto de material no cachê é previsto na leitura e só é gravado quando o cachê sai de "Não pago"

## Contexto

O dono pediu, em 21/12/2026, um jeito de cobrar da equipe o material perdido ou danificado ("a
coordenadora minha, ela perdeu um figurino, aí nós queremos cobrar dela... ou descontar nos próximos
cachês, ou fazer ela pagar de forma integral"). Ele escolheu o desconto por valor fixo a cada cachê,
aplicado sozinho pelo sistema até quitar.

O cachê futuro de uma pessoa muda o tempo todo: ela é trocada, a vaga é excluída, o evento é
cancelado, o valor sobe ou desce (368, 383). Um desconto reservado em cada cachê futuro teria de
acompanhar todas essas portas, e as que escapassem deixariam saldo preso em vaga que não existe mais.

Há um segundo risco, de dinheiro: o Financeiro copia o valor da Planilha para o Pix. Se o desconto
mudar entre a tela carregar e o clique, o Pix sai com um valor e o sistema grava outro.

## Decisão

- O desconto tem dois estados. **Previsto**: enquanto a vaga está "Não pago", ele é calculado a cada
  leitura (`cobranca_material_ops.prever`), do cachê mais antigo para o mais novo, e não existe no
  banco. **Gravado**: uma linha em `cobranca_material_lancamentos`, criada quando a vaga sai de "Não
  pago" (é aí que o valor do Pix fica decidido) e apagada quando ela volta.
- Toda porta que grava `EventRole.payment_status` passa por `cobranca_material_ops.marcar_caches`
  (linha e lote da Planilha, página do evento). Quem marca envia o desconto que a tela mostrou; se o
  servidor calcular outro, recusa com 409 `desconto_mudou` e nada é gravado. Porta que não conhece o
  desconto (a página do evento) recusa a vaga com desconto previsto, com 409 `desconto_material`.
- O desconto é caixa, nunca custo. DRE, custo do evento, teto de cachê e comissão continuam lendo o
  `cache_value` cheio; só o item de cachê da Planilha de Pagamentos e o lote do Cora valem o líquido.

## Alternativas descartadas

- **Reservar o desconto em cada cachê futuro ao aprovar a cobrança** — cada troca de pessoa, exclusão
  de vaga, cancelamento e alteração de cachê teria de refazer as reservas; a 368 e a 383 mostraram
  quantas portas mexem numa vaga.
- **Baixar o `cache_value` da vaga** — falsificaria o custo do evento, a DRE e o teto de cachê, e
  apagaria o valor combinado com a pessoa.
- **Lançar o desconto como gasto negativo ou receita** — o valor recuperado entraria na DRE sem o dono
  ter decidido se ele é receita; ficou fora (dívida registrada no `docs/05`).

## Consequências

- Porta nova que grave a situação de pagamento de uma vaga tem de chamar `marcar_caches`; gravar
  `payment_status` direto deixa a cobrança sem o lançamento e o saldo errado.
- Vaga com lançamento gravado que é excluída ou troca de pessoa: o lançamento fica (o dinheiro já
  saiu descontado) e solta a referência à vaga (`soltar_da_vaga`).
- A ordem dos descontos previstos muda quando a agenda muda. O número que vale é o do momento em que
  o cachê sai de "Não pago"; antes disso o Portal e a Planilha dizem "previsto".
- Custo: cada leitura da Planilha e do Portal recalcula a previsão das pessoas com cobrança em aberto.
- Armadilha: as telas Jinja antigas da Planilha e do evento não mostram o desconto (não são servidas
  em produção).

## Fontes

- `docs/03`, entrada 399.
- `specs/399-cobranca-de-material/spec.md`, `research.md` e `contracts/api.md`.
- `app/financeiro/cobranca_material_ops.py` (`prever`, `marcar_caches`, `anotar_itens`,
  `soltar_da_vaga`), conferido na branch `399-cobranca-de-material`.
