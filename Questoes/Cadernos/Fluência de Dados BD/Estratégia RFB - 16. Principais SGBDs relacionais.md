---
tipo: caderno-estrategia
data: 2026-12-20
idCaderno: 993830952
caderno: "Estratégia RFB · 16. Principais SGBDs relacionais"
materia: Fluência de Dados BD
questoes: 5
banca: "FGV"
bancas: {"FGV": 5}
ano_min: 2015
ano_max: 2023
fiscal_pct: 20
fonte: "inbox/RFB/Fluencia-Dados/md/16. Principais SGBDs relacionais.md"
pontos: "[[Questoes/Cadernos/Fluência de Dados BD/Estratégia RFB - 16. Principais SGBDs relacionais]]"
---
# Caderno — Estratégia RFB · 16. Principais SGBDs relacionais

Questões FGV do PDF do curso (`inbox/RFB/Fluencia-Dados/md/16. Principais SGBDs relacionais.md`), gravadas por `PY/estrategia-caderno.py`. Não edite à mão: regerar sobrescreve. Gabarito do próprio PDF. O heading de cada questão está na tabela do fim (o /simulado e o /caderno só sorteiam as que estão nela; ⚠️ = depende de figura ou tem fórmula quebrada na extração, fora da tabela).

Questões: 5. No mapa de headings: 3.

## (sem heading) (2)

### Q1 · #7207646765 · FGV SEFAZ-MT 2023 · sem resposta ⚠️ texto misturado

*SEFAZ-MT* · p. 73

O Mongo DB é citado frequentemente como um dos bancos de
dados não relacionais (NoSQL) mais utilizados no mundo.
Assinale a opção que representa o elemento disponível nesse sistema que mais se assemelha à
ideia de tabela relacional.

- **A)** Cluster.
- **B)** Collection ✅
- **C)** Database.
- **D)** Document. ARQUITETURA DO APACHE CASSANDRA KEYSPACE Trata-se de um namespace que define a replicação de dados em nós. É o contêiner mais externo para dados. Um keyspace pode conter uma ou mais tabelas. COLUMN FAMILY (TABLE) Trata-se de uma coleção de linhas agrupadas com base em um conjunto comum de colunas. São semelhantes às tabelas em um banco de dados relacional e contêm dados na forma de pares chave-valor. PARTITION Trata-se de uma unidade de dados armazenada em um único nó em um cluster. Ela é a menor unidade de armazenamento do Cassandra e é usada para melhorar o desempenho do acesso a dados. ROW Trata-se de único registro ou um conjunto de dados relacionados em uma tabela. É uma coleção de dados relacionados definidos por uma chave primária - cada linha contém uma ou mais colunas. COLUMN Trata-se de um campo em uma tabela de banco de dados que contém um único dado. É composta por um nome, um valor e um carimbo de data/hora.  
- **E)** Index.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> No MongoDB, uma Collection é um agrupamento lógico de documentos, que são os elementos
> básicos de armazenamento de dados no MongoDB. Assim como uma tabela em um banco de
> dados relacional, uma Collection é responsável por armazenar um conjunto de dados
> relacionados.

### Q5 · #7043258001 · FGV PGE-RO 2015 · sem resposta ⚠️ texto misturado

*PGE-RO* · p. 87

O conceito de SYNONYM, amplamente empregado nas
instalações Oracle, permite o estabelecimento de nomes alternativos para objetos. Esse
comando é usualmente aplicado a:

- **A)** instâncias; real Número de ponto flutuante com precisão simples (4 bytes). smallserial Inteiro de dois bytes autoincrementável. double precision Número de ponto flutuante de precisão dupla (8 bytes).
- **B)** servidores;
- **C)** tabelas; ✅
- **D)** tablespaces;
- **E)** usuários.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> Um sinônimo é um alias (apelido) para qualquer tabela, view, view materializada, sequência,
> stored procedure, function, pacote, tipo, objeto de esquema de classe Java, um tipo de objeto
> definido pelo usuário, ou outro sinônimo.

## Principais SGBDs: Oracle, PostgreSQL, MongoDB e Cassandra (3)

### Q2 · #7279281490 · FGV CGU 2022 · sem resposta

*CGU* · p. 75

Sobre o MongoDB v5.0, considere as afirmativas a seguir.
I. Todos os documentos de uma coleção (collection) devem possuir o mesmo número de
campos (fields).
II. Um campo presente em diferentes documentos de uma collection pode ter diferentes tipos
de dados ao longo dos documentos.
III. MongoDB oferece a capacidade de validar esquemas durante operações de inserção
(insertion) e atualização (update).
Está correto o que se afirma em:

- **A)** somente I;
- **B)** somente III;
- **C)** somente I e II;
- **D)** somente II e III; ✅
- **E)** I, II e III.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (I) Errado, isso não faz o menor sentido – os documentos de uma coleção podem possuir
> diferentes quantidades de campos; (II) Correto, lembrem-se que uma das principais
> características é a flexibilidade do esquema – ou até ausência de esquemas; (III) Correto, ele
> realmente permite validação de esquemas durante operações de inserção e atualização.
> Professor, mas não é sem esquema? Não. Na prática, quando você cria uma nova coleção com
> validação de esquema, o MongoDB verifica a validação durante atualizações e inserções nessa
> coleção. Quando você adiciona validação a uma coleção não vazia existente, temos duas
> possibilidades: (1) documentos recém-inseridos são verificados para validação; (2) documentos
> já existentes em sua coleção não são verificados para validação até que sejam modificados.

### Q3 · #7512252374 · FGV BANESTES 2018 · sem resposta

*BANESTES* · p. 83

Nos bancos de dados Oracle, o comando SYNONYM
estabelece:

- **A)** um nome alternativo para uma tabela ou view; ✅
- **B)** um novo tipo de dados definido pelo usuário;
- **C)** uma chave identificadora alternativa numa tabela;
- **D)** uma equivalência entre dois usuários;
- **E)** uma equivalência entre duas stored procedures.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Um sinônimo é um alias (apelido) para qualquer tabela, view, view materializada, sequência,
> stored procedure, function, pacote, tipo, objeto de esquema de classe Java, um tipo de objeto
> definido pelo usuário, ou outro sinônimo. Pelo fato de um synonym ser simplesmente um alias,
> não requer nenhum armazenamento, além da sua definição no dicionário de dados.

### Q4 · #7778552251 · FGV IBGE 2017 · sem resposta

*IBGE* · p. 84

Bancos de Dados NoSQL podem armazenar dados em diversos
formatos não relacionais, como documentos compostos por pares de campo-e-valor (field-
and-value), conforme a estrutura exemplificada a seguir.
O Banco de Dados NoSQL utilizado para armazenar documentos compostos por pares campo-
e-valor, no formato BSON (JSON-like), é o:

- **A)** OpenLink Virtuoso;
- **B)** Neo4j;
- **C)** Apache HBase;
- **D)** MongoDB; ✅
- **E)** Titan.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado, trata-se de um SGBD orientado a Objetos;
> (b) Errado, trata-se de um SGBD baseado em Grafos;
> (c) Errado, trata-se de um SGBD orientado a Colunas;
> (d) Errado, trata-se de um SGBD orientado a Documentos;
> (e) Errado, trata-se de um SGBD orientado a Grafos;

## Mapa de headings

Lido pelo simulado-banco, banco-questoes e bloco-banco (coluna Ref. TEC = #id da questão).

| # | Heading | Ref. TEC | Como |
| --- | --- | --- | --- |
| 2 | [[P2 - Fluência de Dados BD#Principais SGBDs: Oracle, PostgreSQL, MongoDB e Cassandra]] | #7279281490 | página |
| 3 | [[P2 - Fluência de Dados BD#Principais SGBDs: Oracle, PostgreSQL, MongoDB e Cassandra]] | #7512252374 | página |
| 4 | [[P2 - Fluência de Dados BD#Principais SGBDs: Oracle, PostgreSQL, MongoDB e Cassandra]] | #7778552251 | página |
