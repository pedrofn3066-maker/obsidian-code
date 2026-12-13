---
tipo: painel
concurso: RFB
cargo: Auditor-Fiscal da Receita Federal do Brasil (AFRFB)
banca: FGV
status: pré-edital
foco-desde: 2026-12-05
atualizado: 2026-12-07
---

# RFB — Painel

Painel de entrada para o concurso de **Auditor-Fiscal da Receita Federal (banca FGV)**. O foco anterior, SEFAZ-RS (FCC), está guardado na tag `arquivo-sefaz-rs` do git. A base de trabalho é a prova da FGV de 2023, até o edital de 2026 sair.

Siga o [[Plano de ação RFB]] na ordem. Decisões estruturais em [[Registro de Decisões]].

> [!todo] Próximas ações do plano
> ```tasks
> not done
> path includes RFB/Plano de ação
> hide backlink
> limit 6
> ```

## 1. O que se sabe

| Item | Situação | Fonte |
| --- | --- | --- |
| Banca | **FGV**, contratada por dispensa de licitação (Termo de Dispensa nº 9/2026, 23/11/2026). O edital depende da assinatura do contrato | [Folha Dirigida](https://folha.qconcursos.com/n/concurso-receita-federal-2026-banca-definida), [Estratégia](https://www.estrategiaconcursos.com.br/blog/concurso-receita-federal-banca-fgv/amp/) |
| Vagas | 146 autorizadas: **30 de auditor-fiscal** e 116 de analista-tributário (Portaria MGI nº 5.505, de 03/07/2026) | [Folha Dirigida](https://folha.qconcursos.com/n/concurso-receita-federal-2026-autorizacao) |
| Edital | **Não saiu.** Previsões divergem entre dezembro de 2026 e o início de janeiro de 2027 | [Folha Dirigida](https://folha.qconcursos.com/n/concurso-receita-federal-2026-prazos) |
| Último concurso | Edital 01/2022, FGV, provas em 19/03/2023: 140 objetivas (80 de manhã e 60 à tarde) e 2 discursivas | [página da FGV](https://conhecimento.fgv.br/concursos/rfb22) |
| Peso dos itens (2023) | Segundo o Gran Cursos, todos valeram 1 ponto. **Não conferido no edital** | [Gran Cursos](https://blog.grancursosonline.com.br/concurso-receita-federal-prova-objetiva/amp/) |

As provas de 2023, o gabarito e o resultado estão em `inbox/RFB/provas-fgv/`. A análise de estilo da FGV (`inbox/RFB/Inteligencia-FGV-AFRFB.md`) é rascunho e vira `Detalhes/RFB/Inteligência FGV.md` na Fase 2, depois de conferida.

## 2. Matriz de cobertura

Questões da prova de 2023 por disciplina e a nota do cofre que cobre cada uma. O `pontos` do frontmatter de cada nota é esse número (hipótese até o edital).

### Módulo I, manhã (80 questões)

| Disciplina | Questões | Nota principal | Situação |
| --- | ---: | --- | --- |
| Língua Portuguesa | 10 | [[P1 - Língua Portuguesa]] (+ `RFB/Língua Portuguesa/`) | existe (base FCC em recalibração FGV); **5/10 fichas fichadas** (fichas 01 a 05 em 12/12/2026: Interpretação/Tipologia 58 FGV, Semântica/Figuras/Tautologias 75 FGV, Conectivos/Coesão/Reescritura 97 FGV, Pronomes/Verbos/Vozes 101 FGV e Pontuação 26 FGV) |
| Língua Inglesa | 8 | [[P1 - Língua Inglesa]] (+ `RFB/Língua Inglesa/`) | ✅ **escrita**: 7/7 fichas fichadas (53 `###`); 8/8 questões de 2023 vinculadas |
| Raciocínio Lógico-Matemático | 8 | [[P1 - Raciocínio Lógico]] (+ `RFB/Raciocínio Lógico-Matemático/`) | existe; 10 fichas criadas em 13/12/2026 (`nao-lido`, a 02 `parcial`) |
| Estatística | 6 | [[P1 - Estatística]] (+ [[P2 - Estatística Aplicada]] e `RFB/Estatística/`) | existe; 10 fichas criadas em 13/12/2026 (`nao-lido`) |
| Economia e Finanças Públicas | 6 | [[P1 - Micro e Finanças Públicas]] (+ [[P1 - Macro Economia]], [[P2 - Finanças Públicas]] e `RFB/Economia e Finanças Públicas/`) | existe; 10 fichas temáticas RFB/FGV criadas (`nao-lido`, destacando 6 prioridades de lacunas e foco RFB 2026) |
| Administração Geral | 8 | [[P1 - Administração Geral]] (+ `RFB/Administração Geral/`) | existe; **5/10 fichas fichadas** em 07/12/2026 (fichas 01, 02, 07, 09 e 10: Teorias, Planejamento/Ferramentas/APO, Organização/Direção/Motivação e Desempenho/Competências); restam Controle, Clima, Gestão de Pessoas, Grupos e Bloco E (sem aula dedicada para PMBOK, Gestão do Conhecimento e Processo Decisório) |
| Administração Pública | 8 | [[P1 - Administração e Governança Pública]] (+ `RFB/Administração Pública/`) | **7/7 fichas fichadas** em 08/12/2026 (Blocos A e C escritos; Bloco B, políticas públicas, ainda vazio); lacuna de pacote em Políticas Públicas/Kingdon, Estado-rede, accountability dialógica (Q48) e novo serviço público (Q50) |
| Auditoria | 8 | [[P1 - Auditoria]] (+ `RFB/Auditoria/`) | existe; **6/12 fichas fichadas** (ficha 11, Bloco A, em 09/12/2026; fichas 01, NBC TA 450 e 330, 02, NBC TA 610 e 620, 03, gestão de risco de fraude e compliance, 04, NBC TA 550 e 580, e 05, NBC TA 501, em 11/12/2026); lacunas reais fechadas |
| Contabilidade Geral e Pública | 8 | [[P1 - Contabilidade Geral]] (+ [[P2 - CASP]], [[P2 - Contabilidade Avançada e de Custos]], `RFB/Contabilidade Geral/` e `RFB/Contabilidade Pública/`) | existe; 12 fichas em `RFB/Contabilidade Geral/` e 10 fichas em `RFB/Contabilidade Pública/` (`nao-lido`, destacando lacunas do MOC, NBC TSP 30–33, DVP/DMPL/Notas e PCO/LRF) |
| Fluência de Dados | 10 | [[P2 - Tecnologia da Informação]] (+ notas de Fluência de Dados e `RFB/Fluência de Dados/`) | existe; 11 fichas criadas em 13/12/2026, 8 `fichado` (Segurança, malwares e classificação; Nuvem; Python e R; Bancos de dados e modelagem; SQL; ETL, BI/DW, Mineração e Big Data; NoSQL; Ciência de Dados, IA e ML); as 10 questões de 2023 com o ponto na nota (Q76, de R, fechada em 13/12); Big Data (PDF 19) e nuvem para Big Data (PDF 21) gravados em 13/12 |

### Módulo II, tarde (60 questões + 2 discursivas)

| Disciplina | Questões | Nota principal | Situação |
| --- | ---: | --- | --- |
| Direito Administrativo | 8 | [[P1 - Direito Administrativo]] (+ `RFB/Direito Administrativo/`) | ✅ **12/12 fichas fichadas** (fichas 01 a 05 em 11/12/2026; fichas 06 a 12 em 12/12/2026: Licitações, Contratos, Princípios, Controle e Responsabilidade Civil, Processo Administrativo Federal com Decisão Coordenada e Tema 1410/STJ, LAI com 62 FGV e LGPD com 23 FGV novas; sem aula dedicada no pacote para PPP e LINDB) |
| Direito Constitucional | 8 | [[P1 - Direito Constitucional]] (+ `RFB/Direito Constitucional/`) | existe; **4/12 fichas fichadas** (ficha 01, Poder Executivo, 9 `###`, e ficha 02, Defesa do Estado, 10 `###`, com a EC 142/2026 no art. 144, em 08/12/2026; ficha 03, Ordem Econômica e Financeira, 10 `###`, e ficha 04, Ordem Social e ADCT, 17 `###` no Constitucional e 2 no Previdenciário, em 11/12/2026); as demais `nao-lido`, com prioridades que reforçam Controle e Finanças/STN com EC 132) |
| Direito Previdenciário | 8 | [[P2 - Direito Previdenciário]] (+ `RFB/Direito Previdenciário/`) | ✅ **escrita**: 8/8 fichas fichadas (58 `###`); 8/8 questões de 2023 cobertas |
| Direito Tributário | 10 | [[P2 - Direito Tributário]] (+ [[P2 - Reforma Tributária]], `RFB/Direito Tributário/` e `RFB/Reforma Tributária/`) | existe; crimes contra a ordem tributária em [[P1 - Penal]]; 12 fichas em `RFB/Direito Tributário/` (12/12 `fichado` em 07/12/2026; 8 delas em lote, com jurisprudência e questões automáticas a curar) e 5 fichas em `RFB/Reforma Tributária/` (`nao-lido`, cobrindo lacunas de Regimes Aduaneiros Especiais/ZPE e Imposto Seletivo) |
| Legislação Tributária | 8 | [[P2 - Legislação Tributária Federal]] (+ `RFB/Legislação Tributária Federal/`) | ✅ **escrita**: 10/10 fichas fichadas (188 `###`); restam pendências de fonte oficial |
| Comércio Internacional | 8 | [[P2 - Comércio Internacional]] (+ `RFB/Comércio Internacional/`) | ✅ **escrita**: 12/12 fichas fichadas (95 `###`; cap. 5 ausente na origem) |
| Legislação Aduaneira | 10 | [[P2 - Legislação Aduaneira]] (+ `RFB/Legislação Aduaneira/`) | ✅ **escrita**: 7/7 fichas fichadas (128 `###`); restam pendências de fonte oficial |
| Discursivas (2 questões) | 2 | `RFB/Discursivas/` (+ `Questoes/Discursivas/` histórico) | 5 fichas temáticas RFB/FGV criadas (`nao-lido`, prioridade alta; inclui 7 rodadas atualizadas para 2026) |

Das 5 notas que nasceram em esqueleto (42 de 140 questões, 30%), todas as 5 estão escritas: em 06/12/2026 Legislação Tributária Federal, Aduaneira e Comércio Internacional (26 questões), e em 07/12/2026 Direito Previdenciário (8/8 fichas) e Língua Inglesa (7/7 fichas). O que falta, na ordem, está em [[Plano de ação RFB#O que falta (situação em 11/12/2026)|Plano de ação RFB#O que falta]].

**Fora da RFB** (`prioridade: complementar`, nada apagado): [[P1 - Direito Civil]], [[P1 - Direito Empresarial]], [[P1 - Penal]] (exceto crimes tributários), [[P1 - Direito Financeiro]] e [[P2 - Matemática Financeira]] (juros compostos apareceram em RLM). Os valores antigos do RS ficaram no frontmatter como `pontos_rs`, `peso_rs` e `prioridade_rs`.

## 3. Quando o edital sair

1. Trocar os `pontos` pelas quantidades oficiais e conferir o peso de cada módulo.
2. Ajustar os headings das notas em esqueleto ao conteúdo programático.
3. Rever o que ficou como complementar.
