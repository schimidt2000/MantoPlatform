---
data: 2026-11-25
situacao: provisória
feature: "363"
dominio: outro
---

# Férias em dias corridos, com saldo por lançamentos, e só o RH lança

## Contexto

O dono pediu o controle de férias junto do ponto: "Normalmente, para a maioria das pessoas, são 30 dias de
férias a cada um ano trabalhado. Eu preciso marcar quais foram os dias de férias tirados. Esses dias faltados
podem ser descontados das férias." Ele também avisou que ainda vai definir a regra de férias. Não existia data
de admissão em lugar nenhum do sistema.

## Decisão

- Férias contam em **dias corridos**. O direito é `ferias_dias_por_ano × anos completos desde admitido_em`
  (as duas colunas em `users`; faltando uma, a pessoa não tem controle de férias).
- O saldo é o direito mais a soma dos lançamentos vivos de `rh_ferias_lancamentos`, que levam o sinal: período
  tirado e falta descontada são negativos; ajuste de saldo, o que o RH informar. Lançamento não se edita:
  remove-se (o registro fica) e lança-se outro.
- Só o RH lança. A pessoa vê o próprio saldo e os lançamentos. Falta se desconta uma a uma, por escolha do RH.

## Alternativas descartadas

- **Dias úteis** — o costume do "30 dias por ano" é em dias corridos, e feriado no meio das férias conta.
- **Saldo gravado em coluna** — envelheceria a cada lançamento removido; a soma é barata.
- **A pessoa pedir férias pelo sistema** — fica para depois; o dono pediu controle, não fluxo de aprovação.
- **Reduzir o direito automaticamente pela quantidade de faltas** — é o que a CLT prevê para quem é
  registrado, mas o dono pediu o desconto falta a falta.

## Consequências

- A nota é **provisória** porque o dono ainda vai definir a regra de férias. O modelo por lançamentos com sinal
  aguenta a mudança: regra nova troca a conta do direito, não os registros.
- Para quem é registrado em carteira, a CLT veda descontar falta das férias (art. 130, §1º). Levantado ao dono
  em 25/11/2026, sem resposta ainda (dívida 252 do `docs/05`).
- Férias tiradas antes de o sistema existir entram por período antigo ou por ajuste de saldo com motivo; sem
  isso o saldo nasce errado.
- Dia sem expediente não consome férias; recesso que deva consumir é lançado como férias, pessoa a pessoa.

## Fontes

- `docs/03`, entrada 363.
- `specs/363-ponto-digital/spec.md` (FR-036 a FR-043) e `data-model.md` (§Férias).
- `app/rh/ferias_ops.py`.
