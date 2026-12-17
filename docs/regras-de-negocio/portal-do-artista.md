# Portal do Artista — regras de negócio

> **Origem:** `docs/04_GUIA_DE_DOMINIOS.md` §5, movido pela feature 359 em 23/11/2026 com o texto
> original (só as remissões internas a outra seção do 04 viraram link). A numeração de dentro
> ("invariante 18", "armadilha 3") continua valendo para quem cita "`docs/04` §5".
>
> Fluxos, invariantes e armadilhas do domínio. Schema e endpoints: [docs/01](../01_SISTEMA_E_BANCO.md);
> telas: [docs/02](../02_MAPA_DE_PAGINAS_E_UX.md); por que foi assim: [decisões](../decisoes/README.md)
> e o [docs/03](../03_HISTORICO_MUTACOES.md). Arquitetura (§0), núcleo do backend (§7) e frontend
> (§8) continuam no [docs/04](../04_GUIA_DE_DOMINIOS.md).

## 5. Portal do Artista — o padrão a propagar

`app/talent_portal/` (2.333 linhas em 5 arquivos). **É a parte mais bem construída do repositório.**

| Arquivo | O que é |
|---|---|
| `portal_ops.py` (592) | agenda, convites, figurino, perfil, portfólio. `EDITABLE_TEXT_FIELDS`/`EDITABLE_DATE_FIELDS` (`:29`,`:53`) são a allowlist do que o talento pode editar de si mesmo |
| `portal_rating_ops.py` (453) | janelas de avaliação: `RATING_WINDOW=7d`, `RATING_EDIT_WINDOW=30d`, `COMMENT_REQUIRED_BELOW=4`, `SHOW_KEYWORDS` (decide sub-notas pelo **título** do evento) |
| `portal_account_ops.py` (266) | credenciais. `PASSWORD_RULES` (`:36`) é a fonte única de força de senha; `request_password_reset` (`:144`) é silencioso por design (anti-enumeração) |
| `portal_links.py` (51) | 40 linhas quase todas docstring de segurança |
| `routes.py` (974) | ⚠️ Jinja legado — **1 rota viva** (ver `docs/05`) |

### As 7 práticas a copiar

1. **Docstring de topo declara o modelo de RBAC em uma frase.** Ex. (`portal_agenda.py:4`): *"RBAC =
   'é o dono do recurso': toda consulta já filtra por `talent_id` da sessão (nunca aceita um id de
   talento vindo do cliente)"*. Seis linhas e o leitor sabe o modelo do arquivo inteiro.
2. **View = 5 a 10 linhas**: resolve o sujeito, chama o ops, traduz exceção, `jsonify`
   (`portal_ratings.py:59-75`).
3. **Exceção tipada com `.field`/`.status` + um tradutor de 3 linhas por módulo** (`_rating_error`,
   `portal_ratings.py:28`). Erro de validação chega no formulário React já apontado no campo certo,
   sem `if` na view.
4. **Ops puro recebe o sujeito já resolvido.** Quando precisa de algo do request (URL de reset, envio
   de e-mail), recebe **callback** — é assim que o módulo fica puro sem perder o envio.
5. **Constantes documentadas com `#:` no topo** (`portal_rating_ops.py:36-55`) viram a documentação
   das regras de negócio sem custar arquivo extra.
6. **Docstring de topo registra a divergência deliberada** (`portal_ops.py:138-142` explica por que
   `get_agenda` não é reusado pelo Jinja). Poupa o próximo agente de "consertar" o intencional.
7. **Contrato de endpoint no formato de `app/api/maps_read.py:21-34`** — linha `RBAC:` +
   `Query params:` + `Returns:` com o shape literal. É a **única** docstring de contrato completa do
   repositório e o molde que os outros 287 endpoints deveriam copiar.

### Segurança registrada em `portal_links.py:4-8`

**Nunca** `url_for(_external=True)` para link de reset de senha: `ProxyFix(x_host=1)` deixa o
atacante escolher o `Host` e receber um e-mail legítimo da Manto apontando para o servidor dele. A
base sai sempre da config.

## Exclusão de conta e avisos no celular (feature 386, na branch)

O artista exclui a própria conta em "Minha conta" (`/portal/conta/excluir`), com a senha: o acesso acaba
na hora, no navegador e em todo celular, e a Manto conclui em até 30 dias. Nome, CPF, chave Pix e cachês
ficam guardados, e cachê devido continua sendo pago. Quem não consegue entrar pede em
`/portal/excluir-conta`, sem login, e a página nunca diz se a conta existe. O Portal também traz a
política de privacidade (`/portal/privacidade`) e o "Fale com a Manto". Os avisos no celular (convite,
lembrete, evento alterado, escala atualizada) saem junto dos e-mails e não levam dado sensível.
Fluxos, invariantes e armadilhas: [app de celular](app-celular.md), fluxos 8 a 11.
