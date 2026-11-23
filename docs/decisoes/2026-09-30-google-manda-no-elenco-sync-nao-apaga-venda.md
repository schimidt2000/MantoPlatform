---
data: 2026-09-30
situacao: vigente
feature: "303"
dominio: agenda
---

# O título do Google Agenda manda no elenco, mas o sync não apaga evento com dinheiro

## Contexto

- A regra de origem não tem entrada nem data no `docs/03`. O mais antigo achado é o
  `parse_characters`, no commit `e9341810` de 27/01/2026. Ele separa o título por `+` e remove o
  `(TIPO)`; título que começa com `🟧 ENSAIO` limpa as vagas.
- A 224 (07/08) apagou um show com R$ 2.500 pagos depois que ele sumiu do Google.
- O evento 1275 foi movido de mês no Google, apagado pela limpeza e reimportado como 1287, sem
  venda nem escala. A comissão de R$ 63,45 foi cancelada.
- O Google devolve evento apagado com HTTP 200 e `status: cancelled`.

## Decisão (303)

- O título do evento no Google segue sendo a fonte do elenco.
- Evento ausente no Google e vazio é apagado. Ausente com dinheiro fica e é marcado, com aviso,
  faixa e auditoria.
- "Devolver ao Google" (só o Superadmin) recria o evento com os dados do sistema.

## Alternativas descartadas

- Não registrado.

## Consequências

- Evento marcado que reaparece sozinho segue o Google; só a devolução faz valer o sistema.
- Desde a 339 (09/11), o sync não apaga vaga com artista: marca `sobrando_desde` e avisa o Casting.
- A equipe nunca entra no título (239).
- **Divergência a corrigir:** o `docs/00` §6 item 6 ainda diz que renomear apaga a vaga e manda
  e-mail de remoção. Isso contradiz a [regra da Agenda](../regras-de-negocio/agenda-e-eventos.md)
  depois da 339 e aponta para uma linha antiga de `routes.py`.

## Fontes

- `docs/03`, entradas 224, 239, 303 e 339 · [regras da Agenda](../regras-de-negocio/agenda-e-eventos.md)
  (fluxo de sincronização, invariantes 13–17).
- `docs/00` §6 · `docs/05` (pendências do sync).
