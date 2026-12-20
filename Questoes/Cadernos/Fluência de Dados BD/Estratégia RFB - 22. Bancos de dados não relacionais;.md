---
tipo: caderno-estrategia
data: 2026-12-20
idCaderno: 959826952
caderno: "Estratégia RFB · 22. Bancos de dados não relacionais;"
materia: Fluência de Dados BD
questoes: 36
banca: "FGV"
bancas: {"FGV": 36}
ano_min: 2014
ano_max: 2025
fiscal_pct: 8
fonte: "inbox/RFB/Fluencia-Dados/md/22. Bancos de dados não relacionais;.md"
pontos: "[[Questoes/Cadernos/Fluência de Dados BD/Estratégia RFB - 22. Bancos de dados não relacionais;]]"
---
# Caderno — Estratégia RFB · 22. Bancos de dados não relacionais;

Questões FGV do PDF do curso (`inbox/RFB/Fluencia-Dados/md/22. Bancos de dados não relacionais;.md`), gravadas por `PY/estrategia-caderno.py`. Não edite à mão: regerar sobrescreve. Gabarito do próprio PDF. O heading de cada questão está na tabela do fim (o /simulado e o /caderno só sorteiam as que estão nela; ⚠️ = depende de figura ou tem fórmula quebrada na extração, fora da tabela).

Questões: 36. No mapa de headings: 35.

## Os quatro modelos e quando usar cada um (19)

### Q1 · #7130107035 · FGV TCE-RR 2025 · sem resposta

*TCE-RR* · p. 73

NoSQL é uma abreviação de Not only SQL (não somente SQL),
termo cunhado para definir os novos modelos de armazenamento de dados, criados
para atender às necessidades de flexibilidade, disponibilidade, escalabilidade e
desempenho das aplicações inseridas no contexto de Big Data. Esses modelos são
classificados de acordo com a estrutura em que os dados são armazenados. Um deles,
especificamente, não considera conceitos como normalização de dados, criação de
joins e definição de esquemas rígidos. Ele armazena estruturas flexíveis que podem ser
obtidas por meio de dados semiestruturados, como os formatos XML e JSON. Cada
uma dessas estruturas armazenadas não contém necessariamente os mesmos
atributos, pois não é necessário definir um esquema. O modelo em questão é o

- **A)** orientado a documentos. ✅
- **B)** normalizado.
- **C)** orientado a grafos.
- **D)** orientado a chave-valor.
- **E)** orientado a colunas.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (a) Correto. O modelo orientado a documentos permite armazenar dados em formatos como
> JSON e XML, sem a necessidade de um esquema rígido, oferecendo flexibilidade e
> escalabilidade, características essenciais em ambientes de Big Data;
> (b) Errado. O modelo normalizado é caracterizado pela definição de esquemas rígidos e pela
> normalização dos dados, o que contrasta com a flexibilidade mencionada no enunciado;
> (c) Errado. O modelo orientado a grafos é utilizado para representar relações complexas entre
> dados, mas não se encaixa na descrição de armazenamento flexível e sem esquema rígido;
> (d) Errado. O modelo orientado a chave-valor é simples e eficiente para armazenar pares de
> chave e valor, mas não oferece a estrutura flexível de documentos como JSON ou XML;
> (e) Errado. O modelo orientado a colunas é otimizado para consultas analíticas e
> armazenamento de dados em colunas, mas também não se caracteriza pela flexibilidade de
> esquemas como o modelo orientado a documentos.

### Q2 · #7793204696 · FGV TCE-PE 2025 · sem resposta

*TCE-PE* · p. 73

Um Tribunal de Contas implementou um banco de dados
NoSQL orientado a grafos para mapear relações complexas entre entidades
(servidores, empresas, processos licitatórios). Essa escolha é tecnicamente justificada
pela capacidade intrínseca desse modelo de:

- **A)** garantir propriedades ACID completas em operações de escrita distribuída em larga escala.
- **B)** processar operações em massa de inserção de registros transacionais isolados sem relacionamentos.
- **C)** calcular estatísticas descritivas (média, desvio padrão) em atributos numéricos de nós não conectados.
- **D)** transformar automaticamente nós e arestas em esquemas relacionais normalizados para integração com SQL.
- **E)** executar travessias profundas e consultas de caminhos de forma eficiente, mesmo em grafos com múltiplas relações complexas. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Propriedades ACID são mais comuns em bancos de dados relacionais, enquanto
> bancos NoSQL, especialmente os orientados a grafos, priorizam escalabilidade e flexibilidade
> em detrimento de ACID completos.
> (b) Errado. Bancos de dados NoSQL orientados a grafos são projetados para lidar com
> relacionamentos complexos, não apenas para inserções isoladas sem conexões.
> (c) Errado. Estatísticas descritivas são mais adequadas a bancos de dados relacionais, enquanto
> bancos de dados orientados a grafos focam em relacionamentos e conexões entre entidades.
> (d) Errado. Bancos de dados orientados a grafos não transformam automaticamente nós e
> arestas em esquemas relacionais; eles mantêm uma estrutura de dados própria que não requer
> normalização.
> (e) Correto. A principal vantagem dos bancos de dados NoSQL orientados a grafos é a
> eficiência em executar travessias e consultas de caminhos, permitindo explorar relações
> complexas entre entidades de forma rápida e eficaz.

### Q3 · #7541771902 · FGV TCE-PE 2025 · sem resposta

*TCE-PE* · p. 74

Os principais modelos de bancos de dados NoSQL - chave-
valor, documento, colunar e grafo - são indicados para diferentes tipos de dados e
necessidades de aplicação. Nesse contexto, a equipe de TI do TCE-PE está avaliando
qual desses modelos é mais adequado para dois sistemas distintos que estão em fase
de planejamento.
Sistema 1: uma base de dados para armazenar perfis de servidores públicos e suas
informações funcionais (dados estruturados e semiestruturados, com variações entre os
cargos e históricos de alterações).
Sistema 2: uma aplicação para análise de relacionamentos entre empresas e servidores,
com foco em investigações de conflito de interesse, utilizando conexões como vínculos
societários, contratos, nomeações e relações familiares.
Nesse contexto, a combinação de modelos NoSQL mais apropriada para atender
eficientemente as necessidades dos sistemas 1 e 2 é, respectivamente,

- **A)** Colunar e Documento.
- **B)** Grafo e Colunar.
- **C)** Chave-valor e Documento.
- **D)** Colunar e Chave-valor.
- **E)** Documento e Grafo. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. O modelo colunar é mais adequado para dados estruturados, mas não atende bem a
> perfis com variações e informações semiestruturadas como no Sistema 1.
> (b) Errado. O modelo grafo é ideal para analisar relacionamentos, mas o modelo colunar não é
> o mais indicado para armazenar perfis de servidores, que exigem flexibilidade.
> (c) Errado. O modelo chave-valor é simples e não é adequado para dados estruturados e
> semiestruturados do Sistema 1, que requer um modelo mais flexível como o documento.
> (d) Errado. O modelo colunar é bom para dados estruturados, mas o modelo chave-valor não é
> adequado para o Sistema 1, que precisa de um modelo que suporte variações de dados.
> (e) Correto. O modelo documento é ideal para armazenar perfis de servidores com dados
> estruturados e semiestruturados, enquanto o modelo grafo é perfeito para analisar
> relacionamentos complexos no Sistema 2.

### Q4 · #7126564909 · FGV TCE-PE 2025 · sem resposta

*TCE-PE* · p. 75

O termo NoSQL, abreviação de “Not Only SQL” (não apenas
SQL), refere-se a uma classe de bancos de dados que abandonam o paradigma
relacional. Embora os bancos relacionais sejam excelentes em muitos casos, eles não
atendem todas as necessidades. À medida que os requisitos de dados e consultas
mudam, os bancos de dados relacionais podem falhar, levando à necessidade de
bancos de dados mais apropriados, como os NoSQL. Entre eles, há um tipo
especialmente indicado para situações com numerosas e complexas relações entre os
dados, sobretudo nas conexões muitos-para-muitos, em que sua modelagem se torna
mais intuitiva. Com base no relato, é correto afirmar que o tipo em questão é orientado
a:

- **A)** chave-valor.
- **B)** grafos. ✅
- **C)** documentos.
- **D)** colunas.
- **E)** séries temporais.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Bancos de dados chave-valor são simples e eficientes para armazenar pares de
> chave e valor, mas não são ideais para modelar relações complexas entre dados.
>
> (b) Correto. Bancos de dados orientados a grafos são projetados para lidar com relações
> complexas e conexões muitos-para-muitos, tornando a modelagem mais intuitiva e eficiente.
> (c) Errado. Bancos de dados de documentos são adequados para armazenar dados semi-
> estruturados, mas não são tão eficazes quanto os de grafos para modelar relações complexas.
> (d) Errado. Bancos de dados colunar são otimizados para consultas analíticas e grandes volumes
> de dados, mas não são focados em relações complexas entre dados.
> (e) Errado. Bancos de dados de séries temporais são especializados em armazenar dados que
> variam ao longo do tempo, não sendo a melhor escolha para modelar relações complexas.

### Q5 · #7695371269 · FGV TCE-RR 2025 · sem resposta

*TCE-RR* · p. 76

No contexto de Big Data, novas ferramentas e novos modelos
de armazenamento de dados foram criados para atender às necessidades de
flexibilidade, disponibilidade, escalabilidade e desempenho das aplicações, muitas
vezes sacrificando uma ou mais propriedades ACID.
Assinale a opção que apresenta, respectivamente, uma ferramenta que trata do modelo de
dados orientado a colunas e outra, do modelo orientado a documentos.

- **A)** Redis e Cassandra.
- **B)** Cassandra e MongoDB. ✅
- **C)** Redis e Neo4J.
- **D)** MongoDB e Spark.
- **E)** Neo4J e DynamoDB.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Redis é um banco de dados em memória, não orientado a colunas, e Cassandra é a
> ferramenta correta para esse modelo. Portanto, a combinação está incorreta.
> (b) Correto. Cassandra é um banco de dados orientado a colunas, ideal para Big Data, enquanto
> MongoDB é um banco de dados orientado a documentos, adequado para armazenar dados
> semi-estruturados.
> (c) Errado. Redis é um banco de dados em memória e não se encaixa no modelo orientado a
> colunas, enquanto Neo4J é um banco de dados orientado a grafos, não a documentos.
> (d) Errado. MongoDB é correto para o modelo orientado a documentos, mas Spark é uma
> ferramenta de processamento de dados, não um banco de dados.
> (e) Errado. Neo4J é um banco de dados orientado a grafos, não a documentos, e DynamoDB é
> um banco de dados NoSQL, mas não se encaixa na descrição de orientado a colunas.

### Q6 · #7239209328 · FGV DPE-RO 2025 · sem resposta

*DPE-RO* · p. 77

Os bancos de dados NoSQL oferecem diferentes modelos para
armazenamento e recuperação de dados, destacando-se principalmente os modelos
baseados em documentos, chave-valor e grafos. Cada modelo atende necessidades
específicas, dependendo da natureza e complexidade dos dados e das aplicações.
Uma das características do modelo NoSQL

- **A)** chave/valor (key/value) combina em uma chave multidimensional o valor (item de dado) e a marca de tempo (timestamp) de gravação do objeto.
- **B)** chave/valor (key/value) consiste na associação (item de dados) a uma ou mais chaves, o que permite, por sua vez, a rápida recuperação de um valor a partir de uma chave de busca.
- **C)** orientado a documentos é a especificação desses documentos como dados autoexplicativos, sendo possível apresentar diferentes atributos e tipos de dados. ✅
- **D)** orientado a documentos é possibilidade de implementação da escalabilidade vertical, pela expansão do sistema com a adição de novos nós em função do aumento do volume de dados.
- **E)** orientado a grafos rotulam tipos de entidades como vértices (nós), e tipos de relacionamentos como arestas, sendo os dados associados aos nós do grafo.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. O modelo chave/valor não combina uma chave multidimensional com um
> timestamp; ele associa uma chave única a um valor, sem a necessidade de marcação
> temporal.
> (b) Errado. O modelo chave/valor associa um único valor a uma única chave, não a várias
> chaves. Essa estrutura permite a recuperação rápida, mas não envolve múltiplas chaves para
> um único valor.
> (c) Correto. O modelo orientado a documentos permite que os documentos sejam
> autoexplicativos, apresentando diferentes atributos e tipos de dados, o que facilita a
> flexibilidade e a diversidade de informações armazenadas.
> (d) Errado. A escalabilidade vertical refere-se à adição de recursos a um único nó, enquanto o
> modelo orientado a documentos geralmente se beneficia da escalabilidade horizontal, que
> envolve a adição de novos nós.
> (e) Errado. O modelo orientado a grafos realmente rotula entidades como vértices e
> relacionamentos como arestas, mas a descrição não aborda a característica principal do
> modelo, que é a representação de relações complexas entre dados.

### Q7 · #7501512246 · FGV SEFAZ-RS 2025 · sem resposta

*SEFAZ-RS* · p. 77

Bancos de dados NoSQL são sistemas de gerenciamento de
dados projetados para armazenar e recuperar grandes volumes de dados com
flexibilidade e escalabilidade. Diferentemente dos bancos de dados relacionais (SQL),
que organizam dados em tabelas com linhas e colunas, os bancos NoSQL oferecem
modelos de dados mais flexíveis e distribuídos.
Com relação aos bancos de dados NoSQL, avalie se as afirmativas a seguir são
verdadeiras (V) ou falsas (F).

( ) Cassandra é orientado a grafos e totalmente compatível com as propriedades ACID que
garante consistência por meio de transações.
( ) Neo4j é orientado a família de colunas, em que a unidade básica de armazenamento de
dados é a coluna que consiste em um par de nome-valor em que o nome também se
comporta como uma chave.
( ) MongoDB, por ser orientado a documentos, é capaz de armazenar e recuperar
documentos que podem ser arquivos XML. JSON ou BSON, que são estruturas de dados na
forma de árvores hierárquicas e autodescritivas compostas por mapas, coleções e valores
escalares.

- **A)** V – F – F.
- **B)** V – V – F.
- **C)** V – F – V.
- **D)** F – V – F.
- **E)** F – F – V. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (I) Errado. Cassandra é um banco de dados orientado a colunas e não é totalmente compatível
> com ACID, priorizando a escalabilidade e a disponibilidade em vez da consistência estrita.
> (II) Errado. Neo4j é um banco de dados orientado a grafos, não a colunas. Ele utiliza nós e
> arestas para representar dados e suas relações, ao contrário do modelo de colunas.
> (III) Errado. MongoDB é um banco de dados orientado a documentos que suporta formatos
> como JSON e BSON, permitindo a estruturação de dados em forma de árvores hierárquicas e
> autodescritivas. No entanto, ele não armazena nem processa nativamente documentos XML.
> Por alguma razão, a banca examinadora considerou o terceiro item como correto; mas eu
> divirjo e acredito que caberia recurso na questão.

### Q9 · #7767773878 · FGV TCE-PA 2024 · sem resposta

*TCE-PA* · p. 80

Sobre banco de dado NoSQL orientado a grafos, avalie se as
afirmativas a seguir são verdadeiras (V) ou falsas (F).
I. Se compararmos com um banco de dados relacional, os nós de um grafo correspondem
às colunas de uma tabela.
II. As operações de junção nesse tipo de banco são frequentemente mais eficientes do que
em bancos de dados relacionais, pois utilizam chaves estrangeiras para realizar o
relacionamento entre os nós.
III. Diferentemente dos outros tipos de banco de dados NoSQL, bancos orientados a grafos
não são próprios para se trabalhar com um grande volume de dados.

- **A)** V – F – F.
- **B)** F – V – F.
- **C)** F – F – V.
- **D)** V – F – V.
- **E)** F – F – F. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (I) Errado. Os nós de um grafo correspondem às linhas de uma tabela, enquanto as colunas
> representam os atributos dos nós. Isso reflete a estrutura de dados em grafos, que é diferente
> da relacional.
>   (II) Errado. Bancos de dados orientados a grafos não utilizam chaves estrangeiras como os
> relacionais; eles são projetados para operações de junção mais eficientes, utilizando
> relacionamentos diretos entre nós.
> (III) Errado. Bancos de dados orientados a grafos são, na verdade, adequados para trabalhar com
> grandes volumes de dados, especialmente quando as relações entre os dados são complexas e
> interconectadas.

### Q10 · #7070724028 · FGV TJ-MT 2024 · sem resposta

*TJ-MT* · p. 81

Os bancos de dados NoSQL são uma categoria de sistemas de
gerenciamento de banco de dados (SGBD) projetados para lidar com dados não
estruturados ou semiestruturados, ou seja, dados que não seguem um modelo de
esquema rígido como o relacional (SQL). O termo NoSQL (que originalmente significava
“sem SQL”) evoluiu para se referir a “Not Only SQL”, destacando a flexibilidade dessas
bases de dados em relação aos modelos tradicionais. No contexto dos bancos de
dados NoSQL, bancos de dados do tipo documento

- **A)** armazenam dados em tabelas estruturadas, com linhas e colunas, semelhantes aos bancos de dados relacionais.
- **B)** utilizam um modelo de grafos para representar e armazenar dados complexos, como relações entre entidades.
- **C)** são projetados para garantir transações ACID em todos os casos, oferecendo suporte a operações complexas de leitura e escrita.
- **D)** armazenam dados em um modelo de chave-valor, onde cada chave corresponde a um valor específico.
- **E)** armazenam dados em formato JSON, BSON ou XML, permitindo flexibilidade para armazenar diferentes tipos de informações em um único documento. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Bancos de dados do tipo documento não utilizam tabelas estruturadas, mas sim
> documentos que podem conter dados em formatos variados, como JSON ou XML, o que difere
> dos bancos relacionais.
> (b) Errado. O modelo de grafos é característico de bancos de dados de grafos, não de bancos
> de dados do tipo documento, que focam na estrutura de documentos.
> (c) Errado. Embora alguns bancos de dados NoSQL possam oferecer suporte a transações
> ACID, não é uma característica garantida em todos os casos, ao contrário dos bancos de dados
> relacionais.
> (d) Errado. Bancos de dados do tipo chave-valor armazenam dados em pares de chave e valor,
> enquanto os bancos de dados do tipo documento armazenam dados em documentos
> estruturados, como JSON.
> (e) Correto. Bancos de dados do tipo documento armazenam dados em formatos como JSON,
> BSON ou XML, permitindo flexibilidade na estrutura dos dados e a capacidade de armazenar
> diferentes tipos de informações em um único documento.

### Q11 · #7663879199 · FGV TCE-PA 2024 · sem resposta

*TCE-PA* · p. 81

Com relação aos bancos de dados NoSQL orientados a
documentos, avalie se as afirmativas a seguir são verdadeiras (V) ou falsas (F).
( ) Utilizam um modelo de dados flexível, e permitem o armazenado de dados em formatos
como JSON e BSON.

( ) São comumente mais escaláveis verticalmente do que bancos de dados relacionais,
permitindo dessa forma a distribuição de dados entre múltiplos servidores.
( ) Nesse tipo de banco de dados, a normalização dos dados é frequentemente utilizada
para melhorar a consistência dos dados e evitar redundância.

- **A)** V – V – F.
- **B)** V – V – V.
- **C)** V – F – F. ✅
- **D)** F – F – V.
- **E)** F – V – F.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (I) Correto. Os bancos de dados NoSQL orientados a documentos realmente utilizam um
> modelo de dados flexível, permitindo armazenar dados em formatos como JSON e BSON, o
> que facilita a manipulação de dados não estruturados.
> (II) Correto. Esses bancos de dados são frequentemente mais escaláveis horizontalmente,
> permitindo a distribuição de dados entre múltiplos servidores, ao contrário dos bancos
> relacionais que geralmente escalam verticalmente.
> (III) Errado. A normalização não é uma prática comum em bancos de dados NoSQL orientados
> a documentos, pois eles priorizam a desnormalização para melhorar a performance e a
> flexibilidade, evitando a consistência rígida dos dados.

### Q13 · #7457185539 · FGV Prefeitura de Macaé - RJ 2024 · sem resposta

*Prefeitura de Macaé - RJ* · p. 83

NoSQL é um termo que se refere a um grupo
de sistemas de gerenciamento de banco de dados que não utilizam o modelo
tradicional de tabelas relacionais e SQL (Structured Query Language). O objetivo dos
bancos de dados NoSQL é proporcionar maior flexibilidade, escalabilidade e
desempenho para certos tipos de aplicativos e cargas de trabalho que são
desafiadores para bancos de dados relacionais tradicionais. Dos tipos de Sistemas de
Gerenciamento de Banco de Dados NoSQL elencados a seguir, o mais adequado para
armazenar e consultar dados que possuem relações hierárquicas e estruturadas em
forma de documentos complexos é o Banco de Dados

- **A)** Orientado a Grafos.
- **B)** de Coluna.
- **C)** Chave-Valor.
- **D)** Documental. ✅
- **E)** de Séries Temporais.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Bancos de dados orientados a grafos são ideais para representar relações complexas
> entre dados, mas não são focados em documentos hierárquicos.
> (b) Errado. Bancos de dados de coluna são otimizados para consultas em grandes volumes de
> dados, mas não são projetados para armazenar documentos complexos com hierarquias.
> (c) Errado. Bancos de dados chave-valor são simples e eficientes para armazenar pares de
> chave e valor, mas não suportam a estruturação complexa de documentos hierárquicos.
>
> (d) Correto. Bancos de dados documentais são projetados para armazenar dados em formato de
> documentos, permitindo a representação de estruturas hierárquicas e complexas, ideal para o
> cenário descrito.
> (e) Errado. Bancos de dados de séries temporais são especializados em armazenar dados que
> variam ao longo do tempo, não sendo adequados para a estruturação de documentos
> complexos.

### Q14 · #7208214772 · FGV TRF - 1ª REGIÃO 2024 · sem resposta

*TRF - 1ª REGIÃO* · p. 84

O Departamento de Desenvolvimento de Sistemas do
TRF-1 automatizou seus processos de negócio utilizando bancos de dados em que era
necessário definir o esquema a priori. Com isso, as evoluções do sistema se tornaram
custosas. Para contornar esse problema, o Departamento está projetando a evolução
dos seus sistemas para utilizar um banco de dados que permita a definição do
esquema a posteriori conforme o dado chega, independentemente da sua estrutura.
Para isso, o Departamento deve incluir no Planejamento de TI a aquisição de um banco
de dados:

- **A)** OLAP;
- **B)** Relacional;
- **C)** Indexado;
- **D)** Matricial;
- **E)** Orientado a grafo. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Bancos de dados OLAP são otimizados para análise de dados e relatórios, mas não
> são projetados para permitir a definição de esquema a posteriori, como requerido na questão.
> (b) Errado. Bancos de dados relacionais exigem a definição do esquema a priori, o que contraria
> a necessidade de evolução dinâmica mencionada no enunciado.
> (c) Errado. Bancos de dados indexados melhoram a performance de busca, mas não se referem
> a um modelo que permita a definição de esquema a posteriori.
> (d) Errado. Bancos de dados matriciais são utilizados para representar dados em formato de
> matriz, mas não atendem à flexibilidade de esquema que a questão requer.
> (e) Correto. Bancos de dados orientados a grafo permitem a definição de esquema a posteriori,
> adaptando-se à estrutura dos dados conforme eles chegam, o que é ideal para a evolução dos
> sistemas do TRF-1.

### Q15 · #7288975233 · FGV CVM 2024 · sem resposta

*CVM* · p. 85

A aplicação JUNTAWeb usa um banco de dados NoSQL para
armazenar as relações entre documentos de interesse, tais como: legislações federais
e estaduais, normas de comitês internacionais, normas internas e procedimentos de
nível operacional, juntamente com seus conjuntos de metadados. O JUNTAWeb
possibilita que seus usuários tenham ampla rastreabilidade do ciclo de vida e das
relações entre os documentos de interesse. Considerando a necessidade de
rastreabilidade entre os documentos de interesse, a estrutura do banco de dados
NoSQL, aderente à demanda, deve estar baseada em:

- **A)** conjuntos de links organizados em esquemas semânticos de modo estruturado;
- **B)** células agrupadas em colunas organizadas por tipo de documento;
- **C)** associações de dados das coleções a registros identificados com chaves exclusivas;
- **D)** matrizes associativas utilizadas como um banco de dados semiestruturado na qual uma chave individual é vinculada a um valor em uma coleção;
- **E)** modelos que não tenham esquema mas que possibilitem que as associações sejam armazenadas direta e explicitamente na base de dados. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Conjuntos de links organizados em esquemas semânticos não são a base ideal para
> um banco de dados NoSQL, que prioriza flexibilidade e escalabilidade em suas estruturas de
> dados.
> (b) Errado. Células agrupadas em colunas são características de bancos de dados do tipo
> coluna, que não se aplicam diretamente ao contexto de rastreabilidade em NoSQL, onde a
> flexibilidade é crucial.
> (c) Errado. Associações de dados com chaves exclusivas são comuns em bancos de dados
> relacionais, mas NoSQL permite estruturas mais flexíveis e não necessariamente baseadas em
> chaves exclusivas.
> (d) Errado. Matrizes associativas são mais comuns em bancos de dados semiestruturados, mas
> não capturam a flexibilidade e a natureza não esquemática que um banco de dados NoSQL
> oferece.
> (e) Correto. Modelos que não têm esquema permitem armazenar associações de forma flexível
> e explícita, atendendo à necessidade de rastreabilidade entre documentos em um banco de
> dados NoSQL.

### Q16 · #7418482163 · FGV Prefeitura de BH 2024 · sem resposta

*Prefeitura de BH* · p. 85

Considere as propriedades dos bancos de dados
NoSQL do tipo orientado a grafos, e assinale (V) para a afirmativa verdadeira e (F) para
a falsa.
( ) As manipulações de dados são expressas como transformações em grafos ou operações
que abordam diretamente propriedades típicas de grafos (por exemplo, caminhos,
adjacência, subgrafos e conexões).

( ) Este tipo de banco de dados não suporta a verificação de restrições de integridade para
garantir a consistência dos dados. A definição de consistência está diretamente
relacionada às estruturas do grafo (por exemplo, nós, tipos de arestas, domínios de
atributos e integridade referencial das arestas).
( ) Diferentemente dos bancos de dados relacionais e dos NoSQL do tipo chave-valor, os
bancos de dados orientados a grafos não precisam de índices para garantir um acesso
rápido e direto aos nós e as arestas.

- **A)** V – V – F.
- **B)** V – F – F. ✅
- **C)** F – V – F.
- **D)** F – F – V.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (V) Bancos de dados orientados a grafos operam com base em estruturas típicas de grafos,
> como nós, arestas, caminhos e conexões. As consultas e manipulações são feitas usando
> operações que refletem essas estruturas.
> (F) Esses bancos suportam sim restrições de integridade. A consistência é mantida com base na
> estrutura dos grafos, incluindo integridade referencial entre nós e arestas.
> (F) Apesar de acessos diretos serem facilitados pelas conexões entre nós e arestas, índices
> ainda são importantes, especialmente para acelerar buscas por propriedades específicas dos
> nós ou relacionamentos.

### Q17 · #7032249958 · FGV Prefeitura de BH 2024 · sem resposta

*Prefeitura de BH* · p. 86

Considerando as propriedades dos bancos de dados
NoSQL do tipo orientados a documentos, analise as afirmativas a seguir.
I. No primeiro nível, os documentos possuem estrutura interna própria, porém o termo
documento é totalmente apropriado uma vez que, explicitamente, não podem ser arquivos
multimídia ou outros tipos não estruturados. No segundo nível, documentos são
armazenados em uma espécie de chave-valor. Para cada chave (ID do documento), um
registro pode ser armazenado como valor, sendo que esses registros são chamados de
documentos.
II. Os documentos armazenados são completamente livres de esquemas, ou seja, não há
necessidade de definir um esquema antes de inserir estruturas de dados. A
responsabilidade é, portanto, transferida ao usuário ou ao aplicativo de processamento.
III. Os documentos contêm estruturas de dados na forma de pares atributo-valor
recursivamente aninhados sem integridade referencial; essas estruturas de dados são livres
de esquema, ou seja, atributos arbitrários podem ser usados em cada documento sem
definir primeiro um esquema.
Está correto o que se afirma em

- **A)** I apenas.
- **B)** III apenas.
- **C)** I e II, apenas.
- **D)** II e III, apenas. ✅

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (F) O termo “documento” não está limitado a dados estruturados. Bancos de dados orientados a
> documentos (como MongoDB) podem armazenar multimídia e outros tipos via documentos
> com metadados. Além disso, a estrutura não é exatamente “chave-valor” no segundo nível, mas
> sim uma coleção de documentos com identificadores únicos.
> (V) Uma das principais características desses bancos é o esquema flexível (schema-less),
> permitindo que documentos diferentes na mesma coleção tenham estruturas distintas. A
> responsabilidade pela estrutura e validação fica a cargo do aplicativo.
> (V) Os documentos usam estruturas como objetos aninhados e pares atributo-valor, sem a
> exigência de integridade referencial como nos bancos relacionais. Cada documento pode
> conter atributos variados sem necessidade de definição prévia de esquema.

### Q24 · #7955576551 · FGV TJ-SE 2023 · sem resposta

*TJ-SE* · p. 91

O analista Luca, do Setor de Inovação do TJSE, está propondo a
criação de um ambiente para armazenar dados que não se sabe, a priori, qual é a sua
estrutura, ou seja, um banco de dados schemaless. Então, Luca solicitou ao Setor de
Infraestrutura a disponibilização de um banco de dados em que as entidades são
armazenadas em nós e os relacionamentos entre essas entidades são armazenados em
vértices. Para atender a demanda de Luca, o Setor de Infraestrutura deverá
disponibilizar um banco de dados:

- **A)** Grafo; ✅
- **B)** Colunar;
- **C)** Chave-valor;
- **D)** Multidimensional;
- **E)** Orientado a documento.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (a) Correto. O banco de dados em que as entidades são armazenadas em nós e os
> relacionamentos em vértices é um banco de dados de grafos, ideal para dados sem estrutura
>
> definida e com relações complexas.
> (b) Errado. O banco de dados colunar é otimizado para consultas analíticas e armazena dados
> em colunas, não em nós e vértices, sendo inadequado para o cenário descrito.
> (c) Errado. O banco de dados chave-valor é simples e armazena dados em pares, não
> permitindo a modelagem de relacionamentos complexos como um grafo.
> (d) Errado. O banco de dados multidimensional é utilizado para análise de dados em várias
> dimensões, sendo mais adequado para OLAP, não para o armazenamento de dados
> schemaless.
> (e) Errado. O banco de dados orientado a documentos armazena dados em documentos sem
> estrutura fixa, mas não utiliza a modelagem de nós e vértices como um banco de dados de
> grafos.

### Q25 · #7745176191 · FGV RFB 2023 · sem resposta

*RFB* · p. 92

Bancos de dados NoSQL são usualmente divididos em categorias
de store. Assinale a opção que apresenta o tipo de store que privilegia velocidade,
capacidade de leitura e escrita e estruturas de dados flexíveis, sem a necessidade de
esquemas estabelecidos previamente.

- **A)** Document.
- **B)** Key Value. ✅
- **C)** Wide-Column.
- **D)** Graph.
- **E)** Full Text.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Document store foca em documentos (JSON/BSON) e consultas por campos; pode
> ser flexível, mas não é o tipo mais associado ao máximo desempenho simples de leitura/escrita.
> (b) Correto. Key-Value privilegia alta velocidade e grande throughput de leitura/escrita, com
> estrutura flexível e sem esquema prévio, acessando dados por chave.
> (c) Errado. Wide-Column organiza dados em famílias de colunas e costuma exigir modelagem
> voltada ao padrão de acesso, não sendo o exemplo clássico de store “sem esquema” e simples
> como key-value.
> (d) Errado. Graph store é voltado a relacionamentos e travessias (nós/arestas), priorizando
> consultas de grafos, não o acesso direto ultrarrápido por chave.
> (e) Errado. Full Text é especializado em indexação e busca textual (relevância, stemming, etc),
> não em operações genéricas de leitura/escrita de alta velocidade sem esquema.

### Q28 · #7369714143 · FGV TJ RN 2023 · sem resposta

*TJ RN* · p. 94

Observe a estrutura do dataset ilustrado a seguir.

Para armazenar o dataset ilustrado, é necessário utilizar o banco de dados NoSQL:

- **A)** grafo; ✅
- **B)** colunar;
- **C)** chave-valor;
- **D)** criptografado;
- **E)** orientado a documento.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> A imagem apresenta um grafo direcionado, com nós numerados (1 a 6) e arestas identificadas
> por letras (a a h), representando conexões entre os nós. Esse tipo de estrutura, com foco em
> relacionamentos explícitos entre entidades, é típico de modelagens armazenadas em bancos de
> dados NoSQL do tipo grafo, como o Neo4j, ideais para dados com conexões complexas.
> (a) Correto. Bancos de grafos são indicados para armazenar estruturas como a ilustrada, com
> nós e arestas rotuladas;
> (b) Errado. Bancos colunares são otimizados para leitura analítica de grandes volumes de dados
> tabulares, não para relações entre entidades;
> (c) Errado. Chave-valor é um modelo simples, sem suporte nativo a relacionamentos entre
> elementos;
> (d) Errado. Criptografado não é um tipo de banco NoSQL, mas uma característica de
> segurança;
> (e) Errado. Bancos orientados a documentos armazenam dados sem estrutura de grafo explícita.

### Q29 · #7756742986 · FGV BBTS 2023 · sem resposta

*BBTS* · p. 95

Considere a estrutura de dados a seguir.
{
titulo: "Votação no Congresso",
corpo: "A votação foi realizada em São Paulo.",

categoria: "Notícias",
vistas: 200,
assuntos: ["lei", "impostos"],
data: 12/05/2023
}
Na categorização pertinente aos bancos de dados da classe NoSQL, esse tipo de arranjo
das informações é considerado

- **A)** um documento. ✅
- **B)** um grafo.
- **C)** um par chave/valor.
- **D)** uma hash table.
- **E)** uma tabela.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (a) Correto. A estrutura apresentada é um registro auto contido com campos e valores (inclui
> array em “assuntos”), típico de bancos NoSQL orientados a documentos (ex.: JSON/BSON).
> (b) Errado. Em grafos, o foco é em nós e arestas (relações), o que não aparece nesse arranjo.
> (c) Errado. Par chave/valor costuma armazenar um valor único associado a uma chave, sem
> estrutura rica de campos internos como a exibida.
> (d) Errado. Hash table é uma estrutura de dados em memória; a questão pede a categorização
> NoSQL do arranjo, que é de documento.
> (e) Errado. Tabela remete ao modelo relacional (linhas/colunas) e não a um documento com
> campos flexíveis e aninhamento.

## Distribuição e níveis de consistência (3)

### Q8 · #7832833151 · FGV Prefeitura de SJC 2024 · sem resposta

*Prefeitura de SJC* · p. 79

Com relação aos sistemas de bancos de dados
NoSQL, avalie as afirmativas a seguir.
I. Estão sujeitos a uma arquitetura de armazenamento de dados massivamente distribuída.
Os dados são armazenados em estruturas tabulares diferenciadas, dependendo do tipo de
banco de dados.
II. Os sistemas podem ser do tipo chave-valor, orientados a documentos, relacionais ou
baseados em grafos e para garantir alta disponibilidade e protegerem- contra falhas os
bancos de dados NoSQL adotam diferentes conceitos de replicação de dados.
III. Nas redes de computadores massivamente distribuídas, conceitos de consistência
diferenciados também são suportados pelos sistemas de bancos de dados NoSQL. Por
exemplo, consistência forte significa que o sistema garante consistência de dados em
todos os momentos. Consistência fraca significa que mudanças ocorridas em nós
replicados são toleradas com atraso e podem levar a inconsistências de curto prazo.
Está correto apenas o que se afirma em

- **A)** I e II.
- **B)** I e III.
- **C)** II e III.
- **D)** III. ✅
- **E)** II.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (I) Errado. NoSQL costuma operar de forma distribuída, mas não se caracteriza por “estruturas
> tabulares”; os modelos típicos são chave‑valor, documentos, colunar e grafos, não tabelas como
> no relacional.
> (II) Errado. A classificação inclui chave‑valor, documentos e grafos, porém “relacionais” não é
> categoria de NoSQL; embora haja replicação para disponibilidade, o item mistura tipologias e
> compromete a assertiva.
> (III) Correto. NoSQL em ambientes distribuídos suporta diferentes níveis de consistência: forte
> busca manter leitura/escrita coerentes, e fraca/eventual admite atrasos de replicação, podendo
> gerar inconsistências temporárias.

### Q21 · #7228369541 · FGV DATAPREV 2024 · sem resposta

*DATAPREV* · p. 89

Um dos conceitos associados a coleções de objetos de
dados e/ou arquivos de sistemas de bancos de dados NoSQL é o de sharding. Nesse
contexto, uma das características de sharding refere-se

- **A)** ao armazenamento de múltiplos itens com timestamps.
- **B)** à conciliação de gravação em operações conflitantes.
- **C)** a não exigência de um esquema prévio de dados.
- **D)** a oferta de uma linguagem de consulta menos poderosa.
- **E)** ao particionamento horizontal dos dados entre nós do sistema. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Timestamps se relacionam a versionamento/registro temporal (ex.: séries temporais),
> não ao mecanismo de distribuição de dados entre servidores.
> (b) Errado. Conciliação de gravações conflitantes trata de consistência/replicação e resolução
> de conflitos, não de divisão do conjunto de dados.
> (c) Errado. Ausência de esquema prévio é característica de modelos schema-less,
> independente de como os dados são particionados.
> (d) Errado. Linguagem de consulta menos poderosa pode ocorrer em alguns NoSQL, mas não
> define sharding.
>
> (e) Correto. Sharding é o particionamento horizontal: divide os dados em “shards” e os distribui
> entre nós para escalar armazenamento e desempenho.

### Q30 · #7572454388 · FGV CAM DEP 2023 · sem resposta

*CAM DEP* · p. 96

Uma das características da utilização de bancos de dados
NoSQL é a escalabilidade horizontal, oferecida por meio da fragmentação entre
servidores (nós). Nesse cenário de distribuição, contudo, é importante analisar os
modelos de coerência (consistency) oferecidos em cada implementação. Assinale a
premissa fundamental do nível de coerência forte em um cenário de particionamento
de dados em um network.

- **A)** Toda operação de read recebe o valor mais recentemente gravado no network, ou um erro. ✅
- **B)** Toda operação de read recebe o valor mais recentemente gravado no nó de origem da requisição.
- **C)** Toda operação de read recebe o valor mais recentemente gravado no nó central do network.
- **D)** Toda operação de write é disseminada para todos os nós do network.
- **E)** Toda operação de write é replicada no nó central do network.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (a) Correto. Coerência forte exige que toda leitura retorne o dado mais recente confirmado no
> sistema distribuído; se isso não for possível (ex.: partição/falha), a operação deve falhar/retornar
> erro.
> (b) Errado. Restringir ao “nó de origem” pode devolver valor desatualizado em relação ao
> estado global, o que não atende à premissa de leitura do último write no network.
> (c) Errado. Coerência forte não depende de “nó central”; o requisito é o valor mais recente no
> sistema, independentemente de centralização.
> (d) Errado. Disseminar writes a todos os nós é estratégia de replicação, mas não define, por si
> só, a garantia de que reads sempre verão o último valor ou erro.
> (e) Errado. Replicar em “nó central” descreve uma arquitetura específica e não a premissa
> fundamental de coerência forte, que é a leitura do valor mais recente no network (ou erro).

## Orientação a agregados (1)

### Q12 · #7078913269 · FGV Prefeitura de Macaé - RJ 2024 · sem resposta

*Prefeitura de Macaé - RJ* · p. 82

No contexto de bancos de dados NoSQL,
assinale a opção que descreve corretamente o conceito de "orientação a agregados" e
sua importância.

- **A)** Orientação a agregados refere-se à técnica de normalizar dados em várias tabelas pequenas para evitar redundâncias e melhorar a consistência dos dados.
- **B)** Orientação a agregados é um conceito exclusivo de bancos de dados relacionais, onde os dados são agrupados em índices para acelerar as consultas.
- **C)** Orientação a agregados significa que os dados são agrupados em documentos ou coleções autossuficientes, otimizando o acesso e a manipulação de dados relacionados em um único local. ✅
- **D)** Orientação a agregados implica que os dados são particionados automaticamente em diferentes servidores para melhorar o desempenho de leitura e escrita.
- **E)** Orientação a agregados refere-se à criação de visualizações agregadas para sumarizar grandes volumes de dados e melhorar o desempenho das consultas.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. A normalização é uma prática comum em bancos de dados relacionais, não em
> NoSQL, onde a redundância é muitas vezes aceita para otimizar a performance e a
> flexibilidade.
> (b) Errado. A orientação a agregados é um conceito de bancos de dados NoSQL, não
> relacionais, e não se limita a agrupamentos em índices, mas sim a documentos
> autossuficientes.
> (c) Correto. A orientação a agregados permite que dados relacionados sejam armazenados
> juntos em documentos ou coleções, facilitando o acesso e a manipulação, o que é fundamental
> em bancos de dados NoSQL.
> (d) Errado. A partição de dados em servidores é uma técnica de escalabilidade, mas não define
> a orientação a agregados, que se concentra na estrutura de armazenamento dos dados.
> (e) Errado. A criação de visualizações agregadas é uma técnica de análise de dados, mas não se
> relaciona diretamente com a orientação a agregados em bancos de dados NoSQL

## ACID × BASE e teorema CAP (5)

### Q18 · #7052161975 · FGV ALESC 2024 · sem resposta

*ALESC* · p. 87

Atualmente existem diferentes tipos de implementação de
bancos de dados NoSQL, diversas implementações adotam a propriedade de
consistência relaxada presente no teorema CAP. As demais propriedades do teorema
CAP são

- **A)** disponibilidade e tolerância a partições. ✅
- **B)** desempenho e tolerância a falhas.
- **C)** atomicidade e particionamento.
- **D)** amplitude e particionamento.
- **E)** atomicidade e persistência.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (a) Correto. No teorema CAP, além de Consistência (mesmo que relaxada), as outras duas
> propriedades são Disponibilidade (responder às requisições) e Tolerância a Partições (operar
> mesmo com falhas/rupturas na rede).
> (b) Errado. Desempenho e tolerância a falhas não compõem o trio do CAP, que trata de
> consistência, disponibilidade e partições.
>
> (c) Errado. Atomicidade é conceito de ACID; particionamento até se relaciona ao tema, mas
> não substitui disponibilidade/tolerância a partições como propriedades do CAP.
> (d) Errado. “Amplitude” não é propriedade do CAP; o teorema se limita a consistência,
> disponibilidade e tolerância a partições.
> (e) Errado. Atomicidade e persistência são de ACID, não do CAP, que foca no trade-off entre
> consistência, disponibilidade e partições.

### Q26 · #7732731543 · FGV Auditor Fiscal da Receita Federal do Brasil 2023 · sem resposta

*Auditor Fiscal da Receita Federal do Brasil* · p. 93

No âmbito de bancos dados,
especialmente NoSQL, o Teorema CAP sustenta que há três requerimentos básicos que
existem numa relação especial quando se projeta uma aplicação com uma arquitetura
distribuída. Basicamente, respalda a tese de que não se pode obter os três
simultaneamente. Esses três requerimentos são

- **A)** Consistency, Atomic transactions e Partition.
- **B)** Concurrency Partition, Availability e Tolerance.
- **C)** Consistency, Availability e Partition Tolerance. ✅
- **D)** Consistency, Atomic transactions e Persistency.
- **E)** Caching, Availability e Persistency.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. CAP não trata de transações atômicas; o foco é em propriedades de sistemas
> distribuídos (consistência, disponibilidade e tolerância a partições).
> (b) Errado. Embora cite disponibilidade e tolerância, “consistência” foi trocada por
> “concurrency”, que não compõe o trio do Teorema CAP.
> (c) Correto. O Teorema CAP envolve Consistency, Availability e Partition Tolerance, indicando
> que, diante de partições, não se garante simultaneamente os três.
> (d) Errado. “Persistency” e transações atômicas são conceitos de durabilidade/ACID, não os três
> requisitos do CAP.
> (e) Errado. Caching e persistência são aspectos de desempenho/armazenamento, não os pilares
> do Teorema CAP.

### Q27 · #7494017381 · FGV TJ RN 2023 · sem resposta

*TJ RN* · p. 93

O volume de informações digitais heterogêneas sobre processos
judiciais está crescendo diariamente, especialmente quando correlações com bases de
dados de outros contextos são criadas. Observe o seguinte exemplo de representação
gráfica de uma pequena amostra do dataset ProcessosJudiciais, contendo nós, arestas
e propriedades, armazenado em um banco de dados massivo. Para armazenar o
dataset ProcessosJudiciais exemplificado, é necessário utilizar um banco de dados:

- **A)** ágil;
- **B)** de grafos; ✅
- **C)** chave-valor;
- **D)** orientado a objeto;
- **E)** orientado a documentos.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> A imagem mostra uma estrutura composta por nós (entidades como "João", "Pessoa", "Ré",
> "Processo") e arestas rotuladas (como "é uma", "tem", "atuaComo"), formando um grafo com
> relacionamentos complexos. Esse tipo de modelagem é típico de bancos de dados orientados a
> grafos, que são otimizados para armazenar e consultar dados conectados e altamente
> relacionais.
> (a) Errado. "Ágil" é uma metodologia de desenvolvimento, não um tipo de banco de dados;
> (b) Correto. A estrutura apresentada representa exatamente um grafo, ideal para bancos de
> dados como Neo4j;
> (c) Errado. Bancos chave-valor são simples e não representam relacionamentos complexos
> entre dados;
> (d) Errado. Bancos orientados a objetos armazenam dados como objetos, mas não com a
> estrutura explícita de grafos;
> (e) Errado. Bancos orientados a documentos (como MongoDB) armazenam documentos, não
> relacionamentos explícitos entre entidades.

### Q31 · #7389868167 · FGV SEFAZ-AM 2022 · sem resposta

*SEFAZ-AM* · p. 97

Com relação ao teorema CAP e suas propriedades aplicadas
ao contexto de bancos de dados NoSQL na Web, analise as afirmativas a seguir.
I. Consistência é a garantia de o sistema devolverá a resposta correta a cada requisição de
dados que atender, ou seja, os dados devolvidos serão os mais atualizados que estejam
disponíveis.
II. Atomicidade é a garantia de que toda requisição recebida pelo sistema em um nó não
falho, será respondida o mais isoladamente possível.
III. Performance é a garantia de que o sistema continue operante mesmo no caso da
ocorrência de uma falha que isole os nós em grupos, e que os nós não consigam se
comunicar com os demais do grupo.
Está correto o que se afirma em

- **A)** I, apenas. ✅
- **B)** II, apenas.
- **C)** III, apenas.
- **D)** I e II, apenas.
- **E)** II e III, apenas.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (I) Correto. A consistência no contexto do teorema CAP refere-se à garantia de que todos os
> nós retornem dados atualizados e corretos, assegurando que as respostas sejam precisas e
>
> refletivas do estado mais recente dos dados.
> (II) Errado. A atomicidade refere-se à garantia de que uma operação seja completada em sua
> totalidade ou não seja realizada, não necessariamente ao isolamento das requisições em um nó
> não falho.
> (III) Errado. A performance não é uma propriedade do teorema CAP, que se concentra em
> consistência, disponibilidade e partição. A afirmação confunde performance com a capacidade
> de operação em caso de falhas.

### Q36 · #7575131071 · FGV PROCEMPA 2014 · sem resposta

*PROCEMPA* · p. 101

O teorema CAP (CAP Theorem) é um importante resultado
teórico na Ciência da Computação, e frequentemente é referenciado na comparação
entre sistemas de bancos de dados “tradicionais” e aqueles que são conhecidos pela
sigla NoSQL. Esse teorema aborda as propriedades (ou garantias) que um sistema de
banco de dados deve prover, e é central na discussão das conveniências de utilização
de um ou outro modelo. Assinale a opção que descreve, corretamente, o significado
das letras na sigla CAP.

- **A)** Concurrency, Access, Time
- **B)** Consistency, Atomicity, Parallel processing.
- **C)** Consistency, Availability, Partition tolerance. ✅
- **D)** Concurrency, Availability, Pear processing.
- **E)** Control, Atomicity, Partition network.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. “Concurrency, Access, Time” não correspondem às três garantias discutidas no
> teorema CAP.
> (b) Errado. “Atomicity” é propriedade do ACID, e “Parallel processing” não é um dos pilares do
> CAP.
> (c) Correto. CAP significa Consistency (consistência), Availability (disponibilidade) e Partition
> tolerance (tolerância a partições).
> (d) Errado. “Pear processing” não é termo do teorema, e “Concurrency” não compõe a sigla
> CAP.
> (e) Errado. “Control” e “Atomicity” não fazem parte do CAP; apenas “Partition” aparece, mas a
> sigla não é essa.

## Conceitos e características (7)

### Q19 · #7045990679 · FGV TRF 1ª Região 2024 · sem resposta

*TRF 1ª Região* · p. 88

Os sistemas de informação que automatizam os
processos de negócio de uma organização requerem bancos de dados transacionais
para realizar uma operação. Com o crescimento das fontes de dados, os bancos de
dados evoluíram para permitir a ingestão de grandes volumes de dados gerados a
cada instante.
Com isso, uma das propriedades de transações que precisa estar presente em bancos de
dados NoSQL é:

- **A)** durabilidade;
- **B)** atomicidade;
- **C)** estado inflexível;
- **D)** isolamento seletivo;
- **E)** eventualmente consistente. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Durabilidade é propriedade clássica do ACID em bancos transacionais; não é a
> característica destacada como necessária no contexto NoSQL orientado a grande volume e alta
> disponibilidade.
> (b) Errado. Atomicidade também é típica do modelo ACID; NoSQL costuma flexibilizar garantias
> transacionais rígidas para ganhar escalabilidade e desempenho.
> (c) Errado. “Estado inflexível” não é propriedade consagrada de transações (como ACID/BASE)
> e não descreve o comportamento esperado em NoSQL.
> (d) Errado. “Isolamento seletivo” não é propriedade padrão de transações; em NoSQL, o
> isolamento costuma ser reduzido/ajustado conforme o caso, mas não é o ponto central pedido.
> (e) Correto. Eventualmente consistente é característica associada a NoSQL (modelo BASE),
> aceitando consistência ao longo do tempo para suportar ingestão massiva, distribuição e alta
> disponibilidade.

### Q20 · #7535202554 · FGV DATAPREV 2024 · sem resposta

*DATAPREV* · p. 88

Sobre bancos de dados NoSQL, assinale a opção correta.

- **A)** Bancos de dados NoSQL seguem estritamente as propriedades ACID.
- **B)** Os bancos de dados NoSQL utilizam sempre o modelo relacional de dados.
- **C)** Bancos de dados NoSQL são adequados para sistemas que exigem alta disponibilidade e escalabilidade horizontal. ✅
- **D)** Em um banco de dados NoSQL, os dados são sempre armazenados em forma de grafos.
- **E)** Bancos de dados NoSQL são melhores para sistemas como ERPs e CRMs.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. NoSQL não segue, necessariamente, ACID de forma estrita; muitos priorizam
> consistência eventual e tolerância a falhas, conforme o caso de uso.
> (b) Errado. NoSQL não se limita ao modelo relacional; abrange modelos como chave-valor,
> documentos, colunar e grafos.
> (c) Correto. NoSQL é indicado quando se busca alta disponibilidade e escalabilidade horizontal
> (scale-out), distribuindo dados e carga entre vários nós.
> (d) Errado. Grafos são apenas um tipo de NoSQL; há outras formas de armazenamento, como
> documentos, colunas e chave-valor.
> (e) Errado. ERPs e CRMs, em geral, pedem transações e integridade fortes, cenário em que
> bancos relacionais costumam ser a escolha mais comum.

### Q22 · #7625994848 · FGV TJ-MS 2024 · sem resposta

*TJ-MS* · p. 90

Bancos de dados do tipo Big Data armazenam grandes volumes
de dados com variados formatos que são gerados em alta velocidade. Os tradicionais
bancos de dados relacionais não suportam armazenar dados com tais características.
Dessa forma, o tipo de banco de dados utilizado para armazenar grafos, documentos e
chave-valor é:

- **A)** cubo;
- **B)** NoSQL; ✅
- **C)** tabular;
- **D)** data mart;
- **E)** OLTP.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Cubos são estruturas de dados utilizadas em OLAP para análise multidimensional,
> não são adequados para armazenar dados em formatos variados e em alta velocidade.
> (b) Correto. Bancos de dados NoSQL são projetados para lidar com grandes volumes de dados
> não estruturados e semi-estruturados, suportando formatos como grafos, documentos e chave-
> valor.
> (c) Errado. Bancos de dados tabulares são uma forma de armazenamento relacional, que não é
> ideal para dados variados e em alta velocidade, como os encontrados em Big Data.
> (d) Errado. Data mart é um subconjunto de um data warehouse, focado em um tema específico,
> e não é um tipo de banco de dados para armazenar dados em formatos variados.
> (e) Errado. OLTP (Processamento de Transações Online) refere-se a sistemas que gerenciam
> transações em tempo real, não se relacionando diretamente com o armazenamento de dados
> em formatos variados.

### Q23 · #7714115065 · FGV TJ-RJ 2024 · sem resposta

*TJ-RJ* · p. 90

O teorema CAP nos bancos de dados NoSQL, foi originalmente
introduzido como o princípio CAP, pode ser usado para explicar alguns dos requisitos
em sistemas distribuídos com replicação. As três letras da sigla CAP referem-se a três
propriedades desejáveis de distribuição com dados replicados.
Em relação ao CAP, avalie se as afirmativas a seguir são verdadeiras (V) ou falsas (F).
( ) As três letras significam: Completeness, em português completude, Atomicity, em
português atomicidade e Partition tolerance, em português, tolerância de partição.
( ) A atomicidade significa que cada solicitação de leitura ou gravação para um item de
dados será processada com sucesso ou receber uma mensagem informando que a

operação não pode ser concluída.
( ) A Tolerância de partição significa que o sistema não pode continuar operando com
consistência se a rede que conecta os nós apresentar muitas falhas em duas ou mais
partições, onde os nós em cada partição não podem se comunicar.

- **A)** V – V – V.
- **B)** V – V – F.
- **C)** V – F – V.
- **D)** F – V – F.
- **E)** F – F – F. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (I) Errado. As letras do teorema CAP significam Consistência, Disponibilidade e Tolerância à
> Partição, não Completeness, Atomicity e Partition tolerance.
> (II) Errado. A atomicidade refere-se a operações que devem ser completadas com sucesso ou
> não ocorrerem, mas não é a definição correta no contexto do teorema CAP.
> (III) Errado. A Tolerância de Partição indica que o sistema deve continuar operando mesmo que
> haja falhas na comunicação entre partições, mantendo a operação, mas não necessariamente a
> consistência.

### Q33 · #7367670421 · FGV IBGE 2016 · sem resposta

*IBGE* · p. 99

Considere as seguintes características de um projeto de banco de
dados.
I. O modelo de dados é conhecido a priori e é estável;
II. A integridade dos dados deve ser rigorosamente mantida;
III. Velocidade e escalabilidade são preponderantes.
Dessas características, o emprego de bancos de dados NoSQL é favorecido somente por:

- **A)** I;
- **B)** I e II;
- **C)** II;
- **D)** II e III;
- **E)** III. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Modelo estável e conhecido a priori favorece abordagem relacional e esquema
> rígido, não sendo o principal motivador para NoSQL.
> (b) Errado. Esquema estável (I) e integridade rigorosa (II) apontam para forte consistência e
> restrições, cenário típico de bancos relacionais.
> (c) Errado. Integridade rigorosa exige controle transacional e consistência forte; NoSQL, em
> geral, prioriza flexibilidade e pode relaxar consistência.
> (d) Errado. Embora (III) ajude NoSQL, a exigência de integridade rigorosa (II) tende a conflitar
> com a priorização de disponibilidade/escala.
> (e) Correto. Velocidade e escalabilidade preponderantes são o principal fator que favorece
> NoSQL, que busca alto desempenho e escala horizontal

### Q34 · #7612186455 · FGV TJ BA 2015 · sem resposta

*TJ BA* · p. 99

Analise as afirmativas a respeito da classe de gerenciadores de
bancos de dados, surgida em anos recentes, conhecida como NoSQL.
I. Mesmo sem suportar tabelas relacionais, baseiam-se em esquemas de dados
previamente definidos;
II. Suas estruturas não permitem o uso de linguagens do tipo do SQL para recuperação de
dados;

III. Garantem operações com as propriedades conhecidas pela sigla ACID;
IV. Privilegiam a rapidez de acesso e a disponibilidade dos dados em detrimento das regras
de consistência das transações.
O número de afirmativas corretas é:

- **A)** uma; ✅
- **B)** duas;
- **C)** três;
- **D)** quatro;
- **E)** cinco.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (a) Correto. Apenas a IV é compatível com a proposta NoSQL: prioriza desempenho e alta
> disponibilidade, aceitando flexibilização da consistência (modelo BASE/eventual).
> (b) Errado. Não são duas: I é falsa (NoSQL tende a esquema flexível), II é falsa (muitos oferecem
> linguagens/consultas “tipo SQL”) e III é falsa (não foca em ACID pleno).
> (c) Errado. Não são três, pois I, II e III não se confirmam no contexto NoSQL; sobra somente a
> IV.
> (d) Errado. Não são quatro: NoSQL não exige esquema previamente definido, não “proíbe”
> consultas tipo SQL e não garante ACID como regra geral.
> (e) Errado. Não são cinco: há itens que contrariam características típicas do NoSQL (esquema
> rígido, vedação a consultas e garantia ACID).

### Q35 · #7860576558 · FGV Prefeitura de Recife 2014 · sem resposta

*Prefeitura de Recife* · p. 100

Sobre as implementações da classe de bancos de
dados conhecida pelo termo No SQL, analise as afirmativas a seguir.
I. Em geral não garantem transações com as propriedades ACID.
II. Em geral suportam o uso de pares key/value ou tabelas relacionais.
III. Não requerem a definição prévia de esquemas como é feito para o modelo relacional.
Assinale:

- **A)** se somente a afirmativa I for verdadeira.
- **B)** se somente a afirmativa II for verdadeira.
- **C)** se somente as afirmativas I e III forem verdadeiras. ✅
- **D)** se somente as afirmativas II e III forem verdadeiras.
- **E)** se todas as afirmativas forem verdadeiras.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (I) Correto. Em NoSQL, é comum priorizar disponibilidade e escalabilidade, abrindo mão de
> transações completas com todas as propriedades ACID em muitos cenários.
> (II) Errado. NoSQL costuma trabalhar com modelos não relacionais (ex.: key/value, documentos,
> colunar, grafos), não tendo como foco “tabelas relacionais” como no modelo relacional.
> (III) Correto. Em geral, NoSQL é schema-less ou de esquema flexível, dispensando a definição
> rígida e prévia de esquema típica de bancos relacionais.

## (sem heading) (1)

### Q32 · #7155875814 · FGV IBGE 2017 · sem resposta ⚠️ figura

*IBGE* · p. 98

Observe a figura a seguir que ilustra relações entre colegas e seus
interesses.
O tipo de Banco de Dados NoSQL, não relacional, que armazena tais informações,
utilizando estruturas de vértices e arestas, com propriedades associadas, é o:

- **A)** Colunar;
- **B)** Documento;
- **C)** Grafo; ✅
- **D)** Chave-valor;
- **E)** Tabular.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> A figura apresenta pessoas como vértices (Maria, João e Pedro) e relacionamentos explícitos
> como “colega” e “tem interesse”, além de conexões com áreas de conhecimento. Esse modelo
> usa arestas e nós com propriedades, característica típica de bancos de dados orientados a
> grafos.
> (a) Errado. Bancos colunares organizam dados por colunas, não por relacionamentos;
> (b) Errado. Bancos orientados a documentos armazenam dados em documentos, sem relações
> explícitas;
> (c) Correto. Bancos de dados do tipo grafo utilizam vértices e arestas com propriedades;
>
> (d) Errado. Chave-valor não representa relações complexas entre entidades;
> (e) Errado. Tabular remete ao modelo relacional, não NoSQL orientado a grafos

## Mapa de headings

Lido pelo simulado-banco, banco-questoes e bloco-banco (coluna Ref. TEC = #id da questão).

| # | Heading | Ref. TEC | Como |
| --- | --- | --- | --- |
| 1 | [[P2 - Fluência de Dados BD#Os quatro modelos e quando usar cada um]] | #7130107035 | página |
| 2 | [[P2 - Fluência de Dados BD#Os quatro modelos e quando usar cada um]] | #7793204696 | página |
| 3 | [[P2 - Fluência de Dados BD#Os quatro modelos e quando usar cada um]] | #7541771902 | página |
| 4 | [[P2 - Fluência de Dados BD#Os quatro modelos e quando usar cada um]] | #7126564909 | página |
| 5 | [[P2 - Fluência de Dados BD#Os quatro modelos e quando usar cada um]] | #7695371269 | página |
| 6 | [[P2 - Fluência de Dados BD#Os quatro modelos e quando usar cada um]] | #7239209328 | página |
| 7 | [[P2 - Fluência de Dados BD#Os quatro modelos e quando usar cada um]] | #7501512246 | página |
| 8 | [[P2 - Fluência de Dados BD#Distribuição e níveis de consistência]] | #7832833151 | página |
| 9 | [[P2 - Fluência de Dados BD#Os quatro modelos e quando usar cada um]] | #7767773878 | página |
| 10 | [[P2 - Fluência de Dados BD#Os quatro modelos e quando usar cada um]] | #7070724028 | página |
| 11 | [[P2 - Fluência de Dados BD#Os quatro modelos e quando usar cada um]] | #7663879199 | página |
| 12 | [[P2 - Fluência de Dados BD#Orientação a agregados]] | #7078913269 | página |
| 13 | [[P2 - Fluência de Dados BD#Os quatro modelos e quando usar cada um]] | #7457185539 | página |
| 14 | [[P2 - Fluência de Dados BD#Os quatro modelos e quando usar cada um]] | #7208214772 | página |
| 15 | [[P2 - Fluência de Dados BD#Os quatro modelos e quando usar cada um]] | #7288975233 | página |
| 16 | [[P2 - Fluência de Dados BD#Os quatro modelos e quando usar cada um]] | #7418482163 | página |
| 17 | [[P2 - Fluência de Dados BD#Os quatro modelos e quando usar cada um]] | #7032249958 | página |
| 18 | [[P2 - Fluência de Dados BD#ACID × BASE e teorema CAP]] | #7052161975 | página |
| 19 | [[P2 - Fluência de Dados BD#Conceitos e características]] | #7045990679 | página |
| 20 | [[P2 - Fluência de Dados BD#Conceitos e características]] | #7535202554 | página |
| 21 | [[P2 - Fluência de Dados BD#Distribuição e níveis de consistência]] | #7228369541 | página |
| 22 | [[P2 - Fluência de Dados BD#Conceitos e características]] | #7625994848 | página |
| 23 | [[P2 - Fluência de Dados BD#Conceitos e características]] | #7714115065 | página |
| 24 | [[P2 - Fluência de Dados BD#Os quatro modelos e quando usar cada um]] | #7955576551 | página |
| 25 | [[P2 - Fluência de Dados BD#Os quatro modelos e quando usar cada um]] | #7745176191 | página |
| 26 | [[P2 - Fluência de Dados BD#ACID × BASE e teorema CAP]] | #7732731543 | página |
| 27 | [[P2 - Fluência de Dados BD#ACID × BASE e teorema CAP]] | #7494017381 | página |
| 28 | [[P2 - Fluência de Dados BD#Os quatro modelos e quando usar cada um]] | #7369714143 | página |
| 29 | [[P2 - Fluência de Dados BD#Os quatro modelos e quando usar cada um]] | #7756742986 | página |
| 30 | [[P2 - Fluência de Dados BD#Distribuição e níveis de consistência]] | #7572454388 | página |
| 31 | [[P2 - Fluência de Dados BD#ACID × BASE e teorema CAP]] | #7389868167 | página |
| 33 | [[P2 - Fluência de Dados BD#Conceitos e características]] | #7367670421 | página |
| 34 | [[P2 - Fluência de Dados BD#Conceitos e características]] | #7612186455 | página |
| 35 | [[P2 - Fluência de Dados BD#Conceitos e características]] | #7860576558 | página |
| 36 | [[P2 - Fluência de Dados BD#ACID × BASE e teorema CAP]] | #7575131071 | página |
