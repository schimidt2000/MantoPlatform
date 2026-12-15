---
data: 2026-12-12
situacao: vigente
feature: "386"
dominio: arquitetura
---

# O aplicativo de celular é uma casca que carrega o site de produção

## Contexto

O dono pediu em 12/12/2026 o sistema como aplicativo na App Store e no Google Play: "um app só" que
abre o Sistema ou o Portal do Artista, "basicamente um clone do que já funciona no sistema hoje, mas
modelado para o celular". O sistema são três SPAs React atrás de um `server.js`, publicadas por push
na `main`, e a equipe é de uma pessoa. Reescrever as telas em outra tecnologia dobraria tudo que muda
toda semana.

## Decisão

- O app é uma casca Capacitor 9 em `mobile/` (Android e iPhone). Ela mostra a tela de escolha, guarda
  o lado escolhido e navega o WebView com `location.replace()` para
  `https://app.mantoproducoes.com.br` (`/` no Sistema, `/portal/` no Portal). As telas continuam
  sendo as das SPAs.
- O que é do aparelho chega às SPAs pelo quarto pacote, `frontend/packages/nativo` (`@manto/nativo`):
  entrada pelo rosto ou digital, links para fora, arquivos, copiar, voltar do Android, barras do
  sistema. O JavaScript dos plugins vem do site; a casca só instala a parte nativa.
- Toda chamada a função do aparelho passa por `temPlugin()`. A casca se identifica com
  `MantoApp/<versão>` no User-Agent. Tela nova com casca antiga cai no comportamento do navegador.

## Alternativas descartadas

- **App nativo ou React Native** — reescrever todas as telas e manter duas bases.
- **SPAs empacotadas dentro do app** — cada correção viraria envio à loja e revisão; hoje é um push.
- **PWA na loja (TWA)** — resolve o Android, não o iPhone, e a Apple reprova "site embrulhado" (4.2).
- **`mobile/` dentro dos workspaces do `frontend/`** — o Capacitor 9 pede Node 24 e o Render compila
  o front com Node 20.

## Consequências

- `mobile/**` não dispara deploy (`render.yaml`) e tem `package.json` próprio. A sessão do Mac monta
  a casca; a do Windows fica com servidor e SPAs. As duas conversam por
  `specs/386-app-celular/prototipo.md`.
- Correção de tela chega ao app no mesmo push que chega ao navegador. Só mudança na casca (plugin,
  permissão, ícone) pede versão nova nas lojas.
- O site precisa funcionar com cascas antigas instaladas: nunca remova o `temPlugin()` de uma chamada.
- Script de terceiros não roda dentro do app: a vitrine pública abre fora (`abrirFora`) e o pixel não
  carrega quando o navegador se identifica como o app. `allowNavigation` libera por host, não por
  caminho.
- Armadilha: no Android, uma entrada malformada em `allowNavigation` tira a ponte da página sem erro
  visível. Depois de mexer no `capacitor.config.ts`, faça a "Conferência da ponte" do `prototipo.md`.

## Fontes

- `docs/03`, entrada 386.
- `specs/386-app-celular/research.md` (D1 a D4, D11, D18) · `specs/386-app-celular/prototipo.md`.
- [Regras do app de celular](../regras-de-negocio/app-celular.md).
