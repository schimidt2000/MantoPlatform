# Lojas Checklist: 386 — A Manto vira aplicativo de celular

**Propósito**: cada exigência da App Store, do Google Play e da lei brasileira que pode reprovar ou tirar o
app do ar tem um requisito, uma tarefa ou uma pendência do dono, e uma evidência para marcar antes do envio
**Created**: 2026-12-12
**Feature**: [spec.md](../spec.md) · [plan.md](../plan.md) · [pendências do dono](../pendencias-do-dono.md)

**Nota**: gerado pelo `/speckit-checklist` a partir de `pesquisa/pesquisar_*.md` e `pesquisa/conferir_*.md`.
A primeira parte confere se a exigência está escrita (marcada agora). A segunda é marcada com evidência na
Entrega 3 (o que é código) e na Entrega 4 (o que é formulário de loja). "(dono)" = só o dono faz.

## Portões da Manto (fixos — constituição, §Portões de Qualidade)

- [ ] CHK001 `cd frontend && npm run typecheck` limpo (três SPAs e `@manto/nativo`); `cd mobile && npm run typecheck && npm run build` limpo
- [ ] CHK002 `ruff check` limpo nos arquivos Python tocados; `ruff format` só em arquivo novo
- [ ] CHK003 `verify_386.py` verde contra `manto_386`, escrita conferida por conexão separada, os cenários que devem falhar falhando
- [ ] CHK004 Telas abertas de verdade em 390×844 (Browser pane, com o dublê do app) e roteiro de aparelho feito em Android (Entrega 1) e iPhone (Entrega 4)
- [ ] CHK005 Migration `f386a1b2c3d4` à mão, aditiva, sobre o head conferido na hora do merge; `upgrade` e `downgrade` rodados no espelho
- [ ] CHK006 `startCommand` intacto; a mudança de `ignoredPaths` do `render.yaml` vai no lote, fora do horário
- [ ] CHK007 Gate de RBAC em função em cada endpoint novo; tabela em `docs/01` §4.3; um cenário de recusa por endpoint
- [ ] CHK008 Docs por fonte única: `docs/00`, `docs/01`, `docs/02`, `docs/03`, `docs/05`, `docs/regras-de-negocio/app-celular.md`, notas em `docs/decisoes/`, emenda 3.4.0, `DEVELOPMENT.md`
- [ ] CHK009 Nível 1: `/speckit-converge` sem gaps em cada entrega
- [ ] CHK010 Texto novo revisado pelo Princípio XV, lido na tela aberta e no aparelho (inclusive os textos de permissão)
- [ ] CHK011 Nenhum segredo no repositório: `git ls-files` sem `google-services.json`, `GoogleService-Info.plist`, `.p8`, `.jks`, `.keystore`, JSON de conta de serviço
- [ ] CHK012 Antes de "em produção": `git status` limpo, cabeçalho do `docs/03`, sonda `/api/` com JSON; antes de "na loja": versão aprovada visível na loja e instalada num aparelho de fora da equipe

## Está escrito? (qualidade dos requisitos)

- [x] CHK013 A spec lista os motivos de reprovação e liga cada um a um requisito? [Completude, Spec §"O que faz um app ser reprovado"]
- [x] CHK014 Está definido o que o app tem de nativo além de mostrar o site (escolha, biometria, aviso, sem conexão, câmera, compartilhar)? [Clareza, Spec §FR-001 a FR-005, FR-016 a FR-027]
- [x] CHK015 Está definido que login, primeiro acesso, recuperar senha e cadastro acontecem dentro do app, e o que abre fora? [Clareza, Spec §FR-006]
- [x] CHK016 Excluir conta: está escrito onde fica, o que acontece na hora, o prazo, o que se guarda e quem conclui? [Completude, Spec §História 6, FR-038 a FR-041]
- [x] CHK017 A lista exata do que se apaga e do que se guarda está marcada como decisão do dono, com default? [Lacuna assumida, Spec §Premissas; research D13]
- [x] CHK018 Está definido o que o revisor vê e que ele não vê dado real? [Completude, Spec §História 8; research D15 — decisão do dono]
- [x] CHK019 Cada permissão tem o momento do pedido, o motivo e o comportamento quando negada? [Clareza, Spec §FR-042 a FR-046]
- [x] CHK020 O aviso na tela bloqueada tem regra de conteúdo (sem valor, CPF, cliente)? [Clareza, Spec §FR-030]
- [x] CHK021 O que fica fora (conteúdo digital, bate-papo entre usuários, rastreamento) está dito? [Escopo, Spec §FR-051, Fora de escopo]
- [x] CHK022 As exigências com data futura estão registradas como dívida com data? [Completude, research D19]
- [x] CHK023 O que só o dono faz está numa lista única, com endereço, custo e ordem? [Completude, pendencias-do-dono.md]

## Apple — antes de enviar (Entrega 4)

- [ ] CHK024 (dono) Conta de **organização** no Apple Developer Program, com D-U-N-S; contratos aceitos [pesquisar_apple A18, A35 a A37]
- [ ] CHK025 (dono) Mac confirmado para o Xcode 27 (chip da Apple); se não, plano B escrito (nuvem ou Capacitor 8 até abril de 2027) [conferir_apple; research D2]
- [ ] CHK026 4.2 — a casca abre sem rede; escolha, biometria, aviso com toque, sem conexão, câmera e compartilhar funcionam no iPhone (roteiro B, passos 1 a 34)
- [ ] CHK027 2.1 — backend sem deploy durante a revisão; tela de erro com "Tentar novamente"; nenhum texto de teste, link morto ou tela vazia nas contas de demonstração
- [ ] CHK028 2.1(a) — duas contas de demonstração permanentes (Sistema e Portal), dados inventados, senha que não vence, informadas no App Store Connect; biometria dispensável para o revisor
- [ ] CHK029 3.2 — enviado como app público e pedido de **não listado** feito pelo formulário da Apple; nunca distribuição privada [conferir_apple]
- [ ] CHK030 Notas da revisão em inglês: quem usa, como se obtém conta, funções nativas, que o chat é atendimento da empresa pela API oficial do WhatsApp, que nada é vendido no app (3.1.3(e))
- [ ] CHK031 5.1.1(v) — "Excluir minha conta" achável em até três toques no Portal; pedido no Sistema; funciona na conta de demonstração do Portal sem destruí-la para a próxima revisão (conta recriável por script)
- [ ] CHK032 5.1.1(i) e 1.5 — política de privacidade e "Fale com a Manto" abrem dentro do app, sem login, e a URL pública está no App Store Connect
- [ ] CHK033 5.1.1 — login, primeiro acesso, recuperar senha e cadastro não abrem o navegador externo
- [ ] CHK034 Rótulos de privacidade preenchidos iguais à política e ao `PrivacyInfo.xcprivacy`: contato, localização precisa (ponto), conteúdo do usuário (fotos, áudio, arquivos), identificadores; sem rastreamento [A25, A26]
- [ ] CHK035 `Info.plist`: textos de câmera, microfone, localização "durante o uso", fotos e Face ID em pt-BR, dizendo para quê; nenhuma permissão que o app não usa; `ITSAppUsesNonExemptEncryption = NO` [A28, A44]
- [ ] CHK036 Nenhum aviso de rastreamento (ATT) e nenhum SDK de anúncio ou de medição no app [A27]
- [ ] CHK037 Aviso só operacional, com permissão pedida depois do login; duas chaves APNs (teste e produção) no Firebase; testado em iPhone físico [A30, A40; conferir_push]
- [ ] CHK038 Categoria "Negócios"; classificação etária respondida com honestidade; não marcado como infantil; nome, subtítulo e descrição falam de equipe e artistas [A22, A24]
- [ ] CHK039 Ícone, capturas e dados de demonstração sem personagem licenciado e sem dado real de cliente ou artista [A5, A23]
- [ ] CHK040 Disponível só no Brasil; declaração de comerciante respondida [A42]
- [ ] CHK041 Só iPhone (sem iPad declarado); o app não trava nem corta quando aberto num iPad em modo compatível [A46]
- [ ] CHK042 App funciona em rede só IPv6 (usa só nome de domínio) [conferir_apple, 2.5.5]
- [ ] CHK043 Se o copiloto de IA (380) estiver ligado em produção no envio: divulgação do envio de dados a IA de terceiros na política e no app [conferir_apple, 5.1.2(i)]

## Google Play — antes de enviar (Entrega 4)

- [ ] CHK044 (dono) Conta de **organização** no Play Console, verificada (D-U-N-S, documento, telefone e e-mail públicos da empresa) [pesquisar_google-play]
- [ ] CHK045 (dono) Domínio verificado no Search Console com a mesma Conta do Google (prova de titularidade exigida pela política de WebView)
- [ ] CHK046 Alvo API 36 ou mais novo; bibliotecas nativas alinhadas a 16 KB (conferidas no pacote); R8 ligado no release
- [ ] CHK047 Chave de envio gerada, guardada pelo dono no gerenciador de senhas; Play App Signing ligado
- [ ] CHK048 Navegação da WebView restrita ao host da Manto; link de fora abre fora (política de abuso de dispositivo e rede)
- [ ] CHK049 Manifesto final mesclado só com: internet, câmera, microfone, localização em primeiro plano, notificações. Sem localização em segundo plano, armazenamento amplo, alarme exato, serviço em primeiro plano, contatos, SMS
- [ ] CHK050 Declaração de localização precisa preenchida (bater o ponto no local de trabalho), se o console pedir
- [ ] CHK051 Segurança dos dados preenchida igual à política: o que coleta, para quê, cifrado em trânsito, como excluir
- [ ] CHK052 Exclusão de conta: caminho dentro do app e **link web** (`/portal/excluir-conta`) informados no console
- [ ] CHK053 Acesso ao app: as duas contas, instruções em inglês para passar pela escolha e dispensar a biometria; o servidor não bloqueia acesso de fora do Brasil
- [ ] CHK054 Público-alvo 18+; "não é para crianças"; classificação de conteúdo respondida (usuários interagem: sim; compartilha localização: sim; compras digitais: não); sem anúncios
- [ ] CHK067 Conteúdo gerado por usuário: "Denunciar um conteúdo ou uma pessoa" dentro do app (Spec §FR-056); termos aceitos no primeiro acesso do artista (já existem); nas notas da revisão da Apple, dizer que o chat é atendimento da empresa a clientes pela API oficial do WhatsApp, sem conversa entre usuários do app [pesquisar_google-play A29; pesquisar_apple A14]
- [ ] CHK055 Ficha da loja: nome, descrições, ícone, gráfico de recursos, 4 a 8 capturas com dados inventados e sem personagem licenciado, destacando o que é nativo (dono aprova)
- [ ] CHK056 Teste interno com a equipe feito antes da produção; relatório de pré-lançamento lido; nenhum APK distribuído por fora (verificação de desenvolvedor no Brasil desde 30/09/2026)
- [ ] CHK057 Aviso: permissão pedida depois do login com explicação; canal "avisos" criado; ícone de notificação próprio

## Brasil

- [ ] CHK058 (dono) Política de privacidade cobre o app: quem trata, o que coleta (localização no ponto, câmera e arquivos, áudio, documentos e cachê do artista, identificador de aviso), para quê, por quanto tempo, com quem divide, **transferência internacional**, direitos do titular e como exercer [pesquisar_brasil; conferir_brasil]
- [ ] CHK059 (dono) Encarregado de dados indicado por ato formal, com nome e contato publicados na política
- [ ] CHK060 (dono) Decisão sobre artista menor de idade registrada, com o documento curto do ECA Digital (por que o app não é de acesso provável por crianças) guardado [conferir_brasil]
- [ ] CHK061 Pedido de exclusão respondido dentro do prazo publicado; o Superadmin vê os pedidos e o prazo de cada um [Spec §FR-040]
- [ ] CHK062 Bater o ponto pelo app não muda a situação de hoje perante a Portaria 671 (o ponto já é feito pelo navegador); a pendência está no `docs/05` e avisada ao dono [pendencias-do-dono.md]

## Dívidas com data (não travam o primeiro envio)

- [ ] CHK063 Google, abril de 2027: continuar logado ao trocar de celular (Restore Credentials) registrado no `docs/05` com a data
- [ ] CHK064 Apple, abril de 2027: SDK do iOS 27 obrigatório e capturas do iPhone dobrável registrados no `docs/05`
- [ ] CHK065 Google, fevereiro de 2027: limites de memória e 16 KB acompanhados no painel depois de publicar
- [ ] CHK066 Subida anual do alvo de API do Android e da versão maior do Capacitor registrada como rotina no `DEVELOPMENT.md`
