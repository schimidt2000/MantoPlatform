# Dinheiro e autorização — Checklist: Feature 399 (cobrança de material)

**Propósito**: testar a escrita dos requisitos de dinheiro (desconto previsto × gravado, saldo,
concorrência), de autorização por endpoint e de texto por superfície, antes do implement
**Created**: 2026-12-21
**Feature**: [spec.md](../spec.md) · [plan.md](../plan.md) · [contracts/api.md](../contracts/api.md)

**Nota**: gerado pelo `/speckit-checklist`. Os itens CHK012 em diante avaliam o que está **escrito**
na spec e no plano, não o código. Marcado = o requisito está escrito, claro e coerente.

## Portões da Manto (fixos — constituição, §Portões de Qualidade)

- [x] CHK001 `cd frontend && npm run typecheck` limpo (três SPAs)
- [x] CHK002 `ruff check` limpo nos arquivos Python tocados; `ruff format` só em arquivo novo
- [x] CHK003 `verify_399.py` verde contra o espelho `manto_399`, escrita conferida por conexão separada, um cenário que falha
- [x] CHK004 Tela aberta de verdade; Portal em viewport mobile
- [x] CHK005 Migration manual criada e aplicada no espelho (`models.py` mudou); aditiva, sem ensaio destrutivo
- [x] CHK006 `scripts/validar_startcommand.py` — não se aplica: o `startCommand` não muda
- [x] CHK007 Gate de RBAC declarado em todo endpoint novo/alterado e linha em `docs/01` §4.3
- [x] CHK008 Docs por fonte única: `docs/01`, `docs/02`, `docs/03`; `docs/regras-de-negocio/financeiro.md` e `portal-do-artista.md`; nota em `docs/decisoes/`; `docs/05`
- [x] CHK009 Nível 1: `/speckit-converge` sem gaps
- [x] CHK010 Texto novo (tela, e-mail, erro da API) revisado pelo Princípio XV, lido na tela aberta
- [ ] CHK011 Antes de "em produção": `git status` limpo, `git log -1` = cabeçalho do `docs/03`, sonda `/api/`

## Completude dos requisitos de dinheiro

- [x] CHK012 A fórmula do saldo está escrita com todos os termos (valor, descontos gravados, pagamentos diretos)? [Completeness, Spec §FR-015]
- [x] CHK013 A ordem de distribuição do desconto previsto está definida para cachês (data do evento) e para cobranças concorrentes (aprovação mais antiga primeiro)? [Completeness, Spec §FR-007, Casos de borda]
- [x] CHK014 Está definido o momento exato em que o previsto vira gravado e o que o desfaz? [Clarity, Spec §FR-009]
- [x] CHK015 Estão listados todos os lugares que devem mostrar o valor a pagar em vez do cachê cheio (linha, totais, exportação, lote do Cora)? [Completeness, Spec §FR-008]
- [x] CHK016 Estão listados todos os relatórios que devem continuar no cachê cheio (DRE, custo do evento, teto, comissões)? [Completeness, Spec §FR-012]
- [x] CHK017 A base do desconto (o item de cachê da Planilha, sem o adicional de viagem) está declarada? [Clarity, Spec §Premissas]
- [x] CHK018 Todas as portas que marcam o pagamento de uma vaga têm comportamento definido (linha, lote, página do evento)? [Coverage, Spec §FR-009; plano R5]
- [x] CHK019 O tratamento contábil do valor recuperado está declarado, ainda que como exclusão? [Assumption, Spec §Fora de escopo, §Premissas]

## Limites e casos de borda

- [x] CHK020 Há requisito para o desconto nunca passar do cachê nem do saldo, inclusive com duas cobranças no mesmo cachê? [Edge Case, Spec §FR-007, §FR-011]
- [x] CHK021 A linha a pagar R$ 0,00 tem comportamento definido (marcável, fora do lote)? [Edge Case, Spec §História 2 cenário 5]
- [x] CHK022 Está definido o que acontece com o desconto gravado quando a vaga muda depois (valor, pessoa, exclusão, cancelamento do evento)? [Coverage, Spec §FR-013, Casos de borda]
- [x] CHK023 Está definido o caso da pessoa sem cachê a pagar? [Edge Case, Spec §Casos de borda]
- [x] CHK024 A interação com a diferença de cachê (383) está escrita nos dois sentidos (a diferença não é descontada; o desconto conta como quitado)? [Consistency, Spec §FR-012, Casos de borda]
- [x] CHK025 O valor mínimo ao reduzir o total de uma cobrança parcialmente quitada está definido? [Edge Case, Spec §História 5 cenário 4]
- [x] CHK026 A reabertura da cobrança quitada (desconto desfeito, pagamento excluído) está escrita? [Recovery, Spec §FR-015]

## Concorrência e coerência entre tela e banco

- [x] CHK027 Há requisito para a divergência entre o desconto que a tela mostrou e o que vale agora, com o resultado esperado (recusa, nada gravado)? [Clarity, Spec §FR-010]
- [x] CHK028 O requisito de marcações simultâneas é mensurável (soma nunca passa do valor)? [Measurability, Spec §FR-011, §SC-003]
- [x] CHK029 O plano declara a ordem das travas e a releitura depois de travar? [Completeness, plano R5]
- [x] CHK030 A aprovação em dobro (dois Superadmins) tem resposta definida? [Coverage, contracts/api.md]
- [x] CHK031 Está definido o que a tela faz depois da recusa no lote (quais linhas ficaram de fora e por quê)? [Clarity, contracts/api.md — a mensagem do `skipped` não nomeia as pessoas; aceitável, a Planilha recarrega. Fechado em 21/12: o comportamento ficou escrito no `docs/02`, entrada da Planilha, "Feature 399"]

## Autorização

- [x] CHK032 Cada endpoint novo e alterado tem os papéis escritos? [Completeness, Spec §RBAC]
- [x] CHK033 A diferença entre quem vê a lista e quem vê o histórico de lançamentos e os comprovantes está escrita? [Clarity, Spec §FR-017]
- [x] CHK034 As ações que mudam com a situação da cobrança (alterar, excluir, cancelar) têm quem e quando? [Completeness, Spec §FR-004, §FR-018; contracts/api.md]
- [x] CHK035 O acesso do Portal é definido como "dono do recurso", com a resposta para id alheio? [Clarity, Spec §FR-019, §História 4 cenário 4]
- [x] CHK036 O acesso aos arquivos (fotos × comprovantes) está definido por papel? [Completeness, Spec §RBAC; plano R9]
- [x] CHK037 Há cenário de verificação que deve falhar para cada fronteira de papel (aprovar, cancelar, ler, Portal)? [Coverage, Spec §Verificação cenários 2, 12, 14, 17]
- [x] CHK038 O efeito do "Ver como" (impersonação) sobre aprovar e cancelar está escrito? [Gap — segue o padrão do financeiro: as rotas leem o papel real; registrar no `docs/01` §4.3. Fechado em 21/12: escrito no `docs/01` §4.3 e na dívida 319 do `docs/05`]

## Texto e comunicação

- [x] CHK039 Os nomes que aparecem na tela estão fixados (página, selo da Planilha, botões principais)? [Clarity, Spec §Premissas, §Histórias]
- [x] CHK040 O tom de cada superfície está declarado (interno operacional, Portal cordial, e-mail)? [Consistency, Spec §FR-022; plano, linha XV]
- [x] CHK041 O que a pessoa cobrada **não** vê está escrito (aguardando, fotos, comprovante, nomes da equipe)? [Completeness, Spec §História 4 cenário 1; contracts/api.md]
- [ ] CHK042 O texto do e-mail de aprovação está escrito na spec? [Gap — fica para o implement, com revisão do dono antes do deploy. Em 21/12 o texto está escrito em `app/email_service.py` (`send_cobranca_material_email`) e foi mostrado ao dono; segue aberto até ele dizer que pode]
- [x] CHK043 O aviso interno tem destinatário e gatilho definidos? [Completeness, Spec §FR-005]
- [x] CHK044 O risco jurídico do desconto sem combinado escrito está declarado como premissa, sem a spec escrever texto jurídico? [Assumption, Spec §Premissas, §Fora de escopo]

## Dependências e premissas

- [x] CHK045 A dependência da migration (head de onde desce) e o risco de reencadear estão escritos? [Dependency, Spec cabeçalho]
- [x] CHK046 A exceção do banco de verificação (espelho próprio) está justificada? [Assumption, plano §Rastreamento de complexidade]
- [x] CHK047 O que fica de fora está listado de modo que o implement não cresça (salário, inventário, DRE, Jinja)? [Scope, Spec §Fora de escopo]
