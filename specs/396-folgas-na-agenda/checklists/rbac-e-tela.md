# Checklist: RBAC, privacidade e tela — 396

**Created**: 2026-12-21 · **Feature**: [spec.md](../spec.md)

## RBAC e privacidade

- [x] CHK001 As duas rotas declaram o papel (só Superadmin real) e o cenário que deve falhar? [Spec §RBAC, Verify 6/10]
- [x] CHK002 A leitura da agenda deixa o motivo da ausência de fora? [Spec FR-002]
- [x] CHK003 Está dito que o papel comum nem faz o pedido? [Spec FR-007]
- [x] CHK004 "Ver como" não abre nem fecha as faixas (gate sobre o papel real)? [Plan §Restrições; decisão 2026-11-25-rh-por-funcao]

## Clareza dos requisitos de tela

- [x] CHK005 Está definido o que acontece com período que cruza a virada da semana e do mês? [Spec §Casos de borda]
- [x] CHK006 Está definido o empilhamento quando há mais de uma pessoa fora? [Spec cenário 1.6, FR-003]
- [x] CHK007 Está definido o mês sem evento com folga? [Spec FR-005]
- [x] CHK008 Os rótulos visíveis seguem o tom interno (§XV)? [Plan §Constitution XV]

## Consistência com o RH

- [x] CHK009 A folga lançada pelo RH segue a mesma regra de data e de férias da ausência avisada? [Spec FR-009, research R4]
- [x] CHK010 Está dito que a folga não consome férias e que a folga descontada é um período de férias? [Spec §Premissas]
