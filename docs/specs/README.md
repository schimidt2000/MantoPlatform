# Specs — índice

> **Gerado** por `scripts/indice_specs.py` — não edite à mão; rode o script ao criar uma pasta em
> `specs/`. As specs moram na raiz do repositório (`specs/NNN-nome/`), onde o Spec Kit as lê e
> escreve; os links abaixo saem do vault, então abrem no editor ou no GitHub, não no Obsidian.
> Se a feature já foi entregue, quando e como está no [docs/03](../03_HISTORICO_MUTACOES.md).

## Planos que atravessam várias features

| Plano | Situação |
|---|---|
| [CRM próprio](PLANO_CRM_PROPRIO.md) | fases 325–335 em produção; falta a virada (fase 4) |
| [Remoção do Jinja](PLANO_REMOCAO_JINJA.md) | **pausado** — leia a [parada](../decisoes/PARADA_REMOCAO_JINJA.md) antes |
| [Extração do calendar](PLANO_EXTRACAO_CALENDAR.md) | **pausado** junto com a remoção do Jinja |
| [Backlog de setembro](PLANO_BACKLOG_SETEMBRO.md) | decisões D1–D36; os itens viraram as features 302–326 e o [backlog](../backlog/README.md) |

## Specs numeradas (327 pastas, da mais nova para a mais antiga)

| Feature | Título | Criada |
|---|---|---|
| [`404-politica-de-quem-recebe`](../../specs/404-politica-de-quem-recebe/spec.md) | Quem recebe cada novidade: por evidência, não por palpite | 2026-12-23 |
| [`401-valor-fechado-de-cache`](../../specs/401-valor-fechado-de-cache/spec.md) | Valor fechado de cachê por pessoa (Natal e outras datas especiais) | 2026-12-22 |
| [`400-credito-da-cliente`](../../specs/400-credito-da-cliente/spec.md) | Crédito da cliente: o que ela já pagou fica guardado para outra festa | 2026-12-22 |
| [`399-cobranca-de-material`](../../specs/399-cobranca-de-material/spec.md) | Cobrar da pessoa o material que ela perdeu ou danificou | 2026-12-21 |
| [`397-iss-retido-no-comprovante`](../../specs/397-iss-retido-no-comprovante/spec.md) | ISS retido no comprovante: a venda fecha quando a cliente recolhe o imposto | 2026-12-21 |
| [`396-folgas-na-agenda`](../../specs/396-folgas-na-agenda/spec.md) | Quem está de folga aparece na agenda | 2026-12-21 |
| [`395-busca-geral`](../../specs/395-busca-geral/spec.md) | Busca geral: um campo que encontra evento, cliente, talento, figurino e tela, conforme o papel de cada um | 2026-12-18 |
| [`394-luminaria-abertura-e-videos-recolhidos`](../../specs/394-luminaria-abertura-e-videos-recolhidos/spec.md) | A abertura da luminária toca no iPhone; vídeos prontos recolhem | 2026-12-18 |
| [`393-vaga-fantasma-caixa`](../../specs/393-vaga-fantasma-caixa/spec.md) | Correção 393 — a vaga vazia "FANTI" voltava a cada sincronização da agenda | 2026-12-18 |
| [`392-avisar-grupo`](../../specs/392-avisar-grupo/spec.md) | Avisar grupo: uma imagem do evento para colar no WhatsApp da equipe | 2026-12-18 |
| [`391-horarios-separados`](../../specs/391-horarios-separados/spec.md) | Horários separados na calculadora de orçamento | 2026-12-18 |
| [`390-mesmo-personagem`](../../specs/390-mesmo-personagem/spec.md) | "É o mesmo personagem": a vaga acompanha o nome novo do título | 2026-12-16 |
| [`389-fotos-da-luminaria`](../../specs/389-fotos-da-luminaria/spec.md) | Fotos da festa na luminária: a galeria abre na página, as fotos moram no Drive | 2026-12-14 |
| [`388-datas-das-parcelas`](../../specs/388-datas-das-parcelas/spec.md) | Correção 388 — "Parcelado (datas)" não deixa pôr as datas das parcelas | 2026-12-14 |
| [`387-checkbox-bv-recorrente`](../../specs/387-checkbox-bv-recorrente/spec.md) | Correção 387 — BV e conta recorrente sem caixa de seleção na Planilha de Pagamentos | 2026-12-14 |
| [`385b-teclado-no-celular`](../../specs/385b-teclado-no-celular/spec.md) | O teclado do celular não esconde mais o que se digita ou procura | 2026-12-23 |
| [`385-barra-inferior-celular`](../../specs/385-barra-inferior-celular/spec.md) | No celular, o menu vira uma barra de ícones embaixo | 2026-12-10 |
| [`384-bv-duplicado-acrescimos`](../../specs/384-bv-duplicado-acrescimos/spec.md) | Correção 384 — "BV" aparece duas vezes no tipo do acréscimo das calculadoras | 2026-12-09 |
| [`383-diferenca-cache-pago`](../../specs/383-diferenca-cache-pago/spec.md) | Cachê que sobe depois de pago manda só a diferença para a Planilha | 2026-12-09 |
| [`382-cotacao-e-link-de-cartao`](../../specs/382-cotacao-e-link-de-cartao/spec.md) | Cartão pelo sistema: a cotação sai na hora e o link nasce na venda | 2026-12-08 |
| [`381-busca-por-personagem`](../../specs/381-busca-por-personagem/spec.md) | A busca do catálogo acha o tema pelo personagem | 2026-12-08 |
| [`378-csv-pix-cora`](../../specs/378-csv-pix-cora/spec.md) | Correção 378 — CSV de Pix em lote do Cora na Planilha de Pagamentos | 2026-12-07 |
| [`377-renomear-personagem`](../../specs/377-renomear-personagem/spec.md) | Alterar o nome de um personagem | 2026-12-07 |
| [`376-ponto-justificativa-lembretes`](../../specs/376-ponto-justificativa-lembretes/spec.md) | Ponto: batida fora do horário pede o motivo, e o celular lembra a hora de bater | 2026-12-07 |
| [`375-cliente-nao-informou-horario`](../../specs/375-cliente-nao-informou-horario/spec.md) | "Cliente não informou o horário": cobrar o adicional noturno às claras | 2026-12-06 |
| [`374b-dialogo-rola-no-celular`](../../specs/374b-dialogo-rola-no-celular/spec.md) | Diálogo alto não rolava no celular (Hora extra no dia do evento) | 2026-12-17 |
| [`374-calculadora-hora-extra`](../../specs/374-calculadora-hora-extra/spec.md) | Hora extra no dia do evento: quanto cada pessoa ganha e quanto cobrar do cliente | 2026-12-06 |
| [`372-loja-novas-datas-em-breve`](../../specs/372-loja-novas-datas-em-breve/spec.md) | Loja entre uma edição e outra: "Novas datas em breve" | — |
| [`370-exportar-elenco-cache-whatsapp`](../../specs/370-exportar-elenco-cache-whatsapp/spec.md) | WhatsApp e cachê no "Exportar elenco" | — |
| [`369-frentes-por-ocasiao`](../../specs/369-frentes-por-ocasiao/spec.md) | Frentes por ocasião: infantil, 15 anos, casamento, corporativo, adulta, EducaManto e loja | 2026-12-01 |
| [`368-cache-alterado-no-banco`](../../specs/368-cache-alterado-no-banco/spec.md) | Cachê alterado depois de ir ao banco avisa os Superadmins | 2026-12-01 |
| [`367-menu-e-inicio`](../../specs/367-menu-e-inicio/spec.md) | Menu lateral na ordem do fluxo e Início como caixa de entrada | 2026-11-30 |
| [`366-ficha-figurino-margem-segura`](../../specs/366-ficha-figurino-margem-segura/spec.md) | A ficha de figurino imprime inteira, seja qual for a margem escolhida | — |
| [`365b-fotos-conferidas`](../../specs/365b-fotos-conferidas/spec.md) | Fotos aprovadas na conferência entram pelo "Recuperar fotos" | 2026-12-08 |
| [`365-catalogo-e-licenca-juntos`](../../specs/365-catalogo-e-licenca-juntos/spec.md) | Catálogo e licença na mesma tela, mais rápida; fotos perdidas recuperadas | 2026-11-27 |
| [`364-gravar-conferido-no-catalogo`](../../specs/364-gravar-conferido-no-catalogo/spec.md) | Gravar no catálogo o que a conferência de personagens aprovou | 2026-11-27 |
| [`363b-sabado-eventual`](../../specs/363b-sabado-eventual/spec.md) | Dia da jornada que não é de toda semana (o sábado da Lucimara e do Ruan) | 2026-12-01 |
| [`363-ponto-digital`](../../specs/363-ponto-digital/spec.md) | A equipe bate o ponto pelo celular, e o RH controla jornada, ausência e férias | 2026-11-25 |
| [`362-coral-terceirizado`](../../specs/362-coral-terceirizado/spec.md) | Coral terceirizado na calculadora de orçamentos | 2026-11-24 |
| [`360-conferencia-de-personagens`](../../specs/360-conferencia-de-personagens/spec.md) | Conferência de personagens do catálogo: a leitura das fotos é conferida dentro do sistema, com o progresso salvo | 2026-11-24 |
| [`359-docs-vault-obsidian`](../../specs/359-docs-vault-obsidian/spec.md) | `docs/` como vault do Obsidian, decisões em notas e as proteções do git | 2026-11-23 |
| [`357-diretor-criativo`](../../specs/357-diretor-criativo/spec.md) | Diretor criativo: o pedido de peça sai concreto | 2026-11-19 |
| [`356-cache-nao-se-perde`](../../specs/356-cache-nao-se-perde/spec.md) | O cachê do elenco não some nem muda por fora do card do Casting | — |
| [`355-luminaria-anuncia-papai-noel`](../../specs/355-luminaria-anuncia-papai-noel/spec.md) | A luminária anuncia o Papai Noel até 06/12 | 2026-11-19 |
| [`354-politica-de-privacidade`](../../specs/354-politica-de-privacidade/spec.md) | Política de privacidade do atendimento (`/privacidade`) | 2026-11-17 |
| [`353-gasto-extra-parcelado`](../../specs/353-gasto-extra-parcelado/spec.md) | Gasto extra parcelado: um gasto, várias datas de pagamento | 2026-11-17 |
| [`352-fornecedores-gastos-extras`](../../specs/352-fornecedores-gastos-extras/spec.md) | Fornecedores cadastrados nos gastos extras: digitar três letras preenche nome, PIX e categoria | 2026-11-17 |
| [`351-painel-atribuido`](../../specs/351-painel-atribuido/spec.md) | Painel atribuído: quanto custa a venda que o anúncio trouxe | 2026-11-17 |
| [`350-base-autorizada`](../../specs/350-base-autorizada/spec.md) | A base autorizada: a cliente diz sim (ou para), indica e lembra do aniversário | 2026-11-17 |
| [`349-comercial-mede-e-fecha`](../../specs/349-comercial-mede-e-fecha/spec.md) | O comercial mede e fecha pela conversa | 2026-11-17 |
| [`348-origem-completa`](../../specs/348-origem-completa/spec.md) | Origem completa: de qual anúncio, clique ou conversa veio cada venda | 2026-11-17 |
| [`347-endereco-abre-no-mapa`](../../specs/347-endereco-abre-no-mapa/spec.md) | Tocar no endereço do evento e escolher o app de mapas | 2026-11-17 |
| [`346-figurino-sem-evento-passado`](../../specs/346-figurino-sem-evento-passado/spec.md) | O painel de Figurino da Home não lista evento que já passou | 2026-11-16 |
| [`345c-origem-por-botao`](../../specs/345c-origem-por-botao/spec.md) | Origem do tema por botão, não por lista | 2026-11-24 |
| [`345b-google-na-rotina`](../../specs/345b-google-na-rotina/spec.md) | Google Ads na rotina de segunda e diário das mudanças aprovadas no chat | 2026-11-17 |
| [`345-marketing-integrado`](../../specs/345-marketing-integrado/spec.md) | O sistema comanda o marketing: painel por frente, só tema liberado no anúncio, pedido de criativo e aprovação | 2026-11-16 |
| [`344-loja-visitas-e-privacidade`](../../specs/344-loja-visitas-e-privacidade/spec.md) | A loja conta as visitas e pede licença para mandar novidades | 2026-11-16 |
| [`342b-formulario-com-e-sem-nota`](../../specs/342b-formulario-com-e-sem-nota/spec.md) | Formulário com nota e sem nota | 2026-11-27 |
| [`342-nota-nasce-com-dados`](../../specs/342-nota-nasce-com-dados/spec.md) | O pedido de nota já nasce com os dados que a emissão exige | 2026-11-10 |
| [`341c-horario-indisponivel`](../../specs/341c-horario-indisponivel/spec.md) | Horário indisponível à mão (e continua aparecendo na loja) | 2026-11-19 |
| [`341b-chamadas-a-cada-15-min`](../../specs/341b-chamadas-a-cada-15-min/spec.md) | Um horário de chamada a cada 15 minutos | 2026-11-12 |
| [`341-papai-noel-para-todos`](../../specs/341-papai-noel-para-todos/spec.md) | O Papai Noel liga para qualquer idade, e o vídeo tem data de entrega | 2026-11-10 |
| [`340-caixa-de-avisos`](../../specs/340-caixa-de-avisos/spec.md) | O pagamento da loja não se perde num push: o aviso espera numa caixa fora do deploy | 2026-11-10 |
| [`339-evento-mudou-avisa-casting`](../../specs/339-evento-mudou-avisa-casting/spec.md) | Mudança no evento avisa o Casting, e o teto do cachê acompanha | 2026-11-09 |
| [`338-comissao-vendedor-educamanto`](../../specs/338-comissao-vendedor-educamanto/spec.md) | Comissão do vendedor e lucro real no EducaManto | 2026-11-06 |
| [`337-figurino-sem-foto`](../../specs/337-figurino-sem-foto/spec.md) | Filtro "Sem foto" no Banco de Figurinos | 2026-11-05 |
| [`336b-tag-nfc-so-eventos-futuros`](../../specs/336b-tag-nfc-so-eventos-futuros/spec.md) | O vínculo da tag NFC só lista eventos de hoje em diante | 2026-11-10 |
| [`336-busca-evento-tag-nfc`](../../specs/336-busca-evento-tag-nfc/spec.md) | Buscar o evento por data no vínculo da tag NFC | 2026-11-05 |
| [`335-crm-linha-do-tempo`](../../specs/335-crm-linha-do-tempo/spec.md) | Linha do tempo da ficha e funil das conversas | 2026-11-06 |
| [`334-crm-origem-do-anuncio`](../../specs/334-crm-origem-do-anuncio/spec.md) | De qual anúncio veio cada cliente | 2026-11-04 |
| [`333-crm-orcamento-na-conversa`](../../specs/333-crm-orcamento-na-conversa/spec.md) | Orçamento e formulário pela conversa, com o orçamento ligado à ficha | 2026-11-03 |
| [`332-crm-avisos-no-celular`](../../specs/332-crm-avisos-no-celular/spec.md) | Avisos das Conversas no celular | 2026-11-03 |
| [`331-atrasados-na-planilha`](../../specs/331-atrasados-na-planilha/spec.md) | O que ficou em aberto vem para o mês atual da Planilha de Pagamentos | 2026-11-03 |
| [`330-crm-instagram-direct`](../../specs/330-crm-instagram-direct/spec.md) | Instagram Direct na caixa de Conversas | 2026-11-03 |
| [`328-crm-equipe-na-caixa`](../../specs/328-crm-equipe-na-caixa/spec.md) | Conversas em equipe: responsável, alerta de cliente esperando, notas, respostas rápidas e áudio | 2026-11-03 |
| [`327-cliente-para-coordenador`](../../specs/327-cliente-para-coordenador/spec.md) | O coordenador vê o nome da cliente depois de aceitar | 2026-11-03 |
| [`326-novo-evento-cliente-e-orcamento`](../../specs/326-novo-evento-cliente-e-orcamento/spec.md) | Novo evento: o nome da cliente fica, o telefone tem máscara e o orçamento se associa na tela | 2026-10-30 |
| [`325-crm-whatsapp-fundacao`](../../specs/325-crm-whatsapp-fundacao/spec.md) | Conversas: o WhatsApp da Manto dentro da Plataforma (fundação do CRM próprio) | 2026-10-30 |
| [`324-config-precos-legivel`](../../specs/324-config-precos-legivel/spec.md) | Configuração de Preços legível | 2026-10-30 |
| [`323-nota-pedida-ao-superadmin`](../../specs/323-nota-pedida-ao-superadmin/spec.md) | A nota pedida chega ao Superadmin com tudo o que a emissão precisa | 2026-10-28 |
| [`322-o-que-o-casting-fecha`](../../specs/322-o-que-o-casting-fecha/spec.md) | O casting vê o que está fechando, e o maquiador aparece sozinho | 2026-10-28 |
| [`321-novidades-para-a-equipe`](../../specs/321-novidades-para-a-equipe/spec.md) | Novidades para a equipe: o que mudou vira mensagem por grupo de WhatsApp | 2026-10-28 |
| [`320-voltar-sem-perder-o-lugar`](../../specs/320-voltar-sem-perder-o-lugar/spec.md) | Voltar sem perder o lugar (catálogo, banco de talentos e arquivos no app instalado) | 2026-10-27 |
| [`319-aviso-gasto-extra`](../../specs/319-aviso-gasto-extra/spec.md) | O aviso de gasto extra diz o que é | 2026-10-22 |
| [`318-pix-recebido-por-email`](../../specs/318-pix-recebido-por-email/spec.md) | O PIX que cai no Inter se liga sozinho à venda (e pergunta "É esta?" quando há dúvida) | 2026-10-22 |
| [`317c-vinculo-por-tema`](../../specs/317c-vinculo-por-tema/spec.md) | Contrato não se liga à venda por palavra de ocasião, e o vínculo fraco cede ao telefone | 2026-11-23 |
| [`317b-ligacao-de-contratos`](../../specs/317b-ligacao-de-contratos/spec.md) | O contrato da ClickSign acha a venda por outros sinais | 2026-10-28 |
| [`317-contratos-clicksign`](../../specs/317-contratos-clicksign/spec.md) | O contrato da ClickSign se liga sozinho à venda, a situação fica clara e a comercial cobra em um clique | 2026-10-22 |
| [`316b-guia-de-texto`](../../specs/316b-guia-de-texto/spec.md) | O guia de texto da 316 entra na constituição (Princípio XV) | 2026-10-23 |
| [`316-tom-dos-textos`](../../specs/316-tom-dos-textos/spec.md) | Revisão de português e tom em todas as superfícies | 2026-10-22 |
| [`315-pedido-de-cancelamento`](../../specs/315-pedido-de-cancelamento/spec.md) | O Comercial pede o cancelamento pelo sistema e o Superadmin é avisado e decide | 2026-10-22 |
| [`314-gastos-extras-filtros`](../../specs/314-gastos-extras-filtros/spec.md) | Gastos Extras na tela inteira, com filtros e as pagas recolhidas | 2026-10-21 |
| [`313-desconto-e-pix-na-calculadora`](../../specs/313-desconto-e-pix-na-calculadora/spec.md) | O desconto negociado nasce no orçamento, o PIX vale o maior e o acréscimo entra uma vez | 2026-10-21 |
| [`312-cancelado-fora-das-listas`](../../specs/312-cancelado-fora-das-listas/spec.md) | O cancelado sai de toda lista e só se vê onde se trata do cancelamento | 2026-10-20 |
| [`311-aviso-prazo-pagamento`](../../specs/311-aviso-prazo-pagamento/spec.md) | Aviso do prazo de pagamento (até 3 dias úteis) + a data do aceite no termo | 2026-10-20 |
| [`310b-link-de-pagamento-longo`](../../specs/310b-link-de-pagamento-longo/spec.md) | O link de pagamento da loja não cabe mais em 500 caracteres | 2026-11-11 |
| [`310-pagamento-loja-virtual`](../../specs/310-pagamento-loja-virtual/spec.md) | Pagamento da loja de conversas ligado com segurança (InfinitePay, Natal 2026) | 2026-10-19 |
| [`309b-visita-magica-30-minutos`](../../specs/309b-visita-magica-30-minutos/spec.md) | A Visita Mágica no orçamento diz o que se entrega: até 30 minutos | 2026-10-28 |
| [`309-produtos-de-tabela`](../../specs/309-produtos-de-tabela/spec.md) | Produtos de tabela: a Visita Mágica do Papai Noel vendida pelo preço da tabela de venda, com os cachês das vagas definidos pela tabela de preços | 2026-10-19 |
| [`308-casting-sem-compromisso-interno`](../../specs/308-casting-sem-compromisso-interno/spec.md) | Compromisso interno não vira pendência de casting; dispensar direto da Home | 2026-10-19 |
| [`307-natal-papai-noel-calculadora`](../../specs/307-natal-papai-noel-calculadora/spec.md) | Papai Noel em data especial: a tabela de preços tem os valores de 24 e 25/12 e a calculadora os aplica pela data do evento | 2026-10-15 |
| [`306b-motivo-editavel`](../../specs/306b-motivo-editavel/spec.md) | O motivo do cancelamento editável por Superadmin e Comercial | 2026-10-20 |
| [`306-dinheiro-do-cancelamento`](../../specs/306-dinheiro-do-cancelamento/spec.md) | Cancelar devolvendo o dinheiro: o que a Manto retém entra na DRE, na comissão e no BV na mesma proporção | 2026-10-15 |
| [`305-bv-do-orcamento-no-evento`](../../specs/305-bv-do-orcamento-no-evento/spec.md) | O BV do orçamento chega ao evento no valor certo, com quem recebe e o PIX | 2026-10-14 |
| [`304-loja-natal-papai-noel`](../../specs/304-loja-natal-papai-noel/spec.md) | Loja de conversas com cara de Natal + campanha do Papai Noel | 2026-10-13 |
| [`303-sync-nao-apaga-venda`](../../specs/303-sync-nao-apaga-venda/spec.md) | Evento com venda que some do Google fica no sistema, a equipe vê, e o Superadmin o devolve ao Google | 2026-09-29 |
| [`302-portal-detalhes-do-evento`](../../specs/302-portal-detalhes-do-evento/spec.md) | O artista passa a ver quando o evento termina, quando é o ensaio e de onde sai | 2026-09-22 |
| [`301-orcamentos-visiveis-comercial`](../../specs/301-orcamentos-visiveis-comercial/spec.md) | Todo o comercial volta a ver e abrir o orçamento de qualquer colega | 2026-09-21 |
| [`300-catalogo-rapido`](../../specs/300-catalogo-rapido/spec.md) | Catálogo rápido: a tela abre sem ficar esperando | 2026-09-16 |
| [`299b-cobranca-a-qualquer-momento`](../../specs/299b-cobranca-a-qualquer-momento/spec.md) | A mensagem de cobrança se copia a qualquer momento | 2026-10-21 |
| [`299-sem-valor-cobrancas`](../../specs/299-sem-valor-cobrancas/spec.md) | Sem valor e cobranças: a Home cobra o grupo como uma venda só e mostra o evento que ainda não tem valor | 2026-09-14 |
| [`298b-sinonimos-do-formulario`](../../specs/298b-sinonimos-do-formulario/spec.md) | a idade do aniversariante e a assessoria do WhatsForm não chegavam ao cadastro do evento | 2026-10-14 |
| [`298-formulario-vira-evento`](../../specs/298-formulario-vira-evento/spec.md) | O formulário vira evento: a Home mostra só os formulários que ainda precisam de destino | 2026-09-10 |
| [`297-nfc-moldura-e-menu`](../../specs/297-nfc-moldura-e-menu/spec.md) | A luminária vira portal: vídeo leve com moldura, menu na página da tag e o recado da cliente | 2026-09-09 |
| [`296-revisao-harness`](../../specs/296-revisao-harness/spec.md) | Revisão do harness: Render como presente, esteira em dois níveis, harness versionado | 2026-09-08 |
| [`295-cookie-de-sessao-orfao`](../../specs/295-cookie-de-sessao-orfao/) | (pasta sem `spec.md`) | — |
| [`293-atualizacao-cadastral`](../../specs/293-atualizacao-cadastral/) | (pasta sem `spec.md`) | — |
| [`292-fotos-que-somem`](../../specs/292-fotos-que-somem/) | (pasta sem `spec.md`) | — |
| [`274-reset-senha-pelo-casting`](../../specs/274-reset-senha-pelo-casting/spec.md) | O casting devolve o acesso ao portal para o artista | 2026-09-03 |
| [`273-orcamento-para-evento`](../../specs/273-orcamento-para-evento/spec.md) | Orçamento → evento: o evento passa a saber o que foi vendido | 2026-09-02 |
| [`272-notificacoes-internas`](../../specs/272-notificacoes-internas/spec.md) | notificações internas: o aviso deixa de ser e-mail e passa a morar no ERP | 2026-09-01 |
| [`271-hotfix-corrida-lancamentos`](../../specs/271-hotfix-corrida-lancamentos/) | (pasta sem `spec.md`) | — |
| [`270-miniaturas-catalogo`](../../specs/270-miniaturas-catalogo/spec.md) | miniaturas: parar de baixar 1,3 MB para desenhar 64px | 2026-09-01 |
| [`269c-vedacoes-restantes`](../../specs/269c-vedacoes-restantes/spec.md) | Hotfix 269c — As vedações que faltaram na 269b | 2026-09-03 |
| [`269b-hotfix-link-do-portal`](../../specs/269b-hotfix-link-do-portal/spec.md) | Hotfix 269b — O convite que mandava o artista para o localhost | 2026-09-03 |
| [`267c-hotfix-trava-do-lote`](../../specs/267c-hotfix-trava-do-lote/spec.md) | Hotfix 267c — comissão paga volta a "a pagar" com o valor cheio | 2026-10-14 |
| [`267b-hotfix-data-da-venda`](../../specs/267b-hotfix-data-da-venda/spec.md) | Hotfix 267b — venda sem "Data da venda" some da Planilha de Pagamentos | 2026-09-02 |
| [`267-integridade-comissao`](../../specs/267-integridade-comissao/spec.md) | integridade do vínculo e a comissão que bate | 2026-08-31 |
| [`266-costuras-funil`](../../specs/266-costuras-funil/spec.md) | costuras do funil: o lead aparece e tudo leva a tudo | 2026-08-31 |
| [`263b-hotfix-proxy-vazamento-sockets`](../../specs/263b-hotfix-proxy-vazamento-sockets/spec.md) | Hotfix 263b — O proxy que guardava para sempre o vídeo que ninguém mais assistia | 2026-09-11 |
| [`258-cliente-manual`](../../specs/258-cliente-manual/spec.md) | cadastro manual de cliente na tela de Clientes | 2026-08-21 |
| [`257-hotfix-anexos-persistencia`](../../specs/257-hotfix-anexos-persistencia/spec.md) | Hotfix 257 — anexos do evento não persistiam (comprovante sumia no refresh) | 2026-08-21 |
| [`256b-relatorio-de-marketing`](../../specs/256b-relatorio-de-marketing/spec.md) | O relatório da rotina de marketing não saía (500 no `POST /report`) | 2026-11-17 |
| [`256-auditor-marketing`](../../specs/256-auditor-marketing/spec.md) | Auditor de marketing semanal e mensuração no ERP | 2026-08-20 |
| [`255-tags-nfc`](../../specs/255-tags-nfc/spec.md) | Tags NFC nas peças 3D com página pública por código | 2026-08-20 |
| [`239c-coordenador-pre-escalado-com-orcamento`](../../specs/239c-coordenador-pre-escalado-com-orcamento/spec.md) | Hotfix 239c — o coordenador escolhido na criação some quando o evento vem do orçamento | 2026-10-30 |
| [`239b-hotfix-carrinho-fora-de-sp`](../../specs/239b-hotfix-carrinho-fora-de-sp/spec.md) | Hotfix 239b — o carrinho de transporte some porque "fora de SP" fica desconhecido | 2026-09-02 |
| [`239-backlog-agosto`](../../specs/239-backlog-agosto/spec.md) | Backlog Agosto/2026 (11 itens) | — |
| [`238-teto-autorizado`](../../specs/238-teto-autorizado/spec.md) | Teto autorizado — valor do superadmin vira o limite do papel | 2026-08-14 |
| [`237-solicitar-ficha`](../../specs/237-solicitar-ficha/spec.md) | Solicitar ficha de figurino a partir da busca | 2026-08-14 |
| [`236-cache-por-duracao`](../../specs/236-cache-por-duracao/spec.md) | Cachê sugerido pela duração real do evento | 2026-08-14 |
| [`235-educamanto-responsabilidades`](../../specs/235-educamanto-responsabilidades/spec.md) | EducaManto por responsabilidades — fim dos pacotes por nível | 2026-08-13 |
| [`225-producao-figurinos`](../../specs/225-producao-figurinos/spec.md) | Produção de Figurinos | — |
| [`221-agente-auditor-financeiro`](../../specs/221-agente-auditor-financeiro/spec.md) | Agente auditor financeiro semanal | — |
| [`215b-hotfix-taxa-e-vendedor`](../../specs/215b-hotfix-taxa-e-vendedor/spec.md) | Hotfix 215b — a Comercial muda a taxa e troca o vendedor de qualquer evento na tela nova | 2026-10-14 |
| [`205-loja-interacoes-virtuais`](../../specs/205-loja-interacoes-virtuais/spec.md) | Loja de Interações Virtuais | 2026-07-30 |
| [`190b-data-da-venda-um-dia-antes`](../../specs/190b-data-da-venda-um-dia-antes/spec.md) | "Data da venda" um dia antes no detalhe do evento | 2026-11-17 |
| [`187-comissoes-modulo-completo`](../../specs/187-comissoes-modulo-completo/spec.md) | Reestruturação do Módulo de Comissões | 2026-07-24 |
| [`186-gerenciador-catalogo-ux`](../../specs/186-gerenciador-catalogo-ux/spec.md) | Gerenciador de Catálogo — UX e Fluxo Ficha↔Catálogo↔Venda | 2026-07-24 |
| [`185b-tags-por-virgula`](../../specs/185b-tags-por-virgula/spec.md) | As tags do catálogo se separam pela vírgula | 2026-10-21 |
| [`185-catalogo-vitrine-completo`](../../specs/185-catalogo-vitrine-completo/spec.md) | Catálogo Vitrine Completo — Temas, Personagens e Vídeo | 2026-07-24 |
| [`184-eventos-formulario-completo`](../../specs/184-eventos-formulario-completo/spec.md) | Reconstrução do Formulário de Cadastro/Edição de Eventos | 2026-07-24 |
| [`183-figurinos-modulo-completo`](../../specs/183-figurinos-modulo-completo/spec.md) | Reestruturação do Banco de Figurinos | 2026-07-24 |
| [`182-revisao-midia-vimeo`](../../specs/182-revisao-midia-vimeo/spec.md) | Revisão de Mídia estilo Vimeo | 2026-07-24 |
| [`181-avaliacoes-fidelidade-rbac`](../../specs/181-avaliacoes-fidelidade-rbac/spec.md) | Resumo das Avaliações — fidelidade visual e RBAC de anonimato | 2026-07-24 |
| [`180-talentos-modulo-completo`](../../specs/180-talentos-modulo-completo/spec.md) | Reestruturação do Módulo de Talentos (Listagem, Filtros e Perfil) | 2026-07-23 |
| [`179-gastos-extras-rbac-edicao`](../../specs/179-gastos-extras-rbac-edicao/spec.md) | RBAC, edição e "Aprovado com edições" em Gastos Extras | 2026-07-23 |
| [`178-agenda-multiplas-visualizacoes`](../../specs/178-agenda-multiplas-visualizacoes/spec.md) | Agenda com múltiplas visualizações (Mês, Dia, Lista) | 2026-07-23 |
| [`177-migracao-ferramentas-react`](../../specs/177-migracao-ferramentas-react/spec.md) | Migração das últimas ferramentas Jinja para React | 2026-07-23 |
| [`176-portal-artista-react`](../../specs/176-portal-artista-react/spec.md) | Portal do Artista — App React (fatia 1) | 2026-07-23 |
| [`175-educamanto-pacotes-react`](../../specs/175-educamanto-pacotes-react/spec.md) | EducaManto — Pacotes e Conteúdos em React | 2026-07-23 |
| [`174-redesenho-fidelidade-visual`](../../specs/174-redesenho-fidelidade-visual/spec.md) | Redesenho e Fidelidade Visual das Telas Principais (FASE B — UI/UX Parity com Jinja) | 2026-07-23 |
| [`173-design-system-shell`](../../specs/173-design-system-shell/spec.md) | Design System Global e Shell de Aplicação (FASE A — UI/UX Parity com Jinja) | 2026-07-23 |
| [`172-criar-evento-orcamento-elenco`](../../specs/172-criar-evento-orcamento-elenco/spec.md) | Corrigir elenco incompleto ao criar evento a partir de orçamento | 2026-07-23 |
| [`171-educamanto-transporte-react`](../../specs/171-educamanto-transporte-react/spec.md) | Transporte explícito por dias no EducaManto + calculadora em React | 2026-07-23 |
| [`170-revisao-midia-react`](../../specs/170-revisao-midia-react/spec.md) | Revisão de Mídia em React | 2026-07-22 |
| [`169-admin-catalogo-react`](../../specs/169-admin-catalogo-react/spec.md) | Gestão de Catálogo (CRUD de produtos) em React | 2026-07-22 |
| [`168-admin-config-react`](../../specs/168-admin-config-react/spec.md) | Configurações, Logs, Sync, Desempenho e Ferramentas de Migração (Admin) em React | 2026-07-22 |
| [`167-admin-usuarios-react`](../../specs/167-admin-usuarios-react/spec.md) | Gestão de Usuários (Admin) em React | 2026-07-22 |
| [`166-rh-tools-bp-react`](../../specs/166-rh-tools-bp-react/spec.md) | RH em React + destino do blueprint órfão `tools_bp` | 2026-07-22 |
| [`165-clientes-crm-react`](../../specs/165-clientes-crm-react/spec.md) | Clientes (CRM) em React | 2026-07-22 |
| [`164-feedback-publico-react`](../../specs/164-feedback-publico-react/spec.md) | Feedback Público por Token em React | 2026-07-22 |
| [`163-formularios-dinamicos-react`](../../specs/163-formularios-dinamicos-react/spec.md) | Formulários Dinâmicos Públicos em React | 2026-07-22 |
| [`162-cadastro-publico-react`](../../specs/162-cadastro-publico-react/spec.md) | Cadastro Público de Talentos em React | 2026-07-22 |
| [`161-catalogo-publico-leitura`](../../specs/161-catalogo-publico-leitura/spec.md) | Catálogo Público em React (Leitura) | 2026-07-22 |
| [`160-escrita-pagamentos-financeiro`](../../specs/160-escrita-pagamentos-financeiro/spec.md) | Escrita da Planilha de Pagamentos (React) | 2026-07-22 |
| [`159-financeiro-pagamentos-leitura`](../../specs/159-financeiro-pagamentos-leitura/spec.md) | Planilha de Pagamentos em React (Leitura) | 2026-07-22 |
| [`158-comissoes-leitura`](../../specs/158-comissoes-leitura/spec.md) | Comissões em React (Leitura) | 2026-07-22 |
| [`157-financeiro-dashboard-dre-leitura`](../../specs/157-financeiro-dashboard-dre-leitura/spec.md) | Dashboard Financeiro (DRE) em React (Leitura) | 2026-07-22 |
| [`156-vendas-pipeline-leitura`](../../specs/156-vendas-pipeline-leitura/spec.md) | Pipeline de Vendas em React (Leitura) | 2026-07-22 |
| [`155-upload-fotos-documentos`](../../specs/155-upload-fotos-documentos/spec.md) | Upload de Fotos e Documentos (Talento + Figurino) | 2026-07-22 |
| [`154-talentos-figurino-leitura`](../../specs/154-talentos-figurino-leitura/spec.md) | Leitura e Gestão de Talentos e Figurino | 2026-07-21 |
| [`153-upload-anexos-evento`](../../specs/153-upload-anexos-evento/spec.md) | Upload e Gestão de Anexos do Evento | 2026-07-21 |
| [`152-criar-evento-react`](../../specs/152-criar-evento-react/spec.md) | criar evento em React (152) | 2026-07-21 |
| [`151-agenda-excluir-sincronizar-evento`](../../specs/151-agenda-excluir-sincronizar-evento/spec.md) | excluir e sincronizar evento em React (151) | 2026-07-21 |
| [`150-agenda-observacoes-evento`](../../specs/150-agenda-observacoes-evento/spec.md) | observações do evento em React (150) | 2026-07-21 |
| [`149-agenda-confirmar-logistica`](../../specs/149-agenda-confirmar-logistica/spec.md) | confirmar evento / logística (149) | 2026-07-21 |
| [`148-agenda-casting-convite-dispensar`](../../specs/148-agenda-casting-convite-dispensar/spec.md) | convite / dispensar / restaurar / figurino (148) | 2026-07-21 |
| [`147-agenda-cargo-add-remove`](../../specs/147-agenda-cargo-add-remove/spec.md) | Agenda/Eventos — adicionar/remover cargo em React | 2026-07-21 |
| [`146-agenda-escrita-casting`](../../specs/146-agenda-escrita-casting/spec.md) | Agenda/Eventos — escrita de casting em React | 2026-07-20 |
| [`145-migracao-agenda-eventos`](../../specs/145-migracao-agenda-eventos/spec.md) | Migração da Agenda/Eventos para React (leitura primeiro) | 2026-07-20 |
| [`144-migracao-react-spa`](../../specs/144-migracao-react-spa/spec.md) | Migração para arquitetura desacoplada (React SPA + Flask API) | 2026-07-20 |
| [`143-animacao-galeria-produto`](../../specs/143-animacao-galeria-produto/spec.md) | Animação suave na galeria de fotos do produto | 2026-07-20 |
| [`142-galeria-produto-catalogo`](../../specs/142-galeria-produto-catalogo/spec.md) | Galeria de fotos do produto e reordenação na gestão | 2026-07-20 |
| [`141-melhorias-form-produto-catalogo`](../../specs/141-melhorias-form-produto-catalogo/spec.md) | Melhorias na criação de produtos do catálogo | 2026-07-20 |
| [`140-catalogo-descoberta-lista-desejos`](../../specs/140-catalogo-descoberta-lista-desejos/spec.md) | Catálogo — tags/categorias criáveis, navegação por categoria, produtos relacionados e lista de desejos | 2026-07-20 |
| [`139-gestao-catalogo-admin`](../../specs/139-gestao-catalogo-admin/spec.md) | Gestão de produtos do catálogo (criar e editar) | 2026-07-20 |
| [`138-salvar-cache-talento-evento`](../../specs/138-salvar-cache-talento-evento/spec.md) | Salvar talento e cachê do casting de forma confiável | 2026-07-20 |
| [`137-kpi-eventos-agrupados`](../../specs/137-kpi-eventos-agrupados/spec.md) | KPIs financeiros de evento agrupado | 2026-07-20 |
| [`136-reembolsos-evento`](../../specs/136-reembolsos-evento/spec.md) | Reembolsos de Despesas do Evento | 2026-07-17 |
| [`133-catalogo-publico`](../../specs/133-catalogo-publico/spec.md) | Catálogo Público de Personagens (Import do WordPress) | 2026-07-16 |
| [`132-nome-obrigatorio-mensagem-feedback`](../../specs/132-nome-obrigatorio-mensagem-feedback/spec.md) | Nome Obrigatório na Avaliação + Mensagem Pronta ao Copiar o Link | 2026-07-14 |
| [`131-avaliacoes-clientes-pagina`](../../specs/131-avaliacoes-clientes-pagina/spec.md) | Página de Clientes Organizada + Botão de Feedback Trava Após Envio | 2026-07-14 |
| [`130-feedback-cliente-evento`](../../specs/130-feedback-cliente-evento/spec.md) | Feedback do Cliente por Evento | 2026-07-14 |
| [`129-menu-ferramentas-evento`](../../specs/129-menu-ferramentas-evento/spec.md) | Menu de Ferramentas na Página do Evento | 2026-07-14 |
| [`128-gasto-ja-pago`](../../specs/128-gasto-ja-pago/spec.md) | Gasto Extra Já Nasce Pago | 2026-07-14 |
| [`127-bloquear-indexacao-buscadores`](../../specs/127-bloquear-indexacao-buscadores/spec.md) | Bloquear Indexação em Buscadores | 2026-07-14 |
| [`126-vinculo-automatico-formulario`](../../specs/126-vinculo-automatico-formulario/spec.md) | Vínculo Automático de Formulário a Evento da Agenda | 2026-07-13 |
| [`125-reorganizar-gastos-extras`](../../specs/125-reorganizar-gastos-extras/spec.md) | Reorganizar e Filtrar a Tela de Gastos Extras | 2026-07-13 |
| [`124-feedback-botoes-acao`](../../specs/124-feedback-botoes-acao/spec.md) | Feedback Visual em Todo Botão de Ação | 2026-07-13 |
| [`123-editor-formularios`](../../specs/123-editor-formularios/spec.md) | Editor de Formulários | 2026-07-09 |
| [`122-corrigir-exclusao-ensaio`](../../specs/122-corrigir-exclusao-ensaio/spec.md) | Corrigir Erro 500 ao Excluir Ensaio | 2026-07-09 |
| [`121-pagamento-programado`](../../specs/121-pagamento-programado/spec.md) | Pagamento Programado (Gastos Recorrentes) | 2026-07-09 |
| [`120-data-adiantamento-salario`](../../specs/120-data-adiantamento-salario/spec.md) | Data Customizável no Adiantamento de Salário | 2026-07-08 |
| [`119-cliente-dados-completos`](../../specs/119-cliente-dados-completos/spec.md) | Cadastro de Cliente Mais Completo | 2026-07-08 |
| [`118-formularios-pre-contrato`](../../specs/118-formularios-pre-contrato/spec.md) | Formulários de Pré-Contrato (substituto do WhatsForm) | 2026-07-08 |
| [`117-editar-evento-google`](../../specs/117-editar-evento-google/spec.md) | Botão "Editar no Google Agenda" | 2026-07-07 |
| [`116-confirmar-evento`](../../specs/116-confirmar-evento/spec.md) | Marcar Evento como Confirmado | 2026-07-07 |
| [`115-atualizar-ja-trabalhou`](../../specs/115-atualizar-ja-trabalhou/spec.md) | Atualizar "Já Trabalhou com a Manto" Automaticamente | 2026-07-07 |
| [`114-cliente-criar-evento`](../../specs/114-cliente-criar-evento/spec.md) | Cliente na Criação de Evento + Busca sem Acentos | 2026-07-06 |
| [`113-semanal-dia-da-semana`](../../specs/113-semanal-dia-da-semana/spec.md) | Conta Semanal — Dia da Semana Explícito | 2026-07-06 |
| [`112-frequencia-vigencia-recorrentes`](../../specs/112-frequencia-vigencia-recorrentes/spec.md) | Frequência e Vigência dos Gastos Recorrentes | 2026-07-06 |
| [`111-referencia-faixa-ou-exato`](../../specs/111-referencia-faixa-ou-exato/spec.md) | Conta Variável — Referência por Faixa ou Valor Exato | 2026-07-06 |
| [`110-gastos-recorrentes`](../../specs/110-gastos-recorrentes/spec.md) | Gastos Recorrentes | 2026-07-06 |
| [`109-comissao-educamanto`](../../specs/109-comissao-educamanto/spec.md) | Comissão EducaManto + Padronização dos Orçamentos | 2026-07-06 |
| [`108-dispensar-tarefa-casting`](../../specs/108-dispensar-tarefa-casting/spec.md) | Dispensar Tarefa de Casting Pendente | 2026-07-03 |
| [`107-constituicao-auditoria-sistema`](../../specs/107-constituicao-auditoria-sistema/spec.md) | Constituição Robusta + Auditoria Geral do Sistema | 2026-07-03 |
| [`106-portal-mobile-cadastro-feedback`](../../specs/106-portal-mobile-cadastro-feedback/spec.md) | Checkup Mobile do Portal + Feedback de Validação no Cadastro | 2026-07-02 |
| [`105-revisao-upload-convite`](../../specs/105-revisao-upload-convite/spec.md) | Revisão — Progresso de Upload, Convite aos Revisores e Fix do Popup | 2026-07-02 |
| [`104-revisao-video-mobile`](../../specs/104-revisao-video-mobile/spec.md) | Revisão de Vídeo Profissional Mobile-First | 2026-07-02 |
| [`103-fix-acrescimo-orcamento-final`](../../specs/103-fix-acrescimo-orcamento-final/spec.md) | Corrigir acréscimos ausentes no orçamento final gerado | 2026-07-01 |
| [`102-portal-convite-ensaio-detalhes`](../../specs/102-portal-convite-ensaio-detalhes/spec.md) | Convite do portal — detalhes de evento e ensaio bem organizados | 2026-07-01 |
| [`101-task-cliente-faltante`](../../specs/101-task-cliente-faltante/spec.md) | Task para o comercial completar clientes de eventos sem cliente | 2026-07-01 |
| [`100-multi-cliente-acrescimos-config`](../../specs/100-multi-cliente-acrescimos-config/spec.md) | Tipos de acréscimo configuráveis, redesign do editor e múltiplos clientes por evento | 2026-07-01 |
| [`099-orcamento-acrescimos-bv`](../../specs/099-orcamento-acrescimos-bv/spec.md) | Acréscimos tipados no orçamento, com tipo BV (repasse) e pagamento por PIX | 2026-07-01 |
| [`098-orcamento-duracao-3h`](../../specs/098-orcamento-duracao-3h/spec.md) | Duração de 3 horas na calculadora de orçamentos | 2026-07-01 |
| [`095-evento-cortesia-pessoa-especifica`](../../specs/095-evento-cortesia-pessoa-especifica/spec.md) | Evento cortesia/permuta e solicitação de pessoa específica na criação | 2026-06-30 |
| [`094-clientes-crm-eventos`](../../specs/094-clientes-crm-eventos/spec.md) | Clientes (CRM) — base importada do Kommo, associação a eventos e ecossistema de marketing | 2026-06-29 |
| [`093-local-ensaio-maquiagem`](../../specs/093-local-ensaio-maquiagem/spec.md) | Local do ensaio e da maquiagem no portal e na mensagem copiada | 2026-06-29 |
| [`092-cadastro-estrangeiro-telefone-pais`](../../specs/092-cadastro-estrangeiro-telefone-pais/spec.md) | Talento estrangeiro (sem CPF) + telefone com país (092) | 2026-06-29 |
| [`091-portal-botao-termo-consentimento`](../../specs/091-portal-botao-termo-consentimento/spec.md) | Botão para rever o termo de consentimento no portal | 2026-06-26 |
| [`090-revisao-arquivos-temporarios`](../../specs/090-revisao-arquivos-temporarios/spec.md) | Arquivos temporários na Revisão (expiração, versão e finalizar) | 2026-06-26 |
| [`089-lista-adiantamentos-salario`](../../specs/089-lista-adiantamentos-salario/spec.md) | Lista de adiantamentos de salário (histórico preservado) | 2026-06-26 |
| [`088-revisao-midia-marketing`](../../specs/088-revisao-midia-marketing/spec.md) | Espaço de Revisão de Mídia (estilo Vimeo Review) | 2026-06-25 |
| [`087-migrar-drive-volume`](../../specs/087-migrar-drive-volume/spec.md) | Arquivos no volume do Railway + migração do Google Drive | 2026-06-24 |
| [`086-cadastro-publico-talento`](../../specs/086-cadastro-publico-talento/spec.md) | Formulário público de cadastro de talento (substituir Google Forms) | 2026-06-24 |
| [`085-fix-avaliacao-nao-aparece`](../../specs/085-fix-avaliacao-nao-aparece/spec.md) | Talento adicionado não consegue avaliar o evento | 2026-06-24 |
| [`084-criar-usuario-senha-comissao`](../../specs/084-criar-usuario-senha-comissao/spec.md) | Senha de primeiro uso automática + salário só comissão | 2026-06-24 |
| [`083-evento-botoes-mensagens`](../../specs/083-evento-botoes-mensagens/spec.md) | Botões de mensagem na página do evento (confirmação + cobrança) | 2026-06-24 |
| [`082-educamanto-pdf-sem-geral`](../../specs/082-educamanto-pdf-sem-geral/spec.md) | Remover "Geral" da seção "O que está incluso" no PDF | 2026-06-23 |
| [`081-educamanto-switch-pacote`](../../specs/081-educamanto-switch-pacote/spec.md) | Trocar de plano sem perder a configuração (valor da tela = PDF) | 2026-06-23 |
| [`080-educamanto-vendedor-pdf`](../../specs/080-educamanto-vendedor-pdf/spec.md) | EducaManto — cap do acréscimo, transporte fixo, ocultar config, descrições no PDF | 2026-06-23 |
| [`079-educamanto-calc-fixes`](../../specs/079-educamanto-calc-fixes/spec.md) | Correções da calculadora EducaManto (tempo real, pessoas, com NF) | 2026-06-23 |
| [`078-revendedor-educamanto`](../../specs/078-revendedor-educamanto/spec.md) | Revendedor EducaManto + acréscimo do vendedor + taxa interna | 2026-06-23 |
| [`077-educamanto-orcamento-pdf`](../../specs/077-educamanto-orcamento-pdf/spec.md) | Gerar orçamento PDF no EducaManto + histórico | 2026-06-23 |
| [`076-educamanto-transporte`](../../specs/076-educamanto-transporte/spec.md) | Cálculo de transporte no EducaManto (igual ao orçamento) | 2026-06-23 |
| [`075-avaliacoes-filtro-data`](../../specs/075-avaliacoes-filtro-data/spec.md) | Alternar filtro de avaliações entre data do evento e data da avaliação | 2026-06-23 |
| [`074-security-hardening`](../../specs/074-security-hardening/spec.md) | Review de segurança e hardening do site | 2026-06-22 |
| [`073-padronizar-emojis-secoes`](../../specs/073-padronizar-emojis-secoes/spec.md) | Padronizar emojis das seções da home | 2026-06-22 |
| [`072-fix-parcela-soma-parse`](../../specs/072-fix-parcela-soma-parse/spec.md) | Corrigir soma das parcelas (Parcelado por datas) | 2026-06-22 |
| [`071-evento-cruza-meia-noite`](../../specs/071-evento-cruza-meia-noite/spec.md) | Evento que cruza a meia-noite (termina no dia seguinte) | 2026-06-22 |
| [`070-export-elenco-tamanhos`](../../specs/070-export-elenco-tamanhos/spec.md) | Tamanhos (Top/Bottom/Calçado/Altura) no Exportar Elenco | 2026-06-22 |
| [`069-notas-fiscais`](../../specs/069-notas-fiscais/spec.md) | Notas fiscais — task de emissão + custo no balanço + múltiplas notas | 2026-06-22 |
| [`068-corrigir-adiantamento-salario`](../../specs/068-corrigir-adiantamento-salario/spec.md) | Corrigir persistência do adiantamento de salário + máscara BR | 2026-06-20 |
| [`067-adiantamento-salario`](../../specs/067-adiantamento-salario/spec.md) | Adiantamento de salário com comprovante (descontado do valor a pagar) | 2026-06-20 |
| [`066-cpf-editavel-admin`](../../specs/066-cpf-editavel-admin/spec.md) | CPF do talento editável no site (apenas admin) | 2026-06-20 |
| [`065-comercial-datas-futuras`](../../specs/065-comercial-datas-futuras/spec.md) | NF futura e parcelas com datas no comercial + recebimentos no painel | 2026-06-19 |
| [`064-selecao-multipla-pagamentos`](../../specs/064-selecao-multipla-pagamentos/spec.md) | Seleção múltipla estilo planilha nos pagamentos | 2026-06-19 |
| [`063-vincular-ensaio-pai`](../../specs/063-vincular-ensaio-pai/spec.md) | Vincular um ensaio existente a um evento pai | 2026-06-19 |
| [`062-ensaios-multiplos-pagina`](../../specs/062-ensaios-multiplos-pagina/spec.md) | Múltiplos ensaios por evento + página de ensaio simplificada | 2026-06-19 |
| [`061-personagens-agenda-no-dia`](../../specs/061-personagens-agenda-no-dia/spec.md) | Personagens já na agenda no dia (calculadora de orçamento) | 2026-06-18 |
| [`060-ensaios-orfaos-data-inicio`](../../specs/060-ensaios-orfaos-data-inicio/spec.md) | Ensaios órfãos contam só a partir da data de início do sistema | 2026-06-18 |
| [`059-mascara-valores-brl`](../../specs/059-mascara-valores-brl/spec.md) | Máscara padrão para todos os campos de valor em reais | 2026-06-18 |
| [`058-figurinos-visiveis-todos`](../../specs/058-figurinos-visiveis-todos/spec.md) | Figurinos visíveis a todos (edição restrita) | 2026-06-17 |
| [`057-cancelar-ensaio-orfao`](../../specs/057-cancelar-ensaio-orfao/spec.md) | Cancelar ensaio órfão (sem evento na agenda) | 2026-06-17 |
| [`056-avaliacoes-anonimas`](../../specs/056-avaliacoes-anonimas/spec.md) | Avaliações anônimas + função no evento | 2026-06-17 |
| [`055-nome-do-agrupamento`](../../specs/055-nome-do-agrupamento/spec.md) | Nome do agrupamento de eventos | 2026-06-17 |
| [`054-agrupar-selecao-eventos`](../../specs/054-agrupar-selecao-eventos/spec.md) | Seleção de eventos no agrupamento (busca + multi-seleção) | 2026-06-16 |
| [`053-agrupar-eventos`](../../specs/053-agrupar-eventos/spec.md) | Agrupamento de Eventos por Contrato | 2026-06-16 |
| [`052-painel-financeiro-mensal`](../../specs/052-painel-financeiro-mensal/spec.md) | Painel Financeiro Mês a Mês (Competência + Projeção) | 2026-06-15 |
| [`051-task-venda-pendente`](../../specs/051-task-venda-pendente/spec.md) | Alertas de eventos sem valor de venda | 2026-06-15 |
| [`050-erro-acesso-negado`](../../specs/050-erro-acesso-negado/spec.md) | Página de Acesso Negado (403) | 2026-06-15 |
| [`048-educamanto-ensemble`](../../specs/048-educamanto-ensemble/spec.md) | EducaManto — ensemble, catering por pessoa, dropdown e acesso ensaio | 2026-06-15 |
| [`047-presenca-ensaio`](../../specs/047-presenca-ensaio/spec.md) | Presença do técnico de som é tarefa do ensaio (não do casting) | 2026-06-15 |
| [`046-cobrancas-passado`](../../specs/046-cobrancas-passado/spec.md) | Cobranças comerciais incluindo o passado (data de início configurável) | 2026-06-15 |
| [`045-busca-pagamentos`](../../specs/045-busca-pagamentos/spec.md) | Busca na Planilha de Pagamentos | 2026-06-12 |
| [`044-pagamentos-selecao`](../../specs/044-pagamentos-selecao/spec.md) | Seleção em massa correta na Planilha de Pagamentos | 2026-06-12 |
| [`043-comissoes-comercial`](../../specs/043-comissoes-comercial/spec.md) | Comissões visíveis para o time comercial (somente leitura) | 2026-06-12 |
| [`042-usuarios-sem-acesso`](../../specs/042-usuarios-sem-acesso/spec.md) | Usuários sem acesso (só pagamento) + limpeza da tela de Usuários | 2026-06-12 |
| [`040-vendas-pagamentos`](../../specs/040-vendas-pagamentos/spec.md) | Controle de vendas, descontos e pagamentos recebidos | 2026-06-12 |
| [`039-avaliar-so-apos-fim`](../../specs/039-avaliar-so-apos-fim/spec.md) | Avaliar evento só depois que ele ACABOU | 2026-06-12 |
| [`038-avaliacoes-melhorias`](../../specs/038-avaliacoes-melhorias/spec.md) | Avaliações robustas (filtros, navegação e insights) | 2026-06-12 |
| [`036-talento-notas-warning`](../../specs/036-talento-notas-warning/spec.md) | Anotações e warning do talento | 2026-06-09 |
| [`035-resumo-avaliacoes`](../../specs/035-resumo-avaliacoes/spec.md) | Página de resumo das avaliações | 2026-06-09 |
| [`034-pagamentos-futuro-horario`](../../specs/034-pagamentos-futuro-horario/spec.md) | "Futuro" pelo horário de término do evento (Pagamentos) | 2026-06-09 |
| [`033-pagamentos-filtro-realtime`](../../specs/033-pagamentos-filtro-realtime/spec.md) | Filtro por card + troca de situação em tempo real (Pagamentos) | 2026-06-09 |
| [`032-valor-antes-desconto`](../../specs/032-valor-antes-desconto/spec.md) | "Valor antes do desconto" no evento | 2026-06-09 |
| [`031-feedback-campos-evento`](../../specs/031-feedback-campos-evento/spec.md) | Feedback de validação completo em "Criar evento" | 2026-06-08 |
| [`029-cron-sync-confiavel`](../../specs/029-cron-sync-confiavel/spec.md) | Sincronização automática da agenda confiável | 2026-06-08 |
| [`028-criar-evento-robusto`](../../specs/028-criar-evento-robusto/spec.md) | Envio de "Criar evento" robusto a falhas | 2026-06-08 |
| [`027-formato-valor-brasileiro`](../../specs/027-formato-valor-brasileiro/spec.md) | Padronizar valores monetários no padrão brasileiro | 2026-06-04 |
| [`026-comissao-consistente`](../../specs/026-comissao-consistente/spec.md) | Comissão consistente entre as telas | 2026-06-04 |
| [`025-fix-salario-pagamentos`](../../specs/025-fix-salario-pagamentos/spec.md) | Corrigir salário desatualizado nos Pagamentos | 2026-06-04 |
| [`024-comissoes-pagamentos`](../../specs/024-comissoes-pagamentos/spec.md) | Resumo de comissões nos Pagamentos (dia 5) | 2026-06-04 |
| [`023-comissao-2-5`](../../specs/023-comissao-2-5/spec.md) | Comissão padrão 2,5% + vendedor visível + taxa travada | 2026-06-04 |
| [`022-unir-usuarios-funcionarios`](../../specs/022-unir-usuarios-funcionarios/spec.md) | Unir Usuários + Funcionários numa só seção | 2026-06-04 |
| [`021-remover-crm`](../../specs/021-remover-crm/spec.md) | Remover o módulo de CRM | 2026-06-04 |
| [`020-orcamento-congelado`](../../specs/020-orcamento-congelado/spec.md) | Orçamento congelado (registro imutável) | 2026-06-04 |
| [`019-orcamento-dropdown-revisao`](../../specs/019-orcamento-dropdown-revisao/spec.md) | Orçamento — dropdown ao adicionar + consistência + revisão | 2026-06-04 |
| [`018-feedback-followups`](../../specs/018-feedback-followups/spec.md) | Feedback de senha (shake) + não limpar form ao falhar criação | 2026-06-04 |
| [`017-feedback-criar-evento`](../../specs/017-feedback-criar-evento/spec.md) | Feedback ao criar evento (sem duplicar, sem limpar) | 2026-06-04 |
| [`016-senha-requisitos-x`](../../specs/016-senha-requisitos-x/spec.md) | Marcar requisitos de senha não cumpridos com "✗" | 2026-06-04 |
| [`015-gasto-vinculado-evento`](../../specs/015-gasto-vinculado-evento/spec.md) | Vincular gasto extra a um evento | 2026-06-01 |
| [`014-gastos-nota-fiscal`](../../specs/014-gastos-nota-fiscal/spec.md) | Nota Fiscal obrigatória no gasto extra | 2026-06-01 |
| [`013-gastos-todos-usuarios`](../../specs/013-gastos-todos-usuarios/spec.md) | Gastos extras abertos a todos, balanço só para admin | 2026-06-01 |
| [`012-orcamento-personalizado`](../../specs/012-orcamento-personalizado/spec.md) | Orçamento personalizado (valor final ou multiplicador) | 2026-06-01 |
| [`011-historico-edicao-review`](../../specs/011-historico-edicao-review/spec.md) | Indicar edição e ver histórico de uma avaliação | 2026-05-30 |
| [`010-editar-avaliacao`](../../specs/010-editar-avaliacao/spec.md) | Editar avaliação de eventos (até 30 dias) | 2026-05-30 |
| [`009-badge-avaliado`](../../specs/009-badge-avaliado/spec.md) | Badge "✓ Avaliado" no histórico | 2026-05-30 |
| [`008-historico-review`](../../specs/008-historico-review/spec.md) | Avaliar qualquer evento elegível pelo histórico | 2026-05-30 |
| [`007-logistica-saida`](../../specs/007-logistica-saida/spec.md) | Local de saída configurável + logística no convite | 2026-05-30 |
| [`006-avaliacao-pos-evento`](../../specs/006-avaliacao-pos-evento/spec.md) | Avaliação só após o evento + feedback do show no geral | 2026-05-30 |
| [`005-gastos-pagamento`](../../specs/005-gastos-pagamento/spec.md) | Gastos — acesso restrito + entrada na lista de pagamentos | 2026-05-30 |
| [`004-gastos-especiais`](../../specs/004-gastos-especiais/spec.md) | Página de Gastos Especiais | 2026-05-29 |
| [`003-orcamento-seleciona-horarios`](../../specs/003-orcamento-seleciona-horarios/spec.md) | Selecionar quais durações entram no orçamento | 2026-05-29 |
| [`002-unifica-log-sync`](../../specs/002-unifica-log-sync/spec.md) | Unificar "Log Agenda" e "Sync Agenda" | 2026-05-29 |
| [`001-calendario-sem-travar`](../../specs/001-calendario-sem-travar/spec.md) | Calendário não trava mais ao abrir | 2026-05-29 |
