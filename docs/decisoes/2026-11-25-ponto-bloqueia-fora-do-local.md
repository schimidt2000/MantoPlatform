---
data: 2026-11-25
situacao: vigente
feature: "363"
dominio: outro
---

# Ponto fora do local é bloqueado; o ajuste passa só pelo RH

## Contexto

O dono pediu o ponto pelo celular "com geolocalização, para que seja de verdade". A primeira versão da spec
registrava a batida fora do raio com um alerta, para o RH aceitar depois. Ele inverteu em 25/11/2026: "Quando
estiver fora do local, não quero que aceite não, quero que mostre: você não está dentro do local, ou seja, não
pode marcar esse ponto. E a gente pode deixar um raio um pouco maior, para que o GPS não falhe."

## Decisão

- Quem decide "dentro ou fora do local" é o servidor (`app/rh/ponto_ops.py`), nesta ordem: sem posição,
  imprecisão maior que o raio, distância maior que o raio. Nas três a batida é recusada com 409 e `codigo`, e
  nenhuma marcação nasce.
- A recusa grava uma tentativa (`ponto_tentativas`: hora, posição lida, precisão, distância, motivo). Tentativa
  não é marcação e não entra em conta nenhuma.
- A única saída de quem foi barrado é o pedido de ajuste, e só o RH decide. Aceito, a marcação entra com
  `origem="ajuste"`, autor e motivo. Raios iniciais de 300 m (sede) e 500 m (evento), ajustáveis pelo RH.

## Alternativas descartadas

- **Registrar com alerta e deixar o RH aceitar depois** — era a primeira versão; o dono recusou.
- **Decidir no navegador** — seria confiar no aparelho, e mandar a coordenada da sede ao navegador entregaria o
  alvo a quem quisesse falsificar a posição.
- **Deixar passar quando o celular não entrega a localização** — negar a permissão viraria o atalho para bater
  de qualquer lugar.

## Consequências

- GPS ruim deixa de virar marcação com alerta e passa a virar pedido de ajuste: o RH recebe mais pedidos,
  sobretudo nas primeiras semanas. O raio é ajustável para calibrar, e a tentativa mostra a distância lida.
- A posição da sede não vai na resposta de quem bate o ponto; só o RH a vê.
- O servidor confia na posição que o navegador informa: posição falsificada no aparelho passa. O dono está
  ciente.
- A permissão de localização do navegador não se confere no Browser pane: é conferência de aparelho (dívida
  247 do `docs/05`).

## Fontes

- `docs/03`, entrada 363.
- `specs/363-ponto-digital/spec.md` (FR-011 a FR-013, FR-018, FR-020) e `research.md` (R-5).
- `app/rh/ponto_ops.py` (`_conferir_local`, `_recusar`).
