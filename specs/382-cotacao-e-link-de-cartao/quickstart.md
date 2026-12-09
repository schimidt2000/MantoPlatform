# Como conferir — 382, Entrega 1

## Verify

```powershell
$env:DATABASE_URL = (Get-Content C:\Users\schim\Desktop\Manto_Platform\.local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'; $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'; python specs/382-cotacao-e-link-de-cartao/verify_382.py
```

Esperado: os onze cenários da spec verdes; os quatro marcados "deve falhar" recusando (400, 403, 401).

## Typecheck e lint

```powershell
cd frontend; npm run typecheck
```

```powershell
ruff check app/orcamento/cartao.py app/api/cartao_read.py app/api/orcamento_write.py app/orcamento/settings.py
```

## Telas (Browser pane, 390 px e tela larga)

1. **Resultado do orçamento**: gerar um orçamento, tocar em "Ver no cartão" numa duração; conferir doze linhas, o
   valor-base no título, "Copiar valores do cartão" → "Valores copiados".
2. **Página do evento**: venda com saldo → "Quanto fica no cartão" abre sobre o que falta; trocar o valor e ver a
   tabela refazer; venda quitada → campo vazio pedindo o valor.
3. **Config. Preços**: seção "Cartão de crédito" com doze campos; salvar 7,50 em 3x e reabrir a cotação; digitar 0
   e ver o erro no campo. Restaurar 7,01.

## Conferência contra a operadora (SC-002, antes de avisar a equipe)

Pedir ao dono o que o app da InfinitePay mostra para dois valores (ex.: R$ 1.000,00 e R$ 2.350,00) em 1x, 6x e
12x, e comparar com a tabela do sistema. Diferença além de centavos: rever a fórmula (`research.md` R1) ou a
tabela (plano de recebimento diferente do "Em 1 dia útil").

---

# Como conferir — 382, Entrega 2 (link de cartão)

## Verify

```powershell
$env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'; $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'; python specs/382-cotacao-e-link-de-cartao/verify_382_link.py
```

Esperado: 16/16. A InfinitePay é dublada dentro do verify (nenhuma chamada sai); a InfiniteTag e o segredo do
aviso do espelho são trocados por valores do verify e devolvidos no fim. Vizinhos que tocam o mesmo código e
devem seguir verdes: `verify_382.py` (11), `specs/340-caixa-de-avisos/verify_340.py` (64),
`specs/310-pagamento-loja-virtual/verify_310.py` (652) e `specs/318-pix-recebido-por-email/verify_318.py` (37) —
os três últimos com `$env:PYTHONPATH = (Get-Location).Path`.

## Tela (Browser pane, 390 px e tela larga)

Fora da produção a trava de ambiente impede a criação do link, e sem `INFINITEPAY_API_KEY` o botão nem aparece.
Para ver a tela, o backend local sobe por um lançador que troca `infinitepay_client._post` por um dublê e põe uma
chave inventada na configuração do processo (o mesmo dublê do verify). Página do evento, aba Comercial, bloco
"Comprovantes de pagamento":

1. "Gerar link de cartão" abre com o que falta da venda; valor acima do que falta acusa no campo e desliga o botão.
2. Gerar: o diálogo vira "Link gerado", com "Copiar mensagem" e "Copiar link"; a lista "Links de cartão" mostra o
   link aguardando, a validade e "Cancelar link".
3. Aviso de pagamento entregue ao backend local: em até 20 s, sem recarregar, o lançamento aparece ("Cartão pelo
   link · 6x", selo "automático", "Ver recibo"), o "falta" diminui e o link vai para "1 link encerrado".
4. Com um link aguardando, o diálogo avisa que o anterior será cancelado e o botão vira "Cancelar o anterior e
   gerar"; com a operadora fora, a mensagem aparece e o link anterior continua aguardando.

## Antes de avisar a equipe (depende do dono)

Nada da Entrega 2 foi exercitado contra a InfinitePay de verdade: ela não tem ambiente de teste, e a chave de API
ainda não existe. O primeiro link real é o teste.

1. **Chave de API**: no app ou na Conta Web da InfinitePay, Configurações do Checkout → "Habilitar checkout
   integrado" → criar a chave. Ela aparece uma vez só. Cadastrar como `INFINITEPAY_API_KEY` no `manto-backend`
   do Render (fora do horário da equipe: a troca de variável reinicia o backend). Sem a chave, o botão "Gerar
   link de cartão" não aparece e nada mais muda. A chave começa com `inchk_`; salvar com "Save only" guarda a
   variável sem reiniciar, e ela passa a valer no próximo deploy ou reinício do backend (o log de subida diz
   `[infinitepay] … api_key=configurada`).
   **A chave também muda a loja virtual**, que já está em produção: com ela, o link da loja passa a levar
   `single_payment` e `valid_until` (o fim da reserva), caminho escrito na 310 e nunca exercitado com chave
   real. Vale a partir do primeiro reinício do backend, seja qual for o deploy. Se a loja estiver vendendo,
   fazer um pedido de teste nela logo depois.
2. **Primeiro link**: numa venda de verdade com valor a receber, gerar um link de valor baixo (R$ 5,00, por
   exemplo), abrir e conferir, antes de pagar:
   - a página mostra o valor certo e as parcelas com acréscimo (taxa por conta de quem paga);
   - a validade é a que a tela informou.
3. **Pagar** o link no cartão e conferir, em até cinco minutos:
   - o lançamento aparece na venda pelo valor do link (sem a taxa), com "Ver recibo";
   - o sino avisou Comercial e Financeiro;
   - em `/loja-virtual` → "Pagamentos a conferir" não ficou nada do link.
4. **Se o lançamento não aparecer**: o aviso fica na fila e é tentado de novo por 48 horas. O ponto mais provável
   é a reconsulta (`payment_check`) responder de um jeito diferente do que a loja recebe; o registro do aviso
   (`virtual_payment_notifications`, `order_nsu` começando com `venda-`) guarda a resposta em `recheck_payload`.
5. **No dia útil seguinte**, quando o repasse cair no banco: em "PIX recebidos" ele deve aparecer como conta
   própria ("repasse da InfinitePay de link de cartão já lançado na venda"), sem sugerir a venda. Se sugerir, não
   confirmar (o dinheiro já está lançado) e avisar: a faixa de centavos do repasse precisa de ajuste.
