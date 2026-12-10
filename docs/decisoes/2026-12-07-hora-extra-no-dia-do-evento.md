---
data: 2026-12-07
situacao: vigente
feature: "374"
dominio: agenda
---

# Hora extra no dia do evento: a pessoa recebe pela hora da função, a cliente paga a soma das funções × 1,5, e só a Comercial aplica

## Contexto

Em 06/12/2026 um show vendido com 2h virou 4h no local. Não havia regra: quanto cada pessoa recebe a mais,
quanto cobrar da cliente e quem lança isso no evento eram decididos na hora, por mensagem. A alteração do que
foi vendido antes do dia (feature 373) segue a tabela de preços; o pedido feito com o evento em andamento
precisa de uma conta rápida, que caiba no celular de quem está no local.

Decisões do dono, nas palavras dele: o markup da cliente é "1,5"; para a vaga vendida numa função cara e
escalada com cachê menor, a opção "C" (a pessoa recebe pela linha de ator, a cliente paga pela função vendida);
o Casting calcula e confirma o elenco, mas quem aplica é a Comercial ou o Superadmin, depois de a cliente
confirmar.

## Decisão

- **A conta mora no servidor, num núcleo só** (`app/calendar/hora_extra_ops.py`), e reusa a conta do limite de
  cachê (`_compute_performer_caches`, `teto_ops._casar_vagas`) para saber a função de cada vaga. Hora da função
  = cachê de 4h ÷ 4 × ajuste, para cima de R$ 10 em R$ 10; a cliente paga a soma das funções vendidas × markup.
  A tela não refaz nenhuma parte da conta, nem a prévia das Configurações de Preços.
- **Duas etapas, dois papéis.** "Elenco confirmado" (Casting) guarda a conta em `horas_extras_do_evento` com
  situação `aguardando` e não mexe em dinheiro; "Aplicar" (Comercial, Superadmin) sobe a venda, cria o acréscimo
  "Hora extra", soma cachê e limite e estende o término, numa transação. O corte do que o Casting vê é na
  serialização (`_role_flags`): sem `show_comercial`, as chaves de valor de cliente não existem na resposta.
- **Toda escrita leva a assinatura da conta** (SHA-1 do estado que entra nela). Evento mudado entre abrir e
  gravar devolve 409 `conta_mudou` com a conta refeita; nada é gravado.

## Alternativas descartadas

- **Valor fixo por hora por função, digitado nas Configurações** (R$ 100 show, R$ 80 receptivo) — foi a
  primeira redação do pedido. O dono fechou a regra como cachê de 4h ÷ 4 × ajuste, que dá os mesmos R$ 100 e
  R$ 80 hoje. Leitura minha do ganho: cobre cantor, coordenador, técnico e especiais sem um número por função,
  e acompanha o reajuste da tabela.
- **Cliente paga os cachês a mais × markup do contrato** — descartado pelo dono: o markup da hora extra é 1,5
  e a base é a função vendida, não o que a pessoa recebe. Leitura minha do motivo: escalar alguém mais barato
  não pode baixar o preço da cliente.
- **Pessoa abaixo da tabela recebe proporcional ao próprio cachê (A) ou pela função cheia (B)** — o dono
  escolheu a C: linha de ator do tipo do evento.
- **Casting aplica sozinho** — descartado pelo dono: aplicar mexe em venda e comissão, e depende de a cliente
  aceitar o valor.
- **Lançar a hora extra como edição manual do evento** (acréscimo, cachês e horário, cada um na sua tela) — é o
  que se fazia; não guarda a conta, não tem como desfazer e depende de três pessoas lembrarem.

## Consequências

- Regra escrita em [agenda-e-eventos](../regras-de-negocio/agenda-e-eventos.md), "Hora extra no dia do evento".
  Ajuste e markup são configuração (`pricing_config["hora_extra"]`), com faixa validada no servidor.
- A conta guardada leva os números do dia: reajuste de tabela ou de configuração não altera hora extra aplicada.
- Vaga no banco ou paga não bloqueia a aplicação: segue a alteração de cachê da 368. Em troca, **desfazer** é
  recusado quando alguma vaga já foi ao banco.
- A ida do novo término ao Google respeita `CALENDAR_SUPPRESS_EVENT_WRITES` e falha do Google vira aviso, não
  erro: o dinheiro já está certo no sistema.
- Armadilha conhecida (dívida 287): depois do término estendido, reaplicar o orçamento ou trocar o tipo do
  evento recalcula pela duração nova, por cima da hora extra.
- Premissas minhas (estão na spec), aceitas pelo dono em 09/12/2026 ("acredito que as premissas estejam
  corretas"): markup editável; Maquiador e apoio sem tabela fora
  da conta; sem orçamento, personagem pela linha de ator; faixa de Natal entra, noturno e fora de SP não.

## Fontes

- `docs/03`, entrada 374.
- `specs/374-calculadora-hora-extra/spec.md`, `research.md` (R1 a R11) e `contracts/api.md`.
- `app/calendar/hora_extra_ops.py` (`hora_da_funcao`, `_classificar`, `aplicar`, `desfazer`).
