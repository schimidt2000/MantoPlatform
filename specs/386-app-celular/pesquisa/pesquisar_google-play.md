# pesquisar_google-play

## Resumo

GOOGLE PLAY — situação em 12/12/2026 (Política do Programa para Desenvolvedores vigente desde 09/12/2026).

Caminho recomendado: conta de desenvolvedor do tipo ORGANIZAÇÃO, em nome do CNPJ. Custa US$ 25 uma única vez, exige número D-U-N-S (gratuito, mas pode levar até 30 dias — é o item de maior prazo, começar hoje), site da empresa verificado no Google Search Console, documentos (extrato do CNPJ + documento com foto do representante) e e-mail/telefone verificados por código. Conta de organização NÃO passa pela exigência de teste fechado com 12 testadores por 14 dias (regra escrita só para contas pessoais criadas após 13/11/2023) nem pela verificação de dispositivo Android. Contas novas também declaram o "status de comerciante" logo na criação.

Não é preciso Mac para o Android: tudo se faz no Windows (Android Studio). Um app que embrulha o site PRÓPRIO é permitido — a política só proíbe WebView de site "sem a permissão do proprietário" — desde que entregue experiência estável e responsiva. Pagamento de festa por link (serviço físico) fica fora do faturamento do Google Play. App privado (Google Play gerenciado) não serve: só alcança dispositivos sob gerenciamento da própria organização, o que exclui os artistas freelancers.

Requisitos técnicos vigentes: alvo Android 16 (API 36) obrigatório para app novo desde 31/08/2026; formato AAB com Assinatura de Apps do Play; suporte a páginas de 16 KB (atualizações sem suporte são barradas a partir de 01/02/2027); a partir de 27/01/2027, quem pede localização precisa (caso do ponto) preenche uma declaração nova no Play Console.

RECUSAS MAIS PROVÁVEIS PARA ESTE APP e como evitar:
1) Revisor não consegue entrar (login obrigatório + tela de escolha + biometria): fornecer duas contas de demonstração (Sistema e Portal), sempre válidas, sem código por SMS/e-mail, acessíveis de fora do Brasil, com instruções em inglês; a biometria tem de ter alternativa por senha. Usar contas com dados fictícios e sem poder de disparar e-mail/WhatsApp reais, porque o WebView aponta para produção e o robô de pré-lançamento toca em tudo.
2) "Funcionalidade com problemas/limitada": tela branca sem internet, site não adaptado ao celular, travamentos. Precisa de tela de erro/offline nativa e teste em aparelhos reais.
3) Formulário "Segurança dos dados" incoerente com o que o app faz (localização exata, áudio, fotos, arquivos, dados pessoais e financeiros — dados coletados pelo WebView contam) ou política de privacidade ausente/sem link dentro do app.
4) Falta de exclusão de conta: o Portal permite criar conta, então precisa de caminho dentro do app + página web pública de pedido de exclusão.
5) Permissões a mais no manifesto (fotos/vídeos amplos, localização em segundo plano, alarme exato, serviço em primeiro plano) trazidas por plugins: remover; usar o seletor de fotos do sistema.
6) Público-alvo: declarar só 18+ e manter ícone/capturas sem personagens e sem visual infantil (empresa de festa infantil corre risco de o Google entender que o app é para crianças e exigir a Política para Famílias); não usar personagens licenciados de terceiros nas capturas.
7) Conta: nome/endereço do perfil de pagamentos diferente do cadastro na Dun & Bradstreet, ou site que não se consegue verificar.

## Afirmações (40)

### A1 [exige_acao]
- O Play Console tem dois tipos de conta. A de organização é a indicada para empresas (atividades comerciais/profissionais); a pessoal é para uso individual, estudantes e hobby. Os dois tipos têm a mesma funcionalidade principal.
- FONTE: https://support.google.com/googleplay/android-developer/answer/13634885?hl=pt-BR (Ajuda do Play Console, sem data na página; consultada em 12/12/2026)
- FAZER: Criar a conta como Organização, em nome do CNPJ. Não criar conta pessoal 'para adiantar'.

### A2 [exige_acao]
- A inscrição custa US$ 25, taxa única, paga com cartão de crédito ou débito (Visa, Mastercard, Amex; pré-pago não é aceito). É preciso ter 18 anos. Se os dados forem considerados inválidos, a taxa não é devolvida.
- FONTE: https://support.google.com/googleplay/android-developer/answer/6112435?hl=pt-BR (Ajuda do Play Console, sem data; consultada em 12/12/2026)
- FAZER: Ter um cartão internacional em mãos; conferir todos os dados antes de pagar.

### A3 [bloqueia]
- Conta de organização exige número D-U-N-S válido: 'Não é possível criar uma conta de desenvolvedor de organização sem um número D-U-N-S válido'. O pedido direto à Dun & Bradstreet é gratuito e 'pode levar até 30 dias'. A razão social e o endereço do perfil de pagamentos do Google têm de coincidir exatamente com o cadastro na Dun & Bradstreet.
- FONTE: https://support.google.com/googleplay/android-developer/answer/13628312?hl=pt-BR (Ajuda do Play Console, sem data; consultada em 12/12/2026)
- FAZER: Pedir (ou localizar) o D-U-N-S já, com razão social e endereço idênticos ao cartão CNPJ. Não pagar intermediários. O mesmo número serve para a Apple.

### A4 [exige_acao]
- Documentos aceitos na verificação de organização: licença comercial, 'Extrato do CNPJ' ou 'Certificado do MEI', mais documento oficial com foto de um representante autorizado (passaporte, RG, CNH). Contrato social não aparece na lista de aceitos.
- FONTE: https://support.google.com/googleplay/android-developer/answer/15633622?hl=pt-BR (Ajuda do Play Console, sem data; consultada em 12/12/2026)
- FAZER: Emitir o comprovante de inscrição e situação cadastral do CNPJ (atual) e separar foto legível do documento do representante legal.

### A5 [bloqueia]
- Conta de organização nova precisa verificar a propriedade do site informado, pelo Google Search Console, para publicar apps. Se o site estiver registrado no Search Console com a mesma Conta do Google usada no Play Console, a aprovação é automática. Perfil de rede social não é aceito como site.
- FONTE: https://support.google.com/googleplay/android-developer/answer/13205715?hl=pt-BR (Ajuda do Play Console, sem data; consultada em 12/12/2026)
- FAZER: Verificar o domínio da empresa no Search Console com a mesma Conta do Google que será dona do Play Console (registro TXT no DNS — o desenvolvedor ajuda).

### A6 [exige_acao]
- São verificados por código (OTP) o e-mail e o telefone de contato (uso interno do Google) e o e-mail e o telefone do desenvolvedor. Em conta de organização ficam públicos no Google Play: razão social, número D-U-N-S, endereço oficial, e-mail e telefone do desenvolvedor.
- FONTE: https://support.google.com/googleplay/android-developer/answer/13628312?hl=pt-BR (Ajuda do Play Console, sem data; consultada em 12/12/2026)
- FAZER: Escolher um e-mail e um telefone da empresa que possam ser públicos (não o celular pessoal) e que recebam SMS/ligação.

### A7 [exige_acao]
- Todas as contas precisam declarar o 'status de comerciante' (trader, leis do EEE e Reino Unido), independentemente de onde o app é distribuído: contas novas 'imediatamente na criação da conta'; contas existentes até 01/02/2027. Quem se declara comerciante autocertifica conformidade legal e informa link de Termos de Serviço por app. A partir de 01/03/2027 contatos, D-U-N-S e o link dos Termos aparecem em 'Suporte do app'. Quem não distribui no EEE/Reino Unido pode declarar não comerciante.
- FONTE: https://support.google.com/googleplay/android-developer/answer/17594752?hl=en (Ajuda do Play Console, 2026 (anunciado em 29/10/2026); consultada em 12/12/2026)
- FAZER: Decidir a declaração na criação da conta. Se o app for distribuído só no Brasil, a página admite 'não comerciante'; se declarar comerciante, ter uma página pública de Termos de Uso.

### A8 [informativo]
- A exigência de teste fechado vale para 'contas pessoais de desenvolvedores do Google Play Console criadas após 13 de novembro de 2023': no mínimo 12 testadores inscritos por 14 dias consecutivos antes de pedir produção (análise do pedido 'geralmente leva até sete dias'). A página não cita contas de organização. A verificação de acesso a um dispositivo Android pelo app Play Console também é só para contas pessoais.
- FONTE: https://support.google.com/googleplay/android-developer/answer/14151465?hl=pt-BR (Ajuda do Play Console, sem data; consultada em 12/12/2026 (N atual = 12))
- FAZER: Mais um motivo para a conta de organização: publica-se em produção sem os 14 dias de teste fechado. Ainda assim, usar o teste interno com a equipe antes.

### A9 [informativo]
- Verificação de desenvolvedor Android: desde 30/09/2026 vale para usuários no Brasil, Indonésia, Singapura e Tailândia (o Brasil está no primeiro grupo); expansão global em 2027. Quem distribui pelo Google Play usa o próprio Play Console; a identidade já verificada no Play atende ao requisito e, em app novo, o nome do pacote é registrado automaticamente e vinculado à conta. Apps não registrados arriscam remoção global do Google Play.
- FONTE: https://developer.android.com/developer-verification/guides/google-play-console (Android Developers, 2026 (cronograma de 15/07/2026); consultada em 12/12/2026)
- FAZER: Nada extra além de concluir a verificação da conta. Escolher o nome de pacote definitivo antes de criar o app (fica vinculado à conta) e conferir a página inicial do Play Console.

### A10 [bloqueia]
- Desde 31/08/2026, apps novos e atualizações precisam ter como alvo o Android 16 (API 36) ou superior; a prorrogação possível ia só até 01/11/2026. A política geral diz que apps novos e atualizações devem ter como alvo um nível de API 'dentro de um ano' da última versão principal do Android. Nenhum prazo de 2027 está publicado na página. O Capacitor 8 já define targetSdkVersion 36 e exige Android Studio Otter 2025.2.1+ e Node 22+ (roda em Windows).
- FONTE: https://support.google.com/googleplay/android-developer/answer/11926878?hl=pt-BR (Ajuda do Play Console, 2026; consultada em 12/12/2026 (Capacitor: https://capacitorjs.com/docs/updating/8-0))
- FAZER: Desenvolvedor: gerar o projeto com alvo API 36 desde o início e planejar a subida anual do alvo (provável API 37 em agosto de 2027, ainda não anunciada).

### A11 [exige_acao]
- Apps com alvo Android 15 (API 35) ou superior precisam suportar páginas de memória de 16 KB em dispositivos de 64 bits; 'a partir de 1º de fevereiro de 2027' atualizações sem esse suporte não podem ser lançadas. Só afeta apps com código nativo (.so), inclusive vindo de SDKs/plugins; app só com Java/Kotlin já é compatível. AGP 8.5.1+ e NDK r28+ alinham por padrão.
- FONTE: https://developer.android.com/guide/practices/page-sizes (Android Developers; consultada em 12/12/2026)
- FAZER: Desenvolvedor: conferir o AAB no APK Analyzer ou no App Bundle Explorer do Play Console; se algum plugin trouxer .so desalinhado, atualizar o plugin.

### A12 [exige_acao]
- Apps novos têm de ser publicados como Android App Bundle (AAB) desde agosto de 2021. Em app novo, a Assinatura de Apps do Play registra automaticamente uma chave de assinatura gerada e guardada pelo Google; o desenvolvedor fica com a chave de upload. Se a chave de upload for perdida, o acesso ao app não se perde: pede-se redefinição no Play Console.
- FONTE: https://support.google.com/googleplay/android-developer/answer/9842756?hl=pt-BR (Ajuda do Play Console, sem data; consultada em 12/12/2026 (AAB: https://developer.android.com/guide/app-bundle))
- FAZER: Desenvolvedor gera a chave de upload; o dono guarda cópia do arquivo e da senha em cofre de senhas (fora do repositório).

### A13 [informativo]
- Novos Requisitos de Produto com prazo em 15/02/2027: uso de memória abaixo de limites (P90 no Android vitals) e, para apps com mais de 10 MB de código DEX, pelo menos 25% de cobertura de otimização/redução/ofuscação (R8). Descumprimento pode reduzir visibilidade, limitar atualizações ou pausar novas instalações.
- FONTE: https://support.google.com/googleplay/android-developer/answer/19029379?hl=en (Anúncio do Programa para Desenvolvedores de 09/12/2026)
- FAZER: Casca Capacitor tende a ficar abaixo de 10 MB de DEX; ainda assim ativar R8/minify no build de release e acompanhar o Android vitals.

### A14 [bloqueia]
- Todo app precisa de Política de Privacidade: link no campo próprio do Play Console e link ou texto dentro do app, mesmo que não acesse dados pessoais. Deve estar em URL ativo, público, sem bloqueio geográfico, não editável e não em PDF; tem de trazer dados do desenvolvedor, ponto de contato de privacidade, tipos de dados acessados/coletados/compartilhados, política de retenção e exclusão, e ser rotulada como política de privacidade.
- FONTE: https://support.google.com/googleplay/android-developer/answer/10144311?hl=pt-BR (Central de Políticas, política vigente em 09/12/2026)
- FAZER: Publicar no site da empresa uma página de política de privacidade que cite o nome do app, localização do ponto, áudio, fotos, arquivos e dados dos artistas; pôr o link na tela nativa inicial e no menu do app.

### A15 [bloqueia]
- O formulário 'Segurança dos dados' é obrigatório para apps em teste fechado, teste aberto e produção (isento apenas quem está só em teste interno). Dados coletados por uma WebView aberta no app precisam ser declarados quando o app controla o código/comportamento dela. Categorias incluem local exato, informações pessoais, financeiras, mensagens, fotos e vídeos, áudio, arquivos e identificadores. Deve ser coerente com a política de privacidade.
- FONTE: https://support.google.com/googleplay/android-developer/answer/10787469?hl=pt-BR (Ajuda do Play Console, sem data; consultada em 12/12/2026)
- FAZER: Desenvolvedor monta o inventário de dados dos dois sistemas (ponto = local exato; CRM = áudio e mensagens; anexos = fotos/arquivos; portal = dados pessoais, documentos e cachê) e o dono confere antes de enviar. Declarar criptografia em trânsito (HTTPS).

### A16 [bloqueia]
- 'Se o app permite que os usuários criem uma conta, também precisa permitir que eles solicitem a exclusão dela': caminho fácil de achar dentro do app e um link web (informado no Play Console) que funcione sem reinstalar o app. Vale também quando o app direciona a um fluxo externo de criação de conta. Desativar ou congelar a conta não conta. Dados podem ser retidos por motivo legítimo (segurança, fraude, obrigação legal) se isso for informado ao usuário.
- FONTE: https://support.google.com/googleplay/android-developer/answer/13327111?hl=pt-BR (Ajuda do Play Console (requisito em vigor desde 2024); consultada em 12/12/2026)
- FAZER: Criar no Portal (e, por segurança, no Sistema) a opção 'Excluir minha conta' e uma página web pública de pedido de exclusão que cite o nome do app; explicar na política o que é retido por obrigação fiscal/trabalhista.

### A17 [bloqueia]
- Quando o app exige login, é obrigatório fornecer dados de acesso para a revisão: 'sempre acessíveis, reutilizáveis e válidos', independentemente da localização, em inglês, e que contornem verificação em duas etapas/senha única; até cinco conjuntos de instruções. Senha expirada ou acesso impossível pode levar à recusa.
- FONTE: https://support.google.com/googleplay/android-developer/answer/15748846?hl=pt-BR (Ajuda do Play Console, sem data; consultada em 12/12/2026)
- FAZER: Criar duas contas de demonstração permanentes (uma do Sistema, uma do Portal já aprovado), com dados fictícios; escrever em inglês como passar pela tela de escolha e pela biometria; não bloquear acesso de fora do Brasil; nunca trocar a senha sem atualizar o Play Console.

### A18 [bloqueia]
- Política 'Funcionalidade, conteúdo e experiência do usuário': 'Os apps precisam proporcionar uma experiência de usuário estável, envolvente e responsiva'. São proibidos apps que só exibem conteúdo estático, que 'instalam, mas não carregam' ou 'carregam, mas não respondem', e apps que travam.
- FONTE: https://support.google.com/googleplay/android-developer/answer/9898783?hl=pt-BR (Central de Políticas, política vigente em 09/12/2026)
- FAZER: Tela nativa de 'sem conexão' com tentar de novo, tratamento de erro de carregamento, botão voltar do Android funcionando, telas adaptadas a celular; testar em aparelhos Android reais e ler o relatório de pré-lançamento.

### A19 [exige_acao]
- Seção 'Webviews e spam de afiliados': não são permitidos apps cuja função principal é 'fornecer uma visualização da Web de um site sem a permissão do administrador ou proprietário deste'. O exemplo de violação é um app que só mostra WebView de site de terceiro. App que embrulha o site do próprio desenvolvedor não se encaixa na proibição, mas a página não o declara expressamente permitido.
- FONTE: https://support.google.com/googleplay/android-developer/answer/9899034?hl=pt-BR (Central de Políticas, política vigente em 09/12/2026)
- FAZER: Publicar pela conta da mesma empresa dona do domínio (site verificado no Search Console é a prova de titularidade) e destacar na descrição os recursos nativos (notificações, biometria, câmera, ponto).

### A20 [informativo]
- Um app só pode baixar código executável (dex, JAR, .so) do Google Play; a restrição 'não se aplica a códigos executados em máquinas virtuais ou intérpretes', como JavaScript em WebView. Porém código interpretado carregado em tempo de execução 'não pode permitir possíveis violações das políticas do Google Play'.
- FONTE: https://support.google.com/googleplay/android-developer/answer/9888379?hl=pt-BR (Central de Políticas, política vigente em 09/12/2026)
- FAZER: Carregar as telas do servidor é permitido, mas tudo o que o site mostrar dentro do app responde às políticas do Play. Mudança grande de função no site deve ser refletida nas declarações do Play Console.

### A21 [informativo]
- Política de Pagamentos: o faturamento do Google Play é obrigatório para recursos e serviços digitais e 'não pode ser usado' quando o pagamento é 'para a compra de serviços físicos' (exemplos: transporte, limpeza, academia, ingressos para eventos ao vivo) ou produtos físicos.
- FONTE: https://support.google.com/googleplay/android-developer/answer/9858738?hl=pt-BR (Central de Políticas, política vigente em 09/12/2026)
- FAZER: Links de cartão/PIX para pagamento de festas ficam fora do faturamento do Play. Nunca vender conteúdo ou recurso digital dentro do app sem rever esta política.

### A22 [exige_acao]
- Permissões sensíveis só podem ser pedidas quando necessárias à função principal, de forma incremental e em contexto. Localização: pedir o escopo mínimo (primeiro plano em vez de segundo plano); acesso em segundo plano só para função essencial e com formulário e vídeo; nunca para publicidade.
- FONTE: https://support.google.com/googleplay/android-developer/answer/9888170?hl=pt-BR (Central de Políticas, política vigente em 09/12/2026)
- FAZER: Ponto digital: pedir localização só no momento da batida, em primeiro plano; não declarar ACCESS_BACKGROUND_LOCATION. Explicar na tela, antes do pedido, para que serve.

### A23 [exige_acao]
- Em 27/01/2027 a política de localização passa a ser obrigatória: todo app que pede localização precisa (ACCESS_FINE_LOCATION) envia uma declaração no Play Console (disponível em dezembro de 2026) explicando por que a localização aproximada ou o botão de localização não bastam; apps com alvo Android 17 (API 37+) devem usar o botão de localização do Android para pedidos únicos ou infrequentes (flag onlyForLocationButton). Haverá autoprorrogação de 60 dias. Atualizações fora do padrão podem ser rejeitadas.
- FONTE: https://support.google.com/googleplay/android-developer/answer/17033915?hl=en (Ajuda do Play Console, 2026; confirmado no anúncio de política de 29/10/2026)
- FAZER: Desenvolvedor preenche a declaração de localização precisa (justificativa: comprovar que a batida de ponto ocorreu no local de trabalho) e planeja adotar o botão de localização quando o alvo subir para API 37.

### A24 [bloqueia]
- Fotos e vídeos: READ_MEDIA_IMAGES e READ_MEDIA_VIDEO só podem ser pedidas quando o seletor do sistema não basta, o que se aplica a apps cuja função principal é gerenciar fotos/vídeos; quem não tem esse caso de uso precisa remover as permissões. Conformidade total obrigatória desde 28/05/2025, sob pena de remoção. O plugin Camera do Capacitor usa o Seletor de Fotos do Android e 'não exige permissões' salvo ao salvar na galeria.
- FONTE: https://support.google.com/googleplay/android-developer/answer/14115180?hl=pt-BR (Ajuda do Play Console (prazo final 28/05/2025); consultada em 12/12/2026 (Capacitor: https://capacitorjs.com/docs/apis/camera))
- FAZER: Não declarar permissões amplas de mídia nem de armazenamento; anexos por seletor de fotos/arquivos do sistema. Conferir o manifesto final mesclado.

### A25 [exige_acao]
- No Android 13+ a notificação exige a permissão de execução POST_NOTIFICATIONS; em instalação nova as notificações ficam desligadas até o usuário permitir. Com alvo Android 13+, o app controla quando o diálogo aparece e a recomendação é pedir em contexto, depois de explicar.
- FONTE: https://developer.android.com/develop/ui/views/notifications/notification-permission (Android Developers; consultada em 12/12/2026)
- FAZER: Pedir a permissão depois do login, com uma tela curta dizendo que tipo de aviso chega (convite de trabalho, mensagem do CRM), e não na abertura do app.

### A26 [exige_acao]
- USE_EXACT_ALARM é restrita a apps cuja função principal é alarme, timer ou agenda; os demais devem avaliar SCHEDULE_EXACT_ALARM (concedida pelo usuário). A permissão de intent de tela cheia só é concedida automaticamente a apps de alarme ou de chamadas.
- FONTE: https://support.google.com/googleplay/android-developer/answer/9888170?hl=pt-BR (Central de Políticas, política vigente em 09/12/2026)
- FAZER: Não declarar alarme exato nem intent de tela cheia; lembretes chegam por push do servidor (FCM). Se algum plugin de notificação local trouxer essas permissões, removê-las do manifesto.

### A27 [exige_acao]
- Apps com alvo Android 14+ precisam declarar no Play Console cada tipo de serviço em primeiro plano usado, com descrição e vídeo de demonstração. Em 27/01/2027 a cerca geográfica deixa de ser caso de uso aprovado para serviço em primeiro plano.
- FONTE: https://support.google.com/googleplay/android-developer/answer/13392821?hl=pt-BR (Ajuda do Play Console; prazo de 2027 na tabela https://support.google.com/googleplay/android-developer/table/12921780?hl=en)
- FAZER: Não usar serviço em primeiro plano (o app não precisa). Conferir que nenhum plugin acrescenta FOREGROUND_SERVICE ao manifesto.

### A28 [exige_acao]
- Dados pessoais e sensíveis (inclui localização, áudio do microfone, câmera, arquivos): a divulgação em destaque dentro do app é exigida quando a coleta pode não estar dentro da expectativa razoável do usuário; deve descrever o dado e o uso, aparecer no uso normal do app e vir imediatamente antes do pedido de permissão. Os requisitos valem também para integrações de IA de terceiros.
- FONTE: https://support.google.com/googleplay/android-developer/answer/10144311?hl=en (Central de Políticas, política vigente em 09/12/2026)
- FAZER: Antes de cada pedido de permissão (microfone no CRM, câmera no anexo, localização no ponto) mostrar uma frase clara do motivo. Se algum áudio/mensagem for enviado a serviço de IA, dizer isso na política e no formulário.

### A29 [exige_acao]
- Conteúdo gerado pelo usuário é o conteúdo que usuários enviam ao app e que fica visível para ao menos parte dos usuários. Apps com UGC precisam de aceite de termos, definição do que é proibido, moderação e sistema no app para denunciar e bloquear. Apps usados só dentro de uma empresa, com usuários identificados por verificação ou registro offline, precisam ao menos de função no app para denunciar conteúdo e usuários.
- FONTE: https://support.google.com/googleplay/android-developer/answer/9876937?hl=pt-BR (Central de Políticas, política vigente em 09/12/2026)
- FAZER: Ter Termos de Uso aceitos no primeiro acesso e um caminho simples de 'Denunciar conteúdo/usuário' dentro do app (pode abrir um formulário interno). Responder com honestidade, no questionário de classificação, que usuários interagem.

### A30 [bloqueia]
- Em 'Público-alvo e conteúdo' declara-se a faixa etária; app feito só para adultos seleciona apenas 'Maiores de 18 anos' e pode marcar a restrição a menores. Se a página de detalhes tiver elementos que façam o app parecer feito para crianças (animações, personagens jovens nos recursos gráficos), o Google pode rejeitar ou exigir a Política para Famílias, que só vale para apps com crianças no público-alvo.
- FONTE: https://support.google.com/googleplay/android-developer/answer/9867159?hl=pt-BR (Ajuda do Play Console, sem data; consultada em 12/12/2026)
- FAZER: Declarar somente 18+; marcar 'o app não foi feito para crianças'; ícone, capturas e descrição com cara de ferramenta de trabalho (agenda, convites, cachê), sem personagens, princesas ou linguagem infantil.

### A31 [exige_acao]
- Política de Propriedade Intelectual: usar só conteúdo original no app e na página de detalhes, ou ter licença/documentação por escrito para propriedade intelectual de terceiros; o Google pode pedir prova de direitos.
- FONTE: https://support.google.com/googleplay/android-developer/answer/9888072?hl=pt-BR (Central de Políticas, política vigente em 09/12/2026)
- FAZER: Nas capturas de tela e no ícone, não mostrar personagens licenciados de terceiros (nem em fotos do catálogo); usar dados e imagens fictícios ou autorais.

### A32 [bloqueia]
- O questionário de classificação de conteúdo (IARC; no Brasil a classificação é da ClassInd) deve ser preenchido para cada app e refeito quando o conteúdo mudar; resposta errada pode levar a remoção ou suspensão. O anúncio de política de 15/07/2026 esclarece: 'não permitimos apps sem classificação no Google Play'.
- FONTE: https://support.google.com/googleplay/android-developer/answer/9859655?hl=pt-BR (Ajuda do Play Console; esclarecimento no anúncio de 15/07/2026 (https://support.google.com/googleplay/android-developer/answer/17134731?hl=en))
- FAZER: Desenvolvedor preenche o questionário (categoria de utilidade/produtividade; interação entre usuários: sim; compartilha localização com a empresa: sim; compras digitais: não); o dono fornece o e-mail de contato.

### A33 [exige_acao]
- Declarações obrigatórias para TODO app em teste fechado, aberto ou produção, na página Conteúdo do app (Monitorar e melhorar > Política e programas > Conteúdo do app): recursos financeiros (há a opção 'meu app não oferece nenhum recurso financeiro'), apps de saúde ('meu app não oferece recursos de saúde'), anúncios, política de privacidade, público-alvo, classificação e detalhes de login.
- FONTE: https://support.google.com/googleplay/android-developer/answer/13849271?hl=en (Ajuda do Play Console, sem data; consultada em 12/12/2026 (saúde: https://support.google.com/googleplay/android-developer/answer/14738291?hl=en))
- FAZER: Marcar: sem anúncios, sem recursos de saúde, sem recursos financeiros oferecidos ao usuário (o financeiro é gestão interna da empresa). Ver incerteza sobre o enquadramento do módulo financeiro.

### A34 [informativo]
- Faixas de teste: o teste interno aceita até 100 testadores por app, pode começar antes de concluir a configuração do app e a versão chega em minutos (pode não passar pela revisão normal); o teste fechado usa listas de e-mail ou Grupos do Google; o teste aberto fica visível na Play Store.
- FONTE: https://support.google.com/googleplay/android-developer/answer/9845334?hl=pt-BR (Ajuda do Play Console, sem data; consultada em 12/12/2026)
- FAZER: Começar pelo teste interno com a equipe (cerca de 20 pessoas) e alguns artistas; cada testador precisa de uma Conta do Google no aparelho Android.

### A35 [informativo]
- As mudanças não vão automaticamente para revisão; é preciso enviá-las. A revisão pode durar até sete dias, ou mais em casos excepcionais (contas novas tendem a análise mais longa). A publicação gerenciada permite escolher o momento de publicar após a aprovação.
- FONTE: https://support.google.com/googleplay/android-developer/answer/9859751?hl=pt-BR (Ajuda do Play Console, sem data; consultada em 12/12/2026)
- FAZER: Contar com pelo menos uma semana entre enviar e estar na loja na primeira vez; não marcar lançamento com a equipe antes da aprovação.

### A36 [informativo]
- App particular (Google Play gerenciado) é restrito a organizações informadas por ID e 'se aplica apenas a dispositivos com o gerenciamento de endpoints do Google' — não a dispositivos não gerenciados; é baixado pela Play Store gerenciada e não pode ser particular e público ao mesmo tempo. Apps particulares são isentos de várias declarações.
- FONTE: https://knowledge.workspace.google.com/admin/devices/manage-private-android-apps-in-google-play?hl=pt-BR (Ajuda do Google Workspace; consultada em 12/12/2026 (Play Console: https://support.google.com/googleplay/work/answer/6145139?hl=pt-BR))
- FAZER: Descartar como caminho principal: centenas de artistas freelancers usam celular pessoal fora do gerenciamento da empresa. O app público com login é o caminho.

### A37 [exige_acao]
- Página de detalhes: título com no máximo 30 caracteres, sem emojis, sem preço/promoção/ranking; ícone 512x512 px PNG 32 bits até 1.024 KB; gráfico de recursos 1.024x500 px JPEG ou PNG 24 bits sem alfa; de 2 a 8 capturas por tipo de dispositivo, entre 320 e 3.840 px (lado maior no máximo o dobro do menor); para ser elegível a destaque, 4 capturas de 1.080x1.920.
- FONTE: https://support.google.com/googleplay/android-developer/answer/9866151?hl=pt-BR (Ajuda do Play Console, sem data; consultada em 12/12/2026 (título: Política de Metadados, vigente em 09/12/2026))
- FAZER: Dono aprova nome do app, descrição curta e longa, ícone, gráfico de recursos e 4 a 8 capturas de celular com dados fictícios.

### A38 [exige_acao]
- O relatório de pré-lançamento é gerado automaticamente ao enviar um pacote: o robô abre o app e o percorre 'por vários minutos', digitando, tocando e deslizando. Recomenda-se conta de teste dedicada, nunca credenciais oficiais; as credenciais não são digitadas em login feito por WebView.
- FONTE: https://support.google.com/googleplay/android-developer/answer/9842757?hl=en (Ajuda do Play Console, sem data; consultada em 12/12/2026)
- FAZER: Como as telas vêm do servidor de produção, as contas de demonstração devem ter perfil restrito: sem enviar e-mail/WhatsApp a pessoas reais, sem ver dados reais de clientes e artistas, sem mexer em financeiro.

### A39 [informativo]
- Stalkerware: apps de monitoramento só são aceitos em casos estritos (por exemplo, gestão de funcionários), com notificação persistente e sem ocultação. Localização em segundo plano exige formulário próprio.
- FONTE: https://support.google.com/googleplay/android-developer/answer/18977446?hl=en (Política do Programa para Desenvolvedores, vigente em 09/12/2026)
- FAZER: Manter o ponto como registro pontual iniciado pelo próprio funcionário. Não evoluir para rastreamento contínuo sem rever esta política.

### A40 [informativo]
- Outros prazos de 2027 na tabela oficial: 27/01/2027 (acesso a contatos só pelo seletor de contatos; fim da verificação de conta por registro de chamadas) e 25/08/2027 (permissões de rede local e de gerenciar contatos restritas, com declaração). O anúncio de 29/10/2026 também informa o lançamento global do Play Age Signals.
- FONTE: https://support.google.com/googleplay/android-developer/table/12921780?hl=en (Tabela de prazos do Programa para Desenvolvedores; consultada em 12/12/2026 (anúncio: https://support.google.com/googleplay/android-developer/answer/18100766?hl=en))
- FAZER: Não pedir contatos, registro de chamadas, SMS nem rede local no app; assim esses prazos não se aplicam.

## Passos do dono

1. Descobrir se a empresa já tem número D-U-N-S e, se não tiver, pedir um (gratuito). Informar razão social e endereço exatamente como no cartão CNPJ.
   - onde: Consulta/pedido gratuito pela ferramenta da Apple: https://developer.apple.com/enroll/duns-lookup/ (pede login com Apple ID) — o mesmo número vale para o Google. Alternativa: direto com a Dun & Bradstreet (dnb.com), como indica a ajuda do Google.
   - custo: Gratuito (não pagar intermediário nem 'taxa de urgência')
   - prazo: Apple informa até 5 dias úteis; Google informa que pode levar até 30 dias. Começar hoje — é o item mais demorado.
   - antes: CNPJ ativo; razão social, endereço da sede, telefone e e-mail da empresa; nome do representante legal
2. Definir a Conta do Google que será a dona da conta de desenvolvedor (de preferência uma conta da empresa, não pessoal), com verificação em duas etapas ligada.
   - onde: https://accounts.google.com/signup (ou usar a conta corporativa já existente)
   - custo: Gratuito
   - prazo: 10 minutos
   - antes: Acesso ao e-mail e a um celular para a verificação em duas etapas
3. Verificar o site da empresa no Google Search Console com essa mesma Conta do Google (o desenvolvedor informa o registro TXT a colocar no DNS do domínio).
   - onde: https://search.google.com/search-console
   - custo: Gratuito
   - prazo: De minutos a algumas horas (propagação do DNS)
   - antes: Acesso ao painel de DNS do domínio; Conta do Google do passo anterior
4. Separar os documentos: comprovante de inscrição e situação cadastral do CNPJ (emitido na hora no site da Receita Federal) e foto legível de documento oficial com foto do representante legal (RG, CNH ou passaporte).
   - onde: Site da Receita Federal (gov.br/receitafederal > Comprovante de Inscrição e de Situação Cadastral do CNPJ)
   - custo: Gratuito
   - prazo: 15 minutos
   - antes: Número do CNPJ
5. Escolher os contatos: e-mail e telefone do desenvolvedor (ficam PÚBLICOS no Google Play, junto com razão social, endereço e D-U-N-S) e e-mail e telefone de contato (só o Google vê). Todos recebem código de verificação.
   - onde: Decisão interna
   - custo: Gratuito
   - prazo: Imediato
   - antes: Um e-mail e um telefone da empresa que possam ser públicos e recebam SMS ou ligação
6. Criar a conta de desenvolvedor do tipo Organização: aceitar o Contrato de Distribuição, pagar a taxa, criar/vincular um perfil de pagamentos do Google do tipo organização com razão social e endereço idênticos ao cadastro da Dun & Bradstreet, informar D-U-N-S, site, telefones e e-mails, e declarar o status de comerciante.
   - onde: https://play.google.com/console/signup
   - custo: US$ 25, taxa única, no cartão de crédito (pré-pago não é aceito; em reais incidem câmbio e IOF)
   - prazo: 30 a 60 minutos para preencher; o processamento do registro pode levar até 48 horas
   - antes: Número D-U-N-S emitido; Conta do Google; cartão; contatos definidos
7. Concluir as verificações pedidas no Play Console: identidade do representante, documento da organização, site (pedido na página Detalhes da conta), e-mails e telefones por código.
   - onde: https://play.google.com/console > Configurações/Gerenciar conta > Conta de desenvolvedor > Detalhes da conta
   - custo: Gratuito
   - prazo: Envio em 30 minutos; a análise dos documentos não tem prazo oficial publicado (página antiga fala em 'alguns dias'); o resultado chega por e-mail
   - antes: Documentos separados; site já verificado no Search Console
8. Dar acesso ao desenvolvedor na conta (usuário com permissão de administrador ou de lançamento), sem compartilhar a senha da conta dona.
   - onde: https://play.google.com/console > Usuários e permissões > Convidar novos usuários
   - custo: Gratuito
   - prazo: 5 minutos
   - antes: Conta de desenvolvedor criada; e-mail Google do desenvolvedor
9. Aprovar e publicar no site da empresa três páginas públicas: Política de Privacidade (citando o app, localização do ponto, microfone, câmera, arquivos, dados dos artistas, retenção e exclusão), página de pedido de Exclusão de Conta e Termos de Uso.
   - onde: Site da empresa (endereços públicos, sem login, sem PDF, acessíveis de fora do Brasil)
   - custo: Sem taxa do Google; eventual revisão jurídica à parte
   - prazo: Alguns dias (texto preparado pelo desenvolvedor, aprovado pelo dono)
   - antes: Decidir o que é retido por obrigação legal (fiscal/trabalhista) quando alguém pede exclusão
10. Aprovar a criação de duas contas de demonstração permanentes para o revisor do Google (uma do Sistema, uma do Portal já aprovado), com dados fictícios e sem poder de enviar mensagens ou e-mails reais.
   - onde: No próprio sistema (o desenvolvedor cria); as credenciais vão em Play Console > Monitorar e melhorar > Política e programas > Conteúdo do app > Detalhes de login
   - custo: Gratuito
   - prazo: 1 dia
   - antes: Definir o perfil restrito dessas contas; elas não podem expirar nem pedir código por SMS/e-mail
11. Aprovar o material da página da loja: nome do app (até 30 caracteres), descrição curta e completa, ícone, gráfico de recursos e 4 a 8 capturas de tela — tudo com aparência de ferramenta de trabalho, sem personagens e sem visual infantil.
   - onde: Play Console > Crescer usuários > Presença na loja > Página de detalhes principal (o desenvolvedor carrega)
   - custo: Gratuito
   - prazo: 2 a 3 dias
   - antes: Identidade visual do app; capturas com dados fictícios
12. Conferir e aprovar as declarações do app antes do envio: público-alvo só 18+, sem anúncios, classificação de conteúdo, Segurança dos dados, sem recursos financeiros e de saúde, e a declaração de localização precisa (nova, exigível a partir de 27/01/2027).
   - onde: Play Console > Monitorar e melhorar > Política e programas > Conteúdo do app
   - custo: Gratuito
   - prazo: 1 a 2 horas de conferência
   - antes: Inventário de dados preparado pelo desenvolvedor; e-mail de contato para a classificação IARC
13. Indicar os testadores do teste interno (equipe e alguns artistas com Android): enviar a lista de e-mails de Contas do Google e pedir que instalem pelo link de convite.
   - onde: Play Console > Testar e lançar > Testes > Teste interno > Testadores
   - custo: Gratuito
   - prazo: Disponível em minutos após o envio do pacote; testar por 1 a 2 semanas
   - antes: App criado no Play Console e primeiro pacote AAB enviado pelo desenvolvedor
14. Autorizar o envio para produção e aguardar a revisão do Google; responder a e-mails do Google Play (pedidos de esclarecimento ou recusa) dentro do prazo indicado.
   - onde: Play Console > Visão geral da publicação (envio feito pelo desenvolvedor); avisos chegam ao e-mail da conta e à Caixa de entrada do Play Console
   - custo: Gratuito
   - prazo: Revisão de até 7 dias, podendo passar disso em conta nova
   - antes: Todos os passos anteriores concluídos; teste interno sem falhas
15. Guardar em cofre de senhas a cópia da chave de upload do app e sua senha, e manter a conta ativa (dados de contato atualizados, verificações anuais que o Google pedir).
   - onde: Cofre de senhas da empresa; Play Console > Detalhes da conta
   - custo: Gratuito
   - prazo: Contínuo
   - antes: Chave gerada pelo desenvolvedor no primeiro build de release

## Incertezas

- Prazo de análise dos documentos de identidade/organização: as páginas atuais não dão número de dias; só uma página para contas antigas fala em 'alguns dias'. O prazo real para uma conta nova no Brasil não foi confirmado.
- Prazo e canal exatos do D-U-N-S no Brasil: o Google diz 'até 30 dias' pedindo direto à Dun & Bradstreet; a Apple diz até 5 dias úteis pela ferramenta dela. Não confirmei em fonte primária o endereço do formulário gratuito da D&B para empresas brasileiras nem se a representante local cobra por prazos menores.
- Troca de tipo de conta (pessoal para organização) depois de criada: encontrei orientações conflitantes (uma ajuda do Play Console descreve conversão; a ajuda do Android Developer Console diz que o tipo é permanente). Não confirmei qual vale hoje; por isso a recomendação é já nascer como organização.
- Contas de organização e o teste de 12 testadores/14 dias: a página oficial só fala de contas pessoais e não afirma textualmente que organizações estão isentas; a isenção é inferida do texto (e da lista de etapas de inscrição, que marca teste e verificação de dispositivo como exclusivos de conta pessoal).
- Nível de API alvo em 2027: a página oficial não traz prazo de 2027. Pelo padrão anual, espera-se API 37 (Android 17) para apps novos/atualizações por volta de 31/08/2027, mas isso não está anunciado.
- Páginas de 16 KB: a página atual só cita a trava de atualizações a partir de 01/02/2027; não confirmei, nessa mesma página, se o envio de app NOVO sem suporte já é bloqueado hoje (redações anteriores citavam novembro de 2025).
- Exclusão de conta para funcionários do ERP (contas criadas pelo administrador, não pelo usuário): a política fala em apps que 'permitem criar conta'; o Portal claramente entra, mas o enquadramento do Sistema interno não está explícito. Recomendei oferecer o pedido de exclusão nos dois.
- Conteúdo gerado pelo usuário: não há texto oficial dizendo se um ERP/CRM interno (mensagens de clientes via WhatsApp, anexos e observações da equipe, documentos enviados por artistas) é tratado como app de UGC. A política não traz isenção para apps corporativos e pede ao menos função de denúncia em apps de empresa.
- Declaração de recursos financeiros: a ajuda não esclarece se um módulo financeiro interno e a geração de links de pagamento para clientes contam como 'recurso financeiro'. Entendo que não (não é serviço financeiro oferecido ao usuário do app), mas não há confirmação oficial; se o Google entender que sim, apps financeiros exigem conta de organização, o que já estará atendido.
- Status de comerciante: se a empresa é 'trader' ou não é uma avaliação jurídica que o Google declara não fazer; a página admite 'não comerciante' para quem não distribui no EEE/Reino Unido, mas ter D-U-N-S e atuar como empresa pesa para 'comerciante'.
- WebView de site próprio: a política não diz textualmente que é permitido, apenas proíbe WebView de site sem permissão do dono. Não achei fonte primária sobre como o revisor confere a titularidade nem sobre recusas, na prática, de apps-casca por 'funcionalidade limitada'.
- Declaração de localização precisa (27/01/2027): a página diz que vale para 'todos os apps que pedem localização precisa', sem corte por nível de API, mas a obrigação do botão de localização é só para alvo API 37+. O conteúdo exato do formulário (disponível em dezembro de 2026) só dá para conferir dentro do Play Console.
- Play Age Signals e ECA Digital (Lei 15.211/2025): confirmei que a API existe e está sendo lançada globalmente, mas não confirmei em fonte primária do Google nenhuma obrigação para um app corporativo restrito a maiores de 18 anos no Brasil.
- Revisão das faixas de teste fechado e aberto: a ajuda só diz que o teste interno 'talvez' não passe pela revisão normal; não afirma expressamente que fechado e aberto passam por revisão completa nem dá prazo específico para eles.
- Valor em reais da taxa de US$ 25 (câmbio e IOF do cartão) e eventual exigência de dados fiscais adicionais para empresa brasileira no perfil de pagamentos não foram verificados.
- As páginas de ajuda do Google não trazem data de atualização; as datas indicadas são a da consulta (12/12/2026), a da política vigente (09/12/2026) ou a do anúncio citado.

