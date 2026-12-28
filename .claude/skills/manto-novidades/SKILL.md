---
name: manto-novidades
description: >
  Contar à equipe o que mudou no sistema depois de um deploy. Lista o que entrou na `main` desde
  o último aviso (`scripts/novidades.py`), escreve uma mensagem de WhatsApp por grupo (vendas,
  casting, ensaios, figurinos, redes sociais), mais o resumo completo da Maria Gabriella
  (Superadmin) e o hiper-resumo bem-humorado do grupo geral "Manto Produções", no tom da casa e
  grava em
  `docs/novidades/AAAA-MM-DD.md` e, com o texto aprovado pelo dono, envia pelo WhatsApp Web no
  Claude in Chrome, um grupo por vez. Use quando o dono disser "avisa a equipe",
  "novidades", "manda para os grupos", "/manto-novidades", e depois de todo deploy (o gancho
  `pre-push` lembra quantas mudanças estão sem aviso). Regra de texto: constituição, Princípio XV
  ("mensagem de WhatsApp que a equipe copia").
---

# manto-novidades — contar à equipe o que mudou

## Por que existe

Push na `main` é deploy, e a equipe só descobre a mudança quando tropeça nela. Este fluxo fecha o
ciclo: toda mudança publicada vira uma frase no grupo certo, no dia do deploy ou na rodada
seguinte. O marco "até onde a equipe já foi avisada" é `docs/novidades/ULTIMO_AVISO`; o gancho
`scripts/hooks/pre-push` (instalado em `.git/hooks/pre-push`) imprime, a cada push da `main`,
quantas mudanças ainda não foram contadas.

## Passo a passo

1. **Listar.** `PYTHONUTF8=1 python scripts/novidades.py` (na raiz; em worktree, no checkout
   principal). Cada linha é um merge `merge: NNN — …` ou commit solto na `main` desde o marco,
   com a data em que entrou em produção (lida do `docs/03`) e **quem usa, por evidência**: os papéis
   da seção RBAC da spec e os dos portões que o código ganhou. Só sem evidência ele dá palpite.
   `⚠` = a entrada do `docs/03` fala em interruptor ou "desligada": **não anuncie** o que o dono
   ainda precisa ligar ou configurar; deixe em "Guardado para a próxima rodada".
2. **Rascunho.** `--rascunho` grava `docs/novidades/<hoje>.md` com o esqueleto por grupo e o
   material de cada mudança (spec, "O pedido"). Se o arquivo do dia já existe, continue nele.
3. **Ler o que mudou.** Para cada mudança, leia **só a entrada dela** no `docs/03` (índice →
   `Read` com `offset`/`limit`): "O pedido" e "O que mudou" bastam. Não abra a spec inteira.
   Descarte o que é só harness ou documentação (constituição, templates, `chore`).
4. **Decidir quem recebe** e em que formato, pela política abaixo, e gravar a tabela em
   `docs/novidades/<hoje>.destinos.json`. Conferir com
   `python scripts/novidades.py --conferir docs/novidades/<hoje>.destinos.json`: ele acusa mudança
   esquecida, falta de evidência e excesso por pessoa, e imprime a tabela "Quem recebe o quê".
5. **Confirmar o nome na tela.** Todo botão, menu, selo ou página citado na mensagem vai com o
   texto exato da tela: `Grep` em `frontend/apps/internal/src` (ou `public`/`portal`) antes de
   escrever. "Solicitar cancelamento", "Editar motivo", "Produtos de tabela", "Alterar devolução".
   Vale também para quem recebe o aviso do sino: confira o destinatário em
   `app/notificacoes/notificacoes_ops.py`, não suponha.
6. **Escrever por grupo** (regras abaixo) nas seções `### <Grupo>` do arquivo, cada mensagem num
   bloco ```text pronto para copiar, e **gerar os vídeos** do que muda o jeito de trabalhar.
7. **Mostrar ao dono** o arquivo e a tabela "Quem recebe o quê". Ele ajusta ou aprova.
8. **Enviar** pelo Claude in Chrome (seção abaixo), com o texto que o dono aprovou, ou o dono cola
   à mão. Anotar no arquivo, por grupo, "enviado em dd/mm hh:mm".
9. **Marcar.** `PYTHONUTF8=1 python scripts/novidades.py --marcar --arquivo docs/novidades/<hoje>.md`
   e commit `docs(novidades): rodada de <dd/mm>` com `docs/novidades/`. Sem o `--marcar`, a
   próxima rodada repete tudo.

## Quem recebe: a política (404)

Três perguntas, nesta ordem, para cada mudança. A resposta vai em `destinos.json`.

1. **Quem usa ou sente o efeito?** Pela evidência, nunca pelo nome do arquivo:
   - *usa*: o papel passa no portão **e** a tela dele mostra a novidade. Portão largo não basta: quem
     insere comprovante passa por `_CAN_EDIT_EVENT`, que inclui Casting e Figurino, mas o campo só
     existe na aba Comercial, então a novidade é de Vendas;
   - *sente*: não opera a tela, mas o trabalho dele muda (recebe o aviso, vê o quadro no evento);
   - quem só acharia interessante **não recebe**.
2. **Quanto pesa?**

   | Peso | O que é | Formato |
   |---|---|---|
   | `muda` | a pessoa faz diferente a partir de hoje | vídeo + texto |
   | `ajuda` | campo, atalho ou lugar novo; o jeito de trabalhar é o mesmo | texto; linha no "E mais" |
   | `correcao` | algo que atrapalhava deixou de atrapalhar | uma linha: "E mais" do vídeo e do texto |
   | `nao-avisar` | harness, documentação, desligado, ninguém percebe | nada |

3. **Pode ir para o grupo?** Desconto de cachê, salário, folga, dívida, contrato e qualquer assunto de
   pessoa só vão para a Maria Gabriella até o dono autorizar o grupo, mesmo com o papel certo.

E os limites, que o `--conferir` cobra:

- **Por grupo, no máximo** 2 vídeos, 3 itens principais e 4 linhas no "E mais". Passou, o de menor peso
  desce para o "E mais" ou espera a próxima rodada.
- **O que vale para todos vai uma vez só**, no grupo geral (que reúne todas as áreas), e não se repete
  nos grupos.
- **Grupo sem novidade própria não recebe mensagem**: o geral já o cobre. Mensagem que não muda o dia
  de quem lê ensina a ignorar a próxima.
- **A Maria Gabriella recebe tudo**, com o que só o Superadmin decide em primeiro lugar.

## Vídeo curto (kit em `C:\tmp\manto-novidades-kit`, leia o `LEIA-ME.md` de lá)

- Só para peso `muda`. Um assunto por vídeo, tela de celular, até uns 45 s.
- As mini correções daquele destinatário entram **no fim, na cena "E mais"**: título de duas ou três
  palavras e uma frase, uns 3 s cada. O kit lê as linhas do mesmo `destinos.json` (`--destino vendas`),
  então o que o vídeo cita e o que o texto diz não divergem.
- Conferir sempre o quadro 0 (é a miniatura no WhatsApp) e a folha de contato antes de mostrar ao dono.
- Só banco de demonstração; nada de cliente, artista, telefone ou valor de verdade na tela.

## Regras de texto (constituição §XV, "mensagem de WhatsApp que a equipe copia")

- Tom de conversa da casa, português correto e com acento. Abre de forma amigável (pedido do
  dono, 29/10): "Oi, pessoal, tudo bem? Passando aqui para contar as últimas novidades do sistema.
  Aqui vai:". Fecha com "Qualquer dúvida, me chama." (para artistas: "fale com a produção"). Sem "pra", "tá", "né".
- **Fácil de entender, mas explicativo o bastante para não deixar dúvida** (pedido do dono,
  28/10). Quem lê não acompanhou o desenvolvimento e não vai abrir o sistema para descobrir o que
  a frase quis dizer. Cada mudança é um item de duas a quatro frases curtas, nesta ordem:
  1. **O que mudou**, em palavras do dia a dia ("Agora a calculadora tem um campo para o desconto
     que você negociou com a cliente").
  2. **Como era antes**, quando ajuda a reconhecer ("Antes era preciso lançar um acréscimo
     negativo").
  3. **O que fazer** e **onde**, com o nome exato da tela ou do botão.
  4. Quando a regra não é óbvia, **um exemplo** com números ou um caso real.
  Mudança que não altera o que a pessoa faz cabe numa frase só, ou fica de fora.
- Frases curtas, uma ideia por frase. Nada de sigla sem explicar (BV, DRE) para quem não usa a
  palavra no dia a dia.
- Blocos em *negrito* do WhatsApp (asterisco) por assunto, itens com "•" e uma linha em branco
  entre itens. Mensagem longa é aceitável se cada item muda algo no trabalho do grupo; corte o
  que não muda a ação, nunca a explicação do que muda.
- **Não entra**: número de feature, nome de arquivo, "migration", "endpoint", "verify",
  dívida técnica, causa técnica do defeito, e nada que esteja desligado ou dependa de o dono
  configurar. O que não está no ar não se anuncia.
- Números só quando mudam a ação: preço de tabela, cachê, prazo, data (24 e 25/12).
- Defeito corrigido vira "não acontece mais X" sem culpar ninguém.
- O texto é o que vai ser copiado: nada de "(ver docs)" ou link interno. Link só do portal ou
  da loja, quando a pessoa precisa abrir.

## O hiper-resumo do grupo geral

O tom dos grupos e da Maria Gabriella **não muda** (o dono aprovou como está). O grupo geral é a
única mensagem com outro tom, porque quem lê ali não precisa aprender a usar nada: só ficar
sabendo, de bom humor, que a casa andou.

- **Curto**: uma linha de abertura, uma linha por novidade (de quatro a oito linhas) e o fecho.
  Cabe na tela do celular sem rolar. Novidades pequenas do mesmo assunto viram uma linha só.
- **Uma linha = um emoji + o que é, em poucas palavras**, com graça. Diz o que a novidade faz pela
  pessoa, não como se usa: "🎭 Evento virou SHOW? O casting e o ensaio ficam sabendo na hora."
  O passo a passo fica na mensagem do grupo de cada área.
- **Bem-humorado, não palhaço**: brincadeira leve com a rotina da casa; nunca com cliente, com
  artista, com erro de alguém ou com dinheiro de alguém. Um emoji por linha, no começo; sem
  fileira de emojis nem texto em maiúsculas.
- Português correto e com acento, como nas outras (sem "pra", "tá", "né"). O humor vem da frase.
- **Fica de fora** o que só o financeiro ou o Superadmin veem, o que está desligado e o que não
  muda a vida de ninguém na tela. Vale o mesmo "Não entra" das regras de texto.
- Abre com algo como "Oi, pessoal! 🎉 Resumão das novidades do sistema:" e fecha apontando para o
  detalhe: "Os detalhes já estão no grupo de cada área. Qualquer dúvida, me chama. 💜". A abertura
  pode variar a cada rodada; o fecho mantém as duas ideias.
- Passa pela mesma aprovação do dono e pelo mesmo envio assistido das outras.

## Grupos e papéis

Os nomes são os dos grupos no WhatsApp (informados pelo dono em 28/10). A seção do arquivo do dia
tem o mesmo nome do grupo, para o dono achar pela busca do WhatsApp.

Nome exato no WhatsApp (conferido em 29/10): "MANTO - VENDAS", "MANTO - CASTING", "MANTO -
ENSAIOS", "* FIGURINOS *" e "MANTO - REDES SOCIAIS"; o grupo geral é "Manto Produções" (conferido
em 11/11). Cuidado: "✨ CASTING MANTO ✨" é outro grupo, e "MANTO - PAGAMENTOS" e "MANTO -
CONTRATOS" não recebem novidades.

| Grupo no WhatsApp | Quem está (papel no sistema) | Assuntos |
|---|---|---|
| vendas | COMERCIAL | calculadora, orçamento, catálogo, clientes, formulários, cobrança, comissão, pedido de cancelamento |
| casting | CASTING | escala, painel da Home, banco de talentos, cachê e teto, e-mails e portal do elenco |
| ensaios | ENSAIO | agenda, eventos 🟧 de ensaio, painel de ensaio, EducaManto, o que muda para quem só consulta o evento |
| figurinos | FIGURINO | painel de figurino, pedidos, fotos |
| redes sociais | MARKETING | loja virtual, catálogo público, posts, painel de marketing |

- **Financeiro não tem grupo**: hoje ninguém além do dono cuida dele. Mudança só financeira
  (gastos extras, pagamentos, DRE, devolução) não vira mensagem; se ela muda o trabalho de outro
  grupo (comissão da vendedora, multa ao elenco), entra na mensagem desse grupo.
- **Grupo geral "Manto Produções"** (todo mundo da casa; regra do dono, 11/11): em toda rodada que
  vai aos grupos, ele recebe um **hiper-resumo** da rodada, curto e bem-humorado. Seção
  `### geral (Manto Produções)` no arquivo do dia; vai por último, depois dos grupos. Regras
  próprias em "O hiper-resumo do grupo geral", acima. O que vale para todo mundo (navegação, busca,
  celular) vai só aqui, com o vídeo quando muda o jeito de trabalhar. Rodada em que nenhum grupo recebe nada (só a Maria Gabriella) não tem
  hiper-resumo.
- **Artistas** só recebem aviso se o dono pedir (não há grupo; seria lista de transmissão).
- **Maria Gabriella** (Superadmin, assistente do dono em tudo) recebe em **toda** rodada um texto
  com **todas** as mudanças (regra do dono, 29/10), numa conversa individual, não em grupo. Seção
  `### Maria Gabriella (Superadmin)` no arquivo do dia. Diferenças dos textos de grupo:
  - entra também o que é só financeiro e o que só o Superadmin faz (decidir cancelamento, emitir
    nota, taxa, dispensa), e isso vem primeiro;
  - o que está pronto mas desligado entra num bloco à parte, "Pronto, mas ainda desligado (não
    avisei a equipe)", dizendo o que falta para ligar;
  - o resto segue as regras de texto acima, com o mesmo cuidado de explicar.
- O dono recebe o arquivo do dia (é ele quem aprova).

## Enviar pelo Claude in Chrome

O dono deixa o WhatsApp Web aberto no Chrome dele, já logado. Não existe envio sem ninguém
olhando: a API oficial do WhatsApp não cobre grupos de forma aberta, e automação por cima do
WhatsApp Web arrisca o número da empresa. O envio é assistido:

1. O texto de cada grupo é o que o dono aprovou no arquivo do dia. Nada que ele não viu vai.
2. Carregue as tools do Chrome numa chamada só (`ToolSearch` com
   "select:mcp__claude-in-chrome__tabs_context_mcp,…navigate,…computer,…read_page,…find,
   …javascript_tool") e use a aba do WhatsApp que já está aberta.
3. Para cada grupo: buscar pelo nome exato na caixa de pesquisa, abrir a conversa, **conferir o
   nome do grupo no cabeçalho**, colocar a mensagem na caixa de texto e **ler o que ficou na caixa**
   antes de enviar. Quebra de linha no WhatsApp Web é Shift+Enter: Enter sozinho envia pela
   metade. O mais seguro é colar o texto inteiro (área de transferência ou evento de colar na
   caixa), não digitar linha a linha.
4. Um grupo por vez; se algo sair diferente do aprovado (texto cortado, grupo errado), pare e
   avise o dono antes de seguir. Nunca contato individual (a única exceção é a conversa da Maria
   Gabriella, conferida pelo nome no cabeçalho), nunca grupo fora da lista. O grupo geral "Manto
   Produções" vai por último; se a caixa de texto dele já tiver um rascunho, não apague: avise o
   dono.
5. Depois de cada envio, anotar "enviado em dd/mm hh:mm" na seção do grupo.

## Armadilhas

- `scripts/novidades.py` lê o `docs/03` para saber a data de produção e o sinal de "desligada".
  Entrada sem "EM PRODUÇÃO desde" aparece como "sem data": confira pelo merge na `main`.
- A spec de muita feature fica com `Status: Rascunho` (template do Spec Kit); por isso o script
  não usa esse campo.
- O gancho `pre-push` vive em `.git/hooks/` (não versionado): depois de clonar ou de criar
  máquina nova, copie `scripts/hooks/pre-push` para lá.
- Mudança que entrou por hotfix direto na `main` (sem merge) aparece pelo assunto do commit;
  `docs(...)` e `chore(...)` ficam de fora.
