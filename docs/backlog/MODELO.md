# MODELO — plano e dúvidas de um item do backlog

Cada item pendente do `docs/specs/PLANO_BACKLOG_SETEMBRO.md` ganha um arquivo nesta pasta seguindo este
modelo, **antes** do `/speckit-specify`. O objetivo é que o dono leia, responda as dúvidas da
seção 7 e decida a ordem — e que o `/speckit-clarify` da feature nasça com quase nada a perguntar.
Os títulos das seções são fixos (os revisores procuram por eles). Prosa quebrada em ~100 colunas,
em português, como os outros docs. Nada de dado pessoal (nome de cliente, telefone, e-mail, CPF,
chave PIX): o espelho tem gente de verdade.

---

# <Nome provisório da feature> — plano e dúvidas

> **Onda** N · **Nível** 1 ou 2 (constituição VI) · **Tamanho** P/M/G, com o porquê (arquivos,
> telas, migrations) · **Migration** sim / não / provável · **Decisões que governam** D… ·
> **Estado** planejado / rascunho pronto / em andamento · **Base** `main` em `f6ad283`
> (01/10/2026) · **Escrito em** 01/10/2026 · **Conferido** ver seção 11

Resumo em até cinco linhas: o que o dono ganha, o que muda para quem usa, e a maior dúvida aberta.

## 1. O pedido

Nas palavras do dono: a nota do Keep como está transcrita no `docs/specs/PLANO_BACKLOG_SETEMBRO.md`
(seções "Fatos conferidos", "Recontagem", "Decisões do dono") — copiar, não parafrasear. O que a
triagem acrescentou vai em itálico. Listar as decisões D… que governam o item, com o texto.

## 2. O que existe hoje

Fatos conferidos **no código desta base**, um por bullet, com `arquivo:linha`. Cada bullet diz o
que o código faz HOJE, não o que deveria fazer. O `PLANO_BACKLOG_SETEMBRO.md` foi escrito contra
a `main` em `14cec75`; a 303 mexeu em `app/calendar/*`, `app/api/agenda*`, `cancel_ops.py`,
`notificacoes_ops.py` e no portal — toda linha citada se abre de novo. Marcar `[texto que mente]`
onde docstring, texto de ajuda ou `docs/0X` contradiz o código.

## 3. Números (espelho `manto_local`, dump de 30/09/2026, só leitura)

Contagens que decidem escopo ou tamanho, cada uma com a consulta SQL usada (para repetir em
produção, só leitura, antes do specify). Sem dados pessoais. Se o número depende de produção
(ex.: uso de um botão desde o deploy de ontem), dizer "recontar em produção" e por quê.

## 4. Desenho proposto

Backend / Frontend interno / Portal ou público / Docs. O que **reusar** (Princípio I) com
`arquivo:linha`. O que **não** fazer e por quê. Contrato (shape do payload) de todo endpoint novo
ou alterado, com o RBAC de cada um (Princípio XIII: quem pode, e o que recebe quem não pode — 403
ou 404). Campo novo em payload consumido por outro app nasce opcional no TypeScript e neutro
quando ausente (deploy cruzado: backend e frontend sobem separados no Render).

## 5. Arquivos a tocar

Lista agrupada (backend / frontend / portal / docs / scripts), com o motivo de cada arquivo.

## 6. Verificação

Cenários do `verify_NNN.py` (contra o `manto_local`, com `DATABASE_URL` de `.local-db-url`,
`FLASK_ENV=development`, `MANTO_SEM_THREADS=1`): os de leitura, os de escrita (conferidos por
conexão separada — hotfix 257), os **"deve falhar"** de RBAC, e os de regressão (o que não pode
quebrar). Portões além do verify: `npm run typecheck`, `ruff check`, tela aberta (mobile se
superfície pública), e-mail real travado.

## 7. Dúvidas de implementação (para o dono responder)

Só decisão de **negócio** que muda escopo ou regra. Decisão técnica é do agente (seção 8). Não
reabrir D1–D36 nem o que o dono já contrariou. Não perguntar o que o código ou o espelho
respondem. Lição da 303: proposta "na direção segura" que mexe em regra de negócio vai como
pergunta, não como texto já escrito. Formato de cada dúvida:

### Q1 — <pergunta inteira, terminando em ?>

**Por que importa:** uma frase com o que muda na entrega ou no dinheiro.

**Recomendado:** Opção X — motivo em uma ou duas frases.

| Opção | Descrição |
|---|---|
| A | … |
| B | … |
| C | … (até E) |

**Resposta do dono:** _(em branco)_

## 8. Premissas que tomei sozinho

Decisões técnicas e de desenho tomadas sem perguntar; o dono só precisa dizer se discorda.

## 9. Dependências e encavalamento

Outros itens do backlog que tocam os mesmos arquivos, tabelas ou telas; o que precisa subir
antes; o que pode subir junto; conflito de migration; e o que da 303 (já em produção) este item
reaproveita ou altera.

## 10. Esteira e tamanho

Nível e por quê (migration? endpoint novo? tela nova? mais de um domínio?); comandos da esteira;
estimativa de tarefas por fase; migrations; scripts que o dono roda no Shell do Render
(`--execute` não passa por SSH); agrupamento de deploy sugerido (deploys à noite, em lote).

## 11. Conferência

Preenchido pelos revisores, em blocos datados, **append-only**: o que foi refutado e corrigido, o
que ficou sem conferir e por quê, perguntas removidas ou acrescentadas.
