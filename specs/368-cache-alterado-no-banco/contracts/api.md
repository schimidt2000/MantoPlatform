# Contrato — feature 368

## `GET /api/financeiro/pagamentos` (alterado)

Papéis: Financeiro, Superadmin (sem mudança). Campos novos:

```json
{
  "alteracoes_pendentes": [
    {
      "id": 12,
      "tipo": "valor_alterado",
      "tipo_label": "Valor alterado",
      "situacao": "no_banco",
      "situacao_label": "No banco",
      "event_id": 1502,
      "event_role_id": 8811,
      "evento_titulo": "(INFANTIL) Princesas + Fada Madrinha",
      "evento_data": "2026-11-29",
      "personagem": "Fada Madrinha",
      "valor_antes": 390.0,
      "valor_depois": 890.0,
      "talento_antes_nome": "Karen …",
      "talento_depois_nome": "Karen …",
      "autor_nome": "Matheus",
      "criado_em": "2026-11-30T21:40:00",
      "resumo": "R$ 390,00 → R$ 890,00"
    }
  ],
  "pode_conferir_alteracoes": true,
  "items": [
    {
      "type": "cache",
      "id": 8811,
      "...": "…",
      "alteracao": {
        "era_valor": 390.0,
        "era_pessoa": "Karen …",
        "situacao": "no_banco",
        "desde": "2026-11-30T21:40:00",
        "quantidade": 1
      }
    }
  ]
}
```

`alteracao` só existe no item de cachê com pendência. `alteracoes_pendentes` vem em todo mês (vazia =
`[]`). `pode_conferir_alteracoes` = quem lê é Superadmin.

## `POST /api/financeiro/alteracoes-de-cache/<id>/conferido` (novo)

Papéis: **só Superadmin** (`_has_role(RoleName.SUPERADMIN)` no início da view). Corpo vazio.

| Resposta | Quando |
|---|---|
| 200 `{ "id": 12, "conferido_em": "…", "conferido_por_nome": "…" }` | conferida agora |
| 403 `json_error("Só o Superadmin confere alterações de pagamento", 403)` | outro papel |
| 404 `json_error("Alteração não encontrada", 404)` | id inexistente |
| 409 `json_error("Esta alteração já foi conferida", 409, code="ja_conferida")` | corrida |

## `POST /api/roles/<id>/assign` (alterado)

Mesmos papéis e corpo. A resposta (detalhe do evento) passa a trazer `warnings: string[]` — vazio quando
nada foi ao banco; com a frase quando a vaga estava No banco ou Paga e mudou.

## `DELETE /api/roles/<id>` e `PATCH /api/events/<id>` (alterados)

Mesmos papéis. A frase entra no `warnings` que já existe.

## Frases (Princípio XV, app interno)

- Uma vaga No banco: "Este pagamento já estava no banco. Os Superadmins foram avisados da alteração."
- Uma vaga Paga: "Este pagamento já estava pago. Os Superadmins foram avisados da alteração."
- Mais de uma: "N pagamentos já estavam no banco ou pagos. Os Superadmins foram avisados das alterações."
- Sino (título): "Cachê alterado depois do banco: <personagem> em <evento>"; corpo: "<pessoa>: R$ X → R$ Y
  (<situação>). Alterado por <autor>." — na troca: "<antes> (R$ X) saiu; entrou <depois>."; na retirada:
  "<antes> (R$ X) foi tirada da escala."; na exclusão: "A vaga de <antes> (R$ X) foi excluída."
- Planilha, item: "Valor alterado depois do banco: era R$ X, agora R$ Y" · "Pessoa trocada depois do
  banco: era <antes>, R$ X".
- Planilha, bloco: título "Alterações depois do banco", botão "Conferido", toast "Alteração conferida.".
