# 03 — Histórico de Mutações (índice)

> **Documento vivo — APPEND ONLY.** Cada feature concluída adiciona uma entrada **no topo** da
> seção "Registro", e uma linha **no topo** da tabela do índice. Nunca reescrever entradas antigas
> (elas são o histórico); correções entram como nova entrada referenciando a anterior.
>
> Última atualização: **2026-12-28** · Estado do repositório: pós-**deploy de 28/12/2026 ~16h00**, a pedido do dono
> ("Pode publicar agr"): merge **401-valor-fechado-de-cache** (`41e37578`), head do banco `f401a1b2c3d4`, conferido em
> produção; queda de ~50 s. Receptor de avisos (340) conferido depois do deploy. A equipe ainda não foi avisada.
>
> Antes: **deploy em lote de 23/12/2026 ~01h45**, a pedido do
> dono ("pode publicar e enviar para os grupos"): `lote-2312` → `main` (avanço direto, ponta `686f6f07`), merges
> **395-busca-geral** (`3ea265a5`), **396-folgas-na-agenda** (`b7897af6`), **397-iss-retido-no-comprovante**
> (`7cbff5bc`), **399-cobranca-de-material** (`6d23a0f1`), **400-credito-da-cliente** (`2a3d60a6`) e
> **385b-teclado-no-celular** (`6f9acc48`), mais a **404-politica-de-quem-recebe** (harness). Backend + frontend, três
> migrations aditivas reencadeadas no lote (`f392` → `f397` → `f399` → `f400`); head **`f400a1b2c3d4`**. Ensaio com
> `flask db upgrade` + `seed.py` no espelho do dump de 22/12. Consertos de junção: a prévia da redução desconta o ISS
> retido (397 × 400, `6592666c`); a busca geral encolhe com o teclado aberto e o `verify_385b` passou a mirar nela
> (385b × 395, `61fca6d8`); as dívidas 316 a 320 da 397 viraram 325 a 329. No espelho `manto_lote2312`: `verify_395`
> 36/36, `396` 11/11, `397` 11/11, `399` 18/18, `400` 27/27, `385b` todo verde, `404` 7/7, `306` 67/69 (14b e 20, como
> na `main` antes do lote) e os vizinhos; build das três SPAs limpo em clone novo com `npm ci`. Sondas:
> `/api/busca` 404 → 502 (~01h46m26 a 01h46m50) → 401 em JSON às 01h46m58; pacote novo do frontend
> (`index-pGDAA04L.js`) às 01h47. Falta: crédito real do evento 1555, ISS retido das dez vendas
> (`specs/397-iss-retido-no-comprovante/dados-2026.md`), ver em iPhone e Android de verdade (dívidas 313 e 324). O menu
> do Superadmin foi a 29 itens (o SC-001 da 367 dizia 28).
> Antes: **2026-12-18** · Estado do repositório: pós-**deploy em lote de 18/12/2026 ~16h31**, em horário
> de expediente, a pedido do dono ("Pode publicar agora, por gentileza, porque eu já quero mandar pro pessoal"):
> `lote-1812` → `main` (avanço direto, ponta `a1251884`), merges **374b-dialogo-rola-no-celular** (`ce246db2`),
> **393-vaga-fantasma-caixa** (`18ff00c2`), **394-luminaria-abertura-e-videos-recolhidos** (`8e8e2043`),
> **389-fotos-da-luminaria** (`7ff4ec17`), **390-mesmo-personagem** (`c315c99a`), **391-horarios-separados**
> (`873fe657`) e **392-avisar-grupo** (`515dd4e2`). Backend + frontend, migration aditiva; head **`f392a1b2c3d4`**.
> O git juntou tudo sem conflito de código (só `docs/03`, `docs/decisoes/README.md`, índice de specs e
> `.specify/feature.json`), mas a junção 389 × 394 não compilava: a 389 levou as classes de botão da página da
> luminária para `components/nfc/estilo.ts` e a 394 usa `BOTAO_BASE` no botão "Ativar o som" — o `tsc` do public
> parava (TS2304) e o build do `manto-frontend` cairia; consertado com um import (`a1251884`). No lote mesclado, no
> espelho `manto_lote1812`: `verify_389` 17/17, `verify_390` 9/9, `verify_391` 13/13, `verify_392` 9/9, `verify_393`
> 7/7, `verify_339` 37/37, `verify_374` 27/27, `verify_385` 39/39; typecheck e build das três SPAs limpos; `ruff`
> sem aviso novo; telas conferidas em 390 px (evento, calculadora, `/3d/tags` e os quatro estados da `/nfc/<code>`,
> com vídeo de teste e Drive simulado). Sondas: `/api/formularios/comum/schema` 502 de ~16h32m10 a ~16h33m25 e JSON
> desde 16h33m30; `GET /api/events/1/aviso-grupo` 401 em JSON (antes 404: rota nova no ar); pacote novo do frontend
> (`index-CJElKKWl.js`); `manto-avisos` `/health/banco` 200. Falta: remover a vaga 5195 do evento 1407, pasta real
> de fotos na luminária num Android e num iPhone (dívida 301), abertura num iPhone de verdade.
> Antes: pós-**deploy de 16/12/2026 ~02h35**, a pedido do dono
> ("Podemos publicar a 385"): merge `c77f7861` (`publica-385` → `main`), **385-barra-inferior-celular em produção**.
> Só frontend, sem migration e sem queda; head segue **`f383a1b2c3d4`**. Conflito só em docs (`docs/03`, `docs/05`,
> índice de specs regerado) e no `.specify/feature.json`. No resultado mesclado: `verify_385` verde e typecheck das
> três SPAs limpo. Sondas: pacote novo do frontend às 02h36m50 (`index-DSBqeC_C.js`, com `--barra-inferior`),
> `/api/formularios/comum/schema` em JSON, `manto-avisos` `/health/banco` 200. As premissas do atalho por papel
> foram como estavam na spec; falta conferir num iPhone (dívida 289) e avisar a equipe.
> Antes: pós-**deploy em lote de 15/12/2026 ~10h20**, fora da
> janela, a pedido do dono ("a gente pode fazer o push agora sim"; ele avisou a equipe da queda de ~1 min): `lote-1512`
> → `main` (avanço direto, ponta `f5752372`), merges **387-checkbox-bv-recorrente** (`de916c53`) e
> **388-datas-das-parcelas** (`f5752372`; conflito só no `docs/03`, as duas entradas mantidas). Backend + frontend,
> sem migration; head segue **`f383a1b2c3d4`**. No lote mesclado: `verify_387` 7/7 e `verify_388` 7/7 no espelho
> `manto_387`, typecheck das três SPAs e `ruff check` limpos. Sondas: `/api/formularios/comum/schema` HTML às
> 10h21m53 (troca de container) e JSON às 10h22m14; `manto-avisos` `/health/banco` 200. A 385 (barra de baixo no
> celular) ficou fora: premissas do atalho por papel ainda sem o OK do dono.
> Antes: pós-**deploy de 10/12/2026 ~13h30**, a pedido do dono
> ("Bora publicar ja agora rapidinho"): merge `f43c1444` (`publica-383` → `main`), backend + frontend, head
> **`f383a1b2c3d4`**. **383-diferenca-cache-pago em produção.** Sondas: `POST /api/financeiro/diferencas-de-cache/1/aprovar`
> 401 em JSON (antes 404: rota nova no ar), `/api/formularios/comum/schema` 200, `manto-avisos` `/health/banco` 200;
> 502 de ~13h31m36 a ~13h31m55. Os acertos de 03 a 05/12 foram lançados logo depois pela regra nova (registro na 383).
> Antes: estado do repositório pós-**deploy de 09/12/2026 ~23h27**, a pedido do
> dono ("Pode publicar"): merge `424a2333` (`publica-374` → `main`), backend + frontend, head **`f374a1b2c3d4`**
> (a migration da 374 foi reencadeada sobre `f382a1b2c3d4`). **374-calculadora-hora-extra em produção**: hora
> extra no dia do evento. Sondas: `POST /api/orcamento/hora-extra/previa` 401 em JSON (rota nova no ar),
> `/api/formularios/comum/schema` 200, `manto-avisos` `/health/banco` 200. A equipe ainda não foi avisada, e
> nenhuma hora extra real foi feita (dívida 288). O merge levou junto o que já estava na `main`: 382 (~23h17) e
> o lote 365b + 381 + 384 (~23h26, de outra sessão; registro logo abaixo).
> Antes, no mesmo dia: pós-**deploy em lote de 09/12/2026 ~23h26**, a
> pedido do dono ("Pode fazer os pushs que precisa"), num push só (`lote-0912` → `main`, avanço direto, ponta
> `cb2163ae`), na ordem dos merges: **384-bv-duplicado-acrescimos** (merge `9e18025c`; `verify_384` 5/5),
> **381-busca-por-personagem** (merge `d207a8a0`; `verify_381` 8/8) e **365b-fotos-conferidas** (merge
> `cb2163ae`; `verify_365b` 8/8). Backend + frontend, sem migration; head em produção segue **`f382a1b2c3d4`**.
> Os três verifies rodaram no lote mesclado, no espelho `manto_365b_lote0912` (cópia do `manto_382`, já em
> `f382a1b2c3d4`); typecheck das três SPAs limpo e `ruff check` limpo nos arquivos tocados. As telas não foram
> reabertas no lote: os merges não tiveram conflito fora de `docs/`. Produção: backend fora de ~23h26m05 a
> ~23h26m44 (502 da troca de container); depois, `/api/catalogo` em JSON 200 já com `personagens` em cada tema,
> `/api/formularios/comum/schema` 200, `manto-avisos` 200 e bundle novo do frontend. Falta um Superadmin clicar
> em "Recuperar fotos" para a 365b gravar as fotos conferidas. Fora do lote: **374**, que outra sessão publicou
> em seguida, por cima deste lote (merge `424a2333`, 23h27; o registro dela vem à parte), e **379** e **380**
> (em espera, a pedido do dono).
> Antes, no mesmo dia: **deploy de 09/12/2026 ~23h17**, a pedido do
> dono ("Pode subir pfv"): merge `0bf276d7` (`publica-382` → `main`), backend + frontend, head **`f382a1b2c3d4`**.
> Sondas: `/api/cartao/cotacao` 401 em JSON (rota nova no ar), `/api/formularios/comum/schema` 200,
> `manto-avisos` `/health/banco` 200. A chave `INFINITEPAY_API_KEY` foi cadastrada pelo dono antes do push
> ("Save only") e entrou com este deploy; **o primeiro link real ainda não foi feito** (dívida 282) e a equipe
> não foi avisada.
> Na branch, no mesmo dia: **382-cotacao-e-link-de-cartao, Entrega 2** (link de cartão gerado na
> venda, com o pagamento lançado sozinho; migration `f382a1b2c3d4`) **PRONTA NA BRANCH, sem push**:
> `verify_382_link` 16/16 no espelho `manto_382`, com a InfinitePay dublada; `verify_382` 11/11, `verify_340`
> 64/64, `verify_310` 652/652 e `verify_318` 37/37; typecheck das três SPAs limpo; tela aberta a 375 px e a
> 1280 px. **Nada foi exercitado contra a InfinitePay de verdade**: falta o dono gerar a chave de API e fazer o
> primeiro link real (dívida 282). Produção não mudou.
> Antes, no mesmo dia: **Entrega 1** (cotação do cartão, sem link;
> sem migration) **PRONTA NA BRANCH, sem push**: `verify_382` 11/11 no espelho `manto_382`, typecheck das três
> SPAs limpo, `ruff check` sem erro novo, telas abertas a 390 px e a 1280 px. O dono conferiu a conta no app da
> InfinitePay (R$ 2.000,00 em 1x e 12x) e a parcela passou a arredondar para cima; falta um segundo valor (dívida
> 279). A Entrega 2 (link na venda) está só especificada. Produção não mudou.
> Antes: **2026-12-07** · Estado do repositório: pós-**deploy de 07/12/2026 ~11h41**, a pedido do
> dono ("Tem dois pushs pendentes acho, podemos fazer rapidamente?"), num push só (`lote-0712b` → `main`, avanço
> direto, ponta `32746a25`): **377-renomear-personagem** (merge `64cb1b81`; `verify_377` 4/4 no espelho
> `manto_377`) e **378-csv-pix-cora** (merge `32746a25`; `verify_378` 8/8 no espelho `manto_378`). Só frontend,
> sem migration e sem queda; head em produção segue **`f376a1b2c3d4`**. Typecheck das três SPAs limpo no lote
> mesclado; os arquivos de tela são idênticos aos das branches, onde as telas foram abertas, e não foram
> reabertos no lote. Produção conferida: bundle novo no ar às 11h41 com os dois textos, `/api/` em JSON 200 e
> `manto-avisos` 200. Não conferido: um upload de verdade do CSV no Cora.
> Antes, no mesmo dia: **deploy em lote de 07/12/2026 ~05h46**, a
> pedido do dono ("Pode mandar bala. Pushar e enviar pro povo."), num push só (`lote-0712` → `main`, avanço
> direto, ponta `fbc6cffb`), antes de a equipe chegar, na ordem dos merges: **368-cache-alterado-no-banco** (merge
> `89918217`; `verify_368` 11/11; migration **`f368a1b2c3d4`**), **369-frentes-por-ocasiao** (merge `31529221`;
> `verify_369` 8/8; migration **`f369a1b2c3d4`**), **375-cliente-nao-informou-horario** (merge `ea8965e1`;
> `verify_375` 18/18; sem migration) e **363b-sabado-eventual + 376-ponto-justificativa-lembretes** (merge
> `1beeb3f0`; `verify_363b` 12/12, `verify_376` 22/22 e `verify_363` 31/31; migration **`f376a1b2c3d4`**).
> As três migrations nasceram sobre `f363a1b2c3d4` e foram postas em fila no lote: **f363 → f368 → f369 → f376**;
> head em produção **`f376a1b2c3d4`**. Ensaio na ordem real (`flask db upgrade && python seed.py`) no espelho
> `manto_lote0712` (dump de produção de 07/12 02h). Regressão no lote mesclado: `verify_332` 17/17, `348` 16/16,
> `339` 37/37, `356` 12/12, `362` 10/10, `370` 6/6, `367` verde, `345` 64/64, `345b` 32/32, `349` 18/18 e `351`
> 83/83 (o cenário 16.1 passou a contar as sete frentes da 369, commit `77f0587f`); typecheck das três SPAs limpo;
> `ruff check` sem erro novo; telas do lote abertas a 390 px e a 1280 px no espelho `manto_lote0712b`. Dívidas
> renumeradas no lote: a 369 ficou com **276 e 277** e a 375 com a **278** (a 372 já tinha 269 e 270; a 363b ficou
> com a 271 e a 376 com 272 a 275). Fora do lote: **371** (conectar o WhatsApp), que espera os passos do dono na
> Meta; quando subir, a migration dela reencadeia sobre `f376a1b2c3d4`.
> Antes: **2026-12-05** · **372-loja-novas-datas-em-breve** (a loja `alo.*` entre uma edição e
> outra: "Novas datas em breve", Instagram e a edição de Natal como encerrada; só frontend, sem migration) **EM
> PRODUÇÃO desde 05/12/2026 ~18h45**, a pedido do dono ("Pode fechar a página por enquanto"): troca sem queda.
> No mesmo dia, em produção: campanha `papai-noel` pausada, venda de teste do dono (pedido 9) desfeita e o
> anúncio da Meta pausado. Head segue **`f363a1b2c3d4`**.
> Antes: **2026-12-01** · **370-exportar-elenco-cache-whatsapp** (WhatsApp e Cachê no "Exportar
> elenco"; só tela, sem migration) **EM PRODUÇÃO desde 01/12/2026 ~14h15**, de dia, a pedido do dono ("Publica
> esse rapidamente"): só frontend e docs, troca sem queda. `verify_370` 6/6 no `manto_363b`. Head segue
> **`f363a1b2c3d4`**.
> Antes: **2026-12-01** · Estado do repositório: pós-**deploy em lote de 01/12/2026 ~03h02**, a
> pedido do dono ("Pode subir"), num push só, na ordem dos merges: **363-ponto-digital** (merge `f73f7f6f`;
> `verify_363` 31/31; migration **`f363a1b2c3d4`**, aditiva), **367-menu-e-inicio** (merge `00a3ceb2`;
> `verify_367` verde, 47 conferências e 256 pessoas na matriz), **365-catalogo-e-licenca-juntos** (merge
> `2dce3339`; `verify_365` 13/13), **362-coral-terceirizado** (merge `418b9902`; `verify_362` 10/10) e
> **359-docs-vault-obsidian** (merge `361ff3af`; `verify_359` 13/13). Verifies rodados no lote já mesclado, no
> espelho `manto_363b` (dump de produção de 30/11 02h + `f363a1b2c3d4`); typecheck das três SPAs limpo; `ruff
> check` sem erro novo; telas abertas no lote (menu, Início, catálogo com a visão Licença, coral na calculadora,
> RH) e de novo em produção depois do deploy. Head em produção: **`f363a1b2c3d4`**.
> No merge: o menu ficou com o arquivo da 367 e a aba "Temas" do Marketing saiu para o Superadmin (365); o que
> entrou no `docs/04` desde 19/11 foi para o vault (`regras-de-negocio/rh.md` novo, linhas de 317c, 360, 363 e 365
> em `demais-dominios.md`, parágrafo da 356 em `agenda-e-eventos.md`); a decisão da 362 virou nota e as notas da
> 363 e da 367 entraram no índice de decisões. Dívidas renumeradas: 365 → 262–265, 362 → 266, 359 → 267–268.
> Depende do dono: o ponto (363) só funciona depois de ele definir a sede em `/rh/configuracao` e a jornada de
> cada pessoa, e a localização ainda não foi conferida em aparelho (dívida 250); as fotos da 365 só voltam quando
> alguém clicar "Recuperar fotos" na visão Personagens do gerenciador do catálogo.
> Antes: **2026-11-30** · **366-ficha-figurino-margem-segura** (a ficha de figurino imprime inteira
> com qualquer margem; só template, sem migration) **EM PRODUÇÃO desde 30/11/2026 ~15h31** (merge `2e1609ad`, de
> dia, a pedido do dono: "Publica agora, por favor"; `verify_366` 7/7). Head segue **`f364a1b2c3d4`**.
> Antes: **2026-11-27** · **364-gravar-conferido-no-catalogo** (a conferência de personagens passa a
> ser gravada no catálogo; migration `f364a1b2c3d4`, aditiva) **EM PRODUÇÃO desde 27/11/2026 ~01h30** (merge
> `a3df9461`; `verify_364` 10/10) e **gravação feita em produção às ~01h35**: 352 itens, 904 personagens criados e
> 25 fichas ligadas, sem falhas. Head: **`f364a1b2c3d4`**.
> Antes: **2026-11-27** · **342b-formulario-com-e-sem-nota** (cada formulário público com um link com nota
> e outro sem nota; a cliente não escolhe a nota; sem migration) **EM PRODUÇÃO desde 27/11/2026 ~00h29** (merge
> `59efebeb`, a pedido do dono: "já pode subir quando terminar"; sonda: versão inválida → 404). Head segue
> **`f360a1b2c3d4`**. Antes: **2026-11-24** · **360-conferencia-de-personagens** (a leitura das fotos do catálogo passa a ser
> conferida dentro do sistema; migration `f360a1b2c3d4`, aditiva) **EM PRODUÇÃO desde 24/11/2026 ~16h42** (merge
> `096cd33e`, a pedido do dono: "Publicar agora"; `verify_360` 18/18 no espelho `manto_360` do dump de 24/11 02h;
> leitura carregada em produção: 356 itens e 717 personagens). Head: **`f360a1b2c3d4`**. Antes: **2026-11-24** · **345c-origem-por-botao** (origem do tema por botão em "Temas e
> licença"; só frontend, sem migration) **EM PRODUÇÃO desde 24/11/2026 (tarde)**, a pedido do dono.
> Antes: **2026-11-23** · Estado do repositório: pós-**deploy em lote de 23/11/2026 (~19h06)**, a
> pedido do dono ("bora publicar e comunicar a equipe"), num push só, na ordem dos merges:
> **355-luminaria-anuncia-papai-noel** (`verify_355` 15/15), **356-cache-nao-se-perde** (`verify_356` 12/12),
> **357-diretor-criativo** (harness, sem código do app) e **317c-vinculo-por-tema** (`verify_317c` 11/11,
> `verify_317b` 12/12, `verify_317` 36/36), no banco descartável `manto_lote` restaurado do dump de 19/11 02h
> (o mais recente em `backups/`). Sem migration; head segue `f353a1b2c3d4`. As dívidas da 317c viraram 242 e
> 243 (a 356 já usava 239 e 240). Regressão verde: 339, 344, 341b, 341c, 310 e 349; a 322 fica em 28/29 porque
> o cenário 15 supõe que nenhuma vaga anterior ao teste tem marca, o que deixou de valer com a 322 em uso.
> A auditoria da 317c no mesmo banco aponta os dois vínculos esperados (944 → 1488 e 965 → 1525). A 358
> (folha de jan-mai/2026) segue na branch: é proposta de correção de dados e espera a decisão do dono.
> Antes: **2026-11-23** · **317c-vinculo-por-tema** (correção dos contratos da ClickSign, sem
> migration) **pronta na branch, sem merge** (`verify_317c` 11/11, `verify_317b` 12/12, `verify_317` 36/36, no
> espelho `manto_317c` do dump de 19/11). Antes: **2026-11-19** · **341c-horario-indisponivel** (ajuste da loja, sem migration)
> Antes: **2026-11-19** · **355-luminaria-anuncia-papai-noel** (cartão do Papai Noel no
> menu da tag NFC até 06/12 + origem `luminaria` na loja; sem migration) **pronta, sem push**
> (`verify_355` 15/15, regressão `verify_344` 57/57). Antes: **2026-11-19** · **341c-horario-indisponivel** (ajuste da loja, sem migration)
> **EM PRODUÇÃO desde 19/11/2026 ~11h58** (merge `556ab3ad`, a pedido do dono: "Publica agora"). Antes: **2026-11-17** · Estado do repositório: pós-**deploy em lote de 17/11/2026 (~22h52)**, a
> pedido do dono ("bora fazer os pushs"), num push só, na ordem dos merges: **256b-relatorio-de-marketing**
> (`verify_256b` 7/7), **347-endereco-abre-no-mapa** (`verify_347` 7/7), **352-fornecedores-gastos-extras**
> (`verify_352` 11/11) e **353-gasto-extra-parcelado** (`verify_353` 11/11), no banco descartável `manto_lote`
> restaurado do dump de 17/11 02h. A migration da 352 foi reencadeada sobre `a351b0c1d2e3`; head nova:
> **`f353a1b2c3d4`**. Regressão verde: 314, 319, 256, 345, 345b, 348, 349 e 351; a 350 só acusa a head nova
> (19/20) e a 331 fica em 8/10 por falta de cachê atrasado no dump (igual com o código da `main`).
> Antes: **2026-11-17** · pós-**deploy da 354-politica-de-privacidade
> (17/11/2026 ~21h05)**, a pedido do dono ("Pode publicar"): só `frontend/` e docs, sem queda do backend. É a URL
> de política que o app "Manto Plataforma" da Meta exige para publicar; o CRM foi ligado no número de teste no
> mesmo dia (~20h40, variáveis no painel do Render, sem commit). Antes: **2026-11-17** · pós-**deploy em lote de 17/11/2026 (~19h05)**, a
> pedido do dono ("pode publicar 19h"), num push só, na ordem dos merges: **345b-google-na-rotina**
> (`verify_345b.py` 32/32), **348-origem-completa** (`verify_348` 16/16), **349-comercial-mede-e-fecha**
> (`verify_349` 18/18), **350-base-autorizada** (`verify_350` 20/20), **351-painel-atribuido** (`verify_351` 83/83) e o
> hotfix **190b-data-da-venda-um-dia-antes**. As quatro migrations nasceram todas sobre `d334b2c4e6f8` e foram
> **encadeadas em fila**: `d334b2c4e6f8` → `a348c0d1e2f3` → `a349c0e1f2a3` → `a350b1c2d3e4` → `a351b0c1d2e3` (head).
> Ensaio de `flask db upgrade && python seed.py` num banco descartável do dump de 17/11 02h; regressões `verify_345`
> 64/64, `325` 22/22, `328` 24/24, `330` 29/29, `332` 17/17, `333` 15/15, `334` 12/12, `335` 9/9, `339` 37/37,
> `342` 19/19, `344` 57/57, `256` 12/12; typecheck das três SPAs limpo; telas abertas no lote (detalhe do evento com a
> data da venda, Painel e Desempenho de marketing por frente). **O lote achou dois defeitos de integração**, que as
> branches separadas não viam: (1) a coluna `calendar_events.frente` da 348 fazia o `GROUP BY "frente"` do resumo por
> frente (`comando_ops`) agrupar pela coluna e quebrar (GroupingError no Desempenho e na rotina) — o apelido virou
> `frente_da_venda`; (2) a 350 recusa modelo de marketing sem aceite, e os verifies 325/328 mandavam um modelo de
> marketing — o dublê passou a utilidade. Conflitos resolvidos: imports de `aviso_ops`/`instagram_ops` (348 + 349 +
> 350), o `Linha` do funil (349 × 351: os campos da 351 vêm antes, porque o `_SQL_POR_ANUNCIO` só traz até eles),
> `montar_entrada` do diário (345b × 351: a linha de base da 351 entra no montar, a gravação fica com quem chama) e
> os docs; a conversa inexistente no `POST /api/events` sai **400** pela validação da 348 (era 422 na 349). Dívidas
> renumeradas: 348 mantém 218–221; 349 → 222–224; 350 → 225–230; 351 → 231–235. A troca de `atribuir_vendas` para
> o `conversa_id` da 348 ficou para depois (dívida 231): sem o CRM ligado não há conversa ligada a evento. Antes:
> **2026-11-16** · Estado do repositório: pós-**deploy em lote de 16/11/2026 (~22h10)**, a
> pedido do dono ("Bora fazer pushs, inclusive do CRM"), num push só, na ordem dos merges:
> **346-figurino-sem-evento-passado** (`verify_346.py` 7/7), **345-marketing-integrado** (`verify_345.py` 64/64,
> `verify_256.py` 12/12) e o **CRM próprio, 325 a 335** (um merge só da `335-crm-linha-do-tempo`, que contém as
> sete: `verify_325` 22/22, `328` 24/24, `330` 29/29, `332` 17/17, `333` 15/15, `334` 12/12, `335` 9/9). O CRM
> entra **desligado**: sem as variáveis `WHATSAPP_*`, `INSTAGRAM_*` e `WEB_PUSH_VAPID_*` no Render o webhook
> responde 404 e o menu Conversas não aparece. As seis migrations do CRM desciam de `d323b5a1c0e7` e foram
> **encadeadas depois da 345** (`21a9a7ca`): `e344a1b2c3d4` → `f345c0a1b2d3` → `e325a7c1d9f2` → `f328b2d4e6a1` →
> `a330c4e8f1b2` → `b332d5f7a9c1` → `c333e1a5b7d9` → `d334b2c4e6f8` — onde as entradas abaixo dizem "sobre
> `d323b5a1c0e7`", vale esta cadeia; a 329 (NFS-e, em espera) reencadeia sobre `d334b2c4e6f8` quando entrar.
> Ensaio de `flask db upgrade && python seed.py` num banco descartável do dump de 16/11 02h; regressões
> `verify_310` 652/652, `341b` 14/14, `344` 57/57, `342` 19/19, `339` 37/37, `338` 12/12; typecheck das três SPAs
> limpo; telas abertas no lote (ficha da cliente com Novidades + Linha do tempo, novo evento a partir do
> orçamento, Desempenho por frente, Conversas desligado). No merge do CRM, doze conflitos: `app/__init__.py`
> (as threads da caixa de avisos da 340 e da varredura do WhatsApp ficam as duas), `client_ops.client_metrics`
> (origens "loja" da 344 e "conversa" da 333 juntas), `desempenho_ops` (constantes da 334 + colunas da 345),
> `notificacoes_ops` (kinds da 339 e da 328), quatro telas (`clientes.ts`, `ClientDetailPage`, `ClientsListPage`,
> `EventCreatePage`: a cliente do orçamento da conversa entra antes do `elencoComOrcamento` da main) e os docs.
> `requirements.txt` ganha `cryptography==46.0.7` (332). **O merge deixou as dívidas 186–191 com número repetido
> no `docs/05`** (as da 331/342 e as do CRM): ver o aviso no topo daquela tabela. Ficam fora: a 329 e a 343 (só
> spec). Antes: **2026-11-16** · **344-loja-visitas-e-privacidade** (migration `e344a1b2c3d4`) e
> **341b-chamadas-a-cada-15-min** (sem migration) **EM PRODUÇÃO desde 16/11/2026 ~20h27**, num push só
> (`cdfaf3ed`, a pedido do dono: "Publica a 344"); Pixel da Meta da loja ligado nas Configurações
> (`3118233441678985`, o mesmo do site). Antes: **2026-11-11** · **310b-link-de-pagamento-longo** (hotfix da 310, migration
> `f310b2a4c6e8`) **EM PRODUÇÃO desde 11/11/2026 ~03h40** (merge `39dd2613`, a pedido do dono: "Pode
> publicar"). Antes: **2026-11-10** · Estado do repositório: pós-**deploy em lote de 10/11/2026 (~21h10)**, a
> pedido do dono ("pode fazer agora mesmo", com a loja no ar e antes das 23h da R-20), num push só, na ordem dos
> merges: **337-figurino-sem-foto** (só tela), **338-comissao-vendedor-educamanto** (`verify_338.py` 12/12),
> **339-evento-mudou-avisa-casting** (`verify_339.py` 37/37), **340-caixa-de-avisos** (serviço novo `manto-avisos`;
> `verify_340.py` 64/64), **341-papai-noel-para-todos** (`verify_341.py` 20/20) e **342-nota-nasce-com-dados**
> (`verify_342.py` 19/19; `verify_323.py` 15/15). As cinco migrations desciam de `d323b5a1c0e7` e foram
> **encadeadas no merge** (`55bb108c`): `d323b5a1c0e7` → `d338c5a9e2b1` → `e339a7c1b2d4` → `e340c1a2b3d4` →
> `e341a1b2c3d4` → `d342a7c1e9f3` — onde as entradas abaixo dizem "sobre `d323b5a1c0e7`", vale esta cadeia; o CRM
> (325–335) e a 329 reencadeiam sobre `d342a7c1e9f3` quando entrarem. Ensaio de `flask db upgrade && python seed.py`
> num banco descartável do dump de 10/11 02h; `verify_310` 652/652 na terceira rodada (as duas primeiras, 23 falhas da
> dívida 206). No merge da 342 sobre a 338, `update_comercial` (`app/api/agenda_write.py`) soma as duas validações
> (comissão do vendedor e documento da nota). Ficam fora: o CRM próprio e a NFS-e (329) — antes dele pós-**deploy em
> lote de 03/11/2026 (~20h)**, a
> pedido do dono, fora do horário, num push só, na ordem dos merges, todos sem migration:
> **239c-coordenador-pre-escalado-com-orcamento** (o coordenador escolhido na criação vale também com orçamento;
> `verify_239c.py` 7/7), **324-config-precos-legivel** (Configuração de Preços legível, só tela),
> **326-novo-evento-cliente-e-orcamento** (Novo evento: nome da cliente fica, telefone com máscara, bloco Orçamento;
> data de nascimento certa na ficha do talento; `verify_326.py` 6/6), **327-cliente-para-coordenador** (o
> coordenador vê a cliente no portal depois de aceitar; `verify_327.py` 14/14) e **331-atrasados-na-planilha** (o
> que ficou em aberto vem para o mês atual da Planilha de Pagamentos; `verify_331.py` 10/10; dívidas 186–188).
> Ficam fora, a pedido do dono: o CRM próprio (325, 328, 330, 332) e a NFS-e (329) — antes dele pós-**deploy em
> lote de 29/10/2026 (~03h35)**, a
> pedido do dono, fora do horário, num push só, na ordem dos merges: **309b-visita-magica-30-minutos** (sem migration;
> a Visita Mágica no orçamento diz "visita de até 30 minutos" e o que inclui; `verify_309b.py` 10/10),
> **323-nota-pedida-ao-superadmin** (migration `d323b5a1c0e7`, aditiva, sobre `c322a7e1b9d4`; o chip "Precisa de
> nota fiscal" pede a nota com os dados da emissão e avisa o Superadmin por e-mail e na Home; `verify_323.py` 15/15)
> e **321-novidades-para-a-equipe** (harness: `scripts/novidades.py`, gancho `pre-push` e skill `manto-novidades`;
> nada muda no sistema) — antes dele pós-correção **317b-ligacao-de-contratos** (sem
> migration; **EM PRODUÇÃO desde 28/10/2026, de madrugada**, a pedido do dono, logo depois da 322 — o contrato da
> ClickSign acha a venda também pelo telefone a um dia, pelo formulário ligado, pelo e-mail e pela palavra do tema; a
> venda cancelada certa liga e o envelope cancelado sem venda sai de "A conferir": 57 → 16 na simulação desde 01/06;
> `verify_317b.py` 12/12, `verify_317.py` 36/36; dívida 175) — antes dela pós-feature **322-o-que-o-casting-fecha**
> (**EM PRODUÇÃO desde 28/10/2026 ~03h25**, a pedido do dono, fora do horário; migration `c322a7e1b9d4`, aditiva; o casting vê o tipo vendido de cada personagem, a vaga de Maquiador nasce com a
> maquiagem, as vagas do sistema e as escalas do comercial ganham marca discreta, e a maquiagem só muda
> pelo superadmin depois que o evento existe; `verify_322.py` 29/29 depois do converge; dívidas 172–174) — antes
> dela pós-feature **320-voltar-sem-perder-o-lugar** (sem
> migration; **EM PRODUÇÃO desde 27/10/2026 ~19h10**, a pedido do dono, logo depois da 314 — catálogo e banco de talentos
> voltam no mesmo ponto, com busca e filtros no endereço; todo arquivo do interno abre num visualizador com "Voltar" e
> "Baixar", e o app da Tela de Início do iPhone não prende mais; `verify_320.py` 12/12; dívidas 168–171) — antes dela
> pós-feature **314-gastos-extras-filtros** (sem
> migration; **EM PRODUÇÃO desde 27/10/2026 ~19h**, a pedido do dono, fora do horário — a `/gastos` na tela inteira,
> sem rolagem lateral, com a situação de cada gasto vinda do servidor, "Pagos" e "Rejeitados" recolhidos e filtros como
> em Pagamentos; `verify_314.py` 8/8) — antes dela pós-**deploy em lote de 23/10/2026 (~19h)**, a pedido
> do dono, num push só, na ordem dos merges: **316b-guia-de-texto** (constituição v3.1.0, Princípio XV; só
> documentação), **319-aviso-gasto-extra** (o e-mail de gasto extra diz o que é na notificação), **315-pedido-de-cancelamento**
> (migration `d8b4e15f2c31`), **317-contratos-clicksign** (migration `d3c7a1e5b317`; desligada até o
> `CLICKSIGN_ACCESS_TOKEN` entrar no Render), **318-pix-recebido-por-email** (migration `d318a4c9e2b7`; liga em
> `/pix` depois de cadastrar as contas) e **310-pagamento-loja-virtual** (migration `e8b4a1c7d310`; interruptor nasce
> desligado; `MANTO_PROXY_SECRET` nos dois serviços antes de ligar). As quatro migrations desciam de `c5d2f7a9e306` e
> foram reencadeadas `c5d2f7a9e306 → d8b4e15f2c31 → d3c7a1e5b317 → d318a4c9e2b7 → e8b4a1c7d310` (uma cabeça só),
> ensaiadas no dump de produção de 23/10 02:00 (`flask db upgrade` + `seed.py`). Dívidas renumeradas no `docs/05`:
> 317 → 151–156, 318 → 157–161, 310 → 162–164 — antes do lote pós-correção
> **316-tom-dos-textos** (sem migration; **EM PRODUÇÃO desde 22/10/2026 ~10:36** pelo merge `9e8ee232`, a pedido
> do dono, em horário comercial — revisão de português e tom em todas as superfícies: 505 trocas de texto visível em
> 168 arquivos, só texto; sem verify, typecheck verde e telas abertas; bundle novo `index-DKBwlFhg.js` conferido) — antes
> dela pós-feature
> **313-desconto-e-pix-na-calculadora** (sem migration; **EM PRODUÇÃO desde 22/10/2026 ~04:58**, a pedido do dono,
> fora do horário — o desconto negociado e o PIX que vale o maior na calculadora, a ordem da conta da Q7 no orçamento
> novo, o evento com o cheio e a venda; `verify_313.py` 18/18) — antes dela pós-feature
> **312-cancelado-fora-das-listas** (sem migration; **EM PRODUÇÃO desde 21/10/2026 ~18:20**, a pedido do dono, logo
> depois do deploy da 185b e da 299b — o cancelado sai de toda lista e
> só se vê na página de Cancelamentos, no card do período e na tela dele, que fica só para consulta; `verify_312.py`
> 27/27) — antes dela pós-correções
> **185b-tags-por-virgula** e **299b-cobranca-a-qualquer-momento** (sem migration; **EM PRODUÇÃO desde
> 21/10/2026 ~18:17** pelos merges `190184da` e `b003b842`, a pedido do dono — as tags do catálogo se
> separam pela vírgula também no celular e ao colar, e a mensagem de cobrança se copia a qualquer
> momento; `verify_299b.py` 7/7) — antes delas pós-feature
> **311-aviso-prazo-pagamento** (sem migration; **EM PRODUÇÃO desde 20/10/2026 ~17:40**, a pedido do
> dono, em horário comercial — `flask campanha-prazo-pagamento` avisa "até 3 dias úteis" ao banco de
> talentos, e `/portal/termos` volta a mostrar a data do aceite; `verify_311.py` 8/8) — antes dela
> pós-feature
> **306b-motivo-editavel** (sem migration; **EM PRODUÇÃO desde 20/10/2026 ~12:00**, a pedido do dono — o motivo do
> cancelamento editável por Superadmin e Comercial, no ato inteiro e no histórico; `verify_306b.py` 8/8)
> — antes dela pós-feature
> **306-dinheiro-do-cancelamento** (migration `c5d2f7a9e306`, três tabelas novas; **EM PRODUÇÃO desde
> 20/10/2026 ~09:30** pelo merge `merge: 306 — …` sobre a `main` `8b0860d`, a pedido do dono, em
> horário comercial — cancelar devolvendo o dinheiro: o retido entra na DRE, na comissão
> e no BV; absorve a 224g) — antes dela pós-feature
> **309-produtos-de-tabela** (sem migration; **EM PRODUÇÃO desde 20/10/2026 ~09:15** pelo merge
> `merge: 309 — …` sobre a `main` `98192e8`, a pedido do dono, em horário comercial — a Visita Mágica
> vira produto de tabela com preço fixo fora do markup e os cachês de "Papai Noel"/"Ajudante do Noel"
> voltam a 600/270; `verify_309.py --regressao` 20/20 depois do converge) — antes dela pós-feature
> **308-casting-sem-compromisso-interno** (sem migration; **EM PRODUÇÃO desde 19/10/2026 ~22:15**
> pelo merge `merge: 308 — …` — evento 🟧/🟠 sai dos painéis Casting e Figurino da Home e o
> Superadmin dispensa/restaura cargo direto da Home; `verify_308.py` 7/7) — antes dela pós-feature
> **307-natal-papai-noel-calculadora** (sem migration; **EM PRODUÇÃO desde 16/10/2026 ~01:25** pelo
> merge `merge: 307 — …` — a tabela de preços ganha a faixa de 24 e 25/12 e a calculadora a aplica
> pela data do evento, com o teto das vagas junto; `verify_307.py --regressao` 18/18) — antes dela
> pós-feature **305-bv-do-orcamento-no-evento** (sem migration; **EM PRODUÇÃO desde 15/10/2026
> ~02:49** pelo merge `d855d1a` — o BV do orçamento chega ao evento no valor certo, com quem recebe
> e o PIX) — antes dela pós-deploy de 14/10 ~19:28 (merge `f1fbd46`), que
> levou juntos **304-loja-natal-papai-noel** (merge `34198e1`), **215b-hotfix-taxa-e-vendedor** (`0bdda93`),
> **267c-hotfix-trava-do-lote** (`0feb425`) e **298b-sinonimos-do-formulario** (`f1fbd46`), todos sem
> migration, **EM PRODUÇÃO desde 14/10/2026 ~19:28** a pedido do dono — antes deles pós-feature
> **303-sync-nao-apaga-venda** (migration `a7c3e91f4d28`; **EM PRODUÇÃO desde 01/10 ~11:18** pelo merge `c1b0d41`, a pedido do
> dono — o sync deixa de apagar evento com dinheiro que some do Google: marca, avisa e deixa o
> Superadmin devolver) — antes dela pós-feature
> **302-portal-detalhes-do-evento** (sem migration; **EM PRODUÇÃO desde 22/09/2026 ~17:56** pelo
> merge `21db6b9` — o artista
> passa a ver o horário de término, o ensaio, a maquiagem e a saída no card do Portal, e a
> produção é avisada quando deixa elenco escalado sem logística) — antes dela pós-feature
> **301-orcamentos-visiveis-comercial** (sem migration; **EM PRODUÇÃO desde 22/09/2026 ~11:22**
> pelo merge `fad410f` — o histórico de orçamentos volta a ser do time inteiro, desfazendo a regressão que a feature 177 trouxe do
> contrato desatualizado em 23/07/2026, e a trava de escrita do vínculo orçamento↔evento passa a
> cobrir também o re-aplicar) — antes dela pós-feature
> **300-catalogo-rapido** (sem migration; **EM PRODUÇÃO desde 18/09/2026 ~22:01** pelo merge
> `5b327ed` "merge: 300 — catálogo rápido" — o gerenciador e a vitrine do catálogo deixam de fazer
> uma consulta ao banco por produto e de baixar a foto inteira para caixa pequena; as respostas da
> vitrine saíram idênticas às de antes do deploy, conferido na própria produção) — antes dela pós-feature
> **299-sem-valor-cobrancas** (sem migration; **EM PRODUÇÃO desde 16/09/2026 ~04:40** pelo merge
> `2f4a738` "merge: 299 — sem valor e cobranças" — a Home cobra o grupo
> como uma venda só, mostra o evento sem valor de venda e conta no total só o que é para agir;
> "Valor a definir" no cadastro no lugar do R$ 0,01) — antes dela pós-feature
> **298-formulario-vira-evento** (migration `e5a1c7d93b20`; **publicada em 14/09/2026** pelo merge
> "merge: 298 — o formulário vira evento" — a Home deixa de contar o histórico importado e mostra
> só os formulários que chegaram desde 01/06 sem destino; encerrar com motivo, repetidos numa
> linha, sugestão de evento, cadastro de evento preenchido a partir do formulário, núcleo único de
> vínculo e 409 antes do Google) — antes dela pós-hotfix
> **263b-hotfix-proxy-vazamento-sockets** (sem migration; **EM PRODUÇÃO desde 11/09/2026 03:14**,
> merge `2914e98` — o proxy Node do frontend
> deixava aberto, para sempre, o socket com o backend de todo vídeo/foto que o cliente abandonava
> no meio; 432 MB de buffer TCP no kernel mataram o contêiner por memória em 08/09 e 10/09; agora
> `res 'close'` derruba `proxyReq`/`proxyRes`/`ReadStream`, mídia ganha prazo de inatividade de
> 10 min e o servidor aceita upload de até 30 min) — antes dele pós-feature
> **297-nfc-moldura-e-menu** (migration `c9f4a2b71e60`; os vídeos das tags NFC passam a ser
> convertidos para 1080 com a moldura da Manto gravada, a página pública vira menu com vídeo de
> abertura e recado da cliente, e o gerenciador mostra o estado da conversão) — antes dela pós-feature
> **296-revisao-harness** (sem migration; harness revisado para o Render — constituição 3.0.0 com a
> esteira em dois níveis, `CLAUDE.md`/`DEVELOPMENT.md` reescritos, `.claude/` versionado, arquivos de
> deploy do Railway apagados, validador lendo o `render.yaml`) — antes dela pós-feature
> **295-cookie-de-sessao-orfao** (sem migration; o cookie `session` do domínio `.mantoproducoes.com.br`
> que a 144 criou para o `beta.*` continuava nos navegadores e vencia o cookie bom por ser mais
> antigo — 401 permanente sem login que resolvesse; o servidor passa a recolhê-lo na própria
> resposta 401, e o ERP passa a wirar `aoPerderSessao`) — antes dela pós-feature
> **294-portal-diz-o-erro** (sem migration; o portal para de imprimir uma frase só para toda
> falha — 401 vira login com destino, erro de rede deixa de parecer logout) — antes dela
> pós-features
> **292-fotos-que-somem** e **293-atualizacao-cadastral** (as duas sem migration, em branch: a
> foto que some vira iniciais, figurino ganha miniatura por largura, HEIC passa a ser convertido
> e o pedido de reenvio sai por `flask campanha-fotos` em dry-run) — antes delas pós-feature
> **274-reset-senha-pelo-casting** (sem migration; `POST /api/talents/<id>/reset-senha` e a seção
> "Acesso ao portal" na ficha) e pós-hotfix
> **269c-vedacoes-restantes** (sem migration; a trava de link local passou a julgar host como a
> config, o e-mail do orçamento entrou nela, o alerta de ensaio virou link da plataforma) — as duas
> em branch — antes delas o merge de
> **269b-hotfix-link-do-portal**, **239b-hotfix-carrinho-fora-de-sp** e
> **273-orcamento-para-evento** — as três sem migration, no mesmo deploy de 03/09: a 269b para
> o e-mail do portal sair com link local (a env da produção estava com `http://localhost:5000`),
> a 239b classifica dentro/fora de SP pelo Geocoding e devolve o carrinho de transporte, a 273
> vincula orçamento a evento já criado e aplica fora de SP, equipe e valores vendidos — antes delas
> **267b-hotfix-data-da-venda** (sem migration; venda sem data ganha hoje no servidor, ciclo da
> comissão com fallback em `created_at`, backfill do legado; EM PRODUÇÃO desde 02/09 ~17h20) — antes dele
> **272-notificacoes-internas** (tabela `notifications`, migration **`b7d2e4f1a9c3`** — head; sino no
> shell; o e-mail de resposta de formulário da 266 saiu; EM PRODUÇÃO desde 02/09 ~16h45 junto da
> **270-miniaturas-catalogo** (variantes por largura na vitrine e no Banco de Talentos; sem
> migration) — antes delas o hotfix **271-hotfix-corrida-lancamentos** (sem migration;
> a Home degrada por painel em vez de cair; deploy de 01/09 ~17h20) — antes deles
> **267-integridade-comissao**, **268-imagens-catalogo** e **269-link-portal-fixo**
> (as três sem migration, subiram no mesmo deploy de 01/09) — antes delas
> **266-costuras-funil (EM PRODUÇÃO, migration `a1c7d3e59b02` — head)** e
> **265-nfc-revisao-videos (EM PRODUÇÃO, sem migration)** — as duas subiram no **mesmo deploy** de
> 31/08 (a 266 nasceu da `main` sem a 265, então cada uma teve seu merge; foram ao ar juntas para
> abrir uma janela de 502 só). Antes delas:
> **264-pos-railway (PRODUCAO NO RENDER; backup Drive; doc no portal — sem migration)** — antes dela
> **263-endurecimento-concorrencia (em produção em duas partes: `56bb1c4` + `29788ee`)** — antes dela
> **262-deslocamento-cliente (em produção, sem migration)** — antes dela
> **261-nfc-entregas-video (em produção, migration `e08e454c4780` — head)** — antes dela
> **260-etapa-pronto-marketing (em produção, sem migration)** — antes dela
> **259-portal-reset-sem-senha (em produção, sem migration)** — antes dela
> **258-cliente-manual (sem migration)** — antes dela
> **257-hotfix-anexos-persistencia (em produção, sem migration)** — antes dele
> **256-auditor-marketing (em produção, migration `c4d1e7b2a9f3`)** — antes dela
> **255-tags-nfc (branch, migrations `a7e2f94c1d58` + `b3f8d27a9e14`)** — antes dela
> **254-melhorias-video-catalogo (em produção, migration `f3a9c15d8b42`)**, antes dela a
> sequência da remoção do Jinja **240–252 (pausada, ver `docs/PARADA_REMOCAO_JINJA.md`)**,
> antes dela **239-backlog-agosto (11 itens)**, catalogo-fase-1, **235-educamanto 4ª rodada**,
> 238, 237, 236 · Head de migration: **`e5a1c7d93b20`** (*encerramento em `form_responses` e
> `form_response_dismissed_events`, feature 298*) (confira com `flask db heads` — não versione o
> head em prosa fora deste cabeçalho).

## Como ler isto sem gastar a janela de contexto

Este arquivo tinha 202 KB (~61k tokens, ~30% de uma janela de 200k) e nenhum índice: era preciso
ler tudo para descobrir onde estava a resposta. Agora ele é **índice + as 12 entradas mais
recentes**; o restante foi movido, **sem perder uma linha sequer**, para `docs/historico/`.

1. Ache a feature na tabela abaixo (arquivo + linha).
2. Leia **só** aquela entrada: `Read(file_path=..., offset=<linha>, limit=~70)`.
3. Nunca leia um arquivo de histórico inteiro — nenhuma pergunta real precisa disso.

Se a sua pergunta é "como o sistema funciona hoje" e não "por que ficou assim", **este documento é
o lugar errado**: comece por `docs/00_MAPA_DO_SISTEMA.md`.

| Preciso de… | Vá para |
|---|---|
| Onde mexer / o que ler primeiro | `docs/00_MAPA_DO_SISTEMA.md` |
| Schema, endpoints, RBAC, deploy | `docs/01_SISTEMA_E_BANCO.md` |
| Fluxo e UX de uma tela | `docs/02_MAPA_DE_PAGINAS_E_UX.md` |
| Fluxos, invariantes e armadilhas por domínio | `docs/04_GUIA_DE_DOMINIOS.md` |
| Dívida técnica priorizada | `docs/05_DIVIDA_TECNICA.md` |
| **Por que** uma decisão foi tomada / o que foi descartado | **este documento** |

## Índice de features

Legenda de arquivo: **(aqui)** = neste documento · **H2** = `docs/historico/200-207.md` ·
**H1** = `docs/historico/184-199.md`.

| Feature | Título | Data | Migration | Arquivo | Linha |
|---|---|---|---|---|---|
| **401-valor-fechado-de-cache** | *(EM PRODUÇÃO 28/12 ~16h00)* Valor fechado de cachê por pessoa: no Natal e em outras datas especiais o dono informa um valor só, o sistema divide entre as vagas, a Planilha paga uma linha por pessoa e a pessoa vê o valor combinado, sem a divisão | 2026-12-28 | `f401a1b2c3d4` | (aqui) | ver Registro |
| **404-politica-de-quem-recebe** | *(EM PRODUÇÃO 23/12 ~01h47)* Quem recebe cada novidade sai da evidência (seção RBAC da spec e portões do código), com peso, tetos por grupo e tabela por rodada. Só harness | 2026-12-23 | — | (aqui) | ver Registro |
| **385b-teclado-no-celular** | *(EM PRODUÇÃO 23/12 ~01h47)* O teclado do celular não esconde mais campo, resultado nem botão: folha "Mais", "Buscar", diálogos e listas de sugestão encolhem até a área livre. Só front-end | 2026-12-23 | — | (aqui) | ver Registro |
| **400-credito-da-cliente** | *(EM PRODUÇÃO 23/12 ~01h47)* Crédito da cliente: quem cancela ou diminui a festa deixa o que pagou para outra festa, com certificado em imagem; redução pedida pelo Comercial e aprovada pelo Superadmin; página de Créditos | 2026-12-22 | `f400a1b2c3d4` | (aqui) | ver Registro |
| **399-cobranca-de-material** | *(EM PRODUÇÃO 23/12 ~01h47)* Cobrança de material perdido ou danificado pela equipe: a equipe registra, o Superadmin aprova, e o saldo é quitado por desconto nos próximos cachês (na Planilha de Pagamentos) e/ou pagamento direto com comprovante; a pessoa acompanha no Portal do Artista | 2026-12-21 | `f399a1b2c3d4` | (aqui) | ver Registro |
| **397-iss-retido-no-comprovante** | *(EM PRODUÇÃO 23/12 ~01h47)* ISS retido pela cliente informado no comprovante: a venda fecha por recebido + ISS retido, sai das cobranças e do "a receber"; a receita da DRE segue cheia e o ISS retido aparece nos impostos | 2026-12-21 | `f397a1b2c3d4` | (aqui) | ver Registro |
| **396-folgas-na-agenda** | *(EM PRODUÇÃO 23/12 ~01h47)* Quem está fora na agenda do Superadmin: faixas de vários dias no Mês (Férias, Folga, Ausência, dia sem expediente), "Fora hoje" no Dia; o RH lança folga combinada direto na ficha | 2026-12-21 | — | (aqui) | ver Registro |
| **395-busca-geral** | *(EM PRODUÇÃO 23/12 ~01h47)* Busca geral: o "Buscar" da barra de baixo e o Ctrl+K encontram evento (com o número), cliente, talento, figurino, orçamento, pré-contrato, conversa, tema, fornecedor, usuário, pedido de figurino e tela, cada papel só o que pode ver; o "Mais" fica sem campo de busca | 2026-12-18 | — | (aqui) | ver Registro |
| **392-avisar-grupo** | *(EM PRODUÇÃO 18/12 ~16h33)* Botão "Avisar grupo" no evento: imagem para colar no WhatsApp da equipe (personagens, data, local, sobre, figurino com foto, observações) e o aviso fica salvo no evento | 2026-12-18 | `f392a1b2c3d4` | (aqui) | ver Registro |
| **391-horarios-separados** | *(EM PRODUÇÃO 18/12 ~16h33)* Calculadora com "Horários separados": cada personagem pelas horas do turno dele, o coordenador pelo período inteiro (do primeiro início ao último fim), hora quebrada = a cheia de cima, um valor só; o Novo evento nasce cobrindo o período, com os turnos na descrição e o limite de cada vaga pelas horas dela | 2026-12-18 | — | (aqui) | — |
| **390-mesmo-personagem** | *(EM PRODUÇÃO 18/12 ~16h33)* "É o mesmo personagem" na faixa Vaga a mais: a vaga ocupada assume o nome novo do título (PATO DONALD → PATO DONALD NATAL), com a mesma pessoa, cachê e convite | 2026-12-16 | — | (aqui) | ver Registro |
| **389-fotos-da-luminaria** | *(EM PRODUÇÃO 18/12 ~16h33)* Fotos da festa na página da luminária: a pasta do Drive é colada em `/3d/tags`, a cliente vê, escolhe e baixa as fotos na própria página sem abrir o Drive; nada vai para o disco do servidor. Marketing passa a ter as Tags NFC inteiras | 2026-12-16 | — | (aqui) | — |
| **394-luminaria-abertura-e-videos-recolhidos** | *(EM PRODUÇÃO 18/12 ~16h33)* Abertura da luminária toca no iPhone (`play()` dentro do toque, plano B "Tocar o vídeo"/"Ativar o som"); na aba Vídeos de `/3d/tags`, o que está pronto recolhe numa lista por evento. Só front-end | 2026-12-18 | — | (aqui) | ver Registro |
| **393-vaga-fantasma-caixa** | *(EM PRODUÇÃO 18/12 ~16h33)* O sync da agenda comparava o nome da vaga com o título diferenciando maiúsculas: a vaga "Fanti" não batia com "FANTI" e uma vaga vazia "FANTI" voltava a cada rodada (evento 1407). Agora compara pela chave do `titulo_ops` | 2026-12-18 | — | (aqui) | ver Registro |
| **374b-dialogo-rola-no-celular** | *(EM PRODUÇÃO 18/12 ~16h33)* Diálogo alto não rolava no celular (Hora extra no dia do evento): o `DialogContent` do `@manto/ui` passa a rolar o próprio painel. Só front-end | 2026-12-17 | — | (aqui) | ver Registro |
| **385-barra-inferior-celular** | *(EM PRODUÇÃO 16/12 ~02h36)* No celular, a barra lateral vira uma barra de ícones embaixo: Início, Agenda, o atalho do papel, Buscar e Mais (folha de baixo com o menu inteiro). Portal do Artista com a mesma barra. Só front-end | 2026-12-10 | — | (aqui) | ver Registro |
| **388-datas-das-parcelas** | *(EM PRODUÇÃO 15/12 ~10h20, lote)* "Parcelado (datas)" na edição da venda ganha as linhas vencimento + valor (cronograma da 065, que só o Jinja editava); a opção passa a gravar `parcelado_datas` | 2026-12-14 | — | (aqui) | ver Registro |
| **387-checkbox-bv-recorrente** | *(EM PRODUÇÃO 15/12 ~10h20, lote)* Toda linha da Planilha de Pagamentos tem caixa de seleção: BV e conta recorrente entram no lote (situação e Cora) | 2026-12-14 | — | (aqui) | — |
| **383-diferenca-cache-pago** | *(EM PRODUÇÃO 10/12 ~13h30)* Cachê que sobe depois de No banco ou Pago manda só a diferença para a Planilha, numa linha própria "Diferença" que espera o "Aprovar" do Superadmin; o item de cachê fica com o que já saiu; cachê que cai mostra "Pago a mais"; o portal mostra "Pago em parte" | 2026-12-10 | `f383a1b2c3d4` | (aqui) | — |
| **374-calculadora-hora-extra** | *(EM PRODUÇÃO 09/12 ~23h27)* Hora extra no dia do evento: "Calcular hora extra" no menu do evento. A pessoa recebe pela hora da função (cachê de 4h ÷ 4, de R$ 10 em R$ 10 para cima), a cliente paga a soma das funções × 1,5. O Casting calcula e marca "Elenco confirmado"; a Comercial e o Superadmin aplicam (venda, acréscimo, cachês, término) e podem desfazer | 2026-12-09 | `f374a1b2c3d4` | (aqui) | ver Registro |
| **365b-fotos-conferidas** | *(EM PRODUÇÃO 09/12 ~23h26, lote)* O botão "Recuperar fotos" também grava as 188 fotos que a Gabi aprovou na conferência de 08/12: 177 para personagem sem foto, 2 trocas e 9 personagens novos | 2026-12-08 | — | (aqui) | — |
| **381-busca-por-personagem** | *(EM PRODUÇÃO 09/12 ~23h26, lote)* A busca da vitrine acha o tema pelo personagem que está dentro dele ("gambá" → Bosque Encantado, "elsa" → Frozen) e o card diz qual ("✦ Com Gambá"). `GET /api/catalogo` ganha `personagens` em cada item | 2026-12-08 | — | (aqui) | ver Registro |
| **384-bv-duplicado-acrescimos** | *(EM PRODUÇÃO 09/12 ~23h26, lote)* O "BV" aparecia duas vezes no tipo do acréscimo das calculadoras de orçamento e EducaManto: a lista do servidor já traz o BV e a tela o somava de novo. Quita a dívida 140 | 2026-12-09 | — | (aqui) | — |
| **382-cotacao-e-link-de-cartao** | *(EM PRODUÇÃO 09/12 ~23h17 — Entrega 2)* "Gerar link de cartão" na venda: o link nasce na InfinitePay pelo sistema, com a taxa por conta da cliente; quando ela paga, o valor entra sozinho na venda e o repasse ao banco não conta de novo. Quita a dívida 157. Falta a chave de API e o primeiro link real | 2026-12-09 | `f382a1b2c3d4` | (aqui) | — |
| **382-cotacao-e-link-de-cartao** | *(EM PRODUÇÃO 09/12 ~23h17 — Entrega 1)* "Quanto fica no cartão": a cotação de 1x a 12x, com a taxa da operadora por conta da cliente, no resultado do orçamento e na página do evento, sem criar link; taxas editáveis em Config. Preços. O link gerado pelo sistema (Entrega 2) está só especificado | 2026-12-09 | — | (aqui) | — |
| **378-csv-pix-cora** | *(EM PRODUÇÃO 07/12 ~11h41)* Botão "Exportar para o Cora" na Planilha de Pagamentos: CSV de Pix em lote (`nome,chave,valor,descricao`), um Pix por chave, só pendentes ou a seleção sem pagos, e a lista do que ficou de fora | 2026-12-07 | — | (aqui) | — |
| **377-renomear-personagem** | *(EM PRODUÇÃO 07/12 ~11h41)* Lápis ao lado do nome de cada personagem no painel do tema: troca o nome sem excluir e refazer (antes perdia foto, ficha e página própria). Só tela; o slug não muda | 2026-12-07 | — | (aqui) | ver Registro |
| **376-ponto-justificativa-lembretes** | *(EM PRODUÇÃO 07/12 ~05h46, lote)* Entrada ou saída na sede longe do previsto (acima do limite do RH, 15 min por padrão) só é registrada com o motivo escrito; o RH lê nas pendências e marca como vista. O celular lembra a entrada, o almoço, a volta e a saída. O almoço descontado sem batida aparece no dia | 2026-12-07 | `f376a1b2c3d4` | (aqui) | ver Registro |
| **363b-sabado-eventual** | *(EM PRODUÇÃO 07/12 ~05h46, lote)* Dia da jornada que não é de toda semana ("Nem toda semana"): a batida é aceita e, sem batida, o dia é folga, não falta (os 2 sábados por mês da Lucimara e do Ruan). A lista da equipe mostra a jornada que começa depois; campos de hora do formulário legíveis no celular | 2026-12-01 | — | (aqui) | ver Registro |
| **375-cliente-nao-informou-horario** | *(EM PRODUÇÃO 07/12 ~05h46, lote)* Caixa "Cliente não informou o horário" na calculadora: cobra o adicional noturno sem gravar horário, a proposta sai sem a linha "• Horário" e o limite de cachê das vagas passa a seguir o horário real do evento (19h ou depois), também quando o horário muda depois | 2026-12-06 | — | (aqui) | ver Registro |
| **369-frentes-por-ocasiao** | *(EM PRODUÇÃO 07/12 ~05h46, lote)* As frentes passam a ser sete, por ocasião: Festa infantil, Festa de 15 anos, Casamento, Corporativo, Festa adulta, EducaManto e Loja virtual ("Social" sai). A sugestão da frente lê também o formulário ligado (idade do aniversariante, formulário corporativo) | 2026-12-01 | `f369a1b2c3d4` | (aqui) | ver Registro |
| **368-cache-alterado-no-banco** | *(EM PRODUÇÃO 07/12 ~05h46, lote)* Cachê alterado, pessoa trocada ou tirada e vaga excluída depois de a vaga ir ao banco (ou ser paga): a mudança vale, a situação não volta sozinha a Não pago, os Superadmins são avisados no sino, quem salvou vê "Este pagamento já estava no banco…" e a Planilha mostra o antes → depois até o "Conferido" do Superadmin | 2026-12-01 | `f368a1b2c3d4` | (aqui) | ver Registro |
| **372-loja-novas-datas-em-breve** | *(EM PRODUÇÃO 05/12 ~18h45)* A loja `alo.*` sem campanha publicada mostra "Alô · Novas datas em breve" (Instagram, próximo tema e data, edição de Natal encerrada); campanha do Papai Noel pausada e venda de teste desfeita | 2026-12-05 | — | (aqui) | ver Registro |
| **370-exportar-elenco-cache-whatsapp** | *(EM PRODUÇÃO 01/12 ~14h15)* O "Exportar elenco" ganha WhatsApp e Cachê; a caixa "Cachê" só aparece para Casting e Superadmin | 2026-12-01 | — | (aqui) | ver Registro |
| **367-menu-e-inicio** | *(EM PRODUÇÃO 01/12 ~03h02, lote)* Menu lateral em cinco grupos na ordem do trabalho, páginas irmãs num item com abas (Superadmin de 47 para 28 itens, Comercial de 27 para 19), busca "Ir para…", grupos recolhíveis e a Agenda como botão em destaque (com o "+" de "Novo evento"); Início vira caixa de entrada: lista de filas à esquerda, uma fila aberta à direita | 2026-11-30 | — | (aqui) | ver Registro |
| **363-ponto-digital** | *(EM PRODUÇÃO 01/12 ~03h02, lote)* A equipe bate o ponto pelo celular (entrada, almoço, saída), bloqueado fora do local; pedido de ajuste decidido pelo RH; ausência com atestado; ponto no evento para quem está na escala; férias por pessoa; resumo da semana para compensar atraso. O RH deixa de ser tela vazia | 2026-11-30 | `f363a1b2c3d4` | (aqui) | ver Registro |
| **366-ficha-figurino-margem-segura** | *(EM PRODUÇÃO 30/11 ~15h31)* A ficha de figurino imprime inteira com qualquer opção de margem: a margem de segurança mora na ficha, não no `@page`; a coluna M não corta mais | 2026-11-30 | — | (aqui) | ver Registro |
| **365-catalogo-e-licenca-juntos** | *(EM PRODUÇÃO 01/12 ~03h02, lote)* Licença (autoral × licenciado, liberado para anúncio) dentro do gerenciador do catálogo, num menu só; Cards em páginas de 60; lotes numa requisição; 176 das 191 fotos perdidas no Railway refeitas a partir da galeria | 2026-11-27 | — | (aqui) | ver Registro |
| **364-gravar-conferido-no-catalogo** | *(EM PRODUÇÃO 27/11 ~01h30; gravado ~01h35)* O que a conferência de personagens aprovou vira catálogo: elenco com foto recortada nos temas e duplas, ficha nos avulsos; grava direto, sem ficha entra sem ficha | 2026-11-27 | `f364a1b2c3d4` | (aqui) | ver Registro |
| **342b-formulario-com-e-sem-nota** | Formulário com nota e sem nota: `/f/pre-contrato/com-nota` e `/sem-nota` (idem corporativo); a versão do link fixa "Preciso de nota fiscal" no servidor, a cliente não escolhe; a tela Formulários e a conversa oferecem as duas versões; o link antigo segue com a caixa | 2026-11-27 | — | (aqui) | ver Registro |
| **362-coral-terceirizado** | *(EM PRODUÇÃO 01/12 ~03h02, lote)* Coral terceirizado na calculadora: 8 a 14 cantores, técnica nossa ou da contratante, markup 2,5, UM valor por apresentação somado como parte fixa; tabela editável em Configurações de Preços | 2026-11-24 | — | (aqui) | ver Registro |
| **360-conferencia-de-personagens** | *(EM PRODUÇÃO 24/11 ~16h42)* A leitura das fotos do catálogo (356 itens, 717 personagens propostos) é conferida dentro do sistema, com progresso salvo, numa fila calculada contra o catálogo vivo; só Superadmin; não altera o catálogo | 2026-11-24 | `f360a1b2c3d4` | (aqui) | ver Registro |
| **345c-origem-por-botao** | *(EM PRODUÇÃO 24/11, tarde)* Em "Temas e licença", a origem de cada tema se marca por botão (Autoral, Licenciado) em vez de lista: um toque por tema | 2026-11-24 | — | (aqui) | ver Registro |
| **317c-vinculo-por-tema** | *(EM PRODUÇÃO 23/11 ~19h06, lote)* Contrato da ClickSign não se liga mais à venda por palavra de ocasião ("Natal", "Papai Noel"), e o vínculo automático fraco passa sozinho para a venda que ganha a data e o telefone do contrato; auditoria dos 226 contratos ligados (os 3 de "Natal" não se sustentavam) | 2026-11-23 | — | (aqui) | ver Registro |
| **357-diretor-criativo** | *(EM PRODUÇÃO 23/11 ~19h06, lote)* O pedido de peça (foto/vídeo) sai concreto: agente `diretor-criativo` (tema, arquivo exato do Drive, festa da agenda ou foto do catálogo, roteiro por segundo, textos prontos, medida A/B), `scripts/marketing/criativo_dados.py` (leitura da produção sem dado de cliente) e `scripts/marketing/drive_indice.py` (índice do acervo do Drive, só pastas de marketing); a skill `marketing-auditor` passa o passo 11 para o agente; cards 68 e 69 reescritos | 2026-11-19 | — | aqui | Registro |
| **356-cache-nao-se-perde** | *(EM PRODUÇÃO 23/11 ~19h06, lote)* O cachê do elenco não some nem muda por fora do card do Casting: "Editar tudo" só mexe no cachê de quem o vê, pelo teto e com log; o card guarda o que foi digitado e avisa "Alteração não salva"; "Atribuído em" só muda quando a pessoa muda | 2026-11-19 | — | (aqui) | ver Registro |
| **355-luminaria-anuncia-papai-noel** | *(EM PRODUÇÃO 23/11 ~19h06, lote)* Cartão do Papai Noel no menu de toda tag NFC das luminárias até 06/12 (São Paulo), só com vaga de verdade na vitrine; link `?origem=luminaria`, que vira a linha "Luminária" no card "Visitas e vendas" | 2026-11-19 | — | (aqui) | ver Registro |
| **359-docs-vault-obsidian** | *(EM PRODUÇÃO 01/12 ~03h02, lote)* `docs/` como vault do Obsidian: `00-inicio.md`, `regras-de-negocio/` (as seções §1–§6 do docs/04, uma nota por domínio), `decisoes/` (13 notas de decisão), `specs/` (índice gerado + planos), `templates/`; constituição 3.3.0; gancho de segredos no commit, `.gitignore` e `deny` de leitura; `docs/backlog/` versionado | 2026-11-23 | — | (aqui) | ver Registro |
| **341c-horario-indisponivel** | *(EM PRODUÇÃO 19/11 ~11h58)* Horário indisponível à mão (cadeado na tela da campanha) para reserva combinada fora do site; a loja mostra riscados os indisponíveis, vendidos e em pagamento; pagamento atrasado num horário marcado vira devolução; remover pede confirmação | 2026-11-19 | — | (aqui) | ver Registro |
| **353-gasto-extra-parcelado** | *(EM PRODUÇÃO 17/11 ~22h52, lote)* Gasto extra parcelado: várias datas e valores num gasto só, uma nota fiscal; cada parcela é um item na Planilha de Pagamentos, na data dela, paga sozinha; a DRE segue a "Data do gasto"; parcela paga trava na edição | 2026-11-17 | `f353a1b2c3d4` | (aqui) | ver Registro |
| **352-fornecedores-gastos-extras** | *(EM PRODUÇÃO 17/11 ~22h52, lote)* Cadastro de fornecedores ligado aos gastos extras: digitar três letras sugere o fornecedor e escolher preenche nome, PIX e categoria; nome novo vira fornecedor ao salvar; tela "Fornecedores" do Financeiro (alterar, arquivar, juntar); a migration importa o histórico (65 grafias → 41 fornecedores, nomes arrumados) | 2026-11-17 | `f352a1b2c3d4` | (aqui) | ver Registro |
| **347-endereco-abre-no-mapa** | *(EM PRODUÇÃO 17/11 ~22h52, lote)* Tocar no endereço do evento abre "Abrir endereço" com Google Maps, Apple Mapas e Waze: cabeçalho e "Local" da página do evento no app interno; cards de Próximos eventos e Convites no portal. Uma peça só em `@manto/ui` (`EnderecoNoMapa` + `linksDeMapa`); só frontend | 2026-11-17 | — | (aqui) | ver Registro |
| **256b-relatorio-de-marketing** | *(EM PRODUÇÃO 17/11 ~22h52, lote)* Hotfix da 256: o `POST /report` do agente de marketing dava 500 antes de enviar (`send_audit_report_email` não aceitava `preheader`, que o endpoint manda desde 21/08); achado na 1ª rodada em produção | 2026-11-17 | — | aqui | Registro |
| **354-politica-de-privacidade** | *(EM PRODUÇÃO 17/11 ~21h05)* Política de privacidade do atendimento em `/privacidade` (superfície de raiz da vitrine): o que a conversa do WhatsApp e do Instagram guarda, quem vê, com quem divide, por quanto tempo e os direitos; é a URL que o app "Manto Plataforma" da Meta exige para publicar | 2026-11-17 | — | (aqui) | ver Registro |
| **190b-data-da-venda-um-dia-antes** | *(EM PRODUÇÃO 17/11 ~19h05, lote)* Hotfix da 190: a "Data da venda" do detalhe do evento aparecia um dia antes (`formatDay` lia a data pura como meia-noite UTC); data pura passa a sair pelo texto, o que corrige também a data da nota e a do gasto vinculado | 2026-11-17 | — | aqui | Registro |
| **351-painel-atribuido** | *(EM PRODUÇÃO 17/11 ~19h05, lote)* O painel de marketing mostra quanto custa a venda que o anúncio trouxe: custo por venda atribuída (último contato pago até 45 dias, só fato depois do contato, desde jun/2026) e com desconto de 50% ao lado do misto; funil por frente, anúncio, peça e conceito com custo; resultado real do card e "no ar" pelo gasto; meta, verba e calendário do ano por frente; proposta com número, teto, impacto e sino; diário com teste estruturado; telas de marketing em 390 px | 2026-11-17 | `a351b0c1d2e3` | (aqui) | ver Registro |
| **350-base-autorizada** | *(EM PRODUÇÃO 17/11 ~19h05, lote)* A base autorizada: dois consentimentos com prova (novidades e aniversário da criança, histórico com texto, versão e origem), saída automática por "SAIR" e pelo erro 131050, modelo de marketing recusado sem aceite, pós-evento único (copiar ou enviar pela conversa), indicação, parceiros com comissão declarada e aniversários dos próximos 60 dias | 2026-11-17 | `a350b1c2d3e4` | (aqui) | 467 |
| **349-comercial-mede-e-fecha** | *(EM PRODUÇÃO 17/11 ~19h05, lote)* O comercial mede e fecha pela conversa: primeira resposta guardada (com o eco do celular "sem autor"), perdida com motivo, qualificada (decisão ou pontuação por regras), selos e recortes na lista, cotar sem sair, criar evento pela conversa (ponto único para o `conversa_id` da 348) e a régua de 2/5/9 dias no sino | 2026-11-17 | `a349c0e1f2a3` | (aqui) | ver Registro |
| **348-origem-completa** | *(EM PRODUÇÃO 17/11 ~19h05, lote)* Origem completa da venda: `ctwa_clid` e conjunto do anúncio da Meta; código do site ("Código do site: #XXXXX") que leva `gclid`/`gbraid`/`wbraid`/`utm_*` do clique até a conversa; conversa e contato de origem congelados no orçamento e no evento (nunca pela ficha); frente como campo do evento, escolhida na aba Comercial (quita a dívida 215); lead casado com a campanha pelo id | 2026-11-17 | `a348c0d1e2f3` | (aqui) | ver Registro |
| **345b-google-na-rotina** | *(EM PRODUÇÃO 17/11 ~19h05, lote)* Hotfix da 345: o Google Ads entra na rotina de segunda pela API REST (`scripts/marketing/google_ads.py`, sem MCP), com a conversão do Google ("toque no botão") em `results`, nunca em `conversations`; o `POST /run` aceita `diario` para as mudanças aprovadas no chat; o Desempenho usa o relógio de SP (`date.today()` virava o dia às 21h); skill com a sazonalidade e as regras de parada da pesquisa de 17/11 | 2026-11-17 | — | (aqui) | ver Registro |
| **345-marketing-integrado** | *(EM PRODUÇÃO 16/11 ~22h10, lote)* O sistema comanda o marketing: custo por venda por frente contra o teto, licença dupla dos temas (origem + liberado para anúncio; 422 no anúncio com tema não liberado), card do Kanban como pedido de criativo com vínculo e resultado do anúncio, propostas que só o Superadmin aprova, diário de decisões; rotina semanal pelos conectores Meta/Google | 2026-11-16 | `f345c0a1b2d3` | (aqui) | ver Registro |
| **346-figurino-sem-evento-passado** | *(EM PRODUÇÃO 16/11 ~22h10, lote)* O painel Figurino da Home deixa de listar evento que já passou: corte de hoje 0h (SP) em vez do `release_date` (01/06); o Casting continua com o passado (308) | 2026-11-16 | `—` | (aqui) | ver Registro |
| **344-loja-visitas-e-privacidade** | *(EM PRODUÇÃO 16/11 ~20h27)* A loja conta as visitas por origem (sem cookie) e mostra visitas, reservas e vendas na campanha, com os links por canal; aviso de privacidade, "Seu nome" e a caixinha de novidades (consentimento gravado); o comprador vira ficha no CRM na venda; as dicas de quem recebe somem em 30 dias; Pixel da Meta pronto para ligar, com aviso de cookies | 2026-11-16 | `e344a1b2c3d4` | (aqui) | ver Registro |
| **341b-chamadas-a-cada-15-min** | *(EM PRODUÇÃO 16/11 ~20h27)* Hotfix da 341: um horário de chamada a cada 15 min (10 de chamada + 5 de pausa do artista); `gerar_slots` pula o horário que encostaria em outro. Papai Noel ajustado em produção pelas funções do sistema (20 horários, 14h00–18h45; 40 vídeos). Quita a dívida 206 (verify_310 652/652) | 2026-11-12 | — | (aqui) | ver Registro |
| **310b-link-de-pagamento-longo** | *(EM PRODUÇÃO 11/11 ~03h40)* Hotfix da 310: o link da InfinitePay passou de 500 caracteres (513 na campanha de teste, 504 no Papai Noel com um contato comum) e não cabia em `virtual_orders.payment_url`; a reserva respondia 500 e o pedido ficava sem botão de pagar. A coluna vira `text` | 2026-11-11 | `f310b2a4c6e8` | (aqui) | ver Registro |
| **336b-tag-nfc-so-eventos-futuros** | *(EM PRODUÇÃO 10/11 ~22h)* Hotfix da 336: o vínculo da tag NFC lista só eventos de hoje em diante, o mais próximo primeiro (`GET /api/agenda/search?futuros=1`), e só festas — sem ensaio nem compromisso interno 🟧/🟠 (`so_festas=1`); "Mostrar os que já aconteceram" traz os passados; data digitada ignora o filtro de data | 2026-11-10 | — | (aqui) | ver Registro |
| **342-nota-nasce-com-dados** | *(EM PRODUÇÃO 10/11 ~21h10, lote)* O pedido de nota já nasce com os dados da emissão: os dois formulários públicos perguntam "Preciso de nota fiscal" e, com ela marcada, o CNPJ ou CPF de quem recebe (dígitos verificadores), o e-mail, se a empresa retém o ISS (só para CNPJ, com "Não sei") e a referência; campo condicional no editor; as respostas completam os `nota_*` do evento no vínculo, só em campo vazio; pedir nota sem documento é recusado nas três portas da venda; e-mail da nota e município do evento sugerido pelo endereço | 2026-11-10 | `d342a7c1e9f3` | (aqui) | ver Registro |
| **341-papai-noel-para-todos** | *(EM PRODUÇÃO 10/11 ~21h10, lote)* O Papai Noel liga para qualquer idade: a loja fala de "quem vai receber" (a criança da casa, a vovó, o padrinho), com a cartinha como o momento da criança; "Nome de quem vai receber", "Para", FAQ "É só para criança?". O vídeo ganha data de entrega na campanha ("Entrega dos vídeos até", `prazo_do_video`): página, e-mail e Fila de Produção dizem 13/12 | 2026-11-10 | `e341a1b2c3d4` | (aqui) | ver Registro |
| **340-caixa-de-avisos** | *(EM PRODUÇÃO 10/11 ~21h10, lote)* O pagamento da loja não se perde num push: o aviso da InfinitePay entra pelo serviço novo `manto-avisos` (sem disco, healthcheck, deploy só pela própria pasta), que só guarda em `virtual_payment_inbox`; o backend drena a cada 10 s e antes da expiração, pela regra da 310 sem mudança. O retorno do checkout repete em 5xx; o frontend ganha healthcheck e o backend ignora push só de docs/specs/tela. Cai a R-20 (sem deploy 9h–23h na campanha); constituição 3.2.0 | 2026-11-10 | `e340c1a2b3d4` | (aqui) | ver Registro |
| **339-evento-mudou-avisa-casting** | *(EM PRODUÇÃO 10/11 ~21h10, lote)* Mudança no evento avisa o Casting e o teto do cachê acompanha: valor do Superadmin acima do teto vira teto DA VAGA (sobrevive à troca de artista); virar/deixar de ser SHOW recalcula o teto pela conta da criação e avisa Casting, Ensaio e Superadmin (sino + faixa com "Ciente" por pessoa); o que sai do título remove vaga vazia ou marca a ocupada (sync nunca mais apaga vaga com artista); remover/acrescentar vaga ajusta uma ocorrência do título, e o ensaio futuro acompanha; vínculo de orçamento novo reescreve os tetos | 2026-11-09 | `e339a7c1b2d4` | (aqui) | ver Registro |
| **338-comissao-vendedor-educamanto** | *(EM PRODUÇÃO 10/11 ~21h10, lote)* Comissão do vendedor e lucro real no EducaManto: a base do responsável desconta gastos extras aprovados, imposto da nota e a comissão do vendedor (Jundiaí Shopping → R$ 771,82; Santo Américo → R$ 61,01); o valor que o vendedor põe na calculadora entra no card Comercial e vira a linha de comissão dele (`source = vendedor_educamanto`), no ciclo do mês do evento e proporcional ao retido no cancelado | 2026-11-06 | `d338c5a9e2b1` (aditiva) | (aqui) | ver Registro |
| **337-figurino-sem-foto** | *(EM PRODUÇÃO 10/11 ~21h10, lote)* Filtro "Sem foto" no Banco de Figurinos: botão com o número de fichas sem imagem, filtro no endereço (`/figurinos?sem_foto=1`) para virar lista de pendências; ficha do Drive com miniatura não conta. Só tela | 2026-11-05 | — | (aqui) | ver Registro |
| **336-busca-evento-tag-nfc** | *(EM PRODUÇÃO 05/11 ~10h30, deploy avulso a pedido do dono)* Vincular evento à tag NFC por data: `GET /api/agenda/search` aceita `07/11`, `7/11/26`, `2026-11-07` (só o dia do evento, sem casar telefone); a opção mostra o título inteiro, "sáb, 07/11/2026 · 20h30 · Cliente" e um calendarinho com o dia no lugar das iniciais quebradas | 2026-11-05 | — | (aqui) | ver Registro |
| **331-atrasados-na-planilha** | *(EM PRODUÇÃO 03/11 ~20h, lote)* O que ficou em aberto vem para o mês atual da Planilha de Pagamentos: a planilha do mês de hoje soma o que está Não pago ou No banco nas planilhas de maio/2026 em diante, com a data original e a etiqueta "De outubro · há 14 dias"; cartão-filtro "De meses anteriores"; o mês passado avisa que o item também está no atual. Só leitura: data, mês e DRE não mudam. CSV do mês atual com os cachês de antes | 2026-11-03 | — | (aqui) | ver Registro |
| **327-cliente-para-coordenador** | *(EM PRODUÇÃO 03/11 ~20h, lote)* O coordenador vê o nome da cliente no Portal do Artista depois de aceitar: `cliente` em `GET /api/portal/agenda` só no cargo Coordenador com convite aceito (pendente, nunca enviado, elenco e outros cargos: `null`); dia agrupado usa a cliente do principal; só o nome, nunca o contato; linha "Cliente:" no cartão da Agenda | 2026-11-03 | — | (aqui) | ver Registro |
| **326-novo-evento-cliente-e-orcamento** | *(EM PRODUÇÃO 03/11 ~20h, lote)* Novo evento: o nome digitado na busca de cliente vai para o cadastro rápido, o telefone ganha máscara (`mascaraTelefone` em `@manto/ui`, também no "Nova cliente" de `/clientes`) e o orçamento se vincula pela própria tela — bloco "Orçamento" no topo, que preenche só o que a pessoa não alterou à mão, junta o elenco por nome e recusa o orçamento que já virou evento | 2026-10-30 | — | (aqui) | ver Registro |
| **324-config-precos-legivel** | *(EM PRODUÇÃO 03/11 ~20h, lote)* Configuração de Preços legível (só tela): oito seções com explicação, cartão "Como a calculadora monta o preço", atalhos, "Salvar" em barra fixa, chaves técnicas viram rótulos ("Boneco · Com show · sem maquiagem", "Van com carretinha (R$/km)"), "Remover"/"Tirar" na linha com `ConfirmDialog`. A tela é só do Superadmin — casting não vê | 2026-10-30 | — | (aqui) | ver Registro |
| **239c-coordenador-pre-escalado-com-orcamento** | *(EM PRODUÇÃO 03/11 ~20h, lote)* Hotfix da 239: o "Coordenador específico" escolhido na criação era descartado quando o evento vinha do orçamento (evento 1432, Mickey 20/12, Miminha); agora ocupa a primeira vaga de Coordenador aberta, com o teto do orçamento, a marca do comercial e o convite | 2026-10-30 | — | (aqui) | ver Registro |
| **335-crm-linha-do-tempo** | *(EM PRODUÇÃO 16/11 ~22h10, lote; sobre a 334)* Linha do tempo da ficha e funil das conversas, Fase 3c do `docs/PLANO_CRM_PROPRIO.md`: a ficha ganha os marcos da cliente (entrada, contatos, anúncios, orçamentos, formulários, eventos, pagamentos, avaliações) e o Comercial ganha o Funil (quem chegou no período e até onde chegou, por vendedor, campanha e canal, com quem parou em cada etapa); só leitura, sem migration | 2026-11-06 | — | (aqui) | — |
| **334-crm-origem-do-anuncio** | *(EM PRODUÇÃO 16/11 ~22h10, lote; sobre a 333)* De qual anúncio veio cada cliente, Fase 3b do `docs/PLANO_CRM_PROPRIO.md`: o `referral` de quem clica no anúncio (WhatsApp e Instagram) vira contato na conversa; a campanha vem da Meta depois do commit (falta `ads_read`); a ficha guarda o primeiro e o mais recente anúncio e o orgânico ganha o canal; o Desempenho conta o lead da conversa e os retornos | 2026-11-04 | `d334b2c4e6f8` | (aqui) | — |
| **333-crm-orcamento-na-conversa** | *(EM PRODUÇÃO 16/11 ~22h10, lote; sobre a 332)* Orçamento e formulário pela conversa, Fase 3a do `docs/PLANO_CRM_PROPRIO.md`: a mensagem pronta (em partes no Instagram) e o PDF saem pela conversa, de dentro dela ou da tela do orçamento; o envio fica registrado e o orçamento ligado à ficha, que nasce na hora; ligar, trocar e remover a ficha à mão; o link do formulário no campo; "Criar evento" traz a cliente | 2026-11-03 | `c333e1a5b7d9` | (aqui) | — |
| **332-crm-avisos-no-celular** | *(EM PRODUÇÃO 16/11 ~22h10, lote; sobre a 330, desligado até as chaves `WEB_PUSH_VAPID_*`)* Avisos das Conversas no celular, Fase 2c do `docs/PLANO_CRM_PROPRIO.md`: Plataforma instalável (manifesto, service worker); toca a mensagem nova da cliente (WhatsApp e Instagram), o alerta de 15 min e a transferência, a qualquer hora; Web Push com cifra RFC 8291 e VAPID próprios (sobre o `cryptography`, fixado), provados pelo vetor oficial do RFC | 2026-11-03 | `b332d5f7a9c1` | (aqui) | — |
| **330-crm-instagram-direct** | *(EM PRODUÇÃO 16/11 ~22h10, lote; sobre a 328, desligado até as variáveis `INSTAGRAM_*`)* Instagram Direct na mesma caixa de Conversas, Fase 2b do `docs/PLANO_CRM_PROPRIO.md`: ligado pela Página do Facebook (decisão do dono), mesmo pipeline cru da 325, mensagem por anexo, eco de outro app, reação, visto, apagada, perfil; envio pela Página com a janela de 24 h e até 7 dias com a marca de resposta humana; áudio em m4a; filtro e ícone do canal | 2026-11-03 | `a330c4e8f1b2` | (aqui) | — |
| **328-crm-equipe-na-caixa** | *(EM PRODUÇÃO 16/11 ~22h10, lote; sobre a 325, desligado até as variáveis `WHATSAPP_*`)* Conversas em equipe, Fase 2a do `docs/PLANO_CRM_PROPRIO.md`: fila livre (a primeira resposta fica com a conversa; assumir, transferir com aviso no sino, devolver), alerta de cliente esperando (15 min, 9h–21h de SP), notas internas, respostas rápidas da equipe e áudio gravado no navegador (webm → ogg, nota de voz) | 2026-11-03 | `f328b2d4e6a1` | (aqui) | — |
| **325-crm-whatsapp-fundacao** | *(EM PRODUÇÃO 16/11 ~22h10, lote; desligado até as variáveis `WHATSAPP_*`)* Conversas, fundação do CRM próprio (Fase 1 do `docs/PLANO_CRM_PROPRIO.md`): webhook assinado da Cloud API com aviso cru e varredura, conversa/mensagem/mídia idempotentes, envio de texto/arquivo/modelo com janela de 24 h e trava local, eco da coexistência, tela `/conversas` (Comercial/Superadmin) | 2026-10-30 | `e325a7c1d9f2` | (aqui) | — |
| **321-novidades-para-a-equipe** | *(EM PRODUÇÃO 29/10 ~03h35, lote)* Fluxo "novidades para a equipe": `scripts/novidades.py` lista o que entrou na `main` desde o marco `docs/novidades/ULTIMO_AVISO` (data de produção e ⚠ "desligada" lidos deste documento), `--rascunho` monta `docs/novidades/<dia>.md`, `--marcar` fecha a rodada; gancho `pre-push` lembra quantas mudanças estão sem aviso; skill `manto-novidades` escreve uma mensagem de WhatsApp por grupo (vendas, casting, ensaios, figurinos, redes sociais) que o dono cola à mão. Primeira rodada: 21 mudanças de 14/10 a 27/10 mais a 322 | 2026-10-28 | — | (aqui) | ver Registro |
| **323-nota-pedida-ao-superadmin** | *(EM PRODUÇÃO 29/10 ~03h35, lote)* A nota pedida chega ao Superadmin: ligar "Precisa de nota fiscal" pede a nota em qualquer porta (antes a edição não pedia), a venda guarda os dados da nota (documento do tomador, ISS retido + município, referência, observações), a Home do Superadmin ganha o painel urgente "Notas a emitir" com a discriminação pronta e "Inserir nota", e cada Superadmin recebe um e-mail por nota no formato da 319 | 2026-10-28 | `d323b5a1c0e7` | (aqui) | Registro |
| **309b-visita-magica-30-minutos** | *(EM PRODUÇÃO 29/10 ~03h35, lote)* Hotfix da 309: a Visita Mágica no orçamento dizia "visita padrão, até 1h"; passa a "visita de até 30 minutos" e ganha "o que inclui" (texto da arte da campanha) em itálico sob o preço, na mensagem e no PDF — campo `detalhes` do produto, editável na tabela de preços; a tabela salva antes é corrigida ao carregar | 2026-10-28 | — | (aqui) | ver Registro |
| **317b-ligacao-de-contratos** | *(EM PRODUÇÃO 28/10, madrugada)* O contrato da ClickSign acha a venda quando data + telefone não bastam: mesmo telefone a um dia, formulário do mesmo telefone e data ligado a um evento (festa remarcada), e-mail no lugar do telefone e **tema por palavra** ("Arraiá com o Snoopy" × "SNOOPY + CHARLIE"); a venda cancelada certa liga (o PDF não entra no cancelado) e o envelope cancelado na ClickSign sem venda sai de "A conferir". Nos 246 envelopes desde 01/06: 57 a conferir → 16, 19 vínculos novos conferidos um a um | 2026-10-28 | — | (aqui) | ver Registro |
| **322-o-que-o-casting-fecha** | *(EM PRODUÇÃO 28/10 ~03h25)* O casting vê o que está fechando: cada personagem mostra o tipo vendido no orçamento (`event_roles.perfil_vendido`; sem orçamento, as marcas cantor/maquiagem); personagem com maquiagem traz a vaga de Maquiador em criação, edição e vínculo (`casting_ops.garantir_vaga_de_maquiador`); "adicionado pelo sistema" nas vagas automáticas e "inserido pelo comercial" no talento do formulário; maquiagem só muda pelo superadmin na edição | 2026-10-28 | `c322a7e1b9d4` | (aqui) | — |
| **320-voltar-sem-perder-o-lugar** | *(EM PRODUÇÃO 27/10 ~19h10)* Voltar sem perder o lugar: catálogo público, gerenciador de catálogo e banco de talentos guardam busca/filtros/aba/página no endereço e voltam na mesma rolagem (`useRestaurarRolagem`); "Voltar" do detalhe volta pelo histórico quando a pessoa veio da lista. Todo arquivo do app interno abre num visualizador dentro do sistema (foto, PDF pelo pdf.js, "Voltar" e "Baixar") — o iPhone com o sistema na Tela de Início não prende mais. No app instalado, "Catálogo" do menu abre na mesma janela com "← Voltar ao sistema" | 2026-10-27 | — | (aqui) | ver Registro |
| **314-gastos-extras-filtros** | *(EM PRODUÇÃO 27/10 ~19h)* A `/gastos` ocupa a tela inteira e para de rolar para o lado (tabela de 7 colunas a partir de `xl`, cartões abaixo); cada gasto ganha uma **situação** do servidor (aguardando aprovação, a pagar, no banco, pago, rejeitado); à vista só o que pede ação, **"Pagos" e "Rejeitados" recolhidos**; cartões-filtro, busca, categoria, desembolso e mês, como em Pagamentos, com o estado na URL | 2026-10-27 | — | (aqui) | ver Registro |
| **310-pagamento-loja-virtual** | *(EM PRODUÇÃO 23/10 ~19h, lote)* O pagamento da loja de conversas pela InfinitePay ligado com segurança para o Natal: `decidir_pagamento` é a única regra que transforma pagamento provado em venda ou devolução (o mesmo horário não se vende duas vezes, venda paga nunca regride); o aviso grava e responde, e a varredura reprocessa; o retorno do checkout vira segunda prova; interruptor "pagamento da loja ligado" que nasce desligado; "Pagamentos a conferir" e "Cancelar e abrir devolução"; trava da operadora fora da produção, limite por família (`X-Manto-Client-Ip`) e segredo fora dos logs | 2026-10-20 | `e8b4a1c7d310` | (aqui) | ver Registro |
| **318-pix-recebido-por-email** | *(EM PRODUÇÃO 23/10 ~19h, lote)* O PIX que cai no Inter (MEI e Prime) é lido do aviso por e-mail e **liga sozinho à venda** quando é óbvio (uma venda com o valor + nome ou "já pagou antes" + DKIM do Inter); quando há dúvida, "É esta?" de um clique para Comercial/Financeiro/Superadmin em `/pix`. Conta que recebeu em cada pagamento, recebido por conta × mês, duplicata com o comprovante manual, repasse "Prime Dreams". Ensaio em 334 PIX reais: 0 ligação automática errada | 2026-10-22 | `d318a4c9e2b7` | (aqui) | ver Registro |
| **317-contratos-clicksign** | *(EM PRODUÇÃO 23/10 ~19h, lote)* O **contrato da ClickSign** se liga sozinho à venda (data + WhatsApp do nome do envelope, tema no empate), a situação fica clara no evento, num painel **"✍️ Contratos"** da Home e em `/vendas`, o PDF assinado entra sozinho nos anexos e o **"📝 Cobrar contrato"** copia a mensagem que explica a conversa da ClickSign no WhatsApp e registra quem cobrou. Sincronização incremental pela API v3 (aviso HMAC que só dispara + conferência a cada 30 min + `flask clicksign-sincronizar`); "A conferir" para o que não tem candidato único | 2026-10-22 | `d3c7a1e5b317` | (aqui) | ver Registro |
| **315-pedido-de-cancelamento** | *(EM PRODUÇÃO 23/10 ~19h, lote)* Item 2a do backlog: o Comercial **pede o cancelamento pelo sistema** (motivo, alcance numa venda de vários dias, devolução combinada com a cliente), cada Superadmin é avisado no sino, só o Superadmin fecha o pedido (recusa, cancela ou exclui o vazio) e quem pediu recebe a resposta; o pedido com corte por papel na tela, na fila e no portal, na faixa do topo e no selo da agenda | 2026-10-22 | `d8b4e15f2c31` | (aqui) | Registro |
| **319-aviso-gasto-extra** | *(EM PRODUÇÃO 23/10 ~19h, lote)* O e-mail de gasto extra pendente diz o que é **na notificação do celular**: assunto "Gasto extra R$ valor · descrição", prévia com categoria, quem lançou, pagamento, comprovante e evento; botão "Revisar gasto" para `/gastos` | 2026-10-22 | — | (aqui) | ver Registro |
| **316b-guia-de-texto** | *(EM PRODUÇÃO 23/10 ~19h, lote)* O guia de tom e o glossário da 316 saem da spec, que ninguém abre sozinho, e entram na **constituição como Princípio XV** (v3.1.0). O XV traz o tom por superfície, o glossário único e o que um ajuste de texto não toca, e cria o portão "texto revisado pelo XV". Ponteiros no `CLAUDE.md` §5, no `docs/00` §5 e nos templates de plano, checklist e tarefas | 2026-10-23 | — | (aqui) | ver Registro |
| **316-tom-dos-textos** | *(EM PRODUÇÃO 22/10 ~10:36)* Revisão de **português e tom** em todas as superfícies: app interno operacional (Inserir comprovante, Situação, Excluir × Remover, estados vazios "Nenhum …", sem "dá para"/"aqui"/"Pronto."), site público lúdico e claro, portal cordial; e-mails e mensagens de erro da API no mesmo guia. 505 trocas de texto visível em 168 arquivos, nenhum identificador, enum, código de erro ou texto jurídico | 2026-10-22 | — | (aqui) | ver Registro |
| **313-desconto-e-pix-na-calculadora** | *(EM PRODUÇÃO 22/10 ~04:58)* Item 3b do backlog, parte 1: o **desconto negociado** na calculadora (em % ou "fechar [duração] por R$", sobre o total), a proposta com "de/por", o **PIX que vale o maior** entre 5% e o desconto, o BV a repassar que acompanha; a **ordem da conta** da Q7 (o acréscimo em R$ uma vez, o BV sobre tudo) só no orçamento novo (`versao_conta: 2`); o evento nasce com o cheio e a venda, e o BV encolhe pelo cheio | 2026-10-21 | `—` | (aqui) | — |
| **312-cancelado-fora-das-listas** | *(EM PRODUÇÃO 21/10 ~18:20)* Item 1c do backlog (3ª entrega da 303): o **cancelado sai de toda lista** (Dia, busca, fichas, seletores, filas 3D, painel do grupo, conflito de agenda) e se vê só na **página de Cancelamentos** (agora também do Financeiro, com filtros), no **card "Cancelamentos do período"** (DRE e Comercial) e na tela dele, que fica **só para consulta** fora os dados de venda, o motivo e os desfazer; motivo e autor só para Comercial, Financeiro e Superadmin; o Casting ganha a pendência "excluir e avisar" | 2026-10-20 | `—` | (aqui) | — |
| **185b-tags-por-virgula** | *(EM PRODUÇÃO 21/10 ~18:17)* O campo Tags do produto do catálogo separa pela vírgula no **texto**, não só pela tecla: no celular (`key: "Unidentified"`) e ao colar "a, b, c" tudo virava um chip só. Colar lista em linhas também separa, e o texto digitado sem Enter entra no Salvar em vez de sumir | 2026-10-21 | — | (aqui) | ver Registro |
| **299b-cobranca-a-qualquer-momento** | *(EM PRODUÇÃO 21/10 ~18:17)* O "💰 Cobrança" do menu do evento deixa de esperar o vencimento (2 dias antes do evento, na falta de data combinada ou parcela): a mensagem se copia a qualquer momento. Continuam travados o outro evento do grupo, a venda fora das listas, a cortesia, o sem valor, o simbólico e a quitada | 2026-10-21 | — | (aqui) | ver Registro |
| **311-aviso-prazo-pagamento** | *(EM PRODUÇÃO 20/10 ~17:40)* Comando `flask campanha-prazo-pagamento` avisa o banco de talentos de que o cachê sai em **até 3 dias úteis**, prazo do termo desde 06/04/2026. Tem duas versões: quem aceitou recebe a data do aceite e o link `/termos`; quem não aceitou (128 de 309) recebe o caminho do primeiro acesso. A tela `/portal/termos` volta a dizer quando a pessoa aceitou (`terms_accepted_at` em São Paulo) | 2026-10-20 | — | (aqui) | ver Registro |
| **306b-motivo-editavel** | *(EM PRODUÇÃO 20/10 ~12:00)* O motivo do cancelamento passa a ser **editável por Superadmin e Comercial** ("Editar motivo" no banner do cancelado; `PATCH /api/events/<id>/motivo-cancelamento`): vale para os dias do grupo cancelados com o mesmo motivo e troca o texto antigo no histórico (`EventLog` e `AuditLog`), com uma linha "Editou o motivo do cancelamento" sem o texto antigo. Nasceu de um cancelamento real na manhã do deploy da 306, em que o motivo citava o que a cliente tinha dito | 2026-10-20 | `—` | (aqui) | — |
| **306-dinheiro-do-cancelamento** | *(EM PRODUÇÃO 20/10 ~09:30)* Cancelar devolvendo o dinheiro: devolução **Tudo, Parte ou Nada** com prévia, e o que a Manto **retém** (pago − devolvido) entra na **DRE do mês do cancelamento** (+400, não −600), na **comissão** e no **BV** na mesma proporção, por reconciliação no primeiro repasse aberto (fecha a **224g**: o estorno com a data da venda). Cancelar todos os dias de um grupo, só um dia (a venda diminui) ou só o 1º (a venda passa ao dia seguinte); o marcado "Sumiu do Google Agenda" passa a se cancelar; cachê pago recusa; os ensaios caem, o elenco e as equipes são avisados, e a multa ao elenco vira Gasto Extra. Só o Superadmin real corrige a venda do cancelado, e tudo se recongela. Três tabelas novas (congelado do ato) | 2026-10-19 | `c5d2f7a9e306` | (aqui) | — |
| **309-produtos-de-tabela** | *(EM PRODUÇÃO 20/10 ~09:15)* A Visita Mágica do Papai Noel passa a ser vendida como **produto de tabela**: bloco `produtos` no `pricing_config` (preço FIXO por visita — 2.500 / 3.600; 5.000 / 6.500 em 24 e 25/12 —, composição de vagas com cachê "pela tabela", noturno e maquiagem embutidos), card com `Combobox` na calculadora, preço somado DEPOIS do markup e fixo nas 4 colunas e na régua, coordenador do produto não cobrado em dobro, UM maquiador por orçamento, mensagem/PDF com o bloco do produto e UM valor quando só há produto. As vagas do evento nascem das vagas congeladas do produto com teto = cachê da tabela na data do evento (Noel 600 / Ajudante 270 / Coordenador 250 / Maquiador 250; 1.000 / 650 / 500 na faixa) no prefill, na criação e no vínculo 273. "Papai Noel" volta a 600 e "Ajudante do Noel" a 270 (a 307 tinha posto 712/423 por engenharia reversa e o casting pagava o teto) por migração inversa guardada; script `rebaixar_tetos_noel_309.py` para os tetos já gravados. Faixa sem preço → estimativa marcada; validação por campo no `POST /settings`; EducaManto neutro | 2026-10-19 | `—` | (aqui) | — |
| **308-casting-sem-compromisso-interno** | *(EM PRODUÇÃO 19/10 ~22:15)* Os painéis Casting e Figurino da Home deixam de listar evento marcado com 🟧/🟠 (compromisso interno — a mesma marca da 299), o que tira também o `🟧 - ENSAIO` que escapava do filtro de ensaio pelo hífen. O SUPERADMIN ganha **Dispensar** na linha e **Restaurar** na lista de dispensados, direto da Home; Casting não dispensa (decisão do dono) | 2026-10-19 | `—` | (aqui) | — |
| **307-natal-papai-noel-calculadora** | *(EM PRODUÇÃO 16/10 ~01:25)* A tabela de preços ganha o bloco **datas especiais** (faixa "Véspera e Natal": 24 e 25/12, markup 3,34, cachês Noel 1.000 / Ajudante do Noel 650 / coordenador 500, piso 650 para os demais, nota da mensagem) e a calculadora passa a aplicá-lo **pela data do evento**: Noel sozinho ≈ R$ 5.010, Noel + ajudante ≈ R$ 7.181, sem o acréscimo "Outro" que a comercial somava à mão em 65 % dos orçamentos de Noel. A tabela normal ganha "Papai Noel" 712 e "Ajudante do Noel" 423 (→ R$ 2.501 / R$ 3.601 até 23/12) por migração guardada. O **teto de cachê das vagas** segue a mesma faixa pela data do evento (criação e vínculo 273) — antes o acréscimo manual não chegava ao artista e o casting ficava preso em 600. Card novo na Config. de Preços (validado no núcleo, 400 apontando o campo), aviso dourado e dica na calculadora, "Gerar Orçamento" travado durante o recálculo, PDF com a nota em itálico; EducaManto neutro | 2026-10-15 | `—` | (aqui) | — |
| **305-bv-do-orcamento-no-evento** | *(EM PRODUÇÃO 15/10 ~02:49)* O BV do orçamento passa a chegar ao evento no valor certo — **em reais, na proporção da venda** (R$ 100,00 no exemplo da D2, não R$ 130,95) — com **quem recebe e o PIX obrigatórios**, na criação e no "Vincular e aplicar"; a venda digitada à mão acende um alerta com "Lançar o BV"; o BV a pagar acompanha a venda que muda depois; o editor de Acréscimos deixa de apagar o PIX, "despagar" BV, descartar valor com vírgula e calcular a comissão com o BV velho. O passado fica como está (corte pelo momento do deploy) | 2026-10-14 | `—` | (aqui) | — |
| **298b-sinonimos-do-formulario** | *(EM PRODUÇÃO 14/10 ~19:28, merge `f1fbd46`)* A idade do aniversariante (70 respostas desde 01/06) e o telefone da assessoria (36) das respostas do WhatsForm não chegavam ao cadastro do evento: a 298 adivinhou o slug da idade (`idade_do_aniversariante`, que nunca existiu) e não tinha o da assessoria. Duas tuplas em `SINONIMOS`; pergunta criada no editor continua só nas respostas do formulário (decisão do dono) | 2026-10-14 | `—` | (aqui) | — |
| **267c-hotfix-trava-do-lote** | *(EM PRODUÇÃO 14/10 ~19:28, merge `0feb425`)* "A gente paga, marca como pago, ele muda e depois ele volta para o banco o valor total, sendo que parte já foi paga." O seletor do item de comissão da Planilha regravava **todas** as linhas do ciclo, inclusive as pagas; o "Não pago" de um item misto devolvia o pago a "a pagar" e a ressincronização o recalculava pela venda de hoje. Agora o lote só mexe no que não foi pago (com trava de linha), o pago sai num item à parte ("— pago"), e desfazer pagamento é só do Superadmin, com motivo no histórico do evento — nas quatro portas e na tela antiga | 2026-10-14 | `—` | (aqui) | — |
| **215b-hotfix-taxa-e-vendedor** | *(EM PRODUÇÃO 14/10 ~19:28, merge `0bdda93`)* A tela nova deixava a Comercial mudar a **taxa de comissão** e trocar o **vendedor** de qualquer evento (aba Comercial e edição completa), e a comissão a pagar ia junto — a tela antiga só deixava o Superadmin mudar a taxa e o Financeiro/Superadmin trocar o vendedor. Volta a regra: 403 com o campo nomeado, campos travados com o motivo; reenviar o valor de sempre passa | 2026-10-14 | `—` | (aqui) | — |
| **304-loja-natal-papai-noel** | *(EM PRODUÇÃO 14/10 ~19:28, merge `34198e1`)* A loja de conversas (`alo.*`) ganha a cara do Natal das artes de marketing — paleta `alo.*` própria (o catálogo não muda), Playfair Display, foto do Noel — e a copy da estação num arquivo só (`lib/lojaTema.ts`): os dois formatos (**ou** chamada ao vivo, onde a criança pode mostrar a cartinha, **ou** vídeo gravado), FAQ da loja, dicas do formulário por formato, nenhum pronome que presuma menina. A campanha "Uma chamada com o Papai Noel" nasce **em rascunho** por script (o botão "Nova campanha" não cria nada — `docs/05` 88), em `/v/papai-noel`, com preços zerados; publicar passou a recusar preço zero. E-mails da loja no tema, saudando o adulto. Prévia de link fixa da estação em `/catalogo/v*`. De passagem: "Escolher outro horário" levava a página branca em `alo.*`, e o prazo do vídeo aparecia um dia antes | 2026-10-13 | `—` | (aqui) | — |
| **303-sync-nao-apaga-venda** | *(EM PRODUÇÃO 01/10 ~11:18, merge `c1b0d41`)* A limpeza do sync apagava todo evento do mês que faltava na lista do Google, com venda, comprovantes, contrato e escala — inclusive o que só tinha **mudado de mês** (o 1275 virou o 1287, sem venda). Agora cada evento fora da lista é **conferido no próprio Google** (três desfechos; o `get` devolve o apagado com `status: cancelled`): o vazio é apagado, o com dinheiro fica **marcado** "Sumiu do Google Agenda" com aviso no sino, o que mudou de data vai à data nova no mesmo registro, e na dúvida nada acontece. Faixa fixa para Superadmin e Comercial, selo na agenda, banner e **"Devolver ao Google Agenda"** (travado fora da produção), "Sincronizar" que confere antes de mexer, cancelar e excluir recusam o marcado até a segunda entrega, e o portal diz "Evento em confirmação". De passagem: exclusão de pai vazio com ensaio deixou de estourar, e evento cancelado saiu da avaliação do portal | 2026-09-30 | `a7c3e91f4d28` | (aqui) | — |
| **302-portal-detalhes-do-evento** | *(EM PRODUÇÃO 22/09 ~17:56, merge `21db6b9`)* "No portal do artista não aparece o horário final do evento. E eu queria pensar contigo quais informações aparecem hoje para o artista." O levantamento achou três coisas maiores que o pedido. **(1)** O horário final **já chegava ao navegador e era descartado** pela tela — `_role_summary` serializava `end_at`, o tipo do front declarava o campo e nenhuma tela o desenhava. **(2)** O **ensaio é invisível para quem vai ensaiar**: ensaio é evento-filho (`parent_event_id`), com data, hora e local próprios, e **nenhum dos 98 eventos ENSAIO tem elenco** — o elenco fica no show, e o portal lista escalações; são 54 ensaios, todos com data/hora/local, caindo **2 a 4 dias antes** do show. **(3)** Maquiagem e saída existem desde sempre e **pararam de ser preenchidas**: 19 e 24 dos 475 eventos do espelho, e **zero** dos 64 futuros — expor sem mexer no processo interno não mudaria nada, então a feature também acende um chip de pendência na tela do evento. O bloco "Antes do evento" é **recolhido e ausente quando não há nada**, a pedido do dono ("para não ficar poluído"), e aparece também no card de **Convites**, onde muda uma decisão ainda não tomada — 2 dos 4 convites pendentes são de eventos que já têm ensaio marcado. "Personagem" vira **"Função"** para cargo (289 das 731 escalações) nas **três** superfícies que o artista lê: portal, e-mail e WhatsApp — as duas últimas também mandavam o código cru do banco (`Maquiagem: 14:00 — manto`). A seção Histórico **sai da Agenda**, o que desfaz metade da **229** de propósito: a causa que ela tratou era a duplicação de nome entre duas listas, e o link de avaliar era remédio do sintoma; o payload continua entregando `history` porque backend e frontend sobem separados. Achados de passagem: o evento que **termina no dia seguinte** lia-se como vinte horas de trabalho (34 no espelho), o ensaio **já realizado** ficava no bloco de preparação (janela garantida por construção), e o N+1 de `role.event` — anterior à feature — custava 19 consultas para 13 escalações contra 8 para 1 | 2026-09-22 | `—` | (aqui) | — |
| **301-orcamentos-visiveis-comercial** | *(EM PRODUÇÃO 22/09 ~11:22, merge `fad410f`)* "Todas as pessoas do setor comercial devem poder ver e abrir orçamentos de outras pessoas. Isso era assim até algum tempo atrás." **Causa → efeito:** em 20/05/2026 o commit `6b191e4` removeu de propósito o filtro por dono do histórico ("todos veem todos os orçamentos"); em 23/07/2026 a migração do módulo para React (**feature 177**) o **reintroduziu**, porque o contrato dela (`specs/177-.../contracts/api-endpoints.md:119`) descrevia o código de dois meses antes — `routes.py:714` já não tinha o filtro no dia em que aquilo foi escrito. A regressão durou **dois meses** e contaminou mais duas superfícies no domínio Agenda: a aba Comercial do evento (239) e o vínculo orçamento↔evento (273). O sintoma mais nu: uma pessoa do COMERCIAL sem orçamentos próprios abria o histórico e via **tela vazia**. A 301 devolve a leitura a todo o comercial (listar, abrir, recalcular, PDF, reenviar e-mail), mantém **uma** trava de autoria — o `DELETE` — e **aperta** a de escrita do vínculo: vincular é livre, mas trocar, desvincular e **re-aplicar** sobre vínculo alheio viram 409 nomeando o autor. O re-aplicar escapava da guarda antiga e só não vazava porque o 404 do alvo vinha antes; derrubá-lo sem apertar deixaria qualquer colega reescrever `sale_value` e `sale_date` — e `sale_date` decide o mês da comissão (267b). Pelo mesmo motivo a queda do 404 é **condicionada ao papel**: o FINANCEIRO passa no gate do endpoint e ganharia de brinde o poder de vincular venda alheia. Reenvio de orçamento de outra pessoa passa a ser auditado. A tela deixa de **deduzir** permissão da ausência de dado no payload (`pode_gerir`, `pode_excluir`), e o contrato da 177 recebe nota de regra superada, para a próxima reescrita não repetir o caminho | 2026-09-21 | `—` | (aqui) | — |
| **300-catalogo-rapido** | "Clico em Gerenciar catálogo e demora muito para carregar." Eram **duas** causas independentes, e o tamanho da resposta (199 KB) não era nenhuma delas: (1) **uma consulta ao banco por produto, várias vezes** — nenhum ponto do caminho do catálogo tinha carregamento antecipado, e `cover_image` é property sobre `images[0]`, então pedir a capa carrega a coleção inteira de fotos: 1.846 consultas no gerenciador (2.320 na aba Personagens), 917 na vitrine, 492 na grade de categorias; (2) **458 capas em tamanho original dentro de caixas de 32 a 64 px** — 95,4 MB pedidos de uma vez, sem carregamento sob demanda, porque a decisão 7 da 270 deixara o ERP interno fora das miniaturas. `selectinload` no ponto que precisa (não no `models.py`), `assetUrl(url, { largura })` nos 8 pontos de render do gerenciador e nas 2 lacunas que a 270 deixou na vitrine (grade de categorias e lista de desejos), `<Foto>` com `loading="lazy"`, `GET /api/admin/catalogo/categorias` (a edição baixava 199 KB para desenhar 39 opções) e pausa de 300 ms nas duas buscas que consultam o servidor (a da listagem e a do elenco). **Sem paginação — medido que não é preciso.** Achado de passagem: a ordem de `category_names` e de personagens empatados nunca foi garantida; virou explícita **por `id`, o que reproduz a produção em 458 de 458**. A revisão pré-deploy (9 achados, todos confirmados) pegou que a primeira escolha — ordem alfabética — trocaria as etiquetas de 123 cards da vitrine, e que a busca Adotar/Vincular mostrava linhas de outra busca com o botão ativo | 2026-09-16 | `—` | (aqui) | — |
| **299-sem-valor-cobrancas** | A Home cobrava cada evento sozinho (o grupo 344 aparecia devendo R$ 2.430 pagos num outro evento do grupo), escondia 25 vendas com metade paga até a véspera, acusava dívida por centavos e não mostrava as 6 vendas sem valor. Núcleo único `cobranca_ops` (Home + página do evento): o grupo é uma venda só, vencimento data combinada > parcela > 2 dias antes (nunca antes da venda), folga de R$ 1,00, sinal pendente só sem data combinada e sem cronograma. Dois painéis, "Cobranças" e "Sem valor", com selos em pt-BR, cards e total só com o que é para agir e painel que nunca some em silêncio. "Valor a definir" no cadastro no lugar do R$ 0,01 (recusado também na aba Comercial); "Pôr o valor" em 2 cliques; comissão tardia no mês do valor | 2026-09-15 | `—` | (aqui) | — |
| **298-formulario-vira-evento** | A Home dizia "1.347 formulários sem evento" contando o histórico importado do WhatsForm; desde 01/06 eram 36, e 7 deles já tinham o evento da cliente na agenda. Corte pela CHEGADA do formulário (meia-noite de SP da `release_date`; `created_at` é UTC ingênuo); todo formulário desde o corte tem destino — evento, encerrado com motivo ou a lista da Home ("Formulários sem evento na agenda", dois grupos, cor por urgência dita também em palavras, uma linha por telefone com "Este é o que vale", sugestão de evento a ±3 dias com descarte definitivo). Núcleo ÚNICO de vínculo (três caminhos gravavam `event_id` à mão; `link_event` sobrescrevia), cliente nos dois sentidos sem trocar ninguém, aviso do sino apagado para todos, 409 "já tem destino" em todos os caminhos — no `POST /api/events` ANTES do Google, com `FOR UPDATE`. Cadastro de evento preenchido pelo formulário nos dois vocabulários (site e WhatsForm) com selo "do formulário", alertas no campo e Salvar nunca desabilitado. Dois comandos de correção única pós-deploy | 2026-09-11 | `e5a1c7d93b20` | (aqui) | — |
| **263b-hotfix-proxy-vazamento-sockets** | O `manto-frontend` morreu por memória duas vezes (08/09 e 10/09) com o processo Node em 85 MB: os outros 432 MB eram buffer de recepção TCP no kernel (`sock` do cgroup) em 142 sockets com o backend. O http-proxy só solta o upstream em `req 'aborted'`, que em Node ≥ 16 não dispara para GET cujo cliente some durante a resposta; o `proxyRes` ficava pausado e o socket em CLOSE_WAIT com a fila cheia — em mídia sem prazo nenhum desde a 263. Ganchos de `res 'close'` (`proxyReq.destroy()` e `res.on('pipe') → origem.destroy()`) e o inverso (`proxyReq 'close' → res.destroy()`, para o cliente não ficar mudo quando o Flask some), mídia com prazo de inatividade de 10 min em vez de 0, `requestTimeout` de 30 min (o default de 5 min respondia 408 a upload longo) e linha `[vida]` no log. `verify_263b` 21/21 no branch, 9/21 na `main`; três lentes adversariais sem refutação | 2026-09-11 | `—` | (aqui) | — |
| **297-nfc-moldura-e-menu** | Os vídeos das tags NFC não tocavam porque eram os arquivos CRUS da câmera (4K, até 76 Mbps, 147 MB para 16 s) — íntegros e servidos certo, mas impossíveis de carregar em rede móvel. Pipeline de conversão em thread de fundo (1080 de largura, H.264+AAC, ~15 MB por 30 s) com a **moldura PNG do sistema gravada na borda** por `scale2ref` (uma moldura serve a qualquer tamanho); guarda um MESTRE sem moldura para reprocessar sem pedir o vídeo de volta. `/nfc/<code>` vira máquina de cenas — capa (o toque é o que libera o áudio), abertura, menu de três botões e mensagem especial com **recado da cliente**, que toca o sino da 272. Corrige de carona: corrida entre substituir e converter, `aspect-video` em vídeo vertical, MIME `video/m4v` inexistente, `errorhandler(429)` ausente (13 rotas públicas devolviam HTML cru) e o upload da tag sem isenção do prazo do proxy | 2026-09-09 | `c9f4a2b71e60` | (aqui) | — |
| **296-revisao-harness** | Revisão do harness pós-Railway: constituição 3.0.0 (esteira em dois níveis, Regra Zero de numeração em `specs/`, XIII RBAC e XIV configuração/efeito externo novos, seção Operação e Deploy, Portões reescritos), `CLAUDE.md` e `DEVELOPMENT.md` reescritos, Spec Kit funcional num clone limpo (scripts bash versionados, templates adaptados, `.claude/` versionado com skills `manto-verify`/`manto-deploy`/`manto-conferir-tela` e `deny` no `settings.json`), `validar_startcommand.py` lendo o `render.yaml`, `railway.json`/`nixpacks.toml` apagados, `docs/00`/`01`/`05` com o Render como presente | 2026-09-08 | — | (aqui) | — |
| **295-cookie-de-sessao-orfao** | A causa raiz que a 294 tornou visível: a feature 144 gravou cookies `session` no domínio `.mantoproducoes.com.br` para o `beta.*`; o beta morreu, a variável foi desligada, e o cookie ficou nos navegadores. Quem logou naquele período manda DOIS `session` na mesma requisição e o Werkzeug entrega o primeiro — com o mesmo `Path`, o mais antigo (RFC 6265 §5.4), que é o órfão. Login grava o cookie bom, a requisição seguinte é lida pelo órfão, 401 para sempre — e nenhum login conserta, porque o servidor não escreve mais naquele domínio. `after_request` recolhe o órfão quando chegam dois `session` e ninguém se autenticou (a sessão que funciona nunca é tocada; a 401 já carrega a cura), `SESSION_COOKIE_DOMINIOS_OBSOLETOS` com o domínio do beta no padrão, e o ERP passa a wirar `aoPerderSessao` como o portal já fazia | 2026-09-08 | — | (aqui) | — |
| **294-portal-diz-o-erro** | Print de artista com o cabeçalho logado e "Não foi possível carregar sua agenda": servidor exonerado em três níveis (ORM, gunicorn no ar, caminho público com a sessão real — 200 em 175 ms). O defeito era o portal jogar fora o motivo: `useCurrentTalent` fazia `catch { return null }` e a tela tinha uma frase só para toda falha. Agora 401 em qualquer consulta zera a sessão e leva ao login com `?destino=`, erro de rede/servidor deixa de parecer logout, e `ErroDeCarregamento` mostra causa, botão de tentar de novo e o código do erro | 2026-09-04 | — | (aqui) | — |
| **292/293-fotos-que-somem** | A migração do Railway trouxe o banco e não os arquivos: 40 talentos e 64 fichas de figurino apontam para fotos que não existem mais, e o campo nunca ficou NULL — o front montava um `<img>` que respondia 404. `<Foto>` com fallback (o `onError` do React não basta: `error` de imagem não borbulha e o 404 do cache dispara antes do commit), variante por largura para `figurino_photos`, cache longo no `/portal/photo`, rotação gravando caminho novo, `pillow-heif` + `COMPRESS_EXTS` derivado, os 9 caminhos que gravavam cru passando por `save_file`, `MANTO_SEM_THREADS`, e os comandos `midia-orfa`/`fix-heic`/`campanha-fotos` (dry-run, dedup no `AuditLog`, link de 7 dias com deep link para `/fotos-documentos`) | 2026-09-03 | — | (aqui) | — |
| **239b-hotfix-carrinho-fora-de-sp** | O botão "🚗 Marcar transporte" não aparecia na maioria dos eventos: `is_outside_sp` só era classificado por CEP ou pela palavra "São Paulo" no endereço, e endereço real de festa não tem nenhum dos dois — 55 dos 104 eventos futuros estavam `NULL` (Porto Feliz, Jundiaí, Alphaville, Belém do Pará…) e `NULL` valia como "não é fora". Geocoding do Google entra entre o CEP e o texto (`maps.cidade_do_endereco`), as edições React reclassificam (`reclassificar_fora_de_sp`), "Estimar via Google Maps" reclassifica, desconhecido mostra o botão e marcar classifica como fora; script de reclassificação com dry-run | 2026-09-02 | `—` | (aqui) | — |
| **267b-hotfix-data-da-venda** | Comissão de agosto da vendedora aparecia como R$ 303,94 na Planilha de Pagamentos (e R$ 5.466,20 na tela de Comissões): 38 vendas sem `sale_date` desde que o React virou a interface primária (04/08) — o formulário Jinja prefilhava a data, o React nascia vazio — e o ciclo `coalesce(payable_from, sale_date)` excluía linha sem data de todo mês. Regra vai para o servidor (`resolver_data_da_venda`: venda nova sem data → hoje; venda antiga sem data não ganha data inventada), ciclo ganha `date(created_at)` como cinto, React volta a prefilhar, backfill com dry-run para 47 eventos | 2026-09-02 | `—` | (aqui) | — |
| **272-notificacoes-internas** | O aviso deixa de ser e-mail e passa a morar no ERP: tabela `notifications` (uma linha por destinatário, `dedupe_key` UNIQUE por usuário, índice parcial de não lidas, `now_sp`), `notificacoes_ops.emitir()` que não comita (fato e aviso na mesma transação quando o fato ainda não comitou), três produtores (resposta de formulário — **substitui o e-mail da 266**, `send_form_response_email` removida; avaliação da cliente, nota ≤ 2 `urgent`; recusa de convite no portal), quatro endpoints sem gate de papel (escopo por dono, 404 alheio, `ate_id` obrigatório), sino no shell via slot `headerActions` + popover + `/notificacoes`, retenção 30/180 d no laço do review-cleanup | 2026-09-02 | `b7d2e4f1a9c3` | (aqui) | — |
| **270-miniaturas-catalogo** | A vitrine e o Banco de Talentos param de baixar o arquivo inteiro para desenhar 64–270px: o motor de `og_ops` vira `Receita` (prévia OG intacta, chave `"1"`) e ganha variantes por largura — `/catalogo/midia/t/<128|320|480|640>/<arq>` (público) e `/uploads/t/<largura>/talent_photos/<arq>` (login, cache `private`) — allowlist fechada, 404 sem gravar, cache por largura em `catalog_thumbs/`/`talent_thumbs/`; `assetUrl(path, { largura })` + `assetSrcSet()` no `@manto/api-client`; tira 128, cards `srcset` 320/480/640 com `sizes` da grade; `flask warm-thumbnails`. Achado: o `.tmp` do motor era único por PID, não por thread — 8 threads corrompiam a mesma miniatura | 2026-09-01 | `—` | (aqui) | — |
| **271-hotfix-corrida-lancamentos** | `GET /api/dashboard` deixa de cair inteiro quando um painel estoura: cada bloco (casting, figurino, ensaio, comercial, formulários, recorrentes) passa por `_bloco()` — exceção vira `rollback` + log com o nome do painel + `None` (o front já trata `None` como "sem painel", mesmo contrato do RBAC por ausência). Geração preguiçosa dos lançamentos recorrentes serializada por `pg_advisory_xact_lock` (não há UNIQUE desde a 121 — a corrida virava duplicata silenciosa); `_ensure_salary_payments` tolera `IntegrityError` da `UNIQUE(user_id, due_date)`. `models.py` deixa de declarar a `uq_recurring_entry_month` fantasma (um `flask db migrate` a recriaria e o startCommand cairia em produção) | 2026-09-01 | `—` | (aqui) | — |
| **269-link-portal-fixo** | O endereço do Portal do Artista nas mensagens copiadas por humano deixa de vir do ambiente: a cobrança de confirmação da Home saía com `http://localhost:5000/` para quem rodava o ambiente local, e **sem link nenhum** quando `PORTAL_URL` não estava setada (no Render ela é `sync: false`, mora só no painel). `PORTAL_PUBLICO` passa a servir as duas mensagens (o convite do evento já tinha o endereço fixo). `PORTAL_URL` continua sendo a fonte dos e-mails do servidor, agora com default real (`PORTAL_BASE_URL`) | 2026-09-01 | `—` | (aqui) | — |
| **268-imagens-catalogo** | Vitrine lenta: as 457 fotos do catálogo tinham mediana de 627 KB e picos de 4,3 MB (a recuperação da 264 gravou os bytes crus do WordPress sem passar por `save_file`) **e** eram servidas com `no-cache`, ~460 revalidações por visita. Cache longo nas duas rotas públicas de imagem (nome é UUID, então é seguro) e `flask compress-images` — que já existia com a mesma receita — passa a alcançar o catálogo, ganha dry-run padrão, backup e correção do `file_size_bytes` que estava mentindo | 2026-09-01 | `—` | (aqui) | — |
| **267-integridade-comissao** | A comissão que bate e o vínculo que não se desfaz sozinho. `ciclo_de_pagamento_expr()`/`liquidar_periodo()` viram fonte única das **quatro** cópias que liquidavam por `sale_date` puro enquanto o item era montado por `coalesce(payable_from, sale_date)` — comissão EducaManto aparecia num mês e era liquidada por outro (docs/05 #1, P0). PATCH em bloco passa a sincronizar comissão por injeção, com `flush()` antes (#6, P1). O número exibido no evento passa a ser o que o Financeiro paga, lido da linha real com a regra canônica como reserva e guarda de evento cancelado (#5, P1), na mesma função que o gêmeo Jinja usa. Invalidação completa do cache financeiro (#2, P0). Núcleo único do vínculo evento↔resposta (`apply_event_link`/`clear_event_link`) e exclusão limpando o rastro. Deep-link do evento para `/financeiro/*` (as duas telas passaram a ler filtro da URL) | 2026-08-31 | `—` | (aqui) | — |
| **266-costuras-funil** | O lead deixa de sumir e o sistema deixa de ser beco sem saída: card de respostas na Home (contadores do mesmo `count_status` dos cartões de `/formularios`, sob o gate que já existia), e-mail de resposta nova para COMERCIAL/SUPERADMIN *(e-mail substituído pela notificação interna da 272)*, auto-associação de cliente pelo telefone (`Client.phone` é UNIQUE) com origem registrada, cliente da resposta nasce `source='formulario'`, e seis travessias de navegação sobre ids que já viajavam no payload (evento→cliente/talento/pré-contrato, ficha→resposta/avaliações, resultado do orçamento→criar evento). Corrige de carona: `delete_client` estourava FK com formulário vinculado, `futuros_sem_evento` usava relógio UTC | 2026-08-31 | `a1c7d3e59b02` | (aqui) | — |
| **265-nfc-revisao-videos** | Revisão dos vídeos NFC dentro de `/3d/tags`: aba "Vídeos" (KPIs, busca, cards com player agrupados por evento/cliente direta/estoque, fila "Sem vídeo"), coluna Vídeo na tabela, player no diálogo e endpoint espelho admin da mídia — assistir pelo ERP **não conta acesso** e serve tag desativada. `window.confirm` da remoção virou `ConfirmDialog`. Componentes extraídos para `components/nfc/` | 2026-08-28 | `—` | (aqui) | — |
| **264-pos-railway** | Suspensao do Railway -> producao no Render (dump 27/08), midias recuperadas (catalogo 88%, figurinos 90%, talentos 99%), backup automatico p/ Drive compartilhado, upload de documento no portal, e-mail a 42 talentos. Pegadinhas: SA sem cota no My Drive (so Shared Drive); deploy do Render limpa /tmp e mata nohup | 2026-08-28 | `—` | (aqui) | — |
| **263-endurecimento-concorrencia** | Incidente de lentidão (11:50–11:56 de 26/08) e endurecimento: `--threads` 4→12 (36 slots), access log com bytes e duração, reciclagem de worker, pool do SQLAlchemy explícito, `preload="metadata"` no player da Revisão, timeouts no Google Maps e no proxy Node, `/health` como sensor. **Em produção em duas partes** (`56bb1c4` + `29788ee`) depois de a primeira tentativa juntar tudo e derrubar a produção. Deixou `scripts/validar_startcommand.py` | 2026-08-26 | `—` | (aqui) | — |
| **262-deslocamento-cliente** | Tri-state de deslocamento na calculadora de orçamento normal: "Evento em São Paulo" (padrão) / "por nossa conta" / "por conta da cliente". No modo cliente o veículo (van/carro) sai da conta, mas os adicionais da equipe (fora-SP e show) continuam; a mensagem e o PDF ganham a frase de responsabilidade; prefill de evento e carrinho (feat. 239) respeitam o veículo não vendido | 2026-08-26 | `—` | (aqui) | — |
| **261-nfc-entregas-video** | "Um vídeo especial para você": entrega de vídeo anexada a uma tag NFC, num modelo de tabela (`nfc_tag_deliveries`) extensível a futuras entregas (foto, link). Upload/Substituir/Remover pela tela `/3d/tags`; a página pública `/nfc/<code>` mostra o vídeo antes do CTA do Instagram quando há um. Arquivo fora de `UPLOAD_FOLDER` (mesmo motivo da feature 205): serve só por endpoint público que revalida tag e entrega ativas a cada requisição, com suporte a `Range`/`206` | 2026-08-24 | `e08e454c4780` | (aqui) | — |
| **260-etapa-pronto-marketing** | Nova etapa "Pronto" no funil de marketing: status intermediário entre "Revisão" (material aprovado) e "Agendado", material pronto para ir ao ar e aguardando dia/hora de publicação | 2026-08-24 | `—` | (aqui) | — |
| **259-portal-reset-sem-senha** | "Esqueci minha senha" do Portal do Artista silenciava para quem nunca criou senha (`password_hash` NULL) — `request_password_reset` exigia senha prévia na condição de match; talento clicava, a tela dizia "enviamos o link", e nada era enviado (caso real: talent 139, Iara, e mais 118 talentos ativos no mesmo buraco). Removida a exigência de senha prévia; o link de reset já define a primeira senha | 2026-08-24 | `—` | (aqui) | — |
| **258-cliente-manual** | Botão "Nova cliente" na tela de Clientes: cadastro manual com nome, telefone, e-mail, empresa, CPF, CNPJ e endereço, reusando o endpoint de cadastro rápido (telefone único; repetido avisa e não duplica nem sobrescreve) | 2026-08-21 | `—` | (aqui) | — |
| **257-hotfix-anexos-persistencia** | Anexos do evento sumiam no refresh: os cinco POSTs de anexo (comprovante, contrato, reembolso, nota fiscal, marcar reembolso cobrado) faziam `db.session.add` sem `commit` — quem commitava era o dispatcher do Jinja. Endpoint novo de listagem de arquivos órfãos no volume + script de recuperação | 2026-08-21 | `—` | (aqui) | — |
| **256-auditor-marketing** | Auditor de marketing semanal (Claude Code local, zero API): lê exports CSV da Meta/Google numa pasta, grava histórico no ERP por endpoints do agente, mantém o Gasto Extra de reembolso de anúncios por plataforma × mês civil (pendente, sem comprovante, congela ao aprovar), relatório por e-mail com barras HTML/CSS, tela `/marketing/desempenho` com SVG próprio, link do post no card, utms do Kommo no cliente | 2026-08-21 | `c4d1e7b2a9f3` | (aqui) | — |
| **255-tags-nfc** | Tags NFC nas peças 3D (luminárias): URL pública imutável por unidade física (`/nfc/<code>`, código aleatório + Nº sequencial humano por produto), geração automática pelo presente 3D, vínculo direto a cliente (campanha sem show), página da estrela "Magia de Sonhar" acendendo, tela de gestão sem exclusão | 2026-08-20 | `a7e2f94c1d58`, `b3f8d27a9e14` | (aqui) | — |
| **254-melhorias-video-catalogo** | Anexar vídeo na Revisão para de falhar em silêncio (pré-validação, barra de progresso XHR, 413/500 de `/api` com envelope); sync ganha janela de graça de 5 min (corrida com o criar evento); busca de personagem mostra o produto e não rouba vínculo; criar produto do catálogo aterrissa na edição | 2026-08-20 | `—` | (aqui) | — |
| **250 / 251 / 252** | Régua de comissão extraída para `comissoes_ops` (450 eventos, zero divergência); acréscimos, parcelas e CRUD de nota fiscal na API | 2026-08-20 | `—` | (aqui) | — |
| **248 / 249** | Comissão volta a sincronizar ao editar venda pela API; núcleo das coleções comerciais sai do formulário Jinja (`comercial_ops`) | 2026-08-20 | `—` | (aqui) | — |
| **246 / 247** | Agrupar/desagrupar eventos na plataforma nova (núcleo `group_ops` + endpoints + tela); satélite rejeita venda com 409 + `leader_id` | 2026-08-19 | `—` | (aqui) | — |
| **244 / 245-remocao-jinja-fases-3-e-5** | Onze blueprints Jinja removidos: oito inteiros (rh, clientes, gastos, revisão, orçamento, formulários, admin, talents) e três parciais (catálogo, figurino, feedback), guardando só as rotas de arquivo, as duas de impressão e o redirect do `/avaliar`. −14.364 linhas. Ferramenta nova: detector de `url_for` órfão | 2026-08-19 | `—` | (aqui) | — |
| **242 / 243-remocao-jinja-fase2-e-extracao** | Portal do Artista Jinja removido (−3.230 linhas) e a lógica que a API viva importava de dentro dos `routes.py` tirada para os `*_ops.py` — cinco módulos dependiam disso | 2026-08-19 | `—` | (aqui) | — |
| **241-avaliar-aponta-para-react** | O link de avaliação da cliente para de cair no Jinja: `/avaliar/<token>` vira 302 para a página React (feature 164, ociosa até aqui) e os geradores emitem o endereço novo. A rota antiga fica para sempre — o token não expira | 2026-08-19 | `—` | (aqui) | — |
| **240-remocao-jinja-fase1** | Remoção do Jinja legado, fase 1: 3 templates órfãos, 1 gif órfão, `travel_estimate` (já sem decorator) e `_is_outside_sp`, rotas `/impersonate/*`. −1.043 linhas, zero mudança de comportamento. Plano completo em `docs/PLANO_REMOCAO_JINJA.md` | 2026-08-19 | `—` | (aqui) | — |
| **239-backlog-agosto** | Carrinho de transporte fora de SP com teto efetivo p/ superadmin; "Técnico de Som (Presença)" sem valor e fora de todos os somatórios; troca de tipo do evento reage sozinha (push do título antes da parte destrutiva); nomes de equipe nunca no título; link do orçamento na aba Comercial; badge de maquiador; Catálogo no topo do menu; link do portal na cobrança WhatsApp; EducaManto (InfoTip, contratação Manto) — 11 itens do backlog | 2026-08-18 | `d1c7b93a2f60`, `e2d8ca4b3071` | (aqui) | — |
| **catalogo-fase-1** | Ficha de figurino direto no item AVULSO; 12 auto-temas achatados; selo Tema×Avulso no gerenciador; ação "virar avulso"; avulsos entram na visão de personagens | 2026-08-18 | `c8f4d92e17ab` | (aqui) | — |
| **vincular-na-criacao (hotfix)** | "Vincular a um Personagem do Catálogo" também na CRIAÇÃO da ficha (deferido pós-criação, padrão da foto); só personagens sem ficha; nome preenchido de brinde | 2026-08-17 | `—` | (aqui) | — |
| **fichas-por-escalacao + adotar-item-honesto (hotfixes)** | Imprimir fichas do evento: 1 folha por escalação (dois "Soldado" saíam como um); busca de adotar item mostra tema/já-adotado bloqueado com o motivo em vez de sumir | 2026-08-17 | `—` | (aqui) | — |
| **cadastro-raiz (hotfix)** | `/cadastro` na raiz do domínio vira o endereço do formulário React; Jinja do cadastro apagado; `FileUpload` copia o arquivo para memória (mata `ERR_UPLOAD_FILE_CHANGED`) | 2026-08-17 | `—` | (aqui) | — |
| **235-educamanto (4ª rodada)** | Gate FECHADO: cenário sai das responsabilidades (sem custo, colunas removidas); personagens×produção derivados dos itens (Cara Limpa+Bonecos+Papai Noel / item Produção); textos aprovados. Aguarda só o "push 235" | 2026-08-17 | `b7e3a91d5c24` reescrita | (aqui) | — |
| **238-teto-autorizado** | Valor salvo por superadmin vira teto efetivo do papel (`max(cache_cap, valor salvo)`) — casting consegue usar o valor autorizado | 2026-08-14 | `—` | (aqui) | — |
| **237-solicitar-ficha** | Botão "Solicitar ficha" no FigurinoPicker → pedido kind `ficha` na fila de Produção e Compras; concluir exige vincular a ficha criada | 2026-08-14 | `—` | (aqui) | — |
| **236-cache-por-duracao** | Cachê por duração real (>4h: base÷4×horas + adicionais); cachê nasce vazio, régua vira só teto invisível | 2026-08-14 | `—` | (aqui) | — |
| **235-educamanto (3ª rodada)** | Som/iluminação viram tabela única por combinação (4.200/2.900/2.900/750, técnicos inclusos) em `pricing_config`; riders reais no PDF | 2026-08-14 | `b7e3a91d5c24` reescrita | (aqui) | — |
| **235-educamanto** | EducaManto por responsabilidades: musicais no lugar de pacotes por nível; snapshot v2 recalculado no servidor; Jinja do EducaManto desligado (gate fechado na 4ª rodada — ver entrada de 2026-08-17) | 2026-08-13 | `b7e3a91d5c24` | (aqui) | — |
| **225g** | Fotos já na abertura do pedido (opcionais, várias, nos três tipos); criação virou `multipart`. **Furo conhecido: `.heic` não é comprimido** | 2026-08-12 | `—` | (aqui) | 163 |
| **225f** | Um menu só ("Produção e Compras") para os três tipos de pedido; a aba virou `?tipo=` na URL e `/compras` passou a redirecionar | 2026-08-12 | `—` | (aqui) | 216 |
| **225e** | Hotfix: menu "Ferramentas" cortado atrás da barra lateral — o painel abria para a esquerda e sumia sob a sidebar `z-40`; lado da abertura passou a ser medido | 2026-08-12 | `—` | (aqui) | 248 |
| **225d** | Padding padrão nas 6 telas coladas na sidebar + busca de figurino unificada no `FigurinoPicker` (`FigurinoSheetPicker` apagado) | 2026-08-11 | `—` | (aqui) | 290 |
| **225c** | Pedido de Compra (3º `kind` de `figurino_producoes`, fluxo `comprado → recebido`, sem migration) + "Revisão" movida de Produção para Marketing no menu | 2026-08-11 | `—` | (aqui) | 323 |
| **235** | O mesmo personagem em vários temas (identidade = ficha de figurino), aba Personagens com termômetro de progresso, e quantos figurinos iguais existem por ficha | 2026-08-11 | `f4a8d61c9e27` | (aqui) | 394 |
| **234** | Fotos do catálogo: reordenar e salvar não gravava posição nenhuma; grade refeita (capa = 1ª foto, arraste por ponteiro, `photo_order` com tokens `new:<i>`) | 2026-08-11 | `—` | (aqui) | 454 |
| **233** | Coordenadora sem ver figurino (a 230 deixou o link levando a 403) e convite automático de quem é escalado na criação/edição do evento | 2026-08-11 | `—` | (aqui) | 513 |
| **232** | Avaliação do portal: detalhar por partes volta a ser o caminho padrão (era cartão opcional abaixo da dobra) e `texto` recupera o sentido de "Show no geral" | 2026-08-10 | `—` | (aqui) | 576 |
| **231** | Confirmações pendentes: painel na home do casting (com cobrança no WhatsApp) e lembrete automático por e-mail com teto de 2 por convite e 1 por pessoa/dia | 2026-08-10 | `e3f7c25a8b90` | (aqui) | 632 |
| **230** | Portal segue a escala e não o convite: escalação não recusada passa a aparecer (26 futuros e 97 passados invisíveis, R$ 36.910), totais batendo com a planilha | 2026-08-10 | `—` | (aqui) | 710 |
| **229** | Portal: link de avaliar também no histórico da Agenda (`RatingLink`); diagnóstico do "acesso travado" | 2026-08-09 | `—` | (aqui) | 766 |
| **228** | `ConfirmDialog` promovido para o `@manto/ui`; exclusão em lote de pagamentos confirma em diálogo, com a soma e o que a busca escondeu | 2026-08-09 | `—` | (aqui) | 819 |
| **227** | Foto do portal saía por rota de staff (255 talentos com ícone quebrado); coordenador passa a ver o figurino do elenco inteiro | 2026-08-09 | `—` | (aqui) | 855 |
| **226** | Planilha de pagamentos no celular: cartões abaixo de `xl`, caixa de busca de volta e adiantamentos em janela sobreposta | 2026-08-08 | `—` | (aqui) | 925 |
| **225b** | Manutenção de figurino: conserto e ajuste do que já existe, com aviso na ficha e no elenco do evento | 2026-08-07 | `d2e6b94c07f1` | (aqui) | 997 |
| **225** | Produção de Figurinos: o trabalho de produzir ganhou registro, responsável, prazo na agenda e custo real | 2026-08-07 | `c1d5a83b64e7` | (aqui) | 1041 |
| **224f** | Conta de recebimento da Loja de Interações Virtuais ganhou tela (estava nula em produção) | 2026-08-07 | `—` | (aqui) | 1106 |
| **224e** | Landing da loja: a raiz do `alo.` caía no catálogo de eventos; agora lista as conversas | 2026-08-07 | `—` | (aqui) | 1123 |
| **224d** | `alo.mantoproducoes.com.br` como endereço curto da Loja de Interações Virtuais | 2026-08-07 | `—` | (aqui) | 1149 |
| **224c** | Estorno de comissão aparecia e descontava em todos os meses; agora só no mês corrente | 2026-08-07 | `—` | (aqui) | 1175 |
| **224b** | Loja de Interações Virtuais destravada: upload de capa na gestão, capa servida em rota pública, editor de FAQ | 2026-08-07 | `—` | (aqui) | 1210 |
| **224** | Evento com dinheiro vira cancelado (não apagado), com devolução ao cliente; exclusão só para Superadmin | 2026-08-07 | `b8e4d27a91f5` | (aqui) | 1255 |
| **223** | Calculadora EducaManto: transporte dobrado no recalcular, Econômico sem adicional por pessoa, NF sem transporte, comissão configurável | 2026-08-07 | `a3f7c19d5e02` | (aqui) | 1315 |
| **222** | Exportar elenco perdeu quatro campos (nascimento/CPF/RG/documento) na migração para o React | 2026-08-07 | `—` | (aqui) | 1368 |
| **221** | Agente auditor financeiro semanal (endpoints + fix de sobrescrita de upload) | 2026-08-06 | `—` | (aqui) | 1395 |
| **220b** | Hotfix: menu "Ferramentas" do evento embaçado no meio | 2026-08-06 | `—` | (aqui) | 1423 |
| **220** | Formulários×clientes×eventos: vínculo endurecido, fila de revisão e histórico da cliente | 2026-08-06 | `—` | (aqui) | 1446 |
| **219** | Email errado do talento: confirmação no cadastro e fila de devoluções | 2026-08-06 | `b4c81ef07d29`, `c5d92fa16e34` | (aqui) | 1507 |
| **218** | Superadmin corrige/exclui faixa de salário; Usuários com filtros; telas desempilhadas | 2026-08-06 | `—` | (aqui) | 1582 |
| **217** | Tema escuro com switch na sidebar, e reestruturação da documentação | 2026-08-06 | `—` | (aqui) | 1657 |
| **216** | Cachê no portal, prévia de link no WhatsApp, contraste e endurecimento de segurança | 2026-08-05 | `—` | (aqui) | 1726 |
| **215** | Tela de evento em abas, com edição inline e buscas visuais | 2026-08-05 | `—` | (aqui) | 1784 |
| **214** | Hotfix: Revendedor EducaManto sem acesso a nada (calculadora incluída) | 2026-08-05 | `—` | (aqui) | 1861 |
| **213** | Acervo 3D: superadmin exclui peça já usada, desvinculando de todos os eventos | 2026-08-05 | `—` | (aqui) | 1896 |
| **212** | Hotfix: diálogos abrindo pela metade, fora da tela | 2026-08-05 | `—` | (aqui) | 1928 |
| **211** | Vitrine: quadro da foto com teto e piso | 2026-08-05 | `—` | (aqui) | 1961 |
| **210d** | Hotfix: navegador preso no bundle antigo (e vínculo de ficha mais óbvio) | 2026-08-05 | `—` | (aqui) | 1996 |
| **210c** | Hotfix: Comercial voltou a enxergar o pagamento do evento | 2026-08-05 | `—` | (aqui) | 2028 |
| **210b** | Hotfix: buscador de pré-contrato mudo | 2026-08-05 | `—` | (aqui) | 2057 |
| **210** | Hotfix: horário deslocado, anexo do evento e orçamento sem saída | 2026-08-05 | `—` | (aqui) | 2092 |
| **209** | Catálogo como espinha organizacional (página própria + fichas + busca) | 2026-08-05 | `e7a1c94f20b3` | (aqui) | 2165 |
| **208** | Restauração do papel ENSAIO (dashboard + agendamento + presença) | 2026-08-05 | `—` | (aqui) | 2214 |
| **206b** | Hotfix: superfícies públicas por link voltaram a abrir sem login | 2026-08-05 | `—` | H2 | 11 |
| **207** | Pacote de melhorias operacionais (5 frentes) | 2026-08-04 | `d9f2b3a41c07` | H2 | 36 |
| **206** | React como interface primária e proxy reverso em produção | 2026-08-04 | `—` | H2 | 101 |
| **205f** | Loja de Interações Virtuais (resiliência a falha de serviço externo) | 2026-08-04 | `c17b3ea94f52` | H2 | 187 |
| **205e** | Loja de Interações Virtuais (registro financeiro segregado e fechamento) | 2026-08-04 | `—` | H2 | 259 |
| **205d** | Loja de Interações Virtuais (presente 3D, fila de produção e entrega do vídeo) | 2026-07-31 | `—` | H2 | 311 |
| **205c** | Loja de Interações Virtuais (efetivação automática da venda) | 2026-07-31 | `—` | H2 | 357 |
| **205b** | Loja de Interações Virtuais (checkout público e soft lock) | 2026-07-31 | `a5c81e0cd247` | H2 | 406 |
| **205** | Loja de Interações Virtuais (fundação + gestão de campanhas) | 2026-07-31 | `f3a9c72e5d18` | H2 | 458 |
| **204b** | Múltiplos Temas por postagem de marketing | 2026-07-29 | `b7d4f81a6e0c` | H2 | 534 |
| **204** | Módulo de Gestão de Marketing e Frequência | 2026-07-29 | `a3c7e1d59f42` | H2 | 589 |
| **203** | Melhorias na Comunicação e Alertas de E-mail | 2026-07-29 | `—` | H2 | 715 |
| **202** | Fila de Impressão dirigida pelo evento | 2026-07-29 | `e4f7b2c9a350` | H2 | 779 |
| **201** | Acervo 3D: uma peça, vários arquivos | 2026-07-29 | `d9e3a5b7c124` | H2 | 837 |
| **200** | Módulo Core de Impressões 3D | 2026-07-29 | `c8d2f4a6b013` | H2 | 906 |
| **199** | Liberação do status 'No banco' para Comissões e Recorrentes | 2026-07-29 | `—` | H1 | 11 |
| **197** | Refatoração do Dashboard de Avaliações de Clientes | 2026-07-28 | `—` | H1 | 68 |
| **196** | Pivot do Pipeline de Vendas para Dashboard Comercial | 2026-07-28 | `—` | H1 | 146 |
| **195** | Autocomplete de Endereços com Google Places e Comboboxes com Busca Visual | 2026-07-28 | `—` | H1 | 216 |
| **194** | Planilha de Pagamentos: cards-filtro, colorização por faixa e soma da seleção | 2026-07-28 | `—` | H1 | 302 |
| **193** | Importação Histórica do WhatsForm (One-time Migration) | 2026-07-28 | `—` | H1 | 387 |
| **191** | Migração do Portal do Artista (React) e Auditoria de Segurança — **portal** | 2026-07-28 | `—` | H1 | 512 |
| **192** | Detalhe do Evento: layout de duas colunas com paridade total da tela clássica | 2026-07-27 | `—` | H1 | 641 |
| **191** | Calculadora de Orçamento: paridade de layout clássico + cálculo reativo — **orçamento** | 2026-07-27 | `—` | H1 | 717 |
| **190** | Paridade e Unificação do Módulo de Orçamentos e EducaManto (React) | 2026-07-27 | `—` | H1 | 775 |
| **189** | Módulo Financeiro de Alta Fidelidade e Consistência (React) | 2026-07-27 | `—` | H1 | 864 |
| **188** | Refatoração e Paridade do Módulo de Formulários | 2026-07-27 | `—` | H1 | 957 |
| **187** | Reestruturação do Módulo de Comissões | 2026-07-24 | `—` | H1 | 1034 |
| **186** | Gerenciador de Catálogo: UX e fluxo Ficha ↔ Catálogo ↔ Venda | 2026-07-24 | `—` | H1 | 1086 |
| **185** | Catálogo Vitrine Completo: Temas, Personagens e Vídeo | 2026-07-24 | `9f1c3a7b5e2d` | H1 | 1135 |
| **184** | Reconstrução do Formulário de Cadastro/Edição de Eventos | 2026-07-24 | `—` | H1 | 1181 |

> **Colisões e buracos de numeração** (a numeração é a chave primária de fato do histórico e não é
> contínua): existem **duas** entradas `191` — a do Portal do Artista em React e a da Calculadora
> de Orçamento, ambas em H1, desambiguadas na coluna Título. A feature **198 não existe** (número
> pulado, não perdido). `206b` foi mergeada depois de `207`/`208`, por isso aparece fora de ordem
> numérica na ordem cronológica do arquivo.

## Índice por assunto

| Assunto | Features |
|---|---|
| Conversas / WhatsApp / Instagram / CRM próprio | 351 (funil por frente), 335, 334, 333, 332, 330, 328, 325 |
| Agenda / evento / formulário de evento | 306b, 306, 303, 299, 298, 233, 231, 215, 210, 208, 192, 184 |
| Loja de Interações Virtuais | 341, 340, 310, 304, 205, 205b, 205c, 205d, 205e, 205f |
| Agenda / evento / formulário de evento | 312, 299b, 306b, 306, 303, 299, 298, 233, 231, 215, 210, 208, 192, 184 |
| Loja de Interações Virtuais | 304, 205, 205b, 205c, 205d, 205e, 205f |
| Impressões e Acervo 3D | 265, 261, 255, 213, 202, 201, 200 |
| Marketing e frequência | 369, 351, 345, 256, 204, 204b |
| Catálogo e vitrine | 185b, 211, 209, 186, 185 |
| Financeiro, comissões e pagamentos | 306, 299, 230, 228, 226, 210c, 199, 194, 189, 187 |
| Orçamento e EducaManto | 362, 309, 307, 305, 262, 214, 191 (orçamento), 190 |
| Portal do Artista | 303 (aviso "em confirmação"; cancelado fora da avaliação), 233, 232, 231, 230, 229, 227, 216, 191 (portal) |
| Design system, tema e acessibilidade | 228, 217, 216, 212 |
| Documentação e economia de token | 359 (vault do Obsidian, decisões em notas), 217 |
| Formulários e pré-contrato | 210b, 188, 193 |
| Avaliações e dashboards | 232, 197, 196 |
| Infra, deploy, proxy e cache de bundle | 340, 210d, 206, 206b, 212 |
| Segurança / RBAC / endurecimento | 216, 214, 206b |

**Runbooks reexecutáveis embutidos no histórico** (procedimento, não registro): carga histórica do
WhatsForm com backup e import — `docs/historico/184-199.md`, entrada **193**. Não há
`docs/04_RUNBOOKS.md`: os demais procedimentos operacionais (refresh do `manto_local`, backup)
vivem em `scripts/db/README.md`, que **não é versionado** (`.gitignore` cobre `/scripts/db/`).

Formato de cada entrada:

```
### <NNN> — <título>            (branch · data do merge · migration)
Motivação · O que mudou (Backend / Banco / Frontend) · Impacto em RBAC e regras de negócio ·
Rotas e endpoints novos/alterados · Riscos e pegadinhas
```

---

## Registro

### 401 — Valor fechado de cachê por pessoa   (401-valor-fechado-de-cache · 2026-12-28 · migration `f401a1b2c3d4`)

> **EM PRODUÇÃO desde 28/12/2026 ~16h00** (merge `41e37578`). Backend + frontend; migration aditiva sobre
> `f400a1b2c3d4`, ensaiada antes numa cópia do dump do dia com `flask db upgrade && python seed.py`.

**Motivação.** No Natal o dono fecha um valor por pessoa, com deslocamento e espera embutidos: "não tem como colocar
esses valores todos no sistema da forma como ele é hoje". O cachê era por vaga, com limite por vaga e uma linha por vaga
na Planilha. Em 2025 o Natal foi pago por uma planilha à parte e os eventos ficaram sem custo.

**O que mudou.**
- Tabelas `valores_fechados` e `valores_fechados_pessoas` e duas colunas em `event_roles`; núcleo em
  `app/financeiro/valor_fechado_ops.py`; endpoints `/api/financeiro/valores-fechados*`
  ([docs/01](01_SISTEMA_E_BANCO.md) §3.6.3).
- Tela "Valores fechados", aba de Pagamentos; o Casting tem um item próprio, só de leitura. A Planilha paga um item por
  pessoa, e o lote do Cora sai como "Cache Natal 2026". Card do Casting e "Editar tudo" com o cachê travado
  ([docs/02](02_MAPA_DE_PAGINAS_E_UX.md)).
- Portal e convite mostram o valor fechado e por quantos eventos, nunca a divisão.

**Decisão.** [O combinado é do pacote; o custo continua na
vaga](decisoes/2026-12-28-valor-fechado-combinado-no-pacote-custo-na-vaga.md). Regras em
[financeiro](regras-de-negocio/financeiro.md). O dono decidiu só que o Natal espera a feature; as outras perguntas da spec
seguiram a proposta (tabela "Decisões" da spec), e cada uma pode mudar.

**Pegadinhas.** Quem gravar cachê, pessoa ou situação de uma vaga por porta nova tem de passar por `valor_fechado_ops`.
O teto exibido na vaga coberta é o do orçamento: a parte do pacote não o eleva.

**Verificação.** `verify_401` 24/24 no espelho `manto_401` (antes do núcleo, 1/24). Regressões completas: 368 11/11, 383
14/14, 399 18/18, 374 27/27, 356 12/12, 339 37/37, 378 8/8, 395 36/36. `verify_306` com 14b, 20, 23 e 41 em falha,
`verify_331` com 2, 6, 8 e 9, e `verify_367` com três: todas falham igual no código sem a 401 (dívida 352). Ensaio do
Natal inteiro numa cópia: 23 pessoas, 63 vagas, R$ 43.750,00; a Planilha subiu exatamente esse valor. Telas conferidas em
390 px: lista, pacote, pessoa, tirar, Planilha, depois do banco, lote do Cora, card do Casting, "Editar tudo" e o
Histórico do Portal; no computador, o pacote e a Planilha. Não conferidos na tela: excluir pacote, a Agenda do Portal com evento futuro e o e-mail do
convite (provados só pelo verify), e celular de verdade.

**Uso em produção (28/12).** O Natal foi lançado pela tela no mesmo dia, a pedido do dono: pacote "Natal 2026", 24 pessoas,
R$ 45.050,00 em 21 eventos. Conferido no banco (a soma das vagas dá o valor de cada um) e na Planilha (24 itens, nenhum
cachê em dobro); o corporativo do dia 25 (#1552) ficou com o cachê próprio. **Falta** avisar a equipe.

### 404 — Quem recebe cada novidade: por evidência, não por palpite   (404-politica-de-quem-recebe · 2026-12-23 · sem migration)

> **EM PRODUÇÃO desde 23/12/2026 ~01h47** (lote). Nível 2, harness. Spec: `specs/404-politica-de-quem-recebe/spec.md`.

**O pedido.** O dono, em 23/12: revisar a classificação de quem recebe cada novidade, e citar as mini correções só
no fim do vídeo, quando interessam a quem recebe.

**O que mudou.** `scripts/novidades.py` troca o palpite pelo nome do arquivo pela evidência: papéis da seção RBAC da
spec e dos portões que o código ganhou. A skill `manto-novidades` ganhou a política (quem usa ou sente, peso, se pode
ir ao grupo, tetos). A decisão da rodada mora em `docs/novidades/<data>.destinos.json`, que alimenta o texto e o "E
mais" do vídeo, e o `--conferir` acusa o que faltou.

**Pegadinha.** Portão largo não prova uso: inserir comprovante passa por `_CAN_EDIT_EVENT`, com Casting e Figurino,
mas o campo só existe na aba Comercial. O script mostra quem **pode**; quem escreve confere se a tela mostra.

**Verificação.** `verify_404` 7/7, sem banco. `ruff check` limpo.

**Na rodada de 23/12**, aprovada pelo dono, Casting, Ensaios, Figurinos e Redes Sociais ficaram só com o grupo geral.

------
### 385b — O teclado do celular não esconde mais o que se digita   (385b-teclado-no-celular · 2026-12-23 · sem migration)

> **PRONTA NA BRANCH 23/12, sem push** (`C:\tmp\mp385b`). Nível 2, hotfix da 385: sobe só o `manto-frontend`, sem
> queda. Spec: `specs/385b-teclado-no-celular/spec.md`. Decisão:
> [uma medição só do teclado](decisoes/2026-12-23-teclado-do-celular-uma-medicao.md).

**O pedido.** O dono: na busca do celular o teclado abre e o que se digita fica atrás dele; revisar todos os
momentos de texto.

**Pegadinha.** O teclado do iPhone cobre a página sem encolhê-la. A folha do "Mais" era presa ao pé e media pelo
conteúdo: menos resultados, folha mais baixa, campo atrás do teclado. O Browser pane não tem teclado virtual, por
isso a 385 passou na conferência.

**O que mudou.** Medição única em `lib/teclado.ts`, classes em `teclado.css`, `useListaVisivel` nas listas de
sugestão, campos com 16 px no toque (o iPhone dava zoom na página). Vale para as três SPAs; computador igual.

**Verificação.** `verify_385b.mjs` verde (teclado simulado; os nove cenários falham com a correção muda),
`verify_385` verde, typecheck e build das três SPAs limpos. Não conferido: iPhone e Android reais (dívida 324).

### 400 — Crédito da cliente   (400-credito-da-cliente · 2026-12-22 · migration `f400a1b2c3d4`)

> **PRONTA NA BRANCH 22/12, sem push** (`C:\tmp\mp400`). Backend + frontend; migration aditiva sobre
> `f392a1b2c3d4`. As branches 397 e 399 também descem de `f392`: quem subir depois reencadeia a sua.

**Motivação.** Uma cliente quis diminuir a festa e deixar o que já pagou para outra. O sistema só sabia
devolver ou reter. O dono pediu o crédito no cancelamento e na redução, com um certificado em imagem.

**O que mudou.**
- Tabelas `client_credits`, `client_credit_moves` e `event_sale_reductions`; `event_payments.origem` aceita
  `credito`. Núcleo em `app/financeiro/credito_ops.py` e `app/calendar/reducao_ops.py`
  ([docs/01](01_SISTEMA_E_BANCO.md)).
- Cancelar e pedir cancelamento aceitam crédito junto com a devolução. "Reduzir a festa" muda só a venda.
- Página `/clientes/creditos`, painel no evento, cartão na ficha da cliente e linha na DRE para o crédito
  encerrado ([docs/02](02_MAPA_DE_PAGINAS_E_UX.md)).
- Aviso no sino 30 dias antes do vencimento, no pedido de redução e na decisão.

**Decisão.** [O crédito é um pagamento negativo na origem e positivo na festa
nova](decisoes/2026-12-22-credito-em-partida-dobrada.md). Regras em
[financeiro](regras-de-negocio/financeiro.md) e [agenda](regras-de-negocio/agenda-e-eventos.md).

**Pegadinhas.** O crédito nunca nasce sozinho: 24 vendas ativas têm recebido acima da venda. Quem somar
`event_payments` como dinheiro que entrou precisa excluir `origem = 'credito'`.

**Verificação.** `verify_400` 27/27 no espelho `manto_400` (antes do núcleo, 1/27). `verify_315` 35/35. `verify_312`
26/27 (9b) e `verify_306` com 14b e 20 em falha: as três falham igual na `main` sem a 400. Telas conferidas no
espelho em 390 px: cancelar com crédito, usar, pedir e aprovar redução, pedir cancelamento e certificado.
Prorrogar, devolver e encerrar foram provados pelo verify, não clicados na tela.

**Falta.** Publicar; depois, gerar o crédito real do evento 1555.

### 399 — Cobrança de material perdido ou danificado pela equipe   (399-cobranca-de-material · 2026-12-21 · migration `f399a1b2c3d4`)

> **PRONTA NA BRANCH 21/12, sem push** (`C:\tmp\mp399`, da `main` `1938d997`). Nível 1: backend + frontend,
> migration aditiva. Publicar é backend com disco (queda de ~1 min): fora do horário da equipe.

**Motivação.** O dono, em 21/12/2026: "a coordenadora minha, ela perdeu um figurino, aí nós queremos cobrar
dela... ou descontar nos próximos cachês, ou fazer ela pagar de forma integral... A gente não cobrava
antes, mas nós estamos vendo que se faz necessário cobrar das pessoas os materiais danificados ou
perdidos." Não havia onde registrar a cobrança, como descontar do cachê nem como acompanhar se foi paga.
Três respostas dele fecharam o desenho: valor por cachê definido em cada cobrança; a equipe registra e o
Superadmin aprova; a pessoa é avisada e vê no Portal, sem travar o desconto.

**O que mudou.**
- Tabelas `cobrancas_de_material` e `cobranca_material_lancamentos` (migration aditiva `f399a1b2c3d4`,
  sobre `f392a1b2c3d4`); núcleo `app/financeiro/cobranca_material_ops.py`; endpoints
  `/api/cobrancas-de-material*` e `/api/portal/cobrancas-de-material*`; campos novos na Planilha de
  Pagamentos e nas escritas de situação de cachê ([docs/01](01_SISTEMA_E_BANCO.md) §2.6, §3.6.2, §3.15, §4.3).
- Telas: página "Cobranças de material" no grupo Financeiro, desconto na Planilha e na aba Produção do
  evento, aba "Cobranças" no Portal e o desconto junto do cachê no convite, na Agenda e no Histórico
  ([docs/02](02_MAPA_DE_PAGINAS_E_UX.md)).
- Regras: [financeiro](regras-de-negocio/financeiro.md) e [Portal do Artista](regras-de-negocio/portal-do-artista.md).
- Decisão: [o desconto é previsto na leitura e só é gravado quando o cachê sai de "Não pago"](decisoes/2026-12-21-desconto-de-material-previsto-e-gravado.md).
- Aviso interno aos Superadmins quando uma cobrança aguarda aprovação; e-mail à pessoa na aprovação.
- De passagem: a recusa do seletor de pagamento na aba Produção do evento era silenciosa; agora a
  mensagem aparece sob o seletor (`CastingSection.tsx`).

**Verificação.** `verify_399` 18/18 no espelho `manto_399` (inclui 403 de Figurino/Casting/Financeiro ao
aprovar, 403 de Comercial e Marketing, 409 do desconto que mudou, marcações simultâneas que não passam do
saldo e 404 do Portal para a cobrança de outra pessoa); `verify_383` 14/14 e `verify_368` 11/11 no mesmo
espelho; typecheck das três SPAs e `ruff check` limpos. Telas abertas com backend e Vite do worktree:
página de cobranças em 390 px e no desktop (registrar com foto, aprovar, pagamento com comprovante,
cancelar, alterar, bloqueio do Marketing), Planilha (previsto vira gravado e volta), aba Produção do evento
(recusa com mensagem) e Portal de 320 a 430 px (cobranças, "Estou ciente", convite, Agenda, Histórico).

**Pegadinhas.**
- A migration desce de `f392a1b2c3d4` (head da `main` em 21/12). Há outras branches com migration sem
  push: a que entrar na `main` depois reencadeia.
- Porta nova que grave `EventRole.payment_status` tem de passar por `marcar_caches`; gravar direto deixa a
  cobrança sem o lançamento.
- O desconto é caixa, não custo: não "corrigir" DRE, custo do evento nem teto de cachê para o líquido.
- A conferência de tela pegou o que o `tsc` não pega: no convite, "Você recebe R$ 400,00" e, logo abaixo,
  "Você recebe R$ 300,00". O número grande passou a ser o líquido.
- A busca de pessoa do formulário é por trecho contínuo do nome ("ana silva" não acha "Ana Paula Silva").
- Pendências do dono antes do deploy: ler o texto do e-mail de aprovação (`send_cobranca_material_email`)
  e decidir as dívidas 316 (valor recuperado fora da DRE) e 322 (desconto sem termo escrito) do
  [docs/05](05_DIVIDA_TECNICA.md).


### 397 — ISS retido no comprovante: a venda fecha quando a cliente recolhe o imposto   (397-iss-retido-no-comprovante · 2026-12-21 · migration `f397a1b2c3d4` · PRONTA NA BRANCH, sem push)

**Motivação.** No fechamento de 2026 o dono viu que shopping e associação de lojistas pagam a nota já
sem o ISS (2,5%, "retido pelo tomador"). O sistema guardava a venda cheia e somava só o que entrou: o
evento dizia "falta R$ X" para sempre, ficava nas Cobranças da Home e inflava o "a receber". Eram dez
vendas e R$ 13.888,10 em 21/12/2026. Pedido: "arrumar essa questão do ISS retido. Como podemos
resolver isso no sistema?"

**O que mudou.**
- Coluna `event_payments.iss_retido` (migration aditiva `f397a1b2c3d4`, sobre `f392a1b2c3d4`); núcleo
  `app/financeiro/iss_retido_ops.py`; `iss_retido` no `POST /api/events/<id>/payments` (inclusive ao
  anexar o arquivo a um PIX) e no `PATCH /api/payments/<id>`; chaves novas no detalhe do evento, na
  Home, no Painel Financeiro e no Dashboard Comercial ([docs/01](01_SISTEMA_E_BANCO.md), "Feature 397").
- A conta do que falta passou a ser venda − (recebido − devolvido + ISS retido), numa fonte só
  (`cobranca_ops.VendaResumo.coberto`); a DRE mantém a receita cheia e usa, por venda, o maior entre a
  provisão e o ISS retido: [financeiro](regras-de-negocio/financeiro.md), "ISS retido pela cliente", e
  [agenda e eventos](regras-de-negocio/agenda-e-eventos.md), item 12.
- Tela: campo "ISS retido (opcional)" ao inserir o comprovante, correção com os dois valores, resumo
  "Recebido X + ISS retido Y de Z", linha das Cobranças e linha "ISS retido pelas clientes" na DRE
  ([docs/02](02_MAPA_DE_PAGINAS_E_UX.md), "Feature 397").
- Decisão: [o ISS retido mora no comprovante](decisoes/2026-12-21-iss-retido-mora-no-comprovante.md)
  (e não num campo único da venda).
- O que preencher em produção depois do deploy, comprovante a comprovante:
  [dados-2026](../specs/397-iss-retido-no-comprovante/dados-2026.md). Dívidas 315 e 325 a 329 no
  [docs/05](05_DIVIDA_TECNICA.md).

**Verificação.** `verify_397` 11/11 no espelho `manto_397` (venda simples sem mudança, venda com
retenção quitada, grupo, o caso que DEVE seguir em aberto, 403 do Comercial na correção, recusas com
o campo apontado, parcela, painel e DRE, anexo ao PIX); escrito antes do núcleo (2/10). Typecheck das
três SPAs limpo; `ruff check` sem aviso novo (7 anteriores, em arquivos antigos); tela aberta com
dados descartáveis (desktop e 390 px): inserir com retenção, recusa acima de 5%, correção do
Superadmin, Cobranças e DRE.

**Pegadinhas.**
- **Nada foi preenchido em produção.** Depois do deploy as vendas continuam "em aberto" até alguém
  informar o ISS retido pela tela (lista em `dados-2026.md`).
- `recebido` nunca inclui o ISS retido: quem precisar do que cobre a venda lê `coberto`. Somar os dois
  num relatório de caixa infla a entrada.
- No `PATCH`, chave `iss_retido` ausente **mantém** o gravado (sentinela `MANTER`): o bundle velho, que
  manda só `amount`, não apaga retenção. O mesmo no anexo ao PIX: campo vazio não apaga.
- A soma só entra na DRE quando há retenção: somar `Decimal("0.00")` mudaria o expoente e a DRE dos
  meses sem retenção deixaria de sair idêntica.
- O teto de 5% é pela **venda inteira** (grupo), não por comprovante: no #1326 e no #1504 a retenção
  de mais de uma parcela veio descontada num pagamento só.
- O sim/não "ISS retido" dos dados da nota (342) é outro campo e não entra na conta (dívida 326).
- O alocador do Spec Kit devolveu 395 (já usado): a pasta e a branch 397 foram feitas à mão.

### 396 — Quem está fora aparece na agenda; o RH lança folga   (396-folgas-na-agenda · 2026-12-21 · sem migration)

**Motivação.** Ao fechar as férias de fim de ano, o dono pediu que o Superadmin visse na agenda "os dias que tem
gente de folga. No estilo do google quando tem um evento que dura mais de um dia", e que tudo ficasse registrado
no sistema. A folga do Ruan em 31/12 não tinha como entrar: só a pessoa avisava ausência.

**O que mudou.**
- `app/rh/folgas_ops.py` (novo): `no_periodo` e `lancar_folga`; `GET /api/rh/folgas?inicio=&fim=` e
  `POST /api/rh/pessoas/<id>/folgas` ([docs/01](01_SISTEMA_E_BANCO.md)); `ausencia_ops._conferir_ferias` ganhou o
  texto da recusa como parâmetro.
- Tela: faixas na grade do Mês (`CalendarGrid`, prop `folgas`), "Fora hoje" no Dia (`ForaHoje`), "Lançar folga"
  na aba Ausências de `/rh/pessoas/:id` (`LancarFolga`) ([docs/02](02_MAPA_DE_PAGINAS_E_UX.md)).
- Regra: [RH, fluxo 9](regras-de-negocio/rh.md). Decisão:
  [a agenda lê o RH](decisoes/2026-12-21-folgas-na-agenda-leem-o-rh.md).

**Verificação.** `verify_396` 11/11 no espelho `manto_396` (dump de 21/12), com os dois 403 que devem falhar;
`ruff check` e typecheck das três SPAs limpos; tela aberta com o plano de fim de ano semeado no espelho: Mês
(desktop e 375 px, sem rolagem lateral da página), Dia 31/12 e a ficha do Ruan (recusa sobre férias e folga
lançada).

**Pegadinhas.**
- A folga lançada pelo RH segue o limite da ausência: até 30 dias para trás e 365 para a frente.
- Na lista de ausências da ficha ela aparece como "Falta combinada" (rótulo da 363 para o tipo `combinada`).
- A semana com muita gente fora cresce em altura: cada faixa ocupa uma pista, como no Google.

### 395 — Busca geral: um campo que encontra tudo o que a pessoa pode ver   (395-busca-geral · 2026-12-18 · sem migration · na branch, sem push)

**Motivação.** Na barra de baixo do celular (385), "Buscar" e "Mais" abriam o mesmo menu com o campo
"Ir para…", que só achava telas. O dono, em 18/12: "o buscar pode ser uma busca geral, buscar
qualquer coisa: um artista, um figurino, um evento; se você precisa do ID do evento, ele aparece; se
buscar uma cliente, ela aparece. Obviamente limitando a cada função: se uma pessoa do Casting
procurar uma cliente, não vão aparecer os dados da cliente". E: "ela precisa ser excelente".

**O que mudou.**
- Backend: pacote `app/busca/` (regra única de texto, `Leitor` do papel efetivo, uma `Fonte` por
  tipo) e `GET /api/busca` (`app/api/busca_read.py`), liberado ao revendedor-só. Contrato e matriz
  papel × tipo: [docs/01](01_SISTEMA_E_BANCO.md) §3.2.1 e §4.3. Sem tabela, índice ou dependência nova.
- Frontend: a camada "Buscar" do `AppLayout` (`@manto/ui`) ganha a prop `busca` e passa a existir
  no computador (painel no centro, Ctrl+K); `components/busca/BuscaGeral.tsx`, `lib/busca.ts`,
  `lib/buscaRecentes.ts`; o campo "Ir para…" saiu e as telas viraram o grupo "Telas"; Clientes e
  Figurinos leem `?q=`. Tela: [docs/02](02_MAPA_DE_PAGINAS_E_UX.md), "Busca geral".
- `frontend/server.js`: o termo não vai para o log do proxy.
- Regras (campo visível, tipo proibido some, cancelado por último, `#N`):
  [demais domínios](regras-de-negocio/demais-dominios.md), linha "Busca geral".
- Decisão: [uma fonte por tipo, o servidor decide, só casa pelo campo visível](decisoes/2026-12-18-busca-geral-uma-fonte-por-tipo.md).

**Impacto em RBAC.** Endpoint novo sem 403: o tipo que a pessoa não recebe some da resposta. A busca
segue o "Ver como". Quem não vê cliente (Casting, Figurino, Ensaio, Marketing, Artista 3D,
Revendedor) não encontra a cliente nem a festa dela por nome, telefone, e-mail ou CPF. Convenção
nova no [docs/00](00_MAPA_DO_SISTEMA.md) §4 e §5.

**Verificação.** `verify_395` 36/36 no espelho `manto_395` (matriz papel × tipo; onze cenários que
DEVEM falhar; mutação: com os portões desligados por `mock.patch` os cenários de vazamento acusam;
pior resposta 199 ms; `audit_logs` sem linha nova). `verify_385` verde. `verify_367` e `verify_359`
com 1 falha cada, as duas já na `main` antes desta branch (dívida 314). Typecheck das três SPAs e `ruff check` limpos. Tela conferida no
Browser pane em 390×844 e 1280×800, tema escuro, como Superadmin e em "Ver como Casting" (o Ensaio
ficou só pelo verify; tema claro não foi aberto): abrir pela barra e por
Ctrl+K, digitar, setas e Enter, "Ver todos em Agenda", Recentes, sem resultado, clique fora, foco
de volta a quem abriu.

**Premissas à espera do dono** (spec, seção Premissas): quem não vê cliente não encontra a festa
pelo nome da cliente (a leitura mais frouxa seria mostrar a festa sem os dados); o computador
também mudou (Ctrl+K); a busca da tela da Agenda ficou como está (dívida 309); o cancelado aparece,
com selo e por último. O `/speckit-clarify` não foi rodado em conversa: as quatro entraram como
premissa.

**Pegadinhas.**
- A conferência de tela mostrou que `#1638` trazia clientes com 1638 no CPF: com o `#` a busca
  consulta só a fonte que tem número (`Fonte.tem_numero`); sem ele, `1638` segue casando telefone e
  documento.
- A fonte de eventos junta as clientes numa tabela derivada **uma vez** (`_das_clientes`); a
  primeira versão usava subconsulta por evento e levava 1,7 s.
- A camada da busca fica sempre montada e `inert`: o foco tem de cair no campo dentro do toque,
  senão o iPhone não abre o teclado. Não troque por montagem condicional.
- O destaque do termo é cor e peso, sem fundo: o fundo de um `<mark>` segue a métrica da fonte e
  parecia fora do lugar.
- Dívidas 309 a 314 no [docs/05](05_DIVIDA_TECNICA.md). Falta conferir num iPhone de verdade (313).

### 392 — "Avisar grupo": a imagem do evento para a equipe, salva no evento   (392-avisar-grupo · 2026-12-18 · migration `f392a1b2c3d4`)

**Motivação.** Nos grupos Casting, Figurino e Manto Produções, a Comercial avisa "entrou evento"
com captura da tela inteira — que mostra pagamento e dados da cliente — e logo vêm as perguntas
("qual figurino?", "qual Papai Noel vai?", "é show?"). O dono pediu um botão que ponha na área de
transferência uma imagem explicando tudo, com o figurino por personagem e observações livres
("tem que ser o Dornelles", "esse figurino, mas com mudança"), e que o aviso fique salvo no evento.

**O que mudou.**
- Tabela `event_group_notices` (migration aditiva `f392a1b2c3d4`, sobre `f383a1b2c3d4`);
  `app/calendar/aviso_grupo_ops.py`; `GET`/`POST /api/events/<id>/aviso-grupo`
  (`app/api/agenda_aviso_grupo.py`); `avisos_grupo` no detalhe do evento ([docs/01](01_SISTEMA_E_BANCO.md)).
- Tela: botão no cabeçalho, janela com prévia ao vivo, painel "Aviso para a equipe" nas abas
  Resumo e Produção ([docs/02](02_MAPA_DE_PAGINAS_E_UX.md)).
- Regras do que entra e do que nunca entra: [agenda e eventos](regras-de-negocio/agenda-e-eventos.md).
- Decisão: [a imagem é desenhada no navegador](decisoes/2026-12-18-imagem-do-aviso-no-navegador.md).

**Verificação.** `verify_392` 9/9 no espelho `manto_392` (inclui 403 do Ensaio e 409 do cancelado);
typecheck das três SPAs e `ruff check` limpos; tela aberta no evento 1573 (desktop e 390 px):
cópia da imagem, gravação e painel conferidos.

**Pegadinhas.**
- A branch 386 também desce de `f383a1b2c3d4`: quem entrar na `main` depois reencadeia a migration.
- Fotos de fora da mesma origem sujam o canvas: só `/uploads/` e `/catalogo/midia/` no payload.
- Na cópia local muitas fotos de ficha não existem: a miniatura cai para o original e depois para
  "Foto indisponível".

### 391 — Horários separados na calculadora de orçamento   (391-horarios-separados · 2026-12-18 · sem migration)

> **PRONTA NA BRANCH 18/12, sem push** (`C:\tmp\mp391`, da `main` `a0a91452`). Nível 1: backend + frontend, sem
> migration (o deploy derruba o backend ~1 min). Verificação: `verify_391` **13/13** no espelho `manto_391` (dump
> de 18/12), com paridade contra o código da `main` em 400 orçamentos reais (venda e limite das vagas idênticos sem
> turnos) e duas recusas que DEVEM falhar (turnos que não fecham → 400; Casting → 403). Typecheck das três SPAs
> limpo; `ruff check` limpo nos arquivos novos (o `I001` de `app/calendar/routes.py` já existia na `main`).
> Tela aberta no Browser pane com backend e Vite da worktree: calculadora com dois turnos (17h–18h e 18h–19h30,
> cobra 1h e 2h; coordenador 17h às 19h30, cobra 3h; R$ 1.941,25 conferido à mão), aviso de turno faltando,
> "Gerar orçamento", memória e Novo evento (17:00 às 19:30, turnos na descrição).

**O pedido.** Dono, 18/12: "o cliente contrata 1 hora de Grinch, depois 1 hora de Papai Noel […] só que o
coordenador fica as 2 horas". Antes da spec, a consulta (leitura) à produção achou o caso do evento **#1596**
(17/12, coordenação do Matheus): vendido pela coluna de 1 hora, agenda só com a primeira entrada, coordenador com
2h30 de trabalho e limite de 1 hora. Também o **#1534/#1535** (partido em dois eventos, dois coordenadores) e o
**#1307** (sem orçamento). Decisões do dono no mesmo dia: markup de cada um pelas próprias horas; hora quebrada =
a de cima; um valor só; um evento só com os turnos na descrição.

**O que mudou.** Por que foi assim na [decisão](decisoes/2026-12-18-horarios-separados-valor-unico.md); regra
na [nota de demais domínios](regras-de-negocio/demais-dominios.md) (linha "Orçamento — Horários separados").

- `app/orcamento/turnos.py` (novo, puro): leitura e validação dos turnos, horas cobradas, período, texto da
  descrição. Fonte única para a venda, o limite e o pré-preenchimento.
- `quote_ops.calculate_quote`: com `turnos` (dois ou mais) cada personagem entra com o cachê e o markup das horas
  do turno; coordenador e técnico, das horas do período; as quatro colunas iguais; `valor_unico`,
  `rotulo_valor_unico` e `turnos` no quote; `turnos` no snapshot; a mensagem lista o turno de cada personagem e o
  período no "Horário". `preco_na_duracao` não sugere preço acima de 4h para esses orçamentos.
- `calendar/routes.py`: `_compute_performer_caches` achata as quatro chaves nas horas de cada pessoa (nota do
  limite com o turno; "perfil vendido" com o horário); o pré-preenchimento traz início, fim, duração e a descrição.
- Calculadora: card "Horários separados" (`TurnosCard`), escolha de turno por personagem (`PerformersEditor`);
  horário, "Cliente não informou", duração extra, formato, durações e personalizado somem no modo. Resultado
  salvo e PDF leem o rótulo do servidor. Novo evento preenche fim, duração e descrição.

**Noturno** (dono, 18/12, depois da entrega): "Se um tiver turno noturno, melhor cobrar já o adicional por todos.
Aí depois o casting vê se paga ou se fica como sobra" — algum turno às 19h ou depois liga o noturno de todos na venda
e no limite das vagas. **Premissas minhas, a confirmar** (na spec): P2 período até 4h; P3 turno não atravessa a
meia-noite; P4 técnico de som o período inteiro. Dívidas novas no `docs/05`.

### 390 — "É o mesmo personagem": a vaga acompanha o nome novo do título   (390-mesmo-personagem · 2026-12-16 · sem migration)

> **PRONTA NA BRANCH 16/12, sem push** (`C:\tmp\mp390`). Nível 1 (endpoint novo + tela), backend + frontend, sem
> migration. Verificação no espelho `manto_390` (dump de 16/12; o `manto_local` está atrás da `main`):
> `verify_390` **9/9** (o 7, Comercial → 403, DEVE falhar e falha), `verify_339` **37/37** (rodado de novo por
> causa da faixa), typecheck das três SPAs e `ruff check` limpos. Telas abertas no Browser pane com backend e
> Vite da worktree, Casting em 390×844: faixa → confirmação → faixa some e a vaga muda de nome; card com três
> nomes novos e a escolha. Não conferido: o evento #1574 de verdade (só depois do push).

**O pedido.** Evento #1574 (17/12): o Kauan estava escalado em PATO DONALD; uma edição no Google em 16/12 trocou
o título para PATO DONALD NATAL e a 339 marcou a vaga ("Vaga a mais"). Dono: "falar que esse novo Pato Donald
Natal é a pessoa que está lá […] para não precisar ter que excluir a pessoa".

**O que mudou.**
- `titulo_ops`: `nomes_novos_do_titulo`, `nomes_novos_da_vaga` e `assumir_nome_do_titulo` (regra no
  [agenda e eventos](regras-de-negocio/agenda-e-eventos.md), item 10b).
- `POST /api/roles/<id>/mesmo-personagem` (Casting e Superadmin; 409 com o motivo) — [docs/01](01_SISTEMA_E_BANCO.md) §4.3.
- Payload do evento: `dados.nomes_novos`, `dados.vaga_id` e `dados.artista` na faixa; `sobrando.nomes_novos`
  no card — as chaves só aparecem quando há o que oferecer.
- Tela: `MesmoPersonagem.tsx` na faixa e no card — [docs/02](02_MAPA_DE_PAGINAS_E_UX.md).

**Pegadinhas.**
- `resolver_sobra` sai cedo quando o nome antigo não tem mais vaga marcada, que é justamente o caso de uma vaga
  só; por isso o encerramento do aviso é direto (`encerrar_vaga_sobrando`) quando não sobra marca.
- A primeira versão oferecia o nome de qualquer vaga vazia também quando o título só diminuía a contagem
  (STORMTROOPERS 2 → 1 oferecia LUKE). O `verify_339` pegou: o botão ficou restrito ao personagem que saiu
  do título.
- Conta de "nome novo" por vaga **ocupada**: em evento do Google a vaga vazia do nome novo já existe e não pode
  esconder a opção.

### 389 — Fotos da festa na luminária, lidas de uma pasta do Drive; Marketing nas Tags NFC   (389-fotos-da-luminaria · 2026-12-16 · sem migration)

> **PRONTA NA BRANCH `389-fotos-da-luminaria` em 16/12, sem push** (nasceu em `C:\tmp\mp389`, de `d3e9125a`;
> commits `da4cfdf3`/`312978d7` spec, `52c4e0a3` plano e tarefas, `1d4cb062` backend e verify, `5768d055`
> frontend). Nível 1, sem migration. Verificação: `verify_389` **17/17** no espelho `manto_389` (dump de 16/12),
> com o Drive simulado; `ruff check` limpo nos arquivos tocados; typecheck das três SPAs limpo. Telas abertas
> com backend e Vite da worktree e o Drive simulado por script fora do repositório: `/nfc/<code>` a 375 e 320 px
> (grade, foto aberta, escolher, confirmar, andamento, Parar, falha com Tentar novamente, caminho do iPhone com a
> folha de compartilhar simulada) e `/3d/tags` no computador com um usuário só de Marketing.

**O pedido.** O dono quer pôr as fotos da festa no link da luminária "com um link do Google Drive", sem guardar
as fotos na plataforma "para que isso não pese no nosso armazenamento". A cliente baixa pela página, porque "as
pessoas não são tão digitalizadas": "a gente faz tudo secretamente baixando no Google Drive"; "baixar todas"
baixa cada uma separada, com um "tem certeza? São N arquivos" e a escolha de quais. Artista 3D, Superadmin e
Marketing cuidam disso, e o Marketing ganha toda a área de Tags NFC ("eles, às vezes, colocam os vídeos lá,
mudam as campanhas").

**O que mudou.** Regra em [demais domínios](regras-de-negocio/demais-dominios.md) (Impressões 3D); por que foi
assim na [decisão](decisoes/2026-12-16-fotos-da-luminaria-no-drive.md); endpoints e RBAC no
[docs/01](01_SISTEMA_E_BANCO.md) §3.13.2b e §4.3; telas no [docs/02](02_MAPA_DE_PAGINAS_E_UX.md) (`/3d/tags`,
`/nfc/<code>`); papel no [docs/00](00_MAPA_DO_SISTEMA.md) §4.

- Núcleo novo `app/impressoes3d/fotos_drive_ops.py` (ler o link, conferir a pasta, listar, cache, abrir o
  download); `nfc_ops` ganhou `salvar_fotos`, `remover_fotos`, `fotos_publicas` e `foto_para_download`;
  `backup_drive._credenciais` passou a aceitar escopo.
- API: `GET /api/nfc/<code>/fotos`, `GET /api/nfc/<code>/fotos/<file_id>`, `PUT`/`DELETE /api/3d/nfc/<id>/fotos`;
  `tem_fotos` no resolver; `require_nfc_access` (Artista 3D, Marketing, Superadmin) em todos os `/api/3d/nfc*`;
  `GET /api/3d/acervo` aceita os dois gates; recado novo da luminária avisa também o Marketing.
- Frontend: `FotosDaFesta.tsx` e `estilo.ts` no público, cena `fotos` na `NfcPage`; `FotosDialog.tsx`, coluna
  e ação Fotos na `Tags3DPage`; menu "Tags NFC" visível para Marketing.

**Pegadinhas.**
- A pasta tem de estar como "qualquer pessoa com o link": a miniatura vem direto do Google. A conferência ao
  salvar prova isso com uma sonda anônima da miniatura, porque a conta de serviço não lê as permissões de uma
  pasta alheia.
- Só valem imagens **direto** na pasta; subpasta, vídeo e PDF ficam de fora.
- `NFC_DELIVERY_KINDS` continua `{"video"}`: ele é a lista de envio de arquivo. A pasta de fotos entra por
  `NFC_FOTOS_KIND`, e o `nfc reprocessar` da CLI filtra `kind == "video"`.
- A raiz da `NfcPage` trocou `overflow-hidden` por `overflow-clip`: com `hidden` a barra "Baixar N fotos"
  (sticky) não grudava no pé da tela.
- No iPhone, o download comum vai para o app Arquivos; por isso as fotos são juntadas e salvas pela folha de
  compartilhar, que exige o toque da cliente ("Salvar N fotos no celular", de 20 em 20).
- Dívidas criadas: **300** (busca de cliente do "Vincular" segue fechada para Artista 3D e Marketing) e **301**
  (falta a pasta real e os aparelhos reais) — [docs/05](05_DIVIDA_TECNICA.md).

**Aviso à equipe (manto-novidades, depois do push).** Explicar a mecânica: as fotos ficam numa pasta do Drive;
a pasta tem de estar como "qualquer pessoa com o link"; cola-se o link em Tags NFC → Fotos; apagar, mover ou
fechar a pasta tira as fotos da página da cliente; foto nova aparece sozinha (até 10 minutos); usar fotos já
tratadas, não as cruas da câmera; nada de nome completo da criança no nome da pasta; a cliente baixa pela
página, sem abrir o Drive; o Marketing ganha o menu "Tags NFC".

### 394 — A abertura da luminária toca no iPhone; vídeos prontos recolhem   (394-luminaria-abertura-e-videos-recolhidos · 2026-12-18 · sem migration)

> **PRONTA NA BRANCH 18/12, sem push** (`C:\tmp\mp394`). Nível 2, só front-end (sobe só o `manto-frontend`,
> sem queda). Detalhe e verificação na [spec](../specs/394-luminaria-abertura-e-videos-recolhidos/spec.md).

**O pedido.** Clientes encostavam o celular na luminária e não viam o vídeo de abertura; e a aba Vídeos de
`/3d/tags` virou uma parede de players.

**Causa.** O `play()` da abertura rodava ~220 ms depois do toque (depois da saída animada da capa), fora do
gesto: o Safari do iPhone recusa vídeo com som assim, e a recusa era engolida. Falha de carregamento ainda
marcava a abertura como vista para sempre.

**O que mudou.** `NfcPage.tsx`: o `<video>` existe desde a capa e toca dentro do toque; recusa com som → toca
mudo com "Ativar o som"; recusa total → botão "Tocar o vídeo"; erro volta ao menu sem marcar como vista.
`NfcVideosPanel.tsx`: tag com vídeo pronto e recados lidos vai para "Prontos", recolhida por evento
(`AccordionRow`); a busca abre o que achou.

**Pegadinha.** Vídeo com som no iPhone só toca se o `play()` sair no mesmo tique do toque — nada de esperar
animação, efeito ou callback ref. Falta conferir num iPhone de verdade.

### 393 — A vaga vazia "FANTI" voltava a cada sincronização   (393-vaga-fantasma-caixa · 2026-12-18 · sem migration)

**Motivação.** No evento 1407, o Casting removeu a vaga "FANTI" quatro vezes entre 16 e 18/12, e ela sempre voltou.
Em 18/12 o Matheus foi escalado nela com R$ 0, que apareceu na Planilha, embora o Fanti de R$ 300 já estivesse
pago (vaga 5168, paga em 17/12).

**Causa.** `casting_ops.create_role` grava o nome digitado ("Fanti"), e a 339 põe no título o nome em maiúsculas
("FANTI"). O `sync_events` comparava os nomes exatos e criava uma vaga vazia "FANTI" a cada rodada.

**O que mudou.** Em `app/calendar/routes.py::sync_events`, a vaga conta como existente quando
`titulo_ops.chave_do_nome` (sem prefixo, acento ou caixa) bate com um personagem do título. Nesse caso a função
não cria outra vaga e não apaga a vaga vazia. O nome da vaga não é reescrito.

**Pegadinha.** Antes, uma vaga vazia com outra caixa ("mario" × "MÁRIO") era apagada e recriada com o nome do
título. Agora fica com o nome que tem.

**Verificação.** `verify_393` 7/7 no espelho `manto_393` (dump de 18/12). Com o `routes.py` da `main`, o mesmo
verify falha nos itens 1 e 4, o que reproduz o bug. Spec: [393](../specs/393-vaga-fantasma-caixa/spec.md).

**Dado pendente.** A vaga 5195 do 1407 ("FANTI", R$ 0) é duplicata e pode ser removida depois do deploy.

### 374b — Diálogo alto não rolava no celular   (374b-dialogo-rola-no-celular · 2026-12-17 · sem migration)

> **PRONTA NA BRANCH 17/12, sem push** (`C:\tmp\mp374b`). Nível 2, hotfix da 374, só `@manto/ui`: sobe só o
> `manto-frontend`, sem queda. Spec: `specs/374b-dialogo-rola-no-celular/spec.md`.

**O pedido.** Print do dono no celular: a "Hora extra no dia do evento" não descia até o total e o botão de
confirmar. "Isso já aconteceu algumas vezes antes" — e pediu a solução registrada nos documentos sempre lidos.

**Pegadinha.** O Radix Dialog trava a página com `react-remove-scroll`, que só deixa o TOQUE rolar um elemento
dentro do `DialogPrimitive.Content`. O `DialogContent` (212) rolava um container de fora: no mouse funcionava,
no dedo não. Os casos anteriores foram remendados um a um com `max-h-[85vh] overflow-y-auto`.

**O que mudou.** O painel do `DialogContent` nasce com `max-h-[calc(100dvh-2rem)] overflow-y-auto
overscroll-contain` — todo diálogo dos três SPAs. Regra em `docs/00` §6 item 16, ponteiro no `CLAUDE.md` §5.

**Verificação.** Página temporária com o `Dialog` real, iPhone 13 com toque emulado (eventos de toque do CDP):
formato antigo prende o botão do fim em y = 1541 numa tela de 664 (reproduz); formato novo o traz a y = 583.
Typecheck das três SPAs limpo. Não conferido: a tela da Hora extra num iPhone de verdade.

### 385 — No celular, o menu vira uma barra de ícones embaixo   (385-barra-inferior-celular · 2026-12-10 · sem migration)

> **PRONTA NA BRANCH 10/12, sem push** (`C:\tmp\mp385`). Nível 1, só front-end: sobe só o `manto-frontend`, sem
> queda. Verificação: `verify_385` **verde** (8 cenários, 336 pessoas, sem banco, como o da 367; o controle
> Casting→Pagamentos é pego); typecheck das três SPAs limpo; `ruff check` limpo no verify. Telas abertas no
> Browser pane com backend e Vite da worktree, contra o espelho `manto_385` (dump de 10/12): Superadmin em
> 390×844 (Início, Agenda, Mais abrindo, rolando e fechando com Esc, Buscar "pagam" + Enter → Pagamentos,
> rodapé de Pagamentos acima da barra), "Ver como" Ensaio (4 ícones), Figurino e Casting, 844×390 sem rolagem
> lateral, 1280×800 com a sidebar de sempre, portal em Convites. Não conferido: iPhone de verdade (dívida 289).

**O pedido.** "A visualização do celular do aplicativo poderia ser melhorada se ele não tivesse uma barra
lateral. […] É melhor que tenhamos ícones na parte de baixo, ícones autoexplicativos, […] como o Instagram."
Decisões do dono em 10/12: ícones fixos mais um atalho do papel; o portal na mesma entrega.

**O que mudou.** Por que foi assim na [decisão](decisoes/2026-12-10-barra-inferior-no-celular.md); telas no
[docs/02](02_MAPA_DE_PAGINAS_E_UX.md) (§A, "No celular, barra de ícones embaixo", e §C, Shell).

- `@manto/ui`: `BarraInferior`, `FolhaDeBaixo` (Radix Dialog, arrastar a alça fecha) e `useTecladoAberto`; o
  `AppLayout` ganhou `barraInferior` e `onMenuFechado` (sem a prop, nada muda).
- `lib/navigation.tsx`: `atalhoDoPapel`, `barraDoCelular`, `tituloDaPagina`; o `AppShell` põe os ícones por
  chave.
- `viewport-fit=cover` nos `index.html` do interno e do portal; quatro rodapés fixos seguem `--barra-inferior`.

**Premissas minhas, a confirmar com o dono** (estão na spec): a ordem de precedência do atalho; os atalhos de
Marketing (Painel), Artista 3D (Fila), Revendedor (EducaManto) e Ensaio (nenhum).

**Pegadinhas.**
- Sem `viewport-fit=cover` o iOS devolve 0 em `env(safe-area-inset-bottom)`: o `pb-[env(...)]` que o portal e
  Pagamentos já tinham nunca fez efeito.
- O iOS só abre o teclado com foco dado dentro do próprio toque. Por isso a camada da busca fica montada (inerte
  e transparente) e o `abrirBusca` foca o campo antes de mudar o estado.
- `truncate` + `leading-none` cortava a perna do "g" de "Agenda" no rótulo; virou `leading-tight`.
- O espelho `manto_local` estava atrás da `main` (sem `users.talent_id`): conferência num banco próprio
  `manto_385`. O login do portal e o do interno no mesmo host dividem o cookie `session`.
- Dívida criada: **289** (conferir no iPhone de verdade) — [docs/05](05_DIVIDA_TECNICA.md).

### 388 — "Parcelado (datas)" não deixava pôr as datas das parcelas   (388-datas-das-parcelas · 2026-12-14 · sem migration)

> **PRONTA NA BRANCH 14/12** (`C:\tmp\mp388`, da `main` `d3e9125a`), sem push. Nível 2, só frontend.
> Verificação: `verify_388` **7/7** no espelho `manto_387` (o `manto_local` está atrás do esquema da `main`: falta
> `users.talent_id`); typecheck das três SPAs limpo; `ruff check` limpo. Tela aberta com backend e Vite da worktree,
> como Superadmin, no evento 1603: linha vazia travou o salvar; duas parcelas de R$ 2.850 (08 e 15/01/2027)
> gravaram `parcelado_datas`, 2 parcelas, vencimento vazio e o cronograma no banco; reabrir mostrou as linhas; a
> 375 px, sem rolagem lateral. Evento restaurado no espelho.

**O pedido.** A Gabi quis lançar a condição de pagamento da Florenci ("toda sexta, R$ 2.500 em janeiro") num
evento existente e não achou onde pôr as datas. O dono pediu para ver se o erro era dele; não era: o formulário
React só tinha "Parcelas" (número) e um "Vencimento" único. As linhas data + valor (065) existiam só na página
Jinja, não servida, e o `PUT /api/events/<id>/parcelas` (253) e o `useSetParcelas` não tinham tela que os chamasse.

**O que mudou.** `ComercialSection.tsx` (`VendaForm`): com "Parcelado (datas)", o bloco de linhas (tela no
[docs/02](02_MAPA_DE_PAGINAS_E_UX.md)); "Salvar venda" grava a venda com `payment_installments` = número de linhas e
`payment_due_date` vazio, e depois o cronograma, só se ele mudou. Spec em `specs/388-datas-das-parcelas/`.

**Pegadinhas.**
- O form novo gravava `payment_method = "parcelado"`; o Jinja e o banco usam `parcelado_datas`. O `parcelado` que já
  foi gravado abre como `parcelado_datas` e lê como "Parcelado (datas)". Nenhuma regra do servidor olha esse valor.
- A data combinada vence o cronograma no vencimento do saldo (invariante 12 de
  [agenda e eventos](regras-de-negocio/agenda-e-eventos.md)): por isso o form a apaga com "Parcelado (datas)".
- O `PUT /parcelas` apaga e recria as linhas (perde o `received`, que hoje nenhum código marca): o form só o chama
  quando a lista mudou. Se a venda grava e o cronograma não, o form fica aberto e diz isso.
- Trocar para outra forma não apaga o cronograma (como no Jinja). Dívida criada: **293** — [docs/05](05_DIVIDA_TECNICA.md).

### 387 — BV e conta recorrente ganham caixa de seleção na Planilha de Pagamentos   (387-checkbox-bv-recorrente · 2026-12-14 · sem migration)

> **PRONTA NA BRANCH 14/12, sem push** (`C:\tmp\mp387`, espelho `manto_387`). Spec:
> [specs/387-checkbox-bv-recorrente/spec.md](../specs/387-checkbox-bv-recorrente/spec.md).

**Motivação.** "Tudo precisa ter a checkbox" (dono, 14/12, com o print da equipe: "bvs nao tem check"). BV e conta
recorrente nunca tiveram caixa desde a 160: `SELECTABLE_TYPES` e o lote do servidor não os conheciam.

**O que mudou.** Backend: `api_bulk_payment_action` aceita `recurring_ids` e `bv_itens` (`[{id, valor_esperado}]`);
o BV passa por `cancel_ops.marcar_status_do_bv` (a mesma função da linha, com a conferência de valor da 305), a
recorrente por `_marcar_recorrente`, extraída do `set-status`. Excluir em lote pula os dois e avisa. Frontend:
`bv` e `recurring` em `SELECTABLE_TYPES`; `PagamentosPage` manda os dois no lote. Regra na
[nota do financeiro](regras-de-negocio/financeiro.md).

**Pegadinhas.** BV que mudou desde que a Planilha abriu fica fora do lote (não é 409 do lote inteiro): o aviso
diz quantos. O dump de 14/12 traz `SET (pg_attver=…)` que o Postgres 18 local recusa em 5 tabelas
(`event_roles`, `diferencas_de_cache`, `horas_extras_*`, `links_cartao`): restaure pelo SQL do
`pg_restore -f`, sem essas linhas.

**Verificação.** `verify_387` 7/7 no `manto_387` (2/7 com o backend da `main`); typecheck e ruff limpos; tela
aberta: 455 linhas de novembro, todas com caixa; lote "Não pago" num BV pela barra.

### 383 — Cachê que sobe depois de pago manda só a diferença para a Planilha, com aprovação do Superadmin   (383-diferenca-cache-pago · 2026-12-10 · migration `f383a1b2c3d4`)

> **EM PRODUÇÃO 10/12 ~13h30** (merge `f43c1444`, a pedido do dono; nasceu em `C:\tmp\mp383`, commits `8602bb3d`
> plano e verify, `355dd375` backend, `4ad9ae26` frontend). Nível 1. Migration **`f383a1b2c3d4`**, aditiva, sobre `f374a1b2c3d4`.
> Verificação: `verify_383` **14/14** no espelho `manto_383` (dump de 10/12; as tabelas da 382 e da 374 foram
> recriadas pelas migrations, porque o `pg_restore` local é mais velho que o `pg_dump`), com e-mail travado e
> Google dublado; `verify_368` 11/11 (as frases de quem salvou mudaram: o verify compara pelo começo) e
> `verify_374` 27/27. `ruff check` limpo; typecheck das três SPAs limpo. Telas abertas com backend e Vite da
> worktree: Planilha a 1280 px como Superadmin (aprovar pela tela) e a 390 px como Financeiro (sem "Aprovar",
> sem rolagem lateral), e o histórico do portal a 390 px.

**O pedido.** Em 09/12 o dono tinha pago à Débora R$ 900 adiantados, e o certo era R$ 1.650 (cachê mais
transporte). Pela 368, subir o cachê punha R$ 1.650 no item da Planilha: "a Gabi, que não tá sabendo, vai lá
e coloca 1.650 para pagar para ela, ela vai receber dobrado". Regra do dono: "tem que ir para ser aprovado pelo
superadmin, tem que ir para planilha só a diferença". As quatro premissas da spec foram confirmadas em 10/12
("Confirmo, segue").

**O que mudou.** Regra em [financeiro](regras-de-negocio/financeiro.md), "Só a diferença vai para a Planilha";
por que foi assim na [decisão](decisoes/2026-12-10-diferenca-de-cache-linha-propria.md); schema, endpoint e
campos no [docs/01](01_SISTEMA_E_BANCO.md) (`event_roles`, `diferencas_de_cache`, `GET /api/financeiro/pagamentos`,
`POST /api/financeiro/diferencas-de-cache/<id>/aprovar`, portal); telas no [docs/02](02_MAPA_DE_PAGINAS_E_UX.md)
(Planilha, card do Casting, `/portal/historico`).

- Núcleo novo `app/financeiro/diferenca_cache_ops.py`, chamado pelo `alteracao_cache_ops.registrar` (368): todas as
  portas que já registravam a alteração passam a gerar, refazer ou apagar a diferença sem mudança própria.
- Planilha (`financeiro_read`, `atrasados_ops`, `financeiro_write`): item `diferenca_cache`, status
  `aguardando_aprovacao`, `totals.aguardando`, aprovação, `set-status`, lote com `diferenca_ids` e CSV.
- Frontend: selo "Diferença", cartão "Aguardando aprovação", botão "Aprovar" só do Superadmin, "Pago a mais";
  portal com "Pago em parte".

**Pegadinhas.**
- Diferença é caixa, não custo: DRE, custo do evento e teto seguem no `cache_value`. Quem soma "o que falta pagar"
  precisa somar a diferença aberta (o cancelamento ainda não soma: dívida 290).
- A troca de pessoa apaga a diferença aberta e grava no "era" da 368 o que já saiu, não o `cache_value`.
- Os verifies da 368 e da 374 passaram a apagar `diferencas_de_cache` na limpeza: a vaga deles sobe cachê No banco.
- Fora do escopo: diferença retroativa para alterações conferidas antes da 383. Os acertos de Débora, Raul,
  Giovanny e Zentais seguem sem lançar e esperam a decisão do dono.
- Dívidas criadas: **290** e **291** — [docs/05](05_DIVIDA_TECNICA.md).

**Primeiro uso real (10/12, logo depois do deploy, a pedido do dono).** Pela sessão do dono (Superadmin), pelo
mesmo `POST /api/roles/<id>/assign` do card: Débora (Ator Cantor, Natal Thermas) R$ 900 → R$ 1.650; Raul
(Linguine) e Giovanny (Ratatouille) R$ 250 → R$ 300; os três Zentais do evento 1569 R$ 300 → R$ 350. Nasceram
seis diferenças **já aprovadas** (autor Superadmin), Não pagas, R$ 1.000,00 no total, e os itens de cachê
continuaram em R$ 900/250/300, Pagos. As seis alterações 368 ficaram pendentes no bloco "Alterações depois do
banco" até um Superadmin clicar "Conferido" (a aprovação automática não confere). Os artistas com convite
aceito receberam o e-mail de cachê alterado que o card já mandava.

### 374 — Hora extra no dia do evento: quanto cada pessoa ganha e quanto cobrar da cliente   (374-calculadora-hora-extra · 2026-12-09 · migration `f374a1b2c3d4`)

> **EM PRODUÇÃO 09/12 ~23h27** (merge `424a2333`, a pedido do dono: "Pode publicar"; nasceu em `C:\tmp\mp374`,
> commits `b98f5d06` backend e `d90c432b` frontend). Nível 1. Migration **`f374a1b2c3d4`**, aditiva, reencadeada sobre `f382a1b2c3d4`
> no merge de 09/12 (nasceu sobre `f376a1b2c3d4`; a 382 subiu antes). Verificação: `verify_374` **27/27** no espelho `manto_374` (dump de produção de 07/12
> + `flask db upgrade`), com Google dublado e e-mail travado; mutação em memória do corte do Casting e do gate de
> aplicar derruba os cenários 10 e 9a. `ruff check` limpo nos arquivos novos e tocados; typecheck das três SPAs
> limpo (um app por vez: o comando único estourou memória na máquina). Telas abertas a 390 px com backend e Vite
> da worktree: Casting (calcular, desmarcar pessoa, "Elenco confirmado"), Comercial (painel, "Abrir conta",
> conferência, aplicar, desfazer), evento de amanhã (frase da regra) e Configurações de Preços (prévia). Não
> conferido: um evento de verdade em andamento, e a ida do término ao Google (dívida 288).

**O pedido.** Em 06/12 um show vendido com 2h virou 4h no local, e não havia regra para quanto pagar a cada
pessoa nem quanto cobrar da cliente. O dono fechou a regra em 06 e 07/12: hora da pessoa pelo cachê de 4h da
função; cliente a "1,5"; pessoa combinada abaixo da tabela pela opção "C" (recebe pela linha de ator, a cliente
paga pela função vendida); só no dia do evento; o Casting calcula e confirma o elenco, a Comercial ou o
Superadmin aplicam depois de a cliente confirmar.

**O que mudou.** Regra em [agenda-e-eventos](regras-de-negocio/agenda-e-eventos.md), "Hora extra no dia do
evento"; por que foi assim na [decisão](decisoes/2026-12-07-hora-extra-no-dia-do-evento.md); schema, endpoints e
gates no [docs/01](01_SISTEMA_E_BANCO.md) (§2.2, §3.3, §3.13 e §4.3, "Feature 374"); telas no
[docs/02](02_MAPA_DE_PAGINAS_E_UX.md) (`/events/:id` e `/orcamento/configuracoes`).

- Núcleo novo `app/calendar/hora_extra_ops.py` (calcular, confirmar elenco, aplicar, descartar, desfazer,
  prévia); views `app/api/hora_extra_read.py` e `hora_extra_write.py`; tabelas `horas_extras_do_evento` e
  `horas_extras_linhas`; bloco `hora_extra` em `pricing_config`; dois avisos do sino
  (`evento.hora_extra_elenco`, `evento.hora_extra_decidida`); chave `hora_extra` no detalhe do evento.
- Frontend: `lib/horaExtra.ts`, `HoraExtraDialog`, `HorasExtrasPanel` (aba Comercial), `HoraExtraConfigCard`.

**Premissas minhas, aceitas pelo dono em 09/12** ("acredito que as premissas estejam corretas"; estão na spec): markup editável nas Configurações; "abaixo da
tabela" vale também para quem está pouco abaixo e para coordenador e técnico; vaga No banco ou Paga não bloqueia
a aplicação (segue a 368) e bloqueia o desfazer; Maquiador e apoio sem tabela ficam fora; sem orçamento,
personagem pela hora de ator; a faixa de Natal entra, noturno, fora de SP e "show customizado" não; com duas
horas extras, desfaz-se a mais nova primeiro.

**Pegadinhas.**
- `referencia = "padrao_ator"` quer dizer "personagem que o orçamento não conhece", não "abaixo da tabela". A
  tela mostrava a frase errada; nasceu a chave `abaixo_da_tabela` na linha da conta (vai também para o Casting:
  é fato de cachê), para explicar por que duas pessoas na mesma função recebem horas diferentes.
- O verify precisa das duas tabelas para a própria limpeza: modelos e migration vieram antes da primeira rodada
  "vermelha", que falhou por 404 nas rotas.
- `_igual` do verify compara por `Decimal`: booleano vai por `_garante(... is True)`.
- `_sync_commission_payment` mora em `app/financeiro/comissoes_ops.py`; as views importam de
  `app.financeiro.routes` e injetam no núcleo, como as outras escritas do evento.
- A aba do evento é Radix: `click()` por JavaScript não troca de aba na conferência de tela; clique real.
- Dívidas criadas: **287** (reaplicar o orçamento ou trocar o tipo depois do término estendido recalcula por
  cima da hora extra) e **288** (conferir a primeira hora extra real); nasceram como 279 e 280 na branch — [docs/05](05_DIVIDA_TECNICA.md).

### 365b — Fotos aprovadas na conferência entram pelo "Recuperar fotos"   (365b-fotos-conferidas · 2026-12-08 · sem migration)

> **EM PRODUÇÃO desde 09/12/2026 ~23h26** (merge `cb2163ae`, lote com 384 e 381); falta um Superadmin clicar em
> "Recuperar fotos". Hotfix da 365. A Gabi sentiu que as observações da conferência de personagens (360)
> não tinham sido levadas em conta. Causas achadas: os 170 personagens que ela acrescentou à mão nasceram sem
> foto (a tela só pede o nome), 4 observações ficaram sem solução e as 191 fotos perdidas seguem quebradas porque
> ninguém clicou em "Recuperar fotos". Nova leitura das fotos, conferida por ela ("Tudo certo, pode gravar.",
> 08/12 16h32). Detalhe: `specs/365b-fotos-conferidas/spec.md`.
>
> **O que mudou**: `app/admin/dados/fotos_conferidas.json` (188 linhas) e `catalog_foto_ops.recuperar_lote`, que
> grava essas linhas depois das perdidas; o resumo devolve `conferidas`; o aviso da visão Personagens conta as
> duas coisas. **Pegadinha**: o `ajustes_conferencia.json` da 364 só mexe em item ainda não gravado, então não
> serve para corrigir depois da gravação; este arquivo casa por personagem e só escreve em quem está sem foto.
> Ensaiar isto fora do servidor exige pôr no disco as fotos que existem em produção: sem elas, a recuperação
> da 365 trata todas como perdidas e apaga o endereço (aconteceu no primeiro ensaio, no espelho).
>
> **Verificação**: `verify_365b` 8/8 no espelho descartável `manto_365b` (186 conferidas gravadas, 191 perdidas
> tratadas: 176 refeitas e 15 sem foto). Typecheck e `ruff check` limpos. Tela não aberta no navegador.
> Depois do push, alguém Superadmin clica em "Recuperar fotos" na visão Personagens.

### 381 — A busca do catálogo acha o tema pelo personagem   (381-busca-por-personagem · 2026-12-08 · sem migration)

> **EM PRODUÇÃO desde 09/12/2026 ~23h26** (merge `d207a8a0`, lote com 384 e 365b; branch saída da `main` em
> `67122d01`). Nível 2. Toca
> backend (`app/api/catalogo_read.py`) e a vitrine: quando subir, o backend reinicia (~1 min).
> Detalhe: `specs/381-busca-por-personagem/spec.md`. Verificação: `verify_381` 8/8 (dois cenários que devem
> falhar; mutação conferida) no espelho `manto_381` (dump de 08/12 02h, em `f376a1b2c3d4`); `ruff check` e
> typecheck das três SPAs limpos; tela aberta a 375 px.

**O pedido.** Em 08/12 o dono relatou que pesquisar "gambá" no catálogo não devolvia nada: tinha de aparecer o
Bosque Encantado, porque o Gambá está dentro dele, e o mesmo para qualquer personagem ("Elsa" → Frozen).

**O que mudou.** A busca da grade só olhava nome, categorias e tags do tema. "elsa" funcionava por sorte das
tags antigas do Frozen; o Bosque Encantado não tem tag. Agora `GET /api/catalogo` devolve `personagens` (nomes
dos personagens ativos, na ordem do elenco) em cada item da grade geral, a busca os inclui, e o card diz qual
personagem trouxe o tema ("✦ Com Gambá"). Contrato em [docs/01](01_SISTEMA_E_BANCO.md) §3.9, tela em
[docs/02](02_MAPA_DE_PAGINAS_E_UX.md) (Vitrine), regra na nota do
[catálogo](regras-de-negocio/demais-dominios.md).

**Pegadinha.** `personagens` existe **só** na grade geral. `_item_summary` também serve a lista de categoria e
os relacionados do detalhe, que não carregam o elenco de antemão: pôr o campo ali traria de volta uma consulta
por item (invariante da 300; sem o `selectinload` a grade foi de 6 para 489 consultas na mutação). O
`verify_300` compara a resposta de `/api/catalogo` com uma impressão gravada antes da 300 e passa a divergir
nesse cenário: é o campo novo, não regressão.

### 384 — "BV" uma vez só no tipo do acréscimo das calculadoras   (384-bv-duplicado-acrescimos · 2026-12-09 · sem migration)

> **EM PRODUÇÃO desde 09/12/2026 ~23h26** (merge `9e18025c`, lote com 381 e 365b). Nível 2, só frontend.
> Detalhe: `specs/384-bv-duplicado-acrescimos/spec.md`.
> Verificação: `verify_384` 5/5 no espelho `manto_384` (dump de 09/12 02h); typecheck das três SPAs limpo; seletor
> aberto nas duas calculadoras com o BV uma vez só.

**O pedido.** "No campo de acréscimos, lá na calculadora, tem 2 BVs" (dono, 09/12) — a dívida 140.

**O que mudou.** `OrcamentoCalculadoraPage.tsx` e `EducaMantoCalculadoraPage.tsx` passam ao `AcrescimosEditor` a
lista `acrescimo_tipos` como o servidor manda. Dívida 140 quitada no [docs/05](05_DIVIDA_TECNICA.md).

**Pegadinha.** `acrescimo_tipos_list()` (`app/orcamento/settings.py`) já junta salvos + BV + Outro sem repetição;
`acrescimo_tipo_bv` existe só para a tela saber qual tipo é o BV (o "%" automático), não para somar à lista.

### 382 — O link de cartão nasce na venda e o pagamento entra sozinho (Entrega 2)   (382-cotacao-e-link-de-cartao · 2026-12-09 · migration `f382a1b2c3d4`)

> **EM PRODUÇÃO 09/12 ~23h17** (merge `0bf276d7`; nasceu em `C:\tmp\mp382`, sobre a Entrega 1, entrada logo abaixo). Nível 1, backend e
> frontend, com migration escrita à mão sobre `f376a1b2c3d4` (aplicada no espelho: ida, volta e ida). Detalhe:
> `specs/382-cotacao-e-link-de-cartao/` (`plan-entrega2.md`, `tasks-entrega2.md`, `research.md` R9 a R19,
> contrato e `quickstart.md`). Verificação: `verify_382_link` 16/16 no espelho `manto_382`, escrito antes do
> núcleo e visto falhar pelos motivos certos (rotas e bloco inexistentes), com quatro cenários que devem falhar
> (valor acima do que falta, evento cancelado, papel sem permissão, aviso com o segredo errado). A InfinitePay é
> dublada dentro do verify: nenhuma chamada sai. Vizinhos que tocam o mesmo código: `verify_382` 11/11,
> `verify_340` 64/64, `verify_310` 652/652, `verify_318` 37/37. Typecheck das três SPAs limpo; `ruff check` sem
> erro novo (o E402 de `app/models.py` e o I001 de `app/calendar/routes.py` e `app/marketing/virtuais_ops.py` já
> estão na `main`). Tela aberta a 375 px e a 1280 px com a operadora dublada: gerar, copiar, pagamento
> aparecendo sozinho, aviso de link aberto, erro da operadora e cancelar. As etapas `/speckit-clarify`,
> `-checklist`, `-analyze` e `-converge` não foram rodadas; plano e tasks foram escritos à mão no modelo.
> **Nada foi exercitado contra a InfinitePay de verdade** (não há ambiente de teste e a chave de API não
> existia): o primeiro link real, de valor baixo, é o teste (roteiro no `quickstart.md`; dívida 282).

**O pedido.** "Será que não tem como fazer uma integração para gerar pelo sistema, ligado com o Infinity Pay? Aí
já consegue fazer direto a integração por lá, e aí gera, e já dá pra ver se foi pago direto pelo sistema" (dono,
08/12). Em 09/12 ele aprovou a validade do link ("Essa sua regra de duração está boa": 7 dias ou a véspera do
evento) e perguntou se a chave da loja não servia: a loja usa a InfiniteTag e o segredo do aviso, que o link
também usa; a chave de API (`INFINITEPAY_API_KEY`) é outra coisa, nunca foi criada e só ele gera no app.

**O que mudou.** Na aba Comercial do evento, bloco dos comprovantes, "Gerar link de cartão" e a lista "Links de
cartão" (tela em [docs/02](02_MAPA_DE_PAGINAS_E_UX.md)). Regra em
[agenda e eventos](regras-de-negocio/agenda-e-eventos.md), invariante 12d, e em
[loja virtual](regras-de-negocio/loja-virtual.md), "A caixa não é só da loja". Schema, endpoints e gate em
[docs/01](01_SISTEMA_E_BANCO.md) (§2, `links_cartao`; §3.13, "Feature 382, Entrega 2"; §4.3). Núcleo
`app/financeiro/link_cartao_ops.py`; rotas `app/api/link_cartao_write.py`; ramo do link em
`virtuais_ops.processar_aviso`; repasse em `pix_ops.vincular`; tela em
`components/EventDetail/LinksCartao.tsx`. Decisões:
[o aviso do link pela caixa da loja](decisoes/2026-12-09-aviso-do-link-de-cartao-pela-caixa-da-loja.md) e
[o pagamento do link pela porta do comprovante](decisoes/2026-12-09-pagamento-do-link-pela-porta-do-comprovante.md).
Quita a dívida 157; cria a 282 a 286 ([docs/05](05_DIVIDA_TECNICA.md)).

**Pegadinhas.**
- **Sem a chave, nada aparece.** O botão depende de `INFINITEPAY_API_KEY` no ambiente do `manto-backend`, mais a
  InfiniteTag e o segredo do aviso que a loja já tem. A variável nasce vazia (`render.yaml`, `sync: false`):
  subir a branch não liga nada. As opções do link (taxa da cliente, validade, pagamento único) só existem com
  a chave; por isso o sistema não gera link sem ela, mesmo a API aceitando.
- **A operadora não cancela link nem estorna por API.** "Cancelar link" é só no sistema; o link segue pagável
  na InfinitePay até vencer. Daí a regra "pagamento provado nunca é descartado": link cancelado ou vencido que
  é pago lança na venda e fica marcado para conferir.
- **A chamada à operadora fica fora de trava de linha.** `gerar` valida, chama, e só então trava o grupo, valida
  de novo e grava. Se a segunda validação recusar, sobra na operadora um link que ninguém viu.
- **O valor lançado é o do link, não o pago.** A cliente paga a taxa do parcelamento; a diferença fica com a
  operadora. `links_cartao.valor_pago` guarda o que ela pagou.
- **Pagamento sem arquivo deixou de significar PIX.** `cancel_ops.gravar_comprovante_no_grupo` e
  `_add_payment_record` decidiam "sem arquivo" comparando com a origem `pix_email` e gravavam essa origem fixa;
  agora usam `EVENT_PAYMENT_ORIGENS_SEM_ARQUIVO` e a origem recebida. Quem ler `EventPayment.origem` tem três
  valores.
- **`virtual_payment_notifications` guarda aviso que não é da loja**: `order_id` nulo e `order_nsu` começando com
  `venda-`. A lista "Pagamentos a conferir" da loja mostra o divergente e o esgotado do link com o título da loja
  (dívida 284).
- **O repasse casa por valor e data.** Transferência que junta link e maquininha não casa e volta a sugerir a
  venda (dívida 283): até os primeiros repasses reais, o Financeiro confere antes de confirmar "É esta?" numa
  venda que tem link pago.
- **Conferir a tela exige dublê.** Fora da produção a trava impede a criação do link; o servidor local sobe por
  um lançador que troca `infinitepay_client._post` (o mesmo dublê do verify). Nenhum link foi criado na conta
  de produção para testar.

### 382 — "Quanto fica no cartão": a cotação sai na hora, sem link (Entrega 1)   (382-cotacao-e-link-de-cartao · 2026-12-09 · sem migration)

> **EM PRODUÇÃO 09/12 ~23h17** (merge `0bf276d7`; nasceu em `C:\tmp\mp382`, da `main` em `67122d01`). Nível 1, backend e frontend, sem
> migration. Detalhe: `specs/382-cotacao-e-link-de-cartao/` (spec com as duas entregas; plano, pesquisa, contrato
> e tasks só da Entrega 1). Verificação: `verify_382` 11/11 no espelho `manto_382` (dump de produção de 08/12
> 02h; o `manto_local` estava numa migration antiga), com quatro cenários que devem falhar (valor inválido, taxa
> inválida, Casting e sem sessão, Comercial gravando a tabela). Typecheck das três SPAs limpo e `ruff check` sem erro
> novo (o I001 de `app/api/__init__.py` já está na `main`);
> telas abertas a 390 px e a 1280 px (resultado do orçamento, página do evento com saldo e quitada, Config.
> Preços com erro, gravação e volta da taxa). Conferência com a operadora (09/12): o dono simulou
> R$ 2.000,00 no app da InfinitePay — 1x de R$ 2.087,69 e 12x de R$ 199,99, um centavo acima da primeira versão
> nos dois; a parcela passou a arredondar para cima (`ROUND_CEILING`) e o verify prende os dois valores. Falta
> um segundo valor e uma parcela do meio (dívida 279). As etapas `/speckit-clarify`, `-checklist`,
> `-analyze` e `-converge` não foram rodadas; o `tasks.md` foi escrito à mão no modelo. O verify foi escrito antes
> do núcleo, mas a primeira execução parou no esquema do `manto_local`: não foi visto falhando pelos motivos certos.

**O pedido.** "Às vezes as pessoas pedem só uma cotação, quanto ficaria? Aí a gente vai, gera o link, manda pra
ela, só pra ela falar, não, eu vou pagar no Pix mesmo" (dono, 08/12). Respostas dele no mesmo dia: taxa do cartão
sempre repassada à cliente; não há parcela sem juros; plano básico, recebe no dia seguinte; a cotação fica na
calculadora e na página do evento.

**O que mudou.** Diálogo "Quanto fica no cartão" (telas em [docs/02](02_MAPA_DE_PAGINAS_E_UX.md): `/orcamento/:id`,
aba Comercial do evento e `/orcamento/configuracoes`; regra em
[demais domínios](regras-de-negocio/demais-dominios.md), "Orçamento — cotação do cartão", e em
[agenda e eventos](regras-de-negocio/agenda-e-eventos.md), invariante 12c). Núcleo puro
`app/orcamento/cartao.py`; `GET /api/cartao/cotacao` em `app/api/cartao_read.py`; bloco `cartao` no
`pricing_config` e no `POST /api/orcamento/settings` (contrato em [docs/01](01_SISTEMA_E_BANCO.md) §3.13, "Feature
382"). Decisão: [a conta do cartão existe só no servidor](decisoes/2026-12-08-cotacao-do-cartao-so-no-servidor.md).

**Pegadinhas.**
- A InfinitePay publica a tabela, não a conta, e não tem API de simulação nem ambiente de teste. A fórmula
  (valor ÷ (1 − taxa)) nasceu como premissa e só a simulação do dono no app mostrou o detalhe: a operadora
  arredonda a parcela para cima. Com o arredondamento comum a cotação ficava um centavo abaixo do checkout — e a
  Manto receberia centavos a menos. Não se criou link na conta de produção para conferir.
- A regra de repasse da 318 (`pix_ops.sugestoes_de_repasse`) procura PIX da InfinitePay perto de 0,96 do saldo,
  o que sugere que, em vendas passadas de 1x, a taxa foi absorvida pela Manto. A resposta do dono agora é "sempre
  repassada": se a prática mudar de vez, o alvo de 0,96 deixa de valer para as vendas novas. Não mexido aqui.
- No orçamento cota-se o valor cheio da duração, não o "PIX à vista" (confirmado pelo dono em 09/12).
- Salvar Config. Preços com uma taxa inválida não grava nada do formulário (o bloco é validado antes do `save`).
- O módulo `cartao_read` só existe porque está importado em `app/api/__init__.py`.
- Dívidas 279 a 281 numeradas na branch: renumerar no merge se outra branch subir antes.

**Entrega 2 (não feita).** Link gerado na venda pela `infinitepay_client` (opção `assured_installments: 0` exige
a `INFINITEPAY_API_KEY`, que só o dono gera e cadastra no Render), aviso pelo `manto-avisos`, reconsulta e
pagamento lançado sozinho; quita a dívida 157. Histórias 4 a 6 e FR-020 a FR-031 da spec; sem plano ainda.

### 378 — Planilha de Pagamentos exporta o lote de Pix do Cora   (378-csv-pix-cora · 2026-12-07 · sem migration)

> **EM PRODUÇÃO desde 07/12/2026 ~11h41** (merge `32746a25`, junto com a 377). Nível 2, só frontend: trocou sem
> queda. Detalhe: `specs/378-csv-pix-cora/spec.md`. Verificação: `verify_378` 8/8 no espelho `manto_378` (dump de
> produção de 07/12 02h + `flask db upgrade`), com o módulo da tela empacotado pelo esbuild e rodado no node; as 12
> chaves do lote do 13º de 05/12 saem iguais a partir do cadastro. Typecheck das três SPAs limpo; tela aberta a
> 1280 px e a 390 px com o arquivo capturado no navegador. Não conferido: um upload de verdade no Cora.

**O pedido.** "Preciso de um botão na planilha de pagamentos que exporte o csv compativel com o cora" (dono,
07/12). O formato é o que o assistente do Cora Web pediu em 05/12, quando o lote do 13º foi montado à mão:
`nome,chave,valor,descricao`, até 100 lançamentos.

**O que mudou.** Botão "Exportar para o Cora" na Planilha (tela em [docs/02](02_MAPA_DE_PAGINAS_E_UX.md)
`/financeiro/pagamentos`; regra em [financeiro](regras-de-negocio/financeiro.md), "Lote de Pix do Cora"). Módulo
puro `frontend/apps/internal/src/lib/coraCsv.ts`: escolhe os itens (seleção menos pagos; sem seleção, os
pendentes visíveis), normaliza a chave Pix, agrupa um Pix por chave em centavos e escreve o CSV. Resumo
`components/Pagamentos/ResumoLoteCora.tsx` com o que ficou de fora e por quê.

**Pegadinhas.**
- O `coraCsv.ts` não importa `lib/pagamentos.ts`: ele puxa o `@manto/ui` e o pdf.js, que o esbuild não empacota
  para o node, e o verify roda o módulo da tela de verdade. Os rótulos do Pix (`ROTULO_PIX`) repetem os de
  `TYPE_LABELS`, sem acento.
- Gasto, BV e conta recorrente não têm tipo de chave gravado. 11 dígitos sem tipo é CPF ou celular: decide o
  dígito verificador do CPF, depois o terceiro dígito 9.
- A descrição não leva vírgula ("Cache 01/12 + 03/12"): com vírgula o campo sai entre aspas, e não se sabe se o
  leitor do Cora entende.
- A limpeza do verify apaga todo usuário `__v378_%`, inclusive o que se cria para abrir a tela.

### 377 — Alterar o nome de um personagem sem excluir e refazer   (377-renomear-personagem · 2026-12-07 · sem migration)

> **EM PRODUÇÃO desde 07/12/2026 ~11h41** (merge `64cb1b81`, junto com a 378). Nível 2. Só frontend: trocou sem queda.
> Detalhe: `specs/377-renomear-personagem/spec.md`. Verificação: `verify_377` 4/4 (dois cenários que devem
> falhar) no espelho `manto_377` (dump de 07/12 02h + upgrade até `f376a1b2c3d4`); typecheck das três SPAs
> limpo; tela aberta a 375 px e no desktop.

**O pedido.** Em 07/12 a Gabi mandou ao dono um print do painel de Personagens de um tema: "tem q colocar um
botao para alterar o nome", "pq agora eu tenho q excluir e refazer td". O painel não deixava trocar o nome
depois de criado, e excluir para refazer leva junto a foto, a ficha e a página própria.

**O que mudou.** Tela em [docs/02](02_MAPA_DE_PAGINAS_E_UX.md) (painel de Personagens do gerenciador). Um lápis
(✎) ao lado do nome abre o campo abaixo da linha, com Cancelar e Salvar nome. O `PATCH
/api/admin/catalogo/personagens/<id>` já aceitava `name` (só Superadmin, nome vazio = 400); o backend não mudou.

**Pegadinha.** A primeira versão punha o campo dentro da coluna do nome: a 375 px ele sumia, espremido entre a
foto e o botão "Ficha & página". O campo agora ocupa a largura toda da linha. O slug não acompanha o nome de
propósito: é o endereço já publicado.

### 376 — Ponto: batida fora do horário pede o motivo, e o celular lembra a hora de bater   (376-ponto-justificativa-lembretes · 2026-12-07 · `f376a1b2c3d4`)

> **EM PRODUÇÃO desde 07/12/2026 ~05h46** (merge `1beeb3f0`, lote, junto com a 363b: as duas mexem nos mesmos
> arquivos do ponto). Migration `f376a1b2c3d4`, aditiva; nasceu sobre `f363a1b2c3d4` e foi reencadeada sobre
> `f369a1b2c3d4` no lote: o head em produção passou a `f376a1b2c3d4`. Nível 1. Detalhe: `specs/376-ponto-justificativa-lembretes/spec.md`.
> Verificação: `verify_376` 22/22 (sete cenários que devem falhar), `verify_363` 31/31, `verify_363b` 12/12 e
> `verify_332` 17/17 no espelho `manto_363b`; `ruff check` e typecheck das três SPAs limpos; telas abertas a
> 390 px (pedido do motivo, mês, lembretes em todos os estados, pendências e regras do RH), com o registro do
> aparelho dublado. A notificação num aparelho de verdade não foi conferida (dívida 273). A convergência fechou
> quatro acabamentos: foco e borda vermelha no campo recusado de "Regras do ponto"; a linha de ajuda dessa seção
> na lista de textos; o almoço batido fora de qualquer horário no cenário 7 do verify; e as funções de
> `lembrete_ops` divididas, sem mudar o comportamento.

**O pedido.** Em 07/12, primeiro dia do ponto, o dono leu o tutorial da equipe. O tutorial dizia "para fechar a
semana em dia, saia hoje às 17:20" e que o almoço não batido era descontado sozinho. Lido assim, a pessoa escolhe
o próprio horário sem falar com ninguém, e o almoço se resolve em silêncio. Nas palavras dele: "Na realidade ele
até pode fazer isso, só que exige uma justificativa. Tendo uma justificativa válida, tudo bem, aí ele escreve,
beleza." E sobre o almoço: "acho que tem que gerar um aviso, alguma coisa do tipo [...] alguma notificação no
aplicativo, lembrando ela." Ele quer as duas coisas à vista: quem sai do horário escreve por quê, e quem esquece
de bater é lembrado.

**O que mudou.** Schema em [docs/01](01_SISTEMA_E_BANCO.md) §2.10.3; rotas, rotina de fundo e RBAC em §3.2,
§3.13.7 e §4.3; telas em [docs/02](02_MAPA_DE_PAGINAS_E_UX.md) §A.8; regras em
[regras do RH](regras-de-negocio/rh.md) (fluxos 7 e 8 e os invariantes da 376).
- **Motivo da batida.** `ponto_ops.bater` compara a entrada e a saída na sede com o previsto do dia
  (`ponto_calculo.janela_prevista`, que deixou de ser privada, e `fora_do_horario`), depois de conferir o local e
  antes de gravar. Acima do limite e sem motivo, recusa `justificativa_obrigatoria`; com motivo, grava em
  `ponto_marcacoes.justificativa`. O limite é do RH (`cadastro_ops.definir_regras`).
- **O RH lê.** `rh_leitura` põe a batida com motivo e ainda não vista nas pendências como "batida a rever" pelo
  motivo `fora_do_horario`, com a lista dos motivos; o painel devolve as regras do ponto. "Marcar como vista" é o
  `marcar_revista` de sempre.
- **Lembretes.** Módulo novo `app/rh/lembrete_ops.py`: uma função pura diz que lembretes são devidos agora, o
  ciclo reserva cada um em `ponto_lembretes` e entrega pelo Web Push da 332, com urgência alta e prazo de 20
  minutos (com a urgência normal o celular em economia de bateria seguraria o aviso além do prazo). A rotina
  `_start_ponto_lembretes` chama o ciclo a cada minuto. A pessoa liga e desliga em "Meu ponto"
  (`PUT /api/ponto/lembretes`).
- **Aviso com público.** `push_ops.Aviso` ganhou `publico` e `ttl_s`; o filtro de quem recebe roda na entrega. O
  registro do aparelho (`/api/push/*`) passou a aceitar quem tem jornada, além de quem atende as Conversas.
- **Almoço à vista.** `ponto_calculo.Resultado.almoco_descontado_min`; o mês escreve "Almoço não batido: 1h
  descontada.". A conta do dia não mudou.
- **Telas.** `JustificarBatidaModal` (o pedido do motivo depois do toque) e `LembretesDoPonto` (oferta no cartão,
  estado em "Meu ponto"), no `BaterPontoCard` e em `MeuPontoPage`; "Motivo: …" e o almoço descontado no
  `EspelhoDoMes`; no RH, `JustificativasDaBatida` (pendências e mês da pessoa) e `RegrasDoPontoForm` em
  `/rh/configuracao`.
- **Tutorial.** `docs/tutoriais/ponto/` (18 folhas): o ponto como acordo, o passo "Ative os lembretes", os quatro
  toques do dia e a seção "Chegou ou saiu fora do horário?". As telas dos lembretes e do motivo só existem em
  produção depois do deploy.

**Decisões.**
- [Batida fora do horário é aceita com o motivo escrito; o RH lê, não aprova](decisoes/2026-12-07-batida-fora-do-horario-pede-motivo.md).
- [Lembrete do ponto sai de uma rotina de minuto no backend; a trava é uma restrição única](decisoes/2026-12-07-lembrete-do-ponto-por-rotina-de-minuto.md).
- [O aviso no celular tem público: Conversas para quem atende, ponto para quem tem jornada](decisoes/2026-12-07-aviso-no-celular-tem-publico.md).

**Pegadinhas.**
- Erro de campo do RH é 400, não 422 (`app/rh/erros.py`): o motivo longo demais e os campos das regras do ponto
  voltam assim, diferente do resto da API.
- A recusa do motivo é levantada direto (`RhRecusa`), não por `ponto_ops._recusar`: o `_recusar` grava a
  tentativa, e a recusa do motivo viraria tentativa.
- O `verify_363` (cenário 8) e o `verify_363b` (cenário 8) batiam fora do limite sem motivo. Com a regra nova a
  batida voltava 409; os dois passaram a mandar um motivo.
- O espelho local trava o push (`WEB_PUSH_SUPPRESS`) e o verify dubla o envio: a notificação de verdade só se
  confere em aparelho, e no iPhone só com o sistema na Tela de Início.
- Em produção os lembretes dependem das chaves de aviso da 332 estarem preenchidas. Sem elas a rotina sai sem
  tocar o banco e a tela não oferece os lembretes. Conferido em 07/12: `GET /api/push/chave` em produção devolve
  `ligado: true`.
- A rotina dos lembretes pode rodar em mais de um processo do gunicorn (o `render.yaml` pede três workers, e o
  código não conta com rodar numa cópia só). Quem segura o envio em dobro é a restrição
  única de `ponto_lembretes` (`INSERT … ON CONFLICT DO NOTHING`), não um lock.
- A dívida da 363b foi renumerada para 271 no merge da `main` (a 372 publicou antes com a 269 e a 270). As da 376
  nasceram 272 a 275.
- Quem decide se o motivo é necessário é o servidor, com a hora truncada no minuto em que a batida chega: o pedido
  aberto às 16:44 e enviado às 16:46, já dentro do limite, entra sem guardar o motivo.

**Premissas, a confirmar com o dono.** Limite de 15 minutos (acima da compensação de 10 minutos combinada em 30/11
e abaixo da hora que ele citou), configurável pelo RH. A justificativa vale nos quatro sentidos, inclusive atraso
e saída depois. O RH lê e marca como vista, sem aceitar nem recusar. O desconto automático do almoço continua,
agora à vista. Lembrete do almoço num horário único (12:00), do RH. Quatro lembretes, um de cada por dia, sem
repetição, ligados por padrão. Dia com evento na escala não tem lembrete de saída.

**Dívidas.** Criadas a 272 a 275 no [docs/05](05_DIVIDA_TECNICA.md) (retenção de `ponto_lembretes`, lembrete
nunca visto em aparelho, "Sair" remove o aparelho, motivo perdido no reenvio recusado). Nada quitado.

**O que falta.**
- O "sobe" do dono (merge na `main` e push à noite, junto com a 363b; reinicia o backend ~1 min).
- Conferir a notificação num Android e num iPhone de verdade, com o sistema na Tela de Início (dívida 273).
- Regravar a jornada da Lucimara e do Ruan com o sábado "Nem toda semana", antes de 12/12 (está na 363b).
- O dono confirmar as premissas acima.

---

### 363b — Dia da jornada que não é de toda semana (o sábado da Lucimara e do Ruan)   (363b-sabado-eventual · 2026-12-01 · sem migration)

> **EM PRODUÇÃO desde 07/12/2026 ~05h46** (merge `1beeb3f0`, lote, junto com a 376). Pronta na branch em
> 01/12/2026. A jornada da Lucimara e do Ruan ainda não tem o sábado: o dono acerta depois. `verify_363b` 12/12 e
> regressão `verify_363` 31/31 no espelho `manto_363b` (head `f363a1b2c3d4`); antes do código, 7 FALHA pelo
> motivo certo (o sábado sem batida saía como falta de 7 horas com pendência). Typecheck das três SPAs e
> `ruff check` limpos. Telas abertas a 375 px com usuário descartável e o relógio do RH num sábado: "Meu
> ponto", formulário da jornada e lista da equipe, sem rolagem lateral. Nível 2. Detalhe:
> `specs/363b-sabado-eventual/spec.md`.

**O pedido.** O dono, ao passar os horários para o cadastro: "Lucimara das 9 as 17h de segunda a sexta e 2
sabados por mes das 8 as 16. Mesma coisa para o Ruan". A jornada da 363 é por dia da semana e recusa a batida
em dia fora dela: sábado fora da jornada não registrava o sábado trabalhado, e sábado dentro dela transformava
toda folga em falta. Entre ajustar o sistema, cadastrar as folgas como dia sem expediente ou deixar o sábado
fora do ponto, ele escolheu ajustar.

**O que mudou.**
- `jornada_ops`: o dia aceita `"eventual": true` (a chave só é gravada quando verdadeira; valor que não é
  booleano → 400 em `fields.dias`). `carga_semanal_min` soma só os dias fixos; `resumo` passou a dizer
  "seg a sex, 9h às 17h; sáb em algumas semanas, 8h às 16h".
- `ponto_calculo`: `Previsto.eventual`. Dia eventual sem batida é folga em qualquer tempo e tem previsto zero;
  com batida, vale o previsto do dia (saldo, tolerância, almoço e dia incompleto como nos outros).
- `rh_leitura`: `hoje.previsto.eventual` para a tela; na lista da equipe o dia eventual sem batida é "Sem
  jornada hoje"; e a jornada que começa depois aparece com `comeca_em`.
- Telas: caixa "Nem toda semana" em cada dia do `JornadaForm`, com a frase "A pessoa bate o ponto só nos dias
  em que trabalhar. Sem batida, o dia conta como folga."; no `BaterPontoCard`, "Hoje não é dia fixo da sua
  jornada. Bata o ponto só se for trabalhar."; na lista do RH, "…, a partir de 07/12/2026".

**Decisão.** [Dia que não é de toda semana é uma marca no dia da jornada, não uma escala por data](decisoes/2026-12-01-dia-eventual-na-jornada.md).
Regra em [regras do RH](regras-de-negocio/rh.md), invariante "Dia eventual".

**Dois defeitos da 363 achados no primeiro cadastro em produção, corrigidos aqui.**
- A lista da equipe dizia "Sem jornada cadastrada" para quem tinha a jornada salva com início futuro (as quatro
  primeiras foram salvas com início em 07/12): `equipe()` só olhava a jornada que vale hoje.
- No celular o formulário cortava os minutos dos campos de hora ("10:0"): três colunas a 375 px. Agora são duas
  colunas no celular e três do `sm` para cima.

**Pegadinhas.**
- O sistema não confere os "2 por mês": sábado combinado e não trabalhado é folga e não aparece em lugar nenhum
  (dívida 271; nasceu 269 na branch e foi renumerada em 07/12, porque a 372 publicou antes com a 269 e a 270).
- O `verify_363b` reaproveita a semente e os dublês do `verify_363` (`import verify_363 as v`, usuários
  `__v363_*`): os dois não rodam ao mesmo tempo.
- A jornada com início futuro pode ser regravada com a mesma data (`criar_vigencia` troca os dias da vigente):
  é assim que o sábado entra na jornada da Lucimara e do Ruan depois do deploy, sem criar vigência nova.

**Para publicar.** Merge na `main` e push à noite (reinicia o backend ~1 min). Depois: sonda `GET /api/ponto/meu`
(401 em JSON sem sessão) e regravar em produção a jornada da Lucimara e do Ruan (início 07/12/2026) com o
sábado das 8h às 16h, intervalo de 60 minutos, marcado "Nem toda semana". Tem de ser antes de 12/12, o
primeiro sábado.

---
### 375 — "Cliente não informou o horário": o noturno cobrado às claras e o limite pelo horário real   (375-cliente-nao-informou-horario · 2026-12-06 · sem migration)

> **EM PRODUÇÃO desde 07/12/2026 ~05h46** (merge `ea8965e1`, lote). Pronta na branch em 06/12/2026. `verify_375` 18/18 no
> espelho `manto_375` (dump de produção de 06/12 02h, head `f363a1b2c3d4`), com um cenário que deve falhar (Casting
> não calcula orçamento); regressão: `verify_339` 37/37, `verify_307` 17/17 e `verify_359` 13/13. `verify_309`
> (18/19), `verify_313` (16/18) e `verify_305` (66/68) falham em cenários que não tocam horário: o gabarito de
> paridade da 309 está velho desde a linha de opt-in da 350 na mensagem (conferido por diff), o da 313 não
> está gerado no worktree, e a 305 esbarra no tomador da nota da 342. Não foram rodados na `main` para
> comparar. Typecheck das três SPAs limpo; `ruff check` limpo nos arquivos tocados, menos um aviso de
> ordem de imports em `app/calendar/routes.py` que já existe na `main`. Telas abertas com usuário descartável
> (Comercial) no espelho: calculadora, memória de cálculo, orçamento gerado, "Recalcular" e "Novo evento", em
> desktop e em 390 px. Nível 1. Detalhe: `specs/375-cliente-nao-informou-horario/`.

**O pedido.** Quando a cliente não informa o horário da festa, a Comercial digitava 19:00 na calculadora de
propósito, para cobrar o adicional noturno. O dono confirmou em 06/12 que a cobrança é intencional e pediu um
botão para fazer isso às claras. O truque deixava a mensagem para a cliente com "• Horário: 19h00" e dava R$ 50
a mais de limite de cachê a cada vaga mesmo em festa de dia, porque o limite lia o horário do orçamento.

**O que o dono decidiu (06/12).** Com a caixa marcada o noturno continua cobrado da cliente. O limite de cachê
só ganha os R$ 50 se o evento de fato começar às 19h ou depois; em evento de dia a sobra fica com a Manto.
Venda e comissão seguem normais, sobre o valor cheio. Nada retroativo: orçamento antigo fica como está.

**O que mudou.**
* **Calculadora** (`OrcamentoCalculadoraPage.tsx`, `lib/orcamento.ts`): caixa "Cliente não informou o horário" sob
  Data e Horário. Marcada, o horário fica vazio e desabilitado e o corpo leva `horario_nao_informado: true`.
  "Recalcular" reabre com a caixa; "Limpar tudo" desmarca.
* **Núcleo** (`quote_ops.calculate_quote`): só `true` liga a marca; ela vence o horário enviado junto. Cobra o
  noturno como às 19h, escreve "· horário não informado pela cliente" na linha da memória, tira "• Horário" da
  mensagem e põe a chave no `quote` e no `snapshot` **só quando marcada**. Sem a caixa, a resposta é a de antes,
  sem chave nova.
* **Limite de cachê** (`teto_ops.noturno_do_teto`, fonte única): `_compute_performer_caches` ganhou
  `inicio_evento`. Com a marca, o noturno entra pelo início real do evento; sem a marca, pelo horário do
  orçamento. Passam o início a criação, o vínculo 273 e o recálculo por tipo da 339.
* **Novo evento** (`_build_orcamento_prefill`, `DadosEventoBlock.tsx`): de orçamento com a marca o início nasce
  vazio e a tela orienta a informar o horário combinado. O início segue obrigatório.
* **Horário que muda depois** (`teto_ops.recalcular_tetos_pelo_horario`, `event_ops.ajustar_tetos_pelo_horario`):
  quando o início cruza as 19h, pelo cabeçalho, pelo "Editar tudo" ou pelo Google Agenda, o limite das vagas
  casadas com o orçamento sobe ou desce a diferença do noturno, com linha no histórico do evento e aviso a quem
  editou. `_casar_vagas` saiu de dentro de `recalcular_tetos_pelo_tipo`, sem mudar o resultado.
* Regras: [orçamento](regras-de-negocio/demais-dominios.md) e
  [agenda e eventos](regras-de-negocio/agenda-e-eventos.md), invariante 11b. Decisão:
  [o noturno do limite segue o horário real](decisoes/2026-12-06-noturno-do-limite-pelo-horario-real.md).

**Riscos e pegadinhas.**
* **Janela de deploy.** Com a tela nova e o servidor antigo, a caixa seria ignorada e o preço sairia sem o
  noturno. O servidor devolve `quote.horario_nao_informado`; sem a chave, a tela trava o "Gerar orçamento".
* **O ajuste pelo horário é por diferença.** O limite gravado depende do caminho (troca de tipo, duração do dia
  da criação), então o horário só soma ou tira a parcela do noturno. Quando o resultado não bate com a conta do
  orçamento, a nota do limite ganha " · noturno R$ 50 (início às 19h ou depois)" ou o inverso.
* **Quem chamar `_compute_performer_caches` para um evento sem passar `inicio_evento`** calcula o limite sem o
  noturno em orçamento com a marca. O `verify_307` tinha um dublê com a assinatura antiga e foi ajustado.
* **Um orçamento liga a um evento só** (273): o verify salva um orçamento por evento.
* "19h" e "R$ 50" moram na venda (`quote_ops`) e no limite (`teto_ops`): dívida 278.
* O truque antigo continua funcionando: quem digitar 19:00 sem marcar a caixa gera orçamento pela regra antiga.

**Perguntas abertas ao dono.** Avisar o Casting pelo sino quando o limite muda pelo horário (hoje: só histórico
e aviso a quem editou)? A mudança de horário feita direto no Google Agenda deve mesmo ajustar o limite (hoje:
ajusta)?
### 369 — Frentes por ocasião e sugestão pelo formulário   (369-frentes-por-ocasiao · 2026-12-01 · migration `f369a1b2c3d4`)

> **EM PRODUÇÃO desde 07/12/2026 ~05h46** (merge `31529221`, lote; migration reencadeada sobre `f368a1b2c3d4`).
> Pronta na branch em 01/12/2026 (worktree `C:\tmp\mp369`). `verify_369` 8/8 no espelho `manto_369`
> (dump de produção de 01/12 02h + `f363a1b2c3d4` + `f369a1b2c3d4`), com o cenário que deve falhar (frente
> "social" recusada); `verify_348` 16/16 no mesmo espelho, depois de trocar "social" pelas frentes novas nos
> cenários 12 e 13; migration ida e volta (downgrade e upgrade); `ruff check` limpo; typecheck das três SPAs
> limpo. Telas abertas no Browser pane: aba Comercial ("Festa adulta · sugerida pelo formulário"; seletor com as
> sete, já marcado) e painel de marketing. Nível 1. Detalhe: `specs/369-frentes-por-ocasiao/`. Decisão:
> [frentes por ocasião](decisoes/2026-12-01-frentes-por-ocasiao.md).

**O pedido.** "Acho que precisamos revisar um pouco as frentes que decidimos: Festas infantil, Festa de 15 anos,
Casamentos, Corporativos, Festas adultas. […] Pq aí fica mais fácil de categorizar a frente de cada evento." E:
"Dá para saber às vezes de onde é a festa pelo formulário. […] Adicione também EducaManto e Loja Virtual, claro."

**O que mudou.**
- `MARKETING_FRENTES` (`app/constants.py`): sete frentes, nesta ordem: `festas` "Festa infantil",
  `quinze_anos`, `casamento`, `corporativo`, `adulta`, `educamanto`, `loja`. O slug `festas` ficou para a
  infantil, então as festas gravadas e as campanhas `FESTA` não mudaram de lugar. Prefixos de campanha: `FESTA`
  ou `INFANTIL`, `15ANOS`, `CASAMENTO`, `CORP`, `ADULTO`, `EDU`, `LOJA` (`SOCIAL` deixou de valer).
- Migration `f369a1b2c3d4` (só dados): entram as três frentes e os 36 meses do calendário (o foco de "social"
  copiado para 15 anos e casamento); quem apontava para "social" fica sem frente; "social" sai. Em 01/12 nenhuma
  linha da produção apontava para ela.
- `calendar/frente_ops.py`: a sugestão lê, depois do título, o **formulário ligado mais recente**. Formulário
  corporativo → Corporativo. Idade até 12 → infantil, 15 → 15 anos, 18 ou mais → adulta (vale o primeiro
  número; 13, 14, 16 e 17 ficam para a vendedora). Em SQL é uma subconsulta em `form_responses` que tira a idade do
  JSON por expressão regular. `sugestao_do_evento` devolve também a origem (`titulo`/`formulario`), que o bloco
  `venda` do detalhe do evento manda em `frente.sugestao_origem`. Na regra do título, o tipo `VM`/`VIRTUAL`
  passou a vir antes de "casamento" no título ("(VM) MICKEY CASAMENTO" é loja).
- Aba Comercial: "Festa adulta · sugerida pelo formulário"; no seletor, "Sugerida pelo formulário. Confira antes
  de salvar."; sem sugestão certa, "O título e o formulário não dizem a frente. Selecione a frente da venda."
- Skill `marketing-auditor` e agente `diretor-criativo`: as frentes novas e os prefixos.

**Medido no espelho (742 eventos principais).** Frente gravada ou sugerida: infantil 643, corporativo 36, loja 34,
adulta 13, 15 anos 11, casamento 3, EducaManto 2.

**Pegadinhas.**
- A idade é lida do texto do JSON (`data`), gravado com `ensure_ascii=False` e `", "`. Mudar a serialização de
  `formularios_ops` quebra a regra em SQL sem erro; o `verify_369` (cenário 6) compara Python e SQL em todo evento.
- O título não diz a ocasião (lista personagens). A frente da festa adulta sem formulário só existe se a
  vendedora escolher.

**Fora.** Campo "Tipo de festa" no formulário (sugestão ao dono); gravar sozinha a frente do formulário;
renomear campanhas na Meta e no Google.

### 368 — Cachê alterado depois do banco avisa os Superadmins   (368-cache-alterado-no-banco · 2026-12-01 · migration `f368a1b2c3d4`)

> **EM PRODUÇÃO desde 07/12/2026 ~05h46** (merge `89918217`, lote). Pronta na branch `368-cache-alterado-no-banco` em
> 01/12/2026 (worktree `C:\tmp\mp368`, da `main` `0c70fdcf`).
> `verify_368` 11/11 no espelho próprio `manto_368` (dump de produção de 01/12 02h + `f363a1b2c3d4` + `f368a1b2c3d4`);
> `verify_356` 12/12 e `verify_339` 37/37 no mesmo espelho (as portas do cachê não regrediram); typecheck das três SPAs
> limpo; `ruff check` sem erro novo. Telas abertas com Superadmin descartável no espelho, refazendo o caso real do evento
> 1532: card da Karen (Coordenador) e da Sambra (Fada Madrinha) com a frase e a situação "No banco" mantida, Planilha de
> novembro com o bloco e as marcas, "Conferido" em 390 px (sem rolagem lateral, botões de 44 px). Nível 1. Detalhe:
> `specs/368-cache-alterado-no-banco/`. Decisão: [docs/decisoes/2026-12-01-alteracao-de-cache-depois-do-banco.md](decisoes/2026-12-01-alteracao-de-cache-depois-do-banco.md).

**O pedido.** Conversa do dono com a Maria Gabriella em 01/12 (12h11–12h17): no evento de domingo 29/11 (Fada Madrinha +
Bela + Cinderela, id 1532), a Karen e a Sambra já estavam No banco quando o Casting trocou os cachês (Karen R$ 390 → R$ 890,
Sambra R$ 890 → R$ 390). Ninguém avisou, e a Maria Gabriella foi procurar os valores de antes. O dono: "se o valor já está no
banco e o cachê muda, ele pode até mudar, mas isso gera um alerta para os superadmins e deve aparecer lá na planilha de
pagamentos também […] mostra talvez o que era antes e o que ficou depois". Decisões do mesmo dia: a situação continua No
banco; vale para No banco e Pago; troca e retirada da pessoa também avisam; a marca só sai com o "Conferido" do Superadmin.
O espelho confirmou a dívida 238: as duas vagas estavam de volta em "Não pago" depois do "Salvar".

**O que mudou.**
- Tabela nova `alteracoes_de_cache` (`AlteracaoDeCache`), aditiva, todas as FKs `SET NULL`.
- Núcleo `app/financeiro/alteracao_cache_ops.py`: `tirar_foto` antes de mexer, `registrar` antes do commit (grava, avisa
  os Superadmins menos o autor, `urgent` quando estava No banco), `frase_para_quem_salvou`, `pendentes`, `anotar_itens` e
  `conferir` (UPDATE condicional). Aviso novo `cache.alterado_depois_do_banco` no catálogo da 272.
- Portas: `casting_ops.assign_role` (Não pago só para quem entra; parâmetro `avisos`), `casting_ops.delete_role`,
  `event_ops._reconcile_characters` (personagens, retirada pelo formulário e coordenador; o formulário passou a pôr Não pago
  em quem entra, antes deixava a situação de quem saiu). `POST /api/roles/<id>/assign` devolve `warnings`.
- `GET /api/financeiro/pagamentos`: `alteracoes_pendentes`, `pode_conferir_alteracoes` e `item.alteracao`. Endpoint novo
  `POST /api/financeiro/alteracoes-de-cache/<id>/conferido`, só Superadmin.
- Tela: a frase no próprio card do Casting (`useAssignRole(eventId, onAvisos)`); na Planilha, o bloco
  `components/Pagamentos/AlteracoesDepoisDoBanco.tsx` e a marca `AlteracaoHint` nas duas caras do item.
- Dívida **238 quitada**.

**Pegadinhas.**
- Porta nova que escreva `cache_value` ou `talent_id` de vaga existente precisa da foto e do `registrar`, senão escapa
  do aviso. Ficaram de fora de propósito: o sync do Google, a saída de SHOW, a exclusão do evento e o "Excluir" da
  Planilha.
- O `registrar` do card roda antes de `resolver_sobra`, que pode excluir a vaga na mesma gravação. A vaga excluída já nasce
  com `event_role_id` nulo.
- O `MoneyInput` lê dígitos como centavos: no Browser pane, "890" vira R$ 8,90. Digite "89000".

### 372 — Loja entre uma edição e outra: "Novas datas em breve"   (372-loja-novas-datas-em-breve · 2026-12-05 · sem migration)

> **EM PRODUÇÃO desde 05/12/2026 ~18h45** (de dia, a pedido do dono; só frontend, sem queda). Typecheck das três
> SPAs limpo; página aberta em 390 px e 320 px. Nível 2. Detalhe: `specs/372-loja-novas-datas-em-breve/spec.md`.

**Motivação.** A primeira campanha da loja (chamada com o Papai Noel, 06/12) fechou sem venda de verdade: 6
pedidos, 1 pago, e o pago era um teste do dono. Na Meta foram R$ 571,95, 5.303 cliques e 3.187 aberturas da
página desde 16/11. O dono mandou fechar e deixar no endereço um aviso de que novas datas vêm.

**O que mudou.**
* `components/loja/EntreTemporadas.tsx` (novo) e `ENTRE_TEMPORADAS` em `lib/lojaTema.ts`: a página da loja sem
  edição aberta. `VitrineVirtualPage` a mostra quando a vitrine vem vazia; `CampanhaVirtualPage`, quando a
  campanha responde 410, com o aviso "As reservas desta edição estão encerradas.".
* `frontend/server.js`: prévia de link da loja com título e descrição novos e sem imagem (dívida 269).
* Regra de como se fecha a loja: [loja-virtual](regras-de-negocio/loja-virtual.md), "Loja entre edições".

**Feito em produção, fora do código.** Campanha `papai-noel` pausada (`alterar_status`, Shell do
`manto-backend`); pedido 9 desfeito por `limpar_venda_teste.py --forcar` (sem devolução: o dinheiro era do
dono) e `recorded_sold` acertado de 1 para 0 à mão, com `AuditLog`; anúncio `LOJA · Alô Papai Noel` pausado na
Meta. No Google não havia campanha da loja.

**Riscos e pegadinhas.**
* A landing do Papai Noel não saiu do código: publicar de novo uma campanha traz a página da estação de volta,
  com o texto de Natal. Edição nova pede `lojaTema.ts` novo antes de publicar.
* `/v` agora espera a vitrine responder antes de desenhar (esqueleto): com a API fora do ar, cai na landing da
  estação com "Não conseguimos carregar agora", como antes.
* Seis horários da campanha estavam marcados como "indisponível" pelo dono desde 19/11. Se algum era reserva
  combinada fora do site, a família não foi avisada pelo sistema.
* `limpar_venda_teste.py` não devolve a vaga de vídeo (dívida 270).

### 370 — WhatsApp e cachê no "Exportar elenco"   (370-exportar-elenco-cache-whatsapp · 2026-12-01 · sem migration)

> **EM PRODUÇÃO desde 01/12/2026 ~14h15** (de dia, a pedido do dono; só frontend, sem queda). `verify_370` 6/6 no espelho `manto_363b` (head `f363a1b2c3d4`); typecheck das três
> SPAs limpo; modal aberto como Casting e como Comercial. Nível 2. Detalhe: `specs/370-exportar-elenco-cache-whatsapp/spec.md`.

**O pedido.** O dono: no "Exportar elenco", poder exportar também o cachê e o número de WhatsApp.

**O que mudou.** Duas caixas novas no modal (`EventHeader.tsx`), desmarcadas por padrão: **WhatsApp**
(`WhatsApp: +55…`, dígitos com DDI de `Talent.whatsapp_number`) e **Cachê** (`Cachê: R$ 200,00`, via
`formatBRL`). Nada mudou no servidor: os dois campos já vinham no detalhe do evento.

**Pegadinha.** O cachê só chega no JSON para Casting e Superadmin (`show_casting`, `_serialize_role`), mas a
Comercial também abre o modal. A caixa "Cachê" some para quem não recebe o valor, em vez de ficar uma opção
que sempre exporta vazio. `formatBRL` não põe o "R$": o prefixo vai no texto.

---
### 367 — Menu lateral na ordem do trabalho e Início como caixa de entrada   (367-menu-e-inicio · 2026-12-01 · sem migration)

> **EM PRODUÇÃO desde 01/12/2026 ~03h02** (merge `00a3ceb2`, lote com 363, 365, 362 e 359). Pronta na branch em
> 30/11/2026. A branch nasceu da
> `363-ponto-digital` (commit `c46ce20a`), que já tinha a `main` de 30/11 e mexe nos mesmos dois arquivos; sobe no
> mesmo lote. `verify_367` verde (42 conferências, 256 pessoas na matriz; sem banco, porque a feature não tem
> backend); typecheck das três SPAs limpo; `ruff check` limpo no verify. Telas abertas em 1440×900 e 390×844 com
> usuário descartável no espelho `manto_363b`: menu do Superadmin e de "Ver como: Comercial", abas de Orçamentos,
> Administração e Marketing, busca, grupo recolhido que sobrevive ao recarregar, Início com troca de fila, e o
> mesmo no celular (gaveta, abas em duas linhas, lista → fila → "‹ Filas"). Nível 1. Detalhe:
> `specs/367-menu-e-inicio/`.

**O pedido.** "Preciso que verifique os botões de acesso rápido do menu lateral, veja quais você unificaria e por
quê. Hoje está difícil de achar as coisas, principalmente para superadmins e comercial." E, sobre o Início: "são
vários quadradinhos; se um está minimizado, o outro está grande, aí fica feio, porque na esquerda não tem nada
mostrando". Entre três desenhos para o Início, o dono escolheu o modo A (caixa de entrada) em 30/11.

**O que mudou.** Só frontend.
- `lib/navigation.tsx` reescrito em três níveis (grupo → item → aba), na ordem do trabalho: Comercial, Elenco e
  produção, Marketing, Financeiro, Sistema. Dez itens reúnem páginas irmãs em abas (Orçamentos, Vendas, Clientes,
  EducaManto, Loja virtual, Impressão 3D, Marketing, Gastos, RH, Administração). Nenhuma rota mudou. Exporta
  `buildNavSections`, `abasDaPagina`, `itemEmDestaque`, `acaoNovoEvento`, `linhasDoMenu`, `enderecosDoMenu` e
  `buscarNoMenu`.
- `AppShell.tsx` desenha a barra de abas (`components/AbasDoModulo.tsx`) acima do `<Outlet/>`, o campo "Ir
  para…" (Ctrl+K) e, em destaque, o botão da Agenda com o "+" de "Novo evento" ao lado. As páginas não foram
  editadas para isso. O destaque nasceu em "Novo evento" e mudou no mesmo dia, a pedido do dono: criar evento é
  da Comercial e do Superadmin, a Agenda é de todo mundo (o item marcado com `destaque` em `navigation.tsx` sai
  da lista e vira o botão).
- `@manto/ui` `AppLayout`: `NavSectionData.collapsible`, `collapseStorageKey` e `navHeader`, todos opcionais.
- Início: `lib/filasDoInicio.ts` (puro: faixas e fila padrão), `components/home/ListaDeFilas.tsx`,
  `SectorPanel` com a prop `fixo`, e `DashboardPage.tsx` com a moldura nova e `?fila=`. Saiu
  `components/HomeOverview.tsx`. O conteúdo dos painéis é o de antes.
- `ClientsListPage.tsx`: saíram os atalhos "Avaliações ›" e "Parceiros ›" (viraram abas).

**Impacto em RBAC e regras.** Nenhum endpoint tocado. A visibilidade de cada item e aba repete a regra de antes;
o verify prova, para 256 combinações de papel, "Ver como" e sinais do servidor, que ninguém perde nem ganha
endereço. Três mudanças de lugar, decididas com o dono: Comissões e PIX recebidos vão para o grupo Financeiro
(que a Comercial passa a ver, com Gastos); "Cancelamentos" vira um item só, no Financeiro, para Financeiro e
Superadmin; rótulos do menu em caixa de frase. Duas abas não eram item de menu, eram atalho da página-mãe com o
mesmo gate: Clientes › Parceiros e RH › Configuração.

**Riscos e pegadinhas.**
- **Merge com a 365**: ela esconde "Temas e licença" do Superadmin (a licença foi para dentro de "Gerenciar
  catálogo") e troca a dica desse item. O `navigation.tsx` conflita; a resolução é ficar com o arquivo da 367 e
  trocar a `isVisible` da aba `marketing-temas` para `MARKETING` sem `SUPERADMIN`, e a dica de `admin-catalogo`.
  Rodar o `verify_367` depois: o commit-base do "antes" segue o da 363, então a aba a menos para o Superadmin
  aparece como perda esperada (ajustar o cenário 1 com essa exceção no mesmo commit).
- A barra de abas fica acima do título da página; alguns títulos repetem a aba (dívida 146, o que sobrou).
- "Pós-evento" e "Aniversários" seguem como atalhos em Clientes: o menu não recebe `pode_editar_base` (dívida 257).
- Os painéis do Início ficam todos montados e só o da fila aberta aparece: é de propósito, para trocar de fila
  não apagar lista expandida nem o aviso de cliente divergente dos Formulários (dívida 261).
- Trocar de fila usa `replace`; só entrar numa fila a partir da lista empilha histórico (o voltar do celular).
- O grupo da página aberta não recolhe e o rótulo dele não é botão.
- O verify lê o menu de antes do git (`c46ce20a`) e empacota com o esbuild de `frontend/node_modules`; precisa
  do `node` no PATH e não usa banco.

**Decisão de arquitetura.** `docs/decisoes/2026-11-30-abas-de-modulo-no-shell.md`. **Dívidas**: quitada a 146 no
que é menu; criadas 257 a 261 (`docs/05`).

### 363 — A equipe bate o ponto pelo celular, e o RH controla jornada, ausência e férias   (363-ponto-digital · 2026-12-01 · migration `f363a1b2c3d4`)

> **EM PRODUÇÃO desde 01/12/2026 ~03h02** (merge `f73f7f6f`, lote), inerte até o dono definir a sede e a jornada de
> cada pessoa. Pronta na branch desde 25/11/2026 ( `main` trazida para a branch em
> 30/11, com 342b, 364 e 366). `verify_363` 31/31 no espelho `manto_363` (dump de produção de 25/11 02h, revisão
> `f360a1b2c3d4`), rodado duas vezes seguidas; com a distância forçada a zero, falham os cenários do bloqueio.
> **Em 30/11, com a migration reencadeada sobre `f364a1b2c3d4`**: `flask db upgrade && python seed.py` ensaiado
> no espelho `manto_363b` (dump de produção de 30/11 02h, revisão `f364a1b2c3d4`) e `verify_363` 31/31 nele.
> Typecheck das três SPAs limpo; `ruff check` limpo nos arquivos tocados. Telas abertas a 390×844 e em tela
> larga. **Não conferido**: a permissão de localização em aparelho de verdade (o Browser pane não entrega
> posição; dívida 250). Nível 1. Detalhe: `specs/363-ponto-digital/`.

**O pedido.** "Preciso cadastrar, principalmente das pessoas que trabalham in loco, a carga horária delas. Quando
elas chegam no trabalho, elas batem um ponto digital com geolocalização, para que seja de verdade. Dias que a
pessoa precisa faltar, ela já consegue marcar pelo sistema, subir um atestado médico." E o caso da Lucimara:
jornada das 10 às 17, evento das 16 às 19, bate a saída no local do evento; "as horas excedentes não contam como
hora extra, porque isso é um trabalho extra pago à parte", e o dia conta como cumprido. Depois de ler a primeira
versão: fora do local **bloqueia**, com raio maior; a batida do almoço é possível e o almoço de duas horas fica
computado; e o controle de férias entra na mesma feature.

**O que mudou.**
- Domínio novo `app/rh/`, núcleo puro. `ponto_calculo.py` calcula o dia sem banco (previsto, feito, tolerância,
  dia de evento, falta); `ponto_ops.py` bate, recusa e guarda a tentativa, e cuida do pedido de ajuste e das
  correções do RH; `jornada_ops`, `ausencia_ops`, `ferias_ops`, `cadastro_ops`; `apuracao.py` e `rh_leitura.py`
  leem uma consulta por tabela.
- Nove tabelas (`rh_jornadas`, `ponto_marcacoes`, `ponto_tentativas`, `ponto_pedidos_ajuste`, `rh_ausencias`,
  `rh_ausencia_anexos`, `rh_dias_sem_expediente`, `rh_ferias_lancamentos`, `evento_posicoes`), quatro colunas em
  `users` e quatro em `site_settings` (`docs/01` §2.10.3). `calendar_events` e `event_roles` só são lidas.
- 33 rotas: 10 da própria pessoa (`/api/ponto/*`) e 23 do RH (`/api/rh/*`) — `docs/01` §3.2 e §4.3.
- Telas `/ponto`, `/rh` (deixa de ser "em construção"), `/rh/pessoas/:id` e `/rh/configuracao`; o cartão do ponto
  no topo do Início e o atalho "Bater ponto" no ícone do app (`docs/02` §A.8).
- `/uploads/atestados` conferido por dono; `Permissions-Policy` do Flask com `geolocation=(self)`;
  `maps.coordenadas_do_endereco`; quatro `kind` de aviso; usuário com histórico de ponto não se exclui.

**Decisões de arquitetura.**
1. [Ponto fora do local é bloqueado; o ajuste passa só pelo RH](decisoes/2026-11-25-ponto-bloqueia-fora-do-local.md).
2. [A pessoa da equipe se liga à própria ficha de artista por `users.talent_id`](decisoes/2026-11-25-pessoa-da-equipe-ligada-a-ficha-de-artista.md).
3. [O gate do RH é uma função sobre o papel real, sem `permissions`](decisoes/2026-11-25-rh-por-funcao-e-papel-real.md).
4. [Férias em dias corridos, com saldo por lançamentos, e só o RH lança](decisoes/2026-11-25-ferias-em-dias-corridos-lancadas-pelo-rh.md) (provisória: o dono ainda vai definir a regra).

Mais três escolhas que outra sessão precisa conhecer, registradas em `docs/04` §6.1: o saldo e as pendências são
sempre calculados, nunca gravados; o dia da marcação é coluna (a saída depois da meia-noite pertence ao dia da
entrada); e o relógio do domínio é `app/rh/relogio.py`, para o verify poder trocar a hora.

**O que a revisão dos requisitos mudou antes do código** (`checklists/ponto.md`).
- O dia de evento vale também para a entrada no evento (manhã no evento, saída na sede): sem isso a manhã viraria
  saldo positivo, que é a hora extra que o dono não quer.
- Almoço não batido só desconta o intervalo de quem ficou mais de 4 horas. Com o corte em 6 horas, numa jornada de
  7 horas brutas quem chegasse 1h05 atrasado teria saldo melhor do que quem chegasse 50 minutos atrasado.
- O RH pode manter um dia sem batida como falta (FR-020a): sem isso a falta que ele já viu ficaria 60 dias na
  lista. Sem tabela nova: é uma ausência `tipo="falta"`, já `recusada`.

**Pegadinhas.**
- `User.query…with_for_update()` quebra no Postgres: `User.roles` vem por junção externa, e `FOR UPDATE` não se
  aplica ao lado nulo. A trava passou a ser só sobre `User.id` (`jornada_ops.travar_pessoa`). O verify achou.
- A classe `capitalize` do Tailwind transforma "novembro de 2026" em "Novembro De 2026". A inicial maiúscula é
  feita em `formatos.ts`.
- O Browser pane não entrega localização: a batida nele sempre cai em `sem_localizacao`. Serviu para conferir a
  tela da recusa e o pedido de ajuste; o caminho feliz foi provado pelo verify, não pela tela.
- A captura de tela do Browser pane em viewport emulado recorta a imagem; a ausência de rolagem lateral foi
  medida no DOM (`scrollWidth` igual a `clientWidth` em 390 px).
- A ordem das tarefas pedia o verify antes do núcleo (Princípio VIII). Nesta sessão o núcleo foi escrito antes e
  o verify logo depois, sobre a spec; a mutação (distância zero) foi a prova de que ele não passa à toa.

**Riscos que o código não resolve** (para o dono; os quatro primeiros ele leu e aceitou em 25/11).
- Horas em evento fora da conta de hora extra: é a regra da casa; para registrado em carteira a lei pode ler de
  outro jeito. As horas "em evento" ficam guardadas à parte.
- Não é um ponto eletrônico homologado (Portaria 671/2021) — dívida 251.
- A posição falsificada no aparelho passa: o navegador não a detecta.
- Localização e atestado são dados pessoais; sem prazo de guarda definido — dívida 253.
- Descontar falta das férias de quem é registrado: a CLT veda (art. 130, §1º). **Sem resposta do dono ainda** —
  dívida 252.
- O bloqueio transfere trabalho para o RH: mais pedidos de ajuste nas primeiras semanas.

**Acréscimo de 30/11/2026, ainda na branch** (pedido do dono depois de conversar com o sócio: "que a pessoa
visse um resumo dela da semana... quanto que ela tá devendo, para que ela consiga fazer esse ajuste durante a
semana"). O cartão "Esta semana" de `/ponto` virou `ResumoDaSemana`: a frase do saldo, cada dia de segunda a
domingo e a hora de saída que fecha a semana em dia. O atraso de hoje entra na conta antes da saída: o dia aberto
é projetado como se a pessoa saísse no horário, pelo mesmo `calcular_dia` (`ponto_calculo.projetar_hoje` e
`saida_para_zerar`, regra 9 do `data-model.md`; FR-016a). `GET /api/ponto/meu` ganhou `semana.dias`,
`hoje_projetado`, `saldo_projetado_min` e `saida_para_zerar`. Sem migration e sem rota nova. `verify_363` segue
31/31 (o cenário 8 cobre o exemplo do dono: segunda −10, terça −20, quarta no horário → sair às 17h30); cartão
aberto a 390 px. A semana vai de segunda a domingo e cada uma começa do zero: não existe banco de horas entre
semanas, e a sugestão de saída só aparece para débito de até 2 horas.

**Para publicar** (só quando o dono pedir, à noite, num deploy só: a migration e as rotas reiniciam o backend).
1. **Migration reencadeada em 30/11**: a 363 nasceu sobre `f360a1b2c3d4` e a `main` foi para `f364a1b2c3d4`
   (364, em produção desde 27/11); o `down_revision` passou para `f364a1b2c3d4` e o verify rodou de novo no
   espelho na head nova. Se 361, 362 ou 365 publicarem antes, reencadear outra vez.
2. Com a 359 na `main`: portar `docs/04` §6.1 para `docs/regras-de-negocio/rh.md` e acrescentar as quatro notas
   ao índice `docs/decisoes/README.md`.
3. Depois do deploy: sonda `GET /api/ponto/meu` (401 sem sessão prova o backend vivo); o dono define a sede em
   `/rh/configuracao`, cadastra a própria jornada e bate o primeiro ponto no celular. Só então liga a equipe,
   pessoa a pessoa. Nada acontece para ninguém antes disso: a feature nasce inerte.

### 366 — A ficha de figurino imprime inteira, seja qual for a margem   (366-ficha-figurino-margem-segura · 2026-11-30 · sem migration)

> **EM PRODUÇÃO desde 30/11/2026 ~15h31** (merge `2e1609ad`, de dia, a pedido do dono). `verify_366` 7/7 (Chrome headless + medida na imagem; não usa o banco).
> Nível 2. Detalhe: `specs/366-ficha-figurino-margem-segura/spec.md`.

**O pedido.** Foto do dono: na ficha impressa na Manto a coluna M (Montagem) sai cortada, inteira ou em
parte. Quem imprime não mexe no diálogo de impressão; a ficha tem de sair igual sem depender disso.

**Causa.** `figurino_print.html` deixava toda a margem no `@page` e zerava o padding da ficha no papel. O
`@page` só vale com "Margens: Padrão"; com "Nenhuma", ou com o driver deslocando a folha, a tabela encosta
na borda (o verify mede 0,0 mm no template antigo) e a primeira coluna, a M, some.

**O que mudou.** `@page { margin: 0 }`, e a margem virou padding da ficha (`12mm 16mm`), com largura 100% da
área útil. Tabela com `table-layout: fixed` e quebra no nome da peça; topo com `minmax(0, 1fr)`. Nada
passa da largura da folha.

**Pegadinha.** Margem de impressão no `@page` é sugestão, não garantia: o diálogo do navegador passa por
cima. Margem que precisa existir no papel tem de ser conteúdo (padding). Escala e driver não entram no
verify; a prova final é uma ficha impressa na Manto.

---
### 365 — Catálogo e licença na mesma tela, lista em páginas, lotes de verdade e fotos perdidas refeitas   (365-catalogo-e-licenca-juntos · 2026-11-27 · sem migration)

> **EM PRODUÇÃO desde 01/12/2026 ~03h02** (merge `2dce3339`, lote). Falta alguém clicar "Recuperar fotos" na visão
> Personagens. `verify_365` 13/13 no espelho `manto_364` (dump de produção de 26/11);
> typecheck das três SPAs limpo; tela aberta a 375 px (Cards, Licença, Personagens) e "Recuperar fotos"
> acionado de ponta a ponta no espelho (176 refeitas). Nível 1. Detalhe: `specs/365-catalogo-e-licenca-juntos/`.

**O pedido.** O dono, depois da gravação da 364: "Investigue [os 191 personagens antigos com foto quebrada] e
também preciso que integre e otimize a tela de gerenciamento de catálogo. Veja também a integração com a página
onde classificamos licenciados ou não. Faz sentido esse controle ser junto, não em menus separados."

**O que a investigação achou.** As 191 fotos (personagens criados de 5 a 21/08/2026) estavam no volume do Railway,
perdido em 28/08. A recuperação da época já listava 240 fotos de personagem "sem fonte externa"
(`recuperacao/PENDENCIAS_RECUPERACAO.txt`, fora do git); 49 foram reenviadas à mão desde então. Não há cópia em
lugar nenhum. Os 77 temas afetados têm galeria no ar (493 fotos), e a mesma leitura da 360 achou 176 dos 191
personagens na galeria do próprio tema (139 com confiança alta, 37 média; 41 com vizinho no recorte). Ficam sem
foto 15: nomes que não dizem qual figurino é de quem (Fadas Borboletas, Art e Patch, Bistekão e Cukão, Heitor e
Cícero, Colore e Splash) e três Ariel que não aparecem em nenhuma foto.

**O que mudou.**
- **Licença dentro do gerenciador.** `GET /api/admin/catalogo` traz `licenca_origem`, `liberado_anuncio` e a
  sugestão da rotina por produto, e filtra por `licenca`, `anuncio` e `sugestao`. O card mostra a licença e o menu
  dele marca a origem e libera ou tira do anúncio. Visão nova "Licença" no gerenciador (a lista de classificar em
  série e confirmar sugestões). O item de menu "Temas e licença" some para o Superadmin e `/marketing/temas` leva
  à visão; quem é só Marketing mantém o item e a mesma lista (`components/catalogo/LicencaDosTemas.tsx`).
- **Lista em páginas.** Com `pagina`, a lista devolve 60 produtos, o total e os totais do recorte inteiro
  (`resumo`: fichas e licença). Sem `pagina` devolve tudo, como antes (Árvore e Personagens).
- **Lotes.** `POST /api/admin/catalogo/lote`, `POST /api/admin/catalogo/personagens/lote` (SUPERADMIN) e
  `POST /api/marketing/temas-licenca/lote` (MARKETING, SUPERADMIN). Núcleo `app/admin/catalog_lote_ops.py`.
- **Fotos perdidas.** `app/admin/catalog_foto_ops.py` + `app/admin/dados/fotos_recuperadas.json` (176 recortes);
  `GET …/personagens/fotos-perdidas` e `POST …/personagens/recuperar-fotos` (SUPERADMIN); aviso com o botão
  "Recuperar fotos" na visão Personagens, que ganhou o filtro "sem foto" e passou a mostrar 80 linhas por vez.

**Decisões de arquitetura.**
1. **A licença continua com um dono só**: `comando_ops.marcar_licenca` (agora `_aplicar_licenca` + commit). O
   catálogo mostra e chama as rotas do marketing; não há segunda regra de quem libera o quê.
2. **O lote de licença é tudo ou nada**: um tema que recusa (liberar licenciado sem ser Superadmin) desfaz o lote.
3. **Paginação é opcional no contrato** (`pagina` presente ou não), porque Árvore e Personagens usam a lista como
   fonte de opções ("mover para", "usar em outro tema") e uma página esconderia o destino.
4. **A recuperação só toca personagem cuja foto atual não existe no disco.** Foto reenviada à mão nunca é trocada,
   e por isso repetir não faz nada. Sem leitura confiável, o endereço quebrado é limpo (personagem sem foto).
5. **Ninguém ganha nem perde permissão**: o gerenciador segue só do Superadmin; o Marketing segue com a lista de
   licença.

**Pegadinhas.**
- "Inativar selecionados" chamava o "trocar situação" produto a produto: um produto já inativo voltava a ficar
  ativo. O lote novo põe inativo.
- Num banco local sem a pasta de mídia, TODO personagem com foto conta como "foto perdida": o botão, ali, limpa
  tudo o que não tem leitura. O `verify_365` usa `somente_ids` por isso; em produção o disco tem os arquivos.
- `selectinload(CatalogItem.licenca_por)` e `images` em `listar_temas_licenca`: eram até duas consultas por tema.
- O texto do card dizia "4 personagemns" (plural montado por sufixo); corrigido em Cards e Árvore.

**Não rodou.** A recuperação em produção depende do deploy e de alguém acionar o botão. `verify_364` não roda no
espelho já gravado; `verify_360` não foi repetido (a 365 não toca a conferência).

### 364 — O conferido vira catálogo: a gravação da conferência de personagens   (364-gravar-conferido-no-catalogo · 2026-11-27 · migration `f364a1b2c3d4`)

> **EM PRODUÇÃO desde 27/11/2026 ~01h30** (merge `a3df9461`, de madrugada; ~50 s de 502 na troca). **Gravação
> rodada em produção às ~01h35, pela sessão do dono: 352 itens, 904 personagens criados, 25 fichas ligadas, nenhuma
> falha.** Dos personagens novos, cerca de 737 têm foto e 185 nasceram sem foto; 351 têm ficha. A fila ficou com 103
> itens conferidos sem o que gravar (70 avulsos sem ficha, 33 genéricos) e 1 sem leitura. Achado à parte: 191
> personagens ANTIGOS do catálogo (ids até 300) apontam para foto que não existe no disco (404), de antes da 364.
> `verify_364` 10/10 e `verify_360` 18/18 no espelho `manto_364` (dump de
> produção de 26/11 02h); typecheck das três SPAs limpo; gravação rodada pela tela no espelho (181 itens, 408
> personagens, 21 fichas). Nível 1. Detalhe: `specs/364-gravar-conferido-no-catalogo/`.

**O pedido.** A Maria Gabriella terminou a conferência (352 de 352, em 26/11) e deixou 35 observações. O dono:
"você vai reorganizar aquilo e montar o catálogo da forma como eu quero" e, às duas perguntas feitas antes do
plano, "Pode gravar direto, por favor. Entra sem ficha mesmo."

**O que mudou.**
- Núcleo `app/admin/catalog_gravacao_ops.py`: para cada item **conferido e ainda na fila**, cria um
  `CatalogCharacter` por personagem "criar" (tema e dupla) com o nome e a ficha decididos e a foto **recortada de
  verdade** da galeria (Pillow, arquivo novo em `catalog_photos/`), ou liga a ficha ao item (avulso com ficha).
  Avulso sem ficha e genérico só ficam marcados.
- Colunas `catalog_conferencias.gravado_em` e `catalog_conferencia_personagens.catalog_character_id` (SET NULL).
- Rotas `GET …/conferencia/gravacao` e `POST …/conferencia/gravar` (SUPERADMIN); bloco "Gravar no catálogo" na
  fila, que chama a gravação em lotes de 10 itens até acabar.
- `app/admin/dados/ajustes_conferencia.json`: 30 ajustes que saíram da leitura das observações da Gabriella
  (29 fotos apontadas por ela, mais "sem foto" na Spider-Gwen), aplicados antes do primeiro lote.

**Decisões de arquitetura.**
1. **A gravação só escreve em item que ainda passa na regra da fila** (sem elenco e sem ficha): nunca cria um
   segundo elenco nem troca ficha posta à mão.
2. **Idempotência por vínculo**, não por marca só: o personagem proposto guarda o `catalog_character_id` que gerou.
3. **Um item é uma transação** (savepoint) e tem commit próprio; falha num item entra na lista e os outros seguem.
4. **Foto ausente no disco vira personagem sem foto**, nunca lote perdido. O recorte lê o arquivo, então a gravação
   só roda dentro do backend.
5. **Sem ficha entra sem ficha** (decisão do dono): 553 dos 904 personagens nascem sem ficha de figurino.

**Pegadinhas.**
- `create_character` não serve aqui: recebe upload do Flask e faz commit por personagem. A gravação cria o model
  direto e reaproveita só `unique_character_slug`, `save_bytes` e `_rewrite_public_url`.
- O `verify_300` e qualquer recorte precisam das fotos em `instance/uploads/catalog_photos/` da worktree; o
  verify da 364 copia só as do tema de teste, de `C:\tmp\catalogo_personagens\fotos`.

**O que ficou de fora das observações.** "Sra." e "Sr. Nevado" (só aparecem em grupo colado: nascem sem foto) e
"Árvores de Natal (Pernas de Pau)": a leitura achou um figurino só de árvore, então o item segue avulso.

### 342b — Formulário com nota e sem nota: a cliente não escolhe a nota   (342b-formulario-com-e-sem-nota · 2026-11-27 · sem migration)

> **EM PRODUÇÃO desde 27/11/2026 ~00h29** (merge `59efebeb`).
> Nível 2, hotfix da 342, a pedido do dono ("já pode subir quando terminar"). Worktree `C:\tmp\mp342b`.
> `verify_342b.py` 6/6 no espelho `manto_342b` (dump de 26/11 02h); com o endpoint antigo, 4 dos 6 falham.
> Regressão: `verify_342` 19/19 e `verify_333` 15/15. Detalhe: `specs/342b-formulario-com-e-sem-nota/spec.md`.

**O pedido.** O dono (27/11): a caixa "Preciso de nota fiscal" da 342 gera confusão. Quem combinou sem nota
marca a caixa, preenche os dados e o valor muda. "A pessoa não escolhe se quer com nota ou sem. Ela só preenche
o que foi enviado para ela." Vale para o pré-contrato e para o corporativo.

**O que mudou.**
- Quatro links: `/f/pre-contrato/com-nota`, `/f/pre-contrato/sem-nota`, `/f/corporativo/com-nota`,
  `/f/corporativo/sem-nota` (o `server.js` já leva todo `/f/*` para `/catalogo/f/*`). Com nota, a caixa some e as
  perguntas da nota abrem obrigatórias; documento e e-mail acompanham o que a cliente digita acima. Sem nota, a
  seção "Nota fiscal" some.
- Servidor: `versao_nota` no envio; `formularios_ops.fixar_versao_da_nota` grava `precisa_nota` = `Sim`/`Não` pela
  versão, antes da validação. Por isso o link com nota exige documento e e-mail mesmo sem a caixa, e o sem nota
  descarta o que vier da nota. A mensagem do WhatsApp diz "Preciso de nota fiscal: Sim/Não".
- A tela Formulários mostra os dois links de cada cartão; "Enviar formulário" da conversa
  (`costura_ops.formularios_da_conversa`) devolve as quatro versões com a chave `versao`.

**Decisões (premissas, sem pergunta ao dono).**
1. **Versão no link, não formulário novo no banco**: as duas versões têm os mesmos campos, e um editor só por
   formulário evita que a estrutura das duas se desencontre. Sem migration.
2. **O link antigo continua com a caixa**: está impresso em bio e integrações, e mandá-lo para "sem nota" calaria
   quem precisa de nota. Ele só sai das telas de copiar.

**Pegadinha.** O `verify_333` (cenário 9) indexava os formulários por `tipo`; com duas versões por tipo a chave
passou a ser (`tipo`, `versao`).
### 362 — Coral terceirizado na calculadora de orçamentos   (362-coral-terceirizado · 2026-11-24 · sem migration)

> **EM PRODUÇÃO desde 01/12/2026 ~03h02** (merge `418b9902`, lote). `verify_362` 10/10 no espelho
> `manto_362` (dump de produção de 24/11 02h + `f360a1b2c3d4`); `verify_309` igual na `main` e na branch (18/19, a
> falha do cenário 1 é a mensagem que mudou depois do gabarito de 6356b80); typecheck das três SPAs limpo; telas
> abertas a 390×844. Nível 1. Detalhe: `specs/362-coral-terceirizado/`. Publicar mexe no backend (janela da noite).

**O pedido.** "Preciso que insira essa possibilidade na calculadora de orçamentos, por favor. Com o markup de 2,5" —
coral terceirizado (R$ 600 por cantor + R$ 3.500 de produtor e diretor, 8 a 14 cantores) e a técnica do Panda
(microfone R$ 100 e pedestal R$ 40 por cantor, 3 retornos de R$ 180), que é nossa ou da contratante.

**O que mudou.**
- Núcleo novo `app/orcamento/coral.py` (padrão, normalizar, validar, aplicar, textos). Bloco `coral` no
  `pricing_config` com default real em código (`settings.DEFAULTS["coral"]`; `_migrate` normaliza).
- `quote_ops.calculate_quote` lê `payload.coral` (`{cantores, tecnica: "manto"|"cliente"}`): preço = custo × markup
  do coral, igual nas quatro colunas, somado no mesmo ponto do produto de tabela (BV % e NF incidem; o markup da
  fórmula não). Coral sozinho: sem coordenador, valor único, modalidade "Apresentação de Coral". Fora do mínimo e
  máximo, ou coral desligado: 400 em `fields.coral`.
- `quote.coral` / `snapshot.coral`; linha na memória de cálculo, no elenco e no investimento da mensagem, e no PDF.
- `POST /api/orcamento/settings` aceita `coral` (validado por campo, `coral.<campo>`; chave ausente mantém o salvo).
- React: `CoralCard` na calculadora (cantores com − e +, técnica nossa ou da contratante, preço do servidor) e
  `CoralConfigCard` em Configurações de Preços.

**Decisão de arquitetura** ([nota](decisoes/2026-11-24-produtos-total-e-a-parte-fixa-do-orcamento.md)). `produtos_total`, no quote e
no snapshot, passa a significar a **parte fixa** do orçamento: produtos de tabela + coral. Quem o lê (régua de duração
do prefill e do evento em `calendar/orcamento_evento_ops.py` e `calendar/routes.py`, `quote_ops.preco_na_duracao`) já
o trata como "não escala com a duração", que é o que o coral precisa. Alternativa recusada: uma chave `coral_total`
separada, que obrigaria a mexer nas três leituras do calendário. Quem precisar do valor só dos produtos soma
`produtos[].preco_aplicado`.

**Pegadinhas.**
- O `manto_local` está atrás da `main` (sem a coluna `site_settings.meta_pixel_id` da 344): qualquer verify que
  sobe o app quebra nele. Use um espelho do dump noturno.
- Coral sozinho grava `coordenador_qty = 0`; o "Recalcular" reabre com 1 no contador (o servidor volta a zerar
  enquanto não houver personagem).
- A tabela da Equipe continua mostrando "Coordenador · obrigatório" com o coral sozinho, mas a conta não o cobra
  (dívida 266).

### 360 — Conferência de personagens do catálogo: a leitura das fotos é conferida dentro do sistema   (360-conferencia-de-personagens · 2026-11-24 · migration `f360a1b2c3d4`)

> **EM PRODUÇÃO desde 24/11/2026 ~16h42** (merge `096cd33e`, a pedido do dono: "Publicar agora", no meio do
> expediente; o backend ficou cerca de 45 s em 502 na troca). `verify_360` 18/18 no espelho `manto_360` (dump de
> produção de 24/11 02h, revisão `f353a1b2c3d4`); typecheck das três SPAs limpo; tela aberta a 390×844 e em tela
> larga. Nível 1. Detalhe: `specs/360-conferencia-de-personagens/`.

**O pedido.** "Lembra que estávamos fazendo uma organização do catálogo por personagens? Quero passar para a Gabi
fazer a verificação manual." e, depois: "Pode até ser dentro do sistema e salvando progresso. Precisa ser atual em
produção." A leitura assistida das fotos de 09/11 (343 itens) só existia numa página solta no computador do dono,
que não guardava o progresso e só deixava desmarcar.

**O que mudou.**
- Tabelas `catalog_conferencias` (uma por item lido) e `catalog_conferencia_personagens`. Guardam o que a leitura
  propôs (`*_lido`, `*_sugerida`) e o decidido ao lado. Toda FK tem `ON DELETE` (CASCADE do item; SET NULL de foto,
  ficha e usuário) e os relacionamentos existem só do lado novo.
- Núcleo `app/admin/catalog_conferencia_ops.py`; rotas em `app/api/admin_catalogo_conferencia_{read,write}.py`
  (9 rotas, SUPERADMIN).
- A leitura virou arquivo versionado, `app/admin/dados/leitura_personagens.json` (356 itens, 717 personagens: o
  piloto, os 26 lotes de 09/11 e os 13 itens novos, lidos em 24/11), montado por
  `specs/360-conferencia-de-personagens/montar_leitura.py`.
- Telas `/admin/catalogo/conferencia` (fila) e `/admin/catalogo/conferencia/:itemId` (um item), com entrada pelo
  botão "Conferir personagens" do catálogo.

**Decisões de arquitetura** (viram nota em `docs/decisoes/` quando a 359 estiver na `main`).
1. **A fila é uma consulta, não uma lista guardada** (`filtro_da_fila`): ativo, sem ficha própria, sem elenco e
   que não é a página própria de um personagem de outro tema. No espelho de 24/11 são 352 itens: os 343 lidos
   seguem pendentes, 13 são novos, e 4 dos lidos (543 Moana, 557 Rapunzel, 688 Soldadinhos Verde, 843 Senhor do
   Tempo) ficam de fora por já serem página própria.
2. **A leitura entra por carga explícita** (`POST …/conferencia/carregar`), não por migration: surpresa no dado
   não pode derrubar o `flask db upgrade` do start. Idempotente por `UNIQUE(catalog_item_id)` +
   `pg_advisory_xact_lock`; item que já tem conferência nunca é tocado.
3. **A conferência não toca o catálogo.** Nenhuma escrita em `catalog_items`, `catalog_characters`, fotos ou
   fichas; o verify compara as quatro tabelas antes e depois. Gravar o conferido é a feature seguinte (dívida 244).
4. **Conferido trava**: toda escrita relê a conferência com `FOR UPDATE` e devolve 409 `conferido` até
   `…/reabrir`. É também o sinal de "pode gravar" para a feature seguinte.

**Pegadinhas.**
- Duas chaves iguais entre irmãos (`key={item.id}` no conteúdo e no rodapé) faziam o React manter o item anterior
  na tela ao trocar de item, com o endereço já no novo. `tsc` não acusa; só apareceu com a tela aberta.
- Grid sem coluna explícita no celular (`grid gap-3 lg:grid-cols-2`) cria trilha `auto`, que cresce com o cartão e
  estoura os 390 px: `grid-cols-1` + `[&>*]:min-w-0`.
- `flex-1` num campo dentro de `flex-col` zera a base e vence o `h-11`: só `sm:flex-1`.
- Num flex em linha, a moldura do recorte estica até a altura do cartão, e o deslocamento (que é % da altura)
  aponta para o lugar errado: `self-start`.
- O disco de mídia da produção não existe na máquina de desenvolvimento: para ver os recortes, o Vite temporário
  serviu `/catalogo/midia` da pasta das fotos baixadas para a leitura.

**Depois do deploy.** Um clique em "Carregar leitura" na fila (Superadmin). Sem isso a tela abre com "A leitura das
fotos ainda não foi carregada." Feito em 24/11 ~16h44, pela sessão do dono: 356 itens e 717 personagens carregados;
a fila abriu com 352 itens a conferir e 1 item criado no dia, sem leitura (934 Soldados com Estandarte de Cortejo).

### 345c — Origem do tema por botão, não por lista   (345c-origem-por-botao · 2026-11-24 · sem migration)

> **EM PRODUÇÃO desde 24/11/2026 (tarde)**, a pedido do dono ("já fazer o push"): só frontend, troca sem queda.
> Nível 2, correção da 345. Detalhe: `specs/345c-origem-por-botao/spec.md`.

- **Motivo**: a Gabi começou a classificar os 476 temas; na lista eram dois toques por tema.
- **O que mudou**: em `/marketing/temas`, o `<select>` de origem de cada linha virou os botões Autoral e
  Licenciado (`MarketingTemasPage.tsx`). "Não classificado" só aparece em tema já marcado, para desfazer. A
  chamada e as regras do servidor são as mesmas.
- **Verificação**: `npm run typecheck` e a tela aberta em 375px contra o `manto_lote`.
- **Pegadinha**: o `manto_local` está em `d334b2c4e6f8`, atrás da `main` (falta `site_settings.meta_pixel_id`
  da 344), e o login local devolve 500. Para conferir tela, suba o backend contra um espelho em dia.

### 317c — Contrato não se liga por palavra de ocasião, e o vínculo fraco cede ao telefone   (317c-vinculo-por-tema · sem merge · sem migration)

> **EM PRODUÇÃO desde 23/11/2026 ~19h06** (lote com 355, 356, 357 e 317c). Nível 2, correção da 317/317b. `verify_317c.py` 11/11,
> `verify_317b.py` 12/12 e `verify_317.py` 36/36 no espelho `manto_317c` (dump de 19/11). Detalhe e a tabela da
> auditoria: `specs/317c-vinculo-por-tema/spec.md`.

**O pedido.** Em 23/11, refazendo o contrato do Natal Thermas, o evento aparecia "Assinado em 13/11" com o
contrato de outra cliente (`25122026 + (11) …3334 + Natal`, uma visita de Papai Noel). O dono: "óbvio que precisa
ser desligado. Já abra um branch para conferir se os contratos ligados atualmente estão condizentes e também
revisar a regra caso seja necessário" — e, vista a auditoria, "Sim, implementa".

**O que se descobriu.** O sinal 5 da 317b (única venda do dia com uma palavra do tema) ligou "Natal" ao
`(CORP) NATAL THERMAS`, e vínculo automático nunca era reavaliado: a visita certa ganhou o telefone depois e o
contrato ficou onde estava. A auditoria (`auditoria_vinculos.py`, só leitura, com as funções do próprio sistema):
226 contratos ligados, **206 por data + telefone**, 14 só pela palavra — 11 certos ("Arraiá com o Snoopy" ×
`SNOOPY + CHARLIE`) e **os 3 de "Natal" errados ou sem sustentação** (965 no Thermas; 944 e 934 na visita 1413,
com a 1488 tendo o telefone). Em 6 dos 11 certos a venda tem telefone conhecido **diferente** do contrato:
recusar por "telefone diferente" derrubaria vínculo certo, por isso a regra não foi por aí.

**O que mudou.** (1) `contratos_ops._PALAVRAS_VAZIAS` ganha as palavras de ocasião (natal, natalino/a, noel,
papai, mamãe, páscoa, halloween, carnaval, junina/o, réveillon, crianças): sem data + telefone, esses contratos
vão para "A conferir". (2) `sincronizar_ops._ceder_ao_telefone`, a cada passada, depois dos envelopes e antes
da varredura de anexos: o contrato de evento de hoje em diante, ligado **automaticamente** a uma venda que não
tem o dia e o telefone dele, passa para a única outra venda viva que tem (`_destino_pelo_telefone` →
`_passar_para`: o PDF automático sai de uma e fica pendente para a outra, histórico nas duas, origem continua
`auto`). Ligado, desligado ou descartado à mão não muda (FR-005 da 317); o vínculo de data + telefone também
não. A passada conta `movidos`, e o `clicksign-sincronizar` (simulação inclusive) mostra o número.

**Pegadinhas.** (1) **A reavaliação mexe em contrato real do espelho**: na primeira rodada do verify ela passou
o 965 e o 944 de venda dentro do `manto_317c`, e o dublê da ClickSign (que não conhece envelope real) derrubou
todas as passadas seguintes na varredura de anexos. O espelho foi restaurado, e `verify_317.py` — que o 317b e
o 317c importam — passou a trocar `sincronizar_ops._vinculos_a_reavaliar` por uma versão que só enxerga os
contratos do teste. (2) O `ruff check` de `app/cli.py` acusa um `error_count` sem uso na linha 325, anterior a
esta correção: não foi tocado. (3) Em produção, o 965 foi desligado à mão em 23/11 (está em "A conferir" como
`desligado`): a regra nova **não** o religa sozinha; o 944 passa sozinho para a 1488 na primeira passada depois
do deploy. (4) A simulação com `--desde` antes do merge mostra quantos vínculos vão passar de venda.
### 357 — Diretor criativo: o pedido de peça sai concreto   (357-diretor-criativo · 2026-11-19 · sem migration)

> **EM PRODUÇÃO desde 23/11/2026 ~19h06** (lote com 355, 356, 357 e 317c). Nível 2 (harness). Detalhe:
> `specs/357-diretor-criativo/spec.md`.

**O pedido.** "O pedido de peça para a campanha de festas para as meninas ficou muito genérico. Quero que tenha
um agente especializado em criar essas narrativas para que os pedidos sejam mais concretos" (dono, 19/11, sobre
os cards 68 e 69 abertos pela 1ª rodada de marketing em 17/11).

**O que mudou.**
- **Agente `.claude/agents/diretor-criativo.md`.** Escreve o pedido com a ideia em uma frase, o tema, o material
  e o roteiro (ou a cena), os textos prontos, a medida com variação A/B e o prazo, no JSON do `POST /pedidos`.
  O material sai da festa da agenda, da foto exata do catálogo ou do Drive. O agente só lê e a rotina grava.
- **`scripts/marketing/criativo_dados.py`.** Lê a produção só em leitura e traz os temas com situação e fotos, o
  que vende e as próximas festas, sem nome de cliente nem endereço.
- **Skill `marketing-auditor`, passo 11.** A rotina escolhe o quê e o agente escreve o pedido.
- **`scripts/marketing/drive_indice.py`** (23/11). O dono tem o acervo inteiro num Drive bem organizado, montado
  no disco pelo Google Drive para computador (`G:\My Drive`). O script indexa só as pastas de marketing (lista
  fechada): 45.753 fotos e vídeos em 66 s, sem baixar nada. O agente busca, abre a prévia e cita o arquivo exato.
  O Drive passa a ser o primeiro material (pronto e em resolução cheia); depois vêm a festa da agenda e o catálogo
  (800×1200).

**Decisões e pegadinhas.**
- O genérico de 17/11 tinha causa, além do texto: **nenhum tema está liberado para anúncio** (476 sem
  classificação). O agente não inventa saída para isso. Quando o tema não está liberado, o pedido nasce com
  "Depende de: liberar <tema> em Marketing › Temas" e sem `catalog_item_ids`.
- Quase toda festa vendida é de personagem licenciado. O anúncio vende "a Manto de verdade" com tema autoral, e
  a vendedora oferece qualquer tema na conversa.
- O casamento de personagem da festa com tema do catálogo é só pista. "Angel" casa com "Angel Drink", mas a Angel
  da festa era a do Stitch (Disney). Por isso o campo se chama `temas_parecidos_conferir`.
- O `location` das festas vem em formatos variados. O `criativo_dados` corta rua, número e CEP antes de o dado
  chegar ao card, que a equipe inteira vê.
### 356 — O cachê do elenco não some nem muda por fora do card do Casting   (356-cache-nao-se-perde · 2026-11-19 · sem migration)

> **EM PRODUÇÃO desde 23/11/2026 ~19h06** (lote com 355, 356, 357 e 317c). Nível 2, Agenda. Toca o
> backend: publicar junto de outro deploy, à noite. Detalhe: `specs/356-cache-nao-se-perde/spec.md`.

**O pedido.** O dono, em 19/11, sobre o evento 1516: o 850 que ele "já tinha posto" não estava lá, o log
"não mostra direito" e "não é a primeira vez".

**O que a investigação achou** (produção, só leitura):

* O log está certo: o 850 nunca chegou ao servidor antes de 19/11 10:56. A linha "Limite da vaga …
  autorizado em R$ 850,00" desse dia prova que o teto nunca tinha sido 850.
* Em 745 vagas desde outubro, o último cachê logado bate com o gravado.
* A causa provável é o card: cada um tem o próprio "Salvar", e trocar de aba apagava o que foi digitado.
* No caminho apareceram duas brechas sem vítima:
  1. O "Editar tudo" da Comercial gravava `null` no cachê de todo o elenco, porque ela não recebe o
     cachê na leitura. O verify no código antigo comprova.
  2. Quem via o cachê no formulário passava do teto sem deixar log.
* O "Atribuído em" do card era regravado a cada "Salvar".

**O que mudou.**

* **Formulário completo.**
  * `_reconcile_characters` só mexe no cachê com `pode_ver_cache` (a `show_casting` da leitura).
  * Quando muda, passa por `casting_ops.aplicar_cache_do_formulario`: limite e teto autorizado do card,
    mais a linha "Atualizou cachê … (formulário completo)" no log.
  * A tela esconde o campo de quem não vê o cachê e só manda `cache_value` do campo alterado.
* **Card do Casting.**
  * Rascunho no `localStorage` (`lib/rascunhoDoCasting.ts`), válido só contra o valor do servidor de
    quando a digitação começou.
  * Avisos "Alteração não salva" no card e na seção, e `beforeunload`.
  * O campo intocado acompanha o servidor.
* **"Atribuído em".** `assign_role` só regrava `assigned_at` quando a pessoa muda (ou a vaga tem pessoa
  sem data). Isso também conserta o prazo de avaliação do portal (085), que contava desta data.

**Pegadinhas.**

* (1) A `show_casting` segue o "Ver como". O Superadmin vendo como Comercial também devolve `null`, e
  por isso a regra usa a flag, não o papel real (cenário 3).
* (2) Vazio não é "zerar". O bundle antigo em cache manda `cache_value` sempre: `null` de quem não vê, e
  o valor gravado de quem vê. O servidor ignora `null` e o valor igual, então o bundle velho fica
  protegido sem depender da tela nova.
* (3) O `BrowserRouter` não aceita `useBlocker`, então a saída dentro do app não pergunta. O rascunho
  guardado é o que impede a perda (dívida 241).
* (4) O Postgres local estava parado (de novo). O verify rodou num cluster temporário do scratchpad,
  porta 5435, com o dump de 19/11 02h. Esse dump já tinha a 352 e a 353, em produção desde 17/11.
* (5) Achado de passagem: todo "Salvar" do card põe a vaga em "A pagar" (dívida 238).
### 355 — A luminária anuncia o Papai Noel até 06/12   (355-luminaria-anuncia-papai-noel · 2026-11-19 · sem migration)

> **EM PRODUÇÃO desde 23/11/2026 ~19h06** (lote com 355, 356, 357 e 317c). Nível 2: página pública da tag NFC (255/297) apontando para a loja (205/344),
> sem endpoint novo. Detalhe: `specs/355-luminaria-anuncia-papai-noel/spec.md`.

**O pedido.** O dono, em 19/11, com a campanha "Alô Papai Noel" no ar: "coloque uma propaganda do
alo.manto em todas as luminárias até o dia 6/12". Quem encosta o celular na luminária é cliente que já
comprou, quase sempre com criança em casa: o público da chamada com o Papai Noel.

**O que mudou.**
- Frontend (público): `components/nfc/AnuncioPapaiNoel.tsx` no fim do menu de `NfcPage` (depois dos
  destinos de sempre; a mensagem especial segue o primeiro botão). Lê `GET /api/virtuais/vitrine`
  (`useVitrineVirtual(enabled)`), só aparece com `papai-noel` publicada e `tem_horario` ou
  `tem_gravado`; texto e "a partir de" acompanham o formato com vaga. Some depois de 06/12 pela data
  de **São Paulo** (`Intl` com `America/Sao_Paulo`), e a consulta à vitrine desliga junto.
- Backend: `luminaria` ("Luminária") em `VIRTUAL_ORIGENS_ROTULOS` (`app/constants.py`). A visita e a
  reserva que vêm do cartão contam numa linha própria do funil e o card ganha o link do canal.

**Pegadinhas.** (1) O link é `/catalogo/v/papai-noel` só no build de produção: em dev o app público
não tem o prefixo (`CATALOGO_BASENAME` do `App.tsx`), e o link fixo com `/catalogo` caía numa rota
vazia — o destino segue a mesma regra. (2) O link é relativo de propósito: o endereço do `alo.` faria
um 302 a mais e, rodando local, levaria a visita de teste para a produção. (3) O gancho `campaign` do
payload da tag (255, "hoje sempre null") ficou intocado: é do sistema de campanhas por tag, não de um
anúncio com data para acabar. (4) Painel do navegador oculto congela o Framer Motion na opacidade 0:
o print da tela sai vazio com a página certa (conferir por `get_page_text`/medidas, ou mostrar o
painel). (5) Postgres local parado de novo: banco descartável na porta 5435 com o dump de 19/11 02h.
### 359 — `docs/` como vault do Obsidian, decisões em notas e as proteções do git   (359-docs-vault-obsidian · 2026-11-23 · sem migration)

> **EM PRODUÇÃO desde 01/12/2026 ~03h02** (merge `361ff3af`, lote; `verify_359.py` 13/13). Nível 2, docs/harness. Publicar **reinicia o
> backend**: `CLAUDE.md`, `DEVELOPMENT.md`, `.gitignore` e `scripts/` não estão no `buildFilter`.
> Vai no lote da noite. Detalhe: `specs/359-docs-vault-obsidian/spec.md`. Decisão:
> [`docs/decisoes/2026-11-23-docs-como-vault-obsidian.md`](decisoes/2026-11-23-docs-como-vault-obsidian.md).

**O pedido.** O dono abriu `docs/` como vault do Obsidian e pediu: `00-inicio.md`,
`regras-de-negocio/`, `decisoes/` (uma nota por decisão), `specs/` e `templates/`; links Markdown
relativos; uma seção no `CLAUDE.md` (ler regra e spec antes de implementar; decisão de arquitetura
vira nota); e "o que precisamos proteger no git". Aprovou o plano com "Executa o plano".

**O que mudou.**
- **Regras de negócio.** As seções §1–§6 do 04 viraram seis notas em `docs/regras-de-negocio/`,
  movidas por script e conferidas linha a linha. O 04 ficou com a arquitetura e com o endereço de
  cada seção, na mesma numeração.
- **Decisões.** 13 notas em `docs/decisoes/`: 12 extraídas por dois agentes de leitura (Render,
  disco, env com default, API + SPAs, `*_ops`, migration à mão, `@manto/money`, esteira em dois
  níveis, verify, Google/303, CRM próprio, caixa de avisos) e a desta reorganização. Entraram ali
  também PARADA e CONTINGENCIA.
- **Specs.** Os quatro `PLANO_*` foram para `docs/specs/`, ao lado de um índice gerado por
  `scripts/indice_specs.py`. As 282 pastas de specs não saem da raiz.
- **Conteúdo comercial.** `planos.md` e `EspecificacoesEducamanto.md` foram para
  `regras-de-negocio/`.
- **Citações.** 186 caminhos `docs/<arquivo>` trocados em arquivo vivo.
- **Normas.** `CLAUDE.md` §0.1 e §6, `docs/00` §3, §8 e §10, constituição 3.3.0 (Princípio VII e
  o portão de docs) e `.specify/templates/` (spec, tasks e checklist).
- **Git.**
  - `.gitignore` passa a cobrir `.env.*` (menos o exemplo), `*.pfx`/`*.p12`/`*.pem`/`*.key` (o
    A1 da 329) e `.marketing-agent-token*`. De `docs/.obsidian/` só versionam `app.json`,
    `core-plugins.json` e `templates.json`.
  - `scripts/hooks/pre-commit` com `checar_segredos.py`, instalado em `.git/hooks/`.
  - `deny` de leitura do Claude para `.env`, tokens e `.railway-db-url*`.
  - `docs/backlog/` (22 arquivos, as respostas do dono no `DUVIDAS.md`) passou a ser versionado.

**Pegadinhas.**
1. Mover os 00–05 quebraria 1.361 citações em 314 arquivos sem erro nenhum. Por isso ficaram onde
   estão, e o `scripts/novidades.py` lê o 03 por caminho.
2. O comentário do `render.yaml` ficou com o caminho velho de propósito (dívida 267): mexer nele
   faz o Render processar o blueprint.
3. As branches 329 (§2) e 356 (§1) acrescentam texto ao 04. Quem entrar depois da 359 leva o
   trecho para a nota do domínio.
4. O agente achou o `docs/00` §6 item 6 desatualizado desde a 339 (dívida 268).
5. O Obsidian não abre link para fora do vault, então as specs numeradas abrem no editor.

### 341c — Horário indisponível à mão, que continua aparecendo na loja   (341c-horario-indisponivel · 2026-11-19 · sem migration)

> **EM PRODUÇÃO desde 19/11/2026 ~11h58** (merge `556ab3ad`, push de dia a pedido do dono; sem
> migration). Nível 2, ajuste da loja. Detalhe: `specs/341c-horario-indisponivel/spec.md`.

**O pedido.** O dono, em 19/11, com o Papai Noel sendo divulgado: um botão ao lado do excluir para
deixar o horário indisponível — pessoas reservando no boca a boca —, e "é importante o horário não
sumir, e sim mostrar como indisponível". Na mesma mensagem, 7 horários livres tinham sido removidos sem
querer às 13h45 (AuditLog); voltaram no mesmo dia por `gerar_slots` (20 horários, 14h00–18h45).
Antes disso ele tinha cogitado mostrar horários livres como reservados; foi avisado de que é
publicidade enganosa (CDC, art. 37) — esta é a versão honesta.

**O que mudou.** Status `indisponivel` (`marcar_indisponivel`, só `livre` ↔ `indisponivel`, linha
travada); `PATCH /api/virtuais/horarios/<id>`; `GET …/horarios` ganha `indisponiveis: [{start_at}]`
(vendido, em pagamento ou marcado à mão), e a loja mostra riscados; `decidir_pagamento` trata
`indisponivel` como horário tomado; remover aceita o indisponível e a tela pede confirmação.

**Pegadinhas.** (1) Sem a regra no `decidir_pagamento`, o pagamento atrasado de quem abandonou o
horário **vendia por cima** do bloqueio (o horário não tem pedido dono) — o cenário 10 do verify pegou
isso no código antigo (`pago`, evento criado). (2) O Postgres local estava parado e ligar o serviço
pede administrador: o verify rodou num Postgres temporário em `pgtemp` (scratchpad), porta 5433, com o
dump de 19/11. (3) `slots` da API pública ficou só com os livres: a página antiga em cache não passa a
oferecer horário riscado como escolhível.

### 353 — Gasto extra parcelado: um gasto, várias datas de pagamento   (353-gasto-extra-parcelado · 2026-11-17 · migration `f353a1b2c3d4`)

> **EM PRODUÇÃO desde 17/11/2026 ~22h52** (lote com 256b, 347, 352 e 353). Nasceu sobre a `352-fornecedores-gastos-extras` (as duas mexem na
> mesma tela e subiram juntas). Nível 1. Detalhe: `specs/353-gasto-extra-parcelado/`.

**O pedido.** "Vou colocar um gasto para o Adão, só que esse gasto ele pode ser parcelado. Então, uma parte tem que
pagar no dia 20, outra parte no dia 30. Seria interessante eu já poder cadastrar num único gasto extra. [...] E o
comprovante não precisa ser para cada um deles não, pode ser para o gasto extra como um todo." Decisões do dono
(17/11): a DRE fica inteira no mês da "Data do gasto"; o total é a soma das parcelas; parcela paga trava.

**O que mudou.**
- Tabela `gasto_parcelas` (data, valor > 0, situação própria; CASCADE com o gasto; `UNIQUE(gasto, numero)`). Núcleo
  `app/gastos/parcela_ops.py`.
- `POST/PATCH /api/gastos` aceitam `parcelas` (ausente = intocadas; `[]` = volta a um pagamento; lista = substitui).
  `amount` = soma; `payment_status` do gasto derivado das parcelas.
- Planilha de Pagamentos: o parcelado sai do item `expense` e entra como itens `expense_parcela` (id = parcela), na data
  de cada uma, no mês e nos atrasados (331). Set-status com ramo próprio antes do `else` (que cai no cachê de mesmo
  id) e `parcela_ids` no lote.
- Tela: "Pagar em parcelas" no formulário (valor somente leitura com a soma; parcela paga desligada), bloco de parcelas
  na lista, tipo novo na Planilha (selecionável).
- Não parcelam: sem desembolso, devolução, multa, "já pago no cadastro" e o reembolso do auditor de marketing — os três
  últimos módulos reescrevem o valor do gasto e quebrariam a soma.

**Verificação.**
- `verify_353.py` 11/11 no `manto_352` (dump de 17/11 + f352 + f353), primeiro rodado falhando (1/11, só a limpeza).
  Mutação (trava da parcela paga e filtro do parcelado desligados) derruba os cenários 3, 7 e 9.
- Regressão: `verify_352` 11/11; `verify_331` 8/10 — os mesmos 2 falham com o código da `main` no mesmo banco (o
  dump não tem cachê de mês anterior em aberto): é dado, não a 353.
- `npm run typecheck` limpo; `ruff check` limpo nos tocados (o I001 de `app/financeiro/routes.py` já existia).
- Telas: formulário em 375 px como Figurino (duas parcelas, total R$ 1.200,00, gasto criado pela tela); lista com as
  parcelas; Planilha em desktop como Financeiro ("Parcela 1 de 2" marcada Paga pelo seletor; o gasto segue "A pagar");
  edição com a parcela paga travada.

**Pegadinhas.**
1. Tipo desconhecido no set-status da Planilha cai no `EventRole` de mesmo id: o tipo novo precisa do ramo antes do
   `else`. O lote é um array de inteiros por tipo (o React faz `Number(id)`); id composto em texto viraria NaN e sumiria
   em silêncio.
2. Renumerar parcelas troca `numero` de linhas existentes: duas passadas (negativos + flush) por causa do `UNIQUE`.
3. A página Jinja de pagamentos tem cópia própria do filtro e mostraria o parcelado inteiro; não é servida em produção.
4. Na publicação: `f353a1b2c3d4` vem depois de `f352a1b2c3d4`; o reencadeamento com a migration da 348 (ver a 352) passa
   a ser na `f352`.

### 352 — Fornecedores cadastrados nos gastos extras   (352-fornecedores-gastos-extras · 2026-11-17 · migration `f352a1b2c3d4`)

> **EM PRODUÇÃO desde 17/11/2026 ~22h52** (lote com 256b, 347, 352 e 353). Migration reencadeada sobre
> `a351b0c1d2e3` no lote. Nível 1. Detalhe: `specs/352-fornecedores-gastos-extras/` (spec,
> plan, research, data-model, contrato, tasks, `verify_352.py`).

**O pedido.** "Quando vou fazer 1 gasto extra, já tem meio que um banco de fornecedores que sempre faço. Seria legal se
tivesse um auto preenchimento com um banco de fornecedores cadastráveis." Em produção (17/11) eram 83 gastos a
fornecedor com 65 grafias: "ADAO", "ADÃO", "ADÃO LIMA da SILVA"; "Thunder Print 3D" e "THUNDER PRINT"; "Will", "Will
Coordenador" e "William Castro". O dono decidiu: qualquer pessoa cadastra pelo próprio gasto, só Financeiro e
Superadmin arrumam; o cadastro nasce do histórico ("o que estiver parecido você julga e já junta e arruma"); escolher
preenche nome, PIX e categoria.

**O que mudou.**
- Tabela `fornecedores` (`nome_normalizado` único: sem acento, minúsculas, pontuação vira espaço) e
  `special_expenses.fornecedor_id` (SET NULL). Núcleo `app/gastos/fornecedor_ops.py`.
- O gasto a fornecedor liga pelo id escolhido, senão pelo nome normalizado, senão cadastra (SAVEPOINT; a corrida cai no
  `UNIQUE` e liga ao que o outro criou). Ligar completa PIX e categoria vazios do cadastro, nunca substitui. O gasto
  passa a ter o nome como está no cadastro; o PIX fica o digitado (é para ele que a Planilha de Pagamentos paga).
- A multa de cancelamento (306) é desembolso "fornecedor", mas paga o artista: nunca liga nem cadastra. A devolução
  (`cliente`) também fica de fora.
- Campo do gasto: `Combobox` em texto livre (`FornecedorCampo`), lista dos ativos filtrada no navegador; avisos
  "Fornecedor novo: ficará salvo…" e "Já cadastrado: o gasto será salvo como …".
- Tela `/gastos/fornecedores` (Financeiro/Superadmin): busca, arquivados, totais (gastos, aprovado, último), alterar
  (renomear reescreve o nome dos gastos ligados, nunca o PIX), arquivar/reativar, juntar (trava por id, apaga a origem).
- Migration: união de grupos (mesma chave PIX normalizada OU mesmo nome normalizado), com uma tabela de 20 nomes
  arrumados decidida sobre os dados de 17/11 (só nomes; PIX e documento fora do repositório). Resultado no dump de 17/11:
  **41 fornecedores**, os 83 gastos ligados, nenhuma chave PIX de gasto alterada.

**Verificação.**
- `verify_352.py` 11/11 no `manto_352` (dump de produção de 17/11). Antes do núcleo, 2/11 (importação e limpeza) e os
  outros falhando pelo motivo certo. Mutação (completar e renomear desligados) derruba os cenários 4, 6 e 7.
- Ensaio da migration no dump fresco com `flask db upgrade && python seed.py`.
- `npm run typecheck` limpo; `ruff check` limpo nos tocados (os E402 de `models.py` já existiam).
- Telas abertas: gasto em 375 px como Figurino (sugestão, preenchimento, os dois avisos), Fornecedores em 375 px e em
  desktop claro como Financeiro (juntar com o texto do efeito, nome repetido no campo), edição de gasto antigo já ligado.

**Pegadinhas.**
1. O `Modal` do app interno fechava no Escape que o `Combobox` usa para fechar a lista, e o formulário inteiro sumia com
   o que foi digitado. Agora ignora Escape já tratado (`defaultPrevented`). Nenhum `Modal` tinha `Combobox` antes.
2. O alocador de número deu 348, que já era de outra sessão (branches 348–351 em `.claude/worktrees/`, banco
   `manto_348`). Renumerada para 352 sem tocar em nada delas. O verify roda no `manto_352`, porque o `manto_local` é
   compartilhado e para em 30/09.
3. **Na publicação**: a migration da 348 (`a348c0d1e2f3`) também nasce sobre `d334b2c4e6f8`. A segunda a entrar na
   `main` reencadeia `down_revision` (head único).
4. O downgrade derruba tabela e coluna, mas as grafias antigas reescritas nos gastos não voltam (só nos dumps noturnos).
### 347 — Tocar no endereço do evento e escolher o app de mapas   (347-endereco-abre-no-mapa · 2026-11-17 · sem migration)

> **EM PRODUÇÃO desde 17/11/2026 ~22h52** (lote com 256b, 347, 352 e 353). Nível 1 (toca dois domínios: Agenda e Portal do
> Artista). Detalhe: `specs/347-endereco-abre-no-mapa/` (spec, plan, research, data-model, contrato,
> quickstart, checklists, tasks, `verify_347.py`). Só `frontend/` muda: o deploy é só do `manto-frontend`,
> sem queda.

**O pedido.** "O endereço deve ser clicável e aparecer com qual app você quer abrir aquele endereço: Google
Maps, Apple Mapas, Waze. […] Tanto na página do app quanto do portal." O endereço era texto puro. No celular
com o sistema na Tela de Início, abrir no mapa exigia selecionar, copiar, trocar de app e colar.

**O que mudou.**
- `@manto/ui` ganha `linksDeMapa(endereco)`, função pura em `lib/mapas.ts`, e `EnderecoNoMapa`, que é o
  gatilho com ícone de local mais o `Dialog` "Abrir endereço" com as três opções de 44px.
- Os links são **universais HTTPS**, nunca esquema próprio: com o app instalado, o celular entrega o link ao
  app; sem o app, abre o site. Eles **mostram o local**, não a rota, porque um texto como "Buffet Encantado"
  iria direto ao primeiro resultado sem a pessoa ver o pino.
- Os links abrem com `target="_blank"` de propósito. É o contrário do arquivo do sistema (`docs/00` §5): aqui
  o objetivo é sair para outro app, como o link do WhatsApp já faz.
- **App interno**: cabeçalho (o ícone substitui o "•") e "Local" de *Dados do evento*.
- **Portal**: o endereço sai do fim da linha da data para uma linha própria depois do "hoje"/"em 3 dias", em
  Próximos eventos e Convites.

**Verificação.**
- `verify_347.py` 7/7 no `manto_347` (dump de 17/11 02h). Antes do núcleo: 2/7, com `mapas.ts` ausente e a
  peça sem export.
- O verify transpila `mapas.ts` com o `esbuild` do `frontend/node_modules` e confere as URLs exatas:
  acento; "&", "#" e "/" codificados; pontas aparadas; vazio dá nenhuma opção.
- O cenário "deve falhar" reprova um montador sem `encodeURIComponent`.
- Também confere a peça nas quatro telas e, lendo o banco, que o detalhe do evento e a agenda do portal
  entregam `location`.
- Typecheck das três SPAs limpo.
- Telas abertas:
  - app interno em 390px (tema escuro) e tela larga (tema claro);
  - escolha com os três `href`/`target` conferidos;
  - toque no Waze fecha a escolha e a página fica no evento;
  - evento sem endereço sem nada tocável;
  - portal a 320/375/430px sem rolagem lateral e todo alvo ≥ 44px.

**Pegadinhas.**
1. O `manto_local` está com `alembic_version` = `d334b2c4e6f8` (head), mas **sem** a coluna
   `site_settings.meta_pixel_id` da 344. As migrations do CRM rodaram nele antes de serem reencadeadas sobre a
   344, então a `e344a1b2c3d4` nunca rodou ali. Todo endpoint que lê `SiteSetting` quebra contra ele. Por isso
   o banco desta feature foi o `manto_347`.
2. No Browser pane oculto, a animação de saída do `Dialog` congela: o `data-state` vai a `closed`, mas o nó
   não desmonta e o foco não volta ao gatilho. A volta do foco ao endereço (FR-011) é o que o Radix faz ao
   desmontar; ela **não foi vista** no pane e fica para conferir num celular ou navegador visível.
3. O endereço vindo do formulário do WhatsApp chega como está (ex.: "Rua X *Número:* 300 *Complemento:* …").
   A busca no app de mapas recebe esse texto inteiro; limpar o endereço gravado ficou fora de escopo.
### 256b — O relatório da rotina de marketing não saía   (256b-relatorio-de-marketing · 2026-11-17 · sem migration)

> **EM PRODUÇÃO desde 17/11/2026 ~22h52** (lote com 256b, 347, 352 e 353). Nível 2. Detalhe:
> `specs/256b-relatorio-de-marketing/spec.md`.

**O pedido.** Na 1ª rodada de marketing em produção (17/11, logo depois do lote das 19h), a ingestão, os
anúncios, as licenças e os pedidos de criativo gravaram, mas o `POST /report` respondeu 500 e o e-mail não saiu.

**O que mudou.** `send_audit_report_email` (`app/email_service.py`) ganha o parâmetro `preheader`, com o texto do
auditor financeiro como padrão; o endpoint do marketing já o mandava.

**Pegadinha.** O defeito nasceu na 256 (21/08): o `report.py --send` do plano B chama o mesmo endpoint, e nenhum
verify da 256 chamava o `/report`. O `verify_256b.py` cobre o envio com o `_send` dublado (7/7; na `main` quebra no
cenário 1).
### 354 — Política de privacidade do atendimento (`/privacidade`)   (354-politica-de-privacidade · 2026-11-17 · sem migration)

> **EM PRODUÇÃO desde 17/11/2026 ~21h05** (só frontend, sem queda). Nível 2. Detalhe: `specs/354-politica-de-privacidade/spec.md`.

**O pedido.** Ligando o CRM no número de teste (17/11, ~20h40: app Meta "Manto Plataforma", 7 variáveis no
`manto-backend`, webhook verificado e `messages` assinado), a Meta avisou que app **não publicado só recebe o
teste do painel** — nem a mensagem do próprio dono chega. Publicar exige a URL da política de privacidade, e só
existia o aviso da loja (344). O dono: "pode criar a página geral".

**O que mudou.** `PrivacidadePage` em `/privacidade`, superfície de raiz da vitrine como `/cadastro` e `/nfc`
(`isRootSurface` em `apps/public/src/App.tsx` + `PRIVACIDADE_PREFIX` em `frontend/server.js`). O texto descreve o que
o sistema faz hoje: conversa, mídias, anúncio de origem, notas da equipe e a ficha; quem vê (Comercial e
Superadmin); Meta, Render (EUA), Google, ClickSign e o meio de pagamento; sem prazo automático de exclusão; o
apagado no Instagram some do sistema; direitos pelo WhatsApp; link para o aviso da loja.

**Pegadinhas.**
- No host da loja (`alo.mantoproducoes.com.br`), `/privacidade` **continua** indo para o aviso da loja: o bloco
  novo do `server.js` pula os `ALO_HOSTS`, que redirecionam tudo para `/catalogo/v/...`.
- `app.mantoproducoes.com.br/v/privacidade` respondia 200 antes, mas era o fallback do ERP, não o aviso da loja (o
  endereço certo é `/catalogo/v/privacidade`). Sonda de status não prova página.
- A URL fica gravada no cadastro do app na Meta: renomear despublica o CRM sem sintoma no código.
- Exclusão a pedido é manual (sem botão): dívida 236.

### 190b — "Data da venda" um dia antes no detalhe do evento   (lote-1711 · 2026-11-17 · sem migration)

> **EM PRODUÇÃO desde 17/11/2026 ~19h05 (deploy em lote)**. Nível 2, no lote com a 345b e as 348–351. Detalhe: `specs/190b-data-da-venda-um-dia-antes/spec.md`.

**O pedido.** A 348 achou, conferindo a aba Comercial, a venda de 17/11 mostrada como 16/11. O dono pôs a
correção no lote ("pode publicar 19h").

**O que mudou.** `formatDay` (`components/EventDetail/parts.tsx`) formata a data pura (`AAAA-MM-DD`) pelo texto;
data com hora segue pelo `Date`. Corrige também a data de emissão da nota e a data do gasto vinculado, que usam a
mesma função.

**Pegadinha.** É a armadilha 1 do `docs/00` §6 de novo: `formatarDataGasto` e `dataCurta` já faziam o certo, e o
`formatDay` da 190 (julho) nunca foi revisto. Conferido com `node` no fuso de São Paulo: antes "16/11/2026", agora
"17/11/2026"; data com hora igual ao que era.

### 351 — Painel atribuído: quanto custa a venda que o anúncio trouxe   (351-painel-atribuido · 2026-11-17 · migration `a351b0c1d2e3`)

> **EM PRODUÇÃO desde 17/11/2026 ~19h05 (deploy em lote)** (feita na branch `351-painel-atribuido`, worktree `.claude/worktrees/351-painel-atribuido-c643bc`,
> saída de `20bf93c0`). Nível 1. Detalhe: `specs/351-painel-atribuido/` (spec, plan, research, data-model, contrato,
> checklists, tasks, `verify_351.py`). Feita ao mesmo tempo que a 348 (origem completa), a 349 e a 350; as quatro
> migrations descem de `d334b2c4e6f8` e são reencadeadas no lote de merge.

**O pedido.** A pesquisa "Máquina de vendas Manto" (17/11, Artifact privado) concluiu "medir primeiro, escalar depois"
e dividiu o trabalho em quatro features. Esta é a do painel (§8.1 da pesquisa): o custo por venda da 345 é o gasto da
frente dividido por **todas** as vendas da frente (`comando_ops.py:353`), então a festa de indicação "barateia" o
anúncio e a regra da casa (custo de marketing até 25% da margem mediana) não tinha número para ser aplicada.

**O que mudou.**
- **Venda atribuída numa função só** (`app/marketing/atribuicao_ops.atribuir_vendas`): contato pago = conversa do
  anúncio (CRM), anúncio de origem/recente na ficha ou origem paga da ficha (`utm_source` Meta/Google; vale a entrada na
  base). Regra: evento criado depois do contato, venda até 45 dias depois dele, de 01/06/2026 em diante; vale o último
  contato. A venda vai para a frente da **campanha** do contato. Por frente: atribuído e **com desconto de 50%**
  (premissa escrita na tela; é o que vai contra o teto), ao lado do misto, que fica.
- **Funil com custo**: o funil da 335 divide também por frente, anúncio, peça e conceito (sem dinheiro no domínio das
  conversas); o custo de cada grupo é somado no marketing (`GET /api/marketing/atribuicao`), com a lista das vendas
  atribuídas (valor só para o Superadmin).
- **Card**: campo `conceito`; resultado real (conversas do CRM, orçamentos, vendas atribuídas, faturamento); "no ar"
  pelo gasto nos três últimos dias com leitura. Card de anúncio em Agendado/Publicado sem anúncio continua na fila da
  rotina.
- **Metas e calendário**: `marketing_frentes` ganha meta de vendas e verba do mês; `marketing_calendario` (frente ×
  mês) com meta, verba e foco (60 linhas com o foco da pesquisa); o card mostra o mês corrente; a rotina lê tudo no
  contexto da semana.
- **Proposta**: valor em número (lido do texto quando é verba ou tem "R$"), frente, teto, verba e impacto no mês; soma
  do aprovado no mês; aviso no sino (`marketing.proposta`) para cada Superadmin.
- **Diário com teste**: alvo, métrica, dia da mudança, janela e controle; o servidor calcula antes, depois, variação,
  efeito líquido e congela a linha de base; a execução da proposta já cria o teste.
- **390 px**: campanhas, posts e semanas do Desempenho em cartões; Temas com 50 por página (página no endereço); Kanban
  com filtros por frente, tipo e "Minhas peças" (na tela, para não quebrar o mover otimista).
- **Custo por cliente novo** só com os clientes novos que vieram de anúncio.

**Verificação.**
- `verify_351.py`: **83/83** checagens (28 cenários) no espelho `manto_351` (dump de 17/11 02h + `a351b0c1d2e3`).
  Antes do núcleo: 9 OK, 30 FALHA, 10 BLOQUEADO pelo motivo certo. Os cenários 15 (Marketing salva calendário/meta) e
  26 (Comercial pede a atribuição) recusam com 403.
- `verify_345.py`: 64/64 no mesmo espelho (a limpeza dele passou a apagar o aviso da proposta).
- Migration com ida e volta; `ruff check` limpo nos arquivos tocados; `npm run typecheck` limpo nas três SPAs.
- Telas abertas no Browser pane (backend 5351 e Vite 6351 da worktree, dados `Demo351`), em 390 × 844 e em tela larga:
  Desempenho (sem rolagem lateral), calendário e metas (salvar), Decisões (proposta e diário com teste), Temas
  (página 2 pelo endereço), Painel com filtros e o card com conceito, "no ar" e o resultado real, Funil do Comercial.

**Pegadinhas.**
1. A ficha que a 334 ligou a um anúncio também ganhou `utm_source=meta`: contada como origem paga, ela virava um
   contato "mais novo" sem anúncio e a peça perdia a venda. A origem só conta na ficha **sem** anúncio de origem.
2. O funil das conversas não tem dinheiro (invariante 39); o custo vem de fora dele, pela chave do grupo.
3. O filtro do Kanban roda na tela: a mutação otimista de mover card escreve na chave exata da lista.
4. Heredoc do Bash com aspas triplas não roda no Windows desta máquina; os scripts de edição foram por arquivo.

**Quando a 348 entrar.** Em `atribuir_vendas`, o contato da conversa ligada ao evento (`conversa_id`) vence a busca
pela ficha (dívida 231); `frente_venda_sql` passa a ler a coluna de frente do evento (a 351 só a importa). Nada mais
muda nas telas.

**Falta do dono.** Preencher meta e verba das frentes e o calendário; ligar o CRM (chaves `WHATSAPP_*`) para o funil e
o resultado real da peça terem dado; decidir quando trocar a premissa de 50% por um teste (dívida 232).

### 350 — A base autorizada: a cliente diz sim (ou para), indica e lembra do aniversário   (350-base-autorizada · 2026-11-17 · migration `a350b1c2d3e4`)

> **EM PRODUÇÃO desde 17/11/2026 ~19h05 (deploy em lote)** (feita na branch `350-base-autorizada`, worktree
> `.claude/worktrees/350-base-autorizada-b58e5d`, saída de `20bf93c0`). Nível 1. Detalhe:
> `specs/350-base-autorizada/` (spec, plan, research, data-model, contrato, checklists `requirements` e `lgpd`,
> tasks, `verify_350.py`). Nasceu junto da 348, da 349 e da 351 (pesquisa "Máquina de vendas Manto", 17/11, §8.5);
> as quatro migrations descem de `d334b2c4e6f8` e o reencadeamento fica para o lote de merge.

**O pedido.** A pesquisa de 17/11 concluiu "medir primeiro, escalar depois" e estimou R$ 0,32 por mensagem para a
base contra R$ 7 por conversa nova — mas nenhuma das 6.291 fichas tinha aceite, o único aceite gravado vinha da loja
(344), sair era manual, o erro 131050 do WhatsApp não marcava a ficha, não existia "indicado por", parceiro nem
aniversário, e o pedido de avaliação era um link copiado à mão (13% dos eventos com avaliação). Regra da pesquisa
(§5.7): dois consentimentos separados, com data, texto e origem; sem aceite, nada de prospecção. Decisão do dono
mantida: o "Avaliar no Google" continua só para nota 5.

**O que mudou.**
- **Dois consentimentos com prova**: histórico append-only `cliente_consentimentos` (texto completo, versão,
  origem, referência, autor); estado em `clients.marketing_opt_in_*` + `marketing_opt_out_*`. Criança em
  `cliente_criancas`, por criança, só com o aceite; remover apaga nome e data. Núcleo `app/clientes/consentimento_ops.py`.
- **Saída automática**: a mensagem inteira igual a uma palavra de saída (SAIR, PARAR, STOP, "Parar promoções"…)
  no WhatsApp e no Instagram, e o erro **131050** (status e recusa síncrona) retiram o aceite. "Vou sair às 15h"
  não retira.
- **Sem aceite, nada de prospecção**: modelo `MARKETING` pela conversa → 409 `sem_aceite`; a lista de
  aniversários exige os dois aceites; a loja (344) só reaplica aceite posterior à retirada e passa a gravar o
  histórico com o texto da caixinha (`VIRTUAL_ACEITE_TEXTO`).
- **Onde pedir**: a mensagem do orçamento termina com "Responda *QUERO*" (o PDF não); o pós-evento leva ao link de
  avaliação, que ganhou as duas caixas, "Não quero mais receber" e "Indicar uma amiga" (wa.me, nenhum dado da amiga).
- **Pós-evento único** (`pos_evento_ops`, tabela `pos_eventos`): mensagem montada no servidor (agradecimento,
  fotos, avaliação, indicação, convite, "SAIR"); copiar ou enviar pela conversa (texto livre, janela aberta, chave
  por tentativa); lista `/clientes/pos-evento` dos últimos 7 dias. Substitui o "Pedir feedback da cliente" do evento
  (`buildFeedbackMsg` saiu: uma fonte só para o texto).
- **Indicação e parceiro**: `clients.indicado_por_id` e `parceiro_id`; tabela `parceiros` (tipo, comissão
  **declarada**, ativo); telas `/clientes/parceiros` e o cartão "Indicação e parceiro" na ficha.
- **Aniversários dos próximos 60 dias**: `/clientes/aniversarios`, só leitura; 29/02 cai em 28/02 no ano comum.
- **RBAC**: escrita da base e dado de criança só Comercial e Superadmin; o Financeiro lê a ficha sem as crianças e
  a lista de parceiros. Relógio: todos os carimbos novos em `now_sp()` (o mesmo do aceite da loja).

**Por que assim.**
- O texto inteiro vai ao histórico, com versão, porque o ônus da prova é de quem coleta (LGPD art. 8º §2º); a tela
  pública manda a versão que exibiu e o servidor recusa outra (409 `texto_mudou`).
- Comparar a mensagem **inteira**, nunca "contém", para não tirar o aceite de quem só disse que vai sair.
- O pós-evento não exige aceite: é relacionamento com quem acabou de ser cliente e é o momento de pedir o aceite;
  sempre termina com "SAIR". Nada dispara sozinho (CRM desligado; modelo fora da janela é outra decisão).
- "SAIR" não apaga os aniversários (são consentimentos independentes), mas tira a criança da lista, que exige os dois.

**Pegadinhas.**
- `ConsentimentoErro`/`PosEventoErro` e os núcleos **não comitam**: o aviso do WhatsApp comita em
  `processar_aviso`; o endpoint, depois do núcleo.
- `Client.indicado_por` e `ClienteCrianca.cliente` não têm backref de propósito: com backref o ORM tentaria anular
  FK `NOT NULL` ao excluir a ficha; quem apaga é o `ON DELETE CASCADE`/`SET NULL` do banco (cenário 19 do verify).
- O Safari recusa copiar depois de uma espera: o diálogo copia a prévia já na tela e só então registra; se o
  navegador recusar, o aviso fica dentro do diálogo e nada é marcado como copiado.
- `DialogFooter` não quebra linha: com três botões, `className="flex-wrap"` (o "Fechar" saía da tela em 390 px).

**Verificação.** `verify_350.py` **20/20** contra o espelho próprio `manto_350` (dump de 17/11 02h; o `manto_local`
é compartilhado com 348/349/351), com dublê da Meta e disjuntor de rede: RBAC que deve falhar (cenário 4), saída por
palavra (7) e por 131050 (8), marketing sem aceite (9), exclusão da ficha (19). Mutações conferidas: desligar a saída
por palavra, o 131050, a guarda de marketing, o gate de escrita ou a regra da loja derruba o cenário certo. Migration
aplicada, revertida e reaplicada. `ruff check` limpo nos arquivos tocados (os 5 E402 de `models.py` e o I001 de
`app/api/__init__.py` já existiam); typecheck das três SPAs limpo. Telas abertas (backend 5350, Vite 6350/6351):
ficha, conversa, Pós-evento (com dados reais do espelho), Aniversários, Parceiros e o menu do evento em 390 px;
avaliação pública em 375 e 320 px, sem rolagem lateral.

**Pontos para parecer jurídico (LGPD)**: aceite registrado pela equipe (telefone, pessoalmente) como prova; quem
abre o link de avaliação tratado como a contratante (art. 14 §5º); pós-evento com pedido de indicação sem aceite
prévio (legítimo interesse de cliente atual); se "SAIR" deveria apagar também os aniversários e o prazo de guarda
do dado da criança; se a comissão de parceiro "declarada" precisa constar no orçamento/contrato.

### 349 — O comercial mede e fecha pela conversa   (349-comercial-mede-e-fecha · 2026-11-17 · migration `a349c0e1f2a3`)

> **EM PRODUÇÃO desde 17/11/2026 ~19h05 (deploy em lote)** (feita na branch `349-comercial-mede-e-fecha`, worktree `.claude/worktrees/349-comercial-mede-e-fecha-4ea0ce`,
> saída de `20bf93c0`). Nível 1. Detalhe: `specs/349-comercial-mede-e-fecha/` (spec com o clarify de 17/11, plan,
> research, data-model, contrato, quickstart, tasks, `verify_349.py`). Migration sobre `d334b2c4e6f8`; a 348, a 350
> e a 351 encadeiam na mesma head e o reencadeamento fica para o lote de merge.

**O pedido.** A pesquisa "Máquina de vendas Manto" (17/11, §8.2 e §8.4) concluiu "medir primeiro, escalar depois" e
dividiu o trabalho em quatro features abertas ao mesmo tempo. A 349 é a do comercial: a família decide de 6 a 10 dias
depois do orçamento e pede orçamento a vários fornecedores; responder em minutos é barato e pesa. O CRM (325–335)
guardava a conversa, o orçamento enviado e o anúncio, mas não o tempo da primeira resposta, nem perda, nem
qualificação; a lista não dizia de onde a cliente veio nem em que etapa estava; para cotar a vendedora saía da
conversa; o evento nascia longe dela com o vendedor digitado; orçamento parado não lembrava ninguém.

**O que mudou.** Treze colunas em `conversas` e cinco módulos novos em `app/conversas/`:
- `primeira_resposta_ops`: a primeira mensagem da cliente e a primeira resposta da equipe (hora, autor, origem), por
  UPDATE condicional nos mesmos pontos que abrem e encerram a espera da 328. O eco do celular/outro app entra **sem
  autor** e a tela diz isso; o `failed` depois do aceite recalcula.
- `venda_ops`: perdida com motivo de lista fechada (frase no "Outro"; marcar apaga o lembrete; mensagem nova não
  reabre), decisão de qualificação, "Lembrar amanhã", o painel `GET …/venda` e o resumo da lista em lote.
- `pontuacao_ops`: formulário +3, data do evento até 90 dias +2 (mais longe +1), orçamento +1, recompra +2; corte 3.
  Hipótese inicial, a revisar a cada trimestre.
- `parado_ops`: "orçamento parado" num SQL só (lista e régua); a régua de 2, 5 e 9 dias e o lembrete vencido no sino
  (`conversa.orcamento_parado`, `conversa.lembrete`), das 9h às 21h, na varredura; nada escreve na conversa.
- `fechamento_ops`: o que levar ao evento (último orçamento enviado, ficha, vendedor = quem atende) e o ponto único
  `ligar_evento_a_conversa`, chamado pelo `POST /api/events` com `conversa_id` (422 antes do Google). É ali que a 348
  grava `calendar_events.conversa_id`.
Telas: selos e recortes (Esperando · Orçamento parado 2/5/9 · Anúncio) na lista; faixa da venda na conversa ("Criar
evento", qualificação, perda, lembrete, 1ª resposta); "Fazer orçamento" no envio, com a calculadora que volta à
conversa com o envio pronto; a criação de evento que traz a ficha e o vendedor; o funil com 1ª resposta, qualificadas,
perdidas por motivo e "Lembrar amanhã" em "Pararam em". O `KebabMenu` ganhou o gatilho `grande` (44 px no celular).

**Decisões tomadas no fluxo autônomo** (o dono pode trocar sem mudar o desenho): os sete motivos de perda, os pontos e
o corte, a régua 2/5/9, "amanhã" às 9h, a mensagem nova que não reabre a perdida, as contagens do funil por coorte.

**Verificação.** `verify_349.py` 18/18 contra o espelho **`manto_349`** (dump noturno de 17/11; o `manto_local` é
compartilhado com 348–351), com os cenários de recusa 5 (motivo e frase), 13 (conversa inexistente na criação de
evento) e 17 (Casting → 403) e a contagem de consultas da lista (10 por página). `ruff check` limpo; `npm run
typecheck` limpo. Telas abertas em 390 px e no computador (backend 5349, Vite 6349): selos, recortes, faixa da venda,
perda com erro no campo, qualificação, "Criar evento" com e sem ficha, calculadora com a faixa, volta com o envio
pronto, funil.

**Pegadinhas.**
- O cookie de sessão de `localhost` é o mesmo em todas as portas: outra sessão logando em `localhost:<outra porta>`
  derruba a sua no meio da conferência. Suba o Vite com `--host 127.0.0.1` e abra por `127.0.0.1`.
- `Linha` do funil ganhou campos com padrão; o `_SQL_COORTE` devolve as colunas novas na ordem do dataclass.
- O recorte `orcamento_parado` é texto SQL sobre a tabela `conversas` da consulta da lista (sem apelido); a régua usa o
  mesmo SQL com apelido `c`.

**Depende do CRM ligado**: a primeira resposta, a régua e o lembrete só ganham dado com as chaves `WHATSAPP_*` no
Render (a varredura só sobe com o módulo ligado).

### 348 — De qual anúncio, clique ou conversa veio cada venda   (348-origem-completa · sem merge · migration `a348c0d1e2f3`)

> **EM PRODUÇÃO desde 17/11/2026 ~19h05 (deploy em lote)** (feita no worktree `.claude/worktrees/348-origem-completa-cade5a`, saída de `20bf93c0`).
> Nível 1. Detalhe: `specs/348-origem-completa/` (spec, plan, research, data-model, contratos, tasks,
> `verify_348.py`). A migration encadeia sobre `d334b2c4e6f8`, como a 349, a 350 e a 351, abertas no mesmo dia:
> **reencadear no lote de merge**.

**O pedido.** A pesquisa "Máquina de vendas Manto" (17/11) concluiu "medir primeiro, escalar depois" e dividiu o
trabalho em quatro features (seção 8.5). Esta é a primeira: gravar a origem de cada venda. O caminho anúncio →
conversa → orçamento → evento → receita parava no clique:
- o aviso da Meta trazia o `ctwa_clid` e ninguém o lia;
- o clique no Google saía do site para o `wa.me` e o `gclid` ficava para trás;
- a conversa só chegava ao evento pela ficha, e a cliente recorrente misturava duas vendas;
- a frente era adivinhada pelo título (dívida 215);
- o lead casava com a campanha pelo nome.

**O que mudou.**
- **Meta**: `conversa_anuncios.ctwa_clid` (e retroativo na migration, da mensagem crua); a consulta pede
  `adset{id,name}` (`anuncios_meta.conjunto_*`).
- **Site e Google**: `origem_codigos` + `POST /api/origem/codigo` (público, 20/hora). O app público guarda os
  marcadores do clique por 90 dias e põe "Código do site: #XXXXX" na mensagem pronta da lista de desejos e dos
  formulários. O aviso lê o código em toda mensagem de texto (o primeiro uso vence) e cria o contato de origem
  `site`; a ficha sem origem ganha "Site".
- **Venda ↔ conversa** (`app/conversas/origem_ops.py`): `conversa_id` e `origem_contato_id` no orçamento (primeiro
  envio pela conversa) e no evento (herda do orçamento, ou da criação com `conversa_id` — o contrato da 349). O
  contato de origem é o mais recente da conversa em 90 dias, **congelado** na venda.
- **Frente** (`app/calendar/frente_ops.py`): `calendar_events.frente`, escolhida na aba Comercial; a regra de 16/11
  vira sugestão. `comando_ops.frente_venda_sql` devolve a mesma leitura (`COALESCE`).
- **Desempenho**: `clients.utm_campaign_id`; campanha agrupada por id; lead e retorno casados por id.

**Verificação.**
- `verify_348.py`: 16/16 no `manto_348` (dump de 17/11 + `a348c0d1e2f3`), sem escape de rede. Antes do núcleo: 2/16,
  falhando pelos motivos certos (rota 404, `NotImplementedError`, campanha partida em duas linhas, venda sem frente
  aceita). Cinco cenários DEVEM falhar e falham (sem marcador, código usado/vencido, conversa inexistente, frente
  ausente/inválida, Figurino no comercial).
- O cenário 13 compara a frente Python × SQL em todos os eventos reais e a função nova × a regra de 16/11 em todos os
  eventos sem frente: zero divergência (os números da 345 não mudam).
- Migration com ida e volta. `ruff check` sem erro novo; `npm run typecheck` limpo.
- Telas (backend 5348, Vite 6348/6349): catálogo com `gclid` (código guardado, rolagem 390 = 390), lista de desejos
  (a mensagem termina com a linha do código), formulário em 390, visita sem marcador e loja `/v` (nada guardado);
  aba Comercial em desktop e 390 (campo vazio com a sugestão, "Selecione a frente da venda." no campo com foco,
  gravou `social`; "Origem da venda" com anúncio, campanha, conjunto e "Ver conversa").

**Pegadinhas.**
1. A conversa é **uma por telefone**: ligar a venda pela conversa sem congelar o contato repete o defeito da ficha.
   O congelamento é a regra; a 351 lê as colunas.
2. O código é lido em qualquer mensagem, não só na primeira: a cliente que volta por outro clique escreve na conversa
   antiga.
3. `window.open` depois de um `await` é bloqueado no Safari: por isso o código nasce no carregamento da página, e o
   botão o lê do `localStorage` de forma síncrona.
4. O texto da linha mora no servidor (`codigo_ops.linha_do_codigo`, devolvido pelo `POST`): a lista de desejos monta a
   mensagem no navegador e usaria uma cópia.
5. A migration não importa `app`: o retroativo do `ctwa_clid` roda em Python dentro dela; o `dados::json` do SQL
   morreria na primeira mensagem corrompida. O verify importa a função da migration para testá-la.
6. Achado fora do escopo: `formatDay` (`EventDetail/parts.tsx:31`) lê a data pura como meia-noite UTC e mostra a
   "Data da venda" um dia antes no fuso de São Paulo (anterior à 348).

**Depende do CRM ligado** (chaves `WHATSAPP_*` no Render): o `ctwa_clid`, a leitura do código, a ligação da venda à
conversa e a origem na aba Comercial só acontecem com conversas chegando. O código do site já nasce e é guardado
desde o deploy.

### 345b — Google Ads na rotina e diário das mudanças aprovadas no chat   (345b-google-na-rotina · 2026-11-17 · sem migration)

> **EM PRODUÇÃO desde 17/11/2026 ~19h05 (deploy em lote)** (feita no worktree `C:\tmp\mp345b`, saída de `20bf93c0`). Nível 2. Detalhe: `specs/345b-google-na-rotina/`.

**O pedido.** "Siga com a 345b", depois da análise do Google Ads e da pesquisa "Máquina de vendas Manto" (17/11). A 345
entrou em produção esperando o conector MCP `google-ads`, que não foi instalado: o MCP oficial só lê e pede `gcloud`.
O acesso ficou pela API REST, com o OAuth do próprio dono. E as mudanças de 17/11 no Google (PMAX e Concorrentes
pausados; as duas Pesquisas limpas, só busca, região "presença", teto de R$ 3 no clique, 19 negativos) foram feitas no
chat, fora do diário.

**O que mudou.**
- `scripts/marketing/google_ads.py` (novo): `login`, `coletar`, `ler`, `pausar`, `ativar`, `verba`, `gaql`.
  - Mudança sem `--aplicar` vai como ensaio (`validateOnly`).
  - Verba compartilhada entre campanhas é recusada.
  - Os conversores são puros, sem rede, e o verify os chama direto.
  - `config.py` ganha `GOOGLE_ADS_CUSTOMER_ID` e `GOOGLE_ADS_DIR`.
- `POST …/run` aceita `diario`:
  - novo `comando_ops.montar_entrada`, que valida e monta sem gravar;
  - `criar_entrada` passa a usá-lo;
  - `desempenho_ops._montar_diario` valida todos os itens antes da primeira escrita da rodada.
- `app/api/marketing_read.py`: `date.today()` → `comando_ops.hoje_sp()`.
- Skill `marketing-auditor`:
  - Google pelo script, nos passos 2, 4 e 5;
  - passo 6 novo, "mudanças aprovadas no chat → diário";
  - sazonalidade refeita com a pesquisa: escola planeja em jun–ago e fecha fornecedor em out–dez; empresa pede proposta de ago a nov;
  - regras de parada: sem aumento de verba com menos de 80% das conversas com origem; PMax só com 30 conversas qualificadas por mês vindas do Google.
  - A verba do mês (R$ 4.000 jan–jul; R$ 2.500–3.000 ago–dez) não mudou: é decisão do dono.
- Textos:
  - estado vazio e subtítulo do Desempenho sem "exports";
  - README dos scripts com Render no lugar de Railway e o caminho do Google.

**Verificação.**
- `verify_345b.py`: 32/32 no `manto_345b`, cópia do `manto_lote` em `d334b2c4e6f8`.
- O mesmo verify com o código da `main`: 22/30. Falham os cenários 1–3 (o `diario` era ignorado e a rodada com item ruim gravava) e o 5 (`end` = 17/11/2026, o dia do servidor, em vez do domingo de SP).
- `ruff check` limpo e `npm run typecheck` limpo.
- Desempenho aberto em 375 px (backend e Vite da worktree em 5345/6345), sem erro no console.
- Leitura real do Google pelo script novo:
  - `ler` da campanha Amplo;
  - `coletar` de 10 a 16/11: 28 linhas de campanha, 63 de anúncio, R$ 508,50;
  - ensaio de `pausar` na Institucional, que respondeu "nada mudou".

**Pegadinhas.**
1. `comando_ops` importa `desempenho_ops` no topo. Por isso o `_montar_diario` importa `comando_ops` dentro da função.
2. Data no verify: 08/03/2031 é sábado. O cenário do relógio usa domingo 09/03 às 22h30 (SP), que já é segunda em UTC.
3. A conversão do Google é toque no botão do WhatsApp. Somada como `conversations`, ela faria o Google parecer 10× melhor que a Meta (7.393 "conversões" e nenhuma conversa rastreada no Tintim).

### 345 — O sistema comanda o marketing   (345-marketing-integrado · 2026-11-16 · migration `f345c0a1b2d3`)

> **EM PRODUÇÃO desde 16/11/2026 ~22h10 (deploy em lote)** (feita no worktree `C:\tmp\mp345`, saída de `68f232a7`). Nível 1. Detalhe:
> `specs/345-marketing-integrado/` (spec, plan, research, data-model, contrato, tasks, `verify_345.py`).

**O pedido.** O dono abriu o "chat oficial de marketing" em 16/11. As ferramentas eram Tintim, Kommo, Meta Ads e Google
Ads, e ele queria "um sistema de marketing extremamente competente, baseado em estudos e evidências [...] atrelar tudo
isso ao nosso sistema". A leitura do dia mostrou o tamanho do problema:
- R$ 1.465 em 90 dias na Meta viraram 3 conversas: as campanhas otimizavam para clique e compravam clique acidental.
- Nenhum dos 258 clientes de 2026 tinha origem registrada.
- A rotina da 256 estava parada desde 08/09: o token não foi para o Render na migração.

O dono separou quatro frentes (corporativo, social, EducaManto, festas) e quis tirar da Gabi a parte administrativa do
Gerenciador de Anúncios, deixando-a no criativo com a Erika. Também quis que só ele (depois: Superadmin) aprove gasto.
Pôs duas regras de marca:
- licenciado não vai para anúncio, salvo caso a caso ("Labubu pode");
- nenhuma imagem por IA, mas letreiro com IA por cima pode.

**O que mudou.** Núcleo `app/marketing/comando_ops.py`:
- **Frente da campanha**: correção manual > prefixo do nome `CORP`/`SOCIAL`/`EDU`/`FESTA`/`LOJA`.
- **Frente da venda**: regra derivada do evento.
- **Custo por venda misto** por frente contra um teto (25% da margem bruta mediana do último ano, editável). Aparece no
  bloco "Por frente" do Desempenho.
- **Licença dupla no tema**: origem (autoral/licenciado/não classificado) + "liberado para anúncio". Só o Superadmin
  libera licenciado. O servidor recusa card de anúncio com tema não liberado (422 `tema_nao_liberado`), conferido antes
  de tocar no card.
- **Card do Kanban vira pedido de criativo**: tipo, frente, formato e briefing. Ganha o vínculo com o anúncio e o
  resultado da peça.
- **Propostas** que só o Superadmin decide: trava sem JOIN, 409 `ja_decidida`/`expirada`, validade de 7 dias.
- **Diário de decisões**: reavaliação em 14 dias.

Oito rotas novas no agente da 256 (mesmo token). Telas novas `/marketing/decisoes` e `/marketing/temas`. A skill
`marketing-auditor` lê Meta e Google pelos conectores, com `scripts/marketing/agente.py` como porta.

**Verificação.**
- `verify_345.py`: 64/64 checagens (17 cenários) no `manto_345`, o dump de 16/11 + e344/f345. Antes do núcleo: 6
  FALHA e 13 BLOQUEADO pelo motivo certo.
- `verify_256`: 12/12.
- `verify_204` (scripts/db): 53/62, com as **mesmas 9 falhas na `main`**. São metas por tema e não vêm da 345.
- Migration com ida e volta.
- `npm run typecheck` limpo.
- Telas abertas na cópia local (backend e Vite da worktree em 5346/5345):
  - Desempenho com a correção de frente;
  - diálogo de tetos;
  - temas, com a confirmação em lote;
  - decisões em 390 px, sem rolagem lateral e com Aprovar;
  - card de anúncio com o aviso e o 422 no campo.

**Pegadinhas.**
1. `with_for_update()` com relações `lazy="joined"` vira LEFT JOIN, e o Postgres recusa ("FOR UPDATE não pode ser
   aplicado ao lado anulável"). Por isso `options(lazyload("*"))` na trava.
2. Os carimbos são UTC naive. A proposta criada às 23h de SP mostrava a data de amanhã, então `iso_sp()` serializa no
   horário de parede.
3. `_q2` da 256 arredonda meio-par. O custo por conversa da 345 usa `ROUND_HALF_UP` (`docs/00` §6 item 4).
4. O `/run` local cria o Gasto Extra de reembolso do mês. O verify usa março/2031 e apaga o lote.
5. O `preview_start` lê a `launch.json` do checkout principal. A tela da worktree subiu por processo em segundo plano.
6. A Google Ads API não tem mais developer token nem MCC desde 09/09/2026: basta o projeto Cloud no nível Explorer.
### 346 — O painel de Figurino da Home não lista evento que já passou   (346-figurino-sem-evento-passado · 2026-11-16 · sem migration)

> **EM PRODUÇÃO desde 16/11/2026 ~22h10 (deploy em lote)**. Nível 2 (correção num domínio, sem migration). Detalhe:
> `specs/346-figurino-sem-evento-passado/` (spec, `verify_346.py`).

**O pedido.** O dono, com o print do painel "👗 Figurino" (131 pendentes, 50 urgentes, o primeiro de
11/11): "Depois que passou o evento não faz mais sentido aparecer aqui como pendente."

**Causa.** `compute_figurino_tasks` usava o corte comum dos painéis de operação, `dashboard_cutoff()`
= `release_date` (01/06/2026). O painel juntava todo figurino não marcado desde junho, e o
`getUrgency` da tela marca "URGENTE" tudo a 2 dias ou menos — inclusive o passado.

**Decisão.** `corte_figurino(cutoff)` = o mais tarde entre o `release_date` e hoje 0h no `now_sp()`
(`start_at` é parede de SP), aplicado a `pending`, `total` e `done`. Evento de hoje fica até o fim do
dia, como nas confirmações (231). **Só o Figurino**: o Casting mantém a vaga de evento passado de
propósito (308 — o pagamento depende da escala), e ensaio, dispensados e cancelados a avisar não
mudam.

**Verificação.** Espelho próprio `manto_346` (dump de 16/11 02h + `flask db upgrade` até
`e344a1b2c3d4`; o `manto_local` está parado em 20/10 numa migration do CRM sem push).
`verify_346.py` 4/7 antes (44 pendências de evento passado — o Chapeuzinho de 11/11 do print no
topo) e 7/7 depois, com a fronteira por relógio fixo (às 23h59 de um dia D a vaga de D fica e a do
dia anterior sai), o Casting ainda com passado e o "deve falhar" (CASTING recebe `figurino: null`).
Tela aberta no espelho: "Figurino 85 pendentes, 5 urgentes", primeira linha de 17/11.

**Pegadinha.** O `verify_308.py` tinha a regra antiga escrita no cenário 6 (figurino desde o
`release_date`); agora esse cenário volta o relógio do painel ao `release_date`
(`dashboard_service.now_sp`) para continuar provando o filtro 🟧/🟠. Com o dump de 16/11 ele **para na
pré-condição** — "o espelho não tem figurino pendente em evento 🟧/🟠", nem desde 01/06 —, o que é dado
(a consulta é SQL puro, sem o código da 346), não regressão.

### 344 — A loja conta as visitas e pede licença   (344-loja-visitas-e-privacidade · 2026-11-16 · migration `e344a1b2c3d4`)

> **EM PRODUÇÃO desde 16/11/2026 ~20h27** (push `cdfaf3ed`, lote 341b + 344; migration aplicada às
> 20h27). Pixel ligado logo depois pela função das Configurações (`3118233441678985`); conferido no
> celular: aviso com "Recusar"/"Aceitar" e nenhum pedido à Meta antes do aceite. No mesmo dia a
> campanha "Alô Papai Noel" da Meta foi ativada com links `?origem=meta-nome|meta-psiu|meta-reel`.
> Nível 1. Detalhe: `specs/344-loja-visitas-e-privacidade/` (spec, plan, tasks, `verify_344.py`).

**O pedido.** No dia em que começou a divulgar o Papai Noel (16/11), o dono perguntou quantas visitas
teve — a loja não contava nenhuma — e quis prospectar quem comprar para vender outros serviços — a loja
não tinha aviso de privacidade, aceite nem levava o comprador ao CRM. "Bora fazer os urgentes, trace o
plano e execute": contagem, LGPD e o Pixel da Meta pronto para ligar.

**O que mudou.** Contador anônimo `virtual_campaign_visits` (upsert por campanha + dia + origem; a
página dispara uma vez por aba) e funil na tela da campanha (`GET …/funil`) com os links
`alo.mantoproducoes.com.br/<slug>?origem=<canal>`. Formulário com "Seu nome" e a caixinha desmarcada
de novidades (data + `VIRTUAL_ACEITE_VERSAO` no pedido); `/v/privacidade`; na venda, `_cliente_da_venda`
cria/completa o `Client` (`source=loja_virtual`, aceite, evento ligado) num SAVEPOINT; rotina `dicas`
da varredura apaga as dicas em 30 dias (pedido, evento, Google); `meta_pixel_id` nas Configurações,
aviso de cookies e `PageView`/`InitiateCheckout`/`Purchase` só com aceite.

**Verificação.** `verify_344.py` 57/57 no `manto_344` (antes do núcleo: 16 FALHA e 4 BLOQUEADO pelo
motivo certo). Regressão sobre o lote 341b + 344 (`C:\tmp\mplote344`), espelho limpo do dump de
16/11: `verify_341b` 14/14, `verify_310` 652/652, `verify_340` 64/64, `verify_341` 20/20, `verify_310b`
12/12, `verify_205` 138/138. Telas abertas na cópia local: loja em 375 px (formulário, erro do nome, privacidade,
aviso de cookies com aceite — pixel por dublê no navegador, nada chegou à Meta — e recusa), card de
visitas, configurações (erro no campo e gravação) e ficha do cliente.

**Pegadinhas.** (1) `AnimatePresence` deixava o aviso de cookies montado e transparente depois de
"Recusar", por cima do botão de reservar — agora ele simplesmente sai (sem animação de saída) e a
faixa em volta do cartão tem `pointer-events-none`. (2) A data de referência das dicas nunca é antes
da criação do pedido; o pré-filtro `created_at <= corte` depende disso — um teste que envelhece só o
horário (e não a criação) não acha o pedido. (3) Campanha pausada responde 410 também na contagem (o
mesmo `_campanha_publicada_ou_erro` da landing). (4) `alo.mantoproducoes.com.br/<slug>` preserva a
query no 302 — é a base dos links por canal. (5) `GET /api/clientes` sem a barra final dá 308 para o
Flask direto e o navegador da cópia local recusa ("Failed to fetch"); use `/api/clientes/`. (6) Toda
venda agora tem linha em `event_clients`: apagar o evento pelo ORM leva junto (`cascade` do
relacionamento — cancelar venda e `limpar_venda_teste.py` seguem funcionando), mas DELETE por SQL em
`calendar_events` estoura a chave estrangeira. As limpezas dos `verify_310/340/341` ganharam a linha.

### 341b — Um horário de chamada a cada 15 minutos   (341b-chamadas-a-cada-15-min · 2026-11-12 · sem migration)

> **EM PRODUÇÃO desde 16/11/2026 ~20h27** (push `cdfaf3ed`, junto da 344). Nível 2, hotfix da 341.
> Detalhe: `specs/341b-chamadas-a-cada-15-min/spec.md`.

**O pedido.** O dono, em 12/11: a chamada dura até 10 min e o Papai Noel precisa de pelo menos 5 de
pausa — "se a primeira é 2, a segunda começa 2:15"; e "pode colocar até as 19h". Na mesma conversa:
abrir 40 vídeos, com entrega até 13/12.

**O que mudou.** Em produção, no mesmo dia e sem deploy, pelas funções do sistema por SSH: Papai Noel
de 24 horários (14h00–17h50, de 10 em 10) para 20 (14h00–18h45, de 15 em 15) e 40 vídeos. No código:
`VIRTUAL_SLOT_INTERVAL_MINUTES = 15` separado da duração (`VIRTUAL_SLOT_MINUTES = 10`); `gerar_slots`
anda de 15 em 15 e pula o horário a menos de 15 min de outro; a tela explica e diz quantos pulou.

**Pegadinhas.** (1) Enquanto a 341b não sobe, a produção ainda gera de 10 em 10: para criar um
horário avulso sem deploy, chame `gerar_slots` com uma janela de 10 min (cria exatamente um). (2) O
`verify_205` contava avisos e pedidos pagos do banco inteiro; num espelho com a venda de teste paga e
cancelada (Teste A de 11/11) dava 3 × 1 sem nada errado — agora conta só a campanha dele. (3) A dívida
206 (o "outro" do `verify_310` às vezes era Revendedor EducaManto) derrubava 23 cenários, entre eles
os de cancelamento e desistência; com `order_by` e o revendedor excluído, 652/652.

### 310b — O link de pagamento da loja não cabe mais em 500 caracteres   (310b-link-de-pagamento-longo · 2026-11-11 · migration `f310b2a4c6e8`)

> **EM PRODUÇÃO desde 11/11/2026 ~03h40** (merge `39dd2613`). Nível 2 com migration, por exceção (a
> loja do Papai Noel publicada falharia na maior parte das reservas). Detalhe:
> `specs/310b-link-de-pagamento-longo/spec.md`.

**O pedido.** No Teste A pela caixa de avisos (11/11, ~02h20), "Reservar e pagar" não abria o pagamento:
o primeiro clique dava 500 e o segundo deixava a página em "Gerando o pagamento…". O dono: "corrija".

**A causa.** A InfinitePay devolve o link com a cobrança inteira codificada num parâmetro só (`lenc`),
que cresce com o título, o e-mail, o telefone e o segredo do endereço de aviso. Veio com 513 caracteres;
`payment_url` era `varchar(500)`, o `commit` falhava (`StringDataRightTruncation`) e o pedido ficava
`reservado` sem link. Medido em produção com um contato real: Papai Noel 504, campanha de teste com
título curto 446. No Teste A de 20/10 o link coube.

**O que mudou.** `payment_url` vira `text` (migration `f310b2a4c6e8`, só metadado no PostgreSQL;
`downgrade` volta a 500 anulando os mais longos).

**Pegadinhas.** (1) Para medir o link sem efeito, troque só o NSU e não grave: criar link na operadora
não cobra ninguém. Medir com o segredo trocado por `xxxx` subestima — o `lenc` é comprimido e um texto
repetido encolhe; o segredo real é aleatório. (2) O erro aparece como 500 genérico porque o
`try/except` de `reservar` só desfaz a reserva para `VirtuaisOperadoraError`/`VirtuaisPagamentoFechadoError`
(dívida 208). (3) O Teste A pela caixa passou na mesma madrugada, com o título encurtado à mão: aviso
recebido 02:28:22, drenado 02:28:28 (`efetivado`), evento com Meet e `compra_confirmada`; pedido 7
limpo com `limpar_venda_teste.py` (no Render precisa de `PYTHONPATH=.`).

### 336b — O vínculo da tag NFC só lista eventos de hoje em diante   (336b-tag-nfc-so-eventos-futuros · 2026-11-10 · sem migration)

> **EM PRODUÇÃO desde 10/11/2026 ~22h.** Nível 2, hotfix da 336. Detalhe:
> `specs/336b-tag-nfc-so-eventos-futuros/spec.md`.

**O pedido.** Roberto (repassado pelo dono em 10/11): a data na lista ajudou muito, mas eventos que já aconteceram
poderiam sair da lista de vínculo. O dono confirmou que a tag se vincula antes da festa em 99% dos casos.

**O que mudou.** `search_events(..., upcoming=True)` filtra `start_at >=` hoje 0h (São Paulo) e ordena do
mais próximo ao mais distante; `GET /api/agenda/search?futuros=1` liga. `useAgendaSearch(q, { futuros })`;
só o `AssociarDialog` passa `futuros`, com o botão "Mostrar os que já aconteceram" logo abaixo do campo.
A pedido do dono na mesma conversa ("ensaios e outros compromissos não devem aparecer"):
`only_bookings`/`so_festas=1` tira o compromisso interno (título começando com 🟧/🟠,
`MARCADORES_COMPROMISSO_INTERNO`, a mesma regra do painel de casting da 308) das buscas de texto e de data;
o diálogo da tag passa sempre, com ou sem passados.

**Decisões.** Esconder, não excluir: o 1% (vínculo atrasado, correção) precisa de saída. Data digitada ignora
o filtro, porque quem digita "22/08" pediu aquele dia. O filtro é parâmetro, não padrão: agenda, ensaio e Pix
usam a mesma rota e precisam do passado. "Hoje" inteiro conta (a festa das 15h ainda se vincula às 16h).

**Pegadinha.** O `manto_local` estava atrás das migrations 338 a 342 (coluna
`educamanto_seller_commission` ausente): o verify e a tela rodaram no espelho `manto_336b`, restaurado do dump
de 10/11 + `flask db upgrade`. O filtro de compromisso interno é pelo marcador do título, não por
`event_type`: "🟧 VISITA TECNICA" e "🟠 GRAVAÇÃO…" têm tipo vazio, igual a festas antigas sem prefixo.

### 342 — O pedido de nota já nasce com os dados que a emissão exige   (342-nota-nasce-com-dados · 2026-11-10 · migration `d342a7c1e9f3`, aditiva)

> **EM PRODUÇÃO desde 10/11/2026 ~21h10 (deploy em lote)**, a pedido do dono (feita no worktree `C:\tmp\mp342`).
> Nível 1. `verify_342.py` 19/19 e `verify_323.py` 15/15 contra o espelho `manto_342` (dump de 10/11). Detalhe:
> `specs/342-nota-nasce-com-dados/`.

**O pedido.** O dono (09 e 10/11): desde 01/11 a NFS-e sai pelo Emissor Nacional, que pede mais dados; das 16
notas do painel "Notas a emitir", só 4 tinham CNPJ ou CPF, e ele cobrou a equipe pelo WhatsApp. "Quando o
cliente marca que precisa de nota, o formulário deve abrir algumas perguntinhas básicas, sem tomar muito tempo
dele. Depois esses dados são puxados automaticamente para o pedido de nota, ou o vendedor digita."

**O que mudou.**
- **Formulário público** (`/f/pre-contrato`, `/f/corporativo`): seção "Nota fiscal" com a caixa "Preciso de
  nota fiscal" (opcional) e, marcada, quatro perguntas: CNPJ ou CPF de quem recebe (tipo novo `cpf_cnpj`,
  dígitos verificadores na tela e no servidor), e-mail, "A empresa retém o ISS da nota?" (Não / Sim / Não sei,
  só quando o documento é CNPJ) e o que precisa constar na nota. Documento e e-mail abrem preenchidos com o
  CPF/CNPJ e o e-mail digitados acima.
- **Campo condicional** (a parte que o editor não tinha): `form_field_definitions.show_if_key`/`show_if_value`.
  `formularios_ops.campo_visivel` é a régua única: escondido, o campo não é validado e o valor é descartado
  na gravação. O editor ganhou "Quando aparece"; campo do sistema tem a condição travada.
- **Do formulário para a venda**: `nota_do_formulario_ops.levar_para_o_evento`, chamado dentro de
  `apply_event_link` (o núcleo único do vínculo, 298), entrega as respostas a
  `pedido_de_nota_ops.completar_pelo_formulario`, que preenche `nota_tomador_doc`, `nota_email`,
  `nota_referencia` e `nota_iss_retido` **só quando vazios**. Nunca liga `with_invoice`, não cria nota e não
  avisa ninguém. Na criação a partir do formulário, o chip e os dados chegam sugeridos na tela.
- **Venda**: `pedido_de_nota_ops.erro_de_documento` recusa (400 `fields.nota_tomador_doc`) o pedido que nasce
  sem documento na venda nem no cadastro da contratante, nas três portas; `calendar_events.nota_email`;
  `nota_municipio` vale com ou sem ISS retido; `venda.nota` traz `email`, `municipio_sugerido` e
  `do_formulario`; o painel mostra e-mail da nota e município (ou a sugestão "a confirmar").

**Decisões (premissas, sem pergunta ao dono).**
1. **O formulário não liga "Precisa de nota fiscal" na venda que já existe**: ligar muda o preço e avisa o
   Superadmin. A tela mostra "A cliente pediu nota fiscal no formulário." e a vendedora decide.
2. **A regra do documento não é retroativa**: recusa só o pedido que nasce na gravação ou a gravação que
   apagaria o documento que existia. As 12 notas pendentes sem documento continuam editáveis ("Editar tudo" é
   usado por quem não vende).
3. **"Não sei" não grava nada**: a venda segue "não retido" (padrão da contadora) e a resposta aparece no bloco
   e na leitura do card.
4. **A sugestão de município nunca é gravada sozinha**: abre no campo e vira dado quando alguém salva o bloco.

**Pegadinhas.**
- `nota_iss_retido` nulo passou a ter sentido ("ninguém informou"): é o que deixa o formulário preencher sem
  sobrescrever. O contrato de `venda.nota.iss_retido` segue booleano.
- O documento digitado na venda completa o cadastro do cliente (regra da 323). Num verify, o cliente "sem
  documento" deixa de estar sem documento depois do primeiro pedido: os cenários 11 a 15 usam cliente próprio.
- `verify_323.py` cenário 3 passou a mandar o documento no pedido (o cliente dele não tem cadastro): sem isso a
  regra nova o recusa, e os cenários 7 e 12 caíam em cascata.
- A tela antiga manda `municipio: ""` sem ISS retido; nos minutos do deploy isso apaga um município confirmado
  (a sugestão volta na abertura seguinte). `email` ausente no corpo não mexe no gravado.
- A pergunta do ISS depende do **tamanho** de outro campo, que a condição do editor não expressa: regra fixa
  por chave (`CHAVE_ISS_SO_PARA_CNPJ`), ao lado de `descreva_outros` (dívida 189).
- **Três cadeias de migration descem de `d323b5a1c0e7`** sem merge: o CRM (325…335), a 329 e esta. A segunda a
  entrar na `main` reaponta o `down_revision` (dívida 190). O `manto_local` está na cadeia do CRM: o verify
  roda no espelho `manto_342` (URL em `.local-db-url` do worktree).
- A 329 não foi tocada: ela decide a incidência por `is_outside_sp` e lê `nota_iss_retido` e o documento, que
  continuam nos mesmos lugares.

**Não conferido em tela**: o "Editar tudo" e a criação de evento a partir do formulário (cobertos por
typecheck e pelos cenários 6, 15 e 16 do verify, não abertos no navegador).

### 341 — O Papai Noel liga para qualquer idade, e o vídeo tem data de entrega   (341-papai-noel-para-todos · 2026-11-10 · migration `e341a1b2c3d4`)

> **EM PRODUÇÃO desde 10/11/2026 ~21h10 (deploy em lote)** (feita sobre a 340, worktree `C:\tmp\mp341`). Nível 1 (migration). Spec,
> plano e roteiro em `specs/341-papai-noel-para-todos/`. Migration aditiva sobre `e340c1a2b3d4`: as
> duas vão juntas no deploy (com a loja no ar, push só depois das 23h até a 340 estar em produção).

**O pedido.** O dono, em 10/11, com a loja já vendendo: "a maioria das pessoas vai contratar para
criança, só que ela pode contratar, por exemplo, para uma avó, um adulto […] não deixar tão focado
em criança. Mas também que serve para criança" e "os vídeos serão entregues até o dia 13 do 12 […]
pode colocar direto".

**Já em produção sem código (10/11, pela tela da campanha):** apresentação ("quem você quer
surpreender: a criança da casa, a vovó, o padrinho…") e termos ("outra família", vídeo "até 13 de
dezembro") da campanha `papai-noel`.

**O que mudou.**
- **Texto** (Princípio XV, site público): `lojaTema.ts` (topo, formatos, passos, FAQ com "É só para
  criança?", dicas da ficha com exemplo para a vovó, dicas do dia), página da campanha ("Nome de quem
  vai receber", cartões), página do pedido ("Para"), e-mails (cartinha "se for uma criança", "dados do
  pedido", preheader neutro), erros da ficha, "Para:" no evento da venda, "Para" na Fila de Produção e
  na seção do pedido no evento. Chaves `child_name`/`child_age` não mudam.
- **Data de entrega do vídeo**: `virtual_campaigns.recorded_delivery_until`; `prazo_do_video(campanha,
  hoje)` decide o `due_date` (data preenchida e não passada → a data; senão pagamento + dias); campo
  "Entrega dos vídeos até" na gestão; "entregue até 13 de dezembro" na landing (data pelo texto, sem
  fuso); "até 13/12/2026" no e-mail de compra, lido do prazo da entrega.

**Verificação.** `verify_341.py` 20/20 contra o `manto_340` (antes do núcleo: 12 FALHA, 2 BLOQUEADO).
Regressão: `verify_304` 23/27 e `verify_205` 137/138 com as mesmas falhas da `main` no mesmo banco
(dado do espelho); a "cartinha" da apresentação e do e-mail ao vivo segue (V1.6, V4.4) e o e-mail do
vídeo segue sem ela (V4.5). `npm run typecheck` limpo; `ruff` limpo. Tela: landing em 375×812 (sem
rolagem horizontal; cartões, ficha e FAQ novos; "entregue até 13 de dezembro") e gestão (campo grava e
limpa, conferido no banco).

**Pegadinhas.**
- Depois do deploy, **preencher "Entrega dos vídeos até" = 13/12/2026** na campanha do Papai Noel: a
  coluna nasce nula e, sem ela, o vídeo continua "em até 7 dias". Hoje o vídeo está esgotado
  (capacidade 0); a data só pesa quando a equipe abrir vagas.
- Vídeo pago depois da data vence em pagamento + dias, para a Fila nunca nascer com prazo vencido.

**Fora de escopo.** Renomear `child_*`; abrir vagas de vídeo; texto de outras estações.

### 340 — O pagamento da loja não se perde num push: o aviso espera numa caixa fora do deploy   (340-caixa-de-avisos · 2026-11-10 · migration `e340c1a2b3d4`)

> **EM PRODUÇÃO desde 10/11/2026 ~21h10 (deploy em lote)** (worktree `C:\tmp\mp340`). Nível 1. Spec, plano, pesquisa, contrato e
> roteiro em `specs/340-caixa-de-avisos/`. Migration aditiva `e340c1a2b3d4` sobre `d323b5a1c0e7`;
> quem mergear por último reencadeia o `down_revision` (o CRM 325–335, a 329 e a 338/339 também
> partem dessa cabeça).

**O pedido.** O dono, em 09–10/11: "eu aparentemente não vou poder fazer pushes durante o período do
dia, porque pode ser fechado algum evento e ter um pagamento no meio do caminho que pode rolar algum
bug. Tem alguma forma da gente se prevenir contra isso?" → "Não seria uma saída também um outro
serviço no render rodando (24/7), onde não é afetado pelos pushes?" → tirar o disco do backend fica
"para janeiro" → "Pode implementar" (workspace do Render é Pro).

**A causa.** A R-20 da 310 proibia deploy 9h–23h de 1º/11 a 25/12. Todo push trocava os dois serviços
web: o frontend não tinha healthcheck, e o backend tem disco — pela documentação do Render, "Adding
a disk to a service prevents zero-downtime deploys". O aviso da InfinitePay passava pelos dois
(`app.…/api/webhooks/infinitepay/<token>`) e a operadora só reenvia com 400: o 502 perdia o aviso. O
retorno do checkout era enviado uma vez e o erro, engolido.

**O que mudou.**
- **`manto-avisos`** (`servicos/avisos/app.py`): WSGI puro que **não importa `app/`** e não decide
  nada. Confere o segredo como `token_do_aviso_valido`, grava o corpo em `virtual_payment_inbox` e
  responde 200; segredo errado 404 (resumo de 2 KB até 120/h); > 64 KB 413 (inclusive chunked); 60/min
  por IP (último item do XFF) 429; banco fora **400** (aqui reenviar conserta); log sem a URL;
  `/health` (processo) e `/health/banco`. Driver psycopg 3, porque é o do `.venv` e o verify tem de
  exercitar o de produção.
- **Backend**: `drenar_caixa_de_avisos` reivindica por `FOR UPDATE SKIP LOCKED` + arrendamento de 5 min
  (as funções da 310 fazem commit, então trava de linha não segura) e chama `registrar_aviso` /
  `registrar_aviso_invalido` → marca drenada → `processar_aviso`, sem mudar nenhuma delas. Thread
  `caixa-de-avisos` a cada 10 s e **primeira rotina** de `ciclo_de_varredura`, antes de
  `expirar_reservas`. Linha parada há 1 h → sino. `webhook_url` dos links novos =
  `INFINITEPAY_AVISO_BASE_URL` (default `AVISOS_BASE_URL`); a rota antiga do backend continua.
- **Família**: `useRetornoCheckout` repete em rede/5xx (5 s, 20 s, 60 s) pelo `retry` do TanStack.
- **`render.yaml`** (três commits sozinhos): serviço `manto-avisos` (starter, `rootDir`, sem disco,
  healthcheck); `healthCheckPath: /` no frontend (quita a dívida 22); `buildFilter.ignoredPaths` no
  backend (docs, specs, frontend, servicos, .claude, .specify).
- **Regra**: a R-20 caiu (`DEVELOPMENT.md`, skill `manto-deploy`, `CLAUDE.md` §2); constituição
  **3.2.0** (Operação e Deploy, itens 1 e 1a).

**Banco.** `virtual_payment_inbox` (`id`, `received_at`, `body`, `secret_ok`, `claimed_at`,
`attempts`, `error`, `drained_at`, `notification_id` FK `SET NULL`, `alerted_at`), índice parcial nas
não drenadas. Detalhe em `docs/01` §2.10.2.

**RBAC.** Nenhum papel novo. A rota do receptor é pública com segredo no caminho (mesma regra da 310);
`/health*` públicas sem dado (`docs/01` §4.3).

**Verificação.** `verify_340.py` **64/64** contra o `manto_340` (dump de 10/11; o `manto_local` está na
migration do CRM 334): receptor como WSGI (segredo atual/anterior/vencido, 413 com e sem tamanho,
429 com XFF forjado, teto de recusas, banco fora 400, log sem segredo, exceção inesperada 400, saúde),
dreno pela regra da 310
(venda com evento e e-mail, duplicado, dois drenos concorrentes, caixa antes da expiração, retorno
forjado), sino de linha parada, thread conferida **no código** (sem subir `create_app()` sem a trava),
`render.yaml` e o `startCommand` do receptor pelo parser real do gunicorn. Contra `dc78c788` (antes do
núcleo): 16 BLOQUEADO, 8 FALHA. Regressão contra o mesmo banco: `verify_310` 652/652 (a primeira rodada
deu 23 falhas pelo usuário "outro" sorteado — ver Pegadinhas; repetida, verde), `verify_205` 137/138 e
`verify_304` 23/27 com as **mesmas** falhas da `main` pura no mesmo banco (dado do espelho: campanha de
produção pausada e com preço novo). `ruff` limpo nos arquivos novos e sem aviso novo nos tocados;
`npm run typecheck` limpo; `validar_startcommand.py` verde. Tela: `/v/pedido/<token>` em 375×812 com o
backend parado — o `POST …/retorno` falhou duas vezes, passou na terceira com o backend de volta e a
página saiu de "Pedido não encontrado" para "Confirmando o pagamento…" sozinha.

**Convergência (T031–T032).** O receptor só tratava erro do banco: qualquer outra exceção subia ao
gunicorn, que loga `Error handling request <URI>` — a URI carrega o segredo — e responde 500, que a
InfinitePay não reenvia. Agora `Receptor.__call__` captura tudo: 400 de corpo fixo e log só com o tipo
(cenário 8.4, que falhou antes da correção).

**Pegadinhas.**
- **O alocador do spec-kit propôs 337**: `create-new-feature.sh` lê `git branch -a` e descarta as
  linhas com `+` (branch em outro worktree); 337, 338 e 339 estavam em worktrees. A branch foi
  renomeada à mão para 340. Conferir o número contra `git branch -a` antes de seguir.
- **`verify_310` instável**: o usuário "outro" sai de `.first()` sem ordem; sendo Revendedor
  EducaManto, o guard da 078 devolve 403 em `/api/` pública e o cenário 32 em diante cai (dívida 206).
- **Primeiro deploy**: o Blueprint cria o `manto-avisos` no push. Confirmar no painel que a URL é
  `https://manto-avisos.onrender.com` **antes de ligar a loja**; se vier outra, trocar
  `AVISOS_BASE_URL`. Receptor no ar antes da migration do backend responde 400 (a operadora reenvia).
- **O backend ainda cai ~1 min** em push que mexe nele (equipe e reserva nova); só o dinheiro saiu do
  caminho. Tirar o disco é a dívida 202 (janeiro); "Pedido não encontrado" durante a troca é a 205; a
  conta de threads do validador é a 204.
- Saída sem deploy de código: `INFINITEPAY_AVISO_BASE_URL=https://app.mantoproducoes.com.br` no backend.

**Fora de escopo.** Tirar o disco (janeiro), preview environments, avisos da ClickSign e do Inter
(têm reconsulta própria), mudar qualquer regra da 310, limpeza periódica da caixa.

### 339 — Mudança no evento avisa o Casting, e o teto do cachê acompanha   (339-evento-mudou-avisa-casting · 2026-11-09 · migration `e339a7c1b2d4`)

> **EM PRODUÇÃO desde 10/11/2026 ~21h10 (deploy em lote)** (worktree `C:\tmp\mp339`). Nível 1. Migration
> `e339a7c1b2d4`, aditiva, sobre `d323b5a1c0e7` — 328/329/330/332–335/338 partem do mesmo head: quem entrar na
> `main` depois troca o `down_revision`. Detalhe: `specs/339-evento-mudou-avisa-casting/` (spec com as decisões
> D1–D5 e o clarify, plano, pesquisa R1–R9, `verify_339.py` 37/37 no `manto_339` depois do converge).

**O pedido.** O dono (09/11), com o evento 1423 (13/11, Star Wars) na mão: a Comercial trocou R&I → SHOW e (1) o
teto ficou o do orçamento de R&I (R$ 325) e ninguém do Casting nem do Ensaio soube; (2) o Superadmin salvou R$ 400
nas vagas, o Casting trocou o artista do Darth Vader e não conseguiu pôr os R$ 400 de novo; (3) o cliente tirou um
Stormtrooper, a vaga a mais ficou até o Superadmin removê-la à mão — e o título continuou com dois STORMTROOPERS no
sistema, no Google e no ensaio marcado em seguida.

**O que mudou.** Dois módulos puros novos. `app/calendar/teto_ops.py`: `teto_efetivo` (fonte única da trava de
`assign_role` e do `cache_cap_efetivo` da tela — antes eram dois `max` escritos à mão), o teto autorizado
(`event_roles.teto_autorizado*`, gravado só pelo Superadmin, só com artista e cachê > 0; o último valor dele manda)
e `recalcular_tetos_pelo_tipo` (a conta da criação com o show trocado). `app/calendar/titulo_ops.py`: contagem de
personagens com repetição, reconciliação título antigo × novo (vazia sai; ocupada ganha `sobrando_desde` e aviso),
`resolver_sobra`, ajuste de UMA ocorrência do título ao remover/acrescentar vaga, propagação aos ensaios futuros e
push ao Google depois do commit. Avisos: dois `kind` da 272 com `notifications.ciente_em` (faixa por pessoa,
separada do `read_at` do sino) e `POST /api/notificacoes/<id>/ciente`. A troca para SHOW pela plataforma passou a
mandar o e-mail do Ensaio que o sync já mandava.

**Decisões.** O teto autorizado fica fora do `cache_cap` porque o recálculo e o vínculo reescrevem o cap. O cachê
atual da pessoa segue como piso do teto efetivo (regra da 238) — é o autorizado que sobrevive à troca. A régua da
vaga a mais é "o que SAIU do título", não a comparação absoluta: vaga com grafia diferente do título nunca vira
"a mais". O sync deixou de apagar vaga com artista escalado (clarify de 09/11: marca e avisa). O Superadmin recebe
os avisos; o autor da mudança, não.

**Pegadinhas.** (1) Escrito como "a vaga sai → tira o nome do título", o FR-027 tiraria o nome duas vezes quando a
vaga sai *porque* o título já o perdeu — virou regra de contagem (só mexe se título e vagas ficaram desiguais na
direção certa); cenário 27b. (2) Vaga criada por `event_id` fica fora da coleção já carregada: recálculo e contagem
fazem `flush` + `expire(event, ["roles"])`. (3) No sync, falha na reconciliação usa SAVEPOINT: um `rollback()`
levaria junto o que outros eventos da rodada ainda não comitaram. (4) `assign_role` que remove a vaga pela sobra
devolve antes de ler a vaga (desanexada depois do commit). (5) Ordem: o verify foi escrito depois do núcleo (desvio
do Princípio VIII); compensado com mutação de duas regras, que derrubou os cenários 2, 3 e 27b. (6) O `manto_local`
estava preso na migration da 334: verificação no `manto_339`, restaurado do dump de 09/11 02h.

**Dados.** No `manto_339` (cópia de 09/11), o preenchimento da migration deu teto autorizado a 100 vagas (as com
cachê acima do cap, sem carrinho; 19 com carrinho ficaram de fora). O título do evento 1423 e do ensaio 1496 continuam com dois STORMTROOPERS: a 339
não corrige o passado — corrigir uma vez no Google Agenda. Dívidas 199–201 no `docs/05`.

**Converge (10/11, leitura independente).** Dez lacunas, nenhuma alta; seis corrigidas: a sobra que volta
depois de resolvida avisa de novo (o carimbo da marca entra na chave); troca de tipo feita direto no
Google recalcula o teto e avisa pelo sync, sem a parte destrutiva; o piso do cachê salvo vale só para a
mesma pessoa (antes, na troca direta A→B, o B herdava o valor acima do limite de A); no cancelado a vaga
marcada não sai e o cancelamento limpa a marca; o "Editar" que tira a vaga marcada fecha a sobra; a faixa
mostra a grafia da vaga e as ocupadas de agora. Mais duas vistas antes (sobra resolvida quando o título
volta a pedir; autor no handler Jinja). Quatro aceitas com motivo no `tasks.md` (T049–T052). Verify
37/37; mutação de duas regras derrubou os cenários 33 e 36.

### 338 — Comissão do vendedor e lucro real no EducaManto   (338-comissao-vendedor-educamanto · 2026-11-06 · migration `d338c5a9e2b1`)

> **EM PRODUÇÃO desde 10/11/2026 ~21h10 (deploy em lote)** (worktree `C:\tmp\mp338`). Nível 1 (Financeiro +
> Agenda + migration aditiva, quatro colunas anuláveis sobre `d323b5a1c0e7`). Detalhe:
> `specs/338-comissao-vendedor-educamanto/` (spec, plano, research, verify).

**O pedido.** A conferência das comissões do Gabriel no repasse de 05/11 (06/11): R$ 1.012,50 do Jundiaí Shopping
e R$ 190,00 do Colégio Santo Américo, 5% de (venda − cachês). A Thaís tinha posto R$ 1.500 no campo "Comissão do
vendedor" da calculadora (orçamento nº 34, 14/08 — fecha em exatamente R$ 44.800, a venda), mas o valor ficou só no
orçamento: não virou comissão dela e entrou como lucro na base do Gabriel. O dono: "esses 1.500 vão direto para a
pessoa… é como se fosse um BV, só que interno… não entra como lucro… é uma comissão de uma fonte diferente", e a
regra calculada no sistema, com conferência pelo chat antes do repasse.

**Decisões do dono.** A comissão do vendedor entra no ciclo do **mês do evento**; o **imposto da nota sai** da base do
responsável; no **cancelado**, a do vendedor fica **proporcional ao retido**. Quem recebe é o vendedor do evento.

**O que mudou.** Base do responsável = venda − BV − cachês − gastos extras aprovados (dias vivos, fora a devolução) −
comissão do vendedor − imposto (`custo_da_base_educamanto` + `_imposto_da_base`; alíquota da DRE, que mudou de
`routes.py` para `comissoes_ops.py`). `calendar_events.educamanto_seller_commission` (card Comercial, campo de
venda do principal) gera a linha `commission_payments.source = 'vendedor_educamanto'`: duas **trilhas** no mesmo
evento, cada uma com sua sincronização (`_sync_commission_payment` virou a casca das duas) e sua reconciliação
(`reconciliar_comissao_do_cancelado(…, fonte=)`). O cancelamento congela o vendedor e o valor
(`event_cancellations.educamanto_seller_*`); DRE, comissão prevista, totais e painel de cancelados somam as duas.
Detalhe: KPI "Comissão" só da trilha do evento, com o nome de quem recebe; card "Comissão do vendedor" ao lado.
Comissões e Planilha rotulam a linha.

**Pegadinhas.** (1) Sem a coluna `source`, `_comissao_existente` pegaria a linha do vendedor como "a linha do
evento" e a sincronização — que roda a cada abertura de Comissões e da Planilha — a sobrescreveria; e a
reconciliação da 306 dá alvo 0 a quem não está nos alvos, então o ato zeraria o vendedor. (2) `comissao_exibida_do_evento`
somava toda linha viva: o detalhe mostraria responsável + vendedor num número só. (3) O imposto depende da venda,
que a correção do cancelado muda: o `commission_cost` congela cachês + gastos + vendedor, e o imposto é refeito pela
venda congelada — só no ato da regra nova (`educamanto_seller_commission` gravado, 0,00 sem vendedor; o antigo
fica `NULL` e não ganha imposto retroativo). (4) O `manto_local` estava na migration do CRM (`d334b2c4e6f8`, sem
push) e parado em 20/10: o verify rodou num espelho próprio, `manto_338` (dump de produção de 06/11 02:00).

**Verificação.** `verify_338.py` 12/12 contra o `manto_338` (inclui o 403 do Casting que deve sair, a comissão comum
inalterada em 200 eventos, o cancelamento com 50% retido e a troca de vendedor no cancelado); `npm run typecheck`
limpo; `ruff check` limpo nos arquivos novos (os avisos de `routes.py`/`models.py` já estavam na `main`). Tela aberta
(backend e Vite da worktree, Google dublado): no Jundiaí Shopping do espelho, vendedor Thaís + R$ 1.500 no card →
"Comissão R$ 771,82 · Gabriel Lara" e "Comissão do vendedor R$ 1.500,00 · Thays"; Comissões de setembro rotula a
linha; Planilha de 05/11: Gabriel R$ 832,83, Thaís + R$ 1.500. Achados da tela: com seis cards numa linha os valores
estouravam o card (75 px) — com a comissão do vendedor o "Resultado" vai a três por linha. O `verify_306.py` contra
o espelho: as únicas diferenças "main × branch" são os dois EducaManto (as pretendidas); as mutações 14b e 20 já
falham com o código da `main` (a mutação compara com o de antes da 306); a soma de um zero `0,00` mudava o expoente
da DRE dos meses sem comissão do vendedor (corrigido: o zero da 338 não tem casas e só soma quando há valor).
**Pegadinha do verify**: abrir Comissões pela API (`_resync_pending_commissions`) com o responsável de Configurações
trocado pelo descartável passou as comissões EducaManto reais do espelho a ele, e a limpeza as apagou — o cenário lê
as entradas pela função e a limpeza confere que as linhas reais do responsável ficaram intactas. Depois do deploy,
correção do dado pela tela: no Jundiaí Shopping, vendedor Thaís e R$ 1.500.

### 337 — Filtro "Sem foto" no Banco de Figurinos   (337-figurino-sem-foto · 2026-11-05 · sem migration)

> **EM PRODUÇÃO desde 10/11/2026 ~21h10 (deploy em lote)**. Nível 2 (Figurino, só tela). Detalhe: `specs/337-figurino-sem-foto/spec.md`.

**O pedido.** O dono (05/11): as fichas que a Lucimara pede pelo WhatsApp sobem com a foto tirada do
catálogo; quando o personagem não está lá, sobem sem foto, e isso tem de ser uma pendência filtrável.

**O que mudou.** `FigurinoListPage`: botão "Sem foto" com contador, filtro em `?sem_foto=1` (`replace`).
"Sem foto" é `photo_url` nulo no `GET /api/figurino`, que já cai no `thumbnail_url` do Drive — nenhum
contrato muda.

**Pegadinha.** As fotos do "Elenco individual" do catálogo público (`CatalogCharacter.photo_url`) davam 404
em produção no dia (Bob Esponja, Fadas, Presente Natalino): o "print do catálogo" do personagem teve de
sair das fotos da galeria do item, recortadas. Não é desta feature; fica registrado para quem for atrás.

### 336 — Buscar o evento por data no vínculo da tag NFC   (336-busca-evento-tag-nfc · 2026-11-05 · sem migration)

> **EM PRODUÇÃO desde 05/11/2026 ~10h30 (deploy avulso, a pedido do dono, em horário de expediente)**. Nível 2 (Agenda + tela de tags, sem migration). Detalhe:
> `specs/336-busca-evento-tag-nfc/spec.md`.

**O pedido.** O dono (05/11): vincular evento à tag NFC é difícil; a busca mostra a cliente mas não a data,
e a "mini foto" aparece bugada. Quer buscar por data, cliente ou título e ver nome e data do evento.

**O que mudou.** `search_events` (`app/calendar/event_ops.py`) lê o termo como data (`_search_date`:
`dd/mm`, `dd/mm/aa`, `dd/mm/aaaa`, `aaaa-mm-dd`) e, se for, filtra só pelo dia do evento (sem ano: dia/mês
em qualquer ano). `AssociarDialog`: título na 1ª linha, "dia da semana, data · hora · cliente" na 2ª,
calendarinho dia/mês como miniatura.

**Pegadinha.** A data já estava no rótulo (`título — data`), mas o título longo a empurrava para fora do
`truncate`; a miniatura "estranha" era o `AvatarThumb` tirando iniciais de "(R&I) …" e de emoji. Sem desviar a
busca por data, "07/11" viraria dígitos "0711" e casaria telefone. A busca por data vale também na agenda, no
vínculo de ensaio e no Pix (mesma rota); o desenho das opções lá não mudou.

### 331 — O que ficou em aberto vem para o mês atual da Planilha de Pagamentos   (331-atrasados-na-planilha · 2026-11-03 · sem migration)

> **EM PRODUÇÃO desde 03/11/2026 ~20h (deploy em lote)**. Nível 2 (Financeiro, sem migration). Detalhe:
> `specs/331-atrasados-na-planilha/spec.md`.

**O pedido.** O dono (03/11): a planilha é por mês, mas o evento do dia 30 só se paga no mês seguinte, e há
coisas atrasadas de meses para trás ("no mês 8 tem pendente um pagamento para o Roberto Mantovani"). Quer
que o pendente passe para o mês seguinte, ainda pendente, com aviso e o dia certo, para o Superadmin e o
Financeiro não voltarem todo mês; e a soma do que está "No banco" não pode ficar espalhada em dois meses.
Antes de codar pediu a análise de impacto no balanço; aprovou a proposta com os dois padrões dela.

**O que mudou.**
- `app/financeiro/atrasados_ops.py` (novo): `itens_em_aberto_anteriores` monta, com os `_build_*` da própria
  planilha, o que está Não pago ou No banco e vencido nas planilhas de `PLANILHA_ATRASADOS_DESDE`
  (`app/constants.py`, maio/2026) até o mês passado, e marca `de_mes_anterior`, `mes_origem` e `dias_em_atraso`.
- `routes.py`: os filtros de cachê, gasto e BV da planilha viraram funções (`_pagamentos_roles_entre`,
  `_pagamentos_gastos_entre`, `_pagamentos_bvs_entre`), usadas pelo mês na API e pelo atraso. O Jinja não muda.
- `GET /api/financeiro/pagamentos`: só no mês de hoje, soma esses itens aos do mês e aos totais;
  `totals.anteriores`, `mes_atual` e `atrasados_desde` sempre. CSV do mês atual com os cachês de antes.
- Tela: etiqueta vermelha "De outubro · há 14 dias", cartão-filtro "De meses anteriores", título "Itens de
  novembro de 2026 e de meses anteriores", e no mês passado a faixa "N itens em aberto deste mês também
  aparecem na planilha de novembro de 2026." com "Ver novembro de 2026".

**Decisões.** A tela traz o item; o banco não muda. A DRE soma cada custo pela data de origem (cachê e BV
pelo evento, salário pelo `month_ref`, gasto pela `expense_date`), e mover a data levaria o custo de um mês
para outro; o salário não pago é apagado e regerado quando o mês é aberto. Por isso o atraso só lê e
nunca chama os `ensure_*` dos meses passados. Pertence a um mês o que aparece na planilha dele (a comissão
pelo mês do repasse). Só o mês de hoje recebe, e de mês anterior só o vencido (`is_future` fica). O corte
em maio/2026 é a primeira planilha com pagamento marcado: antes dela há salários "não pagos" de janeiro e
abril (R$ 104.600,00) que alguém gerou ao abrir esses meses, e comissões de ciclos que nunca passaram pela
planilha (dívida 187). Data de pagamento de cachê, gasto e BV ficou de fora (migration; dívida 186).

**Verificação.** `verify_331.py` 10/10 contra o `manto_local` (espelho de 30/10, relógio de 03/11), e 4/10
antes do núcleo pelos motivos certos. No espelho, novembro traz 126 itens de antes, R$ 134.390,09: 92
cachês de setembro e outubro, 29 salários (o do Roberto de 20/08 é R$ 1.856,36, o líquido dos R$ 12.500,00
depois de R$ 10.643,64 em adiantamentos), 3 comissões da Thays (repasses de maio, junho e outubro) e 2
contas de outubro. Os 126 são os mesmos itens dos meses deles; nada antes de maio entra; abrir novembro
não grava nada nos meses anteriores e a DRE de outubro sai igual; pagar um cachê de outubro por novembro
grava e o tira de novembro. Typecheck das três SPAs e `ruff` limpos. Tela aberta no worktree (Flask 5331,
Vite 5731) em 1440 px e 375 px, sem rolagem lateral; filtro, faixa de outubro e atalho conferidos.

**Pegadinhas.** O verify lê os meses passados ANTES do atual: abrir um mês regera os salários não pagos
dele com id novo (dívida 188). O item de comissão de maio diz "Comissões 04/2026" e leva "De maio": o ciclo
de abril se paga no repasse de 05/05, que é da planilha de maio.

### 327 — O coordenador vê o nome da cliente depois de aceitar   (327-cliente-para-coordenador · 2026-11-03 · sem migration)

> **EM PRODUÇÃO desde 03/11/2026 ~20h (deploy em lote)**. Nível 2 (ajuste num domínio, sem migration). Detalhe: `specs/327-cliente-para-coordenador/spec.md`.

**O pedido.** O dono (03/11): "Preciso mostrar apenas o nome do contratante para os coordenadores do evento. Após
aceitarem eles têm essa informação lá." Até aqui o portal não mostrava nada da cliente a ninguém.

**O que mudou.**
- Backend: `portal_ops._cliente_para_o_coordenador` (lote) e a chave `cliente` em `_role_summary`; `get_agenda` só
  passa os próximos eventos. A regra: cargo Coordenador (`_e_cargo_de_coordenador`, o mesmo teste de
  `is_event_coordinator`) **e** `invite_status == "accepted"`. Nome por `vendas_ops.contratante_name`; sem cliente no
  dia, o do principal (`group_leader_id`).
- Frontend: `PortalRole.cliente?` e a linha "Cliente: <nome>" no `RoleCard` da Agenda. Quem decide se a linha existe
  é o servidor.

**Decisões.** Convite **nunca enviado** não conta como aceite, ao pé da letra do pedido ("após aceitarem"); no espelho
há 1 cargo futuro de coordenador assim. Histórico, ficha de figurino e e-mail de convite ficam sem a cliente. A
palavra na tela é "Cliente", do glossário (§XV: "a cliente", a contratante do evento).

**Verificação.** `verify_327.py` 14/14; 9/14 no código antigo. `verify_302.py` 22/22. `npm run typecheck` e `ruff`
limpos. Tela aberta no portal local em 375 px, antes e depois de "Aceitar".

**Pegadinhas.** A chave do lote é a **escalação**, não o evento: quem coordena (aceito) e tem personagem pendente no
mesmo evento veria o nome no cartão do convite. O dia agrupado quase nunca tem cliente próprio (1 de 22 no espelho):
sem cair no principal, o coordenador do segundo dia não veria nada. O `selectinload` das relações reaproveita os
eventos já no mapa de identidade sem SQL a mais por evento (cenário 13 mede); o verify roda as requisições fora do
`app_context` justamente para o many-to-one `EventClient.client` não sair do mapa e esconder um N+1.

### 326 — Novo evento: o nome da cliente fica, o telefone tem máscara e o orçamento se vincula na tela   (326-novo-evento-cliente-e-orcamento · 2026-10-30 · sem migration)

> **EM PRODUÇÃO desde 03/11/2026 ~20h (deploy em lote)**. Nível 2 (só o app interno; nenhum endpoint novo nem alterado). Detalhe:
> `specs/326-novo-evento-cliente-e-orcamento/spec.md`.

**O pedido.** O dono, criando um evento em 30/10: o nome digitado na busca de cliente sumia ao clicar em "Cadastrar
nova cliente"; o telefone não tinha máscara; e, lembrando no meio do cadastro que havia um orçamento, não havia como
vinculá-lo dali — só entrando pelo "Criar evento" do histórico.

**Por que o nome sumia.** A busca (`ClientPicker`) e o cadastro rápido guardavam o texto em estados separados, e o
cadastro só nascia preenchido pelo formulário da cliente (298). Agora o botão leva o que está na busca: nome, ou telefone
quando o texto é número.

**Máscara.** `mascaraTelefone` nasceu em `@manto/ui`, não no app: o público já tem a sua (`maskPhone`, com o DDI num
seletor à parte), e o interno tem dois cadastros com o mesmo campo cru (cadastro rápido do Novo evento e "Nova cliente"
de `/clientes`). O "Nova cliente" diz "Com DDI se for de fora do Brasil": por isso a máscara não corta em 11 dígitos —
com `+` ou acima de 11 dígitos vira número com DDI, que o `normalize_phone` do servidor já aceita (10 a 13 dígitos). De
brinde, o `phone_display` da ficha passa a nascer formatado (o servidor grava o que veio digitado).

**Decisões do bloco Orçamento.**
- **O endereço continua sendo o estado** (`?orcamento_id=`, com `replace`): é a mesma porta do histórico, o pré-fill de
  sempre roda sem remontar a tela, e nada foi duplicado.
- **O que a pessoa digitou fica.** O pré-fill da 152 escrevia em tudo; vinculando no meio do cadastro ele apagaria o
  local, a data ou o valor já digitados (Princípio V). Cada campo só é preenchido se não foi alterado à mão
  (`getFieldState().isDirty`). O que o orçamento anterior preencheu não conta como alterado (`setValue` sem
  `shouldDirty`) e é trocado pelo novo; o que o formulário da cliente (298) preencheu conta (`shouldDirty: true`) e fica.
  O RHF 7.82 calcula `dirtyFields` mesmo sem assinatura do `formState`.
- **Elenco junta por nome, não substitui.** O servidor casa o teto do cachê por POSIÇÃO com os personagens do orçamento
  (`_create_roles_from_input`), então o do orçamento vem primeiro e na ordem dele; quem já estava na lista com o mesmo
  nome (sem acento, sem caixa) leva talento, figurino e cachê; o que o orçamento anterior trouxe sai; o digitado que este
  não tem vai para o fim, como linha acrescentada à mão (sem teto, como sempre). O elenco é calculado do estado do render,
  nunca num updater do `setCharacters`: o StrictMode chama o updater duas vezes e o ref de "quem veio do orçamento"
  sairia errado.
- **Orçamento que já virou evento vivo é recusado no bloco**, com link para o evento: a criação responderia 409 (regra
  1:1 da 273) só no Salvar, depois de tudo digitado. Trocar ou desvincular limpa quem recebe o BV e o PIX, como na aba
  Comercial (o BV iria para a pessoa do orçamento anterior). Os verbos são os da aba Comercial: Trocar, Desvincular.
- Os botões de duração moraram num cartão depois de "Dados do evento"; foram para dentro do bloco, ao lado do orçamento
  que os define.

**Verificação.** `verify_326.py` 6/6 contra o `manto_local`: Comercial e Superadmin leem histórico, pré-fill e opções;
Financeiro e Casting levam 403 nos dois endpoints do bloco (o cenário que deve falhar se o gate vazar); orçamento ocupado
traz `event_id` no histórico e a criação com ele é recusada com 409 sem gravar evento; telefone mascarado (`(11) …`,
`+55 (21) …`, `+351 …`) grava os dígitos canônicos. Tela aberta no Browser pane (backend com o Google dublado, usuário
Comercial descartável): nome levado ao cadastro, máscara em celular/fixo/exterior e ao apagar, vínculo com local e valor
digitados preservados, elenco juntado, troca, recusa do ocupado, desvincular e a entrada antiga pelo histórico.
`npm run typecheck` limpo nas três SPAs.

### 324 — Configuração de Preços legível   (324-config-precos-legivel · 2026-10-30 · sem migration)

> **EM PRODUÇÃO desde 03/11/2026 ~20h (deploy em lote)**. Nível 2 (só tela, um domínio). Detalhe: `specs/324-config-precos-legivel/spec.md`.

**O pedido.** O dono (30/10): a página "está toda meio mal formatada e mal escrita" e "difícil de entender o que é
o quê"; mudar só a visualização. Perguntou se o casting a vê: **não** — menu e API (`_require_superadmin()` em
`orcamento_read.py`/`orcamento_write.py`) são só do Superadmin.

**O que mudou.** `OrcamentoConfigPrecosPage.tsx` reescrita em oito seções com título e frase explicativa, cartão
"Como a calculadora monta o preço", atalhos por seção e "Salvar configurações" numa barra fixa. Chaves técnicas
(`cara_limpa|true|false`, `afsp_divisor`, `ashow_min_km`, variantes `false/true/none/show/cantor`) viram rótulos
com explicação e exemplo. O caminhão de cenografia (`transporte.caminhao_sp`) aparece na seção EducaManto, onde é
usado. `PriceTable` ganhou `hint`/`key`/`acao`; "Remover" (especial) e "Tirar" (cachê próprio da data especial) vão
para a linha com `ConfirmDialog`. `DatasEspeciaisCard` e `ProdutosConfigCard`: textos (Princípio XV), `htmlFor`,
botões de tipo da vaga com `flex-wrap`.

**Pegadinhas.** (1) O `sr-only` do cabeçalho "Ações" é `position:absolute`; sem `relative` no `th` ele escapa do
`overflow-x-auto` da tabela e alargou a página para 691px num celular de 375. (2) Em `xl` (1280 − 256 de menu) duas
colunas de tabela de quatro durações estouram o cartão; a grade de duas colunas ficou para `2xl`.

**Achado fora do escopo.** "Adicionar personagem" grava na hora e troca a tabela da tela pela do servidor,
descartando alterações não salvas (comportamento de antes). A tela agora avisa; corrigir é outra entrada.

**Verificação.** Sem verify (backend intocado). Browser pane contra o `manto_local`: salvar sem mudar nada deixa
`GET /api/orcamento/settings` idêntico; dois campos de transporte alterados gravam nas chaves certas e voltam;
diálogo de remoção cancela sem chamar a API; sem rolagem horizontal a 320/375/1440px. `npm run typecheck` limpo.

### 239c — O coordenador escolhido na criação vale também com orçamento   (239c-coordenador-pre-escalado-com-orcamento · 2026-10-30 · sem migration)

> **EM PRODUÇÃO desde 03/11/2026 ~20h (deploy em lote)**. Nível 2 (hotfix da 239). Detalhe: `specs/239c-coordenador-pre-escalado-com-orcamento/spec.md`.

**O pedido.** O dono (30/10): a Thays vendeu o evento 1432 (`(R&I) MICKEY - TRADICIONAL`, 20/12) com a Miminha
como coordenadora pré-escalada, e o evento nasceu com a vaga aberta.

**Causa.** `_apply_default_roles` só aplicava `coordinator_talent_id` sem orçamento (`came_from_orcamento`). Trava
herdada da 152, quando a vaga do orçamento vinha em `characters`; a 239 moveu a vaga para o servidor e manteve a
trava (a entrada da 239 a registra). O campo aparece na tela em qualquer caso: a escolha sumia sem aviso e sem
convite (233). A edição sempre aplicou a escolha.

**O que mudou.** A escolha ocupa a primeira vaga de Coordenador aberta (a do orçamento mantém o teto e a marca do
sistema e ganha `escalado_pelo_comercial`); sem vaga aberta, nasce uma, como antes. Entra em `assigned_now`:
convite e aviso de conflito. Parâmetro `came_from_orcamento` removido.

**Verificação.** `verify_239c.py` 7/7 (cenários 1–3 falham no código antigo); `verify_322.py` 29/29.
### 335 — Linha do tempo da ficha e funil das conversas   (335-crm-linha-do-tempo · 2026-11-06 · sem migration)

> **EM PRODUÇÃO desde 16/11/2026 ~22h10 (deploy em lote)**, desligado até o dono preencher as chaves no Render — branch `335-crm-linha-do-tempo`, feita **sobre a `334-crm-origem-do-anuncio`** (325 → 328 → 330
> → 332 → 333 → 334 → 335; nenhuma está na `main`, por decisão do dono). Nível 1. Detalhe:
> `specs/335-crm-linha-do-tempo/`.

**O pedido.** O dono disse "começar a 3c" (04/11) e "bora seguir" (06/11): a ficha única com a história da cliente e o
funil derivado dos fatos, sem cartão para arrastar (a lição da 021). Decisões do dono (06/11, todas pela recomendada):
- o funil é uma **tela nova no Comercial**, com o acesso das Conversas;
- conta **quem chegou no período** e até onde chegou (a taxa de conversão de verdade);
- divide **por vendedor**, e todos veem todos;
- a ficha mostra **só os marcos**, cada um com o link; a conversa continua nas Conversas.

**O que mudou.**
- **Funil** (`funil_ops`, `GET /api/conversas/funil` e `/funil/parados`): a coorte é a das conversas cujo primeiro
  contato (a primeira mensagem dela ou o primeiro contato pelo anúncio) caiu no período, em datas de São Paulo. Cada
  uma fica na etapa mais avançada que alcançou depois desse contato: Chegou → Orçamento enviado → Formulário → Evento
  fechado → Pagou → Avaliou. Filtros de canal e campanha, divisão por vendedor, campanha ou canal, e a lista de quem
  parou em cada etapa (até 200), com "Abrir conversa".
- **Linha do tempo** (`linha_do_tempo_ops`, `GET /api/clientes/<id>/linha-do-tempo`): entrada, primeiro contato de cada
  conversa, anúncios, orçamentos (um por orçamento, no primeiro envio), formulários, eventos vivos, pagamentos (a hora
  do PIX quando há) e avaliações; os links de conversa e de orçamento só para Comercial e Superadmin.
- **Tela**: `/funil` ("Funil" no menu Comercial, só com as Conversas ligadas) e o cartão "Linha do tempo" na ficha.

**Decisões e pegadinhas.**
- **A etapa mais avançada puxa as anteriores.** Com etapas independentes, o funil cresceria de "Orçamento" para
  "Evento" sempre que o orçamento fosse pelo celular (coexistência). "Parou em" é ter a etapa mais avançada ali.
- **Primeiro contato não é o `created_at` da conversa**: na virada (Fase 4) o histórico de seis meses chega de uma vez,
  e todas as conversas nasceriam no mesmo dia.
- **Só o fato depois do primeiro contato faz andar**: a cliente antiga que volta por uma conversa nova não chega
  "fechada".
- **O principal do grupo só vale vivo** (convergência): o pagamento do principal cancelado não leva o satélite a
  "Pagou".
- **O orçamento conta pelo envio**, no funil e na linha do tempo (convergência): a hora do cálculo não é a hora em que
  a cliente recebeu.
- **O filtro de campanha volta para "Todas"** quando o período ou o canal muda (convergência): a campanha escolhida
  podia sumir da lista e zerar o funil com o seletor mostrando "Todas".
- **No celular a barra ocupa a linha inteira** (achado na tela): com a coluna do número automática, o trilho de cada
  etapa tinha uma largura e a comparação mentia; depois, com colunas fixas, ficou com 38 px.
- Sem dinheiro no funil: o valor fica no Dashboard Comercial, com o acesso dele.

**Verificação.**
- `verify_335.py` deu **9/9** contra o `manto_local`, com zero escapes. As contagens do funil são conferidas pela
  diferença para a leitura de antes de semear (o `manto_local` pode ter outras conversas) e as porcentagens no recorte
  da campanha de teste. Cobre a virada do dia em São Paulo (23 h da véspera fora, 00h30 do 1º dia dentro), a ficha do
  Kommo, a hora do PIX, o grupo, o cancelado com pagamento e avaliação e o período padrão. Dois cenários **devem**
  falhar: o acesso (Financeiro sem os links; Casting 403; Financeiro e Casting fora do funil) e o período e os filtros
  inválidos (422 com o campo).
- `verify_334` 12/12, `verify_333` 15/15, `verify_332` 17/17, `verify_330` 29/29, `verify_328` 24/24 e `verify_325` 22/22.
- `ruff` limpo nos arquivos tocados; `npm run typecheck` limpo.
- Tela pela worktree (backend 5338, Vite 5339) em desktop e 375×812: o funil com as contagens, "Pararam em", a tabela
  por vendedor e a linha do tempo da ficha, sem rolagem horizontal no celular. Os ajustes da convergência na tela (o
  filtro que volta para "Todas", o funil apagado enquanto atualiza e os textos de erro) passaram pelo `typecheck`, sem
  nova volta na tela.

**Convergência.** O `/speckit-converge` foi feito por um revisor independente, só de leitura: **9 achados** (0
críticos, 0 altos, 1 médio e 8 baixos), fechados ou aceitos em T013–T021.

**Para publicar.** Merge na ordem 325 → 328 → 330 → 332 → 333 → 334 → 335. Nada a configurar: o Funil aparece com as
Conversas ligadas.

### 334 — De qual anúncio veio cada cliente   (334-crm-origem-do-anuncio · 2026-11-04 · migration `d334b2c4e6f8`)

> **EM PRODUÇÃO desde 16/11/2026 ~22h10 (deploy em lote)**, desligado até o dono preencher as chaves no Render — branch `334-crm-origem-do-anuncio`, feita **sobre a `333-crm-orcamento-na-conversa`** (325 → 328
> → 330 → 332 → 333 → 334; nenhuma está na `main`, por decisão do dono). Nível 1. Detalhe:
> `specs/334-crm-origem-do-anuncio/`.

**O pedido.** O dono disse "começar a 3b" (04/11): ver de qual campanha cada cliente veio, o motivo número um do CRM
próprio. Quem clica num anúncio "clique para o WhatsApp" (ou abre o Direct pelo anúncio) chega com o `referral` no
aviso da Meta, mas só com o id e o título do anúncio. Decisões do dono:
- a campanha **é perguntada à Meta** pelo id do anúncio; até a permissão `ads_read` existir, fica só o anúncio, e a
  campanha chega sozinha depois;
- a ficha guarda **o anúncio mais antigo e o mais recente** ("para campanhas de repescagem, por exemplo");
- quem chega sem anúncio ganha **o canal** como origem ("WhatsApp"/"Instagram").

**O que mudou.**
- **Captura** (`anuncio_ops`, dentro da transação do aviso): `conversa_anuncios`, um por contato, com a chave do
  wamid/mid (ou `ref:{igsid}:{timestamp}` na abertura do Instagram sem mensagem, que agora cria a conversa).
- **Campanha**: `anuncios_meta`, um por anúncio. `consultar_pendentes` depois do commit de cada aviso; `reconsultar`
  na varredura, depois de 24 h, mais a propagação da campanha que ficou para trás. `meta_anuncios_client` usa o
  transporte e a trava do WhatsApp; `META_ANUNCIOS_TOKEN` (vazio usa o do WhatsApp).
- **Ficha**: `anuncio_origem_*` e `anuncio_recente_*`; a origem ("Anúncio do WhatsApp"/"do Instagram", `utm_source=meta`,
  `utm_medium=anuncio`, a campanha) só na ficha sem origem; o canal só na ficha criada agora pela conversa.
- **Desempenho**: o lead conta pela data em que a ficha entrou na base (o Kommo ou a criação), no horário de São Paulo;
  a coluna **Retornos** (com os eventos depois) por campanha.
- **Tela**: "Veio do anúncio “…” · campanha" sob o cabeçalho da conversa; Origem, Primeiro anúncio e Anúncio mais
  recente na ficha; Retornos no Desempenho.

**Decisões e pegadinhas.**
- **O "não existe" da Graph não é um só.** O anúncio apagado costuma voltar com o código 100/33, a mesma resposta do
  token sem acesso à conta de anúncios. Tratado como definitivo, todo anúncio capturado antes de a permissão chegar
  ficaria sem campanha para sempre; só o 404 e o 803 são definitivos (`docs/05` 195).
- **A consulta nunca entra na transação do aviso**: a Meta lenta não segura o aviso nem a linha travada, e a falha não
  devolve o aviso à fila. Claim por linha (`FOR UPDATE SKIP LOCKED`) com a marca `consultando`: o processo que morre no
  meio deixa a linha para a varredura.
- **A campanha que chega depois vai só às fichas que a 334 atribuiu** (`meta`/`anuncio`): a ficha do Kommo com
  campanha própria não muda.
- **Ficha "sem origem"** é sem `lead_origin`, sem `utm_source` e sem `utm_campaign`: o formulário e o Kommo ganham.
- **Fuso do Desempenho** (convergência): a janela e o `kommo_created_at` são de São Paulo, e o `created_at` e o momento
  do contato são UTC. Sem converter, o lead das 21 h às 24 h caía no dia seguinte.
- **A abertura do Instagram sem mensagem** cria uma conversa sem horário: aparece no fim da primeira página da lista,
  não nas seguintes, até a cliente escrever (`docs/05` 196).
- **De passagem**: o `verify_328` cenário 11 só passava depois das 14 h (a espera ficava às 13h44 de hoje); agora é
  independente da hora.

**Verificação.**
- `verify_334.py` deu **12/12** contra o `manto_local`, com zero escapes. A consulta é dublê, conta as chamadas e confere
  o token. Dois cenários **devem** falhar: a recusa (100/33, a varredura no dia seguinte e o 404 definitivo) e a trava e
  a falta de token (o anúncio espera e sai na primeira consulta liberada).
- `verify_333` 15/15, `verify_332` 17/17, `verify_330` 29/29, `verify_328` 24/24, `verify_325` 22/22 e `verify_256`
  12/12 (a data do lead mudou).
- `ruff` limpo nos arquivos tocados; `npm run typecheck` limpo.
- Tela pela worktree (backend 5336, Vite 5337) em desktop e 375×812: a linha do anúncio na conversa (WhatsApp e
  Instagram), a origem na ficha e os Retornos no Desempenho, sem rolagem horizontal no celular.

**Convergência.** O `/speckit-converge` foi feito por um revisor independente, só de leitura: **9 achados** (0
críticos, 0 altos, 2 médios e 7 baixos), fechados ou aceitos em T016–T023.

**Para publicar.** Merge na ordem 325 → 328 → 330 → 332 → 333 → 334. Depois, dar `ads_read` ao usuário do sistema (ou
um token próprio no `META_ANUNCIOS_TOKEN`) e conferir o log `[anuncios]` e a campanha numa ficha nova (`docs/05` 194).

### 333 — Orçamento e formulário pela conversa   (333-crm-orcamento-na-conversa · 2026-11-03 · migration `c333e1a5b7d9`)

> **EM PRODUÇÃO desde 16/11/2026 ~22h10 (deploy em lote)**, desligado até o dono preencher as chaves no Render — branch `333-crm-orcamento-na-conversa`, feita **sobre a `332-crm-avisos-no-celular`** (325 → 328
> → 330 → 332 → 333; nenhuma está na `main`, por decisão do dono). Nível 1. Detalhe:
> `specs/333-crm-orcamento-na-conversa/`.

**O pedido.** O dono disse "começar a Fase 3" (03/11). O portão da fase é "um orçamento de verdade vai da conversa à
venda sem copiar e colar". Hoje o vendedor copia a mensagem do orçamento, cola no WhatsApp, baixa o PDF, anexa e, quando
a cliente fecha, cria o evento procurando a ficha de novo. Decisões do dono antes da spec:
- a Fase 3 em três fatias: **3a** orçamento e formulário (esta), **3b** origem do anúncio, **3c** linha do tempo da
  ficha e funil;
- a cliente recebe **a mensagem pronta e o PDF** logo depois;
- o vendedor manda **dos dois lugares**: na tela do orçamento ("Enviar na conversa") e dentro da conversa ("Enviar
  orçamento", entre os recentes);
- conversa sem ficha **cria a ficha na hora** (WhatsApp: telefone e nome; Instagram: escolher ou informar o telefone).

**O que mudou.**
- **Envio do orçamento** (`costura_ops.enviar_orcamento`): pré-condições antes de tudo, a ficha, o registro em
  `orcamento_envios`, cada parte da mensagem pelo `envio_ops.enviar_texto` e o PDF pelo `enviar_arquivo`, com as chaves
  `{chave}:n` e `{chave}:pdf`. Nada fala com a Meta fora do envio da conversa (trava, janela e "não entregue" de
  sempre).
- **Ficha** (`ficha_ops`): ligar, trocar e remover à mão, com `conversas.ficha_manual`. A regra "ficha pelo telefone"
  da 325 virou fonte única (`ficha_pelo_telefone`), também da ligação automática, que agora respeita a escolha manual.
- **Formulário**: `GET /api/conversas/<id>/formularios`, com o link curto e o texto pronto; a tela o insere no campo.
- **Orçamento**: `client_id`; `enviado_em` no histórico (o selo); `cliente` e `envios` no detalhe; `cliente` no
  pré-preenchimento do evento.
- **Tela**: "Ligar à ficha"/"Trocar ficha" no cabeçalho da conversa; "Enviar orçamento" e "Enviar formulário" na caixa;
  "Enviar na conversa" e "Envios na conversa" na tela do orçamento; o selo no histórico; a cliente no "Criar evento";
  "Conversa" no gráfico de clientes novos.

**Decisões e pegadinhas.**
- **Pré-condições antes de criar qualquer coisa.** Com a janela fechada, uma ficha nascida no envio recusado seria lixo
  na base. O `envio_ops` ganhou o `conferir_envio` público.
- **Uma chave por pedido**, com sufixo por parte: repetir refaz só o que faltou (queda no meio), e o PDF só é gerado se
  a parte dele ainda não saiu.
- **O nome da ficha nova** é o do orçamento **só se o orçamento ainda não é de ninguém**. Achado na conferência de
  tela: o orçamento da Ana reenviado para a conversa da Bruna criaria a ficha "Ana" com o telefone da Bruna.
- **Remover vínculo também é escolha manual.** Sem a `ficha_manual`, a próxima mensagem religaria a ficha errada pelo
  telefone.
- **O orçamento fica com a ficha do primeiro envio**; reenviar a outra conversa só registra o envio.
- **Sem endpoint novo para listar**: os recentes usam o `GET /api/orcamento/historico` (com `date_from`) e a escolha
  da conversa usa o `GET /api/conversas?busca=`.
- **`quote_ops.nome_do_pdf`**: o nome do PDF era montado dentro do endpoint de download; agora download e conversa usam
  o mesmo.

**Verificação.**
- `verify_333.py` deu **15/15** contra o `manto_local`, com zero escapes. A Meta é dublê e confere o que saiu: o texto
  igual à mensagem pronta, o `%PDF`, a ordem, as partes de até 1.000 bytes no Instagram, a queda no meio (só o PDF
  sai de novo) e "só o PDF". Três cenários **devem** falhar: janela fechada e trava (sem ficha nem registro),
  Casting e orçamento sem mensagem/telefone inválido.
- `verify_332` 17/17, `verify_330` 29/29, `verify_328` 24/24 e `verify_325` 22/22 (a ligação automática mudou).
- `ruff` limpo nos arquivos tocados; `npm run typecheck` limpo.
- Tela pela worktree (backend 5334, Vite 5335) em desktop e 375×812:
  - os dois envios, a ficha exigida no Instagram e a trava com o texto de cada canal;
  - o formulário no campo; ligar, remover e religar a ficha;
  - os envios na tela do orçamento, o selo e o evento com a cliente como Contratante;
  - sem rolagem horizontal no celular.
- Achado de passagem: a hora de criação no histórico de orçamentos sai em UTC como se fosse a de São Paulo, anterior à
  333 (`docs/05` 193).

**Convergência.** O `/speckit-converge` foi feito por um revisor independente, só de leitura: **18 achados** (0
críticos, 0 altos, 4 médios e 14 baixos), fechados em T020–T036.
- O texto do formulário saudava "Oi, (11)!" quando a ficha nascia sem nome (o telefone batizava a ficha).
- O PDF recusado pela Meta não tinha como sair de novo sem repetir a mensagem: nasceu **"Enviar só o PDF"**
  (`somente_pdf`). E a tela dizia "enviado" com o PDF recusado.
- A conferência dizia "fica ligado à ficha da conversa" para um orçamento que já era de outra ficha, e sugeria o
  nome desse orçamento no "Criar ficha". O histórico passou a trazer a `cliente` de cada linha.
- Erro da ficha que sumia quando a tela não pedia a escolha; o campo certo (`nome`/`telefone`) marcado; o texto do
  formulário velho por 5 min depois de trocar a ficha.
- A ficha nova sem `phone_display`; o número estrangeiro do WhatsApp ganhava "55"; a ficha do orçamento gravada
  sem condição (dois primeiros envios ao mesmo tempo); o id da primeira parte só no fim.
- O verify ganhou a queda no meio, o último envio no selo, a ficha batizada pelo telefone, o número estrangeiro e o
  `phone_display`.
- O botão "Trocar ficha" abre o diálogo com "Remover vínculo" (sem componente de menu na casa): a spec registra.
- **Fora do plano, mantido e registrado aqui**: `ficha_pelo_telefone` mudou de `aviso_ops` para `ficha_ops` (fonte
  única); `quote_ops.nome_do_pdf` (o download passou a usá-lo); 422 `chave_envio` quando a mesma chave chega para outra
  conversa ou outro orçamento; o corpo da ficha aceita `{"id"}` além de `{"client_id"}`.

### 332 — Avisos das Conversas no celular   (332-crm-avisos-no-celular · 2026-11-03 · migration `b332d5f7a9c1`)

> **EM PRODUÇÃO desde 16/11/2026 ~22h10 (deploy em lote)**, desligado até o dono preencher as chaves no Render — branch `332-crm-avisos-no-celular`, feita **sobre a `330-crm-instagram-direct`** (325 → 328 →
> 330 → 332; nenhuma está na `main`, por decisão do dono). Mesmo publicado, fica desligado até as duas chaves
> `WEB_PUSH_VAPID_*` (`docs/05` 190). Nível 1. Detalhe: `specs/332-crm-avisos-no-celular/`.

**O pedido.** O dono disse "começar a 2c" (03/11), a Fase 2c do plano do CRM próprio: o aviso no celular. Sem ele,
quem não está com a Plataforma aberta só sabe da cliente pelo app do WhatsApp/Instagram, e o Kommo continua
necessário. Duas decisões do dono antes da spec:
- toca a **mensagem nova da cliente** (para o responsável; sem responsável, para a equipe), o **alerta de 15 min** e a
  **transferência**;
- **a qualquer hora**: cada pessoa silencia no próprio celular. O alerta de 15 min continua só das 9h às 21h.

**O que mudou.**
- **App instalável**: `manifest.webmanifest`, `sw.js` e os ícones em `frontend/apps/internal/public/` (servidos na raiz
  pelo `server.js`, com `no-cache`); `index.html` com o manifesto, o `apple-touch-icon` e o `theme-color`. O service
  worker só mostra o aviso, abre a conversa ao tocar e registra a assinatura renovada: **sem cache de página**, para o
  deploy nunca prender a versão velha.
- **Registro do aparelho**: `push_assinaturas` (endpoint único, FK para `users`), `GET /api/push/chave` e
  `POST`/`DELETE /api/push/aparelhos` com `pode_conversas`. O painel "Avisos no celular" fica no cabeçalho da lista de
  Conversas, com os estados desligado, sem suporte, iPhone fora da Tela de Início, bloqueado, desativado e ativado.
- **Envio**: `app/push/webpush.py` (cifra e VAPID), `push_ops.despachar` (thread própria, depois do commit) e
  `entregar` (filtra quem ainda é da equipe, apaga o aparelho que sumiu, nunca levanta).
  - Mensagem nova: os processadores do aviso da Meta juntam num conjunto `chegadas` as conversas com mensagem da
    cliente, e `celular_ops.avisar_mensagens` avisa depois do commit.
  - Alerta e transferência: `equipe_ops`, depois do commit, para quem recebeu no sino.
- **Chaves**: `flask webpush-chaves` gera o par e imprime só no terminal; `WEB_PUSH_VAPID_*` vazias = desligado;
  `_suppress_push()` trava o local.

**Decisões e pegadinhas.**
- **Sem `pywebpush`.** Instalar a biblioteca baixaria pacote no `.venv` compartilhado e entraria no build do Render. A
  cifra (RFC 8291) e o token VAPID (RFC 8292) foram escritos sobre o `cryptography` e o `requests`.
- **O `cryptography` não estava no `requirements.txt`.** Ele só existia no `.venv`, instalado pela sessão da 329 (que
  o fixa para a NFS-e). O verify passava, e o primeiro deploy derrubaria o boot no `import`. A convergência pegou;
  agora está fixado `==46.0.7`, a mesma linha da 329. **Lição:** dependência "que já está na casa" se confere no
  `requirements.txt`, não no `.venv`. Cifra errada não dá
  erro em lugar nenhum (o aviso só não aparece), então o verify confere o **vetor oficial do RFC 8291 (apêndice A)**
  byte a byte.
- **O aviso nunca sai antes do commit** nem atrasa quem chamou: a transferência roda dentro da requisição, e o webhook
  não pode esperar o Google/Apple. Aviso perdido num deploy não volta; o sino e a lista continuam valendo.
- **Ordem depois do commit: perfil → celular → mídia.** O título do aviso do Instagram é o nome do perfil, e a mídia
  pode levar minutos.
- **`celular_ops`, não `avisos_ops`.** O plano previa `avisos_ops`, a um "s" do `aviso_ops` (o aviso da Meta).
- **O servidor faz POST no endereço que o navegador mandou.** Só os serviços de aviso conhecidos (Google, Mozilla,
  Microsoft, Apple), em https: senão o registro viraria um jeito de o servidor chamar um endereço interno (SSRF).
- **Ícone da casa**: a spec previa gerar um "M"; já existia o `app/static/apple-touch-icon-app.png` do Jinja, que foi
  redimensionado. `purpose: any` (o "M" encosta nas bordas e perderia as pontas num recorte circular).
- **`start_url: /`**, não `/conversas`: o manifesto vale para a Plataforma inteira, e o Casting que instalar não pode
  cair numa tela sem acesso.
- **O Browser pane não registra service worker** e nega a permissão de avisos. O `sw.js` foi provado por um harness
  Node com os eventos; falta tocar num celular de verdade (`docs/05` 191).

**Verificação.**
- `verify_332.py` deu **17/17** contra o `manto_local`, com zero escapes. O dublê fica no `requests.post` do
  `webpush`: um serviço de avisos falso confere o token VAPID (assinatura, `aud`, `exp`, `sub`) e os cabeçalhos e
  decifra cada aviso com a chave do aparelho de teste. Uma mutação (token de 25 h) derrubou 7 cenários. Três
  cenários **devem** falhar: Casting e registro inválido (endereço fora dos serviços de aviso, ponto fora da curva,
  aparelho do Casting gravado à força), ambiente travado e sem chaves.
- `verify_330` 29/29, `verify_328` 24/24 e `verify_325` 22/22.
- `ruff` limpo nos arquivos tocados (o `error_count` de `app/cli.py` é anterior); `npm run typecheck` limpo.
- Tela pela worktree (backend 5332 com Google dublado e chaves em memória, Vite 5333) em desktop e 375×812:
  - o botão de 44 px ao lado da busca (depois da convergência, com o ícone de celular);
  - os estados bloqueado, desativado (com "Ativar avisos") e iPhone fora da Tela de Início;
  - manifesto, ícones e `sw.js` servidos; sem rolagem horizontal no celular.
- Harness do `sw.js`: 5/5 (aviso, aviso sem JSON, toque com aba aberta, link de fora barrado, assinatura renovada).
- Achado de passagem: rolagem horizontal de ~12 px em `/conversas` no desktop, anterior à 332 (`docs/05` 192).

**Convergência.** O `/speckit-converge` foi feito por um revisor independente, só de leitura: **17 achados** (1
crítico, 0 altos, 7 médios e 9 baixos), fechados em T017–T033.
- O `cryptography` fora do `requirements.txt` (o crítico).
- Aparelho com chave fora da curva que levantava no meio do laço e desfazia a rodada inteira.
- Uma thread por aviso, cada uma segurando conexão do pool durante a rede (às 9h vêm as esperas da noite).
- "Ativado" mostrado com o registro recusado pelo servidor.
- O verify que trocava a entrega inteira e não passava pelo token nem pelos cabeçalhos; a trava derivada não
  conferida.
- "tente de novo" (o glossário pede "Tentar novamente").
- `despachar` que podia levantar; o rollback que faltava no `celular_ops`; o corpo do aviso que virava "Reagiu com
  👍"; a falha ao ler o estado que deixava o esqueleto para sempre.
- O botão com o mesmo sino das notificações (agora o ícone de celular).
- **Sair desativa os avisos deste aparelho**: o aviso traz o nome e o trecho da cliente, e o navegador pode ficar com
  outra pessoa (decisão tomada aqui, pelo lado da privacidade; a saída nunca espera mais de 3 s).
- O par VAPID que não confere passa a desligar, com aviso na subida.
- Cenários novos: toque em botão (WhatsApp e Instagram), eco e reação do Instagram, alerta sem responsável e a
  entrega pela thread.

### 330 — Instagram Direct na caixa de Conversas   (330-crm-instagram-direct · 2026-11-03 · migration `a330c4e8f1b2`)

> **EM PRODUÇÃO desde 16/11/2026 ~22h10 (deploy em lote)**, desligado até o dono preencher as chaves no Render — branch `330-crm-instagram-direct`, feita **sobre a `328-crm-equipe-na-caixa`** (que fica sobre a
> 325; nenhuma está na `main`, por decisão do dono). No merge, a ordem é 325 → 328 → 330. Mesmo publicado, o canal
> segue desligado até as três variáveis `INSTAGRAM_*` (`docs/05` 186). Nível 1. Detalhe: `specs/330-crm-instagram-direct/`.

**O pedido.** O dono disse "começar a 2b" (03/11), a Fase 2b do plano do CRM próprio: o Direct na mesma caixa do
WhatsApp. O Kommo hoje recebe os dois, e só pode ser cancelado quando o Direct também funcionar aqui. Duas decisões
do dono antes da spec:
- ligar **pela Página do Facebook**: o token é do portfólio e não vence, o roteamento da Meta deixa o piloto conviver
  com o Kommo, e o anúncio de origem vem no `referral`;
- trazer **só o Direct**, sem os comentários.

**O que mudou.**
- **Webhook** `GET|POST /api/webhooks/instagram`, assinado com o segredo do **mesmo** app Meta. O aviso entra na
  mesma fila crua, no mesmo claim e na mesma varredura da 325; `processar_aviso` despacha pelo `object`.
- **`instagram_ops`**:
  - grava o que chega em `messaging[]` e em `standby[]` (outro app no controle);
  - cada anexo vira uma mensagem (`mid`, `mid#n`);
  - story, menção, publicação e reels viram texto pronto com o link;
  - trata efêmera, não suportada, apagada pela cliente (some a mídia), eco de outro app (`origem=outro`, sem duplicar
    o próprio `mid`), reação, visto pelo `read.mid` e toque em botão;
  - busca o perfil depois do commit, no máximo uma vez por dia sem nome.
- **Envio pela Página** (`canais.py` + `envio_ops`):
  - janela de 24 h normal; até 7 dias com `HUMAN_AGENT`; depois, 409;
  - texto até 1.000 bytes;
  - foto até 8 MB, vídeo, áudio e PDF até 25 MB, com upload direto;
  - o áudio gravado vira m4a;
  - sem modelos (409 `sem_modelos`);
  - motivos próprios na recusa: marca humana não liberada, conversa com outro app, token.
  - O WhatsApp não mudou: `verify_325` e `verify_328` seguem verdes.
- **Tela**:
  - lista: ícone do canal, "@usuário" e o filtro "Todos · WhatsApp · Instagram" (com os dois ligados);
  - conversa: "fora das 24 h" no cabeçalho, sem "Enviar modelo", e "Enviada por outro app";
  - links "Abrir no Instagram".

**Decisões e pegadinhas.**
- **O IGSID é só dígitos.** A 325 derivava telefone e ficha de todo contato numérico: uma cliente do Instagram cairia na
  ficha de um telefone qualquer. Telefone e vínculo agora são só do WhatsApp.
- **O `mid` do Instagram passa de 128 caracteres**: `externo_id` e `resposta_a` foram para 255. Alargar varchar não
  reescreve a tabela.
- **Um transporte só**: o cliente do Instagram usa o `requisitar` do `whatsapp_client`, agora público, e o
  `WhatsappRecusou` ganhou `subcode`.
- **Adaptador mais leve que o planejado**: em vez de mover o WhatsApp para um objeto de canal, o `canais.py` traz só o
  que é do Instagram, e o `envio_ops` desvia pelo canal num `_concluir` comum. Menos risco para a 325/328.
- **Só o Instagram ligado** também liga o menu, a lista e a **varredura**. A convergência pegou: a passada exigia o
  WhatsApp.
- **A confirmar na conta de teste** (`docs/05` 187): a codificação do upload, os campos do perfil e os códigos de
  recusa da marca humana e do roteamento.

**Verificação.**
- `verify_330.py` deu **29/29** contra o `manto_local`, com zero escapes (dublê do cliente do Instagram e do download).
  Sete cenários **devem** falhar:
  - token de verificação errado;
  - assinatura errada;
  - depois de 7 dias e modelo;
  - planilha, foto grande e texto longo;
  - canal desligado;
  - envio travado;
  - Casting.
- `verify_328` deu 24/24 e `verify_325` 22/22.
- `ruff` limpo; `npm run typecheck` limpo nas três SPAs.
- Tela pela worktree (backend 5330, Vite 5331) em desktop e 375×812:
  - filtro, ícones e @usuário;
  - janela humana e janela fechada;
  - links e textos da convergência.

**Convergência.** O `/speckit-converge` foi feito por um revisor independente, só de leitura: **16 achados** (0
críticos, 1 alto, 4 médios e 11 baixos), fechados em T030–T044.
- A varredura parada com só o Instagram ligado.
- A apagada que deixava a foto e a prévia.
- Os links de story e publicação que não apareciam.
- Os motivos do WhatsApp em conversa do Instagram.
- O `{nome}` virando "Contato" ou "@usuário".
- O limite em bytes só no servidor.
- O visto que ignorava o `mid`.
- O eco em voo olhando todas as conversas.
- O download com cabeçalho de autorização vazio e o MIME só pelos bytes.
- O "Passaram 7 dias" numa conversa só com ecos.
- O toque em botão descartado.
- Cenários de verify que não exercitavam o caminho: menção, segundo anexo, trava, eco antes do `mid` e só o Instagram.

O T039 (ordem da checagem do tipo no WhatsApp) foi aceito com o motivo registrado.

**Commits:**
- `36e1f99f`, `990a89fc`, `6ed8c645` (esteira);
- `f1b10592` (backend);
- `8e79d9ce` (tela);
- `e13c4429` (docs vivos);
- os da convergência e desta entrada.

### 328 — Conversas em equipe: responsável, alerta de cliente esperando, notas, respostas rápidas e áudio   (328-crm-equipe-na-caixa · 2026-11-03 · migration `f328b2d4e6a1`)

> **EM PRODUÇÃO desde 16/11/2026 ~22h10 (deploy em lote)**, desligado até o dono preencher as chaves no Render — branch `328-crm-equipe-na-caixa`, feita **sobre a `325-crm-whatsapp-fundacao`** (que também não
> está na `main`). O dono adiou a publicação (03/11: "Dá para continuar a implementação sem fazer o push?? Vou deixar
> mais pra frente"). No merge, a 325 entra antes da 328. Mesmo publicado, o módulo segue desligado até as variáveis
> `WHATSAPP_*` (`docs/05` 178). Nível 1. Detalhe: `specs/328-crm-equipe-na-caixa/`.

**O pedido.** "Se tornarmos a nossa usabilidade boa o suficiente, a ideia é que 3 pessoas usem sempre pelo mesmo
número" (30/10). É a Fase 2 do plano do CRM próprio, que o dono dividiu em 03/11. Esta é a 2a, a equipe na caixa; a 2b
(Instagram Direct) e a 2c (push no celular) vêm depois. As quatro decisões de equipe foram do dono, todas pela opção
recomendada:
- fila livre;
- alerta de 15 min das 9h às 21h;
- respostas rápidas de qualquer Comercial;
- esta parte primeiro.

**O que mudou.**
- **Responsável** (`conversas.responsavel_id`): a conversa nova chega na fila, e o primeiro envio que a **Meta aceitou**
  a dá ao autor. "Assumir", "Transferir…" (com aviso `conversa.transferida` no sino de quem recebe) e "Devolver à fila"
  por `POST /api/conversas/<id>/responsavel`. A lista filtra entre "Todas", "Minhas" e "Sem responsável".
- **Espera e alerta** (`conversas.aguardando_desde`): a espera conta da primeira mensagem da cliente sem resposta. A
  rotina `alertar_esperas`, na varredura do WhatsApp, avisa no sino (`conversa.esperando`, urgente) depois de 15 min, só
  das 9h às 21h de São Paulo: avisa o responsável ou, sem ele, a equipe. A resposta apaga o aviso. A lista mostra
  "Esperando há N min".
- **Notas internas** (`conversa_notas`): a caixa alterna "Mensagem | Nota interna"; a nota nunca sai e aparece em dourado
  na linha do tempo.
- **Respostas rápidas** (`respostas_rapidas`): lista única da equipe, aberta pelo botão ou por "/" no começo do campo;
  escolher só preenche o campo, com `{nome}` trocado pelo primeiro nome. A tela tem criar, editar e excluir.
- **Áudio gravado**: o microfone grava pelo `MediaRecorder` (ogg no Firefox, webm no Chrome, mp4 no Safari). O servidor
  troca o webm por ogg com o ffmpeg da casa (`-c:a copy`, sem recodificar), e o ogg com Opus sai como nota de voz
  (`voice: true`).

**Decisões e pegadinhas.**
- **A primeira resposta fica.** Tanto a atribuição quanto assumir e transferir são UPDATEs condicionais no banco
  (`WHERE responsavel_id IS NULL` / `IS NOT DISTINCT FROM :lido`): sem trava longa e sem "último ganha". Quem perde a
  corrida do "Assumir" vê o nome de quem ganhou.
- **O eco do celular não atribui**: o app não diz quem mandou. Ele encerra a espera, mas apagar ou editar pelo celular
  não é resposta.
- **Ciclo de import.** `equipe_ops` é importado por `aviso_ops` e `envio_ops`, então não pode importá-los. Por isso o
  relógio UTC foi para `app/conversas/relogio.py` e a recusa para `app/conversas/recusa.py`; `EnvioRecusado` herda
  dela, sem mudar a assinatura.
- **`apagar_por_entidade` ganhou `kind`.** Sem ele, encerrar a espera apagaria também o aviso de transferência, que
  aponta para a mesma conversa.
- **Menu → botões.** O plano falava em menu; ficaram botões diretos, um toque por ação. No celular, o nome de quem
  atende ganha linha própria, porque em 320 px ele era cortado.
- **Ruff `--fix` no `app/api/__init__.py`** reordenaria os 70 imports que registram as rotas; o arquivo voltou ao HEAD
  e só a linha nova entrou. O I001 dele já existia.

**Verificação.**
- `verify_328.py` deu **24/24** contra o `manto_local`, com zero escapes de rede (dublê da Meta e disjuntor de socket).
  Oito cenários **devem** falhar: assumir a já assumida, a corrida do Assumir, transferir ao Casting, nota vazia ou
  longa, resposta rápida inválida, Casting nas rotas novas e áudio sem ffmpeg. Os horários são injetados (14h, 22h30,
  20h58, 21h05, 9h do dia seguinte).
- `verify_325.py` continua 22/22. `ruff` limpo; `npm run typecheck` limpo nas três SPAs.
- Tela aberta da worktree (backend 5328, Vite 5329) em desktop, 375×812 e 320 px:
  - sem rolagem lateral e alvos de 44 px;
  - transferir, devolver e assumir;
  - nota;
  - "/pag" + Enter preenche sem enviar, e "/xyz" + Enter com a lista vazia não envia;
  - microfone negado com o texto do FR-012.

**Convergência.** O `/speckit-converge` foi feito por um revisor independente, só de leitura: **21 achados** (2 da
constituição, 1 alto, 8 médios e 10 baixos), fechados em T046–T065.
- Áudio que falhou e era reenviado com chave nova. Uma resposta perdida num 502 viraria nota de voz duplicada.
- "Tentar novamente" sem estado.
- "/pix" + Enter com a lista ainda carregando ia para a cliente.
- Esperas sem resposta ocupando o lote do alerta por 24 h.
- Abrir e encerrar a espera fora da ordem das mensagens (aviso reprocessado atrasado; resposta e mensagem nova
  concorrentes).
- O 👍 da cliente virando alerta.
- Eco sem texto não contando como resposta (`NULL` no SQL).
- Verify sem a corrida, sem o responsável que perdeu o acesso e com o áudio pulado contando como OK.
- Textos fora do Princípio XV, entre outros.

**Commits:**
- `5ffaa4f3`, `b70a1044` (esteira e analyze);
- `0d3b220a` (backend);
- `9835f1bd` (tela);
- `d247819c` (convergência);
- o desta entrada (docs).

### 325 — Conversas: o WhatsApp da Manto dentro da Plataforma (fundação do CRM próprio)   (325-crm-whatsapp-fundacao · 2026-10-30 · migration `e325a7c1d9f2`)

> **EM PRODUÇÃO desde 16/11/2026 ~22h10 (deploy em lote)**, desligado até o dono preencher as chaves no Render — branch `325-crm-whatsapp-fundacao`, aguardando o dono pedir o push. Mesmo depois do deploy, o módulo
> fica **desligado** até o dono criar o app na Meta e preencher as cinco variáveis `WHATSAPP_*` no Render
> (`docs/05` 178; dívidas 178–182). Nível 1. Detalhe: `specs/325-crm-whatsapp-fundacao/`. Panorama e fases:
> `docs/PLANO_CRM_PROPRIO.md`.

**O pedido.** O dono (30/10) quer um CRM próprio no lugar do Kommo: o app dele é "muito feio, muito ruim de
mexer", o que a equipe usa é basicamente a conversa, e ele quer "ver clientes que chegam por campanhas". Perguntou se
é viável e se o número corre risco de banimento, ainda mais com IA. Esta é a Fase 1 do plano: a Plataforma recebe e
envia WhatsApp pela API oficial, com uma tela mínima, provada no número de teste da Meta. O número principal não é
tocado.

**O que mudou.**
- **Webhook** `GET|POST /api/webhooks/whatsapp` (`app/api/whatsapp_webhook.py`): o GET responde o `hub.challenge` e o
  POST exige `X-Hub-Signature-256` (HMAC do corpo bruto com o App Secret). Desligado ou inválido → 404. O aviso é
  gravado cru (`whatsapp_avisos`) antes de qualquer processamento e a resposta é 200 na hora.
- **Núcleo** `app/conversas/`:
  - `aviso_ops`: processamento idempotente (UNIQUE do wamid e de canal+contato); status que nunca regride (`played`
    vale "lida"); eco do app do celular (`smb_message_echoes`, para a coexistência da Fase 4); vínculo com a ficha pelo
    telefone com e sem o nono dígito, sobre `contratos_ops.chave_telefone`.
  - `midia_ops`: a mídia baixa depois do commit para `CONVERSAS_MEDIA_FOLDER`, pasta irmã de `uploads`, nunca bucket
    público, servida só por endpoint com gate.
  - `envio_ops`: texto, arquivo e modelo; janela de 24 h; chave de clique duplo; a mensagem é gravada antes de chamar
    a Meta.
  - `varredura`: thread `whatsapp-sweep` e o comando `flask whatsapp-reprocessar`.
- **Cliente** `app/integracoes/whatsapp_client.py`: Graph API v26.0, sem Flask. As exceções separam Recusou,
  Indisponível, Travado e ArquivoGrande.
- **Trava** `_suppress_whatsapp()`: banco local não envia, nem lê modelos ou mídia, sem `WHATSAPP_ALLOW_LOCAL_SEND`.
- **Tela** `/conversas`, para Comercial e Superadmin. No computador, lista e conversa lado a lado; no celular, uma de
  cada vez. Busca, não lidas compartilhadas pela equipe, situação da enviada, mídia, "janela fechada" que vira "Enviar
  modelo" e link para a ficha. O item do menu vem do `conversas_ligadas` de `/api/auth/me`.

**Decisões e pegadinhas.**
- **Fase 0 (Chrome do dono, só leitura).** O Kommo está na Cloud API **oficial**, em **coexistência** com o app WhatsApp
  Business (o tipo da conta de mensagens é "App WhatsApp Business"). A WABA é da Manto e a empresa está verificada
  desde 13/03/2026. O custo é de **1 licença**, ~US$ 300 por ano, com o limite de leads (78%) vencendo junto com a
  renovação de 13/02/2027. A Meta custou ~US$ 17 em outubro.
- **IA.** Pelos termos de 15/01/2026, IA genérica como função principal do número é proibida; IA da própria empresa é
  permitida. Por isso a Fase 5 é copiloto, e desligável.
- **Custo da Meta.** Desde 01/10/2026 a Meta cobra a resposta dentro da janela, com 1.000 grátis por número por mês. O
  custo é o mesmo com ou sem o Kommo.
- **BSUID (abril de 2026).** Quem usa nome de usuário pode chegar sem telefone. A conversa guarda `contato_bsuid` e o
  envio usa `recipient`.
- **Varredura sem lock de ciclo.** O claim é por linha, então os 3 workers varrem juntos sem tocar no `site_settings`.
- **URL da mídia.** Termina no nome do arquivo, porque o visualizador da 320 decide imagem ou PDF pela extensão.
- **Porta C.** O novo modelo de contas da Meta (23/09/2026) permite várias contas de mensagens no mesmo número. Como
  as recebidas se repartem entre elas ainda não está documentado: é teste obrigatório antes da Fase 4.

**Verificação.**
- `verify_325.py` deu 22/22 contra o `manto_local`, com zero escapes de rede: a Meta é um dublê e há disjuntor de
  socket. Seis cenários **devem** falhar: assinatura errada, janela fechada, Casting na mídia, configuração vazia, banco
  local travado, Casting na lista.
- `ruff` limpo e `npm run typecheck` limpo nas três SPAs.
- Tela aberta em 1024×768 e 375×812, com a entrada `manto-backend-local-conversas-demo` do `launch.json` (chaves
  falsas, envio travado): sem rolagem lateral, botão Enviar com 44 px, recusa "travado" com o texto mantido no campo.
- O ponta a ponta no número de teste da Meta depende do dono (quickstart §3).

**Convergência.** O `/speckit-converge` foi feito por um revisor independente, só de leitura, e achou **20 lacunas**:
5 da constituição, sem bloquear a P1 (função longa, campo sem realce, "Tentar novamente" sem estado, troca de
conversa sem transição, "1 variáveis"), 7 médias e 8 baixas. Todas fecharam em T039–T058:
- chave de envio por rascunho e envio otimista;
- "Tentar novamente" na mensagem que falhou;
- paginação da lista e das anteriores por `(momento, id)`;
- mídia abandonada só por idade, com espaçamento crescente;
- grupo ignorado e ficha exata;
- a trava real de `create_app()` e o `conversas_ligadas` provados no verify.

Pegadinha da tela: `AnimatePresence mode="wait"` travava a troca de conversa quando a aba não pinta quadros; ficou só
a animação de entrada.

**Commits:** `587b0fd8` (esteira), `5307b5fe` (backend), `2c927013` (tela), `d914a258` (docs), `0420db8c` (convergência).

### 321 — Novidades para a equipe: o que mudou vira mensagem por grupo de WhatsApp   (321-novidades-para-a-equipe · 2026-10-28 · sem migration)

> **EM PRODUÇÃO desde 29/10/2026 ~03h35** (deploy em lote com a 309b e a 323, a pedido do dono; nada muda no
> sistema que a equipe usa). Nível 2 (harness e
> documentação). Detalhe: `specs/321-novidades-para-a-equipe/spec.md`.

**O pedido.** O dono (28/10): as mudanças que entram em produção "não passam para o time, eles muitas vezes não
sabem que mudou"; quer uma forma sob demanda de mandar aos grupos de WhatsApp o que mexe com cada função, de
preferência por checagem no push e disparo automático — e, se não der, o texto pronto e para quem enviar.

**O que mudou.**
- `scripts/novidades.py`: lista o que entrou na `main` (`--first-parent`) desde o marco `docs/novidades/ULTIMO_AVISO`;
  para cada merge `merge: NNN — …` acha a spec e "O pedido", a data de produção na entrada deste documento e o sinal
  de "interruptor/desligada" (⚠ = não anunciar); pistas de grupo pelos arquivos. `--rascunho` grava
  `docs/novidades/<hoje>.md`; `--marcar` grava a `main` como avisada; `--hook`/`--contar` servem ao gancho.
- `scripts/hooks/pre-push` (cópia em `.git/hooks/`): ao empurrar a `main`, imprime quantas mudanças estão sem aviso e
  lembra a skill. Nunca bloqueia.
- Skill `manto-novidades`: listar → rascunho → ler a entrada do `docs/03` → confirmar o nome do botão na tela →
  escrever por grupo (constituição §XV, "mensagem de WhatsApp que a equipe copia") → dono aprova → enviar →
  `--marcar`. Tabela grupo × papel com os nomes reais dos grupos (vendas, casting, ensaios, figurinos, redes
  sociais). O dono copia e cola; não há envio automático nem assistido.
- Primeira rodada: `docs/novidades/2026-10-28.md`, com as 21 mudanças de 14/10 a 27/10 (298b → 320) mais a 322 (28/10)
  e uma mensagem pronta por grupo; 310, 317 e 318 ficam guardadas (desligadas até o dono configurar).
- Ponteiros em `DEVELOPMENT.md` §Publicar (passo 8), na skill `manto-deploy` e no `CLAUDE.md` §9.

**Decisões.** Envio sem supervisão foi descartado: a API oficial do WhatsApp não cobre grupos de forma aberta e
automação por cima do WhatsApp Web arrisca o número da empresa. Respostas do dono (28/10, segunda sessão): os grupos
são "vendas" (comercial), "casting", "ensaios", "figurinos" e "redes sociais" (marketing); o financeiro não tem grupo
("realmente não tem ninguém") e não há grupo geral; o dono cola as mensagens, sem envio pelo Chrome; o texto tem de
ser "de fácil entendimento, mas explicativo o suficiente" — cada mudança em duas a quatro frases (o que mudou, como
era, o que fazer e onde, exemplo quando a regra não é óbvia), não mais uma linha. A data de produção vem deste documento, não do
`Status` da spec (que fica "Rascunho" na maioria das features, pelo template). O marco é arquivo versionado, não tag.

**Verificação.** `verify_321.py` 9/9 (só git e arquivos; não usa o `manto_local`): 21 mudanças na faixa fixa
`0feb4255..6f706fa6`, 320 primeiro com spec e data, ⚠ em 310/317/318 e não na 320/313, `docs`/`chore` fora,
sufixos reconhecidos, `--contar`/`--hook`, `--rascunho` com uma seção por grupo do WhatsApp, `--marcar` + `ler_marco` em arquivo
temporário. `ruff` limpo. O gancho foi exercitado com um push simulado da `main` (saída `[pre-push] novidades: 21
mudança(s) …`, exit 0).

**Pegadinhas.** O gancho vive em `.git/hooks/` e não é versionado: máquina nova copia de `scripts/hooks/`. Em
worktree, o `.git/hooks` do repositório principal vale para todos. Heredoc do Bash ao escrever o script virou `\n`
literal em quebra de linha real (`texto.find("\n## Registro")`) — regra do `CLAUDE.md` §7 confirmada de novo.

### 323 — A nota pedida chega ao Superadmin com tudo o que a emissão precisa   (323-nota-pedida-ao-superadmin · 2026-10-28 · migration `d323b5a1c0e7`)

> **EM PRODUÇÃO desde 29/10/2026 ~03h35** (deploy em lote com a 309b e a 321, a pedido do dono, fora do horário;
> worktree `C:\tmp\mp323`, base `origin/main 4eb09108`). Nível 1
> (migration, agenda + Home + e-mail, telas). Detalhes em `specs/323-nota-pedida-ao-superadmin/` (spec, plan,
> research, data-model, contracts/api.md, checklists, verify).

**O pedido.** O dono (28/10): "quando for vendido um evento e ele for marcado que precisa de nota, gerar uma task
para o superadmin gerar essa nota", com e-mail "seguindo aquele formato que a gente usou para o gasto extra",
"urgente", e com o que a emissão precisa — o cliente avisa por WhatsApp se quer ISS retido e o que vai na
descrição. Mandou as NFS-e 99 a 103 como modelo.

**O que já existia (069) e o furo.** O chip na **criação** já criava a nota `a_emitir`, visível só no card "Notas a
Emitir" do Financeiro. Ligar o chip no **"Editar tudo" ou no card Comercial** (as portas do React) só gravava
`with_invoice`: nenhuma nota nascia e ninguém era avisado — o verify confirma (cenários 2 e 3 falhavam no código
antigo).

**O que mudou.**
- `app/calendar/pedido_de_nota_ops.py` (novo): `acompanhar_pedido` (chip ligado e venda sem nota → `a_emitir` com
  "pedida por"; desligado → exclui só as a emitir; nota única a emitir acompanha o valor da venda; cancelado e
  satélite não mudam), `gravar_dados_da_nota`, `discriminacao`, `painel`, `avisar_notas_pedidas` (reivindica
  `aviso_enviado_em` por UPDATE condicional e manda o e-mail depois do commit).
- Os três núcleos chamam o pedido com o evento já travado (`estado_da_venda`) e avisam depois do commit; as três
  views aceitam a chave `nota` (400 com `fields`; na criação, antes do Google; no cancelado, conta como "venda
  mudaria").
- Discriminação no texto das notas do dono: referência → "Personagens para evento dd/mm" (EducaManto:
  "Apresentações Educamanto — dd/mm") → "Vencimento: dd/mm" (faturado, ou a 1ª parcela a receber) → bloco do Inter
  (`NOTA_DADOS_BANCARIOS`, default real em `app/config.py`) → observações.
- E-mail `send_nota_pedida_email`: assunto `Nota R$ 2.127,98 · <tomador> · pedida por <nome>`, prévia com evento,
  ISS e vencimento, corpo com tomador, ISS, referência, discriminação e "Emitir nota →".
- Home: painel "🧾 Notas a emitir" primeiro, só do Superadmin real, tudo urgente, com "Copiar discriminação" e
  "Inserir nota" (reusa o PATCH da 251, mandando valor e data — sem eles o PATCH apagava o valor). Formulário do
  evento e card Comercial ganham "Dados da nota"; o card de notas mostra "pedida por".

**Decisões.** Os dados são da **venda** (`calendar_events.nota_*`), não de cada nota: o cliente pede uma vez e a
069 já divide a venda em várias notas. Documento em branco vale o do cadastro do cliente contratante; documento
digitado completa o cadastro só se vazio (119). Desligar o chip não apaga nota emitida (o Jinja apaga — dívida 176).

**Verificação.** `verify_323.py` 15/15 (e-mail por coletor, Google dublado). O converge, numa leitura independente,
achou dois defeitos, corrigidos com cenário próprio: o "Editar tudo" que troca o contratante completava o documento
do cliente **antigo** (os vínculos eram refeitos depois), e desligar valia em toda gravação — apagava a nota lançada
à mão pelo Financeiro numa venda que nunca teve o chip; agora só na transição ligado → desligado. Telas abertas com backend do worktree
sem Google: Home do Superadmin (desktop e 375×812, sem rolagem lateral), inserir PDF tirou a linha e emitiu a nota
com o valor preservado; card Comercial com erro no município e foco nele, gravação criando a nota "pedida por";
"Editar tudo" hidratado e gravando; o e-mail montado para os 4 Superadmins do espelho e suprimido localmente.
Typecheck das três SPAs e `ruff` limpos.

**Atenção no deploy.** A Home do Superadmin passa a listar como urgentes as notas `a_emitir` que já existiam (6 no
espelho, de setembro, várias sem CNPJ) — dívida 177. E a venda que ficou "com nota" pelo furo da edição (chip ligado,
nenhuma nota) ganha o pedido, com e-mail, na próxima vez que alguém salvar a venda.

**Fora de escopo.** Emissão automática na prefeitura; aviso no sino e por WhatsApp; tomador diferente por nota;
editar os dados bancários por tela; lembrete de nota parada.

### 309b — A Visita Mágica no orçamento diz o que se entrega: até 30 minutos   (309b-visita-magica-30-minutos · 2026-10-28 · sem migration)

> **EM PRODUÇÃO desde 29/10/2026 ~03h35** (deploy em lote com a 323 e a 321, a pedido do dono, fora do horário).
> Nível 2, hotfix da 309 (entrada da 309 mais abaixo; a linha "`descricao` padrão … ("visita padrão, até
> 1h")" de lá descreve o texto de então). Detalhes em `specs/309b-visita-magica-30-minutos/`.

**O pedido.** O dono (28/10), com a arte da campanha anexada: o orçamento dos pacotes de Natal dizia uma
hora, e a visita é de até 30 minutos; o orçamento tem de ser "totalmente condizente com o produto
oferecido de verdade". Escolheu, entre só corrigir a duração e duração + o que inclui, a segunda.

**O que havia.** A 309 nasceu com `descricao: "visita padrão, até 1h"` nos dois produtos padrão; a
mensagem e o PDF a imprimem entre parênteses na linha do preço. Nada do que a arte promete (chegada
mágica, músicas, até 10 presentes da contratante, mensagem sobre o Natal) chegava ao cliente.

**O que mudou.**
- Produto ganha `detalhes` ("o que inclui", uma linha, ≤ 300). Padrão dos dois: "visita de até 30
  minutos" + o texto da arte. Mensagem: `_detalhes_` na linha abaixo do preço; PDF: itálico, até 3 linhas.
  Dois exemplares do mesmo produto: o parágrafo sai uma vez.
- `_migrar_309b` no `load()` (sem gravar): descrição EXATAMENTE a antiga vira a nova; Visita salva sem a
  chave `detalhes` ganha o texto. Vazio salvo pela tela e produto criado pelo time ficam como estão.
- Tela de preços: caixa "O que inclui".

**Pegadinhas.** (1) A tabela é JSON em `site_settings.pricing_config`: trocar só o padrão do código não
corrigiria uma produção que já salvou a tela depois da 309 — por isso a troca na carga, pelo texto exato.
(2) `INPUT_PRECOS` tem `h-9`: num `textarea` corta o texto em linha e meia (`h-auto py-1.5`). (3) Na
conferência, a porta 5000 estava com outro Flask vivo (código velho) e o Vite do interno aponta fixo para
ela — a resposta "até 1h" na tela vinha dele; a tela foi aberta com backend e Vite em portas próprias.

**Verificação.** `verify_309b.py` 10/10 (0/10 no código de antes); `ruff`; `npm run typecheck`; tela de
preços e calculadora abertas.

### 317b — O contrato da ClickSign acha a venda por outros sinais   (317b-ligacao-de-contratos · 2026-10-28 · sem migration)

> **EM PRODUÇÃO desde 28/10/2026, de madrugada**, a pedido do dono, na mesma noite em que o token da 317 entrou no
> Render. Nível 2 (correção da 317): uma regra num domínio, sem migration. Spec em `specs/317b-ligacao-de-contratos/`.

**O pedido.** Com o token no Render, a simulação desde 01/06 deu 246 contratos: 175 ligados e **57 "a conferir"**. O
dono: "será que podemos pensar um pouco mais para ver sobre esses 57? Tem alguma outra ligação que funciona?". Depois
da análise: "pode seguir, liga os cancelados à venda cancelada".

**O que a análise mostrou** (só leitura, em produção, envelope a envelope). 22 eram envelopes **cancelados na própria
ClickSign** (negócio que não fechou, contrato refeito). Nos outros 35, o evento na agenda quase nunca tinha o telefone
de quem assina: estava sem cliente ou ligado a uma **ficha duplicada** sem o telefone; em 23 deles o **formulário da
cliente tinha telefone e data certos, mas estava solto**. O título do evento lista personagens e o contrato diz o
tema, então o texto inteiro não cabe um no outro (a regra da 317), mas a palavra sim. Houve ainda datas digitadas um dia
fora e uma festa remarcada. A ponte catálogo → personagens foi testada e não serve: o catálogo não tem "Patrulha
Canina" nem "K-Pop" com esses nomes.

**O que mudou.**
- `contratos_ops.palavras_do_tema` / `tema_por_palavra`: a única venda viva do dia com uma palavra do tema no título ou
  no tema do formulário, sem as palavras que não dizem a festa (ligação, cor, figurino, "festa", "turma", razão social).
- `sincronizar_ops._outra_ligacao`, quando `escolher_candidato` não acha venda única, nesta ordem e só com venda viva
  única: telefone a um dia; formulário do mesmo telefone e da mesma data ligado a um evento; e-mail (ficha e formulário
  da venda); tema por palavra (dia sem venda olha o anterior e o seguinte). No empate pelo telefone, a palavra desempata.
- **Venda cancelada certa liga sozinha** (decisão do dono — o contrato assinado embasa a multa); o PDF fica pendente e
  não entra no evento cancelado (312). Ligar **à mão** a cancelada continua recusado.
- **Envelope cancelado na ClickSign sem venda vai para `fora`**: não foi assinado nem vira cobrança.
- `_Venda` ganhou os e-mails da ficha e do formulário. Ligado à mão, desligado e descartado não mudam (FR-005).

**Verificação.** `verify_317b.py` 12/12 com a correção e **2/12 no código antigo** (caem os 10 cenários dos sinais
novos; ficam o idempotente e a limpeza); datas em 2028 porque a regra da palavra olha todas as vendas do dia e o
`manto_local` só tem eventos até 2027. `verify_317.py` 36/36, com três ajustes de propósito (cenários 6, 9 e 18: a
cancelada agora liga; a trava de ligar à mão se prova com outro documento). **Ensaio em produção** antes do merge: o
código novo carregado só num processo, por cima do de produção, aplicando os 246 envelopes reais numa transação
desfeita (`commit` proibido): 194 ligados (+19), 36 fora (+22 cancelados), **16 a conferir**; os 19 vínculos novos
conferidos um a um contra a análise (Snoopy #363, Mônica #1293, Pequeno Príncipe #1307, Ghostbusters remarcada #1237,
Minecraft 12/07 → #335 em 13/07, Amanda pelo e-mail #294, Rei Leão e Ballet nas canceladas #388 e #1354…); os 175 de
antes não mudaram.

**O que sobra (16).** 9 que só uma pessoa liga (o contrato diz o desenho, o título lista personagens: "Patrulha
Canina" × "SKYE + MARSHALL", "K-Pop" × "RUMI + ZOEY + MIRA", "Alice" × "GATO + COELHO + CHAPELEIRO"; ou o evento não tem
cliente: Esporte Clube Sírio, Allcubo, Instituto Salesiano, Iddhi), 2 que a 317b deixou de propósito ("4122026 + Natal"
com a festa em 24/12 — a data no formulário é outra; e o "Náutico" do mesmo dia da "Bela e a Fera", que só sairia por
eliminação) e 5 sem venda achada na agenda (Studica 10/12, "Livia Land" 29/11, "Casa Mágica da Gabby" 13/09, "Jardim
Encantado" 07/11/2026 e 25/09/2027) — vale a comercial conferir se esses eventos estão cadastrados.

**Fora de escopo.** Ligar o formulário solto ao evento e juntar fichas duplicadas (dívida 175); personagem × tema; a
tela "A conferir".

### 322 — O casting vê o que está fechando, e o maquiador aparece sozinho   (322-o-que-o-casting-fecha · 2026-10-28 · migration `c322a7e1b9d4`)

> **EM PRODUÇÃO desde 28/10/2026 ~03h25**, a pedido do dono, fora do horário (worktree `C:\tmp\mp322`, base
> `main 6f706fa6`; merge sem conflito). Nível 1 (migration, calendar
> + orcamento, tela). Detalhes em `specs/322-o-que-o-casting-fecha/` (spec com 5 histórias, plan, research,
> data-model, contracts/evento-elenco.md, checklists, verify).

**O pedido.** O dono (28/10): o casting escala pelo teto do cachê "mas não necessariamente sabe o que
exatamente foi fechado" — precisa ver, na página do evento, se a vaga é de cantor, bailarino, boneco
grande especial, se tem maquiagem. Todo evento com maquiagem marcada precisa ganhar a vaga de maquiador
sozinho, com uma marca discreta de "adicionado pelo sistema" ("uma letra só um pouco mais clara"); o
maquiador não pode aparecer no título. No meio da spec: o talento que o comercial pré-escala mostra
"inserido pelo comercial". Decidiu: o tipo vem só do orçamento (sem campo novo); a maquiagem só muda
pelo superadmin depois que o evento existe (personagem novo na edição incluído); sem retroativo; a marca
vale para toda vaga automática; o coordenador escolhido no formulário não leva a marca do sistema.

**O que havia.** O orçamento já sabia o tipo, mas ele só ia para a conta do teto (`cache_cap_note`), que
só o superadmin lê; o card mostrava nome e 💄 (nem a marca "cantor" aparecia). A vaga de Maquiador só
nascia pelo orçamento: no espelho de 20/10, 3 eventos futuros tinham personagem maquiado sem maquiador
(1319, 403, 382). O título já recusava "Maquiador" desde a 239 (decisão 6).

**O que mudou.**
- `event_roles`: `perfil_vendido`, `criada_pelo_sistema`, `escalado_pelo_comercial` (nulas, sem backfill).
- O perfil nasce ao lado da conta do teto: `routes._perfil_do_performer` (tipo da calculadora + show ·
  cantor · com maquiagem) e `produtos._perfil_da_vaga` (rótulo do produto); a criação o grava pelo
  pareamento posicional do teto, o vínculo 273 só onde está vazio. `_serialize_role` manda `perfil`
  pronto a todo leitor do elenco (gravado, ou as marcas das flags).
- `casting_ops.garantir_vaga_de_maquiador` no fim da criação, de `_reconcile_characters` (edição) e de
  `set_event_orcamento` (vínculo); critério "maquiad" no nome, o mesmo do selo; `EventLog` do Sistema.
- `criada_pelo_sistema` em `_ensure_coordinator`, `_ensure_sound_technician`,
  `_create_extra_roles_from_orcamento` e nos extras de `aplicar_equipe_do_orcamento`;
  `escalado_pelo_comercial` na pré-escala e no coordenador do formulário (criação e edição), desligado
  por `assign_role` ao trocar ou tirar.
- `_reconcile_characters`: `needs_makeup` só muda com `is_superadmin`.
- Tela: linha do perfil sob o nome; `MarcaDeOrigem` (`text-xs`, cor secundária) nas vagas e talentos;
  caixa "Maquiagem" travada na edição para quem não é superadmin, com a frase.

**Verificação.** `verify_322.py` 23/23 no implement e 29/29 depois do converge (antes do núcleo, 8/23; 17, 18 e 22 falham no código antigo, e o
22 ganhou um controle depois de passar a vazio na primeira rodada). `verify_309 --regressao` 20/20.
`verify_273` 8/15 — **igual na `main`** (verify velho desde a 301/305; dívida 172). `ruff` limpo nos
tocados (`routes.py` com o mesmo I001 da `main`); typecheck das três SPAs; tela aberta em desktop e
375×812 (casting com perfil e marcas; edição travada como comercial, livre como superadmin).

**Converge.** Uma leitura independente (agente, só leitura) achou 0 CRITICAL, 0 HIGH, 2 MEDIUM e 10 LOW.
Corrigidos: (1) o perfil gravado congelava "com maquiagem" — se o superadmin desmarcasse, o card
desmentia o 💄; agora `perfil_vendido` guarda só tipo + "show" e a leitura acrescenta "cantor" e "com
maquiagem" pelas flags atuais; (2) o perfil da criação pareava pela posição do teto — linha removida do
prefill deslocava o tipo; agora casa pelo nome normalizado (`_chave` da 273); (3) personagem chamado
"Maquiadora" segurava a vaga — só vaga de apoio conta; (4) as edições do cabeçalho e comercial também
chamam a regra. `verify_322.py` ganhou os cenários 24–29 (29/29). Ficaram como decisão: renomear o
personagem mantém o tipo; o "Ver como" trava a tela pelo papel efetivo e o servidor olha o real (a tela
fica mais restrita, nunca mais solta); o `orc_caches` do cliente sem orçamento ligado é a mesma porta
que o teto já tinha; na janela do deploy, bundle velho deixa marcar a caixa e o servidor ignora.

**Pegadinhas.** O `node_modules` do checkout principal não tem o `pdfjs-dist` da 320 — o typecheck do
worktree precisa da junção para o `node_modules` de um worktree pós-320. O verify de vínculo precisa de
um orçamento próprio: o vínculo é 1:1 entre eventos vivos (273) e o mesmo orçamento já tinha criado outro
evento.

### 320 — Voltar sem perder o lugar (catálogo, banco de talentos e arquivo no app instalado)   (320-voltar-sem-perder-o-lugar · 2026-10-27 · sem migration)

> **EM PRODUÇÃO desde 27/10/2026 ~19h10**, a pedido do dono, logo depois da 314 (dívidas 168–171 no `docs/05`; eram 165–168 na branch). Nível 1 (três superfícies + dependência nova). Detalhe:
> `specs/320-voltar-sem-perder-o-lugar/` (spec, plan, research, contracts/ui.md, verify).

**O pedido.** O dono: ao pesquisar no catálogo, entrar num tema e voltar, cai no início da lista e
"perde o fio da meada"; o mesmo no banco de talentos. E a equipe usa o sistema "como app" (iPhone,
ícone na Tela de Início, sem a barra do Safari): ao abrir um comprovante de gasto extra, não há como
voltar — precisa fechar o app. Decidiu: os dois catálogos, iPhone, todo arquivo do interno.

**Causas.** Filtros em `useState` (somem ao desmontar); `BrowserRouter` sem restauração de rolagem
(o navegador tenta no `popstate`, com a tela do detalhe ainda curta, e corta a posição); os
"Voltar" faziam PUSH para a lista em vez de voltar; o "Editar" do menu do card fazia
`window.location.assign` (recarregava o app); todo arquivo abria com `target="_blank"`.

**O que mudou (só frontend).**
- `@manto/ui`: `useRestaurarRolagem(chave, {restaurar, pronto})` (posição por `location.key` no
  `sessionStorage`, reaplicada depois que a lista aparece, por até 1,5 s); `estaComoAppInstalado()`;
  `VisualizadorDeArquivo` (tela cheia z-[60], foto, PDF por `pdf-paginas.tsx` com `pdfjs-dist@4.10.38`
  sob demanda, "Baixar" pela folha de compartilhar no celular); item `external` do menu sem
  `target` no app instalado.
- Interno: `lib/navegacao.tsx` (`DA_LISTA`, `useVoltarParaLista`, `LinkVoltarParaLista`,
  `RolarAoTopoEmNovaPagina`); `components/ArquivoViewer.tsx` (`ArquivoViewerProvider`, `LinkDeArquivo`)
  nos 15 links de arquivo (gastos, financeiro do evento, gastos vinculados, logística, adiantamentos,
  devoluções, figurino, revisão, documento do talento — "Abrir PDF" virou "Ver PDF"). Listas:
  `AdminCatalogoListPage` e `TalentsListPage` com estado no endereço.
- Público: grade e categoria com estado no endereço e rolagem; "← Voltar" pelo histórico;
  `VoltarAoSistema` no app instalado.

**Verificação.** `verify_320.py` (usuário e dois gastos descartáveis com PNG e PDF gerados na pasta
local, login pela API, limpeza) + `verify_320_navegador.mjs` (Playwright/Chromium, viewport de
iPhone): 12/12; contraprova na `main`: 1, 5 e 7 falham. Primeira rodada antes do núcleo: 0/11.

**Pegadinhas.**
- O "ir ao topo" e a assinatura da rolagem rodam em `useLayoutEffect`, e nada se grava ao desmontar:
  na troca de tela o navegador já cortou a rolagem para a altura da página nova, e esse valor
  sobrescreveria a posição boa. O alvo da restauração é lido na montagem, antes de qualquer evento.
- `setSearchParams` com `replace` troca a `location.key` e apaga o `state` se não for repassado —
  as listas e a ficha do talento repassam `state: location.state` para não perder a marca `daLista`.
- Abrir arquivo = PUSH do mesmo endereço com `state.arquivoAberto`; o voltar do navegador fecha. O
  arquivo aberto vive no React (recarregar não reabre), e a marca órfã é limpa com `replace`.
- O `manto_local` estava marcado na cabeça (310) sem a migration da 318 (PIX): o lote de 23/10
  reencadeou as migrations e o espelho já tinha a 310 antiga. Corrigido com `stamp 317` → `upgrade
  318` → `stamp 310`. Sintoma: login 500 por `site_settings.pix_email_ativo`.
- Os comprovantes do `manto_local` só existem na produção, e os arquivos soltos em
  `instance/uploads/expenses` são texto com extensão `.jpg`/`.pdf` — o visualizador mostrou o erro
  certo; o verify gera os próprios.
- Em dev, o Vite otimiza o `pdfjs-dist` na primeira importação e recarrega a página (o primeiro PDF
  pode falhar uma vez); não acontece no build.
- pdf.js pelo build **legacy** (`pdfjs-dist/legacy/build/pdf.mjs`): o padrão usa
  `Promise.withResolvers`, que não existe antes do iOS 17.4 (iPhone 8/X ficam no 16).
- "Baixar" no iPhone: o Safari só aceita `navigator.share` chamado direto do toque — o arquivo é
  buscado quando o visualizador abre, e erro no compartilhar não cai no `<a download>` (que no app da
  Tela de Início abriria o arquivo na janela, sem volta).
- O React Router marca a primeira tela de cada carregamento como "POP": sem cuidado, abrir o app
  de novo numa lista restaurava a rolagem de uma visita antiga. Só é "voltar" depois de alguma
  navegação no carregamento (`useChegouPeloHistorico`).
- Achado de passagem: "Ver comprovante" dos gastos vinculados no detalhe do evento estava quebrado
  desde sempre — a API manda `receipt_path` relativo ("expenses/…") e o link abria
  `/events/<id>/expenses/…`. Corrigido no front com o prefixo `/uploads/`.
### 314 — Gastos Extras na tela inteira, com filtros e os pagos recolhidos   (314-gastos-extras-filtros · 2026-10-27 · sem migration)

> **EM PRODUÇÃO desde 27/10/2026 ~19h** pelo merge `merge: 314 — …` sobre a `main` `e60aae53`, a pedido do dono,
> fora do horário (sem migration; dívidas 165–167). Nível 1. Spec, plano,
> pesquisa (D1–D9), contrato e roteiro em `specs/314-gastos-extras-filtros/`. `verify_314` 8/8.

**O pedido.** O dono mandou um print em 21/10. A tabela ficava numa coluna de largura fixa com um vazio à
direita, as Ações saíam cortadas (os botões só como bordas roxas; o aviso "Devolução de cancelado: travada." como
"D… ca…") e a rolagem lateral ficava no rodapé de 186 linhas. Nas palavras dele: "esse scroll lateral é
horrível. Eu nem consigo fazer scroll. Por que ele não ocupa a tela inteira? [...] E não tem filtro nenhum. [...]
as coisas que já estão pagas podem todas colapsar para um card de pagas e ficarem só as pendentes [...] mais ou
menos como funciona na página de pagamentos". A sessão de 21/10 caiu no meio das perguntas e a feature foi
retomada em 27/10.

**Respostas do dono (27/10).**
- Recolhe em "Pagos" só o pago de fato: pela Planilha, no cadastro, ou aprovado sem ninguém a pagar.
- A pagar e no banco ficam à vista.
- Rejeitados têm cartão recolhido próprio.
- A tela abre em todos os meses.

**O que mudou.**
- **Situação no núcleo.** `gastos_ops.situacao_do_gasto`, servida como `situacao` no `GET /api/gastos`
  (`docs/01` §3.7). A tela agrupa, colore e filtra por ela.
- **Tela inteira.** Raiz sem `max-w` (exceção registrada no `docs/02` §Espaçamento). Tabela `table-fixed` de 7
  colunas, que soma 800 px fixos + Gasto, sem rolagem lateral de 1280 px para cima (medido: 1920, 1366, 1280).
  Cartões abaixo de `xl` (medido em 375).
- **Abertura.** Aguardando + a pagar + no banco. "Pagos" e "Rejeitados" em `AccordionRow` recolhido, com
  quantidade e total.
- **Filtros.** Cartões-filtro, com o `TotalCard` de Pagamentos extraído para `components/CartaoFiltro.tsx`.
  Busca de Pagamentos, categoria, desembolso e mês. O estado vive na URL.
- **Ações.** "Excluir" passa ao `ConfirmDialog` (achado C1 do analyze, Princípio V). O "Cancelar" do motivo da
  rejeição deixou de rejeitar.

**Pegadinhas.**
- **A planilha não resolve todo aprovado.** O aprovado sem desembolso e o pago no cadastro nunca entram em
  Pagamentos, então nunca viram "pago" por lá. Sem regra própria, ficariam "a pagar" para sempre, e por isso
  contam como pagos (D2).
- **`scrollWidth` não pega tudo.** O selo "Aguardando aprovação" em `nowrap` invadia a coluna Desembolso a
  1366 px sem gerar rolagem, porque a célula não corta. A conferência mediu cada elemento contra a própria célula.
- **Área de toque.** O `AccordionRow` põe o respiro no invólucro, não no botão, e a área de clique tinha 20 px.
- **Cartões sem o filtro de situação.** Os cartões somam o recorte sem a situação: senão, escolher "A pagar"
  zeraria os outros cartões.

**Verificação.**
- `verify_314` 8/8 contra o `manto_local`. A primeira falha está em `verify_314_primeira_falha.txt`. O oráculo é
  a regra em SQL por conexão separada, com mutação que derruba o cenário 2.
- Vizinhos: 306 67/69 (a base de sempre, igual antes e depois) e 312 27/27 (`base_verifies_vizinhos.txt`).
- **Converge.** Um leitor independente conferiu 71 itens (FR, SC, cenários, bordas, princípios e comportamentos da
  tela antiga) e achou 17 lacunas: nenhuma crítica ou alta, 1 média e 16 baixas. A média era a rolagem lateral de
  8 px a 375 px com mês escolhido. Entre as baixas: `?desembolso=constructor` passava pelo `in`, a contagem não
  concordava no anúncio do leitor de tela e o evento saía cortado no cartão do celular. Viraram as tarefas
  T026–T035, todas feitas; caixa alta e movimento ficaram como dívida 167, e as constantes de status na regra não
  mudaram, para acompanhar o módulo.
- Tela no Browser pane: Superadmin e Casting, Pagamentos sem regressão, nenhum erro no console. O aviso de
  devolução travada **não** foi visto com dado real, porque o espelho não tem devolução de cancelado; ele quebra
  linha na célula.

### 310 — Pagamento da loja de conversas ligado com segurança (InfinitePay, Natal 2026)   (310-pagamento-loja-virtual · 2026-10-20 · migration `e8b4a1c7d310`)

> **EM PRODUÇÃO desde 23/10/2026 ~19h (deploy em lote)** (branch `310-pagamento-loja-virtual`, worktree `C:\tmp\mp310`). Nível 1.
> Spec, plano, contratos e roteiro em `specs/310-pagamento-loja-virtual/`. Migration aditiva
> `e8b4a1c7d310` sobre a `c5d2f7a9e306` (306); quem mergear por último reencadeia o `down_revision`.

**O pedido.** O dono, em 19/10: "Precisamos andar com a parte do pagamento. Como devemos fazer? Um
abacatepay da vida? Ou usamos o infinitepay que já uso e tenho conta?". Decisão: a InfinitePay, que
já existe (Pix grátis, conta da maquininha com o Checkout Integrado ligado no app). Até ali nenhuma
chamada real à operadora tinha sido feita: a tag e o segredo estavam vazios, e o `verify_205` usava
dublês.

**Teste 0 e teste A em produção (20/10, com o dono).** Configuração `prime-dreams`. O `POST /links`
aceitou o pacote atual. A reconsulta de pedido não pago só com `handle` + `order_nsu` responde
`200 {"success": false}`, sem `paid`: sem os identificadores do aviso ou do retorno, a operadora não
distingue "não pago" de "não achei". Teste A (Pix de R$ 1): pedido pago em ~1,5 min, aviso em centavos
sem `paid`, reconsulta `paid: true`, evento com Meet e e-mail `compra_confirmada`.

**A causa** (auditoria do código em `98192e8`, cada achado refutado por um verificador cético):
- o mesmo horário podia ser vendido duas vezes: a varredura confirmava sem travar o horário nem
  conferir valor, a venda não gravava o dono do horário, e um pedido pago podia voltar a "expirado";
- pagamento sem aviso virava dinheiro sem dono: esgotadas as 3 tentativas, o horário era liberado
  sem devolução, e a página de retorno descartava os identificadores da URL;
- fora da produção nada impedia cobrar de verdade (o espelho traz a tag e o segredo reais);
- o limitador via o IP do balanceador: o limite valia para a loja inteira;
- salvar a tag ligava a venda de toda campanha publicada, a caixa "gerar segredo novo" trocava o
  segredo a cada Salvar, e subir o logo desligava todos os e-mails;
- o segredo do aviso aparecia nos logs, e o nome da criança ia à operadora como comprador.

**O que mudou.**
- **Uma regra decide** (`virtuais_ops.decidir_pagamento`), chamada pelo aviso, pelo retorno e pela
  varredura: relê o pedido com trava; pago com a mesma cobrança = duplicado, com outra = devolução
  `pagamento_em_dobro`; cancelado = devolução `pagamento_sem_pedido_ativo`; valor por `paid_amount`
  (ausente ou menor = `divergente`, sem venda e sem devolução automática); dono do horário; folga de
  30 min (`horario_passou`); vaga de vídeo (`sem_vaga_de_video`). Ordem de travas pedido → horário →
  campanha. A venda grava no banco primeiro (horário vendido **com dono**, evento com id local) e o
  Google e o e-mail vêm depois, fora das travas.
- **A varredura não efetiva mais sozinha**: reconsulta e decide pela mesma regra; "não sei" retém o
  horário de fato; esgotado vira `unverified_reason='nao_sei'` ("a conferir"); abandono expira na
  primeira consulta sem ir para "a conferir".
- **Aviso**: a rota grava `pendente` e responde em seguida; o processamento roda numa thread e a
  varredura reprocessa (0/1/2 min, depois a cada 10 min, até 48 h); token atual ou anterior por
  24 h em tempo constante; segredo errado não grava o NSU; 60/min e 64 KB.
- **Retorno do checkout** (`POST /api/virtuais/pedidos/<token>/retorno`, 20/min) como segunda prova.
- **Ligar e desligar**: interruptor `virtuais_pagamento_ativo` (nasce desligado; desligado = reserva
  503 e publicar recusado); tag validada e auditada; segredo anterior por 24 h com diálogo que mostra
  os pedidos aguardando; configurações só mudam o que veio no envio; recusa da operadora gravada em
  `payment_link_error`, fora do teto por origem e no sino.
- **Trava** `INFINITEPAY_SUPPRESS_CALLS` (banco local = travado; escape
  `INFINITEPAY_ALLOW_LOCAL_CALLS`) e `CALENDAR_SUPPRESS_EVENT_WRITES` no evento de venda;
  `INFINITEPAY_API_KEY` opcional (link com validade e pagamento único).
- **Limite por família**: `X-Manto-Client-Ip` no `server.js` e `ip_do_cliente()` como chave do
  `Limiter` e da origem da reserva — todo `@limiter.limit` do sistema (login, portal, cadastro,
  NFC) passa a contar por cliente, não pela infraestrutura.
- **Privacidade e logs**: pacote só com e-mail e telefone; descrição "<título> — pedido <nsu>";
  máscara do segredo no `gunicorn.access`, no `werkzeug` e no proxy Node.
- **Equipe**: aba "Pagamentos a conferir" nas Devoluções (aviso divergente/órfão/esgotado, pedido
  liberado sem prova, recusa de link agrupada), sino `virtual.atencao` para Comercial e Superadmin,
  "Cancelar e abrir devolução" (motivo `desistencia`) na Fila de Produção.
- **Família**: horários só a mais de 2 h; contagem por `seconds_left`; token novo depois de cada
  reserva; três textos de espera; e-mail de cancelamento com o motivo real.
- **Sala**: retentada a cada 10 min até o horário, alerta com menos de 6 h; evento da loja marcado
  no Google (`manto_virtual_nsu`) e pulado pela sincronização.
- **Teste**: campanha "fora da vitrine" (`listada`) e `limpar_venda_teste.py --pedido N [--execute]`.

**Banco.** `site_settings`: `virtuais_pagamento_ativo`, `infinitepay_webhook_token_anterior`,
`…_anterior_ate`. `virtual_orders`: `unverified_reason`, `payment_link_error`, `receipt_url`,
`conferido_em`, `conferido_por`. `virtual_payment_notifications`: `state`, `attempts`,
`last_attempt_at`, `resolvido_em`, `resolvido_por` (backfill `state='decidido'` onde há `outcome`).
`virtual_campaigns`: `listada`. Detalhe em `docs/01` §2.10 e §2.10.1.

**RBAC.** Nenhum papel novo. `GET`/`PATCH /api/virtuais/pagamentos-a-conferir*` e
`POST /api/virtuais/pedidos/<id>/cancelar`: `COMERCIAL`, `SUPERADMIN` (`require_virtuais_access`).
Retorno público por token. `PATCH /api/admin/settings` segue só do Superadmin.

**Revisão adversarial (T059).** Cinco dimensões e um cético por achado; 18 sobreviveram (13
distintos), todos corrigidos: o IP do cliente agora só vale com a prova `X-Manto-Proxy-Secret`
(`MANTO_PROXY_SECRET`, o backend tem URL pública) e é lido antes do `xfwd` do http-proxy, que
acrescentava o próprio socket; aviso parado em "processando" volta à varredura e o esgotado em 48 h
vira "retido" com sino; "a conferir" só lista pedido sem prova enquanto ele segue expirado; vídeo
gravado conta as reservas vivas dos outros na decisão, a retenção estende a trava do pedido e a
landing usa a mesma conta; o pós-venda marca a primeira tentativa de sala (a varredura criava um
segundo evento no Google); a sincronização sinaliza a divergência antes de pular a marca da loja;
cancelar trava a campanha antes do `-1` do vídeo e avisa se o evento não sair do Google; segredo
mascarado também no `app.logger` e no `[slow]`; corpo chunked acima de 64 KB → 413; segredo
anterior pelo relógio de São Paulo (valia 27 h); "Salvar" só manda o interruptor quando mudou;
botão de cancelar só para Comercial/Superadmin; `efetivar_pedido()` (sem chamador) saiu.

**Convergência (T061, duas passadas).** Fase 14 (T063–T071): varredura retém o horário quando há
aviso válido sem decisão; identificadores do retorno sem prova guardados num registro próprio que a
varredura reconsulta; cancelar limpa as tabelas laterais do evento e toca o sino; SMTP com prazo de
20 s; verify mais completo (travas de ponta a ponta, limite de 60/min, R-22 com os sete da H1);
`MANTO_PROXY_SECRET` na spec e no roteiro. Fase 15 (T072–T077): retorno forjado não sequestra o
aviso de outra família (o aviso autenticado sobrescreve; um registro por pedido); "Abandonar e
reservar este" (`POST …/abandonar`) cumpre a FR-020a; assunto e preheader do cancelamento seguem o
motivo; prazo de 20 s no `insert_event` da venda; c1b/c2b/c5b em paralelo.

**Verificação.** `verify_310.py` 648/648 com a rodada R-22 20× (B1–B11; antes da convergência, 195/195; prova por mutação do dono do horário, da releitura
com trava, do identificador antes da prova, do IP do cliente, de quatro correções da revisão e de
três da convergência — cenários 52, 53 e 54);
regressão `verify_205.py` 138/138 e `verify_304.py` 27/27, com as mudanças intencionais; `ruff`
limpo; tela aberta contra o `manto_local` (cartão de pagamento, a conferir, cancelar na fila,
"Aparece na vitrine", loja pública em 375 px), que achou e corrigiu dois defeitos (a volta do
checkout presa em "Confirmando…" e o diálogo do segredo abrindo com o erro anterior).

**Pegadinhas.**
- **Depois do deploy a loja fica fechada** até o dono ligar o interruptor em Configurações, mesmo com
  a `prime-dreams` já gravada: a coluna nasce falsa.
- `listada` nasce verdadeira: a campanha de teste aparece na vitrine até alguém desmarcar "Aparece
  na vitrine".
- A História 9 (link que vence com a reserva) só liga quando o dono colar `INFINITEPAY_API_KEY` no
  Render (`docs/05`).
- Durante a campanha, nada de deploy entre 9h e 23h de 1º/11 a 25/12 (R-20, `DEVELOPMENT.md`).

**Fora de escopo.** Trocar de operadora, devolução por API (a InfinitePay não tem), o botão "Nova
campanha" (`docs/05` 88), o limitador em memória por processo (`docs/05`).
### 318 — O PIX que cai no Inter se liga sozinho à venda   (318-pix-recebido-por-email · 2026-10-22 · migration `d318a4c9e2b7`)

> **EM PRODUÇÃO desde 23/10/2026 ~19h (deploy em lote)** (worktree `C:\tmp\mp318`). Nível 1. Plano aprovado pelo dono em 22/10; decisões dele em
> `specs/318-pix-recebido-por-email/spec.md` (Clarifications). Merge e push só quando o dono pedir; antes do merge,
> re-encadear o `down_revision` no head da `main` (a 310 e a 315 partem do mesmo `c5d2f7a9e306`).

**O pedido.** "Recebo um e-mail para cada PIX que entra nas contas. Quero uma automação que leia esses e-mails e
ligue o pagamento ao evento/cliente sozinha" — "a ideia é que o comercial não tenha esse trabalho". Motivação: o
cruzamento extratos × ERP de 21/10 achou R$ 209 mil de dinheiro de cliente sem registro e nenhuma informação de
qual conta recebeu (o MEI recebeu R$ 887 mil no período).

**Viabilidade (22/10, só leitura).** Só o Inter manda aviso por PIX (`no-reply@inter.co`, "Pagamento Pix
recebido": valor, nome do pagador, número da conta — sem CPF, E2E nem hora). InfinitePay e Cora não mandam. A caixa
joao@mantoproducoes guarda tudo (337 avisos desde 01/06) e o ERP já a lê por IMAP (bounce da 219); a Prime chega
lá por um **filtro do Gmail de joao@primedreams criado e confirmado em 22/10**. 357/357 avisos reais entendidos pelo
leitor, todos com DKIM do Inter.

**O que mudou.**
- *Banco*: `contas_recebimento` (4 contas, sem número — o Superadmin preenche), `pix_recebidos` (um aviso por linha,
  `message_id` único), `event_payments.origem/conta_id` e `file_path` NULL só na origem PIX (CHECK), 5 colunas em
  `site_settings` (interruptor nasce desligado).
- *Backend*: `pix_aviso` (leitor puro), `pix_ops` (regra e respostas), `pix_email_ops` (rodada, claim, reavaliação
  por 7 dias, saúde), thread `pix-email` (15 min), `/api/pix*`, duplicata e `conta_id` no POST de comprovante (no
  núcleo, sob a trava), núcleo de comprovante aceitando "Sistema" e pagamento sem arquivo; kinds `pix.*` no sino.
- *Frontend*: `/pix` (fila, ligados com Desfazer, recebido por conta, saúde, configuração), item no menu Comercial,
  linha na Home, pagamento de PIX + "Anexar comprovante" + "Conta que recebeu" + pergunta de duplicata no evento.

**A regra** (invariante 12b do `docs/04`): liga sozinho só com uma venda aberta de valor forte **e** nome (≥ 2
termos) ou "já pagou antes" **e** DKIM do Inter pelo `mx.google.com` com remetente exato; conciliação com
comprovante manual sempre pergunta; "Prime Dreams" no MEI é repasse (da Prime: ignorado; da InfinitePay: "É esta?"
do Financeiro, pago pelo valor cobrado na conta InfinitePay); sem candidata, ignorado (decisão do dono).

**Verificação.** `verify_318.py` **36/36** (29 da spec + 27b + 6 da revisão adversarial; 4 "deve falhar"), primeira
rodada em `verify_318_primeira_falha.txt` (1/30). Mutações acusadas (DKIM, outra conta, nome de um termo, duplicata
no núcleo, repasse pela Comercial). `npm run typecheck` verde nas três SPAs. Tela aberta em `/pix`, Home e página
do evento (confirmar, pergunta de duplicata → anexar). Migration: upgrade/downgrade/upgrade num clone do espelho
(`manto_local_318` — o `manto_local` compartilhado está no head da 310).

**Ensaio** (`ensaio_318.py`, caixa real só leitura, 334 PIX de 01/06 a 21/10, banco com rollback, gabarito de 21/10;
só contagens): **0 ligação automática errada**. Sem ninguém responder o "É esta?": 41/248 PIX de venda ligam
sozinhos (17%); respondendo o "É esta?" (cada confirmação ensina o "já pagou antes"): 69/248 (28%). Somando a fila
com a venda certa entre as sugestões, ~81% dos PIX de venda ficam a zero ou um clique. **SC-002 (≥ 1/3 sozinho) não
foi atingido**: o freio é o nome (só ~metade dos pagadores tem o nome da cliente) e valores repetidos entre vendas.
O ensaio não teve o nome do sócio nos pagadores próprios nem os avisos históricos da Prime (o filtro é de 22/10).

**Revisão adversarial.** 13 achados, todos corrigidos (e-mail forjado com domínio parecido passava como autenticado;
conciliação podia engolir um pagamento de mesmo valor; nome de um termo; corrida comprovante × thread; exclusão de
pagamento de PIX deixava o PIX órfão; repasse sem validação; par da Prime reusado; "LTDA"; anexar no cancelado;
aviso que quebrava sumia; mês do resumo em UTC; auditor; edição do evento).

**Decisão de 23/10 — o comprovante é tarefa, não PDF do e-mail.** O aviso do banco não traz as informações de fato
nem prova que o PIX não foi estornado: o PIX entra como recebido e vira a tarefa "incluir o comprovante" — sino do
Financeiro, aba "Sem comprovante" em `/pix`, linha na Home; Comercial, Financeiro e Superadmin incluem o PDF (o
recebido não muda; a tarefa some do sino). `verify_318.py` **37/37** (cenário 36).

**Depois do deploy (dono).** Em `/pix` → Configuração: número das contas Inter MEI e Inter Prime ("na conta …" do
aviso), acrescentar o nome do sócio aos pagadores próprios, **ligar**; no dia seguinte, conferir a faixa de saúde e as
primeiras ligações. Follow-up recomendado: link InfinitePay por venda (`docs/05` 148).
### 317 — O contrato da ClickSign se liga sozinho à venda e a comercial cobra em um clique   (317-contratos-clicksign · 2026-10-22 · migration `d3c7a1e5b317`)

> **EM PRODUÇÃO desde 23/10/2026 ~19h (deploy em lote); desligada até o token entrar no Render.** Nível 1, worktree `C:\tmp\mp317`. Esteira completa (specify → clarify → plan
> com Portão 0 → checklist 35/35 → tasks → analyze com refutação contra o código, 20 achados aplicados →
> implement → converge). `verify_317.py` 26/26, zero conexão de saída.

**O pedido.** "Vincular os contratos do ClickSign com os clientes, deixar isso de forma mais clara e automatizar
sem ação humana — no máximo para verificar se de fato é esse. Ficar claro: precisa cobrar esse contrato, esse aqui
foi assinado, não precisa cobrar mais. Igual à cobrança de valor, um botãozinho para cobrar contrato, com uma
mensagem explicando: o ClickSign te manda uma mensagem pelo WhatsApp, numa conversa com o ClickSign, é só clicar
lá e assinar."

**O que se descobriu.** A comercial transcreve o formulário da Manto para um "Fluxo com formulário" da ClickSign
(conta PRIME DREAMS LTDA, plano Plus Automação), que gera o contrato com o nome `DDMMAAAA + (DD) NNNNN-NNNN +
Tema` e o manda à cliente pelo WhatsApp, com 5–6 dias de prazo (vencido, cancela sozinho). O sistema não sabia
de nada: só 7 de 60 anexos marcados "assinado" (só o Superadmin marca) e o histórico gravava "Adicionou contrato
assinado" sempre. O webhook do CRM antigo (021) nunca funcionou (lia uma coluna inexistente → 401 sempre). A API
v3 só responde com "E-mail do usuário da API" preenchido no painel (configurado em 22/10 com o administrador).
Ensaio só leitura na conta real: 237 envelopes desde 01/06 → 144 ligariam sozinhos contra o espelho de ~20/10.

**Decisões do dono (22/10).** O botão só copia a mensagem (o lembrete da ClickSign por WhatsApp é cobrado à parte)
e registra quem cobrou; fica no menu ⋯ do evento e em cada linha da Home; COMERCIAL e SUPERADMIN cobram e
confirmam, o FINANCEIRO só vê; gerar o contrato pela API fica para outra feature. No clarify: cortesia entra;
"Venda sem contrato" só nos próximos 30 dias; vermelho com prazo hoje/amanhã ou evento em até 7 dias.

**Como ficou.**
- **A ClickSign é a fonte; o aviso não decide.** Toda passada pede `filter[modified]` desde o marco e grava em
  `clicksign_documentos` (idempotente pelo envelope). O aviso (`POST /api/webhooks/clicksign`, HMAC do corpo
  bruto, o primeiro do repositório) só dispara a passada; a conferência de 30 min (thread com lock) cobre aviso
  perdido; `flask clicksign-sincronizar --desde 2026-06-01 [--aplicar]` traz o passivo.
- **Vínculo**: nome normalizado (NFC — a ClickSign devolve "Ç" decomposto), data em `DD-MM-AAAA`/`DDMMAAAA`/
  `DMMAAAA`, telefone do nome conferido com o do signatário; candidata = venda viva com qualquer dia do grupo na
  data e telefone igual (chave DDD + 8 últimos) na ficha, nas contratantes ou no formulário ligado; empate → tema;
  sem candidato, cancelada, telefone divergente ou data ilegível → "A conferir". Desligado não religa sozinho.
- **Situação da venda** (julgada pelo grupo inteiro — agrupar não move linhas): vigente = em processo mais
  recente, senão um assinado vence qualquer cancelado; assinado manual (fora os PDFs automáticos) continua valendo.
- **PDF assinado** entra sozinho em `event_contracts` (`_add_contract_record`, autor "ClickSign (automático)"), uma
  vez só; o Superadmin que exclui não o vê voltar.
- **Telas**: bloco "Situação do contrato" no evento, painel "✍️ Contratos" na Home (só festa futura em "A
  conferir"), chip do Resumo e coluna de `/vendas` pela mesma situação; "📝 Cobrar contrato" no menu ⋯.
- **Segurança**: token só na env (`CLICKSIGN_ACCESS_TOKEN`, `sync: false`), trava `_suppress_clicksign()` no mesmo
  commit do cliente, segredo do aviso no `SiteSetting` (revogável; inofensivo porque o aviso não decide).

**Pegadinhas.** O token foi **regerado** em 22/10 (o anterior apareceu num print do chat). `requests` passa por
`socket.socket.connect`, não por `create_connection`: o disjuntor da 310 não pegaria escape (o do `verify_317`
pega os dois). O `manto_local` está na revisão da 310 (`e8b4a1c7d310`): a migration da 317 foi aplicada direto
(DDL) sem mexer no `alembic_version`. A 310 também parte de `c5d2f7a9e306`: quem mergear por último reencadeia.

**Verificação.** `specs/317-contratos-clicksign/verify_317.py` 36/36 depois do converge (26/26 antes; primeira rodada 3/26 em
`verify_317_primeira_falha.txt`); `npm run typecheck` (três apps) e `ruff` limpos nos tocados; tela aberta como
COMERCIAL e FINANCEIRO (evento, menu ⋯ com o texto copiado conferido, Home a 375 px sem rolagem horizontal);
`verify_299`, `verify_312` e `verify_306` de novo.

**Converge (23/10).** Avaliação independente achou 22 lacunas (4 altas: anexo que não era tentado de novo, "outro"
ligado à mão que sumia, uma falha travando a passada inteira, N+1 nas sugestões), todas resolvidas (T038–T059,
`pesquisa/converge-2026-10-23.md`); verify foi a 36/36. Decisões que ficaram: o documento vigente é o **mais
recente** (remarcação vencida não volta a "Assinado"); a marca manual vence documento em processo/vencido;
desligar tira o PDF automático da venda errada; a simulação não escreve nada.

**Antes de ligar** (quickstart §3, à noite): colar `CLICKSIGN_ACCESS_TOKEN` no `manto-backend`; `flask
clicksign-webhook --registrar --aplicar` (URL do endereço público); `flask clicksign-sincronizar` (simulação, desde
01/06) → `--aplicar`; contrato de teste de ponta a ponta; avisar a comercial.
### 315 — O Comercial pede o cancelamento e o Superadmin decide   (315-pedido-de-cancelamento · 2026-10-22 · migration `d8b4e15f2c31`)

> **EM PRODUÇÃO desde 23/10/2026 ~19h (deploy em lote)** (worktree `C:\tmp\mp315`). Nível 1. Item 2a do backlog de setembro
> (`docs/backlog/`), sobre a 306 (o cancelar com dinheiro) e a 312 (o cancelado fora das listas).

**O porquê.** O "Solicitar exclusão" da 224 existia e ninguém usava: o pedido não avisava ninguém, não dizia o que a
cliente combinou e não fechava sozinho quando o Superadmin cancelava. A reconferência de 22/10
(`specs/315-pedido-de-cancelamento/pesquisa/reconferencia-2026-10-22.md`) achou **um pedido real parado desde 07/10**
(evento de 12/12, com venda), feito por uma Comercial e marcado "sumiu do Google" seis minutos depois — com seis
avisos de sumiço no sino e nenhum lido. O pedido em si não tinha aviso nenhum.

**O que mudou.**
- **Pedir** (`POST /api/events/<id>/pedido-cancelamento`, Comercial ou Superadmin real): motivo; no 1º dia de uma
  venda com outro dia vivo, todos os dias ou só este; a devolução combinada na forma do cancelar da 306 (Tudo/Parte/
  Nada, valor, quem recebe e PIX; num dia só, Parte/Nada e o novo valor da venda; na venda virtual, só o motivo).
  Recusas na ordem da 306 (cancelado → ensaio → cachê pago → campos → cachê pago dos outros dias → `pedido_pendente`).
  Cada Superadmin ativo recebe `evento.pedido_cancelamento` na mesma transação (`urgent` em até 7 dias ou já passado).
- **Decidir**: só o Superadmin real — recusar (`DELETE …`, motivo opcional), cancelar (o ato da 306 fecha o pedido de
  cada dia em `ao_cancelar`) ou excluir o vazio. Quem pediu recebe uma resposta por pedido (`evento.pedido_decidido`):
  recusado com o motivo, "Evento cancelado", "Dia dd/mm cancelado — a venda segue / passou para o dia dd/mm", "Evento
  excluído" (sem link). Pedir e recusar por `UPDATE` condicional: duas ações ao mesmo tempo dão um vencedor e um 409.
- **Ver**: o quadro "Cancelamento pedido — aguardando o Superadmin" com o corte da Q6 (todos veem que há pedido;
  motivo e devolução, quem trata do cancelamento; nome e PIX, Financeiro, Superadmin e o autor); a frase dos pedidos
  na faixa do topo; o selo neutro "Cancelamento pedido" no Mês, Dia, Lista e busca (também nos outros dias de uma
  venda com pedido de "todos"); "Evento em confirmação" no portal; a página vira "Cancelamentos", com alcance e
  devolução na fila.
- **Contrato velho**: `/solicitar-exclusao` segue nas mesmas views (bundle de antes do deploy) — dívida 148. O pedido
  de antes (o do 1350) fica "sem devolução informada", lido como "todos". Sai o `EventLog` em horário de SP da 224
  (parte da dívida 76).

**Premissas da Session 2026-10-22** (contestáveis, na spec): pedido aceito no evento marcado "sumiu do Google" e não
decidido pelo "Devolver ao Google"; ensaio e dia com cachê pago não recebem pedido; a devolução segue a forma da 306 e
o pedido não confere dinheiro; nome e PIX só para Superadmin, Financeiro e o autor.

**Verificação.** `verify_315.py` 28/28 (primeira rodada vermelha guardada em `verify_315_primeira_falha.txt`: 2/28);
regressão 306 67/69 (base), 312 27/27, 303 44/44, 311 8/8, 302 22/22. **Pré-merge**: a 310 (pronta, não publicada)
também desce de `c5d2f7a9e306` — quem entrar por último na `main` repõe o `down_revision`.
### 319 — O aviso de gasto extra diz o que é   (319-aviso-gasto-extra · 2026-10-22 · sem migration)

> **EM PRODUÇÃO desde 23/10/2026 ~19h (deploy em lote).** Nível 2 (um e-mail, sem migration). Detalhe: `specs/319-aviso-gasto-extra/spec.md`.

**O pedido.** O dono mandou o print da tela bloqueada: dois avisos idênticos "Novo gasto extra cadastrado —
aprovação pendente", com a prévia repetindo o assunto e emendando "Manto Produções Olá, João!". Não dava para
saber o que era nem distinguir um gasto do outro. Decidiu: valor primeiro no assunto e botão para a tela.

**O que mudou.** `send_new_expense_alert_email`: assunto `Gasto extra R$ X · descrição`; preheader com
categoria · quem lançou · pagamento · comprovante · evento — dd/mm, mais enchimento invisível; corpo com
todos os campos e botão "Revisar gasto →" (`/gastos`, mesma base do aviso de ensaio).

**Pegadinha.** O celular mostra o assunto e o **preheader** — não o corpo. Se o preheader for curto, ele emenda o
texto do corpo (cabeçalho "Manto Produções" + saudação). O enchimento `&#847;&zwnj;&nbsp;` corta isso. Este
e-mail também passou a escapar o texto do usuário; os outros de `email_service.py` ainda não escapam (dívida).
### 316b — O guia de texto da 316 entra na constituição (Princípio XV)   (316b-guia-de-texto · 2026-10-23 · sem migration)

> **EM PRODUÇÃO desde 23/10/2026 ~19h (deploy em lote).** Nível 2 (só documentação e harness).

**O pedido.** "O Claude sempre, quando vai fazer algo, deve olhar a constitution ou algum arquivo do tipo
para escrever os textos, correto? Preciso que altere nesse arquivo as diretrizes para bons textos escritos,
seguindo o padrão do que fizemos."

**Por quê.** A entrada da 316 diz que o guia e o glossário ficaram na spec da 316 e que ela é a fonte para
texto novo. Mas nenhuma sessão abre aquela spec por conta própria. O que entra em toda sessão é o
`CLAUDE.md`, que aponta para a constituição por número de princípio, e a constituição é o que o plano e o
checklist cobram. **Esta entrada corrige a da 316: a fonte agora é a constituição, Princípio XV.**

**O que mudou.**
- **Constituição 3.1.0, Princípio XV, "Texto que o usuário lê"**. Traz:
  - o alcance: tela, e-mail, PDF, mensagem copiada, erro da API;
  - a regra de ler a tela inteira antes de escrever;
  - o tom por superfície: interno operacional, público lúdico e claro, portal cordial, WhatsApp copiado
    em tom de conversa;
  - o glossário: Inserir/Ver/Excluir comprovante, Situação, Excluir × Remover, verbos fixos, estado vazio,
    grafia, caixa, contagem e vocabulário de domínio;
  - o que não se toca: identificador, enum, string comparada em lógica, CSV, texto jurídico e texto
    assinado pelo dono.
- **Portão novo** "texto revisado pelo XV". **Redação do V**: "Salvando…", "excluir, remover".
- **Ponteiros**:
  - `CLAUDE.md` §5: "antes de escrever qualquer texto que o usuário lê, leia a constituição §XV";
  - `docs/00` §5;
  - linha XV no Constitution Check do `plan-template`;
  - CHK010 no `checklist-template`;
  - tarefa de polimento no `tasks-template`;
  - nota de "guia vigente" na spec da 316.

**Verificação.** Só documentação. O XV foi conferido contra o que a 316 decidiu: os 505 textos, as 3
recusas e as dívidas 145–147 do `docs/05`.

### 316 — Revisão de português e tom em todas as superfícies   (316-tom-dos-textos · 2026-10-22 · sem migration)

> **EM PRODUÇÃO desde 22/10/2026 ~10:36** (merge `9e8ee232`, a pedido do dono, em horário comercial: ~2 min de 502
> até o backend voltar com JSON; o bundle `index-DKBwlFhg.js` traz o texto novo). Nível 2 (só texto, sem migration,
> sem regra de negócio).

**O pedido.** "Faça uma varredura inteira no sistema interno e todas as páginas externas também por
checagens de português. Ajuste o tom, algumas coisas parecem largadas. Exemplo: Colocar comprovante >
inserir comprovante. No interno ajuste para operacional, eficaz e claro. Deixando em páginas externas em
tom mais lúdico, mas ainda assim com muita clareza." O dono aprovou a amostra e pediu "revise, altere e
faça push, com atenção para fazer sentido com o restante da página".

**O guia e o glossário** ficaram em `specs/316-tom-dos-textos/spec.md` — é a fonte para texto novo:
interno operacional (imperativo curto, confirmação é fato), público lúdico e claro, portal cordial;
"Inserir/Ver/Excluir comprovante", "Situação" (não "Status") em cabeçalho/rótulo/filtro, "Excluir" (apaga)
× "Remover" (sai do vínculo), "Nenhum X registrado ainda.", "e-mail", "Superadmin", "a cliente", "Ex.:", "…".

**O que mudou** (505 trocas em 168 arquivos; só texto visível). Dois exemplos por família:
- Verbo de conversa → ação: "até alguém pôr o valor" → "inserir o valor" (`ValoresBlock`); "Não dá para
  desfazer." → "Esta ação não pode ser desfeita." (`PagamentosPage`).
- Comprovante/anexo: "+ Adicionar comprovante" → "+ Inserir comprovante" (`PagamentoBlock`); "Adicionar
  pagamento" → "Inserir comprovante" e "Abrir" → "Ver nota" (`FinanceiroSection`).
- Situação: cabeçalhos de Comissões, Gastos Extras, Fila 3D, Painel de Marketing, DRE; "Todos os status"
  → "Todas as situações"; API "Status inválido para este item" → "Situação inválida…".
- Excluir × Remover: "Tirar da escala" → "Remover da escala" (`CastingSection`); "Remover esta
  observação?" → "Excluir esta observação?"; vídeo/moldura da tag NFC: "Remover" → "Excluir" (apaga do
  servidor); "Tirar do funil" → "Remover do funil".
- Confirmações e vazios: "Pronto. A ficha já está na base de clientes." → "Ficha salva na base de
  clientes."; "Nada aqui ainda" → "Nenhuma postagem ainda."; "Tudo em dia por aqui. 🎉" sai.
- "aqui" apontando para a tela: "as respostas aparecem aqui" → "nesta lista" (Formulários,
  Notificações, Tags NFC, Marketing).
- Title Case em cartão/botão: "Dados do Evento", "Ajustes Finos", "Gerar Orçamento", "Ver Detalhes para
  Impressão", "Salvar e Aprovar", "Resetar senha" → "Redefinir senha", "Sync" → "Sincronização".
- Público (pontual): "uns minutinhos" → "alguns minutos" (`lojaTema`, e-mail da reserva); "Esse horário"
  → "Este horário"; "Anexe a foto do rosto." → "Escolha a foto do rosto." (botão "Escolher arquivo");
  "email" → "e-mail"; "..." → "…".
- Portal: "Deu um erro do nosso lado… Já estamos avisados." → "Houve um erro do nosso lado… Nossa equipe
  já foi avisada."; "Conte o que aconteceu" → "Descreva o que aconteceu"; "Tudo certo! Sua nova senha
  já está valendo." → "Sua nova senha já está ativa."
- E-mails: "Confirmar leva um toque" → "Confirmar é rápido"; "Você será solicitado(a) a criar…" → "No
  primeiro acesso, você vai criar…"; gasto extra "Acesse o sistema" → "Acesse a plataforma".
- API: "Explique o motivo do cancelamento." → "Informe o motivo…" (`cancel_ops`, ×4); "Esse email já
  existe." → "Este e-mail já está cadastrado." (`user_ops`); "Outra pessoa mexeu neste evento" →
  "alterou"; "YYYY-MM-DD" → "AAAA-MM-DD"; "Dados inválidos" → "Informe o nome e os preços do item
  especial."
- De passagem: o convite por WhatsApp sem acento ("Ola… Voce… Cache… Horario", `lib/eventDetail.ts`);
  "1 avaliações" (`FeedbackSection`); e-mail interno "Olá, Olá!" para usuário sem nome (`email_service`,
  agora "Olá, equipe!").

**Como foi feito.** Dez revisores em paralelo, cada um lendo os arquivos inteiros da sua área (pages em
três fatias, EventDetail, components, subpastas + lib, público, portal, e-mails/PDF/`@manto/ui`, API)
e propondo `antes → depois` com unicidade conferida; revisão uma a uma (3 rejeitadas: "Oi" nas
mensagens de WhatsApp, ponto antes do ✓, cabeçalho do CSV de comissões; 8 ajustadas); aplicação por
substituição exata preservando CRLF e UTF-8 (+509/−510 linhas, sem mojibake, sem BOM).

**Verificação.** Sem `verify_316.py` (não há regra). `npm run typecheck` (três apps) verde; `py_compile`
nos 30 `.py`; `ruff check` só com os 3 avisos que a `main` já tinha (`producao_ops.py`). Telas abertas no
Browser pane contra o `manto_local`: Home, evento, Pagamentos, Clientes; loja e cadastro a 375px;
login e avaliação do portal.

**Fora de escopo** (dívidas 145–147 no `docs/05`): "super admin" comparado por texto em
`figurino_producao_write.py:223`; rótulos do menu e títulos de módulo em Title Case; cabeçalho do CSV;
mensagens técnicas e com enum; "Google Calendar" × "Google Agenda"; o e-mail do prazo (311), o termo e
a frase do PDF do orçamento, que são texto do dono.

### 313 — Desconto negociado e PIX que vale o maior na calculadora; o acréscimo entra uma vez e o BV é calculado sobre tudo   (313-desconto-e-pix-na-calculadora · 2026-10-21 · sem migration)

> **EM PRODUÇÃO desde 22/10/2026 ~04:58** (merge `merge: 313 — …` sobre a `main` `c074657b`, a da 312; a pedido do
> dono, fora do horário). A `main` não andou desde a base da branch; a rodada final repetiu `verify_313` 18/18 e o
> retrato `main` × branch da 306 (DRE, Comercial, Home, Comissões, Planilha idênticos ao centavo).

**O pedido.** Item 3b do backlog de setembro, a parte 1 (a noite do desconto; os dias adicionais são outra entrega):
a comercial dá desconto quando a cliente "chora por desconto" e hoje não tem onde — fazia à mão ou com acréscimo
negativo. Plano `docs/backlog/3b-calculadora-desconto-e-dias.md`; spec em
`specs/313-desconto-e-pix-na-calculadora/spec.md`. As decisões do dono: o desconto é sobre o **total** (Q1 = A); a
comercial digita o % **ou** o valor final de uma duração (Q8 = B); a proposta diz "de/por" e o % arredondado, e o 5% do
PIX vale o maior (Q3 = A, D4); no evento o PIX de quem recebe o BV continua digitado (Q2 = C), o "valor antes do
desconto" nasce com o cheio e a venda com o final (D3); o acréscimo manual entra **uma vez** em qualquer duração e o BV
em % é calculado sobre o valor com os acréscimos, antes da nota (Q7); o BV em reais continua, entra uma vez e encolhe
com o desconto, e a linha nova de BV nasce com "%" (Q9 = B); o BV acompanha a venda (3a-Q1 = B).

**O que mudou** (contrato em `docs/01` §3.13, "Feature 313"; telas em `docs/02` A.7 e `/events/new`; a ordem da conta
em `docs/04` §6, linha "Orçamento", e o BV pelo cheio em §1, invariantes do BV):
- **A ordem da conta numa função** (`quote_ops.aplicar_acrescimos`), para 1–4 h e a extra (`_preco_extra`): base → R$
  uma vez → % sobre a base → BV sobre tudo → nota → desconto. Vale só no orçamento marcado `versao_conta: 2`; todo
  leitor do salvo pergunta pela marca (`snapshot_v2`) e, sem ela, faz a conta de antes.
- **O desconto** em % ou pelo valor fechado de uma duração (o % exato vale para as outras); o `quote` traz o cheio, o
  final, o PIX (`max(5, d)` sobre o cheio) e o BV a repassar com o desconto e no PIX; mensagem e PDF com "de/por";
  memória com "Desconto (N%)" e "BV a repassar". O % da proposta e o selo do evento: uma casa, **para baixo**.
- **O evento**: o Novo evento e o vínculo 273 gravam o cheio em `sale_value_gross` e o final em `sale_value`; o BV
  (305) e a dedução da duração usam o **cheio** como denominador; o prefill ganha `bruto_*`, `extra_por_horas` (5 a 24
  h) e `valores_final` por linha de acréscimo.
- **Telas**: o bloco "Desconto negociado", o card Resultado (cheio riscado, PIX, BV a repassar), o orçamento gerado,
  o selo "−N%" do histórico, o Novo evento e o editor de acréscimos (a linha de BV nasce em %).

**Decisões fixadas pela spec, não palavras do dono** (Session 2026-10-21, contestáveis): o desconto incide também sobre
o produto de tabela (309) e sobre o personalizado; o acréscimo negativo segue como acréscimo (entra uma vez e baixa a
base do BV); o que já foi cotado não muda, nem quando vira evento depois (020); o BV do evento encolhe pelo cheio; o %
da proposta e o selo do evento usam a mesma regra; os dias adicionais ficam para a outra noite.

**Quantos orçamentos a regra nova mudaria.** O gabarito de paridade (`gabarito_paridade.py`, na `c074657b`) recalculou
os 2.484 orçamentos do espelho pela conta nova sem desconto: **17** mudam, todos pelas exceções da Q7, conferidas
pela fórmula — 9 com BV e "Outro" (o BV passa a incidir sobre o "Outro") e 8 com duração extra e acréscimo em R$ (o R$
deixa de escalar com as horas); os outros 2.467 saem byte a byte. Nenhum deles muda de verdade: o salvo não tem a
marca e continua com a conta de antes. O converge achou uma exceção que o gabarito não alcança (o espelho não tem
orçamento com produto): **produto de tabela acima de 4 h com nota** pode sair R$ 0,01 diferente da conta de antes
(5 de 32 casos sondados na base × branch — a 309 fazia a régua em Decimal sobre o total com nota; a 313 refaz pela
base, na função única). Premissa contestável: fica a função única; nenhum orçamento de produção tem produto. Recontagem da produção em 21/10 (só leitura): 2.710 orçamentos; 267 vendas
desde junho, 92 com desconto dado à mão; 121 orçamentos acima de 4h, 11 deles com acréscimo em R$; 2 BV em reais;
nenhum acréscimo negativo; nenhum produto de tabela.

**Achados no caminho.** A reconferência do plano (`pesquisa/reconferencia-2026-10-21.md`), escrito em 01–02/10 contra a
`f6ad283`, mostrou que a 305 já tinha a função única do BV (`bv_que_acompanha`) e fixado o denominador e as réguas
acima de 4h que o desconto quebraria — daí a marca de regra no snapshot e o cheio no evento. O analyze (33 achados de
dois leitores, aplicados antes do implement) pegou, entre outros: a extra sem parte fixa precisava manter o
`round(bruto_4h ÷ 4 × h, 2)` de hoje para a paridade; o limiar de 5% do PIX em float; o `verify_309` a atualizar pela
Q7 (6h com BV e fixo de 200 → 4.158,00); a tela do vínculo 273 mostrando o BV cheio; a ordem de soma em float; a extra
do personalizado; a validação cruzada `bases` × `brutos`; valores Decimal vazando no `quote`. A **tela aberta** (T045)
achou dois defeitos da própria 313, corrigidos com cenário vermelho antes: o "fechar 2h por R$ 600" ficava preso
quando a comercial deixava só um produto (o seletor esperava um resultado que o servidor recusava) — agora o 400 traz
`duracoes_do_desconto` e a tela troca o seletor, **zerando o valor com aviso**, porque levá-lo para o preço de tabela
viraria 76% de desconto que ninguém negociou; e o BV no PIX numa linha própria. E três de antes, registrados no
`docs/05` (138–140): a memória que não fecha por R$ 0,01 no BV em meio centavo, a primeira linha do PDF no traço, o
"BV" duplicado no seletor. No celular, a tabela da Equipe esticava a calculadora a 737px em 375 (grade sem
`min-w-0`) — corrigido, porque escondia as colunas novas.

**Converge (T048).** Três revisores só de leitura (núcleo; evento e leitores do salvo; telas e deploy cruzado), nada
CRITICAL. Viraram o cenário 17 do verify, vermelho antes, e as tarefas T050–T062: o desconto que zera uma duração
(R$ 0,005 nas 4h, 99,9999%) dava 500 com BV — agora 400 no campo; o `desconto_valor` booleano caía na mensagem da
duração; abaixo de 0,1% a proposta dizia "desconto de 0%" — agora fica só o "de/por" (premissa contestável); o PDF
decidia o "PIX = o mesmo valor" por outra regra que a mensagem (`pix_vale_o_desconto`, regra única); snapshot forjado
no `/salvar` (valor não numérico, NaN, extra acima do cheio, `desconto_aplicado` que não bate com as colunas) dava 500
ou NaN no prefill — agora cai no caminho de antes. Na tela: o selo do valor de venda dizia "4,9%" onde a proposta diz
"5%" (3.571,43 com 5%: o % recalculado dos centavos arredondados) — agora o maior % compatível com o centavo; o
"Recalcular" de um "fechar [extra] por R$" zerava o valor; com o backend de antes a calculadora dizia "Fecha 2h por"
o cheio — agora avisa e não deixa gerar; trocar as horas da extra levava o R$ negociado para outras horas; o campo %
apagava o "0" do começo; acima de 24 h o Novo evento mantinha o preço da duração anterior.

**Verificação.** `verify_313.py` 18/18 duas vezes seguidas com o gabarito (o 17 é o do converge) (a primeira rodada, contra a `main`, em
`verify_313_primeira_falha.txt`: 5/17). Regressão: `verify_305 --regressao` 68/68, `verify_307` 17/17, `verify_309`
19/19 (atualizado pela Q7), `verify_235` verde. `verify_273` dá 8/15 na base e na branch (não é da 313); `verify_190`
está morto desde a 235 (importa `EducaMantoPackage`). Typecheck das três SPAs e `ruff check` limpos (o I001 de
`app/calendar/routes.py` já estava na base). Tela aberta no backend do worktree (Google dublado) com Comercial e
Superadmin descartáveis, em desktop, 375 px e tema claro; o PDF aberto de verdade.

### 312 — O cancelado sai de toda lista e só se vê onde se trata do cancelamento   (312-cancelado-fora-das-listas · 2026-10-20 · sem migration)

> **EM PRODUÇÃO desde 21/10/2026 ~18:20** (merge `merge: 312 — …` sobre a `main` `b003b842`, que trouxe a 185b e a
> 299b; a pedido do dono). Na branch nasceu sobre a `5c298ac5`; antes do merge a `main` do dia entrou nela e a rodada
> repetiu: `verify_312` 27/27, `verify_299b` 7/7, `verify_306b` 8/8, `verify_303` 44/44, `verify_196` 55/55.

**O pedido.** Item 1c do backlog de setembro, a terceira entrega da 303 (D34): "Evento cancelado não deve ficar mostrando
para o talento. Ver esses eventos cancelados deve ser uma função apenas de uma parte específica do sistema, para filtrar
cancelados e ver o que houve. Não deve ser algo que fica poluindo o calendário e outras coisas." Doze dúvidas respondidas
em cinco rodadas (plano `docs/backlog/1c-sinalizar-e-filtrar-cancelados.md`, seção 7); spec em
`specs/312-cancelado-fora-das-listas/spec.md`. O incidente de 20/10 de manhã (o motivo de um cancelamento à vista de
todo interno, que levou à 306b) é o caso que a Q9 resolve.

**O que mudou** (contratos em `docs/01` §4.3, "O cancelado fora das listas"; telas em `docs/02`; invariante e fluxo em
`docs/04` §1, "Depois do ato"):
- **Listas**: o Dia (API e Jinja) e a busca (antes do limite) passam a esconder o cancelado — Mês e Lista já escondiam;
  saem também do seletor por data, dos candidatos do formulário, das listas Jinja de shows e de eventos para agrupar,
  da ficha do talento (histórico e os quatro números), da ficha da cliente (lista; `cancelamentos {quantidade,
  retido}` à parte), da Fila 3D e das pendências de presente, do conflito de agenda (três cópias) e do painel do grupo
  do principal vivo; o rótulo "(N eventos)" conta só os vivos.
- **A tela do cancelado** é só consulta: `cancel_ops.exigir_evento_vivo` (409 `cancelado` para todo papel) em toda
  escrita da tela, no despachante Jinja inteiro e em "Imprimir fichas"; livres as portas da 306 e da 306b e os desfazer.
  `cancel_ops.recusar_se_cancelado_para_ligar` recusa no núcleo, antes de e-mail ou Google, o que ligaria algo novo.
  O detalhe manda `somente_consulta` e `desfazer_*`; a tela esconde o que grava e recarrega o evento na recusa
  (`aoRecusarMutacao` no QueryClient). **Q9**: motivo e autor só com `show_comercial`, também no Log do Jinja.
- **Casting (Q10)**: `casting.cancelados_a_avisar` na Home; no cancelado só Casting e Superadmin tiram da escala, e só
  tiram; o último a sair marca o sino lido.
- **Página de Cancelamentos**: Superadmin e Financeiro; `mes` e `devolucao`; total retido; sai o `devolucao` legado.
- **Card "Cancelamentos do período"**: `cancel_ops.painel_de_cancelamentos`, a mesma forma na DRE e no pipeline.
- **Coisas ligadas**: `situacao`/`event_situacao` em tags, formulários e pedidos de figurino; selo "Cancelado";
  a avaliação pública responde 410 e a ficha de figurino do portal diz que o evento foi cancelado.

**Decisões fixadas pela spec, não palavras do dono** (Session 2026-10-20 da spec, contestáveis): a ficha da cliente
deixa de listar o cancelado (a 306 o mantinha marcado); a frase da spec da 306b "Financeiro e os demais veem o motivo"
**fica superada pela Q9**; a trava não alcança rotas com regra própria (venda e motivo); o Jinja recusa toda ação no
cancelado; o card usa os nomes de `paineis.cancelamentos` da 306; sai o `devolucao` legado.

**Achados no caminho.** A reconferência do plano (`pesquisa/reconferencia-2026-10-20.md`) mostrou que a 306 já tinha
feito metade do terreno e mudado premissas (booleanos `cancelado`, a ficha da cliente, a rota do motivo). O analyze,
conferindo as tarefas contra o código, achou 30 correções antes do implement — as maiores: rotas de escrita sem trava
(`POST …/sync`, que no cancelado puxaria do Google e mandaria e-mail de remoção; vaga vazia; ensaio legado; dispensa do
3D; apagar avaliação), o Log do Jinja mostrando o motivo, o cachê zerado ao tirar da escala, e o filtro de devolução
que precisa olhar o resumo (grupo), não o `event_id`. O cenário 6 do verify achou mais uma lista Jinja de escolha
(`groupable_events`). A regressão da 306 mostrou que a primeira regra do `assign` (qualquer `cache_value` no corpo →
409) quebrava a remoção legítima `{talent_id: null, cache_value: null}`: virou "cachê diferente do gravado".

**Produção em 20/10** (só leitura): 2 cancelados, os dois com venda — o 388 (pela 306) e o **1358**, cancelado em 02/10
pela regra velha (sem congelamento: a 306 o trata como `legado`, retido = pago − devolvido). FINANCEIRO segue com zero
usuários.

**Converge (T076).** Quatro revisores só de leitura, um por área (listas, trava, página e card, telas); nenhum achado
CRITICAL nem HIGH. Os confirmados viraram os cenários 24–26, escritos e rodados vermelhos antes das correções
(T078–T098 no `tasks.md`): o filtro "A devolver" trazia os N dias de um grupo "todos" (o satélite carrega as
devoluções do grupo no resumo — agora casa só as do próprio dia); `?mes=9999-12` dava 500; a página mostrava o motivo
no "Ver como Casting"; o "Agendados" da Home do Ensaio e a tela Jinja do show listavam o ensaio cancelado, e a do
principal vivo o dia cancelado; "(1 eventos)" num principal cujo único dia caiu; o selo "já trabalhou com a Manto" e o
filtro "personagem" contavam vaga de cancelado; os faltantes do figurino a contavam e o "associar" gravava nela
(dívida 134, quitada); a lista de Formulários sem o selo; `solicitar-exclusao` respondia 400 sem código; vincular o
próprio ensaio cancelado passava; o Log do `ensaio_detail` mostrava o motivo; a Comercial perdia documento e
nascimento do elenco no cancelado (efeito do `can_confirm` zerado); recusar convite no portal mandava o sino
"convite recusado" e não fechava o pedido ao Casting; `{travel_cache: null}` ao tirar da escala apagava o adicional de
transporte. Na tela: a frase do servidor some com o formulário que desmonta na recarga — agora a caixa do cancelado a
mostra; o WhatsApp da escala é o mesmo da Home; a página manteve o "pago no grupo · venda no 1º dia" da 306, os
filtros de pé no erro e o campo de mês que funciona no Firefox; a Home agrupa por evento. Para conferir o selo "já
trabalhou" sem ligá-lo em talento real do espelho, a régua virou `routes.ids_de_quem_trabalhou` (consulta pura).

**Verificação.** `verify_312.py` 27/27 (a primeira rodada, contra o código da `main`, em `verify_312_primeira_falha.txt`:
6/24, só as guardas que já valiam; a dos cenários do converge, contra o HEAD `344d127b`, no scratchpad). Depois do
converge: 27/27 duas vezes; `verify_306b` 8/8, `verify_303` 44/44, `verify_196` 55/55, `verify_306` 66/69 (a mesma
base — 14b, 20 e o 23). Regressão: `verify_306b` 8/8; `verify_306` com a base conhecida (14b e 20 exigem a
`main` de antes da 306) **mais o 23**, o retrato main × branch, que acusa a mudança de contrato da ficha da cliente
(239 diferenças, todas `events[].cancelado` — a chave saiu) e volta a ficar verde quando a 312 estiver na `main`
(dívida 136). `verify_303` 44/44 e `verify_196` verdes; `verify_145` (1 falha) e `verify_cancelamento_evento`
(26/44, dívida 129) dão o mesmo resultado na `main` `5c298ac5` — não são da 312.

### 185b — As tags do catálogo se separam pela vírgula   (185b-tags-por-virgula · 2026-10-21 · sem migration)

> **EM PRODUÇÃO desde 21/10/2026 ~18:17** (merge `b003b842`, a pedido do dono). Nível 2 (hotfix da 185): só frontend, sem migration.

**O pedido.** "As tags quando classifico algo no catálogo ficam tudo junto, não fica separado por
vírgula."

**A causa.** O `ChipInput` só separava quando o navegador avisava a tecla ",". O teclado do
celular manda `key: "Unidentified"`, então a vírgula entrava no chip; colar uma lista dava um chip
só; e o texto digitado sem Enter sumia ao salvar. O servidor sempre partiu por vírgula ao gravar,
então não há tag antiga para consertar.

**O que mudou.**
- O separador (vírgula, ponto e vírgula, quebra de linha) é tratado no texto: o que vem antes da
  última vírgula vira chip, e o resto continua no campo.
- O `paste` é lido antes do `<input>` apagar as quebras de linha.
- O texto pendente não vira chip no blur, porque o chip novo empurraria o Salvar no meio do clique.
  O formulário chama `commitPending()` (ref) no `handleSubmit`.

**Verificação.** O harness temporário no Browser pane usou o `ChipInput` real com um Salvar igual
ao do formulário e passou nos cinco casos: teclado real, clique real no Salvar com texto pendente,
vírgula sem tecla (celular), colar com `;` e quebra de linha, e clique em sugestão. Também
passou o typecheck do `internal`. Não há `verify_185b.py`: não há regra no servidor.

### 299b — A mensagem de cobrança se copia a qualquer momento   (299b-cobranca-a-qualquer-momento · 2026-10-21 · sem migration)

> **EM PRODUÇÃO desde 21/10/2026 ~18:17** (merge `190184da`, a pedido do dono). Nível 2 (hotfix da 299): uma regra num domínio, sem migration.

**O pedido.** "Tire o bloqueio de poder copiar o texto de cobrança de 2 dias. Para poder
copiar/cobrar em qualquer momento." Desde a 299 o item só ativava a partir do vencimento do saldo,
e o Comercial não conseguia cobrar antes.

**O que mudou.**
- `cobranca_ops.pode_copiar_cobranca` não olha mais a data. O `hoje` fica na assinatura.
- Ficam as travas em que não há o que cobrar ou quem cobra é outro evento: o principal ou avulso,
  sem `motivo_fora`, sem cortesia (agora explícito), sem valor e com saldo de pelo menos R$ 1,00.
- O título do item desativado passa a ser "Sem valor em aberto para cobrar". A mensagem não muda:
  ela já diz "com vencimento em DD/MM/AAAA", o que serve de lembrete.
- `docs/01`: "a partir do vencimento" vira "a qualquer momento".

**Verificação.** `verify_299b.py` dá 4/7 na `main` antiga (caem os cenários 1, 2 e 7, os de antes
do vencimento e sem vencimento) e 7/7 depois. O verify pegou ainda que a cortesia só era barrada
pelo `motivo_fora`, e a trava ficou explícita. `verify_299.py` segue 17/17. Typecheck do `internal`.

**Fora de escopo.** A lista de Cobranças da Home, as cores e os selos de vencimento não mudam.

### 311 — Aviso do prazo de pagamento (até 3 dias úteis) + a data do aceite no termo   (311-aviso-prazo-pagamento · 2026-10-20 · sem migration)

> **EM PRODUÇÃO desde 20/10/2026 ~17:40** (merge `merge: 311 — …` sobre a `main` `55bf437`, a
> pedido do dono, em horário comercial). Os e-mails só saem quando o comando rodar com `--enviar`.
> Nível 2: um comando de manutenção, um campo a mais no
> `/api/portal/auth/me` e uma frase na tela do termo. Spec: `specs/311-aviso-prazo-pagamento/spec.md`.

**O pedido.** A equipe costuma pagar o cachê em 2 dias úteis, e a base se acostumou. Quando o
banco atrasa para o terceiro dia, alguém sai mandando mensagem. O termo do portal diz "em até 3
(três) dias úteis após a realização do evento" desde a primeira versão (`terms.html`, commit
`37b61267`, 06/04/2026). O primeiro aceite registrado é de 30/04/2026. O dono quis avisar todo
mundo por e-mail, dizendo onde cada um vê o termo aceito, e pediu também a data do aceite na tela.

**A pegadinha.** "Todo mundo aceitou" não é verdade. No backup de 20/10 02:00, 181 dos 309 ativos
tinham aceitado e 128 não. Desses, 122 nunca criaram senha, e 30 já tinham trabalhado em evento sem
o aceite (dívida 132). Por isso o e-mail tem duas versões e nunca diz "você aceitou" a quem não
aceitou.

**O que mudou.**
- `flask campanha-prazo-pagamento` (`app/cli.py`), no molde do `campanha-fotos`: dry-run por
  padrão, dedup no `AuditLog`, devolução permanente vira lista de WhatsApp e uma conexão SMTP por
  lote.
- `send_prazo_pagamento_email` (`app/email_service.py`). O link de criar senha vai para quem não
  tem senha ou só tem a temporária: `must_change_password` nasce `True` no modelo, então a pessoa
  não sabe a senha que tem.
- `portal_account_ops.aceite_do_termo_para_exibir`: a coluna fica em UTC, só a exibição converte
  para São Paulo. Um aceite às 22h30 sairia com a data do dia seguinte.
- `terms_accepted_at` no `_talent_to_dict` (login, me, aceite). Na tela: "Você aceitou este termo
  em 12 de junho de 2026.". O campo é opcional no tipo, para o bundle novo não quebrar com o
  backend antigo durante o deploy.
- `TERMOS_PATH` em `portal_links`. O host `portal.*` redireciona `/termos` para `/portal/termos`
  mantendo a query.

**Verificação.** `verify_311.py` deu 8/8. Na prova de mutação (a coluna crua no lugar da conversão)
caem 3 cenários: 03, 05 e 06b. A tela `/termos` foi aberta a 375px com um aceite às 22h30 e mostra
o dia certo, sem rolagem horizontal. O typecheck passou. O `ruff` só acusa os dois avisos antigos
da `main` (`cli.py:325` F841, `portal_auth.py` I001). O dry-run no `manto_local` deu 288 a receber
(165 aceitaram, 123 sem senha própria) e 9 com devolução.

**Como rodar em produção** (Shell do Render, `manto-backend`), depois do deploy:
`MANTO_SEM_THREADS=1 flask campanha-prazo-pagamento` (confira) → `--enviar --limite 20` → `--enviar`.

### 306b — O motivo do cancelamento editável por Superadmin e Comercial   (306b-motivo-editavel · 2026-10-20 · sem migration)

> **EM PRODUÇÃO desde 20/10/2026 ~12:00** (merge `merge: 306b — …` sobre a `main` `d29166f`, a pedido
> do dono, em horário comercial). Nível 2
> (hotfix da 306), com um endpoint pequeno: o dono pediu como correção do que acabara de subir.

**O pedido.** Às 09:39 de 20/10, sete minutos depois do deploy da 306, uma Superadmin cancelou um
evento escrevendo no motivo o que a cliente tinha dito, e quis tirar o texto: o motivo aparece no
banner do evento para todo usuário interno, e o cancelamento não tem volta. O dono: "Faça com que
o motivo do cancelamento seja editável por superadmin e comercial"; sobre o histórico, "trocar no
histórico também".

**O que mudou.**
- `cancel_ops.editar_motivo_do_cancelado` (T1 `travar_grupo` → 409 `nao_cancelado` → 400
  `fields.motivo`) troca o motivo do evento e dos dias do mesmo grupo cancelados com o **mesmo**
  texto, que é o ato de "todos os dias".
- No `EventLog` e no `AuditLog` `event_cancelled` desses dias, o texto antigo vira o novo só logo
  depois dos prefixos que o ato grava (`Evento cancelado: `, `Dia cancelado: ` e
  `Evento cancelado com todos os dias do grupo de "…": `) e seguido de ` | ` ou do fim da linha.
- Cada dia ganha "Editou o motivo do cancelamento", sem o texto antigo.
- O gate é `pode_editar_motivo_do_cancelado`: Superadmin ou Comercial pelo papel real. A flag
  `can_edit_motivo_cancelado` segue o "Ver como".
- Na tela, o botão "Editar motivo" no banner abre o `EditarMotivoDialog`, e o campo do motivo no
  diálogo de cancelar ganhou "Aparece para quem abre o evento.".
- O dinheiro, a comissão, os avisos e o Google não mudam. O e-mail aos artistas e o sino do
  Casting nunca levaram o motivo.

**Verificação.** `verify_306b.py` 0/8 antes do núcleo (rota inexistente, flag ausente) e 8/8
depois:
- Comercial e Superadmin editam (o "Ver como" não muda o papel real);
- Financeiro e Casting levam 403; o vivo leva 409; o vazio leva 400, com o banco intacto;
- o grupo muda inteiro, e o dia cortado com outro motivo não;
- a troca é exata (motivo mais longo e texto solto ficam);
- a flag acompanha o papel.

Também: `verify_306.py` inteiro, que dá 67/69. Os dois vermelhos (14b e 20) são provas de
mutação que exigem a `main` de antes da 306, e a `main` agora já a contém. Typecheck, build e `ruff`. Tela aberta como Comercial
(desktop e 375px, sem rolagem lateral) e como Financeiro (sem o botão, 403 no servidor).

**Fora de escopo.** Esconder o motivo de algum papel (o histórico, "Log de atividades", já é só
do Superadmin), desfazer o cancelamento, e o motivo da solicitação de exclusão.

### 306 — Cancelar devolvendo o dinheiro: o que a Manto retém entra na DRE, na comissão e no BV na mesma proporção   (306-dinheiro-do-cancelamento · 2026-10-19 · migration `c5d2f7a9e306`)

> **EM PRODUÇÃO desde 20/10/2026 ~09:30** (merge `merge: 306 — …` sobre a `main` `8b0860d`, a pedido do
> dono, em horário comercial; rebaseada sobre a 308 e a 309, rodada 69/69 sobre elas). Item 1b do
> backlog de setembro (2ª das três entregas da 303; absorve a **224g**). Commits: `8ba8358`…`70211db`
> (spec, clarify, plano, checklists, tasks, analyze), `9ab4d49` verify antes do núcleo, `d43c961`
> fundação, `f8969f5` H1, `10faded` H2, `d777463` H3, `5e6103f` H4, `7c11364` H5, `daa4c17` H6 e o
> polimento e o converge. `verify_306.py` 69/69 cenários (96/96 linhas) com todas as variantes e mutações
> quebrando; `--regressao` com os 17 verifies antigos iguais à base (266 7/9 e 273 8/15 já vermelhos
> na base). Sem script nem variável de ambiente nova para o dono (SC-014).

**Motivação.** O dono, em 29/09: "evento cancelado e com 600 devolvido aparecendo como −600, sendo
que ele é +400". A devolução virava gasto extra no mês do cancelamento e o retido (pago − devolvido)
não aparecia em mês nenhum. A comissão já paga virava estorno com a **data da venda** e caía num
repasse que já tinha saído (o estorno 211, −R$ 92,39, nasceu em 17/09 com data de 21/08 — a 224g); a
"no banco" era paga cheia e a "a pagar" era cancelada inteira; abrir Comissões ou a Planilha zeraria
qualquer comissão do retido. O BV do cancelado continuava na Planilha pelo cheio. Venda de vários
dias só se cancelava desagrupando, o marcado "Sumiu do Google Agenda" não se cancelava (409
`sumiu_do_google`, "próxima entrega" da 303) e o cancelado não tinha como ser corrigido.

**O que mudou.**
- **Banco** (aditiva, só `create_table`): `event_cancellations` (um por evento, `UNIQUE(event_id)`:
  regime `venda`/`satelite`/`dia`/`virtual`, modo da devolução, venda, comissão cheia, taxa, custo,
  imposto, vendedor congelado, `sale_handed_over`, venda antes/depois no corte),
  `event_cancellation_bvs` (o BV congelado por acréscimo, com recebedor e PIX) e
  `event_cancellation_elenco` (uma linha por escalação × dia, com o Gasto Extra da multa).
  Cancelado sem linha é `legado` e segue lido como antes.
- **O ato** (`cancel_ops.cancelar_evento`): devolução **Tudo, Parte ou Nada** com prévia (o retido, a
  comissão e o BV do retido, o efeito em cada linha), recebedor e PIX do BV e imposto (com nota)
  obrigatórios; congela venda, BV e elenco; a devolução nasce como Gasto Extra **aprovado** e
  **travado** (só "Alterar devolução" a muda, entre o piso do que já foi pago e o teto); a comissão
  e o BV se **reconciliam por beneficiário** (a diferença vira ajuste ligado ao evento, no
  **primeiro repasse aberto**, nunca no mês da venda); os ensaios dos dias caem; o elenco recebe
  e-mail, o Casting e o Ensaio recebem sino; o Google sai depois do commit (e pela trava
  `CALENDAR_SUPPRESS_EVENT_WRITES` fora da produção). Quatro formas: avulso, **todos os dias** do
  grupo, **um dia** (corte: a venda do grupo diminui, com a devolução mínima) e a **passagem** (cancelar
  só o 1º dia passa a venda ao dia vivo mais cedo, que vira principal). Cachê pago (ou no banco) em
  dia alcançado recusa o ato (409 `cache_pago`, nomeando o dia). Multa ao elenco no ato ou depois
  ("Lançar multa ao elenco"), como Gasto Extra "Multa de cancelamento".
- **Relatórios**: a DRE (API e Jinja, ao centavo — `dre_ops.py`) ganha a linha **"Retido de
  cancelamentos"** no **mês do cancelamento**, menos o imposto, o BV e a comissão do retido; a
  devolução do cancelado sai dos gastos extras; o mês do evento fica sem nada. O retido conta como
  venda do vendedor **congelado** no Dashboard Comercial, em `/admin/desempenho` e na ficha da
  cliente. `paineis.cancelamentos` vai sempre no payload (o card é da 1c).
- **Correção do cancelado** (FR-047, só o **Superadmin real**): comprovantes, devolução, imposto,
  aba Comercial, acréscimos, parcelas, notas e reembolsos abertos a ele; cada correção recongela e
  refaz o retido, a comissão e o BV na mesma transação. Os demais papéis levam **409 `cancelado`**
  depois do gate de hoje.
- **Comissões e Planilha**: estado **"no banco"** (filtro e card), colunas tipo e ciclo,
  `commission_lines` no detalhe da Planilha (inclusive as negativas), o BV do retido no mês do
  evento com recebedor e PIX, a devolução e a multa no mês do cancelamento. A exclusão continua
  "apagando como hoje", mas o estorno dela nasce no primeiro repasse aberto (FR-036).

**RBAC.** Uma regra só, `cancel_ops.pode_editar_venda_do_cancelado(user)`, pelo papel real (o "Ver
como" não conta): o papel passa no gate de hoje, o estado recusa com 409. Os dois endpoints novos
(`PATCH /api/events/<id>/devolucao`, `POST /api/events/<id>/multas`) usam a própria regra como
gate (403). Onde a porta não recongela ("Editar tudo" com campo de venda, orçamento, exclusão,
agrupar/desagrupar/soltar dia, ações de dinheiro da tela Jinja), o 409 vale para todos, o
Superadmin inclusive. Detalhe por porta: `docs/00` §4 e `docs/01` §4.3.

**Rotas.** Novas: `PATCH /api/events/<id>/devolucao`, `POST /api/events/<id>/multas`. Alteradas:
`POST …/cancelar` (corpo com devolução, BV, imposto, alcance, venda nova e multas; recusas na ordem
`ja_cancelado` → ensaio → alcance → `sem_outro_dia_vivo` → `grupo_mudou` → `cache_pago` →
`devolucao_pendente` → campos → `max_devolucao_mudou`; o marcado deixa de dar `sumiu_do_google`),
`GET …/impacto-exclusao` (a prévia), `GET /api/events/<id>` (o resumo do cancelado no lugar do
`kpi`), as portas de venda, Gastos Extras, Planilha (`set-status`), Comissões, DRE e relatórios
comerciais. Contratos: `specs/306-dinheiro-do-cancelamento/contracts/api.md`.

**Mudanças de comportamento intencionais** (plan H3): o ticket médio Jinja passa a dividir pela venda
dos eventos com venda, como a API, e não pela Receita Bruta da DRE (o retido fica fora dele, FR-043, e o
número segue o da `main`); o `sale_count` de Comissões não conta ajuste nem estorno (`original_id IS
NULL`); a ficha da cliente mantém o cancelado (marcado, fora do `event_count`); o item
aberto de comissão de soma zero com linha de valor aparece na Planilha também em mês sem
cancelamento; o cancelado `legado` sem dinheiro, que hoje se exclui (inclusive pelo sync), passa a
dar 409 e a ficar; nos `legado`, a DRE do mês perde a devolução dos gastos e a Tendência do mês do
evento perde a venda e o cachê; a cobrança da Home de venda viva com devolução lançada à mão passa a
descontá-la. A contagem do dia (`contagem_pre_deploy.py`) mede esses casos antes do push.

**Riscos e pegadinhas.**
- **Rollback assimétrico.** Depois do primeiro cancelamento real, defeito se corrige para a frente
  (`306b`): o código antigo zeraria a comissão do retido, regravaria com a cheia o ajuste do corte,
  voltaria a listar pelo cheio o BV não pago do cancelado e a deixar excluir o cancelado vazio,
  levando o congelamento junto (CASCADE).
- **Travas** sempre evento → dependentes (T1 `travar_grupo` … T6 elenco) e **releitura depois de
  travar** (`docs/00` §6, itens 25 e 26). O deadlock que sobra vira 409 `tente_de_novo`.
- O `"cancelado"` do 409 (`CODIGO_EVENTO_CANCELADO`) tem o mesmo nome que `sumico_ops.CODIGO_CANCELADO`
  e `SITUACAO_CANCELADO`: nunca compare um com o outro.
- Criar `EventCancellation` **sempre pela relação** (`EventCancellation(event=event, …)`): pela
  coluna, `event.cancelamento` fica `None` na sessão e a resposta sai `legado`.
- A caixa do evento cancelado diz "Saiu da agenda e das listas de venda e de cobrança; fica na página de
  Cancelamentos e, marcado, na ficha da cliente": a frase do FR-022 citava o "card do período", que é da 1c
  (FR-074, nenhum texto aponta para o que não existe). O card volta à frase quando a 1c o entregar.
- PowerShell lê `--so=16d` como o número 16: no verify, argumento com sufixo vai entre aspas simples.
- Ensaio que falhou no Google volta pelo sync como órfão (o mesmo do botão "Cancelar ensaio") —
  registrado no `docs/05`.
- Revisões adversariais antes dos commits das histórias 5 e 6 (23 e 25 achados; 21 confirmados em
  cada, corrigidos e reconferidos), cada defeito travado por uma variante do verify.
- **Converge** (T101, 19–20/10; oito revisores por frente e um cético por achado): 27 achados, 21
  confirmados (2 repetidos). Os de servidor viraram os cenários 46 a 55 (bloco B7), rodados vermelhos
  antes da correção: a linha nova positiva da EducaManto herdava a data da venda; a correção da aba
  Comercial relia o portão vivo (vendedor que deixou de comissionar, responsável EducaManto trocado) e
  mexia na comissão do retido; o cancelado com venda e sem pagamento ficava fora da DRE (e o BV pago,
  fora do custo); a passagem levava a venda a um compromisso interno (🟧), que some das Cobranças; a
  devolução rejeitada aparecia "a pagar" no resumo; o histórico da multa não dizia vaga nem dia; a
  rota Jinja de emitir nota aceitava o Financeiro no cancelado; o estorno liquidado virava "Ajuste";
  a aba Comercial e o excluir comprovante travavam fora da ordem do grupo; a referência do imposto
  arredondava meio centavo para o par. Os de tela foram corrigidos e conferidos na tela aberta.

### 309 — Produtos de tabela: a Visita Mágica vendida pelo preço da tabela, com os cachês das vagas definidos pela tabela de preços   (309-produtos-de-tabela · 2026-10-19 · sem migration)

> **EM PRODUÇÃO desde 20/10/2026 ~09:15** (merge `merge: 309 — …` sobre a `main` `98192e8`, a pedido
> do dono, em horário comercial; feita no worktree `C:\tmp\mp309` sobre a base `6356b80`; commits
> `0d57112` verify vermelho + gabarito, `e84ba0c` núcleo, `0419b64` teto e script, `a6bdb99` telas,
> `bc0e534` docs, `254c1fb` converge). Pós-deploy a fazer pelo dono: rodar `specs/309-produtos-de-tabela/rebaixar_tetos_noel_309.py` no
> Shell do Render (relatório; depois `--execute`) para rebaixar os tetos 712/423 gravados desde 16/10,
> conferir `/orcamento/configuracoes` (Papai Noel 600 / Ajudante do Noel 270 / card "Produtos de
> tabela" com os dois produtos) e avisar a equipe: a Visita Mágica se vende pelo card de produtos,
> não por "Papai Noel" + coordenador.

**Motivação.** A 307 fez a Visita sair em R$ 2.500 / R$ 3.600 pondo "Papai Noel" em 712 e "Ajudante
do Noel" em 423 — engenharia reversa do preço (`(712 + 250) × 2,6`). Esse número virava o **teto**
(`cache_cap`) da vaga e, como quem escala tende a pagar o teto (valor digitado acima é rebaixado e
gravado), a Manto passaria a pagar 712 por um cachê que em 2025 foi 600 (planilha de pagamentos:
Noel 600 fora de 24/25, ajudante 270, coordenador 250–300, make 250). O dono (19/10): "é muito
tendencioso que eles paguem o teto… a lógica tem que ser outra: a vendedora seleciona um pacote
fechado, o preço é o da tabela de venda e os cachês são definidos à parte". Markup especial por
evento foi descartado (contaminaria os outros personagens).

**O que mudou.** (1) `pricing_config` ganhou `produtos` (chave → rótulo, descrição ao cliente,
ativo, preço FIXO por visita, `por_faixa.natal`, vagas `{label, tipo, cache: null|R$, needs_makeup}`,
`inclui_noturno`) e `produtos_estimativa {fator_cache 2,0; markup 3,0}`; dois produtos padrão
("Visita Mágica — Papai Noel" 2.500 / natal 5.000 com Papai Noel + Coordenador + Maquiador; "… +
Ajudante" 3.600 / 6.500); `_migrar_309` defensivo (dentro do `try` de `load()`), que também desfaz
712→600 e 423→270 quando estiverem exatamente nesses valores; `_migrar_307` perdeu a troca 600→712.
(2) Fonte única `app/orcamento/produtos.py` (puro) para venda e teto: `aplicar`, `preco_do_produto`
(estimativa marcada quando a faixa não tem preço), `split_coordenadores`, `incremento_make`,
`total_na_duracao`/`fator_regua`, `itens_do_teto`/`coordenadores_do_teto`. (3) `calculate_quote`:
`payload.produtos = [{chave}]` (repetição permitida; chave desconhecida → 400 `fields.produtos`), o
preço entra DEPOIS de "= Após markup" e ANTES de brinde/noturno/técnico/maquiador/transporte/
acréscimos/NF (BV % e NF incidem; a conta inversa da 305 vale), igual nas 4 colunas, fixo na régua
>4h; coordenador do produto fora da fórmula; UM Maquiador (incremento); noturno embutido; linhas
`tipo: "produto"` + "= Após produtos" na memória (invariante do hotfix 210); `team_lines` com os
personagens do produto; mensagem com "🎅 *rótulo* (descrição): *R$ X*" e, com só produto, UM valor
e PIX único; `quote` SEMPRE com `produtos`, `produtos_total`, `coordenadores_inclusos`, `avisos`;
`snapshot.produtos` com preço E vagas congelados + `produtos_total`. (4) Teto:
`_compute_performer_caches` emite as vagas congeladas do produto primeiro (flat, cachê pela tabela
vigente na data do evento, nota "cachê da tabela · produto …"; produto apagado = sem teto, nunca 0),
depois avulsos e extras; prefill, criação e vínculo 273 iguais; `_build_orcamento_prefill` e
`_total_da_duracao` usam `total_na_duracao`; `resumo_do_orcamento` inclui os personagens e as makes
do produto. (5) `POST /settings` aceita `produtos`/`produtos_estimativa` validados no núcleo
(`settings.validar_produtos`; 400 "Produtos de tabela inválidos." com `fields` por campo; faixa
órfã = aviso no 200; chave ausente no corpo = mantém o salvo). (6) Telas: `ProdutosCard` (Combobox),
`ProdutoLinha`, avisos dourados, tile "Preço de tabela", "N incluído(s) no produto", botão travado
sem `quote.produtos`; `/orcamento/:id`; `ProdutosConfigCard` + "Estimativa" com `ConfirmDialog`.
(7) EducaManto `pop("produtos")`. (8) Script `rebaixar_tetos_noel_309.py` (dry-run; `--execute`
rebaixa só vaga "Papai Noel"/"Ajudante do Noel" com teto exatamente 712/423, sem cachê e sem artista).

**Regras de negócio (decisões do dono, 19/10).** Preço fixo por visita — o produto é só a visita
padrão (tempo e roteiro pré-determinados); evento de 3h com Noel vai para o cálculo normal; produto
só para a Visita Mágica (Noel; Noel + ajudante/duende), o modelo é genérico mas o cadastro é do
dono; noturno e maquiagem embutidos; coordenador e maquiador do produto pelo valor de 2026 da tabela
(250 / 250; 500 na faixa), não o de 2025; 712/423 voltam a 600/270 e ficam; 2h–4h dos avulsos Noel
600/650/675/700 e Ajudante 270/320/345/370; faixa sem preço → "estimar custo de cachê dobrado e
markup um pouco mais alto que o padrão" (fator 2,0 × markup 3,0, editáveis); tudo numa feature só,
inclusive o script dos tetos já gravados ("sem fatia 0"). Noel avulso dentro de festa grande segue a
fórmula normal, com o aviso "Para a Visita Mágica use o produto".

**Pegadinhas.** O produto entra depois do markup — pôr antes multiplicaria 2.500 por 2,6. A régua
>4h não pode usar `total_4h ÷ 4 × h` com produto (escalaria o produto): `total_na_duracao` tira a
parte do produto INCLUSIVE o % e a NF que incidem sobre ela (`fixo = produtos_total × (1 + Σ%) ÷
0,84`), regra a mesma na venda, no prefill e em `_total_da_duracao`/`fator_regua`. As vagas são
congeladas no snapshot: o teto é emitido das vagas vendidas, só o VALOR do cachê vem da tabela viva
na data do evento (produto editado depois não muda a composição; apagado não zera teto). UM
Maquiador por orçamento mesmo com dois produtos (`calcular_maquiador(Σ makes)`); o avulso maquiado
paga só o incremento. `has_show=False` nas vagas do produto. O coordenador do produto conta para o
mínimo (`total = max(qty, inclusos)`): BGE (2) + Visita = 1 do produto + 1 da fórmula. A 273 recusa
o segundo vínculo do mesmo orçamento com 409 — o verify usa orçamento novo para o vínculo. O
`descricao` padrão não tem parênteses ("visita padrão, até 1h") porque mensagem e tela já os põem.
Na janela de deploy (bundle novo, backend velho) o React trava "Gerar Orçamento" quando
`quote.produtos` vem ausente — por isso o `quote` SEMPRE traz a chave. `verify_307` foi reescrito
onde afirmava 712/423/2.501/3.601 (agora 600/270/2.210/2.912 + inversa). Outro chat ocupava a
árvore principal (308): tudo foi feito no worktree `C:\tmp\mp309`, e o `scripts/oneoff/` é
gitignored — o script mora em `specs/309-…/`.

**Esteira.** Nível 1: specify → clarify (3 rodadas) → plan (3 desenhos × 3 céticos; research D1–D22)
→ checklist (`dinheiro-e-regressao`) → tasks (35) → analyze (4 lentes; HIGH tratados antes do
implement: régua com NF/BV, vagas congeladas, um Maquiador, divergência de forma) → implement
(`verify_309.py` ANTES do núcleo, 2/19 vermelho; gabarito de paridade `verify_309_golden.json`
capturado no HEAD `6356b80`) → `verify_309.py --regressao` 20/20 (encadeia 307 e 305) → typecheck
das três SPAs limpo → telas no Browser pane (calculadora em 20/12 e 24/12, boneco junto, aviso do
avulso, botão travado simulando `quote.produtos` ausente, `/orcamento/:id`, prefill 600/270/250/250,
configuração com 400 apontando o campo e `ConfirmDialog`) → converge (5 leitores por história + 2
céticos; 23 achados, todos confirmados contra o código, aplicados em `fix(309): converge` — tasks
T036–T052). Os que mexiam em dinheiro mostrado/gravado: a mensagem só-produto com NF/transporte/BV
mostrava só o preço do produto (agora "Total da visita" com VALOR TOTAL e logística); o vínculo 273
criava e aplicava coordenadores a partir do MESMO prefixo da lista (o do produto, 250, ia para duas
vagas e o da fórmula com show nunca era gravado); as linhas de acréscimo do evento acima de 4h usavam
um fator único (fixa para baixo, BV para cima — agora linha a linha, fechando com a régua); o
personalizado "valor final" gravava `produtos_total` 2.500 e a régua do evento dava 3.250 em vez de
4.500 (agora 0 e linear; multiplicador sem reaplicar % e NF); Maquiador do produto sem make contada
dava teto 0 (agora a 1ª maquiagem, e cachê fixo da vaga honrado); o script dos tetos não pegava 762
(712 + noturno) nem 2h–4h (agora pela base da nota da 239, rebaixando pela diferença da coluna);
`vagas` escalar derrubava `_migrar_309` (e `load()` inteiro para DEFAULTS). Nas telas: `valor_unico`
vem do servidor (o rótulo "Preço de tabela" não é mais inferido pelos `show_*`), card de produtos
visível mesmo com a tabela vazia (para remover o fantasma), "não calculado" em vez de "calculando…"
com 400 persistente, contador de coordenadores desconta os do produto removido, `errosDeSalvar`
memoizado (o efeito de foco roubava o foco a cada tecla — valia também para o card da 307), erros
`produtos.<chave>`/`produtos_estimativa` visíveis. Verify 20/20 com regressão depois do converge
(cenários 6, 7, 9, 11 e 18 ganharam as provas dos achados).

### 308 — Compromisso interno não vira pendência de casting; dispensar direto da Home   (308-casting-sem-compromisso-interno · 2026-10-19 · sem migration)

**O pedido.** Print do painel Casting com 292 pendentes, quase todos marcação de agenda: "gravação
de voz [...] não teve um coordenador necessariamente. Era mais uma marcação de data na agenda [...]
empréstimo de figurino também não deveria entrar aqui."

**Causa.** Todo evento ganha a vaga de Coordenador (`_ensure_coordinator`) e título sem "+" vira
personagem — cada marcação gera duas pendências. O filtro de ensaio da Home (`'🟧 ENSAIO%'`) não
pega o `🟧 - ENSAIO EDUCAMANTO` que a equipe escreve.

**Decisão.** Reaproveitar a marca da 299 (`MARCADORES_COMPROMISSO_INTERNO`), não inventar
caractere novo: `_base_filters` ganhou `not_compromisso_interno`, aplicado às quatro consultas de
`compute_casting_tasks` e aos dispensados. **Filtra só a Home**: a criação das vagas e o sync ficam
como estão (o sync que apaga vaga manda e-mail de remoção a artista), e quem for escalado num
compromisso interno segue normal. Empréstimo de figurino é troca com empresa parceira, sem cliente
nem cobrança — a equipe põe 🟠 e a regra cobre; nada de palavra-chave. Dispensar fica **só do
SUPERADMIN** (o dono não quer o Casting dispensando — RBAC do endpoint da 108 inalterado). Evento
passado continua na lista (o corte segue o `release_date`): o pagamento depende do registro.

**Figurino junto.** A conferência de tela mostrou a 🟠 GRAVAÇÃO no painel de Figurino; o dono
pediu a mesma regra lá: `compute_figurino_tasks` usa o mesmo filtro (quem foi escalado num
compromisso interno não tem figurino a separar). Confirmações ficou fora.

**Verificação.** `verify_308.py` 5/6 antes (7 vagas laranja no casting da Home do espelho) e 6/6
depois, com o "deve falhar" do Casting (403, banco intacto); com o figurino, 6/7 antes (7 laranja no
painel) e 7/7 depois. Tela: Dispensar e Restaurar pela Home no espelho,
celular a 375px sem rolagem lateral.

### 307 — Papai Noel em data especial: a tabela de preços tem os valores de 24 e 25/12 e a calculadora os aplica pela data do evento   (307-natal-papai-noel-calculadora · 2026-10-15 · sem migration)

> **EM PRODUÇÃO desde 16/10/2026 ~01:25** (merge `merge: 307 — …` sobre a `main` `d855d1a`; cinco
> commits: `1a1c1af` tabela/cálculo, `1a56925` teto, `5e8defb` telas, `c17b072` docs, `3163934`
> converge). Pós-deploy a fazer pelo dono: conferir `/orcamento/configuracoes` em produção (Papai
> Noel 712 / Ajudante do Noel 423 / bloco de Natal — se a produção tiver editado o Noel desde
> 30/09, o guarda da migração não troca e o valor se ajusta na tela), um orçamento de 20/12 e um
> de 24/12, e avisar a equipe: parar de somar o acréscimo "Outro" nos orçamentos de Noel e usar o
> item "Ajudante do Noel" (não ator cara limpa).

**Motivação.** O Natal é a maior receita do ano e, até 2025, a Visita Mágica do Papai Noel era
vendida por uma tabela fora do sistema (Noel R$ 2.500 / Noel + 1 ajudante R$ 3.600 até 23/12;
R$ 5.000 / R$ 6.500 em 24 e 25/12). Na calculadora, "Papai Noel" era um especial com cachê 600 e o
markup real de produção é 2,6 → R$ 2.210; em 24 dos 37 orçamentos com Noel a comercial somava um
acréscimo "Outro" de R$ 800–1.800 à mão — margem pura, que **não chegava ao teto de cachê** do
artista (o casting ficava preso em 600). O dono pediu (15/10): "colocar na tabela de valores que já
tem no sistema os valores do dia 24 ou 25 e ter algum tipo de trigger para, quando a data
selecionada for essa, o cálculo ser feito diferente, com markup diferente".

**O que mudou.** (1) `pricing_config` ganhou o bloco `datas_especiais` (faixa `natal`: dias
`12-24`/`12-25`, markup 3,34, cachês Noel 1.000 / Ajudante do Noel 650 / coordenador 500, piso 650
para os demais, nota "Valores especiais de 24 e 25 de dezembro.") e a tabela normal passou a ter
"Papai Noel" 712 e "Ajudante do Noel" 423 — por migração guardada em `_migrate` (só troca o Noel
enquanto estiver exatamente em `600/650/675/700`). (2) `calculate_quote` resolve a faixa pela data
do evento (`settings.faixa_especial`, recorte `MM-DD`) e aplica markup/cachês/piso ANTES de
acréscimos, NF e transporte; `quote.data_especial` (com a nota), `markup_used`, memória, mensagem e
PDF (itálico, com quebra) refletem. (3) O teto das vagas (`_compute_performer_caches`) honra a faixa
pela data do **evento** na criação e no vínculo 273 (`orcamento_evento_ops.data_do_evento`) e pela
data do orçamento no prefill — a mesma regra, `pricing.cache_na_faixa` e os getters com `faixa=`
(`markup_vigente` só na venda).
(4) Config. de Preços: card `DatasEspeciaisCard` (chips de dias, `PriceTable` extraída, chips de
sobrescrita, nota) com validação no núcleo (`settings.validar_datas_especiais`) e 400 apontando o
campo; `DELETE /api/orcamento/settings/especiais/<nome>` limpa a sobrescrita órfã. (5) Calculadora: dica com a data
vazia, aviso dourado vindo do `quote.data_especial`, "Gerar Orçamento" travado do payload mudar até
a resposta chegar (`calcPendente` + `seq`). (6) EducaManto remove `event_date` antes de chamar
`calculate_quote`.

**Regras de negócio (decisões do dono, 15/10).** Gatilho pela DATA, não por botão; markup 3,34 com
cachês reais da planilha de 2025 (Noel sozinho ≈ 5.010, Noel + 1 ≈ 7.181 — um markup só não bate
5.000 e 6.500 ao mesmo tempo; ele preferiu manter o Noel e subir ~10 % o pacote mais vendido); a
faixa vale para qualquer orçamento na data, com piso para os demais personagens (sem ele Noel +
boneco sairia mais barato que Noel + ajudante e com teto de 200); só a nota da data na mensagem;
tabela normal pela tabela antiga (712/423 → 2.501/3.601 com o 2,6 real); custos fixos do dia
(maquiador, base distribuindo figurinos) embutidos no markup; noturno (+50/pessoa ≥ 19h) e PIX
−5 % continuam. Premissa do plano (editável na tela): horas extras na faixa a preço cheio
(2h = 2 × 1h).

**Números do Natal de 2025 (planilha, 24/12).** 20 visitas (18 VM, 2 show; 5 Noel sozinho, 8 Noel
+ 1, 2 Noel + 2, 1 Noel + bonecos, 2 só bonecos), 11 fora da capital, pico 20h–22h; cachês Noel
850–1.000/casa, ajudante 650, coordenador 500/casa na capital (1.000–1.250 interior/litoral), total
R$ 52.300; receita estimada ≈ R$ 91.500 só no núcleo Noel, margem bruta ≈ 70 %. Dez/2025 não
existe no banco (eventos começam em 01/2026).

**Pegadinhas.** `_migrate` roda dentro do `try` de `load()`: exceção ali devolve os DEFAULTS do
código (markup 3,0 e o "Papai Noel" 712 do código, não a tabela salva) para a tabela inteira — por isso o bloco é normalizado na
defensiva e sobrescrita malformada é descartada (virar `[0,0,0,0]` seria cachê zero silencioso no
Noel). O noturno é somado DEPOIS do markup (o comentário dizia "pré"; `docs/04` corrigido). O
EducaManto manda `event_date` — sem o `pop` o musical de 24/12 levaria 3,34. `calcular.isPending`
só liga depois dos 400 ms de debounce e os callbacks do `mutate` valem para a mutation mais
recente: sem `calcPendente` + `seq`, "Gerar Orçamento" salvava o preço da data anterior. O detalhe
da memória não leva parênteses ("Véspera e Natal · 24/12") porque a tela já os põe. A régua >4h
(236) usa `prices[3]/4` — com cachês lineares da faixa dá Noel 1.000/h, coerente. O select nativo
de especiais do `PerformersEditor` (compartilhado com o EducaManto) foi de 11 para 12 itens —
violação já existente do Princípio XII.1, levada ao dono (`docs/05` #103). O verify grava uma
configuração de teste com o Noel ANTIGO e restaura a real no `finally` por conexão separada; sem
`--regressao` o cenário 17 sai PULADO, fora da contagem. Desvio da esteira registrado: o
`settings.py` foi escrito antes do verify; a prova vermelha de 1/2/12 foi refeita contra o
`settings.py` da `main` e anexada ao `verify_307_primeira_falha.txt`. Eventos de 24/25 criados
ANTES do deploy ficam com os tetos antigos (o vínculo só preenche teto onde é `NULL`) — listar no
pós-deploy para o superadmin ajustar.

**Esteira.** Nível 1 completa: specify → clarify → plan → checklist (`dinheiro-e-regressao`, 25
itens) → tasks (29) → analyze (workflow com 3 lentes; 5 CRITICAL e 16 HIGH tratados antes do
implement, inclusive a validação movida para o núcleo, o piso e a corrida do botão) → implement →
converge (workflow com 3 lentes; 2 HIGH de dinheiro — o chip "+ Nome" nascia `[0,0,0,0]` e o
servidor aceitava ≥ 0, dando Noel a R$ 1.670 na venda e `cache_cap = 0` na vaga; linha de especial
sem personagem subia ao piso — e os MEDIUM/LOW: `aria-invalid` + foco também nas linhas da
`PriceTable`, rótulo > 60 e dia repetido recusados em vez de cortados em silêncio, nota numa linha
só, `Infinity` recusado, sobrescrita órfã descartada na carga, data só `AAAA-MM-DD`, orientação
do Ajudante/"Outro" só na faixa `natal`, nota do PDF em até 3 linhas; tudo em `fix(307):
converge`). Verify 18/18 com regressão antes e depois do converge (305 verde; 273 na linha de base
8/15); `npm run typecheck` limpo; telas conferidas no Browser pane (config com 400 apontando o
campo e levando o foco; calculadora em 20/12, 24/12 e sem data; resultado com a nota).

### 305 — O BV do orçamento chega ao evento no valor certo, com quem recebe e o PIX   (305-bv-do-orcamento-no-evento · 2026-10-14 · sem migration)

> **EM PRODUÇÃO desde 15/10/2026 ~02:49** (merge `d855d1a`, `merge: 305 — …`). `CORTE_ALERTA_BV =
> datetime(2026, 10, 15, 5, 50)` (UTC naive): o alerta só vale para evento criado ou ligado a
> orçamento depois disso. Recontagem em produção antes do deploy, só leitura: nenhum vínculo da 273
> com valores aplicados, nenhum BV em %, uma linha BV no total (a do evento 403, sem PIX — fica até
> alguém salvar os Acréscimos dele) e 1218/1236/1268 sem linha.

**Motivação.** Item 3a do backlog de setembro (apelido "099b"; plano em
`docs/backlog/3a-bv-do-orcamento-no-evento-099b.md`, nove rodadas de respostas do dono). O Novo
evento mandava a lista de acréscimos vazia, e o "Vincular e aplicar" (273) gravava o % sobre a venda
cheia, que já tem o próprio BV e a nota: R$ 130,95 onde quem indicou recebe R$ 100,00. O dono: "o BV
deve ser calculado e definido na calculadora; se o valor total mudar, o BV deve acompanhar
proporcionalmente" (Q1 = B); "alerta e pede para preencher com atenção o BV e o valor total com BV"
(Q2 = A); "não mexer no passado" (Q4 = A); BV à mão "tanto em real quanto porcentagem" (Q7 = B); e "é
de extrema importância que seja obrigatório colocar o PIX de quem receberá o BV".

**Decisões.** Tudo calculado no servidor, em `Decimal`, a partir do orçamento congelado: a
calculadora passa a gravar `valores_brl` por acréscimo, e para os orçamentos de antes vale a conta
inversa com a **base arredondada ao centavo** (76 de 80 pares iguais à memória; os 4 restantes,
R$ 0,01 de meio centavo). Uma conta de proporção só (`quote_ops.bv_que_acompanha`, tolerância de R$
0,01). O alerta propõe o valor **em reais**, porque a régua do % no evento (com os outros
acréscimos, 3b-Q7) não é a do orçamento salvo (no 2407: R$ 435,00 × R$ 2.007,73). BV pago ou no
banco não muda de valor e não sai pelo editor. O BV em reais a pagar acompanha pelo **líquido** (venda
× 0,84 com nota): desistir da nota com a venda caindo 16% não mexe no BV.

**Pegadinhas.** (1) **Coleção velha**: `substituir_acrescimos` apagava por `Query.delete()` e recriava
por `event_id`; a coleção em memória ficava com o BV apagado e o sync da comissão — também no Jinja de
antes — calculava com o BV velho; o `_resync` da Planilha escondia. Agora a função relê com `FOR
UPDATE` e termina com flush + `expire`. (2) **Vírgula**: "100,00" virava `None` e a linha era
descartada em silêncio depois do delete. (3) **Herança pela chave** (recebedor, PIX) fazia BV novo
nascer "pago" e trocava o status entre duas linhas da mesma pessoa; agora é pelo `id`. (4) O
`verify_273` está 8/15 na `main` desde a 301 (docs/05 #96).

**Converge (14/10, revisão adversarial em quatro lentes, 29 de 37 achados confirmados).** O que
mudou: (1) `CORTE_ALERTA_BV = None` acendia o alerta em todo o passado (1218, 1236, 1268 — BVs que o
dono disse já pagos): agora a falha fecha. (2) A criação e o alerta proporcionavam pela venda BRUTA
— a cliente que desiste da nota tinha o BV cortado em 16%; agora pelo líquido, como a B10. (3) BV
com valor apagado ou zero sumia em silêncio; "1.500" virava R$ 1,50; BV negativo subia a comissão;
o mesmo `id` duas vezes criava um segundo BV "pago" — todos 400 na linha. (4) O "Vincular e aplicar"
punha a venda sem a B10 (o BV em % ficava sobre a venda velha). (5) Corridas: duas mudanças de
venda proporcionavam o BV duas vezes, e o editor calculava o % com a venda de antes — o evento é
travado antes de ler a venda; marcar pago confere o valor que a Planilha mostrou (409). (6) O gêmeo
Jinja reproporcionava o BV redigitado junto com a venda. (7) Trocar o PIX de um BV pago deixa rastro
no `AuditLog`. Na tela: o valor em R$ do editor é `MoneyInput` (número; o texto livre também
quebrava o backend antigo na janela de deploy), "Lançar o BV" abre em reais, a linha que vira BV não
reinterpreta como % o valor já digitado, erros velhos somem, o cache é atualizado pelo PUT.

**Segundo converge (15/10, sobre as próprias correções: 12 de 14 confirmados).** O quadro do Novo
evento ainda comparava brutos (mostrava um BV e o servidor gravava outro com a nota trocada) — o
prefill passa a nota do orçamento e o 0,84; o Jinja reproporcionava ou não TODOS os BVs juntos — agora
BV a BV; o Jinja ainda lia "1.500" como R$ 1,50 (agora manda o texto cru); o editor aberto antes de
uma B10 desfazia a proporção (agora manda `valor_visto` e é recusado); R$ 0,004 virava BV de R$ 0,00;
`set_event_clients` travava na ordem inversa da edição completa (deadlock); `reset()` durante o
Salvar perdia o fechamento do editor e o relatório do vínculo; o `MoneyInput` trocava o sinal de um
acréscimo negativo. O cenário 58 passou a exigir o literal do corte: o verify fica 67/68 até a T041.
Um terceiro converge (5 de 5 confirmados, todos de gravidade baixa) fechou o que o segundo abriu: a
chave do "BV a BV" do Jinja passou a incluir quem recebe e o PIX (só pelo valor, a proporção podia
trocar de dono); `valor_visto` inválido deixou de dar 500; `delete_client` (`app/clientes/client_ops.py`)
anula o evento antes dos vínculos (a ordem inversa fechava deadlock com `set_event_clients`); o −0 do
`MoneyInput` não vira cobrança; e o aviso do editor não afirma mais que "a venda mudou". O quarto
achou a raiz das três heurísticas do Jinja (corrigir só o PIX congelava o BV): o formulário não
mandava a identidade da linha. Agora o template manda `acrescimo_id[]` e o núcleo decide pelo id —
a mesma linha com o mesmo número acompanha a venda; a digitada agora fica.

**Verificação.** `specs/305-bv-do-orcamento-no-evento/verify_305.py` com a regressão (267, 267b, 301,
215b, 267c; 273 na linha de base), duas mutações declaradas; primeira rodada 14/52; os cenários dos
dois converges (58–72) vermelhos antes (`verify_305_converge_primeira_falha.txt`,
`verify_305_converge2_primeira_falha.txt`); o 58 só fica verde com o literal da T041. Tela conferida
no `manto_local` (editor: R$ por `MoneyInput`, erro na linha, Cancelar limpa).

### 298b — Idade do aniversariante e assessoria do WhatsForm chegam ao cadastro   (298b-sinonimos-do-formulario · 2026-10-14 · sem migration)

**Motivação.** Fato 5 da triagem do backlog de setembro, recontado em produção em 29/09: o mapa
de sinônimos da 298 esperava `idade_do_aniversariante`, mas a carga do WhatsForm gravou o slug do
rótulo, `idade_a_completar_do_aniversariante` (70 respostas); a assessoria
(`gostaria_que_a_confirmacao_do_evento_seja_com_assessoria_se_sim_digite_o_telefone`, 36) nem tinha
sinônimo. O nome do aniversariante, que a triagem achou perdido, chega como `nome_do_aniversariante`,
já conhecido.

**Decisões.** A chave nativa continua primeiro na tupla (vence quando há as duas). Pergunta criada
no editor de campos não vai ao cadastro do evento, fica nas respostas do formulário (1d-Q1 e Q2 = A,
06/10) — escrito no contrato da 298 e no comentário de `SINONIMOS`.

**Pegadinha.** O `verify_298` passou 17/17 porque a fixture WhatsForm não tinha idade nem
assessoria; o mapa foi escrito por palpite, não pelo espelho. Slug novo do WhatsForm se confere no
banco (`field_key_for` do importador aplicado ao rótulo do CSV).

**Verificação.** `specs/298b-sinonimos-do-formulario/verify_298b.py`: 5/5; antes do conserto, 4/5.
Regressão: `verify_298` 17/17.

### 267c — Comissão paga voltava a "a pagar" com o valor cheio   (267c-hotfix-trava-do-lote · 2026-10-14 · sem migration)

**Motivação.** Defeito descrito pelo dono e achado pelo plano 1e (`docs/backlog/`): a Planilha
soma `a_pagar`, `no_banco` e `pago` de um vendedor num item só, e o seletor dele chamava
`liquidar_periodo`, que regravava todas as linhas do ciclo. No item misto, o "Não pago" devolvia a
"a pagar" o que já tinha saído, `_resync_pending_commissions` recalculava pela venda de hoje e o
vendedor aparecia devendo o valor cheio; o "Pago" recarimbava a data das pagas. No espelho, o item
de maio: R$ 2.133,88 "Não pago" com R$ 1.996,38 já pagos.

**Decisões.** O lote mexe só nas abertas, travadas por `with_for_update`. O pago vira item à parte
(`<vendedor>:<AAAA-MM>:pago`), para o "Pago" do aberto nunca mais somar o que já saiu. Uma função
para as quatro portas (`liquidar_item_de_comissao`), com a regra da 1e-Q5 = A: desfazer é do
Superadmin, só para pagamento marcado por engano, com motivo — que vai ao `EventLog` de cada evento
e à auditoria. Em massa e no Jinja não há motivo, então lá o pago não sai; a tela antiga de
Comissões (por linha) também recusa. Sem coluna nova: o valor pago gravado, quem pagou e o lote são
da 1e.

**Pegadinha.** O id do item mudou de forma para o que já foi pago (`…:pago`); quem montava o id à mão
(`"seller:YYYY-MM"`) continua valendo para o aberto.

**Verificação.** `specs/267c-hotfix-trava-do-lote/verify_267c.py`: 10/10; sem o conserto, 3/10.
Regressão: `verify_267` 9/9, `verify_267b` 8/8.

### 215b — A Comercial mudava a taxa e o vendedor de qualquer evento na tela nova   (215b-hotfix-taxa-e-vendedor · 2026-10-14 · sem migration)

**Motivação.** Achado pelo plano 1e do backlog de setembro (`docs/backlog/`): o `PATCH
/events/<id>/comercial` da 215 gravava `commission_rate` e `seller_id` de quem passasse no gate de
criar evento, e a edição completa gravava `seller_id`. O Jinja (`_handle_update_comercial`) sempre
teve a regra — taxa só o Superadmin; vendedor, Financeiro e Superadmin, e a Comercial só preenche o
vazio. A comissão a pagar acompanhava a mudança, sem rastro da taxa no histórico.

**Decisões.** A regra mora em `event_ops.taxa_e_vendedor_negados` e compara com o **gravado**, não
com a presença da chave: os formulários mandam o corpo inteiro, com os campos travados no valor de
sempre. Recusa com 403 nomeando o campo, em vez de ignorar em silêncio — um bundle velho em cache
que mande a troca vê o motivo. A tela lê `venda.pode_mudar_taxa`/`pode_trocar_vendedor` do servidor.
Na edição completa o vendedor travado vira texto, sem `register`: campo `disabled` do
react-hook-form chega vazio no envio e a API recusaria a "troca" para vazio.

**Pegadinha.** O Financeiro passa na regra, mas continua barrado nas duas portas pelo gate de
criar evento (anterior a este hotfix) — na tela nova ele ainda não troca vendedor.

**Verificação.** `specs/215b-hotfix-taxa-e-vendedor/verify_215b.py`: 9/9; sem o conserto, 4/9.

### 304 — A loja de conversas com cara de Natal, e a campanha do Papai Noel   (304-loja-natal-papai-noel · 2026-10-13 · sem migration)

> **EM PRODUÇÃO desde 14/10/2026 ~19:28** (merge `34198e1`, no deploy de `f1fbd46`). Falta rodar, no Shell
> do `manto-backend`: `MANTO_SEM_THREADS=1 python specs/304-loja-natal-papai-noel/criar_campanha_noel.py --execute`
> (idempotente). A campanha nasce em rascunho; o time põe preços, vagas de vídeo e horários na
> gestão e publica. Endereço para as artes: `alo.mantoproducoes.com.br/papai-noel`.

**Motivação.** "A primeira versão será com chamadas com o Papai Noel. As pessoas vão marcar para
poder ou mostrar a cartinha, ou pedir para o Papai Noel dar alguma mensagem para a criança. […]
acerte os textos do site e identidade para ficar com cores e cara de natal." O dono mandou duas
artes (pôster e banner) e respondeu três perguntas: os formatos continuam os dois da 205, **sem
juntar** ("a cartinha seria uma das opções que podem ser feitas durante a chamada"); o tema vale
para a **loja inteira**, não por campanha (trocar quando as princesas entrarem); preços e agenda
o time preenche. A loja nunca tinha vendido (zero campanhas desde a 224b).

**Decisões.**
- **Tema da loja, não da campanha**: paleta `alo.*` em namespace próprio (arranjo do `lamp.*` da
  255) — nenhum token global muda, o catálogo de festa fica igual. Por campanha exigiria coluna.
- **A copy da estação mora num arquivo** (`frontend/apps/public/src/lib/lojaTema.ts`); as páginas
  só carregam mecânica (rótulos de campo, estados de pagamento). O FAQ da loja aparece também na
  campanha que não tem FAQ próprio — a do Noel nasce sem, para o texto ter uma fonte só.
- **Cartinha é texto, não campo**: o formulário muda o rótulo e o exemplo das dicas conforme o
  formato, sem coluna nova.
- **Campanha por script** porque o botão "Nova campanha" nunca funcionou (`docs/05` 88). Slug
  curto `papai-noel` (cabe num story); preços R$ 0,00 até o time decidir — e por isso a trava de
  publicar passou a recusar zero: antes só olhava `None`, e um rascunho esquecido iria ao ar de
  graça. O vídeo só precisa de preço quando há vaga de vídeo à venda.
- **Termos de tolerância são rascunho**: só dizem o que o sistema garante (10 minutos, o horário
  seguinte é de outra família) e deixam a remarcação como tentativa — o time revisa antes de
  publicar.
- **E-mails**: `_html_wrap`/`_btn` ganharam `tema` opcional; o padrão sai byte a byte igual ao da
  `main` (o verify compara). Saudação "Olá!" — a 205 saudava a criança num e-mail que vai ao adulto.
- **Prévia de link fixa** em `/catalogo/v` e `/catalogo/v/<slug>` (não no pedido, link
  particular): a capa da campanha é a foto original, pesada demais para o WhatsApp (`docs/05` 57).

**Pegadinhas achadas.**
- `PedidoVirtualPage`: "Escolher outro horário" era `<a href="/v/<slug>">` cru — em `alo.*` virava
  `/catalogo/v/v/<slug>`, página branca. Virou `<Link>`.
- `new Date("2026-12-20")` é meia-noite UTC: o prazo do vídeo aparecia **um dia antes** no Brasil.
  Datas e horários da loja agora saem do texto (são hora de parede de São Paulo, sem fuso).
- O botão flutuante da lista de desejos do catálogo aparecia na loja e cobria o "Reservar".

**Verificação.** `verify_304.py` 27/27 (com prova por mutação: sem a trava nova, o V3.1 acusa);
`verify_205.py` 137/137; `npm run typecheck`; `ruff`; `node --check server.js`. Telas abertas no
Browser pane em 375px (vitrine, campanha nos dois formatos com erro de validação, pedido pago com
a confirmação por telefone, catálogo de festa intacto). Prévia: UA do WhatsApp em `/catalogo/v` e
`/catalogo/v/papai-noel` devolve `og:image` absoluta; o JPEG responde `image/jpeg` (140 KB); o
pedido fica sem prévia.

### 303 — O sync não apaga mais evento com dinheiro   (303-sync-nao-apaga-venda · 2026-09-30 · `a7c3e91f4d28`)

> **EM PRODUÇÃO desde 01/10/2026 ~11:18 BRT** (merge `c1b0d41`, push às 11:17:07), publicada
> **de manhã, dentro do expediente**, a pedido do dono ("faz o commit e sobe agora mesmo") e
> contra a regra do `CLAUDE.md` §2 (publicar a partir das ~19h BRT) — fica registrado assim: houve
> duas janelas de 502 (~11:09 e ~11:18), e quem estivesse salvando algo nelas pode ter perdido a
> ação (havia gente lançando adiantamento no Financeiro às 11:17). Os commits dizem "à tarde":
> o relógio do Git Bash desta máquina responde em UTC mesmo com `TZ=America/Sao_Paulo`, e o erro
> foi meu.
>
> **Provas.** Backend: `GET /api/events/sumidos-google` virou de 404 (código antigo) para **401**
> às 11:18:34; por SSH, contêiner em `c1b0d41`, banco em `a7c3e91f4d28` (log do Render: "Running
> upgrade e5a1c7d93b20 -> a7c3e91f4d28" às 11:18:23) e `SQLAlchemy==2.0.54`, `alembic==1.20.0`,
> `oauthlib==3.3.1`; nenhum erro no log depois disso. Frontend: bundle `index-DPYxfoLM.js` com
> "sumiram do Google Agenda". Ciclo automático no código novo (leitura do banco por SSH): 11:18:52
> e 11:29:01, `sync_ok`, 13 meses, 0 erros, "Sumiços: 0 marcado(s), 0 com data atualizada, 0 de
> volta ao Google Agenda, 0 sem confirmação, 0 com falha"; nenhum evento marcado.
>
> **O primeiro deploy falhou (merge `8276d5d`, push às 11:08) — e não pelo código da 303.** O
> `requirements.txt` não fixava o SQLAlchemy: o build pegou o **2.1.1**, cujo driver padrão de
> `postgresql://` passou a ser o psycopg 3, que não está instalado; o `flask db upgrade` do start
> morreu com `ModuleNotFoundError: No module named 'psycopg'` e o Render manteve o contêiner
> antigo (~1 min de 502; banco intacto em `e5a1c7d93b20`). Qualquer deploy a partir desse dia
> teria caído igual. Correção: `SQLAlchemy==2.0.54`, `alembic==1.20.0` e `oauthlib==3.3.1` (o
> build também puxaria o oauthlib 4.0, major) — as versões que a produção rodava, lidas por SSH.
> Antes do segundo push, o build foi reproduzido num venv Python 3.11 só com o `requirements.txt`:
> diferença para a produção apenas em patches, `flask db upgrade` com psycopg2 e `verify_303.py`
> 44/44 nesse ambiente.
> Primeira de três entregas do item "a venda some quando o evento some do Google": esta é só a
> trava do sync; o dinheiro do cancelamento e o selo de cancelados são features próprias (texto e
> pesquisa em `specs/303-sync-nao-apaga-venda/entregas-2-e-3-rascunho.md` e `pesquisa/`).

**Motivação.** A limpeza do sync apagava do banco todo evento do mês que não vinha na lista do
Google — com venda, comprovantes, contrato e escala junto. A contagem de 30/09 (R17 do research)
achou a prova em produção: o evento **1275** foi **movido** de setembro para outubro no Google em
10/09; a limpeza de setembro o apagou seis minutos depois (a comissão 190, de R$ 63,45, foi
cancelada pela exclusão), e o sync de outubro o reimportou como o **1287**, sem venda, vendedor nem
escala. Antes dele, o `(SHOW) PETER PAN…` da 224. Também na sonda: o `get` do Google devolve o
evento **apagado** com HTTP 200, `status: "cancelled"` e os dados completos — por isso a regra de
"ausente" olha `status` antes de tudo.

**O que mudou**

* **Banco**: coluna `calendar_events.google_missing_since` (São Paulo sem fuso, como
  `cancelled_at`) e índice parcial. "Marcado" = preenchida **e** não cancelado.
* **Núcleo novo `app/calendar/sumico_ops.py`**: `limpar_mes` (o corpo de `_cleanup_stale_events`,
  que virou delegação de uma linha), `preso_ao_evento`, `marcar`/`desmarcar`, `mesmos_dados`,
  `reconferir_marcados`, `faixa_sumidos` e `devolver_ao_google`. `service.consultar_evento` é a
  consulta de três desfechos (presente / ausente / inconclusivo) que nunca levanta.
* **A limpeza**, por evento que faltou na lista do mês, cada um na sua transação: venda virtual só
  sinaliza; já marcado pula; consulta no Google — inconclusivo não faz nada (disjuntor por mês em
  rede, 5xx e credencial); presente com dados diferentes vai à data nova pelo `sync_events` no
  mesmo registro; ausente e vazio é apagado (auditoria `auto_deleted` com o que o Google respondeu
  e o retrato do que estava preso); ausente com dinheiro fica e é **marcado** (aviso `urgent` no
  sino para COMERCIAL e SUPERADMIN, histórico, auditoria). O marcado que volta à lista, à
  reconferência do começo do ciclo ou ao "Sincronizar" perde a marca.
* **"Sincronizar"** confere antes de mexer: ausente → 409 e nada muda (antes virava "Sem título",
  sem datas e sem escala, com e-mail de remoção).
* **Devolver ao Google** (`POST /api/events/<id>/devolver-ao-google`, só Superadmin): recria no
  Google com os dados atuais do sistema, ou — se o id velho voltou da lixeira — empurra o cabeçalho
  do sistema para ele. Travada fora da produção por `CALENDAR_SUPPRESS_EVENT_WRITES`.
* **Cancelar e excluir recusam o evento marcado** (409 `sumiu_do_google`, inclusive pela rota
  Jinja), para qualquer papel, até a segunda entrega.
* **Telas**: faixa fixa vermelha "N eventos sumiram do Google Agenda" (Superadmin e Comercial pelo
  papel efetivo); selo na agenda; banner, quadro "O que está em jogo" e diálogo no evento; aviso
  `urgent` do sino em várias linhas; `/admin/sync` com `ConfirmDialog` e os seis números; no
  portal, "Evento em confirmação — entre em contato com a produção". Evento cancelado sai da
  avaliação pós-evento do portal (defeito anterior: o crachá "Avaliar" acendia para ele).
* **De passagem**: toda exclusão limpa o histórico do ensaio-filho (antes estourava a FK, a cada
  ciclo, no pai vazio com ensaio) e os avisos do sino do evento; o `except` do mês no ciclo e no
  "Limpar" faz `rollback` em erro de banco (antes um erro de banco derrubava todos os meses
  seguintes).

**Decisões do dono (30/09)**: comissão já paga **não** segura o evento (apaga e estorna contra o
vendedor, como antes); a vaga automática do técnico de som em SHOW nunca conta — "se foi pago é
porque foi realizado"; até a segunda entrega, quem segura o pagamento do evento marcado é o
Superadmin, conferindo a faixa antes de fechar a Planilha.

**RBAC**: faixa = `_ve_faixa_sumidos()` (SUPERADMIN ou COMERCIAL pelo papel efetivo; os demais 200
vazio, nunca 403); devolver = `_can_delete()` depois do 404; `/sync` continua sem gate de papel e
passa a poder tirar a marca. Detalhe em `docs/01` §4.3.

**Endpoints**: novos `GET /api/events/sumidos-google` e `POST /api/events/<id>/devolver-ao-google`;
alterados `/sync`, `PATCH` de evento marcado (não escreve no Google), `cancelar`, `DELETE`,
resumo da agenda (`situacao`), detalhe (`situacao`, `sumiu_do_google`, link nulo), `cleanup_past`,
portal (`em_confirmacao`, avaliação de cancelado). Contrato: `specs/303-…/contracts/api-endpoints.md`.

**Verificação**: `verify_303.py` **44/44 OK** (blocos B0–B5 e o 41, que prova que nenhuma
chamada saiu do dublê do Google); primeira execução, antes do núcleo, 6/44 — só a lista fechada
(`verify_303_primeira_falha.txt`). `verify_205.py` 137/137 (o V7.2 passou a provar que nenhum id
virtual é consultado e que os não virtuais do mês sobrevivem — o V7.2 antigo **apagava** do
espelho os eventos não virtuais do mês). `npm run typecheck` limpo; `ruff` sem erro novo (os 21
antigos dos pacotes tocados seguem). Telas conferidas no Browser pane com a semeadura do verify e o
backend `run-local-sem-google.py`; o resultado do "Limpar eventos fantasma" foi conferido com a
resposta interceptada no navegador — confirmar a limpeza no local leria o Google real e alteraria
o espelho. `/speckit-converge` (cinco leitores + refutação): devolução, FR-045 e frontend interno
sem achado; cinco achados LOW, todos aplicados — entre eles o cenário 9, cuja conferência "a
desmarca não manda e-mail" era vazia (evento sem ninguém escalado) e passou a ter elenco aceito,
provada por mutação (local trocado no Google → o cenário falha).

**Riscos e pegadinhas**

* **Dois defeitos do verify, corrigidos durante a implementação** (registrados aqui porque o
  verify foi escrito antes do núcleo): o **13b** armava a falha do aviso no primeiro aviso de
  qualquer evento, e a limpeza percorre todos os meses — um evento que sobrou do cenário 13 a
  consumia; passou a mirar os eventos do cenário. O **13d** punha o marcado num mês que o ciclo
  lista, e a lista (cenário 9a) tirava a marca legitimamente; passou a usar um mês passado,
  marcado pelo "Limpar".
* **Até a segunda entrega, o Superadmin retém à mão**: o evento cancelado de verdade fica marcado,
  e continua valendo em comissão, Planilha e DRE; o Financeiro não vê a faixa.
* **Marcado que reaparece sozinho: vale o Google** — o que foi editado no sistema enquanto marcado
  se perde, e vaga fora do título sai com e-mail de remoção. Só a devolução faz valer o sistema.
* **Resposta perdida no `insert` da devolução**: o Google cria e o sistema não sabe; a mensagem
  manda conferir na Agenda antes de tentar de novo. O "Devolver" nunca roda contra o Google real
  antes da produção — teste pós-deploy com evento descartável (`quickstart.md` §6).
* **Janela de deploy**: bundle novo com backend velho recebe 404 na faixa (fica oculta); backend
  novo com bundle velho mostra o marcado como evento comum por minutos.
* **O `rollback` do mês só em erro de banco**: em outro erro o pendente de `sync_events` fica na
  sessão, porque os e-mails já saíram. Nos caminhos novos que chamam `sync_events` dentro da
  unidade do evento, uma falha depois do e-mail o repete no ciclo seguinte.
* **Sair de SHOW num evento marcado apaga os ensaios do Google de verdade**; a devolução recria só
  o pai.
* **Achado fora de escopo**: o alerta de ensaio de SHOW criado direto no Google sai por thread
  antes do commit e a thread não acha o evento (`docs/05` 86).
* **Contagem pré-deploy (01/10/2026, T140)**, contra o espelho restaurado do dump de 01/10 02:00
  (último `audit_log` às 04:54 UTC), só leitura, 9 listas e 5 consultas ao Google: **9 meses (jan–set),
  440 eventos, zero fora da lista** — **0** passados com dinheiro ausentes (nada seria marcado),
  **0** que mudariam de data (nenhum e-mail de alteração), **0** inconclusivos, **0** vazios a
  apagar. O primeiro "Limpar eventos fantasma" pode rodar com a regra normal. A sonda repetiu a de
  30/09 (quatro apagados voltam com `status: cancelled`; o 1275 está presente). Saída em
  `specs/303-…/contagem_2026-10-01.txt`. A migration subiu limpa no espelho desse dump
  (`e5a1c7d93b20 → a7c3e91f4d28`), o que vale de ensaio da migration de produção.
* **Revert**: `git revert` do merge é seguro para o schema (coluna aditiva e nullable, sem
  downgrade), mas o código antigo trata o evento marcado como comum e o **apaga no ciclo seguinte**
  (até 10 minutos), com comprovantes, contrato e escala. Antes de reverter: listar os marcados
  (`google_missing_since IS NOT NULL AND cancelled_at IS NULL`) e **devolver todos** ao Google,
  inclusive os cancelados de verdade. Só reverter com a faixa vazia — anotar a lista não preserva
  nada.

### 302 — O artista passa a ver quando o evento termina, quando é o ensaio e de onde sai   (2026-09-22 · feature · sem migration)

> **EM PRODUÇÃO desde 22/09/2026 ~17:56** (merge `21db6b9`, push às 17:53:36). Nenhuma migration:
> tudo o que a tela passa a mostrar já estava no banco.
>
> **Como foi provado, e por que o 200 não bastava.** O `/api/` voltou JSON às 17:54:17, e isso era
> o contêiner **antigo** — a mesma armadilha da 301. As duas provas de verdade:
> **backend** conferido por SSH no `srv-da8o06on74is73ehf4q0` às **17:55:45** (`_antes_do_evento`
> = 3, `before_event` = 5, `role_type` = 4, `makeup_location_label` = 3 em `event_ops` e 2 em
> `email_service`, `DEPARTURE_DEFAULT_LOCATION` = 1, declaração `RBAC` em `portal_figurino` = 1);
> **frontend** às **17:56:08**, bundle `index-C6Fax3kW.js` (antes `index-BL8VeepX.js`), contendo
> a string `"Antes do evento"`, que só existe no código da 302. Janela do deploy: **2min32s**.
>
> **Publicada às 17:53, dentro do expediente**, a pedido do dono e contra a regra do `CLAUDE.md`
> §2 (publicar a partir das ~19h BRT). Fica registrado assim, e não como se tivesse sido no
> horário certo: quem estivesse salvando algo entre 17:53:36 e 17:56:08 pode ter perdido a ação.

**O pedido**: *"No portal do artista não aparece o horário final do evento. E eu queria pensar
contigo quais informações aparecem hoje para o artista para refinarmos. Ou adicionar mais coisas
ou retirar coisas que não são pertinentes."*

**O que o levantamento achou, com número atrás de cada coisa**

* **O horário final já chegava ao navegador e era descartado.** `_role_summary` serializava
  `end_at`, `portalAgenda.ts` declarava o campo, e nenhuma tela o desenhava. Os 475 eventos do
  espelho e os 64 futuros têm fim gravado, com duração real variada.
* **O ensaio é invisível justamente para quem vai ensaiar.** Ensaio é um `CalendarEvent` com
  `event_type='ENSAIO'` pendurado no show por `parent_event_id`. São 54, **todos** com data, hora
  e local; 10 futuros. E **nenhum dos 98 eventos ENSAIO tem `EventRole`** — o elenco fica no show,
  e o portal lista escalações. Ele cai **2 a 4 dias antes**, o que faz dele a informação mais
  urgente que o artista não tinha.
* **Maquiagem e saída existem e pararam de ser preenchidas**: 19 e 24 de 475, e **zero** dos 64
  eventos futuros. Expor sem mexer no processo não mudaria nada — daí o chip de pendência.
* **A tela chamava de "Personagem" quem não é**: 289 das 731 escalações com talento são cargo.
* **A Agenda repetia o Histórico inteiro, sem limite** — o artista mais ativo tinha 75 cards
  completos abaixo de "Próximos eventos".

**O que mudou**

Portal: faixa horária no card (Agenda e Convites); bloco **"Antes do evento"**, recolhido e
inexistente quando não há nada, com ensaio, maquiagem e saída **em ordem cronológica real**;
"Função" no lugar de "Personagem" para cargo; a seção Histórico sai da Agenda; a ficha de figurino
passa a dizer de que evento é.

Servidor: `_antes_do_evento` monta o bloco de toda a agenda em **uma** consulta, e `selectinload`
mata o SELECT-por-escalação. `makeup_location_label` traduz o código do banco e serve portal,
e-mail e WhatsApp. `portal_figurino.py` ganha a declaração de RBAC que faltava.

Interno: chip "Logística" nas pendências e aviso na seção que resolve, quando há elenco escalado
num evento futuro sem horários.

**Três decisões que só fazem sentido com o motivo junto**

1. **A `history` continua no payload da Agenda**, mesmo a tela tendo parado de usá-la.
   `manto-backend` e `manto-frontend` são serviços separados e não trocam de contêiner juntos: na
   janela de servidor novo com bundle velho, `agenda.history.map(...)` é `undefined.map` e a tela
   do artista fica **branca no celular**. Remover é do ciclo seguinte (`docs/05`). Pelo motivo
   simétrico, `before_event` e `role_type` nascem **opcionais** no TypeScript.
2. **A saída da seção Histórico desfaz metade da feature 229, de propósito.** A 229 pôs o link de
   avaliar também na Agenda porque *"as duas listas se chamam Histórico, então ela não tinha por
   que procurar a segunda"*. A causa era a **duplicação de nome**, e o link era remédio do
   sintoma; com uma lista só, o contador vermelho da barra inferior volta a ser caminho
   não-ambíguo. O link continua na aba Histórico. Ver também a **230**, que trouxe a escalação não
   recusada para as listas.
3. **A hora é que faz a linha existir, não o local.** O formulário interno pré-preenche "Local de
   saída" com "Manto Produções", então 7 eventos têm local **sem horário nenhum** (mais 1 na
   maquiagem). "Saída: Manto Produções" sem hora é ruído com cara de informação.

**O que a revisão achou e a spec não tinha visto**

* **Evento que termina no dia seguinte**: 34 no espelho, 4 futuros. `20:00 às 00:00` lê-se como
  vinte horas de trabalho. Nenhum dos 4 tem elenco ainda — é defeito que não aparece hoje e
  aparece sozinho.
* **Ensaio já realizado em show futuro**: a consulta dava **zero** hoje, então medir inocentaria.
  O que condena é a aritmética do calendário — o ensaio cai 2 a 4 dias antes, logo todo show passa
  por essa janela.
* **O "portal Jinja legado" citado em quatro artefatos não existe mais** (`routes.py` tem 82
  linhas e serve só a foto). A conclusão que se tirava dele estava certa; a razão, não — vinha de
  uma docstring desatualizada. Registrado como dívida em `docs/05`.
* **O primeiro preenchimento de logística não dispara o aviso "Ciente"**: `save_logistics` só
  registra mudança quando o valor anterior **existia**. Como nenhum evento futuro tem logística,
  todo preenchimento que esta feature provoca é um primeiro preenchimento. Fora de escopo, em
  `docs/05`.

**Verificação**: `verify_302.py`, **22/22**, com controles explícitos contra passagem a vazio — os
cenários que afirmam "aqui não tem bloco" exigem que um evento de controle **tenha** bloco, senão
passariam verdes num código que não faz nada. O cenário de desempenho mede a contagem de consultas
e prova que ela não cresce com o número de escalações.

### 301 — Todo o comercial volta a ver e abrir o orçamento de qualquer colega   (2026-09-21 · feature · sem migration)

> **EM PRODUÇÃO desde 22/09/2026 ~11:22** (merge `fad410f`, push às 11:20:56). Bundle novo no ar
> às 11:22:38 (`index-CCPaHfX0.js`, antes `index-B4bOLg8p.js`), provado pela string
> "Vendedor não identificado", que só existe no código da 301. Backend conferido por SSH no
> `manto-backend`: `_get_entry`/`_get_entry_para_excluir` presentes, **zero** ocorrências de
> `filter_by(user_id=current_user.id)` na listagem, `pode_gerir` em `agenda_read`, a guarda dos
> três verbos em `agenda_write`, a auditoria do reenvio e os blocos `RBAC:` nos três módulos.
> Publicada às 11:20 de uma terça, **dentro** do horário da equipe, com a janela de 502 conhecida
> e autorizada pelo dono.
>
> Verificação: `verify_301.py` 13/13 contra o `manto_local`, com cinco cenários que devem falhar
> (trocar/soltar alheio, re-aplicar alheio, DELETE alheio, FINANCEIRO no histórico, FINANCEIRO
> vinculando alheio).

**Causa → efeito, que é o ponto desta entrada.** Não foi decisão de produto, foi regressão com
origem rastreável: `6b191e4` (20/05/2026) liberou o histórico para todos, de propósito, e deixou o
`DELETE` com o dono; a feature **177** (23/07/2026) reescreveu a rota Jinja como endpoint de API e
recolocou `if not is_sa: filter_by(user_id=...)`, seguindo o **contrato dela**, que registrava
"demais só o próprio (mesma regra de `is_sa` em `routes.py:714`)" — mas `routes.py:714`, naquele
dia, já não tinha o filtro. Um documento desatualizado, implementado com fidelidade, valeu mais que
o código. Depois a regra foi herdada sem questionamento pela aba Comercial do evento (239) e pelo
vínculo orçamento↔evento (273).

**O que mudou.** `_get_entry_or_none(entry_id, is_sa)` — funil de quatro endpoints, cujo nome não
dizia se ali cabia dono — virou `_get_entry` (leitura, só existência) e `_get_entry_para_excluir`
(existência + autoria). A listagem perdeu o filtro por autor, ganhou `users` sempre populada e
`pode_excluir` por linha, e perdeu a chave `is_superadmin` (existia só para esconder coluna e
filtro; deixá-la viva é deixar a alavanca no lugar). O resumo do orçamento no evento ganhou `autor`
— não `vendedor`, porque `venda.seller` no mesmo bloco é o vendedor **do evento**, outra pessoa — e
`pode_gerir`, calculado na view.

**Duas travas que o conserto exigiu apertar, e não afrouxar.** (1) O `PATCH .../orcamento`
aplicava valores no vínculo ATUAL sem cair na guarda de 409 quando o id pedido era o mesmo — só não
vazava porque o 404 do alvo barrava antes; a guarda passou a cobrir os três verbos. (2) O
FINANCEIRO passa em `_can_manage_sale()` e hoje só é barrado por esse mesmo 404: a remoção teve de
ser condicionada a quem tem o módulo de Orçamento, senão a feature lhe daria acesso que o §Fora de
escopo nega.

**Dois defeitos de verificação, achados antes de rodar.** O cenário do re-aplicar nasceria vazio
(aplicar é idempotente: num evento já vinculado pelo caminho normal, uma re-aplicação *aceita*
também não mudaria nada), e o do `DELETE` não era discriminante (a guarda 409 de evento vivo
recusaria sozinha, mesmo com a autoria solta). Os dois ganharam arranjo obrigatório escrito na
spec. Também se achou, tarde, um **terceiro** consumidor de `GET /api/orcamento/historico` que
nenhum artefato citava: o selo de contagem da calculadora, que passa a contar o time e satura em
300 — efeito aceito e registrado.

**Registro do processo, porque se repete.** O `/speckit-analyze` deu 100% de coerência entre spec,
plano, tarefas e contrato **enquanto** os quatro diziam a mesma coisa errada sobre a ordem de duas
guardas no `DELETE` (a autoria vem antes do 409, não depois). Consistência entre documentos não é
prova de verdade; quem achou foi uma passada que abria o código para refutar.

### 300 — Catálogo rápido: a tela abre sem ficar esperando   (2026-09-16 · feature · sem migration)

> **EM PRODUÇÃO desde 18/09/2026 ~22:01** (merge `5b327ed`, push às 21:59). O backend novo se provou
> sem sessão: `GET /api/admin/catalogo/categorias` respondia **405** no antigo (o caminho só existia
> para POST) e passou a **401** no novo, depois de ~1 min de 502 na troca de contêiner. O bundle novo
> traz os textos que só existem na 300.

**Na produção.** A vitrine foi medida por GET público **antes e depois do deploy**, com hash do JSON
canônico: as três respostas saíram **idênticas** — a prova do FR-003 no servidor real, não no
espelho. E o tempo, com os workers já quentes (8 amostras; o piso da rede daqui ao Render é 357 ms):

| Endpoint | Antes | Depois |
|---|---|---|
| `/api/catalogo` | 1.857 ms | **825 ms** (−56%) |
| `/api/catalogo/categorias` | 1.073 ms | **415 ms** (−61%) |
| `/api/catalogo/categoria/<maior>` | 722 ms | **364 ms** (−50%) |

As duas últimas ficaram praticamente no piso da rede: o servidor quase não gasta tempo. A produção
era ~3× mais lenta que o espelho **por causa** do N+1 — lá cada uma das 917 consultas atravessa a
rede até o Postgres gerenciado. *(A primeira medição depois do deploy deu +16% na página de
categoria: eram só 3 amostras num contêiner recém-subido, cada uma num worker frio compilando as
consultas novas. Refeita com os workers quentes, caiu à metade.)*

**Problema.** O dono: *"a página de gerenciamento do catálogo está extremamente lenta… não sei se
por conta das fotos"*. A suspeita estava certa pela metade, e a metade que faltava era maior.
Medido no espelho (458 produtos, 2.674 fotos), antes de qualquer alteração:

| Onde | Consultas | Tempo |
|---|---|---|
| `GET /api/admin/catalogo` | 1.846 | 1,56 s |
| `GET /api/admin/catalogo/personagens` | 474 | 854 ms |
| **aba Personagens aberta** (dispara os dois) | **2.320** | — |
| `GET /api/catalogo` | 917 | 661 ms |
| `GET /api/catalogo/categorias` | 492 | 305 ms |
| `GET /api/catalogo/categoria/<maior>` | 182 | 124 ms |

**Duas causas independentes, e o JSON não era nenhuma delas** — 199 KB é irrisório.

1. **Uma consulta por produto, várias vezes.** Não existia um `joinedload`/`selectinload` em todo o
   caminho do catálogo; todos os relationships são `lazy=True`. A armadilha que multiplica tudo:
   `CatalogItem.cover_image` **não é coluna, é property sobre `images[0]`** — pedir "só a capa"
   carrega a coleção inteira de fotos daquele produto. Na visão Personagens o custo vinha do laço
   dos avulsos, que tocava `item.characters` uma vez por produto só para um teste de verdade/falso.
2. **Foto grande em caixa pequena.** Cada capa é leve (a 268 já comprimiu), mas eram **458 de uma
   vez, em tamanho original, em caixas de 32 a 64 px** — 95,4 MB assim que a tela abria, sem
   `loading="lazy"`. A miniatura de 128 px existe desde a 270 e custa <10% dos bytes; o gerenciador
   era o único lugar do sistema que nunca a pedia.

**Solução.** `selectinload` **no ponto que precisa** — as três listagens do gerenciador e da
vitrine —, nunca no `models.py`: mudar o `lazy=` do modelo resolveria numa linha e alteraria o
comportamento de todo o sistema, inclusive escrita e telas que não pediram nada. Do lado do
cliente, `assetUrl(url, { largura: 128 })` nos 8 pontos de render do gerenciador, `<Foto>` do
`@manto/ui` (que já traz `loading="lazy"` e o espaço reservado para a foto que sumiu do disco) e,
na vitrine, as **duas lacunas que a 270 deixou**: a grade de categorias (640 + `srcset`, mesmo
tamanho do `ProductCard`) e a lista de desejos (128 num quadrado de 64 px — literalmente o
desperdício de ~380× que motivou aquela feature). Mais `GET /api/admin/catalogo/categorias`, porque
abrir um produto para editar baixava a listagem inteira para desenhar 39 opções, e uma pausa de
300 ms nas **duas** buscas que consultam o servidor — a do topo da própria listagem e a do painel
de elenco, que varria o catálogo a cada tecla para descartar tudo menos 8 —, com a lista deixando
de piscar esqueleto a cada letra. A busca do modo Personagens segue instantânea de propósito: ali
o filtro é client-side e não consulta nada.

**Decisões que valem lembrar.** **Sem paginação** — medido que não é preciso (o catálogo inteiro
sai em menos de 0,11 s depois do carregamento antecipado) e a visão Personagens **precisa** da
lista inteira para o "usar em outro tema" funcionar. A **decisão 7 da 270** ("o resto do ERP
interno não entra: as telas internas mostram poucas imagens por vez") foi revertida de propósito,
**só para as listas do catálogo** — a premissa é falsa aqui (são 458, não poucas) e continua
verdadeira no resto (dívida 56). A **decisão 9 da 270** segue de pé: o palco do produto continua
servindo o arquivo original, conferido na tela.

**Achado de passagem — a ordem nunca foi garantida.** Com o carregamento antecipado, a resposta
mudou: nomes de categoria e um par de personagens empatados em `position` trocaram de ordem. Era
ordem vinda do *plano de consulta*, não de regra nenhuma (`categories` não declara `order_by`; com
empate, o `sorted` estável do Python preservava a ordem de chegada do banco). A ordem virou
explícita por **`id`** — e, medido no código da `main` contra o mesmo espelho, isso reproduz
**exatamente** o que a produção servia: 0 de 458 produtos mudam.

**A primeira escolha foi a errada, e a revisão pegou.** Antes do deploy, uma revisão adversarial
(cinco revisores por dimensão de risco, três céticos por achado, um crítico de completude) achou
**9 problemas, todos confirmados**. Os três que valem lembrar: (1) eu tinha ordenado as categorias
**alfabeticamente**, o que mudaria 123 produtos — e o card da vitrine mostra só as 3 primeiras
etiquetas, então a cliente veria etiquetas diferentes; (2) a busca Adotar/Vincular, com a pausa e a
"lista anterior" que eu mesmo introduzi, mostrava linhas de OUTRA busca **com o botão ativo**, e o
clique mirado num item podia cair em outro — corrigido e provado na tela com o componente real (72
amostras, 0 violações); (3) a grade de fotos da edição passaria a gerar de 9 a 17 variantes de uma
vez dentro do gunicorn — voltou a pedir o original.

**Verificação.** `verify_300.py` **8/8** contra o `manto_local`. O critério é **contagem de
consultas** com ouvinte de SQL, nunca relógio (que varia com a máquina e ensina a equipe a ignorar
o verify), e a resposta é comparada por **sha256 contra uma referência capturada ANTES da primeira
alteração** (`referencia_300.json`) — sem ela, "a resposta não muda" seria promessa sem
verificador. Depois: 6 consultas no gerenciador, 6 na visão Personagens (era 474, **com o hash
idêntico**), 4 na vitrine. Typecheck limpo nas três SPAs, `ruff` limpo, e as telas abertas: grade
de categorias e lista de desejos pedindo variante em 375×812 sem rolagem horizontal, palco no
original, e o gerenciador com **37 de 37 imagens em `/t/128/`, nenhuma no original e nenhuma
carregada** num documento 16× mais alto que a janela.

**Depois do deploy.** Nada obrigatório — o aquecimento foi feito **antes**. A premissa original
("cache frio, 9 arquivos") era do **espelho local**. Na produção a galeria já estava quente (2.628
variantes de 128 px, do `warm-thumbnails` da 270), mas essa contagem agregada escondia que as
**fotos de personagem** nunca tinham sido aquecidas a 128 — o comando não as cobre, e nenhuma tela
da `main` as pedia nesse tamanho (pego na segunda revisão). Das 243 fotos de personagem da
produção, **só 44 existem no disco**: as outras 199 se perderam na migração do Railway (ver 292) e
respondem 404 sem gerar nada — na tela, viram o 🎭 do `<Foto>` em vez de imagem quebrada. As 44
foram aquecidas antes do deploy, uma por vez, pela rota pública. Duas lições: número de cache do
espelho não diz nada sobre o disco da produção, e contagem agregada não diz QUAIS arquivos estão lá.

### 299 — Sem valor e cobranças            (2026-09-15 · feature · sem migration)

**Motivação.** Conversa com o dono em 10/09 (feature B do plano da 298). A cobrança da Home olhava
só o próprio evento: no grupo 344 via R$ 3.078 recebidos de R$ 5.508 e cobrava R$ 2.430 que a
cliente pagou num outro evento do grupo (4 comprovantes, R$ 9.955, estavam em eventos que não são o
principal). Com metade paga, a venda só aparecia a 2 dias da festa — 25 escondidas em 14/09 —, 5
das 15 linhas eram alarme de centavos (dois eventos de R$ 0,01 "segurando a data", três sinais com
até R$ 0,50 a menos) e evento sem valor não aparecia em lugar nenhum (6 vendas em 14/09). O total
do topo somava tudo, inclusive o que era só informação.

**Decisões do dono (17 respostas, 14/09).**
- O recebido do grupo vale na Home e na página do evento (o "a receber" do Financeiro fica).
- Compromisso interno = título com 🟧/🟠 (o tipo vazio não serve: a venda 395 não tem tipo).
- Total do topo: só vermelho + amarelo das listas comerciais; operação conta como antes. Os cards
  comerciais mostram o mesmo número.
- Cobranças: vermelho vencido ou até 2 dias; amarelo 3–30 ou sinal pendente; cinza > 30; em ordem
  de cor e vencimento ("sobe com as urgentes"), com "sem sinal" no vermelho. Sem valor: régua da
  298 ("se está sem valor de venda, precisa ter o quanto antes").
- Sinal pendente vale na hora e não vale com data combinada nem cronograma; a data combinada
  vence a parcela.
- Dois painéis, "Cobranças" e "Sem valor". "Pôr o valor" em 2 cliques (a aba abre em edição).
- Valor abaixo de R$ 1,00 sem "Valor a definir" é recusado (também na aba Comercial); o evento
  que já está com R$ 0,01 salva outras mudanças sem ninguém mexer no valor.
- Comissão tardia no mês do valor, só quando o evento já existia antes, sem valor — a venda
  lançada na virada do mês segue a data da venda. A de R$ 0,00 "paga" não conta quando há
  comissão de verdade a pagar. Cortesia nunca comissiona.
- Na segunda convergência (15/09): o painel do orçamento continua só leitura para o FINANCEIRO (a
  lista e o vínculo são do vendedor dono); na página, a cortesia diz "cortesia ou permuta", sem
  "falta" nem "Quitado".
- Os dados que podem enganar as listas (344 e os outros duplicados, comprovantes sem valor) são
  conferidos pelo dono **antes** do deploy.

**O que mudou.** Contratos em `docs/01` §3.2, §3.3 e §4.3; telas em `docs/02` (Home, `/events/new`,
aba Comercial); invariante 12 da Agenda em `docs/04`; dívidas 45–55 em `docs/05`. Núcleo novo
`app/financeiro/cobranca_ops.py`, sem migration. Commits: `7272c52` base (constantes, predicados,
núcleo, verify escrito antes) + História 1 (Home e página somam o grupo) · `dafa04d` Home com os
dois painéis, cards e total (Histórias 2, 4 e 5; peças da 298 extraídas para
`components/home/`) · `2302882` "Valor a definir" (História 3: validação por campo, `/comercial`,
orçamento sobre o simbólico, comissão R42/R45) · `57976c2` correção achada na tela. Antes deles, a
esteira: `627cad4` spec, `5b43959` plano, `72409ef` checklist, `1a2876b` tarefas, `35ed3d8` analyze.

**Pegadinhas.**
1. **`event_type` vazio não é ensaio**: `event_type != 'ENSAIO'` em SQL descarta o `NULL` e some com
   a venda sem tipo. O núcleo julga no Python, pelo principal (a do `/vendas` ficou: dívida 47).
2. **O bundle em cache não tem ErrorBoundary**: `pending_payments` continua lista, com as chaves
   antigas e `severity` na união antiga; no TS, `undefined` (servidor antigo, não desenha) é
   diferente de `null` (a lista falhou, desenha o aviso). Conferido na tela com o payload antigo e
   com a `DashboardPage` da `main` sobre o payload novo.
3. **A edição completa escreve no Google**: o verify troca `routes.insert_event`,
   `routes.update_event` e `service.update_event` por falsos que contam, e `service.insert_event` e
   `load_credentials` estouram. 17/17 com 2 inserts e 4 updates falsos, nenhum real.
4. **A comissão de R$ 0,00 "paga"** da venda simbólica bloqueava a de verdade. O corte vai na
   própria consulta, com ordem por id: testar depois do `.first()` duplicaria a comissão a cada
   `_resync_pending_commissions` (achado da verificação das correções do analyze; cenário 5h').
   Na convergência o corte ficou restrito à comissão calculada acima de zero: com taxa 0%, ignorar
   a paga abriria uma linha nova de R$ 0,00 a cada pagamento. Na segunda, ficou só na comissão
   comum (a EducaManto fica como antes), e a cortesia passou a nunca comissionar, mesmo a antiga
   com valor gravado. Na terceira, a data de ciclo da 299 ganhou uma marca nas notas da linha: a
   regra que adivinhava pela data do evento e pela troca de vendedor errava para os dois lados.
5. **`created_at` é UTC ingênuo**: o mês de cadastro do R45 é tirado em São Paulo.
6. **"Pôr o valor" foca o valor de venda final, não o bruto**: o `VendaForm` não deriva um do outro,
   e quem digitasse só o bruto salvaria e continuaria em "Sem valor".
7. **Só a tela achou**: com a lista em erro o painel nascia fechado e o cabeçalho do `SectorPanel`
   dizia "Tudo em dia ✓" pela contagem 0 — o aviso ficava atrás de um ✓ falso. `falhou` no
   `SectorPanel`, e o painel com falha nasce aberto.
8. **Dados de produção**: comprovantes que parecem duplicados (vendas 85, 288, 309, 344) e
   comprovantes sem valor que mudam a cobrança (274, 292). O 288, por exemplo, aparece "Quitado"
   com R$ 11.000 recebidos de R$ 5.500, porque o mesmo PDF está nos dois eventos.

**Verificação.** `specs/299-sem-valor-cobrancas/verify_299.py` 17/17 contra o `manto_local` (a
primeira rodada, 2/17 pelos motivos certos, está em `verify_299_primeira_falha.txt`; a final em
`verify_299_saida.txt`). `verify_298` 17/17 e `verify_273` 15/15 de novo. `verify_174` 15/18: duas
falhas antigas (a Home Jinja responde 301 desde a 206) e a do REVENDEDOR que o `.first()` sem ordem
às vezes pega (dívida 54). `npm run typecheck` limpo; `ruff` limpo nos arquivos tocados, fora os 8
erros antigos de `calendar/routes.py` (dívida 55). Tela conferida no harness com fixtures reais do
`manto_local`: Home normal, vazia, em erro, com servidor antigo e como FINANCEIRO; os 2 cliques;
principal, satélite, R$ 0,01 e a definir; cadastro e edição; Home a 375 px sem rolagem horizontal.

**Antes do deploy** (decisão do dono, R41). Rodar `specs/299-sem-valor-cobrancas/dados_pre_deploy_299.py`
no `manto-backend` pela entrada padrão do SSH (só leitura), entregar a lista ao dono e publicar só
quando ele pedir, fora do horário, com o aviso à equipe do `quickstart.md` §0. Sem comando
pós-deploy. Depois do deploy: comparar os ids da consulta do SC-001 com o painel "Sem valor" e rodar a
consulta do SC-008 30 dias depois (dívida 53).

### 298 — O formulário vira evento            (2026-09-11 · feature · migration `e5a1c7d93b20`)

**Motivação.** Conversa com o dono em 10/09. A cliente é atendida no WhatsApp/Kommo, preenche o
pré-contrato (que gera o contrato no Clicksign) e alguém precisa lançar o evento na agenda — é aí
que se perdia, historicamente. A Home dizia **1.347** formulários sem evento porque contava a carga
histórica do WhatsForm (2023 a maio/2026, importada de propósito como histórico da cliente); desde
01/06 eram **36** (17 com a data informada por vir, 19 já passada). 11 dos 36 eram de clientes que
preencheram mais de uma vez; **7** já tinham o evento da cliente na agenda com data igual ou quase
(23/07 no formulário, 22/07 na agenda) — só não estavam ligados. 85 de 178 estavam "sem cliente",
quase sempre porque ligar ao evento não trazia a cliente. E a comercial não lia o sino (11 de 12
avisos sem abrir).

**Decisões do dono (10/09 e 11/09).**
- Vocabulário: **Formulário** (o pré-contrato), **Evento** (a festa na agenda), **Data informada**.
  Nunca "festa sem evento".
- Corte pela data de **chegada** do formulário (≥ `release_date` em SP; vazia = 01/06/2026). O que
  chegou antes é histórico e nunca é tarefa.
- Todo formulário desde o corte tem **destino**: evento, encerrado com motivo (desistiu, repetido,
  preenchido errado, teste, outro + frase) ou a lista da Home. Evento **cancelado** mantém o
  vínculo; **excluído** ou desvinculado devolve à lista.
- Home: painel próprio depois do Comercial, dois grupos, vermelho 0–7 dias, amarelo 8–30 e todo
  "já passou", cinza > 30 ou data suspeita; urgência também em palavras; 6 linhas e "Mostrar
  todas"; linha resolvida sai animada ("sem animação onde não der, tudo bem").
- Mesma cliente (telefone) = uma linha, "preencheu N vezes", "Este é o que vale" encerra os outros
  como repetido. Sugestão: evento livre da cliente a ±3 dias, menor diferença, empate → o mais
  cedo; "Não é este" pede confirmação e é definitivo.
- "Criar evento" preenche tudo o que a cliente escreveu, nos dois vocabulários — nunca valor,
  vendedor nem título —, com selo "do formulário" e alertas; o Salvar **nunca** fica desabilitado
  (data suspeita: `setError` no campo, foco e rolagem).
- Cliente nos dois sentidos, sem trocar ninguém quando divergem (a comercial escolhe "usar a
  cliente do evento"); aviso do sino apagado para todos ao ganhar destino; reabrir não reacende;
  formulário que já chega ligado não avisa.
- Encerram e reabrem COMERCIAL, FINANCEIRO e SUPERADMIN; os dados para o cadastro são de quem cria
  evento. Lista de motivos servida pelo servidor; campos novos opcionais no React (servidor e site
  sobem separados). O verify pode criar evento de teste só com "[TESTE verify 298] pode apagar" no
  título — e troca o `insert_event` por stub. Deploy fica para depois.

**O que mudou.** Contratos e endpoints em `docs/01` §2, §3.2, §3.14 e §4.3; telas em `docs/02`
(Home, `/events/new`, `/formularios`); invariantes em `docs/04` (Formulários). Oito commits por
história: `21f5fb1` núcleo (migration, `apply_event_link` único, guardas de 409) · `eafe948`
painel da Home e cartões por destino · `e6d4a55` encerrar/reabrir · `b7eb5b2` repetidos ·
`1ab8745` sugestão · `5df1cc3` cadastro a partir do formulário · `1d3c782` divergência, sino e os
dois comandos · correção da hora do WhatsForm achada na conferência de tela · convergência
(T056–T060). O plano previa um arquivo novo no front, o diálogo de encerramento; saíram dois. O
segundo é `components/formularios/SugestaoDeEventoFaixa.tsx`, a faixa "Parece ser o evento de…"
com o "Não é este" confirmado. A Home e o detalhe de `/formularios` usam a mesma faixa, porque uma
cópia em cada tela acabaria divergindo.

**Pegadinhas.**
1. **`FormResponse.created_at` é UTC ingênuo** (`utcnow`); o resto do sistema é `now_sp`. Comparar
   com a meia-noite "ingênua" do dia punha no mês novo o formulário que chegou às 21h da véspera em
   Brasília. O corte é a meia-noite de SP convertida para UTC; `created_at` passou a sair com
   `+00:00` na API (sem isso "Recebida em" mostrava 3 h a mais). `closed_at` segue o mesmo fuso.
2. **Três caminhos gravavam `event_id` fora do núcleo** (criar evento, envio público,
   reprocessamento do sync), cada um esquecendo uma parte (cliente, trava, aviso), e `link_event`
   **sobrescrevia** vínculo existente enquanto a aba Comercial recusava. Tudo passa por
   `apply_event_link` e o segundo vínculo é 409 em todos.
3. **O `POST /api/events` escreve no Google antes do banco**: a guarda "formulário já tem evento"
   vem antes do `insert_event`, com o formulário bloqueado (`FOR UPDATE`) até o commit — senão dois
   cliques deixam festa duplicada na Agenda. Custo aceito: a linha fica presa durante a chamada ao
   Google. A rota Jinja de criação não tem essa guarda prévia (dívida 43).
4. **Dois vocabulários de chave**: metade dos formulários desde junho é da carga WhatsForm (slugs
   do rótulo, hora dentro de `data_do_evento`). E a conferência de tela com os dados reais achou o
   que o verify não pegaria: essa hora é a do **seletor de data-hora**, que a cliente nem sempre
   mexe (15:03, 12:04, 04:00 na base) — o cadastro abria festa às 04:00 e jogava fora o intervalo
   claro do período. Ela agora só vale se plausível (7h–23h, minuto múltiplo de 5) e cede ao
   intervalo escrito.
5. **`formatRelativeDay` (`@manto/ui`) usa o relógio do navegador** e diz "ontem/há N dias": a
   distância da Home vem do servidor (`dias_ate_a_data`, "hoje" de SP) com formatador local.
6. No envio público a cliente pelo telefone roda **antes** do vínculo de evento: o núcleo leva a
   cliente do evento para o formulário, e se rodasse primeiro a origem viraria `evento` e o
   preenchimento de CPF/CNPJ e endereço na ficha nunca rodaria.
7. O `verify_266` testa os contadores que a 298 substituiu e falha agora (dívida 44).

**Verificação.** `verify_298.py` **17/17** contra o `manto_local`
(`specs/298-formulario-vira-evento/verify_298_saida.txt`; a primeira falha, 1/17, está em
`verify_298_primeira_falha.txt`), com `insert_event` trocado por stub que falha — **0 chamadas ao
Google**; o cenário 15 recusa CASTING e FINANCEIRO com 403 exato e o controle COMERCIAL recebe 200;
escrita conferida por conexão separada. `npm run typecheck` (três SPAs) e `ruff check` limpos.
Conferência de tela no Browser pane com os formulários reais do espelho (20 sem destino, 16
linhas): painel com os dois grupos, marcas, faixa de sugestão ("Parece ser o evento de 22/07/2026
— (SHOW) ANNA + ELSA" para um formulário de 23/07), expansão dos repetidos, confirmação do "Não é
este" (cancelada), cartões de `/formularios` somando o total (20 + 116 + 0 + 1.372 = 1.508),
detalhe com as seções Evento e Destino, e "Encerrar" com "Outro" sem frase apontando o campo
(`aria-invalid`, foco) sem enviar nada. Cadastro de evento aberto, **sem salvar**, a partir de um
formulário do site com data de 2049 (selo "do formulário" em 11 lugares, alertas com o texto da
cliente, caixa "A data está certa"; salvar sem marcar deixou o campo vermelho com a explicação, o
foco na data, o botão ativo e **zero** `POST /api/events`), de um da carga WhatsForm (17:00–18:00
e a faixa "Ligar a este evento") e de um corporativo (CORP, endereço do evento, Briefing, alertas
de endereço sem CEP, período "Noturno" e pagamento "Em 2x"). "Ver como FINANCEIRO": as linhas
trocam "Criar evento" por "Abrir". Celular (375 px): sem rolagem horizontal e com as 20 ações da
lista dentro da tela. Três ajustes saíram dela: a hora do WhatsForm (pegadinha 4), a linha de data
suspeita que dizia "em 8241 dias" e a vírgula dobrada no endereço ("Rua Parauna,, 23") quando a
cliente digita a vírgula no próprio campo.

**Em produção (14/09/2026).** O push saiu às 11:53 (merge `ca265c1`). A versão nova respondeu às
11:55:41, depois de ~50 s de 502 na troca do contêiner. A migration `e5a1c7d93b20` está aplicada
(`flask db current`). No SSH do `manto-backend`, com `MANTO_SEM_THREADS=1`, cada comando rodou
primeiro contando e depois com `--execute`:
- `flask formularios-avisos-resolvidos` marcou **41** avisos como lidos;
- `flask formularios-cliente-do-evento` deu a cliente do evento a **65** formulários. Os 4 que
  sobram estão ligados a eventos sem cliente.

A recontagem deu 0 nos dois. Destinos lidos na produção: 1.551 formulários = 37 sem destino +
142 com evento + 0 encerrados + 1.372 do histórico. A Home mostra os 37 em 32 linhas: 15 com a
data informada por vir e 17 com ela já passada. Desde 10/09 chegou mais 1 formulário depois do
corte (178 → 179), e os sem destino foram de 36 para 37.

### 263b — O proxy que guardava para sempre o vídeo que ninguém mais assistia            (2026-09-11 · hotfix · sem migration)

**Sintoma.** Na noite de 10/09 o dono mandou os gráficos do Render: memória do `manto-frontend`
subindo em escada de 55% para 100% (512 MB) ao longo do dia, p90 do backend com picos de 10 min,
um upload de vídeo de tag NFC "travado em 43%" e a tela de login demorando "anos". Nas palavras
dele: "talvez tenha alguma coisa acumulando e não saindo" — e "se esse processo de colocar a
moldura no vídeo for muito custoso eu posso abandonar". Às 22:06 o Render matou o contêiner
("Ran out of memory, used over 512MB") e o site voltou sozinho; o mesmo evento já tinha
acontecido em 08/09 às 11:11, antes da 297.

**Causa.** Medido por SSH no contêiner moribundo (01:03 UTC): o processo Node tinha 85 MB de RSS;
os 432 MB restantes eram `sock` do cgroup — buffer de recepção TCP no kernel — em 142 sockets,
com 147 descritores de socket e 27 de `apps/public/dist/index.html` abertos no processo;
`memory.events max` = 726 446. O backend estava ocioso (threads em `futex`/`ep_poll`, `sock` de
40 KB, nenhum ffmpeg): a conversão da 297 não tinha nada a ver, e não havia o que abandonar.

O vazamento é do proxy (`frontend/server.js`, http-proxy 1.18.1), reproduzido localmente com o
arquivo da `main` intacto. O http-proxy só solta a conexão com o Flask em `req.on('aborted')`, e
em Node ≥ 16 o `req` de um GET é consumido e destruído no primeiro tick (autoDestroy) — quando o
celular some no meio da RESPOSTA, nada mais dispara em `req`. O `proxyRes.pipe(res)` vê `res`
fechar, faz `unpipe` e PAUSA `proxyRes`; pausado, o Node para de ler o socket do Flask, o kernel
enche a fila de recepção (até 6 MB) e ninguém a esvazia: o socket fica em CLOSE_WAIT com os dados
dentro até o processo morrer. Em rota `/api` o `proxyTimeout` de 180 s — que é de INATIVIDADE,
não de duração — limpava; em mídia, que a 263 isentou com prazo 0, era para sempre. Cada vídeo
aberto e abandonado (aba Vídeos com dez players, barra arrastada, `/nfc/<code>` fechada) deixava
até 6 MB presos; 142 × ~3 MB = a escada. A 297 acelerou de 3,7 dias para 29 h porque a página
pública passou a tocar vídeo. Upload abortado NÃO vaza (corpo incompleto ⇒ `'aborted'` dispara);
o "travou em 43%" foi consequência: sem memória para socket, o contêiner nem fechava o TLS com o
backend (`write ECONNRESET` no log das 21:50). Nas 24 h anteriores, zero linha `[proxy]` — o
vazamento é silencioso.

**Correção (só `frontend/server.js`).**
1. `proxy.on('proxyReq')` registra `res.once('close')` → `proxyReq.destroy()` quando
   `res.writableFinished` é false — solta o Flask também quando o cliente some depois de mandar
   o corpo e antes da resposta.
2. `res.on('pipe')` no handler destrói qualquer origem pipada em `res` no mesmo caso: o
   `proxyRes` do Flask e o `ReadStream` do serve-handler (os 27 `index.html`).
3. O inverso: `proxyReq.once('close')` → `res.destroy()` quando `res.writableEnded` é false. Se é
   o Flask que some antes de terminar (prazo, worker reciclado, deploy no meio de um download), o
   http-proxy destruía o `proxyRes` sem `end` e o cliente ficava mudo — sem EOF, o player não
   refaz o `Range`. Achado por duas lentes da verificação adversarial; pré-existente em `/api`.
4. Mídia deixa de ter prazo 0: `MEDIA_PROXY_TIMEOUT_MS` = 10 min de inatividade do socket com o
   Flask (transferência que flui nunca dispara; o Chromium fecha sozinho a conexão de mídia ociosa
   em ~15 s e reabre com `Range` ao dar play). O comentário passa a dizer o que o prazo mede.
5. `server.requestTimeout` = 30 min (o default de 5 min do Node respondia 408 a qualquer upload
   mais longo — defeito latente da 297; medido: upload de 330 s dá 408 na `main`, 200 no branch)
   e `headersTimeout` = 60 s explícito.
6. Linha `[vida]` a cada 5 min no log: conexões, clientes que sumiram, RSS, recursos vivos por
   tipo e `sock`/total do cgroup — o que teria mostrado a escada na primeira hora.

**Verificação.** `verify_263b.py` 21/21 contra o `server.js` do branch e 9/21 contra o da `main`
(`--antes`), falhando exatamente nos cenários de abandono: 5 downloads de mídia abandonados →
`main` deixa 5 sockets ESTABLISHED com o backend aos 12 s, o branch solta em 0,5 s; backend que
já terminou (0,6 MB) → `main` 5 CLOSE_WAIT, branch 0; rota `/api` idem; cliente que some antes da
resposta → `main` responde para ninguém e deixa CLOSE_WAIT, branch fecha antes de o backend
responder; backend que morre no meio → `main` deixa o cliente mudo, branch entrega EOF em 0,5 s.
Fluxos legítimos iguais nos dois: download de 40 MB por Range (206, bytes exatos), upload de
20 MB com backend lento (200), JSON, SPA `/` e `/nfc/<code>`, redirect `/f/`, 502 com backend
fora do ar. Não usa `manto_local`: o "banco" é `harness/upstream.js`, um backend falso que conta
o que acontece com cada conexão. Três lentes adversariais independentes (regressão, eficácia,
produção — 870 requisições legítimas sem erro, 200 abandonos em série, handles 249 × 349 na
`main`, APIs conferidas na doc do Node 20) não refutaram. Node local 24.18; produção roda 20.20.2
(mesma semântica de autoDestroy desde o 16).

**Em produção desde 11/09/2026 03:14** (merge `2914e98`, deploy dos dois serviços; contêiner novo
do frontend com Node 20.20.2, 78 MB de memória e 4 KB de `sock`). Prova feita em seguida contra a
produção: 5 downloads do vídeo de abertura (`/api/nfc/abertura/video`, Range) abandonados a 1 MB
→ `sock 0`, TCP inuse 2 e 19 descritores no node em 5 s — antes do hotfix cada um ficaria preso
com MBs de fila no kernel. Antes do push, o contêiner reiniciado às 22:06 já tinha voltado a
acumular 185 MB de `sock` em 70 sockets (02:14).

**Como conferir em produção.** Por SSH no `manto-frontend`, depois de abrir e fechar a aba
Vídeos: `egrep "^(sock|anon) " /sys/fs/cgroup/memory.stat` — `sock` volta a poucos MB; no log,
`[vida] … sumiram=N … sock=XMB` com `sumiram` subindo e `sock` estável. **O gráfico de memória
do Render conta buffer TCP do kernel**: RSS baixo com memória em 100% é socket preso, não heap.

**Fora de escopo.** `BACKEND_URL` pela URL pública (a rede privada do Render existe — hostname
interno em Connect → Internal — mas mudar mexe em `Host`, cookie e `X-Forwarded-*`; registrado no
docs/05); `keepAliveTimeout` de 5 s vs o idle do edge; cancelar o body do `fetch` do OG em 404;
medir os descritores de `index.html` (cobertos pelo mesmo gancho, sem cenário próprio).

### 297 — A luminária vira portal: vídeo leve com moldura, menu na tag e o recado da cliente            (2026-09-09 · migration `c9f4a2b71e60`)

**Contexto.** O dono mandou um print da aba Vídeos de `/3d/tags` com os dez cards exibindo "O vídeo
não pode ser executado porque o arquivo está corrompido", junto de três pedidos: moldura automática
no vídeo, um menu na página pública da tag, e um recado que a cliente pudesse escrever de volta.

A investigação desmontou a premissa da queixa. Os dez arquivos estavam **íntegros**: as caixas MP4
fechavam no tamanho exato, eram H.264 + AAC com `moov` no início, e a rota pública os servia com
`206`, `video/mp4` e os bytes certos. O que estava errado era o **peso**: eram os arquivos crus da
câmera — 1080x1920 e **2160x3840**, de **23 a 76 Mbps**, de 42 a 147 MB para 14 a 42 segundos. Um
deles tem 16 segundos e 147 MB. Nenhum celular em 4G carrega isso, e dez decodificadores 4K na
mesma tela esgotam o navegador (o `MEDIA_ERR_DECODE` que o Firefox traduz como "corrompido"). Desde
22/08 houve ~45 acessos reais a essas tags: essas pessoas provavelmente nunca conseguiram assistir.

Isso mudou a natureza do pedido: a moldura não é enfeite sobre um pipeline que funciona — ela entra
de carona no processamento que precisava existir de qualquer jeito.

**O que mudou.**

*(a) Conversão.* `app/impressoes3d/video_ops.py` (novo, núcleo puro e agnóstico de domínio) sonda e
converte com o `ffmpeg` que **já existe** no contêiner do Render. Cadeia:
`scale='if(gt(iw,1080),1080,iw)':-2,setsar=1` e, para a moldura, `scale2ref` — que redimensiona o
PNG ao tamanho exato do vídeo já normalizado, e é isso que faz **uma** moldura servir a qualquer
vídeo. Saída `crf 23 -maxrate 5M -movflags +faststart`, medida em ~14,5 MB por 30 s.

*(b) Fila.* `add_delivery` não converte mais: grava o cru em `nfc_media/entrada/`, cria a linha em
`pendente` e devolve. A thread `nfc-video` (`app/__init__.py`, molde do `virtual-sweep`) drena a
fila **um vídeo por vez**, com `nice -n 19` e `-threads 1` — o contêiner tem UMA CPU, dividida com
os três workers do gunicorn. O claim entre workers é `UPDATE ... WHERE processing_status =
'pendente'` na própria linha da entrega, com o `AND` repetido depois do subselect (sem ele, dois
workers que escolhessem a mesma linha fariam os dois o `UPDATE`).

*(c) Dois arquivos, não três.* Guarda-se o **mestre** 1080p sem moldura e o **entregue** com ela;
sem moldura, os dois são o mesmo arquivo. Guardar o cru daria a mesma reversibilidade custando 150
MB por vídeo e estouraria a cota do backup de mídia no Drive (já em 6,5 dos 15 GB da conta de
serviço).

*(d) Página pública.* `/nfc/<code>` vira máquina de cenas — `capa → abertura → menu → mensagem →
agradecimento` — com `AnimatePresence mode="wait"` sobre o palco de céu estrelado da 255, que nunca
desmonta (a estrela só recua nas cenas de vídeo). O menu tem "Ver a mensagem especial" (só quando há
entrega pronta), Spotify e Instagram, os dois últimos com URL vinda do servidor.

*(e) Recado.* `nfc_tag_messages` + `nfc_recados_ops.py`. O `client_id` é **fotografia** do vínculo
no instante do envio, não referência viva: a tag pode ser reassociada amanhã, e o recado pertence a
quem o recebeu hoje. Avisa pelo sino interno da 272 (`KIND_RECADO_NFC` → ARTISTA_3D/SUPERADMIN, os
mesmos papéis que podem abrir o link).

*(f) Gerenciador.* Card com vídeo em `aspect-[9/16]` (era `aspect-video`, que espremia todo vídeo
vertical), estado do processamento com botão de tentar de novo, peso e duração, selo de recados, e o
diálogo de cadastro da moldura e da abertura.

**Regra de negócio.** Entrega em fila ou que falhou **não existe para o mundo lá fora**: sai do
`deliveries` público e a rota de mídia devolve o mesmo 404 genérico de sempre. Recado enviado a
código inexistente ou tag desativada responde `201` e **não grava nada** — a leitura já é
indistinguível por contrato desde a 255 (SC-006), e uma escrita que respondesse diferente viraria
oráculo de quais códigos existem.

**Correções que entraram de carona.** (1) Substituir um vídeo enquanto o anterior estava na fila
apagava o arquivo e a linha que o worker tinha na mão — agora é recusado com `400` e motivo à vista.
(2) `delivery_mime_type` produzia `video/m4v`, MIME que não existe, e com `nosniff` global o
navegador não tinha como se salvar; o tipo passa a ser gravado na conversão. (3) Não havia
`errorhandler(429)`: o `flask-limiter` devolvia HTML cru e as **treze** rotas públicas com limite de
taxa mostravam "Ocorreu um erro inesperado". (4) O upload da tag não casava `MEDIA_PATTERNS` no
`frontend/server.js` e herdava o prazo de 180 s do proxy — o irmão da Loja Virtual escapava por
acaso, porque a URL dele termina em `/video`.

**Pegadinhas.** (1) O `ffmpeg` do contêiner **não está declarado no `render.yaml`** — vem da imagem
base do runtime Python (dívida 34 do `docs/05`); o código checa `ffmpeg_disponivel()` e degrada
entregando o vídeo como veio. (2) O ffmpeg desta máquina é LGPL e **não tem `libx264`**, só
`libopenh264` — `encoder_disponivel()` escolhe em vez de fixar. (3) `shutil.which("nice")` acha o
`nice.EXE` do Git para Windows, que **embaralha os argumentos** e faz o ffmpeg responder "Filter not
found"; o teste é `os.name == "posix"`. (4) Arquivo temporário com extensão `.parcial` faz o ffmpeg
não deduzir o contêiner — `-f mp4` é obrigatório. (5) O `manto_local` desta máquina tem **1 tag e
nenhuma entrega** contra 35 tags e 10 vídeos da produção: o verify cria as próprias fixtures.
(6) O temporário do upload dos arquivos de sistema usa sufixo `.entrada`, e não `.parcial`, porque
`.parcial` é o temporário do próprio conversor: com o mesmo nome, o ffmpeg lia e escrevia no mesmo
arquivo e a rota respondia 500. **Só apareceu ao abrir a tela** — virou o cenário 14 do verify.
(7) No Windows, apagar um arquivo que o `send_file` acabou de servir dá `WinError 32` (o Linux da
produção desliga o arquivo aberto sem reclamar); o código só loga e segue, e o ponteiro no banco é
zerado de qualquer forma. (8) **O flask-limiter só lê `RATELIMIT_ENABLED` no `init_app`**: mexer em
`app.config` depois disso não desliga nada. O verify vinha passando por pouco com o limitador ligado
sem ninguém saber, e estourou o limite de login (10/minuto) quando ganhou três cenários a mais —
falhando por motivo que não tinha nada a ver com a feature. Desliga-se pelo objeto
(`limiter.enabled = False`), e o cenário que testa o 429 chama `limiter.reset()` no fim.

**Verificação.** `specs/297-nfc-moldura-e-menu/verify_297.py` (18/18 no `manto_local`): conversão de
4K para 1080 com o peso caindo pela metade ou mais, `206` + `video/mp4` na rota pública, moldura
mudando a borda **sem** invadir o miolo (comparação de pixels entre entregue e mestre), envio sem
moldura, payload do menu completo, recado gravado com tag e cliente por **conexão separada** mais a
notificação do sino, recado vazio e gigante recusados, leitura de recados exigindo papel
(401/403/200), listagem do ERP com estado e peso, os três payloads públicos indistinguíveis, entrega
em processamento invisível para a cliente, segundo envio na fila recusado, vídeo deitado recebendo
moldura sem deformar, e limpeza. As requisições HTTP rodam **fora** de `app.app_context()` — dentro
dele o `g` sobrevive entre requisições e o teste de "sem sessão" respondia 200.

**Incidente no mesmo dia, e o que ele ensinou (09/09, ~20h35).** O primeiro reprocessamento dos
dez vídeos foi disparado às 17h50 e o contêiner do Render **reiniciou sozinho** quase três horas
depois, com 1 vídeo convertido e o segundo pela metade. Sem deploy novo e sem sinal de falta de
memória (`oom_kill 0`, pico de 1,18 GB dos 2 GB). Duas falhas de projeto explicam:

1. **"Um vídeo por vez" valia só dentro de cada processo.** O claim garantia um dono por LINHA, mas
   nada impedia o comando `flask nfc-reprocessar` de converter um vídeo enquanto um worker do
   gunicorn convertia outro — duas conversões simultâneas numa CPU única, com os três workers do
   ERP disputando o mesmo processador. A trava agora é do banco, numa instrução só: o claim ganhou
   `AND NOT EXISTS (… WHERE processing_status = 'processando')`, e o invariante "no máximo uma
   conversão na plataforma inteira" virou o cenário 18 do verify.
2. **A moldura era aplicada relendo o 4K.** `processar_entrega` convertia origem→mestre e depois
   origem→entregue, decodificando o arquivo de 4K duas vezes. Passa a aplicar a moldura sobre o
   MESTRE 1080p: quatro vezes menos pixels na segunda passagem, ao custo de uma geração extra de
   compressão só na borda emoldurada.

A produção nunca ficou fora: o contêiner voltou sozinho e a sonda respondeu 200 em 0,45 s. O que se
perdeu foi o trabalho, não dado — cada entrega é independente e o arquivo antigo só é apagado depois
que o novo existe.

**Os dez vídeos, convertidos (09/09, 21h a 22h).** Depois da correção acima, a fila drenou em
**42,8 minutos** — contra quase três horas para um vídeo e meio na primeira tentativa. Resultado:

| Medida | Antes | Depois |
|---|---|---|
| Soma dos arquivos entregues | 935,3 MB | **143,4 MB** |
| Maior arquivo | 146,7 MB | 22,1 MB |
| Menor arquivo | 42,0 MB | 6,5 MB |
| Resolução | 1080x1920 e 2160x3840 | 1080x1920 nos dez |
| Com moldura gravada | 0 | **10 de 10** |
| Pasta `nfc_media` inteira | 935 MB | 302 MB (entregues + mestres + sistema) |

O SC-007 pedia queda de pelo menos 70%, para menos de 300 MB. Chegou a **68%** e 302 MB — dois
pontos e dois megabytes aquém, porque agora se guarda um mestre por vídeo. Fica registrado como
número real, não arredondado.

**Pegadinha do reinício.** Cada reinício de contêiner no meio de uma conversão deixa dois órfãos no
disco: o `.parcial` do arquivo que estava sendo escrito e o MESTRE do par que nunca se completou (o
reprocessamento seguinte cria um par novo). Foram 62 MB em dois reinícios. A limpeza é segura e tem
regra simples — arquivo que nenhuma linha de `nfc_tag_deliveries` referencia é órfão. Varrer isso no
start ficou como dívida em `docs/05`.

**Pendência do dono.** Nenhuma para os vídeos. O que falta é percorrer as cenas da página pública
num navegador que anime (T045 do `tasks.md`).

---

### 296 — Revisão do harness: Render como presente, esteira em dois níveis, harness versionado            (2026-09-08 · harness · sem migration)

**Contexto.** A produção migrou para o Render em 28/08 (264), mas o harness — o que cada sessão do
Claude Code lê antes de agir — parou em 30/07: `CLAUDE.md` não dizia que push na `main` é deploy nem
mandava ler `docs/00`; a constituição (2.2.0) dizia Railway na Stack, prometia 8 comandos com sintaxe
`/speckit.X` que não existe (as skills instaladas são `/speckit-X`) e tinha perdido a regra de RBAC;
`DEVELOPMENT.md` mandava para a branch `dev` (morta desde 23/04, 887 commits atrás da `main`) e
ensinava `flask db migrate`; `.specify/scripts/bash/` (o que todas as skills chamam) estava untracked
e `.claude/` inteiro gitignored; `feature.json` apontava para a 256; `railway.json`/`nixpacks.toml`
seguiam na raiz e `scripts/validar_startcommand.py` validava eles, não o `render.yaml`. As regras
operacionais que evitam incidente (push = deploy, `/health` público mente, `startCommand` sozinho,
ensaio de migração destrutiva, `FLASK_ENV`/`MANTO_SEM_THREADS`, espelho com credenciais reais) viviam
só na memória do agente. Uma auditoria multi-agente (4 auditores → verificação em 2 lentes → crítico →
arquiteto) confirmou 148 achados e refutou 5. Última esteira completa do Spec Kit antes disto: 255.

**O que mudou.** Constituição **3.0.0** (Sync Impact Report no topo; Princípio VI em dois níveis —
FEATURE com os 8 comandos com hífen, CORREÇÃO com spec curta + verify + `docs/03` — e Regra Zero de
numeração em `specs/`; VIII = `verify_NNN.py` em `specs/NNN-nome/` com os cinco modos de passar verde
sem testar; XIII RBAC e XIV configuração/efeito externo novos; seção Operação e Deploy; Portões
reescritos; Governança com emenda, versionamento e conformidade). `CLAUDE.md` reescrito (regras de
trabalho + ponteiros para `docs/00`, ≈160 linhas). `DEVELOPMENT.md` reescrito para o Render e para a
esteira real (branches, dois níveis, `manto_local` com as duas variáveis, tabela local × Render,
migrations à mão + ensaio destrutivo, esqueleto do verify, publicar, operar). Spec Kit: `scripts/bash/`
versionado, `scripts/powershell/` removido, hooks de auto-commit desligados (`extensions.yml`),
templates adaptados no lugar, `feature.json` → 296, `constitution OLD.md` → `docs/archive/`.
`.claude/` versionado (só `settings.local.json` fica fora): 7 symlinks mortos e 4 skills genéricas
fora; skills `manto-verify`, `manto-deploy`, `manto-conferir-tela` criadas; `settings.json` podado
(122 → 47 allow) com `deny` para `flask db migrate`, `git add -A`, `git add .`, `git push --force`;
`launch.json` sobe o backend com `MANTO_SEM_THREADS=1`/`FLASK_ENV=development`. Deploy:
`validar_startcommand.py` lê o bloco `manto-backend` do `render.yaml` (sem PyYAML) e exige o
`healthCheckPath`; os 4 arquivos do Railway apagados; `render.yaml` com cabeçalho de fonte única, as
lições do `nixpacks.toml` acima do `startCommand` e o aviso do frontend sem healthcheck. Docs:
`docs/00` (§2 hospedagem/deploy, §6 itens 15/17 e cinco armadilhas novas 18-22, §9, §10 mapa completo),
`docs/01` §5 reescrita (§5.3 vira a casa única de operação no Render), `docs/05` §10 resolvida e
pendências operacionais novas, `CONTINGENCIA_RENDER.md` vira registro histórico, `.env.example`
refeito, `docs/changelog.html` → `docs/archive/`.

**Decisões do dono (08/09).** Esteira em dois níveis; versionar `.claude/` parcialmente; apagar os
arquivos do Railway e a branch `dev` (tag `arquivo/dev-2026-04-23` antes, depois do push); `deny` no
`settings.json`.

**Correções por referência (append-only).** (a) 264: o appeal foi negado no mesmo dia — a perda dos
arquivos do volume é definitiva, não "até o appeal responder". (b) 265, pegadinha (1): o número da
feature nasce em `specs/` (alocador do Spec Kit: `max(specs/, branches, refs remotos) + 1`), não no
`docs/03` — este documento registra, não reserva; hotfix herda o número com sufixo. (c) O backup
noturno local já aponta para o Postgres do Render desde 28/08 (nome `.railway-db-url` herdado).

**Pegadinhas.** (1) `.specify/templates/overrides/` não é honrado por todas as skills
(`speckit-checklist` lê o caminho direto) — templates se editam no lugar, marcados "ADAPTADO PARA A
MANTO". (2) A branch do Nível 1 é criada pelo hook `before_specify`
(`.specify/extensions/git/scripts/bash/create-new-feature.sh`), não pelo script homônimo em
`.specify/scripts/bash/`, que é órfão. (3) `/speckit-constitution` trata o arquivo como template e
sobrescreve — a 3.0.0 foi escrita à mão no formato que a skill exige (Sync Impact Report, headings
`#/##/###`, Governança completa). (4) `python script.py` não lê o `.env` (só `run.py` chama
`load_dotenv`): `FLASK_ENV`/`MANTO_SEM_THREADS` sempre explícitos. (5) `.gitignore` e `render.yaml`
mudam na mesma rodada — citação por entrada/chave, não por linha. (6) Script combinado grande no Bash
tool pode não executar por erro de parse; arquivo grande vai pelo Write tool.

**Verificação.** `check-prerequisites.sh --json --paths-only` na 296 (exit 0); o alocador em dry-run
devolve 297; `validar_startcommand.py` verde lendo o `render.yaml`; `grep -rin railway` nos arquivos
revisados só em frases históricas; `git ls-files .claude/skills .specify/scripts/bash
.specify/templates` completo; `git ls-files | grep -i "settings.local\|db-url"` vazio; typecheck e
`ruff` intocados (só comentários em `app/config.py`). Pós-push: sonda
`/api/formularios/comum/schema` com JSON.

---

### 295 — O cookie órfão que trancava o usuário para fora            (2026-09-08 · feature · sem migration)

**Motivação.** O dono logou no `app.` pelo Firefox do Mac e caiu no estado da 294 no ERP: login
passa, a casca desenha, e **toda** tela de dado responde `Não foi possível carregar…`. Hard refresh
(`Cmd+Shift+R`) devolvia a tela de login e o ciclo recomeçava. Rodadas anteriores de investigação
não acharam nada — corretamente, porque não havia nada errado no servidor.

**O que o servidor mostrava.** Backend vivo (`/api/auth/me` sem sessão → 401 JSON com o envelope
certo), os três endpoints das telas que falhavam existindo e respondendo 401 (`/api/agenda`,
`/api/gastos`, `/api/talents` — nenhum 404 de rota morta), proxy do Node funcionando, e todo teste
em cliente limpo passando. Esse último fato é o que fecha o caso: **se o servidor mandasse um
cookie inválido, quebraria para todo mundo.** O que atrapalhava já estava no navegador.

**A causa.** O inspetor do Firefox mostrou **dois** cookies `session` para o mesmo site:

| Nome | Domain | Origem |
|---|---|---|
| `session` | `.mantoproducoes.com.br` | feature 144, época do `beta.*` |
| `session` | `app.mantoproducoes.com.br` | o login de hoje (host-only) |

A 144 ligou `SESSION_COOKIE_DOMAIN` para o `beta.*` compartilhar sessão com o `app.*`. O beta saiu
do ar e a variável foi desligada — mas **desligar não recolhe o cookie que ela já criou**. O
navegador manda os dois na mesma requisição e o Werkzeug entrega só o primeiro; com o mesmo `Path`
o primeiro é o mais **antigo** (RFC 6265 §5.4), que é o órfão. Medido:

```
parse_cookie('session=ORFAO; session=BOM').getlist('session') -> ['ORFAO', 'BOM']
parse_cookie('session=ORFAO; session=BOM').get('session')     -> 'ORFAO'   # é este que o Flask lê
```

Daí: o login grava o cookie bom, a requisição seguinte é lida pelo órfão, sessão vazia, 401. **Para
sempre** — nenhum login futuro corrige, porque o servidor não escreve mais naquele domínio e
portanto não tem como sobrescrevê-lo. A única saída era apagar cookie pelo inspetor do navegador,
o que nenhum artista do portal vai fazer. E o portal usa o **mesmo** cookie `session` no mesmo
host: o print do Eduardo Assis que originou a 294 ("em certos navegadores, até com funcionário")
tem toda a cara de ser este mesmo defeito, com o servidor sendo exonerado — corretamente — três
vezes.

**O conserto.** `after_request` que recolhe o órfão (`app/__init__.py`), disparando em dois
momentos:

- **em todo login** (`marca_para_recolher_cookie_orfao`, em `app/session_cookies.py`, chamada pelos
  três pontos que abrem sessão: `api/auth.py`, `api/portal_auth.py` e o Jinja `auth/routes.py`).
  Ali o servidor está reescrevendo a sessão, então qualquer cookie de mesmo nome em outro domínio é
  obsoleto por definição — e é o único momento em que dá para afirmar isso com **um** cookie só no
  pote. Sem esta metade o recolhimento ainda funciona, mas só na requisição seguinte: a pessoa
  loga, a primeira consulta é lida pelo órfão, toma 401, e com o `aoPerderSessao` agora ligado o
  ERP a manda **de volta para a tela de login**. Cura, cobrando um segundo login de quem já estava
  perdido;
- **fora do login**, quando chegam **dois ou mais `session`** E **ninguém se autenticou** na
  requisição (`current_user` **ou** `session["talent_id"]`, porque o portal não usa Flask-Login).
  As duas condições existem para não causar dano: com um cookie só não há como saber que ele é
  órfão — recolher apagaria a sessão legítima de quem está com cookie vencido —, e uma sessão que
  está funcionando nunca pode ser tocada.

O carimbo repete nome, domínio e path do original (senão o navegador cria um cookie novo em vez de
apagar o velho) e viaja também na **própria resposta 401**: o navegador se cura antes de a pessoa
conseguir logar. `Config.SESSION_COOKIE_DOMINIOS_OBSOLETOS` já traz `.mantoproducoes.com.br` no
padrão — depender de env nova no painel do Render é exatamente como `AUDIT_AGENT_TOKEN` e
`MARKETING_AGENT_TOKEN` ficaram sem preencher.

O ERP passou a wirar `aoPerderSessao` (`apps/internal/src/main.tsx`), que existia desde a 294 mas
só o portal usava — por isso o ERP mostrava "não foi possível carregar" em vez de mandar ao login.

**Pegadinhas encontradas ao verificar** (as duas fizeram o teste passar sem testar nada):

1. `app.test_client()` **reescreve `HTTP_COOKIE` a partir do próprio cookie jar**: com o jar vazio
   ele apaga o cabeçalho que você montou; com o jar cheio, deduplica por nome. Nos dois casos o
   cenário desta feature deixa de existir. Precisa de `test_client(use_cookies=False)`.
2. Segurar um `app.app_context()` por fora das requisições faz o `g` **sobreviver de uma para a
   outra** — e o Flask-Login guarda o usuário no `g`. O login da preparação vazava para todos os
   cenários e `/api/auth/me` respondia 200 até para o cookie órfão sozinho.

**Regra que fica.** Trocar o domínio do cookie de sessão é mudança de **duas** partes: muda-se
`SESSION_COOKIE_DOMAIN` **e** inscreve-se o domínio antigo em `SESSION_COOKIE_DOMINIOS_OBSOLETOS`.
Sem a segunda metade, todo navegador que logou no regime anterior fica trancado para fora sem
mensagem que ajude.

**Verificação.** `specs/295-cookie-de-sessao-orfao/verify_295.py` — 9/9 contra o `manto_local`,
incluindo o defeito reproduzido (órfão na frente → 401), a cura na própria 401, a cura já na
resposta do login (sem cobrar login extra e sem atropelar a gravação do cookie novo), a sessão que
funciona permanecendo intocada, o domínio ativo jamais recolhido, e o caminho completo de quem está
preso (órfão sozinho → login → cura na requisição seguinte).

---

### 294 — O portal que não sabia dizer o que deu errado            (2026-09-04 · feature · sem migration)

**Motivação.** Um artista (Eduardo Assis, talento 112) mandou print do portal com o cabeçalho
logado e, no lugar da agenda, `Não foi possível carregar sua agenda.` O dono lembrou que "há algum
tempo" isso acontece "em certos navegadores, até com funcionário" — e nunca fechou.

Investiguei o servidor até o fim e **exonerei**: `get_agenda` devolve os dados dele no ORM; o
gunicorn que está no ar responde **200 em 34 ms** com a sessão real dele; e o caminho público
inteiro (Cloudflare → Node → gunicorn), com user-agent de Android, responde **200 em 175 ms**.
Também descartei `/api/*` caindo no fallback da SPA (devolve 401 JSON), Cloudflare cacheando a API
(`DYNAMIC`, `vary: Cookie`), bundles diferentes entre `portal.` e `app.` (é o mesmo arquivo) e
config de sessão (permanente, 31 dias, Secure/HttpOnly/Lax).

**O defeito era não haver diagnóstico.** Duas coisas, juntas, garantiam que nenhum relato chegasse
com o dado que o resolveria:

```ts
catch { return null; }   // useCurrentTalent: 401, 500 e celular sem rede viravam a MESMA coisa
```

e a tela imprimindo uma frase só para qualquer falha. Com isso, "sua sessão caiu" era
indistinguível de "o servidor caiu" — e o `staleTime` de 30 s permitia o estado do print: cabeçalho
desenhado do cache, conteúdo em erro. O artista não tinha o que fazer, e quem recebia o relato não
tinha o que investigar.

**O que muda.**
- `createQueryClient(opcoes)` ganha `aoPerderSessao`, chamado por um `QueryCache.onError` quando
  **qualquer** consulta toma 401. No portal ele zera o talento em cache, e o `RequireTalentAuth`
  leva a pessoa ao login **guardando o destino** (o `?destino=` da 293) — ela volta para onde
  estava depois de entrar. O beco sem saída deixa de existir.
- `useCurrentTalent` só transforma **401** em `null`. Erro de rede ou de servidor **propaga**.
- `RequireTalentAuth` passa a tratar `isError` antes de `!talent`: uma queda de sinal **não é**
  logout. Antes, o `catch` engolia a falha e a pessoa era expulsa para o login sem entender por
  quê — o relato "o portal me desloga sozinho" nasce daí.
- `ErroDeCarregamento` (novo): diz se foi falta de conexão ou erro do servidor, oferece **Tentar de
  novo**, e mostra o **código do erro** — é o que transforma "o portal não abre" num relato
  investigável. Usado na agenda, nos convites e no histórico.

**Verificado em tela**, os três caminhos: 401 na agenda leva a `/login?destino=%2Fagenda`; com o
Flask derrubado a pessoa **continua logada** e lê "erro 500" com botão; e o botão recupera a tela
sem recarregar.

**O que este conserto NÃO faz.** Não descobre por que a sessão do Eduardo caiu — isso acontece no
aparelho dele e o servidor não tem como ver. O que muda é que, da próxima vez, ou o portal se
recupera sozinho (401 → login → destino), ou o relato chega com um número.

---

### 292 e 293 — A foto que sumiu: iniciais no lugar do quadrado quebrado, e o pedido de reenvio            (2026-09-03 · features · sem migration)

**Motivação.** "Algumas pessoas não estão aparecendo a miniatura, na produção do evento e no
combobox de criação." Medido em produção (SSH no Render + Postgres): a migração de 28/08 trouxe o
dump do banco e **não trouxe o volume de uploads**. A recuperação re-baixou do Drive tudo que era
`google_form`; quem se cadastrou pelo formulário público (`public_form`) não tinha cópia em lugar
nenhum. Sobraram **40 talentos sem foto de rosto**, 38 sem foto de corpo, 48 sem documento/CNH,
**64 fichas de figurino**, 66 fotos do catálogo (9 delas capa de item ativo) e 237 personagens —
estes últimos todos em item inativo. **Nenhum campo ficou NULL**: a linha continua apontando para
`/uploads/…`, o Flask responde 404 e o `AvatarThumb` — que só mostra iniciais quando o campo é
`null` — pintava um `<img>` quebrado.

> Correção de premissa que o dono trouxe: não era "quem veio da planilha antiga". É o contrário —
> quem veio da planilha foi recuperado do Drive.

**292 — o conserto visual e o pipeline.**
- **`<Foto>`** (`@manto/ui`): `<img>` com fallback. **O `onError` do React sozinho não resolve, e
  isso foi medido na tela**: `error` de imagem não borbulha e o React o escuta na raiz; quando o
  404 vem do cache do navegador ele dispara enquanto o elemento ainda está sendo criado, sem
  caminho até a raiz. A decisão ficou num efeito, com ouvinte no próprio elemento e checagem de
  `complete`/`naturalWidth`. `AvatarThumb` passa a usar `<Foto>`, o que cobre de graça a produção
  do evento, o Combobox inteiro (talento e figurino) e a grade do Banco.
- **Variante por largura para `figurino_photos`** (a 270 só cobria catálogo e talento): as famílias
  viraram uma tabela única em `og_ops` (`PREFIXOS_COM_VARIANTE`/`SUBPASTAS_COM_VARIANTE`), com a
  regex irmã em `client.ts` e um cenário de verify que **lê o TS e compara com o Python** — a
  concordância entre os dois lados deixou de ser promessa em comentário. Cache em
  `figurino_variantes`, não na `figurino_thumbs` legada do Drive (que é candidata a `rm -rf`).
- **Cache longo** também em `figurino_photos` e na rota `/portal/photo`, que não tinha nenhum e
  revalidava toda foto a cada visita no celular.
- **Rotação de figurino grava caminho novo** e invalida as variantes: com `immutable` de um ano,
  regravar por cima serviria a orientação antiga para sempre. De quebra sai a recompressão em
  `quality=92, subsampling=0`, que fazia o arquivo **crescer** a cada giro.
- **`app/imaging.py`**: um decodificador só, com `pillow-heif`. O `.heic` do iPhone era aceito na
  allowlist, gravado **cru** e invisível no navegador; agora vira JPEG, e o que não converte é
  **recusado** em vez de virar arquivo que ninguém vê. `COMPRESS_EXTS` passa a ser derivado da
  allowlist, e as três listas próprias (cadastro, talento, figurino) derivam dela — era essa
  divergência que fazia o servidor recusar o formato que ele já sabia converter.
- **Os 9 caminhos que gravavam o original cru** passam por `save_file`: observação de evento,
  contrato, pagamento, NF, reembolso, comprovante de gasto, adiantamento de salário, material de
  ensaio e avatar de usuário. Teto por arquivo onde não havia (gasto 10 MB, avatar 5 MB) e nome
  único onde dois homônimos se sobrescreviam em silêncio.
- **`MANTO_SEM_THREADS=1`** desliga as threads de fundo: sem isso, todo `flask <comando>` no Shell
  do Render sobe uma importação de planilha que **escreve no banco** e um backup para o Drive.
- **Comandos**: `flask midia-orfa` (inventário que diz, por arquivo, **por que** a foto não
  aparece: sumiu / não é imagem / formato ilegível / URL externa / vazio), `flask fix-heic`
  (converte o que já está em disco num formato invisível — inclusive um PDF renomeado de `.jpg` e
  27 figurinos que são PNG com nome `.jpg`), e `warm-thumbnails` com `--familia`/`--largura`,
  aquecendo talento a **128** (a largura que faltava, e o motivo de `talent_thumbs/128` estar
  vazia) e figurino.

**293 — o pedido de reenvio.** As mesmas 40 pessoas já receberam um e-mail em 28/08 e **nenhuma
respondeu**. Três razões, todas endereçadas: o texto pedia "atualização cadastral" (parecia cobrança
de rotina, e não conserto de um problema nosso); não havia botão; e o link de senha valia **1 hora**
num disparo em lote. Agora: `send_foto_pendente_email` assume a causa, diz **o que falta daquela
pessoa**, tem um botão só, e o link leva direto a `/fotos-documentos` com
`emitir_token_de_reset(ttl=CAMPANHA_RESET_TTL)` de 7 dias. O portal ganhou **deep link**
(`?destino=`, validado pela mesma regra do `_safe_next`) — sem ele o botão caía na agenda e a
pessoa não achava onde subir a foto. `flask campanha-fotos` é **dry-run por padrão**, dedupa pelo
`AuditLog` (zero migration, sobrevive a redeploy — o controle anterior era um `.txt` numa máquina
só), pula quem tem devolução permanente **em aberto** e entrega essas pessoas numa lista de
WhatsApp com o `wa.me` pronto, usa **uma conexão SMTP** para o lote e aceita `--limite` para uma
primeira onda pequena.

**Pegadinhas pagas.** A tela "Fotos e Documentos" do portal mostrava um `<img>` quebrado rotulado
"foto de rosto atual" — o artista abria o destino do e-mail e concluía que já tinha foto; agora lê
"Você ainda não tem foto de rosto". `save_receipt` devolve `expenses/<arq>` **sem** `/uploads/`,
que é a string exata comparada por `_can_read_expense_receipt`: mudar isso tornaria todo
comprovante ilegível para quem não é FINANCEIRO. Quatro sites montavam a URL do arquivo à mão
(`advance.proof`, `inv.file`, `profile_photo`) — com a conversão de extensão, uma URL remontada
passa a apontar para arquivo inexistente.

**Numeração.** 275–291 estão reservados pelo plano das ondas do funil
(`specs/266-costuras-funil/ondas-2-4-plano.md`), então estas features tomaram 292 e 293.

**Verificação.** `verify_292.py` 13/13 e `verify_293.py` 7/7 contra o `manto_local`;
`check_img_sem_fallback.py` como guarda de regressão para o próximo `<img>` cru;
`npx tsc --noEmit` limpo nos três apps; `ruff` no baseline. Em tela: a produção do evento mostra as
iniciais no lugar do quadrado quebrado, a grade de figurino baixa **32 KB** no lugar de 446 KB por
card, e o percurso do portal fecha ponta a ponta — link do e-mail → senha → `/fotos-documentos` →
upload de 1800×2400 gravado como 900×1200 com 11 KB.

**Fora de escopo (decisão do dono).** Vitrine pública, personagens do catálogo, acervo 3D e
portfólio do talento — embora **9 capas de item ativo** estejam quebradas hoje. Os arquivos
perdidos não voltam: não há de onde. As 64 fichas de figurino não têm `drive_url` e só voltam por
foto nova.

---

### 274 — O casting devolve o acesso ao portal para o artista            (2026-09-03 · feature · sem migration)

**Motivação.** "Brenda de Lima Lopes e Tais Rangel não conseguem logar." As duas contas estavam
boas: ativas, com senha, termos aceitos, e o login as encontra por CPF e por e-mail. O que travava
era a recuperação, por dois motivos diferentes. A **Tais** pediu redefinição em 01/09 às 13h55 e o
token continua lá, sem uso — ela recebeu o e-mail no auge do defeito da 269b, com o botão apontando
para `http://localhost:5000`. A **Brenda** nunca chegou a ter token: `request_password_reset` só
emite quando o e-mail digitado bate **exatamente** com `email_contact` e, quando não bate, não faz
nada e não avisa (de propósito, contra enumeração de conta); o e-mail dela é
`brendalloopes@gmail.com`, com dois L e dois O. E não havia saída pelo lado de dentro: "Primeiro
Acesso" recusa quem já tem senha, e não existia endpoint nem botão para o casting. Outras oito
pessoas estão na mesma fila (token pendente entre 18/08 e 02/09).

**O que muda.** Seção **"Acesso ao portal"** na ficha do talento, para CASTING/SUPERADMIN (mesma
régua de quem edita o cadastro): mostra se o artista já definiu senha, o e-mail do login e se há
link em aberto, e traz o botão **"Enviar link de redefinição"** com confirmação. Serve para quem
tem senha e para quem nunca teve — desde a 259 o mesmo link define a primeira. A mensagem de
sucesso repete o endereço de destino, porque é lendo em voz alta que se acha o erro de digitação.
Backend: `POST /api/talents/<id>/reset-senha` (`talents_write.py`),
`portal_account_ops.enviar_reset_pelo_staff`, bloco `portal` no `GET /api/talents/<id>`, e
`emitir_token_de_reset` como fonte única do token nos dois fluxos.

**Decisões.** E-mail volta **inteiro**, não mascarado (a máscara do fluxo público existe contra
enumeração; aqui esconderia justamente o defeito que se quer achar). Erro **é** devolvido (400 sem
e-mail no cadastro) ao contrário do fluxo público. Segundo envio invalida o link anterior. O staff
nunca vê nem define senha de artista. Fica no `AuditLog` — é ação em nome de outra pessoa.

**Pegadinha paga na tela.** A validade saía como `datetime.utcnow()` cru: a tela dizia "vale até
00:01" para um link que expira às 21:01. O token continua vivendo em UTC (é a comparação que decide
validade); só a exibição converte para São Paulo, em `expiracao_para_exibir`. Mesma armadilha de
fuso que a agenda já tinha pago.

**Numeração.** O plano das ondas reservava 274 para "cliente do orçamento como FK"; aquele item e
os seguintes andam um número. O próprio plano avisa que a numeração dele é provisória.

**Verificação.** `verify_274.py` 8/8 contra `manto_local` com o SMTP dublado: envio com token e
auditoria, talento sem senha, talento sem e-mail (400, sem token, sem envio), FINANCEIRO 403,
inexistente 404, o link redefinindo a senha de verdade, segundo envio invalidando o primeiro, bloco
`portal` só para quem gere talento, e a validade dentro de 1 hora em horário de São Paulo.
`npm run typecheck` limpo; `ruff` no baseline. Em tela, na ficha da Brenda no espelho.

**Descartado.** Reenvio em lote para as oito pendências (decisão do dono); trocar o e-mail do
talento por esta seção (o cadastro já edita); qualquer forma de o staff ver ou definir a senha.

---

### 269c — As vedações que faltaram na 269b            (2026-09-03 · hotfix · sem migration)

**De onde veio.** Varredura adversarial de tudo que a Manto manda para fora, rodada logo depois
da 269b: 4 frentes (e-mail, outros canais, config, frontend), 55 achados, 110 conferências. A
maioria era o próprio defeito da 269b, já em produção. Três eram buracos **na trava que a 269b
acabara de subir**, e é o que esta entrada fecha.

**Correções.** (1) A trava de corpo tinha uma lista de hosts mais curta que a da config:
`http://192.168.0.14:5000`, `http://10.1.2.3/` e `https://maquina.local/` passavam. Agora
`config.host_e_local()` é fonte única dos dois lados, e a busca lê qualquer URL absoluta.
(2) `send_quote_email` — o e-mail do orçamento para a **cliente** — monta a própria `Message`
por causa do PDF e era o único caminho para fora sem vedação; a checagem virou
`_bloqueia_link_local()`, chamada nos dois lugares. (3) O alerta de ensaio é interno e mandava o
staff para o Portal do Artista (herança de copiar o e-mail do convite); agora abre o evento em
`PUBLIC_BASE_URL/events/<id>`. (4) O comunicado do portal escrevia o endereço à mão ao lado de um
`href` vindo da config — no dia do defeito, o texto dizia uma coisa e o link levava para outra.

**A documentação que ensinava o erro.** `docs/CONTINGENCIA_RENDER.md`, passo 4, mandava
"preencher os envVars `sync:false` com os valores do `.env` local" — foi assim que
`PORTAL_URL=http://localhost:5000` entrou no painel do Render. O passo agora diz quais variáveis
nunca vêm do `.env`. O `DEVELOPMENT.md` deixou de ensinar o valor local para produção (e de
falar em Railway).

**Verificação.** `verify_269b.py` 9/9 (mesmo arquivo, cenários 7-9): faixa privada, IPv6 e
`.local` barrados enquanto host público parecido (`10minutemail.com`, `172.15.0.1`) passa;
orçamento com PDF barrado com link local e enviado sem ele; alerta de ensaio apontando para a
plataforma. `ruff` limpo.

**Backlog que a varredura deixou** (em `specs/269c-vedacoes-restantes/spec.md`): a URL gravada na
**tag NFC física** e mais dois links copiados da tela ainda saem de `window.location.origin`;
`GOOGLE_OAUTH_REDIRECT_URI` sem validação e o `redirect_uri` do OAuth vindo de header;
`BACKEND_URL` do Node caindo em silêncio para localhost e `og:url` montado do `x-forwarded-host`;
envs numéricas sem guarda; `validar_startcommand.py` ainda validando o `railway.json`.

---

### 269b — O convite que mandava o artista para o localhost            (2026-09-03 · hotfix · sem migration)

**Sintoma.** O dono recebeu um convite de evento e o botão "Acessar portal e confirmar" apontava
para `http://localhost:5000`. Nas palavras dele: "precisamos resolver isso em definitivo, para que
as pessoas não recebam o link localhost".

**Causa.** A variável de ambiente **`PORTAL_URL` estava setada com `http://localhost:5000` na
produção** (lido por SSH no serviço `srv-da8o06on74is73ehf4q0`; o `.env` não vai para o deploy, o
valor mora no painel do Render, provavelmente copiado do `.env.example`, que trazia exatamente essa
linha). A 269 tinha dado default real à variável e consertado o lado das mensagens copiadas por
humano, mas registrou explicitamente que os e-mails do **servidor** continuariam lendo a env
"porque um ambiente de teste precisa apontar para si" — e default só protege quem não define a
variável. Quem definiu errado ficou sem rede.

**Alcance.** Tudo que carrega o endereço do portal: convite, lembrete de confirmação (231), aviso
de remoção, aviso de mudança do evento, anúncio do portal, boas-vindas e **redefinição de senha**.
Convite e lembrete o artista contorna (a mensagem de WhatsApp da 269 leva o endereço certo, e muita
gente tem o portal salvo) — a produção mostra 176 de 194 convites aceitos em agosto e 186 de 196 em
julho. A redefinição de senha **não tem contorno**: o link é o único caminho, e ele estava morto.

**Correção, em duas camadas.**
1. `app/config.py::_url_para_fora` — `PORTAL_URL` e `PUBLIC_BASE_URL` só aceitam endereço
   alcançável de fora (esquema http/https e host que não seja `localhost`, `127.x`, `0.0.0.0`,
   `::1`, faixas privadas `10/192.168/172.16-31`, `host.docker.internal` ou `.local`). Valor
   recusado cai na constante pública e deixa aviso em `AVISOS_DE_URL`, que o `create_app` grita no
   log do deploy — config errada e invisível foi a origem disto. A permissão para apontar para si
   usa o **mesmo sinal que já decide se o processo fala com pessoas reais** (`_suppress_mail`):
   ambiente local continua livre, quem envia de verdade só monta link público. A necessidade
   registrada pela 269 fica de pé sem a produção depender da variável.
2. `email_service._send` — nenhum e-mail sai com link local no corpo, venha de onde vier
   (`url_for(_external=True)`, host do request, string colada à mão). Só passa com
   `MAIL_ALLOW_LOCAL_SEND=true`, que é o pedido explícito de quem testa contra si e é o próprio
   destinatário.

Também: `PORTAL_URL` saiu do `render.yaml` (não ter a variável é melhor que tê-la certa), o
`.env.example` deixou de sugerir o valor local, e `api_notificar_pagamento` perdeu o fallback para
`request.url_root` — que, atrás do proxy reverso, já era o endereço errado.

**Verificação.** `verify_269b.py` 6/6 contra `manto_local` com o SMTP dublado: config em processo
que envia (ignora local, 2 avisos) × processo local (mantém, sem aviso) × envio local explícito
(volta ao público); 23 endereços aceitos/recusados um a um; `_send` recusando três formas de link
local sem tocar no SMTP; convite de papel real do espelho com link público e, com `PORTAL_URL`
forçada para localhost, barrado; reset de senha público. `ruff` no baseline.

**Pendência do dono (painel do Render, não é código).** Apagar a variável `PORTAL_URL` do serviço
`manto-backend`. Depois do deploy o valor já é ignorado, mas enquanto existir o log de cada boot vai
gritar que ela foi recusada.

**A lição que a 269 escreveu e esta completa.** Endereço público e fixo não deve vir de variável de
ambiente — nem quando quem monta a mensagem é o servidor. Dar default real cobre o esquecimento;
não cobre o preenchimento errado. Quando o dano é "pessoa de fora recebe link morto", a checagem
tem que estar no caminho da mensagem, não só no valor padrão.

### 273 — Orçamento → evento: o evento passa a saber o que foi vendido            (2026-09-02 · feature · sem migration)

**Motivação.** "Se o orçamento marcou 'evento fora de São Paulo', ele já conta o transporte — seria
legal essa integração. Se vendeu maquiagem, tem que aparecer quem tem maquiagem; se foram dois
coordenadores, tem que mostrar." Medido em produção (eventos futuros): 60 criados na plataforma
com orçamento, **44 sem orçamento** (32 importados do Google + 12 da plataforma). A criação já
trazia a equipe desde a 152/239; o que se perdia era (1) a caixinha "fora de SP" do orçamento —
**8 eventos futuros** com ela marcada e `is_outside_sp` desconhecido, logo sem carrinho, mesmo
com 110 km vendidos (evento 1267); (2) os 44 sem vínculo, que não recebiam nada, porque
`orcamento_history_id` só era gravado na criação.

**O que muda.** Módulo puro `app/calendar/orcamento_evento_ops.py`, fonte única de "o que o
orçamento diz e como entra no evento", usado pela criação, pelo vínculo posterior e pela
reclassificação dentro/fora de SP:
- `aplicar_fora_sp_do_orcamento`: caixinha marcada → `is_outside_sp=True` e a quilometragem do
  orçamento vira `travel_distance_km` quando o evento não tem; desmarcada não rebaixa. Roda na
  criação a partir de orçamento, no vínculo e em `reclassificar_fora_de_sp` (antes do Geocoding).
- `aplicar_equipe_do_orcamento`: recalcula a lista para a duração real do evento
  (`_compute_performer_caches`), casa personagens por nome normalizado (marca `needs_makeup`,
  `is_singer`, teto onde não havia), cria coordenadores até a quantidade vendida, Técnico de Som e
  Maquiador quando faltam; o que não casa vai ao relatório (`nao_casados`). **Nunca apaga nem
  rebaixa.**
- `aplicar_valores_do_orcamento`: venda/transporte/nota da duração escolhida, só em evento sem
  venda (D1); `sale_date` pela regra da 267b; comissão sincronizada por injeção.
- `PATCH /api/events/<id>/orcamento` (`agenda_write.py`): `{orcamento_history_id|null,
  aplicar_equipe?=true, aplicar_valores_duracao?, sale_date?}`; gate `_can_manage_sale`; satélite
  409 + `leader_id`; orçamento alheio 404 (superadmin vê todos); preso a outro evento não cancelado
  409 + `event_id`; `null` desvincula só o FK; reaplicar é idempotente; resposta = evento inteiro +
  `relatorio_orcamento` (frase + contagens + `nao_casados`). Escreve `EventLog`.
- Aba Comercial: painel **"Orçamento"** substitui a linha "Orçamento de origem" — chips do que foi
  vendido, "Abrir orçamento", **"Aplicar ao evento"**, "Trocar", "Desvincular"; sem orçamento, busca
  no histórico (`OrcamentoPicker`) e, em evento sem venda, opção de aplicar os valores de 1h–4h.
- Histórico de orçamentos: "Ver evento" por linha (um `SELECT` para a página, `event_id`/
  `event_title` em `_entry_summary`); `DELETE` de orçamento preso a evento vivo → 409 + `event_id`
  mostrado na tela com link (antes era `IntegrityError` 500); preso só a cancelado → solta e apaga.
- `venda` do detalhe ganha `source` e `orcamento` (resumo: fora de SP, km, coordenadores,
  maquiagens, cantores, show, totais).

**Decisões.** Nunca apagar nem rebaixar (a equipe é operação viva do casting); personagem casa
por nome e o resto é relatado, não inventado; a caixinha manda no endereço, desmarcada não
rebaixa; valores só sem venda; 1:1 entre eventos vivos, cancelado libera; sem migration (índice
parcial do 1:1 fica para a 274). Escopo maior que o item 273 do plano das ondas (que deixava a
equipe de fora) — vale a spec.

**Revisão antes do commit** (workflow adversarial: 4 lentes, 2 céticos por achado). Real e
corrigido: (1) `aplicar_fora_sp_do_orcamento` devolvia "mudou", e `reclassificar_fora_de_sp` usava
isso como "o orçamento decidiu" — o segundo retoque de endereço, "Estimar via Google Maps" ou o
sync do Google rebaixavam para dentro de SP e zeravam os km; agora devolve "o orçamento diz" e o
sync consulta o orçamento antes do endereço. (2) `DELETE` com evento só cancelado ainda estourava
a FK — solta o FK (com log) e apaga. (3) Cortesia/permuta (venda 0) recebia valores. (4)
`aplicar_valores_duracao > 4` usava o `duracao_custom` do orçamento; bool passava como int;
`sale_date` numérica dava 500 — tudo 400. (5) Comercial que não é dono do vínculo via o evento
como "sem orçamento" e trocava por cima — 409 `orcamento_de_outro` + `venda.tem_orcamento`. (6)
"Criar evento" duas vezes no mesmo orçamento — 409 no `POST`. (7) Acréscimos tipados (BV) não
eram copiados ao aplicar valores — helper `_criar_acrescimos_do_orcamento` partilhado com a
criação. (8) Front: data do orçamento por `new Date` mostrava o dia anterior; 409 sem link; frase e
`nao_casados` de fontes diferentes; histórico/agenda não invalidados; 409 do DELETE mudo no
histórico. Refutado: FINANCEIRO desvincular (decisão da spec), select só 1h–4h (spec), picker sem
combobox (padrão da casa), ownership no `POST` (anterior à 273).

**Verificação.** `verify_273.py` 15/15 contra `manto_local` (Google dublado; `limiter.enabled =
False` para os logins). Regressão: `verify_239b` 7/7, `verify_267b` 8/8. `npm run typecheck`
limpo; `ruff` no baseline.

**Descartado.** Sincronização reversa evento → orçamento; apagar vagas que o orçamento não vendeu;
"vincular a evento existente" a partir da página do orçamento (o caminho é a aba Comercial);
`ensure_event_client` a partir do orçamento (espera o `client_id` da 274).

---

### 239b — O carrinho que não aparecia: "fora de SP" ficava desconhecido            (2026-09-02 · hotfix · sem migration)

**Sintoma.** "O botão do carrinho não está aparecendo em todos os eventos." O casting usa
"🚗 Marcar transporte" para dizer quem leva o carro — o teto de cachê dessa pessoa sobe a parcela
do veículo (feature 239). Medido em produção: dos 104 eventos futuros, **55 estavam sem
classificação** (`is_outside_sp` NULL), 47 dentro de SP e só **2** fora. No histórico inteiro, 3.

**Causa.** `_lookup_sp_status` (`app/calendar/routes.py`) só classificava com CEP no texto (ViaCEP)
ou com a palavra "São Paulo" no texto. Endereço real de festa é "Buffet Wish - Alphaville",
"Fazenda Boa Vista, Porto Feliz", "buffet jujuba - jundiai": sem CEP, sem "São Paulo" → `None`.
E `None` valia como "não é fora" — o botão não renderizava (`Boolean(is_outside_sp)`) e o
`POST /roles/<id>/transporte` recusava com 400. Agravante: as duas edições React trocavam o
endereço sem reclassificar (só a criação e o sync do Google classificavam).

**Correção.** (1) Geocoding do Google entre o CEP e o fallback por texto:
`maps.cidade_do_endereco()` devolve município/UF (`administrative_area_level_2` → `locality`).
Testado com a chave de produção em 10 endereços reais — Porto Feliz, Barueri, Jundiaí,
Carapicuíba e Belém/PA como fora; Tatuapé, Pinheiros, Campo Belo e um endereço de rua como São
Paulo; um buffet só com "zona norte" sem resultado. (2) `event_ops.reclassificar_fora_de_sp`:
endereço que mudou reclassifica; endereço igual só se estava desconhecido (cura sem gastar
Geocoding — o verify prova que flag conhecida + endereço igual não chama o Google); fora de SP
sem distância busca a estimativa. Chamada nas duas edições React e em "Estimar via Google Maps".
(3) **Desconhecido conta como fora, e marcar classifica**: o botão aparece com
`is_outside_sp !== false`; marcar num evento desconhecido grava `True` e tenta a estimativa. Dentro
de SP conhecido continua sem botão e com 400 — a decisão 4 da 239 fica de pé. (4) A Logística
mostra "Dentro ou fora de SP: não identificado" ao lado do botão de estimar.

**Legado.** `specs/239b-hotfix-carrinho-fora-de-sp/reclassificar_fora_de_sp.py` (dry-run;
`--execute`; `--todos` para os 229 passados) classifica os 55 futuros pelo Geocoding e busca a
distância dos que forem fora.

**Verificação.** `verify_239b.py` 7/7 contra `manto_local` com Google dublado (Geocoding por
dicionário, trajeto fixo, Agenda no-op). `npm run typecheck` limpo; `ruff` no baseline.

**Descartado.** Lista de cidades vizinhas em vez do Geocoding (envelhece; não cobre "Belém do
Pará"); botão dentro de SP (decisão 4); zerar `travel_distance_km` ao virar dentro de SP como o
Jinja fazia (a Logística estima trajeto para qualquer evento).

---

### 267b — A venda sem data e a comissão que sumia da planilha            (2026-09-02 · hotfix · sem migration)

**Sintoma.** "A comissão da Thays em setembro está em 300 e poucos reais, mas ela vendeu muito em
agosto." Medido em produção: a tela de Comissões mostrava **R$ 5.466,20** (43 vendas) para
agosto/2026; a Planilha de Pagamentos, item "Comissões 08/2026" datado 05/09 — o que a financeira
usa para pagar — mostrava **R$ 303,94** (5 vendas). Mesma tabela, 38 linhas de diferença
(R$ 5.162,26): todas com `sale_date` NULL.

**Causa em duas partes.** (1) Até 04/08 o formulário de criação era o Jinja, que prefilhava
"Data da venda" com hoje (`event_create.html:505`). No deploy da 205+206 o React virou a interface
primária; seu formulário nasce com `sale_date: ""`, o rótulo diz "Data da venda *" mas o schema não
exige nada, e a página manda `null`. Quem preenchia, preenchia; a Thays não — **44 vendas seguidas
sem data** a partir de 05/08 (R$ 206.490 em vendas de agosto). (2) A planilha filtra pelo ciclo
`coalesce(payable_from, sale_date)` (267): com os dois nulos a linha não cai em mês nenhum e nunca
entra num lote. A tela de Comissões tinha fallback para `created_at` (`_month_scoped_query`) e por
isso mostrava o número certo — as duas telas discordavam, e a errada era a que paga.

**Correção.** A regra "venda tem data" sai do formulário e vai para o servidor:
`event_ops.resolver_data_da_venda()` — data informada vale; sem venda (ou cortesia), sem data;
venda que já tinha data mantém (editar a aba Comercial não apaga a data); venda registrada
**agora** sem data → hoje, relógio de São Paulo; venda antiga já sem data continua sem — o servidor
não inventa data velha, porque pagar no mês errado sem ninguém notar é pior que NULL. Usada na
criação (`_create_event_row`) e nas duas edições (`update_event_core`, `update_event_comercial`).
`ciclo_de_pagamento_expr()` ganha o terceiro degrau `date(created_at)`: comissão sem data cai no mês
em que a linha nasceu (que é quando a venda foi gravada), a mesma regra da tela de Comissões — as
duas telas voltam a concordar e `liquidar_periodo` (mesma expressão) liquida o que a planilha
mostra. O React volta a prefilhar hoje, para a pessoa **ver** a data que vai valer.

**Legado.** `specs/267b-hotfix-data-da-venda/backfill_data_da_venda.py` (dry-run por padrão,
`--execute` grava): 47 eventos com venda e sem data em produção ganham a data pela melhor evidência
— `created_at` da linha de comissão (44 casos: a linha nasce quando a venda é gravada), o `EventLog`
"Atualizou dados comerciais: venda" (evento importado do Google com venda digitada depois) ou a
criação do evento — convertida para o dia em São Paulo (os carimbos são UTC). As linhas de comissão
`a_pagar`/`no_banco` do evento recebem a mesma data. Rodar em produção depende do OK do dono.

**Achados de passagem.** O evento 267 (`(R&I) BLUEY + BINGO`, festa 22/08, venda R$ 2.280 digitada
em 02/07) não tem vendedor — comissão de ninguém; é decisão do dono, não do código.
`_month_scoped_query` exclui `no_banco` enquanto a planilha inclui (assimetria antiga; docs/05).
A validação da API exige venda > 0 — o único jeito de um evento nascer sem venda pela API é
cortesia/permuta, e é assim que o verify cobre "sem venda, sem data".

**Verificação.** `verify_267b.py` 8/8 contra `manto_local`, com o Google dublado
(`insert_event`/`update_event`/`delete_event` substituídos — nada chega à agenda real): criação com
venda e sem data → hoje no evento, na comissão e no item da planilha do mês seguinte; cortesia →
sem data; PATCH que registra a venda → hoje; legado sem data + PATCH → continua NULL; data
informada vale e editar sem data mantém; comissão sem data cai no ciclo do `created_at` e é
liquidável; backfill dry-run não grava e `--execute` preenche pela fonte certa (comissão → log).
`npm run typecheck` limpo; `ruff` no baseline.

**Descartado.** Exigir `sale_date` no schema Zod quando há venda — o servidor já garante, e uma
validação a mais no cliente é só mais um campo vermelho para quem nunca soube que precisava; hoje
como padrão em edição de venda antiga — mentiria o mês da comissão.

---

### 272 — Notificações internas: o aviso deixa de ser e-mail e passa a morar no ERP            (2026-09-02 · migration `b7d2e4f1a9c3`)

**Motivação, nas palavras do dono.** "Uma coisa que não gostei muito é de ficar recebendo email
quando a cliente preenche formulário. Acho que poderíamos começar a desenvolver um sistema de
notificações dentro do app." A 266 tinha ligado o e-mail para o lead não sumir; o dono quer o
aviso onde ele age. Esta é a fundação, com três produtores.

**O que é uma notificação aqui.** Um registro derivado de um fato que o banco já gravou, endereçado
a **pessoas concretas** (resolvidas por papel no momento da emissão e congeladas como `user_id`),
com texto pronto em pt-BR e um caminho relativo da SPA para agir. Uma linha por destinatário: o
estado "lida" é por pessoa, o sino é **um** COUNT indexado e o dedupe é **uma** constraint.
Referência ao objeto é fraca (`entity_type`/`entity_id`, sem FK) — a tabela é transversal.

**Migration `b7d2e4f1a9c3`** (`down_revision a1c7d3e59b02`): tabela `notifications`,
`UNIQUE(user_id, dedupe_key)`, índice **parcial** `(user_id, id) WHERE read_at IS NULL` (a
contagem de não lidas é a consulta mais frequente do sistema depois desta feature e não pode
crescer com o histórico lido — o verify registra o plano: `Index Only Scan using
ix_notifications_user_unread`), `ix_notifications_user_id` (keyset) e `ix_notifications_entity`.
Escrita à mão (nunca autogenerate — o drift antigo de 6 tabelas derrubaria o `startCommand`).
Ensaiada `upgrade → downgrade → upgrade` no `manto_local`.

**Emissão (`app/notificacoes/notificacoes_ops.py`).** Módulo puro — sem `flask.request`, sem
`current_user`, porque o produtor da recusa roda sob sessão de **talento**. Catálogo no topo
(`KIND_*`, `DESTINATARIOS_POR_KIND`) — abrir o arquivo responde "quais fatos avisam quem".
`emitir()` **não comita** (contrato de `audit()`): é o que permite dois regimes explícitos —
**A, atômico** (avaliação, recusa: `add; flush; notificar_x; commit` — nunca aviso sem fato) e
**B, best-effort depois do fato** (resposta de formulário: a resposta já comitou; a notificação vai
em transação curta com `rollback` no `except` — resposta sem aviso é aceitável, aviso sem resposta
é impossível). Dedupe em duas camadas: SELECT prévio + SAVEPOINT (`begin_nested`) em volta de cada
inserção — a corrida entre workers bate na UNIQUE **sem derrubar a transação do fato** (o verify
prova: a escrita pendente do chamador sobrevive).

**Os três produtores.** (1) Resposta de formulário público → COMERCIAL/SUPERADMIN, corpo com
"cliente identificada" quando o auto-vínculo da 266 acertou; `_avisar_comercial` virou
`_notificar_comercial`, e **`send_form_response_email` saiu do código** (não ficou atrás de flag —
interruptor que ninguém liga é código morto). (2) Avaliação da cliente → COMERCIAL/SUPERADMIN,
`severity="urgent"` com nota ≤ 2 — "nota baixa grita" sem e-mail: cor, não interrupção. (3) Recusa
de convite no portal → CASTING/SUPERADMIN, `urgent` se o evento é em ≤ 7 dias; `reject_invite`
ganhou guarda real de idempotência (antes "era idempotente" só porque regravava o mesmo valor — com
aviso, regravar seria re-avisar); chave por dia. Efeitos colaterais deliberados: `GET
/api/formularios/respostas/<id>` **marca lidas** as notificações daquela resposta para quem abriu
(um GET que escreve — o lead é aberto por três caminhos e um badge dizendo "3" para quem já tratou
os três pela lista seria o ruído do e-mail em nova roupa), e `delete_response` apaga as da resposta.

**API.** Quatro endpoints sob `@api_login_required` e **nenhum gate por papel** — terceiro padrão de
RBAC da casa (registrado em docs/00 §4 e docs/01 §4.3): o RBAC aconteceu na emissão, a leitura
filtra por `current_user.id`, id alheio devolve 404. `ate_id` obrigatório em "marcar todas": um
lead engolido por "marcar todas" clicado sobre uma lista de 40 s atrás seria o pior defeito possível
desta feature. "Ver como" não troca a caixa (é da pessoa). REVENDEDOR nem chega: a guarda da 078
devolve 403 antes da view, e o sino não é renderizado para ele.

**UI.** `AppLayout` ganhou o slot `headerActions`, renderizado na linha da marca da sidebar
(desktop) e na barra superior do mobile — **fora do drawer** (sino atrás do hambúrguer não avisa
nada); a mesma técnica do `ThemeSwitch`, que já é montado duas vezes. Popover próprio (calcado em
`FilterDropdown`/`KebabMenu`, `z-30`), sem Radix Popover; últimas 20 agrupadas por dia; clique =
marcar lida otimista + navegar. Polling de 60 s **só da contagem**, pausado em aba oculta e refeito
ao voltar o foco — exceção deliberada ao `createQueryClient`; sem SSE/WebSocket (conexão longa é
thread do gunicorn ocupada, e o incidente de 26/08 foi requisição presa). Página `/notificacoes`
sem item de menu. Sem toast, som ou `document.title`.

**Retenção.** Lida > 30 d e não lida > 180 d saem, em lotes de 1000, como segunda rotina do laço
diário do review-cleanup — sem 8ª thread e sem claim (apagar por idade é idempotente). CLI `flask
notificacoes-limpar [--execute]`.

**Verificação.** `specs/272-notificacoes-internas/verify_272.py` — 13/13 contra `manto_local`, toda
escrita conferida por conexão separada: destinatários por papel (inativo, sem acesso e CASTING não
recebem; COMERCIAL+SUPERADMIN recebe 1); e-mail inexistente; idempotência e corrida com savepoint;
regime A com rollback atômico; regime B com produtor quebrado → POST 201; recusa com `urgent`/`info`
e sem re-aviso; API (escopo, 404, idempotência, `ate_id`, 400, 401, 403 do revendedor); keyset com
linha nova entre páginas; lida ao abrir a resposta só para quem abriu; exclusões (resposta e
CASCADE de usuário); retenção; relógio `now_sp` e plano com o índice parcial. Em tela: sino com
badge no desktop e no mobile (fora do drawer, sem rolagem horizontal), popover, clique navegando e
decrementando na hora, `/notificacoes` com abas e "Marcar todas". `npm run typecheck` limpo nos três
apps; `ruff` no baseline.

**Pegadinhas.** `Client.phone` guarda só dígitos com DDI (`5511…`), sem `+` — o verify inicial
criou a cliente com `+55` e o auto-vínculo não a achou. Com a tabela pequena o planejador do
Postgres prefere Seq Scan; o verify desliga `enable_seqscan` na sessão para provar que o índice
parcial **serve** à consulta. O `flask run` local não recarrega sozinho: rota nova exige reiniciar o
servidor de preview.

**Descartado.** Preferências por `kind` por usuário (entra **antes** da onda 3, quando o SUPERADMIN
precisar silenciar `parcela.vence`); Web Push; digest diário; e-mail como opção; `convite.aceito`
(boa notícia em volume é ruído); marcar como não lida/excluir/arquivar (mais decisões por linha — o
problema do dono é excesso de decisões, não falta).

---

### 270 — Miniaturas por largura: pedir o arquivo certo, não o arquivo inteiro            (2026-09-01 · sem migration)

**Problema.** A 268 atacou o peso (compressão) e a repetição (cache). Sobrou o desperdício que
nenhuma das duas resolve: a vitrine baixava **sempre o arquivo inteiro**, qualquer que fosse o
tamanho em tela. A tira de miniaturas da `ProductGallery` desenhava 64px baixando o original
(~380× os bytes necessários); o card da grade (~270px) baixava ~4,5× em área; a grade do Banco de
Talentos baixava a foto de rosto inteira **e sem cache** (`/uploads` respondia `no-cache`,
revalidando todas as fotos a cada abertura).

**Solução.** Generalizar o motor que já existia — `app/catalogo/og_ops.py`, a prévia Open Graph
da 209 — em vez de escrever um segundo. Ele já tinha cache por digest, dimensões no nome do arquivo
e escrita atômica; o que faltava era parametrizar a receita. `Receita` (tentativas × qualidade,
teto de bytes, redimensionar pela largura ou pelo lado maior) entra na chave de cache:
`RECEITA_OG` mantém a chave `"1"` para **não invalidar o cache de prévia que já existe em
produção**; `receita_variante(largura)` usa `t<largura>`. Variantes redimensionam **pela largura**
(um card é limitado pela coluna, não pela altura): retrato 1200×1500 → 640×800, não 512×640.

Duas rotas, uma por família de foto, cada uma debaixo de um prefixo que os proxies já repassam:
`GET /catalogo/midia/t/<int:largura>/<filename>` (pública, `immutable` 1 ano) e
`GET /uploads/t/<int:largura>/<path:filename>` (login, **só** `talent_photos/<arquivo>`,
`Cache-Control: private, immutable` — `public` autorizaria um cache compartilhado a servir a foto a
quem não logou). O original em `/uploads/talent_photos/*` ganhou o mesmo cabeçalho privado; o resto
de `/uploads` (contrato, comprovante, documento) segue sem cache longo, e `doc_photo_path` fica sem
variante de propósito — miniatura de RG é PII espalhada por mais um lugar do disco.

No frontend, o ponto único que a constituição já obriga: `assetUrl(path, { largura })` reescreve o
caminho para a rota de variante pela **mesma regra** de `pastas_da_variante` (só os dois prefixos;
URL absoluta legada do Drive passa intacta), e `assetSrcSet(path, [320, 640])` monta o `srcset`.
Tira → 128; `ProductCard`/`CharacterCard`/`TalentMosaic` → `src` 640 + `srcset` 320/480/640 +
`sizes` espelhando a grade real de cada uso (sem `sizes` o navegador assume 100vw e pede sempre a
maior). O 480 entrou pela medição em tela: a 375px com DPR 2 o navegador pulava de 320 direto para
640, porque escolhe a **menor** variante ≥ `sizes × dpr` e `50vw × 2` já passa de 320 — e o `sizes`
do celular passou a ser a coluna real (`calc(50vw - 32px)`), não `50vw`.

**Decisões que valem lembrar.** Variante no *caminho*, não em query string (há CDN na frente e
cache de CDN com query string é configuração; caminho é inequívoco e mantém o `immutable`).
Allowlist fechada `(128, 320, 480, 640)`: sem ela `/t/<n>/` é um gerador de trabalho arbitrário para
encher o disco de 10 GB. 404 **sem gravar nada** para largura, arquivo ou subpasta inválidos.
Geração sob demanda (auto-curável) **mais** `flask warm-thumbnails` para ninguém pagar a primeira
geração numa thread do gunicorn (o incidente da 263 foi requisição presa segurando thread) — rodar
depois do deploy e depois do `compress-images --execute` (decodificar 4 MB por variante é lento à
toa; a compressão já rodou em 01/09).

**Achado de passagem — defeito antigo do motor.** O temporário da escrita atômica era
`{path}.{pid}.tmp`: único por **processo**, e as 12 threads de um worker compartilham o PID. O
cenário 6 do verify (8 requisições simultâneas da mesma variante) reproduziu: as threads escreviam
o mesmo `.tmp`, uma resposta saiu com bytes pela metade e o `os.replace` falhava. Agora é
`tempfile.mkstemp` na mesma pasta (rename continua atômico), e perder a corrida devolve a miniatura
de quem ganhou em vez de 404. A prévia OG tinha o mesmo bug latente desde a 209; raramente
disparava porque a prévia é pedida por um crawler de cada vez.

**Verificação.** `specs/270-miniaturas-catalogo/verify_270.py` — 10/10 contra `manto_local`
(128px com <10% dos bytes; segunda chamada do cache sem reescrever; allowlist; inexistente e
traversal sem cache; digest por URL/receita com OG preservado; concorrência; talento com login e
`private`; resto de `/uploads` sem cache longo e docs sem variante; retrato pela largura; limpeza).
`npm run typecheck` limpo nos três apps; `ruff` no baseline.

**Fora.** WebP/AVIF (negociação por `Accept` duplica o cache — medir o ganho desta primeiro);
paginação do catálogo; o resto do ERP interno; `width`/`height` nos `<img>` (o `aspect-*` já
reserva o espaço).

---

### 271 — A Home degrada por painel em vez de cair inteira            (2026-09-01 · hotfix · sem migration)

**Sintoma relatado.** "Não foi possível carregar o resumo. Tente novamente em instantes." logo
após o login em `app.mantoproducoes.com.br` — no Firefox do João e no Chrome de outra usuária;
no Safari, abriu. Reportado ~15h de 01/09.

**O que a investigação descartou (não reproduzido: 60/60 chamadas OK, 0,13 s, payload de 91 KB).**
DNS (`app` e `portal` são CNAME para `manto-frontend.onrender.com`; os cabeçalhos `cf-*` são do edge
do próprio Render — o domínio **não** está no Cloudflare do cliente, cuja conta só tem `thebacon.dev`);
service worker; bundle velho; `localStorage`; lentidão do backend. **Hipótese que ficou de pé:** a
janela de 502 do deploy das 14:37 (o backend ficou ~40 s fora; a Home é a página de entrada; o
TanStack tenta 3× em ~7 s e desiste). "No Safari funcionou" = abriu depois da janela. Confere-se nos
Logs do backend no Render entre 14:37 e 14:40.

**O que a hotfix muda, independentemente da causa daquele minuto.** `GET /api/dashboard` montava seis
painéis em sequência sem nenhuma barreira: uma exceção em **qualquer** deles virava 500 genérico, a
Home inteira sumia, e o log não dizia qual painel estourou. Agora cada painel passa por
`_bloco(nome, montar)` (`app/api/dashboard_service.py`): exceção → `db.session.rollback()` →
`logger.exception("[dashboard] painel '%s' falhou; Home segue sem ele")` → o bloco vai como `None`.
O front já tratava `None` como "não renderizar" (é o contrato do **RBAC por ausência** da 144), então
não houve mudança de tipo nem de tela — um painel quebrado simplesmente não aparece, e o resto da
Home segue de pé.

O `rollback()` antes de seguir **não é opcional**: sem ele a sessão do SQLAlchemy fica em
`PendingRollbackError` e os painéis seguintes falham em cascata, transformando um defeito local no
mesmo 500 de antes.

**Corrida entre workers na geração preguiçosa.** `ensure_recurring_entries` (contas fixas) e
`_ensure_salary_payments` (salários) rodam a cada Home e **criam** o lançamento do mês se não
existir — com 36 slots no gunicorn, duas requisições podem decidir criar ao mesmo tempo; no dia 1º
(o dia do relato), com o mês vazio, é o caso comum. Os dois lados eram diferentes, e isso só ficou
claro olhando o banco:

- **Salários** têm `UNIQUE(user_id, due_date)` de verdade → a corrida virava `IntegrityError` → 500
  e sessão abortada. Ganhou `try/except IntegrityError: rollback + logger.info` (quem perde a corrida
  segue com o registro que o vencedor criou).
- **Contas fixas** **não têm** `UNIQUE(recurring_id, month_ref)` desde a **feature 121** (migration
  `d5e6f7a8b9c0`, 09/07: o pagamento programado gera dois lançamentos por conta/mês de propósito —
  a conta 17, quinzenal, tem linhas nos dias 5 e 20 de cada mês, e isso é correto). Sem restrição, a
  corrida não estoura: **duplica em silêncio**. Um `except IntegrityError` ali seria código morto.
  A correção é serializar a geração do mês com `pg_advisory_xact_lock(271, AAAAMM)`
  (`_serializar_geracao_do_mes`): lock transacional, solto no commit/rollback — nunca fica preso na
  conexão devolvida ao pool, ao contrário do `pg_advisory_lock` de sessão. Quem chega segundo espera
  o primeiro commitar e então enxerga os lançamentos. Em SQLite de dev a função não faz nada.

**Restrição fantasma.** `models.py` ainda **declarava** a `uq_recurring_entry_month` que a 121
derrubou, e `docs/00 §6.10` e `docs/04` a citavam como exemplo de idempotência. O perigo não era
teórico: um `flask db migrate` (autogenerate) compararia modelo × banco e **recriaria a UNIQUE** —
e o `flask db upgrade` do startCommand falharia em produção nas contas que já têm dois lançamentos,
derrubando o serviço no deploy (ver `docs/05`, startCommand). A declaração saiu do modelo, com o
motivo em comentário; os dois documentos foram corrigidos.

**Verificação.** `specs/271-hotfix-corrida-lancamentos/verify_271.py` — 5/5 contra `manto_local`.
Cenário 1 força a corrida de verdade: uma transação segura o lock e insere um lançamento sem
commitar; a geração concorrente tem de **esperar** (tempo medido) e depois não pode duplicar aquela
conta — sem o lock, ela não enxerga a linha não commitada e duplica. Cenário 3 faz `monkeypatch` em
`compute_casting_tasks` para levantar exceção e afirma que a Home responde 200 com `casting is None`
e os demais painéis presentes — **falhava antes da correção** (500). Regressão: verify_266 9/9,
verify_267 9/9.

**Descartado.** (a) Retry mais agressivo no front — mascararia o defeito em vez de expor qual painel
caiu. (b) Tirar os `ensure_*` do caminho da Home — muda comportamento financeiro (o lançamento do
mês deixaria de nascer sozinho) e não cabe num hotfix. (c) Recriar a UNIQUE — contraria a 121 e
quebraria o pagamento programado. (d) `pg_advisory_lock` de sessão — mais simples de escrever, mas
um lock esquecido numa conexão do pool trava a geração para sempre até o worker reciclar.

---

### 269 — O endereço do portal para de depender do ambiente            (2026-09-01 · sem migration)

**Sintoma relatado.** A cobrança de confirmação saía com `http://localhost:5000/` — link morto
para um talento, que é gente de fora.

**Causa.** A mensagem usava `portal_url` do payload da API, que vem de `PORTAL_URL` do ambiente.
O `.env` local aponta para `http://localhost:5000`, então quem copiasse a mensagem rodando o
ambiente local mandava localhost para uma pessoa real. **O outro lado do mesmo defeito era pior
por ser silencioso:** sem a env setada, `portalUrl` vinha `null` e a mensagem saía **sem link
nenhum** — e no `render.yaml` a variável é `sync: false`, ou seja, mora só no painel do Render e
some numa recriação de serviço.

**Correção.** O endereço do portal é constante pública, não detalhe de deploy. `PORTAL_PUBLICO`
(`lib/eventDetail.ts`) passa a servir as **duas** mensagens copiadas por humano. Detalhe revelador:
o convite do evento **já** tinha o endereço fixo e nunca quebrou — era só a cobrança da Home que
dependia da env; a inconsistência entre as duas é que escondia o problema.

`PORTAL_URL` continua existindo e continua sendo a fonte certa dos e-mails do **servidor** (reset
de senha, convite, aviso de ensaio), onde um ambiente de teste precisa mesmo apontar para si — mas
ganhou default real (`PORTAL_BASE_URL`, no mesmo padrão de `PLATFORM_BASE_URL`).

**A lição que vale além deste caso:** endereço público e fixo, dentro de mensagem que uma pessoa
copia e envia para fora, não deve vir de variável de ambiente. As duas formas de errar (mandar o
ambiente errado, ou não mandar nada) nascem da mesma escolha.

---

### 268 — Vitrine lenta: peso das fotos e ausência de cache            (2026-09-01 · sem migration)

**Sintoma relatado.** As fotos do catálogo demoram a carregar e o site fica lento.

**Medição em produção (01/09).** 457 fotos, **mediana 627 KB, p90 2,5 MB, pico 4,3 MB** (uma delas
1600×1264), média 1,3 MB — contra as ~200 KB de quem passou pela regra de upload. 69% acima do teto.
Servidas com `Cache-Control: no-cache`. **São dois problemas somados**, e o segundo é menos óbvio:
com ~460 imagens, são ~460 idas ao servidor por visita mesmo com tudo já em cache.

**Causa do peso.** A recuperação pós-Railway gravou os bytes crus do WordPress:
`open(destino, "wb").write(r.content)` (`recuperacao/baixar_catalogo_wp.py:34`). Nunca passou por
`storage.save_file` (1200px / q85). **E não foi descuido:** o casamento das imagens sem
`original_url` era por igualdade exata de `file_size_bytes` (`casar_por_tamanho.py:27`) —
comprimir teria quebrado a própria recuperação. A compressão estava estruturalmente excluída do
desenho.

**O que já existia e não funcionava.** `flask compress-images` (`app/cli.py`) tinha a receita
idêntica desde sempre e **nunca tocou o catálogo**, por dois defeitos independentes: não listava
`CatalogItemImage`/`CatalogCharacter`, e a resolução de caminho fazia `instance/<url>` — para
`/catalogo/midia/x.jpg` isso dá `instance/catalogo/midia/`, pasta que não existe, e o resultado era
**SKIP silencioso em 100% das fotos**. Estendido em vez de duplicado (Princípio I), com dry-run
padrão, backup em `.originais/` e escrita por arquivo temporário + `replace`.

**Efeito colateral que enganava:** `CatalogItemImage.file_size_bytes` guardava o tamanho de quando
a foto passou pelo importador, então a coluna **mentia** sobre o arquivo em disco desde o
re-download. O comando agora a reescreve.

**Cache.** As duas rotas públicas de imagem chamavam `send_from_directory` sem `max_age`, e o Flask
carimba `no-cache`. Agora `public, max-age=1ano, immutable` — seguro porque o nome é UUID: trocar a
foto gera URL nova. O repositório já documentava essa pegadinha em `app/api/nfc_read.py:72` e já a
resolvia na rota do OG; as duas do catálogo eram a exceção.

**Pegadinha de logística:** os arquivos ficam no **disco persistente do Render**, não em S3, e as
cópias locais são de outro conjunto (comparei os nomes: **zero** sobreposição com produção). Rodar
o comando localmente não toca uma única foto da vitrine — ele precisa rodar no Render.

**Ainda aberto (não feito aqui).** Não existe variante de tamanho: nenhum `<img>` público tem
`srcset`, e a tira de miniaturas de 64px do `ProductGallery` baixa o original inteiro — fator de
~380× entre pixel baixado e pixel exibido. `app/catalogo/og_ops.py` já é um motor de thumbnail
completo (escada de qualidade, cache por digest, escrita atômica) e é a base natural para
generalizar.

---

### 267 — A comissão que bate e o vínculo que não se desfaz sozinho            (2026-08-31 · sem migration)

**Contexto.** A 266 costurou a navegação; esta cuida do outro lado da mesma queixa — **o clique que
não faz nada e o número que não bate**. São os quatro itens de comissão que a própria
`docs/05_DIVIDA_TECNICA.md` já prescrevia (dois **P0**, dois **P1**) mais duas assimetrias
manual↔automático que corroíam dado em silêncio.

**O P0 principal, em uma frase.** A Planilha monta o item de comissão pelo ciclo
`coalesce(payable_from, sale_date)` — EducaManto entra pelo mês da **realização** —, mas a
liquidação filtrava só por `sale_date`. O item aparecia em maio, o clique procurava a venda em
maio, achava **zero linhas**, e a tela mostrava "pago" sobre um lote que continuava `a_pagar` no
banco. E o inverso também: o mês da venda liquidava uma comissão que ele nem exibia.

**Correções de premissa (a análise errava em duas contas).**
1. **São QUATRO cópias do filtro, não duas.** Além dos dois `_bulk_set_commission_period`, os
   controles **individuais** da mesma planilha (`api_set_payment_status` e o gêmeo Jinja) tinham o
   filtro idêntico. Corrigir só o lote deixaria o bug vivo no clique unitário do mesmo item.
2. **São TRÊS fórmulas de comissão divergentes, não quatro.** `comissoes_ops:183` é recorte de
   **mês**, não cálculo, e `financeiro/routes.py:120` é `_is_permuta`. Tratar os dois como "cópias
   da regra" faria a feature crescer para dentro do módulo de Comissões sem necessidade.
3. A dívida dizia que `update_event_comercial` também não sincronizava; ela **já sincroniza** (o
   texto é de 06/08 e envelheceu). Só o `update_event_core` faltava.

**Decisões que valem lembrar.**
- **A extração inverteu uma decisão de 2026-07.** A docstring de `comissoes_ops` declarava que o
  Jinja legado NÃO importava dali. Isso valia enquanto a duplicação era inerte; deixou de valer
  quando ela virou P0. A docstring foi reescrita — deixar o texto velho seria pior que a
  duplicação que ele descrevia.
- **A sincronização de comissão é incondicional.** Guardar por "campo mudou" reintroduziria metade
  do bug: a venda que nunca gerou linha precisa de sync **mesmo quando nada mudou nesta gravação**,
  e é exatamente esse buraco que `_resync_pending_commissions` não cobre (ele só percorre linhas
  existentes).
- **`flush()` antes do sync.** `_reconcile_characters` adiciona/remove `EventRole` sem flush; a
  comissão EducaManto incide sobre o **lucro**, que lê `event.roles`. Sem o flush a coleção volta
  do cache sem os cachês novos e a comissão sai errada naquela gravação.
- **Guarda explícita de evento cancelado no KPI.** O cancelamento **esvazia o backref** (a linha e
  o estorno ficam com `event_id` nulo), então o fallback voltaria a inventar número exatamente onde
  o financeiro já estornou. A regra canônica sozinha **não** protege: quem checa cancelamento é a
  sincronização, não o cálculo.
- **O rótulo deixa de mentir.** Vindo da linha real, o valor não é derivável de um percentual único
  (EducaManto incide sobre o lucro), então o payload ganhou `commission_source` e a tela mostra
  "Comissão" sem `%` — com `%` só quando é estimativa.
- **`lucro` continua sem descontar comissão** (a dica da tela declara "venda − cachês − gastos").
  Mudar é decisão de negócio, não correção.
- **Delegação no NÚCLEO, nunca no wrapper.** `link_event` **sobrescreve** vínculo alheio;
  `set_event_form_response` **recusa** com 409. Por isso os dois compartilham `apply_event_link` e
  não o wrapper — delegar lá mudaria o contrato da API. E o núcleo **não commita**: usar
  `unlink_event` dentro do laço de desvínculo daria um commit por resposta.
- **A exclusão de evento não trava a resposta.** Quem estava travado por decisão humana continua;
  quem veio de vínculo automático volta destravado para a fila — o certo quando o evento é recriado
  no mesmo dia (o sync apaga e o Google devolve com id novo).

**Pegadinhas encontradas.**
- **Existem DOIS `useSetPaymentStatus`** (`lib/eventDetail` e `lib/financeiro`). O do
  `CastingSection` é o de `eventDetail` e recebe `eventId` de propósito — quase "consertei" o que
  não estava quebrado.
- Com a invalidação por prefixo, o parâmetro `month` de 4 hooks virou **morto** e foi removido,
  junto do prop que só existia para alimentá-lo em três componentes.
- **Os dois deep-links do evento apontam para meses DIFERENTES**: comissão pela data da venda,
  planilha pela data do evento. Conferido num evento vendido em julho e realizado em agosto.
- **`?evento=` recorta por FK**, não pelo texto do título (que casaria eventos parecidos), e abre a
  aba Detalhamento — com o default "resumo" o link cairia numa aba onde o filtro nem existe.
- **O verify chama a API REAL do Google** ao excluir evento. É seguro só porque o
  `google_event_id` de teste não existe lá (volta 404). Nunca dar a um evento de teste um id que
  possa casar com um real.
- `paid_at` usava `date.today()` nas 4 cópias — em UTC, depois das 21h de SP o pagamento era
  carimbado no dia seguinte. Passou a `now_sp()` de graça na mesma edição.

**Verificação.** `specs/267-integridade-comissao/verify_267.py` — 9/9 contra o `manto_local`,
conferindo por conexão separada; e `verify_266.py` **9/9 sem regressão** (a 267 mexe em código
compartilhado). Na tela: do evento 417 (comissão R$ 182,50 lida da linha real), o link abre
julho/vendedora certa/aba Detalhamento com **uma** linha de R$ 182,50 — o número do evento e o do
financeiro viraram a mesma coisa.

**Fora de escopo, registrado.** Alinhar o recorte de mês do **módulo de Comissões** (que usa
`sale_date` com fallback em `created_at`) com o da Planilha: isso MOVE linhas de EducaManto entre
meses já fechados e conferidos pela equipe — é mudança de leitura financeira histórica, não
correção de escrita, e merece feature própria com ensaio no dump.

---

### 266 — Costuras do funil: o lead aparece e tudo leva a tudo            (2026-08-31 · migration `a1c7d3e59b02`)

*O e-mail de resposta nova desta feature foi **substituído pela notificação interna** na 272 (02/09/2026); o resto da entrada continua valendo como registro do que foi decidido na época.*

**Contexto.** O sistema tinha os módulos completos e eles conversavam mal: o funil
(formulário → orçamento → evento → financeiro → pós-evento) tinha degraus manuais, e a
continuidade vivia na memória de quem opera. Levantamento em `specs/266-costuras-funil/analise-integracao.md`
(9 agentes de leitura sobre 6 domínios + 5 de ancoragem), que também originou a **267** e as
ondas 2–4. Esta feature pegou as duas quebras mais baratas e mais sentidas.

**O lead deixa de ser invisível.** Até aqui o único "aviso" de resposta nova era o link de WhatsApp
que a **própria cliente** disparava depois de enviar — se ela fechasse a página antes do redirect de
1,2s, o lead ficava salvo e invisível. Agora: card na Home (só para COMERCIAL/FINANCEIRO/SUPERADMIN)
e e-mail no envio para quem pode agir. E a resposta chega **identificada**:
`attempt_auto_link_client` grava `client_id` quando o telefone bate com uma ficha.

**Decisões que valem lembrar.**
1. **Os contadores vêm no payload do dashboard, não de uma segunda chamada.** O endpoint de
   formulários carregaria 200 respostas inteiras para entregar 5 inteiros, e — o motivo decisivo —
   o `_require_vendas` dele lê `current_user.roles` **cru, ignorando impersonação**: um SUPERADMIN
   em "Ver como CASTING" continuaria vendo o card. O dashboard respeita o papel simulado.
2. **O card conta o NÃO TRATADO, não o "novo".** `FormResponse` não tem `read_at`/`seen_at` — não
   existe noção de lido no modelo. Um badge "3 novas" exigiria coluna + endpoint de marcar-como-visto.
   O e-mail, sim, é por resposta nova: ele dispara no envio, onde "nova" é fato e não estado.
3. **A coluna `client_link_source` existe por um caso concreto:** telefone compartilhado (a mãe que
   reserva pela amiga) dá match único e **errado**. `Client.phone` é UNIQUE, então "exatamente uma"
   é garantia do banco — o que ela não cobre é o falso-positivo humano.
4. **O auto-vínculo de cliente roda SÓ no envio.** Não entra em `retry_auto_link_pending`: o filtro
   de lá é `event_link_locked`, que não sabe nada sobre cliente, e religaria a cada ciclo de sync o
   vínculo que a comercial acabou de desfazer.
5. **Nunca cria `Client`** — o endpoint de submissão é público e sem autenticação.

**Pegadinhas encontradas (as que custariam tempo).**
- **`delete_client` estourava `IntegrityError`** com resposta de formulário vinculada:
  `FormResponse.client` **não tem backref**, então o ORM não anula o FK sozinho (diferente do
  vínculo com evento, que tem). Era raro; a auto-associação tornaria comum. Corrigido junto.
- **`source='formulario'` sem mexer no mapa de `client_metrics` seria invisível:**
  `source_keys.get(source, "manual")` tem fallback silencioso e jogaria a origem nova no balde
  Manual. As duas linhas são uma mudança só.
- **`futuros_sem_evento` usava `date.today()`** — em UTC, das 21h à meia-noite de Brasília a festa
  de HOJE saía da fila, justamente quando a comercial confere o dia seguinte. Passou a `now_sp()`.
  O bug **não aparece rodando local em UTC-3**: o teste que vale é o que lê a fonte da condição.
- **`?resposta=` precisa de guarda de inteiro:** `Number("abc")` é `NaN`, e `/respostas/NaN` não casa
  com o conversor `<int:>` do Flask — devolve **404 HTML** e estoura o `JSON.parse` do `apiFetch`.
- **O link do pré-contrato é em DOIS lugares:** o `DataRow` só renderiza sob `!can_edit_core`; quem
  tem permissão (o caso normal do comercial) vê o `FormResponsePicker`, que não tinha link.
- **Efeito esperado, será reportado como bug:** a caixa de sugestão de cliente **some** nas respostas
  novas — `suggested_client` só é calculado quando `client_id is None`.

**Fora de escopo, por decisão registrada.** Deep-link do evento para `/financeiro/comissoes` (as duas
telas financeiras **não leem query param** — vai para a 267, junto da comissão que passa a bater);
unificação do filtro de avaliações contratante × `EventClient` (mudaria a semântica de
`/clientes/avaliacoes` inteira); badge de "não lida".

**Verificação.** `specs/266-costuras-funil/verify_266.py` — 9/9 contra o `manto_local`, conferindo
por **conexão separada** (o autoflush esconde falta de commit — lição do hotfix 257). Na tela:
deep-link por URL colada, guarda de id inválido (zero chamadas a `/respostas/NaN`), travessias do
evento, card de avaliações preenchido e vazio, prefill do orçamento, e o card sumindo em
"Ver como CASTING". Mobile 375px sem rolagem horizontal.

**Correções de documentação viva feitas junto:** `docs/00` e `docs/04` apontavam o auto-vínculo para
`app/formularios/routes.py:246` (arquivo removido na fase 3 da remoção do Jinja) e falavam em **4
threads de background** quando há **7** (faltavam email-bounce/219, invite-reminders/231 e
backup-drive/264).

---

### 265 — Revisão dos vídeos NFC dentro de `/3d/tags` (assistir sem contar acesso)            (2026-08-28 · sem migration)

**Contexto.** O Artista 3D ficou responsável por revisar os vídeos anexados às tags (feature 261),
mas a única forma de assistir era abrir o link público `/nfc/<code>` — que incrementa
`access_count` e polui a métrica das clientes. Pior: o ERP não tinha player nenhum (o diálogo da
261 mostrava só nome de arquivo + data), e o único sinal de "tem vídeo" na tabela era o rótulo do
botão "Vídeo"/"Editar vídeo".

**O que mudou.** (a) **Endpoint espelho admin** `GET /api/3d/nfc/<tag_id>/entregas/<id>/media`
(`nfc_read.py`): mesmo `send_file(conditional=True, max_age=86400)` do público, gate
`require_3d_access`, busca por `tag_id`, serve **inclusive tag desativada** e **nunca toca
`access_count`** — o incremento mora só em `resolve_code`, que ele não chama. Sem `audit()`
(leitura), sem limiter próprio (autenticado). (b) **`/3d/tags` virou duas abas** (`?aba=videos` na
URL, padrão da `FigurinoProducaoListPage`): "Tags" (a tela de sempre + coluna "Vídeo" com badge
clicável) e **"Vídeos"** — KPIs (`DenseCard`: ativas/com/sem/nunca acessadas, calculados no
cliente), busca, cards com player agrupados por **evento (data desc) → clientes diretas →
estoque**, e a fila "Sem vídeo" (tags ativas sem vídeo, com "Enviar vídeo" direto). "Ver na
tabela" troca de aba com `scrollIntoView` + highlight `bg-gold-soft` efêmero (~2s, via `id` no
`<tr>` — `TableRow` não tem forwardRef). (c) **Player no `VideoDialog`** (`key={delivery.id}`
para remontar no Substituir) e **`ConfirmDialog` na remoção** — o `window.confirm` da 261 violava
o Princípio V. (d) `Tags3DPage.tsx` (626 linhas) foi fatiada: `AssociarDialog`, `VideoDialog`,
`GerarLoteForm`, `NfcVideoCard`, `NfcVideosPanel` e `helpers` agora moram em
`apps/internal/src/components/nfc/`; `adminNfcVideoUrl` em `lib/nfc.ts` é a fonte única da URL do
player interno.

**Regra de negócio.** Assistir/revisar por dentro NUNCA conta acesso — `access_count` segue
medindo só a cliente encostando o celular (resolve público). Tag desativada com vídeo continua
auditável por dentro (o público responde 404 genérico, SC-006 intacto). Nos KPIs, "com/sem vídeo"
contam só tags ativas.

**Pegadinhas.** (1) A numeração 263/264 já estava ocupada no histórico (endurecimento de
concorrência e pós-Railway) mesmo sem pasta em `specs/` — o próximo número livre se confere AQUI,
não em `specs/`. (2) `assetUrl()` devolve `string | undefined` (path vazio) — `adminNfcVideoUrl`
resolve com `?? ""`. (3) `preload="metadata"` é inegociável e no grid de cards vale N vezes
(incidente de 26/08). (4) O ffmpeg local (build LGPL) não tem libx264 — vídeo de teste se gera
com `libopenh264` (ou `.webm`/libvpx). (5) Verificação de contador exige leitura por app context
NOVO (sessão limpa), o padrão da casa desde a 257.

**Verificação.** `scripts/db/verify_265_nfc_revisao.py` (16/16 no `manto_local`): bytes idênticos
+ `Range`/206, contador intacto após GETs admin, 401/403, tag desativada (admin 200 × público
404), 404 de entrega alheia/inexistente, resolve público ainda incrementando, limpeza total. No
navegador (dev 5173+5000): navegação real das abas, players tocando pelo espelho (Network só
`/api/3d/nfc/...`, 206 de metadata), vídeo reproduzido e contador parado em 0, remoção via
ConfirmDialog, mobile em 1 coluna.

---

### 264 — Pos-suspensao do Railway: producao no Render, midias recuperadas, backup no Drive e upload de documento no portal            (2026-08-28 · sem migration)

**Contexto.** A conta do Railway foi suspensa em 28/08 ~00:00 ("ToS Violation"; appeal unico enviado, prazo 7 dias). No mesmo dia: producao reerguida no Render a partir do dump local de 27/08 (perda: o dia 27, re-digitado pela equipe), dominios app/portal/alo migrados (CNAME -> manto-frontend.onrender.com na Hostinger), e descoberto que os ARQUIVOS do volume nunca tiveram copia externa.

**Recuperacao de midia (automatica, no mesmo dia).** Catalogo: 2.578/2.938 re-baixados do WordPress antigo, que continua VIVO em mantoproducoes.com.br/wp-content (nunca apagar sem conferir). Figurinos: 557/621 (526 do disco local + 31 do Drive via pipeline Doc->PDF->fitz). Talentos: 723/724 pela planilha do Form (o Drive nunca foi apagado; casamento por CPF/nome, arquivos salvos com o uuid que o banco ja referenciava). Enviado tudo por SSH+tar ao disco do Render. Resta so o que depende do appeal: 120 imagens + ~240 personagens de catalogo, 64 figurinos, anexos financeiros (432), 3 videos NFC, acervo 3D. Listas e scripts em `recuperacao/` (fora do git? NAO — a pasta e local; scripts sao one-off).

**Backup automatico -> Google Drive (`app/backup_drive.py`).** Thread `_start_*` no proprio processo: pg_dump 2x/dia (05h/17h UTC) e tar.gz das midias 1x/dia (06h UTC) para um DRIVE COMPARTILHADO do Workspace (id em `instance/backup_drive_folder.txt` ou env `BACKUP_DRIVE_FOLDER_ID`; sem id = desligado com log). Conta de servico como Administrador de conteudo. PEGADINHA: conta de servico NAO tem mais cota no My Drive ("Service Accounts do not have storage quota") — pasta comum compartilhada FALHA; tem que ser Shared Drive. pg_dump existe no runtime python do Render. Retencao: 14 dumps / 2 pacotes de midia.

**Upload de documento no portal.** `POST /portal/profile/document` ganha `kind` ("cnh" default = contrato antigo; "doc" grava `doc_photo_path`), e a tela Fotos e Documentos ganha o card "Foto do documento (RG, CPF ou CNH)". Nasceu porque 42 talentos precisavam reenviar o documento e nao havia botao. Verificado em producao com talento descartavel (login + upload doc + upload cnh default + conferencia das DUAS colunas no banco).

**E-mail de recuperacao.** 42 talentos sem foto receberam pedido de atualizacao (31 na 1a leva com instrucao de responder com anexo — respostas devem ser processadas a mao; 11 na 2a leva ja com o botao novo). Remetente joao@, script `recuperacao/enviar_email_fotos.py`.

**Pegadinhas operacionais do Render (novas).** Deploy TROCA o container: mata processos nohup e limpa /tmp — backup de midia one-off morreu 2x por deploys no meio; rodadas longas so quando nao ha push na fila. SSH: `ssh <srv-id>@ssh.oregon.render.com` (chave da conta), disco em `/opt/render/project/src/instance`. Sessao SSH TEM as env vars do servico. `python3 script.py` fora do CWD nao poe o CWD no sys.path (3.11 safe-path) — usar PYTHONPATH.

### 263 — Incidente de lentidão + endurecimento (caiu, foi revertido, voltou em duas partes)            (2026-08-26 · sem migration)

> **STATUS FINAL: o endurecimento ESTÁ em produção**, em dois commits separados —
> `56bb1c4` (parte 1/2, código de aplicação) e `29788ee` (parte 2/2, infraestrutura), ambos com
> deploy verde. O caminho até aqui é a parte instrutiva: a primeira tentativa (`8008108`) juntava
> tudo num commit só, **derrubou a produção** (502 em toda a API por ~15 min, com o SPA
> carregando e nenhuma chamada funcionando) e foi revertida em `39f8cfc`.
>
> **Causa exata (log de deploy do Railway):**
> `gunicorn: error: unrecognized arguments: --access-log-format %(h)s %(m)s %(U)s %(s)s %(b)s %(D)s`
> — a flag não existe. Na fonte do gunicorn 23.0.0 ela é **`--access-logformat`**, sem hífen entre
> "log" e "format". A nomenclatura do próprio gunicorn é inconsistente (`--access-logfile` e
> `--access-logformat` sem hífen, mas `--max-requests-jitter` com). O gunicorn recusou os
> argumentos e nunca subiu; o healthcheck bateu por 4min51s e o Railway desistiu. No painel:
> **Initialization ✓ · Build ✓ · Deploy ✓ · Network › Healthcheck ✗** — build passando não diz
> nada sobre o processo subir.
>
> **A lição, que é o mais importante desta entrada:** o `startCommand` do gunicorn é a única
> parte do sistema que **não pode ser exercitada localmente** (gunicorn não roda no Windows).
> Validar JSON/TOML e conferir que as flags existem na versão certa **não** é o mesmo que ver o
> processo subir. Pior: como o serviço tem **volume**, o Railway não sobrepõe deploys — derruba o
> container antigo antes de subir o novo — e com `restartPolicyMaxRetries: 3` um start que falha
> deixa o serviço fora, em vez de manter a versão anterior. Mudança no `startCommand` vai
> **sozinha**, com os logs de *Deployments* abertos, fora do horário comercial.
>
> **O que ficou de ferramenta:** `scripts/validar_startcommand.py` usa o **parser real do
> gunicorn** aqui no Windows (stubs de `grp`/`pwd`/`fcntl` em `sys.modules` e de
> `os.geteuid`/`os.getegid`, que é o que impedia o import). Ele reproduz a falha localmente —
> recusa `--access-log-format`, aceita `--access-logformat` — e ainda confere que `railway.json`
> e `nixpacks.toml` estão idênticos e que o pool do SQLAlchemy cobre `threads + 6` por worker.
> **Rode-o antes de qualquer push que mexa no comando de start.** A lição maior: "não dá para
> testar aqui" quase sempre significa "ainda não achei como" — o gunicorn não *roda* no Windows,
> mas o parser dele, que é quem decide se um argumento existe, roda.

**O incidente.** Entre ~11:50 e ~11:56 de 26/08 a plataforma ficou "lenta e travada": p99 de
resposta em 20s, login devolvendo "Ocorreu um erro inesperado". O deploy das 11:56 (feature 262)
**não causou nem corrigiu** — o commit é posterior à janela; o que curou foi o *restart* que todo
deploy provoca. Assinatura das métricas do Railway: CPU **plana em ~0,05 vCPU**, memória subindo
em degraus de 800 MB a 1,00 GB sem voltar, **0,0% de erro** (nenhum 5xx), só **20 requisições em
15 min**, e um pico de **egresso de ~250 MB + ~100 MB** com ingresso plano.

**Causa raiz, em dois andares.**
- **Amplificador estrutural:** `--workers 3 --threads 4` = **12 requisições simultâneas no
  container inteiro**, réplica única, e — o ponto central — **nenhum prazo em lugar nenhum do
  caminho solta uma requisição presa**. O `--timeout 120` parece proteger mas não protege: com
  `worker-class gthread` o heartbeat sai da thread principal, não das de trabalho. O proxy Node
  (`frontend/server.js:98`) era criado sem `proxyTimeout`. Só o restart soltava.
- **O que encheu os slots:** transferências longas de arquivo grande servidas **pelo próprio
  Python** (`send_file`/`send_from_directory`), cada uma segurando uma thread do primeiro ao
  último byte, na velocidade da rede do espectador. Os 250 MB de egresso só podem ter saído dos
  endpoints de mídia: toda chamada externa do backend (Maps, Calendar, InfinitePay, ViaCEP) põe o
  servidor como *cliente* e apareceria como ingresso, que ficou plano.

**Por que 0% de erro com o site quebrado.** A frase "Ocorreu um erro inesperado" só nasce de
resposta não-2xx com corpo não-JSON (`frontend/packages/api-client/src/client.ts:75`) — ou seja,
do `502 Bad Gateway` em texto puro do proxy Node (`frontend/server.js:549`). O erro nasceu no
**serviço do frontend**, por isso o gráfico do backend marcou 0,0%.

**Candidato mais provável:** `/uploads/review/...` (Revisão de Mídia). O player
(`components/revisao/VideoPlayer.tsx`) renderizava `<video src>` **sem `preload`** — o default do
navegador é `auto`, então o arquivo inteiro baixava só de abrir a tela, sem ninguém dar play; e
o upload de lá aceita 512 MB, o dobro do teto do resto do sistema. O vídeo da tag NFC (feature
261) foi **descartado**: o espelho de produção não tem **nenhuma** entrega criada
(`SELECT count(*) FROM nfc_tag_deliveries` = 0).

**O que mudou.**
- `railway.json` + `nixpacks.toml`: `--threads 4` → **12** (36 slots), mais `--graceful-timeout
  120`, `--max-requests 800 --max-requests-jitter 100` (recicla worker) e **access log**
  (`%(b)s` bytes, `%(D)s` duração) — sem ele nenhuma requisição de produção era registrada, e é
  por isso que este diagnóstico não conseguiu nomear o endpoint culpado.
- `app/config.py`: `pool_size 10 + max_overflow 10` explícitos. **Obrigatório junto com o aumento
  de threads** — os defaults (5+10) não cobrem 12 threads de requisição + 6 de background por
  worker, e subir threads sem subir o pool criaria exaustão de pool onde não havia.
- `components/revisao/VideoPlayer.tsx`: `preload="metadata"`. Os outros players do sistema já
  tinham; só este faltava.
- `app/api/nfc_read.py`: `@limiter.limit("120 per minute")` (folgado de propósito — player pede
  muitos `Range` ao arrastar a barra) e `max_age=86400` (revisita vira 304 em vez de rebaixar).
- `app/maps.py`: `googlemaps.Client(timeout=10, retry_timeout=20)`. Nascia com `timeout=None`,
  que repassa `None` ao `requests` = **espera infinita** — reproduziria esta mesma assinatura sem
  envolver mídia nenhuma.
- `frontend/server.js`: `proxyTimeout` de 180s, **exceto** em rotas de mídia (`isMediaRequest`),
  que legitimamente levam minutos e não podem ser cortadas no meio.
- `app/__init__.py`: log `[slow]` para requisição acima de 5s (mede só processamento — a duração
  de um download só aparece no access log do gunicorn, os dois se complementam) e `/health`
  devolvendo `threads` e conexões do pool em uso.

**Pendências (não feitas aqui, por decisão).** Servir mídia grande por URL assinada em vez de
pelo Python é a correção definitiva e continua em aberto. As 6 threads de background sobem 3×
(uma por worker), incluindo a sync de 13 meses da agenda a cada 10 min. `review_ops._MAX_FILE`
segue em 512 MB, desalinhado dos 250 MB do resto (`app/constants.py:92`). `numReplicas: 2` foi
descartado de propósito: o `startCommand` roda `flask db upgrade`, e duas réplicas subindo juntas
disputariam a migration. SMTP continua sem timeout (`flask_mail`), e a cobrança de convites
envia e-mail em série dentro de transação aberta, numa janela (9h–20h) que contém o incidente.

### 262 — Deslocamento por conta da cliente na calculadora de orçamento            (working tree · 2026-08-26 · sem migration)

**Contexto.** Fora de São Paulo, o orçamento sempre embutia o transporte inteiro (veículo +
adicional por pessoa + adicional de show). Mas há eventos em que **a contratante assume o
deslocamento** — aí o veículo não pode ser cobrado, porém os adicionais da equipe (por estarem
fora de SP) continuam devidos. E a mensagem final precisava dizer de quem é a responsabilidade.
Decisões do dono (26/08): o adicional de show (>500 km ida+volta) **continua** no modo cliente
(só o veículo sai — flag `CLIENTE_INCLUI_ADICIONAL_SHOW` em `app/orcamento/transport.py`); e no
modo cliente os adicionais ficam **embutidos** no valor, **sem** linha "Logística e Transporte".

**O que mudou.**
- **Payload/snapshot/quote** ganham `deslocamento_responsavel: "manto"|"cliente"` ao lado de
  `fora_sp` (que continua booleano). Sem migração: `form_snapshot`/`result_snapshot` são JSON
  sem schema; **chave ausente = "manto"** (comportamento pré-feature) — cobre snapshots antigos
  e o EducaManto, que chama `calculate_quote` com `fora_sp=False` forçado.
- **`app/orcamento/transport.py`**: helper `aplicar_deslocamento_cliente(tb)` — zera
  `transporte`, recompõe `total = adicional_fora_sp + adicional_show`. Fonte única, reusada pelo
  cálculo e pelo prefill do calendário.
- **`app/orcamento/quote_ops.py`**: no modo cliente o `tb` ajustado entra nos `totals` mas NÃO
  em `transport_total` — por isso a mensagem não mostra o split Apresentação/Logística (os
  adicionais ficam dentro do valor). Memória de cálculo ganha a linha "Adicionais fora de SP …
  van/carro não incluído". Mensagem: frase no fim do bloco INVESTIMENTO — manto: "_Esse
  orçamento inclui deslocamento por responsabilidade da Manto Produções._" · cliente: "_O
  deslocamento é por conta da contratante._" · em SP: nada.
- **`app/orcamento/pdf.py`**: mesma frase após o bloco de valores (o PDF re-deriva o texto, não
  usa `message` — as duas superfícies precisam andar juntas).
- **`app/calendar/routes.py` `_build_orcamento_prefill`**: evento criado de um orçamento cliente
  grava `transport_value` só com os adicionais (o veículo nunca foi vendido).
- **`app/calendar/casting_ops.py`** (armadilha da feature 239): `_parcela_veiculo_do_orcamento`
  devolve `Decimal("0.00")` no modo cliente, e `valor_transporte_papel` agora curto-circuita em
  QUALQUER parcela não-None do orçamento — sem isso o zero caía no degrau 2 (estimativa por km)
  e pagava um motorista por uma viagem que a cliente provê.
- **Frontend (`apps/internal`)**: `OrcamentoCalculadoraPage` troca a checkbox "Evento Fora de
  São Paulo" por uma escolha em duas etapas: "Evento em São Paulo" × "Evento fora de São Paulo"
  e, fora de SP, "Por nossa conta" (padrão) × "Por conta da cliente" dentro do painel dourado
  (reclicar "fora" não descarta a escolha "cliente"); no modo cliente o painel vira "Adicionais —
  Fora de SP" e esconde tipo de transporte/carretinha/nº de carros (km + Maps + colaboradores
  ficam — o adicional por pessoa depende deles). `OrcamentoResultadoPage` omite o tile "Veículo"
  e mostra a nota "van/carro não incluído". Tipos em `lib/orcamento.ts`.

**Pegadinhas.**
- Personagem com transporte especial (ex.: Boneco Grande) continua alimentando
  `transport_total`, então um orçamento cliente com BGE ainda mostra "Logística e Transporte"
  (é rigging, não deslocamento de pessoas) — aceito de propósito.
- Entradas antigas com `fora_sp` ganham retroativamente a frase da Manto ao rebaixar o PDF —
  correto (o transporte estava embutido), mas é mudança visível.
- Bug pré-existente descoberto (fora do escopo, não corrigido aqui): PDF de orçamento cujo
  `client_name` tem emoji trava a resposta inteira (`Content-Disposition` não é latin-1 —
  `UnicodeEncodeError` no werkzeug; reproduzido com a entrada 1808 do espelho).

**Verificação**: `scripts/db/verify_deslocamento_cliente.py` — 29/29 no `manto_local` (frases e
ausência da linha de logística por modo, veículo zerado, MANTO−CLIENTE = veículo exato nas 4
durações, chave ausente ≡ manto byte a byte na mensagem, adicional de show mantido >500 km,
texto extraído dos PDFs cliente/manto/antigo). UI conferida no Browser pane: tri-state, painéis
por modo, recálculo ao vivo (queda exata do veículo), "Recalcular" de snapshot novo (cliente) e
pré-feature (cai em "nossa conta"), tela de resultado nos 3 casos. `npx tsc --noEmit` limpo.

### 261 — "Um vídeo especial para você": entregas anexadas à tag NFC            (em produção · 2026-08-24 · migration `e08e454c4780`)

**Contexto.** A tag NFC (feature 255) hoje é um "portal fechado" — identidade Manto + Instagram.
O dono quer subir, pela tela `/3d/tags`, um vídeo pessoal para uma luminária já entregue a uma
cliente específica: ela encosta o celular e vê o vídeo antes de rolar até o CTA. Arquitetura
pedida explicitamente pelo orquestrador: **tabela, não coluna** — a próxima "entrega" (foto com
link, por exemplo) não pode custar migração nova.

**O que mudou.**
- **Modelo novo** `nfc_tag_deliveries` (`app/models.py`): `tag_id` (FK `nfc_tags.id`,
  `ondelete=CASCADE`), `kind` (`String(20)`, só `"video"` hoje), `title` (nullable — `None` ⇒ a
  página usa a copy padrão), `file_path` (só o NOME do arquivo), `link_url` (nullable, gancho
  para entrega futura por link), `is_active`, `sort_order`. `is_active`/`sort_order` já preparam
  múltiplas entregas por tag; a regra de hoje (**1 vídeo ativo por tag**) mora só em
  `nfc_ops.add_delivery`, não no schema.
- **Storage fora de `/uploads`** (mesmo motivo da feature 205): `Config.NFC_MEDIA_FOLDER`
  (padrão `instance/nfc_media/`, env-overridable), irmã de `UPLOAD_FOLDER` — a rota
  `/uploads/<path>` exige login (`app/__init__.py:733`) e a página `/nfc/<code>` é pública, sem
  sessão. Nome no disco sempre `<uuid4>.<ext>` (nunca o nome original — path traversal). Extensão
  validada SEMPRE por `app.storage.extension_of` sobre o nome do arquivo, nunca `Content-Type`:
  `.mp4`/`.mov`/`.webm`/`.m4v` (`NFC_DELIVERY_VIDEO_EXTENSIONS`); limite 250 MB
  (`NFC_DELIVERY_VIDEO_MAX_BYTES`, espelha `VIRTUAL_VIDEO_MAX_BYTES` da 205).
- **`nfc_ops.py`**: `add_delivery` (salva o arquivo streaming com o mesmo padrão de
  `virtuais_ops.salvar_video_entrega` — só cria a linha depois do arquivo gravado por inteiro e
  não-vazio no disco; se já existe entrega ativa do mesmo `kind`, apaga arquivo + linha antigos
  antes de criar a nova) e `remove_delivery` (apaga linha + arquivo). `resolve_code` ganhou
  `deliveries: [{kind, title, media_url}]` nos DOIS ramos (tag ativa e o payload genérico) — a
  simetria SC-006 da 255 exige que `deliveries: []` apareça em ambos, senão o campo sozinho já
  vazaria se o código existe. `serialize_tag` ganhou `video_delivery` para a tela interna.
- **API**: `POST`/`DELETE /api/3d/nfc/<tag_id>/entregas[/<id>]` (mesmo gate `require_3d_access`
  da 255) e `GET /api/nfc/<code>/entregas/<id>/media` **público**, espelhando
  `GET /api/virtuais/pedidos/<token>/video` da 205 — `send_file(conditional=True)` para suporte a
  `Range`/`206` (essencial pro vídeo tocar no celular sem baixar tudo de uma vez). Código errado,
  tag desativada, entrega de outra tag e entrega inativa devolvem o MESMO 404 genérico.
- **Front público** (`NfcPage.tsx`): quando há entrega de vídeo, o parágrafo placeholder dá lugar
  a um card arredondado (paleta `lamp`/`gold` já existente no tema, zero cor nova) com o título
  da entrega (fallback "Um vídeo especial para você") e um `<video controls playsInline
  preload="metadata">`, na mesma coreografia de fases (`enter()`, `useReducedMotion`) das linhas
  ao redor. Sem vídeo, a página fica exatamente como na 255.
- **Front interno** (`Tags3DPage.tsx`): nova ação "Vídeo" por linha, abre um `Dialog` — sem vídeo,
  input de arquivo oculto (mesmo padrão do seletor da `FilaProducaoMidiaPage`, feature 205) +
  título opcional; com vídeo, nome/data + Substituir/Remover (`window.confirm`). O diálogo lê a
  tag da **lista viva** (`tags.find(id)`, não uma cópia local) para refletir o novo estado sem
  fechar e reabrir depois de cada mutação.

**Pegadinha encontrada (só no script de verificação, não no código da feature).** No Windows, ler
o arquivo recém-gravado (`open().read()` sem `with`, ou uma resposta de `GET` da mídia ainda
referenciada) deixa um lock passageiro no arquivo — a SUBSTITUIÇÃO de vídeo (que apaga o antigo)
tropeçava em `WinError 32` até o script fechar as respostas HTTP e usar `with open(...)`. Em
produção (Linux, gunicorn) esse lock não existe; e o código de produção já tolera a falha de
remoção (loga e segue — mesmo padrão de `virtuais_ops._remover_arquivo`), então nunca haveria
crash, só um arquivo órfão que o próximo `add_delivery` bem-sucedido substituiria mesmo assim.

**Verificação**: `scripts/db/verify_261_nfc_entregas.py` — 24/24 no `manto_local`: upload válido,
`GET /api/nfc/<code>` com `media_url`, 200 com conteúdo íntegro + 206 sob `Range`, simetria
SC-006 (código inexistente × tag desativada, inclusive na mídia), extensão proibida → 400,
substituição apaga o vídeo anterior (linha e arquivo), DELETE remove os dois. `npx tsc --noEmit`
limpo em `apps/internal` e `apps/public`.

### 260 — Nova etapa "Pronto" no painel de marketing                                                (em produção · 2026-08-24 · sem migration)

**Contexto.** O funil do Kanban de marketing era: Ideia → Produção → Revisão → Agendado →
Publicado. Revisão marca "material aprovado pela equipe de conteúdo"; Agendado era "vai ao ar no
dia/hora X". A lacuna: entre "tá tudo pronto" e "vai sair" precisa de um status intermediário,
porque o material chega pronto DIAS antes de sair (conforme a semana de conteúdo planejada).

**Solução.** Novo status "Pronto" (label "Pronto", emoji ✅, tom green no badge) entre Revisão e
Agendado. Material aprovado sai de Revisão para Pronto (propósito: está tudo bem, pronto pra ir
ao ar assim que vier a hora); depois vai para Agendado (propósito: foi agendado, esperando a data).
O Kanban ganha uma sexta coluna; não precisa de migration (coluna `status` é `VARCHAR(20)` sem
constraint de enum).

**Superfícies.**
- Backend `app/constants.py`: nova constante `MARKETING_STATUS_PRONTO = "pronto"` e entrada na lista
  `MARKETING_STATUSES` (ordem: ideia, producao, revisao, **pronto**, agendado, publicado).
  `app/models.py`: docstring do modelo atualizada. Validação em `marketing_ops.py` já aplica via
  lista — não precisa tocar na lógica.
- Frontend `frontend/apps/internal/src/lib/marketing.ts` — fonte única: type `MarketingStatus`
  (union), array `MARKETING_STATUSES`, records de labels, tones (green para contrastar) e icons.
  Kanban itera sobre `MARKETING_STATUSES` — coluna entra automaticamente.
- Tela `/marketing/painel` exibe novo status no Dialog de edição (`<select>` nativo, 6 options).
- API: `GET /api/marketing/posts` devolve a lista atualizada no campo `statuses`.

**Verificação.** `tsc --noEmit` limpo em `frontend/apps/internal`; `verify_204_marketing.py` lista
atualizada (ordem dos status conferida); backend valida novo status automaticamente (nenhuma
validação hardcoded).

**Pegadinhas.** Nenhuma — é um status novo no meio de uma lista flexível, sem constraint no banco.

### 259-portal-reset-sem-senha — "Esqueci minha senha" também para quem nunca criou senha (2026-08-24)

**Migration**: nenhuma. **Achado real, com dados de produção**: a maquiadora Iara (talent 139,
`password_hash` NULL) clica "Esqueci minha senha" no Portal do Artista, a tela responde "se os
dados conferem, enviamos o link", e nenhum e-mail sai. Há **119 talentos ativos** sem senha no
mesmo buraco.

**Causa**: `request_password_reset` (`app/talent_portal/portal_account_ops.py`) exigia
`talent.password_hash` truthy na condição de "matches" — quem nunca passou pelo fluxo de
Primeiro Acesso (ou nunca precisou, por ser talento antigo importado sem senha) caía num
`return` silencioso antes de gerar o token, sem log nem erro visível.

**Decisão**: remover a exigência de senha prévia da condição de match, mantendo todo o resto
igual — talento encontrado por `find_talent_by_login`, `email_contact` presente, e-mail digitado
batendo (`strip().lower()`) e a resposta HTTP idêntica em todos os casos (anti-enumeração, por
design). Isso funciona porque `reset_password_with_token` já define a senha e zera
`must_change_password` — na prática, o link de reset também serve como "definir a primeira
senha". **Primeiro Acesso continua existindo** como caminho paralelo (mensagem de erro em
`start_first_access` não mudou: "Este CPF já possui senha. Use a opção 'Esqueci minha senha'"
segue certa, pois só dispara quando `password_hash` já existe).

**Verificação**: `scripts/db/verify_259_portal_reset_sem_senha.py` (gitignored, não versionado)
contra `manto_local` — 15/15 checks: (a) sem senha + e-mail certo grava token (conferido por
conexão SQL separada da sessão do ORM, para não ser enganado por autoflush), (b) sem senha +
e-mail errado não grava nada, (c) com senha + e-mail certo continua funcionando (regressão), (d)
CPF inexistente devolve a mesma resposta 200 genérica dos demais casos, e o reset ponta-a-ponta
(token → definir senha → login → `must_change_password=False` → token invalidado).

### 258-cliente-manual — cadastrar cliente pela tela de Clientes (2026-08-21)

**Migration**: nenhuma. **Pedido**: "na tela do comercial das clientes preciso que seja possível
adicionar uma cliente manualmente".

A base só crescia por caminhos automáticos (Kommo, formulários) e pelo cadastro rápido de dentro
do formulário de evento — quem estava na tela de Clientes precisava abrir um evento para criar
uma ficha. Agora há o botão **"Nova cliente"** no cabeçalho e no estado vazio da busca.

**Decisões**:
- Reusa `POST /api/clientes/quick-create` (feature 165) em vez de endpoint novo: mesmo gate
  (`COMERCIAL`/`FINANCEIRO`/`SUPERADMIN`) e mesma regra de **telefone único**.
- Telefone repetido **não duplica**: o servidor devolve a ficha existente (`reused: true`) e o
  diálogo avisa com atalho para abri-la. E **não sobrescreve** o que já estava lá — cadastro
  rápido não pode apagar CPF/nome já conferidos por alguém.
- `quick_create_client` ganhou `cpf`/`cnpj`/`address` opcionais (só valem na criação): quem
  cadastra pela tela de Clientes costuma estar com o contrato ou a nota na mão.
- `useQuickCreateClient` passou a invalidar `clientes-list`/`clientes-metricas`/`clientes-search`
  — cadastro que não aparece na lista parece que não salvou. Reaproveitamento não invalida nada.

**Pegadinha encontrada**: o primeiro verify falhou por expectativa **minha** errada — o telefone
é normalizado com DDI (`11988880001` → `5511988880001`, regra do `normalize_phone`), o código
estava certo.

**Verificação**: `specs/258-cliente-manual/verify_258.py` — 7/7 no `manto_local`; e o fluxo
conferido na tela (validação, cadastro aparecendo na lista sem F5, aviso de telefone repetido).

### 257-hotfix-anexos-persistencia — o comprovante aparecia e sumia no refresh (2026-08-21)

**Migration**: nenhuma. **Relato do dono**: "ao anexar comprovantes na página do evento, na parte
comercial, quando dá refresh o comprovante some."

**Causa raiz**: `POST /api/events/<id>/payments` (e mais quatro da mesma família, feature 153)
chamavam os helpers `_add_*_record` de `app/calendar/routes.py`, que só fazem `db.session.add`.
Quem commitava era o **dispatcher do Jinja** (`_handle_add_payment` termina em
`db.session.commit()`); ao extrair a lógica para a API, o commit ficou para trás. O `PATCH` e o
`DELETE` dos mesmos recursos sempre commitaram — por isso editar e excluir funcionavam e ninguém
suspeitou do POST.

**Por que enganava**: o serializador da resposta consulta `EventPayment` na **mesma sessão**. O
autoflush do SQLAlchemy grava o INSERT pendente antes da consulta, então o JSON de resposta traz
o comprovante e a tela o desenha. No fim do request a sessão é descartada e o INSERT é desfeito.
Aparece e some — exatamente o relato.

**Escopo confirmado por HTTP real** (todos 2xx, nada gravado): comprovante de pagamento,
contrato, reembolso, nota fiscal e `POST /reimbursements/<id>/collect`.

**Correção**: `db.session.commit()` nos cinco endpoints (`app/api/agenda_write.py`).

**Recuperação**: o arquivo é salvo no volume **antes** do INSERT, então os anexos do período
ficaram órfãos (bytes intactos, sem linha). Endpoint novo — somente leitura, token do auditor —
`GET /api/audit-agent/<token>/orphan-attachments` lista os arquivos sem dono com data de envio
(carimbo do nome), tamanho e eventos candidatos (mexidos na mesma hora / com saldo em aberto por
perto); `specs/257-hotfix-anexos-persistencia/recuperar_anexos_orfaos.py` monta o relatório para
conferência humana. Nada é re-vinculado automaticamente.

**Pegadinhas encontradas**:
- **Um verify que confere pela sessão do Flask passa mesmo com o bug** (autoflush). A checagem
  tem de ser por conexão separada — foi o que quase escondeu o defeito no diagnóstico: a primeira
  varredura com `test_client` deu "tudo ok" porque um request posterior que commitava arrastava
  junto os INSERTs pendentes dos anteriores (mesma sessão compartilhada com o script).
- `secure_filename` come os `__` do prefixo de teste ao salvar (`__v257_c.png` → `v257_c.png`);
  limpeza de arquivos de verify precisa procurar pelo miolo.

**Pendência conhecida**: o handler Jinja gravava um `EventLog` por anexo ("Adicionou pagamento
recebido de R$ X") e a API não grava — o histórico do evento perde esse rastro. Item separado.

### 256-auditor-marketing — auditor de marketing semanal + mensuração no ERP (2026-08-21)

**Migration**: `c4d1e7b2a9f3` (aditiva): tabelas `marketing_agent_runs`, `marketing_import_files`
(`sha256` único), `marketing_post_metrics` (única por plataforma+post+`snapshot_date` — post é
FOTOGRAFIA, o export traz acumulados), `marketing_campaign_metrics` (única por
plataforma+campanha+período; `is_daily`), `marketing_account_metrics` (plataforma+dia),
`marketing_ad_spend_batches` (única por plataforma+`month_ref`; 1:1 com `special_expenses`) e
`marketing_ad_spend_lines`; colunas `marketing_posts.permalink` e
`clients.lead_origin/utm_source/utm_medium/utm_campaign`.

**Motivação**: Instagram, Meta Ads e Google Ads rodavam sem ninguém medir; o dono queria uma
auditoria semanal sem gastar API. Molde operacional do auditor financeiro (221): scheduled task
`auditoria-marketing-semanal` (segunda 06:30) → `scripts/marketing/` (collect → publish → checks
→ report) → e-mail. Decisões do dono (20/08): entrada = pasta local; canais Google Ads + Meta
Ads + Instagram orgânico; e-mail **e** tela; gasto de anúncios do cartão pessoal vai
**automaticamente** para reembolso com detalhe por campanha; gasto nasce **pendente**; reembolso
**dia 10**; manchete = **leads para o comercial**.

**Regras de negócio**:
- A rotina fala com o ERP **só por HTTP** (`/api/marketing-agent/<token>/{context,run,report}`,
  env `MARKETING_AGENT_TOKEN`, 404 sem env/token errado); diferente da 221, não lê banco nenhum.
- Única escrita além do histórico: Gasto Extra categoria Marketing, `disbursement_type=reembolso`
  ao titular (`card_holder_email` do `config.py`, validado como usuário interno ativo), status
  pendente, **sem comprovante** (`create_expense(..., require_receipt=False)` — parâmetro novo;
  a fatura do cartão é anexada depois). **Um por plataforma × mês civil**: atualiza valor e
  linhas enquanto pendente; aprovado/rejeitado ⇒ `frozen_at` e a diferença vira achado
  `gasto_divergente` (tolerância R$ 0,01). Gasto manual no mês com a plataforma no nome ⇒ não
  cria (`skipped_manual`). Moeda ≠ BRL ⇒ métricas gravadas, reembolso não.
- Sobreposição diário × agregado na mesma campanha: só as diárias contam; achado
  `periodo_sobreposto`.
- Vínculo post ↔ card: permalink normalizado > data+plataforma (só quando há **um** card e **um**
  post naquele dia) > nenhum (com candidatos); preencher o link depois revincula na rodada
  seguinte; o vínculo nunca piora.
- `POST /run` idempotente por `run_id` (replay devolve `result_json`); arquivo por `sha256`;
  `mode=local` só com `FLASK_ENV=development`.
- Importador do Kommo passa a guardar origem e utms ("mais recente sobrescreve"); atribuição
  casa `utm_campaign` normalizado com o nome da campanha.
- Gráficos do e-mail em HTML/CSS (Gmail não renderiza SVG embutido); na tela, SVG próprio em
  `components/charts/` (um eixo por gráfico; funil de unidades mistas vira tiles com a taxa).

**Pegadinhas encontradas**:
- `flask db downgrade -1` não existe no Flask-Migrate daqui — use a revisão explícita.
- Console do Windows em cp1252 quebra `print` com "↔"/acentos nos scripts de verificação:
  `sys.stdout.reconfigure(encoding="utf-8")`.
- O upsert das métricas "adota" a linha para a rodada que a regravou (`run_id`); a limpeza do
  verify por `run_id` de teste apaga métricas que uma rodada local anterior tinha gravado com as
  mesmas chaves — inofensivo no `manto_local`, mas explica "tela zerada depois do verify".
- Arquivo já lido (sha256) é `skipped_duplicate` no agente **e** no servidor; para repetir uma
  rodada local, apague `scripts/marketing/data/marketing_store_local.sqlite`.

**Ativação em produção**: deploy + env `MARKETING_AGENT_TOKEN` no Railway com o valor de
`.marketing-agent-token` (raiz, gitignored). Sem o env os endpoints respondem 404. Verificação:
`specs/256-auditor-marketing/verify_256.py` — 12/12 no `manto_local`.

### 255 — Tags NFC nas luminárias: a URL eterna e o Nº que a equipe anota na tagzinha            (branch · 2026-08-20 · migrations `a7e2f94c1d58` + `b3f8d27a9e14`)

*(2ª rodada, mesmo dia, antes do merge: (a) `nfc_tags.client_id` — a luminária também vai para
**cliente em potencial** via campanha de marketing, sem show nenhum; a equipe cadastra a pessoa
em Clientes e vincula direto na tag; precedência: cliente direta → contratante do evento;
(b) página pública redesenhada como retrato da peça física — céu noturno, nuvens e a estrela
"Magia de Sonhar" **acendendo** como a lâmpada real, com as cores da peça como tokens `lamp.*`
no tema do app público.)*

**Contexto.** Todo show entrega um presente 3D; o produto virou uma luminária de marca própria
com tag NFC embutida. A cliente encosta o celular e abre uma página da Manto — hoje um "portal
fechado" (boas-vindas + Instagram), amanhã campanhas segmentadas, descontos e as fotos do evento
dela. Feature desenhada em conversa com o dono do produto; decisões registradas na spec
(`specs/255-tags-nfc/`).

**A decisão que rege tudo**: a URL gravada na tag física é **imutável e eterna** — grava uma
vez, trava a tag, e TODO o conteúdo é decidido pelo servidor a cada acesso. Por isso:
- `nfc_tags.code` nunca muda; linha nunca é apagada (não existe DELETE em camada nenhuma; só
  `is_active`). Evento apagado → `event_id` vira NULL (`ondelete=SET NULL`), a página nunca quebra.
- O payload público já traz `campaign: null` — o gancho para o sistema futuro de campanhas sem
  regravar nenhuma tag entregue.
- Até o link do Instagram viaja no payload (`MANTO_INSTAGRAM_URL`), não no bundle.

**Regras de negócio principais.**
- **Uma tag = uma unidade física.** Código `<prefixo>-<sufixo>`: prefixo por produto
  (`acervo_3d_items.nfc_prefix`, ex. `01` = luminária v1 — decisão do usuário para organização
  humana), sufixo de 6 chars via `secrets` de alfabeto sem ambiguidade (31⁶ ≈ 887M por prefixo).
  **Nunca sequencial na URL**: a página terá conteúdo pessoal; código adivinhável era o risco
  nº 1 (uma cliente abriria a página da outra trocando o final).
- **`sequence` (pedido do usuário no meio do plan)**: numeração humana POR ITEM (nº 1, 2, 3…),
  única em `(item_id, sequence)` — é o rótulo que a equipe anota fisicamente na tagzinha ao
  gravar em lote, para depois alocar "nº X → cliente Y" sem depender do código aleatório.
- **Geração automática**: `add_event_gift`/`update_event_gift` chamam
  `nfc_ops.sync_event_gift_tags(event, item)` NA MESMA transação. Alvo = soma das `quantity`
  dos presentes do par `(evento, item)` — por par, e não por linha de presente, para sobreviver
  a presente deletado/recriado e a dois presentes do mesmo item. Cria só a diferença positiva;
  **reduzir/remover nunca apaga** (a tag física pode já existir no mundo).
- **Privacidade por indistinguibilidade**: `GET /api/nfc/<code>` responde **sempre 200 com o
  mesmo shape** — código inexistente e tag desativada são idênticos (`product: null`). Nada de
  404. Contadores de acesso são melhor-esforço (falha loga e não derruba a página).

**Superfícies.** Pública `/nfc/<code>` na raiz do domínio pelo mecanismo do `/cadastro`
(`NFC_PREFIX` no `frontend/server.js`, `isRootSurface` no `App.tsx` da vitrine) — portal
dourado sobre roxo profundo, Framer Motion com `useReducedMotion`, CTA só renderiza com a URL
na mão. ERP `/3d/tags` — Nº em destaque, lote, vínculo de evento via busca da agenda
(`useAgendaSearch`), copiar link, desativar/reativar; **sem excluir**. Campo "Prefixo NFC" no
formulário do Acervo.

**Pegadinhas encontradas.**
- O espelho `manto_local` estava um migration atrás do repo (`e2d8ca4b3071` × `f3a9c15d8b42`):
  o `db upgrade` local aplicou a da 254 junto — reforça a rotina de conferir `db current` antes
  de validar migration nova.
- Seed de teste de `CalendarEvent` exige `google_event_id` (NOT NULL/UNIQUE) e o de peça do
  Acervo exige ≥1 `Acervo3DFile` — sem o arquivo, o PATCH do Acervo devolve 400 por regra de
  negócio antiga e parece bug da feature nova.
- Verificação de UI com o Browser pane oculto: transições de saída congelam (dropdown do
  `Combobox` "fica aberto" cobrindo o rodapé do Dialog e engole cliques por coordenada) e a
  árvore de acessibilidade trunca — parecia bug da tela, era artefato já documentado na memória
  do projeto. O caminho de dados foi provado por `specs/255-tags-nfc/verify_255.py` (34/34).
- A foto do item vem do banco espelhado mas o ARQUIVO não existe em `instance/uploads/` local →
  a página pública ganhou fallback de `onError` na imagem (brilho genérico no lugar do ícone de
  imagem quebrada) — resiliência que vale também em produção.

*(As 12 entradas mais recentes. As anteriores estão em `docs/historico/` — ver índice acima.)*

### 254 — Vídeo da Revisão sem sumiço, catálogo↔ficha nas duas mãos, e a corrida do sync            (branch · 2026-08-20 · sem migration)

**Motivação.** Três melhorias pedidas pelo dono no mesmo dia, mais um incidente real: (a) "não
está sendo possível anexar o vídeo para revisão"; (b/c) o vínculo ficha↔catálogo precisava
funcionar nas duas direções e a busca "parecia bem errada"; e (d) a vendedora recebeu "Ocorreu um
erro inesperado" criando um evento CORP às 12:08 — DEPOIS do fim da tempestade de deploys da
remoção do Jinja, o que derrubou a explicação de janela de deploy para o caso.

**a) Revisão de mídia.** O vídeo nunca "falhava": ele era rejeitado (extensão fora da lista dos
formatos que o navegador reproduz, ou >512 MB) e a rejeição morria em silêncio em três lugares —
a página de criação navegava descartando `errors`; a página do espaço não tinha `onError` nem
indicador de envio (minutos de upload sem nenhum sinal); e o 413 do teto global respondia HTML
cru, que o cliente traduz para a mensagem genérica. Correções: validação no cliente ANTES do
envio (espelho de `review_ops._MEDIA_EXTS` + 512 MB), upload por `XMLHttpRequest` com barra de
progresso real (fetch não expõe progresso de envio) nas três superfícies, rejeições da criação
viajam via `state` da navegação e viram aviso persistente no espaço, `accept=` com extensões
explícitas, e handlers globais 403/404/500/413 respondendo o envelope JSON em `/api/*` — a
lacuna que transformava qualquer 500 num "inesperado" sem rastro.

**b) Busca de personagem do catálogo.** A lista mostrava só o nome — cinco "Homem-Aranha"
idênticos, um por produto — e, na edição da ficha, personagens já vinculados a OUTRA ficha eram
selecionáveis: escolher um roubava o vínculo em silêncio. Agora toda linha mostra
"Personagem — Produto", a busca casa também com o produto, e personagem com ficha aparece
apagado com "já tem ficha" (`disabledCharacterIds` no `CharacterAutocomplete`) em vez de sumir
ou ser roubável. O casting de eventos herda o contexto do produto sem mudar de comportamento.

**c) Criar produto do catálogo.** O painel de Personagens (elenco, vínculo personagem→ficha,
ficha própria do avulso) só existe na edição — toda mutação dele precisa do id. Criar mandava
para a LISTA; agora aterrissa em `/admin/catalogo/<id>/editar` com aviso apontando o painel.
Pegadinha de Router: `/novo` e `/:id/editar` usam o mesmo elemento — o componente NÃO remonta,
então o aviso é derivado de `location.state` a cada render (um `useState` inicial congelava).

**d) O erro das 12:08 — RESOLVIDO pelo log do Railway (e uma corrida de brinde).** O log cravou
as duas causas reais, nenhuma reproduzível com payload "bem-comportado":

1. **Criar evento**: `StringDataRightTruncation` — o título da casa lista o elenco inteiro
   ("(CORP) SOLDADO 1 BONECO + SOLDADO 2 BONECO + PINGUINO + …") e passa de 200 chars;
   `calendar_events.title` era `VARCHAR(200)`. O estouro acontecia DEPOIS do insert no Google:
   cada tentativa deixou um órfão no Google Calendar (4 tentativas 12:04–12:19). Migration
   `f3a9c15d8b42` alarga título/location/`audit_logs.entity_name`/`commission_payments.event_title`
   para 500 (as cópias vão juntas, senão o estouro só muda de endereço), e `_validate_event_core`
   barra título >480 com erro de campo ANTES do Google — sem órfão nunca mais.
2. **Calculadora** (o "não pode ser calculado" de dias): `IndexError` em `quote_ops:202` —
   `get_especial_prices` devolvia default de **3 itens** para personagem ausente da tabela;
   recalcular orçamento antigo cujo personagem foi removido derrubava o cálculo inteiro. Agora
   os defaults têm 4 itens com `_ensure4` (normaliza tabela legada também) e o `calculate_quote`
   responde 400 amigável: "o personagem X não está mais na tabela — remova-o ou recadastre".

A corrida com o auto-sync (importa evento do Google sem linha local ANTES do commit de quem está
criando → unicidade de `google_event_id` estoura) é real mas não foi o que mordeu — ficou
corrigida mesmo assim (evento do Google com <5 min e sem linha local espera o ciclo seguinte).
Os handlers novos de (a) garantem que qualquer próximo 500 venha com mensagem e rastro.

**Verificação.** `tsc` limpo; `ruff F821` limpo; diagnóstico in-process da Revisão (rejeição,
413 JSON, upload válido listado); e2e no navegador contra `manto_local` (mkv barrado na hora,
mp4/mov criados; busca "aranha" com produto e badge; criar produto aterrissa na edição com
painel); janela de graça do sync testada contra cópia de produção (1 min não importa, 10 min
importa). Ferramenta nova em `scripts/db/`: `diag_20260820_restore.py` restaura o dump noturno
de produção num banco descartável — foi o que permitiu testar o fluxo da vendedora com os dados
reais dela.

### 250, 251 e 252 — A régua de comissão sai do Jinja e as coleções comerciais ganham API            (branch · 2026-08-20 · sem migration)

**250 — o pré-requisito mais perigoso da fase 6.** `app/api/financeiro_read.py`, que alimenta o
DRE, o pipeline de vendas e a planilha de pagamentos do React, importava `_event_commission`,
`_event_cost`, `_group_cost`, `_get_commission_rate` e `_resync_pending_commissions` de dentro do
blueprint Jinja. Apagar aquele arquivo derrubaria o financeiro inteiro da plataforma nova.

230 linhas foram para `app/financeiro/comissoes_ops.py` — nove ramos de decisão até o valor final:
Loja Virtual não comissiona; o beneficiário pode ser o responsável EducaManto em vez do vendedor;
EducaManto calcula sobre o **lucro** (venda − BV − cachês) e o resto sobre a venda; BV sempre sai
da base; evento cancelado não comissiona; líder de grupo agrega o custo dos satélites; e comissão
já paga nunca é reescrita.

**O recorte por intervalo levou junto 4 coisas de camada de rota** (`_has_role`,
`require_financeiro`, `_is_educamanto_responsavel` sem argumento, `require_vendas`) — todas
dependem de `current_user`. Foram devolvidas. Quem apontou foi o `ruff --select F821`.

> **Verificação à altura do que o código decide:** comissão, custo, custo de grupo e taxa
> calculados para os **450 eventos** do espelho antes (worktree do `main`) e depois, comparados
> item a item — **zero divergências**. Nenhum vendedor recebe um centavo diferente.

**251 e 252 — as coleções comerciais ganham API.** O levantamento das rotas mostrou que existia
`POST` para contrato, nota e pagamento, mas **nada** para acréscimo e parcela — elas só podiam ser
escritas pelo formulário Jinja. Agora: `PUT /acrescimos`, `PUT /parcelas` (corpo é a lista inteira;
`{"items": []}` apaga, corpo sem `items` é 400 para requisição malformada nunca virar "apague
tudo") e `PATCH`/`DELETE` de nota fiscal por id. Todas herdam as regras já testadas de
`comercial_ops` e recusam satélite com 409 + `leader_id`.

Duas decisões que ficaram no código: `PATCH` de nota sem `file` **preserva** o anexo (é edição de
valor/data), e `DELETE` **não apaga o arquivo do disco** — nota fiscal é documento contábil.

**O teste pegou um erro dele mesmo:** mandar `"1500,00"` faz o valor virar `None` em silêncio. Não
é defeito — `_decimal_from_form` recebe número puro de propósito (BRL formatado é só exibição, e
`"1.234,56"` é convenção do Jinja). Ficou comentado no teste.

**Medição que corrige o plano:** depois de limpar o financeiro, `calendar/routes.py` ainda exporta
**47 símbolos distintos em 86 pontos de import** para 13 módulos vivos. A maioria não é view — é
criação e validação de evento, consulta de mês, parsing de título, registros de pagamento e
contrato. Aquele arquivo virou uma **biblioteca com views penduradas**: apagar as views não o
apaga. O item 5 da fase 6 é uma sequência de extrações, não um lote de deleção.

**Verificação.** `verify_251` 18/18 (novo), `verify_249` 17/17, `verify_246` 22/22, `verify_206`
20/20, `check_url_for_orfaos` limpo, ruff 60 → 60. `financeiro/routes.py`: 1.736 → 1.507 linhas.

### 248 e 249 — Comissão sincroniza pela API, e o núcleo comercial sai do formulário            (branch · 2026-08-20 · sem migration)

**248 — a comissão não acompanhava a edição pela tela nova.**
`event_ops.update_event_comercial` grava `sale_value`, `seller_id` e `commission_rate` — os três
insumos da comissão — e **nunca tocava em `CommissionPayment`**. O gêmeo Jinja sincronizava, então
a mesma edição dava resultado diferente conforme a tela usada, e a nova era a errada. Provado antes
do conserto: venda de R$ 5.000 com vendedor comissionado gerava zero linhas.

**O estrago real era pequeno, e isto importa registrar** para ninguém procurar um rombo que não
existe: `_resync_pending_commissions()` roda a cada abertura da tela de comissões ou de pagamentos
(`api/financeiro_read.py:566` e `:670`) e recalcula **toda** linha *a pagar*. A auditoria do espelho
achou **zero** linhas `a_pagar` divergentes. As 6 divergências existentes são todas `pago` ou
`cancelado` — congeladas de propósito, porque histórico do que foi pago não acompanha recálculo.

**O buraco que sobrava:** o resync só percorre linhas que já existem. Venda que nunca gerou linha
nunca ganhava uma — são 3 eventos no espelho (`69`, `62`, `203`, R$ 12.355 somados, todos sem
`sale_date`). **Não foram tocados:** comissão retroativa é decisão do dono. Ver §7.3b do plano.

A correção injeta `sincronizar_comissao` em `update_event_comercial`, mesmo arranjo do `group_ops` —
o domínio da agenda não deve puxar a régua de comissão de 9 ramos do financeiro, e
`financeiro/routes.py` morre na fase 6.

**249 — as três coleções comerciais saem do formulário.** Acréscimos, notas fiscais e parcelas
eram escritos **só** em `_handle_update_comercial`, lidos linha a linha
(`request.form.getlist("acrescimo_bv_recipient[]")`, arquivo por linha em `nf_file__<key>`). Não
existiam para a plataforma React. Agora vivem em `app/calendar/comercial_ops.py`, com contrato de
lista de dicionários; o Jinja traduz e delega.

**Quatro regras que a tradução podia perder em silêncio — todas com teste:**

1. **Lista ausente ≠ lista vazia.** `None` é "não mexa", `[]` é "apague tudo". No formulário era
   `if _acr_tipos:` — sem a distinção, salvar outra parte da aba apagaria todos os acréscimos.
2. **BV já pago continua pago.** A gravação apaga e recria, então o status é resgatado por
   `(recebedor, pix)`. Sem isso, salvar a aba "despaga" alguém que já recebeu dinheiro.
3. **Acréscimo percentual congela em reais** sobre a venda do momento do save.
4. *(achada escrevendo o teste)* **Anexar arquivo emite a nota, mas `issued_at` só é carimbado na
   transição** — salvar de novo com o mesmo arquivo não reescreve a data de emissão.

**Verificação.** `verify_249_comercial_ops.py` 17/17 e o probe da comissão (R$ 5.000 → R$ 500;
editar para R$ 2.500 → R$ 250), ambos contra o espelho. `verify_206` 20/20, `verify_246` 22/22,
`check_url_for_orfaos` limpo, ruff 60 → 60. `calendar/routes.py`: 3.720 → 3.662 linhas.

### 246 e 247 — Agrupar e desagrupar eventos na plataforma nova            (branch · 2026-08-19 · sem migration)

**Motivação.** Agrupar evento só existia na tela Jinja, que a fase 6 vai apagar. O dono confirmou
que é "importantíssimo". E a ausência dela na plataforma nova já causava **dois defeitos em
produção**, encontrados na apuração: era impossível cancelar um evento principal pela interface
nova (a mensagem mandava desagrupar antes, e desagrupar não existia — beco sem saída), e
`PATCH /api/events/<id>/comercial` **aceitava gravar venda num satélite**, valor que entrava no
banco e sumia de todos os relatórios, porque o financeiro pula satélites de propósito.

**Núcleo.** `app/calendar/group_ops.py`, extraído de `calendar/routes.py`. Funções puras; os
handlers Jinja passaram a delegar, então as duas superfícies não divergem enquanto o Jinja existir.

**Duas travas que o Jinja não tinha**, decididas pelo dono:

1. **Cópia antes de apagar.** Agrupar zera os 14 campos comerciais do satélite e desagrupar **não
   devolve**. Agora os valores vão para o histórico do evento antes de sumirem — não restaura
   sozinho, mas dá para consultar e redigitar. `Decimal` vai como string, não float: este snapshot
   existe justamente para alguém redigitar um valor de venda.
2. **Comissão órfã.** Agrupar zerava a venda e não mexia na comissão (no espelho, o evento 287 é
   satélite com venda zerada e R$ 137,50 marcados como *pagos*). `agrupar` recebe
   `sincronizar_comissao` injetada e cancela a linha **a pagar**; a já paga sobrevive. A injeção
   evita a agenda importar a régua de comissão de 9 ramos do financeiro.

**Endpoints.** `GET .../grupo/candidatos?q=` (busca no **servidor** — o Jinja despejava os 354
eventos no HTML), `POST/DELETE/PATCH .../grupo`, e `DELETE .../grupo/satelites/<id>`, que o Jinja
não tinha: sem ele, dissolver o grupo de 13 satélites exigia abrir os 13.

**Tela.** `GrupoPanel` com os três estados e `AgruparEventosDialog` com confirmação em duas etapas
— o 409 devolve **quais** eventos perdem venda e **quanto**, e o diálogo lista nome e valor antes
de perguntar (a tela antiga tinha um checkbox genérico). Se o principal escolhido não for o evento
aberto, navega para ele: a página em que a pessoa está pode ter acabado de virar satélite.

**Pegadinhas — três, e duas só apareceram testando:**

- `json_error` e `ApiRequestError` **descartavam** qualquer chave além de `message`/`fields`. Sem
  os dois lados, `events_with_sale` e `leader_id` chegavam e eram jogados fora.
- `datetime` não estava importado em `agenda_write.py` nem em `agenda_read.py` (só `date`). O
  segundo passou no teste contra dado real **por sorte** — todos os satélites do espelho têm
  horário — e quebraria no primeiro sem. Foi o `ruff --select F821` que pegou.
- **O `GrupoPanel` derrubava a página inteira** quando o bloco `group` não vinha: tela branca, não
  um painel a menos. O typecheck não pega isso. Apareceu na verificação visual, com o backend de
  dev rodando código anterior — que é exatamente o descompasso backend/bundle que este projeto já
  registrou antes. O campo virou opcional.

**Verificação.** `verify_246_grupos_api.py` 22/22 contra o espelho (inclui: o aviso mostra o valor
exato antes de apagar; a cópia chegou ao histórico; a porta do satélite fechou; **os 5 grupos reais
continuam intactos**). `npx tsc --noEmit` limpo nos dois apps. E na tela, contra o espelho: o
evento 319 lista seus 13 satélites com "Remover" em cada um, o 329 mostra o caminho de volta ao
principal, e o painel de venda do satélite ficou com **zero botões**.

### 244 e 245 — Fases 3 e 5 da remoção do Jinja: onze blueprints            (branch · 2026-08-19 · sem migration)

**244 — os oito que saem inteiros.** `rh` (1 rota), `clientes` (7), `gastos` (18), `revisao` (14),
`orcamento` (14), `formularios` (17), `admin` (24) e `talents` (13), com os templates. **47
arquivos, −11.864 linhas.** Os `*_ops.py` de cada pacote **ficaram** — são eles que a API consome.

**245 — os três parciais.** Cada um perdeu a superfície Jinja e manteve o que a plataforma nova
depende: `catalogo` fica só com as rotas de arquivo (`/midia/*`, `/og/*`); `figurino` fica com as
**duas rotas de impressão**, que não são legado — são o único Jinja que a interface nova abre de
propósito (`window.open` em `FigurinoListPage.tsx` e `FigurinoSection.tsx`); `feedback` fica só com
o `GET /avaliar/<token>` que virou 302 na 241 e **não some nunca**, porque o token não expira.
**−2.500 linhas.** Fecha também a fase 5.

Saiu junto o importador de fichas do Google Drive (`/figurinos/sync-drive`) — o dono confirmou que
rodou uma vez só, na migração — levando as ~160 linhas do parser de Google Docs que só ele chamava.
`drive_service.normalize_name` **continua em uso**: é o que casa dois cargos escritos diferente
como o mesmo personagem na impressão do evento.

**Ferramenta nova: `scripts/db/check_url_for_orfaos.py`.** O Flask só descobre `BuildError` em
tempo de execução, quando alguém abre a página — numa remoção em lote o estrago apareceria dias
depois, numa tela que ninguém tocou. O script varre todos os templates, extrai o primeiro argumento
de cada `url_for` e confere contra o `url_map` real. Rodar depois de cada lote. (Vive em
`scripts/db/`, que é gitignorada, então é local.)

**Pegadinha que se repetiu:** `scripts/db/verify_220_vinculos_formularios.py` importava dois
símbolos de `app.formularios.routes` — mesma classe do `verify_166` do `rh`. A pasta é gitignorada,
então **só o grep encontra**; o `git grep` não. Por isso a regra agora é varrer o repo inteiro,
`scripts/` incluído.

**Verificação.** `create_app()` sobe com 382 rotas; `check_url_for_orfaos` zero órfãos; as APIs
equivalentes seguem registradas (`/api/rh/dashboard`, `/api/admin/users`, `/api/clientes/`,
`/api/gastos`, `/api/revisao`, `/api/formularios`, `/api/talents`, `/api/catalogo`); as quatro
superfícies vivas de pé (`/uploads/`, `/figurinos/<id>/print`, `/portal/photo`, `/avaliar/<token>`);
`verify_206` 20/20; `verify_241` 11/11; ruff medido com worktree de `main`: 98 → 60 erros, nenhum
novo. Templates: 84 → 17.

**Estado:** o Jinja que resta é exatamente `calendar`, `financeiro` (+`/vendas/`) e `auth`.

### 242 e 243 — Portal Jinja removido, e a lógica que a API importava sai do Jinja            (branch · 2026-08-19 · sem migration)

**242 — fase 2: Portal do Artista.** As 20 rotas Jinja de `talent_portal/routes.py` e os 12
templates de `app/templates/portal/` saíram. **−3.230 linhas.** Não era só limpeza: essas rotas
seguiam respondendo pelo domínio direto do backend com validação **mais fraca** que a da API — o
upload de foto do perfil conferia só a extensão, sem limite de tamanho.

`/portal/photo/<caminho>` **fica**: é como toda imagem chega ao talento, porque `/uploads` exige
sessão de *staff* e para ele vira ícone quebrado. Conferido antes de tocar: nenhum módulo importa
de `talent_portal.routes` (os cinco `api/portal_*.py` importam dos `*_ops`), e
`api/portal_auth.py:92` grava `session["talent_id"]` — **a mesma chave** que `portal_photo` confere,
então o login do React mantém a foto funcionando. Saiu junto o `before_request`
`portal_domain_routing`, que já não fazia efeito (o proxy usa `changeOrigin`, então o Host que chega
ao Flask nunca é o do portal) e passaria a apontar para uma rota inexistente.

**243 — a descoberta que muda a fase 3.** O plano tratava a fase 3 como remoção limpa. **Errado:**
uma varredura de imports mostrou **cinco módulos vivos importando lógica de negócio de dentro dos
`routes.py` Jinja**. O caso do `feedback`, registrado na 241, era a ponta de um padrão sistêmico.

Três eram re-exportação e viraram repontamento: `ensure_recurring_entries`/`recurring_alerts` já
viviam em `gastos_ops` (:445, :482) e `_parse_period` era um alias para `rating_ops.parse_period`.
Dois foram extração de verdade: `app/feedback/feedback_ops.py` (novo, com as etiquetas e a regra
por nota) e **271 linhas** do núcleo dos formulários para `formularios_ops.py` — `FORM_META`,
`_save_response`, `_validate_dynamic`, `retry_auto_link_pending` e mais dez, que o **formulário
público React** consome. `formularios/routes.py` foi de 631 para 361 linhas.

**Pegadinha do recorte:** ele não podia ser contíguo. Os decorators de RBAC no meio do arquivo usam
`current_user` e `abort` — são camada de rota e ficaram. E o `ruff --select F821` pagou o próprio
custo: pegou quatro nomes que ficaram sem import (`SiteSetting`, `urllib`, `normalize_phone`,
`not_`) e uma chamada por prefixo de módulo que virou local.

**Regra que fica para as próximas fases:** antes de apagar qualquer blueprint, rodar
`grep "from app\.<nome>\.routes import"` no repo inteiro. `calendar` e `financeiro` têm a mesma
doença em escala maior, com *imports tardios* dentro de função.

**Verificação (as duas).** `create_app()` sobe com 506 rotas; a única rota `/portal` restante é
`/portal/photo`; `verify_206` 20/20; `verify_241` 11/11; zero mojibake nos arquivos reescritos por
script (conferido com `git diff --stat`, que tocou só as linhas pretendidas).

### 241-avaliar-aponta-para-react — O link da cliente para de cair no Jinja            (branch · 2026-08-19 · sem migration)

**Motivação.** A página React de avaliação existe e funciona desde a feature 164, mas a geração do
link nunca foi trocada — então **toda cliente que recebeu o link continuava caindo na página
Jinja**, e nenhuma leitura casual do código denunciava isso. Foi confirmado executando o
`frontend/server.js` real contra um backend falso: `GET /avaliar/<token>` é proxiado ao Flask,
porque `isBackendRequest` é a **primeira** checagem do handler, antes de qualquer mount de SPA —
inclusive com `Host` de portal e de alo.

**O que mudou.** `GET /avaliar/<token>` devolve 302 para `/catalogo/avaliar/<token>` em vez de
renderizar Jinja, e os dois geradores passam a emitir o endereço novo direto.

**Por que a rota antiga não some nunca.** `/avaliar/<token>` é o endereço que a comercial copia e
cola no WhatsApp desde a feature 130, **o token não expira** e não há como recolher um link já
enviado. Ela vira redirect permanente de compatibilidade.

**Decisões de implementação.** Redirect **relativo**: sai pelo mesmo host público e o browser
reentra no `server.js`; uma URL absoluta montada no Flask pegaria o Host do serviço backend, porque
o proxy usa `changeOrigin`. **302 e não 301**, para o navegador não memorizar e o destino continuar
nosso para mudar. O prefixo `/catalogo` existe porque o bundle da vitrine roda com
`basename="/catalogo"`.

**O POST Jinja foi mantido de propósito** — quem estiver com o formulário antigo aberto no
navegador ainda consegue enviar.

**Armadilha registrada para a fase 5.** `app/api/feedback_write.py:18` importa `POSITIVE_TAGS`,
`ATTENTION_TAGS` e `_tags_for_score` de `app/feedback/routes.py`. **Apagar o arquivo Jinja hoje
derrubaria a API React de avaliação, que está viva em produção.** Extrair essas constantes para um
módulo próprio é pré-requisito da remoção do blueprint. É o segundo caso de API importando do
Jinja — o outro são os imports tardios de `calendar/routes.py`.

**Verificação.** `scripts/db/verify_241_avaliar_react.py` (novo): 11/11 contra o `manto_local`.
`verify_206`: 20/20. Ruff: 1 erro em `main` → 1 aqui, o mesmo, pré-existente.

### 240-remocao-jinja-fase1 — Órfãos e código morto do Jinja legado            (branch · 2026-08-19 · sem migration)

**Motivação.** O sistema tem três estágios convivendo desde a migração para React, e as páginas
Jinja substituídas continuavam registradas. O plano completo de remoção está em
`docs/PLANO_REMOCAO_JINJA.md`: 530 rotas auditadas, 346 ficam (326 são `/api/*`), 175 removíveis.
Esta é a primeira fase — só o que a verificação adversarial confirmou não ter nenhuma referência
viva. −1.043 linhas, zero mudança de comportamento em produção.

**O que saiu.** Templates órfãos `home.html`, `admin_layout.html` e `financeiro_layout.html` — os
três eram documentos autocontidos com `<!doctype html>` próprio, não layouts herdados (os 12
`admin_*.html` sempre estenderam `base.html`). O estático `slapwars.gif`, cujo ciclo de vida o
`git log -S` mostra inteiro: entrou nas páginas de erro e foi trocado por `source.gif` no 74f97f0.
Em `calendar/routes.py`, `travel_estimate` (que **já respondia 404**, porque perdeu o decorator em
algum momento — quem atende é `GET /api/events/<id>/travel-estimate`) e `_is_outside_sp`, sem
nenhum chamador. E as rotas `/impersonate/<role>` e `/impersonate/reset`, que só recebiam POST do
`base.html`.

**Pegadinhas encontradas — as três valem mais que a remoção em si.**

1. **Existe um `home.html` VIVO.** `app/templates/portal/home.html` é renderizado em
   `talent_portal/routes.py:462`. Um glob recursivo derrubaria o Portal do Artista. Deletado pelo
   caminho exato.
2. **`_SP_CITY_TERMS` foi preservada de propósito.** A constante fica no mesmo bloco "LOGÍSTICA" do
   `_is_outside_sp` removido, mas é usada também por `_lookup_sp_status`, como fallback quando o
   ViaCEP falha — e isso **roda em produção**. Apagar o bloco inteiro daria `NameError`.
3. **`_safe_next` também foi preservada.** Parece morta depois que as rotas de impersonação saem,
   mas `financeiro/routes.py:12` a importa de `app`. Só vira código morto na fase 3.

**O que NÃO entrou, e por quê.** O `rh_bp` estava listado nesta fase como "risco zero". A
verificação adversarial derrubou: `scripts/db/verify_166_rh_tools_bp.py:107-110` bate em
`GET /rh/dashboard` esperando 200 e sai com código 1 se falhar. Produção não quebra (`/rh` não é
proxiado, o React existe em `App.tsx:143`, a API em `api/rh_read.py:16`), mas o harness de
regressão local sim. Escapou da varredura inicial porque `scripts/db/` é gitignorada. Foi para a
fase 3, junto com a adaptação do verify.

**Verificação.** `create_app()` sobe e `/impersonate/*` sumiu do `url_map`, restando só
`/api/auth/impersonate` (que grava na mesma chave de sessão e valida contra a mesma
`IMPERSONABLE_ROLES`). `verify_206_react_primario.py` contra o `manto_local`: 20/20. Ruff nos
arquivos tocados: 16 erros em `main` → 15 aqui, nenhum novo.

### 239-backlog-agosto — Carrinho de transporte, presença sem valor, troca de tipo automática            (branch · 2026-08-18 · migration `d1c7b93a2f60`, `e2d8ca4b3071`)

**Motivação.** Rodada de 11 itens do backlog levantados pelo João em 18/08/2026, investigados
item a item (`specs/239-backlog-agosto/research/*.md`, um arquivo por item, causa raiz +
evidência arquivo:linha) e fechados em `decisoes.md` (fonte de verdade em conflito com qualquer
proposta da investigação): (1) carrinho de transporte fora de SP no casting + fix do apagamento
de `travel_cache`; (2) Técnico de Som (Presença) sem valor e fora da planilha de pagamentos;
(3) show→não-show remove ensaio/vagas automaticamente e corrige o prefixo do título; (4) link do
orçamento de origem na aba Comercial; (5) Coordenador/Técnico/Maquiador nunca no título;
(6) badge de maquiador; (7) teto do cachê visível a superadmin com a conta em valores;
(8) link do portal na cobrança WhatsApp; (9) EducaManto — descoberta da Contratação Manto + 4
defeitos + `InfoTip` real; (10) Catálogo no topo do menu; (11) dialog de produção/compra com
scroll interno.

**O que mudou.**
- **Banco**: `event_roles.does_transport` (Boolean, nullable — `d1c7b93a2f60`) e
  `event_roles.cache_cap_note` (Text, nullable — `e2d8ca4b3071`), encadeadas em `c8f4d92e17ab`
  (catalogo-fase-1). Head atual: `e2d8ca4b3071`.
- **Backend**: `app/calendar/casting_ops.py` ganhou `e_vaga_de_presenca`,
  `valor_transporte_papel` (cascata: orçamento → `travel_distance_km × 2 × tarifa` → zero),
  `set_transporte`, e o sentinela `_UNSET` em `assign_role` para `travel_cache` (só grava quem
  manda a chave — o casting em React nunca manda). `app/calendar/event_ops.py` ganhou
  `aplicar_troca_de_tipo`/`build_gc_title`/`EventTypeChangeBlocked`/`_sincronizar_e_trocar_tipo`,
  fonte única chamada por `update_event_core` e `update_event_basics`. `app/calendar/routes.py`
  ganhou a denylist `RESERVED_TITLE_NAMES` (+ `_strip_reserved_title_segments`, usada no sync do
  Google) e `_create_extra_roles_from_orcamento` (vagas de apoio do orçamento criadas no
  servidor). Endpoints novos: `POST`/`DELETE /api/roles/<id>/transporte` (gate
  `_can_edit_event()`; `POST` recusa fora de `event.is_outside_sp`). `app/api/agenda_read.py`
  serializa `is_presence`, `does_transport`, `transporte_valor`, `cache_cap_efetivo` em cada
  papel, restringe `cache_cap`/`cache_cap_note` a superadmin, e `venda.orcamento_history_id` ao
  dono do orçamento/superadmin; `data.maquiagem` (`{precisa, fechado}`) no detalhe do evento.
  `app/api/dashboard_service.py` ganhou `portal_url`. `app/financeiro/routes.py`,
  `app/api/financeiro_read.py` e `_compute_kpi` passaram a excluir a vaga de presença dos
  somatórios.
- **Frontend**: `CastingSection.tsx` (botão de carrinho, badge 🚗, teto+nota só para
  superadmin, card somente-leitura da presença, badges de maquiador, 💄 por personagem),
  `ComercialSection.tsx` (link "Orçamento de origem"), `EnsaioSection.tsx` (esconde "+ Agendar
  ensaio" sem necessidade), `ResumoSection.tsx`/`EventEditPage.tsx` (`AvisosCard` para os
  `warnings` da troca de tipo), `EventCreatePage.tsx` (pré-fill filtra `characters` por
  `role_type === "character"`), `ElencoBlock.tsx` (denylist defensiva em `generateTitle`),
  `EducaMantoCalculadoraPage.tsx` (card Contratação Manto reposicionado, aba "+ Manto", banner
  Sem/Com NF, `contratacao_manto` sempre enviada quando ativa, deep-copy em Nova Página,
  `event_location` no payload), `navigation.tsx` (Catálogo na 1ª seção, `everyone`),
  `FigurinoProducaoListPage.tsx` (`max-h-[85vh] overflow-y-auto`). Componente novo
  `InfoTip` em `@manto/ui` (hover/clique/toque/teclado, Framer Motion, `useReducedMotion`).

**Regras de negócio novas (decisões-chave).**
1. **Parcela de UM veículo** — nunca `event.transport_value` cheio: aquele campo já inclui o
   adicional fora-SP por pessoa (somado dentro do `cache_cap` de todo mundo) e a rodagem de
   TODOS os carros; usá-lo pagaria o adicional duas vezes e daria a frota inteira a um motorista.
   Com 2 carros no orçamento, cada motorista marcado recebe a parcela de 1 carro.
2. **Teto com carrinho** — `teto_efetivo = max(cache_cap + parcela_do_veículo_quando_marcado,
   valor_já_salvo)`, a parcela somada **dentro** do `max` (nunca por cima — ver pegadinha 1
   abaixo). O valor pago fica todo em `cache_value` (um número só): entra automático em
   planilha de pagamentos/custo/DRE, sem mudar nada no financeiro.
3. **Presença sem valor e fora de tudo** — `assign_role`/`add_role` forçam `cache_value=None`
   para a vaga "Técnico de Som (Presença)"; ela sai de custo de evento, KPI, DRE, dashboard
   `money_total`, comissões e planilha de pagamentos. Continua visível no casting como somente
   leitura (a designação é tarefa do painel de Ensaio).
4. **Equipe nunca no título** — denylist (`RESERVED_TITLE_NAMES`: Coordenador, Técnico de Som,
   Técnico de Som (Presença), Maquiador) aplicada em três pontas: pré-fill/`generateTitle` no
   cliente, `parse_characters`/reconciliação no servidor, e o sync do Google
   (`_strip_reserved_title_segments`, para uma edição manual do título feita direto na Agenda
   não reintroduzir o nome).
5. **Troca de tipo com push-antes-do-destrutivo** — sair de SHOW cancela ensaios agendados
   (inclusive no Google), remove as duas vagas de som (mesmo preenchidas) e desliga
   `needs_rehearsal`, tudo registrado em `EventLog` e devolvido como `warnings` não-bloqueantes.
   O título com o prefixo `(TIPO)` novo vai ao Google **antes** dessa automação rodar; se o push
   falhar numa troca que envolve SHOW, a troca inteira é desfeita e o endpoint devolve **409**
   `EventTypeChangeBlocked` — o resto do salvamento fica gravado.
6. **Extras do orçamento criados no servidor** — `_create_roles_from_input`/
   `_create_extra_roles_from_orcamento` criam as vagas de apoio (Coordenador/Técnico de
   Som/Maquiador) a partir de `orc_caches`, com `cache_cap`/`cache_cap_note`, independente do que
   o cliente mandar em `characters` (que agora só traz personagens).

**Pegadinhas encontradas (revisão adversarial antes do merge, commit `ce7b66b`).**
- **A catraca do teto**: a primeira versão de `assign_role` somava a parcela do veículo **por
  cima** de `max(cache_cap, valor_já_salvo)` em vez de dentro dele. Como o valor rebaixado vira o
  `old_cache_value` da chamada seguinte, cada "Salvar" empilhava mais uma parcela — um casting
  comum (não-superadmin) conseguia escalar o cachê indefinidamente, em degraus do tamanho da
  parcela do veículo, sem nenhum aviso de "acima do limite" na tela (o `cache_cap_efetivo`
  servido acompanhava a mesma catraca). Corrigido somando a parcela **dentro** do `max` — vira
  ponto fixo: depois de salvo `cap + parcela`, o próximo `max` devolve o mesmo número.
- **O filtro do pré-fill quase matou as vagas de Coordenador/Maquiador**: filtrar
  `characters` por `role_type === "character"` em `EventCreatePage.tsx` (para cumprir a decisão
  4) tirou os extras da lista que o servidor usa para CRIAR `EventRole` — e como
  `came_from_orcamento` continuava `True`, `_apply_default_roles` também pulava a criação de
  fallback do Coordenador. Evento nascido de orçamento passava a sair **sem** vaga de Coordenador
  nem de Maquiador (a de Técnico de Som sobrevivia só por `_ensure_sound_technician`, mas sem
  teto). Corrigido no servidor: `_create_extra_roles_from_orcamento` cria essas vagas a partir de
  `orc_caches` independente do que o cliente mandou.
- **O sync do Google revertendo o tipo pelo prefixo do título**: `aplicar_troca_de_tipo` rodava
  **antes** do push do título ao Google. Se o push falhasse numa troca saindo de SHOW, os
  ensaios já tinham sido apagados de verdade (banco **e** Google Calendar) e as vagas de som já
  tinham sumido — mas o título na Agenda continuava "(SHOW) ...", e o próximo `sync_events`
  reimpunha `event_type = SHOW` a partir do prefixo, religava `needs_rehearsal` e recriava as
  vagas de som, num evento cujos ensaios já não existiam mais. Corrigido invertendo a ordem
  (`_sincronizar_e_trocar_tipo`): título primeiro; falha numa troca com automação desfaz a troca
  e devolve 409 em vez de rodar a parte irreversível às cegas.
- **`travel_cache` apagado por `parse_brl(None)`**: o casting em React nunca manda a chave
  `travel_cache` no `POST /api/roles/<id>/assign` (não edita esse campo nessa tela); sem
  tratamento especial, `assign_role` gravava `parse_brl(None)` = `None` por cima do adicional já
  salvo a cada "Salvar" — apagamento silencioso, decisão 5 da rodada exigia a correção mesmo sem
  o carrinho usar `travel_cache`. Corrigido com o sentinela `_UNSET`: só quem manda a chave
  escreve nela.
- **Reconciliação por título deletando role reservada com e-mail de remoção**: a denylist limpa
  o título antes da reconciliação de `EventRole` a partir dele (`sync_events`, eventos
  `source != "platform"`); sem tratamento, um "COORDENADOR" que saía do texto do título era
  interpretado como personagem removido — a role era apagada e, se tivesse talento, o
  `send_removal_email` disparava "você foi removido do evento" para quem ninguém decidiu
  remover. Corrigido migrando o role reservado para `role_type="extra"` em vez de apagar; o
  script `cleanup_titulos_239.py` já nasce fazendo essa migração junto da limpeza de título.

**Scripts retroativos** (`scripts/db/`, **não executados ainda** — só relatório `--dry-run` até
aqui; exigem `DATABASE_URL` no ambiente e a flag `--execute` para gravar de verdade, liberada só
depois do deploy e com aprovação explícita do João, porque a execução real mexe no Google
Calendar de produção):
- `cleanup_presenca_239.py` — zera `cache_value`/`travel_cache` das vagas de Presença **não
  pagas** (linha já paga fica intacta); relatório prévio por evento/data/pessoa/valor/status.
- `cleanup_show_nao_show_239.py` — eventos **futuros** com `event_type != SHOW`: desliga
  `needs_rehearsal`, remove as vagas automáticas de som (mesmo preenchidas), cancela ensaios
  filhos já agendados (Google incluído) e corrige o prefixo do título, empurrando ao Google
  **antes** da parte destrutiva (mesma ordem obrigatória da correção acima).
- `cleanup_titulos_239.py` — remove segmentos de equipe de títulos já poluídos (todos os
  eventos com `google_event_id`, exceto cancelados/virtuais/ENSAIO) e migra junto os
  `EventRole` reservados de `character` para `extra`, para a própria limpeza não gerar e-mail de
  remoção no sync seguinte.

**Critérios de aceite da rodada**: `npx tsc --noEmit` limpo nos apps tocados, `py_compile` limpo
no backend, migrations encadeadas a partir do head real (`c8f4d92e17ab`), regras do CLAUDE.md
respeitadas (`@manto/money`, `*_ops` puros, RBAC como função, UI pt-BR com feedback TanStack,
Framer Motion 150–350ms com `useReducedMotion`).

### catalogo-fase-1 — item avulso veste ficha própria            (2026-08-18 · migration `c8f4d92e17ab`)

**Motivação.** Levantamento do catálogo real (458 itens, 619 fichas) explicou a confusão de quem
organiza: **só `CatalogCharacter` podia apontar para uma ficha**. Um item sem elenco — Coringa,
Arlequina, Abóbora Maldita, Capitão América — não tinha onde guardar o figurino, e a saída era
criar um "elenco" de UM personagem só, com o mesmo nome, dentro do próprio item. Eram **12
itens** nesse estado, e o efeito vazava para a vitrine: a seção "Elenco Individual" abria com um
card único repetindo a foto da capa. Não era erro de quem cadastrou — era o modelo forçando.

**O que mudou.**
- **`catalog_items.figurino_sheet_id`**: item avulso veste ficha direto.
- **INVARIANTE nova**: item COM elenco é um tema, e tema não veste figurino — a ficha pertence a
  cada personagem. Guardada nos dois sentidos: `catalog_ops.set_item_figurino` recusa ficha em
  tema, e `_require_sem_ficha_propria` recusa montar elenco em item com ficha própria nos
  **quatro** caminhos que criam elenco (`create_character`, `reuse_character`,
  `adopt_item_as_character`, `move_characters` — este último era o furo menos óbvio).
- **Migration achata os 12 auto-temas**: item cujo único personagem tem nome idêntico (sem
  acento/caixa) herda a ficha e o personagem redundante é apagado. Regra deliberadamente
  estreita: os **11** casos de nome só parecido ("Wandinha Addams" contendo "Wandinha",
  "Aracnídeo" contendo "Aranha") NÃO foram tocados — podem ser tema legítimo, e a decisão é de
  quem organiza, pelo botão **"Transformar em item avulso"** (`flatten_to_avulso`). Personagem
  com campanha da Loja Virtual é pulado (`virtual_campaigns.catalog_character_id` é NOT NULL);
  não havia nenhum, mas a guarda fica. Downgrade recria os personagens — simétrico e testado.
- **Gerenciador**: selo **Tema · N personagens** × **Avulso** com a ficha do avulso ao lado; o
  painel do item mostra o campo de ficha (avulso) ou o botão de achatar (tema de um só).
- **Coerência das outras telas**: `list_catalog_characters` passou a incluir itens avulsos como
  aparição (`is_avulso: true`) — sem isso os 12 sumiriam da visão "onde este personagem
  aparece"; e `elenco-busca` expõe `kind`/`figurino_sheet_id` do item, para a tela da Ficha
  mostrar "vinculado ao item avulso X" em vez de "sem vínculo" (as 12 fichas mudaram de dono).

**Pegadinha de payload.** `admin_catalogo_write.py` tinha um `_item_summary` MENOR que o da
listagem. As ações que mudam o tipo do item passaram a responder com `_item_summary_full`
(import local, para não criar circularidade na ordem de registro das rotas) — senão a tela
recebia de volta um objeto sem `kind`/`figurino_sheet_*`, justamente o que acabou de mudar.

**Verificação.** Ensaio da migração destrutiva num banco descartável (`manto_ensaio`, clone do
espelho de produção) rodando o `startCommand` do Railway inteiro: `flask db upgrade` (12
achatados) + `seed.py`; 458 itens intactos, 231→219 personagens, 12 itens com a ficha certa e
fotos preservadas, invariantes zeradas; downgrade devolveu os 231. Depois: 10 checks de regra de
negócio nas ops, 13 checks nos endpoints reais como superadmin, e a vitrine conferida no
navegador (Abóbora Maldita sem a seção redundante e com as 13 fotos; Aladdin com os 6
personagens intactos).

**Fases seguintes (não feitas aqui):** 2) mutirão assistido de vínculos (fichas ligadas ao
catálogo estão em 22%, cargos de evento com ficha em 32%); 3) estoque real (as 619 fichas estão
todas com `quantity = 1`, o default); 4) PDF da vendedora com as fotos do catálogo.

### vincular-na-criacao (hotfix) — personagem já na criação da ficha            (2026-08-17 · sem migration)

O campo "Vincular a um Personagem do Catálogo" (feature 186, `FigurinoCatalogLinkField`) só
existia na EDIÇÃO da ficha — na criação ele sumia porque o vínculo é um PATCH no personagem que
precisa do `sheetId`, que ainda não existe. Mesmo problema que a foto já tinha, mesma solução
(`NewFigurinoPhotoField`): o novo `NewFigurinoCharacterField` guarda a escolha e o submit roda o
vínculo logo após o `POST` da ficha. Decisões: (1) a lista só oferece personagens **sem** ficha —
dar ficha a quem não tem é o caso da criação; trocar a de quem já tem fica na edição, onde o
vínculo atual é visível antes de sobrescrever; (2) escolher o personagem com o nome da ficha
vazio preenche o nome (nunca sobrescreve o digitado); (3) com foto e/ou vínculo pendentes, a
navegação pós-criação vai para a edição, para a confirmação visual dos dois; falha do vínculo
não desfaz a ficha criada.

### fichas-por-escalacao + adotar-item-honesto (hotfixes)            (2026-08-17 · sem migration)

**1. Imprimir fichas do evento: 1 folha por ESCALAÇÃO, não por personagem.** No Transformers do
dia 20, dois talentos vestindo "Soldado" saíam como UMA folha — e a folha imprime o nome e as
medidas de quem veste (`figurino_print.html`), então faltava a folha de um deles. O gatilho real
era o `seen_sheets` do `print_event_figurinos`: qualquer cargo apontando para uma ficha já
impressa era pulado (no caso, os cargos nem tinham o mesmo nome — "…Transformers" e
"…Transformes", com typo — mas compartilhavam a ficha). Reescrito: agrupa por personagem
(identidade = ficha quando existe, senão nome normalizado) e sai uma folha por talento distinto.
Continuam deduplicados: extras, o mesmo talento 2× no personagem, cargo vago quando o personagem
já tem gente (vago sozinho ainda sai como folha anônima) e a herança de ficha entre cargos de
mesmo nome. Verificado contra o `manto_local` (evento 429): 4 folhas, os dois Soldados presentes.

**2. Busca de "Adotar item existente" mostra o bloqueado com o motivo.** A Gabi buscava
"Cinderella" e só via a versão Live Action — a versão Desenho é um TEMA com 9 personagens de
elenco próprio, e a regra da feature 209 (tema não vira personagem de outro tema; item já adotado
não é adotado de novo) a escondia EM SILÊNCIO: "Nenhum item disponível" não distinguia "não
existe" de "existe mas não pode". Agora o item bloqueado aparece na lista, apagado e sem botão,
com o motivo ("É um tema com elenco próprio…" / "Já é a página de um personagem no tema X").
A regra de negócio não mudou — o backend segue validando as mesmas condições.

### cadastro-raiz (hotfix) — `/cadastro` curto no React, Jinja aposentado, upload imune a `ERR_UPLOAD_FILE_CHANGED`            (2026-08-17 · sem migration)

**Motivação.** Uma artista perdeu o formulário inteiro no envio com a tela do Chrome
`ERR_UPLOAD_FILE_CHANGED`: o `<input type="file">` guarda só uma referência ao disco, e o Chrome
aborta o POST se tamanho/mtime mudaram desde a escolha (Google Fotos/Drive reescrevendo o
temporário, HEIC→JPEG descartado pelo iOS, foto editada depois de anexar). Ela estava no
formulário **Jinja** (`/cadastro`), que era o link divulgado — e o React só existia em
`/catalogo/cadastro`, endereço que não faz sentido divulgar (o `/catalogo` é a vitrine de
personagens, não onde alguém se inscreve).

**O que mudou.**
- **`FileUpload` (`@manto/ui`) tira snapshot em memória** no `onChange` (`arrayBuffer` → `File`
  novo) até 24 MB — o `FormData` deixa de apontar para o disco e o erro do Chrome fica
  impossível. Acima de 24 MB (só o Acervo 3D, 50 MB, desktop) segue a referência de sempre.
  De quebra: rejeita acima de `maxSizeBytes` na escolha (antes só o backend barrava, depois do
  upload inteiro) e arquivo ilegível avisa na hora, não no envio.
- **`/cadastro` na raiz é o endereço canônico**, nos dois hosts (`app.` e `portal.`).
  `frontend/server.js` serve o bundle da vitrine nesse prefixo SEM reescrever a URL (não é
  redirect — a barra de endereço fica limpa); `apps/public/src/App.tsx` escolhe o `basename`
  pela URL (`/cadastro/*` roda sem o `/catalogo`). `WishlistFloat` some nessa superfície e o
  link "Ver o catálogo" da confirmação virou âncora absoluta (com `basename` dinâmico, `to="/"`
  cairia no ERP).
- **`/catalogo/cadastro/*` continua vivo de propósito**: os e-mails de confirmação já enviados
  apontam para lá e o token não expira. E-mails novos saem com `/cadastro/confirmar/<token>`.
- **Jinja do cadastro apagado**: `app/cadastro/routes.py`, `templates/cadastro/{form,success}.html`
  e o registro do `cadastro_bp`; `/cadastro` saiu de `BACKEND_PREFIXES` e da exceção do
  `portal_domain_routing`. Sobrou do cadastro no Flask só `/api/cadastro/*` (o `check-cpf` do
  Jinja era rota própria; o React sempre usou o da API).
- **Pegadinha nova no `server.js`**: o host do portal ganhou exceção de redirect para
  `/catalogo/*` — a página de cadastro carrega os assets de `/catalogo/assets/` (o `base` do
  bundle), e sem a exceção cada asset viraria 302 para `/portal/catalogo/...` (página sem JS).
- Copy do erro de rede do formulário deixou de vazar "Failed to fetch".

**Verificação.** `verify-proxy.mjs` (+7 casos: raiz, host do portal, endereço antigo, API) todos
verdes; typecheck limpo nos 3 apps; smoke do Flask lista só as 4 rotas `/api/cadastro/*`;
navegação real no bundle de produção (mobile) com escolha de arquivo simulada e rejeição de
11 MB no campo de 10 MB.

### 235-educamanto (4ª rodada) — Gate fechado: cenário sai, equipe vem dos itens            (branch · 2026-08-17 · migration `b7e3a91d5c24` reescrita)

**Motivação.** Últimas 3 pendências do dono, respondidas de uma vez: (1) o cenário **não tem
custo adicional hoje** e não existe diferença Manto×contratante — "pode tirar por enquanto,
talvez futuramente a gente volte"; (2) personagens×produção **derivam da tabela antiga de
itens** ("3 cara limpa e 5 bonecos = 8 personagens"); (3) frases de alimentação aprovadas.

**O que mudou.** Responsabilidade `cenario` removida por inteiro: dataclass, linha de custo,
colunas `custo_cenario_*` (model + migração), textos/ordem do PDF, card do formulário e tipos
do front. `Responsabilidades.from_dict` ignora chaves desconhecidas — snapshot v2 antigo com
`cenario` carrega sem erro (e o rótulo segue no histórico do front). Derivação na migração:
`num_personagens = Σ qty(Cara Limpa, Bonecos, Papai Noel)`, `num_producao = qty(Produção)`
— resultado: UAA 9+2 · Jardim 8+2 · Onda 7+2 · Unicórnios 5+1 · Turma 8+2 · Natal 6+2 ·
Natal c/ PN 7+2. Valores finais intocados (cenário valia 0): UAA 1d/1s tudo Manto segue
16.700/19.800 (verify_235: 44/44).

**Dois defeitos achados na revisão pré-deploy (corrigidos antes do merge).**
1. **`POST /api/orcamento/settings` ignorava `educamanto_som_luz`**: o handler só copia do corpo
   as seções da allowlist, e o card novo "EducaManto — Som e Iluminação" (criado nesta feature)
   não tinha bloco. A tela salvava, respondia 200, e os campos voltavam sozinhos ao default —
   ou seja, a maior linha de custo do orçamento (R$ 4.200/dia) ficaria travada no hardcode, sem
   nenhum erro que denunciasse. Corrigido com o mesmo padrão do `transporte`.
2. **`GET /api/educamanto/historico/<id>` vazava `transporte.caminhao`** (custo interno,
   R$ 800) no snapshot v2 para Comercial/Ensaio/Revendedor — exatamente o campo que
   `_cortar_breakdown` esconde no cálculo. O corte passou a valer também no histórico. Os v1
   não têm custo interno (conferido nos 34 reais de produção).

**Pegadinhas.**
- **Cenógrafo/Maquiador ficam FORA das contagens** (não são personagens nem produção). O
  headcount antigo do catering os incluía — por isso a derivação anterior (catering −
  produção) dava 1 a mais em Unicórnios/Turma/Natal/Natal c/ PN. Se o dono quiser
  alimentá-los no evento, é ajuste manual no musical.
- "Cenário" continua existindo como palavra para o **cenário de margem** (1S/2S/diárias) —
  só a responsabilidade morreu.
- **Ensaio do deploy antes do push**: o dump de produção foi restaurado num banco descartável
  (`manto_preflight`) e a sequência real do Railway (`flask db upgrade && python seed.py`)
  rodou nele — exit 0 nos dois, 22 pacotes → 7 musicais, e os **34 orçamentos v1 reais
  re-renderizaram o PDF**. Vale repetir isso em toda migração destrutiva.
- O estado pré-migração (22 pacotes, 233 itens, com os custos por nível) foi exportado para
  `backups/educamanto_pre_235_2026-08-17.json` — os `.dump` são podados após 15 dias e essa
  é a única fonte do que cada nível Intermediário/Econômica incluía.

### 238-teto-autorizado — Valor do superadmin vira o teto do papel            (branch · 2026-08-14 · sem migration)

**Motivação.** Caso real na véspera do Baile do Addan: o dono (superadmin) subiu os cachês dos
papéis acima do teto do orçamento; o casting foi escalar as pessoas e não conseguia salvar — o
rebaixamento de não-superadmin usava sempre o `cache_cap` original, derrubando o valor que o
próprio dono tinha acabado de autorizar.

**O que mudou.** Em `casting_ops.assign_role`, o teto para não-superadmin virou o **teto
efetivo** = `max(cache_cap, valor já salvo no papel)` — o invariante segura sozinho, porque só
superadmin consegue deixar salvo algo acima do cap. O aviso do `CastingSection` usa a mesma
regra. Superadmin, papéis sem cap e valores abaixo do cap seguem idênticos.

**Pegadinhas.** O teto efetivo ACOMPANHA o valor vigente: se o casting baixa de 460 para 420,
o teto passa a ser 420 (não dá para voltar a 460 sem superadmin). `verify_238.py`: 9/9 no
manto_local, com evento de laboratório próprio (o espelho é recriado com frequência — não
dependa de dados de verifies anteriores).

### 237-solicitar-ficha — Solicitar ficha pela busca            (branch · 2026-08-14 · sem migration)

**Motivação.** Quando a busca de ficha não tem o personagem, o pedido de criação saía do
sistema (voz/lembrete). Agora a própria busca abre o pedido, que cai na fila que o figurino já
usa (Produção e Compras, feature 225) como o quarto tipo: **Ficha**.

**O que mudou.** `FIGURINO_KIND_FICHA` (sem migração — kind é string) com fluxo curto sem
aprovação (= manutenção); `criar_solicitacao_ficha` reusa `create_producao` (log, e-mail ao
setor); `POST /api/figurino/producoes/solicitar-ficha` com o gate `pode_abrir` de sempre;
transição para `pronto` de kind=ficha **exige `figurino_sheet_id`** (o pedido concluído aponta
para a ficha criada). No front: botão no rodapé do `FigurinoPicker` (dialog pré-preenchido via
`Combobox.onInputValueChange`, prop nova que observa o texto SEM desligar o filtro local),
tipo/filtros nas telas de produção, vínculo da ficha no detalhe. `ElencoBlock` (criar/editar
evento) trocou o Combobox cru pelo picker — restaurando a "porta única" da 225d.

**Pegadinhas.**
- `onQueryChange` do Combobox DESLIGA o filtro local (contrato de busca remota) — por isso a
  prop nova `onInputValueChange`, que só observa.
- O pedido registra a origem (rota) na descrição; decisão de escopo: sem vínculo estruturado
  com evento nesta versão.
- `verify_237.py` (14/14 no manto_local) cria pedidos de teste "TESTE VERIFY 237" no espelho.

### 236-cache-por-duracao — Cachê sugerido pela duração real            (branch · 2026-08-14 · sem migration)

**Motivação.** Caso real (Baile do Addan, evento 1235, 22h–4h): a criação de evento mapeava a
duração com `{"1".."4"}.get(..., 0)` — evento de 6 horas nascia com cachê E TETO (imposto por
`casting_ops` a não-superadmin) de **1 hora**; a tela de criação nem oferecia mais que 4h. O
preço ao cliente escala por hora, o valor das pessoas não escalava junto.

**O que mudou.** `_compute_performer_caches` ganhou `horas_extra`: acima de 4h cada papel de
tabela recebe `cache_custom` = **base de 4h sem adicionais ÷ 4 × horas** + adicionais fixos
(delta de make, noturno de R$ 50 — repasse ao artista —, adicional fora-SP, show customizado);
maquiador não escala (por make). A criação valida `duracao` como int ≥ 1 e, com orçamento
vinculado, **recalcula os cachês no servidor** (fonte única; a lista `orc_caches` do cliente é
só fallback sem orçamento). `/events/new` ganhou "Outra (h)". **2ª rodada (mesmo dia)**: o
cachê passou a NASCER VAZIO — o valor da régua vira só o `cache_cap` invisível (decisão de
incentivo: personagens têm horários distintos não modelados de propósito, a venda cobra a
duração cheia como margem, e expor sugestão ancoraria o casting no máximo — quem escala pode
se escalar). O aviso "abaixo do sugerido" foi adicionado e removido nesta mesma rodada. Preço
ao cliente intocado.

**Pegadinhas.**
- Gabarito real: orçamento 1806 em 6h → Green 520 / Space 500 / Coordenador 575 (verify_236,
  14/14 no manto_local; evento de teste 1236 criado só no espelho local).
- O teto de 400 do evento 1205 (mascotes) não incluía o adicional fora-SP — a função de hoje
  dá 467; o gabarito de paridade é a função, não caps antigos.
- O dublê `run-local-sem-google.py` NÃO cobre o `insert_event` importado dentro de
  `api_create_event` (import tardio de `app.calendar.routes` — este está patchado; conferir se
  o servidor local usado é mesmo o script dublê, o launcher pode ter config em cache).

### 235-educamanto (3ª rodada) — Valores reais de som/iluminação            (branch · 2026-08-14 · migration `b7e3a91d5c24` reescrita)

**Motivação.** O dono entregou `EspecificacoesEducamanto.md` com os valores e riders reais dos
4 casos de som/iluminação — e eles NÃO são aditivos (som+luz 4.200 < 750 + 2.150 + 2.150), com
a equipe técnica já dentro. O modelo por blocos independentes + técnicos avulsos foi
substituído por **tabela única por combinação** em `pricing_config['educamanto_som_luz']`
(4.200/2.900/2.900/750), custo com margem em cima, cobrado POR DIA de evento. As 12 colunas
`custo_som_*`/`custo_iluminacao_*` saíram do musical (migração reescrita — ainda não aplicada
em produção); os PROVISÓRIOS de técnicos e áreas morreram; os riders viram os textos reais do
PDF e a cobertura (≈300 m²/150 pessoas) é impressa só quando o som é da Manto. Editável na
tela de Configurações de Preços. Gabarito novo: UAA 1d/1s tudo Manto = 16.700/19.800
(verify_235: 36/36). **Gate restante**: custo do cenário + divisão personagens×produção.

### 235-educamanto — EducaManto por responsabilidades            (branch 235-educamanto-responsabilidades · 2026-08-13 · migration `b7e3a91d5c24`)

**Motivação.** Os pacotes por nível (Master/Intermediário/Econômica) engessavam a venda: o
cliente que queria o espetáculo completo com a própria iluminação não cabia em nenhum pacote.
O dono pediu a reestruturação completa (conversa de 13/08/2026, esteira SDD completa em
`specs/235-educamanto-responsabilidades/`).

**O que mudou.**
- **Musicais** (`educamanto_musicals`, rename com ids preservados) substituem os 22 pacotes; a
  migração poda Intermediário/Econômica/cópia órfã e move Som/Catering/Transporte para colunas
  ou regra. `Recalcular` de snapshot v1 mapeia por id preservado ou prefixo do nome.
- **Responsabilidades** som/iluminação/alimentação/cenário (Manto×contratante) ligam/desligam
  blocos de custo; **matriz técnica** de 4 casos (sonoplasta fixo); headcount de ensaio
  (personagens+produção+ensemble) ≠ headcount do evento (+técnicos).
- **Fechamento preservado** (margens, desconto>3d, teto do acréscimo, ceil100, ÷0,84); novo:
  ensaios ×`num_ensaios` (mín. 2, **não** escalam com dias do evento), caminhão SP R$ 800
  (`pricing_config['transporte']['caminhao_sp']`), fora de SP 2 vans + adicional por pessoa 1×,
  à vista −5% **calculado** (era só texto no PDF).
- **Snapshot v2** multi-configuração **recalculado no servidor** (fim da confiança no payload
  do cliente); v1 re-renderiza intacto. PDF v2 por configuração com "o que levaremos"/"mínimo
  exigido", avisos fixos (palco 5×4, camarim=headcount, som área X/Y, visita técnica), dias
  zerados ocultos, observação com transbordo.
- **Contratação Manto embutida**: reusa `app.orcamento.quote_ops.calculate_quote` com
  `nota_fiscal=False`/`fora_sp=False`; NF única sobre a soma por duração (FR-016).
  `PerformersEditor`/`AcrescimosEditor` extraídos de `OrcamentoCalculadoraPage` para
  `components/orcamento/` (fonte única, render idêntico).
- **RBAC**: breakdown/custos cortados **no servidor** para não-superadmin (`_cortar_breakdown`);
  tela de musicais mostra custos só a superadmin.
- **Jinja do EducaManto desligado**: templates removidos, rotas viram 301 para o SPA — morre a
  réplica JS da fórmula (que divergia do Python no transporte e no headcount).

**Regras de negócio novas.** Nível não existe mais em lugar nenhum (fim da detecção por
substring no nome); alimentação da contratante é negociada com o vendedor; camarim obrigatório.

**Pegadinhas.**
- `PROVISORIO` (grep) em `pdf_textos.py` + colunas de iluminação/cenário zeradas + divisão
  personagens×produção dos musicais ≠ UAA: **gate de deploy** — dono ainda envia os valores
  (técnicos, áreas X/Y do som) e revisa os textos.
- O default do model `discount_days` virou 3 (paridade com produção; era 2 e pacote novo
  nascia diferente).
- `verify_235.py` (specs/235) roda 34 checagens contra `manto_local`, incluindo re-derivação
  independente da fórmula; a senha local do SUPERADMIN agora é `verify-235-senha`.
- Havia colisão de numeração: a migration `f4a8d61c9e27` (quantidade de figurinos) se dizia
  "feature 235" no docstring — esta entrada usa **235-educamanto** para desambiguar.

### 225g — Fotos já na abertura do pedido, nos três tipos            (main · 2026-08-12 · sem migration)

**Motivação.** *"Gostaria que nos 3 modos de input fosse possível adicionar fotos: opcional, pode
adicionar mais de uma, importante essas fotos seguirem o padrão de compressão para não pesar
tanto."*

**O que faltava.** Anexar foto só existia **depois** de o pedido ser criado, na tela de detalhe —
e lá o anexo passa por `pode_executar_pedido`. Ou seja: quem abria o pedido (comercial, casting)
muitas vezes não conseguia anexar nada ao próprio pedido. A foto do defeito, que é o enunciado da
manutenção, ficava de fora justamente de quem a tinha no celular.

**Onde ficou.** Logo abaixo do campo de detalhes, nos três tipos. É continuação do enunciado
("é este defeito", "é esta peça"), não anexo administrativo no fim do formulário.

**A criação trocou de contrato: JSON → `multipart/form-data`.** O formulário passou a carregar
arquivo, e manter os dois caminhos seria dois contratos para a mesma rota. Consequência a
lembrar: **todo campo chega como string**. Os resolvedores já tratavam ausente e `""` como "sem
valor", mas engasgariam com a string `"null"` — por isso o front **omite** campo vazio em vez de
mandar `null`. O teste 2 do verify confere um pedido com todos os campos preenchidos, um por um,
porque uma regressão aqui perde evento/prazo/responsável **em silêncio**.

**Validação antes de criar.** `validar_fotos` roda com o pedido ainda inexistente: se a terceira
foto for um `.exe`, o pedido inteiro é recusado e nada é salvo. O contrário — pedido salvo com
duas fotos e uma mensagem de erro — deixaria lixo que ninguém iria limpar.

**Uma linha de histórico, não N.** `add_fotos_iniciais` não reusa `add_anexo` de propósito: N
fotos gerariam N linhas "Foto do andamento." embaixo da linha de abertura, dizendo a mesma coisa
N vezes. As fotos aparecem na grade de Fotos, e o histórico ganha "3 fotos anexada(s) na
abertura.".

**Compressão: a do app, sem inventar outra.** `storage.save_file` já reduz para 1200px de lado
máximo e JPEG qualidade 85. Medido no verify: **3000×2000 / 286 KB → 1200×800 / 26 KB**. E no
navegador, com duas fotos de 2400×1600 vindas do formulário real: **1200×800, 74 KB cada**.

**Bug pego pelo próprio teste.** `FIGURINO_ANEXO_FOTO` não estava importado em `producao_ops` —
`NameError` na primeira foto. Passou pelo `py_compile` porque só quebra em execução.

**FURO CONHECIDO — `.heic` não é comprimido.** `FOTO_EXTENSIONS` aceita `.heic`/`.heif` (formato
nativo do iPhone), mas `_COMPRESS_EXTS` do `storage` é só `{jpg, jpeg, png, webp}`: o
`_compress_image` devolve `None` na porta e o arquivo original é gravado inteiro. Medido: **900 KB
sobem, 900 KB ficam.** Isto é **anterior a esta feature** e vale para todo upload do app, não só
aqui. Na prática o iOS Safari costuma transcodificar para JPEG em upload web, então o caso comum
não é atingido — mas um `.heic` vindo de um Mac passa direto. Fechar isso exige `pillow-heif` no
`requirements.txt` (dependência nativa, com risco de build no Railway) e acrescentar as duas
extensões a `_COMPRESS_EXTS`. **Decisão pendente do cliente**, por isso não foi feito junto.

**Verificação.** `scripts/db/verify_fotos_na_abertura.py` contra `manto_local` — **41/41**:
foto opcional nos três tipos, multipart preservando todos os campos, campo omitido virando nulo,
a redução de 3000×2000 medida no arquivo salvo em disco, três fotos com uma linha só de
histórico, `.exe` barrando o pedido inteiro sem deixar órfão, campo de upload vazio não criando
anexo fantasma. Regressões: `verify_producao_figurinos.py` 70/70 e `verify_pedido_compra.py`
64/64. No navegador, o fluxo real com `DataTransfer` no input.

### 225f — Um menu só para produção, manutenção e compra            (main · 2026-08-12 · sem migration)

**Motivação.** *"Não estou vendo a necessidade de 2 menus diferentes. Acho melhor unificá-los."*
Está certo, e a 225c é que tinha errado: ela criou "Pedidos de Compra" como item separado no
mesmo dia em que decidiu que a compra seria o **terceiro `kind` da mesma tabela**. Dois itens de
menu para uma tabela só é porta duplicada — o usuário tem de escolher a porta antes de saber que
as duas dão no mesmo cômodo.

**O que ficou.** Um item, **"Produção e Compras"**, em `/figurinos/producao`. O rótulo cita a
compra de propósito: com um menu só, ele é o único letreiro que ela tem, e ninguém procurando
onde pedir uma compra clicaria em "Produção de Figurinos".

**A aba mudou de lugar — foi para a URL.** Era `useState`; virou `?tipo=`. Isso é o que permite
`/figurinos/producao?tipo=compra` ser um link de verdade: o item de menu que morreu virou esse
link, e é para ele que **`/compras` redireciona** (`<Navigate replace>`) — a rota já circulou em
favoritos, e é ela que mantém "abrir direto nas compras" possível de qualquer lugar. A troca de
aba usa `replace`, para quatro cliques não deixarem quatro paradas no botão Voltar.

**A aba ativa pré-seleciona o tipo no diálogo** de "Novo pedido" — quem está em Compras e clica
já encontra "Comprar" marcado. Mas o seletor dos três **deixou de ser escondível** (`tipoFixo`
virou `tipoInicial`): com um menu só, é ali que a pessoa descobre que existe pedido de compra.
Sugestão, não trava.

**O que não mudou.** Nada de backend, nada de banco: os três tipos, os três fluxos, o RBAC e o
detalhe compartilhado (`/figurinos/producao/:id`) seguem como a 225c os deixou. Isto é
navegação. O breadcrumb do detalhe é que passou a voltar para a aba de origem.

**Verificado no navegador**: `/compras` → `/figurinos/producao?tipo=compra` com a aba Compras
ativa; cada aba escrevendo seu `?tipo=` e trocando os chips de situação junto (Compras mostra
"Comprados/Recebidos", Manutenção esconde "Aprovados"); "Tudo" limpando o parâmetro; e o deep
link `?ficha=` continuando a cair em Manutenção com a faixa "Mostrando só o figurino".

### 225e — Hotfix: menu "Ferramentas" cortado atrás da barra lateral            (main · 2026-08-12 · sem migration)

**Sintoma.** No detalhe do evento, o menu "⋯ Ferramentas" abria com o texto cortado no meio da
palavra ("cronizar", "ortar elenco", "firmar dados do"). Relatado como *"não acontece na minha
tela que é gigante, mas na tela de outros usuários tá cortado"* — e essa frase é o diagnóstico.

**Não é o 220b de volta.** Aquele era empate de `z-index` com a régua de abas, e o sintoma era
uma faixa horizontal embaçada no meio do menu. Este corta na vertical, sempre do lado esquerdo, e
tem outra causa.

**Causa.** O painel era `absolute right-0`: ancorado à direita, ele **cresce para a esquerda**. O
cabeçalho do evento é `flex flex-wrap justify-between` — em tela larga o grupo de ações fica na
mesma linha do título, lá na direita, e há espaço de sobra à esquerda. Quando a largura aperta (ou
o título é comprido, como o do relato, com três personagens), o grupo **quebra para a linha de
baixo e vai para o começo do conteúdo**. Aí o painel de 208px cresce a partir de x=403 para trás,
chega em x=195 — e a área de conteúdo só começa em 256, porque a barra lateral é
`fixed left-0 w-64 z-40`. Os 61px que sobram não saem da tela: ficam **atrás** da barra, que
ganha de `z-30` do painel por ter z maior. Daí o texto começar no meio da palavra.

**Medição (antes).** vw=1280: gatilho `[280,403]`, painel `[195,403]`, `main.left=256`,
61px escondidos, e `elementFromPoint` no ponto do primeiro item devolvendo o `NAV` da sidebar.

**Correção.** O lado da abertura passa a ser medido. `useLayoutEffect` (antes da pintura, para não
piscar do lado errado) compara a largura do painel com o espaço até a borda da **área de
conteúdo** — lida do DOM via `closest("main")`, e não repetindo os 256px em número, para não sair
de sincronia com o `lg:pl-64` do `AppLayout`. Não cabendo à esquerda e cabendo à direita, o painel
vira `left-0`. Sem espaço dos dois lados, fica no padrão da direita.

Subir o painel para `z-50` resolveria o corte e criaria coisa pior: um menu flutuando por cima da
navegação. O que estava errado era o lado, não a camada.

**Medição (depois).** vw=2560 → âncora direita, painel `[547,755]`, 0px escondidos (o
comportamento de antes, preservado). vw=1920/1280/1100/900 → âncora esquerda, 0px escondidos,
**0 de 10 itens cobertos** em todas. Kebabs de ícone do catálogo (o uso original, na ponta direita
do card) seguem abrindo para a esquerda, 0 cobertos.

**Pegadinha de quem for medir isto de novo.** Na aba Árvore do catálogo os kebabs dos nós
recolhidos continuam no DOM dentro de um contêiner `overflow-hidden` com `height:0` e
`opacity:0`. Abrir um deles por script dá um menu "coberto" que **não é bug nenhum** — é um menu
dentro de um nó fechado. Filtre com `checkVisibility({ checkOpacity: true })` antes de concluir
qualquer coisa.

### 225d — Espaçamento padrão nas telas coladas na sidebar, e uma só busca de figurino            (main · 2026-08-11 · sem migration)

**Motivação.** Dois relatos: *"todas as páginas têm uma distanciazinha da barra lateral, essa está
sem"* (apontando a Produção de Figurinos) e *"preciso que absolutamente todos os lugares que
tenham busca de figurino sigam o padrão de outras páginas"*.

**Espaçamento.** `AppLayout` renderiza `<main className="min-h-screen">` **sem padding**: o
espaçamento é de cada página. A auditoria das 57 achou **6** sem ele — Produção de Figurinos
(lista e detalhe) e as quatro telas de Interações Virtuais; as outras 51 já usavam `p-4 sm:p-6`.
Todas passaram para `mx-auto max-w-<X> space-y-N p-4 sm:p-6`. Os ramos de **carregando e de erro**
levam o mesmo invólucro — senão o esqueleto nasce deslocado e a tela pula quando os dados chegam.
Medido: `paddingLeft=24px` e conteúdo em `left=256px` nas seis, igual à Agenda.

**Busca de figurino.** Havia três aparências para a mesma tarefa: o `<select>` cego do pedido de
figurino/compra, o `FigurinoSheetPicker` (209, lista própria) e o `FigurinoPicker` (215,
`Combobox` do design system). Ficou só o último, promovido de `components/EventDetail/` para
`components/`; o `FigurinoSheetPicker` foi apagado e seus 4 usos no catálogo migraram (a API dos
dois já era a mesma; `ariaLabel` virou opcional com o default antigo). `fichaId` do
`NovoPedidoDialog` deixou de ser string e virou `number | null`, o que dispensou o `fichaOptions`
e as conversões na borda.

O `Combobox` já traz filtro sem acento, teto de 30 resultados, limpar e teclado — o picker da 209
reimplementava tudo isso à mão. São 616 fichas (612 com foto): lista alfabética é inviável e a
escolha é visual, daí a miniatura quadrada (Princípio X.2).

**Pegadinha.** No `Combobox`, `role="option"` fica no `<li>` mas o `onClick` mora no `<button>` de
dentro. Testar com `document.querySelector('[role=option]').click()` não seleciona nada e o campo
volta nulo **em silêncio** — o que quase virou um bug reportado que não existia. Use
`[role=option] button`.

A tabela de onde o `FigurinoPicker` aparece está em `docs/02` → "Padrões transversais do app
interno", junto com o padrão de espaçamento.

### 225c — Pedido de Compra, e a Revisão movida para Marketing            (main · 2026-08-11 · sem migration)

**Motivação.** Três pedidos numa mensagem só: *"essa revisão deve estar em marketing"*; *"a
produção de figurinos deve ser acessível para o comercial, figurino e casting"*; e *"novo pedido
de compra — onde a pessoa pede o que precisa ser comprado, coloca o prazo, coloca pra qual
figurino (ficha) e qual evento está associado (opcionais), e coloca quem é o responsável"*.

**O segundo pedido não virou código.** Conferido antes de mexer: o item "Produção de Figurinos"
já era `isVisible: notRevendedor` (todo papel interno) e `producao_ops.pode_abrir` já liberava a
leitura e a abertura de pedido para qualquer papel interno. Comercial, Figurino e Casting já
tinham acesso — restringir a exatamente esses três tiraria Financeiro, Ensaio, Marketing e
Artista 3D, que hoje veem. Perguntado, o cliente decidiu **deixar como está**.

**A decisão do Pedido de Compra: terceiro `kind`, não tabela nova.** A alternativa (módulo
"Compras" próprio) foi oferecida e recusada. O objeto é literalmente o mesmo da 225 — uma coisa a
fazer, com prazo, responsável, histórico, anexos, vínculo opcional a evento e a ficha, e vínculo
com Gasto Extra. Reusar deu **zero migration** (`kind` e `status` são `String(20)` sem CHECK) e
trouxe de graça o convite no Google Agenda, o painel pessoal da home, os orçamentos comparados e
a soma de gasto aprovado. O preço, explícito: o pedido nasce dentro do módulo de figurino, e é
por isso que ele ganhou **rota própria** (`/compras`) em vez de viver só como uma aba —
comprar tinta de cenário não é assunto da oficina, e obrigar a passar pela fila dela para achar
onde pedir esconderia a porta de entrada.

**O fluxo.** `solicitado → aprovado → comprado → recebido`, com `cancelado` como saída. Entrou
como mais uma lista em `FIGURINO_PROD_FLUXOS`; as transições continuam **derivadas** dela por
`_transicoes_do_fluxo`, sem segunda tabela. Duas escolhas que valem registro:
- **`comprado` é estado ABERTO.** O dinheiro saiu, a coisa não chegou — e é exatamente esse
  intervalo ("comprei, prometeram para sexta") que hoje se perde. Fechar ali apagaria o que
  ainda falta acompanhar.
- **O estado final feliz virou `_fluxo_de(p)[-1]`.** Antes `mudar_status` listava
  `FIGURINO_PROD_PRONTO` na mão para carimbar `done_at`; com três fluxos isso seria a próxima
  coisa a esquecer. Derivar do fluxo faz o carimbo seguir sozinho quando um quarto tipo nascer.

**A regra de permissão que a feature obrigou a criar.** `pode_executar` (FIGURINO/SUPERADMIN) não
serve para compra: quem pede a pedraria e vai buscá-la costuma ser do comercial. Com a regra
antiga, um pedido entregue ao Comercial travaria em "aprovado" para sempre e a feature não
serviria para nada. Nasceu `pode_executar_pedido(user, producao)`, que soma **o responsável pela
própria compra** — e **só em compra**: o teste `verify_pedido_compra.py` §3 existe para provar
que a exceção não vaza para produção (um responsável de produção fora da oficina continua
recebendo 403). Consequência de contrato: `flags.can_execute` do endpoint de detalhe passou a ser
avaliado **para aquele pedido**, não para o usuário em abstrato.

**Aprovar continua sendo só de SUPERADMIN**, inclusive aqui — é o único ponto em que alguém olha
o dinheiro antes de sair, e foi a decisão do cliente ao escolher "com aprovação".

**Onde o ruído foi cortado.** Compra sem responsável avisa **só o Superadmin**
(`equipe_figurino(kind)`) e entra na caixa de entrada do setor apenas para quem aprova
(`resumo_setor`). Mandar "tinta de cenário" para a costureira transformaria o aviso em ruído, e
aviso ignorado deixa de ser lido — mesma lógica que a 225b já aplicava à gravidade. Pelo mesmo
motivo os e-mails ficaram cientes do tipo: um pedido de compra que chega dizendo *"você ficou
responsável por produzir"* manda a pessoa fazer a coisa errada.

**A Revisão em Marketing — e o efeito colateral que se aceitou.** O item saiu da seção "Produção"
e foi para "Marketing", entre "Metas de Frequência" e as Interações Virtuais. Ele mantém
`isVisible: notRevendedor`, e **isso muda quem vê a seção**: como os outros cinco itens de
Marketing são gateados por papel, "Marketing" só existia no menu para
`MARKETING`/`COMERCIAL`/`CASTING`/`SA`; agora aparece para todo papel interno, com "Revisão"
dentro. A alternativa — gatear a Revisão por papel — foi descartada porque quebraria o produto:
`review_ops.can_view` libera qualquer pessoa que esteja em `space.reviewer_ids`, e
`GET /api/revisao/reviewer-options` oferece **qualquer usuário ativo** como revisor. Um convidado
do financeiro perderia a única porta de entrada (a rota `/revisao` não tem guard próprio).

**Verificação.** `scripts/db/verify_pedido_compra.py` contra `manto_local` — **64/64**: o ciclo
inteiro com histórico a cada passo, `comprado` contando como aberto, o retorno de `recebido` para
`comprado` limpando `done_at`, RBAC dos três recortes (Revendedor não abre; Figurino não aprova;
nem o responsável aprova a própria compra), a exceção do responsável não vazando para produção,
`?tipo=compra` na lista de responsáveis, os painéis da home e a trava do Google. Regressão da 225
rodada junto: `verify_producao_figurinos.py` **70/70**. Na tela, o fluxo de ponta a ponta com o
banco real: criar pelo formulário → Aprovado → Comprado → Recebido, com o breadcrumb voltando
para `/compras` e os botões vindo de `transicoes`.

### 235 — O mesmo personagem em vários temas, e quantos figurinos existem dele            (main · 2026-08-11 · `f4a8d61c9e27`)

**Motivação.** Relato: *"foi criado no [tema] normal os personagens Gatuno e Pandy; porém, ao
tentar adicionar os mesmos personagens no Gabby humanizada, não aparece como uma opção"* — e o
pedido de uma terceira visão listando os personagens já criados, mostrando se têm ficha e em
quantos temas são usados, "pra dar uma noção de progressão". Mais: poder marcar na ficha **quantos
figurinos iguais** existem.

**Por que não aparecia.** `CatalogCharacter` é linha-filha de UM tema (`catalog_item_id NOT NULL`).
O único reuso que existia — "adotar item existente" (209, caso Coelho→Alice) — exige que o
personagem seja um **produto com página própria**; Gatuno não é item, é linha de elenco, então a
busca não tinha o que oferecer. Não era bug: a capacidade nunca existiu.

**A decisão de modelo: a identidade de um personagem é a FICHA DE FIGURINO.** Duas linhas de
`CatalogCharacter` apontando para a mesma ficha são o mesmo personagem em dois temas. Foi escolha
consciente contra criar uma entidade "Personagem" nova: a ficha já é a âncora do resto do ERP
(elenco do evento, alerta de "sem ficha", manutenção, produção), e um terceiro cadastro seria uma
segunda verdade sobre quem é o personagem — com nome e foto para manter em sincronia. O preço é
explícito e está na tela: **personagem sem ficha não pode ser reaproveitado**, porque não há o que
afirme que dois personagens de temas diferentes são o mesmo. Isso vira a pendência que o termômetro
mostra (10 dos 38 hoje).

Cada aparição continua sendo uma linha própria — nome, foto, vídeo e ordem podem diferir de tema
para tema, e mexer numa não mexe na outra. Nenhuma coluna nova foi precisa para isso: o `slug` já
é prefixado pelo tema (`unique_character_slug`), e nada impedia duas linhas com a mesma ficha.

**O que o banco disse antes de eu escrever qualquer coisa.** 39 personagens em 458 temas, 29 com
ficha, **0** com página própria, **0** reuso — o cadastro está no começo, então dava para escolher
o modelo certo sem backfill. E **616 fichas cadastradas contra 28 ligadas ao catálogo**: é isso que
define o desenho da aba nova. Ela **não** lista uma linha por ficha (isso é o Banco de Figurinos,
que já existe em `/figurinos`); lista os personagens **do catálogo**, e mostra as 588 fichas de
fora como número de progresso. Quem alcança o acervo inteiro é a busca de reaproveitar.

**Tema ≠ aparição.** Descoberto nos dados durante a verificação: a ficha 488 (Astronauta) é usada
por "Astronauta 1" e "Astronauta 2" **no mesmo tema** — dois performers do mesmo figurino no mesmo
show. A primeira versão do agrupamento contava isso como "em 2 temas". A estrutura passou a ser
`temas: [{tema_id, aparicoes: [...]}]`, o chip do tema mostra `×2`, e daí saiu o alerta que só
existe porque as duas informações ficaram na mesma linha: *"um tema pede 2 ao mesmo tempo, temos
1"*.

**Quantidade na ficha** (`figurino_sheets.quantity`, padrão 1). Não confundir com o `qty` de dentro
de `pieces` — aquele é "2 luvas" DENTRO de um figurino; este é "temos 3 Gatunos". Zero é válido e
significa ficha cadastrada de figurino ainda não produzido (o pedido vive em `figurino_producoes`).
`edit_sheet(quantity=None)` é "não alterar", e não "zerar": o formulário Jinja legado não conhece a
coluna e não pode apagá-la só por não mandá-la.

**Onde ficou.** Terceiro botão 🎭 Personagens ao lado de Cards e Árvore (as duas olham pelo produto
e pela hierarquia; esta olha pelo personagem). No modo Personagens a busca é client-side de
propósito — a lista de temas precisa vir inteira, porque é dela que sai o "usar em outro tema".
Dentro do tema, "Reaproveitar personagem que já existe" vem ANTES de "Novo personagem", reusando o
`FigurinoSheetPicker` (busca visual nas 616 fichas).

**Verificação.** `scripts/db/verify_235_personagens_reuso.py` contra `manto_local`: quantidade no
POST/PATCH/listagem (incluindo PATCH sem o campo preservando o valor, e zero aceito), reuso criando
a segunda aparição com a mesma ficha e slug diferente, recusa com mensagem útil ao repetir no mesmo
tema, a aba agrupando as duas aparições numa linha só, o caso Astronauta e o personagem sem ficha
como pendência. Na tela, roteiro Playwright sobre harness temporário com os dados REAIS do banco:
38 linhas, termômetro, filtros, e o fluxo do pedido de ponta a ponta — buscar "gatuno" → "Usar em
outro tema" → "A Casa Mágica da Gabby (Humanizada)" → `POST {"figurino_sheet_id": 509}`.

### 234 — Trocar fotos de lugar no catálogo: a ordem que nunca era salva, e a grade refeita            (main · 2026-08-11 · sem migration)

**Motivação.** Relato do usuário: *"o esquema para trocar as fotos de lugar está ruim, preciso de
um design melhor disso — além de que ao trocar e salvar, não está mudando."* As duas queixas eram
o mesmo assunto por dois lados: a interação era ruim **e** o resultado dela era descartado.

**A causa do "salvei e não mudou".** `catalog_ops.apply_photos` só gravava `position` **dentro do
`if cover is not None`**. A capa vinha de `cover_photo_id`/`new_photo_cover_index`, e o formulário
React nunca mandava nenhum dos dois: `coverPhotoId` nascia `undefined` e não era hidratado do item.
Então numa edição que **apenas reordenava**, `cover` ficava `None`, a lista `remaining` era
reordenada só em memória e o commit não escrevia posição nenhuma — 200 na API, nada no banco. O
formulário Jinja legado escapava por acidente: o radio de capa tem `{% if loop.first %}checked`, ou
seja, sempre manda `cover_photo_id`. Foi por isso que `verify_142` passava: ele manda a capa
explicitamente. **Regra nova: a posição é sempre regravada no fim, com ou sem capa explícita.**

**A capa deixou de ser um campo.** O banco já dizia que capa é `images[0]` (`CatalogItem.cover_image`),
mas a tela pedia as duas coisas em separado — dava para arrastar uma foto para a frente e a capa
continuar sendo outra. Agora **a primeira foto é a capa**, e "★ Tornar capa" é só um atalho de
"mover para a 1ª posição". O React não manda mais `cover_photo_id` nem `new_photo_cover_index`; o
backend continua aceitando os dois (o Jinja legado depende deles).

**`photo_order` virou lista de tokens.** Cada item é o id de uma foto salva **ou** `new:<i>`,
apontando para o i-ésimo arquivo de `new_photos` — é o que permite uma foto recém-escolhida cair no
**meio** das antigas (antes toda foto nova ia para o fim, obrigatoriamente). Quando a ordem cobre
todas as fotos ela é soberana; quando é parcial (o Jinja, que só lista as existentes) a regra antiga
da 141 continua valendo, inclusive a de promover a primeira foto nova a capa.

**A grade (`CatalogPhotoManager`).** Fotos salvas e novas numa **grade só**, com selo de ordem,
"CAPA" na primeira e "nova" nas não salvas. O arraste saiu do **HTML5 drag-and-drop** (que não
funciona no toque, não anima e não mostra onde a foto vai cair) para o **arraste por ponteiro do
Framer Motion** — o mesmo padrão do quadro de Marketing, com `viewportPoint`/`attributeAtPoint`
agora extraídos para `lib/pointerDrag.ts`. As vizinhas se reorganizam **ao vivo** por baixo do dedo.
Também entraram: botões ‹ › ★ ✕ por foto (teclado/toque), remoção pendente com desfazer, soltar
arquivos do desktop na grade e o selo "alterações não salvas".

**Duas armadilhas do arraste, ambas custaram uma rodada de verificação.**

1. **O card arrastado tapava o próprio alvo.** `elementsFromPoint` devolve a pilha inteira, e o card
   em arraste está por cima com `z-index` do `whileDrag` — como ele também é uma zona de soltura,
   o hit-test respondia sempre "ele mesmo" e nada nunca se movia. Correção: `pointer-events: none`
   no card enquanto ele é arrastado (o gesto sobrevive porque o Framer escuta a `window`).
2. **`onDrag` dispara a cada quadro, não a cada movimento.** Medir as vizinhas ao vivo lia caixas no
   meio da animação de troca, e a foto oscilava entre duas posições — soltava um lugar antes do
   pretendido. Correção: as células da grade são medidas **uma vez**, no `onDragStart`, em
   coordenadas de página (a grade tem sempre o mesmo número de espaços; o que muda é quem ocupa
   cada um).

**Adoção de foto por personagem** (arrastar da galeria até o personagem) continua existindo, mas a
mutação subiu para `AdminCatalogoFormPage`: quem detecta o alvo agora é o card arrastado, e o painel
só recebe `photoDropTargetId`/`adoptingCharacterId`/`photoDropError` para desenhar realce, spinner e
erro.

**Verificação.** `scripts/db/verify_catalogo_fotos_ordem.py` contra `manto_local`: criação com
tokens, **PATCH que só reordena e sem campo de capa** (o bug), foto nova intercalada por `new:0`,
remover+reordenar no mesmo salvamento e o caminho Jinja legado com capa explícita. Na tela, roteiro
Playwright sobre um harness temporário (cache do TanStack pré-carregado, sem login): reordenação ao
vivo, ordem após soltar, ‹ ›, ★, remover/desfazer, realce do personagem, mobile sem rolagem
horizontal e o corpo do multipart enviado ao salvar.

### 233 — Coordenadora sem ver o figurino, e o convite que nunca era enviado            (main · 2026-08-11 · sem migration)

**Motivação.** Relato: a coordenadora do evento 1192 entra nele pelo portal e **não consegue ver os
figurinos**; e na tela interna o cargo dela não aparece como aceito nem como pendente. A hipótese
do usuário: *"imagino que tenha faltado o pessoal do casting clicar em convidar — mas acho que
podemos nos blindar disso. Talvez quando preencherem a pessoa e o valor, automaticamente
convidar."* A hipótese estava certa na origem e errada no culpado — ninguém esqueceu de clicar,
porque **nenhuma tela pedia o clique**.

**Duas causas empilhadas.**

**1. Regressão da 230 (minha).** A 230 trocou a regra da agenda e do histórico para
`nao_recusada()` — mas `get_figurino` ficou com a trava antiga, `invite_status.in_(["accepted",
"pending"])`. Como o cargo dela tem `invite_status = NULL`, o resultado foi o pior dos dois mundos:
a 230 passou a mostrar o evento na agenda **com** o link "Ver ficha de figurino", e o link caía em
403 *"você não está escalado neste evento"*. Antes da 230 o evento não aparecia, então o link
morto não existia — eu criei o caminho e esqueci de abrir a porta no fim dele. Reproduzido e
corrigido: agora ela vê as 2 fichas do elenco (Mulher Algodão Doce → Mel Gomes, Mulher Sorvete →
Iara Oliveira).

**2. O cargo nasce com pessoa e sem convite.** A tela de casting **já** convidava sozinha
(`assign_talent_to_role` marca `pending` e dispara o e-mail desde sempre). O que não convidava eram
os dois caminhos que montam o elenco **junto com o evento**: `_create_roles_from_input` /
`_apply_default_roles` na criação e `_reconcile_characters` na edição. Eles gravavam `talent_id` +
`assigned_at` e paravam ali. É a origem dos 26 cargos futuros sem convite que a 231 mediu — e o
efeito era invisível dos dois lados: para a produção o cargo parecia resolvido; para a pessoa, o
evento não existia.

`casting_ops.convidar_recem_escalados()` passa a ser chamada nos dois caminhos, depois do commit,
usando a **mesma lista** `assigned_now` que eles já montavam para avisar de conflito de horário —
ou seja, a lista que sabe quem é realmente novo.

**Não exijo o cachê preenchido, ao contrário do que o pedido dizia ao pé da letra.** A pré-escala do
**coordenador** não tem campo de cachê (`_apply_default_roles` cria o cargo só com `talent_id`), e
era exatamente esse o caso que originou o relato: gatilho em "pessoa **e** valor" deixaria a
Miminha de fora outra vez. A regra virou "pessoa escalada, evento no futuro" — a mesma da tela de
casting, que também não olha o cachê. O e-mail de convite já omite a linha do valor quando ele
ainda não existe.

**Travas do convite automático.**

- **Só cargo sem convite nenhum** (`invite_status IS NULL`): quem está `pending`, `accepted` ou
  `rejected` não pode ser reiniciado por uma edição de evento.
- **Só evento que ainda vai acontecer**: editar evento antigo (ajuste de cachê, troca de ficha) é
  rotina, e "confirme sua presença" para um show da semana passada é ruído.
- **E-mail só depois do commit**, e só para os cargos que **esta** chamada marcou. A primeira versão
  reconsultava por `invite_status == "pending"` depois do commit — isso pegaria também quem já
  estava convidado antes, e reenviaria convite a cada edição de evento. Corrigido guardando as
  linhas marcadas.
- Registra `EventLog` "Convite automático para X (personagem) ao ser escalado no evento", para o
  histórico do evento não ter e-mail sem dono.

**Efeito colateral bom.** Com o convite saindo na escalação, o lembrete automático da 231 passa a
alcançar essas pessoas: ele só cobra quem está `pending`, e antes elas ficavam em `NULL`, fora do
alcance de qualquer cobrança.

**Verificação.** `verify_233_convite_automatico.py` 15/15, com `send_invite_email` dublado e toda
escrita desfeita no fim: o caso real do evento 1192 (a coordenadora deixando de receber 403 e vendo
as fichas, com o link da agenda concordando com a tela); quem recusou seguindo fora; o convite
marcando `pending`, disparando o e-mail e registrando no log; reexecutar não reenviando; e evento
passado sendo ignorado sem e-mail e sem alterar o cargo. Sem regressão: `verify_176` 41/41,
`verify_227` 19/19, `verify_230` 10/10, `verify_231` 19/19, `verify_232` 17/17.

### 232 — Avaliação por partes: a etapa 2 deixou de ser destino e virou cartão abaixo da dobra            (main · 2026-08-10 · sem migration)

**Motivação.** Relato: *"em algum momento da migração deu problema nas avaliações que as pessoas do
portal fazem. Antes era feita a avaliação, além da geral, por partes."*

**O que os dados dizem — e o que eles NÃO dizem.** A etapa 2 não morreu: as seis categorias
continuam recebendo nota, e a taxa de conclusão até **subiu** com o React (81% das avaliações
feitas a partir de 28/07 têm `detail_submitted_at`, contra 71% antes). Última etapa 2 registrada:
06/08. Então o problema não é o backend nem a gravação — conferido também que `submit_rating`
(etapa 1) não marca `detail_submitted_at`, ou seja, a métrica mede etapa 2 de verdade.

**O que realmente se perdeu: o caminho.** Comparando tela a tela com o Jinja (`rate.html` e
`rate_detail.html`):

| | Jinja (antes) | React (depois da 191) |
|---|---|---|
| Botão principal da nota geral | **"Enviar e avaliar em detalhes →"** | "Enviar avaliação" |
| Desvio | "Só enviar a nota geral" (`skip_detail`) | não existia |
| Depois de salvar | **redirect** para a página das partes | mensagem "Avaliação enviada. Obrigado!" e um cartão "Detalhar (opcional)" anexado **abaixo** |
| Categoria `texto` | **"🎭 Show no geral"** + "Falar sobre coreografia, posicionamento, texto e interações" | "Texto / roteiro", sem explicação |
| CTA da etapa 2 | "Enviar avaliação completa ✓" | "Enviar detalhamento" |
| Saída da etapa 2 | "Pular — já enviei o suficiente" | — |

Ou seja: detalhar era o **padrão** e virou **opcional abaixo da dobra**, atrás de um "Obrigado!"
que se lê como fim. Quem não rolava a tela nunca via as partes.

**O que mudou.** A etapa 2 volta a ser destino, sem voltar para duas páginas: o botão principal
salva a nota geral **e rola até o bloco das partes** (`scrollIntoView`, respeitando
`useReducedMotion`), com "Só enviar a nota geral" como desvio explícito. Restaurados também os
rótulos com emoji (👗 Figurino · 🎵 Som · 🎭 Show no geral · 🎭 Colegas artistas · 🧑‍💼 Coordenação ·
💄 Maquiagem), a explicação embaixo de "Show no geral", o cabeçalho "Avaliação detalhada", a linha
"Você deu N estrelas para este evento", o CTA "Enviar avaliação completa ✓" e o "Pular — já enviei
o suficiente".

**`texto` é a correção mais silenciosa e a mais importante.** A coluna guarda 42 registros feitos
sob a pergunta "Show no geral — coreografia, posicionamento, texto e interações". Rebatizá-la de
"Texto / roteiro" fez as pessoas passarem a responder outra coisa **na mesma coluna** — o dado
histórico e o novo deixariam de ser comparáveis sem que nada quebrasse.

**Pegadinha do `scrollIntoView`.** O bloco das partes só existe no DOM **depois** do sucesso da
etapa 1, então a rolagem vai dentro de dois `requestAnimationFrame` — sem isso ela dispara antes do
React pintar o alvo e a tela fica parada, que é exatamente o sintoma que a feature conserta.

**Verificação.** `tsc --noEmit` limpo e build verde em `apps/portal`. Três estados conferidos na
tela a 375px com entry Vite temporária (apagada depois), com dublê de rede para o POST da nota
geral: (1) avaliação nova → dois botões, sem bloco de partes; (2) nota geral enviada → bloco das
partes aparece com as seis categorias, as quatro pessoas do elenco nos três grupos, "Você deu 4
estrelas", CTA e "Pular"; (3) fora do prazo → tudo em leitura, sem botão de envio, com
"Avaliação completa enviada".

**Não verificado.** A **rolagem** não é observável no painel de browser desta sessão: ele não aplica
scroll nenhum (`window.scrollTo(0, 200)` deixa `scrollY` em 0, com documento de 1703px em viewport
de 812px). Confirmei o que dá para confirmar — o alvo do `ref` existe, é o cartão certo (único
`.scroll-mt-4` da página, com `scroll-margin-top: 16px` aplicado) e o `scrollIntoView` roda sem
erro. O comportamento em si precisa de um olhar no celular.

### 231 — Quem ainda não confirmou: painel para o casting e cobrança automática sem spam            (main · 2026-08-10 · `e3f7c25a8b90`)

**Motivação.** Do relato do usuário: *"o ideal é de fato que todo mundo confirmasse, mas nem todos
confirmam. Muitos recebem o convite e não estão aceitando no portal."* Os números confirmam: **41
das 78 escalações futuras estão sem confirmação** — 15 com convite enviado e sem resposta, 26 com
convite **nunca enviado** (concentrados em 3 colaboradores fixos, que a produção escala direto). E
do lado de dentro não havia lista: o sistema só mostrava "X/Y confirmadas" **dentro de cada
evento**, na aba Resumo, então descobrir quem falta na semana exigia abrir evento por evento.

**O painel.** Novo `SectorPanel` "🙋 Confirmações pendentes" na home, ao lado do de Casting, com os
eventos de hoje em diante. Cada linha diz **quem** falta, **qual** evento, a urgência (o mesmo
`getUrgency` do resto da home) e — o que torna a lista útil — **a ação certa para cada caso**:

- convite enviado e sem resposta → botão **"Cobrar no WhatsApp"**, com a mensagem já escrita;
- convite nunca enviado → botão **"Enviar convite"**, que leva ao evento (aqui quem precisa agir é
  o casting, não a pessoa).

A linha também mostra quantos lembretes automáticos já saíram, para ninguém cobrar de novo quem o
robô acabou de cobrar.

**A regra do e-mail, e por que ela é assim.** O pedido foi explícito — *"não quero ficar spammando
as pessoas"*. Cinco travas, todas em `app/calendar/invite_reminders.py`:

1. **Só quem já recebeu o convite** (`invite_status="pending"`). Cargo sem convite (`NULL`) nunca
   recebe e-mail automático: o primeiro contato é o convite, e mandá-lo é decisão de quem escala.
2. **Só na semana do evento** — entre 24h e 7 dias. Antes é ruído; depois, e-mail já não resolve.
3. **No máximo 2 lembretes por convite**, com 3 dias de intervalo.
4. **No máximo 1 e-mail por pessoa por dia**: quem tem três eventos sem responder recebe **um**
   e-mail com os três. É a trava que mais importa contra a sensação de spam.
5. **Só entre 9h e 20h** de Brasília.

Na cópia de hoje isso dá **7 e-mails** para 37 pendências no painel — a desproporção é o ponto.

**Decisões que valem o registro.**

- **Uma consulta só** alimenta o painel e o e-mail (`escalacoes_sem_confirmacao`). Se cada um
  tivesse a sua, o painel cobraria quem o robô já cobrou — ou o contrário.
- **Corte de data próprio, não o `dashboard_cutoff()`** dos outros painéis: aquele vale
  `release_date` (01/06/2026 hoje), e com ele a lista vinha com **59 eventos que já aconteceram**.
  Ninguém cobra confirmação de evento de junho. Aqui é da meia-noite de hoje para a frente, o que
  mantém o evento de HOJE ainda não confirmado — o mais urgente que pode existir na tela.
- **`invite_status` NULL exige `or_` explícito**: em SQL `NULL != 'accepted'` é NULL, não
  verdadeiro, e o cargo sem convite sumiria justamente da lista feita para encontrá-lo.
- **A marcação só acontece depois do envio dar certo** — e-mail que não saiu não gasta a cota de
  lembretes daquele convite.
- **Trava atômica em `site_settings`** (mesmo `UPDATE` condicional de `_claim_auto_sync`): a
  produção roda 3 workers do gunicorn e, sem ela, os três mandariam o mesmo lembrete. Num recurso
  cujo requisito é "não spammar", este é o detalhe que decide.
- **A thread acorda de hora em hora**, não de 24 em 24: quem decide se hoje já teve rodada é a
  trava. Um laço diário perderia o dia inteiro se o container reiniciasse no meio dele.
- **Desligável sem deploy** por `INVITE_REMINDERS_ENABLED=false`, e já nasce **desligada** em
  ambiente que suprime e-mail — senão um processo local apontado para o espelho cobraria artista de
  verdade.
- **Assunto truncado em 42 caracteres**: título de evento aqui chega com 140 ("TURMA DO PETER
  RABBIT - GORRO VERDE + TURMA DO PETER RABBIT - BLUSA AZUL + ..."), e o que sobraria na caixa de
  entrada seria o nome do personagem no meio da frase, não o pedido.

**Migration `e3f7c25a8b90`**: `event_roles.invite_reminder_at` + `invite_reminder_count` (memória
por convite) e `site_settings.invite_reminder_run_at` (a trava). Três colunas, nenhuma obrigatória.

**Verificação.** `verify_231_lembrete_confirmacao.py` 19/19, com o envio **dublado** e as marcações
desfeitas no fim: painel sem evento passado/cancelado/ensaio/dispensado e sem quem já aceitou ou
recusou; elegibilidade só com convite enviado, só na janela de 24h–7d, respeitando o teto; um
e-mail por pessoa; rodar de novo no mesmo dia não cobra ninguém; o segundo worker vê a rodada já
feita; e o corpo citando o evento, levando ao portal e dizendo que recusar também ajuda. Sem
regressão: `verify_176_portal_artista` 41/41 e `verify_230` 10/10. `tsc --noEmit` limpo e build
verde em `apps/internal`. Painel conferido na tela a 375px: sem vazamento horizontal, os três
estados (sem convite / sem resposta / com lembrete já enviado) com a ação certa em cada um, e o
link do WhatsApp com a mensagem pronta.

**Achado à parte, não corrigido.** Qualquer script que chame `create_app()` **sobe as threads de
fundo** — inclusive `calendar-sync`, que fala com o Google Agenda de verdade. O guarda existente
(`FLASK_ENV == "development"`) não pega scripts, que rodam sem essa variável. Nesta sessão nada
disparou (`calendar_auto_sync_at` seguia no horário do espelho, 08/08 17:02), porque os scripts
terminam antes dos 15s de espera da thread — mas isso é sorte de temporização, não proteção. A 231
não cai nessa armadilha (nasce desligada quando o e-mail está suprimido), e o
`run-local-sem-google.py` cobre o servidor, não os scripts.

### 230 — O portal passa a seguir a escala, não o convite            (main · 2026-08-10 · sem migration)

**Motivação.** Investigando o relato da 229 apareceu um terceiro estado de convite que ninguém
tinha considerado: `invite_status = NULL`, convite **nunca enviado**. Ele não entrava em lista
nenhuma do portal — "Convites" exige `pending`, "Próximos eventos" e "Histórico" exigiam
`accepted`. Resultado: artista escalado que não vê o próprio evento. A reclamação dela, *"não
consigo ver para aceitar os próximos eventos"*, estava **certa**, e o diagnóstico da 229 (que
concluiu não haver nada pendente) estava incompleto.

**O fato que decidiu a regra.** A Planilha de Pagamentos **ignora o convite**: `_pagamentos_query`
(`app/financeiro/routes.py:820`) filtra só talento preenchido + evento não cancelado + mês. Ou
seja, o dinheiro segue a **escala**. A tela de avaliação já concordava com isso (`owned_role` usa
"não recusado"). O portal era o único lugar exigindo aceite — e por isso escondia do artista
evento que ele ia fazer, ou que já tinha feito **e recebido**.

Números do espelho (08/08/2026), antes da correção:

| | cargos | talentos | cachê |
|---|---|---|---|
| passados, não aceitos, invisíveis no histórico | 97 | ~39 | R$ 36.910 |
| futuros com convite nunca enviado, invisíveis em tudo | 26 | 3 | R$ 2.700 |
| avaliáveis que nenhuma lista mostrava (crachá sem destino) | 11 | 7 | — |
| recusados sendo pagos | **0** | — | — |

O caso da relatora em agosto: a planilha tinha **8** cargos dela (R$ 3.000) e o portal mostrava
**2** (R$ 700) — e um dos escondidos já estava marcado como **pago** (R$ 350). Depois da mudança:
histórico 17 → 20 itens, total R$ 6.180 → R$ 7.180, próximos eventos 0 → 4. O caso mais extremo é
um colaborador fixo cujos convites nunca são enviados: histórico 3 → 50 itens, R$ 2.450 → R$ 23.230,
próximos 0 → 23. O portal dele era praticamente vazio.

**O que mudou.** `portal_ops.nao_recusada()` virou a fonte única da cláusula (era duplicada em
`portal_ops` e `portal_rating_ops`), e as listas de `get_agenda` (`upcoming`/`past`) e de
`get_historico` passaram a usá-la em vez de `invite_status="accepted"`. Convites continua listando
só `pending` — é o que precisa de resposta. Cargo **recusado** segue fora de tudo: quando alguém
recusa, o casting troca a pessoa, e é por isso que não existe cargo recusado sendo pago.

`_role_summary` passou a expor `invite_status`, porque a lista agora inclui escalação não aceita e o
mesmo evento pode aparecer em "Próximos" **e** em "Convites". Sem explicação isso lê como defeito,
então o card futuro com convite `pending` ganhou a linha "Falta responder este convite ›" apontando
para a aba. Convite `NULL` **não** ganha aviso: não há o que o artista responder — quem tem que agir
é o casting.

**Pegadinha corrigida de carona.** `get_historico` não tinha o filtro de evento cancelado que
`get_agenda` já tinha desde a 224. Com a regra antiga o furo era pequeno (só cancelado já aceito);
ampliar para "não recusada" sem isso passaria a **somar no total de cachê** evento que não
aconteceu — e que a planilha também não paga. O filtro entrou junto.

**Verificação.** `verify_230_portal_segue_escala.py` 10/10: cláusula única nos três lugares; o
evento não aceito aparecendo no histórico; **portal e planilha fechando com o mesmo número de
cargos e a mesma soma** (13 cargos, R$ 8.580 no mês testado); cargo futuro sem convite aparecendo
em "Próximos" e **não** em "Convites", com `invite_status=None`; recusado fora de tudo; e nenhum
talento (de 120 ativos varridos) com evento avaliável fora do histórico. Sem regressão:
`verify_176_portal_artista` 41/41 e `verify_227` 19/19. `tsc --noEmit` limpo em `apps/portal`. Os
três estados do card conferidos na tela (aviso só no `pending`), contraste do aviso 5,88:1 no claro
e 11,21:1 no escuro.

### 229 — "Não consigo avaliar": o botão existia numa aba, e a artista estava olhando a outra            (main · 2026-08-09 · sem migration)

**Motivação.** Relato de uma coordenadora: *"meu acesso ao portal está travado. Não consigo avaliar
nem ver para aceitar os próximos eventos, nada. Fica só nessa tela e travado."* Com o print da tela
e os dados dela, nada estava travado no sentido técnico — mas a leitura dela era justa, porque a
tela não oferecia saída nenhuma onde ela estava olhando.

**O que o print e os dados dizem.** Ela estava na aba **Agenda**, que tem uma seção chamada
"HISTÓRICO" logo abaixo de "PRÓXIMOS EVENTOS". Nos cartões dessa seção aparecia só "Ver ficha de
figurino" — o link de avaliar existia **apenas na aba Histórico**, a terceira do rodapé, com o
crachá vermelho de 3 pendências aceso. Duas listas com o mesmo nome, e a ação só numa delas: não há
por que procurar a segunda quando você está vendo suas apresentações na primeira.

O resto do relato também fecha sem bug de navegação: os convites dela **não estavam pendentes**
(por isso a aba Convites está sem crachá no print — não havia o que aceitar), e **todo e-mail do
portal aponta para a raiz** (`{PORTAL_URL}/`, ver `email_service.py`), nunca para a tela do convite
ou da avaliação. Ou seja, cada link que ela abria do e-mail ou do WhatsApp a devolvia para a mesma
Agenda — literalmente "fica só nessa tela".

**O que mudou.** `rotuloAvaliacao` + o link com a estrela saíram de `PortalHistoricoPage` para
`components/RatingLink.tsx` (fonte única, Princípio I), e a seção histórico da **Agenda** passou a
renderizá-lo. O componente consulta `usePendingRatings()` por conta própria em vez de receber os
conjuntos por prop: é a **mesma** query key que o crachá da aba lê, então vem do cache e o botão
nunca discorda do número em cima do ícone. Evento futuro não recebe link — avaliar só faz sentido
no que já aconteceu.

Os três estados seguem valendo nos dois lugares: "Avaliar este evento" (na janela de 7 dias),
"Editar minha avaliação" (30 dias) e "Ver minha avaliação" (fora de prazo, leitura).

**Achado que NÃO foi corrigido, porque muda regra de negócio.** `rateable_event_ids`
(`portal_rating_ops.py`) conta escalação **não recusada** — aceita, pendente ou sem convite. Já
`get_historico`/`get_agenda` listam **só `accepted`**. Então um evento passado com convite pendente
é avaliável (entra no crachá, e a tela de avaliação o aceita, porque `owned_role` também usa
"não recusado") mas **não aparece em lista nenhuma**: crachá promete, e não há onde clicar. No
espelho local era exatamente o estado dela — 3 avaliáveis (334, 1188, 1204), todos com convite
`pending`, nenhum entre as 17 apresentações do histórico. Alinhar isso tem consequência nos dois
sentidos (incluir não-aceitos no histórico mexe nos **totais de cachê** exibidos; restringir o
crachá a aceitos tira a cobrança de avaliar de quem nunca respondeu ao convite), então fica
registrado para decisão, não resolvido no escuro.

**Não verificado.** A consulta ao banco de **produção** segue bloqueada pelo classificador, então os
dados vêm do espelho local (08/08 17:02). Ele discorda do print em um ponto: lá os quatro convites
dela estão `pending`, e no print os eventos aparecem em "Próximos"/"Histórico", o que só acontece
com `accepted` — o filtro é de 176/191, então produção o tem. Conclusão: foram aceitos depois do
espelho. Isso não muda o diagnóstico do botão, mas a confirmação final de que ela consegue avaliar
depende de ela abrir o portal.

**Verificação.** `tsc --noEmit` limpo em `apps/portal`. Os cinco casos conferidos na tela a 375px
com entry Vite temporária (apagada depois), reproduzindo a agenda dela: avaliável dentro da janela →
"Avaliar este evento"; avaliado e editável → "Editar minha avaliação"; avaliado fora da edição →
"Ver minha avaliação"; passado fora da janela e nunca avaliado → **sem link**; evento futuro →
**sem link**. Alvos de 44px, sem sobreposição com o link do figurino, sem vazamento horizontal.

### 228 — Excluir pagamento em lote pedia confirmação num alerta do navegador            (main · 2026-08-09 · sem migration)

**Motivação.** Dívida que a própria 226 agravou. A exclusão em lote é a única ação irreversível da
Planilha de Pagamentos, e confirmava com `window.confirm("Excluir N item(ns) selecionado(s)?")` —
contra o Princípio V, que pede diálogo. Enquanto o botão era um "Excluir" escrito por extenso no
topo da tabela, passava. Na 226 ele virou **ícone de lixeira de 44px encostado no "limpar
seleção"**, num rodapé fixo de celular: dois ícones vizinhos, um destrutivo e um inofensivo, no
polegar. E o alerta nativo não diz **quanto** vai sumir nem que parte da seleção está escondida
pela busca — justamente o que a 226 introduziu ao deixar a seleção sobreviver ao filtro.

**O componente já existia, trancado numa página.** `ConfirmDialog` estava dentro de
`GastosRecorrentesPage.tsx`, completo: título, descrição em `ReactNode`, botão vermelho opcional,
`pending` com spinner e `error` renderizado **dentro** do diálogo (que fica aberto para nova
tentativa). Promovido para `@manto/ui` sem uma linha de comportamento alterada — conferido com
`diff` do bloco original contra o promovido, ignorando comentários. Mesmo caminho que `CopyButton`
fez na 189.

**O que o diálogo diz agora.** "Excluir 3 itens selecionados, somando R$ 1.370,50?" · quando há
marcado fora da tela, uma linha em vermelho: "2 itens marcados não estão na tela (o filtro ou a
busca escondeu) e serão excluídos também" · "Não dá para desfazer." O erro do lote de exclusão foi
desviado da faixa de status para dentro do diálogo (`bulkAction.variables?.action === "delete"`
distingue das outras três ações, que continuam usando a faixa).

**Escopo contido de propósito.** Sobraram **37** `window.confirm` no repositório (36 no painel
interno, 1 no portal). Trocar todos de uma vez seria uma migração em massa sem pedido, e cada
troca precisa de `pending`/`error` ligados na mutation certa — não é substituição mecânica. Ficam
inventariados em `05_DIVIDA_TECNICA.md` §7.4, com a ordem sugerida (o que apaga dinheiro ou
registro primeiro).

**Verificação.** `tsc --noEmit` limpo e `vite build` verde em `apps/internal`. Diálogo conferido na
tela a 375px com entry Vite temporária (apagada depois): 343×218 inteiro dentro do viewport, botões
de 44px, "Excluir" no vermelho do tema (`rgb(192,57,43)`), soma correta, "Cancelar" fechando sem
excluir e sem perder a seleção, e o aviso de item escondido aparecendo com busca ativa. O
`data-state="closed"` do Radix confirma que o fechamento funciona — o nó que sobra no DOM é o
artefato conhecido do painel não-compositado, não bug.

### 227 — Foto do portal com ícone quebrado, e o coordenador que não via figurino nenhum            (main · 2026-08-09 · sem migration)

**Motivação.** Dois relatos do mesmo artista no mesmo dia: a foto do perfil dele no portal
aparecia como interrogação, e no evento em que ele era **coordenador** as fichas de figurino não
apareciam. Pareciam dois problemas de cadastro; não eram nenhum dos dois.

**1. A foto: rota errada, e não era só ele.** O portal React pedia a imagem em
`/uploads/talent_photos/…`, que é `@login_required` do **Flask-Login** — sessão de *staff*. Quem
está no portal tem `session["talent_id"]` e nenhum usuário logado, então o navegador recebia um
302 para `/auth/login` no lugar da imagem e o `<img>` caía no ícone quebrado. Confirmado contra
produção: `/uploads/talent_photos/<arquivo>` → 302; `/portal/photo/talent_photos/<arquivo>` → 403
(a rota certa, respondendo sem a minha sessão).

A rota irmã `/portal/photo/<caminho>` existe desde a 176 exatamente para isso, e valida sessão de
talento. Os templates Jinja usavam-na, e `get_figurino` também — mas as fotos **do próprio
talento** ficaram devolvendo o caminho cru na migração para React (159/176/191), em quatro
serializadores diferentes. No banco: **255 dos 259 talentos** têm a foto em `/uploads/…` (todos
quebrados) e 4 têm URL absoluta do Drive (esses funcionavam). Ou seja, o portal estava sem foto de
perfil para praticamente todo mundo, e ninguém tinha relatado.

A correção é uma função só, `portal_ops.portal_photo_url()`, aplicada nos cinco pontos que
serializam imagem para o portal: `_talent_to_dict` (avatar do topo), `get_profile` (perfil e fotos
& documentos), `_media_to_dict` (portfólio), a resposta do upload de foto e `_person_entry` (tela
de avaliação). URL absoluta passa intacta. `get_figurino` largou a cópia local da mesma lógica.
**Nenhum arquivo precisou ser reenviado** — a árvore de uploads está intacta em produção
(conferido baixando duas mídias públicas do catálogo, 200).

**`cnh_file_url` ficou de fora de propósito.** `talent_docs` não está em
`PORTAL_PHOTO_SUBFOLDERS` — documento de talento só sai por `/uploads` com papel CASTING.
Nenhuma tela do portal renderiza esse campo hoje; se um dia renderizar, o certo é uma rota que
confira a posse do documento, não afrouxar a lista de fotos.

**2. O figurino: o coordenador não tem personagem.** No evento relatado — 424, (R&I) MOANA + MAUI,
08/08 — o cargo dele é `character_name='Coordenador'`, `role_type='extra'`, convite aceito. E as
fichas do evento estavam **prontas**: Moana (406) e Maui (407), as duas com foto. `get_figurino`
só juntava as fichas dos personagens *daquele* talento; cargo `extra` não tem personagem, então a
lista voltava vazia e a tela imprimia "Ainda não há ficha de figurino para este evento" — que se
lê como "o figurino não subiu". Pior: a agenda oferecia o link "Ver ficha de figurino" em todo
evento, sem checar se havia algo do outro lado.

Não era erro de digitação: ninguém modelou o coordenador, que é justamente quem precisa conferir
o figurino do elenco inteiro em campo. Agora `get_figurino` varre todos os cargos do evento
quando o talento é o coordenador (`is_event_coordinator`, casando o mesmo literal `"Coordenador"`
+ `role_type="extra"` que `event_ops` grava), e devolve junto **quem interpreta** cada personagem.
Os demais continuam vendo só os próprios personagens — decisão do usuário entre as três opções
oferecidas.

**O que a tela diz agora.** `is_coordinator` viaja no payload porque muda o texto, não só a
lista: com fichas, um aviso explica por que apareceu o elenco inteiro; sem fichas, o coordenador
lê "nenhum personagem deste evento tem ficha cadastrada ainda" e o intérprete sem personagem lê
"você não tem personagem neste evento". E o link some da agenda quando não há ficha (`has_figurino`
por item).

**Pegadinha de custo.** `has_figurino` precisa valer para o histórico inteiro, que num talento
antigo tem centenas de linhas — uma consulta por evento seria N+1 clássico.
`events_with_visible_figurino` resolve a agenda toda em **duas** consultas: uma dos cargos dos
eventos listados, outra das fichas pelos nomes normalizados que faltam FK.

**Compatibilidade.** `get_figurino` passou de 2-upla para 3-upla; a view Jinja legada
(`/portal/events/<id>/figurino`, ainda de pé como strangler-fig) e o template
`figurino_viewer.html` foram atualizados junto, e mostram o nome do intérprete na visão do
coordenador.

**Verificação.** `verify_227_portal_fotos_figurino.py` 19/19 (conversão de caminho nos 4 formatos;
zero talentos sobrando em `/uploads`; coordenador vendo as 2 fichas com o nome de quem interpreta;
intérprete vendo exatamente a dele; quem não está no evento seguindo barrado com `None`/403;
`has_figurino` presente em todo item da agenda). `verify_176_portal_artista.py` segue **41/41**,
incluindo o RBAC do figurino e o upload de foto. `tsc --noEmit` limpo em `apps/portal`. As três
mensagens novas conferidas na tela com entry Vite temporária (apagada depois).

### 226 — Planilha de pagamentos no celular, busca de volta e adiantamentos em janela            (main · 2026-08-08 · sem migration)

**Motivação.** Relato direto: "a visualização e navegação da planilha de pagamentos no celular está
horrível". A tela é uma tabela de 7 colunas com `min-w-[1040px]` dentro de um `overflow-x-auto` —
num telefone de 375px isso são 665px de rolagem lateral, com favorecido, chave PIX e situação
sempre fora da tela. Junto veio o resto: a **caixa de busca** que a planilha Jinja tinha
(`#pay-search`, "Buscar por evento, nome, função, valor, PIX, data…") **nunca foi migrada** para o
React nas features 159/160, e os adiantamentos de salário moravam num `<details>` dentro da célula
"Valor" — no desktop era preciso rolar a planilha de lado para achar o formulário; no celular ele
nascia com a largura da coluna.

**O que mudou (só frontend).** Nenhum endpoint criado ou alterado — é tudo apresentação sobre o
payload que `GET /api/financeiro/pagamentos` já devolvia.

- **`lib/pagamentos.ts` (novo)**: rótulos, paleta por faixa, `bucketOf`, `shiftMonth`,
  `monthLabel` e o índice de busca saíram de dentro da página. Existem agora **duas** views do
  mesmo item, e sem fonte única o cartão do telefone e a linha do computador divergiriam na cor e
  na faixa.
- **`components/Pagamentos/PagamentoItemViews.tsx` (novo)**: `PagamentoRow` (a tabela de sempre,
  agora só de `xl` para cima) e `PagamentoCard` (celular/tablet — 1 coluna no telefone, 2 de `md`
  em diante). `StatusSelect`, `TypeBadge` e o resumo de adiantamento são compartilhados pelos dois.
- **`components/Pagamentos/SalaryAdvancesDialog.tsx` (novo)**: janela sobreposta com bruto ·
  adiantado · líquido, lista com link do comprovante e remoção confirmada em dois toques, e
  formulário com `MoneyInput` + `FileUpload`. Reconstrói o que o `#adv-modal` do Jinja fazia.
- **`PagamentosPage.tsx`**: busca com resumo vivo, setas ‹ › de mês, KPI em 2/3/5 colunas conforme
  a largura, e a barra de ações em lote como rodapé fixo abaixo de `xl`.

**Por que `xl` e não `lg` para a tabela.** A partir de `lg` (1024px) a sidebar fixa de 256px entra,
então o conteúdo tem 768px — e a tabela pede 1040px. Cortar em `lg` deixaria justamente a faixa
1024–1279px (iPad deitado, janela pela metade) com a rolagem lateral que motivou a feature. Em
`xl` o conteúdo tem 1024px e a tabela cabe praticamente inteira.

**Busca: índice do dado, não do DOM.** A versão Jinja montava o índice de cada linha lendo o
`textContent` das células (`buildRowIndex`). Isso amarra a busca ao layout — a coluna que sumisse
no responsivo sairia do índice junto, e com duas apresentações diferentes o cartão nunca casaria
por um dado que só a tabela mostra. Agora o índice vem do item serializado, uma vez por resposta da
API (não por tecla digitada). Duas diferenças de comportamento assumidas, ambas para melhor: o
valor entra **formatado e cru** (`1.234,56` e `1234,56`, que é como se digita conferindo o
extrato), e cada palavra é uma restrição que **se soma** — "joao 1500" acha, onde o `indexOf` da
frase inteira do Jinja não achava nada.

**Diálogo lê da query, nunca de um instantâneo.** `SalaryAdvancesDialog` recebe o item derivado de
`items.find(...)`, e a página guarda só o **id**. Um `setState(item)` congelaria o total: gravar
adiantamento muda o próprio item no servidor, o TanStack Query refetch, e a janela seguiria
mostrando o líquido antigo — a mesma armadilha registrada na feature 204 (card de postagem).

**Pegadinhas encontradas.**
- A barra de ações em lote com os rótulos longos quebrava em **três linhas** no telefone: 146px de
  rodapé fixo, mais que um cartão da lista. Rótulo curto (Pago · Banco · Não pago) + ícone para
  excluir/limpar trouxe para 94px, com todos os alvos em 44px.
- `bg-accent-soft` é translúcido de propósito; como rodapé **fixo** ele deixava os cartões
  aparecerem por baixo. No celular a barra usa `bg-panel` opaco e só recupera o `accent-soft` em
  `xl`, onde está no fluxo, sobre o painel.
- Os badges de salário/recorrente e o aviso "adiantado" trocaram `text-gold` por **`text-gold-ink`**
  — o degrau de texto sobre fundo dourado. Sobre `gold-50`/`gold-soft` isso é a diferença entre
  ~3:1 e 4,8–10:1.
- A seleção continua sobrevivendo ao filtro e à busca (comportamento da 194, mantido de propósito),
  mas agora a barra avisa **"(N fora do filtro/busca)"** — sem isso, buscar depois de marcar
  esconde itens que a ação em lote ainda vai atingir.

**Verificação.** `npx tsc --noEmit` limpo e `vite build` verde em `apps/internal`. Conferência
visual feita com um entry Vite temporário (`dev-pagamentos.html` + `src/dev/`, **apagados depois**)
que renderiza a página real com o cache do TanStack Query pré-carregado — assim as medições saíram
sem depender de sessão no `manto_local`. Medido em 375/768/1024/1280px: zero vazamento horizontal
(`scrollWidth == clientWidth == 375`), cartão de 317px com a chave PIX longa contida, tabela oculta
abaixo de `xl` e cartões ocultos acima, rodapé fixo de 94px ancorado em `bottom: 0` com 55px de
folga para o último cartão, e diálogo de 330px (celular) / 492px (desktop) inteiro dentro da tela.
Busca conferida em nome, título de evento, valor cru, dois termos, sem acento/maiúscula e sem
resultado; adiantamento conferido nas três recusas (valor zero, acima do disponível, sem
comprovante), na remoção em dois toques e no caso de salário 100% adiantado; setas de mês
conferidas na virada de ano (2026-08 → 2027-01 → volta).

### 225b — Manutenção de figurino            (main · 2026-08-07 · `d2e6b94c07f1`)

**Motivação.** Boa parte do trabalho da oficina não é produzir peça nova, é mexer no que já
existe. O caso relatado pelo cliente: "recebemos um feedback do evento e a pessoa falou que dentro
do boneco tem uma peça solta" — hoje isso se combina por voz e some. E o segundo: "para esse
evento nesse dia, fazer esse reparo específico" — trabalho manual, **sem compra nenhuma**, que
também precisa ficar escrito.

**O que foi feito.** `FigurinoProducao` ganhou `kind` (`producao`|`manutencao`) e `severity`
(`impede_uso`|`pode_esperar`). Nenhum pedido existente muda: `kind` nasce `producao`.

**Decisões e por quê.**

- **Manutenção não passa por aprovação.** Produção passa porque figurino é 70% do gasto extra;
  manutenção quase nunca tem compra. Exigir um super admin para liberar uma costura mataria o
  registro, que é justamente o que se quer ganhar. As transições saem de `FIGURINO_PROD_FLUXOS` e
  são **derivadas** da ordem do fluxo (`_transicoes_do_fluxo`) — duas tabelas escritas à mão
  divergiriam na primeira mudança.
- **Gravidade é obrigatória na manutenção.** É a única informação que muda uma decisão: a peça
  pode ir para o próximo evento assim, ou não pode? Sem ela o registro seria só um bilhete.
- **O valor não está na tarefa, está no aviso.** Com `impede_uso` aberto, a ficha e o **elenco do
  evento** carregam o alerta. É lá que "tem uma peça solta dentro do boneco" muda alguma coisa —
  na hora de separar o figurino da próxima festa. No card do elenco o bloqueio **vence o
  "Separado"** (borda vermelha ganha da verde): marcar como separada uma peça que não pode ir é
  exatamente o erro que o aviso existe para impedir. Verificado na tela, num evento real.
- **Resolver apaga o aviso.** Alerta que não some vira ruído e deixa de ser lido.
- **Aviso ao setor, não à pessoa.** Pedido sem responsável manda e-mail para a equipe de figurino
  + super admins (molde de `gastos_ops.create_expense`) e entra num painel próprio da home,
  "Oficina — sem responsável". Manutenção nasce órfã quase sempre. Este painel é por **papel** —
  ao contrário de "Minhas peças", que é por identidade.
- **A ordem das validações segue a ordem dos campos na tela.** Quem esquece dois campos recebe
  primeiro o erro do de cima e conserta de cima para baixo. Foi um teste que pegou isso: com ficha
  e gravidade vazias, o erro que voltava era o do título.
- **Na manutenção o dinheiro sai da frente:** quantidade some do formulário e o painel de gastos
  só aparece se houver custo previsto ou gasto lançado. Um "R$ 0,00" grande sugeriria que falta
  lançar alguma coisa.

**Verificação.** `verify_producao_figurinos` **70/70** (era 50/50). Os 20 novos cobrem: ficha e
gravidade obrigatórias, manutenção não oferecendo "aprovado" (nem para super admin), o alerta
chegando na ficha e sumindo quando resolvido, a fila do setor com gate por papel, e os filtros por
tipo e por figurino. Sem regressão: `verify_cancelamento_evento` 44/44,
`verify_151_excluir_sync` 31/31, `tsc --noEmit` limpo. (`verify_145_agenda_read` segue 20/21 e
`verify_154` 57/58 — ambas pré-existentes, confirmadas com `git stash`.)

### 225 — Produção de Figurinos            (main · 2026-08-07 · `c1d5a83b64e7`)

**Motivação.** Figurino é **70% de todo o gasto extra da empresa**: R$ 47.969,81 de R$ 68.149,66,
em 40 lançamentos. E era a única parte da operação sem lugar no sistema. `FigurinoSheet` (616
fichas) descreve o figurino **pronto** de um personagem — a peça é uma string dentro de um JSON,
sem identidade, sem responsável, sem prazo, sem custo. `SpecialExpense` registra o dinheiro
**depois** que saiu. No meio, o trabalho de produzir não tinha registro.

O caso que motivou: o figurino das Cartas (Alice/Cuiabá, evento 395) são **dez** lançamentos
soltos — pedraria, aviamento, bota, lentes, sapato, fitas de gorgurão, a comida de quem virou até
as 23:00 e a "parte final" de R$ 4.800. Ninguém conseguia responder, a partir do sistema, quanto
custou, quem estava fazendo, ou se ficou pronto a tempo. Vinculados ao pedido novo, somam
**R$ 6.310,18** — R$ 1.310,18 acima do previsto.

**Modelo.** Três tabelas: `figurino_producoes` (o pedido), `figurino_producao_anexos` (fotos e
orçamentos, com `kind` discriminando e `supplier_name`/`amount` só para orçamento) e
`figurino_producao_logs` (histórico com autor, papel, texto e **foto** — o "mini histórico de
evolução"). Mais `special_expenses.figurino_producao_id`.

Fluxo: `solicitado → aprovado → em_producao → pronto`, com `cancelado` como saída. Só SUPERADMIN
aprova (é onde se segura o gasto antes de acontecer); Figurino e Superadmin executam; **qualquer**
papel interno abre pedido — quem sabe que falta uma bermuda é quem vendeu o evento, não a oficina.

**Decisões e por quê.**

- **Evento e ficha são vínculos opcionais.** Cinco dos 40 gastos de figurino não têm evento
  ("Mascotes Copa 4/4", "SAPATO GABBY HUMANA"): é produção de acervo, não de show.
- **`ON DELETE SET NULL` em tudo que aponta para fora.** Excluir o evento não pode apagar o
  pedido, e apagar o pedido não pode apagar o gasto — o dinheiro saiu de verdade. É a lição que a
  224 aprendeu apanhando: `special_expenses.event_id` era `NO ACTION` e quebrava a exclusão do
  evento com violação de chave estrangeira.
- **Vincular gasto existente, nunca recriar.** Recriar perderia data de competência, comprovante e
  aprovação. É o que permite organizar os 40 lançamentos que já estão no banco.
- **O total conta só gasto aprovado** — mesmo recorte da DRE. Um pedido não pode exibir um total
  que o financeiro ainda não reconheceu.
- **Painel pessoal na home.** Primeiro do sistema: todos os outros são por **papel**, este é por
  **identidade** (`responsible_id == user.id`). Por isso não passa por `_effective_has_role`, e o
  "Ver como" de um super admin não muda de quem são os pedidos.

**A armadilha do evento fantasma.** O prazo do figurino vira um compromisso de dia inteiro no
Google, com a pessoa responsável **convidada** — e vive no mesmo calendário dos shows, porque
`CALENDAR_ID = "eventos@mantoproducoes.com.br"` é o único que a conta conectada tem. `sync_events`
importa **tudo** que encontra: sem guarda, cada prazo viraria um `CalendarEvent` na plataforma,
inflando agenda, funil e DRE em silêncio.

A marca é `extendedProperties.private.manto_kind` (`_is_manto_task_item`, `calendar/routes.py`),
não prefixo no título: título é editável dentro do Google, e uma renomeação inocente traria o
fantasma de volta. `upsert_task_event` é uma função **nova e separada** de `insert_event` — o par
que serve aos eventos de show não foi tocado, para não arriscar o que já sincroniza.

**Pegadinha nova, e ela mordeu.** Verificando a feature na tela, um compromisso **de verdade** foi
criado na agenda da empresa e um convite chegou à responsável real (Lucimara). Causa: `manto_local`
é espelho fiel da produção, então traz `SiteSetting.google_token`, e o calendário de destino é
fixo — exatamente a armadilha que `_suppress_mail` já documentava para e-mail, por outro caminho.
Criado `config._suppress_calendar_invites` (`CALENDAR_SUPPRESS_INVITES`), com a mesma regra: banco
em localhost não escreve na agenda real, a menos que alguém peça com
`CALENDAR_ALLOW_LOCAL_INVITES=true`. O compromisso foi removido e a agenda varrida.

**Verificação.** `scripts/db/verify_producao_figurinos.py` — 50/50. Cobre o ciclo completo, o RBAC
da aprovação, o total contando só aprovado, a exclusão do evento com o pedido sobrevivendo, o
`sync_events` **não** criando fantasma, a trava de ambiente do Google, e o painel pessoal
aparecendo só para o responsável. Sem regressão: `verify_cancelamento_evento` 44/44,
`verify_151_excluir_sync` 31/31. (`verify_154_talentos_figurino` segue 57/58 — falha pré-existente,
confirmada com `git stash`, não relacionada.)

### 224f — Conta de recebimento da Loja de Interações Virtuais ganhou tela
`main` · **2026-08-07** · sem migration

**Motivação.** `infinitepay_handle` e `infinitepay_webhook_token` estavam **nulos em produção**, e
sem eles toda reserva morre em "O meio de pagamento ainda não está configurado" antes mesmo de
gerar o link. As colunas existiam desde a 205 e o checkout as lia, mas **nenhuma tela as
escrevia** — só SQL direto. Mesma família dos buracos da 224b: backend pronto, sem superfície.

**O que entrou.** Card "Pagamento da Loja de Interações Virtuais" em Configurações. A InfiniteTag
é digitada (o `$` inicial é removido — a operadora espera sem). O **token do webhook não se
digita**: é o segredo que autentica o aviso de pagamento, então a tela só mostra se já existe e
oferece "gerar um segredo novo ao salvar" (`secrets.token_urlsafe(32)`). Gerar de novo invalida o
endereço anterior de propósito — é a ação de quem suspeita de vazamento.

**O token nunca sai pela API de leitura**: o payload devolve só `infinitepay_webhook_configured`
(booleano). Um segredo que trafega para a tela é um segredo no cache do browser.

### 224e — Landing da loja: a raiz do `alo.` caía no catálogo de eventos
`main` · **2026-08-07** · sem migration

**Motivação.** A 224d mandou a raiz de `alo.mantoproducoes.com.br` para `/catalogo/` com o
argumento de que "quem digita só o domínio não tem campanha para ver". Estava errado: quem entra
pelo endereço da loja de conversas recebia a grade de personagens para festa, que é outro produto.

**O que entrou.** `GET /api/virtuais/vitrine` (público) lista as campanhas publicadas, e
`/v` no app público virou a **landing da loja**: chamada, os três passos de como funciona, os
cards das campanhas com preço das duas modalidades, e o FAQ no fim — mesma ordem e mesmo motivo
da landing de campanha (FR-013: quem chega pelo Instagram quer preço primeiro, dúvida depois).
A raiz do host passou a apontar para `/catalogo/v`.

O caminho é `/vitrine`, e não `/campanhas`, porque `GET /api/virtuais/campanhas` já é a listagem
**interna** (gated) e `/campanhas/publicadas` colidiria com o `<slug>` da landing.

**Copy no código, de propósito.** É texto de marca, não configuração de campanha — essa fica na
tela de gestão, por campanha. Mudar exige deploy; se virar rotina, vira campo.

**Uma checagem que mudou a copy:** os avisos ao cliente saem **só por e-mail**
(`_enviadores_de_aviso`), não por WhatsApp. O texto dos passos diz e-mail — prometer WhatsApp
seria mentira na primeira venda.

**Campanha esgotada continua listada**, com aviso: sumir da lista faria quem recebeu o link e
voltou depois achar que errou o endereço.

### 224d — `alo.mantoproducoes.com.br` como endereço da Loja de Interações Virtuais
`main` · **2026-08-07** · sem migration

**Motivação.** A landing só era alcançável em `app.mantoproducoes.com.br/catalogo/v/<slug>` —
endereço longo, com o `/catalogo/` no meio, e apontando para o domínio do ERP. É link de story e
de bio: precisa ser curto e falável.

**O que mudou.** `ALO_HOSTS` no `frontend/server.js` (padrão
`alo.mantoproducoes.com.br`, sobrescrevível por env). No host da loja, `/<slug>` vira
`/catalogo/v/<slug>` e `/pedido/<token>` vira `/catalogo/v/pedido/<token>`; a raiz cai na
vitrine, porque quem digita só o domínio não tem campanha para ver. Espelha o `PORTAL_HOSTS`
que já existia para `portal.mantoproducoes.com.br`.

**Redirect, não reescrita** — mesmo motivo do portal: o bundle público roda com
`base`/`basename` = `/catalogo` e lê a URL do browser; reescrever só `req.url` serviria o bundle
certo com o roteador sem casar rota nenhuma. Consequência assumida: o link compartilhado é
curto, mas depois de carregar a barra de endereço mostra o `/catalogo/v/`. Deixar a raiz
limpa exigiria um segundo build de `apps/public` com `base: "/"` — dist e mount próprios.

**Infra.** Nenhum repositório ou serviço novo: é domínio custom no **serviço de frontend** que
já serve `app.` e `portal.`, mais o CNAME. `ALO_HOSTS` só precisa ser definido se o domínio for
outro.

**Pegadinha.** O bloco fica DEPOIS do `isBackendRequest`, senão `/api`, `/uploads` e
`/catalogo/midia` no host da loja virariam `/catalogo/v/api…`.

### 224c — Estorno de comissão aparecia (e descontava) em todos os meses
`main` · **2026-08-07** · sem migration

**Motivação.** Incidente relatado: as comissões da vendedora foram pagas em 05/08 (37 linhas,
R$ 3.529,85, todas de julho — confirmado no banco de produção); em 07/08 o sync apagou o
`(SHOW) PETER PAN…` porque ele sumiu do Google Agenda, e a exclusão gerou o estorno correto de
−R$ 170,00 sobre a comissão #105, que tinha sido paga justamente no dia 5. Até aí, certo.

O problema era **onde** o estorno aparecia. `_pending_reversals_query` não tem filtro de mês (de
propósito: o estorno herda a `sale_date` da venda, que costuma cair em mês já quitado, e sem
isso ele se perderia). Só que `_seller_payable_rows` o injetava em **todo** mês — então abril,
que não tinha nada com aquilo, mostrava R$ 1.776,97 no lugar dos seus R$ 1.946,97. E a 224
tinha acabado de trazer o estorno para a tabela também, então a mesma linha reaparecia em cada
tela: parecia comissão ressuscitada.

**A regra agora.** Estorno é dívida abatida no **próximo repasse**, então entra na conta do
**mês corrente** (`_estornos_do_mes`). O mês da venda original continua mostrando-o pela via
normal, porque a `sale_date` dele é a da venda estornada. Nenhum outro mês é tocado. Ele não se
perde: fica no mês corrente até ser liquidado.

**Não confundir com o que NÃO era bug.** As 24 comissões pendentes de dez/25 a abr/26
(R$ 3.843,18) foram criadas em junho, quando os eventos antigos entraram no sistema, e nunca
foram pagas — os três repasses existentes (08/06, 07/07, 05/08) cobriram maio, junho e julho.
São dívida real em aberto, não reaparição.

**Achado à parte, não corrigido:** `(R&I) SEREIA BRILHANTE` tem duas comissões de R$ 137,50 —
#28 (paga, evento 287, sem `sale_value`) e #95 (pendente, evento 288, venda de R$ 5.500). Os
dois eventos existem, em 20/06 e 21/06, com o mesmo título: cheiro de evento duplicado na
importação. Decisão de negócio, não de código.

**Verificação.** `scripts/db/verify_estorno_comissao_mes.py` — 17/17, com um estorno em mês
fechado, um mês antigo intocado, a tabela fechando com o total em todo mês, e a liquidação
pagando o líquido (300 − 170) sem arrastar a dívida antiga. `verify_187_comissoes.py` (20/20) e
`verify_199` (16/16) seguem verdes.

### 224b — Loja de Interações Virtuais destravada: capa publicável e visível ao público
`main` · **2026-08-07** · sem migration

**Motivação.** A feature 205 estava construída inteira — landing, reserva, pagamento,
efetivação com evento na agenda + sala do Meet + pré-escala, avisos, fila de produção,
devoluções, 137/137 no `verify_205.py` — e **nunca tinha sido usada**: zero campanhas, zero
pedidos, zero eventos `VIRTUAL` em produção. O motivo eram dois buracos em "fotos", ambos
invisíveis para quem lê o código de um lado só.

**1. Nenhuma campanha conseguia ser publicada.** A tela de gestão mandava sempre JSON, então a
capa nunca chegava — e `cover_url` é pré-requisito de publicação
(`_campos_faltantes_para_publicar`). O backend já aceitava `multipart` com o campo `cover`
desde o início; faltava o formulário usar. Reproduzido pela API: criar 201, gerar horários 201,
publicar **400 "A foto de capa é obrigatória"**.

**2. A capa não apareceria nem depois de enviada.** `save_file` devolve
`/uploads/virtual_covers/…`, e `/uploads/*` é `login_required` — o visitante da landing era
redirecionado para a tela de login do staff (302 comprovado). Produção guarda mídia em disco
local, não em S3 (255 de 259 fotos de talento são `/uploads/…`), então valia lá também.

**O que mudou.** `_cover_url` (`app/api/virtuais_write.py`) reescreve a URL salva para a rota
pública nova `GET /catalogo/midia/campanhas/<arquivo>`
(`catalogo.midia_campanha`), que serve **só** de `virtual_covers` — mesma forma do
`/catalogo/midia` que já servia as fotos do catálogo, e mesma reescrita que o importador já
fazia. Mora sob `/catalogo/midia/` de propósito: esse prefixo já é repassado pelo
`frontend/server.js` e proxiado pelos vite configs dos três apps; um prefixo novo exigiria
mexer nos três (o gap de proxy por app da feature 182). Em S3 a URL já volta pública e nada é
reescrito. A rota é declarada **antes** da genérica — `<path:filename>` engoliria
`campanhas/arquivo.jpg`.

No frontend, `campaignBody` (`lib/virtuais.ts`) monta `FormData` quando há capa e JSON quando
não há, serializando o FAQ como o `_payload` do servidor já o lê. A tela ganhou o campo de capa
com prévia e o **editor de FAQ** — que também faltava: o FAQ era carregado e reenviado no
salvamento, mas sem editor saía sempre vazio, com a landing tendo a seção pronta para exibi-lo.

**Pegadinhas.** O `File` sai do estado depois de salvar, senão cada salvamento seguinte
reenviaria o arquivo. SVG é recusado na capa (`COVER_EXTENSIONS`) — imagem que executa script
no origin da landing. E a rota pública não aceita travessia de diretório: `send_from_directory`
barra, e o teste cobre.

**Verificação.** `scripts/db/verify_loja_virtual_publicacao.py` — 18/18 contra `manto_local`,
subindo um PNG de verdade, publicando e abrindo a landing **sem sessão** para provar que a foto
responde 200 e não é redirect. `verify_205.py` segue 137/137. Conferido também na tela: capa
enviada pela gestão, campanha publicada e landing exibindo a foto (`naturalWidth > 0`) e o FAQ.

### 224 — Evento com dinheiro não é mais apagado: vira cancelado, com devolução ao cliente
`main` · **2026-08-07** · migration `b8e4d27a91f5`

**Motivação.** Em 07/08 o sync apagou o `(SHOW) PETER PAN…` de novembro depois que ele sumiu do
Google Agenda — e a cliente já tinha pago R$ 2.500. A comissão foi tratada certo (a paga virou
estorno de −R$ 170, que desconta no repasse seguinte), mas o **pagamento recebido evaporou**:
`_clear_event_side_tables` apaga os `EventPayment` junto com o evento, e depois disso não existe
registro de que o dinheiro entrou nem a que a devolução se refere. Não havia como excluir pela
tela sem causar o mesmo estrago: o botão existia, escondido no kebab, e só perguntava "tem certeza?".

**A regra nova.** Evento **vazio** (sem venda, sem pagamento, sem contrato, sem elenco escalado)
continua sendo excluído de verdade — é o criado por engano. Evento com qualquer dessas coisas
presa é **cancelado**: `cancelled_at` o tira da agenda e de toda métrica, mas o registro fica,
porque é a ele que a devolução se refere. Quem decide qual das duas acontece é o servidor
(`cancel_ops.pode_excluir`); a tela mostra o porquê antes de confirmar
(`cancel_ops.resumo_impacto`).

**RBAC.** `_CAN_DELETE` virou **só Superadmin**. O Comercial ganhou "Solicitar exclusão" com
motivo obrigatório (`_CAN_REQUEST_DELETE`), e o Superadmin decide pela fila em
`/events/cancelamentos` ou pelo banner no próprio evento.

**A devolução reusa Gasto Extra**, com `disbursement_type="cliente"` e categoria "Devolução a
cliente" — sem entidade nova. Nasce aprovada (quem cancela já é Superadmin) e por isso entra
sozinha na Planilha de Pagamentos e na DRE do mês, que já somam `SpecialExpense` do período.
Nome e PIX de quem recebe moram nos mesmos campos do fornecedor: a forma do dado é idêntica.

**Onde o cancelado some.** Agenda (`_query_month_events`), vendas (`list_closed_sales`), DRE
(as duas queries gêmeas), planilha de pagamentos (`_pagamentos_query`), comissão
(`_sync_commission_payment`), disponibilidade do casting (`talent_availability`), aviso de
personagem no dia (`personagens_no_dia`), dashboard (`_base_filters`) e portal do talento. No
sync ele é intocável: nem `_cleanup_stale_events` o apaga (ele saiu do Google de propósito) nem
`sync_events` o reescreve.

**Dois bugs de exclusão corrigidos no caminho**, ambos da mesma família — FK `NO ACTION` que
`_clear_event_side_tables` não limpava, fazendo a exclusão estourar 500:
1. **gasto extra vinculado** (`special_expenses.event_id`) — agora é **desvinculado**, não
   apagado: o gasto é dinheiro que saiu de verdade e precisa continuar na DRE. Há 57 gastos
   vinculados a evento na base;
2. **sub-avaliações** (`event_sub_ratings.rating_id`) — descoberto pelo próprio script de
   verificação, que tentou apagar um evento com avaliação detalhada.

`_delete_event` também deixou de usar `flash` para o erro do Google: agora devolve o aviso, que
o adaptador Jinja mostra e a API entrega no corpo. Excluir **continua removendo do Google
Agenda**; cancelar também.

**Estorno de comissão visível.** `get_month_entries` passou a unir os estornos pendentes, como o
resumo por vendedor já fazia. Sem isso, a tabela de agosto listava R$ 868,40 em linhas enquanto
o topo dizia R$ 698,40 — o estorno descontava sem aparecer em lugar nenhum.

**Pegadinhas.** `/events/cancelamentos` precisa ser declarada **antes** de `/events/:id` no
React Router. O teto da comissão e a devolução são coisas distintas: a devolução não vira custo
do evento cancelado nas métricas, porque o evento saiu delas — ela entra pela soma de gastos do
período. E o cancelamento fica **imune ao sync**, senão o primeiro ciclo depois dele apagaria o
registro que sustenta a devolução.

**Verificação.** `scripts/db/verify_cancelamento_evento.py` — 44/44 contra `manto_local`,
montando um evento com venda, pagamento recebido, elenco e comissão paga, cancelando e exigindo
que ele tenha sumido de cada superfície. `verify_151_excluir_sync.py` atualizado para o contrato
novo (31/31).

### 223 — Calculadora EducaManto: transporte dobrado, transporte não cobrado e comissão muda
`main` · **2026-08-07** · migration `a3f7c19d5e02`

**Motivação.** Revisão operacional da calculadora EducaManto. Seis defeitos, dois deles cobrando
errado em produção.

**1. "Recalcular" dobrava o transporte.** O snapshot guardava só `kmT` (ida **e volta**, que é o
que o PDF mostra) e a tela repopulava com ele o campo de **ida** — o cálculo dobrava de novo.
Medido nos 18 orçamentos do histórico que têm transporte: **2,00× em todos**. Agora o snapshot
grava `km_ida` junto, e `load_quote_snapshot` deriva `kmT/2` para os snapshots antigos (os valores
congelados do PDF seguem intactos; só a entrada do recálculo é normalizada).

**2. Pacote Econômico não cobrava o adicional por pessoa do transporte.** O headcount saía do item
"Catering apresentação", que os 7 pacotes Econômicos não têm (a escola fornece a alimentação) —
o transporte caía para só a rodagem, com a equipe inteira viajando. Num evento de 200 km × 2 dias
eram **R$ 2.933 a menos**. Agora o headcount é o **maior qty entre as linhas que crescem com o
ensemble** (`ensemble_add > 0`), que são exatamente as cobradas por cabeça. Conferido nos 22
pacotes: idêntico nos 15 que já funcionavam, corrige os 7 Econômicos.

**3. A comissão do vendedor era capada em silêncio.** O teto (valor do pacote) cortava o valor
digitado e a tela seguia exibindo o que ele digitou — R$ 20.000, R$ 50.000 e R$ 100.000 produziam
o mesmo orçamento. `calcular_pacote` agora devolve `acrescimo_efetivo`/`acrescimo_maximo`/
`acrescimo_capado`, e a tela avisa.

**4. A Nota Fiscal não alcançava o transporte.** Ele era somado depois do `÷ 0,84`, então a Manto
absorvia o imposto dessa parcela (R$ 813 numa viagem de R$ 3.986) — e era **inconsistente com a
Calculadora de Orçamento**, onde o transporte entra antes. Agora o transporte entra na base, antes
do bruteamento e do arredondamento. Pacote sem transporte não muda de valor.

**5. A % da comissão EducaManto saiu do código.** Era a constante `EDUCAMANTO_COMMISSION_RATE = 5`;
virou `SiteSetting.educamanto_commission_rate`, editável em Configurações → Financeiro. NULL
mantém 5%, então a migração não altera nenhum cálculo existente. O override por evento
(`event.commission_rate`) continua ganhando de tudo.

**6. UX.** Campo **Km (ida)** visível e editável (antes não havia como conferir nem corrigir o que
o Maps trouxe); mensagem de recuperação mostrava o veículo no lugar da distância; "Gerar orçamento"
desabilitado enquanto o cálculo debounced não volta (dava para congelar no PDF o valor anterior).

**Extra pedido junto.** Campo **Data da apresentação** com o mesmo alerta de personagens já
escalados no dia da Calculadora de Orçamento. `/api/orcamento/personagens-no-dia` é restrito a
Comercial/Superadmin, então o endpoint novo `/api/educamanto/personagens-no-dia` reusa
`orcamento.quote_ops.personagens_no_dia` atrás do gate do EducaManto — Ensaio e Revendedor também
precisam do aviso. A data não entra no preço.

**Pegadinhas.** O teto da comissão é o valor do pacote **sem** transporte: transporte é repasse de
custo, ampliar o teto com ele não faz sentido. O PDF (`educamanto/pdf.py`) só imprime os totais e
a nota "valores já incluem logística/transporte", então a mudança 4 não duplica nada lá. Amarrar
headcount a uma linha de comida foi a origem do defeito 2 — alguém removeu o catering do Econômico
e zerou o transporte sem perceber; os orçamentos de julho ainda gravaram 11 pessoas nesses pacotes.

**Verificação.** `scripts/db/verify_educamanto_calculadora.py` — 24/24 contra `manto_local`,
cobrindo os seis pontos e o RBAC do endpoint novo (Revendedor 200, Figurino 403).

### 222 — Exportar elenco perdeu quatro campos na migração para o React
`main` · **2026-08-07** · sem migration

**Motivação.** Reclamação direta: "no antigo sistema Flask essa telinha de exportar elenco tinha
mais informações". O modal Jinja (`app/templates/event_detail.html`) oferecia **dez** campos —
Personagem, Nome completo, Data de nascimento, CPF, RG, Link documento, Top, Bottom, Calçado e
Altura. O React ficou com **seis**: a porta esqueceu os quatro de documento/nascimento, porque
`_serialize_talent` (`app/api/agenda_read.py`) nunca chegou a serializá-los.

**O que mudou.** *Backend*: `_serialize_talent` ganhou `birth_date` (ISO), `cpf`, `rg` e
`doc_photo_path`, atrás de um novo parâmetro `show_pii`. *Frontend*: `RoleTalent` (`lib/agenda.ts`)
declara os quatro como **opcionais** — para os outros papéis a chave nem existe no JSON — e o
`ExportElencoDialog` voltou a ter as dez caixas de seleção, na ordem da tela antiga.

**Impacto em RBAC.** `show_pii = show_casting or can_confirm` — exatamente o público que via o
botão na tela antiga (`CASTING`, `COMERCIAL`, `SUPERADMIN`). Sem esse gate a mudança seria um
vazamento: Figurino, Ensaio e Artista 3D leem o **mesmo** `/api/events/<id>` e passariam a receber
CPF e RG de todo mundo escalado. Verificado em `scripts/db/verify_export_elenco_documentos.py`
(21/21 contra `manto_local`), que testa os dois lados — quem recebe e quem não recebe.

**Pegadinhas.** (1) `birth_date` é data pura: `new Date("1998-03-12")` vira meia-noite **UTC** e
em São Paulo volta um dia — o modal formata quebrando a string, sem `Date` (a mesma armadilha da
210, agora em data sem hora). `TalentDetailPage.formatDate` ainda tem esse bug, não tocado aqui.
(2) O link do documento tem que sair **absoluto**: `assetUrl()` devolve path puro em dev, e o
texto exportado é colado no WhatsApp. (3) `doc_photo_path` pode já ser uma URL do Drive (legado da
154) — daí o teste de `^https?://` antes de prefixar a origem.

### 221 — Agente auditor financeiro semanal
`221-agente-auditor-financeiro` · **2026-08-06** · sem migration

**Motivação.** O dono não revisa todas as movimentações; comprovante falso, duplicado ou
divergente passava sem verificação nenhuma. Pedido direto: rotina de segunda ~06h que lê os
comprovantes e cruza com o registrado, usando a assinatura do Claude (zero API paga).

**O que entrou.** (1) **Fix crítico**: `_save_bounded_upload` salvava com `secure_filename`
puro — uploads homônimos ("Comprovante.pdf") sobrescreviam o binário anterior em silêncio;
a base de produção tem **11 casos reais** de `file_path` repetido em `event_payments` por
causa disso. Agora prefixo timestamp+uuid. (2) Endpoints `audit_agent.py` (ver
`docs/01_SISTEMA_E_BANCO.md` §3.6). (3) Pipeline `scripts/auditor/` (coleta read-only →
leitura dos comprovantes por visão → batimento → relatório por e-mail), com memória SQLite
idempotente por (entidade, SHA-256). (4) Skills locais `financeiro-auditor` (rodada) e
`financeiro` (analista sob demanda) — `.claude/` é gitignored, vivem na máquina do auditor.

**Decisões.** Cachê/comissão/recorrente/BV não têm campo de anexo — ficam listados como
"não auditáveis" (decisão de produto; reavaliar depois). Job roda na máquina local via
scheduled task do Claude Code, não como cron do Railway (visão pela API teria custo). Store
local em vez de tabela nova: ERP intocado.

**Pegadinhas.** `recurring_expense_entries.paid_at` é **DATE**, não timestamp.
"Recebido > venda" precisa comparar contra venda + `transport_value` + `acrescimo_value`
(cobrados nos mesmos comprovantes, fora de `sale_value`) e tolerar ~1% (juros de
parcelamento) — sem isso, 3 falsos positivos e casos reais escondidos no meio (ex.: evento
186 com R$ 160.550,00 digitado no lugar de R$ 1.605,50). Anomalias de varredura all-time
precisam de supressão por `entity_uid` no store, senão repetem todo relatório.

### 220b — Hotfix: menu "Ferramentas" do evento embaçado no meio
`main` · **2026-08-06** · sem migration

**Sintoma.** No detalhe do evento, o menu "⋯ Ferramentas" abria com uma faixa horizontal no meio
embaçada/apagada, como se o menu estivesse partido em dois pedaços.

**Causa.** Empate de `z-index`. O painel do `KebabMenu` era `z-20` — o mesmo degrau da régua de
abas (`sticky top-14 z-20` em `EventDetailPage`). Empate de z-index se decide por **ordem no
DOM**, e a régua vem depois do cabeçalho, então ela ganhava. Como a régua tem
`backdrop-blur(8px)` + `bg-surface/95`, os 62px do menu que caíam atrás dela apareciam
embaçados — não era um menu quebrado, era um menu **coberto**.

**Medição (antes/depois).** `elementFromPoint` no centro da faixa devolvia a régua; depois do
ajuste devolve o próprio item de menu, e nenhum dos 10 itens fica coberto por outro elemento.

**Correção.** Painel do `KebabMenu` sobe para `z-30` — a camada de popover que o `Combobox` de
`@manto/ui` já usava. Vocabulário de camadas do app, para não regredir: conteúdo `auto` <
cromo fixo de página `z-20` < **popover `z-30`** < topbar/sidebar do app `z-30/z-40` < diálogo
`z-40` (véu) / `z-50` (conteúdo).

**Pegadinha.** Comentário `//` solto entre atributos de JSX é erro de sintaxe; por isso a classe
virou constante nomeada com o comentário acima dela — que é onde a regra de camada é procurada.

### 220 — Formulários×clientes×eventos: vínculo endurecido, fila de revisão e histórico da cliente
`main` · **2026-08-06** · sem migration (correção de dados direto na produção, com dump prévio)

**Motivação.** Um formulário apareceu vinculado ao evento errado, e a auditoria completa da base
(1.495 respostas) explicou o porquê. A heurística nível 3 da feature 126 — "sem evento na data
informada, mas o telefone tem exatamente 1 evento futuro → vincula" — ignorava a data que a
cliente escreveu: **25 formulários históricos de 2023–2025 (importados na 193) foram grudados em
eventos de 2026 das mesmas clientes recorrentes**. Além disso, 88% das respostas não tinham evento
(a agenda só existe desde 02/01/2026), e mesmo respostas com cliente E evento não apareciam na
ficha da cliente, porque **nenhum caminho de vínculo criava a linha em `event_clients`**.

**Correção de dados (produção, 06/08 ~15h).** Script SQL transacional, ensaiado na cópia local:
(A) desfez os 25 vínculos `auto_client`/`auto_date` com divergência resposta×evento > 30 dias,
marcando `event_link_locked` (a automação nunca religa) e `event_link_ambiguous` (aparece na fila
de revisão); datas com ano < 2000 ficaram de fora do critério (lixo de digitação, ex. `0006-08-22`
com vínculo correto). (B) criou 20 associações `event_clients` em 18 eventos que tinham resposta
com cliente mas nenhum cliente associado — mais recente vira `Contratante`, demais `Outros`.
(C) restaurou o denormalizado `calendar_events.client_id` nesses 18. Rollback disponível:
`backups/manto_2026-08-06_1449.dump`.

**Backend.**
- `_attempt_auto_link` (formularios/routes.py) reescrito: vincula **só com data+telefone
  confirmados** — evento real na data informada cujo cliente associado tem o telefone da resposta.
  Evento na data sem confirmação → `ambiguous` (fila de revisão). Sem evento na data → nada.
  A heurística de "evento futuro" morreu; `auto_client` não é mais gerado (linhas antigas seguem
  válidas para leitura).
- `formularios_ops.ensure_event_client` (novo): todo vínculo com cliente conhecido garante a linha
  em `event_clients` (primeiro = Contratante + denormalizado; demais = Outros). Chamado por
  `link_event`, `associate_client` (quando a resposta já tem evento) e implícito no fluxo de criar
  evento a partir da resposta (que agora também marca `manual` + `locked` — antes deixava o
  vínculo "anônimo" e religável).
- `formularios_ops.count_status`/`STATUS_FILTERS` + `list_responses(filtro=)`: contadores e filtro
  server-side (`sem_evento`, `sem_cliente`, `ambiguos`, `futuros_sem_evento` — este ordenado por
  urgência).
- `client_ops.list_client_form_history` (novo): festas registradas em formulário por cliente —
  decisão de produto: **histórico pré-2026 vem dos formulários; eventos passados NÃO são
  materializados na agenda**.
- `client_ops.client_metrics` (novo): novos clientes por mês (12m, origem agregada; Kommo usa
  `kommo_created_at`, senão a carga viraria pico falso) + recorrentes (2+ eventos).

**Endpoints.** `GET /api/formularios/respostas` ganhou `?filtro=` e devolve `counts` junto (uma
chamada só); `GET /api/clientes/<id>` ganhou `form_history`; novo `GET /api/clientes/metricas`.

**Frontend (apps/internal).** FormulariosAdminPage: 5 cartões-filtro clicáveis no topo, linha
vermelha (`bg-red-50`) e badge `⚠ Sem evento — festa dd/mm/aaaa` para festa futura sem evento,
badge de origem `auto`/`manual`, badge `Revisar vínculo` nos ambíguos. ClientDetailPage: card
"Festas anteriores (formulários)" com marcação "na agenda"/"só formulário". ClientsListPage: KPIs
(novos este mês, com evento, recorrentes) + barras de novos por mês.

**Riscos e pegadinhas.**
- O primeiro ciclo do `retry_auto_link_pending` pós-deploy vai reprocessar ~1.300 respostas sem
  evento e marcar `event_link_ambiguous` nas ~130 que têm evento na data sem telefone confirmado —
  é o comportamento desejado (fila de revisão), não um bug.
- `formatDate` do ClientDetailPage formatava com `new Date(iso)`: data-só (`event_date`) desloca
  um dia no fuso de São Paulo. Agora fatia a string. Mesma armadilha da 210/`relatorio_horarios`.
- Kommo trouxe milhares de clientes de nome genérico ("Fernanda" ×34, "." ×41) — duplicata de
  verdade se detecta por CPF/e-mail (8 pares por CPF, 18 por e-mail na auditoria), não por nome.
  Ferramenta de mesclagem ficou para uma próxima feature.
- Verificação: `scripts/db/verify_220_vinculos_formularios.py` (15 checagens, roda contra
  `manto_local`).

### 219 — Email errado do talento: confirmação no cadastro e fila de devoluções
`main` · **2026-08-06** · migrations `b4c81ef07d29` (email_bounces) e `c5d92fa16e34` (confirmação)

**Motivação.** Gente se cadastra com o email errado (ou com a caixa lotada) e **o sistema nunca
fica sabendo**: a falha existe apenas como um aviso do Mail Delivery Subsystem na caixa de quem
enviou. O talento some do radar sem ninguém perceber, e a descoberta só acontece quando um convite
volta — se alguém reparar.

**Achado que desenhou a solução.** Uma varredura das devoluções reais da conta encontrou 48
mensagens e 13 endereços distintos. Os códigos estendidos (RFC 3463) separam dois problemas que
pedem ações opostas: **`4.2.2`/`5.2.2` caixa cheia** (23) — "avisa no WhatsApp para liberar
espaço" — contra **`5.1.1` usuário inexistente** (8) e **`5.1.2` domínio inexistente** (5) — "o
cadastro está furado, pega o email certo". Um dos endereços é `gabriella.baleeiro@hotmail.con`:
`.con`, não `.com`. Nenhum validador de formato pega isso, porque é um email sintaticamente
perfeito.

**Parte 1 — fila de devoluções (`EmailBounce`).**

`app/integracoes/imap_client.py` lê a caixa por IMAP com a **mesma App Password que o envio já
usa** — sem credencial nova e sem escopo OAuth novo, o que foi decisivo para a viabilidade. A
leitura é estritamente passiva: `EXAMINE` (não `SELECT`) e `BODY.PEEK[]`, então nada é marcado como
lido, movido ou apagado.

`app/talents/bounce_ops.py` interpreta o bloco `message/delivery-status`, classifica pelo código e
casa o destinatário com `Talent`/`User`. **Devolução de endereço desconhecido é descartada de
propósito**: a caixa é a pessoal de quem opera a conta, e guardar contato alheio seria coleta que
ninguém pediu. O total ignorado volta no resultado da varredura para a decisão não ficar invisível
(17 na primeira execução).

Idempotência pelo `Message-Id` único — reler a caixa não duplica (confirmado: 2ª varredura,
`novas=0`). Uma mensagem que reporta N destinatários vira N linhas com sufixo `#índice`, sem perder
a trava. A fila é **agrupada por endereço** na leitura: caixa cheia gera um aviso por tentativa, e
o casting precisa de uma linha por pessoa com o contador de falhas.

A varredura roda em thread (30 min) com **claim atômico** em `import_state` — obrigatório, não
opcional: o Railway roda vários workers gunicorn e cada um abriria a própria conexão IMAP.
Desligada por padrão em ambiente local (`EMAIL_BOUNCE_SWEEP_ENABLED` segue `_suppress_mail`), senão
um processo de desenvolvimento apontado para o espelho leria a caixa real.

**Parte 2 — confirmação do email no cadastro público.**

A confirmação acontece **depois do envio**, com o `Talent` já gravado. Isso não é detalhe: o
formulário tem dados, medidas, PIX, duas fotos e um documento — condicionar a gravação a uma caixa
que talvez nem exista trocaria um problema por outro pior. Na tela de sucesso a pessoa relê o
endereço, corrige **só ele** e reenvia; nada mais é reenviado nem revalidado.

O `email_verify_token` faz dois papéis de propósito: é o link que confirma **e** a credencial da
tela de sucesso para corrigir/reenviar. Confirmar zera o token, o que fecha os dois caminhos de uma
vez — verificado: depois de confirmado, a correção pelo token devolve 404.

As duas partes se reforçam: antes, o primeiro email para um talento novo só saía no convite de um
evento, semanas depois. Agora todo cadastro dispara um email na hora, e quando ele volta a fila
avisa em minutos.

Corrigir o email na ficha (ou pela tela de sucesso) **tira o endereço antigo da fila sozinho** —
`bounce_ops.clear_for_email` roda dentro de `update_talent_fields`, sem commit próprio, para não
gravar estado parcial no meio da edição.

**Riscos e pegadinhas.**
- `useMutation` disparada por `useEffect` no carregamento da página **trava em "pending"** com o
  double-mount do StrictMode: a chamada da primeira montagem resolve contra um observer já
  descartado, e o `useRef` de trava não salva. A confirmação virou `useQuery` (`enabled`, `retry:
  false`, `staleTime: Infinity`), que desduplica pela chave e sobrevive ao remonte. O verbo segue
  POST — confirmar consome o token, não é leitura idempotente. **Regra geral: efeito no load é
  query, não mutation.**
- `_salary_for_month` do 218 tem um irmão aqui: `pending_queue` ordena por definitivo-primeiro e
  recente-primeiro, direções opostas que **não cabem numa chave composta**. São dois `sorted`
  encadeados, apoiados na estabilidade do sort do Python.
- O palpite de domínio (`Você quis dizer gmail.com?`) existe nos **dois lados** — `verify_ops` e
  `lib/cadastro.ts`. É duplicação consciente: o backend precisa dela para o log/diagnóstico e o
  frontend para avisar antes do envio, e um import cruzado entre Python e TS não existe.
- Nunca bloquear envio por formato de email: `hotmail.con` passa em qualquer regex, e regex
  apertada rejeita endereço válido de gente real. Quem separa certo de errado é a confirmação — e,
  quando ela falha, a fila.

### 218 — Superadmin corrige/exclui faixa de salário; Usuários com filtros; telas desempilhadas
`main` · **2026-08-06** · sem migration

**Motivação.** Um salário foi digitado errado e registrado. O caminho existente — registrar um
salário novo por cima — corrige dali para a frente, mas **deixa a faixa errada no histórico e o
valor errado na planilha de pagamentos**: `_ensure_salary_payments` só recria os lançamentos
`nao_pago` **sem adiantamento**, então qualquer lançamento já pago ou com adiantamento fica
congelado no valor errado, para sempre, sem tela que o conserte. Junto vieram dois pedidos de UX:
a tela de Usuários "bagunçada, sem organização nem filtro", e várias telas empilhando tudo numa
coluna estreita num monitor largo.

**O que mudou — salário.**

`user_ops` ganhou três funções e uma passou a ser fonte única: **`_rechain_salary_history`**
recalcula os `end_date` de toda a cadeia (cada faixa termina onde a seguinte começa; a última fica
vigente), desempatando por `id` quando duas faixas compartilham a mesma `start_date` — que é
exatamente o caso de "errei e regravei no mesmo dia". `add_salary`, `update_salary` e
`delete_salary` chamam a mesma função, então nenhuma delas pode deixar duas faixas vigentes.

**`_resync_salary_payments`** realinha a planilha. Regra: lançamento `nao_pago` tem `amount` e
`salary_history_id` recalculados; lançamento **já pago / "no banco" só tem a FK reatada** — o valor
é registro do que saiu do caixa e não se reescreve. Os registros são atualizados **no lugar**,
nunca recriados, e é isso que preserva os adiantamentos (`SalaryAdvance`) — a regeneração do
`_ensure_salary_payments` os preservava se abstendo de tocar no registro, o que era justamente a
causa do valor congelado.

**Decisão não óbvia:** `_salary_for_month` resolve a faixa **por mês** (a de maior `start_date`
ativa no mês), espelhando `app/financeiro/routes.py::_ensure_salary_payments` em vez de resolver
por data de vencimento — que seria mais preciso. Se as duas regras divergissem, o próximo
carregamento da tela de Pagamentos desfaria o realinhamento.

Antes de excluir uma faixa, as referências em `salary_payments.salary_history_id` são zeradas: os
lançamentos já pagos apontam para ela e a FK barraria o `DELETE`. O `_resync` reata cada uma logo
em seguida.

**Endpoints novos (SUPERADMIN, não FINANCEIRO).** `PATCH` e `DELETE` em
`/api/admin/users/<uid>/salary/<sid>`, ambos devolvendo `payments_resynced` — a UI usa esse número
para dizer quantos lançamentos em aberto mudaram. Registrar salário continua SUPERADMIN **ou**
FINANCEIRO; **corrigir o passado** é só SUPERADMIN.

**O que mudou — telas.**

`/admin/usuarios` foi reescrita: busca por nome/email, três filtros combináveis (papel, situação,
frequência de pagamento) via `FilterDropdown`/`CheckboxList`, ordenação, quatro contadores e uma
**tabela** em vez de cards empilhados, com colunas caindo por breakpoint (papéis em `md`,
frequência em `lg`, PIX em `xl`). Os filtros de situação se somam como **E** ("ativo + sem PIX"
funciona como se lê); os de papel e frequência somam como **OU** dentro da própria categoria.

A "Folha do mês" replica a cadência do gerador de pagamentos (semanal × segundas-feiras do mês,
quinzenal × 2) e diz isso na própria legenda — não é uma média inventada.

Onze telas saíram de `max-w-lg/xl/2xl/3xl` em coluna única para largura de desktop com blocos lado
a lado (ficha e criação de usuário, configurações, logs — que viraram tabela —, desempenho,
clientes e ficha do cliente, revisão e espaço de revisão, catálogo admin e seu formulário, ficha de
figurino, configuração de preços). Formulário de evento **não** foi mexido: os blocos já usam
`sm:grid-cols-2` internamente e 3xl é largura correta para formulário longo.

**Riscos e pegadinhas.**
- Item de grid nasce com `min-width: auto`. Ao colocar as tabelas de preço dentro de um grid, o
  `overflow-x-auto` do `Table` parou de agir e a página estourou 14px no celular. Todo grid novo
  leva `[&>*]:min-w-0` — se aparecer rolagem horizontal numa tela nova, é esse o suspeito.
- `add_salary` agora também roda o `_resync`: registrar um salário novo passa a **corrigir** os
  lançamentos em aberto do mês, inclusive os que têm adiantamento. É mudança de comportamento
  silenciosa em relação ao que existia, e é a metade da correção que o usuário percebe primeiro.

**Achado de brinde — a planilha mostrava toda data um dia antes.** Investigando "o valor está
errado" apareceu que o vencimento também estava: a tela exibia **04/08** para um quinzenal que vence
em **05/08**, e segunda-feira de salário semanal caía num domingo. Causa: `new Date("2026-08-05")`
— data **pura**, sem hora — é interpretada como **UTC** pela especificação, e em São Paulo (UTC−3)
volta 21h do dia anterior. O comentário de `packages/ui/src/lib/date.ts` afirmava o contrário, o que
é verdade só para `"2026-08-05T20:00:00"`. `parse` passou a montar a data pura campo a campo em
horário local, e `PagamentosPage` (que tinha cópia própria de `formatDate`) passou a usar
`formatShortDate` da fonte única. **Qualquer tela que formate campo `date` puro estava errada pelo
mesmo motivo** — corrigir na fonte única conserta todas de uma vez. Ver também feature 210.

### 217 — Tema escuro com switch na sidebar, e reestruturação da documentação
`main` · **2026-08-06** · sem migration

**Motivação.** Duas frentes pedidas juntas. (1) Tema escuro "com as cores bem vivas" — fundo quase
preto com os acentos **saturados** por cima, não um cinza lavado. (2) Uma varredura de documentação
e clean code com objetivo declarado de **economia de token**: que a próxima pessoa (ou agente) leia
pouco e entenda rápido.

**O que mudou — tema.**

Os 35 tokens eram **hex fixo** em `tailwind-preset.ts`. Viraram **variável CSS** em
`frontend/packages/ui/src/theme.css`, com dois conjuntos de valores e `darkMode: "class"`. Os nomes
dos tokens não mudaram, então **nenhuma tela precisou trocar de classe** — é isso que tornou a
conversão viável em 189 arquivos.

Princípio que guia a paleta escura: sobre fundo escuro a mesma matiz precisa ficar **mais clara e
mais saturada** para continuar legível e parecer viva, e os fundos `soft` deixam de ser pastel claro
e viram **tinta escura da própria matiz**. Daí `accent` sair de `#544596` (claro) para `#a78bfa`
(escuro), e `green-soft` sair de `#d4edda` para `#10331f`.

Dois tokens novos nasceram da conversão: **`on-color`** (tinta sobre preenchimento saturado — no
escuro o acento clareia e o branco reprovaria AA) e **`gold-ink`**. Eles precisam existir também em
`apps/public/tailwind.config.ts`, que **não consome o preset**: o `content` do Tailwind inclui
`packages/ui/src`, então o `Button` do design system referencia o token mesmo no catálogo.

**Decisão da sidebar (não óbvia).** A sidebar é escura nos dois temas. No tema escuro ela
**clareia** (`#1f1a30` → `#2a2438`) em vez de escurecer: o fundo da página é `#121016`, e manter a
sidebar mais escura que a página a faria desaparecer. É o inverso da intuição.

**Animação.** `document.startViewTransition` com revelar **circular a partir do próprio botão** — a
origem sai do retângulo do botão, não do ponteiro, para que a troca por teclado nasça do mesmo
lugar. Sol e lua se cruzam girando, sobrepostos, para não empurrar o rótulo ao lado. 240ms, dentro
da faixa de 150–350ms do Princípio IX. Fallback de crossfade onde não há suporte, e troca
instantânea com `useReducedMotion()`.

**Preferência.** `localStorage` (chave `manto-tema`), com padrão vindo de `prefers-color-scheme` na
primeira visita. Um script **inline no `index.html`** carimba a classe no `<html>` antes do primeiro
paint — sem ele há flash do tema errado a cada carregamento. Escolhido em vez de gravar no `User`
justamente por isso: preferência vinda do servidor implica flash ou fetch bloqueante.

**Riscos e pegadinhas.**
- O Portal do Artista adotou o tema junto (compartilha o preset), e na primeira passada ganhou o
  tema escuro **sem interruptor** — quem tem o sistema no escuro ficaria preso nele. `ThemeSwitch`
  ganhou `tom="claro"` e `compacto` para caber no header claro do portal.
- `MemoriaDeCalculo.tsx` já usava `dark:` sem nenhum config declarar `darkMode`: com o padrão
  `media` do Tailwind essas linhas **já reagiam sozinhas** ao tema do sistema enquanto o resto da
  tela ficava claro. Adotar `darkMode: "class"` neutralizou o bug de brinde.
- `text-white` sobre preenchimento saturado **não** vira token automaticamente: sobre a sidebar,
  sobre foto e sobre o player continua correto nos dois temas. Só vira `on-color` onde o
  preenchimento clareia no escuro.

**O que mudou — documentação.**

`03_HISTORICO_MUTACOES.md` tinha **202 KB (~61k tokens, ~30% de uma janela de 200k)** e nenhum
índice: era preciso ler tudo para achar qualquer coisa. Virou **índice + as 12 entradas mais
recentes** (47 KB); o restante foi para `docs/historico/184-199.md` e `200-207.md`. **Nenhuma
entrada foi perdida** — 43 antes, 43 depois, conjuntos idênticos (o documento é append-only por
contrato).

Três documentos novos: **`00_MAPA_DO_SISTEMA.md`** (a porta de entrada que não existia — onde cada
domínio mora, tabela de papéis, e "qual arquivo ler para cada tipo de tarefa"),
**`04_GUIA_DE_DOMINIOS.md`** (fluxos, invariantes e armadilhas) e **`05_DIVIDA_TECNICA.md`**
(achados priorizados com arquivo:linha).

O achado estrutural mais grave da auditoria está no 05: **o núcleo do domínio de agenda não está em
nenhum `*_ops.py`** — 39 símbolos privados de `app/calendar/routes.py` (3.910 linhas) são importados
por 10 módulos, inclusive pelo próprio `event_ops.py`. Isso inverte a regra do CLAUDE.md e obriga a
carregar ~49k tokens para qualquer tarefa que toque evento.

### 216 — Cachê no portal, prévia de link no WhatsApp, contraste e endurecimento de segurança
`main` · **2026-08-05** · sem migration

**Motivação.** Cinco frentes pedidas de uma vez: (1) um artista relatou que o **valor do cachê não
aparecia** no portal; (2) link de catálogo compartilhado no WhatsApp saía **sem miniatura**; (3) ao
abrir uma avaliação já enviada, não dava para **ver o que tinha sido escrito**; (4) contraste da
agenda difícil de ler; (5) auditoria de segurança (vazamento, ataque, RBAC).

**O que mudou.**

*Cachê (backend + portal).* `_role_summary` (`app/talent_portal/portal_ops.py`) passou a serializar
`cache_value`, `travel_cache`, `cache_total`, `cache_defined` e `payment_status`. Antes o cachê era
enxertado **só** no laço de `history`, então `pending_invites` e `upcoming` saíam da API sem o campo
e a tela os omitia em silêncio — regressão em relação ao portal Jinja, que exibia o valor no convite
(`app/templates/portal/home.html:170`). Novo componente `CacheLine` é a fonte única das três telas;
`PortalConvitesPage`, que não tinha **nenhuma** referência a cachê, ganhou o valor em destaque.

*Prévia de link.* `frontend/server.js` injeta Open Graph no `index.html` da vitrine para página de
produto **e de tema** (`/catalogo/categoria/<slug>`), com miniatura reencodada por
`app/catalogo/og_ops.py` (teto de bytes — arquivo grande faz o WhatsApp entregar o link sem imagem).
A injeção só roda para **crawler de prévia**: visitante humano não ganha nada com meta tag e pagaria
a latência de uma ida ao Flask em cache frio.

*Avaliação.* O Histórico só linkava a avaliação enquanto a janela de edição de 30 dias estivesse
aberta. Depois disso a avaliação continuava existindo, o backend continuava servindo e a tela sabia
se apresentar em modo leitura — mas **nada apontava para lá**. Passou a usar `rated_event_ids` e
mostrar "Ver minha avaliação".

*Contraste e UX mobile.* Correções de razão WCAG nos chips de categoria da agenda e em textos
pequenos (`tailwind-preset.ts` e `apps/portal/tailwind.config.ts`); `text-xs` virou `text-sm` onde
carregava dado operacional. `/fotos-documentos` e `/termos` **não tinham link em lugar nenhum** —
o artista não conseguia enviar foto nem CNH pelo celular; agora saem do Perfil.

**Impacto em RBAC e segurança.**
- `/uploads/<path>` servia a árvore inteira só com `@login_required`: contrato, comprovante, nota
  fiscal e RG/CNH eram baixáveis por qualquer papel. Passou a despachar por subpasta com papel
  próprio; `expenses` é checado por **dono**, porque qualquer colaborador registra gasto.
- `/portal/photo/<path>` dava a qualquer talento logado alcance a todo o `UPLOAD_FOLDER`. Restrito
  às subpastas que o portal realmente usa.
- `GET /api/talents/<id>` devolvia CPF, RG, PIX e CNH a qualquer autenticado. Campos sensíveis
  passaram a ser redigidos por padrão (`include_sensitive=False`), preservando o shape do payload.
- Upload sem allowlist de extensão (XSS armazenado no mesmo origin): allowlists por finalidade em
  `app/storage.py`; o que não é seguro inline sai como anexo com `nosniff`.
- **Trava de e-mail por ambiente** (`MAIL_SUPPRESS_SEND`): a única trava era uma `SiteSetting`, que
  mora no banco — o espelho local herda ela ligada da produção e um processo de desenvolvimento
  conseguia escrever para o endereço real dos artistas. Confirmado na prática nesta rodada.

**Riscos e pegadinhas.**
- `.xml` de nota fiscal quase foi recusado: a allowlist inicial era imagem + PDF, mas quatro telas
  oferecem `.xml`. Existe `ALLOWED_INVOICE_EXTENSIONS` separada — e `.xml` **nunca** é inline.
- `.svg` saiu do logo: com `nosniff` + `Content-Disposition: attachment` o navegador se recusa a
  desenhá-lo; aceitá-lo produziria um logo invisível.
- A `og:image` **não pôde ser verificada localmente**: nenhuma das 458 capas ativas existe em
  `instance/uploads/catalog_photos` (o espelho do banco referencia arquivos que não foram baixados).
  O encoder foi verificado isolado (JPEG de 193 KB, dentro do teto). **Conferir em produção.**
- Ao criar fixture de teste local, não invente `character_name`: o sync do Google Calendar reconcilia
  o casting e **apaga** escalação com personagem inexistente — disparando e-mail de cancelamento.

### 215 — Tela de evento em abas, com edição inline e buscas visuais
`main` · **2026-08-05** · sem migration

**Motivação.** A tela `/events/:id` da feature 190 entrega **todos** os blocos de uma vez. Para o
`SUPERADMIN`, que recebe o payload inteiro, isso são **16 painéis** empilhados em duas colunas sem
hierarquia — e no mobile uma coluna só, interminável. Três defeitos concretos: (1) o mesmo
personagem aparece **duas vezes** (uma no *Casting*, outra no *Figurino*), dobrando a altura;
(2) nada na tela responde "o que falta neste evento?"; (3) para mudar título, data ou valor era
preciso **sair** para `/events/:id/edit` — uma tela que nem existia antes da migração React e que
edita exatamente o que a tela de detalhe já mostra.

**O que mudou.**

*Frontend.* `EventDetailPage` virou um **shell de abas** — Resumo · Produção · Comercial ·
Histórico — com a aba ativa na querystring (`?aba=`), régua sticky e rolagem horizontal no mobile.
A aba só é montada se o payload trouxe algum bloco dela, então o RBAC continua sendo do servidor.
Novos: `ResumoSection` (painel *Dados do evento* editável + `PendenciasStrip`), `TalentPicker` e
`FigurinoPicker`. `ComercialSection` ganhou os painéis *Clientes* e *Pré-contrato* e edição inline
dos valores. `CastingSection` trocou o `<select>` de talentos pelo `TalentPicker`;
`FigurinoSection` trocou o `<datalist>` pelo `FigurinoPicker`. O botão "Editar" saiu da barra do
cabeçalho e virou o item **"Editar tudo (formulário completo)"** no menu Ferramentas.
`ComboboxOption` (design system) ganhou o campo opcional `badge`, renderizado à direita da opção.

*Backend.* Cinco endpoints novos em `agenda.py`/`agenda_write.py`, com núcleo em `event_ops.py`
(`update_event_basics`, `update_event_comercial`, `set_event_clients`, `set_event_form_response`,
`assignable_talents_for_event`). `_serialize_talent` passou a incluir `photo_url`.

**Regras de negócio e RBAC.** Os quatro endpoints de escrita usam `_can_create_event()` — o mesmo
gate do `PATCH /api/events/<id>` (`COMERCIAL`/`SUPERADMIN`), porque cobrem os mesmos campos
sensíveis; mudar a data de um evento tem o peso de criá-lo. Nenhum gate foi afrouxado: quem já não
podia editar em bloco continua sem editar inline, com os painéis em leitura. `casting-options` é
leitura para qualquer autenticado, igual a `/api/talents`. `update_event_basics` mantém a
sincronização best-effort com o Google Agenda de `update_event_core` (falha vira aviso, não
bloqueio). Cortesia/permuta continua zerando a venda no servidor.

**Rotas e endpoints novos.**
- `GET /api/events/<id>/casting-options` — talentos ativos com `photo_url` e `availability`
  calculada contra a janela **deste** evento (uma consulta para todos, via `talent_availability`).
- `PATCH /api/events/<id>/basico` — título, tipo, data/horário, local, descrição.
- `PATCH /api/events/<id>/comercial` — valores, pagamento, vendedor, comissão.
- `PUT /api/events/<id>/clients` — substitui a lista (corpo é a lista inteira; `[]` desvincula).
- `PATCH /api/events/<id>/form-response` — vincula/desvincula o pré-contrato (409 se preso a
  outro evento — nunca roubamos o pré-contrato de outra venda).

**Riscos e pegadinhas.**
1. **Isolamento é a razão de existirem endpoints estreitos.** O `PATCH /api/events/<id>` da 184
   reescreve elenco e clientes junto: usá-lo para salvar só o horário destruiria escalas. Por isso
   cada função nova toca apenas o seu recorte — e o `verify_215` testa exatamente isso (elenco e
   clientes intactos depois de salvar cabeçalho e valores).
2. **Descrição é HTML do Google Agenda.** O textarea do Resumo mostra a versão em texto puro
   (`descriptionToText`), mas enviar essa conversão de volta achataria `<br>` e âncoras — e o
   achatamento iria para o Google no próximo sync. O formulário só manda o texto digitado se o
   usuário **realmente tocou** no campo; e `PATCH /basico` trata `description` **ausente** como
   "não mexa". Mesma armadilha que o hotfix 210 já tinha documentado para `/events/:id/edit`.
3. **Data/hora continuam sendo horário de parede.** O formulário inline usa `dataDeIsoLocal` /
   `horaDeIsoLocal` (recorte de string), nunca `Date` — o caminho que na 210 gravava +3h.
4. `?aba=` inexistente (link antigo, ou papel sem aquele bloco) cai no Resumo em vez de renderizar
   tela vazia. A troca de aba usa `replace` e **preserva os demais parâmetros** da URL.
5. `casting-options` tem chave por evento e sem `staleTime`: escalar alguém muda a agenda dos
   outros, e salvar data/hora invalida a lista (a disponibilidade é relativa à janela).

**Aviso de teto de cachê (mesma feature).** `EventRole.cache_cap` é gravado na criação quando o
evento vem da calculadora (`routes.py::_create_roles_from_input`, `cache_cap=cache_val if
from_orc`), e `assign_casting_role` **rebaixa** ao teto qualquer cachê maior salvo por não-
superadmin. O campo era serializado desde a 190 mas **nenhuma tela React o usava**: quem digitava
acima via "✓ Salvo" e o número voltava sozinho, sem explicação (a tela Jinja avisava; a migração
perdeu isso). Agora o card mostra o aviso — **sem nunca exibir o valor do teto**, por decisão de
produto — e reespelha o `cache_value` da resposta, para a tela não continuar exibindo o número
recusado. Só ~20% dos cargos têm cap (266/1353 no banco local): evento criado à mão não tem teto,
e aí nada muda.

**Verificação.** `scripts/db/verify_215_evento_abas_edicao_inline.py` contra `manto_local` —
49/49, incluindo o isolamento dos recortes, o 403 do casting no cabeçalho, o 409 do pré-contrato
alheio, a hora de parede preservada, o `conflict` aparecendo na busca de talento e o contrato do
teto (casting salvando 500 sobre cap 200 recebe 200 de volta na resposta e no banco; superadmin
ultrapassa).

### 214 — Hotfix: Revendedor EducaManto sem acesso a nada (calculadora incluída)
`main` · **2026-08-05** · sem migration

**Motivação.** Os dois usuários com o papel `REVENDEDOR_EDUCAMANTO` não conseguiam usar a
calculadora para vender. Na verdade **nada** funcionava para eles: até `/api/auth/me` falhava.

**Causa.** O `_revendedor_guard` (feature 078) roda em `before_request` e redireciona para
`/agenda` tudo que não estiver na allowlist de páginas — e `/api` nunca esteve nela, porque na
época o perfil só usava telas Jinja. Com a 206 tornando o React a interface primária, **toda**
chamada da SPA passou a levar 302. E o sintoma é mudo: o navegador segue o redirect, o servidor do
frontend responde `/agenda` com o `index.html` (status 200), e o `apiFetch` morre no `JSON.parse`
sem mensagem. Reproduzido com usuário real: 302 → `/agenda` em `auth/me`, `educamanto/packages`,
`educamanto/historico`, `agenda` e `educamanto/calcular`.

**O que mudou.** O guard passou a tratar `/api/*` separado: libera `/api/auth`, `/api/agenda`,
`/api/events` e `/api/educamanto` — o **espelho exato** das páginas que o perfil já podia abrir,
sem ampliar nada — e devolve **403 JSON** no resto, em vez de redirect. A allowlist de páginas
continua igual para as superfícies Jinja restantes.

No React, o revendedor passou a **entrar direto na Agenda**: a Home não é do perfil dele e o
servidor recusa os dados dela. Vale no login e em quem chega a `/` por favorito (`rotaInicial()` e
o componente de rota `HomeOuAgenda`, ambos apoiados em `isRevendedorOnly` no `useAuth`).

**Pegadinha.** Guard de navegação que responde **redirect** não serve para API: o cliente JSON
recebe HTML com 200 e falha em silêncio. Sempre que um `before_request` puder alcançar `/api/*`,
a resposta tem de ser status de erro com corpo JSON. Mesma família dos gaps de proxy da 206 —
o denominador comum é "HTML com 200 chegando onde se esperava JSON".

**Verificação.** `verify_214` 14/14 contra `manto_local`: as quatro rotas do perfil respondem 200
em JSON; a calculadora calcula de verdade (pacote real, 2 dias, transporte de 120 km); quatro
rotas fora do perfil devolvem 403 JSON (não 302); multi-perfil (revendedor + comercial) segue sem
restrição; e página Jinja fora do perfil continua redirecionando. Na tela, login do revendedor
cai em `/agenda`, o menu mostra só Agenda/EducaManto/Histórico e a calculadora devolve os valores
com a comissão.

### 213 — Acervo 3D: superadmin exclui peça já usada, desvinculando de todos os eventos
`main` · **2026-08-05** · sem migration

**Motivação.** Peça do Acervo já usada em evento não podia ser excluída de jeito nenhum — a
única saída era inativar. O dono do sistema precisa poder apagar de vez (peça duplicada,
cadastrada errada, arquivo trocado), assumindo que o presente some dos eventos.

**O que mudou.** `DELETE /api/3d/acervo/<id>` aceita `?force=true`: apaga os `Event3DGift`
daquela peça antes de removê-la. O padrão **não mudou** — sem `force`, peça em uso continua
recusada com a orientação de inativar, para o Artista 3D não apagar histórico sem querer. O
`force` exige **SUPERADMIN** (o gate normal do módulo, `require_3d_access`, também aceita
`ARTISTA_3D`, então há uma checagem extra no endpoint).

`delete_acervo_item(item, *, force=False)` faz a cascata explicitamente: nada no banco apagaria
os presentes sozinho (`Event3DGift.item_id` não tem `ondelete`), e é justamente por isso que a
exclusão era barrada. O `AuditLog` grava **de quantos eventos a peça foi desvinculada** — depois
não há como reconstruir.

**UX.** A confirmação virou uma caixa de seleção própria ("Excluir mesmo assim, removendo o
presente de todos os N evento(s) e da Fila de Impressão. Não dá para desfazer"), e o botão fica
**desabilitado** até ela ser marcada; o rótulo muda para "Excluir e desvincular". Não é um segundo
clique no mesmo botão de propósito — exclusão em cascata não pode acontecer por engano. Quem não
é superadmin continua vendo só a orientação de inativar.

**Riscos e pegadinhas.** O presente some da tela do evento **e** da Fila de Impressão, então o
hook invalida as duas caches. Nada mais no banco referencia `Event3DGift`, então não sobra órfão.
Verificação: `verify_213` 17/17 contra `manto_local` (peça sem uso segue simples; peça em uso
recusada sem `force` para os dois papéis; `force` do Artista 3D → 403 sem apagar nada; `force` do
superadmin → 204 com presentes removidos e auditoria contando os vínculos) e o fluxo completo
exercitado no navegador (checkbox habilita o botão, requisição sai com `?force=true`, peça some da
lista e o presente some do evento).

### 212 — Hotfix: diálogos abrindo pela metade, fora da tela
`main` · **2026-08-05** · sem migration

**Motivação.** "Em diversas páginas o pop-up fica pela metade e não consigo mexer": o diálogo
abria com o topo no meio da tela e a metade de baixo para fora, sem rolagem que alcançasse o
resto. Atingia **11 telas** — todas as que usam o `Dialog` do design system (Novo post de
marketing, detalhe de resposta de formulário, memória de cálculo do orçamento, gastos
recorrentes, fila e acervo 3D, comissões, histórico EducaManto, cabeçalho do evento…).

**Causa.** O painel do `DialogContent` era centralizado por `left-1/2 top-1/2` +
`-translate-x-1/2 -translate-y-1/2` (Tailwind) **e** era um `motion.div` animando `scale`/`y`. O
Framer Motion escreve `transform` no **estilo inline**, que vence as classes utilitárias — a
centralização evaporava e sobrava só `left: 50%; top: 50%`, ou seja, o **canto superior esquerdo**
do diálogo no centro da tela. Confirmado no DOM: `transform: translateY(8px) scale(0.96)`.

**O que mudou.** Centralização por **flex**, não por transform: o `Content` do Radix passou a
viver dentro de `fixed inset-0 overflow-y-auto` > `flex min-h-full items-center justify-center
p-4`. Diálogo curto centraliza; diálogo mais alto que a janela faz o **container rolar** em vez de
vazar pelo rodapé. O Framer Motion continua animando `opacity`/`scale`/`y` — agora o `transform`
serve só à animação, não ao layout. Fechar clicando fora segue funcionando: quem cuida disso é o
`onPointerDownOutside` do `Content` do Radix, não o overlay.

**Pegadinha (vale para todo componente animado).** Não centralize com `translate` de utilitário um
elemento cujo `transform` é animado — a biblioteca de animação sobrescreve. Use flex/grid no
container. O `Modal` de `apps/internal/src/components/Modal.tsx` já fazia certo (flex + `max-h`),
o que explica por que só os `Dialog` quebravam.

**Verificação.** No navegador, contra a cópia de produção: "Nova postagem" (1280×720) topo 57 /
base 679, dentro da tela e centralizado; detalhe de resposta do formulário topo 74 / base 662;
mobile 375×812 dentro das margens; e o caso estrutural — painel de 1099px numa janela de 420px:
o container rola (1177px) com topo **e** rodapé alcançáveis. Typecheck e build limpos nos três
apps.

### 211 — Vitrine: quadro da foto com teto e piso
`main` · **2026-08-05** · sem migration

**Motivação.** Na página do produto, o tamanho da foto mandava no layout inteiro. "Às de Copas"
(retrato alto e de arquivo grande) tomava a tela e **espremia a coluna do texto até virar uma
tira**: título quebrado em duas linhas, tags empilhadas uma por linha e botões virando bolinhas.
"80's Neon", com foto menor, ficava correto. Cada produto abria de um jeito.

**Duas causas, não uma.**

1. **Coluna espremida** — a culpa não era da altura, era da largura. O `grid-cols-[1.1fr_1fr]`
   parece garantir a proporção, mas item de grid nasce com `min-width: auto`: a coluna **não
   encolhe abaixo da largura natural do conteúdo**. Uma foto de arquivo grande empurrava a
   coluna da direita para fora da sua fração. `min-w-0` nas duas colunas devolve o controle ao
   `1.1fr/1fr` (medido depois: 568px / 516px, como esperado).
2. **Quadro sem limites** — a galeria só tinha teto (70vh) e nenhum piso, então retrato alto
   virava parede e paisagem larga virava tira. O palco agora vive numa faixa: piso de 380px,
   teto de `min(62vh, 620px)`. A foto continua inteira (`object-contain`), o que sobra é o fundo
   do quadro.

**Onde a garantia mora.** Teto e piso são **CSS** (`min-height`/`max-height`) no elemento do
palco, não só conta em JavaScript. Assim valem antes de a foto carregar, quando ela falha, e
depois de o usuário redimensionar a janela — a altura calculada no `onLoad` é um pixel fixo que
envelhece, e não havia listener de resize. O cálculo em JS continua, para o quadro já nascer no
tamanho certo em vez de crescer na frente do cliente.

**Pegadinha.** A altura do palco saiu do `animate` do Framer Motion e virou `style` + transição
CSS. Tamanho de quadro precisa valer no primeiro quadro renderizado; entregá-lo à biblioteca de
animação deixava o palco com 24px quando a imagem falhava.

**Verificação.** Typecheck e build limpos nos três apps; proporção das colunas e a faixa aplicada
(`min-height: 380px`, `max-height: 446.4px` numa janela de 720px) conferidas no DOM. A cópia
local não tem os arquivos de mídia (só o banco vem de produção), então a conferência visual com
fotos reais foi feita na página publicada.

### 210d — Hotfix: navegador preso no bundle antigo (e vínculo de ficha mais óbvio)
`main` · **2026-08-05** · sem migration

**Motivação.** Chegou o relato "não dá para vincular ficha depois de criado o personagem", com
print do painel de Personagens sem o botão. O botão **já estava em produção desde a 209** — o
print mostrava a versão da 207 (dava para saber pelo rótulo "sem vídeo", que a 209 removeu).

**Causa raiz — deploy que não chega no usuário.** O `serve-handler` não manda `Cache-Control`
nenhum. Sem esse cabeçalho, o navegador aplica **cache heurístico** em cima do `Last-Modified` e
guarda o `index.html` — que é justamente quem aponta para o bundle com hash. Resultado: o deploy
sobe, a sondagem em produção passa (o servidor entrega o arquivo novo para quem pede), e mesmo
assim o usuário continua rodando o JavaScript velho até dar refresh forçado. Isso vale para
**todo** deploy do frontend, não só este caso.

`frontend/server.js` passou a declarar o contrato padrão de SPA com assets versionados:
`Cache-Control: no-cache` para HTML (pode guardar, mas **revalida sempre**; o arquivo tem menos
de 1 KB e vira 304 quando nada mudou) e `public, max-age=31536000, immutable` para `assets/*`
(o hash está no nome, então conteúdo novo = URL nova). A regra de `assets` vem depois de
propósito: o `serve-handler` percorre a lista inteira e a última que casar vence.

**UX.** O selo "⚠ Sem ficha vinculada" virou botão — "⚠ Sem ficha vinculada — vincular" — e abre
o mesmo painel do botão "Ficha & página". É onde o olho bate ao procurar o que falta; deixar a
ação só atrás do outro botão dava a impressão de que não dava para vincular depois de criar.

**Riscos e pegadinhas.** "Verifiquei em produção" ≠ "o usuário está com isso": a sondagem busca o
bundle direto, o navegador dele não. Quando um relato descrever uma tela que não bate com o
código, procure um texto que só existe na versão antiga antes de sair caçando bug — foi o "sem
vídeo" que resolveu este. Verificação: `frontend/scripts/verify-proxy.mjs` ganhou a seção "Cache
do navegador" (HTML das 3 SPAs com `no-cache`, asset com `immutable`) — todos os checks OK; e o
vínculo de ficha foi exercitado de ponta a ponta no navegador (vincular pelo selo, gravar,
desvincular pelo ✕).

### 210c — Hotfix: Comercial voltou a enxergar o pagamento do evento
`main` · **2026-08-05** · sem migration

**Motivação.** O Comercial criava o evento e subia o comprovante, mas não via se a cliente já
havia pagado — sumiram o painel "Comprovantes de pagamento" (com o "Recebido X de Y" e o selo
"Quitado ✓") e o de "Reembolsos".

**Causa.** Na API, `data["pagamentos"]` e `data["reembolsos"]` foram colocados no bloco
`show_financeiro` (FINANCEIRO/SUPERADMIN). No Jinja os dois painéis ficavam dentro de
`{% if show_comercial %}` (`event_detail.html` 1982-2196) — quem vende sempre viu. Incoerência
visível: `reembolsos_pendentes_total` já ia para o Comercial, então ele lia "há R$ X pendente"
sem poder ver do que se tratava.

**O que mudou.** As duas chaves passaram para o bloco `show_comercial`. Nada mudou no React: os
painéis já apareciam por presença de chave (o servidor decide), e o `PagamentosPanel` já trazia o
"Recebido/Quitado", a lista e o formulário de novo comprovante.

**RBAC — o que NÃO mudou.** Subir comprovante e registrar/cobrar reembolso sempre foram
`_CAN_EDIT_EVENT` (inclui Comercial) nos endpoints; editar valor e excluir comprovante/reembolso
seguem restritos a SUPERADMIN, checados no endpoint e escondidos no React por
`flags.is_superadmin`. `kpi` e `gastos` (lucro, cachês, despesas) continuam só no bloco
financeiro — foi só isso que sobrou lá.

**Pegadinha.** Ao migrar um bloco do Jinja para a API, o gate tem de ser o do **template**, não o
do "parece financeiro". Verificação: seção 6 do verify_210 (43/43) com usuários de papel puro
(Comercial vê pagamentos e não vê KPI; Comercial sobe comprovante → 201, mas edita/exclui → 403;
Financeiro segue com tudo; Casting segue sem ver venda nem pagamentos) e conferência na tela com
"Ver o sistema como COMERCIAL".

### 210b — Hotfix: buscador de pré-contrato mudo
`main` · **2026-08-05** · sem migration

**Motivação.** O campo "Pré-contrato (formulário recebido)" de `/events/new` e
`/events/:id/edit` não devolvia nada para nenhum termo.

**Causa.** `FormResponsePicker` chamava `${API_BASE}/formularios/respostas/search` — a rota
**Jinja**, fora de `/api`. `frontend/server.js` só repassa ao Flask os prefixos de
`BACKEND_PREFIXES`, e `/formularios` não pode entrar lá: é rota do React Router (a tela de
Formulários). Resultado: a chamada caía no fallback da SPA e recebia o `index.html` **com status
200** — `r.ok` era verdadeiro, o `JSON.parse` estourava e o `.catch(() => setResults([]))`
transformava a falha em lista vazia. Ninguém via erro nenhum.

Antes da 206 isso funcionava porque `VITE_API_BASE_URL` apontava para o domínio do Flask e a
chamada não passava por proxy nenhum. Mesma família dos gaps de proxy da migração — e o único
caso restante: `/figurinos/<id>/print` e `/figurinos/print-event/<id>` já estavam cobertos por
`BACKEND_PATTERNS`, e uma varredura em `apps/*/src` não achou outra chamada fora de `/api`.

**O que mudou.** O componente passou a usar `apiFetch("/api/formularios/respostas/search")` — o
endpoint equivalente já existia em `app/api/formularios_admin_read.py`, sem tela que o usasse. A
lista agora mostra tipo · telefone · data do evento. Estados de **buscando**, **nenhuma resposta
encontrada** e **erro** substituíram o silêncio: a lição do bug é que "lista vazia" e "a chamada
falhou" não podem se parecer.

`formularios_ops.search_responses` ganhou **busca por data do evento** (`dd/mm/aaaa`, `dd/mm/aa`,
`dd-mm-aaaa`, ISO) — o campo prometia "nome, telefone ou data" e só fazia nome e telefone. O
casamento por telefone passou a exigir 4+ dígitos: com data no jogo, um "12" digitado no meio de
`12/08/2026` casava com meio banco de telefones.

**Riscos e pegadinhas.** Ao consumir rota do Flask a partir do React, use **sempre** `/api/*`.
Fora de `/api`, só com entrada explícita no proxy (`server.js` **e** os `vite.config.ts`), e por
regex restrito quando o prefixo colide com rota do React Router. Verificação: seção 5 do
verify_210 (30/30) e os quatro caminhos conferidos no navegador (nome, telefone, data e termo sem
resultado).

### 210 — Hotfix: horário deslocado, anexo do evento e orçamento sem saída
`main` · **2026-08-05** · sem migration

**Motivação.** Três regressões críticas apareceram junto quando a 206 tornou o React a interface
primária — todas em código que já existia, mas que só virou o caminho real dos usuários agora:
horários de eventos "mudando sozinhos", comprovante falhando sempre depois de criar o evento, e a
calculadora de orçamento sem a memória de cálculo nem a tela de apresentação da proposta.

**1. Horário deslocado +3h a cada edição (o mais grave).**
`start_at`/`end_at` são **horário de parede de São Paulo** — o banco guarda naive (ver
`service.py::parse_event_datetime`) e a API serializa com `.isoformat()`, sem fuso. O
`EventEditPage` hidratava o formulário com `new Date(iso).toISOString().slice(...)`: o `Date`
interpretava a string como horário local do navegador e o `toISOString` convertia para UTC,
abrindo todo evento com **+3h**. Salvar gravava o horário deslocado no banco **e empurrava para o
Google Agenda** — por isso os dois "concordavam" no valor errado e não havia divergência para
comparar. Em evento noturno (≥ 21h) a **data** também pulava um dia, e o fim virava madrugada do
dia seguinte pela regra da meia-noite do `_build_start_end`.

Correção em `lib/horaLocal.ts` (`dataDeIsoLocal`, `horaDeIsoLocal`, `hojeYmd`): para preencher
formulário e comparar datas, **recorta a string, nunca passa por `Date`**. `GastosExtrasPage` e
`GastosRecorrentesPage` usavam `new Date().toISOString().slice(0,10)` como "hoje" — depois das 21h
isso já dava o dia seguinte; passaram a usar `hojeYmd()`.

No mesmo `reset()`, `description` era hidratada com `""` enquanto o PATCH manda a descrição
inteira: **toda edição apagava a descrição do evento** (e a do Google Agenda), inclusive os blocos
com dados da contratante. Passou a hidratar `data.event.description`.

**2. Comprovante "sempre falhou" ao criar evento.** A fase 2 do `EventCreatePage` (anexos) usava
`useAddPayment(createdEventId ?? 0)`. `setCreatedEventId` só tem efeito no render seguinte e a fase
2 dispara ainda dentro do `onSuccess` da criação — o hook continuava preso em `0` e o upload ia
para `POST /api/events/0/payments` → 404. Determinístico: o evento nascia certo e **todo** anexo
falhava. "Tentar novamente" funcionava, porque aí o estado já tinha atualizado — o que fazia
parecer instabilidade de rede. Os uploads viraram funções soltas
(`enviarComprovante`/`enviarContrato`/`enviarReembolso`/`enviarObservacaoComFoto`), que recebem o
`eventId` por argumento; os hooks passaram a ser casca fina em volta delas.

**3. Memória de cálculo virou a mensagem de WhatsApp.** O diálogo "Ver memória de cálculo" mostrava
`quote.message`. O painel do Jinja (`orcamento/index.html` + `static/js/orcamento.js`) montava a
memória **no cliente**, duplicando a conta — motivo de ela ter se perdido na migração.
`quote_ops.calculate_quote` agora emite a memória junto com o cálculo (chave `memoria`), linha a
linha e na ordem em que cada parcela entra: cachê por profissional, coordenador, subtotal, markup,
brinde, adicional noturno, técnico, maquiador, transportes, acréscimos, NF e total. A verify prova
que a soma das parcelas fecha com os totais — a memória não pode "explicar" um número diferente do
cobrado. No orçamento personalizado a memória mostra só cachê-base × multiplicador (ou o valor
digitado), porque transporte/NF/acréscimo realmente não entram ali.

**4. "Gerar Orçamento" não levava a lugar nenhum.** Só salvava e o botão virava "Orçamento salvo".
Nova rota `/orcamento/:id` (`OrcamentoResultadoPage`), sucessora de
`app/templates/orcamento/resultado.html`: mensagem de WhatsApp copiável, resumo por duração,
detalhamento do transporte, memória de cálculo, baixar PDF e enviar por e-mail. O histórico ganhou
"Abrir orçamento" apontando para ela. Nenhum endpoint novo — `historico/<id>`, `/pdf` e
`/enviar-email` já existiam sem tela que os usasse.

**Rotas.** React: `/orcamento/:id` (declarada **depois** de `/orcamento/historico` e
`/orcamento/configuracoes`, senão `:id` casaria com elas). Backend: nenhuma nova; `quote.memoria`
é chave nova em `POST /api/orcamento/calcular` e no detalhe do histórico (orçamentos salvos antes
disso não têm a chave — o React trata como "memória não registrada").

**Riscos e pegadinhas.**
- Nenhum `Date` deve tocar em `start_at`/`end_at` para produzir valor de formulário. O bug
  sobreviveu meses porque `new Date(iso)` **exibe** certo para quem está em São Paulo — só quebra
  ao voltar para string via `toISOString()`.
- Os eventos editados enquanto o bug existiu ficaram com o horário deslocado nos dois lados (banco
  e Google), então não há como detectá-los por divergência. `scripts/db/relatorio_horarios_
  deslocados.py` lista os candidatos pelo log "Editou os dados do evento" e sugere o horário
  original, para conferência humana — não corrige nada sozinho.
- Ferramenta nova de desenvolvimento: `scripts/db/run-local-sem-google.py` sobe o Flask contra
  `manto_local` com `insert/update/delete_event` do Google dublados. Sem isso, reproduzir criação
  de evento no navegador cria lixo no calendário de produção.
- Verificação: `verify_210_horario_anexo_orcamento.py` 23/23 contra `manto_local` (round-trip do
  PATCH sem deslocar em evento noturno, descrição preservada, anexo com id real ✕ id 0, memória
  fechando com os totais, PDF e e-mail). Typecheck e build limpos nos três apps.

### 209 — Catálogo como espinha organizacional (página própria + fichas + busca)
`main` · **2026-08-05** · migration `e7a1c94f20b3` (*own_item_id em catalog_characters*)

**Motivação.** O catálogo deixa de ser só vitrine e vira o início da organização: tema com
elenco embaixo (Abba), personagem com ficha de figurino vinculada (métrica de cobertura),
personagem que TAMBÉM tem página própria e buscável (Coelho Branco dentro do tema Alice), e
variação de figurino como personagem separado (Gabby Boneco ✕ Humanizada — decisão do dono:
a Humanizada mantém página vendável na busca).

**Modelo.** `catalog_characters.own_item_id` (FK catalog_items, UNIQUE, SET NULL): o
personagem aponta para o item que É a página dele. Hierarquia de UM nível, de propósito —
tema com elenco não pode virar personagem de outro tema (validação em `set_own_item`/
`adopt_item_as_character`). O relacionamento `CatalogItem.characters` precisou de
`foreign_keys` explícito (dois FKs para a mesma tabela = AmbiguousForeignKeysError no boot).

**O que mudou.**

*Ops/API* — `catalog_character_ops`: `set_own_item`, `toggle_own_page` (checkbox "Página
única" = `is_active` do item vinculado; reversível, nunca apaga), `adopt_item_as_character`
(foto COPIADA da capa via `storage.copy_file`). Endpoints SUPERADMIN:
`POST /api/admin/catalogo/personagens/<id>/pagina-propria`, `.../pagina-unica`,
`POST /api/admin/catalogo/<tema_id>/adotar-item`.

*Vitrine* — `_character_summary` público ganhou `own_item_slug` (só quando a página está
ATIVA): o tile do elenco vira link para a página própria. Detalhe do item ganhou
`parte_de_tema` → selo "✦ Parte do tema Alice" com volta ao elenco. `_item_summary` da
grade ganhou `tags` e a busca client-side passou a incluí-las — "alice" acha o Coelho pela
tag, sem personagens poluindo os resultados.

*Admin* — `FigurinoSheetPicker` novo (busca realtime sem acento + thumb da ficha; fichas
com nome batendo com o personagem sobem ao topo) substitui os DOIS `<select>` cegos (painel
de personagens e vínculo rápido da árvore). Cada personagem ganhou o bloco "Ficha & página"
(picker + controles de página própria). Painel ganhou "Adotar item existente como
personagem". Listagem ganhou o termômetro `characters_com_ficha/characters_total` por tema
+ soma no topo, e o rótulo "página única — elenco de X" nos itens adotados.

**Riscos e pegadinhas.**

1. **Adoção COPIA a foto da capa** — nunca referencia (`delete_file` é chamado em 5 pontos
   sem saber de compartilhamento; mesmo racional do drag de foto da 207).
2. **Desligar a "página única" usa `is_active` do item** — o mesmo flag do gerenciador.
   Reativar o item pelo gerenciador religa a página do personagem (comportamento desejado:
   um flag só, sem estado paralelo).
3. **manto_local está atrás da produção** (o Abba da assistente não existe na cópia local).
   Rodar `refresh-local-db.ps1` antes do mutirão de organização.
4. Regra de modelagem registrada: versão de TEMA inteiro = temas separados (Alice Desenho ✕
   Live Action); variação de FIGURINO = personagens separados no mesmo tema (Gabby Boneco ✕
   Humanizada), cada um com sua ficha — a métrica de cobertura conta certo sozinha.

### 208 — Restauração do papel ENSAIO (dashboard + agendamento + presença)
`main` · **2026-08-05** · sem migration

**Motivação.** Incidente relatado pela equipe: a home do papel ENSAIO ficou vazia
("Tudo em dia!") após a 206. A auditoria mostrou que o papel perdeu TRÊS capacidades — o
dashboard inteiro (ensaios a agendar/agendados/órfãos + presença pendente), o
**agendamento de ensaios** (create/edit/delete/link eram rotas Jinja sem equivalente
`/api`) e a **atribuição do Técnico de Som (Presença)** (no React a vaga só era editável
por casting; no Jinja era tarefa do ensaio).

**O que mudou.**

*Backend* — `event_ops.py` ganhou o núcleo extraído das rotas Jinja: `create_ensaio`,
`update_ensaio`, `delete_ensaio`, `link_ensaio_to_show`, `assign_tech_presence`,
`build_ensaio_times` (regra da meia-noite preservada) e `resolve_ensaio_location`
(dependências de `routes` importadas só em runtime — sem ciclo de boot). Endpoints novos:
`POST /api/events/<id>/ensaios`, `PATCH/DELETE /api/ensaios/<id>`,
`POST /api/ensaios/<id>/vincular`, `POST /api/events/<id>/presenca` — todos gated por
`_CAN_ENSAIO` (Ensaio/Casting/Superadmin). `dashboard_service.compute_ensaio_tasks` +
seção `ensaio` no `/api/dashboard` (gate: ENSAIO ou superadmin, paridade com a home
Jinja). `serialize_event_detail` expõe `ensaios`, `presenca` e (em eventos ENSAIO)
`ensaio_pai`.

*Frontend* — `EnsaioSection` no detalhe do evento: no SHOW lista/agenda/cancela ensaios e
define a presença (select de talentos); no próprio ENSAIO mostra o pai (ou o estado órfão
com busca de show para vincular — reusa `useAgendaSearch`), edita horário e cancela.
Dashboard ganhou o painel "🎭 Ensaio" com as quatro listas.

**Riscos e pegadinhas.**

1. **A resposta do PATCH/DELETE de ensaio é o detalhe do SHOW pai** (a tela que o painel
   refaz). Na página do próprio ensaio isso corromperia o cache se fosse para
   `setQueryData(["event", ensaioId])` — os hooks da página do ensaio usam
   `invalidateQueries` em vez do write-through padrão.
2. **`verify_208` contra manto_local toca o Google Calendar REAL** (o token vive no banco
   copiado): o ensaio de teste é criado e excluído de verdade. Transitório, mas visível
   por segundos na agenda.
3. **Excluir um show cascateia para os ensaios filhos** — a limpeza de teste precisa
   limpar as tabelas satélite de TODOS os eventos antes de deletar qualquer um.
4. O gate do dashboard é ENSAIO/superadmin (como a home antiga); o gate de ESCRITA é
   `_CAN_ENSAIO` (inclui CASTING). São padrões diferentes de propósito — casting agenda
   ensaio pelo evento, mas não carrega o painel de pendências.
