---
data: 2026-12-07
situacao: vigente
feature: "376"
dominio: rh
---

# Lembrete do ponto sai de uma rotina de minuto no backend; a trava é uma restrição única

## Contexto

O dono não gostou de o sistema descontar a hora de almoço em silêncio quando a pessoa esquece de bater: "tem que
gerar um aviso... alguma notificação no aplicativo, lembrando ela. Talvez quando a primeira vez que você colocar,
você libera a localização e notificação, e ele manda a notificação nos horários."

A notificação no celular já existia (feature 332, Web Push próprio em `app/push/`;
`specs/332-crm-avisos-no-celular/spec.md`), mas não havia nada no ponto que rodasse por horário. E o backend em produção tem mais de um
processo, cada um com as próprias rotinas de fundo.

## Decisão

- Uma rotina de fundo no backend (`_start_ponto_lembretes`, em `app/__init__.py`, atrás de `MANTO_SEM_THREADS`)
  chama `lembrete_ops.ciclo()` a cada minuto. O que é devido sai de uma função pura
  (`lembrete_ops.devidos`), a partir do mesmo `Contexto` do cálculo do dia.
- Cada lembrete é **reservado** antes de sair: uma linha em `ponto_lembretes` com restrição única
  `(user_id, dia, tipo)`. Só o processo que conseguiu inserir manda. A reserva é comitada antes da entrega.
- São quatro lembretes por dia, um de cada tipo (entrada, almoço, volta do almoço, saída), e nenhum sai com mais
  de 20 minutos de atraso. Lembrete reservado cujo envio falha não é reenviado.

## Alternativas descartadas

- **Lock consultivo do Postgres** — some com a conexão e não deixa registro do que saiu.
- **Agendador externo (cron do Render)** — outro serviço para manter, para uma consulta por minuto.
- **Agendar no celular (notificação local)** — o navegador não agenda notificação com o app fechado; só o
  servidor consegue acordar o aparelho.
- **E-mail ou WhatsApp** — o dono descartou o e-mail na mesma frase; o WhatsApp custa por mensagem e não é o
  lugar de um aviso diário.

## Consequências

- O desconto automático do almoço continua como rede de segurança, mas aparece no dia
  (`almoco_descontado_min`): deixou de ser invisível.
- A rotina dorme antes da primeira passada e sai cedo, sem tocar o banco, quando o push está parado (sem as
  chaves ou travado no local). Assim os processos curtos do `startCommand` (`flask db upgrade`, `seed.py`) nunca
  encontram a tabela ausente.
- O lembrete de saída não sai para quem está na escala de um evento no dia: a saída é no evento.
- Custo: uma consulta por minuto por processo. Sem retenção: quatro linhas por pessoa por dia em
  `ponto_lembretes`; limpeza é dívida se um dia pesar.
- Só se confere em aparelho de verdade: no local o envio fica travado (`WEB_PUSH_SUPPRESS`) e o verify dubla a
  entrega. No iPhone a notificação só existe com o sistema na Tela de Início.

## Fontes

- `docs/03`, entrada 376.
- `specs/376-ponto-justificativa-lembretes/spec.md` (FR-011 a FR-025) e `research.md` (R-6 a R-8).
- [Regras do RH](../regras-de-negocio/rh.md).
