---
data: 2026-12-12
situacao: vigente
feature: "386"
dominio: esteira
---

# O que é do aparelho só se prova no aparelho: o roteiro é portão

## Contexto

A verificação da Manto é o `verify_NNN.py` contra o espelho e a tela aberta no Browser pane. Nenhum
dos dois alcança o que o app tem de próprio: cofre atrás do rosto ou da digital, ponte nativa, cookie
gravado em disco, teclado, área segura, gesto de voltar, câmera. O protótipo do Mac (14/12/2026)
mostrou o tamanho do buraco: uma corrida do Capacitor 9.2.0 fazia a primeira chamada nativa de uma
página ficar sem resposta em 7 de 40 aberturas a frio no Android, sem erro nenhum, e uma entrada
malformada em `allowNavigation` tirava a ponte da página remota em silêncio.

## Decisão

- Servidor se prova no `verify_386.py`. Tela se prova no Browser pane em 390×844, com o dublê de
  `@manto/nativo` (`localStorage["manto.dubla_app"]`, só em desenvolvimento) e sem ele.
- O que é do aparelho se prova pelo roteiro de aparelho (`specs/386-app-celular/quickstart.md`, parte
  B), feito pela sessão do Mac em celular ou emulador e registrado em
  `specs/386-app-celular/aparelho.md`: uma seção por rodada, uma linha por passo.
- Passo não feito em aparelho vira dívida no `docs/05`, com nome. Não se escreve "conferido" por
  `tsc` limpo nem por tela no navegador.

## Alternativas descartadas

- **Testes automáticos de interface (Appium, Maestro)** — infraestrutura nova para uma casca de
  poucas telas; o projeto não tem nem pytest.
- **Confiar no dublê** — ele não imita segurança nenhuma; a "chave do cofre" dele fica em
  `localStorage`.

## Consequências

- Fechar entrega do app tem um passo que esta máquina não faz. O fechamento diz o que ficou sem prova.
- Depois de mexer no `capacitor.config.ts`, na lista de plugins ou na versão do Capacitor, repete-se a
  "Conferência da ponte" do `prototipo.md`, inclusive num build de release.
- O dublê tem um limite conhecido: com ele ligado, `abrirFora` cai no `window.open` original. Link
  para fora se confere com um espião, não pelo destino da aba.

## Fontes

- `docs/03`, entrada 386 · constituição, "Portões de Qualidade" (emenda 3.4.0).
- `specs/386-app-celular/research.md` (D2, D16) · `specs/386-app-celular/prototipo.md`.
