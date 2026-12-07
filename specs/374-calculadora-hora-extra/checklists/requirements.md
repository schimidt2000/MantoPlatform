# Checklist de qualidade da spec: Hora extra no dia do evento (374)

**Propósito**: validar a spec antes do `/speckit-clarify` e do `/speckit-plan`
**Criada**: 2026-12-06
**Feature**: [spec.md](../spec.md)

## Qualidade do conteúdo

- [x] Sem detalhe de implementação (linguagem, framework, API) — os únicos caminhos citados são os
      que o modelo da casa pede (verify, modelo de dados, docs)
- [x] Focada no valor para quem usa e na necessidade do negócio
- [x] Escrita para quem não é técnico
- [x] Todas as seções obrigatórias preenchidas

## Completude dos requisitos

- [x] Nenhum marcador [NEEDS CLARIFICATION] — a FR-021 foi respondida em 06/12 (só Comercial e
      Superadmin aplicam) e a FR-011 em 07/12 (cliente = cachês a mais × 1,5; R$ 3.180 no caso de
      06/12)
- [x] Requisitos testáveis e sem ambiguidade
- [x] Critérios de sucesso mensuráveis
- [x] Critérios de sucesso sem tecnologia
- [x] Cenários de aceite definidos para as cinco histórias
- [x] Casos de borda identificados (antes e depois do dia, vaga vazia, vaga sem cachê, vaga sem
      referência, cachê já pago, horário já mudado no Google, dois aplicando)
- [x] Escopo delimitado (grupo, EducaManto, produto de tabela e coral fora; alteração antes do dia é
      da 373)
- [x] Dependências e premissas registradas

## Prontidão da feature

- [x] Todo requisito funcional tem cenário de aceite ou cenário de verify
- [x] As histórias cobrem os fluxos principais (Casting consulta, Comercial consulta, aplicar,
      guardar e desfazer, configurar)
- [x] A feature atende aos critérios de sucesso (SC-005 é o caso real de 06/12)
- [x] Sem vazamento de implementação

## Notas

- A regra de valor (cachê de 4h ÷ 4, arredondado de R$ 10 em R$ 10, vezes um ajuste) foi fechada pelo
  dono em 06/12/2026: R$ 100 no show, R$ 80 no receptivo.
- Achado da leitura do código que mudou a spec: a linha de acréscimo não soma em venda, cobrança,
  comissão nem DRE; quem carrega o dinheiro é o valor da venda. Por isso "Aplicar" sobe a venda e cria
  a linha (FR-017).
- Achado que tinha virado regra de bloqueio (cachê de vaga paga voltava para "A pagar", dívida 238):
  a 368 quitou a dívida e entrou em produção em 07/12; a FR-019a agora segue o caminho dela e não
  bloqueia.
- Dois casos reais lidos no CRM em 06/12 entraram na spec para calibrar o cliente: 29/11 (receptivo
  de 4h, 1h a mais, R$ 736,25 por metade do elenco, R$ 280 de cachês) e 06/12 (show de 2h, 2h a mais,
  R$ 2.800).
- O markup da hora extra (1,5) editável nas Configurações de Preços é leitura minha da resposta do
  dono; está nas Premissas.
- Função especial paga como ator, respondida pelo dono em 07/12: a pessoa recebe pelo cachê combinado
  (linha de ator, R$ 80 por hora) e o cliente paga pela função vendida (R$ 130 × 1,5). Virou a
  FR-005a e o cenário 6a do verify.
- Para o `/speckit-clarify`: pessoa combinada entre a linha de ator e a da função (hoje cai na linha
  de ator, por leitura minha); vaga sem cachê (equipe da casa) que fica mais tempo não entra no valor
  do cliente.
