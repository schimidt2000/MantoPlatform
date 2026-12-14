# Roteiro da sessão do Mac — 386 (app de celular)

Este arquivo é para a sessão do Claude que roda **no Mac do dono**. Ela não tem a memória nem o banco da
máquina Windows: tudo o que precisa está nesta pasta. Leia nesta ordem: este arquivo, `plan.md`,
`research.md` (D1 a D3, D6, D12, D17, D18), `contracts/api.md` seção 4 e `quickstart.md`.

## Quem faz o quê

| Máquina | Faz | Não faz |
|---|---|---|
| **Mac** (você) | O projeto do aplicativo em `mobile/`: a casca, o Android e o iPhone. Monta, instala no simulador e no aparelho, tira as provas | Servidor, banco, `verify`, telas das SPAs (`app/`, `frontend/`, `migrations/`) |
| **Windows** | Servidor (`app/`), migration, `verify_386.py` contra o banco `manto_386`, as SPAs e o pacote `@manto/nativo`, `render.yaml`, docs 00 a 05 | Nada dentro de `mobile/` |

O Mac monta as duas plataformas. Por isso as ferramentas de Android são instaladas **no Mac**, não no
Windows.

## Regras desta sessão

- Você só cria e altera: `mobile/**`, `specs/386-app-celular/prototipo.md` e a pasta
  `specs/386-app-celular/prototipo/` (capturas de tela). Qualquer outra mudança necessária vira um pedido
  escrito em `prototipo.md`, seção "Pedidos para a sessão do Windows".
- `mobile/` tem `.gitignore` próprio. Ele ignora `node_modules/`, `dist/`, as pastas de build do Android e
  do iOS e **todo** arquivo de segredo: `google-services.json`, `GoogleService-Info.plist`, `*.p8`,
  `*.jks`, `*.keystore`, `keystore.properties`, `local.properties`, `*.mobileprovision`, `*.apk`, `*.aab`,
  `*.ipa`, `.env*`.
- Nunca `git add -A` nem `git add .`: adicione por caminho. Commit com a mensagem num arquivo
  (`git commit -F`), no formato `feat(386): …` ou `docs(386): …`, explicando por arquivo.
- Antes do primeiro commit, instale o gancho de segredos: `cp scripts/hooks/pre-commit .git/hooks/pre-commit
  && chmod +x .git/hooks/pre-commit`. Se o `python3` do Mac for antigo e o gancho falhar, diga ao dono e
  rode `python3 scripts/hooks/checar_segredos.py` à mão antes de cada commit.
- Você trabalha na branch `386-app-celular`. Antes de enviar: `git pull --rebase origin 386-app-celular`;
  depois `git push origin 386-app-celular`. **Nunca** faça merge na `main` nem `git push origin main`
  (isso publica em produção). Não abra pull request.
- Não rode script que chame `create_app()`, não rode `flask`, não instale o `requirements.txt`: aqui não há
  banco. Não peça ao dono o `.env`, o `.local-db-url` nem os arquivos de token: eles não vêm para o Mac.
- Baixar ou instalar programa (Node, Android Studio, simulador) pede o "pode" do dono, dizendo nome,
  origem e tamanho. Aceitar licença (Xcode, kit do Android) é o dono quem faz.
- O app nunca aponta para a produção com conta de teste inventada. Quando for a hora de abrir o site de
  verdade dentro do app, quem digita a senha é o dono, na conta dele.
- Texto de tela segue a constituição, Princípio XV: na casca, curto e neutro (serve à equipe e ao artista).

## Passo 0 — anotar a máquina

Antes de qualquer coisa, grave em `prototipo.md`:

```sh
sysctl -n machdep.cpu.brand_string; sw_vers; xcodebuild -version; node --version; java -version
```

- **Chip da Apple** e Xcode 27: siga com o Capacitor `9.2.x` (decisão D2).
- **Intel**, ou macOS que não aceita o Xcode 27: **pare e escreva isso em `prototipo.md`**. O Capacitor 9
  exige o Xcode 27. A alternativa prevista é a linha `8.7.x` até abril de 2027, e essa troca é decisão do
  dono com a sessão do Windows, não sua.

Ferramentas que o projeto pede: Node 24, Xcode 27 com o simulador de iOS, e para o Android o Android Studio
(traz o kit do Android e o JDK 21; o JDK 25 não serve para o Gradle).

## Passo 1 — protótipo de risco (antes de qualquer tela bonita)

O plano inteiro se apoia em quatro suposições que só se provam num aparelho ou simulador. O protótipo
existe para derrubá-las ou confirmá-las cedo. Ele **não** usa a produção nem o servidor da Manto: usa um
servidor de teste pequeno que você escreve e roda no próprio Mac.

Monte:

1. `mobile/` como projeto Capacitor (`package.json` e lockfile próprios, fora dos workspaces de
   `frontend/`), com Vite + TypeScript, **sem React**: `index.html` (a casca, com dois botões),
   `offline.html`, `capacitor.config.ts` (`webDir: 'dist'`, `server.allowNavigation` com o host de teste,
   `server.errorPath: 'offline.html'`, `appendUserAgent: ' MantoApp/0.0.1'`). Identificador provisório
   `br.com.mantoproducoes.app` e nome "Manto" (o dono ainda vai confirmar os dois; não registre em loja
   nem no Firebase).
2. `mobile/prototipo/`: um "site de teste" separado, com build próprio, que **empacota a sua própria cópia**
   de `@capacitor/core` e dos plugins (é assim que as SPAs de produção vão fazer: o JavaScript dos plugins
   vem do site, não da casca), servido por um servidor Node de poucas linhas que também grava um cookie
   com validade (`Max-Age`, `HttpOnly`, `SameSite=Lax`) e tem uma rota que diz se o cookie chegou.
3. `npx cap add ios` e `npx cap add android`; rode no simulador do iPhone e no emulador do Android.

Prove, em **cada** plataforma, e registre em `prototipo.md` (uma linha por item: o que fez, o que viu,
passou ou não, captura de tela):

| # | O que provar | Por que importa |
|---|---|---|
| 1 | A página do site de teste (host liberado em `allowNavigation`) chama um plugin e recebe resposta: `App.getInfo()` e `Preferences.get()` | Sem ponte na página remota, o desenho inteiro cai (research D1) |
| 2 | Um valor gravado em `Preferences` pela casca é lido pela página remota, e o contrário | A casca e as SPAs dividem o "lado lembrado" (contracts §4) |
| 3 | `navigator.userAgent` da página remota termina com `MantoApp/0.0.1` | É como as SPAs sabem que estão no app e em qual versão (D18) |
| 4 | O cookie com validade continua lá depois de encerrar o app à força e abrir de novo | É o que mantém a pessoa logada (D7) |
| 5 | Com o servidor de teste desligado, a navegação cai em `offline.html`; ligado de novo, "Tentar novamente" entra. Anote o que acontece quando o servidor responde 502 em vez de estar fora | No iPhone o `errorPath` não dispara por status HTTP (D12) |
| 6 | A página remota volta para a casca: `capacitor://localhost/` no iPhone, `https://localhost/` no Android. Se não funcionar, ache e documente o jeito que funciona | É o "Sair" que volta para a tela de escolha |
| 7 | `@capgo/capacitor-native-biometric` 9.x instala e compila com o Capacitor 9.2. Gravar com `setCredentials({ accessControl: BIOMETRY_ANY })` e ler com `getSecureCredentials()`: a leitura pede o rosto; `getCredentials()` comum **não** enxerga o item. **Quantos pedidos de biometria aparecem em cada plataforma ao gravar e ao ler?** O desenho (D5, "Chave fixa no cofre") grava no cofre uma vez só, ao ligar, e a cada abertura só lê: o esperado é no máximo um pedido ao ligar e exatamente um por abertura. No simulador: Features > Face ID > Enrolled. Anote também o que acontece sem biometria cadastrada e depois de cadastrar outra (erro 21) | A entrada direta depende dele. O cofre guarda uma chave fixa; os segredos que giram saem dela e dos sais guardados em `Preferences`, justamente para a abertura não precisar gravar no cofre (D5, D6) |
| 8 | Um link para outro site, tocado na página remota, **não** abre dentro do app sem que a página peça | Regra do Google: a navegação fica presa ao host da Manto |
| 9 | O voltar do Android (gesto e botão) na página remota volta uma tela; na primeira tela, o que acontece. Com a casca navegando por `location.replace()`, o voltar na primeira tela do site **não** pode cair na casca. Com um listener `backButton` registrado pela página remota: `history.back()` e `App.minimizeApp()` funcionam | Roteiro de aparelho, passo 19 (D11) |
| 10 | Na página remota, um `<input type="file" accept="image/*">` sem `capture` e outro com `capture`: o que cada um abre no Android e no iPhone. No Android, trocar o atributo por script e chamar `click()` dentro do mesmo toque abre a câmera | A folha "Tirar foto / Escolher arquivo" depende disso (D11) |
| 11 | Sem o plugin de tela de abertura e sem `launchAutoHide: false`: da abertura até a página remota aparecer, há tela branca? Quanto tempo? | A casca não pode depender da página remota para sumir com a abertura (D11) |
| 12 | `env(safe-area-inset-top)` e `-bottom` na página remota com `viewport-fit=cover` e `initialViewportFitValueHint: 'cover'`: valores no iPhone com entalhe e no Android com gesto e com três botões | Bordas (D11) |

**Antes de começar, leia a seção "Revisão do plano (12/12/2026)" do `research.md`**: ela resume o que a
leitura do código do Capacitor 9.2.0 já confirmou e o que só o aparelho resolve. Regras que saíram de lá e
valem para a casca: `allowNavigation` com o host puro; a casca nunca lê o cofre nem escuta o toque no
aviso; `offline.html` em HTML puro, sem plugin; nada de `server.url`; nenhuma função do aparelho em iframe.

Se um item falhar, não contorne em silêncio: escreva o que falhou, o que tentou (no máximo duas tentativas
pelo mesmo caminho) e a alternativa que você recomenda. É isso que a sessão do Windows precisa para
corrigir o plano antes de escrever o servidor.

Confira cada suposição na documentação **atual** do Capacitor 9 e dos plugins antes de escrever (a linha 9
saiu em 30/11/2026 e mudou rápido): não responda de memória.

## Passo 2 — a casca de verdade (depois do protótipo aprovado)

Só comece quando o `prototipo.md` estiver enviado e a sessão do Windows tiver respondido nele (seção
"Resposta do Windows"). **Respondido em 14/12/2026: liberado.** As decisões que saíram do protótipo estão
naquela resposta e valem sobre o que este roteiro dizia antes (`BIOMETRY_CURRENT_SET`, `MantoCookies`,
conferência do 502 antes de navegar, `<queries>` da câmera, `SystemBars`, `backgroundColor`, lista de
plugins). Aí o trabalho é o item 5 da "Ordem de construção" do `plan.md`:

- tela de escolha (Sistema, Portal, Privacidade, Fale com a Manto), em 390 px, com o tema da Manto (preset
  do Tailwind copiado de `frontend/packages/ui/tailwind-preset.ts`: `mobile/` não importa pacotes do
  workspace);
- conferência de rede antes de navegar e tela "Sem conexão";
- as chaves de `Preferences` da tabela 4 de `contracts/api.md`; a casca **nunca** lê o segredo;
- ícone, tela de abertura, área segura, teclado, voltar do Android;
- `mobile/prototipo/` é apagado no commit que fecha a casca.

Depois vêm os avisos (Entrega 2: precisa dos arquivos do Firebase, que o dono baixa e copia à mão para
`mobile/android/app/` e `mobile/ios/App/App/`, fora do git) e o envio às lojas (Entrega 4, `quickstart.md`
parte C, com a conta de desenvolvedor do dono no Xcode).

## Como as duas sessões conversam

Pelo repositório. Você escreve em `prototipo.md` e envia a branch; a sessão do Windows lê, responde no
mesmo arquivo e envia. Antes de começar o dia: `git pull --rebase origin 386-app-celular`. Nenhuma das
duas mexe nos arquivos da outra.
