# Modelo de dados — 374

Migration à mão `migrations/versions/f374a1b2c3d4_hora_extra_do_evento.py`, `down_revision =
"f376a1b2c3d4"`. Só cria tabela e índice; o `downgrade` apaga as duas.

## `horas_extras_do_evento` (`HoraExtraDoEvento`)

Uma linha por conta de hora extra de um evento: a que o Casting deixou pronta ("aguardando") e a que foi
aplicada.

| Coluna | Tipo | Nota |
|---|---|---|
| `id` | Integer PK | |
| `event_id` | Integer FK `calendar_events.id` `ON DELETE CASCADE`, NOT NULL | índice `ix_horas_extras_do_evento_event_id` |
| `situacao` | String(20) NOT NULL | `aguardando` · `aplicada` · `descartada` · `desfeita` |
| `minutos` | Integer NOT NULL | 30 a 240, múltiplo de 30 |
| `termino_antes`, `termino_depois` | DateTime NULL | hora de parede de SP; preenchidos ao aplicar |
| `mexeu_no_termino` | Boolean NOT NULL default false | falso com "O horário já está certo" |
| `total_caches` | Numeric(12,2) NOT NULL | soma dos valores a mais das pessoas |
| `total_funcoes` | Numeric(12,2) NOT NULL | soma pela função vendida (base do cliente) |
| `ajuste`, `markup` | Numeric(6,3) NOT NULL | os números das Configurações usados na conta |
| `imposto_nota` | Numeric(12,2) NULL | quanto do valor do cliente é o imposto da nota |
| `valor_cliente` | Numeric(12,2) NOT NULL | o que sobe na venda e vira a linha de acréscimo |
| `venda_antes`, `venda_depois` | Numeric(12,2) NULL | preenchidos ao aplicar |
| `confirmado_por_id` / `_nome` / `confirmado_em` | FK `users` SET NULL / String(120) / DateTime | "Elenco confirmado" (Casting) |
| `aplicado_por_id` / `_nome` / `aplicado_em` | idem | "Aplicar hora extra" |
| `encerrado_por_id` / `_nome` / `encerrado_em` | idem | descartada ou desfeita |
| `criado_em` | DateTime NOT NULL | `now_sp()` |

Regras:
- No máximo uma linha `aguardando` por evento (índice único parcial
  `uq_horas_extras_aguardando_por_evento` em `event_id WHERE situacao = 'aguardando'`). "Elenco
  confirmado" de novo regrava a mesma linha.
- "Aplicar" promove a `aguardando` do evento a `aplicada` (refazendo linhas e totais com a conta do
  momento) ou cria uma `aplicada` nova.
- Transições: `aguardando → aplicada | descartada`; `aplicada → desfeita`. Nada é apagado.

## `horas_extras_linhas` (`HoraExtraLinha`)

Uma por pessoa que fica.

| Coluna | Tipo | Nota |
|---|---|---|
| `id` | Integer PK | |
| `hora_extra_id` | FK `horas_extras_do_evento.id` `ON DELETE CASCADE`, NOT NULL | índice |
| `event_role_id` | FK `event_roles.id` `ON DELETE SET NULL` | a vaga pode ser excluída depois |
| `talento_id` | FK `talents.id` `ON DELETE SET NULL` | |
| `talento_nome` | String(200) | texto, para a conta sobreviver à vaga |
| `personagem` | String(120) NOT NULL | |
| `funcao` | String(200) NOT NULL | "Ator cara-limpa (show)", "Coordenador (show)", "Técnico de Som"… |
| `referencia` | String(20) NOT NULL | `tabela` · `padrao_ator` |
| `hora_funcao`, `hora_pessoa` | Numeric(10,2) NOT NULL | valor de uma hora extra: função vendida × pessoa |
| `valor_funcao`, `valor_pessoa` | Numeric(10,2) NOT NULL | pelo tempo da conta |
| `cache_antes`, `cache_depois` | Numeric(10,2) NULL | preenchidos ao aplicar |
| `cap_antes`, `cap_depois` | Numeric(10,2) NULL | idem; NULL = vaga sem limite |

Sem `relationship` a partir de `CalendarEvent` nem de `EventRole`: os FKs com `ON DELETE` resolvem
exclusão de evento e de vaga sem depender do ORM (padrão da `AlteracaoDeCache`).

## O que a aplicação escreve em tabelas que já existem

| Onde | O quê |
|---|---|
| `calendar_events` | `sale_value += valor_cliente`; `sale_value_gross += valor_cliente` (se não nulo); `end_at += minutos` (salvo "O horário já está certo") |
| `event_acrescimos` | linha nova: `tipo="Hora extra"`, `is_percent=false`, `value=amount_brl=valor_cliente`, `is_bv=false` |
| `event_roles` | `cache_value += valor_pessoa`; `cache_cap += valor_pessoa` e `teto_autorizado += valor_pessoa` quando não nulos; `cache_cap_note` ganha " · hora extra R$ X"; `event_changed_at`/`change_description` para convite aceito |
| `alteracoes_de_cache` | pela 368, quando a vaga está No banco ou Paga |
| `event_acrescimos` (BV) | BV a pagar acompanha a venda (305) |
| `commission_payments` | pelo sincronizador de comissão |
| `event_logs`, `notifications` | histórico e sino |

## Configuração

`SiteSetting.pricing_config` (JSON) ganha `"hora_extra": {"ajuste": 1.0, "markup": 1.5}`. Config salva
antes da 374 recebe o padrão em `_migrate`.
