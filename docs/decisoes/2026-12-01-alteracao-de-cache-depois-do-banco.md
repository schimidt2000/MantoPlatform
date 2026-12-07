---
data: 2026-12-01
situacao: vigente
feature: "368"
dominio: financeiro
---

# Cachê de vaga No banco ou Paga pode mudar, mas deixa rastro próprio e avisa os Superadmins

## Contexto

No domingo 29/11/2026 (evento 1532, "Fada Madrinha + Bela + Cinderela"), a Karen e a Sambra já
estavam No banco na Planilha de Pagamentos quando o Casting trocou os cachês (Karen R$ 390 → R$ 890,
Sambra R$ 890 → R$ 390: o transporte tinha ficado com a Karen). O "Salvar" do card ainda voltou as
duas para Não pago (dívida 238). Ninguém avisou o Financeiro, e a Maria Gabriella teve de descobrir
os valores que tinham ido ao banco. Palavras do dono: "ele pode até mudar, mas isso gera um alerta
para os superadmins e deve aparecer lá na planilha de pagamentos também".

## Decisão

- Mudar o cachê, trocar ou tirar a pessoa ou excluir a vaga No banco/Paga **continua permitido** a
  quem já podia; a situação **não muda** quando a pessoa é a mesma (quem entra numa troca começa em
  Não pago).
- Toda mudança dessas grava uma linha em **`alteracoes_de_cache`**, tabela própria com o antes e o
  depois em texto (sobrevive à exclusão da vaga), e avisa os Superadmins no sino. Todas as portas
  passam por um núcleo só, `app/financeiro/alteracao_cache_ops.py`, com foto antes e `registrar`
  depois.
- A Planilha mostra as pendentes de qualquer mês, e a marca só sai com o **"Conferido" do
  Superadmin**.

## Alternativas descartadas

- **Colunas na vaga (`valor_no_banco`, `alterado_em`)**: perde o rastro quando a vaga é excluída ou
  a pessoa trocada, e não guarda duas mudanças seguidas (390 → 890 → 700).
- **Travar a mudança depois do banco**: o dono quis permitir. O Casting precisa corrigir o que
  aconteceu no evento.
- **Voltar a vaga para Não pago e só avisar**: o dono decidiu que a situação continua No banco
  (o dinheiro já saiu).

## Consequências

- Porta nova que escreve `cache_value` ou `talent_id` de vaga existente tem de tirar a foto
  (`tirar_foto`) antes e chamar `registrar` antes do commit. Senão a mudança escapa do aviso.
- Fora do rastro, de propósito: o sync do Google (só apaga vaga vazia desde a 339), a saída de SHOW
  (vaga do técnico de som), a exclusão do evento e o "Excluir" da própria Planilha.
- A Planilha faz uma consulta a mais (índice parcial de pendentes).

## Fontes

- `docs/03`, entrada 368.
- `specs/368-cache-alterado-no-banco/spec.md`, `research.md` (tabela das portas).
