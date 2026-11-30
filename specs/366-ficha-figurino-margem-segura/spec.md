# 366 — A ficha de figurino imprime inteira, seja qual for a margem escolhida

**Branch** `366-ficha-figurino-margem-segura` · **Created** 2026-11-30 · **Status** pronta na branch, sem
merge · **Migration** nenhuma · Nível 2 (ajuste de impressão no Figurino, um domínio)

## O pedido

O dono, em 30/11, com foto de uma ficha impressa na Manto: a coluna **M** (Montagem) às vezes sai cortada,
inteira ou em parte. Quem imprime não domina o diálogo de impressão, e o dono não está lá todo dia para
conferir margem, escala e zoom. Ele pediu que a ficha "sempre saia do mesmo jeito" sem depender disso.

## A causa

`app/templates/figurino_print.html` punha toda a margem de segurança no `@page` (`12mm 14mm`) e zerava o
padding da ficha na impressão. O navegador só respeita o `@page` com "Margens: Padrão". Com "Nenhuma"
(ou com o driver deslocando a folha) a tabela encostava na borda do papel, e a primeira coluna a sumir é a M.
O `verify_366` reproduz: o template antigo com "Margens: Nenhuma" põe a tabela a 0,0 mm da borda.

## O que muda

* `@page` vai a `margin: 0`, e a margem passa a ser o padding da própria ficha (`12mm 16mm`). O branco é
  conteúdo, então toda opção de margem imprime igual. A largura em 100% acompanha a área útil quando
  alguém escolhe "Mínimo" ou muda a escala.
* A tabela usa `table-layout: fixed`, o nome da peça quebra linha (`overflow-wrap: anywhere`) e a coluna
  de dados do topo usa `minmax(0, 1fr)`. Nada empurra a ficha para fora da largura da folha.
* De brinde, com margem zero o Chrome não imprime cabeçalho e rodapé (URL e data) por cima da ficha.

## Verificação

`specs/366-ficha-figurino-margem-segura/verify_366.py`: renderiza fichas sintéticas (normal, e compacta
com 20 peças e um nome de 160 caracteres sem espaço), imprime em PDF com o Chrome headless e mede, na
imagem, a distância do primeiro traço até a borda. As duas folhas ficam a 15,7 mm dos dois lados, e cada
ficha cabe numa folha. O cenário que DEVE FALHAR roda o template da `main` com o `@page` zerado e acha
0,0 mm. Resultado: 7/7. Não usa o banco. Escala diferente de 100% e o driver da impressora não entram no
verify (o Chrome headless não os simula); a conferência final é imprimir uma ficha na Manto.

## Fora de escopo

* Gerar a ficha como PDF no servidor (fica de reserva se ainda cortar na impressora da Manto).
* Configurar o computador da Manto (`--kiosk-printing`).
* Escala acima de 100% ou "Ajustar à página" do driver continuam podendo mudar o tamanho da ficha.
