<!-- ADAPTADO PARA A MANTO (2026-09-08) — reaplicar após qualquer atualização do Spec Kit; para este
     arquivo o hash em .specify/integrations/speckit.manifest.json deixa de conferir de propósito. -->
# Plano de implementação: Hora extra no dia do evento (374)

**Branch**: `374-calculadora-hora-extra` | **Data**: 2026-12-07 | **Spec**: [spec.md](./spec.md)

**Input**: `/specs/374-calculadora-hora-extra/spec.md`

**Nota**: preenchido pelo `/speckit-plan`. A constituição (`.specify/memory/constitution.md`,
v3+) é lida em tempo de execução — o Constitution Check abaixo é o que ela cobra.

## Resumo

No dia do evento o cliente pede mais tempo. Uma calculadora no evento mostra, em blocos de 30 minutos,
quanto cada pessoa escalada ganha a mais (cachê de 4h da função ÷ 4 × ajuste, de R$ 10 em R$ 10) e
quanto cobrar do cliente (hora extra das funções vendidas × 1,5). O Casting calcula e marca "Elenco
confirmado"; Comercial ou Superadmin aplicam: a venda sobe, nasce a linha de acréscimo "Hora extra", os
cachês e os limites sobem, o término estende e a conta fica guardada. Dá para desfazer.

Abordagem: um núcleo puro novo, `app/calendar/hora_extra_ops.py`, que **reusa** a conta do limite de
cachê (`_compute_performer_caches` + `teto_ops._casar_vagas`) para achar a função de cada vaga, o
caminho da 368 para cachê alterado depois do banco, o da 305 para o BV acompanhar a venda e o
sincronizador de comissão injetado. Duas tabelas novas guardam a conta. Dois números novos nas
Configurações de Preços (`hora_extra.ajuste`, `hora_extra.markup`).

## Contexto técnico

**Linguagem/Versão**: Python 3.11 (Flask + SQLAlchemy) no backend; TypeScript + React 18 (Vite)
no frontend

**Dependências principais**: as de sempre; nenhuma biblioteca nova

**Armazenamento**: PostgreSQL. Duas tabelas novas (`horas_extras_do_evento`, `horas_extras_linhas`),
migration à mão `f374a1b2c3d4` sobre `f376a1b2c3d4`. Dois números novos dentro do JSON
`SiteSetting.pricing_config`

**Verificação**: `specs/374-calculadora-hora-extra/verify_374.py` contra o espelho `manto_374` (dump de
07/12, levado a `f376a1b2c3d4` pelo `flask db upgrade` desta branch); `cd frontend && npm run
typecheck`; telas abertas em 390 px

**Plataforma-alvo**: web; a calculadora nasce para o celular (o Casting está no evento)

**Tipo de projeto**: SPA desacoplada (API JSON + React)

**Metas de desempenho**: o cálculo responde em uma requisição, sem escrita; N/A além disso

**Restrições**: 390 px sem rolagem lateral; o Casting nunca recebe valor de venda (corte na resposta);
"Aplicar" grava tudo ou nada; nenhuma escrita no Google ou e-mail fora das travas `_suppress_*` no verify

**Escala/escopo**: 2 tabelas, 2 chaves de configuração, 7 endpoints, 1 diálogo, 1 painel na aba
Comercial, 1 bloco nas Configurações de Preços, 2 tipos de aviso no sino

## Constitution Check

*GATE: aprovado antes da Phase 0; reavaliado após a Phase 1.*

| Princípio / seção | Como o plano cumpre (ou por que não se aplica) |
|---|---|
| I. Reutilizar antes de criar | A função de cada vaga sai de `_compute_performer_caches` + `teto_ops._casar_vagas` (a conta do limite); a venda usa `estado_da_venda`/`travar_evento`/`acompanhar_bv_da_venda`; o cachê alterado depois do banco usa `alteracao_cache_ops.tirar_foto/registrar`; o e-mail de cachê alterado usa `_cache_changes` + `send_event_changed_email`; o push do término usa `_push_cabecalho_ao_google`; o sino usa `notificacoes_ops.emitir`; no front, `Dialog`, `Panel`, `KebabMenu`, `useMutation` com `setQueryData(["event", id])` e `invalidarComercial` |
| II. Padrões de código | type hints e docstrings Google; `Decimal` em todo dinheiro; constantes nomeadas; `ruff check` nos tocados, `ruff format` só nos novos |
| III. Camadas / API First | `hora_extra_ops.py` puro (autor e relógio por argumento, sem `flask.request`); `app/api/hora_extra_read.py` e `_write.py` só RBAC + serialização, importados em `app/api/__init__.py` |
| IV. Não quebrar o que funciona | Aditivo: nenhuma rota, coluna ou chave existente muda de forma. Pontos compartilhados tocados: `serialize_event_detail` ganha a chave opcional `hora_extra`; `settings.DEFAULTS/_migrate` e o POST das Configurações ganham `hora_extra`; `notificacoes_ops` ganha dois `kind` |
| V. UI/UX com feedback | TanStack Query; `loading` nos botões; recusa do servidor dentro do diálogo; aviso `aria-live` no cabeçalho do evento |
| VI. Esteira (Nível 1) | esteira completa nesta pasta |
| VII. Living Spec | spec com a seção Esclarecimentos (07/12) antes do código |
| VIII. Verify antes do núcleo | `verify_374.py` na fase Foundational, falhando por 404 antes do núcleo; cenários 9a, 10, 11, 12, 15b e 16 devem falhar |
| IX. Dinheiro BRL | `Numeric(12,2)`/`Decimal`; arredondamentos explícitos (`ROUND_CEILING`); `@manto/money` no front |
| X. Mobile-first público | não toca superfície pública; a calculadora interna é conferida em 390 px por decisão do dono |
| XI. Framer Motion | só o `Dialog` de `@manto/ui`, que já anima; nada novo |
| XII. Combobox / Maps | não se aplica (o elenco de um evento não passa de dez e poucos nomes; lista com caixa de seleção) |
| XIII. RBAC declarado | tabela em `contracts/api.md`; linhas novas em `docs/01` §4.3; corte do valor do cliente na resposta |
| XIV. Config / efeito externo | sem env nova. O push do término ao Google ganha trava: respeita `_suppress_calendar_event_writes`. O e-mail de cachê alterado já respeita `_suppress_mail` |
| XV. Texto por superfície | interno operacional: "Calcular hora extra", "Elenco confirmado", "Aplicar hora extra", "Desfazer", "Situação"; mensagem ao cliente em tom cordial, sem cachê |
| Stack | migration à mão `f374a1b2c3d4`, `down_revision = "f376a1b2c3d4"`; sem Jinja; sem segredo |
| Operação e Deploy | não toca `startCommand`; migration só cria tabela (sem ensaio destrutivo); backend com migration publica em lote, à noite |

## Estrutura do projeto

### Documentação (esta feature)

```text
specs/374-calculadora-hora-extra/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/api.md
├── checklists/requirements.md, checklists/dinheiro-e-rbac.md
├── tasks.md
└── verify_374.py
```

### Código

```text
app/models.py                                  # HoraExtraDoEvento, HoraExtraLinha
migrations/versions/f374a1b2c3d4_hora_extra_do_evento.py
app/calendar/hora_extra_ops.py                 # núcleo: elegibilidade, conta, confirmar, aplicar, descartar, desfazer
app/orcamento/settings.py                      # DEFAULTS["hora_extra"], _migrate, validar_hora_extra
app/api/hora_extra_read.py | hora_extra_write.py   # 7 endpoints; import em app/api/__init__.py
app/api/orcamento_write.py                     # bloco hora_extra no POST das Configurações
app/api/agenda_read.py                         # chave `hora_extra` no detalhe do evento
app/notificacoes/notificacoes_ops.py           # 2 kinds + produtores
frontend/apps/internal/src/lib/horaExtra.ts                        # tipos e hooks
frontend/apps/internal/src/components/EventDetail/HoraExtraDialog.tsx
frontend/apps/internal/src/components/EventDetail/HorasExtrasPanel.tsx
frontend/apps/internal/src/components/EventDetail/EventHeader.tsx          # item do menu
frontend/apps/internal/src/components/EventDetail/ColecoesComerciaisPanel.tsx  # encaixe do painel
frontend/apps/internal/src/pages/OrcamentoConfigPrecosPage.tsx     # bloco novo
frontend/apps/internal/src/lib/{agenda,orcamento}.ts               # tipos opcionais
```

**Decisão de estrutura**: o núcleo mora em `app/calendar/` porque a hora extra é um fato do evento (como
o limite de cachê em `teto_ops`), não do orçamento nem do financeiro. Endpoints em arquivos próprios:
`agenda_write.py` já passa de 3.200 linhas. As tabelas novas não têm `relationship` a partir de
`CalendarEvent` (o FK com `ON DELETE CASCADE` resolve a exclusão do evento sem depender de
`_clear_event_side_tables`).

## Rastreamento de complexidade

| Violação | Por que é necessária | Alternativa mais simples rejeitada porque |
|---|---|---|
| Import tardio de `app/calendar/routes.py` (`_compute_performer_caches`, `SOUND_TECH_CHARACTER`) dentro de `hora_extra_ops` | a conta da função por vaga é a do limite de cachê, que ainda mora em `routes.py` (dívida de extração do calendar, `docs/00` §7) | copiar a conta criaria a terceira cópia da tabela de funções; `teto_ops` já usa o mesmo import tardio |
| Espelho `manto_374` no lugar do `manto_local` (Princípio VIII) | o `manto_local` é compartilhado pelas worktrees e pode estar numa migration de outra branch | refazer o `manto_local` derrubaria a verificação das outras sessões |
| Sincronizador de comissão injetado pela view (`sincronizar_comissao`) | o domínio da agenda não importa a régua de comissão do financeiro (mesmo arranjo de `update_event_comercial`) | importar `financeiro.routes` no núcleo criaria ciclo |
