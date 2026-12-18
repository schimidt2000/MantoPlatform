# Quickstart — conferir a 392

1. Banco: `manto_local` com a migration (`flask db upgrade` com o `DATABASE_URL` do
   `.local-db-url`, `FLASK_ENV=development`, `MANTO_SEM_THREADS=1`).
2. Verify: `PYTHONUTF8=1 python specs/392-avisar-grupo/verify_392.py` — todos os cenários da spec.
3. `cd frontend && npm run typecheck`.
4. Tela (skill `manto-conferir-tela`): abrir um evento com personagens e ficha com foto →
   **Avisar grupo** → prévia no padrão; ligar Figurino; tocar numa foto (tela cheia); trocar por
   Outra ficha; escrever observação geral e por personagem; **Copiar imagem**; colar num editor de
   imagem/conferir o PNG; voltar à aba Resumo e ver o painel **Aviso para a equipe**.
5. Repetir em 390×844.
