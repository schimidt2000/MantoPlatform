# Quickstart — validar a 363

## Pré-requisitos

- Worktree `C:\tmp\mp363`, branch `363-ponto-digital`.
- Banco: `manto_local` ou, melhor, um espelho próprio `manto_363` criado do dump noturno. A URL fica em
  `.local-db-url` da worktree (ignorado pelo git). Nunca a produção.
- `.venv` e `frontend/node_modules` como junção para o checkout principal. Conferir que o `requirements.txt` da
  branch não pede nada além do que o `.venv` tem (a 363 não acrescenta dependência).

## 1. Migration

```powershell
$env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'; $env:MANTO_SEM_THREADS = '1'
.venv\Scripts\flask.exe db upgrade
```

Esperado: `alembic_version = f363a1b2c3d4`; as nove tabelas de [data-model.md](./data-model.md); `users` com
`talent_id`, `admitido_em`, `ferias_dias_por_ano` e `ponto_ciencia_em`; `site_settings` com os quatro campos
`ponto_*` e os raios em 300 e 500.

## 2. Verify

```powershell
$env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'; $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
.venv\Scripts\python.exe specs\363-ponto-digital\verify_363.py
```

Esperado: os 31 cenários da spec em OK. Os 12 de recusa (3, 4, 9, 13, 16, 18, 19, 20, 21, 22, 28 e 29) passam
por recusarem; o 30 prova que, com "Ver como" ligado, a marcação é do usuário real. O verify não
chama o Google: `coordenadas_do_endereco` é substituída por resposta fixa. No fim, a vaga de evento usada volta a
`talent_id IS NULL`, a sede e os raios de `site_settings` voltam ao que eram, e a pasta `atestados` não fica com
arquivo de teste.

## 3. Portões

```powershell
cd frontend; npm run typecheck
```

```powershell
.venv\Scripts\ruff.exe check app\rh app\api\ponto_read.py app\api\ponto_write.py app\api\rh_read.py app\api\rh_write.py app\maps.py
```

## 4. Telas (Browser pane, viewport 390×844)

Backend e Vite próprios da worktree, em portas diferentes das do checkout principal.

1. Como Superadmin, `/rh/configuracao`: definir a sede por "Usar o endereço cadastrado"; conferir os raios.
2. `/rh`: abrir uma pessoa, cadastrar a jornada (seg a sex, 10h às 17h, 60 min), ligar a ficha de artista,
   informar início e 30 dias de férias.
3. Como essa pessoa, `/ponto`: o aviso da localização aparece uma vez; "Bater entrada".
   O Browser pane não entrega localização: a tela deve mostrar a recusa "sem localização", com "Tentar de novo" e
   "Pedir ajuste". Pedir o ajuste.
4. Como Superadmin, `/rh`: o pedido aparece com a tentativa barrada; aceitar. Voltar à pessoa: o dia mostra a
   entrada como ajuste.
5. "Avisar ausência" com um PDF; como Superadmin, abrir o anexo e aceitar; como um terceiro usuário, o endereço
   do anexo devolve "não encontrado".
6. Férias: lançar um período, descontar uma falta, lançar um ajuste; conferir o saldo na tela da pessoa.
7. Nenhuma tela com rolagem lateral em 390 px; repetir as do RH no computador.

## 5. Num celular de verdade (antes de publicar)

Com o sistema instalado na tela de início, em iPhone e em Android:

- A primeira batida pede a permissão de localização; permitir grava a marcação.
- Negar mostra como liberar; liberar nos ajustes do aparelho e tentar de novo funciona sem reinstalar.
- Longe da sede (ou com o raio reduzido a 50 m para o teste): a recusa mostra a distância.
- O atalho "Bater ponto" (toque longo no ícone) abre `/ponto`.

## 6. Depois de publicar

- `GET /api/ponto/meu` devolve JSON (401 sem sessão; 403 para quem não tem jornada): prova o backend vivo.
- O dono define a sede, cadastra a própria jornada e bate o primeiro ponto. Só então a equipe é ligada, pessoa
  a pessoa.
