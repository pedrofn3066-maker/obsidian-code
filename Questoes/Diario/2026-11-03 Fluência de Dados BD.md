---
tipo: caderno
data: 2026-11-03
materia: Fluência de Dados BD
bloco: Fluência de Dados
assuntos:
  - "Modelo Entidade-Relacionamento (MER)"
  - "Conceitos e Fundamentos de Modelo Relacional"
  - "Normalização"
  - "Modelagem e Mapeamento ER-relacional"
  - "Otimização (Tuning) em Banco de Dados"
  - "Modelagem Dimensional"
  - "OLAP e suas diferenças com OLTP"
  - "Cloud Computing (Computação em Nuvem)"
slot:
total: 50
acertos: 36
tempo_min:
erro_tipo: desconhecimento
banca:
origem: TEC (importado)
tec:
obs: "72% (36/50), somando as três disciplinas de TI do export (Banco de Dados 22/30, Ciência de Dados e IA 10/12, Redes 4/8); todos os tópicos casam com headings de P2 - Fluência de Dados BD. O pior é Cloud (4/8): os 4 erros são a fronteira IaaS × PaaS, quem administra o sistema operacional. Depois vem modelo relacional (7/12), que é 4,8% no VINTEUM, com chaves (UNIQUE × PRIMARY KEY) e características do relacional. Dimensional, OLAP, MER, normalização e tuning erraram 1 cada. Os 14 erros já estão em Erradas/ERRO Fluência de Dados BD (03/11). Nos itens CEBRASPE, palavra restritiva levou a marcar Certo e frase literal levou a marcar Errado."
---

## Erros a revisar

- Cloud Computing (Computação em Nuvem) — 4/8. IaaS: o cliente instala e administra o SO; PaaS: o provedor cuida da infraestrutura e do SO, o cliente fica com aplicações e dados.
- Conceitos e Fundamentos de Modelo Relacional — 7/12. UNIQUE aceita NULL e PRIMARY KEY não; características do relacional; NoSQL × relacional.
- Modelo Entidade-Relacionamento (MER) — 4/5. Entidade associativa.
- Normalização — 5/6. 3FN × FNBC × 4FN.
- Otimização (Tuning) em Banco de Dados — 4/5. Índice padrão é a B-tree; índice clusterizado.
- Modelagem Dimensional — 5/6. Floco de neve é normalizado e economiza disco.
- OLAP e suas diferenças com OLTP — 5/6. Drill down detalha, drill up resume; decomposição é slice/dice.
