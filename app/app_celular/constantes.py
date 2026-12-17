"""Constantes do aplicativo de celular (feature 386). Textos pelo Princípio XV."""

# A entrada direta vale 90 dias sem uso; cada uso renova o prazo (FR-010).
ENTRADA_DIRETA_DIAS = 90
# Ligar a entrada direta só logo depois de entrar com a senha: uma sessão roubada, ou aberta pelo
# próprio segredo, não pode cunhar um segredo novo de 90 dias.
SENHA_RECENTE_MIN = 10
# Com a entrada direta ligada, a sessão vale 12 horas sem nova conferência do rosto ou da digital.
# Sem esse teto o cookie de 31 dias tornaria a biometria só uma trava de tela.
SESSAO_DESTRAVADA_HORAS = 12
# O "último uso" é gravado no máximo uma vez por hora, para a conferência não virar uma escrita por
# requisição.
INTERVALO_DO_ULTIMO_USO_MIN = 60
PRAZO_DA_EXCLUSAO_DIAS = 30
# Teto de pedidos novos pela página pública de exclusão em 24 horas: a página não pede login, e sem
# teto um robô enche a lista do Superadmin. Passou do teto, a página manda falar com a Manto.
TETO_DIARIO_DA_PAGINA = 30

# O app reenvia o identificador de aviso a cada abertura; parado há mais de 90 dias, o aparelho deixou
# de ser usado e não recebe mais (research D8). O teto do identificador só barra lixo.
AVISO_VALIDADE_DIAS = 90
AVISO_TOKEN_MAXIMO = 4096

PLATAFORMAS = ("android", "ios")
INSTALACAO_MAXIMO = 64
NOME_MAXIMO = 120
VERSAO_MAXIMO = 20
# 32 bytes aleatórios em base64url dão 43 caracteres; o teto só barra lixo.
SEGREDO_MINIMO = 43
SEGREDO_MAXIMO = 128

MOTIVO_SAIU = "saiu"
MOTIVO_SENHA = "senha"
MOTIVO_DESATIVADO = "desativado"
MOTIVO_EXCLUSAO = "exclusao"
MOTIVO_REUSO = "reuso"
MOTIVO_NOVO_LOGIN = "novo_login"

LADO_SISTEMA = "sistema"
LADO_PORTAL = "portal"

# Chaves que o cookie de sessão ganha. Os horários vão como inteiro (segundos desde 1970).
CHAVE_DO_APARELHO = "app_aparelho"
CHAVE_DA_CONFERENCIA = "app_em"
CHAVE_DA_SENHA = "senha_em"

# Uma resposta só para toda recusa da entrada direta: quem tenta não descobre se o segredo está
# errado, vencido, cancelado ou é de outra conta (FR-013).
TEXTO_ENTRE_COM_A_SENHA = "Entre com a sua senha."
TEXTO_SENHA_RECENTE = "Entre com a sua senha para ligar a entrada direta."
TEXTO_SESSAO_FORA_DO_APP = "Esta sessão não foi aberta pelo aplicativo."
TEXTO_APARELHO_INVALIDO = "Não foi possível identificar este celular. Atualize o aplicativo."
TEXTO_SEGREDO_INVALIDO = "Não foi possível ligar a entrada direta. Tente novamente."
TEXTO_INDISPONIVEL = "Não foi possível falar com o servidor. Tente novamente."
TEXTO_CORPO_INVALIDO = "Requisição inválida."
TEXTO_AVISO_INVALIDO = "Não foi possível ligar os avisos deste celular. Tente novamente."
