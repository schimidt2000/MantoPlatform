# pesquisar_apple

## Resumo

APPLE APP STORE — veredito: o app é publicável, mas do jeito descrito (WebView carregando o site de produção com casca nativa fina, login obrigatório, público restrito a funcionários + artistas aprovados) ele bate de frente com três pontos que reprovam: (1) diretriz 4.2, site embrulhado; (2) o enquadramento 'Guideline 3.2 – Business' que a App Review aplica a app de empresa específica enviado como público; (3) 2.1, revisor sem conseguir entrar. As diretrizes vigentes são as atualizadas em 16/10/2026.

DECISÕES QUE RECOMENDO (com base nas fontes):
- Distribuição: 'Unlisted App Distribution' (app não listado, só por link). É a única modalidade cuja página oficial cita exatamente este público (funcionários em aparelho próprio, parceiros, afiliados, meio período). 'Custom App' via Apple Business só entrega para organizações cadastradas e por MDM/códigos — não serve para centenas de freelancers externos. Público puro tem risco alto de reprovação 3.2. Atenção: depois de aprovado, o método não muda mais (só público -> não listado).
- Conta: Apple Developer Program como ORGANIZAÇÃO (a 5.1.1(ix) pede pessoa jurídica para app que exige dado sensível). Exige D-U-N-S (grátis), site em domínio próprio, e-mail no domínio e quem inscreve com poder de assinar pela empresa. US$ 99/ano.
- Build: precisa de Mac. Hoje vale Xcode 26+ (desde 28/04/2026); a partir de abril/2027 só SDK do iOS 27 (Xcode 27, que exige macOS Tahoe 26.6+). Já nascer no Xcode 27 evita retrabalho; o Mac tem de estar na lista de compatíveis com o macOS Tahoe.

MOTIVOS DE REPROVAÇÃO MAIS PROVÁVEIS PARA ESTE APP (do mais ao menos provável) e como evitar:
1. 4.2 site embrulhado (A2) — casca nativa com valor real: tela nativa de escolha, biometria, push, câmera/microfone/arquivos nativos, navegação com cara de app (barra inferior, sem zoom, sem rolagem lateral, sem barra de navegador), tela nativa de erro/sem conexão; explicar isso nas notas da revisão.
2. 3.2 app de empresa específica como público (A10–A13) — pedir distribuição não listada e avisar nas Notas da Revisão.
3. 2.1 revisor não entra / backend fora / trava no iPad (A3, A4, A40) — duas contas de demonstração (Sistema e Portal) com dados fictícios, sem código por e-mail, backend no ar, testar no iPad.
4. 5.1.1(v) sem exclusão de conta dentro do app (A17) — o Portal tem cadastro, logo precisa de 'Excluir minha conta' dentro do app.
5. 5.1.1(i)/(ii) política de privacidade ausente ou textos de permissão vagos (A16, A28).
6. 5.1.2(i)/5.1.1(iv) obrigar localização ou notificação para usar o app (A19, A20).
7. 2.3 capturas só de login/splash, dados de gente real, menção a Android, termos 'para crianças' (A5, A22).
8. 5.2.1 personagem licenciado em captura/metadado/dados da conta demo (A23).
9. 1.2 chat sem denúncia/bloqueio (A14) — risco menor; prevenir com explicação e bloqueio de contato.
10. 2.5.19 recurso oculto ou mudança grande vinda do servidor depois da aprovação (A7).
Bloqueios de upload (antes da revisão humana): SDK/Xcode antigo (A31), manifesto de privacidade/required reason APIs (A26), texto de permissão faltando (A28).

Achado no repositório (leitura): o Pixel da Meta existe só na loja do site público (frontend/apps/public/src/lib/pixel.ts); as SPAs internal e portal não rastreiam — então não precisa do aviso de rastreamento (ATT), desde que a WebView do app nunca navegue para o site público.

## Afirmações (46)

### A1 [informativo]
- As App Store Review Guidelines vigentes foram atualizadas em 16/10/2026. Mudanças dessa revisão que tocam este app: 1.2 (esclareceu quais apps/conteúdos entram em conteúdo gerado por usuário), nova 2.3.14 (materiais criativos da página), nova 2.5.19 (proíbe recurso oculto, dormente ou não documentado e app que muda depois da aprovação).
- FONTE: https://developer.apple.com/news/?id=92th7e5i (16/10/2026 (rodapé das diretrizes: Last Updated October 16, 2026))
- FAZER: Usar sempre o texto em inglês de developer.apple.com/app-store/review/guidelines (traduções saem até um mês depois).

### A2 [bloqueia]
- Diretriz 4.2 (funcionalidade mínima): o app precisa ter recursos, conteúdo e interface que o elevem acima de um site reempacotado; se não for útil, único ou com cara de app, não entra. A página oficial da App Review lista 'site embrulhado em app / web clipping' entre os motivos mais comuns de reprovação (4.2). 4.2.2 veta app que seja basicamente coleção de links; 4.2.3 exige funcionar sozinho. Não existe lista oficial do que basta — o critério é do revisor.
- FONTE: https://developer.apple.com/app-store/review/guidelines/#minimum-functionality (Diretrizes de 16/10/2026; página developer.apple.com/distribute/app-review/ (2026))
- FAZER: Desenvolvedor: a casca nativa tem de entregar valor que o Safari não entrega e a parte web tem de parecer app. Mínimo: tela nativa Sistema/Portal, desbloqueio por Face ID/Touch ID, push nativo com toque que abre a tela certa, câmera/microfone/arquivos pelos seletores nativos, tela nativa de sem-conexão e de erro (nunca página branca nem erro de navegador), sem barra de endereço, sem zoom de pinça, sem rolagem lateral, áreas seguras (notch) respeitadas, barra inferior de navegação, links externos abrindo fora. Nas Notas da Revisão, listar esses recursos nativos e explicar que é ferramenta de trabalho da equipe e dos artistas.

### A3 [bloqueia]
- Diretriz 2.1(a) (completude): a versão enviada tem de ser final, testada em aparelho, sem texto provisório nem URL quebrada; se há login, é obrigatório informar conta de demonstração e deixar o backend ligado durante a revisão. Binário que trava ou tem defeito técnico óbvio é reprovado.
- FONTE: https://developer.apple.com/app-store/review/guidelines/#app-completeness (Diretrizes de 16/10/2026)
- FAZER: Não publicar backend (deploy que derruba ~1 min) enquanto o app estiver 'Em revisão'; como as telas vêm do servidor, uma queda durante a revisão vira reprovação 2.1. Tela nativa de erro com 'Tentar de novo'.

### A4 [bloqueia]
- Para uma revisão completa a Apple pede: usuário e senha que funcionem na hora do envio (credencial que expira = reprovação); se há mais de um tipo de conta, credenciais de cada tipo no campo Notas; se o login pede código além da senha, informar o código antes (senão a Apple precisa ligar, 3 a 5 dias úteis). App com dado sensível pode oferecer modo/dados de demonstração. Nas notas: conceito e modelo de negócio, público-alvo, aparelhos testados e serviços externos usados (ex.: provedor de push, pagamentos).
- FONTE: https://developer.apple.com/help/app-review/before-submitting-for-review/complete-review (Ajuda da App Review, 2026)
- FAZER: Criar DUAS contas de demonstração permanentes: uma do Sistema (papel com acesso às telas principais, mas enxergando só dados fictícios — o revisor não pode ver cliente, CPF nem cachê reais) e uma do Portal (artista fictício já aprovado, com convite e cachê de exemplo). Sem verificação por e-mail/SMS nessas contas. O revisor não pode depender de 'cadastro + aprovação da empresa'.

### A5 [exige_acao]
- Diretriz 2.3 (metadados): 2.3.3 capturas de tela mostram o app em uso, não só login, splash ou arte; 2.3.9 as capturas devem usar dados fictícios (não de pessoa real) e você responde pelos direitos de tudo que aparece; 2.3.8 ícone/capturas adequados a 4+ e termos como 'For Kids/For Children' são reservados à categoria Kids; 2.3.7 nome com até 30 caracteres, sem preço nem termos irrelevantes; 2.3.10 não citar outras plataformas (ex.: Android) no app nem nos metadados; 2.3.1 novidades descritas com especificidade nas Notas da Revisão.
- FONTE: https://developer.apple.com/app-store/review/guidelines/#accurate-metadata (Diretrizes de 16/10/2026)
- FAZER: Capturas tiradas das contas de demonstração (agenda, convite, cachê, conversa do CRM com dados inventados). Nada de 'disponível também para Android' dentro do app iOS.

### A6 [exige_acao]
- Tamanhos de captura: a página de especificações lista como obrigatório ao menos 1 captura de iPhone (conjunto 'Dynamic Island, tela média', 1179x2556 ou 1206x2622; o conjunto 'Face ID grande' 1284x2778/1242x2688 é exigido se não houver o de tela grande) e, se o app roda em iPad, ao menos 1 de iPad 13 polegadas (2064x2752 ou 2048x2732). De 1 a 10 capturas por tamanho, JPG ou PNG sem transparência.
- FONTE: https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications/ (Ajuda do App Store Connect, consultada em 12/12/2026)
- FAZER: Conferir o tamanho exigido na própria tela de upload do App Store Connect (a página foi lida por resumo automático). Decidir cedo se o app declara suporte a iPad.

### A7 [exige_acao]
- Diretriz 2.5.2 + contrato do programa (seção 3.3.1(B)): o app não pode baixar/instalar código executável que mude seus recursos; código INTERPRETADO (HTML/JavaScript carregado na WebView) é permitido desde que não mude o propósito principal anunciado do app, não burle assinatura/sandbox e não crie loja de outros apps. A nova 2.5.19 (16/10/2026) proíbe recurso oculto/dormente/não documentado e diz que app que se apresenta de um jeito na revisão e ganha funções depois da aprovação pode ser removido, junto com a conta.
- FONTE: https://developer.apple.com/support/terms/apple-developer-program-license-agreement/#b331 (Contrato vigente (atualização anunciada em 13/10/2026); nota da Apple sobre 2.5.19 em https://developer.apple.com/news/?id=vvzx6cul (16/10/2026))
- FAZER: Carregar o site próprio na WebView é permitido. Regra de casa: função nova que sai pelo servidor tem de caber no propósito declarado (ERP da equipe + portal do artista). Mudança grande (módulo novo, qualquer venda de conteúdo digital, chat entre usuários) = enviar versão nova com Notas da Revisão descrevendo. Declarar nas notas, desde o primeiro envio, que a interface é conteúdo web servido pelo próprio servidor e que papéis diferentes veem menus diferentes (não é recurso oculto).

### A8 [informativo]
- Diretriz 4.7 não é o caminho deste app: ela trata de software de terceiros/extra oferecido dentro de um app (mini apps e mini jogos em HTML5/JavaScript, jogos por streaming, chatbots, plug-ins, emuladores) e impõe regras próprias (4.7.1 a 4.7.5: filtro, denúncia, índice com links universais, restrição etária). O conteúdo web do próprio app continua julgado pela 4.2.
- FONTE: https://developer.apple.com/app-store/review/guidelines/#mini-apps-mini-games-streaming-games-chatbots-plug-ins-and-game-emulators (Diretrizes de 16/10/2026)
- FAZER: Não apresentar Sistema e Portal como 'mini apps'; apresentar como um app com dois perfis de acesso.

### A9 [informativo]
- Pagamentos: 3.1.1 exige compra dentro do app (IAP) só para destravar recurso/conteúdo digital. 3.1.3(e): bem ou serviço físico consumido fora do app DEVE ser cobrado por meio que não seja IAP (cartão, Apple Pay etc.). Festa/evento presencial é serviço físico; a equipe gerar link de cartão/PIX para o cliente pagar está dentro da regra. 3.1.5 trata só de criptomoeda (não se aplica; PIX não é cripto). 3.2.1(viii) reserva a instituição financeira apps de investimento/gestão de dinheiro para o público — o módulo Financeiro é contabilidade interna, não serviço financeiro.
- FONTE: https://developer.apple.com/app-store/review/guidelines/#other-purchase-methods (Diretrizes de 16/10/2026)
- FAZER: Nas Notas da Revisão: 'O app não vende nada ao usuário. Os links de pagamento são gerados pela equipe para clientes pagarem eventos presenciais (serviço físico fora do app, 3.1.3(e))'. Categoria 'Negócios', nunca 'Finanças'. Nunca oferecer conteúdo digital pago (curso, material) por link dentro do app sem rever a seção 3.1.

### A10 [bloqueia]
- A App Review reprova sob o rótulo 'Guideline 3.2 – Business' o app feito para uma empresa específica (funcionários, parceiros, clientes) enviado como distribuição pública; a mensagem padrão diz que o app é 'intended to be used by a specific business or organization' e manda escolher outra forma de distribuição. O texto público da 3.2 não traz essa frase — a evidência são mensagens de reprovação coladas por desenvolvedores no fórum oficial (jan/2025, abr/2026, jul/2026).
- FONTE: https://developer.apple.com/forums/thread/773204 (Fórum Apple Developer, jan/2025 (casos iguais em abr/2026: thread/823664 e jul/2026: thread/836651))
- FAZER: Não enviar como app público comum. Seguir A11 (não listado). Se a Apple perguntar, responder objetivamente: quem usa (cerca de 20 funcionários + centenas de artistas freelancers aprovados), como se obtém conta (cadastro público do artista + aprovação; funcionário criado pela empresa), que não há conteúdo pago.

### A11 [exige_acao]
- Distribuição não listada (Unlisted App Distribution): o app fica na App Store mas só abre por link direto — não aparece em busca, categorias nem rankings. A Apple cita como público adequado ferramentas de parceiros, recursos de funcionários, e audiências limitadas como funcionários de meio período, franqueados, parceiros e afiliados, inclusive em aparelho pessoal não gerenciado. Como pedir: enviar o app à revisão com distribuição 'Pública', escrever nas Notas da Revisão que é para distribuição não listada e preencher o formulário de pedido. Pedido é negado se o app não foi enviado à revisão ou é beta. Aprovado, vale para todas as versões futuras. Quem tem o link baixa — a Apple recomenda trava de acesso no app (o login já cumpre).
- FONTE: https://developer.apple.com/support/unlisted-app-distribution/ (Página de suporte Apple Developer, 2026)
- FAZER: É a modalidade que cabe para funcionários + freelancers externos. O titular da conta envia o formulário em https://developer.apple.com/contact/request/unlisted-app/ (exige login) logo após o primeiro envio à revisão. Há relato em fórum (abr/2026) de pedido sem resposta enquanto a revisão seguia reprovando por 3.2 — se acontecer, responder na própria reprovação citando o pedido e marcar a conversa de 30 min com a App Review.

### A12 [informativo]
- Custom Apps (distribuição 'Privada'): o app só aparece para organizações que você indica pelo Organization ID no Apple Business (novo nome do Apple Business Manager) ou Apple School Manager; elas distribuem por MDM ou códigos de resgate. Passa pela mesma revisão. Para receber, a organização precisa estar cadastrada e verificada no Apple Business (dois métodos de verificação, até 5 dias úteis; sem verificar em 60 dias a organização é apagada). Código de resgate só vale para usuários do mesmo país da organização.
- FONTE: https://developer.apple.com/custom-apps/ (Página Apple Developer 2026; cadastro: https://support.apple.com/guide/business/sign-up-and-verify-your-organization-axm402206497/web)
- FAZER: Não usar para este app: exigiria cadastrar a empresa no Apple Business e entregar código de resgate a cada um de centenas de artistas externos. Fica como plano B só para a parte dos funcionários.

### A13 [exige_acao]
- Depois que o app é aprovado, o método de distribuição não pode mais ser mudado; a única exceção documentada é passar de público para não listado. Trocar entre privado e público exige criar outro registro de app e reenviar.
- FONTE: https://developer.apple.com/help/app-store-connect/manage-your-apps-availability/set-distribution-methods/ (Ajuda do App Store Connect, 2026)
- FAZER: Decidir ANTES do primeiro envio. Se no futuro quiser o Portal visível na busca da App Store (captar artista), o caminho provável é um segundo app público só do Portal — a volta de não listado para público não está documentada.

### A14 [exige_acao]
- Diretriz 1.2 (conteúdo gerado por usuário): apps em que usuários criam, enviam ou compartilham conteúdo (rede social, plataforma de UGC, criação por IA) precisam de filtro de material ofensivo, mecanismo de denúncia com resposta rápida, bloqueio de usuário abusivo e contato publicado. Foi esclarecida em 16/10/2026. Não há declaração oficial sobre chat de atendimento empresa-cliente (CRM via WhatsApp Business): não é conteúdo compartilhado entre usuários do app, mas revisores às vezes aplicam 1.2 a qualquer chat.
- FONTE: https://developer.apple.com/app-store/review/guidelines/#user-generated-content (Diretrizes de 16/10/2026)
- FAZER: Prevenção barata: (1) nas Notas da Revisão, explicar que o chat é atendimento da empresa a clientes pela API oficial do WhatsApp, operado só por funcionários, sem chat entre usuários do app nem conteúdo público; (2) ter no CRM a ação de bloquear contato/marcar como abusivo; (3) e-mail de contato visível no app e na página da loja. Não criar chat artista-artista nem mural sem implementar denúncia e bloqueio.

### A15 [informativo]
- Diretriz 4.8 (login): só exige oferecer um login alternativo com privacidade (na prática, Sign in with Apple) quem usa login social/de terceiros. App que usa exclusivamente o sistema de conta próprio da empresa está dispensado.
- FONTE: https://developer.apple.com/app-store/review/guidelines/#login-services (Diretrizes de 16/10/2026)
- FAZER: Manter e-mail e senha próprios. Se um dia entrar 'Entrar com Google', passa a ser obrigatório oferecer também Sign in with Apple.

### A16 [bloqueia]
- Diretriz 5.1.1(i): todo app precisa de link para a política de privacidade no campo do App Store Connect E dentro do app, de fácil acesso. A política tem de dizer quais dados coleta, como e para quê; que terceiros com acesso dão proteção equivalente; prazos de guarda/exclusão e como revogar consentimento e pedir exclusão. URL de suporte também é obrigatória; link quebrado é motivo comum de reprovação.
- FONTE: https://developer.apple.com/app-store/review/guidelines/#data-collection-and-storage (Diretrizes de 16/10/2026)
- FAZER: Publicar no site da empresa uma política que cubra o app (localização na batida de ponto, câmera/arquivos, áudio, documentos do artista, dados de cachê, notificações) e uma página de suporte com contato. Link 'Privacidade' na tela nativa inicial (antes do login) e no menu de conta.

### A17 [bloqueia]
- Diretriz 5.1.1(v): se o app não tem recursos relevantes baseados em conta, tem de funcionar sem login (aqui tem, então login obrigatório é aceito). Se o app permite CRIAR conta, é obrigatório permitir INICIAR a exclusão da conta dentro do app: opção fácil de achar, apagar o registro e os dados pessoais (só desativar não basta), sem obrigar a ligar, mandar e-mail ou falar com suporte (exceção só para setores altamente regulados); pode terminar numa página web desde que o link vá direto a ela; avisar prazo e o que a lei obriga a guardar. Vale mesmo quando o cadastro abre no navegador.
- FONTE: https://developer.apple.com/support/offering-account-deletion-in-your-app/ (Página de suporte Apple, 2026 (regra em vigor desde 30/06/2022))
- FAZER: Portal do Artista: criar 'Excluir minha conta' no menu de conta (confirmação + senha), que apaga/anonimiza o cadastro e informa o que fica guardado por obrigação fiscal (pagamentos de cachê, notas) e por quanto tempo. Sistema (funcionário, conta criada pela empresa): a página da Apple não trata desse caso; oferecer ao menos 'Solicitar exclusão da minha conta' dentro do app evita discussão com o revisor.

### A18 [exige_acao]
- Diretriz 5.1.1(ix): app que presta serviço em área regulada ou que exige informação sensível do usuário deve ser enviado por pessoa jurídica que presta o serviço, não por desenvolvedor individual. O nome da pessoa jurídica aparece como vendedor na App Store.
- FONTE: https://developer.apple.com/app-store/review/guidelines/#data-collection-and-storage (Diretrizes de 16/10/2026)
- FAZER: Inscrever a EMPRESA (CNPJ) no programa, não o CPF do dono. Envio pela entidade errada também aparece na lista da Apple de problemas comuns.

### A19 [exige_acao]
- Diretrizes 5.1.2(i) e 5.1.1(iv): o app não pode exigir que o usuário ligue recursos do sistema (notificações, localização, rastreamento) para acessar funções ou usar o app, nem forçar/induzir consentimento; onde der, oferecer alternativa a quem nega (o exemplo oficial é digitar endereço quando a localização é negada). 5.1.1(iii): pedir só o dado necessário e preferir o seletor do sistema a acesso total a Fotos.
- FONTE: https://developer.apple.com/app-store/review/guidelines/#data-use-and-sharing (Diretrizes de 16/10/2026)
- FAZER: Pedir cada permissão só no momento do uso (localização ao bater ponto, microfone ao gravar áudio, câmera ao anexar) e nunca na abertura. Quem negar localização continua usando o resto do app; na batida de ponto, oferecer registrar com justificativa (o sistema já tem motivo de batida fora do padrão). Notificação negada não pode travar nada.

### A20 [exige_acao]
- Diretriz 5.1.5 (localização): usar só quando diretamente relevante ao recurso, avisar e obter consentimento antes de coletar/transmitir, e explicar a finalidade dentro do app. 2.5.4: serviços em segundo plano só para a finalidade prevista.
- FONTE: https://developer.apple.com/app-store/review/guidelines/#location-services (Diretrizes de 16/10/2026)
- FAZER: Declarar apenas NSLocationWhenInUseUsageDescription (nunca 'Always' nem localização em segundo plano) e ler a posição só no toque de bater ponto. Antes do aviso do sistema, uma linha explicando 'usamos sua localização só no momento da batida'.

### A21 [informativo]
- Diretriz 5.1.3 (saúde): dado de saúde/fitness/médico não pode ser usado nem repassado para publicidade, marketing ou mineração de dados, e o app deve informar qual dado de saúde coleta. Só se aplica se o app coletar esse tipo de dado.
- FONTE: https://developer.apple.com/app-store/review/guidelines/#health-and-health-research (Diretrizes de 16/10/2026)
- FAZER: Se o ponto/RH receber atestado médico ou o cadastro do artista pedir dado de saúde, marcar 'Saúde' nos rótulos de privacidade e citar na política. Se não coleta, nada a fazer.

### A22 [exige_acao]
- Crianças (1.3, 5.1.4, 2.3.8): a categoria Kids é para apps desenhados para crianças e traz regras próprias; app fora dela não pode ter, em nome, subtítulo, ícone, capturas ou descrição, termo que sugira que o público principal é criança. 5.1.4 pede política de privacidade e conformidade legal se o app coleta dado pessoal de menor.
- FONTE: https://developer.apple.com/app-store/review/guidelines/#kids (Diretrizes de 16/10/2026)
- FAZER: Categoria primária 'Negócios' (secundária 'Produtividade'); NÃO marcar Kids. Descrição falando de equipe e artistas, não de crianças; evitar 'infantil/para crianças' no nome e subtítulo. Capturas sem foto de criança. O app não cadastra menores (artistas adultos) — dizer isso nas notas e na política.

### A23 [exige_acao]
- Diretriz 5.2.1 (propriedade intelectual): não usar marca ou obra protegida de terceiros no app nem nos metadados sem permissão; 5.2.2: se o app exibe conteúdo de serviço de terceiros, é preciso estar autorizado pelos termos do serviço e provar se a Apple pedir.
- FONTE: https://developer.apple.com/app-store/review/guidelines/#intellectual-property (Diretrizes de 16/10/2026)
- FAZER: Ícone, capturas, descrição e os DADOS das contas de demonstração sem personagem licenciado (só catálogo autoral). Para o CRM: guardar à mão o comprovante de que a empresa usa a API oficial do WhatsApp Business (conta WABA) caso peçam; não usar logotipo do WhatsApp no ícone/capturas.

### A24 [exige_acao]
- Classificação etária: sistema novo com faixas 4+, 9+, 13+, 16+ e 18+ (respostas obrigatórias desde 31/01/2026), questionário com Controles no app, Capacidades (acesso irrestrito à web, conteúdo gerado por usuário, rede social, mensagens e chat, localização compartilhada, publicidade), temas adultos, saúde, violência etc. O Brasil tem pictogramas próprios (AL, A6, A10, A12, A14, A16, A18); 'Mensagens e chat' aparece na faixa A12 no Brasil. Desde 16/11/2026 há dois descritores novos — 'Localização compartilhada' (compartilhar localização real com outra pessoa ou grupo) e 'Namoro e relacionamentos' — com prazo até 12/01/2027; no Brasil, Localização compartilhada exige A16. Dá para escolher faixa mais alta que a calculada. Desde 24/02/2026 a App Store bloqueia no Brasil o download de app 18+ até confirmar que o usuário é adulto.
- FONTE: https://developer.apple.com/news/?id=yxkh08us (02/11/2026 (descritores novos); 24/02/2026 (https://developer.apple.com/news/?id=f5zj08ey); 24/07/2025 (sistema novo); tabela: https://developer.apple.com/help/app-store-connect/reference/app-information/age-ratings-values-and-definitions/)
- FAZER: Responder com honestidade (2.3.6): Mensagens e chat = sim (CRM); Conteúdo gerado por usuário = não (nada é distribuído amplamente); Publicidade = não; Acesso irrestrito à web = não (a WebView só abre o domínio da empresa). Localização compartilhada: a batida de ponto envia a localização ao empregador — pela definição literal tende a 'sim' (A16 no Brasil); confirmar na hora de responder. Resultado provável no Brasil: A12 ou A16, o que não atrapalha (usuários são adultos). Não marcar 18+ à toa: no Brasil isso adiciona verificação de idade no download.

### A25 [bloqueia]
- Rótulos de privacidade (App Privacy): obrigatório declarar no App Store Connect todo dado que você ou parceiros coletam (coletar = transmitir para fora do aparelho e guardar além do necessário para atender a requisição), inclusive o coletado por tráfego web dentro do app — só navegação livre na web aberta fica de fora. Dado ligado à identidade conta como 'vinculado ao usuário'. Dados de pagamento tratados só por um processador fora do app não entram.
- FONTE: https://developer.apple.com/app-store/app-privacy-details/ (Página Apple Developer 2026 (exigência desde 08/12/2020))
- FAZER: Declarar, como vinculados ao usuário e para 'Funcionalidade do app', sem rastreamento: Informações de contato (nome, e-mail, telefone), Localização precisa (ponto), Conteúdo do usuário (fotos/vídeos, áudio, suporte ao cliente, outros conteúdos — documentos), Identificadores (ID de usuário; ID do aparelho por causa do token de push), Informações financeiras (outras: cachê/dados bancários do artista), Dados de uso/diagnóstico se houver log. Saúde só se A21 se aplicar. Rótulo errado é reprovação/remoção por 2.3 e 5.1.

### A26 [bloqueia]
- Manifesto de privacidade: o arquivo PrivacyInfo.xcprivacy registra rastreamento (NSPrivacyTracking), domínios de rastreamento, tipos de dado coletado e as 'required reason APIs' usadas. Desde 01/05/2024 o App Store Connect não aceita app que use essas APIs (ex.: UserDefaults, data de arquivo, espaço em disco, tempo de boot) sem motivo aprovado declarado. Há ainda uma lista de SDKs de terceiros que precisam trazer manifesto e assinatura — Capacitor, Cordova, FirebaseCore, FirebaseMessaging, FirebaseInstallations, GoogleUtilities, nanopb e OneSignal estão nela.
- FONTE: https://developer.apple.com/support/third-party-SDK-requirements/ (Página Apple 2026; regra de upload: https://developer.apple.com/documentation/bundleresources/describing-use-of-required-reason-api (01/05/2024))
- FAZER: Desenvolvedor: usar versões atuais do Capacitor e do Firebase (já trazem o manifesto), criar o PrivacyInfo.xcprivacy do próprio app (NSPrivacyTracking=false, tipos de dado iguais aos rótulos de A25, motivo de UserDefaults) e gerar o relatório de privacidade do Xcode antes do envio.

### A27 [exige_acao]
- App Tracking Transparency: o aviso de rastreamento só é exigido de quem rastreia (cruza dado do usuário com dado de outras empresas para publicidade/medição, ou repassa a corretor de dados) ou lê o identificador de publicidade. WebView usada para função do app é tratada como código nativo: rastreamento dentro dela também exige o aviso. Fingerprinting é proibido.
- FONTE: https://developer.apple.com/app-store/user-privacy-and-data-use/ (Página Apple Developer 2026 (ATT obrigatória desde 26/04/2021))
- FAZER: Não rastrear e não mostrar o aviso. Conferido no repositório: o Pixel da Meta só existe na loja do site público (frontend/apps/public/src/lib/pixel.ts); as SPAs internal e portal não têm pixel nem analytics. Regra para o app: a WebView só navega em rotas do Sistema e do Portal; qualquer link para o site público/loja abre no navegador externo. Nunca adicionar pixel/analytics de anúncio nessas duas SPAs.

### A28 [bloqueia]
- Textos de permissão (purpose strings): todo acesso a recurso protegido exige a chave correspondente no Info.plist com frase clara, específica e verdadeira sobre o motivo; sem ela o acesso falha e o app pode travar, e a App Review reprova app que acessa o recurso sem o texto — inclusive quando quem acessa é SDK/plug-in. 5.1.1(ii) exige que o texto descreva o uso de forma clara e completa; texto vago aparece na lista de problemas comuns.
- FONTE: https://developer.apple.com/documentation/uikit/requesting-access-to-protected-resources (Documentação Apple, 2026)
- FAZER: Declarar em pt-BR só o que o app usa: NSCameraUsageDescription ('Para fotografar comprovantes, documentos e anexos de eventos e conversas'); NSMicrophoneUsageDescription ('Para gravar mensagens de áudio no atendimento a clientes'); NSLocationWhenInUseUsageDescription ('Para registrar o local no momento em que você bate o ponto'); NSFaceIDUsageDescription ('Para desbloquear o app sem digitar a senha'); NSPhotoLibraryUsageDescription só se algum plug-in ler a galeria direto — o seletor de fotos do sistema não precisa de permissão. Não declarar permissão que não é usada (plug-in do Capacitor que referencia a API obriga a declarar: instalar só os necessários).

### A29 [exige_acao]
- Diretriz 2.5.13: autenticação por reconhecimento facial deve usar o LocalAuthentication do sistema (Face ID/Touch ID), não tecnologia própria. Diretriz 2.5.14: gravar atividade do usuário (câmera, microfone, tela) exige consentimento explícito e indicação visual/sonora clara de que está gravando.
- FONTE: https://developer.apple.com/app-store/review/guidelines/#software-requirements (Diretrizes de 16/10/2026)
- FAZER: Biometria por plug-in que use LocalAuthentication, sempre com alternativa (senha do aparelho ou login) e sem obrigar. A biometria só destrava a sessão/credencial guardada no Keychain do aparelho — não guardar senha em texto. Gravação de áudio do CRM com botão explícito e indicador visível enquanto grava.

### A30 [exige_acao]
- Diretriz 4.5.4 (push): notificação não pode ser requisito para o app funcionar; não deve levar informação pessoal sensível ou confidencial; não pode ser usada para promoção/marketing sem opt-in explícito na interface do app e sem opção de sair dentro do app. 2.5.16: notificação tem de se relacionar ao conteúdo do app.
- FONTE: https://developer.apple.com/app-store/review/guidelines/#apple-sites-and-services (Diretrizes de 16/10/2026)
- FAZER: Só notificação operacional (convite de trabalho, mudança de evento, nova conversa, lembrete de ponto). Texto enxuto: sem valor de cachê, CPF, dado bancário ou conteúdo sensível de cliente no corpo da notificação. Tela de preferências de notificação no app. Nenhuma campanha por push sem caixa de aceite separada.

### A31 [bloqueia]
- Requisito de SDK: desde 28/04/2026 todo upload ao App Store Connect tem de ser feito com Xcode 26 ou mais novo e SDK do iOS 26; a Apple já anunciou (09/09/2026) que a partir de abril de 2027 apps de iOS/iPadOS terão de ser feitos com o SDK do iOS 27 ou mais novo. Xcode 27.x exige macOS Tahoe 26.6 ou mais novo; Xcode 26.0 a 26.3 rodam no macOS Sequoia 15.6+; Xcode 26.4 a 26.6 exigem macOS Tahoe 26.2+. Desde 09/09/2026 o app também precisa ter iOS 13 ou mais novo como versão mínima.
- FONTE: https://developer.apple.com/xcode/system-requirements/ (Tabela consultada em 12/12/2026; requisitos: https://developer.apple.com/news/upcoming-requirements/ e https://developer.apple.com/news/?id=k1mtkt1k (09/09/2026))
- FAZER: Não dá para gerar o app iOS no Windows: precisa do Mac com Xcode. Montar já no Xcode 27 (macOS Tahoe 26.6+) para não refazer em abril/2027.

### A32 [bloqueia]
- Macs compatíveis com o macOS Tahoe 26 (necessário para Xcode 27): MacBook Air M1 2020 em diante; MacBook Pro 16 pol. 2019, 13 pol. 2020 com quatro portas Thunderbolt 3, e 2020 (M1) em diante; iMac 27 pol. 2020 e 24 pol. M1 2021 em diante; Mac mini M1 2020 em diante; Mac Studio 2022 em diante; Mac Pro 2019 em diante. O macOS 26 é o último com suporte a Mac Intel; o macOS 27 é só Apple silicon.
- FONTE: https://support.apple.com/en-us/122867 (Publicado em 14/09/2026; nota sobre Intel em https://developer.apple.com/news/?id=k1mtkt1k (09/09/2026))
- FAZER: Dono: conferir o modelo/ano do Mac (menu Apple > Sobre este Mac). Se não estiver na lista, não roda Xcode 27: daria para publicar com Xcode 26.0–26.3 só até abril/2027 — depois disso, outro Mac ou Mac na nuvem.

### A33 [exige_acao]
- Nota técnica TN3187: na versão seguinte ao iOS 26, app feito com o SDK mais novo que não adote o ciclo de vida por cenas (UIScene) não abre. Segundo a documentação do Capacitor, a versão 8.5 adotou UIScene e a versão 9 exige Xcode 27 e iOS 16+.
- FONTE: https://developer.apple.com/documentation/technotes/tn3187-migrating-to-the-uikit-scene-based-life-cycle (TN3187 revisada em 16/03/2026; Capacitor: https://capacitorjs.com/docs/ios (docs v9, consultadas em 12/12/2026) e https://capacitorjs.com/docs/updating/8-5)
- FAZER: Desenvolvedor: criar o projeto já em Capacitor 8.5+ (ou 9, se estável) com SceneDelegate; testar abertura por notificação e por link depois disso.

### A34 [exige_acao]
- A documentação do Capacitor diz que a opção server.url (carregar URL externa na WebView) é pensada para live-reload e não para produção, e o mesmo aviso vale para server.allowNavigation. Não é regra da Apple, mas pesa na 4.2: casca que só aponta para um site é o caso típico de reprovação.
- FONTE: https://capacitorjs.com/docs/config (Docs do Capacitor v9, consultadas em 12/12/2026)
- FAZER: Decisão de arquitetura para o plano: a casca local (tela de escolha, biometria, erro/sem conexão) deve ser empacotada no app e só então navegar para as rotas do servidor num conjunto fechado de endereços — em vez de simplesmente setar server.url para o site.

### A35 [bloqueia]
- Inscrição como organização no Apple Developer Program exige: Apple Account com autenticação de dois fatores e nome civil verdadeiro (apelido ou nome de empresa atrasa); pessoa jurídica capaz de contratar (não aceita nome fantasia, DBA nem filial) — a razão social vira o 'vendedor' na loja; número D-U-N-S da pessoa jurídica; quem inscreve com autoridade legal para vincular a empresa (dono/fundador, diretor, ou funcionário autorizado — nesse caso indica-se uma referência); e-mail de trabalho no domínio da organização; site público e funcional em domínio da organização (rede social ou site com conteúdo mínimo não vale). A Apple pode pedir documento da empresa autenticado em cartório.
- FONTE: https://developer.apple.com/programs/enroll/ (Página Apple Developer 2026; detalhes em https://developer.apple.com/help/account/membership/program-enrollment/)
- FAZER: Dono (titular da conta): inscrever-se pessoalmente, com e-mail @dominio-da-empresa, nome igual ao documento, razão social exatamente como no CNPJ e site institucional no ar. Separar contrato social/cartão CNPJ para eventual pedido.

### A36 [exige_acao]
- D-U-N-S: número de nove dígitos da Dun & Bradstreet usado pela Apple para conferir identidade e situação jurídica da empresa. É gratuito pelo formulário da Apple; pede razão social, endereço da sede, endereço de correspondência e contato de trabalho; a D&B pode ligar/escrever pedindo dados. Prazo: até 5 dias úteis para receber (acionar a D&B se passar de duas semanas) e mais até 2 dias úteis para a Apple enxergar o número.
- FONTE: https://developer.apple.com/support/D-U-N-S/ (Página de suporte Apple Developer, 2026)
- FAZER: É o primeiro passo e o que mais atrasa: consultar/pedir hoje em https://developer.apple.com/enroll/duns-lookup/. Usar exatamente a razão social e o endereço do CNPJ; atender o contato da D&B.

### A37 [exige_acao]
- Preço: a anuidade do Apple Developer Program é de US$ 99, cobrada em moeda local onde disponível; o valor em reais aparece na tela de inscrição e pode haver imposto. Pelo app Apple Developer a assinatura é anual com renovação automática, paga com o meio de pagamento do Apple Account (cartão corporativo pode ser adicionado). Há isenção só para ONG, instituição de ensino e governo.
- FONTE: https://developer.apple.com/br/support/enrollment/ (Ajuda da conta (pt-BR), 2026)
- FAZER: Reservar o equivalente a US$ 99/ano e um cartão de crédito internacional da empresa. O valor exato em R$ não está publicado em página oficial — ver na tela de pagamento.

### A38 [informativo]
- A inscrição pode ser feita pela web ou pelo app Apple Developer (iPhone/iPad com Face ID, Touch ID ou senha, ou Mac com Apple silicon/chip T2), usando o mesmo aparelho do começo ao fim; pelo app, a identidade é conferida fotografando documento oficial com foto. Para organização, a compra só é liberada depois que o suporte da Apple verifica os dados e envia e-mail com os próximos passos. A Apple não publica prazo para essa verificação.
- FONTE: https://developer.apple.com/support/app-account/ (Página de suporte Apple Developer, 2026)
- FAZER: Fazer pelo iPhone do dono com o app Apple Developer costuma ser o caminho mais direto (documento + rosto). Acompanhar o e-mail e o telefone informados.

### A39 [exige_acao]
- Papéis: só o Titular da Conta (Account Holder) aceita contratos — inclusive cada atualização do contrato do programa, sob pena de a equipe perder acesso a certificados e ao App Store Connect —, renova a anuidade e adiciona os primeiros Admins. Criar chave privada (como a do APNs) exige Titular ou Admin.
- FONTE: https://developer.apple.com/help/account/access/roles/ (Ajuda da conta Apple Developer, 2026)
- FAZER: Dono = Titular. Convidar o Apple Account usado no Mac de desenvolvimento como Admin com acesso a 'Certificados, Identificadores e Perfis'. Aceitar os contratos pendentes em Negócios > Contratos sempre que a Apple avisar.

### A40 [exige_acao]
- Chave do APNs (.p8): criada em Certificates, Identifiers & Profiles > Keys por Titular ou Admin, marcando 'Apple Push Notification service' e escolhendo ambiente e tipo (escopo de equipe ou por tópico). O arquivo .p8 só pode ser baixado UMA vez. Para push via Firebase Cloud Messaging, a chave é enviada no console do Firebase (Configurações do projeto > Cloud Messaging) junto com o ID da chave.
- FONTE: https://developer.apple.com/help/account/keys/create-a-private-key/ (Ajuda da conta Apple Developer, 2026; Firebase: https://firebase.google.com/docs/cloud-messaging/ios/get-started)
- FAZER: Depois da inscrição aprovada: gerar a chave, guardar o .p8 em cofre de senhas (não mandar por WhatsApp nem pôr no repositório) e anotar Key ID e Team ID. Push só se testa em iPhone físico.

### A41 [informativo]
- TestFlight: testadores internos = até 100 usuários do App Store Connect da própria equipe (recebem build sem revisão); testadores externos = até 10.000 pessoas por e-mail ou link público, com revisão beta obrigatória no primeiro build de cada grupo; cada build vale 90 dias. Pedido de distribuição não listada é negado para app em estado beta.
- FONTE: https://developer.apple.com/help/app-store-connect/test-a-beta-version/testflight-overview/ (Ajuda do App Store Connect, 2026)
- FAZER: Usar TestFlight interno para o dono e 2–3 pessoas da equipe validarem antes do envio; grupo externo pequeno de artistas, se quiser piloto. TestFlight não substitui a publicação (expira em 90 dias).

### A42 [exige_acao]
- Lei de Serviços Digitais da UE (DSA): todo desenvolvedor precisa declarar no App Store Connect se é ou não 'trader', mesmo sem distribuir na UE; a pergunta aparece ao enviar um app novo. Quem se declara trader tem endereço, telefone e e-mail exibidos na página do app nos países da UE. A disponibilidade por país é escolhida em Preços e Disponibilidade > Países ou regiões específicos, e dá para marcar só um país.
- FONTE: https://developer.apple.com/help/app-store-connect/manage-compliance-information/manage-european-union-digital-services-act-trader-requirements/ (Ajuda do App Store Connect, 2026 (obrigatório para apps na UE desde 17/02/2025); disponibilidade: https://developer.apple.com/help/app-store-connect/manage-your-apps-availability/manage-availability-for-your-app-on-the-app-store/)
- FAZER: Marcar disponibilidade só no Brasil e desmarcar a caixa de novos países automáticos. Responder a declaração de trader (Negócios > Contratos > Conformidade > Digital Services Act) — sem distribuir na UE ela não gera exibição pública. Limite prático: artista com Apple Account de outro país não baixa.

### A43 [informativo]
- Brasil em 2026: (a) por acordo com o CADE, a partir do iOS 26.5 a Apple passou a permitir lojas alternativas e pagamento de bens digitais fora do IAP — opcionais; a única obrigação geral foi aceitar o contrato do programa atualizado (até 06/07/2026 para quem já era membro); (b) por causa da lei brasileira de proteção de crianças on-line, a App Store bloqueia download de app 18+ sem confirmação de idade e oferece a API Declared Age Range para o app saber a faixa etária — uso opcional para app que não é 18+.
- FONTE: https://developer.apple.com/news/?id=dhwadr2x (18/06/2026 (CADE) e 24/02/2026 (https://developer.apple.com/news/?id=f5zj08ey))
- FAZER: Nada além de aceitar o contrato vigente na inscrição. Não usar loja alternativa nem pagamento alternativo (o app não vende bem digital).

### A44 [exige_acao]
- Conformidade de exportação (criptografia): a cada versão o App Store Connect pergunta sobre uso de criptografia, a menos que o Info.plist traga a chave ITSAppUsesNonExemptEncryption; usar só a criptografia do sistema (HTTPS) é, em regra, isento — valor NO.
- FONTE: https://developer.apple.com/documentation/security/complying-with-encryption-export-regulations (Documentação Apple, 2026)
- FAZER: Desenvolvedor: ITSAppUsesNonExemptEncryption = NO no Info.plist (o app só usa HTTPS).

### A45 [informativo]
- Prazos e recursos da revisão: a Apple informa que revisa pelo menos 50% dos envios em menos de 24 h e 90% em menos de 48 h. Dá para pedir revisão acelerada em caso crítico, recorrer ao App Review Board (um recurso por reprovação) e marcar conversa de 30 minutos por vídeo com a App Review para tirar dúvida antes ou durante a revisão.
- FONTE: https://developer.apple.com/distribute/app-review/ (Página Apple Developer, 2026)
- FAZER: Marcar a conversa de 30 min ANTES do primeiro envio para validar duas coisas: distribuição não listada para funcionários + freelancers e o que esperam de um app com conteúdo web (4.2). Planejar 1–2 rodadas de reprovação/ajuste no cronograma.

### A46 [exige_acao]
- Diretriz 2.4.1: app de iPhone deve rodar em iPad sempre que possível. Se o app declara suporte a iPad, capturas de iPad 13 pol. são obrigatórias (A6).
- FONTE: https://developer.apple.com/app-store/review/guidelines/#hardware-compatibility (Diretrizes de 16/10/2026)
- FAZER: Decidir: (a) só iPhone — menos capturas, mas o app ainda pode ser aberto em iPad em modo compatibilidade e não pode travar nem ficar cortado; ou (b) universal — exige layout bom e capturas de iPad. Em qualquer caso, testar em iPad antes de enviar.

## Passos do dono

1. Conferir os pré-requisitos da empresa: razão social exatamente como no CNPJ (não nome fantasia), site institucional no ar em domínio próprio, um e-mail seu nesse domínio, e que você é sócio/administrador com poder de assinar.
   - onde: Cartão CNPJ e contrato social; site da empresa
   - custo: Sem custo
   - prazo: No mesmo dia
   - antes: Nenhum
2. Criar (ou ajustar) o Apple Account que será o Titular da conta de desenvolvedor: usar o e-mail do domínio da empresa, seu nome civil completo como no documento, e ligar a autenticação de dois fatores.
   - onde: https://account.apple.com/
   - custo: Sem custo
   - prazo: 10 minutos
   - antes: E-mail no domínio da empresa; um iPhone ou número de telefone para os dois fatores
3. Consultar se a empresa já tem número D-U-N-S e, se não tiver, pedir pelo formulário da Apple (gratuito). Atender a D&B se ela entrar em contato pedindo dados.
   - onde: https://developer.apple.com/enroll/duns-lookup/
   - custo: Gratuito
   - prazo: Até 5 dias úteis para receber o número + até 2 dias úteis para a Apple enxergar (reclamar com a D&B se passar de duas semanas)
   - antes: Apple Account criado; razão social, endereço da sede e contato de trabalho
4. Inscrever a empresa no Apple Developer Program como Organização (pela web ou pelo app Apple Developer no seu iPhone, que confere identidade por foto do documento). Informar razão social, D-U-N-S, endereço, telefone, site e confirmar que tem autoridade para assinar. Aguardar o e-mail da Apple, aceitar o contrato e pagar.
   - onde: https://developer.apple.com/programs/enroll/ (ou app Apple Developer na App Store)
   - custo: US$ 99 por ano, cobrado em moeda local quando disponível (valor em reais aparece na tela de pagamento; pode haver imposto)
   - prazo: A Apple não publica prazo de verificação; contar de alguns dias a algumas semanas. Depois do pagamento, confirmação em até 24 h
   - antes: D-U-N-S já visível para a Apple; site e e-mail de domínio; cartão de crédito internacional da empresa; RG/CNH em mãos
5. Entrar no App Store Connect, aceitar os contratos pendentes e responder a declaração de trader da UE (pedida a todo desenvolvedor ao enviar app novo).
   - onde: https://appstoreconnect.apple.com/ > Negócios > Contratos (e Conformidade > Digital Services Act)
   - custo: Sem custo
   - prazo: 15 minutos
   - antes: Inscrição ativa (você é o Titular)
6. Convidar como Admin o Apple Account que será usado no Mac de desenvolvimento, com acesso a Certificados, Identificadores e Perfis (pode ser o seu próprio, se for você quem abre a sessão no Mac).
   - onde: https://appstoreconnect.apple.com/access/users
   - custo: Sem custo
   - prazo: 5 minutos (o convite chega por e-mail)
   - antes: Passo anterior
7. Preparar o Mac: conferir se o modelo roda macOS Tahoe 26 (lista oficial), atualizar para macOS Tahoe 26.6 ou mais novo, instalar o Xcode 27 e entrar no Xcode com o Apple Account da equipe (Xcode > Settings > Accounts). Depois abrir a sessão de desenvolvimento no Mac e conectar o GitHub do projeto.
   - onde: Lista de Macs: https://support.apple.com/122867 ; Xcode: Mac App Store ou https://developer.apple.com/xcode/
   - custo: Sem custo (Xcode é gratuito); download de vários GB
   - prazo: 1 a 3 horas (atualização do sistema + download)
   - antes: Mac compatível com cerca de 50 GB livres; conta com papel Admin
8. Gerar a chave de notificações (APNs): criar uma chave marcando Apple Push Notification service, baixar o arquivo .p8 (só baixa uma vez), guardar em cofre de senhas e anotar o Key ID e o Team ID para o desenvolvedor configurar no Firebase.
   - onde: https://developer.apple.com/account/resources/authkeys/list
   - custo: Sem custo
   - prazo: 10 minutos
   - antes: Inscrição ativa; papel Titular ou Admin
9. Publicar no site da empresa a política de privacidade cobrindo o app (dados coletados, localização na batida de ponto, câmera/áudio/arquivos, documentos e cachê do artista, guarda e exclusão, contato) e uma página de suporte com e-mail/telefone. Informar as duas URLs ao desenvolvedor.
   - onde: Site da empresa (domínio próprio)
   - custo: Sem custo de taxa; revisão jurídica opcional
   - prazo: 1 a 3 dias
   - antes: Texto validado por você (e pelo jurídico, se houver)
10. Tomar as decisões de publicação que só o dono pode tomar: nome do app (até 30 caracteres), distribuição não listada (só por link), disponibilidade só no Brasil, categoria Negócios, respostas da classificação etária (chat sim; localização compartilhada a confirmar), só iPhone ou também iPad.
   - onde: Conversa com o desenvolvedor; depois em https://appstoreconnect.apple.com/ > app > Informações do app / Preços e disponibilidade
   - custo: Sem custo
   - prazo: Uma reunião
   - antes: Ler os itens A11, A13, A24 e A46
11. Mandar criar duas contas de demonstração permanentes para a Apple (uma do Sistema com dados fictícios, uma do Portal como artista aprovado fictício) e aprovar os dados que o revisor vai enxergar.
   - onde: No próprio sistema (ambiente/escopo de demonstração definido pelo desenvolvedor)
   - custo: Sem custo
   - prazo: Junto com o desenvolvimento
   - antes: Regra de quais dados a conta de demonstração pode ver
12. (Recomendado) Marcar a conversa de 30 minutos com a App Review antes do primeiro envio, para confirmar a distribuição não listada e o que esperam de um app com conteúdo web.
   - onde: https://developer.apple.com/distribute/app-review/ (seção de agendamento)
   - custo: Sem custo
   - prazo: Conforme agenda da Apple
   - antes: Inscrição ativa
13. Instalar o TestFlight no seu iPhone e testar o app antes do envio (escolha Sistema/Portal, Face ID, notificação, anexo por câmera, áudio, batida de ponto com e sem permissão de localização).
   - onde: App TestFlight (App Store do iPhone); convite chega por e-mail do App Store Connect
   - custo: Sem custo
   - prazo: 1 a 2 dias de teste
   - antes: Build enviado pelo desenvolvedor; você cadastrado como usuário interno
14. Logo após o desenvolvedor enviar o app à revisão (com a nota 'distribuição não listada' nas Notas da Revisão), enviar o pedido de distribuição não listada.
   - onde: https://developer.apple.com/contact/request/unlisted-app/
   - custo: Sem custo
   - prazo: A resposta automática fala em análise em cerca de 3 dias úteis; há relato de demora maior
   - antes: App enviado à revisão como Público; versão final (não beta)
15. Acompanhar a revisão e responder a perguntas da Apple; durante a revisão, não publicar backend (o deploy derruba o servidor por cerca de 1 minuto e as telas vêm dele).
   - onde: https://appstoreconnect.apple.com/ > app > Revisão do app (mensagens); e-mail do Titular
   - custo: Sem custo
   - prazo: Em geral 24 a 48 h por rodada; prever 1 a 2 rodadas
   - antes: Contas de demonstração funcionando; backend no ar
16. Aprovado: copiar o link do app não listado e distribuir à equipe e aos artistas (WhatsApp, e-mail de aprovação do cadastro, portal).
   - onde: https://appstoreconnect.apple.com/ > app > Preços e disponibilidade (link do app)
   - custo: Sem custo
   - prazo: Aparece nas lojas em até 24 h após a liberação
   - antes: Aprovação do app e do pedido de não listado
17. Manutenção: renovar a anuidade todo ano, aceitar cada atualização de contrato quando a Apple avisar e responder os novos itens de classificação etária até 12/01/2027.
   - onde: https://developer.apple.com/account e https://appstoreconnect.apple.com/
   - custo: US$ 99 por ano
   - prazo: Anual; contrato novo tem prazo indicado na página da conta
   - antes: Ser o Titular

## Incertezas

- Valor da anuidade em reais: nenhuma página oficial da Apple traz o preço em R$; só 'US$ 99 em moeda local onde disponível, mostrado na inscrição'. Não confirmei o valor nem os meios de pagamento aceitos no Brasil.
- Prazo de verificação da inscrição de organização: a Apple não publica. 'Dias a semanas' é estimativa, não dado oficial.
- Enquadramento 3.2 para app de empresa: a frase da reprovação não está no texto público da diretriz 3.2; a evidência são mensagens coladas por desenvolvedores no fórum oficial (jan/2025, abr/2026, jul/2026), sem resposta de funcionário da Apple. Não há garantia de que o app seria reprovado como público — um app com cadastro público de artista poderia passar — nem de que o pedido de não listado seja aprovado rápido (há relato de pedido parado).
- Não listado -> público: a ajuda oficial diz que o método não muda depois de aprovado, exceto público -> não listado. Não achei frase explícita sobre voltar de não listado para público; tratei como não permitido.
- O formulário do pedido de distribuição não listada exige login; não consegui ver os campos nem o prazo oficial de resposta (os '3 dias úteis' vêm de relato em fórum).
- Diretriz 1.2 e chat de atendimento (CRM via WhatsApp): não existe posição oficial dizendo se vale ou não. Tratei como risco baixo/médio com prevenção.
- Exclusão de conta (5.1.1(v)) para contas criadas pela empresa (funcionários): a página da Apple não trata do caso. Para o Portal (cadastro público) a obrigação é clara.
- Descritor 'Localização compartilhada' (desde 16/11/2026): a definição é compartilhar localização real com outra pessoa ou grupo; se a batida de ponto com geolocalização enviada ao empregador entra aí é interpretação minha. Se entrar, a faixa no Brasil vira A16.
- Apple Business no Brasil: duas páginas oficiais de 14/04/2026 divergem — uma lista o Brasil com 'Apps and books', a outra não lista o Brasil em 'Get Apps'. Não confirmei se Custom Apps/códigos de resgate funcionam para organização brasileira.
- Tipo societário: não sei se a empresa é LTDA/SLU ou MEI/empresário individual. A Apple exige 'pessoa jurídica capaz de contratar' e D-U-N-S da entidade; não confirmei em fonte primária como a Apple trata MEI/EI brasileiro.
- Tamanhos obrigatórios de captura de tela: a página foi lida por resumo automático e a nomenclatura mudou em 2026 (conjuntos por tipo de tela); conferir na tela de upload do App Store Connect.
- Papéis: a matriz de permissões da página de papéis não veio legível; confirmei só o que o texto diz (Titular aceita contratos, renova e adiciona Admins; chave privada exige Titular ou Admin).
- Limiar da 4.2 para app com WebView: não existe lista oficial do que basta; as medidas do item A2 são boas práticas, não garantia.
- Capacitor (8.5 adota UIScene; 9 exige Xcode 27 e iOS 16+; server.url não é para produção): vêm da documentação do Capacitor e de busca, não da Apple; não confirmei se a versão 9 já é estável.
- Abril de 2027: o anúncio de 09/09/2026 diz 'a partir de abril de 2027' sem dia exato, e a página-índice de requisitos futuros ainda não mostrava o item quando consultei.
- Algumas páginas do fórum da Apple devolveram erro 429 (limite de acesso); não li o tópico sobre a lei brasileira (ECA Digital) nem um segundo tópico de reprovação 3.2.
- Não verifiquei regras do Google Play (fora do escopo desta pesquisa).

