<!-- ADAPTADO PARA A MANTO (2026-09-08) — reaplicar após qualquer atualização do Spec Kit; para este
     arquivo o hash em .specify/integrations/speckit.manifest.json deixa de conferir de propósito. -->
# Plano de implementação: Avisar grupo

**Branch**: `392-avisar-grupo` | **Data**: 2026-12-18 | **Spec**: [spec.md](./spec.md)

**Input**: `/specs/392-avisar-grupo/spec.md`

## Resumo

Um botão **Avisar grupo** no cabeçalho do evento abre uma janela com a prévia de uma imagem. O
servidor entrega as **opções** do aviso (personagens agrupados, sugestão de foto de figurino por
personagem, texto "Sobre o evento" já limpo de dados da cliente, local legível, último aviso) por
um endpoint novo, sem nenhum campo de dinheiro. O navegador desenha a imagem num `<canvas>` (sem
biblioteca nova), copia como PNG (`ClipboardItem`), compartilha no celular (`navigator.share`) ou
baixa. Ao copiar/compartilhar/salvar, o conteúdo vai para uma tabela nova `event_group_notices` e o
detalhe do evento mostra o painel **Aviso para a equipe** no topo da aba Resumo.

## Contexto técnico

**Linguagem/Versão**: Python 3.11 (Flask + SQLAlchemy) no backend; TypeScript + React 18 (Vite)
no frontend

**Dependências principais**: as de sempre. Nenhuma dependência nova (decisão em research.md §1).

**Armazenamento**: PostgreSQL — uma tabela nova `event_group_notices` (payload JSON).

**Verificação**: `specs/392-avisar-grupo/verify_392.py` contra `manto_local`; `npm run typecheck`;
tela aberta no Browser pane (desktop e 390px).

**Plataforma-alvo**: app interno; a Thays usa no computador e no celular.

**Tipo de projeto**: SPA desacoplada (API JSON + React)

**Metas de desempenho**: opções em uma requisição (sem N+1: fichas e personagens do catálogo
carregados uma vez por chamada); imagem desenhada em < 2 s com até 12 fotos.

**Restrições**: fotos só de origem própria (`/uploads`, `/catalogo/midia`) entram no canvas;
`crossOrigin="anonymous"` e quadro "Foto indisponível" se falhar; janela usável em 390px sem
rolagem lateral; nenhum dado de dinheiro no payload das opções.

**Escala/escopo**: 1 tabela, 2 endpoints novos, 1 chave nova no detalhe do evento, 1 janela, 1
painel, 1 módulo de desenho.

## Constitution Check

| Princípio / seção | Como o plano cumpre (ou por que não se aplica) |
|---|---|
| I. Reutilizar antes de criar | `normalize_name` (`app/figurino/drive_service.py`), `FigurinoSheet.photo_url`, gate `_can_edit_event`, `trava_do_cancelado`, `descriptionToText` (ObservacoesSection), `Dialog`/`Combobox`/`VisualizadorDeArquivo`/`Foto` do `@manto/ui`, `useFigurinoList`, `assetUrl` |
| II. Padrões de código | type hints/docstrings; TS estrito; limites como constantes; `ruff check` nos tocados |
| III. Camadas / API First | núcleo em `app/calendar/aviso_grupo_ops.py` (puro); endpoints em `app/api/agenda_aviso_grupo.py` importado em `app/api/__init__.py`; serialização do painel reusa o ops |
| IV. Não quebrar o que funciona | aditivo; `_clear_event_side_tables` ganha uma linha; FK com `ON DELETE CASCADE` como rede |
| V. UI/UX com feedback | TanStack Query; botão com estado (Copiando…/Copiada); erro no campo; `aria-live` |
| VI. Esteira (Nível 1) | migration + endpoint + tela → esteira completa |
| VII. Living Spec | spec antes do código |
| VIII. Verify antes do núcleo | `verify_392.py` na fase Foundational |
| IX. Dinheiro BRL | não se aplica: nenhum dinheiro entra; o verify confere a ausência |
| X. Mobile-first público | não é superfície pública; mesmo assim a janela nasce em 390px (preferência do dono) |
| XI. Framer Motion | só a transição padrão do `Dialog`; nada novo |
| XII. Combobox / Maps | "Outra ficha" usa `Combobox` (lista de fichas > 10) |
| XIII. RBAC declarado | `GET`/`POST /api/events/<id>/aviso-grupo` = `_can_edit_event`; `avisos_grupo` no detalhe = quem já abre o detalhe; linha em `docs/01` §4.3 |
| XIV. Config / efeito externo | nenhum efeito externo (não envia nada; o envio é manual) |
| XV. Texto por superfície | app interno (operacional); a imagem é "mensagem que a equipe copia" (tom da casa, acentuado). Termos: Personagem, Figurino, Evento, Casting |
| Stack | migration à mão, `down_revision = f383a1b2c3d4`; sem Jinja |
| Operação e Deploy | migration aditiva, sem `startCommand`. Atenção: a 386 (branch) também desce de `f383a1b2c3d4` — quem for para a `main` depois reencadeia |

## Estrutura do projeto

### Documentação (esta feature)

```text
specs/392-avisar-grupo/
├── spec.md, plan.md, research.md, data-model.md, quickstart.md
├── contracts/aviso-grupo.md
├── checklists/requirements.md
├── tasks.md
└── verify_392.py
```

### Código

```text
app/models.py                                      # EventGroupNotice
migrations/versions/f392a1b2c3d4_avisos_ao_grupo.py
app/calendar/aviso_grupo_ops.py                    # opções, limpeza de texto, validação, gravar, serializar
app/api/agenda_aviso_grupo.py                      # GET/POST /api/events/<id>/aviso-grupo
app/api/__init__.py                                # import do módulo novo
app/api/agenda_read.py                             # avisos_grupo no detalhe
app/calendar/routes.py                             # _clear_event_side_tables apaga os avisos
frontend/apps/internal/src/lib/avisoGrupo.ts       # tipos + hooks (opções, gravar)
frontend/apps/internal/src/lib/avisoGrupoImagem.ts # desenho no canvas, copiar/compartilhar/baixar
frontend/apps/internal/src/components/EventDetail/AvisarGrupoDialog.tsx
frontend/apps/internal/src/components/EventDetail/AvisoParaEquipe.tsx  # painel no Resumo
frontend/apps/internal/src/components/EventDetail/EventHeader.tsx      # botão
frontend/apps/internal/src/lib/agenda.ts           # tipo avisos_grupo no EventoDetalhe
```

**Decisão de estrutura**: o aviso é do domínio agenda (vive no evento) e só lê figurino e
catálogo; por isso o ops mora em `app/calendar/` e o endpoint num módulo próprio de `app/api/`
(o `agenda_write.py` já passa de 2.600 linhas).

## Rastreamento de complexidade

| Desvio | Por quê | Alternativa mais simples descartada |
|---|---|---|
| `aviso_grupo_ops` importa `parse_characters` de `app/calendar/routes.py` dentro da função (import tardio) | evento sem vagas ainda precisa dos personagens do título; `routes.py` importa muita coisa e um import no topo criaria ciclo | copiar o parser para o ops — duas regras de "título split por +" divergiriam |
| Ficha "parecida" (todas as palavras do nome contidas no nome da ficha, até 8) | conferência de tela: "Mickey" não tem ficha de nome igual, só "Mickey Tradicional (Novo)" | só nome exato — a maioria dos personagens ficaria sem foto |
