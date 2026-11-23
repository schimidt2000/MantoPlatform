---
data: 2026-10-30
situacao: vigente
feature: "325"
dominio: crm
---

# CRM próprio na plataforma, pela API oficial do WhatsApp, no lugar do Kommo

## Contexto

- O app do Kommo é "feio e ruim de usar", e só uma pessoa consegue mexer pelo celular. O dono
  quer ver de qual campanha veio cada cliente.
- Custo: o Kommo sai por ~US$ 300/ano e a Meta por ~US$ 17/mês. O próprio plano registra que "a
  economia não justifica o projeto". O que justifica é usabilidade para três pessoas, atribuição
  de campanha, automação e o limite de leads (78% usado), que vence junto com a renovação de
  13/02/2027.
- O Kommo já usava a Cloud API oficial em coexistência, a WABA é da Manto e a empresa está
  verificada.

## Decisão

- Módulo nativo em fases (325 a 335), com o funil derivado da conversa. É a lição da 021, que
  apagou um CRM que ninguém usava.
- Coexistência: o app do WhatsApp no celular nunca para. Tudo se prova antes no número de teste.
- Plano aprovado pelo dono em 30/10/2026 ("bora iniciar").

## Alternativas descartadas

- **API não oficial (Evolution, Baileys)** — "nunca", por risco de banimento sem recurso.
- **Chatwoot** — plano B. **Intermediário (360dialog)** — reserva.
- **Manter o Kommo** — a economia não pesa, mas a usabilidade e a atribuição sim.

## Consequências

- Fases 325–335 em produção desde 16/11; ligado no número de teste em 17/11. A pegadinha que
  apareceu: assinar o app na WABA (`subscribed_apps`).
- Falta a virada (fase 4): desconectar o Kommo e conectar a plataforma em coexistência, com cerca
  de 6 meses de histórico, o Instagram no app da Manto e os leads importados. Portão: uma semana
  sem incidente; o Kommo é cancelado na renovação. Antes disso é obrigatório testar a porta C
  (como as mensagens recebidas se repartem entre as contas).

## Fontes

- [`PLANO_CRM_PROPRIO.md`](../specs/PLANO_CRM_PROPRIO.md) (fase 0, alternativas e fase 4).
- `docs/03`, entradas 325 a 335 e o lote de 16/11 · [demais domínios](../regras-de-negocio/demais-dominios.md) (Conversas).
