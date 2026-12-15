---
data: 2026-12-12
situacao: vigente
feature: "386"
dominio: arquitetura
---

# Entrada direta no app: segredo do aparelho trocado por sessão de cookie, presa ao aparelho

## Contexto

O dono quer abrir o app, mostrar o rosto e entrar direto: "salva o seu último login, aí você já
entra direto após ler o Face ID". A autenticação do sistema é cookie de sessão do Flask, decisão de
20/07/2026 que descartou JWT. Um celular guarda credencial por meses e pode ser perdido, emprestado
ou copiado. A revisão de segurança do plano (12/12) achou que um cookie de 31 dias furaria a biometria
e que qualquer sessão roubada poderia cunhar um acesso permanente.

## Decisão

- Cada instalação com alguém logado é uma linha de `app_aparelhos`, criada no próprio login com
  senha. A sessão aberta pelo app leva o id do aparelho e é conferida a cada requisição
  (`app/app_celular/sessao.py`, `before_request` do app): linha revogada encerra a sessão na hora.
- A entrada direta é um segredo de 256 bits que o app deriva de uma chave guardada no cofre do
  aparelho, atrás do rosto ou da digital (`BIOMETRY_CURRENT_SET`). O servidor guarda só o SHA-256.
  `POST /api/app/entrar` troca o segredo por uma sessão de cookie e já recebe o próximo segredo. Ligar
  exige login com senha nos últimos 10 minutos.
- Com a entrada direta ligada, a sessão vale 12 horas sem nova conferência. Trocar a senha, ser
  desativado, sair ou apresentar um segredo já trocado revoga o aparelho. O segredo vale 90 dias.

## Alternativas descartadas

- **JWT com refresh token** — segunda forma de autenticar, com revogação própria; a nota de 20/07/2026
  continua valendo.
- **Só a biometria destravando um cookie longo** — o cookie sozinho abre a conta; o rosto vira enfeite.
- **Guardar usuário e senha no cofre** — vazamento do aparelho vira vazamento da senha.
- **Segredo anterior valendo 10 minutos depois da troca** — falhava com dois pedidos simultâneos e
  deixava dez minutos de porta aberta para uma cópia.

## Consequências

- Toda requisição de sessão do app faz uma leitura de `app_aparelhos`. Erro de banco nessa leitura
  responde 503 sem tocar no cookie; só linha lida e reprovada encerra a sessão.
- Rosto ou digital nova no aparelho apaga a chave do cofre: a pessoa entra com a senha e liga de novo.
- "Sair" sem internet não chega ao servidor e a página não apaga cookie `HttpOnly`. O app marca
  `manto.sair_pendente` e não abre nenhuma tela até o servidor confirmar o encerramento.
- A sessão de navegador não é presa a aparelho nenhum e sobrevive à troca de senha (dívida no
  `docs/05`).
- A casca do Android grava os cookies em disco depois de cada login e de cada saída (plugin local
  `MantoCookies`): sem isso, fechar o app logo depois perdia a sessão.

## Fontes

- `docs/03`, entrada 386 · `specs/386-app-celular/verify_386.py` (16 cenários na Entrega 1).
- `specs/386-app-celular/research.md` (D5 a D7 e "Revisão do plano") · `contracts/api.md`.
- [API JSON e três SPAs React](2026-07-20-api-json-e-tres-spas-react.md) (cookie de sessão; JWT descartado).
- [Regras do app de celular](../regras-de-negocio/app-celular.md).
