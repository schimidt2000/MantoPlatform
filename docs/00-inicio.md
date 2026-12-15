# Plataforma Manto — início

> Porta de entrada do vault (`docs/`). Cada fato tem **uma** casa; as outras notas apontam para
> ela. O Claude começa pelo [Mapa do Sistema](00_MAPA_DO_SISTEMA.md); você pode começar por aqui.

## Antes de mexer em qualquer coisa

1. **Regra de negócio** do domínio: a tabela "Regras de negócio", logo abaixo.
2. **Decisões** que valem para o que vai mudar: [índice de decisões](decisoes/README.md).
3. **Spec** da funcionalidade: [índice de specs](specs/README.md).
4. Convenções e armadilhas: [Mapa do Sistema](00_MAPA_DO_SISTEMA.md) §4 a §6.

## O sistema

| Nota | O que tem |
|---|---|
| [00 — Mapa do Sistema](00_MAPA_DO_SISTEMA.md) | topologia, RBAC, convenções, armadilhas, por onde começar |
| [01 — Sistema e Banco](01_SISTEMA_E_BANCO.md) | schema, endpoints, gates de RBAC, deploy e operação no Render |
| [02 — Páginas e UX](02_MAPA_DE_PAGINAS_E_UX.md) | uma entrada por tela |
| [03 — Histórico de Mutações](03_HISTORICO_MUTACOES.md) | o que entrou e quando (append-only; leia pelo índice) |
| [04 — Guia de Domínios](04_GUIA_DE_DOMINIOS.md) | arquitetura: estágios, núcleo do backend, frontend |
| [05 — Dívida Técnica](05_DIVIDA_TECNICA.md) | achados priorizados e pendências operacionais |

## Regras de negócio

| Domínio | Nota |
|---|---|
| Agenda e eventos (sync, cancelamento, BV, invariantes) | [agenda-e-eventos](regras-de-negocio/agenda-e-eventos.md) |
| Financeiro (comissão, DRE, Planilha de Pagamentos, nota) | [financeiro](regras-de-negocio/financeiro.md) |
| Gastos (extras, recorrentes, fornecedores, parcelas) | [gastos](regras-de-negocio/gastos.md) |
| Loja de interações virtuais (venda, pagamento, horários) | [loja-virtual](regras-de-negocio/loja-virtual.md) |
| Portal do Artista | [portal-do-artista](regras-de-negocio/portal-do-artista.md) |
| RH (jornada, ponto, ausência com atestado, férias) | [rh](regras-de-negocio/rh.md) |
| Aplicativo de celular (casca, entrada pelo rosto ou digital, sessão presa ao aparelho) | [app-celular](regras-de-negocio/app-celular.md) |
| Talentos, figurino, clientes, conversas, orçamento, EducaManto, contratos e outros | [demais-dominios](regras-de-negocio/demais-dominios.md) |
| Pacotes e planos (conteúdo comercial) | [planos](regras-de-negocio/planos.md) · [EducaManto](regras-de-negocio/EspecificacoesEducamanto.md) |

## Decisões

O [índice](decisoes/README.md) lista todas, por área. As que mais pesam no dia a dia:

- [Produção no Render](decisoes/2026-08-28-producao-no-render.md) e [disco do backend](decisoes/2026-06-24-arquivos-no-disco-do-backend.md)
- [API JSON + três SPAs](decisoes/2026-07-20-api-json-e-tres-spas-react.md) · [núcleo em `*_ops`](decisoes/2026-07-21-nucleo-em-ops-sem-repositorio.md) · [Jinja pausado](decisoes/PARADA_REMOCAO_JINJA.md)
- [Esteira em dois níveis](decisoes/2026-09-08-esteira-em-dois-niveis.md) · [verify sem pytest](decisoes/2026-07-03-verificacao-por-verify-sem-pytest.md) · [migration à mão](decisoes/2026-07-03-migrations-escritas-a-mao.md)

## Specs e planos

- [Índice de specs](specs/README.md): as pastas numeradas moram em `specs/` na raiz (o Spec Kit
  lê de lá), então os links abrem fora do Obsidian.
- Planos que atravessam várias features: [CRM próprio](specs/PLANO_CRM_PROPRIO.md) ·
  [remoção do Jinja](specs/PLANO_REMOCAO_JINJA.md) (pausado) ·
  [extração do calendar](specs/PLANO_EXTRACAO_CALENDAR.md) (pausado) ·
  [backlog de setembro](specs/PLANO_BACKLOG_SETEMBRO.md).
- Antes de virar spec: [backlog](backlog/README.md) · [dúvidas em aberto](backlog/DUVIDAS.md).

## Tutoriais para a equipe

- [Como bater o ponto](tutoriais/ponto/index.html): guia de celular com as telas reais, para quem
  bate ponto. O [PDF](tutoriais/ponto/como-bater-o-ponto.pdf) é o que vai no WhatsApp. As telas são
  capturas; quando a tela "Meu ponto" mudar, refaça a captura e o PDF.

## Modelos

- [Decisão](templates/decisao.md) — contexto, decisão, alternativas, consequências.
- [Spec curta (Nível 2)](templates/spec.md) — a feature (Nível 1) nasce pelo `/speckit-specify`.
- Item de backlog: [backlog/MODELO.md](backlog/MODELO.md).

## Fora do vault (raiz do repositório)

- [Constituição](../.specify/memory/constitution.md) — princípios e portões; em conflito, ela vale.
- [CLAUDE.md](../CLAUDE.md) — regras de trabalho do agente.
- [DEVELOPMENT.md](../DEVELOPMENT.md) — rodar, verificar, publicar e operar.
- `render.yaml` — o que roda em produção; vale mais que qualquer texto.

## Arquivo

- `novidades/` — mensagens enviadas à equipe depois de cada deploy.
- `historico/` — entradas antigas do 03, por faixa de feature.
- `archive/` — documentos mortos (CLAUDE e constituição antigos, changelog congelado).
