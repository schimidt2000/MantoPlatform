---
data: 2026-12-21
situacao: vigente
feature: "396"
dominio: agenda
---

# A agenda mostra quem está fora lendo o RH; folga lançada pelo RH é ausência aceita

## Contexto

Na organização das férias de fim de ano de 2026, o dono pediu: "Seria legal que para Superadmin aparecesse na
agenda de alguma forma marcado os dias que tem gente de folga. No estilo do google quando tem um evento que dura
mais de um dia", e "precisamos marcar tudo isso no sistema para ficar registrado". O RH (feature 363) já guardava
períodos de férias, ausências e dias sem expediente; faltava a agenda enxergar isso, e o RH não conseguia
registrar uma folga combinada sem a pessoa avisar antes (caso da folga do Ruan em 31/12).

## Decisão

- A agenda **não** copia nada para `calendar_events` nem para o Google: lê `GET /api/rh/folgas`, que calcula na
  hora a partir de `rh_ferias_lancamentos`, `rh_ausencias` e `rh_dias_sem_expediente`. Só o Superadmin real lê
  (mesmo gate do RH).
- "Fora" é o que o ponto já trata como dia coberto: período de férias vivo, ausência aceita de dia inteiro (sem a
  `falta` mantida) e dia sem expediente. A leitura nunca leva o motivo.
- Folga lançada pelo RH é uma `Ausencia` `combinada` que já nasce `aceita`, decidida pelo RH. Não é tipo novo de
  férias e não consome saldo; folga que desconta é período de férias.

## Alternativas descartadas

- **Criar eventos de dia inteiro no Google Agenda** — o sync trataria como evento (vagas, convites, e-mail para
  artista) e as férias vazariam para quem vê o calendário da empresa.
- **Tabela nova de folgas** — duplicaria a ausência combinada, que já abona o dia no ponto; exigiria migration.

## Consequências

- Toda escrita do RH invalida a chave `["rh", ...]` no front; a agenda pendura as folgas nela e se atualiza sem
  código a mais.
- Mudar o que conta como "dia coberto" no ponto (`ponto_calculo`) pede mudar `folgas_ops.no_periodo` junto.
- Ausência de meio período e a visão Lista ficaram de fora (spec 396).

## Fontes

- `docs/03`, entrada 396.
- `specs/396-folgas-na-agenda/spec.md` · `app/rh/folgas_ops.py`.
