---
data: 2026-12-01
situacao: vigente
feature: "369"
dominio: marketing
---

# Frentes por ocasião; a sugestão lê o formulário ligado

## Contexto

Em 16/11/2026 (345) as frentes eram cinco: Corporativo, Social (15 anos e casamento), EducaManto, Festas e Loja
virtual. Em 01/12 o dono pediu outra divisão: "Festas infantil, Festa de 15 anos, Casamentos, Corporativos,
Festas adultas […] fica mais fácil de categorizar a frente de cada evento", e "adicione também EducaManto e Loja
Virtual". "Social" juntava a debutante e os noivos; "Festas" juntava criança e adulto. Na produção, só 7 eventos
tinham frente gravada, as metas do ano estavam vazias e nada apontava para "social": era o momento barato de
trocar.

O título do evento lista personagens, não a ocasião. O formulário de pré-contrato pergunta a idade do
aniversariante, e 212 eventos ligados a formulário têm essa resposta.

## Decisão

- Sete frentes, nesta ordem: Festa infantil (`festas`), Festa de 15 anos (`quinze_anos`), Casamento, Corporativo,
  Festa adulta (`adulta`), EducaManto e Loja virtual. O slug `festas` continua para a infantil.
- A sugestão da frente lê o título e, sem resposta dele, o formulário ligado mais recente (corporativo; idade até
  12, 15, 18 ou mais). É lida na hora, em Python e em SQL, e nunca gravada sozinha.
- O nome da campanha diz a frente pela primeira palavra: `FESTA`/`INFANTIL`, `15ANOS`, `CASAMENTO`, `CORP`,
  `ADULTO`, `EDU`, `LOJA`.

## Alternativas descartadas

- **Renomear o slug `festas` para `infantil`**: mexeria nas festas gravadas, no calendário e nas campanhas `FESTA`
  sem ganho para quem usa (o rótulo já diz "Festa infantil").
- **Só as cinco do dono, sem EducaManto e Loja**: as vendas da escola e da loja cairiam na festa infantil e
  embaralhariam o custo por venda dela. O dono pediu as sete.
- **Gravar a frente do formulário no evento quando ele se liga**: a vendedora deixaria de conferir, e um
  formulário ligado errado mudaria o painel sem ninguém ver. A aba Comercial já abre marcada; quem salva decide.
- **Coluna com a idade em `form_responses`**: pediria backfill e mudança no envio do formulário. A regra lê o JSON
  e o verify compara Python e SQL em todo evento.

## Consequências

- `calendar/frente_ops.py` continua a única leitura da frente; `frente_sql()` ganhou uma subconsulta em
  `form_responses`.
- Armadilha: a regra em SQL depende de como `formularios_ops` serializa o JSON (`ensure_ascii=False`, `", "`).
  Mudou a serialização? Rode o `verify_369` (cenário 6).
- 13, 14, 16 e 17 anos ficam sem sugestão de propósito: festa de adolescente pode ser de qualquer jeito.
- A festa adulta sem formulário só aparece se a vendedora escolher. Um campo "Tipo de festa" no formulário
  resolveria; ficou fora (sugestão ao dono).

## Fontes

- `docs/03`, entrada 369.
- `specs/369-frentes-por-ocasiao/spec.md` · `app/calendar/frente_ops.py` · `app/constants.py` (`MARKETING_FRENTES`).
- Substitui a lista de frentes da 345 (`docs/03`, entrada 345), sem nota própria.
