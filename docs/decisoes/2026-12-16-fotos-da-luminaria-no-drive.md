---
data: 2026-12-16
situacao: vigente
feature: "389"
dominio: arquitetura
---

# As fotos da luminária moram no Drive da Manto; a plataforma guarda só o link e repassa o download em fluxo

## Contexto

O dono quis pôr as fotos do evento na página da luminária NFC (`/nfc/<code>`), mas sem pesar no
armazenamento: "eu não gostaria que estivesse armazenado as fotos por lá". O disco do
`manto-backend` no Render é pequeno, e cada festa rende dezenas de fotos de vários MB. Ao mesmo
tempo, a cliente não pode ser mandada ao Google Drive: "as pessoas não são tão digitalizadas", então
ela vê e baixa tudo dentro da página e "a gente faz tudo secretamente baixando no Google Drive".

## Decisão

- As fotos ficam numa pasta do Drive da Manto compartilhada como "qualquer pessoa com o link". A
  plataforma guarda só o link canônico da pasta, em `nfc_tag_deliveries` com `kind = "fotos"`,
  sem migration, e **só lê** o Drive (conta de serviço do backup, escopo `drive.readonly`).
- A grade e a foto aberta vêm direto do Google (`drive.google.com/thumbnail?id=…&sz=w…`). O download
  do ORIGINAL passa pelo servidor em fluxo, pedaços de 64 KB, sem tocar o disco. O servidor só
  serve um arquivo que está na lista daquela tag.
- A lista da pasta fica em cache na memória do processo: 10 minutos quando a leitura dá certo, 1
  minuto quando falha. Pasta quebrada vira página sem o botão, nunca uma tela de erro.

## Alternativas descartadas

- **Copiar as fotos para o disco do backend** (como o vídeo da 261): era exatamente o custo que o
  dono não queria, e o disco do Render não cresce sozinho.
- **Mandar a cliente ao link do Drive**: descartado pelo dono (a cliente se perde no Drive).
- **Baixar tudo num .zip**: descartado pelo dono. Cada foto sai separada, e a cliente escolhe quais.
- **Passar a miniatura também pelo servidor**: dobraria o tráfego do backend a cada abertura de
  galeria sem ganho, já que a pasta precisa ser pública de qualquer jeito.

## Consequências

- A regra de operação (pasta pública por link; apagar, mover ou fechar tira as fotos da cliente;
  foto nova aparece em até 10 minutos) mora em
  [demais domínios](../regras-de-negocio/demais-dominios.md) e vai no aviso à equipe.
- O download consome banda do `manto-backend` (um worker ocupado por foto enquanto ela passa). O
  limite é de 300 downloads por hora por IP, e cada foto pode ter até 60 MB.
- A pasta é pública: quem tiver o link do Drive vê as fotos. O link nunca sai na API pública, mas a
  equipe não deve pôr o nome completo da criança no nome da pasta.
- Ainda falta provar contra o Google real que a conta de serviço lista uma pasta alheia aberta só
  por link (dívida 301).

## Fontes

- `docs/03`, entrada 389.
- `specs/389-fotos-da-luminaria/spec.md`, `research.md` (R1–R4) · `app/impressoes3d/fotos_drive_ops.py`.
