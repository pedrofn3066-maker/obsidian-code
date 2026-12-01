---
tipo: caderno-tec
data: 2026-11-01
idCaderno: 107442295
caderno: "Resolvidas: C02.TINFO [CD] (Ninja) - Guruja"
materia: "Fluência de Dados CD"
questoes: 24
banca: "CEBRASPE"
bancas: {"CEBRASPE": 12, "FCC": 8, "FGV": 4}
ano_min: 2019
ano_max: 2026
fiscal_pct: 8
pontos: "[[Questoes/Pontos/2026-11-01 C02 TINFO CD (Ninja) - Guruja]]"
---
# Caderno — Resolvidas: C02.TINFO [CD] (Ninja) - Guruja (01/11/2026)

Texto do TEC, gravado por `PY/tec-caderno-nota.py` para a `/absorver-caderno` montar itens combinados. Não edite à mão: regerar sobrescreve. O ponto cobrado de cada questão fica na nota de [[Questoes/Pontos/2026-11-01 C02 TINFO CD (Ninja) - Guruja|pontos]].

Status: sem resposta 23, acertou 1. Bancas: CEBRASPE (CESPE) 12, FCC 8, FGV 4.

## Data Mining (Mineração de Dados): Etapas, Algoritmos e Modelos (KDD, CRISP-DM, etc.) (11)

### Q1 · #3847051 · FCC Auditor Fiscal de Receita Estadual (SEFAZ SP) 2026 · acertou

No desenvolvimento de um modelo de detecção de contribuintes com alto risco de simulação de operações, após definir claramente com a área de fiscalização quais tipos de fraude serão priorizados, quais indicadores de negócio serão acompanhados (como aumento de autos de infração qualificados e redução de fiscalizações improdutivas) e quais restrições legais e operacionais existem para uso do modelo, a equipe de uma Secretaria da Fazenda registra esses critérios e alinha expectativas com a alta gestão.

Com base na metodologia CRISP-DM, essa descrição se encaixa principalmente na fase de

- **A)** Modeling.
- **B)** Business Understanding. ✅ ← marcou
- **C)** Evaluation.
- **D)** Data Understanding.
- **E)** Data Preparation.

Gabarito: **B**

> [!quote]- Comentário do TEC
> **Gabarito: Letra B**
>
> A questão quer saber a fase do CRISP-DM é citada no enunciado. Antes de verificarmos qual a fase, vamos fazer um apanhado geral sobre cada uma das fases deste método, que são seis no total:
>
>  **Compreensão do Negócio (Business Understanding)**
>  **Compreensão dos Dados (Data Understanding)**
>  **Preparação dos Dados (Data Preparation)**
>  **Modelagem (Modeling)**
>  **Avaliação (Evaluation)**
>  **Implantação (Deployment)**
>
> Vejamos a descrição de cada etapa:
>
> **Compreensão do Negócio (Business Understanding)** → Antes de iniciar um projeto de análise de dados, é essencial compreender o contexto e os objetivos do negócio. Nesta fase, definimos claramente as metas do projeto e as alinhamos aos objetivos estratégicos da organização.
>
> **Compreensão dos Dados (Data Understanding)** → Coletar dados relevantes é fundamental para o sucesso do projeto. Nessa fase, exploramos e nos familiarizamos com os dados disponíveis, identificamos lacunas e problemas potenciais, e avaliamos a qualidade e a adequação dos dados para o projeto.
>
> **Preparação dos Dados (Data Preparation)** → Os dados brutos raramente estão prontos para a análise. Nesta fase, realizamos a limpeza dos dados, tratamos valores ausentes ou inconsistentes e integramos diferentes fontes de dados. O objetivo é criar um conjunto de dados preparado para as etapas subsequentes.
>
> **Modelagem (Modeling) **→ A fase de modelagem envolve a aplicação de técnicas e algoritmos de modelagem de dados aos dados preparados. Selecionamos as técnicas mais adequadas, como regressão, classificação ou agrupamento, e ajustamos e avaliamos os modelos para garantir sua precisão e eficácia.
>
> **Avaliação (Evaluation) **→ A avaliação dos modelos desenvolvidos é crucial para medir sua qualidade e desempenho. Nesta fase, utilizamos métodos como validação cruzada e métricas de desempenho para avaliar o quão bem os modelos se saem em dados não vistos. Com base nessa avaliação, podemos ajustar e aprimorar os modelos, se necessário.
>
> **Implantação (Deployment)** → A fase final da metodologia CRISP-DM é a implantação do modelo em um ambiente de produção. Integramos o modelo aos sistemas existentes, monitoramos seu desempenho contínuo e garantimos a adoção pela equipe de negócios.
>
> Feita toda esta introdução, podemos analisar o enunciado, que nos diz assim: **após definir claramente com a área de fiscalização quais tipos de fraude serão priorizados, quais indicadores de negócio serão acompanhados (como aumento de autos de infração qualificados e redução de fiscalizações improdutivas) e quais restrições legais e operacionais existem para uso do modelo.**
>
> Observe que cada elemento indica que é necessário entender o negócio, em que contexto ele está inserido para definir a formas de ação, portanto, a etapa mais indicada para a situação acima é a etapa de entendimento do negócio (**Business Understanding**). Dessa forma, nosso gabarito é **LETRA B**.
>
> **Referência:** Metodologia CRISP-DM: Uma Abordagem Abrangente para Projetos de Dados

### Q2 · #3883449 · CEBRASPE (CESPE) Auditor Fiscal de Receitas Estaduais (SEFAZ RN) 2026 · sem resposta

O framework CRISP-DM organiza o ciclo de vida de um projeto de análise de dados em seis fases interconectadas e iterativas. A respeito da dinâmica funcional entre essas fases, assinale a opção tecnicamente **correta**.

- **A)** A fase de preparação de dados (data preparation) é, frequentemente, a que consome maior esforço cronológico no ciclo e mantém uma relação de interdependência cíclica com a fase de modelagem (modeling), visto que os requisitos específicos de um algoritmo podem demandar novas transformações ou seleções de atributos. ✅
- **B)** A fase de modelagem precede cronologicamente a fase de entendimento de dados, uma vez que a escolha prévia do algoritmo de aprendizado de máquina é o que define quais fontes de dados deverão ser coletadas.
- **C)** O fluxo do CRISP-DM é estritamente linear, assegurando que eventuais inconsistências na fase de entendimento de dados (data understanding) sejam mitigadas por meio de ajustes automáticos durante a implantação (deployment).
- **D)** A fase de entendimento do negócio (business understanding) deve ser encerrada de forma definitiva e imutável antes do início da exploração de dados, a fim de garantir a integridade do escopo do projeto.
- **E)** A etapa de avaliação (evaluation) restringe-se à mensuração de métricas estatísticas e de performance técnica do modelo (como acurácia ou erro), sendo o marco final de encerramento do projeto, sem possibilidade de retorno às fases anteriores.

Gabarito: **A**

> [!quote]- Comentário do TEC
> **Gabarito: Letra A**
>
> A questão quer saber a fase do CRISP-DM é citada no enunciado. Antes de analisarmos as alternativas, vamos fazer um apanhado geral sobre cada uma das fases deste método, que são seis no total:
>
>  **Compreensão do Negócio (Business Understanding)**
>  **Compreensão dos Dados (Data Understanding)**
>  **Preparação dos Dados (Data Preparation)**
>  **Modelagem (Modeling)**
>  **Avaliação (Evaluation)**
>  **Implantação (Deployment)**
>
> Vejamos a descrição de cada etapa:
>
> **Compreensão do Negócio (Business Understanding)** → Antes de iniciar um projeto de análise de dados, é essencial compreender o contexto e os objetivos do negócio. Nesta fase, definimos claramente as metas do projeto e as alinhamos aos objetivos estratégicos da organização.
>
> **Compreensão dos Dados (Data Understanding)** → Coletar dados relevantes é fundamental para o sucesso do projeto. Nessa fase, exploramos e nos familiarizamos com os dados disponíveis, identificamos lacunas e problemas potenciais, e avaliamos a qualidade e a adequação dos dados para o projeto.
>
> **Preparação dos Dados (Data Preparation)** → Os dados brutos raramente estão prontos para a análise. Nesta fase, realizamos a limpeza dos dados, tratamos valores ausentes ou inconsistentes e integramos diferentes fontes de dados. O objetivo é criar um conjunto de dados preparado para as etapas subsequentes.
>
> **Modelagem (Modeling) **→ A fase de modelagem envolve a aplicação de técnicas e algoritmos de modelagem de dados aos dados preparados. Selecionamos as técnicas mais adequadas, como regressão, classificação ou agrupamento, e ajustamos e avaliamos os modelos para garantir sua precisão e eficácia.
>
> **Avaliação (Evaluation) **→ A avaliação dos modelos desenvolvidos é crucial para medir sua qualidade e desempenho. Nesta fase, utilizamos métodos como validação cruzada e métricas de desempenho para avaliar o quão bem os modelos se saem em dados não vistos. Com base nessa avaliação, podemos ajustar e aprimorar os modelos, se necessário.
>
> **Implantação (Deployment)** → A fase final da metodologia CRISP-DM é a implantação do modelo em um ambiente de produção. Integramos o modelo aos sistemas existentes, monitoramos seu desempenho contínuo e garantimos a adoção pela equipe de negócios.
>
> Feitos estes apontamos iniciais, vamos analisar as alternativas.
>
> **a)  A fase de preparação de dados (data preparation) é, frequentemente, a que consome maior esforço cronológico no ciclo e mantém uma relação de interdependência cíclica com a fase de modelagem (modeling), visto que os requisitos específicos de um algoritmo podem demandar novas transformações ou seleções de atributos.**
>
> **CORRETO**
>
> A etapa de preparação de dados é a uma etapa que visa realizar a limpeza dos dados brutos, realizar o tratamento de dados ausentes e isso consome um maior esforço, visto que são tarefas que exigem muita atenção e cuidado. Esta etapa precede a modelagem, portanto, estas duas etapas possuem interdependência.
>
> **b)  A fase de modelagem precede cronologicamente a fase de entendimento de dados, uma vez que a escolha prévia do algoritmo de aprendizado de máquina é o que define quais fontes de dados deverão ser coletadas.**
>
> **ERRADO**
>
> A fase de entendimento de dados é a segunda fase do ciclo, já a etapa de modelagem é a quarta, logo, esta não precede aquela.
>
> **c)  O fluxo do CRISP-DM é estritamente linear, assegurando que eventuais inconsistências na fase de entendimento de dados (data understanding) sejam mitigadas por meio de ajustes automáticos durante a implantação (deployment).**
>
> **ERRADO**
>
> O CRISP-DM possui como característica ser cíclico, iterativo e adaptável, portanto, é possível corrigir inconsistências em momentos diversos, pois a ideia do CRISP é manter um ciclo que seja maleável, movendo para trás e para frente à medida que surgirem novas ideias.
>
> **d)  A fase de entendimento do negócio (business understanding) deve ser encerrada de forma definitiva e imutável antes do início da exploração de dados, a fim de garantir a integridade do escopo do projeto.**
>
> **ERRADO**
>
> O CRISP-DM não é engessado, ao contrário, ele é iterativo. Portanto, é possível voltar em fases anteriores, mesmo já estando em fases posteriores.
>
> **e)  A etapa de avaliação (evaluation) restringe-se à mensuração de métricas estatísticas e de performance técnica do modelo (como acurácia ou erro), sendo o marco final de encerramento do projeto, sem possibilidade de retorno às fases anteriores.**
>
> **ERRADO**
>
> Conforme vimos no início, a avaliação dos modelos desenvolvidos é crucial para medir sua qualidade e desempenho. Nesta fase, utilizamos métodos como validação cruzada e métricas de desempenho para avaliar o quão bem os modelos se saem em dados não vistos. Com base nessa avaliação, podemos ajustar e aprimorar os modelos, se necessário.
>
> **Referência:** Metodologia CRISP-DM: Uma Abordagem Abrangente para Projetos de Dados

### Q3 · #3446805 · CEBRASPE (CESPE) Analista Judiciário (STM) 2025 · sem resposta

Julgue o item seguinte, relativos à administração de banco de dados Oracle, à modelagem de dados relacional, à normalização de dados e ao data mining.

Em data mining, a técnica de regras de associação é usada para prever valores contínuos com base em atributos independentes, utilizando-se árvores de regressão.

- **A)** Certo
- **B)** Errado ✅

Gabarito: **B**

> [!quote]- Comentário do TEC
> **Gabarito: ERRADO**
>
> Ao lermos o item, principalmente no finzinho, temos ali que a técnica descrita é a regressão, portanto, a regressão é usada para prever valores contínuos com base em atributos independentes, utilizando-se árvores de regressão.
>
> Uma regra de associação é utilizada para aferir a relação entre elementos em um dado conjunto. Utilizamos as regras de associação para, por exemplo, analisar situações em que um homem que compra fraldas para crianças também pode comprar cerveja.
>
> Como o item inverte conceitos de elementos, o gabarito é **ERRADO**.

### Q4 · #3148393 · CEBRASPE (CESPE) Analista em Desenvolvimento Regional (CODEVASF) 2024 · sem resposta

Em relação a conceitos, fundamentos, características, técnicas e métodos de BI (business intelligence), definição e conceitos de DW (data warehouse) e data mining e arquitetura e aplicações de data warehouse com ETL, julgue o item subsequente.

A análise de dados preditiva baseia-se em técnicas de estatística para determinar o que é mais provável de acontecer por meio da utilização da mineração de dados e pode prever se um cliente está propenso a se mudar para um concorrente.

- **A)** Certo ✅
- **B)** Errado

Gabarito: **A**

> [!quote]- Comentário do TEC
> **Gabarito: CERTO.**
>
> A Análise de Dados (Data Analytics)** é o processo de examinar grandes volumes de informações para identificar padrões e obter insights valiosos. Existem diversas ferramentas no mercado atual que permitem e auxiliam esse processo. Por exemplo, o uso de ferramentas como Qlik** e Alteryx**, dados brutos são transformados em informações estratégicas que ajudam as empresas a tomar decisões mais embasadas.
>
> O Gartner define Data and Analytics (D&A)** como a forma como as organizações gerenciam e analisam dados** para melhorar a tomada de decisões, otimizar processos e identificar novos desafios e oportunidades de negócios.
>
> Imagine que um usuário ou empresa precise tomar uma grande decisão no seu negócio. Questões como "Estamos alocando nossos recursos corretamente?"** ou "Quais tendências do mercado podemos aproveitar?"** são comuns. O Data Analytics** fornece respostas com base em dados concretos**, evitando decisões guiadas apenas pela intuição. Com ele, é possível identificar padrões, prever cenários futuros e agir de forma mais assertiva.
>
> Portanto, a a Análise de Dados** desempenha um papel essencial na gestão de um negócio. Quando bem utilizada, permite entender o desempenho passado da empresa e aprimorar a tomada de decisões para o futuro. Os dados podem ser aplicados em diversos níveis operacionais, ajudando desde a otimização de processos até a criação de estratégias mais eficazes. Para isso, existem quatro principais tipos de análise de dados**, cada um com sua função específica e interligada aos demais. À medida que se avança de um nível mais básico para um mais sofisticado, o grau de complexidade e os recursos exigidos aumentam. No entanto, o valor agregado e os insights obtidos também se tornam mais estratégicos e impactantes**.
>
> Vale destacar que a análise de dados oferece diferentes formas de realizar a análise de dados, sendo que algumas fontes consideram **quatro principais tipos de análise**: **descritiva**, **diagnóstica**, **preditiva **e **prescritiva**.
>
> Vejamos em mais detalhes cada um deles:
>
>  **Análise Descritiva - **Esse é o ponto de partida para qualquer processo analítico. A análise descritiva se concentra em **organizar e resumir os dados brutos** disponíveis, respondendo a perguntas como **"O que aconteceu?"** ou **"Qual é a situação atual?"**. Ela utiliza técnicas como tabelas, gráficos e estatísticas (média, mediana, desvio padrão) para visualizar padrões, identificar valores atípicos e compreender o comportamento geral dos dados. É uma etapa essencial para fornecer uma visão geral antes de avançar para análises mais profundas.
>
>  **Análise Diagnóstica - **Após entender o que aconteceu, a análise diagnóstica busca **identificar as razões e fatores** que influenciaram os resultados. Perguntas como **"Por que isso ocorreu?"** e **"Quais fatores contribuíram para esse cenário?"** são respondidas aqui. Ferramentas como regressão, análise de variância e testes de hipóteses ajudam a investigar relações de causa e efeito entre variáveis. Por exemplo, uma empresa pode descobrir que promoções específicas ou sazonalidade foram os principais fatores para um aumento nas vendas de um produto.
>
>  **Análise Preditiva - **A análise preditiva leva o processo para o futuro, utilizando dados históricos para **prever o que pode acontecer**. É uma ferramenta poderosa para antecipar tendências e tomar decisões proativas. Por exemplo, um e-commerce pode usar algoritmos de aprendizado de máquina para prever quais clientes têm maior probabilidade de realizar novas compras e, com isso, personalizar campanhas de marketing ou oferecer descontos direcionados. Portanto, utiliza modelos estatísticos, algoritmos de machine learning e mineração de dados (data mining)** para prever eventos futuros** com base em dados históricos e padrões identificados.
>
>  **Análise Prescritiva - **A análise prescritiva é o nível mais avançado, pois não apenas prevê o futuro, mas também **recomenda ações específicas** para atingir os melhores resultados. Ela combina otimização, simulações e inteligência artificial para responder à pergunta **"O que devemos fazer?"**. Um exemplo prático é a logística de entrega: uma empresa pode usar modelos prescritivos para determinar a rota mais eficiente, reduzir custos e otimizar estoques, considerando restrições como tempo, recursos e orçamento.
>
> **O quadro abaixo resume essas características citadas:**
>
>  **Tipo de Análise**
>
>  **Pergunta-chave**
>  **Foco**
>
>  **Exemplo**
>
>  **Descritiva**
>
>  "O que aconteceu?"
>  Dados históricos
>
>  Relatório de vendas do ano passado
>
>  **Diagnóstica**
>
>  "Por que isso aconteceu?"
>  Causas e correlações
>
>  Análise do motivo de queda nas vendas
>
>  **Preditiva**
>
>  "O que pode acontecer?"
>  Previsão de eventos futuros
>
>  Estimar o lucro do próximo trimestre
>
>  **Prescritiva**
>
>  "O que devemos fazer?"
>  Recomendações e ações
>
>  Planejar estratégias para aumentar vendas
>
> **Com base no conceito, vejamos a afirmativa:**
>
> A afirmativa está **CORRETA**. Conforme explicado acima, a análise preditiva** é uma técnica de Business Intelligence (BI)** que utiliza modelos estatísticos, algoritmos de machine learning e mineração de dados (data mining)** para prever eventos futuros** com base em dados históricos e padrões identificados. Seu objetivo é responder à pergunta: “O que pode acontecer?” **
>
> Dessa forma, é muito utilizada para prever comportamentos de clientes**, como a probabilidade de compra, o risco de inadimplência, ou a propensão a abandonar um serviço ou migrar para a concorrência, etc.**
>
> Nesse contexto, a mineração de dados (data mining) atua como uma técnica fundamental para extrair padrões ocultos e correlações relevantes nos dados**, que alimentam os modelos preditivos.
>
> **Fonte: **
>
> **- https://nordica.net.br/pt/nordica-insights/data-analytics-entenda-o-que-e-os-tipos-e-como-funciona **
>
> **- https://cetax.com.br/o-que-e-analytics/ **
>
> **- https://www.ibm.com/br-pt/think/topics/advanced-analytics **
>
> **- https://www.serasaexperian.com.br/conteudos/inovacao-e-tecnologia/data-analytics-o-que-e/ **
>
> **- https://sebrae.com.br/sites/PortalSebrae/data-analytics-entenda-o-que-e-e-como-funciona,8f9bdb9d683a6810VgnVCM1000001b00320aRCRD **
>
> **- https://mailchimp.com/pt-br/resources/predicitve-analytics/ **
>
> **- https://www.bhskriptos.com.br/blog/conheca-os-4-tipos-de-analises-de-dados/ **

### Q5 · #2965767 · FGV Analista da Comissão de Valores Mobiliários (CVM) 2024 · sem resposta

Texto associado

 **Texto 1**

 Aline, cientista de dados da CVM, foi designada para aferir a reação à prova da CVM entre os usuários de uma rede social de textos curtos usando técnicas de análise de sentimentos. Para isso, ela realiza um processo de KDD. Nesse processo, Aline opta por representar os textos obtidos da rede social no formato de vetores reais de baixa dimensionalidade, calculados a partir das representações das palavras obtidas de um modelo de linguagem pré-treinado utilizando a técnica word2vec.

Considerando o texto 1, a fase do KDD em que Aline gera os vetores a partir dos textos é chamada de:

- **A)** seleção dos dados;
- **B)** limpeza dos dados;
- **C)** mineração dos dados;
- **D)** transformação dos dados; ✅
- **E)** enriquecimento dos dados.

Gabarito: **D**

> [!quote]- Comentário do TEC
> **Gabarito: Letra D**
>
> A nossa questão trata da metodologia KDD para mineração de dados e pede que se assinale a qual fase se refere o processo em que Aline gera os vetores a partir dos textos. Vamos conferir primeiro uma descrição de cada fase para depois verificar em qual fase se encaixaria essa atividade desempenhada por Aline:
>
> **1. Seleção (Selection):** esta etapa consiste em selecionar um conjunto ou subconjunto de dados que farão parte da análise. As fontes de dados podem ser variadas (planilhas, sistemas gerenciais, data warehouses) e possuir dados com formatos diferentes (estruturados, semiestruturados e não-estruturados).
>
> **2. Processamento (Preprocessing):** esta etapa consiste em fazer a verificação da qualidade dos dados armazenados. A base passa por um processo de limpar, corrigir ou remover dados inconsistentes, verificar dados ausentes ou incompletos, identificar anomalias (outliers).
>
> **3. Transformação (Transformation):** esta etapa consiste em aplicar técnicas de transformação como: normalização, agregação, criação de novos atributos, redução e sintetização dos dados. Aqui os dados ficam disponíveis agrupados em um mesmo local para a aplicação dos modelos de análise.
>
> **4. Mineração de Dados (Data Mining):** esta etapa consiste em construir modelos ou aplicar técnicas de mineração de dados. Essas técnicas têm por objetivo (1) verificar uma hipótese, (2) descobrir novos padrões de forma autônoma. Além disso, a descoberta pode ser dividida em: preditiva e descritiva. Esses modelos geralmente são aplicados e refeitos inúmeras vezes dependendo do objetivo do projeto.
>
> **5. Interpretação e Avaliação (Interpretation / Evaluation): **esta etapa consiste em avaliar o desempenho do modelo, aplicando em cima de dados que não foram utilizados na fase de treinamento ou mineração. A validação pode ser feita de diversas formas, algumas delas são: utilizar medidas estatísticas, passar pela avaliação dos profissionais de negócio.
>
> **fonte; https://medium.com/@kvmoura/kdd-process-9b8e3062142 **
>
> **Com base nisso, podemos constatar que a ação desempenhada por Aline é um processo de transformação, pois Aline está na verdade sintetizando os textos em vetores, já que com essa ação fica mais fácil de minerar os dados e posteriormente interpretá-los por meio de modelos. Com os dados reduzidos fica melhor para processá-los no modelo.**

### Q6 · #2589018 · CEBRASPE (CESPE) Analista Fazendário Municipal (Pref Fortaleza) 2023 · sem resposta

A fim de modernizar e se adaptar às demandas de um ambiente de negócios cada vez mais digital e competitivo, a secretária de finanças de determinada organização pretende implementar uma área especializada em dados para promover a inovação, melhorar a agilidade e a velocidade de resposta às necessidades interna e externa bem como aumentar a eficiência e a produtividade do setor.

Considerando essa situação hipotética, julgue o item a seguir.

Uma das etapas que a referida área especializada em dados precisará desenvolver é a de análise exploratória, que consiste em pesquisar formas de criptografar os dados em big data da Internet e em inteligências artificiais abertas.

- **A)** Certo
- **B)** Errado

Gabarito: sem gabarito confiável

> [!quote]- Comentário do TEC
> **Afirmativa ERRADA. Vejamos:**
>
> De forma geral, a Análise Exploratória de Dados (ou AED) é uma abordagem do campo da estatística e ciência de dados que tem como objetivo resumir, visualizar e entender a estrutura de um conjunto de dados, geralmente através de métodos visuais. Nesse sentido, a AED permite extrair informações significativas e insights considerados preliminares a partir dos dados, identificando padrões, tendências, relações e possíveis outliers (valores discrepantes) que podem ser úteis para análises posteriormente mais avançadas.
>
> Conforme [1] Chatfield:
>
> A análise introdutória dos dados é frequentemente chamada de análise exploratória de dados (abreviação EDA), baseado no título do livro de Tukey (1977), que descreve uma variedade de técnicas aritméticas e gráficas para explorar dados.... **Podemos definir que os dois principais objetivos do EDA são iniciar a formulação do modelo e ajudar a descrição dos dados... **seu primeiro objetivo é bastante óbvio, que possibilita começar examinando, resumindo e explorando dados...
>
> Fonte: Chatfield, página 45
>
> **   **
>
> Segundo Medri [2]:
>
> A análise exploratória de dados nos fornece um extenso repertório de métodos para um estudo detalhado dos dados, antes de adaptá-los. Nessa abordagem, a finalidade é obter dos dados a maior quantidade possível de informação, que indique modelos plausíveis a serem utilizados numa fase posterior, a análise confirmatória de dados ou inferência estatística.
>
> Fonte: **MEDRI,. Página 2**
>
> **Portanto a afirmativa está ERRADA, pois o objetivo da análise exploratória dos dados é realizar uma análise preliminar, através da identificação de padrões e tendências, permitindo um entendimento básico e preliminar dos dados e das relações existentes entre as variáveis.**
>
> **Correção:**
>
> Uma das etapas que a referida área especializada em dados precisará desenvolver é a de análise exploratória, ~~que consiste em pesquisar formas de criptografar os dados em big data da Internet e em inteligências artificiais abertas~~ que consiste em realizar uma análise preliminar, através da identificação de padrões e tendências, ajudando a prepará-los adequadamente para análises mais avançadas.
>
> **Fonte:**
>
> **- [1] CHATFIELD, Chris. Problem solving: a statistician's guide. CRC Press, 1995. Disponível em: https://handoutset.com/wp-content/uploads/2022/07/Problem-Solving-A-Statisticians-Guide-Christopher-Chatfield-auth..pdf**
>
> **- [2] MEDRI, Waldir. Análise exploratória de dados. Londrina: Universidade Estadual de Londrina, 2011. Disponível em: https://docs.ufpr.br/~benitoag/apostilamedri.pdf**
>
> **- https://www.inf.ufsc.br/~andre.zibetti/probabilidade/aed.html**
>
> **- https://ebaconline.com.br/blog/analise-exploratoria-de-dados-o-que-e**
>
> **- https://www.oncase.com.br/blog/data-driven/analise-exploratoria-de-dados/**
>
> **- http://www.each.usp.br/lauretto/SIN5008_2011/aula01/aula1**

### Q7 · #2724829 · FGV Analista Judiciário (TJ SE) 2023 · sem resposta

Uma das etapas mais importantes do processo de Mineração de Dados é o pré-processamento dos dados das fontes que, normalmente, apresentam diversos tipos de heterogeneidade. A operação de pré-processamento que transforma dados quantitativos (contínuos) em dados qualitativos, ou seja, atributos numéricos em atributos discretos ou nominais com um número finito de intervalos, obtendo uma partição não sobreposta de um domínio contínuo, é a:

- **A)** Redução;
- **B)** Imputação;
- **C)** Overfitting;
- **D)** Discretização; ✅
- **E)** Undersampling.

Gabarito: **D**

> [!quote]- Comentário do TEC
> **Gabarito: LETRA D.**
>
> **Uma das etapas mais importantes do processo de Mineração de Dados é o pré-processamento dos dados das fontes que, normalmente, apresentam diversos tipos de heterogeneidade. **
>
> **A operação de pré-processamento que transforma dados quantitativos (contínuos) em dados qualitativos, ou seja, atributos numéricos em atributos discretos ou nominais com um número finito de intervalos, obtendo uma partição não sobreposta de um domínio contínuo, é a:**
>
> Questão sobre Data Mining!
>
> Primeiro vamos a definição de Data Mining[1]!
>
> **Mineração de dados** (**data mining**)** é o processo de explorar grandes quantidades de dados à procura de padrões consistentes,** como regras de associação ou sequências temporais, **para detectar relacionamentos **sistemáticos entre variáveis, detectando assim novos subconjuntos de dados.
>
> E o que é o CRIP-DM[2]?
>
> **CRISP-DM** é a abreviação de **Cross Industry Standard Process for Data Mining**, que pode ser traduzido como Processo Padrão Inter-Indústrias para Mineração de Dados. É um modelo de processo de mineração de dados que descreve abordagens comumente usadas por especialistas em mineração de dados para atacar problemas.
>
> Esse processo pode ser divido nas seguintes fases:
>
>  **Entender o Negócio: **foca em entender o objetivo do projeto a partir de uma perspectiva de negócios, definindo um plano preliminar para atingir os objetivos.
>  **Entender os Dados**: recolhimento de dados e inicio de atividades para familiarização com os dados, identificando problemas ou conjuntos interessantes.
>  **Preparação dos Dados**: **construção do conjunto de dados final a partir dos dados iniciais. Normalmente ocorre várias vezes no processo.**
>  **Modelagem**: várias técnicas de modelagem são aplicadas, e seus parâmetros calibrados para otimização. Assim, é comum retornar à **Preparação dos Dados** durante essa fase.
>  **Avaliação**: é construído um modelo que parece ter grande qualidade de uma perspectiva de análise de dados. No entanto, é necessário verificar se o modelo atinge os objetivos do negócio.
>  **Implantação**: o conhecimento adquirido pelo modelo é organizado e apresentado de uma maneira que o cliente possa utilizar.
>
> Galera, o que o examinador pede?
>
> Procedimentos relativos a **PREPARAÇÃO DOS DADOS, na parte de transformação**
>
> E como funciona?
>
> Não há um processo certo definido!
>
> Há vários autores q definem várias técnicas diferentes
>
> Vamos a algumas principais:
>
>  **Limpeza de dados:** Os dados originais do seu dataset podem conter muitas partes irrelevantes ou ausentes. Para lidar com esta situação, a limpeza de dados é essencial. Ela envolve o manuseio e/ou preenchimento de dados ausentes, redução de ruídos, identificação e remoção de valores aberrantes e a resolução de inconsistências.
>  **Transformação de dados:** Essa etapa é executada para transformar os dados originais em formatos mais apropriados e adequados para o processo de mineração. Envolve as seguintes atividades:
>
>  **Normalização**: Isso é feito para dimensionar os valores dos dados em um intervalo especificado, como -1,0 a 1,0 ou 0,0 a 1,0.
>  **Seleção de Atributos**: Nesta ação novos atributos são gerados a partir do conjunto de atributos fornecido para ajudar no processo de mineração.
>  **Discretização: É o processo de transferência de funções contínuas, modelos, variáveis e equações em contrapartes discretas. Isso é importante, pois alguns algoritmos só trabalham com entradas de valores discretos, não conseguindo prever valores contínuos. A discretização cria um número limitado de possíveis estados.**
>  **Geração de hierarquia de conceitos**: Aqui, os atributos são convertidos para um nível superior na hierarquia. Por exemplo: o atributo “cidade” pode ser convertido em “país”.
>
>  **Redução de dados: **A mineração de dados é usada, principalmente, para lidar com grande volume de dados. Por isso, o processamento computacional se torna cada vez mais complexo. Para aumentar a eficiência e reduzir os custos usamos o processo de redução de dados. Suas principais etapas são:
>
>  **Agregação de cubo de dados**
>  **Seleção de subconjunto de atributos**
>  **redução da numerosidade**
>  **Redução de dimensionalidade**
>
> Como visto, o examinador quer "**a operação de pré-processamento que transforma dados quantitativos (contínuos) em dados qualitativos, ou seja, atributos numéricos em atributos discretos**"
>
> E como vimos é a **Discretização**!
>
> Gabarito da questão **LETRA D.**
>
> **Fonte: **[1]https://pt.wikipedia.org/wiki/Minera%C3%A7%C3%A3o_de_dados
>
> [2]https://pt.wikipedia.org/wiki/Cross_Industry_Standard_Process_for_Data_Mining

### Q8 · #2050322 · FGV Analista Judiciário (TJDFT) 2022 · sem resposta

Maria está explorando a seguinte tabela da base de dados de vendas do mercado HortVega:

 IDvenda

 ItensComprados

 1
 Cacau, castanha, cogumelo, chia

 2
 Cacau, chia

 3
 Cacau, aveia

 4
 Castanha, cogumelo, tâmara

Utilizando técnicas de Mineração de Dados, Maria encontrou a seguinte informação:

 Se um cliente compra Cacau, a probabilidade de ele comprar chia é de 50%. Cacau => Chia, suporte = 50% e confiança = 66,7%.

 Para explorar a base de dados do HortVega, Maria utilizou a técnica de Mineração de Dados:

- **A)** normalização;
- **B)** classificação;
- **C)** regra de associação; ✅
- **D)** clusterização;
- **E)** redução de dimensionalidade.

Gabarito: **C**

> [!quote]- Comentário do TEC
> **Gabarito: LETRA C.**
>
> **Maria está explorando a seguinte tabela da base de dados de vendas do mercado HortVega:**
>
> **  **
>
>  **IDvenda**
>
>  **ItensComprados**
>
>  **1**
>
>  **Cacau, castanha, cogumelo, chia**
>
>  **2**
>
>  **Cacau, chia**
>
>  **3**
>
>  **Cacau, aveia**
>
>  **4**
>
>  **Castanha, cogumelo, tâmara**
>
> **  **
>
> **Utilizando técnicas de Mineração de Dados, Maria encontrou a seguinte informação:**
>
> **Se um cliente compra Cacau, a probabilidade de ele comprar chia é de 50%. Cacau => Chia, suporte = 50% e confiança = 66,7%.**
>
> Questão de Data Mining, pela definição:
>
> **Mineração de dados** (**data mining**) é o processo de explorar grandes quantidades de dados à procura de padrões consistentes, como regras de associação ou sequências temporais, para detectar relacionamentos** **sistemáticos entre variáveis, detectando assim novos subconjuntos de dados.
>
> Wikipédia
>
> O examinador pede especificamente sobre uma caso em especfico:
>
> **e um cliente compra Cacau, a probabilidade de ele comprar chia é de 50%. Cacau => Chia, suporte = 50% e confiança = 66,7%.**
>
> Galera, trata-se de uma regra de associação!
>
> A tarefa de associação consiste em identificar quais atributos estão relacionados.
>
> Apresentam a forma: **SE atributo X ENTÃO atributo Y. **
>
> É uma das tarefas mais conhecidas devido aos bons resultados obtidos, principalmente nas análises da **"Cestas de Compras"(Market Basket)**, onde identificamos quais produtos são levados juntos pelos consumidores.
>
> Alguns exemplos:
>
>  Determinar os casos onde um novo medicamento pode apresentar efeitos colaterais;
>  Identificar os usuários de planos que respondem bem a oferta de novos serviços.
>
> Enxergando visualmente para facilitar, vemos que um exemplo de um mercado, onde se uma pessoa compra leite:
>
>  71% de chance de levar pão; **SE leite ENTÃO pão = 71%.**
>  43% de chance de levar ovo; **SE leite ENTÃO ovo = 43%.**
>  29% de chance de levar papel higiénico. **SE leite ENTÃO papel_higiênico = 29%**.
>
> Gabarito da questão **LETRA C.**
>
> **Aprofundando: Vamos calcular o suporte e confiança**
>
> A equação do suporte é dada por:
>
> e o cálculo da confiança é:
>
> Para entender melhor e responder a questão em relação à aplicação de suporte e confiança na geração de regras de associação, vamos usar a base de dados dada pelo examinador:
>
>  **IDvenda**
>
>  **ItensComprados**
>
>  **1**
>
>  **Cacau, castanha, cogumelo, chia**
>
>  **2**
>
>  **Cacau, chia**
>
>  **3**
>
>  **Cacau, aveia**
>
>  **4**
>
>  **Castanha, cogumelo, tâmara**
>
> Ao se observar a base de dados, são encontradas quatro transações (linhas) e vários produtos diferente. A regra gerada que explica** Cacau => Chia **tem o suporte de** 0.50, porque elas aparecem em duas das quatro transações** encontradas na base de dados ( 2/4=0.5 ).
>
> Já a confiança desta regra é de 0.66 porque o **Chia** aparece em duas transações, das três vezes que existe **Cacau** na base de dados ( 2/3=0.66 ).
>
> A dica é:
>
> suporte? compara em relação a todo o banco de dados
>
> confiança? compara somente no universo do que se está usando a regra de associação
>
> **Fonte: **[1]https://diegonogare.net/2020/05/explicando-o-algoritmo-de-regra-de-associacao/

### Q9 · #1390310 · CEBRASPE (CESPE) Profissional de Tecnologia da Informação (ME) 2020 · sem resposta

Julgue o seguinte item, a respeito de big data.

A análise de regressão em mineração de dados tem como objetivos a sumariação, a predição, o controle e a estimação.

- **A)** Certo ✅
- **B)** Errado

Gabarito: **A**

> [!quote]- Comentário do TEC
> **Gabarito: CERTO.**
>
> Julgue o seguinte item, a respeito de big data.
>
> **A análise de regressão em mineração de dados tem como objetivos a sumariação, a predição, o controle e a estimação.**
>
> Galera, o que é a análise de regressão [1]?... Leitura longa, mas que vale a pena:
>
> **A análise de regressão é uma maneira de classificar matematicamente qual variáveis ​​realmente tem um impacto. Esta técnica responde às perguntas: quais os fatores que mais importam? O que podemos ignorar? Como esses fatores interagem uns com os outros? E, talvez o mais importante, quão certos somos sobre todos esses fatores?**
>
> Que tal um exemplo: suponha que você seja um gerente de vendas tentando prever os números do próximo mês. Você sabe que dezenas, talvez até mesmo centenas de fatores, como o tempo para a promoção, um competidor, um boato de um modelo novo e melhorado, podem afetar o número. Talvez as pessoas da sua organização tenham até uma teoria sobre o que terá o maior efeito nas vendas. “Confie em mim. Quanto mais chuva nós temos, mais vendemos. ‘” Seis semanas após a promoção do concorrente, as vendas sobem “.
>
> Na análise de regressão, esses fatores são chamados de variáveis. Você tem sua variável dependente – o principal fator que você está tentando entender ou prever. No exemplo acima, a variável dependente é a venda mensal. E, então você tem suas variáveis independentes – os fatores que você suspeita ter um impacto em sua variável dependente.
>
> Por exemplo, se considerarmos o Eixo horizontal (X) como quantidade de vendas no mês e o Eixo vertical (Y) como quantidade de chuva, vemos que tem uma correlação entre as variáveis X e Y:
>
> Ou seja, com a analisando a linha de regressão (análise de regressão), temos:
>
>  **sumariação: **É uma linha (ou função) que define e resume o comportamento padrão dos dados (se cresce, decresce, etc...)
>  **predição: **Como temos o comportamento padrão, podemos predizer dados futuros da reta.
>  **controle: **Podemos resumir controle como a medição das variações ocorridas em uma regressão (erro padrão)
>  **estimação: **Pode se estimar qual os valores de uma variável X e como elas se relacionam com Y
>
> Mas professor, sumariação??? galera sumarizar é o fato de resumir algo!
>
> Isso é alcançado na regressão linear quando enxergamos uma reta que resume o comportamento de vários dados...
>
> No exemplo da imagem a reta em vermelho já me resume que os dados seguem um padrão crescente, o coeficiente algular e etc.
>
> Portanto, a **análise de regressão em mineração de dados tem como objetivos a sumariação, a predição, o controle e a estimação.**
>
> Gabarito da questão **CERTO.**
>
> **Fonte: **
>
> [1]https://www.fm2s.com.br/o-que-e-analise-de-regressao/

### Q10 · #1390281 · CEBRASPE (CESPE) Profissional de Tecnologia da Informação (ME) 2020 · sem resposta

No que se refere à mineração de dados, julgue o item a seguir.

A correlação assíncrona pode indicar um alto coeficiente de similaridade entre dois eventos, mesmo que eles tenham iniciado em momentos distintos.

- **A)** Certo
- **B)** Errado

Gabarito: **C**

> [!quote]- Comentário do TEC
> **Gabarito: CORRETO.**
>
> **A correlação assíncrona pode indicar um alto coeficiente de similaridade entre dois eventos, mesmo que eles tenham iniciado em momentos distintos.**
>
> Questão de Correlação (estatística para Data Mining).
>
> Galera, o que é uma Correlação[1]?
>
> Em probabilidade e estatística, correlação, dependência ou associação é qualquer relação estatística (causal ou não causal) entre duas variáveis e** correlação é qualquer relação dentro de uma ampla classe de relações estatísticas que envolva dependência entre duas variáveis. Por exemplo, a correlação entre a estatura dos pais e a estatura dos pais e dos filhos. Embora seja comumente denotada como a medida de relação entre duas variáveis aleatórias, correlação não implica causalidade. Em alguns casos, correlação não identifica dependência entre as variáveis. Em geral, há pares de variáveis que apresentam forte dependência estatística, mas que possuem correlação nula.** Para este casos, são utilizadas outras medidas de dependência.
>
> **Em outras palavras a correlação procura avaliar a similaridade entre duas variáveis numéricas.**
>
> Este tipo de análise não indica causalidade, ou seja, não diz se um atributo leva a outro, se é causa de outro (ou se um é consequência de outro), apenas diz que há uma **RELAÇÃO** entre os atributos, pelos seus valores quantitativos.
>
> Vamos trazer pro mundo dos concursos, imagina que você esta estudando pra um concurso, então qual séria uma das principais análises de correlação que você poderia utilizar?
>
>  número de horas estudadas X número de questões acertadas
>  número de questões respondidas por matéria X número de questões acertadas por matéria
>
> E assim por diante!
>
> Podemos enxergar visualmente um exemplo de correlação entre duas funções onde há um grau de similaridade:
>
> **Então o que seria a Correlação Assíncrona?**
>
> **E quando pode haver correlação entre duas variáveis mas utilizando como marco zero momentos diferentes no tempo.**
>
> **Ou seja, é quando há uma relação de causa-efeito, nem sempre o efeito é imediato.**
>
> O efeito sempre vem depois e pode vir um dias depois, semanas depois, anos depois e assim por diante!
>
> Um bom exemplo que podemos ter disso é a relação entre o nível de educação de um país e o seu IDH! Não é de imediato que o IDH sobe mas sabemos que o país tende a melhorar seu IDH quando a educação tem melhores (causa-efeito)
>
> Podemos enxergar visualmente um exemplo de correlação assíncrona entre duas funções onde há um grau de similaridade:
>
> Portanto, **a correlação assíncrona pode indicar um alto coeficiente de similaridade entre dois eventos, mesmo que eles tenham iniciado em momentos distintos.**
>
> Gabarito da questão **CORRETO.**
>
> **Fonte:** [1]https://pt.wikipedia.org/wiki/Correlação

### Q11 · #942852 · FCC Analista Judiciário (TRF 4ª Região) 2019 · sem resposta

Um Tribunal pretende analisar fatos (fatores ambientais e perfis profissionais, entre outros) que esclareçam por que alguns colaboradores se destacam profissionalmente enquanto outros não se desenvolvem e acabam por se desligar do órgão. Para facilitar essa análise, o Tribunal solicitou um auxílio tecnológico que indique quais características nos fatos apresentam razões positivas que justifiquem investimentos mais robustos no treinamento de colaboradores que tendem a se destacar a médio e longo prazos.

 Para tanto, o Analista implantará um processo de análise científica preditiva com base em dados estruturados, que consiste na obtenção de padrões que expliquem e descrevam tendências futuras, denominado

- **A)** snowflake.
- **B)** drill over.
- **C)** star schema.
- **D)** slice accross.
- **E)** data mining. ✅

Gabarito: **E**

> [!quote]- Comentário do TEC
> **Gabarito: Letra E.**
>
> Pessoal, essa é uma **típica questão** de **data mining** da FCC: ela apresenta uma situação real, descreve um problema e pergunta qual a técnica poderia ser utilizada para obter o resultado desejado.
>
> O enunciado descreve uma situação em que um Analista pretende analisar diferentes fatos que podem influenciar no desempenho de alguns colaboradores do órgão. A ideia é descobrir quais são os fatores que influenciam positivamente, fazendo o profissional se destacar, para realizar investimentos robustos a fim de estimular esses fatores.
>
> Para isso, pretende-se utilizar uma técnica de análise científica preditiva para obter padrões que expliquem e descrevam tendências futuras. Uma análise preditiva é uma análise realizada sobre fatos atuais e históricos para fazer previsões sobre eventos futuros.
>
> Vamos analisar as alternativas, buscando qual seria a técnica mais adequada:
>
> **a)  snowflake.**
>
> **ERRADA**. O snowflake é um modelo utilizado na modelagem multidimensional de dados em data warehouses. Nesse modelo temos uma tabela fato no centro e múltiplas tabelas dimensão conectadas a ela. Essas tabelas dimensão são normalizadas.
>
> Perceba que esse modelo não se aplica no caso da questão.
>
> **b)  drill over.**
>
> **ERRADA**. A alternativa parece ter "inventado" uma operação OLAP (**O**n**l**ine **A**nalytical **P**rocesing) que não existe. O que existe são as operações drill-up, drill-down, drill-across e drill-through.
>
> De toda forma, no contexto do OLAP, essas operações são aplicadas para gerar relatórios a partir de um grande conjunto de dados, para que os gestores possam analisar os dados do negócio sob diferentes perspectivas.
>
> Note, entretanto, que no OLAP nós não temos extrações de padrões e correlações implícitas: isso é característica particular da mineração de dados, através de diversas técnicas como redes neurais, por exemplo.
>
> **c)  star schema.**
>
> **ERRADA**. O star schema é outro modelo utilizado na modelagem multidimensional de dados em data warehouses. Nesse modelo temos uma tabela fato no centro e apenas uma única tabela para cada dimensão, pois elas não estão normalizadas.
>
> Perceba que esse modelo também não se aplica no caso da questão.
>
> **d)  slice accross.**
>
> **ERRADA**. Outra operação que não existe no contexto do OLAP e mistura o nome de duas outras que existem: slice e drill-across.
>
> De toda forma, aqui cabe o mesmo comentário da alternativa b): as operações OLAP não se aplicariam na situação apresentada pois não são capazes de extrair padrões e correlações implícitas de dados.
>
> **e)  data mining.**
>
> **CORRETA**. Essa é a alternativa que mais se encaixa no contexto apresentado pela questão. Data mining (ou mineração de dados) é o **processo de investigar uma grande quantidade de dados em busca de padrões e correlações implícitas**, muitas vezes difíceis de se perceber pela simples observação. Observe algumas palavras-chave do texto que nos ajudam a identificar que se trata dessa técnica:
>
> (...) Para tanto, o Analista implantará um processo de **análise **científica** preditiva** com base em dados estruturados, que consiste na **obtenção de padrões** que **expliquem e descrevam tendências futuras,** denominado
>
> Concluímos, assim, que o **gabarito é letra E**.

## JSON (JavaScript Object Notation) (6)

### Q14 · #3238590 · CEBRASPE (CESPE) Gestor de Apoio às Atividades Policiais Civis (PC DF) 2025 · sem resposta

Acerca de API, julgue o item a seguir.

Em conformidade com o formato JSON, os dados de um cliente podem ser representados da forma apresentada a seguir.

{

“cliente:” {

“nome:” “João da Silva”,

“cpf:” “123.456.789-10”

}

}

- **A)** Certo
- **B)** Errado

Gabarito: sem gabarito confiável

> [!quote]- Comentário do TEC
> **Gabarito:**** Errada**
>
> A questão trata da notação JSON. A sigla significa JavaScript Object Notation. Ela é baseada em texto e com pares de nomes. É muito usado em APIs REST para a troca de dados.  Vamos ver abaixo um exemplo simples da notação para conferir sua sintaxe:
>
> **JSON**
>
> {
>  "id":1,
>  "nome":"Alexandre Gama",
>  "endereco":"R. Qualquer"
> }
>
> **Fonte: https://www.devmedia.com.br/o-que-e-json/23166**
>
> **Portanto, podemos perceber a estrutura da questão está errada, pois  não está de acordo com a notação, pois coloca os dois pontos ":" junto a palavra "nome" e não fora, conforme o exemplo que foi dado acima. Veja em vermelho o detalhe do erro abaixo:**
>
> {
>
> “cliente**:” **{
>
> “nome**:” **“João da Silva”,
>
> “cpf**:” **“123.456.789-10”
>
> }
>
> }

### Q15 · #3384047 · FCC Técnico Judiciário (TRT 15ª Região) 2025 · sem resposta

Os JSON Web Tokens (JWT)

- **A)** contêm uma estrutura de três partes: cabeçalho, payload e assinatura. ✅
- **B)** são sempre armazenados em cookies do navegador.
- **C)** só podem ser utilizados em aplicações móveis.
- **D)** requerem obrigatoriamente uma conexão segura (HTTPS) para seu funcionamento.
- **E)** servem para implementação de long-polling em aplicações web.

Gabarito: **A**

> [!quote]- Comentário do TEC
> **Gabarito**: **Letra A**
>
> A nossa questão trata do padrão JWT que é o JSON Web Token, um formato para autenticação bastante versátil e seguro. Vejamos abaixo uma descrição sobre ele:
>
> JWT significa JSON Web Token e é uma técnica RFC-7519 que é padrão com **a função de autenticação entre duas partes, por meio de um token assinado**. Ele transmite e armazena de forma segura os objetos JSON entre diferentes aplicações.
>
> O JWT é assinado usando uma chave secreta com algoritmo HMAC ou um par de chaves públicas e privadas RSA ou ECDSA.
>
> **A origem desse tipo de token**
>
> O token JWT surgiu como um padrão da Internet para a criação de dados com assinatura opcional e/ou criptografia, definido pela RFC-7519.
>
> Ele tem como base outros padrões baseados em JSON, como o JSON Web Signature e o JSON Web Encryption. Além disso, é vantajoso por ser compacto, seguro para URL e fácil de usar, especialmente em um contexto de login único no navegador da web.
>
> O JSON Web Token faz parte de uma família de especificações conhecida como JOSE (JSON Object Signing and Encryption), em português significa Assinatura e criptografia de objetos JSON.
>
> **Fonte: https://www.totvs.com/blog/gestao-para-assinatura-de-documentos/jwt-token/ **
>
> **Feita essa breve introdução sobre eles, vamos aos itens:**
>
> **a) ** contêm uma estrutura de três partes: cabeçalho, payload e assinatura.
>
> **Correta**. Sim, de fato na estruturação desses tokens temos essas 3 partes. Vejamos:
>
> O **JSON Web Token** é um padrão da Internet para a criação de dados com assinatura opcional e/ou criptografia cujo **payload** contém o JSON que afirma algum número de declarações. Os tokens são assinados usando um segredo privado ou uma chave pública/privada.
>
> Estrutura
>
> Um JWT é composto de três partes, o header, o payload e a assinatura, todas são escritas em JSON, e são codificadas usando Base64.
>
> O **header** especifica se o token será assinado, e caso seja qual o algorítmo usado para a assinatura usando a declaração obrigatória alg (algorítmo). Além disso pode conter as declarações opcionais typ (tipo de mídia) e cty (tipo de conteúdo).
>
> {
> "alg": "HS256",
> "typ": "JWT"
> }
>
> O **payload** pode conter qualquer tipo de dado relevante para a aplicação, não existem declarações obrigatórias.
>
> {
> "sub": "1234567890",
> "name": "John Doe",
> "admin": true
> }
>
> A **assinatura** consiste da codificação e encriptação do header, payload e um segredo. Esse campo é usado para provar a autenticidade de um token, prevenindo que ele possa ser modificado por um agente malicioso. As declarações registradas para a assinatura são:
>
>  **iss** (issuer) quem criou o token;
>  **sub** (subject) sobre quem o token se refere;
>  **aud** (audience) para quem o token é esperado;
>  **exp** (expiration) data de expiração;
>  **nbf** (not before) a partir de quando o token é valido;
>  **iat** (issued at) data de criação;
>  **jti** (jwt id) identificador único;
>
> **fonte: https://pt.wikipedia.org/wiki/JSON_Web_Token#:~:text=Estrutura,declara%C3%A7%C3%A3o%20obrigat%C3%B3ria%20alg%20(algor%C3%ADtmo).**
>
> **b) ** são sempre armazenados em cookies do navegador.
>
> **Errada**. Eles não são sempre armazenados nos cookies, podendo ser armazenados também localmente, embora não seja tão seguro. Vejamos abaixo:
>
> Na maioria das aplicações, quando recebemos um token JWT do servidor, por via de regra pensamos:
>
> "Onde eu vou armazenar esse token para evitar ter que logar o usuário todas as vezes?" – Praticamente todo mundo
>
> E, na maioria das vezes, o LocalStorage é o local escolhido. Ele é uma API de uso extremamente simples, armazena dados entre sessões e entre abas, então desde que a aba esteja no mesmo domínio, o browser vai armazenar o token e permitir que ele seja usado. É uma das formas mais eficientes de se fazer um login.
>
> O maior problema é que ele pode ser acessado facilmente via JS, então qualquer site com uma vulnerabilidade a XSS, ou seja, a possibilidade de fazer um script malicioso ser executado no domínio, vai fazer com que o token seja automaticamente inseguro,
>
> **fonte: https://blog.lsantos.dev/jwt-seguro/**
>
> **c) ** só podem ser utilizados em aplicações móveis.
>
> **Errada. **Podem ser utilizados tanto por aplicações normais quanto móveis.
>
> **d) ** requerem obrigatoriamente uma conexão segura (HTTPS) para seu funcionamento.
>
> **Errada. **Eles podem ser utilizados com o HTTP, porém não é considerado seguro.
>
> **e) ** servem para implementação de long-polling em aplicações web.
>
> **Errada**. Eles não servem para implementar long-pooling. O  long-polling é uma técnica para manter uma conexão aberta com um servidor para receber atualizações em tempo real  e não tem relação com o token JWT.

### Q16 · #3171184 · FGV Analista de Tecnologia da Informação (DATAPREV) 2024 · sem resposta

Sobre as tecnologias XML, XSLT e JSON, assinale a opção **correta. **

- **A)** O XML é mais eficiente que o JSON em termos de legibilidade e compactação de dados, sendo amplamente utilizado em aplicações web modernas devido à sua simplicidade.
- **B)** O XSLT é uma linguagem utilizada para transformar documentos JSON em outro formato, como HTML ou XML.
- **C)** O JSON é amplamente utilizado em APIs devido à sua estrutura simples e leve, que facilita o transporte de dados entre cliente e servidor. ✅
- **D)** Tanto XML quanto JSON têm suporte nativo para transformação de dados utilizando XSLT, o que facilita sua manipulação em diferentes formatos.
- **E)** O XML e o JSON são formatos estritamente equivalentes em termos de expressividade e uso no armazenamento e transporte de dados em diferentes plataformas.

Gabarito: **C**

> [!quote]- Comentário do TEC
> **Gabarito**:** Letra C**
>
> A questão trata da diferença entre três tipos de formato de arquivos que são o XML, JSON e XSLT. O XML trabalha com o conceito de tags e tem uma estruturação um pouco mais rígida. Já o JSON, é um formato mais leve que trabalha com os pares de chave valor e tem estruturação mais enxuta. Por fim, o XSLT é um formato que é de transformação do XML para outro tipo de formato de arquivo.
>
> Vejamos abaixo uma descrição sobre eles:
>
> **1. JSON - A Opção Mais Amigável**
>
> JSON, ou JavaScript Object Notation, fala uma língua que todos entendem. Esta linguagem é um formato leve de intercâmbio de dados que é fácil de ler e direto. Imagine-o como uma coleção de textos simples e legíveis que carrega informações. Não é apenas para JavaScript; JSON se tornou uma escolha popular para muitas linguagens de programação devido à sua simplicidade.
>
> Por exemplo, se você quiser informar a um computador sobre um gato, JSON representaria assim:
>
> ‍
>
> {
>
> "animal": "cat",
>
>   "color": "gray",
>
>   "age": 3
>
> }
>
> ‍
>
> **2. XML - Maturidade com Estrutura**
>
> XML, ou eXtensible Markup Language, traz estrutura à conversa. Ele usa tags para definir pedaços de dados e suas relações, criando uma estrutura em forma de árvore. Embora o XML possa parecer um pouco mais formal, é poderoso e existe há bastante tempo, tornando-se uma escolha confiável para diversas aplicações.
>
> Se quisermos expressar a mesma informação do gato em XML, ficaria assim:
>
> ‍
>
> <animal>
>
>   <type>cat</type>
>
>   <color>gray</color>
>
>   <age>3</age>
>
> </animal>
>
> **Fonte: https://www.sensedia.com.br/pillar/formatos-de-dados-json-xml-etc**
>
> **eXtensible Stylesheet Language Transformations** (**XSLT**) é uma linguagem declarativa usada para converter documentos XML em outros documentos XML, HTML, PDF, texto simples e assim por diante.
>
> O XSLT possui seu próprio processador que aceita entrada XML ou qualquer formato conversível para um modelo de dados XQuery e XPath. O processador XSLT produz um novo documento baseado no documento XML e em uma folha de estilo XSLT, não fazendo alterações nos arquivos originais no processo.
>
> **Fonte: https://developer.mozilla.org/pt-BR/docs/Glossary/XSLT**
>
> Agora, vamos em busca da opção correta:
>
> **a) **O XML é mais eficiente que o JSON em termos de legibilidade e compactação de dados, sendo amplamente utilizado em aplicações web modernas devido à sua simplicidade.
>
> **Errada**. O XML não é mais eficiente que o JSON em termos de legibilidade, pois o JSON é ais leve e direto, não possuindo uma rigidez tão grande de sintaxe. A relação é a inversa.
>
> **b) **O XSLT é uma linguagem utilizada para transformar documentos JSON em outro formato, como HTML ou XML.
>
> **Errada. **Ela é utilizada para transformar o XML em outros formatos.
>
> **c) **O JSON é amplamente utilizado em APIs devido à sua estrutura simples e leve, que facilita o transporte de dados entre cliente e servidor.
>
> **Correta**. O JSON é de fato amplamente utiliza em APIs, principalmente REST. O fato de ser simples e leve realmente auxilia nesse processo.
>
> **d) **Tanto XML quanto JSON têm suporte nativo para transformação de dados utilizando XSLT, o que facilita sua manipulação em diferentes formatos.
>
> **Errada. **Somente o XML tem esse suporte nativo para a transformação para XSLT, já que o seu propósito de uso foi o de trabalhar especificamente com o XML.
>
> **e) **O XML e o JSON são formatos estritamente equivalentes em termos de expressividade e uso no armazenamento e transporte de dados em diferentes plataformas.
>
> **Errada. **Não são estritamente equivalentes, já que o armazenamento e transporte do JSON é mais simples.

### Q17 · #2817050 · FCC Analista Judiciário (TRT 12ª Região) 2023 · sem resposta

Um Analista está desenvolvendo um sistema de registro de processos trabalhistas e precisa enviar para o servidor as informações dos processos em um documento no formato JSON. A abordagem adequada para representar vários processos de forma organizada e acessível, tomando a manipulação e a iteração mais fáceis, é utilizar

- **A)** uma structure JSON com uma única propriedade contendo todos os processos no formato string.
- **B)** um array JSON com vários objetos, cada um deles contendo os dados de um processo em particular. ✅
- **C)** um único objeto JSON com cada processo descrito como uma propriedade separada.
- **D)** um objeto JSON com chaves numéricas para representar cada processo.
- **E)** um array JSON com objetos contendo apenas os números dos processos.

Gabarito: **B**

> [!quote]- Comentário do TEC
> **Gabarito:**** Letra B**
>
> A questão trata do formato de estruturação de documentos JSON e pede que se assinale qual é a abordagem adequada para representar diversos processos, de forma organizada e acessível.
>
> **Essa forma de representação é por meio de um "array", já que essa estrutura permite a armazenagem de diversos objetos, cada um contendo dados dos processos e não somente alguns dados**.
>
> Vejamos abaixo uma descrição dessa estrutura dinâmica para armazenagem:
>
> O que é o JSON Array e para que serve?
>
> Quando falamos de um Array, estamos falando de um **tipo de estrutura de dados usado nas principais linguagens de programação** durante o desenvolvimento dos mais diferentes modelos de aplicações. Um JSON Array é, basicamente, essa mesma estrutura de dados aplicada nos arquivos de tipo JSON — também utilizada no Javascript.
>
> Por isso, caso você já tenha alguma intimidade com os arrays, ficará muito mais fácil de entender sua utilidade aplicada nos arquivos JSON. Entre as principais características, podemos citar o** armazenamento de valores**:
>
>  do tipo números inteiros (Integer);
>  caracteres (String);
>  boolean (Boolean);
>  valores nulos (NULL);
>
> Até mesmo, podemos organizar **objetos e outros Arrays, dentro dos Arrays de um arquivo JSON**! Ainda, ao trabalharmos com esse tipo de arquivo em projetos escritos em Javascript, podemos usar o JSON Array para o armazenamento de diversas expressões características da linguagem,** como funções e o valor undefined** — ou “indefinido”, usado para representar que o valor de uma variável não foi atribuído (e não **intencionalmente “deixado em branco”**, como é o caso do tipo “**NULL**”).
>
> Quais os tipos de JSON Array?
>
> Na sequência, você acompanha uma curta explicação de cada tipo de JSON Array que utilizamos durante o desenvolvimento de aplicações, fazendo o uso desse formato para **armazenar e processar conjuntos de dados durante sua execução, de maneira leve e sem esforços desnecessários para o sistema**.
>
> **De Objetos**
>
> O JSON nos permite usarmos Arrays de Objetos — ou seja, **podemos ter vários objetos como elementos em um array.** No exemplo que mostramos logo abaixo, você observará a composição de dois filmes, formatados como um objeto JSON em um mesmo array:
>
> **fonte: https://blog.betrybe.com/json-array/ **

### Q18 · #2822483 · FCC Analista Judiciário (TJ BA) 2023 · sem resposta

Considere o código XML a seguir.

 <?xml version="1.0" encoding="UTF-8" ?>

 <acusado>

<nome>Paulo</nome>

<telefones> (71) 98765-8976</telefones>

<telefones> (71) 98756-4678</telefones>

 </acusado>

A representação correta deste código, usando JSON, é

- **A)** {"acusado": {"nome": "Paulo", "telefones": {"(71) 98765-8976","{71}'',''(71) 98756-4678"}}}
- **B)** {"acusado": {" nome": "Paulo", "telefone": "(71) 98765-8976", "telefone": "(71) 98756-4678"}}
- **C)** {"acusado": {" nome": "Paulo", "telefones": {"(71) 98765-8976","(71) 98756-4678"]})
- **D)** {"acusado": {" nome": "Paulo", "telefones": {"(71) 98765-8976","(71) 98756-4678"}}}
- **E)** {"acusado": {" nome": "Paulo", "telefones": ["(71) 98765-8976","(71) 98756-4678"]}}

Gabarito: sem gabarito confiável

### Q19 · #2589467 · CEBRASPE (CESPE) Analista Fazendário Municipal (Pref Fortaleza) 2023 · sem resposta

Acerca de HTTPRequest e JSON, julgue o próximo item.

O processo de adição de comentários em arquivos JSON é igual ao das linguagens de programação, pois, assim como estes, tipicamente ignora comentários quando são executados.

- **A)** Certo
- **B)** Errado

Gabarito: sem gabarito confiável

## XML (5)

### Q20 · #3383853 · FCC Técnico Judiciário (TRT 15ª Região) 2025 · sem resposta

Um Tribunal precisa integrar seus sistemas internos com os de outros tribunais e decide usar XML para o intercâmbio de informações.

Para atender a essa necessidade, é essencial:

 Garantir que os dados trocados sigam uma estrutura bem definida para evitar erros de leitura.
 Validar os arquivos XML antes de processá-los, verificando tanto a estrutura quanto os valores dos dados.

Nesse contexto, sobre o uso de XML e XML Schema (XSD),

- **A)** a Document Type Definition (DTD) é uma ferramenta mais moderna e robusta do que o XML Schema para validação de documentos XML.
- **B)** o XML Schema é adequado para validar tanto a estrutura quando os valores dos elementos em um documento XML.
- **C)** um arquivo XML é suficiente para garantir que os dados trocados estejam sempre corretos e completos.
- **D)** o XML Schema (XSD) pode ser usado para definir a estrutura do XML, mas não pode validar os valores dos elementos.
- **E)** a validação com o XML Schema só verifica a sintaxe, sem validar a conformidade lógica dos dados.

Gabarito: sem gabarito confiável

### Q21 · #3186889 · CEBRASPE (CESPE) Analista Judiciário (STJ) 2024 · sem resposta

Acerca de Angular, CSS3, HTML5, JavaScript, TypeScript e XML, julgue o próximo item.

XML é uma linguagem de programação voltada para a transferência de dados entre aplicações web e sistemas de outras plataformas.

- **A)** Certo
- **B)** Errado

Gabarito: sem gabarito confiável

### Q22 · #2590800 · CEBRASPE (CESPE) Analista (MPE RO) 2023 · sem resposta

Em XML, a linguagem de marcação que define a estrutura e os elementos que vão compor um documento, além de suportar tipos de dados e namespaces, é chamada de

- **A)** XML Schema.
- **B)** XPATH (XML Path Language).
- **C)** DOM (Document Object Model).
- **D)** XSLT (eXtensible Stylesheet Language Transformations).
- **E)** DTD (Document Type Definition).

Gabarito: sem gabarito confiável

### Q23 · #2296535 · FCC Técnico Judiciário (TRT 5ª Região) 2022 · sem resposta

Considere o trecho de um arquivo XML schema abaixo.

<xs:element name="mensagem">

<xs:simpleType>

<xs:restriction base="xs:string">

\overset{I}{......}

</xs:restriction>

</xs:simpleType>

</xs:element>

Para definir que o elemento mensagem só aceitará letras minúsculas do alfabeto, entre a e z, a lacuna **I **deve ser corretamente preenchida com

- **A)** <xs:pattern value="[a-z]"/>
- **B)** <xs:enumeration BETWEEN 'a' AND 'z'/>
- **C)** <xs:accept value="[a-z]"/>
- **D)** <xs:pattern min="a" max="z"/>
- **E)** <xs:accept begin="a" end="z"/>

Gabarito: sem gabarito confiável

### Q24 · #1010255 · FCC Técnico Judiciário (TJ MA) 2019 · sem resposta

Considere as instruções abaixo:

 <!DOCTYPE cliente

 [

  <!ELEMENT cliente (nome,cidade)>

  <!ELEMENT nome (#PCDATA)>

  <!ELEMENT cidade (#PCDATA)>

 ]>

 Trata-se de um DTD que define

- **A)** a estrutura e os elementos de um arquivo XML.
- **B)** quais os elementos são válidos em uma página web.
- **C)** os metadados de uma página criada com ASP.NET.
- **D)** os atributos de uma tabela de banco de dados relacional.
- **E)** os formatos de elementos para versionamento de documentos com GIT.

Gabarito: sem gabarito confiável

## Conceitos de Desenvolvimento Web (2)

### Q12 · #3548337 · CEBRASPE (CESPE) Perito Criminal Federal 2025 · sem resposta

Julgue o item seguinte, em relação às tecnologias e aos conceitos do desenvolvimento web.

A principal desvantagem da GraphQL, que é uma linguagem de consulta para APIs, é que ela não suporta consultas complexas que envolvam a combinação de dados de múltiplos recursos em uma única requisição

- **A)** Certo
- **B)** Errado ✅

Gabarito: **B**

> [!quote]- Comentário do TEC
> **Gabarito: ERRADO**
>
> O GraphQL **é uma linguagem de consulta. Seu uso tem como foco as famosas APIs. Segundo o RedHat:
>
> GraphQL é uma linguagem de consulta e ambiente de execução voltada a servidores para as interfaces de programação de aplicações (APIs) cuja prioridade é fornecer exatamente os dados que os clientes solicitam e nada além.
>
> As consultas de GraphQL sempre retornam resultados previsíveis. As aplicações que utilizam GraphQL são rápidas e estáveis porque elas controlam os dados que obtêm, não o servidor. O GraphQL fornece uma descrição completa e compreensível dos dados em sua API, facilitando a evolução das APIs ao longo do tempo e possibilita ferramentas de desenvolvimento poderosas.
>
> Dentre os atributos presentes nesta linguagem, temos as consultas em lote:
>
> O GraphQL permite que várias consultas sejam combinadas em uma única solicitação, o que pode reduzir significativamente o número de viagens de ida e volta entre o cliente e o servidor e melhorar o desempenho.
>
> Isso significa que o aquilo que o item nos diz é **INCORRETO**, visto que o GraphQL tem como vantagem consultas complexas que envolvam combinação de dados múltiplos.
>
> **Referência:** The Role and Impact of GraphQL

### Q13 · #2798153 · CEBRASPE (CESPE) Tecnologista Pleno 2 (CTI) 2024 · sem resposta

Julgue o item que se segue, relativos à OWL e tecnologias semânticas.

Na web semântica, as ontologias são os principais elementos que embasam as lógicas de geração de inferências e essas representações fornecem elementos contendo axiomas, que são as bases lógicas para os motores de inferências.

- **A)** Certo
- **B)** Errado

Gabarito: sem gabarito confiável
