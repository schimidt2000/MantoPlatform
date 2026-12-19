"""Busca geral (feature 395): um campo que encontra evento, cliente, talento, figurino e o resto.

- ``texto``: a regra de texto, uma só (acento, palavras, dígitos, número, data, curingas).
- ``acesso``: quem está lendo, pelo papel efetivo.
- ``base``: o que é uma fonte e o formato da linha.
- ``fontes`` e ``fontes_*``: uma fonte por tipo, com o portão e as colunas que cada leitor pode ver.
- ``busca_ops``: junta as fontes numa resposta.

Regra que não se quebra: um registro só casa por uma coluna que o leitor pode ver. A coluna proibida
não entra na consulta; não existe filtro depois dela.
"""
