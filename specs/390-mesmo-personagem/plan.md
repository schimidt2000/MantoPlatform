# Plano de implementação: 390 — "É o mesmo personagem"

**Branch**: `390-mesmo-personagem` · **Spec**: [spec.md](spec.md) · **Data**: 2026-12-16

## Resumo

A faixa "Vaga a mais" (339) ganha uma segunda ação. O servidor calcula, para cada evento, os nomes do título
que têm mais ocorrências que vagas **ocupadas** ("nomes novos") e os devolve no payload: no `dados` da faixa e
no `sobrando` do card. Escolhido um nome, `POST /api/roles/<id>/mesmo-personagem` renomeia a vaga marcada, tira
a vaga vazia do mesmo nome (evento do Google), troca a ficha de figurino quando existe ficha do nome novo, limpa
a marca e fecha o aviso do nome antigo pela mesma porta da 339. Sem migration, sem Google, sem e-mail.

## Contexto técnico

**Linguagem/Versão**: Python 3.11 (Flask + SQLAlchemy); TypeScript + React 18 (Vite)

**Dependências principais**: as de sempre; nada novo.

**Armazenamento**: PostgreSQL; colunas existentes de `event_roles` (`character_name`, `sobrando_desde`,
`figurino_sheet_id`, `figurino_done_at`) e de `notifications`. **Sem migration.**

**Verificação**: `specs/390-mesmo-personagem/verify_390.py` contra `manto_local`; `npm run typecheck`; tela no
Browser pane (390 px e desktop).

**Restrições**: o evento de teste do verify é `source="platform"` e futuro (o sync do Google não o alcança);
nunca seedar vaga com nome inventado em evento do Google (CLAUDE.md §4).

**Escala/escopo**: 0 tabelas; 1 endpoint novo; 2 campos novos no payload do evento (`dados.nomes_novos` e
`dados.vaga_id` na faixa; `sobrando.nomes_novos` no card); 2 componentes React tocados.

## Decisões

1. **Núcleo em `app/calendar/titulo_ops.py`** (mesmo módulo da 339: conta do título, marca, fechamento do
   aviso). Duas funções novas: `nomes_novos_do_titulo(event)` e `assumir_nome_do_titulo(event, role, nome, …)`.
2. **"Nome novo" = ocorrências no título > vagas ocupadas com aquela chave**, excluídas as chaves que têm vaga
   marcada como sobrando (o nome que saiu não é candidato de si mesmo). Assim a vaga vazia criada pelo sync
   (evento do Google) não esconde o nome (História 2), e o nome já atendido por outra pessoa some (cenário 6).
3. **Grafia gravada** = a do título (`parse_characters`), a mesma que o sync grava quando cria a vaga.
4. **Fechar o aviso**: depois de renomear e limpar a marca, se ainda há vaga marcada do nome antigo,
   `resolver_sobra(nome antigo)` decide (a faixa continua, com a contagem viva); se não há,
   `encerrar_vaga_sobrando(event.id, chave antiga)`. `resolver_sobra` sozinho não basta: ele sai cedo quando o
   nome antigo já não tem vaga marcada.
5. **Figurino**: ficha cujo `character_name` casa por minúsculas com o nome novo (o mesmo `figurino_by_name` de
   `event_ops`); se existe e é outra, a vaga passa a ela e `figurino_done_at` volta a `NULL`.
6. **Recusa = 409 com motivo** (FR-008): vaga sem marca, nome que não é mais "novo", evento cancelado (pela
   `trava_do_cancelado`) ou ensaio. `ValueError` no ops, `json_error(msg, 409)` na view.
7. **RBAC**: `_can_casting()` (Casting + Superadmin), já existente em `agenda_write.py`.
8. **Faixa**: o aviso é por personagem; a ação renomeia a primeira vaga marcada (por id). Com várias, a faixa
   continua e a próxima toque resolve a seguinte (contagem viva da 339).

## Constitution Check

| Princípio / seção | Como o plano cumpre |
|---|---|
| I. Reutilizar | `contar_personagens`, `chave_do_nome`, `_vagas_do_nome`, `_remover_vazia`, `_log`, `resolver_sobra`, `encerrar_vaga_sobrando`, `_can_casting`, `trava_do_cancelado`, `_event_detail_json`; hook no padrão de `lib/casting.ts` |
| II. Padrões | type hints, docstring pt-BR com o porquê; `ruff check` nos tocados |
| III. Camadas | ops puro (autor e relógio por parâmetro); view só RBAC + chamada + serialização; `agenda_write` já importado |
| IV. Não quebrar | aditivo: campos novos opcionais no payload; a faixa sem nomes novos fica igual |
| V. UI com feedback | botão com loading; erro do servidor na faixa; TanStack Query `setQueryData` |
| VI. Esteira | Nível 1 (endpoint novo); spec, plano, tasks, verify |
| VII. Living Spec | spec com clarify antes do código |
| VIII. Verify antes | `verify_390.py` escrito e rodado vermelho antes do núcleo |
| IX. Dinheiro | não toca valor |
| X. Mobile-first | tela interna, mas o dono usa no celular: conferir em 390 px |
| XI. Motion | sem animação nova |
| XII. Combobox | lista curta (nomes novos, normalmente 1): botões, não combobox |
| XIII. RBAC | `POST /api/roles/<id>/mesmo-personagem`: Casting, Superadmin; linha em `docs/01` §4.3 |
| XIV. Efeito externo | nenhum: sem Google, sem e-mail |
| XV. Texto | interno operacional: "É o mesmo personagem", "<Pessoa> passa a ser <NOVO>" |
| Stack / Deploy | sem migration, sem `startCommand` |

## Estrutura do projeto

```text
specs/390-mesmo-personagem/{spec.md, plan.md, tasks.md, verify_390.py, checklists/requirements.md}
app/calendar/titulo_ops.py                         # nomes_novos_do_titulo, assumir_nome_do_titulo
app/api/agenda_write.py                            # POST /roles/<id>/mesmo-personagem
app/api/agenda_read.py                             # dados.nomes_novos/vaga_id; sobrando.nomes_novos
frontend/apps/internal/src/lib/agenda.ts           # tipos
frontend/apps/internal/src/lib/casting.ts          # useMesmoPersonagem
frontend/apps/internal/src/components/EventDetail/AvisosDoEvento.tsx   # botão na faixa
frontend/apps/internal/src/components/EventDetail/EventHeader.tsx      # liga o hook
frontend/apps/internal/src/components/EventDetail/CastingSection.tsx   # atalho no card (P2)
```

## Rastreamento de complexidade

Uma exceção ao Princípio VIII: os verifies rodaram no espelho próprio `manto_390` (dump de 16/12), não no
`manto_local`, que está atrás da `main` (sem `users.talent_id`) e quebra o `create_app()`. Mesmo caminho da
385 e da 387.
