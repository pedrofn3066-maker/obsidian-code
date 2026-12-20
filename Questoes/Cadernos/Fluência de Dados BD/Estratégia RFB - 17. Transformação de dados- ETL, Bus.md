---
tipo: caderno-estrategia
data: 2026-12-20
idCaderno: 902370273
caderno: "Estratégia RFB · 17. Transformação de dados- ETL, Bus"
materia: Fluência de Dados BD
questoes: 57
banca: "FGV"
bancas: {"FGV": 57}
ano_min: 2018
ano_max: 2025
fiscal_pct: 23
fonte: "inbox/RFB/Fluencia-Dados/md/17. Transformação de dados- ETL, Bus.md"
pontos: "[[Questoes/Cadernos/Fluência de Dados BD/Estratégia RFB - 17. Transformação de dados- ETL, Bus]]"
---
# Caderno — Estratégia RFB · 17. Transformação de dados- ETL, Bus

Questões FGV do PDF do curso (`inbox/RFB/Fluencia-Dados/md/17. Transformação de dados- ETL, Bus.md`), gravadas por `PY/estrategia-caderno.py`. Não edite à mão: regerar sobrescreve. Gabarito do próprio PDF. O heading de cada questão está na tabela do fim (o /simulado e o /caderno só sorteiam as que estão nela; ⚠️ = depende de figura ou tem fórmula quebrada na extração, fora da tabela).

Questões: 57. No mapa de headings: 57.

## Componentes, capacidades e práticas de BI (14)

### Q1 · #4001165806 · FGV Analista de Tecnologia da Informação da Fazenda Estadual (SEFAZ AM) 2022 · sem resposta

*Secretaria de Estado da Fazenda do Amazonas* · p. 23

Assinale a opção que apresenta os principais componentes da arquitetura de um sistema de BI.

- **A)** Data lake, big data e dashboard.
- **B)** Data mart, análise de negócio e dashboard.
- **C)** Data mart, extração-transformação-carga e interfaces do usuário.
- **D)** Data warehouse, análise de negócio, business process management e interfaces do usuário. ✅
- **E)** Data warehouse, extração-transformação-carga, ciência de dados, business process management e dashboard.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> de acordo com Turban, o BI tem quatro grandes componentes: Data Warehouse, com seus dados-fonte; Análise de
> Negócio, uma coleção de ferramentas para manipular e analisar os dados do Data Warehouse, incluindo Data Mining
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
>
> (Mineração de Dados); Business Performance Management (BPM), para monitoria e análise do desempenho; e uma
> interface de usuário, como um dashboard (Letra D).
> Vamos recapitular de forma clara o caminho que os dados percorrem dentro de uma estrutura
> de Business Intelligence. Vejamos...
> Tudo começa lá na base, nas fontes de dados — que podem ser sistemas como CRM, ERP,
> Planilhas ou mesmo plataformas OLTP utilizadas no dia a dia das operações. Essas informações,
> por sua vez, são tratadas por uma equipe técnica, responsável por organizar, limpar, padronizar
> e integrar os dados dentro do DW — que funciona como o repositório central e confiável da
> empresa. É nesse ambiente estruturado que os dados ficam prontos para uso analítico.
> A partir daí, entra em cena o usuário de negócio. Com acesso ao DW, ele pode consultar,
> explorar, cruzar informações, testar hipóteses e extrair insights, tudo isso com o objetivo de
> embasar decisões com mais segurança e precisão. Esses resultados chegam então aos gestores
> e executivos, que os utilizam em práticas de BPM. Aqui, os dados ganham um papel
> estratégico: avaliar o desempenho da organização, monitorar metas e redirecionar ações
> quando necessário.
> COMPONENTES
> DESCRIÇÃO
> DATA
> WAREHOUSE
> Partindo do lado esquerdo da figura, vemos um fluxo de dados dos sistemas
> transacionais (Ex: CRM, ERP, etc) até um Data Warehouse, que é um banco
> ou repositório de dados de interesse dos gestores preparado para dar suporte
> a aplicações de tomada de decisão. As aplicações variam de simples
> gerações de relatórios ou consultas a complexas otimizações.
> ANÁLISE DE
> NEGÓCIOS
> Trata-se de um conjunto de ferramentas para manipular, minerar e analisar
> dados, criar relatórios, realizar consultas sob demanda, entre outros. Dessa
> forma, usuários de negócio são capazes de identificar com rapidez e
> facilidade as tendências de desempenho (Ex: usuários podem isolar e
> identificar produtos, clientes ou regiões que apresentam tendências
> significativas de alta ou de baixa, ou que constituem fontes de problemas).
> BPM Este componente permite otimizar o desempenho geral de uma organização
> por meio da conexão de métricas (Ex: informações financeiras) com
> […]

### Q8 · #4001995531 · FGV Auditor de Controle Externo - Tecnologia com Especialidade em Análise de Dados (TCE RR) 2025 · sem resposta

*Tribunal de Contas do Estado de Roraima* · p. 117

No contexto de ferramentas para análise e exploração de dados (Excel avançado, SQL e Business Intelligence - BI), avalie as
afirmativas a seguir.
I. Ferramentas de BI permitem a criação de dashboards interativos e visualizações em tempo real.
II. O SQL é ideal para consultas e manipulação direta de dados armazenados em grandes bancos de dados.
III. O MS Excel oferece maior flexibilidade em análises locais com fórmulas personalizadas.
Está correto o que se afirma em

- **A)** I, apenas.
- **B)** I e II, apenas. 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
- **C)** II e III, apenas.
- **D)** I e III, apenas.
- **E)** I, II e III. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (I) Correto. Ferramentas de BI realmente possibilitam a criação de dashboards interativos e visualizações em tempo
> real, facilitando a análise de dados dinâmicos e a tomada de decisões.
> (II) Correto. O SQL é amplamente utilizado para consultas e manipulação de dados em grandes bancos de dados,
> permitindo operações eficientes e complexas.
> (III) Correto. O MS Excel é conhecido por sua flexibilidade em análises locais, permitindo o uso de fórmulas
> personalizadas para atender a necessidades específicas de análise.
> Gabarito: Letra E

### Q10 · #4002131371 · FGV Sobre o conceito de Business Intelligence, avalie as afirmativas a seguir e assinale (V) para a verdadeira e (F) para a falsa. 2025 · sem resposta

*Auditor Fiscal (SEFAZ PR)* · p. 119

17. Transformação de dados ETL, Business Intelligence e Data Warehouse

( ) Esta tecnologia gera consultas que alimentam relatórios para ajudar a gestão da empresa a tomar decisões mais
informadas.
( ) É um ambiente onde uma vasta quantidade de dados de vários tipos e estruturas pode ser ingerida, armazenada, avaliada e
analisada, fornecendo um local central de armazenamento para dados brutos, com o mínimo de transformação, se houver.
( ) Um de seus objetivos é permitir o acesso interativo (muitas vezes em tempo real) aos dados, possibilitando a manipulação
das informações e oferecendo aos usuários a capacidade de realizar análises apropriadas.
( ) Consiste no armazenamento de dados confidenciais de forma criptografada, garantindo assim a segurança contra acesso
não autorizado.
As afirmativas são, respectivamente,

- **A)** V – V – V – F.
- **B)** F – F – F – V.
- **C)** V – F – V – F. ✅
- **D)** F – V – V – F.
- **E)** V – V – V – V.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (V) Business Intelligence realmente gera consultas que alimentam relatórios, auxiliando na tomada de decisões mais
> informadas pela gestão da empresa.
> (F) Embora BI possa ingerir e armazenar dados, a afirmação não menciona a transformação necessária para análise, o
> que é fundamental no processo de ETL (Extração, Transformação e Carga).
> (V) Um dos objetivos do Business Intelligence é permitir acesso interativo aos dados, possibilitando análises em tempo
> real e manipulação das informações pelos usuários.
> (F) O armazenamento de dados confidenciais de forma criptografada é uma prática de segurança, mas não é uma
> definição de Business Intelligence, que se concentra na análise e interpretação de dados.
> Gabarito: Letra C
> 2025
> FGV
> Tribunal de Contas do Estado de Roraima
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse

### Q19 · #4001755468 · FGV Analista de Pesquisa Energética - Recursos Energéticos (EPE) 2024 · sem resposta

*Empresa de Pesquisa Energética* · p. 132

No contexto de Ciência de Dados, faça a associação correta das quatro utilizações listadas a seguir.
1. Análise descritiva
2. Análise diagnóstica
3. Análise preditiva
4. Análise prescritiva
(  ) Usa dados históricos para fazer previsões precisas sobre padrões de dados que podem ocorrer no futuro. Em suas
técnicas, os computadores são treinados para fazer engenharia reversa de conexões de causalidade nos dados.
(  ) Analisa as potenciais implicações de diferentes escolhas e recomenda o melhor plano de ação fazendo uso de análise de
gráficos, simulação, processamento de eventos complexos, redes neurais e mecanismos de recomendação de machine
learning.
(  ) Analisa os dados para obter insights sobre o que aconteceu ou o que está acontecendo no ambiente de dados. Ela é
caracterizada por visualizações de dados, como gráficos de pizza, gráficos de barras, gráficos de linhas, tabelas ou narrativas
geradas.
(  ) É uma análise aprofundada ou detalhada de dados para entender por que algo aconteceu. Ela é caracterizada por técnicas
como drill-down, descoberta de dados, mineração de dados e correlações.
Assinale a opção que indica a associação correta, na ordem apresentada.

- **A)** 4 – 3 – 2 – 1.
- **B)** 3 – 2 – 1 – 4.
- **C)** 1 – 4 – 3 – 2.
- **D)** 3 – 4 – 1 – 2. ✅
- **E)** 2 – 1 – 4 – 3.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> A análise preditiva (3) faz previsões, a análise prescritiva (4) recomenda ações, a análise descritiva (1) fornece insights
> sobre dados passados e a análise diagnóstica (2) investiga causas de eventos.
> Gabarito: Letra D

### Q34 · #4001789715 · FGV Analista Judiciário - Área Apoio Especializado - Especialidade Governança e Gestão de Tecnologia da 2024 · sem resposta

*Tribunal Regional Federal (1ª Região)* · p. 148

Informação (Poder Judiciário da União)
Após desenvolver seu banco de dados analíticos e disponibilizar algumas interfaces de consulta, o Departamento de
Tecnologia da Informação (DTI) recebeu diversas demandas para implementar painéis com métricas e indicadores de
desempenho e também com algumas séries temporais como, por exemplo, histórico de indexação de processos, taxa de
congestionamento, etc.
Para isso, o DTI deve-se implementar um:

- **A)** data mart;
- **B)** dashboard; ✅
- **C)** barramento de dados;
- **D)** controle de concorrência; 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
- **E)** repositório de metadados.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado. Um data mart é um subconjunto de um data warehouse, focado em uma área específica, mas não se refere
> diretamente à implementação de painéis de métricas e indicadores.
> A letra B está correta.
> Correto. Um dashboard é uma interface visual que apresenta métricas e indicadores de desempenho de forma clara e
> interativa, ideal para as demandas mencionadas no enunciado.
> Gabarito: Letra B
> A letra C está incorreta.
> Errado. O barramento de dados é uma arquitetura que permite a integração de diferentes fontes de dados, mas não é
> específico para a criação de painéis de métricas e indicadores.
> A letra D está incorreta.
> Errado. Controle de concorrência refere-se à gestão de acessos simultâneos a um banco de dados, não se
> relacionando com a criação de painéis de indicadores.
> A letra E está incorreta.
> Errado. Um repositório de metadados armazena informações sobre dados, mas não é uma ferramenta para visualização
> de métricas e indicadores, como um dashboard.

### Q35 · #4001850119 · FGV Analista de Processamento (DATAPREV) 2024 · sem resposta

*Empresa de Tecnologia e Informações da Previdência Social* · p. 149

É considerada uma prática fundamental para assegurar o sucesso de um projeto de Business Intelligence (BI) em uma
organização

- **A)** estabelecer metas e indicadores-chave de performance (KPIs) específicos para o projeto de BI. ✅
- **B)** adotar a ferramenta de BI mais popular no mercado, independentemente das necessidades e recursos da organização.
- **C)** coletar o máximo de dados possível de todas as fontes disponíveis, sem se preocupar com a qualidade ou relevância.
- **D)** implementar o sistema de BI sem um plano detalhado, contando com a flexibilidade para ajustes durante o processo. 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
- **E)** priorizar a aparência visual dos painéis (dashboards) em relação à sua capacidade de fornecer informações úteis e acionáveis.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está correta.
> Correto. Estabelecer metas e KPIs específicos é essencial para medir o sucesso e a eficácia do projeto de BI, garantindo
> que as decisões sejam baseadas em dados relevantes e alinhados aos objetivos organizacionais;
> Gabarito: Letra A
> A letra B está incorreta.
> Errado. A escolha da ferramenta de BI deve ser baseada nas necessidades e recursos da organização, não apenas na
> popularidade, para garantir que atenda às demandas específicas do negócio;
> A letra C está incorreta.
> Errado. Coletar dados sem considerar a qualidade e relevância pode resultar em informações enganosas,
> comprometendo a análise e a tomada de decisões;
> A letra D está incorreta.
> Errado. Implementar um sistema de BI sem um plano detalhado pode levar a falhas e retrabalho, pois a falta de
> planejamento pode resultar em desvio dos objetivos;
> A letra E está incorreta.
> Errado. A aparência visual é importante, mas deve ser secundária à capacidade de fornecer informações úteis e
> acionáveis, que são fundamentais para a tomada de decisões eficazes.

### Q36 · #4001849506 · FGV Analista de Tecnologia da Informação - Desenvolvimento de Software (DATAPREV) 2024 · sem resposta

*Empresa de Tecnologia e Informações da Previdência Social* · p. 150

Na hora de colocar um projeto de BI em prática, mapear as fontes de dados é primordial. É como preparar o terreno antes de
construir: se a base não for sólida, a casa não fica em pé. É necessário garantir que as informações que vamos usar sejam
úteis, relevantes e de alta qualidade. Nessa fase, seguir as boas práticas é fundamental para que os dados se encaixem nas
necessidades do negócio e nos objetivos do projeto. Mas cuidado! Algumas abordagens podem acabar prejudicando tudo se
não forem bem executadas.
Assinale a opção que descreve uma prática não recomendada no mapeamento de fontes de dados para um projeto de BI.

- **A)** Conduzir entrevistas abrangentes com usuários e stakeholders, utilizando técnicas de elicitação para extrair requisitos detalhados e garantir que todas as necessidades sejam consideradas. 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
- **B)** Analisar documentos e sistemas existentes para identificar potenciais fontes de dados, assegurando que todo o repositório de informações relevantes seja considerado.
- **C)** Coletar dados de todas as fontes disponíveis, sem discriminação, incluindo aqueles que apresentam inconsistências, incertezas ou baixa relevância, a fim de maximizar a quantidade de dados no sistema. ✅
- **D)** Avaliar a qualidade dos dados e sua adequação aos objetivos do projeto, garantindo que apenas informações precisas e confiáveis sejam utilizadas para gerar insights de valor.
- **E)** Manter uma documentação detalhada das fontes de dados, incluindo suas características, formatos e relacionamentos, para garantir uma governança de dados eficaz e facilitar auditorias futuras.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado. Conduzir entrevistas abrangentes é uma prática recomendada, pois ajuda a entender as necessidades dos
> usuários e stakeholders, garantindo que todos os requisitos sejam considerados para o projeto de BI.
> A letra B está incorreta.
> Errado. Analisar documentos e sistemas existentes é essencial para identificar fontes de dados relevantes, assegurando
> que todas as informações necessárias sejam levadas em conta no projeto de BI.
> A letra C está correta.
> Correto. Coletar dados de todas as fontes, sem discriminação, pode levar à inclusão de informações inconsistentes ou
> irrelevantes, prejudicando a qualidade dos dados e os resultados do projeto de BI.
> Gabarito: Letra C
> A letra D está incorreta.
> Errado. Avaliar a qualidade dos dados é uma prática crucial, pois garante que apenas informações precisas e confiáveis
> sejam utilizadas, contribuindo para a geração de insights valiosos no projeto de BI.
> A letra E está incorreta.
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
>
> Errado. Manter documentação detalhada das fontes de dados é fundamental para a governança de dados, facilitando
> auditorias e garantindo que as características e relacionamentos sejam compreendidos e geridos adequadamente.

### Q37 · #4001892974 · FGV Auditor Fiscal Tributário da Receita Municipal - Tecnologia da Informação (SMF Cuiabá/MT) 2024 · sem resposta

*Secretaria Municipal de Fazenda de Cuiabá (MT)* · p. 152

A Inteligência de Negócios (BI – Business Intelligence) é um termo  abrangente que consiste em um conjunto de
técnicas, metodologias, processos, ferramentas e arquiteturas com finalidade de aprimorar a gestão estratégica de negócios.
Com relação aos sistemas de Inteligência de Negócios (BI) e suas finalidades, assinale V para a afirmativa verdadeira e F para
a falsa.
(    ) Dashboards são interfaces para manipulação de dados que  possibilitam exibições visuais detalhadas, utilizadas
com frequência por gestores de empresas por sua capacidade de agrupamento de informações em uma mesma tela.
(   ) Armazéns de dados (Data Warehouses) não podem ser hospedados, ou seja, desenvolvidos e mantidos por uma empresa
terceira, devido a preocupações com a segurança e com o sigilo dos dados, que toda empresa deve possuir.
(    ) Um dos objetivos do BI em uma empresa é proporcionar a  transformação de dados em informações, que
podem contribuir para a tomada de decisões estratégicas pelos líderes e gestores de uma instituição.
As afirmativas são, respectivamente:

- **A)** V - V - F.
- **B)** F - V - F.
- **C)** F - F - V.
- **D)** V - F - V. ✅
- **E)** V - V - V.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (V) Dashboards realmente são interfaces visuais que permitem a visualização e manipulação de dados, facilitando a
> análise por gestores ao reunir informações em uma única tela.
> (F) Armazéns de dados podem ser hospedados por empresas terceiras, e muitas vezes são, pois isso pode oferecer
> vantagens em termos de custo e infraestrutura, desde que medidas de segurança sejam implementadas.
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
>
> (V) Correto. Um dos principais objetivos do BI é transformar dados em informações úteis, auxiliando na tomada de
> decisões estratégicas, o que é fundamental para a gestão eficaz de uma empresa.
> Gabarito: Letra D

### Q38 · #4001728407 · FGV Auditor de Controle Externo - Área Informática - Especialidade Analista de Sistemas (TCE PA) 2024 · sem resposta

*Tribunal de Contas do Estado do Pará* · p. 153

Para auditores de controle externo na especialidade de analista de sistemas, o conhecimento de Business Intelligence e Data
Warehouses é essencial. Essas tecnologias suportam várias funcionalidades, desde a análise de dados até a segurança da
informação, incluindo o planejamento, orientação, supervisão e desenvolvimento de sistemas de computação aplicáveis às
atividades do Tribunal.
Nesse contexto, analise as seguintes afirmações sobre o emprego da Engenharia de Dados no contexto de Business
Intelligence e Data Warehouses.
I. O uso de Business Intelligence permite a coleta e análise de grandes volumes de dados de diversas fontes, sendo essencial
para auditores identificarem tendências, padrões e anomalias que possam indicar fraudes ou ineficiências.
II. As atividades dos sistemas de computação aplicados aos tribunais podem se beneficiar do uso de Data Warehouses. Além
de realizar operações de consulta e exclusão, essas tecnologias permitem a modificação de dados, possibilitando a correção
de possíveis inconsistências em informações previamente inseridas no sistema.
III. Em relação à orientação e coordenação das atividades, as ferramentas de Business Intelligence permitem a criação de
dashboards e relatórios que facilitam a comunicação de resultados e insights, enquanto os Data Warehouses centralizam os
dados, garantindo que todos os membros da equipe tenham acesso às mesmas informações atualizadas.
Está correto o que se afirma em

- **A)** I, apenas.
- **B)** I e II, apenas.
- **C)** I e III, apenas. ✅
- **D)** II e III, apenas.
- **E)** I, II e III.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (I) Correto. O uso de Business Intelligence realmente permite a coleta e análise de grandes volumes de dados,
> ajudando auditores a identificar fraudes e ineficiências através de tendências e padrões.
> (II) Errado. Data Warehouses não permitem a modificação de dados diretamente; eles são projetados para armazenar
> dados de forma estática, e a correção de inconsistências deve ser feita na fonte de dados original.
> (III) Correto. As ferramentas de Business Intelligence facilitam a criação de dashboards e relatórios, enquanto os Data
> Warehouses centralizam dados, garantindo acesso a informações atualizadas para a equipe.
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
>
> Gabarito: Letra C

### Q39 · #4001507631 · FGV Analista em Gestão Municipal - Tecnologia da Informação (Pref São José dos Campos/SP) 2024 · sem resposta

*Prefeitura de São José dos Campos (SP)* · p. 154

Com relação ao Data Warehousing e ao Business Intelligence, avalie as afirmativas a seguir e assinale V para a afirmativa
verdadeira e F para a falsa.
(  ) Eles têm como meta construir e manter o ambiente técnico e os processos técnicos e de negócios necessários para
fornecer dados integrados em apoio às funções operacionais, requisitos de conformidade e atividades de inteligência de
negócios.
(  ) Ambos visam apoiar e permitir análises de negócios e tomadas de decisões mais eficazes por parte dos trabalhadores do
conhecimento.
(  ) O Data Warehousing concentra-se em permitir um contexto de negócios histórico e integrado em dados operacionais,
aplicando regras de negócios e mantendo relacionamentos de dados de negócios apropriados. O armazenamento de dados
também inclui processos que interagem com repositórios de metadados.
As afirmativas são, respectivamente,

- **A)** F – F – F.
- **B)** F – F – V.
- **C)** F – V – V.
- **D)** V – F – V.
- **E)** V – V – V. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (V) A afirmativa descreve com precisão o objetivo do Data Warehousing e do Business Intelligence, que é fornecer
> dados integrados para apoiar operações e decisões de negócios.
> (V) Ambas as abordagens visam facilitar análises e decisões mais informadas, permitindo que os trabalhadores do
> conhecimento utilizem dados de forma eficaz.
> (V) O Data Warehousing realmente se concentra em fornecer um contexto histórico e integrado, além de envolver
> processos que lidam com metadados, o que é essencial para a análise de dados.
> Gabarito: Letra E

### Q40 · #4001851050 · FGV Analista de Tecnologia da Informação - Análise de Negócios - Análise de Negócio de TI (DATAPREV) 2024 · sem resposta

*Empresa de Tecnologia e Informações da Previdência Social* · p. 154

17. Transformação de dados ETL, Business Intelligence e Data Warehouse

Você foi contratado como analista de dados em uma empresa que está implementando um sistema de Business Intelligence
(BI). Durante uma reunião com a equipe de TI, discute-se sobre a importância dos metadados no projeto.
Nesse contexto, em um sistema de BI, o principal objetivo dos metadados é

- **A)** armazenar os dados brutos coletados de diversas fontes, como bancos de dados e planilhas.
- **B)** descrever e fornecer informações sobre os dados, facilitando sua compreensão, localização e uso pelos usuários do sistema de BI. ✅
- **C)** executar consultas complexas e gerar relatórios personalizados para os usuários do sistema de BI.
- **D)** substituir a necessidade de um data warehouse, centralizando o armazenamento e gerenciamento de todos os dados da empresa.
- **E)** garantir a segurança dos dados, controlando o acesso e protegendo contra acessos não autorizados.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado. Armazenar dados brutos é uma função de bancos de dados, não dos metadados, que têm um papel descritivo
> e informativo sobre os dados.
> A letra B está correta.
> Correto. Metadados descrevem e fornecem informações sobre os dados, facilitando a compreensão, localização e uso,
> o que é essencial em um sistema de BI.
> Gabarito: Letra B
> A letra C está incorreta.
> Errado. A execução de consultas e geração de relatórios são funções do sistema de BI, não dos metadados, que apenas
> descrevem os dados.
> A letra D está incorreta.
> Errado. Metadados não substituem um data warehouse; eles complementam, pois o data warehouse é onde os dados
> são armazenados e organizados.
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
>
> A letra E está incorreta.
> Errado. Embora a segurança dos dados seja importante, os metadados não garantem segurança; essa função é
> geralmente desempenhada por sistemas de controle de acesso e segurança da informação.

### Q41 · #4001851024 · FGV Analista de Tecnologia da Informação - Análise de Negócios - Análise de Negócio de TI (DATAPREV) 2024 · sem resposta

*Empresa de Tecnologia e Informações da Previdência Social* · p. 156

Uma empresa de exportações enfrenta dificuldades em acessar dados atualizados sobre suas vendas e a satisfação de seus
clientes, o que dificulta a tomada de decisões estratégicas. Para solucionar esse problema, o departamento de TI decidiu
implementar uma ferramenta de Business Intelligence (BI) que permita a criação de relatórios e dashboards interativos. Com
essa solução, os gestores poderão visualizar gráficos atualizados, filtrar informações por período ou região e identificar
rapidamente tendências e problemas.
Nesse contexto, uma das principais vantagens de utilizar dashboards que permitem a interação do usuário com os dados em
ferramentas de BI é a

- **A)** facilidade na visualização e interpretação de grandes volumes de dados em tempo real. ✅
- **B)** capacidade de realizar análises preditivas avançadas, utilizando técnicas de mineração de dados a fim de prever tendências futuras.
- **C)** possibilidade de colaboração e compartilhamento de informações entre diferentes equipes.
- **D)** automatização da criação de relatórios, eliminando a necessidade de intervenção manual.
- **E)** redução do tempo gasto na coleta e preparação dos dados para análise.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está correta.
> Correto. A interação do usuário com dashboards em ferramentas de BI facilita a visualização e interpretação de
> grandes volumes de dados em tempo real, permitindo decisões mais ágeis e informadas.
> Gabarito: Letra A
> A letra B está incorreta.
> Errado. Embora a análise preditiva seja uma funcionalidade importante, a interação em dashboards não se limita a
> prever tendências, mas sim a explorar dados em tempo real.
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
>
> A letra C está incorreta.
> Errado. A colaboração é uma vantagem das ferramentas de BI, mas a interação em dashboards foca mais na
> visualização e análise de dados do que no compartilhamento entre equipes.
> A letra D está incorreta.
> Errado. A automatização de relatórios é uma característica útil, mas não é o principal benefício da interatividade em
> dashboards, que se concentra na exploração de dados.
> A letra E está incorreta.
> Errado. A redução do tempo na coleta de dados é uma vantagem das ferramentas de BI, mas a interatividade em
> dashboards é mais sobre a visualização e análise dinâmica dos dados.

### Q43 · #4001335492 · FGV Analista Tributário da Receita Federal do Brasil (RFB) 2023 · sem resposta

*Receita Federal do Brasil* · p. 158

A análise de dados prescritiva é uma técnica de análise de dados que

- **A)** se concentra na descrição de dados passados e presentes, com o objetivo de encontrar tendências e padrões que possam ser usados para prever eventos futuros.
- **B)** usa modelos matemáticos e estatísticos para identificar a melhor solução possível para um determinado problema. ✅
- **C)** se concentra em identificar as causas subjacentes de um problema e em encontrar maneiras de corrigi-las.
- **D)** usa algoritmos de aprendizado de máquina para identificar padrões e tendências em grandes conjuntos de dados.
- **E)** usa modelos de aprendizado profundo para identificar padrões em dados não estruturados.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> Vamos à avaliação da solução em cada alternativa.
> A letra A está incorreta.
> Errado, a descrição de dados passados e presentes é o objetivo da análise descritiva, e o uso de tendências e padrões
> para prever eventos futuros é o objetivo da análise preditiva.
> A letra B está correta.
> Correto, a análise prescritiva pode utilizar modelos matemáticos e estatísticos para identificar a melhor solução possível
> para um determinado problema.
>
> Gabarito: Letra B
> A letra C está incorreta.
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
>
> Errado, quem usa modelos matemáticos e estatísticos para identificar a melhor solução possível para um determinado
> problema é a análise diagnóstica.
> A letra D está incorreta.
> Errado, o uso de algoritmos de aprendizado de máquina para identificar padrões e tendências em grandes conjuntos
> de dados é o objetivo da análise preditiva
> A letra E está incorreta.
> Errado, o uso de modelos de aprendizado profundo para identificar padrões em dados não estruturados é uma técnica
> específica de análise preditiva.

### Q54 · #4001270899 · FGV Analista Judiciário - Área Administrativa - Estatístico (Poder Judiciário da União) 2022 · sem resposta

*Tribunal Regional do Trabalho da Paraíba (13ª Região)* · p. 169

Relacione os conceitos a seguir com suas respectivas referências
17. Transformação de dados ETL, Business Intelligence e Data Warehouse

1. Business Intelligence
2. Data Warehouse
3. OLAP
A. Combina análise empresarial, mineração de dados,  visualização de dados, ferramentas/infraestrutura de dados e  práticas
recomendadas para ajudar as organizações a tomar  decisões impulsionadas por dados. As soluções modernas  priorizam a
análise de autoatendimento flexível, dados  governados em plataformas confiáveis, a autonomia dos  usuários comerciais e o
acesso rápido à informação.
B. É um repositório central de informações que podem ser  analisadas para propiciar a tomada de decisões mais  adequadas.
Os dados fluem de sistemas transacionais, bancos  de dados relacionais e de outras fontes para tal repositório  normalmente
com uma cadência regular.
C. É um conceito de interface com o usuário que proporciona a  capacidade de ter ideias sobre os dados, permitindo
analisálos profundamente em diversos ângulos. Suas funções básicas  são fornecer visualização multidimensional dos
dados,  exploração, rotação e diferentes modos de visualização; é,  portanto, uma interface com o usuário e não uma forma
de armazenamento de dados, porém usa o armazenamento para poder apresentar as informações.
A relação correta é

- **A)** 1 – B; 2 – A; 3 – C.
- **B)** 1 – C; 2 – B; 3 – A.
- **C)** 1 – A; 2 – C; 3 – B.
- **D)** 1 – B; 2 – C; 3 – A.
- **E)** 1 – A; 2 – B; 3 – C. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (1-A)
> Business
> Intelligence:
> combina
> análise
> empresarial,
> mineração
> de
> dados,
> visualização
> de
> dados,
> ferramentas/infraestrutura de dados e práticas recomendadas para ajudar as organizações a tomar decisões
> impulsionadas por dados. As soluções modernas priorizam a análise de autoatendimento flexível, dados governados
> em plataformas confiáveis, a autonomia dos usuários comerciais e o acesso rápido à informação.
> (2-B) Data Warehouse: é um repositório central de informações que podem ser analisadas para propiciar a tomada de
> decisões mais adequadas. Os dados fluem de sistemas transacionais, bancos de dados relacionais e de outras fontes
> para tal repositório normalmente com uma cadência regular.
> (3-C) OLAP: é um conceito de interface com o usuário que proporciona a capacidade de ter ideias sobre os dados,
> permitindo analisa-los profundamente em diversos ângulos. Suas funções básicas são fornecer visualização
> multidimensional dos dados, exploração, rotação e diferentes modos de visualização; é, portanto, uma interface com o
> usuário e não uma forma de armazenamento de dados, porém usa o armazenamento para poder apresentar as
> informações.
> Gabarito: Letra E

## ETL × ELT e staging area (17)

### Q2 · #4002559023 · FGV Professor de Ensino Fundamental e Ensino Médio - Tecnologia da Informação (SEDUC SP) 2025 · sem resposta

*Secretaria de Estado de Educação de São Paulo* · p. 29

O BI (Business Intelligence) ou Inteligência de Negócios possui, como um de seus pilares, o processo de ETL (Extraction,
Transformation and Load). O fluxo ETL é o ferramental primordial para

- **A)** criar dashboards interativos diretamente no front-end por meio das interações dos usuários.
- **B)** armazenar logs de aplicação, segurança, acesso, erros e auditoria em arquivos texto crus.
- **C)** mover, padronizar e integrar dados de múltiplas fontes antes de carregá-los em um repositório analítico. ✅
- **D)** aplicar técnicas de machine learning em tempo real sobre streams de eventos off-line locais.
- **E)** comprimir e descomprimir arquivos de backup para economizar e otimizar espaço de alocação em diferentes unidades de disco.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado. A criação de dashboards interativos é função de ferramentas de visualização e front-end de BI, não do
> processo ETL;
> A letra B está incorreta.
>   Errado. Armazenar logs em arquivos texto é uma atividade de monitoramento ou logging, sem relação com o fluxo
> ETL;
> A letra C está correta.
> Correto. O processo ETL (Extract, Transform, Load) é essencial no BI para extrair dados de múltiplas fontes,
> transformá-los conforme regras de negócio e carregá-los em um repositório analítico, como um Data Warehouse ou
> Data Mart;
> A letra D está incorreta.
> Errado. Aplicações de machine learning sobre streams de dados em tempo real estão mais relacionadas a arquiteturas
> de processamento em tempo real (ex: stream processing), não ao ETL tradicional;
> A letra E está incorreta.
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
>
> Errado. Compressão e descompressão de arquivos de backup são tarefas de administração de sistemas ou banco de
> dados, não relacionadas ao processo ETL
> Ah, e tem um ponto técnico importante aqui: muitas vezes os dados passam antes por uma área
> intermediária chamada Staging Area ou ODS (Operational Data Store). Essa é uma espécie de
> zona de preparo — um espaço temporário onde os dados ficam “em espera” até que o
> processo de ETL seja concluído. Depois de passar pelo ETL, os dados chegam ao Data
> Warehouse, o grande repositório central onde tudo fica armazenado de forma integrada, segura
> e pronta para análise. Aqui, temos dois componentes importantes:
> Metadados: informações sobre os dados armazenados no DW, como estruturas e atributos
> de tabelas, especificações do modelo de dados, rotinas de acesso, log de extrações, entre
> outros;
> Replicação: mecanismos para copiar e sincronizar dados entre diferentes sistemas e o Data
> Warehouse. Isso garante a continuidade de negócio e reduz latência para filiais/regiões.
> Além disso, os DWs podem ser subdivididos em Data Marts, que são como “fatias” do DW
> focadas em áreas específicas da empresa — como marketing, finanças ou recursos humanos.
> Isso torna o acesso mais prático e direcionado para cada departamento. Os usuários finais e as
> aplicações não acessam o DW diretamente. Existe uma camada intermediária — composta por
> middlewares, conectores e APIs — que faz essa ponte, garantindo que o acesso seja eficiente,
> seguro e escalável.
> Por fim, temos a etapa de visualização, que é onde tudo ganha vida. É aqui que os dados, já
> […]

### Q3 · #4001574628 · FGV Analista Judiciário - Área Apoio Especializado - Especialidade: Tecnologia da Informação - Banco de Dados - 2024 · sem resposta

*Tribunal de Justiça do Estado do Amapá* · p. 32

O componente arquitetural de um ambiente de Data Warehouse usado para armazenar temporariamente os dados durante a
sua transformação é o(a):

- **A)** log;
- **B)** data mining;
- **C)** stage area; ✅
- **D)** repositório de metadados;
- **E)** cubo de dados.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> Vamos à avaliação da solução em cada alternativa:
> A letra A está incorreta.
> Errado. O log é utilizado para registrar eventos ou transações, não para armazenar dados temporariamente durante
> transformações;
> A letra B está incorreta.
> Errado. Data mining é o processo de análise dos dados para descobrir padrões, não é utilizado para armazenamento
> temporário;
> A letra C está correta.
> Correto. A stage area (ou área de preparação) é o local onde os dados são armazenados temporariamente durante o
> processo de ETL, antes de serem carregados no Data Warehouse;
> A letra D está incorreta.
> Errado. O repositório de metadados armazena informações sobre os dados (descrições, estrutura, origem), e não os
> dados em si;
> A letra E está incorreta.
> SISTEMAS
> OPERACIONAIS
> Integração de dados do DW com sistemas transacionais para otimizar
> funções e processos internos da empresa, como ERP e CRM.
> RELATÓRIOS
> GERENCIAIS
> Documentos que compilam dados e análises para informar gestores sobre
> o desempenho e estado de diferentes aspectos do negócio, auxiliando na
> tomada de decisão.
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
>
> Errado. Cubo de dados é utilizado em OLAP para análises multidimensionais, não como área de armazenamento
> temporário
> 17.7 BI e DW - Armazenamento de Dados - Conceitos
> Básicos
> INCIDÊNCIA EM PROVA: BAIXÍSSIMA
> Ao longo do tempo, a forma como as empresas armazenam e analisam seus dados passou por
> transformações profundas — e, vamos ser honestos, bem interessantes. Essa evolução não
> aconteceu do nada: ela foi moldada pelo avanço da tecnologia, pelo crescimento absurdo do
> volume de dados e, claro, pela necessidade de fazer análises cada vez mais sofisticadas e
> rápidas.
> Lá no começo, era tudo bem mais simples. As informações ficavam guardadas em arquivos
> planos, como aqueles famosos CSVs, ou então em XMLs, arquivos de texto e até formatos
> proprietários de sistemas legados. Eram baratos, fáceis de mexer, mas... extremamente frágeis.
> Bastava
> um
> erro
> de
> digitação
> para
> comprometer
> tudo.
> Consistência?
> Integridade?
> Escalabilidade? Esquece!
> Armazenamento de Dados
> Conceitos Básicos
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
>
> Com o tempo — e com o aumento das transações — surgiu a necessidade de algo mais
> robusto. Foi aí que entraram os Sistemas Gerenciadores de Banco de Dados (SGBD). Eles
> trouxeram recursos como controle de concorrência, integridade referencial, normalização dos
> […]

### Q7 · #4002131366 · FGV Assinale a opção que melhor descreve o principal objetivo da transformação de dados. 2025 · sem resposta

*Auditor Fiscal (SEFAZ PR)* · p. 116



- **A)** Armazenar dados em seu formato bruto original para preservar a integridade.
- **B)** Converter dados de um formato ou estrutura para outro, a fim de adequá-los para análise ou uso em diferentes sistemas. ✅
- **C)** Coletar dados de diversas fontes sem realizar nenhuma modificação.
- **D)** Excluir dados redundantes somente para reduzir o tamanho do banco de dados.
- **E)** Avaliar e monitorar a qualidade, o desempenho e outras características dos dados.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado. Armazenar dados em seu formato bruto é uma característica de data lakes, não o objetivo da transformação de
> dados, que envolve modificar os dados;
> A letra B está correta.
> Correto. O principal objetivo da transformação de dados é converter dados de um formato ou estrutura para outro,
> tornando-os consistentes, padronizados e adequados para análises ou integração com outros sistemas;
> Gabarito: Letra B
> A letra C está incorreta.
> Errado. Coletar dados sem modificá-los ocorre na extração, não na fase de transformação, que pressupõe alteração
> dos dados;
> A letra D está incorreta.
> Errado. Excluir dados redundantes pode ser uma parte da transformação, mas redução de tamanho não é o foco
> principal. O objetivo é preparar os dados para uso analítico;
> A letra E está incorreta.
> Errado. Avaliar e monitorar a qualidade dos dados é uma atividade relacionada à governança e qualidade de dados,
> não à transformação propriamente dita.

### Q11 · #4002154223 · FGV Técnico da Defensoria Pública - Técnico em Informática - Classe A (DPE RO) 2025 · sem resposta

*Defensoria Pública do Estado de Rondônia* · p. 122

Um dos processos importantes dentro de um DataWarehousing é o processo de ETL.
Assinale a afirmativa correta a respeito desse processo.

- **A)** A extração é o primeiro passo no processo de inserção de dados no ambiente do data warehouse. Extrair significa transformar os dados para posterior manipulação.
- **B)** O sistema ETL agrega valor aos dados com tarefas de limpeza e conformidade, alterando e aprimorando os dados. ✅
- **C)** Porque a missão principal da Extração no processo de ETL é transferir as tabelas de dimensão e fato na etapa de entrega.
- **D)** A transformação do processo de ETL cria um perfil de dados (data profiling) para descrever seu conteúdo, consistência e estrutura.
- **E)** Um de nossos objetivos da carga dos dados no processo de ETL é oferecer uma arquitetura abrangente para medição e, em última análise, controle da qualidade dos dados no data warehouse.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado. A extração é o primeiro passo no processo de ETL, mas extrair significa coletar dados, não os transformar. A
> transformação ocorre em uma etapa posterior, após a extração.
> A letra B está correta.
> Correto. O sistema ETL realmente agrega valor aos dados por meio de tarefas de limpeza e conformidade, que alteram
> e aprimoram os dados para análise no data warehouse.
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
>
> Gabarito: Letra B
> A letra C está incorreta.
> Errado. A missão principal da extração é coletar dados de diversas fontes, não transferir tabelas de dimensão e fato,
> que é uma parte do processo de carga.
> A letra D está incorreta.
> Errado. A transformação no ETL envolve a modificação dos dados, mas o perfil de dados é uma etapa de análise que
> pode ocorrer antes ou após a transformação, não é o foco principal.
> A letra E está incorreta.
> Errado. O objetivo da carga de dados no ETL é inserir dados no data warehouse, mas não se limita a oferecer uma
> arquitetura para controle da qualidade, que é uma preocupação mais ampla.

### Q13 · #4002272807 · FGV Auditor de Controle Externo - Tecnologia da Informação (TCE PE) 2025 · sem resposta

*Tribunal de Contas do Estado de Pernambuco* · p. 125

Em ambientes de Business Intelligence (BI) e Data Warehousing, os processos de Extract, Transform, Load (ETL) são
fundamentais para integrar dados provenientes de diferentes fontes, garantindo qualidade, consistência e disponibilidade para
análises estratégicas.
Em relação ao processo de ETL, assinale a afirmativa correta.

- **A)** A etapa de carga (Load) ocorre antes das etapas de extração e transformação, pois é necessário armazenar os dados para então processá-los.
- **B)** A transformação no ETL é responsável apenas por converter os dados para o formato JSON, sendo irrelevante para a consistência e qualidade dos dados. 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
- **C)** A extração no ETL envolve a remoção de dados redundantes ou inconsistentes do sistema de destino.
- **D)** O processo ETL é utilizado para integrar dados de múltiplas fontes, aplicar regras de negócio e carregá-los em um repositório central como um data warehouse. ✅
- **E)** O principal objetivo do ETL é realizar o backup de dados operacionais para arquivamento em fitas magnéticas, sem aplicação analítica.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado. A etapa de carga (Load) ocorre após a extração e transformação, pois os dados precisam ser processados antes
> de serem armazenados.
> A letra B está incorreta.
> Errado. A transformação no ETL abrange diversas operações, não se limitando à conversão para JSON, sendo crucial
> para a qualidade e consistência dos dados.
> A letra C está incorreta.
> Errado. A extração no ETL refere-se à obtenção de dados de fontes, não à remoção de dados redundantes, que ocorre
> em etapas posteriores.
> A letra D está correta.
> Correto. O processo ETL é essencial para integrar dados de várias fontes, aplicar regras de negócio e carregá-los em
> um repositório central, como um data warehouse.
> A letra E está incorreta.
> Errado. O ETL não se limita a backup de dados operacionais, mas visa preparar dados para análise, sendo fundamental
> para a tomada de decisões.

### Q25 · #4001507629 · FGV Analista em Gestão Municipal - Tecnologia da Informação (Pref São José dos Campos/SP) 2024 · sem resposta

*Prefeitura de São José dos Campos (SP)* · p. 138

Com relação ao ETL, ELT e suas tecnologias, avalie as afirmativas a seguir e assinale V para a verdadeira e F para a falsa.
(  ) ELT utiliza fluxos de trabalho de análise de dados e de aprendizado de máquina. O ELT é frequentemente usado por uma
organização para: Extrair dados de sistemas legados, limpar os dados para melhorar sua qualidade e carregar dados em um
banco de dados de destino. O ELT transforma dados no trânsito.
(  ) ETL copia ou exporta os dados dos locais de origem, mas, em vez de carregá-los em uma área de preparação para
transformação, ele carrega os dados em estado brutos diretamente no armazenamento de dados no destino para serem
transformados conforme necessário. O ETL não transforma nenhum dado no trânsito.
17. Transformação de dados ETL, Business Intelligence e Data Warehouse

(  ) A ordem das etapas não é a única diferença entre ETL e ELT. No ELT, o armazenamento de dados de destino pode ser um
armazém de dados, mas, mais frequentemente, é um data lake, que é um armazenamento central grande projetado para
manter tanto dados estruturados quanto não estruturados em grande escala.
As afirmativas são, respectivamente,

- **A)** F – V – F.
- **B)** F – F – V. ✅
- **C)** F – V – V.
- **D)** V – F – V.
- **E)** V – V – F.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (F) O ELT (Extract, Load, Transform) extrai e carrega os dados brutos primeiro, para depois transformá-los no destino,
> geralmente em data lakes ou data warehouses modernos. A transformação não ocorre no trânsito. Além disso, o foco
> principal não são workflows de machine learning, como a questão sugere inicialmente.
> (F) Isso descreve o comportamento do ELT, não do ETL. No ETL, os dados são transformados antes de serem
> carregados no destino (geralmente um data warehouse). A transformação ocorre antes do carregamento, não depois,
> nem são carregados "brutos".
> (V) No ELT, o destino normalmente é um data lake moderno, capaz de armazenar grandes volumes de dados
> estruturados e não estruturados. Além disso, a diferença entre ETL e ELT não é apenas a ordem das etapas, mas
> também o ambiente de destino e a abordagem de transformação.
> Gabarito: Letra B

### Q26 · #4001626823 · FGV Técnico de Nível Superior - Analista de Sistemas Computacionais - Analista de Suporte de TI (TJ MS) 2024 · sem resposta

*Tribunal de Justiça do Estado de Mato Grosso do Sul* · p. 139

Sistemas de apoio à decisão coletam dados de diversas fontes e  precisam realizar diversas operações de limpeza,
transformação e integração para carregá-los em um banco de dados analítico pronto para consultas.
Para
realizar
as
transformações
necessárias
nos
dados
oriundos
de
diversas
fontes,
os
dados
devem
ser
armazenados temporariamente em um(a):

- **A)** dashboard;
- **B)** cubo de dados; 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
- **C)** staging area; ✅
- **D)** barramento;
- **E)** repositório de metadados.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado. Um dashboard é uma interface visual que apresenta dados de forma resumida, mas não é um local de
> armazenamento temporário para transformação de dados.
> A letra B está incorreta.
> Errado. Um cubo de dados é uma estrutura multidimensional para análise de dados, mas não serve como área
> temporária para transformação e limpeza de dados.
> A letra C está correta.
> Correto. A staging area é um espaço temporário onde os dados são armazenados antes de serem transformados e
> carregados em um banco de dados analítico, permitindo a limpeza e integração necessárias.
> Gabarito: Letra C
>
> A letra D está incorreta.
> Errado. Um barramento é uma arquitetura que permite a comunicação entre sistemas, mas não é um local de
> armazenamento temporário para dados.
> A letra E está incorreta.
> Errado. Um repositório de metadados armazena informações sobre os dados, mas não é utilizado para armazenar
> dados temporariamente durante o processo de transformação.

### Q27 · #4001662294 · FGV Analista de Controle Externo - Especialidade: Tecnologia da Informação (TCE GO) 2024 · sem resposta

*Tribunal de Contas do Estado de Goiás* · p. 140

17. Transformação de dados ETL, Business Intelligence e Data Warehouse

A integração de dados desempenha um papel crucial na gestão da informação em organizações. No contexto dos processos
de ETL (Extract, Transform, Load), cada etapa desempenha funções específicas.
Assinale a opção que descreve corretamente o processo de Transformação (T) no ETL.

- **A)** Etapa em que os dados são carregados em um data warehouse para armazenamento.
- **B)** Fase em que os dados são extraídos de diferentes fontes de dados.
- **C)** Momento em que os dados são preparados para serem apresentados aos usuários finais.
- **D)** Parte do processo em que os dados são indexados espacialmente para otimizar consultas futuras.
- **E)** Passo no qual os dados são limpos, filtrados, agregados ou modificados de acordo com os requisitos de negócios. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado. Essa etapa refere-se ao carregamento dos dados, que é a última fase do processo ETL, não à transformação.
> A letra B está incorreta.
> Errado. Esta descrição corresponde à fase de extração, que é a primeira etapa do ETL, onde os dados são coletados de
> diversas fontes.
> A letra C está incorreta.
> Errado. Embora a preparação dos dados seja importante, essa descrição é muito ampla e não se refere especificamente
> à transformação, que envolve modificações nos dados.
> A letra D está incorreta.
> Errado. A indexação espacial é uma técnica de otimização de consultas, mas não faz parte do processo de
> transformação no ETL.
> A letra E está correta.
> Correto. A transformação envolve a limpeza, filtragem, agregação e modificação dos dados para atender aos requisitos
> de negócios, sendo essencial para a qualidade da informação.
> Gabarito: Letra E

### Q28 · #4001747986 · FGV Analista de Gestão Corporativa - Tecnologia da Informação - Infraestrutura e Segurança (EPE) 2024 · sem resposta

*Empresa de Pesquisa Energética* · p. 141

17. Transformação de dados ETL, Business Intelligence e Data Warehouse

Diversos processos são usados para manter a sincronização entre um armazém de dados e outras fontes de dados, como
bancos de dados OLTP, por exemplo. Eles, normalmente, envolvem a cópia total de um banco de dados, a transformação dos
dados e a carga em um armazém de dados.
Esses processos são classificados como processos em lote

- **A)** ELT.
- **B)** ETL reverso.
- **C)** OLAP.
- **D)** ETL. ✅
- **E)** Big Data.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado. ELT (Extract, Load, Transform) é um processo onde os dados são carregados antes de serem transformados, o
> que não se encaixa na descrição de processos em lote mencionada.
> A letra B está incorreta.
> Errado. ETL reverso refere-se ao processo de extrair dados de um armazém de dados para um sistema operacional, não
> se relacionando com a sincronização descrita.
> A letra C está incorreta.
> Errado. OLAP (Online Analytical Processing) é uma tecnologia para análise de dados, mas não é um processo de
> sincronização entre armazéns de dados e fontes de dados.
> A letra D está correta.
> Correto. ETL (Extract, Transform, Load) é o processo que envolve a extração de dados, transformação e carga em um
> armazém de dados, sendo classificado como um processo em lote.
> Gabarito: Letra D
> A letra E está incorreta.
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
>
> Errado. Big Data refere-se a conjuntos de dados que são grandes ou complexos demais para processamento
> tradicional, não sendo um processo de sincronização.

### Q29 · #4001849504 · FGV Analista de Tecnologia da Informação - Desenvolvimento de Software (DATAPREV) 2024 · sem resposta

*Empresa de Tecnologia e Informações da Previdência Social* · p. 143

Em arquiteturas modernas de Data Warehousing, o processo de ETL é fundamental para preparar os dados de forma eficiente
para a tomada de decisões estratégicas.
Ele é como uma ponte entre os sistemas e o Data Warehouse. Nesse contexto, o principal objetivo do processo de ETL em
uma solução de Data Warehousing é

- **A)** criar visualizações e dashboards interativos para serem analisados em tempo real.
- **B)** realizar análises estatísticas complexas nos dados, aplicando técnicas de modelagem preditiva para descobrir insights ocultos.
- **C)** desenvolver e treinar modelos de machine learning, facilitando a previsão de tendências.
- **D)** extrair dados de diversas fontes, transformá-los em um formato padronizado e consistente e carregá-los no Data Warehouse. ✅
- **E)** gerenciar o acesso e a segurança dos dados armazenados no Data Warehouse, garantindo assim que as informações estejam protegidas contra acessos não autorizados.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado. A criação de visualizações e dashboards é uma etapa de Business Intelligence (BI), não função do processo de
> ETL;
> A letra B está incorreta.
> Errado. Análises estatísticas e modelagem preditiva são atividades de Data Science ou Analytics, não objetivo direto do
> ETL;
> A letra C está incorreta.
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
>
> Errado. Treinamento de modelos de machine learning está fora do escopo do ETL, que atua antes dessa etapa, no
> preparo e organização dos dados;
> A letra D está correta.
> Correto. O processo de ETL (Extract, Transform, Load) visa extrair dados de diferentes fontes, transformá-los para
> garantir qualidade e consistência e, por fim, carregá-los no Data Warehouse, tornando-os prontos para análise;
> Gabarito: Letra D
>
> A letra E está incorreta.
> Errado. Gerenciamento de acesso e segurança dos dados é função de governança de dados e da infraestrutura do
> Data Warehouse, não do processo de ETL.

### Q30 · #4001849513 · FGV Analista de Tecnologia da Informação - Desenvolvimento de Software (DATAPREV) 2024 · sem resposta

*Empresa de Tecnologia e Informações da Previdência Social* · p. 144

Sobre as técnicas de integração e ingestão de dados ETL (Extract, Transform, Load) e ELT (Extract, Load, Transform), assinale
a opção incorreta.

- **A)** Em ETL, os dados são transformados antes de serem carregados no sistema de destino.
- **B)** ETL é mais adequado para sistemas de data warehouse tradicionais, onde a transformação de dados ocorre antes do carregamento.
- **C)** ELT aproveita a capacidade de processamento do sistema de destino, transformando os dados após o carregamento.
- **D)** ELT é mais eficiente em cenários onde o volume de dados é pequeno e o processamento pode ser feito fora do sistema de destino. ✅
- **E)** ETL pode ser mais lento em comparação ao ELT quando o sistema de destino tem alta capacidade de processamento.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Correto. A transformação dos dados no ETL ocorre antes do carregamento, garantindo que os dados estejam prontos
> para análise no sistema de destino.
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
>
> A letra B está incorreta.
> Correto. ETL é realmente mais adequado para data warehouses tradicionais, onde a transformação é necessária antes
> do carregamento para garantir a integridade dos dados.
> A letra C está incorreta.
> Correto. No ELT, os dados são carregados primeiro e a transformação ocorre no sistema de destino, aproveitando sua
> capacidade de processamento.
> A letra D está correta.
> Errado. ELT é mais eficiente em cenários com grande volume de dados, onde o sistema de destino pode processar
> rapidamente, não sendo ideal para volumes pequenos.
> Gabarito: Letra D
>
> A letra E está incorreta.
> Correto. ETL pode ser mais lento que ELT em sistemas de destino com alta capacidade de processamento, pois a
> transformação pré-carregamento pode criar um gargalo.

### Q47 · #4001887804 · FGV Analista Legislativo - Informática Legislativa (CD) 2023 · sem resposta

*Câmara dos Deputados* · p. 162

A sigla ETL, originária do inglês, denota, no contexto da análise e exploração de dados, o processo de

- **A)** modelagem conceitual, lógica e física.
- **B)** extração, transformação e carga de dados. ✅
- **C)** padronização, agregação e limpeza de dados.
- **D)** estruturação, seleção e combinação de dados.
- **E)** exploração, tratamento e disponibilização de dados.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado. Modelagem conceitual, lógica e física refere-se ao design de banco de dados, não ao processo de ETL, que
> envolve manipulação de dados.
> A letra B está correta.
> Correto. ETL significa extração, transformação e carga de dados, sendo um processo fundamental em data
> warehousing e integração de dados.
> Gabarito: Letra B
> A letra C está incorreta.
> Errado. Embora a padronização, agregação e limpeza de dados sejam importantes, elas não definem o processo de
> ETL, que é mais amplo e específico.
> A letra D está incorreta.
> Errado. Estruturação, seleção e combinação de dados não representam o processo de ETL, que se concentra na
> extração, transformação e carga.
> A letra E está incorreta.
> Errado. Exploração, tratamento e disponibilização de dados não são os componentes do ETL, que se foca na
> manipulação e movimentação de dados entre sistemas.

### Q48 · #4001424438 · FGV Analista Judiciário - Área Administrativa - Especialidade: Análise de Sistemas - Suporte Técnico em 2023 · sem resposta

*Tribunal de Justiça do Estado de Sergipe* · p. 163

O TJSE está construindo um ambiente analítico de dados por meio do desenvolvimento de um Data Warehouse. Para isso,
solicitou ao analista de infraestrutura Juca a disponibilização de um banco de dados, acessível apenas pelos desenvolvedores,
para armazenar temporariamente os dados que estão sendo extraídos das fontes e transformados para serem carregados no
ambiente de consultas analíticas.
Para isso, Juca deverá disponibilizar um(a):

- **A)** ETL;
- **B)** OLAP;
- **C)** Stage Area; ✅
- **D)** Cubo de Dados;
- **E)** Repositório de Metadados.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado. ETL refere-se ao processo de Extração, Transformação e Carga, e não a um banco de dados para
> armazenamento temporário.
> A letra B está incorreta.
> Errado. OLAP (Processamento Analítico Online) é uma tecnologia para análise de dados, não um espaço de
> armazenamento temporário.
> A letra C está correta.
> Correto. A Stage Area é um espaço de armazenamento temporário onde os dados extraídos são mantidos antes de
> serem transformados e carregados no Data Warehouse, ideal para o cenário descrito.
> Gabarito: Letra C
> A letra D está incorreta.
> Errado. Um Cubo de Dados é uma estrutura multidimensional que permite a análise de dados, mas não serve como
> armazenamento temporário para dados extraídos.
> A letra E está incorreta.
> Errado. O Repositório de Metadados armazena informações sobre os dados, mas não é um local para armazenar dados
> temporariamente durante o processo de ETL.

### Q51 · #4001425915 · FGV Analista Judiciário - Área Apoio Especializado - Estatística (TJ SE) 2023 · sem resposta

*Tribunal de Justiça do Estado de Sergipe* · p. 166

João precisa analisar um conjunto de dados oriundo de diversas fontes. Para começar, João precisa preparar os dados
executando ações de limpeza e integração com o objetivo de carregar em um banco de dados analítico.
Para isso, João usou a ferramenta de Business Intelligence:

- **A)** ETL; ✅
- **B)** OLAP;
- **C)** OLTP;
- **D)** Mineração de Dados;
- **E)** Repositório de Metadados.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está correta.
> Correto. A ferramenta ETL (Extract, Transform, Load) é utilizada para extrair, transformar e carregar dados, sendo ideal
> para limpeza e integração antes de armazená-los em um banco de dados analítico;
> Gabarito: Letra A
> A letra B está incorreta.
> Errado. OLAP (Online Analytical Processing) é uma tecnologia para análise de dados, mas não realiza a limpeza e
> integração dos dados;
> A letra C está incorreta.
> Errado. OLTP (Online Transaction Processing) é focado em transações em tempo real e não em análise de dados;
> A letra D está incorreta.
> Errado. Mineração de Dados refere-se à descoberta de padrões em grandes conjuntos de dados, não à preparação
> inicial deles;
> A letra E está incorreta.
> Errado. Repositório de Metadados armazena informações sobre os dados, mas não é uma ferramenta de preparação de
> dados.

### Q52 · #4001069096 · FGV Analista Judiciário - Área Apoio Especializado - Análise de Sistemas (TJDFT) 2022 · sem resposta

*Tribunal de Justiça do Distrito Federal e dos Territórios* · p. 167

Lino precisa preparar um grande volume de dados para minerar realizando operações de limpeza, adequação de formato,
exclusão de brancos e inclusão de novos atributos derivados.
Para realizar o pré-processamento dos dados, Lino deve usar uma ferramenta do tipo:

- **A)** ETL; ✅
- **B)** OLAP;
- **C)** Apriori;
- **D)** Data Mart;
- **E)** Data Lake.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
>
> A letra A está correta.
> Correto. Ferramentas ETL (Extract, Transform, Load) são projetadas para extrair dados de várias fontes, transformá-los
> (incluindo limpeza e formatação) e carregá-los em um repositório, sendo ideais para o pré-processamento de dados.
> Gabarito: Letra A
> A letra B está incorreta.
> Errado. OLAP (Online Analytical Processing) é uma tecnologia para análise de dados, mas não é utilizada para o pré-
> processamento, que envolve limpeza e transformação.
> A letra C está incorreta.
> Errado. Apriori é um algoritmo de mineração de dados usado para encontrar associações em conjuntos de dados, não
> para o pré-processamento de dados.
> A letra D está incorreta.
> Errado. Data Mart é um subconjunto de um Data Warehouse, focado em uma área específica de negócios, mas não é
> uma ferramenta para pré-processamento de dados.
> A letra E está incorreta.
> Errado. Data Lake é um repositório que armazena grandes volumes de dados brutos em seu formato original, mas não
> realiza operações de pré-processamento como limpeza e transformação.

### Q53 · #4001037700 · FGV Especialistas em Saúde - Analista de Banco de Dados (Pref Manaus/AM) 2021 · sem resposta

*Prefeitura de Manaus (AM)* · p. 168

No contexto dos processos ETL (Extract, Transform & Load), analise as afirmativas a seguir.
I. A Stage Area é comumente usada para a limpeza,  consolidação, agregação, alinhamento e outras funções  aplicadas aos
dados oriundos de múltiplas fontes.
II. Além de bancos de dados de produção, arquivos avulsos  formatados como por exemplo CSV, planilhas, XML, JSON
são frequentemente usados no processo de carga (load).
III. Na Stage Area são criados bancos de dados próprios com  dados temporários apenas, cuja finalidade é aproveitar
as facilidades de acesso e manipulação para as tarefas de transformação dos dados.
Está correto o que se afirma em

- **A)** I e II, somente. ✅
- **B)** I e III, somente.
- **C)** I, II e III.
- **D)** I, somente.
- **E)** II e III, somente.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (I) Correto. A Stage Area ou área de staging é utilizada justamente para aplicar transformações intermediárias nos
> dados extraídos de fontes distintas, como limpeza, padronização e integração, antes do carregamento no Data
> Warehouse.
> (II) Correto. Esses arquivos (CSV, JSON, XML, etc.) são comumente usados como fontes de dados no processo de
> ETL. Contudo, a questão usa a expressão “no processo de carga”, o que pode causar dúvida. Ainda assim, como o
> Load é parte final do ETL e envolve dados que foram extraídos dessas fontes, a afirmação é aceita como correta no
> contexto.
> (III) Errado. A Stage Area normalmente utiliza estruturas temporárias (bancos ou tabelas intermediárias) para armazenar
> dados ainda não prontos para consumo analítico. Essas estruturas facilitam o processamento e transformação dos
> dados.
> Gabarito: Letra A

### Q55 · #4001271895 · FGV Analista Judiciário - Área Administrativa - Tecnologia da Informação (Poder Judiciário da União) 2022 · sem resposta

*Tribunal Regional do Trabalho da Paraíba (13ª Região)* · p. 170

No contexto da implementação de tecnologias para data mining e apresentação de dados, a sigla ETL refere-se
17. Transformação de dados ETL, Business Intelligence e Data Warehouse

- **A)** ao processamento de transações on line em ambientes de produção.
- **B)** ao processo de identificação de dados e relacionamentos numa interface de exploração de dados.
- **C)** aos processos de criação de índices full text.
- **D)** aos processos de extração, transformação e carga de dados. ✅
- **E)** às manobras para visualização de dados sobre cubos dimensionais.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado. O processamento de transações on line (OLTP) é diferente do conceito de ETL, que se concentra na
> manipulação de dados para análise e não em transações em tempo real;
> A letra B está incorreta.
> Errado. A identificação de dados e relacionamentos se relaciona mais com data mining, mas não define o processo
> ETL, que envolve extração, transformação e carga;
> A letra C está incorreta.
> Errado. A criação de índices full text é uma técnica de otimização de busca, não se relacionando diretamente com o
> conceito de ETL;
> A letra D está correta.
> Correto. ETL significa Extração, Transformação e Carga, sendo um processo fundamental em data warehousing para
> preparar dados para análise;
> Gabarito: Letra D
> A letra E está incorreta.
> Errado. Visualização de dados sobre cubos dimensionais refere-se a técnicas de apresentação de dados, não ao
> processo ETL.

## Tipos de DW e Data Mart, Kimball × Inmon (20)

### Q4 · #4001445793 · FGV Auditor do Estado - Ciências da Computação (CGE SC) 2023 · sem resposta

*Controladoria-Geral do Estado de Santa Catarina* · p. 46

Assinale a opção que apresenta uma diferença funcional entre um banco de dados planejado para lidar com
informações transacionais (operações do dia a dia da empresa) e um Data Warehouse.

- **A)** A finalidade de um banco de dados transacional é ser orientado para uma aplicação de negócio, e a de um Data Warehouse é ser orientado para um assunto de análise. ✅
- **B)** Um Data Warehouse é usado por todos os tipos de colaboradores em uma empresa, e um banco de dados transacional é usado apenas por gestores.
- **C)** Um Data Warehouse deve ser orientado para uma aplicação de negócio, e um banco de dados transacional deve ser orientado para um assunto de análise.
- **D)** A finalidade de um banco de dados transacional e de um Data Warehouse é a mesma: ser orientada para um assunto específico de análise.
- **E)** Um Data Warehouse e um banco de dados transacional são igualmente utilizados por todos os colaboradores em uma empresa no nível operacional.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Vamos à avaliação da solução em cada alternativa:
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
>
> A letra A está correta.
> Correto. Bancos de dados transacionais (OLTP) são orientados a aplicações específicas e operacionais (vendas,
> cadastros, etc), enquanto o Data Warehouse (OLAP) é orientado por assunto, estruturado para análise e apoio à
> decisão;
> A letra B está incorreta.
> Errado. O uso do Data Warehouse é mais comum entre analistas e gestores; já os bancos transacionais são usados no
> nível operacional, por diversos colaboradores;
> A letra C está incorreta.
> Errado. A inversão conceitual torna a alternativa incorreta: DW é orientado a assunto, enquanto banco transacional é
> orientado à aplicação de negócio;
> A letra D está incorreta.
> Errado. A finalidade dos dois sistemas é diferente: o banco transacional foca em registrar operações, o DW foca em
> análise histórica por assunto;
> A letra E está incorreta.
> Errado. DW é voltado a níveis tático e estratégico, enquanto os bancos transacionais são usados no nível operacional
> Não-volátil
> Os Data Warehouses são considerados não-voláteis, e isso é uma das características que mais
> os diferenciam dos bancos de dados transacionais (OLTP). Mas o que exatamente isso quer
> dizer? Na prática, significa que os dados armazenados em um DW não são alterados
> constantemente. Uma vez que as informações são carregadas — geralmente por meio de
> processos como ETL (Extract, Transform, Load) —, elas permanecem estáveis. Logo, não há
> edições linha a linha com comandos como UPDATE ou DELETE, como ocorre no ambiente
> transacional.
> As atualizações no DW acontecem de forma controlada e em ciclos bem definidos — por
> exemplo, diariamente, semanalmente ou mensalmente. Essa estabilidade é fundamental porque
> garante a confiabilidade dos dados históricos, permitindo que análises feitas hoje possam ser
> reproduzidas no futuro com os mesmos resultados.
> Imagine que, em 1º de janeiro de 2024, uma empresa registrou 5.000 vendas de cursos. Esses
> dados foram extraídos do sistema operacional e carregados no Data Warehouse. Agora, suponha
> que, ao longo do mês, algumas dessas vendas foram canceladas ou que o valor de um curso foi
> alterado no sistema transacional. Mesmo com essas mudanças, o dado armazenado no DW
> permanece igual — a não ser, claro, que uma nova carga substitua explicitamente o histórico.
> Isso é proposital: o DW registra “o que aconteceu” naquele momento, e não “o que está
> […]

### Q5 · #4001946273 · FGV Analista Administrativo - Tecnologia da Informação Especialidade em Banco de Dados (TCE RR) 2025 · sem resposta

*Tribunal de Contas do Estado de Roraima* · p. 48

Um armazém de dados (Data Warehouse - DW) é um conjunto de dados que atende a quatro propriedades: orientado por
assunto, conciso e integrado, variável com o tempo e não volátil.
Para atender à propriedade de não volatilidade

- **A)** os assuntos são divididos em dimensões.
- **B)** o DW deve garantir que todo dado inserido deverá estar correto.
- **C)** as informações carregadas no DW devem ser posicionadas no tempo.
- **D)** o DW deve garantir que o dado inserido não será apagado ou atualizado. ✅
- **E)** o DW deve garantir consultas extremamente complexas e com baixo tempo de resposta.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> Vamos à avaliação da solução em cada alternativa:
> A letra A está incorreta.
>  Errado. A divisão em dimensões está relacionada ao modelo dimensional (tabelas fato e dimensão), não diretamente à
> propriedade de não volatilidade;
> A letra B está incorreta.
>   Errado. Garantir a correção dos dados está mais relacionado à qualidade e integridade dos dados, não à não
> volatilidade;
> A letra C está incorreta.
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
>
> Errado. Posicionar informações no tempo está ligado à propriedade de variabilidade temporal, não à não volatilidade;
> A letra D está correta.
> Correto. A não volatilidade significa que os dados, uma vez inseridos no DW, não são atualizados nem excluídos,
> preservando o histórico das informações;
> A letra E está incorreta.
> Errado. Consultas complexas e rápidas são uma característica de desempenho, não uma definição da propriedade de
> não volatilidade.
> Integrado
> Data Warehouses são considerados integrados porque têm um papel fundamental: unificar
> dados que vêm de várias fontes diferentes e transformá-los em um único repositório coerente,
> padronizado e confiável. No ambiente operacional, cada sistema — seja um ERP, CRM, sistema
> de vendas, planilha ou API — costuma falar a sua própria “língua”. Cada um tem suas regras,
> formatos, nomenclaturas, códigos e unidades de medida. O resultado disso? Uma grande
> incompatibilidade entre dados, o que dificulta (ou até impede) análises mais amplas e confiáveis.
> O Data Warehouse resolve esse problema ao aplicar um processo de tratamento e
> padronização antes de armazenar os dados. Essa etapa acontece durante o ETL (Extract,
> Transform, Load), quando as informações são: extraídas das fontes originais; transformadas para
> corrigir inconsistências e padronizar formatos; e carregadas no DW de forma unificada.
> Suponha que uma empresa tenha três sistemas: um para vendas online; outro para vendas em
> lojas físicas; e um terceiro para atendimento ao cliente. Agora veja como o mesmo dado — o
> estado do cliente — aparece em cada um: no sistema da loja física, é "SP"; no e-commerce, é
> "São Paulo"; e no sistema de suporte, é "35" (um código interno).
> Se esses dados forem usados diretamente em relatórios, o resultado será inconsistente. Mas
> quando eles passam pelo Data Warehouse, tudo isso é tratado e padronizado — por exemplo,
> transformando todas as variações para o formato comum "SP". Assim, relatórios como “vendas
> […]

### Q12 · #4002128644 · FGV Analista - Perito em Tecnologia da Informação e Comunicação (MPU) 2025 · sem resposta

*Ministério Público da União* · p. 124

O analista Otávio está avaliando a solução de Business Intelligence do MPU desenvolvida por uma empresa contratada. Ao
observar o banco de dados implementado, Otávio verificou que havia um esquema estrela, e que os dados armazenados
estavam desnormalizados e alimentavam um cubo de dados para serem acessados e analisados via ferramenta OLAP.
A partir do observado, Otávio concluiu que o banco de dados era um:

- **A)** ETL;
- **B)** ODS;
- **C)** Data Mart; ✅
- **D)** Dashboad;
- **E)** Repositório de Metadados.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado. ETL refere-se ao processo de Extração, Transformação e Carga de dados, não a um tipo de banco de dados.
> A letra B está incorreta.
> Errado. ODS (Operational Data Store) é um repositório de dados operacionais, não necessariamente estruturado em
> esquema estrela ou voltado para análise OLAP.
> A letra C está correta.
> Correto. Um Data Mart é um subconjunto de um Data Warehouse, frequentemente estruturado em esquema estrela,
> ideal para análise de dados em cubos OLAP, como mencionado.
> Gabarito: Letra C
> A letra D está incorreta.
> Errado. Um Dashboard é uma interface visual que apresenta dados e métricas, mas não é um tipo de banco de dados.
> A letra E está incorreta.
> Errado. Repositório de Metadados armazena informações sobre os dados, mas não é um banco de dados em si, nem se
> relaciona diretamente com esquema estrela ou cubos OLAP.

### Q14 · #4001507518 · FGV Auditor Tributário Municipal (Pref São José dos Campos/SP) 2024 · sem resposta

*Prefeitura de São José dos Campos (SP)* · p. 126

17. Transformação de dados ETL, Business Intelligence e Data Warehouse

Relacione as características de um data warehouse listadas a seguir com suas descrições, conforme estabelecido por William
Inmon.
1. Orientados a Assunto.
2. Integração.
3. Não Volátil.
4. Variante no Tempo.
(  ) O foco de um data warehouse na mudança ao longo do tempo é essencial para descobrir tendências e identificar padrões
e relacionamentos ocultos nos negócios, para isso os analistas precisam de grandes quantidades de dados. Isso contrasta
muito com o processamento de transações on-line onde os requisitos de desempenho exigem que os dados históricos sejam
movidos para arquivos.
(  ) Os data warehouses devem colocar dados de fontes diferentes em um formato consistente. Eles devem resolver
problemas como nomear conflitos e inconsistências entre unidades de medida.
(  ) Significa que, uma vez inseridos no data warehouse, os dados não devem mudar. Essa característica é lógica porque o
propósito de um data warehouse é permitir que um analista analise o que ocorreu no passado.
(  ) Os data warehouses são projetados para ajudar os profissonais a analisar grandes volumes de dados. Por exemplo, para
saber mais sobre os dados de vendas de uma empresa, o analista pode construir um data warehouse que concentre a venda.
Usando esse data warehouse, ele poderá responder perguntas como "Quem foi nosso melhor cliente para este item no ano
passado?" ou "Quem provavelmente será nosso melhor cliente no próximo ano?"
A relação correta, na ordem dada, é:

- **A)** 1 – 2 – 3 – 4.
- **B)** 2 – 1 – 4 – 3.
- **C)** 4 – 2 – 3 – 1. ✅
- **D)** 3 – 4 – 1 – 2.
- **E)** 2 – 3 – 1 – 4.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (4) A descrição sobre a mudança ao longo do tempo se refere à característica "Variante no Tempo", que permite a
> análise de tendências e padrões históricos. Essa característica é essencial para a tomada de decisões estratégicas.
> (2) A descrição que menciona a consistência dos dados e a resolução de conflitos se relaciona com a característica
> "Integração", que é fundamental para garantir que os dados de diferentes fontes sejam compatíveis e utilizáveis.
> (3) A afirmação de que os dados não devem mudar após serem inseridos no data warehouse se refere à característica
> "Não Volátil", que assegura a integridade dos dados históricos para análises futuras.
> (1) A descrição que fala sobre o foco em dados de vendas e a análise de grandes volumes de dados está relacionada à
> característica "Orientados a Assunto", que organiza os dados em torno de temas relevantes para a análise.
> Gabarito: Letra C
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse

### Q15 · #4002020413 · FGV Analista de Tecnologia da Informação (EBSERH) 2025 · sem resposta

*Empresa Brasileira de Serviços Hospitalares* · p. 128

Data Warehouses (DW) e Mineração de Dados (MD) são muito difundidos em diversos tipos de organizações. Eles possuem
usos consagrados nas áreas de arquiteturas de sistemas de informação e Big Data.
Com relação ao DW e MD, avalie se as afirmativas a seguir são verdadeiras (V) ou falsas (F).
( ) O objetivo do DW é dar suporte ao processo de tomada de decisão com dados por intermédio de diversos tipos de
algoritmos tais como regras de associação, árvores de classificação. A MD pode ser usado juntamente com o DW para com
certos tipos de tomada de decisão em cenários de aplicações de Big Data.
( ) Para tornar o DM mais eficiente o DW dever ter uma coleção de dados agregada e resumida. A MD ajuda na extração de
novos padrões que não podem ser encontrados apenas ao consultar e processar dados e metadados do DW.
( ) As aplicações de MD devem ser projetadas para facilitar seu uso juntamente com o DW. Para bancos de dados muito
grandes (da ordem de grandeza de terabytes até petabytes de dados), o uso bem-sucedido das aplicações de MD dependerá,
em primeiro lugar da construção de um DW.
As afirmativas são, respectivamente,

- **A)** V – F – V.
- **B)** F – V – V. ✅
- **C)** V – F – F.
- **D)** V – V – F.
- **E)** F – F – V.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (F) O objetivo do DW é armazenar e organizar dados para análise, enquanto a MD utiliza algoritmos para descobrir
> padrões. A MD não é o foco principal do DW, mas sim uma ferramenta complementar.
> (V) Um DW deve ter dados agregados e resumidos para facilitar a análise, e a MD é essencial para descobrir padrões
> que não são evidentes apenas com consultas tradicionais.
> (V) As aplicações de MD devem ser integradas ao DW, especialmente em grandes volumes de dados, onde a
> construção de um DW é fundamental para o sucesso da MD.
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
>
> Gabarito: Letra B

### Q16 · #4001584937 · FGV Analista de Informática (CM Fortaleza/CE) 2024 · sem resposta

*Câmara Municipal de Fortaleza (CE)* · p. 129

A principal função de um Data Warehouse é

- **A)** criptografar dados sensíveis de negócios para garantir a segurança da informação.
- **B)** integrar e armazenar grandes volumes de dados de diversas fontes de forma organizada para suportar a tomada de decisão. ✅
- **C)** processar transações online em tempo real para e-commerce e aplicações web.
- **D)** analisar e prever tendências futuras de mercado utilizando algoritmos de inteligência artificial.
- **E)** facilitar operações de negócios do dia a dia, como transações financeiras e registros de clientes.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado. A criptografia de dados é uma medida de segurança, mas não é a função principal de um Data Warehouse,
> que se concentra na integração e armazenamento de dados.
> A letra B está correta.
> Correto. Um Data Warehouse é projetado para integrar e armazenar grandes volumes de dados de diversas fontes,
> permitindo uma análise eficiente e suporte à tomada de decisão.
> Gabarito: Letra B
> A letra C está incorreta.
> Errado. O processamento de transações online em tempo real é uma função de sistemas OLTP (Online Transaction
> Processing), não de Data Warehouses, que são voltados para análise de dados.
> A letra D está incorreta.
> Errado. Embora a análise de tendências possa ser realizada em um Data Warehouse, a função principal é o
> armazenamento e integração de dados, não a previsão utilizando inteligência artificial.
> A letra E está incorreta.
> Errado. Facilitar operações do dia a dia é uma função de sistemas operacionais, enquanto um Data Warehouse é
> focado na análise e suporte à decisão, não em transações diárias.
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse

### Q17 · #4001580949 · FGV Analista Legislativo - Desenvolvimento de Sistemas (ALEP) 2024 · sem resposta

*Assembleia Legislativa do Estado do Paraná* · p. 130

O processo de tomada de decisão conta com ferramentas computacionais que otimizam e auxiliam gestores em diferentes
níveis de atuação organizacional. No que se refere ao suporte de dados, os armazéns de dados (ou data warehouses)
representam uma importante alternativa para o armazenamento de dados por conta de suas características estruturais.
Assinale a opção apresenta uma característica que diferencia um data warehouse de uma base de dados com suporte ao
processamento OLTP.

- **A)** Dimensões e níveis de agregação ilimitados. ✅
- **B)** Operações restritas em dimensões.
- **C)** Tratamento estático da matriz esparsa.
- **D)** Visão conceitual unidimensional.
- **E)** Volatilidade dos dados armazenados.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está correta.
> Correto. Data warehouses são projetados para suportar análises complexas e relatórios, permitindo dimensões e níveis
> de agregação ilimitados, o que os diferencia de bases OLTP, que focam em transações rápidas e operações restritas.
> Gabarito: Letra A
>
> A letra B está incorreta.
> Errado. Bases OLTP têm operações em dimensões restritas, mas data warehouses permitem operações em múltiplas
> dimensões, facilitando análises mais profundas.
> A letra C está incorreta.
> Errado. Data warehouses não têm tratamento estático da matriz esparsa; eles são projetados para análise dinâmica e
> flexível de dados.
> A letra D está incorreta.
> Errado. Data warehouses oferecem uma visão multidimensional, permitindo análises mais complexas, enquanto bases
> OLTP são geralmente unidimensionais.
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
>
> A letra E está incorreta.
> Errado. Data warehouses são caracterizados por dados estáticos e históricos, enquanto bases OLTP lidam com dados
> voláteis e em constante atualização.

### Q18 · #4001593425 · FGV Analista Legislativo - T.I. - Desenvolvimento de Sistemas (AL TO) 2024 · sem resposta

*Assembleia Legislativa do Estado do Tocantins* · p. 131

Armazéns de dados (ou data warehouses) são bases de dados  que se mostram como uma interessante opção em processos
de  tomada de decisão. Elas armazenam grandes volumes de dados  históricos e agregados para apoiar a tomada de
decisões estratégicas e operacionais da organização.
Assinale a opção que apresenta uma característica correta de um data warehouse.

- **A)** Adequam-se a sistemas OLTP (On Line Transaction Processing).
- **B)** Apresentam como característica a dimensão temporal. ✅
- **C)** Armazenam especificamente dados de natureza transacional.
- **D)** Orientam seu conteúdo à aplicação.
- **E)** Possuem dados de natureza volátil.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado. Data warehouses são projetados para sistemas OLAP (On Line Analytical Processing), não OLTP, que são
> voltados para transações diárias e não para análise de dados históricos.
> A letra B está correta.
> Correto. A dimensão temporal é uma característica fundamental dos data warehouses, pois eles armazenam dados
> históricos, permitindo análises ao longo do tempo.
> Gabarito: Letra B
>
> A letra C está incorreta.
> Errado. Data warehouses armazenam dados de natureza analítica e não apenas transacionais, que são típicos de
> sistemas OLTP.
> A letra D está incorreta.
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
>
> Errado. O conteúdo de um data warehouse é orientado a análises e relatórios, não a aplicações específicas, como
> ocorre em sistemas operacionais.
> A letra E está incorreta.
> Errado. Os dados em um data warehouse são considerados estáveis e não voláteis, ao contrário dos dados em sistemas
> transacionais, que mudam frequentemente.

### Q20 · #4001628517 · FGV Técnico de Nível Superior - Analista de Sistemas Computacionais - Analista de Governança (TJ MS) 2024 · sem resposta

*Tribunal de Justiça do Estado de Mato Grosso do Sul* · p. 133

A analista Bia está implementando um ambiente de Business  Intelligence (BI) para apoiar as decisões dos gestores do
TJMS. Para isso, Bia está extraindo dados oriundos de diversos sistemas de informação para carregar em um banco de dados.
Na arquitetura de um ambiente BI, o componente que armazena dados orientado a assunto, integrado, variante no tempo e
não volátil que Bia deve implementar é o:

- **A)** OLAP;
- **B)** dashboard;
- **C)** data warehouse; ✅
- **D)** data mining;
- **E)** repositório de metadados.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado. OLAP (Processamento Analítico Online) é uma tecnologia que permite a análise multidimensional de dados,
> mas não é um repositório de dados em si.
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
>
> A letra B está incorreta.
> Errado. Um dashboard é uma ferramenta de visualização que apresenta informações de forma gráfica, mas não
> armazena dados.
> A letra C está correta.
> Correto. O data warehouse é um repositório de dados orientado a assunto, integrado, variante no tempo e não volátil,
> ideal para suportar decisões em BI.
> Gabarito: Letra C
>
> A letra D está incorreta.
> Errado. Data mining refere-se ao processo de descobrir padrões em grandes conjuntos de dados, não é um repositório
> de dados.
> A letra E está incorreta.
> Errado. O repositório de metadados armazena informações sobre os dados, mas não é um local de armazenamento de
> dados em si, como o data warehouse.

### Q22 · #4001748839 · FGV Analista de Gestão Corporativa - Tecnologia da Informação - Soluções (EPE) 2024 · sem resposta

*Empresa de Pesquisa Energética* · p. 135

Com o objetivo de atender às necessidades específicas de processamento, acesso e análise de informações, diferentes
tecnologias podem ser empregadas para o armazenamento de dados.
Nesse contexto, é correto afirmar que Data Warehouses

- **A)** são ideais para armazenar grandes volumes de dados estruturados e não estruturados.
- **B)** separam os dados em zonas, de acordo com o nível de processamento, do mais bruto ao mais refinado.
- **C)** empregam o método ELT (Extract, Load, Transform) no processo ingestão de dados.
- **D)** são ineficazes para a realização de consultas complexas em grandes volumes de dados estruturados.
- **E)** são otimizados para a geração de relatórios de dados estruturados, provenientes de diversas fontes. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
>
> A letra A está incorreta.
> Errado. Data Warehouses são projetados principalmente para dados estruturados, enquanto dados não estruturados
> são geralmente armazenados em outras soluções, como Data Lakes.
> A letra B está incorreta.
> Errado. Embora existam zonas de dados em algumas arquiteturas, Data Warehouses não separam dados em zonas de
> processamento, mas sim organizam dados para análise.
> A letra C está incorreta.
> Errado. Data Warehouses tradicionalmente utilizam o método ETL (Extract, Transform, Load) para a ingestão de dados,
> não ELT, que é mais comum em ambientes de Data Lakes.
> A letra D está incorreta.
> Errado. Data Warehouses são, na verdade, eficazes para consultas complexas, pois são otimizados para análise e
> relatórios de grandes volumes de dados estruturados.
> A letra E está correta.
> Correto. Data Warehouses são otimizados para a geração de relatórios e análises de dados estruturados, integrando
> informações de diversas fontes para facilitar a tomada de decisão.
> Gabarito: Letra E

### Q23 · #4001789717 · FGV Analista Judiciário - Área Apoio Especializado - Especialidade Governança e Gestão de Tecnologia da 2024 · sem resposta

*Tribunal Regional Federal (1ª Região)* · p. 136

Informação (Poder Judiciário da União)
Para apoiar a decisão em diversos níveis de gestão, o Departamento de Tecnologia da Informação (DTI) identificou a
necessidade de desenvolver um banco de dados centralizado com informações oriundas de diversos outros bancos de dados.
Além disso, o banco deve ser orientado a assunto, não volátil e histórico.
Para isso, a DTI deve implementar um(a):

- **A)** Log;
- **B)** Grafo;
- **C)** Banco NoSQL;
- **D)** Data Warehouse; ✅
- **E)** Regra de associação.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado. Log refere-se a um registro sequencial de eventos ou transações, não é adequado para um banco de dados
> centralizado orientado a assunto e histórico.
> A letra B está incorreta.
> Errado. Banco de dados em grafo é ideal para representar relações complexas, mas não atende aos requisitos de ser
> orientado a assunto e histórico, como um Data Warehouse.
> A letra C está incorreta.
> Errado. Bancos NoSQL são flexíveis e escaláveis, mas não são necessariamente orientados a assunto e históricos,
> características essenciais de um Data Warehouse.
> A letra D está correta.
> Correto. Um Data Warehouse é projetado para armazenar dados de forma centralizada, orientada a assunto, não volátil
> e histórica, atendendo perfeitamente às necessidades do DTI.
> Gabarito: Letra D
>
> A letra E está incorreta.
> Errado. Regras de associação são técnicas de mineração de dados para descobrir padrões, não se referem a um tipo de
> banco de dados que armazena informações de forma centralizada e histórica.

### Q24 · #4001816549 · FGV Analista Previdenciário - Analista de Sistemas (MACAEPREV) 2024 · sem resposta

*Instituto de Previdência Social do Município de Macaé (RJ)* · p. 137

Data Warehouse (Armazém de Dados) é uma solução de armazenamento de dados projetada para consolidar e
gerenciar grandes volumes de dados provenientes de diversas fontes de forma eficiente e estruturada. É uma ferramenta
crucial para análise de dados, relatórios e tomada de decisões empresariais. No contexto de um Data Warehouse, uma
característica essencial para garantir a consistência dos dados ao longo do tempo, permitindo a realização de análises
históricas, é

- **A)** a normalização excessiva das tabelas de dados.
- **B)** o armazenamento em um formato relacional tradicional.
- **C)** a utilização de ETL (Extract, Transform, Load) para ingestão de dados.
- **D)** a estruturação dos dados em um esquema de estrela ou floco de neve. 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
- **E)** a implementação de versionamento e controle de alterações de dados (historical versioning). ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado. A normalização excessiva pode dificultar a consulta e análise de dados em um Data Warehouse, que
> geralmente utiliza desnormalização para otimizar o desempenho.
> A letra B está incorreta.
> Errado. Embora o armazenamento em formato relacional seja comum, um Data Warehouse frequentemente utiliza
> estruturas específicas para otimizar consultas, como esquemas de estrela ou floco de neve.
> A letra C está incorreta.
> Errado. A utilização de ETL é importante para a ingestão de dados, mas não é a característica que garante a
> consistência dos dados ao longo do tempo, que é o foco da questão.
> A letra D está incorreta.
> Errado. A estruturação em esquemas de estrela ou floco de neve é relevante para a organização dos dados, mas não
> aborda diretamente a questão da consistência histórica.
> A letra E está correta.
> Correto. A implementação de versionamento e controle de alterações de dados é essencial para manter a consistência
> e permitir análises históricas em um Data Warehouse.
> Gabarito: Letra E

### Q42 · #4001677906 · FGV Analista - Tecnologia da Informação - Ciências de Dados - Perfil 7 (CVM) 2024 · sem resposta

*Comissão de Valores Mobiliários* · p. 157

O analista Gabriel fez um levantamento das bases de dados existentes na CVM e percebeu que havia Data Marts distintos,
criados para atender a requisitos analíticos específicos de cada Superintendência, como: Relações Institucionais, Auditoria e
Registro de Valores Imobiliários. Cada Data Mart foi construído de forma independente, o que dificultava análises integradas
para relacionar dados das diferentes Superintendências. Gabriel observou que havia várias dimensões em comum nos Data
Marts. Para permitir análises integradas padronizando e compartilhando as dimensões em comum dos Data Marts da CVM,
Gabriel implementou um(a):

- **A)** Data Mart Híbrido;
- **B)** Data Mart Dependente;
- **C)** Modelo de Dados Normalizado;
- **D)** Repositório de Metadados Mestres Corporativos;
- **E)** Arquitetura e Matriz de Barramento de Data Warehouse. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado. Data Mart Híbrido combina características de Data Marts dependentes e independentes, mas não é a solução
> ideal para padronização de dimensões comuns entre diferentes Data Marts.
> A letra B está incorreta.
> Errado. Data Mart Dependente é um Data Mart que se alimenta de um Data Warehouse centralizado, mas não aborda
> a padronização e compartilhamento de dimensões entre Data Marts independentes.
> A letra C está incorreta.
> Errado. Modelo de Dados Normalizado é uma abordagem de modelagem de dados que visa eliminar redundâncias,
> mas não se relaciona diretamente com a integração de dimensões entre Data Marts.
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
>
> A letra D está incorreta.
> Errado. Repositório de Metadados Mestres Corporativos é uma solução para gerenciar metadados, mas não se refere à
> integração e padronização de dimensões entre Data Marts.
> A letra E está correta.
> Correto. Arquitetura e Matriz de Barramento de Data Warehouse permite a integração de dados de diferentes fontes,
> facilitando a padronização e compartilhamento de dimensões comuns entre os Data Marts, promovendo análises
> integradas.
> Gabarito: Letra E

### Q44 · #4001445795 · FGV Auditor do Estado - Ciências da Computação (CGE SC) 2023 · sem resposta

*Controladoria-Geral do Estado de Santa Catarina* · p. 160

Avalie se os componentes de um Data Warehouse incluem:
I. Sistemas de origem.
II. Infraestrutura de ETL (Extraction-transformation-load).
III. Data Warehouse.
IV. Aplicações de Front-end para o usuário final.
Estão corretos os itens

- **A)** I e II, apenas
- **B)** III e IV, apenas.
- **C)** I, II e III, apenas.
- **D)** II, III e IV, apenas.
- **E)** I, II, III e IV. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (I) Correto. Sistemas de origem são essenciais, pois fornecem os dados que serão extraídos e transformados para o
> Data Warehouse.
> (II) Correto. A infraestrutura de ETL é fundamental para a extração, transformação e carga dos dados no Data
> Warehouse, garantindo a qualidade e integridade das informações.
> (III) Correto. O Data Warehouse é o repositório central onde os dados são armazenados e organizados para análise e
> relatórios, sendo um componente chave da arquitetura.
> (IV) Correto. Aplicações de front-end são necessárias para que os usuários finais possam acessar e analisar os dados
> armazenados no Data Warehouse, facilitando a tomada de decisões.
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
>
> Gabarito: Letra E

### Q45 · #4001385876 · FGV Técnico de Gestão Administrativa - Analista de Sistemas (ALE MA) 2023 · sem resposta

*Assembleia Legislativa do Estado do Maranhão* · p. 161

Os data warehouses e data marts possuem características técnicas próprias.
Em relação ao tema, analise as afirmativas a seguir:
I. Data warehouse de nível empresarial: oferecem múltiplas  visões sobre bancos operacionais, as visões são
materializadas para obter acessos mais seguros aos dados.
II. Data mart: possuem um foco mais específico, são direcionados  para um subconjunto de setores de uma organização,
por exemplo, um departamento.
III. Data mart virtuais: são imensos projetos complexos que  demandam investimentos expressivos de tempo e de
recursos computacionais e humanos.
Está correto o que se afirma em

- **A)** I apenas.
- **B)** II apenas. ✅
- **C)** III apenas.
- **D)** I e II, apenas.
- **E)** II e III, apenas.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (I) Errado. Data warehouses oferecem múltiplas visões, mas não necessariamente as visões são materializadas para
> acessos mais seguros; isso é uma característica de sistemas de segurança, não do conceito de data warehouse.
> (II) Correto. Data marts são focados em um subconjunto específico de dados, atendendo a necessidades de setores ou
> departamentos específicos dentro de uma organização.
> (III) Errado. Data marts virtuais são, na verdade, soluções que não exigem grandes investimentos em infraestrutura, pois
> utilizam dados de data warehouses existentes, sendo menos complexos do que se afirma
> Gabarito: Letra B

### Q46 · #4001379311 · FGV Analista - Perfil Tecnológico (BB) 2023 · sem resposta

*BB Tecnologia e Serviços* · p. 161

Com relação ao ETL, a diferença de tempo entre quando os dados são gerados no sistema de origem e quando os dados
estão disponíveis para uso no sistema de destino, denomina-se
17. Transformação de dados ETL, Business Intelligence e Data Warehouse

- **A)** latência. ✅
- **B)** retrocesso.
- **C)** replicação.
- **D)** sobrecarga.
- **E)** anacronismo.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está correta.
> Correto. Latência refere-se ao tempo que os dados levam para serem transferidos do sistema de origem para o sistema
> de destino, sendo um conceito fundamental em processos de ETL.
> Gabarito: Letra A
> A letra B está incorreta.
> Errado. Retrocesso não é um termo técnico relacionado ao ETL, mas sim uma expressão que pode se referir a um
> retorno a um estado anterior, sem relação com a transferência de dados.
> A letra C está incorreta.
> Errado. Replicação diz respeito à cópia de dados de um sistema para outro, mas não aborda a questão do tempo entre
> a geração e a disponibilização dos dados.
> A letra D está incorreta.
> Errado. Sobrecarga refere-se ao aumento de carga ou demanda em um sistema, não ao tempo de transferência de
> dados entre sistemas.
> A letra E está incorreta.
> Errado. Anacronismo é um termo que descreve algo fora de seu tempo cronológico, não se aplicando ao contexto de
> ETL e transferência de dados.

### Q49 · #4001445791 · FGV Auditor do Estado - Ciências da Computação (CGE SC) 2023 · sem resposta

*Controladoria-Geral do Estado de Santa Catarina* · p. 164

Em relação às diferenças de características técnicas entre um banco de dados planejado para lidar com
informações transacionais (operações do dia a dia de uma empresa) e um Data Warehouse, é correto afirmar que

- **A)** a normalização é essencial em um Data Warehouse, sobretudo no modelo dimensional estrela, de forma a evitar dados redundantes.
- **B)** os processos analíticos normalmente usam uma pequena parcela de dados, reservando grandes porções de dados aos processos transacionais.
- **C)** a questão de redundância de dados não é problema para o modelo dimensional (estrela), pois a normalização não é relevante entre fatos e dimensões. ✅
- **D)** os dados transacionais são acessados raramente, ao passo que os dados em um Data Warehouse são acessados frequentemente para o funcionamento operacional de uma empresa
- **E)** os dados salvos em um Data Warehouse são constantemente atualizados por meio de operações de UPDATE, ao passo que os dados transacionais recebem apenas novos registros (INSERT) e pedidos de leitura (SELECT).

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> Vamos analisar cada alternativa.
> A letra A está incorreta.
> Errado. Vamos ver mais sobre na próxima aula, mas podemos ter dois modelos principais armazenados no Data
> Warehouse - o modelo estrela, não normalizado, e o floco-de-neve, normalizado. Percebe-se, portanto, que a
> normalização não é essencial.
> A letra B está incorreta.
> Errado. Temos uma inversão, os processos transacionais, do dia a dia, que usam uma pequena parte dos dados - já os
> analíticos usam a maior quantidade possível de dados.
> A letra C está correta.
> Certo. Novamente, é um tópico que veremos mais sobre na próxima aula, mas a redundância, que se refere à
> ocorrência de múltiplas instâncias de um mesmo dado, realmente não é um problema, já que no modelo estrela não
> temos normalizações.
>
> Gabarito: Letra C
> A letra D está incorreta.
> Errado. Novamente, temos uma inversão de conceitos - os dados transacionais são acessados frequentemente.
> A letra E está incorreta.
> Errado. Não podemos atualizar os dados de um Data Warehouse.

### Q50 · #4001379427 · FGV Analista Judiciário - Tecnologia da Informação - Análise de Suporte (TJ RN) 2023 · sem resposta

*Tribunal de Justiça do Estado do Rio Grande do Norte* · p. 165

A gestão do TJRN é apoiada por sistemas de informações digitais que estão em produção há mais de dez anos abrangendo
diversos contextos, como gestão de pessoal, gestão orçamentária, pedidos de serviço, controle de viaturas etc. Para apoiar a
tomada de  decisão de alto nível do Tribunal, é necessário o desenvolvimento  de um banco de dados analítico que seja
orientado a assunto, não volátil e histórico, integrando dados estruturados dos diversos sistemas e contextos.
O banco de dados a ser desenvolvido é um Data:

- **A)** Lake;
- **B)** Mart;
- **C)** Graph;
- **D)** Mining;
- **E)** Warehouse. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado. Data Lake é um repositório que armazena dados brutos em seu formato original, não necessariamente
> estruturados ou analíticos, o que não atende à necessidade de um banco de dados orientado a assunto.
> A letra B está incorreta.
> Correto. Data Mart é um subconjunto de um data warehouse, geralmente voltado a uma área específica. A questão
> fala de integração de dados de diversos contextos, o que aponta para uma solução mais ampla;
> A letra C está incorreta.
> Errado. Data Graph refere-se a estruturas de dados que representam relações entre entidades, sendo mais adequado
> para análises de conexões, não para armazenamento analítico de dados históricos.
> A letra D está incorreta.
> Errado. Data Mining é o processo de descobrir padrões em grandes volumes de dados, não um tipo de banco de
> dados. É uma técnica utilizada após a coleta e armazenamento dos dados.
> A letra E está correta.
> Correto. Data Warehouse é um sistema de armazenamento de dados orientado a assunto, não volátil e histórico, ideal
> para a integração de dados de diferentes sistemas e suporte à tomada de decisão.
> Gabarito: Letra E

### Q56 · #1020224974 · FGV Analista de Gestão - Tecnologia da Informação (COMPESA PE) 2018 · sem resposta

*Companhia Pernambucana de Saneamento* · p. 171

Em relação às características dos data warehouses, analise as afirmativas a seguir.
I. Visa facilitar o processo de tomada de decisão.
II. São mais voláteis, em comparação com os bancos de dados transacionais.
III. Possui um modelo de dados baseado em tabela do tipo QBE.
17. Transformação de dados ETL, Business Intelligence e Data Warehouse

Está correto o que se afirma em

- **A)** I, somente. ✅
- **B)** II, somente.
- **C)** III, somente.
- **D)** I e II, somente.
- **E)** II e III, somente.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (I) Correto. Data warehouses são projetados para suportar a análise de dados e facilitar a tomada de decisões
> estratégicas, centralizando informações de diferentes fontes.
> (II) Errado. Data warehouses são menos voláteis que bancos de dados transacionais, pois são otimizados para
> consultas e análises, não para operações frequentes de atualização.
> (III) Errado. O modelo de dados de um data warehouse geralmente é baseado em esquemas como estrela ou floco de
> neve, e não em tabelas do tipo QBE (Query By Example).
> Gabarito: Letra A

### Q57 · #62065835 · FGV Analista - Administrador Bancos de Dados (MP AL) 2018 · sem resposta

*Ministério Público do Estado de Alagoas* · p. 172

No âmbito da utilização de bancos de dados no papel de “data warehouse”, é usualmente aceitável que as tabelas não
estejam plenamente normalizadas.
Assinale a opção que mostra porque essa característica, embora indesejada, é admitida.

- **A)** As dependências funcionais tornam-se obsoletas.
- **B)** As operações de insert/update não estão mais sujeitas ao controle de concorrência.
- **C)** Facilita os processos de ETL.
- **D)** Não é possível criar bancos de dados históricos normalizados.
- **E)** Simplifica as consultas e melhora o tempo de resposta. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado. Dependências funcionais não se tornam obsoletas em um data warehouse; elas ainda são relevantes para
> entender as relações entre os dados e garantir a integridade.
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
>
> A letra B está incorreta.
> Errado. O controle de concorrência é uma preocupação constante, mesmo em ambientes de data warehouse, para
> garantir a consistência dos dados durante operações simultâneas.
> A letra C está incorreta.
> Errado. Embora a normalização possa complicar o processo de ETL, a principal razão para a desnormalização em data
> warehouses é a otimização das consultas, não a facilitação do ETL.
> A letra D está incorreta.
> Errado. É possível criar bancos de dados históricos normalizados, mas isso pode dificultar o desempenho nas
> consultas, que é uma prioridade em data warehouses.
> A letra E está correta.
> Correto. A desnormalização em data warehouses simplifica as consultas e melhora o tempo de resposta, pois reduz a
> complexidade das junções entre tabelas, otimizando o desempenho.
> Gabarito: Letra E
> Referências e links deste capítulo
> 1 http://www.instagram.com/professordiegocarvalho
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
>
> Denuncie a pirataria
> Os cursos de nosso site são protegidos por direitos autorais (copyright), nos termos da Lei
> 9.610/98, que altera, atualiza e consolida a legislação sobre direitos autorais e dá outras
> providências.
> Grupos de rateio e pirataria são clandestinos, violam a lei e prejudicam os professores que elaboram
> os cursos.
> As pessoas que compram os cursos para revenda desenvolvem atividade ilegal, e já estão em curso
> diversas ações judiciais nos Tribunais de Justiça por este motivo.
> Garantimos o sigilo absoluto dos dados do denunciante, e pedimos que inclua em sua denúncia o
> link (ou e-mail) enviado pelos piratas.
> Caso tenha recebido proposta de participação em atividades desta natureza, faça sua denúncia!
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse

## Data Lake, Lakehouse e Data Mesh (5)

### Q6 · #4001730210 · FGV Auditor de Controle Externo - Área Informática - Especialidade Administrador de Banco de Dados (TCE PA) 2024 · sem resposta

*Tribunal de Contas do Estado do Pará* · p. 79

Com relação ao conceito de Data Lakehouse e sua arquitetura, assinale a afirmativa correta.

- **A)** É uma arquitetura anterior ao Data Warehouse, construído para armazenar basicamente dados não estruturados.
- **B)** Foram concebidos como locais para armazenar dados brutos e não processados.
- **C)** Representam uma evolução significativa na gestão e processamento de dados, oferecendo recursos avançados, porém, sem suporte a transações ACID.
- **D)** Armazenam dados em sistemas de armazenamento de objetos, mas também incluem funcionalidades para gerenciar atualizações incrementais e exclusões, suportam histórico de tabelas e rollback. ✅
- **E)** Apresenta certa dificuldade em trocar dados entre ferramentas quando armazenados em um formato de arquivo aberto, gerando custos adicionais e tempo de processamento associados à ressocialização de dados de um formato de banco de dados proprietário.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> Vamos à avaliação da solução em cada alternativa:
> A letra A está incorreta.
> Errado. O Data Lakehouse é uma arquitetura mais recente que une características de Data Lakes e Data Warehouses.
> Ele não é anterior ao Data Warehouse e não se limita a dados não estruturados;
> A letra B está incorreta.
> Errado. Essa definição descreve um Data Lake, não um Data Lakehouse, que vai além do armazenamento bruto e
> oferece recursos analíticos avançados;
> A letra C está incorreta.
> Errado. Uma das inovações do Data Lakehouse é justamente o suporte a transações ACID, viabilizado por tecnologias
> como Delta Lake, Apache Iceberg e Apache Hudi
> A letra D está correta.
> 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
>
> Correto. O Data Lakehouse armazena dados em sistemas de armazenamento de objetos (como Amazon S3, Azure
> Data Lake), mas também oferece recursos avançados, como: atualizações incrementais e exclusões, suporte a histórico
> de tabelas (versionamento), rollback de operações e transações ACID;
> A letra E está incorreta.
> Errado. O Lakehouse utiliza formatos abertos de arquivo (como Parquet), justamente para facilitar interoperabilidade
> entre ferramentas e evitar custos com reprocessamento ou dependência de fornecedores
> Para fechar, vamos dar uma olhada no panorama da evolução histórica dessas arquiteturas de
> dados. No final dos anos 1980, surgiu o Data Warehouse como a primeira grande solução
> corporativa para consolidar dados operacionais e externos. Nessa época, o foco era reunir
> informações, tratá‑las (via ETL) e carregá‑las em um repositório central. Os dados eram
> organizados em Data Marts por área de negócio e usados principalmente em relatórios e em
> ferramentas de Business Intelligence (BI) para análises históricas e gerenciais.
> Por volta de 2011, com o aumento do volume, variedade e velocidade dos dados — dados não
> só estruturados, mas também semiestruturados e não estruturados (como logs, imagens,
> sensores, redes sociais) — apareceu o Data Lake. Essa arquitetura veio para permitir o
> armazenamento em formato bruto, com menor custo e maior flexibilidade, além de atender às
> CARACTERÍSTICA
> DATA WAREHOUSE
> DATA LAKE
> DATA LAKEHOUSE
> TIPO DE DADOS
> Estruturados
> Todos os tipos
> Todos os tipos
> ESQUEMA
> Definido antes
> (schema-on-write)
> Definido na leitura
> (schema-on-read)
> Pode ser definido na
> leitura ou na escrita
> TRANSAÇÕES ACID
> Sim
> Não
> Sim
> GOVERNANÇA
> Alta
> Baixa se não houver
> controle
> Alta
> SUPORTE A ML/IA
> Limitado
> Excelente
> Excelente
> USO POR BI
> (POWER BI /
> […]

### Q9 · #4002272811 · FGV Auditor de Controle Externo - Tecnologia da Informação (TCE PE) 2025 · sem resposta

*Tribunal de Contas do Estado de Pernambuco* · p. 118

Um Tribunal está implementando uma solução para gerenciar seu vasto acervo digital, que inclui milhões de documentos
digitalizados, gravações de áudio de sessões, vídeos de audiências e dados estruturados extraídos do sistema processual
eletrônico. Para viabilizar análises futuras complexas (como mineração de dados, inteligência artificial e cruzamento de
informações) e consultas avançadas, optou por armazenar inicialmente todos esses dados em um data lake.
A principal vantagem da escolha inicial pelo data lake reside no fato de que ele permite:

- **A)** armazenar dados brutos em seu formato original sem exigir esquemas rígidos pré-definidos, mantendo a flexibilidade para futuras transformações. ✅
- **B)** realizar automaticamente transformações complexas (ETL/ELT) e modelar os dados em tabelas altamente normalizadas, prontas para consulta analítica imediata.
- **C)** excluir de forma automatizada registros históricos considerados irrelevantes, reduzindo significativamente o volume total de dados armazenados e os custos associados. 17. Transformação de dados ETL, Business Intelligence e Data Warehouse
- **D)** converter automaticamente todos os dados brutos em relatórios e dashboards visuais prontos para consumo pelos operadores do direito, sem necessidade de processamento adicional.
- **E)** restringir o acesso aos usuários apenas a conjuntos de dados previamente filtrados, resumidos e aprovados pela governança, garantindo máxima segurança desde o início.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está correta.
> Correto. O data lake permite armazenar dados em seu formato original, sem esquemas rígidos, o que proporciona
> flexibilidade para futuras transformações e análises, essenciais para mineração de dados e inteligência artificial.
> Gabarito: Letra A
> A letra B está incorreta.
> Errado. Data lakes não realizam automaticamente transformações complexas nem modelam dados em tabelas
> normalizadas; essa é uma característica de data warehouses, que exigem esquemas definidos.
> A letra C está incorreta.
> Errado. Data lakes não excluem registros automaticamente; a gestão de dados históricos é feita manualmente ou por
> políticas de governança, e não é uma função intrínseca do data lake.
> A letra D está incorreta.
> Errado. Data lakes não convertem dados brutos em relatórios ou dashboards automaticamente; isso requer
> processamento adicional e ferramentas específicas de análise e visualização.
> A letra E está incorreta.
> Errado. Data lakes geralmente não restringem o acesso a dados filtrados; eles são projetados para armazenar dados
> brutos e podem ter permissões variadas, mas não garantem segurança máxima desde o início.

### Q21 · #4001730554 · FGV Auditor de Controle Externo - Área Administrativa - Especialidade Ciência de Dados (TCE PA) 2024 · sem resposta

*Tribunal de Contas do Estado do Pará* · p. 134

Associe os conceitos a seguir às respectivas características.
1. Data Lake
2. Data Mart
(  ) Surgiu como uma alternativa aos armazéns de dados tradicionais, permitindo o armazenamento de grandes volumes de
dados de qualquer tipo e tamanho.
(  ) São criados para tornar os dados mais facilmente acessíveis para geração de relatórios, além de fornecer um estágio
adicional de transformação além das tubulações ETL iniciais.
(  ) Tipo de armazenamento de dados frequentemente usado para suportar camadas de apresentação do ambiente de data
warehouse.
(  ) Fornece um local central de armazenamento para dados brutos, com o mínimo de transformação, se houver.
A associação correta, na ordem dada, é:

- **A)** 1 – 2 – 2 – 1. ✅
- **B)** 1 – 2 – 1 – 2.
- **C)** 2 – 2 – 1 – 1.
- **D)** 1 – 1 – 2 – 2.
- **E)** 2 – 1 – 1 – 2.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (1) Data Lake: é uma arquitetura de armazenamento que permite guardar grandes volumes de dados em seu formato
> bruto, estruturado ou não estruturado, com mínima ou nenhuma transformação. Costuma ser usado antes da
> aplicação de ETL, permitindo maior flexibilidade e escalabilidade.
> (2) Data Mart: são subconjuntos de um Data Warehouse, orientados a departamentos ou áreas específicas, com dados
> transformados e otimizados para consultas e geração de relatórios. Atuam como camada de apresentação e
> refinamento das informações.
> Dito isso, temos que: “Surgiu como uma alternativa aos armazéns de dados tradicionais...” → Data Lake (1); “São
> criados para tornar os dados mais facilmente acessíveis...” → Data Mart (2); “Tipo de armazenamento de dados
> frequentemente usado para suportar camadas de apresentação...” → Data Mart (2); e “Fornece um local central de
> armazenamento para dados brutos...” → Data Lake (1).
> Gabarito: Letra A

### Q32 · #4001677914 · FGV Analista - Tecnologia da Informação - Ciências de Dados - Perfil 7 (CVM) 2024 · sem resposta

*Comissão de Valores Mobiliários* · p. 146

As demandas de dados pelos analistas e cientistas de dados da CVM estão aumentando a cada dia. Para atendê-las com
agilidade, é necessário obter dados de diversas fontes heterogêneas no seu formato original para posterior seleção e
processamento sob demanda.
Para armazenar dados estruturados, não estruturados e semiestruturados, deve-se implementar um(a):

- **A)** Stage Area;
- **B)** Data Lake; ✅
- **C)** Data Mining;
- **D)** Data Warehouse;
- **E)** Operational Data Store.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado. Stage Area é uma área temporária para dados em processo de transformação, não é ideal para armazenar
> dados em seu formato original.
> A letra B está correta.
> Correto. Data Lake é uma solução que permite armazenar dados estruturados, não estruturados e semiestruturados em
> seu formato original, facilitando o acesso e processamento sob demanda.
> Gabarito: Letra B
> A letra C está incorreta.
> Errado. Data Mining refere-se ao processo de descobrir padrões em grandes conjuntos de dados, não ao
> armazenamento de dados em diferentes formatos.
> A letra D está incorreta.
> Errado. Data Warehouse é projetado para armazenar dados estruturados de forma organizada e otimizada para
> consultas, não para dados em formatos variados.
> A letra E está incorreta.
> Errado. Operational Data Store é utilizado para armazenar dados operacionais em tempo real, não é adequado para
> armazenar dados em formatos originais e variados.

### Q33 · #4001850120 · FGV Analista de Processamento (DATAPREV) 2024 · sem resposta

*Empresa de Tecnologia e Informações da Previdência Social* · p. 147

Uma loja online que está crescendo e coletando muitas informações sobre seus clientes: o que eles clicam, o que compram,
as avaliações que deixam nos produtos e até as mensagens que enviam. Para dar dicas de produtos cada vez melhores e
deixar a experiência de cada cliente mais personalizada, a loja decidiu criar um "grande depósito de dados" (Data Lake) para
guardar tudo isso. E a equipe de especialistas em dados planeja usar Inteligência Artificial e Machine Learning para desvendar
os segredos contidos nesse depósito.
Nesse caso, a grande vantagem de usar IA e ML junto com um Data Lake é

- **A)** acabar de vez com a necessidade de organizar os dados antes de analisá-los.
- **B)** analisar só as informações antigas, sem se preocupar com o que está acontecendo agora.
- **C)** usar apenas dados bem organizados em tabelas para treinar os sistemas de IA e ML.
- **D)** ter a liberdade de usar todos os tipos de dados, mesmo os "crus", para criar análises personalizadas e precisas. ✅
- **E)** obter resultados super rápidos em análises complicadas, sem precisar checar se os dados estão corretos. 17. Transformação de dados ETL, Business Intelligence e Data Warehouse

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado. A IA e o ML podem trabalhar com dados brutos, mas isso não elimina totalmente a necessidade de algum nível
> de organização e preparação dos dados para garantir a qualidade da análise;
> A letra B está incorreta.
> Errado. Um dos benefícios de integrar IA e ML com Data Lake é justamente a possibilidade de analisar dados em
> tempo real ou recentes, além dos históricos;
> A letra C está incorreta.
> Errado. Data Lakes permitem o uso de diversos formatos de dados, não apenas os estruturados em tabelas. Limitar-se
> a dados organizados reduz o potencial da solução;
> A letra D está correta.
> Errado. Data Lakes permitem o uso de diversos formatos de dados, não apenas os estruturados em tabelas. Limitar-se
> a dados organizados reduz o potencial da solução;
> Gabarito: Letra D
> A letra E está incorreta.
> Correto. A principal vantagem é poder aproveitar dados de diversas naturezas — estruturados, semiestruturados e não
> estruturados — diretamente do Data Lake para criar análises avançadas e personalizadas com IA e ML;

## OLAP e suas diferenças com OLTP (1)

### Q31 · #4001748925 · FGV Analista de Gestão Corporativa - Tecnologia da Informação - Soluções (EPE) 2024 · sem resposta

*Empresa de Pesquisa Energética* · p. 145

A produção e a disseminação de dados corporativos cresceram muito rapidamente, o que requer tecnologias de função
analítica adequadas ao volume de dados envolvidos, visando extrair informações úteis e viabilizar a criação de relatórios
analíticos.
As tecnologias descritas recebem, na literatura, o nome de

- **A)** Big Data.
- **B)** Data Warehouse.
- **C)** Map Reduce.
- **D)** Online Analytical Processing (OLAP). ✅
- **E)** Online Transaction Processing (OLTP).

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado. Big Data é o conceito relacionado ao volume, variedade e velocidade dos dados, mas não se refere
> especificamente à função analítica, e sim ao ecossistema de processamento de grandes dados. Não é o melhor termo
> no contexto da questão.
> A letra B está incorreta.
> Errado. Data Warehouse é uma infraestrutura de armazenamento de dados integrados e históricos, usada para suportar
> decisões. Embora seja parte do contexto, não é uma "tecnologia de função analítica" em si, e sim a base que as
> tecnologias analíticas utilizam.
> A letra C está incorreta.
> Errado. É um modelo de programação criado pelo Google para processar e gerar grandes volumes de dados em
> paralelo. Embora utilizado no universo do Big Data, não está diretamente ligado à geração de relatórios analíticos,
> como sugere o enunciado.
> A letra D está correta.
> Correto. OLAP é justamente a tecnologia voltada à análise multidimensional de dados, permitindo consultas analíticas
> complexas e geração de relatórios em Data Warehouses. É ideal para transformar grandes volumes de dados em
> informações úteis para a tomada de decisão.
> Gabarito: Letra D
> A letra E está incorreta.
> Errado. OLTP refere-se a sistemas transacionais operacionais, que realizam muitas transações simples e rápidas (como
> sistemas bancários ou de vendas). Não é voltado à análise de dados, mas sim ao processamento operacional.

## Mapa de headings

Lido pelo simulado-banco, banco-questoes e bloco-banco (coluna Ref. TEC = #id da questão).

| # | Heading | Ref. TEC | Como |
| --- | --- | --- | --- |
| 1 | [[P2 - Fluência de Dados BD#Componentes, capacidades e práticas de BI]] | #4001165806 | página |
| 2 | [[P2 - Fluência de Dados BD#ETL × ELT e staging area]] | #4002559023 | página |
| 3 | [[P2 - Fluência de Dados BD#ETL × ELT e staging area]] | #4001574628 | página |
| 4 | [[P2 - Fluência de Dados BD#Tipos de DW e Data Mart, Kimball × Inmon]] | #4001445793 | página |
| 5 | [[P2 - Fluência de Dados BD#Tipos de DW e Data Mart, Kimball × Inmon]] | #4001946273 | página |
| 6 | [[P2 - Fluência de Dados BD#Data Lake, Lakehouse e Data Mesh]] | #4001730210 | página |
| 7 | [[P2 - Fluência de Dados BD#ETL × ELT e staging area]] | #4002131366 | página |
| 8 | [[P2 - Fluência de Dados BD#Componentes, capacidades e práticas de BI]] | #4001995531 | página |
| 9 | [[P2 - Fluência de Dados BD#Data Lake, Lakehouse e Data Mesh]] | #4002272811 | página |
| 10 | [[P2 - Fluência de Dados BD#Componentes, capacidades e práticas de BI]] | #4002131371 | página |
| 11 | [[P2 - Fluência de Dados BD#ETL × ELT e staging area]] | #4002154223 | página |
| 12 | [[P2 - Fluência de Dados BD#Tipos de DW e Data Mart, Kimball × Inmon]] | #4002128644 | página |
| 13 | [[P2 - Fluência de Dados BD#ETL × ELT e staging area]] | #4002272807 | página |
| 14 | [[P2 - Fluência de Dados BD#Tipos de DW e Data Mart, Kimball × Inmon]] | #4001507518 | página |
| 15 | [[P2 - Fluência de Dados BD#Tipos de DW e Data Mart, Kimball × Inmon]] | #4002020413 | página |
| 16 | [[P2 - Fluência de Dados BD#Tipos de DW e Data Mart, Kimball × Inmon]] | #4001584937 | página |
| 17 | [[P2 - Fluência de Dados BD#Tipos de DW e Data Mart, Kimball × Inmon]] | #4001580949 | página |
| 18 | [[P2 - Fluência de Dados BD#Tipos de DW e Data Mart, Kimball × Inmon]] | #4001593425 | página |
| 19 | [[P2 - Fluência de Dados BD#Componentes, capacidades e práticas de BI]] | #4001755468 | página |
| 20 | [[P2 - Fluência de Dados BD#Tipos de DW e Data Mart, Kimball × Inmon]] | #4001628517 | página |
| 21 | [[P2 - Fluência de Dados BD#Data Lake, Lakehouse e Data Mesh]] | #4001730554 | página |
| 22 | [[P2 - Fluência de Dados BD#Tipos de DW e Data Mart, Kimball × Inmon]] | #4001748839 | página |
| 23 | [[P2 - Fluência de Dados BD#Tipos de DW e Data Mart, Kimball × Inmon]] | #4001789717 | página |
| 24 | [[P2 - Fluência de Dados BD#Tipos de DW e Data Mart, Kimball × Inmon]] | #4001816549 | página |
| 25 | [[P2 - Fluência de Dados BD#ETL × ELT e staging area]] | #4001507629 | página |
| 26 | [[P2 - Fluência de Dados BD#ETL × ELT e staging area]] | #4001626823 | página |
| 27 | [[P2 - Fluência de Dados BD#ETL × ELT e staging area]] | #4001662294 | página |
| 28 | [[P2 - Fluência de Dados BD#ETL × ELT e staging area]] | #4001747986 | página |
| 29 | [[P2 - Fluência de Dados BD#ETL × ELT e staging area]] | #4001849504 | página |
| 30 | [[P2 - Fluência de Dados BD#ETL × ELT e staging area]] | #4001849513 | página |
| 31 | [[P2 - Fluência de Dados BD#- OLAP e suas diferenças com OLTP]] | #4001748925 | página |
| 32 | [[P2 - Fluência de Dados BD#Data Lake, Lakehouse e Data Mesh]] | #4001677914 | página |
| 33 | [[P2 - Fluência de Dados BD#Data Lake, Lakehouse e Data Mesh]] | #4001850120 | página |
| 34 | [[P2 - Fluência de Dados BD#Componentes, capacidades e práticas de BI]] | #4001789715 | página |
| 35 | [[P2 - Fluência de Dados BD#Componentes, capacidades e práticas de BI]] | #4001850119 | página |
| 36 | [[P2 - Fluência de Dados BD#Componentes, capacidades e práticas de BI]] | #4001849506 | página |
| 37 | [[P2 - Fluência de Dados BD#Componentes, capacidades e práticas de BI]] | #4001892974 | página |
| 38 | [[P2 - Fluência de Dados BD#Componentes, capacidades e práticas de BI]] | #4001728407 | página |
| 39 | [[P2 - Fluência de Dados BD#Componentes, capacidades e práticas de BI]] | #4001507631 | página |
| 40 | [[P2 - Fluência de Dados BD#Componentes, capacidades e práticas de BI]] | #4001851050 | página |
| 41 | [[P2 - Fluência de Dados BD#Componentes, capacidades e práticas de BI]] | #4001851024 | página |
| 42 | [[P2 - Fluência de Dados BD#Tipos de DW e Data Mart, Kimball × Inmon]] | #4001677906 | página |
| 43 | [[P2 - Fluência de Dados BD#Componentes, capacidades e práticas de BI]] | #4001335492 | página |
| 44 | [[P2 - Fluência de Dados BD#Tipos de DW e Data Mart, Kimball × Inmon]] | #4001445795 | página |
| 45 | [[P2 - Fluência de Dados BD#Tipos de DW e Data Mart, Kimball × Inmon]] | #4001385876 | página |
| 46 | [[P2 - Fluência de Dados BD#Tipos de DW e Data Mart, Kimball × Inmon]] | #4001379311 | página |
| 47 | [[P2 - Fluência de Dados BD#ETL × ELT e staging area]] | #4001887804 | página |
| 48 | [[P2 - Fluência de Dados BD#ETL × ELT e staging area]] | #4001424438 | página |
| 49 | [[P2 - Fluência de Dados BD#Tipos de DW e Data Mart, Kimball × Inmon]] | #4001445791 | página |
| 50 | [[P2 - Fluência de Dados BD#Tipos de DW e Data Mart, Kimball × Inmon]] | #4001379427 | página |
| 51 | [[P2 - Fluência de Dados BD#ETL × ELT e staging area]] | #4001425915 | página |
| 52 | [[P2 - Fluência de Dados BD#ETL × ELT e staging area]] | #4001069096 | página |
| 53 | [[P2 - Fluência de Dados BD#ETL × ELT e staging area]] | #4001037700 | página |
| 54 | [[P2 - Fluência de Dados BD#Componentes, capacidades e práticas de BI]] | #4001270899 | página |
| 55 | [[P2 - Fluência de Dados BD#ETL × ELT e staging area]] | #4001271895 | página |
| 56 | [[P2 - Fluência de Dados BD#Tipos de DW e Data Mart, Kimball × Inmon]] | #1020224974 | página |
| 57 | [[P2 - Fluência de Dados BD#Tipos de DW e Data Mart, Kimball × Inmon]] | #62065835 | página |
