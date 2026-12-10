# 365b — Fotos aprovadas na conferência entram pelo "Recuperar fotos"

**Branch**: `365b-fotos-conferidas` (da `main`) · **Created**: 2026-12-08 · **Status**: Em produção (09/12/2026 ~23h26) ·
**Migration**: nenhuma · **Nível**: 2 (hotfix da 365: mesmo domínio, mesmo endpoint, sem migration)

## O pedido

A Gabi conferiu os personagens do catálogo (360) e ficou com a impressão de que as observações dela não
foram levadas em conta. A análise de 08/12/2026 mostrou três causas:

- os 170 personagens que ela acrescentou à mão nasceram **sem foto**, porque a tela de acrescentar só pede o nome;
- 4 observações ficaram sem solução (Árvores de Natal, casal Nevado, Spider-Gwen, Tico);
- 191 personagens antigos apontam para foto que se perdeu, e ninguém clicou em "Recuperar fotos" (365).

Refizemos a leitura das fotos, a Gabi conferiu a página com as propostas e respondeu, no WhatsApp, em
08/12 às 16h32: "Tudo certo, pode gravar." O dono repassou o OK.

O caminho da 364 (`ajustes_conferencia.json`) não serve: só mexe em item ainda não gravado, e todos já foram.

## O que muda

- `app/admin/dados/fotos_conferidas.json`: as 188 linhas aprovadas. 177 dão foto a personagem que está sem,
  2 trocam um recorte ruim (Sra. Algodão Doce, Petit Poá) e 9 criam os personagens do tema "Árvores de Natal
  (Pernas de Pau)". Gerado por `C:\tmp\catalogo_personagens\gera_fotos_conferidas.py` a partir das saídas
  da leitura.
- `app/admin/catalog_foto_ops.py`: `recuperar_lote` grava essas linhas depois das fotos perdidas, no mesmo
  lote de 40; `resumo_das_fotos_perdidas` passa a devolver `conferidas`. Travas: a linha simples só vale para
  personagem **sem foto**; a troca só vale enquanto a foto atual for o arquivo citado; o personagem novo só
  nasce se o tema não tiver um com esse nome. Personagem renomeado ou excluído fica de fora. Por isso repetir
  não faz nada e foto enviada à mão nunca é trocada.
- Visão Personagens do gerenciador: o aviso e o botão "Recuperar fotos" aparecem também quando só há foto
  conferida a gravar, e o texto conta as duas coisas.
- `verify_365.py`, cenário 11: a resposta agora traz `conferidas`.

## Verificação

`verify_365b.py` é o ensaio da gravação real: roda o arquivo inteiro num espelho descartável (`manto_365b`,
cópia do `manto_380`, dump de 07/12), com as fotos da galeria baixadas da produção. 8/8 em 08/12/2026:
186 conferidas gravadas (as 188 menos as duas travadas de propósito pelo verify), 191 perdidas tratadas
(176 refeitas, 15 sem foto), comercial 403 e sem login 401. `bash specs/365b-fotos-conferidas/ensaio.sh`
recria o espelho e roda. Typecheck das três SPAs limpo; `ruff check` limpo.

**Não conferido**: a tela não foi aberta no navegador (só o texto do aviso mudou).

## Fora de escopo

- Os 8 que continuam sem foto por falta de foto boa (Pato Donald, Tico e Teco; pirata de tricórnio preto;
  Perna de Pau do item 620; Tigre; Glinda; Sherlock Holmes): precisam de foto nova do marketing.
- Um "Escolher foto" na tela do personagem e a lista de retorno por observação.
- Se alguém excluir um personagem criado por este arquivo, ou tirar a foto de um deles, o aviso volta a
  contar a linha como pendente. Quando isso atrapalhar, a linha sai do arquivo.
