# Decisões — índice

> Uma nota por decisão de arquitetura: **contexto, decisão, alternativas e consequências**. O
> nome é `AAAA-MM-DD-assunto.md` (data da decisão) e o modelo é
> [`templates/decisao.md`](../templates/decisao.md). Toda decisão de arquitetura tomada numa
> sessão vira nota aqui, e a entrada da feature no [docs/03](../03_HISTORICO_MUTACOES.md) aponta
> para ela. O 03 continua sendo o registro de **o que** entrou e **quando**; aqui fica o **porquê**.
>
> Antes de implementar, leia as decisões do domínio que você vai tocar. Decisão que mudou não se
> apaga: a nota antiga vira `situacao: substituída` e aponta para a nova.

## Infraestrutura e deploy

| Decisão | Data | Situação |
|---|---|---|
| [A imagem do "Avisar grupo" é desenhada no navegador](2026-12-18-imagem-do-aviso-no-navegador.md) | 2026-12-18 | vigente |
| [Produção no Render; o Railway está banido](2026-08-28-producao-no-render.md) | 2026-08-28 | vigente |
| [Registro da contingência Railway → Render](CONTINGENCIA_RENDER.md) (documento anterior ao formato) | 2026-08-28 | histórico |
| [Arquivos no disco do backend; armazenamento externo só depois do Natal](2026-06-24-arquivos-no-disco-do-backend.md) | 2026-06-24 | provisória |
| [Variável de ambiente nova nasce com default real](2026-09-08-env-nova-nasce-com-default.md) | 2026-09-08 | vigente |

## Arquitetura do código

| Decisão | Data | Situação |
|---|---|---|
| [O teclado do celular tem uma medição só](2026-12-23-teclado-do-celular-uma-medicao.md) | 2026-12-23 | vigente |
| [Flask como API JSON e três SPAs React](2026-07-20-api-json-e-tres-spas-react.md) | 2026-07-20 | vigente |
| [Remoção do Jinja pausada](PARADA_REMOCAO_JINJA.md) (documento anterior ao formato) | 2026-08-20 | vigente |
| [Núcleo em `*_ops.py`; endpoint só valida RBAC; sem repositório](2026-07-21-nucleo-em-ops-sem-repositorio.md) | 2026-07-21 | vigente |
| [Migration se escreve à mão](2026-07-03-migrations-escritas-a-mao.md) | 2026-07-03 | vigente |
| [Dinheiro só pelo `@manto/money`](2026-06-04-dinheiro-so-pelo-manto-money.md) | 2026-06-04 | vigente |
| [A pessoa da equipe se liga à própria ficha de artista por `users.talent_id`](2026-11-25-pessoa-da-equipe-ligada-a-ficha-de-artista.md) | 2026-11-25 | vigente |
| [O gate do RH é uma função sobre o papel real, sem `permissions`](2026-11-25-rh-por-funcao-e-papel-real.md) | 2026-11-25 | vigente |
| [Página irmã vira aba, e quem desenha a aba é o shell](2026-11-30-abas-de-modulo-no-shell.md) | 2026-11-30 | vigente |

## Esteira, verificação e documentação

| Decisão | Data | Situação |
|---|---|---|
| [Esteira em dois níveis (feature × correção)](2026-09-08-esteira-em-dois-niveis.md) | 2026-09-08 | vigente |
| [Sem pytest: `verify_NNN.py` contra o espelho](2026-07-03-verificacao-por-verify-sem-pytest.md) | 2026-07-03 | vigente |
| [`docs/` como vault do Obsidian](2026-11-23-docs-como-vault-obsidian.md) | 2026-11-23 | vigente |

## Domínios

| Decisão | Domínio | Data | Situação |
|---|---|---|---|
| [O Google manda no elenco; o sync não apaga evento com dinheiro](2026-09-30-google-manda-no-elenco-sync-nao-apaga-venda.md) | agenda | 2026-09-30 | vigente |
| [CRM próprio no lugar do Kommo](2026-10-30-crm-proprio-no-lugar-do-kommo.md) | crm | 2026-10-30 | vigente |
| [Aviso de pagamento em serviço próprio](2026-11-10-aviso-de-pagamento-em-servico-proprio.md) | loja | 2026-11-10 | vigente |
| [`produtos_total` é a parte fixa do orçamento: produtos de tabela + coral](2026-11-24-produtos-total-e-a-parte-fixa-do-orcamento.md) | financeiro | 2026-11-24 | vigente |
| [Cachê de vaga No banco ou Paga pode mudar, mas deixa rastro próprio e avisa os Superadmins](2026-12-01-alteracao-de-cache-depois-do-banco.md) | financeiro | 2026-12-01 | vigente |
| [Cachê que sobe depois de pago vira linha própria de diferença, que só conta depois da aprovação do Superadmin](2026-12-10-diferenca-de-cache-linha-propria.md) | financeiro | 2026-12-10 | vigente |
| [O valor fechado é combinado no pacote; o custo continua no cachê de cada vaga](2026-12-28-valor-fechado-combinado-no-pacote-custo-na-vaga.md) | financeiro | 2026-12-28 | vigente |
| [O crédito da cliente é um pagamento negativo na festa de origem e positivo na festa nova](2026-12-22-credito-em-partida-dobrada.md) | financeiro | 2026-12-22 | vigente |
| [Ponto fora do local é bloqueado; o ajuste passa só pelo RH](2026-11-25-ponto-bloqueia-fora-do-local.md) | rh | 2026-11-25 | vigente |
| [Férias em dias corridos, com saldo por lançamentos, e só o RH lança](2026-11-25-ferias-em-dias-corridos-lancadas-pelo-rh.md) | rh | 2026-11-25 | provisória |
| [Frentes por ocasião; a sugestão lê o formulário ligado](2026-12-01-frentes-por-ocasiao.md) | marketing | 2026-12-01 | vigente |
| [Dia que não é de toda semana é uma marca no dia da jornada, não uma escala por data](2026-12-01-dia-eventual-na-jornada.md) | rh | 2026-12-01 | vigente |
| [Cliente sem horário paga o noturno; o limite de cachê segue o horário real](2026-12-06-noturno-do-limite-pelo-horario-real.md) | agenda | 2026-12-06 | vigente |
| [Batida fora do horário é aceita com o motivo escrito; o RH lê, não aprova](2026-12-07-batida-fora-do-horario-pede-motivo.md) | rh | 2026-12-07 | vigente |
| [Lembrete do ponto sai de uma rotina de minuto no backend; a trava é uma restrição única](2026-12-07-lembrete-do-ponto-por-rotina-de-minuto.md) | rh | 2026-12-07 | vigente |
| [O aviso no celular tem público: Conversas para quem atende, ponto para quem tem jornada](2026-12-07-aviso-no-celular-tem-publico.md) | arquitetura | 2026-12-07 | vigente |
| [Hora extra no dia do evento: a pessoa recebe pela hora da função, a cliente paga a soma das funções × 1,5, e só a Comercial aplica](2026-12-07-hora-extra-no-dia-do-evento.md) | agenda | 2026-12-07 | vigente |
| [A conta do cartão existe só no servidor; as taxas moram no `pricing_config`](2026-12-08-cotacao-do-cartao-so-no-servidor.md) | financeiro | 2026-12-08 | vigente |
| [O link de cartão da venda usa a caixa de avisos e a fila da loja, roteado pelo identificador](2026-12-09-aviso-do-link-de-cartao-pela-caixa-da-loja.md) | financeiro | 2026-12-09 | vigente |
| [O pagamento do link de cartão entra pela porta do comprovante, pelo valor do link e sem arquivo](2026-12-09-pagamento-do-link-pela-porta-do-comprovante.md) | financeiro | 2026-12-09 | vigente |
| [No celular, a navegação é uma barra de ícones embaixo, com um atalho por papel](2026-12-10-barra-inferior-no-celular.md) | arquitetura | 2026-12-10 | vigente |
| [O ISS retido pelo tomador mora no comprovante; a venda fecha por recebido + ISS retido, e a receita continua cheia](2026-12-21-iss-retido-mora-no-comprovante.md) | financeiro | 2026-12-21 | vigente |
| [Busca geral: uma fonte por tipo, o servidor decide, e só casa pelo campo que a pessoa vê](2026-12-18-busca-geral-uma-fonte-por-tipo.md) | arquitetura | 2026-12-18 | vigente |
| [Horários separados viram um valor só, igual nas quatro colunas, e cada vaga leva o limite das horas dela](2026-12-18-horarios-separados-valor-unico.md) | agenda | 2026-12-18 | vigente |
| [A agenda mostra quem está fora lendo o RH; folga lançada pelo RH é ausência aceita](2026-12-21-folgas-na-agenda-leem-o-rh.md) | agenda | 2026-12-21 | vigente |
| [As fotos da luminária moram no Drive da Manto; a plataforma guarda só o link e repassa o download em fluxo](2026-12-16-fotos-da-luminaria-no-drive.md) | arquitetura | 2026-12-16 | vigente |
| [O desconto de material no cachê é previsto na leitura e só é gravado quando o cachê sai de "Não pago"](2026-12-21-desconto-de-material-previsto-e-gravado.md) | financeiro | 2026-12-21 | vigente |

## De onde vieram

As notas de 2026-06 a 2026-11 foram extraídas pela 359 do [docs/03](../03_HISTORICO_MUTACOES.md),
das specs e da constituição. São as decisões que mais regem o trabalho de todo dia, não todas: o
03 tem cerca de 270 entradas, por feature. Achou no 03 uma decisão que ainda manda no código e
não tem nota? Escreva a nota pelo modelo e liste aqui.
