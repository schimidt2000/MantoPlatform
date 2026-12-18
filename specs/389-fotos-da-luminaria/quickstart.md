# Quickstart — validar a Feature 389

## 1. Verify (Drive simulado)

```powershell
$env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'; $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
python specs/389-fotos-da-luminaria/verify_389.py
```

Esperado: todos os cenários da tabela da spec em OK; os marcados "deve falhar" recusados (403).

## 2. Telas com dados simulados

Backend e Vite próprios da worktree, em outra porta. Para ver a galeria sem pasta real, o backend sobe por um
script de conferência fora do repositório (scratchpad) que substitui as funções de leitura do Drive de
`fotos_drive_ops` por uma lista de imagens locais — nenhuma env nova, nada disso vai para o código. Confere-se
a página pública (grade, foto aberta, escolher, confirmar, andamento, parar, falha) em 375×812 e 320, e o ERP
(colar, recusas, remover, menu com um usuário só de Marketing).

## 3. Pasta real (dono)

1. No Drive da Manto, criar uma pasta de teste com 5 a 10 fotos tratadas, sem nome de criança.
2. Compartilhar: "Qualquer pessoa com o link" → Leitor. Copiar o link.
3. Em `/3d/tags`, numa tag de teste, "Fotos da festa" → colar → Salvar. Esperado: "N fotos encontradas".
4. Abrir `/nfc/<code>` no celular: "Fotos da festa" no menu; abrir uma foto; "Baixar foto"; "Escolher fotos" →
   marcar 3 → baixar. No iPhone, "Salvar 3 fotos no celular" → "Salvar imagens". No Android, permitir vários
   downloads se perguntar; as fotos aparecem na galeria.
5. Fechar o compartilhamento da pasta; depois de 10 minutos o botão some e o card do ERP avisa.
