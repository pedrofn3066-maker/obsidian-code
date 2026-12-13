---
tipo: nota-tematica
concurso: RFB
banca: FGV
disciplina: Fluência de Dados
prioridade: alta
status: fichado
fontes:
  - inbox/RFB/Fluencia-Dados/26. Processamento de linguagem natur.pdf
  - inbox/RFB/Fluencia-Dados/md/26. Processamento de linguagem natur.md
atualizado: 2026-12-13
---

# 10 - Processamento de Linguagem Natural

Ficha criada em **13/12/2026** a partir do curso do Estratégia RFB (1 PDF, 121 p.). Leitura integral e distribuição pelo `/absorver-pdf`, com tabela aprovada antes de gravar.

## Pontes no cofre

- [[P2 - Fluência de Dados CD#Processamento de Linguagem Natural e LLMs]] (LLMs, embeddings e Transformer, já existentes)
- [[P2 - Fluência de Dados CD#Conceitos básicos, níveis de análise e sumarização]] (fecha o lastro da Q75/AFRFB 2023)
- [[P2 - Fluência de Dados CD#Pré-processamento, POS Tagging e NER]]
- [[P2 - Fluência de Dados CD#Representação de texto: Semântica Vetorial, BoW, TF-IDF e N-Gramas]]
- [[P2 - Fluência de Dados CD#Embeddings (Word2Vec, GloVe, BERT), RAG e Dimensionalidade]]
- [[P2 - Fluência de Dados CD#Tarefas clássicas: Classificação, Análise de Sentimentos e Modelagem de Tópicos]]
- [[P2 - Fluência de Dados CD#Índice de Jaccard (similaridade entre conjuntos)]] (complemento + FGV SEFAZ-AM 2022)
- [[P2 - Fluência de Dados CD#Mineração de Texto (Text Mining)]] (tabela base de tokenização/stopwords/stemming/lematização)

## Tópicos centrais (sumário da fonte)

- **PDF 26, Processamento de linguagem natur** (121 p.): PLN - Apresentação; PLN - Orientações de Estudo; PLN - Processamento de Linguagem Natural; PLN - Resumo

## Padrão de cobrança da FGV

- RFB 2023: Q75 (conceito de PLN: compreensão, geração, voz e assistentes — fechada em 13/12/2026) e ATRFB 2023 (Análise Semântica para resolver ambiguidades em chatbots).
- O núcleo mais cobrado é **pré-processamento** (tokenização, stemming × lematização, POS, NER, parsing) e **embeddings / RAG** (Word2Vec e GloVe estáticos × BERT/GPT contextuais; caching; maldição da dimensionalidade; RAG contra alucinações).
- Em tópicos e sequências, a FGV cobra a **ordem de Markov `N−1`** (trigrama = 2ª ordem), **submatriz TF-IDF** (TCU 2022), **LDA** (distribuição dupla de probabilidades) e **NMF** (interpretabilidade não negativa).
- Fiscais e controle: AFRFB 2023, ATRFB 2023, SEFAZ-AM 2022 (Jaccard), CAGE-RS 2025, STN 2024, CVM 2024 (2), TCU 2022 (3), CGU 2022, TCE-PI 2025 (2), TCE-PA 2024 (2), TCE-GO 2024, TCE-ES 2023.

## Questões

- PDF 26: 31 questões FGV únicas (1 no corpo na p. 59–60 + 30 na seção 26.5, descontada a Q31 que repete a Q22 do TCU 2022).
- **31 FGV** distribuídas em 13/12/2026 nos callouts *Cobrado em prova* dos 5 `###` novos + `## Índice de Jaccard` (6 conceitos/análise/sumarização, 6 pré-processamento/POS/NER, 3 representação/TF-IDF/n-gramas, 11 embeddings/RNN/RAG/dimensionalidade, 4 tarefas clássicas/tópicos, 1 Jaccard).

## Pendências

- ⚠️ Gralha na p. 37 do PDF (fórmula de Jaccard impressa como `|A ∩ B| / |A ∩ B|`); a forma correta `|A ∩ B| / |A ∪ B|` consta da nota e da Q26 (p. 116).
- Sem texto literal: conteúdo puramente técnico/doutrinário, sem dispositivo legal.
