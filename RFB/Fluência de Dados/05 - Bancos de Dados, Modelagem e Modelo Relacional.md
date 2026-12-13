---
tipo: nota-tematica
concurso: RFB
banca: FGV
disciplina: Fluência de Dados
prioridade: media
status: fichado
fontes:
  - inbox/RFB/Fluencia-Dados/12. Bancos de dados.pdf
  - inbox/RFB/Fluencia-Dados/md/12. Bancos de dados.md
  - inbox/RFB/Fluencia-Dados/13. Modelagem de dados.pdf
  - inbox/RFB/Fluencia-Dados/md/13. Modelagem de dados.md
  - inbox/RFB/Fluencia-Dados/14. Bancos de dados relacionais.pdf
  - inbox/RFB/Fluencia-Dados/md/14. Bancos de dados relacionais.md
  - inbox/RFB/Fluencia-Dados/16. Principais SGBDs relacionais.pdf
  - inbox/RFB/Fluencia-Dados/md/16. Principais SGBDs relacionais.md
atualizado: 2026-12-13
---

# 05 - Bancos de Dados, Modelagem e Modelo Relacional

Ficha criada em **13/12/2026** a partir do curso do Estratégia RFB (4 PDFs, 501 p.). Leitura integral e distribuição pelo `/absorver-pdf`, com tabela aprovada antes de gravar.

## Pontes no cofre

- [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]]
- [[P2 - Fluência de Dados BD#- Conceitos e Fundamentos de Modelo Relacional;]]
- [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]]
- [[P2 - Fluência de Dados BD#- Normalização]]
- [[P2 - Fluência de Dados BD#- Transações (Locks, ACID, etc.)]]
- [[P2 - Fluência de Dados BD#- Arquitetura ANSI/SPARC (três esquemas)]], [[P2 - Fluência de Dados BD#- Conceitos e Fases de Projeto e Modelagem de Dados]], [[P2 - Fluência de Dados BD#- Administração de Banco de Dados (DBA) e do Administrador de Dados (DA)]], [[P2 - Fluência de Dados BD#- Catálogo e Dicionário de Dados]], [[P2 - Fluência de Dados BD#- Outros Tipos e Modelos de Bancos de Dados]] e [[P2 - Fluência de Dados BD#Os quatro modelos e quando usar cada um]] (callouts do PDF 12)
- [[P2 - Fluência de Dados BD#- Modelagem e Mapeamento ER-relacional]], [[P2 - Fluência de Dados BD#Notação IDEF1X]] e [[P2 - Fluência de Dados BD#- Visão (View), Triggers, Índices]] (PDFs 13 e 14)
- [[P2 - Fluência de Dados BD#Principais SGBDs: Oracle, PostgreSQL, MongoDB e Cassandra]] (PDF 16)

## Tópicos centrais (sumário da fonte)

- **PDF 12, Bancos de dados** (117 p.): Banco de Dados - Apresentação; Banco de Dados - Conceitos Básicos; Banco de Dados - Características de Banco de Dados; Banco de Dados - Transações de Banco de Dados; Banco de Dados - Principais Papéis (Roles); Banco de Dados - Arquitetura ANSI/SPARC (Três Esquemas); Banco de Dados - Projetos de Banco de Dados; Banco de Dados - Classificação de SGBDs; Banco de Dados - Mapa Mental; Banco de Dados - Resumo
- **PDF 13, Modelagem de dados** (144 p.): Modelagem Conceitual - Conceitos Básicos; Modelagem Conceitual - Modelo Entidade/Relacionamento (MER); Modelagem Conceitual - Entidade; Modelagem Conceitual - Tipos de Entidade; Modelagem Conceitual - Relacionamento; Modelagem Conceitual - Atributos; Modelagem Conceitual - Modelo Entidade - Relacionamento Estendido; Modelagem Conceitual - Notação Pé-de-Galinha (Crow's Foot); Modelagem Conceitual - Desafio Final; Modelagem Conceitual - Mapa Mental; Modelagem Conceitual - Resumo
- **PDF 14, Bancos de dados relacionais** (131 p.): Modelagem Relacional - Apresentação; Modelagem Relacional - Conceitos Básicos; Modelagem Relacional - Modelo Relacional; Modelagem Relacional - Relacionamentos; Modelagem Relacional - Relacionamentos Muitos-Para-Muitos (N:M); Modelagem Relacional - Relacionamentos Um-Para-Muitos (1:N); Modelagem Relacional - Relacionamentos Um-Para-Um (1:1); Modelagem Relacional - Modelagem Lógica - Tabelas (Relações); Modelagem Relacional - Visões (Views); Modelagem Relacional - Índices (Index); Modelagem Relacional - Regras de Codd; Modelagem Relacional - Notação IDEF1X
- **PDF 16, Principais SGBDs relacionais** (109 p.): Aviso Importante; Oracle; 1.3 PostgreSQL; MongoDB; Cassandra; Principais SGBDs - Resumo

## Padrão de cobrança da FGV

- RFB 2023: nenhuma direta.
- MER, mapeamento, normalização, ACID; SGBDs relacionais.
- PDF 12: **transações e ACID** dominam (18 das 40), em geral por cenário (qual letra o caso viola); depois ANSI/SPARC e independência (6) e fases de projeto (6). Fiscais: SEFAZ-BA 2022 (esquema × instância × abstração), SEFAZ-RJ 2008 (deadlock).
- PDFs 13 e 14: MER e cardinalidade por diagrama (15, várias com figura) e restrições e chaves do relacional (13). Fiscais: São José dos Campos 2024 (entidade associativa em Chen), SEFAZ-AM 2022 (índice clusterizado), SEFAZ-BA 2022 (restrições semânticas), SEFIN-RO 2017 (N:M e 1:N).

## Questões

- PDF 12: **40 questões FGV** distribuídas em 13/12/2026 (antes estimadas em 41) numeradas no texto (contagem automática por `(FGV/` e pelo bloco `Questão/<id>/<ano>/FGV`, sem repetir; conferir na leitura)
- PDF 13: **16 questões FGV** distribuídas em 13/12/2026 numeradas no texto (contagem automática por `(FGV/` e pelo bloco `Questão/<id>/<ano>/FGV`, sem repetir; conferir na leitura)
- PDF 14: **20 questões FGV** distribuídas em 13/12/2026 (a SEFAZ-BA 2022 repete a do PDF 12; contada uma vez) numeradas no texto (contagem automática por `(FGV/` e pelo bloco `Questão/<id>/<ano>/FGV`, sem repetir; conferir na leitura)
- PDF 16: **5 questões FGV** distribuídas em 13/12/2026 numeradas no texto (contagem automática por `(FGV/` e pelo bloco `Questão/<id>/<ano>/FGV`, sem repetir; conferir na leitura)
- Distribuídas em 13/12/2026: **81 FGV** (PDF 12: 40; PDF 13: 16; PDF 14: 20, uma repetida do PDF 12; PDF 16: 5); a estimativa era 82. Na leitura, levar as FGV para o callout *Cobrado em prova* do heading de destino, como nas outras disciplinas.

## Pendências

- **Lote 1 (PDF 12) gravado em 13/12/2026:** a teoria já estava no Bloco A da `P2 - Fluência de Dados BD`; entraram complementos (esquema × instância, serializável × isolamento, durabilidade por redundância, quadro AD × DBA), 2 lupas e os callouts das 40 FGV em 8 headings. SEFAZ-RJ 2008 marcada ⚠️ (o cenário é mais conflito de bloqueio que deadlock).
- **Lote 2 (PDFs 13 e 14) gravado em 13/12/2026:** complementos no Bloco B (relação formal e restrições semânticas, com lupa; mapeamento 1:1; Chen e especialização), `### Notação IDEF1X` novo e os callouts das 35 FGV novas. Seis questões do PDF 13 têm as alternativas em imagem: descritas pelo comentário do PDF; a de São José dos Campos ficou com ⚠️.
- **Lote 3 (PDF 16) gravado em 13/12/2026:** `### Principais SGBDs: Oracle, PostgreSQL, MongoDB e Cassandra` novo, com 5 FGV (MongoDB e SYNONYM do Oracle). Ficaram de fora as listas de tipos e utilitários do PostgreSQL e a segurança do MongoDB (nenhuma FGV). Ficha `fichado`. Sem texto literal (não há dispositivo legal).
