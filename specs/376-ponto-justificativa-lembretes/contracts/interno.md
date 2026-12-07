# Contratos internos — 376

Assinaturas combinadas entre as frentes (núcleo do ponto, lembretes e push, verify). Quem implementa
pode acrescentar ajudantes privados; os nomes e os retornos abaixo não mudam sem avisar a sessão
principal. `K` é `app.rh.constantes`.

## `app/rh/ponto_calculo.py` (puro)

```python
def janela_prevista(ctx: Contexto): ...
# O `_janela_prevista` de hoje, com nome público e o mesmo retorno (entrada e saída previstas do dia,
# já deslocadas pela ausência de trecho aceita; nada quando o dia não tem previsto).

@dataclass(frozen=True)
class ForaDoHorario:
    previsto: datetime      # a entrada ou a saída prevista com que a batida foi comparada
    diferenca_min: int      # minutos cheios, sempre positivo
    sentido: str            # K.SENTIDO_ANTES | K.SENTIDO_DEPOIS

def fora_do_horario(ctx: Contexto, tipo: str, quando: datetime, limite_min: int) -> ForaDoHorario | None: ...
# Só K.TIPO_ENTRADA e K.TIPO_SAIDA. `quando` é truncado no minuto. Devolve None quando o dia não tem
# previsto, quando há cobertura (férias, dia sem expediente, ausência aceita de dia inteiro) ou
# quando a diferença é <= limite_min. Pede quando diferença > limite_min.

# Resultado ganha:
almoco_descontado_min: int = 0
# Minutos do intervalo previsto descontados sem o almoço batido (o desconto presumido de
# `_intervalo`). Zero quando o almoço foi batido, quando o dia não fechou ou em dia de evento.
```

## `app/rh/ponto_ops.py`

```python
def limite_da_justificativa() -> int: ...
# site_settings.ponto_justificar_apos_min, ou K.JUSTIFICAR_APOS_PADRAO_MIN sem a linha.

def bater(user, *, tipo, lat, lng, precisao_m, event_id, justificativa: str | None = None): ...
# Retorno igual ao de hoje: (marcacao, criada).
# - Só entrada e saída sem evento passam pela regra; almoço e evento ignoram `justificativa`.
# - A regra roda depois de `_conferir_local` e antes de `_gravar_batida` (fora do local continua
#   virando tentativa, com o código de sempre).
# - Fora do limite e motivo vazio (None ou só espaços): RhRecusa 409, codigo K.RECUSA_JUSTIFICATIVA,
#   extras previsto="HH:MM", agora="HH:MM", diferenca_min=int, sentido=str. NÃO grava PontoTentativa:
#   levanta `RhRecusa` direto, nunca por `_recusar` (é `_recusar` quem grava a tentativa).
# - Fora do limite e motivo com mais de K.JUSTIFICATIVA_MAXIMO caracteres (depois do strip): erro de
#   campo 400, `erros.campo("justificativa", ...)`.
# - Dentro do limite, o motivo enviado é descartado sem olhar o tamanho: `marcacao.justificativa`
#   fica NULL.
# - Dia coberto (férias, dia sem expediente, ausência aceita de dia inteiro): `fora_do_horario`
#   devolve None; a batida segue como hoje e vira "a rever" pelo motivo da cobertura.
# - Batida repetida (mesmo tipo, mesmo dia) segue devolvendo a existente, sem olhar o motivo.
```

## `app/rh/cadastro_ops.py`

```python
def definir_regras(dados: dict) -> dict: ...
# Valida e grava site_settings.ponto_justificar_apos_min (inteiro, K.JUSTIFICAR_APOS_MINIMO a
# K.JUSTIFICAR_APOS_MAXIMO) e ponto_lembrete_almoco ("HH:MM"). Os dois obrigatórios. Devolve o que
# `rh_leitura.regras()` devolve. Erro de campo 400 (`erros.campo`), como em `definir_sede`:
# "Informe um número de 5 a 120." e "Informe a hora do lembrete, como 12:00."
```

## `app/rh/rh_leitura.py`

```python
def regras() -> dict: ...
# {"justificar_apos_min": 15, "lembrete_almoco": "12:00"}

# serializar_marcacao(...)  -> acrescenta "justificativa": str | None
# serializar_dia(...)       -> acrescenta "almoco_descontado_min": int
# meu_ponto(...)            -> acrescenta "lembretes": {"ligado": bool}
# painel(...)               -> acrescenta "regras": regras()
# _a_rever(...)             -> motivo K.REVER_FORA_DO_HORARIO para batida com justificativa e
#                              revista_em IS NULL; motivo de cobertura ou de evento vem na frente.
#                              O item leva "justificativas": [ {marcacao_id, tipo, hora, texto,
#                              previsto, diferenca_min, sentido} ] sempre que houver.
#                              `pendencias()` segue lendo só até ontem (hoje nunca é pendência); o
#                              `rever` do dia em `ponto_da_pessoa` segue a regra que já vale lá.
```

## `app/rh/lembrete_ops.py` (novo)

```python
def devidos(ctx: Contexto, agora: datetime, *, hora_almoco: time,
            janela_min: int = K.LEMBRETE_JANELA_MIN) -> list[str]: ...
# Pura. Tipos de lembrete (K.LEMBRETE_*) devidos em `agora` para o dia de `ctx` (research R-6).
# Não conhece agenda: o corte "dia com evento na escala" é do ciclo.

def hora_do_almoco() -> time: ...
# site_settings.ponto_lembrete_almoco, ou K.LEMBRETE_ALMOCO_PADRAO sem a linha.

def ligado(user) -> bool: ...
def ligar(user, valor: bool) -> bool: ...
# users.ponto_lembretes. `ligar` grava, comita e devolve o valor gravado. Não toca nos aparelhos.

def aviso_do_lembrete(tipo: str, dia: date, previsto: datetime | None) -> push_ops.Aviso: ...
# Textos da research R-10; link="/ponto"; tag=f"ponto-{tipo}-{dia.isoformat()}";
# publico=PUBLICO_PONTO; ttl_s=K.LEMBRETE_TTL_S (20 minutos, não as 24 horas das Conversas).

def ciclo(agora: datetime | None = None, *, user_ids: Iterable[int] | None = None) -> int: ...
# Uma passada. `agora` padrão = relogio.agora(). `dia` = agora.date(). Devolve quantos lembretes
# reservou e mandou entregar.
# - Sai com 0, sem tocar o banco, quando push_ops.parado().
# - Candidatos: pessoa ativa e com acesso, com jornada vigente no dia, users.ponto_lembretes = TRUE e
#   pelo menos um aparelho em push_assinaturas. Com `user_ids`, só essas pessoas (é o que o verify
#   usa: o espelho traz jornadas e aparelhos reais).
# - Para cada tipo devido: INSERT em ponto_lembretes ... ON CONFLICT DO NOTHING RETURNING id; commit;
#   só quem inseriu entra no lote.
# - A entrega é UMA chamada a push_ops.despachar_varios(lotes) por passada (a 332 proíbe uma thread
#   por aviso). Sem lote, não chama.
# - K.LEMBRETE_SAIDA não sai para quem está na escala de um evento no dia (ponto_ops.eventos_do_dia).
# - Exceção de uma pessoa não derruba as outras (registra e segue).
```

## `app/push/push_ops.py`

```python
@dataclass(frozen=True)
class Aviso:
    ...
    publico: str = PUBLICO_CONVERSAS   # novo; não vai no corpo entregue ao aparelho
    ttl_s: int | None = None           # novo; None = K.TTL_S (24 h). Também não vai no corpo.

def parado() -> bool: ...
# O `_parado()` de hoje, público (o privado pode ficar como alias).

# _aparelhos(user_ids, publico=PUBLICO_CONVERSAS): Conversas = quem `e_da_equipe` (como hoje);
# ponto = pessoa ativa e com acesso (o mesmo critério de "pode entrar no sistema" que o projeto já
# usa). O filtro roda na entrega.
# _entregar passa `ttl=aviso.ttl_s or K.TTL_S` a `webpush.enviar`.
```

## `app/api`

- `push.py::_negado()`: libera `pode_conversas(user) or bate_ponto(user)`; o comentário `RBAC:` do
  topo do módulo passa a dizer isso (Princípio XIII).
- `ponto_write.py`: `POST /api/ponto/marcacoes` lê `justificativa`; `PUT /api/ponto/lembretes`
  (gate `_require_ponto`) chama `lembrete_ops.ligar`.
- `rh_write.py`: `PUT /api/rh/regras-do-ponto` (gate `_require_rh`) chama
  `cadastro_ops.definir_regras`.

## `app/__init__.py`

`_start_ponto_lembretes(app)`: atrás de `MANTO_SEM_THREADS`, no padrão de `_start_whatsapp_sweep`
(research R-8). Chama `lembrete_ops.ciclo()` a cada `K.LEMBRETES_INTERVALO_S`.
