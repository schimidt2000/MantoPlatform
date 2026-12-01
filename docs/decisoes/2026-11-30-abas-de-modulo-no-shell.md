---
data: 2026-11-30
situacao: vigente
feature: "367"
dominio: outro
---

# Página irmã vira aba, e quem desenha a aba é o shell

## Contexto

O menu lateral do app interno chegou a 47 itens para o Superadmin e 27 para a Comercial. Cada tela nova ganhava
um item, e páginas do mesmo assunto ficavam espalhadas (a calculadora de orçamento em "Ferramentas", o histórico
ao lado, a configuração de preços duas linhas abaixo). O dono pediu: "veja quais você unificaria e por quê; hoje
está difícil de achar as coisas, principalmente para superadmins e comercial".

Juntar páginas pedia um lugar para as irmãs aparecerem. Havia um precedente feito à mão: a 225f pôs produção,
conserto e compra num item só, com o recorte por aba e a aba no endereço.

## Decisão

- A estrutura do menu tem três níveis, declarados num arquivo só (`frontend/apps/internal/src/lib/navigation.tsx`):
  grupo → item → aba. Página irmã nova entra como **aba** de um item existente, com a mesma regra de
  visibilidade que teria como item. Não se cria item de menu para página irmã.
- Cada aba é uma **rota que já existia**. Juntar páginas não muda endereço nenhum.
- Quem desenha a barra de abas é o **shell** (`AppShell` → `AbasDoModulo`), acima do `<Outlet/>`. As páginas não
  sabem que são abas; nenhuma delas foi editada para isso.
- A barra só aparece quando a pessoa vê duas ou mais abas e o endereço é a raiz de uma delas. Página de detalhe
  fica sem barra, com o item do menu marcado. Com uma aba só, o item é um link direto.
- A visibilidade no menu repete a regra de cada rota (papel efetivo, "Ver como", sinais do servidor). O que
  depende de sinal que só a API da página devolve **não** vira aba (Pós-evento e Aniversários de Clientes
  dependem de `flags.pode_editar_base`): o menu não decide RBAC que o servidor não mandou.
- O `AppLayout` (`@manto/ui`) continua sem conhecer router, papel ou busca: ganhou grupo recolhível
  (`collapsible`, `collapseStorageKey`) e um espaço fixo acima dos grupos (`navHeader`), que o app preenche com
  a busca "Ir para…", o botão da Agenda (o item marcado com `destaque`) e o "+" de "Novo evento".
- `specs/367-menu-e-inicio/verify_367.py` compara, pessoa a pessoa (256 combinações de papel e sinal), os
  endereços do menu novo com os do menu de antes: ninguém perde, ninguém ganha.

## Alternativas descartadas

- **`<Tabs>` do `@manto/ui` dentro de cada página** — cerca de 30 páginas editadas e a regra de papel escrita
  duas vezes (no menu e na página). A próxima página irmã seria esquecida num dos dois lugares.
- **Rotas aninhadas com um layout por módulo** — mexe em `App.tsx` inteiro e muda a montagem das páginas; não
  cabia na noite do lote e não trazia ganho para quem usa.
- **Paleta de comandos em diálogo (cmdk)** — dependência nova e mais uma camada flutuante; a busca dentro do
  próprio menu resolve "achar pelo nome" reaproveitando o desenho dos itens.

## Consequências

- A barra de abas fica **acima** do título da página (`PageHeader`), e alguns títulos repetem o nome da aba
  ("Calculadora de Orçamento" sob a aba "Calculadora"). Padronizar títulos é o que sobrou da dívida 146.
- Tela nova irmã de outra: uma entrada em `tabs` no `navigation.tsx`; o verify acusa se o endereço não existir
  em `App.tsx`.
- Quem muda a regra de acesso de uma rota muda também a `isVisible` da aba — o menu segue sendo espelho, não
  portão.
