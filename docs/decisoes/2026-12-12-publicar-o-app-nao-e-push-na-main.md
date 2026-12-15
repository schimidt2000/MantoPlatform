---
data: 2026-12-12
situacao: vigente
feature: "386"
dominio: infraestrutura
---

# Publicar o app não é push na main

## Contexto

Até a 386, "publicar" tinha um significado só: merge na `main` e `git push origin main`, com o Render
trocando o serviço em cerca de um minuto. O aplicativo de celular tem outro caminho: gerar o pacote,
assinar com uma chave que não pode se perder, enviar à loja e esperar a revisão. E quem instalou uma
versão não é obrigado a atualizar.

## Decisão

- Tela e servidor continuam saindo por push na `main`. O app instalado recebe a tela nova na próxima
  abertura, porque carrega o site.
- A casca (`mobile/`) sai por envio às lojas, feito no Mac, só quando ela própria muda: plugin,
  permissão, ícone, versão do Capacitor. O procedimento mora no `DEVELOPMENT.md`, "Publicar o app".
- Chave de envio do Android, `.p8` da Apple, `google-services.json`, `GoogleService-Info.plist` e o
  JSON da conta de serviço ficam fora do git e fora do Windows: gerenciador de senhas do dono e a
  máquina que gera o pacote.

## Alternativas descartadas

- **Gerar e enviar o app a cada push** — a revisão das lojas leva dias e a casca quase nunca muda.
- **Guardar as chaves cifradas no repositório** — perder a senha da cifra tem o mesmo custo de perder
  a chave, e um vazamento do repositório passaria a ser vazamento da identidade do app.

## Consequências

- O servidor e as SPAs têm de conviver com cascas antigas: resposta nova não pode quebrar casca velha,
  e função que a casca instalada não tem some da tela ou cai no comportamento do navegador
  (`temPlugin()`, `versaoDaCasca()`). `app_aparelhos.versao_casca` diz quando uma versão saiu de uso.
- `.gitignore`, o gancho `scripts/hooks/checar_segredos.py` e o `deny` do `.claude/settings.json`
  conhecem os nomes dos arquivos de chave. `git add -A` continua proibido.
- `mobile/**` está fora do `buildFilter` do `render.yaml`: mexer na casca não reinicia nada.
- O APK de depuração serve só para teste por cabo (`adb`). Não se repassa: ele confia em
  certificado instalado pelo usuário, o que o pacote da loja não faz.

## Fontes

- `docs/03`, entrada 386 · constituição, "Operação e Deploy" (emenda 3.4.0).
- `specs/386-app-celular/research.md` (D17, D18, D21) · `DEVELOPMENT.md`, "Publicar o app".
