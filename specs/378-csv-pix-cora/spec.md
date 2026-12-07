# Correção 378 — CSV de Pix em lote do Cora na Planilha de Pagamentos

**Branch**: `378-csv-pix-cora` (da `main`, `696156e7`) · **Created**: 2026-12-07 · **Status**: Em produção (07/12/2026, lote 377 + 378) ·
**Migration**: nenhuma · **Nível**: 2 (ajuste num domínio, só frontend, sem endpoint novo) — constituição,
Princípio VI

## O pedido

"Preciso de um botão na planilha de pagamentos que exporte o csv compativel com o cora, por favor" (dono,
07/12/2026). Hoje o financeiro copia item por item da Planilha para o Cora; o lote do 13º de 05/12 foi montado à
mão (`pix-lote-cora-05-12-2026.csv`).

O formato vem do próprio Cora: o assistente do Cora Web, pedido de "pagamento de pix em lote" em 05/12/2026,
respondeu "envie uma planilha em CSV com as colunas nome, chave e valor (descrição é opcional), com até 100
lançamentos". O arquivo de 05/12 seguiu isso: `nome,chave,valor,descricao`, UTF-8 sem BOM, CRLF, valor com ponto
decimal (`25000.00`), telefone com `+55`, CPF e CNPJ só com dígitos, descrição sem acento.

## O que muda

- **Botão "Exportar para o Cora"** ao lado do "Exportar CSV" (vira "Exportar seleção para o Cora" com itens
  marcados). Monta o CSV no navegador com o que a tela já carregou; nenhuma rota nova.
- **O que entra**: com seleção, os itens selecionados menos os já pagos; sem seleção, os **pendentes** da lista
  visível (Não pago e vencido; a busca e o cartão-filtro valem). No banco e futuro ficam fora do automático: No
  banco já foi lançado no banco, e exportar de novo é pagar duas vezes. Quem quiser, seleciona.
- **Um Pix por chave**: a mesma chave em vários itens (três cachês no mês) vira uma linha, somada em centavos. A
  descrição diz o que é ("Cache 01/12 + 03/12", "Salario 05/12", "3 pagamentos (Cache + Salario)"), sem acento,
  sem vírgula e com até 140 caracteres.
- **Chave Pix no formato do DICT**: o tipo gravado no cadastro manda; sem tipo (gasto, BV, conta recorrente), a
  forma decide; 11 dígitos sem tipo é CPF se o dígito verificador fecha, senão celular. Chave impossível fica de
  fora.
- **Resumo na tela** até ser fechado ou o mês mudar: "CSV do Cora baixado: N Pix · R$ X", o nome do arquivo e a
  lista do que ficou de fora com o motivo (já está pago, valor zerado, sem chave Pix, chave Pix inválida). Acima de
  100 Pix nada baixa e a tela pede para exportar em partes.

Código: `frontend/apps/internal/src/lib/coraCsv.ts` (puro, sem `@manto/ui`, para o verify rodar o mesmo módulo no
node), `components/Pagamentos/ResumoLoteCora.tsx` e `pages/PagamentosPage.tsx`.

## Verificação

`specs/378-csv-pix-cora/verify_378.py` (empacota `cora_runner.ts` com o esbuild do frontend e roda no node) —
**8/8** no espelho `manto_378` (dump de produção de 07/12 02h + `flask db upgrade` até `f376a1b2c3d4`):

1. chave Pix normalizada nos formatos do cadastro, e chave impossível recusada (deve falhar: CPF com dígito
   errado, texto solto, 9 dígitos);
2. valor em centavos, sem erro de ponto flutuante (0,10 + 0,20 = `0.30`);
3. lote sintético: agrupa por chave, separa o que fica de fora com o motivo, cabeçalho exato, CRLF, sem BOM,
   nome com vírgula entre aspas;
4. o que entra com e sem seleção;
5. planilhas reais de out, nov e dez/2026: toda chave com forma de chave Pix, sem chave repetida, CPF com dígito
   certo, total igual à soma dos itens que entraram, todo pendente no arquivo ou na lista de fora (dezembro: 132
   pendentes → 80 Pix, 2 de fora por valor zerado);
6. sem papel financeiro, `GET /api/financeiro/pagamentos` é 403 (deve falhar);
7. gabarito: as 12 chaves do lote do 13º de 05/12, montado à mão, saem iguais a partir do cadastro.

Tela aberta a 1280 px e a 390 px: arquivo capturado no navegador (80 linhas, cabeçalho, CRLF, sem BOM), resumo
com a lista de fora, seleção só de pagos sem download, sem rolagem lateral, fechar com 44 px no celular.
`npm run typecheck` limpo; `ruff check` limpo no verify.

## Fora de escopo

- Marcar os itens como No banco a partir do resumo (o lote da barra de seleção já faz).
- Enviar o lote ao Cora pela API (o Cora não oferece, e o envio é do dono).
- Corrigir chave Pix ruim no cadastro: a tela só aponta.
- Não conferido: um upload de verdade no Cora. O formato é o que o assistente do Cora pediu em 05/12.
