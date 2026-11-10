---
tipo: pontos-tec
data: 2026-11-10
idCaderno: 108373171
caderno: "Resolvidas: C04.TINFO [CD] (Ninja) - Guruja"
materia: Fluência de Dados CD
banca: misto (CEBRASPE 12, FGV 8, FCC 4)
questoes: 24
nota_caderno: "[[Questoes/Cadernos/Fluência de Dados CD/2026-11-10 Resolvidas- C04.TINFO -CD- (Ninja) - Guruja]]"
---
# Pontos cobrados — Resolvidas: C04.TINFO [CD] (Ninja) - Guruja (10/11/2026)

Extraídos do caderno 108373171 pela `/absorver-caderno`. Não há texto de questão do TEC: só o ponto, em palavras do cofre, e o `#idQuestao` para achar a questão de novo no TEC. O caderno estava **todo sem resposta** quando foi baixado. Lastro = `MATERIAS/P2 - Fluência de Dados CD.md:linha` (linhas de 10/11/2026). Os mini-itens saem em estilo FCC, qualquer que seja a banca da questão.

O script não leu o gabarito de 11 questões. Em 8 delas (#3324060, #3324058, #3340934, #3343511, #3104377, #3076779, #2208942, #3600987) o gabarito foi tirado do texto do comentário do TEC, que o declara. Ficaram de fora #2876500, #3603104 e #3436756, porque não têm gabarito nem comentário.

| # | Heading | Ponto cobrado | Detalhe que a banca troca | Vezes | Pedro | Ref. TEC | Lastro |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | não está no cofre (ponte: [[P1 - Direito Administrativo#LGPD — Direitos do titular (arts. 17 a 22)]], art. 20; viés de automação em [[P2 - Fluência de Dados CD#Discriminação algorítmica e viés]]) | Governança de IA em decisão automatizada: decisões **explicáveis e auditáveis**. Isso significa documentar modelo e dados (model card, variáveis, limitações), manter logs e explicar para o auditor e para o contribuinte afetado | caixa-preta por segredo; publicar o código-fonte como se bastasse; só acurácia histórica; explicação só pela TI; sanções, centralizar ou proibir o uso | 2 | sem resposta | #3846477 #3357930 | — (Adm. 1511 só como ponte) |
| 2 | [[P2 - Fluência de Dados CD#Conceitos Iniciais e Gerais de IA]] | IA fraca/ANI faz tarefa específica e não evolui sozinha. Ela simula inteligência e generaliza mal. A **ANI não vira AGI sem intervenção humana**. AGI = qualquer tarefa cognitiva humana (ainda teórica); ASI = além da inteligência humana | "usa o ChatGPT como base"; "só infraestrutura proprietária"; ANI evoluindo "naturalmente" para AGI | 2 | sem resposta | #3104377 #3027674 | 838 (parcial: AGI e ASI fora da nota) |
| 3 | não está no cofre (vizinho: [[P2 - Fluência de Dados CD#IA Generativa: modelos de difusão]]) | IA generativa **cria** conteúdo novo (GANs, transformadores). Aprende a distribuição **conjunta p(x,y)** e pode gerar amostras. **Prompt** = conjunto de instruções que o modelo usa para prever a resposta desejada | conjunta p(x,y) × condicional p(y\|x) (discriminativa); restringir a só um tipo de conteúdo | 3 | sem resposta | #3598806 #3324060 #3324058 | — |
| 4 | [[P2 - Fluência de Dados CD#Discriminação algorítmica e viés]] | **Viés algorítmico:** o modelo reproduz desproporções dos dados de treino e discrimina grupos sem justificativa técnica. Dados "de fontes confiáveis" não garantem saída precisa e imparcial | privacidade, explicabilidade, alucinação, transparência; "fontes confiáveis, logo imparcial" | 2 | sem resposta | #3847055 #3343511 | 846–851, 856–866 |
| 5 | não está no cofre | **RAG** (Retrieval-Augmented Generation): liga a IA generativa a uma base institucional validada, para dar confiabilidade e rastreabilidade ao texto gerado | treino supervisionado completo, filtros de moderação, hiperparâmetros, embeddings | 1 | sem resposta | #3830302 | — |
| 6 | [[P2 - Fluência de Dados CD#Processamento de Linguagem Natural e LLMs]] | LLM é modelo de ML treinado com grande volume de dados, usado na IA generativa. Faz inferência por contexto, tradução, resumo, resposta e código. Exemplos: GPT-3/GPT-4, Llama, BERT, RoBERTa | marcar F o item dos exemplos ou o das funções | 1 | sem resposta | #3600987 | 889–891 |
| 7 | [[P2 - Fluência de Dados CD#Detecção de Anomalias: tipos e classificação]] | Pontual (outlier global, ponto isolado), coletiva (conjunto que destoa), não intencional (erro ou ruído de coleta), contextual (destoa no contexto) | troca coletiva × contextual e intencional × não intencional | 1 | sem resposta | #3657443 | 491–496 |
| 8 | não está no cofre (vizinho: [[P2 - Fluência de Dados CD#Outliers: identificação e tratamento]]) | Outlier pelo **IQR**: abaixo de Q1 − 1,5·IQR ou acima de Q3 + 1,5·IQR | o multiplicador e quais quartis | 1 | sem resposta | #2877420 | — |
| 9 | [[P2 - Fluência de Dados CD#IA Generativa: modelos de difusão]] | Modelo de difusão **gera** dados a partir de ruído; **não classifica** | "focados na classificação de pontos de dados" | 1 | sem resposta | #3076779 | 880–882 |
| 10 | [[P2 - Fluência de Dados CD#Espaço Latente]] | Espaço vetorial multidimensional de características abstratas, manipulado para gerar dados novos | — | 1 | sem resposta | #3340934 | 542 (parcial: o "gerar dados novos" está fora da nota) |
| 11 | [[P2 - Fluência de Dados CD#Conceitos Iniciais e Gerais de IA]] | IA segue a lei de proteção de dados do país **onde é usada e comercializada**, não a do país de desenvolvimento | "normas globais acima da lei local"; "IA não é agente de tratamento"; dado sensível "sem restrição" | 1 | sem resposta | #2851378 | 843 |
| 12 | não está no cofre (vizinho: [[P2 - Fluência de Dados CD#Agentes de IA]]) | **Agente racional**: percebe o ambiente por sensores, age por atuadores e escolhe a ação que maximiza o desempenho esperado | processo de decisão sequencial, rede neural, algoritmo evolutivo, modelagem cognitiva | 1 | sem resposta | #3456085 | — |
| 13 | não está no cofre | Matriz **FAT** = Fairness, Accountability, Transparency | siglas inventadas com F-A-T | 1 | sem resposta | #3052983 | — |
| 14 | não está no cofre | Recomendação **baseada em conteúdo** usa as características (metadados) do item. A que usa as interações dos usuários é a **colaborativa** | inverte as duas | 1 | sem resposta | #2854398 | — |
| 15 | [[P2 - Fluência de Dados CD#Algoritmos de classificação: KNN, SVM, Naive Bayes e redes neurais]] | Random Forest é supervisionado: conjunto de árvores de decisão (voto majoritário ou média) | "agrupa os resultados de cada nó"; "inadequado para grandes conjuntos" | 1 | sem resposta | #2208942 | 634 + [[Erradas/ERRO P2 - Fluência de Dados CD]] 536 (parcial) |
| 16 | [[P2 - Fluência de Dados CD#LSTM (Long Short-Term Memory)]] | A inovação da LSTM são as **células de memória com portões (gating)** | recorte de gradiente, atenção, conexões de salto, max-pooling | 1 | sem resposta | #2965707 | 547 (parcial: gating fora da nota) |

## Padrão da FCC neste caderno

- **Situação-problema de órgão público → resposta de governança.** As 4 questões FCC partem de uma situação na Sefaz, no MP ou na prefeitura, e a certa é sempre viés, explicabilidade com documentação ou RAG. Os distratores trocam o problema por um conceito vizinho (privacidade, alucinação, transparência) ou propõem uma solução extrema (caixa-preta, publicar o código, proibir o uso).
- **Repetição entre anos.** Na #3847055 (SEFAZ-SP 2026), a alternativa certa tem o mesmo texto da Q78 da SEFAZ-SP 2025, que já está no cofre sob [[P2 - Fluência de Dados CD#Discriminação algorítmica e viés]].

## Fora do cofre (sem item até entrarem)

Candidatos a `/triar-inbox` ou `/absorver-pdf`:

- governança e explicabilidade de IA (model card, logs, explicação ao afetado), cobrada 2 vezes pela FCC (#3846477, #3357930);
- RAG (#3830302);
- IA generativa × discriminativa, GANs e transformadores, prompt (#3598806, #3324060, #3324058);
- AGI e ASI (#3027674);
- regra do IQR para outliers (#2877420);
- agente racional (#3456085);
- matriz FAT (#3052983);
- recomendação por conteúdo × colaborativa (#2854398);
- LSTM: portões (#2965707).
