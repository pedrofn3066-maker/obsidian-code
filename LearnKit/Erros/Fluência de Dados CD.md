# Erros · Fluência de Dados CD

Gerado por `python3 PY/learnkit-erros.py` em 26/12/2026: erros ainda errando, sem retreino do `Erradas/Banco`. **Não edite à mão**: regerar sobrescreve (as linhas de id do LearnKit são mantidas). As letras (A)–(E) são as da questão original, para a explicação fazer sentido mesmo com as alternativas embaralhadas.

^learnkit-673469134
T | 21/09 22:12 · Ferramenta de BI para análise em tempo real |
MCQ | #3116008 FCC - 2024 - Auditor Fiscal Tributário (Pref J Guararapes)
Uma prefeitura, que possui grandes volumes de dados provenientes de várias fontes, busca otimizar a gestão de dados relacionados a serviços públicos, como saúde, educação e transporte. Para realizar análises em tempo real desses dados provenientes de várias fontes essa prefeitura deve usar a ferramenta de Business Intelligence (BI) |
A | (E) QlikView. |
O | (A) Data Warehouse. |
O | (B) OLAP (Online Analytical Processing). |
O | (C) ETL (Extract, Transform, Load). |
O | (D) Microsoft Access. |
I | Você marcou B; gabarito E. A pergunta pede uma **ferramenta** de BI, ou seja, um produto pronto para análise em tempo real de várias fontes — é o que o QlikView é. As outras alternativas são conceitos/componentes, não produtos: OLAP é o modelo de análise multidimensional (o "como"), Data Warehouse é o repositório dos dados, ETL é o processo de extração/transformação/carga — nenhum deles é, sozinho, "a ferramenta" que a prefeitura contrataria. Access (D) é SGBD de uso pessoal, não ferramenta de BI para grande volume. **Pegadinha:** a banca troca o componente técnico (OLAP, DW, ETL) pelo produto final (QlikView, Power BI, Tableau). **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados BD.md:297` (Business Intelligence e Analytics) e `:180` (OLAP). O nome "QlikView" como exemplo de ferramenta não está no cofre; a distinção conceito × ferramenta é do professor/análise, não do cofre. |

^learnkit-422066434
T | 29/09 · Dados ausentes: MCAR × MAR × MNAR |
MCQ | #3645035 FGV - 2025 - Servidor Público Federal (CNU)
A tipologia sobre mecanismos de dados faltantes, estabelecida por Rubin (1976), define diferentes tratamentos estatísticos adequados no tratamento de tais dados.
Uma equipe de analistas do governo federal está tratando os dados de uma pesquisa aplicada a jornalistas, comunicadores institucionais e profissionais da imprensa. O objetivo do estudo é entender como a cobertura de temas sociais evoluiu nos veículos de comunicação entre 2022 e 2024.
Durante o tratamento da base, dois padrões de ausência chamaram atenção:
• parte dos respondentes deixou em branco a variável “tempo de leitura semanal de portais de notícia”, o que ocorreu com mais frequência entre comunicadores de áreas como cultura, entretenimento e arte;
• parte dos respondentes deixou em branco a variável “data de início da carreira”, o que ocorreu com mais frequência nos respondentes com menor tempo de atuação profissional.
Considerando essa pesquisa, os analistas podem concluir que tais dados ausentes: |
A | (E) são do tipo dados omissos aleatoriamente (missing at random – MAR), pois a ausência está relacionada a outras variáveis observadas, como área de atuação e tempo de carreira, e, portanto, podem ser estimados conforme as técnicas de imputação apropriadas. |
O | (A) são do tipo omissos completamente ao acaso (missing completely at random – MCAR), pois os respondentes omitiram espontaneamente suas respostas e, portanto, devem ser excluídos da base de dados sem impacto estatístico; |
O | (B) irão enviesar os resultados da pesquisa, a despeito de serem classificados como MCAR, MNAR ou MAR, e, portanto, devem ser excluídos da base de dados, bem como as demais informações fornecidas pelos respectivos respondentes; |
O | (C) são do tipo omissos completamente ao acaso (missing completely at random – MCAR), pois não dependem de qualquer variável observável ou não observável e, portanto, podem ser estimados conforme as técnicas de imputação apropriadas; |
O | (D) são do tipo omissos não aleatoriamente (missing not at random – MNAR), pois a ausência depende do próprio valor faltante, e, portanto, devem ser excluídos da base de dados, bem como as demais informações fornecidas pelos respectivos respondentes; |
I | Você marcou D; gabarito E. Nos dois casos a ausência pode ser explicada por **outra variável que a base tem** (área de atuação; tempo de carreira) → MAR. MAR é ignorável e admite imputação (múltipla, modelagem), não exclusão. **(D)** define o MNAR certo, mas o caso não é esse: nenhuma ausência depende do **próprio valor** que faltou, e ainda manda excluir os respondentes. **(A)** e **(C)** dizem MCAR, mas a ausência tem padrão (área, tempo de carreira). **(B)** generaliza que qualquer mecanismo enviesa e manda excluir. Fonte: comentário do TEC · cofre `MATERIAS/P2 - Fluência de Dados CD.md:144`. |

^learnkit-886956893
T | 07/10 · Técnicas de detecção de outliers |
MCQ | #3235138 FGV - 2025 - Auditor de Controle Externo (TCE-PI)
Com relação às técnicas de Detecção de Outliers, analise as afirmativas a seguir e assinale (V) para a verdadeira e (F) para a falsa.
( ) A Distância de Mahalanobis é uma técnica eficaz para detectar outliers em dados multivariados, pois leva em consideração a média e a covariância dos dados, permitindo identificar pontos que são outliers em relação à distribuição conjunta das variáveis.
( ) Modelos de Misturas Gaussianas (GMM) não devem ser utilizados para detectar outliers com distribuições não normais, pois levam em consideração apenas distribuições Gaussianas.
( ) A Transformação Logarítmica é uma técnica comum e eficiente para remover outliers de forma definitiva em conjuntos de dados simétricos e assimétricos.
As afirmativas são, respectivamente, |
A | (B) V – V – F. |
O | (A) V – V – V. |
O | (C) V – F – F. |
O | (D) F – F – F. |
O | (E) F – V – V. |
I | Você marcou C; gabarito B. Item I **V**: a Distância de Mahalanobis considera média e covariância, por isso serve a dados multivariados. Item III **F**: transformação reduz assimetria, mas não é remoção definitiva de outliers. Item II **V** pelo gabarito do TEC (marquei F, e foi aí que errei). **(sem fonte confirmada)**: o comentário não explica por que a restrição do GMM a distribuições gaussianas vale como verdadeira; o cofre só tem "modelos probabilísticos" em geral. Fonte: comentário do TEC (só links) · cofre `MATERIAS/P2 - Fluência de Dados CD.md:418-420`. [[P2 - Fluência de Dados CD#Outliers: identificação e tratamento]] |

^learnkit-640339182
T | 07/10 · Overfitting: viés e variância |
MCQ | #3879019 FADESP - 2026 - Auditor Fiscal de Receitas Estaduais (SEFA PA)
Em aprendizado de máquina supervisionado, o fenômeno overfitting ocorre quando o modelo apresenta |
A | (E) baixo viés e alta variância, com acurácia em teste inferior à observada em treino. |
O | (A) alto viés e baixa variância, com acurácia em treino inferior à observada em teste. |
O | (B) baixo viés e baixa variância, com acurácia em treino superior à observada em validação. |
O | (C) alto viés e alta variância, com acurácia em validação superior à observada em treino. |
O | (D) baixa variância, com acurácia em treino superior à observada em teste. |
I | Você marcou D; gabarito E. Overfitting = baixo viés + alta variância: o modelo se ajustou ao treino (viés baixo), mas decorou o ruído e não generaliza (variância alta); a acurácia em **teste fica abaixo** da de treino. **(D)** meu erro: o "erro fatal" é dizer **baixa variância**; a marca do overfitting é a variância alta. **(A)** alto viés + baixa variância é **underfitting**. **(B)** baixo viés + baixa variância é o **modelo ideal**. **(C)** alto viés + alta variância não é a definição de overfitting. Fonte: comentário do TEC (Hastie et al., 2009; Faceli et al., 2021) · material de estudo do Pedro (seção 3.8, imagem) · cofre `MATERIAS/P2 - Fluência de Dados CD.md:509-519`. [[P2 - Fluência de Dados CD#Overfitting e underfitting]] |

^learnkit-302528905
T | 01/11 · discretização transforma contínuo em faixas; normalização só muda a escala |
MCQ | Converter o atributo numérico "renda mensal" em faixas (baixa, média e alta) é uma operação de pré-processamento chamada |
A | (A) discretização. |
O | (B) normalização. |
O | (C) imputação. |
O | (D) agregação. |
O | (E) redução de dimensionalidade. |
I | Você marcou B (chute `?`); gabarito A. Causa: chute. Discretização faz o atributo contínuo virar categorias ou faixas. Normalização só põe os valores numa escala comum (Min-Max, Z-Score) e eles continuam numéricos, por isso a palavra "numérico" no enunciado não decide: o que decide é o resultado, "faixas". **(C)** imputação preenche valor ausente; **(D)** agregação soma, tira média ou conta e muda a granularidade; **(E)** redução de dimensionalidade tira atributos. > [!example]- 🧩 Quadro > / Operação / O que faz / > / --- / --- / > / **Discretização** / contínuo → categorias ou faixas / > / Normalização / escala comum (Min-Max, Z-Score) / > / Imputação / estima valor ausente / > / Agregação / soma, média, contagem; muda a granularidade / > / Redução de dimensionalidade / menos atributos, preservando os relevantes / > [!warning] ⚠️ Pegadinha da banca > O enunciado cita um atributo "numérico" e puxa a normalização, mas o produto da operação é categórico. Foi chute: leia o que sai (faixas), não o que entra. > [!info] 🔗 Na matéria > [[P2 - Fluência de Dados CD#Bloco B: Data mining, CSV, XML, JSON, CRISP-DM]] (`MATERIAS/P2 - Fluência de Dados CD.md:356`; também `:305`, onde a nota a trata como parte da redução, e `:314`, na transformação do KDD) · grifado em vermelho > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados CD.md:305` e `:352-357` |

^learnkit-816808212
T | 06/11 · Pipeline scikit-learn: OneHotEncoder + DecisionTreeClassifier |
MCQ | Uma Analista está desenvolvendo um modelo de aprendizado de máquina em Python 3, em condições ideais, Após dividir o conjunto de dados em treinamento e teste, deseja criar um pipeline no scikit-learn para pré-processamento e treino do modelo. O pipeline deve lidar com variáveis categóricas utilizando OneHotEncoder e treinar um modelo de árvore de decisão com os parâmetros padrão. Isso pode ser feito com base no trecho de código abaixo. from sklearn.pipeline import Pipeline from sklearn.preprocessing import OneHotEncoder from sklearn.tree import DecisionTreeClassifier pipeline = Pipeline ([ **I** ]) pipeline.fit (X_train, y_train) A lacuna **I** deve ser corretamente preenchida com: |
A | (D) ('encoder', OneHotEncoder (handle_unknown=' ignore') ), ('modelo', DecisionTreeClassifier ( ) ) |
O | (A) ('encoder', OneHotEncoder (handle_unknown" 'error') ), ('modelo', DecisionTreeRegressor ( ) ) |
O | (B) ('encoder', OneHotEncoder (sparse = 'False') ) , ('modelo', DecisionTreeRegressor (criterion =' gini'} ) |
O | (C) ('encoder', Label_Encoder ( ) ), ('modelo', DecisionTreeClassifier ( ) ) |
O | (E) ('encoder', LabelBinarizer ( ) ), ('modelo', DecisionTreeClassifier (maxdepth=) ) |
I | Você marcou C; gabarito D. Variável categórica na entrada → OneHotEncoder (com `handle_unknown='ignore'` para categorias novas no teste); árvore de **classificação** com parâmetros padrão → `DecisionTreeClassifier()`. **(A)** e **(B)** usam `DecisionTreeRegressor` (regressão, e nem foi importado). **(C)** `Label_Encoder` não existe com esse nome e o enunciado pediu OneHotEncoder. **(E)** `LabelBinarizer` é para o rótulo e `maxdepth=` não é parâmetro padrão. Fonte: (sem fonte confirmada no cofre; gabarito do TEC, sem comentário publicado). |

T | 10/11 · reincidência: IA estreita se define pelo escopo predefinido, não pela infraestrutura |
MCQ | Sobre a Inteligência Artificial Estreita (ANI), está correto: |
A | (B) Opera só dentro de um conjunto de funções predefinidas, sem desviar do caminho programado. |
O | (A) Evolui sozinha até a IA Geral (AGI), sem intervenção humana. |
O | (C) Tem habilidades cognitivas completas, como as do cérebro humano. |
O | (D) Faz tarefas fora do escopo treinado quando o usuário pede. |
O | (E) É chamada de estreita porque roda em infraestrutura proprietária. |
I | Você marcou E (chute); gabarito B. Causa: chute. Estreita quer dizer estreita no escopo: a IA só faz o que está no conjunto de funções predefinidas e não desvia do caminho programado. É a mesma regra do CD15, agora pelo outro lado: lá a infraestrutura proprietária era justificativa falsa; aqui virou definição falsa. (A) também erra: a ANI não evolui sozinha até a AGI. Fonte: cofre `MATERIAS/P2 - Fluência de Dados CD.md:838`. [[P2 - Fluência de Dados CD#Conceitos Iniciais e Gerais de IA]] |

T | 10/11 · IA fraca é limite de escopo, não infraestrutura proprietária |
MCQ | Assistentes virtuais como Siri e Alexa são IA fraca porque:
I. realizam tarefas específicas, sem habilidades cognitivas completas.
II. usam o ChatGPT como base de conhecimento.
III. operam dentro de funções predefinidas e não fazem tarefas fora do escopo treinado.
IV. usam só a infraestrutura proprietária do fabricante.
Está correto o que se afirma apenas em: |
A | (E) I e III. |
O | (A) I e II. |
O | (B) II e IV. |
O | (C) I, III e IV. |
O | (D) III e IV. |
I | Você marcou C; gabarito E. A IA é fraca (estreita) pelo que ela **consegue fazer**: só tarefas específicas, dentro de funções predefinidas, sem habilidades cognitivas completas (I e III). **Quem é dono** da infraestrutura (IV) não tem relação com isso: uma IA forte também poderia rodar em servidor proprietário. II erra porque ChatGPT é só um dos modelos existentes, não o critério. Fonte: cofre `MATERIAS/P2 - Fluência de Dados CD.md:838`. [[P2 - Fluência de Dados CD#Conceitos Iniciais e Gerais de IA]] |

^learnkit-946592212
T | 17/11 08:18 · princípio Apriori: superconjunto de infrequente nunca é frequente |
MCQ | Comparando Apriori e FP-Growth, é **correto**: |
A | (E) o FP-Growth não gera candidatos e usa uma FP-Tree, com normalmente duas leituras da base. |
O | (A) os dois geram candidatos explicitamente a cada nível. |
O | (B) o FP-Growth faz uma leitura da base por nível, como o Apriori. |
O | (C) o Apriori busca em profundidade, e o FP-Growth em largura. |
O | (D) pelo princípio Apriori, todo superconjunto de um conjunto infrequente pode ser frequente. |
I | Você marcou D; gabarito E. Causa: chute. O FP-Growth não gera candidatos: monta uma FP-Tree e lê a base normalmente duas vezes. **(D)** inverte o princípio Apriori: se um conjunto não é frequente, nenhum superconjunto dele será (é isso que permite podar candidatos). A e B descrevem só o Apriori; C inverte largura e profundidade. Fonte: `MATERIAS/P2 - Fluência de Dados CD.md:704` e tabela `:706-713`. [[P2 - Fluência de Dados CD#Regras de Associação: Apriori e FP-Growth]] |

^learnkit-890791474
T | 24/11 18:05 · DW é schema-on-write; Data Lake é schema-on-read |
MCQ | Comparando DW, Data Lake e Data Lakehouse, é correto afirmar: |
A | (C) o Lakehouse aceita todos os tipos de dado e tem transações ACID, como o DW. |
O | (A) o Data Lake oferece transações ACID, e o Lakehouse, não. |
O | (B) o Lakehouse aceita só dados estruturados, como o DW. |
O | (D) o DW define o esquema na leitura, e o Data Lake, na escrita. |
O | (E) o Lakehouse tem governança baixa e custo alto. |
I | Você marcou D; gabarito C. O DW modela antes de guardar: schema-on-write (dado tratado pelo ETL antes da carga). O Data Lake guarda bruto e só estrutura na hora de usar: schema-on-read. A D inverteu os dois. A certa é a C: o Lakehouse aceita todos os tipos de dado (como o lake) e tem transações ACID (como o DW). Fonte: P2 - Fluência de Dados CD:1165 e tabela DW × Lake × Lakehouse (1199-1207). [[P2 - Fluência de Dados CD#Data Lake]] |

^learnkit-547411158
T | 27/11 15:34 · Campo novo sem alterar programas = independência de dados |
MCQ | A equipe de TI da SEFAZ incluiu o campo e-mail do contador na tabela de contribuintes. Os programas que emitem certidões, que leem apenas o CNPJ e a razão social dessa mesma tabela, não foram alterados e continuaram funcionando normalmente. Assinale a alternativa que identifica **corretamente** o fenômeno. |
A | (E) É a independência de dados do programa, viabilizada pela abstração de dados oferecida pelo SGBD. |
O | (A) É a natureza autodescritiva, pela qual cada programa de aplicação guarda a descrição da estrutura da tabela. |
O | (B) São as múltiplas visões, pelas quais cada grupo de usuários enxerga apenas os campos de seu interesse. |
O | (C) É a independência de dados do programa, que só existe no processamento tradicional de arquivos. |
O | (D) É o controle de redundância, pelo qual o SGBD evita duplicar o campo novo nas aplicações. |
I | Você marcou B; gabarito E. Causa: chute. Se a estrutura muda e os programas continuam funcionando sem alteração, o fenômeno é a independência de dados do programa, viabilizada pela abstração de dados. Múltiplas visões é outra coisa: cada grupo de usuários vê só o que lhe interessa. B erra por trocar o fenômeno. C erra porque a independência é característica do SGBD, não do processamento de arquivos. Fonte: MATERIAS/P2 - Fluência de Dados BD.md:84. [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]] |

^learnkit-617600114
T | 04/12 21:29 · transformação vem antes da mineração; quatro primeiras fases = pré-processamento |
MCQ | O KDD aparece em seis fases (Navathe) ou em cinco (seleção → pré-processamento → transformação → mineração → interpretação/avaliação). É **correto**: |
A | (B) no modelo de seis fases, as quatro primeiras compõem o pré-processamento, e a mineração identifica padrões e relacionamentos. |
O | (A) a interpretação/avaliação do modelo de cinco fases corresponde à mineração do modelo de seis. |
O | (C) o enriquecimento é a última fase nos dois modelos. |
O | (D) a mineração antecede a transformação nos dois modelos. |
O | (E) no modelo de seis fases, a limpeza vem depois da mineração. |
I | Você marcou D; gabarito B. Causa: desatenção. Nos dois modelos a transformação vem antes da mineração: primeiro se preparam os dados, depois se buscam padrões. No de seis fases, as quatro primeiras (seleção, limpeza, enriquecimento, transformação) são o pré-processamento; a 5ª, mineração, identifica padrões e relacionamentos. **(D)** inverte a ordem; o próprio enunciado mostrava transformação → mineração. Fonte: `MATERIAS/P2 - Fluência de Dados CD.md:321-328` e `:352`. [[P2 - Fluência de Dados CD#Data Mining: fases do KDD (Knowledge Discovery in Databases)]] |

^learnkit-329477404
T | 04/12 21:29 · associação descobre relações frequentes, não prevê resultado |
MCQ | Um órgão de justiça quer aplicar mineração de dados aos seus processos. A aplicação mais adequada é |
A | (E) clusterização, para agrupar processos semelhantes e descobrir novas relações entre os dados. |
O | (A) detecção de anomalias, para achar os processos que seguem o fluxo padrão. |
O | (B) regras de associação, para prever a probabilidade de improcedência. |
O | (C) classificação, para agrupar processos por conteúdo sem categorias predefinidas. |
O | (D) regras de associação, para achar crimes cometidos em conjunto, com o objetivo de prever o resultado de um julgamento. |
I | Você marcou D; gabarito E. Causa: desatenção. Regras de associação descobrem relações frequentes entre itens (crimes que andam juntos) e são tarefa não supervisionada: não preveem o resultado de um caso. **(D)** começa certa e estraga no fim, com o objetivo de **prever** o julgamento. **(E)** é a certa: clusterização forma grupos por similaridade, sem rótulos prévios, e revela relações novas. (C) erra porque classificação exige categorias predefinidas (rótulo). Fonte: `MATERIAS/P2 - Fluência de Dados CD.md:697` e `:565` · Questoes/Cadernos 108835908:Q146 (FCC MPE-PI 2025). [[P2 - Fluência de Dados CD#Regras de Associação: Apriori e FP-Growth]] |

^learnkit-575047219
T | 13/12 18:31 · estratificado preserva a proporção das classes |
MCQ | Uma equipe de ciência de dados da Receita vai avaliar um modelo de classificação de contribuintes de alto risco usando validação cruzada com *k* conjuntos (*k-fold*). Uma característica desse método é que ele |
A | (A) em sua versão estratificada, mantém em cada subconjunto, mutuamente exclusivo, a proporção de exemplos de cada classe. |
O | (B) divide os registros, uma única vez e ao acaso, em treino e teste nas proporções p e (1 − p). |
O | (C) gera subconjuntos com interseção não vazia, usados a cada rodada ao mesmo tempo como treino e teste. |
O | (D) penaliza o conjunto de treino com *k* sorteios aleatórios para equilibrá-lo frente ao conjunto de teste. |
O | (E) monta o conjunto de treino a partir de N sorteios com reposição sobre os dados originais. |
I | Você marcou D; gabarito A. Causa: chute. O k-fold divide os dados em k dobras mutuamente exclusivas; em cada rodada, uma valida e as outras treinam. Na versão estratificada, cada dobra mantém a proporção de cada classe da base inteira (útil em base desbalanceada, como contribuinte de alto risco). **(D)** não existe: o k-fold não "penaliza" nem sorteia o treino. **(B)** é o holdout; **(E)** é o bootstrap; **(C)** erra porque as dobras não se sobrepõem. Reincidência: você marcou D nesta mesma questão no TEC. Fonte: `MATERIAS/P2 - Fluência de Dados CD.md:1191` (a nota não traz a versão estratificada) · TEC 102398442 Q20 (FGV DATAPREV 2024, adaptada). [[P2 - Fluência de Dados CD#Avaliação de modelos: holdout, K-Fold, acurácia, matriz de confusão e MSE]] |

T | 24/12 00:34 · o que separa IA fraca de forte é escopo e consciência, não hardware |
MCQ | Um órgão adota um assistente que redige textos e responde a perguntas com fluência. O gestor sustenta que se trata de IA forte. Diante desse cenário, assinale a afirmativa **correta**. |
A | (B) O gestor se equivoca, pois o assistente simula inteligência em tarefas delimitadas, sem consciência. |
O | (A) O gestor tem razão, pois a fluência em linguagem natural demonstra compreensão geral. |
O | (C) O gestor tem razão, pois a IA fraca se limita a regras fixas, sem uso de dados. |
O | (D) O gestor se equivoca, pois a IA forte exige apenas maior capacidade de *hardware*. |
O | (E) O gestor se equivoca, pois a IA fraca é a que replica a consciência humana. |
I | Você marcou D; gabarito B. Causa: desatenção. O assistente é IA fraca: faz tarefas delimitadas, sem compreensão nem consciência. **(D)** acerta que o gestor se equivoca, mas dá o motivo errado: a IA forte se define por raciocínio geral e autoconsciência, e não por mais *hardware*. Fonte: `MATERIAS/P2 - Fluência de Dados CD.md:1411-1414` · PDF (Estratégia RFB, IA, p. 124). [[P2 - Fluência de Dados CD#Conceitos Iniciais e Gerais de IA]] |

T | 24/12 00:34 · agente baseado em modelo guarda estado interno; o reativo, não |
MCQ | Num recinto alfandegado, um robô de inspeção não enxerga todo o pátio de uma vez. Para decidir, ele mantém uma representação interna do ambiente, atualizada com os estados passados e o atual. Não compara alternativas por pontuação nem melhora com a experiência. Trata-se de agente |
A | (C) baseado em modelo. |
O | (A) reativo simples. |
O | (B) baseado em utilidade. |
O | (D) de aprendizado. |
O | (E) multiagente. |
I | Você marcou A; gabarito C. Causa: não sabia. O agente baseado em modelo mantém um modelo interno, com estados passados e atuais, e por isso lida com ambiente parcialmente observável. **(A)** é o contrário: o reativo decide só pela percepção atual, por regras se–então, sem memória nem modelo interno. Fonte: `MATERIAS/P2 - Fluência de Dados CD.md:1508-1509` · PDF (Estratégia RFB, IA, p. 142). [[P2 - Fluência de Dados CD#Agentes de IA]] |
