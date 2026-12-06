# Regras de preço e de limite Checklist: 375 — "Cliente não informou o horário"

**Propósito**: qualidade dos requisitos de preço (noturno com a caixa), de paridade (sem a caixa nada muda) e do
limite de cachê pelo horário real, para quem revisa antes do implement
**Created**: 2026-12-06
**Feature**: [spec.md](../spec.md)

**Nota**: gerado pelo `/speckit-checklist` a partir da spec e do plano. Os portões fixos são marcados no fim
do implement; os demais itens foram conferidos contra a spec em 06/12/2026.

## Portões da Manto (fixos — constituição, §Portões de Qualidade)

- [x] CHK001 `cd frontend && npm run typecheck` limpo (três SPAs)
- [x] CHK002 `ruff check` limpo nos arquivos Python tocados; `ruff format` só em arquivo novo
- [x] CHK003 `verify_375.py` verde contra o espelho `manto_375`, escrita conferida por conexão separada, um cenário que falha
- [x] CHK004 Tela aberta de verdade (calculadora e "Novo evento"); não há superfície pública
- [x] CHK005 Migration: não se aplica (`models.py` não muda)
- [x] CHK006 `startCommand`: não se aplica (`render.yaml` intacto)
- [x] CHK007 Gate de RBAC: nenhum endpoint novo nem gate alterado; campo novo registrado em `docs/01`
- [x] CHK008 Docs por fonte única: `docs/01`, `docs/02`, `docs/03`; `docs/regras-de-negocio/` (orçamento e agenda); nota em `docs/decisoes/`
- [x] CHK009 Nível 1: `/speckit-converge` sem gaps
- [x] CHK010 Texto novo revisado pelo Princípio XV, lido na tela aberta
- [ ] CHK011 Antes de "em produção": fora desta entrega (sem merge e sem push; o dono decide)

## Completude dos requisitos

- [x] CHK012 A regra de quem soma o adicional com a caixa (avulso, coordenador da fórmula, produto sem noturno embutido) está escrita, e não só "como às 19h"? [Completude, Spec §FR-003]
- [x] CHK013 Está definido o que acontece com um horário enviado junto com a caixa? [Completude, Spec §FR-004]
- [x] CHK014 Os três momentos em que o limite nasce ou é refeito (criação, vínculo, troca de tipo) estão listados? [Completude, Spec §FR-011]
- [x] CHK015 As três portas por onde o horário de um evento existente muda (cabeçalho, "Editar tudo", Google Agenda) estão listadas? [Completude, Spec §FR-013]
- [x] CHK016 O registro da mudança de limite (histórico e aviso) está exigido, com o que ele mostra? [Completude, Spec §FR-014]

## Clareza

- [x] CHK017 "19h ou depois" diz qual horário vale (início, hora de São Paulo) e se as 19h00 em ponto entram? [Clareza, Spec §Premissas]
- [x] CHK018 "O limite acompanha" está quantificado (sobe ou desce o valor do adicional da vaga, nos dois sentidos)? [Clareza, Spec §FR-013]
- [x] CHK019 "Nada muda sem a caixa" está definido de forma conferível (conta, mensagem e o que é gravado, sem chave nova)? [Clareza, Spec §FR-008]
- [x] CHK020 O texto que sai da mensagem está identificado como uma linha só, sem reescrita do resto? [Clareza, Spec §FR-006]

## Consistência

- [x] CHK021 A regra do limite com a caixa não contradiz a de orçamento sem a caixa (nada retroativo)? [Consistência, Spec §FR-011, §FR-012]
- [x] CHK022 "O cachê de quem está escalado não muda sozinho" e "o limite autorizado não é tocado" batem com a regra 339 da nota do domínio? [Consistência, Spec §FR-015]
- [x] CHK023 Venda e comissão aparecem do mesmo jeito na história 2 e no FR-016? [Consistência, Spec §FR-016]

## Critérios de aceite e medição

- [x] CHK024 Cada história tem aceite com números (R$ 150,00 para 3 pessoas; ±R$ 50 por vaga)? [Mensurável, Spec §Histórias 1–3]
- [x] CHK025 Cada FR tem cenário do verify que o prova, e há um cenário que deve falhar? [Rastreável, Spec §Verificação]

## Cobertura de cenários e bordas

- [x] CHK026 Estão cobertos produto com noturno embutido, só coral, personalizado, técnico e maquiador? [Cobertura, Spec §Casos de borda]
- [x] CHK027 Está coberta a vaga sem limite ou que não veio do orçamento, e o evento sem início? [Borda, Spec §Casos de borda]
- [x] CHK028 Está coberta a mudança de horário que não cruza as 19h? [Borda, Spec §História 3, aceite 3]
- [x] CHK029 Está coberta a janela de deploy (tela nova, servidor antigo)? [Borda, Spec §FR-009]
- [x] CHK030 Está dito o que acontece no evento de vários dias (grupo)? [Borda, Spec §Casos de borda — acrescentado nesta revisão]

## Dependências e premissas

- [x] CHK031 As premissas não decididas pelo dono (sem sino ao Casting; Google também ajusta) estão marcadas como premissa e viram pergunta na entrega? [Premissa, Spec §Clarifications, §Fora de escopo]
- [x] CHK032 O que fica de fora (retroativo, duração, calculadora antiga, EducaManto) está listado? [Escopo, Spec §Fora de escopo]
