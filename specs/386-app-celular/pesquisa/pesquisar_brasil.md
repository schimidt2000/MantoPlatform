# pesquisar_brasil

## Resumo

Nada na lei brasileira impede publicar o app; o que trava é cadastro, e o item de prazo mais longo é o D-U-N-S da empresa (gratuito; a Apple fala em até 5 dias úteis, a representante da D&B no Brasil e o Google falam em até 30 dias). Sem ele não existe conta de organização nem na Apple nem no Google. Depois vêm: Apple Developer Program como organização (US$ 99/ano, quem inscreve precisa ter poder legal, e-mail no domínio da empresa e site público) e Google Play Console como organização (US$ 25 uma vez, verificação de identidade, site e telefone; o endereço legal, o D-U-N-S, um e-mail e um telefone ficam públicos na loja). App gratuito que não vende conteúdo digital não exige contrato de apps pagos, dados bancários nem formulário fiscal americano, e as mudanças da Apple pós-CADE (jun/2026) não pedem nenhuma ação além de aceitar o contrato atualizado. Link de pagamento para festa (serviço físico) é permitido e não paga comissão. A verificação de desenvolvedor do Android (em vigor no Brasil desde 30/09/2026) é atendida automaticamente por quem publica pelo Play Console. ECA Digital (em vigor desde 17/03/2026): um app corporativo fechado para adultos tende a ficar fora do 'acesso provável' (três critérios cumulativos, sem presunção legal), mas a autoavaliação não vincula a ANPD, então vale documentar o teste e responder com verdade os questionários de classificação etária. LGPD: política de privacidade em português, bases legais, encarregado ou canal; a biometria do aparelho (Face ID/digital) nunca chega ao app. Ponto: a Portaria 671 já vale para o ponto de hoje no navegador; passar para o app não muda o enquadramento (REP-P exige registro do programa no INPI, atestado técnico e arquivos assinados). Registro de marca no INPI não é exigido para publicar. Exigências de loja que afetam o desenho do app: exclusão de conta dentro do app (o Portal tem cadastro), link da política de privacidade e ir além de 'site reempacotado'.

## Afirmações (37)

### A1 [bloqueia]
- [Exigência de loja] A Apple exige D-U-N-S (identificador de 9 dígitos da Dun & Bradstreet) registrado em nome da pessoa jurídica para inscrever uma organização; pessoa física não precisa. Nome fantasia, DBA e filial não são aceitos: vale a razão social.
- FONTE: https://developer.apple.com/br/help/account/membership/D-U-N-S/ (Página de ajuda da Apple, copyright 2026, sem data de revisão; consultada em 12/12/2026)
- FAZER: Pedir o D-U-N-S antes de qualquer outra coisa, com a razão social e o endereço exatamente como no cartão CNPJ.

### A2 [exige_acao]
- [Exigência de loja] A consulta e o pedido gratuito do D-U-N-S se fazem pela ferramenta da Apple (exige login com Apple Account). Se a empresa não estiver listada, a própria ferramenta envia os dados à D&B sem custo. Dados pedidos: razão social, endereço da sede, endereço de correspondência, contato de trabalho; a D&B pode pedir tipo de empresa, número de funcionários e documentos de registro.
- FONTE: https://developer.apple.com/enroll/duns-lookup/ (Ferramenta e página de suporte da Apple (developer.apple.com/support/D-U-N-S/), copyright 2026; consultada em 12/12/2026)
- FAZER: Ter em mãos cartão CNPJ e contrato social; usar o e-mail corporativo.

### A3 [exige_acao]
- [Prazo] A Apple informa até 5 dias úteis para a D&B emitir o número e mais até 2 dias úteis para a Apple receber o dado; pagar por urgência não encurta esse prazo no fluxo da Apple. Já a CIAL Dun & Bradstreet (representante da D&B no Brasil) anuncia o D-U-N-S gratuito em até 30 dias úteis e uma versão paga 'agilizada' em 24 a 48 horas (preço não publicado). O Google também fala em até 30 dias e alerta contra terceiros que cobram caro.
- FONTE: https://pt.cialdnb.com/duns-number (Página da CIAL D&B sem data; Apple copyright 2026; Google Play Console Help (answer/13628312) consultado em 12/12/2026)
- FAZER: Planejar com o pior caso (30 dias). Se passar de 2 semanas no fluxo da Apple, escrever à D&B pelo link https://support.dnb.com/?CUST=APPLEDEV.

### A4 [informativo]
- [Problema comum] O erro 'sua organização não está listada como pessoa jurídica' aparece quando o cadastro na D&B traz natureza jurídica diferente ou não verificada; a correção é pedida à D&B com os documentos de registro e leva até 2 dias úteis para chegar à Apple depois de atualizada.
- FONTE: https://developer.apple.com/support/D-U-N-S/ (Apple, copyright 2026; consultada em 12/12/2026)
- FAZER: Se ocorrer, não refazer a inscrição: corrigir o cadastro na D&B.

### A5 [bloqueia]
- [Exigência de loja] No Google Play não é possível criar conta de desenvolvedor de organização sem D-U-N-S válido. O nome legal e o endereço do perfil de pagamentos do Google têm de bater com o registro na D&B; divergência gera alerta e pode restringir a conta. O Google não concede exceção nem prorroga prazo.
- FONTE: https://support.google.com/googleplay/android-developer/answer/13628312?hl=pt-BR (Play Console Help, sem data na página; consultada em 12/12/2026)
- FAZER: Usar no Google exatamente os mesmos nome e endereço do D-U-N-S e do CNPJ.

### A6 [bloqueia]
- [Exigência de loja] Na Apple, quem inscreve a organização precisa ter autoridade legal para vinculá-la (dono/fundador, executivo, líder sênior ou funcionário com poder delegado; se não for dono, a Apple pede uma referência). Exige e-mail de trabalho no domínio da organização, site público e funcional no domínio da organização (página de rede social não vale) e Apple Account com autenticação de dois fatores. A Apple pode pedir documentos societários autenticados.
- FONTE: https://developer.apple.com/br/help/account/membership/program-enrollment/ (Apple Developer Help, copyright 2026; consultada em 12/12/2026)
- FAZER: O próprio sócio-administrador faz a inscrição com um e-mail do domínio da empresa; conferir que o site institucional está no ar nesse mesmo domínio.

### A7 [exige_acao]
- [Custo] Apple Developer Program custa US$ 99 por ano, cobrado em moeda local onde disponível; o valor em reais só aparece na tela de inscrição. Organização só paga depois que o suporte da Apple verifica a empresa e envia os próximos passos por e-mail. Pode incidir imposto e é possível pedir nota fiscal ao suporte. Inscrição feita pelo app Apple Developer renova sozinha todo ano.
- FONTE: https://developer.apple.com/br/support/enrollment/ (Apple, copyright 2026; consultada em 12/12/2026)
- FAZER: Separar um cartão de crédito internacional da empresa. Se a assinatura vencer, o app sai da loja.

### A8 [informativo]
- [Exigência de loja] Para distribuir app gratuito basta o Apple Developer Program License Agreement. O Paid Apps Agreement (que traz dados bancários e fiscais) só é exigido de quem vende app ou oferece compra dentro do app. Não achei na fonte uma frase dizendo literalmente 'app gratuito não precisa de dados fiscais'; a conclusão vem de os dados fiscais e bancários estarem atrelados só ao contrato de apps pagos.
- FONTE: https://developer.apple.com/help/app-store-connect/manage-agreements/sign-and-update-agreements/ (App Store Connect Help, copyright 2026; consultada em 12/12/2026)
- FAZER: Não assinar o contrato de apps pagos nem preencher formulário fiscal americano: o app é gratuito e não vende conteúdo digital.

### A9 [informativo]
- [Brasil 2026] Depois do acordo com o CADE (anúncio de 18/06/2026, iOS 26.5), a Apple passou a permitir lojas alternativas, pagamento alternativo e links externos para bens digitais no Brasil. Para quem distribui pela App Store e não vende bens ou serviços digitais, a Apple diz que nenhuma mudança é exigida e que esses desenvolvedores continuam sem pagar comissão ou taxa. Todos os membros tiveram de aceitar o contrato atualizado até 06/07/2026 (conta nova já nasce no contrato vigente).
- FONTE: https://developer.apple.com/news/?id=dhwadr2x (Apple Developer News, 18/06/2026; página de apoio developer.apple.com/support/app-distribution-in-brazil/)
- FAZER: Nada além de aceitar o contrato vigente na inscrição.

### A10 [informativo]
- [Exigência de loja] A diretriz 3.1.3(e) da Apple diz que, quando o app permite comprar bens ou serviços físicos consumidos fora do app, o pagamento deve ser feito por meios que não a compra dentro do app (cartão, etc.). Gerar link de cartão/PIX para o cliente pagar uma festa está, portanto, dentro da regra e fora da comissão.
- FONTE: https://developer.apple.com/app-store/review/guidelines/ (App Review Guidelines, sem data na página; consultada em 12/12/2026)
- FAZER: Na revisão, descrever com clareza que o app não vende conteúdo digital: os links cobram serviço físico prestado fora do app.

### A11 [exige_acao]
- [Exigência de loja] Diretriz 5.1.1 da Apple: todo app precisa de link para a política de privacidade no cadastro da loja e dentro do app, em lugar fácil; e, se o app permite criar conta, tem de oferecer a exclusão da conta dentro do app. O Portal do Artista tem cadastro público, então a regra se aplica se o cadastro for acessível pelo app.
- FONTE: https://developer.apple.com/app-store/review/guidelines/ (App Review Guidelines (5.1.1 i e v), sem data na página; consultada em 12/12/2026)
- FAZER: Decidir com o desenvolvedor: (a) oferecer 'Excluir minha conta' no Portal dentro do app, guardando só o que a lei obriga (fiscal/contábil, LGPD art. 16), ou (b) tirar o cadastro de dentro do app e deixar só o login. Política de privacidade com URL pública.

### A12 [exige_acao]
- [Exigência de loja] Diretriz 4.2 da Apple: o app deve ter recursos, conteúdo e interface que o elevem acima de um 'site reempacotado'. Um app que só abre o site de produção em WebView corre risco de recusa; a casca nativa (tela de escolha, biometria, push, câmera) é o que sustenta a aprovação.
- FONTE: https://developer.apple.com/app-store/review/guidelines/ (App Review Guidelines (4.2), sem data na página; consultada em 12/12/2026)
- FAZER: Tratar como requisito de projeto, não de cadastro; a revisão também vai pedir uma conta de demonstração para entrar no Sistema e no Portal.

### A13 [exige_acao]
- [Custo/Exigência de loja] A conta do Google Play Console custa US$ 25, uma única vez, em cartão de crédito ou débito (não aceita pré-pago). O titular precisa ter 18 anos ou mais, pode ter de apresentar documento e cartão no nome legal, a taxa não é devolvida se os dados forem inválidos, e é preciso comprovar acesso a um aparelho Android pelo app Play Console.
- FONTE: https://support.google.com/googleplay/android-developer/answer/6112435?hl=pt-BR (Play Console Help, sem data na página; consultada em 12/12/2026)
- FAZER: Ter um celular Android à mão no dia do cadastro e um cartão internacional não pré-pago.

### A14 [exige_acao]
- [Exigência de loja] A verificação de organização no Google pede D-U-N-S, documento oficial de identidade de uma pessoa e documento oficial da organização, que precisam bater exatamente com o perfil de pagamentos; o site da organização tem de ser verificado (pré-requisito para a verificação do telefone) e e-mails e telefones são confirmados por código. Se a verificação falhar, os apps podem ser removidos.
- FONTE: https://support.google.com/googleplay/android-developer/answer/10841920?hl=pt-BR (Play Console Help, sem data na página; consultada em 12/12/2026)
- FAZER: Separar documento com foto do sócio, cartão CNPJ/contrato social e acesso ao DNS do domínio (a verificação do site passa pelo Google Search Console).

### A15 [informativo]
- [Exigência de loja] Conta PESSOAL do Google Play criada depois de 13/11/2023 só publica em produção após teste fechado com no mínimo 12 testadores inscritos por 14 dias seguidos. A página trata só de conta pessoal; a dispensa para conta de organização é a leitura corrente, mas não está escrita ali.
- FONTE: https://support.google.com/googleplay/android-developer/answer/14151465?hl=pt-BR (Play Console Help, sem data na página; consultada em 12/12/2026)
- FAZER: Abrir a conta como organização (CNPJ), não como pessoa física.

### A16 [exige_acao]
- [Exigência de loja] Para conta de organização, o Google Play exibe publicamente: nome legal, número D-U-N-S, endereço legal completo, e-mail de desenvolvedor e telefone de desenvolvedor. O CNPJ não aparece na lista de dados exibidos. O e-mail de desenvolvedor não pode ser genérico nem pessoal; o nome de desenvolvedor mostrado pode ser diferente da razão social.
- FONTE: https://support.google.com/googleplay/android-developer/answer/13628312?hl=pt-BR (Play Console Help, sem data na página; consultada em 12/12/2026)
- FAZER: Escolher antes um e-mail e um telefone da empresa que possam ficar públicos (não o celular pessoal do dono).

### A17 [informativo]
- [Brasil] A página 'Distribuir no Brasil' do Google pede CPF e CNPJ, dados da empresa e de beneficiários finais (acima de 25%) apenas de quem é comerciante, isto é, recebe pagamentos pelo Google Play. App gratuito não entra nisso.
- FONTE: https://support.google.com/googleplay/android-developer/answer/6223646?hl=pt-BR (Play Console Help, sem data na página; consultada em 12/12/2026)
- FAZER: Não criar perfil de comerciante.

### A18 [informativo]
- [Brasil 2026] A verificação de desenvolvedor do Android vale para usuários no Brasil desde 30/09/2026: todo app precisa estar registrado por desenvolvedor verificado para instalar em aparelho Android certificado. Quem distribui pelo Google Play é registrado automaticamente e, ao criar o app no Play Console, o nome do pacote é registrado e ligado à conta. Organização precisa de site verificado.
- FONTE: https://developer.android.com/developer-verification/guides/google-play-console (Android Developers, guias de developer verification, 2026; consultada em 12/12/2026)
- FAZER: Nenhuma ação extra se o app sair só pelo Google Play. Instalar APK de teste fora da loja em aparelho comum fica limitado; testar pelas faixas de teste do Play Console.

### A19 [exige_acao]
- [Obrigação legal] A LGPD se aplica aos dados de empregados e artistas (CPF, dados bancários, localização). Bases legais cabíveis: cumprimento de obrigação legal (art. 7º II, por exemplo registro de jornada e dados fiscais), execução de contrato (art. 7º V, cachê e escala) e legítimo interesse (art. 7º IX). O titular tem direito a informação clara e de fácil acesso sobre o tratamento (art. 9º) e aos direitos do art. 18; a empresa deve manter registro das operações (art. 37) e medidas de segurança (art. 46).
- FONTE: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm (Lei 13.709/2018, texto compilado no Planalto; consultado em 12/12/2026)
- FAZER: Publicar política de privacidade em português cobrindo o app (dados coletados, finalidade, base legal, compartilhamento com Google/Apple/Meta para push e WhatsApp, prazo de guarda, direitos e contato). A lei exige a informação; a loja exige o link.

### A20 [exige_acao]
- [Obrigação legal] O art. 41 da LGPD manda indicar um encarregado e divulgar publicamente sua identidade e contato, de preferência no site. Agentes de tratamento de pequeno porte (Resolução CD/ANPD nº 2/2022, art. 11) são dispensados de indicar encarregado, mas têm de manter um canal de comunicação com o titular; a dispensa cai em tratamento de alto risco. A Resolução CD/ANPD nº 18/2024 regulamenta a atuação do encarregado.
- FONTE: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm (LGPD (primária); Resoluções ANPD 2/2022 e 18/2024 lidas em cópias secundárias, não no DOU)
- FAZER: Nomear um encarregado (pode ser o próprio sócio) ou, se a empresa se enquadrar como pequeno porte, publicar um e-mail de privacidade; pôr o contato na política e no site.

### A21 [informativo]
- [Fato técnico, fonte primária] No iPhone, o app que usa Face ID/Touch ID é avisado apenas se a autenticação deu certo ou não; não tem acesso ao Face ID, ao Touch ID nem aos dados biométricos do usuário. Logo, o desbloqueio por biometria do aparelho não faz a empresa tratar dado biométrico (dado sensível do art. 5º II da LGPD).
- FONTE: https://support.apple.com/guide/security/secc5227ff3c (Apple Platform Security, publicado em 19/12/2024 (fonte anterior a 2026, ainda vigente))
- FAZER: Dizer isso na política de privacidade e na resposta ao questionário das lojas: o app não coleta biometria.

### A22 [informativo]
- [Fato técnico, fonte primária] No Android, a biometria passa pelo BiometricPrompt, uma caixa de diálogo do sistema; o app recebe só o resultado (sucesso, falha, erro) e, opcionalmente, um objeto criptográfico. A documentação não traz uma frase de privacidade tão direta quanto a da Apple.
- FONTE: https://developer.android.com/identity/sign-in/biometric-auth (Android Developers, sem data visível; consultada em 12/12/2026)
- FAZER: Mesma declaração da A21.

### A23 [exige_acao]
- [Obrigação legal + interpretação] Localização não está na lista de dados sensíveis do art. 5º II da LGPD, mas é dado pessoal e segue o princípio da necessidade (art. 6º III): coletar o mínimo para a finalidade. Minha leitura: a localização deve ser lida só no instante da batida do ponto, nunca em segundo plano, e isso precisa constar da política e do aviso aos empregados.
- FONTE: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm (Lei 13.709/2018, texto compilado; consultado em 12/12/2026)
- FAZER: Pedir ao desenvolvedor permissão de localização só 'durante o uso' e só na tela do ponto; registrar a finalidade no termo que o empregado já aceita.

### A24 [informativo]
- [Obrigação legal] Sanções da LGPD (art. 52): advertência, multa simples de até 2% do faturamento no Brasil limitada a R$ 50 milhões por infração, publicização, bloqueio e eliminação de dados. Incidente de segurança relevante deve ser comunicado à ANPD e aos titulares (art. 48).
- FONTE: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm (Lei 13.709/2018, texto compilado; consultado em 12/12/2026)

### A25 [informativo]
- [Obrigação legal] A Portaria MTP 671/2021 (art. 75) só admite três tipos de registrador eletrônico de ponto: REP-C (relógio), REP-A (alternativo, por acordo ou convenção coletiva) e REP-P (programa). Os 'coletores de marcações' podem ser equipamentos, dispositivos ou programas, e o Ministério do Trabalho cita expressamente a 'marcação de ponto mobile' como REP-P. Conclusão minha: trocar o navegador pelo app muda o coletor, não o enquadramento; a obrigação já existe hoje para o ponto no sistema web.
- FONTE: https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/inspecao-do-trabalho/fiscalizacao-do-trabalho/rep (Página do MTE atualizada em 31/07/2026; texto da portaria lido em transcrição secundária (normaslegais.com.br))
- FAZER: Tratar a regularização do ponto como frente separada do app; ela não bloqueia a publicação nas lojas.

### A26 [exige_acao]
- [Obrigação legal] O REP-P não precisa de homologação nem cadastro no Ministério do Trabalho: precisa apenas de certificado de registro de programa de computador no INPI (art. 91 da Portaria 671; resposta 12 do Perguntas e Respostas do MTE). Isso é registro de SOFTWARE, diferente de registro de marca. REP-P dispensa acordo coletivo, mas tem de cumprir os requisitos técnicos do Anexo IX.
- FONTE: https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/inspecao-do-trabalho/fiscalizacao-do-trabalho/Perguntas%20e%20Respostas%20REP (MTE, Perguntas e Respostas REP, atualizado em 28/04/2025 (fonte de 2025, ainda a mais recente achada))
- FAZER: Se o ponto próprio for mantido como registro oficial de jornada: registrar o programa no INPI (e-Software) em nome da empresa.

### A27 [exige_acao]
- [Obrigação legal] O empregador só pode usar sistema de ponto eletrônico se possuir o Atestado Técnico e Termo de Responsabilidade emitido pelo desenvolvedor (art. 89 §4º), assinado com certificado digital pelos responsáveis legal e técnico. O AFD e os comprovantes de ponto devem ser assinados com o certificado digital da empresa desenvolvedora, 'mesmo que essa empresa também seja usuária do próprio REP' (resposta 44).
- FONTE: https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/inspecao-do-trabalho/fiscalizacao-do-trabalho/Perguntas%20e%20Respostas%20REP (MTE, Perguntas e Respostas REP, atualizado em 28/04/2025)
- FAZER: Ter e-CNPJ (A1 ou A3) e emitir o atestado no modelo da portaria; conferir com o contador/advogado trabalhista.

### A28 [exige_acao]
- [Obrigação legal] O art. 74 da Portaria 671 proíbe, no sistema de ponto: restringir o horário da marcação, marcar automaticamente por horário predeterminado ou contratual, exigir autorização prévia para marcar sobrejornada e permitir alterar os dados registrados. O sistema deve dar ao trabalhador o comprovante de cada marcação (pode ser eletrônico, com acesso aos das últimas 48 horas) e gerar AFD, AEJ e espelho de ponto para a fiscalização.
- FONTE: https://www.normaslegais.com.br/legislacao/portaria-mtp-671-2021.htm (Portaria MTP 671, de 08/11/2021, em transcrição secundária (PDFs compilados do gov.br fora do ar); confirmada em parte pelo Perguntas e Respostas do MTE (28/04/2025))
- FAZER: No app, a batida fora do horário ou fora do local pode pedir motivo, mas não pode ser bloqueada. Conferir se o ponto atual já entrega comprovante e AFD.

### A29 [informativo]
- [Obrigação legal, fonte secundária] Pela CLT art. 74 §2º (redação da Lei 13.874/2019), a anotação de entrada e saída é obrigatória para estabelecimento com mais de 20 trabalhadores, em registro manual, mecânico ou eletrônico. Com cerca de 20 empregados, a empresa está no limite; se optar pelo eletrônico, tem de seguir a Portaria 671.
- FONTE: https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/inspecao-do-trabalho/fiscalizacao-do-trabalho/rep (Página do MTE (31/07/2026) remete à CLT; o texto do art. 74 §2º não foi aberto no Planalto nesta pesquisa)
- FAZER: Perguntar ao contador quantos empregados registrados há por estabelecimento.

### A30 [informativo]
- [Obrigação legal] O ECA Digital (Lei 15.211/2025) está em vigor desde 17/03/2026 (art. 41-A, redação da Lei 15.352/2026). Vale para produto ou serviço de tecnologia 'direcionado a crianças e adolescentes' ou 'de acesso provável por eles'. Sanções (art. 35): advertência, multa de até 10% do faturamento do grupo no Brasil ou por usuário, limitada a R$ 50 milhões por infração, suspensão e proibição.
- FONTE: https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/l15211.htm (Lei 15.211, de 17/09/2025, texto compilado com a Lei 15.352, de 25/02/2026)

### A31 [exige_acao]
- [Orientação oficial] Segundo o guia da ANPD, os três requisitos de 'acesso provável' (probabilidade de uso e atratividade; facilidade de acesso e uso; grau significativo de risco) são cumulativos: com um ou dois presentes, o serviço não se caracteriza. A presunção de acesso provável cobre redes sociais, lojas de apps, sistemas operacionais, serviços com controle editorial, jogos, conteúdo adulto, IA generativa e comércio de produtos proibidos; sistema corporativo/profissional fechado não está na lista, e o guia admite tratamento diferenciado para plataforma 'estritamente profissional' e aplicações corporativas de grupo delimitado. Mas a autoavaliação do fornecedor não vincula a ANPD.
- FONTE: https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia-fornecedores-de-produtos-ou-servicos-de-tecnologia-da-informacao.pdf (ANPD, Guia orientativo, Versão 1.0, outubro/2026 (p. 9, 16, 29-34, 68-69))
- FAZER: Fazer e guardar por escrito o 'Teste de acesso provável' (Anexo III do guia): acesso só por login aprovado pela empresa, usuários adultos, sem conteúdo ou publicidade para menores. Manter no Portal a exigência de maioridade no cadastro.

### A32 [informativo]
- [Obrigação legal das lojas] O art. 12 do ECA Digital obriga lojas de apps e sistemas operacionais a aferir idade, oferecer supervisão parental e entregar aos apps um 'sinal de idade' por API; o art. 14 obriga os apps dentro do escopo a receber essa informação. A Apple oferece a Declared Age Range API e exige seu uso 'nas regiões onde é exigido por lei'; o Google informa que a Play Age Signals API devolve a idade de forma obrigatória no Brasil a partir de janeiro de 2027. As duas empresas dizem que cabe ao desenvolvedor decidir como a lei se aplica ao seu app.
- FONTE: https://developer.android.com/distribute/age-appropriate-experiences/regional-protections (Android Developers, 2026; Apple developer.apple.com/br/support/age-assurance/ (2026); Lei 15.211/2025)
- FAZER: Se o teste da A31 concluir que o app está fora do escopo, não é preciso integrar as APIs de idade; registrar essa decisão. Reavaliar se o app passar a ter área aberta ao público.

### A33 [informativo]
- [Brasil 2026] Desde 24/02/2026 a Apple bloqueia no Brasil o download de apps classificados como 18+ para quem não foi confirmado como adulto; o Google Play bloqueia ou filtra apps 18+ para usuários identificados como menores no Brasil. A classificação é informativa; a aferição de idade é que restringe.
- FONTE: https://developer.apple.com/news/?id=f5zj08ey (Apple Developer News, 24/02/2026; Google Play Console Help answer/6223646)
- FAZER: Responder o questionário pelo conteúdo real do app (sem conteúdo adulto); não marcar 18+ só porque os usuários são adultos, para não criar barreira de download à equipe.

### A34 [exige_acao]
- [Obrigação legal + exigência de loja] A Classificação Indicativa vale para todos os aplicativos desde 2015 (faixas livre, 6, 10, 12, 14, 16 e 18) e, com a Portaria MJSP nº 1.048/2025, passou a considerar também a interatividade (contato entre usuários, compras, IA), não só o conteúdo. No Google Play ela sai do questionário IARC do Play Console. Na App Store ela sai do questionário de classificação etária da Apple, que mostra no Brasil uma classificação regional própria (autoclassificada) e a substitui pela oficial se o Ministério da Justiça emitir uma.
- FONTE: https://www.gov.br/anpd/pt-br/assuntos/eca-digital/perguntas_respostas_eca_digital_30072026.pdf (ANPD/MJSP/Secom, Perguntas e respostas, atualizado em 30/07/2026; Apple, 'Age ratings values and definitions' (2026); Agência Gov, 15/10/2025)
- FAZER: Preencher os dois questionários com o desenvolvedor, declarando mensagens/chat e uso de localização. Na Apple, chat e localização compartilhada podem elevar a faixa regional do Brasil (12 ou 16), o que não impede adultos de baixar.

### A35 [informativo]
- [Calendário regulatório] A ANPD dividiu a fiscalização do ECA Digital em etapas: de março/2026, monitoramento com prioridade para lojas de apps e sistemas operacionais; de agosto a novembro/2026, orientações definitivas e adaptação; a partir de janeiro/2027, fiscalização focada em aferição de idade. O monitoramento não impede fiscalização a qualquer tempo.
- FONTE: https://www.gov.br/anpd/pt-br/assuntos/eca-digital/eca-digital-english (ANPD, página do ECA Digital, 2026; consultada em 12/12/2026)

### A36 [exige_acao]
- [Sem obrigação] Nenhuma das lojas pede registro de marca no INPI para publicar. O que as lojas exigem é não usar marca alheia: a Apple manda escolher nome único de até 30 caracteres (2.3.7), proíbe usar marca, ícone ou nome de produto de terceiro sem permissão (4.1 c e 5.2.1) e pode remover o app; no Google, o que é único é o nome do pacote, que o Play Console recusa se já existir.
- FONTE: https://developer.apple.com/app-store/review/guidelines/ (App Review Guidelines, sem data na página; consultada em 12/12/2026; Android developer verification guides (2026) para o nome do pacote)
- FAZER: Escolher o nome do app e conferir se já existe app com nome igual ou parecido nas duas lojas e marca registrada na mesma classe no INPI. O nome do pacote (identificador técnico) não muda depois de publicado: decidir com cuidado.

### A37 [informativo]
- [Recomendação] O registro de marca no INPI dá ao titular uso exclusivo em todo o território nacional no seu ramo de atividade, vale 10 anos e é renovável; a busca prévia não é obrigatória, mas o INPI a aconselha. Serve para se defender se alguém publicar app com o mesmo nome ou contestar o seu; não é condição para publicar.
- FONTE: https://www.gov.br/inpi/pt-br/servicos/perguntas-frequentes/marcas (INPI, Perguntas frequentes de marcas, atualizado em 19/05/2024 (fonte antiga; valores não constam))
- FAZER: Se a marca da empresa ainda não estiver registrada, considerar o depósito; não segurar o app por causa disso.

## Passos do dono

1. Conferir a razão social e o endereço exatos da empresa no cartão CNPJ e anotar como estão escritos (vão ser repetidos, letra por letra, no D-U-N-S, na Apple e no Google).
   - onde: Comprovante de Inscrição e de Situação Cadastral da Receita Federal: https://solucoes.receita.fazenda.gov.br/servicos/cnpjreva/cnpjreva_solicitacao.asp
   - custo: Gratuito
   - prazo: Na hora
   - antes: Número do CNPJ. Se o endereço do CNPJ estiver desatualizado, corrigir antes de pedir o D-U-N-S.
2. Garantir que existe um e-mail de trabalho no domínio da empresa em nome do sócio-administrador e que o site institucional público está no ar nesse mesmo domínio.
   - onde: Painel do provedor de e-mail e do domínio da empresa
   - custo: Sem custo novo se o domínio e o e-mail já existem
   - prazo: Na hora
   - antes: Acesso ao DNS do domínio (o Google vai pedir verificação do site).
3. Criar (ou ajustar) a Apple Account do sócio-administrador com o e-mail corporativo e ligar a autenticação de dois fatores.
   - onde: https://account.apple.com/
   - custo: Gratuito
   - prazo: 10 minutos
   - antes: E-mail corporativo e um número de celular para o código de dois fatores.
4. Consultar se a empresa já tem D-U-N-S e, se não tiver, pedir o número gratuito pela própria ferramenta da Apple, usando a razão social (não o nome fantasia). Guardar o número de 9 dígitos: ele serve para a Apple e para o Google.
   - onde: https://developer.apple.com/enroll/duns-lookup/ (alternativa direta no Brasil: https://pt.cialdnb.com/duns-number, telefone +55 11 4933-7500)
   - custo: Gratuito. A versão 'agilizada' da CIAL D&B (24 a 48 h) é paga e o preço não é publicado.
   - prazo: Apple informa até 5 dias úteis + 2 dias úteis para o dado chegar à Apple; CIAL e Google falam em até 30 dias. Planejar 30 dias.
   - antes: Login com a Apple Account; cartão CNPJ e contrato social à mão; endereço da sede, telefone e e-mail de trabalho.
5. Publicar a política de privacidade em português, cobrindo o app (dados coletados, finalidade, base legal, localização só na batida do ponto, biometria que não sai do aparelho, compartilhamento, guarda, direitos e contato), e indicar o encarregado ou o canal de privacidade.
   - onde: Uma página pública no site da empresa (o endereço dessa página será informado nas duas lojas)
   - custo: Sem taxa; custo de advogado se quiser revisão
   - prazo: Poucos dias; pode correr em paralelo com o D-U-N-S
   - antes: Texto redigido com o desenvolvedor a partir do que o app realmente coleta.
6. Inscrever a empresa no Apple Developer Program como organização, informando o D-U-N-S, e aguardar o e-mail da Apple antes de pagar.
   - onde: https://developer.apple.com/programs/enroll/ (ou o app Apple Developer no Mac/iPhone)
   - custo: US$ 99 por ano, cobrado em moeda local; o valor em reais aparece na tela de inscrição
   - prazo: A Apple não publica prazo de verificação; contar de alguns dias a poucas semanas. Pode haver ligação ou pedido de documentos.
   - antes: D-U-N-S emitido e já visível para a Apple; Apple Account com dois fatores; e-mail e site no domínio da empresa; cartão de crédito internacional; quem inscreve tem poder legal de assinar pela empresa.
7. Criar a conta do Google Play Console como organização, pagar a taxa e concluir as verificações (identidade, documento da empresa, site, e-mail e telefone por código, aparelho Android).
   - onde: https://play.google.com/console/signup
   - custo: US$ 25, uma única vez, em cartão de crédito ou débito não pré-pago
   - prazo: Cadastro em 1 hora; a verificação de documentos leva alguns dias (o Google não promete prazo)
   - antes: D-U-N-S; conta Google da empresa; documento com foto do sócio; documento oficial da empresa; site verificado no Google Search Console; um celular Android com o app Play Console; e-mail e telefone da empresa que possam ficar públicos.
8. Aceitar o contrato de licença vigente da Apple e NÃO iniciar o contrato de apps pagos (o app é gratuito e não vende conteúdo digital).
   - onde: https://appstoreconnect.apple.com/ , seção Negócios/Contratos (Agreements)
   - custo: Gratuito
   - prazo: 5 minutos
   - antes: Inscrição da Apple aprovada; só o titular da conta (Account Holder) pode aceitar.
9. Dar acesso ao desenvolvedor sem entregar a senha: convidar o usuário dele nas duas contas, com perfil de administrador ou de gerente de apps.
   - onde: App Store Connect > Usuários e Acesso (https://appstoreconnect.apple.com/access/users) e Play Console > Usuários e permissões
   - custo: Gratuito
   - prazo: 10 minutos
   - antes: Contas aprovadas. A senha e os códigos de verificação continuam só com o dono.
10. Decidir com o desenvolvedor como o Portal vai atender à exclusão de conta exigida pela Apple (botão 'Excluir minha conta' no app, ou cadastro fora do app) e autorizar uma conta de demonstração para os revisores das lojas.
   - onde: Decisão interna; a conta de demonstração é informada no App Store Connect (Informações para a revisão) e no Play Console (Conteúdo do app > Acesso ao app)
   - custo: Sem taxa
   - prazo: Antes do primeiro envio para revisão
   - antes: Definir o que a empresa precisa guardar por obrigação fiscal/contábil mesmo após a exclusão.
11. Registrar por escrito o 'Teste de acesso provável' do ECA Digital (por que o app, fechado a empregados e artistas adultos aprovados, não é de acesso provável por crianças e adolescentes) e guardar o documento.
   - onde: Documento interno, seguindo o Anexo III do guia da ANPD: https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia-fornecedores-de-produtos-ou-servicos-de-tecnologia-da-informacao.pdf
   - custo: Gratuito
   - prazo: 1 a 2 horas
   - antes: Confirmar que o cadastro do Portal exige maioridade.
12. Responder, junto com o desenvolvedor, os questionários de classificação etária e as declarações de privacidade/segurança de dados das duas lojas, pelo conteúdo real do app.
   - onde: App Store Connect (Classificação etária e Privacidade do app) e Play Console (Conteúdo do app: classificação IARC, Segurança dos dados, Público-alvo)
   - custo: Gratuito
   - prazo: 1 a 2 horas, na véspera do primeiro envio
   - antes: Política de privacidade publicada; lista do que o app coleta.
13. Regularizar o ponto eletrônico com o contador ou advogado trabalhista: confirmar se a empresa é obrigada (mais de 20 trabalhadores por estabelecimento) e, mantendo o ponto próprio, registrar o programa no INPI, emitir o Atestado Técnico e Termo de Responsabilidade e conferir comprovante, AFD e AEJ assinados com certificado digital.
   - onde: Registro de programa de computador no INPI: https://www.gov.br/inpi/pt-br/servicos/programas-de-computador ; orientações do Ministério do Trabalho: https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/inspecao-do-trabalho/fiscalizacao-do-trabalho/rep
   - custo: Taxa do INPI conforme a tabela de retribuições (valor não confirmado nesta pesquisa); certificado digital e-CNPJ se a empresa ainda não tiver
   - prazo: Não bloqueia a publicação do app; tratar em paralelo
   - antes: Cadastro no sistema do INPI; e-CNPJ A1 ou A3; a obrigação já existe hoje para o ponto no navegador.
14. Escolher o nome do app e conferir conflito: buscar o nome nas duas lojas e na base de marcas do INPI; se a marca da empresa não estiver registrada, avaliar o depósito (opcional).
   - onde: App Store e Google Play (busca pelo nome) e busca de marcas do INPI: https://busca.inpi.gov.br/pePI/
   - custo: Busca gratuita; depósito de marca conforme a tabela do INPI (valor não confirmado nesta pesquisa)
   - prazo: Busca: 30 minutos. Registro de marca: processo longo, não segura o app.
   - antes: Nenhum.

## Incertezas

- Valor do Apple Developer Program em reais em 2026: a Apple só publica 'US$ 99 em moeda local onde disponível'; o valor em R$ aparece apenas na tela de inscrição.
- Não achei frase oficial dizendo que o mesmo D-U-N-S serve para Apple e Google; é inferência (as duas pedem o número D&B da mesma pessoa jurídica) e consta em guia de terceiro.
- D-U-N-S no Brasil: divergência de prazo entre a Apple (até 5 dias úteis) e a CIAL D&B/Google (até 30 dias); a CIAL não publica lista de documentos nem o preço do serviço agilizado.
- Prazo de verificação da organização pela Apple e pelo Google: nenhuma das duas publica prazo.
- A página do Google sobre o teste fechado (12 testadores, 14 dias) só fala de conta pessoal; a dispensa da conta de organização não está escrita ali.
- Se o CNPJ aparece publicamente no Google Play: não consta entre os dados exibidos, mas não há frase dizendo que não é exibido. Na App Store aparece o nome legal do vendedor; não achei regra específica do Brasil sobre exibição de endereço.
- Exclusão de conta: confirmei a regra da Apple (5.1.1 v). A regra equivalente do Google Play (exclusão de conta no app e por link na web) não foi aberta em fonte primária nesta pesquisa. Também não está claro se contas internas criadas pela empresa para empregados contam como 'criação de conta' para a Apple.
- Portaria MTP 671/2021: os PDFs compilados no gov.br e o DOU estavam fora do ar; li os artigos 73 a 93 em transcrição secundária, confirmada só em parte pelo Perguntas e Respostas oficial (atualizado em 28/04/2025). Vale conferir se houve alteração em 2026.
- O Ministério do Trabalho não trata de geolocalização na batida do ponto; se cerca geográfica que impede a marcação fere o art. 74 é interpretação, não texto.
- CLT art. 74 §2º (mais de 20 trabalhadores) e as Resoluções CD/ANPD 2/2022 e 18/2024 foram lidas em cópias secundárias, não no Planalto/DOU.
- Decreto 12.880/2026 (regulamento do ECA Digital) só foi lido pelas citações do guia da ANPD.
- Classificação Indicativa na App Store: a página da Apple mostra as faixas do Brasil em imagens; não consegui confirmar o texto exato de quais recursos (chat, localização) levam a 12 ou 16, nem se o desenvolvedor tem alguma obrigação direta perante o Ministério da Justiça além do questionário da loja.
- Declared Age Range API da Apple no Brasil: há relatos em fórum de que a elegibilidade retorna falso; sem resposta oficial. O Google fala em sinal de idade 'obrigatório a partir de janeiro de 2027', mas já devolve sinais no Brasil desde 17/03/2026; o alcance exato de 'obrigatório' não ficou claro.
- Taxas do INPI (registro de programa de computador e de marca) e prazo de expedição: as páginas abertas só remetem à tabela de retribuições; valores não confirmados.
- Processo de disputa de nome de app na Apple (App Name Dispute) e a política de falsificação de identidade do Google Play não foram abertos em fonte primária; só as diretrizes 2.3.7, 4.1(c) e 5.2.1 da Apple.
- Os endereços da consulta de CNPJ da Receita, da busca de marcas do INPI (pePI) e de account.apple.com foram citados de conhecimento prévio e não abertos nesta pesquisa.

