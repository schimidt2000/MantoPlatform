---
data: 2026-12-28
situacao: vigente
feature: "401"
dominio: financeiro
---

# O valor fechado é combinado no pacote; o custo continua no cachê de cada vaga

## Contexto

No Natal o dono fecha um valor por pessoa, não por festa: "Pensamos em um valor fechado levando em conta o
deslocamento […] Não dá pra ser tão direto tipo… fez 10 casas e agora fez 3, aí só faz o proporcional". O sistema só
tinha cachê por vaga, com limite por vaga e um item por vaga na Planilha. Em 2025 os R$ 54.450 do Natal foram pagos por
uma planilha à parte, e os eventos ficaram sem custo.

## Decisão

- O valor combinado mora em `valores_fechados_pessoas.valor` e só muda por ato do Superadmin (e pela hora extra da
  374, que soma). O sistema divide esse valor e grava a parte de cada vaga em `event_roles.cache_value`.
- Quem lê custo (DRE, margem do evento, histórico) continua lendo `cache_value`, sem conhecer o pacote. Só três coisas
  perguntam pelo pacote: quem pode mexer no cachê da vaga, como a Planilha paga e o que a pessoa vê.
- A situação de pagamento não é gravada no pacote: sai das vagas, que andam juntas.

## Alternativas descartadas

- **O pacote como gasto extra, com as vagas sem cachê**: o custo do evento e a margem ficariam zerados, que é o defeito
  do Natal de 2025, e o desconto de material (399) e a diferença depois do banco (383) teriam de ser refeitos.
- **O dono digitar o cachê de cada vaga**: é o que ele não conseguia fazer. São 63 vagas, várias acima do limite, e a
  pessoa veria no Portal valores que ninguém combinou com ela.
- **Gravar o teto autorizado da vaga (339) com a parte dela**: o teto sobreviveria ao pacote e valeria para quem
  entrasse na vaga depois.

## Consequências

- Toda porta nova que grave `cache_value`, `talent_id` ou `payment_status` de uma vaga chama
  `valor_fechado_ops` (`recusar_cache_diferente`, `ressincronizar` ou `soltar`). Quem esquecer deixa a soma das partes
  diferente do combinado; a leitura do pacote e da Planilha refaz a divisão, mas o custo do evento fica errado até lá.
- A parte de uma vaga não é um valor combinado com ninguém: nunca aparece no Portal nem no convite.
- Quem somar cachês do Portal precisa contar o valor fechado uma vez só, pelo `id` dele.

## Fontes

- `docs/03`, entrada 401 · `specs/401-valor-fechado-de-cache/spec.md` e `contracts/api.md` ·
  `app/financeiro/valor_fechado_ops.py`.
