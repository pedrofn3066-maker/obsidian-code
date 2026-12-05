# Instruções para o Claude Code: migrar o Valt de SEFAZ-RS para Auditor Fiscal da RFB

Data: 05/12/2026. Origem do material: Estratégia Concursos, objetivo "Auditor Fiscal da Receita Federal do Brasil (RFB)", todos os cursos marcados PRÉ-EDITAL (nenhum pós-edital). Banca esperada: FGV (o curso de Legislação Tributária Federal do Estratégia já se orienta pela FGV). Edital ainda não publicado.

## Regras que valem para tudo (não negociáveis)

1. Leia `CLAUDE.md` e `.agents/skills/absorver-pdf` antes de tudo. Siga a `cofre-tese-fichamento`-style de segurança do Pedro: proposta antes de gravar, aprovação dele, backup e diff antes de cada edição, caminhos de backup e diff informados na resposta.
2. NADA é gravado em nota de matéria, painel, plano ou capítulo sem o Pedro aprovar a proposta. Esta tarefa começa em modo proposta.
3. Atualize junto com cada mudança aprovada: Plano de Fechamento, painéis e Registro de Decisões.
4. Trechos literais com página. Uma fonte só vira "fichado" depois de leitura integral e conferência dos trechos literais.
5. Legislação de um concurso não se mistura com a de outro. SEFAZ-RS não é apagado: arquive pelo mesmo procedimento da Bahia (tag git `arquivo-sefaz-rs`), só depois de aprovado. A parte nacional da LTE (LC 87, LC 24, LC 160, LC 192, LC 105) já está no cofre e continua útil para a RFB (ICMS entra como noção, não como foco).
6. Respostas curtas. Delegue o trabalho braçal (conversão de PDF, extração) a scripts de `PY/`, sem ler PDFs inteiros no contexto.

## O que está em `_inbox_rfb/`

Cada pasta é o zip "Completo" (com solução e comentário) de um curso do Estratégia, já descompactado. Nome do arquivo = capítulo.

| Pasta | O que é | Lacuna que cobre no Valt |
| --- | --- | --- |
| `Legislacao-Tributaria-Federal` | 17 cap.: IPI, IR (IRPF, IRPJ, IRRF), ITR, IOF, CIDE, CSLL, PIS/COFINS | Valt só tem menções soltas; falta matéria própria |
| `Direito-Previdenciario` | 8 cap.: RGPS, segurados, empresa, salário de contribuição, custeio, crimes | Sem matéria no Valt |
| `Legislacao-Aduaneira` | 7 cap.: jurisdição, tributos, controle, infrações | Sem matéria no Valt |
| `Comercio-Internacional` | 13 cap.: Mercosul, integração, acordos OMC | Sem matéria no Valt |
| `Passo-Legislacao-Tributaria`, `Passo-Direito-Tributario`, `Passo-Direito-Previdenciario` | Passo Estratégico: resumo cobrado + simulados | Mapa de incidência e pontos mais cobrados |
| `Passo-Direito-Constitucional`, `Passo-Direito-Administrativo` | Passo Estratégico (inclui apêndice de jurisprudência) | Conferir partes não cobertas nas notas P1 |
| `Passo-Ingles` | Interpretação de texto, tempos verbais, expressões | Sem matéria no Valt |

Ainda NÃO baixado (pedir ao Pedro se precisar): Direito Tributário completo (Fábio Dutra), LTC/Reforma LC 227 (o cofre já tem), Administração Financeira, Compras, Economia, Estatística, Contabilidade, Auditoria, Fluência em Dados, Trilha Estratégica e Monitoria da RFB.

## Fase 1: diagnóstico (só leitura, entregar como proposta)

1. Para cada matéria da tabela, rode `python3 PY/indice-materia.py` nas notas existentes (P1 - Direito Constitucional, P1 - Direito Administrativo, P2 - Direito Tributário, P2 - Reforma Tributária) e compare a árvore de headings com o índice dos PDFs do Passo. Liste: tópico do Passo que não tem heading no cofre.
2. Converta os PDFs com o fluxo `/absorver-pdf` (`.vault-meta/pdf-md`), em lote, sem despejar o texto na conversa.
3. Entregue UMA proposta com: (a) matérias novas (`P2 - Legislação Tributária Federal`, `P2 - Direito Previdenciário`, `P2 - Legislação Aduaneira`, `P2 - Comércio Internacional`, `P1 - Língua Inglesa`), com frontmatter no padrão (`bloco`, `peso`, `pontos`, `prioridade`); (b) headings a acrescentar nas notas existentes; (c) pasta `RFB/` com painel e plano de ação no lugar de `SEFAZ RS/`; (d) ajuste de `CLAUDE.md`, `GEMINI.md` e da grade de `Painel/Slots (Grade Semanal).md` (nova tabela "RFB", banca FGV); (e) o que fica de fora e por quê.
4. Pesos por matéria: use o peso por incidência dos PDFs do Passo como hipótese, marcada como hipótese até sair o edital.

## Fase 2: inteligência de prova FGV (propor depois da Fase 1)

Objetivo: entender como a FGV cobra em carreiras fiscais e redirecionar o plano do dia.

1. Levantar concursos fiscais/tributários recentes organizados pela FGV (por exemplo, ISS e SEFAZ estaduais ou municipais com FGV) e baixar prova + gabarito oficiais em `Questoes/Provas/` (fonte: site da FGV e do PCI/Estratégia/TEC). Registrar a URL de cada prova.
2. Para cada prova: distribuição por matéria, tipo de item (letra da lei, jurisprudência, caso prático, assertivas combinadas), extensão do enunciado, armadilhas recorrentes. Gerar nota `Detalhes/RFB/Inteligência FGV.md` com tabela e trechos literais com página.
3. Alterar `PY/plano-dia.py` para propor, em vez de cadernos FCC, os cadernos de banca FGV no QuestFlow/Vinteum (`vinteumconcursos.com.br/questflow`), usando o filtro de banca. Mostrar o diff antes. Não remover a lógica FCC: criar chave de configuração `banca_alvo: FGV`.
4. Atualizar as skills `/aula`, `/revisao`, `/slot` apenas depois do diff aprovado (régua FCC para régua FGV está em `Detalhes/SEFAZ RS/`; criar equivalente em `Detalhes/RFB/`).

## Entrega esperada na primeira resposta

Uma proposta enxuta (tabela) com o que será criado/alterado, caminhos de backup e diff previstos, e perguntas abertas. Sem gravar nada.
