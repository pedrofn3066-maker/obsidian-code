### Q1

> [!question]- Q1 · Banco de Dados · FCC 2026 (ISS Manaus, AFTM) — SELECT, WHERE e ORDER BY
> Uma Secretaria mantém a tabela PROCESSO para acompanhar solicitações administrativas. Para elaborar um relatório, devem ser exibidos o número e a data dos processos da categoria RECURSO que estejam com situação PENDENTE e tenham sido protocolados a partir de 1º de janeiro de 2026, apresentando os registros do mais recente para o mais antigo.
> Observe a consulta SQL, a ser executada em condições ideais:
> ```sql
> SELECT numero, data_protocolo
> FROM PROCESSO
> __I__ tipo = 'RECURSO'
>     AND situacao = 'PENDENTE'
>     __II__ data_protocolo >= DATE '2026-01-01'
> __III__ data_protocolo DESC;
> ```
> Considerando construções genéricas da linguagem SQL e os requisitos do relatório, as lacunas I, II e III são preenchidas, correta e respectivamente, por:
>
> (A) GROUP BY; AND; HAVING
> (B) HAVING; AND; ORDER BY
> (C) GROUP BY; HAVING; ORDER BY
> (D) WHERE; HAVING; GROUP BY
> (E) <mark style="background:#affad1">WHERE; AND; ORDER BY</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > Filtro de linhas é **WHERE**; a 2ª condição soma-se com **AND**; do mais recente para o mais antigo é **ORDER BY** … DESC. HAVING filtra grupos e GROUP BY agrupa, e nada disso foi pedido.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#Consultas (SELECT)]] — marcado (callout `Prova anterior`)
> > **Fonte:** resolução própria · cofre `MATERIAS/P2 - Fluência de Dados BD.md:1091` · gab. preliminar (FCC, 03/11/2026) · enunciado e alternativas transcritos da imagem

### Q2

> [!question]- Q2 · Banco de Dados · FCC 2026 (ISS Manaus, AFTM) — Para que serve o SGBD
> No contexto do uso e da manipulação de dados, a adoção de um Sistema Gerenciador de Banco de Dados (SGBD) contribui para enfrentar problemas relacionados à
>
> (A) consolidação das informações em um esquema comum, à serialização das operações que modificam os mesmos registros e à atribuição às aplicações da validação das restrições associadas ao domínio dos dados.
> (B) centralização física dos registros em uma estrutura de armazenamento, à ordenação das operações concorrentes pela sequência de chegada e à validação das regras de domínio pelas aplicações responsáveis pelas atualizações.
> (C) <mark style="background:#affad1">redução da redundância dos dados, à coordenação das transações concorrentes e à aplicação consistente de restrições de integridade sobre as operações realizadas no banco de dados.</mark>
> (D) disponibilização compartilhada dos arquivos entre as aplicações, à sincronização periódica das alterações concorrentes e à aplicação de procedimentos de recuperação para corrigir divergências após a consolidação dos registros.
> (E) manutenção de representações independentes dos dados para cada aplicação, ao controle das transações sobre cada representação e à reconciliação dos valores divergentes durante a consulta conjunta das informações.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > O SGBD reduz a redundância, controla a concorrência das transações e aplica as restrições de integridade de forma centralizada. As erradas devolvem a validação às aplicações (A, B) ou mantêm cópias independentes (D, E).
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados BD.md:100` · gab. preliminar (FCC, 03/11/2026)

### Q3

> [!question]- Q3 · Banco de Dados · FCC 2026 (ISS Manaus, AFTM) — DDL: tipos e restrições
> Um órgão público está estruturando um banco de dados relacional para registrar departamentos e seus respectivos funcionários. Cada funcionário possui um identificador numérico, nome com tamanho variável, data de admissão, salário positivo e deve estar associado a um departamento previamente cadastrado. O modelo lógico definido para a implementação é:
> ```sql
> DEPARTAMENTO (id_departamento, nome)
> FUNCIONARIO (id_funcionario, nome, data_admissao, salario, id_departamento → DEPARTAMENTO)
> ```
> Considere o trecho de DDL SQL para criação da tabela FUNCIONARIO:
> ```sql
> CREATE TABLE FUNCIONARIO (
>     id_funcionario    __I__ __II__,
>     nome              __III__ NOT NULL,
>     data_admissao     DATE NOT NULL,
>     salario           DECIMAL(10,2) NOT NULL,
>     id_departamento   INTEGER NOT NULL,
>     __IV__ (salario > 0),
>     __V__ (id_departamento)
>         REFERENCES DEPARTAMENTO(id_departamento)
> );
> ```
> Considerando o modelo lógico apresentado e construções genéricas da linguagem SQL, as lacunas I, II, III, IV e V são preenchidas, correta e respectivamente, por:
>
> (A) INTEGER; PRIMARY KEY; VARCHAR(100); CHECK; REFERENCES.
> (B) <mark style="background:#affad1">INTEGER; PRIMARY KEY; VARCHAR(100); CHECK; FOREIGN KEY.</mark>
> (C) INTEGER; UNIQUE; VARCHAR(100); CHECK; FOREIGN KEY.
> (D) INTEGER; PRIMARY KEY; CHAR(100); CHECK; FOREIGN KEY.
> (E) INTEGER; PRIMARY KEY; VARCHAR(100); CONSTRAINT; FOREIGN KEY.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > id inteiro → INTEGER; chave → PRIMARY KEY; nome variável → VARCHAR(100); salário positivo → CHECK; vínculo ao departamento → FOREIGN KEY … REFERENCES. **(A)** põe REFERENCES no lugar de FOREIGN KEY; **(C)** UNIQUE não é chave primária; **(D)** CHAR é de tamanho fixo; **(E)** CONSTRAINT sozinho não é a restrição.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#CREATE TABLE, tipos e restrições]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados BD.md:995` · gab. preliminar (FCC, 03/11/2026) · enunciado e alternativas transcritos da imagem

### Q4

> [!question]- Q4 · Banco de Dados · FCC 2026 (ISS Manaus, AFTM) — Esquema compatível com a consulta
> Uma Secretaria utiliza um banco de dados relacional para acompanhar processos administrativos distribuídos entre seus departamentos. Durante a manutenção do sistema, a equipe recuperou uma consulta SQL utilizada para produzir um relatório, mas a documentação do modelo lógico não estava disponível.
> Considere a consulta SQL, executada em condições ideais:
> ```sql
> SELECT d.nome, COUNT(p.id_processo) AS quantidade
> FROM DEPARTAMENTO d
> JOIN PROCESSO p
>      ON p.id_departamento = d.id_departamento
> WHERE p.situacao = 'PENDENTE'
> GROUP BY d.id_departamento, d.nome
> ORDER BY quantidade DESC;
> ```
> A partir da estrutura e das operações realizadas pela consulta, o conjunto de tabelas que representa adequadamente o esquema relacional compatível com sua execução é
>
> (A) `DEPARTAMENTO(id_departamento PK, nome, situacao)` · `PROCESSO(id_processo PK, id_departamento FK → DEPARTAMENTO)`
> (B) `DEPARTAMENTO(id_departamento PK, nome, id_processo FK)` · `PROCESSO(id_processo PK, situacao)`
> (C) `DEPARTAMENTO(id_departamento PK, nome)` · `PROCESSO(id_processo PK, situacao)` · `DEPARTAMENTO_PROCESSO(id_departamento PK/FK, id_processo PK/FK)`
> (D) <mark style="background:#affad1">`DEPARTAMENTO(id_departamento PK, nome)` · `PROCESSO(id_processo PK, situacao, id_departamento FK → DEPARTAMENTO)`</mark>
> (E) `DEPARTAMENTO(id_departamento PK, nome)` · `PROCESSO(id_processo PK, situacao)` · `SITUACAO(id_situacao PK, descricao, id_processo FK → PROCESSO)`
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > A consulta junta PROCESSO a DEPARTAMENTO por p.id_departamento e filtra p.situacao: os dois atributos estão em PROCESSO, e a chave estrangeira fica do lado N (1:N). **(A)** põe situacao em DEPARTAMENTO; **(B)** põe a FK do lado errado; **(C)** cria tabela N:N que a consulta não usa; **(E)** tira situacao de PROCESSO.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#- Modelagem e Mapeamento ER-relacional]] — marcado (callout `Prova anterior`)
> > **Fonte:** resolução própria · cofre `MATERIAS/P2 - Fluência de Dados BD.md:582` · gab. preliminar (FCC, 03/11/2026) · enunciado e alternativas transcritos da imagem

### Q5

> [!question]- Q5 · Banco de Dados · FCC 2026 (ISS Manaus, AFTM) — Tabela associativa N:N
> Funcionários de uma Secretaria mantêm, em um banco de dados relacional, o cadastro dos funcionários e dos projetos em que atuam. O modelo conceitual é apresentado a seguir:
> *(diagrama: FUNCIONARIO (id_funcionario, nome) —N— PARTICIPA (data_inicio, horas_semanais) —N— PROJETO (id_projeto, nome))*
> Na transformação desse modelo para o modelo relacional, considerando construções genéricas da linguagem SQL, o *script* adequado para criar a tabela associativa é CREATE TABLE
>
> (A) <mark style="background:#affad1">`PARTICIPACAO(id_funcionario INTEGER, id_projeto INTEGER, data_inicio DATE, horas_semanais DECIMAL(4,1), PRIMARY KEY(id_funcionario,id_projeto), FOREIGN KEY(id_funcionario) REFERENCES FUNCIONARIO(id_funcionario), FOREIGN KEY(id_projeto) REFERENCES PROJETO(id_projeto))`</mark>
> (B) `PARTICIPACAO(id_funcionario INTEGER PRIMARY KEY, id_projeto INTEGER PRIMARY KEY, data_inicio DATE, horas_semanais DECIMAL(4,1), FOREIGN KEY(id_funcionario) REFERENCES FUNCIONARIO(id_funcionario), FOREIGN KEY(id_projeto) REFERENCES PROJETO(id_projeto))`
> (C) `PARTICIPACAO(id_funcionario INTEGER, id_projeto INTEGER, data_inicio DATE, horas_semanais DECIMAL(4,1), PRIMARY KEY(id_funcionario,id_projeto), FOREIGN KEY(id_funcionario,id_projeto) REFERENCES FUNCIONARIO(id_funcionario))`
> (D) `PARTICIPACAO(id_funcionario INTEGER, id_projeto INTEGER, data_inicio DATE, horas_semanais DECIMAL(4,1), PRIMARY KEY(id_funcionario), FOREIGN KEY(id_funcionario) REFERENCES FUNCIONARIO(id_funcionario), FOREIGN KEY(id_projeto) REFERENCES PROJETO(id_projeto))`
> (E) `PARTICIPACAO(id_funcionario INTEGER, id_projeto INTEGER, data_inicio DATE, horas_semanais DECIMAL(4,1), UNIQUE(id_funcionario,id_projeto), FOREIGN KEY(id_funcionario) REFERENCES FUNCIONARIO(id_funcionario), FOREIGN KEY(id_projeto) REFERENCES PROJETO(id_projeto))`
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > Relacionamento N:N vira tabela própria com **PK composta** (id_funcionario, id_projeto), duas FKs e os atributos do relacionamento. **(B)** declara duas PRIMARY KEY; **(C)** faz FK composta para FUNCIONARIO; **(D)** a PK só em id_funcionario impede o funcionário em dois projetos; **(E)** UNIQUE não é chave primária.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#- Modelagem e Mapeamento ER-relacional]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados BD.md:583` · gab. preliminar (FCC, 03/11/2026) · enunciado e alternativas transcritos da imagem

### Q6

> [!question]- Q6 · Banco de Dados · FCC 2026 (ISS Manaus, AFTM) — LEFT JOIN em cadeia e AVG
> Uma área de controle financeiro mantém dados sobre unidades administrativas, empenhos e pagamentos. Para acompanhar o comportamento das despesas, foi solicitada uma consulta que apresente, para cada unidade, a média dos valores efetivamente pagos, mantendo no resultado também as unidades que ainda não possuem pagamentos registrados.
> Considere as tabelas persistidas em um banco de dados relacional, em condições ideais:
> ```sql
> UNIDADE(id_unidade PK, nome)
> EMPENHO(id_empenho PK, id_unidade FK → UNIDADE, valor_empenhado)
> PAGAMENTO(id_pagamento PK, id_empenho FK → EMPENHO, valor_pago)
> ```
> O comando SQL, executado em condições ideais, que satisfaz a consulta desejada é
>
> (A) `SELECT u.nome,AVG(p.valor_pago) FROM UNIDADE u LEFT JOIN EMPENHO e ON e.id_unidade=u.id_unidade LEFT JOIN PAGAMENTO p ON p.id_empenho=e.id_empenho GROUP BY p.id_pagamento,u.nome;`
> (B) <mark style="background:#affad1">`SELECT u.nome,AVG(p.valor_pago) FROM UNIDADE u LEFT JOIN EMPENHO e ON e.id_unidade=u.id_unidade LEFT JOIN PAGAMENTO p ON p.id_empenho=e.id_empenho GROUP BY u.id_unidade,u.nome;`</mark>
> (C) `SELECT u.nome,SUM(p.valor_pago) FROM UNIDADE u LEFT JOIN EMPENHO e ON e.id_unidade=u.id_unidade LEFT JOIN PAGAMENTO p ON p.id_empenho=e.id_empenho GROUP BY u.id_unidade,u.nome;`
> (D) `SELECT u.nome,AVG(p.valor_pago) FROM UNIDADE u INNER JOIN EMPENHO e ON e.id_unidade=u.id_unidade LEFT JOIN PAGAMENTO p ON p.id_empenho=e.id_empenho GROUP BY u.id_unidade,u.nome;`
> (E) `SELECT u.nome,AVG(p.valor_pago) FROM UNIDADE u LEFT JOIN EMPENHO e ON e.id_unidade=u.id_unidade INNER JOIN PAGAMENTO p ON p.id_empenho=e.id_empenho GROUP BY u.id_unidade,u.nome;`
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > Para manter as unidades sem pagamento, os dois joins são **LEFT**, e o agrupamento é pela unidade. **(A)** agrupa por pagamento; **(C)** usa SUM; **(D)** o INNER perde unidades sem empenho; **(E)** o INNER no pagamento perde as unidades sem pagamento.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#Consultas (SELECT)]] — vizinho · parcial: a nota não trata de LEFT JOIN
> > **Fonte:** resolução própria · gab. preliminar (FCC, 03/11/2026) · enunciado e alternativas transcritos da imagem

### Q7

> [!question]- Q7 · Banco de Dados · FCC 2026 (ISS Manaus, AFTM) — Tipos de JOIN
> Uma área de controle financeiro mantém informações sobre unidades administrativas, empenhos, pagamentos e comprovantes de quitação. Para realizar uma conferência, foi solicitado um relatório com a unidade responsável, o número do empenho, a data do pagamento e, quando existente, a identificação do comprovante. Devem participar do relatório os empenhos vinculados a unidades cadastradas, inclusive aqueles que ainda não possuem pagamento, e os pagamentos devem permanecer no resultado mesmo quando ainda não houver comprovante associado.
> Considere as tabelas, persistidas em um banco de dados relacional em condições ideais:
> ```sql
> UNIDADE(id_unidade PK, nome)
> EMPENHO(id_empenho PK, numero, id_unidade FK → UNIDADE)
> PAGAMENTO(id_pagamento PK, data_pagamento, id_empenho FK → EMPENHO)
> COMPROVANTE(id_comprovante PK, id_pagamento FK → PAGAMENTO)
> ```
> Para produzir o relatório, foi elaborada a seguinte consulta SQL, a ser executada em condições ideais:
> ```sql
> SELECT u.nome, e.numero, p.data_pagamento, c.id_comprovante
> FROM UNIDADE u
> __I__ JOIN EMPENHO e ON e.id_unidade = u.id_unidade
> __II__ JOIN PAGAMENTO p ON p.id_empenho = e.id_empenho
> __III__ JOIN COMPROVANTE c ON c.id_pagamento = p.id_pagamento
> ORDER BY u.nome, e.numero;
> ```
> Considerando a estrutura das tabelas e os requisitos do relatório, as lacunas I, II e III são preenchidas, correta e respectivamente, por:
>
> (A) <mark style="background:#affad1">INNER; LEFT; LEFT</mark>
> (B) LEFT; INNER; LEFT
> (C) INNER; RIGHT; LEFT
> (D) RIGHT; LEFT; INNER
> (E) INNER; LEFT; RIGHT
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > Empenho de unidade cadastrada: **INNER**; empenho sem pagamento continua: **LEFT**; pagamento sem comprovante continua: **LEFT**.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#Consultas (SELECT)]] — vizinho · parcial: a nota não trata de LEFT JOIN
> > **Fonte:** resolução própria · gab. preliminar (FCC, 03/11/2026) · enunciado e alternativas transcritos da imagem

### Q8

> [!question]- Q8 · Banco de Dados · FCC 2026 (ISS Manaus, AFTM) — Corrigir a consulta
> Uma Secretaria utiliza um banco de dados relacional para acompanhar processos administrativos vinculados às unidades responsáveis. Foi solicitado um relatório que apresente, para cada unidade, a quantidade de processos pendentes, considerando apenas processos associados a unidades cadastradas e exibindo primeiro as unidades com maior quantidade de pendências.
> Foi elaborada a seguinte consulta SQL, que é executada, mas não produz o resultado solicitado. Os números de identificação de linhas são meramente ilustrativos:
> ```sql
> 1 SELECT u.nome, COUNT(p.id_processo) AS quantidade
> 2 FROM UNIDADE u
> 3 INNER JOIN PROCESSO p ON p.id_unidade = u.id_unidade
> 4 WHERE p.situacao <> 'PENDENTE'
> 5 GROUP BY u.id_unidade, u.nome, p.id_processo
> 6 ORDER BY u.nome ASC;
> ```
> Para que a consulta produza o relatório requerido, devem ser alteradas
>
> (A) as linhas 3, 5 e 6, substituindo `INNER JOIN` por `LEFT JOIN`, removendo `p.id_processo` do `GROUP BY` e substituindo `u.nome ASC` por `COUNT(p.id_processo) DESC`.
> (B) as linhas 4 e 6, substituindo `<> 'PENDENTE'` por `= 'PENDENTE'` e `u.nome ASC` por `COUNT(p.id_processo) DESC`.
> (C) as linhas 4 e 5, substituindo `<> 'PENDENTE'` por `= 'PENDENTE'` e removendo `p.id_processo` do `GROUP BY`.
> (D) as linhas 5 e 6, removendo `p.id_processo` do `GROUP BY` e substituindo `u.nome ASC` por `COUNT(p.id_processo) DESC`.
> (E) <mark style="background:#affad1">as linhas 4, 5 e 6, substituindo `<> 'PENDENTE'` por `= 'PENDENTE'`, removendo `p.id_processo` do `GROUP BY` e substituindo `u.nome ASC` por `COUNT(p.id_processo) DESC`.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > Três erros: o filtro (`<>` deve ser `=`), o GROUP BY com p.id_processo (conta 1 por grupo) e a ordenação (pede maior quantidade primeiro). O INNER JOIN está certo, porque só interessam unidades com processos.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#Consultas (SELECT)]] — vizinho · consultas
> > **Fonte:** resolução própria · gab. preliminar (FCC, 03/11/2026) · enunciado e alternativas transcritos da imagem

### Q9

> [!question]- Q9 · Banco de Dados · FCC 2026 (ISS Manaus, AFTM) — Esquema compatível com a consulta
> Uma prefeitura mantém informações sobre contribuintes e lançamentos de impostos municipais. Para acompanhar a arrecadação, foi solicitado um relatório que apresente, para cada contribuinte e exercício, o valor médio dos lançamentos tributários associados ao respectivo cadastro.
> Considere a consulta SQL, executada em condições ideais:
> ```sql
> SELECT c.nome, l.exercicio, AVG(l.valor) AS media_lancamentos
> FROM CONTRIBUINTE c
> INNER JOIN LANCAMENTO l
>     ON l.id_contribuinte = c.id_contribuinte
> GROUP BY c.id_contribuinte, c.nome, l.exercicio
> ORDER BY c.nome, l.exercicio;
> ```
> Considerando construções genéricas da linguagem SQL, o esquema relacional que permite a execução da consulta e representa adequadamente o modelo físico é
>
> (A) `CONTRIBUINTE(id_contribuinte INTEGER PK,nome VARCHAR(100))` · `LANCAMENTO(id_lancamento INTEGER PK,valor DECIMAL(12,2),id_contribuinte INTEGER FK→CONTRIBUINTE); EXERCICIO(ano INTEGER PK,id_lancamento INTEGER FK)`
> (B) `CONTRIBUINTE(id_contribuinte INTEGER PK,nome VARCHAR(100),exercicio INTEGER)` · `LANCAMENTO(id_lancamento INTEGER PK,valor DECIMAL(12,2),id_contribuinte INTEGER FK→CONTRIBUINTE)`
> (C) <mark style="background:#affad1">`CONTRIBUINTE(id_contribuinte INTEGER PK,nome VARCHAR(100))` · `LANCAMENTO(id_lancamento INTEGER PK,exercicio INTEGER,valor DECIMAL(12,2),id_contribuinte INTEGER FK→CONTRIBUINTE)`</mark>
> (D) `CONTRIBUINTE(id_contribuinte INTEGER PK,nome VARCHAR(100))` · `LANCAMENTO(id_lancamento INTEGER PK,exercicio INTEGER,id_contribuinte INTEGER FK→CONTRIBUINTE); VALOR(id_lancamento INTEGER FK,valor DECIMAL(12,2))`
> (E) `CONTRIBUINTE(id_contribuinte INTEGER PK,nome VARCHAR(100),id_lancamento INTEGER FK→LANCAMENTO)` · `LANCAMENTO(id_lancamento INTEGER PK,exercicio INTEGER,valor DECIMAL(12,2))`
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > A consulta usa l.exercicio e l.valor: os dois atributos moram em LANCAMENTO, com FK para CONTRIBUINTE (esquema C). As demais tiram exercício ou valor de LANCAMENTO, ou invertem a FK.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#- Conceitos e Fundamentos de Modelo Relacional;]] — vizinho · modelo relacional
> > **Fonte:** resolução própria · gab. preliminar (FCC, 03/11/2026) · enunciado e alternativas transcritos da imagem

### Q10

> [!question]- Q10 · Banco de Dados · FCC 2026 (ISS Manaus, AFTM) — Origem da SQL
> Considerando o contexto de surgimento da SQL e sua posterior consolidação como linguagem para bancos de dados relacionais, sua trajetória é descrita pela criação de uma linguagem
>
> (A) posterior à comercialização dos bancos relacionais, seguida de sua adoção pelo System R e posterior incorporação dos princípios estabelecidos pelo modelo relacional.
> (B) <mark style="background:#affad1">associada ao System R com base no modelo relacional, seguida de sua adoção por diferentes implementações e posterior padronização por ANSI e ISO.</mark>
> (C) destinada aos bancos hierárquicos, seguida de sua incorporação ao System R e posterior adaptação para representar dados segundo o modelo relacional.
> (D) destinada a uniformizar sistemas comerciais existentes, seguida da formulação do modelo relacional e de sua implementação experimental pelo System R.
> (E) procedural associada ao System R, seguida de sua substituição por uma linguagem declarativa estabelecida durante o processo de padronização internacional.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > A SQL (SEQUEL) nasceu no System R da IBM, sobre o modelo relacional de Codd, foi adotada por vários SGBDs e padronizada por ANSI (1986) e ISO (1987).
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#- Sublinguagens SQL (DDL, DML, DQL, DCL e DTL)]] — vizinho · sublinguagens SQL
> > — lacuna: System R e a história da SQL não constam
> > **Fonte:** resolução própria · gab. preliminar (FCC, 03/11/2026)

### Q11

> [!question]- Q11 · Governança de Dados · FCC 2026 (ISS Manaus, AFTM) — Classificação e acesso por finalidade
> Um órgão municipal mantém uma base tributária contendo valores de arrecadação por área geográfica e dados individualizados de contribuintes pessoas naturais, como identificadores, endereços, contatos e informações sobre débitos. O Planejamento produz indicadores territoriais sem necessidade de examinar casos individuais, enquanto a Fiscalização consulta registros individualizados em procedimentos de sua competência. À luz da finalidade, da necessidade e da segurança da informação, a configuração adequada consiste em classificar os
>
> (A) registros pelo período de referência, manter controles reforçados para os casos correntes examinados pela Fiscalização e fornecer ao Planejamento séries históricas pseudonimizadas em nível individual para análises territoriais, com revisão anual das permissões institucionais.
> (B) bancos de dados pelo campo de maior restrição, conceder à Fiscalização acesso departamental ao conjunto de registros e entregar ao Planejamento linhas pseudonimizadas que preservem chaves indiretas necessárias à realização de correlações temporais e territoriais.
> (C) <mark style="background:#affad1">atributos, vincular permissões às funções e disponibilizar ao Planejamento visões agregadas em granularidade compatível com a análise territorial, com avaliação do risco de reidentificação, mantendo consultas individualizadas da Fiscalização vinculadas ao procedimento competente.</mark>
> (D) registros pelo sistema de origem, conceder à Fiscalização os campos disponíveis na aplicação utilizada e fornecer ao Planejamento extratos do mesmo sistema com identificadores diretos removidos, trilhas de auditoria e revisão periódica de acessos.
> (E) dados pelo ambiente de hospedagem, permitir à Fiscalização consultas individualizadas nos repositórios internos e fornecer ao Planejamento registros detalhados protegidos por autenticação reforçada, registro de operações e autorização formal da chefia responsável.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > Classificar os atributos, dar permissão por função e entregar ao Planejamento **visões agregadas** com avaliação de risco de reidentificação, deixando a consulta individual à Fiscalização no procedimento competente (necessidade e finalidade da LGPD). As erradas mandam dado individual (pseudonimizado ou não) a quem só precisa de agregado.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#4 Governança de Dados: papéis, políticas, accountability, stewardship e alinhamento estratégico.]] — vizinho · governança de dados
> > [[P1 - Direito Administrativo#LGPD — Poder Público (arts. 23 a 32)]] — vizinho · LGPD no Poder Público
> > **Fonte:** resolução própria · gab. preliminar (FCC, 03/11/2026)

### Q12

> [!question]- Q12 · Governança de Dados · FCC 2026 (ISS Manaus, AFTM) — Governança de um conceito corporativo
> Uma Secretaria Municipal constatou que os sistemas tributário, financeiro e de atendimento aplicavam critérios incompatíveis para atribuir a condição de contribuinte ativo. As áreas finalísticas detêm competência sobre as regras administrativas, enquanto a área de TI mantém as soluções corporativas. Nesse cenário, a providência que institui a governança institucional desse conceito é
>
> (A) constituir comitê consultivo intersetorial, documentar os entendimentos existentes e autorizar cada sistema a aplicar o critério correspondente à sua finalidade operacional.
> (B) atribuir à TI a gestão dos conceitos corporativos, registrar as solicitações das áreas finalísticas e implementar as alterações conforme as prioridades operacionais.
> (C) adotar a classificação existente no cadastro tributário, propagá-la para os demais sistemas e encaminhar as exceções à equipe responsável pela integração.
> (D) <mark style="background:#affad1">nomear proprietários de dados nas áreas finalísticas, aprovar a definição corporativa e suas regras de qualidade e acompanhar indicadores de contormidade.</mark>
> (E) reunir os dados em repositório compartilhado, conservar os critérios utilizados pelas áreas finalísticas e harmonizar os resultados na camada de informações gerenciais.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > Quem decide o conceito é o negócio: nomear **proprietários de dados** nas áreas finalísticas, aprovar a definição corporativa e as regras de qualidade e acompanhar indicadores. **(B)** entrega o conceito à TI; **(A)** e **(E)** mantêm critérios divergentes; **(C)** impõe a regra de um sistema.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#Gestor de Dados (Data Steward)]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados CD.md:205` · gab. preliminar (FCC, 03/11/2026)

### Q13

> [!question]- Q13 · Governança de Dados · FCC 2026 (ISS Manaus, AFTM) — Fim do tratamento: retenção e eliminação
> Uma Secretaria Municipal encerrou um programa temporário de benefício fiscal que envolvia o tratamento de dados pessoais. O inventário identificou documentos arquivísticos submetidos a prazos e destinações previamente aprovados, além de duplicações técnicas, cópias de trabalho e exportações locais cuja utilização operacional cessou. Considerando a proteção de dados pessoais e a gestão de documentos públicos, a Secretaria deve
>
> (A) <mark style="background:#affad1">identificar cada instância, aplicar aos documentos os prazos e destinações aprovados, limitar o tratamento durante a retenção e eliminar de modo controlado as cópias sem fundamento de conservação.</mark>
> (B) centralizar as diferentes instâncias em repositório corporativo, aplicar ao conjunto o maior prazo de guarda identificado e postergar a avaliação das reproduções mantidas pelas unidades administrativas.
> (C) preservar a base oficial conforme o prazo fiscal, manter as exportações para eventual conferência pelas unidades e excluir as cópias de trabalho após manifestação dos respectivos gestores.
> (D) recolher os documentos e suas reproduções ao arquivo permanente, restringir os acessos operacionais e manter os conjuntos como evidência das atividades executadas durante o programa.
> (E) classificar como anonimizadas as instâncias após substituir os identificadores diretos por códigos reversíveis, mantê-las pelo prazo definido pela área gestora e utilizá-las em estudos fiscais sem nova avaliação de finalidade.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > Os documentos arquivísticos seguem a tabela de temporalidade aprovada; as cópias técnicas sem fundamento de conservação são eliminadas de modo controlado (LGPD, art. 16). **(E)** código reversível é pseudonimização, não anonimização.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#-  3 Ciclo de Vida dos Dados: coleta, armazenamento, processamento, compartilhamento, retenção e descarte.]] — vizinho · ciclo de vida dos dados
> > **Fonte:** resolução própria · gab. preliminar (FCC, 03/11/2026)

### Q14

> [!question]- Q14 · Governança de Dados · FCC 2026 (ISS Manaus, AFTM) — Qualidade de dados cadastrais
> Em uma Prefeitura, os sistemas de compras, contabilidade e arrecadação contêm registros duplicados associados ao mesmo CNPJ, dados bancários conflitantes e endereços sem confirmação de atualidade. Considerando que essas inconsistências comprometem empenhos e pagamentos, para sanear o passivo e prevenir novas ocorrências, a medida tecnicamente adequada é
>
> (A) agrupar registros por similaridade cadastral, selecionar os valores mais frequentes em cada atributo e conservar versões divergentes para conferência em transações financeiras futuras.
> (B) eleger o cadastro com maior número de atributos preenchidos, replicar seus dados nas demais aplicações e revisar posteriormente os conflitos apontados pelas unidades usuárias.
> (C) <mark style="background:#affad1">estabelecer regras de validação, correspondência e precedência, homologar dados com as áreas responsáveis, sanear registros e monitorar indicadores de qualidade cadastral.</mark>
> (D) preservar os cadastros mantidos por cada sistema, apresentar os conflitos ao operador durante a liquidação e registrar a decisão aplicada na operação financeira.
> (E) adotar o valor com data de alteração mais recente, propagá-lo entre os sistemas integrados e encaminhar conflitos persistentes à equipe de sustentação tecnológica.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > Sanear e prevenir pede **regras** (validação, correspondência, precedência), homologação com as áreas responsáveis e monitoramento de indicadores. As erradas escolhem um valor por critério mecânico (frequência, preenchimento, data) ou empurram o conflito para a operação.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#Dimensões de qualidade de dados]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados CD.md:251` · gab. preliminar (FCC, 03/11/2026)

### Q15

> [!question]- Q15 · Segurança da Informação · FCC 2026 (ISS Manaus, AFTM) — Cifra, credencial individual e segregação
> Em uma auditoria sobre o acesso remoto a um sistema financeiro, constatou-se que os dados da sessão eram transmitidos sem proteção criptográfica, diferentes profissionais utilizavam a mesma credencial e um único perfil permitia cadastrar e aprovar pagamentos. A medida que corrige diretamente as três fragilidades, sem depender de controles exclusivamente posteriores, é
>
> (A) estabelecer canal cifrado, atribuir contas individuais e liberar conjuntamente cadastro e aprovação aos usuários autorizados, bloqueando operações incompatíveis após sua detecção pelo sistema.
> (B) estabelecer canal cifrado com autenticação do servidor, manter credenciais por equipe contratada e exigir conferência posterior das transações executadas pelos profissionais autorizados.
> (C) <mark style="background:#affad1">estabelecer canal cifrado e autenticado, atribuir credencial individual a cada usuário e separar, em perfis de menor privilégio, as tunções de cadastro e aprovação.</mark>
> (D) cifrar a base de dados e as cópias de segurança, autenticar cada equipamento autorizado e manter perfil funcional único, complementado por registros periódicos de auditoria.
> (E) cifrar apenas a etapa de autenticação, individualizar as credenciais dos usuários e preservar o perfil acumulado, submetendo as operações realizadas à revisão mensal da chefia.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > As três falhas pedem canal cifrado e autenticado, credencial **individual** e **segregação** de cadastro e aprovação em perfis de menor privilégio, tudo preventivo. As erradas mantêm a credencial compartilhada, o perfil acumulado ou só detectam depois.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#1. Resumo Teórico]] — vizinho · parcial: segregação de funções não consta
> > **Fonte:** resolução própria · gab. preliminar (FCC, 03/11/2026)

### Q16

> [!question]- Q16 · Governança de Dados · FCC 2026 (ISS Manaus, AFTM) — Papéis da governança de dados
> Uma política municipal de governança de dados atribui ao curador o acompanhamento da qualidade e da padronização, ao proprietário as decisões de negócio sobre os dados, à segurança da informação a definição dos requisitos de proteção e ao custodiante a implementação da infraestrutura e dos controles técnicos. Após a identificação de divergências no cadastro imobiliário, foram propostas as seguintes atividades:
> I. aprovar o significado do campo "área construída" e os usos administrativos admitidos para essa informação.
> II. monitorar índices de completude e duplicidade e promover a uniformização dos formatos cadastrais.
> III. configurar as rotinas de armazenamento, cópia de segurança e aplicação técnica das permissões aprovadas.
> IV. estabelecer requisitos mínimos de criptografia, autenticação e proteção contra acessos não autorizados. A distribuição adequada das atividades é:
> proprietário curador custodiante segurança da informação III IV II B II III IV III IV II DI IV III II II IV III
>
> (A) proprietário I · curador III · custodiante IV · segurança da informação II
> (B) <mark style="background:#affad1">proprietário I · curador II · custodiante III · segurança da informação IV</mark>
> (C) proprietário III · curador IV · custodiante II · segurança da informação I
> (D) proprietário IV · curador III · custodiante I · segurança da informação II
> (E) proprietário II · curador I · custodiante IV · segurança da informação III
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > Proprietário decide o significado (I); curador cuida de qualidade e padronização (II); custodiante implementa a infraestrutura (III); segurança define requisitos de proteção (IV).
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#4 Governança de Dados: papéis, políticas, accountability, stewardship e alinhamento estratégico.]] — vizinho · parcial: os quatro papéis não estão descritos
> > **Fonte:** resolução própria (quadro lido na imagem da p. 7) · gab. preliminar (FCC, 03/11/2026) · enunciado e alternativas transcritos da imagem

### Q17

> [!question]- Q17 · Governança de Dados · FCC 2026 (ISS Manaus, AFTM) — LGPD: instrumento de compartilhamento de dado sensível
> À luz da LGPD e das orientações da Agência Nacional de Proteção de Dados, o instrumento que formaliza o compartilhamento de dados sensíveis deve contemplar, entre outros elementos, a finalidade
>
> (A) específica, a pseudonimização dos registros, a entrega da chave de associação à unidade destinatária, o prazo de retenção, os registros das operações e a reutilização em programas destinados a público equivalente.
> (B) específica, a base legal, os campos constantes da solicitação, a duração, os perfis de acesso, os registros das operações e a eliminação posterior dos atributos não utilizados.
> (C) específica, a base legal, os campos pertinentes, a duração, os registros das operações e a possibilidade de ampliação posterior do conjunto compartilhado por ato interno da unidade destinatária, consideradas suficientes as condições originalmente formalizadas.
> (D) <mark style="background:#affad1">específica, a base legal, a delimitação dos campos pertinentes, as responsabilidades definidas conforme as atribuições dos órgãos, a duração, os controles de acesso, as medidas de transparência e os registros das operações.</mark>
> (E) pública, os usuários autorizados, a transferência de réplica à unidade destinatária, o prazo de consulta, os registros das operações e a aprovação administrativa para usos posteriores em políticas correlatas.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > O instrumento formaliza finalidade específica, base legal, campos pertinentes, responsabilidades, duração, controles de acesso, transparência e registros das operações. As erradas autorizam reúso ou ampliação posterior sem nova avaliação, entregam a chave de reidentificação ou falam em "finalidade pública" genérica.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Direito Administrativo#LGPD — Poder Público (arts. 23 a 32)]] — vizinho · LGPD no Poder Público
> > **Fonte:** resolução própria · gab. preliminar (FCC, 03/11/2026)

### Q18

> [!question]- Q18 · Segurança da Informação · FCC 2026 (ISS Manaus, AFTM) — Confidencialidade, integridade, disponibilidade
> Durante a análise de três ocorrências independentes em um sistema tributário, foram obtidas as seguintes evidências:
> I. A política de acesso estabelecia que a situação fiscal de cada contribuinte poderia ser consultada pelo próprio titular e por agentes autorizados. Apesar dessa restrição, uma interface externa permitia consultas automatizadas que possibilitavam a terceiros identificar contribuintes com pendências, sem exibir declarações ou valores.
> II. Após a implantação de uma regra de controle de tráfego, o portal continuou respondendo dentro do tempo previsto, mas a maior parte das solicitações legítimas de emissão de guias era encerrada antes da conclusão. Não foram constatadas divulgação indevida nem modificação das informações processadas.
> III. Após a reconstrução de um índice de pesquisa, cada lançamento permaneceu disponível para consulta direta por seu identificador e as solicitações continuaram sendo processadas dentro do tempo previsto. Entretanto, os resultados consolidados passaram a omitir determinadas dívidas ativas e a incluir outras que já haviam sido quitadas. Considerando as propriedades diretamente comprometidas pelas evidências apresentadas, as ocorrências I, II e III correspondem, respectivamente, a:
>
> (A) integridade; confidencialidade; disponibilidade.
> (B) integridade; disponibilidade; confidencialidade.
> (C) disponibilidade; confidencialidade; integridade.
> (D) <mark style="background:#affad1">confidencialidade; disponibilidade; integridade.</mark>
> (E) confidencialidade; integridade; disponibilidade.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > I: terceiros descobrem quem tem pendência → **confidencialidade**. II: solicitações legítimas encerradas antes de concluir → **disponibilidade**. III: resultados consolidados errados → **integridade**.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#1. Resumo Teórico]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:77` · gab. preliminar (FCC, 03/11/2026)

### Q19

> [!question]- Q19 · Segurança da Informação · FCC 2026 (ISS Manaus, AFTM) — Trilha de auditoria
> Em um sistema financeiro, uma credencial privilegiada foi utilizada para modificar os dados bancários de um fornecedor. O registro existente identifica somente a tabela afetada, sem oferecer elementos suficientes para vincular tecnicamente a operação a uma identidade individual, correlacionar eventos produzidos por diferentes componentes ou reconstruir os atributos modificados. Para produzir evidências adequadas a investigação, o mecanismo de auditoria deve registrar a identidade individual autenticada, a marca temporal sincronizada, a origem, o objeto, a operação e o resultado, complementados
>
> (A) pelos estados anterior e posterior dos atributos relevantes, com preservação dos relatórios consolidados e descarte dos registros individuais após sua incorporação aos documentos da unidade responsável.
> (B) <mark style="background:#affad1">pelos estados anterior e posterior dos atributos relevantes, com proteção contra acesso, alteração e exclusão não autorizados e retenção dos registros granulares pelo prazo institucionalmente definido.</mark>
> (C) pela quantidade de atributos modificados, com identificação dos valores substituídos em relatórios posteriores da unidade responsável e retenção dos registros pelo prazo institucionalmente definido.
> (D) pelo estado posterior e pela quantidade de atributos modificados, com proteção contra acesso, alteração e exclusão não autorizados e retenção dos registros granulares pelo prazo institucionalmente definido.
> (E) pelos estados anterior e posterior dos atributos relevantes, com possibilidade de substituição do registro original pela versão validada pelo custodiante e retenção dessa versão pelo prazo institucionalmente definido.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > Para investigar, o log precisa dos estados anterior e posterior, proteção contra acesso, alteração e exclusão não autorizados e retenção **granular** pelo prazo definido. As erradas descartam o registro individual (A), guardam só a quantidade (C, D) ou permitem substituir o original (E).
>
> > [!info] 🔗 Na matéria
> > — lacuna: a nota de TI não trata de trilha de auditoria
> > **Fonte:** resolução própria · gab. preliminar (FCC, 03/11/2026)

### Q20

> [!question]- Q20 · Segurança da Informação · FCC 2026 (ISS Manaus, AFTM) — Encerrar exceção temporária
> Durante uma manutenção, foi aprovada uma regra temporária que permitia conexões ao banco tributário a partir de redes adicionais. A solicitação de mudança previa a retirada da exceção ao término da atividade e o retorno à linha de base autorizada. Concluída a manutenção, a equipe responsável deve
>
> (A) transferir o controle ao administrador do banco, conservar a regra temporária e autorizar alterações futuras com base nos registros de conexão disponiveis.
> (B) manter a exceção desabilitada, permitir sua reativação por solicitação operacional do administrador do banco e registrar o encerramento na próxima revisão periódica.
> (C) restringir as origens às redes que utilizaram a exceção, manter a regra ativa e submeter sua continuidade à revisão periódica subsequente.
> (D) substituir o filtro de origem pela autenticação do banco, preservar a exposição do serviço e monitorar as conexões até nova avaliação institucional.
> (E) <mark style="background:#affad1">retirar a exceção do conjunto ativo, restaurar a linha de base aprovada, verificar a implementação e registrar o encerramento da mudança.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > Concluída a mudança, a exceção sai do conjunto ativo, a linha de base aprovada é restaurada, a implementação é verificada e o encerramento é registrado. As erradas mantêm a regra ativa ou reativável.
>
> > [!info] 🔗 Na matéria
> > — lacuna: a nota de TI não trata de gestão de mudança
> > **Fonte:** resolução própria · gab. preliminar (FCC, 03/11/2026)

### Q21

> [!question]- Q21 · Direito Tributário · FCC 2026 (ISS Manaus, AFTM) — ITBI: valor venal
> O Código Tributário Nacional estabelece que a base de cálculo do ITBI "é o valor venal dos bens ou direitos transmitidos". De acordo com esse Código, o valor venal dos bens ou direitos transmitidos
>
> (A) <mark style="background:#affad1">é aquele pelo qual o bem ou direito seria negociado à vista, em condições normais de mercado.</mark>
> (B) deve ser apurado por meio da média ponderada dos valores de venda de imóveis com características semelhantes, na mesma região, nos 36 meses anteriores ao fato gerador do ITBI.
> (C) deve coincidir com a base de cálculo do IPTU, atualizado monetariamente.
> (D) deve coincidir com a base de cálculo do IPTU, relativamente a fatos geradores ocorridos em um mesmo exercício, admitindose uma variação de valor não superior nem inferior a 3%.
> (E) deve ser apurado por meio da média ponderada dos valores de venda de imóveis com caracteristicas semelhantes, na mesma região, nos 12 meses anteriores ao fato gerador do ITBI.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > Desde a LC 227/2026, o art. 38 do CTN define o valor venal como o valor pelo qual o bem seria negociado **à vista, em condições normais de mercado** (na linha do Tema 1.113 do STJ). Não se vincula ao IPTU (C, D) nem a médias de 12 ou 36 meses (B, E).
>
> > [!info] 🔗 Na matéria
> > [[P2 - Direito Tributário#7. Imposto sobre a Transmissão de Bens Imóveis — ITBI (arts. 35 a 42)]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Direito Tributário.md:5847` · gab. preliminar (FCC, 03/11/2026)

### Q22

> [!question]- Q22 · Direito Tributário · FCC 2026 (ISS Manaus, AFTM) — ISS na instalação e montagem (item 14.06)
> A empresa ALFA, localizada no Município de Manaus/AM, industrializa, comercializa, instala e monta aparelhos de som sofisticados, para pessoas físicas, em suas residências. Conforme contratos firmados com esses clientes, essa empresa, por vezes, só industrializa e comercializa os aparelhos, mas a instalação e montagem é feita por outra empresa; outras vezes, a empresa ALFA industrializa, comercializa, instala e monta esses aparelhos; e, outras vezes, ainda, a empresa ALFA faz apenas a instalação e montagem de aparelhos fornecidos por seus clientes, que os adquiriram de outras empresas fabricantes desses aparelhos. A atividade preponderante da empresa ALFA é a industrialização e comercialização dos citados aparelhos. De acordo com a Lei Complementar n° 116/2003, relativamente aos citados aparelhos,
>
> (A) haverá incidência do ISSQN apenas sobre a industrialização e comercialização feitas pela empresa ALFA, porque essa é a sua atividade preponderante.
> (B) haverá incidência do ISSQN sobre a instalação e montagem feitas pela empresa ALFA, tanto em relação aos aparelhos fornecidos por ela, quando vai prestar os serviços de instalação e montagem, como em relação aos fornecidos pelo cliente, quando os adquire de outra empresa.
> (C) haverá incidência do ISSQN sobre a industrialização, comercialização, instalação e montagem feitas pela empresa ALFA, porque esta empresa atua em todas as etapas, desde a produção até a instalação final.
> (D) <mark style="background:#affad1">só haverá incidência do ISSQN sobre a instalação e montagem feitas pela empresa ALFA, quando os aparelhos a serem instalados tiverem sido fornecidos pelo cliente, que os adquiriu de outra empresa.</mark>
> (E) não haverá incidência do ISSQN sobre a instalação e montagem feitas pela empresa ALFA, em nenhuma hipótese, porque essa não é a atividade preponderante da empresa ALFA. 8 SEMEF-AFTM-NI-Conhec.Específicos-A01
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > O item 14.06 da lista da LC 116 tributa a instalação e montagem de aparelhos **prestada ao usuário final, exclusivamente com material por ele fornecido**. Com aparelho da própria ALFA, a operação é mercantil (ICMS). Industrializar e vender não é serviço.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Direito Tributário#2. Imposto sobre Serviços - ISS]] — vizinho · lacuna: o item 14.06 não consta
> > **Fonte:** resolução própria (lei seca, LC 116, lista, item 14.06) · gab. preliminar (FCC, 03/11/2026)

### Q23

> [!question]- Q23 · Direito Tributário · FCC 2026 (ISS Manaus, AFTM) — PAT do IBS: prazos
> A Lei Complementar nº 227/2026 estabelece regras acerca dos prazos relativos ao processo administrativo tributário do IBS (Título Il da referida Lei Complementar). De acordo com as regras dessa Lei Complementar,
>
> (A) na contagem dos prazos relativos ao processo administrativo tributário, serão desconsiderados somente os sábados, domingos e feriados nacionais.
> (B) na contagem dos prazos relativos ao processo administrativo tributário, serão incluídos os dias de início e de vencimento do
> (C) se não houver prazo expressamente previsto para a prática do ato a cargo da parte, o prazo será de 05 dias.
> (D) não se considera dia de expediente normal, para fins de determinação da data inicial e final de um prazo processual, aquele em que houver instabilidade do sistema eletrônico do CGIBS necessário à execução do ato, caracterizada pela indisponibilidade superior a 30 minutos, ininterruptos ou não, se ocorrida entre 8h00 e 24h00.
> (E) <mark style="background:#affad1">o curso dos prazos processuais é suspenso nos dias compreendidos entre 20 de dezembro e 20 de janeiro de cada ano, inclusive, e, nesse período, não serão realizadas sessões de julgamento.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > O curso dos prazos fica suspenso de **20 de dezembro a 20 de janeiro**, inclusive, sem sessões de julgamento. As demais trocam a contagem (exclui o dia de início, inclui o do vencimento; dias úteis), o prazo residual (10 dias, não 5) e a regra de indisponibilidade do sistema.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Direito Tributário#Processo Administrativo Fiscal (arts. 208-A a 208-J do CTN)]] — marcado (callout `Prova anterior`)
> > [[P2 - Reforma Tributária#Forma dos atos, escopo do Título e intimação — complementos (arts. 54, 56, 59, 62 e 64)]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Direito Tributário.md:2664` e `MATERIAS/P2 - Reforma Tributária.md:2952` · gab. preliminar (FCC, 03/11/2026)

### Q24

> [!question]- Q24 · Direito Tributário · FCC 2026 (ISS Manaus, AFTM) — LC 105/2001, art. 6º
> Em razão da preocupação com o resguardo do sigilo das operações de instituições financeiras, a Lei Complementar nº 105/2001 fixou as hipóteses em que as autoridades e os agentes fiscais tributários, inclusive municipais, poderão examinar documentos, De acordo com essa Lei, esse exame poderá ser feito
>
> (A) nos casos de fundada suspeita de cometimento de infrações com dolo, fraude ou simulação, ou quando houver expressa autorização judicial para a realização desse exame.
> (B) apenas nos casos em que haja suspeita do cometimento de crime financeiro e as autoridades fiscais municipais estiverem realizando trabalho conjunto com Inspetor Federal do Mercado de Capitais.
> (C) <mark style="background:#affad1">quando houver processo administrativo instaurado ou procedimento fiscal em curso, e desde que tais exames sejam considerados indispensáveis pela autoridade administrativa competente.</mark>
> (D) desde que as autoridades fiscais municipais estejam realizando trabalho conjunto com Auditor do Banco Central do Brasil.
> (E) quando houver suspeita do cometimento de crime contra a ordem tributária e as autoridades fiscais municipais estiverem realizando trabalho conjunto com Auditor Fiscal da Receita Federal do Brasil.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > O Fisco (inclusive municipal) examina dados bancários quando houver **processo administrativo instaurado ou procedimento fiscal em curso** e o exame for **indispensável** pela autoridade competente, sem ordem judicial. As erradas exigem dolo, autorização judicial, crime ou trabalho conjunto com outro órgão.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Direito Tributário#Sigilo bancário e acesso do Fisco (LC 105/2001)]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Direito Tributário.md:2468` · gab. preliminar (FCC, 03/11/2026)

### Q25

> [!question]- Q25 · Reforma Tributária · FCC 2026 (ISS Manaus, AFTM) — Art. 149-B: IBS e CBS seguem as mesmas regras
> De acordo com a Constituição Federal, alguns tributos previstos no texto constitucional observarão as mesmas regras em relação a fatos geradores, bases de cálculo, hipóteses de não incidência, sujeitos passivos, imunidades, regimes específicos, diferenciados ou favorecidos de tributação, e regras de não cumulatividade e de creditamento. Os tributos a que a Constituição Federal se refere são o
>
> (A) IPI, o ICMS, o IBS e a CBS.
> (B) <mark style="background:#affad1">IBS e a CBS.</mark>
> (C) ICMS e a CBS
> (D) IPI, o ICMS e o IBS.
> (E) ICMS e o IBS.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > O art. 149-B manda o IBS e a CBS observarem as mesmas regras de fato gerador, base, não incidência, sujeitos passivos, imunidades, regimes e não cumulatividade. ICMS e IPI ficam fora.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Reforma Tributária#Contribuições e Administração Pública (arts. 149-A, 149-B e 149-C)]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Reforma Tributária.md:474` · gab. preliminar (FCC, 03/11/2026)

### Q26

> [!question]- Q26 · Direito Tributário · FCC 2026 (ISS Manaus, AFTM) — Simples Nacional: convênio com a PGFN
> De acordo com a Resolução CGSN n° 140/2018, o crédito tributário gerado no âmbito do Simples Nacional será apurado, inscrito em Dívida Ativa da União (DAU) e cobrado judicialmente pela Procuradoria Geral da Fazenda Nacional (PGFN), em ação de execução fiscal. De acordo com a mencionada Resolução, na hipótese de haver convênio entre a União e os Municípios, relativamente aos tributos de competência municipal, essa apuração, inscrição e cobrança não serão feitas pela PGFN. No que tange aos citados convênios, a citada Resolução estabelece que
>
> (A) <mark style="background:#affad1">os Municípios deverão manifestar seu interesse na sua celebração com a PGFN, para efetuar a inscrição em dívida ativa e a cobrança do ISSQN, caso esse tributo esteja incluído no Simples Nacional.</mark>
> (B) sua celebração implica a delegação, pela União, da competência para inscrição, cobrança e defesa relativas ao ISSQN, ao ITBI ao IPTU e às taxas municipais e federais.
> (C) cabe exclusivamente à PGFN a apuração, a inscrição e a cobrança de crédito tributário relativo ao ISSQN, apurado no âmbito do SIMEI, e de crédito tributário decorrente de auto de infração lavrado exclusivamente em face de descumprimento de obrigação acessória, sendo vedada a celebração de acordo com os Municípios acerca dessas matérias.
> (D) sua celebração implica, automaticamente, a impossibilidade de a União integrar a demanda, na qualidade de exequente ou de interessada.
> (E) as ações de execução fiscal de créditos referentes ao IPTU, ao ITBI e às taxas municipais, cabíveis contra a ME ou a EPP optante pelo Simples Nacional, podem ser propostas pelos Municípios, independentemente da celebração de qualquer convênio, apenas se houver anuência expressa da PGFN nesse sentido, a favor do Município.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > Pela Res. CGSN 140, o crédito do Simples é inscrito em DAU e cobrado pela PGFN; mediante convênio, o Município que **manifestar interesse** inscreve e cobra o ISS. A delegação não alcança IPTU, ITBI e taxas (que não estão no Simples), e o MEI e a multa acessória isolada não são exclusividade da PGFN como diz a (C).
>
> > [!info] 🔗 Na matéria
> > [[P2 - Direito Tributário#Do Processo (Res. CGSN 140, arts. 121 a 141-G)]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Direito Tributário.md:5329` · gab. preliminar · gab. preliminar (FCC, 03/11/2026)

### Q27

> [!question]- Q27 · Direito Tributário · FCC 2026 (ISS Manaus, AFTM) — ISS e serviços funerários (item 25)
> O Grupo ALFA presta todos os tipos de serviços funerários em determinado Município brasileiro e detém a concessão para administrar o cemitério público desse mesmo Município, mediante a cobrança de tarifas. De acordo com a Lei Complementar nº 116/2003,
>
> (A) não há incidência do ISSQN sobre planos ou convênio funerários.
> (B) há incidência do ISSQN na prestação de serviços funerários, exceto em relação a mercadorias fornecidas, tais como caixões, flores e véus.
> (C) <mark style="background:#affad1">há incidência do ISSQN na cessão de uso de espaços em cemitérios para sepultamento.</mark>
> (D) não há incidência do ISSQN em relação à manutenção e conservação de jazigos, pois se trata de cemitério público, sob concessão.
> (E) há incidência do ISSQN no translado intermunicipal de corpos cadavéricos.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > O item 25.05 tributa a cessão de uso de espaços em cemitérios para sepultamento. Planos funerários (25.03), manutenção de jazigos (25.04) e translado intermunicipal (25.01) também são tributáveis; o fornecimento de caixão e flores integra o 25.01.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Direito Tributário#2. Imposto sobre Serviços - ISS]] — vizinho · lacuna: o item 25 não consta
> > **Fonte:** resolução própria (lei seca, LC 116, lista, item 25) · gab. preliminar (FCC, 03/11/2026)

### Q28

> [!question]- Q28 · Reforma Tributária · FCC 2026 (ISS Manaus, AFTM) — Cesta Básica Nacional
> A Emenda Constitucional nº 132/2023 criou a "Cesta Básica Nacional de Alimentos, que considerará a diversidade regional e cultural da alimentação do País e garantirá a alimentação saudável e nutricionalmente adequada, em observância ao direito social à alimentação previsto no art. 6º da Constituição Federal". A definição dos produtos destinados à alimentação humana, que comporão a referida Cesta Básica, será feita por meio de Lei
>
> (A) <mark style="background:#affad1">Complementar, e as alíquotas do IBS e da CBS aplicáveis aos produtos dela constantes serão reduzidas a zero.</mark>
> (B) Complementar, e as alíquotas do ICMS e do IPI aplicáveis aos produtos dela constantes deverão ser reduzidas a zero, a partir de 2027, até a extinção desses impostos.
> (C) Ordinária, e as bases de cálculo do ICMS e do IPI referentes aos produtos dela constantes deverão ser reduzidas em 25%, a partir de 2027, até a extinção desses impostos.
> (D) Complementar, e as bases de cálculo do ICMS e do IPI referentes aos produtos dela constantes deverão ser reduzidas para 25%, a partir de 2027, até a extinção desses impostos.
> (E) Ordinária, e a carga tributária do IBS e da CBS referentes aos produtos dela constantes serão reduzidas para 25%.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > Lei **complementar** define os produtos, e as alíquotas do IBS e da CBS sobre eles ficam **reduzidas a zero** (EC 132, art. 8º). ICMS e IPI não entram nessa regra.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Reforma Tributária#Cesta Básica Nacional e regimes diferenciados (EC 132, arts. 8º e 9º)]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Reforma Tributária.md:1748` · gab. preliminar (FCC, 03/11/2026)

### Q29

> [!question]- Q29 · Direito Tributário · FCC 2026 (ISS Manaus, AFTM) — Contribuição para o RPPS municipal
> De acordo com a Constituição Federal, os Municípios instituirão contribuições para custeio de regime próprio de previdência social. Essas contribuições, segundo a norma constitucional, serão instituídas
>
> (A) por meio de lei, cobradas apenas dos servidores ativos e dos aposentados, e terão alíquotas progressivamente crescentes, conforme sejam, ou tenham sido, respectivamente, servidores dos Municípios, dos Estados ou do Distrito Federal, ou, ainda, da União.
> (B) por meio de lei, cobradas apenas dos servidores ativos, e poderão ter alíquotas progressivas, de acordo com o valor da base de contribuição.
> (C) apenas por meio de lei complementar, cobradas exclusivamente dos servidores ativos, e poderão ter alíquotas progressivas, de acordo com o valor da base de contribuição.
> (D) <mark style="background:#affad1">por meio de lei, cobradas tanto dos servidores ativos, como dos aposentados e dos pensionistas, e poderão ter alíquotas progressivas, de acordo com o valor da base de contribuição ou dos proventos de aposentadoria e de pensões.</mark>
> (E) apenas por meio de lei complementar, cobradas tanto dos servidores ativos, como dos aposentados e dos pensionistas, e poderão ter alíquotas progressivamente crescentes, conforme sejam, ou tenham sido, servidores dos Municípios, dos Estados ou do Distrito Federal, ou, ainda, da União.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > Art. 149, § 1º: instituída **por lei**, cobrada de **ativos, aposentados e pensionistas**, com alíquotas que podem ser progressivas conforme a base de contribuição ou os proventos. Não exige lei complementar e não escalona por ente.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Direito Tributário#Contribuições especiais na CF (arts. 149 e 195; art. 8º, IV)]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Direito Tributário.md:426` · gab. preliminar (FCC, 03/11/2026)

### Q30

> [!question]- Q30 · Direito Tributário · FCC 2026 (ISS Manaus, AFTM) — COSIP: o que é custeio, expansão e melhoria
> De acordo com a Constituição Federal e com o Código Tributário Nacional, os Municípios poderão instituir contribuição, na forma das respectivas leis, para o custeio, a expansão e a melhoria do serviço de iluminação pública. De acordo com o citado Código, podem ser considerados como custeio, expansão e melhoria do serviço de iluminação pública a
>
> (A) implementação de tecnologias destinadas à prestação de serviços relativos à rede de iluminação pública, temporária ou permanente, com o objetivo de prover iluminância em equipamentos públicos comunitários e urbanos, em qualquer área do território municipal e dos Municípios contíguos, ainda que localizados em outro Estado da federação.
> (B) gestão de projetos destinados à prestação de serviços relativos à rede de iluminação pública, temporária ou permanente, com o objetivo de prover iluminância em equipamentos públicos e privados comunitários e urbanos, em qualquer área do território municipal.
> (C) aquisição de ativos destinados à prestação de serviços relativos à rede de iluminação pública ou privada, em caráter temporário, com o objetivo de prover iluminância em vias públicas e particulares de uso permanente, em qualquer área do território municipal.
> (D) instalação de equipamentos destinados à prestação de serviços relativos à rede de iluminação pública, temporária ou permanente, com o objetivo de prover iluminância em logradouros públicos, em qualquer área do território municipal e dos Municípios contíguos, dentro de um mesmo Estado da federação.
> (E) <mark style="background:#affad1">manutenção de equipamentos destinados à prestação de serviços relativos à rede de iluminação pública, temporária ou permanente, com o objetivo de prover iluminância em equipamentos públicos comunitários e urbanos, em qualquer área do território municipal.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > O CTN (art. 82-A, na redação da LC 227/2026) inclui no custeio a **manutenção** de equipamentos da rede de iluminação pública, temporária ou permanente, para iluminar equipamentos públicos comunitários e urbanos em **qualquer área do território municipal**. As erradas estendem a Município contíguo (A, D) ou a equipamentos e vias **privados** (B, C).
>
> > [!info] 🔗 Na matéria
> > [[P2 - Direito Tributário#COSIP (art. 82-A)]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Direito Tributário.md:385` (parcial) · texto do art. 82-A pelo gabarito · gab. preliminar · gab. preliminar (FCC, 03/11/2026)

### Q31

> [!question]- Q31 · Reforma Tributária · FCC 2026 (ISS Manaus, AFTM) — Local da operação com imóvel em mais de um Município
> De acordo com a Lei Complementar nº 214/2025, considera-se local da operação com "bem imóvel, bem móvel imaterial, inclusive direito, relacionado a bem imóvel, serviço prestado fisicamente sobre bem imóvel e serviço de administração e intermediação de bem imóvel, o local onde o imóvel estiver situado". Caso o bem imóvel esteja situado em três Municípios distintos, considera-se local do imóvel
>
> (A) o Município em que se encontrar a parte mais valorizada da propriedade.
> (B) o Município em que se encontrar o prédio sede da propriedade.
> (C) <mark style="background:#affad1">o Município onde estiver situada a maior parte da sua área.</mark>
> (D) o Município onde se encontrar a entrada principal da propriedade.
> (E) cada um dos três Municípios, proporcionalmente à área da propriedade que se encontrar localizada no território de cada um deles. 10 SEMEF-AFTM-NI-Conhec.Específicos-A01
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > LC 214, art. 11, § 2º: imóvel em mais de um Município → local é o Município onde está **a maior parte da área**. Não há rateio (E) nem critério de valor, sede ou entrada.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Reforma Tributária#Local da operação (art. 11)]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Reforma Tributária.md:1167` · gab. preliminar (FCC, 03/11/2026)

### Q32

> [!question]- Q32 · Direito Constitucional · FCC 2026 (ISS Manaus, AFTM) — IPTU: alíquotas e base
> Além da possibilidade de o IPTU ser progressivo no tempo, conforme estabelecido no inciso Il do § 4º do art. 182 da Constituição Federal, o texto constitucional contempla a possibilidade, ainda, de o IPTU
>
> (A) ter diferentes alíquotas, conforme seu proprietário seja pessoa residente ou não residente no território do Município de localização do imóvel, e ter diferentes alíquotas, de acordo com o uso do imóvel.
> (B) ter diferentes alíquotas, conforme se trate da propriedade de bem imóvel ou de direito real sobre bem imóvel, excetuado o direito real de propriedade, e ser progressivo em razão do valor do imóvel.
> (C) ser progressivo em razão do valor da parte de cada um dos coproprietários de um mesmo imóvel e, também, em razão da forma como ele foi adquirido, se por transmissão inter vivos ou por transmissão causa mortis.
> (D) <mark style="background:#affad1">ter diferentes alíquotas, de acordo com a localização do imóvel, e ter sua base de cálculo atualizada pelo Poder Executivo, conforme critérios estabelecidos em lei municipal.</mark>
> (E) ser progressivo em razão da área do imóvel e ter diferentes alíquotas, conforme seu proprietário seja pessoa física ou pessoa jurídica.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > Art. 156, § 1º: além da progressividade no tempo, o IPTU pode ser progressivo pelo valor (I), ter alíquotas diferentes por **localização e uso** (II) e ter a base **atualizada pelo Executivo** conforme critérios da lei municipal (III, EC 132). Não há diferenciação por residência, tipo de direito, forma de aquisição ou PF/PJ.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Direito Constitucional#Dos Impostos dos Municípios (art. 156 da CF/1988)]] — marcado (callout `Prova anterior`)
> > [[P2 - Direito Tributário#1. Introdução ao Imposto Predial e Territorial Urbano - IPTU]] — vizinho · ponte da nota de Tributário
> > **Fonte:** cofre `MATERIAS/P1 - Direito Constitucional.md:3269` (texto do art. 156) · gab. preliminar (FCC, 03/11/2026)

### Q33

> [!question]- Q33 · Direito Tributário · FCC 2026 (ISS Manaus, AFTM) — Lançamento no CTN
> O Código Tributário Nacional estabelece várias regras a respeito do lançamento tributário. De acordo com esse Código, o lançamento
> I. se reporta à data da ocorrência do fato gerador da obrigação e rege-se pela lei então vigente, exceto se tiver sido posteriormente modificada ou revogada.
> II. regularmente notificado ao sujeito passivo só pode ser alterado em razão de impugnação do sujeito ativo, pedido de reconsideração, ato de reconsideração da autoridade que efetuou o lançamento e determinação da Procuradoria Geral do Município, do Estado ou da União.
> III. é um procedimento de competência privativa da autoridade administrativa.
> IV. é um procedimento composto de várias etapas, sendo que uma dessas etapas consiste em identificar os contribuintes e os responsáveis tributários. Está correto o que se afirma APENAS em
>
> (A) I, II e IV.
> (B) <mark style="background:#affad1">III e IV.</mark>
> (C) I e III.
> (D) I e II.
> (E) II e III.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > **III** certo: o lançamento é privativo da autoridade (art. 142). **IV** certo: identificar o sujeito passivo é uma das etapas. **I** erra: rege-se pela lei vigente na data do fato gerador, **ainda que** depois modificada ou revogada (art. 144). **II** erra: o art. 145 prevê impugnação do sujeito **passivo**, recurso de ofício e iniciativa de ofício; não há determinação da Procuradoria.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Direito Tributário#Lançamento]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Direito Tributário.md:1487` (art. 142) e `:1572` (art. 145) · gab. preliminar (FCC, 03/11/2026)

### Q34

> [!question]- Q34 · Direito Tributário · FCC 2026 (ISS Manaus, AFTM) — ISS na dragagem: mar × rio
> Determinada empresa de engenharia, com sede no Município de São Paulo/SP e filial no Município Manaus/AM, focada na prestação de serviços de dragagem fluvial e marítima, especialmente para a retirada de sedimentos do fundo de mares e rios, foi contratada para prestar serviços de dragagem maritima, no porto de Itaqui, localizado em São Luis/MA, e para prestar serviços de dragagem fluvial, no Rio Amazonas, em porto fluvial do Município de Itacoatiara/AM. Por questões logísticas, ambos os serviços foram prestados pelo estabelecimento da empresa de engenharia, localizado no Município de Manaus. Com base na disciplina da Lei Complementar nº 116/2003, há ISSQN devido ao Município de
>
> (A) São Paulo, relativamente aos serviços de dragagem prestados no mar, e ao Município de Itacoatiara, relativamente aos serviços de dragagem prestados no rio.
> (B) São Paulo, relativamente às duas prestações de serviço, pois nele se encontra o estabelecimento sede da empresa prestadora de ambos os serviços.
> (C) São Luís, relativamente aos serviços de dragagem prestados no mar, e ao Município de Itacoatiara, relativamente aos serviços de dragagem prestados no rio.
> (D) <mark style="background:#affad1">Manaus, relativamente aos serviços de dragagem prestados no mar, e ao Município de Itacoatiara, relativamente aos serviços de dragagem prestados no rio.</mark>
> (E) Manaus, relativamente às duas prestações de serviço, pois nele se encontra localizado o estabelecimento prestador do serviço.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > Em águas marítimas o ISS é do **estabelecimento prestador** (art. 3º, § 3º, LC 116): Manaus. A dragagem fluvial (item 7.18) é devida no local da execução (art. 3º, XIV): Itacoatiara.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Direito Tributário#2. Imposto sobre Serviços - ISS]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Direito Tributário.md:5590` · LC 116, art. 3º, XIV (lei seca) · gab. preliminar (FCC, 03/11/2026)

### Q35

> [!question]- Q35 · Direito Tributário · FCC 2026 (ISS Manaus, AFTM) — Simples Nacional: repasses (LC 123 após a LC 214)
> De acordo com a Lei Complementar nº 123/2006, o sistema de repasses do total arrecadado, inclusive encargos legais, para o
> I. Município, do valor correspondente ao ISSQN, será definido pelo CGSN.
> II. Comitê Gestor do Imposto sobre Bens e Serviços, do valor correspondente ao Imposto sobre Bens e Serviços (IBS), será definido pelo próprio CGIBS.
> III. Município do estabelecimento, do valor correspondente a 50% do valor do IBS recolhido pelo MEI, será definido pelo CGIBS.
> IV. Instituto Nacional do Seguro Social, do valor correspondente à contribuição para manutenção da Seguridade Social, será definido pelo CGSN. Está correto o que se afirma em
>
> (A) <mark style="background:#affad1">I e IV, apenas.</mark>
> (B) I, II, III e IV.
> (C) II e III, apenas.
> (D) I e III, apenas.
> (E) II, III e IV, apenas.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > Pelo gabarito, o CGSN define o repasse do ISS ao Município (I) e da contribuição previdenciária (IV); a parte do IBS (II e III) segue a disciplina própria da LC 214, não a do CGIBS como dizem os itens.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Direito Tributário#Simples Nacional;]] — vizinho · Simples Nacional
> > — lacuna: os repasses da LC 123 depois da LC 214 não constam
> > **Fonte:** gabarito (sem lastro no cofre) · gab. preliminar · gab. preliminar (FCC, 03/11/2026)

### Q36

> [!question]- Q36 · Reforma Tributária · FCC 2026 (ISS Manaus, AFTM) — Incidência do IBS e da CBS
> De acordo com a Lei Complementar nº 214/2025, o IBS e a CBS incidem
>
> (A) na instituição do usufruto, desde que seja por ato inter vivos.
> (B) <mark style="background:#affad1">na doação com contraprestação em benefício do doador.</mark>
> (C) sobre operações onerosas e não onerosas, com bens ou com serviços, apenas nos dois primeiros anos de sua vigência.
> (D) nas operações de mútuo, desde que não realizadas entre parentes até o quarto grau, na linha colateral.
> (E) na renúncia pura e simples à herança, em favor do monte (renúncia abdicativa), feita de modo expresso.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > LC 214, art. 5º: incidem também sobre a doação **com contraprestação em benefício do doador**. **(A)** a instituição de usufruto onerosa é que entra; **(C)** não há limite de 2 anos; **(D)** o mútuo não tem essa ressalva; **(E)** a renúncia abdicativa não é fato gerador.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Reforma Tributária#BLOCO 2.  LC 214: Regra-Matriz de Incidência Tributária (RMIT) (IBS/CBS sobre Operações II)]] — marcado (callout `Prova anterior`)
> > [[P2 - Reforma Tributária#Hipóteses de incidência: operação onerosa (art. 4º)]] — vizinho · operação onerosa (art. 4º)
> > **Fonte:** cofre `MATERIAS/P2 - Reforma Tributária.md:939` · gab. preliminar (FCC, 03/11/2026)

### Q37

> [!question]- Q37 · Direito Tributário · FCC 2026 (ISS Manaus, AFTM) — Diferença de alíquota pela procedência do serviço
> Determinado grupo empresarial brasileiro decidiu realizar obras, em 2026, para revitalizar o centro "velho" do Município "X", onde, posteriormente, será edificado um conjunto empresarial. Para realização da primeira etapa desse empreendimento, esse grupo empresarial contratou empresas de demolição, cujos estabelecimentos prestadores dos serviços se localizam no próprio Município "X" e, também, nos Municípios "A", "B" e "C". Essas empresas vão realizar os trabalhos iniciais de demolição dos prédios velhos. A Lei do ISSQN do Município "X" determina que se cobre esse imposto das empresas de demolição prestadoras de serviços, localizadas em seu território, aplicando a alíquota de 2,5%. Quando, porém, a empresa de demolição, prestadora do serviço, se ocalizar fora de seu Município, a referida Lei determina que se cobre o ISSQN, aplicando a alíquota de 3%. Diante desses fatos e considerando o disposto na Constituição Federal e na Lei Complementar nº 116/2003,
>
> (A) a diferença entre as alíquotas do ISSQN poderá ser compensada, posteriormente, quando empresas do Município "X" forem prestar serviços de demolição nos Municípios "A", "B" e "C".
> (B) não incide o ISSQN na prestação de serviços de demolição, quando essa demolição tiver por objetivo a posterior revitalização de áreas urbanas degradadas.
> (C) a diferença entre as alíquotas do ISSQN é inócua, pois as empresas de demolição localizadas fora do Município *X" não pagam ISSQN para esse Município "X".
> (D) não há irregularidade em relação à diferença estabelecida entre as alíquotas do ISSQN, pois ambas estão dentro dos limites máximo e mínimo estabelecidos na legislação desse imposto.
> (E) <mark style="background:#affad1">são inconstitucionais os dispositivos da referida Lei municipal, que estabelecem essa diferença entre as alíquotas.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > Cobrar 3% de quem vem de fora e 2,5% de quem é do Município é diferença tributária em razão da **procedência** do serviço, vedada pelo art. 152 da CF. A demolição (7.04) é tributada no local da execução, então todas pagam ISS a X.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Direito Tributário#Arts. 9º a 15 do CTN diante da CF/88]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Direito Tributário.md:653` · gab. preliminar (FCC, 03/11/2026)

### Q38

> [!question]- Q38 · Direito Tributário · FCC 2026 (ISS Manaus, AFTM) — ITBI sobre usufruto
> De acordo com as regras do Código Tributário Nacional, a instituição do direito real de usufruto sobre determinado bem ou direito sofrerá a incidência do ITBI, desde que se verifique a satisfação de alguns requisitos para essa instituição, tais como:
> I. estar formalizada em testamento público.
> II. recair sobre bem imóvel.
> III. ser formalizada por meio de ato oneroso.
> IV. não ter caráter vitalício. Está correto o que se afirma APENAS em
>
> (A) II, III, IV.
> (B) <mark style="background:#affad1">II e III.</mark>
> (C) I e IV.
> (D) I e II.
> (E) I, II e IV.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > O ITBI alcança direito real sobre **imóvel**, exceto garantia, transmitido por ato **oneroso** inter vivos (CTN, art. 35; CF, art. 156, II). Testamento é causa mortis (ITCMD), e ser vitalício não importa.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Direito Tributário#7. Imposto sobre a Transmissão de Bens Imóveis — ITBI (arts. 35 a 42)]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Direito Tributário.md:5823` · gab. preliminar (FCC, 03/11/2026)

### Q39

> [!question]- Q39 · Direito Tributário · FCC 2026 (ISS Manaus, AFTM) — Fato gerador com condição suspensiva e resolutória
> Em 03 de março de 2022, Marilda firmou, com seus dois filhos, contratos de doação de dois sítios de sua propriedade, sendo um deles para Gustavo e outro para Bianca. No contrato de Gustavo, havia uma cláusula segundo a qual a doação só se efetivaria, se ele mudasse seu domicílio para o Município de Manaus, até dezembro de 2024. No contrato de Bianca, que foi feito com encargo, havia uma cláusula determinando que, se ela não construísse um pomar de maçãs no referido sítio, até dezembro de 2024, a doação efetuada seria revogada. Ambos os contratos de doação foram registrados em Cartório de Registro de Imóveis, na mesma data em que foi celebrado o contrato: 03 de março de 2022. Gustavo mudou seu domicílio para Manaus em 12 de setembro de 2023, mas Bianca não cumpriu o encargo que foi estabelecido no contrato de doação, o que motivou a revogação da doação. Tendo em vista as disposições do Código Tributário Nacional a respeito da ocorrência do fato gerador, e considerando que, como regra, os direitos reais sobre imóveis constituídos ou transmitidos por atos entre vivos só se adquirem com o registro no Cartório de Registro de Imóveis, o fato gerador relativo à doação feita a Gustavo ocorreu em
>
> (A) 03 de março de 2022 e, na mesma data, ocorreu o fato gerador relativo à doação feita a Bianca.
> (B) 03 de março de 2022, enquanto o fato gerador relativo à doação feita a Bianca ocorreu em 1º de janeiro de 2023.
> (C) <mark style="background:#affad1">12 de setembro de 2023, enquanto o fato gerador relativo à doação feita a Bianca ocorreu em 03 de março de 2022.</mark>
> (D) 03 de março de 2022, enquanto o fato gerador relativo à doação feita a Bianca não ocorreu.
> (E) 12 de setembro de 2023, enquanto o fato gerador relativo à doação feita a Bianca não ocorreu. 12 SEMEF-AFTM-NI-Conhec.Específicos-A01
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > CTN, art. 117: com condição **suspensiva**, o fato gerador ocorre no **implemento** (Gustavo: 12/09/2023); com condição **resolutória**, desde a prática do ato (Bianca: 03/03/2022), e a revogação posterior não desfaz o fato gerador.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Direito Tributário#Fato Gerador (arts. 114 a 118 do CTN)]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Direito Tributário.md:1169` · gab. preliminar (FCC, 03/11/2026)

### Q40

> [!question]- Q40 · Reforma Tributária · FCC 2026 (ISS Manaus, AFTM) — PAT do IBS: recurso de ofício incabível
> Um dos recursos previstos pela Lei Complementar nº 227/2026, relativamente ao processo administrativo tributário do IBS, é o recurso de ofício. Será incabível o recurso de ofício, de acordo com as regras dessa Lei Complementar,
>
> (A) <mark style="background:#affad1">de decisão que aplicar penalidade mais benéfica à conduta infracional indicada no ato de lançamento de ofício, decorrente exclusivamente de alteração superveniente na legislação.</mark>
> (B) na hipótese em que a suspensão da exigibilidade do crédito tributário tenha por fundamento disposição legal concedendo moratória ao crédito tributário.
> (C) quando houver, nos autos, prova de depósito integral do crédito tributário exigido no lançamento original.
> (D) se sua interposição não for formalizada na própria decisão que tiver sido, total ou parcialmente, contrária à Fazenda Pública.
> (E) de decisão contrária à Fazenda Pública que consignar, na data da realização do julgamento, valor inferior aos limites específicos, individualmente estabelecidos nas respectivas legislações da União e de cada um dos Estados e Municípios.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > Pelo gabarito, a LC 227 (art. 77, § 3º) afasta o recurso de ofício da decisão que só aplica penalidade mais benéfica por alteração superveniente da legislação. As outras hipóteses (moratória, depósito, formalização, valor de alçada) não estão no rol como a banca descreveu.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Reforma Tributária#Processo administrativo tributário do IBS (LC 227/26)]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Reforma Tributária.md:2840` (rol elidido) · gab. preliminar · gab. preliminar (FCC, 03/11/2026)

### Q41

> [!question]- Q41 · Auditoria · FCC 2026 (ISS Manaus, AFTM) — Objetivo do auditor (NBC TA 200)
> A Nexus Serviços de Tecnologia S.A. presta serviços de implantação e suporte de sistemas empresariais. Ao contratar uma auditoria independente de suas demonstrações contábeis, o diretor financeiro solicitou que, ao final do trabalho, o auditor emitisse um relatório que:
> I. garantisse que não ocorreu qualquer fraude ou erro durante o exercício;
> II. confirmasse a exatidão de todas as transações registradas pela companhia; e
> III. assegurasse aos acionistas que a administração conduziu os negócios de forma eficiente e que a empresa permaneceria financeiramente viável nos próximos exercícios. Considerando os objetivos gerais do auditor independente estabelecidos pela NBC TA 200, o auditor
>
> (A) deve atender ao item III, pois a emissão de opinião não modificada representa garantia de eficiência da administração e de continuidade financeira da entidade.
> (B) <mark style="background:#affad1">deve esclarecer que seu objetivo é obter segurança razoável de que as demonstrações contábeis, como um todo, estão livres de distorção relevante, independentemente se causada por fraude ou erro, possibilitando a expressão de uma opinião sobre sua elaboração, em todos os aspectos relevantes, de acordo com a estrutura de relatório financeiro aplicável.</mark>
> (C) deve atender à solicitação, pois o objetivo da auditoria é assegurar integralmente a correção das demonstrações contábeis e a inexistência de fraude ou erro.
> (D) deve aceitar apenas os itens I e II, pois a auditoria independente assegura a inexistência de fraude e a exatidão dos registros contábeis, mas não avalia a eficiência da administração.
> (E) deve informar que o principal objetivo da auditoria é identificar todas as fraudes, erros e descumprimentos legais ocorridos no exercício, independentemente de sua relevância para as demonstrações contábeis.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > O auditor busca **segurança razoável** de que as demonstrações, como um todo, estão livres de distorção relevante, por fraude ou erro, para opinar. Não garante ausência de fraude, exatidão de toda transação nem eficiência ou continuidade.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Auditoria#Normas Profissionais do Auditor Independente;]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P1 - Auditoria.md:60` · gab. preliminar (FCC, 03/11/2026)

### Q42

> [!question]- Q42 · Auditoria · FCC 2026 (ISS Manaus, AFTM) — Componentes do risco de auditoria
> A Prisma Consultoria Empresarial S.A. presta serviços de consultoria e implantação de sistemas para clientes de médio e grande porte. Parte relevante de seus contratos tem duração superior a um exercício e a receita é reconhecida de acordo com o estágio de execução dos serviços. Durante o planejamento da auditoria das demonstrações contábeis, o auditor identificou as seguintes situações:
> I. parte significativa da receita do exercício depende de estimativas realizadas pela administração quanto ao percentual de conclusão dos projetos em andamento.
> II. a remuneração variável dos principais executivos está vinculada ao atingimento de metas anuais de receita e resultado.
> III. alterações nos valores e prazos dos contratos podem ser inseridas no sistema pelos próprios gestores comerciais, e testes preliminares indicaram que a revisão independente dessas alterações nem sempre é documentada.
> IV. nos exercícios anteriores foram identificadas poucas distorções relevantes relacionadas à receita. Considerando conjuntamente essas informações e sua influência sobre os componentes do risco de auditoria, bem como as normas NBC TA 200, 315 (R2) e 330, a análise mais adequada do auditor independente está em:
>
> (A) Embora as fragilidades identificadas possam elevar o risco de controle, o auditor deve manter inalteradas a natureza, a época e a extensão dos procedimentos planejados, pois o risco de detecção não guarda relação com os riscos de distorção relevante avaliados.
> (B) A reduzida ocorrência de distorções em exercícios anteriores constitui evidência suficiente para que o auditor avalie como baixo o risco de distorção relevante relacionado à receita, ainda que tenham sido identificadas novas estimativas relevantes e fragilidades de controle no exercício corrente.
> (C) <mark style="background:#affad1">As estimativas envolvidas no reconhecimento da receita e os incentivos vinculados ao desempenho podem elevar o risco inerente, enquanto as fragilidades na revisão das alterações contratuais podem elevar o risco de controle; diante disso, o auditor poderá necessitar reduzir o risco de detecção mediante alteração da natureza, época ou extensão dos procedimentos de auditoria.</mark>
> (D) As estimativas utilizadas no reconhecimento da receita representam exclusivamente risco de controle, pois são produzidas pela administração, enquanto a ausência de revisão independente das alterações contratuais caracteriza risco inerente.
> (E) Os incentivos financeiros vinculados ao atingimento de metas de receita e resultado afetam exclusivamente o risco de detecção, pois esse risco decorre das condições existentes na entidade antes da execução dos procedimentos de auditoria
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > Estimativa relevante e incentivo por metas elevam o **risco inerente**; revisão sem documentação eleva o **risco de controle**; o auditor responde baixando o **risco de detecção** com natureza, época e extensão dos procedimentos. **(B)** histórico bom não basta; **(D)** e **(E)** trocam os componentes.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Auditoria#2. RISCO DE AUDITORIA]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P1 - Auditoria.md:225` · gab. preliminar (FCC, 03/11/2026)

### Q43

> [!question]- Q43 · Auditoria · FCC 2026 (ISS Manaus, AFTM) — Tipos de auditoria e perícia
> Considere as seguintes situações profissionais:
> I. Um profissional avalia os processos de governança, gerenciamento de riscos e controles de uma organização, apresentando recomendações destinadas à melhoria de suas operações.
> II. Um contador, sem vínculo com a administração da entidade auditada, examina suas demonstrações contábeis com o objetivo de obter segurança razoável e expressar opinião sobre se elas foram elaboradas, em todos os aspectos relevantes, de acordo com a estrutura de relatório financeiro aplicável.
> III. Um servidor da administração tributária examina documentos fiscais, registros contábeis e declarações de um contribuinte para verificar o cumprimento da legislação tributária e das respectivas obrigações fiscais.
> IV. Um contador é nomeado pelo juízo para realizar exame técnico de fatos contábeis controvertidos em um processo judicial e apresentar suas conclusões em laudo. As atividades descritas em I, II, III e IV correspondem, respectivamente, a:
>
> (A) auditoria fiscal; auditoria independente; auditoria interna; perícia contábil.
> (B) auditoria independente; auditoria interna; perícia contábil; auditoria fiscal.
> (C) <mark style="background:#affad1">auditoria interna; auditoria independente; auditoria fiscal; perícia contábil.</mark>
> (D) auditoria interna; perícia contábil; auditoria independente; auditoria fiscal.
> (E) perícia contábil; auditoria independente; auditoria fiscal; auditoria interna.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > I governança e recomendações → auditoria **interna**; II opinião com segurança razoável → **independente**; III cumprimento da legislação tributária → auditoria **fiscal**; IV laudo para o juízo → **perícia contábil**.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Auditoria#Auditoria Interna;]] — marcado (callout `Prova anterior`)
> > [[P1 - Auditoria#- Perícia Contábil;]] — vizinho · perícia contábil
> > **Fonte:** resolução própria · cofre `MATERIAS/P1 - Auditoria.md:79` · gab. preliminar (FCC, 03/11/2026)

### Q44

> [!question]- Q44 · Auditoria · FCC 2026 (ISS Manaus, AFTM) — Inspeção e procedimento analítico
> Durante uma auditoria fiscal de ISSQN, o auditor-fiscal examina arquivos de NFS-e (Nota Fiscal de Serviços Eletrônica) e os registros das apurações mensais de ISS (Declaração Mensal de Serviços Eletrônica - DMS-e) para verificar a documentação das prestações de serviços de uma empresa contribuinte de ISS. Em seguida, compara a evolução mensal das receitas declaradas com os débitos de ISS apurados, buscando identificar variações ou relações não esperadas. À luz da NBC TA 500 - Evidência de Auditoria e da NBC TA 520 - Procedimentos Analíticos, os dois procedimentos descritos correspondem, respectivamente, a:
>
> (A) confirmação externa e observação.
> (B) observação e confirmação externa.
> (C) indagação e observação.
> (D) <mark style="background:#affad1">inspeção e procedimentos analíticos.</mark>
> (E) reexecução e inspeção.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > Examinar arquivos e registros é **inspeção** (NBC TA 500); comparar a evolução de receitas e débitos buscando relações inesperadas é **procedimento analítico** (NBC TA 520).
>
> > [!info] 🔗 Na matéria
> > [[P1 - Auditoria#Tipos de evidências]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P1 - Auditoria.md:340` · gab. preliminar (FCC, 03/11/2026)

### Q45

> [!question]- Q45 · Auditoria · FCC 2026 (ISS Manaus, AFTM) — Fraude × erro (NBC TA 240)
> Durante a auditoria das demonstrações contábeis de uma empresa de serviços, o auditor identificou duas situações:
> I. um gerente antecipou deliberadamente o reconhecimento de receitas para atingir a meta anual de desempenho e aumentar sua remuneração variável.
> II. um funcionário registrou em duplicidade uma despesa em razão de falha não intencional no lançamento contábil. De acordo com a NBC TA 240 (R1) - Responsabilidade do Auditor em Relação a Fraude, no Contexto da Auditoria de Demonstrações Contabeis, as situações I e II caracterizam, respectivamente:
>
> (A) <mark style="background:#affad1">fraude e erro.</mark>
> (B) erro e fraude.
> (C) irregularidade contábil e fraude.
> (D) fraude e fraude.
> (E) erro e erro.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > Antecipar receita deliberadamente para bater meta é **fraude** (ato intencional); lançar em duplicidade por falha não intencional é **erro**.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Auditoria#- Fraude e Erro;]] — vizinho · parcial: a distinção pela intenção não consta
> > **Fonte:** resolução própria · gab. preliminar (FCC, 03/11/2026)

### Q46

> [!question]- Q46 · Auditoria · FCC 2026 (ISS Manaus, AFTM) — Controles internos sobre o ISS
> Uma empresa prestadora de serviços atua em diversos municípios e está sujeita a diferentes regras de incidência, retenção e recolhimento do ISS. Durante uma auditoria tributária, constatou-se que o mesmo empregado pode alterar parâmetros tributários no sistema, emitir NFS-e (Nota Fiscal de Serviço Eletrônica) e preparar as apurações mensais do imposto. Verificou-se também que não são realizadas reconciliações periódicas entre as receitas contabilizadas, as NFS-e emitidas, as declarações fiscais e os valores efetivamente recolhidos. Considerando os princípios de controle interno relevantes para a auditoria, especialmente à luz da NBC TA 315 (R2), o conjunto de controles mais adequado para responder aos riscos identificados está em:
>
> (A) Transferir ao auditor independente a aprovação das alterações dos parâmetros tributários e a validação mensal das apurações de ISS, de modo que o controle seja exercido por profissional independente da administração.
> (B) <mark style="background:#affad1">Segregar as funções de parametrização tributária, emissão de NFS-e e apuração do ISS; exigir aprovação independente para alterações de parâmetros fiscais; realizar reconciliações periódicas entre contabilidade, documentos fiscais, declarações e recolhimentos; e manter evidências da revisão desses controles.</mark>
> (C) Concentrar a parametrização tributária, a emissão das NFS-e e a apuração do ISS em um único empregado, desde que ele possua conhecimento técnico suficiente, realizando-se apenas uma revisão global ao final do exercício.
> (D) Manter as funções atuais e substituir as reconciliações periódicas por conferência exclusiva dos comprovantes de pagamento do ISS, uma vez que o efetivo recolhimento comprova a correção das receitas e da apuração do imposto.
> (E) Dispensar controles internos sobre a apuração do ISS quando a empresa utilizar sistema informatizado, pois os controles automatizados eliminam o risco de erro decorrente da parametrização tributária. 14 SEMEF-AFTM-NI-Conhec.Específicos-A01
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > Segregar parametrização, emissão e apuração; exigir aprovação independente das alterações; reconciliar periodicamente contabilidade, NFS-e, declarações e recolhimentos; guardar evidência das revisões. O auditor independente não executa controle da entidade (A).
>
> > [!info] 🔗 Na matéria
> > [[P1 - Auditoria#- Controle Interno da Entidade Auditada;]] — vizinho · parcial: segregação de funções não consta
> > **Fonte:** resolução própria · gab. preliminar (FCC, 03/11/2026)

### Q47

> [!question]- Q47 · Auditoria · FCC 2026 (ISS Manaus, AFTM) — Revisão do planejamento (NBC TA 300)
> No início da auditoria das demonstrações contábeis de uma empresa de tecnologia, o planejamento considerou que toda a prestação de serviços e o faturamento estavam centralizados em um único municipio. Durante o exercício, entretanto, a empresa
> I. passou a prestar serviços em oito novos municípios;
> II. implantou novo sistema ERP para faturamento e apuração tributária; e
> III. alterou procedimentos relacionados à retenção e ao recolhimento do ISS. Nos testes preliminares, foram identificadas inconsistências entre as receitas contabilizadas, as NFS-e e as apurações tributárias. À luz da NBC TA 300 (R1), a conduta mais adequada do auditor independente é:
>
> (A) <mark style="background:#affad1">Revisar a estratégia global e o plano de auditoria, considerando os novos riscos e, se necessário, alterar a natureza, a época e a extensão dos procedimentos, documentando as mudanças significativas e suas razões.</mark>
> (B) Manter inalterado o planejamento original, pois a estratégia global e o plano de auditoria não podem ser modificados depois do início da execução dos testes.
> (C) Emitir imediatamente opinião com ressalva, pois alterações significativas no sistema de informação e nas operações tornam inválido o planejamento realizado anteriormente.
> (D) Manter os procedimentos originalmente definidos e avaliar as mudanças apenas na etapa final de formação da opinião.
> (E) Transferir integralmente a avaliação dos novos riscos para um especialista tributário, ficando os demais membros da equipe dispensados de considerar seus efeitos sobre a auditoria.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > O planejamento é contínuo: surgindo riscos novos, o auditor revisa a estratégia global e o plano, ajusta natureza, época e extensão e documenta as mudanças significativas.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Auditoria#- Planejamento de Auditoria Independente;]] — vizinho · parcial: a revisão do plano durante o trabalho não consta
> > **Fonte:** resolução própria · gab. preliminar (FCC, 03/11/2026)

### Q48

> [!question]- Q48 · Auditoria · FCC 2026 (ISS Manaus, AFTM) — Documentação de auditoria (NBC TA 230)
> Durante a auditoria das demonstrações contábeis de uma empresa prestadora de serviços, a equipe de auditoria realizou cruzamentos entre NFS-e, apurações de ISS, registros contábeis e extratos bancários, identificando algumas divergências que foram posteriormente esclarecidas. Ao final dos trabalhos, o responsável pela equipe discutiu quais informações deveriam integrar a documentação da auditoria. À luz da NBC TA 230 - Documentação de Auditoria, é correto afirmar:
>
> (A) A NBC TA 230 exige que sejam arquivadas cópias de todos os documentos examinados durante a auditoria, ainda que não possuam relação com os riscos avaliados ou com as conclusões do trabalho.
> (B) E suficiente conservar apenas a planilha com as conclusões finais e os ajustes propostos, sendo dispensável documentar os procedimentos executados e as evidências que fundamentaram essas conclusões.
> (C) Explicações verbais dos integrantes da equipe podem substituir a documentação dos procedimentos executados, desde que os profissionais permaneçam disponíveis para eventuais esclarecimentos posteriores.
> (D) <mark style="background:#affad1">A documentação deve ser suficiente para permitir que um auditor experiente, sem envolvimento anterior no trabalho, compreenda a natureza, a época e a extensão dos procedimentos executados, seus resultados e evidências obtidas, bem como os assuntos significativos, as conclusões alcançadas e os julgamentos profissionais significativos.</mark>
> (E) Evidências contraditórias à conclusão final do auditor devem ser excluídas dos papéis de trabalho após a conclusão do exame, evitando interpretações divergentes por revisores posteriores.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > A documentação deve permitir a um **auditor experiente, sem envolvimento anterior**, entender natureza, época e extensão dos procedimentos, resultados, evidências, assuntos significativos e julgamentos. Não é arquivar tudo (A), não basta a conclusão (B), não se substitui por explicação verbal (C) e não se apaga evidência contraditória (E).
>
> > [!info] 🔗 Na matéria
> > [[P1 - Auditoria#- Documentação de Auditoria/Papéis de Trabalho.]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P1 - Auditoria.md:140` · gab. preliminar (FCC, 03/11/2026)

### Q49

> [!question]- Q49 · Auditoria · FCC 2026 (ISS Manaus, AFTM) — Modificação da opinião (NBC TA 705)
> Durante a auditoria independente das demonstrações contábeis da Delta Serviços Empresariais S.A., o auditor obteve evidência apropriada e suficiente de que determinado passivo tributário estava subavaliado em R$ 6 milhões. O auditor concluiu que a distorção era relevante, mas não generalizada para as demonstrações contábeis. A administração, embora formalmente comunicada, recusou-se a efetuar o ajuste. De acordo com a NBC TA 705 - Modificações na Opinião do Auditor Independente, o auditor independente deve emitir:
>
> (A) Opinião não modificada, tratando a distorção exclusivamente como principal assunto de auditoria.
> (B) Opinião não modificada, com parágrafo de ênfase sobre o passivo tributário.
> (C) Opinião adversa, pois toda distorção relevante exige opinião adversa.
> (D) Abstenção de opinião, pois a recusa da administração em ajustar as demonstrações caracteriza necessariamente limitação ao alcance da auditoria.
> (E) <mark style="background:#affad1">Opinião com ressalva, pois foi identificada distorção relevante, mas não generalizada, nas demonstrações contábeis.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > Distorção **relevante e não generalizada**, com evidência suficiente: opinião **com ressalva**. Adversa é para distorção generalizada; abstenção, para falta de evidência; ênfase e PAA não corrigem distorção.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Auditoria#- Opinião do Auditor Independente/Relatórios e Pareceres de Auditoria;]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P1 - Auditoria.md:395` · gab. preliminar (FCC, 03/11/2026)

### Q50

> [!question]- Q50 · Auditoria · FCC 2026 (ISS Manaus, AFTM) — Divergências entre fontes de receita
> Durante procedimento de fiscalização de ISSQN de uma empresa prestadora de serviços, o auditor-fiscal identificou os seguintes valores relativos ao mesmo exercicio:
> 1. Receitas informadas na Declaração Mensal de Serviços Eletrônica - DMS-e: R$ 4.800.000
> 2. Total das NFS-e emitidas: R$ 5.100.000
> 3. Receitas de serviços registradas na contabilidade: R$ 5.350.000
> 4. Créditos identificados nos extratos bancários: R$ 5.900.000 A empresa alegou que parte dos créditos bancários não correspondia a receitas de serviços e estavam relacionadas a transferências entre contas e empréstimos recebidos. Considerando os princípios de obtenção e avaliação de evidência previstos na NBC TA 500 - Evidência de Auditoria e os procedimentos analíticos previstos na NBC TA 520, a abordagem de auditoria mais adequada para investigar as divergências identificadas esta em:
>
> (A) Solicitar confirmação externa dos principais clientes e, uma vez recebidas as respostas, considerar encerrada a obtenção de evidências sobre as receitas, independentemente de eventuais divergências com a contabilidade, as NFS-e ou os extratos
> (B) Considerar integralmente os créditos bancários como receitas de serviços tributáveis, pois a informação obtida em extrato bancário constitui evidência externa e, por isso, dispensa a investigação da natureza dos respectivos ingressos.
> (C) Adotar exclusivamente os valores informados na DMS-e, uma vez que a declaração fiscal apresentada pelo contribuinte constitui evidência suficiente e apropriada para afastar divergências existentes em outras fontes de informação.
> (D) Limitar a fiscalização à comparação entre os valores declarados na DMS-e e os créditos bancários, pois a aplicação de procedimentos analíticos dispensa a inspeção de documentos quando forem identificadas variações relevantes.
> (E) <mark style="background:#affad1">Confrontar os valores constantes da DMS-e, das NFS-e, dos registros contábeis e dos extratos bancários, avaliar a consistência das relações entre essas informações e investigar as divergências mediante inspeção de documentos e obtenção de outras evidências apropriadas, inclusive quanto à origem dos créditos bancários, antes de concluir sobre eventual diferença tributável.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > O auditor confronta DMS-e, NFS-e, contabilidade e extratos, avalia a consistência e investiga as diferenças com inspeção e outras evidências, inclusive a origem dos créditos, antes de concluir pela omissão. Nenhuma fonte isolada encerra a questão.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Auditoria#Presunção de omissão de receitas (o Bizu marca 💣 os itens mais cobrados)]] — vizinho · presunção de omissão de receitas
> > [[P1 - Auditoria#- Evidência em Auditoria;]] — vizinho · evidência
> > **Fonte:** resolução própria · gab. preliminar (FCC, 03/11/2026)

### Q51

> [!question]- Q51 · Auditoria · FCC 2026 (ISS Manaus, AFTM) — Análise de dados e confiabilidade da informação
> Em uma auditoria fiscal de ISS, o auditor-fiscal utilizou ferramenta de análise de dados para cruzar 100% das NFS-e emitidas, as declarações mensais de ISS, os registros contábeis de receita e os recebimentos bancários da empresa fiscalizada. O sistema identificou 180 operações com divergências. Entretanto, verificou-se que parte das informações utilizadas na análise foi extraída diretamente do ERP da empresa, no qual existem campos tributários que podem ser alterados manualmente, e não havia documentação suficiente acerca dos controles utilizados para garantir a integridade e a completude da extração. Considerando os princípios da NBC TA 315 (R2) e da NBC TA 500 (R1),
>
> (A) quando toda a população é submetida a cruzamentos eletrônicos, deixam de ser necessários o julgamento profissional e a compreensão dos controles relacionados à tecnologia da informação.
> (B) a análise automatizada de 100% da população elimina o risco de auditoria e dispensa a avaliação da confiabilidade dos dados utilizados pelo sistema.
> (C) informações originadas de sistemas ERP são, por sua natureza eletrônica, sempre mais confiáveis do que evidências obtidas de fontes externas independentes.
> (D) toda divergência identificada por ferramenta de análise de dados constitui prova conclusiva de fraude tributária, dispensando procedimentos adicionais.
> (E) <mark style="background:#affad1">o uso de análise de dados pode ampliar a cobertura dos procedimentos, mas o auditor deve avaliar a relevância e a confiabilidade das informações utilizadas, compreender os riscos relacionados ao processamento e aos controles de TI e investigar as divergências identificadas antes de formar suas conclusões.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > Cruzar 100% da população amplia a cobertura, mas o auditor ainda avalia relevância e confiabilidade dos dados extraídos do ERP, entende os controles de TI e investiga as divergências. Nada disso dispensa o julgamento profissional.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Auditoria#- Evidência em Auditoria;]] — vizinho · parcial: confiabilidade da informação gerada pela entidade não consta
> > **Fonte:** resolução própria · gab. preliminar (FCC, 03/11/2026)

### Q52

> [!question]- Q52 · Auditoria · FCC 2026 (ISS Manaus, AFTM) — Independência (NBC PA 400)
> Um auditor foi designado para participar de trabalho de auditoria sobre determinada entidade ou área. Antes do início dos exames, foram identificadas circunstâncias decorrentes de interesses ou relacionamentos do auditor com pessoas envolvidas no objeto auditado, capazes de suscitar dúvidas quanto à sua independência. O auditor afirmou que tais circunstâncias não deveriam interferir no trabalho, pois se considerava tecnicamente capacitado, imparcial e convicto de que conseguiria formar suas conclusões sem sofrer qualquer influência. Tomando como referência os princípios de independência estabelecidos pela NBC PA 400, apresenta a análise mais adequada, aplicável à atuação do auditor contábil tanto em ambiente público quanto privado está em:
>
> (A) A competência técnica e a experiência profissional do auditor substituem a necessidade de avaliação de ameaças à independência, desde que existam evidências suficientes para fundamentar suas conclusões.
> (B) A independência está preservada sempre que o próprio auditor declarar que consegue atuar imparcialmente, pois a avaliação de sua independência depende exclusivamente de seu estado de espírito.
> (C) A existência de qualquer interesse ou relacionamento vinculado ao objeto auditado determina, por si só, a perda definitiva da independência, sendo vedada a avaliação da relevância da ameaça ou a adoção de medidas para tratá-la.
> (D) <mark style="background:#affad1">A independência exige tanto que o auditor mantenha julgamento profissional livre de influências indevidas quanto que evite fatos e circunstâncias que possam levar um terceiro informado e prudente a concluir que sua objetividade, integridade ou ceticismo profissional foram comprometidos; por isso, eventuais ameaças devem ser identificadas, avaliadas e adequadamente tratadas.</mark>
> (E) A aparência de independência é requisito meramente formal e secundário, pois somente a existência comprovada de influência efetiva sobre a conclusão do auditor caracteriza comprometimento da independência. 16 SEMEF-AFTM-NI-Conhec.Específicos-A01
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > Independência é de **fato** (julgamento livre) e de **aparência** (o terceiro informado não deve concluir que a objetividade foi comprometida); as ameaças são identificadas, avaliadas e tratadas. A autodeclaração não basta (B), nem toda relação elimina a independência (C).
>
> > [!info] 🔗 Na matéria
> > [[P1 - Auditoria#Normas Profissionais do Auditor Independente;]] — vizinho · parcial: a NBC PA 400 não está detalhada
> > **Fonte:** resolução própria · gab. preliminar (FCC, 03/11/2026)

### Q53

> [!question]- Q53 · Análise das DC · FCC 2026 (ISS Manaus, AFTM) — Análise horizontal
> A Cia. Beta apresentou os seguintes Balanços Patrimoniais simplificados:
> Ativo 31/12/20X1 31/12/20X2 Passivo e Patrimônio Líquido 31/12/20X1 31/12/20X2 Disponibilidades 300.000 240.000 Passivo Circulante 900.000 1.170.000 Clientes 700.000 840.000 Passivo Não Circulante 1.100.000 1.350.000 Estoques 500.000 650.000 Patrimônio Líquido 2.000.000 2.180.000 Ativo Circulante 1.500.000 1.730.000 Passivo + Patrimônio Líquido 4.000.000 4.700.000 Ativo Não Circulante 2.500.000 2.970.000 Ativo Total 4.000.000 4.700.000 Um Auditor Fiscal realizou a análise horizontal do Balanço Patrimonial, adotando os saldos de 31/12/20X1 como índice-base 100. Com base exclusivamente nas informações apresentadas, o auditor concluiu que
>
> (A) <mark style="background:#affad1">os Estoques apresentaram índice 130 e as Disponibilidades índice 80 em 20X2, evidenciando, respectivamente, crescimento de 30% e redução de 20% em relação ao exercício anterior.</mark>
> (B) o Ativo Circulante apresentou índice 130 em 20X2, enquanto o Passivo Circulante apresentou índice aproximadamente igual a 115,3..
> (C) o Ativo Total e o Patrimônio Líquido apresentaram crescimento de 17,5% entre os dois exercícios.
> (D) a conta Clientes apresentou índice 130 em 20X2, enquanto os Estoques apresentaram índice 120.
> (E) o Passivo Não Circulante apresentou crescimento de 18,8%, percentual idêntico ao crescimento do Ativo Não Circulante.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > Estoques: 650/500 = **130** (+30%); disponibilidades: 240/300 = **80** (−20%). **(B)** AC = 115,3 e PC = 76,9; **(C)** o PL caiu; **(D)** clientes = 120 e estoques = 130; **(E)** PNC caiu 18,5%.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Contabilidade Geral#Análise Vertical e Horizontal]] — marcado (callout `Prova anterior`)
> > **Fonte:** resolução própria (conta) · cofre `MATERIAS/P1 - Contabilidade Geral.md:314` · gab. preliminar (FCC, 03/11/2026)

### Q54

> [!question]- Q54 · Análise das DC · FCC 2026 (ISS Manaus, AFTM) — Análise vertical da DRE
> A Cia. Alfa apresentou a seguinte Demonstração do Resultado do Exercício relativa ao exercício de 20X1:
> Demonstração do Resultado R$ Receita Bruta de Vendas 5.000.000 (-) Devoluções de Vendas (200.000) (-) Tributos incidentes sobre vendas (800.000) Receita Líquida de Vendas 4.000.000 (—) Custo das Mercadorias Vendidas (2.600.000) Lucro Bruto 1.400.000 (-) Despesas com Vendas (320.000) (-) Despesas Administrativas (480.000) (-) Resultado Financeiro Líquido (160.000) (+) Outras Receitas Operacionais 80.000 Lucro antes do IR e da CSLL 520.000 Um auditor realizou a análise vertical da Demonstração do Resultado, adotando a Receita Líquida de Vendas como base igual a 100%. Com base exclusivamente nas informações apresentadas, o auditor concluiu que
>
> (A) o Resultado Financeiro Líquido representa 4% da Receita Líquida de Vendas e aumentou o Lucro antes do IR e da CSLL em R$ 160.000
> (B) o Custo das Mercadorias Vendidas representa 52% da Receita Líquida de Vendas, enquanto o Lucro Bruto representa 28%.
> (C) <mark style="background:#affad1">o Custo das Mercadorias Vendidas representa 65% da Receita Líquida de Vendas, o Lucro Bruto representa 35%, as Despesas Administrativas representam 12% e o Lucro antes do IR e da CSLL representa 13%.</mark>
> (D) o Custo das Mercadorias Vendidas representa 65% da Receita Líquida de Vendas e a margem bruta da companhia corresponde a 65%.
> (E) as Despesas com Vendas e as Despesas Administrativas representam, conjuntamente, 16% da Receita Líquida de Vendas.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > Base receita líquida 4.000: CMV 2.600 = **65%**, lucro bruto **35%**, administrativas 480 = **12%**, LAIR 520 = **13%**. **(A)** o resultado financeiro reduziu o lucro; **(B)** usa a receita bruta; **(D)** margem bruta é 35%; **(E)** vendas + administrativas = 20%.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Contabilidade Geral#Análise Vertical e Horizontal]] — marcado (callout `Prova anterior`)
> > **Fonte:** resolução própria (conta) · cofre `MATERIAS/P1 - Contabilidade Geral.md:313` · gab. preliminar (FCC, 03/11/2026)

### Q55

> [!question]- Q55 · Análise das DC · FCC 2026 (ISS Manaus, AFTM) — Ciclo operacional e ciclo de caixa
> A Cia. Industrial Ômega apresentou, em determinado exercício social, as seguintes informações relativas ao seu ciclo operacional:
> Informação Indicador Prazo médio de estocagem de matérias-primas 30 dias Prazo médio de fabricação 30 dias Prazo médio de estocagem dos produtos acabados 20 dias Giro das contas a receber de clientes 9 vezes ao ano Giro das contas a pagar a fornecedores 12 vezes ao ano Considere, para fins de cálculo, um exercício de 360 dias e admita que o giro das contas a receber e o giro das contas a pagar sejam convertidos em prazos médios pela relação entre 360 dias e o respectivo número de rotações anuais. Com base nessas informações,
>
> (A) o giro das contas a receber de 9 vezes ao ano corresponde a um prazo médio de cobrança de 40 dias, enquanto o giro das contas a pagar de 12 vezes ao ano corresponde a um prazo médio de pagamento de 45 dias.
> (B) <mark style="background:#affad1">o prazo médio de cobrança é de 40 dias, o ciclo operacional é de 120 dias, o ciclo de caixa é de 90 dias e o giro de caixa corresponde a 4 vezes ao ano.</mark>
> (C) o prazo médio de cobrança é de 30 dias, o ciclo operacional é de 110 dias e o ciclo de caixa é de 80 dias.
> (D) o prazo médio de pagamento a fornecedores e de 30 dias e, por integrar o ciclo operacional, deve ser somado aos demais prazos, resultando em ciclo operacional de 150 dias.
> (E) o ciclo operacional é de 120 dias e o ciclo de caixa também é de 120 dias, pois o prazo concedido pelos fornecedores não interfere no período durante o qual os recursos da empresa permanecem comprometidos com suas operações.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > PMR = 360/9 = 40; PMP = 360/12 = 30. Ciclo operacional = 30 + 30 + 20 + 40 = **120**; ciclo de caixa = 120 − 30 = **90**; giro de caixa = 360/90 = **4**.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Contabilidade Geral#Ciclo Operacional e Ciclo Financeiro]] — marcado (callout `Prova anterior`)
> > **Fonte:** resolução própria (conta) · cofre `MATERIAS/P1 - Contabilidade Geral.md:405` · gab. preliminar (FCC, 03/11/2026)

### Q56

> [!question]- Q56 · Análise das DC · FCC 2026 (ISS Manaus, AFTM) — Alongar dívida: CCL e custo
> A Cia. Horizonte apresenta, em 31/12/20X1, a seguinte estrutura financeira de curto prazo:
> Ativo Circulante R$ Passivo Circulante R$ Caixa e equivalentes 300.000 Fornecedores 500.000 Clientes 900.000 Empréstimos bancários 800.000 Estoques 1.200.000 Outras obrigações 500.000 Total 2.400.000 Total 1.800.000 Com o objetivo de aumentar sua segurança financeira, a companhia renegociou R$ 600.000 dos empréstimos bancários de curto prazo, transferindo integralmente seu vencimento para o longo prazo. Admita que:
> 1. não ocorreram outras alterações patrimoniais.
> 2. a dívida de curto prazo possui custo anual de 9%.
> 3. a nova dívida de longo prazo possui custo anual de 15%.
> 4. sejam desconsiderados efeitos tributários. Com relação aos efeitos da renegociação sobre o capital de giro da companhia, o Capital Circulante Líquido
>
> (A) diminui de R$ 600.000 para zero, porque a utilização de capital de longo prazo reduz os recursos disponíveis para financiar o Ativo Circulante.
> (B) <mark style="background:#affad1">aumenta de R$ 600.000 para R$ 1.200.000, enquanto o custo financeiro anual relativo aos R$ 600.000 renegociados aumenta em R$ 36.000, caracterizando maior segurança financeira acompanhada de maior custo de financiamento.</mark>
> (C) permanece em R$ 600.000, pois a renegociação apenas transfere a dívida entre grupos do passivo.
> (D) aumenta para R$ 1.800.000, pois todo o saldo remanescente do Passivo Circulante passa a ser financiado por recursos de longo prazo.
> (E) aumenta em R$ 600.000 e o custo financeiro anual da dívida renegociada diminui em R$ 36.000.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > CCL antes: 2.400 − 1.800 = 600; depois: 2.400 − 1.200 = **1.200**. Custo: (15% − 9%) × 600 = **+36.000** por ano. Mais folga, mais custo.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Contabilidade Geral#Capital de Giro e Necessidade de Capital de Giro (NCG)]] — marcado (callout `Prova anterior`)
> > **Fonte:** resolução própria (conta) · cofre `MATERIAS/P1 - Contabilidade Geral.md:409` · gab. preliminar (FCC, 03/11/2026)

### Q57

> [!question]- Q57 · Análise das DC · FCC 2026 (ISS Manaus, AFTM) — Estrutura de capital
> A Cia. Delta apresenta a seguinte estrutura patrimonial ao final de 20X1:
> Fonte de financiamento R$ Passivos de funcionamento 18.000.000 Passivos onerosos 30.000.000 Patrimônio Líquido 32.000.000 Total do Ativo 80.000.000 Com base exclusivamente nessas informações,
>
> (A) os capitais de terceiros representam 40% do Ativo Total, enquanto os recursos próprios correspondem a 60%, razão pela qual o indice de endividamento é interior a 1,0.
> (B) o índice de endividamento é de 93,75%, a dependência financeira é de 37,5% e a independência financeira é de 40%.
> (C) <mark style="background:#affad1">o índice de endividamento é de 150%, a dependência financeira é de 60%, a independência financeira é de 40% e os passivos onerosos correspondem a 62,5% dos capitais de terceiros.</mark>
> (D) o índice de endividamento é de 60%, a dependência financeira é de 150% e os recursos próprios representam 40% do financiamento total da companhia.
> (E) o índice de endividamento é de 150%, a independência financeira é de 60% e os passivos de funcionamento representam 37,5% do Ativo Total. 18 SEMEF-AFTM-NI-Conhec.Específicos-A01
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > Capital de terceiros = 18 + 30 = 48 milhões. Endividamento (CT/PL) = 48/32 = **150%**; dependência (CT/AT) = **60%**; independência (PL/AT) = **40%**; onerosos/CT = 30/48 = **62,5%**.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Contabilidade Geral#Análise das demonstrações]] — marcado (callout `Prova anterior`)
> > **Fonte:** resolução própria (conta) · cofre `MATERIAS/P1 - Contabilidade Geral.md:302` · gab. preliminar (FCC, 03/11/2026)

### Q58

> [!question]- Q58 · Análise das DC · FCC 2026 (ISS Manaus, AFTM) — Análise horizontal e vertical conjuntas
> A Cia. Prisma apresentou as seguintes informações extraídas de suas demonstrações contábeis referentes aos exercícios de 20X1 e 20X2:
> Balanço Patrimonial Ativo 20X1 (R$ mil) 20X2 (R$ mil) Caixa e equivalentes de caixa 500 350 Clientes 1.000 1.500 Estoques 800 1.040 Ativo Circulante 2.300 2.890 Ativo Não Circulante 3.700 4.110 Ativo Total 6.000 7.000 Demonstração do Resultado Passivo e Patrimônio Líquido 20X1 (R$ mil) 20X2 (R$ mil) Passivo Circulante 1.500 2.250 Passivo Não Circulante 1.500 1.650 Patrimônio Líquido 3.000 3.100 Total 6.000 7.000 Demonstração do Resultado DRE 20X1 (R$ mil) 20X2 (R$ mil) Receita Líquida de Vendas 5.000 6.000 (-) Custo dos Produtos Vendidos (3.000) (3.900) Lucro Bruto 2.000 2.100 (-) Despesas com vendas e administrativas (1.000) (1.200) (-) Despesas Financeiras (300) (450) Lucro antes do IR e da CSLL 700 450 Um Auditor Contábil, ao examinar conjuntamente a evolução patrimonial e o desempenho da companhia entre 20X1 e 20X2, deverá concluir que:
>
> (A) a redução de 30% nas disponibilidades foi compensada pelo crescimento do Ativo Circulante, fazendo com que o Capital Circulante Líquido aumentasse de R$ 800 mil para R$ 1.390 mil.
> (B) o crescimento de 20% da receita líquida foi acompanhado de melhora da margem bruta, que passou de 40% para 42,5%, e de aumento do Capital Circulante Líquido.
> (C) o endividamento total da companhia aumentou 10%, exclusivamente em decorrência do crescimento do Passivo Não Circulante, uma vez que o Passivo Circulante permaneceu proporcionalmente estável.
> (D) a receita líquida cresceu 20%, mas o lucro bruto apresentou redução de 5%, enquanto as despesas financeiras aumentaram 50%, justificando integralmente a redução do resultado antes dos tributos.
> (E) <mark style="background:#affad1">embora a receita líquida tenha aumentado 20%, Clientes e Estoques cresceram, respectivamente, 50% e 30%; simultaneamente, a margem bruta caiu de 40% para 35% e o Capital Circulante Líquido reduziu de R$ 800 mil para R$ 640 mil.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > Receita +20% (5.000 → 6.000); clientes 1.000 → 1.500 (+50%); estoques 800 → 1.040 (+30%); margem bruta 40% → 35%; CCL 2.300 − 1.500 = 800 → 2.890 − 2.250 = **640**.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Contabilidade Geral#Análise Vertical e Horizontal]] — marcado (callout `Prova anterior`)
> > **Fonte:** resolução própria (conta; tabela lida no OCR) · gab. preliminar (FCC, 03/11/2026)

### Q59

> [!question]- Q59 · Análise das DC · FCC 2026 (ISS Manaus, AFTM) — Alavancagem financeira
> A Cia. Sigma apresentou, durante determinado exercício social, os seguintes valores médios de investimento e financiamento:
> Estrutura patrimonial média R$ Investimento total 10.000.000 Passivo oneroso 4.000.000 Patrimônio Líquido 6.000.000 Os resultados do exercício, já considerados os efeitos do imposto de renda, foram:
> Resultado R$ Lucro operacional líquido do IR 1.500.000 Despesas financeiras líquidas do IR (400.000) Lucro líquido 1.100.000 Com base nas informações apresentadas,
>
> (A) <mark style="background:#affad1">o ROI é de 15%, o custo da dívida é de 10%, o RSPL é aproximadamente 18,33% e o GAF é aproximadamente 1,22, evidenciando efeito favorável da alavancagem financeira.</mark>
> (B) o Grau de Alavancagem Financeira (GAF) é igual a 0,67, correspondente à relação entre o Passivo Oneroso e o Patrimônio Líquido, indicando alavancagem financeira desfavorável.
> (C) o Retorno Sobre o Investimento (ROI) é de 15% e o custo da dívida é de 10%; como o custo da dívida é positivo, a utilização de capital de terceiros reduz necessariamente o retorno dos acionistas, resultando em GAF inferior a 1.
> (D) o Retorno Sobre o Patrimônio Líquido (RSPL) é de 15%, pois o lucro operacional representa o resultado produzido pelo capital próprio, e o GAF é igual a 1.
> (E) o custo da dívida é de aproximadamente 6,67%, pois as despesas financeiras líquidas devem ser relacionadas ao Patrimônio Líquido, e não ao passivo oneroso.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > ROI = 1.500/10.000 = **15%**; custo da dívida = 400/4.000 = **10%**; RSPL = 1.100/6.000 ≈ **18,33%**; GAF = 18,33/15 ≈ **1,22**: alavancagem favorável, porque o ROI supera o custo da dívida.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Contabilidade Geral#Alavancagem Operacional × Alavancagem Financeira]] — marcado (callout `Prova anterior`)
> > **Fonte:** resolução própria (conta) · gab. preliminar (FCC, 03/11/2026)

### Q60

> [!question]- Q60 · Análise das DC · FCC 2026 (ISS Manaus, AFTM) — Classificação de adiantamento de cliente
> A Cia. Métrica Serviços Empresariais S.A., que presta serviços de consultoria e gestão administrativa a outras empresas, apresentou o seguinte Balanço Patrimonial sintético em 31/12/20X1:
> Ativo R$ mil Passivo e Patrimônio Líquido R$ mil Ativo Circulante 6.800 Passivo Circulante 4.500 Ativo Não Circulante 9.200 Passivo Não Circulante 5.500 Patrimônio Líquido 6.000 Total do Ativo 16.000 Total do Passivo + PL 16.000 Durante os procedimentos de auditoria, constatou-se que, entre as obrigações registradas no Passivo Não Circulante, havia R$ 1.400 mil de adiantamentos recebidos de clientes referentes a contratos de prestação de serviços. Os respectivos serviços ainda não haviam sido prestados em 31/12/20X1 e, conforme os contratos firmados, serão integralmente executados até 30/09/20X2. O ciclo operacional normal da companhia é inferior a 12 meses. Considere que o reconhecimento da obrigação pelo recebimento antecipado está correto e que o único problema identificado pelo auditor é sua classificação entre circulante e não circulante. Após a correção da classificação contábil,
>
> (A) a classificação no Passivo Não Circulante deve ser mantida, pois adiantamentos de clientes somente integram o Passivo Circulante quando houver obrigação de restituição em dinheiro no exercício seguinte.
> (B) a reclassificação dos R$ 1.400 mil para o Passivo Circulante elevará o Passivo Total da companhia de R$ 10.000 mil para R$ 11.400 mil e reduzirá o Patrimônio Líquido de R$ 6.000 mil para R$ 4.600 mil.
> (C) os R$ 1.400 mil deverão ser reconhecidos como receita de serviços, reduzindo o Passivo Não Circulante e aumentando o Patrimônio Líquido no mesmo valor.
> (D) os R$ 1.400 mil deverão ser transferidos para o Passivo Circulante, mas o Capital Circulante Líquido permanecerá inalterado, uma vez que a reclassificação não modifica o valor total das obrigações da companhia.
> (E) <mark style="background:#affad1">os R$ 1.400 mil deverão ser transferidos do Passivo Não Circulante para o Passivo Circulante, que passará a R$ 5.900 mil; o Passivo Não Circulante será reduzido para R$ 4.100 mil, sem alteração do Passivo Total, do Patrimônio Líquido ou do resultado do exercício.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > A obrigação vence até 30/09/20X2, dentro de 12 meses: vai ao **circulante**. PC = 4.500 + 1.400 = **5.900**; PNC = **4.100**; passivo total, PL e resultado não mudam. **(D)** o CCL cai, porque o PC aumenta.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Contabilidade Avançada e de Custos#- Apresentação das Demonstrações Contábeis (CPC 26);]] — marcado (callout `Prova anterior`)
> > **Fonte:** resolução própria (conta) · cofre `MATERIAS/P2 - Contabilidade Avançada e de Custos.md:3033` · gab. preliminar (FCC, 03/11/2026)
