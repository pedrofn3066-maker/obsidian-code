---
tipo: caderno-tec
data: 2026-11-15
idCaderno: 108835908
caderno: "FLUÊNCIA DE DADOS - Completo - FCC (Fiscal 4.0) VINTEUM - CD"
materia: Fluência de Dados CD
questoes: 189
banca: "FCC"
bancas: {"FCC": 189}
ano_min: 2018
ano_max: 2026
fiscal_pct: 39
pontos: "[[Questoes/Pontos/2026-11-15 FLUÊNCIA DE DADOS - Completo - FCC (Fiscal 4.0) VINTEUM - CD]]"
---
# Caderno — FLUÊNCIA DE DADOS - Completo - FCC (Fiscal 4.0) VINTEUM - CD (15/11/2026)

Texto do TEC, gravado por `PY/tec-caderno-nota.py` para a `/absorver-caderno` montar itens combinados. Não edite à mão: regerar sobrescreve. O ponto cobrado de cada questão fica na nota de [[Questoes/Pontos/2026-11-15 FLUÊNCIA DE DADOS - Completo - FCC (Fiscal 4.0) VINTEUM - CD|pontos]].

Status: sem resposta 189. Bancas: FCC 189.

## Conceitos Gerais de Machine Learning (14)

### Q223 · #3846466 · FCC Auditor Fiscal de Receita Estadual (SEFAZ SP) 2026 · sem resposta

Uma Secretaria da Fazenda pretende, ao mesmo tempo:

**I**. prever o valor de arrecadação mensal de ICMS para os próximos meses;

**II.** classificar cada declaração de contribuinte em "alto risco" ou "baixo risco" para fins de seleção de auditoria.

Considerando os tipos de modelos de aprendizado de máquina, a combinação de tarefas que está conceitualmente alinhada com esses objetivos é:

- **A)** I – Classificação supervisionada; II – Regressão supervisionada.
- **B)** I – Regressão supervisionada; II – Classificação supervisionada.
- **C)** I – Clustering; II – Regressão supervisionada.
- **D)** I – Regressão não supervisionada; II – Classificação não supervisionada.
- **E)** I – Principal Component Analysis (PCA); II – Rede neural não supervisionada.

Gabarito: sem gabarito confiável

### Q227 · #3843227 · FCC Auditor Fiscal de Receita Estadual (SEFAZ SP) 2026 · sem resposta

Na modelagem estatística utilizando aprendizado de máquina, a principal razão para separar os dados em conjuntos de treinamento, validação e teste é

- **A)** garantir normalidade dos resíduos.
- **B)** reduzir o viés do estimador dos coeficientes.
- **C)** avaliar desempenho generalizável e evitar overfitting.
- **D)** reduzir a dimensionalidade dos preditores.
- **E)** aumentar a variância do modelo.

Gabarito: sem gabarito confiável

### Q228 · #3847053 · FCC Auditor Fiscal de Receita Estadual (SEFAZ SP) 2026 · sem resposta

Uma Secretaria da Fazenda Estadual recebeu uma base de dados contendo 2,3 milhões de registros de declarações fiscais para análise de conformidade tributária. Durante a fase de exploração inicial, a equipe técnica identificou diversos problemas: campos de CNPJ com formatações inconsistentes (alguns com pontuação, outros sem), valores monetários registrados com separadores decimais divergentes (vírgula e ponto), datas em formatos distintos (DD/MM/AAAA, AAAA-MM-DD), campos obrigatórios vazios em aproximadamente 12% dos registros, e a presença de valores extremos de receita bruta (outliers) que distorciam as análises estatísticas. Além disso, a variável "regime tributário" apresentava categorias redundantes devido a erros de digitação (ex: "Simples Nacional", "SIMPLES NACIONAL", "Simples nacional"). Para viabilizar a análise de risco fiscal e a construção de modelos preditivos, tornou-se necessário aplicar técnicas sistemáticas de preparação dos dados antes do processamento analítico.

Considerando as melhores práticas de pré-processamento de dados, o tratamento correto e adequado para essa situação é

- **A)** aplicar tokenização em campos textuais para fragmentar as informações em unidades menores, utilização de técnicas de stemming e lemmatização para uniformizar as categorias de regime tributário, implementação de métodos de detecção de anomalias baseados em Isolation Forest para identificar registros fiscais suspeitos e preenchimento de valores ausentes mediante algoritmos de interpolação linear ou polinomial, assegurando a completude da base de dados para processamento posterior.
- **B)** iniciar com a aplicação de técnicas de feature scaling através de padronização z-score em todas as variáveis numéricas para centralizá-las em média zero e desvio padrão unitário, seguida de codificação ordinal para variáveis categóricas respeitando hierarquias naturais, detecção de outliers multivariados mediante distância de Mahalanobis e imputação de dados faltantes exclusivamente por valores constantes predefinidos conforme regras de negócio tributário, evitando métodos estatísticos que alterem distribuições originais.
- **C)** priorizar, inicialmente, a exclusão automática de todos os registros que apresentem campos obrigatórios vazios, seguida da aplicação de técnicas de winsorização para substituir valores extremos pelos percentis 5 e 95, padronização das strings mediante conversão para maiúsculas e remoção de acentuação, garantindo assim a integridade da base sem necessidade de imputação de dados faltantes que poderia introduzir viés nas análises tributárias.
- **D)** aplicar técnicas de normalização min-max em todas as variáveis numéricas para escaloná-las entre 0 e 1, realizar a codificação one-hot encoding nas variáveis categóricas incluindo a variável regime tributário, implementar detecção de outliers através do método de Tukey (IQR) com remoção automática dos valores identificados e utilizar forward fill para preencher dados faltantes sequencialmente, preservando a ordenação temporal dos registros fiscais.
- **E)** padronizar formatos mediante expressões regulares para unificar CNPJ, valores monetários e datas em padrões consistentes, tratamento de dados faltantes através de análise contextual para decidir entre imputação (por média, mediana ou algoritmos como KNN) ou exclusão baseada em criticidade, normalização de texto com conversão para caixa baixa, remoção de espaços extras para eliminar duplicatas categóricas e análise criteriosa de outliers distinguindo valores legítimos de erros de registro antes de qualquer ação corretiva.

Gabarito: sem gabarito confiável

### Q229 · #3863440 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Considerando a aplicação de Isolation Forest para identificar contribuintes com comportamento atípico em dados sem rótulos de fraude, com variáveis contínuas e distribuição assimétrica, o princípio técnico que fundamenta corretamente a detecção de anomalias no cenário descrito é:

- **A)** Pontos isolados com menos partições aleatórias tendem a ter menor profundidade média e maior escore de anomalia.
- **B)** O método assume relação linear entre variáveis para projetar uma fronteira separável em espaço reduzido.
- **C)** A técnica mede distância ao centroide global e classifica como anomalia o que excede um limiar fixo.
- **D)** Pontos anômalos são aqueles com maior densidade local quando comparados aos vizinhos mais próximos.
- **E)** O método ajusta distribuições paramétricas por variável e sinaliza desvios por baixa probabilidade conjunta.

Gabarito: sem gabarito confiável

### Q230 · #3535547 · FCC Analista Judiciário (TRF 4ª Região) 2025 · sem resposta

Em um projeto voltado à modernização do acompanhamento processual, a equipe de analistas de um tribunal identificou duas demandas distintas: estimar o prazo de conclusão dos processos judiciais a partir de dados históricos e detectar agrupamentos de demandas com características semelhantes, sem informações prévias de classificação. Com base nos conceitos de aprendizado de máquina, a solução adequada para atender a esses objetivos envolve a utilização de modelos

- **A)** descritivos voltados à identificação de padrões ocultos e modelos supervisionados aplicados à previsão de variáveis-alvo.
- **B)** baseados em regras, que utilizam conhecimento prévio sobre categorias de dados para identificar padrões e agrupar entradas sem depender de algoritmos de aprendizado automático.
- **C)** supervisionados para classificação de categorias conhecidas e modelos descritivos para análise de similaridades em conjuntos rotulados.
- **D)** supervisionados para tarefas de regressão e classificação, sendo aplicáveis inclusive na identificação de estruturas de agrupamento quando há inferência posterior.
- **E)** descritivos capazes de apoiar a previsão de variáveis em cenários com baixa disponibilidade de rotulagem, com uso complementar de técnicas supervisionadas para refinamento estatístico.

Gabarito: sem gabarito confiável

### Q231 · #3377094 · FCC Analista Judiciário (TRT 15ª Região) 2025 · sem resposta

Uma equipe está trabalhando em um projeto de análise preditiva com base em dados estruturados provenientes de diferentes fontes de um Tribunal Regional do Trabalho. Durante a etapa de pré-processamento, o time precisa lidar com valores ausentes/faltantes, escalonar os dados para uniformizar as unidades e selecionar as variáveis mais importantes para treinar um modelo supervisionado.

Para realizar estas tarefas nesta etapa, a equipe deve

- **A)** utilizar uma Convolutional Neural Network (CNN) para preencher valores ausentes, normalizar os dados com a técnica Principal Component Analysis (PCA) e realizar redução dimensional com regressão logística.
- **B)** aplicar a imputação de valores ausentes, escalonar os dados utilizando-se CNN e identificar variáveis importantes por meio da análise de cluster K-means.
- **C)** preencher os valores ausentes com imputação (média ou mediana), escalonar os dados com standard scaler e realizar a seleção de variáveis com base na importância de features calculada por um modelo de árvore de decisão.
- **D)** remover diretamente todas as linhas com valores ausentes, normalizar os dados com decomposição em valores singulares (SVD) e utilizar o algoritmo K-means para selecionar variáveis mais relevantes.
- **E)** usar o algoritmo supervisionando análise de cluster hierárquico (HCA) para prever valores ausentes, aplicar normalização z-score nos dados e calcular a importância das variáveis com uma rede neural profunda.

Gabarito: sem gabarito confiável

### Q232 · #3361782 · FCC Analista (Pref SP) 2025 · sem resposta

Suponha que a Prefeitura de São Paulo deseje implementar um sistema de análise de dados para prever demandas de transporte público e identificar padrões de deslocamento em diferentes horários e regiões. Os dados disponíveis incluem registros históricos de viagens, horários de pico, informações demográficas e localizações geográficas. Para prever o aumento na demanda em horários específicos e identificar agrupamentos de regiões com padrões semelhantes de uso, deve-se

- **A)** usar Árvores de Decisão para prever demandas futuras e treinar um modelo supervisionado de clusterização hierárquica para identificar padrões de deslocamento em horários específicos, através de dendogramas.
- **B)** aplicar Regressão Logística para prever a demanda futura com base em histórico de viagens e utilizar o método ARIMA (Autoregressive lntegrated Moving Average) para identificar agrupamentos de regiões para segmentação de dados geográficos.
- **C)** utilizar um modelo de Regressão Logística para prever as demandas de transporte público e Redes Neurais Convolucionais (CNN) para identificar padrões de deslocamento em horários de pico.
- **D)** aplicar Regressão Linear para prever a demanda futura com base em variáveis como horário e histórico de viagens e utilizar o algoritmo não supervisionado K-Means para identificar agrupamentos de regiões com padrões similares de uso.
- **E)** treinar um modelo não supervisionado de Support Vector Machine (SVM) para prever a demanda em horários específicos e Redes Neurais Recorrentes (RNN) para identificar padrões de deslocamento ao longo do tempo.

Gabarito: sem gabarito confiável

### Q233 · #3225989 · FCC Analista Judiciário (TRT 20ª Região) 2024 · sem resposta

A equipe de analistas de um órgão público está avaliando o desempenho de dois modelos de machine learning: um modelo de classificação e outro de regressão. O modelo de classificação utiliza uma curva ROC para analisar a performance, enquanto o modelo de regressão utiliza o erro médio absoluto (MAE) como métrica principal. Durante a avaliação. a equipe percebe que o modelo de classificação está apresentando sobreajuste (overfitting). Uma Analista da equipe afirmou, corretamente , que o sobreajuste ocorre quando o modelo

- **A)** é simples demais e não consegue capturar as complexidades dos dados. A curva ROC compara a acurácia geral do modelo de classificação, enquanto o MAE avalia o desempenho: quanto maior o MAE, melhor é o desempenho do modelo. Para resolver o problema de sobreajuste, deve-se aumentar o número de variáveis no modelo.
- **B)** generaliza excessivamente para dados novos e não consegue se adequar aos dados do treinamento. A curva ROC é capaz de calcular o desempenho do modelo, por meio da média entre verdadeiros positivos (especificidade) e falsos positivos (sensibilidade). O MAE é uma métrica de erro quadrático médio que pode ser usada para melhorar o desempenho do modelo. Para eliminar o sobreajuste, deve-se aplicar a técnica de balanceamento de dados conhecida como avaliação cruzada.
- **C)** aprende os padrões específicos do conjunto de treinamento, fornecendo previsões precisas para estes dados, mas com baixo desempenho em novos dados. A curva ROC avalia a relação entre a taxa de verdadeiros positivos e falsos negativos, enquanto o MAE mede o desvio médio absoluto entre os valores previstos e os reais. Para mitigar sobreajuste, técnicas como regularização e parada antecipada podem ser usadas.
- **D)** aprende as características gerais do conjunto de treinamento, generalizando bem para dados novos. A curva ROC mede a precisão de um modelo de classificação e o MAE mede a precisão de um modelo de regressão. Para reduzir o sobreajuste, deve-se aumentar a complexidade do modelo.
- **E)** não consegue aprender os padrões do conjunto de treinamento. A curva ROC mostra a relação entre a taxa de falsos positivos e a taxa de verdadeiros negativos, enquanto o MAE mede a diferença entre a previsão mais provável e o valor real. Para reduzir o sobreajuste, deve-se remover os dados desbalanceados do conjunto de treinamento.

Gabarito: sem gabarito confiável

### Q234 · #2159010 · FCC Analista Judiciário (TRT 22ª Região) 2022 · sem resposta

Considere, abaixo, as situações que envolvem métodos de aprendizado de máquina que podem ser supervisionados (S) ou não supervisionados (NS).

**I. **Uma empresa monitora e coleta dados em tempo real de mais de 1.000 veículos de divulgação, 100 mil blogs e das principais redes sociais do mundo. Utiliza um método capaz de identificar e segmentar grupos de eleitores a favor ou contra determinado assunto, de acordo com o interesse do cliente.

**II.** A partir de uma base de dados na qual são identificadas pessoas que estão fumando e pessoas que não estão fumando, são formados dois subconjuntos disjuntos: a base de treino (contendo 70% dos dados originais) e a base de teste (contendo o restante dos dados originais, 30%). Em seguida, a base de treino é submetida ao modelo para que seus parâmetros sejam calibrados e, após esta etapa, ocorre a predição de classes.

**III.** O sistema de recomendação de um site de comércio eletrônico monitora todos os itens vendidos e, quando um cliente está realizando uma compra, apresenta para ele itens semelhantes frequentemente comprados juntos.

Os itens **I, II **e **III, **são exemplos, respectivamente, de métodos

- **A)** S − S − NS.
- **B)** NS − NS − S.
- **C)** S − NS − S.
- **D)** NS − S − NS.
- **E)** S − NS − NS.

Gabarito: sem gabarito confiável

### Q235 · #2152882 · FCC Analista Judiciário (TJ CE) 2022 · sem resposta

A implantação de uma solução de machine learning tipicamente passa por 5 fases. Na fase inicial, deve-se ter clareza quanto à pergunta ou problema para o qual se busca uma solução e quanto às informações que serão utilizadas, sejam elas de propriedade do interessado ou a serem adquiridas no mercado. As outras fases são:

**I**. Treinar o modelo ajustando os atributos, parâmetros de treinamento e algoritmos até que o modelo produza os resultados desejados. A validação é realizada comparando-se as predições com os resultados reais.

**II**. Monitorar os resultados das predições para verificar se o modelo continua generalizando. Se houver uma diminuição significativa na capacidade de predição do modelo, este deve ser treinado novamente com novos dados ou até mesmo os algoritmos, atributos e parâmetros de treinamento devem ser ajustados.

**III**. Definir o objetivo do aprendizado de máquina, estruturar o modelo que será o responsável por realizar as predições e adequar os dados para os algoritmos selecionados.

**IV**. Verificar se o modelo generaliza. No caso de o modelo não generalizar, deve-se retornar para as fases anteriores ou até mesmo para a fase inicial. Se generalizar, o modelo já pode seguir para a produção.

A ordem sequencial **correta **das outras fases é:

**FASE 2** |
**FASE 3** |
**FASE 4** |
**FASE 5** |

- **A)** **III** | **I** | **IV** | **II** |
- **B)** **I** | **IV** | **II** | **III** |
- **C)** **IV** | **III** | **I** | **II** |
- **D)** **I** | **II** | **III** | **IV** |
- **E)** **III** | **II** | **I** | **IV** |

Gabarito: sem gabarito confiável

### Q261 · #3863442 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Uma Secretaria da Fazenda analisa declarações fiscais sem rótulos prévios para identificar padrões de comportamento econômico atípico entre contribuintes, visando a subsidiar auditorias. A abordagem de aprendizado de máquina corretamente aplicada ao cenário descrito é aprendizado

- **A)** por reforço, com recompensas associadas a decisões de fiscalização em sequência temporal.
- **B)** supervisionado, com uso de curva ROC para separar contribuintes sem histórico rotulado.
- **C)** supervisionado, com treinamento a partir de classes de regularidade tributária.
- **D)** não supervisionado, com identificação de estruturas e agrupamentos sem variável-alvo definida.
- **E)** supervisionado, com definição manual de regras fiscais como variável-alvo do treinamento.

Gabarito: sem gabarito confiável

### Q264 · #3863445 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Um classificador de risco de inadimplência foi treinado com histórico fiscal, que apresenta desempenho elevado no treino e queda consistente em dados novos, mesmo com validação adequada. O fenômeno técnico caracterizado no cenário descrito é

- **A)** Overfitting, por adaptação excessiva ao conjunto de treinamento e baixa generalização.
- **B)** Underfitting, por ocorrer quando há divisão entre treino e teste sem estratificação.
- **C)** Underfitting, por incapacidade de representar os padrões presentes no conjunto de treinamento.
- **D)** Underfitting, por decorrer de baixa variância do modelo em problemas desbalanceados.
- **E)** Overfitting, por ocorrer quando a AUC-ROC do teste se aproxima do desempenho aleatório.

Gabarito: sem gabarito confiável

### Q273 · #3863304 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Uma Administração Tributária desenvolveu um modelo de aprendizado supervisionado para prever o risco de inadimplência tributária de contribuintes, com o objetivo de priorizar ações de fiscalização. Observou-se que o modelo apresenta excelente desempenho no conjunto de treinamento, mas desempenho significativamente inferior quando aplicado a novos contribuintes (conjunto de teste). Nesse caso, está ocorrendo

- **A)** multicolinearidade, pois as variáveis explicativas são correlacionadas.
- **B)** erro de amostragem, pois a amostra é pequena.
- **C)** underfitting, pois o modelo é excessivamente simples.
- **D)** overfitting, pois o modelo capturou ruído específico da base de treino.
- **E)** heterocedasticidade, pois a variância dos erros não é constante.

Gabarito: sem gabarito confiável

### Q290 · #3846474 · FCC Auditor Fiscal de Receita Estadual (SEFAZ SP) 2026 · sem resposta

A área de Analytics de uma Secretaria da Fazenda mantém múltiplos modelos em produção (inadimplência, fraude em NF-e, seleção para auditoria, previsão de arrecadação) e precisa garantir um ponto único de verdade sobre qual versão de cada modelo está em produção, permitir a promoção controlada de modelos de staging para produção com critérios formais e aprovações, e manter histórico versionado com metadados (métricas, features, autor, datas) disponível para auditorias. O componente de uma arquitetura de MLOps que atende diretamente a esses requisitos é um

- **A)** feature store corporativo, responsável por armazenar e servir variáveis derivadas reutilizáveis para treinamento e inferência pelos diferentes modelos.
- **B)** model registry central, integrado ao pipeline de CI/CD, que armazena artefatos de modelo, metadados, histórico de versões e estágios como staging, production e archived.
- **C)** sistema de monitoramento e logging de inferências, com foco em métricas de latência, taxa de erro e disponibilidade das APIs de modelos em produção.
- **D)** repositório Git único, com branches separados por modelo (fraude, inadimplência, auditoria, arrecadação), versionando o código-fonte das soluções analíticas.
- **E)** catálogo de dados corporativo que descreve e documenta as tabelas tributárias do data lake usadas como fonte para o treinamento dos modelos.

Gabarito: sem gabarito confiável

## Ferramentas de Análise de Dados e Observabilidade (Elastic Search, Kibana, Grafana, etc.) (12)

### Q176 · #3820978 · FCC Analista em Gestão de Tecnologia da Informação e Comunicação (ATI) 2026 · sem resposta

As ferramentas de observabilidade

- **A)** produzem dashboards, que revelam como cada componente da aplicação depende ou independe de outros serviços, aplicações e recursos de TI.
- **B)** criam traces que revelam os dados fundamentais da integridade das aplicações e do sistema ao longo do tempo. Por exemplo, traces podem indicar a utilização de memória e de CPU de uma aplicação durante o período de cinco minutos ou indicar a latência que uma aplicação experimenta durante um pico de uso.
- **C)** conseguem descobrir novas fontes de telemetria à medida que elas surgem no sistema, como quando uma nova AP! é adicionada à rede, e podem incluir recursos AIOps, que separam os sinais indicativos de problemas reais do ruído ou dados não relacionados a problemas atuais ou potenciais.
- **D)** trabalham com logs, que registram a jornada de ponta a ponta de cada solicitação do usuário, desde a interface do usuário ou do aplicativo móvel, passando por toda a arquitetura, e voltando ao usuário.
- **E)** dependem de microsserviços conteinerizados, por isso transferem a telemetria básica para a camada do GitHub, permitindo que as equipes de TI concentrem a análise de dados em SLOs e SLIs.

Gabarito: sem gabarito confiável

### Q177 · #3378582 · FCC Analista Judiciário (TRT 15ª Região) 2025 · sem resposta

Um Analista de um Tribunal Regional do Trabalho está configurando o Elastic Stack (Elasticsearch, Logstash e Kibana) integrado ao AWS para coletar, indexar e analisar logs de serviços da AWS, como CloudTrail e CloudWatch.

A sequência de ações que ele deve utilizar para configurar o pipeline de dados e realizar a análise dos logs é

- **A)** utilizar o Kibana para coletar logs diretamente do AWS CloudTrail, o Logstash para visualizar os logs e o Elasticsearch para criar dashboards.
- **B)** configurar o Elasticsearch para coletar os logs diretamente do AWS CloudWatch, usar o Kibana para transformar os dados em pipelines e o Logstash para criar relatórios.
- **C)** usar o Kibana para indexar os logs do AWS CloudTrail, enviar os dados para o Logstash e armazená-los no Elasticsearch.
- **D)** configurar o Logstash para ingerir logs do AWS CloudTrail e CloudWatch, enviar os dados para o Elasticsearch para armazenamento e realizar a análise visual dos logs com Kibana.
- **E)** configurar o Elasticsearch para ingerir dados de logs e usar o Logstash para criar dashboards customizados.

Gabarito: sem gabarito confiável

### Q178 · #3358310 · FCC Analista (Pref SP) 2025 · sem resposta

A equipe de TI de uma prefeitura está desenvolvendo um painel para monitoramento de indicadores de serviços públicos, como saúde, educação e segurança. O objetivo é disponibilizar um dashboard que integre múltiplas fontes de dados, permita atualizações em tempo real e possibilite a criação de alertas para situações críticas. Como a equipe optou pelo uso da ferramenta Grafana, a configuração que atende aos requisitos de atualização em tempo real e criação de alertas é

- **A)** usar o Grafana para se conectar diretamente a arquivos CSV, permitindo atualizações manuais dos dashboards com base nos dados obtidos em tempo real.
- **B)** configurar o Grafana para trabalhar com o Power BI Embedded para emitir alertas e atualizações em tempo real.
- **C)** conectar o Grafana a uma base de dados relacional (como MySQL) e configurar atualizações e criação de alertas a cada 5 minutos.
- **D)** configurar o Grafana para importar relatórios gerados no Tableau e emitir alertas em intervalos regulares.
- **E)** utilizar o Grafana com uma fonte de dados, como o Prometheus, para habilitar atualização em tempo real e criar alertas.

Gabarito: sem gabarito confiável

### Q179 · #3700871 · FCC Técnico Judiciário (TRT 2ª Região) 2025 · sem resposta

Uma equipe está implementando um sistema de monitoramento de registros de solicitações de seguro-desemprego, cujo objetivo é permitir consultas rápidas sobre milhões de entradas, análises visuais de tendências e criação de alertas sobre comportamentos atípicos.

Durante a configuração do pipeline ELK (Elasticsearch, Logstash e Kibana), o time definiu o seguinte pipeline no Logstash:

input {

file {

path => "/var/log/beneficios/*.log"

}

}

filter {

grok {

match => { "message" => "%{TIMESTAMP_IS08601:timestamp} %{WORD:status} %{DATA:usuario}" }

}

}

output {

elasticsearch {

hosts => ["http://localhost:9200"]

index => "beneficios"

}

}

Considerando a arquitetura ELK e a configuração acima, a ser utilizada em condições ideais, o Logstash

- **A)** gerencia a replicação dos dados e o balanceamento de carga entre os nós do cluster, garantindo alta disponibilidade e escalabilidade.
- **B)** realiza autenticação e controle de acesso, garantindo que apenas usuários autorizados possam consultar ou modificar os dados sensíveis.
- **C)** atua como agente de ingestão e transformação de dados, processando os registros de log e estruturando as informações antes de enviá-las ao Elasticsearch.
- **D)** armazena os dados recebidos em índices distribuídos e realiza buscas eficientes sobre esses índices para atender consultas dos técnicos da equipe.
- **E)** fornece visualizações gráficas interativas sobre os dados indexados, permitindo a criação de dashboards e análises visuais.

Gabarito: sem gabarito confiável

### Q180 · #3555072 · FCC Analista Ministerial (MPE PI) 2025 · sem resposta

Um analista está implementando uma solução de monitoramento de alertas do tipo 4xx e 5xx para um servidor Apache utilizando as ferramentas Prometheus, Fluentd e Grafana, tendo como base a documentação fornecida por uma empresa de treinamento. A partir dessa configuração, a correta interação entre as ferramentas é:

- **A)** O Apache envia métricas diretamente ao Grafana, que as converte em logs para o Prometheus e o Fluentd é usado para armazenamento histórico de alertas de regras 4xx/5xx.
- **B)** O Fluentd substitui o Prometheus, armazenando métricas e gerenciando alertas; o Grafana coleta logs diretamente do sistema do Apache; enquanto o papel de parsear logs é atribuído ao Prometheus.
- **C)** O servidor Apache gera os logs; o Fluentd atua como intermediário para coletar, parsear e enviar logs ao Prometheus, que armazena métricas dos logs processados e gerencia alertas (regras de 4xx/5xx), sendo este último fonte de dados para o Grafana.
- **D)** O Prometheus coleta logs diretamente do Apache sem intermediários, enquanto o Fluentd serve de fonte para o Grafana. Na sequência, o Apache armazena as métricas pré-processadas e gera os alertas.
- **E)** O Grafana coleta e processa os logs do Apache, enviando-os ao Prometheus para armazenamento temporário. O Fluentd atua como visualizador de dados, enquanto o Apache gera os logs e alertas de erros.

Gabarito: sem gabarito confiável

### Q181 · #3383512 · FCC Técnico Judiciário (TRT 15ª Região) 2025 · sem resposta

Uma equipe técnica está utilizando o servidor de aplicações Wildfly para hospedar uma aplicação Java EE critica. Para monitorar os eventos de execução e ralhas, decidiram Integrar a aplicação com o Elastic Stack (Etasticsearch, Logstash e Kibana).

Em condições ideais, a melhor abordagem para capturar e analisar os logs da aplicação é

- **A)** direcionar os logs do WildFly para o Kibana, o que permitirá análises em tempo real, e depois sincronizar com o Elasticsearch para o armazenamento dos logs em JSONscript.
- **B)** configurar o Elasticsearch para buscar e analisar os logs do WildFly em XML, depois realizar consultas no console do Logstash para análise.
- **C)** configurar o WildFly para enviar logs diretamente ao Elasticsearch, pois isso evita sobrecarga com Intermediários como Kibana ou JSONfile, agilizando o acesso ao dashboard ELK.
- **D)** configurar o Logstash para enviar logs diretamente ao Kibana, que armazenará e analisará os dados em XML sem a necessidade do Elasticsearch.
- **E)** configurar o WildFly para usar o Filebeat como agente, enviando os logs para o Logstash, que fará o pré-processamento e encaminhará os dados ao Elasticsearch.

Gabarito: sem gabarito confiável

### Q182 · #3535556 · FCC Analista Judiciário (TRF 4ª Região) 2025 · sem resposta

Em um projeto de modernização da infraestrutura tecnológica de um tribunal, a equipe de analistas foi encarregada de implantar práticas de DevSecOps, integrando mecanismos de monitoramento contínuo e coleta estruturada de logs de aplicações em produção. Para isso, definiu-se a utilização do conjunto de ferramentas conhecido como ELK Stack (Elasticsearch, Logstash e Klbana). Com base nessa arquitetura e nos princípios de segurança no pipeline de desenvolvimento, a equipe deverá adotar práticas que

- **A)** mantenham o Elasticsearch configurado com permissões amplas para facilitar a consulta aos dados operacionais por equipes diversas, priorizando a visibilidade sobre a segmentação por perfis.
- **B)** configurem o Logstash para aplicar transformaçoes nos dados coletados e realizar pré-processamento antes de encaminhá-los ao destino configurado, priorizando regras de filtragem voltadas à observabilidade.
- **C)** utilizem o Logstash como parte do fluxo de ingestão de dados, mas concentrem o controle de acesso aos logs ao nível de dashboard, assumindo que as fontes sao sempre confiáveis.
- **D)** empregam o Elasticsearch para indexação e busca eficiente de logs, utilizando o Kibana para visualização e análise gráfica dos dados.
- **E)** integrem o Kibana ao pipeline de CI/CD como ferramenta de apoio à auditoria de eventos, evitando correlações automáticas entre logs de diferentes fontes.

Gabarito: sem gabarito confiável

### Q183 · #3569763 · FCC Analista Judiciário (TRT 2ª Região) 2025 · sem resposta

Um Analista de Sistemas de um órgão do poder judiciário está implantando uma solução de monitoramento e auditoria dos acessos ao sistema de tramitação de inquéritos. A equipe técnica decidiu utilizar o conjunto ELK (Elasticsearch, Logstash e Kibana) para centralizar os logs de acesso, detectar padrões de uso suspeitos e produzir dashboards com métricas de acesso em tempo real.

As fontes de dados incluem arquivos de log em servidores, registros de firewall e notificações de API. Cada linha de log contém carimbos de tempo, IPs, tipo de operação, usuário, e o resultado da ação.

Durante a configuração, o Analista precisa:

- Ingerir dados brutos de múltiplas fontes.

- Estruturar, transformar e enriquecer os dados.

- Indexar os dados de forma pesquisável.

- Visualizar padrões de acesso, falhas e comportamentos atípicos.

Com base nessa situação, reflete corretamente o papel e funcionamento das ferramentas da ELK Stack nesse contexto,

- **A)** o Kibana, que importa dados diretamente de fontes externas como servidores e APIs, realiza a transformação com scripts e envia para o Logstash para indexação no Elasticsearch.
- **B)** a pilha ELK, que exige que todos os dados estejam previamente normalizados e estruturados antes de entrarem no Elasticsearch, pois nem Logstash nem Kibana são capazes de tratar dados sem pré-processamento externo.
- **C)** o Elasticsearch, que é responsável por capturar dados diretamente de arquivos de log, realizar transformações nos dados e armazená-los em tempo real para análise posterior no Logstash.
- **D)** o Logstash, que gera dashboards interativos a partir de dados armazenados, permitindo que os analistas filtrem, agrupem e visualizem comportamentos de acesso nos sistemas do tribunal.
- **E)** o Logstash, que atua como pipeline de ingestão e transformação dos dados, o Elasticsearch, que indexa e armazena os dados estruturados, e o Kibana, que fornece visualizações e painéis analíticos em tempo real.

Gabarito: sem gabarito confiável

### Q184 · #3170341 · FCC Analista Judiciário (TRT 7ª Região) 2024 · sem resposta

Considere, por hipótese, que uma Analista verificou que uma aplicação web essencial para o Tribunal Regional do Trabalho estava apresentando lentidão durante picos de uso. Para solucionar à problema, ela realizou, inicialmente, as ações a seguir:

**I**. Verificação de Infraestrutura: Verificou o dashhoard de uma ferramenta e observou um alto uso de CPU e memória nos servidores de aplicação durante os picos de uso.

**II**. Análise de Logs: Usando esta ferramenta, filtrou os logs de aplicação e descobriu várias exceções e erros relacionados ao tempo de resposta lento do banco de dados.

**III**. Monitoramento de Métricas: Com a ferramenta 1, visualizou as métricas de banco de dados coletadas pela ferramenta 2 e identificou que as consultas estavam demorando mais que o normal.

As 4 ferramentas utilizadas pela Analista, uma para a tarefa I, outra para a tarefa II e as duas para a tarefa III, são correta e respectivamente:

- **A)** Prometheus - Kibana - Zabbix e Grafana.
- **B)** Elasticsearch - Grafana - Zabbix e Prometheus.
- **C)** Elasticsearch - Fluentd - Grafana e Prometheus .
- **D)** Zabbix - Kibana - Grafana e Prometheus .
- **E)** Zabbix - Fluentd - Elasticsearch e Kibana.

Gabarito: sem gabarito confiável

### Q185 · #2858598 · FCC Técnico Judiciário (TRT 15ª Região) 2023 · sem resposta

Um Técnico de um Tribunal Regional do Trabalho está trabalhando com a pilha ELK (Elasticsearch, Logstash e Kibana) para uso em análise de dados. Pesquisando sobre a aplicação dessa pilha a fim de poder utilizá-la de modo otimizado, ele verificou que shard é

- **A)** uma ferramenta de visualização e gerenciamento de dados usado para o Logstash.
- **B)** um código usado para agregar e processar dados e enviá-los ao Elasticsearch.
- **C)** uma capacidade fornecida pelo Elasticsearch para subdividir o índice em várias partes.
- **D)** usado para agregar e processar dados e enviá-los ao Kibana. É um pipeline de processamento de dados do lado client que ingere dados de uma infinidade de fontes simultaneamente, os transforma e os envia para coleta.
- **E)** um grupo (cluster) Elasticsearch de uma ou mais instâncias de nó que ficam no front end para enviar os resultados de uma pesquisa para o Kibana.

Gabarito: sem gabarito confiável

### Q186 · #2274866 · FCC Analista Judiciário (TRT 17ª Região) 2022 · sem resposta

O analista em tecnologia da informação avalia a implantação de ferramentas de busca e análise de dados distribuídos no TRT. Para implantar ferramenta ELK (Elasticsearch, Logstash e Kibana) o analista deve saber que o Elasticsearch

- **A)** é a ferramenta utilizada para coletar, modificar e enviar dados para o Logstash.
- **B)** é a ferramenta utilizada para visualizar os documentos gerados pelo Kibana.
- **C)** é o elemento central da pilha ELK que armazena os seus dados centralmente para proporcionar busca rápida.
- **D)** utiliza o mecanismo de busca direta por meio do id de cada evento gerado.
- **E)** requer a porta UDP 161 para o agente e a 162 para o cliente abertas para receber dados do Logstash.

Gabarito: sem gabarito confiável

### Q187 · #2159035 · FCC Analista Judiciário (TRT 22ª Região) 2022 · sem resposta

Considere o código abaixo presente em um arquivo de configuração criado por um analista, que especifica qual plug-in será utilizado em determinado contexto e as configurações deste plug-in.

input { stdin { } }
output {
elasticsearch { hosts => ["localhost:9200"] }
}

As configurações mostram que, quando esse arquivo for lido, será gerada uma saída para o Elasticsearch. Trata-se de um arquivo de configuração do

- **A)** Kibana.
- **B)** Rancher.
- **C)** Jenkins.
- **D)** Logstash.
- **E)** ElasticData.

Gabarito: sem gabarito confiável

## ETL (Extração, Transformação e Carga) (11)

### Q127 · #3808733 · FCC Analista do Ministério Público de Sergipe 2026 · sem resposta

Um Ministério Público estadual está migrando seu sistema de Business Intelligence (BI) para um Data Warehouse on-premises de alta disponibilidade. O foco é análise preditiva de processos para identificar padrões de tramitação. A equipe de infraestrutura precisa garantir que as cargas ETL noturnas, que processam terabytes de dados, não interfiram nas consultas simultâneas dos analistas durante o horário comercial.

A estratégia de arquitetura técnica que equilibra consistência transacional e disponibilidade contínua é:

- **A)** Implementar mirroring assíncrono entre dois servidores de banco de dados, direcionando as consultas de BI para o servidor secundário durante as janelas de carga no primário.
- **B)** Configurar um cluster de failover com discos em SAN replicada, permitindo que as cargas ETL ocorram no nó passivo enquanto o nó ativo responde às consultas.
- **C)** Utilizar tabelas em camadas: carregar os dados diários em tabelas de staging com índices desabilitados, e usar comutação de partições (switch) para inserção transacional instantânea na tabela fato principal.
- **D)** Adotar tabelas otimizadas para memória (in-memory OLTP) para as cargas ETL, transferindo os dados periodicamente para o Data Warehouse columnar (ou colunar) via processos em lote.
- **E)** Particionar verticalmente as tabelas fato, separando colunas frequentemente atualizadas em tabelas físicas distintas com junção por view materializada.

Gabarito: sem gabarito confiável

### Q128 · #3808714 · FCC Analista do Ministério Público de Sergipe 2026 · sem resposta

Em um ambiente de Data Warehouse corporativo, a equipe de infraestrutura precisa garantir a integridade dos dados durante processos de carga paralela massiva provenientes de múltiplas fontes operacionais.

Considerando a arquitetura de ETL tradicional e a necessidade de evitar bloqueios prolongados nas tabelas de destino, a abordagem técnica que assegura a consistência transacional sem comprometer a disponibilidade para consultas analíticas simultâneas é:

- **A)** Implementar particionamento dinâmico nas tabelas fato, realocando os dados em sistemas de arquivos distribuídos para balancear a carga de I/O durante as operações de inserção.
- **B)** Configurar filas de mensagens assíncronas entre os estágios de transformação e carga, assegurando a ordenação dos lotes, mas aceitando eventual consistência nos relatórios gerados em tempo real.
- **C)** Utilizar tabelas de staging com transações curtas e comutar partições (partition switching) nas tabelas dimensão e fato, operação metadada que minimiza locks e mantém atomicidade.
- **D)** Aumentar o nível de isolamento das transações no SGBD para SERIALIZABLE, garantindo consistência absoluta, mas exigindo ajuste fino nos tempos de timeout das sessões.
- **E)** Adotar armazenamento columnar (ou colunar) com compressão avançada, reduzindo o espaço em disco e melhorando a velocidade de leitura, mesmo durante atualizações em lote.

Gabarito: sem gabarito confiável

### Q129 · #3808708 · FCC Analista do Ministério Público de Sergipe 2026 · sem resposta

Um time está implementando uma arquitetura Data Lakehouse para suportar as atividades de Business Intelligence (BI) e Machine Learning.

Considerando a necessidade de garantir qualidade nos dados para relatórios analíticos, a ação fundamental para assegurar a consistência das informações durante processos de ETL/ELT com atualizações concorrentes é:

- **A)** Utilizar ferramentas de visualização de dados com capacidade de processamento in-memory para agilizar a geração de dashboards.
- **B)** Implementar uma camada de metadados com suporte a transações ACID sobre o armazenamento cloud, usando formatos como Delta Lake, Iceberg ou Hudi.
- **C)** Configurar pipelines de dados em fluxo contínuo (streaming) para ingestão imediata dos dados nas camadas de apresentação.
- **D)** Aplicar técnicas de modelagem dimensional, como esquemas estrela e floco de neve, na camada de armazenamento do Data Lake.
- **E)** Utilizar ferramentas de Data Catalog para documentar metadados business e técnicos dos conjuntos de dados.

Gabarito: sem gabarito confiável

### Q130 · #3561384 · FCC Auditor Fiscal da Fazenda Estadual (SEFAZ PI) 2025 · sem resposta

Durante a implantação de um sistema de apoio à decisão em uma Secretaria da Fazenda, foi definido o uso de um Data Warehouse (DW) para armazenar dados históricos de arrecadação e fiscalização tributária. Neste cenário, o ambiente de dados

- **A)** ** é criado em um DW orientado a temas, no qual as tabelas de dimensão armazenam eventos mensuráveis e quantitativos, como valores financeiros ou quantidades de processos fiscais analisados.
- **B)** ** utiliza o DW para processar dados semiestruturados e não estruturados provenientes de sistemas transacionais e priorizar a integração com dados estruturados também coletados dos bancos de dados operacionais.
- **C)** ** integra as tabelas fato, que preferencialmente contêm dados desnormalizados, pois isso aumenta a integridade referencial dos dados históricos.
- **D)** ** utiliza os bancos de dados multidimensionais, conhecidos como OLTPs, para a análise dos grandes volumes de dados históricos, pois estes otimizam consultas complexas com junções em múltiplas tabelas fato.
- **E)** ** contempla a etapa de Transformação do ETL que aplica regras de negócios, derivação de novos atributos e ajustes de granularidade dos dados, de modo a adequá-los ao modelo dimensional e às necessidades analíticas.

Gabarito: sem gabarito confiável

### Q131 · #3567690 · FCC Auditor Governamental (CGE PI) 2025 · sem resposta

Uma Secretaria da Fazenda tem por meta a implementação de um sistema de Data Warehouse para consolidar dados de diferentes departamentos e melhorar a tomada de decisões. A equipe responsável precisa escolher a abordagem **correta **para garantir a integração eficiente dos dados e a capacidade de realizar análises complexas e, por conta disso, decidiu utilizar um

- **A)** processo ELT para extrair dados de sistemas operacionais, transformá-los em tempo real e carregá-los diretamente em cubos OLAP para análises multidimensionais.
- **B)** processo ETL para extrair dados de sistemas operacionais, transformá-los e carregá-los diretamente em cubos OLAP, sem passar pelo Data Warehouse.
- **C)** processo ELT para extrair dados de sistemas operacionais, carregá-los diretamente no Data Warehouse e transformá-los durante as consultas OLAP.
- **D)** Data Mart para cada departamento, carregando dados diretamente dos sistemas operacionais e realizando transformações durante as consultas OLAP.
- **E)** processo ETL para extrair dados de sistemas operacionais, transformá-los para garantir consistência, carregá-los no Data Warehouse e usar OLAP para realizar análises multidimensionais.

Gabarito: sem gabarito confiável

### Q132 · #3358344 · FCC Analista (Pref SP) 2025 · sem resposta

Uma prefeitura decidiu migrar parte de seus dados armazenados em um ambiente on-premises para a nuvem utilizando o Azure. O objetivo é manter uma sincronização contínua entre os dados armazenados localmente e os dados migrados para a nuvem, garantindo baixa latência e alta disponibilidade. Para melhor atender à necessidade de migração e sincronização contínua dos dados descrita, deve-se

- **A)** adotar a ferramenta Apache NiFi para gerenciar exclusivamente a transferência de dados, sem integração com o Azure.
- **B)** configurar o Apache Talend como ferramenta principal de migração, sem utilizar suporte nativo do Azure para evitar conflitos.
- **C)** realizar a migração utilizando shell scripts customizados para transferir os dados periodicamente via MSFTP.
- **D)** implementar um middleware genérico, como CircleCI , sem utilizar serviços nativos do Azure para evitar impacto na performance.
- **E)** configurar o Azure Data Factory para realizar a migração e sincronização contínua entre o ambiente on-premises e o Azure.

Gabarito: sem gabarito confiável

### Q133 · #2822423 · FCC Analista Judiciário (TJ BA) 2023 · sem resposta

Um Auditor deseja extrair apenas dados necessários que estão armazenados em tabelas de um banco de dados relacional. A técnica de extração de dados em ETL recomendada, nesse caso, é a extração

- **A)** de logs.
- **B)** por consulta direta (querying).
- **C)** por APIs.
- **D)** por replicação.
- **E)** de arquivos (from files).

Gabarito: sem gabarito confiável

### Q134 · #1239036 · FCC Analista Legislativo (ALAP) 2020 · sem resposta

Para construir um Data Warehouse, algumas etapas e processos são necessários. Uma etapa é conhecida como ETL, que compreende as etapas de Extração, Transformação e Armazenagem de dados em Sistemas Específicos ou Armazéns de Dados. Essas etapas são constituídas de várias outras funções, processos e técnicas de data integration. Uma dessas funções chama-se Master Data Management − MDM e é responsável por

- **A)** misturar os dados para criar um panorama virtual.
- **B)** unir os dados para criar uma visão única deles, através de múltiplas fontes. Ela inclui tanto o ETL quanto capacidades de data integration, para misturar as informações e criar o “melhor registro”.
- **C)** monitorar e processar fluxos de dados e ajudar a tomar decisões mais rapidamente.
- **D)** fornecer tanto agendamento em lote quanto capacidades em tempo real.
- **E)** criar um ambiente de testes onde os dados possam ser integrados, limpos e padronizados (por exemplo: SP e São Paulo, Masculino e M, Senhora e Sra. etc) além de verificar e remover dados duplicados.

Gabarito: sem gabarito confiável

### Q135 · #1236243 · FCC Analista Legislativo (ALAP) 2020 · sem resposta

Um conjunto de programas de computador está sendo executado em um conjunto de servidores conectados em rede local, para alimentar um data
warehouse a partir dos bancos de dados transacionais de uma empresa, sendo que: um primeiro programa realiza uma cópia de dados transacionais selecionados em estruturas de dados que formam um
staging area; um segundo programa faz a leitura dos dados na
staging area e alimenta estruturas de bancos de dados em um
Operational Data Storage (ODS), que consolida dados operacionais de diversas aplicações e complementa conteúdo. Por fim, outro programa de aplicação faz a leitura do
ODS e carrega estruturas de dados em uma estrutura não relacional de tabelas em um data warehouse.

Esse processo para integrar os bancos de dados que são heterogêneos é denominado:

- **A)** troca de arquivos por mídia externa física.
- **B)** Data base link (DB Link).
- **C)** replicação de dados.
- **D)** File Transfer Protocol.
- **E)** ETL ( Extract, Transform, Load).

Gabarito: sem gabarito confiável

### Q136 · #660166 · FCC Auditor Fiscal de Tributos I (Pref São Luís) 2018 · sem resposta

Para extrair dados de fontes de dados heterogêneas que irão alimentar um Data Warehouse de forma homogênea e concisa, servindo de base para gerar relatórios e gráficos para apoiar as decisões da gerência da organização, deve-se utilizar um processo conhecido como

- **A)** OLAP.
- **B)** Data Mart.
- **C)** ETL.
- **D)** OLTP.
- **E)** Data Mining.

Gabarito: sem gabarito confiável

### Q269 · #3863430 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Considerando um pipeline diário que consolida arquivos CSV/JSON de sistemas legados para relatórios de arrecadação e que utiliza Pandas para padronizar datas, normalizar códigos e agregar valores, a etapa que caracteriza corretamente a transformação no processo ETL é

- **A)** extrair incrementalmente dos sistemas transacionais por conectores de origem.
- **B)** padronizar tipos, corrigir chaves de referência e agregar por contribuinte antes da carga final.
- **C)** ler CSV/JSON e armazenar os arquivos brutos em diretório central sem alterações.
- **D)** replicar dados brutos no data lake para retenção histórica e auditoria.
- **E)** persistir os dados consolidados em banco analítico para consumo de BI.

Gabarito: sem gabarito confiável

## Data Mining (Mineração de Dados): Etapas, Algoritmos e Modelos (KDD, CRISP-DM, etc.) (11)

### Q143 · #3847051 · FCC Auditor Fiscal de Receita Estadual (SEFAZ SP) 2026 · sem resposta

No desenvolvimento de um modelo de detecção de contribuintes com alto risco de simulação de operações, após definir claramente com a área de fiscalização quais tipos de fraude serão priorizados, quais indicadores de negócio serão acompanhados (como aumento de autos de infração qualificados e redução de fiscalizações improdutivas) e quais restrições legais e operacionais existem para uso do modelo, a equipe de uma Secretaria da Fazenda registra esses critérios e alinha expectativas com a alta gestão.

Com base na metodologia CRISP-DM, essa descrição se encaixa principalmente na fase de

- **A)** Modeling.
- **B)** Business Understanding.
- **C)** Evaluation.
- **D)** Data Understanding.
- **E)** Data Preparation.

Gabarito: sem gabarito confiável

### Q144 · #3846377 · FCC Auditor Fiscal de Receita Estadual (SEFAZ SP) 2026 · sem resposta

**Tecnologia da Informação e Comunicação – TIC**

Uma equipe de ciência de dados está desenvolvendo um modelo de risco para identificar empresas envolvidas na emissão de notas frias, usando dados de NF-e, escriturações fiscais digitais, cadastros, histórico de autuações e cruzamentos bancários. Foram definidas as seguintes atividades:

1. Definir objetivos de negócio (ex.: aumentar em 10% a recuperação de crédito em operações com notas frias, mantendo o número de fiscalizações).

2. Mapear as fontes de dados disponíveis (NF-e, cadastros, autuações) e avaliar sua qualidade e completude.

3. Selecionar técnicas de modelagem (ex.: redes neurais) e definir a estratégia de validação.

4. Definir métricas técnicas de avaliação (ex.: recall em top-k contribuintes, precisão por faixa de risco) alinhadas aos objetivos de negócio.

5. Planejar a integração do score ao sistema de seleção de contribuintes, incluindo monitoramento e possíveis recalibrações.

A correlação mais consistente dessas atividades às fases do modelo CRISP-DM está em:

**1** |
**2** |
**3** |
**4** |
**5** |

- **A)** Business Understanding | Data Understanding | Modeling | Evaluation | Deployment |
- **B)** Data Understanding | Data Preparation | Modeling | Evaluation | Deployment |
- **C)** Business Understanding | Data Preparation | Modeling | Deployment | Evaluation |
- **D)** Business Understanding | Data Understanding | Data Preparation | Modeling | Modeling Evaluation |
- **E)** Business Understanding | Data Understanding | Evaluation | Modeling | Deployment |

Gabarito: sem gabarito confiável

### Q145 · #3358178 · FCC Analista (Pref SP) 2025 · sem resposta

A prefeitura de uma metrópole implementou um sistema de análise de dados para monitorar a concessão de subsídios e benefícios sociais. No entanto, o sistema começou a detectar um aumento de solicitações fraudulentas, incluindo a inserção de dados falsos para se qualificar a benefícios indevidos. A equipe de analistas responsável identificou uma oportunidade de utilizar as TICs em favor da sociedade, diante da flagrante violação das questões éticas. Assim, optou-se por usar uma abordagem de mineração de dados para identificar padrões de fraude nos dados, considerando que muitas fraudes envolvem pequenas manipulações difíceis de identificar. A opção escolhida foi

- **A)** adotar métodos de séries temporais utilizando a Média Móvel Simplificada (MMS), que dá maior peso aos dados mais recentes, para observar a evolução das solicitações ao longo do tempo e detectar picos ou comportamentos atípicos que possam indicar fraudes sazonais ou concentradas em certos períodos.
- **B)** aplicar a técnica de análise de anomalias para detectar padrões de comportamento discrepantes e encontrar fraudes que não seguem padrões bem definidos, utilizando métodos como isolamento de floresta (isolation forest) para encontrar outliers sutis.
- **C)** aplicar algoritmos de clusterização, como o KNN (K-Nearest Neighbours), nos dados históricos de solicitações para identificar padrões de comportamento de grupos distintos de beneficiários, agrupando os fraudadores em clusters específicos.
- **D)** utilizar regras de associação negativas para encontrar combinações frequentes de características em solicitações fraudulentas, permitindo que o sistema aplique regras automáticas para marcar possíveis fraudes.
- **E)** implementar classificação supervisionada usando o algoritmo DBSCAN, que permite rotular cada solicitação como fraudulenta ou não, com base em exemplos passados de fraudes já detectadas.

Gabarito: sem gabarito confiável

### Q146 · #3554807 · FCC Analista Ministerial (MPE PI) 2025 · sem resposta

Um órgão de justiça deseja utilizar técnicas de mineração de dados para aprimorar a análise de processos e a tomada de decisões. A aplicação mais adequada de uma técnica de mineração de dados no contexto específico desse órgão é

- **A)** Detecção de Anomalias: O órgão utiliza a detecção de anomalias para identificar processos que seguem o fluxo padrão, a fim de otimizar a alocação de recursos e acelerar a tramitação.
- **B)** Regras de Associação: O órgão aplica regras de associação para prever a probabilidade de um processo ser julgado improcedente, com base em atributos como o juiz responsável e o histórico das partes envolvidas, com o objetivo de padronizar decisões judiciais.
- **C)** Classificação: O órgão utiliza a classificação para agrupar processos em diferentes categorias com base em seu conteúdo textual, como "crimes financeiros", "disputas de propriedade" e "ações trabalhistas", sem utilizar categorias predefinidas.
- **D)** Regras de Associação: O órgão aplica regras de associação para descobrir padrões de correlação entre diferentes variáveis nos processos, como identificar quais crimes são frequentemente cometidos em conjunto, com o objetivo de prever o resultado de um julgamento específico.
- **E)** Análise de Agrupamentos (Clusterização): O órgão emprega a clusterização para identificar grupos de processos semelhantes com base em suas características, como partes envolvidas, tipo de crime e histórico de decisões, a fim de descobrir novas relações entre os dados.

Gabarito: sem gabarito confiável

### Q147 · #2820178 · FCC Analista Judiciário (TJ BA) 2023 · sem resposta

Suponha que os processos que entram no Tribunal de Justiça variam entre 500 e 800 por mês. Em um dado mês, a entrada de processos ultrapassou os 1.500, sem nenhum fator sazonal óbvio em jogo. Para entender o motivo por trás do aumento nas entradas de processos, a fim de que se possa replicá-lo e obter uma melhor compreensão de sua base de processos, um Analista deve aplicar a técnica de mineração de dados

- **A)** padrões sequenciais.
- **B)** rastreamento de padrão.
- **C)** análise de regressão.
- **D)** detecção de outlier.
- **E)** associação.

Gabarito: sem gabarito confiável

### Q148 · #2822488 · FCC Analista Judiciário (TJ BA) 2023 · sem resposta

Em um projeto de mineração de dados que utiliza o modelo CRISP-DM, um Auditor foi encarregado de selecionar técnicas estatísticas e de aprendizado de máquina que se adequam às necessidades do projeto. Essa tarefa é executada na fase de

- **A)** entendimento dos dados.
- **B)** modelagem.
- **C)** preparação dos dados.
- **D)** avaliação.
- **E)** processamento.

Gabarito: sem gabarito confiável

### Q149 · #2167058 · FCC Analista Judiciário (TRT 23ª Região) 2022 · sem resposta

Considere que o Tribunal Regional do Trabalho utiliza o modelo de referência CRISP-DM (Cross Industry Standard Process for Data Mining).

Em um certo momento, uma equipe de Analistas está discutindo as seguintes questões relativas a um projeto:

− Qual formato de data será utilizado: dd/mm/aaaa ou mm/dd/aaaa?

− Os dados advindos das diversas fontes, relativos a um mesmo conteúdo, são compatíveis entre si?

− Os campos binários serão formatados com True e False ou terão que ser convertidos para 1 e 0?

− Após as análises descritivas, a média, a mediana, a moda e a quantidade dos dados estão de acordo com as categorias definidas?

Com base nas questões apresentadas, a equipe está trabalhando na etapa do CRISP-DM denominada

- **A)** modelagem e implantação (Modeling and Deployment).
- **B)** avaliação (Evaluation).
- **C)** entendimento do negócio (Business Understanding).
- **D)** limpeza das bases de dados (Database Cleaning).
- **E)** preparação dos dados (Data Preparation).

Gabarito: sem gabarito confiável

### Q150 · #877995 · FCC Auditor Fiscal (SEFAZ BA) 2019 · sem resposta

Além dos indicadores reativos que, uma vez implantados, automaticamente detectam as ocorrências com base nos indicadores mapeados, existem também os controles proativos, que requerem que os gestores os promovam periodicamente. Uma das técnicas que os gestores podem usar requer que sejam selecionadas, exploradas e modeladas grandes quantidades de dados para revelar padrões, tendências e relações que podem ajudar a identificar casos de fraude e corrupção. Relações ocultas entre pessoas, entidades e eventos são identificadas e as relações suspeitas podem ser encaminhadas para apuração específica. As anomalias apontadas por esse tipo de técnica não necessariamente indicam a ocorrência de fraude e corrupção, mas eventos singulares que merecem avaliação individualizada para a exclusão da possibilidade de fraude e corrupção e, no caso da não exclusão, uma investigação.

(Adaptado de: **TCU – Tribunal de Contas da União**)

O texto se refere à técnica de

- **A)** data mart.
- **B)** data warehousing.
- **C)** big data.
- **D)** OLAP.
- **E)** data mining.

Gabarito: sem gabarito confiável

### Q151 · #877716 · FCC Auditor Fiscal (SEFAZ BA) 2019 · sem resposta

Texto associado

“A Secretaria da Fazenda realizou procedimento que visa estimular os contribuintes paulistas a, voluntariamente, regularizarem as obrigações tributárias que devem ser transmitidas ao Fisco. Em uma etapa da operação foram selecionados 48 contribuintes do Regime Periódico de Apuração com R$ 143 milhões em débitos de ICMS.

Esta ação tem caráter orientador, com o objetivo de alertar as empresas sobre divergências em suas declarações e indicar a regularização, porém, a ação pode resultar em indicações de empresas de fachada que apresentaram um conjunto de indícios que sugerem tratar-se de documentos fiscais inidôneos ou de simulação de operações para gerar créditos falsos de ICMS na apuração mensal do tributo a recolher.

Para a elaboração da operação autorregularização foram selecionados contribuintes com divergências nas notas fiscais emitidas entre janeiro a dezembro de 2016 em comparação com as informações declaradas nas Guias de Informação e Apuração do ICMS do mesmo período.”

(Baseado em: https://portal.fazenda.sp.gov.br)

Ao ler esta notícia, uma Auditora Fiscal da área de TI concluiu, corretamente, que o cruzamento e a análise simultânea de diversas informações, como Nota Fiscal Eletrônica (NF-e), inadimplência, regularidade no cumprimento de obrigações, porte da empresa, composição do quadro societário, autos de infração anteriores, localização geográfica e atividade econômica, entre outras,

- **A)** caracterizam-se como operações MOLAP, que usam a base de dados relacional para acessar os dados do cubo.
- **B)** caracterizam-se como operações HOLAP, que não usam a base de dados relacional para acessar os dados do cubo.
- **C)** podem ter sido realizados com a ajuda de ferramentas de Data Marts integrados, que não requerem a construção de um DW.
- **D)** podem ter sido realizados com ferramentas de Data Mining em tempo real, uma vez que os dados do DW são constantemente atualizados a partir da chave de tempo que indica o dia no qual os dados foram extraídos dos sistemas transacionais.
- **E)** podem ter sido realizados com a ajuda de ferramentas de Data Mining, que permitem a exploração de grandes volumes de dados para identificar padrões de comportamento e relacionamentos.

Gabarito: sem gabarito confiável

### Q152 · #719514 · FCC Auditor Fiscal da Receita Estadual (SEF SC) 2018 · sem resposta

Para responder à questão, considere o seguinte caso hipotético:

Um Auditor da Receita Estadual pretende descobrir, após denúncia, elementos que possam caracterizar e fundamentar a possível existência de fraudes, tipificadas como sonegação tributária, que vêm ocorrendo sistematicamente na arrecadação do ICMS.

A denúncia é que, frequentemente, caminhões das empresas Org1, Org2 e Org3 não são adequadamente fiscalizados nos postos de fronteiras. Inobservâncias de procedimentos podem ser avaliadas pelo curto período de permanência dos caminhões dessas empresas na operação de pesagem, em relação ao período médio registrado para demais caminhões.

Para caracterizar e fundamentar a existência de possíveis fraudes, o Auditor deverá coletar os registros diários dos postos por, pelo menos, 1 ano e elaborar demonstrativos para análises mensais, trimestrais e anuais.

A aplicação de técnicas de mineração de dados (data mining) pode ser de grande valia para o Auditor. No caso das pesagens, por exemplo, uma ação típica de mining, que é passível de ser tomada com o auxílio de instrumentos preditivos, é

- **A)** quantificar as ocorrências de possíveis pesagens fraudulentas ocorridas durante todo o trimestre que antecede a data da análise, em alguns postos selecionados, mediante parâmetros comparativos preestabelecidos.
- **B)** analisar o percentual de ocorrências das menores permanências de caminhões nos postos, no último ano, em relação ao movimento total.
- **C)** relacionar os postos onde ocorreram, nos últimos seis meses, as menores permanências das empresas suspeitas e informar o escalão superior para a tomada de decisão.
- **D)** realizar uma abordagem surpresa em determinado posto, com probabilidade significativa de constatar ocorrência fraudulenta.
- **E)** reportar ao escalão superior as características gerais das pesagens e permanências de todos os caminhões, nos cinco maiores postos do Estado, no mês que antecede a data de análise.

Gabarito: sem gabarito confiável

### Q153 · #674691 · FCC Auditor Público Externo (TCE-RS) 2018 · sem resposta

O modelo de referência CRISP-DM tem seu ciclo de vida estruturado nas seguintes 6 fases:

- **A)** Estruturação do Negócio, Limpeza dos Dados, Indicação das Métricas, Modelagem, Estimativa e Exportação dos Dados.
- **B)** Otimização do Negócio, Redução dos Dados, Replicação dos Dados, Modelagem, Importação dos Dados e Backup.
- **C)** Entendimento do Negócio, Entendimento dos Dados, Preparação dos Dados, Modelagem, Avaliação e Implantação.
- **D)** Preparação do Negócio, Replicação dos Dados, Indexação dos Dados, Diagramação do Negócio, Estimativa e Organização.
- **E)** Otimização do Negócio, Entendimento dos Dados, Indexação dos Dados, Exportação dos Dados, Organização e Importação dos Dados.

Gabarito: sem gabarito confiável

## Algoritmos de Machine Learning (Classificação, Regressão e Clusterização) (11)

### Q236 · #3822828 · FCC Gestor Governamental (SAD PE) 2026 · sem resposta

Uma abordagem comum de aprendizado de máquina não supervisionado, empregada em lojas de varejo on-line para entenderem melhor as relações entre diferentes produtos e criarem melhores estratégias de recomendação, é a tarefa denominada

- **A)** Clustering divisivo.
- **B)** Testes Captcha.
- **C)** Algoritmos Apriori.
- **D)** Regressão linear.
- **E)** Agrupamento K-means.

Gabarito: sem gabarito confiável

### Q237 · #3847058 · FCC Auditor Fiscal de Receita Estadual (SEFAZ SP) 2026 · sem resposta

Uma Secretaria da Fazenda Estadual precisa analisar 500 mil declarações fiscais para identificar contribuintes com comportamento tributário similar, sem ter exemplos prévios de classificação. A equipe técnica deve agrupar as empresas considerando apenas as características declaradas (receita, despesas, setor, localização) e descobrir padrões naturais nos dados.

A técnica mais adequada para essa tarefa é:

- **A)** Árvores de decisão, pois criam regras hierárquicas de classificação baseadas em variáveis fiscais usando exemplos rotulados de empresas regulares e irregulares.
- **B)** Análise de séries temporais, pois identifica tendências e padrões sazonais na arrecadação tributária ao longo do tempo para projeções futuras de receita.
- **C)** Regressão logística, pois classifica empresas em categorias de risco fiscal utilizando variáveis preditoras numéricas e categóricas com base em histórico de autuações anteriores.
- **D)** K-means clustering, pois agrupa empresas por similaridade sem necessidade de rótulos prévios, identificando padrões naturais nos dados declarados pelos contribuintes.
- **E)** Redes neurais profundas, pois aprendem representações complexas dos dados fiscais através de múltiplas camadas ocultas treinadas com backpropagation supervisionado.

Gabarito: sem gabarito confiável

### Q238 · #3975961 · FCC Auditor Fiscal da Receita Estadual (SEFAZ GO) 2026 · sem resposta

Uma Secretaria Estadual analisa contribuintes do ICMS com variáveis numéricas contínuas padronizadas (faturamento, variação intermensal, frequência de retificações e uso de créditos), sem conhecimento prévio do número de grupos, e deseja obter uma estrutura hierárquica interpretável para priorização de auditorias. A combinação técnica que atende ao cenário descrito é

- **A)** o emprego de k-medoids com distância Manhattan para produzir um dendrograma de risco fiscal.
- **B)** a utilização de clusterização hierárquica aglomerativa com método de Ward e distância euclidiana ao quadrado.
- **C)** a aplicação de k-means com distância euclidiana, com definição prévia do número de grupos e segmentação plana dos contribuintes.
- **D)** a utilização de clusterização hierárquica divisiva com distância do cosseno para variáveis contínuas padronizadas.
- **E)** a adoção de DBSCAN com métrica de correlação de Pearson para identificar grupos por densidade.

Gabarito: sem gabarito confiável

### Q239 · #3863303 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Dentre as técnicas de Machine Learning, constitui um exemplo de aprendizado não supervisionado

- **A)** k-NN.
- **B)** SVM com kernel linear.
- **C)** k-means.
- **D)** Random Forest.
- **E)** Regressão logística.

Gabarito: sem gabarito confiável

### Q240 · #3535550 · FCC Analista Judiciário (TRF 4ª Região) 2025 · sem resposta

Em um projeto de implantação de sistemas de apoio à decisão judicial, a equipe de analistas de um tribunal se depara com a necessidade de avaliar o desempenho de diferentes modelos de aprendizado de máquina. Durante os testes, observa-se que um dos modelos apresenta excelente desempenho nos dados de treinamento, mas performance insatisfatória nos dados de validação. Para diagnosticar e corrigir problemas como esse e selecionar o modelo mais adequado, a equipe deve considerar conceitos como

- **A)** análise do tempo de processamento em paralelo às métricas de avaliação, priorizando modelos com melhor desempenho computacional em tarefas específicas.
- **B)** normalização de variáveis de entrada, ajuste de hiperparámetros e ênfase na acurácia como principal métrica para todos os conjuntos de dados.
- **C)** overfitting, análise de precisão e recall, uso do F1 -score e interpretação da curva ROC.
- **D)** ampliação do conjunto de treino e avaliação do desempenho com base em métricas simples, como o percentual de acertos em dados conhecidos.
- **E)** substituição de validação cruzada por divisão fixa dos dados, acompanhada de repetição de testes em conjuntos balanceados.

Gabarito: sem gabarito confiável

### Q241 · #3569490 · FCC Analista Judiciário (TRT 2ª Região) 2025 · sem resposta

Durante o desenvolvimento de um sistema preditivo para auxiliar na gestão de processos judiciais em um Tribunal do Trabalho, uma equipe de analistas treinou dois modelos distintos para resolver problemas diferentes:

- O modelo A prevê se um processo será encerrado em até 6 meses (1) ou não (0), com base em dados como tipo de ação, número de audiências e histórico de partes envolvidas.

- O modelo B estima o número de dias até o encerramento do processo, utilizando variáveis como a vara do trabalho, grau de complexidade e duração média de tramitação por tipo de causa.

Após o treinamento, os seguintes resultados foram obtidos:

- O modelo A apresentou alta acurácia (92%), mas AUC-ROC de 0.61.

- O modelo B apresentou R² de 0.83 no treino e 0.42 no teste, além de MAE (Mean Absolute Error) de 120 dias.

Com base nos resultados e considerando as boas práticas de avaliação preditiva quanto à qualidade e confiabilidade,

- **A)** a acurácia elevada no modelo A e o R² consistente no modelo B indicam que ambos têm desempenho adequado; embora a AUC do modelo A esteja próxima de 0.5 e haja queda no R² do modelo B no teste, essas variações são normais em projetos preditivos e não comprometem a confiabilidade dos modelos.
- **B)** o modelo A sofre com possível desbalanceamento de classes, o que reduz a confiabilidade da acurácia, mesmo estando elevada; já o modelo B mostra sinais de sobreajuste, evidenciado pela diferença expressiva entre R² de treino e teste. É necessário reavaliar ambos antes de avançar.
- **C)** o modelo A apresenta excelente desempenho, pois uma acurácia superior a 90% indica que a maior parte das previsões foi correta, tornando a AUC irrelevante neste caso.
- **D)** o modelo B pode ser considerado adequado, pois o erro médio de 120 dias está dentro de uma margem aceitável em processos judiciais, mesmo que o R² no teste tenha caído.
- **E)** o modelo A é adequado para produção, pois mesmo com AUC moderada, a taxa de acerto geral garante sua aplicabilidade em classificações binárias.

Gabarito: sem gabarito confiável

### Q242 · #3377708 · FCC Analista Judiciário (TRT 15ª Região) 2025 · sem resposta

Uma Analista está desenvolvendo um modelo de aprendizado de máquina em Python 3, em condições ideais, Após dividir o conjunto de dados em treinamento e teste, deseja criar um pipeline no scikit-learn para pré-processamento e treino do modelo. O pipeline deve lidar com variáveis categóricas utilizando OneHotEncoder e treinar um modelo de árvore de decisão com os parâmetros padrão.

Isso pode ser feito com base no trecho de código abaixo.

from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.tree import DecisionTreeClassifier

pipeline = Pipeline ([
**I**

])

pipeline.fit (X_train, y_train)

A lacuna **I** deve ser corretamente preenchida com:

- **A)** ('encoder', OneHotEncoder (handle_unknown" 'error') ),  ('modelo', DecisionTreeRegressor ( ) )
- **B)** ('encoder', OneHotEncoder (sparse = 'False') ) ,  ('modelo', DecisionTreeRegressor (criterion =' gini'} )
- **C)** ('encoder', Label_Encoder ( ) ),  ('modelo', DecisionTreeClassifier ( ) )
- **D)** ('encoder', OneHotEncoder (handle_unknown=' ignore') ),  ('modelo', DecisionTreeClassifier ( ) )
- **E)** ('encoder', LabelBinarizer ( ) ),  ('modelo', DecisionTreeClassifier (maxdepth=) )

Gabarito: sem gabarito confiável

### Q243 · #2159009 · FCC Analista Judiciário (TRT 22ª Região) 2022 · sem resposta

A matriz de confusão é utilizada na avaliação de modelos de classificação, no contexto do aprendizado de máquina. Dentre as métricas que podem ser extraídas da matriz de confusão, que resumem a capacidade de um modelo de acertar suas predições, estão o percentual que foi predito:

**I.** Positivo corretamente sobre o total que de fato era positivo.

**II**. Negativo corretamente sobre o total que de fato era negativo.

**III. **Positivo sobre o total que de fato era negativo.

**IV.** Negativo sobre o total que de fato era positivo.

Os itens de **I **a** IV** correspondem, **correta** e respectivamente, a

- **A)** Verdadeiro Positivo − Verdadeiro Negativo − Falso Positivo − Falso Negativo.
- **B)** Falso Positivo − Verdadeiro Positivo − Verdadeiro Negativo − Falso Negativo.
- **C)** Falso Negativo − Verdadeiro Positivo − Falso Positivo − Verdadeiro Negativo.
- **D)** Verdadeiro Positivo − Falso Negativo − Verdadeiro Negativo − Falso Positivo.
- **E)** Falso Negativo − Falso Positivo − Verdadeiro Negativo − Verdadeiro Positivo.

Gabarito: sem gabarito confiável

### Q244 · #2167056 · FCC Analista Judiciário (TRT 23ª Região) 2022 · sem resposta

Em um projeto de análise de dados, uma Analista ficou responsável pela tarefa de fazer o agrupamento de clientes de uma empresa de telecomunicações em cinco grupos distintos.

A Analista realizou dois tipos de agrupamentos:

**I. **Cada cliente foi colocado em um único grupo dos cinco grupos definidos.

**II.** Cada cliente recebeu uma probabilidade de estar em um dos cinco grupos da empresa.

Os agrupamentos do tipo **I **e **II **são, correta e respectivamente:

- **A)** rotulado e não rotulado.
- **B)** não rotulado e rotulado.
- **C)** rígido (hard cluster) e suave (soft cluster).
- **D)** distinto (distinct cluster) e distribuído (distributed cluster).
- **E)** supervisionado e não supervisionado.

Gabarito: sem gabarito confiável

### Q258 · #3863455 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Um Fiscal de uma Secretaria da Fazenda está desenvolvendo um modelo para prever o ICMS esperado de empresas do setor varejista. Ele analisa variáveis como faturamento bruto, número de funcionários e volume de notas emitidas. Para garantir que o modelo seja robusto e resista a questionamentos técnicos, ele deve

- **A)** utilizar a correlação para medir a força da associação entre as variáveis e aplicar a regressão para modelar como o ICMS reage a variações no faturamento e outras variáveis, respeitando pressupostos como a análise de resíduos e a ausência de multicolinearidade.
- **B)** confiar que sistemas de Inteligência Artificial eliminam a necessidade de validação estatística, uma vez que a regressão múltipla automatizada gera coeficientes que ignoram a distribuição original dos dados e a relação entre as variáveis de entrada.
- **C)** utilizar o coeficiente de correlação para provar a causalidade direta, ou seja, demonstrar que o aumento no número de funcionários causa o aumento do ICMS, o que permite dispensar modelos de regressão complexos na malha fiscal.
- **D)** evitar o uso de regressão linear simples quando houver alta correlação entre variáveis independentes, pois esse fenômeno, chamado multicolinearidade, é restrito à regressão simples e impede a identificação de comportamentos atípicos.
- **E)** aplicar a regressão linear múltipla apenas se todas as variáveis explicativas tiverem correlação forte e positiva entre si, garantindo que o modelo de detecção de inconsistências não apresente margem de erro.

Gabarito: sem gabarito confiável

### Q287 · #3863448 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Uma SEFAZ faz a análise de milhões de notas fiscais eletrônicas com relações não lineares, presença de ruído e necessidade de reduzir autuações indevidas decorrentes de variância do modelo. Nesse cenário, o algoritmo adequado para ser utilizado é

- **A)** XGBoost, por maximizar ajuste aos dados sem necessidade de controle de profundidade.
- **B)** Sistema baseado em regras fiscais, por incorporar conhecimento especialista e reduzir ruído estatístico.
- **C)** Regressão Logística, por capturar relações não lineares sem engenharia de atributos.
- **D)** Classificador linear, por minimizar complexidade e manter desempenho em padrões heterogêneos.
- **E)** Random Forest, por reduzir variância via agregação de múltiplas árvores treinadas com amostragem.

Gabarito: sem gabarito confiável

## Python (Conceitos Gerais e Códigos) (10)

### Q188 · #3807946 · FCC Analista do Ministério Público de Sergipe 2026 · sem resposta

Durante o desenvolvimento de um sistema de triagem automática de denúncias em um Ministério Público, a equipe de MLOps precisa validar o desempenho de um modelo de Árvore de Decisão antes de integrá-lo ao pipeline de produção.

O código em Python abaixo mostra parte da rotina de treinamento e teste.

from sklearn.tree import DecisionTreeClassifier

from sklearn.model_selection import train_test_split

from sklearn.metrics import accuracy_score

import numpy as np

X = np.array([[2, 3], [5, 10], [1, 1], [4, 8], [3, 5], [6, 12]])

y = np.array([0, 1, 0, 1, 0, 1])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

arvore_decisao = DecisionTreeClassifier(max_depth=3)

arvore_decisao.fit(X_train, y_train)

**__I__**

print("Acurácia do modelo:", round(accuracy, 2))

Sabendo que o código será executado em condições ideias, a lacuna I deve ser preenchida, para avaliar corretamente o desempenho do modelo após o treinamento, com:

- **A)** accuracy = accuracy_score(X_train, arvore_decisao.predict(X_train))
- **B)** accuracy = accuracy_score(y_test, arvore_decisao.predict(X_test))
- **C)** accuracy = arvore_decisao.fit(X_test, y_test)
- **D)** accuracy = arvore_decisao.evaluate(X_train, y_train)
- **E)** accuracy = np.mean(arvore_decisao.predict(X_test))

Gabarito: sem gabarito confiável

### Q189 · #3569652 · FCC Analista Judiciário (TRT 2ª Região) 2025 · sem resposta

No sistema de controle de processos de um Tribunal, foi criada a função em Python, abaixo, para calcular a média do tempo de tramitação (em dias) dos processos julgados. No entanto, a função lança erro em tempo de execução.

def average_time(days_list):
total = 0
for day in days_list:
total += day
return total / len(days_list)

print(average_time(['100', '150', '200']))

Este código falha porque

- **A)** a soma total += day está tentando adicionar inteiros com strings.
- **B)** o Python não permite dividir um inteiro por um número de elementos.
- **C)** len(days_list) é inválido para listas de strings.
- **D)** a função deveria tratar explicitamente o caso de lista vazia.
- **E)** total precisa ser declarado como lista antes da iteração.

Gabarito: sem gabarito confiável

### Q190 · #3295450 · FCC Analista Judiciário (TRT 6ª Região) 2025 · sem resposta

Em um programa Python executando em condições ideais, se o conteúdo da variável nome estiver presente em uma lista contendo os valores “Alice” ou “Clara” deve ser exibida a mensagem “Bem-vinda”, senão deve ser exibida a mensagem “Olá”. Para isso deve ser utilizada a instrução:

- **A)** print (nome in ["Alice", "Clara"] ? "Bem-vinda" : "Olá")
- **B)** echo ($nome == "Alice" || $nome == "Clara") ? "Bem-vinda" : "Olá";
- **C)** print ("Bem-vinda" if nome in ["Alice", "Clara"] else "Olá")
- **D)** out.print (new List<string> {"Alice", "Clara"} .Contains(nome) ? "Bem-vinda" : "Olá");
- **E)** out.print (Arrays.asList ("Alice", "Clara") .contains (nome) ? "Bem-vinda" : "Olá";

Gabarito: sem gabarito confiável

### Q191 · #3229716 · FCC Técnico Judiciário (TRT 20ª Região) 2024 · sem resposta

Um técnico está processando grandes volumes de dados e precisa verificar se há valores duplicados em uma coleção de milhares de elementos. A ordem dos elementos não é importante, mas o processamento precisa ser o mais eficiente possível para identificar e eliminar quaisquer duplicatas. A estrutura de dados que deve ser usada em Python, nesse caso, é

- **A)** Pilhas (stack).
- **B)** Listas (list).
- **C)** Tuplas (tuple).
- **D)** Conjuntos (set).
- **E)** Dicionários (dict).

Gabarito: sem gabarito confiável

### Q192 · #3225983 · FCC Analista Judiciário (TRT 20ª Região) 2024 · sem resposta

Considere o código em Python abaixo que será executado em condições ideais.

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

iris = load_iris()
X = iris.data
y = iris.target

_**I**_

knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X_train, y_train)

y_pred = knn.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print(f"Acurácia do modelo: {accuracy * 100:.2f}%")

Para que o programa divida o conjunto de dados em treino e teste na proporção de 80% treino e 20% teste, a lacuna I deve ser **corretamente** preenchida por:

- **A)** X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
- **B)** X_train, X_test, y_train, y_test = test_train_split(X, y, train_size=0.8, random_state=42)
- **C)** x_train, x_test, y_train, y_test = train test_split(x, y, test_size=0.2, random_state(42))
- **D)** Y_train, Y_test, x_train, x_test = train test_split(Y, x, train_size=0.8)
- **E)** x_train, x_test, y_train, y_test = test train_split(x, y, train_size=0.8, random_state(0))

Gabarito: sem gabarito confiável

### Q193 · #2132605 · FCC Analista Judiciário (TRT 19ª Região) 2022 · sem resposta

Considere o código Python abaixo.

import json

x = '{ "nome":"Paulo", "idade":30, "cidade":"São Paulo"}'

Para converter o conteúdo de x para JSON e exibir a cidade devem-se utilizar, na sequência do código, os comandos

- **A)** y = json.loads(x)  print(y["cidade"])
- **B)** y = json.read(x)  print(y["cidade"])
- **C)** y = json.loads(x)  print[y("cidade")]
- **D)** y = json.read(x)  print(y => "cidade")
- **E)** y = json.convert(x)  print(y{"cidade"})

Gabarito: sem gabarito confiável

### Q194 · #2167408 · FCC Analista Judiciário (TRT 23ª Região) 2022 · sem resposta

Considere o código Python abaixo.

a = 1

b = 2

c = 4

x = 5

print((b >= a and not(c == 4)) or not(x > 3 and x < 10))

print((c != x-1 and (c <= 4)) or not(c < 3 or x < 5))

print(not(not(b == a+1 and not(c <= 4))))

Ao executar o código acima serão mostrados, um abaixo do outro, os valores

- **A)** True, False e False.
- **B)** False, True e True.
- **C)** True, True e True.
- **D)** False, True e False.
- **E)** False, False e True.

Gabarito: sem gabarito confiável

### Q195 · #2152893 · FCC Analista Judiciário (TJ CE) 2022 · sem resposta

Observe os dois trechos de código Python abaixo

Código 1:

class Tempo:

def print_tempo(tempo):

print('%.2d:%.2d:%.2d' % (tempo.hour, tempo.minute, tempo.second))

**I**

Código 2:

class Tempo:

def print_tempo(tempo):

print('%.2d:%.2d:%.2d' % (tempo.hour, tempo.minute, tempo.second))

**II**

Considere que foram executados estes comandos, antes de **I **e antes de **II**, em ambiente configurado em condições ideais:

>>> t1 = Tempo()

>>> t1.hour = 11

>>> t1.minute = 15

>>> t1.second = 00

É **correto **afirmar:

- **A)** Em **I **e em **II**, se for executado o comando >>> print_tempo(t1) o resultado será 11:15:00
- **B)** O Código 2 pode ser reescrito desta maneira equivalente:  class Tempo:  def print_tempo(self):  print('%.2d:%.2d:%.2d' % (self.hour, self.minute, self.second))
- **C)** Em **II**, se for executado o comando >>> print_tempo(t1) a função print_tempo apresentará como resultado 11:15:00
- **D)** Em **I**, se for executado o comando >>> Tempo.print_tempo(t1) o método print_tempo apresentará como resultado 11:15:00
- **E)** Em **II**, se for executado o comando >>> t1.print_tempo() o resultado apresentará erro.

Gabarito: sem gabarito confiável

### Q196 · #2023322 · FCC Técnico em Gestão Procuratorial (PGE AM) 2022 · sem resposta

Em um programa escrito em Python, uma série de dados foram inseridos no array cargos, por meio da instrução abaixo.

cargos = ["Advogado","Promotor", "Procurador", "Juiz", "Desembargador", "Ministro"];

Para colocar estes dados em ordem alfabética decrescente em um novo array chamado cargos_ordenados utiliza-se a instrução:

- **A)** for cargos_ordenados in cargos reverse True;
- **B)** cargos_ordenados = sorted(cargos,reverse=True);
- **C)** while cargos: cargos_ordenados = cargos- -;
- **D)** cargos_ordenados = descending(cargos);
- **E)** cargos_ordenados = ordered(cargos, descending=True);

Gabarito: sem gabarito confiável

### Q260 · #3863414 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Uma SEFAZ recebe uma lista de dicionários Python com {cnpj, valor_icms, status} e precisa totalizar o ICMS por CNPJ, desconsiderando registros com status != "VALIDO", sem bibliotecas externas. Nesse caso, a abordagem mais adequada é

- **A)** converter a lista em tuplas e aplicar reduce() sem filtragem, pois a redução substitui validações condicionais.
- **B)** implementar um dicionário acumulador por CNPJ, somando valor_icms apenas quando status == "VALIDO".
- **C)** ordenar a lista por CNPJ e aplicar sum() sobre todos os valores, assumindo que o status não altera o total.
- **D)** aplicar max() por CNPJ para representar o total devido, pois o maior lançamento reflete a arrecadação.
- **E)** converter os registros em set para remover duplicidades e então aplicar sum() nos valores remanescentes quando status == "VALIDO".

Gabarito: sem gabarito confiável

## (sem assunto) (9)

### Q256 · #3862879 · FCC Especialista em Regulação de Transporte (ARTESP) 2026 · sem resposta

No aprendizado de máquina, algoritmos baseados em aprendizado supervisionado são caracterizados por utilizar

- **A)** dados que não possuem rótulos, sem necessidade de treino e de teste.
- **B)** processamento apenas de imagens.
- **C)** dados sempre aleatórios e desorganizados.
- **D)** modelos que não passam por validação.
- **E)** dados rotulados, onde o modelo aprende a prever uma saída conhecida.

Gabarito: sem gabarito confiável

### Q259 · #3862903 · FCC Especialista em Regulação de Transporte (ARTESP) 2026 · sem resposta

O algoritmo K-Means é um modelo de aprendizado de máquina que realiza

- **A)** regressão linear.
- **B)** classificação supervisionada.
- **C)** rede neural convolucional.
- **D)** agrupamento não supervisionado.
- **E)** validação cruzada.

Gabarito: sem gabarito confiável

### Q265 · #3862899 · FCC Especialista em Regulação de Transporte (ARTESP) 2026 · sem resposta

O comando library(ggplot2) na linguagem R

- **A)** cria uma biblioteca chamada ggplot2 para execução de scripts.
- **B)** instala o pacote ggplot2 na sessão atual.
- **C)** carrega o pacote ggplot2 para uso na sessão atual.
- **D)** remove o pacote ggplot2 do sistema.
- **E)** abre um painel gráfico 3D.

Gabarito: sem gabarito confiável

### Q267 · #3823866 · FCC Gestor Governamental - Planejamento, Orçamento e Gestão (SEPLAG PE) 2026 · sem resposta

Em um laboratório de ciência de dados voltado ao setor público, três equipes desenvolvem soluções distintas baseadas em aprendizado de máquina, elencadas com os itens I, II e III.

I.** Uma equipe cria um modelo que identifica se solicitações de serviços enviadas por cidadãos pertencem às categorias saúde, educação ou segurança pública, com base no texto da mensagem.

II.** Outra equipe desenvolve um modelo que prevê o valor estimado de arrecadação tributária para o próximo mês, considerando dados históricos e indicadores econômicos.

III.** A terceira equipe elabora um modelo que segmenta municípios com perfis socioeconômicos semelhantes.

Com base nos conceitos fundamentais de aprendizado de máquina, os tipos de algoritmos utilizados nas soluções correspondem a:

- **A)** I. Classificação – II. Regressão – III. Agrupamento.
- **B)** I. Regressão – II. Agrupamento – III. Classificação.
- **C)** I. Agrupamento – II. Classificação – III. Regressão.
- **D)** I. Regressão – II. Classificação – III. Agrupamento.
- **E)** I. Classificação – II. Agrupamento – III. Regressão.

Gabarito: sem gabarito confiável

### Q275 · #3863472 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Uma Secretaria da Fazenda está implantando um ambiente analítico para acompanhar a arrecadação de ICMS ao longo dos anos. O objetivo é permitir análises por período, contribuinte, atividade econômica e localidade, bem como cálculos de totais, médias e comparações temporais. O time de TI optou por utilizar modelagem dimensional, avaliando o uso de Star Schema e Snowflake Schema conforme as necessidades de desempenho e manutenção do modelo. Nessa avaliação, o time observou que

- **A)** o Snowflake Schema elimina a necessidade de chaves substitutas nas dimensões, pois prioriza chaves naturais oriundas dos sistemas transacionais, garantindo consistência entre os dados operacionais e o ambiente analítico fiscal.
- **B)** a modelagem dimensional organiza os eventos de arrecadação em uma tabela fato contendo métricas, enquanto dimensões fornecem o contexto analítico; no Star Schema essas dimensões se ligam diretamente à tabela fato de forma desnormalizada, enquanto no Snowflake Schema algumas dimensões são normalizadas para representar hierarquias, com impacto em desempenho e manutenção.
- **C)** a tabela que registra cada documento fiscal com seu respectivo valor de ICMS deve ser modelada como dimensão, pois concentra atributos descritivos relevantes ao negócio, enquanto as informações de tempo e contribuinte devem compor tabelas fato para viabilizar agregações e análises cruzadas no ambiente analítico.
- **D)** as dimensões no Star Schema são obrigatoriamente normalizadas em múltiplas tabelas para representar hierarquias como tempo e localização, reduzindo redundância e aumentando a eficiência das consultas analíticas em ambientes de grande volume de dados fiscais.
- **E)** a modelagem dimensional pressupõe que métricas como valor arrecadado e quantidade de documentos sejam armazenadas em tabelas separadas por tipo de análise, evitando a centralização em uma única tabela fato e facilitando o controle de integridade referencial.

Gabarito: sem gabarito confiável

### Q276 · #3975953 · FCC Auditor Fiscal da Receita Estadual (SEFAZ GO) 2026 · sem resposta

Diante da integração de cadastros de contribuintes provenientes de múltiplos sistemas fiscais, sujeitos a divergências semânticas em relação à Classificação Nacional de Atividades Econômicas (CNAE), abreviações e classificações internas, e visando garantir rastreabilidade para auditoria e reprocessamento, a técnica de pré-processamento adequada ao cenário apresentado é

- **A)** a remoção de registros divergentes para reduzir ruído, aplicando regra de survivorship para definição do registro mestre.
- **B)** a compressão de dados históricos antes das validações para reduzir volume de processamento.
- **C)** a padronização sintática (caixa, acentos, máscara) de campos textuais antes da carga analítica.
- **D)** a deduplicação baseada nas chaves primárias dos sistemas de origem, mantendo divergências irreconciliáveis.
- **E)** o enriquecimento semântico com dicionários de referência e regras de correspondência versionadas e auditáveis.

Gabarito: sem gabarito confiável

### Q278 · #3823833 · FCC Gestor Governamental - Planejamento, Orçamento e Gestão (SEPLAG PE) 2026 · sem resposta

Considere o programa em Python abaixo criado por um Gestor da SEPLAG

# Dados de Orçamento (Área, Orçado, Realizado)

dados_orcamento = [

("Saúde", 15000, 15500), ("Educação", 22000, 21800), ("Segurança", 8000, 8500), ("Previdência", 10000, 10100) ]

print("--- ANÁLISE ORÇAMENTÁRIA ESTADUAL (Em Milhões de BRL) ---")

print("{:<15} {:<10} {:<10} {:<10}".format("ÁREA", "ORÇADO", "REALIZADO",

"DESVIO", "VARIAÇÃO %"))

print("-" * 55)

desvios_percentuais = []

for area, orcado, realizado in dados_orcamento:

desvio = realizado - orcado

variacao_perc = (desvio / orcado) * 100

desvios_percentuais.append((area, desvio, variacao_perc))

desvio_str = f"{desvio:,.0f}" variacao_str = f"{variacao_perc:+.2f}%"

print("{:<15} {:<10,.0f} {:<10,.0f} {:<10} {:<10}".format( area, orcado, realizado, desvio_str, variacao_str ))

maior_estouro = I

maior_economia = II

print("\nRESUMO GERENCIAL:")

print(f"1. Maior Estouro Orçamentário (Gasto Extra): {maior_estouro[0]} | Desvio: +R${maior_estouro[1]:,.0f} milhões.")

print(f"2. Maior Economia (Abaixo do Orçado): {maior_economia[0]} | Desvio: R${maior_economia[1]:,.0f} milhões.")

Sabendo que o programa será executado em condições ideais e que sua lógica deve ser mantida, as lacunas I e II devem ser, correta e respectivamente, preenchidas com

- **A)** media(desvios_percentuais, key=lambda x: x[1]) e media(desvios_percentuais, key=lambda y: y[1])
- **B)** max(desvios_percentuais, key=lambda x: x[1]) e min(desvios_percentuais, key=lambda x: x[1])
- **C)** min(desvios_percentuais, key=lambda x: x[1]) e max(desvios_percentuais, key=lambda x: x[1])
- **D)** max(desvios_percentuais, key=lambda x: x[1]) e min(desvios_percentuais, key=lambda y: y[1])
- **E)** avg(desvios_percentuais, key=lambda y: y[1]) e avg(desvios_percentuais, key=lambda y: y[1])

Gabarito: sem gabarito confiável

### Q283 · #3905738 · FCC Analista do Ministério Público de Sergipe 2026 · sem resposta

O Ministério Público está conduzindo a migração de dados de processos judiciais de um sistema legado para um novo sistema de gestão, no qual existem diferenças de formatos de campos, codificação de textos e regras de integridade. O sucesso do projeto depende da implementação de um processo de mapeamento, transformação e validação dos dados. Por isso, a ação mais adequada nesse cenário é:

- **A)** Implementar o fluxo ETL, contemplando mapeamento detalhado de atributos, transformações de formatos divergentes e validação de integridade, garantindo que somente registros corretos e íntegros sejam carregados no novo sistema.
- **B)** Mapear os campos entre origem e destino e priorizar a migração de valores principais, deixando atributos secundários (como observações e anotações de decisões judiciais) para serem tratados em uma segunda fase.
- **C)** Concentrar o esforço de transformação nos atributos que impactam diretamente as chaves primária e estrangeira, assegurando o relacionamento mínimo entre tabelas, uma vez que os demais dados textuais ou numéricos serão autovalidados.
- **D)** Realizar a extração de dados e aplicar transformações apenas no momento da carga, utilizando procedures no banco de destino para ajustar formatos e validar regras de negócio de forma incremental.
- **E)** Utilizar ferramentas de ETL para a parte de transformação de formatos divergentes (como datas e códigos) e manter a validação de integridade e consistência como responsabilidade de rotinas manuais posteriores.

Gabarito: sem gabarito confiável

### Q289 · #3862890 · FCC Especialista em Regulação de Transporte (ARTESP) 2026 · sem resposta

Na linguagem de programação Python, o Pandas é

- **A)** uma biblioteca usada para manipulação e análise de dados tabulares.
- **B)** um módulo para gerar gráficos 3D.
- **C)** um ambiente de desenvolvimento de testes estatísticos avançados.
- **D)** um sistema operacional de dados.
- **E)** um framework para inteligência artificial e linguagem natural.

Gabarito: sem gabarito confiável

## Definições e Funções de Data Warehouse e Data Mart (8)

### Q115 · #3365820 · FCC Auditor Municipal de Controle Interno (CGM SP) 2025 · sem resposta

A Prefeitura Municipal implementou um sistema de Business lntelligence (BI) para melhorar a análise e a transparência dos dados financeiros e administrativos, com o objetivo de facilitar o trabalho de auditoria. Essa implementação envolveu o uso da ferramenta

- **A)** Cube Analytics, porque ela elimina a necessidade de criar dashboards e relatórios extensos de auditoria, pois os dados são organizados automaticamente e integrados nas plataformas de BI de mercado e os painéis são exibidos seletivamente quando habilitados nas opções residentes.
- **B)** Pivot Processing, porque ela tem a vantagem de poder ser substituída por planilhas individuais quando usada no processo de BI downsizing. Nesse caso, o Data Warehouse utilizado deve conter a configuração de Individual lntegrated Business Application.
- **C)** Data Mart, porque ela serve para criar relatórios automáticos de auditoria diretamente das fontes de dados originais. sem a necessidade de integração. Sua carga é feita por ferramentas do tipo Automatic AI Extractor.
- **D)** Data Warehouse, porque ela organiza e integra dados de diversas fontes em uma base centralizada e estruturada, garantindo maior confiabilidade e acessibilidade para análises de auditoria.
- **E)** OLAP, porque ela armazena dados financeiros em backups na nuvem e serve para aplicação em análises dinâmicas quando integrada com ferramentas de auditoria, tipo Desktop Analytics Interface.

Gabarito: sem gabarito confiável

### Q116 · #2454942 · FCC Analista Ministerial (MPE PB) 2023 · sem resposta

Um Data Warehouse

- **A)** de duas camadas divide as fontes de dados tangíveis em dois segmentos: os dados transacionais, utilizados unicamente por ferramentas analíticas, e os dados operacionais, utilizados exclusivamente por ferramentas de Data Mining.
- **B)** trabalha com metadados, que definem níveis de acesso que permitem aos usuários transferir dados, sendo também usados para dividir as informações por departamento ou dentro de visões necessárias para os diferentes usuários.
- **C)** cujo schema é baseado no modelo Star, permite a decomposição de uma ou mais dimensões que possuem hierarquias, sendo o mais utilizado por ser de baixa complexidade.
- **D)** oferece consultas com nível de granularidade da tabela fato variável, de forma que quanto maior a granularidade, maior o nível de detalhamento e quanto menor a granularidade, menor o nível de detalhamento da informação.
- **E)** possui como característica a não volatilidade, ou seja, os dados ficam disponíveis para consulta, não sendo estes alterados quando novas informações são carregadas.

Gabarito: sem gabarito confiável

### Q117 · #2820183 · FCC Analista Judiciário (TJ BA) 2023 · sem resposta

Considere que o Tribunal de Justiça pretende executar análises em subconjuntos de um grande conjunto de dados armazenados em um data warehouse. Para simplificar e agilizar as análises, um Analista implementou partes ou segmentos menores desse data warehouse, que são chamados de

- **A)** star schemas.
- **B)** data lakes.
- **C)** snow flakes.
- **D)** oltps.
- **E)** data marts.

Gabarito: sem gabarito confiável

### Q118 · #877591 · FCC Auditor Fiscal (SEFAZ BA) 2019 · sem resposta

Nos sistemas transacionais, os dados sofrem diversas alterações como inclusão, alteração e exclusão. Antes de serem carregados no ambiente de um
Data Warehouse, os dados são filtrados e limpos, de forma a gerarem informação útil. Após esta etapa, esses dados

- **A)** ficam disponíveis para a mineração em tempo real, pois tais dados são constantemente atualizados a partir da chave de tempo que indica o dia em que foram extraídos dos sistemas transacionais.
- **B)** podem sofrer operações de consulta, mas, devido a sua não volatilidade, não podem ser alterados, não havendo necessidade de bloqueio por concorrência de usuários ao seu acesso.
- **C)** são reunidos a partir de diversas fontes de dados, o que facilita muito o trabalho do analista, embora este tenha que lidar com a grande redundância das informações.
- **D)** ficam ordenados pela data da extração do sistema transacional, sendo necessárias técnicas de data mining para fazer a sua recuperação orientada por assunto.
- **E)** são classificados somente pelo assunto principal de interesse da organização. Por exemplo, em uma organização de arrecadação de impostos, os dados são organizados pelo cadastro de contribuintes que possuem impostos a recolher.

Gabarito: sem gabarito confiável

### Q119 · #877709 · FCC Auditor Fiscal (SEFAZ BA) 2019 · sem resposta

Um Auditor da SEFAZ-BA, observando as necessidades da organização, propôs um Data Warehouse (DW) com as seguintes características:

− na camada de dados resumidos ficam os dados que fluem do armazenamento operacional, que são resumidos na forma de campos que possam ser utilizados pelos gestores de forma apropriada.

− na segunda camada, ou no nível de dados históricos, ficam todos os detalhes vindos do ambiente operacional, em que se concentram grandes volumes de dados.

Com esta organização, os tipos de consulta analítica de maior frequência acessariam os dados resumidos, mais compactos e de mais fácil acesso e, em situações em que seja necessário um maior nível de detalhe, utilizar-se-iam os dados históricos.

O Auditor propôs um DW

- **A)** que oferece maior nível de detalhes, ou seja, alto nível de granularidade.
- **B)** que oferece menor nível de detalhes, ou seja, baixo nível de granularidade.
- **C)** com nível duplo de granularidade.
- **D)** com OLAP integrado.
- **E)** com data marts geminados.

Gabarito: sem gabarito confiável

### Q120 · #719947 · FCC Auditor Fiscal da Receita Estadual (SEF SC) 2018 · sem resposta

As aplicações de Business Intelligence, nas últimas décadas, se utilizam de dados multidimensionais, armazenados em Data Warehouse, para gerar visões de negócios baseados em análises

- **A)** descritivas, diagnósticas, preditivas e prescritivas.
- **B)** prescritivas, preditivas e diagnósticas, apenas.
- **C)** preditivas, prescritivas e descritivas, apenas.
- **D)** diagnósticas, descritivas e preditivas, apenas.
- **E)** descritivas, diagnósticas e prescritivas, apenas.

Gabarito: sem gabarito confiável

### Q121 · #719512 · FCC Auditor Fiscal da Receita Estadual (SEF SC) 2018 · sem resposta

Para responder à questão, considere o seguinte caso hipotético:

Um Auditor da Receita Estadual pretende descobrir, após denúncia, elementos que possam caracterizar e fundamentar a possível existência de fraudes, tipificadas como sonegação tributária, que vêm ocorrendo sistematicamente na arrecadação do ICMS.

A denúncia é que, frequentemente, caminhões das empresas Org1, Org2 e Org3 não são adequadamente fiscalizados nos postos de fronteiras. Inobservâncias de procedimentos podem ser avaliadas pelo curto período de permanência dos caminhões dessas empresas na operação de pesagem, em relação ao período médio registrado para demais caminhões.

Para caracterizar e fundamentar a existência de possíveis fraudes, o Auditor deverá coletar os registros diários dos postos por, pelo menos, 1 ano e elaborar demonstrativos para análises mensais, trimestrais e anuais.

Para permitir uma análise coerente, após a denúncia, a concepção de um modelo de dados multidimensional do tipo esquema estrela (star schema), em um Data Warehouse, deve registrar os elementos de dados: identificação do posto, empresa, data da pesagem e tempo de permanência.

Considerando os conceitos fatos e dimensões, os elementos de dados classificados como dimensões são, apenas,

- **A)** identificação do posto, data da pesagem e tempo de permanência.
- **B)** empresa, data da pesagem e tempo de permanência.
- **C)** identificação do posto e empresa.
- **D)** identificação do posto, empresa e data da pesagem.
- **E)** empresa e data da pesagem.

Gabarito: sem gabarito confiável

### Q284 · #3905655 · FCC Analista do Ministério Público de Sergipe 2026 · sem resposta

Um Ministério Público estabeleceu como meta o aprimoramento da gestão processual. Para atingir esse objetivo, a equipe de tecnologia da informação precisa analisar o vasto volume de dados históricos de processos para identificar gargalos, prever a duração de ações judiciais e gerar relatórios estratégicos para os magistrados.

Considerando os conceitos de Business Intelligence (BI), Data Warehouse e Data Mining, a abordagem mais adequada e tecnicamente correta para a equipe atingir esses objetivos é

- **A)** migrar todos os dados para um sistema de BI, que automaticamente fará a mineração de dados sem a necessidade de um Data Warehouse, pois o BI já possui um motor de processamento embutido que elimina a necessidade de um repositório centralizado.
- **B)** utilizar ferramentas de Business Intelligence (BI) diretamente nas bases de dados operacionais do Ministério para realizar a mineração de dados e gerar relatórios em tempo real, pois isso elimina a necessidade de um repositório de dados dedicado.
- **C)** implementar um Data Warehouse para consolidar os dados históricos de diversas fontes, utilizar técnicas de Data Mining para descobrir padrões e prever a duração dos processos, e, por fim, empregar ferramentas de Business Intelligence (BI) para visualizar e comunicar essas descobertas aos gestores em painéis e relatórios.
- **D)** usar o Data Mining apenas para a criação de painéis e relatórios básicos, enquanto o Data Warehouse seria utilizado para a entrada de dados de processos em tempo real, uma vez que sua estrutura é otimizada para transações.
- **E)** automatizar a coleta de dados com ferramentas de Business Intelligence, que também são responsáveis por realizar a mineração de dados sem a necessidade de um Data Warehouse, pois o BI possui um motor de processamento embutido para essa finalidade.

Gabarito: sem gabarito confiável

## OLAP e suas diferenças com OLTP (7)

### Q137 · #3846461 · FCC Auditor Fiscal de Receita Estadual (SEFAZ SP) 2026 · sem resposta

Uma base tributária de uma SEFAZ é analisada por meio de um cubo OLAP de arrecadação de ISS, com as seguintes dimensões: Ano, Município, Atividade econômica, Regime tributário e Contribuinte. Em uma reunião, um analista parte de uma visão agregada da arrecadação anual por município, em seguida, navega para uma visão mensal e depois para uma visão por contribuinte dentro de um município específico, mantendo as demais dimensões fixas. Do ponto de vista conceitual em OLAP, essa sequência de operações é um exemplo de

- **A)** Roll-up sobre a dimensão Município, detalhando contribuinte em um município, ano e mês específicos.
- **B)** Slice na dimensão Regime tributário, fixando um único valor dessa dimensão.
- **C)** Drill-down nas hierarquias das dimensões Tempo e Contribuinte, detalhando de ano para mês e depois para contribuinte em um município específico.
- **D)** Dice nas dimensões Município e Atividade econômica, selecionando subconjuntos específicos em cada uma.
- **E)** Pivot entre as dimensões Ano e Município, apenas alterando linhas e colunas do relatório em um município específico.

Gabarito: sem gabarito confiável

### Q138 · #3204283 · FCC Analista de Processos Organizacionais (BAHIAGÁS) 2024 · sem resposta

O OLAP (Online Analytical Processing) é

- **A)** um software de chatbo! projetado para interagir com usuários e fornecer informações ou assistência.
- **B)** uma tecnologia de armazenamento de dados que permite análise multidimensional rápida e flexivel.
- **C)** uma técnica de mineração de dados usada para descobrir padrões e tendências em grandes conjuntos de dados.
- **D)** um tipo de automação de processos que utiliza robôs para executar tarefas repetitivas em sistemas digitais.
- **E)** uma linguagem de programação amplamente utilizada para análise de dados e desenvolvimento de modelos preditivos.

Gabarito: sem gabarito confiável

### Q139 · #2820182 · FCC Analista Judiciário (TJ BA) 2023 · sem resposta

Considere um data warehouse com dados de entradas de processos, entre outras informações. Para saber quantas ocorrências de entradas de processos por ano, por semestre, por trimestre, por mês e por dia, um Analista realiza diversas análises com ferramenta OLAP em tabelas fato correlacionadas, utilizando a dimensão tempo. Em um dado instante, durante a análise, ele decide pular um nível intermediário dentro dessa mesma dimensão, por exemplo passando de ano direto para trimestre, sem passar por semestre. Para isso ele deve utilizar

- **A)** roll on.
- **B)** drill across.
- **C)** pivot.
- **D)** slice and dice.
- **E)** drill up.

Gabarito: sem gabarito confiável

### Q140 · #987972 · FCC Analista de Tecnologia da Informação (SANASA) 2019 · sem resposta

Considere que um Analista da SANASA está usando uma ferramenta OLAP para realizar uma operação de análise multidimensional em um DW, operando em condições ideais. Após analisar os dados de abastecimento de água por bairros da cidade, passou imediatamente a analisar a informação por ano, em outra dimensão. O Analista realizou uma operação

- **A)** drill through.
- **B)** roll down.
- **C)** drill across.
- **D)** drill up.
- **E)** roll through.

Gabarito: sem gabarito confiável

### Q141 · #985401 · FCC Analista de Tecnologia da Informação (SANASA) 2019 · sem resposta

No contexto de Business Intelligence – BI, uma Agência de Abastecimento de Águas implementou um cubo de informações cujas dimensões são:

**−** “o que” (ex. = reparo de tubulação),

**−** “quando” (ex. primeiro trimestre de 2019) e

**− **“onde” (ex. Capivari).

Diversas consultas podem daí derivar mediante acesso a essas dimensões a partir da base que hospeda o cubo. Duas delas, feitas por um Analista de TI que desejava saber o v alor dos serviços prestados, foram:

**−** Obter informações do serviço troca de tubulação sem restrição de quando e onde.

**− **Sumarizar as informações mensais em grupos trimestrais.

As operações de consultas por ele corretamente realizadas sobre o cubo foram, respectivamente,

- **A)** ranking e drill through.
- **B)** dicing e drill down.
- **C)** pivoting e slicing.
- **D)** slicing e roll Up.
- **E)** drill across e ranking.

Gabarito: sem gabarito confiável

### Q142 · #719513 · FCC Auditor Fiscal da Receita Estadual (SEF SC) 2018 · sem resposta

Para responder à questão, considere o seguinte caso hipotético:

Um Auditor da Receita Estadual pretende descobrir, após denúncia, elementos que possam caracterizar e fundamentar a possível existência de fraudes, tipificadas como sonegação tributária, que vêm ocorrendo sistematicamente na arrecadação do ICMS.

A denúncia é que, frequentemente, caminhões das empresas Org1, Org2 e Org3 não são adequadamente fiscalizados nos postos de fronteiras. Inobservâncias de procedimentos podem ser avaliadas pelo curto período de permanência dos caminhões dessas empresas na operação de pesagem, em relação ao período médio registrado para demais caminhões.

Para caracterizar e fundamentar a existência de possíveis fraudes, o Auditor deverá coletar os registros diários dos postos por, pelo menos, 1 ano e elaborar demonstrativos para análises mensais, trimestrais e anuais.

O Auditor poderá fazer análises de pesagens diversas a partir de operações feitas sobre o cubo de dados multidimensional do Data Warehouse, por exemplo, trocar a ordem, ou aumentar ou diminuir a granularidade dos dados em análise, entre outras, como é o caso do uso da operação OLAP

- **A)** drill down, que permite ao Auditor aumentar o nível de detalhe de análise das informações de pesagens.
- **B)** drill off, que permite ao Auditor mudar o foco dimensional de análise das informações de pesagens.
- **C)** pivot, que permite ao Auditor pular um intervalo dimensional de análise das informações de pesagens.
- **D)** drill accross, que permite ao Auditor mudar o escopo de análise das informações de pesagens, filtrando e rearranjando determinadas partes do cubo de dados.
- **E)** roll out, que permite ao Auditor diminuir o nível de detalhe de análise das informações de pesagens.

Gabarito: sem gabarito confiável

### Q277 · #3975952 · FCC Auditor Fiscal da Receita Estadual (SEFAZ GO) 2026 · sem resposta

Tendo em vista uma Secretaria Estadual que analisa o ICMS por contribuinte, período fiscal e região, e que precisa permitir aos auditores comparar no menor tempo possível valores consolidados e detalhados entre níveis temporais (ano → mês → dia), a operação de OLAP que atende ao requisito apresentado é a

- **A)** utilização de roll-up na dimensão região, agregando de postos fiscais para o nível estadual.
- **B)** criação de visão materializada relacional, substituindo navegação multidimensional por SQL agregado.
- **C)** execução de drill-down na dimensão tempo, navegando de agregações anuais para mensais e diárias.
- **D)** aplicação de slice na dimensão contribuinte, parametrizando o cubo a um único CNPJ para inspeção individual.
- **E)** realização de dice aplicando filtros simultâneos de período e tipo de operação, preservando a granularidade.

Gabarito: sem gabarito confiável

## Conceitos de Big Data (7)

### Q154 · #2858596 · FCC Técnico Judiciário (TRT 15ª Região) 2023 · sem resposta

A era digital trouxe uma quantidade enorme de dados para o mundo, o que tornou o Big Data uma preocupação cada vez mais importante para empresas e organizações em diversos países. Para entender e aproveitar ao máximo as informações disponíveis, é fundamental conhecer os chamados “5 V's” desse complexo conjunto de dados, que são: Volume, Velocidade,

- **A)** Versatilidade, Volatilidade e Valor.
- **B)** Variedade, Veracidade e Valor.
- **C)** Variedade, Vencimento e Vertente.
- **D)** Veracidade. Vertente e Valor.
- **E)** Valor, Verificação e Versatilidade.

Gabarito: sem gabarito confiável

### Q155 · #2022802 · FCC Técnico em Gestão Procuratorial (PGE AM) 2022 · sem resposta

Big Data, Data Science e Internet of Things (IoT) são termos relacionados. É correto afirmar que:

- **A)** À medida que mais elementos de tecnologia são integrados com o ecossistema de IoT, produzindo dados não estruturados, torna-se mais difícil organizar e transformar o enorme volume de dados usando técnicas convencionais de analytics; desta forma, recomenda-se o uso de técnicas de Data Science voltadas à IoT para escalar e analisar os dados produzidos pela IoT.
- **B)** O termo Big Data surgiu para descrever a gigantesca quantidade de dados produzidos pela Era Digital, em geral volumes expressos em PentaBytes (250 bytes), em Hexabytes (2060 bytes) ou sextilhões de dados, crescendo para ZettaBytes e acima. Mas, muito além do volume, o grande interesse em Big Data está em seu potencial econômico.
- **C)** A Data Science gera uma matriz de dispositivos conectados à internet que transferem dados entre si para alterar seu desempenho, o conhecido Big Data. Estes dados são gerados por ações automatizadas, sem intervenção ou inserção humana. O Big Data tem 4 elementos principais, conhecidos por SPAM: Sensores, Processamento de redes, Análise de dados e Monitoramento do sistema.
- **D)** A IoT envolve a aplicação de algoritmos para obter insights e examinar grandes conjuntos de dados para procurar correlações significativas. O foco da IoT está na inferência, que é o processo de derivar conclusões baseadas no que o cientista de dados ainda desconhece.
- **E)** A Data Science, também conhecida como Machine Learning, estuda como permitir que os computadores resolvam problemas sem serem explicitamente programados para resolvê-los passo a passo. Para isso, abrange uma variedade de métodos de aprendizado supervisionado, hiper supervisionado e não supervisionado.

Gabarito: sem gabarito confiável

### Q156 · #1236239 · FCC Analista Legislativo (ALAP) 2020 · sem resposta

Atualmente, diversos dados são coletados pelos sistemas digitais de empresas na internet para constituir Big Data com conteúdo sobre os resultados alcançados por seus produtos e serviços, prestígio da imagem da organização e seus representantes. Porém, parte desses dados pode ser falsa ou manipulada por internautas. O tratamento dos dados, a fim de qualificá-los antes de disponibilizá-los para a tomada de decisão na empresa, segundo o conceito das cinco dimensões “V” de avaliação de um Big Data, se refere

- **A)** ao valor.
- **B)** à variedade.
- **C)** à veracidade.
- **D)** à velocidade.
- **E)** ao volume.

Gabarito: sem gabarito confiável

### Q157 · #719946 · FCC Auditor Fiscal da Receita Estadual (SEF SC) 2018 · sem resposta

No âmbito da ciência de dados na definição de Big Data, utilizam-se características ou atributos que alguns pesquisadores adotam como sendo os cinco Vs. Porém, a base necessária para o reconhecimento de Big Data é formada por três propriedades:

- **A)** valor, velocidade e volume.
- **B)** valor, veracidade e volume.
- **C)** variedade, velocidade e volume.
- **D)** variedade, valor e volume.
- **E)** velocidade, veracidade e volume.

Gabarito: sem gabarito confiável

### Q158 · #674692 · FCC Auditor Público Externo (TCE-RS) 2018 · sem resposta

Um sistema de Big Data costuma ser caracterizado pelos chamados 3 Vs, ou seja, volume, variedade e velocidade.

Por variedade entende-se que

- **A)** há um grande número de tipos de dados suportados pelo sistema.
- **B)** há um grande número de usuários distintos acessando o sistema.
- **C)** os tempos de acesso ao sistema apresentam grande variação.
- **D)** há um grande número de tipos de máquinas acessando o sistema.
- **E)** os tamanhos das tabelas que compõem o sistema são muito variáveis.

Gabarito: sem gabarito confiável

### Q159 · #719910 · FCC Auditor Fiscal da Receita Estadual (SEF SC) 2018 · sem resposta

As soluções em Big Data Analytics, usadas, por exemplo, pela Fazenda Pública principalmente para evitar sonegações de tributos, trabalham com algoritmos complexos, agregando dados de origens diversas, relacionando-os e gerando conclusões fundamentais para a tomada de decisões. Na execução dessas análises pelos auditores, considere:

**I.** Dados estruturados.

**II.** Dados semiestruturados.

**III**. Dados não estruturados.

**IV.** Dados brutos, não processados.

**V.** Esquemas de dados gerados no momento da gravação.

Sobre um repositório de armazenamento, que contenha uma grande quantidade de dados a ser examinada, deverão ser utilizados APENAS os que constam de

- **A)** **I, III **e** IV**.
- **B)** **I, II, III** e** V**.
- **C)** **III, IV** e** V.**
- **D)** ** I, II, III** e** IV.**
- **E)** **I, II, IV** e **V.**

Gabarito: sem gabarito confiável

### Q272 · #3823537 · FCC Gestor Governamental (SCGE PE) 2026 · sem resposta

Em um Programa Estadual de Modernização Administrativa, órgãos públicos integraram bases de dados de diferentes secretarias, com o objetivo de gerar indicadores sociais, otimizar políticas públicas e melhorar a transparência das ações governamentais. A partir dessas informações integradas, gestores passaram a tomar decisões mais assertivas e direcionadas às reais necessidades da população. Esse cenário exemplifica o atributo do Big Data relacionado

- **A)** à veracidade.
- **B)** ao valor.
- **C)** ao volume.
- **D)** à velocidade.
- **E)** à variedade.

Gabarito: sem gabarito confiável

## Ferramentas de Business Intelligence e Visualização de Dados (Power BI, Qlik, Tableau, etc.) (7)

### Q170 · #3561378 · FCC Auditor Fiscal da Fazenda Estadual (SEFAZ PI) 2025 · sem resposta

Durante o desenvolvimento de dashboards gerenciais em uma Secretaria da Fazenda, foi necessário integrar dados oriundos de sistemas distintos: sistema de arrecadação tributária, sistema de fiscalização eletrônica e planilhas manuais de acompanhamento operacional, dentre outros. Uma Auditora Fiscal utilizou o Power BI e o Tableau, seguindo a seguinte orientação:

- **A)** No Tableau e no Power BI, a definição de medidas DAX ou cálculos LOD são cruciais em operações que exigem cruzamento de múltiplas fontes de dados, pois tais recursos permitem o controle da granularidade que se deseja computar: em um nível mais granular (EXCLUDE), menos granular (INCLUDE) ou em um nível independente (FIXED).
- **B)** No Power BI, quando o ambiente integra diferentes fontes de dados é uma boa prática usar o Power Query, que utiliza a linguagem de script M, para realizar transformações, normalização de dados e padronização de tipos antes do carregamento dos dados no modelo analítico.
- **C)** No Power BI, o uso de colunas calculadas que utilizam fórmulas DAX (Data Analysis Execution) é a prática mais indicada para otimizar o desempenho de consultas em grandes volumes de dados integrados, pois essas colunas armazenam os cálculos diretamente na fonte.
- **D)** No Tableau, a criação de unions entre fontes de dados publicadas pode ser realizada sobre quaisquer grandes volumes de dados, visto que o processamento ocorre sempre na camada de visualização, não afetando a performance. Além disso, ao se alterar o tipo de dados depois de unir as tabelas, a união será mantida.
- **E)** No Power BI, os dados carregados em memória por meio do modo Import podem ser automaticamente atualizados em tempo real, sem necessidade de configuração adicional no serviço online, através de arquivos .pbix, que armazenam entre 1 PB e 10 PB de dados.

Gabarito: sem gabarito confiável

### Q171 · #3551874 · FCC Agente de Tributos da Fazenda Estadual (SEFAZ PI) 2025 · sem resposta

Uma Secretaria da Fazenda esta implementando um sistema de BI para melhorar o monitoramento das arrecadações tributarias e a identificação de possíveis inconsistências fiscais. Para isso, a equipe esta utilizando o Power BI e o Tableau. Com essas ferramentas, a equipe pode

- **A)** criar dashboards interativos para visualização dinâmica de indicadores fiscais, de forma a segmentar dados por filtros (como período, localidade e tipo de tributo), realizar análises comparativas e drill-down, além de análises preditivas para identificar padrões e detectar fraudes.
- **B)** extrair métricas financeiras e fiscais automaticamente dos sistemas transacionais e importá-las sem necessidade de ajustes, pois todas as regras de cálculo e interpretação dos dados são padronizadas nas duas ferramentas, a partir da origem da informação.
- **C)** processar e transformar os dados coletados diretamente nos painéis de análise, sem realizar integração com fontes externas, pois ambas possuem bancos de dados embutidos para armazenar grandes volumes de informações.
- **D)** utilizar dashboards estáticos para a análise fiscal, realizando operações de drill-up para detalhar os dados e operações de drill-down para resumir a informação, tornando a análise mais objetiva.
- **E)** ampliar a coleta e o armazenamento dos dados fiscais, deixando a análise detalhada para ser feita manualmente pelos analistas, já que o Power BI nao permite a criação de relatórios paginados. Implantar bancos de dados NOSQL, para utilizar o Tableau, já que este não suporta conexões diretas com bancos de dados relacionais.

Gabarito: sem gabarito confiável

### Q172 · #3565090 · FCC Auditor Governamental (CGE PI) 2025 · sem resposta

Uma distribuidora de autopeças precisa verificar a conformidade do ICMS-ST (Substituição Tributaria) em suas operações. Os dados estão em um banco SQL Server (notas fiscais e faturamento), arquivos CSV de MVA (Margem de Valor Agregado) fornecidos pelo estado e relatórios manuais de auditores. A equipe quer usar Power BI ou Tableau para criar um sistema que compare o ICMS-ST recolhido com o devido, destacando divergências. A legislação estadual exige precisão nas alíquotas e bases de cálculo. Nesse cenário, a técnica de BI mais adequada é:

- **A)** Empregar Power BI para extrair dados via API do estado, usar Python para calcular ICMS-ST e criar um dashboard com gráficos estáticos por produto.
- **B)** Utilizar Tableau com ETL (Extract, Transform, Load) interno para unir SQL e CSV, aplicar Level of Detail (LOD) para simular MVA e exibir um mapa interativo cem filtros por região.
- **C)** Usar Power BI com Power Query para integrar SQL Server e CSV, criar medidas com a linguagem Data Analysis Expressions (DAX) para comparar ICMS-ST e exibir um dashboard interativo com slicers por cliente.
- **D)** Aplicar Power BI com integração de SQL Server e CSV via Open Database Connectivity (ODBC), calcular divergências no Excel e gerar um relatório interativo com barras empilhadas.
- **E)** Usar Tableau para se conectar ao SQL Server via Java Database Connectivity (JDBC), importar MVA com web scraping e criar um dashboard com drill-down por auditoria.

Gabarito: sem gabarito confiável

### Q173 · #3556276 · FCC Analista do Tesouro Estadual (SEFAZ PI) 2025 · sem resposta

Uma Secretaria da Fazenda deseja utilizar o Power BI para analisar dados de licitações, com o objetivo de identificar padrões de gastos e otimizar o processo de compras. O conjunto de dados inclui as seguintes colunas:

- ID da Licitação: Identificador único de cada licitação.

- Descrição do Item: Descrição do item adquirido.

- Valor Total: Valor total da licitação.

- Fornecedor: Nome do fornecedor vencedor.

- Data da Licitação: Data em que a licitação foi realizada.

A melhor maneira de utilizar o Power BI para identificar os fornecedores que mais recebem contratos com valores elevados é:

- **A)** criar um gráfico de linhas com Data da Licitação no eixo **X **e Valor Total no eixo **Y**.
- **B)** utilizar a função Média para calcular o valor médio das licitações por Descrição do Item.
- **C)** criar uma tabela com Fornecedor e Valor Total, e utilizar a função Soma para agregar os valores por fornecedor.
- **D)** criar um gráfico de dispersão com Fornecedor no eixo **X **e Data da Licitação no eixo **Y**.
- **E)** utilizar a função Desvio Padrão para calcular a variação dos valores das licitações.

Gabarito: sem gabarito confiável

### Q174 · #3116008 · FCC Auditor Fiscal Tributário (Pref J Guararapes) 2024 · sem resposta

Uma prefeitura, que possui grandes volumes de dados provenientes de várias fontes, busca otimizar a gestão de dados relacionados a serviços públicos, como saúde, educação e transporte. Para realizar análises em tempo real desses dados provenientes de várias fontes essa prefeitura deve usar a ferramenta de Business lntelligence (BI)

- **A)** Data Warehouse.
- **B)** OLAP (Online Analytical Processing).
- **C)** ETL (Extract, Transform, Load).
- **D)** Microsoft Access.
- **E)** QlikView.

Gabarito: sem gabarito confiável

### Q175 · #3113377 · FCC Analista em Gestão da Receita (Pref J Guararapes) 2024 · sem resposta

Uma prefeitura precisa de uma plataforma que permita a criação de relatórios e dashboards interativos para monitorar a performance de campanhas de publicidade em tempo real. A ferramenta adequada para essa finalidade é a

- **A)** Online Transaction Processing (OLTP).
- **B)** Data Lake.
- **C)** SQL Database.
- **D)** Power Bl.
- **E)** Data Warehouse.

Gabarito: sem gabarito confiável

### Q282 · #3823775 · FCC Gestor Governamental - Planejamento, Orçamento e Gestão (SEPLAG PE) 2026 · sem resposta

A equipe de planejamento da SEPLAG está desenvolvendo um painel de acompanhamento de despesas públicas no Power Bl, utilizando dados extraídos do sistema financeiro do órgão. O processo envolve a carga de dados em um Data Warehouse, seguido da criação de medidas e visualizações no Power Bl. Durante a modelagem, uma Gestora criou a seguinte medida DAX (Data Analysis Expressions):

TotalDespesas = SUM(fato despesas|valor total))

Em seguida, ela adicionou um gráfico de colunas com os campos dim_orgao[nome orgao] no eixo e TotalDespesas como valor. Ao aplicar um filo de ano na página, o gráfico se atualiza automaticamente.

Com base nos conceitos sobre ETL e Power BI envolvidos neste cenário,

- **A)** consultas que utilizam MDX (Multidimensional Data Expressions) são mais fáceis de serem escritas e mais eficientes do que consultas criadas com DAX.
- **B)** a medida criada com DAX é calculada durante a carga de dados no Power Bl, o que garante que os valores estejam prontos antes da visualização.
- **C)** o processo de transformação dos dados no modelo ELT ocorre antes da extração, permitindo que os dados sejam filiados na origem.
- **D)** o uso de fitros visuais no Power Bl não altera os resultados das medidas, pois elas ficam fixas após a modelagem.
- **E)** a medida DAX é avaliada no momento da visualização, respeitando o contexto dos filtros aplicados, como ano e órgão.

Gabarito: sem gabarito confiável

## Pandas (7)

### Q198 · #3863421 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Em Python, utilizando a biblioteca Pandas, uma fiscalização estadual cruza um DataFrame de autos de infração (df_autos) com outro de cadastro de contribuintes (df_cad), ambos indexados por CNPJ, e precisa preservar todos os autos mesmo sem cadastro correspondente. Nessa situação, a operação adequada é

- **A)** df_cad.merge(df_autos, how="right", on="CNPJ") sem alinhar índices explicitamente.
- **B)** df_autos.merge(df_cad, how="outer", left_index=True, right_index=True) para incluir todos.
- **C)** df_autos.merge(df_cad, how="inner", left_index=True, right_index=True)
- **D)** df_autos.join(df_cad, how="left")
- **E)** pd.concat([df_autos, df_cad], axis=1, join="inner")

Gabarito: sem gabarito confiável

### Q199 · #3807981 · FCC Analista do Ministério Público de Sergipe 2026 · sem resposta

Uma equipe de analistas de um Ministério Público está preparando um conjunto de dados contendo informações de denúncias. Parte do pré-processamento envolve o uso de técnicas de feature engineering para o tratamento de valores ausentes em colunas categóricas antes da aplicação de algoritmos de aprendizado de máquina.

Para isso, foi desenvolvido o código abaixo.

import pandas as pd

# Pequeno conjunto de dados de exemplo

data = {

"tipo_denuncia": ["Ambiental", None, "Penal", "Penal", None],

"origem": ["Anonima", "Identificada", None, "Anonima", "Anonima"]

}

df = pd.DataFrame(data)

# Seleciona colunas categóricas

categorical_cols = df.select_dtypes(include=['object']).columns

# Substitui valores ausentes pela categoria mais frequente

for col in categorical_cols:

mode = df[col].mode( )[0]

**__I__**

print(df)

Considerando que esse código será executado em condições ideais, o comando que deve preencher corretamente a lacuna **I,** para garantir que as variáveis categóricas tenham seus valores ausentes substituídos pela categoria mais frequente, é:

- **A)** df[col].fillna(inplace=None, 'Desconhecido')
- **B)** df[col].append(mode)
- **C)** df[col] = df[col].fillna(mode)
- **D)** df[col].dropna(inplace=1)
- **E)** df[col] = df[col].replace(mode, None)

Gabarito: sem gabarito confiável

### Q200 · #3823557 · FCC Gestor Governamental (SCGE PE) 2026 · sem resposta

Em um projeto de uma Secretaria Estadual de Saúde, a equipe de dados precisa processar um arquivo CSV com registros de atendimentos ambulatoriais usando pandas para filtrar casos concluídos, padronizar datas, converter valores monetários e gerar um ranking por tipo de procedimento.

O arquivo atendimentos.csv contém dados no formato:

data;status;procedimento;valor

15/08/2024;concluído;Raio-x;120,50

Sendo a primeira linha o cabeçalho do arquivo e a segunda linha um exemplo dos dados de um atendimento.

Considere o código, em que uma linha provoca defeito no processamento final:

1 import pandas as pd

2 df = pd.read_csv("atendimentos.csv", sep=";")

3 df["data"] = pd.to_datetime(df["data"], dayfirst=True)

4 df = df[df["status"] == "concluído"]

5 df["valor"] = df["valor"].replace(",", ".").astype(float)

6 resumo = df.groupby("procedimento", as_index=False)["valor"].sum()

7 resumo = resumo.sort_values("valor", ascending=False)

8 resumo.to_csv("resumo_estadual.csv", index=False)

9 media = df["valor"].mean() 10 print(resumo.head())

A numeração de linhas é apenas ilustrativa.

A substituição para corrigir o defeito é indicada na

- **A)** linha 5: substituir replace(",", ".") por str.replace(",", ".") para a conversão correta ao tipo float.
- **B)** linha 7: substituir ascending=False por ascending=True para reorganizar o ranking em ordem crescente de valores.
- **C)** linha 2: substituir pd.read_csv("atendimentos.csv", sep=";") por pd.read_csv("atendimentos.csv", sep=",") para reconhecimento do delimitador “;”.
- **D)** linha 5: substituir astype(float) por astype(int) para remover valores decimais no processamento do campo monetário.
- **E)** linha 6: substituir groupby("procedimento", as_index=False) por groupby("procedimento").sum().reset_index() para manter resultados sem redefinir índice.

Gabarito: sem gabarito confiável

### Q201 · #3846472 · FCC Auditor Fiscal de Receita Estadual (SEFAZ SP) 2026 · sem resposta

Uma equipe de auditoria possui uma tabela de NF-e com mais de 1 bilhão de registros em um pyspark.sql.DataFrame chamado df. A auditora deseja inspecionar apenas 1.000 registros localmente em seu notebook, usando funcionalidades avançadas de pandas para buscar inconsistências. Nesse cenário, a abordagem em PySpark mais apropriada para gerar esses registros em um pandas.DataFrame, minimizando o risco de estouro de memória no ambiente local é:

- **A)** pdf = df.toPandas() pdf_sample = pdf.sample(n=1000, random_state=42)
- **B)** sample_df = df.sample(False, 0.001, seed=42) pdf_sample = sample_df.toPandas()
- **C)** pdf_sample = df.limit(1000).toPandas()
- **D)** rows = df.collect() pdf_sample = pd.DataFrame(rows[:1000])
- **E)** pdf_sample = spark.createDataFrame(df.head(1000)).toPandas()

Gabarito: sem gabarito confiável

### Q202 · #3569620 · FCC Analista Judiciário (TRT 2ª Região) 2025 · sem resposta

Uma Analista de um Tribunal Regional do Trabalho está conduzindo um diagnóstico demográfico de trabalhadores de diversos setores. Ela possui o arquivo trabalhadores.csv, que contém as colunas nome, idade, ocupacao e salario. Antes de calcular a média de idade, a Analista precisa garantir que:

- Todos os registros com idade nula ou negativa sejam desconsiderados do cálculo;

- Apenas trabalhadores cuja ocupação seja diferente de "Estagiário" sejam considerados;

- A média de idade seja calculada com base nesse conjunto de dados filtrado.

Ela inicia o trabalho com o código Python abaixo.

import pandas as pd

df = pd.read_csv('trabalhadores.csv')

df_filtrado = I

media_idade = II

print(media_idade)

Considerando as condições estabelecidas e o uso adequado das ferramentas da biblioteca Pandas em condições ideais, as lacunas I e II devem ser preenchidas, correta e respectivamente, com:

- **A)** df[(df['idade'].apply(lambda x: x > 0) & (df['ocupacao'] != 'Estagiário'))] df_filtrado['idade'].aggregate('avg')
- **B)** df[(df['idade'].notnull()) & (df['idade'] > 0) & (df['ocupacao'] != 'Estagiário')] df_filtrado.groupby('ocupacao')['idade'].mean()
- **C)** df.loc[(df['idade']>0)&(df['idade'].NaN())&(df['ocupacao'] != 'Estagiário')] df_filtrado['idade'].sum() / df_filtrado['idade'].count()
- **D)** df[(df['idade'].notna()) & (df['idade'] > 0) & (df['ocupacao'] != 'Estagiário')] df_filtrado['idade'].mean()
- **E)** df.query("idade > 0 and ocupacao != 'Estagiário'") sum(df_filtrado['idade']) / length(df_filtrado)

Gabarito: sem gabarito confiável

### Q203 · #3377035 · FCC Analista Judiciário (TRT 15ª Região) 2025 · sem resposta

Considere o código Python abaixo que utiliza a biblioteca pandas para manipular um conjunto de dados.

import pandas as pd

dados = {
'numero_processo': ['12345-67', '98765-43', '56789-01', '34567-89'],
'valor_processo': [10000.0, 5000.0, 7500.0, 12000.0],
'peso': [1.2, 0.8, 1.5, 1.0],
'status': ['Encerrado', 'Pendente', 'Pendente', 'Encerrado' ]

}

df = pd.DataFrame (dados)

# Filtro para selecionar apenas processos com status 'Pendente'
filtro = df ['status'] == 'Pendente'

# Aplicar o filtro e calcular a média ponderada
media_ponderada - **I**

print (f"A média ponderada do valor dos processos pendentes é: (media ponderada)")

Considerando que o cálculo da média ponderada utiliza a fórmula Média Ponderada= \sum(valorxpeso) / \sum(peso), e que o código será executado em condições ideais, a lacuna I é corretamente preenchida com

- **A)** (df [filtro] ['valor_processo'] * df ['peso']) . average.weighted ( )
- **B)** df [filtro] [ ['valor_processo'] . sum ( ) * df ['peso'] ) .mean ( )
- **C)** (df [filtro] ['valor_processo'] / df [filtro] ['peso'] ) .mean ( )
- **D)** df [filtro] ['valor_processo'] . apply (lambda x: x.mean ( ) )
- **E)** (df [filtro] ['valor_processo'] * df [filtro] ['peso'] ) .sum ( ) / df [filtro] ['peso'] . sum ( )

Gabarito: sem gabarito confiável

### Q257 · #3863384 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Em Python, utilizando a biblioteca Pandas, considere um DataFrame com arrecadação diária de ICMS, coluna municipio e índice datetime, e a necessidade de obter o total mensal por município sem perder granularidade temporal correta. Nesse caso, a operação que atende corretamente ao requisito apresentado é

- **A)** converter o índice em string e usar pivot_table para forçar agregação mensal.
- **B)** usar rolling('30D').sum() por município para aproximar o mês civil.
- **C)** df.groupby('municipio').sum().resample('M') para agregar e depois reagrupar por mês.
- **D)** df.resample('M').sum().groupby('municipio') para somar e depois agrupar por município.
- **E)** df.groupby(['municipio', pd.Grouper(freq='M')]).sum() para agrupar por município e mês.

Gabarito: sem gabarito confiável

## Linguagem R (7)

### Q213 · #3377063 · FCC Analista Judiciário (TRT 15ª Região) 2025 · sem resposta

Uma equipe de um Tribunal Regional do Trabalho está desenvolvendo um modelo preditivo para avaliar o tempo de tramitação de processos trabalhistas.

Os dados estão armazenados em um arquivo CSV chamado "processos.csv", com as seguintes colunas:

- id_processo; Identificador único do processo.

- data_abertura: Data em que o processo foi aberto.

- data_encerramento: Data em que o processo foi encerrado.

A equipe deseja calcular o tempo de tramitação (em dias) de cada processo e inseri-lo em uma nova coluna chamada tempo_tramitacao.

Considerando que o arquivo foi carregado em um dataframe chamado dados, o comando R que realiza corretamente esta tarefa é:

- **A)** dados$tempo_tramitacao <- (as.Date (dados$data_encerramento) -  as.Date (dados$data_abertura) ) .days
- **B)** dados$tempo_tramitacao <- difftime (dados$data_abertura, dados$data_encerramento, units = 'days')
- **C)** dados$tempo_tramitacao <- as.numeric (as.Date (dados$data_encerramento) - as.Date (dados$data abertura) )
- **D)** dados <- transform(dados, tempo_tramitacao := dados$data_encerramento = dado$data_abertura)
- **E)** dados <- mutate (dados, tempo_tramitacao = dados$data_abertura - dados$data_encerramento)

Gabarito: sem gabarito confiável

### Q214 · #3204278 · FCC Analista de Processos Organizacionais (BAHIAGÁS) 2024 · sem resposta

Utilizando-se a linguagem R para analisar dados, em condições ideias, o código para importar uma planilha de dados chamada BAGAS122.csv, localizado no working directory para a variável companhia, é

- **A)** library (readr)  companhia <- read_csv ("BAGAS122.csv")
- **B)** library (import)  companhia <- read_csv ("BAGAS122.csv")
- **C)** import (plan_csv)  companhia < read_csv (BAGAS122.csv)
- **D)** import (plan_csv)  companhia = read_csv(BAGAS122.csv)
- **E)** str(readr)  var companhia;  companhia << read_csv ("BAGAS122.csv")

Gabarito: sem gabarito confiável

### Q215 · #2822503 · FCC Analista Judiciário (TJ BA) 2023 · sem resposta

Considere o programa em linguagem R a seguir:

v <- c(2, 4, 6, 8)

x <- sd(v)

print (x)

Executado em condições ideais, será exibido na tela o valor

- **A)** 2.581989
- **B)** 5
- **C)** 3. 5
- **D)** 6. 666667
- **E)** 1

Gabarito: sem gabarito confiável

### Q216 · #2849212 · FCC Analista Judiciário (TRT 21ª Região) 2023 · sem resposta

Considere a linha de comando em linguagem R, abaixo.

barplot (dados_processos$Quantidade, names. arg= dados_processos$Categoria, col="red", main= "Distribuição de Processos Trabalhistas", xlab="Categorias de Processos", ylab = "Quantidade de Processos")

Em um ambiente de programação em R em condições ideais, para que ao ser executado o código crie um gráfico de barras representando a distribuição de processos trabalhistas nas categorias A e B, antes da linha de código acima deve ser incluído o comando

- **A)** dados processos <- dataset (Categoria = x("A", "B"), Quantidade = y (50, 30))
- **B)** dados processos <- data.frame (Categoria = x("A", "B"), Quantidade = y(50, 30))
- **C)** dados processos <- dataset (Categoria = c("A", "B"), Quantidade = c(50, 30))
- **D)** dados processos <- data.frame (Categoria = c("A", "B"), Quantidade = c(50, 30))
- **E)** dados processos <- data.plot (Categoria = c("A", "B"), Quantidade = c(50, 30))

Gabarito: sem gabarito confiável

### Q217 · #2857903 · FCC Analista Judiciário (TRT 15ª Região) 2023 · sem resposta

Para uma Analista ler dados de um arquivo CSV chamado amostras. csv e armazená-los em um dataframe chamado dados, utilizando a linguagem R, ele deve utilizar o comando

- **A)** dados <- read(type='csv', file='amostras.csv')
- **B)** dados <- load(file='amostras.cav')
- **C)** dados <- load.csv("amostras.csv")
- **D)** dados <- read('csv','amostras.csv')
- **E)** dados <- read.csv('amostras.csv')

Gabarito: sem gabarito confiável

### Q218 · #2275464 · FCC Analista Judiciário (TRT 17ª Região) 2022 · sem resposta

Para responder a questão, considere o código na linguagem R.

[imagem: https://cdn.tecconcursos.com.br/figuras/6a8e9af8-6d62-4ad6-ad4a-ed4b22a50c12]

É correto afirmar que

- **A)** o comando da linha 6 calcula o somatório dos valores de Y, X1 e X2, gerando um vetor com esses três valores.
- **B)** o comando da linha 9 gera um único gráfico de dispersão em 3 dimensões representando os pontos (Y, X1, X2).
- **C)** o comando da linha 4 realiza o cálculo matricial Y(X1)T(X2) , onde (X1)T é a transposta de X1.
- **D)** os comandos das linhas 10 a 12 calculam, baseado no modelo de regressão linear denominado “modelo”, uma previsão para o valor de Y com os valores X1 = 13 e X2 = 4.
- **E)** o comando da linha 7 obtém o valor do coeficiente de determinação (R2) do modelo de regressão linear ajustado.

Gabarito: sem gabarito confiável

### Q219 · #2275465 · FCC Analista Judiciário (TRT 17ª Região) 2022 · sem resposta

Para responder a questão, considere o código na linguagem R.

[imagem: https://cdn.tecconcursos.com.br/figuras/6a8e9af8-6d62-4ad6-ad4a-ed4b22a50c12]

Os comandos das linhas 14 a 16 produzem o mesmo resultado que o comando

- **A)** coef(modelo)
- **B)** predict(modelo, newdata=p)
- **C)** vcov(modelo)
- **D)** formula(modelo)
- **E)** residuals(modelo)

Gabarito: sem gabarito confiável

## Conceitos Iniciais e Gerais de Inteligência Artificial (7)

### Q220 · #3847055 · FCC Auditor Fiscal de Receita Estadual (SEFAZ SP) 2026 · sem resposta

Determinada Secretaria da Fazenda implementou um sistema de IA para classificar automaticamente declarações fiscais quanto ao risco de irregularidade. Após seis meses de operação, auditores identificaram que o modelo estava atribuindo pontuações de risco sistematicamente mais altas para empresas de setores específicos, mesmo quando os indicadores financeiros eram similares aos de outros setores com pontuações menores. A análise técnica revelou que a base de dados histórica utilizada no treinamento continha proporcionalmente mais autuações em determinados setores devido a fiscalizações direcionadas realizadas no passado, e não necessariamente por maior incidência real de irregularidades. O modelo aprendeu e perpetuou esse padrão desproporcional.

O problema de governança e ética em IA que está caracterizado nessa situação é:

- **A)** Violação de privacidade, pois o modelo está acessando dados sensíveis dos contribuintes sem autorização legal e utilizando informações protegidas pela legislação tributária para treinamento.
- **B)** Falta de explicabilidade, pois o sistema não consegue fornecer justificativas compreensíveis sobre os motivos que levaram à classificação de risco de cada declaração fiscal individual.
- **C)** Viés algorítmico, pois o modelo reproduz desproporções presentes nos dados de treinamento, gerando discriminação sistemática contra determinados grupos sem justificativa técnica objetiva.
- **D)** Alucinação do modelo, pois o sistema está gerando classificações de risco fictícias que não correspondem aos dados reais inseridos pelos contribuintes nas declarações fiscais.
- **E)** Falta de transparência, pois os contribuintes e auditores não têm acesso aos critérios e variáveis utilizados pelo algoritmo para calcular as pontuações de risco atribuídas.

Gabarito: sem gabarito confiável

### Q221 · #3843010 · FCC Auditor Fiscal de Receita Estadual (SEFAZ SP) 2026 · sem resposta

Durante uma auditoria de desempenho operacional, uma equipe pretende construir um modelo preditivo para explicar o tempo de processamento de operações fiscais (Y) a partir de 27 variáveis explicativas relacionadas a carga de trabalho, complexidade dos casos, perfil dos auditores e uso de sistemas internos. Como há suspeita de multicolinearidade elevada entre algumas variáveis, o auditor decide comparar dois métodos de regularização: Ridge e Lasso.

Nesse contexto,

- **A)** os métodos Lasso e Ridge utilizam exclusivamente penalização L2 para reduzir variáveis irrelevantes.
- **B)** o método Lasso tende a realizar seleção de variáveis, reduzindo alguns coeficientes a zero; o Ridge apenas encolhe coeficientes, mas não os elimina.
- **C)** o método Ridge tende a zerar coeficientes de variáveis redundantes, realizando seleção automática; o Lasso apenas reduz magnitudes.
- **D)** ambos os métodos sempre zeram coeficientes de variáveis colineares, resultando na exclusão automática de variáveis.
- **E)** ambos os métodos geram modelos mais complexos do que a regressão linear simples, independentemente dos dados.

Gabarito: sem gabarito confiável

### Q222 · #3822800 · FCC Gestor Governamental (SAD PE) 2026 · sem resposta

O viés de automação da Inteligência Artificial (IA) generativa consiste em:

- **A)** tendência de confiar nas decisões automatizadas da IA como sendo sempre precisas ou imparciais.
- **B)** quando a lA falha em interpretar ou aplicar os dados corretamente em contextos diferentes daquele em que foi treinada.
- **C)** grupos sub-representados ou excluídos do conjunto de dados acabam sendo ignorados ou mal interpretados pela IA.
- **D)** dados de treinamento que não representam adequadamente a diversidade podem fazer com que o modelo funcione bem para alguns grupos, mas mal para outros.
- **E)** dados usados no treinamento não são suficientemente aleatórios ou representativos, resultando em uma amostra enviesada.

Gabarito: sem gabarito confiável

### Q224 · #3846477 · FCC Auditor Fiscal de Receita Estadual (SEFAZ SP) 2026 · sem resposta

Uma Secretaria da Fazenda estadual pretende usar um sistema de IA para ranquear contribuintes por risco de sonegação, priorizando autos de infração e fiscalizações. A equipe jurídica alerta que diretrizes de governança em IA enfatizam transparência, explicabilidade e prestação de contas nas decisões automatizadas. Em termos de desenho do sistema e de governança, a medida mais adequada para alinhar o ranqueador de risco fiscal a esses princípios é

- **A)** estabelecer como requisito principal a comprovação de acurácia histórica do modelo e de robustez do ambiente de dados, tratando os detalhes dos critérios de decisão como informação técnica interna restrita à equipe de modelagem.
- **B)** publicar o código-fonte do modelo e dos scripts de treinamento no portal da transparência, entendendo que o acesso público a esse código atende às demandas de transparência sobre o funcionamento do ranqueador.
- **C)** documentar modelo e dados (model card, variáveis de risco, limitações), manter logs das decisões automatizadas e fornecer explicações compreensíveis para auditores e resumos explicativos aos contribuintes afetados.
- **D)** manter o modelo como "caixa-preta" para preservar segredo industrial e reduzir o risco de manipulação pelos contribuintes, complementando essa abordagem com uma nota institucional informando que algoritmos de IA são utilizados na seleção de contribuintes.
- **E)** concentrar a responsabilidade pela explicabilidade na área de TI, que poderá responder às demandas apresentando consultas SQL, logs técnicos e descrições das regras lógicas, recorrendo à área tributária ou de gestão de riscos somente em situações excepcionais.

Gabarito: sem gabarito confiável

### Q225 · #3544219 · FCC Técnico Judiciário (TRF 4ª Região) 2025 · sem resposta

No exercício das atividades de desenvolvimento e supervisão de soluções de Inteligência Altificial (IA) no Poder Judiciário, a equipe de inovação precisa avaliar cuidadosamente os riscos associados ao uso de sistemas de IA generativa. Considerando os principais desafios identificados na literatura e nas normativas sobre o tema, o uso de IA generativa pode implicar riscos relacionados

- **A)** a proteção intrínseca dos dados sensíveis suprimindo a regulamentação adicional.
- **B)** ao aumento da transparência nos dados e redução de vieses algoritmicos.
- **C)** ao fortalecimento automático da autoria individual em conteúdos gerados.
- **D)** à disseminação de desinformação e violaçao de direitos autorais.
- **E)** à eliminação de impactos sociais decorrentes da automação de tarefas.

Gabarito: sem gabarito confiável

### Q226 · #3357930 · FCC Analista (Pref SP) 2025 · sem resposta

Uma cidade enfrenta desafios constantes para melhorar sua mobilidade urbana. Recentemente, soluções baseadas em Inteligência Artificial (IA), como sistemas preditivos para controle de tráfego e algoritmos de roteamento inteligente para transporte público, começaram a ser implementadas. No entanto, essas tecnologias também levantam questões éticas e legais, como a privacidade dos dados dos cidadãos, a responsabilidade por decisões automatizadas e o impacto no mercado de trabalho. Ao implementar sistemas de IA para otimizar a mobilidade urbana, o principal desafio ético e legal que deve ser priorizado para garantir um equilíbrio entre inovação tecnológica e direitos dos cidadãos é

- **A)** implementar sanções financeiras severas a todas as empresas que coletam dados dos usuários.
- **B)** centralizar o controle dos algoritmos em uma única autoridade municipal.
- **C)** garantir que as decisões automatizadas sejam explicáveis e auditáveis.
- **D)** restringir o uso de IA apenas a aplicações que não envolvam dados pessoais.
- **E)** priorizar a redução de custos operacionais em detrimento de preocupações éticas.

Gabarito: sem gabarito confiável

### Q270 · #3823872 · FCC Gestor Governamental - Planejamento, Orçamento e Gestão (SEPLAG PE) 2026 · sem resposta

Uma equipe de comunicação de uma Secretaria Estadual utiliza uma ferramenta de inteligência artificial para produzir ilustrações e textos destinados a campanhas institucionais. Após a divulgação do material, descobre-se que parte das imagens geradas reproduziam elementos idênticos a obras protegidas de artistas independentes, sem qualquer licença ou referência de origem.

No que se refere à ética da inteligência artificial, a situação descrita representa um caso de

- **A)** ameaça à sustentabilidade ambiental
- **B)** desinformação intencional
- **C)** violação de direitos autorais.
- **D)** vieses algorítmicos
- **E)** uso indevido de dados pessoais.

Gabarito: sem gabarito confiável

## Data Lake (6)

### Q160 · #3846441 · FCC Auditor Fiscal de Receita Estadual (SEFAZ SP) 2026 · sem resposta

Uma Secretaria da Fazenda projeta um Data Lake para suportar fiscalização eletrônica, com ingestão diária de notas fiscais eletrônicas, conhecimentos eletrônicos de transporte de cargas, registros fiscais digitais entregues ao fisco, declarações do SIMPLES Nacional e recolhimentos. A equipe adota uma arquitetura em zonas (raw/bronze, refined/silver, curated/gold), com processos de ELT. Para o uso por auditores fiscais e cientistas de dados, a descrição mais adequada é que a zona raw/bronze

- **A)** recebe apenas dados já deduplicados; a refined/silver armazena somente dados de terceiros; e a curated/gold contém exclusivamente dados operacionais de sistemas OLTP otimizadas para BI e análises avançadas.
- **B)** contém apenas dados agregados históricos; a refined/silver guarda somente dados em tempo real; e a curated/gold armazena principalmente logs de auditoria de acesso.
- **C)** é usada apenas para dados não estruturados; a refined/silver apenas para dados estruturados; e a curated/gold apenas para dados semiestruturados.
- **D)** é onde os auditores executam as consultas finais; a refined/silver é usada somente por times de infraestrutura; e a curated/gold funciona basicamente como área de backup de longo prazo.
- **E)** armazena dados brutos conforme recebidos; a refined/silver aplica padronização, enriquecimento e regras básicas de qualidade; a curated/gold disponibiliza modelos dimensionais ou views otimizadas para BI e análises avançadas.

Gabarito: sem gabarito confiável

### Q161 · #3846447 · FCC Auditor Fiscal de Receita Estadual (SEFAZ SP) 2026 · sem resposta

Uma Secretaria da Fazenda quer unificar, em nuvem, dados de NF-e, escriturações fiscais digitais, transações de cartão de crédito e cruzamentos de malha fiscal em um único ambiente. Esse ambiente deve sustentar relatórios de arrecadação (BI) e, também, experimentos de ciência de dados e modelos de machine learning para detectar empresas "laranja". Já existem um Data Lake em Parquet e um Data Warehouse legado em banco relacional. Considerando governança, desempenho para BI e flexibilidade analítica, a decisão arquitetural mais adequada a esse cenário é

- **A)** centralizar tudo no Data Warehouse relacional, incluindo XML de NF-e, logs e dados semiestruturados convertidos para tabelas normalizadas, garantindo um repositório único e estável para BI e analytics, ainda que exija expansão significativa de armazenamento e processamento.
- **B)** desativar o Data Warehouse e operar sobre o Data Lake, adotando apenas schema-on-read para maximizar flexibilidade e reduzir custos, permitindo que equipes de BI e ciência de dados definam seus próprios esquemas e camadas de tratamento conforme a necessidade.
- **C)** evoluir o Data Lake para um Data Lakehouse, incorporando tabelas transacionais (Delta/Iceberg/Hudi), governança via catálogo unificado e camadas de acesso otimizadas, permitindo atender simultaneamente consultas de BI e cargas analíticas avançadas no mesmo repositório.
- **D)** manter dois ambientes paralelos, com dados brutos no Data Lake e uma versão curada integral em um novo Data Warehouse moderno em nuvem, garantindo isolamento entre workloads, mesmo sem metadados unificados ou mecanismo de consistência entre os dois ambientes.
- **E)** usar o Data Lake somente como staging e arquivamento, exigindo que BI e modelos avançados sejam alimentados exclusivamente por data marts derivados do Data Warehouse, assegurando padronização total das estruturas analíticas, ainda que isso limite o uso direto de dados semiestruturados e experimento rápido em ciência de dados.

Gabarito: sem gabarito confiável

### Q162 · #3863416 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Uma SEFAZ precisa armazenar grandes volumes de NF-e/CT-e e declarações em múltiplos formatos, preservando dados originais para auditoria e permitindo leitura com esquemas definidos na consulta. A arquitetura que atende adequadamente a essa necessidade é:

- **A)** Banco OLTP com schema-on-select normalizado com histórico analítico consolidado e consultas agregadas.
- **B)** Data Warehouse com ETL completo antes de qualquer persistência no armazenamento.
- **C)** Data Warehouse relacional com schema-on-write e modelagem dimensional prévia.
- **D)** Data Mart departamental com escopo restrito a relatórios de arrecadação configurados com schema-on-search.
- **E)** Data Lake com schema-on-read para ingestão e retenção de dados brutos multiformato.

Gabarito: sem gabarito confiável

### Q163 · #3847054 · FCC Auditor Fiscal de Receita Estadual (SEFAZ SP) 2026 · sem resposta

A Secretaria da Fazenda de determinado Estado implementou uma solução corporativa para centralizar dados fiscais provenientes de múltiplas fontes heterogêneas: declarações de contribuintes, notas fiscais eletrônicas, dados cadastrais e informações de fiscalização. A equipe técnica precisava garantir escalabilidade, processamento de grandes volumes e capacidade analítica para identificar irregularidades tributárias. Após análise, optou-se por uma arquitetura que permite armazenar dados brutos em formato nativo, aplicar transformações sob demanda mediante ferramentas de processamento distribuído e disponibilizar estruturas otimizadas para consultas analíticas pelos auditores fiscais, mantendo a governança através de controles transacionais sobre os metadados.

A arquitetura implementada

- **A)** constitui um Data Lakehouse, que combina a flexibilidade do armazenamento de dados brutos em formato nativo com capacidades de processamento estruturado e consultas analíticas otimizadas, aplicando camadas de gerenciamento transacional sobre metadados mediante protocolos como Delta Lake ou Apache Iceberg, viabilizando transformações sob demanda e governança de dados para análises tributárias complexas.
- **B)** representa um Data Lake federado com camadas de virtualização, que integram fontes heterogêneas mediante conectores distribuídos sem replicação física dos dados, aplicando transformações em tempo real através de processamento streaming para disponibilizar visões consolidadas aos usuários fiscais, mantendo os dados originais nos sistemas de origem com acesso mediante queries federadas.
- **C)** corresponde a um Data Warehouse tradicional, pois consolida dados estruturados mediante processos ETL prévios, aplicando modelagem dimensional em esquema estrela para viabilizar consultas OLAP pelos gestores tributários, garantindo consistência transacional através de protocolos ACID nas camadas de apresentação dos dados fiscais consolidados.
- **D)** corresponde a um Data Mart departamental, uma vez que atende exclusivamente às demandas analíticas da área tributária, implementando subconjuntos especializados dos dados corporativos com modelagem otimizada para relatórios gerenciais, utilizando processos de extração incremental dos sistemas transacionais para alimentar as estruturas dimensionais específicas do domínio fiscal.
- **E)** caracteriza um Data Lake convencional, que armazena dados em estado bruto sem aplicar transformações prévias, utilizando o método point to data para suportar volumes massivos de metadados.

Gabarito: sem gabarito confiável

### Q266 · #3863432 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Uma SEFAZ carrega dados fiscais brutos em um data lake para retenção e só realiza transformações sob demanda no ambiente analítico. Nesse caso, o padrão de engenharia de dados adequado é

- **A)** ELT, pois a carga ocorre primeiro e a transformação é posterior conforme necessidade.
- **B)** ETL, pois o data lake é necessariamente um destino final e não permite transformação posterior.
- **C)** ETL, pois a transformação precisa ocorrer antes de qualquer persistência.
- **D)** Streaming ETL, pois retenção histórica implica processamento em tempo real.
- **E)** ETL paralelo, pois o data lake substitui a etapa de transformação por particionamento.

Gabarito: sem gabarito confiável

### Q274 · #3975954 · FCC Auditor Fiscal da Receita Estadual (SEFAZ GO) 2026 · sem resposta

Observando um órgão estadual que integra NF-e, EFD/SPED, logs de sistemas, dados semiestruturados de convênios e arquivos em múltiplos formatos, preservando os dados no formato original para usos analíticos futuros, a característica arquitetural que define um data lake no cenário descrito é

- **A)** a organização em modelos dimensionais para consultas OLAP tradicionais, gerando consistência nas operações analíticas.
- **B)** a consolidação prévia em data marts temáticos como condição para permitir exploração analítica posterior.
- **C)** a exigência de schema rígido definido antes da ingestão, garantindo consistência semântica no carregamento.
- **D)** a aplicação do processo de ETL completo antes do armazenamento, assegurando consumo imediato por cubos OLAP.
- **E)** o armazenamento de dados brutos em múltiplos formatos, aplicando o conceito de schema-on-read no momento da análise.

Gabarito: sem gabarito confiável

## Business Intelligence e Analytics (5)

### Q110 · #3556279 · FCC Analista do Tesouro Estadual (SEFAZ PI) 2025 · sem resposta

Uma Secretaria da Fazenda deseja otimizar a arrecadação de impostos e melhorar a eficiência fiscal. Para isso, é necessário monitorar e analisar indicadores de desempenho e métricas financeiras. O órgão possui os seguintes dados:

– Valor Total Arrecadado: Montante total de impostos arrecadados.

– Taxa de Inadimplência: Percentual de contribuintes que não pagaram impostos no prazo.

– Custo de Arrecadação: Despesas com pessoal, tecnologia e outros recursos para arrecadar impostos.

– Tempo Médio de Processamento de Pagamentos: Tempo médio para processar um pagamento de imposto.

– Número de Notificações de Débito Emitidas: Quantidade de notificações enviadas a contribuintes inadimplentes.

Fornece a melhor visão da eficiência da Secretaria o indicador

- **A)** Valor Total Arrecadado.
- **B)** Taxa de Inadimplência.
- **C)** Número de Notificações de Débito Emitidas.
- **D)** Tempo Médio de Processamento de Pagamentos.
- **E)** Custo de Arrecadação.

Gabarito: sem gabarito confiável

### Q111 · #3561382 · FCC Auditor Fiscal da Fazenda Estadual (SEFAZ PI) 2025 · sem resposta

Em uma Secretaria da Fazenda, a equipe de planejamento estratégico está revisando o painel de indicadores utilizados para monitorar o desempenho da arrecadação tributária e a efetividade das ações fiscais. Os dados são consolidados a partir de sistemas internos e bases externas, e a definição adequada dos KPIs é fundamental para a tomada de decisão. O indicador
**

- **A)** ** “total de processos fiscais em tramitação” reflete a agilidade dos procedimentos fiscais e a eficiência do setor de arrecadação. **
- **B)** ** “valor total das despesas operacionais da Secretaria” é adequado para medir o desempenho do setor responsável pela fiscalização de tributos estaduais. **
- **C)** ** “valor total de autuações fiscais emitidas no mês” é apropriado para medir a eficiência da fiscalização, mesmo sem considerar o percentual efetivamente recolhido. **
- **D)** ** “percentual de recuperação de créditos tributários decorrentes de ações fiscais finalizadas no período”, que é calculado pela razão entre o valor recolhido e o valor total autuado, é adequado para medir a efetividade fiscal. **
- **E)** ** “número de novos contribuintes cadastrados no sistema da Secretaria ao final do mês” é eficaz para mensurar a produtividade das equipes de fiscalização de campo.

Gabarito: sem gabarito confiável

### Q112 · #3551871 · FCC Agente de Tributos da Fazenda Estadual (SEFAZ PI) 2025 · sem resposta

Uma Secretaria da Fazenda possui um sistema de BI para monitorar a arrecadação tributária e detectar possíveis fraudes fiscais. No processo de descoberta das informações, devem ser desenvolvidas as seguintes atividades correspondentes às cinco etapas:

**I**. Criar dashboards interativos com indicadores de risco tributário.

**II**. Padronizar e cruzar informações tributárias por CNPJ, aplicando regras fiscais.

**III**. Direcionar fiscalizações para empresas com maior probabilidade de fraude.

**IV**. Extrair dados de sistemas de arrecadação e bases externas, como notas fiscais eletrônicas.

**V**. Identificar padrões de sonegação por meio de modelos preditivos.

Considerando as atividades listadas de **I **a **V**, as etapas às quais elas correspondem são, **correta **e respectivamente:

- **A)** Coleta - Decisão - Transformação - Análise - Visualização.
- **B)** Visualização - Análise - Coleta - Decisão - Transformação.
- **C)** Decisão - Coleta - Visualização - Transformação - Análise.
- **D)** Visualização - Transformação - Decisão - Coleta - Análise.
- **E)** Transformação - Análise - Decisão - Visualização - Coleta.

Gabarito: sem gabarito confiável

### Q113 · #3565070 · FCC Auditor Governamental (CGE PI) 2025 · sem resposta

Uma distribuidora utiliza BI para monitorar o ICMS-ST, um regime em que o imposto é recolhido antecipadamente na cadeia. O processo de descoberta de informações inclui coleta de dados de faturamento e notas fiscais, transformação para segregar operações sujeitas ao regime de Substituição Tributária (ST), análise para verificar conformidade com a legislação estadual e visualização em dashboards. A distribuidora observa que 20% das operações têm valores de ICMS-ST superestimados, impactando o fluxo de caixa. Nesse cenário, a estratégia de BI mais adequada para corrigir isso, incluindo um Key Performance Indicator (KPI) específico, é:

- **A)** Coletar dados de todas as notas fiscais, transformar com ETL (Extract, Transform, Load), analisar o KPI "diferença entre ICMS-ST recolhido e devido" e criar um dashboard com drill-down por produto.
- **B)** Extrair apenas dados de faturamento, transformar em Excel, analisar o KPI "percentual de operações com ST" e visualizar em um relatório estático por mês.
- **C)** Extrair dados fiscais e logísticos, transformar com SQL, analisar o KPI "tempo de recolhimento do ICMS-ST" e visualizar em um dashboard com filtros por cliente.
- **D)** Coletar dados de vendas e ICMS-ST, transformar com Tableau, analisar o KPI "lucro bruto por operação com ST" e criar um relatório interativo por setor.
- **E)** Extrair dados de NF-e. transformar manualmente, analisar o KPI "quantidade de notas com ST" e visualizar em um gráfico de linhas fixo.

Gabarito: sem gabarito confiável

### Q114 · #3170119 · FCC Analista Judiciário (TRT 7ª Região) 2024 · sem resposta

Considere hipoteticamente que uma empresa de varejo on-line enfrenta declínio nas vendas em sua plataforma de e-commerce. A equipe de marketing precisa identificar as causas e tomar medidas para reverter a situação. Ela possui diversas informações relevantes, tais como histórico de compras, tíquete médio, sazonalidade, comportamento do usuário no site, dados de campanhas e informações demográficas dos clientes. No entanto, tais dados estão armazenados em diferentes sistemas e formatos, passando por bancos SQL, planilhas eletrônicas e conjuntos exportados em formatos cujos arquivos são mais leves, como txt e csv. Para integrar essas diferentes fontes, construir painéis a partir de perguntas previamente estabelecidas sobre o declínio de vendas e analisar os dados visualmente, a equipe utilizará ferramentas de

- **A)** análise de CRM.
- **B)** business intelligence.
- **C)** web analytics.
- **D)** data mining.
- **E)** teste A/B.

Gabarito: sem gabarito confiável

## Modelagem Dimensional (5)

### Q122 · #3565102 · FCC Auditor Governamental (CGE PI) 2025 · sem resposta

O papel das tabelas de fato e das tabelas de dimensões na modelagem dimensional é que

- **A)** as tabelas de fato armazenam métricas e eventos, enquanto as tabelas de dimensão contêm atributos descritivos para análise detalhada.
- **B)** as tabelas de fato armazenam apenas dados históricos, enquanto as tabelas de dimensao registram transações em tempo real.
- **C)** as tabelas de dimensões são responsáveis por calcular métricas, enquanto as tabelas de fato são usadas apenas para organização de dados operacionais.
- **D)** as tabelas de fato e as tabelas de dimensões são conceitos aplicados na modelagem transacional enquanto não for modelado um banco dimensional.
- **E)** as tabelas de fato e as tabelas de dimensões são substituídas por tabelas de valores discretos e tabelas de consultas relacionais diretas nos bancos transacionais.

Gabarito: sem gabarito confiável

### Q123 · #3551817 · FCC Agente de Tributos da Fazenda Estadual (SEFAZ PI) 2025 · sem resposta

No contexto da modelagem dimensional, uma Secretaria da Fazenda deseja analisar os atendimentos realizados para otimizar seus serviços e melhorar a satisfação dos cidadãos. Os dados disponíveis incluem informações sobre atendimentos, cidadãos, servidores e datas.

As tabelas relevantes são:

- Tabela de Fatos (Atendimentos): Contém informações sobre cada atendimento individual, como ID do atendimento, ID do cidadão, ID do servidor, ID da data, tipo de atendimento e tempo de atendimento.

- Tabela de Dimensão (Cidadãos): Contém informações sobre os cidadãos, como ID do cidadão, nome, idade, gênero e município.

- Tabela de Dimensão (Servidores): Contém informações sobre os servidores, como ID do servidor, nome, cargo e setor.

- Tabela de Dimensão (Datas): Contém informações sobre as datas, como ID da data, data completa, dia da semana, mês e ano.

Descreve **corretamente **a relação entre as tabelas de fato e as tabelas de dimensões nesse contexto:

- **A)** A tabela de fatos (Atendimentos) contém as métricas de atendimento (tempo de atendimento), enquanto as tabelas de dimensão (Cidadãos, Servidores, Datas) contêm os atributos descritivos.
- **B)** A tabela de fatos (Atendimentos) e as tabelas de dimensões (Cidadãos, Servidores, Datas) são independentes e não possuem nenhuma relação entre si.
- **C)** A tabela de fatos (Atendimentos) contém apenas dados descritivos sobre os cidadãos atendidos, enquanto as tabelas de dimensão (Cidadãos, Servidores, Datas) contêm as métricas de tempo de atendimento.
- **D)** A tabela de fatos (Atendimentos) contém informações sobre os tipos de atendimento, enquanto as tabelas de dimensão (Cidadãos, Servidores, Datas) contêm os tempos médios de atendimento.
- **E)** A tabela de fatos (Atendimentos) e as tabelas de dimensões (Cidadãos, Servidores, Datas) contêm apenas dados descritivos sobre os servidores e cidadãos.

Gabarito: sem gabarito confiável

### Q124 · #1236246 · FCC Analista Legislativo (ALAP) 2020 · sem resposta

Duas definições de estruturas de dados estão determinadas para um projeto de datamart de uma loja de varejo: uma delas (tabela A) contém a data da venda, a identificação do produto vendido, a quantidade vendida do produto no dia e o valor total das vendas do produto no dia; a outra (tabela B) contém a identificação do produto, nome do produto, marca, modelo, unidade de medida de peso, largura, altura e profundidade da embalagem.

Considerando os conceitos de modelagem multidimensional de data warehouse, as tabelas A e B são, respectivamente:

- **A)** Query e Réplica
- **B)** Fato e Dimensão
- **C)** Dimensão e Réplica
- **D)** Fato e ETL
- **E)** ETL e Query

Gabarito: sem gabarito confiável

### Q125 · #877713 · FCC Auditor Fiscal (SEFAZ BA) 2019 · sem resposta

Suponha que uma Auditora Fiscal da área de TI tenha proposto a seguinte modelagem multidimensional para a SEFAZ−BA:

Fato central: Controle de Receitas e Despesas

A partir do Fato Controle de Receitas e Despesas:

Dimensão Tempo

Dimensão Receitas

Dentro da dimensão Receitas: Dimensão Receitas de Impostos

Dentro da dimensão Receitas: Dimensão Receitas de Taxas

Dimensão Despesas

Dentro da dimensão Despesas: Dimensão Tipo de Despesa

Dimensão Cidade

Dentro da dimensão Cidade: Dimensão NF-e

A modelagem multidimensional proposta

- **A)** é o resultado da decomposição de mais de uma dimensão que possui hierarquias entre seus membros, caracterizando o modelo snowflake, a partir de um fato central.
- **B)** tem como característica um fato central, a partir do qual estão dispostas as dimensões que dele participam, em um formato simétrico, característico do modelo star.
- **C)** parte de um elemento central, denominado pivot, a partir do qual são realizadas operações OLAP como roll up, em que busca-se aumentar o nível de detalhe ou diminuir a granularidade da consulta.
- **D)** possui um fato central, a partir do qual estão dispostas as dimensões que dele participam e seus membros, sob uma única estrutura hierárquica, facilitando a inclusão de dados por digitação nas tabelas do DW.
- **E)** não é um modelo normalizado, por isso evita a redundância de valores textuais em cada uma das tabelas, representadas pelas dimensões denominadas dimension tables.

Gabarito: sem gabarito confiável

### Q126 · #674690 · FCC Auditor Público Externo (TCE-RS) 2018 · sem resposta

Considerando a teoria da modelagem dimensional, composta por tabelas dimensão e tabela fato, utilizada em data warehouses,

- **A)** todas as tabelas dimensão devem possuir o mesmo número de atributos.
- **B)** o grau de relacionamento da tabela fato para as tabelas dimensão é de muitos para muitos.
- **C)** a tabela fato não deve possuir atributos do tipo numérico.
- **D)** não há relacionamento entre as tabelas dimensão e a tabela fato.
- **E)** não há limitação quanto ao número de tabelas dimensão.

Gabarito: sem gabarito confiável

## Ecossistema Hadoop (5)

### Q164 · #3558071 · FCC Analista do Tesouro Estadual (SEFAZ PI) 2025 · sem resposta

Uma Analista de uma Secretaria da Fazenda está esclarecendo à sua equipe a respeito do framework Hadoop, explicando que o principal benefício da sua aplicação na análise de dados fiscais pela Secretaria é a

- **A)** identificação eficiente de fraudes e evasão fiscal.
- **B)** redução do tempo de coleta de dados.
- **C)** redução dos custos e latência paralela.
- **D)** melhoria na precisão das previsões fiscais.
- **E)** aumento da segurança dos dados.

Gabarito: sem gabarito confiável

### Q165 · #3554109 · FCC Agente de Tributos da Fazenda Estadual (SEFAZ PI) 2025 · sem resposta

Uma Secretaria da Fazenda busca aprimorar a análise de dados fiscais utilizando tecnologias ligadas ao Big Data. A abordagem mais adequada para garantir escalabilidade, eficiência e análises em tempo real é

- **A)** a utilização de ferramentas de Data Mining, pois algoritmos de mineração de dados conseguem analisar qualquer volume de informações fiscais sem depender de frameworks como Hadoop ou Spark.
- **B)** o Data Warehouse, pois permite processar dados não estruturados e estruturados simultaneamente, garantindo alta velocidade e baixa latência nas análises fiscais.
- **C)** a combinação de Hadoop, para armazenamento distribuído e processamento em lote, com Spark, para análises rápidas e em tempo real, que viabiliza a fiscalização de grandes volumes de dados fiscais.
- **D)** o Apache Hadoop, ferramenta ideal para análise em tempo real, pois seu módulo de processamento MLlib, otimizado para aprendizado de máquina, permite respostas instantâneas a consultas complexas em grandes volumes de dados fiscais.
- **E)** o Apache Spark, uma plataforma otimizada para processamento em lote, ideal para análises de streaming e detecção de padrões em tempo real utilizando MapReduce.

Gabarito: sem gabarito confiável

### Q166 · #3358307 · FCC Analista (Pref SP) 2025 · sem resposta

A prefeitura de uma grande cidade deseja processar dados provenientes de sensores instalados no trânsito urbano, coletados em tempo real, para identificar padrões de congestionamento e propor soluções automatizadas. Nesse caso, o componente específico do Apache Spark que o torna adequado para realizar esta tarefa é o

- **A)** Hadoop Distributed File System (HDFS), que permite o processamento em tempo real de dados em fluxo, utilizando clusters locais para garantir baixa latência.
- **B)** módulo Spark Streaming, que permite o processamento em tempo real de dados em fluxo, utilizando micro-batches para garantir baixa latência.
- **C)** MapReduce, que processa dados de forma distribuída, sendo ideal para o processamento em batch de grandes volumes de dados em tempo real.
- **D)** framework Spark SQL, que é usado para configurar bancos de dados relacionais em tempo real, otimizando o armazenamento dos dados do trânsito.
- **E)** módulo spark MLlib, que é utilizado para a coleta e processamento de dados de sensores em tempo real.

Gabarito: sem gabarito confiável

### Q167 · #3358019 · FCC Analista (Pref SP) 2025 · sem resposta

Uma Prefeitura Municipal está desenvolvendo uma solução de Big Data para gerenciar dados de mobilidade, saúde pública e planejamento urbano. O objetivo é processar grandes volumes de dados provenientes de diversas fontes, como sensores de tráfego, prontuários eletrônicos e imagens. Optando por integrar as tecnologias Hadoop e Spark, a equipe técnica decidiu

- **A)** utilizar o MapReduce do Hadoop para processamento em lotes e o GraphX do Spark como sistema de arquivos para dados distribuídos, garantindo escalabilidade.
- **B)** implementar o Mlib do Spark para armazenamento distribuído e o MapReduce do Hadoop para processamento em tempo real, aproveitando a capacidade paralela das tecnologias.
- **C)** utilizar o HDFS do Hadoop para armazenamento distribuído dos grandes volumes de dados e o Spark Core para processar os dados em memória, integrando o Spark Streaming para transmissões em tempo real.
- **D)** adotar o Hadoop Common para processamento em memória e o Spark Streaming para armazenamento distribuído, otimizando a integração entre os componentes.
- **E)** configurar o YARN do Hadoop como um sistema de armazenamento nativo para o Spark, utilizando o Spark SQL para processar os dados em tempo real.

Gabarito: sem gabarito confiável

### Q268 · #3863419 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Considere um ambiente fazendário com petabytes de documentos fiscais em cluster, exigindo armazenamento distribuído tolerante a falhas e também execução de análises iterativas com menor leitura repetida em disco. Nesse cenário, a combinação de sistema/framework que atende corretamente às necessidades é:

- **A)** Spark SQL para replicação de blocos e HDFS para execução de jobs em memória.
- **B)** Sqoop para armazenamento distribuído e Flume para processamento analítico iterativo.
- **C)** YARN para armazenamento e Hive para processamento iterativo em memória.
- **D)** HBase para armazenamento de arquivos e MapReduce para análises iterativas com cache em memória.
- **E)** HDFS para armazenamento distribuído e Apache Spark para processamento distribuído com uso intensivo de memória.

Gabarito: sem gabarito confiável

## Scikit-Learn (5)

### Q206 · #3807866 · FCC Analista do Ministério Público de Sergipe 2026 · sem resposta

Um Ministério Público deseja testar o uso de Processamento de Linguagem Natural (NLP) para classificar automaticamente textos, como forma de triagem preliminar de documentos recebidos.

Para isso, uma analista desenvolveu o código em Python abaixo.

from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.linear_model import LogisticRegression

from sklearn.model_selection import train_test_split

from sklearn.metrics import classification_report, accuracy_score

import numpy as np

texts = [

# Jurídico

"Petição inicial com pedido de tutela de urgência e documentos anexos.",

"Despacho determinando a intimação das partes para audiência de instrução.",

"Autos conclusos ao juiz para análise de mérito e sentença.",

"Recurso de apelação interposto contra decisão de primeira instância.",

"Requerimento de sigilo de peças processuais por proteção de dados pessoais.",

# Não-jurídico

"Relatório financeiro do trimestre com receitas e despesas consolidadas.",

"Convite para reunião estratégica entre equipes de tecnologia e produto.",

"Artigo científico sobre redes neurais e aprendizado profundo.",

"Manual de procedimentos internos para manutenção de servidores.",

"E-mail de boas-vindas aos novos colaboradores do setor administrativo."

]

labels = np.array([1, 1, 1, 1, 1, 0, 0, 0, 0, 0])

X_train, X_test, y_train, y_test = train_test_split(

texts, labels, test_size=0.3, random_state=42, stratify=labels

)

vectorizer = TfidfVectorizer(ngram_range=(1,2), max_features=2000)

X_train_tfidf = vectorizer.fit_transform(X_train)

X_test_tfidf = vectorizer.transform(X_test)

model = LogisticRegression(max_iter=200)

model.fit(X_train_tfidf, y_train)

y_pred = model.predict(X_test_tfidf)

print("Acurácia no conjunto de teste:", round(accuracy_score(y_test, y_pred), 3))

print("\nRelatório de classificação:\n")

print(classification_report(y_test, y_pred, target_names=["não-jurídico", "jurídico"]))

Considerando que este será executado em condições ideais, pode-se afirmar que o código

- **A)** utiliza TF-IDF para transformar os textos em vetores numéricos e treina uma Regressão Logística para distinguir automaticamente documentos jurídicos de não jurídicos, gerando métricas como acurácia e relatório de classificação.
- **B)** treina um classificador Naive Bayes baseado em Logistic Regression que prevê probabilidades de classes e calcula automaticamente embeddings de palavras com o uso de TF-IDF.
- **C)** aplica técnicas de clustering não supervisionado para agrupar documentos por similaridade sobre os vetores de texto, estimando valores contínuos que depois são convertidos em classes jurídicas e não jurídicas.
- **D)** implementa um pipeline com deep learning, utilizando embeddings word2vec e camadas LSTM para classificação de sentenças jurídicas e não jurídicas.
- **E)** utiliza TF-IDF para gerar vetores numéricos e, em seguida, aplica um Logistic Regression baseado em Support Vector Machine (SVM) para separar documentos jurídicos e não jurídicos, retornando margens de decisão.

Gabarito: sem gabarito confiável

### Q207 · #3807772 · FCC Analista do Ministério Público de Sergipe 2026 · sem resposta

Uma analista do Ministério Público está desenvolvendo um modelo em Python para prever a probabilidade de atraso em processos judiciais, usando informações históricas de carga de trabalho e prazos.

O trecho abaixo foi escrito para treinar e avaliar um classificador simples.

from sklearn.model_selection import train_test_split

from sklearn.linear_model import LogisticRegression

from sklearn.metrics import accuracy_score

import numpy as np

X = np.array([[10, 5], [20, 10], [15, 7], [30, 20], [25, 12], [5, 3]])

y = np.array([0, 1, 0, 1, 1, 0])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.33, random_state=42)

model = LogisticRegression( )

model.fit(X_train, y_train)

**___I___**

Considerando que o código será executado em condições ideais, a lacuna I deve ser preenchida, para exibir a acurácia do modelo no conjunto de teste, com:

- **A)** print(model.loss(X_test, y_test))
- **B)** print(accuracy_score(model.predict(X_train), X_test))
- **C)** print(model.score(y_test, X_test))
- **D)** print(accuracy_score(y_test, model.predict(X_test)))
- **E)** print(model.evaluate(X_test, y_test))

Gabarito: sem gabarito confiável

### Q208 · #3807838 · FCC Analista do Ministério Público de Sergipe 2026 · sem resposta

A equipe de TI de um Ministério Público está testando o uso de aprendizado de máquina para classificação automática de denúncias em urgente ou não urgente, utilizando Python.

Para isso, foi desenvolvido o código abaixo.

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Conjunto de treinamento
denuncias = [
"corrupção em contrato público",
"fraude em licitação",
"crime ambiental grave",
"uso indevido de recursos públicos",
"propina em contrato",
"ruído em vizinhança",
"denúncia de barulho",
"lixo acumulado na rua"
]

classes = [
"urgente", "urgente", "urgente", "urgente", "urgente",
"não urgente", "não urgente", "não urgente"
]

# Vetorização e treinamento
vetorizador = CountVectorizer()
X = vetorizador.fit_transform(denuncias)
modelo = MultinomialNB()
modelo.fit(X, classes)

# Nova denúncia a ser classificada
nova_denuncia = ["desvio de verba pública"]
**___I___**

Considerando que o código será executado em condições ideais, a lacuna I** deve ser preenchida, para que seja exibido o resultado da classificação da nova denúncia no console, com os comandos:

- **A)** X_nova = vetorizador.transform(nova_denuncia)  print("Classificação:", modelo.predict(X_nova)[0])
- **B)** X_nova = vetorizador.toarray(nova_denuncia)  print("Classificação:", modelo.predict(X_nova))
- **C)** X_nova = modelo.fit_transform(nova_denuncia)  print("Classificação:", modelo.fit(X_nova)[0])
- **D)** X_nova = vetorizador.fit_transform(nova_denuncia)  print("Classificação:", modelo.predict(X_nova))
- **E)** X_nova = CountVectorizer().fit(nova_denuncia)  print("Classificação:", modelo.predict(X_nova))

Gabarito: sem gabarito confiável

### Q209 · #3361789 · FCC Analista (Pref SP) 2025 · sem resposta

Uma equipe de ciência de dados de uma prefeitura está utilizando um modelo de classificação binária para prever a aprovação de projetos de mobilidade urbana. O desempenho do modelo é avaliado com base em algumas métricas. Considere o seguinte código em Python, que foi executado para calcular as métricas a partir dos rótulos verdadeiros e previstos.

from sklearn .metrics import precision_ score, recall score, f1 score
# Rótulo verdadeiros dos dados (1 = positivo , O = negativo)
t r u e_ labels = (1, O, 1, 1 , O, 1, O, O, 1, O]
# Predições do modelo (1 = positiv o , O= negativo)
predicted_ labels = (1, O, 1, O, O, 1, 1, O, 1, O]
# Calculando as métricas
precision = precision_ score( t r u e_ labels , predicted_ l abels)
recall = recall_ score(true_ labels , predicted_ labels)
fl = fl score(true_ label s , predicted_ labels)
# Exibindo os resultados
print(f" Precisão : {precision : . 2f} " )
print ( f "Recall : { recall : . 2f} " )
print(f" Fl - Score : {f l: . 2f} " )

Com os dados fornecidos, o código gerou os seguintes resultados: Precisão : 0, 80 , Recall : 0, 80 , Fl-Score : 0, 80. Com base nessas métricas, o modelo

- **A)** é ótimo para cenários em que precisão não é tão importante quanto recall, como em problemas de emergência pública, pois F1-score é alto.
- **B)** tem precisão aceitável, mas o baixo F1-score sugere um desempenho desequilibrado, com recall bem superior à precisão.
- **C)** apresenta alta precisão, mas o recall é insuficiente, indicando que ele detecta a maioria dos casos positivos, mas também faz muitas classificações incorretas.
- **D)** apresenta um bom equilíbrio entre precisão e recall, indicando que ele identifica bem os casos positivos e evita erros ao classificar dados negativos.
- **E)** apresenta baixa precisão e recall, indicando que ele frequentemente erra tanto ao prever positivos quanto ao evitar falsos negativos.

Gabarito: sem gabarito confiável

### Q210 · #3569573 · FCC Analista Judiciário (TRT 2ª Região) 2025 · sem resposta

Em um projeto de análise preditiva no âmbito de um Tribunal do Trabalho, foi desenvolvido o código abaixo em Python para prever se um processo será encerrado em até 6 meses (1) ou não (0), com base em atributos como número de audiências, tipo de ação e complexidade processual. Considere que este código será executado em condições ideais.

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# Dataset com colunas como 'audiencias', 'tipo_acao', 'complexidade', 'encerramento_6m'
dados = pd.read_csv("processos.csv")

X = dados.drop("encerramento_6m", axis=1)
y = dados["encerramento_6m"]

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.3, random_state=42)

modelo = RandomForestClassifier()
modelo.fit(X_train, y_train)
print(modelo.score(X_test, y_test))

Ao observar o código e os recursos de aprendizado de máquina utilizados, uma Analista afirmou que

- **A)** modelo.score retorna automaticamente a matriz de confusão, que é a melhor métrica para avaliar esse problema de prever categorias binárias com base nos dados tabulares dos processos judiciais.
- **B)** o código divide o conjunto de dados em 30% para treinar o modelo e os 70% restantes são usados para avaliar o modelo depois do treinamento.
- **C)** o código utiliza aprendizado não supervisionado com redes neurais para prever o tempo de encerramento dos processos judiciais com base em agrupamento de atributos.
- **D)** X contém todas as colunas ou atributos usados para prever menos encerramento_6m, pois este será previsto, e random_state=42 garante que a divisão será a mesma toda vez que o código for executado.
- **E)** train_test_split deve ser substituído por sc.data.Dataset.from_scikit_learn_slices(X, y) para realizar a partição de dados, com a sua devida importação, pois é o mais indicado para problemas que envolvem categorias binárias.

Gabarito: sem gabarito confiável

## Processamento de Linguagem Natural (IA) (5)

### Q248 · #3554787 · FCC Analista Ministerial (MPE PI) 2025 · sem resposta

Um determinado Ministério Público deseja modernizar a análise de processos judiciais e otimizar os serviços oferecidos ao cidadão, utilizando técnicas de Aprendizado de Máquina (ML), Deep Learning (DL) e Processamento de Linguagem Natural (PLN). Considerando a aplicação conjunta dessas tecnologias no contexto da Justiça, o correto é o Ministério Público utilizar

- **A)** o ML não supervisionado para prever automaticamente a sentença de processos com base em variáveis como histórico do juiz e perfil das partes envolvidas.
- **B)** um sistema de análise automática de processos que é desenvolvido combinando PLN que extrai informações relevantes dos textos processuais, ML que classifica os processos com base nessas informações, e DL que identifica padrões complexos e realiza análises preditivas sobre prazos de tramitação.
- **C)** o ML supervisionado combinado com linguagens naturais para traduzir automaticamente sentenças judiciais para múltiplos idiomas, garantindo que o contexto legal específico de cada decisão seja preservado com precisão.
- **D)** um modelo de DL baseado em redes neurais convolucionais (CNNs) combinado com Clusterização cujo conjunto é empregado para analisar o conteúdo textual de petições judiciais e classificar os documentos por assunto, como "tributário", "criminal" ou "cível".
- **E)** técnicas de PLN combinadas com mineração de dados cuja combinação é utilizada para identificar padrões de comportamento em imagens de audiências judiciais gravadas, permitindo detectar gestos e expressões faciais relevantes para o julgamento.

Gabarito: sem gabarito confiável

### Q249 · #3535545 · FCC Analista Judiciário (TRF 4ª Região) 2025 · sem resposta

No decorrer do desenvolvimento de um sistema de suporte à decisão baseado em técnicas de aprendizado de máquina, a equipe de analistas de um tribunal identificou a necessidade de aplicar técnicas de pré-processamento aos dados disponíveis, que incluíam tanto registros tabulares quanto documentos em texto livre. Considerando as práticas de preparação de dados para algoritmos de IA/ML, o pré-processamento de dados estruturados e não estruturados consiste, respectivamente, em atividades como

- **A)** implementação de redes neurais e classificação supervisionada.
- **B)** compressão de arquivos e criptografia de registros.
- **C)** normalização de variáveis e tokenização de textos.
- **D)** execução de auditoria de sistemas e clusterização de bases.
- **E)** autenticação de usuários e mineração de dados sensíveis.

Gabarito: sem gabarito confiável

### Q250 · #3535209 · FCC Analista Judiciário (TRF 4ª Região) 2025 · sem resposta

Durante a elaboração de uma nova solução para triagem de processos no Poder Judiciário, a equipe de inovação propõe o uso de um modelo de linguagem de larga escala, capaz de interpretar textos jurídicos extensos, gerar resumos automáticos e classíficar informações para facilitar a decisão humana. Com base nos conceitos de inteligência artificial (IA) e considerando o papel de diferentes sistemas, essa proposta caracteriza o uso de

- **A)** um agente de IA voltado à mediação de tarefas cognitivas, com ênfase em respostas interativas e execução de comandos baseados em linguagem natural.
- **B)** um sistema baseado em regras fixas, capaz de extrair trechos padronizados de documentos, mas com capacidade contextual de interpretação ou síntese textual limitada.
- **C)** um sistema de IA generativa treinado para sintetizar textos a partir de conteúdos jurídicos, com foco em apoio à tomada de decisão e ausência de geração autônoma de novos dados.
- **D)** uma arquitetura de IA especializada em rotinas de classificação binária, estruturada com base em regras de decisão previamente parametrizadas.
- **E)** um modelo de linguagem de larga escala, especializado em processamento e compreensão de linguagem natural.

Gabarito: sem gabarito confiável

### Q251 · #3361781 · FCC Analista (Pref SP) 2025 · sem resposta

Para verificar ocorrências importantes em documentos processuais de munícipes, tais como possíveis informações com petições e arrazoados incoerentes nos processos, a equipe de Analistas de uma Prefeitura aplicou a técnica de text mining utilizando, adequadamente, os métodos de

- **A)** Redes Nominais e Tokenização.
- **B)** Topic Modeling e Análise de Sentimentos.
- **C)** Tokenização e Análise de Imagens.
- **D)** Word-recognize e Análise de Sentimentos.
- **E)** Word-Recognize e Verifying Skills.

Gabarito: sem gabarito confiável

### Q263 · #3823868 · FCC Gestor Governamental - Planejamento, Orçamento e Gestão (SEPLAG PE) 2026 · sem resposta

Em uma Secretaria Estadual de Atendimento ao Cidadão, foi implantado um sistema que analisa automaticamente milhares de Mensagens enviadas por e-mail e redes sociais. O sistema identifica o assunto tratado, extrai sentimentos expressos pelos usuários e encaminha as demandas para os setores competentes de forma automatizada, reduzindo o tempo de resposta e melhorando a gestão das manifestações recebidas.

Esse cenário representa uma aplicação de

- **A)** Visão Computacional.
- **B)** Computação Gráfica.
- **C)** Engenharia de Redes.
- **D)** Sistemas Embarcados.
- **E)** Processamento de Linguagem Natural.

Gabarito: sem gabarito confiável

## Governança e Qualidade de Dados (DAMA-DMBOK e Conceitos Relacionados) (4)

### Q106 · #3847060 · FCC Auditor Fiscal de Receita Estadual (SEFAZ SP) 2026 · sem resposta

Uma Secretaria da Fazenda Estadual está reestruturando seu modelo de governança de dados fiscais. Atualmente, três áreas distintas gerenciam dados tributários: a Coordenadoria de Fiscalização, a Subsecretaria de Arrecadação e a Diretoria de Tecnologia da Informação. Cada área mantém seus próprios padrões de qualidade, políticas de acesso e definições de metadados, gerando inconsistências nas análises. Para resolver o problema, a alta administração decidiu criar uma estrutura de governança onde representantes das três áreas se reúnem periodicamente para deliberar sobre políticas, padrões e prioridades relacionadas aos dados tributários. As decisões sobre frameworks de qualidade, taxonomias de metadados e diretrizes de acesso são tomadas através de votação pelos membros, com cada área tendo poder de voto proporcional ao volume de dados sob sua responsabilidade. Adicionalmente, foram estabelecidos padrões corporativos mínimos obrigatórios, enquanto cada área mantém autonomia para decisões operacionais específicas de seus processos internos, desde que em conformidade com os padrões aprovados pelo grupo deliberativo.

Nesse caso, a governança de dados implementada foi

- **A)** federada, pois estabelece padrões corporativos centrais enquanto permite que cada área mantenha controle operacional sobre seus próprios dados e processos locais.
- **B)** colegiada, pois as decisões são tomadas por um comitê com representantes de múltiplas áreas através de consenso e participação coletiva nas definições.
- **C)** centralizada, pois concentra as decisões sobre dados tributários em um único comitê central que define políticas uniformes para todas as áreas da Secretaria.
- **D)** descentralizada, pois mantém a autonomia das três coordenadorias para tomarem decisões independentes sobre seus respectivos conjuntos de dados fiscais.
- **E)** compartilhada, pois distribui responsabilidades entre tecnologia e negócio, com a área de TI implementando infraestrutura e as áreas fiscais definindo regras tributárias.

Gabarito: sem gabarito confiável

### Q107 · #3821068 · FCC Analista em Gestão de Tecnologia da Informação e Comunicação (ATI) 2026 · sem resposta

Um Órgão estadual de Tecnologia da Informação está desenvolvendo sua arquitetura corporativa para suportar integração de serviços entre Secretarias. Foi identificado que há sistemas legados isolados e falta de uma governança de APIs estruturada. O Analista deve propor uma ação para melhorar a interoperabilidade, a qualidade de dados e a governança das APIS, com base na definição do Zachman Framework e nas boas práticas de arquitetura e governança de dados. Nesse caso, a ação mais adequada é

- **A)** criara matriz de vistas e perspectivas do Framework Zachman, alinhando os artefatos da arquitetura às interrogativas “O que”, “Como”, “Onde”, “Quem”, “Quando” e “Por que”, e usar esse modelo para estruturar o repositório corporativo de APIS e metadados.
- **B)** definir a política de privacidade de dados após a implementação do repositório de APIs, conforme recomendado na camada seis do Framework Zachman.
- **C)** desenvolver um catálogo de APIs explícita no Framework Zachman com metadados mínimos, disponibilizado à administração pública estadual, para fomentar a reutilização de serviços entre órgãos.
- **D)** inserir o indicador de tempo de resposta das APIs no SLA com fornecedores, conforme a classificação dos dados em Circulação entre os sistemas, abordada no Framework Zachman.
- **E)** adotar a divisão tradicional de camadas de negócio, dados, aplicações e tecnologia, mantendo processos de integração ponto-a-ponto e definir a central de governança de acordo com as recomendações seis por seis do Framework Zachman.

Gabarito: sem gabarito confiável

### Q108 · #3554833 · FCC Analista Ministerial (MPE PI) 2025 · sem resposta

Um órgão do sistema de justiça está implementando o guia DAMA-DMBOK para aprimorar sua gestão de dados. A aplicação mais adequada de uma das áreas de conhecimento do DAMA-DMBOK, nesse contexto, é a área de

- **A)** Armazenamento e Operações de Dados para definir os padrões de backup e recuperação dos dados dos processos eletrônicos, assegurando a disponibilidade e a integridade das informações em caso de falhas no sistema.
- **B)** Integração e Interoperabilidade de Dados para desenvolver um portal do cidadão que consolida informações de diferentes processos em que ele é parte, utilizando tecnologias de microsserviços e APIs.
- **C)** Governança de Dados para estabelecer políticas e procedimentos que definem claramente as responsabilidades pela qualidade, segurança e uso adequado dos dados dos processos judiciais, garantindo a conformidade com a legislação vigente e protegendo a privacidade das partes envolvidas.
- **D)** Arquitetura de Dados para criar um modelo de dados multidimensional que permita analisar o tempo de tramitação dos processos por vara, comarca e juiz, utilizando ferramentas de Business Intelligence (BI).
- **E)** Modelagem e Design de Dados para desenvolver um sistema de captura de dados de audiências que transcreve automaticamente as falas das testemunhas e as armazena em formato de texto não estruturado.

Gabarito: sem gabarito confiável

### Q109 · #3295669 · FCC Analista Judiciário (TRT 6ª Região) 2025 · sem resposta

De acordo com o guia DAMA-DMBOK (2017), a governança de dados

- **A)** trata do acesso facilitado aos dados para diversos departamentos da organização, promovendo principalmente a integração e a acessibilidade dos dados para apoiar a colaboração interna. O foco está na criação de políticas e processos que ampliem o acesso aos dados e integrem as diferentes áreas da organização, recomendando o uso do modelo Data Integration-as-a-Service (DlaaS).
- **B)** enfatiza principalmente a segurança e a privacidade dos dados para atender às regulamentações de conformidade e proteção de dados. Assim, o guia define processos centrados na proteção de dados, controle de acesso e na criação de políticas com base no Data Stewardship Governance Model (DSGM).
- **C)** orienta principalmente o desenvolvimento de infraestrutura de TI para garantir uma base sólida de armazenamento e automação de dados. O guia foca no design de arquitetura e pipelines de Extract Transform Load (ETL) para suportar à gerenciamento de dados.
- **D)** tem foco na padronização e normalização dos dados, garantindo que a organização siga estruturas uniformes para análise e relatórios, com base no Enterprise Data Govenance Organization (EDGO). O EDGO assegura que os dados estejam devidamente organizados, permitindo maior uniformidade e consistência nas informações geradas.
- **E)** é o exercício de autoridade e controle (planejamento, monitoramento e fiscalização) sobre a gestão de ativos de dados e tem como objetivo garantir que os dados sejam gerenciados adequadamente, de acordo com políticas e melhores práticas. Foca em como são tomadas as decisões sobre os dados e como se espera que pessoas e processos se comportem em relação aos mesmos.

Gabarito: sem gabarito confiável

## Dados Estruturados, Não-Estruturados e Semiestruturados (3)

### Q105 · #3823544 · FCC Gestor Governamental (SCGE PE) 2026 · sem resposta

Durante o processo de análise de grandes volumes de informações, um gestor precisa identificar corretamente o tipo de dado com o qual está trabalhando. Em um mesmo projeto, ele utiliza uma planilha contendo:

**I**. arquivos JSON com informações de navegação.

**II**. postagens em redes sociais contendo textos e imagens.

**III**. registros tabulares de clientes.

Nessa situação, os dados são classificados como

- **A)** I. semiestruturados; II. estruturados; III. não estruturados.
- **B)** I. estruturados; II. não estruturados; III. semiestruturados.
- **C)** I. semiestruturados; II. não estruturados; III. estruturados.
- **D)** I. estruturados; II. semiestruturados; III. não estruturados.
- **E)** I. não estruturados; II. estruturados; III. semiestruturados.

Gabarito: sem gabarito confiável

### Q262 · #3823856 · FCC Gestor Governamental - Planejamento, Orçamento e Gestão (SEPLAG PE) 2026 · sem resposta

Uma equipe de Tecnologia da Informação inicia um projeto para aprimorar o processo de planejamento orçamentário. Nessa etapa, são reunidos documentos em PDF, mensagens de e-mail e imagens de notas fiscais digitalizadas, provenientes de diversas unidades administrativas, com o objetivo de consolidar essas informações em um sistema de apoio à decisão.

Essa situação caracteriza-se por uma atuação sobre dados

- **A)** estruturados na etapa de coleta.
- **B)** estruturados na etapa de tratamento.
- **C)** estruturados na etapa de armazenamento.
- **D)** não estruturados na etapa de coleta.
- **E)** não estruturados na etapa de recuperação.

Gabarito: sem gabarito confiável

### Q271 · #3863465 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

O Diretor de TI de uma Secretaria da Fazenda precisa modernizar a arquitetura de dados da fiscalização, que atualmente lida com cadastros de contribuintes armazenados em tabelas relacionais, Notas Fiscais Eletrônicas em formato XML e relatórios de fiscalização em PDF e texto livre (linguagem natural), em geral tratados como dados não estruturados para fins arquiteturais e analíticos, podendo demandar técnicas de extração e processamento para uso sistemático. Para garantir que a estratégia de armazenamento e análise seja eficiente e compatível com as características desses diferentes tipos de dados, o analista responsável deve classificá-los e tratá-los considerando que

- **A)** a infraestrutura fazendária deve focar em dados estruturados, pois qualquer informação textual ou documental de fiscalização pode ser convertida automaticamente em colunas de tabelas sem perda de contexto ou significado para o fisco.
- **B)** os dados estruturados possuem esquema rígido e organização tabular; os semiestruturados possuem metadados e organização hierárquica que permitem flexibilidade; e os não estruturados carecem de um modelo predefinido, exigindo ferramentas específicas de processamento e análise para coexistirem no ecossistema de fiscalização.
- **C)** os dados estruturados, como os cadastros de contribuintes, possuem esquema flexível e ausência de organização fixa, sendo ideais para armazenar documentos XML sem necessidade de validação ou transformação para o modelo relacional.
- **D)** os dados não estruturados possuem esquemas rígidos e tabelas normalizadas previamente definidas, o que permite sua inserção direta em bancos de dados SQL transacionais para consultas imediatas.
- **E)** os dados semiestruturados, como o XML das Notas Fiscais, são caracterizados pela ausência de metadados e organização hierárquica, devendo ser tratados apenas como objetos binários para evitar a complexidade da extração de campos específicos.

Gabarito: sem gabarito confiável

## Redes Neurais (3)

### Q245 · #3546054 · FCC Técnico Judiciário (TRF 4ª Região) 2025 · sem resposta

Em um projeto de modernização do atendimento no Poder Judiciário, a equipe de inovação foi desafiada a criar uma solução capaz de compreender a linguagem natural dos usuários, gerar respostas contextualizadas a partir de dados disponiveis e, em alguns casos, propor redações automáticas de documentos iniciais para facilitar o acesso à Justiça. Considerando os conceitos de Inteligência Artificial (IA) aplicados ao setor público, a solução mais adequada para atender a esses requisitos corresponde ao uso de

- **A)** algoritmos supervisionados voltados à categorização de documentos, sem mecanismos de geração textual ou análise interativa.
- **B)** modelo de linguagem de larga escala capaz de interpretar, gerar e adaptar textos com base em aprendizado profundo.
- **C)** modelos simbólicos de IA, estruturados a partir de regras semânticas e léxicas estáticas, aplicados à representação do conhecimento jurídico.
- **D)** agentes conversacionais programados com fluxos condicionais para responder a perguntas frequentes, baseados em esquemas pré-configurados de decisão.
- **E)** sistemas híbridos com foco na automação de rotinas administrativas, combinando scripts estruturados e extração de dados não interpretativos.

Gabarito: sem gabarito confiável

### Q246 · #3361776 · FCC Analista (Pref SP) 2025 · sem resposta

Com respeito à renegociação de valores do IPTU ocorrida na esfera municipal de uma grande cidade, a técnica de machine learning mais adequada para detectar uma possível fraude aplicada por cidadãos é:

- **A)** Redes neurais artificiais: Construir um modelo capaz de aprender padrões complexos nas transações e identificar aquelas com alto risco de fraude.
- **B)** Análise de sentimento: Aplicar Regard Review on ML (R2ML) nos textos dos processos impetrados por cidadãos supostamente envolvidos em fraudes do IPTU, para identificar possíveis características sentimentais indicativas de fraudulência.
- **C)** Análise de cluster: Agrupar as transações em clusters e identificar aqueles com características atípicas.
- **D)** Regressão linear: Modelar a relação entre as variáveis para prever o valor de uma transação potencialmente fraudulenta e identificar desvios.
- **E)** Análise de componentes principais (PCA): Reduzir a dimensionalidade dos dados para visualizar padrões e anomalias características de fraudes.

Gabarito: sem gabarito confiável

### Q247 · #2822490 · FCC Analista Judiciário (TJ BA) 2023 · sem resposta

Um Auditor deseja usar uma rede neural para modelar processos dinâmicos que exigem a incorporação de informações do passado ou do futuro para fazer previsões. Nesse caso. ele deve evitar o uso de redes neurais

- **A)** auto-regressivas
- **B)** feedforward.
- **C)** recorrentes.
- **D)** de memória de longo prazo.
- **E)** de memória de curto prazo.

Gabarito: sem gabarito confiável

## LLM (Large Language Models) (3)

### Q252 · #3295652 · FCC Analista Judiciário (TRT 6ª Região) 2025 · sem resposta

Uma equipe de Analistas está implementando um modelo LLM para uso no Tribunal Regional do Trabalho e precisa garantir que o modelo não gere respostas inapropriadas ou incorretas, mantendo a relevância e coerência do conteúdo. Para ajustar o desempenho do modelo e evitar problemas como alucinações e vieses, eles optaram por

- **A)** utilizar Reinforcement Learming from Human Feedback (RLHF) para treinar o modelo a partir de respostas corrigidas por humanos.
- **B)** implementar fine-tuning com um conjunto de dados menor e mais específico, sem utilizar nenhum mecanismo de atenção para evitar sobrecarga de processamento.
- **C)** aumentar o número de tokens e embeddings durante o treinamento para que o modelo tenha mais dados contextuais disponíveis.
- **D)** reduzir o número de camadas de rede neural para minimizar o processamento e aumentar a velocidade de inferência, pois isso reduziria erros causados por dados não estruturados.
- **E)** usar o aprendizado zero-shot durante o treinamento, pois ele é suficiente para que o modelo aprenda a generalizar padrões sem supervisão.

Gabarito: sem gabarito confiável

### Q280 · #3820984 · FCC Analista em Gestão de Tecnologia da Informação e Comunicação (ATI) 2026 · sem resposta

Em um debate sobre o funcionamento, treinamento e as aplicações baseadas em LLMs, uma Analista de TI afirmou que

- **A)** um humano, durante o treinamento, ajusta iterativamente os valores dos parâmetros até que o modelo consiga prever corretamente o próximo token e a sequência anterior de tokens de entrada. Isso é feito por meio de técnicas supervisionadas, que ensinam o modelo a ajustar parâmetros.
- **B)** o sucesso imediato dos LLMs mostra um grande interesse em LLMs do tipo robótico que conseguem simular e superar o cérebro humano. O nível atual de tecnologia é próximo do perfeito e os LLMs estão quase infalíveis. No entanto, as versões mais recentes ainda reproduzem preconceitos, embora já consigam eliminar respostas incorretas.
- **C)** a arquitetura do Transformer, que utiliza Redes Neurais Recorrentes (RNNS), é capaz de processar, sequencialmente, entradas muito grandes, geralmente com centenas de milhões de parâmetros. Esses LLMs podem ingerir dados de fontes como o Common Crawn, com mais de 50 trilhões de páginas da web, e a Wikipedia, que tem cerca de 57 bilhões de páginas.
- **D)** um fator-chave na forma como os LLMs funcionam é o modo como eles representam as palavras: estas são representadas em tabelas numéricas, que permitem que palavras com significados contextuais semelhantes ou outras relações estejam em campos sequenciais.
- **E)** dois dos modelos usados pelas LLMs são o zero-shot leaming e o few-shot leamning. No primeiro, o modelo responde a diversas solicitações sem treinamento prévio, geralmente por prompts. No segundo, exemplos de treinamento fornecidos ajudam a melhorar significativamente o desempenho em tarefas específicas.

Gabarito: sem gabarito confiável

### Q281 · #3823561 · FCC Gestor Governamental (SCGE PE) 2026 · sem resposta

Os modelos de linguagem de grande escala (LLMs - Large Language Models) consistem em

- **A)** programas determinísticos que produzem resultados idênticos a cada execução, considerando os parâmetros de geração.
- **B)** sistemas que traduzem linguagem natural por meio de tabelas estáticas de correlação entre palavras e significados.
- **C)** algoritmos que armazenam regras fixas de gramática e vocabulário, aplicando-as de forma literal durante a geração de texto.
- **D)** mecanismos baseados em pesquisa direta de trechos textuais previamente gravados em bancos de dados.
- **E)** modelos neurais treinados em grandes volumes de dados textuais, capazes de prever a próxima palavra em uma sequência e gerar respostas contextuais.

Gabarito: sem gabarito confiável

## Treinamento e Avaliação de Modelos (3)

### Q253 · #3823546 · FCC Gestor Governamental (SCGE PE) 2026 · sem resposta

Em um programa de triagem automatizada de currículos implantado por uma Secretaria Estadual de Administração, foi identificado que o sistema apresentava uma tendência a priorizar candidatos de determinados grupos sociais, reproduzindo padrões históricos de desigualdade. Após auditoria técnica, verificou-se que o modelo de inteligência artificial havia sido treinado com dados desbalanceados, resultando em decisões discriminatórias, representando um problema relacionado

- **A)** à governança de dados e padronização de protocolos para interoperabilidade entre sistemas.
- **B)** à privacidade diferencial e controle do compartilhamento de informações individuais.
- **C)** à transparência operacional e rastreabilidade de processos de análise de dados automatizados.
- **D)** à segurança da informação e proteção de dados sensíveis em ambientes corporativos e públicos.
- **E)** ao viés algorítmico e comprometimento da imparcialidade na tomada de decisão automatizada.

Gabarito: sem gabarito confiável

### Q254 · #2849339 · FCC Analista Judiciário (TRT 21ª Região) 2023 · sem resposta

O Analista de um Tribunal Regional do Trabalho toma por base um modelo de inteligência artificial e aprendizado de máquina para possibilitar a previsão e oferta dos melhores horários de atendimento ao público com base em períodos de pico nos guichês de atendimento, congestionamentos no setor de protocolos e condições adversas no fluxo de pessoas devido a eventos de natureza geral, tais como falta de transporte e greves (além de diversos outros fatores). Esse modelo, no entanto, exige a intervenção do usuário para rotular os conjuntos de dados e treinar o modelo para determinar como essas variáveis podem influenciar o cronograma de atendimento. Esse modelo precisa conhecer os resultados para concluir que uma greve, por exemplo, pode representar uma caraterística de atraso nos atendimentos.

Trata-se do modelo

- **A)** preditivo supervisionado.
- **B)** preditivo não supervisionado.
- **C)** seletivo.
- **D)** de Binning.
- **E)** de discretização.

Gabarito: sem gabarito confiável

### Q255 · #2857904 · FCC Analista Judiciário (TRT 15ª Região) 2023 · sem resposta

Um Advogado deseja aplicar uma técnica de Machine Learning para prever a probabilidade de uma decisão judicial ser favorável ou desfavorável a uma das partes com base em variáveis como jurisprudência, detalhes do caso e histórico de decisões anteriores. O recurso de Machine Learning mais adequado para essa finalidade é

- **A)** Convolutional Neural Network (CNN).
- **B)** a técnica de Logistic Regression.
- **C)** o algoritmo de K-Means Clustering.
- **D)** Support Vector Machines (SVM) for regression.
- **E)** Autoencoders.

Gabarito: sem gabarito confiável

## Ciência de Dados - Objetivos e Etapas (2)

### Q102 · #3846458 · FCC Auditor Fiscal de Receita Estadual (SEFAZ SP) 2026 · sem resposta

Uma Secretaria da Fazenda estadual recebeu dados de todos os lançamentos de ICMS dos últimos 5 anos (valores, setores econômicos, municípios, regime tributário e situação do contribuinte). Antes de construir modelos preditivos de risco ou definir novas regras de fiscalização, a equipe decide realizar apenas uma etapa sistemática de resumo, visualização e detecção de padrões e outliers nos dados, sem ainda formular hipóteses formais ou treinar modelos. Esse trabalho inicial é caracterizado como

- **A)** um exemplo de analytics prescritivo, pois o objetivo principal é recomendar ações específicas de fiscalização para cada contribuinte.
- **B)** uma etapa de mineração de dados preditiva, focada em gerar automaticamente modelos de classificação de contribuintes de alto risco.
- **C)** um processo típico de OLAP, em que se navega em cubos com dados consolidados, sem foco em gráficos e exploração detalhada de outliers.
- **D)** uma etapa de análise exploratória de dados, focada em medidas-resumo e visualizações para entender distribuições e relações entre variáveis.
- **E)** uma tarefa de aprendizado supervisionado, pois pressupõe rótulos de "fraude" ou "não fraude" para cada lançamento tributário.

Gabarito: sem gabarito confiável

### Q103 · #733651 · FCC Analista Ministerial (MPE PE) 2018 · sem resposta

Uma organização que lida com um grande volume de dados estruturados e não estruturados objetiva organizar esses dados para encontrar insights necessários para o negócio usando técnicas de aprendizagem de máquina. Terá maiores chances de sucesso para atingir seus objetivos investindo na área de

- **A)** Data Science.
- **B)** Business Intelligence.
- **C)** Big Data.
- **D)** Governança de Dados.
- **E)** Qualidade de Dados.

Gabarito: sem gabarito confiável

## Streaming de Dados (Kafka, Flink, etc.) (2)

### Q168 · #3563189 · FCC Auditor Fiscal da Fazenda Estadual (SEFAZ PI) 2025 · sem resposta

Em um cenário de processamento de grandes volumes de dados, como o de uma Secretaria da Fazenda, onde há a necessidade de lidar tanto com dados históricos armazenados em lote quanto com dados em tempo real para tomadas de decisão instantâneas, a escolha adequada de tecnologias e abordagens é essencial. Considerando as soluções de Big Data disponíveis, a **correta **combinação tecnológica e sua respectiva aplicação é

- **A)** Hadoop YARN como um motor de processamento especializado em tarefas interativas e de baixa latência para dashboards em tempo real.
- **B)** Hadoop MapReduce para análise de dados em tempo real, devido à sua arquitetura baseada em fluxo contínuo e baixa latência.
- **C)** Apache Spark como substituto direto do HDFS para armazenamento distribuído de grandes volumes de dados, oferecendo alta durabilidade e replicação automática.
- **D)** Apache Storm para processamento em lote de grandes volumes de dados com foco em persistência e consistência transacional.
- **E)** Apache Spark Structured Streaming para análise em tempo real de dados com suporte a tolerância a falhas e integração com diversas fontes de dados, como Kafka.

Gabarito: sem gabarito confiável

### Q169 · #3358329 · FCC Analista (Pref SP) 2025 · sem resposta

Considere as características técnicas das ferramentas Flink e Spark Streaming, submetidas ao consumo de um mesmo stream of data do Kafka, em condições ideais.

**I**. Processa dados em true real-time, lidando com cada evento assim que ele chega.

**II**. O modo de micro-batch introduz um pequeno delay (latência) entre a ingestão e o processamento dos dados devido à coleta em lote.

**III**. Mostra um fluxo mais contínuo de resultados, especialmente se nenhum windowing ou batching estiver envolvido.

**IV**. Mais adequado para pipelines de ETL e análises de logs, nos quais a latência dos micro-batches é aceitável.

**V**. O modelo de processamento de fluxo real garante semântica exactly-once para o processamento de eventos, o que é essencial para aplicações críticas.

As características estão corretamente atribuídas às ferramentas em:

**Flink**
|
**Spark**
|

- **A)** I, III e V | II e IV |
- **B)** I e IV | II,III e V |
- **C)** II e IV | I ,III e V |
- **D)** I , III e IV | II e V |
- **E)** II e V | I ,III e IV |

Gabarito: sem gabarito confiável

## Tensores (Tensorflow e PyTorch) (2)

### Q204 · #2113019 · FCC Analista Judiciário (TRT 4ª Região) 2022 · sem resposta

Uma Analista verificou que os tensores PyTorch são variáveis indexadas (arrays) multidimensionais usadas como base para operações avançadas. Ela deseja mudar o tipo de tensor inicialmente usado como padrão. Para tanto deverá usar

- **A)** torch.get_tensor_default_type
- **B)** set.torch_define_tensor_type
- **C)** torch.set_default_tensor_type
- **D)** set.torch_default_tensor.type
- **E)** torch.set_define_tensor_type

Gabarito: sem gabarito confiável

### Q279 · #3975956 · FCC Auditor Fiscal da Receita Estadual (SEFAZ GO) 2026 · sem resposta

Considerando uma equipe de ciência de dados da Secretaria da Economia Estadual que prototipa redes neurais em Python e precisa depurar o fluxo de gradientes durante experimentos com dados fiscais, ajustando dinamicamente o caminho computacional conforme condições em tempo de execução, a característica do PyTorch que atende diretamente ao cenário descrito é

- **A)** a construção do grafo computacional de forma dinâmica durante a execução (define-by-run), integrada ao autograd.
- **B)** a necessidade de elaborar mecanismos para desativar gradientes em partes do modelo durante inferência.
- **C)** a definição prévia de um grafo completo antes da execução do treinamento.
- **D)** o treinamento baseado em APIs declarativas, com fluxo de execução definido declarativamente.
- **E)** a execução realizada em CPU visando a reprodutibilidade dos gradientes em auditoria.

Gabarito: sem gabarito confiável

## Matplotlib (2)

### Q205 · #2817258 · FCC Analista Judiciário (TJ BA) 2023 · sem resposta

Considere o programa Python a seguir:

import matplotlib.pyplot as plt

X = [2 , 4, 6, 8 , 10]

y = [2 , 4, 8 , 16, 32]

Em condições ideais, para criar e exibir o gráfico, utilizam-se os comandos:

- **A)** plt.build(x, y)  plt.show()
- **B)** plt.plot(x, y)  plt.setVisible(true)
- **C)** plt.plot(x, y)  plt.show()
- **D)** plt.render (x, y)  plt.setVisible(true)
- **E)** plt.plot(x ():int, y():int)  plt.show()

Gabarito: sem gabarito confiável

### Q286 · #3863424 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Em Python, utilizando bibliotecas de visualização de dados, uma SEFAZ precisa comunicar a evolução mensal de arrecadação (índice temporal) em relatório institucional, com título e rótulos explícitos de eixos. Nesse caso, o tipo de gráfico e a prática que atendem corretamente ao requisito apresentado é usar

- **A)** gráfico de barras empilhadas por mês como padrão para séries contínuas.
- **B)** gráfico de área para indicar total acumulado mesmo quando a métrica não é cumulativa.
- **C)** gráfico de linha e ajustar título/rótulos via Matplotlib (set_title, set_xlabel, set_ylabel)
- **D)** boxplot mensal para representar tendência temporal pela mediana de cada mês.
- **E)** gráfico de dispersão para substituir linha e evitar ordenação temporal do índice.

Gabarito: sem gabarito confiável

## Outras Bibliotecas Python (2)

### Q212 · #2296085 · FCC Analista Judiciário (TRT 5ª Região) 2022 · sem resposta

Considere as seguintes bibliotecas para Python:

**I**. Biblioteca de Machine Learning possibilita a classificação, agrupamento e regressão para realizar o aprendizado de máquina.

**II**. Biblioteca de deep learning − capaz de realizar cálculos utilizando tensores.

As bibliotecas **I **e **II **são, respectivamente,

- **A)** Keras e Scikit-learn.
- **B)** Scikit-learn e PyTorch.
- **C)** PyTorch e Roc.
- **D)** Roc e Keras.
- **E)** Keras e Random-Forest-Classifier.

Gabarito: sem gabarito confiável

### Q285 · #3863426 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Em Python, utilizando bibliotecas de visualização de dados, um setor de fiscalização compara valores de autos de infração por tipo de tributo para identificar assimetria e possíveis outliers de forma padronizada. Nesse caso, a técnica de visualização que atende corretamente ao requisito apresentado é:

- **A)** Gráfico de área empilhada por tributo, destacando proporções relativas.
- **B)** Flexplot por dispersão com jitter sem estatística resumida por categoria.
- **C)** Gráfico de linhas, usando o tipo de tributo no eixo X para sugerir continuidade.
- **D)** Boxplot por categoria com Seaborn, permitindo comparar quartis e outliers entre tributos.
- **E)** Gráfico de barras de médias por tributo, pois a média é suficiente para detectar outliers.

Gabarito: sem gabarito confiável

## Dado, Informação e Conhecimento (1)

### Q104 · #674688 · FCC Auditor Público Externo (TCE-RS) 2018 · sem resposta

Os conceitos de dados, informação e conhecimento são de grande importância no contexto de sistemas de informação. Sobre eles, é correto afirmar que

- **A)** não são necessários os dados para que se obtenha o conhecimento.
- **B)** a informação é obtida acrescentando-se significado aos dados.
- **C)** a informação é obtida a partir do conceito de conhecimento.
- **D)** o processo de tomada de decisão em um sistema de informação tem por base apenas os dados brutos.
- **E)** os dados consistem do conhecimento analisado sob diferentes pontos de vista.

Gabarito: sem gabarito confiável

## NumPy (1)

### Q197 · #2822510 · FCC Analista Judiciário (TJ BA) 2023 · sem resposta

Considere o código Python, executado em condições ideais, a seguir:

import numpy as np

from scipy import stats

x = np.array([1, 2, 3, 4, 5])

y = np.array([7, 8, 9, 10, 11])

Para realizar o teste estatístico que permite avaliar se existe diferença significativa entre a média das duas amostras independentes, ou seja, para calcular os valores T-statístic (ts) e P-value (pv), utiliza-se, na sequência do código, a instrução

- **A)** ts, pv = np.stats.diff_test (x, y)
- **B)** ts, pv = np.t_student (x, y)
- **C)** ts, pv = stats.ttest_ind (x, y)
- **D)** ts, pv = np.stats.compare (x, y)
- **E)** ts, pv = stats.variation (x, y)

Gabarito: sem gabarito confiável

## NLTK (Natural Language Toolkit) (1)

### Q211 · #2822499 · FCC Analista Judiciário (TJ BA) 2023 · sem resposta

Considere o código Python a seguir:

import nltk

from nltk.sentiment import SentimentIntensityAnalyzer

s = SentimentIntensityAnalyzer ()

frase = "Hoje estou animado"

resultado = s-polarity_scores (frase)

print ("Sentimento:", resultado)

Executado em condições ideais, a saída será semelhante a:

- **A)** Sentimento: { 'positive' }
- **B)** Sentimento: { 'negative' : 0.0, 'positive' : 1 }
- **C)** Sentimento: { 'neg' : 0.0, 'neu' : 0.318, 'pos' : 0.682, 'compound' : 0.4588}
- **D)** Sentimento: { 'negative' : 0.1, 'positive' : 0,4588, 'average': 0.2794}
- **E)** Sentimento: { 'positive' : no, 'positive' : yes}

Gabarito: sem gabarito confiável

## Coeficiente de Correlação Linear entre Dois Conjuntos de Dados (1)

### Q288 · #3905645 · FCC Analista do Ministério Público de Sergipe 2026 · sem resposta

O setor de planejamento de um Ministério Público está analisando a produtividade. A equipe de análise de dados observa que, nos últimos seis meses, houve uma correlação positiva muito forte entre o número de processos protocolados por semana e o número de decisões judiciais publicadas na mesma semana.

Com base nos conceitos de estatística e análise de dados, a conclusão mais adequada para essa observação é que a

- **A)** correlação é uma medida que só pode ser calculada em variáveis com distribuição normal, o que limita sua aplicação para a maioria dos dados do Ministério.
- **B)** alta correlação prova, sem sombra de dúvida, que o aumento no número de processos protocolados é a causa direta do aumento nas decisões publicadas.
- **C)** correlação é uma medida estatística que só pode ser calculada em dados qualitativos, o que torna a análise do Ministério inválida.
- **D)** correlação indica uma forte associação entre as duas variáveis, mas não estabelece uma relação de causa e efeito. Pode haver uma terceira variável, como o aumento do número de servidores em atividade, que causa o crescimento de ambas.
- **E)** correlação mede apenas a dispersão dos dados e não tem qualquer relação com a associação ou causalidade entre as variáveis estudadas.

Gabarito: sem gabarito confiável
