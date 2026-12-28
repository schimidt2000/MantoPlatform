# 02 — Mapa de Páginas e UX

> **Documento vivo.** Atualizado obrigatoriamente ao fim de cada feature (ver regra em
> `CLAUDE.md` → "REGRA OBRIGATÓRIA DE DOCUMENTAÇÃO VIVA").
>
> **Não comece por aqui.** O documento de entrada é `docs/00_MAPA_DO_SISTEMA.md`. Este 02 é a
> referência **por tela** — consulte a entrada da tela que você vai mexer, não o documento inteiro.
>
> Última atualização: **2026-12-28** · **401-valor-fechado-de-cache** (EM PRODUÇÃO 28/12 ~16h00): páginas
> `/financeiro/valores-fechados` e `/financeiro/valores-fechados/:id`, item "Valor fechado" na Planilha de Pagamentos,
> vaga coberta no card do Casting e no "Editar tudo", e o valor fechado no Portal do Artista.
> Antes: **2026-12-21** · **399-cobranca-de-material** (PRONTA NA BRANCH): página nova
> `/financeiro/cobrancas-de-material`, desconto de material na Planilha de Pagamentos e na aba Produção do evento,
> e a tela "Cobranças" do Portal do Artista (`/portal/cobrancas`).
> Antes: **2026-12-21** · **397-iss-retido-no-comprovante** (PRONTA NA BRANCH): campo "ISS retido
> (opcional)" no bloco "Comprovantes de pagamento" da aba Comercial, na correção do comprovante, na linha de
> Cobranças da Home e na DRE do Painel Financeiro (procure "Feature 397").
> Antes: **2026-12-18** · **391-horarios-separados** (PRONTA NA BRANCH): card "Horários separados" na
> calculadora (`/orcamento`) e o Novo evento preenchido pelo período. Antes: **2026-12-09** · **374-calculadora-hora-extra** (EM PRODUÇÃO 09/12 ~23h27): "Calcular hora
> extra" no menu Ferramentas de `/events/:id`, painel "Hora extra no dia do evento" na aba Comercial e a seção
> de mesmo nome em `/orcamento/configuracoes`.
> Antes, no mesmo dia: **382-cotacao-e-link-de-cartao, Entrega 2** (EM PRODUÇÃO 09/12 ~23h17): na
> aba Comercial do evento, bloco "Comprovantes de pagamento", o botão "Gerar link de cartão", a lista "Links de
> cartão" e o lançamento "Cartão pelo link" (`components/EventDetail/LinksCartao.tsx`).
> No mesmo deploy: **Entrega 1**: o
> diálogo "Quanto fica no cartão" (`CotacaoCartaoDialog`) em `/orcamento/:id` ("Ver no cartão" em cada duração) e
> na aba Comercial do evento (bloco "Comprovantes de pagamento"), e a seção "Cartão de crédito" em
> `/orcamento/configuracoes`.
> Antes: **2026-12-07** · **376-ponto-justificativa-lembretes** (em produção desde 07/12/2026
> ~05h46, no lote com 368, 369, 375 e 363b): em `/ponto` e no cartão do ponto do Início, o pedido do motivo da batida fora do horário, a oferta
> e o estado dos lembretes, "Motivo: …" e "Almoço não batido" no mês; no `/rh`, a pendência "Batida fora do
> horário" com "Marcar como vista"; em `/rh/pessoas/:id`, o motivo no mês; em `/rh/configuracao`, a seção
> "Regras do ponto" — §A.8.
> Antes: **2026-12-06** · **375-cliente-nao-informou-horario** (em produção desde 07/12/2026 ~05h46, no mesmo lote): a
> caixa "Cliente não informou o horário" na calculadora e a orientação sob os horários do Novo evento — A.7 e
> `/events/new`.
> Antes: **2026-11-25** · **363-ponto-digital** (em produção desde 01/12/2026 ~03h02, no lote com 367, 365, 362 e 359): telas `/ponto`, `/rh`
> (deixa de ser "em construção"), `/rh/pessoas/:id` e `/rh/configuracao`, o cartão do ponto no Início e o atalho
> "Bater ponto" no ícone do app — §A.8.
> Antes: **2026-11-24** · **360-conferencia-de-personagens**: telas `/admin/catalogo/conferencia` (fila)
> e `/admin/catalogo/conferencia/:itemId` (um item), e o botão "Conferir personagens" em `/admin/catalogo`.
> Antes: **2026-11-17** · **350-base-autorizada**: cartões **Consentimentos** e **Indicação e
> parceiro** na ficha (`/clientes/:id`), a faixa "Novidades" na conversa aberta, as telas `/clientes/pos-evento`,
> `/clientes/aniversarios` e `/clientes/parceiros`, o diálogo "Pós-evento" no evento (no lugar de "Pedir feedback
> da cliente") e, na avaliação pública, "Indicar uma amiga" e as duas autorizações.
> Antes: **2026-10-28** · **322-o-que-o-casting-fecha**: em `/events/:id` (aba Produção),
> o card do personagem mostra o que foi vendido sob o nome, e as vagas e talentos ganham
> "adicionado pelo sistema" / "inserido pelo comercial"; em `/events/:id/edit`, a caixa Maquiagem
> travada para quem não é superadmin.
> Antes: **2026-10-23** · **310-pagamento-loja-virtual** (lote de 23/10):
> card de pagamento em `/admin/configuracoes` com o interruptor "Pagamento da loja ligado", diálogo
> com a contagem de pedidos antes de gerar segredo novo e o erro da InfiniteTag no campo; aba
> "Pagamentos a conferir" em `/virtuais/devolucoes`; "Cancelar e abrir devolução" na Fila de
> Produção; "Aparece na vitrine" na campanha; a página do pedido com três esperas, contagem do
> servidor e o retorno do checkout lido uma vez — A.4.2 (Interações Virtuais) e A.8.
> Antes: **2026-10-22** · **315-pedido-de-cancelamento**: "Solicitar cancelamento" do Comercial
> (motivo, alcance, devolução combinada), o quadro "Cancelamento pedido — aguardando o Superadmin" com o corte por papel,
> "Recusar pedido" com confirmação, a segunda frase da faixa, o selo neutro "Cancelamento pedido", a página
> "Cancelamentos" e os dois avisos do sino — `/events/:id`, `/events/cancelamentos`, a faixa e o sino. Antes:
> **2026-10-21** · **313-desconto-e-pix-na-calculadora** (em produção desde 22/10 ~04:58): o bloco "Desconto negociado"
> na calculadora (% ou "fechar [duração] por R$"), o cheio riscado, o PIX e o BV a repassar no Resultado e no orçamento
> gerado, o selo "−N%" no histórico e o Novo evento com o cheio e a venda separados — A.7 e `/events/new`. Antes:
> **2026-10-20** · **312-cancelado-fora-das-listas**: o cancelado sai do Dia, da busca, das fichas,
> dos seletores, das filas 3D e do painel do grupo; a tela dele fica só para consulta (fora os dados de venda, o motivo e
> o desfazer), com o motivo só para Comercial, Financeiro e Superadmin; o Casting ganha na Home "Eventos cancelados —
> excluir e avisar"; a página de Cancelamentos abre ao Financeiro com filtros; o card "Cancelamentos do período" no
> Dashboard Comercial e na DRE; o selo "Cancelado" nas coisas ligadas; a avaliação pública e a ficha de figurino do
> portal dizem que o evento foi cancelado. Antes: **2026-10-20** · **306b-motivo-editavel**: o banner "Evento cancelado" do
> detalhe ganha "Editar motivo" (Superadmin e Comercial), e o campo do motivo no diálogo de cancelar
> avisa que ele aparece para quem abre o evento. Antes: **2026-10-20** · **306-dinheiro-do-cancelamento**: o diálogo de cancelar
> ganha a devolução em três modos (nenhum vem marcado), a prévia do servidor, o BV, o imposto, os
> dias do grupo, a recusa por cachê pago, a multa ao elenco e os avisos; o evento cancelado troca o
> *Resultado* pelo "Resultado do cancelamento", com "Alterar devolução" e "Lançar multa ao
> elenco"; o marcado ganha a segunda saída, cancelar; Gastos Extras trava a devolução; Comissões
> ganha "No banco", tipo e ciclo; a Planilha mostra as linhas da comissão; a DRE ganha o retido —
> A.1, A.2, A.5, A.6, A.7 e A.8. Antes: **2026-10-20** · **309-produtos-de-tabela** (em produção desde 20/10 ~09:15): card "Produtos de
> tabela" (`Combobox`) na calculadora com valor único "Preço de tabela", avisos da conta, "N
> incluído(s) no produto" no coordenador e "Gerar Orçamento" travado sem `quote.produtos`; linha do
> produto em `/orcamento/:id`; card "Produtos de tabela" + "Estimativa" em `/orcamento/configuracoes`
> — A.7. Antes: **2026-10-16** · **307-natal-papai-noel-calculadora** (em produção desde
> 16/10 ~01:25): card
> "Datas especiais" em `/orcamento/configuracoes`; dica, aviso dourado e "Recalculando…" na
> calculadora; nota no resultado — A.7. Antes: **2026-09-30** · **303-sync-nao-apaga-venda**: faixa fixa "N eventos sumiram
> do Google Agenda" no `AppShell`; selo "Sumiu do Google" na agenda; banner, quadro e diálogo
> "Devolver ao Google Agenda" em `/events/:id`; aviso `urgent` do sino em mais de uma linha;
> `/admin/sync` com `ConfirmDialog` e os seis números; "Evento em confirmação" nas três telas do
> portal. Antes: **2026-09-09** · **297-nfc-moldura-e-menu**: `/nfc/<code>` deixa de ser uma
> tela só e vira máquina de cenas (capa → abertura com som → menu de três botões → mensagem
> especial → recado da cliente); a aba Vídeos de `/3d/tags` mostra o vídeo em pé, o estado da
> conversão, peso, duração e os recados, e ganha o diálogo "Moldura e abertura" — antes dela
> **295-cookie-de-sessao-orfao**: o ERP passa a wirar
> `aoPerderSessao` como o portal já fazia — 401 em qualquer consulta zera a sessão e leva ao login
> (o cookie órfão do `beta.*` é recolhido pelo servidor na própria resposta 401). Antes:
> **2026-09-04** · **294-portal-diz-o-erro**: o portal deixa de imprimir uma
> frase só para toda falha — sessão expirada leva ao login guardando o destino, erro de rede/servidor
> mostra a causa com botão de tentar de novo e o código do erro (`ErroDeCarregamento`), e uma queda
> de sinal não desloga mais ninguém. Antes: **292-fotos-que-somem** + **293-atualizacao-cadastral**:
> foto que responde 404 vira **iniciais** em vez de quadrado quebrado em toda superfície de talento e
> figurino (`<Foto>` de `@manto/ui`), o Banco de Figurinos passa a baixar miniatura por largura, a tela
> `/fotos-documentos` do portal diz "você ainda não tem foto" no lugar da prévia quebrada, e o portal
> ganha **deep link** (`?destino=`) para o botão do e-mail de reenvio cair na tela certa.
> Antes: **272-notificacoes-internas** (sino de notificações no shell + `/notificacoes`). Antes: **270-miniaturas-catalogo** (variantes de miniatura na vitrine e no
> Banco de Talentos). Antes: **239-backlog-agosto** (rodada de 11 itens do
> backlog — ver `specs/239-backlog-agosto/`)
>
> UX nova da 239: **Catálogo** subiu para a **1ª seção do menu** (logo após Agenda), visível a
> **todos os papéis** (inclusive `REVENDEDOR_EDUCAMANTO` — o catálogo já é público, sem login); o
> item de gestão "Gerenciar catálogo" não mudou de lugar. `CastingSection` do detalhe do evento
> ganhou o **carrinho de transporte** (botão "🚗 Marcar transporte"/"🚗 Leva o carro" por papel,
> só em evento fora de SP; badge dourada "🚗 Transporte"; linha de teto + explicação da conta,
> **visível só a superadmin**, com a parcela do veículo somada quando marcado) e os **badges de
> maquiador** ("Falta maquiador" dourado/"Maquiador fechado" verde no cabeçalho da seção, 💄 ao
> lado de cada personagem com `needs_makeup`); a vaga "Técnico de Som (Presença)" virou um card
> **somente leitura** (sem cachê, sem convite, sem botão de pagamento — designação continua no
> painel de Ensaio). A aba **Comercial** ganhou o link **"Orçamento de origem"** (só quando o
> usuário consegue de fato abrir aquele orçamento). `EnsaioSection` esconde o botão **"+ Agendar
> ensaio"** quando o evento não pede ensaio e não tem nenhum já agendado (evita contradizer o
> aviso "Este evento não pede ensaio."). O diálogo de **novo pedido de produção/compra** ganhou
> `max-h-[85vh] overflow-y-auto` — parava de caber na tela em formulário longo. A **calculadora do
> EducaManto** reposicionou o card "Contratação Manto" para logo após "Dias e ensemble" (ninguém
> achava no fim da coluna), a aba marca **"· + Manto"** quando a contratação está ativa, ganhou um
> **banner** sob os cards "Sem Nota Fiscal"/"Com Nota Fiscal" avisando que esses dois valores não
> incluem a contratação Manto, **`InfoTip`** real nos ⓘ (componente novo em `@manto/ui` — hover,
> clique, toque e teclado; o `title` nativo antigo não respondia a toque nem teclado), e passou a
> desabilitar "Gerar orçamento" com aviso inline quando a contratação está ativa e nenhuma duração
> foi marcada. O **Dashboard** incluiu o link do portal na mensagem de cobrança pronta do WhatsApp,
> e a edição de evento (aba Resumo e formulário completo) ganhou um card de **avisos não-bloqueantes**
> quando a troca de tipo do evento remove ensaio/vagas automaticamente (decisão 7 da rodada).
>
> Última atualização: **2026-08-11** · Estado do repositório: pós-feature **235 (aba Personagens no
> gerenciador de catálogo)**
>
> UX nova da 235: `/admin/catalogo` ganhou uma **terceira visão, 🎭 Personagens** — uma linha por
> personagem (não por tema), com a ficha vinculada, em quantos temas ele aparece e quantos
> figurinos iguais existem. É por ali, ou pelo bloco "Reaproveitar personagem que já existe" dentro
> do tema, que o **mesmo** personagem entra em outro tema sem ser recadastrado. A ficha de figurino
> ganhou o campo **"Figurinos iguais que temos"**.
>
> UX da 234: a galeria de `/admin/catalogo/:id/editar` virou **uma grade só** (fotos salvas e
> novas juntas), **a primeira foto é a capa** (o campo de capa separado deixou de existir), o
> arraste passou a ser por ponteiro — funciona no toque e reorganiza as vizinhas ao vivo — e a
> remoção fica pendente com desfazer. E, o principal: **reordenar e salvar agora muda de verdade**
> (a ordem era aceita pela API e descartada no banco).
>
> UX da 233: quem é **pré-escalado na criação ou edição do evento** passa a receber o convite
> na hora — antes o cargo nascia com pessoa e sem convite, e nenhuma tela pedia o clique em
> "Convidar". E a ficha de figurino do portal deixou de recusar quem está escalado sem convite
> enviado: desde a 230 o evento aparecia na agenda com o link, e o link caía em 403.
>
> UX nova da 232: na avaliação do portal, **detalhar voltou a ser o caminho padrão**. O botão
> principal virou "Enviar e avaliar em detalhes →" e **rola até o bloco das partes**; "Só enviar a
> nota geral" é o desvio. Voltaram os rótulos com emoji, o cabeçalho "Avaliação detalhada", o
> "Enviar avaliação completa ✓" e o "Pular — já enviei o suficiente" — e a categoria `texto`
> recuperou o nome e a explicação que tinha no Jinja ("🎭 Show no geral — coreografia,
> posicionamento, texto e interações"), em vez de "Texto / roteiro".
>
> UX nova da 231: a **home ganhou o painel "🙋 Confirmações pendentes"** (Casting/Superadmin), com
> quem ainda não confirmou presença nos eventos de hoje em diante. Cada linha traz a ação certa:
> **"Cobrar no WhatsApp"** com a mensagem pronta para quem recebeu o convite e não respondeu, e
> **"Enviar convite"** para quem nunca recebeu. Em paralelo, um lembrete automático por e-mail
> cobra só quem já foi convidado, só na semana do evento, no máximo 2 vezes por convite e **1
> e-mail por pessoa por dia** (todos os eventos dela na mesma mensagem).
>
> UX nova da 230: **"Próximos eventos" e "Histórico" do portal passaram a listar toda escalação não
> recusada** — aceita, pendente ou **sem convite enviado**. Antes exigiam aceite, e por isso
> escondiam do artista evento que ele ia fazer (26 cargos futuros invisíveis) ou que já tinha feito e
> recebido (97 passados, R$ 36.910). Agora os totais de cachê do portal batem com a Planilha de
> Pagamentos, que sempre pagou por cargo atribuído. Convites continua listando só o que precisa de
> resposta, e o card futuro com convite pendente ganhou a linha "Falta responder este convite ›".
>
> UX nova da 229: o link **"Avaliar este evento"** passou a aparecer também nos itens do histórico
> **dentro da Agenda** — antes só existia na aba Histórico, e como as duas listas se chamam
> "Histórico", quem estava na Agenda concluía que não havia como avaliar (relato de artista em
> 10/08). O componente virou `components/RatingLink.tsx`, que lê a mesma query do crachá da aba,
> então botão e contador nunca discordam.
>
> UX nova da 228: `ConfirmDialog` saiu de dentro de `GastosRecorrentesPage` e virou componente do
> `@manto/ui`. A **exclusão em lote de pagamentos** deixou de usar o alerta nativo do navegador e
> passa pelo diálogo, mostrando quantos itens, **quanto em reais** e quantos estão fora da tela por
> causa do filtro/busca. Sobram 37 `window.confirm` no repositório — inventariados em
> `05_DIVIDA_TECNICA.md` §7.4, para trocar por tela.
>
> UX nova da 227: **a foto de perfil voltou a aparecer no Portal do Artista** — ela era pedida em
> `/uploads/…`, rota de staff, e 255 dos 259 talentos viam o ícone de imagem quebrada. E o
> **coordenador** do evento passou a ver as fichas de figurino do elenco inteiro (antes via a
> mensagem "ainda não há ficha", porque o cargo dele não tem personagem); o link na agenda agora
> só aparece quando existe ficha do outro lado.
>
> UX nova da 226: **`/financeiro/pagamentos` deixou de ser tabela-única.** Abaixo de `xl` os itens
> viram cartões empilhados (a tabela de 1040px só cabe a partir de 1280px, porque a sidebar come
> 256px), a **caixa de busca** que existia na planilha Jinja voltou — agora varrendo o dado, não o
> DOM —, os adiantamentos de salário saíram do `<details>` da célula para uma **janela sobreposta**,
> e a barra de ações em lote virou rodapé fixo no celular. Nenhum endpoint mudou.
>
> UX nova da 219: **`/talents` ganhou uma terceira aba — "Emails com problema"**, com contador, ao
> lado de Ativos e Pendentes (só `CASTING`/`SUPERADMIN`). Lista quem não está recebendo nossos
> emails, separando "caixa cheia" (avisar no WhatsApp, com mensagem já pronta no link) de "endereço
> errado" (pegar o email certo). "Resolver" fecha o endereço inteiro; corrigir o email na ficha
> também tira da fila. No cadastro público, a tela de sucesso passou a mostrar o email enviado e
> permite **corrigir só ele e reenviar** — o cadastro já está gravado nesse ponto, nada se perde —,
> e `/cadastro/confirmar/:token` é o destino do link de confirmação.
>
> UX nova da 218: onze telas de administração saíram de coluna única estreita
> (`max-w-lg`…`max-w-3xl`) para largura de desktop com blocos lado a lado — ficha e criação de
> usuário, configurações, logs (viraram tabela), desempenho, clientes e ficha do cliente, revisão e
> espaço de revisão, catálogo admin e seu formulário, ficha de figurino, configuração de preços.
> Todo grid novo leva **`[&>*]:min-w-0`**: item de grid nasce com `min-width:auto` e sem isso o
> `overflow-x-auto` das tabelas para de agir e a página estoura no celular.
>

> UX nova da 215: **`/events/:id` foi reformulada** — quatro abas (Resumo · Produção · Comercial ·
> Histórico) com a aba na URL (`?aba=`), faixa de pendências clicável no Resumo, e **edição inline
> por bloco** (o formulário `/events/:id/edit` virou item do menu Ferramentas, não mais o caminho
> obrigatório). As buscas de **talento** e **ficha de figurino** da tela ganharam foto/miniatura e
> filtro em tempo real, e a de talento mostra **quem está ocupado antes de escalar**.
>
> UX do hotfix 210: `/events/:id/edit` voltou a abrir com o horário e a descrição reais do evento
> (abria +3h e com a descrição em branco, e salvava assim); a fase de anexos de `/events/new` passa
> o id do evento recém-criado (todo comprovante falhava); "Ver memória de cálculo" mostra o
> detalhamento linha a linha em vez da mensagem de WhatsApp; **`/orcamento/:id` é nova** — é para
> onde "Gerar Orçamento" leva agora.
>
> UX novas da 207: `/agenda` ganhou campo único de busca (evento/cliente/telefone, param `q`,
> resultados Próximos/Anteriores no lugar das visões enquanto há termo); detalhe do evento
> ganhou botão "Imprimir fichas" (1 folha por ESCALAÇÃO — personagem × quem veste, pois a folha
> imprime nome e medidas do talento; hotfix fichas-por-escalacao) e exclusão de feedback p/ SUPERADMIN;
> `/admin/catalogo/:id` ganhou editor rich-text na descrição e drag de foto da galeria →
> personagem; `/avaliar/<token>` mostra CTA do Google Review após nota 5; a seção "Log de
> atividades" do evento agora só existe para SUPERADMIN (o servidor omite a chave).

Legenda de acesso — os papéis listados são os do gate **de servidor**; a navegação lateral
(`frontend/apps/internal/src/lib/navigation.tsx`) apenas espelha isso na UI.
`REVENDEDOR_EDUCAMANTO` puro (papel único) vê **somente** Agenda e EducaManto — e **entra direto
na Agenda** (feature 214): a Home não é do perfil dele, então `/` redireciona, tanto no login
quanto ao chegar por favorito. No servidor, o guard do perfil devolve **403 JSON** para a API fora
do perfil, nunca redirect (ver `docs/01`).

---

**`Dialog` do design system (`@manto/ui`, corrigido na 212).** O painel é centralizado por **flex**
num container `fixed inset-0 overflow-y-auto`, nunca por `translate` de utilitário: o painel é um
`motion.div` e o Framer Motion escreve `transform` inline, que vencia as classes de centralização —
o diálogo abria com o canto superior esquerdo no meio da tela e metade dele para fora, em 11 telas.
Diálogo mais alto que a janela faz o **container rolar**. Regra geral: não centralize com
`translate` um elemento cujo `transform` é animado.

## A. App interno — `frontend/apps/internal` (staff autenticado)

Roteador: `apps/internal/src/App.tsx`. Todas as rotas autenticadas ficam dentro de uma *layout
route* `RequireAuth` → `AppShell` (feature 173). `*` redireciona para `/`.

**Sessão que cai no meio do uso (feature 295).** `main.tsx` passa `aoPerderSessao` ao
`createQueryClient` — o que o portal já fazia desde a 294 e o ERP não. Sem isso, o 401 de uma
consulta qualquer não chegava a lugar nenhum: o login popula o cache do `/api/auth/me`
(`setQueryData(ME_KEY, user)`) e o `useCurrentUser` **engole** o 401 do próprio `me` num
`catch { return null }`, então a casca continuava desenhada a partir do cache enquanto cada tela
imprimia "Não foi possível carregar…" por conta própria. Agora um 401 em qualquer consulta zera o
`ME_KEY`, o `RequireAuth` vê `user` nulo e leva ao `/login` — em vez da tela logada com conteúdo
quebrado, que custou várias rodadas de investigação em cima do servidor.

**Menu lateral, abas de módulo e busca (feature 367).** O menu é grupo → item → aba, declarado em
`lib/navigation.tsx`, na ordem do trabalho: o botão da Agenda; (sem nome) Início · Meu ponto; **Comercial**
(Conversas, Orçamentos, Vendas, Clientes, Formulários, EducaManto, Loja virtual, Catálogo, Gerenciar catálogo);
**Elenco e produção** (Talentos, Avaliação de casting, Figurinos, Produção e compras, Impressão 3D);
**Marketing** (Marketing, Revisão); **Financeiro** (Gastos, Comissões, PIX recebidos, Painel financeiro,
Pagamentos, Cancelamentos); **Sistema** (Usuários, RH, Administração). O Superadmin vê 28 itens (eram 47) e a
Comercial 19 (eram 27).
- **Item com abas**: Orçamentos (Calculadora · Histórico · Preços), Vendas (Pipeline · Funil), Clientes (Lista ·
  Parceiros · Avaliações), EducaManto (Calculadora · Musicais · Histórico), Loja virtual (Campanhas · Gravações ·
  Devoluções), Impressão 3D (Fila · Acervo · Tags NFC), Marketing (Painel · Metas · Desempenho · Decisões ·
  Temas), Gastos (Extras · Recorrentes · Fornecedores), RH (Equipe · Configuração), Administração
  (Configurações · Desempenho · Logs · Sincronização). Cada aba é a rota de sempre; o `AppShell` desenha a barra
  (`AbasDoModulo`) acima da página quando a pessoa vê duas ou mais abas e está na raiz de uma delas. Com uma aba
  só (Casting em "Loja virtual", quem não é do Financeiro em "Gastos") o item é link direto, sem barra. Em 390 px
  as abas quebram linha.
- **Quem vê o quê** não mudou: cada item e aba usa a regra da rota (papel efetivo, "Ver como"; Conversas, Funil,
  Meu ponto e RH pelos sinais do servidor). A Comercial passou a ver o grupo Financeiro (Gastos, Comissões, PIX
  recebidos); "Cancelamentos" é um item só, do Financeiro e do Superadmin.
- **Agenda** é o botão em destaque, fixo acima dos grupos, para todos os papéis (marcado na agenda e dentro de
  um evento; não se repete na lista). **"Novo evento"** é o "+" ao lado dela, só para quem cria evento (nome na
  dica e no `aria-label`). O campo "Ir para…" saiu na 395: no lugar dele, no computador, fica o botão
  **"Buscar…"** (com a dica "Ctrl K"), que abre a busca geral (abaixo); as telas do menu viraram o grupo
  "Telas" dela.
- **Grupos recolhem** ao clique no rótulo, lembrados por pessoa no navegador
  (`localStorage["manto.menu.recolhidos.<id>"]`); o grupo da página aberta fica aberto e com o rótulo sem clique.
- As seções A.3 a A.8 abaixo seguem a ordem do menu antigo (dívida 260).

**No celular, barra de ícones embaixo (feature 385).** Abaixo de `lg` o ☰ e a gaveta lateral saem; no pé da
tela fica a `BarraInferior` (`@manto/ui`) com **Início**, **Agenda**, o **atalho do papel**, **Buscar** e
**Mais**, cada um com ícone e rótulo de uma palavra; o da tela atual fica aceso.
- **Atalho do papel** (`ATALHO_POR_PAPEL` em `lib/navigation.tsx`, a ordem é a precedência): Superadmin e
  Comercial → "Novo" (Novo evento); Financeiro → Pagamentos; Casting → Talentos; Figurino → Figurinos; Marketing
  → Marketing (Painel); Artista 3D → Impressão (Fila); Revendedor → EducaManto (ele não tem Início). Ensaio fica
  com 4 ícones. "Ver como" troca o atalho. Tela que só está no menu acende o **Mais**.
- **Mais** abre de baixo, numa folha, o menu completo (Agenda e "+", grupos, abas, troca de papel, tema,
  Sair), sem campo de busca desde a 395; fecha ao escolher, tocar fora, arrastar a alça ou com Esc. **Buscar**
  abre a busca geral em tela cheia, já com o cursor no campo e o teclado aberto.

**Busca geral (feature 395).** Um campo que encontra evento, cliente, talento, figurino, orçamento,
pré-contrato, conversa, tema, fornecedor, usuário, pedido de figurino e tela do menu. Abre pelo **Buscar** da
barra de baixo (celular, tela cheia) e por **Ctrl+K** ou pelo botão "Buscar…" da barra lateral (computador,
painel no centro com a página escurecida atrás). Componente `components/busca/BuscaGeral.tsx`, dentro da camada
"Buscar" do `AppLayout` (`@manto/ui`, prop `busca`), que fica sempre montada.
- **Campo vazio**: "Recentes" (o que a pessoa abriu pela busca, até 8, com "Limpar recentes") e a dica
  "Busque por evento, cliente, talento, figurino ou tela." (só os tipos que a pessoa recebe) mais "Use #1574
  para abrir um evento pelo número e 22/08 para ver os eventos do dia.".
- **Digitando**: resultados em grupos por tipo, o grupo do melhor acerto primeiro, até 5 linhas por grupo. A
  linha tem miniatura (redonda para gente, quadrada para figurino e tema, ícone para o resto), título com o
  trecho encontrado em destaque, uma linha de contexto (data e local do evento; telefone e empresa da cliente;
  "pelo CPF" quando casou por um dado que a linha não mostra), o **número do evento** ("#1574") e o selo
  ("Cancelado", "Pendente", "Inativo", "Arquivado"). Com mais de 5: "Ver todos em Agenda" (abre a lista do
  módulo já filtrada: Agenda, Clientes, Talentos, Figurinos, Conversas, Catálogo, Fornecedores) ou "e mais N"
  onde não há lista filtrável.
- **Teclado**: ↑ ↓ escolhem, Enter abre, Esc fecha; o foco volta a quem abriu. Clique fora do painel fecha.
- **Estados**: uma letra só → "Digite ao menos 2 caracteres."; nada encontrado → "Nenhum resultado encontrado
  para “termo”."; falha → "Não foi possível buscar. Tente novamente." com "Tentar novamente". A lista anterior
  fica na tela enquanto a nova não chega.
- **Quem vê o quê** é decidido no servidor (`docs/01` §4.3). Recentes ficam só no aparelho
  (`localStorage["manto.busca.recentes.<id>"]`), valem para os mesmos papéis de quando foram gravados, não
  aparecem nem são gravados com "Ver como" ligado, e somem ao sair do sistema.
- As listas de **Clientes** e **Figurinos** passaram a ler `?q=` do endereço (destino do "Ver todos").
- A barra de cima fica mais baixa: título da tela (o item aceso do menu; "Manto" fora dele) e o sino.
- A barra sai da frente com o teclado aberto. Rodapés fixos (Pagamentos, conferência, Preços do orçamento,
  ações em massa do catálogo) ficam acima dela por `--barra-inferior`. Área segura do iPhone pelo
  `viewport-fit=cover` do `index.html`.

### A.1 Acesso

#### `/login` — Login
- **Objetivo**: autenticar staff.
- **Acesso**: anônimo.
- **UX**: `POST /api/auth/login`, cookie de sessão HttpOnly; erro amigável em pt-BR; redireciona
  para `/`.

#### `AppShell` (moldura de todas as telas)
- Navegação lateral por seções: *(sem rótulo)* Home/Agenda/**Catálogo**/Gastos Extras ·
  **Casting** · **Produção** · **Comercial** · **Financeiro** · **Ferramentas** · **Sistema**.
- Seções sem itens visíveis desaparecem inteiras.
- Menu do usuário exibe os papéis; superadmin real tem o seletor **"Ver como"** (impersonação de
  `CASTING`/`FIGURINO`/`COMERCIAL`/`FINANCEIRO`/`ENSAIO`) — com impersonação ativa, o shell passa
  a contar **apenas** o papel simulado.
- Link **"Catálogo"** é `external: true` → abre `/catalogo/` (vitrine pública) em outra aba —
  **exceto no app instalado** (feature 320: iPhone pela Tela de Início ou "Instalar app" do
  Chrome/Edge, `estaComoAppInstalado()`), em que abre na mesma janela e o catálogo mostra a faixa
  "← Voltar ao sistema".
- **Visualizador de arquivo** (feature 320): todo "Ver"/link de arquivo do sistema (comprovante,
  nota, contrato, documento do talento, material, figurino, revisão) abre por cima da tela atual,
  em tela cheia, com "Voltar" e "Baixar" fixos no alto; foto em `<img>`, PDF desenhado pelo pdf.js
  (carregado só quando um PDF abre), outros tipos com "Este tipo de arquivo não tem prévia." O voltar
  do navegador/gesto fecha o visualizador e mantém a tela no mesmo ponto; Ctrl/⌘-clique ainda abre
  em outra aba. "Baixar" no celular abre a folha de compartilhar do aparelho. Link de outro site
  (comprovante da InfinitePay, material em link) segue abrindo fora.
- Navegação nova para outra tela começa do **topo** (feature 320); voltar pelo histórico não sobe.
  **Feature 239**: saiu da seção Comercial (onde vivia ao lado de "Gerenciar catálogo") e subiu
  para a 1ª seção do menu, logo após Agenda, com `isVisible: everyone` — visível a **todos os
  papéis internos, inclusive `REVENDEDOR_EDUCAMANTO`** (o catálogo já é público, sem exigir
  login; não fazia sentido escondê-lo de quem só vê Agenda e EducaManto). "Gerenciar catálogo"
  não mudou de lugar (`admin-catalogo`, continua restrito a Comercial/Financeiro/Superadmin).
- **Sino de notificações (feature 272)** — slot `headerActions` do `AppLayout`, renderizado na
  **linha da marca da sidebar** (desktop) e à direita da **barra superior do mobile, fora do
  drawer**. Badge com a contagem de não lidas (`9+` acima de 9; polling de 60 s só da contagem,
  pausado em aba oculta, refeito ao voltar o foco). Clique abre um popover (para a direita da
  sidebar no desktop; sob a barra no mobile): últimas 20 agrupadas por dia, ícone por `kind`
  (formulário, estrela, recusa), vermelho quando `urgent`, "Marcar todas como lidas" (com teto
  `ate_id`) e "Ver todas". Clicar num item marca lida (otimista) e navega para `link_path`.
  Fecha em Esc e clique fora; foco volta ao sino; `aria-live` só quando a contagem sobe. O
  revendedor EducaManto não vê o sino. Sem toast, sem som. **Feature 303**: o kind
  `evento.sumiu_google` usa o ícone `CalendarX` (o do selo da agenda), e todo aviso `urgent` deixa
  de ser cortado numa linha — título em até duas, corpo em até três (`line-clamp`), com o texto
  inteiro no `title`; os `info` seguem numa linha.
  **Feature 339**: `evento.tipo_show` (ícone `Music`, Casting + Ensaio + Superadmin, menos quem
  trocou) e `evento.vaga_sobrando` (ícone `UserMinus`, Casting + Superadmin); os dois abrem o
  evento, onde a faixa espera o "Ciente" da pessoa, e são `urgent` com o evento em até 7 dias.
  **Feature 306**: `evento.cancelado` (ícone `CalendarX`) avisa a equipe de Ensaio, um por pessoa
  por ato que derrubou ensaio ("Evento cancelado: <título>", com os ensaios no corpo), e
  `evento.cancelado_escala` (ícone `UserX`) avisa o Casting, um por dia cancelado com escalados
  ("Evento cancelado: tire os N artistas da escala e avise cada um pelo WhatsApp"); este abre a aba
  Produção do dia (`?aba=producao`) e é `urgent` quando o dia é em até 7 dias. O Superadmin, que é
  quem cancela, não recebe nenhum dos dois.
  **Feature 315**: `evento.pedido_cancelamento` (ícone `FileX`) avisa cada Superadmin do pedido do
  Comercial, com data, venda, recebido, escalados, alcance, quem pediu e o motivo (`urgent` em até 7 dias ou já
  passado); `evento.pedido_decidido` (ícone `CalendarCheck`) responde só a quem pediu: "Pedido recusado — …",
  "Evento cancelado — …", "Dia dd/mm cancelado — …" e "Evento excluído — …" (este sem link).
- **Faixa "N eventos sumiram do Google Agenda" (feature 303)** — `FaixaSumidosGoogle`, montada no
  `AppShell` antes do `<Outlet />`: fixa no topo de toda tela do shell (`sticky top-14 lg:top-0
  z-[25]`, 40 px, vermelha), para Superadmin e Comercial pelo **papel efetivo** (quem decide é o
  `pode_ver` do servidor; o "Ver como" vale). Sem botão de dispensar: some quando a marca sai. Um
  evento: a barra é link para ele (a partir de `sm`, com título e data). Vários: a frase abre a
  lista por urgência (futuros, passados, sem data; `e mais N` acima de 100); Esc e clique fora
  fecham e devolvem o foco. Poll de 60 s, só no shell; a régua de abas do evento e as âncoras da
  Home somam os 40 px quando ela está na tela (`useFaixaSumidosVisivel`, observer passivo). Em
  375 px: uma linha só, sem título.
  **Feature 315**: a mesma barra vermelha ganha a frase "1 pedido de cancelamento aguarda decisão" / "N pedidos de
  cancelamento aguardam decisão" (ícone `FileX`; em 375 px "N pedidos de cancel."), com o seu botão e a sua lista — um
  pedido é link direto; as duas frases dividem a barra quando há sumiço e pedido, separadas por um traço. Some quando o
  pedido é decidido.

#### `/notificacoes` — Notificações *(feature 272)*
- **Acesso**: qualquer usuário interno (a caixa é do próprio usuário); **sem item de menu** — a
  entrada é o "Ver todas" do sino (exceção registrada em `docs/04` §8).
- **UX**: `PageHeader` com "Marcar todas como lidas"; abas **Não lidas (n)** / **Todas**; mesma
  `NotificacaoItem` do popover, agrupada por dia; "Carregar mais" por cursor (`next_before`); na
  aba "Não lidas" a linha sai da lista ao ser lida (200 ms, respeita `prefers-reduced-motion`).
- **API**: `GET /api/notificacoes` · `POST /api/notificacoes/<id>/lida` · `POST /api/notificacoes/lidas`.

---

### A.2 Home e Agenda

#### `/` — Dashboard
- **Objetivo**: visão do dia/semana com pendências por papel.
- **Acesso**: todos exceto `REVENDEDOR_EDUCAMANTO` puro.
- **API**: `GET /api/dashboard` (`dashboard_service.py`).
- **Vínculos**: cards levam a Agenda, Casting, Figurino e Financeiro.
- **Feature 367 — o Início é uma caixa de entrada.** Saíram os cartões do topo e a grade de painéis em duas
  colunas (um fechado ao lado de um aberto deixava meia tela vazia). À esquerda, a **lista de filas**
  (`components/home/ListaDeFilas.tsx`): primeiro as que têm urgência ou não carregaram, depois as que têm
  pendência, e as demais numa linha "Em dia ✓" (cada nome abre a fila); sob "Consultar", "Desempenho do período"
  e "Cargos dispensados" (Superadmin). Cada linha traz a contagem, o selo "N urgentes" e o detalhe ("R$ … em
  aberto"). À direita, **uma fila aberta por vez**, em largura cheia, com o conteúdo e as ações de sempre
  (`SectorPanel fixo`, sem recolher). A fila escolhida mora no endereço (`/?fila=comercial`); sem escolha abre a
  primeira urgente, senão a primeira com pendência; sem nenhuma, "Tudo em dia ✓". Chave desconhecida cai na
  padrão. Chaves: `notas`, `minhas_pecas`, `oficina`, `casting`, `cancelados`, `confirmacoes`, `figurino`,
  `ensaio`, `pix_conferir`, `pix_sem_comprovante`, `comercial`, `contratos`, `sem_valor`, `formularios`,
  `recorrentes`, `desempenho`, `dispensados`. A ordem e a fila padrão vêm de `lib/filasDoInicio.ts` (puro). Os
  números de cada fila e a linha "N pendências no total" são os de antes; "Cancelados a avisar" e as duas de PIX
  aparecem com a própria contagem e não entram nessa soma. **No celular** é uma coisa de cada vez: a lista e, ao
  tocar, a fila com "‹ Filas" para voltar (o voltar do aparelho também devolve à lista). Onde os textos abaixo
  dizem "card" e "o painel abre sozinho", leia "linha da lista" e "a fila sobe para o topo".
- **Feature 323 — painel "🧾 Notas a emitir"**, o primeiro da Home, só do Superadmin real (some no "Ver como").
  Toda nota pedida e ainda não emitida, **sempre urgente** (card "Notas a emitir" no topo com N urgentes; o painel
  abre sozinho). Cada linha: valor (ou "Valor a definir"), selo "Urgente", "ISS retido · <município>" e "Evento
  cancelado" quando for o caso; tomador com CNPJ/CPF (vermelho "CNPJ não informado" quando falta), e-mail e
  endereço; evento (link para a aba Comercial), data e "pedida por <nome> em dd/mm às hh:mm"; a **discriminação**
  pronta (referência → "Personagens para evento dd/mm" ou "Apresentações Educamanto — dd/mm" → "Vencimento: dd/mm"
  → dados do Inter → observações). Botões "Copiar discriminação" e "Inserir nota" (PDF/imagem; manda o valor e a
  data junto, senão o PATCH apagaria o valor) — inserida, a nota fica emitida e a linha sai. Vazio: "Nenhuma nota
  a emitir.".
- **Feature 298 — painel "📝 Formulários sem evento na agenda"** (substituiu os quatro números da
  266, que contavam o histórico importado e diziam 1.347): logo depois do "💼 Comercial", mesmo
  gate, **respeita "Ver como"**. Dois grupos — "A data informada ainda vai chegar" (a mais próxima
  em cima) e "A data informada já passou" (a mais recente em cima) —, 6 linhas e "Mostrar todas".
  Cada linha: cliente (ou o nome escrito no formulário), data informada, distância em palavras
  ("hoje", "amanhã", "em N dias", "passou há N dias", pelo "hoje" de SP do servidor — não o
  `formatRelativeDay`, que usa o relógio do navegador), tipo "Festa"/"Corporativo" e "chegou há N
  dias"; fundo vermelho (0–7 dias) ou âmbar (8–30 e todo "já passou"), sem cor com > 30 dias ou
  data suspeita. Marcas em ordem fixa: "data suspeita", "preencheu N vezes" (abre os formulários da
  cliente, cada um com "Este é o que vale") e "já tem outro formulário com evento". Ações: "Criar
  evento" (COMERCIAL/SA → `/events/new?form_response_id=`) ou "Abrir" (FINANCEIRO →
  `/formularios?resposta=`), e "Encerrar…" (diálogo com os motivos do servidor; "Outro" pede a
  frase, com erro apontado no campo). Faixa "Parece ser o evento de DD/MM — Ligar / Não é este"
  ("Não é este" pede confirmação e é definitivo); ligar com cliente divergente mostra as duas
  clientes no topo do painel com "Usar a cliente do evento neste formulário". A linha resolvida
  sai animada (sem transição com movimento reduzido). Vazio: "Nenhum formulário esperando evento
  ✓". Card da visão geral: formulários sem destino; urgentes = os das linhas vermelhas. Toda ação
  recarrega Home, `/formularios`, busca e sino (`invalidarDestinoDeFormulario`).
- **Feature 299 — o painel "💼 Comercial" virou dois, "💼 Cobranças" e "🏷️ Sem valor"**, cada um
  com o card de mesmo nome no topo (mesmo gate `show_comercial`, respeita "Ver como"). O grupo é uma
  venda só: a linha é a do principal, com a marca "grupo de N eventos".
  - **Cobranças**: toda venda com saldo de R$ 1,00 ou mais desde a data de início, em ordem de cor
    e, na cor, de vencimento. A linha diz a cliente (ou o título), "evento DD/MM/AAAA", o selo em
    pt-BR ("Atrasado", "Vence hoje", "Vence em N dias", "Sinal pendente"; "sem sinal" ao lado no
    vermelho), "vence DD/MM" (+ "(data combinada)" e "venceu há N dias") e "Recebido R$ X de R$ Y —
    falta R$ Z"; ação "Abrir cobrança" (`?aba=comercial`).
    **Feature 306**: com devolução aprovada no grupo (o corte de um dia), a linha diz "Recebido R$ X
    (devolvidos R$ W) de R$ Y", e o saldo, o "quitado" e o sinal descontam o devolvido.
  - **Sem valor** (a lista "Evento sem valor de venda"): dois grupos, "Ainda vai acontecer" (hoje
    incluído, o mais próximo em cima) e "Já aconteceu" (o mais recente em cima), com a régua da 298
    (vermelho até 7 dias); "a definir" ou "R$ 0,01 (valor simbólico)", "já recebeu R$ X". Ação "Pôr
    o valor" → `/events/<id>?aba=comercial&editar=venda`, que abre a venda já em edição com o foco
    no valor de venda final (dois cliques até salvar); quem não edita a venda (FINANCEIRO) vê
    "Abrir".
  - **Cards e total**: o número dos cards comerciais — e, desde a 299, também o de Formulários — é o
    de linhas para agir (vermelhas e amarelas); "N pendências no total" soma esses números e o
    `count` dos painéis de operação; "R$ X em aberto" soma todas as cobranças, cinza inclusive. O
    card "Sem valor" diz embaixo "N eventos sem valor desde DD/MM" (todas as linhas, cinza
    inclusive), como o "N formulários sem evento desde DD/MM" do card de Formulários; o rodapé do
    painel lista o que fica fora (cortesia, ensaio, compromisso interno, Loja Virtual, cancelados e
    os outros eventos de um grupo).
  - **Estados**: vazio "Nenhuma cobrança em aberto ✓" / "Todos os eventos têm valor de venda ✓"
    (card "Em dia ✓"; só cinza = 0 sem ✓). A lista que não carregou mostra "Não foi possível
    carregar …" com "Tentar de novo": o painel nasce aberto, o cabeçalho diz "não carregou", o card
    "Não carregou" e o topo "uma lista não carregou" — nunca o ✓.
  - As peças de lista (`components/home/GrupoDeLinhas`, `LinhaDaHome`, `lib/homeListas.ts`) são as
    do painel de Formulários, extraídas. A linha resolvida sai ao voltar para a Home: os hooks de
    venda, comprovante, orçamento, parcela, criar, editar e cancelar invalidam `['dashboard']`.
- **Feature 317 — painel "✍️ Contratos"** (`components/home/PainelContratos.tsx`), logo depois de
  Cobranças, com card de mesmo nome (número = linhas vermelhas/amarelas + a conferir; embaixo "N
  aguardando assinatura"). Mesmo gate `show_comercial`; a cortesia entra. Grupos: **Para cobrar**
  (contrato aguardando, evento de hoje em diante — linha com o selo do prazo "Vence amanhã / em N
  dias", "enviado por WhatsApp/e-mail", "Cobrado por Fulana em DD/MM, HH:MM" e o botão **"Cobrar
  contrato"**, que copia a mensagem e registra a cobrança), **Venceu ou foi recusado** (sempre
  vermelho), **Venda sem contrato** (só evento nos próximos 30 dias, régua 7/30), **A conferir** (só
  festa de hoje em diante; botões "É de “título” (DD/MM)" para as sugestões e "Não é de nenhuma venda"
  com confirmação) e, recolhido, **Já aconteceu sem contrato assinado**. O nome da cliente abre o
  evento; cada linha tem um botão só (dois espremiam o texto na coluna estreita). Cores pela régua do
  contrato (pior entre prazo — 0–1 dia vermelho, 2–3 amarelo — e evento — 7/30). FINANCEIRO vê tudo
  sem os botões. Integração desligada: só o Superadmin vê o painel, com "Integração com a ClickSign
  desligada". Falha → aviso com "Tentar de novo", nunca o ✓.
- **Desde a 206 é a única `/` da plataforma.** O dashboard Jinja foi aposentado: a raiz do Flask
  responde 301 para `https://app.mantoproducoes.com.br`. Painéis atuais: Casting, Figurino,
  Comercial (cobranças), Contas recorrentes, Performance e Cargos dispensados — **menos** blocos
  do que a home Jinja tinha (ver o aviso em `01_SISTEMA_E_BANCO.md` §3.16). Lista incompleta desde
  a feature 231 (o painel "🙋 Confirmações pendentes" não está listada acima — ver nota da 231 no
  cabeçalho deste documento).
- **Feature 312 — "🚫 Eventos cancelados — excluir e avisar"** (Casting e Superadmin, acima de "Confirmações
  pendentes", só com itens): agrupada por evento (o título e a data no cabeçalho do grupo, com link), uma linha por
  artista ainda escalado num evento cancelado futuro (fora quem recusou e a vaga de presença), com **Avisar no
  WhatsApp** — "Oi, <nome>! O evento "<título>" de DD/MM, em que você faria
  <personagem>, foi cancelado. Qualquer dúvida, fale com a gente." (sem link do portal; "sem WhatsApp no cadastro"
  quando falta) — e **Tirar da escala** (confirmação). A linha some ao tirar; o bloco some com a lista vazia; o sino
  `evento.cancelado_escala` do dia fica lido quando sai o último. É a única tarefa que um cancelado gera.
- **Feature 239**: a mensagem pronta de **"Cobrar no WhatsApp"** (painel "Confirmações
  pendentes", feature 231) passou a incluir a URL raiz do Portal do Artista no texto —
  `GET /api/dashboard` manda `portal_url` (mesma fonte usada nos e-mails automáticos); com a env
  `PORTAL_URL` ausente, `portal_url` vem `null` e o link é omitido em vez de sair quebrado.
- **Redesign 2026-08-20 (triagem por cards)**: a home deixou de ser uma pilha de listas abertas.
  UX atual: (1) **visão geral no topo** (`HomeOverview.tsx`) — um card compacto por setor com
  contagem de pendências, selo vermelho de urgentes e contexto extra (R$ em aberto no Comercial,
  "N sem convite enviado" nas Confirmações); tocar no card abre e rola até o painel
  (`scroll-mt` compensa o topbar sticky do mobile); (2) linha-resumo "N pendências no total ·
  N urgentes"; (3) **painel nasce aberto só se tem item urgente** (escolha manual da pessoa
  prevalece depois); (4) **listas truncadas em 6 linhas** (`ListaTruncada`) com "Mostrar todas as
  N" — as consultas já vêm ordenadas por data, então o topo é o mais próximo de acontecer;
  (5) desktop = grade de 2 colunas de painéis (mobile continua 1 coluna); (6) o painel Casting
  ganhou o subgrupo **"Convites recusados"** — `rejected_invites` já vinha da API (231) e era
  descartado pela tela; recusa cujo cargo já voltou para `pending` não conta duas vezes.
  `SectorPanel` agora aceita modo controlado (`open`/`onOpenChange`) e `urgentCount`.
- **Feature 308**: os painéis Casting e Figurino não listam evento com 🟧/🟠 no começo do título
  (compromisso interno — gravação, visita técnica, troca de figurino com parceira; inclusive o
  `🟧 - ENSAIO`). Para o **SUPERADMIN**, cada linha de "A escalar" tem **Dispensar** ao lado do
  "Abrir", e o card "Cargos dispensados" virou lista com **Restaurar** (antes só a contagem).
  Casting não vê os botões e o servidor recusa (403). Pendência de evento passado continua.
  Sem mudança de backend: tudo deriva do `GET /api/dashboard` existente.
- **Correção 346**: o painel **Figurino** lista só evento de hoje 0h (SP) em diante
  (`corte_figurino`): figurino de evento que já aconteceu não tem mais o que separar, e com o corte
  de 01/06 o painel juntava meses de pendência marcada "URGENTE". O evento de hoje fica até o fim
  do dia. O **Casting** continua com a pendência de evento passado (308: o pagamento depende da
  escala).
- **Painel "📈 Performance" (2026-08-20, `HomePerformance.tsx`)**: voltou à Home depois da
  migração (a API já calculava; a tela não desenhava). **Somente leitura e só para o superadmin
  real** — o gate é do servidor: `GET /api/dashboard` devolve `performance: null` para quem não
  é SA e durante o "Ver como", e aí o card some. Seletor segmentado 7 dias / 30 dias /
  Personalizado (datas + Aplicar; período inválido mantém o card com instrução em vez de sumir).
  Três métricas: **Casting escalado** (cargos com talento ÷ total, barra verde ≥ 90 %, dourada
  ≥ 70 %, vermelha abaixo), **Figurino pronto** (mesma régua) e **Cachês escalados** (soma de
  `cache_value` dos cargos escalados no período — a vaga de Presença fica de fora, decisão 10 da
  239). O período entra na chave da query (`["dashboard", periodo]`) com `keepPreviousData`, para
  a troca não piscar a visão geral. Rótulo "Cachês escalados" é deliberado: o campo `money_total`
  é custo de cachê comprometido, não receita.

#### `/agenda` — Agenda
- **Objetivo**: enxergar os eventos por período.
- **Acesso**: todos (inclusive `REVENDEDOR_EDUCAMANTO`).
- **UX**: 3 modos de visualização controlados por querystring (`?view=month|list|day&date=`) —
  **Mês** (`CalendarGrid`), **Lista** (`AgendaListView`) e **Dia** (`DayTimelineView`, linha do
  tempo). Clicar num dia da grade navega para `view=day`. Toolbar (`AgendaToolbar`) troca período
  e modo. Transições com Framer Motion respeitando `useReducedMotion()`.
- **Selo "Sumiu do Google" (feature 303)** — `SeloSituacao`, lido de `situacao` do servidor (nunca
  recombinado na tela): selo completo (ícone `CalendarX` + texto, tooltip "Sumiu do Google Agenda
  — percebido em dd/mm/aaaa") na **Lista**, na **busca** e no bloco detalhado e na lista "Sem
  horário" do **Dia**; só o ícone no chip do **Mês** (que mantém a cor da categoria e leva o texto
  no `title`) e no bloco curto do Dia. Evento cancelado nunca mostra o selo — e, desde a 312, não
  aparece em visão nenhuma nem na busca (o Mês e a Lista já o escondiam; o Dia e a busca passaram a
  esconder). Quem precisa dele vai à página de Cancelamentos ou ao card do período.
- **Selo "Cancelamento pedido" (feature 315)** — o mesmo `SeloSituacao` para `exclusao_solicitada`: badge neutra
  com o ícone `FileX` e tooltip "Cancelamento pedido em dd/mm/aaaa" (sem data nas listas que mandam só o código); no
  chip do Mês e no bloco do Dia, o texto vai no `title`. Os outros dias de uma venda cujo 1º dia tem pedido de "todos
  os dias" mostram o mesmo selo (o servidor manda a `situacao` herdada).
- **Quem está fora (feature 396, só Superadmin real)** — no **Mês**, faixas de vários dias no topo de cada
  semana, como evento de dia inteiro do Google Agenda: "Férias · Nome" (azul), "Folga · Nome" (verde),
  "Ausência · Nome" (dourado, sem o motivo) e o dia sem expediente pelo nome ("Natal", neutro). Ponta reta onde o
  período continua na semana vizinha; a faixa de pessoa abre `/rh/pessoas/:id`; o resto da célula segue levando ao
  dia. Mês sem evento mas com folga mostra a grade. No **Dia**, a linha "Fora hoje:" (`ForaHoje`) com as mesmas
  etiquetas. A Lista não mostra. Quem não é Superadmin não faz o pedido.
- **API**: `GET /api/agenda`, `GET /api/agenda/day/<date_str>`; `GET /api/rh/folgas?inicio=&fim=` (396).
- **Vínculos**: cada evento abre `/events/:id`.

#### `/events/new` — Novo Evento *(reconstruída na feature 184)*

> **Feature 333**: "Criar evento" de um orçamento ligado a uma ficha (mandado pela conversa) já traz a cliente em
> "Clientes associados" como **Contratante**, sem repetir a ficha que já estiver na lista.
- **Objetivo**: cadastrar um evento com **100 % de paridade de campos** com a tela antiga, em uma
  única página. É a tela mais crítica do comercial.
- **Acesso**: `COMERCIAL`, `SUPERADMIN` (`_can_create_event()` → `_CAN_CREATE`).
- **Estrutura — 8 blocos** (`components/EventFormBlocks/`):
  0. **Orçamento** (`OrcamentoBlock`, correção 326) — o primeiro bloco. Sem orçamento: a busca do
     histórico (`OrcamentoPicker`, a mesma do vínculo 273 da aba Comercial) e "Vincule o orçamento
     já feito…". Ao selecionar, o `orcamento_id` vai para o endereço (a entrada do "Criar evento" do
     histórico) e o pré-fill roda **só nos campos que a pessoa não alterou à mão**; o elenco do
     orçamento vem primeiro, na ordem dele (o teto do cachê casa por posição), quem tinha o mesmo
     nome leva talento/figurino/cachê e o personagem digitado que o orçamento não tem vai para o
     fim. Vinculado: "Orçamento de <cliente> · data · local", os botões de duração (1–4h e "Outra
     (h)", que antes ficavam num cartão depois de Dados do evento), **Trocar** e **Desvincular**
     (tira os cachês do orçamento; o que ele preencheu fica). Orçamento que já virou evento vivo é
     recusado no bloco, com "abra o evento" — a criação responderia 409.
  1. **Cliente e pré-contrato** (`ClienteBlock`) — busca de cliente (`ClientPicker`),
     **"+ Cadastrar nova cliente"** inline (`POST /api/clientes/quick-create`, reaproveita cliente
     existente se o telefone bater), seletor de **relação** por cliente (Contratante, Assessora,
     Mãe/Pai, Familiar, Outros) e vínculo com resposta de formulário (`FormResponsePicker`).
     **Correção 326**: o que foi digitado na busca abre o cadastro rápido já preenchido (nome, ou
     telefone quando é número), e o telefone tem máscara (`mascaraTelefone` de `@manto/ui`:
     `(11) 98765-4321`; com `+` ou mais de 11 dígitos, DDI — `+55 (11) …`, `+351 …`). A mesma máscara
     vale no "Nova cliente" de `/clientes`.
  2. **Dados do evento** (`DadosEventoBlock`) — tipo, data, horários, local, descrição. Tipo
     `SHOW` exibe o aviso *"Eventos SHOW sempre geram ensaio automaticamente"*.
     **Local/Endereço do evento** é um **`GoogleAddressInput`** (feature 195): sugestões do Google
     Places conforme se digita (debounce 350ms, a partir de 3 letras), escolher uma grava o
     endereço normalizado. Continua aceitando digitação livre para locais que o Google não conhece.
  3. **Elenco** (`ElencoBlock`) — linhas dinâmicas de personagem/equipe com
     **`CharacterAutocomplete`**: busca visual com **miniatura de foto**, restrita a
     **Personagens filhos ativos** do catálogo (Temas pai não aparecem); ao selecionar, preenche
     nome **e `figurino_sheet_id`**. Sem foto → placeholder, sem quebrar o layout. Botão
     **"Gerar título automaticamente"** monta `(TIPO) PERSONAGEM 1 + PERSONAGEM 2` e para de
     sobrescrever assim que o título é editado à mão. Flags por linha: `needs_makeup`,
     `is_singer`, cachê e talento.
     **Feature 195 — os três `<select>` do bloco viraram `Combobox` pesquisáveis com miniatura**
     (Princípio X.1/X.2): *Buscar figurino* (miniatura **quadrada** da foto da ficha, via
     `photo_url`), *Pré-escalar talento específico* e *Coordenador específico* (avatar
     **circular**, via `photo_face_path` + `assetUrl()`). Digitar filtra em tempo real ignorando
     acentos; setas/Enter/Esc navegam; sem foto salva aparece o placeholder de iniciais (talentos)
     ou 🎭 (figurinos).
  4. **Valores e comissões** (`ValoresBlock`) — valor cheio × valor de venda com **percentual de
     desconto calculado em tempo real**, transporte, acréscimos, cortesia/permuta, vendedor.
     Máscara BRL sempre via `@manto/money`. **"Data da venda" nasce preenchida com hoje**
     (hotfix 267b): o formulário clássico prefilhava e o React não — 44 vendas entraram sem data
     entre 05/08 e 02/09/2026 e sumiram da Planilha de Pagamentos. O servidor também assume hoje
     quando uma venda nova chega sem data (`event_ops.resolver_data_da_venda`); o prefill é para
     a pessoa ver a data que vai valer.
     **Feature 299 — "Valor a definir"**: botão no padrão da cortesia (e excludente com ela) que
     esconde os valores e avisa que o evento fica em "Sem valor" na Home; marcar num evento que tinha
     valor avisa, no lugar, que o valor será apagado e a comissão a pagar, cancelada. Sem a marca, o
     valor precisa ser de R$ 1,00 ou mais — o R$ 0,01 de "segurar a data" é recusado no navegador e
     no servidor — e o foco chega ao campo de valor também no 400 do servidor (os `MoneyInput`
     passam por `Controller`, com `id` e `ref`). Na edição, o evento vazio ou zero abre marcado; o de
     R$ 0,01 abre desmarcado e salva sem mexer no valor; o outro evento de um grupo abre com a marca
     travada e o link para o principal, sem vendedor, data da venda nem forma de pagamento.
  5. **Forma de pagamento e comprovantes** (`PagamentoBlock`) — campos condicionais: *Faturado* →
     vencimento; *Dividido no PIX* → parcelas (2–12). Múltiplos comprovantes, cada um com valor.
  6. **Contrato** (`ContratoBlock`) — upload do arquivo + "Contrato já assinado".
  7. **Observações** (`ObservacoesBlock`) — texto, foto e link, com rótulo opcional.
  \+ Reembolso de despesas da cliente (descrição, valor, nota fiscal opcional).
- **Validação (US2 da 184)**: erro `onBlur` imediato com borda vermelha espessa e mensagem
  específica; ao submeter inválido, banner no topo **e** no rodapé e **auto-scroll suave até o
  primeiro campo com erro, com foco nele**; o destaque some assim que o campo é corrigido.
  Schema em `lib/eventFormSchema.ts`.
- **Anexos**: `PendingAttachmentsPanel` guarda os arquivos escolhidos e os envia em **fase 2**,
  depois que o evento já existe (os endpoints de arquivo precisam do `event_id`).
- **Feature 298 — a partir de um formulário** (`?form_response_id=`): lê
  `GET /api/formularios/respostas/<id>/para-evento` (os dois vocabulários — site e carga WhatsForm)
  e preenche **campo a campo** (nunca `reset`: data da venda e vendedor ficam) data, hora, fim,
  local do evento (no corporativo, o endereço do evento — nunca o da empresa), tipo, pagamento,
  cliente (ou abre sozinho o cadastro rápido, que ganhou e-mail e CPF/CNPJ, já preenchido),
  personagens e observações rotuladas (Tema, Aniversariante, Espaço, Briefing…). Campo que veio
  do formulário leva o selo **"do formulário"**; o que não entrou aparece no próprio campo com a
  explicação do servidor e o texto da cliente. Valor, vendedor e título nunca vêm do formulário.
  **Data suspeita** (antes da chegada ou a mais de 2 anos): "Adicionar à Agenda" continua ativo;
  salvar sem trocar a data nem marcar "A data está certa" aponta o campo e rola até ele. Se a
  cliente já tem evento sem formulário desde o corte, uma faixa oferece "Ligar a este evento".
  Se a cliente do formulário diverge da do evento, o aviso oferece "Usar a cliente do evento neste
  formulário" e "Abrir o evento". Formulário que já tem evento → 409 inline, sem tocar o Google.
  **Feature 305**: criando de orçamento com BV, um quadro sob os valores mostra "BV · 10% → R$ X no
  total de R$ Y (2h)" (valor do servidor, por duração), avisa quando a venda difere do total ("o BV
  acompanha na mesma proporção, calculado ao salvar") e pede **"Quem recebe o BV"** e **"PIX de
  quem recebe"**, obrigatórios — sem eles a tela não envia e foca o campo; o 400 do servidor também
  cai neles. Cortesia ou "Valor a definir": o quadro diz que o BV entra depois, pela aba Comercial.
  **Feature 313**: de orçamento com desconto, o "valor antes do desconto" nasce com o **cheio** da duração e o "valor de
  venda" com o **final** (`precoDaDuracao` em `lib/eventCreate.ts`; orçamento de antes: os dois iguais); o selo "N% de
  desconto" do `ValoresBlock` usa a mesma regra da proposta (uma casa, para baixo). "Outra (h)" vai de 5 a 24 h pelo
  `extra_por_horas` do servidor (acima disso os valores zeram e a tela pede "acima de 24 h, digite o valor"; orçamento de antes: a régua de sempre).
  O quadro do BV mostra o BV já com o desconto (`valores_final`) quando a venda é o total do orçamento; venda digitada
  à mão → "calculado ao salvar". O vínculo 273 da aba Comercial mostra o mesmo BV com desconto.
  **Feature 375**: de orçamento feito com "Cliente não informou o horário" (`prefill.horario_nao_informado`), o
  horário de início nasce vazio e o `DadosEventoBlock` mostra, sob os dois horários: "A cliente não informou o horário
  no orçamento. Informe o horário combinado: o adicional noturno só entra no limite de cachê se o evento começar às 19h
  ou depois." (`orientacaoDoHorario`, só na criação). O início continua obrigatório.
  **Feature 391**: de orçamento com horários separados o evento nasce com início e fim do período, a duração cobrada
  dele (os quatro botões têm o mesmo preço) e a descrição "HORÁRIOS SEPARADOS / 16h15 às 17h15: Rainha de Bolas / … /
  Coordenação: 16h15 às 18h45" — só nos campos que a pessoa não mexeu.
- **Vinda da conversa** (feature 349, `?conversa=<id>`): lê o painel da venda (`GET /api/conversas/<id>/venda`), põe a
  ficha da conversa como Contratante (sem repetir a do orçamento) e o vendedor = quem atende a conversa, se estiver
  na lista de vendedores (senão o padrão de sempre); manda `conversa_id` no `POST /api/events` e, salvo, relê as
  Conversas (a etapa e a perda mudam).
- **API**: `GET /api/events/new/options`, `/prefill` · `POST /api/events` (+ endpoints de
  `contracts`, `payments`, `invoices`, `observations`, `reimbursements`).
- **Vínculos entre módulos**: Catálogo → Elenco (auto-vínculo da Ficha de Figurino) ·
  Cliente ↔ Evento · Orçamento (`orcamento_history_id`) · Google Calendar (o evento é criado lá
  primeiro; falha devolve **502** com mensagem amigável).

#### `/events/:id/edit` — Editar Evento
- **Objetivo**: mesma tela unificada da criação, pré-preenchida — substitui as várias ações
  soltas da tela de detalhe.
- **Acesso**: `_can_edit_event()` (`COMERCIAL`, `SUPERADMIN`).
- **UX**: mesmos 7 blocos; o elenco é **reconciliado** por `role_id` (não substituído);
  novos anexos entram ao lado dos existentes. Agrupamento comercial e sincronização com o Google
  não são alterados pela edição. Herda automaticamente os comboboxes visuais e o
  `GoogleAddressInput` da feature 195 — os blocos são os mesmos componentes da criação. Ao abrir um
  evento já salvo, o endereço existente aparece no campo **sem** consultar o Google (só o que o
  usuário digitar dispara busca).
- **Maquiagem (feature 322)**: para quem não é superadmin, a caixa "Maquiagem" de cada personagem
  (inclusive o acrescentado agora) vem desabilitada, com a frase "Só o superadmin muda a maquiagem
  depois que o evento existe." abaixo da lista e no `title`; o servidor ignora a mudança. Na criação
  (`/events/new`) a caixa continua livre.
- **API**: `PATCH /api/events/<id>`.

#### `/events/:id` — Detalhe do Evento
- **Objetivo**: painel operacional completo do evento.
- **Acesso**: todos os autenticados; **ações** gateadas por papel. **O que existe na tela é o
  que o servidor serializa** — nenhum bloco é escondido por CSS.
- **Crédito da cliente (feature 400)**: painel na aba Comercial, para Comercial e Superadmin. Mostra o
  crédito que a festa gerou, o que foi usado nela (**Desfazer**) e o saldo da cliente (**Usar nesta
  festa**). **Reduzir a festa** (Superadmin) ou **Solicitar redução** (Comercial) muda só o valor da
  venda e divide a sobra entre crédito e PIX; o pedido fica no painel até o Superadmin aprovar ou
  recusar. O diálogo de cancelar ganha "Deixar crédito para outra festa", ao lado da devolução. O
  mesmo saldo aparece na ficha da cliente.
- **Avisar grupo (feature 392)**: botão no cabeçalho para quem edita o evento (some no cancelado).
  Abre a janela `AvisarGrupoDialog`: título (atalhos "Entrou evento", "Mudança no evento",
  "Lembrete"), caixas do que vai na imagem (Personagens, Data e horário, Local, Sobre o evento e
  Observação geral ligados; Figurino com foto desligado), campos editáveis e, por personagem, a
  observação e a foto escolhida nas abas Ficha / Catálogo / Outra ficha / Sem foto, cada miniatura
  com "Ver grande". Prévia da imagem ao vivo à direita (embaixo no celular). "Copiar imagem" e
  "Compartilhar" gravam o aviso no evento e põem o PNG na área de transferência (ou abrem o
  compartilhar do celular); "Salvar aviso" só grava. Reabrir parte do último aviso salvo. O
  último aviso aparece no painel **"Aviso para a equipe"** no topo das abas Resumo e Produção; os
  anteriores ficam num acordeão.
- **Layout (feature 215 — substitui o mural de duas colunas da 190)**: **quatro abas**
  (`Tabs` do design system) com a aba ativa na URL (`?aba=resumo|producao|comercial|historico`),
  para deep-link e F5 caírem no mesmo lugar. A régua de abas é **sticky no topo** e rola na
  horizontal no mobile. Uma aba só existe se o payload trouxe algum bloco dela — Comercial e
  Histórico somem para quem o RBAC não serializou. Dentro de cada aba, duas colunas a partir de
  `xl`; abaixo disso, coluna única. **Motivação**: para o `SUPERADMIN`, que recebe todos os
  blocos, a tela da 190 empilhava 16 painéis sem hierarquia (~4000px no desktop, o dobro no
  mobile), e o mesmo personagem aparecia duas vezes (em *Casting* e em *Figurino*).
  - **Endereço tocável (feature 347)**: o endereço do evento, no cabeçalho (o ícone de local
    substitui o "•" de antes) e no "Local" de *Dados do evento* em modo de leitura, é um
    `EnderecoNoMapa` de `@manto/ui`. O toque abre "Abrir endereço" com o endereço inteiro e
    **Google Maps**, **Apple Mapas** e **Waze** (44px cada), links universais em outra aba que
    abrem o app instalado ou o site do serviço, mostrando o local (a rota fica a um toque, no app).
    Sem endereço, nada tocável ("Local" = "—"). O mesmo componente está nos cards do portal.
  - **Faixas de aviso (feature 339)**, logo abaixo do menu e antes da faixa "Sumiu do Google
    Agenda": uma por aviso pendente **da pessoa logada** — "O evento virou SHOW" / "O evento deixou
    de ser SHOW" (quando e por quem, o que conferir, e a lista viva dos escalados: personagem —
    artista, com o cachê só para quem já o vê no elenco; o Ensaio lê só os nomes) e "Vaga a mais".
    Cada uma tem **"Ciente"** (loading no botão, erro inline "Não foi possível registrar. Tente
    novamente."), que some com a faixa **só para quem clicou** — o Matheus e o Diogo confirmam cada
    um por si. Abrir o aviso pelo sino não apaga a faixa. A mutação mora no `EventHeader` (a faixa
    desmonta no sucesso). Componente `components/EventDetail/AvisosDoEvento.tsx`.
    **Feature 390**: na "Vaga a mais" de um personagem que **saiu** do título, quando o título pede
    um nome sem artista, a faixa ganha **"É o mesmo personagem"** (só Casting e Superadmin, fora do
    cancelado). Com um nome, abre a confirmação "<Artista> passa a ser <NOVO>. Pessoa, cachê e convite
    continuam." com "Confirmar" e "Voltar"; com vários, primeiro os nomes como botões de escolha. O
    erro do servidor aparece no próprio quadro. Componente `components/EventDetail/MesmoPersonagem.tsx`.
  - **Cabeçalho** (fora das abas): título, badge de tipo, faixa horária, badge de confirmação e
    o menu **"⋯ Ferramentas"** (`KebabMenu` com `triggerLabel`) — Sincronizar · Exportar elenco
    (modal com seleção de campos e cópia: Personagem, Nome completo, Data de nascimento, CPF, RG,
    Link documento, Top, Bottom, Calçado, Altura, WhatsApp e Cachê — os quatro campos de
    documento/nascimento só chegam no JSON para Casting/Comercial/Superadmin, feature 222; a caixa
    "Cachê" só aparece para Casting/Superadmin, `show_casting`, feature 370) · Editar no Google Agenda ·
    Confirmar dados do evento ·
    Cobrança · Cobrar reembolsos · Marcar evento como confirmado · Pedir feedback da cliente ·
    **Editar tudo (formulário completo)** · **Excluir ou cancelar** (só `SUPERADMIN`) ou
    **Solicitar cancelamento** (`COMERCIAL` — features 224 e 315; desabilitado com a frase do servidor no ensaio e no
    dia com cachê pago, e com "Pedido de <nome> aguardando o Superadmin" quando já há pedido). Itens
    indisponíveis ficam desabilitados **com `title` explicando o porquê**.
    **"Calcular hora extra" (feature 374)** — item do menu para Casting, Comercial, Financeiro e
    Superadmin, em todo evento que entra na regra (some no cancelado, no grupo, no EducaManto e no evento sem
    venda). Abre o `HoraExtraDialog` (`components/EventDetail/HoraExtraDialog.tsx`): antes do dia do evento, só a
    frase da regra e "Fechar"; no dia, oito blocos de tempo (30 min a 4h), a lista de quem fica (caixa de seleção
    por pessoa, "+ R$" e o valor por hora; quem vê cachê lê "Cachê: R$ atual → R$ novo"), "Fora da conta" com o
    motivo, "Cachês a mais" e o término de → para. A conta vem do servidor a cada mudança (a anterior fica
    esmaecida até a nova chegar). **Casting**: "Copiar para o WhatsApp" e "Elenco confirmado" (fecha com "Elenco
    confirmado. A Comercial foi avisada."); nenhum valor de cliente na tela. **Comercial e Superadmin**: bloco
    "Para a cliente" (funções vendidas, imposto da nota quando há, "A cliente paga", venda de → para), "Copiar
    mensagem para a cliente" e "Revisar e aplicar", que leva à etapa de conferência (o que muda na venda, nos
    cachês e no término; caixa "O horário já está certo. Não alterar o término do evento."; aviso dourado para
    cachê já no banco) e ao "Aplicar hora extra". Com conta "aguardando", o diálogo abre nela e mostra quem
    confirmou o elenco. Evento mudado no meio: faixa "O evento mudou desde que a conta foi aberta. Confira a conta
    refeita." e nada é gravado. Aviso do servidor depois de aplicar (comissão paga, nota, contrato, Google) fica
    no diálogo até "Fechar". Conferido a 390 px, sem rolagem lateral.
    **Aba Comercial — painel "Hora extra no dia do evento" (feature 374)** — `HorasExtrasPanel`, entre Acréscimos
    e Parcelas; só aparece com registro. Cada conta mostra o tempo, a situação (Aguardando a cliente · Aplicada ·
    Descartada · Desfeita), quem ficou e quanto recebeu, "Cachês a mais", "Funções vendidas", "A cliente paga
    (× 1,5)", o término e quem confirmou, aplicou e encerrou. Aguardando: "Descartar" (confirmação) e "Abrir
    conta"; aplicada: "Desfazer" (confirmação que diz o que volta; a recusa do servidor aparece no diálogo).
    **Diálogo "Solicitar cancelamento" (feature 315)** — `PedirCancelamentoDialog`: motivo (texto longo); no 1º dia
    de uma venda com outro dia vivo, "Todos os N dias" ou "Só este dia — a venda passa para o dia dd/mm" (N e o dia
    vêm do servidor, `escolha_do_alcance`), sem opção marcada; em outro dia da venda, "o pedido vale só para ele";
    a devolução combinada com a cliente — Devolver tudo / parte / Não devolver, sem opção marcada (num dia só, sem
    "tudo"), valor em Parte, quem recebe e PIX em Tudo e Parte — e, no pedido de um dia só, o novo valor da venda;
    na venda virtual, só o motivo. "O que está em jogo" (venda e recebido da tela; o que o cancelamento faz) e
    "Depois de enviado, só o Superadmin fecha o pedido". "Enviar pedido" só com tudo preenchido; os erros do
    servidor ficam no campo; ao lado do botão desabilitado, "Falta informar: …". Recusa de estado (outro pedido chegou
    antes, o dia ficou bloqueado) fecha o diálogo e a frase do servidor sai na linha de aviso do cabeçalho; o 409 de
    cachê pago no "todos" fica no diálogo (com os dias), para escolher "Só este dia". Nenhuma conta de dinheiro: máximo
    e mínimo são do cancelar.
    **Feature 306**: no evento cancelado, "Editar tudo" some (a edição em bloco não corrige venda;
    o servidor recusaria); no marcado, o item do Superadmin vira **Cancelar evento**.
  - **Banners** acima das abas (feature 224): evento **cancelado** ("Evento cancelado em DD/MM";
    motivo e autor só para Comercial, Financeiro e Superadmin — feature 312, Q9; para os outros a
    linha não existe — e o aviso "Saiu da agenda e das listas do sistema; fica na página de
    Cancelamentos e no card 'Cancelamentos do período'. A tela fica só para consulta; só os dados de
    venda (valores, comprovantes, devolução, multas) continuam editáveis, pelo Superadmin") e
    **cancelamento pedido** aguardando o Superadmin (feature 315, `QuadroDoPedido`: data, quem pediu, alcance,
    motivo e devolução combinada — cada um só quando o servidor manda, pelo corte por papel; o alcance em texto pronto
    do servidor ("todos os 3 dias da venda"); "sem devolução informada" no pedido de antes do deploy; para o autor, "Se a
    cliente voltar atrás, avise o Superadmin — só ele fecha o pedido"; no outro dia de uma venda com pedido de "todos",
    "Pedido feito no 1º dia da venda" com link),
    este com os botões "Analisar e decidir" e "Recusar pedido" (confirmação com motivo opcional, que vai a quem
    pediu) para o Superadmin. O diálogo de cancelar mostra o mesmo quadro, só leitura, depois do resumo de impacto
    — nada é copiado para os campos. O
    diálogo de exclusão abre com o resumo de impacto — venda, quanto a cliente já pagou, elenco
    escalado e comissão em jogo — e diz qual das duas ações vai acontecer **antes** de
    confirmar. O evento vazio vira "Excluir de vez" (o principal de um grupo pede antes tirar os
    satélites, com "Ir para o painel do grupo"); o cancelamento é o diálogo do item seguinte.
  - **Diálogo de cancelar (feature 306)** — `ExcluirEventoDialog`, só para o Superadmin
    (`can_delete`). Nenhuma conta de dinheiro no navegador: todo número vem do impacto
    (`GET …/impacto-exclusao`) ou da prévia. O topo diz "Este evento será cancelado, não excluído"
    com a venda, o já recebido **do grupo**, contrato, escalações, comissão já paga e gastos
    vinculados, e que a comissão e o BV passam a acompanhar o que a Manto reteve (num grupo, também
    que num dia só acompanham a venda nova do grupo; na Loja Virtual a frase não aparece); no marcado, "Este
    evento já não está no Google Agenda: nada será removido de lá". Motivo obrigatório. Os blocos,
    na ordem:
    - **Devolução à cliente**: "A cliente pagou R$ X" ("— dá para devolver até R$ Y" quando já
      houve devolução) e três modos, **nenhum marcado ao abrir**: *Devolver tudo* (o máximo do
      servidor, só leitura), *Devolver parte* (o valor digitado) e *Não devolver*. Em Tudo e Parte,
      "Quem recebe" (sugere o nome da cliente uma vez por abertura), PIX e observação; a devolução
      entra aprovada em Gastos Extras e vai à Planilha do mês. Sem pagamento com valor, só "Não
      devolver" fica habilitado, com o aviso dos comprovantes sem valor ("corrija na aba
      Financeiro").
    - **BV do parceiro**: sem campo de valor. Por BV, o cheio e o que acompanha o retido ("R$ X a
      pagar na Planilha"; "Sem retido, o BV sai da Planilha"; o pago "fica pelo valor pago, sem
      acerto ao parceiro"); faltando, "Quem recebe o BV" e "PIX do BV" são obrigatórios.
    - **Imposto sobre o retido**: só com nota fiscal; obrigatório (0 vale), com a referência
      "<alíquota>% do retido = R$ X" — vale o que for informado.
    - **Efeito do cancelamento**: a prévia (`?devolucao=`, 400 ms depois de parar de digitar, a
      mesma conta da execução) diz "A Manto retém R$ X", a comissão cheia → a do retido, com o
      desconto ou o acréscimo e o repasse em que entra, e o BV a pagar.
    - **Dias do grupo**: os dias vivos, com os selos "este", "1º dia" e "cachê pago" (o dia já
      cancelado fica como está). No 1º dia com outro dia vivo, a escolha **Todos os dias do grupo**
      (a venda inteira; cada dia vivo sai da agenda) ou **Só este dia** ("A venda, os comprovantes,
      a comissão, o BV, as parcelas, a nota e o contrato passam para DD/MM — <título>", o dia vivo
      mais cedo); o resto do diálogo só aparece depois da escolha. No **corte** (um dia que não é
      o 1º, ou "Só este dia"): "Novo valor da venda do grupo" (nasce com a venda de hoje, até
      ela), só *Devolver parte* e *Não devolver*, sem BV nem imposto; a prévia (`&venda_nova=`) diz
      a devolução mínima ("devolva pelo menos R$ X — ou aumente o valor") e o efeito no grupo (a
      comissão da venda do grupo passa a R$ X, com o ajuste, e o BV a pagar do grupo).
    - **Cachê pago**: escalação paga ou no banco num dia que o ato alcança recusa o cancelamento —
      "Há cachê pago ao elenco", com os dias, "Ir para Gastos Extras" (a devolução se lança lá) e
      sem o botão de cancelar; no 1º dia, a recusa vem depois da escolha, que fica à vista.
    - **Multa ao elenco (opcional)**: uma linha por escalação (artista, vaga e dia) dos dias
      alcançados, com o cachê de referência, "faltavam N dias" (ou "foi há N dias") e "Sem PIX no
      cadastro: a multa vai à Planilha sem chave"; vazio é sem multa; cada multa vira um Gasto
      Extra aprovado a pagar ao artista. Não existe na Loja Virtual, onde o diálogo pede só o
      motivo ("o dinheiro segue o pedido") e mostra os avisos.
    - **Avisos**: "O ensaio de DD/MM HH:MM também será cancelado (no Google Agenda também), e a
      equipe de Ensaio é avisada no sistema"; "N artistas recebem o e-mail de cancelamento (M sem
      e-mail cadastrado). O Casting é avisado no sistema para tirar os artistas da escala e
      avisá-los pelo WhatsApp".
    - **Envio**: "Cancelar evento" fica desabilitado até tudo estar informado, com a primeira
      pendência escrita embaixo ("Escolha quanto devolver à cliente.", "Informe o imposto retido (0
      se não houve).", "Conferindo a devolução mínima…"…). A prévia que o servidor recusa (o valor
      acima do pago, por exemplo) vira pendência com a frase dele e aparece no campo do valor, em
      qualquer modo. A recusa do servidor cai no campo
      (`fields`) ou vem na frase dele — uma devolução pendente em qualquer dia do grupo, por
      exemplo, pede "aprove ou rejeite antes de cancelar"; `ja_cancelado` recarrega o evento e
      fecha; `max_devolucao_mudou`, `grupo_mudou`, `sem_outro_dia_vivo` e `cache_pago` rebuscam o
      impacto e zeram a escolha dos dias. Sem `regime` no impacto (backend antigo na janela do
      deploy): "O sistema está atualizando — tente em um minuto". Quando o Google não confirma a
      remoção, ou o ambiente não o altera, o diálogo fica aberto com "Evento cancelado." e o aviso
      (que cita os ensaios a conferir).
  - **Evento marcado "Sumiu do Google Agenda" (feature 303)** — `SumiuDoGoogleBanner`, entre o
    banner de cancelado e o de exclusão solicitada (o do sumiço vem primeiro). Para todos: a
    marca, "percebido em dd/mm/aaaa", que o evento continua valendo e que a edição fica só no
    sistema até a devolução. Comercial (`can_request_delete` sem `can_delete`): "A decisão é do
    Superadmin — conte a ele por que o evento saiu do Google Agenda." Superadmin (`can_delete`):
    o quadro **"O que está em jogo"** (venda, pago pela cliente, comissão — "(estimativa)" quando
    for —, BV, escalados e, quando existem, contrato, comprovantes e grupo; no **satélite** as
    linhas de dinheiro dão lugar a "Venda do grupo — os valores estão no evento principal" com
    link), os botões **Devolver ao Google Agenda** e, desde a 306, **Cancelar o evento** (os dois com
    largura total no celular), a linha "Devolva ao Google se o evento continua valendo; se ele foi
    cancelado de verdade, cancele — a devolução do dinheiro, a comissão e o BV se acertam no próprio
    cancelamento" e o recolhível "O evento já foi recriado
    à mão no Google?" com três passos. O diálogo (`DevolverAoGoogleDialog`, `ConfirmDialog`) diz
    "Será recriado como: <título> — <data e horário>" (dia inteiro como "(dia inteiro)"), avisa
    quando a data já passou e que os convidados e ensaios não voltam; recusa do servidor (inclusive
    a trava do ambiente local) aparece dentro dele, e não fecha durante o envio. Depois de
    devolver, a linha `aria-live` do cabeçalho diz o resultado. Enquanto marcado: "Editar no
    Google Agenda" some (o servidor manda o link nulo), **Sincronizar** continua e responde que o
    evento não está no Google, e desde a 306 o item do menu vira **Cancelar evento** e, como
    **Analisar e decidir**, abre o diálogo já no cancelar (o impacto do marcado é sempre
    `acao: "cancelar"`), com o motivo no `title` ("devolva-o ao Google Agenda ou cancele o
    evento"). A exclusão do marcado segue recusada pelo servidor. Cancelar desmarca o evento, e a
    faixa do `AppShell` some sem esperar o poll. "Recusar pedido" e "Solicitar cancelamento"
    seguem.
  - **Aba Resumo**: **faixa de pendências** (chips *Elenco 2/2 escalados*, *Presença*,
    *Figurino n/m com ficha*, *Logística sem maquiagem e saída*, *Agenda n com conflito*,
    *Contrato*, *Recebimento*, *Evento confirmado* — verde quando resolvido, dourado quando não;
    **clicar leva para a aba que resolve**) · *Dados do evento* (**editável inline**) ·
    *Resumo para WhatsApp* (descrição do
    Google/Kommo convertida de HTML para texto puro, monoespaçada, com botão copiar) ·
    *Observações*.
  - **Aba Produção**: *Casting* · *Equipe de apoio* (mesmos cards, `role_type="extra"`, inclusive
    o card somente-leitura da vaga de Presença — feature 239) · *Figurino* · *Ensaios* (o botão
    "+ Agendar ensaio" some quando o evento não pede ensaio **e** não tem nenhum já agendado —
    feature 239, evita contradizer o aviso "Este evento não pede ensaio." logo abaixo) ·
    *Logística & trajeto* · *Materiais de ensaio* · *Presente 3D* · *Pedido virtual*.
    Em *Logística & trajeto*, quando o evento é futuro, tem elenco escalado e está **sem horário**
    de maquiagem ou de saída, aparece um aviso acima do formulário (feature 302) — o chip da faixa
    de pendências descobre, o aviso explica por que importa: desde a 302 o Portal do Artista mostra
    esses horários no card do evento, e sem eles o artista descobre por WhatsApp ou não descobre.
    O critério é a **hora**, nunca o local: o campo "Local de saída" já nasce preenchido, então
    local sozinho é resíduo do formulário. A mensagem "Copiar convite" do Casting passou a dizer
    **Função** para cargo e a traduzir o local de maquiagem — mandava `📍 Local: manto`.
  - **Navegação para fora (feature 266)**: o nome de cada cliente vira link para `/clientes/:id`
    (texto puro quando não há nome — um link chamado "—" não diz para onde vai); o talento
    escalado leva a `/talents/:id` **pelo avatar e pelo nome, nos dois cards** (o do personagem e
    o de Presença — linkar só um deixaria a mesma pessoa clicável numa lista e morta na de baixo;
    o avatar leva `aria-label` porque o `AvatarThumb` é decorativo); e o pré-contrato ganha link
    para `/formularios?resposta=<id>` **nos dois ramos** — o `DataRow` só aparece sem permissão de
    edição, então quem tem `can_edit_core` (o caso normal do comercial) vê a linha "Ver resposta
    completa" abaixo do `FormResponsePicker`.
  - **Aba Comercial**: *Clientes* (**editável inline**) · *Pré-contrato* (**editável inline**) ·
    *Comercial — dados da venda* (**editável inline**: bruto/desconto/final, transporte, comissão,
    forma de pagamento, parcelas, datas, vendedor, nota fiscal, cortesia/permuta; correção 388: com "Parcelado
    (datas)" somem "Parcelas" e "Vencimento do pagamento" e abre o bloco "Parcelas (vencimento e valor)" — uma
    linha data + valor por parcela, "Adicionar parcela", ✕ (a partir de duas) e "Soma das parcelas · valor de
    venda final", em vermelho com "Confira os valores." quando difere mais de R$ 1,00; linha incompleta trava
    o salvar com "Preencha a data e o valor de todas as parcelas."; feature 323: com
    "Cliente solicitou nota fiscal" abrem os **Dados da nota** — "CNPJ ou CPF do tomador" (em branco, vale o do
    cadastro, mostrado na ajuda), "Referência do cliente", "ISS retido pelo tomador" → "Município da prestação *",
    "Observações para a nota"; a leitura mostra Tomador, ISS, Referência e Observações; o mesmo bloco abre sob o
    chip "Precisa de nota fiscal" na criação e no "Editar tudo"; o card de notas fiscais mostra "pedida por") · painel
    **"Acréscimos"** (editável; feature 305: BV com "Quem recebe" e "Chave PIX" obrigatórios, "% do
    preço" no BV, valor com vírgula, BV pago travado, origem sob a linha, erro na própria linha) ·
    **alerta da 305** quando o orçamento tem BV e a venda foi digitada sem ele (no painel Acréscimos,
    sob o valor de venda e na edição completa), com **"Lançar o BV"** abrindo o editor preenchido em
    reais; depois de salvar a venda, "O BV acompanhou a venda: de R$ X para R$ Y" · painel **"Orçamento"** (feature 273, sucessor da linha
    "Orçamento de origem" da 239): com orçamento vinculado, chips do que foi vendido ("Fora de SP ·
    110 km", "2 coordenadores", "Maquiagem em 2", "Show · técnico de som"), "Abrir orçamento",
    **"Aplicar ao evento"** (equipe + fora de SP; nunca apaga nem rebaixa), "Trocar" e
    "Desvincular", e a frase do que a aplicação fez; sem orçamento, `OrcamentoPicker` (busca em
    `/api/orcamento/historico?q=`, que desde a feature 301 devolve os orçamentos de todo o comercial —
    cada linha do resultado mostra de quem é) e, em evento **sem venda**, a
    opção de aplicar também os valores de 1h/2h/3h/4h; evento importado do Google sem venda ganha o
    aviso do que o painel resolve. Só COMERCIAL e SUPERADMIN (`can_edit_core`) veem os botões; o
    FINANCEIRO vê o painel só para leitura. **Feature 301**: o resumo do orçamento passa a vir para
    todo o comercial, mesmo quando o orçamento é de outra pessoa — o painel mostra os chips, **de
    quem é** e "Abrir orçamento". Quem pode *mexer* no vínculo é dito pelo servidor em
    `venda.orcamento.pode_gerir` (autor do orçamento vinculado, ou superadmin): sem essa flag,
    "Aplicar ao evento", "Trocar" e "Desvincular" não são renderizados, e no lugar deles aparece a
    frase que nomeia o autor e a saída. A tela **não deduz** mais permissão da ausência do
    orçamento no payload — com a visibilidade restaurada essa dedução seria sempre falsa e os três
    botões apareceriam para todo mundo, para o servidor recusar depois do clique. `tem_orcamento`
    continua para quem não tem o módulo (FINANCEIRO): "vinculado a um orçamento que o seu perfil
    não abre". O 409 "já vinculado a outro evento" vem com link para esse evento ·
    *Resultado* (grade de KPI: venda,
    custo de cachês, gastos extras, comissão e **lucro líquido** em verde/vermelho, + lista dos
    gastos extras aprovados; no principal vivo de um grupo, cachês, gastos e BV contam só os dias
    vivos — feature 306; no evento cancelado dá lugar ao *Resultado do cancelamento*, abaixo) ·
    *Situação do contrato* (feature 317, `ContratoClickSign.tsx`: selo com a situação da venda —
    "Assinado em DD/MM", "Aguardando assinatura — vence em N dias", "Venceu sem assinatura", "Recusado
    pela cliente", "Sem contrato na ClickSign", "Assinado (marcado à mão)" —, nome do contrato, canal,
    prazo, última cobrança, "Não é desta venda — desligar" com confirmação, faixas "Achamos um
    contrato que parece desta venda [É desta venda]" e o diálogo "Ligar contrato da ClickSign" com
    filtro; igual em todos os dias do grupo) · *Contrato assinado* (o PDF que a ClickSign assinou
    entra aqui sozinho, marcado) · *Notas fiscais* · *Comprovantes de pagamento* (badge "Quitado"
    pela regra da 299: recebido do grupo, folga de R$ 1,00, nunca na cortesia; desde a **382**, ao lado do
    "Recebido X de Y", o botão **Quanto fica no cartão** abre o mesmo diálogo do orçamento com o campo
    "Valor a cotar" editável — vem com o que falta da venda, "Sugerido: o que falta desta venda."; venda
    quitada, cortesia, sem valor ou cancelada abre zerado com "Informe o valor a cotar."; abaixo de R$ 100
    avisa que a operadora pode não oferecer todas as parcelas. **382, Entrega 2**
    (`components/EventDetail/LinksCartao.tsx`): ao lado, **Gerar link de cartão** — só aparece com a chave da
    InfinitePay configurada, para quem pode inserir comprovante, em venda viva com pelo menos R$ 1,00 a
    receber. O diálogo traz "Valor do link" com o que falta (acima do que falta acusa no campo e desliga o
    botão), a validade ("O link vale até … e aceita um pagamento só.") e, se já há link aguardando, o aviso
    "Ao gerar outro, o anterior é cancelado." com o botão **Cancelar o anterior e gerar**; depois de gerar vira
    "Link gerado", com o endereço, **Copiar mensagem** (texto pronto para o WhatsApp) e **Copiar link**. Abaixo
    do resumo, a lista **Links de cartão**: o que aguarda (valor, selo "Aguardando pagamento", validade, quem
    gerou, copiar e **Cancelar link**, que avisa que a InfinitePay mantém o link aberto até vencer); o que foi
    pago e pede conferência ("Para conferir: pago depois de o link ser cancelado."); e, recolhido, "N links
    encerrados" (pago, cancelado, vencido). Enquanto há link aguardando a tela relê o evento a cada 20 s: o
    pagamento aparece sozinho na lista de comprovantes como **Cartão pelo link · 6x · conta · data**, selo
    "automático" e **Ver recibo** (o recibo da InfinitePay, em outra aba), sem "Anexar comprovante") ·
    *Reembolsos*.
    Menu ⋯ (COMERCIAL/SA): **"📝 Cobrar contrato"** depois de "💸 Cobrar reembolsos", ativo só no
    principal/avulso com contrato aguardando; desativado com o motivo no `title`; no cancelado some com
    o bloco comercial. O chip "Contrato" do Resumo passa a mostrar a situação da venda.
  - **Hotfix 215b na aba Comercial e na edição completa**: a "Taxa de comissão (%)" fica travada
    para quem não é Superadmin ("Só o Superadmin altera a taxa."), e o "Vendedor responsável" já
    preenchido fica travado para quem não é Financeiro nem Superadmin ("Só o Financeiro ou o
    Superadmin troca o vendedor."); vazio, a Comercial escolhe. Na edição completa o vendedor
    travado aparece como texto, no lugar do seletor.
  - **Feature 338 na aba Comercial (EducaManto com responsável)**: o formulário da venda ganha
    "Comissão do vendedor" (R$, `MoneyInput`, com a ajuda "O valor inserido na calculadora do
    EducaManto. Vai inteiro para o vendedor e sai do lucro do responsável."); a leitura mostra a
    linha "Comissão do vendedor" quando há valor. Some na cortesia. No cancelado, o campo fica
    travado ("No evento cancelado, a comissão do vendedor é a do ato."). O erro do servidor sai no
    campo, com o foco nele. O quadro "Resultado" ganha o card **"Comissão do vendedor"** (valor e
    nome) ao lado de "Comissão" — que passa a mostrar só a comissão do evento, com o nome de **quem
    a recebe** (no EducaManto, o responsável) em vez do vendedor do evento. Só no card Comercial: a
    edição completa, a criação e o Jinja não têm o campo.
  - **Feature 348 na aba Comercial — frente e origem da venda**: o formulário da venda ganha **"Frente"**
    (seletor com as cinco frentes do marketing, logo abaixo dos valores). A frente escolhida, ou a sugestão
    **certa** pelo título (`(EDU`/EducaManto, tipo CORP, "15 anos"/"casamento"…, loja), vem selecionada; a
    sugestão **por exclusão** (festas) fica vazia, com "Sugestão pelo título: Festas. Selecione a frente da
    venda.", e salvar a venda sem escolher dá "Selecione a frente da venda." no campo, com o foco nele. A
    leitura ganha as linhas **"Frente"** ("Festas · sugerida pelo título" quando ninguém escolheu) e
    **"Origem da venda"** quando a venda tem conversa: o contato que a trouxe ("Anúncio da Meta: “título” ·
    campanha · conjunto", "Publicação: …", "Site: campanha · código #XXXXX" ou "Conversa sem anúncio nos 90
    dias anteriores") e, embaixo, "Conversa com <nome>" e **"Ver conversa"** (para quem usa as Conversas:
    Comercial e Superadmin; o Financeiro lê sem o link). Conferida em desktop e 390 px.
    **Desde a 369** o seletor tem sete frentes (Festa infantil, Festa de 15 anos, Casamento, Corporativo, Festa
    adulta, EducaManto, Loja virtual) e a sugestão certa também vem do formulário ligado. Marcada pela sugestão:
    "Sugerida pelo formulário. Confira antes de salvar." (ou "pelo título"); sem sugestão certa: "O título e o
    formulário não dizem a frente. Selecione a frente da venda.". Na leitura: "Festa adulta · sugerida pelo
    formulário", "· sugerida pelo título" ou "· a confirmar". A edição completa e a
    criação não têm o campo (a criação grava sozinha só a sugestão certa).
  - **Feature 299 na aba Comercial**: o valor vazio ou zero aparece como "A definir" (nunca
    "R$ 0,00"), o simbólico com a marca "valor simbólico" e, no outro evento de um grupo, "no evento
    principal" com o link. O `PATCH /comercial` recusa o valor novo entre R$ 0,01 e R$ 0,99, com o
    erro no campo que o servidor nomeou (bruto ou valor final) e o foco nele. "Comprovantes de
    pagamento" diz "Recebido X de Y — falta Z" **do grupo**, com "Inclui R$ X em comprovantes de
    outros eventos do grupo" (com os links), e o "Quitado" usa a folga de centavos; no satélite,
    "Este evento é parte do grupo … A venda está no <título do principal>" (link), "Recebido no
    grupo …" e "neste evento: R$ W". A cortesia diz "Recebido R$ X · cortesia ou permuta", sem
    "falta" nem "Quitado". Sem valor, "Recebido R$ X · valor de venda a definir" (com o "Inclui R$ X"
    quando houver), e no outro evento de um grupo cujo principal está sem valor, "Recebido no grupo
    R$ X · valor de venda a definir" — nunca "de R$ 0,00". O chip "Recebimento" diz, nesta ordem,
    "valor a definir", "cortesia ou permuta" ou "no principal", e o menu "Cobrança" do satélite
    explica que a cobrança está no principal. O orçamento oferece aplicar valores também sobre o
    R$ 0,01; para o FINANCEIRO o painel do orçamento continua só leitura (a lista de orçamentos e o
    vínculo são do vendedor dono). `?editar=venda` abre a venda em edição (é o destino do "Pôr o
    valor" da Home).
  - **Evento cancelado (feature 312 — só consulta)**: com `flags.somente_consulta`, cada seção esconde o que grava
    (dados do evento, clientes, contratos, logística, observações, figurino e "Imprimir fichas", ensaio, presentes 3D,
    confirmar e "Pedir feedback" no menu, renomear o grupo, excluir avaliação); ficam os desfazer — **Desligar o
    formulário** no Pré-contrato e o ✕ do presente 3D (`desfazer_*`) — e, na escala, **Tirar da escala** e o WhatsApp
    para Casting e Superadmin, com "Evento cancelado: exclua os escalados e avise cada um pelo WhatsApp." enquanto
    houver escalado — o WhatsApp é o mesmo **Avisar no WhatsApp** da Home (mensagem pronta; "sem WhatsApp no
    cadastro" sem número). Na aba Comercial, para quem não é Superadmin, "Evento cancelado: só o Superadmin altera os
    dados de venda." uma vez no topo. As pendências do Resumo ("Elenco 0/5", "Presença"…) não aparecem. Uma recusa
    `cancelado` (aba aberta antes do cancelamento) recarrega o evento (`aoRecusarMutacao` do QueryClient) e a caixa
    do cancelado mostra "O que você pediu não foi feito: <frase do servidor>" com **Entendi** (o formulário onde a ação
    foi pedida pode ter desmontado com a recarga).
  - **Evento cancelado (feature 306)**: a tela fica para consulta, e o que mexe em dinheiro é do
    Superadmin — os botões seguem `flags.can_edit_venda_cancelado` (somem no "Ver como") e o
    servidor confere o papel real; aos demais, 409 `cancelado` ("Este evento está cancelado: só o
    Superadmin corrige os dados de venda."), mostrado no painel. O bloco `event.cancelamento` vem
    para quem vê o comercial; PIX, comissão, BV, imposto e taxa, só para quem vê o financeiro.
    - **Editar motivo** (feature 306b; `EditarMotivoDialog`, `PATCH …/motivo-cancelamento`): botão no
      banner "Evento cancelado", pela flag `can_edit_motivo_cancelado` (Superadmin ou Comercial;
      some no "Ver como" de outro papel). O diálogo abre com o texto atual e avisa que o motivo
      aparece para quem abre o evento, e que o texto novo substitui o antigo no histórico e nos
      outros dias do grupo cancelados junto. O vazio volta no campo ("Explique o motivo do
      cancelamento."). O dinheiro e os avisos não mudam.
    - **Resultado do cancelamento** (`ResultadoCancelamento`, no lugar do *Resultado*, que contaria
      a devolução como custo e o BV cheio; o `kpi` nem vem no payload): *Pago pela cliente*,
      *Devolvido* (cada devolução com o estado: a pagar, no banco, paga), *Retido pela Manto*,
      *Comissão do retido* (beneficiário, a cheia e "ver em comissões", que abre
      `/financeiro/comissoes` no ciclo e no vendedor da linha viva mais recente, recortado no
      evento), *BV que conta* e *Imposto retido*; embaixo, as devoluções (quem recebe, PIX, data,
      valor e estado) e, no antigo 1º dia de uma passagem, "A venda passou para <título>
      (DD/MM/AAAA)", com link. No **dia cortado** e no **satélite** de um "todos", que não têm venda
      própria, os cards são *Pago no grupo* e *Devolvido no grupo* — sem retido nem comissão do retido,
      que moram no 1º dia —, o dia cortado ganha *Venda do grupo* ("era R$ X antes do corte"), e uma
      frase leva ao 1º dia ("A venda continua no 1º dia do grupo…: a comissão e o BV acompanham a venda
      de lá"; no satélite, "A venda, o retido e a comissão deste cancelamento estão no 1º dia…").
    - **Alterar devolução** (`AlterarDevolucaoDialog`, `PATCH …/devolucao`; venda, legado e dia
      cortado): o novo **total** devolvido (no dia cortado, o daquele dia), entre o piso e o teto
      do servidor ("Entre R$ X (já pago ou no banco) e R$ Y"; no dia, o mínimo do corte e "o pago
      do grupo menos as devoluções dos outros dias"), "Quem recebe" e PIX só se mudarem,
      observação e, na venda com nota, o imposto. A descrição diz o que acompanha: o retido, a
      comissão e o BV; no dia cortado, "A venda do grupo não muda" — ou, com o 1º dia já cancelado
      inteiro, que o retido e a comissão dele acompanham. A recusa (`abaixo_do_piso`,
      `acima_do_teto`) aparece no campo do total, com o valor digitado mantido.
    - **Lançar multa ao elenco** (`LancarMultaDialog`, `POST …/multas`): as escalações congeladas
      no ato, inclusive quem o Casting já tirou ("saiu da escala"), com quantos dias faltavam do
      cancelamento ao dia da vaga; a multa já lançada fica só leitura ("corrija em Gastos
      Extras"); o gasto nasce aprovado, com a data de hoje; sem valor, "Lançar multa" fica
      desabilitado com "Informe a multa de ao menos um artista". Com todas as escalações multadas,
      o botão dá lugar a "Todas as escalações já têm multa: corrija em Gastos Extras". O dia
      satélite de um "todos" mostra as linhas dele.
    - **Venda e acréscimos**: o Superadmin edita a venda, e um `ConfirmDialog` ("Corrigir a venda
      do evento cancelado?") diz antes de gravar o que muda — "A venda do cancelamento passa de R$ X
      para R$ Y", "A taxa de comissão congelada passa a N%", "Cortesia / permuta: a comissão do
      retido vai a zero", "O retido (R$ X) e a comissão do retido passam a <novo>; <antigo> devolve
      o que já recebeu desta venda" — e que a diferença entra no próximo repasse aberto, sem mexer
      no que já foi pago. Em "Acréscimos", o BV novo é só em reais e salvar refaz a comissão e o
      BV do retido (o BV pago segue travado). O alerta de BV do orçamento some, e o painel
      "Orçamento" fica sem ações para todos.
    - **Comprovantes, notas e reembolsos**: os formulários de lançar (e o recebimento do
      reembolso) só aparecem com a flag; corrigir ou excluir comprovante mostra a frase do
      servidor quando ele recusa. Quando o grupo tem devolução aprovada (o corte de um dia, por
      exemplo), "Recebido R$ X (devolvidos R$ W) de R$ Y". No cancelado não sai o "— falta R$ Z" (a
      venda acabou); só o dia cortado de um grupo que segue vivo mostra o que falta da venda do grupo.
    - **Grupo comercial**: o dia cancelado não agrupa, não desfaz nem recebe outro evento; no
      principal **vivo** o dia cancelado não aparece no painel (feature 312 — continua no grupo, no
      banco, e vê-se na página de Cancelamentos) e o rótulo "(N eventos)" conta só os vivos; na tela
      do principal cancelado o painel lista os dias que caíram junto, com o selo.
    - **Faixa de pendências**: o chip "Recebimento" vira **Cancelado** — "devolução de R$ X a pagar
      · retido R$ Y" (dourado) ou "retido R$ Y" (verde) — e leva à aba Comercial. No satélite do "todos",
      "devolução do grupo de R$ X a pagar" ou "dinheiro no 1º dia do grupo"; no dia cortado, "devolução de
      R$ X a pagar" ou "venda no 1º dia do grupo" — nunca "retido R$ 0,00".
    - **Gastos extras vinculados (aprovados)**: no cancelado, abaixo do resultado, a devolução, as
      multas e os outros gastos dos dias do ato (só para quem vê o financeiro). No dia satélite,
      "Editar" de Acréscimos não aparece (o servidor recusa satélite), e "Marcar cobrado" do reembolso
      mostra a frase do servidor quando ele recusa.
    - **Escala**: tirar um artista da vaga de um cancelado não manda o e-mail de remoção — ele já
      recebeu o de cancelamento no ato. Desde a 312 só Casting e Superadmin tiram, e só tiram (o
      botão manda `{talent_id: null}`; o cachê da vaga fica).
  - **Aba Histórico**: *Avaliações dos artistas* (média + notas individuais com tags por
    critério) · *Feedback da cliente* · *Log de atividades* (accordion) — **este só existe no DOM
    para `SUPERADMIN`**.
  - **Evento de ENSAIO** não usa abas: o servidor não serializa os blocos de show, então a tela
    segue com os poucos painéis que existem, empilhados.
- **Edição inline (feature 215)**: o princípio é **"o que a aba mostra, a aba edita"** — a tela
  `/events/:id/edit` deixou de ser o caminho obrigatório e virou item de menu, para quem quiser
  mexer em elenco, clientes e valores de uma vez. Cada bloco tem seu botão *Editar*, troca a
  leitura por um formulário no lugar e grava por um **endpoint estreito** (ver API abaixo):
  salvar o cabeçalho não toca no elenco, salvar valores não toca nos clientes. Gate: `can_edit_core`
  (`COMERCIAL`/`SUPERADMIN`) — para os demais, o painel fica só em leitura, sem botão.
  **Pegadinha da descrição**: o textarea mostra a versão em texto puro, mas o HTML original só é
  substituído se o usuário realmente digitar no campo — sem isso, o `<br>`/âncoras do Google
  Agenda seriam achatados a cada salvamento.
  **Avisos não-bloqueantes (feature 239, decisão 7)**: quando o cabeçalho salvo troca o tipo do
  evento e a troca envolve sair de SHOW, o servidor devolve `warnings[]` com o que foi removido
  automaticamente (ensaios cancelados, vagas de som removidas). O bloco "Dados do evento" (aba
  Resumo) mostra um `AvisosCard` dourado com esses avisos e um "Fechar"; o formulário completo
  (`/events/:id/edit`) mostra o mesmo card e **segura a navegação automática** pós-salvamento até
  o usuário clicar "Ver evento" — sem isso a troca de tipo apagava ensaio/vaga em silêncio e a
  tela já tinha saído do ar antes de alguém notar.
- **Buscas visuais na tela (feature 215)**: *Casting* e *Figurino* passaram a usar o `Combobox`
  do design system, alinhando-se ao padrão da 195/209.
  - **Talento**: era um `<select>` nativo com ~260 nomes, sem foto e sem indicar quem já estava
    comprometido. Agora é busca em tempo real com **avatar circular** e **selo de agenda na
    própria opção** — `● Ocupado` (vermelho, horários se sobrepõem) ou `● Mesmo dia` (dourado),
    com o evento concorrente na linha de apoio. O aviso passou a existir **antes** de escalar,
    não só depois.
  - **Figurino**: era um `<datalist>`, que no Chrome não renderiza imagem e só vinculava a ficha
    no `blur` — digitar errado não vinculava nada, sem aviso. Agora é busca com **miniatura
    quadrada** da ficha, vínculo no clique e as fichas homônimas do personagem no topo da lista.
- **UX/ações**: escalar talento no cargo (`/roles/<id>/assign`), enviar convite
  (`invite` → `pending`/`accepted`/`rejected`), copiar convite individual / abrir WhatsApp do
  talento, **status de pagamento do cachê** por cargo, marcar/desmarcar figurino separado,
  **vincular ficha de figurino** ao personagem, dispensar/restaurar cargo (só `SUPERADMIN`),
  confirmar evento (`COMERCIAL`/`SUPERADMIN`), editar logística (maquiagem/saída, com estimativa
  de rota do Google Maps), materiais de ensaio (arquivo e link), observações, contratos,
  comprovantes, notas fiscais, reembolsos, sincronizar com o Google, excluir. Cada mutação
  coloca **só o seu próprio controle** em estado de carregamento (Princípio V).
- **Visibilidade financeira (210c)**: "Comprovantes de pagamento" (com *Recebido X de Y* e o selo
  *Quitado ✓*) e "Reembolsos" aparecem para **`COMERCIAL`** também, não só Financeiro — paridade
  com o Jinja. Só os KPIs de lucro/cachês/gastos ficam restritos a `FINANCEIRO`/`SUPERADMIN`.
  Editar valor e excluir comprovante/reembolso continuam só `SUPERADMIN`.
- **Indicador de agenda**: cada card de casting mostra "Mesmo dia"/"Conflito" quando o talento
  tem outro evento na mesma data (`talent_availability`), com o evento concorrente no `title` —
  e desde a 215 o mesmo indicador aparece na busca, antes de escalar.
- **Teto de cachê (feature 215)**: quando o evento nasce da calculadora de orçamento, cada cargo
  guarda um `cache_cap` (= o cachê calculado). **O valor do teto continua invisível para quem
  escala** — decisão de produto: o casting não negocia contra um número na tela. O que aparece é
  só o aviso, em três estados no card: *valor digitado acima do teto e ainda não salvo* → aviso
  vermelho + borda vermelha no campo ("Acima do limite deste evento. Ao salvar, o valor volta
  para o limite.", ou a variante de superadmin, que pode salvar assim mesmo e fica no log);
  *valor acima do teto já gravado* → nota discreta "Cachê autorizado acima do limite deste
  evento.", sem borda vermelha (é estado legítimo, não erro); *sem teto* (evento criado à mão) →
  nada. Ao salvar, o campo **reespelha o `cache_value` devolvido pelo servidor**: como
  `assign_casting_role` rebaixa o valor ao teto para não-superadmin, sem isso a tela exibiria o
  número recusado. A tela Jinja antiga mostrava o valor do cap (`event_detail.html`); a migração
  React o havia perdido por completo — o servidor rebaixava em silêncio.
  **Feature 239, decisão 18 — exceção para superadmin**: só ele vê uma linha discreta com o
  **número do teto** (`cache_cap_efetivo`) e a **conta que o produziu** (`cache_cap_note` —
  ex. "Ator cara-limpa: base 2h R$ 300 + noturno R$ 50 = R$ 350", ou "definido manualmente, sem
  orçamento vinculado" quando o papel não veio de orçamento); quem autoriza acima do teto precisa
  saber de onde ele saiu. O servidor faz o mesmo corte de RBAC — `cache_cap`/`cache_cap_note` nem
  chegam no payload de quem não é superadmin.
  **Feature 339 — teto autorizado da vaga**: o valor que o Superadmin salva acima do teto vira o
  limite **da vaga** (não do artista): o Casting que tira e põe outra pessoa salva o mesmo valor sem
  aviso vermelho. Na linha do teto, só para o Superadmin, "· autorizado por <nome> em dd/mm" (ou "·
  autorizado antes da 339" para o que veio do preenchimento da migration); a frase antiga "(teto
  elevado pelo cachê já autorizado)" fica só para cachê acima do teto sem autorização registrada.
- **Vaga a mais (feature 339)**: quando o título deixa de pedir um personagem e todas as vagas dele
  estão ocupadas, cada card do personagem ganha a marca dourada "O título pede N — remova alguém da
  escala." ("Saiu do título — remova o artista da escala." quando o nome saiu inteiro). Tirar a
  pessoa de uma dessas vagas faz a vaga vazia sair sozinha, e a marca some. Feature 390: no card
  marcado de um nome que saiu do título, o mesmo "É o mesmo personagem" da faixa. Se remover ou
  acrescentar vaga ajusta o título e o Google recusa, a seção mostra no topo "Não foi possível
  atualizar o título no Google Agenda. Corrija o título por lá." com "Fechar".
- **Carrinho de transporte fora de SP (feature 239)**: em evento com `is_outside_sp` — ou com a
  classificação **desconhecida**, hotfix 239b: 55 dos 104 eventos futuros estavam `NULL` e o botão
  sumia; marcar num desconhecido classifica o evento como fora de SP no servidor —, cada card
  de casting ganha o botão **"🚗 Marcar transporte"**/**"🚗 Leva o carro"** (gate `_can_edit_event`,
  mesmo de quem escala) para marcar quem leva o veículo. Marcado, o card mostra a badge dourada
  **"🚗 Transporte"** (com o valor da parcela no `title`) e, só para superadmin, a linha do teto
  passa a somar essa parcela ("... + transporte R$ 100,00 (carrinho)"). O valor pago continua sendo
  um número só em `cache_value` — não existe campo de dinheiro separado para o transporte na tela.
  Na aba **Logística**, o card do trajeto mostra "Dentro ou fora de SP: não identificado" quando a
  classificação é `null`, e "Estimar via Google Maps" refaz a classificação (hotfix 239b).
- **Vaga "Técnico de Som (Presença)" somente leitura (feature 239, decisões 9/11)**: dentro de
  "Equipe de apoio" ela vira um card sem nenhuma ação — sem campo de cachê, sem botão de convite,
  sem status de pagamento, só o nome de quem foi designado (ou "— ninguém designado —") e a nota
  "Vaga sem cachê — designação no painel de Ensaio." A vaga do PIX ("Técnico de Som", Nivaldo)
  continua um card comum.
- **Badge de maquiador (feature 239, decisão 17)**: no cabeçalho da seção Casting, badge
  **"Falta maquiador"** (dourado) quando algum personagem tem `needs_makeup` e não existe vaga
  extra de maquiador com talento atribuído, ou **"Maquiador fechado"** (verde) quando existe.
  Cada personagem com `needs_makeup` ganha 💄 ao lado do nome. O card da vaga de Maquiador sem
  talento herda o destaque visual (borda dourada) já usado para conflito de agenda.
- **O que o casting fecha (feature 322)**: logo abaixo do nome de cada personagem, o `perfil` que
  o servidor manda (`text-xs`, cor de texto principal) — o tipo vendido no orçamento ("Boneco Grande
  Especial", "Cantor · show · com maquiagem", "Visita Mágica — Papai Noel + Ajudante · com
  maquiagem") ou, sem orçamento, as marcas ("Cantor · com maquiagem"); sem nada, não há linha. Ao lado
  do nome da vaga criada pelo sistema (coordenador, técnico de som, presença, maquiador),
  "adicionado pelo sistema"; ao lado do talento que veio do formulário do evento, "inserido pelo
  comercial" — as duas em minúsculas, `text-xs`, cor de texto secundário, sem selo (`MarcaDeOrigem`
  em `CastingSection.tsx`). A vaga de Maquiador agora existe sempre que há personagem com
  maquiagem (criação, edição e vínculo de orçamento), então "Falta maquiador" aponta para uma vaga real.
- **Alteração não salva no card (hotfix 356)**:
  - **Rascunho.** O talento e o cachê digitados e não salvos ficam guardados por vaga
    (`lib/rascunhoDoCasting.ts`, `localStorage`) e voltam quando o card remonta: troca de aba, outra
    tela, app reaberto. O rascunho é descartado se o servidor mudou a vaga desde então, e vence em 7
    dias.
  - **Avisos.** O card sujo ganha a borda dourada e a linha "Alteração não salva." com "Descartar"
    (volta ao salvo). No topo do painel Casting aparece "N vagas com alteração não salva. Use o Salvar
    de cada card.", e fechar ou recarregar a aba pede confirmação.
  - **Campo intocado.** O campo que a pessoa não alterou acompanha o valor novo do servidor.
  - **"Atribuído em".** Mostra o dia em que a pessoa entrou na vaga: não muda mais a cada "Salvar".
  - **"Editar tudo".** O formulário completo (`EventEditPage`) não mostra o campo de cachê a quem não
    tem Casting (`ElencoBlock cacheOculto`). O cachê de cada vaga só vai no PATCH se foi alterado no
    formulário.
- **Pagamento que já foi ao banco (feature 368)**: o "Salvar" do card não tira mais a vaga de "No banco"
  nem de "Pago" quando a pessoa é a mesma. Se o valor ou a pessoa mudou numa vaga assim, o próprio card
  mostra, logo abaixo do Salvar, a caixa dourada "Este pagamento já estava no banco. Os Superadmins foram
  avisados da alteração." (ou "já estava pago"), com "Fechar". A caixa some quando o card volta a ter
  alteração não salva. O "Remover vaga" e o "Editar tudo" mostram a mesma frase no banner de avisos que
  já tinham.
  **Feature 383**: com o valor subindo, a frase continua "A diferença de R$ X vai para a Planilha de
  Pagamentos depois da aprovação de um Superadmin." (Superadmin: "… já está na Planilha de Pagamentos.");
  caindo abaixo do que saiu, "Foram pagos R$ X a mais. Os Superadmins foram avisados da alteração."
- **API**: `GET /api/events/<id>` (payload único da tela) · `POST /api/roles/<id>/payment-status`
  · `POST /api/roles/<id>/figurino-sheet` · `POST|DELETE /api/roles/<id>/figurino-done` ·
  `POST /api/events/<id>/travel-estimate` · `POST /api/events/<id>/materials` ·
  `DELETE /api/materials/<id>` · `POST /api/events/<id>/feedback-link`.
  **Feature 215**: `GET /api/events/<id>/casting-options` (talentos com `photo_url` +
  `availability` desta janela) · `PATCH /api/events/<id>/basico` ·
  `PATCH /api/events/<id>/comercial` · `PUT /api/events/<id>/clients` ·
  `PATCH /api/events/<id>/form-response`.
  **Feature 306**: `GET /api/events/<id>/impacto-exclusao` (com `?devolucao=&venda_nova=`, a
  prévia) · `POST /api/events/<id>/cancelar` · `PATCH /api/events/<id>/devolucao` ·
  `POST /api/events/<id>/multas`.
- **Vínculos**: Talentos · Figurino (`EventRole.figurino_sheet_id`) · Financeiro (comissões e
  pagamentos) · Ensaios (`parent_event_id`) · Grupo comercial (`group_leader_id`) · Clientes ·
  Gastos Extras (`SpecialExpense.event_id`) · Avaliação pública da cliente (`/avaliar/<token>`).
- **Hotfix 257 (2026-08-21)**: anexar comprovante, contrato, reembolso ou nota fiscal **não**
  gravava (2xx e nada no banco; a tela desenhava o anexo por causa do autoflush e o refresh
  perdia). Faltava `db.session.commit()` nos cinco POSTs. Os arquivos enviados no período
  ficaram órfãos no volume — ver `specs/257-hotfix-anexos-persistencia/`.

---

### A.3 Casting

#### `/talents` — Banco de Talentos
- **Acesso**: todos exceto `REVENDEDOR_EDUCAMANTO`; **edição** só `CASTING`/`SUPERADMIN`.
- **UX**: `TalentMosaic` (grade visual com foto) + `TalentFilterPanel` (status, tags, medidas,
  passaporte/visto, idiomas). Estados `pending` × `active`. Desde a feature 270 o card baixa a
  **variante** da foto de rosto (`srcset` 320/480/640 + `sizes` da grade de 2–6 colunas, `loading="lazy"`)
  por `/uploads/t/<largura>/talent_photos/<arquivo>`, e tanto a variante quanto o original têm
  `Cache-Control: private, immutable` — a segunda abertura da grade não refaz requisição de foto
  (antes, `/uploads` respondia `no-cache` e revalidava todas). A foto de documento continua
  inteira e sem cache longo.
- **Aba "Emails com problema"** (feature 219, só `CASTING`/`SUPERADMIN`): fila de quem não está
  recebendo nossos emails, agrupada por endereço, com o motivo traduzido, o que fazer, contador de
  falhas e link de WhatsApp com a mensagem já escrita. `Resolver` fecha o endereço inteiro.
  O `view` da aba é **estado separado** do `status` do diretório de propósito: alternar para a fila
  e voltar não pode perder página, busca nem filtros aplicados.
- **Voltar sem perder o lugar** (feature 320): aba, busca, página e filtros moram no endereço
  (`?status=pending`, `?aba=emails`, `?q=`, `?pagina=`, filtros com o nome do parâmetro da API —
  `?language=…&ja_trabalhou=1`); voltar da ficha (atalho do topo, voltar do navegador ou depois de
  rejeitar) devolve a lista igual e na mesma rolagem. O `?status=pending` que a ficha manda passou a
  abrir a aba Pendentes (antes era ignorado).
- **API**: `GET /api/talents/directory` · `GET /api/talents/bounces` ·
  `POST /api/talents/bounces/resolve`.

#### `/talents/:id` — Detalhe / Edição do Talento
- **UX**: modo edição unificado via `?edit=1`. A rota antiga `/talents/:id/edit` **redireciona**
  para cá (feature 180). Aprovar/rejeitar, notas internas + `warning_level` (nunca exibidos no
  Portal do Artista), foto de rosto/corpo, mídia de portfólio, histórico de avaliações.
- **Acesso ao portal** (feature 274, só para quem gere talento): mostra se o artista **já definiu
  senha**, o **e-mail do login** e se há **link em aberto** (com a validade), e traz o botão
  **"Enviar link de redefinição"** (com confirmação). Existe porque o autoatendimento trava nos
  dois caminhos: "Esqueci minha senha" exige o e-mail digitado **exatamente** como está no cadastro
  e cala quando não bate, e "Primeiro Acesso" recusa quem já tem senha. A mensagem de sucesso
  repete o endereço de destino — é lendo em voz alta que se acha o erro de digitação do cadastro
  (caso real: `brendalloopes@gmail.com`, com dois L e dois O). Sem e-mail no cadastro o botão fica
  desabilitado. O staff **nunca** vê nem define a senha: manda o link, o artista escolhe.
- **API**: `GET /api/talents/<id>`, `/ratings` · `PATCH /api/talents/<id>` ·
  `POST /api/talents/<id>/{approve,reject,notes,photo,reset-senha}`.

#### `/casting/avaliacoes` — Avaliação de Casting
- **UX**: avaliações por evento/talento, com sub-notas e versionamento; modo **anônimo total**
  controlado por `SiteSetting.ratings_fully_anonymous` (esconde a autoria até do superadmin).
- **API**: `GET /api/ratings` · `POST /api/ratings/modo-anonimo`.

---

### A.4 Produção

#### `/revisao` — Revisão de Mídia
- **Acesso**: staff (criação de espaço também por `MARKETING`).
- **UX**: lista de espaços com status de aprovação.
- **No menu, mora em MARKETING** (mudou em 2026-08-11): revisar mídia é etapa do marketing, ao
  lado do painel que planeja a postagem que essa mídia vai virar — não da produção de figurino.
  O item continua **aberto a toda a equipe interna** (`notRevendedor`), porque
  `revisao/review_ops.can_view` libera qualquer pessoa que esteja em `space.reviewer_ids` e
  `GET /api/revisao/reviewer-options` oferece qualquer usuário ativo como revisor: gatear o item
  por papel deixaria um convidado do financeiro sem porta de entrada. **Consequência aceita**: a
  seção "Marketing" do menu, que antes só existia para `MARKETING`/`COMERCIAL`/`CASTING`/`SA`,
  agora aparece para todo papel interno — com "Revisão" dentro.

#### `/revisao/novo` — Novo Espaço
- Seleção de revisores (`GET /api/revisao/reviewer-options`).

#### `/revisao/:id` — Espaço de Revisão
- **UX**: grade de assets, upload, gestão de revisores, exclusão.

#### `/revisao/:spaceId/asset/:assetId` — Asset em Revisão
- **UX**: player/imagem com **comentários em thread**, marcação de resolvido, **versionamento**
  (replace cria `ReviewAssetVersion`), status de aprovação e finalização. Suporte a Vimeo
  (feature 182).
- **API**: `revisao_read.py` / `revisao_write.py`.

#### `/figurinos` — Banco de Figurinos
- **Acesso**: staff; **edição** só `FIGURINO`/`SUPERADMIN`.
- **UX**:
  - Busca por nome + filtro por **tags** (chips).
  - Botão **"Sem foto"** com o número de fichas sem imagem (selo dourado): é a lista de pendências de
    foto, e mora no endereço (`/figurinos?sem_foto=1`). Conta `photo_url` nulo — a ficha do Drive com
    `thumbnail_url` não é pendente. Some quando não há pendência (feature 337).
  - Alerta **"personagem sem ficha"**: cargos de evento cujo `character_name` não casa com
    nenhuma ficha. Ações: **dispensar** (`POST /api/figurino/faltantes/dispensar`, grava os
    `event_role_ids` cobertos — um cargo novo faz o alerta voltar) ou **associar**
    (`/faltantes/associar`).
  - Indicador **"⚠ Sem personagem vinculado"** com botão **"+ Vincular"** que abre um modal de
    associação rápida a um Personagem do catálogo — **2 cliques, sem abrir a tela de edição**
    (feature 186, US2).
  - Link para a impressão legada `GET /figurinos/<id>/print` (Jinja) — em dev, proxy Vite
    **escopado por regex** para não sequestrar a rota SPA `/figurinos`.
- **API**: `GET /api/figurino`, `GET /api/catalogo/elenco-busca`,
  `PATCH /api/admin/catalogo/personagens/<id>`.

> **Item avulso × tema (fase 1).** O painel de Personagens do gerenciador
> (`/admin/catalogo/:id/editar`) agora abre com o tipo do item: quando NÃO tem elenco, mostra o
> campo **"Item avulso · ficha de figurino"** (a ficha é do próprio item); quando tem elenco de
> UM personagem só, oferece **"Transformar em item avulso"**. A grade do catálogo carimba
> **Tema · N personagens** ou **Avulso** + a ficha. Regra para quem organiza: *elenco individual
> é só para tema de verdade; avulso recebe ficha direto.* Na tela da Ficha, um figurino que
> pertence a um item avulso aparece como "Vinculado a um item do Catálogo", não como sem vínculo.

> **Alterar o nome (377).** Cada personagem do painel tem um lápis (✎) ao lado do nome: abre, abaixo da
> linha, o campo "Nome do personagem" com **Cancelar** e **Salvar nome** (Enter salva, Esc cancela), pelo
> mesmo `PATCH /api/admin/catalogo/personagens/<id>`. O slug não muda; foto, ficha e página própria ficam.

#### `/figurinos/new` e `/figurinos/:id/edit` — Ficha de Figurino
- **UX**: nome do personagem (obrigatório), foto (upload, rotação, remoção), **peças** como lista
  `{name, qty}`, **tags** via `ChipInput`, notas.
  Campo **"Figurinos iguais que temos"** (feature 235): quantos figurinos daquela ficha existem no
  acervo. **Não é o `qty` da peça** — aquele é "2 luvas" dentro de UM figurino; este é "temos 3
  Gatunos", e é o que decide se dá para escalar o mesmo personagem em dois eventos ao mesmo tempo.
  Zero é válido (ficha de figurino ainda não produzido) e aparece como selo vermelho no Banco de
  Figurinos; acima de 1, o card mostra `N×`.
  Campo **"Vincular a um Personagem do Catálogo"** (`FigurinoCatalogLinkField`): autocomplete de
  Personagens; quando já vinculado, mostra `Personagem — Tema` e botão **Desvincular**. Escreve na
  mesma `CatalogCharacter.figurino_sheet_id` usada pelo lado do catálogo — **vínculo bidirecional
  sem coluna nova** (feature 186).
  Numa ficha nova, a foto escolhida só sobe **após** a ficha existir (o endpoint de foto exige
  `sheetId`). O vínculo de Personagem também existe na CRIAÇÃO (`NewFigurinoCharacterField`,
  hotfix vincular-na-criacao): escolhe-se o personagem antes do "Criar ficha" e o PATCH roda logo
  depois da criação, mesmo padrão deferido da foto; lista só personagens **sem** ficha (trocar a
  ficha de quem já tem é fluxo da edição) e, com o nome da ficha vazio, escolher o personagem
  preenche o nome de brinde. Com foto e/ou vínculo pendentes a navegação pós-criação vai para a
  **edição** (confirmação visual), senão para a lista.
- **API**: `POST /api/figurino` · `PATCH|DELETE /api/figurino/<id>` ·
  `POST|DELETE /api/figurino/<id>/photo` · `POST /api/figurino/<id>/photo/rotate`.
- **Vínculos**: Ficha ↔ Personagem do Catálogo ↔ Elenco de Evento (`EventRole`).

#### `/figurinos/producao` — Produção e Compras *(feature 225; menu unificado na 225f)*
- **É a única porta para os três tipos de pedido.** Abas **Tudo / Produção / Manutenção /
  Compras**, e a aba mora na URL (`?tipo=`) — por isso ela é linkável e serve de destino do
  redirect de `/compras`. Trocar de aba usa `replace`, então quatro cliques não deixam quatro
  paradas para o botão Voltar desfazer. Sem `?tipo=`, abre em "Tudo"; com `?ficha=`, abre em
  Manutenção (é o destino dos avisos "não pode ir").
- O título da página é fixo e igual ao rótulo do menu — um título que mudasse junto com a aba
  faria a tela parecer três telas diferentes.
- **Fotos já na abertura** *(225g)*, nos três tipos: opcionais, quantas quiser, logo abaixo dos
  detalhes (a foto é continuação do enunciado, não anexo administrativo). Antes só dava para
  anexar **depois** de criar, na tela de detalhe — e lá o anexo exige permissão de execução, então
  quem abria o pedido frequentemente não conseguia anexar nada ao próprio pedido.
  - A criação virou **`multipart/form-data`** (o formulário carrega arquivo). Todo campo chega
    como string; campo vazio é **omitido** pelo front, porque os resolvedores tratam ausente e
    `""` como "sem valor" mas engasgariam com a string `"null"`.
  - A lista de fotos é validada **antes** de o pedido ser criado: um arquivo que não serve recusa
    o pedido inteiro, em vez de deixar um pedido salvo pela metade.
  - O histórico ganha **uma** linha ("3 fotos anexada(s) na abertura."), não uma por foto.
  - Compressão é a de `storage.save_file` (1200px, JPEG 85) — a mesma de todo upload do app.
    **Furo conhecido: `.heic` passa sem compressão** (ver 225g em `docs/03`).
- **Acesso**: qualquer papel interno lê e abre pedido; **Figurino/Superadmin** executam;
  **só Superadmin aprova**. As flags vêm do servidor em `flags` (`can_create`, `can_execute`,
  `can_approve`) — a tela não recalcula RBAC.
- **UX**: quatro números no topo (em aberto, atrasados, previsto, gasto lançado), filtros por
  situação, **"Só os meus"** e busca. A tabela é ordenada por **prazo**, não por criação: é o
  prazo que organiza o trabalho do dia. Quem não tem prazo vai para o fim.
  Badge de prazo em vermelho quando venceu ou vence em ≤2 dias; dourado até 7 dias.
  Sem prazo próprio, vale a data do evento.
- **Novo pedido**: título, detalhes, evento (opcional — via data + seletor, mesmo padrão de
  Gastos Extras), prazo, quantidade, custo previsto. O campo **Responsável** só aparece para
  quem executa: quem pede não escolhe quem faz — **exceto em compra** (ver `/compras`).
  **Feature 239**: o `DialogContent` ganhou `max-h-[85vh] overflow-y-auto` (mesmo padrão de
  `Fila3DPage`/`FormulariosAdminPage`) — o diálogo estourava a altura da tela em formulário longo
  (com fotos anexadas na abertura, feature 225g) e a parte de baixo ficava inalcançável.
- **Rotas declaradas ANTES das dinâmicas** em `App.tsx` — `/figurinos/producao/12` não pode cair
  em `/figurinos/:id/edit` (mesmo cuidado de `/events/cancelamentos` na 224).
- **API**: `GET /api/figurino/producoes` · `POST /api/figurino/producoes` ·
  `GET /api/figurino/producoes/responsaveis`.

#### Pedidos de Compra — aba `?tipo=compra` *(feature 225c; menu unificado na 225f)*
- **Não tem tela nem item de menu próprios.** Nasceu com os dois na 225c e perdeu ambos na 225f:
  produção, manutenção e compra são o **mesmo objeto** (`figurino_producoes`, discriminado por
  `kind`), e dois itens de menu para uma tabela só eram porta duplicada. A compra é a aba
  **Compras** de `/figurinos/producao`, endereçável por `?tipo=compra`.
- **`/compras` continua respondendo**, como `<Navigate replace>` para
  `/figurinos/producao?tipo=compra` — a rota circulou em links e favoritos, e é ela que mantém
  "abrir direto nas compras" possível de qualquer lugar.
- **Acesso**: qualquer papel interno vê e abre (menos Revendedor EducaManto). **Só Superadmin
  aprova.** Depois de aprovada, quem move é o **responsável pela própria compra** (ou a oficina)
  — é o que faz o pedido entregue ao Comercial não travar em "aprovado".
- **Fluxo**: `Solicitado → Aprovado → Comprado → Recebido`, com `Cancelado` como saída (exige
  motivo). **`Comprado` ainda conta como em aberto** — o dinheiro saiu, a coisa não chegou. Dá
  para voltar de `Recebido` para `Comprado` (chegou errado); voltar limpa o `done_at`.
- **Escolher ficha é sempre pelo `FigurinoPicker`** (`components/FigurinoPicker.tsx`) — ver
  "Padrões transversais" no fim deste documento.
- **Novo pedido de compra**: o que comprar, detalhes, **para qual figurino (opcional)**, evento
  (opcional), prazo, quantidade, quanto deve custar e **quem é o responsável** — este último
  aparece para qualquer pessoa aqui, e a lista traz a **equipe interna inteira**
  (`?tipo=compra`), não só o figurino.
- **Os chips de situação mudam com o tipo** (`filtrosDe`): "Comprados/Recebidos" só na compra,
  "Em produção/Prontos" só na oficina. Trocar de aba com um filtro órfão volta para "Em aberto".
- **Onde a compra aparece**: aba **Compras** (e também na aba **Tudo**, junto com os outros dois);
  painel pessoal da home (**"🧵 Minhas peças e compras"**); e, quando nasce sem dono, na caixa de
  entrada do setor — mas **só para quem aprova**, não para a oficina.
- **A aba ativa pré-seleciona o tipo** no diálogo de "Novo pedido": quem está em Compras e clica
  já encontra "Comprar" marcado. O seletor dos três tipos continua à vista — é sugestão, não
  trava, e com um menu só é ali que a pessoa descobre que dá para pedir compra.
- O detalhe é `/figurinos/producao/:id` para os três tipos; o breadcrumb volta para a aba de
  origem (`?tipo=compra` quando é compra).

#### `/figurinos/producao/:id` — Detalhe do pedido
- **UX**: coluna esquerda tem o que precisa ser feito, as fotos, os **gastos** e o **histórico**;
  a direita tem as ações de situação, os dados, o responsável e os anexos.
  - **Gastos**: soma só o aprovado, compara com o previsto e avisa em vermelho quando estourou.
    "Vincular" oferece os gastos do mesmo evento e os de categoria Figurino — **vincular não
    recria nada**, o lançamento continua com data, comprovante e aprovação.
  - **Orçamentos**: o menor valor vem destacado em verde — a tela existe para comparar propostas.
  - **Histórico**: mudanças de situação, vínculos e notas livres, do mais novo para o mais antigo.
    Uma foto do andamento entra **como linha do histórico**, com legenda — é o que faz dele uma
    evolução e não uma lista.
  - Trocar o responsável dispara e-mail **e** o convite do Google. Se o Google falhar, aparece
    uma faixa dourada de aviso: o pedido foi salvo, o que falhou foi a integração.
- **Os botões de situação vêm do servidor** (`transicoes`) — a tela não decide para onde o pedido
  pode ir. Cancelar exige motivo.
- **API**: `GET|PATCH|DELETE /api/figurino/producoes/<id>` ·
  `POST /api/figurino/producoes/<id>/status` · `.../comentarios` · `.../anexos` ·
  `.../gastos` · `.../gastos-vinculaveis`.

#### Onde a manutenção aparece *(feature 225b)*

O valor da manutenção não está na tarefa, está no **aviso chegar onde a decisão é tomada**:

| Superfície | O que mostra |
|---|---|
| `/figurinos` (lista de fichas) | Selo sobre a foto: `⚠ Não pode ir` (vermelho) ou `🪡 N consertos` (dourado). Leva para a oficina já filtrada por aquele figurino (`?ficha=`). |
| Detalhe do evento → Produção → Figurino | O card do personagem fica com **borda vermelha** e traz o texto do problema + link "ver na oficina". O bloqueio **vence o "Separado"** — marcar como separada uma peça que não pode ir é o erro que o aviso existe para impedir. |
| Home → "🪡 Oficina — sem responsável" | Pedidos abertos que ninguém assumiu. Gate por **papel** (FIGURINO/SA), ao contrário de "Minhas peças". |
| `/figurinos/producao` | Abas **Tudo / Produção / Manutenção / Compras**; a linha mostra a ficha em vez do evento quando há ficha. |

No formulário, escolher "Consertar / ajustar" troca o resto: exige **qual figurino** e
**se dá para usar assim**, muda os rótulos, e some com quantidade. O painel de gastos só aparece
se houver custo previsto ou gasto lançado — a maior parte da manutenção é trabalho manual, e um
"R$ 0,00" grande sugeriria que falta lançar alguma coisa.

#### Home — painel "🧵 Minhas peças de figurino" *(feature 225)*
Primeiro painel **pessoal** da home: todos os outros são por papel, este é por identidade
(`responsible_id == user.id`). Aparece no topo, só para quem tem peça sob sua responsabilidade, e
some sozinho quando não há nenhuma. Vermelho para atrasado ou ≤2 dias — mesma linguagem de
urgência das tarefas de casting, mas medida pelo **prazo do pedido**, que costuma ser bem antes do
show. Chave `figurino_producao` em `GET /api/dashboard`.

---

### A.4.1 Impressão 3D *(seção nova de navegação — feature 200)*

Grupo próprio na navegação lateral, visível apenas para `ARTISTA_3D` e `SUPERADMIN`.

#### `/3d/fila` — Fila de Impressão
- **Acesso**: `ARTISTA_3D`, `SUPERADMIN` (gate de servidor em `GET /api/3d/fila`).
- **Objetivo**: painel operacional com os **dois** blocos de trabalho do Artista 3D.
- **UX — bloco 1: "Shows sem presente vinculado" (feature 202)**:
  - **A pendência nasce do evento, não do presente**: todo SHOW de hoje em diante que ainda não
    tem presente vinculado aparece aqui automaticamente. Antes da 202 a fila só listava presentes
    já cadastrados e ficava vazia até alguém lembrar de vincular algo — o trabalho não aparecia.
  - Cada linha traz título do show (link para `/events/:id`), data, os **personagens contratados**
    (para reconhecer o show de relance) e o selo de urgência.
  - **"Vincular presente"** abre um `Dialog` com o mesmo formulário da tela do evento
    (`AddPresente3DForm`, fonte única), com o **prazo já pré-preenchido com a data do show** — a
    pendência é resolvida sem sair da fila.
  - **"Não leva presente"** dispensa a pendência (`Event3DDismissal`), igual ao "dispensar" do
    personagem sem ficha em `/figurinos`. O checkbox **"Mostrar dispensados"** revela os
    dispensados com botão **"Reativar"**.
- **UX — bloco 2: presentes a imprimir**:
  - Tabela densa (`Table` do design system, com `overflow-x-auto` próprio — nada de rolagem
    horizontal na página): miniatura **quadrada** da peça + nome, evento (link para `/events/:id`)
    e local, data do evento, prazo com **selo de urgência** (`Atrasado Xd` / `Hoje` em vermelho,
    `Em ≤7d` em dourado), quantidade e status.
  - **Seletor rápido de status** por linha (`pendente` ➔ `imprimindo` ➔ `finalizado` ➔
    `entregue`) — `<select>` nativo é legítimo aqui: 4 opções, bem abaixo do limite de 10 do
    Princípio X.1. Salva na hora com feedback "Salvando…"/"Erro ao salvar"; marcar `entregue`
    tira a linha da fila.
  - Botão **"Ver Detalhes para Impressão"** abre um `Dialog` com **links de download de cada
    arquivo 3D da peça** (o Artista 3D imprime sem passar pelo Acervo) e que cruza os dados da API:
    **Personagens contratados** (com miniatura quadrada e talento escalado) e o **extrato do
    Formulário de Pré-Contrato**, mostrando só os campos que a cliente preencheu — é lá que estão
    "Nome do Aniversariante" e "Idade a Completar do Aniversariante", que definem o que imprimir.
  - Estados de carregamento (`Skeleton`), erro e vazio ("Nenhum presente 3D pendente") em pt-BR.
- **API**: `GET /api/3d/fila[?dispensados=1]` · `PATCH /api/events/<id>/3d-gifts/<gift_id>` ·
  `POST /api/events/<id>/3d-gifts` · `POST|DELETE /api/events/<id>/3d-dismissal`.
- **Vínculos**: Evento (`CalendarEvent`) → Elenco (`EventRole`) → Formulário (`FormResponse`) →
  Acervo 3D (`Acervo3DItem`).

#### `/3d/acervo` — Acervo 3D
- **Acesso**: `ARTISTA_3D`, `SUPERADMIN`.
- **Objetivo**: catálogo dos modelos base que podem virar presente de um evento.
- **UX**:
  - **Formulário no topo** — "Foto de Preview (JPG/PNG)" (via `FileUpload` do design system) e
    **"Arquivos 3D (.stl, .3mf, .zip)"**, um input `multiple`: uma mesma peça costuma vir fatiada
    em várias partes (corpo, argola, base) e todas são enviadas de uma vez (feature 201). Foto e
    **pelo menos um** arquivo são obrigatórios no cadastro; o erro é realçado no campo exato
    devolvido pela API (`fields`) e o formulário **nunca é limpo em caso de falha** (Princípio
    V) — a limpeza só acontece no sucesso, remontando o formulário por `key` (o `FileUpload`
    guarda o nome do arquivo em estado interno próprio).
  - Na **edição** os arquivos 3D são **cumulativos**: os já salvos aparecem listados com link de
    download e um ✕ que os marca para remoção (com "Desfazer"), e o input adiciona novos. O
    servidor recusa (400) qualquer combinação que deixaria a peça com zero arquivos.
  - **Grade de cards** (4 colunas no desktop, 1 no mobile) com a foto em `aspect-square`, o nome,
    badges com **a contagem de usos em eventos** e o **nº de arquivos 3D**, badge "Inativa"
    quando aplicável, a lista de arquivos para download (pelo nome original) e ações: editar
    (abre `Dialog` com o mesmo formulário), inativar/reativar e excluir.
  - **Exclusão** pede confirmação em `Dialog`; peça já vinculada a evento é bloqueada pelo
    servidor com a mensagem orientando a inativar em vez de excluir.
  - **Exclusão forçada (feature 213, só `SUPERADMIN`)**: quando a peça está em uso, o diálogo
    oferece uma caixa de seleção "Excluir mesmo assim, removendo o presente de todos os N
    evento(s) e da Fila de Impressão. Não dá para desfazer" — o botão fica **desabilitado** até
    ela ser marcada e vira "Excluir e desvincular" (`DELETE .../<id>?force=true`). Quem não é
    superadmin continua vendo só a orientação de inativar. A auditoria grava de quantos eventos a
    peça foi desvinculada.
  - Entrada/saída de cards com Framer Motion respeitando `useReducedMotion()`.
- **API**: `GET|POST /api/3d/acervo` · `PATCH|DELETE /api/3d/acervo/<id>` (`?force=true` no DELETE
  = desvincular de todos os eventos, `SUPERADMIN`).

#### `/events/:id` — bloco **"Presentes 3D"** *(injeção na tela existente)*
- **Onde**: **Aba Produção** — ver §A.2. *(Corrigido em 2026-08-06: este bloco ainda descrevia o
  layout pré-215, "coluna esquerda, abaixo de Materiais de ensaio". A feature 215 substituiu o mural
  de duas colunas por quatro abas.)*
- **Quando**: **somente** se `event.event_type === 'SHOW'` — o servidor nem serializa a chave
  `presentes_3d` nos outros tipos.
- **Acesso**: qualquer usuário que abre o evento **lê** a lista; só `ARTISTA_3D`/`SUPERADMIN`
  (flag `can_manage_3d`) vê o formulário de adição, o seletor de status e o botão de remover.
- **UX**: lista com miniatura quadrada, quantidade, prazo e observações; o formulário de adição
  usa obrigatoriamente o **`Combobox` de `@manto/ui`** (Princípio X.1) exibindo a **miniatura
  quadrada (`AvatarThumb`)** de cada peça do Acervo para seleção visual rápida, mais quantidade,
  prazo e observações.
- **API**: `POST|PATCH|DELETE /api/events/<id>/3d-gifts[/<gift_id>]` · `GET /api/3d/acervo?ativos=1`.

#### `/3d/tags` — Tags NFC *(feature 255; vídeo na 261; revisão de vídeos na 265; fotos e Marketing na 389)*
- **Fotos da festa (389)**: coluna **Fotos** na tabela (selo "sem fotos" · "N fotos" · "pasta
  vazia" · "inacessível" · "sem resposta") e ação **Fotos**/"Editar fotos", que abre o
  `FotosDialog`: explica a regra do compartilhamento, mostra a situação da pasta e "Ver a pasta no
  Drive", campo do link (erro do servidor embaixo do campo), "Salvar link das fotos" (gira
  "Conferindo a pasta…") e "Remover fotos da luminária" com confirmação ("A pasta e as fotos
  continuam no Google Drive"). Desde a 389 a página e o item do menu valem também para Marketing.
- **Acesso**: `ARTISTA_3D`, `SUPERADMIN` (mesmo gate da seção 3D).
- **Objetivo**: a ponte entre a tag NFC física (embutida na luminária entregue) e o sistema.
  Fluxo real da equipe: gerar lote → gravar as tagzinhas → **anotar o Nº em cada uma** → na
  alocação, "nº X → evento/cliente Y" pelo vínculo de evento. Desde a 265, também o posto de
  **revisão dos vídeos**: o Artista 3D acompanha o que tem vídeo ou não e assiste por dentro,
  **sem contar acesso** (revisar pelo link público inflava a métrica das clientes).
- **UX**:
  - **Duas abas** *(feature 265)*: **"Tags"** (gestão — tudo abaixo) e **"Vídeos"** (revisão).
    A aba mora na URL (`?aba=videos`, padrão de `/figurinos/producao?tipo=`): link
    compartilhável, F5 mantém, troca com `replace` (Voltar não acumula paradas). Título do
    `PageHeader` fixo — a página é uma só, as abas é que recortam.
  - **Formulário de lote no topo** (aba Tags): `Combobox` das peças habilitadas (só `nfc_prefix`
    não-nulo e ativas) + quantidade → "Gerar tags" com loading e confirmação textual ("N tags
    geradas — anote o Nº em cada tagzinha ao gravar").
  - **Tabela** (uma linha por tag física): **Nº em destaque** (`font-display`, é o rótulo que
    grita mais que o código, de propósito), código + **copiar link** (`CopyButton`, copia
    `<origin>/nfc/<code>` — é o que se grava na tag), produto com miniatura quadrada, evento
    (título+data, ou "— estoque"), **cliente** (contratante do evento), **coluna "Vídeo"**
    *(265)* — badge azul "com vídeo" **clicável** (abre o diálogo de vídeo, com player) ou
    badge neutra "sem vídeo" —, acessos (tooltip com o último), badge Ativa/Inativa e ações.
  - **Vincular (evento OU cliente direta)**: `Dialog` com dois `Combobox` **assíncronos** —
    evento pela busca da agenda (`useAgendaSearch`; aceita data `07/11` — *336*; opção com título,
    "sáb, 07/11/2026 · 20h30 · cliente" e calendarinho dia/mês; *336b*: só festas (sem ensaio nem
    compromisso interno 🟧/🟠), de hoje em diante, o mais próximo primeiro, com "Mostrar os que já aconteceram" abaixo do campo) e **cliente direta** pela busca de clientes
    (`useClientSearch`), para o caso de campanha/brinde **sem show** (a pessoa é cadastrada no
    módulo Clientes e vinculada aqui). Escolher **já salva** (PATCH e fecha); "Desvincular
    evento"/"Desvincular cliente" no rodapé. Na tabela, cliente direta aparece com badge
    "direta" e tem precedência sobre a contratante do evento.
  - **Desativar/Reativar** com loading por linha. **Não existe ação de excluir a TAG em lugar
    nenhum** — nota fixa no rodapé explica: código gravado numa peça entregue é eterno;
    desativar faz a página pública mostrar o conteúdo padrão.
  - **Vídeo** *(feature 261; player e ConfirmDialog na 265)* — ação por linha (ou badge da
    coluna Vídeo), abre `Dialog` dedicado ("Um vídeo especial para você"): **sem vídeo** →
    input de arquivo oculto (`accept=".mp4,.mov,.webm,.m4v"`, disparado por um botão "Enviar
    vídeo" que abre o seletor nativo — mesmo padrão de `FilaProducaoMidiaPage`, feature 205) +
    campo "Título" opcional; escolher o arquivo já dispara o envio, com `loading` no botão.
    **Com vídeo** → **player embutido** (`<video controls playsInline preload="metadata">`,
    `key={delivery.id}` para remontar no Substituir; `src` pelo **espelho admin**, nunca a URL
    pública), nome do arquivo + data do envio, e os botões **Substituir** (reabre o seletor; o
    novo upload apaga arquivo e linha do vídeo anterior — 1 vídeo ativo por tag) e **Remover**
    (**`ConfirmDialog`** irmão do diálogo, com pending e erro dentro dele — o `window.confirm`
    da 261 violava o Princípio V e foi trocado na 265; some da página pública imediatamente).
    O diálogo lê a tag da **lista viva** (`tags.find`, não uma cópia local) — assim que o
    upload/remoção invalida a query, ele mostra o novo estado sem fechar e reabrir (depois de
    Remover, o mesmo diálogo já oferece "Enviar vídeo"). Erro de upload (formato fora da
    allowlist, acima de 250 MB) aparece inline no diálogo.
  - **Aba "Vídeos"** *(feature 265)* — o painel de revisão, componentes em
    `apps/internal/src/components/nfc/` (`NfcVideosPanel` + `NfcVideoCard`):
    - **KPIs** (`DenseCard`): Tags ativas · Com vídeo · Sem vídeo · Nunca acessadas — calculados
      no cliente sobre a lista já carregada (com/sem vídeo contam só tags ativas); a busca não
      mexe nos KPIs.
    - **Busca** por código, nº, produto, evento ou cliente (filtra cards e lista sem vídeo).
    - **Cards com player**, agrupados por **evento (data desc) → "Clientes diretas (sem show)"
      → "Estoque"** (espelha a precedência da tabela). Cada card: vídeo em **`aspect-[9/16]` com
      `object-contain`** *(feature 297 — era `aspect-video`, que espremia todo vídeo vertical e foi
      o que o dono viu no print)*, `preload="metadata"` (obrigatório num grid com N players),
      título (fallback "Sem título — a página usa a copy padrão"), nº + código + `CopyButton` da
      URL pública, produto, cliente, data do envio, **peso e duração**, selo "com moldura", selo de
      **recados não lidos** (abre a lista da tag), badge "Inativa" quando for o caso (tag desativada
      com vídeo continua auditável por dentro — lá fora ela dá 404), e ações "Gerenciar vídeo"
      (abre o diálogo) e **"Ver na tabela"** (troca para a aba Tags, `scrollIntoView` +
      highlight `bg-gold-soft` de ~2s na linha — efêmero, não vai para a URL).
    - **Estado da conversão** *(feature 297)*: entrega em `pendente`/`processando` mostra
      "Preparando…" no lugar do player, e a lista faz polling de 3 s que **para sozinho** quando
      nenhuma entrega está mais na fila; `falhou` mostra o motivo e um botão "Tentar de novo"
      (`POST .../reprocessar`).
    - **"Moldura e abertura"** *(feature 297)*, no cabeçalho do painel: diálogo dos dois arquivos
      ÚNICOS da plataforma. A moldura tem prévia sobre fundo xadrez (é o que deixa a transparência
      visível — PNG opaco cobriria o vídeo inteiro e o servidor o recusa), aviso quando a proporção
      foge de 9:16, e "Salvar" explícito; o vídeo de abertura sobe assim que é escolhido, com barra
      de progresso. Estado vazio de cada um diz o efeito: sem moldura os vídeos saem sem moldura;
      sem abertura a página da tag abre direto no menu.
    - **Seção "Sem vídeo"**: tabela compacta das tags **ativas** ainda sem vídeo (a fila de
      trabalho do revisor), cada linha com "Enviar vídeo" (abre o diálogo direto no estado de
      upload) e "Ver na tabela". Vazio: "Todas as tags ativas têm vídeo."
    - Mobile: KPIs em faixa, grid de cards em 1 coluna, sem rolagem horizontal.
- **API**: `GET /api/3d/nfc` · `POST /api/3d/nfc/lote` · `PATCH /api/3d/nfc/<id>` ·
  `POST /api/3d/nfc/<id>/entregas` (multipart) · `DELETE /api/3d/nfc/<id>/entregas/<delivery_id>` ·
  `GET /api/3d/nfc/<id>/entregas/<delivery_id>/media` *(265 — espelho admin da mídia: mesmo
  gate, serve inclusive tag desativada e **nunca incrementa `access_count`**; é o `src` de todos
  os players do ERP)*.
- **Acervo (`/3d/acervo`)**: o formulário da peça ganhou o campo opcional **"Prefixo NFC"** com
  hint do formato do código — preenchido, presentes da peça geram tags automaticamente.

#### `/nfc/<code>` — página pública da tag NFC *(feature 255, SEM login; vídeo na 261; fotos na 389)*
- **Fotos da festa (389)**: botão "Fotos da festa" no menu, logo depois da mensagem especial, só
  quando a lista do servidor traz ao menos uma foto (pasta quebrada = menu de sempre, sem aviso). A
  cena `fotos` (`components/nfc/FotosDaFesta.tsx`): grade de 3 colunas (miniatura que falha vira
  "Foto indisponível"), foto aberta em tela cheia com anterior/próxima, deslizar e "Baixar foto";
  "Escolher fotos para baixar" → marcar (ou "Marcar todas") → barra presa no pé "Baixar N fotos" →
  "Baixar N fotos? Cada foto vai ser salva separada no seu celular" → andamento "N de M" com
  "Parar" → resultado com "Tentar novamente" para as que falharam. No iPhone/iPad os arquivos são
  juntados e o botão "Salvar N fotos no celular" abre a folha de compartilhar (de 20 em 20); no
  Android/computador cada foto vira um download. A palavra "Drive" não aparece para a cliente.
- **Endereço**: raiz do domínio (`app.mantoproducoes.com.br/nfc/<code>`) — **URL gravada na tag
  física, imutável e eterna**. Servida pelo bundle da vitrine via `NFC_PREFIX` no
  `frontend/server.js` (mesmo mecanismo do `/cadastro`; `isRootSurface` no `App.tsx` roda o
  Router sem basename e sem o `WishlistFloat`).
- **Objetivo**: a cliente encosta o celular na luminária e cai aqui. V1 era o "portal fechado"
  (identidade + Instagram); a 261 acrescentou um **vídeo pessoal**; a **297 transformou a tela
  única numa máquina de cenas**. Todo o conteúdo vem de `GET /api/nfc/<code>` — a página evolui
  (campanhas, fotos do evento) sem regravar tag nenhuma (`campaign: null` é o gancho).
- **UX** (mobile-first de verdade — o acesso nasce de um toque NFC, geralmente à noite ao lado
  da luminária acesa; 2ª rodada, redesenhada com a foto da peça física em mãos):
  - **Retrato da luminária**: céu noturno (gradiente roxo da paleta) com 12 estrelinhas
    piscando, nuvens difusas na base, e a **estrela "Magia de Sonhar" que ACENDE** como a
    lâmpada real — contorno apagado chega primeiro, o brilho quente sobe revelando o escrito
    (Fraunces itálico, SVG inline; cores da peça registradas como tokens `lamp.*` no
    `tailwind.config.ts` do app público — zero cor hardcoded). Halo `drop-shadow-lamp`
    "respirando". Com `useReducedMotion`: estrela já acesa, nada pisca.
  - A arte substitui a foto do produto do acervo (a luminária É a estrela); modo genérico usa o
    mesmo palco.
  - **As quatro cenas** *(feature 297)*, sobre o palco que NUNCA desmonta (a estrela só recua nas
    cenas de vídeo, como assinatura):

    ```text
    capa ──toque──▶ abertura ──fim/pular──▶ menu ──▶ mensagem ──envio──▶ agradecimento
      │                                      ▲         │                      │
      └── sem vídeo de abertura, ou aparelho ┘         └──────voltar──────────┘
          que já viu: entra direto no menu
    ```

    `AnimatePresence mode="wait"` com `key` da cena (molde de `ProductGallery.tsx`); com
    `useReducedMotion` a troca é instantânea e **nenhum conteúdo depende da animação para existir**.
  - **Capa** — um único convite grande ("Tocar para abrir"). Ela existe por uma razão técnica que
    virou vantagem: navegador de celular não deixa vídeo começar sozinho **com áudio**. O toque da
    cliente é o que libera o som, e é o mesmo gesto que abre o portal. Só aparece na primeira visita
    daquele aparelho (`localStorage`, chave `manto_nfc_abertura_vista`, memória **global** — a
    abertura é a mesma em todas as luminárias) e só quando há `intro_video_url`.
  - **Abertura** — `<video autoPlay playsInline controls>` do vídeo do sistema, com "Pular" sempre
    visível. `onEnded` e `onError` levam ao menu pelo mesmo caminho: abertura quebrada não pode
    prender ninguém numa capa eterna.
  - **Menu** — três botões `min-h-[48px]`: "Ver a mensagem especial" (**só quando há entrega
    pronta**), "Ouvir no Spotify" e "Seguir @mantoproducoes". Os dois externos com
    `rel="noopener noreferrer"` e URL vinda do servidor (botão sem destino é botão morto).
    *(355, até 06/12/2026)* Abaixo dos botões, o **cartão do Papai Noel** (`AnuncioPapaiNoel`):
    capa da campanha, "Novidade de Natal", título, frase do formato com vaga, "A partir de" e
    "Ver como funciona" → `/catalogo/v/papai-noel?origem=luminaria` na mesma aba. Só com a
    campanha publicada e com vaga na vitrine (`GET /api/virtuais/vitrine`); igual para qualquer
    código; some pela data de São Paulo depois de 06/12 (dívida 237: sair do código).
  - **Mensagem** — o vídeo da cliente em `aspect-[9/16]` com `object-contain`, palco com altura
    reservada pelas dimensões `width`/`height` que o payload manda (antes o layout pulava quando os
    metadados chegavam). Abaixo, o **recado**: textarea obrigatória com contador (máx. 1000), nome
    opcional, erro por campo via `fieldErrorsFrom`, e um caminho de volta ao menu sempre visível.
    Enviar troca a cena para o **agradecimento**, sem sair da página. Sair da mensagem não apaga
    rascunho não enviado.
  - **Código inexistente ou tag desativada = o MESMO menu**, apenas sem "Ver a mensagem especial" —
    nunca uma tela de erro, nunca a confirmação de que um código existe (SC-006). Os links do menu
    viajam também no payload vazio justamente por isso.
  - Toque ≥ 44px em tudo, sem rolagem horizontal de 320 a 430px.

---

### A.4.2 Marketing *(seção nova de navegação — feature 204)*

Grupo próprio na navegação lateral (entre "Impressão 3D" e "Comercial"), visível apenas para
`MARKETING` e `SUPERADMIN`.

#### `/marketing/painel` — Painel de Marketing
- **Acesso**: `MARKETING`, `SUPERADMIN` (gate de servidor em `GET /api/marketing/posts`).
- **Objetivo**: conduzir a produção de conteúdo do brainstorm ao ar, no mesmo lugar onde já vivem
  o catálogo (o Tema do post) e a revisão de mídia (a aprovação do material).
- **UX — alternador de visualização (Tabela ⇄ Kanban)**:
  - Persistido em `localStorage` (`manto_marketing_painel_view`), **mesmo padrão da tela
    `/admin/catalogo`** — a visão escolhida sobrevive ao recarregar.
  - O "trilho" do item ativo é um `motion.span` com `layoutId` que **desliza** entre as duas
    opções; a troca de visão é um `AnimatePresence mode="wait"` (fade + deslocamento de 8px,
    220ms). Ambos zerados sob `useReducedMotion()`.
- **UX — Kanban (Framer Motion)**:
  - Seis colunas na ordem do fluxo: 💡 Ideia · 🎬 Produção · 👀 Revisão · ✅ Pronto · 📅 Agendado ·
    🚀 Publicado, cada uma com contador e um "+" que abre o Dialog **já com aquele status
    pré-selecionado**.
  - Cada card tem `layoutId={"marketing-post-<id>"}` dentro de um `LayoutGroup`: ao mudar de
    coluna, o card **desmonta de uma e monta na outra** e o Framer interpola a posição — o
    movimento comunica a causa (o gesto) e o efeito (a nova coluna). Entrada/saída via
    `<AnimatePresence>` (`opacity`+`scale`, 280ms).
  - **Duas formas de mover, ambas com atualização otimista** (o card sai andando no gesto, não
    quando a API responde; erro reverte o cache e mostra "Erro ao mover"):
    - **Arrastar e soltar** (mouse/toque): o card é `drag` do Framer, com `whileDrag` (escala 1.04
      + sombra), cursor `grab`/`grabbing`, alça visual (`GripVertical`) e `dragConstraints` no
      próprio quadro — sem isso o `overflow-x-auto` recortaria o card no meio do gesto. A coluna
      sob o ponteiro **se realça** (borda/anel `accent`) e uma coluna vazia mostra **"Solte aqui"**;
      a coluna de origem não pisca. Enquanto o card está no ar, o quadro deixa de rolar por toque
      (`touch-action: none`), senão a rolagem competiria com o gesto.
      O alvo é resolvido por `elementsFromPoint` em coordenadas de **viewport** (`clientX/clientY`
      do ponteiro, ou `changedTouches` no toque) — a pilha de elementos alcança a coluna mesmo com
      o card levantado por cima dela. Soltar **fora de qualquer coluna** ou na mesma coluna não
      dispara requisição: o card volta sozinho (`dragSnapToOrigin`).
      Um arraste **não** abre o Dialog: o card guarda em `ref` que houve arraste e ignora o `click`
      que vem depois do `pointerup` (o `ref` é zerado no `pointerdown` seguinte).
    - **Setas ◀ ▶** no rodapé do card, para etapa anterior/seguinte — é o caminho de **teclado**
      (arrastar não é acessível por teclado) e o confortável em tela estreita. Uma linha de ajuda
      abaixo do quadro explica as duas formas.
  - O card mostra miniatura **quadrada** do Tema, título, plataforma, selo de urgência do prazo
    (`Atrasado Xd`/`Hoje` em vermelho, `≤3d` em dourado), situação do espaço de revisão, ícone de
    pasta quando há acervo no Drive, avatar **circular** do responsável e a data de publicação.
  - Rolagem horizontal fica **dentro** do quadro (`overflow-x-auto`) — a página nunca rola na
    horizontal, nem em 375px.
- **UX — tabela densa**: `Table` de `@manto/ui` (Postagem · Responsável · Plataforma · Status ·
  Prazo · Publicação · Revisão · Ações), ótima para varrer datas de publicação; o badge de revisão
  é link direto para `/revisao/:id`.
- **Estados**: `Skeleton` no carregamento, alerta em pt-BR no erro e vazio explicando que o card
  nasce na primeira coluna.
- **API**: `GET /api/marketing/posts` · `POST /api/marketing/posts` ·
  `PATCH|DELETE /api/marketing/posts/<id>` · `GET /api/marketing/opcoes`.

#### `/marketing/painel` → **Card de Postagem** *(Dialog de edição)*
- **Feature 256**: campo **"Link do post publicado"** (`permalink`, http(s), querystring removida) —
  é por ele que o auditor casa o card com as métricas reais do export da Meta. Mudar o status para
  "Publicado" sem link destaca o campo (borda dourada + orientação), sem bloquear.
- **Vínculo com o catálogo (múltiplos Temas, feature 204b)**: um post pode falar de vários Temas
  ao mesmo tempo (ex.: Reels que junta "15 Anos" e "Debutante"). A UI compõe o **`Combobox` de
  `@manto/ui`** (que continua single-select — nenhum componente novo entrou no design system)
  como "adicionar": cada seleção vira um chip removível abaixo, com `AvatarThumb` **quadrada** da
  capa (Princípio X.1/X.2); o Tema já escolhido some das opções do `Combobox`. O responsável usa o
  mesmo `Combobox` (single, como antes), com avatar **circular** (pessoa).
- `Status` e `Plataforma` são `<select>` nativos legítimos (5 e 7 opções — abaixo do limite de 10
  do Princípio X.1); as plataformas vêm do servidor (`MARKETING_PLATFORMS`).
- **Botão do Google Drive**: com `drive_folder_url` preenchido, aparece um botão visualmente
  distinto (contorno/fundo dourados + ícone de pasta) — **"Abrir Acervo de Mídia no Drive"** —
  com `target="_blank"` e `rel="noreferrer noopener"`. O servidor só aceita `http(s)`.
- **Ponte com a Revisão**: sem espaço vinculado, o botão **"Criar Espaço de Revisão"** cria o
  espaço com o título do post em um clique; com espaço, o bloco vira um botão grande
  **"Ir para Revisão →"** (`/revisao/:id`) mais a situação (`SEM MATERIAL`/`EM REVISÃO`/
  `PRECISA DE AJUSTES`/`APROVADO`) e a contagem de materiais aprovados.
- **Erro de validação nunca limpa o formulário** (Princípio V): o `fields` do 400 vira mensagem no
  campo exato; a limpeza só acontece no sucesso (remount por `key`).
- **Exclusão** com confirmação em duas etapas **dentro do próprio Dialog** ("Excluir
  definitivamente"), sem `window.confirm` e sem Dialog aninhado.
- O Dialog lê o post **do cache do TanStack Query** (não de uma cópia em estado): criar o espaço
  de revisão altera o post pela API, e uma cópia congelada seguiria oferecendo "Criar Espaço de
  Revisão" depois de o espaço já existir.
- **API**: `POST /api/marketing/posts/<id>/create-review` · `PATCH|DELETE /api/marketing/posts/<id>`.

#### `/marketing/metas` — Metas de Frequência (*Health Dashboard*)
- **Acesso**: `MARKETING`, `SUPERADMIN` (gate de servidor em `GET /api/marketing/goals`).
- **Objetivo**: responder de relance **qual assunto está pedindo post agora**, a partir das regras
  combinadas em reunião (ex.: "Festa de 15 Anos a cada 15 dias").
- **UX**:
  - Faixa de resumo no topo: 🚨 "N assunto(s) precisando de post" (vermelho) ou ✅ "Todos os
    assuntos em dia" (verde), com "X em dia · Y meta(s) acompanhada(s)".
  - Um card por meta, **ordenados por urgência** (sem posts → mais atrasados → em dia): miniatura
    quadrada do Tema (ou ícone de alvo quando a meta não tem Tema), intervalo alvo, selo
    `SEM POSTS`/`ATRASADO Xd`/`EM DIA` **com ícone** (nada depende só da cor), frase de urgência,
    barra de consumo do intervalo, "Último post" e "Próximo previsto".
  - CRUD da meta em `Dialog`: nome, intervalo em dias (com atalhos 7/15/30) e `Combobox` de Tema —
    com Tema o casamento com os posts é exato, sem Tema cai no casamento pelo nome no título.
  - Exclusão com confirmação em duas etapas dentro do card.
  - Entrada dos cards e reordenação com Framer Motion (`layout` + `AnimatePresence`), respeitando
    `useReducedMotion()`.
- **Regra de negócio visível na tela**: o status é derivado no servidor a partir dos posts
  publicados — mover um card do Kanban para "Publicado" conserta a saúde da meta na hora (e um post
  publicado sem data ganha a data de hoje automaticamente).
- **API**: `GET|POST /api/marketing/goals` · `PATCH|DELETE /api/marketing/goals/<id>` ·
  `GET /api/marketing/opcoes`.
- **Vínculos**: Meta → Tema do catálogo (`CatalogItem`) → postagens publicadas (`MarketingPost`).

#### `/marketing/desempenho` — Desempenho de marketing *(feature 256)*
- **Acesso**: `MARKETING`, `SUPERADMIN` (gate de servidor em `GET /api/marketing/desempenho`).
- **Objetivo**: o histórico que o auditor de marketing semanal grava a partir dos exports da
  Meta/Google — a memória que o e-mail não tem.
- **UX**: seletor segmentado 4/12/26 semanas + intervalo livre (`keepPreviousData`, sem piscar);
  4 KPIs (manchete = **leads no período e custo por lead**, ou alcance com o motivo quando não há
  atribuição; CAC do mês; gasto no período; posts publicados + metas atrasadas); gráficos SVG
  próprios (`components/charts/`): **um eixo por gráfico** (alcance por semana e seguidores são
  dois gráficos), barras de gasto por campanha (uma matiz = magnitude), **funil de unidades
  mistas como tiles** (gasto → cliques → leads → eventos com CPC/taxa/custo na seta); tabela
  semanal escondida em `<details>`; tabelas de campanhas e de posts (vínculo "pelo link" / "pela
  data" / "sem card"); metas atrasadas com atalho; lista de rodadas com arquivos rejeitados e
  motivo. Estado vazio explica onde salvar os exports e quando a rotina roda. Mobile: tabelas
  rolam dentro do bloco, página sem rolagem horizontal (375 px conferido).
- **Feature 334**: os leads contam também a ficha criada pela conversa (pela data em que entrou na base), e a tabela
  de campanhas ganha **Retornos** (fichas que já estavam na base e voltaram por anúncio da campanha; os eventos
  depois do retorno numa sublinha), fora do custo por lead. O texto de ajuda do bloco diz de onde vêm os dois.
- **API**: `GET /api/marketing/desempenho`.
- **Rotina que alimenta**: `scripts/marketing/` (collect → publish → checks → report), scheduled
  task `auditoria-marketing-semanal` (segunda 06:30, catch-up), skill local `marketing-auditor`.
  Relatório por e-mail com barras em HTML/CSS (Gmail não renderiza SVG).
- **Feature 345 — bloco "Por frente" no topo** (`components/marketing/PainelFrentes.tsx`):
  - Um card por frente (desde a 369: Festa infantil, Festa de 15 anos, Casamento, Corporativo, Festa adulta,
    EducaManto, Loja virtual), com:
    - o custo por venda **misto** contra o teto (o texto diz que é misto);
    - o selo de estado: "Dentro do teto" / "Acima do teto" / "Gasto sem venda" / "Sem anúncio";
    - gasto, conversas, vendas (quantas de cliente novo) e faturamento.
  - Selos da situação da Meta e do Google; "sem conexão" no lugar de gasto zero.
  - "Campanhas sem frente", com `<select>` que grava a correção.
  - Botão "Tetos e responsáveis" (`FrentesConfigDialog`): só o Superadmin salva.
  - Aparece também quando ainda não há rodada (vendas sem gasto).
  - A rotina passou a ler pelos conectores (skill `marketing-auditor`); o CSV ficou como plano B.
- **Feature 351 — painel atribuído**:
  - O card da frente põe em destaque o **custo por venda atribuída, com desconto** (o que vai contra o teto), e logo
    abaixo o atribuído (gasto ÷ vendas que um anúncio da frente trouxe) e o misto (gasto ÷ todas as vendas). O selo
    passa a ser o do atribuído ("Sem venda atribuída" quando nenhuma).
  - Acima dos cards, a regra e a premissa escritas: último contato pago até 45 dias antes da venda, evento criado
    depois do contato, desconto de 50% "até existir teste". Aviso em âmbar quando o período começa antes de
    01/06/2026, e a linha "N vendas vieram de campanha sem frente".
  - No pé do card, o **mês corrente**: "27 de 60 vendas da meta", "R$ 960,00 de R$ 2.500,00 em anúncio" e o foco do
    mês do calendário.
  - Botões "Calendário do ano" (`CalendarioDialog`: uma frente por vez, 12 meses empilhados com meta, verba e foco,
    abre no mês corrente) e "Metas, verba e tetos" (`FrentesConfigDialog`, que ganhou meta e verba ao lado do teto).
    Só o Superadmin salva.
  - Bloco novo `AtribuicaoPainel`: **Funil com custo** (Frente · Anúncio · Peça · Conceito, divisão em `?dividir=`;
    cada grupo com conversas, orçamentos, eventos, gasto e custo por etapa) e **Vendas atribuídas** (evento, data da
    venda, frente, de onde veio o contato; o valor só para o Superadmin; 10 primeiras e "Mostrar todas").
  - Tile "Custo por cliente novo de anúncio": gasto ÷ clientes novos que vieram de anúncio, com "N de M clientes
    novos vieram de anúncio".
  - Em 390 px, campanhas, posts e a tabela semanal viram cartões; a página não rola de lado (conferido em 390 × 844).
  - **API nova**: `GET /api/marketing/atribuicao`, `GET|PATCH /api/marketing/calendario`.

#### `/marketing/decisoes` — Decisões de marketing *(feature 345)*
- **Acesso**: `MARKETING`, `SUPERADMIN`. Aprovar e recusar: só `SUPERADMIN`. Os outros veem "Só o Superadmin aprova
  ou recusa".
- **Objetivo**: o que a rotina semanal propõe mudar na Meta/Google (nada muda sem aprovação) e o diário do porquê de
  cada mudança.
- **UX**:
  - Abas no endereço (`?aba=diario`).
  - Propostas: pendentes primeiro, cada uma com:
    - o antes → depois e o custo por dia;
    - o motivo com o número e a evidência;
    - "vale até" (7 dias);
    - Observação + Recusar/Aprovar.
  - Diário: selo "A reavaliar" ou o veredito, e "Nova entrada".
  - Datas no horário de SP.
  - Conferida em 390 px (o dono aprova pelo celular): cards empilhados, sem rolagem lateral.
  - **Feature 351**: cada proposta mostra frente, teto por venda, verba do mês e **impacto no mês** (com sinal: a pausa
    é negativa); o topo soma o "Aprovado neste mês". A observação ocupa a linha inteira em 390 px. A proposta nova
    avisa cada Superadmin no sino (ícone de megafone, link para esta tela).
  - **Feature 351**: "Nova entrada" ganha "Medir esta mudança (opcional)" — plataforma, alvo (campanha, conjunto ou
    anúncio) e id, métrica, janela (3 a 28 dias), dia da mudança e controle. A entrada com teste mostra antes → depois
    com a variação, o controle, o efeito líquido em pontos e a linha de base; "em andamento" enquanto a leitura não
    cobre a janela.
- **API**: `GET /api/marketing/propostas`, `POST …/<id>/decidir`, `GET|POST /api/marketing/diario`.

#### `/marketing/temas` — Temas e licença *(feature 345)*
- **Feature 365**: para o Superadmin esta tela virou a visão **Licença** do gerenciador do catálogo (`/admin/catalogo?visao=licenca`); o endereço antigo redireciona e o item de menu some. Quem é só Marketing continua aqui, com a mesma lista (`LicencaDosTemas`). A busca agora espera 300 ms.
- **Acesso**: `MARKETING`, `SUPERADMIN`. "Liberar para anúncio" de um licenciado só aparece para o Superadmin (o
  servidor dá 403 aos outros).
- **Objetivo**: o que pode ir para anúncio. A origem (autoral/licenciado/não classificado) é separada do "liberado".
- **UX**:
  - Contagem por origem.
  - Busca e filtros no endereço: origem, liberado, "só com sugestão".
  - Cada linha mostra a miniatura, a sugestão da rotina com o motivo, os botões de origem (Autoral e
    Licenciado, um toque marca; "Não classificado" só aparece para desfazer — 345c), o selo do liberado e
    o botão Liberar/Tirar do anúncio.
  - Confirmação em lote das sugestões: "Confirmar selecionados" / "Confirmar as sugestões desta página". Autoral
    confirmado sai liberado; licenciado sai não liberado.
  - **Feature 351**: 50 temas por página, com a página no endereço (`?pagina=`); filtro novo volta à página 1;
    "Anterior/Próxima" levam ao topo da lista. Em 390 px o nome fica em cima e as ações embaixo.
- **Card do Kanban** (`MarketingPostDialog`):
  - Alterna entre "Post orgânico" e "Anúncio". O anúncio abre frente, formato e briefing (objetivo, o que mostrar,
    letreiro), com a regra de imagem escrita no próprio pedido.
  - Tema não liberado aparece em vermelho antes de salvar, e o 422 cai no campo.
  - O card de anúncio mostra o resultado da peça.
  - No Kanban, selos "Anúncio" e "Pedido da rotina".
  - **Feature 351**: campo **Conceito** (o ângulo da peça, até 120 caracteres). O bloco do resultado diz "N anúncios
    ligados · M no ar", e cada anúncio "no ar", "sem gasto desde dd/mm" ou "sem leitura" (antes, todo anúncio ligado
    aparecia "no ar"); a linha "Plataforma" (gasto e conversas informadas) e a linha "Real" (conversas do CRM,
    orçamentos, vendas atribuídas e o faturamento delas).
  - **Feature 351, `/marketing/painel`**: filtros "Todas as frentes", "Posts e anúncios / Só posts / Só anúncios" e
    "Minhas peças" no endereço (`?frente&tipo&minhas=1`), aplicados na tela; contagem "N de M postagens"; selo da
    frente no card. As colunas do Kanban continuam rolando dentro do quadro (dívida no `docs/05`).

#### `/virtuais/campanhas` — Interações Virtuais (feature 205, US1)
- **Acesso**: `COMERCIAL`, `SUPERADMIN` (gate de servidor `require_virtuais_access()`).
- **Objetivo**: montar e acompanhar as campanhas do canal de venda self-service — chamadas de vídeo
  de 10 min e vídeos gravados com Personagens do catálogo.
- **UX**: tabela densa com uma linha por campanha — miniatura **quadrada** do personagem
  (`AvatarThumb`), situação em `Badge` (`Rascunho`/`Publicada`/`Pausada`), os dois preços, vendidos,
  faturado, horários disponíveis/total e vídeos consumidos/capacidade. Estado vazio convida a criar
  a primeira. Entrada da tabela com Framer Motion respeitando `useReducedMotion()`.
- **Valores**: sempre `R$ {formatBRL(...)}` do `@manto/money` — nenhuma máscara própria
  (Princípio IX).
- **API**: `GET /api/virtuais/campanhas`.

#### `/virtuais/campanhas/:id` — Edição da campanha
- **Acesso**: idem.
- **Visitas e vendas** (feature 344), card no topo, largura inteira: quatro números (Visitas,
  Reservas, Vendas, Conversão), tabela "De onde" × Visitas/Reservas/Vendas/Conversão (só origens com
  movimento, mais visitadas primeiro; vazia: "Nenhuma visita ainda. Divulgue um dos links abaixo…"),
  "Últimos 14 dias" (só dias com movimento, mais recente primeiro) e **Links para divulgar** — um por
  canal (`alo.mantoproducoes.com.br/<slug>?origem=instagram` etc.) com botão "Copiar" → "Copiado ✓".
  Atualiza a cada minuto. "Visita" = abertura da página numa aba (sem cookie).
  `GET /api/virtuais/campanhas/<id>/funil`.
- **UX**: quatro cards.
  - **Conteúdo público** — título, **foto de capa** (upload com prévia), texto de apresentação,
    termos de tolerância, WhatsApp de atendimento e **editor de perguntas frequentes** (feature
    224b). Capa e FAQ faltavam: a tela só mandava JSON, então a capa nunca chegava — e como ela
    é pré-requisito de publicação, **nenhuma campanha conseguia sair do rascunho**; o FAQ era
    carregado e reenviado sem ter editor, então saía sempre vazio na landing. Enviar capa faz a
    requisição virar `multipart` (`campaignBody` em `lib/virtuais.ts`).
  - **Preços e estoque** — os três preços em `MoneyInput` (digitação mascarada, valor cru no JSON),
    capacidade de vídeos com "N de M já vendidos" e prazo de entrega em dias. Desde a 341, **"Entrega
    dos vídeos até"** (data, opcional, erro no campo): preenchida, todo vídeo vendido até ela vence
    nessa data e a landing diz "entregue até 13 de dezembro"; vazia, vale o prazo em dias.
  - **Estoque de horários** — data + janela início/fim geram um horário a cada 15 min (chamada de
    10 + 5 de pausa do artista; 341b: 14h00–18h00 dá 14h00 … 17h45); o retorno diz quantos foram
    criados e quantos foram pulados (já existiam ou ficariam a menos de 15 min de outro). Lista os
    horários com selo de situação ("livre", "em pagamento", "vendido", "indisponível" — 341c). No
    livre e no indisponível há dois botões: o **cadeado** ("Marcar como indisponível" / "Liberar
    horário para venda" — reserva combinada fora do site; na loja ele fica riscado, não some) e a
    **lixeira**, que desde a 341c abre "Remover este horário?" (sem a confirmação, 7 horários saíram
    por engano em 19/11). Erro do cadeado (horário que entrou em pagamento) aparece acima da lista.
  - **Presentes 3D liberados** — `Combobox` pesquisável do Acervo 3D com miniatura **quadrada**
    (Princípio XII.2); as peças já liberadas viram chips removíveis.
  - Publicar/Pausar no cabeçalho, ao lado de Salvar. Todo botão mostra estado de carregamento
    (Princípio V).
  - **"Aparece na vitrine"** (feature 310, caixa marcada por padrão): desmarcada, a campanha
    publicada some de `/v` e só é achada por quem tem o link — é como se faz o teste real de R$ 1
    sem o público ver. Vai no Salvar como `listada`.
- **Regra de negócio visível na tela**: publicar exige preços, capa, prazo e termos — faltando
  qualquer um, o erro aparece **no campo culpado** e nada do que foi digitado se perde. Desde a 310
  também exige o pagamento da loja ligado em Configurações (InfiniteTag, segredo e interruptor):
  sem isso a publicação é recusada com o motivo (campo `pagamento`). Alterar
  preço **não** afeta pedidos já criados (os valores ficam congelados na reserva).
- **API**: `GET /api/virtuais/campanhas/<id>/admin` · `PATCH /api/virtuais/campanhas/<id>` ·
  `POST .../publicar` · `PUT .../acervo` · `POST .../horarios` · `DELETE /api/virtuais/horarios/<id>`.
- **Vínculos**: Campanha → `CatalogCharacter` → `FigurinoSheet`; Campanha ↔ `Acervo3DItem` (N:N).

#### Tema da estação nas três telas `/v*` *(feature 304)*

- `LojaLayout` (`frontend/apps/public/src/components/loja/LojaLayout.tsx`) envolve `/v`, `/v/:slug`
  e `/v/pedido/:token`: paleta `alo.*` do `tailwind.config.ts` (hoje o Natal das artes de
  marketing — verde-floresta, vermelho veludo, dourado), Playfair Display nos títulos, classe
  `tema-alo` no `<html>` enquanto montado (o verde vai até a borda no celular) e `<title>` da loja.
- A copy de marca é da **estação**, não da campanha, e mora em `src/lib/lojaTema.ts` (FAQ da loja,
  os dois formatos, passos, dicas do formulário, WhatsApp da empresa). Trocar de estação = trocar
  esse arquivo, a paleta `alo.*`, `TEMA_LOJA_VIRTUAL` (`app/email_service.py`) e a prévia
  `loja` de `frontend/server.js` com a imagem `apps/public/public/loja/og-natal.jpg`.
- Regras de redação: **não é só para criança** (341 — a avó, o padrinho, um adulto também recebem:
  o texto fala de "quem vai receber", a criança é o caso comum e a cartinha é "se for uma
  criança"); nunca presumir menina ou menino; cada reserva é de **um** formato.
- O botão flutuante da lista de desejos não aparece em `/v*`.

#### `/v/privacidade` — Aviso de privacidade da loja *(app público, feature 344)*

- **Acesso**: público, dentro do `LojaLayout` (tema e aviso de cookies). Link no rodapé de toda tela
  `/v*` ("Privacidade"), embaixo do botão de reservar e no aviso de cookies ("Saiba mais").
- **Conteúdo**, em linguagem simples: quem cuida (Manto Produções; canal = WhatsApp da loja), o que
  pedimos e para quê (de quem recebe, de quem compra, da visita), com quem dividimos (InfinitePay só
  e-mail e telefone; Google agenda e Meet; Meta só com o aceite), novidades só para quem marcou, por
  quanto tempo (dicas apagadas 30 dias depois da chamada ou do prazo do vídeo), direitos e cookies. Com
  o pixel ligado e uma escolha feita, "Mudar minha escolha" desfaz e recarrega.
- **Rascunho operacional**: falta revisão de advogado, CNPJ e e-mail do encarregado (`docs/05`).

#### `/privacidade` — Política de privacidade do atendimento *(app público, feature 354, SEM login)*

- **Endereço**: raiz do domínio (`app.mantoproducoes.com.br/privacidade`), servida pelo bundle da vitrine
  pelo mesmo mecanismo do `/cadastro` (`PRIVACIDADE_PREFIX` em `frontend/server.js`, `isRootSurface` no
  `App.tsx`). Também abre em `/catalogo/privacidade`. No host da loja (`alo.*`), `/privacidade` vai para o
  aviso da loja. **URL gravada no app "Manto Plataforma" da Meta**: não renomear.
- **Conteúdo**, em linguagem simples: quem cuida (Manto Produções; canal = WhatsApp), o que guardamos e
  para quê (a conversa, o anúncio de origem, os dados do contrato, as anotações da equipe), quem vê
  (comercial e administração), com quem dividimos (Meta, Render nos EUA, Google, ClickSign, meio de
  pagamento), por quanto tempo (sem prazo automático; o apagado no Instagram some), direitos pelo
  WhatsApp e o link para o aviso da loja. Sem cabeçalho nem lista de desejos.
- **Rascunho operacional**, como o da loja: falta advogado, CNPJ e encarregado (`docs/05` 210); exclusão
  a pedido é manual (`docs/05` 236).

#### Aviso de cookies *(app público, feature 344)*

- Só existe com `meta_pixel_id` preenchido (`GET /api/virtuais/rastreamento`) e enquanto a pessoa não
  escolheu (`localStorage`). Cartão fixo no rodapé: "Usamos cookies da Meta para saber quais anúncios
  trazem você até aqui. Só com o seu ok. Saiba mais" + **Recusar** / **Aceitar** (44px). Escolheu,
  some na hora (sem animação de saída: com `AnimatePresence` ele ficava transparente por cima do botão
  de reservar). Só com "Aceitar" carrega o `fbevents.js`: `PageView` por página da loja,
  `InitiateCheckout` na reserva, `Purchase` uma vez por pedido pago (`enviarCompraUmaVez`). Nada de
  nome, e-mail ou telefone vai para a Meta.

#### `/v` — Vitrine da loja *(app público, feature 224e; tema na 304)*

- **Acesso**: público. É o que `alo.mantoproducoes.com.br` abre.
- **Ordem**: sobretítulo + "Uma chamada com o Papai Noel" + foto do Noel → botão "Ver horários"
  (com uma campanha só, vai direto a ela) → os dois formatos (ao vivo: "pode mostrar a cartinha";
  vídeo gravado: recado, sem hora) → como funciona → "Reservas abertas para o Natal" (cards das
  campanhas publicadas; esgotada continua listada) → FAQ da loja → WhatsApp.
- **API**: `GET /api/virtuais/vitrine`.
- **Prévia de link** (crawler): `<title>`/`og:*` fixos da estação, imagem 1200×630 do bundle.
- **Sem campanha publicada (372)**: no lugar de tudo acima entra `EntreTemporadas`
  (`components/loja/EntreTemporadas.tsx`): "Alô · Novas datas em breve", "Próximo tema" e "Próxima
  data" como "Em breve", botão "Acompanhar no Instagram" (`@mantoproducoes`), "Como é uma chamada do
  Alô" e "Já passou pelo Alô" com a edição de Natal de 2026 ("Edição encerrada"). O link de uma
  campanha fechada (`/v/:slug` com 410) abre a mesma página com "As reservas desta edição estão
  encerradas." no topo. Texto em `ENTRE_TEMPORADAS` (`lib/lojaTema.ts`). Desde a 372 a prévia de link
  sai sem imagem ("Alô: novas datas em breve"). **É o estado em produção desde 05/12/2026.**

#### `/v/:slug` — Landing e checkout da campanha *(app público, feature 205 US2)*

> **304**: horários agrupados por dia, lidos do texto de `start_at` (hora de Brasília, sem
> fuso); o campo de dicas muda de rótulo e exemplo com o formato ("O que o Papai Noel precisa
> saber?" × "O que o Papai Noel deve dizer no vídeo?"); campanha sem FAQ próprio mostra o FAQ da
> loja; o WhatsApp cai no da empresa quando a campanha não tem um.

> **341**: a ficha pede "Nome de quem vai receber" (a chave segue `child_name`); o cartão da
> chamada diz "Se for uma criança, dá para mostrar a cartinha"; o do vídeo, "entregue até 13 de
> dezembro" com a data da campanha (`entregaDoVideo`, data pelo texto, sem fuso) ou "em até N dias";
> o FAQ da loja ganhou "É só para criança?". A página do pedido mostra "Para" no lugar de "Criança".

> **341c**: a grade mostra também os horários que não dá para escolher (vendido, em pagamento ou
> marcado à mão pela equipe), **riscados**, com contorno tracejado e sem clique (`aria-label` "…,
> indisponível"), na ordem da hora; a legenda vira "Horário de Brasília. Riscados: indisponíveis."
> Sem nenhum livre, aparece o aviso de sempre e a grade de riscados embaixo.

> **344**: a página conta **uma visita por aba** (`useRegistrarVisita`, guard em `sessionStorage`) com a
> origem do link (`?origem=`/`utm_source`) ou da procedência (`origemDaVisita`), sem cookie; a ficha
> ganha **"Seu nome"** (obrigatório na tela — "Conte para a gente o seu nome." —, opcional no
> servidor) e, depois do e-mail, a caixinha **desmarcada** "Quero receber novidades da Manto Produções
> por WhatsApp e e-mail" (versão do texto em `VIRTUAL_ACEITE_VERSAO`); abaixo do "Cartão ou PIX" vem
> "Usamos seus dados só para a reserva, o pagamento e a chamada. Privacidade" (link para
> `/v/privacidade`). Com o pixel ligado e aceito, a reserva criada manda `InitiateCheckout`.

> ⚠️ **Rota de produção: `/catalogo/v/:slug`.** Estas telas moram em `frontend/apps/public`
> (`App.tsx:37-38`), que roda sob o basename `/catalogo` em produção — é assim que o backend gera os
> links (`app/email_service.py:594` e `:672`, `app/marketing/virtuais_ops.py:919`). Diferente de
> `/f/*`, **não há redirect curto** para `/v` em `frontend/server.js`. Em dev
> (`npm run dev:public`) elas ficam na raiz. O mesmo vale para `/v/pedido/:token` abaixo.
> *(Os blocos `/v/*` estão fisicamente nesta seção A por herança da feature 205, mas pertencem à
> seção B — app público.)*

- **Acesso**: público, sem login. Rascunho → 404; pausada → 410 (a família precisa saber se errou
  o link ou se a campanha saiu do ar).
- **Objetivo**: vender a interação sem atendimento — do link do Instagram ao pagamento.
- **UX (mobile-first, Princípio X)**: coluna única, capa, textos, escolha de modalidade com os dois
  preços, prazo do vídeo gravado visível **antes** da compra, grade de horários, upsell de presente
  3D com miniatura, ficha da criança, total e botão de reservar. **FAQ somente no fim da página**
  (FR-013), seguido do atalho de WhatsApp.
- **Regras visíveis na tela**: erro de validação destaca o campo, leva o foco e **não apaga nada**
  do que foi digitado; `409` mostra aviso e recarrega os horários; `429` explica o limite; `502`
  avisa que o pagamento não abriu — e o horário já voltou ao estoque. O botão nunca fica "morto".
- **Feature 310**: o `429` do mesmo telefone traz `existing_order_token` (só para a mesma origem) e o
  aviso do topo ganha "Ver a reserva que já tenho" e — só na aba que criou a reserva, que guardou o
  `client_token` dela em `sessionStorage` (`lembrarReservaDaAba`) — "Abandonar e reservar este"
  (`POST …/abandonar` e reenvia o formulário; com sinal de pagamento o servidor recusa com 409 e a
  frase aparece no topo). Antes o texto mandava "abandonar" sem ter como.
- **Feature 310**: só aparecem horários que começam a mais de 2 h (reservar em cima da hora dá 409
  "Este horário fecha 2 horas antes. Escolha outro."); com o pagamento desligado a campanha continua
  visível e reservar mostra no topo "As reservas estão fechadas por enquanto." (`503`, tratado como
  o `502`); a contagem dos 15 minutos parte de `seconds_left` do servidor (`useContagemDeSegundos`),
  não do relógio do aparelho; depois de cada reserva criada a aba ganha `client_token` novo
  (`renovarClientToken`) — a reserva seguinte na mesma aba (outro horário, o irmão) é um pedido novo,
  nunca o link do anterior.
- **Conferido** em 375px e 320px: sem rolagem horizontal, alvos ≥ 44px, nada abaixo de 12px.
- **API**: `GET /api/virtuais/campanhas/<slug>` · `GET .../horarios` · `POST .../reservar` ·
  `GET /api/virtuais/enderecos/autocomplete`.

#### `/v/pedido/:token` — Acompanhamento do pedido *(app público, feature 205 US2)*
- **Acesso**: público, por endereço não adivinhável. **Nenhum dado de criança aparece aqui** —
  nome, endereço, sala e vídeo exigem a validação dupla que entra na US5 (FR-044a).
- **Objetivo**: ser o destino do retorno do checkout. Como a confirmação do pagamento é
  assíncrona, mostra "aguardando" e **vira "confirmado" sozinha** (FR-035a).
- **Detalhe que importa**: a consulta continua rodando com a aba em segundo plano e revalida ao
  voltar o foco — a família vai pagar em outra aba, e sem isso voltaria a uma tela congelada.
- **Três esperas, três textos (feature 310)** — antes, quem voltava do checkout **sem** pagar lia
  "aguardando a confirmação do pagamento" e achava que tinha pago (`chaveDoRotulo`):
  - **"Gerando o pagamento…"** — pedido `reservado` ainda sem link; "Seu horário está guardado";
  - **"Ainda não identificamos o pagamento"** — link gerado e nenhum aviso; "se você já pagou, esta
    página atualiza sozinha… se ainda não, é só tocar em 'Ir para o pagamento'";
  - **"Confirmando o pagamento…"** — o servidor diz `confirming` (há aviso esperando decisão) ou a
    página está mandando o retorno do checkout.
  A página se atualiza a cada 5 s em `reservado` e `aguardando`.
- **Contagem pelo servidor**: o tempo restante vem de `seconds_left`; `locked_until` é hora de
  Brasília sem fuso e um aparelho em Manaus contava 75 minutos.
- **Retorno do checkout**: a InfinitePay devolve a família com `order_nsu`, `slug`,
  `transaction_nsu`, `capture_method` e `receipt_url` na URL. A página lê esses parâmetros **uma
  vez**, manda ao servidor (`POST …/retorno`), põe o resumo que voltar no cache e **limpa a URL** na
  hora (`replace`) — o link compartilhado depois não carrega identificador nenhum. Falha do envio
  não trava a tela; a varredura termina o trabalho. **Desde a 340 o envio repete sozinho** em
  erro de rede ou 5xx (o 502 de um deploy do backend): até 3 vezes, em 5 s, 20 s e 60 s
  (`useRetornoCheckout`, `retry`/`retryDelay` do TanStack, que guarda os identificadores entre as
  tentativas); a página fica em "Confirmando o pagamento…" enquanto tenta. Resposta 2xx ou 4xx não
  repete. Nenhum texto novo.
- **API**: `GET /api/virtuais/pedidos/<public_token>` · `POST /api/virtuais/pedidos/<public_token>/retorno`.

#### `/virtuais/devolucoes` — Devoluções pendentes *(feature 205 US3)*
- **Acesso**: `COMERCIAL`, `SUPERADMIN`.
- **Objetivo**: garantir que nenhuma devolução se perca. A InfinitePay **não publica API de
  estorno**, então quando um pagamento cai em horário já vendido o sistema cancela o pedido, abre
  a devolução aqui e cobra até alguém marcar como concluída.
- **UX**: tabela com família, valor em BRL, `invoice_slug` e `transaction_nsu` (o que a equipe usa
  para achar a cobrança no painel da operadora), contato e o botão "Já devolvi" com confirmação em
  duas etapas. Desde a 310 cada devolução mostra também o código do pedido (`order_nsu`) e a data e
  hora, para casar com o extrato da operadora, e o motivo em frase (motivos novos: pagamento em
  dobro, pedido já cancelado, horário que já tinha começado, vídeos esgotados, desistência).
- **Aba "Pagamentos a conferir"** (feature 310; a tela vira duas abas, "Devoluções (N)" e
  "Pagamentos a conferir (N)"): o que precisa de alguém no app da InfinitePay sem ser devolução —
  valor pago diferente do pedido, pagamento sem pedido correspondente, aviso que ficou sem decisão,
  reserva liberada sem resposta da operadora ("pode ter sido paga") e recusa da operadora ao gerar o
  link (agrupada: "N pedidos com o mesmo erro"). Colunas: o que aconteceu (com a campanha), pedido e
  data/hora, valor do pedido e o pago (em vermelho quando difere), cobrança na operadora (slug, NSU e
  o link "comprovante") e "Marcar como resolvido", que pede "Confirmar" na própria linha —
  irreversível e auditado. Vazio: "Nada a conferir nos últimos 30 dias." Abandono de checkout nunca
  aparece aqui. O sino de Comercial e Superadmin avisa quando nasce devolução ou item a conferir.
- **API**: `GET /api/virtuais/devolucoes` · `PATCH /api/virtuais/devolucoes/<id>` ·
  `GET /api/virtuais/pagamentos-a-conferir` · `PATCH /api/virtuais/pagamentos-a-conferir/<tipo>/<id>`.

#### Detalhe do evento — seção **Interação virtual** *(feature 205 US3)*
- Aparece só em evento `event_type='VIRTUAL'` (mesmo padrão de `Presente3DSection`).
- Traz o que o talento precisa para executar: nome e idade da criança, **dicas da família em
  destaque**, contato, endereço do presente (quando houver) e o botão "Entrar na sala".
- Sala pendente → aviso de que a venda está válida e a sala pode ser gerada de novo.

#### `/virtuais/producao` — Fila de Produção de Mídia *(feature 205 US5)*
- **Acesso**: `COMERCIAL`, `CASTING`, `SUPERADMIN`.
- **Objetivo**: responder "o que eu gravo agora". Espelha a arquitetura da Fila 3D (feature 200).
- **UX**: tabela densa, **uma linha por entrega**, com os quatro blocos na mesma altura —
  horário/modalidade, criança, **dicas da família** e presente 3D. Prazo vencido tinge a linha;
  prazo próximo é sinalizado. Filtros de situação e data não recarregam a página (a lista anterior
  fica visível enquanto a nova chega).
- **Ações na própria linha**: entrar na sala (ao vivo), enviar/substituir o vídeo (gravado) e o
  atalho de WhatsApp com a mensagem pronta.
- **"Cancelar e abrir devolução"** (feature 310; ícone vermelho na linha de entrega não
  finalizada): para a família que desistiu. O `ConfirmDialog` destrutivo diz que o pedido sai da
  agenda, da fila e dos relatórios, que a devolução abre em Devoluções e que o Pix é devolvido pela
  equipe no painel da InfinitePay, e pede o **motivo** (obrigatório). O horário volta à vitrine só se
  ainda faltar mais de 2 h; a família recebe o e-mail de cancelamento. Presente 3D que já entrou em
  impressão recusa o cancelamento ("combine com a produção antes"). O servidor aceita só Comercial e
  Superadmin.
- **Regra visível**: só existem `pendente`, `gravando` e `finalizado`. Finalizar uma entrega
  gravada sem vídeo é recusado, com o motivo no campo.

#### `/v/pedido/:token` — incremento de validação dupla e vídeo *(US5)*
- Antes de validar: só situação, horário, valor e a dica dos 4 últimos dígitos do telefone.
- Depois de confirmar o telefone: nome e idade da criança, as dicas que a família escreveu, o
  presente, o endereço e o **player do vídeo** — servido por endpoint validado, nunca por link de
  arquivo.
- Cinco erros de telefone bloqueiam por 15 minutos; a sessão expira por 30 min de inatividade.
- **Vídeo gravado não mostra "entrar na chamada"** — não existe chamada nesse produto.

#### `/v/:slug` — etapa de presente 3D *(US4)*
- Acima de 10 peças, `Combobox` pesquisável com miniatura quadrada (Princípio XII.1); abaixo,
  grade visual de `AvatarThumb` — no celular, ver o presente vale mais que ler uma lista.
- O endereço só é exigido quando há presente selecionado, via `GoogleAddressInput`.
- Campanha sem acervo liberado não mostra a etapa, e o servidor recusa `gift_item_id`.

---

### A.5 Comercial

#### `/vendas` — Dashboard Comercial *(pivot na feature 196; era "Pipeline de Vendas")*
- **Acesso**: `COMERCIAL`, `FINANCEIRO`, `SUPERADMIN` ou responsável EducaManto
  (`_can_view_vendas()`).
- **Objetivo**: é a tela de metas e performance de quem vende. O papel `COMERCIAL` **não** acessa
  o Painel Financeiro, então esta é a única superfície onde ele acompanha o próprio resultado.
  Até a 195 era uma cópia empobrecida da tabela do Painel Financeiro (venda/custo/lucro/comissão,
  sem período e sem KPI) — redundante para o gestor e pouco útil para o vendedor.
- **Duas personalidades, decididas no servidor** (`can_filter_seller` / `scope_label`):
  - **Vendedor comum** → "Minhas vendas": KPIs e tabela só com as vendas dele, **sem** filtro de
    vendedor. Passar `seller_id` na URL não muda nada (o servidor ignora). O responsável
    EducaManto sem papel comercial cai aqui, restrito aos eventos `(EDU…`.
  - **Financeiro/Superadmin** → "Empresa toda": KPIs consolidados, coluna **Vendedor** na tabela e
    `<select>` "Todos os vendedores".
- **Filtros de período** (topo, botões): **Mês atual** · **Mês anterior** · **Últimos 30 dias** —
  resolvidos por `_resolve_period()`, o mesmo helper do Painel Financeiro. A faixa de datas
  resolvida aparece ao lado ("01/06/2026 a 30/06/2026").
- **4 cards de KPI** (grid 1/2/4 colunas), na estética do Painel Financeiro:
  1. **Total vendido** (R$) — subtítulo mostra o desconto concedido no período, quando houver.
  2. **Ticket médio** (R$) — total ÷ eventos fechados.
  3. **Eventos fechados** (quantidade).
  4. **Comissão prevista** (R$) — **destacado em verde sutil** (borda + fundo `green-soft`) para
     incentivar o comercial. Para gestor é a comissão projetada da equipe; para o vendedor, a
     projeção sobre as vendas dele.
- **Card "Cancelamentos do período"** *(feature 312)*: logo abaixo dos KPIs, só com cancelado no mês do
  cancelamento (no escopo da tela): cancelados, pago, devolvido, a devolver, retido, comissão do retido e BV do
  retido — mais imposto e efeito no resultado para Superadmin e Financeiro — e a lista com o link de cada evento
  (é por aqui que a vendedora acha o próprio cancelado). Para quem abre a página, "Ver na página de
  Cancelamentos" filtrada no mês. A lista de vendas segue sem o cancelado e sem botão.
- **Cancelados** *(feature 306)*: o retido dos cancelados do período (pelo mês do cancelamento, no
  escopo da tela) entra no **Total vendido** do vendedor congelado no ato, com a sublinha "… ·
  inclui R$ X retidos de N cancelamento(s)", e a comissão do retido entra na **Comissão prevista**
  do beneficiário congelado ("· inclui R$ X do retido"); ticket médio, eventos fechados e desconto
  não mudam.
- **Tabela de acompanhamento (funil fechado)**, componentes `Table`/`TableRow`/`TableCell` de
  `@manto/ui`. Colunas: **Data do evento** · **Cliente** (contratante do `EventClient`, com
  fallback para o cliente denormalizado) · **Evento** (título ou rótulo do grupo, com badge
  `GRUPO`/`PERMUTA` e a data em que a venda foi fechada) · **Valor da venda** (com o preço de
  tabela riscado quando houve desconto) · **Vendedor** (só gestor) · **Contrato**
  (`Badge` — Assinado/Pendente/Sem contrato) · **Cobrança** (`Badge` — Pago total/Parcial/
  Pendente/Permuta) · **Ações** ("Ver evento" → `/events/:id`).
  Rola dentro do próprio contêiner no mobile — o corpo da página nunca rola na horizontal.
- **Nota de negócio**: as colunas de **Custo** e **Lucro líquido** saíram desta tela e **não
  existem no payload** — são informação do setor financeiro. O foco aqui é a relação comercial.
- **O que conta como venda fechada** (`vendas_ops.list_closed_sales`): evento com `sale_value > 0`
  ou marcado como cortesia/permuta; recortado pela **data de fechamento** (`sale_date`, ou a data
  do evento quando ninguém preencheu `sale_date` — sem esse resgate some receita real do
  relatório); satélites de grupo comercial ficam de fora (o principal carrega o valor do grupo).
  Evento de agenda ainda sem valor **não** aparece — quem cobra esse preenchimento é a auditoria
  do Painel Financeiro. Permutas entram na lista com badge, mas **não** somam nos KPIs (mesma
  régua de `eventos_com_venda` do Painel Financeiro).
- **Estados**: `Skeleton` de 4 cards + tabela no carregamento; alerta em pt-BR no erro; vazio com
  "Nenhuma venda fechada neste período. Troque o filtro acima para ver outro mês.". Troca de
  período/vendedor faz o bloco reanimar com Framer Motion (220ms, respeitando
  `useReducedMotion()`).
- **Banner de falha de entrega** (feature 205f, `components/AvisosFalhosBanner.tsx`): aparece na
  Fila de Produção de Mídia e no painel do evento virtual quando um aviso automático não chegou à
  família ou quando a sala do Meet parou de ser retentada. Distingue "ainda tentando" (a varredura
  insiste sozinha) de "esgotado" (o sistema desistiu; alguém precisa agir), e traz os botões
  **Reenviar manualmente** e **Tentar criar a sala de novo**. Falha silenciosa era o pior desfecho:
  a equipe jurava ter enviado e a família não tinha recebido nada.
- **Loja de Interações Virtuais fora do funil** (feature 205): venda virtual não tem vendedor —
  ela se fecha sozinha na loja pública. Deixá-la aqui inflaria metas que ninguém bateu e afundaria
  a taxa de conversão de quem vende de verdade. Some da tela do vendedor comum e, para gestor,
  aparece num **card próprio acima do funil** (vendas · receita · ticket do canal) com o botão
  "Incluir no funil" — opt-in explícito, `?incluir_loja_virtual=1`. O vendedor comum não recebe o
  bloco nem com o parâmetro: escopo é decisão do servidor.
- **API**: `GET /api/vendas/pipeline?period=&seller_id=&incluir_loja_virtual=`.
- **Vínculos**: `/events/:id` (ação de linha), `/financeiro/comissoes` (a comissão prevista aqui é
  a mesma base que vira `CommissionPayment` lá) e `/financeiro` (Painel Financeiro — custo, lucro
  e auditoria de eventos sem valor).

#### `/clientes` · `/clientes/:id` — Clientes
- **Acesso**: `COMERCIAL`, `FINANCEIRO`, `SUPERADMIN` (`_require_vendas()`).
- **UX**: busca, criação rápida (dedupe por telefone), edição, exclusão, histórico de eventos.
- **Métricas no topo da lista (feature 220)**: KPIs **Novos este mês**, **Com evento** e
  **Recorrentes (2+ eventos)** + barras de **novos clientes por mês** (12 meses; tooltip com a
  quebra formulário/Kommo/manual; desde a 344 também **Loja**, as fichas nascidas de venda da loja).
  `GET /api/clientes/metricas`.
- **Novidades (feature 344)**: no card **Contato** da ficha, a linha "Novidades" — "Aceitou em dd/mm/aaaa"
  com a origem ("Loja: <campanha>") ou "Sem aceite registrado". É o que diz se a equipe pode mandar
  novidade por WhatsApp/e-mail (LGPD: consentimento). A ficha do comprador nasce na **venda** da loja,
  com nome, telefone, e-mail e a origem do acesso — nunca os dados de quem recebe.
- **Consentimentos (feature 350)**: cartão na coluna da esquerda, depois de **Contato** (a linha "Novidades" da 344
  só aparece com backend velho). "Novidades por WhatsApp e e-mail" com o selo **Autorizou** / **Sem aceite**, a
  data e a origem (ou "Saiu em dd/mm · origem. Não prospectar."); **Registrar aceite** / **Retirar aceite** abrem
  o diálogo com o texto exato e a versão, e a origem num rádio de quatro opções (Conversa, Resposta ao orçamento,
  Telefone, Pessoalmente). **Aniversários autorizados**: primeiro nome e data de cada criança, **Inserir
  aniversário** (nome, data, origem e a caixa "A responsável autorizou com este texto…", nunca pré-marcada; sem
  ela o servidor aponta a caixa) e **Remover** com `ConfirmDialog` (apaga nome e data). **Ver histórico (N)**
  abre, com movimento, cada aceite e retirada: data e hora (São Paulo), origem, autor ("A cliente" / "Sistema"
  quando não há usuário), referência e o texto com a versão. O Financeiro vê o cartão sem os aniversários e sem
  os botões.
- **Indicação e parceiro (feature 350)**: cartão logo abaixo. **Indicado por** (link para a ficha, Combobox de
  busca, "Remover"), **Indicou** (as fichas que esta indicou) e **Parceiro** (nome · tipo, "(inativo)" quando
  for o caso; Combobox dos ativos com a comissão declarada). Selecionar já salva; erro apontado no campo.
- **Atalhos (feature 350)**: no cabeçalho de `/clientes`, **Pós-evento ›** e **Aniversários ›** (Comercial e
  Superadmin, pela `flags.pode_editar_base` da lista) e **Parceiros ›** (todos os papéis da tela).
- **Linha do tempo (feature 335)**: o primeiro cartão da coluna da direita (no celular, depois do cadastro). Os
  marcos do mais novo para o mais antigo, com ícone, título, data e hora (São Paulo), uma linha de detalhe e o link
  ("Abrir conversa", "Ver orçamento", "Ver evento") quando a pessoa abre a tela; os 10 primeiros e "Mostrar
  todos (N)". O Financeiro vê os marcos sem os links de conversa e de orçamento. `GET
  /api/clientes/<id>/linha-do-tempo`.
- **Origem (feature 334)**: no card **Contato**, as linhas **Origem** (o `lead_origin`; sem anúncio, com a
  campanha do Kommo), **Primeiro anúncio** (“título” · campanha · dia) e **Anúncio mais recente** (só quando é outro
  contato: a repescagem). O dia sai no fuso de São Paulo.
- **Ficha (`/clientes/:id`, feature 220)**: no card **Eventos**, o cancelado não aparece (feature 312; vê-se na
  página de Cancelamentos); o cabeçalho diz "N evento(s) · total vendido", e o total, que soma o retido (306),
  ganha a sublinha "inclui R$ X retidos de N cancelamento(s)". No histórico de formulários, o evento de um
  formulário ligado a um cancelado leva o selo "Cancelado". Além do card **Eventos** (agenda 2026+), o card
  **"Festas anteriores (formulários)"** lista os formulários preenchidos pela cliente — data da
  festa, link para o evento quando existe ("na agenda") ou marcação "só formulário" (histórico
  pré-2026, que não é materializado no calendário). É a base do marketing de recompra.
  **Feature 266**: as linhas "só formulário" passaram a ser clicáveis (`/formularios?resposta=<id>`),
  e a ficha ganhou o card **"Avaliações"** — nota média em estrelas + notas/comentários dela,
  consumindo `GET /api/clientes/avaliacoes?client_id=` (o filtro já existia no servidor e nenhuma
  tela usava). ⚠️ O recorte do servidor é por `CalendarEvent.client_id` — o FK do **contratante** —
  enquanto o card "Eventos" logo acima lista pela associação múltipla `EventClient`: quem entra num
  evento só como assessora aparece lá e não aqui, e por isso o estado vazio diz *"nenhuma avaliação
  nos eventos em que ela é a contratante"*. Unificar os dois recortes mudaria a semântica de
  `/clientes/avaliacoes` inteira — fica para uma feature própria.
- **Cadastro manual (feature 258)**: botão **"Nova cliente"** no cabeçalho (e no estado vazio da
  busca) abre diálogo com nome*, telefone*, e-mail, empresa, CPF, CNPJ e endereço. Reusa
  `POST /api/clientes/quick-create` (feature 165) e a regra de telefone único: número já
  cadastrado devolve a ficha existente com aviso "nada foi duplicado" + atalho para abri-la, e
  **não sobrescreve** nada dela. Cadastro real invalida lista, busca e métricas (aparece sem F5)
  e nasce com `source="manual"`, separado no gráfico por origem.

#### `/clientes/pos-evento` — Pós-evento *(feature 350)*
- **Acesso**: `COMERCIAL`, `SUPERADMIN` (`GET /api/pos-evento`; os demais recebem 403).
- **Objetivo**: no dia seguinte à festa, preparar **uma** mensagem: agradecimento, link das fotos (se houver),
  avaliação, indicação, convite para receber novidades e "responda SAIR". Nada sai sozinho.
- **UX**: eventos dos últimos 7 dias até agora, do mais recente (sem ensaio e sem os dias satélites de um grupo);
  cada linha com título (link para o evento), data · contratante, selo **Pendente** / **Copiado em dd/mm** /
  **Enviado em dd/mm** e **Avaliação recebida**; o subtítulo conta os pendentes. **Preparar mensagem** / **Ver
  mensagem** abre o diálogo do pós-evento (o mesmo do evento).
- **Diálogo "Pós-evento"** (`PosEventoDialog`, também no menu **Ferramentas** do evento como "💬 Pós-evento
  (avaliação e indicação)", no lugar do antigo "Pedir feedback da cliente"): campo **Link das fotos (opcional)**
  — a prévia relê 400 ms depois de digitar e aponta o link inválido —, a mensagem montada pelo servidor,
  **Copiar mensagem** (copia dentro do toque e só então registra; se o navegador recusar, o aviso aparece no
  próprio diálogo: "Selecione o texto da mensagem e copie à mão") e **Enviar pela conversa** (só ativo com o CRM
  ligado, a conversa da contratante e a janela de 24 h aberta; senão o motivo aparece embaixo da mensagem). O
  rodapé quebra em duas linhas no celular.

#### `/clientes/aniversarios` — Aniversários *(feature 350)*
- **Acesso**: `COMERCIAL`, `SUPERADMIN` (dado de criança; `GET /api/clientes/aniversarios`).
- **UX**: só leitura. Crianças com aniversário de hoje a 60 dias cuja responsável autorizou guardar o aniversário
  **e** recebe novidades; cada linha: primeiro nome · "faz N anos", dia/mês, responsável e telefone (link para a
  ficha) e o selo **Hoje** / **Amanhã** / **Em N dias** (dourado até 7 dias). Vazio: "Nenhum aniversário
  autorizado nos próximos 60 dias." O envio do lembrete é outra feature.

#### `/clientes/creditos` — Créditos *(feature 400)*
- **Acesso**: `COMERCIAL`, `SUPERADMIN` (aba "Créditos" do módulo Clientes; `GET /api/creditos`).
- **UX**: total em aberto e lista (cliente, saldo, número, festa de origem, situação, validade);
  "Mostrar também os que já não têm saldo". Tocar abre o detalhe (`?credito=<id>`) com o extrato e
  **Ver certificado**; **Alterar validade**, **Devolver por PIX** e **Encerrar** só para o Superadmin.
- **Certificado**: imagem desenhada no navegador, com **Copiar imagem** e **Copiar mensagem**. Abre
  sozinho quando o crédito nasce.

#### `/clientes/parceiros` — Parceiros *(feature 350)*
- **Acesso**: leitura `COMERCIAL`, `FINANCEIRO`, `SUPERADMIN`; criar, editar, desativar e reativar só Comercial e
  Superadmin (`flags.pode_editar`).
- **UX**: lista por nome com tipo · contato · telefone, selos **Comissão N%** (declarada) e **N clientes**;
  "Mostrar inativos"; **Novo parceiro** / **Editar** abrem o diálogo (nome, tipo, comissão declarada em %,
  contato, telefone, e-mail, observação) com o aviso de que a tela não paga ninguém (o repasse de um evento é o
  BV); **Desativar** / **Reativar** sem apagar (as fichas ligadas mantêm o nome).

#### `/clientes/avaliacoes` — Satisfação das Clientes *(refeita na feature 197)*
- **Acesso**: `COMERCIAL`, `FINANCEIRO`, `SUPERADMIN` (`_require_vendas()`).
- **Objetivo**: painel de satisfação — onde se mede a qualidade percebida do serviço. A origem do
  dado é o link público `/avaliar/<token>`, gerado sob demanda a partir do evento (token aleatório
  de 43 chars, nunca o id sequencial).
- **UX**:
  - **3 cards de KPI** (calculados no servidor, sempre sobre o recorte filtrado): **Nota Média
    Geral** (`4.1 / 5.0` + estrelas), **Total de Avaliações** (com "N clientes avaliadas") e
    **Índice de Excelência** (% de notas 5).
  - **Distribuição por nota** — barras de 5 a 1 estrela com a contagem.
  - **Filtros**: busca textual (nome da cliente **ou** título do evento, sem acento), faixa de
    nota (Todas · 5 · 4 · **3 ou menos (atenção)**), ordenação (Mais recentes · Maior nota · Menor
    nota), período e tag. Busca, faixa de nota e ordenação rodam **no cliente** (a faixa "3 ou
    menos" não cabe no parâmetro `score` do servidor, que só aceita nota exata); **período e tag
    vão ao servidor**. Contador "X de Y avaliação(ões)" e "Limpar filtros".
  - **Grade de cards** (1 coluna no mobile → 2 → 3): estrelas somente-leitura (`StarRating` de
    `@manto/ui`) + badge da nota, **nome da cliente em destaque**, título do evento com **link para
    `/events/:id`** e a data do evento, **comentário** em `blockquote` e as tags marcadas.
  - **Empty state** com ícone, distinguindo "nenhuma avaliação ainda" de "os filtros não acharam
    nada".
- **Vínculos**: cada card leva ao evento (`/events/:id`); a tela é acessada por `/clientes`.
- **API**: `GET /api/clientes/avaliacoes?period=&from=&to=&score=&tag=&client_id=`.

#### `/financeiro/comissoes` — Comissões *(reestruturada na feature 187)*
- **Acesso**: `COMERCIAL`, `FINANCEIRO`, `SUPERADMIN` ou responsável EducaManto.
- **Duas personalidades, decididas no servidor** (`can_manage`):
  - **Vendedor comum** → título **"Minhas Comissões"**, só as próprias linhas, **nenhum** controle
    de pagamento. O responsável EducaManto sem papel Financeiro cai aqui.
  - **Financeiro/Superadmin** → título **"Comissões"**, seletor de vendedor, ações de liquidação.
- **UX**:
  - Seletor de **mês** (`AAAA-MM`) com fallback tolerante para o mês corrente.
  - **4 cards de KPI**: Total do mês (pago + no banco + a pagar) · Pago · **No banco** (feature 306)
    · A pagar (`MetricBadge`), somados da mesma fonte que
    alimenta os botões "Pagar Mês" — batem centavo a centavo.
  - **Duas abas** (`Tabs`): **Resumo por Vendedor** (linha por vendedor com contagem de vendas,
    total, pendente e status do mês; `AccordionRow` expande os eventos que compõem o total) e
    **Detalhamento de Vendas** (uma linha por comissão, com filtros por vendedor/evento/status — o status ganhou "No banco"
    na 306).
  - **"Pagar Mês"** abre `Dialog` de confirmação com o valor exato **somado no servidor**; após
    confirmar, KPIs, status do vendedor e detalhamento atualizam **sem F5** (TanStack Query).
    Vendedor sem nada `a_pagar` → ação desabilitada.
  - **"Exportar Relatório (CSV)"** do resumo do mês (mês vazio → só o cabeçalho).
  - **Feature 306**: as três tabelas ganham **Tipo** (Comissão; Ajuste, a linha ligada a uma paga
    que acerta a diferença de um cancelamento, de uma correção ou de uma troca de vendedor, com o
    motivo no `title`; ou Estorno, o órfão da exclusão) e **Ciclo** (MM/AAAA, o repasse em que a
    linha entra); o evento cancelado leva o selo "cancelado"; o "No banco" entra no mês (antes
    ficava de fora e a tela não fechava com a Planilha); a contagem de vendas do resumo não conta
    ajuste; as datas saem da própria string (o `new Date` mostrava o dia anterior no fuso de
    Brasília). O "ver em comissões" do evento cancelado chega com `?mes=&vendedor=&evento=`.
  - **Feature 338**: a linha da comissão do vendedor EducaManto aparece no Tipo como **"Comissão do
    vendedor (EducaManto)"** (o ajuste dela, "Ajuste — vendedor (EducaManto)"), nesta tela e no "Ver
    linhas" do item de comissão da Planilha de Pagamentos; a contagem de vendas do resumo conta
    eventos distintos (o EducaManto em que a pessoa é responsável e vendedora conta uma vez).
  - **Estornos** — desde a 306, só o **órfão**: o que a exclusão de um evento já pago (ou no banco)
    deixa, negativo, sem evento e ligado à paga, nascido no primeiro repasse aberto do vendedor.
    Aparece no mês do ciclo dele e, até ser resolvido, também no **mês corrente**, e é liquidado
    **junto** com as comissões do vendedor — nunca isoladamente. O ajuste de um cancelamento não é
    estorno: continua ligado ao evento e aparece só no ciclo dele.
- **API**: `GET /api/financeiro/comissoes` · `POST /api/financeiro/comissoes/pagar-mes`.

#### `/formularios` — Respostas e Editor de Formulários
- **Acesso**: `_require_vendas()` (COMERCIAL/FINANCEIRO/SUPERADMIN) para as respostas; **editor de
  campos** só `SUPERADMIN`.
- **Deep-link (feature 266)**: aceita `?resposta=<id>` e abre o diálogo de detalhe daquela resposta
  direto — é o destino dos links do detalhe do evento (aba Comercial) e da ficha da cliente.
  A URL é a fonte de verdade de qual resposta está aberta: abrir empilha no histórico (o **voltar
  fecha o diálogo**) e fechar limpa o parâmetro, inclusive depois de excluir — senão um F5
  reabriria o diálogo num id morto. Id não-inteiro é ignorado sem disparar requisição
  (`/respostas/NaN` devolveria 404 HTML e estouraria o `JSON.parse` do `apiFetch`).
- **Gerenciador de links públicos** (topo): dois cards — **Pré-Contrato (comum)** ("Festas e
  eventos de pessoa física") e **Contrato Corporativo** ("Empresas / pessoa jurídica") — cada um
  com a URL pública em campo somente-leitura (`{origin}/catalogo/f/pre-contrato` e
  `/catalogo/f/corporativo`, servidas por `apps/public` sob `/catalogo/*`), **"Copiar link"** com
  confirmação inline "✓ Copiado" (+ `aria-live`), **"Abrir"** em nova aba e, só para SUPERADMIN,
  **"✎ Editar campos deste formulário"**.
- **Cartões por destino (feature 298; eram os de situação da 220)**: **Todas · Sem destino (desde
  DD/MM) (vermelho quando > 0) · Com evento · Encerrados · Histórico (antes de DD/MM)** — as
  partições somam "Todas", "Sem destino" bate com a Home e o DD/MM vem de `counts.corte`. Clicar
  filtra no servidor (`?filtro=`) e limpa a busca; filtro com mais de 200 respostas mostra "use a
  busca" (`truncado`).
- **Tabela densa de respostas** (colunas): **Contratante** (nome + telefone), **Formulário**
  (badge), **Data do evento** (`event_date`), **Recebida em** (`created_at` com **data e hora**,
  `DD/MM/AAAA HH:mm`), **Situação** (badges — verde "Cliente: `<nome>`" / âmbar "Sem cliente";
  verde "Evento vinculado · auto|manual" / âmbar "Sem evento" / **vermelho "⚠ Sem evento — festa
  dd/mm/aaaa"** quando a festa é futura e o formulário está sem destino, com a linha inteira em
  `bg-red-50`; neutro "Encerrado · `<motivo>`" e "Histórico" — feature 298, que tirou o "Revisar
  vínculo") e **Ver**. "Recebida em" sai na hora certa desde a 298 (`created_at` com `+00:00`).
  Rola dentro do próprio contêiner no mobile.
- **Filtros**: busca persistente por nome do contratante ou telefone (usa `…/respostas/search`
  a partir de 2 caracteres) combinada com abas **Todos / Pré-contrato / Corporativo**.
- **Detalhe (`Dialog`)**: todos os campos preenchidos agrupados por seção; associar a cliente
  existente (busca), associar ao cliente sugerido por telefone, **criar cliente a partir da
  resposta** (`POST …/associar` sem `client_id` — reaproveita por telefone e ainda preenche
  CPF/CNPJ/endereço), desassociar; vincular/desvincular evento por data, **"Criar evento com os
  dados desta resposta"** (`/events/new?form_response_id=<id>`; só para quem cria evento, pela
  flag `pode_criar_evento` — o FINANCEIRO não vê) e excluir (SUPERADMIN, com
  confirmação inline). **Feature 298**: seção **Destino** — encerrado mostra motivo, frase, quem e
  quando e **Reabrir**; sem destino oferece **Encerrar…**; histórico explica que não precisa de
  destino (as ações obedecem às `flags` do servidor). A seção Evento mostra a mesma sugestão da
  Home e, com evento ligado, a divergência de cliente com "Usar a cliente do evento neste
  formulário"; vínculo recusado (409) aparece com a frase do servidor.
- **Editor de campos (`Dialog`, SUPERADMIN)**: abas comum/corporativo, campos agrupados por seção
  com marca de obrigatório e etiqueta "sistema"; criar, editar, reordenar (↑/↓) e excluir. Na
  edição, **seção e tipo ficam travados** (imutáveis no backend); `options` de campos de seleção
  aparece como textarea (uma opção por linha) e o PATCH envia o **payload completo** —
  `update_field` substitui `help_text`/`placeholder`/`required`, então omitir apagaria.
- **Vínculos**: `FormResponse` → `Client` e `CalendarEvent`; a resposta pode ser puxada no Bloco 1
  de Novo Evento (`FormResponsePicker`) ou já chegar pré-preenchida lá via
  `?form_response_id=` (desde a 298, tudo o que a cliente escreveu, com selos e alertas).

#### `/admin/catalogo` — Gerenciador de Catálogo *(features 185 e 186)*
- **Acesso**: **`SUPERADMIN`** (`_require_superadmin()`).
- **UX**:
  - **Alternador de visualização Cards ⇄ Árvore ⇄ Personagens**, persistido em `localStorage`
    (`manto_admin_catalogo_view`); trocar o modo limpa a seleção.
  - **Voltar sem perder o lugar** (feature 320): busca, categoria, situação e modo de visão no
    endereço (`?q=&categoria=<id>&situacao=ativo|inativo&visao=cards|arvore|personagens`; sem `visao`,
    vale o `localStorage`); abrir um produto (nome do card, linha da árvore ou "Editar" do menu — que
    deixou de recarregar o app) e voltar, ou salvar a edição, devolve a lista igual e na mesma rolagem.
  - **Cards** (`CatalogCardGrid`): grade de Temas com capa, status e **kebab menu** (`KebabMenu`)
    de ações por card.
  - **Árvore** (`CatalogTreeView`): Tema expansível com os Personagens filhos recuados e guia de
    hierarquia; por linha de Personagem — selecionar, ativar/inativar, excluir e
    **"+ Vincular Ficha"** (associação rápida).
  - **Seleção múltipla + barra flutuante de ações em massa** (`CatalogBulkActionBar`): aparece com
    1+ selecionados e some ao zerar. Ações: **Mover para…** (só para Personagens — um Tema não tem
    pai neste modelo), **Inativar**, **Excluir** (com confirmação em `Modal`).
  - **Personagens** (`CatalogPersonagensView`, feature 235): as outras duas visões olham pelo
    produto e pela hierarquia e repetem o mesmo personagem uma vez por tema; esta olha **pelo
    personagem** — uma linha por identidade. Por linha: foto, nome, ficha vinculada (ou o selo
    vermelho de pendência), chips dos temas em que aparece (`×N` quando o tema tem mais de uma
    aparição), quantidade de figurinos iguais, manutenção aberta e **"Usar em outro tema"**.
    - **A identidade é a ficha de figurino**, não o nome — é ela que diz que o Gatuno da Gabby e o
      da Gabby Humanizada são o mesmo. **Personagem sem ficha não pode ser reaproveitado** (não há
      o que afirme a igualdade), e é isso que o selo vermelho comunica.
    - **Termômetro clicável** no topo: personagens · aparições · com ficha · sem ficha · em mais de
      um tema · **fichas do acervo ainda fora do catálogo** (588 de 616 hoje). Os contadores de
      "sem ficha" e "em mais de um tema" filtram a lista.
    - Alerta de logística quando um tema pede mais aparições simultâneas do que existem figurinos
      (ex.: "Astronauta ×2" com 1 figurino).
    - Neste modo a busca é **client-side** e os filtros de categoria/status somem: a lista de temas
      precisa vir inteira, porque é dela que sai o destino do "usar em outro tema".
  - Indicador **"Sem ficha vinculada"** nos Personagens pendentes.
  - Filtros: busca, categoria e status (todos/ativos/inativos).
  - **Feature 300 — a tela abre sem esperar.** Nada mudou no que se vê; mudou o que se pede. As
    miniaturas (capa de 64px, capa de 40px e rosto de 32px) passaram a pedir a variante de 128px
    em vez do arquivo original — eram 458 originais, 95,4 MB, baixados de uma vez ao abrir — e o
    que está fora da tela só é pedido ao rolar. **As duas buscas que consultam o servidor** — a da
    própria listagem e a do painel de personagens — esperam 300 ms antes de consultar, e a lista
    deixa de piscar esqueleto a cada letra; a busca da visão Personagens é client-side e segue
    instantânea. A ordem dos nomes de categoria **não muda** — é a mesma de sempre, agora fixada
    por `id` em vez de depender do plano de consulta do banco. Enquanto a busca ou o filtro ainda
    não responderam, a grade fica esmaecida com "Atualizando…" em vez de dizer "nenhum produto".
- **API**: `GET /api/admin/catalogo` (+ `/tags`, `/personagens`, **`/categorias`** — feature 300,
  só as categorias para o seletor do formulário de edição) ·
  `POST /api/admin/catalogo/<id>/personagens/reaproveitar` ·
  `POST /api/admin/catalogo/personagens/mover-em-massa` ·
  `PATCH|DELETE /api/admin/catalogo/personagens/<id>` ·
  `POST /api/admin/catalogo/<id>/toggle-ativo`.

#### `/admin/catalogo/conferencia` e `/admin/catalogo/conferencia/:itemId` — Conferência de personagens *(feature 360)*
- **Acesso**: `SUPERADMIN` (gate de servidor em todas as rotas `…/conferencia*`). Entrada: botão "Conferir
  personagens" no cabeçalho de `/admin/catalogo`.
- **Objetivo**: conferir o que a leitura das fotos propôs para cada item sem elenco e sem ficha (tipo do item,
  personagens, recorte e ficha de cada um). Só registra decisões: nada muda no catálogo nem na vitrine.
- **Fila** (`CatalogoConferenciaPage`): progresso "N de M conferidos" (itens sem leitura contados à parte),
  "Continuar conferência" (abre o primeiro a conferir do recorte), filtros por tipo (com conferidos/total) e
  situação, busca sem acento. Filtro e busca no endereço (`?tipo=&situacao=&q=`), `useRestaurarRolagem`. A fila vem
  inteira, sem paginação, calculada no servidor contra o catálogo de agora. "Carregar leitura" aparece enquanto
  houver item do arquivo da leitura ainda não carregado.
- **Item** (`CatalogoConferenciaItemPage`): fotos da galeria (abrem no visualizador), o que a leitura propôs, tipo
  do item (4 botões; mudar não apaga o elenco), ficha do item quando avulso, observação e o elenco proposto. Cada
  cartão (`PersonagemPropostoCard`): recorte mostrado por geometria sobre a foto original (`RecortePersonagem`),
  nome editável com "A leitura propôs: …", `FigurinoPicker` com "Ficha sugerida … · Usar a sugerida", Criar × Não
  criar, "Criar sem foto" e observação. "Acrescentar personagem" para o que a leitura não viu (só o acrescentado
  se exclui, com confirmação).
- **Salvar**: cada controle grava na hora, com "Salvando…"/"Salvo." no cartão; nome e observação gravam ao sair do
  campo; erro fica no campo sem apagar o digitado; 409 e 404 relêem o item.
- **Rodapé fixo**: "Conferir e ir para o próximo" (troca de item com `replace`: "voltar" cai sempre na fila). Item
  conferido mostra quem e quando, "Reabrir" e "Próximo a conferir". O próximo respeita `tipo` e `q` da fila.
- **Estados**: "Sem leitura" (item pendente que nunca foi lido), "saiu da fila" (ganhou elenco ou ficha no
  catálogo) e conferido (controles só para consulta).
- **Gerenciador `/admin/catalogo`** *(feature 365)*: quatro visões — Cards, Árvore, Personagens e **Licença**. Cards em páginas de 60, com "N produtos" e o termômetro de fichas do recorte inteiro; filtros de licença, anúncio e "Só com sugestão" ao lado de categoria e situação; cada card mostra a licença e o menu dele marca a origem e libera ou tira do anúncio; a barra de seleção ganhou "Marcar autoral" e "Marcar licenciado". Personagens: aviso "N personagens estão com a foto perdida" com "Recuperar fotos" (some quando zera), contador "sem foto" que filtra, e a lista entra de 80 em 80 ("Mostrar mais").
- **Gravar no catálogo** *(feature 364)*: bloco na fila, só quando há item conferido ainda não gravado. Mostra quantos itens, personagens e fichas vão entrar; "Gravar no catálogo" pede confirmação, mostra "Gravando… N de M itens" e fecha com "Gravação concluída: …" e a lista de falhas, se houver. Item gravado sai da fila.
- **Celular**: nasce a 390 px, sem rolagem lateral; ações com 44 px ou mais (o `FigurinoPicker` compartilhado tem
  36 px — dívida 246).
- **API**: `docs/01` §3.10; contrato em `specs/360-conferencia-de-personagens/contracts/conferencia-api.md`.

#### `/admin/catalogo/novo` e `/admin/catalogo/:id/editar` — Tema do Catálogo
- **UX**: nome, slug, descrição HTML curta, categorias, `is_active`, **URL de vídeo**
  (Drive/MP4/Vimeo — URL não reconhecida é recusada com erro **no campo**), **tags como
  `ChipInput`** (Enter ou vírgula vira chip removível, com autocomplete das tags já usadas no
  catálogo — `GET /api/admin/catalogo/tags`).
- **Galeria de fotos** (`CatalogPhotoManager`, refeita na 234): **uma grade só** para fotos
  salvas e recém-escolhidas (estas com selo "nova"). **A primeira foto é a capa** — não existe
  mais campo de capa separado; "★" é atalho de "mover para a 1ª posição". Reordena **arrastando
  por ponteiro** (mouse e toque, as vizinhas se reorganizam ao vivo) ou pelos botões ‹ › de cada
  foto; remoção fica pendente até salvar, com desfazer. Arrastar arquivos do desktop para a grade
  adiciona fotos. Selo "alterações não salvas" enquanto houver ordem/remoção pendente.
- **Arrastar uma foto já salva até um Personagem** faz ele adotá-la como foto — o hit-test é por
  atributo (`data-catalog-character-drop`), e a mutação mora na página, não no painel.
- **Painel de Personagens** (`AdminCatalogCharacterPanel`): adicionar/editar/remover Personagem
  filho com nome, foto, URL de vídeo, ordem, ativo e **dropdown de busca da Ficha de Figurino**
  (`figurino_sheet_id`).
  - **"Reaproveitar personagem que já existe"** vem ANTES de "Novo personagem" (feature 235): busca
    nas 616 fichas do acervo (`FigurinoSheetPicker`) e traz o personagem com o nome e a foto que ele
    já tem em outro tema. É o caminho certo para "Gatuno também está na Gabby Humanizada" —
    recadastrar quebraria a conta de em quantos temas ele é usado.
- **Vínculos**: Tema → Personagens → Ficha de Figurino → Elenco de Evento.

---

#### `/pix` — PIX recebidos *(feature 318)*
- **Acesso**: `COMERCIAL`, `FINANCEIRO`, `SUPERADMIN` (item "PIX recebidos" no menu Comercial — a seção
  Financeiro não aparece para a Comercial).
- **Objetivo**: o PIX que cai no Inter (MEI e Prime) é lido do aviso do banco e liga sozinho à venda quando é
  óbvio; quando há dúvida, espera aqui o "É esta?" de um clique.
- **Faixa de saúde** no topo: leitura desligada, parada há mais de 1 hora ou com erro de acesso à caixa vira
  alerta vermelho; abaixo, lidos/não entendidos/contas vistas nos últimos 7 dias.
- **Abas**: "Para conferir (N)" — cartões com valor, pagador, conta, data e hora (selo vermelho quando o e-mail não
  é autenticado pelo Inter) e até 3 vendas sugeridas com selos do motivo ("valor = saldo", "valor = sinal",
  "nome bate", "já pagou antes", "comprovante já anexado"); botões "É esta", "Não é esta" (confirmação),
  "Outra venda…" (combobox da busca da agenda) e "Não é de venda". Com comprovante já anexado do mesmo valor:
  "É o comprovante já anexado" / "É outro pagamento". Repasse da InfinitePay (só Financeiro/Superadmin): grupos de
  1–3 vendas no cartão com cobrado e taxa, "É esta"/"São estas". "Ligados (30 dias)" — selo automático/confirmado
  e "Desfazer" (Financeiro/Superadmin).
- **Aba "Sem comprovante (N)"** (decisão do dono, 23/10): cada PIX que já entrou como recebido e espera o PDF do banco, com "Incluir comprovante" (Comercial, Financeiro, Superadmin); o sino avisa o Financeiro e leva a esta aba (`/pix?aba=sem_comprovante`); na Home, linha "📎 N PIX sem comprovante — incluir o PDF do banco".
- **Recebido por conta** (Financeiro/Superadmin): tabela conta × últimos 6 meses (mês de SP).
- **Configuração da leitura** (Superadmin): ligar/desligar, número de cada conta, pagadores próprios.
- **Home**: linha amarela "💸 N PIX para conferir — é de qual venda?" com "Conferir" (some com zero).
- **Página do evento → Comercial → Comprovantes de pagamento**: o pagamento de PIX mostra "PIX · conta · data hora ·
  de NOME" + selo; sem arquivo, "Anexar comprovante" põe o arquivo no mesmo pagamento; o campo opcional "Conta que
  recebeu"; comprovante do mesmo valor de um PIX que já entrou abre "Esse comprovante é do PIX que já entrou?"
  (Cancelar / Não, é outro pagamento / Sim, anexar). Na edição do evento, o anexo pendente nesse caso mostra "Esse
  valor já entrou por PIX — anexe pela página do evento".
- **Feature 397 — ISS retido no mesmo bloco** (`components/EventDetail/FinanceiroSection.tsx`):
  - Ao inserir: dois campos com rótulo visível, **Valor recebido** e **ISS retido (opcional)**, o arquivo, a
    conta e "Inserir comprovante". Embaixo, a ajuda "ISS retido: só quando a cliente pagou a nota já sem o
    imposto (shopping, em geral). Use o valor de ISS retido que aparece na nota."; com os dois valores
    digitados ela vira a soma: "Abate R$ 46.640,00 da venda: R$ 45.474,00 recebidos + R$ 1.166,00 de ISS
    retido.". Recusa do servidor (acima de 5% da venda, cortesia, sem valor, cancelado) aparece em vermelho
    e o que foi digitado fica.
  - Resumo: "Recebido R$ X + ISS retido R$ Y de R$ Z" (com "— falta R$ W" enquanto houver saldo) e a linha
    "ISS retido: imposto que a cliente recolhe por nós. Abate do que falta, sem contar como recebido.". Sem
    retenção, o texto de sempre.
  - Cada comprovante com retenção mostra "+ ISS retido R$ Y" embaixo do valor.
  - "Editar" (só Superadmin) abre **Valor recebido** e **ISS retido** lado a lado; zerar o campo retira a
    retenção.
  - "Sim, anexar" (o comprovante de um PIX que já entrou) leva junto o ISS retido digitado.
  - **Home → Cobranças**: a linha diz "Recebido R$ X + ISS retido R$ Y de R$ Z — falta R$ W"; venda coberta
    por recebido + ISS retido some da lista.

#### `/funil` — Funil *(feature 335)*
- **Acesso**: `COMERCIAL`, `SUPERADMIN` (papel real); o item "Funil" fica no menu Comercial, depois das Conversas,
  e só aparece com as Conversas ligadas.
- **Objetivo**: até onde chegou cada conversa nova do período — Chegou, Orçamento enviado, Formulário, Evento
  fechado, Pagou, Avaliou —, derivado dos fatos (sem cartão para arrastar).
- **UX**: período (Mês atual, Mês passado, Últimos 30 dias, Últimos 90 dias, Personalizado), canal e campanha (com
  a contagem de cada uma). As etapas são barras tocáveis com o número, a porcentagem sobre "Chegou" e a passagem
  da anterior; tocar abre **Pararam em: …** (nome, canal, vendedor, quando chegou, campanha e **Abrir conversa**;
  até 200). A tabela **Por vendedor / campanha / canal** repete as etapas, com a conversão até o evento. Sem
  conversa no período: "Nenhuma conversa nova neste período…". No celular a barra ocupa uma linha inteira (o
  trilho é igual em todas as etapas) e a tabela rola dentro do bloco.
- **Feature 351**: a divisão ganha **Frente, Anúncio, Peça e Conceito** (pelo primeiro anúncio da conversa; grupos
  "Sem anúncio", "Sem frente", "Sem peça", "Sem conceito" no fim). Os sete botões quebram linha no celular. Aqui não
  há dinheiro: o custo de cada grupo fica no Desempenho (Marketing).
- **API**: `GET /api/conversas/funil` e `GET /api/conversas/funil/parados`.
- **Feature 349**: três cartões sob as etapas — **1ª resposta (mediana)** ("52% em até 15 min · 5 sem resposta" e
  "6 respondidas pelo celular, sem autor"), **Qualificadas** (% das que chegaram) e **Perdidas** (por motivo; sem
  perda, "Nenhuma perda registrada no período."). A tabela ganha Qualificadas, Perdidas, 1ª resposta e Até 15 min. Em
  **Pararam em**, cada conversa mostra o selo "Perdida: <motivo>" ou "Qualificada", "1ª resposta em 12 min" (ou "(sem
  autor)", ou "Sem resposta") e **Lembrar amanhã** (vira "Lembrete amanhã às 09:00"); a perdida não tem o botão.
- **API**: `GET /api/conversas/funil` e `GET /api/conversas/funil/parados`; o lembrete é `POST /api/conversas/<id>/lembrete`.

#### `/conversas` — Conversas (WhatsApp e Instagram) *(features 325, 328, 330 e 332)*
- **Acesso**: `COMERCIAL`, `SUPERADMIN`. O item "Conversas" no menu Comercial só existe com o papel **real** e o
  módulo configurado (`conversas_ligadas` de `/api/auth/me`); o "Ver como" não abre a caixa. Sem as chaves
  `WHATSAPP_*`, a tela diz "O WhatsApp ainda não foi configurado. Peça ao Superadmin para preencher as chaves no
  Render." (desligado em produção até o dono configurar — `docs/05` 178).
- **Objetivo**: ler e responder o WhatsApp da Manto dentro da Plataforma (Fase 1 do `docs/specs/PLANO_CRM_PROPRIO.md`). Por
  enquanto só com o número de teste da Meta; o número principal continua no Kommo e no app do celular.
- **Layout**: no computador, a lista (360 px) e a conversa lado a lado; no celular (até 767 px), uma de cada vez, com
  a seta de voltar. `?c=<id>` e `?busca=` ficam no endereço (feature 320).
- **Lista**: busca por nome ou telefone, da última mensagem para trás; cada linha tem inicial, nome (ficha › perfil
  do WhatsApp › telefone), horário (hoje = hora; outro dia = dd/mm), trecho da última mensagem e a contagem de **não
  lidas da equipe**, que zera quando qualquer pessoa abre. Atualiza sozinha a cada 5 s (aba visível). Vazia:
  "Nenhuma conversa encontrada.".
- **Conversa aberta**: cabeçalho com nome, telefone, "janela de 24 h fechada" quando for o caso e "Ver ficha" (se
  ligada a um cliente). As mensagens vêm separadas por dia ("Hoje", "Ontem", data), com "Carregar anteriores". Balão à
  esquerda para a cliente e à direita para a equipe, com autor, horário e situação da enviada (relógio, um tique, dois
  tiques, dois tiques azuis; "Não entregue: motivo" em vermelho). O eco do app do celular aparece como "Enviada pelo
  celular". A mídia aparece como foto (abre no visualizador), áudio e vídeo com player e documento com nome;
  enquanto baixa, "Arquivo sendo carregado…"; quando falhou ou passou de 25 MB, "Arquivo indisponível. Abra no
  celular.". Abrir a conversa marca como lida (e dá o tique azul para a cliente). Atualiza a cada 4 s.
- **Envio**: "Inserir arquivo" (clipe), campo "Mensagem" (Enter envia no computador, Shift+Enter quebra a linha; no
  celular, só o botão) e o botão Enviar ("Enviando…"). O texto só sai do campo quando a gravação é confirmada; em
  qualquer erro ele fica, com a mensagem em vermelho. Com a janela de 24 h fechada, a caixa vira o aviso e o botão
  "Enviar modelo".
- **Enviar modelo** (diálogo): modelos aprovados pela Meta num `Combobox`, um campo por variável (a primeira vem com o
  primeiro nome do contato) e a prévia do texto final.
- **Equipe na caixa** (feature 328):
  - **Lista**: filtro "Todas" · "Minhas" · "Sem responsável" (`?filtro=` no endereço) e, em cada linha, o responsável
    (ou "Sem responsável") e, com a cliente esperando, "Esperando há N min" (ou "há N h"), em vermelho a partir de 15
    min, recontado a cada minuto. Vazias: "Nenhuma conversa com você." / "Nenhuma conversa sem responsável.".
  - **Responsável** (faixa sob o cabeçalho): "Sem responsável", "Você atende esta conversa" ou "Responsável: Ana"
    ("(sem acesso)" quando a pessoa perdeu o papel); botões "Assumir" (fila ou responsável sem acesso), "Transferir…"
    (diálogo com `Combobox` da equipe; quem recebe é avisada no sino) e "Devolver à fila". Quem perde a corrida do
    "Assumir" vê "Esta conversa já foi assumida por …". No celular, o nome ganha linha própria e os botões têm 44 px.
  - **Nota interna**: a caixa alterna "Mensagem | Nota interna". A nota ("Nota interna (só a equipe vê)", "Gravar
    nota") vale com a janela fechada e aparece na linha do tempo, centralizada, em dourado: "Nota interna · Ana · 14:32".
  - **Respostas rápidas**: o botão de raio ou "/" no começo do campo abre a lista (busca por título ou atalho, ↑ ↓
    Enter Esc); escolher **coloca o texto no campo**, com `{nome}` trocado pelo primeiro nome do contato (sem nome,
    "Olá, {nome}!" vira "Olá!"). "Gerenciar respostas rápidas" abre o diálogo de criar, editar e excluir ("Excluir
    esta resposta?"), com a recusa do servidor no campo.
  - **Gravar áudio**: com o campo vazio, o botão Enviar vira o microfone. Gravando: ponto vermelho, tempo correndo,
    "Cancelar" e Enviar; para sozinha em 5 minutos. Sem permissão: "Não foi possível usar o microfone. Libere o acesso
    nas configurações do navegador.". Se o envio falhar, o áudio fica anexado para tentar de novo.
- **A venda na conversa** (feature 349):
  - **Lista**: os recortes **Esperando · Orçamento parado · Anúncio** (chips de 44 px numa linha só em 390 px; o nome
    inteiro no `aria-label`; `?recorte=` e, no orçamento parado, "Sem retorno há 2 dias · 5 dias · 9 dias", `?dias=`),
    combináveis com Todas/Minhas/Sem responsável e o canal. Em cada linha, os selos **Anúncio**, a etapa (Orçamento
    enviado, Formulário, Evento fechado, Pagou, Avaliou — "Chegou" não ganha selo), **Qualificada**, **Perdida:
    <motivo>** e o sininho do lembrete. Vazias por recorte: "Nenhuma conversa esperando resposta.", "Nenhum orçamento
    parado há N dias ou mais.", "Nenhuma conversa de anúncio encontrada.".
  - **Faixa da venda** (sob o responsável): a etapa, "Anúncio", o selo de qualificação ("Qualificada · 3 pts", toque
    abre **Qualificação** com os sinais e "Qualificada" / "Não qualificada" / "Usar a regra") ou "Perdida: <motivo>",
    **Criar evento** e o menu ⋮ (44 px) com "Lembrar amanhã"/"Cancelar lembrete", "Qualificação…" e "Marcar como
    perdida"/"Reabrir conversa". Linha de baixo: a frase da perda, "1ª resposta em 12 min, por Ana" (ou "pelo celular
    (sem autor)", "por outro app (sem autor)", "Sem resposta ainda"), "Orçamento sem retorno há 6 dias" e "Lembrete
    amanhã às 09:00". Falha ao carregar: "Não foi possível carregar a venda. Tente novamente." — a conversa continua.
  - **Marcar como perdida** (diálogo): "Motivo" (a lista vem do servidor) e "Em uma frase" (opcional; obrigatória no
    "Outro", com o erro no campo).
  - **Criar evento**: sem ficha abre "Ligar à ficha"; com ficha vai a `/events/new?conversa=<id>&orcamento_id=<último
    enviado>`.
  - **Enviar orçamento** ganhou **Fazer orçamento** (abre a calculadora com o nome e a conversa); a volta
    (`?orcamento=<id>`) abre o envio com o orçamento recém-salvo escolhido e sai do endereço.
- **Instagram Direct** (feature 330):
  - **Lista**: ícone do canal ao lado do nome (balão verde no WhatsApp, marca do Instagram); "@usuário" no lugar
    do telefone; com os dois canais ligados, o filtro "Todos · WhatsApp · Instagram" (`?canal=`). Sem nome de
    perfil, "Contato do Instagram".
  - **Conversa**: ícone e "@usuário" no cabeçalho, com " · fora das 24 h" ou " · janela de 7 dias fechada".
    Mensagens da equipe pelo app do Instagram ou pelo Kommo aparecem como "Enviada por outro app"; o que a cliente
    apagou, "Mensagem apagada pela cliente.".
  - **Envio**:
    - de 24 h a 7 dias, a faixa dourada "Fora das 24 horas: a resposta vai como resposta da equipe, até 7 dias
      depois da última mensagem da cliente.";
    - depois de 7 dias, só o aviso "Passaram 7 dias…", sem campo;
    - sem "Enviar modelo";
    - o clipe aceita só foto, vídeo, áudio e PDF, e o texto vai até 1.000 caracteres;
    - arquivo com texto sai em duas mensagens (o arquivo primeiro).
- **Avisos no celular** (feature 332): o botão do celular ao lado da busca (44 px; ícone `Smartphone`, diferente do
  sino das notificações, na cor de destaque quando este aparelho está ativado) abre o diálogo "Avisos no celular", com o que toca (mensagem da
  cliente, espera de 15 min, transferência) e a situação deste aparelho:
  - "Os avisos estão desativados neste aparelho." + **Ativar avisos** (pede a permissão do navegador);
  - "Os avisos estão ativados neste aparelho." + **Desativar avisos**;
  - "O navegador bloqueou os avisos. Libere nas configurações do navegador e tente novamente." (o pedido não
    reaparece sozinho; é o que o Browser pane mostra);
  - "No iPhone, adicione a Plataforma à Tela de Início (Compartilhar → Adicionar à Tela de Início) e abra por lá
    para ativar.";
  - "Este navegador não recebe avisos." e, sem as chaves no servidor, "Os avisos no celular ainda não foram
    configurados." (sem botão).
  Tocar no aviso abre a conversa (`/conversas?c={id}`). Ao abrir a tela com o aparelho já ativado, ele passa a ser
  de quem está logado (outra pessoa pode ter usado o mesmo navegador), e "ativado" só aparece com o servidor
  confirmando. **Sair** desativa os avisos deste aparelho (o aviso traz o nome e o trecho da cliente). Falha ao ler
  o estado: "Não foi possível carregar os avisos. Tente novamente."
- **De onde a cliente veio** (feature 334): sob o cabeçalho, a linha "Veio do anúncio “{título}” · {campanha}"
  (ou "Veio da publicação …"), com o anúncio mais recente da conversa. A campanha aparece depois que a Meta
  responde; o título abre o anúncio quando a Meta mandou o link. No celular a linha corta (o texto inteiro fica no
  `title`). Sem anúncio, nada aparece.
- **Orçamento, formulário e ficha pela conversa** (feature 333):
  - **Cabeçalho**: sem ficha, **Ligar à ficha**; com ficha, **Ver ficha** e o botão **Trocar ficha** (ícone),
    que abre o mesmo diálogo com **Remover vínculo**. O diálogo busca a ficha pelo nome ou telefone ou cria uma
    (nome e telefone, com o telefone da conversa no WhatsApp). Telefone de ficha existente: "Esta ficha já
    existia e foi ligada à conversa.".
  - **Aceite de novidades (feature 350)**: com ficha ligada, uma faixa logo abaixo do responsável — "Novidades:"
    com o selo **Autorizou** / **Sem aceite** e **Registrar aceite** / **Retirar aceite** (o diálogo da ficha, com
    a origem "Conversa" marcada e a referência da conversa). O "SAIR" da cliente retira sozinho. **Enviar
    modelo** de categoria Marketing para ficha sem aceite volta com "Esta cliente não autorizou receber novidades.
    Registre o aceite na ficha antes de enviar um modelo de marketing.".
  - **Caixa de mensagem**: **Enviar orçamento** e **Enviar formulário** ao lado de **Enviar modelo** (quebram
    em duas linhas no celular).
    - "Enviar orçamento": os orçamentos dos últimos 30 dias do time (até 50, com busca pela cliente ou pelo
      local) → a conferência (para quem, cliente, data, local, valores, a ficha).
      - Sem ficha: "Esta conversa ainda não tem ficha: ela é ligada à ficha deste telefone ou ganha uma nova.". No
        Instagram (ou com a ficha removida), a escolha é obrigatória.
      - Depois, **Enviar orçamento**: a mensagem pronta e, em seguida, o PDF. A conferência diz quando o orçamento já
        é de outra ficha (o envio fica registrado e ele continua com ela).
      - Parte recusada pela Meta: no lugar da confirmação, o aviso dourado ("O PDF não foi entregue (…). Use
        "Enviar só o PDF" para tentar novamente."); **Enviar só o PDF** manda só o arquivo, sem repetir a
        mensagem.
    - "Enviar formulário": Pré-contrato e Corporativo com o texto pronto ("Oi, Ana! Para reservarmos a
      data, preencha o formulário: <link>"); **Inserir na mensagem** põe o texto no campo, para conferir e
      enviar.
- **App instalável** (feature 332): a SPA interna tem `manifest.webmanifest` ("Plataforma Manto", nome curto
  "Manto", `standalone`, `start_url: /`, o ícone "M" da casa) e `theme-color` `#544596`. É o que permite
  "Adicionar à Tela de Início" e, no iPhone, receber os avisos.
- **Ambiente local**: faixa dourada "O envio pelo WhatsApp está travado neste ambiente…" (com o Instagram ligado,
  "O envio pelo WhatsApp e pelo Instagram está travado…") quando o banco é a cópia
  local; enviar responde com a mesma frase (409 `envio_travado`). Para conferir a tela: `.claude/launch.json` →
  `manto-backend-local-conversas-demo` + `verify_325.py --manter` (e `verify_328.py --manter` para responsáveis,
  esperas, notas e respostas rápidas).

### A.6 Financeiro

#### `/financeiro` — Painel Financeiro *(reconstruído na feature 189)*
- **Acesso**: `FINANCEIRO`, `SUPERADMIN` (403 no endpoint para os demais).
- **UX**: filtro de período em pílulas (`este_mes`, `30d`, `mes_anterior`, `custom` com intervalo
  de datas) e **layout em grid de duas colunas**:
  - **Coluna principal (2/3)** — 4 KPIs em cards (Ticket Médio, Custo Talento/Receita, Margem
    Bruta, Margem Operacional/EBITDA, com faixa de cor verde/âmbar/vermelho); **Termômetro de
    Break-even** (barra de progresso da cobertura do custo fixo `pessoal + comissões` + meta em
    BRL); **Alerta Fiscal — Fator R** (barra de progresso contra o `fator_r_threshold` + badge
    "🛡️ Protegido" / "⚠️ Em risco" e a alíquota estimada de cada faixa); **DRE Gerencial** em
    3 visões (Realizado · Projetado · Total) com **identação hierárquica** — deduções `(–)`
    recuadas, subtotais `=` em faixa destacada e margem em % ao lado de Lucro Bruto e EBITDA;
    e os cards A Receber (clientes) / A Pagar / Pago (talentos).
  - **Coluna analítica (1/3)** — Receita por Tipo de Evento (barras horizontais proporcionais),
    Top Vendedores ranqueados (receita + lucro gerado), Auditoria de Input (eventos com receita
    zerada sem marcação de permuta/cortesia, com link para o evento), Notas a Emitir,
    Tendência dos últimos 6 meses (mês · receita · custo de talento · lucro · margem · nº de
    eventos) e Recebimentos Previstos.
  - **Largura total** — tabela de Eventos no Período (data, evento, tipo, status, receita, custo,
    lucro, comissão, taxa).
- **Loja de Interações Virtuais** (feature 205): a receita da loja **continua na cascata da DRE** —
  Fator R, break-even e resultado líquido seguem exatos, porque é dinheiro que entrou. O que sai
  são os indicadores **de evento** (ticket médio e "A Receber de clientes"): dezenas de microvendas
  de 10 minutos ao lado de shows completos não distorcem só a média, mudam a leitura que a equipe
  faz do próprio desempenho. Na coluna analítica a loja aparece como **barra própria** em Receita
  por Tipo (identificada, nunca diluída dentro de SHOW) e num **card consolidado** com vendas,
  receita e ticket do canal, mais o botão "Incluir a loja nos indicadores de evento" — opt-in
  explícito, `?incluir_loja_virtual=1`. Venda virtual **nunca** gera comissão.
- **Cancelamentos** *(feature 306)*: o que a Manto reteve de um cancelado entra no **mês do
  cancelamento**, no Realizado e no Total (nunca no Projetado). Com cancelado no período — pela
  quantidade, nunca pelo valor —, a DRE mostra sob a Receita Bruta a linha informativa "↳ Retido
  de cancelamentos" ("N cancelamento(s), já na receita"), a linha dos impostos diz "+ imposto
  informado de N cancelamento(s)" (o do cancelado é o informado no ato), o BV do retido entra no
  custo e a comissão do retido nas comissões; a devolução não conta em Gastos Extras (já saiu do
  retido), como diz o rodapé. Na coluna analítica, o retido é barra própria em Receita por Tipo
  ("Retido de cancelamentos"), soma na receita do vendedor congelado em Top Vendedores ("inclui
  R$ X retidos") e na Tendência do mês do cancelamento; a nota a emitir de um cancelado leva o selo
  "cancelado · retido R$ X", e a parcela de um cancelado sai dos Recebimentos Previstos. O ticket
  médio segue pela venda dos eventos. A DRE antiga (Jinja, `/financeiro/`) tem a mesma linha e
  bate ao centavo. Acima de "Eventos no Período", o **card "Cancelamentos do período"** (feature 312, o mesmo do
  Dashboard Comercial, com os oito números) mostra os cancelados do mês, cada um com retido, devolvido e comissão;
  o retido do card é o da linha "Retido de cancelamentos".
- **Feature 397 — ISS retido na DRE**: com retenção no período, logo abaixo de "Impostos Provisionados"
  aparece a linha informativa "↳ ISS retido pelas clientes (já incluído nos impostos acima)" e o detalhe dos
  impostos ganha "; sem nota, o ISS retido". A Receita Bruta não muda. Sem retenção, a DRE é a de antes. O
  card "A Receber — Clientes" passa a dizer "venda − recebido − ISS retido".
- **API**: `GET /api/financeiro/dashboard?incluir_loja_virtual=`.
- **Vínculos**: cada linha de evento/auditoria/recebimento leva a `/events/<id>`; a linha de
  Gastos Recorrentes do DRE reflete os lançamentos de `/gastos/recorrentes`.

#### `/financeiro/pagamentos` — Planilha de Pagamentos *(paridade restaurada na feature 189; visualização e filtro por faixa na feature 194; celular, busca e janela de adiantamentos na 226)*
- **Acesso**: `FINANCEIRO`, `SUPERADMIN`.
- **Exportar para o Cora** *(correção 378)*: botão ao lado do "Exportar CSV" ("Exportar seleção para o Cora" com
  itens marcados). Baixa `pix-lote-cora-AAAA-MM-DD.csv`, montado no navegador com o que a tela carregou: a seleção
  menos os pagos, ou, sem seleção, os pendentes visíveis (busca e cartão-filtro valem); um Pix por chave. Abaixo
  da linha do mês, um resumo fica até ser fechado ou o mês mudar: "CSV do Cora baixado: N Pix · R$ X", o arquivo,
  "Envie no Pix em lote do Cora e, depois do envio, marque os itens como No banco." e a lista "N itens ficaram
  fora do arquivo:" (favorecido · tipo e data · valor · motivo). Sem nada a exportar ou acima de 100 Pix, o
  resumo sai em vermelho e nada baixa. Regra do lote: [financeiro](regras-de-negocio/financeiro.md).
- **Alterações depois do banco** *(feature 368)*: logo abaixo dos cartões-filtro, um bloco dourado
  "Alterações depois do banco · N pendentes" lista, em qualquer mês, o cachê alterado, a pessoa
  trocada ou tirada e a vaga excluída depois de a vaga ir ao banco ou ser paga. Cada linha mostra
  "Valor alterado: R$ 390,00 → R$ 890,00", personagem, pessoa, evento (link) e data, e "Estava no
  banco · alterado por X em dd/mm/aaaa hh:mm". O botão **"Conferido"** (44 px no celular) só aparece
  para o Superadmin e tira a linha. O bloco some quando não há pendência. O item de cachê da vaga
  ganha, sob o valor, a marca "Valor alterado depois do banco: era R$ X, agora R$ Y" ou "Pessoa
  trocada depois do banco: era Fulana, R$ X", nas duas caras.
- **Diferença de cachê** *(feature 383)*: quando o cachê de uma vaga No banco ou Paga sobe, o item de cachê
  continua com o valor que já saiu e nasce um item próprio, selo roxo "Diferença", "{personagem} · diferença
  de cachê", com o que falta e a dica "Cachê agora R$ X; já saiu R$ Y · Alterado por Fulana" (ou "Aprovada
  por"). Até a aprovação, no lugar do seletor de situação, fica o selo "Aguardando aprovação", sem caixa de
  seleção; o Superadmin vê embaixo o botão **"Aprovar"** (o Financeiro não). Um cartão-filtro roxo "Aguardando
  aprovação" aparece entre os cartões só quando há alguma; o valor dele não entra no total, no "N itens · R$ X"
  da busca nem no lote do Cora. Quando o cachê cai abaixo do que já saiu, o item de cachê e a linha do bloco
  "Alterações depois do banco" mostram, em vermelho, "Pago a mais: R$ X".
- **Gasto parcelado** *(feature 353)*: cada parcela é um item próprio (`expense_parcela`, selo "Gasto"), na data dela,
  com o valor dela e "{descrição} · Parcela N de M" na segunda linha; marca-se sozinha (seletor e lote) e entra nos
  atrasados pelo mês da data. O gasto parcelado não aparece inteiro. Marcar uma parcela recarrega também Gastos Extras.
- **Comissão paga à parte** *(hotfix 267c)*: por vendedor e ciclo, "Comissões MM/AAAA" traz só o que
  falta pagar, e "Comissões MM/AAAA — pago" o que já saiu. O item pago mostra "Pago" sem seletor; o
  Superadmin vê o seletor sem "No banco", e o "Não pago" pede o motivo ("só para pagamento marcado
  por engano"). A mensagem de recusa do servidor aparece embaixo do seletor.
- **Cancelamento** *(feature 306)*: o BV de um evento cancelado fica no mês do evento pelo que
  acompanha o retido (o pago, pelo valor pago; sem retido, some), com o recebedor e o PIX
  informados no ato; a devolução à cliente e a multa ao elenco entram como gasto no mês da data
  deles (a do cancelamento; a multa lançada depois, a do lançamento). O seletor manda o valor da
  tela (`valor_esperado`) no BV e no gasto: se o "Alterar devolução" ou o acompanhamento mudou o
  valor, o servidor recusa ("A devolução mudou para R$ X desde que a Planilha abriu…", 409
  `valor_mudou`; "Este BV não está a pagar: recarregue a Planilha.", 409 `bv_nao_esta_a_pagar`),
  e a frase aparece sob o seletor; o pago em lote não confere o valor. O item de comissão, aberto
  ou pago, ganha **"ver linhas (N)"** sob o valor, recolhido, nas duas caras (no cartão, com alvo
  de 44 px): tipo, evento (link), valor, ciclo e situação de cada linha — o ajuste do cancelado ao
  lado da comissão que ele acerta; valor negativo em vermelho. O item aberto que soma zero com
  linhas de valor (−100 de um ajuste e +100 de outra venda) não some mais.
- **UX**: itens de cachê, salário, gasto, BV, comissão e contas recorrentes em uma planilha
  única, na ordem de colunas clássica — **checkbox** (com "selecionar tudo") · **vencimento** ·
  **descrição detalhada** (badge do tipo + descrição do item, com botão de cópia) · **favorecido**
  em negrito · **valor** em BRL (com cópia do valor cru `1234,56`) · **chave PIX** com o tipo
  (CPF/CNPJ/E-mail/Telefone/Aleatória) e botão de cópia · **situação**. Os botões de cópia dão
  feedback "✓" temporário e anunciam por `aria-live`; **export CSV**. Trocar o mês limpa filtro,
  busca e seleção.
- **Duas apresentações do mesmo item** *(feature 226)*: a **tabela** só existe de `xl` (≥1280px)
  para cima — abaixo disso os itens viram **cartões** (1 coluna no telefone, 2 de `md` para cima),
  com o mesmo dado empilhado: tipo + vencimento + faixa · descrição (link do evento) · favorecido ·
  valor grande com cópia · chave PIX em linha própria (`break-all`) · seletor de situação de 44px ·
  botão de adiantamentos. O corte é em `xl` e não em `lg` porque a partir de `lg` a sidebar de
  256px deixa só 768px de conteúdo, e a tabela pede 1040px — era exatamente aí que a rolagem
  lateral escondia favorecido, PIX e situação. `PagamentoRow`/`PagamentoCard` leem faixa, cor e
  rótulo de `lib/pagamentos.ts` (fonte única), então nunca contam histórias diferentes.
- **Navegação de mês** *(feature 226)*: setas ‹ › ao lado do seletor de mês (o controle nativo de
  `input[type=month]` é o alvo mais difícil de acertar com o dedo). O título da lista mostra o mês
  por extenso — "Itens de agosto de 2026 (N)".
- **Busca** *(restaurada na feature 226; existia na planilha Jinja e não veio na migração para
  React)*: campo com lupa, botão de limpar e resumo vivo **"N itens · R$ X"** da seleção
  visível. Casa sem acento e sem caixa contra evento, favorecido, tipo, função/sublabel, data
  (`dd/mm/aaaa` e ISO), PIX, situação e valor — este **duas vezes**: formatado (`1.234,56`) e cru
  (`1234,56`, como se digita conferindo o extrato). Cada palavra é uma restrição que **se soma**
  (E), então "joao 1500" funciona; a versão Jinja casava a frase inteira e não achava nada. O
  índice é montado a partir do **dado** (uma vez por resposta da API), não do `textContent` das
  células como na versão Jinja — por isso a mesma busca vale para a tabela e para os cartões.
  Combina com o filtro de faixa (E).
- **Adiantamentos de salário em janela sobreposta** *(feature 226)*: o botão "✎ Adiantamentos" da
  linha/cartão abre um `Dialog` do `@manto/ui` com bruto · total adiantado · líquido a pagar, a
  lista do que já foi lançado (data, valor, link do comprovante, remover com confirmação em dois
  toques — sem `window.confirm`) e o formulário de novo adiantamento (`MoneyInput`, data de hoje,
  `FileUpload` de comprovante obrigatório). Antes era um `<details>` dentro da célula "Valor":
  no desktop obrigava a rolar a planilha de lado para achar o formulário e no celular ele nascia
  com 28px de largura. A janela recebe o item **da query** (não uma cópia em `useState`), então o
  total se atualiza sozinho depois de gravar; salário 100% adiantado troca o formulário por
  explicação + o caminho para liberar espaço. Teto de valor validado no cliente com a mesma regra
  do backend (soma dos adiantamentos ≤ salário bruto).
- **As 4 faixas (fonte única de cor e de filtro)**: **Pago** · **No banco** · **Pendente**
  (`nao_pago` já vencido) · **Futuro** (`nao_pago` a vencer). A tela deriva "pendente"/"futuro"
  do campo `is_future` que a API já manda — a mesma regra com que o backend soma os totais —, e
  não de uma comparação de datas própria, então filtro e KPI nunca divergem.
- **Cards de KPI = filtro rápido da tabela** *(feature 194)*: os 5 cards do topo (Total no
  período · Pagos · No banco · Pendentes · Futuro) são botões (`aria-pressed`) que filtram as
  linhas no cliente. Clicar em "Total no período" — ou reclicar o card já ativo — limpa o filtro.
  Cada card mostra o valor em BRL, a **contagem de itens** da faixa e "· filtro ativo" quando
  ligado. O card ativo recebe borda de 2px na cor do status + `ring` + fundo colorido e sombra;
  os inativos ficam esmaecidos (`opacity-60` + dessaturação, restaurados no hover). O estado do
  filtro é anunciado por `aria-live` ("Filtro X ativo: N de M itens"), aparece no título da
  tabela ("Itens do mês (N de M)") e tem um botão "Limpar filtro"; faixa vazia mostra estado
  vazio com atalho "Ver todos os N itens".
- **Colorização da tabela** *(feature 194)*: cada linha tem uma nuance de fundo pela sua faixa —
  verde (pago), azul (no banco), rosa/vermelho (pendente), dourado (futuro, cor `gold` do
  `@manto/ui`; **`amber` não é usado no sistema**). Descrição, favorecido e valor ficam em
  `font-bold text-ink` para manter o contraste sobre os quatro fundos. O seletor de situação e o
  badge "⏳ Futuro" usam a mesma paleta, então a cor do card clicado é a cor das linhas reveladas.
- **Situação**: seletor por linha com as opções que o backend suporta — **Não pago · No banco ·
  Pago** — as 3 valem para todos os tipos, inclusive comissão e conta recorrente (feature 199).
- **De meses anteriores** *(correção 331)*: o mês atual traz também o que ficou Não pago ou No banco
  nas planilhas de maio/2026 em diante, sem mudar data nem mês do item. Cada um leva a etiqueta
  vermelha **"De outubro · há 14 dias"** (na coluna Vencimento; no cartão, ao lado da data) e entra
  nos cartões Pendentes e No banco, então "No banco" é tudo que está no banco hoje. Um sexto
  cartão-filtro, **"De meses anteriores"** (valor e contagem, tom de Pendentes), só aparece no mês
  atual com atraso; no celular ocupa a linha inteira, e no `xl` a grade vira de 6 colunas. O título
  vira "Itens de novembro de 2026 e de meses anteriores (N)". Marcar pago ali grava no item de
  origem e o tira do mês atual. Num mês passado com item em aberto (desde maio/2026), uma faixa
  avisa "N itens em aberto deste mês também aparecem na planilha de novembro de 2026." com o botão
  "Ver novembro de 2026".
- **Ações em lote** *(barra no topo da tabela, feature 194)*: aparece com 1+ itens marcados
  (animação `AnimatePresence`, respeitando `useReducedMotion`) e some ao voltar a 0. Mostra
  **`"X selecionados • R$ Y.YYY,YY"`** — a soma dos itens marcados, calculada no estado do React
  e formatada por `formatBRL` de `@manto/money`. Ações: **Marcar pago · No banco · Não pago ·
  Excluir** (com confirmação) · **Limpar seleção**. Cada botão tem **spinner individual** — só a
  ação em voo gira (lida de `mutation.variables`), as outras ficam desabilitadas até a resposta,
  impedindo dois lotes concorrentes (Princípio V). "Selecionar tudo" opera sobre as linhas
  **visíveis**: com filtro ligado, marca só aquela faixa sem mexer no resto da seleção; a linha
  marcada ganha barra lateral roxa. Abaixo de `xl` a barra vira **rodapé fixo** com rótulo curto
  (Pago · Banco · Não pago) e ícone para excluir/limpar — ancorada no topo da lista ela saía da
  tela no primeiro rolar, e com os rótulos longos comia 146px de um telefone de 812px (feature
  226). A seleção sobrevive ao filtro/busca **de propósito**, então a barra avisa quando parte
  dela está escondida: "(N fora do filtro/busca)".
- **Excluir pede confirmação em diálogo** *(feature 228)*: `ConfirmDialog` do `@manto/ui` com a
  contagem, **a soma em BRL** e o aviso de que não dá para desfazer — e, quando a seleção tem item
  escondido pelo filtro ou pela busca, uma linha em vermelho dizendo que ele vai junto. Era
  `window.confirm`, que não mostrava valor nem o que estava fora da tela; virou risco de verdade
  na 226, quando o botão passou a ser um ícone de lixeira de 44px encostado no "limpar seleção",
  num rodapé fixo de celular. O erro da API aparece dentro do diálogo, que fica aberto para nova
  tentativa.
- **API**: `GET /api/financeiro/pagamentos` · `POST .../set-status`, `.../bulk-action`,
  `.../salary/<id>/advance`, `.../salary/advance/<id>/delete` · `GET .../export`. Nem a 194 nem a
  226 criaram ou alteraram endpoint — as duas são de apresentação sobre o payload existente. A 331
  acrescentou campos à leitura e ao CSV (`docs/01` §3).
- **Feature 399 — desconto de material.** O cachê de quem tem cobrança de material em aberto aparece já
  com o desconto: o valor grande é o que vai no Pix e, embaixo, "Cachê R$ X · desconto de material R$ Y"
  com o link de cada cobrança (`DescontoMaterialHint`, em `PagamentoItemViews.tsx`). Acima da lista, a
  faixa "Desconto de material nos cachês deste mês: R$ X. Os valores a pagar já estão com o desconto."
  leva à página das cobranças. Cachê todo descontado mostra R$ 0,00, segue marcável e fica fora do lote do
  Cora ("valor zerado"). Se o desconto mudou desde que a tela carregou, a linha recusa com a mensagem sob o
  seletor e a Planilha recarrega; no lote, a vaga fica de fora com o motivo. Na aba Produção do evento, o
  seletor de pagamento de uma vaga com desconto recusa e manda marcar pela Planilha.

- **Feature 401 — valor fechado.** Quem tem valor fechado aparece uma vez, com a etiqueta "Valor fechado", o nome do
  pacote, a quantidade de eventos, a observação e "Ver eventos (N)". As vagas cobertas não saem como cachê. No lote do
  Cora a descrição é "Cache Natal 2026".

#### `/financeiro/valores-fechados` — Valores fechados *(feature 401)*
- **Para quê**: pagar um valor só a quem trabalhou em vários eventos de uma data especial.
- **Acesso**: `SUPERADMIN` altera; `CASTING` e `FINANCEIRO` só leem. Para o Financeiro e o Superadmin é a segunda aba do
  item "Pagamentos" (Planilha · Valores fechados); para o Casting é um item próprio, "Valores fechados".
- **Lista** (`ValoresFechadosPage.tsx`): um cartão por pacote, com período, pessoas, total e situação. "Novo pacote"
  pede nome, período e, se quiser, a data do pagamento.
- **Pacote** (`ValorFechadoPage.tsx`): avisos (vagas sem pessoa, pessoa que perdeu vaga), total fechado e, só para o
  Superadmin, limite do orçamento, venda e venda menos cachês. Um cartão por pessoa: valor, situação, data do pagamento,
  observação, "Ver vagas" com a parte de cada uma, Alterar e Tirar. Embaixo, "Alterar pacote" e "Excluir pacote".
- **Diálogo da pessoa** (`PessoaFormDialog.tsx`): pessoa, valor, observação e os eventos do período com o endereço, que
  distingue as visitas da mesma noite. Ao escolher a pessoa, as vagas dela **sem cachê** já vêm marcadas; a que tem cachê
  próprio aparece com o valor, desmarcada. "Outra função neste evento" cria a vaga de apoio. "Alterar a divisão" abre os
  campos por vaga. O Salvar fica fixo no rodapé, e o erro rola até o campo. Depois do banco só há valor e observação.
- **Card do Casting e "Editar tudo"**: a vaga coberta mostra "Valor fechado: Natal 2026" (link), o cachê travado e a
  situação sem seletor. Trocar a pessoa libera a vaga.
- **Vínculos**: `/api/financeiro/valores-fechados*` ([docs/01](01_SISTEMA_E_BANCO.md) §3.6.3). Regras:
  [financeiro](regras-de-negocio/financeiro.md).

#### `/financeiro/cobrancas-de-material` — Cobranças de material *(feature 399)*
- **Para quê**: cobrar da equipe o material perdido ou danificado e acompanhar se foi quitado.
- **Acesso**: `FIGURINO`, `CASTING`, `FINANCEIRO`, `SUPERADMIN`. Item "Cobranças de material" no grupo
  Financeiro do menu, depois de "Pagamentos". Os demais veem "Esta tela é do Figurino, do Casting, do
  Financeiro e do Superadmin."
- **Lista** (`CobrancasMaterialPage.tsx`, coluna única de até 768 px, feita para 390 px): botão "Nova
  cobrança"; dois totais que também filtram ("Em aberto" e "Aguardando aprovação", da casa inteira); busca
  por pessoa ou material (`?q=`) e filtro de situação (`?situacao=`). Um cartão por cobrança: pessoa,
  situação, material e o que houve, evento, quanto falta e como é quitada. O que espera alguém vem primeiro:
  aguardando aprovação, em aberto, quitadas, canceladas.
- **Detalhe** (`?cobranca=<id>`, é o link do aviso interno e da Planilha): Valor, Quitado e Falta; aviso
  quando a pessoa não tem cachê a pagar; bloco "Aprovar cobrança" com o valor conferido (só Superadmin);
  quem registrou, quem aprovou, ciência da pessoa; fotos (inserir e excluir); "Descontos e pagamentos" (só
  Financeiro e Superadmin), com "Ver comprovante". Ações conforme a situação e o papel: Excluir (só
  aguardando), Cancelar cobrança (Superadmin, com motivo), Alterar, Registrar pagamento.
- **Formulário** (`CobrancaFormDialog.tsx`): pessoa (busca), material, Perdido ou Danificado, evento
  (opcional, só os da pessoa), valor, "Desconto nos cachês" (valor por cachê ou "Descontar o cachê inteiro")
  ou "Pagamento direto", observação e até 6 fotos. Em cobrança em aberto, quem não é Superadmin altera só a
  forma, o valor por cachê e a observação.
- **Registrar pagamento** (`RegistrarPagamentoDialog.tsx`): valor (nasce com o que falta e não passa dele),
  data (até hoje) e comprovante obrigatório.
- **Vínculos**: `GET`/`POST`/`PATCH`/`DELETE /api/cobrancas-de-material*` ([docs/01](01_SISTEMA_E_BANCO.md)
  §3.6.2). Regras: [financeiro](regras-de-negocio/financeiro.md).

#### `/gastos` — Gastos Extras *(refeita na feature 314)*
- **Acesso**: staff para lançar; aprovar/rejeitar em `_require_financeiro()`.
- **UX**: fluxo criar → aprovar/rejeitar → reembolsar, com vínculo opcional a evento (feature 179
  trouxe RBAC e edição).

- **Feature 314 — tela inteira, cartões-filtro, filtros e pagos recolhidos.**
  - **Largura e layout.** A raiz não tem `max-w` (exceção ao §Espaçamento, pedida pelo dono). A partir de `xl`
    a lista é uma tabela `table-fixed` de 7 colunas, sem `min-w` e sem rolagem lateral: Data · Gasto (descrição,
    categoria · observação, "por autor" para a gestão, bloco do auditor) · Valor · Situação · Desembolso · Evento
    (duas linhas + nome inteiro na dica) · Ações. Abaixo de `xl`, cartões (`components/Gastos/GastoItemViews.tsx`),
    o padrão de Pagamentos.
  - **Situação.** Cada gasto tem uma situação, vinda do servidor (`situacao`, `docs/01` §3.7): aguardando
    aprovação (dourado), a pagar (vermelho), no banco (azul), pago (verde) e rejeitado (neutro). As cores são as de
    Pagamentos.
  - **Abertura.** Mostra "Aguardando aprovação ou pagamento", com aguardando, a pagar e no banco. Embaixo, "Pagos"
    e "Rejeitados" recolhidos (`AccordionRow`), com quantidade e total. O grupo aberto continua aberto quando a
    lista revalida depois de uma ação. Pago inclui o pago no cadastro e o aprovado sem desembolso, que nunca
    passam pela Planilha.
  - **Cartões-filtro.** Todos + as cinco situações, com o `CartaoFiltro` extraído de Pagamentos. Somam o recorte
    da busca, categoria, desembolso e mês, sem o da situação. Escolher uma situação mostra só ela, aberta.
  - **Filtros** (`GastosFiltros.tsx`):
    - busca sem acento e com várias palavras, a de Pagamentos;
    - "Todas as categorias";
    - "Todos os desembolsos" (Reembolso, Fornecedor, Devolução à cliente, Sem desembolso);
    - mês com ‹ ›, abrindo em todos os meses, e "Todos os meses" para voltar.
  - **Estado na URL.** O estado vive em `?busca=&categoria=&desembolso=&mes=&situacao=` (`replace`). Valor
    desconhecido é ignorado. Sem resultado aparece "Nenhum gasto encontrado." + "Limpar filtros". Quem não tem
    gasto nenhum vê "Nenhum gasto registrado ainda.".
  - **Ações.** Seguem as regras de antes. "Excluir" pede confirmação no `ConfirmDialog` ("Excluir este gasto?",
    com descrição e valor) em vez do `window.confirm`. "Cancelar" no motivo da rejeição não rejeita mais (antes,
    o `?? ""` rejeitava assim mesmo). Na tabela, Ver nota fiscal, Editar, Vincular evento e Excluir são ícones de
    32px com nome e dica.
  - **Não gestor.** Mesma tela, só com os próprios gastos e números, sem autor nem ações de gestão.

- **Feature 256**: gasto gerado pelo auditor de marketing mostra, abaixo da descrição, o bloco
  "Gerado pelo auditor de marketing — <plataforma> <mês>" com as linhas por campanha, o total
  reportado pelas plataformas, a rodada de origem e o selo "atualiza até aprovar" / "congelado".
  Nasce pendente e sem comprovante — anexar a fatura do cartão antes de aprovar.

- **Feature 312**: o gasto ligado a um evento cancelado (a devolução, a multa, um custo de antes) leva o selo
  "Cancelado" ao lado do evento; o select de vínculo mostra o evento atual mesmo quando a lista do dia não o oferece
  (o seletor por data não oferece cancelado — Q2), em vez de "Sem evento vinculado".
- **Feature 306 — devolução de evento cancelado travada**: a devolução à cliente nasce do
  cancelamento, aprovada, com o desembolso **"Devolução à cliente"** (rótulo na tabela; o tipo
  não se escolhe ao criar). Na edição de uma devolução de cancelado (`locked`), a janela avisa
  "Devolução de evento cancelado: valor, data, categoria e vínculo mudam só pelo 'Alterar
  devolução' na tela do evento" (link para a aba Comercial) e desabilita esses campos; quem
  recebe, PIX e descrição seguem livres, e "Salvar" sem mexer passa. O servidor recusa com 409
  `devolucao_travada` mudar valor, data, categoria ou vínculo da devolução de um cancelado e
  excluí-la, e os caminhos inversos — criar ou religar uma devolução num cancelado, ou trocar para
  devolução a categoria de um gasto ligado a ele; na janela, a frase dele aparece — sob a categoria,
  a data ou o vínculo (com "Abrir o evento"), ou no rodapé quando o campo não está na tela. Na linha da
  tabela, a devolução travada não oferece "Excluir" nem "Vincular evento" (diz "Devolução de
  cancelado: travada."), e a recusa do servidor ao excluir, aprovar, rejeitar ou vincular aparece
  embaixo das ações. Na edição, o evento ligado aparece no seletor de vínculo mesmo quando é de
  outra data que a do gasto (antes, "Sem evento vinculado"). A multa ao elenco nasce aprovada, na categoria **"Multa de cancelamento"**, a pagar ao
  artista (fornecedor, com o nome e o PIX do cadastro), e se corrige aqui.
- **Feature 352 — o fornecedor vem do cadastro.** Em "Pagamento a fornecedor", o nome é um `Combobox` em texto livre
  (`components/Gastos/FornecedorCampo.tsx`) sobre os fornecedores ativos (`GET /api/gastos/fornecedores`, uma vez;
  filtro local sem acento, também pelo PIX). Cada sugestão traz PIX · categoria; escolher preenche nome, chave PIX e
  categoria, todos editáveis. Digitar desfaz a escolha. Abaixo do campo: "Fornecedor novo: ficará salvo para os
  próximos gastos." ou "Já cadastrado: o gasto será salvo como “…”.". Para Financeiro/Superadmin, o cabeçalho ganha
  o botão **Fornecedores**. O `Modal` deixou de fechar no Escape que o `Combobox` usa para fechar a lista.
- **Feature 353 — pagar em parcelas.** Com "Reembolso a funcionário" ou "Pagamento a fornecedor" (e categoria que não
  seja devolução nem multa), o formulário mostra **"Pagar em parcelas"** (`components/Gastos/ParcelasCampo.tsx`). Ligada,
  nascem duas linhas (a 1ª com a "Data do gasto" e o valor digitado, a 2ª vazia), cada uma com data, `MoneyInput` e
  "Remover parcela" (até sobrarem duas), "+ Adicionar parcela" (até 24) e "Total das parcelas"; o "Valor (R$)" do gasto
  fica somente leitura com a soma ("Soma das parcelas."). Uma nota fiscal só. Na edição, a parcela paga ou "no banco"
  aparece desligada com "Paga: altere na Planilha de Pagamentos para editar." e a caixa não desliga ("Com parcela paga,
  o gasto continua parcelado."). Erros chegam por parcela (`parcelas.N.data|valor`) sem apagar o digitado. Na lista, o
  gasto parcelado ganha o bloco "N parcelas" (data · valor · A pagar/No banco/Paga), no cartão e na tabela.

#### `/gastos/fornecedores` — Fornecedores *(feature 352)*
- **Acesso**: `FINANCEIRO`, `SUPERADMIN` (item "Fornecedores" no grupo do Financeiro, depois de Gastos Recorrentes;
  botão no cabeçalho de Gastos Extras). Outro papel que abra o endereço vê "O cadastro de fornecedores é gerenciado
  pelo Financeiro." (decidido pelo `can_manage` do payload).
- **UX**: largura `max-w-3xl`, nasce em 390 px. Busca por nome, PIX ou categoria e "Mostrar arquivados (N)" no
  endereço (`?busca=&arquivados=1`, `replace`), com `useRestaurarRolagem`. Um cartão por fornecedor: nome, selo da
  categoria, selo "Arquivado", PIX com `CopyButton`, "N gastos · R$ X aprovados · último em dd/mm/aaaa". Menu de
  reticências: **Alterar** (nome, chave PIX, categoria padrão; avisa que o nome novo vale nos gastos já lançados e
  que o PIX novo vale só para os próximos), **Juntar com outro fornecedor** (`Combobox` do fornecedor que fica, a
  frase do efeito com o número de gastos e "não é possível desfazer", botão vermelho "Juntar fornecedores") e
  **Arquivar/Reativar** (a linha mostra "Salvando…" e a confirmação fica escrita acima da lista). "+ Novo
  fornecedor" no cabeçalho. Nome repetido volta no campo ("Já existe um fornecedor com este nome.").
- **API**: `GET /api/gastos/fornecedores` · `POST /api/gastos/fornecedores` · `PATCH /api/gastos/fornecedores/<id>` ·
  `POST /api/gastos/fornecedores/<id>/juntar` (`docs/01` §3.7).

#### `/gastos/recorrentes` — Gastos Recorrentes *(refeita na feature 189)*
- **Acesso**: `FINANCEIRO`, `SUPERADMIN`.
- **UX**: seletor de **mês de referência** no topo, cards de resumo (estimativa mensal por tipo +
  total a pagar dos programados), alerta das contas que precisam de atenção no mês, formulário de
  criação e **três seções tabulares por tipo**:
  1. **Contas Variáveis** — colunas Conta · Vencimento · Frequência (com a vigência) · **Faixa de
     valor esperado** · **Mês MM/AAAA** · Ações. O status do mês mostra "aguardando valor",
     "a pagar"/"pago"/"pulado" com o valor lançado, "⚠" quando fora da faixa, "vence dd/mm" e
     "fora do ciclo" quando a conta não é cobrada naquele mês. Enquanto não há valor lançado, o
     botão **`[Preencher]`** aparece em destaque e abre um **Dialog** (`@manto/ui`) com
     `MoneyInput` (máscara BRL), PIX e vencimento — ao salvar, chama
     `POST /api/gastos/recorrentes/<id>/preencher`, gera o `RecurringExpenseEntry` e o item passa
     a aparecer na Planilha de Pagamentos e na linha "Gastos Recorrentes" do DRE.
     Demais ações por linha: `[Pular mês]`, `[Pagar]`/`[Reabrir]`, `[Histórico]`, `[Editar]`,
     `[Desativar]`/`[Reativar]` e `[Excluir]` (só sem lançamentos).
  2. **Débito Automático** — despesas fixas debitadas em conta, com o lançamento do mês já
     "registrado" automaticamente.
  3. **Assinaturas (Cartão)** — inclui a coluna **Cartão** (ex.: "Inter Prime"), valor e status
     do mês corrente.
  Abaixo delas, **Pagamentos Programados** lista cada parcela (data, valor, situação) com pagar,
  reabrir e excluir parcela.
- **Formulário de criação**: nome, **tipo** (variável / débito automático / assinatura),
  frequência (mensal/semanal/quinzenal/anual), dia do vencimento **ou** dia da semana, vigência
  (início/fim, vazio = eterna), **faixa esperada ou valor exato** (variável) / valor fixo,
  cartão (assinatura), PIX padrão e observações.
- **Ações destrutivas ou irreversíveis** (pular mês, reabrir, desativar, excluir conta, excluir
  parcela) passam por Dialog de confirmação — Princípio V.
- **API**: `GET /api/gastos/recorrentes` · `GET /api/gastos/recorrentes/<id>/historico` ·
  `POST /api/gastos/recorrentes` (+ `/<id>/preencher`, `/pular`, `/toggle`) ·
  `PATCH|DELETE /api/gastos/recorrentes/<id>` ·
  `POST /api/gastos/recorrentes/entry/<id>/{pagar,reabrir}` · `DELETE .../entry/<id>`.
- **Vínculos**: cada lançamento preenchido/registrado entra em `/financeiro/pagamentos` (tipo
  "Recorrente") e no DRE de `/financeiro` pelo mês de referência.

---

### A.7 Ferramentas

| Rota | Tela | Acesso | Destaques |
|---|---|---|---|
| `/orcamento` | Calculadora de Orçamento | `COMERCIAL`, `SUPERADMIN` | layout clássico de duas colunas assimétrico (1/3 dados do evento + segurança de agenda, 2/3 equipe/ajustes/resultado); **cálculo 100% reativo** — sem botão "Calcular", qualquer alteração recalcula (debounce ~400ms); alerta "Já na agenda neste dia" abaixo da Data (evita venda em dobro de personagem); painel "Personalizar valores" (valor final ou multiplicador, por duração); contador de itens no link "Histórico de Orçamentos"; campo **Local/Endereço do evento** com **`GoogleAddressInput`** e botão **"Calcular km (Maps)"** ao lado de *Km (ida)*, que preenche a distância pela Distance Matrix (feature 195 — antes o KM aqui era 100% manual); escolher uma sugestão do Google com um modo fora de SP ativo já dispara o cálculo. **Deslocamento em duas etapas** (feature 262, no lugar da checkbox "Evento Fora de São Paulo"): "Evento em São Paulo" (padrão) × "Evento fora de São Paulo"; marcando fora, o painel dourado abre com a escolha "Por nossa conta" (padrão) × "Por conta da cliente" — no modo cliente o painel vira "Adicionais — Fora de SP", esconde tipo de transporte/carretinha/nº de carros (km e colaboradores ficam) e o veículo sai da conta. Salvar no histórico, "Ver memória de cálculo"; lê `?recalcular_id=` para reabrir um orçamento salvo com os campos preenchidos (feature 191, sobre a base da feature 190; snapshot antigo fora de SP reabre como "por nossa conta"). **Feature 307 — data especial pela data**: sob o campo Data, com a data vazia, a dica "Em 24/12 e 25/12 a tabela especial entra pela data" (dias lidos da tabela); quando o resultado volta com `quote.data_especial`, um aviso dourado (`AnimatePresence` + `motion.div`, `useReducedMotion`) diz "🎄 Data especial — Véspera e Natal: markup 3,34× e cachês próprios…" e, **só na faixa `natal`**, orienta a usar o item "Ajudante do Noel" e não somar o acréscimo "Outro" (outra faixa mostra só rótulo e markup; com "Personalizar valores" ligado o aviso lembra que o valor digitado vence); o painel de resultado mostra "🎄 Valores da data especial: …"; o botão vira **"Recalculando…"** e fica desabilitado do momento em que o payload muda até o resultado novo chegar (`calcPendente` + contador `seq` que descarta resposta antiga) e também após erro de cálculo (aí com o rótulo normal) — antes ele salvava o `result` da data anterior durante o debounce. **Feature 309 — produtos de tabela**: card **"Produtos de tabela"** (`ProdutosCard`) no topo da coluna direita, antes de Equipe, só quando `settings.produtos` chega no `/opcoes` (backend velho = sem card): `Combobox` de `@manto/ui` com os produtos ativos (descrição = preço normal + descrição ao cliente, ícone 🎅) + "Adicionar" (pode repetir); cada exemplar vira uma `ProdutoLinha` ("📦 Visita Mágica — Papai Noel (visita padrão, até 1h) — preço de tabela R$ 2.500,00", "Inclui: Papai Noel · Coordenador · Maquiador", selo "estimativa" em dourado quando a faixa não tem preço, selo "inativo" num orçamento recalculado) lida de `quote.produtos` — enquanto a resposta não volta a linha diz "calculando…" em vez de chutar o preço; o estado `produtos` entra em `INITIAL_STATE`/`resetAll`/payload/rehydrate (só a chave; o preço é resolvido de novo). Abaixo da Data, `quote.avisos` em bloco `role="alert"` com borda dourada cheia ("Para a Visita Mágica use o produto…", "preço ESTIMADO… Confira antes de enviar"), com a mesma regra de vida do aviso da 307 (some enquanto o recálculo não voltou). No painel de resultado, com só produto (servidor devolve só `show_1h`) o tile único se chama **"Preço de tabela"**; as `ProdutoLinha`s aparecem junto da nota da data especial. O contador de coordenadores mostra "N incluído(s) no produto" (`quote.coordenadores_inclusos`) e não desce abaixo deles. **Janela de deploy**: com produto selecionado e `quote.produtos` ausente (backend velho) o botão fica desabilitado com o aviso "O servidor não aplicou o produto — recarregue a página" **Feature 313**: bloco **"Desconto negociado"** no fim de "Ajustes Finos" — "Desconto (%)" **ou** "fechar [duração] por (R$)" (o valor final de uma duração; as outras levam o mesmo %); quem foi digitado por último manda, só ele vai no payload, e o outro aparece como leitura do resultado ("Fecha 2h por R$ X" / "= N% de desconto, aplicado também nas outras durações"); "Sem desconto" zera. As durações do seletor são as que o resultado mostra (só produto = "Preço de tabela"; a extra quando existe); se a duração escolhida sai do orçamento, o servidor diz quais ficaram, o seletor troca e o valor digitado **é zerado com aviso** (não vira desconto sobre outra coluna). Erros do desconto ao lado do bloco. O personalizado diz que o desconto incide também nele. O card **Resultado**: o cheio riscado, o final, "PIX à vista" e, com BV, "BV a repassar" (e "BV no PIX" quando difere), esmaecido com "Recalculando…"/"Corrija os campos para recalcular." fora do resultado vivo; 4 colunas só do `lg` em diante. O editor de acréscimos: a linha que vira BV nasce com "%" marcado, e a ajuda diz a ordem da conta (R$ uma vez; o BV sobre o valor com os acréscimos; acompanha o desconto). "Recalcular" reabre o desconto como foi digitado (orçamento de antes: sem desconto). No celular a grade ganhou `[&>*]:min-w-0` — a tabela da Equipe esticava a página a 737px em 375. **Feature 349 (cotar sem sair)**: lê `?conversa=<id>&cliente=<nome>` no estado inicial (o nome entra no primeiro cálculo, sem requisição a mais), mostra a faixa "Orçamento para a conversa com <nome>. Ao gerar, ele volta pronto para enviar." com **Voltar para a conversa**, e "Gerar Orçamento" volta a `/conversas?c=<id>&orcamento=<novo>` em vez de abrir o resultado. **Feature 362 — coral terceirizado**: card **"Coral terceirizado"** (`CoralCard`) logo abaixo de "Produtos de tabela", só quando `settings.coral` chega no `/opcoes`: "Incluir coral" abre os cantores (− e + de 44 px, entre o mínimo e o máximo da tabela) e a técnica ("Por nossa conta" × "Por conta da contratante"); a linha "🎶 Coral — N cantores: R$ X" com "Custo R$ Y (técnica R$ Z) × 2,5" vem de `quote.coral` ("calculando…" enquanto não volta); "Remover" tira o coral. Coral sozinho = tile único **"Uma apresentação"**; o resultado mostra a linha do coral; janela de deploy (`quote.coral` ausente) trava o "Gerar orçamento" com "O servidor não aplicou o coral — recarregue a página"; "Recalcular" reabre cantores e técnica. **Feature 375**: caixa **"Cliente não informou o horário"** sob Data e Horário (checkbox nativo, área de toque de 44 px). Marcada: o campo "Horário" fica vazio e desabilitado, o corpo leva `horario_nao_informado: true` e `event_time: ""`, a ajuda diz "O adicional noturno entra no preço. A proposta sai sem horário.", a memória mostra "N pessoa(s) × R$ 50,00 · horário não informado pela cliente" e a mensagem do orçamento gerado sai sem a linha "• Horário". "Recalcular" reabre com a caixa marcada; "Limpar tudo" desmarca. Janela de deploy (`quote.horario_nao_informado` ausente com a caixa marcada) trava o "Gerar orçamento" com "O servidor não aplicou o adicional noturno sem horário — recarregue a página". **Feature 391 — horários separados**: card **"Horários separados"** (`TurnosCard`) logo acima de Equipe, com a caixa "Os personagens entram em horários diferentes" (44 px). Ligada: dois turnos (Início e Fim em `type="time"`), "+ Turno" e "Remover" (só com três ou mais), "cobra Nh" ao lado de cada turno e "Coordenador: 17h às 19h30 · cobra 3h" — números do servidor (`quote.turnos`); cada personagem da Equipe ganha o select "Turno" sob o nome; tirar um turno solta quem estava nele. Somem o campo Horário ("Nos horários separados"), a caixa "Cliente não informou", Duração extra, Formato, "Incluir no orçamento" e "Personalizar valores" (uma linha diz por quê). Resultado em tile único com `quote.rotulo_valor_unico` ("Horários separados · 17h às 19h30"), também no "fechar por R$", no orçamento gerado e no PDF. Erro de turno sai na linha de erros sobre o Resultado. "Recalcular" reabre os turnos. |
| `/events/cancelamentos` | Cancelamentos (feature 315; era "Exclusões e cancelamentos") | `SUPERADMIN`, `FINANCEIRO` (feature 312; menu em Sistema para o Superadmin e em Financeiro para o Financeiro, com o mesmo nome) | *(312)* filtros na URL — mês do cancelamento (o campo só grava o mês completo: no Firefox e no Safari de desktop ele é texto) e situação da devolução (a devolver, no banco, devolvida, sem; o satélite do "todos" conta só as devoluções do próprio dia) — e **Buscar** (título ou motivo, na lista carregada); total retido no cabeçalho ("nos N listados" sem mês); colunas Evento (+motivo, "dia cortado da venda de DD/MM", "a venda passou para DD/MM"), Data do evento, Cancelado em (+por quem), Venda, Pago ("pago no grupo R$ X · venda no 1º dia" com link no dia cortado), Devoluções, Retido, Comissão, BV, Imposto; motivo e autor só para quem tem o Comercial (no "Ver como" somem); vazio "Nenhum cancelamento com estes filtros" + "Limpar filtros"; erro com a mensagem do servidor, com os filtros de pé (e a lista anterior fica na tela enquanto a nova carrega). *(315)* "Aguardando decisão": evento, data, venda, pedido por, "Motivo e devolução combinada" (com "Só este dia da venda" quando é o caso; motivo, autor e devolução pelo corte por papel — no "Ver como Casting" somem) e "Decidir" leva ao evento. *(306)* fila com os pedidos de cancelamento do Comercial aguardando decisão e o histórico de eventos cancelados, com, por cancelado, todas as devoluções (valor, estado — a devolver, no banco, devolvido —, quem recebe e, para quem vê o financeiro, o PIX) e "pago R$ X · retido R$ Y" (feature 306; sem devolução, "nada a devolver"); no satélite do "todos", "dinheiro no 1º dia do grupo" com link (sem repetir a devolução nem o pago do grupo) e "no 1º dia" na coluna Venda; no dia cortado, só as devoluções dele e "pago no grupo". É a **porta principal** de um evento cancelado — ele sai da agenda de propósito (feature 224); Comissões, a ficha da cliente e o sino também levam a ele. Declarada **antes** de `/events/:id` no `App.tsx`, senão `:id` casaria com "cancelamentos" |
| `/orcamento/:id` | Orçamento gerado | `COMERCIAL`, `SUPERADMIN` | destino de "Gerar Orçamento" e de "Abrir orçamento" no histórico (hotfix 210, sucessora de `orcamento/resultado.html`): mensagem de WhatsApp copiável, resumo por duração, detalhamento do transporte quando fora de SP (no modo "deslocamento por conta da cliente" o tile "Veículo" some e aparece a nota "van/carro não incluído" — feature 262), memória de cálculo e envio do PDF por e-mail; **feature 307**: nota "🎄 Valores da data especial: <rótulo>" junto da nota de NF quando o quote congelado tem `data_especial`, e a mesma nota em itálico na mensagem e no PDF; **feature 309**: uma `ProdutoLinha` por `quote.produtos` (preço congelado) e os `quote.avisos` em bloco dourado no "Resumo de valores", tile único "Preço de tabela" quando só há produto, memória com a linha `produto` (fundo próprio `bg-blue-soft`, depois de "= Após markup") e "= Após produtos", mensagem com o bloco "🎅 *Visita Mágica — …* (descrição): *R$ X*" e PIX único. **Feature 266**: ganhou **Criar evento** (`/events/new?orcamento_id=`) como única ação sólida da barra — esta é a tela onde o "sim" da cliente chega, e converter exigia voltar ao histórico e reencontrar a linha. Rota declarada **depois** de `/orcamento/historico` e `/orcamento/configuracoes` — `:id` casaria com elas **Feature 313**: a mensagem (e o PDF) dizem "de R$ X por R$ Y" e "desconto de N% aplicado" por duração e, com 5% ou mais, que o PIX é "o mesmo valor"; o **Resumo de valores** mostra o cheio riscado, o PIX por duração e — só com desconto, fora da mensagem — o BV a repassar (e no PIX). Orçamento de antes: só o total, como era. **Feature 333**: **Enviar na conversa** (só com as Conversas
ligadas) abre a busca da conversa (nome, telefone ou @usuário), a mesma conferência da conversa e, depois,
**Abrir conversa**; o cartão **Envios na conversa** lista cada envio (conversa, quando, quem) com **Abrir
conversa**. **Feature 382**: no **Resumo de valores**, **Ver no cartão** em cada duração com valor abre o diálogo "Quanto fica no cartão" (`components/CotacaoCartaoDialog.tsx`) com o valor cheio da duração: doze linhas ("3x de R$ … · total R$ …"; a de 1x diz "à vista"), o aviso de estimativa e **Copiar valores do cartão** (texto pronto para o WhatsApp; vira "Valores copiados"). Estados: esqueleto ao carregar e "Não foi possível calcular. Tente novamente." com **Tentar novamente**. Nenhum link é criado. |
| `/orcamento/historico` | Orçamentos | `COMERCIAL`, `SUPERADMIN` | tabela densa com filtros avançados (data, valor, vendedor, tipo), PDF, envio por e-mail, exclusão; **Abrir orçamento** (`/orcamento/:id`), **Criar evento** (`/events/new?orcamento_id=`) e **Recalcular** (`/orcamento?recalcular_id=`), feature 190. **Feature 273**: linha vinculada a um evento vivo mostra **Ver evento** (`/events/:id`); excluir orçamento vinculado é recusado com 409 e a mensagem, mostrada na página com link "Ver evento", aponta o evento a desvincular. **Feature 301**: a tabela passou a ser **do time inteiro** — a coluna **Vendedor** e o filtro por vendedor, que só o superadmin via, agora aparecem para todo o comercial, e a lista **abre sem filtro** (não começa em "meus orçamentos"). O botão **Excluir** só é renderizado na linha de quem pode excluir (autor ou superadmin), por `pode_excluir` do payload — antes aparecia em toda linha e só falhava depois do `confirm()`. Com 1.809 orçamentos concentrados (90% de um vendedor) e teto de 300 linhas, os filtros passam a ser o caminho normal **Feature 313**: selo **"−N%"** ao lado de "Com show"/"Sem show" quando o orçamento tem desconto; as colunas de valor (e o filtro por valor) olham o total **final**. **Feature 333**: selo **"Enviado na
conversa · dd/mm"** (o último envio) ao lado do nome da cliente. |
| `/orcamento/configuracoes` | Config. Preços | `SUPERADMIN` | `SiteSetting.pricing_config` + personagens especiais, em tabelas densas (feature 190). **Feature 307**: card **"Datas especiais — Véspera e Natal"** (`DatasEspeciaisCard`, um por faixa do bloco `datas_especiais`): rótulo, dias como chips `DD/MM` (adicionar/remover, `AnimatePresence`), `PriceTable` (extraída para `components/orcamento/PriceTable.tsx`) com markup, coordenador, piso e um cachê por especial sobrescrito, chips "+ Nome"/"× Nome" para sobrescrever (nada de `<select>` — a lista de especiais passa de 10; "+ Nome" nasce com o piso, nunca zerado, e "× Nome" pede confirmação porque o especial cai para o piso), campo da nota (uma linha, ≤ 200); salva pelo mesmo "Salvar configurações"; o 400 do servidor (`fields` `datas_especiais.<faixa>.<campo>`) destaca o campo — inclusive as linhas da `PriceTable` (`invalid`) — com `aria-invalid`, borda vermelha e mensagem com rótulo legível ("Markup: …", "Cachê — Papai Noel: …"), leva o foco ao primeiro inválido e deixa fora do rodapé as chaves `datas_especiais.*`; excluir um especial tira a sobrescrita dele das faixas no estado local e no servidor. As linhas "Papai Noel" e "Ajudante do Noel" da tabela normal aparecem pela migração na carga — **600 / 270 desde a 309** (a 307 tinha posto 712 / 423 por engenharia reversa do preço da Visita; a 309 desfaz). **Feature 309**: card **"Produtos de tabela"** (`ProdutosConfigCard`, molde do `DatasEspeciaisCard`, ocupa as duas colunas; só quando `settings.produtos` existe): por produto — rótulo (≤ 60) com a chave, "Ativo", "Remover produto" (`ConfirmDialog`), descrição ao cliente (≤ 120), "O que inclui" (`textarea`, ≤ 300, 309b — itálico sob o preço na mensagem e no PDF), "Preço por visita" (`MoneyInput`), um "Preço em <faixa> (dias)" por faixa de `datas_especiais` (zero = sem preço = "estimativa na data"), vagas como linhas (tipo por botões Especial/Ator/Coordenador/Maquiador — os dois últimos travam o nome —, nome, "cachê pela tabela" ou valor fixo, "maquiagem" para especial/ator, "×" com `ConfirmDialog`, aviso dourado quando o nome do especial não está na tabela), "+ Vaga" (≤ 10), "Noturno embutido no preço"; "Novo produto" por chave `^[a-z0-9_]{1,30}$`; card "Estimativa" (fator × markup). O 400 (`fields` `produtos.<chave>.<campo>` / `…vagas.<i>.<campo>` / `produtos_estimativa.<campo>`) destaca o campo com `aria-invalid`, leva o foco e lista "Preço: …"/"Vaga 2 — cachê: …" no próprio card; os `avisos` do 200 (faixa órfã descartada) aparecem em amarelo no card; o rodapé filtra `produtos*`. **Feature 324** (só visual e texto): a página virou oito seções com título e explicação — Markup, Cachês do elenco (atores e bonecos, cantores, coordenador, personagens especiais), Técnico/maquiador/brinde, Transporte (veículos × adicionais da equipe), Acréscimos, Datas especiais, Produtos de tabela e EducaManto (som e iluminação + caminhão de cenografia, que mora em `transporte.caminhao_sp`) —, um cartão "Como a calculadora monta o preço" (cachês → × markup → + produtos → + serviços → + transporte e acréscimos), botões de atalho para cada seção e "Salvar configurações" numa barra fixa no rodapé. A `PriceTable` ganhou `hint` (linha miúda sob o nome), `key` e `acao` (coluna extra): as chaves do ator (`cara_limpa\|true\|false`) aparecem como "Ator (cara limpa) · Com show · sem maquiagem", as variantes do especial como "Sem show"/"Com show"/"Cantando", e "Remover" (especial) e "Tirar" (cachê próprio da data especial) ficam na linha, com `ConfirmDialog` no lugar do `window.confirm`; a remoção do especial só some da tela depois do 200. Valores em reais usam `MoneyInput` (antes `type=number` em transporte R$/km, som/luz e caminhão); divisores e km seguem numéricos. Tabelas em duas colunas só a partir de `2xl` (em `xl` estouravam o cartão) **Feature 362**: seção **"Coral terceirizado"** (`CoralConfigCard`, com atalho no índice): "Fornecedor do coral" (disponível na calculadora, cachê por cantor, produtor e diretor, mínimo e máximo de cantores, markup do coral) e "Técnica do coral" (microfone e pedestal por cantor, retorno unitário e quantidade de retornos); o 400 (`fields` `coral.<campo>`) aparece sob o próprio campo e sai do rodapé. **Feature 374**: seção "Hora extra no dia do evento" (depois de "Técnico, maquiador e brinde"; botão "Hora extra" no índice), `HoraExtraConfigCard`: card "Regra" com a frase da regra e os campos "Ajuste do cachê" (0,5 a 3) e "Markup da hora extra" (1 a 3), e card "Prévia por hora" (função · pessoa recebe · cliente paga), calculada no servidor com os números informados, antes de salvar; fora da faixa a prévia dá lugar a "Informe os dois números dentro da faixa para ver a prévia."; o 400 (`hora_extra.<campo>`) aparece sob o campo. Conferido a 390 px. **Feature 382**: seção **"Cartão de crédito"** (`CartaoConfigCard`, com atalho no índice): doze campos "Taxa por número de parcelas (%)", de "1x (à vista)" a "12x", usados só em "Quanto fica no cartão"; o 400 (`fields` `cartao.taxas.<n>`) aparece sob o campo ("Informe a taxa em %, de 0,01 a 49,99.") e sai do rodapé. |
| `/educamanto` | Calculadora EducaManto | `COMERCIAL`, `SUPERADMIN`, `ENSAIO`, `REVENDEDOR_EDUCAMANTO` | feature 235 — por responsabilidades: seletor de **musical**, 4 blocos Manto×Contratante com tooltip (textos de `pdf_textos.py` via `/api/educamanto/textos`), **multi-páginas** (abas; nova página = cópia da atual; musicais podem diferir), equipe técnica da matriz visível, cards Sem/Com NF + **à vista (−5%)**, observação (2.000 chars), transporte novo (checkbox fora de SP → 2 vans; dentro de SP caminhão incluso), **contratação Manto embutida** (Comercial/Superadmin; `PerformersEditor`/`AcrescimosEditor` compartilhados + durações 1h–4h/extra; totais combinados com NF única sobre a soma), breakdown de custos **só para superadmin** (corte na API); mantém `?musical_id=`/`?package_id=`, `?recalcular_id=` (v2 restaura tudo; v1 mapeia pacote→musical com aviso), Data da apresentação + alerta de agenda. **Feature 239**: card "Contratação Manto" reposicionado para logo após "Dias e ensemble" (descoberta — no fim da coluna ninguém achava); a aba da página marca **"+ Manto"** quando a contratação está ativa (`Página N · Nome + Manto`); tooltips dos 4 blocos viraram **`InfoTip`** (hover/clique/toque/teclado, com fallback pt-BR e estado de erro/carregamento em vez de sumir enquanto os textos não chegam); `contratacao_manto` é enviada ao servidor sempre que ativa, mesmo sem duração marcada (antes o payload virava `null` em silêncio e o orçamento saía sem a parte Manto) — "Gerar orçamento" fica desabilitado com aviso inline nesse caso; campo "Extra (h)" de 1 a 4 marca o checkbox de duração correspondente em vez de descartar o valor; "Nova Página" faz cópia profunda da contratação (performers/acréscimos não ficam mais compartilhados entre páginas); `event_location` entra no payload da contratação; banner dourado sob os cards "Sem Nota Fiscal"/"Com Nota Fiscal" avisando que esses dois valores não incluem a contratação Manto quando ela está ativa (usar os totais combinados) |
| `/educamanto/musicais` · `/novo` · `/:id/editar` | Musicais EducaManto | ver: `COMERCIAL`, `SUPERADMIN` (comercial **sem custos/margens**); gerir: `SUPERADMIN` | feature 235 — substitui `/educamanto/pacotes`: cards com equipe/ensaios (custos só p/ superadmin), Usar, CRUD + duplicar com `ConfirmDialog`; form com personagens/produção/ensaios (mín. 2), custos por cenário de som/iluminação/cenário, alimentação e ensaios por pessoa, itens sempre inclusos |
| `/educamanto/historico` | Histórico EducaManto | mesmos da calculadora | tabela densa; Ver (Dialog com o snapshot), Baixar PDF e **Recalcular** (`/educamanto?recalcular_id=`), feature 190 |

---

### A.8 Sistema

| Rota | Tela | Acesso | Destaques |
|---|---|---|---|
| `/admin/usuarios` · `/novo` · `/:id` | Usuários | `SUPERADMIN`, `FINANCEIRO` | papéis, PIX, salário (`SalaryHistory`), conceder acesso, reset de senha, exclusão; usuários "apenas pagamento" (`has_access=False`). **Feature 218**: a lista virou tabela com busca, filtros combináveis (papel · situação · frequência), ordenação e resumo de folha do mês; a ficha virou duas colunas e cada faixa do histórico salarial tem **corrigir/excluir inline (só SUPERADMIN)**, que realinha a planilha de pagamentos |
| `/admin/configuracoes` | Administração | `SUPERADMIN` | `SiteSetting`: cores/logo, comissão padrão, responsável EducaManto, imposto, Fator R, endereço base, e-mail, anonimato de avaliações, WhatsApp dos formulários (a ClickSign **não** é configurada aqui: o token vem da env e o aviso se cadastra por comando — feature 317, `docs/01` §3.13.6). **Feature 310** — card **"Pagamento da Loja de Interações Virtuais"**: caixa **"Pagamento da loja ligado"** (vale no Salvar da tela; nasce desligada; a ajuda diz que desligada nenhuma família reserva — a campanha mostra "reservas fechadas" —, nenhuma campanha se publica, e os pedidos já abertos continuam sendo confirmados); a InfiniteTag com o erro do servidor **no campo** (`aria-invalid`, URL colada ou espaço são recusados); "gerar segredo novo" marcado faz o Salvar abrir um `ConfirmDialog` "Gerar um segredo novo?" com **"Há N pedido(s) aguardando pagamento"** e o aviso de que o anterior vale 24 h — a caixa desmarca depois de salvar (antes cada Salvar trocava o segredo de novo). O erro geral do Salvar mostra a mensagem do servidor. Subir só o logo não mexe em mais nada (antes desligava os e-mails, o WhatsApp e a data de corte). **Feature 344** — no mesmo card, **"ID do Pixel da Meta"** (só números; erro no campo: "O ID do Pixel tem só números…"); vai no Salvar só quando mudou; vazio desliga — sem ele a loja não mostra aviso de cookies nem carrega nada da Meta |
| `/admin/logs` | Logs | `SUPERADMIN` | `AuditLog` |
| `/rh` | RH (`RhDashboardPage`, feature 363) | `SUPERADMIN` pelo papel **real** (`pode_gerir_rh`; item "RH" no menu, seção Sistema) | **Pendências**: só o que pede decisão — pedido de ajuste (com as tentativas recusadas do dia: hora, motivo, distância; "Aceitar" / "Recusar" com motivo), ausência a decidir (com "Ver anexo"), dia sem batida ("Manter como falta", "Descontar das férias", "Lançar batida"), dia incompleto ("Lançar batida") e batida a rever ("Marcar como revista"). Desde a 376, a batida registrada com motivo aparece a partir do dia seguinte como **"Batida fora do horário"**: uma linha por batida ("Saída às 15:00, 1h antes do previsto (16:00)"; sem previsto, só "Saída às 15:00") e o motivo entre aspas embaixo, com o botão **"Marcar como vista"** (a mesma ação do "revista"). Quando a batida está a rever por outro motivo (férias, evento cancelado), o título é o daquele motivo e os motivos escritos aparecem junto. O cabeçalho de cada pendência leva ao mês da pessoa. **Equipe**: quem tem salário vigente ou jornada, com resumo da jornada (363b: a que começa depois aparece com "a partir de DD/MM/AAAA", e o dia eventual sem batida conta como "Sem jornada hoje"), o dia de hoje, saldo de férias e pendências. Faixa "Defina o local de trabalho" enquanto a sede não existe. Atalhos "Local e feriados" e "Gerenciar usuários" |
| `/rh/pessoas/:id` | Pessoa no RH (`RhPessoaPage`, feature 363) | `SUPERADMIN` real | Abas (abre na pedida por `?aba=`; `?mes=AAAA-MM` no ponto): **Jornada** (resumo, carga semanal calculada, `JornadaForm` por dia da semana com "Vale a partir de" e, desde a 363b, a caixa "Nem toda semana" em cada dia (dia eventual: fora da carga semanal; sem batida é folga) e os campos de hora em duas colunas no celular, "Encerrar jornada", vigências antigas; **Ficha de artista**: sugestões por nome e e-mail, busca no Banco de Talentos pelo `Combobox`, "Remover ligação") · **Ponto do mês** (`EspelhoDoMes` com tentativas recusadas, marcações anuladas, "Anular" por batida com motivo, "Lançar batida", "Manter como falta", "Descontar das férias", "Marcar como revista"; desde a 376, "Motivo: …" sob a batida justificada, "Almoço não batido: 1h descontada." no dia em que o intervalo foi descontado, e o dia com batida justificada não vista diz "Batida fora do horário", com as linhas da batida e o motivo entre aspas e o botão "Marcar como vista"; cartões "Esta semana" e "No mês") · **Ausências** (decidir; desde a 396, "Lançar folga" no topo: primeiro e último dia, motivo opcional; a folga entra aceita, não desconta férias e é recusada sobre período de férias, apontando as datas) · **Férias** (regra: início na empresa e dias por ano, com a sugestão do primeiro salário; saldo; lançar período, com confirmação quando passa do saldo; ajustar saldo com motivo; "Remover" com `ConfirmDialog`) |
| `/rh/configuracao` | Local e feriados (`RhConfiguracaoPage`, feature 363) | `SUPERADMIN` real | **Local de trabalho** (`SedeForm`): "Estou na sede agora" (lê a posição do aparelho) ou "Usar o endereço cadastrado" (geocode de `manto_address`, não grava), "Conferir no mapa", raios da sede e do evento (50 a 5000 m), "Salvar local de trabalho". **Regras do ponto** (376, `RegrasDoPontoForm`, entre o local e os feriados): "Pedir o motivo acima de (minutos)" (5 a 120, padrão 15; a ajuda diz que entrada ou saída na sede com diferença maior que o limite só é registrada com o motivo) e "Lembrete do almoço às" (padrão 12:00); "Salvar regras" e "Regras salvas."; erro no campo, vindo do servidor ("Informe um número de 5 a 120.", "Informe a hora do lembrete, como 12:00."), com o foco no primeiro campo recusado e a borda vermelha nele, até a pessoa mexer no campo; uma coluna no celular. **Dias sem expediente**: cadastrar (dia e nome), lista por ano, "Excluir" com confirmação |
| `/ponto` | Meu ponto (`MeuPontoPage`, feature 363) | qualquer usuário com **jornada vigente** (`bate_ponto`; item "Meu ponto" no menu); sem jornada a tela explica e não mostra nada | Feita para o celular (uma coluna, 390 px, botões de 56 px). `BaterPontoCard`: situação do dia (363b, no dia eventual ainda sem batida: "Hoje não é dia fixo da sua jornada. Bata o ponto só se for trabalhar."), um botão por batida aceita agora ("Bater entrada", "Sair para o almoço", "Voltar do almoço", "Bater saída"), bloco do evento do dia para quem tem ficha ligada ("Bater saída no evento"). A posição é lida dentro do toque (`lib/geolocalizacao.ts`); o botão mostra "Lendo sua localização…" e "Registrando…". Recusa (`RecusaDaBatida`): a mensagem da API, a distância e o limite, "Tentar novamente" e "Pedir ajuste". Antes da primeira batida, `AvisoDeLocalizacao` ("Entendi" grava a ciência). Abaixo: "Pedir ajuste" e "Avisar ausência" (modal com `FileUpload`), "Esta semana" (`ResumoDaSemana`, pedido de 30/11: a frase do saldo — "Você deve 30 min nesta semana.", "Você tem 20 min a mais nesta semana." ou "Sua semana está em dia." —, a linha "Para fechar a semana em dia, saia hoje às 17:30." quando o débito é de até 2 horas, cada dia de segunda a domingo com o seu saldo, e previstas, feitas e saldo fechado; o atraso de hoje entra na conta antes da saída), pedidos de ajuste e ausências com a situação ("Cancelar pedido", "Inserir atestado", "Cancelar aviso"), o mês (`EspelhoDoMes`, navegação por mês) e `FeriasCard`. O mesmo cartão de bater aparece no topo do **Início** (`PontoNoInicio`) para quem tem jornada, e o ícone do app instalado ganhou o atalho "Bater ponto" (`manifest.webmanifest`). **Feature 376** — *Pedido do motivo* (`JustificarBatidaModal`, no cartão do Início e de "Meu ponto", logo depois do toque): quando o servidor responde `justificativa_obrigatoria`, abre um diálogo com o título por tipo e sentido ("Entrada antes do horário", "Entrada depois do horário", "Saída antes do horário", "Saída depois do horário"), o corpo "Sua saída está prevista para as 17:00 e agora são 16:00. Informe o motivo para registrar a batida.", o campo "Motivo" (até 500 caracteres; exemplo "Ex.: consulta médica, combinado com o RH") e os botões "Cancelar" e o verbo da batida ("Bater saída"), que só habilita com texto. A batida reenviada é a mesma, com a posição já lida; cancelar não registra nada. Sem os dados do previsto, o título vira "Entrada fora do horário" / "Saída fora do horário" e o corpo só "Informe o motivo para registrar a batida.". Erro do campo fica sob o campo, com o texto escrito; recusa de outro tipo no reenvio (saiu do raio) fecha o pedido e aparece no cartão como qualquer recusa, e o texto se perde. *Lembretes* (`LembretesDoPonto`): no cartão (Início e "Meu ponto"), depois do "Entendi" do aviso da localização, a oferta "Receba um lembrete na hora de bater o ponto" / "O celular avisa na entrada, no almoço e na saída." com "Ativar lembretes" (pede a permissão de notificação dentro do toque) e "Agora não" (guardado no aparelho, sem prazo); ativado, o cartão mostra "Lembretes ativados neste aparelho." por alguns segundos. Em "Meu ponto", abaixo dos botões de pedido e ausência, uma linha discreta de estado: "Lembretes ativados neste aparelho." com "Desativar lembretes" (depois, "Lembretes desativados."); "Ativar lembretes" depois do "Agora não" ou de desativar; "O navegador bloqueou as notificações. Libere nas configurações do navegador para receber os lembretes."; no iPhone fora da Tela de Início, a instrução de adicionar ("Toque em Compartilhar, depois em Adicionar à Tela de Início, e abra por lá."); "Este navegador não recebe lembretes.". Sem envio configurado no servidor, nada disso aparece. Falhas: "Não foi possível ativar os lembretes. Tente novamente." e "Não foi possível desativar os lembretes. Tente novamente.". *Mês*: "Motivo: …" sob a batida justificada e "Almoço não batido: 1h descontada." no dia em que o intervalo foi descontado. Tocar numa notificação de lembrete abre esta tela |
| `/admin/desempenho` | Desempenho | `SUPERADMIN` | métricas por vendedor/período; **feature 306**: o cancelado sai do total do vendedor, e o retido do período aparece à parte, "+ R$ X retidos de N cancelamento(s)" |
| `/admin/sync` | Sincronização Agenda | `SUPERADMIN` | status e execução manual do sync com o Google Calendar. **Feature 303**: "Limpar eventos fantasma" confirma num `ConfirmDialog` (não mais `window.confirm`) que diz o que a limpeza faz; o resultado mostra a mensagem com os seis números (removidos, mantidos e marcados, com data atualizada, de volta ao Google, sem confirmação, com falha) e uma linha por mês que teve algo — o mês que não respondeu aparece como "não foi possível consultar o Google Agenda"; com falha, sem confirmação ou mês com erro, a caixa sai no tom de alerta |
| `/admin/anuncio-portal` | Anúncio do Portal | `SUPERADMIN` | mensagem exibida no Portal do Artista |
| `/admin/migrar-arquivos` | Migrar Arquivos | `SUPERADMIN` | job de migração de storage com status |
| `/admin/importar-catalogo` | Importar Catálogo | `SUPERADMIN` | importação do export WordPress (dedupe por `wp_product_id`) |

---

## B. App público — `frontend/apps/public` (visitante anônimo)

Roteador: `apps/public/src/App.tsx`. Em **produção** roda sob o prefixo **`/catalogo`**
(`basename` + `base` do Vite + `frontend/server.js`); em dev roda na raiz.
Todas as telas são **mobile-first** (Princípio VIII).

#### `/catalogo/` — Vitrine (grade do catálogo)
- **Objetivo**: descoberta dos Temas ativos.
- **UX**: `ProductCard` com capa, busca e filtros; **lista de interesse** flutuante
  (`WishlistFloat`) sempre visível. A capa do card vem em **variante** (feature 270): `src` 640 +
  `srcset` 320/480/640 + `sizes` da grade real (`grid-cols-2 sm:3 lg:4`; no celular a coluna real,
  `calc(50vw - 32px)`) — o navegador pede 320/480 no celular e 640 no desktop em vez do original. Na grade de categoria (`large`) o `sizes`
  é o da grade de 2/3 colunas.
- **Voltar sem perder o lugar** (feature 320): busca e categoria no endereço
  (`/catalogo/?q=princesa&categoria=Shows` — dá para copiar o link já filtrado); abrir um tema e
  voltar ("← Voltar ao catálogo" ou o voltar do navegador) devolve a lista igual, com o tema aberto
  à vista. Tema aberto por link direto: "← Voltar ao catálogo" leva ao início.
- **App instalado** (feature 320): faixa fixa "← Voltar ao sistema" no alto das páginas do catálogo
  (não na loja `/v`, cadastro, formulários, avaliação nem NFC); recua tudo o que a pessoa navegou no
  catálogo e volta à tela interna de onde saiu. A cliente no navegador comum não vê a faixa.
- **Busca** (correção 381): procura no nome, nas categorias, nas tags e nos **personagens do elenco**
  do tema, sem diferença de maiúscula nem de acento. "gambá" devolve o Bosque Encantado. Quando o
  tema vem por um personagem e não pelo próprio nome, o card mostra "✦ Com Gambá" (ou "✦ Com Elsa
  (Frozen 1) e mais 1") acima das etiquetas.
- **API**: `GET /api/catalogo`.

#### `/catalogo/categorias` e `/catalogo/categoria/:slug`
- Navegação por categoria com contagem de itens. A página da categoria volta na mesma rolagem, e
  "← Todas as categorias" volta pelo histórico quando a pessoa veio da lista (feature 320).

#### `/catalogo/:slug` — Página do Tema *(feature 185)*
- **UX**:
  - **`ProductGallery`** alternando fotos e vídeos. Vídeo (`VideoPlayer`) toca **automático, mudo
    e em loop**, sem controles nativos por cima do layout; botões próprios de **som** (não
    reinicia o vídeo) e **tela cheia**. A troca entre foto horizontal e vídeo vertical (9:16)
    **anima a altura do container**, sem salto. Vídeo inválido é **ignorado silenciosamente** na
    vitrine (e sinalizado no gerenciador interno).
  - **Quadro da mídia com teto e piso (feature 211)**: o palco vive entre **380px** e
    **`min(62vh, 620px)`**, garantido em CSS (`min-height`/`max-height`), com a foto inteira por
    `object-contain`. Antes só havia teto: retrato alto tomava a tela e paisagem larga virava uma
    tira, cada produto abrindo de um jeito. As duas colunas do grid usam **`min-w-0`** — sem
    isso, `min-width: auto` do item de grid deixava uma foto de arquivo grande espremer a coluna
    do texto (título quebrado, tags empilhadas, botões virando bolinhas).
  - Seção **"Elenco Individual"** (`CharacterGrid` + `CharacterCard`): um card por Personagem
    filho ativo, com foto/preview, nome e **"+ Adicionar à lista"** próprio. Tema sem Personagens
    → a seção **não é renderizada** (sem espaço vazio).
  - **"Adicionar à lista"** no cabeçalho adiciona o **pacote completo** como item único.
  - Botão de **copiar link do Personagem** (alvo de toque corrigido para mobile).
  - Open Graph usa a foto de `position = 0` do Tema.
  - **Miniaturas por largura (feature 270)**: a tira de miniaturas da `ProductGallery` (64px)
    pede `assetUrl(url, { largura: 128 })` em vez do original (antes, abrir um produto com 8
    fotos baixava 8 originais para desenhar 8 quadradinhos); o palco continua no original.
    `CharacterCard` usa `srcset` 320/480/640 como o `ProductCard`. Servidas por
    `/catalogo/midia/t/<largura>/<arquivo>` (ver `docs/01` §3).
- **API**: `GET /api/catalogo/<slug>`.

#### `/catalogo/lista-desejos` — Lista de Interesse
- **UX**: lista persistida em **`localStorage`** (degrada sem quebrar em modo privado/cota);
  revisar itens e **enviar por WhatsApp** (`api.whatsapp.com/send?phone=...&text=...`), com o
  número vindo de `SiteSetting` no payload do catálogo.
- **Feature 348 — código do site**: a visita que chegou com marcador de campanha (`gclid`, `gbraid`,
  `wbraid`, `fbclid`, `gad_campaignid`, `utm_*`) leva, no fim da mensagem, uma linha em branco e
  "Código do site: #XXXXX". O app público guarda os marcadores no `localStorage` (`manto_origem`, 90 dias) no
  primeiro carregamento de qualquer página da vitrine (menos a loja `/v`) e pede o código sem esperar; visita
  sem marcador, storage bloqueado ou servidor fora do ar = a mensagem de sempre. Nada visual muda; conferida em
  390 px.

#### `/cadastro` e `/cadastro/enviado` — Cadastro de Talento
> **Endereço canônico na RAIZ do domínio** (hotfix cadastro-raiz), nos hosts `app.` e `portal.` —
> é o link divulgado às artistas, herdado do formulário Jinja aposentado. O mesmo bundle da
> vitrine atende `/catalogo/cadastro/*` (e-mails de confirmação antigos); o roteador escolhe o
> `basename` pela URL (`apps/public/src/App.tsx`). O upload copia cada arquivo para a memória na
> escolha — imune ao `ERR_UPLOAD_FILE_CHANGED` do Chrome que custou um formulário inteiro.
- **UX**: formulário público de candidatura; `GET /api/cadastro/check-cpf` valida duplicidade em
  tempo real (estrangeiro grava `cpf = NULL`). Cria `Talent` com `status = "pending"`.
- **Confirmação de email (feature 219)**: o campo de e-mail avisa "você quis dizer gmail.com?"
  quando o domínio é um engano conhecido (`hotmail.con` é caso real) — **avisa, não bloqueia**.
  Depois do envio, a tela de sucesso mostra o endereço para releitura e permite **corrigir só ele
  e reenviar**, autenticada pelo par `id` + `verify_token` que veio na resposta. A ordem é
  deliberada: o `Talent` já está gravado quando a confirmação entra em cena, então errar o email
  nunca custa as fotos, o documento e o formulário inteiro.

#### `/cadastro/confirmar/:token` — Confirmação do e-mail (também em `/catalogo/cadastro/confirmar/:token`)
- **UX**: destino do link do email. Confirma ao carregar e carimba `email_verified_at`; o token é
  de uso único, então o segundo clique cai em "Link já utilizado" — tratado como sucesso tardio,
  não como erro. A ficha do talento passa a mostrar "✓ confirmado" ao lado do e-mail.
- **API**: `POST /api/cadastro/confirmar`.

#### `/catalogo/f/pre-contrato` · `/catalogo/f/corporativo` · `/catalogo/f/:formType/enviado`
- **UX**: formulários de pré-contrato com **schema dinâmico** vindo do servidor
  (`FormFieldDefinition`, editável em `/formularios`). Resposta vira `FormResponse` e dispara
  mensagem para o WhatsApp configurado.
- **Feature 348**: com o código do site guardado no navegador (ver lista de desejos), o envio leva
  `origem_codigo` e a mensagem pronta do WhatsApp termina com "Código do site: #XXXXX"; a resposta fica ligada
  ao clique. Sem código, nada muda.

- **Feature 342** (na branch, sem merge): seção "Nota fiscal" no fim dos dois formulários. A caixa "Preciso de nota fiscal" abre "CNPJ ou CPF de quem vai receber a nota" e "E-mail para receber a nota" (já preenchidos com o que a cliente digitou acima), "A empresa retém o ISS da nota?" (só com CNPJ) e "Precisa que algo apareça na nota?". Documento errado avisa ao sair do campo. No interno, o bloco **Dados da nota** ganhou o quadro "A cliente informou no formulário", "E-mail para envio da nota" e "Município do evento" sempre visível (abre com a sugestão do endereço); com a venda sem nota e o formulário pedindo, a tela avisa "A cliente pediu nota fiscal no formulário.". O painel "Notas a emitir" mostra o e-mail da nota e o município. No **Editor de campos**, "Quando aparece" (Sempre / Só quando «campo» for «resposta»), e a lista mostra a condição de cada campo.
- **Hotfix 342b** (27/11): cada formulário tem duas versões de link, `/f/pre-contrato/com-nota` e `/f/pre-contrato/sem-nota` (idem `/f/corporativo/…`). Com nota, a caixa some e as perguntas da nota já aparecem, obrigatórias, com o documento e o e-mail acompanhando o que a cliente digita acima. Sem nota, a seção "Nota fiscal" some. O link sem versão segue com a caixa. A tela **Formulários** mostra "Com nota fiscal" e "Sem nota fiscal" em cada cartão, cada um com Copiar link e Abrir; "Enviar formulário" da conversa lista as quatro versões.

#### `/catalogo/avaliar/:token` — Avaliação da Cliente
- **UX**: link público por token do evento; grava `ClientFeedback`, exibido em
  `/clientes/avaliacoes`.
- **Feature 312**: link de evento cancelado (enviado antes do cancelamento) responde 410 e a página diz "Este evento
  foi cancelado — Não há avaliação a fazer. Qualquer dúvida, fale com a gente.", sem formulário, sem título nem data.
- **Feature 350 — o pós-evento único**: depois de enviar a nota, a tela de agradecimento ganha, abaixo do
  "⭐ Avaliar no Google" (que continua **só para nota 5**, decisão do dono de 17/11), o "Conhece alguém que vai
  fazer festa?" com **💌 Indicar uma amiga** (abre o WhatsApp de quem avaliou com a mensagem pronta: o primeiro
  nome de quem indica e o WhatsApp da Manto; nenhum dado da amiga passa pela Plataforma) e, quando o evento tem
  ficha contratante, o bloco **"Quer ficar por perto?"**: a caixa de novidades (texto exato, desmarcada) ou, para
  quem já recebe, "Você já recebe nossas novidades." com **Não quero mais receber**; e o aniversário — primeiro
  nome, data e a caixa de autorização com o texto exato, separada e desmarcada — e **Salvar minhas escolhas**. O
  erro aparece no campo ("Marque a caixa de autorização para a gente guardar o aniversário."); o que foi salvo
  vai para a ficha com a origem "Pós-evento (página de avaliação)". Conferido em 375 e 320 px.

---

## C. Portal do Artista — React (`frontend/apps/portal`)

SPA mobile-first própria, servida sob `/portal/*`. **Quem acessa:** talento autenticado por
sessão própria (`Talent.password_hash` → `session["talent_id"]`), separada da sessão de staff —
não há papéis dentro do portal. **RBAC:** "é o dono do recurso" — toda tela consome apenas dados
do talento da sessão.

**Onboarding.** Enquanto houver etapa de conta pendente (`pending_steps` de
`GET /api/portal/auth/me`), o `OnboardingGate` serve a etapa **no lugar** do app, em qualquer
rota — não existe URL de onboarding para pular, e um deep link para `/portal/agenda` com senha
pendente cai na mesma trava.

**Shell.** Header com foto/nome (atalho para o perfil) + botão Sair; navegação inferior fixa de
4 abas com contador de pendências em Convites (convites a responder) e Histórico (eventos a
avaliar). Desde a 385 a barra é a mesma `BarraInferior` do app interno (mesmo visual e área
segura) e sai da frente com o teclado aberto. Desde a 399, quem tem cobrança de material ganha uma quinta
aba, "Cobranças", antes do Perfil, com contador das que ainda não receberam "Estou ciente"; quem não tem
cobrança segue com quatro. Alvos de toque ≥44px, nada abaixo de 12px, sem rolagem horizontal de 320px a 430px
(Princípio VIII).

| Rota (React) | Objetivo | UX e vínculos |
|---|---|---|
| `/portal/login` | Entrar com CPF ou e-mail | Links para primeiro acesso e recuperação; erro genérico, sem dizer qual campo errou |
| `/portal/first-access` | Receber senha temporária por e-mail | Confirma com o e-mail mascarado (`jo***@dominio.com`) |
| `/portal/forgot-password` | Pedir link de redefinição | Confirmação neutra — nunca revela se a conta existe |
| `/portal/reset-password/:token` | Definir nova senha pelo link do e-mail | Valida o token antes de mostrar o formulário; checklist de força ao vivo |
| *(gate)* Criar senha | Troca obrigatória no primeiro acesso | Servida pelo `OnboardingGate`, não é rota navegável |
| *(gate)* Termos | Aceite do Termo de Consentimento | Checkbox só libera após rolar o texto até o fim |
| `/portal/agenda` | **Só os próximos eventos** (a seção Histórico saiu na 302) | Dia da semana, **faixa horária** `20:00 às 23:00` (com o dia junto quando o evento vira a meia-noite) e "amanhã"/"em 5 dias"; **Função:** para cargo e **Personagem:** para personagem (302); alerta de alteração com botão **Ciente**; bloco **"Antes do evento"** recolhido, com ensaio, maquiagem e saída — **não existe** quando não há nenhum dos três (302); link para a ficha de figurino **só quando há ficha para aquela pessoa ver** (`has_figurino`, feature 227); lista escalação **não recusada** (aceita, pendente ou sem convite — feature 230). **A 302 removeu daqui a seção Histórico e, com ela, o `RatingLink` que a 229 tinha posto nos itens do histórico**: a causa que a 229 tratava era a duplicação de nome entre duas listas chamadas "Histórico", e agora existe uma só — o contador de "eventos a avaliar" na barra inferior é o caminho. **Feature 303**: evento em confirmação (`em_confirmacao`) mostra "Evento em confirmação — entre em contato com a produção" (`AvisoEmConfirmacao`) como primeira caixa depois do cabeçalho, acima do alerta de alteração; sem botão, não se dispensa, some quando a marca sai, e o texto não cita o motivo. **Feature 315**: o mesmo aviso aparece quando há pedido de cancelamento pendente — do dia ou, num pedido de "todos os dias", do 1º dia da venda —, sem campo novo e sem dizer que é pedido. **Correção 327**: o cartão do **coordenador com convite aceito** ganha "Cliente: <nome>" sob a Função — só o nome, e só depois do aceite (a aba Convites não mostra); o resto do elenco não vê. **Feature 347**: o endereço sai do fim da linha da data ("· endereço") para uma linha própria, depois do "hoje"/"em 3 dias", com ícone de local e alvo de 44px; o toque abre "Abrir endereço" com Google Maps, Apple Mapas e Waze (`EnderecoNoMapa`, o mesmo da página do evento no app interno) |
| `/portal/convites` | Convites de casting pendentes | Botões **Aceitar** / **Recusar** (recusa pede confirmação); alimenta o contador da aba; **faixa horária**, rótulo Função/Personagem e o bloco **"Antes do evento"** iguais aos da Agenda (302) — é onde saber do ensaio muda uma decisão que ainda não foi tomada. **Feature 303**: o aviso "Evento em confirmação — entre em contato com a produção" entra acima do cachê e dos botões, que continuam (o convite segue podendo ser respondido). **Feature 347**: o endereço é tocável, na mesma posição e com o mesmo componente da Agenda (depois do dia relativo, alvo de 44px) — dá para ver onde é antes de aceitar |
| `/portal/historico` | Histórico completo de apresentações — **é o único lugar dele desde a 302** | Somatórios recebido / a receber / total; cachê + deslocamento por evento; link para avaliar via `RatingLink`; rótulo Função/Personagem (302). **Feature 383**: com uma diferença ainda não paga, o selo diz "Pago em parte" e a linha "A receber: R$ X"; os somatórios somam o recebido e o a receber de cada vaga (o cartão da agenda mostra "R$ X recebidos · R$ Y a receber"). A linha mostra **só a data**, sem hora, e a omissão é deliberada: aqui nunca houve horário nenhum, então pôr a faixa significaria acrescentar o horário de **início** de um evento que já aconteceu. **Feature 303**: o aviso "Evento em confirmação" fica abaixo de título e cachê e acima de "Avaliar", fora do bloco do título (que é `truncate`), para quebrar linha em 320 px |
| `/portal/cobrancas` | **Feature 399** — as cobranças de material da pessoa | "Total em aberto" e um cartão por cobrança aprovada: material, o que houve, evento, Valor / Já quitado / Falta, como é quitada, "O que já foi quitado" (desconto em cachê com o evento, ou pagamento direto) e o botão **Estou ciente** (44 px), que vira "Você marcou ciência em …". Sem fotos, sem comprovante e sem nomes da equipe. O desconto também aparece junto do cachê (`DescontoDeMaterial`): no **convite**, "Você recebe" já é o valor com o desconto previsto e a linha diz o valor combinado; na **Agenda** e no **Histórico**, o cachê combinado e, abaixo, "Desconto de R$ X por cobrança de material. Você recebeu R$ Y." Toda linha leva a esta tela |
| `/portal/perfil` | Dados pessoais, **medidas corporais**, PIX e portfólio | Medidas alimentam o módulo de Figurino; até 3 fotos de atuação + links (Vimeo/YouTube) |
| `/portal/fotos-documentos` | Foto de rosto, corpo inteiro, foto do documento (RG/CPF/CNH — card novo da feature 264) e CNH | Preview do arquivo atual antes de substituir (fotos); documento e CNH mostram sucesso apos envio |
| `/portal/eventos/:id/figurino` | Ficha de figurino do papel no evento | **Nome e data do evento no topo** (302) — a ficha abria sem nenhuma referência, e quem tem duas escalações na semana não sabia qual estava vendo; só a data, sem hora, que está no card de onde a pessoa veio. Peças, orientações e fotos; foto vem de `/portal/photo/<file>` (mesma sessão). **Coordenador vê o elenco inteiro** com o nome de quem interpreta cada personagem (feature 227). **Feature 312**: de evento cancelado, "Este evento foi cancelado." no lugar da ficha (a frase é do servidor; quem não está escalado continua lendo "Você não está escalado neste evento.") |
| `/portal/eventos/:id/avaliar` | Avaliar o evento | Etapa 1 nota geral (abaixo de 4 exige comentário); etapa 2 opcional por categoria e por pessoa; janela de 7 dias para avaliar, 30 para editar. Etapa 2 é o **destino padrão** da etapa 1 desde a 232 (rolagem até o bloco), com desvio explícito para quem só quer a nota geral. **Feature 303**: evento cancelado não entra no contador "a avaliar" e a nota é recusada com "Este evento foi cancelado e não recebe avaliação." |
| `/portal/termos` | Reler o termo já aceito | Modo leitura, sem trava nem botão. Desde a 311 diz "Você aceitou este termo em 12 de junho de 2026." (`terms_accepted_at`, horário de São Paulo); a migração para React (191) tinha perdido a data que a Jinja da 091 mostrava |

### C.1 O Jinja do portal acabou — sobrou uma rota

> **Corrigido em 2026-09-22 (feature 302).** Esta seção dizia que as 20 rotas Jinja do portal
> "continuam de pé em paralelo (strangler-fig)". **Não continuam.** Elas foram removidas na fase 2
> da remoção do Jinja (`docs/specs/PLANO_REMOCAO_JINJA.md`), e `app/talent_portal/routes.py` tem hoje
> **82 linhas** definindo uma coisa só. O texto antigo sobreviveu porque ninguém tinha motivo para
> reabrir a seção — e quase virou premissa de uma feature: quatro artefatos da 302 justificavam uma
> linha de regressão com "o Jinja legado tem consultas próprias". É o mesmo mecanismo que causou a
> regressão da **301**: documento velho, obedecido com fidelidade.

A única rota Flask do portal é **`/portal/photo/<caminho>`**. As de login, primeiro acesso, senha,
termos, home, histórico, perfil, mídia, convites, figurino e avaliação não existem mais, e
`app/templates/portal/` está vazio. Várias docstrings do portal ainda citam a "view Jinja legada" —
dívida registrada em `docs/05`.

> `/portal/photo/<file>` **não** é legado a decomissionar: serve as fotos de figurino checando a
> sessão de talento, e o app React depende dela. Por isso ela é um dos filtros do proxy reverso
> de `frontend/server.js` (feature 206) — casada **antes** do mount `/portal`, senão o fallback
> do bundle do portal devolveria `index.html` no lugar da imagem.
>
> **Toda** imagem que o portal exibe tem de sair por aqui, não por `/uploads/<file>`: aquela rota
> é `@login_required` do Flask-Login (sessão de **staff**), e quem está no portal só tem
> `session["talent_id"]` — o `<img>` recebe um 302 para a tela de login do staff e vira ícone
> quebrado. Até a feature 227 as fotos **do próprio talento** (avatar, perfil, fotos &
> documentos, portfólio, tela de avaliação) devolviam o caminho cru e quebravam para 255 dos 259
> talentos; a ficha de figurino já fazia certo desde a 176. A conversão agora é uma função só —
> `portal_ops.portal_photo_url()` — usada por todos os serializadores do portal. Documento de
> talento (`talent_docs`) fica **de fora** de propósito: não está em `PORTAL_PHOTO_SUBFOLDERS`.

O login do portal não tem mais como cair no Jinja: `must_redirect_to_classic` saiu do payload de
`POST /api/portal/auth/login` na 206. Quem tem senha temporária ou termo pendente é guiado pelos
`pending_steps` dentro do próprio React.

**Como o talento chega.** `portal.mantoproducoes.com.br` continua sendo o endereço divulgado, mas
agora aponta para o serviço do frontend: qualquer caminho fora de `/portal` recebe 302 para
`/portal` + o caminho original (ver `01_SISTEMA_E_BANCO.md` §5.2.2). Ou seja,
`portal.mantoproducoes.com.br/` abre a agenda do portal React, e o link de redefinição de senha do
e-mail (`/reset-password/<token>`) chega inteiro em `/portal/reset-password/<token>`.
`app.mantoproducoes.com.br/portal/*` também funciona — é a mesma origem.

---

## D. Vínculos entre módulos (mapa de relações)

```
        Catálogo (Tema)
             │ 1:N
             ▼
    Catálogo (Personagem) ──── figurino_sheet_id ────► Ficha de Figurino
             │                                              │
             │ busca visual (elenco-busca)                  │ vínculo bidirecional
             ▼                                              ▼
   Novo Evento / Elenco  ──── EventRole.figurino_sheet_id ──┘
             │
             ├──► Talento (EventRole.talent_id) ──► Convite ──► Portal do Artista
             ├──► Cliente (EventClient, tipo de relação)
             ├──► Orçamento (orcamento_history_id)
             ├──► Google Calendar (google_event_id / google_html_link)
             ├──► Financeiro: CommissionPayment (venda → comissão do vendedor)
             │                EventPayment / EventInvoice / EventInstallment
             ├──► Gastos (SpecialExpense.event_id)
             ├──► Ensaio (parent_event_id)  ·  Grupo comercial (group_leader_id)
             ├──► Presente 3D (Event3DGift.item_id → Acervo3DItem)  [só event_type='SHOW']
             └──► Feedback da cliente (feedback_token → ClientFeedback)

   Formulário de pré-contrato (FormResponse.event_id)
             └──► Fila de Impressão 3D: idade e nº de aniversariantes lidos direto das
                  respostas da cliente, cruzados com os Personagens contratados

   Catálogo (Tema) ──── marketing_post_temas (N:N) ────► Postagem de Marketing
             │                                                    │ 1:1
             │                                                    ├──► Espaço de Revisão
             │                                                    │    (review_space_id)
             │                                                    └──► Responsável (users)
             └──── MarketingFrequencyGoal.catalog_item_id ────► Meta de Frequência
                       (saúde derivada dos posts publicados do mesmo Tema)
```

Pontos de atenção recorrentes:
1. **Ficha ↔ Personagem é 1:1 por vez** — vincular a partir da Ficha substitui o vínculo antigo.
2. **A busca de elenco só oferece Personagens filhos**, nunca Temas pai (um Tema não é atração
   vendável isoladamente).
3. **`EventRole.character_name` é texto livre** — daí existir o alerta de "personagem sem ficha"
   em `/figurinos` e o fluxo de associação/dispensa.
4. **Presente 3D é exclusivo de evento `SHOW`** — a API recusa o vínculo em qualquer outro tipo,
   e a seção nem aparece na tela do evento (feature 200).
5. **Postagem ↔ Espaço de Revisão é 1:1** (`marketing_posts.review_space_id` é UNIQUE) — a segunda
   tentativa de criar o espaço devolve 400. Excluir a postagem **não** apaga o espaço: materiais e
   comentários da revisão têm vida própria (feature 204).
6. **A meta de frequência não tem estado próprio** — `on_track`/`delayed` é calculado na leitura a
   partir dos posts publicados. Sem `publish_date` o post não conta, daí a data automática ao mover
   o card para "Publicado" (feature 204).

---

## Padrões transversais do app interno

### Espaçamento da página *(auditado em 2026-08-11)*

`AppLayout` renderiza `<main className="min-h-screen">` **sem padding nenhum** — o espaçamento é
responsabilidade de cada página. Quem esquece nasce colado na barra lateral de 256px, e foi o que
aconteceu com seis telas (as duas de Produção de Figurinos e as quatro de Interações Virtuais).

A raiz de toda página é:

```tsx
<div className="mx-auto max-w-<X> space-y-4 p-4 sm:p-6">
```

`p-4 sm:p-6` é o padrão em **57/57** páginas. O `max-w` varia com o conteúdo: `max-w-[1400px]` e
`max-w-6xl` para listas e tabelas, `max-w-5xl` para formulários, `max-w-lg` para telas de um
campo só. **Os ramos de carregamento e de erro levam o mesmo invólucro** — senão o esqueleto
aparece deslocado e a tela "pula" quando os dados chegam.

**Exceção: `/gastos` (feature 314) não tem `max-w`** (`<div className="space-y-4 p-4 sm:p-6">`). O dono pediu
"tem que ocupar a tela inteira, lateralmente", e o teto mais largo da casa (`max-w-[1600px]`) ainda deixaria o
vazio do print num monitor de 1920+. Uma tela sem teto precisa de tabela que cresça e encolha sem `min-w`
(`table-fixed` com uma coluna flexível) e de cartões abaixo de `xl`. Sem isso, a rolagem lateral volta.

### Escolher uma ficha de figurino

Existe **um** componente: `components/FigurinoPicker.tsx`, sobre o `Combobox` do `@manto/ui`.
São 616 fichas (612 com foto): uma lista alfabética é inviável e a escolha é visual por natureza,
então cada resultado traz a miniatura quadrada (Princípio X.2). O `Combobox` já dá filtro
sem acento, teto de 30 resultados, limpar e navegação por teclado — nada disso se reimplementa.

| Onde | Contexto |
|---|---|
| Elenco do evento (`EventDetail/FigurinoSection`) | Vincular a ficha ao cargo |
| `/admin/catalogo` → vincular figurino | Ligar personagem do catálogo à ficha |
| Painel de personagens do tema (3 pontos) | Vincular, reaproveitar em outro tema, criar |
| `/figurinos/producao` → novo pedido | Qual figurino é o conserto (manutenção) |
| `/compras` → novo pedido | Para qual figurino é a compra (opcional) |

Histórico: a 209 criou o `FigurinoSheetPicker` (lista própria), a 215 criou o `FigurinoPicker`
(design system) e a **225d unificou nos dois últimos pontos da tabela, que ainda eram `<select>`
cego**, apagando o `FigurinoSheetPicker`. Duas buscas da mesma coisa com aparências diferentes é
exatamente o que o princípio de consistência proíbe.

**Pegadinha ao testar por script**: no `Combobox` o `role="option"` fica no `<li>`, mas o
`onClick` mora no `<button>` de dentro. `document.querySelector('[role=option]').click()` não
seleciona nada e o campo volta nulo sem erro — use `[role=option] button`.


### Feature 236 (branch `236-cache-por-duracao`, 2026-08-14)

- **`/events/new`**: card do orçamento vinculado ganhou **"Outra (h)"** (≥5) ao lado dos botões
  1–4h — pré-carrega a duração extra do orçamento e mostra o preço de referência; a duração
  escolhida vai para a criação e define os cachês/tetos dos papéis (recalculados no servidor).
- **Detalhe do evento → Elenco (`CastingSection`)**: sem mudança visível (2ª rodada do dono):
  o cachê NASCE VAZIO e nenhuma sugestão é exibida — o valor da régua age só como TETO
  invisível (`cache_cap`), imposto como sempre. Expor a sugestão ancoraria o casting no máximo
  (quem escala pode se escalar).


### Feature 237 (branch `237-solicitar-ficha`, 2026-08-14)

- **`FigurinoPicker` (porta única da busca de ficha)**: rodapé ganhou "Não achou? Solicitar
  ficha" → dialog com o nome pré-preenchido com o texto digitado (novo `onInputValueChange` do
  `Combobox`, que observa sem assumir a busca) + observação; cria pedido tipo "Ficha" e confirma
  na própria tela. O `ElencoBlock` (criação E edição de evento) trocou seu Combobox cru pelo
  picker — o resquício que tinha escapado da unificação da 225d.
- **Produção e Compras**: fila/badge mostram o tipo "Ficha" (rótulo do servidor); filtros do
  tipo = os da manutenção; detalhe de pedido ficha esconde o painel de dinheiro e traz "Ficha
  criada (obrigatória para concluir)" com o próprio picker — concluir sem vínculo é barrado
  pelo servidor.
