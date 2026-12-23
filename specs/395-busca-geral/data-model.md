# Modelo de dados — Feature 395

Nenhuma tabela, coluna ou índice novo. O que existe aqui são formas em memória e no JSON.

## `Termo` (`app/busca/texto.py`, imutável)

| Campo | Tipo | Regra |
|---|---|---|
| `bruto` | `str` | o que chegou, cortado em 200 caracteres |
| `palavras` | `tuple[str, ...]` | sem acento, minúsculas; até 6; cada uma com até 60 caracteres |
| `frase` | `str` | `" ".join(palavras)` |
| `digitos` | `str` | só os dígitos de `bruto` |
| `so_numeros` | `bool` | não há letra em `bruto` |
| `numero` | `int \| None` | `bruto` casa `#?\d{1,9}` |
| `data` | `tuple[int, int, int \| None] \| None` | dia, mês, ano |
| `consultavel` | `bool` | `len(frase) >= 2` ou `numero is not None` |

## `Leitor` (`app/busca/acesso.py`, imutável)

| Campo | Regra |
|---|---|
| `user_id` | `current_user.id` |
| `papeis` | efetivos: só o simulado quando Superadmin real em "Ver como"; senão os reais |
| `so_revendedor` | os papéis **reais** são exatamente `{REVENDEDOR_EDUCAMANTO}` |
| `ve_cliente` | COMERCIAL, FINANCEIRO ou SUPERADMIN |
| `ve_cpf_do_talento` | CASTING ou SUPERADMIN |
| `edita_figurino` | FIGURINO ou SUPERADMIN |
| `usa_conversas` | COMERCIAL ou SUPERADMIN, **e** algum canal ligado |
| `tem(*papeis)` | algum dos papéis está em `papeis`; SUPERADMIN efetivo passa em tudo |

## `Linha` (um resultado)

| Chave JSON | Tipo | Presença |
|---|---|---|
| `tipo` | `str` | sempre |
| `id` | `int` | sempre |
| `titulo` | `str` | sempre |
| `contexto` | `str` | sempre (pode ser `""`) |
| `quando` | `str` ISO, horário de parede de São Paulo | eventos, orçamentos, pré-contratos |
| `numero` | `str` (`"#1574"`) | eventos |
| `selos` | `list[str]` | sempre (pode ser `[]`) |
| `miniatura` | `{"forma": "redonda" \| "quadrada" \| "icone", "url": str \| None}` | sempre |
| `motivo` | `str` | só quando casou por campo que a linha não mostra |
| `href` | `str` | sempre; endereço interno da SPA |
| `qualidade` | `int` (−1 a 3) | sempre |

## `Grupo`

| Chave JSON | Tipo | Regra |
|---|---|---|
| `tipo`, `rotulo` | `str` | do registro de fontes |
| `itens` | `list[Linha]` | até 5 |
| `total` | `int` | quantos casam ao todo |
| `ver_todos` | `str \| None` | endereço da lista filtrada, só quando `total > len(itens)` e a lista aceita o termo |
| `melhor` | `int` | menor `qualidade` do grupo |

## Recente (só no navegador)

Chave `manto.busca.recentes.<userId>` em `localStorage`: lista de até 8 objetos
`{tipo, id, titulo, contexto, numero?, miniatura, href, em}` (`em` = instante em que foi aberto). O
grupo Telas grava com `tipo: "telas"` e `id` igual à chave da linha do menu. Item repetido sobe para
o topo em vez de duplicar. JSON corrompido vale como lista vazia.
