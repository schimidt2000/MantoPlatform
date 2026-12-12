# ler_crm-conversas

## Resumo

Leitura feita em C:/tmp/mp386 (HEAD d3e9125a, igual à main); caminhos das evidências são relativos a essa raiz, salvo os das branches (C:/tmp/mp371, mp379, mp380, mp385). Nada foi editado, nenhum servidor subiu e nenhuma tela foi aberta: o que digo de layout vem da leitura das classes, não de medição em aparelho. O que é comportamento de WebView/loja está marcado como inferência de plataforma.

Em uma frase: a tela de Conversas já é de uma coluna no celular, já grava áudio, já manda foto/arquivo/modelo e já tem um sistema de aviso (Web Push, feature 332) com a regra de "quem é avisado" pronta. O que falta para o app é (1) a entrega nativa do aviso (FCM/APNs), porque o Web Push de hoje depende de service worker de navegador; (2) permissões de microfone/câmera/arquivos no invólucro; (3) enxugar a tela da conversa, que no celular empilha quatro faixas acima das mensagens e três linhas na caixa de envio; (4) decidir a ordem com as branches 379/380/385, que mexem nos mesmos arquivos.

Ponto que muda o plano: pela spec da 371, o CRM em produção está ligado só ao número de TESTE da Meta; o número real segue no Kommo. "Atender cliente pelo app" só vale para o número real depois da virada (371). Com o modo escuta (379) ligado, a Plataforma não envia e não dispara aviso de WhatsApp: no app, o CRM seria só leitura e sem push.

Procurei e NÃO encontrei: websocket/SSE/EventSource (nem no proxy Node); consulta por delta, ETag ou 304 no polling; contador total de não lidas (endpoint, selo no menu ou no ícone); envio de figurinha, localização, contato ou reação; exibição de resposta citada; `capture`, `multiple`, colar ou arrastar arquivo na caixa; compressão de foto/vídeo antes do envio; tratamento de safe-area, visualViewport ou teclado nos componentes de conversa; qualquer rastro de Capacitor, Firebase, FCM ou APNs no repositório; conversão do áudio recebido.

## Achados (28)

### (a) Como a mensagem nova chega à tela
- FATO: Só consulta periódica. A lista chama GET /api/conversas a cada `poll_segundos` (o servidor manda; padrão 5 s, piso de 2 s). A conversa aberta chama GET /api/conversas/<id> a cada max(2 s, intervalo − 1 s), ou seja, 4 s. O painel da venda consulta a cada 60 s e o sino a cada 60 s. Não há websocket nem SSE: o próprio código diz que o proxy Node não passa upgrade.
- EVID: frontend/apps/internal/src/lib/conversas.ts:11-12, 218-223, 254-256, 266-268, 751-753; frontend/apps/internal/src/pages/ConversasPage.tsx:227; app/config.py:501; app/conversas/configuracao.py:56; app/api/conversas_read.py:81; frontend/apps/internal/src/lib/notificacoes.ts:61, 76-78. Grep por EventSource|WebSocket|text/event-stream em app/ e frontend/: nenhum arquivo. Grep por `upgrade` em frontend/server.js: nenhum.
- IMPL: O app não ganha tempo real de graça. Em primeiro plano continua o polling; fora dele, só o push avisa.

### (a) Custo do polling no celular
- FATO: Cada consulta devolve a página inteira: a lista traz 50 conversas com os selos da venda; o detalhe traz as 50 últimas mensagens, até 200 notas e o anúncio. Não há parâmetro de delta, ETag nem 304. Com uma conversa aberta são cerca de 12 + 15 = 27 requisições por minuto. Em segundo plano o polling para (`refetchIntervalInBackground: false`) e a tela refaz a consulta ao voltar o foco (`refetchOnWindowFocus: true`).
- EVID: app/conversas/constantes.py:111-112, 267; app/api/conversas_read.py:65-87, 97-113; app/conversas/leitura_ops.py:268-277, 280-305; frontend/apps/internal/src/lib/conversas.ts:255-257, 267-268
- IMPL: Em segundo plano o custo de rede e bateria é zero, mas a tela também não se atualiza. Em primeiro plano, no 4G, 27 requisições por minuto com payload cheio pesam: vale intervalo maior dentro do app ou consulta só do que mudou. Falta conferir em aparelho se o WebView dispara o evento de foco/visibilidade ao reabrir o app (não dá para provar pelo código).

### (a) Abrir a conversa já marca como lida na Meta
- FATO: A conversa aberta chama POST /api/conversas/<id>/lida sempre que `nao_lidas > 0`: ao abrir e a cada mensagem nova com ela aberta. Isso zera a contagem da equipe e dá o tique azul para a cliente (no Instagram só zera a contagem).
- EVID: frontend/apps/internal/src/components/conversas/ConversaAberta.tsx:115-119; app/conversas/envio_ops.py:539-561
- IMPL: Tocar no aviso do celular abre a conversa e a cliente vê o visto azul na hora, mesmo que a pessoa só tenha olhado. Decisão de produto para o app.

### (b) Uma coluna abaixo de 768 px
- FATO: Existe o modo de uma coluna: abaixo de 768 px aparece a lista OU a conversa. A lista some quando há conversa selecionada, a conversa some quando não há, e o botão 'Voltar' só existe no celular. A conversa aberta, a busca e os filtros moram no endereço (`?c=`, `?busca=`, `?filtro=`), sempre com `replace`.
- EVID: frontend/apps/internal/src/pages/ConversasPage.tsx:23-25, 147-156, 180-183, 211-213; frontend/apps/internal/src/components/conversas/ConversaAberta.tsx:176-184
- IMPL: O padrão lista → conversa de aplicativo já existe. Como a troca usa `replace`, o botão/gesto de voltar do Android não volta da conversa para a lista: sai da tela de Conversas. No app isso precisa de tratamento. O link do aviso (`/conversas?c=<id>`) já abre direto na conversa.

### (b) Altura, rodapé e teclado
- FATO: A página ocupa `100dvh − 3,5rem` (desconta a barra de 56 px do topo do celular), com mínimo de 420 px. A caixa de envio não é fixa nem sticky: é o último item de uma coluna flex, e só a área de mensagens rola. Não há `env(safe-area-inset-*)`, `visualViewport` nem tratamento de teclado nos componentes de conversa, e o index.html não tem `viewport-fit=cover`. A barra do topo do shell vale até 1023 px (`lg:hidden`), mas a página passa a `100dvh` a partir de 768 px (`md:`): entre 768 e 1023 px sobram 56 px.
- EVID: frontend/apps/internal/src/pages/ConversasPage.tsx:171-172; frontend/apps/internal/src/components/conversas/ConversaAberta.tsx:174, 232, 278; frontend/apps/internal/src/components/conversas/CaixaDeEnvio.tsx:189; frontend/packages/ui/src/components/app-layout.tsx:302, 353; frontend/apps/internal/index.html:5. Grep por safe-area em apps/internal/src: só RodapeDaConferencia.tsx:57 e PagamentosPage.tsx:123.
- IMPL: O comportamento com o teclado aberto depende de como o WebView do invólucro redimensiona a página e só se prova em aparelho. Riscos lidos no código: o mínimo de 420 px estoura em telefone pequeno com teclado aberto; sem safe-area, a linha de envio pode ficar sob a barra de gesto do iPhone se o app usar tela cheia; em tablet (768–1023 px) a página fica 56 px maior que a janela.

### (b) Quanto sobra para as mensagens em 390 px
- FATO: No celular, entre o cabeçalho da conversa e as mensagens ficam até quatro faixas fixas que não recolhem: origem do anúncio, responsável (botões de 44 px), painel da venda (botão de 44 px) e aceite de novidades. A caixa de envio tem três linhas: alternador Mensagem | Nota interna (44 px), a linha do campo (clipe, raio, campo, microfone/enviar, 44 px cada) e a linha com 'Enviar orçamento', 'Enviar formulário' e 'Enviar modelo'.
- EVID: frontend/apps/internal/src/components/conversas/ConversaAberta.tsx:223-230; ResponsavelDaConversa.tsx:50-90; PainelDaVenda.tsx:225-251; AceiteNaConversa.tsx:25; CaixaDeEnvio.tsx:92-100, 434, 463-526, 537-549
- IMPL: Estimativa por leitura das classes, não medida: perto de 200 px de faixas, 56 px da barra do topo e uns 150 px de caixa de envio. Com o teclado aberto numa tela de 390×844 sobra pouco mais que uma ou duas mensagens. É o principal trabalho de tela: recolher as faixas num 'detalhes' e os três botões num menu de anexos.

### (b) O que já é pensado para toque
- FATO: Os alvos de toque têm 44 px no celular (`h-11`, `min-h-11`). Em tela de toque o Enter quebra a linha e o envio é pelo botão. Com o campo vazio, o botão de enviar vira microfone. Os rótulos dos filtros da lista foram encurtados para caber em 390 px, e a largura da linha do campo fecha em 390 px (três botões de 44 px mais o campo flexível).
- EVID: frontend/apps/internal/src/lib/conversas.ts:565-568; frontend/apps/internal/src/components/conversas/CaixaDeEnvio.tsx:374, 405, 508-526; FiltroDaLista.tsx:36, 47, 81; ListaDeConversas.tsx:111
- IMPL: Lista, filtros e linha de envio servem como estão. Não abri a tela: a conferência visual em 390 px continua devida.

### (c) Foto e arquivo
- FATO: Um único `<input type="file">` escondido, aberto pelo clipe: um arquivo por vez, sem `capture`, sem `multiple`, sem colar nem arrastar, e sem compressão antes do envio. WhatsApp aceita JPEG e PNG (até 5 MB), áudio (16 MB), vídeo MP4/3GPP (16 MB) e PDF/Office/texto (25 MB). Instagram aceita PNG/JPEG/GIF (8 MB), vídeo, áudio e PDF (25 MB) e não tem legenda: o arquivo vai primeiro e o texto depois. O servidor confere tipo e tamanho e recusa com 422 no campo.
- EVID: frontend/apps/internal/src/components/conversas/CaixaDeEnvio.tsx:43-62, 65-77, 306-321, 452-462; frontend/apps/internal/src/lib/conversas.ts:395-409; app/conversas/constantes.py:115-152, 347-373; app/conversas/envio_ops.py:248-260, 263-297; app/api/conversas_write.py:44-60
- IMPL: Foto da câmera do celular passa com facilidade de 5 MB e vídeo de 16 MB: a pessoa recebe 'Arquivo acima de N MB'. HEIC e WebP não estão na lista (conferir em iPhone se o seletor entrega JPEG). No app convém reduzir a foto antes de enviar e oferecer câmera direto. O invólucro precisa liberar câmera, galeria e arquivos para o seletor do WebView.

### (c) Áudio gravado
- FATO: Grava no navegador com MediaRecorder sobre `getUserMedia({audio:true})`, no primeiro formato suportado nesta ordem: ogg/opus, webm/opus, mp4. Para sozinho em 5 minutos e sai pelo mesmo envio de arquivo. No servidor, o webm vira ogg pelo ffmpeg sem recodificar e sai como nota de voz (`voice: true`) quando o ogg tem Opus; para o Instagram, webm e ogg viram m4a (AAC 96k). O mp4 do Safari sai como áudio comum, sem a marca de nota de voz: dívida 184, aberta.
- EVID: frontend/apps/internal/src/components/conversas/GravadorDeAudio.tsx:9-11, 18-20, 24-27, 75-76, 85, 109, 115-118; CaixaDeEnvio.tsx:383-403; app/conversas/envio_ops.py:306-334, 354-357, 382-383; app/conversas/midia_ops.py:167-207; app/conversas/constantes.py:272-279, 380-382; docs/05_DIVIDA_TECNICA.md:978
- IMPL: Inferência de plataforma: no Android o WebView é Chromium e deve gravar webm/opus, que já sai como nota de voz. No iPhone o WebView grava mp4, então a dívida 184 (converter mp4 para ogg/opus no servidor) vira requisito se a equipe for gravar pelo iPhone. O invólucro precisa da permissão de microfone com texto de uso (a loja reprova sem ele). Nada no código trata a gravação quando o app vai para segundo plano.

### (c) Figurinha e outros tipos
- FATO: Não dá para enviar figurinha: `image/webp` não está nos tipos aceitos e não há chave de sticker no envio. A figurinha recebida aparece como imagem. Também não há envio de localização, contato nem reação; os recebidos viram um texto fixo ('Abra no celular para ver'). A resposta citada é gravada (`resposta_a`) mas não sai na API nem aparece na tela.
- EVID: app/conversas/constantes.py:115-133, 154-159, 178-183; frontend/apps/internal/src/components/conversas/Mensagem.tsx:46; app/conversas/aviso_ops.py:372; app/conversas/leitura_ops.py:173-195. Grep por sticker|figurinha no front: só exibição.
- IMPL: Quem está acostumado ao WhatsApp no celular vai sentir falta de figurinha e de responder citando. É escopo novo, não ajuste de tela.

### (c) Modelo fora da janela de 24 h
- FATO: Com a janela fechada, a caixa de mensagem vira um aviso com o botão 'Enviar modelo' (no Instagram não há modelo: só a cliente reabre). O diálogo lista os modelos aprovados da conta, pede as variáveis e mostra a prévia. O servidor só oferece modelo com todas as variáveis no corpo (sem cabeçalho com arquivo, sem variável em cabeçalho ou em botão de link), com cache de 5 min por processo. Modelo de categoria MARKETING exige aceite de novidades (409 `sem_aceite`).
- EVID: frontend/apps/internal/src/components/conversas/CaixaDeEnvio.tsx:135-169, 193-207, 544-548; EnviarModeloDialog.tsx:131-217; app/api/conversas_write.py:87-108; app/conversas/envio_ops.py:399-407, 433-449, 496-533; app/conversas/constantes.py:108
- IMPL: Funciona no celular sem mudança de regra. Falta só conferir o seletor de modelo e o diálogo com o teclado aberto.

### (c) Envio aguenta rede ruim
- FATO: Cada rascunho tem uma `chave_envio` que só muda quando o texto ou o arquivo mudam. Se a resposta se perde e a pessoa envia de novo, o servidor devolve a mensagem já gravada em vez de mandar duas vezes. O texto aparece na hora como 'Enviando' e só sai do campo quando o servidor confirma.
- EVID: frontend/apps/internal/src/lib/conversas.ts:322-326, 357-387; frontend/apps/internal/src/components/conversas/CaixaDeEnvio.tsx:33-37, 304-305; app/conversas/envio_ops.py:68-76, 117-144
- IMPL: Rede móvel instável não duplica mensagem para a cliente. Serve para o app como está.

### (d) Onde a mídia recebida mora e como sai
- FATO: A mídia é baixada da Meta depois do commit do aviso e guardada em disco (`instance/conversas_midia`). Só sai por GET /api/conversas/midia/<id>/<nome>, com sessão e papel de Conversas (sem papel responde 404), em linha e com suporte a Range. Se o download falha, a varredura de 60 s retenta com espaçamento de 1 a 60 min e desiste em 48 h. Teto de 25 MB. O arquivo é guardado como veio: não há conversão do áudio recebido.
- EVID: app/api/conversas_read.py:128-145; app/conversas/midia_ops.py:32-41, 137-157; app/conversas/aviso_ops.py:150, 181-185; app/conversas/varredura.py:59-86; app/conversas/constantes.py:89, 100; app/conversas/leitura_ops.py:165-170; app/__init__.py:943-946; docs/05_DIVIDA_TECNICA.md:974-975
- IMPL: Toda mídia depende do cookie de sessão na mesma origem. Se o app carregar um pacote local e falar com a API em outra origem, imagem, áudio e vídeo das conversas deixam de abrir. Isso pesa a favor de o invólucro abrir o site de produção.

### (d) Como a mídia aparece e como se baixa
- FATO: Imagem e figurinha abrem no visualizador interno (o voltar fecha). Áudio usa `<audio controls preload="none">`, vídeo usa `<video controls preload="metadata">`, documento abre no visualizador (PDF por páginas). Enquanto baixa mostra 'Arquivo sendo carregado…'; se falhou, 'Arquivo indisponível. Abra no celular.'. O botão 'Baixar' em tela de toque usa a folha de compartilhar do aparelho (`navigator.share` com arquivo, buscado antes com `credentials: "same-origin"`); sem ela, cai num `<a download>`.
- EVID: frontend/apps/internal/src/components/conversas/Mensagem.tsx:35-73; frontend/apps/internal/src/components/ArquivoViewer.tsx:17-23, 121-147; frontend/packages/ui/src/components/visualizador-de-arquivo.tsx:181-234
- IMPL: Inferência de plataforma: o WebView do Android não tem `navigator.share` e não trata `<a download>` sozinho, então 'Baixar' precisa de uma ponte nativa (compartilhar/salvar arquivo). No iPhone falta provar em aparelho se o áudio ogg/opus que a cliente manda toca no `<audio>`; se não tocar, o servidor terá de converter.

### (e) Contador de não lidas
- FATO: `conversas.nao_lidas` é por conversa e vale para a equipe inteira, não por pessoa: soma 1 a cada mensagem recebida (WhatsApp e Instagram) e zera quando qualquer pessoa abre a conversa. O número aparece só no item da lista. Não há total de não lidas: nem endpoint, nem selo no item 'Conversas' do menu, nem selo no ícone; o corpo do aviso leva só título, texto, link e tag.
- EVID: app/conversas/aviso_ops.py:389; app/conversas/instagram_ops.py:207; app/conversas/envio_ops.py:539-543; app/conversas/leitura_ops.py:140; frontend/apps/internal/src/components/conversas/ListaDeConversas.tsx:129-134; frontend/apps/internal/src/lib/navigation.tsx:187-194; app/push/push_ops.py:54-59. Grep por nao_lidas fora de conversas e por setAppBadge: nada.
- IMPL: Número no ícone do app ou na barra de baixo exige um endpoint de total e a contagem dentro do aviso. Antes é preciso decidir o que conta para cada pessoa (as minhas mais a fila, ou todas).

### (e) Quem é avisado de mensagem nova e por onde
- FATO: Depois do commit do aviso da Meta, `celular_ops.avisar_mensagens` manda um aviso por conversa: para o responsável, se ele ainda é da equipe; senão, para a equipe inteira (Comercial e Superadmin ativos e com acesso). O canal é só o aviso no celular (Web Push): título com o nome, corpo com o trecho da última mensagem da cliente (até 200 caracteres), link `/conversas?c=<id>`, urgência alta, validade de 24 h, e avisos da mesma conversa se substituem. A mensagem nova não grava linha no sino. Reação, eco do celular e reenvio não tocam.
- EVID: app/conversas/aviso_ops.py:130-132, 149, 392-395; app/conversas/celular_ops.py:25-29, 32-58, 61-75; app/conversas/equipe_ops.py:52-55; app/conversas/acesso.py:25-32; app/push/constantes.py:4-5, 31-33
- IMPL: A regra de destino está pronta e isolada: o app só troca o transporte. O aviso mostra nome e trecho da cliente na tela bloqueada, o que precisa de decisão e entra na declaração de privacidade das lojas.

### (e) Os outros avisos das Conversas
- FATO: Cliente esperando há 15 min (janela de 24 h aberta, só das 9h às 21h de São Paulo): sino urgente e aviso no celular, para o responsável ou a equipe; roda na varredura de 60 s. Transferência: sino e aviso no celular para quem recebeu. Lembrete vencido e régua do orçamento parado (349): sino e aviso no celular.
- EVID: app/conversas/equipe_ops.py:159-193, 287-371; app/conversas/constantes.py:100, 252-254; app/conversas/varredura.py:98-104; app/conversas/parado_ops.py:123-225; app/notificacoes/notificacoes_ops.py:87-96, 154-161
- IMPL: São quatro tipos de aviso já emitidos por `push_ops.despachar`. Com a entrega nativa no mesmo ponto, todos passam a tocar no app sem mexer nas regras.

### (e) O aviso de hoje é Web Push de navegador
- FATO: O aparelho se registra pelo service worker `/sw.js` e por POST /api/push/aparelhos, que só aceita endereço de fcm.googleapis.com, *.push.services.mozilla.com, *.notify.windows.com e *.push.apple.com, com as chaves `p256dh` e `auth`. A tabela `push_assinaturas` guarda exatamente isso. A entrega filtra por público (Conversas só para quem atende), roda numa thread por rodada, e aviso perdido num deploy não volta. 'Sair' desliga o aparelho. O estado da tela depende de `serviceWorker`, `PushManager` e `Notification`; no iPhone fora da Tela de Início ela manda instalar. Dívidas 191 e 273: nenhum aviso foi visto chegando a um celular de verdade.
- EVID: frontend/apps/internal/src/lib/avisos.ts:4-11, 48-50, 63-79, 105-125, 141-145; frontend/apps/internal/public/sw.js:13-32, 40-59; app/api/push.py:26-69; app/push/push_ops.py:8-10, 91-125, 173-203, 242-272; app/push/constantes.py:14-19, 24-25; app/models.py:5261-5280; frontend/apps/internal/src/lib/useAuth.ts:64; docs/05_DIVIDA_TECNICA.md:985, 1147
- IMPL: Inferência de plataforma: dentro do WebView nativo não existe `PushManager`, então a tela de hoje diria 'Este navegador não recebe avisos' (Android) ou mandaria adicionar à Tela de Início (iPhone). O app precisa de registro de token nativo (FCM/APNs), de um tipo novo de aparelho no banco e de um segundo entregador ao lado de `webpush.enviar`. `Aviso` e `despachar_varios` servem de ponto único. O `link` já é um caminho da SPA, pronto para abrir a conversa ao tocar.

### (f) Quem pode ver e atender
- FATO: Só COMERCIAL e SUPERADMIN, pelo papel real (o 'Ver como' não abre a caixa). A checagem é a primeira linha de cada endpoint de Conversas (leitura, escrita, equipe, orçamento/ficha, venda, funil) e do registro de aparelho. O item do menu depende de `conversas_ligadas` (papel e canal configurado) e não aparece para revendedor. A mídia responde 404 a quem não tem o papel. Não há restrição por conversa: quem tem o papel vê todas e pode responder qualquer uma; 'Minhas' e 'Sem responsável' são só filtros.
- EVID: app/conversas/acesso.py:14-22; app/api/conversas_read.py:37-40, 133-134; app/api/conversas_write.py:28-31; app/api/conversas_equipe_write.py:26; app/api/conversas_costura.py:30; app/api/conversas_venda.py:26; app/api/conversas_funil.py:22; app/api/auth.py:51, 64-69; frontend/apps/internal/src/lib/navigation.tsx:123, 187-194; app/conversas/leitura_ops.py:253-256
- IMPL: No app único, Conversas existe só no modo 'Sistema' e só para esses dois papéis; o Portal do artista não tem nada disso. O RBAC é todo do servidor, então o invólucro não precisa de regra própria.

### (f) Atribuição da conversa
- FATO: Fila livre: a conversa nova chega sem responsável; o primeiro envio pela Plataforma aceito pela Meta atribui a quem enviou (só se ainda não há responsável; a resposta de outra pessoa não 'rouba'). Dá para assumir (só da fila ou de quem saiu da equipe; na corrida, 409 com o nome de quem ganhou), transferir para alguém da equipe e devolver à fila. A resposta dada pelo app WhatsApp Business do celular encerra a espera mas não atribui ninguém.
- EVID: app/conversas/equipe_ops.py:3-6, 83-100, 103-125, 138-156; app/conversas/aviso_ops.py:498-503
- IMPL: É o responsável que decide quem recebe o aviso. Enquanto ninguém respondeu, a equipe inteira é avisada de cada mensagem: no celular isso é muito toque para todos, até alguém assumir.

### (g) Branch 371 — conectar o WhatsApp real (a virada)
- FATO: Rascunho na branch `371-crm-conectar-whatsapp` (ponta d403513b). A spec afirma que o CRM em produção está ligado só ao número de teste da Meta e que o número real está em coexistência com o Kommo. A feature conecta o número pelo Embedded Signup (SDK do Facebook com janela da Meta), numa tela só do Superadmin, e importa contatos e histórico em 24 h. Duas tabelas novas; a migration `f371a1b2c3d4` aponta para `f363a1b2c3d4`, e a ponta da main é `f383a1b2c3d4`. No front de Conversas mexe pouco (Mensagem.tsx +4, conversas.ts +3).
- EVID: C:/tmp/mp371/specs/371-crm-conectar-whatsapp/spec.md:3-4, 14-18, 27-31; C:/tmp/mp371/frontend/apps/internal/src/lib/conexaoWhatsapp.ts:151-160, 176, 221; C:/tmp/mp371/migrations/versions/f371a1b2c3d4_conectar_whatsapp.py:18-19; migrations/versions/f383a1b2c3d4_diferencas_de_cache.py:20-21
- IMPL: Sem a 371, atender a cliente de verdade pelo app não existe: só o número de teste. A tela de conexão (janela do SDK do Facebook) não deve ser esperada dentro do WebView; fica para o computador. Colide pouco com o trabalho de tela; a migration precisa ser reencadeada.

### (g) Branch 379 — modo escuta
- FATO: Pronta na branch `379-crm-modo-escuta` (ponta d861ab47), sem migration. `WHATSAPP_MODO_ESCUTA` (desligado por padrão) faz a Plataforma receber o número real ao lado do Kommo sem escrever na Meta: todo envio é recusado (409 `modo_escuta`), não marca como lida, e os avisos automáticos do WhatsApp são calados (aviso no celular de mensagem nova, sino da espera, régua do orçamento parado). A caixa de resposta vira um aviso de onde responder. Mexe em CaixaDeEnvio.tsx (+14), ConversaAberta.tsx (+8), ConversasPage.tsx (+15), conversas.ts, aviso_ops.py (+126), equipe_ops.py e envio_ops.py.
- EVID: C:/tmp/mp379/specs/379-crm-modo-escuta/spec.md:3-4, 157-182; `git -C C:/tmp/mp379 diff --stat 67122d01..HEAD` (app/config.py, app/conversas/configuracao.py, os três componentes)
- IMPL: Com o modo escuta ligado, o app não teria push de conversa nem resposta para o número real: seria só leitura. Conflita nos mesmos três arquivos que o retrabalho de tela do celular vai tocar.

### (g) Branch 380 — copiloto de IA
- FATO: Implementada na branch `380-crm-copiloto-ia` (ponta 0dd70792), sem push. Põe um cartão 'Análise da IA' dentro da conversa aberta, filtro por assunto na lista e 'Usar na resposta' na caixa de envio. O texto das conversas passa a ser processado pela Anthropic (a spec pede citar na política de privacidade). A migration `f380a1b2c3d4` aponta para `f376a1b2c3d4`; a ponta da main é `f383a1b2c3d4`. Mexe em ConversasPage.tsx (+23), ConversaAberta.tsx (+10), CaixaDeEnvio.tsx (+34), ListaDeConversas.tsx (+21), FiltroDaLista.tsx (+38) e conversas.ts (+24).
- EVID: C:/tmp/mp380/specs/380-crm-copiloto-ia/spec.md:3-4, 14-17, 199-204, 310-317; C:/tmp/mp380/migrations/versions/f380a1b2c3d4_conversas_ia.py:30-31; `git -C C:/tmp/mp380 diff --stat 67122d01..HEAD`
- IMPL: É a que mais colide com o trabalho de tela do app e ainda põe mais uma faixa acima das mensagens no celular. O envio de texto de cliente a um terceiro precisa entrar na política de privacidade e na declaração de dados das lojas. Migration a reencadear.

### (g) Extra: branch 385 (barra de ícones embaixo) colide com a tela de Conversas
- FATO: Não estava na lista, mas mexe no mesmo ponto. A 385 (ponta b4de0fd7) põe uma barra fixa no rodapé (4rem mais safe-area), dá `padding-bottom` ao `<main>`, liga `viewport-fit=cover` e esconde a barra com o teclado aberto. Ela não altera a ConversasPage, que continua com `h-[calc(100dvh-3.5rem)]`.
- EVID: C:/tmp/mp385/frontend/packages/ui/src/components/app-layout.tsx:338-340, 477; C:/tmp/mp385/frontend/packages/ui/src/components/barra-inferior.tsx:80; C:/tmp/mp385/frontend/apps/internal/src/pages/ConversasPage.tsx:172; diff de frontend/apps/internal/index.html na 385
- IMPL: Pela leitura (não abri a tela): com a 385 publicada, a página de Conversas fica 4rem mais alta que a área livre e a caixa de envio fica atrás da barra de baixo até rolar. Precisa descontar `--barra-inferior` na altura da página antes de as duas conviverem no app.

### Fecho 1 — o que já serve no celular
- FATO: Uma coluna com 'Voltar'; lista com busca, filtros e selo de não lidas por conversa; envio de texto com chave contra duplicidade; foto, vídeo e documento pelo seletor do aparelho; áudio gravado (no Chromium sai como nota de voz); modelo aprovado fora das 24 h; respostas rápidas; nota interna; orçamento e formulário pela conversa; assumir, transferir e devolver; imagem, PDF, áudio e vídeo recebidos; alvos de 44 px; Enter que quebra linha no toque; regras de quem é avisado.
- EVID: Achados (b), (c), (d), (e) e (f) acima: ConversasPage.tsx:180-213; CaixaDeEnvio.tsx:374-526; GravadorDeAudio.tsx:18-27; Mensagem.tsx:35-73; celular_ops.py:25-29
- IMPL: O CRM não precisa ser reescrito para o app: é o mesmo código React dentro do invólucro, com ajustes de tela e de aviso.

### Fecho 2 — o que o push resolve
- FATO: Hoje a tela só sabe de mensagem nova enquanto está aberta e visível (polling de 4 a 5 s, parado em segundo plano). O que avisa com o app fechado é o aviso no celular, que já tem as regras prontas: mensagem nova, espera de 15 min, transferência e lembrete, cada um com destino, texto e link da conversa.
- EVID: frontend/apps/internal/src/lib/conversas.ts:254-256, 266-268; app/conversas/celular_ops.py:51-75; app/conversas/equipe_ops.py:159-193, 318-371; app/conversas/parado_ops.py:123-225; app/push/push_ops.py:37-59, 173-203
- IMPL: O push nativo resolve: tocar com o app fechado, abrir direto na conversa e dispensar o 'instale na Tela de Início' do iPhone. Não resolve sozinho: número no ícone (falta o total de não lidas), atualização da tela em segundo plano e o custo do polling em primeiro plano. Pede no servidor: tipo novo de aparelho, entregador FCM/APNs e a tela 'Avisos no celular' sabendo que está dentro do app.

### Fecho 3 — o que o invólucro nativo precisa liberar
- FATO: O código usa quatro capacidades do aparelho na tela de Conversas: microfone (`getUserMedia` com áudio), seletor de arquivo com tipos de imagem, vídeo, áudio e documento, compartilhar/salvar arquivo (`navigator.share` ou `<a download>`) e aviso (hoje `Notification` e `PushManager`). Câmera só entra pelo seletor de arquivo; não há `getUserMedia` de vídeo nem `capture`.
- EVID: frontend/apps/internal/src/components/conversas/GravadorDeAudio.tsx:75-76; CaixaDeEnvio.tsx:452-462; frontend/packages/ui/src/components/visualizador-de-arquivo.tsx:181-234; frontend/apps/internal/src/lib/avisos.ts:48-50, 105-108
- IMPL: Inferência de plataforma: no iPhone, textos de uso de microfone, câmera e fotos mais a capacidade de push; no Android, permissões de gravar áudio, câmera e notificação (Android 13+), o seletor de arquivo do WebView e um caminho nativo para baixar/compartilhar. Cookie de sessão e mídia autenticada pedem que o WebView fique na mesma origem do site.

### Fecho 4 — o que precisa de trabalho de tela
- FATO: Lido no código: quatro faixas fixas acima das mensagens e três linhas na caixa de envio; altura da página presa a `100dvh − 3,5rem` com mínimo de 420 px, sem safe-area nem teclado; troca lista/conversa com `replace` (o voltar do Android sai da tela); um arquivo por vez, sem atalho de câmera e sem redução de foto; sem total de não lidas; 'Baixar' dependente de API de navegador; tela 'Avisos no celular' presa ao Web Push; sem figurinha nem resposta citada.
- EVID: ConversaAberta.tsx:223-230; CaixaDeEnvio.tsx:92-100, 452-462, 537-549; ConversasPage.tsx:147-156, 172; visualizador-de-arquivo.tsx:221-234; AvisosNoCelular.tsx:28-36
- IMPL: Ordem sugerida para o plano: (1) altura, teclado e safe-area, junto com a barra de baixo da 385; (2) recolher as faixas e os botões extras; (3) voltar do aparelho; (4) anexos: câmera, redução de foto, baixar; (5) aviso nativo e total de não lidas; (6) áudio do iPhone como nota de voz. Figurinha e resposta citada ficam como escopo à parte.

## Perguntas abertas

- O app vai abrir o site de produção dentro do WebView (mesma origem: cookie, mídia e download funcionam como hoje) ou levar um pacote local falando com a API em outra origem? A mídia das conversas e o 'Baixar' dependem de cookie na mesma origem.
- O app sai antes ou depois da virada do número real (371)? Hoje o CRM em produção está no número de teste; com o modo escuta (379) ligado, o app não envia nem recebe aviso de WhatsApp.
- Tocar no aviso e abrir a conversa deve dar o tique azul para a cliente na hora, como a tela faz hoje, ou só depois de alguma ação?
- O aviso do app continua mostrando nome e trecho da mensagem da cliente na tela bloqueada, ou vira um texto genérico ('Nova mensagem')?
- O número no ícone do app conta o quê para cada pessoa: as conversas dela mais a fila, ou todas as não lidas da equipe? Hoje a contagem é por conversa e da equipe inteira.
- Enquanto ninguém assume a conversa, a equipe inteira é avisada de cada mensagem. No celular isso continua assim ou o aviso de fila muda (por exemplo, só a primeira mensagem)?
- Áudio gravado no iPhone precisa sair como nota de voz? Se sim, a dívida 184 (converter mp4 para ogg/opus no servidor) entra no escopo do app.
- Em que ordem entram 379, 380 e 385 em relação ao retrabalho da tela de Conversas? As três mexem em ConversasPage, ConversaAberta e CaixaDeEnvio ou no layout em volta; 371 e 380 ainda têm migration a reencadear sobre f383a1b2c3d4.
- A provar em aparelho, porque o código não responde: o áudio ogg/opus recebido toca no WebView do iPhone? Que formato o MediaRecorder entrega em cada WebView? O WebView dispara o evento de foco ao reabrir o app (para o polling voltar)? O seletor do iPhone entrega JPEG ou HEIC?
- Figurinha e resposta citada entram no primeiro app ou ficam fora? Hoje nenhuma das duas existe no envio.

