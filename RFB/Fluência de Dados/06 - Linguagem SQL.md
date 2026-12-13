---
tipo: nota-tematica
concurso: RFB
banca: FGV
disciplina: Fluência de Dados
prioridade: alta
status: fichado
fontes:
  - inbox/RFB/Fluencia-Dados/15. Linguagens de programação- SQL.pdf
  - inbox/RFB/Fluencia-Dados/md/15. Linguagens de programação- SQL.md
atualizado: 2026-12-13
---

# 06 - Linguagem SQL

Ficha criada em **13/12/2026** a partir do curso do Estratégia RFB (1 PDF, 364 p.). **Fichado em 13/12/2026** pelo `/absorver-pdf`: 16 linhas aprovadas e gravadas em `P2 - Fluência de Dados BD` (teoria p. 1–286 e as 50 questões FGV das p. 287–364).

## Pontes no cofre

- [[P2 - Fluência de Dados BD#- Consultas e Comandos em SQL]]
- [[P2 - Fluência de Dados BD#- Sublinguagens SQL (DDL, DML, DQL, DCL e DTL)]]
- [[P2 - Fluência de Dados BD#SQL: consulta, agregação, junção]]
- [[P2 - Fluência de Dados BD#NULL e lógica de três valores]] (novo)
- [[P2 - Fluência de Dados BD#Subconsultas: IN, EXISTS e anti-junção]] (novo)
- [[P2 - Fluência de Dados BD#Funções de texto, data e número]] (novo)
- [[P2 - Fluência de Dados BD#CTE (WITH) e window functions]] (novo)
- [[P2 - Fluência de Dados BD#- Visão (View), Triggers, Índices]]
- [[P2 - Fluência de Dados BD#- Procedimentos Armazenados (Stored Procedures)]]
- [[P2 - Fluência de Dados BD#- Álgebra Relacional]]

## Tópicos centrais (sumário da fonte)

- **PDF 15, Linguagens de programação- SQL** (364 p.): SQL - Apresentação; SQL - Conceitos Básicos; SQL - Tipos Textuais; SQL - Tipos Numéricos; SQL - Tipos Binários; SQL - Tipos Booleanos; SQL - Tipos de Data e Hora; SQL - DDL - Comandos; SQL - DDL - Restrições; SQL - DML - Comandos; SQL - DML - Cláusulas; SQL - TCL - Controle de Transações

## Padrão de cobrança da FGV

- RFB 2023: Q77 (divisão relacional com NOT EXISTS duplo) e Q80 (lógica de três valores, NULL): lacunas fechadas em 13/12/2026, com callout `Prova anterior` nos headings novos.
- A FGV gosta de **contar linhas**: resultado de JOINs, produto cartesiano, DELETE/UPDATE com EXISTS correlacionado e consultas com NULL. Também cobra classificação de comandos (DDL, DML, DCL, TCL) e anti-junção (NOT EXISTS × LEFT JOIN IS NULL × NOT IN com NULL).
- SQL é o tópico mais cobrado (14,2% no VINTEUM).

## Questões

- PDF 15: **50 questões FGV** únicas no bloco final (p. 287–364) e mais 11 dentro da teoria (DATAPREV, TJ-SE, TRF-1, TCE-PA, INPE, DETRAN-RN, SEFAZ-AM, STN, TCE-AM, TJ-MS, TCE-ES); a contagem automática de 60 tinha repetições. Todas no callout *Cobrado em prova (FGV, questões do PDF Flu. 15)* do heading de destino. A da RFB 2023 (Q80) aparece também na p. 19.
- Duas do Analista Tributário da RFB 2023 (triggers, gab. C; DELETEs, gab. D) estão em destaque.

## Pendências

- ⚠️ Inconsistências do PDF marcadas na nota: "HAVING exige GROUP BY" e "FROM obrigatório" (p. 179); precedência da p. 257 × p. 217; comparação com NULL "resulta em false" (p. 359); comentário do TRT-24 2025 (1.056 × gab. 370); comentário da IMBEL 2021 (NOT IN × EXISTS); comentário da TJ-SE 2023 (maior × menor A).
- Comandos e tabelas em imagem, que não vieram no texto: RFB 2023 Analista (DELETEs), TJ-SE 2023, TRT-16 2022, BANESTES 2021 (DELETE), ALE-RO 2018 (INSERT).
- SEFAZ-RJ (WITH, p. 236): o PDF não indica a banca.
