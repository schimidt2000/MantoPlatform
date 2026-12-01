# Plano de implementação: Catálogo e licença juntos (365)

**Branch**: `365-catalogo-e-licenca-juntos` | **Data**: 2026-11-27 | **Spec**: [spec.md](./spec.md)

## Resumo

A licença já mora em `catalog_items`; o que estava separado era a tela. O plano leva os campos de licença
para a listagem do gerenciador, extrai a lista do Marketing para um componente que as duas telas usam, e
acrescenta uma visão "Licença" ao gerenciador. Junto: paginação opcional da listagem, lotes numa requisição
(`catalog_lote_ops.py`) e a recuperação das fotos perdidas (`catalog_foto_ops.py`), que reaproveita o recorte
da 364.

## Contexto técnico

**Dependências**: as da casa. **Armazenamento**: nenhuma coluna nova; fotos novas em `catalog_photos/`.
**Restrições**: a recuperação lê e grava arquivo, então só roda dentro do backend; 40 personagens por
requisição para não bater no timeout do gunicorn; `pg_advisory_xact_lock(365)`.
**Escala**: 483 produtos, ~1.580 personagens, 191 fotos perdidas em 77 temas.

## Constitution Check

| Princípio | Como o plano cumpre |
|---|---|
| I. Reutilizar | `marcar_licenca` (regra única), `_recortar` e `PASTA_DAS_FOTOS` da 364, `save_bytes`, `caminho_local`, `FiltrosDeLicenca`/`LicencaDosTemas` nas duas telas |
| III. Camadas | `catalog_lote_ops.py` e `catalog_foto_ops.py` puros; rotas só validam papel e serializam |
| IV. Não quebrar | contrato da listagem só cresce; sem `pagina` o comportamento é o de sempre; nenhuma permissão muda |
| V/XI. UI | visão nova usa as mesmas abas; nasce a 375 px sem rolagem lateral; lista longa sem animação de layout |
| VIII | `verify_365.py` com 13 cenários, dois que DEVEM falhar |
| XIII | SUPERADMIN nos lotes de produto e na recuperação; MARKETING+SUPERADMIN no lote de licença |
| XV | "Marcar autoral", "Liberar para anúncio", "Recuperar fotos", "Mostrar mais N" |
| Deploy | sem migration; backend + frontend |

## Decisões

1. Licença com um dono só (`comando_ops`); o catálogo chama as rotas do marketing.
2. Lote de licença tudo ou nada.
3. Paginação opcional no contrato (Árvore e Personagens precisam da lista inteira).
4. Recuperação só toca foto que não existe no disco; sem leitura confiável, limpa o endereço.
5. Permissões intactas: o Marketing mantém `/marketing/temas`; o Superadmin é redirecionado.

## Rastreamento de complexidade

| Violação | Por quê | Alternativa rejeitada |
|---|---|---|
| Verify contra `manto_364` | precisa do catálogo de 26/11 (com a licença classificada) | `manto_local` está em outubro |
| Leitura em arquivo versionado | 176 recortes vieram de leitura de foto, fora do sistema | passar pela fila da conferência: os personagens já existem, a fila é para criar |
