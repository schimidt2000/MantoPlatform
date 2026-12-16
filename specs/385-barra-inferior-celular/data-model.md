# Modelo de dados — 385

Sem entidade, tabela ou migration. A feature só lê o que o front já recebe em `/api/auth/me`
(`roles`, `impersonating` e os sinalizadores que o menu já usa).

## Tipos novos (front-end)

- **`ItemDaBarra`** (`@manto/ui`): `key`, `label` (uma palavra), `icon`, `href?` (navega) ou
  `onSelect?` (abre a busca ou o Mais), `active`, `badge?` (número; ≤ 0 não aparece, > 9 vira "9+"),
  `ariaLabel?`.
- **`ATALHO_POR_PAPEL`** (`navigation.tsx`): lista ordenada `{papel, chave do menu, rótulo curto}`.
  A ordem é a precedência:

  | Ordem | Papel | Chave do menu | Rótulo |
  |---|---|---|---|
  | 1 | SUPERADMIN | `novo-evento` | Novo |
  | 2 | COMERCIAL | `novo-evento` | Novo |
  | 3 | FINANCEIRO | `pagamentos` | Pagamentos |
  | 4 | CASTING | `talents` | Talentos |
  | 5 | FIGURINO | `figurinos` | Figurinos |
  | 6 | MARKETING | `marketing-painel` | Marketing |
  | 7 | ARTISTA_3D | `3d-fila` | Impressão |
  | 8 | REVENDEDOR_EDUCAMANTO | `educamanto` | EducaManto |
  | — | ENSAIO | — | (sem atalho) |

  Regra: vale a primeira linha cujo papel está nos papéis efetivos e cuja chave está visível para a
  pessoa (em `linhasDoMenu`, ou em `acaoNovoEvento` para o "+"). Nenhuma linha vale = sem atalho.

## Invariantes (provados no `verify_385.py`)

1. Todo `href` da barra está em `enderecosDoMenu(user)` ou é `/events/new` com `acaoNovoEvento`
   não nulo.
2. No máximo um item da barra fica `active`. "Mais" é o ativo só quando nenhum outro é.
3. Início some só para quem o menu já não o mostra (Revendedor).
