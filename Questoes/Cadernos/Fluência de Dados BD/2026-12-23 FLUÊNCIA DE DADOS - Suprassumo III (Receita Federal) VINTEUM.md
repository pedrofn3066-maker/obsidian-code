---
tipo: caderno-tec
data: 2026-12-23
idCaderno: 112377741
caderno: "FLUÊNCIA DE DADOS - Suprassumo III (Receita Federal) VINTEUM"
materia: Fluência de Dados BD
questoes: 40
banca: "FGV"
bancas: {"FGV": 40}
ano_min: 2021
ano_max: 2026
fiscal_pct: 78
pontos: "[[Questoes/Pontos/2026-12-23 FLUÊNCIA DE DADOS - Suprassumo III (Receita Federal) VINTEUM]]"
---
# Caderno — FLUÊNCIA DE DADOS - Suprassumo III (Receita Federal) VINTEUM (23/12/2026)

Texto do TEC, gravado por `PY/tec-caderno-nota.py` para a `/absorver-caderno` montar itens combinados. Não edite à mão: regerar sobrescreve. O ponto cobrado de cada questão fica na nota de [[Questoes/Pontos/2026-12-23 FLUÊNCIA DE DADOS - Suprassumo III (Receita Federal) VINTEUM|pontos]].

Status: sem resposta 25, acertou 9, errou 6. Bancas: FGV 40.

## Consultas e Comandos em SQL (32)

### Q1 · #3824729 · FGV Analista Judiciário (TJ RJ) 2026 · acertou

Observe o script SQL do PostgreSQL a seguir.

CREATE TABLE partes (

id INT PRIMARY KEY,

nome VARCHAR(100));

CREATE TABLE processos (

id INT PRIMARY KEY,

numero_processo VARCHAR(50));

CREATE TABLE audiencias (

id INT PRIMARY KEY,

processo_id INT,

FOREIGN KEY (processo_id) REFERENCES processos(id));

CREATE TABLE partes_processos (

processo_id INT,

parte_id INT,

PRIMARY KEY (processo_id, parte_id),

FOREIGN KEY (processo_id) REFERENCES processos(id),

FOREIGN KEY (parte_id) REFERENCES partes(id));

-- Partes

INSERT INTO partes (id, nome)

VALUES (1, 'João Silva'), (2, 'Maria Souza');

-- Processos

INSERT INTO processos (id, numero_processo)

VALUES (101, '0001234-56.2025.8.01.0001'),

(102, '0001234-56.2025.8.01.0002');

-- Audiências

INSERT INTO audiencias (id, processo_id)

VALUES (201, 101);

-- Partes_Processos

INSERT INTO partes_processos (processo_id, parte_id)

VALUES (101, 1), (102, 2);

A consulta que retorna apenas os registros com Partes que ainda não possuem Audiências marcadas é:

- **A)** SELECT p.nome  FROM audiencias a  RIGHT JOIN partes_processos pp  ON a.processo_id = pp.processo_id  JOIN partes p ON pp.parte_id = p.id;
- **B)** SELECT p.nome  FROM partes p  JOIN partes_processos pp ON p.id = pp.parte_id  LEFT JOIN audiencias a  ON pp.processo_id = a.processo_id  WHERE a.id IS NOT NULL;
- **C)** SELECT p.nome  FROM partes p  WHERE NOT EXISTS (  SELECT 1  FROM partes_processos pp  JOIN audiencias a ON pp.processo_id = a.processo_id  WHERE pp.parte_id = p.id ); ✅ ← marcou
- **D)** SELECT p.nome  FROM partes p  WHERE EXISTS (  SELECT 1  FROM partes_processos pp  JOIN audiencias a  ON pp.processo_id = a.processo_id  WHERE pp.parte_id = p.id );
- **E)** SELECT p.nome  FROM partes p  JOIN partes_processos pp ON pp.parte_id = p.id  WHERE EXISTS (  SELECT 1  FROM audiencias a  WHERE a.processo_id = pp.processo_id );

Gabarito: **C**

### Q2 · #3822382 · FGV Analista Judiciário (TJ RJ) 2026 · acertou

Considere o script SQL a seguir.

CREATE TABLE Processo (

id_processo INT PRIMARY KEY,

numero VARCHAR(20) NOT NULL);

CREATE TABLE mov (

id_mov SERIAL PRIMARY KEY,

id_processo INT NOT NULL,

data_mov DATE NOT NULL,

FOREIGN KEY (id_processo) REFERENCES

processo(id_processo) );

INSERT INTO Processo (id_processo, numero) VALUES

(1, 'P1'),

(2, 'P2'),

(3, 'P3'),

(4, 'P4');

INSERT INTO Mov (id_processo, data_mov) VALUES

(1, '2023-05-10'),

(1, '2023-06-01'),

(2, '2023-08-15'),

(3, '2024-02-20');

Para listar o número do processo e a última data de movimentação, exibindo somente os processos que possuem movimentação, deve-se utilizar a query:

- **A)** SELECT p.numero, m.data_mov  FROM Processo p  LEFT JOIN Mov m ON p.id_processo = m.id_processo;
- **B)** SELECT p.numero, m.data_mov  FROM Processo p  RIGHT JOIN Mov m ON p.id_processo = m.id_processo  WHERE m.data_mov IS NOT NULL;
- **C)** SELECT p.numero, m.data_mov  FROM Processo p  INNER JOIN Mov m ON p.id_processo = m.id_processo  WHERE m.data_mov = (SELECT MAX(m2.data_mov) FROM Mov  m2 WHERE m2.id_processo = p.id_processo); ✅ ← marcou
- **D)** SELECT p.numero, m.data_mov  FROM Processo p  FULL JOIN Mov m ON p.id_processo = m.id_processo;
- **E)** SELECT p.numero, m.data_mov  FROM Processo p  CROSS JOIN Mov m  WHERE m.id_processo = p.id_processo and m.data_mov IS  NOT NULL;

Gabarito: **C**

### Q3 · #3992587 · FGV Auditor Fiscal de Controle Externo (TCE-SC) 2026 · acertou

O Auditor está operando um banco de dados relacional que contém a tabela CONTRATOS. Ele precisa contar quantos contratos ativos existem para o município de ‘Florianópolis’. O comando SQL que executa essa tarefa corretamente é

- **A)** SELECT SUM(contratos) FROM Contratos WHERE municipio = ‘Florianópolis’;
- **B)** SELECT COUNT(*) FROM Contratos WHERE municipio = ‘Florianópolis’; ✅ ← marcou
- **C)** SELECT DISTINCT(*) FROM Contratos WHERE municipio = ‘Florianópolis’;
- **D)** SELECT ALL FROM Contratos GROUP BY municipio;
- **E)** SELECT SEARCH contratos WHERE municipio = ‘Florianópolis’;

Gabarito: **B**

> [!quote]- Comentário do TEC
> Questãozinha clássica da linguagem SQL (Structured Query Language). Ela aborda especificamente o uso da sublinguagem DML (Data Manipulation Language) para realizar consultas em um banco de dados relacional. A questão exige o conhecimento sobre como filtrar registros utilizando uma condição específica e, simultaneamente, como aplicar uma função de agregação para contar a quantidade de registros que satisfazem essa condição.
>
> Vamos analisar a estrutura de DML pertinente.
>
> **PROPÓSITO DAS CLÁUSULAS SQL UTILIZADAS**
>
> - O comando **SELECT **é a base de qualquer consulta em bancos de dados relacionais. Ele determina quais dados serão recuperados.
>
> - **FROM **determina a tabela de origem que iremos utilizar para indicar como referência aos atributos (colunas) que estamos especificando com o SELECT.
>
> - A cláusula **WHERE **funciona como um filtro, garantindo que apenas as linhas da tabela que atendam a um critério específico (neste caso, municipio = 'Florianópolis') sejam consideradas no resultado final.
>
> -
> **COUNT **conta o número de linhas (registros) de um conjunto. Quando usamos COUNT(*), o banco de dados conta todas as linhas que passaram pelo filtro do WHERE, independentemente de haver valores nulos nas colunas.
>
> -
> **SUM** soma os valores numéricos de uma coluna específica. Por exemplo, se quiséssemos somar o valor financeiro de todos os contratos, usaríamos SUM(valor_do_contrato).
>
> COUNT E SUM são Funções de Agregação.** Essas duas são funções matemáticas embutidas no SQL que operam sobre um conjunto de linhas para retornar um único valor de resumo.
>
> A palavra-chave **DISTINCT **é usada no comando SELECT para eliminar linhas duplicadas do resultado da consulta. Ela não é uma função de agregação, mas sim um modificador de exibição. Por exemplo, SELECT DISTINCT municipio retornaria a lista de cidades sem repeti-las.
>
> ⌚️ Feito esse levantamento, vamos ao gabarito. Precisamos de um comando que filtre a cidade correta e conte as linhas resultantes.
>
> a) SELECT SUM(contratos) FROM Contratos WHERE municipio = 'Florianópolis';**
>
> ❌ Incorreta.** A função SUM serve para somar valores de uma coluna (por exemplo, somar os salários ou os valores financeiros). Para contar a quantidade de ocorrências ou de registros, a função adequada é o COUNT. Além disso, se não houver uma coluna numérica chamada "contratos", esse comando gerará um erro.
>
> b) SELECT COUNT(*) FROM Contratos WHERE municipio = 'Florianópolis';**
>
> ✔️ Correta.** A estrutura sintática está perfeita.
>
> - **SELECT COUNT(*)** aciona a função de agregação para contar as linhas.
>
> - O **FROM **Contratos indica a tabela de origem.
>
> - O **WHERE **municipio **=** 'Florianópolis' filtra adequadamente a consulta para trazer apenas os contratos do município desejado.
>
> O resultado final será um único número representando a quantidade de contratos encontrados.
>
> c) SELECT DISTINCT(*) FROM Contratos WHERE municipio = 'Florianópolis';**
>
> ❌ Incorreta.** Há um erro de sintaxe. O DISTINCT não é utilizado como uma função (com parênteses e asterisco dessa forma). Além disso, a finalidade do DISTINCT é remover linhas duplicadas no retorno da consulta, e não contar a quantidade de registros, que é o objetivo proposto pelo enunciado da questão.
>
> d) SELECT ALL FROM Contratos GROUP BY municipio;**
>
> ❌ Incorreta.** O comando está totalmente inadequado para o que foi pedido. Primeiro, para selecionar todas as colunas, utilizamos o asterisco (SELECT *) e não a palavra ALL. Segundo, não há filtro limitando a busca ao município de Florianópolis (falta o WHERE). Terceiro, o agrupamento (GROUP BY) exige uma função de agregação ou a indicação explícita da coluna agrupada no SELECT, o que não ocorreu.
>
> e) SELECT SEARCH contratos WHERE municipio = 'Florianópolis';**
>
> ❌ Incorreta.** A palavra SEARCH não é um comando válido ou uma cláusula reconhecida no padrão SQL relacional para consultas de contagem ou recuperação de dados básicos. A palavra-chave correta para iniciar a consulta é o SELECT e, para tabelas, usamos o FROM.
>
> **Gabarito: Alternativa B.**
>
> Bons estudos.
>
> Referências:
>
> 1. ELMASRI, Ramez; NAVATHE, Shamkant B. Sistemas de banco de dados. 6. ed. São Paulo: Pearson Addison Wesley, 2011.
>
> 2. SILBERSCHATZ, Abraham; KORTH, Henry F.; SUDARSHAN, S. Sistemas de banco de dados. 6. ed. Rio de Janeiro: Elsevier, 2012.

### Q4 · #3824721 · FGV Analista Judiciário (TJ RJ) 2026 · acertou

O programador Luiz está acessando uma tabela armazenada em um banco de dados PostgreSQL.

A cláusula que Luiz deve utilizar para retornar 20 registros, pulando os 40 primeiros, é:

- **A)** TOP 20 :: 40
- **B)** TOP 20 LIMIT 40
- **C)** LIMIT 20 START 40
- **D)** LIMIT 20 OFFSET 40 ✅ ← marcou
- **E)** FETCH 20 ROWS OFFSET 40

Gabarito: **D**

> [!quote]- Comentário do TEC
> **Gabarito: LETRA D.**
>
> A necessidade de limitar o número de registros retornados por uma consulta SQL** é universal em sistemas de gerenciamento de banco de dados. Essa operação é fundamental para reduzir tráfego, melhorar desempenho, otimizar paginação e evitar retornos excessivos em tabelas muito volumosas. Apesar de ser um requisito comum, não existe um padrão SQL único** adotado por todos os SGBDs. Cada fornecedor implementa sua própria sintaxe para expressar a mesma intenção: retornar apenas um subconjunto inicial do resultado.
>
> Essa heterogeneidade obriga desenvolvedores, DBAs e analistas a conhecerem as diferenças sintáticas para garantir portabilidade, performance e clareza nas consultas. Enquanto alguns sistemas utilizam uma cláusula dedicada, outros integram a limitação ao mecanismo de ordenação ou ao motor de execução de forma mais sofisticada. O importante é compreender que, embora a semântica seja semelhante**, a sintaxe varia consideravelmente entre os SGBDs.
>
> A seguir, uma consolidação objetiva sobre qual comando cada sistema utiliza para realizar essa limitação.
>
> Utilizam o comando TOP:
>
> -
> Microsoft SQL Server** -SELECT TOP n ...
>
> -
> Microsoft Access** - SELECT TOP n ...
>
> Utilizam o comando LIMIT:
>
> -
> MySQL** - ... LIMIT n
>
> -
> MariaDB** -... LIMIT n
>
> -
> PostgreSQL** -... LIMIT n
>
> -
> SQLite** - ... LIMIT n
>
> Outras sintaxes de outros SGBDs:
>
> -
> Oracle 12c+** - FETCH FIRST n ROWS ONLY
>
> -
> Oracle versões antigas** - WHERE ROWNUM <= n
>
> -
> IBM Db2** - FETCH FIRST n ROWS ONLY
>
> **Vejamos as alternativas, com base no conceito:**
>
> **a) ** TOP 20 :: 40 - ERRADA - A cláusula TOP é utilizada no SQL Server** (T-SQL). No PostgreSQL, ela não existe. Além disso, a sintaxe :: no Postgres é usada para conversão de tipos (type casting), não para paginação.
>
> **b) ** TOP 20 LIMIT 40 - ERRADA - Como citado na alternativa anterior, a cláusula TOP não existe no SQL Server (T-SQL).
>
> **c) ** LIMIT 20 START 40 - ERRADA - Embora use o comando LIMIT, o termo START não é uma palavra-chave válida para paginação no SQL padrão ou no PostgreSQL. O termo correto para o ponto de partida é sempre OFFSET, conforme explicado abaixo.
>
> **d) ** LIMIT 20 OFFSET 40 - CORRETA - De forma geral, no PostgreSQL, os comandos LIMIT e OFFSET permitem recuperar apenas uma parte das linhas que são geradas pelo restante da consulta.
>
> A sintaxe básica do comando é:
>
> SELECT select_list
>
> FROM table_expression
>
> [ ORDER BY ... ]
>
> [ LIMIT { count | ALL } ]
>
> [ OFFSET start ]
>
> Ou seja, quando queremos controlar a quantidade de linhas retornadas e o ponto de partida da leitura, utilizamos duas palavras-chave fundamentais:
>
> -
> LIMIT:** Define o número máximo de registros que serão exibidos no resultado final. Por exemplo, é possível limitar um número de registros retornados de uma consulta em 5 registros, através do comando LIMIT 5.
>
> -
> OFFSET:** Define quantos registros o banco de dados deve ignorar antes de começar a retornar as linhas. Por exemplo, podemos ignorar os 10 primeiros registros através do comando OFFSET 10.
>
> Por exemplo, vamos imaginar uma tabela contendo dados de cidadãos, conforme abaixo:
>
> CIDADAO
>
> id |
> nome |
>
> 1 |
> Ana Silva |
>
> 2 |
> Bruno Santos |
>
> 3 |
> Camila Oliveira |
>
> 4 |
> Daniel Souza |
>
> 5 |
> Eduardo Lima |
>
> 6 |
> Fernanda Alves |
>
> 7 |
> Gustavo Pereira |
>
> 8 |
> Helena Martins |
>
> 9 |
> Igor Carvalho |
>
> 10 |
> Júlia Mendes |
>
> Poderíamos usar uma consulta, conforme abaixo:
>
> **SELECT id, nome FROM Cidadao ORDER BY id LIMIT 5 OFFSET 4;**
>
> Essa consulta irá consultar 5 registros**, ignorando os 4 primeiros. Ou seja, essa consulta corresponde às linhas da 5ª à 9ª posição** da tabela 'Cidadao' quando ordenada por id em ordem crescente.
>
> Nesse exemplo, o comando irá realizar o seguinte processamento:
>
> **ID** |
> **Nome do Cidadão** |
> **Status do Registro** |
>
> 1 |
> Ana Silva |
> Ignorado (Offset 1) |
>
> 2 |
> Bruno Souza |
> Ignorado (Offset 2) |
>
> 3 |
> Carlos Lima |
> Ignorado (Offset 3) |
>
> 4 |
> Daniela Reis |
> Ignorado (Offset 4) |
>
> 5** |
> Eduardo Gomes** |
> 1º do LIMIT** |
>
> 6** |
> Fernanda Costa** |
> 2º do LIMIT** |
>
> 7** |
> Gabriel Alves** |
> 3º do LIMIT** |
>
> 8** |
> Helena Meireles** |
> 4º do LIMIT** |
>
> 9** |
> Ítalo Santos** |
> 5º do LIMIT** |
>
> 10 |
> Julia Rocha |
> Não faz parte do limite |
>
> 11 |
> Kleber Vaz |
>
> Não faz parte do limite
>
> |
>
> 12 |
> Luana Dias |
>
> Não faz parte do limite
>
> |
>
> O resultado do comando seria:
>
> id |
> nome |
>
> 5 |
> Eduardo Lima |
>
> 6 |
> Fernanda Alves |
>
> 7 |
> Gustavo Pereira |
>
> 8 |
> Helena Martins |
>
> 9 |
> Igor Carvalho |
>
> Portanto, no PostgreSQL, a forma padrão de paginação é através dos comandos LIMIT e OFFSET. Logo, para retornar 20 registros após pular os 40 primeiros**, deve ser usado o LIMIT 20 OFFSET 40.
>
> **e) ** FETCH 20 ROWS OFFSET 40 - ERRADA - Embora o padrão SQL ANSI utilize a cláusula FETCH FIRST n ROWS ONLY, ela é usada pelo banco de dados Oracle. Conforme explicado, o PostgreSQL utiliza o comando LIMIT.
>
> Fonte:
>
> - https://www.w3schools.com/sql/sql_top.asp

### Q5 · #3996474 · FGV Auditor Fiscal de Controle Externo (TCE-SC) 2026 · errou

Um Auditor do TCE-SC está analisando uma base de dados de pagamentos governamentais para identificar possíveis duplicidades. Ele precisa criar uma consulta que retorne apenas os pagamentos cujo valor seja superior à média de pagamentos daquele mesmo órgão no mês correspondente.

Para realizar essa análise de forma otimizada, legível, utilizando o SQL Server (T-SQL), o recurso de linguagem, entre os apresentados a seguir, mais indicado para isolar a lógica da média por órgão antes da consulta principal, é

- **A)** utilizar uma VIEW temporária indexada. ← marcou
- **B)** utilizar uma Common Table Expression. ✅
- **C)** aplicar um CROSS JOIN entre a tabela de pagamentos e a de órgãos.
- **D)** criar um CURSOR para iterar sobre cada linha da tabela.
- **E)** utilizar a função DATEDIFF dentro de um WHERE simples.

Gabarito: **B**

### Q6 · #3258686 · FGV Auditor de Controle Externo (TCE RR) 2025 · acertou

Na linguagem SQL, funções de agregação são utilizadas para resumir informações de várias tuplas em uma síntese de tupla única.

As opções a seguir apresentam exemplos de funções de agregação, **à exceção de uma**. Assinale-a.

- **A)** SUM.
- **B)** MIN.
- **C)** AVG.
- **D)** COUNT.
- **E)** HAVING. ✅ ← marcou

Gabarito: **E**

> [!quote]- Comentário do TEC
> **Gabarito: LETRA E.**
>
> As funções de agregação em SQL são utilizadas para executar cálculos sobre um conjunto de valores e retornar um único valor. Elas são amplamente empregadas em operações que envolvem resumo de dados, como cálculos de médias, totais, contagem de itens, identificação de valores máximos ou mínimos, entre outros. Essas funções são essenciais para análises e relatórios dentro de um banco de dados, especialmente quando usadas em conjunto com a cláusula 'GROUP BY', que permite agrupar os dados antes da agregação.
>
> **Vejamos em mais detalhes as funções de agregação existentes em SQL nas alternativas abaixo:**
>
> **Para melhor entender as funções abaixo, vamos supor a existência da seguinte tabela:**
>
> **n** |
>
> 3 |
>
> 5 |
>
> 3 |
>
> NULL |
>
> 4 |
>
> 10 |
>
> **Perceba que incluímos um valor nulo na coluna 'n' para verificar o resultado dos cálculos. Obs.: vale ressaltar que diferentes SGBDs podem realizar o cálculo de diferentes formas. **
>
> **a) ** SUM. - CORRETA - A função SUM() é utilizada para realizar a soma dos valores da coluna indicada. Por exemplo, considerando a tabela acima, poderíamos utilizar o seguinte comando:
>
> **SELECT SUM(n) FROM tabela;**
>
> A execução do comando teria o resultado abaixo:
>
> **SUM(n)** |
>
> 25 |
>
> O resultado será esse pois a soma dos registros da linha 'n' é feita da seguinte maneira:
>
> **3 + 5 + 3 + 4 + 10 **= **25**
>
> **Perceba que o valor nulo foi desconsiderado pelo cálculo.**
>
> **b) ** MIN. - CORRETA - A função MIN(), por sua vez, permitir retornar o menor valor da coluna indicada. Por exemplo, considerando a tabela inicial, poderíamos utilizar o seguinte comando:
>
> **SELECT MIN(n) FROM tabela;**
>
> A função iria percorrer a tabela até encontrar o menor valor existente, retornando:
>
> **MIN(n)** |
>
> 3 |
>
> **Perceba que o valor nulo não é considerado.**
>
> **c) ** AVG. - CORRETA - A função AVG() possibilita calcular a média aritmética dos valores da coluna indicada. Considerando novamente a tabela indicada acima, poderíamos utilizar o seguinte comando:
>
> **SELECT AVG(n) FROM tabela;**
>
> A execução do comando teria o resultado abaixo:
>
> **AVG(n)** |
>
> 5.0 |
>
> O resultado será esse pois a média dos registros da linha 'n' é feita da seguinte maneira:
>
> **(3 + 5 + 3 + 4 + 10) / 5 =**
>
> **25 / 5** =
>
> **5.0**
>
> **Perceba que o valor nulo foi desconsiderado pelo cálculo.**
>
> **d) ** COUNT. - CORRETA - A função COUNT() permite contar o número de registros (linhas) considerados. Por exemplo, a execução do comando:
>
> **SELECT COUNT(n) FROM tabela;**
>
> Teria o seguinte resultado:
>
> **COUNT(n)** |
>
> 5 |
>
> Isso acontece pois existem 5 registros não nulos na coluna 'n'.
>
> Entretanto, caso utilizássemos o cálculo: **SELECT COUNT(*) FROM tabela; **o resultado seria diferente. Nessa situação o resultado seria:
>
> **COUNT(*)** |
>
> 6 |
>
> Isso acontece porque, diferente de **'COUNT(n)'**, o '**COUNT(*)**' conta todas as linhas, mesmo que o valor seja NULL.
>
> **e) ** HAVING. - ERRADA - Por fim, a cláusula **HAVING **não é uma função de agregação. Na realidade, 'HAVING' é uma cláusula** usada para filtrar resultados após o uso de funções de agregação**, geralmente em conjunto com 'GROUP BY'.
>
> Por exemplo, poderíamos utilizar o comando:
>
> **SELECT n FROM tabela GROUP BY n HAVING COUNT(n) > 1**
>
> O HAVING, nessa situação, iria filtrar os resultados após o 'GROUP BY n', considerando apenas os casos onde a contagem seja maior que 1. Ou seja, isso retornaria apenas os valores de 'n' que se repetem. Na situação apresentada, seria retornado o resultado:
>
> **n** |
>
> 3 |

### Q7 · #3401337 · FGV Auditor Fiscal (SEFAZ PR) 2025 · acertou

Filtrar dados no SQL é essencial para extrair informações relevantes, reduzir o volume de resultados e melhorar o desempenho das consultas.

Acerca desse cenário, avalie as afirmativas a seguir e assinale (**V**) para a verdadeiras e (**F**) para a falsa.

( ) A cláusula WHERE pode filtrar as linhas antes da agregação (ou seja, antes do GROUP BY).

( ) A cláusula HAVING filtra os grupos depois da agregação.

( ) Não é possível usar funções agregadas como SUM() e AVG() na cláusula WHERE, mas é permitido na cláusula HAVING.

As afirmativas são, respectivamente,

- **A)** F – F – F.
- **B)** F – V – V.
- **C)** V – V – F.
- **D)** V – F – V.
- **E)** V – V – V. ✅ ← marcou

Gabarito: **E**

> [!quote]- Comentário do TEC
> **(V) A cláusula WHERE pode filtrar as linhas antes da agregação (ou seja, antes do GROUP BY).**
>
> **VERDADEIRA.** Em consultas SQL, a cláusula **WHERE** é aplicada antes do agrupamento (**GROUP BY**) e atua diretamente sobre as linhas individuais da tabela original, filtrando os registros que serão considerados no agrupamento. Já a cláusula **HAVING** é aplicada após o agrupamento e permite filtrar os resultados com base nos valores agregados dos grupos formados.
>
> **Segundo a DBVis:**
>
> Especificamente, esta é a principal diferençaentre SQL HAVING e SQL WHERE:
>
> - **WHERE pode filtrar linhas individuais antes de agrupar e agregar;**
>
> - HAVING pode filtrar linhas agrupadas ou valores agregados após o agrupamento e a agregação terem sido realizados.
>
> **Portanto, pode ser usada para restringir quais registros serão incluídos no agrupamento.**
>
> **(V) A cláusula HAVING filtra os grupos depois da agregação.**
>
> **VERDADEIRA.** A cláusula **HAVING** é executada após o **GROUP BY **e permite filtrar os resultados de funções agregadas aplicadas sobre esses grupos.
>
> **Conforme o DBVis:**
>
> A cláusula **SQL HAVING** é usada em conjunto com a cláusula **GROUP BY **para filtrar os resultados de uma consulta com base em valores agrupados. O **HAVING** foi adicionado ao SQL para superar a limitação da cláusula **WHERE**.
>
> Especificamente, esta é a principal diferençaentre SQL HAVING e SQL WHERE:
>
> - WHERE pode filtrar linhas individuais antes de agrupar e agregar;
>
> - **HAVING pode filtrar linhas agrupadas ou valores agregados após o agrupamento e a agregação terem sido realizados.**
>
> **(V) Não é possível usar funções agregadas como SUM() e AVG() na cláusula WHERE, mas é permitido na cláusula HAVING.**
>
> **VERDADEIRA.** A cláusula **WHERE** não aceita funções agregadas como **AVG()** e **SUM()**, pois é aplicada antes da agregação. Por outro lado, essas funções são comumente utilizadas em **HAVING** para aplicar condições aos grupos já formados.
>
> **Segundo a InterSystems:**
>
> A função de agregação AVG retorna a média dos valores de uma expressão. [...] **AVG pode aparecer em uma lista SELECT ou em uma cláusula HAVING, juntamente com valores de campos comuns.** **AVG não pode ser usado em uma cláusula WHERE.**
>
> **Fonte: **InterSystems Documentation – **AVG (SQL)**
>
> **Fonte:** DBVis - **Cláusula HAVING do SQL: O Guia Definitivo**
>
> **GABARITO: LETRA E**

### Q8 · #3235029 · FGV Auditor de Controle Externo (TCE-PI) 2025 · errou

Em um banco de dados SQL, suponha que existe uma tabela chamada Vendas com as colunas VendaID, VendedorID e ValorVenda.

Para listar, sem duplicatas, os VendedorID de todos os vendedores que tenham realizado vendas superiores ao valor de 10.000, poderíamos usar a seguinte consulta:

- **A)** SELECT VendedorID FROM Vendas WHERE ValorVenda > 10000;
- **B)** SELECT DISTINCT VendedorID FROM Vendas GROUP BY VendedorID HAVING ValorVenda > 10000; ← marcou
- **C)** SELECT VendedorID FROM Vendas WHERE SUM(ValorVenda) > 10000;
- **D)** SELECT DISTINCT VendedorID FROM Vendas WHERE ValorVenda > 10000; ✅
- **E)** SELECT VendedorID FROM Vendas WHERE MAX(ValorVenda) > 10000 GROUP BY VendedorID;

Gabarito: **D**

> [!quote]- Comentário do TEC
> **Gabarito: LETRA D.**
>
> Para facilitar o entendimento da questão e das alternativas, vamos considerar a tabela VENDAS abaixo:
>
> VENDAS
>
> VendaID |
> VendedorID |
> ValorVenda |
>
> 1 |
> 101 |
> 5000 |
>
> 2 |
> 102 |
> 15000 |
>
> 3 |
> 102 |
> 20000 |
>
> 4 |
> 103 |
> 8000 |
>
> 5 |
> 104 |
> 12000 |
>
> **Considerando os registros e a tabela acima, vamos avaliar as alternativas:**
>
> **a) **
>
> SELECT VendedorID FROM Vendas
>
> WHERE ValorVenda > 10000;
>
> - ERRADA -
>
> O comando dessa alternativa filtra corretamente as vendas acima de 10.000, mas não remove duplicatas.
>
> Para os dados apresentados inicialmente, teríamos o seguinte resultado:
>
> VendedorID |
>
> 102 |
>
> 102 |
>
> 104 |
>
> Portanto, está errada, pois o enunciado exige "sem duplicatas".
>
> **b) **
>
> SELECT DISTINCT VendedorID FROM Vendas
>
> GROUP BY VendedorID
>
> HAVING ValorVenda > 10000;
>
> - ERRADA -
>
> a {
> text-decoration: none;
> color: #464feb;
> }
> tr th, tr td {
> border: 1px solid #e6e6e6;
> }
> tr th {
> background-color: #f5f5f5;
> }
>
> Após o GROUP BY, a coluna ValorVenda deixa de estar disponível individualmente. Em SQL padrão, a cláusula HAVING deve usar uma função de agregação (SUM, MAX, AVG, etc.) ou uma coluna agrupada.
>
> a {
> text-decoration: none;
> color: #464feb;
> }
> tr th, tr td {
> border: 1px solid #e6e6e6;
> }
> tr th {
> background-color: #f5f5f5;
> }
>
> O correto seria algo como:
>
> a {
> text-decoration: none;
> color: #464feb;
> }
> tr th, tr td {
> border: 1px solid #e6e6e6;
> }
> tr th {
> background-color: #f5f5f5;
> }
>
> HAVING MAX(ValorVenda) > 10000
>
> **Portanto, a alternativa apresenta erro sintático no comando **e o** comando não pode ser executado.**
>
> **c) **
>
> SELECT VendedorID FROM Vendas
>
> WHERE SUM(ValorVenda) > 10000;
>
> - ERRADA -
>
> a {
> text-decoration: none;
> color: #464feb;
> }
> tr th, tr td {
> border: 1px solid #e6e6e6;
> }
> tr th {
> background-color: #f5f5f5;
> }
>
> Funções de agregação como SUM() não podem ser usadas diretamente na cláusula WHERE. O correto seria utilizar GROUP BY e HAVING.
>
> **Dessa forma, a alternativa apresenta erro sintático no comando **e o** comando não pode ser executado.**
>
> **d) **
>
> SELECT DISTINCT VendedorID FROM Vendas
>
> WHERE ValorVenda > 10000;
>
> - CORRETA -
>
> O comando inicia selecionando os dados da tabela **Vendas** através do trecho:
>
> a {
> text-decoration: none;
> color: #464feb;
> }
> tr th, tr td {
> border: 1px solid #e6e6e6;
> }
> tr th {
> background-color: #f5f5f5;
> }
>
> FROM Vendas
>
> a {
> text-decoration: none;
> color: #464feb;
> }
> tr th, tr td {
> border: 1px solid #e6e6e6;
> }
> tr th {
> background-color: #f5f5f5;
> }
>
> Nesse momento, o resultado provisório do comando corresponde a todos os registros existentes na tabela.
> a {
> text-decoration: none;
> color: #464feb;
> }
> tr th, tr td {
> border: 1px solid #e6e6e6;
> }
> tr th {
> background-color: #f5f5f5;
> }
>
> O resultado provisório é:
>
> VendaID |
> VendedorID |
> ValorVenda |
>
> 1 |
> 101 |
> 5000 |
>
> 2 |
> 102 |
> 15000 |
>
> 3 |
> 102 |
> 20000 |
>
> 4 |
> 103 |
> 8000 |
>
> 5 |
> 104 |
> 12000 |
>
> a {
> text-decoration: none;
> color: #464feb;
> }
> tr th, tr td {
> border: 1px solid #e6e6e6;
> }
> tr th {
> background-color: #f5f5f5;
> }
>
> Após, o filtro **WHERE** é aplicado através do trecho:
>
> a {
> text-decoration: none;
> color: #464feb;
> }
> tr th, tr td {
> border: 1px solid #e6e6e6;
> }
> tr th {
> background-color: #f5f5f5;
> }
>
> WHERE ValorVenda > 10000
>
> a {
> text-decoration: none;
> color: #464feb;
> }
> tr th, tr td {
> border: 1px solid #e6e6e6;
> }
> tr th {
> background-color: #f5f5f5;
> }
>
> Esse filtro selecionará apenas os registros cujos valores de venda sejam superiores a 10.000. O resultado temporário passa a ser:
>
> VendaID |
> VendedorID |
> ValorVenda |
>
> 2 |
> 102 |
> 15000 |
>
> 3 |
> 102 |
> 20000 |
>
> 5 |
> 104 |
> 12000 |
>
> a {
> text-decoration: none;
> color: #464feb;
> }
> tr th, tr td {
> border: 1px solid #e6e6e6;
> }
> tr th {
> background-color: #f5f5f5;
> }
>
> Observe que o vendedor **102** aparece duas vezes, pois realizou duas vendas superiores a 10.000.
>
> a {
> text-decoration: none;
> color: #464feb;
> }
> tr th, tr td {
> border: 1px solid #e6e6e6;
> }
> tr th {
> background-color: #f5f5f5;
> }
>
> Por fim, ocorre a projeção das colunas solicitadas através do trecho:
>
> a {
> text-decoration: none;
> color: #464feb;
> }
> tr th, tr td {
> border: 1px solid #e6e6e6;
> }
> tr th {
> background-color: #f5f5f5;
> }
>
> SELECT DISTINCT VendedorID
>
> a {
> text-decoration: none;
> color: #464feb;
> }
> tr th, tr td {
> border: 1px solid #e6e6e6;
> }
> tr th {
> background-color: #f5f5f5;
> }
>
> Inicialmente, seriam retornados apenas os valores da coluna **VendedorID**:
>
> VendedorID |
>
> 102 |
>
> 102 |
>
> 104 |
>
> a {
> text-decoration: none;
> color: #464feb;
> }
> tr th, tr td {
> border: 1px solid #e6e6e6;
> }
> tr th {
> background-color: #f5f5f5;
> }
>
> Entretanto, a palavra-chave **DISTINCT** elimina valores duplicados, mantendo apenas ocorrências únicas.
>
> Com isso, o resultado final do comando será:
>
> VendedorID |
>
> 102 |
>
> 104 |
>
> Portanto, a consulta retorna, sem duplicatas, os identificadores dos vendedores que realizaram pelo menos uma venda com valor superior a **10.000**, atendendo exatamente ao que foi solicitado pelo enunciado.
>
> **e) **
>
> SELECT VendedorID FROM Vendas
>
> WHERE MAX(ValorVenda) > 10000
>
> GROUP BY VendedorID;
>
> - ERRADA -
>
> Assim como outras alternativas, essa alternativa usa a função MAX() que é função de agregação e não pode ser usada no WHERE.
>
> a {
> text-decoration: none;
> color: #464feb;
> }
> tr th, tr td {
> border: 1px solid #e6e6e6;
> }
> tr th {
> background-color: #f5f5f5;
> }
>
> **Logo, a alternativa apresenta erro sintático no comando **e o** comando não pode ser executado.**
>
> a {
> text-decoration: none;
> color: #464feb;
> }
> tr th, tr td {
> border: 1px solid #e6e6e6;
> }
> tr th {
> background-color: #f5f5f5;
> }
>
> a {
> text-decoration: none;
> color: #464feb;
> }
> tr th, tr td {
> border: 1px solid #e6e6e6;
> }
> tr th {
> background-color: #f5f5f5;
> }
>
> a {
> text-decoration: none;
> color: #464feb;
> }
> tr th, tr td {
> border: 1px solid #e6e6e6;
> }
> tr th {
> background-color: #f5f5f5;
> }
>
> a {
> text-decoration: none;
> color: #464feb;
> }
> tr th, tr td {
> border: 1px solid #e6e6e6;
> }
> tr th {
> background-color: #f5f5f5;
> }
>
> a {
> text-decoration: none;
> color: #464feb;
> }
> tr th, tr td {
> border: 1px solid #e6e6e6;
> }
> tr th {
> background-color: #f5f5f5;
> }
>
> a {
> text-decoration: none;
> color: #464feb;
> }
> tr th, tr td {
> border: 1px solid #e6e6e6;
> }
> tr th {
> background-color: #f5f5f5;
> }

### Q9 · #3235091 · FGV Auditor de Controle Externo (TCE-PI) 2025 · acertou

Visando otimizar uma consulta em SQL, o desenvolvedor implementa uma subconsulta com o objetivo de eliminar registros redundantes existentes em uma tabela.

Consequentemente, ele deverá empregar a cláusula

- **A)** INTERSECT.
- **B)** DISTINCT. ✅ ← marcou
- **C)** UNION.
- **D)** VIEW.
- **E)** WITH.

Gabarito: **B**

> [!quote]- Comentário do TEC
> **Gabarito: LETRA B.**
>
> **a) ** INTERSECT. - ERRADA - INTERSECT é um operador de conjunto que retorna apenas as linhas que estão presentes em ambos os resultados de duas consultas SELECT.
>
> A sintaxe básica do comando é:
>
> SELECT coluna FROM tabela1
>
> **INTERSECT **
>
> SELECT coluna FROM tabela2;
>
> Um exemplo para entendimento prático seria:
>
> Tabela_A
>
> nome |
>
> Ana |
>
> Bruno |
>
> Tabela_B
>
> nome |
>
> Bruno |
>
> Carlos |
>
> Poderíamos realizar a consulta a seguir sobre essas tabelas:
>
> SELECT nome FROM A
>
> **INTERSECT**
>
> SELECT nome FROM B;
>
> O resultado seria:
>
> nome |
>
> Bruno |
>
> Portanto, o operador INSERSECT encontra interseção entre consultas, não elimina duplicidade dentro da mesma tabela**.
>
> **b) ** DISTINCT.- CORRETA - O DISTINCT é uma cláusula usada no SELECT para retornar apenas valores únicos**, eliminando duplicidades no resultado de uma consulta em uma tabela.
>
> A sintaxe básica da cláusula é:
>
> **SELECT DISTINCT coluna1, coluna2
>
> FROM nome_tabela;**
>
> Para melhor entender o comando, vamos considerar uma tabela chamada 'FUNCIONARIOS', conforme abaixo:
>
> FUNCIONARIOS
>
> id |
> nome |
> setor |
>
> 1 |
> Ana |
> RH |
>
> 2 |
> Bruno |
> TI |
>
> 3 |
> Carlos |
> TI |
>
> 4 |
> Ana |
> RH |
>
> Um comando que utilize o DISTINCT poderia realizar uma consulta da seguinte maneira, buscando o nome e o setor dos funcionários presentes na tabela de forma distinta:
>
> **SELECT DISTINCT nome, setor FROM funcionarios;**
>
> O resultado seria:
>
> nome |
> setor |
>
> Ana |
> RH |
>
> Bruno |
> TI |
>
> Carlos |
> TI |
>
> Note que 'Ana' do setor 'RH' aparece duas vezes na tabela original (registros 1 e 4). No entanto, no resultado da consulta ela foi omitida, pois o DISTINCT selecionou apenas os dados que não possuem nome e setor repetidos.
>
> **c) ** UNION.- ERRADA - O operador UNION tem como objetivo combinar resultados de dois SELECTs, removendo duplicidades entre eles.
>
> A sintaxe básica para o comando é:
>
> **SELECT coluna FROM tabela1
>
> UNION
>
> SELECT coluna FROM tabela2;**
>
> Como exemplo, vamos considerar as tabelas abaixo:
>
> Tabela_A
>
> nome |
>
> Ana |
>
> Bruno |
>
> Tabela_B
>
> nome |
>
> Bruno |
>
> Carlos |
>
> SELECT nome FROM Tabela_A
>
> **UNION**
>
> SELECT nome FROM Tabela_B;
>
> O resultado para o comando seria:
>
> nome |
>
> Ana |
>
> Bruno |
>
> Carlos |
>
> Embora o operador UNION** elimine registros redundantes ao combinar os resultados de duas consultas distintas, ele atua como um operador de conjunto (binário). Portanto, não é a ferramenta adequada para tratar a duplicidade dentro de uma única consulta ou subconsulta, como exige o enunciado.
>
> **d) ** VIEW.- ERRADA - Uma visão (view)** é uma tabela virtual baseada em uma consulta.
>
> Mais especificamente, uma View é como uma "consulta salva". Em vez de escrever um SELECT complexo toda as vezes que é necessária uma consulta, é possível criar uma View e a consulta como se fosse uma tabela comum.
>
> Por sua vez, uma view materializada é uma View que armazena fisicamente os dados da consulta, sendo atualizada periodicamente conforme configuração da View e do SGBD, agindo de forma diferente de uma View comum que executa o comando nos dados da tabela base toda vez que é chamada.
>
> **Portanto, views apenas armazenam consultas.**
>
> **e) ** WITH.- ERRADA - WITH, na verdade, é uma cláusula usada para criar CTE (Common Table Expressions),** subconsultas nomeadas temporárias.
>
> Uma sintaxe possível para o comando seria:
>
> **WITH consulta_temp AS (
>
> SELECT coluna FROM tabela
>
> )
>
> SELECT * FROM consulta_temp;**
>
> Na verdade, as CTEs servem para organizar consultas complexas, não para eliminar duplicidade diretamente.

### Q10 · #3401358 · FGV Auditor Fiscal (SEFAZ PR) 2025 · errou

Considere a tabela funcionarios, que possui os campos id (inteiro), nome (texto), salario (numérico) e comissao (numérico).

**Sobre o tratamento de valores faltantes em SQL, analise as afirmativas a seguir.**

**I**. A instrução SELECT COUNT(salario) FROM funcionarios; conta todos os registros da tabela funcionarios.

**II**. A expressão NULLIF(comissao, 0) retorna NULL apenas quando o valor de comissao é exatamente igual a zero.

**III**. A cláusula WHERE nome <> NULL é adequada para retornar todos os nomes não nulos em uma tabela.

Está **correto **o que se afirma em

- **A)** **I**, apenas.
- **B)** **II**, apenas. ✅
- **C)** **I **e** II**, apenas.
- **D)** **II **e** III**, apenas. ← marcou
- **E)** **I**,** II **e** III**.

Gabarito: **B**

> [!quote]- Comentário do TEC
> id |
> nome |
> salario |
> comissao |
>
> 1 |
> ANA |
> 3000 |
> 0 |
>
> 2 |
> JOÃO |
> NULL |
> 100 |
>
> 3 |
> MARIA |
> 4500 |
> NULL |
>
> 4 |
> NULL |
> 2500 |
> 0 |
>
> **I. A instrução SELECT COUNT(salario) FROM funcionarios; conta todos os registros da tabela funcionarios.**
>
> **ERRADO. **A instrução **SELECT** pertence à categoria DML (Data Manipulation Language) e é utilizada para recuperar dados de uma tabela. A função **COUNT()** é uma função agregadora que contabiliza apenas os valores não nulos em uma coluna específica. Assim, **COUNT(salario)** retorna a quantidade de registros onde o campo salario possui um valor diferente de **NULL**. **Para contar todos os registros da tabela, independentemente da presença de valores nulos, utiliza-se COUNT(*).**
>
> **Conforme o Datacamp:**
>
> A **COUNT()** função retorna o número de linhas que correspondem a um critério. [...]
>
> A sintaxe **COUNT(*)** nos permite contar o número de linhas em uma tabela
>
> **II. A expressão NULLIF(comissao, 0) retorna NULL apenas quando o valor de comissao é exatamente igual a zero.**
>
> **CORRETO.** O **NULLIF** é uma função condicional SQL que compara dois valores. Se ambos forem iguais, a função retorna **NULL**; caso contrário, retorna o primeiro valor. Assim, **NULLIF(comissao, 0)** retornará **NULL** apenas se o valor da coluna comissao for exatamente igual a 0; caso contrário, retornará o valor original da comissao.
>
> **Conforme o W3Schools:**
>
> A função **NULLIF() **retorna **NULL** se duas expressões forem iguais, caso contrário, retorna a primeira expressão.
>
> Sintaxe
>
> **NULLIF (expr1, expr2)**
>
> **III. A cláusula WHERE nome <> NULL é adequada para retornar todos os nomes não nulos em uma tabela.**
>
> **ERRADO.** A cláusula WHERE faz parte da linguagem DML e é usada para filtrar registros com base em uma condição. No entanto, no SQL, comparações diretas com **NULL** utilizando operadores como **=** ou **<>** não produzem resultados válidos, pois **NULL** representa um valor desconhecido. Para testar a presença ou ausência de **NULL**, utiliza-se a sintaxe** IS NULL** ou **IS NOT NULL**. Portanto, o correto seria **WHERE nome IS NOT NULL** para retornar todos os nomes não nulos.
>
> **Conforme o W3Schools:**
>
> Um campo com valor **NULL** é um campo sem valor. [...]
>
> Não é possível testar valores **NULL** com operadores de comparação, como **=**, **<** ou **<>**.
>
> Teremos que usar os operadores **IS NULL** e **IS NOT NULL** em vez disso.
>
> **Fonte: **Datacamp - **Função SQL COUNT()**
>
> **Fonte: **W3Schools - **Função NULLIF() do SQL Server**
>
> **Fonte: **W3Schools - **SQL NULL Values**
>
> Assim, apenas II está CORRETO.
>
> **GABARITO: LETRA B.**

### Q11 · #3401341 · FGV Auditor Fiscal (SEFAZ PR) 2025 · errou

Em consultas SQL que envolvem funções agregadas, é essencial compreender a sintaxe e a lógica no uso das cláusulas relevantes.

Considere uma tabela chamada funcionarios, que possui os seguintes campos: id (inteiro), nome (texto), salario (numérico), e departamento (texto).

Deseja-se escrever uma consulta que liste os departamentos cujo salário médio dos funcionários seja superior a 3000. Assinale a alternativa que apresenta a consulta SQL com sintaxe correta para esse caso.

- **A)** SELECT departamento, AVG(salario) FROM funcionarios WHERE AVG(salario) > 3000 GROUP BY departamento; ← marcou
- **B)** SELECT departamento, AVG(salario) FROM funcionarios GROUP BY departamento WHERE AVG(salario) > 3000;
- **C)** SELECT departamento, AVG(salario) FROM funcionarios GROUP BY AVG(salario) HAVING AVG(salario) > 3000;
- **D)** SELECT departamento, AVG(salario) FROM funcionarios GROUP BY departamento HAVING AVG(salario) > 3000; ✅
- **E)** SELECT departamento, AVG(salario) FROM funcionarios HAVING AVG(salario) > 3000;

Gabarito: **D**

> [!quote]- Comentário do TEC
> Podemos dividir todas as consultas em duas partes: a primeira, responsável pela seleção, e a segunda responsável por filtrar os dados.
>
> Em todos os itens, a primeira parte da consulta é constante, e faz uma seleção na tabela de funcionários pela coluna departamento e salario, o qual possui uma cláusula AVG, responsável por calcular a média dessa coluna.
>
> **No entanto, para que o filtro seja aplicado sobre os dados agregados, como o AVG(salario), devemos utilizar a seguinte estrutura na segunda parte da consulta:**
>
> **a) SELECT departamento, AVG(salario) FROM funcionarios WHERE AVG(salario) > 3000 GROUP BY departamento;**
>
> **ERRADO.** O segundo trecho da consulta utiliza **WHERE AVG(salario) > 3000**, mas a cláusula **WHERE** não pode ser usada para filtrar resultados de funções agregadas como **AVG**, pois atua antes da agregação dos dados. Ou seja, **WHERE** filtra linhas individuais da tabela original antes de qualquer agrupamento. Já o filtro de valores resultantes de funções como **AVG()**, **SUM()**, **COUNT()** ou **MAX() **deve ser feito com a cláusula **HAVING**, que é aplicada após o agrupamento definido pelo **GROUP BY**.
>
> **Segundo o InterSystems:**
>
> A função de agregação AVG retorna a média dos valores de expression. Normalmente, expression é o nome de um campo (ou uma expressão contendo um ou mais nomes de campo) nas múltiplas linhas retornadas por uma consulta. [...]
>
> **AVG não pode ser usado em uma cláusula WHERE .**
>
> **b) SELECT departamento, AVG(salario) FROM funcionarios GROUP BY departamento WHERE AVG(salario) > 3000;**
>
> **ERRADO.** Conforme citado, a cláusula **WHERE** não pode referenciar **AVG(salario)**.
>
> **c) SELECT departamento, AVG(salario) FROM funcionarios GROUP BY AVG(salario) HAVING AVG(salario) > 3000;**
>
> **ERRADO. **A consulta utiliza o agrupamento baseado na média de salário. No entanto, a cláusula **GROUP BY** deve agrupar com base em colunas da tabela (departamento neste caso), e não por função agregada como **AVG(salario)**.
>
> **d) SELECT departamento, AVG(salario) FROM funcionarios GROUP BY departamento HAVING AVG(salario) > 3000;**
>
> **CORRETO. **O cálculo de média é feito por agrupamento do campo departamento, onde a cláusula **HAVING** filtra apenas os grupos cujo **AVG(salario) **seja maior que **3000**.
>
> **De acordo com o InterSystems:**
>
> O **AVG** pode ser usado em uma consulta ou subconsulta **SELECT** que faça referência a uma tabela ou exibição.
>
> **O AVG pode aparecer em uma lista SELECT ou em uma cláusula HAVING, juntamente com valores de campos comuns.**
>
> **e) SELECT departamento, AVG(salario) FROM funcionarios HAVING AVG(salario) > 3000;**
>
> **ERRADO.** A consulta não utiliza a cláusula **GROUP BY**, que é obrigatória quando uma função agregada como **AVG** é usada junto de uma coluna que não está encapsulada em função agregada (departamento).
>
> **Fonte:** InterSystems Documentation - AVG (SQL)
>
> **GABARITO: LETRA D.**

### Q12 · #3251522 · FGV Analista Administrativo (TCE-RR) 2025 · acertou

O código DDL abaixo cria três tabelas em um banco de dados relacional:

CREATE TABLE Velejadores (

vid INTEGER PRIMARY KEY,

nome VARCHAR(100),

idade INTEGER

);

CREATE TABLE Barcos (

bid INTEGER PRIMARY KEY,

nome VARCHAR(50),

modelo VARCHAR(50)

);

CREATE TABLE Reservas (

vid INTEGER,

bid INTEGER,

data DATE,

PRIMARY KEY (vid, bid),

FOREIGN KEY (vid) REFERENCES Velejadores(vid),

FOREIGN KEY (bid) REFERENCES Barcos(bid)

);

Considerando as tabelas acima, a seguinte consulta foi realizada:

SELECT V.nome FROM Velejadores V

WHERE NOT EXISTS (

(SELECT B.bid FROM Barcos B)

EXCEPT

(SELECT R.bid FROM Reservas R

WHERE R.vid = V.vid)

);

O retorno da consulta foram os nomes

- **A)** dos velejadores que possuem reservas para todos os barcos. ✅ ← marcou
- **B)** dos barcos que não possuem reservas.
- **C)** dos velejadores que não possuem reservas.
- **D)** dos velejadores que possuem reserva para mais de um barco.
- **E)** dos barcos que possuem reservas feitas por todos os velejadores.

Gabarito: **A**

### Q13 · #3387638 · FGV Analista do Ministério Público da União 2025 · errou

Observe os registros incluídos na tabela Processo pelo seguinte script SQL:

INSERT INTO Processo (processoID, descricao)

VALUES (1, 'Tributário');

INSERT INTO Processo (processoID, descricao)

VALUES (2, 'Divórcio');

INSERT INTO Processo (processoID, descricao)

VALUES (3, 'Trabalhista');

SELECT * FROM PROCESSO;

Para consultar apenas os Processos (Processo) que possuem o termo “trabalhista” no campo descrição (descricao), deve-se complementar a consulta com a cláusula WHERE e a seguinte condição:

- **A)** descricao = 'trabalhista'; ← marcou
- **B)** descricao ilike 'trabalhista'; ✅
- **C)** '_trabalhista_' != descricao;
- **D)** '%trabalhista%' IN descricao;
- **E)** POSITION('trabalhista' IN descricao);

Gabarito: **B**

> [!quote]- Comentário do TEC
> **Gabarito: LETRA B.**
>
> De maneira geral, o comando 'SELECT' é amplamente utilizado para realizar consultas em bancos de dados. Por exemplo, para buscar todos os dados em uma tabela fictícia 'EMPREGADO' considerando que a coluna 'genero' seja igual a 'M' (masculino) e a coluna idade maior que 20 anos, utilizamos o seguinte comando:
>
> SELECT *
>
> FROM empregado
>
> WHERE genero = 'M' AND idade > 20;
>
> Além disso, o operador LIKE oferece ainda algumas possibilidades adicionais quando forem consideradas cadeias de caracteres em uma pesquisa de dados. O operador LIKE é utilizado para verificar se uma determinada sequência de caracteres corresponde a um padrão específico. Esse padrão pode conter caracteres normais, que precisam ser exatamente iguais aos caracteres na sequência de caracteres a ser verificada, e também pode conter caracteres chamados de curinga (conforme alguns sites e autores), que correspondem a quaisquer fragmentos arbitrários na sequência de caracteres.
>
> Dessa forma, o uso do operador LIKE proporciona maior flexibilidade em comparação aos operadores de igualdade (=) e diferença (!=) quando se trata de verificar correspondências em cadeias de caracteres. Vejamos abaixo o operador LIKE e o uso dos caracteres curinga:
>
> Caractere curinga
>
> |
>
> Descrição
>
> |
>
> Exemplo
>
> |
>
> %
>
> |
>
> Qualquer cadeia de zero ou mais caracteres.
>
> |
>
> WHERE title LIKE '%computer%' localiza todos os títulos de livro com a palavra computer em qualquer lugar no título do livro.
>
> |
>
> _ (sublinhado)
>
> |
>
> Qualquer caractere único.
>
> |
>
> WHERE name LIKE '_ean' localiza todos os nomes de quatro letras que terminam com ean (Dean, Sean e assim por diante).
>
> |
>
> [ ]
>
> |
>
> Qualquer caractere único no intervalo [a-f] ou conjunto [abcdef] especificado.
>
> |
>
> WHERE name LIKE '[C-P]arsen' localiza os sobrenomes do autor que terminam com arsen e começam com qualquer caractere simples entre C e P, por exemplo Carsen, Larsen, Karsen e assim por diante. Em pesquisas de intervalo, os caracteres incluídos no intervalo podem variar de acordo com as regras de classificação da ordenação.
>
> |
>
> [^]
>
> |
>
> Qualquer caractere único que não esteja no intervalo [^a-f] ou conjunto [^abcdef] especificado.
>
> |
>
> WHERE name LIKE 'de[^l]%' localiza todos os sobrenomes de autor que comecem com de e a letra seguinte não seja l.
>
> |
>
> Dessa forma, utilizando o mesmo exemplo anterior, caso quiséssemos ainda buscar todos os empregados que tenham, além dos critérios mencionados, o nome iniciado por João, teríamos o seguinte comando:
>
> SELECT *
>
> FROM empregado
>
> WHERE genero = 'M'
>
> AND idade > 20
>
> AND nome LIKE 'João%';
>
> Em alguns sistemas gerenciadores de bancos de dados, especialmente no PostgreSQL, existe ainda o operador ILIKE** (Insensitive LIKE). Ele funciona de maneira semelhante ao operador LIKE**, porém realiza comparações sem diferenciar letras maiúsculas e minúsculas** (case-insensitive). Enquanto o operador LIKE** considera a diferença entre caracteres maiúsculos e minúsculos, o operador ILIKE** ignora essa distinção, tornando as consultas mais flexíveis quando não se deseja exigir uma correspondência exata quanto à capitalização dos caracteres.
>
> Por exemplo, considerando uma tabela de empregados, o comando:
>
> **SELECT * FROM empregado WHERE nome LIKE 'joão%';**
>
> poderá retornar resultados diferentes dependendo da configuração do banco de dados, pois o padrão informado inicia com letras minúsculas.
>
> Já utilizando o operador ILIKE**:
>
> **SELECT * FROM empregado WHERE nome ILIKE 'joão%';**
>
> serão localizados registros como:
>
> - João Silva
>
> - joão Pereira
>
> - JOÃO Santos
>
> - JoãO Almeida
>
> desde que os nomes comecem pela sequência "joão", independentemente da forma como as letras estejam escritas. Assim, o ILIKE** é especialmente útil em pesquisas realizadas por usuários, nas quais não se pode garantir o uso consistente de letras maiúsculas e minúsculas durante a digitação dos dados. É importante destacar que o operador ILIKE** não faz parte do padrão SQL ANSI e sua disponibilidade depende do sistema gerenciador de banco de dados utilizado.
>
> **Com base no conceito, vejamos as alternativas: **
>
> **a) ** descricao = 'trabalhista'; - ERRADA - Embora esse trecho de comando retorne o registro apresentado no exemplo (pois a descrição é exatamente "Trabalhista"), o operador = exige igualdade exata. A questão fala em processos que possuem o termo** "trabalhista", sugerindo uma busca textual, não necessariamente uma igualdade exata.
>
> **b) ** descricao ilike 'trabalhista'; - CORRETA - Conforme explicado acima, o operador ILIKE realiza comparação sem diferenciar maiúsculas e minúsculas, diferente do operador LIKE. Dessa forma, através do operador é possível encontrar padrões conforme citado pela questão:
>
> Trabalhista, trabalhista, TRABALHISTA ....
>
> No conjunto de dados fornecido pela questão, o operador retornará o registro:
>
> processoID |
> descricao |
>
> 3 |
> Trabalhista |
>
> **c) ** '_trabalhista_' != descricao; - ERRADA - A alternativa mistura caracteres curinga com o operador de diferença (!=). Além disso, a sintaxe não faz sentido para pesquisa de padrões.
>
> **d) ** '%trabalhista%' IN descricao; - ERRADA - O operador IN é utilizado para verificar se um valor exato pertence a uma lista de valores ou ao resultado de uma subconsulta (ex: WHERE descricao IN ('Tributário', 'Divórcio')). Ele não aceita caracteres curinga como o %. Para usar o %, o operador correto seria o LIKE, ILIKE, NOT LIKE, etc.
>
> **e) ** POSITION('trabalhista' IN descricao); - ERRADA - A função POSITION retorna a posição da substring, mas isoladamente não produz uma condição booleana para a cláusula WHERE que seria necessário para a questão.
>
> Mais especificamente, a função POSITION() é usada para encontrar a posição em que uma substring começa dentro de uma string maior. Ela retorna um valor numérico inteiro (geralmente baseado em 1 para o primeiro caractere) ou 0 se o texto não for encontrado

### Q14 · #3093349 · FGV Auditor Fiscal do Tesouro Municipal (Pref Nova Iguaçu) 2024 · acertou

Seja um banco de dados relacional especificado em SQL de uma empresa de correspondência entre clientes, instituições financeiras e empréstimos contratados por esses clientes nessas instituições, previamente implementado em um banco de dados como a seguir:

create table tb_cliente
(
id_cliente integer primary key,
num_cpf char(11) unique,
nome varchar(50) not null,
email varchar(20),
telefone varchar(20),
endereco varchar(100),
cidade varchar(20),
estado char(2)
);

create table tb_financeira
(
id_financeira integer primary key,
razao_social varchar(30) not null,
cidade varchar(30) not null,
estado char(2) not null
);

create table tb_emprestimo
(
id_financeira integer references tb_financeira,
id_cliente integer references tb_cliente,
valor real not null check(valor > 0),
dia integer not null check(dia >= 1 and dia <= 31),
mes integer not null check(mes >= 1 and mes <= 12),
ano integer not null check(ano >= 1980 and ano <= 2100),
primary key(id_financeira, id_cliente, dia, mes, ano)
);

**OBS**: Neste banco de dados, cadeias de caracteres (strings) são representadas envoltas em aspas simples.

Para a conferência de empréstimos realizada pelos clientes, os auditores dispõem da seguinte visão:

create view v_max_emp_cli(cli,ano,val) as

select c.nome, e.ano, count(e.valor)

from tb_cliente c, tb_emprestimo e

group by c.nome, e.ano

Um auditor deseja saber quais os clientes cujo nome termina em ‘MORAES’ no ano de 2024, utilizando essa estrutura de visão anteriormente apresentada.

Assinale a opção que apresenta a consulta que atende ao objetivo em tela, sabendo-se que os nomes dos clientes foram todos cadastrados utilizando-se exclusivamente caracteres alfabéticos maiúsculos.

- **A)** select c.nome from v_max_emp_cli where cli = '%MORAES' and ano = 2024
- **B)** select c.nome from v_max_emp_cli where cli LIKE '%MORAES%' and ano = 2024
- **C)** select cli from v_max_emp_cli where cli = '%MORAES' and ano = 2024
- **D)** select cli from v_max_emp_cli where cli like '%MORAES' and ano = 2024 ✅ ← marcou
- **E)** select cli from v_max_emp_cli where cli like '%MORAES%' and ano = 2024

Gabarito: **D**

> [!quote]- Comentário do TEC
> Questão sobre **Linguagem SQL (Structured Query Language).** Ela aborda especificamente a consulta a **Visões (Views) **e a utilização de operadores de filtragem de padrões de texto (operador LIKE). A questão simula um cenário prático de auditoria de dados, onde precisamos buscar informações pré-processadas em uma visão virtual usando regras de correspondência de strings.
>
> Temos dois detalhes de grande importância aqui: os nomes das colunas expostas pela visão (que escondem os nomes originais das tabelas-base) e a sintaxe para buscar sufixos de texto (palavras que terminam de determinada forma).
>
> Uma **View **é uma tabela virtual cujo conteúdo é definido por uma consulta SQL pré-compilada. Ao criar uma visão, podemos renomear suas colunas para o mundo exterior.
>
> O código da visão é o seguinte:
>
> **(1) create view** v_max_emp_cli(cli,ano,val) **as**
>
> **(2) select **c.nome, e.ano, count(e.valor)
>
> **(3) from **tb_cliente c, tb_emprestimo e
>
> **(4) group by **c.nome, e.ano
>
> Observe o comando que temos na linha **(1)**:
>
> CREATE VIEW v_max_emp_cli(cli, ano, val);
>
> As colunas resultantes do SELECT interno (c.nome, e.ano, count(e.valor)) foram explicitamente rebatizadas. Logo, a aplicação ou o usuário que faz um SELECT nessa visão não enxerga mais a nomenclatura c.nome, devendo obrigatoriamente acionar a coluna pelo apelido cli.
>
> O SQL utiliza o operador LIKE na cláusula WHERE para realizar buscas por correspondência de padrões em colunas de texto, diferentemente do operador de igualdade (=) que exige a correspondência exata do texto inteiro. Se usarmos o sinal de igual (=) junto com o caractere curinga %, o banco procurará literalmente por uma string que contenha o caractere de porcentagem redigido nela, anulando a funcionalidade da busca por padrão.
>
> O **curinga de porcentagem (%)** substitui uma cadeia de zero ou mais caracteres arbitrários. A posição do curinga define o comportamento da busca:
>
> -
> **Termina com MORAES:** '%MORAES' (aceita qualquer cadeia de caracteres antes, mas obrigatoriamente acaba com a palavra MORAES).
>
> -
> **Começa com MORAES:**** **'MORAES%' (começa com MORAES e tem qualquer cadeia de caracteres depois).
>
> -
> **Contém MORAES em qualquer lugar:** '%MORAES%' (pode ter qualquer cadeia de caracteres antes e depois da palavra).
>
> **Feita essa revisão, vamos ao gabarito. O auditor quer clientes cujo nome termina em MORAES no ano de 2024.**
>
> **a) select c.nome from v_max_emp_cli where cli = '%MORAES' and ano = 2024 **
>
> **Incorreta.** Apresenta dois erros. O primeiro é tentar projetar a coluna c.nome, que não existe no escopo da visão (o nome correto repassado pela visão é cli). O segundo erro é utilizar o operador de igualdade (=) com o curinga %, o que fará o banco de dados procurar por alguém cujo nome seja literalmente a string %MORAES.
>
> **b) select c.nome from v_max_emp_cli where cli LIKE '%MORAES%' and ano = 2024 **
>
> **Incorreta.** Além de persistir no erro de tentar selecionar a coluna c.nome (inacessível no contexto da view), o uso do padrão '%MORAES%' buscaria clientes que contivessem o nome Moraes em qualquer parte da string (no meio, no início ou no fim), e não estritamente os que terminam com esse nome.
>
> **c) select cli from v_max_emp_cli where cli = '%MORAES' and ano = 2024 **
>
> **Incorreta.** A consulta acertou a projeção da coluna (cli), mas errou o operador lógico. Como explicado, o operador de igualdade (=) não interpreta o caractere % como um curinga de padrão, tratando-o apenas como um caractere textual comum.
>
> **d) select cli from v_max_emp_cli where cli like '%MORAES' and ano = 2024 **
>
> **Correta. **Esta consulta atende perfeitamente aos requisitos. Ela projeta corretamente a coluna cli (que é a coluna exposta pela visão v_max_emp_cli). Além disso, utiliza o operador LIKE combinado com o curinga posicionado no início da string ('%MORAES'), o que garante a busca exata por nomes que terminam com MORAES. Por fim, filtra corretamente o ano estipulado.
>
> **e) select cli from v_max_emp_cli where cli like '%MORAES%' and ano = 2024 **
>
> **Incorreta.** Esta alternativa projetou a coluna e filtrou com os operadores corretos, mas errou no uso do curinga. Ao envelopar a palavra com símbolos de porcentagem dos dois lados ('%MORAES%'), a consulta trará nomes que contêm a palavra em qualquer posição (como MORAES SILVA), descumprindo a exigência do enunciado de trazer exclusivamente os que terminam em MORAES.
>
> **Gabarito: Alternativa D. **
>
> Bons estudos.
>
> Referências:
>
> 1. ELMASRI, Ramez; NAVATHE, Shamkant B. Sistemas de Banco de Dados. 7. ed. São Paulo: Pearson Addison Wesley, 2018.
>
> 2. SILBERSCHATZ, Abraham; KORTH, Henry F.; SUDARSHAN, S. Sistema de Banco de Dados. 6. ed. Rio de Janeiro: Elsevier, 2012.
>
> 3. DATE, C. J. Introdução a Sistemas de Bancos de Dados. 8. ed. Rio de Janeiro: Elsevier, 2004.

### Q15 · #3093347 · FGV Auditor Fiscal do Tesouro Municipal (Pref Nova Iguaçu) 2024 · errou

Seja um banco de dados relacional especificado em SQL de uma empresa de correspondência entre clientes, instituições financeiras e empréstimos contratados por esses clientes nessas instituições, previamente implementado em um banco de dados como a seguir:

create table tb_cliente
(
id_cliente integer primary key,
num_cpf char(11) unique,
nome varchar(50) not null,
email varchar(20),
telefone varchar(20),
endereco varchar(100),
cidade varchar(20),
estado char(2)
);

create table tb_financeira
(
id_financeira integer primary key,
razao_social varchar(30) not null,
cidade varchar(30) not null,
estado char(2) not null
);

create table tb_emprestimo
(
id_financeira integer references tb_financeira,
id_cliente integer references tb_cliente,
valor real not null check(valor > 0),
dia integer not null check(dia >= 1 and dia <= 31),
mes integer not null check(mes >= 1 and mes <= 12),
ano integer not null check(ano >= 1980 and ano <= 2100),
primary key(id_financeira, id_cliente, dia, mes, ano)
);

**OBS**: Neste banco de dados, cadeias de caracteres (strings) são representadas envoltas em aspas simples.

Com vistas à detecção de movimentações atípicas, um auditor desenvolveu uma consulta que identificasse médias de empréstimos em meses de 2024 que fossem destoantes do comportamento da média de empréstimos desse mesmo ano.

Para isso, ele desenvolveu a consulta a seguir, que necessita ser complementada:

select f.id_financeira, c.id_cliente, e.mes, avg(e.valor) from tb_cliente c natural join tb_emprestimo e

natural join tb_financeira f

where e.ano = 2024

group by f.id_financeira, c.id_cliente, e.mes, e.ano

having avg(e.valor) >=

**( /* COMPLEMENTAR */ )**

A fim de substituir o trecho da consulta, marcado com o comentário **/* COMPLEMENTAR */**, assinale a subconsulta que corretamente atende ao objetivo almejado pelo auditor.

- **A)** select avg(e.valor) from tb_financeira f2 where e.id_cliente = c.id_cliente and f2.id_financeira = f.id_financeira group by f2.id_financeira, e.ano
- **B)** select avg(e2.valor) from tb_emprestimo e2 group by e2.ano ← marcou
- **C)** select avg(e2.valor) from tb_emprestimo e2 where e.id_cliente = c.id_cliente and e.id_financeira = f.id_financeira and e.ano = e.ano group by f.id_financeira, e2.ano
- **D)** select avg(e2.valor) from tb_emprestimo e2 where e2.id_cliente = c.id_cliente and e2.id_financeira = f.id_financeira and e2.ano = e.ano group by f.id_financeira, e2.ano ✅
- **E)** select avg(e2.valor) from tb_emprestimo where e2.id_cliente = c.id_cliente and e2.id_financeira = f.id_financeira group by f.id_financeira, e2.ano

Gabarito: **D**

### Q16 · #3092858 · FGV Analista Tributário do Tesouro Municipal (Pref Nova Iguaçu) 2024 · sem resposta

Seja um banco de dados relacional especificado em SQL de uma empresa de correspondência entre clientes, instituições financeiras e empréstimos contratados por esses clientes nessas instituições, previamente implementado em um banco de dados como a seguir:

[imagem: https://cdn.tecconcursos.com.br/figuras/80c75422-54f7-42e3-87b2-fbe1b60f4c6e]

OBS: Neste banco de dados, cadeias de caracteres (strings) são representadas envoltas em aspas simples.

Considere a seguinte sequência de comandos SQL:

insert into tb_cliente(id_cliente, num_cpf, nome)

values

(1,'111','cli1'),(2,'222','cli2'),(3,'333','cli3'),

(4,'444','cli4'),(5,'555','cli5');

update tb_cliente set estado='RJ'

where id_cliente%2!=0;

create view v_clientes_rj as

select id_cliente, num_cpf, nome, estado

from tb_cliente where estado = 'RJ';

Após a execução dos três comandos SQL apresentados, o seguinte comando foi executado:

insert into v_clientes_rj

values (6,'cli6','6666','MG');

Por fim, a seguinte consulta foi executada:

select count(*) from v_clientes_rj;

O retorno da última consulta executada será

- **A)** o valor 3, dado que a visão permanece selecionando tuplas de clientes do estado ‘RJ’.
- **B)** o valor 4, já que a execução do último comando de inserção alterou o estado da visão.
- **C)** o valor 6, por esse ser o novo número de tuplas da tabela de base da visão.
- **D)** um erro, pois visões não aceitam inserções diretamente.
- **E)** uma tabela vazia, pois a última inserção desconfigura a condição-alvo da visão.

Gabarito: sem gabarito confiável

### Q17 · #3093348 · FGV Auditor Fiscal do Tesouro Municipal (Pref Nova Iguaçu) 2024 · sem resposta

Seja um banco de dados relacional especificado em SQL de uma empresa de correspondência entre clientes, instituições financeiras e empréstimos contratados por esses clientes nessas instituições, previamente implementado em um banco de dados como a seguir:

[imagem: https://cdn.tecconcursos.com.br/figuras/b52f7ce9-7176-40e5-b55c-1096821934b2]

**OBS**: Neste banco de dados, cadeias de caracteres (strings) são representadas envoltas em aspas simples.

Para fins de investigação, os auditores da empresa desejam saber os nomes dos clientes que contrataram empréstimos em todas as financeiras.

Assinale a consulta que apresenta o resultado desejado pelos auditores.

- **A)** select c.nome from tb_cliente c where exists ( select 1 from tb_emprestimo e where e.id_cliente = c.id_cliente )
- **B)** select c.nome from tb_cliente c where id_cliente = all ( select id_financeira from tb_emprestimo )
- **C)** select c.nome from tb_cliente c where not exists ( select id_financeira from tb_financeira except select e.id_financeira from tb_emprestimo e where e.id_cliente = c.id_cliente ) ✅
- **D)** select distinct c.nome from tb_financeira f natural join tb_emprestimo e full join tb_cliente c on c.id_cliente = e.id_cliente
- **E)** select distinct c.nome from tb_financeira natural join tb_emprestimo natural join tb_cliente c

Gabarito: **C**

> [!quote]- Comentário do TEC
> **Gabarito: LETRA C. **
>
> a) select c.nome from tb_cliente c where exists ( select 1 from tb_emprestimo e where e.id_cliente = c.id_cliente );
>
> - ERRADA - Essa consulta retorna o nome dos clientes que possuem **qualquer** empréstimo (em pelo menos uma financeira), mas não garante que contrataram em **todas** as financeiras.
>
> b) select c.nome from tb_cliente c where id_cliente = all ( select id_financeira from tb_emprestimo );
>
> - ERRADA - O uso de 'ALL' está errado. A lógica tenta comparar um único 'id_cliente' com todos os valores de 'id_financeira', o que não faz sentido.
>
> c) select c.nome from tb_cliente c where not exists ( select id_financeira from tb_financeira except select e.id_financeira from tb_emprestimo e where e.id_cliente = c.id_cliente )
>
> - CORRETA - De forma geral, essa consulta permite validar se **não existem** financeiras que um cliente não contratou. Para isso, a consulta usa 'EXCEPT' para listar as financeiras que o cliente ainda não usou. Caso essa lista esteja vazia, significa que o cliente contratou empréstimos em todas as financeiras.
>
> Mais especificamente, na consulta principal: select c.nome from tb_cliente c where not exists (....) é selecionado o **nome dos clientes** da tabela tb_cliente (c) **onde não existe** um conjunto específico de financeiras para as quais o cliente não tenha contratado empréstimos. Esse conjunto é especificado pela subconsulta dentro do NOT EXISTS.
>
> Por sua vez, a subconsulta
>
> 'select id_financeira from tb_financeira except select e.id_financeira from tb_emprestimo e where e.id_cliente = c.id_cliente'
>
> realiza os seguintes passos:
>
> -
>
> #### **select id_financeira from tb_financeira: **Essa parte retorna o **ID de todas as financeiras** disponíveis no banco de dados, ou seja, a lista completa de todas as instituições cadastradas.
>
> -
>
> #### **select e.id_financeira from tb_emprestimo e where e.id_cliente = c.id_cliente: **Essa parte retorna o **ID das financeiras nas quais o cliente específico (c.id_cliente) contratou empréstimos**.
>
> -
>
> #### **EXCEPT: **A partir dessas consultas, o EXCEPT é utilizado em ambos conjuntos com o objetivo de calcular a diferença entre todas as financeiras (id_financeira da tabela tb_financeira) e as financeiras em que o cliente específico realizou empréstimos (id_financeira da tabela tb_emprestimo). O resultado dessa subtração é o **conjunto de financeiras em que o cliente NÃO contratou empréstimos**.
>
> Por sua vez, o operador **NOT EXISTS** verifica se o resultado da subconsulta é **vazio. **Mais especificamente, se o conjunto de financeiras não contratadas pelo cliente (produzido pelo EXCEPT) for **vazio**, significa que o cliente contratou empréstimos em **todas as financeiras**. Caso contrário, o cliente será excluído do resultado.
>
> Para melhor entender, vamos supor que as tabelas possuem os seguintes dados:
>
> **tb_cliente**
>
> [imagem: https://cdn.tecconcursos.com.br/figuras/fccfcaeb-f56f-45b1-8626-0a745d82e31d]
>
> **tb_financeira**
>
> [imagem: https://cdn.tecconcursos.com.br/figuras/70533a49-07e6-48fd-b98e-9d4fc181258f]
>
> **tb_emprestimo**
>
> [imagem: https://cdn.tecconcursos.com.br/figuras/ccff3384-7516-44ac-816c-a1b01ae5b865]
>
> O comando apresentado iria apresentar o seguinte resultado:
>
> [imagem: https://cdn.tecconcursos.com.br/figuras/7be4a27a-c4a1-40f2-b5d9-d02d168cdad7]
>
> Nesse contexto:
>
> -
> **Cliente João Silva (id_cliente = 101)** fez empréstimos em todas as três financeiras (Banco A, Banco B, Banco C). Dessa forma, esse cliente será incluído no resultado da consulta, pois atende ao critério de ter contratado empréstimos em todas as financeiras.
>
> -
> **Cliente Maria Costa (id_cliente = 102)** fez empréstimos apenas nos bancos Banco A e Banco C, mas não em Banco B. Não aparecerá no resultado da consulta.
>
> -
> **Cliente Carlos Lima (id_cliente = 103)** fez empréstimos apenas no banco Banco B. Também não aparecerá no resultado.
>
> **d) ** select distinct c.nome from tb_financeira f natural join tb_emprestimo e full join tb_cliente c on c.id_cliente = e.id_cliente
>
> - ERRADA - A consulta apresentada tenta combinar as tabelas, mas não possui a lógica necessária para garantir que os clientes contrataram em **todas** as financeiras.
>
> **e) ** select distinct c.nome from tb_financeira natural join tb_emprestimo natural join tb_cliente c
>
> - ERRADA - Essa consulta combina as tabelas de forma simplificada, mas, assim como na alternativa anterior, não verifica se os clientes contrataram empréstimos em **todas** as financeiras.

### Q18 · #3092862 · FGV Analista Tributário do Tesouro Municipal (Pref Nova Iguaçu) 2024 · sem resposta

Seja um banco de dados relacional especificado em SQL de uma empresa de correspondência entre clientes, instituições financeiras e empréstimos contratados por esses clientes nessas instituições, previamente implementado em um banco de dados como a seguir:

create table tb_cliente
(
id_cliente integer primary key,
num_cpf char(11) unique,
nome varchar(50) not null,
email varchar(20),
telefone varchar(20),
endereco varchar(100),
cidade varchar(20),
estado char(2)
);

create table tb_financeira
(
id_financeira integer primary key,
razao_social varchar(30) not null,
cidade varchar(30) not null,
estado char(2) not null
);

create table tb_emprestimo
(
id_financeira integer references tb_financeira,
id_cliente integer references tb_cliente,
valor real not null check(valor > 0),
dia integer not null check(dia >= 1 and dia <= 31),
mes integer not null check(mes >= 1 and mes <= 12),
ano integer not null check(ano >= 1980 and ano <= 2100),
primary key(id_financeira, id_cliente, dia, mes, ano)
);

OBS: Neste banco de dados, cadeias de caracteres (strings) são representadas envoltas em aspas simples.

Para que a consulta a seguir reflita o resultado dos clientes cadastrados que não contrataram empréstimos, qual a opção que corretamente substitui o trecho na cláusula from do comando SQL, padrão ANSI, destacado como **/* TERMO */ **?

select c.nome

from tb_emprestimo e /* TERMO */ join tb_cliente c

on c.id_cliente = e.id_cliente

where e.id_financeira is null

- **A)** inner
- **B)** left
- **C)** natural
- **D)** outer
- **E)** right ✅

Gabarito: **E**

> [!quote]- Comentário do TEC
> Pessoal, essa questão aqui é bem peculiar porque o examinador alterou a ordem de exibição das tabelas na consulta de SELECT que ele propõe (é de propósito, certeza).
>
> **O INNER JOIN é uma junção interna. **Ele só retorna as linhas se houver um "casamento" entre a chave primária de uma tabela e a chave estrangeira da outra. Já o **OUTER JOIN** (junção externa) garante que os registros de uma tabela sejam trazidos para o resultado final mesmo que não encontrem um par na outra tabela. Onde não houver dados correspondentes, o banco preenche os espaços vazios com valores nulos (NULL).
>
> Outra comparação que precisamos fazer é entre as tabelas a serem usadas como origem para a projeção dos atributos (feita com o SELECT). Na linguagem SQL, as palavras LEFT (esquerda) e RIGHT (direita) não são conceitos de negócio, mas sim referentes à POSIÇÃO EXATA em que a tabela foi digitada no código.
>
> - **A tabela escrita antes da palavra JOIN é a tabela da esquerda. **
>
> - **A tabela escrita depois da palavra JOIN é a tabela da direita.**
>
> - **O LEFT JOIN preserva todos os dados da tabela da esquerda. **
>
> - **O RIGHT JOIN preserva todos os dados da tabela da direita.**
>
> A diferença entre dois conjuntos não pode ser trazida com uma simples cláusula SQL, porque ela não existe. Por causa disso, usamos o padrão anti-join para descobrir quem está no conjunto A e não está no conjunto B. O segredo é fazer um OUTER JOIN para preservar todos os registros da tabela principal (com ou sem pares) e, em seguida, usar a cláusula WHERE para filtrar apenas as linhas onde a chave da tabela secundária IS NULL (ou seja, filtrar exatamente onde o encontro entre os dados falhou).
>
> **CONSULTA PROPOSTA:**
>
> **SELECT **c.nome
>
> **FROM **tb_emprestimo e /* TERMO */ **JOIN **tb_cliente c
>
> **ON **c.id_cliente = e.id_cliente
>
> **WHERE **e.id_financeira **IS NULL**
>
> **Note que a tabela de empréstimos está na esquerda e a tabela de clientes está na direita. **Para sabermos os clientes sem empréstimos, precisamos trazer obrigatoriamente TODOS os clientes (estejam eles na tabela de empréstimos ou não) para então verificarmos as ausências. Como a tabela de clientes está na direita, precisamos preservar o lado direito. O termo correto, portanto, é RIGHT. A cláusula WHERE id_financeira IS NULL entra logo após para descartar os clientes que casaram com empréstimos, deixando apenas os que estão vazios (NULL) no lado dos empréstimos.
>
> **ANÁLISE DAS ALTERNATIVAS**
>
> **a) inner **
>
> **Incorreta. **O uso do inner join retornaria apenas os clientes que possuem empréstimo cadastrado. Pior ainda: ao aplicar o WHERE id_financeira IS NULL logo em seguida, a consulta não retornaria absolutamente nenhuma linha, pois no INNER JOIN nenhum registro resultante terá valores nulos nas chaves de junção.
>
> **b) left **
>
> **Incorreta. **O LEFT JOIN priorizaria a preservação da tabela da esquerda (tb_emprestimo). Isso traria todos os empréstimos da base e seus respectivos clientes. Como o modelo físico indica que todo empréstimo obrigatoriamente possui um cliente (chave estrangeira), o LEFT JOIN neste cenário específico teria o mesmo efeito prático de um INNER JOIN. Não nos ajudaria a encontrar os clientes sem empréstimo.
>
> **c) natural **
>
> **Incorreta. **O natural join une tabelas combinando automaticamente todas as colunas que possuem o mesmo nome, dispensando a escrita explícita da condição de junção. A consulta do enunciado traz a cláusula ON de forma explícita (ON c.id_cliente = e.id_cliente). Misturar natural join com a cláusula ON gera erro de sintaxe no padrão ANSI.
>
> **d) outer **
>
> **Incorreta. **Na linguagem SQL padrão ANSI, não se pode escrever simplesmente "OUTER JOIN" solto. É obrigatório qualificar a direção da junção externa informando se ela é LEFT OUTER JOIN, RIGHT OUTER JOIN ou FULL OUTER JOIN. A omissão do direcionamento gera erro de sintaxe.
>
> **e) right **
>
> **Correta. **Como tb_cliente está posicionada à direita da palavra JOIN, o RIGHT (ou Right Outer) JOIN assegura que todos os clientes do banco de dados sejam listados. Os clientes que não têm empréstimos trarão o valor NULL nas colunas da tabela de empréstimos (esquerda). A cláusula WHERE captura e exibe justamente esses clientes.
>
> **Gabarito: Alternativa E.**
>
> Bons estudos.
>
> Referências:
>
> 1. ELMASRI, Ramez; NAVATHE, Shamkant B. Sistemas de Banco de Dados. 6. ed. São Paulo: Pearson Addison Wesley, 2011.
>
> 2. DATE, C. J. Introdução a Sistemas de Bancos de Dados. 8. ed. Rio de Janeiro: Elsevier, 2004.

### Q19 · #2771987 · FGV Auditor Tributário Municipal (Pref SJC) 2024 · sem resposta

Com relação à linguagem SQL e seus operadores, avalie se as afirmativas a seguir são verdadeiras (V) ou falsas (F).

( ) O operador LIKE é usado em uma cláusula WHERE para procurar um padrão especificado em uma coluna. Existem dois curingas frequentemente usados em conjunto com este operador; o sinal de % representa zero, um ou vários caracteres, já o sinal de - representa um único caractere.

( ) O operador IN permite especificar vários valores em uma cláusula WHERE. Ele é uma abreviação para múltiplas condições OR e AND sequenciais. Ao usar a palavra-chave NOT na frente do operador IN, haverá o retorno todos os registros que não são nenhum dos valores de uma lista.

( ) A palavra-chave RIGHT JOIN retorna todos os registros da tabela à direita em uma junção e os registros correspondentes da tabela à esquerda em uma junção. O resultado é zero registro do lado esquerdo, se não houver correspondência.

As afirmativas são, respectivamente,

- **A)** F – V – V.
- **B)** F – F – V. ✅
- **C)** V – V – F.
- **D)** V – F – V.
- **E)** F – F – F.

Gabarito: **B**

> [!quote]- Comentário do TEC
> **Gabarito**: **Letra B**
>
> A questão trata de afirmações sobre alguns dos operadores utilizados na linguagem SQL e pede que o candidato assinale verdadeiro ou falso para cada uma delas. Vamos verificar abaixo:
>
> ( **F** ) O operador LIKE é usado em uma cláusula WHERE para procurar um padrão especificado em uma coluna. Existem dois curingas frequentemente usados em conjunto com este operador; o sinal de % representa zero, um ou vários caracteres, já o sinal de - representa um único caractere.
>
> **Falso**. O problema dessa assertiva fica por conta do traço "-" que foi utilizado no lugar de "sublinhado" (_). A banca poderia ter deixado mais claro através da menção ao nome do sinal que foi cobrado, já que a diferença visual é sutil. Porém, optou por não fazer isso, o que acabou gerando grande polêmica. O símbolo do sublinhado significa que existe ali "1" caractere que pode ser utilizado para completar a "Busca". Vejamos abaixo uma descrição sobre isso:
>
> **Operador Like**
>
> O operador LIKE é utilizado para buscar por uma determinada string dentro de um campo com valores textuais. Com ele podemos, por exemplo, buscar os registros cujo NOME inicia com uma determinada palavra, ou contém um certo texto.
>
> O underscore indica a quantidade de casas/caracteres antes ou depois do texto buscado. A seguir temos alguns exemplos de uso para que possamos compreender sua sintaxe:
>
> - "_este": Filtra os registros que contém 1 caractere qualquer no começo e em seguida o termo "este". Por exemplo, seriam retornados registros contendo o valor "teste", "peste", "veste";
>
> - "b_m": Filtra os registros que comecem com a letra "b", contenham 1 caractere em seguida, e depois a letra "m". Nesse caso, atenderiam a esse filtro, por exemplo, os valores "bom", "bem", "bPm", etc.
>
> - "_u%": Filtra os registros cujo campo especificado comece com um caractere qualquer, em seguida contenha uma letra "u", e depois qualquer valor. Por exemplo, os valores "Luis da Silva" e "Gustavo" atenderiam a esse filtro.
>
> **fonte: https://www.devmedia.com.br/usando-os-operadores-like-in-e-between-no-oracle/24687**
>
> A descrição do símbolo de porcentagem "%" realmente está correta. Ele é usado como "curinga". Portanto, se você digita uma palavra utilizando o símbolo %ana, podemos ter um ou mais caracteres associados. Podemos ter, por exemplo mana, banana, entre outros termos. Se usarmos %ana%, poderíamos ter, por exemplo, "manaus".
>
> ( F ) O operador IN permite especificar vários valores em uma cláusula WHERE. Ele é uma abreviação para múltiplas condições OR e AND sequenciais. Ao usar a palavra-chave NOT na frente do operador IN, haverá o retorno todos os registros que não são nenhum dos valores de uma lista.
>
> **Errada**. O Operador IN não é uma abreviação para condições "OR" e "AND", já que essas condições são conflitantes. Na verdade, ele funciona como se houvesse vários "OR" em sequência. Lembre das aulas de raciocínio lógico. Quando temos varios "OU", nós podemos ter várias possibilidades, bastante que uma delas seja atendida para retornar um valor. Vejamos abaixo uma descrição sobre isso:
>
> **Operador IN**
>
> O operador IN é utilizado quando desejamos consultar uma tabela, filtrando o valor de um de seus campos a partir de uma lista e possibilidades. Enquanto o operador de comparação de igualdade (=) avalia se os dois valores são iguais, o IN permite verificar se o valor de um campo se encontra em uma lista. Sua sintaxe é a seguinte:
>
> SELECT campos FROM tabela WHERE campo IN (valor1, valor2, valor3);
>
> Para testarmos esse operador com a tabela que criamos, podemos executar a seguinte consulta e teremos como resultado os registros que vemos na Figura 3.
>
> SELECT * FROM Pessoa WHERE Id_Pessoa IN (2, 3, 7);
>
> **fonte: https://www.devmedia.com.br/usando-os-operadores-like-in-e-between-no-oracle/24687**
>
> ( V ) A palavra-chave RIGHT JOIN retorna todos os registros da tabela à direita em uma junção e os registros correspondentes da tabela à esquerda em uma junção. O resultado é zero registro do lado esquerdo, se não houver correspondência.
>
> **Verdadeiro. **Esse item foi polêmico e vários alunos erraram, já que se fixaram no "zero" que é realmente diferente de "Null". Entretanto, o examinador mencionou "zero registro" e não "registro zero". Foi uma verdadeira pegadinha de português, algo parecido com a abordagem da banca cespe. Veja que é totalmente diferente falar em ter um registro 0 e nenhum registro ou zero registro. A redação poderia ter sido "nenhum registro", mas parece que a intenção da banca foi realmente gerar a polêmica. O fato é que realmente a descrição do RIGHT JOIN está correta, já que sua utilidade é de fato retornar os registros da tabela à direita que correspondem à da tabela esquerda. Se não houver registro, retorna-se o NULL.
>
> Vejamos abaixo um trecho de artigo que explora justamente como ocorre esse processo com o operador RIGHT JOIN e observe o resultado NULL:
>
> RIGHT JOIN retorna todos os registros da tabela à direita (**Tabela 2**) e os registros correspondentes da tabela à esquerda (**Tabela 1**). O resultado é NULL do lado esquerdo, quando não há correspondência, como mostra a **Figura 1**.
>
> [imagem: https://arquivo.devmedia.com.br/cursos/SQL_2199/right.png]
> ** Figura 1**. Selecionando todos os dados que são comuns as duas tabelas e todo conteúdo da tabela a direita
>
> Considere o seguinte cenário: temos duas tabelas - professor (**Tabela 1**) e turma (**Tabela 2**), e precisamos fazer uma consulta de todos as turmas com seus respectivos professores. Se usássemos o INNER JOIN somente as turmas com professor vinculado viriam no resultado. Para trazer o resultado completo, mesmo com turmas sem professor, podemos utilizar o RIGHT, tendo em vista que a tabela professor vem a direita na query.
>
> **id** |
> **nome** |
> **idturma** |
>
> 1 |
> Cintia Pereira |
> 1 |
>
> 2 |
> Lucas Gabriel |
> 2 |
>
> 3 |
> Felipe Bruno |
> 1 |
>
> 4 |
> Thiago Barcelos |
> 2 |
>
> 5 |
> Bruno Reis |
> 3 |
>
> 6 |
> Osvaldo Sobrinho |
> |
>
> 7 |
> Fabiano Francisco |
> |
>
> **Tabela 1**. Tabela professor
>
> **id** |
> **nome** |
> **idturma** |
>
> 1 |
> Lucas Gabriel |
> 1 |
>
> 2 |
> Fernando Souza |
> 2 |
>
> 3 |
> Gabriela Romero |
> 1 |
>
> 4 |
> Thiago Enrique |
> 2 |
>
> 5 |
> Gabriel Dias |
> 3 |
>
> 6 |
> Ricardo Pereira |
> 4 |
>
> **Tabela 2**. Tabela aluno
>
> **id** |
> **nome** |
>
> 1 |
> Turma A |
>
> 2 |
> Turma B |
>
> 3 |
> Turma C |
>
> 4 |
> Turma D |
>
> 5 |
> Turma E |
>
> **Tabela 3**. Tabela turma
>
> SELECT
>
> turma.nome as Turma,
>
> professor.nome as Professor
>
> FROM
>
> professor
>
> RIGHT JOIN
>
> turma ON turma.id = professor.idturma
>
> O resultado é apresentado na **Tabela 4**, com informações de todas as tabelas vinculadas, e quando não houve correspondência, o **valor null veio na relação.**
>
> **Turma** |
> **Professor** |
>
> TURMA A |
> Cintia Pereira |
>
> TURMA B |
> Lucas Gabriel |
>
> TURMA A |
> Felipe Bruno |
>
> TURMA B |
> Thiago Barcelos |
>
> TURMA C |
> Bruno Reis |
>
> TURMA D |
> NULL |
>
> TURMA E |
> NULL |
>
> **Tabela 4**. Resultado do RIGHT JOIN com a tabela turma
>
> **fonte: https://www.devmedia.com.br/sql-right-join/41180**
>
> **Finalmente, após o cotejo de cada uma das assertivas, ficamos com letra b) F – F – V.**

### Q20 · #2570969 · FGV Fiscal de Rendas (Pref RJ) 2023 · sem resposta

Considere a existência de uma tabela relacional **N**, com apenas uma coluna, intitulada **numero**, contendo os números inteiros de 1 até 100, um em cada linha, como ilustrada a seguir.

**N**

**numero**
|

1 |

2 |

... |

99 |

100 |

Como pode haver discrepâncias entre implementações da linguagem SQL, é dado que a função **sqrt(x)** retorna a raiz quadrada de **x** e que a expressão **a % b** retorna o resto da divisão inteira de **a** por **b**.

Este é o resultado produzido por um determinado script SQL que utiliza a tabela **N**, anteriormente descrita.

A |
B |

2 |
50 |

3 |
33 |

4 |
25 |

5 |
20 |

6 |
16 |

7 |
14 |

Abaixo, são apresentadas três versões para o referido script, não necessariamente corretas.

**I**. select x.numero A,

(select count(*) from N

where N.numero % x.numero = 0) B

from (select numero from N

where numero >= 2 and numero <= 7) x

order by 2 desc

**II**. select x.numero A,

(select count(*) from N

where N.numero % x.numero = 0) B

from (select numero from N

where numero >= 2 and numero <= 7) x

where x.numero % x.numero = 0

order by 2 desc

**III**. select x.numero A,

(select count(*) from N

where N.numero % x.numero = 0) B

from (select numero from N

where numero >= 2 and numero <= 7) x

where x.numero % x.numero = 0

group by x.numero

having count(*) > 0

order by 2 desc

Sobre essas afirmativas, é **correto** afirmar que:

- **A)** nenhuma delas produz o resultado correto;
- **B)** somente **I** e **II** produzem o resultado correto;
- **C)** somente **II** e **III** produzem o resultado correto;
- **D)** somente **III** produz o resultado correto;
- **E)** todas produzem o resultado correto. ✅

Gabarito: **E**

> [!quote]- Comentário do TEC
> **Gabarito:**** Letra E.**
>
> Caro Aluno, vamos analisar todas versões de scripts apresentadas nessa questão.
>
> Questão difícil !!!
>
> **Versão I:**
>
> **Subconsulta Interna** (a parte dentro dos parênteses):
>
> select numero from N
>
> where numero >= 2 and numero <= 7 x:
>
> Aqui, estamos selecionando os números de 2 a 7 da tabela N.
>
> **Subconsulta Aninhada **(dentro da subconsulta interna):
>
> (select count(*) from N
>
> where N.numero % x.numero = 0) B:
>
> O operador % é usado para calcular o resto da divisão, e se esse resto for zero, significa que um número é divisível por outro.
>
> Nessa subconsulta aninhada, para cada número da tabela N, estamos contando quantos números existem, no intervalo de 1 a 100, que são divisíveis por cada um dos números de 2 a 7 (representados por x.numero).
>
> Para melhor entendimento, essa parte do script responde às seguintes perguntas:
>
> Quantos números, no intervalo de 1 a 100, são divisíveis por 2 ?
>
> Quantos números, no intervalo de 1 a 100, são divisíveis por 3 ?
>
> Quantos números, no intervalo de 1 a 100, são divisíveis por 4 ?
>
> Quantos números, no intervalo de 1 a 100, são divisíveis por 5 ?
>
> Quantos números, no intervalo de 1 a 100, são divisíveis por 6 ?
>
> Quantos números, no intervalo de 1 a 100, são divisíveis por 7 ?
>
> Nesse ponto, na hora da prova, é possível utilizar progressão aritmética para determinar essa quantidade de números. Por exemplo, apresento abaixo o cálculo para determinar de 1 a 100, quantos números são divisíveis por 3.
>
> A progressão aritmética para os múltiplos de 3 começa com 3 e tem uma diferença comum de 3 (porque o próximo múltiplo de 3 é sempre 3 unidades maior que o anterior).
>
> A fórmula para calcular o número de termos em uma progressão aritmética é dada por: An = A1 + (n-1).r
>
> n é o número de termos
>
> An é o último termo
>
> A1 é o primeiro termo
>
> r é a razão (a diferença comum entre os termos)
>
> Para este exemplo, A1 = 3 (primeiro múltiplo de 3).
>
> An=99 (último múltiplo de 3 menor ou igual a 100) e
>
> r=3.
>
> Portanto, utilizando a fórmula de progressão aritmética, chegamos a seguinte conclusão: há 33 números de 1 a 100 que são divisíveis por 3.
>
> **select x.numero A, (...) B from (...) x:**
>
> Aqui, estamos pegando os resultados da subconsulta aninhada e dando a eles os rótulos "A" e "B".
>
> O alias x é dado à subconsulta interna.
>
> **order by 2 desc:**
>
> Ordenamos os resultados com base na segunda coluna, que é a contagem de divisões.
>
> **Versão II:**
>
> Aqui, a única diferença em relação à Versão I é a adição de where x.numero % x.numero = 0. No entanto, isso não tem efeito prático, pois todo número é divisível por ele mesmo, então esta cláusula não altera o resultado.
>
> **Versão III:**
>
> Aqui, temos as seguintes adições em relação à Versão I:
>
> **group by x.numero:**
>
> Isso agrupa os resultados com base nos valores de x.numero. No entanto, como x.numero só pode ter um valor por linha, isso não tem efeito prático aqui.
>
> **having count(*) > 0:**
>
> A cláusula having é usada após o group by para filtrar os resultados. Aqui, ela verifica se há pelo menos um resultado para cada grupo. No entanto, dado o contexto, isso sempre será verdadeiro.
>
> Portanto, todas versões produzem o resultado correto. Logo, o gabarito é letra e).
>
> As Versões II e III acabam sendo mais complexas sem trazer benefícios adicionais para este contexto específico. A Versão I é a mais direta e eficiente para o problema apresentado.
>
> Concluímos, assim, que** a alternativa correta é a Letra E) .**
>
> **Referências bibliográficas**:
>
> Database System Concepts. Abraham Silberschatz, Henry Korth and S. Sudarshan. McGraw-Hill Education. 2020.
>
> Fundamentals of Database Systems. Ramez Elmasri, Shamkant B. Navathe. Pearson. 2015.

### Q21 · #2346933 · FGV Auditor-Fiscal da Receita Federal do Brasil 2023 · sem resposta

Num banco de dados relacional, considere a tabela Vencedores, cuja instância é exibida a seguir, com duas colunas, Tenista e Torneio, que representam alguns torneios que já foram vencidos por alguns tenistas.

**Tenista**
|
**Torneio**
|

Roger Federer
|
Australian Open
|

Roger Federer
|
Roland Garros
|

Roger Federer
|
Wimbledon
|

Roger Federer
|
US Open
|

Pete Sampras
|
US Open
|

Pete Sampras
|
Wimbledon
|

Pete Sampras
|
Australian Open
|

Bjorn Borg
|
Roland Garros
|

Bjorn Borg
|
Wimbledon
|

Maria precisa escrever um comando SQL que liste os tenistas que venceram todos os torneios mencionados na coluna Torneio. O comando deve valer para qualquer instância válida da tabela, que pode conter diferentes tenistas e diferentes torneios.

Assinale o comando que Maria deve usar.

- **A)** select distinct Tenista from Vencedores v1 where v1.Torneio in (select Torneio from Vencedores) |
- **B)** select distinct Tenista from Vencedores v1 where exists( select * from Vencedores v2 where v1.Torneio = v1.Torneio and v1.Tenista = v2.Tenista and v1 <> v2)) |
- **C)** select distinct Tenista from Vencedores v1 where exists ( select * from Vencedores v2 where v1.Torneio = v1.Torneio and v1.Tenista <> v2.Tenista ) |
- **D)** select distinct Tenista from Vencedores v1 where for all ( select * from Vencedores v2 where exists ( select * from Vencedores v3 where v1.Tenista = v2.Tenista)) |
- **E)** select distinct Tenista from Vencedores v1 where not exists( select * from Vencedores v2 where not exists ( select * from Vencedores v3 where v2.Torneio = v3.Torneio and v1.Tenista = v3.Tenista)) | ✅

Gabarito: **E**

> [!quote]- Comentário do TEC
> A consulta deve identificar os tenistas que venceram **todos os torneios** mencionados na tabela **Vencedores**, que lista os tenistas e os torneios que cada um venceu. O objetivo é filtrar aqueles tenistas que têm registros vencendo cada torneio listado pelo menos uma vez.
>
> Assim, vamos analisar cada uma das consultas:
>
> **a)**
>
> **select distinct Tenista from Vencedores v1
> where v1.Torneio in (select Torneio from Vencedores)**
>
> **ERRADO. **A consulta seleciona todos os tenistas distintos da tabela vencedores, mas que tenham alguma correspondência na tabela torneio de vencedores. Para isso, utiliza o **WHERE IN **com a sub consulta que lista todos os torneios presentes na tabela vencedores. Portanto, resulta nos tenistas que venceram pelo menos 1 torneio, e não todos.
>
> **b)**
>
> **select distinct Tenista from Vencedores v1
> where exists(
> select * from Vencedores v2
> where v1.Torneio = v1.Torneio
> and v1.Tenista = v2.Tenista
> and v1 <> v2
> )
> )**
>
> **ERRADO. **A consulta apresenta falhas de sintaxe e lógica. No SQL, utilizamos aliases para definir apelidos para tabelas ou colunas, o que permite simplificar a consulta e evitar ambiguidades, especialmente em situações de autojunção ou subconsultas. Nesse caso, temos aliases sendo atribuídos à tabela Vencedores, que pode ser chamada de v1 ou v2, na consulta ou subconsulta, respectivamente. No entanto, a cláusula **where v1 <> v2** realiza a comparação direta entre dois aliases, o que não faz sentido, pois tenta comparar objetos de alias de tabela, não dados de coluna. Além disso, a comparação **v1.Torneio = v1.Torneio** é sempre verdadeira, pois compara a mesma coluna do mesmo alias. Esta redundância introduz uma falha lógica, além da falha de sintaxe, que resulta no erro **no such column: v1**.
>
> **c)**
>
> **select distinct Tenista from Vencedores v1
> where exists (
> select * from Vencedores v2
> where v1.Torneio = v1.Torneio
> and v1.Tenista <> v2.Tenista
> )**
>
> **ERRADO. **Novamente, a condição **v1.Torneio = v1.Torneio** é redundante. Ademais, a segunda cláusula **where** na condição **v1.Tenista <> v2.Tenista **verifica se existem outros tenistas que ganharam o mesmo torneio, o que é irrelevante para determinar se um tenista venceu todos os torneios.
>
> **d)**
>
> **select distinct Tenista from Vencedores v1
> where for all (
> select * from Vencedores v2
> where exists (
> select * from Vencedores v3
> where v1.Tenista = v2.Tenista
> )
> )**
>
> **ERRADO. **Não há a cláusula **for all** no SQL. Logo, a consulta resultaria em erro de sintaxe.
>
> **e)**
>
> **select distinct Tenista from Vencedores v1
> where not exists(
> select * from Vencedores v2
> where not exists (
> select * from Vencedores v3
> where v2.Torneio = v3.Torneio
> and v1.Tenista = v3.Tenista
> )
> )**
>
> **CORRETO. **Na consulta, temos a utilização de subconsultas para determinar se um tenista ganhou todos os torneios mencionados na tabela. Para isso, são atribuídos os aliases **v1, v2, v3** para instâncias diferentes da tabela **Vencedores** em diferentes níveis, de forma que seja possível diferenciar e referenciar dados da mesma tabela em comparações e condições envolvendo múltiplas ocorrências.
>
> A análise pode ser feita partindo da subconsulta mais interna e atribuí-la na subconsulta intermediária, até chegar na consulta principal. Assim, temos o método de exclusão progressiva onde:
>
> **select * from Vencedores v3
> where v2.Torneio = v3.Torneio and v1.Tenista = v3.Tenista**
>
> A subconsulta mais interna verifica para cada torneio considerado (**v2.Torneio**) se existe um registro na tabela **Vencedores** (alias **v3**) que confirme que o tenista atual (**v1.Tenista**) ganhou esse torneio específico. Assim, identifica **todos os torneios que o tenista em questão já ganhou**.
>
> **select * from Vencedores v2
> where not exists (...)**
>
> A subconsulta intermediária busca por torneios (**v2.Torneio**) para os quais **não existe um registro de vitória** pelo tenista (**v1.Tenista**) especificado na subconsulta mais interna. Ou seja, seleciona os torneios que **não foram vencidos** pelo tenista. Se algum torneio é retornado por esta subconsulta, significa que o tenista não ganhou esse torneio. **Resumidamente, se na consulta interna temos os torneios vencidos, o where not exists realiza a seleção inversa.**
>
> Por fim, temos a consulta principal, que usa os dados selecionados pela consulta intermediária para selecionar o tenista que ganhou todos os torneios mencionados.
>
> **select distinct Tenista from Vencedores v1
> where not exists (...)**
>
> Nesse caso, seleciona todos os tenistas para os quais** não existe um torneio que eles não ganharam**. Se nenhum torneio é retornado pela subconsulta intermediária para um dado tenista, isso indica que ele venceu todos os torneios mencionados na tabela **Vencedores**.
>
> **GABARITO: LETRA E.**

### Q22 · #2346996 · FGV Auditor-Fiscal da Receita Federal do Brasil 2023 · sem resposta

Os principais Sistemas Gerenciadores de Bancos de Dados oferecem total suporte à linguagem SQL; um aspecto importante da implementação do SQL é o tratamento para valores nulos, quando a lógica admite três estados.

T – true

F – false

? – unknown

Nesse contexto, considere as expressões lógicas a seguir.

**I**. (T OR F) AND (? OR T)

**II**. T AND ((? OR F) OR ?)

**III**. NOT (? AND (? AND ?))

Com relação às expressões acima, está correto afirmar que o valor final é unknown (?) em

- **A)** **I**, apenas.
- **B)** **I **e **II**, apenas.
- **C)** **I **e **III**, apenas.
- **D)** **II **e **III**, apenas. ✅
- **E)** **I**, **II **e **III**.

Gabarito: **D**

> [!quote]- Comentário do TEC
> **Gabarito: LETRA D. **
>
> **Vejamos:**
>
> Devido a forma como a linguagem SQL lida com os dados, é necessário que utilize uma lógica contendo três valores: **verdadeiro **(**True **ou **T**), **falso **(**False **ou **F**) e **desconhecido **(**unknown**). A lógica de três valores da SQL é necessária pois acaba sendo uma consequência do suporte a resultados null quando é preciso marcar dados ausentes. Se um valor nulo afetar o resultado de uma expressão lógica, o resultado não será verdadeiro nem falso, mas desconhecido (**unknown**). A lógica de três valores é parte integrante da SQL e é seguida por praticamente todos os bancos de dados SQL.
>
> O valor null em SQL significa basicamente algo como “poderia ser qualquer valor”. Ou seja, é impossível dizer se uma comparação com null é verdadeira ou falsa. É aí que entra o terceiro valor lógico, **desconhecido**. **Unknown **significa “verdadeiro ou falso, dependendo dos valores nulos”. Para melhor entendimento, vejamos abaixo o resultado de cada uma das seguintes comparações que são consideradas como resultado **unknown**:
>
> NULO = 1
>
> NULO <> 1
>
> NULO > 1
>
> NULO = NULO
>
> **É possível ver que nada é igual a nulo, isto é, nem mesmo nulo é igual a nulo, pois cada nulo é um nulo diferente. E é por esse motivo que a SQL tem o predicado IS NULL para testar se um valor é nulo ou não.**
>
> **As tabelas AND, OR e NOT são importantes na lógica de três valores. Por isso vejamos como elas se comportam:**
>
> **Vejamos primeiro a tabela NOT:**
>
> Value |
> NOT Result |
>
> True |
> False |
>
> False |
> True |
>
> Unknown |
> Unknown |
>
> **Agora vejamos a tabela AND:**
>
> **AND** |
> **True** |
> **False** |
> **Unknown** |
>
> **True** |
> True |
> False |
> Unknown |
>
> **False** |
> False |
> False |
> False |
>
> **Unknown** |
> Unknown |
> False |
> Unknown |
>
> **Por fim, vejamos a tabela OR:**
>
> **OR**
>
> |
> **True** |
> **False** |
> **Unknown** |
>
> **True** |
> True |
> True |
> True |
>
> **False** |
> True |
> False |
> Unknown |
>
> **Unknown** |
> True |
> Unknown |
> Unknown |
>
> **Tendo em vista os conceitos mostrados, vamos resolver as expressões apresentadas pela questão:**
>
> **I. (T OR F) AND (? OR T)**
>
> Primeiro as expressões dos conjuntos internos:
>
> (T OR F) = T
>
> (? OR T) = T
>
> Logo,
>
> (T) AND (T) = **T ** -** OU SEJA, RESULTADO VERDADEIRO**
>
> **II. T AND ((? OR F) OR ?) -**
>
> Primeiro a expressão do conjunto mais interno:
>
> (? OR F) = ?
>
> Então:
>
> ((?) OR ?) = ?
>
> Por fim:
>
> T AND ((?)) = **?**
>
> **OU SEJA, RESULTADO DESCONHECIDO**
>
> **III**. NOT (? AND (? AND ?))
>
> Primeiro a expressão do conjunto mais interno:
>
> (? AND ?) = ?
>
> Após:
>
> (? AND (?)) = ?
>
> Por fim:
>
> NOT (?) = **?**
>
> **OU SEJA, RESULTADO DESCONHECIDO**
>
> **Portanto, é possível concluir que a resposta correta é representada pela alternativa de LETRA D, pois as únicas expressões com resultado desconhecido são as expressões em II e III.**
>
> **Fonte:**
>
> **- https://modern-sql.com/concept/three-valued-logic**
>
> **- https://learnsql.com/blog/understanding-use-null-sql/**

### Q23 · #2448123 · FGV Fiscal de Tributos Estaduais (MT) 2023 · sem resposta

No contexto das linguagens de manipulação de dados de SGBD relacionais, analise a instância da tabela T e o comando SQL a seguir.

**pessoa**
|
**ancestral**
|

Bruna
|
Joana
|

Joana
|
João
|

João
|
Maria
|

Maria
|
Gabriel
|

Paulo
|
Gabriel
|

insert into T

select t1.pessoa, t2.ancestral

from T t1, T t2

where t1.ancestral = t2.pessoa

and not exists

(select * from T tt

where tt.pessoa = t1.pessoa

and tt.ancestral = t2.ancestral)

Dado que o comando SQL acima foi executado por três vezes consecutivas, assinale o número de linhas inseridas na tabela **T** em cada execução, na ordem.

- **A)** 0, 0, 0.
- **B)** 3, 5, 0. ✅
- **C)** 5, 2, 1.
- **D)** 5, 3, 0.
- **E)** 8, 0, 0.

Gabarito: **B**

> [!quote]- Comentário do TEC
> O **INSERT INTO T** utiliza uma subconsulta que determina que o seu resultado seja anexado à própria relação **T**, preservando o comportamento multiconjunto do SGBD relacional — não existe restrição de chave primária que impeça duplicações.
>
> Nesse contexto, o bloco da consulta derivada, definida por **SELECT t1.pessoa, t2.ancestral**, delimita que a nova tupla conterá, na coluna **pessoa**, o valor presente em **t1.pessoa** e, na coluna **ancestral**, o valor presente em **t2.ancestral**. Ou seja, a instrução tenta materializar uma ligação adicional de ancestralidade comparando duas linhas já existentes na tabela.
>
> O predicado de junção está em **FROM T t1, T t2 WHERE t1.ancestral = t2.pessoa**. Por ser um produto cartesiano (5 x 5 = 25 linhas) seguido de um filtro de igualdade, cada linha de **t1** emparelha-se a toda linha de **t2** cujo atributo pessoa coincida com o valor do atributo ancestral de **t1**. **Desse modo, o comando percorre cadeias de ancestralidade de comprimento exatamente dois:**
>
> **pessoa → ancestral → ancestral-do-ancestral**
>
> Além disso, é implementado um filtro de eliminação de redundância em **AND NOT EXISTS (SELECT * FROM T tt WHERE tt.pessoa = t1.pessoa AND tt.ancestral = t2.ancestral)**. Dessa maneira, antes de cada inserção, a consulta verifica se já há na própria **T** uma tupla que mantenha o mesmo par (pessoa, ancestral). A inexistência (**NOT EXISTS**) garante que somente pares inéditos sejam retornados pela subconsulta de inserção.
>
> **Assim, temos, inicialmente:**
>
> **Tabela T**
>
> **pessoa** |
> **ancestral** |
>
> Bruna |
> Joana |
>
> Joana |
> João |
>
> João |
> Maria |
>
> Maria |
> Gabriel |
>
> Paulo |
> Gabriel |
>
> **Produto Cartesiano t1 e t2**
>
> **t1.pessoa** |
> **t1.ancestral** |
> **t2.pessoa** |
> **t2.ancestral** |
>
> Bruna |
> Joana |
> Bruna |
> Joana |
>
> **Bruna** |
> **Joana** |
> **Joana** |
> **João** |
>
> Bruna |
> Joana |
> João |
> Maria |
>
> Bruna |
> Joana |
> Maria |
> Gabriel |
>
> Bruna |
> Joana |
> Paulo |
> Gabriel |
>
> Joana |
> João |
> Bruna |
> Joana |
>
> Joana |
> João |
> Joana |
> João |
>
> **Joana** |
> **João** |
> **João** |
> **Maria** |
>
> Joana |
> João |
> Maria |
> Gabriel |
>
> Joana |
> João |
> Paulo |
> Gabriel |
>
> João |
> Maria |
> Bruna |
> Joana |
>
> João |
> Maria |
> Joana |
> João |
>
> João |
> Maria |
> João |
> Maria |
>
> **João** |
> **Maria** |
> **Maria** |
> **Gabriel** |
>
> João |
> Maria |
> Paulo |
> Gabriel |
>
> Maria |
> Gabriel |
> Bruna |
> Joana |
>
> Maria |
> Gabriel |
> Joana |
> João |
>
> Maria |
> Gabriel |
> João |
> Maria |
>
> Maria |
> Gabriel |
> Maria |
> Gabriel |
>
> Maria |
> Gabriel |
> Paulo |
> Gabriel |
>
> Paulo |
> Gabriel |
> Bruna |
> Joana |
>
> Paulo |
> Gabriel |
> Joana |
> João |
>
> Paulo |
> Gabriel |
> João |
> Maria |
>
> Paulo |
> Gabriel |
> Maria |
> Gabriel |
>
> Paulo |
> Gabriel |
> Paulo |
> Gabriel |
>
> **Na primeira execução, o predicado de junção encontra três cadeias válidas: **
>
> ** pessoa **
>
> (t1.pessoa)
>
> |
>
> ** ancestral **
>
> (t2.ancestral)
>
> |
>
> **Bruna** |
> **João** |
>
> **Joana** |
> **Maria** |
>
> **João** |
> **Gabriel** |
>
> **Nenhum desses pares existe ainda, logo são inseridos três registros e a tabela passa a ter oito linhas.**
>
> pessoa |
> ancestral |
>
> Bruna |
> Joana |
>
> Joana |
> João |
>
> João |
> Maria |
>
> Maria |
> Gabriel |
>
> Paulo |
> Gabriel |
>
> **Bruna** |
> **João** |
>
> **Joana** |
> **Maria** |
>
> **João** |
> **Gabriel** |
>
> **Note que aqui já é possível encontrar a resposta sem realizar os próximos produtos cartesianos, pois a única alternativa que inicia com 3 registros é a letra B. **Nesse caso, continuar simulando a execução irá gerar uma tabela de 64 linhas, 8 x 8 = 64 linhas para o próximo produto cartesiano.
>
> Porém, resumidamente, na segunda execução temos a mesma lógica. Agora, Bruna possui dois ancestrais imediatos (Joana, João) e Joana possui dois (João, Maria). Cada caminho de dois elos gera mais pares; alguns caminhos convergem no mesmo resultado, mas como não há unicidade declarada, cada rota produz uma linha distinta antes que o teste **NOT EXISTS** a descarte por repetição de valores.
>
> **Resultado da segunda execução:**
>
> Bruna → Joana → Maria ⇒ (Bruna, Maria)
>
> Bruna → João → Maria ⇒ (Bruna, Maria) segunda vez
>
> Bruna → João → Gabriel ⇒ (Bruna, Gabriel)
>
> Joana → João → Gabriel ⇒ (Joana, Gabriel)
>
> Joana → Maria → Gabriel ⇒ (Joana, Gabriel) segunda vez
>
> **Com isso, a relação cresce para treze linhas.** Na terceira execução, todo par criado pela junção já se encontra presente — seja como tupla única, seja como duplicata. O predicado **NOT EXISTS** falha para todas as combinações e nenhuma nova linha é acrescentada.
>
> **Assim, os contadores de inserções por execução são 3, depois 5, depois 0.**
>
> **GABARITO: LETRA B.**

### Q24 · #2570958 · FGV Fiscal de Rendas (Pref RJ) 2023 · sem resposta

Considere a existência de uma tabela relacional **N**, com apenas uma coluna, intitulada **numero**, contendo os números inteiros de 1 até 100, um em cada linha, como ilustrada a seguir.

**N**

**numero**
|

1 |

2 |

... |

99 |

100 |

Como pode haver discrepâncias entre implementações da linguagem SQL, é dado que a função **sqrt(x)** retorna a raiz quadrada de **x** e que a expressão **a % b** retorna o resto da divisão inteira de **a** por **b**.

Analise o comando SQL a seguir, que faz referência à tabela **N** descrita anteriormente.

select n1.numero * n2.numero

from N n1, N n2

where n1.numero <> n2.numero

O número de linhas do resultado produzido pela execução desse comando, sem contar a linha de títulos, é:

- **A)** 9.000
- **B)** 9.110
- **C)** 9.900 ✅
- **D)** 9.991
- **E)** 10.000

Gabarito: **C**

> [!quote]- Comentário do TEC
> **Gabarito:**** Letra C.**
>
> Caro Aluno, vamos analisar todas alternativas dessa questão.
>
> O comando SQL da questão está realizando uma operação de produto cartesiano entre a tabela N (representada por n1) e ela mesma (representada por n2).
>
> Em seguida, está filtrando os pares onde n1.numero é diferente de n2.numero.
>
> A tabela N possui 100 linhas (com números de 1 a 100). Quando fazemos um produto cartesiano de uma tabela com ela mesma, o número total de linhas no resultado será o produto do número de linhas de cada tabela. Neste caso, 100 * 100 = 10.000 linhas.
>
> Em seguida, a condição n1.numero <> n2.numero remove os casos em que n1.numero é igual a n2.numero. Isso exclui 100 casos (quando n1.numero é igual a n2.numero).
>
> Portanto, restam 10.000 - 100 = 9.900 linhas.
>
> Cada linha no resultado representa um par de números onde o primeiro número (n1.numero) é diferente do segundo número (n2.numero).
>
> É por isso que o resultado possui 9.900 linhas.
>
> Cada linha no resultado contém o produto dos números n1.numero e n2.numero.
>
> Entenda.
>
> - A Tabela Original N possui 100 linhas, numeradas de 1 a 100.
>
> - O produto cartesiano de N consigo mesma gera 10.000 linhas (100 * 100).
>
> - Por fim, temos o Filtro n1.numero <> n2.numero. Removemos as linhas onde n1.numero é igual a n2.numero. Isso remove 100 linhas (pois não queremos multiplicar um número por ele mesmo).
>
> - O resultado final é um conjunto de 9.900 linhas.
>
> - Cada linha no resultado representa o produto de dois números distintos de 1 a 100.
>
> - Por exemplo, se pegarmos a linha onde n1.numero = 2 e n2.numero = 3, o resultado será 2 * 3 = 6.
>
> Concluímos, assim, que a alternativa correta é a Letra c) .
>
> **Referências bibliográficas**:
>
> Database System Concepts. Abraham Silberschatz, Henry Korth and S. Sudarshan. McGraw-Hill Education. 2020.
>
> Fundamentals of Database Systems. Ramez Elmasri, Shamkant B. Navathe. Pearson. 2015.

### Q25 · #2346703 · FGV Analista-Tributário da Receita Federal do Brasil 2023 · sem resposta

Os principais Sistemas Gerenciadores de Bancos de Dados oferecem total suporte à linguagem SQL. Um aspecto importante da implementação do SQL é o tratamento para valores nulos quando esses são considerados como unknown values.

Nesse contexto, considere uma tabela T com colunas A e B, que podem conter valores nulos. T possui 100 registros e, em 50% das linhas, há pelo menos uma coluna preenchida com o valor NULL.

Considere a consulta a seguir:

SELECT * FROM T t1
WHERE t1.A = NULL or t1.B = NULL

O número máximo de linhas de resultados que seriam retornadas pela consulta é igual a

- **A)** 0. ✅
- **B)** 25.
- **C)** 50.
- **D)** 75.
- **E)** 100.

Gabarito: **A**

> [!quote]- Comentário do TEC
> **Gabarito: LETRA A. **
>
> **Vejamos:**
>
> **Questão clássica de concurso, por isso é sempre preciso estar atento. Nessa situação a pegadinha é utilizar o operador = (igual) para verificar a existência de valores nulos em uma tabela. O correto é utilizar o operador IS NULL para verificar possíveis valores nulos existentes.**
>
> Devido a forma como a linguagem SQL lida com os dados, é necessário que utilize uma lógica contendo três valores: **verdadeiro **(**True **ou **T**), **falso **(**False **ou **F**) e **desconhecido **(**unknown**). A lógica de três valores da SQL é necessária pois acaba sendo uma consequência do suporte a resultados null quando é preciso marcar dados ausentes. Se um valor nulo afetar o resultado de uma expressão lógica, o resultado não será verdadeiro nem falso, mas desconhecido (**unknown**). A lógica de três valores é parte integrante da SQL e é seguida por praticamente todos os bancos de dados SQL.
>
> O valor null em SQL significa basicamente algo como “poderia ser qualquer valor”. Ou seja, é impossível dizer se uma comparação com null é verdadeira ou falsa. É aí que entra o terceiro valor lógico, desconhecido. **Unknown **significa “verdadeiro ou falso, dependendo dos valores nulos”. Para melhor entendimento, vejamos abaixo o resultado de cada uma das seguintes comparações que são consideradas como resultado **unknown**:
>
> NULO = 1
>
> NULO <> 1
>
> NULO > 1
>
> NULO = NULO
>
> **É possível ver que nada é igual a nulo, isto é, nem mesmo nulo é igual a nulo, pois cada nulo é um nulo diferente. E é por esse motivo que a SQL tem o predicado IS NULL para testar se um valor é nulo ou não.**
>
> **O número máximo de linhas excluídas, independente do número de linhas existentes na tabela será 0, pois os operadores de comparação irão retornar Unknown, e assim nenhum registro será excluído da tabela. **

### Q26 · #2346704 · FGV Analista-Tributário da Receita Federal do Brasil 2023 · sem resposta

Num banco de dados relacional, considere uma tabela R, com duas colunas A e B, ambas do tipo string de caracteres, cuja instância é exibida a seguir.

[imagem: https://s3-sa-east-1.amazonaws.com/figuras.tecconcursos.com.br/20d94014-af08-4aae-ab52-601955cd3d75]

Nesse cenário analise os comandos a seguir.

**I**.

[imagem: https://s3-sa-east-1.amazonaws.com/figuras.tecconcursos.com.br/57d1072d-b06b-4bc9-9286-0aab2eede4e1]

**II**.

[imagem: https://s3-sa-east-1.amazonaws.com/figuras.tecconcursos.com.br/48a8c53e-03a0-4a38-bbf6-13edc87bc66e]

**III**.

[imagem: https://s3-sa-east-1.amazonaws.com/figuras.tecconcursos.com.br/ba972003-3c6a-4762-850b-1fd7f561b61b]

Assinale a lista que contém o número de registros deletados em cada um dos comandos **I**, **II **e **III**, respectivamente, quando executados separadamente e usando a mesma instância inicial descrita.

- **A)** 2, 2 e 0.
- **B)** 2, 4 e 0.
- **C)** 4, 4 e 4.
- **D)** 6, 5 e 6.
- **E)** 6, 6 e 6.

Gabarito: sem gabarito confiável

> [!quote]- Comentário do TEC
> **Resposta apresentada pela banca é LETRA D, entretanto discordo do gabarito e a questão deveria ter sido anulada.**
>
> OBS.: Logo de início é importante salientar que nem todos os SGBDs permitem realizar as operações indicadas com strings. Logo, cada SGBD pode apresentar diferentes resultados. Por padrão, como a questão não cita um SGBD específico, no caso o SQL Server que possui o padrão de concatenação indicado pelo símbolo **'+'**, a questão deveria considerar o padrão SQL ANSI.
>
> Basicamente, o American National Standards Institute (ANSI) é uma organização sem fins lucrativos que define padrões tecnológicos nos Estados Unidos. O ANSI trabalha com organizações e especialistas para desenvolver padrões que garantam a interoperabilidade e a qualidade dos produtos e serviços. Por sua vez, SQL significa Structured Query Language (Linguagem de Consulta Estruturada) e é a linguagem padronizada para acessar e manipular dados em bancos de dados relacionais. Visando padronizar os comandos existentes durante a evolução e aceitação do padrão SQL, o ANSI publicou várias versões do padrão SQL ao longo dos anos. Cada versão do padrão adiciona recursos e funcionalidades à linguagem. O SQL-86 foi o primeiro padrão, estabelecido em 1986. Posteriormente, houve atualizações significativas, denominadas SQL-92 e SQL-99, publicadas em 1992 e 1999, respectivamente. Esses padrões SQL definem as especificações para a linguagem de consulta estruturada (SQL) e ajudam a garantir a interoperabilidade entre diferentes sistemas de gerenciamento de banco de dados que implementam esses padrões. Além disso, algumas revisões e atualizações foram lançadas posteriormente.
>
> Quanto ao assunto abordado pela questão, abaixo é possível ver a imagem da publicação original que cita o funcionamento padrão da concatenação:
>
> [imagem: https://cdn.tecconcursos.com.br/figuras/8bc9fb47-bb77-4eb8-9be7-fc4dd3ebbde8]
>
> **Fonte:**
>
> **- X/Open CAE Specification. Data Management: Structured Query Language (SQL), Version 2. Published by X/Open Company Ltd., U.K. Página 59**
>
> **O livro ainda cita especificamente o funcionamento da concatenação na página 60. Abaixo selecionamos a parte principal:**
>
> [imagem: https://cdn.tecconcursos.com.br/figuras/0376e47b-a1b1-40a9-a473-928416e9ef2f]
>
> **- X/Open CAE Specification. Data Management: Structured Query Language (SQL), Version 2. Published by X/Open Company Ltd., U.K. Página 60**
>
> **TRADUÇÃO LITERAL:**
>
> **O resultado da operação de concatenação é o valor da string do operando que precede o operador ||, seguido pelo valor da string do operando que vem após o operador ||.**
>
> **Embora o padrão ANSI SQL defina uma linguagem comum para acessar e manipular dados em bancos de dados relacionais os SGBDs podem fazer implementações e criar padrões próprios. De forma geral, o padrão é importante porque garante que os programas escritos em SQL possam funcionar com diferentes bancos de dados. Isso permite que os desenvolvedores de software escrevam programas que possam acessar dados em muitos bancos de dados diferentes, sem precisar se preocupar com as particularidades de cada banco de dados. No entanto, o padrão ANSI define os comandos básicos para consulta e manipulação de dados. Cada fornecedor de SGBD pode adicionar seus próprios recursos e funcionalidades ao padrão ANSI SQL. Por exemplo, alguns fornecedores podem adicionar suporte para novos tipos de dados, novos operadores ou novas funções. Isso significa que, embora os programas escritos em SQL sejam geralmente compatíveis com diferentes SGBDs, eles podem não aproveitar todos os recursos e funcionalidades disponíveis em cada SGBD. Por exemplo, um programa escrito em SQL que usa um tipo de dado específico pode não funcionar corretamente em um SGBD que não suporta esse tipo de dado.**
>
> **Portanto, considerando que os demais SGBDs utilizados no mercado utilizam o padrão de concatenação através dos símbolos "||" e que a questão não faz qualquer menção ao SGBD utilizado para a resolução, a mesma deveria considerar o padrão ANSI. **
>
> **Vamos resolver a questão considerando o padrão correto (SQL ANSI). Vejamos:**
>
> Para resolver essa questão, é importante entender o conceito do comando Exists (e not Exists). O comando, em resumo, testa para cada tupla do select externo a existência ou não do valor em alguma tupla na subquery. Ou seja, se a linha atual do select externo (é feito para todas as linhas do select externo) estiver presente em pelo menos algum lugar da tabela resultado da subquery o resultado do where exists será TRUE e a linha será apresentada.
>
> **Ou, em outras palavras, a subconsulta é executada para cada linha da tabela da consulta externa e retorna TRUE quando for verdadeiro. **
>
> **I. - DELETE FROM R WHERE EXISTS (SELECT * FROM R r1 WHERE R.A = r1.A and R.B = r1.B) - Serão excluídas 6 tuplas. **Na situação apresentada será testada para cada tupla da tabela R se a mesma existe também na tabela r1 (r1 é o alias de R, ou seja, é uma cópia da tabela R). Como todo o conjunto da query externa está contido na query interna (pois as tabelas são cópias), todos os dados da tabela serão apagados.
>
> **Para entender melhor vejamos:**
>
> Na primeira iteração, o comando do SELECT externo irá selecionar a primeira tupla contendo {'Pedro', 'Joao'}, conforme abaixo:
>
> [imagem: https://s3-sa-east-1.amazonaws.com/figuras.tecconcursos.com.br/5a1925a2-b725-4b35-8875-104f90de300a]
>
> O comando EXISTS irá verificar dentro do conjunto da subquery r1 (que é igual ao conjunto R) se existe uma tupla equivalente. A tupla existe duas vezes no conjunto r1, conforme é possível ver abaixo:
>
> [imagem: https://s3-sa-east-1.amazonaws.com/figuras.tecconcursos.com.br/5f17fd53-becc-4adc-9868-783600c1ff43]
>
> Como a tupla existe duas vezes no conjunto r1 a subquery retorna TRUE (é importante salientar que o comando EXISTS irá parar a validação já na primeira correspondência de valor existente) e a linha é apagada em R.
>
> Na segunda iteração, o comando do SELECT externo irá selecionar a próxima tupla que contém {'Maria', 'Ida'}, conforme abaixo:
>
> [imagem: https://s3-sa-east-1.amazonaws.com/figuras.tecconcursos.com.br/5fac64ed-6d84-4817-b92e-5b025d677f3b]
>
> O comando EXISTS irá verificar dentro do conjunto da subquery r1 se existe pelo menos uma tupla equivalente. A tupla existe duas vezes no conjunto r1, conforme é possível ver abaixo:
>
> [imagem: https://s3-sa-east-1.amazonaws.com/figuras.tecconcursos.com.br/c813784a-4e9e-44f0-9052-1bca2b93fc77]
>
> Como a tupla existe r1 a subquery retorna TRUE, e a linha é apagada em R.
>
> **A mesma operação é realizada para todas as tuplas de R. Como já mencionado, por serem tabelas iguais todas as linhas retornarão TRUE, excluindo dessa forma todos os dados da tabela.**
>
> **II - DELETE from R where EXISTS (select * from R r1 where R.A + R.B > r1.A + r1.B) - Não será excluída nenhuma tupla - **A maior parte dos SGBDs realiza operações somente com valores numéricos. Dessa forma, no caso apresentado, a maior parte dos SGBDs não faz qualquer operação, ou seja, ao executar o comando **SELECT R.A + R.B FROM R **(considerando a tabela e os dados apresentados), será retornado o valor 0 para cada tupla, ou seja, o resultado será igual a:
>
> [imagem: https://s3-sa-east-1.amazonaws.com/figuras.tecconcursos.com.br/eb2bf6e6-daba-49e8-ba8c-3e9cbb1d639f]
>
> Nesse comando, ocorre a mesma situação que descrita no comando anterior. Como a tabela R compara os dados com a tabela r1 (os dados são iguais pois as tabelas são iguais), o comando EXISTS irá comparar todas as linhas da soma da query externa (**R.A + R.B**) que possuem valor maior que QUALQUER linha da soma da query interna (**r1.A + r1.B**). Como ambas as queries retornam 0, conforme é possível ver na imagem abaixo, nenhuma tupla é excluída, pois não existe qualquer tupla em R que possui a soma dos atributos maior que a soma dos atributos de r1:
>
> [imagem: https://s3-sa-east-1.amazonaws.com/figuras.tecconcursos.com.br/3218f0c6-2ec7-4e94-85e7-8cda30f62d75]
>
> Ou seja, não será excluída qualquer linha. Se ao invés do símbolo maior (>) fosse colocado o símbolo =, então seriam excluídas todas as linhas de R, pois existem em r1 pelo menos um registro para cada registro em R que satisfaz a igualdade.
>
> **III - DELETE FROM R WHERE R.A + R.B in (SELECT A + B FROM R) - Serão excluídas 6 tuplas. **O comando IN possui um funcionamento muito parecido com o comando EXISTS (entretanto ambos lidam de formas diferentes com conjuntos que contêm dados vazios, além de possíveis questões de desempenho envolvidas conforme o SGBD utilizado). Basicamente, o operador IN pode ser considerado uma abreviação para várias condições OR. Através do operador IN é possível verificar se um valor específico corresponde a algum valor presente em uma lista ou subconsulta passada como parâmetro a uma cláusula de filtragem WHERE.
>
> Assim como explicado no comando da afirmativa anterior, a subquery irá selecionar o valor 0 para o comando SELECT A + B FROM R, ou seja, seria o mesmo que executar:
>
> **DELETE FROM **R **WHERE **R.A + R.B **IN (0)**
>
> **Ou conforme representado abaixo:**
>
> [imagem: https://s3-sa-east-1.amazonaws.com/figuras.tecconcursos.com.br/c3340e64-a567-400d-9803-e4ae709b7c7e]
>
> Por sua vez, a query principal irá retornar 0 para todas as linhas, pois R.A + R.B é igual a 0, conforme é possível ver abaixo:
>
> [imagem: https://s3-sa-east-1.amazonaws.com/figuras.tecconcursos.com.br/81823902-2b54-4d2d-8896-eef0c16fbc06]
>
> **Como a soma de cada linha corresponde ao resultado do operador IN, então todas as 6 linhas serão excluídas.**
>
> **POR FIM, ****A RESPOSTA CORRETA SERIA 6, 0 e 6, ****OU SEJA****, NENHUMA ALTERNATIVA POSSUI RESPOSTA CORRETA.**
>
> **Fonte:**
>
> **- X/Open CAE Specification. Data Management: Structured Query Language (SQL), Version 2. Published by X/Open Company Ltd., U.K. **
>
> **- https://blog.ansi.org/sql-standard-iso-iec-9075-2023-ansi-x3-135/#gref**
>
> **- ANSI SQL STANDARD - https://bilder.buecher.de/zusatz/10/10430/10430378_lese_1.pdf**

### Q27 · #2047024 · FGV Agente de Tributos Estaduais (SEFAZ BA) 2022 · sem resposta

Considere a seguinte tabela em um banco de dados relacional.

[imagem: https://s3-sa-east-1.amazonaws.com/figuras.tecconcursos.com.br/f41be577-f77b-4660-b51e-8edd94c9079a]

Assinale a opção que indica o comando SQL utilizado para localizar todos os nomes completos dos employees, cujos primeiros nomes começam com as letras Ma.

- **A)** SELECT  first_name;  last_name;  FROM  employees;
- **B)** SELECT *  FROM  employees  WHERE  first_name = 'Ma';
- **C)** SELECT *  FROM  employees  WHERE  first_name = 'Ma*';
- **D)** SELECT  employee_id,  first_name,  last_name  FROM  employees  WHERE  first_name LIKE 'Ma%'; ✅
- **E)** SELECT  employee_id,  first_name,  last_name  FROM  employees  WHERE  first_name IN 'Ma_';

Gabarito: **D**

> [!quote]- Comentário do TEC
> **Gabarito: LETRA D.**
>
> **Assinale a opção que indica o comando SQL utilizado para localizar todos os nomes completos dos employees, cujos primeiros nomes começam com as letras Ma.**
>
> O examinador quer o conhecimento a da cláusula LIKE do candidato!
>
> Galera, quando falamos de padrão em uma coluna, estamos falando do operador **"LIKE"**[1]**:**
>
> O operador LIKE é usado em uma cláusula WHERE **para pesquisar um padrão especificado em uma coluna.**
>
> Existem dois **curingas (wildcards)** geralmente usados em conjunto com o operador LIKE:
>
> - O sinal de porcentagem (%) representa zero, um ou vários caracteres
>
> - O sinal de sublinhado (_) representa um único caractere
>
> Alguns exemplos do uso do operador LIKE:
>
> LIKE Operator |
> Description |
>
> **WHERE Nome LIKE 'a%'** |
> **Encontra qualquer valor que começa com "a"** |
>
> WHERE Nome LIKE '%a' |
> Encontra qualquer valor que termina "a" |
>
> WHERE Nome LIKE '%or%' |
> Encontra qualquer valor que tem "or" em qualquer posição |
>
> WHERE Nome LIKE '_r%' |
> Encontra qualquer valor que tem "r" na segunda posição |
>
> WHERE Nome LIKE 'a_%' |
> Encontra todos os valores que começam com "a" e tem pelo menos 2 caracteres de comprimento |
>
> WHERE Nome LIKE 'a__%' |
>
> Encontra qualquer valor que comece com "a" e tenha pelo menos 3 caracteres
>
> |
>
> WHERE Nome LIKE 'a%o' |
> Encontra todos os valores que começam com "a" e terminam com "o" |
>
> Na questão ele quer "**primeiros nomes começam com as letras Ma. **"
>
> Então para isso, vamos usar a primeira opção da tabela!
>
> Os registros que comecem com Ma e depois contenham **qualquer cadeia de caracteres (zero ou mais caracteres) **na coluna fist_name** **da tabela employees**.**
>
> EX: **Ma**a, **Ma**b, **Ma**c, **Ma**rcia, **Mar**cos, (tudo que comece com "Ma").
>
> Portanto, gabarito da questão **LETRA D.**
>
> **a)** seleciona todos os registros sem filtro
>
> **b)** seleciona o registro que seja igual a Ma e não que comece com Ma
>
> **c)** seleciona o registro que seja igual a Ma*, não usa o padrão, para o sgbd entender que se quer uma padrão, tem que usar o LIKE
>
> **e)** Idem LETRA B
>
> **Fonte:** [1]https://www.w3schools.com/sql/sql_like.asp

### Q28 · #1989818 · FGV Gestor de Tecnologia da Informação da Fazenda Estadual (Sefaz AM) 2022 · sem resposta

Considere uma tabela T de um banco de dados relacional formada pelas colunas A, B, C e D.

Sabe-se que as dependências funcionais

A → B
C → A
C → D
D → C

se verificam para qualquer instância de T.

Assinale a declaração de constraints do tipo UNIQUE que deve ser empregada na criação da tabela T de modo que o esquema relacional atenda aos requisitos da Forma Normal Boyce-Codd.

- **A)** CONSTRAINT ... UNIQUE (A, C)
- **B)** CONSTRAINT ... UNIQUE (A, C, D)
- **C)** CONSTRAINT ... UNIQUE (A, D)
- **D)** CONSTRAINT ... UNIQUE (C)  CONSTRAINT ... UNIQUE (D)
- **E)** CONSTRAINT ... UNIQUE (A)  CONSTRAINT ... UNIQUE (C).  CONSTRAINT ... UNIQUE (D). ✅

Gabarito: **E**

> [!quote]- Comentário do TEC
> Caro Aluno, vamos analisar todas alternativas dessa questão.
>
> Considere uma tabela T de um banco de dados relacional formada pelas colunas A, B, C e D.
>
> Sabe-se que as dependências funcionais
>
> A → B
>
> C → A
>
> C → D
>
> D → C
>
> se verificam para qualquer instância de T.
>
> Assinale a declaração de constraints do tipo UNIQUE que deve ser empregada na criação da tabela T de modo que o esquema relacional atenda aos requisitos da Forma Normal Boyce-Code.
>
> **a) ** CONSTRAINT ... UNIQUE (A, C)
>
> **Alternativa Errada. **Para essa questão, dois conceitos são importantes: normalização e dependência funcional.
>
> Em sentido amplo, podemos afirmar que normalizar significa organizar os dados da forma mais otimizada possível. O objetivo principal é garantir que as ações dos usuários, ao modificar o conteúdo das tabelas do banco de dados, não impliquem consequências inesperadas e (ou) anomalias de atualização, deleção ou inserção. Isso ocorre quando as tabelas possuem redundâncias não controladas.
>
> Nessa linha, podemos afirmar que o processo de normalização é um método de reorganização para um projeto de banco de dados, com o fito de garantir armazenamento consistente, bem como evitar anomalias de atualização e (ou) redundância não controlada dos dados.
>
> A dependência funcional, por sua vez, corresponde à restrição de duas ou mais colunas de uma relação (tabela). Para as colunas A e B de uma tabela, observa-se que A determina B, se existe no máximo uma valor de A para cada valor de B. Por exemplo, na tabela de banco de dados de um hospital, o número de cadastro de pessoa física (CPF) determina a cidade de nascimento do paciente, se existir no máximo um valor de cidade de nascimento para cada CPF (CPFPaciente ->CidadeNascimento).
>
> Na representação A -> B (A determina B) , A é denominado determinante e Y de determinado. Nesse caso, é relevante anotar que se duas duplas (linhas da tabela) tiverem o mesmo valor para A, então essas tuplas também terão o mesmo valor de B.
>
> Acrescenta-se que se pode classificar as dependências funcionais em triviais e não triviais:
>
> - dependência funcional trivial: se A -> B e A contém B , trata-se de dependência funcional trivial
>
> Por exemplo, para o conjunto de atributos (X, Y, Z, W, T), podemos afirmar que X, Y, Z -> Z é uma dependência funcional trivial
>
> - dependência funcional não trivial: se A -> B e A não contém B , trata-se de dependência funcional não trivial.
>
> Por exemplo, para o conjunto de atributos (X, Y, Z, W, T), podemos afirmar que X, Y -> W é uma dependência funcional não trivial.
>
> Por fim, a dependência funcional também apresenta as seguintes propriedades:
>
> - Reflexividade: Se B está contido em A , então A -> B
>
> - Aumentativa: Se A -> B, então AC -> BC.
>
> - Transitividade: Se A -> B e B -> C , então A -> C.
>
> - União: Se A -> B e A -> C , então A -> BC.
>
> - Decomposição / Separação: Se A -> BC então A -> B e A -> C.
>
> Portanto, **ao analisar atentamente o enunciado dessa questão**, observa-se:
>
> - Ocorrência de transitividade. Isso porque C → A e A → B, então C → B ;
>
> - As colunas A, C e D são determinantes;
>
> - A coluna B é a única coluna que podemos denominar de determinada.
>
> Com essas três observações acima, já é possível resolvermos essa questão. Isso porque a Forma Normal Boyce-Code (FNBC) é uma forma mais restritiva de 3FN. Podemos afirmar que toda relação em FNBC, também está em 3FN. Ainda, acrescenta-se que, uma relação está em FNBC, se para toda dependência funcional X → Y , X é uma superchave. O objetivo da FNBC é eliminar dependência funcional cujo determinante não é chave candidata. Logo, ao analisar as dependências funcionais apresentadas na questão, verifica-se que na dependência funcional D → C, o atributo determinante B deve ser superchave mínima (chave primária), para que a tabela T atenda a um dos requisitos da FNBC. Por esse motivo, o atributo D deve ter as propriedades de chave primária: unicidade, not null e irredutibilidade.
>
> Por essa razão, essa alternativa está errada, uma vez que atribuiu a declaração de constraints do tipo UNIQUE apenas para as colunas A e C (faltou a coluna determinante D).
>
> **b) ** CONSTRAINT ... UNIQUE (A, C, D)
>
> **Alternativa Errada. **Essa alternativa poderia ser considerada se os atributos (A, C, D) constituíssem uma superchave.
>
> Lembre-se de que superchave é um conjunto de atributos em uma tabela que não se repete em nenhuma das linhas da tabela. Uma superchave é um conjunto de atributos que tem a característica de restringir o conjunto de tuplas (linhas) de uma relação a apenas uma linha.
>
> Superchave mínima, por seu turno, é o estado da relação em que qualquer remoção de atributo que compõe a chave fará com que a chave deixe de ser superchave da relação.
>
> Por isso, essa alternativa está errada.
>
> **c) ** CONSTRAINT ... UNIQUE (A, D)
>
> **Alternativa Errada. **De igual modo, essa alternativa está errada, uma vez que atribuiu a declaração de constraints do tipo UNIQUE apenas para as colunas A e D (faltou a coluna determinante C).
>
> **d) ** CONSTRAINT ... UNIQUE (C)
>
> CONSTRAINT ... UNIQUE (D)
>
> **Alternativa Errada. **Aqui também essa alternativa está errada, uma vez que atribuiu a declaração de constraints do tipo UNIQUE apenas para as colunas C e D (faltou a coluna determinante A).
>
> **e) ** CONSTRAINT ... UNIQUE (A)
>
> CONSTRAINT ... UNIQUE (C).
>
> CONSTRAINT ... UNIQUE (D).
>
> **Alternativa Correta. **Isso mesmo !!! As colunas A, C e D são determinantes. Logo, devem ter as propriedades de chave primária: unicidade, not null e irredutibilidade. A coluna B é a única coluna que podemos denominar de determinada. O objetivo da FNBC é eliminar dependência funcional cujo determinante não é chave candidata. Para a tabela em que um esquema tem mais de uma chave, cada uma dessas chaves é denominada chave candidata. Todo determinante é uma chave candidata.
>
> É relevante anotar que há ocorrência de transitividade na tabela T. Isso porque C → A e A → B, então C → B. Para atender aos requisitos da FNBC, é necessário eliminar essa transitividade. Isso porque a Forma Normal Boyce-Code (FNBC) é uma forma mais restritiva de 3FN. Podemos afirmar que toda relação em FNBC, também está em 3FN. Ainda, acrescenta-se que, uma relação está em FNBC, se para toda dependência funcional X → Y , X é uma superchave.
>
> Concluímos, assim, que a alternativa correta é a Letra e) .
>
> **Gabarito: ****Letra E).**
>
> **Referências bibliográficas**:
>
> - Database System Concepts. Abraham Silberschatz, Henry Korth and S. Sudarshan. McGraw-Hill Education. 2020.
>
> - Fundamentals of Database Systems. Ramez Elmasri, Shamkant B. Navathe. Pearson. 2015.

### Q29 · #1989822 · FGV Gestor de Tecnologia da Informação da Fazenda Estadual (Sefaz AM) 2022 · sem resposta

Com referência à otimização de consultas SQL para bancos de dados relacionais, assinale a opção que apresenta a cláusula que potencialmente pode causar maiores problemas de desempenho, por si só, quando são manipuladas tabelas com grande número de registros.

- **A)** DISTINCT
- **B)** EXISTS
- **C)** LIKE ✅
- **D)** NOT EXISTS
- **E)** ORDER BY

Gabarito: **C**

> [!quote]- Comentário do TEC
> Gabarito: **letra C**
>
> Gabarito do professor: **ANULADA**
>
> **Com referência à otimização de consultas SQL para bancos de dados relacionais, assinale a opção que apresenta a cláusula que potencialmente pode causar maiores problemas de desempenho, por si só, quando são manipuladas tabelas com grande número de registros.**
>
> Acho que a questão seria passível de **ANULAÇÃO** por ser extremamente vaga com relação ao que ela pede... Qualquer um dos comandos abaixo, mesmo tendo grande número de registros por tabela, pode ter tanto um desempenho razoável quanto um péssimo desempenho em termos de memória e processamento, dependendo da consulta que é feita. Por si só, a meu ver, nenhum operador é capaz de causar problemas de desempenho em tabelas com número alto de registros. Talvez o operador LIKE, por precisar utilizar pattern matching (casamento de padrões) além da busca de cada tupla, seja o que tem maior complexidade de tempo (O(m*n) no pior caso, onde m é o número de registros e n é a quantidade máxima de caracteres em um atributo), mas se a questão queria o operador com complexidade de tempo no pior caso, ela deveria ter deixado explícito na questão, e não foi o que ocorreu! Assim, sugiro a **ANULAÇÃO **da questão.

### Q30 · #1989821 · FGV Gestor de Tecnologia da Informação da Fazenda Estadual (Sefaz AM) 2022 · sem resposta

Analise o comando a seguir.

SELECT * FROM T1 FULL OUTER JOIN T2 ON T1.A=T2.A

Sabe-se que a coluna A foi definida como chave primária tanto em T1 como em T2, e que T1 e T2 contêm, respectivamente, 20 e 30 linhas.

Assinale a opção que apresenta a estimativa do número de linhas produzidas pela execução do comando acima.

- **A)** 20, exatamente.
- **B)** 30, exatamente.
- **C)** 600, exatamente.
- **D)** Entre 20 e 30.
- **E)** Entre 30 e 50. ✅

Gabarito: **E**

> [!quote]- Comentário do TEC
> Gabarito: **letra E**
>
> **Analise o comando a seguir.**
>
> ** **
>
> **SELECT * FROM T1 FULL OUTER JOIN T2 ON T1.A=T2.A**
>
> ** **
>
> **Sabe-se que a coluna A foi definida como chave primária tanto em T1 como em T2, e que T1 e T2 contêm, respectivamente, 20 e 30 linhas.**
>
> ** **
>
> **Assinale a opção que apresenta a estimativa do número de linhas produzidas pela execução do comando acima.**
>
> Vamos repetir o comando dado colorindo-o adequadamente:
>
> SELECT * FROM T1 FULL OUTER JOIN T2 ON T1.A=T2.A
>
> O comando destacado em laranja realizar um FULL OUTER JOIN entre as tabelas T1 e T2. Este tipo de junção, quando aplicado no caso acima, retorna uma tabela formada pela união entre as tabelas T1 e T2 dando o "match" no atributo A, e unindo as tuplas de acordo com o valor de A. Observe que os atributos de T1 e T2 não necessariamente são os mesmos, e isto pode levar ao fato de a tabela retornada pelo FULL OUTER JOIN ter alguns campos que não tem valor nenhum (neste caso, os campos são preenchidos com o valor NULL). Por exemplo, suponha que T1 tenha as colunas (A, B) e T2 tenha as colunas (A, C). O comando em laranja retornará uma tabela com as colunas (A, B, C), preenchendo os campos de acordo com os valores de B em T1 e C em T2, e preenchendo com nulo os demais campos.
>
> Como não sabemos quais são as tabelas T1 e T2, podemos apenas especular sobre o número de tuplas (linhas) da tabela resultante.
>
> Se o conjunto formado pelos valores de A em T1 e o conjunto formado pelos valores de A em T2 forem disjuntos (não tiverem elementos em comum), o número de linhas será a soma entre o número de linhas de T1 e o número de linhas de T2, ou seja, de 30 + 20 = 50, e este é o pior caso. Ou seja, na pior das hipóteses, a tabela resultante terá 50 tuplas.
>
> No melhor caso, o conjunto dos valores de A em T1 está contido no conjunto de valores de A em T2, caso em que o número de linhas resultante será dado pelo maior número de linhas entre T1 e T2, que é 30. Este é o melhor caso, ou seja, na melhor das hipóteses, a tabela resultante terá 30 tuplas.
>
> Assim, a consulta resultante terá entre **30 e 50 linhas (letra E)**.

### Q31 · #1703432 · FGV Auditor Fiscal da Receita Estadual (SEFAZ ES) 2021 · sem resposta

Texto associado

Considere um banco de dados relacional contendo as tabelas T, R e S, cujas instâncias são exibidas a seguir.

[imagem: https://s3-sa-east-1.amazonaws.com/figuras.tecconcursos.com.br/e11ea992-ca7b-46f4-91a5-89abf8f60d23]

[imagem: https://s3-sa-east-1.amazonaws.com/figuras.tecconcursos.com.br/36cdff76-94eb-4c86-af46-6f93b4d4323d]

[imagem: https://s3-sa-east-1.amazonaws.com/figuras.tecconcursos.com.br/a15a7bb7-b258-4cc4-a791-288f23066935]

Considere a tabela T e a execução dos dois comandos SQL a seguir.

[imagem: https://s3-sa-east-1.amazonaws.com/figuras.tecconcursos.com.br/087358fd-4511-436a-ab93-1a96f5cdd0a8]

Sem considerar as linhas de títulos, assinale o número de linhas produzidas por cada comando, na ordem.

- **A)** Seis/zero.
- **B)** Seis/seis.
- **C)** Seis/sete.
- **D)** Sete/seis. ✅
- **E)** Sete/sete.

Gabarito: **D**

> [!quote]- Comentário do TEC
> **Gabarito: letra D**
>
> Vamos relembrar as tabelas dadas na questão (começando pela tabela T):
>
> **A** |
> **B** |
> **C** |
>
> **10** |
> LPG Participações |
> S |
>
> **20** |
> Serviços & Gerenciamento Remoto |
> N |
>
> **50** |
> Academia Americana |
> S |
>
> **70** |
> Distribuidora São João de Artigos para Festas |
> S |
>
> Agora vamos à tabela S:
>
> **G** |
> **H** |
> **I** |
>
> **10** |
> 12040 |
> 12 |
>
> **10** |
> 12041 |
> 12 |
>
> **50** |
> 1497 |
> 12 |
>
> **50** |
> 1498 |
> 10 |
>
> **70** |
> 214 |
> 20 |
>
> **50** |
> 215 |
> 12 |
>
> Agora vamos relembrar os comandos dados na questão, colorindo-os de forma a melhorar o entendimento de cada uma das consultas:
>
> **SELECT T.***
>
> **FROM ****T LEFT JOIN S ON T.A = S.G**
>
> **ORDER BY 2**
>
> **SELECT T.***
>
> **FROM ****T RIGHT JOIN S ON T.A = S.G**
>
> **ORDER BY 2**
>
> (As cláusulas ORDER BY não afetam o número de linhas do resultado final)
>
> Cada um dos trechos destacados em amarelo corresponde a uma tabela formada pela junção entre tabelas. O comando LEFT JOIN acima irá juntar as duas tabelas na intersecção dos valores de **T.A = S.G **acrescido dos valores do atributo da tabela da esquerda, enquanto o comando RIGHT JOIN irá juntar as duas tabelas na intersecção dos valores de **T.A = S.G** porém acrescentando os valores do atributo da tabela da direita.
>
> A questão pede o número de linhas produzidas por cada um dos comandos. A tabela T possui 4 linhas, e a tabela S possui 6 linhas. Com relação à tabela
>
> **T LEFT JOIN S ON T.A = S.G**
>
> , há os seguintes elementos repetidos na intersecção de **T.A = S.G**: **10**,** 10**,** 50**,** 50**,** 70 **e** 50** (totalizando 6 elementos). Como aqui há um LEFT JOIN, teremos que acrescentar a estes elementos a tupla restante (cujo T.A é igual a 20), alcançando então **6 + 1 = 7 tuplas**.
>
> Agora vamos ao RIGHT JOIN:
>
> **T RIGHT JOIN S ON T.A = S.G**
>
> Aqui temos os mesmos 6 elementos na intersecção de **T.A = S.G** (**10**,** 10**,** 50**,** 50**,** 70 **e** 50**), entretanto agora, em virtude do RIGHT JOIN, teremos que acrescentar também as tuplas da direita que não satisfazem a intersecção. Como não há nenhum valor de T.A fora da intersecção, nenhum valor adicional é acrescentado, totalizando então **6 + 0 = 6 tuplas**.
>
> **Assim, a resposta é a letra D.**

### Q32 · #1703457 · FGV Auditor Fiscal da Receita Estadual (SEFAZ ES) 2021 · sem resposta

Texto associado

Considere um banco de dados relacional contendo as tabelas T, R e S, cujas instâncias são exibidas a seguir.

[imagem: https://s3-sa-east-1.amazonaws.com/figuras.tecconcursos.com.br/e11ea992-ca7b-46f4-91a5-89abf8f60d23]

[imagem: https://s3-sa-east-1.amazonaws.com/figuras.tecconcursos.com.br/36cdff76-94eb-4c86-af46-6f93b4d4323d]

[imagem: https://s3-sa-east-1.amazonaws.com/figuras.tecconcursos.com.br/a15a7bb7-b258-4cc4-a791-288f23066935]

No contexto da instância da tabela S, considere a execução do comando SQL a seguir.

[imagem: https://s3-sa-east-1.amazonaws.com/figuras.tecconcursos.com.br/852e0e29-244d-46fc-b5fa-9345afb5d2c4]

Assinale o conjunto de linhas que corresponde ao resultado produzido pelo referido comando.

- **A)** [imagem: https://s3-sa-east-1.amazonaws.com/figuras.tecconcursos.com.br/5b9e2878-713c-4c77-b9f4-b103b3f53a06]
- **B)** [imagem: https://s3-sa-east-1.amazonaws.com/figuras.tecconcursos.com.br/446de35f-870b-4298-b5af-ca1201dac33b]
- **C)** [imagem: https://s3-sa-east-1.amazonaws.com/figuras.tecconcursos.com.br/c252cdc9-38b6-425d-b370-21f0c19525c1]
- **D)** [imagem: https://s3-sa-east-1.amazonaws.com/figuras.tecconcursos.com.br/8bc4f5a4-ce4d-456a-b8a1-529a0c0df6f1]
- **E)** [imagem: https://s3-sa-east-1.amazonaws.com/figuras.tecconcursos.com.br/b16c9f61-c1c1-4cb7-ba7f-f0b572965f43]

Gabarito: sem gabarito confiável

## Sublinguagens SQL (DDL, DML, DQL, DCL e DTL) (6)

### Q33 · #4076664 · FGV Analista (TJ SC) 2026 · sem resposta

Jonas é administrador de banco de dados do Tribunal de Justiça de Santa Catarina. Em sua rotina, realiza criação, manipulação e definição de dados por meio de linguagem SQL, atendendo às demandas da equipe de desenvolvimento de sistemas. Em determinada tarefa, verificou que havia criado uma tabela de forma equivocada e que ela não seria mais necessária, inclusive em sua estrutura.

Diante disso, para eliminar definitivamente essa tabela, ele deve utilizar o comando

- **A)** TRUNCATE table.
- **B)** DELETE table.
- **C)** UPDATE table.
- **D)** GRANT table.
- **E)** DROP table.

Gabarito: sem gabarito confiável

### Q34 · #4197752 · FGV Auditor de Controle Externo (TCE-PE) 2026 · sem resposta

Durante a implantação de um banco de dados, foram executados os comandos SQL a seguir.

CREATE TABLE auditor (
id_auditor INT PRIMARY KEY,
nome_auditor VARCHAR(120)
);

INSERT INTO auditor (id_auditor, nome_auditor)
VALUES (101, 'Marina Souza');

GRANT SELECT ON auditor TO usuario_consulta;
Considerando as categorias DDL, DML e DCL, os comandos CREATE TABLE, INSERT INTO e GRANT são classificados, respectivamente, como

- **A)** DDL, DML e DCL.
- **B)** DML, DDL e DCL.
- **C)** DCL, DML e DDL.
- **D)** DDL, DCL e DML.
- **E)** DML, DCL e DDL.

Gabarito: sem gabarito confiável

### Q35 · #3251683 · FGV Analista Administrativo (TCE-RR) 2025 · sem resposta

Assinale a opção que contém apenas comandos da linguagem de criação de dados (DDL – Data Definition Language).

- **A)** INSERT, DROP, ALTER.
- **B)** ALTER, CREATE e DROP.
- **C)** INSERT, UPDATE e DROP.
- **D)** CREATE, ALTER e DELETE.
- **E)** ALTER, UPDATE e DELETE.

Gabarito: sem gabarito confiável

### Q36 · #3605518 · FGV Analista de Controle Externo (TCE-PE) 2025 · sem resposta

SQL é uma linguagem de banco de dados abrangente que inclui comandos para definição de dados (DDL - Data Definition Language), manipulação de dados (DML - Data Manipulation Language), controle (DCL – Data Control Language), dentre outros.

Neste contexto, avalie as afirmativas a seguir e assinale (V) para verdadeira e (F) para falsa.

**( ) **O comando para apagar registros em uma tabela é o DELETE.

**( )** Os comandos REVOKE, UPDATE e TRUNCATE pertencem, respectivamente, aos subconjuntos DCL, DML e DDL.

**( ) **O comando SAVEPOINT é um dos comandos do subconjunto DCL.

**( ) **O comando DROP pertence ao subconjunto DDL, sendo usado para limpar completamente uma tabela mantendo sua estrutura original.

As afirmativas são, respetivamente,

- **A)** V – V – F – F.
- **B)** F – V – V – V.
- **C)** V – F – F – V.
- **D)** F – F – V – F.
- **E)** V – V – F – V.

Gabarito: sem gabarito confiável

### Q37 · #3603157 · FGV Auditor de Controle Externo (TCE-PE) 2025 · sem resposta

Considere o script SQL a seguir, desenvolvido para o controle de estoque de estoque de uma loja.

• (Comando 1) Criação de tabela de produtos

CREATE TABLE Produto (

id_produto INT PRIMARY KEY,

nome VARCHAR(120) NOT NULL,

preco NUMERIC(10,2) NOT NULL,

quantidade INT NOT NULL

);

• (Comando 2) Inserção de dado inicial

INSERT INTO Produto (id_produto, nome, preco, quantidade)

VALUES (1, 'Mouse Óptico', 49.90, 100);

• (Comando 3) View para produtos sem estoque

CREATE VIEW vw_produtos_em_falta AS

SELECT id_produto, nome FROM Produto WHERE quantidade = 0;

• (Comando 4) Procedure para atualizar preço

CREATE PROCEDURE atualizar_preco(p_id INT, p_preco

NUMERIC(10,2))

BEGIN

UPDATE Produto SET preco = p_preco WHERE id_produto = p_id;

END;

• (Comando 5) Trigger para log de mudanças de preço

CREATE TRIGGER trg_log_preco

AFTER UPDATE OF preco ON Produto

FOR EACH ROW

BEGIN

INSERT INTO LogAlteracoes(id_produto, campo, valor_antigo, valor_novo, dt_evento)

VALUES (OLD.id_produto, 'preco', OLD.preco, NEW.preco,

CURRENT_TIMESTAMP);

END;

• (Comando 6) Atualização de quantidade

UPDATE Produto SET quantidade = quantidade - 1 WHERE

id_produto = 1;

• (Comando 7) Remoção de produtos sem estoque

DELETE FROM Produto WHERE quantidade = 0;

• (Comando 8) Concessão de permissão de leitura

GRANT SELECT ON Produto TO analista;

• (Comando 9) Alteração de esquema da tabela

ALTER TABLE Produto ADD COLUMN ativo BOOLEAN DEFAULT TRUE;

• (Comando 10) Revogação de permissão de inserção

REVOKE INSERT ON Produto FROM analista;

As instruções do tipo DML são executadas nos comandos:

- **A)** 1 – 3 – 4.
- **B)** 2 – 6 – 7.
- **C)** 2 – 8 – 10.
- **D)** 3 – 5 – 9.
- **E)** 1 – 7 – 10.

Gabarito: sem gabarito confiável

### Q38 · #2448110 · FGV Fiscal de Tributos Estaduais (MT) 2023 · sem resposta

No contexto da concessão de privilégios/permissões na administração de bancos de dados relacionais, assinale a opção que indica dois dos comandos básicos disponíveis na maior parte dos SGDB.

- **A)** ADD e DELETE.
- **B)** ALLOW e CONSTAINT.
- **C)** ATTACH e DETACH.
- **D)** GRANT e REVOKE.
- **E)** INSERT e REMOVE.

Gabarito: sem gabarito confiável

## PL/SQL e Outras Extensões SQL (1)

### Q39 · #1989820 · FGV Gestor de Tecnologia da Informação da Fazenda Estadual (Sefaz AM) 2022 · sem resposta

Analise o código Oracle PL/SQL.

[imagem: https://cdn.tecconcursos.com.br/figuras/15cd7c99-c594-4664-873d-697706b25f67]

Assinale a opção que apresenta o trecho que deve substitui corretamente os pontos “...” na sexta linha do código.

- **A)** GET aluno
- **B)** IMPORT FROM aluno TO cur_alunos
- **C)** READ FROM aluno
- **D)** SELECT matricula, nome, curso FROM aluno
- **E)** WITH * FROM aluno

Gabarito: sem gabarito confiável

## Procedimentos armazenados (Stored Procedures) (1)

### Q40 · #3440184 · FGV Analista da Defensoria Pública (DPE RO) 2025 · sem resposta

O MS SQL Server 2022 admite o uso de diversos procedimentos armazenados. Com relação aos tipos de procedimentos armazenados e os benefícios da sua utilização, analise os itens a seguir.

**I**. Os comandos de um procedimento armazenado são executados como um único bloco de código, reduzindo significativamente o tráfego de dados da rede entre a máquina cliente e o servidor pois ocorre uma única chamada para executar o procedimento sem esse encapsulamento de código, cada linha individual de código teria de trafegar a rede.

**II**. Quando um aplicativo chama um procedimento armazenado através da rede, a chamada e outras informações para executar o procedimento ficarão visíveis na rede. Portanto, usuários mal-intencionados podem consultar nomes de tabelas e objetos de banco de dados, inserir instruções Transact-SQL próprias e pesquisar para obter dados críticos.

**III**. Por padrão, um procedimento armazenado será compilado todas as vezes que for executado, mas criam-se planos de execução que podem ser reutilizados em execuções subsequentes. Como o processador de consulta não precisa criar um plano a cada execução, o tempo de processar um procedimento é reduzido. Se houver alterações significantes nas tabelas ou dados referenciados pelo procedimento armazenado, o plano de execução poderá fazer com que o procedimento execute mais lentamente. Neste caso, recompilará o procedimento e forçará um novo plano de execução para melhorar o desempenho.

**IV**. Os tipos de procedimentos armazenados suportados pelo SGBD são: os definidos pelo usuário, os procedimentos de sistema, os temporários e as extensões definidas pelo usuário. Esse último tipo permite criar rotinas externas em uma linguagem de programação. Além disso, eles são DLLs que uma instância do MS SQL Server pode carregar e executar dinamicamente.

Está correto, o que se afirma em:

- **A)** II e IV, apenas.
- **B)** II e III, apenas.
- **C)** I e IV, apenas.
- **D)** I e III, apenas.
- **E)** III e IV, apenas.

Gabarito: sem gabarito confiável
