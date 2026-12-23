---
data: 2026-12-18
situacao: vigente
feature: "395"
dominio: arquitetura
---

# Busca geral: uma fonte por tipo, o servidor decide, e só casa pelo campo que a pessoa vê

## Contexto

Na barra de baixo do celular (385), "Buscar" e "Mais" abriam o mesmo menu com o campo "Ir para…", que
só encontrava telas. O dono pediu em 18/12/2026 uma busca de tudo: "buscar um artista, um figurino,
um evento; se você precisa do ID do evento, ele aparece; se buscar uma cliente, ela aparece.
Obviamente limitando a cada função: se uma pessoa do Casting procurar uma cliente, não aparecem os
dados da cliente". E avisou: "preciso padronizar várias coisas no sistema".

Não existia busca que cruzasse tipos. Cada tela tinha a sua, com regra de texto própria (sete delas
com `ILIKE` cru, sem tirar acento nem escapar `%`). A busca da Agenda deixava quem não vê cliente
encontrar a festa pelo telefone da cliente: os dados voltavam em branco, mas a festa aparecia, o que
confirma de quem é aquele telefone.

## Decisão

- **Uma fonte por tipo, num registro só.** `app/busca/fontes.py` lista as fontes (evento, cliente,
  talento, figurino, orçamento, pré-contrato, conversa, tema, fornecedor, usuário, pedido de
  figurino). Cada `Fonte` (`app/busca/base.py`) diz quem recebe o tipo (`pode`, sobre o papel
  efetivo), como busca e para onde o "Ver todos" leva. `GET /api/busca` percorre o registro; tipo
  novo é uma fonte nova, sem mexer no endpoint nem na tela.
- **Um registro só casa por uma coluna que o leitor pode ver.** A coluna proibida nem entra na
  consulta: para quem não vê cliente, a tabela de clientes não é juntada ao evento; para quem não é
  do Casting, o CPF do talento não é pesquisado. Tipo que a pessoa não recebe não aparece na
  resposta (nunca 403): "não existe" e "existe, mas não é seu" têm a mesma cara. Nenhuma linha leva
  dinheiro, CPF ou PIX.
- **Uma regra de texto** (`app/busca/texto.py`): sem acento nem caixa, palavras em qualquer ordem e
  em campos diferentes, `%` e `_` literais, número de 4+ dígitos comparado só pelos dígitos
  (telefone, CPF, CNPJ), `#N` é o evento de número N e nada mais, `22/08` é o dia. As telas do menu
  são um grupo a mais, montado no navegador pelo menu que a pessoa já vê (`buscarTelas`).

## Alternativas descartadas

- **Reusar a busca de cada tela e juntar as respostas** — sete regras de texto e sete formatos de
  linha, e a da Agenda vaza a festa pelo telefone da cliente.
- **Mostrar a festa sem os dados da cliente para quem a encontrou pelo nome dela** — é o que a busca
  da Agenda faz; a busca vira um jeito de confirmar quem é cliente e de qual festa.
- **Índice de texto ou extensão no Postgres (`pg_trgm`, `tsvector`)** — as tabelas são pequenas
  (cerca de 6 mil clientes, 2,5 mil orçamentos, poucos milhares de eventos) e a consulta inteira
  responde em menos de 300 ms no espelho; índice novo pediria migration e janela de deploy.
- **Refazer as buscas das telas agora** — muda telas em uso; ficou como dívida (`docs/05`).
- **Guardar "Recentes" no servidor** — a busca não grava nada; os Recentes ficam no aparelho.

## Consequências

- Tipo novo que deva ser encontrado ganha uma `Fonte` em `app/busca/fontes_*.py`, uma entrada em
  `fontes.FONTES` e uma linha na matriz `ESPERADO` do `specs/395-busca-geral/verify_395.py`, que é
  escrita à mão e nunca importada do código.
- Coluna nova pesquisável passa pelo `Leitor` (`app/busca/acesso.py`): se nem todo mundo a vê, ela
  entra na consulta dentro de um `if leitor.<pode>`. O verify desliga esses portões por `mock.patch`
  e exige que os cenários de vazamento acusem.
- A busca segue o "Ver como": o Superadmin simulando Casting recebe o que o Casting recebe. A busca
  da tela da Agenda ainda decide pelo papel real (dívida 309).
- O termo não vai para nenhum log: o Flask registra só o caminho, e o `server.js` mascara a query de
  `/api/busca` na linha de erro do proxy.
- O "Buscar" da barra de baixo deixou de ser o "Ir para…" e o computador ganhou a mesma busca
  (Ctrl+K): a nota [da barra inferior](2026-12-10-barra-inferior-no-celular.md) segue valendo no
  resto.

## Fontes

- `docs/03`, entrada 395.
- `specs/395-busca-geral/spec.md` (FR-006 a FR-015, FR-023) · `specs/395-busca-geral/contracts/busca.md`.
- `app/busca/base.py`, `app/busca/texto.py`, `app/busca/acesso.py`, `app/busca/fontes_eventos.py`.
