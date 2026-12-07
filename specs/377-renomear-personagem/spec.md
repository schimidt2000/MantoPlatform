# 377 — Alterar o nome de um personagem

**Branch**: `377-renomear-personagem` (da `main`) · **Created**: 2026-12-07 · **Status**: Em produção (07/12/2026, lote 377 + 378) ·
**Migration**: nenhuma · **Nível**: 2 (correção: ajuste de tela num domínio, sem migration nem endpoint novo)

## O pedido

Em 07/12/2026 a Gabi (Superadmin) mandou ao dono, pelo WhatsApp, um print do painel de Personagens de um tema
(Florelo, Belora, Pômpel, Melina): "tem q colocar um botao para alterar o nome", "pq agora eu tenho q excluir e
refazer td". O painel não tinha como trocar o nome de um personagem depois de criado. Para corrigir um nome,
ela tinha de excluir o personagem e criar de novo, e perdia junto a foto, a ficha de figurino e a página própria.

## O que muda

- No painel de Personagens do gerenciador (`/admin/catalogo/:id/editar`), um lápis (✎) ao lado do nome de
  cada personagem abre, abaixo da linha, o campo "Nome do personagem" com **Cancelar** e **Salvar nome**.
  Enter salva e Esc cancela. O campo ocupa a largura toda da linha porque, a 390 px, a coluna do nome é
  estreita demais para um campo de texto.
- Usa o `PATCH /api/admin/catalogo/personagens/<id>`, que já aceitava `name`, só para Superadmin, e recusa
  nome vazio com 400. O backend não muda.
- O slug do personagem **não** muda: é o endereço já publicado. Foto, ficha, posição e página própria ficam
  como estão. O nome do item da página própria, quando o personagem tem uma, é outro cadastro e continua
  sendo editado no formulário desse item.

## Verificação

`verify_377.py` no espelho `manto_377` (dump de produção de 07/12 02h + `flask db upgrade` até `f376a1b2c3d4`):

1. Superadmin troca o nome: grava (conexão separada), tira os espaços das pontas, e slug, foto, ficha, posição
   e página própria ficam iguais.
2. Nome vazio: 400, o nome antigo fica. (DEVE falhar)
3. Comercial e sem login: 403 e 401, o nome fica. (DEVE falhar)
4. Limpeza.

Tela aberta a 375 px e no desktop: o lápis abre o campo, o nome salvo aparece na linha e no banco.

## Fora de escopo

- Trocar o nome direto na lista do catálogo (`CatalogTreeView`): o nome do tema ali já abre o gerenciador,
  onde o lápis está.
- Mudar o slug junto com o nome.
