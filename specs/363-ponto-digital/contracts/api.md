# Contratos da API — 363 ponto, ausência e férias

Erros no envelope `json_error` (`{"error": {"message", "fields", …extras}}`, `app/api_utils.py:38`). Recusa em
que a tela precisa **agir** leva `codigo` dentro de `error`. `SUP` = Superadmin real (`pode_gerir_rh`). "Própria
pessoa" = usuário da sessão com jornada vigente (`bate_ponto`); o id nunca vem do cliente. Recurso de outra
pessoa devolve 404. Campo novo de payload existente é opcional no React. Datas `AAAA-MM-DD`, horas `HH:MM`,
instantes em ISO **de São Paulo** (recorte de string no React, `lib/horaLocal.ts`; nunca `new Date(iso)`).

## Sessão (alterado)

### `GET /api/auth/me` — chaves novas

```jsonc
{ "bate_ponto": true, "pode_gerir_rh": false }   // opcionais no TS
```

## O ponto de cada um — `ponto_read.py`, `ponto_write.py` (própria pessoa)

### `GET /api/ponto/meu?mes=AAAA-MM`

`mes` é opcional (padrão: o mês corrente em São Paulo). Sem jornada vigente: 403.

```jsonc
{
  "ciencia_em": "2026-11-26T09:58:00",          // null = mostrar o aviso da localização antes da 1ª batida
  "sede_definida": true,                         // false = o RH ainda não definiu o local; não dá para bater
  "hoje": {
    "dia": "2026-11-26",
    "situacao": "em_expediente",                 // sem_jornada_hoje | falta_entrada | em_expediente | em_almoco | fechado | ferias | ausencia | sem_expediente
    "proximas": ["almoco_saida", "saida"],       // batidas aceitas agora, na ordem da tela
    "previsto": {"entrada": "10:00", "saida": "17:00", "intervalo_min": 60},
    "marcacoes": [
      {"id": 1, "tipo": "entrada", "hora": "10:01", "origem": "batida", "evento": null, "ajuste": null}
    ],
    "eventos": [                                 // chave ausente se a pessoa não tem ficha de artista ligada
      {"id": 1432, "titulo": "Festa da Lia", "inicio": "16:00", "fim": "19:00", "endereco": "Rua …",
       "local_conferivel": true,                 // false = o mapa não achou o endereço
       "batidas": ["saida"]}                     // o que o horário do evento permite agora; [] = nenhuma
    ]
  },
  "semana": {"inicio": "2026-11-23", "previsto_min": 1800, "feito_min": 1085, "saldo_min": -15, "em_evento_min": 125,
    "dias": [                                    // FR-016a: de segunda a domingo, sem as batidas
      {"dia": "2026-11-23", "situacao": "fechado", "previsto_min": 360, "feito_min": 350, "saldo_min": -10,
       "em_evento_min": 0, "pendencias": []}
    ],
    "hoje_projetado": {"dia": "2026-11-26", "saida": "17:00", "saldo_min": -20},  // null sem entrada, em almoço ou com o dia fechado
    "saldo_projetado_min": -35,                  // saldo_min + o de hoje projetado: o "quanto devo" da tela
    "saida_para_zerar": "17:35"},                // null sem débito, sem projeção, ou acima de 2 horas
  "mes": {
    "ref": "2026-11",
    "dias": [
      {"dia": "2026-11-25", "situacao": "fechado",   // fechado | incompleto | falta | ferias | ausencia | sem_expediente | folga | em_evento | hoje
       "previsto_min": 360, "feito_min": 360, "saldo_min": 0, "em_evento_min": 125,
       "marcacoes": [/* como em hoje */], "pendencias": [], "ausencia_id": null, "falta_descontada": false}
    ]
  },
  "pedidos": [{"id": 9, "dia": "2026-11-24", "tipo": "saida", "hora": "17:00", "motivo": "…",
               "evento": null, "situacao": "a_decidir", "motivo_recusa": null}],
  "ferias": {                                    // chave ausente sem regra de férias
    "dias_por_ano": 30, "admitido_em": "2024-03-01", "direito": 60, "tirados": 15, "descontados": 1,
    "ajustes": 0, "saldo": 44, "proximo_direito_em": "2027-03-01",
    "lancamentos": [{"id": 3, "tipo": "periodo", "inicio": "2026-01-05", "fim": "2026-01-19", "dias": -15, "motivo": null}]
  }
}
```

### `POST /api/ponto/ciencia`

Sem corpo. 200 `{"ciencia_em": "…"}`. Idempotente.

### `POST /api/ponto/marcacoes`

Corpo: `{"tipo": "entrada"|"almoco_saida"|"almoco_volta"|"saida", "lat": -23.6, "lng": -46.6, "precisao_m": 18, "event_id": 1432}`.
`lat`/`lng`/`precisao_m` podem vir nulos (o servidor recusa e registra). `event_id` é opcional e só vale com
`entrada` ou `saida`.

| Resposta | Quando |
|---|---|
| 201 `{"marcacao": {...}, "hoje": {...}}` | gravou |
| 200 `{"marcacao": {...}, "hoje": {...}}` | reenvio da mesma batida: devolve a que já existe |
| 409 `codigo: "sem_localizacao"` | posição ausente. Tentativa gravada |
| 409 `codigo: "imprecisa"`, `precisao_m`, `raio_m` | imprecisão maior que o raio. Tentativa gravada |
| 409 `codigo: "fora_do_local"`, `distancia_m`, `raio_m` | fora do raio da sede ou do evento. Tentativa gravada |
| 409 `codigo: "evento_sem_local"` | o endereço do evento não pôde ser localizado. Tentativa gravada |
| 409 `codigo: "fora_do_horario_do_evento"`, `a_partir_de`, `ate` | fora da janela do evento. Tentativa gravada |
| 409 `codigo: "sede_nao_definida"` | o RH ainda não definiu a sede |
| 409 `codigo: "ordem"`, `proximas` | batida fora da ordem (ex.: saída com o dia fechado) |
| 409 `codigo: "sem_jornada_no_dia"` | o dia da semana não está na jornada da pessoa |
| 409 `codigo: "evento_fora_do_dia"` | o evento não começa hoje (nem ontem, antes das 6h) |
| 409 `codigo: "evento_cancelado"` | evento cancelado |
| 403 `codigo: "nao_escalado"` | a pessoa não está na escala do evento, ou não tem ficha ligada |
| 404 | evento inexistente |
| 400 `fields.tipo` | tipo inválido, ou `event_id` com batida de almoço |
| 403 | sem jornada vigente |

A hora é sempre a do servidor; o corpo não aceita hora.

### `POST /api/ponto/pedidos`

Corpo: `{"dia": "AAAA-MM-DD", "tipo": "...", "hora": "HH:MM", "motivo": "...", "event_id": 1432}`.

- 201 `{"pedido": {...}}`
- 400 `fields.dia` (futuro, ou mais de 30 dias atrás), `fields.hora`, `fields.motivo` (vazio), `fields.tipo`
- 403 `codigo: "nao_escalado"` (com `event_id` de evento em que a pessoa não está)
- 409 `codigo: "pedido_repetido"` (já existe pedido `a_decidir` para o mesmo dia e batida)

### `GET /api/ponto/eventos?dia=AAAA-MM-DD`

Os eventos de `dia` em que a própria pessoa está na escala, para o pedido de ajuste feito depois (sem sinal no
local, batida esquecida) vincular um deles. 200 `{"eventos": [{"id", "titulo", "inicio": "HH:MM", "fim":
"HH:MM"}]}`. Sem ficha ligada, dia inválido ou dia futuro: lista vazia.

### `DELETE /api/ponto/pedidos/<id>`

200 `{"pedido": {...}}` com `situacao: "cancelado"`; 409 `codigo: "ja_decidido"`; 404 (de outra pessoa também).

### `GET /api/ponto/ausencias`

200 `{"ausencias": [{"id", "tipo", "inicio", "fim", "hora_inicio", "hora_fim", "motivo", "situacao",
"motivo_recusa", "anexos": [{"id", "nome", "url": "/uploads/atestados/…"}]}]}`.

### `POST /api/ponto/ausencias` — multipart

Campos: `tipo` (`atestado`|`combinada`|`outro`), `inicio`, `fim`, `hora_inicio?`, `hora_fim?`, `motivo`,
`anexos` (zero ou mais arquivos; imagem ou PDF, 10 MB cada).

- 201 `{"ausencia": {...}}`
- 400 `fields.tipo` (`falta` não é da pessoa: só o RH registra), `fields.inicio` (mais de 30 dias atrás, ou
  mais de um ano à frente), `fields.fim` (antes do início), `fields.hora_inicio` (trecho com mais de um dia, ou
  fim antes do início), `fields.motivo`, `fields.anexos` (tipo ou tamanho)
- 409 `codigo: "em_ferias"`, `periodo: {inicio, fim}` (cruza férias lançadas)

### `POST /api/ponto/ausencias/<id>/anexos` — multipart

`anexos`. 201 `{"ausencia": {...}}`; 409 `codigo: "ja_decidida"`; 404.

### `DELETE /api/ponto/ausencias/<id>`

200 com `situacao: "cancelada"`; 409 `codigo: "ja_decidida"`; 404.

## Arquivo do atestado

`GET /uploads/atestados/<arquivo>` — dono da ausência ou `SUP`. Qualquer outro, logado ou não: **404**.

## O RH — `rh_read.py`, `rh_write.py` (SUP em todas)

### `GET /api/rh/dashboard` (alterado)

O gate passa a ser `pode_gerir_rh`. Chave antiga `can_manage_users` mantida. Chaves novas:

```jsonc
{ "can_manage_users": true,
  "sede": {"definida": true, "lat": -23.61, "lng": -46.60, "raio_sede_m": 300, "raio_evento_m": 500, "endereco": "R. …"},
  "pendencias_total": 4 }
```

### `GET /api/rh/pendencias`

```jsonc
{ "pendencias": [
  {"tipo": "pedido_ajuste", "pessoa": {"id": 11, "nome": "Lucimara Coelho"}, "dia": "2026-11-26",
   "pedido": {"id": 9, "tipo": "entrada", "hora": "10:00", "motivo": "GPS não pegou", "evento": null},
   "tentativas": [{"hora": "10:02", "tipo": "entrada", "motivo_recusa": "fora_do_local", "distancia_m": 412, "precisao_m": 35}]},
  {"tipo": "ausencia", "pessoa": {...}, "ausencia": {/* como em /api/ponto/ausencias */}},
  {"tipo": "dia_sem_batida", "pessoa": {...}, "dia": "2026-11-12", "previsto_min": 360},
  {"tipo": "dia_incompleto", "pessoa": {...}, "dia": "2026-11-20", "falta": "saida"},   // saida | almoco_volta | entrada
  {"tipo": "batida_a_rever", "pessoa": {...}, "dia": "2026-11-21", "marcacao_id": 55,
   "motivo": "evento_cancelado"}                                                        // evento_cancelado | fora_da_escala | dia_de_ferias | dia_de_ausencia | dia_sem_expediente
] }
```

Ordem: pedidos de ajuste e ausências primeiro (mais antigos na frente), depois os dias, do mais recente ao mais
antigo. `pendencias_total` do dashboard é o tamanho desta lista.

### Equipe e pessoa

| Método | Rota | Corpo | Respostas |
|---|---|---|---|
| GET | `/api/rh/equipe` | — | 200 `{"pessoas": [{"id", "nome", "foto", "tem_acesso", "jornada": {"resumo": "seg a sex, 10h às 17h", "carga_semanal_min"}\|null, "ficha": {"id", "nome", "foto"}\|null, "ferias_saldo": 44\|null, "pendencias": 2, "hoje": "em_expediente"}]}`. Lista quem tem salário vigente ou jornada. |
| GET | `/api/rh/pessoas/<id>` | — | 200 `{"pessoa": {...}, "jornadas": [{"id", "inicio_em", "fim_em", "dias": [...], "carga_semanal_min"}], "ficha": …, "fichas_sugeridas": [{"id", "nome", "foto"}], "admitido_em", "admissao_sugerida", "ferias_dias_por_ano"}`; 404 |
| PATCH | `/api/rh/pessoas/<id>` | `{talent_id?: int\|null, admitido_em?: data\|null, ferias_dias_por_ano?: int\|null}` | 200; 400 `fields.talent_id` (inexistente; já ligada a outra pessoa), `fields.ferias_dias_por_ano` (negativo), `fields.admitido_em` (futura); 404 |
| POST | `/api/rh/pessoas/<id>/jornadas` | `{inicio_em, dias: [{dia: 0..6, entrada, saida, intervalo_min}]}` | 201 (fecha a vigente em `inicio_em − 1`); 400 `fields.inicio_em` (não posterior ao início da vigente), `fields.dias` (vazio; saída antes da entrada; intervalo maior que o período); 404 |
| POST | `/api/rh/jornadas/<id>/encerrar` | `{fim_em}` | 200; 400 `fields.fim_em`; 404 |

### Ponto da pessoa e correções

| Método | Rota | Corpo | Respostas |
|---|---|---|---|
| GET | `/api/rh/pessoas/<id>/ponto?mes=AAAA-MM` | — | 200: o bloco `mes` e `semana` de `/api/ponto/meu`, mais `tentativas` por dia e as marcações anuladas |
| POST | `/api/rh/pedidos/<id>/decidir` | `{aceitar: bool, motivo?: str}` | 200 `{"pedido", "marcacao"?}`; 400 `fields.motivo` (recusa sem motivo); 403 `codigo: "nao_escalado"` (pedido com evento, e a pessoa já não está na escala); 409 `codigo: "ja_decidido"`; 404 |
| POST | `/api/rh/pessoas/<id>/marcacoes` | `{dia, tipo, hora, motivo, event_id?}` | 201: ajuste lançado direto pelo RH (anula a viva do mesmo tipo, se houver); 400 `fields.*`; 404 |
| POST | `/api/rh/pessoas/<id>/faltas` | `{dia, motivo?}` | 201 `{"ausencia": {...}}`: mantém o dia como falta (FR-020a; ausência `tipo: "falta"`, `situacao: "recusada"`); 400 `fields.dia` (não é falta: dia sem jornada, com batida, coberto, de hoje ou futuro); 409 `codigo: "falta_ja_registrada"`; 404 |
| POST | `/api/rh/marcacoes/<id>/anular` | `{motivo}` | 200; 400 `fields.motivo`; 409 `codigo: "ja_anulada"`; 404 |
| POST | `/api/rh/marcacoes/<id>/revista` | — | 200 (idempotente); 404 |

### Ausências

| Método | Rota | Corpo | Respostas |
|---|---|---|---|
| GET | `/api/rh/ausencias?situacao=&pessoa=` | — | 200 `{"ausencias": [...]}` com `pessoa` em cada uma |
| POST | `/api/rh/ausencias/<id>/decidir` | `{aceitar: bool, motivo?: str}` | 200; 400 `fields.motivo` (recusa sem motivo); 409 `codigo: "ja_decidida"`; 404 |

### Férias

| Método | Rota | Corpo | Respostas |
|---|---|---|---|
| GET | `/api/rh/pessoas/<id>/ferias` | — | 200: o bloco `ferias` de `/api/ponto/meu`, com `autor` e `criado_em` em cada lançamento e os removidos |
| POST | `/api/rh/pessoas/<id>/ferias` | `{tipo: "periodo", inicio, fim, confirmar?: bool}` · `{tipo: "falta", dia}` · `{tipo: "ajuste", dias: int, motivo}` | 201 `{"ferias": {...}}`; 400 `fields.fim`, `fields.dias` (zero), `fields.motivo`, `fields.dia` (não é falta: dia sem jornada, com batida, ou coberto); 409 `codigo: "periodo_em_conflito"`, `periodo`; 409 `codigo: "passa_do_saldo"`, `faltam` (reenviar com `confirmar: true`); 409 `codigo: "sem_regra_de_ferias"`; 409 `codigo: "falta_ja_descontada"`; 404 |
| DELETE | `/api/rh/ferias/<lancamento_id>` | — | 200 `{"ferias": {...}}` (remoção lógica; devolve os dias); 409 `codigo: "ja_removido"`; 404 |

### Configuração

| Método | Rota | Corpo | Respostas |
|---|---|---|---|
| PUT | `/api/rh/sede` | `{lat, lng, raio_sede_m, raio_evento_m}` | 200; 400 `fields.lat`/`lng` (fora da faixa), `fields.raio_*` (de 50 a 5000) |
| POST | `/api/rh/sede/do-endereco` | — | 200 `{lat, lng}` a partir de `manto_address` (não grava; a tela confirma com o `PUT`); 409 `codigo: "endereco_nao_localizado"` |
| GET | `/api/rh/dias-sem-expediente?ano=` | — | 200 `{"dias": [{"id", "dia", "nome"}]}` |
| POST | `/api/rh/dias-sem-expediente` | `{dia, nome}` | 201; 400 `fields.dia`, `fields.nome`; 409 `codigo: "dia_repetido"` |
| DELETE | `/api/rh/dias-sem-expediente/<id>` | — | 200; 404 |

## Avisos (`notifications`)

| `kind` | Destinatário | `link_path` |
|---|---|---|
| `ponto.pedido_ajuste` | Superadmin (e push ao celular, depois do commit) | `/rh` |
| `rh.ausencia_nova` | Superadmin | `/rh` |
| `ponto.pedido_decidido` | a pessoa | `/ponto` |
| `rh.ausencia_decidida` | a pessoa | `/ponto` |
