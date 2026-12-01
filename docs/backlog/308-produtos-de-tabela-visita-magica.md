# 309 — Produtos de tabela (pacote fechado) na Calculadora de Orçamento

> Numerada **309**: a 308 foi alocada por outro chat (`308-casting-sem-compromisso-interno`) na árvore
> principal em 19/10 11:54; a 309 vive no worktree `C:\tmp\mp309` (branch `309-produtos-de-tabela`,
> spec em `specs/309-produtos-de-tabela/`). Onde este texto diz "308", leia 309.
>
> Plano de análise (19/10/2026), ANTES do `/speckit-specify`. Nasce do pedido do dono depois da 307:
> "para produto com tabela de venda, o preço ao cliente é dado e os cachês são definidos à parte — não
> um derivado do outro". Mapeado por três leitores de código, desenhado por três arquitetos
> concorrentes e refutado por três céticos (workflow `wf_21e30e2c-5fe`); este documento é a síntese.
> Decisões em aberto no fim; nada aqui está codado.

## 1. O problema (por que a 307 ficou confusa)

A calculadora monta o preço como `(Σ cachês da tabela + coordenador) × markup + pós-markup`. Para a
Visita Mágica sair em R$ 2.500 / R$ 3.600 (tabela de venda), a 307 pôs "Papai Noel" em **712** e
criou "Ajudante do Noel" em **423** — engenharia reversa do preço. Só que o mesmo número é o **teto**
(`cache_cap`) da vaga do evento, e o pago real de 2025 foi **600 / 270** (planilha de pagamentos; ver
memória `manto_cache_noel_planilha_2024_2025`). Qualquer casting digita um valor alto, o sistema
rebaixa ao teto e grava 712 — "pagar o teto" é um clique, e cachê não desce. Markup especial por
evento foi descartado: contaminaria todos os personagens do mesmo evento.

Agravante de calendário: `_migrar_307` troca o Noel `600→712` **em toda carga** — editar a tabela
para 600 não gruda; e eventos de Natal já estão nascendo com teto 712/423 desde 16/10.

## 2. Desenho recomendado — "produto de tabela"

Um bloco novo `produtos` no `pricing_config` (JSON em `site_settings`, sem migration; chave ausente =
comportamento de hoje). Um produto tem **preço ao cliente** (normal e por faixa de data especial) e a
**composição de vagas**; o cachê de cada vaga vem **pela tabela** (`cache: null`) ou é fixado no
produto. O preço do produto entra na conta **depois do markup** e **antes** de brinde, noturno,
transporte, acréscimos e NF — assim BV (305), NF e a conta inversa do evento continuam batendo, e o que
a vendedora adicionar fora do produto segue a fórmula normal.

```json
"produtos": {
  "visita_magica": {
    "rotulo": "Visita Mágica — Papai Noel", "descricao": "visita de até 1h", "ativo": true,
    "preco": 2500,
    "por_faixa": {"natal": {"preco": 5000}},
    "vagas": [
      {"label": "Papai Noel",  "tipo": "especial",    "cache": null},
      {"label": "Coordenador", "tipo": "coordenador", "cache": null},
      {"label": "Maquiador",   "tipo": "maquiador",   "cache": null}
    ],
    "inclui_noturno": true,
    "nota_mensagem": ""
  },
  "visita_magica_ajudante": {
    "rotulo": "Visita Mágica — Papai Noel + Ajudante", "descricao": "visita de até 1h", "ativo": true,
    "preco": 3600,
    "por_faixa": {"natal": {"preco": 6500}},
    "vagas": [
      {"label": "Papai Noel",       "tipo": "especial",    "cache": null},
      {"label": "Ajudante do Noel", "tipo": "especial",    "cache": null},
      {"label": "Coordenador",      "tipo": "coordenador", "cache": null},
      {"label": "Maquiador",        "tipo": "maquiador",   "cache": null}
    ],
    "inclui_noturno": true,
    "nota_mensagem": ""
  }
}
```

- `cache: null` = **pela tabela vigente na data**: Papai Noel 600 (tabela normal) / 1.000 (faixa
  natal); Ajudante 270 / 650; Coordenador 250 / 500; Maquiador 250. Uma fonte só para o cachê —
  o produto só sabe de **preço e composição**. `cache: 650` (número) fixa quando divergir.
- **Preço fixo por evento** (recomendado — decisão D1): a Visita custa 2.500 em qualquer duração do
  orçamento; não escala por 1h–4h nem pela régua > 4h. Num orçamento "festa de 4h + Visita", as
  colunas 1h–4h mostram boneco × markup por coluna **+ 2.500** fixo. Sem números inventados de
  2h–4h (os 2.750/2.880/3.000 e os 10.000/15.000/20.000 que os arquitetos propuseram não existem
  na tabela do dono).
- **Vagas do produto são flat**: teto 600 em qualquer coluna; a visita é de 30–60 min dentro do
  evento. O pago de 2025 era por evento, não por hora.
- `por_faixa` mora **dentro do produto** (não em `datas_especiais.natal`, que `_normalizar_faixa`
  reconstrói só com 7 chaves). Produto sem variante numa data de faixa: vende pelo preço normal **com
  aviso dourado forte** ("Visita Mágica sem preço de 24/12") — ou bloqueia (decisão).

### Calculadora (`/orcamento`)

Card **"Produtos de tabela"** no topo da coluna direita, antes de Equipe: `Combobox` de `@manto/ui`
(nunca `<select>`), lista de selecionados com rótulo, chip "preço de tabela", "inclui Papai Noel ·
Coordenador · Maquiador" e Remover; pode repetir o produto (dois Noéis no condomínio). Em Equipe, o
contador de Coordenador mostra "1 incluído no produto" e não desce abaixo do que os produtos trazem
(regra única `coordenador_qty_total − coord_produtos`, usada pela venda E pelo teto — senão cobra
coordenador em dobro). Payload ganha a chave `produtos: [{chave}]` **ao lado** de `performers` (não um
`type` novo — backend velho na janela do deploy ignoraria e cobraria R$ 0 + noturno). "Gerar
Orçamento" fica travado se há produto selecionado e `quote.produtos` veio ausente.

Memória: linha nova tipo `produto` ("Visita Mágica — Papai Noel · preço de tabela · 2.500"), depois de
"= Após markup"; a memória continua somando com o total (hotfix 210). Mensagem/PDF: o produto aparece
como linha própria ("Visita Mágica — Papai Noel (até 1h): R$ 2.500") e os personagens dele na lista da
equipe. Com só o produto no orçamento, as 4 durações são iguais — a tela mostra um valor só.

### Núcleo

`app/orcamento/produtos.py` (novo, puro): `resolver_produtos(selecao, cfg, faixa)` e
`cache_da_vaga(vaga, faixa, cfg)` — **fonte única** chamada por `calculate_quote` (venda) e por
`_compute_performer_caches` (teto). Chave de produto desconhecida → `QuoteValidationError("produtos")`
na venda; no teto (snapshot antigo com produto apagado) → vaga nasce **sem teto com aviso**, nunca
teto 0. `ativo: false` some do Combobox mas continua resolvendo snapshots antigos.

### Teto e vagas (calendar)

`_compute_performer_caches` lê `snapshot["produtos"]` e emite, **primeiro**, as vagas dos produtos
(teto = cachê resolvido, flat, sem régua), depois os performers avulsos, depois os extras — mesma
ordem no prefill e na criação (pareamento posicional). Coordenadores: os dos produtos primeiro (pela
tabela/faixa), depois os genéricos. Maquiador: a vaga do produto vale; makes de avulsos entram como
`make_2_adicional`. Cachê da vaga **continua nascendo vazio** com teto = cachê real (decisões 236/238
intactas): "pagar o teto" vira pagar o combinado. Vínculo 273 casa por nome — labels dos produtos
iguais aos nomes usados no título ("Papai Noel", "Ajudante do Noel").

### O que acontece com 712 / 423

Com o preço vindo do produto, o número do especial volta a ser **o cachê**: "Papai Noel" →
`[600, 650, 675, 700]`, "Ajudante do Noel" → `[270, 320, 345, 370]` (2h–4h na progressão; a confirmar).
`_migrar_307` perde a troca `600→712` em toda carga; `_migrar_308` faz a inversa **guardada** (só se o
Noel estiver exatamente em `[712, 800, 850, 900]`). **Não excluir** os dois especiais em 2026: orçamento
pré-308 com o especial "Papai Noel" que virar evento depois da exclusão nasceria com **teto 0** em
silêncio (`get_especial_prices` devolve zeros para personagem fora da tabela). Noel avulso (dentro de
festa grande) passa a custar 600 × 2,6 = R$ 1.560 na linha dele (sozinho com coordenador: R$ 2.210); a
calculadora avisa "Para a Visita Mágica use o produto" quando "Papai Noel" entra sem produto.

### Interações (regras fechadas)

| Item | Regra |
|---|---|
| Noturno +50/pessoa ≥ 19h | **Produto não soma** (`inclui_noturno: true`): a tabela de venda é o preço e o cachê combinado não depende da hora — em 24/12 quase toda visita é à noite; somar daria 5.100/6.650 ao cliente e teto 1.050/700/550 (decisão D2). Avulsos continuam somando |
| Fora de SP (262) | Soma por cima do produto (van/carro + adicionais por pessoa, contando as pessoas do produto); teto das vagas ganha a parcela como hoje |
| NF ÷ 0,84 · acréscimos % · PIX −5 % | Sobre o total com o produto (mantém BV 305 e `_conta_inversa`) |
| Régua > 4h | Avulsos escalam; o produto fica fixo (`total_custom = (total_4h − Σprodutos) ÷ 4 × h + Σprodutos`) |
| Personalizado | `valor_final`: o digitado vence tudo (linha do produto sai da memória); `multiplicador`: não multiplica o produto (`cache_base × mult + Σprodutos`) |
| Faixa natal da 307 | Continua valendo para **avulsos** em 24/25 (markup 3,34, piso 650, nota); o produto usa o próprio preço e ignora o markup |
| EducaManto | `payload.pop("produtos", None)` em `_totais_contratacao`; card só na calculadora; `PerformersEditor` ganha prop opcional |
| Orçamentos antigos | Snapshot sem `produtos` = conta de hoje; congelados |
| Visibilidade | `/opcoes` já entrega a tabela inteira a todo comercial — os cachês do produto também chegam; registrar (recorte só-superadmin = fatia própria) |

## 3. Fatia 0 agora — hotfix 307b (1 noite), antes da 308

A venda de Natal está acontecendo. Enquanto a 308 não sai:

1. `_migrar_307` deixa de trocar `600→712`; o dono põe Papai Noel **600** e Ajudante **270** na tabela
   (teto honesto imediato em todo evento novo; 24/25 já é 1.000/650/500 pela faixa).
2. Equipe vende a Visita por **"Personalizar valores → valor final" 2.500 / 3.600** (5.000 / 6.500 em
   24/25): o digitado vence, o teto segue a tabela. Caminho que já existe, zero código.
3. Script `scripts/oneoff/rebaixar_tetos_noel_307b.py`: relatório das vagas Papai Noel/Ajudante com
   `cache_cap` 712/423, `cache_value IS NULL`, `talent_id IS NULL` → `--execute` rebaixa para 600/270
   (molde `reclassificar_fora_de_sp.py`; o dono roda no Shell do Render).
4. `verify_307.py` atualizado (cenários que afirmam 712/2.501/3.601 passam a afirmar 600/2.210/
   2.912 e teto 600) — mudança de regra documentada no `docs/03`.

## 4. Esforço e fatias da 308

6–7 noites (os céticos derrubaram as 5 dos arquitetos): N1 spec/clarify/plan + `verify_308.py` antes
do núcleo (~18 cenários, config real restaurada por conexão separada, criação de evento por API com
Google suprimido, `assign_role` por papel, vínculo 273); N2–N3 núcleo (`produtos.py`, settings +
validação + migração guardada, `quote_ops`, endpoint, EducaManto); N4 teto/vagas + script; N5–N6 telas
(card da calculadora, card de configuração no molde do `DatasEspeciaisCard` — formulário aninhado,
maior que o da 307 —, resultado, PDF, rehydrate em 5 lugares); N7 converge + docs + regressão
305/307. `#103` (select nativo de especiais → Combobox) fica em fatia Nível 2 própria.

## 5. Decisões do dono

| # | Decisão | Recomendação |
|---|---|---|
| D1 | Preço do produto: **fixo por evento** ou por duração 1h–4h | **DECIDIDO 19/10**: fixo por visita. O produto é SÓ a Visita Mágica padrão (tempo e roteiro pré-determinados — a arte da tabela): Noel; Noel + ajudante/duende. "Evento de 3 horas com Papai Noel não tem nada a ver com essa tabela: vai para o cálculo normal" |
| D2 | Noturno +50/pessoa sobre o produto | **DECIDIDO**: embutido — tabela de venda é o preço; cachê combinado não depende da hora |
| D3 | "Papai Noel"/"Ajudante do Noel" avulsos | **DECIDIDO**: voltam a **600/270** (cachê real) e ficam na tabela, com aviso "use o produto"; não excluir em 2026 |
| D4 | Fatia 0 (307b) agora | **DECIDIDO: não** — tudo na 308 (remoção da troca 600→712, migração inversa guardada e script dos tetos 712/423 já gravados entram na feature) |
| D5 | Visita inclui vaga de Maquiador (sem cobrar à parte) | Sim — 2025 pagou make em 4 de 5 visitas dentro dos 2.500 |
| D6 | Dois produtos (Noel; Noel + Ajudante) ou um com opcional | Dois — é a tabela que vai ao cliente |
| D7 | Coordenador do produto pela tabela (250; 500 na faixa) | Sim — o que você pediu; os 300 de 2025 eram o noturno |
| D8 | Produto sem preço de 24/25 na data de faixa | Vende pelo normal com aviso dourado forte (ou bloquear) |
| D9 | Descrição ao cliente ("visita de até 1h"; presentes?) | "até 1h"; sem a frase de presentes (veto da 307) |
| D10 | Cachês do produto visíveis à vendedora via `/opcoes` | Aceitar como hoje; recorte só-superadmin em fatia própria |
| D11 | Dois exemplares do mesmo produto = 2 coordenadores | Sim (um por visita) |
| D12 | Nome na tela: "Produtos de tabela" × "Pacotes fechados" | "Produtos de tabela" |

## 6. Riscos que a spec tem de cobrir (dos céticos)

Coordenador em dobro · pareamento posicional prefill × criação · vínculo 273 por nome · janela de
deploy (bundle novo × backend velho) · `_migrar_308` dentro do `try` de `load()` (exceção devolve
DEFAULTS à tabela inteira) · produto apagado depois da venda (vaga sem teto com aviso, nunca 0) ·
memória que não soma no personalizado · `OrcamentoHistory.total_2h..4h` quando só o produto é vendido ·
verify_307 reescrito onde afirma 712 · eventos já criados com teto 712/423 (script do 307b).

## 7. Fora de escopo

Markup por item · piso de cachê no casting ("não pode pagar menos de 600" — regra nova em
`casting_ops`, contradiz a 236) · pacote de 30 min com coluna própria · outros produtos além da Visita
(o modelo é genérico; o cadastro é do dono) · troca do `<select>` de especiais (#103).
