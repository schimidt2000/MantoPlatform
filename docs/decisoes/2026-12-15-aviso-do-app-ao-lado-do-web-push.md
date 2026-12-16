---
data: 2026-12-15
situacao: vigente
feature: "386"
dominio: arquitetura
---

# O aviso do aplicativo sai ao lado do Web Push, pelo FCM, no mesmo público, e o celular com o app não recebe em dobro

## Contexto

O dono quer "notificações melhores" no app de celular (feature 386). A equipe já recebia avisos pelo
navegador desde a 332 (Conversas) e a 376 (lembrete do ponto), cada um com o seu público
([nota de 07/12](2026-12-07-aviso-no-celular-tem-publico.md)). Dentro do app o Web Push não existe: o
WebView do Android e o do iPhone não têm `PushManager`. O artista não tinha aviso nenhum, só e-mail.

## Decisão

- Um segundo canal dentro de `app/push`: o servidor envia pelo FCM HTTP v1 para Android e iPhone
  (`app/push/fcm.py`), com `google-auth` e `requests`, que já estavam no `requirements.txt`.
  `push_ops.despachar` não muda de forma: o mesmo `Aviso` vai aos dois canais depois do mesmo filtro
  de público, e a trava `WEB_PUSH_SUPPRESS` vale para os dois. A credencial é o Secret File `fcm.json`
  do Render; sem ele, só o Web Push.
- Quem tem o app com avisos ligados num sistema (Android ou iPhone) deixa de receber pelo navegador de
  celular do mesmo sistema, lido do User-Agent gravado na assinatura. O computador continua.
- O artista ganha o público `portal`, só pelo app, com quatro avisos de texto neutro (convite, lembrete
  de convite, evento alterado, remoção da escala) disparados de dentro das funções de e-mail que já
  existem. O aviso sai mesmo sem e-mail, e uma falha nele nunca impede o e-mail.

## Alternativas descartadas

- **`firebase-admin`**: dependência pesada para um `POST`.
- **APNs direto para o iPhone**: pede HTTP/2, biblioteca nova e um segundo caminho de envio. A Apple
  recebe pelo FCM, com as chaves APNs cadastradas no Firebase.
- **Pendurar o aviso em `notificacoes_ops.emitir()`** (o sino): roda dentro da transação de quem chama,
  e os 27 tipos do sino ficariam todos no celular de uma vez.
- **Saber que o Chrome e o app são o mesmo aparelho**: não há como. A regra por sistema é simples e
  reversível; quem tem dois celulares do mesmo sistema, um só com o navegador, recebe só no do app.

## Consequências

- Um celular recebe só os avisos de quem está logado nele: o identificador sai de qualquer outra linha
  ao ser gravado, e sair ou trocar de conta o apaga. Identificador parado há 90 dias não recebe; o app
  o renova a cada abertura (no máximo a cada seis horas).
- `UNREGISTERED`, ou `INVALID_ARGUMENT` apontando o token, apaga o identificador; qualquer outro erro só
  registra. Tratar erro de configuração como "aparelho sumiu" apagaria o registro de todo mundo.
- No iPhone, o plugin entrega o identificador da Apple; a casca precisa do Firebase Messaging no
  `AppDelegate` para trocá-lo pelo do FCM (sessão do Mac). Sem isso, o primeiro envio o apaga.
- O número no ícone é o sino sem ler, só da equipe; abrir o app limpa os avisos entregues.
- Armadilha: com o app aberto, o Android não mostra o aviso (o plugin entrega à página). Dívida 302.

## Fontes

- `specs/386-app-celular/research.md`, D8 a D10; `contracts/api.md` §2.
- Entrada da 386 no [docs/03](../03_HISTORICO_MUTACOES.md); regras em
  [app de celular](../regras-de-negocio/app-celular.md).
