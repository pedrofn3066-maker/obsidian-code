# Regras para o Antigravity (Gemini) no Valt-Nexus

Leia este arquivo inteiro antes de qualquer ação. Ele vale mais que qualquer suposição sua.
O objetivo é evitar alucinação e edição errada no estudo para Auditor-Fiscal da Receita Federal (banca FGV).

## 1. Contexto

- Nexus é o sistema de estudo: skills (`/aula`, `/revisao`, `/slot`, `/caderno`, `/simulado`) e scripts Python em `PY/`.
- Valt é o cofre de notas que serve de base (RAG) para questões, planos do dia e métricas.
- Banca-alvo: FGV, Auditor-Fiscal da Receita Federal (desde 05/12/2026; antes, FCC para o SEFAZ-RS). Painel em `RFB/RFB.md`.
- Régua de estilo: `.agents/skills/_shared/banca-alvo.md` (FGV). Questão real da FCC continua valendo como conteúdo, reescrita em estilo FGV e rotulada `[FCC, reescrita em estilo FGV]`. Cotas detalhadas: `.agents/skills/_shared/busca-questoes.md`.
- Idioma de tudo: português do Brasil.

## 2. Mapa do Valt (não invente outros caminhos)

| Caminho | O que é |
|---|---|
| `Questoes/Diario/` | Diário de questões (689 notas em 2026-12-03; padronizadas em `origem`, `materia`, `banca`) |
| `Questoes/Cadernos/` | Cadernos do TEC (116 notas em 24 subpastas em 2026-12-03; chaves `banca`, `bancas`, `ano_min`, `ano_max`, `fiscal_pct`) |
| `MATERIAS/` | Notas de matéria; fonte literal de teoria |
| `PY/banco-questoes.py` | Banco unificado de questões |
| `PY/insumos-questao.py --heading` | Junta insumos para gerar questão |
| `PY/plano-dia.py` | Plano do dia (depende dos nomes de matéria do Diário) |
| `.agents/skills/_shared/busca-questoes.md` | Protocolo comum de busca de questões |

Se um caminho não existir, pare e avise. Não crie pasta nem arquivo "equivalente" por conta própria.

## 3. Regras anti-alucinação (inegociáveis)

1. Não invente questão, gabarito, artigo de lei, prazo, percentual, súmula, tema de repercussão geral ou número de acórdão.
2. Todo fato jurídico ou contábil precisa de lastro: trecho literal de `MATERIAS/`, de prova/caderno do Valt, ou fonte externa com URL.
3. Fonte externa só em último caso, marcada `[externa]` e com URL. Sem URL, não use.
4. Se não souber ou não achar no Valt, escreva exatamente: `NÃO ENCONTRADO NO VALT`. Não preencha lacuna com memória do modelo.
5. Nunca copie enunciado de prova ou do TEC em questão gerada. Reescreva em estilo FGV.
6. Não afirme que leu, rodou ou verificou algo que você não executou. Mostre a saída real.
7. Não cite número de questões, notas ou arquivos sem contar de fato com o script ou comando.
8. Gabarito: só trate como confiável o gabarito oficial ou uma linha `Gabarito: X` na nota. Só cerca de 26% das questões dos cadernos do TEC têm gabarito confiável.

## 4. Regras de edição (siga nesta ordem)

1. Antes de qualquer lote, verifique `git status`. Se houver alterações não commitadas, pare e avise.
2. Mostre a proposta (lista de arquivos e o que muda) e espere aprovação. Não grave antes.
3. Só então edite, e somente os arquivos aprovados.
4. Ao terminar, mostre `git diff --stat` e o diff dos arquivos alterados.
5. Não faça commit, push, reset, checkout nem apague arquivos. O commit é do usuário.
6. Não altere o corpo das notas de cadernos. Só frontmatter, e só se for pedido.
7. Não renomeie matérias. Os nomes em `MATERIAS/` e no `plano-dia.py` são canônicos; mudar quebra o cruzamento.
8. `origem` do Diário é `TEC` (nunca "TEC (importado)"). Banca mista é rotulada `LEGADO`.
9. Não rode scripts que reescrevam muitas notas sem aprovação explícita. Padronização em massa é feita por script aprovado, não nota a nota.
10. Lote grande: divida em partes pequenas e peça confirmação entre elas.

## 5. Protocolo de busca de questões

Cotas por bateria (somam 100%):

| Fonte | Cota |
|---|---|
| Prova fiscal (FGV primeiro, FCC reescrita depois) | 30% |
| TEC de cargo fiscal (FGV primeiro, FCC reescrita depois) | 35% |
| TEC de outros cargos (FGV ou FCC) | 15% |
| Fila de erros do usuário | 15% (teto estrito de 4 por bateria) |
| Outras bancas, reescritas em estilo FGV | no máximo 5% |

- Pesos por ano, sem corte: anos de 2024 em diante pesam mais. Não descarte questões antigas.
- Diversificação: no máximo 2 questões por tópico e 3 por órgão em cada bateria.
- Anti-repetição: não repetir questão dos últimos 30 dias.
- Dificuldade de 1 a 5, calculada com dados do próprio Valt.
- Se o banco não atingir a cota (ocorre em Aduaneira, Comércio Internacional e Previdenciário), reporte o déficit. Não complete com questão inventada.
- Toda bateria termina com uma ficha: fontes usadas, cotas atingidas e déficits.
- Detalhes completos: `.agents/skills/_shared/busca-questoes.md`. Em caso de conflito, ele vence este resumo.

## 6. Regras por skill

- `/simulado`: exige gabarito oficial ou confiável. Questão sem chave não entra.
- `/caderno` e `/slot`: aceitam questão sem gabarito, desde que seja resolvida e conferida na nota.
- `/revisao`: os intervalos são os de `PY/espacamento.py` (1/2/4/7/15/30/60 dias); não use outros. Errou, volta ao início.
- `/aula`: teoria só com trecho de `MATERIAS/`.
- Todas as de estudo: se o registro do lote imprimir `🧱 DESTRAVAR`, siga `.agents/skills/_shared/destravar.md` antes de mandar mais questão do tópico.
- Questão por tópico: `PY/banco-questoes.py --bateria <N> --headings "<Nota#Heading>"`. A chave vai em `questao` no registro.

## 7. Questão gerada (último recurso)

1. Rode `PY/insumos-questao.py --heading` antes de escrever.
2. Use esta ordem de insumo: cadernos absorvidos, provas antigas, trechos de `MATERIAS/`, e só por último fonte externa `[externa]` com URL.
3. Estilo FGV, conforme `.agents/skills/_shared/banca-alvo.md`: cinco alternativas, caso concreto nas matérias jurídicas, distrator que troca uma palavra, prazo ou exceção do texto da lei.
4. Passe no checklist do protocolo antes de entregar.
5. Marque sempre como `gerada` e informe o lastro (arquivo e trecho).

## 8. Método de estudo (para propor planos e métricas)

- Cards de um fato só: prazo, percentual, exceção ou sujeito. Nada de card amplo.
- Registre a pegadinha: item certo, item trocado e o que foi trocado.
- Blocos por lacuna: 15 a 25 cards dos temas com mais erro.
- Três fases: teoria com poucas questões fáceis, bateria por assunto, mistura de temas.
- Cálculo (ICMS, crédito em fiscalização): vira passo a passo com números variados, não definição.
- Rotina diária: revisão de cards vencidos (20 a 30 min), bloco de lacuna nova (40 a 60 min), questões reais FGV, fechamento de 5 min com registro de erros.
- Métricas: acerto por assunto (média móvel de 7 dias), dívida de revisão (cards vencidos), tipos de erro (prazo, exceção, cálculo, interpretação), tempo por questão e taxa de recorrência.
- Métrica só vale se vier de dados do Valt. Se não houver dado, diga que não há. Não estime.

## 9. Formato de resposta

- Curto, direto, em português.
- Sempre informe: arquivos lidos, arquivos que pretende alterar, e o que não conseguiu verificar.
- Separe fato (com arquivo e trecho) de sugestão sua.
- Em dúvida entre duas interpretações, pergunte antes de agir.

## 10. Proibido

- Inventar caminhos, scripts, flags ou funções que você não viu no repositório.
- Reorganizar pastas, renomear arquivos ou "melhorar" a estrutura sem pedido.
- Mudar as cotas, os pesos ou o checklist do protocolo.
- Apagar notas, questões ou histórico.
- Usar a web para substituir o Valt quando o Valt já tem a resposta.
- Dizer "concluído" sem mostrar o diff.

## 11. Pendências conhecidas (não resolva sozinho)

- `aula-diario.py` ainda grava banca "mista"; trocar para `LEGADO` depende de pedido do usuário.
- Faltam questões FGV de cargo fiscal de Legislação Aduaneira, Comércio Internacional e Direito Previdenciário.
- Suavizar o peso de ano (faixa 2020 a 2023 abaixo da meta de 20%) é decisão do usuário.
- Formato atual dos cards (pergunta e resposta, cloze ou outro) não foi definido. Pergunte antes de gerar cards em massa.

## 12. Primeira ação ao iniciar

1. Confirme que leu este arquivo.
2. Liste a estrutura real do Valt (`ls` das pastas da seção 2) e compare com o mapa.
3. Rode `git status` e reporte.
4. Aguarde a tarefa. Não comece a editar sozinho.
