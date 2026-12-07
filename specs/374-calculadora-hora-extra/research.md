# Pesquisa — 374 (hora extra no dia do evento)

Lido em `origin/main` `67122d01` (07/12/2026). Cada decisão: o que foi escolhido, por quê, e o que ficou
de fora.

## R1. De onde sai a função de cada vaga

**Decisão**: da conta do limite de cachê. `_compute_performer_caches(snapshot_limpo, data_evento=…)` dá,
por item do orçamento, o cachê de 1h a 4h da função; `teto_ops._casar_vagas(event, itens)` casa item e
vaga (personagem por nome normalizado, coordenadores na ordem, técnico pelo nome). O "snapshot limpo" é
uma cópia do `form_snapshot` sem horário, sem a marca "Cliente não informou o horário", sem fora de SP e
com `show_sosia_tipo="predefinido"`: sobra o cachê de tabela da função, sem adicional fixo.

**Por quê**: é a mesma conta que criou o limite da vaga; a 339 e a 375 já a reusam do mesmo jeito. O
`perfil_vendido` da vaga é texto para ler, não serve de chave.

**Tipo do evento × orçamento**: se o evento hoje é SHOW e o orçamento não tinha show (ou o contrário), a
cópia do snapshot passa por `teto_ops._snapshot_com_show`, como na troca de tipo (339).

**Rejeitado**: derivar a função do `cache_cap` gravado (ele carrega noturno, fora de SP, carrinho e
ajustes da 375); tabela própria de hora extra por função (o dono quis um número só para mexer).

## R2. Vaga sem item do orçamento

**Decisão**: pelo nome da vaga. Personagem (`role_type != "extra"`) → linha de ator cara-limpa do tipo do
evento, marcada "valor padrão de ator". Apoio cujo nome começa por "coordenador" → linha de coordenador;
"Técnico de Som" → linha do técnico. Maquiador e qualquer outro apoio → "Fora da conta".

## R3. Valor da pessoa × valor da função (opção C do dono)

**Decisão**: `hora_funcao = teto10(cachê_4h ÷ 4 × ajuste)`. `hora_pessoa = hora_funcao` quando o cachê
combinado é maior ou igual ao cachê de tabela da função para a duração do evento (o mesmo item, na conta
cheia, com os adicionais reais — é o limite canônico da vaga); senão `min(hora_funcao, hora de ator do
tipo do evento)`. O valor do cliente usa sempre `hora_funcao`.

**Por quê**: comparar com a conta cheia (noturno, fora de SP) evita rebaixar quem está exatamente no
limite. Uma segunda hora extra não rebaixa ninguém: a hora extra vale mais que o degrau da tabela, então
o cachê já somado fica acima da tabela da duração nova.

## R4. O dinheiro da venda

**Decisão**: `sale_value` e `sale_value_gross` sobem pelo valor do cliente e nasce uma linha
`EventAcrescimo(tipo="Hora extra", amount_brl=valor)`. A linha é informação; venda, cobrança, comissão e
DRE leem `sale_value`. Depois da venda: `acompanhar_bv_da_venda` (BV a pagar em % ou proporcional
acompanha, regra 305) e o sincronizador de comissão injetado pela view.

**Vínculo com o acréscimo**: não há FK. `substituir_acrescimos` apaga e recria as linhas a cada "Salvar"
da aba Comercial, então um id guardado morreria no primeiro salvar. O desfazer procura a linha "Hora
extra" (não BV) de valor igual; se não existe, recusa.

**Nota fiscal**: evento com nota → valor do cliente = base ÷ 0,84 (`divisor_da_nota()`), a conta da
calculadora de orçamento.

## R5. Cachê, limite e a 368

**Decisão**: `cache_value += valor`; `cache_cap += valor` e `teto_autorizado += valor` quando existem (a
hora extra nunca esbarra no limite); a nota do limite ganha " · hora extra R$ X". Antes de mexer,
`alteracao_cache_ops.tirar_foto(role)`; depois, `registrar(...)`: vaga No banco ou Paga gera a pendência
da Planilha e o aviso aos Superadmins. `payment_status` não muda.

**E-mail ao artista**: convite aceito → `event_changed_at`/`change_description` e
`send_event_changed_email`, depois do commit, como o card do Casting.

## R6. Horário de término e o Google

**Decisão**: `end_at += minutos` (salvo "O horário já está certo"). Depois do commit,
`_push_cabecalho_ao_google(event)`, best-effort: falha vira aviso na resposta, a hora extra fica
aplicada. O push respeita `CALENDAR_SUPPRESS_EVENT_WRITES` (processo local não escreve na agenda da
empresa) — é a primeira edição de horário que nasce com a trava.

**Sem aviso de horário ao elenco**: a sincronização só avisa quando o Google devolve algo diferente do
banco; aqui o banco muda primeiro.

**Dívida que nasce**: a agenda passa a mostrar a duração nova; re-aplicar o orçamento ou trocar o tipo do
evento recalcula venda e limites pela tabela da duração nova, por cima da hora extra. Registrar no
`docs/05`.

## R7. "A conta mudou" (FR-020)

**Decisão**: o cálculo devolve uma `assinatura` (SHA-1 do estado que entra na conta: vagas, pessoas,
cachês, situação de pagamento, término, venda, nota, ajuste e markup). "Elenco confirmado" e "Aplicar"
mandam a assinatura de volta; o servidor refaz a conta sob a trava do evento e, se a assinatura não
bate, responde 409 `conta_mudou` com a conta nova. Dois aplicando juntos: o segundo espera a trava e cai
no 409.

## R8. "No dia do evento"

**Decisão**: `now_sp().date() >= event.start_at.date()`. Antes: 409 `antes_do_dia` com a frase da regra
(a ação aparece no menu e explica). Depois do dia: sem prazo.

**Escopo**: fora (a ação nem aparece) para evento cancelado, de grupo (principal ou satélite),
EducaManto, VIRTUAL, ENSAIO, cortesia/permuta ou sem valor de venda, orçamento com produto de tabela ou
coral, e evento sem ninguém escalado com cachê.

## R9. Quem vê o quê

**Decisão**: o corte é na serialização, por `_role_flags(user, impersonate)`: `show_comercial` (Comercial,
Financeiro, Superadmin) recebe o bloco `cliente` e os valores da função; `show_casting` (Casting,
Superadmin) recebe o cachê atual e o novo de cada pessoa. A Comercial vê o valor a mais de cada pessoa,
não o cachê inteiro (regra de hoje do card do elenco). Os gates de escrita usam o papel real.

O `EventLog` do evento só chega ao Superadmin real (`agenda_read`), então a frase do histórico pode levar
o valor do cliente.

## R10. Avisos

**Decisão**: dois `kind` novos. `evento.hora_extra_elenco` (Comercial e Superadmin, menos o autor): "Hora
extra em <evento>: elenco confirmado", corpo com o tempo e o valor a cobrar. `evento.hora_extra_decidida`
(Casting, menos o autor): aplicada (com o total de cachês) ou descartada/desfeita, sem valor de cliente.
Ao aplicar ou descartar, o aviso de "elenco confirmado" daquele registro é lido para todos.

## R11. Configuração

**Decisão**: `pricing_config["hora_extra"] = {"ajuste": 1.0, "markup": 1.5}`; `DEFAULTS`, `_migrate`
(`setdefault` + normalização) e bloco explícito no POST (`validar_hora_extra`: ajuste 0,5–3,0; markup
1,0–3,0; fora disso 400 por campo). A prévia das Configurações vem do backend
(`POST /api/orcamento/hora-extra/previa`), para a regra não ser reescrita em TypeScript.
