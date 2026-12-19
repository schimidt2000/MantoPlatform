# Contrato — `GET /api/busca`

## Requisição

`GET /api/busca?q=<termo>`

- Sessão obrigatória (`api_login_required`): sem sessão, **401** no envelope `json_error`.
- `q` ausente, vazio ou curto: **200** com `grupos: []` (não é erro).
- `q` com mais de 200 caracteres é cortado em 200.
- Não há outro parâmetro. Nenhum parâmetro escolhe tipo nem papel.
- Liberado a quem só é Revendedor EducaManto (`_REVENDEDOR_ALLOWED_API`).

## Resposta 200

```json
{
  "q": "julia",
  "minimo": 2,
  "tipos": ["eventos", "talentos", "figurinos", "pedidos"],
  "grupos": [
    {
      "tipo": "eventos",
      "rotulo": "Eventos",
      "melhor": 2,
      "total": 7,
      "ver_todos": "/agenda?q=julia",
      "itens": [
        {
          "tipo": "eventos",
          "id": 1574,
          "titulo": "Aniversário da Júlia — Frozen",
          "contexto": "Vila Mariana, São Paulo",
          "quando": "2026-12-19T15:00:00",
          "numero": "#1574",
          "selos": [],
          "miniatura": { "forma": "icone", "url": null },
          "href": "/events/1574",
          "qualidade": 2
        }
      ]
    }
  ]
}
```

- `tipos`: todos os tipos que a pessoa recebe, na ordem do registro, mesmo com termo vazio. O front
  usa para a frase "Busque por…" e para filtrar os Recentes.
- `grupos`: só os que têm resultado, ordenados por `melhor` e depois pela ordem do registro.
- Tipo que a pessoa não recebe não aparece em `tipos` nem em `grupos`.
- Campo opcional novo é sempre opcional no TypeScript (`docs/00` §6, item 21).

## Matriz de autorização (papel efetivo)

| `tipo` | Rótulo | `pode(leitor)` | Colunas de texto | Colunas de dígitos | Regra espelhada |
|---|---|---|---|---|---|
| `eventos` | Eventos | todo logado | `title`, `location`; `clients.name` se `ve_cliente` | `clients.phone` se `ve_cliente` | `/api/agenda/search` exige só login; `agenda.py:74-83` |
| `clientes` | Clientes | `ve_cliente` | `name`, `email`, `company` | `phone`, `cpf`, `cnpj` | `_require_vendas`, `clientes_read.py:28` |
| `talentos` | Talentos | não `so_revendedor` | `full_name`, `artistic_name` | `phone`; `cpf` se `ve_cpf_do_talento` | `/api/talents/directory` (login) + `TALENT_SENSITIVE_FIELDS` |
| `figurinos` | Figurinos | não `so_revendedor` | `character_name`, `tags` | — | `/api/figurino` (login) |
| `orcamentos` | Orçamentos | COMERCIAL, SUPERADMIN | `client_name`, `event_location` | — (número por `#N` não vale aqui) | `_require_vendas`, `orcamento_read.py:43` |
| `pre_contratos` | Pré-contratos | `ve_cliente` | `contact_name` | `contact_phone`; `event_date` por data | `formularios_admin_read.py:34` |
| `conversas` | Conversas | `usa_conversas` | `nome_perfil`, `usuario`, `clients.name` | `telefone` | `pode_conversas` + `canais_ligados` |
| `temas` | Temas | SUPERADMIN | `catalog_items.name`, `catalog_characters.name` | — | `/api/admin/catalogo` (Superadmin) |
| `fornecedores` | Fornecedores | FINANCEIRO, SUPERADMIN | `nome` | — | tela `/gastos/fornecedores` (`financeiro`) |
| `usuarios` | Usuários | SUPERADMIN, FINANCEIRO | `name`, `email` | — | `_require_users_access`, `admin_users_read.py:25` |
| `pedidos` | Pedidos de figurino | não `so_revendedor` | `title`, `description` | — | `require_producao_access` |

O grupo **Telas** (`tipo: "telas"`) é montado no navegador e não passa por este endpoint.

Regras que valem para todas as linhas:

- Nenhuma linha traz valor em dinheiro, cachê, salário, PIX, CPF, CNPJ ou RG.
- O evento só traz o nome da cliente (dentro de `contexto`) quando `ve_cliente`.
- Registro inativo (talento que não é `active`, fornecedor arquivado, tema inativo, usuário inativo)
  vem depois dos ativos, com o selo da situação.
- Evento cancelado vem por último, com o selo "Cancelado": dentro do grupo a ordem é o que está de
  pé, depois a qualidade, depois o desempate do tipo (FR-023). O número exato do evento vem primeiro
  mesmo cancelado.
- `#N` consulta só a fonte que tem número (eventos) e casa só pelo número; `N` sem o "#" também casa
  título, telefone e documento.

## Erros

| Situação | Resposta |
|---|---|
| Sem sessão | 401 `{"error": {"message": "Não autenticado"}}` |
| Uma fonte estoura | 200; o grupo dela é omitido; `logger.warning` com o tipo |
| Todas as fontes estouram | 200 com `grupos: []` (o front não distingue de "nenhum resultado"; o log distingue) |

O endpoint não devolve 403: não existe "você não pode buscar", existe "este tipo não é seu".

## Textos (app interno, Princípio XV)

| Onde | Texto |
|---|---|
| Campo (rótulo acessível) | "Buscar no sistema" |
| Campo (placeholder) | "Buscar…" |
| Botão do desktop na barra lateral | "Buscar…" + chip "Ctrl K" |
| Campo vazio, dica | "Busque por evento, talento, figurino ou tela." (montada pelos `tipos`) |
| Um caractere | "Digite ao menos 2 caracteres." |
| Cabeçalho dos recentes | "Recentes" / botão "Limpar recentes" |
| Sem resultado | "Nenhum resultado encontrado para “termo”." |
| Erro | "Não foi possível buscar. Tente novamente." / botão "Tentar novamente" |
| Mais resultados com lista | "Ver todos em Agenda" (o nome do módulo) |
| Mais resultados sem lista | "e mais 12" |
| Fechar | "Fechar busca" (rótulo acessível) |
| Selos | "Cancelado", "Inativo", "Arquivado", "Pendente" |
| Motivo | "pelo CPF", "pelo CNPJ", "pela empresa" |

Rótulos dos grupos: Telas, Eventos, Clientes, Talentos, Figurinos, Orçamentos, Pré-contratos,
Conversas, Temas, Fornecedores, Usuários, Pedidos de figurino.

## Contrato do shell (`@manto/ui`)

```ts
// AppLayoutProps
busca?: (acoes: { aberta: boolean; fechar: () => void }) => ReactNode;
navHeader?: (onNavigate: () => void, abrirBusca: () => void) => ReactNode;
```

Sem `busca`, a camada "Buscar" segue como na 385 (`navHeader` + `SidebarNav`). O segundo argumento de
`navHeader` é novo e opcional para quem já passa a função.
