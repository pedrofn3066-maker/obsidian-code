---
tipo: caderno-estrategia
data: 2026-12-20
idCaderno: 911871997
caderno: "Estratégia RFB · 15. Linguagens de programação- SQL"
materia: Fluência de Dados BD
questoes: 60
banca: "FGV"
bancas: {"FGV": 60}
ano_min: 2010
ano_max: 2025
fiscal_pct: 23
fonte: "inbox/RFB/Fluencia-Dados/md/15. Linguagens de programação- SQL.md"
pontos: "[[Questoes/Cadernos/Fluência de Dados BD/Estratégia RFB - 15. Linguagens de programação- SQL]]"
---
# Caderno — Estratégia RFB · 15. Linguagens de programação- SQL

Questões FGV do PDF do curso (`inbox/RFB/Fluencia-Dados/md/15. Linguagens de programação- SQL.md`), gravadas por `PY/estrategia-caderno.py`. Não edite à mão: regerar sobrescreve. Gabarito do próprio PDF. O heading de cada questão está na tabela do fim (o /simulado e o /caderno só sorteiam as que estão nela; ⚠️ = depende de figura ou tem fórmula quebrada na extração, fora da tabela).

Questões: 60. No mapa de headings: 56.

## NULL e lógica de três valores (3)

### Q1 · #4001336427 · FGV Auditor Fiscal da Receita Federal do Brasil (RFB) 2023 · sem resposta

*Receita Federal do Brasil* · p. 19

Os principais Sistemas Gerenciadores de Bancos de Dados oferecem total suporte à linguagem SQL; um aspecto
importante da implementação do SQL é o tratamento para valores nulos, quando a lógica admite três estados.

T – true

F – false

? – unknown

Nesse contexto, considere as expressões lógicas a seguir.

I. (T OR F) AND (? OR T)

II. T AND ((? OR F) OR ?)

III. NOT (? AND (? AND ?))

Com relação às expressões acima, está correto afirmar que o valor final é unknown (?) em

- **A)** I, apenas.
- **B)** I e II, apenas.
- **C)** I e III, apenas.
- **D)** II e III, apenas. ✅
- **E)** I, II e III.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> 15. Linguagens de programação SQL
>
> (I) Errado.  T OR F → T e ? OR T → T (qualquer valor OR T resulta em T). Logo, T AND T → T; (II) Correto. ? OR F →
> ? e ? OR ? → ? (qualquer UNKNOWN OR UNKNOWN → UNKNOWN). Logo, T AND ? → ?; (III) Correto. ? AND ? →
> ? e ? AND ? → ?. Logo, NOT ? → ? (Letra D).
> 15.7 SQL - Tipos de Data e Hora
> Tipos de Data/Hora
> Os tipos de dados de data e hora são usados para armazenar informações temporais, como
> datas de nascimento, horários de eventos ou registros de criação de dados no sistema. Eles são
> essenciais sempre que precisamos lidar com o fator “tempo” dentro do banco de dados. Embora
> possam variar um pouco entre os diferentes SGBDs (Ex: MySQL, PostgreSQL, SQL Server, etc),
> a base é praticamente a mesma.
> De forma geral, os principais tipos lidam com: Datas (Ex: DATE); Horas (Ex: TIME); Data e Hora
> juntas (ex: DATETIME ou TIMESTAMP). Vamos ver cada um deles com mais calma:
> Saiba mais:
> TIPO
> DESCRIÇÃO
> EXEMPLO
> DATE
> Armazena apenas a parte da data, incluindo ano, mês e
> dia, sem qualquer informação de horário. É utilizado para
> registrar eventos, aniversários, datas de criação ou prazos,
> garantindo precisão temporal quando o componente de
> hora não é necessário.
> DT_EVENTO DATE
> TIME
> Armazena exclusivamente a hora, minutos e segundos,
> sem relação com uma data específica. É ideal para horários
> de funcionamento, agendamentos, marcação de turnos ou
> situações em que apenas o tempo do dia é relevante, sem
> depender de contexto cronológico.
> HORA_EVENTO
> TIME
> DATETIME /
> TIMESTAMP
> Armazena simultaneamente data e hora no mesmo campo,
> permitindo registrar momentos completos no tempo. É
> amplamente usado para auditoria, logs, transações,
> cadastros e qualquer evento em que seja essencial saber
> exatamente quando ocorreu.
> DT_TRANSACAO
> DATETIME
> YEAR
> Armazena apenas o ano, geralmente usando quatro
> dígitos. É apropriado para datas simplificadas, como ano
> de lançamento, ano fiscal, fabricação ou períodos que não
> exigem meses ou dias. Permite economia de espaço e
> maior clareza sem sobrecarga temporal.
> ANO_LNCMNTO
> YEAR
> 15. Linguagens de programação SQL
>
> Imagine que você quer armazenar a data em que um tweet foi publicado, mas não se importa
> com a hora exata. Ou seja, você só precisa saber o dia, mês e ano em que o tweet foi postado,
> sem a necessidade de armazenar a hora.
> Exemplo: digamos que você deseja saber em que dia o tweet foi postado. A coluna DATE
> poderia ser usada para armazenar isso.
> […]

### Q10 · #4001685497 · FGV Auditor Federal de Finanças e Controle - Tecnologia da Informação - Operação e Infraestrutura (STN) 2024 · sem resposta

*Secretaria do Tesouro Nacional* · p. 140

No contexto da lógica de três estados, normalmente utilizada em expressões lógicas que envolvem valores nulos, considere
uma tabela relacional T com colunas X, Y, Z, com apenas uma linha, cujos valores das colunas são, respectivamente, 10, 20 e
null.

Assinale o comando que retornaria o valor 1 no resultado.
15. Linguagens de programação SQL

- **A)** select 1 from T where (Z is null or Z = null) ✅
- **B)** select 1 from T where not Z is null or Y = 15
- **C)** select 1 from T where not Z is null or Z = null
- **D)** select 1 from T where Z < X or Z > X
- **E)** select 1 from T where Z = null or Y <> null

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Vamos ás Soluções das Alternativas
> A letra A está correta.
> Correto. Z IS NULL retorna TRUE porque Z é NULL. E Z = NULL retorna UNKNOWN. Quando fazemos TRUE OR
> UNKNOWN, o resultado será TRUE, logo retornará 1;
> A letra B está incorreta.
> Errado. Z IS NULL é TRUE, logo NOT Z IS NULL é FALSE. Y = 15, logo 20 = 15 é FALSE. Quando fazemos FALSE OR
> FALSE, o resultado será FALSE, logo não retornará 1;
> A letra C está incorreta.
> Errado. Z IS NULL é TRUE, logo NOT Z IS NULL é FALSE. Z = NULL retorna UNKNOWN. Quando fazemos
> UNKOWN OR UNKNOWN, o resultado será UNKNOWN, logo não retornará 1;
> A letra D está incorreta.
> Errado. Z é NULL, então qualquer comparação com Z resulta em UNKNOWN. Quando fazemos UNKNOWN OR
> UNKNOWN, o resultado será UNKNOWN, logo não retornará 1;
> A letra E está incorreta.
> Errado. Z = NULL retorna UNKNOWN. Y = 20, logo 20 <> NULL retorna UNKNOWN. Quando fazemos UNKNOWN
> OR UNKNOWN, o resultado será UNKNOWN, o resultado será UNKNOWN, logo não retornará 1
> OPERADOR IN
> Esse operador é utilizado para filtrar registros com base em múltiplos valores, ou seja, ele
> permite especificar uma lista de valores possíveis para uma coluna. Ele é uma maneira
> conveniente e eficiente de substituir múltiplas condições de comparação com OR, tornando a
> consulta mais limpa e legível. Em vez de escrever uma consulta com várias comparações, você
> pode usar IN para verificar se um valor pertence a uma lista de valores.
> O operador IN pode ser usado com valores numéricos, strings, ou até mesmo com
> subconsultas, para facilitar a verificação de pertencimento a um conjunto de valores. Além de
> 15. Linguagens de programação SQL
>
> uma lista explícita de valores, o operador IN também pode ser usado com subconsultas, o que
> permite verificar se um valor existe em uma outra tabela ou conjunto de registros. Esse
> operador permite especificar múltiplos valores dentro de uma cláusula WHERE. Ele também
> pode ser utilizado como NOT IN.
> SINTAXE DO COMANDO
> SELECT NOME_COLUNA1, NOME_COLUNA2, ...
> FROM NOME_DA_TABELA1
> WHERE NOME_COLUNA1 IN (VALOR1, VALOR2,...);
> EXEMPLO DO COMANDO
> SELECT *
> FROM ALUNO_ESTRATEGIA
> WHERE CIDADE IN (‘SALVADOR’, ’GOIANIA’);
> RESULTADO DO COMANDO
> ALUNO_ESTRATEGIA
> NOME
> CPF
> EMAIL
> DATA_NASCIMENTO
> CIDADE
> VALOR_PAGO
> ALICE
> 11111111111
> ALICE@ALICE.COM
> 01-01-2001
> BRASÍLIA
> 200.00
> BRUNO
> 22222222222
> BRUNO@BRUNO.COM
> 02-02-2002
> SÃO PAULO
> 100.00
> CAIO
> 33333333333
> CAIO@CAIO.COM
> 03-03-2003
> GOIÂNIA
> 150.00
> DIOGO
> 44444444444
> DIOGO@DIOGO.COM
> 04-04-2004
> SALVADOR
> 250.00
> ELIS
> 55555555555
> ELIS@ELIS.COM
> […]

### Q46 · #4000918115 · FGV Analista em Tecnologia da Informação - Desenvolvimento de Sistemas (BANESTES) 2021 · sem resposta

*Banco do Estado do Espírito Santo* · p. 334

Na próxima questão, considere as tabelas T1, T2 e T3, cujas estruturas e instâncias são exibidas a seguir. O valor NULL deve
ser tratado como unknown (desconhecido).
Para as tabelas T1 e T3, descritas anteriormente, a execução do comando SQL
15. Linguagens de programação SQL

causaria na instância da tabela T3 a:

- **A)** preservação de todas as linhas;
- **B)** remoção da linha 2, 110, 10;
- **C)** remoção da linha 2, 120, 10;
- **D)** remoção das linhas 2, 120, 10 / 2, 110, 10; ✅
- **E)** remoção de todas as linhas.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> Vamos ás Soluções das Alternativas
> A letra A está incorreta.
> Errado. A preservação de todas as linhas não ocorre, pois o comando delete é específico e irá remover linhas que
> atendem à condição.
> A letra B está incorreta.
> Errado. A remoção da linha 2, 110, 10 não é correta, pois a condição do delete não se aplica a essa linha, considerando
> a lógica do comando.
> A letra C está incorreta.
> Errado. A remoção da linha 2, 120, 10 não é a ação correta, pois a condição do delete não se aplica a essa linha,
> levando em conta a lógica do comando.
> A letra D está correta.
> Correto. O comando delete remove as linhas 2, 120, 10 e 2, 110, 10, pois ambas têm o mesmo valor em A e a condição
> de contagem é maior que 1, além de E ser o mínimo.
> A letra E está incorreta.
> Errado. A remoção de todas as linhas não ocorre, pois o comando delete é específico e apenas remove as linhas que
> atendem às condições estabelecidas.

## Sublinguagens SQL (DDL, DML, DQL, DCL e DTL) (5)

### Q2 · #4001946724 · FGV Analista Administrativo - Tecnologia da Informação Especialidade em Desenvolvimento de Sistemas (TCE RR) 2025 · sem resposta

*Tribunal de Contas do Estado de Roraima* · p. 24

Assinale a opção que contém apenas comandos da linguagem de criação de dados (DDL – Data Definition Language).

- **A)** INSERT, DROP, ALTER.
- **B)** ALTER, CREATE e DROP. ✅
- **C)** INSERT, UPDATE e DROP.
- **D)** CREATE, ALTER e DELETE.
- **E)** ALTER, UPDATE e DELETE.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> COMANDOS DDL
> DESCRIÇÃO
> CREATE TABLE
> Comando utilizado para criar tabelas (e outros objetos) de um banco de
> dados.
> DROP  TABLE
> Comando utilizado para deletar uma tabela (e outros objetos) de um banco
> de dados.
> TRUNCATE
> TABLE
> Comando utilizado para apagar os dados de uma tabela de um banco de
> dados.
> ALTER  TABLE
> Comando utilizado para manipular colunas ou restrições de um banco de
> dados.
> RENAME TABLE
> Comando utilizado para renomear uma tabela de um banco de dados.
> 15. Linguagens de programação SQL
>
> (a) Errado. A opção contém o comando INSERT, que é parte da DML (Data Manipulation Language), não da DDL,
> que se concentra na definição de estruturas de dados.
> (b) Correto. Os comandos ALTER, CREATE e DROP são todos da DDL, utilizados para modificar, criar e excluir
> estruturas de banco de dados, como tabelas e índices.
> (c) Errado. A opção inclui o comando INSERT e UPDATE, que pertencem à DML, focada na manipulação de dados,
> não na definição de estruturas.
> (d) Errado. A opção contém o comando DELETE, que é parte da DML, e não da DDL, que se ocupa da definição de
> dados e suas estruturas.
> (e) Errado. A opção inclui os comandos UPDATE e DELETE, ambos da DML, que lidam com a manipulação de dados,
> não com a definição de estruturas de dados.
> Gabarito: Letra B

### Q7 · #4001678677 · FGV Tecnologista Júnior I - Desenvolvimento de Software Para Operação de Satélites (INPE) 2024 · sem resposta

*Instituto Nacional de Pesquisas Espaciais* · p. 72

Os comandos SQL do tipo DML (Data Manipulation Language) são utilizados para manipular os dados no banco de dados.

Esses comandos permitem aos usuários interagirem com o banco de dados para executar operações.

Assinale a opção que apresenta apenas exemplos de comandos do tipo DML.

- **A)** SELECT, INSERT, DROP e UPDATE.
- **B)** INSERT, DROP e UPDATE.
- **C)** SELECT, INSERT, DELETE e UPDATE. ✅
- **D)** CREATE, ALTER e DELETE.
- **E)** SELECT, CREATE e TRUNCATE.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. DROP é um comando DDL (Data Definition Language), usado para remover objetos como tabelas, não
> pertence à DML; (b) Errado. DROP novamente aparece aqui, e não faz parte da DML, mas sim da DDL; (c) Correto. Os
> comandos SELECT, INSERT, DELETE e UPDATE são comandos da DML, usados para consultar, inserir, remover e
> atualizar dados em tabelas; (d) Errado. CREATE e ALTER são comandos DDL, não DML; (e) Errado. CREATE e
> TRUNCATE são DDL; apenas SELECT pertence à DML (Letra C).

### Q13 · #4001328563 · FGV Auditor de Controle Externo - Tecnologia da Informação (TCE ES) 2022 · sem resposta

*Tribunal de Contas do Estado do Espírito Santo* · p. 198

Junior é o administrador do Banco de Dados da sua empresa e percebeu que um programador tinha acesso de alteração
indevido a uma tabela.

Para cancelar a permissão previamente concedida ao programador, Junior deve usar o comando SQL:

- **A)** GRANT
- **B)** REVOKE ✅
- **C)** UPDATE
- **D)** DELETE
- **E)** TRUNCATE 15. Linguagens de programação SQL

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> Vamos ás Soluções das Alternativas
> A letra A está incorreta.
> Errado. GRANT é usado para conceder permissões, não para removê-las;
> A letra B está correta.
> Correto. O comando REVOKE pertence à DCL (Data Control Language) e é utilizado para remover permissões
> previamente concedidas a usuários ou roles;
> A letra C está incorreta.
> Errado. UPDATE é usado para alterar dados em uma tabela, não controla permissões;
> A letra D está incorreta.
> Errado. DELETE remove registros de uma tabela, mas não afeta permissões de acesso;
> A letra E está incorreta.
> Errado. TRUNCATE remove todos os dados de uma tabela, mas também não lida com controle de acesso
> 15. Linguagens de programação SQL
>
> 15.14 SQL - Databases
> Databases
> INCIDÊNCIA EM PROVA: BAIXÍSSIMA
> CREATE DATABASE
> Esse comando é utilizado para criar um novo banco de dados no SGBD. Esse comando define a
> estrutura básica de um banco de dados, em que as tabelas, índices, visualizações e outros
> objetos relacionados podem ser armazenados e manipulados. Vejamos sintaxe e exemplo:
> SINTAXE DO COMANDO
> CREATE DATABASE NOME_BANCO;
> O NOME_BANCO é o nome que você deseja atribuir ao novo banco de dados. O nome deve
> ser único dentro do sistema de gerenciamento de banco de dados, ou seja, dois bancos de
> dados não podem ter o mesmo nome no mesmo servidor. Quando você executa esse comando,
> o SGBD cria um novo banco de dados vazio, pronto para receber tabelas e outros objetos. Após
> a criação do banco de dados, você pode começar a definir suas tabelas, índices, visões e outras
> entidades no banco.
> Conceitos avançados
> 15. Linguagens de programação SQL
>
> EXEMPLO DO COMANDO
> CREATE DATABASE BANCO_ESTRATEGIA;
> DROP DATABASE
> Esse comando é utilizado para excluir um banco de dados existente. Quando você executa esse
> comando, o banco de dados especificado é removido permanentemente do sistema, juntamente
> com todos os dados, tabelas, índices, vistas e quaisquer outros objetos associados a ele. Tanto
> para criar quanto para excluir bancos de dados, o usuário precisa ter permissões administrativas
> específicas. Vejamos sintaxe e exemplo:
> SINTAXE DO COMANDO
> DROP DATABASE NOME_BANCO;
> EXEMPLO DO COMANDO
> DROP DATABASE BANCO_ESTRATEGIA;
> Apesar de estarmos estudando em tópicos separados e ao final da aula, ambos os comandos de
> bancos de dados fazem parte da DDL e precedem todos os outros, visto que é necessário criar
> um banco de dados para poder manipulá-lo.
> 15. Linguagens de programação SQL
>
> 15.15 SQL - Views
> Views
> INCIDÊNCIA EM PROVA: BAIXA
> […]

### Q22 · #4002272926 · FGV Analista de Gestão - Administração (TCE PE) 2025 · sem resposta

*Tribunal de Contas do Estado de Pernambuco* · p. 298

Texto de apoio 
Um estagiário do Tribunal de Contas está estudando a linguagem SQL padrão e aprendeu que seus comandos são agrupados
de acordo com suas funcionalidades.
Enunciado
Com base nesse aprendizado, assinale a opção que apresenta apenas comandos pertencentes à categoria de definição de
dados (DDL).

- **A)** GRANT e REVOKE.
- **B)** RESTOR e BACKUP.
- **C)** ALTER, GRANT e SELECT.
- **D)** DELETE, INSERT, SELECT e UPDATE.
- **E)** ALTER, CREATE, DROP e TRUNCATE. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (a) Errado. GRANT e REVOKE são comandos de controle de acesso (DCL), não de definição de dados (DDL);
>  (b) Errado. RESTORE e BACKUP são comandos relacionados à recuperação e cópia de dados, não se enquadrando na
> definição de dados (DDL);
> (c) Errado. ALTER é um comando DDL, mas GRANT e SELECT pertencem a DCL e DML, respectivamente;
> (d) Errado. DELETE, INSERT e UPDATE são comandos de manipulação de dados (DML), enquanto SELECT é um
> comando de consulta;
> (e) Correto. ALTER, CREATE, DROP e TRUNCATE são todos comandos de definição de dados (DDL), utilizados para
> definir e modificar estruturas de banco de dados.
> Gabarito: Letra E

### Q33 · #4001584927 · FGV Analista de Informática (CM Fortaleza/CE) 2024 · sem resposta

*Câmara Municipal de Fortaleza (CE)* · p. 320

No contexto das linguagens de manipulação de dados, relacione as linguagens com seus respectivos comandos:

1. DDL
2. DML
3. DQL
4. DTL
5. DCL

(  ) GRANT
(  ) TRANSACTION
(  ) SELECT
(  ) INSERT
(  ) DROP

Assinale a opção que indica a relação correta na ordem apresentada.

- **A)** 1 – 2 – 3 – 4 – 5.
- **B)** 2 – 1 – 5 – 3 – 4.
- **C)** 3 – 4 – 1 – 5 – 2.
- **D)** 4 – 3 – 2 – 1 – 5.
- **E)** 5 – 4 – 3 – 2 – 1. 15. Linguagens de programação SQL ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (a) Errado. A relação entre DDL e DROP está correta, mas DML não inclui TRANSACTION, que é um conceito mais
> amplo, não um comando específico.
> (b) Errado. DML refere-se a comandos como INSERT, enquanto DDL é para DROP. A ordem não corresponde aos
> comandos corretos para cada linguagem.
> (c) Errado. DQL refere-se a SELECT, e DTL não é uma linguagem padrão reconhecida. A ordem não está correta para
> os comandos apresentados.
> (d) Errado. A ordem apresentada não corresponde às definições das linguagens. DTL não é um termo comum, e
> TRANSACTION não é um comando específico de DML.
> (e) Correto. A relação correta é: 5 (GRANT) - DCL, 4 (TRANSACTION) - DTL, 3 (SELECT) - DQL, 2 (INSERT) - DML,
> 1 (DROP) - DDL. Essa sequência reflete a categorização correta dos comandos.
> Gabarito: Letra E

## CREATE TABLE, tipos e restrições (13)

### Q3 · #4001851015 · FGV Analista de Tecnologia da Informação - Análise de Negócios - Análise de Negócio de TI (DATAPREV) 2024 · sem resposta

*Empresa de Tecnologia e Informações da Previdência Social* · p. 43

A instrução DDL que é utilizada para modificar a estrutura de uma tabela existente, como adicionar uma nova coluna, é

- **A)** CREATE TABLE
- **B)** ALTER TABLE ✅
- **C)** DROP TABLE
- **D)** INSERT INTO
- **E)** TRUNCATE TABLE

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> A questão trabalha com instruções da linguagem SQL. O enunciado parte de uma tabela que já existe no banco e que
> precisa receber uma coluna nova. Po isso, o comando pede a instrução DDL usada nessa situação. Cada alternativa
> traz um comando diferente.
> A letra A está incorreta.
> INCORRETO.
>
> O comando CREATE TABLE cria estrutura nova e não mexe em uma estrutura existente. Rodar esse comando sobre
> uma tabela que já existe gera erro, a menos que se use uma cláusula de verificação prévia. De todo modo, a coluna
> nova continuaria de fora.
> A letra B está correta.
> CORRETO.
>
> O ALTER TABLE altera a definição de uma tabela já criada. Ele adiciona e remove colunas, muda tipos de dado e cria
> ou derruba restrições. Além disso, acrescentar uma coluna não apaga o que já está gravado.
>
> Mudança de estrutura em tabela existente é sempre DDL, e o dado já gravado continua lá.
> A letra C está incorreta.
> 15. Linguagens de programação SQL
>
> INCORRETO.
>
> O comando DROP TABLE apaga a tabela inteira. Com ele, a definição e dados vão junto, e o objeto deixa de existir
> no banco. Logo, nada disso serve para acrescentar uma coluna.
> A letra D está incorreta.
> INCORRETO.
>
> O INSERT INTO não é DDL, mas sim DML. Ele grava uma linha em uma estrutura que já existe. Ou seja, inserir dado
> é operação sobre conteúdo, e a questão pede operação sobre definição.
> A letra E está incorreta.
> INCORRETO.
>
> O comando TRUNCATE TABLE esvazia a tabela de uma vez. A estrutura continua de pé. Nesse caso, o que sai é o
> conteúdo, nenhuma coluna é criada, alterada ou removida.

### Q4 · #4001427985 · FGV Técnico Judiciário - Programação de Sistemas (TJ SE) 2023 · sem resposta

*Tribunal de Justiça do Estado de Sergipe* · p. 58

SQL constraints ou restrições são usadas para especificar regras para os dados de uma tabela em um banco de dados. Se
houver alguma violação entre a restrição e a ação sobre o dado, a ação é abortada.

A restrição SQL usada para garantir que cada registro em uma tabela seja identificado unicamente não permitindo valores
nulos é a:

- **A)** CHECK;
- **B)** UNIQUE;
- **C)** NOT NULL;
- **D)** FOREIGN KEY;
- **E)** PRIMARY KEY. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> a) Errado. CHECK valida condições lógicas para os dados, mas não garante unicidade nem proíbe valores nulos; (b)
> Errado. UNIQUE garante unicidade, mas permite valores nulos, o que não atende totalmente à exigência da questão;
> (c) Errado. NOT NULL proíbe valores nulos, mas não garante unicidade dos registros; (d) Errado. FOREIGN KEY é
> usada para criar vínculos entre tabelas, não garante unicidade nem proíbe nulos na tabela de origem; (e) Correto.
> PRIMARY KEY identifica unicamente cada registro da tabela e não permite valores nulos, atendendo perfeitamente ao
> enunciado (Letra E).
> SINTAXE DO COMANDO (SQL SERVER / ORACLE / MS-ACCESS)
> CREATE TABLE NOME_DA_TABELA (
> NOME_COLUNA1  TIPO_DE_DADO  PRIMARY KEY ,
> NOME_COLUNA2  TIPO_DE_DADO  RESTRIÇÕES ,
> NOME_COLUNA3  TIPO_DE_DADO  FOREIGN KEY REFERENCES TABELA_REFERENCIADA
> (CHAVE)
> );
> SINTAXE DO COMANDO (MYSQL)
> CREATE TABLE NOME_DA_TABELA (
> NOME_COLUNA1  TIPO_DE_DADO  RESTRIÇÕES ,
> NOME_COLUNA2  TIPO_DE_DADO  RESTRIÇÕES ,
> NOME_COLUNA3  TIPO_DE_DADO  RESTRIÇÕES ,
> PRIMARY KEY (NOME_COLUNA1) ,
> FOREIGN KEY (NOME_COLUNA2) REFERENCES TABELA_REFERENCIADA (CHAVE)
> );
> SINTAXE DO COMANDO (MYSQL / SQL SERVER / ORACLE / MS-ACCESS)
> -- PARA NOMEAR UMA RESTRIÇÃO OU DEFINI-LA PARA MÚLTIPLAS COLUNAS
> CREATE TABLE NOME_DA_TABELA (
> 15. Linguagens de programação SQL
>
> NOME_COLUNA1  TIPO_DE_DADO  RESTRIÇÕES ,
> NOME_COLUNA2  TIPO_DE_DADO  RESTRIÇÕES ,
> NOME_COLUNA3  TIPO_DE_DADO  RESTRIÇÕES ,
> CONSTRAINT NOME_DA_RESTRICAO FOREIGN KEY (NOME_COLUNA1)
> REFERENCES TABELA_REFERENCIADA (CHAVE)
> );
> Como vimos nas sintaxes anteriores, a restrição FOREIGN KEY é atribuída a uma coluna da
> tabela filha, e ela se refere a uma coluna da tabela pai — normalmente, uma chave primária.
> Essa ligação faz com que qualquer alteração relevante em uma tabela possa afetar diretamente
> a outra, mantendo a consistência entre os dados. E um ponto importante: também é possível
> adicionar uma chave estrangeira a uma tabela que já existe. Em outras palavras, você não
> precisa definir tudo na criação da tabela — pode incluir a restrição depois, conforme o sistema
> evolui. A seguir, vamos ver a sintaxe usada para isso na prática.
> SINTAXE DO COMANDO (MYSQL / SQL SERVER / ORACLE / MS-ACCESS)
> ALTER TABLE NOME_DA_TABELA
> ADD FOREIGN KEY (NOME_COLUNA1) REFERENCES TABELA_REFERENCIADA (CHAVE);
> SINTAXE DO COMANDO (MYSQL / SQL SERVER / ORACLE / MS-ACCESS)
> -- PARA NOMEAR UMA RESTRIÇÃO OU DEFINI-LA PARA MÚLTIPLAS COLUNAS
> ALTER TABLE NOME_DA_TABELA
> ADD CONSTRAINT NOME_DA_RESTRICAO
> […]

### Q5 · #4001788715 · FGV Analista Judiciário - Área Apoio Especializado - Especialidade Suporte em Tecnologia da Informação (Poder 2024 · sem resposta

*Tribunal Regional Federal (1ª Região)* · p. 61

Pedro está implementando um banco de dados a partir de um projeto lógico que recebeu dos desenvolvedores de Sistemas
de Informação do Tribunal. No projeto, há relacionamentos entre diversas tabelas.

15. Linguagens de programação SQL

No SQL, para implementar os relacionamentos de modo a prevenir que alguma transação de banco de dados destrua os
relacionamentos entre as tabelas, Pedro deve utilizar a cláusula:

- **A)** CHECK
- **B)** UNION
- **C)** DEFAULT
- **D)** ORDER BY
- **E)** FOREIGN KEY ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. A cláusula CHECK é usada para validar condições lógicas em valores de colunas, mas não implementa
> relacionamentos entre tabelas; (b) Errado. UNION é usada para combinar resultados de duas ou mais consultas
> SELECT, sem relação com integridade entre tabelas; (c) Errado. DEFAULT define valores padrão para colunas, mas não
> tem função na manutenção de relacionamentos; (d) Errado. ORDER BY apenas ordena os resultados de consultas e
> não tem efeito sobre estrutura ou integridade relacional; (e) Correto. A cláusula FOREIGN KEY é usada para criar
> relacionamentos entre tabelas, garantindo integridade referencial, ou seja, que valores em uma tabela correspondam a
> valores existentes em outra, prevenindo que alterações indevidas quebrem o vínculo entre os dados (Letra E).
> CHECK
> INCIDÊNCIA EM PROVA: BAIXÍSSIMA
> Essa restrição é utilizada para garantir que os valores inseridos ou atualizados em uma coluna
> obedeçam a uma condição específica. Ela funciona como uma validação automática, impedindo
> que dados fora do padrão sejam armazenados. Em resumo, você define uma regra lógica (uma
> expressão booleana), e o banco só aceita os valores que satisfazem essa regra. É uma forma
> eficiente de manter a qualidade e a coerência dos dados dentro da tabela, sem depender
> apenas da aplicação para fazer essas verificações.
> 15. Linguagens de programação SQL
>
> EXEMPLO DO COMANDO (SQL SERVER / ORACLE / MS-ACCESS)
> CREATE TABLE ALUNO (
> NOME VARCHAR(20) NOT NULL ,
> CPF INT PRIMARY KEY ,
> SEXO CHAR(1) NOT NULL ,
> CIDADE VARCHAR(50) ,
> MATRICULA INT UNIQUE ,
> IDADE INT CHECK (IDADE >= 18)
> );
> EXEMPLO DO COMANDO (MYSQL)
> CREATE TABLE ALUNO (
> NOME VARCHAR(20) NOT NULL ,
> CPF INT PRIMARY KEY ,
> SEXO CHAR(1) NOT NULL ,
> CIDADE VARCHAR(50) ,
> MATRICULA INT UNIQUE ,
> CARACTERÍSTICAS
> DESCRIÇÃO
> VALIDAÇÃO DE
> DADOS
> Essa restrição garante que os dados inseridos em uma coluna atendam a
> uma condição específica. Por exemplo, você pode usá-la para garantir
> que os valores em uma coluna de idade sejam maiores ou iguais a 18, ou
> que o valor de salário não seja negativo.
> EXPRESSÕES
> BOOLEANAS
> Essa restrição aceita qualquer expressão booleana que possa ser avaliada
> como verdadeira ou falsa. Essa expressão pode envolver operadores
> lógicos, comparações e até funções. Por exemplo: você pode verificar se
> um campo de idade está dentro de um intervalo de valores válidos ou se
> um campo de status é igual a um valor específico.
> APLICAÇÃO
> Pode ser aplicada em colunas individuais ou em tabelas inteiras. Em
> […]

### Q6 · #4001725062 · FGV Auditor de Controle Externo - Área Administrativa - Especialidade Ciência de Dados (TCE PA) 2024 · sem resposta

*Tribunal de Contas do Estado do Pará* · p. 65

Ao projetar uma tabela para acompanhamento de processos, deseja-se evitar inconsistência temporal entre as etapas,
permitindo que o sistema verifique se o valor a ser inserido em um campo preserve a cronologia das etapas.

Nesse contexto, a cláusula que implementa essa restrição é a

- **A)** CHECK 15. Linguagens de programação SQL ✅
- **B)** FOREIGN KEY
- **C)** NOT NULL
- **D)** PRIMARY KEY
- **E)** UNIQUE

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (a) Correto. A cláusula CHECK permite definir restrições lógicas sobre os valores inseridos nas colunas. Nesse caso,
> ela pode ser usada para garantir, por exemplo, que a data de término de uma etapa seja posterior à data de início,
> preservando a consistência temporal; (b) Errado. FOREIGN KEY assegura integridade referencial entre tabelas, mas não
> lida com validações lógicas de valores temporais; (c) Errado. NOT NULL apenas garante que um campo não receba
> valores nulos, sem validar relações lógicas entre valores; (d) Errado. PRIMARY KEY identifica unicamente cada registro,
> sem relação com consistência temporal; (e) Errado. UNIQUE garante que os valores de uma coluna (ou combinação de
> colunas) sejam únicos, sem impor restrições sobre ordem temporal (Letra A).

### Q36 · #4001367663 · FGV Analista Judiciário – Tecnologia da Informação - Análise de Sistemas (TJ RN) 2023 · sem resposta

*Tribunal de Justiça do Estado do Rio Grande do Norte* · p. 323

Supondo que no Brasil
- todo brasileiro tem um, e somente um, CPF;

- alguns brasileiros têm um, mas somente um, passaporte válido;

- alguns brasileiros têm uma, mas somente uma, carteira de motorista (CNH) válida.

A definição correta desses atributos numa tabela relacional normalizada seria:

- **A)** CPF varchar(11) not null CNH varchar(9) UNIQUE Passaporte varchar(9) UNIQUE
- **B)** CPF varchar(11) not null UNIQUE CNH varchar(9) UNIQUE Passaporte varchar(9) UNIQUE ✅
- **C)** CPF varchar(11) UNIQUE CNH varchar(9) not null 15. Linguagens de programação SQL Passaporte varchar(9) not null
- **D)** CPF varchar(11) not null CNH varchar(9) null Passaporte varchar(9) null
- **E)** CPF varchar(11) null CNH varchar(9) UNIQUE Passaporte varchar(9) UNIQUE

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> Vamos ás Soluções das Alternativas
> A letra A está incorreta.
> Errado. A definição do CPF como "not null" está correta, mas a CNH e o Passaporte não podem ser apenas "UNIQUE",
> pois não é garantido que todos tenham esses documentos.
> A letra B está correta.
> Correto. O CPF deve ser "not null" para garantir que todos os brasileiros tenham um. A CNH e o Passaporte, sendo
> únicos, refletem que alguns brasileiros podem tê-los, mas não todos.
> A letra C está incorreta.
> Errado. Embora o CPF deva ser "not null", a CNH e o Passaporte não podem ser "not null", pois nem todos os
> brasileiros possuem esses documentos.
> A letra D está incorreta.
> Errado. O CPF deve ser "not null", mas a CNH e o Passaporte não podem ser "null", pois isso não reflete a
> possibilidade de alguns brasileiros possuírem esses documentos.
> A letra E está incorreta.
> Errado. O CPF não pode ser "null", pois todos os brasileiros devem ter um. A CNH e o Passaporte podem ser únicos,
> mas não devem ser "null".
> 15. Linguagens de programação SQL

### Q37 · #4001424590 · FGV Analista Judiciário - Área Administrativa - Especialidade: Análise de Sistemas - Web Designer (TJ SE) 2023 · sem resposta

*Tribunal de Justiça do Estado de Sergipe* · p. 325

Julia é uma WebDesigner e recebeu um modelo de dados com a seguinte especificação de um campo a ser armazenado no
banco de dados DB_ProcessJud do sistema SIS_ProcessJud.

NUM_PROCESSO, INTEGER, NOT NULL, PRIMARY KEY

A partir do modelo de dados recebido, Julia pode concluir que NUM_PROCESSO é um campo:

- **A)** inteiro de acesso reservado;
- **B)** do tipo caractere com tamanho fixo;
- **C)** utilizado como chave de acesso ao sistema SIS_ProcessJud;
- **D)** que permite o armazenamento de valores nulos em determinadas circunstâncias;
- **E)** identificador único de um registro em uma tabela do banco de dados DB_ProcessJud. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> Vamos ás Soluções das Alternativas
> A letra A está incorreta.
> Errado. O campo NUM_PROCESSO é do tipo INTEGER, não um inteiro de acesso reservado, que não é uma
> terminologia comum em bancos de dados.
> A letra B está incorreta.
> Errado. O tipo INTEGER não é um caractere com tamanho fixo; este último se refere a tipos como CHAR ou
> VARCHAR, que armazenam texto.
> A letra C está incorreta.
> Errado. Embora NUM_PROCESSO possa ser utilizado em operações de acesso, a descrição não indica que ele é uma
> chave de acesso ao sistema, mas sim uma chave primária.
> A letra D está incorreta.
> Errado. O campo é definido como NOT NULL, o que significa que não permite o armazenamento de valores nulos em
> nenhuma circunstância.
> A letra E está correta.
> 15. Linguagens de programação SQL
>
> Correto. NUM_PROCESSO é a chave primária da tabela, o que garante que cada registro tenha um identificador
> único, essencial para a integridade dos dados no banco de dados DB_ProcessJud.

### Q38 · #4001335516 · FGV Analista Tributário da Receita Federal do Brasil (RFB) 2023 · sem resposta

*Receita Federal do Brasil* · p. 326

Num banco de dados relacional, considere uma tabela R, com duas  colunas A e B, ambas do tipo string de caracteres, cuja
instância é exibida a seguir.
Nesse cenário analise os comandos a seguir.
Assinale a lista que contém o número de registros deletados em cada um dos comandos I, II e III, respectivamente,
quando executados separadamente e usando a mesma instância inicial descrita.

- **A)** 2, 2 e 0.
- **B)** 2, 4 e 0.
- **C)** 4, 4 e 4.
- **D)** 6, 5 e 6. ✅
- **E)** 6, 6 e 6.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> Vamos ás Soluções das Alternativas
> A letra A está incorreta.
> Errado. No comando I todos os registros são deletados, no comando II cinco registros e no comando III todos os
> registros; os valores 2, 2 e 0 não correspondem ao comportamento real;
> 15. Linguagens de programação SQL
>
> A letra B está incorreta.
> Errado. O comando II remove cinco registros, não quatro; e os comandos I e III removem seis, não dois ou zero;
> A letra C está incorreta.
> Errado. Os três comandos não removem quatro registros cada; comandos I e III removem seis registros e o II remove
> cinco;
> A letra D está correta.
> Correto. No comando I todos os seis registros são deletados, no comando II são deletados cinco registros por
> comparação lexicográfica e no comando III todos os seis registros são apagados por coincidência da concatenação;
> A letra E está incorreta.
> Errado. Embora comandos I e III removam seis registros, o comando II remove cinco, não seis.

### Q42 · #4001224836 · FGV Analista Técnico - Especialidade: Tecnologia da Informação (TCE TO) 2022 · sem resposta

*Tribunal de Contas do Estado do Tocantins* · p. 330

Considere um banco relacional com duas tabelas declaradas como abaixo.
CREATE TABLE T1(A1 int not null UNIQUE,
 B1 int not null)
CREATE TABLE T2(A2 int not null UNIQUE,
 B2 int,
 FOREIGN KEY (B2) references T1(A1))
Para n >= 1, está correto concluir que:

- **A)** cada linha de T1 está relacionada a exatamente 1 linha de T2;
- **B)** cada linha de T1 está relacionada a 0 ou 1 linha de T2;
- **C)** cada linha de T2 está relacionada a exatamente 1 linha de T1;
- **D)** cada linha de T2 está relacionada a 0 ou 1 linha de T1; ✅
- **E)** cada linha de T2 está relacionada a n linhas de T1.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (a) Errado. A relação entre T1 e T2 não garante que cada linha de T1 tenha uma correspondência em T2, pois a chave
> estrangeira B2 em T2 pode não referenciar nenhuma linha de T1.
> (b) Correto. Cada linha de T1 pode ser referenciada por 0 ou 1 linha de T2, já que a chave estrangeira B2 em T2
> permite que não haja correspondência.
> 15. Linguagens de programação SQL
>
> (c) Errado. A relação de chave estrangeira implica que uma linha de T2 pode referenciar uma linha de T1, mas não que
> cada linha de T2 tenha que referenciar uma linha de T1.
> (d) Correto. Cada linha de T2 pode estar relacionada a 0 ou 1 linha de T1, pois a chave estrangeira B2 permite que não
> haja correspondência, tornando essa a alternativa correta.
> (e) Errado. A relação de chave estrangeira não permite que uma linha de T2 esteja relacionada a múltiplas linhas de T1;
> cada B2 em T2 pode referenciar no máximo uma linha de T1.
> Gabarito: Letra D

### Q43 · #4001238690 · FGV Professor de Educação Básica e Profissional - Informática (SEAD AP) 2022 · sem resposta

*Secretaria de Estado de Administração do Amapá* · p. 331

Considere a tabela TABX, implementada num banco de dados relacional com a instância exibida a seguir.
TABX
Excetuada a linha de títulos, assinale o número de linhas  produzidas pela execução do comando SQL a seguir.  SELECT
DISTINCT A, C FROM TABX

- **A)** 4
- **B)** 3 ✅
- **C)** 2
- **D)** 1
- **E)** 0

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> Vamos ás Soluções das Alternativas
> A letra A está incorreta.
> Errado. O SELECT DISTINCT elimina duplicidades; embora existam quatro linhas na tabela, uma combinação se repete
> e não será contada;
> 15. Linguagens de programação SQL
>
> A letra B está correta.
> Correto. As combinações distintas de A e C são: (João,1), (Maria,3) e (Pedro,3). Isso resulta em três linhas após a
> remoção de duplicidades;
> A letra C está incorreta.
> Errado. Há mais de duas combinações distintas entre as colunas A e C;
> A letra D está incorreta.
> Errado. Apenas uma combinação seria retornada se todas as linhas fossem iguais, o que não ocorre;
> A letra E está incorreta.
> Errado. O comando DISTINCT sempre retorna pelo menos uma linha quando há dados na tabela.

### Q44 · #4001222061 · FGV Técnico Legislativo de Informática (CM Taubaté/SP) 2022 · sem resposta

*Câmara Municipal de Taubaté (SP)* · p. 332

No contexto dos bancos de dados relacionais, analise a declaração de uma chave estrangeira na criação de uma tabela T2,
exibida a seguir.

CONSTRAINT FK_TESTE FOREIGN KEY (A)
REFERENCES T1(A)

Considere ainda as seguintes afirmativas a respeito desse comando e suas consequências:

I. A coluna A na tabela T1 deve ser definida como chave primária ou equivalente.

II. A coluna A da tabela T2 não pode conter valores nulos.

III. A coluna A da tabela T2 não pode ser declarada como chave primária ou equivalente.

Está correto somente o que se afirma em

- **A)** I. ✅
- **B)** II.
- **C)** III.
- **D)** I e II.
- **E)** II e III. 15. Linguagens de programação SQL

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (I) Correto. A coluna A na tabela T1 deve ser uma chave primária ou ter uma restrição única, pois a chave estrangeira
> em T2 referencia essa coluna, garantindo a integridade referencial.
> (II) Errado. A coluna A da tabela T2 pode conter valores nulos, a menos que seja explicitamente definido como NOT
> NULL, pois a chave estrangeira não exige que todos os valores sejam obrigatoriamente preenchidos.
> (III) Errado. A coluna A da tabela T2 pode ser declarada como chave primária ou equivalente, mesmo sendo uma chave
> estrangeira, desde que respeite as regras de integridade referencial.
> Gabarito: Letra A

### Q45 · #4000918117 · FGV Analista em Tecnologia da Informação - Desenvolvimento de Sistemas (BANESTES) 2021 · sem resposta

*Banco do Estado do Espírito Santo* · p. 333

Na próxima questão, considere as tabelas T1, T2 e T3, cujas estruturas e instâncias são exibidas a seguir. O valor NULL deve
ser tratado como unknown (desconhecido).
Para a tabela T3, descrita anteriormente, considere os comandos SQL a seguir.
I. select * from T3 where E <> NULL
II. select * from T3 where not (E is NULL)
III. select * from T3 where not (E = NULL)
Sobre esses comandos, executados com a instância da tabela T3 descrita anteriormente, é correto concluir que:

- **A)** somente I e II produzem resultados equivalentes;
- **B)** somente I e III produzem resultados equivalentes; ✅
- **C)** somente II e III produzem resultados equivalentes;
- **D)** todos produzem resultados diferentes entre si; 15. Linguagens de programação SQL
- **E)** todos produzem resultados equivalentes.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (I) O uso de "E <> NULL" não é válido em SQL, pois NULL não pode ser comparado com operadores de comparação.
> Logo, não produzirá resultados.
>  (II) O comando "not (E is NULL)" é a forma correta de verificar se E não é NULL, retornando os registros desejados.
> (III) Assim como no item I, "not (E = NULL)" não é uma comparação válida em SQL, pois NULL não pode ser
> comparado com igualdade.
> Gabarito: Letra B

### Q47 · #4000918113 · FGV Analista em Tecnologia da Informação - Desenvolvimento de Sistemas (BANESTES) 2021 · sem resposta

*Banco do Estado do Espírito Santo* · p. 335

Na próxima questão, considere as tabelas T1, T2 e T3, cujas estruturas e instâncias são exibidas a seguir. O valor NULL deve
ser tratado como unknown (desconhecido).
15. Linguagens de programação SQL

Suponha que as tabelas T1 e T2, descritas anteriormente, tenham sido declaradas com as colunas A e C, respectivamente,
definidas como chaves primárias.
Para tanto, a definição de chaves estrangeiras na tabela T3 deveria ter como base o script:

- **A)** foreign key (A) references T1(A), foreign key (C) references T2(C) ✅
- **B)** foreign key (A, C) references T1(A), T2(C)
- **C)** foreign key T1(A) for A, foreign key T2(C) for C
- **D)** foreign key T1(A) for A, T2(C) for C
- **E)** foreign key T1(A) references (A), foreign key T2(C) references (C)

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Vamos ás Soluções das Alternativas
> A letra A está correta.
> Correto. A definição correta de chaves estrangeiras deve referenciar as colunas específicas das tabelas T1 e T2,
> utilizando a sintaxe adequada para cada chave, como mostrado na alternativa.
> A letra B está incorreta.
> Errado. A sintaxe está incorreta, pois não se pode referenciar duas tabelas diferentes em uma única chave estrangeira.
> Cada chave deve referenciar uma tabela específica.
> 15. Linguagens de programação SQL
>
> A letra C está incorreta.
> Errado. A expressão utilizada não segue a sintaxe correta para definição de chaves estrangeiras em SQL, que deve
> incluir a palavra "references" e a tabela correspondente.
> A letra D está incorreta.
> Errado. Embora mencione as tabelas, a sintaxe não está correta, pois não utiliza a palavra "references" e não está no
> formato adequado para definição de chaves estrangeiras.
> A letra E está incorreta.
> Errado. A expressão "references" está mal posicionada e a sintaxe não está correta, pois não se utiliza a palavra "for"
> na definição de chaves estrangeiras.

### Q48 · #4002131461 · FGV Em consultas SQL que envolvem funções agregadas, é essencial compreender a sintaxe e a lógica no uso das cláusulas 2025 · sem resposta

*Auditor Fiscal (SEFAZ PR)* · p. 337

relevantes.
Considere uma tabela chamada funcionarios, que possui os seguintes campos: id (inteiro), nome (texto), salario (numérico), e
departamento (texto).
Deseja-se escrever uma consulta que liste os departamentos cujo salário médio dos funcionários seja superior a 3000.
Assinale a alternativa que apresenta a consulta SQL com sintaxe correta para esse caso.

- **A)** SELECT departamento, AVG(salario) FROM funcionarios WHERE AVG(salario) > 3000 GROUP BY departamento;
- **B)** SELECT departamento, AVG(salario) FROM funcionarios GROUP BY departamento WHERE AVG(salario) > 3000;
- **C)** SELECT departamento, AVG(salario) FROM funcionarios GROUP BY AVG(salario) HAVING AVG(salario) > 3000;
- **D)** SELECT departamento, AVG(salario) FROM funcionarios GROUP BY departamento HAVING AVG(salario) > 3000; ✅
- **E)** SELECT departamento, AVG(salario) FROM funcionarios HAVING AVG(salario) > 3000;

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> 15. Linguagens de programação SQL
>
> Comentários:
> (a) Errado. A cláusula WHERE não pode ser utilizada para filtrar resultados de funções agregadas. O correto seria usar
> HAVING após o GROUP BY para filtrar a média salarial.
> (b) Errado. A cláusula WHERE deve ser usada antes do GROUP BY, e não pode filtrar resultados de funções agregadas
> como AVG. O correto é usar HAVING.
> (c) Errado. O GROUP BY deve ser aplicado a colunas da tabela, não a funções agregadas. A cláusula HAVING deve ser
> utilizada para filtrar os resultados agregados.
> (d) Correto. A consulta está correta, pois utiliza GROUP BY para agrupar os dados por departamento e HAVING para
> filtrar os grupos com média salarial superior a 3000.
> (e) Errado. A cláusula HAVING deve ser usada após o GROUP BY, não pode ser aplicada diretamente na tabela sem
> agrupamento. Portanto, a consulta não está correta.
> Gabarito: Letra D

## Consultas (SELECT) (8)

### Q8 · #4002678671 · FGV Assessor Técnico - Informática - Administração de Banco de Dados (DETRAN RN) 2010 · sem resposta

*Departamento Estadual de Trânsito do Rio Grande do Norte* · p. 91

Assinale a alternativa que corresponde à funcionalidade da seguinte sintaxe:
SELECT * FROM tabela ;

- **A)** Selecionar apenas a primeira coluna da tabela.
- **B)** Inserir o símbolo asterisco na tabela.
- **C)** Selecionar todas as colunas da tabela. ✅
- **D)** Inserir a coluna asterisco na tabela.
- **E)** Apagar todas as colunas da tabela.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> Vamos ás Soluções das Alternativas
> A letra A está incorreta.
> Errado. O comando SELECT FROM tabela; não seleciona apenas a primeira coluna, mas todas as colunas;
> A letra B está incorreta.
> 15. Linguagens de programação SQL
>
> Errado. O asterisco () não é inserido na tabela — ele é um símbolo usado na consulta para indicar todas as colunas;
> A letra C está correta.
> Correto. A sintaxe SELECT * FROM tabela; retorna todos os registros e todas as colunas da tabela especificada;
> A letra D está incorreta.
> Errado. A consulta não insere nenhuma coluna, apenas realiza leitura de dados;
> A letra E está incorreta.
> Errado. SELECT é usado para consulta de dados, não para apagar colunas — para isso seria necessário ALTER TABLE
> com DROP COLUMN.
> E se eu quiser selecionar colunas específicas da tabela? Não há problema: nós podemos
> especificar, por exemplo, as colunas NOME e DATA_NASCIMENTO:
> EXEMPLO DO COMANDO
> SELECT NOME, DATA_NASCIMENTO FROM ALUNO_ESTRATEGIA;
> RESULTADO DO COMANDO
> 15. Linguagens de programação SQL
>
> RESULTADO
> NOME
> DATA_NASCIMENTO
> ALICE
> 01-01-2001
> BRUNO
> 02-02-2002
> CAIO
> 03-03-2003
> DIOGO
> 04-04-2004
> ELIS
> 05-05-2005
> FABIO
> 06-06-2006
> GABI
> 07-07-2007
> HUGO
> 08-08-2008
> ALUNO_ESTRATEGIA
> NOME
> CPF
> EMAIL
> DATA_NASCIMENTO
> CIDADE
> VALOR_PAGO
> ALICE
> 11111111111
> ALICE@ALICE.COM
> 01-01-2001
> BRASÍLIA
> 200.00
> BRUNO
> 22222222222
> BRUNO@BRUNO.COM
> 02-02-2002
> SÃO PAULO
> 100.00
> CAIO
> 33333333333
> CAIO@CAIO.COM
> 03-03-2003
> GOIÂNIA
> 150.00
> DIOGO
> 44444444444
> DIOGO@DIOGO.COM
> 04-04-2004
> SALVADOR
> 250.00
> ELIS
> 55555555555
> ELIS@ELIS.COM
> 05-05-2005
> BRASÍLIA
> 50.00
> FABIO
> 66666666666
> FABIO@FABIO.COM
> 06-06-2006
> SALVADOR
> 125.00
> GABI
> 77777777777
> GABI@GABI.COM
> 07-07-2007
> BRASÍLIA
> 225.00
> HUGO
> 88888888888
> HUGO@HUGO.COM
> 08-08-2008
> BRASÍLIA
> 50.00
> 15. Linguagens de programação SQL
>
> Consideremos a nossa tabela de referência cima. Eu poderia selecionar a coluna cidade da
> tabela por meio do seguinte comando apresentado a seguir:
> EXEMPLO DO COMANDO
> SELECT CIDADE FROM ALUNO_ESTRATEGIA;
> Note que o resultado retornou cheio de duplicatas! E se essa tabela tivesse 1.000 registros?
> Ficaria inviável! Eu quero saber apenas quais são as cidades – sem repetições. Logo, posso
> fazer:
> SINTAXE DO COMANDO
> -- AS CLÁUSULAS SÃO OPCIONAIS
> SELECT DISTINCT LISTA_DE_COLUNAS FROM LISTA_DE_TABELAS CLAUSULAS;
> EXEMPLO DO COMANDO
> RESULTADO DO COMANDO
> RESULTADO
> CIDADE
> BRASÍLIA
> SÃO PAULO
> GOIÂNIA
> SALVADOR
> BRASÍLIA
> SALVADOR
> BRASÍLIA
> BRASÍLIA
> 15. Linguagens de programação SQL
>
> SELECT DISTINCT CIDADE FROM ALUNO_ESTRATEGIA;
> […]

### Q15 · #4001945303 · FGV Perito Criminal - Área II (PC MG) 2025 · sem resposta

*Polícia Civil do Estado de Minas Gerais* · p. 289

A linguagem SQL (Structured Query Language) é amplamente utilizada para gerenciar e manipular bancos de dados
relacionais.
Assinale a opção que representa corretamente uma consulta SQL para retornar todos os dados da tabela clientes em que a
coluna cidade é igual a "São Paulo".

- **A)** SELECT * FROM clientes WHERE cidade LIKE 'São Paulo';
- **B)** SELECT * FROM clientes WHERE cidade = 'São Paulo'; ✅
- **C)** SELECT * FROM clientes WHERE cidade IN 'São Paulo';
- **D)** SELECT * FROM clientes WHERE cidade NOT IN 'São Paulo';
- **E)** SELECT cidade, * FROM clientes WHERE cidade = 'São Paulo';

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (a) Errado. O uso de LIKE é desnecessário aqui, pois a comparação exata pode ser feita com o operador de igualdade
> (=). O LIKE é mais apropriado para padrões de busca.
> (b) Correto. A consulta utiliza o operador de igualdade (=) para filtrar registros onde a coluna cidade é exatamente
> "São Paulo", retornando todos os dados da tabela clientes.
> (c) Errado. A sintaxe correta para usar IN requer parênteses, como em IN ('São Paulo'). Sem os parênteses, a consulta
> não é válida.
> (d) Errado. A consulta está incorreta porque o operador NOT IN também requer parênteses, como em NOT IN ('São
> Paulo'). A falta deles torna a consulta inválida.
> (e) Errado. A consulta tenta selecionar a coluna cidade e todas as colunas com , o que não é permitido. O correto seria
> usar apenas para retornar todos os dados.
> Gabarito: Letra B

### Q16 · #4001926787 · FGV Auditor de Controle Externo - Tecnologia da Informação - Sistemas Engenharia de Dados e Ciência de Dados 2025 · sem resposta

*Tribunal de Contas do Estado do Piauí* · p. 290

Visando otimizar uma consulta em SQL, o desenvolvedor implementa uma subconsulta com o objetivo de eliminar registros
redundantes existentes em uma tabela.

Consequentemente, ele deverá empregar a cláusula

- **A)** INTERSECT.
- **B)** DISTINCT. ✅
- **C)** UNION.
- **D)** VIEW.
- **E)** WITH.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (a) Errado. A cláusula INTERSECT retorna apenas os registros que estão presentes em ambas as consultas, não
> eliminando redundâncias de uma única tabela.
> (b) Correto. A cláusula DISTINCT é utilizada para eliminar registros duplicados em uma consulta SQL, garantindo que
> os resultados retornados sejam únicos.
> (c) Errado. A cláusula UNION combina resultados de duas ou mais consultas, eliminando duplicatas entre elas, mas
> não se aplica a registros redundantes dentro de uma única tabela.
> (d) Errado. VIEW é uma representação virtual de uma consulta SQL, mas não é uma cláusula para eliminar registros
> redundantes em uma tabela.
> (e) Errado. A cláusula WITH é usada para definir subconsultas temporárias, mas não serve para eliminar registros
> duplicados diretamente de uma tabela.
> Gabarito: Letra B

### Q17 · #4001926494 · FGV Auditor de Controle Externo - Tecnologia da Informação - Infraestrutura e Segurança (TCE PI) 2025 · sem resposta

*Tribunal de Contas do Estado do Piauí* · p. 292

Em um banco de dados SQL, suponha que existe uma tabela chamada Vendas com as colunas VendaID, VendedorID
e ValorVenda.

Para listar, sem duplicatas, os VendedorID de todos os vendedores que tenham realizado vendas superiores ao valor
de 10.000, poderíamos usar a seguinte consulta:
15. Linguagens de programação SQL

- **A)** SELECT VendedorID FROM Vendas WHERE ValorVenda > 10000;
- **B)** SELECT DISTINCT VendedorID FROM Vendas GROUP BY VendedorID HAVING ValorVenda > 10000;
- **C)** SELECT VendedorID FROM Vendas WHERE SUM(ValorVenda) > 10000;
- **D)** SELECT DISTINCT VendedorID FROM Vendas WHERE ValorVenda > 10000; ✅
- **E)** SELECT VendedorID FROM Vendas WHERE MAX(ValorVenda) > 10000 GROUP BY VendedorID;

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (a) Errado. A consulta não utiliza a cláusula DISTINCT, resultando em possíveis duplicatas nos VendedorID, o que não
> atende ao requisito de listar sem duplicatas.
> (b) Errado. A cláusula HAVING é utilizada incorretamente aqui, pois não se deve aplicar uma condição de agregação
> sem uma função de agregação apropriada no SELECT.
> (c) Errado. A consulta tenta usar a função SUM sem um GROUP BY, o que não faz sentido no contexto, pois não se
> pode aplicar uma função de agregação sem agrupar os dados.
> (d) Correto. A consulta utiliza DISTINCT para garantir que os VendedorID retornados sejam únicos e filtra
> corretamente os vendedores com vendas superiores a 10.000.
> (e) Errado. A consulta tenta usar MAX em um contexto inadequado, pois não faz sentido aplicar uma função de
> agregação sem um GROUP BY que defina como os dados devem ser agrupados.
> 15. Linguagens de programação SQL
>
> Gabarito: Letra D

### Q21 · #4002270982 · FGV Analista de Controle Externo - Tecnologia da Informação (TCE PE) 2025 · sem resposta

*Tribunal de Contas do Estado de Pernambuco* · p. 297

SQL é uma linguagem de banco de dados abrangente que inclui comandos para definição de dados (DDL - Data Definition
Language), manipulação de dados (DML - Data Manipulation Language), controle (DCL – Data Control Language), dentre
outros.
Neste contexto, avalie as afirmativas a seguir e assinale (V) para verdadeira e (F) para falsa.
( ) O comando para apagar registros em uma tabela é o DELETE.
( ) Os comandos REVOKE, UPDATE e TRUNCATE pertencem, respectivamente, aos subconjuntos DCL, DML e DDL.
( ) O comando SAVEPOINT é um dos comandos do subconjunto DCL.
( ) O comando DROP pertence ao subconjunto DDL, sendo usado para limpar completamente uma tabela mantendo sua
estrutura original.
As afirmativas são, respetivamente,

- **A)** V – V – F – F. ✅
- **B)** F – V – V – V.
- **C)** V – F – F – V.
- **D)** F – F – V – F.
- **E)** V – V – F – V.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (V) O comando DELETE é da DML (Data Manipulation Language) e serve para remover registros (linhas) de uma
> tabela. Ele não apaga a estrutura da tabela, apenas os dados.
>  (V) O comando REVOKE é DCL, UPDATE é DML e TRUNCATE é DDL, pois remove todos os registros sem registrar
> as remoções.
> (F) SAVEPOINT pertence ao subconjunto TCL (Transaction Control Language), não DCL. Ele define um ponto dentro
> de uma transação para onde se pode voltar com ROLLBACK.
> (F) Errado. DROP é realmente DDL, mas ele remove completamente a tabela, inclusive sua estrutura. O comando que
> apaga os dados mas mantém a estrutura é o TRUNCATE.
> Gabarito: Letra A

### Q27 · #4002009586 · FGV Técnico Judiciário - Área Apoio Especializado - Especialidade: Tecnologia da Informação (Poder Judiciário da 2025 · sem resposta

*Tribunal Regional do Trabalho de Mato Grosso do Sul (24ª Região)* · p. 305

Um banco de dados de uma loja de ferramentas será criado utilizando comandos de SQL (Structured Query Language),
conforme a seguir.
<1> CREATE TABLE ferramentas (id INTEGER PRIMARY KEY, nome TEXT, estoque INTEGER, valor FLOAT);
<2> INSERT INTO ferramentas VALUES(1, 'Martelo', 40, 7.5);
<3> INSERT INTO ferramentas VALUES(2, 'Chave de fenda', 100, 5.2);
<4> INSERT INTO ferramentas VALUES(3, 'Tesoura', 230, 6.3);
<5> INSERT INTO ferramentas VALUES(4, 'Furadeira', 145, 120.8);
<6> INSERT INTO ferramentas VALUES(5, 'Lixa', 156, 3.7);
<7> INSERT INTO ferramentas VALUES(6, 'Alicate', 581, 4.5);
Após a execução dos comandos acima (linhas de <1> a <7>), nessa ordem, foram executados os comandos abaixo, nessa
ordem:
15. Linguagens de programação SQL

<8> SELECT * FROM ferramentas ORDER BY nome;
<9> DELETE FROM ferramentas WHERE valor > 100 ;
<10> SELECT SUM(estoque) FROM ferramentas WHERE valor > 5;
O número retornado pelo comando na linha <10> é

- **A)** 370. ✅
- **B)** 581.
- **C)** 737.
- **D)** 1107.
- **E)** 1252.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Vamos ás Soluções das Alternativas
> A letra A está correta.
> Correto. O comando soma os estoques das ferramentas com valor maior que 5. As ferramentas que atendem a esse
> critério são: Chave de fenda (100), Tesoura (230), Furadeira (145), e Alicate (581). A soma é 100 + 230 + 145 + 581 =
> 1056.
> A letra B está incorreta.
> Errado. O valor 581 corresponde ao estoque do Alicate, mas não é a soma dos estoques das ferramentas com valor
> maior que 5.
> A letra C está incorreta.
> Errado. O valor 737 não corresponde à soma dos estoques das ferramentas com valor maior que 5, pois não considera
> todas as ferramentas que atendem ao critério.
> A letra D está incorreta.
> Errado. O valor 1107 não é a soma correta dos estoques das ferramentas com valor maior que 5, pois não inclui todas
> as ferramentas relevantes.
> 15. Linguagens de programação SQL
>
> A letra E está incorreta.
> Errado. O valor 1252 também não é a soma correta dos estoques das ferramentas com valor maior que 5, pois não
> considera as ferramentas que atendem ao critério.

### Q59 · #62064716 · FGV Analista - Administrador Bancos de Dados (MP AL) 2018 · sem resposta

*Ministério Público do Estado de Alagoas* · p. 359

Considere o comando SQL a seguir.
Sabendo-se que a tabela teste tem 100 registros, dos quais 15 estão com a coluna nota ainda não preenchida (null), o
comando acima, executado no MS SQL Server ou no Oracle, retorna

- **A)** um erro, porque o literal null não pode ser usado diretamente numa comparação.
- **B)** zero linhas. ✅
- **C)** quinze linhas.
- **D)** oitenta e cinco linhas.
- **E)** cem linhas.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (a) Errado. O uso de "null" em comparações não gera erro, mas não retorna resultados esperados, pois "null" não é
> comparável diretamente. Portanto, a comparação "nota <> null" não é válida.
> (b) Correto. A condição "nota <> null" não retorna linhas, pois qualquer comparação com "null" resulta em "false".
> Assim, as 15 linhas com "null" não são incluídas, e as demais não satisfazem a condição.
> (c) Errado. As 15 linhas com "null" não são retornadas, mas a condição "nota <> null" não considera as demais linhas,
> resultando em zero linhas retornadas.
> (d) Errado. Embora existam 85 registros com valores preenchidos, a condição "nota <> null" não é verdadeira para
> nenhum deles, resultando em zero linhas.
> (e) Errado. O comando não retorna todas as 100 linhas, pois a condição "nota <> null" não é válida para comparação,
> resultando em zero linhas retornadas.
> Gabarito: Letra B

### Q60 · #62064683 · FGV Analista - Administrador Bancos de Dados (MP AL) 2018 · sem resposta

*Ministério Público do Estado de Alagoas* · p. 359

Considere a tabela teste, com uma coluna apenas, intitulada numero, contendo sete registros, com os números 1, 2, 3, 3, 4, 4,
5, um em cada linha. Considere ainda que os quatro comandos SQL, a seguir, tenham sido executados, em bloco, no MS
SQL Server ou no Oracle,
15. Linguagens de programação SQL

Desconsiderando eventuais inversões na ordem em que os valores são apresentados, assinale a conclusão correta com relação
à equivalência dos resultados dessa execução.

- **A)** Somente o primeiro comando produz resultado diferente dos demais.
- **B)** Somente o segundo comando produz resultado diferente dos demais.
- **C)** Somente o quarto comando produz resultado diferente dos demais.
- **D)** Somente o primeiro e o segundo comandos produzem o mesmo resultado.
- **E)** Todos apresentam o mesmo resultado. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> A questão exige a análise dos resultados produzidos por quatro comandos SQL aplicados sobre uma tabela chamada
> teste, que contém apenas uma coluna chamada numero com os seguintes valores: 1, 2, 3, 3, 4, 4, 5. Ou seja, a tabela
> tem sete linhas, com valores duplicados para os números 3 e 4.
> O primeiro comando retorna todas as linhas da tabela, mas eliminando duplicatas. Como a tabela possui apenas uma
> coluna, o DISTINCT * atua exatamente como DISTINCT numero. Portanto, o resultado será uma lista dos valores
> distintos: 1, 2, 3, 4, 5.
> No segundo comando, o operador UNION por padrão elimina duplicatas do resultado da união. Como estamos
> unindo a tabela com ela mesma, os dados serão os mesmos e, ao final, as duplicatas serão removidas. Assim como no
> primeiro comando, o resultado será: 1, 2, 3, 4, 5.
> O terceiro comando é idêntico ao primeiro, já que a tabela tem uma única coluna chamada numero. Novamente, o
> resultado será a lista de valores únicos: 1, 2, 3, 4, 5.
> O quarto comando agrupa as linhas da tabela por valores distintos da coluna numero, e retorna um valor por grupo.
> Como estamos apenas exibindo a própria coluna agrupada, o efeito é o mesmo que aplicar SELECT DISTINCT
> numero. O resultado, portanto, será: 1, 2, 3, 4, 5.
> Dessa forma, analisando todos os comandos, observa-se que todos eles produzem o mesmo conjunto de valores
> distintos da coluna numero. A ordenação pode variar, mas a questão pede para desconsiderar a ordem. Dito isso,
> vamos analisar as alternativas:
> A letra A está incorreta.
> Errado. O primeiro comando utiliza distinct, que elimina duplicatas, mas os outros comandos também retornam
> resultados sem duplicatas, portanto não é único.
> A letra B está incorreta.
> Errado. O segundo comando usa union, que também elimina duplicatas, resultando em um conjunto de dados
> semelhante aos outros comandos, não é único.
> A letra C está incorreta.
> 15. Linguagens de programação SQL
>
> Errado. O quarto comando agrupa os resultados, mas ainda assim retorna os mesmos valores distintos, não é único em
> relação aos outros.
> A letra D está incorreta.
> Errado. O primeiro e o segundo comandos não produzem o mesmo resultado, pois o primeiro usa distinct e o
> segundo union, que tem comportamentos diferentes.
> A letra E está correta.
> Correto. Todos os comandos, ao final, retornam os mesmos valores distintos (1, 2, 3, 4, 5), pois todos lidam com a
> eliminação de duplicatas de alguma forma.
> Referências e links deste capítulo
> 1
> 2
> 3
> 4
> 5
> 6
> 7
> 8
> 9
> 10
> […]

## SQL: consulta, agregação, junção (7)

### Q9 · #4001042026 · FGV Analista de Tecnologia da Informação da Fazenda Estadual (SEFAZ AM) 2022 · sem resposta

*Secretaria de Estado da Fazenda do Amazonas* · p. 122

Analise o comando a seguir.
RESULTADO
ID_PEDIDO
NOME_CLIENTE
10309
NULL
10308
Ana
10310
NULL
NULL
Alfredo
NULL
Antonio
15. Linguagens de programação SQL

Sabe-se que a coluna A foi definida como chave primária tanto em T1 como em T2, e que T1 e T2 contêm, respectivamente,
20 e 30 linhas.
Assinale a opção que apresenta a estimativa do número de linhas produzidas pela execução do comando acima.

- **A)** 20, exatamente.
- **B)** 30, exatamente.
- **C)** 600, exatamente.
- **D)** Entre 20 e 30.
- **E)** Entre 30 e 50. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> agora uma questão bem mais difícil! Esse comando realiza uma FULL OUTER JOIN, ou seja, ele combina os registros
> de T1 e T2 com base na coluna A. Vejamos:
> - Se houver correspondência de A entre T1 e T2 → a linha vem completa (sem nulos);
> - Se não houver correspondência, os dados da tabela que não encontrou par vêm com valores nulos.
> Note que o enunciado afirma que a coluna A foi definida como chave primária tanto em T1 como em T2. Isso significa
> que não existem valores repetidos na coluna A de T1 e nem na coluna A de T2. Logo, cada valor em T1.A ou T2.A é
> único. Sabemos também que:
> - T1 tem 20 linhas com 20 valores únicos em A.
> - T2 tem 30 linhas com 30 valores únicos em A.
> Para estimar o número de linhas produzidas pela execução do comando, precisamos analisar o melhor caso e o pior
> caso:
> - No melhor caso, o máximo possível de correspondências entre T1 e T2 seria quando os 20 valores de T1.A também
> estiverem em T2.A. Nesse caso, 20 linhas teriam correspondência e restariam mais 10 valores em T2 com nulos em
> colunas de T1. Logo, teríamos 20+10 = 30 linhas;
> - No pior caso, nenhum valor de T1.A estará em T2.A. Nesse caso, T1 teria 20 linhas com nulos nas colunas de T2
> (porque não há correspondentes); e T2 traz 30 linhas com nulos nas colunas de T1 (porque também não há
> correspondentes). Logo, teríamos 20 + 30 = 50 linhas.
> Dito isso, a estimativa do número de linhas seria entre 30 e 50 (Letra E).

### Q12 · #4001626754 · FGV Técnico de Nível Superior - Analista de Sistemas Computacionais - Web Designer (TJ MS) 2024 · sem resposta

*Tribunal de Justiça do Estado de Mato Grosso do Sul* · p. 163

Observe script SQL a seguir.

SELECT COUNT(*) AS [Quantidade], Tipo_Processo
FROM Processo

GROUP BY Tipo_Processo;

O resultado da execução desse script é:

- **A)** a lista dos registros da tabela quantidade;
- **B)** a quantidade de processos por tipo; ✅
- **C)** a contagem dos registros da tabela de tipos de processos;
- **D)** o agrupamento de processos que realizam contagem;
- **E)** a contagem dos processos relacionados à quantidade de valores. 15. Linguagens de programação SQL

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> o COUNT(*) conta quantas linhas existem para cada grupo; GROUP BY TIPO_PROCESSO agrupa os registros da
> tabela por tipo de processo. Assim, para cada valor distinto de TIPO_PROCESSO, será exibida a quantidade de
> registros relacionados. O comando retorna uma tabela com uma coluna chamada Quantidade (com o total de
> processos por tipo) e outra com o TIPO_PROCESSO. Em outras palavras, retorna a quantidade de processos por tipo
> (Letra B).

### Q18 · #4002131459 · FGV Filtrar dados no SQL é essencial para extrair informações relevantes, reduzir o volume de resultados e melhorar o 2025 · sem resposta

*Auditor Fiscal (SEFAZ PR)* · p. 294

desempenho das consultas.
Acerca desse cenário, avalie as afirmativas a seguir e assinale (V) para a verdadeiras e (F) para a falsa.
( ) A cláusula WHERE pode filtrar as linhas antes da agregação (ou seja, antes do GROUP BY).
( ) A cláusula HAVING filtra os grupos depois da agregação.
( ) Não é possível usar funções agregadas como SUM() e AVG() na cláusula WHERE, mas é permitido na cláusula HAVING.
As afirmativas são, respectivamente,

- **A)** F – F – F.
- **B)** F – V – V.
- **C)** V – V – F.
- **D)** V – F – V.
- **E)** V – V – V. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (V A cláusula WHERE filtra as linhas antes da agregação, permitindo que apenas os dados relevantes sejam
> considerados no GROUP BY.
>  (V) A cláusula HAVING é utilizada para filtrar os resultados após a agregação, permitindo condições sobre os grupos
> formados.
> (V) Funções agregadas como SUM() e AVG() não podem ser usadas na cláusula WHERE, mas são permitidas na
> cláusula HAVING, que opera sobre os resultados agregados.
> 15. Linguagens de programação SQL
>
> Gabarito: Letra E

### Q50 · #4000838616 · FGV Auditor Técnico de Controle Externo - Auditoria de Tecnologia da Informação (TCE AM) 2021 · sem resposta

*Tribunal de Contas do Estado do Amazonas* · p. 341

Considere uma tabela de banco de dados T cuja instância é exibida a seguir.
15. Linguagens de programação SQL

Considerando-se a instância da tabela T (descrita anteriormente), analise o comando SQL abaixo.
select distinct * from T t1, T t2, T t3
A execução desse comando produz um resultado que, além da linha de títulos, contém:

- **A)** 8 linhas;
- **B)** 24 linhas;
- **C)** 32 linhas;
- **D)** 64 linhas; ✅
- **E)** 128 linhas.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> O comando SQL apresentado realiza uma operação de produto cartesiano entre três instâncias da mesma tabela T,
> utilizando aliases t1, t2 e t3. Como não há nenhuma cláusula WHERE para filtrar os dados nem cláusula de junção
> (JOIN), todas as combinações possíveis entre as linhas de T com elas mesmas (em três posições diferentes) serão
> geradas.
> A cláusula SELECT DISTINCT * apenas garante que as linhas duplicadas exatas (com todos os valores repetidos nas
> três tabelas) sejam eliminadas, mas como estamos lidando com diferentes aliases da mesma tabela e todas as
> combinações são possíveis, dificilmente haverá duplicação total. A tabela T possui 4 linhas. O produto cartesiano entre
> três tabelas com 4 linhas cada resulta em: 4 × 4 × 4 = 64 linhas.
> Cada combinação representa um conjunto de três linhas (uma de cada alias: t1, t2 e t3), e como não há cláusulas de
> igualdade ou condição para filtrar as combinações, todas as 64 combinações possíveis são consideradas válidas. Além
> 15. Linguagens de programação SQL
>
> disso, como os dados das linhas são diferentes entre si, é altamente improvável que ocorra alguma duplicação
> completa nas colunas combinadas — mesmo com o uso de DISTINCT. Logo, o número total de linhas retornadas pela
> execução desse comando será 64, além da linha de cabeçalho. Vamos agora analisar cada alternativa:
> (a) Errado. O comando SQL não produzirá 8 linhas, pois a combinação de três tabelas T resultará em um número
> maior de combinações.
> (b) Errado. 24 linhas não são possíveis, pois a multiplicação das linhas de T com três instâncias não resulta nesse total.
> (c) Errado. 32 linhas também não são o resultado correto, pois a combinação de três tabelas T gera um número maior
> de combinações.
> (d) Correto. A execução do comando resulta em 64 linhas, pois se T possui 8 linhas, a combinação de T t1, T t2 e T t3
> resulta em 8 x 8 x 8 = 512, mas o uso de DISTINCT reduz para 64 linhas únicas.
> (e) Errado. 128 linhas não são o resultado correto, pois a combinação de três instâncias de T não chega a esse total,
> considerando a aplicação do DISTINCT.
> Gabarito: Letra D

### Q53 · #62133519 · FGV Técnico Superior Especializado - Tecnologia da Informação (DPE RJ) 2018 · sem resposta

*Defensoria Pública do Estado do Rio de Janeiro* · p. 347

Nas duas questões seguintes, considere a tabela relacional FAMILIA, descrita a seguir juntamente com sua instância.
FAMILIA
15. Linguagens de programação SQL

Em cada registro, a relação entre a primeira e a segunda pessoa é descrita. Por exemplo, João é pai de Rafael, Gabriela é mãe
de Rita, e Rafael, por sua vez, é avô/avó de Rita. Nem todas as relações de avô/avó estão registradas na tabela.
Considere a tabela FAMILIA descrita anteriormente e o comando SQL a seguir.
Além dos títulos, o número de linhas exibidas na execução desse comando é:

- **A)** 1;
- **B)** 2;
- **C)** 3;
- **D)** 4;
- **E)** 5. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> A consulta apresentada realiza uma junção da tabela família com ela mesma (autojunção), utilizando dois alias: f1 e f2.
> Essa junção ocorre com base na condição f1.pessoa2 = f2.pessoa1, ou seja, a pessoa referida na coluna pessoa2 de
> uma linha é a mesma que aparece na coluna pessoa1 de outra linha — representando, nesse contexto, uma relação de
> duas gerações familiares (como pai/mãe de alguém que também é pai/mãe de outra pessoa).
> Além disso, tanto f1.relação quanto f2.relação devem estar entre 'pai' ou 'mãe', o que restringe a junção apenas a
> relações de filiação direta (e não, por exemplo, de avô/avó). Vamos analisar essa primeira parte da consulta.
> Procuramos pares (f1.pessoa1, f2.pessoa2) onde: f1.pessoa2 = f2.pessoa1 e f1.relação e f2.relação ∈ {‘pai’, ’mãe’}. Agora
> vamos analisar as combinações válidas:
> 15. Linguagens de programação SQL
>
> Maria (mãe) → Rafael
> Rafael (pai) → Gabriela
> → Combinação: Maria, Gabriela
> João (pai) → Rafael
> Rafael (pai) → Gabriela
> → Combinação: João, Gabriela
> Rafael (pai) → Gabriela
> Gabriela (mãe) → Rita
> → Combinação: Rafael, Rita
> Gabriela (mãe) → Rita
> Rita (mãe) → Bruna
> → Combinação: Gabriela, Bruna
> Rita (mãe) → Bruna
> Bruna (mãe) → Ana
> → Combinação: Rita, Ana
> Logo, temos um total de cinco linhas da primeira parte da consulta. Agora, a segunda parte do comando, após o
> UNION, seleciona diretamente ‘avo’. E a tabela contém apenas uma linha com relação = 'avo': Rafael, Rita. Essa linha já
> apareceu na junção anterior? Sim — temos a linha Rafael, Rita na terceira combinação da primeira parte. Como a
> cláusula UNION elimina duplicatas, a linha de avô não será adicionada novamente ao conjunto final. Assim, mesmo
> somando as duas partes da consulta, o total de linhas distintas permanece 5. Agora vamos analisar cada alternativa:
> A letra A está incorreta.
> Errado. O número de linhas exibidas não é 1, pois a consulta SQL geralmente retorna mais de uma linha, dependendo
> dos dados na tabela.
> A letra B está incorreta.
> Errado. O número de linhas exibidas não é 2, pois isso indicaria que apenas duas entradas atendem aos critérios da
> consulta, o que é improvável.
> A letra C está incorreta.
> Errado. O número de linhas exibidas não é 3, pois isso sugere que apenas três registros correspondem à consulta, o
> que não é o esperado.
> A letra D está incorreta.
> Errado. O número de linhas exibidas não é 4, pois isso ainda é um número baixo, considerando que a consulta pode
> abranger mais registros.
> A letra E está correta.
> 15. Linguagens de programação SQL
>
> […]

### Q54 · #2192072431 · FGV Analista de Políticas Públicas e Gestão Governamental - Gestão de Tecnologia (Pref Niterói/RJ) 2018 · sem resposta

*Prefeitura de Niterói (RJ)* · p. 350

Analise o comando SQL exibido abaixo.
A execução desse comando no MS SQL Server produz um resultado que contém, além da linha de títulos, n linhas. Assinale
o valor de n.

- **A)** 3 ✅
- **B)** 4
- **C)** 5
- **D)** 6
- **E)** 8

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> O comando SQL apresentado realiza duas consultas sobre a tabela T1 e une os resultados utilizando o operador
> UNION. A primeira consulta seleciona todas as linhas em que o valor da coluna C seja maior que 5, e a segunda
> consulta seleciona as linhas onde C é menor ou igual a 5. O uso de UNION, por padrão, elimina duplicatas entre os
> dois conjuntos de resultados, retornando apenas linhas distintas.
> O que é importante observar aqui é que o operador UNION também realiza a comparação completa das linhas (todas
> as colunas), e que valores NULL são tratados de forma especial: NULL não é considerado igual a outro NULL, mas o
> UNION ainda considera uma linha contendo NULL como única, a menos que haja outra linha idêntica em todas as
> colunas.
> 15. Linguagens de programação SQL
>
> Analisando a tabela T1, temos que: a primeira consulta SELECT FROM T1 WHERE C > 5 retorna nenhuma linha, pois
> nenhum valor na coluna C é maior que 5; a segunda consulta SELECT FROM T1 WHERE C <= 5 retorna as linhas
> com C = 4 e C = 5, ou seja, as três primeiras linhas da tabela. A última linha (C = NULL) não entra, pois a condição C
> <= 5 é avaliada como desconhecida (NULL não satisfaz a comparação).
> Logo, o resultado da UNION entre um conjunto vazio (primeira consulta) e as três linhas válidas da segunda consulta,
> será exatamente as três linhas da segunda consulta, sem nenhuma duplicata. A linha com NULL em C não aparece,
> pois não atende nem a C > 5 nem a C <= 5. Assim, a quantidade de linhas retornadas (além da linha de títulos) é 3.
> Dito isso, vamos analisar cada alternativa:
> A letra A está correta.
> Correto. O comando SQL apresenta um erro de digitação ("frow" em vez de "from"), mas assumindo a correção, ele
> seleciona todas as linhas de T1 onde C > 5 e C <= 5. Portanto, se T1 tiver 3 linhas, o resultado será 3.
> A letra B está incorreta.
> Errado. A alternativa 4 não corresponde ao número total de linhas que atendem às condições especificadas no
> comando SQL, que é 3.
> A letra C está incorreta.
> Errado. A alternativa 5 também não é correta, pois o comando SQL não pode retornar mais de 3 linhas, considerando
> que T1 possui apenas 3 linhas.
> A letra D está incorreta.
> Errado. A alternativa 6 não é válida, pois o comando SQL não pode gerar esse número de linhas a partir da tabela T1,
> que possui apenas 3 linhas.
> A letra E está incorreta.
> Errado. A alternativa 8 é incorreta, já que o comando SQL não pode resultar em mais linhas do que as disponíveis na
> tabela T1, que é 3.

### Q57 · #188460864 · FGV Analista Legislativo - Especialidade: Tecnologia da Informação - Análise e Desenvolvimento de Sistemas (ALE-RO) 2018 · sem resposta

*Assembleia Legislativa do Estado de Rondônia* · p. 355

Considere uma tabela relacional T, com atributos A e B, onde A, isoladamente, constitui a chave primária de T.
Considere ainda o comando SQL a seguir.
15. Linguagens de programação SQL

Dado que essa tabela possui 10 registros, assinale o número de linhas que, além dos títulos, aparece no resultado produzido
pela execução desse comando.

- **A)** 0
- **B)** 1
- **C)** 10 ✅
- **D)** 100
- **E)** 1000

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> A questão envolve o entendimento de um comando SQL com autorrelacionamento, isto é, a tabela T sendo
> referenciada múltiplas vezes com aliases (t1, t2, t3) em uma mesma consulta. A tabela possui dois atributos (A, B),
> sendo que A é chave primária. Isso implica que os valores de A são únicos, ou seja, não existem duas linhas com o
> mesmo valor em A.
> O comando realiza um produto cartesiano entre T t1 e T t2, mas com um filtro: t1.A = t2.A. Como A é chave primária,
> a única situação em que t1.A = t2.A será verdadeira é quando ambas as tuplas referem-se à mesma linha da tabela.
> Assim, para cada linha da tabela, haverá uma única combinação válida com ela mesma no JOIN de t1 com t2,
> totalizando 10 linhas (uma por registro da tabela).
> O segundo critério da cláusula WHERE é um predicado EXISTS, que verifica a existência de pelo menos um registro na
> subconsulta SELECT * FROM T t3 WHERE t3.A <> t2.A. Como sabemos que há 10 registros com valores distintos para
> A, essa condição será sempre verdadeira — afinal, para qualquer t2.A, sempre haverá outros 9 valores diferentes de
> t2.A. Dessa forma, o EXISTS será satisfeito para todas as 10 comparações.
> Logo, a consulta retorna uma linha para cada linha da tabela original (quando t1.A = t2.A), e como o EXISTS sempre
> retorna verdadeiro, todas essas 10 linhas serão mantidas no resultado. Vejamos as alternativas:
> A letra A está incorreta.
> Errado. O resultado não pode ser 0, pois a tabela possui 10 registros e o comando SQL deve retornar pelo menos
> esses registros, a menos que haja um filtro que exclua todos.
> A letra B está incorreta.
> Errado. Um resultado de 1 linha não é possível, pois a tabela contém 10 registros. O comando SQL deve retornar mais
> de uma linha, a menos que haja um filtro específico.
> A letra C está correta.
> Correto. O comando SQL, ao ser executado em uma tabela com 10 registros e sem filtros que excluam dados,
> retornará todas as 10 linhas, além dos títulos, resultando em 10 linhas no total.
> 15. Linguagens de programação SQL
>
> A letra D está incorreta.
> Errado. Um resultado de 100 linhas não é possível, pois a tabela contém apenas 10 registros. O número de linhas
> retornadas não pode exceder a quantidade de registros existentes.
> A letra E está incorreta.
> Errado. Assim como na alternativa anterior, um resultado de 1000 linhas é impossível, já que a tabela possui apenas 10
> registros. O número de linhas retornadas não pode ser maior que a quantidade de registros na tabela.

## Subconsultas: IN, EXISTS e anti-junção (6)

### Q11 · #4000838622 · FGV Auditor Técnico de Controle Externo - Auditoria de Tecnologia da Informação (TCE AM) 2021 · sem resposta

*Tribunal de Contas do Estado do Amazonas* · p. 154

Considere uma tabela de banco de dados T cuja instância é exibida a seguir.
15. Linguagens de programação SQL

Considerando-se a instância da tabela T (descrita anteriormente), analise o comando SQL abaixo.
update T
set a = a + 32
where
exists (select * from T t2 where T.c > t2.D)
O número de registros da tabela T afetados pela execução desse comando é:

- **A)** zero;
- **B)** um;
- **C)** dois;
- **D)** três;
- **E)** quatro. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> O comando SQL apresentado utiliza a instrução UPDATE para modificar os valores da coluna A na tabela T, somando
> 32 ao valor atual de cada linha que satisfizer a condição definida na cláusula WHERE. Essa condição utiliza o
> operador EXISTS, que verifica, para cada linha da tabela, se existe ao menos uma outra linha (ou a própria) tal que a
> comparação T.c > t2.D seja verdadeira. Aqui, T representa a linha da tabela que está sendo avaliada para possível
> atualização, enquanto t2 é um alias para a mesma tabela T, usada na subconsulta correlacionada.
> O predicado EXISTS retorna verdadeiro assim que encontra uma única linha que satisfaça a condição T.c > t2.D, ou
> seja, basta que o valor de C da linha sendo avaliada seja maior que qualquer valor de D em alguma linha da tabela.
> Observando os dados da tabela T, vemos que os valores da coluna D são 1, 2, 3 e 4. Portanto, se C for maior que ao
> menos um desses valores, a condição será satisfeita.
> Avaliando linha por linha, temos: para C = 3, existe D = 1 (3 > 1); para C = 8 e C = 9, todos os D são menores, logo a
> condição é satisfeita com facilidade; e para C = 4, existe D = 1, 2 ou 3, que também são menores que 4. Dessa forma,
> todas as quatro linhas da tabela T satisfazem a condição do EXISTS, pois há pelo menos um valor de D menor que o
> valor de C em cada linha. Consequentemente, o número total de registros que serão afetados pelo comando UPDATE
> é quatro. Vamos analisar cada item:
> (a) Errado. O comando SQL afeta registros apenas se houver pelo menos um registro na tabela T que satisfaça a
> condição. Se não houver, nenhum registro será atualizado.
> (b) Errado. Para que um único registro seja atualizado, a condição deve ser satisfeita apenas por um registro, o que
> não é garantido.
> (c) Errado. A condição deve ser satisfeita por pelo menos dois registros para que dois sejam atualizados, o que não é
> garantido.
> (d) Errado. Para que três registros sejam atualizados, a condição deve ser satisfeita por pelo menos três registros, o que
> não é garantido.
> (e) Correto. A condição "where exists" permite que múltiplos registros sejam afetados, e se a tabela T tiver pelo menos
> quatro registros que satisfaçam a condição, todos serão atualizados.
> 15. Linguagens de programação SQL
>
> Gabarito: Letra E

### Q23 · #4001945110 · FGV Analista Administrativo - Tecnologia da Informação Especialidade em Banco de Dados (TCE RR) 2025 · sem resposta

*Tribunal de Contas do Estado de Roraima* · p. 299

O código DDL abaixo cria três tabelas em um banco de dados relacional:
15. Linguagens de programação SQL

Considerando as tabelas acima, a seguinte consulta foi realizada:
O retorno da consulta foram os nomes

- **A)** dos velejadores que possuem reservas para todos os barcos. ✅
- **B)** dos barcos que não possuem reservas.
- **C)** dos velejadores que não possuem reservas.
- **D)** dos velejadores que possuem reserva para mais de um barco.
- **E)** dos barcos que possuem reservas feitas por todos os velejadores.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Vamos ás Soluções das Alternativas
> A letra A está correta.
> Correto. A consulta retorna os nomes dos velejadores que têm reservas para todos os barcos, pois utiliza a cláusula
> NOT EXISTS com EXCEPT, garantindo que não haja barcos sem reserva para cada velejador.
> A letra B está incorreta.
> Errado. A consulta não retorna os barcos sem reservas, mas sim os velejadores que têm reservas para todos os barcos
> disponíveis.
> A letra C está incorreta.
> Errado. A consulta não busca velejadores sem reservas, mas aqueles que têm reservas para todos os barcos, portanto,
> não se aplica.
> A letra D está incorreta.
> Errado. A consulta não filtra por quantidade de reservas, mas sim pela condição de ter reservas para todos os barcos,
> não apenas para mais de um.
> A letra E está incorreta.
> 15. Linguagens de programação SQL
>
> Errado. A consulta não retorna barcos com reservas de todos os velejadores, mas sim os velejadores que têm reservas
> para todos os barcos disponíveis.

### Q51 · #4000763043 · FGV Supervisor - Tecnologia da Informação (IMBEL) 2021 · sem resposta

*Indústria de Material Bélico do Brasil* · p. 343

Considere a instância da tabela R1 e o comando SQL exibidos a seguir.

A     B
1      2
2      2
3      3
4      3
4      2
4      1
5      0

select distinct A
from R1
where exists
(select * from R1 x where x.B > r1.A)

Assinale a lista de números que é exibida quando esse comando SQL é executado.

- **A)** 5 15. Linguagens de programação SQL
- **B)** 1, 2 ✅
- **C)** 2, 3
- **D)** 3, 4, 5
- **E)** 1, 2, 3, 4

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> O comando SQL apresentado tem como finalidade retornar os valores distintos da coluna A da tabela R1, desde que
> esses valores não apareçam na coluna B. Para isso, o predicado NOT IN compara cada valor de A com o conjunto de
> valores retornados pela subconsulta SELECT B FROM R1. Assim, o entendimento correto da questão depende de
> identificar quais valores estão presentes na coluna B, pois esses são os que devem ser excluídos do resultado.
> Ao observar a tabela, vemos que a coluna B contém os valores {2, 2, 3, 3, 2, 1, 0}. Removendo as duplicações,
> obtemos o conjunto {0, 1, 2, 3}. Em seguida, analisamos os valores da coluna A, que são {1, 2, 3, 4, 4, 4, 5}. O
> comando SELECT DISTINCT A garante que cada valor será considerado apenas uma vez. Comparando ambos os
> conjuntos, percebe-se que os valores 1, 2 e 3 aparecem em B, e por isso não podem fazer parte do resultado final.
> Por outro lado, os valores 4 e 5 não aparecem na coluna B, e portanto satisfazem a condição A NOT IN (SELECT B
> FROM R1). Consequentemente, são esses os valores exibidos pelo comando SQL. Assim, a lista correta dos números
> retornados é composta por 4 e 5, conforme indicado na alternativa (d). Vamos analisar cada alternativa:
> A letra A está incorreta.
> Errado. A lista "5" não corresponde ao resultado do comando SQL, pois não abrange todos os números que deveriam
> ser exibidos.
> A letra B está correta.
> Errado. A lista "1,2" é incompleta, pois não inclui todos os números que o comando SQL deve retornar, segundo a
> lógica aplicada.
> A letra C está incorreta.
> Errado. A lista "2,3" também não é a correta, pois não abrange todos os números esperados na execução do comando
> SQL.
> A letra D está incorreta.
> Correto. A lista "4,5" é a que corresponde ao resultado do comando SQL, abrangendo todos os números que devem
> ser exibidos conforme a lógica da consulta.
> A letra E está incorreta.
> Errado. A lista "1, 2, 3, 4" é excessiva, pois inclui números que não são retornados pelo comando SQL, não refletindo
> o resultado correto.
> 2021
> FGV
> Indústria de Material Bélico do Brasil
> 15. Linguagens de programação SQL

### Q55 · #189373683 · FGV Analista Legislativo - Especialidade: Tecnologia da Informação - Banco de Dados (ALE-RO) 2018 · sem resposta

*Assembleia Legislativa do Estado de Rondônia* · p. 351

15. Linguagens de programação SQL

Analise o comando a seguir utilizando a tabela arvore, definida anteriormente.
Assinale o número de registros que é removido na execução desse comando.

- **A)** Zero.
- **B)** Um.
- **C)** Dois. ✅
- **D)** Três
- **E)** Quatro.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> O comando SQL apresentado realiza uma exclusão condicional na tabela arvore, com base em uma subconsulta
> correlacionada que utiliza o operador EXISTS. A condição da cláusula WHERE determina que será excluída qualquer
> linha da tabela em que exista uma linha com pessoa = 'João' e cujo descendente seja igual à pessoa da linha externa.
> Em outras palavras, a subconsulta está buscando identificar os descendentes diretos de João, e a tabela externa
> (arvore) está procurando registros onde o campo pessoa seja exatamente igual a um desses descendentes.
> 15. Linguagens de programação SQL
>
> Observando a tabela, as duas linhas onde pessoa = 'João' são: João → Maria e João → Rafael. Logo, os descendentes
> diretos de João são Maria e Rafael. Isso significa que a subconsulta retornará verdadeiro para qualquer linha na tabela
> arvore onde pessoa = Maria ou pessoa = Rafael. Procurando essas ocorrências na tabela:
> Maria → Tiago → pessoa = Maria → será removida
> Rafael → Natalia → pessoa = Rafael → será removida
> Logo, a subconsulta será verdadeira para duas linhas, e apenas essas serão excluídas pelo comando DELETE. Dito isso,
> vamos analisar cada alternativa:
> A letra A está incorreta.
> Errado. A remoção de zero registros não é plausível, pois o comando deve afetar pelo menos um registro para ser
> considerado.
> A letra B está incorreta.
> Errado. Remover apenas um registro não corresponde ao comportamento esperado do comando, que deve afetar mais
> de uma entrada.
> A letra C está correta.
> Correto. O comando remove dois registros da tabela árvore, possivelmente devido a uma condição que afeta múltiplas
> entradas. Essa operação é comum em estruturas de dados que permitem remoções em massa, como árvores binárias.
> A letra D está incorreta.
> Errado. A remoção de três registros não é correta, pois o gabarito indica que apenas dois registros são removidos.
> A letra E está incorreta.
> Errado. Quatro registros não podem ser removidos, pois o comando especificado não abrange essa quantidade,
> conforme indicado no gabarito.

### Q56 · #189319124 · FGV Analista Legislativo - Especialidade: Tecnologia da Informação - Banco de Dados (ALE-RO) 2018 · sem resposta

*Assembleia Legislativa do Estado de Rondônia* · p. 353

15. Linguagens de programação SQL

Considere o comando a seguir utilizando a tabela arvore definida anteriormente.
Sabe-se que esse comando foi executado duas vezes, sobre a instância acima, e que não houve nenhuma outra alteração na
tabela entre as duas execuções.
Assinale o número de registros inseridos na segunda execução do comando.

- **A)** Zero.
- **B)** Um.
- **C)** Dois.
- **D)** Três. ✅
- **E)** Quatro.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> O comando SQL apresentado realiza inserções na tabela arvore a partir de combinações entre registros da própria
> tabela, utilizando a ideia de encadeamento de descendência. O objetivo é identificar relacionamentos indiretos entre
> 15. Linguagens de programação SQL
>
> pessoas, seguindo o padrão: se A é ancestral de B, e B é ancestral de C, então A também é ancestral de C. Essa lógica
> é implementada por meio de uma junção entre duas instâncias da tabela (a1 e a2) com a condição a1.descendente =
> a2.pessoa. Ou seja, ele busca pares de pessoas em que o descendente de uma é a pessoa da outra, formando uma
> cadeia de dois níveis.
> No entanto, o comando só insere os novos pares (a1.pessoa, a2.descendente) se eles ainda não existirem na tabela, o
> que é garantido pela subconsulta NOT EXISTS. Além disso, o uso de SELECT DISTINCT impede que duplicatas sejam
> inseridas mesmo dentro do mesmo ciclo de execução. Quando a primeira execução do comando é feita sobre a
> instância original da tabela, são encontradas cinco combinações válidas de dois níveis que ainda não estavam
> presentes: João → Tiago, João → Natalia, Natalia → Vitoria, Rafael → Ana e Rafael → Vitoria. Esses cinco registros
> são então inseridos.
> Na segunda execução, esses novos registros já estão presentes, o que permite a descoberta de novas cadeias de três
> níveis. A partir de João → Natalia e Natalia → Ana, obtém-se João → Ana. Com Ana → Vitoria, também é possível
> derivar João → Vitoria. E, a partir de João → Rafael e Rafael → Vitoria (já inserido), também se reforça essa relação.
> O comando, porém, garante que apenas os pares que ainda não existem sejam inseridos, e evita inserções duplicadas
> de um mesmo par. Ao final da segunda execução, três novos registros são inseridos: João → Ana, João → Vitoria e
> Rafael → Vitoria (caso não tenha sido previamente inserido via outro caminho). Dessa forma, o número de registros
> inseridos na segunda execução do comando é três. Agora vamos analisar
> A letra A está incorreta.
> Errado. A opção "zero" não é viável, pois o comando foi executado e, portanto, deve ter inserido registros na tabela.
> A letra B está incorreta.
> Errado. Um único registro inserido não é suficiente para justificar a execução do comando duas vezes, considerando
> que a tabela já tinha registros da primeira execução.
> A letra C está incorreta.
> Errado. Dois registros inseridos não correspondem ao que se espera de uma execução repetida do comando, dado que
> a tabela já possui dados da primeira execução.
> […]

### Q58 · #62064767 · FGV Analista - Administrador Bancos de Dados (MP AL) 2018 · sem resposta

*Ministério Público do Estado de Alagoas* · p. 357

Considere um banco de dados com uma tabela R1, com atributos A e B, e outra, R2, com atributos A e C. Sobre elas é
preciso preparar uma consulta que retorna os registros de R1 que não têm um registro correspondente em R2, tal que os
valores dos atributos A em cada tabela tenham o mesmo valor. Foram preparados cinco comandos para tal fim, a saber.
Considerando um banco de dados no MS SQL Server ou no Oracle, assinale a opção que indica o comando que não produz
esse resultado corretamente.

- **A)** O primeiro.
- **B)** O segundo.
- **C)** O terceiro. ✅
- **D)** O quarto.
- **E)** O quinto.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> 15. Linguagens de programação SQL
>
> A questão envolve a identificação de registros da tabela R1 que não têm correspondência na tabela R2, com base na
> igualdade dos valores do atributo A. Em outras palavras, deseja-se obter as tuplas de R1 cujo valor de A não aparece
> em R2.A. Dos cinco comandos apresentados, quatro são variações corretas dessa lógica, mas um deles não produz o
> resultado esperado — e é isso que deve ser identificado. Comecemos pelos comandos corretos:
> O segundo comando, com NOT EXISTS, é uma prática comum e eficaz para esse tipo de consulta. Ele verifica, para
> cada linha de R1, se não existe nenhuma linha em R2 com A igual. Quando isso é verdade, a linha de R1 é retornada
> — ou seja, a lógica está correta.
> O quarto comando, com SELECT COUNT(*) = 0, tem comportamento semelhante ao do NOT EXISTS: ele conta
> quantas correspondências há para A em R2, e se o total for zero, a linha de R1 é retornada. Também é correto e eficaz.
> O quinto comando cria uma subconsulta com INTERSECT, que retorna os valores comuns de A entre as tabelas R1 e
> R2, e depois usa NOT IN para excluir esses valores. Essa abordagem também é válida e funciona corretamente tanto
> no Oracle quanto no SQL Server, desde que os dados não envolvam NULL.
> Já o primeiro comando usa r1.A NOT IN (SELECT r2.A FROM r2), que em teoria parece correto. Porém, há um
> problema conhecido com NOT IN em subconsultas que retornam valores NULL. Se algum valor de A em R2 for NULL,
> o resultado da subconsulta conterá NULL, e nenhuma linha será retornada, pois comparações com NULL em NOT IN
> resultam em "desconhecido", e o predicado não é satisfeito. Isso pode fazer com que o comando falhe silenciosamente
> ou retorne resultados incorretos.
> Por fim, o terceiro comando utiliza INNER JOIN ON r1.A <> r2.A, o que gera um produto cartesiano filtrado por
> desigualdade, retornando todas as combinações entre as linhas de R1 e R2 onde A é diferente. Isso não é equivalente a
> identificar registros de R1 sem correspondência em R2, pois ele ainda retorna registros que possuem correspondência,
> desde que existam também valores diferentes.
> Além disso, esse comando não é uma subtração relacional, e sim uma junção baseada em desigualdade, o que o torna
> completamente incorreto para o objetivo da questão. Vejamos agora as alternativas:
> A letra A está incorreta.
> Errado. O primeiro comando utiliza "NOT IN", que pode falhar se houver valores nulos em R2.A, mas ainda retorna os
> registros de R1 que não têm correspondência em R2.
> […]

## (sem heading) (4)

### Q14 · #4001995528 · FGV Auditor de Controle Externo - Tecnologia com Especialidade em Análise de Dados (TCE RR) 2025 · sem resposta ⚠️ texto misturado

*Tribunal de Contas do Estado de Roraima* · p. 287

Na linguagem SQL, funções de agregação são utilizadas para resumir informações de várias tuplas em uma síntese de tupla
única.
As opções a seguir apresentam exemplos de funções de agregação, à exceção de uma. Assinale-a.

- **A)** SUM.
- **B)** MIN. ELEMENTOS FUNÇÃO CARACTERÍSTICA PRINCIPAL USO COMUM OVER() Define a janela de linhas usada no cálculo analítico. Mantém todas as linhas no resultado, diferentemente do GROUP BY. Aplicar funções analíticas sobre um conjunto relacionado à linha atual. PARTITION BY Divide a janela em grupos lógicos independentes. Reinicia o cálculo em cada partição sem agrupar ou eliminar linhas. Calcular rankings, totais ou médias por departamento, categoria etc. ROW_NUMBER() Atribui um número sequencial único a cada linha. Não permite empates: cada linha recebe uma posição diferente. Numerar registros e selecionar a primeira linha de cada grupo. RANK() Cria um ranking que permite empates. Após um empate, pula posições: 1, 2, 2, 4. Classificações semelhantes às de competições esportivas. DENSE_RANK() Cria um ranking com empates e sem lacunas. Após um empate, continua a sequência: 1, 2, 2, 3. Classificações contínuas por faixas ou categorias. LEAD() Acessa o valor de uma linha posterior. Permite consultar um valor futuro sem subconsulta. Comparar o período atual com o seguinte. LAG() Acessa o valor de uma linha anterior. Permite consultar um valor passado sem subconsulta. Calcular diferenças e variações entre períodos consecutivos. 15. Linguagens de programação SQL
- **C)** AVG.
- **D)** COUNT.
- **E)** HAVING. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (a) Errado. A função SUM é uma função de agregação que soma valores de uma coluna específica em várias tuplas.
> (b) Errado. A função MIN retorna o menor valor de uma coluna em um conjunto de tuplas, sendo uma função de
> agregação.
> (c) Errado. A função AVG calcula a média dos valores de uma coluna, resumindo informações de várias tuplas em uma
> única tupla.
> (d) Errado. A função COUNT conta o número de tuplas que atendem a uma condição, também sendo uma função de
> agregação.
> (e) Correto. A cláusula HAVING não é uma função de agregação, mas sim uma condição que filtra resultados após a
> aplicação de funções de agregação.
> Gabarito: Letra E

### Q24 · #4001584931 · FGV Analista de Informática (CM Fortaleza/CE) 2024 · sem resposta ⚠️ figura

*Câmara Municipal de Fortaleza (CE)* · p. 301

Em um banco de dados relacional, considere a tabela a seguir, que possui informações sobre diferentes tipos de produtos,
incluindo eletrônicos, roupas, eletrodomésticos, entre outros:

Produto (ID, Nome, Tipo, Preço, Fabricante)

Assinale a alternativa que corresponde à consulta que retornará o nome e o preço dos produtos que possuem a palavra
“Smart” em seu tipo, somente do fabricante “Banana Inc.” e preço abaixo de R$2000,00.

- **A)** SELECT Nome FROM Produto WHERE Fabricante = 'Banana Inc.' AND Nome = 'Smart' AND Preço < 2000;
- **B)** SELECT Nome, Preço FROM Produto WHERE Tipo = 'Smart' AND Fabricante = 'Banana Inc.' AND Preço < 2000;
- **C)** SELECT Nome, Preço FROM Produto WHERE Tipo LIKE '%Smart%' AND Fabricante = 'Banana Inc.' AND Preço < 2000; 15. Linguagens de programação SQL ✅
- **D)** SELECT Fabricante, Preço FROM Produto WHERE Fabricante = 'Banana Inc.' AND Tipo = 'Smart' AND Preço < 2000;
- **E)** SELECT Tipo, Preço FROM Produto WHERE Tipo LIKE '%Smart%' AND Fabricante = 'Banana Inc.' AND Preço > 2000;

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (a) Errado. A consulta busca por produtos cujo nome seja exatamente "Smart", o que não atende ao critério de buscar
> a palavra "Smart" no tipo do produto.
> (b) Errado. A consulta filtra apenas produtos cujo tipo seja exatamente "Smart", em vez de buscar produtos que
> contenham "Smart" em seu tipo.
> (c) Correto. A consulta utiliza o operador LIKE com '%Smart%', permitindo encontrar produtos que tenham "Smart" em
> qualquer parte do tipo, além de filtrar pelo fabricante e preço corretamente.
> (d) Errado. A consulta retorna o fabricante e o preço, mas não inclui o nome do produto, que é um dos requisitos da
> questão.
> (e) Errado. A consulta busca produtos com preço acima de R$2000,00, o que contraria a condição de preço abaixo
> desse valor.
> Gabarito: Letra C
> 15. Linguagens de programação SQL

### Q32 · #4001593347 · FGV Analista Legislativo - T.I. - Desenvolvimento de Sistemas (AL TO) 2024 · sem resposta ⚠️ fórmula

*Assembleia Legislativa do Estado do Tocantins* · p. 315

Considere o seguinte script SQL de um banco de dados relacional:
Assinale a consulta que imprime a descrição dos produtos que não são fornecidos por nenhum fornecedor

- **A)** 
- **B)** 15. Linguagens de programação SQL
- **C)** 
- **D)**  ✅
- **E)** 

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> Vamos ás Soluções das Alternativas
> A letra A está incorreta.
> Errado. A condição produto.id != fornecimento.id_produto não garante que o produto não seja fornecido por ninguém
> — essa comparação cria combinações incorretas com múltiplas linhas;
> A letra B está incorreta.
> Errado. A cláusula where id_fornecedor > all (...) não garante que o produto não tenha fornecedor — apenas que o ID
> do fornecedor seja maior que todos os IDs existentes;
> A letra C está incorreta.
> Errado. A junção interna (JOIN) retorna apenas produtos que têm correspondência na tabela fornecimento, ou seja,
> produtos que são fornecidos, não os que não são;
> A letra D está correta.
> Correto. A junção LEFT JOIN traz todos os produtos, mesmo sem correspondência na tabela fornecimento. O filtro
> WHERE fornecimento.id_fornecedor IS NULL seleciona apenas os que não têm fornecedor, ou seja, não são fornecidos
> por ninguém;
> 15. Linguagens de programação SQL
>
> A letra E está incorreta.
> Errado. A consulta com RIGHT JOIN retorna dados da tabela fornecimento, e como o foco é encontrar produtos sem
> fornecedores, esse tipo de junção não atende ao objetivo.

### Q52 · #62133559 · FGV Técnico Superior Especializado - Tecnologia da Informação (DPE RJ) 2018 · sem resposta ⚠️ fórmula

*Defensoria Pública do Estado do Rio de Janeiro* · p. 346

Considere a tabela FAMILIA descrita anteriormente e o comando SQL a seguir.
Os valores exibidos pela execução desse comando, na ordem, são:

- **A)** 
- **B)** 
- **C)** 
- **D)**  ✅
- **E)** 

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> O comando SQL apresentado realiza um agrupamento dos registros da tabela FAMILIA com base na coluna relação, e
> para cada grupo, soma o número 1 (ou seja, conta quantas linhas há por tipo de relação), mas com um detalhe
> 15. Linguagens de programação SQL
>
> importante: apenas os grupos com mais de um registro são considerados, conforme a cláusula HAVING COUNT(*) > 1.
> Inicialmente, a tabela tem sete registros, com os seguintes valores na coluna relação: pai (2 vezes), mãe (4 vezes), avo
> (1 vez). Aplicando o GROUP BY relação, temos três grupos distintos. A função SUM(1) é equivalente a contar o número
> de linhas por grupo, assim como o COUNT(*), portanto os resultados serão: pai → 2, mãe → 4 e avo → 1. Contudo, o
> HAVING COUNT(*) > 1 elimina o grupo avo, já que aparece apenas uma vez. Os grupos restantes são pai e mãe.
> Na cláusula ORDER BY 2 DESC, 1, a ordenação é feita primeiro pela segunda coluna do SELECT (SUM(1), ou seja, a
> quantidade), em ordem decrescente, e em caso de empate, pelo nome da relação em ordem alfabética. Com isso, a
> ordem dos resultados será: mãe → 4 e pai → 2. Assim, a execução do comando resultará em duas linhas, com os
> pares: mãe 4 pai 2. Dito isso, vamos analisar as alternativas:
> A letra A está incorreta.
> Errado. A soma apresentada não corresponde aos resultados do comando SQL, que filtra apenas relações com mais de
> uma ocorrência. Logo, a contagem não pode ser 4 para mãe e 2 para pai.
> A letra B está incorreta.
> Errado. A soma de 2 para mãe e 4 para pai não é compatível com o comando SQL, que exige que as relações tenham
> mais de uma ocorrência.
> A letra C está incorreta.
> Errado. A ordem apresentada não está de acordo com o comando SQL, que ordena os resultados pela soma em ordem
> decrescente, e não pela relação.
> A letra D está correta.
> Correto. O comando SQL agrupa as relações e conta as ocorrências, resultando em 4 para mãe e 2 para pai, que são
> as únicas relações com mais de uma ocorrência, apresentadas na ordem correta.
> A letra E está incorreta.
> Errado. A relação "avo" não aparece no resultado, pois o comando SQL filtra apenas relações com contagem maior
> que 1, e a soma apresentada não é válida.

## Remover, limpar, inserir e atualizar (6)

### Q19 · #4002111749 · FGV Analista - Desenvolvimento de Sistemas (MPU) 2025 · sem resposta

*Ministério Público da União* · p. 295

O analista João está analisando os dados de diversas fontes, carregando-os em um banco de dados relacional. Durante as
cargas, diversas tabelas foram criadas, e agora João precisa fazer uma limpeza no seu banco de dados.
Para remover uma tabela do banco de dados, João deve utilizar o comando:

- **A)** DROP; ✅
- **B)** ALTER;
- **C)** DELETE;
- **D)** UPDATE;
- **E)** TRUNCATE.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (a) Correto. O comando DROP é utilizado para remover tabelas e outros objetos de um banco de dados relacional,
> excluindo-os permanentemente e todos os dados contidos.
> (b) Errado. O comando ALTER é usado para modificar a estrutura de uma tabela existente, como adicionar ou remover
> colunas, mas não para removê-la.
> (c) Errado. O comando DELETE é utilizado para remover registros de uma tabela, mas não exclui a tabela em si.
> (d) Errado. O comando UPDATE é utilizado para modificar dados existentes em uma tabela, não para remover tabelas.
> (e) Errado. O comando TRUNCATE remove todos os registros de uma tabela, mas mantém a estrutura da tabela
> intacta, não a exclui.
> 15. Linguagens de programação SQL
>
> Gabarito: Letra A

### Q20 · #4002111760 · FGV Analista - Desenvolvimento de Sistemas (MPU) 2025 · sem resposta

*Ministério Público da União* · p. 296

Observe os registros incluídos na tabela Processo pelo seguinte script SQL:
Para consultar apenas os Processos (Processo) que possuem o termo “trabalhista” no campo descrição (descricao), deve-se
complementar a consulta com a cláusula WHERE e a seguinte condição:

- **A)** descricao = 'trabalhista';
- **B)** descricao ilike 'trabalhista'; ✅
- **C)** '_trabalhista_' != descricao;
- **D)** '%trabalhista%' IN descricao;
- **E)** POSITION('trabalhista' IN descricao);

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (a) Errado. A comparação descricao = 'trabalhista' exige correspondência exata e sensível a maiúsculas/minúsculas. O
> valor na tabela é 'Trabalhista', com "T" maiúsculo;
> (b) Correto. O operador ILIKE realiza comparação sem distinção entre maiúsculas e minúsculas e permite o uso de
> coringas com % ou _. Apesar de não usar %, ainda é válido para comparação direta e insensível a caixa;
> 15. Linguagens de programação SQL
>
> (c) Errado. A expressão '_trabalhista_' != descricao está incorreta em sintaxe e lógica para o objetivo de filtragem por
> conteúdo;
> (d) Errado. '%trabalhista%' IN descricao é inválido em SQL. O correto seria descricao LIKE '%trabalhista%' ou ILIKE
> para ignorar caixa;
> (e) Errado. POSITION(...) retorna um número (posição da substring) e não funciona diretamente como condição
> booleana sem comparação (ex: > 0).
> Gabarito: Letra B

### Q25 · #4001789063 · FGV Professor de Ensino Fundamental e Ensino Médio - Tecnologia da Informação (SEDUC SP) 2024 · sem resposta

*Secretaria de Estado de Educação de São Paulo* · p. 303

Em um Sistema de Gerenciamento de Banco de Dados Relacional (SGBDR), existem diferentes opções de comandos
Structured Query Language ou simplesmente SQL que podem ser utilizados para realizar as operações de cadastro, consulta e
exclusão de registros, as quais permitem a interação entre campos e tabelas. Tendo em vista que existem diversos comandos
relacionados às operações em questão, avalie se as afirmativas a seguir são verdadeiras (V) ou falsas (F).

(  ) O comando UPDATE é utilizado exclusivamente para inserir novos registros em uma tabela.

(  ) O comando SELECT é fundamental para consultar e extrair dados específicos de uma tabela, permitindo a realização de
diversas análises e relatórios.

(  ) O comando DELETE é utilizado para remover registros completos de uma tabela, sendo uma operação irreversível e que
deve ser realizada com cautela.

As afirmativas são, respectivamente,

- **A)** F – F – F.
- **B)** V – F – V.
- **C)** F – V – V. ✅
- **D)** V – V – F.
- **E)** V – V – V.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (F) O comando UPDATE é utilizado para atualizar registros existentes em uma tabela, não para inserir novos registros.
>   (V) O comando SELECT é essencial para consultar e extrair dados de tabelas, permitindo análises e relatórios
> variados.
> (V) O comando DELETE remove registros de uma tabela e essa operação é irreversível, exigindo cautela ao ser
> executada.
> Gabarito: Letra C
> 15. Linguagens de programação SQL

### Q26 · #4001628365 · FGV Técnico de Nível Superior - Analista de Sistemas Computacionais - Analista de Sistemas (TJ MS) 2024 · sem resposta

*Tribunal de Justiça do Estado de Mato Grosso do Sul* · p. 304

Observe as tabelas A e B, que possuem 10 e 12 registros, respectivamente:
Após executar diferentes tipos de junções entre essas tabelas, o  total de registros retornados em cada caso, sendo eles
INNER JOIN, RIGHT JOIN, FULL OUTER JOIN, CROSS JOIN e LEFT JOIN, é, respectivamente:

- **A)** 10, 12, 22, 120 e 10;
- **B)** 9, 10, 13, 120 e 10;
- **C)** 9, 12, 13, 120 e 10; ✅
- **D)** 9, 12, 22, 120 e 10;
- **E)** 9, 12, 13, 22 e 10.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> Vamos ás Soluções das Alternativas
> A letra A está incorreta.
> Errado. O resultado do FULL OUTER JOIN não é 22, mas 13, pois inclui os 9 IDs coincidentes e 4 não coincidentes
> das duas tabelas;
> A letra B está incorreta.
> Errado. O RIGHT JOIN retorna todos os 12 registros da Tabela B, mas o FULL OUTER JOIN retorna 13 registros, não
> 10;
> A letra C está correta.
> Correto. O INNER JOIN retorna 9 registros, o RIGHT JOIN retorna 12, o FULL OUTER JOIN retorna 13, o CROSS
> JOIN retorna 120 e o LEFT JOIN retorna 10, conforme o relacionamento entre os IDs;
> A letra D está incorreta.
> Errado. O valor 22 para FULL OUTER JOIN é incorreto, pois duplicaria registros, o que não ocorre nesse tipo de
> junção;
> A letra E está incorreta.
> Errado. O CROSS JOIN retorna 120 registros, não 22, pois combina todos os registros das duas tabelas.

### Q39 · #4001424658 · FGV Analista Judiciário - Área Administrativa - Especialidade Análise de Sistemas (TJ SE) 2023 · sem resposta

*Tribunal de Justiça do Estado de Sergipe* · p. 327

Considere uma tabela relacional TAB, com colunas A e B. A coluna A constitui a chave primária de TAB. A instância de TAB
contém 100 linhas, e em todas as linhas o valor da coluna B é 10.
Nesse contexto, analise o comando SQL a seguir.
Além da linha de títulos, o número de linhas produzidas pelo comando acima é:

- **A)** 0;
- **B)** 1; ✅
- **C)** 98;
- **D)** 99;
- **E)** 100.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> 15. Linguagens de programação SQL
>
> (a) Errado. O comando SQL busca linhas onde não existem outras com o mesmo valor de B e um valor de A menor.
> Como todas as linhas têm B = 10, a condição será verdadeira apenas para a linha com o maior A.
> (b) Correto. Apenas a linha com o maior valor de A satisfaz a condição, pois não existem outras linhas com B = 10 e A
> maior. Portanto, apenas uma linha será retornada.
> (c) Errado. O retorno não pode ser 98, pois apenas a linha com o maior A atende à condição de não existir outra linha
> com o mesmo B e A menor.
> (d) Errado. O retorno não pode ser 99, pois isso implicaria que haveria 99 linhas que não têm outra linha com o
> mesmo B e A menor, o que não é o caso.
> (e) Errado. O retorno não pode ser 100, pois todas as linhas têm o mesmo valor de B e apenas a linha com o maior A
> satisfaz a condição do comando SQL.
> Gabarito: Letra B

### Q49 · #4000838628 · FGV Auditor Técnico de Controle Externo - Auditoria de Tecnologia da Informação (TCE AM) 2021 · sem resposta

*Tribunal de Contas do Estado do Amazonas* · p. 338

Considere uma tabela de banco de dados T cuja instância é exibida a seguir.
Considerando-se a instância da tabela T (descrita anteriormente), analise o comando SQL abaixo.
delete from T where b + d = c
15. Linguagens de programação SQL

O número de registros da tabela T afetados pela execução desse comando é:

- **A)** zero;
- **B)** um; ✅
- **C)** dois;
- **D)** três;
- **E)** quatro.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> O comando SQL apresentado realiza uma operação de exclusão (DELETE) na tabela T, removendo todas as linhas que
> satisfaçam a condição b + d = c. Para determinar quantos registros serão afetados, precisamos analisar linha por linha
> da tabela e verificar se a soma dos valores nas colunas B e D é igual ao valor da coluna C. Vamos avaliar cada linha da
> tabela:
> Linha 1:
> B = 2, D = 1 → B + D = 3
> C = 3 → 3 = 3 → Condição satisfeita
> Linha 2:
> B = 3, D = 2 → B + D = 5
> C = 8 → 5 ≠ 8 → Condição não satisfeita
> Linha 3:
> B = 2, D = 3 → B + D = 5
> C = 9 → 5 ≠ 9 → Condição não satisfeita
> Linha 4:
> B = 5, D = 4 → B + D = 9
> C = 4 → 9 ≠ 4 → Condição não satisfeita
> Agora vamos analisar cada alternativa:
> A letra A está incorreta.
> Errado. O comando SQL pode afetar registros, mas a afirmação de que o número de registros afetados é zero não é
> correta, pois há uma condição que pode ser satisfeita.
> A letra B está correta.
> Correto. O comando SQL "delete from T where b + d = c" indica que um registro atende à condição, resultando na
> exclusão de um único registro da tabela T.
> A letra C está incorreta.
> 15. Linguagens de programação SQL
>
> Errado. A afirmação de que dois registros são afetados não se sustenta, pois a condição especificada no comando SQL
> não indica que mais de um registro atenda à condição.
> A letra D está incorreta.
> Errado. A possibilidade de três registros serem afetados é improvável, já que a condição "b + d = c" deve ser atendida
> por um número específico de registros, que neste caso é um.
> A letra E está incorreta.
> Errado. A afirmação de que quatro registros são afetados é incorreta, pois a condição do comando SQL não sugere
> que tantos registros possam ser excluídos simultaneamente.

## Visão (View), Triggers, Índices (6)

### Q28 · #4002111756 · FGV Analista - Desenvolvimento de Sistemas (MPU) 2025 · sem resposta

*Ministério Público da União* · p. 307

No processo de realizar análises nos dados armazenados em um banco de dados relacional, o perito Charles está
implementando diversas consultas SQL. Ele precisa acessar o resultado dessas consultas diversas vezes, como se fosse uma
tabela, em um ciclo de refinamento analítico contínuo.
Em um banco de dados relacional, para criar uma tabela virtual que represente o resultado de uma consulta SQL, Charles
deve implementar um(a):

- **A)** VIEW; ✅
- **B)** TRIGGER;
- **C)** DOMAIN;
- **D)** SEQUENCE;
- **E)** FUNCTION.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (a) Correto. A VIEW é uma tabela virtual que representa o resultado de uma consulta SQL, permitindo que Charles
> acesse os dados de forma simplificada e reutilizável em suas análises.
> (b) Errado. TRIGGER é um mecanismo que executa ações automáticas em resposta a eventos em uma tabela, não cria
> tabelas virtuais.
> (c) Errado. DOMAIN define um tipo de dado personalizado, mas não é utilizado para criar tabelas virtuais a partir de
> consultas.
> 15. Linguagens de programação SQL
>
> (d) Errado. SEQUENCE é um objeto que gera números sequenciais, usado principalmente para chaves primárias, não
> para representar resultados de consultas.
> (e) Errado. FUNCTION é um bloco de código que pode retornar um valor, mas não cria uma tabela virtual como a
> VIEW.
> Gabarito: Letra A

### Q29 · #4002111744 · FGV Analista - Desenvolvimento de Sistemas (MPU) 2025 · sem resposta

*Ministério Público da União* · p. 308

A álgebra relacional é uma linguagem de consulta formal, composta por diversas operações sobre conjuntos de dados, que
fornece uma base teórica sólida para a otimização de consultas SQL em bancos de dados relacionais.
A operação “seleção” da álgebra relacional é realizada pela cláusula SQL:

- **A)** WHERE ✅
- **B)** SELECT
- **C)** EXISTS
- **D)** LIMIT
- **E)** HAVING

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (a) Correto. A cláusula SQL "WHERE" é utilizada para filtrar registros que atendem a uma condição específica,
> correspondendo à operação de "seleção" da álgebra relacional, que extrai linhas de uma tabela com base em critérios
> definidos;
> (b) Errado. A cláusula "SELECT" é usada para especificar quais colunas devem ser retornadas na consulta, não para
> filtrar registros, portanto não representa a operação de seleção da álgebra relacional;
> (c) Errado. "EXISTS" é uma condição que verifica a existência de linhas em uma subconsulta, mas não é uma operação
> de seleção em si, não correspondendo à definição da operação de seleção da álgebra relacional;
> 15. Linguagens de programação SQL
>
> (d) Errado. A cláusula "LIMIT" é utilizada para restringir o número de registros retornados por uma consulta, não se
> relacionando com a operação de seleção da álgebra relacional;
> (e) Errado. "HAVING" é utilizada para filtrar resultados de grupos após a aplicação de funções de agregação, não
> sendo equivalente à operação de seleção da álgebra relacional.
> Gabarito: Letra A

### Q34 · #4001335512 · FGV Analista Tributário da Receita Federal do Brasil (RFB) 2023 · sem resposta

*Receita Federal do Brasil* · p. 321

Considere um banco de dados relacional em que as operações de insert e update efetuadas numa certa tabela devem
ser monitoradas e anotadas, como subsídio aos procedimentos de auditoria da empresa. Essa tabela é utilizada por uma série
de aplicações, em diferentes tipos de transações, e iniciadas por um número considerável de usuários.

Nesse cenário, assinale o mecanismo mais adequado para a implementação desse monitoramento.

- **A)** Cursores.
- **B)** Stored procedures.
- **C)** Triggers. ✅
- **D)** Utilitários de exportação de dados.
- **E)** Views.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> 15. Linguagens de programação SQL
>
> Comentários:
> (a) Errado. Cursores são utilizados para manipular conjuntos de registros, mas não são adequados para monitoramento
> automático de alterações em tabelas.
> (b) Errado. Stored procedures são blocos de código que podem ser executados, mas não monitoram automaticamente
> as operações de insert e update sem uma chamada explícita.
> (c) Correto. Triggers são mecanismos que permitem executar automaticamente uma ação em resposta a eventos de
> manipulação de dados, como insert e update, sendo ideais para auditoria em tabelas.
> (d) Errado. Utilitários de exportação de dados são usados para transferir dados, mas não servem para monitorar
> alterações em tempo real.
> (e) Errado. Views são representações virtuais de dados e não têm a capacidade de monitorar ou registrar alterações em
> uma tabela.
> Gabarito: Letra C

### Q35 · #4001424102 · FGV Analista Judiciário - Área Administrativa - Especialidade: Análise de Sistemas - Banco de Dados (TJ SE) 2023 · sem resposta

*Tribunal de Justiça do Estado de Sergipe* · p. 322

Considere as tabelas T1 e T2, exibidas abaixo com suas respectivas instâncias.
Analise o comando a seguir quando aplicado à tabela T1, anteriormente descrita.
O efeito desse comando sobre a tabela T1 é:

- **A)** nulo, pois nenhuma linha é removida;
- **B)** a remoção da primeira e da segunda linhas, somente;
- **C)** a remoção da primeira e da terceira linhas, somente;
- **D)** a remoção da segunda e da terceira linhas, somente;
- **E)** a remoção de todas as linhas. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (a) Errado. O comando não é nulo, pois ele busca remover linhas que atendem à condição especificada, que é válida
> para todas as linhas da tabela.
> (b) Errado. A remoção não se limita à primeira e à segunda linhas, pois a condição abrange todas as linhas que estão
> dentro do intervalo definido.
> (c) Errado. Assim como na alternativa anterior, a condição não se restringe a apenas duas linhas, mas sim a todas que
> atendem aos critérios de mínimo e máximo.
> (d) Errado. A condição do comando não se aplica apenas à segunda e à terceira linhas, mas sim a todas as linhas que
> estão dentro do intervalo determinado.
> (e) Correto. O comando remove todas as linhas da tabela T1, pois a condição abrange todos os valores de A que estão
> entre o mínimo e o máximo, resultando na exclusão total.
> Gabarito: Letra E

### Q40 · #4001469321 · FGV Agente da Fiscalização - TI (TCE SP) 2023 · sem resposta

*Tribunal de Contas do Estado de São Paulo* · p. 328

Views, em bancos de dados relacionais, configuram um importante mecanismo para flexibilizar o acesso aos dados
armazenados. Em alguns casos, são ditas atualizáveis, pois podem ser utilizadas como alvo de comandos SQL como insert,
update, delete.
Uma característica que não impede uma view de ser atualizável é:

- **A)** a clásula group by;
- **B)** a cláusula distinct;
- **C)** a cláusula order by; ✅
- **D)** a presença do operador algébrico union;
- **E)** a inexistência de uma fonte de registros atualizáveis na cláusula from.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> Vamos ás Soluções das Alternativas
> A letra A está incorreta.
> Errado. A cláusula group by agrupa resultados e, geralmente, não permite atualizações diretas, pois a agregação pode
> dificultar a identificação de registros específicos para atualização.
> A letra B está incorreta.
> Errado. A cláusula distinct remove duplicatas, o que pode inviabilizar a atualização, pois não é possível determinar
> qual registro deve ser atualizado em um conjunto de resultados distintos.
> A letra C está correta.
> 15. Linguagens de programação SQL
>
> Correto. A cláusula order by apenas organiza a saída dos dados e não interfere na capacidade de atualização da view,
> permitindo que ela permaneça atualizável.
> A letra D está incorreta.
> Errado. A presença do operador algébrico union pode criar uma view que combina resultados de diferentes tabelas,
> mas isso pode complicar a atualização, dependendo da estrutura dos dados.
> A letra E está incorreta.
> Errado. A inexistência de uma fonte de registros atualizáveis na cláusula from impede a atualização da view, pois não
> haveria registros para modificar.

### Q41 · #4001245738 · FGV Analista Judiciário - Área Administrativa - Tecnologia da Informação (Poder Judiciário da União) 2022 · sem resposta

*Tribunal Regional do Trabalho do Maranhão (16ª Região)* · p. 329

ATENÇÂO: Na próxima questão, considere o esquema relacional de um banco de dados numa instalação SQL Server na qual
os nulos são tratados como valores desconhecidos (unknow).
Para todos os efeitos, suponha que o número de linhas em cada tabela é diferente de zero.
Assinale a afirmativa correta a respeito do esquema relacional apresentado.

- **A)** a tabela X admite linhas duplicadas.
- **B)** a tabela X não pode ter mais linhas que a tabela Y.
- **C)** a tabela Y admite linhas duplicadas.
- **D)** a tabela Y não pode ter mais linhas que a tabela X. ✅
- **E)** as tabelas X e Y não podem ter o mesmo número de linhas.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> Vamos ás Soluções das Alternativas
> A letra A está incorreta.
> Errado. Tabelas em um esquema relacional não permitem linhas duplicadas, pois cada linha deve ser única, geralmente
> identificada por uma chave primária.
> 15. Linguagens de programação SQL
>
> A letra B está incorreta.
> Errado. Não há restrição no número de linhas que uma tabela pode ter em relação a outra, a menos que
> explicitamente definido por regras de integridade referencial.
> A letra C está incorreta.
> Errado. Assim como a tabela X, a tabela Y também não admite linhas duplicadas, pois isso violaria as regras do modelo
> relacional.
> A letra D está correta.
> Correto. A tabela Y não pode ter mais linhas que a tabela X, pois isso pode ser uma imposição de integridade
> referencial, onde Y depende de X.
> A letra E está incorreta.
> Errado. Não há restrição que impeça que as tabelas X e Y tenham o mesmo número de linhas, pois isso depende do
> contexto e das operações realizadas.

## Álgebra Relacional (2)

### Q30 · #4002154199 · FGV Técnico da Defensoria Pública - Técnico em Informática - Classe A (DPE RO) 2025 · sem resposta

*Defensoria Pública do Estado de Rondônia* · p. 309

Considere o seguinte esquema de banco de dados relacional:
Nesse contexto, a aridade da tabela

- **A)** tb_armazem é igual a 3 (três), que é o número de atributos que essa relação possui. ✅
- **B)** tb_armazem é igual a zero, pois não há especificação de índices na descrição da tabela.
- **C)** tb_produto é igual a 1 (um), dado que possui apenas uma chave primária.
- **D)** tb_produto é igual a 1 (um), por conta da integridade referencial explicitada.
- **E)** tb_produto é igual a 5 (cinco), o total de elementos estruturais de seu esquema.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Vamos ás Soluções das Alternativas
> A letra A está correta.
> Correto. A aridade de uma tabela é o número de atributos que ela possui. A tabela tb_armazem possui três atributos:
> cod_a, localizacao e ramal, portanto, sua aridade é 3.
> A letra B está incorreta.
> Errado. A aridade de uma tabela não depende da presença de índices, mas sim do número de atributos definidos na
> tabela.
> A letra C está incorreta.
> Errado. A aridade de tb_produto é 4, pois possui 4 atributos: cod_p, descricao, val_unit e local_armazenagem, não
> apenas um.
> A letra D está incorreta.
> Errado. A integridade referencial não determina a aridade da tabela. A aridade de tb_produto é 4, não 1.
> A letra E está incorreta.
> Errado. A tabela tb_produto possui 4 atributos, não 5. O total de elementos estruturais é o número de atributos, que é
> 4.

### Q31 · #4001580962 · FGV Analista Legislativo - Desenvolvimento de Sistemas (ALEP) 2024 · sem resposta

*Assembleia Legislativa do Estado do Paraná* · p. 310

Considere o esquema relacional a seguir, implementado em SQL.
15. Linguagens de programação SQL

A saída gerada pela consulta:
select r.nome from recurso r left join alocacao a on a.id_recurso=r.id where a.id_projeto is null
apresenta o nome dos recursos

- **A)** alocados a nenhum projeto. ✅
- **B)** designados a projetos com verba alocada.
- **C)** distribuídos à esquerda de projetos.
- **D)** reservados a projetos com identificação nula.
- **E)** vinculados a projetos sem nomes cadastrados.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> 15. Linguagens de programação SQL
>
> (a) Correto. A consulta SQL retorna os nomes dos recursos que não estão alocados a nenhum projeto, pois utiliza um
> LEFT JOIN e filtra onde a.id_projeto é nulo, indicando ausência de alocação.
> (b) Errado. A consulta não retorna recursos designados a projetos com verba alocada, mas sim aqueles que não estão
> alocados a nenhum projeto.
> (c) Errado. A expressão "distribuídos à esquerda de projetos" não reflete o resultado da consulta, que busca recursos
> sem alocação em projetos.
> (d) Errado. A consulta não se refere a projetos com identificação nula, mas sim a recursos que não estão alocados a
> nenhum projeto.
> (e) Errado. A consulta não menciona projetos sem nomes cadastrados, mas sim recursos que não estão alocados a
> nenhum projeto.
> Gabarito: Letra A

## Mapa de headings

Lido pelo simulado-banco, banco-questoes e bloco-banco (coluna Ref. TEC = #id da questão).

| # | Heading | Ref. TEC | Como |
| --- | --- | --- | --- |
| 1 | [[P2 - Fluência de Dados BD#NULL e lógica de três valores]] | #4001336427 | curadoria |
| 2 | [[P2 - Fluência de Dados BD#- Sublinguagens SQL (DDL, DML, DQL, DCL e DTL)]] | #4001946724 | curadoria |
| 3 | [[P2 - Fluência de Dados BD#CREATE TABLE, tipos e restrições]] | #4001851015 | página |
| 4 | [[P2 - Fluência de Dados BD#CREATE TABLE, tipos e restrições]] | #4001427985 | página |
| 5 | [[P2 - Fluência de Dados BD#CREATE TABLE, tipos e restrições]] | #4001788715 | página |
| 6 | [[P2 - Fluência de Dados BD#CREATE TABLE, tipos e restrições]] | #4001725062 | página |
| 7 | [[P2 - Fluência de Dados BD#- Sublinguagens SQL (DDL, DML, DQL, DCL e DTL)]] | #4001678677 | página |
| 8 | [[P2 - Fluência de Dados BD#Consultas (SELECT)]] | #4002678671 | página |
| 9 | [[P2 - Fluência de Dados BD#SQL: consulta, agregação, junção]] | #4001042026 | página |
| 10 | [[P2 - Fluência de Dados BD#NULL e lógica de três valores]] | #4001685497 | página |
| 11 | [[P2 - Fluência de Dados BD#Subconsultas: IN, EXISTS e anti-junção]] | #4000838622 | página |
| 12 | [[P2 - Fluência de Dados BD#SQL: consulta, agregação, junção]] | #4001626754 | página |
| 13 | [[P2 - Fluência de Dados BD#- Sublinguagens SQL (DDL, DML, DQL, DCL e DTL)]] | #4001328563 | página |
| 15 | [[P2 - Fluência de Dados BD#Consultas (SELECT)]] | #4001945303 | página |
| 16 | [[P2 - Fluência de Dados BD#Consultas (SELECT)]] | #4001926787 | página |
| 17 | [[P2 - Fluência de Dados BD#Consultas (SELECT)]] | #4001926494 | página |
| 18 | [[P2 - Fluência de Dados BD#SQL: consulta, agregação, junção]] | #4002131459 | página |
| 19 | [[P2 - Fluência de Dados BD#Remover, limpar, inserir e atualizar]] | #4002111749 | página |
| 20 | [[P2 - Fluência de Dados BD#Remover, limpar, inserir e atualizar]] | #4002111760 | página |
| 21 | [[P2 - Fluência de Dados BD#Consultas (SELECT)]] | #4002270982 | página |
| 22 | [[P2 - Fluência de Dados BD#- Sublinguagens SQL (DDL, DML, DQL, DCL e DTL)]] | #4002272926 | página |
| 23 | [[P2 - Fluência de Dados BD#Subconsultas: IN, EXISTS e anti-junção]] | #4001945110 | página |
| 25 | [[P2 - Fluência de Dados BD#Remover, limpar, inserir e atualizar]] | #4001789063 | página |
| 26 | [[P2 - Fluência de Dados BD#Remover, limpar, inserir e atualizar]] | #4001628365 | página |
| 27 | [[P2 - Fluência de Dados BD#Consultas (SELECT)]] | #4002009586 | página |
| 28 | [[P2 - Fluência de Dados BD#- Visão (View), Triggers, Índices]] | #4002111756 | página |
| 29 | [[P2 - Fluência de Dados BD#- Visão (View), Triggers, Índices]] | #4002111744 | página |
| 30 | [[P2 - Fluência de Dados BD#- Álgebra Relacional]] | #4002154199 | página |
| 31 | [[P2 - Fluência de Dados BD#- Álgebra Relacional]] | #4001580962 | página |
| 33 | [[P2 - Fluência de Dados BD#- Sublinguagens SQL (DDL, DML, DQL, DCL e DTL)]] | #4001584927 | página |
| 34 | [[P2 - Fluência de Dados BD#- Visão (View), Triggers, Índices]] | #4001335512 | página |
| 35 | [[P2 - Fluência de Dados BD#- Visão (View), Triggers, Índices]] | #4001424102 | página |
| 36 | [[P2 - Fluência de Dados BD#CREATE TABLE, tipos e restrições]] | #4001367663 | página |
| 37 | [[P2 - Fluência de Dados BD#CREATE TABLE, tipos e restrições]] | #4001424590 | página |
| 38 | [[P2 - Fluência de Dados BD#CREATE TABLE, tipos e restrições]] | #4001335516 | página |
| 39 | [[P2 - Fluência de Dados BD#Remover, limpar, inserir e atualizar]] | #4001424658 | página |
| 40 | [[P2 - Fluência de Dados BD#- Visão (View), Triggers, Índices]] | #4001469321 | página |
| 41 | [[P2 - Fluência de Dados BD#- Visão (View), Triggers, Índices]] | #4001245738 | página |
| 42 | [[P2 - Fluência de Dados BD#CREATE TABLE, tipos e restrições]] | #4001224836 | página |
| 43 | [[P2 - Fluência de Dados BD#CREATE TABLE, tipos e restrições]] | #4001238690 | página |
| 44 | [[P2 - Fluência de Dados BD#CREATE TABLE, tipos e restrições]] | #4001222061 | página |
| 45 | [[P2 - Fluência de Dados BD#CREATE TABLE, tipos e restrições]] | #4000918117 | página |
| 46 | [[P2 - Fluência de Dados BD#NULL e lógica de três valores]] | #4000918115 | página |
| 47 | [[P2 - Fluência de Dados BD#CREATE TABLE, tipos e restrições]] | #4000918113 | página |
| 48 | [[P2 - Fluência de Dados BD#CREATE TABLE, tipos e restrições]] | #4002131461 | página |
| 49 | [[P2 - Fluência de Dados BD#Remover, limpar, inserir e atualizar]] | #4000838628 | página |
| 50 | [[P2 - Fluência de Dados BD#SQL: consulta, agregação, junção]] | #4000838616 | página |
| 51 | [[P2 - Fluência de Dados BD#Subconsultas: IN, EXISTS e anti-junção]] | #4000763043 | página |
| 53 | [[P2 - Fluência de Dados BD#SQL: consulta, agregação, junção]] | #62133519 | página |
| 54 | [[P2 - Fluência de Dados BD#SQL: consulta, agregação, junção]] | #2192072431 | página |
| 55 | [[P2 - Fluência de Dados BD#Subconsultas: IN, EXISTS e anti-junção]] | #189373683 | página |
| 56 | [[P2 - Fluência de Dados BD#Subconsultas: IN, EXISTS e anti-junção]] | #189319124 | página |
| 57 | [[P2 - Fluência de Dados BD#SQL: consulta, agregação, junção]] | #188460864 | página |
| 58 | [[P2 - Fluência de Dados BD#Subconsultas: IN, EXISTS e anti-junção]] | #62064767 | página |
| 59 | [[P2 - Fluência de Dados BD#Consultas (SELECT)]] | #62064716 | página |
| 60 | [[P2 - Fluência de Dados BD#Consultas (SELECT)]] | #62064683 | página |
