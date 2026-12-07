---
data: 2026-12-07
situacao: vigente
feature: "376"
dominio: arquitetura
---

# O aviso no celular tem público: Conversas para quem atende, ponto para quem tem jornada

## Contexto

A 332 fechou o registro de aparelho e a entrega de aviso a quem atende as Conversas (Comercial e Superadmin),
porque o aviso leva o nome da cliente e um trecho da mensagem. A 376 precisa mandar lembrete de ponto a quem
tem jornada, e quem bate ponto hoje é do Figurino: gente que não pode receber aviso de conversa.

## Decisão

- Todo `Aviso` tem um **público** (`app/push/constantes.py`): `conversas` (o padrão, o que já existia) ou
  `ponto`.
- O filtro de quem recebe roda **na entrega** (`push_ops._aparelhos`), pelo público do aviso: Conversas só para
  quem é da equipe de atendimento; ponto para a pessoa ativa. Um aparelho do Figurino nunca recebe aviso de
  conversa, mesmo se alguém o endereçar por engano.
- O registro do aparelho (`/api/push/*`) passa a aceitar quem atende as Conversas **ou** quem tem jornada
  vigente. A preferência "quero os lembretes do ponto" é da pessoa (`users.ponto_lembretes`), não do aparelho:
  desligar não remove o aparelho.

## Alternativas descartadas

- **Uma tabela de aparelhos só para o ponto** — o mesmo celular teria duas assinaturas no mesmo navegador, e o
  service worker é um só.
- **Filtrar só no registro** — bastaria um chamador novo passar o `user_id` errado para um trecho de conversa
  chegar a quem não atende. O filtro na entrega não depende de quem chama.
- **Preferência por aparelho** — quem atende as Conversas e bate ponto perderia os avisos de conversa ao
  desligar os lembretes.

## Consequências

- Aviso novo de outro domínio declara o seu público; sem declarar, cai em `conversas` e só chega a quem atende.
- Os chamadores da 332 não mudaram: o padrão é o comportamento antigo.
- O service worker (`/sw.js`) não mudou: já abre o `link` do aviso.

## Fontes

- `docs/03`, entrada 376.
- `specs/376-ponto-justificativa-lembretes/research.md` (R-9) e `contracts/interno.md`.
- `specs/332-crm-avisos-no-celular/spec.md` (a regra de quem recebe aviso de conversa).
