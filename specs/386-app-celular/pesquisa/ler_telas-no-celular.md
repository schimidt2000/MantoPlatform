# ler_telas-no-celular

## Resumo

Leitura só de código (nada foi aberto em tela nem executado; as notas de prontidão saem das classes de layout). Raízes: main em C:/tmp/mp386 (HEAD d3e9125a), feature 385 em C:/tmp/mp385 (HEAD b4de0fd7).

1) A 385 está pronta na branch, sem push, e é a fundação do app: barra de ícones embaixo no interno e no portal, folha "Mais", busca em tela cheia, `viewport-fit=cover`, áreas seguras e a variável `--barra-inferior`. Junta na main de hoje com conflito só em docs. Mas ela deixou três pontos presos à barra de cima antiga de 56 px (Conversas, abas do detalhe do evento, faixa do Google) e não deu área segura às camadas de tela cheia (visualizador de arquivo, Dialog, Modal). Com entalhe de iPhone, isso esconde as abas do evento e põe a caixa de envio do CRM atrás da barra. Inferido do código; ninguém viu em aparelho (dívida 289).

2) Na main de hoje o celular ainda usa ☰ + gaveta lateral; o portal já tem barra inferior própria. O interno é PWA instalável (manifest + service worker só de avisos, sem cache e sem offline); o portal não tem manifest, ícone nem service worker.

3) Prontidão em 390 px: prontas — Início, detalhe do evento, Novo evento, Conversas (na main), Meu Ponto, Clientes, Pagamentos, Gastos, RH e todo o portal. Usáveis com atrito — Agenda no mês (grade de 560 px; é a visão padrão), Talentos (filtros de 28–36 px), calculadora de orçamento (tabela Equipe de 720 px), Painel financeiro (tabelas de 560/860 px), Produção de figurino. Só desktop — Comissões e mais nove telas de tabela larga (Pipeline, Funil, Histórico de orçamentos, Cancelamentos, Marketing, Gastos recorrentes, Formulários, EducaManto histórico).

4) Não existe hoje: tela de escolha Sistema/Portal, tela de carregamento própria, estado sem internet (no interno, queda de rede vira "deslogado" e joga para o login), puxar para atualizar, atualização ao voltar para o app, botão de voltar na barra de cima, nada de Capacitor/iOS/Android no repositório. Toque: `size="sm"` (36 px) aparece 629 vezes no interno; campos têm fonte de 14 px (no iOS costuma dar zoom ao focar).

Atenção de ferramenta: a ref local `main` está velha; `git diff --stat main...HEAD` na 385 devolve 458 arquivos e engana. O certo é `origin/main...HEAD` (30 arquivos).

## Achados (36)

### 385 — estado da branch
- FATO: Pronta na branch `385-barra-inferior-celular` (ponta b4de0fd7), sem push. Só front-end: 30 arquivos, +1737/−73, sem migration e sem endpoint. As 26 tarefas estão marcadas, nenhuma aberta. Saiu de efaaf1cd, antes da 383. Juntar na main de hoje (d3e9125a) conflita só em `.specify/feature.json`, `docs/03` e `docs/05`; `PagamentosPage.tsx`, tocada pelas duas, junta sozinha.
- EVID: `git -C C:/tmp/mp385 diff --stat origin/main...HEAD`; `git merge-base origin/main HEAD` = efaaf1cd; simulação `git merge-tree --write-tree --name-only HEAD 385-barra-inferior-celular` rodada em C:/tmp/mp386 (não altera árvore nem ref); C:/tmp/mp385/specs/385-barra-inferior-celular/tasks.md (zero `- [ ]`); C:/tmp/mp385/docs/03_HISTORICO_MUTACOES.md, entrada 385 ("PRONTA NA BRANCH 10/12, sem push").
- IMPL: Entra antes do app. A ref local `main` está velha (merge-base 33b5b11d): `diff main...HEAD` lista 458 arquivos; usar `origin/main`.

### 385 — o que entrega
- FATO: Abaixo de `lg` (1024 px) o interno perde o ☰ e a gaveta e ganha: (a) `BarraInferior` fixa com Início, Agenda, atalho do papel, Buscar e Mais (Ensaio fica com 4 ícones; Revendedor começa em EducaManto); (b) `FolhaDeBaixo` (Radix Dialog + framer-motion) com o conteúdo inteiro da gaveta, fecha por toque fora, Esc, escolha ou arrastar a alça; (c) busca "Ir para…" em tela cheia, com foco dado dentro do toque para o teclado do iOS abrir; (d) barra de cima mais baixa, com o título da tela e o sino; (e) barra some com o teclado aberto (`useTecladoAberto`). O portal troca a barra própria pela mesma `BarraInferior`, com os 4 destinos e contadores de hoje. Quatro rodapés fixos sobem para cima da barra. Atalho por papel: Superadmin/Comercial → Novo evento; Financeiro → Pagamentos; Casting → Talentos; Figurino → Figurinos; Marketing → Painel; Artista 3D → Fila; Revendedor → EducaManto.
- EVID: C:/tmp/mp385/frontend/packages/ui/src/components/barra-inferior.tsx:51-110; folha-de-baixo.tsx:24-79; app-layout.tsx (diff: props `barraInferior`/`onMenuFechado`, estados `maisAberto`/`buscaAberta`, `abrirBusca`); C:/tmp/mp385/frontend/packages/ui/src/lib/use-teclado-aberto.ts:11-24; C:/tmp/mp385/frontend/apps/internal/src/lib/navigation.tsx (`ATALHO_POR_PAPEL`, `atalhoDoPapel`, `barraDoCelular`, `tituloDaPagina`, linhas 771-862 do diff); C:/tmp/mp385/frontend/apps/internal/src/components/AppShell.tsx (`ICONES_DA_BARRA`, props novas); C:/tmp/mp385/frontend/apps/portal/src/components/PortalShell.tsx:67-88; C:/tmp/mp385/specs/385-barra-inferior-celular/spec.md:171-206.

### 385 — variáveis CSS e área segura
- FATO: `viewport-fit=cover` nos dois `index.html` (sem ele o iOS devolve 0 em `env(safe-area-inset-*)`). Variável `--barra-inferior` = `calc(4rem + env(safe-area-inset-bottom))` abaixo de `lg`, 0 no `lg+` e 0 com o teclado aberto; `<main>` ganha `pb-[var(--barra-inferior)]`. Barra de cima: `h-[calc(3rem+env(safe-area-inset-top))]` + `pt-[env(safe-area-inset-top)]`. Barra de baixo e folha: `pb-[env(safe-area-inset-bottom)]` e `pl/pr-[env(safe-area-inset-left/right)]`. Wrapper do shell: `pl/pr` da área segura lateral. Portal: header `pt-[calc(0.75rem+env(safe-area-inset-top))]`, main `pb-[calc(5rem+env(safe-area-inset-bottom))]`. Rodapés fixos: `bottom-[var(--barra-inferior,0px)]`. Não existe variável para a altura da barra de cima.
- EVID: C:/tmp/mp385/frontend/apps/internal/index.html:5 e C:/tmp/mp385/frontend/apps/portal/index.html:5; C:/tmp/mp385/frontend/packages/ui/src/components/app-layout.tsx:339-341, 358, 412, 477; barra-inferior.tsx:80; folha-de-baixo.tsx:47; C:/tmp/mp385/frontend/apps/portal/src/components/PortalShell.tsx:33, 67; C:/tmp/mp385/frontend/apps/internal/src/pages/PagamentosPage.tsx:122-123, OrcamentoConfigPrecosPage.tsx:879, components/conferencia/RodapeDaConferencia.tsx:57, components/CatalogBulkActionBar.tsx:57; research.md R5-R7.
- IMPL: Na main de hoje os `pb-[env(safe-area-inset-bottom)]` que já existem (PortalShell.tsx:85, PagamentosPage.tsx:123, RodapeDaConferencia.tsx:57) não fazem nada.

### 385 — o que ficou de fora (declarado)
- FATO: Fora de escopo na spec: layout interno de cada página (só o espaço do rodapé), site e catálogo públicos, gestos de deslizar entre abas e animação de transição entre telas, novos destinos ou contadores no portal, escolha de ícones pela pessoa. Dívida 289 criada: nada foi visto em iPhone de verdade (área segura, teclado virtual, arrastar a folha, contador do portal com convite real). Premissas ainda sem confirmação do dono: ordem de precedência do atalho e os atalhos de Marketing, Artista 3D, Revendedor e Ensaio.
- EVID: C:/tmp/mp385/specs/385-barra-inferior-celular/spec.md:257-265 e 278-292; C:/tmp/mp385/docs/05_DIVIDA_TECNICA.md (bloco "Baixa da feature 385", item 289); C:/tmp/mp385/docs/03_HISTORICO_MUTACOES.md, entrada 385 ("Premissas minhas, a confirmar com o dono").

### 385 — lacuna: Conversas presa à barra de cima antiga
- FATO: A tela de Conversas tem altura fixa `h-[calc(100dvh-3.5rem)]`, contando com a barra de cima de 56 px e nenhuma barra embaixo. A 385 não tocou nesse arquivo. Com a 385, a barra de cima passa a 48 px + área segura e a página ganha 64 px + área segura de espaço embaixo: pela conta das classes, o pé do contêiner (a caixa de envio) fica atrás da barra de ícones até a pessoa rolar a página. Conversas não está na lista de telas conferidas da 385.
- EVID: C:/tmp/mp386/frontend/apps/internal/src/pages/ConversasPage.tsx:171-172 (idêntico em C:/tmp/mp385; `git -C C:/tmp/mp385 diff --stat efaaf1cd HEAD -- .../ConversasPage.tsx .../components/conversas` vazio); C:/tmp/mp385/frontend/packages/ui/src/components/app-layout.tsx:358, 477; lista de telas conferidas na entrada 385 do docs/03 da branch.
- IMPL: É a tela do CRM no celular, motivo citado pelo dono. Conserto obrigatório antes do app. Inferência de código, não vista em tela.

### 385 — lacuna: `top-14` fixo em dois lugares
- FATO: A régua de abas do detalhe do evento gruda em `top-14` (ou `top-24` com a faixa do Google) e a faixa "sumiram do Google Agenda" gruda em `top-14`: os dois valores assumem a barra de cima de 56 px. A 385 não mudou nenhum dos dois. Com a barra nova (48 px + área segura do topo) sobra um vão de 8 px no navegador e, com entalhe, a régua e a faixa ficam atrás da barra de cima (z-30 contra z-20 e z-25).
- EVID: C:/tmp/mp386/frontend/apps/internal/src/pages/EventDetailPage.tsx:246-256; C:/tmp/mp386/frontend/apps/internal/src/components/FaixaSumidosGoogle.tsx:143; mesmos valores em C:/tmp/mp385 (grep `top-(14|24)` na worktree da 385).
- IMPL: Falta uma variável `--barra-superior` no `AppLayout`, usada por esses dois e por Conversas.

### 385 — lacuna: camadas de tela cheia sem área segura
- FATO: Com `viewport-fit=cover`, o topo da tela passa a ser do app. A busca e a folha da 385 respeitam a área segura; estas não: visualizador de arquivo (cabeçalho com Voltar e Baixar em `fixed inset-0`, `py-2`), `Dialog` do `@manto/ui` (`fixed inset-0 overflow-y-auto` + `p-4`), `Modal` do interno (`max-h-[90vh]` com cabeçalho `sticky top-0`) e o gate de Termos do portal (`min-h-screen … p-4`, fora do shell). O esqueleto do `AppShell` enquanto o usuário carrega também não reserva o espaço das barras, embora a spec peça.
- EVID: C:/tmp/mp386/frontend/packages/ui/src/components/visualizador-de-arquivo.tsx:85, 115; C:/tmp/mp386/frontend/packages/ui/src/components/dialog.tsx:62-63, 68; C:/tmp/mp386/frontend/apps/internal/src/components/Modal.tsx:36, 57; C:/tmp/mp386/frontend/apps/portal/src/pages/PortalTermsPage.tsx:74; C:/tmp/mp385/frontend/apps/internal/src/components/AppShell.tsx:202-213 contra spec.md:168-169; grep `safe-area` em C:/tmp/mp385/frontend não lista esses arquivos.
- IMPL: No iPhone com entalhe, botões de voltar/fechar dessas camadas podem ficar sob o relógio.

### Shell interno na main (hoje)
- FATO: `AppLayout` (`@manto/ui`): sidebar fixa de 256 px no `lg+`; abaixo disso, barra de cima `sticky` de 56 px com ☰, título fixo "Manto" (o `AppShell` não passa `mobileTitle`) e o sino; gaveta lateral animada de 288 px. `AppShell` injeta a busca "Ir para…" (44 px no celular), o destaque da Agenda e o "+" de Novo evento, o rodapé (Ver como, tema, Sair) e desenha `FaixaSumidosGoogle` e `AbasDoModulo` antes do `Outlet`. `AbasDoModulo` quebra linha em tela estreita, 44 px de altura no celular. Regras de menu puras em `lib/navigation.tsx` (769 linhas). Roteador: `BrowserRouter`, todas as 74 páginas importadas de forma estática (sem `React.lazy`).
- EVID: C:/tmp/mp386/frontend/packages/ui/src/components/app-layout.tsx:220, 291, 297, 302-314, 330-348, 353; C:/tmp/mp386/frontend/apps/internal/src/components/AppShell.tsx:166-177, 213-283, 284-287, 305-309 (sem `mobileTitle`); C:/tmp/mp386/frontend/apps/internal/src/components/AbasDoModulo.tsx:22-31; C:/tmp/mp386/frontend/apps/internal/src/App.tsx:101; grep `lazy\(|Suspense` em apps/internal/src e apps/portal/src sem resultado.

### Shell do portal na main (hoje)
- FATO: `PortalShell`: header `sticky` com foto/nome, interruptor de tema e Sair (44 px); `<main>` com `pb-24`; navegação inferior fixa própria com 4 abas (Agenda, Convites, Histórico, Perfil) e contador em Convites e Histórico. Raiz `/` redireciona para `/agenda`. Roteador com `basename` `/portal/`. O portal não tem pasta `public/`: sem manifest, sem ícone de app, sem service worker, sem `theme-color`. Não existe página de pagamentos: o dinheiro do artista aparece em `/historico` (somatórios recebido / a receber).
- EVID: C:/tmp/mp386/frontend/apps/portal/src/components/PortalShell.tsx:9-14, 45-77, 79, 83-104; C:/tmp/mp386/frontend/apps/portal/src/App.tsx:28, 46-54; `ls C:/tmp/mp386/frontend/apps/portal` (sem `public`); C:/tmp/mp386/frontend/apps/portal/index.html:1-30; C:/tmp/mp386/frontend/apps/portal/vite.config.ts:18; C:/tmp/mp386/frontend/apps/portal/src/pages/PortalHistoricoPage.tsx:102.

### PWA que existe hoje (só o interno)
- FATO: O interno é instalável: `manifest.webmanifest` (`display: standalone`, `start_url: /`, ícones 192 e 512, atalho "Bater ponto"), `apple-touch-icon`, `theme-color` fixo `#544596`. O service worker cuida só de avisos (Web Push): sem cache de página e sem modo offline, de propósito, para o deploy não prender bundle velho. `estaComoAppInstalado()` detecta o modo standalone e é usado para não abrir o catálogo em outra aba.
- EVID: C:/tmp/mp386/frontend/apps/internal/public/manifest.webmanifest:1-22; C:/tmp/mp386/frontend/apps/internal/index.html:10-13; C:/tmp/mp386/frontend/apps/internal/public/sw.js:1-8, 13-32; C:/tmp/mp386/frontend/packages/ui/src/lib/app-instalado.ts:9-14; C:/tmp/mp386/frontend/server.js:205-208 (HTML `no-cache`, assets `immutable`).
- IMPL: Dentro de um WebView de app o registro de aviso de hoje não funciona: `temSuporte()` exige `serviceWorker`, `PushManager` e `Notification` (C:/tmp/mp386/frontend/apps/internal/src/lib/avisos.ts:48-50). As telas que dependem dele são `AvisosNoCelular.tsx` e `Ponto/LembretesDoPonto.tsx`.

### docs/02 — o que diz sobre celular e shell
- FATO: Na main: sino "à direita da barra superior do mobile, fora do drawer"; item Catálogo abre na mesma janela no app instalado; visualizador de arquivo em tela cheia com Voltar e Baixar, e o voltar do aparelho fecha; navegação nova começa do topo; abas de módulo quebram linha em 390 px; Início no celular é "uma coisa de cada vez" com "‹ Filas"; Conversas até 767 px mostra lista ou conversa; portal com alvos ≥44 px e sem rolagem lateral de 320 a 430 px. A 385 acrescenta o bloco "No celular, barra de ícones embaixo" e ajusta o parágrafo do shell do portal.
- EVID: C:/tmp/mp386/docs/02_MAPA_DE_PAGINAS_E_UX.md:264-265, 293-303, 310-314, 378-380, 2549-2550, 2618-2628, 2660-2663, 3142-3146; diff da 385 em docs/02 (linhas novas 278-291 e 3148-3149 na branch).

### docs/05 — dívidas de celular, iPhone e app instalado
- FATO: Abertas na main: 169 (links de página pública abertos do interno seguem "em outra aba" no app instalado, janela sem voltar); 191 (nenhum aviso chegou a um celular de verdade); 250 P2 (permissão de localização do ponto nunca conferida em aparelho); 254 (decisão do RH só chega pelo sino; o aviso no celular só entrega a quem tem Conversas); 273 (lembrete do ponto nunca visto em aparelho); 241 (sem `useBlocker` com `BrowserRouter`; no iPhone não há `beforeunload`, rascunho do casting sai sem perguntar); 246 (`FigurinoPicker` com 36 px); 235 (Kanban de marketing rola de lado em 390 px); 166 (motivo da rejeição por `window.prompt`); 184 (áudio gravado no Safari sai como áudio comum); linha 299 (37 `window.confirm`, no celular nasce colado no topo). 289 está reservada pela 385 (conferir em iPhone de verdade).
- EVID: C:/tmp/mp386/docs/05_DIVIDA_TECNICA.md:299, 760, 774, 890, 922, 978, 985, 1019, 1042, 1046, 1147, 1191; item 289 em C:/tmp/mp385/docs/05_DIVIDA_TECNICA.md (fim do arquivo).

### Prontidão 390 px — Início (caixa de entrada)
- FATO: PRONTA. Grade de 1 coluna abaixo de `lg`; no celular mostra a lista de filas ou a fila aberta, nunca as duas; linhas da lista com 44 px; botão "‹ Filas" de 44 px; entrar numa fila empilha histórico para o voltar do aparelho devolver à lista. Atrito: as ações dentro das filas usam `size="sm"` (36 px).
- EVID: C:/tmp/mp386/frontend/apps/internal/src/pages/DashboardPage.tsx:75, 1175-1187, 1262-1286, e `size="sm"` em 124, 204, 210, 265, 316, 478; C:/tmp/mp386/frontend/apps/internal/src/components/home/ListaDeFilas.tsx:34-36.

### Prontidão 390 px — Agenda (mês, dia, lista)
- FATO: USÁVEL COM ATRITO. A visão padrão é sempre o mês, e a grade do mês tem `min-w-[560px]` dentro de `overflow-x-auto`: em 390 px rola de lado. Dia rola de lado só com várias pistas (`min-w-[220px]` cada). Lista está pronta. Controles da barra de ferramentas abaixo de 44 px: seletor Mês/Dia/Lista (`py-1.5`), botões `size="sm"`, campos `h-9`.
- EVID: C:/tmp/mp386/frontend/apps/internal/src/pages/AgendaPage.tsx:35; C:/tmp/mp386/frontend/apps/internal/src/components/CalendarGrid.tsx:157-162; DayTimelineView.tsx:96, 109; AgendaListView.tsx:60-65; AgendaToolbar.tsx:47, 54-66, 75-95.
- IMPL: Mudança barata: no celular abrir em Lista ou Dia por padrão.

### Prontidão 390 px — detalhe do evento e Novo evento
- FATO: PRONTAS (com a ressalva do `top-14` depois da 385). Detalhe em abas (Resumo, Produção, Comercial, Histórico) com a régua grudada no topo, feita para caber em 375 px; blocos em 1 coluna abaixo de `sm`; ações do casting com 44 px no celular; cabeçalho com voltar para a Agenda. Abas com `h-9` (36 px). Novo evento e Editar: `max-w-3xl`, blocos em 1 coluna, link "‹ Agenda" / "‹ Evento"; o botão de salvar fica no fim do formulário, não fixo.
- EVID: C:/tmp/mp386/frontend/apps/internal/src/pages/EventDetailPage.tsx:218, 255-266; C:/tmp/mp386/frontend/apps/internal/src/components/EventDetail/CastingSection.tsx:414, 436, 778; EventHeader.tsx:451-475; ResumoSection.tsx:486-487; C:/tmp/mp386/frontend/apps/internal/src/pages/EventCreatePage.tsx:746, 749, 1023; EventEditPage.tsx:448; components/EventFormBlocks/DadosEventoBlock.tsx:73.

### Prontidão 390 px — Conversas (CRM)
- FATO: PRONTA na main; QUEBRA com a 385 sem ajuste (achado próprio). Até 767 px mostra lista ou conversa; voltar de 44 px; caixa de envio com botões e campo de 44 px; chips da lista com 44 px. Atritos: (1) abrir a conversa troca o endereço com `replace`, então o voltar do aparelho sai de Conversas em vez de voltar à lista; (2) acima das mensagens empilham cabeçalho, origem do anúncio, responsável, painel da venda e aceite, que comem altura; (3) botões "Ver ficha"/"Ligar à ficha" com 36 px; (4) gravação de áudio usa o microfone do navegador.
- EVID: C:/tmp/mp386/frontend/apps/internal/src/pages/ConversasPage.tsx:147-156, 172, 183, 213; C:/tmp/mp386/frontend/apps/internal/src/components/conversas/ConversaAberta.tsx:174-232; CaixaDeEnvio.tsx:100, 466, 477, 506, 523; GravadorDeAudio.tsx:75-76; C:/tmp/mp386/docs/02_MAPA_DE_PAGINAS_E_UX.md:2586.

### Prontidão 390 px — Meu Ponto
- FATO: PRONTA. Desenhada para 390 px: uma coluna (`max-w-xl`), botões de 48–56 px, nenhuma tabela. Depende da localização do aparelho lida pelo navegador no toque de bater; os textos de erro falam em "permissões do navegador" e "este site".
- EVID: C:/tmp/mp386/frontend/apps/internal/src/pages/MeuPontoPage.tsx:92-95, 109, 131-138; C:/tmp/mp386/frontend/apps/internal/src/lib/geolocalizacao.ts:38-55, 58-66.
- IMPL: No app, a permissão passa a ser do sistema do celular e os textos precisam mudar. A dívida 250 (nunca conferido em aparelho) continua aberta.

### Prontidão 390 px — Talentos (lista e detalhe)
- FATO: Lista: USÁVEL COM ATRITO. Mosaico em 2 colunas no celular, mas o painel de filtros tem campos de 28, 32 e 36 px. Detalhe: PRONTA com atrito leve: 1 coluna abaixo de `lg`, blocos em 2 colunas, e a tabela de histórico (5 colunas) dentro de `overflow-x-auto`.
- EVID: C:/tmp/mp386/frontend/apps/internal/src/pages/TalentsListPage.tsx:118, 178; C:/tmp/mp386/frontend/apps/internal/src/components/TalentMosaic.tsx:103; TalentFilterPanel.tsx:77, 178-192, 215; C:/tmp/mp386/frontend/apps/internal/src/pages/TalentDetailPage.tsx:420, 821, 872-880.

### Prontidão 390 px — Casting/tarefas e Figurino
- FATO: Casting (filas do Início): PRONTA com atrito de toque (ações `size="sm"`, 36 px). Figurino, lista de fichas: PRONTA (grade de 2 colunas; chips de filtro com 36 px). Figurino, Produção e Compras: USÁVEL COM ATRITO (tabela de 5 colunas no `Table` do `@manto/ui`, que rola de lado dentro do quadro). `FigurinoPicker` compartilhado tem 36 px (dívida 246).
- EVID: C:/tmp/mp386/frontend/apps/internal/src/pages/DashboardPage.tsx:204-274; FigurinoListPage.tsx:341, 365, 381, 403; FigurinoProducaoListPage.tsx:727-734; C:/tmp/mp386/frontend/packages/ui/src/components/table.tsx:14-21; C:/tmp/mp386/docs/05_DIVIDA_TECNICA.md:1019.

### Prontidão 390 px — Orçamento (calculadora)
- FATO: USÁVEL COM ATRITO. A página empilha em 1 coluna abaixo de `lg` e o resultado fica em 2 colunas, mas o bloco Equipe é uma tabela com `min-w-[720px]` (rola de lado). A mesma tabela está na calculadora do EducaManto. Não há barra de ação fixa na calculadora; a de Preços (`/orcamento/configuracoes`) é que tem rodapé fixo.
- EVID: C:/tmp/mp386/frontend/apps/internal/src/pages/OrcamentoCalculadoraPage.tsx:610, 646, 895, 1185; C:/tmp/mp386/frontend/apps/internal/src/components/orcamento/PerformersEditor.tsx:44; EducaMantoCalculadoraPage.tsx:871; OrcamentoConfigPrecosPage.tsx:879.

### Prontidão 390 px — Clientes e RH
- FATO: PRONTAS. Clientes: lista em cartões de 1 coluna abaixo de `md`; ficha em 1 coluna abaixo de `lg`, com "‹ Clientes". RH: painel e pessoa em `max-w-3xl`, abas com rolagem própria; docs/02 registra que a tela nasce em 390 px.
- EVID: C:/tmp/mp386/frontend/apps/internal/src/pages/ClientsListPage.tsx:76, 106, 139; ClientDetailPage.tsx:109-111, 156; RhDashboardPage.tsx:66; RhPessoaPage.tsx:229, 354, 374; C:/tmp/mp386/docs/02_MAPA_DE_PAGINAS_E_UX.md:2929.

### Prontidão 390 px — Financeiro
- FATO: Pagamentos: PRONTA (cartões abaixo de `xl`, tabela de 1040 px só no `xl+`, barra de ações em lote fixa no pé). Gastos extras: PRONTA (cartões abaixo de `xl`). Painel financeiro: USÁVEL COM ATRITO (tabelas com `min-w` de 560, 380 e 860 px em `overflow-x-auto`). Comissões: SÓ DESKTOP (as três tabelas têm `min-w` de 720, 880 e 720 px e não há versão em cartão).
- EVID: C:/tmp/mp386/frontend/apps/internal/src/pages/PagamentosPage.tsx:118-125, 696, 719-720; C:/tmp/mp386/frontend/apps/internal/src/components/Gastos/GastoItemViews.tsx:434-459; FinanceiroDashboardPage.tsx:159-160, 643-644, 747-748; ComissoesPage.tsx:193-194, 284-285, 478-479.

### Prontidão 390 px — outras telas só desktop (inventário de tabela larga)
- FATO: Tabelas com largura mínima acima de 600 px e sem alternativa em cartão: Pipeline de vendas (920), Funil (960), Histórico de orçamentos (980), Cancelamentos (1100), Gastos recorrentes (900), Formulários (880), EducaManto histórico (760), Marketing painel (900) e desempenho (840, 860, 640).
- EVID: Em C:/tmp/mp386/frontend/apps/internal/src/pages/: VendasPipelinePage.tsx:208; FunilPage.tsx:123; OrcamentoHistoricoPage.tsx:235; EventosCancelamentosPage.tsx:316; GastosRecorrentesPage.tsx:1090; FormulariosAdminPage.tsx:318; EducaMantoHistoricoPage.tsx:242; MarketingPainelPage.tsx:145; MarketingDesempenhoPage.tsx:92, 201, 366.
- IMPL: Funcionam com rolagem lateral dentro do quadro (a página não estoura). Podem esperar.

### Prontidão 390 px — Portal do Artista
- FATO: PRONTAS: Agenda (início), Convites, Histórico (onde ficam os valores recebidos e a receber), Perfil, Fotos e documentos, ficha de figurino, avaliação e as telas de entrada. Nenhuma tabela, nenhum `min-w` largo, alvos de 44 px (`min-h-[44px]`, `h-11`, `min-h-11`), falha de rede com recado próprio e "Tentar novamente". Atritos: 1 `window.confirm` no perfil; 1 link de portfólio em outra aba; uploads por `<input type=file>` (5).
- EVID: Varredura em C:/tmp/mp386/frontend/apps/portal/src/pages/*.tsx (0 `<table`, 0 `min-w-[NNN`, 0 `overflow-x-auto`); PortalAgendaPage.tsx:40, 83, 105; PortalConvitesPage.tsx:63-91; PortalHistoricoPage.tsx:102; PortalProfilePage.tsx:201, 246-248, 303, 315; PortalFotosDocumentosPage.tsx:89, 112, 129, 147; C:/tmp/mp386/frontend/apps/portal/src/components/ErroDeCarregamento.tsx:36-47; RequireTalentAuth.tsx:22-35.

### App de loja — tela de carregamento
- FATO: Não existe. O `index.html` só carimba a cor de fundo do tema antes do React; o `#root` nasce vazio; depois aparece o esqueleto do `RequireAuth` (interno) ou do `RequireTalentAuth` (portal). Sem imagem de abertura, sem marca. O interno carrega as 74 páginas num bundle só (sem `React.lazy`).
- EVID: C:/tmp/mp386/frontend/apps/internal/index.html:14-36; C:/tmp/mp386/frontend/apps/internal/src/components/RequireAuth.tsx:10-17; C:/tmp/mp386/frontend/apps/portal/src/components/RequireTalentAuth.tsx:13-20; grep `apple-touch-startup|splash|lazy\(` em C:/tmp/mp386/frontend/apps sem resultado.

### App de loja — estado sem internet
- FATO: Não existe tela de "sem conexão" e nada ouve a rede (`navigator.onLine`, eventos `online`/`offline`: nenhum uso). O service worker não guarda página. No interno, `useCurrentUser` engole qualquer erro de `/api/auth/me`, inclusive queda de rede, e devolve `null`; o `RequireAuth` então manda para `/login`: sem sinal, a pessoa parece deslogada. O portal já separa os casos (rede ou servidor → recado com "Tentar novamente"; 401 → login). Consultas repetem 2 vezes em falha de rede ou 5xx. No interno, 65 páginas mostram "Não foi possível carregar…"; botão de tentar de novo existe em 32 arquivos.
- EVID: C:/tmp/mp386/frontend/apps/internal/src/lib/useAuth.ts:29-40; C:/tmp/mp386/frontend/apps/internal/src/components/RequireAuth.tsx:19-21; C:/tmp/mp386/frontend/apps/portal/src/components/RequireTalentAuth.tsx:22-41; C:/tmp/mp386/frontend/packages/api-client/src/queryClient.ts:44-49; C:/tmp/mp386/frontend/apps/internal/public/sw.js:4-6; grep `navigator\.onLine|offline|online` em apps/internal/src, apps/portal/src e packages/ui/src sem resultado.
- IMPL: Com "entra direto depois do Face ID", abrir o app sem sinal e cair na tela de login é o pior caso. Conserto obrigatório no interno.

### App de loja — puxar para atualizar e atualizar ao voltar
- FATO: Não existe puxar para atualizar (nenhum código de pull, nenhum `overscroll-behavior` fora do visualizador). O padrão global das consultas é `refetchOnWindowFocus: false` com `staleTime` de 30 s: a tela não se refaz quando a pessoa volta ao app. Exceções com atualização própria: Conversas (lista e conversa), contagem do sino, faixa do Google, PIX. Nada ouve `visibilitychange`.
- EVID: C:/tmp/mp386/frontend/packages/api-client/src/queryClient.ts:50-51; C:/tmp/mp386/frontend/apps/internal/src/lib/conversas.ts:254-256, 266-268, 751-753; lib/notificacoes.ts:76-78; lib/sumidosGoogle.ts:48-49; lib/pix.ts:105; grep `pull|overscroll|visibilitychange` (só C:/tmp/mp386/frontend/packages/ui/src/components/visualizador-de-arquivo.tsx:128).
- IMPL: Num app não há botão de recarregar: sem isso a tela velha fica até a pessoa trocar de página.

### App de loja — gesto e botão de voltar
- FATO: Os dois apps usam `BrowserRouter` (histórico do navegador). Existe restauração manual da rolagem das listas no voltar, e o visualizador de arquivo fecha no voltar. O Início empilha histórico ao abrir uma fila; Conversas não (usa `replace`). Não há botão de voltar na barra de cima (nem na 385, que só mostra título e sino): cada página de detalhe traz o próprio link ("‹ Clientes", "‹ Agenda", "‹ Evento", "‹ Figurino", "‹ Usuários"). `OrcamentoResultadoPage` não tem link de volta pelo grep. `useBlocker` não está disponível (dívida 241). Não há animação de transição entre telas.
- EVID: C:/tmp/mp386/frontend/apps/internal/src/App.tsx:101; C:/tmp/mp386/frontend/apps/portal/src/App.tsx:28; C:/tmp/mp386/frontend/packages/ui/src/lib/rolagem.ts:3-14, 62; C:/tmp/mp386/frontend/apps/internal/src/pages/DashboardPage.tsx:1178-1183; ConversasPage.tsx:155; ClientDetailPage.tsx:111; EventCreatePage.tsx:749; EventEditPage.tsx:448; FigurinoFormPage.tsx:447; AdminUserEditPage.tsx:288; OrcamentoResultadoPage.tsx (grep por Voltar/‹/breadcrumbs sem resultado); C:/tmp/mp386/docs/05_DIVIDA_TECNICA.md:890.

### App de loja — área segura de cima e de baixo
- FATO: Na main não existe: o viewport não tem `viewport-fit=cover`, então todo `env(safe-area-inset-*)` vale 0 e os três usos que já estão no código não fazem efeito. Só a 385 resolve o shell (barra de cima, barra de baixo, folha, busca, laterais), e ainda faltam as camadas de tela cheia e os `top-14` (achados próprios). `theme-color` é fixo e só no interno; não muda com o tema claro/escuro.
- EVID: C:/tmp/mp386/frontend/apps/internal/index.html:5, 13; C:/tmp/mp386/frontend/apps/portal/index.html:5; C:/tmp/mp386/frontend/apps/portal/src/components/PortalShell.tsx:85; C:/tmp/mp386/frontend/apps/internal/src/pages/PagamentosPage.tsx:123; components/conferencia/RodapeDaConferencia.tsx:57; grep `theme-color` em packages/ui/src sem resultado.

### App de loja — teclado cobrindo campo
- FATO: Não há tratamento geral. Na main, nada observa o teclado. A 385 traz `useTecladoAberto` (área visível abaixo de 75% da janela) só para esconder a barra de ícones e zerar `--barra-inferior`. Formulários rolam até o campo só em erro de validação. O `Dialog` rola dentro de um contêiner `fixed inset-0 overflow-y-auto`. Os campos do `@manto/ui` têm 44 px de altura mas fonte de 14 px (`text-sm`), e o viewport não limita zoom; há 146 `<select>`/`<textarea>` crus no interno.
- EVID: C:/tmp/mp385/frontend/packages/ui/src/lib/use-teclado-aberto.ts:11-24; C:/tmp/mp386/frontend/apps/internal/src/pages/EventCreatePage.tsx:525, 671, 679; C:/tmp/mp386/frontend/packages/ui/src/components/dialog.tsx:62-63; C:/tmp/mp386/frontend/packages/ui/src/components/input.tsx:18; contagem `grep -rnE '<select|<textarea'` em apps/internal/src = 146.
- IMPL: No iOS, campo com fonte menor que 16 px costuma dar zoom ao focar (comportamento conhecido do Safari/WebView; não conferido em aparelho). Subir a fonte dos campos para 16 px no celular resolve.

### App de loja — tamanho de toque
- FATO: Portal cumpre 44 px. No interno o padrão do `Button` é 44 px, mas `size="sm"` é 36 px e aparece 629 vezes; há mais 101 `className` com `h-8`/`h-9`. Exemplos nas telas mais usadas: abas do evento (`h-9`), barra da Agenda, filtros de Talentos (28–36 px), ações das filas do Início, "Ver ficha" em Conversas. Confirmações nativas: 47 ocorrências do texto `window.confirm` e 2 de `window.prompt` (docs/05 registra 37 confirmações vivas).
- EVID: C:/tmp/mp386/frontend/packages/ui/src/components/button.tsx:24-26; contagens `grep -rn 'size="sm"'` (629) e `className="…h-(8|9)…"` (101) em C:/tmp/mp386/frontend/apps/internal/src; EventDetailPage.tsx:262; AgendaToolbar.tsx:47, 61; TalentFilterPanel.tsx:77, 181, 192; ConversaAberta.tsx:196-213; C:/tmp/mp386/docs/05_DIVIDA_TECNICA.md:299.

### O que o navegador faz hoje e o app terá de assumir
- FATO: Recursos do navegador em uso: Web Push por service worker (avisos de Conversas e lembretes do ponto); localização (`navigator.geolocation`, ponto); microfone (`getUserMedia` + `MediaRecorder`, áudio em Conversas); escolha de arquivo e câmera por `<input type=file>` (32 no interno, 5 no portal, mais o `FileUpload`); compartilhar arquivo (`navigator.share`) com queda para `<a download>`; 26 links `target="_blank"` e 4 `window.open`; área de transferência (9). Textos de tela citam "navegador", "site" e "Tela de Início".
- EVID: C:/tmp/mp386/frontend/apps/internal/src/lib/avisos.ts:48-50, 106-117; lib/geolocalizacao.ts:44, 58-66; components/conversas/GravadorDeAudio.tsx:75-76; C:/tmp/mp386/frontend/packages/ui/src/components/visualizador-de-arquivo.tsx:221-234; contagens por grep em apps/internal/src, apps/portal/src e packages/ui/src; C:/tmp/mp386/docs/02_MAPA_DE_PAGINAS_E_UX.md:2620-2628.
- IMPL: Cada um vira permissão do sistema do celular ou comportamento próprio do app (link externo, download, aviso). A dívida 169 (link em outra aba sem volta) passa de P4 a obrigatória.

### Obrigatório mudar no front para a primeira versão
- FATO: 1) Publicar a 385 (rebase sobre a main; conflito só em docs). 2) Criar `--barra-superior` no `AppLayout` e trocar os três pontos presos aos 56 px: Conversas, abas do evento, faixa do Google. 3) Área segura nas camadas de tela cheia: visualizador de arquivo, `Dialog`, `Modal`, gate de Termos do portal. 4) Tela de entrada nova (escolher Sistema ou Portal, lembrar a escolha, destravar): não existe nada parecido; hoje são dois bundles com `index.html`, roteador e sessão próprios. 5) No interno, queda de rede não pode virar "deslogado"; copiar o tratamento do portal e ter uma tela de sem conexão com "Tentar novamente". 6) Tela de carregamento com a marca no lugar do fundo vazio. 7) Avisos: `AvisosNoCelular` e `LembretesDoPonto` precisam de um caminho para o app (o de hoje exige service worker); o portal não tem aviso nenhum. 8) Links que abrem outra aba e o download por `<a download>` precisam de destino no app com caminho de volta. 9) Trocar os textos que falam em navegador, site e Tela de Início. 10) Conversas: o voltar do aparelho devolver à lista (hoje é `replace`).
- EVID: Achados anteriores: ConversasPage.tsx:155, 172; EventDetailPage.tsx:256; FaixaSumidosGoogle.tsx:143; visualizador-de-arquivo.tsx:85, 115; dialog.tsx:62-63; Modal.tsx:36, 57; PortalTermsPage.tsx:74; useAuth.ts:33-38; RequireAuth.tsx:19-21; avisos.ts:48-50; geolocalizacao.ts:58-66 (todos sob C:/tmp/mp386/frontend).
- IMPL: Itens 1 a 3 e 5 são conserto do que já existe. Item 4 é a única tela nova. Itens 7 e 8 dependem da decisão técnica do app (quem levanta push e empacotamento).

### Barato e muda a sensação de app (recomendado na primeira versão)
- FATO: a) Agenda abrir em Lista ou Dia no celular (o padrão é o mês, com grade de 560 px). b) Fonte de 16 px nos campos no celular, para o iOS não dar zoom. c) Refazer as consultas ao voltar para o app e um gesto ou botão de atualizar. d) Botão de voltar na barra de cima do celular nas telas de segundo nível. e) Subir para 44 px os controles das telas mais tocadas: abas do evento, barra da Agenda, filtros de Talentos, ações das filas do Início.
- EVID: C:/tmp/mp386/frontend/apps/internal/src/pages/AgendaPage.tsx:35; C:/tmp/mp386/frontend/apps/internal/src/components/CalendarGrid.tsx:161; C:/tmp/mp386/frontend/packages/ui/src/components/input.tsx:18; C:/tmp/mp386/frontend/packages/api-client/src/queryClient.ts:51; C:/tmp/mp386/frontend/packages/ui/src/components/button.tsx:25.

### Pode esperar
- FATO: Tabelas largas viram cartão depois (Comissões, Painel financeiro, Pipeline, Funil, Histórico de orçamentos, Cancelamentos, Gastos recorrentes, Formulários, Marketing, EducaManto histórico); tabela Equipe da calculadora; Kanban de marketing (dívida 235); troca geral dos 629 `size="sm"`; os `window.confirm` (dívida da linha 299); animação de transição e deslizar entre abas (fora de escopo da 385); divisão do bundle por página; `useBlocker` para rascunho (dívida 241); salvar fixo no pé do formulário de evento.
- EVID: Inventário de `min-w` em C:/tmp/mp386/frontend/apps/internal/src (grep `min-w-\[[0-9]{3,}px\]`); C:/tmp/mp386/docs/05_DIVIDA_TECNICA.md:299, 890, 922; C:/tmp/mp385/specs/385-barra-inferior-celular/spec.md:257-265.

### Procurei e não encontrei
- FATO: Nada de Capacitor, Cordova, React Native ou Expo; nenhuma pasta `android/` ou `ios/`; nenhum `assetlinks.json` ou `apple-app-site-association`. Nenhuma tela de escolha Sistema/Portal, nem lembrança de "último modo". Nenhum uso de biometria ou WebAuthn no front. Nenhuma tela de abertura. Nenhum estado offline. Nenhum puxar para atualizar. Nenhum `React.lazy`. Nenhum manifest, ícone ou service worker no portal. Nenhuma tela de "excluir minha conta" nem link de política de privacidade nas duas SPAs (o grep só achou "Excluir conta" de gasto recorrente e "Privacidade das avaliações"). Nenhuma variável CSS para a altura da barra de cima, nem na 385.
- EVID: `git ls-files | grep -iE 'capacitor|xcodeproj|AndroidManifest|gradle'` vazio em C:/tmp/mp386; `ls` de `frontend/android`, `frontend/ios`, `android`, `ios` inexistentes; greps em C:/tmp/mp386/frontend por `capacitor|cordova|react-native`, `navigator\.onLine`, `apple-touch-startup|splash`, `lazy\(`, `excluir (minha )?conta|privacidade`; C:/tmp/mp386/frontend/apps/internal/src/pages/GastosRecorrentesPage.tsx:1043; AvaliacaoCastingPage.tsx:150.
- IMPL: Biometria não foi buscada além do front; exclusão de conta e política de privacidade são tema de quem levantou as regras das lojas.

## Perguntas abertas

- A 385 sobe antes do app? Ela está pronta, mas com premissas ainda não confirmadas pelo dono (precedência do atalho; atalhos de Marketing, Artista 3D, Revendedor e Ensaio) e sem conferência em iPhone de verdade (dívida 289).
- Os três pontos presos aos 56 px (Conversas, abas do evento, faixa do Google) e a área segura das camadas de tela cheia entram como hotfix 385b ou dentro da 386? Hoje só aparecem com a 385 publicada.
- Como o app troca entre Sistema e Portal: o interno e o portal são bundles separados (`/` e `/portal/`), em produção respondem por hosts diferentes (o `index.html` do portal diz "origens distintas"), e a 385 registrou que no mesmo host os dois logins dividem o cookie `session`. A tela de escolha fica fora dos dois bundles ou dentro de um deles?
- O app carrega o site de produção dentro do WebView ou leva o bundle embutido? Isso decide como fazer a tela sem internet, a tela de carregamento e o que acontece com o `no-cache` do deploy.
- Telas só desktop (Comissões e as nove de tabela larga): ficam no app com rolagem lateral, somem do menu do app na primeira versão, ou viram cartão antes de publicar?
- Portal do Artista não tem aviso nenhum hoje (nem manifest nem service worker). Quais avisos o artista deve receber no app (convite novo, alteração de evento, pagamento)?
- A Agenda no celular pode abrir em Lista ou Dia por padrão, deixando o mês como opção?
- Quem atende o CRM pelo celular precisa de todos os painéis acima das mensagens (origem, responsável, venda, aceite) sempre abertos, ou eles podem recolher no celular para sobrar altura para a conversa?
- A barra de status do celular deve acompanhar o tema claro/escuro? Hoje o `theme-color` é fixo (#544596) e só existe no interno.

