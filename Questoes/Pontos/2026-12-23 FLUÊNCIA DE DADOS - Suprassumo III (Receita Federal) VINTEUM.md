---
tipo: pontos-tec
data: 2026-12-23
idCaderno: 112377741
caderno: "FLUÊNCIA DE DADOS - Suprassumo III (Receita Federal) VINTEUM (23/12/2026)"
materia: Fluência de Dados BD
banca: FGV
questoes: 40
nota_caderno: "[[Questoes/Cadernos/Fluência de Dados BD/2026-12-23 FLUÊNCIA DE DADOS - Suprassumo III (Receita Federal) VINTEUM]]"
---
# Pontos cobrados — FLUÊNCIA DE DADOS - Suprassumo III (Receita Federal) VINTEUM (23/12/2026)

Extraídos do caderno 112377741 pela `/absorver-caderno` em 23/12/2026, no turno 1 do Bloco III do QuestFlow (Q1 a Q15, slot S5): 9 de 15 certas. As 25 sem resposta (Q16 a Q40) ficam para o próximo turno.

| # | Heading | Ponto cobrado | Detalhe que a banca troca | Vezes | Pedro | Ref. TEC | Lastro |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [[P2 - Fluência de Dados BD#SQL: consulta, agregação, junção]] | **WHERE** filtra linhas antes do GROUP BY; **HAVING** filtra grupos depois e aceita agregação | põe agregação no WHERE; põe coluna solta no HAVING | 3 | errou 2, dúvida em 1 | #3401337, #3235029, #3401341 | nota, *Agregação e Filtragem*; documentação do PostgreSQL, SELECT, *HAVING Clause* |
| 2 | [[P2 - Fluência de Dados BD#Subconsultas: IN, EXISTS e anti-junção]] | A subconsulta correlacionada repete os filtros da externa (mesmo cliente, financeira e ano) | tira a correlação ou usa o apelido errado | 1 | errou (dúvida) | #3093347 | nota, *Dois tipos de subconsulta* |
| 3 | [[P2 - Fluência de Dados BD#NULL e lógica de três valores]] | `COUNT(coluna)` ignora nulos; nulo só se testa com `IS NULL` / `IS NOT NULL` | usa `<> NULL`; trata `COUNT(coluna)` como total de registros | 1 | errou (dúvida) | #3401358 | nota, *Comparar com NULL*; `COUNT` em [[P2 - Fluência de Dados BD#SQL: consulta, agregação, junção]] |
| 4 | [[P2 - Fluência de Dados BD#CTE (WITH) e window functions]] | A **CTE** isola uma lógica com nome antes da consulta principal e só existe enquanto ela roda | troca por view, cursor ou CROSS JOIN | 1 | errou | #3996474 | nota, *CTE* |
| 5 | [[P2 - Fluência de Dados BD#Consultas (SELECT)]] | `ilike` compara sem distinguir maiúsculas de minúsculas | usa `=` com grafia diferente da gravada | 1 | errou | #3387638 | nota, *Cobrado em prova* (MPU 2025) |
| 6 | [[P2 - Fluência de Dados BD#SQL: consulta, agregação, junção]] | `LIMIT n OFFSET m` devolve n registros e pula os m primeiros (PostgreSQL) | usa sintaxe de outro SGBD (`TOP`) | 1 | acertou com dúvida | #3824721 | nota, *LIMIT* (sem o OFFSET); documentação do PostgreSQL, SELECT, *LIMIT Clause* |

**Ressalva:** #3401358 (Q10), item II. O gabarito dá como certo que `NULLIF(comissao, 0)` retorna NULL "apenas" quando a comissão é zero; se a comissão já for NULL, a função também devolve NULL (documentação do PostgreSQL, *NULLIF*).

**Padrão da FGV neste caderno:** põe a condição na cláusula errada e mistura sintaxes de SGBDs diferentes.
