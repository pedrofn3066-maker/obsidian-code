---
tipo: nota-tematica
concurso: RFB
banca: FGV
disciplina: Fluência de Dados
prioridade: alta
status: fichado
fontes:
  - inbox/RFB/Fluencia-Dados/17. Transformação de dados- ETL, Bus.pdf
  - inbox/RFB/Fluencia-Dados/md/17. Transformação de dados- ETL, Bus.md
  - inbox/RFB/Fluencia-Dados/18. Análise de Dados- conceitos de a.pdf
  - inbox/RFB/Fluencia-Dados/md/18. Análise de Dados- conceitos de a.md
  - inbox/RFB/Fluencia-Dados/19. Big Data- Big Data em relação a.pdf
  - inbox/RFB/Fluencia-Dados/md/19. Big Data- Big Data em relação a.md
atualizado: 2026-12-13
---

# 07 - ETL, Análise de Dados e Big Data

Ficha criada em **13/12/2026** a partir do curso do Estratégia RFB (3 PDFs, 391 p.). Leitura integral e distribuição pelo `/absorver-pdf`, com tabela aprovada antes de gravar.

## Pontes no cofre

- [[P2 - Fluência de Dados BD#- ETL (Extração, Transformação e Carga)]]
- [[P2 - Fluência de Dados BD#ETL × ELT e staging area]]
- [[P2 - Fluência de Dados BD#Componentes, capacidades e práticas de BI]]
- [[P2 - Fluência de Dados BD#Tipos de DW e Data Mart, Kimball × Inmon]]
- [[P2 - Fluência de Dados BD#Data Lake, Lakehouse e Data Mesh]]
- [[P2 - Fluência de Dados CD#Data Mining: fases do KDD (Knowledge Discovery in Databases)]], [[P2 - Fluência de Dados CD#CRISP-DM: as seis fases]], [[P2 - Fluência de Dados CD#Regras de Associação: Apriori e FP-Growth]] e [[P2 - Fluência de Dados CD#Clusterização: K-Means, DBSCAN e SOM]] (callouts e complementos do PDF 18)
- [[P2 - Fluência de Dados BD#- Big Data]] (5 `###` novos do PDF 19: Definições, tipos de dados e os Vs; Pipeline de dados; Componentes da arquitetura de Big Data; Evolução do armazenamento; Big Data Analytics, BI e perfis)
- [[P2 - Fluência de Dados BD#- Definições e Funções de Data Warehouse e Data Mart]]
- [[P2 - Fluência de Dados CD#- Análise Exploratória de Dados (AED) — variáveis qualitativas e quantitativas]]

## Tópicos centrais (sumário da fonte)

- **PDF 17, Transformação de dados- ETL, Bus** (174 p.): BI e DW - Apresentação; BI e DW - Business Intelligence - Conceitos Básicos; BI e DW - Business Intelligence - Tipos de Análise; BI e DW - Business Intelligence - Capacidades de Business Intelligence; BI e DW - Business Intelligence - Arquitetura de Business Intelligence; BI e DW - Business Intelligence - Processo de Business Intelligence; BI e DW - Armazenamento de Dados - Conceitos Básicos; BI e DW - Armazenamento de Dados - Data Warehouse e Data Mart; BI e DW - Armazenamento de Dados - Data Lake; BI e DW - Armazenamento de Dados - Data Lakehouse; 1.11 BI e DW - Armazenamento de Dados - Data Mesh; BI e DW - Resumo
- **PDF 18, Análise de Dados- conceitos de a** (126 p.): Fundamentos de Mineração de Dados - Apresentação; Fundamentos de Mineração de Dados - Conceitos Básicos; Fundamentos de Mineração de Dados - Tipos de Análise; Conhecimento; Fundamentos de Mineração de Dados - Mineração de Texto (Text Mining); Fundamentos de Mineração de Dados - Técnicas e Tarefas; Fundamentos de Mineração de Dados - CRISP-DM; Fundamentos de Mineração de Dados - Resumo
- **PDF 19, Big Data- Big Data em relação a** (91 p.): Noções de Big Data - Apresentação; Noções de Big Data - Conceitos Básicos; Noções de Big Data - Tipos de Dados; Noções de Big Data - Premissas; Noções de Big Data - Pipeline de Dados; Noções de Big Data - Arquitetura de Big Data; Noções de Big Data - Armazenamento de Dados; Noções de Big Data - Big Data Analytics; Noções de Big Data - Principais Papeis; Noções de Big Data - Mapa Mental; Noções de Big Data - Resumo

## Padrão de cobrança da FGV

- RFB 2023: Q74 (Big Data na nuvem), fechada em 13/12/2026 com o PDF 21 (ficha 02).
- PDF 19: o forte é **qual V o cenário descreve** (12 das 25 FGV) e as características do banco Big Data (esquema dinâmico, escalável); fiscais: SEFAZ-AM 2022 (3 Vs; Lambda × Kappa) e SEFAZ-RS 2025 (arquiteto de soluções).
- PDF 17: ETL × ELT e staging area (18 FGV) e características e tipos do DW (19 FGV) dominam; a FGV troca as descrições de ETL e ELT e as propriedades do Inmon. Fiscais: SEFAZ-AM 2022, SEFAZ-PR 2025, SMF Cuiabá 2024, São José dos Campos 2024 (Auditor Tributário) e RFB 2023 (Analista-Tributário: análise prescritiva).
- PDF 18: regras de associação (suporte, confiança, Apriori) e CRISP-DM; fiscais: SEFAZ-AM 2022 (3), SMF Cuiabá 2024, Rio 2023 (Fiscal de Rendas), SEFAZ-ES 2021, Nova Iguaçu 2024.

## Questões

- PDF 17: 57 questões FGV numeradas no texto (contagem automática por `(FGV/` e pelo bloco `Questão/<id>/<ano>/FGV`, sem repetir; conferir na leitura)
- PDF 18: 26 questões FGV numeradas no texto (contagem automática por `(FGV/` e pelo bloco `Questão/<id>/<ano>/FGV`, sem repetir; conferir na leitura)
- PDF 19: 25 questões FGV numeradas no texto (contagem automática por `(FGV/` e pelo bloco `Questão/<id>/<ano>/FGV`, sem repetir; conferir na leitura)
- Distribuídas em 13/12/2026: **107 FGV únicas** (PDF 19: 25, com 3 repetidas no PDF; PDF 17: 57; PDF 18: 25, sem a EBSERH 2025 repetida do PDF 17).

## Pendências

- **Lote 1 (PDF 19, Big Data) gravado em 13/12/2026:** 25 FGV únicas (3 repetidas no PDF), 1 lupa. ⚠️ CGM-BH 2024 (pipeline, gab. B) e Nova Iguaçu 2024 (volatilidade) com comentário divergente; vale o gabarito oficial.
- **Lote 2 (PDFs 17 e 18) gravado em 13/12/2026:** 4 `###` novos na `P2 - Fluência de Dados BD` (BI; tipos de DW e Kimball × Inmon; Data Lake, Lakehouse e Mesh; ETL × ELT) com 3 lupas, callout no OLAP, e complementos e callouts em 5 headings da `P2 - Fluência de Dados CD` (KDD, CRISP-DM, associação, clusterização, outliers). Niterói 2018 (confiança 0,5): tabela em imagem, conta não refeita. Sem texto literal (não há dispositivo legal).
