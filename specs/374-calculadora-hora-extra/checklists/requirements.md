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

- [ ] Nenhum marcador [NEEDS CLARIFICATION] — **resta 1**: FR-021, quem pode tocar em "Aplicar hora
      extra" (Casting, Comercial e Superadmin, com aviso ao outro lado; ou só a Comercial)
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
- Achado que virou regra de bloqueio: alterar cachê de vaga paga devolve a vaga inteira para "A pagar"
  (dívida 238); a aplicação recusa pessoa com cachê pago ou no banco (FR-019a).
- Pendente de resposta do dono antes do plano: FR-021.
