# Plano de implementação: 369 — Frentes por ocasião

**Branch**: `369-frentes-por-ocasiao` · **Spec**: [spec.md](spec.md) · **Data**: 2026-12-01

## Resumo

A lista das frentes mora num lugar só (`MARKETING_FRENTES`, `app/constants.py`) e na tabela
`marketing_frentes` (FK de `calendar_events.frente` e `marketing_calendario.frente`). Todo o resto — painel,
calendário, metas, atribuição (351), seletor da aba Comercial — itera essa lista. A troca é:

1. constantes (frentes e prefixos);
2. migration de dados (`f369a1b2c3d4`, sobre `f363a1b2c3d4`);
3. `calendar/frente_ops.py`: a sugestão ganha a idade e o tipo do formulário ligado, em Python e em SQL, e a
   origem da sugestão;
4. aba Comercial: o texto diz a origem; o painel cita os prefixos novos;
5. harness (skill `marketing-auditor`, agente `diretor-criativo`) e docs.

## Contexto técnico

- **Python 3.12 / Flask / SQLAlchemy / Postgres**. A sugestão em SQL é uma subconsulta correlacionada em
  `form_responses` (índice em `event_id`): o formulário mais recente do evento, `form_type` e o texto da
  idade tirado do JSON `data` por expressão regular. O JSON é gravado com `ensure_ascii=False` e separador
  `", "` (conferido em produção); a chave é `idade_aniversariante` e o rótulo antigo é
  "Idade a Completar do Aniversariante" (respostas anteriores à 123).
- **Python = SQL** é o invariante (348): o verify compara as duas em todo evento principal.
- **React** (`ComercialSection.tsx`, `PainelFrentes.tsx`): só textos e um campo novo no tipo.

## Constitution Check

| Princípio | Como cumpre |
|---|---|
| II (núcleo em `*_ops`) | a regra fica em `calendar/frente_ops.py`, puro |
| VI (esteira) | Nível 1: migration e dois domínios |
| VII (docs vivas) | nota de decisão + regra do domínio + 01/02/03 |
| VIII (verify) | `verify_369.py` com cenário que deve falhar |
| IX (migration à mão) | escrita à mão, reversível, sem `flask db migrate` |
| XV (texto) | rótulos curtos, "Festa infantil", "sugerida pelo formulário" |

## Estrutura do projeto

```text
app/constants.py                                   MARKETING_FRENTES, MARKETING_FRENTE_PREFIXOS
migrations/versions/f369a1b2c3d4_frentes_por_ocasiao.py
app/calendar/frente_ops.py                         sugestão com formulário, origem
app/api/agenda_read.py                             (sem mudança: já serializa frente_do_evento)
frontend/apps/internal/src/lib/agenda.ts           tipo FrenteDaVenda.sugestao_origem
frontend/apps/internal/src/components/EventDetail/ComercialSection.tsx
frontend/apps/internal/src/components/marketing/PainelFrentes.tsx
.claude/skills/marketing-auditor/SKILL.md · .claude/agents/diretor-criativo.md
specs/369-frentes-por-ocasiao/verify_369.py
```

## Rastreamento de complexidade

| Exceção | Por quê |
|---|---|
| Espelho `manto_369` em vez do `manto_local` | o `manto_local` está em `d334b2c4e6f8` (CRM antigo); refazê-lo apagaria o esquema de outras sessões. Restaurado do dump noturno de 01/12 02h (`f364a1b2c3d4`) |
| Subconsulta com regex no JSON do formulário | não há coluna da idade; criar uma exigiria backfill e mexer no envio do formulário. O verify compara Python e SQL em todo evento |
