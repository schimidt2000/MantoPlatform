# ler_dados-e-privacidade

## Resumo

Leitura feita em C:/tmp/mp386 (HEAD d3e9125a, árvore limpa, disco = HEAD). Nada editado, nada executado do projeto.

O que o código mostra, em uma frase por ponto:
1) O sistema guarda bastante dado pessoal e parte dele é sensível: do ARTISTA (nome, CPF, RG, foto do documento, CNH, nascimento, raça/cor, gênero, medidas, PIX, fotos, placa do carro), da EQUIPE (nome, e-mail, nascimento, foto, PIX, salário, localização precisa na batida do ponto, atestado médico, endereço de push do aparelho), de CLIENTES (nome, telefone, e-mail, CPF/CNPJ, endereço, mensagens/áudios/fotos do WhatsApp) e de CRIANÇAS (primeiro nome + nascimento com aceite; nome/idade/dicas na loja; nome/idade do aniversariante no formulário).
2) Não há NENHUM SDK de analytics, pixel ou relatório de erro no app interno nem no portal. O pixel da Meta existe só no bundle público (loja), atrás de aceite de cookies.
3) A política de privacidade publicada (https://app.mantoproducoes.com.br/privacidade, feature 354) cobre só o atendimento à cliente; a loja tem aviso próprio. Nenhuma das duas cobre artista, equipe, localização do ponto, push ou o app. O termo do portal é de consentimento/uso de imagem, sem versão e sem falar de tratamento de dados.
4) Não existe excluir conta: nem tela nem endpoint no portal; não existe endpoint para excluir talento ativo (só rejeitar cadastro pendente); excluir usuário da equipe é só do Superadmin e é barrado por histórico (o caminho indicado é desativar). Não há anonimização nem fluxo de pedido LGPD (pedido é pelo WhatsApp, trabalho manual, dívida 236).
5) Conta do artista nasce no formulário público /cadastro (talento pendente) e o portal NÃO confere aprovação: quem se cadastrou já consegue fazer "Primeiro acesso". Conta da equipe só o Superadmin cria.
6) Não há conta, papel, seed nem modo de demonstração; não há staging. Um revisor de loja só entraria com conta real em produção, vendo dado real.

Lacunas que barram ou arriscam a publicação: (a) sem excluir conta no app para o artista; (b) política de privacidade que não cobre o app nem artista/equipe e não tem link dentro das SPAs; (c) sem conta de demonstração com dados fictícios; (d) cadastro público coleta CPF/RG/raça/documento sem aviso de privacidade; (e) possível artista menor de idade sem nenhuma regra no código; (f) push atual é Web Push só da equipe (o modelo não aceita token nativo nem artista). As regras de loja citadas nas implicações são conhecimento geral meu, não saíram do repositório: conferir no texto vigente da Apple e do Google antes de fechar a spec.

## Achados (23)

### Tabela de dados — ARTISTA (Talent)
- FATO: Colunas pessoais do artista: nome completo e artístico, telefone, e-mail, nascimento, idiomas, raça/cor, gênero, altura e manequins/sapato, passaporte/visto, RG, CPF (único, opcional para estrangeiro), chave PIX (principal, secundária, tipo), foto de rosto e corpo, arquivo e validade da CNH, foto do documento, carro (marca/modelo/ano/placa), 'como nos conheceu', anotações internas e nível de alerta (nunca vão ao portal), hash de senha, token de reset, data do aceite do termo. NÃO há coluna de endereço do artista. Para quê: escalar em evento, figurino (medidas), pagar cachê (PIX), portaria/identificação (documento), login no portal.
- EVID: app/models.py:133-222 (Talent); campos sensíveis redigidos para quem não é CASTING/SUPERADMIN em app/talents/talent_ops.py:20-38; perfil devolvido ao próprio artista em app/talent_portal/portal_ops.py:760-808; campos que o artista edita em portal_ops.py:32-56
- IMPL: Rótulos de loja (mapeamento proposto, conferir nos formulários): Contato (nome, e-mail, telefone); Informação sensível (raça/cor); Financeiro (PIX, cachê); Conteúdo do usuário (fotos); Outros dados (CPF/RG/documento, nascimento, gênero, medidas, placa); Identificador (ID da conta). Tudo ligado à identidade, finalidade 'funcionalidade do app'.

### Tabela de dados — onde ficam os arquivos do artista
- FATO: Fotos de rosto/corpo e fotos de portfólio vão para uploads/talent_photos; foto do documento e CNH vão para uploads/talent_docs. talent_docs só abre para CASTING e SUPERADMIN; talent_photos abre para qualquer usuário logado da equipe. Em produção os uploads ficam no disco persistente do manto-backend (Render, região Oregon/EUA); USE_S3 nasce false.
- EVID: app/cadastro/cadastro_ops.py:225-228; app/talent_portal/portal_ops.py:699, 736, 911; app/__init__.py:99-104 e 122-124; app/models.py:1144-1157 (TalentMedia); render.yaml:21 e 48-50; app/config.py:547
- IMPL: A política precisa dizer que os dados ficam hospedados nos EUA (a /privacidade atual já diz isso para clientes). Nas lojas: 'dados criptografados em trânsito' = sim (HTTPS); criptografia em repouso do disco não foi verificada no código.

### Tabela de dados — EQUIPE (User)
- FATO: Usuário da equipe guarda: e-mail, nome, hash de senha, nascimento, foto de perfil (uploads/profiles), chave PIX e tipo, data de admissão, dias de férias, data em que leu o aviso de localização, preferência de lembrete do ponto, vínculo opcional com a ficha de artista da mesma pessoa (talent_id). NÃO há telefone, CPF nem endereço do usuário. Em tabelas ligadas: histórico de salário e pagamentos, comissões, jornada, ponto, ausências, férias.
- EVID: app/models.py:65-97 (User); foto em app/auth/routes.py:122-144; salário em app/models.py:1319 e 1387; RH em app/models.py:5547-5830
- IMPL: Rótulos: Contato (nome, e-mail), Financeiro (PIX, salário), Outros (nascimento), Conteúdo (foto). Uma mesma pessoa pode ter as duas contas (User.talent_id): o app de 'Sistema ou Portal' precisa tratar exclusão/saída das duas separadamente.

### Localização — ponto digital (só equipe)
- FATO: O ponto grava latitude e longitude (Numeric 9,6 = ~0,1 m de resolução), precisão em metros informada pelo aparelho e distância até o alvo, tanto na batida aceita (ponto_marcacoes) quanto na tentativa recusada (ponto_tentativas). A leitura é única, dentro do toque de bater, com enableHighAccuracy: true, maximumAge 0 e sem watchPosition (nunca em segundo plano). O servidor decide: sem posição → imprecisa (precisão > raio) → fora do local (distância > raio); raios padrão 300 m (sede) e 500 m (evento). Antes da primeira batida a pessoa vê um aviso e a ciência fica em users.ponto_ciencia_em. Quem vê: a própria pessoa e o RH (hoje = Superadmin real). Só bate ponto quem está ativo, com acesso e jornada vigente. Não encontrei rotina de expurgo para marcações/tentativas (procurei retenção/expurgo em app/: nada no RH além da dívida 272 dos lembretes).
- EVID: app/models.py:5657-5660 e 5700-5703; app/rh/ponto_ops.py:197-224, 227-238, 272-319, 414-417, 169-174; frontend/apps/internal/src/lib/geolocalizacao.ts:4-7 e 44-52; frontend/apps/internal/src/components/Ponto/AvisoDeLocalizacao.tsx:20-28; app/rh/constantes.py:69-70; app/rh/acesso.py:13-32; docs/05_DIVIDA_TECNICA.md:1146
- IMPL: Nas lojas: 'Localização precisa', ligada à identidade, coletada só em uso (primeiro plano), finalidade funcionalidade. iOS precisa de NSLocationWhenInUseUsageDescription; Android de ACCESS_FINE_LOCATION, sem localização em segundo plano (evita a declaração especial do Google). O texto do aviso já existe e serve de base para a frase de permissão. O artista (portal) não tem localização nenhuma.

### Dado de saúde — atestado (só equipe)
- FATO: Ausência do tipo 'atestado' guarda motivo em texto e anexos em uploads/atestados. O anexo só abre para o dono da ausência e para quem gere o RH; qualquer outro recebe 404.
- EVID: app/models.py:5733-5794 (Ausencia, AusenciaAnexo); app/__init__.py:110-113 e 153-178; app/rh/ausencia_ops.py:3 e 112
- IMPL: Declarar 'Saúde' (Apple: Health/Sensitive; Google: Health info) para o lado Sistema. É dado sensível pela LGPD: a política do app tem de citar.

### Tabela de dados — CLIENTES e CRM (vistos pela equipe no app)
- FATO: Ficha da cliente: nome, telefone (chave), e-mail, empresa, CPF, CNPJ, endereço, tags/funil/UTM/anúncio de origem, notas, aceite de novidades com versão. Conversas: telefone ou @ do Instagram, nome do perfil, texto das mensagens, item cru do webhook em JSON, mídias (foto, áudio, arquivo) em pasta própria fora de uploads (instance/conversas_midia, só sai por GET /api/conversas/midia/<id>), notas internas. Outros: signatário do contrato ClickSign (nome, telefone, e-mail), nome do pagador de PIX lido do e-mail do banco, recado da tag NFC, respostas do formulário de pré-contrato (JSON completo). A equipe também grava áudio pelo microfone no atendimento (getUserMedia).
- EVID: app/models.py:2405-2483 (Client), 5178-5251 (Conversa), 5454-5538 (ConversaMensagem/ConversaMidia), 2620-2657 (FormResponse), 2772-2774 (ClicksignDocumento), 5117 (PixRecebido.pagador_nome), 3660-3661 (NfcTagMessage); app/config.py:522-525; frontend/apps/internal/src/components/conversas/GravadorDeAudio.tsx:75-76
- IMPL: iOS precisa de NSMicrophoneUsageDescription (áudio no CRM) e das frases de câmera/fotos (uploads). Ponto a decidir nos rótulos: esses dados são de terceiros (clientes), não do usuário do app; a declaração de 'Mensagens'/'Áudio' vale ao menos para o que a equipe envia pelo app.

### Dados de CRIANÇAS
- FATO: Três lugares: (1) cliente_criancas — primeiro nome e data de nascimento, só existe com aceite da responsável (um por criança), remover apaga a linha; (2) loja de conversas — virtual_orders.child_name, child_age, behavior_notes, 'nunca saem da loja' e só abrem com validação dupla; (3) formulário de pré-contrato — nome e idade do aniversariante dentro do JSON da resposta. Nenhum desses dados é coletado DE crianças: quem informa é a responsável ou a equipe. Prazo de guarda do dado da criança está em aberto (parecer jurídico pendente, dívida 225).
- EVID: app/models.py:2566-2589 (ClienteCrianca), 4429-4436 (VirtualOrder); app/formularios/pre_evento_ops.py:48-49; app/calendar/frente_ops.py:42-43; docs/05_DIVIDA_TECNICA.md:953
- IMPL: O app não é dirigido a crianças: classificação etária comum e fora da categoria infantil. A política do app deve dizer que a equipe trata dados de crianças informados pelos responsáveis.

### Artistas menores de idade
- FATO: O cadastro público exige data de nascimento mas não valida idade mínima, nem no backend nem no formulário; o artista também pode editar a própria data de nascimento no portal. Não há campo de responsável legal nem cláusula de idade no termo do portal. Procurei 'menor de idade', 'maior de idade', 'responsável legal', '18 anos', is_minor em app/ e frontend/apps: zero ocorrências. Não consultei o banco, então não sei se existem menores cadastrados hoje.
- EVID: app/cadastro/cadastro_ops.py:156 e 181-182 (só obrigatoriedade); frontend/apps/public/src/lib/cadastro.ts:120; app/talent_portal/portal_ops.py:56 (birth_date editável); frontend/apps/portal/src/lib/termsContent.ts:25-117
- IMPL: Se houver artista menor, a declaração de faixa etária do app e o consentimento (LGPD art. 14) mudam. Mínimo: decidir a regra (aceita menor? com responsável?) e, se não aceita, travar idade no cadastro.

### Identificadores de aparelho e push
- FATO: O único identificador de aparelho guardado é o da assinatura Web Push: endpoint (único), chaves p256dh e auth e o User-Agent do navegador (coluna navegador). É só da EQUIPE (user_id obrigatório, FK users) e só para quem atende Conversas ou bate ponto. O registro recusa endpoint que não seja de fcm.googleapis.com, Mozilla, Windows ou push.apple.com e exige chaves no formato Web Push. O artista não tem push nenhum. Não há IDFA/Android ID nem fingerprint no interno/portal.
- EVID: app/models.py:5261-5280; app/api/push.py:1-9, 26-29, 47-58; app/push/push_ops.py:91-120, 128-134, 160-165; app/push/constantes.py:14-19; frontend/apps/internal/src/lib/avisos.ts:106-117
- IMPL: Push nativo (token APNs/FCM) não cabe no modelo atual e push para artista exige mudança de schema (dono do aparelho hoje é só User). Nos rótulos: 'ID do dispositivo' ligado à identidade, finalidade funcionalidade.

### Logs de auditoria
- FATO: AuditLog e EventLog guardam nome e papel de quem agiu, entidade, ação e detalhe em texto. NÃO guardam IP nem User-Agent. IP só aparece como chave do limitador de requisições e, na loja pública, como insumo de um hash com sal (nunca gravado cru).
- EVID: app/models.py:912-944; app/api_utils.py:108-126; app/marketing/virtuais_ops.py:770-783
- IMPL: Não há 'histórico de navegação' nem 'diagnóstico' a declarar pelo lado do servidor.

### Rastreamento e analytics no INTERNO e no PORTAL
- FATO: Nenhum. Os index.html do interno e do portal só têm o script inline de tema; não carregam script externo nem fonte externa. Procurei fbq, gtag, dataLayer, sentry, hotjar, googletagmanager, clarity, posthog, mixpanel em frontend/apps e frontend/packages, nos package.json e nos requirements*.txt: as únicas ocorrências são o pixel da Meta em frontend/apps/public/src/lib/pixel.ts (loja pública), que só carrega depois do 'Aceitar' do aviso de cookies e sem dado pessoal. O index.html público carrega Google Fonts; interno e portal não.
- EVID: frontend/apps/internal/index.html:1-38; frontend/apps/portal/index.html:1-30; frontend/apps/public/index.html:8-13; frontend/apps/public/src/lib/pixel.ts:1-11 e 60-81
- IMPL: Pode declarar 'dados não usados para rastrear' e não precisa do pedido de rastreamento da Apple (ATT), desde que o app nunca abra páginas do bundle público (loja/catálogo) dentro do webview. Também não há relatório de falhas: se o Capacitor ganhar Crashlytics/Sentry, a declaração muda.

### Política de privacidade (feature 354)
- FATO: URL pública: https://app.mantoproducoes.com.br/privacidade, servida pelo bundle público como superfície de raiz; o endereço está gravado no cadastro do app na Meta e não pode ser renomeado. O texto declara que vale para o atendimento (conversas de WhatsApp/Instagram, orçamento, contrato, evento): cobre só a CLIENTE. Lista o que guarda, quem vê (comercial e administração), com quem divide (Meta, Render nos EUA, Google, ClickSign, meio de pagamento), retenção sem prazo automático e direitos exercidos pelo WhatsApp. 'Atualizado em 17 de novembro de 2026'. A loja tem aviso separado em /catalogo/v/privacidade. Parecer jurídico do texto segue pendente.
- EVID: specs/354-politica-de-privacidade/spec.md:16-30 e 40-42; frontend/apps/public/src/pages/PrivacidadePage.tsx:35-39, 71-101, 109-114, 127; frontend/server.js:328-334 e 784-789; frontend/apps/public/src/App.tsx:43-44 e 110; app/config.py:13; frontend/apps/public/src/pages/PrivacidadeLojaPage.tsx:8-15
- IMPL: Não serve como política do app: não fala de artista, equipe, localização do ponto, atestado, push, biometria nem exclusão de conta. As duas lojas exigem URL de política que cubra o que o app coleta.

### Política dentro do app
- FATO: Não há link para política de privacidade nem no portal nem no sistema interno. No portal, a busca por 'privacidade' não retorna nada; o Perfil só linka o termo. No interno, a única ocorrência da palavra é numa página de avaliação, sem relação com política.
- EVID: frontend/apps/portal/src/pages/PortalProfilePage.tsx:159-162; grep 'privacidade' em frontend/apps/portal/src (0 resultados) e em frontend/apps/internal/src (só AvaliacaoCastingPage.tsx)
- IMPL: Mínimo: link da política na tela de escolha/login do app e no Perfil do portal e num menu de conta do Sistema.

### Termo do Portal do Artista
- FATO: Existe um 'Termo de consentimento, responsabilidade e uso de imagem', com texto fixo no front (transcrição do Jinja antigo). O aceite é obrigatório antes de usar o portal (o texto precisa ser rolado até o fim) e grava só uma data em talents.terms_accepted_at; é idempotente. NÃO há versão do termo gravada. O conteúdo trata de prestação de serviço, conduta, pagamento e autorização de uso de imagem/voz; não trata de tratamento de dados pessoais. O artista relê em /termos pelo Perfil.
- EVID: frontend/apps/portal/src/lib/termsContent.ts:1-8, 16, 72-95; frontend/apps/portal/src/pages/PortalTermsPage.tsx:48-54 e 100-130; app/talent_portal/portal_account_ops.py:360-380; app/models.py:219; app/api/portal_auth.py:179-184; frontend/apps/portal/src/App.tsx:54
- IMPL: Texto novo de privacidade para o artista não deve reaproveitar esse aceite: o arquivo avisa que mudar o texto invalida a equivalência dos aceites antigos. Um aceite de política precisaria de coluna de versão.

### Exclusão de conta — ARTISTA
- FATO: O artista não consegue excluir nem pedir exclusão da conta no portal. As rotas /api/portal/* são: login, primeiro acesso, esqueci/redefinir/trocar senha, aceitar termo, sair, agenda, histórico, convites, figurino, perfil (ler/editar), fotos/documento, portfólio (inclusive apagar item de portfólio) e avaliações. Nenhuma de conta além de senha e termo. As telas do portal também não têm essa opção (o cabeçalho só tem 'Sair').
- EVID: lista de rotas em app/api/portal_auth.py:85-198, app/api/portal_profile.py:24-121, app/api/portal_agenda.py:18-55, app/api/portal_ratings.py:34-78, app/api/portal_figurino.py:31; app/talent_portal/portal_account_ops.py:1-11 (escopo do módulo); frontend/apps/portal/src/App.tsx:31-54; frontend/apps/portal/src/components/PortalShell.tsx:72-75
- IMPL: Lacuna de publicação. Regra de loja (conhecimento geral, conferir): app com criação de conta precisa oferecer início da exclusão dentro do app (Apple) e também um link web de pedido de exclusão (Google). Mínimo: botão 'Excluir minha conta' no Perfil do portal + endpoint + página web pública de pedido.

### Exclusão de talento pelo lado da equipe
- FATO: Só existe 'rejeitar' cadastro PENDENTE (POST /api/talents/<id>/reject), que apaga a linha do talento; talento ativo não tem endpoint de exclusão (as rotas de /api/talents são leitura, PATCH, aprovar, rejeitar, reset de senha, notas e foto). A rejeição não apaga os arquivos do disco (fotos, documento, CNH): a função só faz db.session.delete. No banco, escalações, avaliações e multa de cancelamento apontam para o talento sem ON DELETE, então talento com histórico não sairia por DELETE simples; alterações/diferenças de cachê e hora extra guardam o nome em cópia e soltam o vínculo (SET NULL). Não há status 'inativo' para talento (só pending/active). Não há anonimização em lugar nenhum (busca por 'anonimiz' em app/ e frontend: zero).
- EVID: app/api/talents_write.py:104-119; app/talents/talent_ops.py:335-347 (sem delete_file; delete_file só em 504 e 556, troca/remoção de foto); rotas em app/api/talents_read.py:28-143 e app/api/talents_write.py:30-214; FKs em app/models.py:632, 750-757, 801, 895, 1152, 2074, 3464-3465, 4747; status em app/models.py:162
- IMPL: Excluir conta de artista com histórico pede uma operação nova de anonimização (limpar CPF, RG, PIX, contato, fotos e documentos do disco; manter nome ou marcador nas linhas de cachê pago, que são registro financeiro). É decisão de arquitetura e de negócio; hoje não há nada a reaproveitar.

### Exclusão de usuário da EQUIPE
- FATO: Só o Superadmin exclui (DELETE /api/admin/users/<id>), nunca a si mesmo. A exclusão é barrada se o usuário tem comissões, orçamentos, gastos extras, vendas de eventos, cancelamentos ou qualquer registro de ponto/RH; a mensagem manda desativar ('Desmarque Usuário ativo'). Sem bloqueio, apaga pagamentos e histórico de salário, solta autorias e grava auditoria. Não apaga a foto de perfil do disco. No app interno em React não existe tela de perfil nem de trocar senha da equipe: essas duas telas só existem no Jinja legado (/auth/profile, /auth/change-password), e a troca obrigatória de senha só é cobrada no login Jinja.
- EVID: app/api/admin_users_write.py:255-271; app/admin/user_ops.py:41-51 e 417-470; app/auth/routes.py:58, 76-94, 97-157; busca por perfil/change-password em frontend/apps/internal/src (0 rotas); app/api/auth.py:72-87
- IMPL: Para a equipe, 'excluir conta' na prática é desativar + pedido ao administrador. O Sistema não tem hoje uma tela de conta onde pôr isso nem o link da política: precisa nascer uma (mínima) para o app.

### Fluxo de pedido LGPD
- FATO: Não existe fluxo no sistema. O que há: histórico de aceites e retiradas de consentimento de marketing da cliente (cliente_consentimentos, append-only) e limpeza automática das 'dicas' da loja após prazo. Pedido de ver/corrigir/apagar dados é pelo WhatsApp e vira trabalho manual no banco de produção (dívida 236, em aberto). Para artista e equipe não há nem o canal descrito.
- EVID: app/models.py:2534-2563; app/clientes/consentimento_ops.py:1-11; app/marketing/virtuais_ops.py:3295-3326; frontend/apps/public/src/pages/PrivacidadePage.tsx:109-114; docs/05_DIVIDA_TECNICA.md:907
- IMPL: A página web de 'pedido de exclusão' exigida pelo Google pode ser o primeiro fluxo formal; no mínimo um formulário que gera aviso ao Superadmin.

### Criação de conta — ARTISTA
- FATO: Nasce no formulário público /cadastro (POST /api/cadastro, 10 por hora): cria Talent com status 'pending' e source 'public_form', com nome, gênero, telefone, e-mail, idiomas, nascimento, CPF (ou estrangeiro), RG, PIX, raça/cor, altura, manequins, sapato, passaporte e habilidades como obrigatórios, mais foto de rosto, de corpo e do documento (CNH opcional); manda e-mail de confirmação do endereço. O casting aprova (status 'active') ou rejeita. O portal NÃO confere o status: login e 'Primeiro acesso' acham o talento por CPF ou e-mail e só exigem e-mail cadastrado e ausência de senha; procurei checagem de status em app/talent_portal e app/api/portal_*: zero. Ou seja, quem acabou de se cadastrar já consegue gerar a senha temporária por e-mail, trocar a senha, aceitar o termo e entrar. O formulário de cadastro não mostra aviso de privacidade nem caixa de consentimento (busca por privacidade/consent/LGPD/termo/autoriz em components/cadastro: zero).
- EVID: app/api/cadastro_write.py:50-80; app/cadastro/cadastro_ops.py:131-271 (obrigatórios 171-200, uploads 207-228, status 268-269); app/api/talents_write.py:87-101; app/talents/talent_ops.py:329-332; app/talent_portal/portal_ops.py:81-95; app/talent_portal/portal_account_ops.py:114-152; app/api/portal_auth.py:85-104
- IMPL: Para as lojas isso é criação de conta por autoatendimento, o que reforça a exigência de exclusão no app. Se o app abrir /cadastro dentro dele, a criação passa a ser 'no app' sem dúvida. Mínimo: aviso de privacidade + link da política no formulário; decidir se pendente pode mesmo entrar no portal.

### Criação de conta — EQUIPE
- FATO: Só o Superadmin cria (POST /api/admin/users): 'com acesso' (e-mail + senha temporária + papéis, nasce com troca de senha obrigatória) ou 'só pagamento' (sem acesso). Não há cadastro aberto de equipe. O seed cria um único Superadmin quando o banco está vazio, com senha vinda de variável de ambiente ou gerada. O login da API confere e-mail, has_access e senha.
- EVID: app/api/admin_users_write.py:64-85; app/admin/user_ops.py:114-165; seed.py:48-76; app/api/auth.py:72-87
- IMPL: Do lado Sistema o app é 'só login' (conta criada pela empresa). Isso deve ser dito nas notas ao revisor.

### Conta de demonstração
- FATO: Não existe. Procurei demo/demonstração/is_demo/conta de teste/revisor em app/ e frontend/apps, e seed de dados fictícios: nada (as ocorrências são outras coisas — 'revisores' do módulo de revisão de mídia, um placeholder 'Demo reel'). O seed só cria papéis e o Superadmin. Não há staging. O 'Ver como' é só troca de papel do Superadmin sobre os mesmos dados reais. O papel mais restrito que existe é REVENDEDOR_EDUCAMANTO (agenda em leitura + EducaManto), que ainda vê a agenda real. A suíte e2e depende de E2E_USER_* e está parada.
- EVID: seed.py:24-76; app/constants.py:761-774; app/api/auth.py:105-130; frontend/apps/internal/e2e/global-setup.ts:8-18; docs/05_DIVIDA_TECNICA.md:775
- IMPL: Lacuna de publicação: as lojas pedem credenciais de teste que funcionem (regra geral, conferir). Mínimo: um usuário de equipe e um artista fictícios para o revisor. Como não há isolamento de dados por conta, o usuário de equipe veria clientes e artistas reais; opções a decidir: papel novo 'demonstração' que só enxerga eventos marcados como fictícios, ou uma instância separada com banco de demonstração.

### Sessão única para Sistema e Portal
- FATO: Os dois logins usam o mesmo cookie de sessão do Flask e cada um limpa a sessão antes de gravar a sua: o login do portal faz session.clear() e grava talent_id; o login da equipe faz session.clear() e login_user. Não há WebAuthn/biometria em lugar nenhum do front (procurei credentials.get/create e PublicKeyCredential: zero).
- EVID: app/api/portal_auth.py:96-98; app/api/auth.py:84-86; grep em frontend/apps
- IMPL: Combina com 'sair para trocar de lado'. A biometria será só do aparelho (desbloqueio local do Capacitor): não gera dado biométrico no servidor, então não entra nos rótulos; iOS pede a frase de uso do Face ID.

### Com quem os dados são compartilhados (para os formulários)
- FATO: Integrações que recebem dado pessoal, pelo que o código configura: Meta (WhatsApp/Instagram, mensagens de clientes), Google (agenda; e-mail por smtp.gmail.com por padrão), ClickSign (contrato), InfinitePay (cobrança), serviços de push do navegador (Google/Apple/Mozilla/Microsoft, aviso cifrado) e Render (hospedagem, Oregon). Nenhuma é rede de anúncios ou corretora de dados no interno/portal.
- EVID: app/config.py:345, 464-465, 478, 489-496; app/push/constantes.py:14-19; render.yaml:21; frontend/apps/public/src/pages/PrivacidadePage.tsx:76-100
- IMPL: Nos formulários, isso é 'processamento por prestadores de serviço', não 'compartilhamento para publicidade'. A política do app deve listar os mesmos operadores.

## Perguntas abertas

- Existem artistas menores de 18 anos cadastrados hoje, e a Manto aceita menores? Não consultei o banco; o código não tem regra nenhuma. A resposta muda a faixa etária declarada e o consentimento.
- O que 'excluir conta' significa para artista com cachê pago, avaliações ou multa: anonimizar e manter as linhas financeiras, ou só desativar o acesso e apagar documentos? É decisão de negócio e jurídica antes do plano.
- A equipe também precisa de 'excluir conta' no app, ou basta 'pedir ao administrador' por ser conta criada pela empresa? Depende da leitura do revisor da Apple; vale prever o botão de pedido.
- Conta de demonstração: papel novo que só enxerga dados fictícios dentro da produção, ou instância separada com banco de demonstração? Hoje não há staging nem isolamento de dados por conta.
- O app vai abrir o /cadastro (criar conta de artista dentro do app) ou só login? Isso define se a criação de conta é 'no app' para as lojas.
- Talento pendente (ainda não aprovado pelo casting) conseguir fazer Primeiro acesso e entrar no portal é intencional?
- Quem redige a política de privacidade do app (artista + equipe + localização + push) e ela passa pelo parecer jurídico que já está pendente (dívidas 225 e a nota da spec 354)? Fica na mesma URL /privacidade (gravada na Meta) ou em URL nova?
- Raça/cor é obrigatório no cadastro do artista: manter como obrigatório? É dado sensível e vira item próprio na declaração das lojas.
- Nos rótulos de privacidade, os dados de clientes e crianças que a equipe vê e digita no app entram na declaração (são de terceiros, não do usuário do app)? Conferir a orientação vigente de cada loja.
- Criptografia em repouso do disco e do Postgres no Render não foi verificada no código; as lojas perguntam sobre criptografia em trânsito (sim, HTTPS) e sobre possibilidade de exclusão (hoje não).
- Push para artista não existe hoje (aparelho pertence só a usuário da equipe): entra no escopo da primeira versão do app?
- Regras de loja citadas (exclusão de conta no app, link web de exclusão, conta de teste para revisão, frases de permissão) vieram de conhecimento geral, não do repositório: conferir no texto atual da Apple e do Google.

