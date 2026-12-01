---
tipo: caderno-tec
data: 2026-11-15
idCaderno: 108835908
caderno: "FLUÊNCIA DE DADOS - Completo - FCC (Fiscal 4.0) VINTEUM - BD"
materia: Fluência de Dados BD
questoes: 86
banca: "FCC"
bancas: {"FCC": 86}
ano_min: 2018
ano_max: 2026
fiscal_pct: 48
pontos: "[[Questoes/Pontos/2026-11-15 FLUÊNCIA DE DADOS - Completo - FCC (Fiscal 4.0) VINTEUM - BD]]"
---
# Caderno — FLUÊNCIA DE DADOS - Completo - FCC (Fiscal 4.0) VINTEUM - BD (15/11/2026)

Texto do TEC, gravado por `PY/tec-caderno-nota.py` para a `/absorver-caderno` montar itens combinados. Não edite à mão: regerar sobrescreve. O ponto cobrado de cada questão fica na nota de [[Questoes/Pontos/2026-11-15 FLUÊNCIA DE DADOS - Completo - FCC (Fiscal 4.0) VINTEUM - BD|pontos]].

Status: sem resposta 86. Bancas: FCC 86.

## Consultas e Comandos em SQL (37)

### Q40 · #3905722 · FCC Analista do Ministério Público de Sergipe 2026 · sem resposta

Atenção: A tabela Processos deve ser utilizada para resolver a questão seguinte.

A tabela Processos armazena informações sobre processos judiciais e possui os campos id, classe (trabalhista, penal etc), status (ativo, inativo, encerrado etc) e valor (custas associadas).

Em um sistema de gestão processual existem duas tabelas:

Processo (id_processo, numero_processo)
Decisao (id_decisao, id_processo, descricao)

O campo id_processo na tabela Decisao é uma chave estrangeira que referencia o campo id_processo da tabela Processo, garantindo o vínculo entre cada decisão e o processo correspondente. Um analista precisa listar apenas os processos que já possuem pelo menos uma decisão registrada na tabela Decisao, sem repetições. Em condições ideais, o comando SQL que realiza esta tarefa é:

- **A)** SELECT p.numero_processo FROM Processo p LEFT JOIN Decisao d ON p.id_processo = d.id_processo WHERE d.id_processo IS NULL;
- **B)** SELECT p.numero_processo FROM Processo p WHERE EXISTS(SELECT 1 FROM Decisao d WHERE d.id_processo=p.id_processo);
- **C)** SELECT p.numero_processo FROM Processo p JOIN Decisao d ON p.id_processo = d.id_processo;
- **D)** SELECT p.numero_processo FROM Processo p WHERE p.id_processo IN (SELECT 1 FROM Decisao);
- **E)** SELECT DISTINCT d.descricao FROM Decisao d WHERE d.id_processo IS NOT NULL;

Gabarito: sem gabarito confiável

### Q41 · #3820940 · FCC Analista em Gestão de Tecnologia da Informação e Comunicação (ATI) 2026 · sem resposta

Um administrador de banco de dados está escrevendo uma consulta SQL em um banco de dados relacional aberto e em condições ideais, com objetivo de retornar o sobrenome de todos os funcionários cuja sequência de caracteres ana apareça em qualquer posição dentro do valor (exemplos: anastacia, Mariana, Joanaci). À cláusula WHERE correta, no padrão SQL ANSI, para realizar essa filtragem é: WHERE sobrenome

- **A)** LIKE 'ana'
- **B)** CONTAINS 'ana'
- **C)** LIKE 'ana %'
- **D)** CONTAINS '*ana*'
- **E)** LIKE '%ana%'

Gabarito: sem gabarito confiável

### Q42 · #3847048 · FCC Auditor Fiscal de Receita Estadual (SEFAZ SP) 2026 · sem resposta

Uma equipe de fiscalização deseja gerar um relatório priorizando contribuintes cujo volume de NF-e emitidas seja atípico. A tabela nfe contém, entre outras, as colunas contribuinte_id e qtd_emitidas. Deseja-se listar os contribuintes cuja quantidade emitida no mês seja maior que 5000 ou menor que 10, ordenando a saída do maior para o menor valor de qtd_emitidas.

O comando SQL que atende ao requisito é:

SELECT contribuinte_id,

- **A)** qtd_emitidas FROM nfe WHERE qtd_emitidas > 5000 OR qtd_emitidas < 10 ORDER BY qtd_emitidas DESC;
- **B)** qtd_emitidas FROM nfe WHERE NOT (qtd_emitidas > 5000 OR qtd_emitidas < 10) ORDER BY qtd_emitidas DESC;
- **C)** qtd_emitidas FROM nfe WHERE qtd_emitidas > 5000 AND qtd_emitidas < 10 ORDER BY qtd_emitidas DESC;
- **D)** MAX(qtd_emitidas) AS qtd_emitidas FROM nfe WHERE qtd_emitidas > 5000 OR qtd_emitidas < 10 GROUP BY contribuinte_id;
- **E)** qtd_emitidas FROM nfe WHERE qtd_emitidas BETWEEN 10 AND 5000 ORDER BY qtd_emitidas;

Gabarito: sem gabarito confiável

### Q44 · #3852703 · FCC Analista Ministerial (MPE AP) 2026 · sem resposta

No sistema de controle processual de um Ministério Público, em um banco de dados MySQL aberto e em condições ideais, existe a tabela processo, definida abaixo:

CREATE TABLE processo (
id INT AUTO_INCREMENT PRIMARY KEY,
numero VARCHAR(20),
tipo VARCHAR(50)
);

Um técnico precisa registrar dois novos processos: um de número "2025-00123", do tipo "Criminal", e outro de número "2025-00124", do tipo "Cível".

O comando SQL correto e válido para inserir esses registros é:

- **A)** INSERT processo VALUES (1, '2025-00123', 'Criminal'), (2, '2025-00124', 'Cível');
- **B)** INSERT INTO processo (id, numero, tipo) VALUES (1, '2025-00123', 'Criminal'), (2, '2025-00124', 'Cível');
- **C)** INSERT INTO processo (numero, tipo) VALUES ('2025-00123', 'Criminal'), ('2025-00124');
- **D)** INSERT INTO processo VALUES (DEFAULT, '2025-00123', 'Criminal'), (DEFAULT, '2025-00124', 'Cível');
- **E)** INSERT INTO processo (id, numero, tipo) (DEFAULT, '2025-00123', 'Criminal'), (DEFAULT, '2025-00124', 'Cível');

Gabarito: sem gabarito confiável

### Q45 · #3905736 · FCC Analista do Ministério Público de Sergipe 2026 · sem resposta

Uma analista deseja elaborar um relatório com registros consolidados e, para isso, criou a seguinte consulta SQL:

SELECT numero, 'Inquérito' AS tipo FROM InqueritoPolicial
UNION
SELECT numero, 'Procedimento' AS tipo FROM ProcedimentoAdministrativo;

Em condições ideais, considerando o funcionamento do operador UNION, essa consulta

- **A)** retornará os dados mantendo separados os resultados de cada SELECT, sem mesclá-los.
- **B)** unirá os resultados retornando todos os registros, inclusive os duplicados, já que não há cláusula DISTINCT explícita.
- **C)** retornará apenas os números que estiverem presentes em ambas as tabelas, funcionando como uma interseção.
- **D)** retornará os números de inquéritos e procedimentos em um único conjunto, eliminando registros duplicados de forma implícita.
- **E)** ordenará os resultados automaticamente pelo campo Inquérito, pois UNION impõe ordenação alfabética por padrão.

Gabarito: sem gabarito confiável

### Q46 · #3863371 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Em um processo anual de consolidação de arrecadação, totais de ICMS por município devem ser inseridos em uma tabela histórica a partir da tabela operacional, garantindo consistência do agregado no momento da inserção. A abordagem SQL no Oracle que melhor atende ao requisito é INSERT

- **A)** ALL sem agregação, delegando totalização para relatórios posteriores.
- **B)** INTO ... SELECT ... com GROUP BY por município para gerar uma linha por município.
- **C)** com subconsulta correlacionada no SELECT retornando múltiplas linhas por município.
- **D)** INTO ... SELECT ... com SUM(...) OVER(PARTITION BY município) mantendo todas as linhas.
- **E)** linha a linha por cursor implícito para cada município encontrado.

Gabarito: sem gabarito confiável

### Q47 · #3863402 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Em uma SEFAZ, a tabela PAGAMENTO_ICMS possui valores pagos por contribuinte e exercício, e a necessidade de retornar apenas contribuintes cujo pagamento em um exercício seja maior que a média do próprio exercício, calculada dinamicamente. Nesse caso, a construção SQL que atende corretamente ao que se deseja é

- **A)** subquery correlacionada no WHERE comparando o valor com a média do mesmo exercício.
- **B)** subquery escalar no SELECT que calcula a média, substituindo a necessidade de filtragem.
- **C)** subquery no FROM que calcula média global e compara sem separar por exercício.
- **D)** AVG(...) OVER(...) aplicado diretamente na cláusula WHERE da mesma consulta.
- **E)** HAVING sem GROUP BY para restringir pagamentos acima da média do exercício.

Gabarito: sem gabarito confiável

### Q48 · #3863406 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Em uma data warehouse em que ARRECADACAO_ICMS registra valores mensais por contribuinte e exercício, e sendo necessário exibir cada mês mantendo a granularidade, mas também o total anual por contribuinte em cada linha, a abordagem mais adequada é utilizar SUM(valor_icms)

- **A)** OVER(PARTITION BY exercicio) e filtrar contribuinte em etapa posterior.
- **B)** em subconsulta correlacionada por mês para simular janela analítica, pois reduz a complexidade.
- **C)** OVER() para retornar o total geral do estado em todas as linhas.
- **D)** OVER(PARTITION BY contribuinte_id, exercicio) para total anual por contribuinte.
- **E)** OVER(ORDER BY exercicio) para total anual isolado por contribuinte.

Gabarito: sem gabarito confiável

### Q49 · #3863386 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Considere a descontinuidade de um módulo tributário após mudança normativa e a necessidade de remover definitivamente uma tabela de arrecadação e seus dados do esquema Oracle, respeitando regras de DDL. Nesse caso, a ação mais adequada é

- **A)** executar TRUNCATE TABLE para remover a definição do objeto do dicionário.
- **B)** criar outra tabela com o mesmo nome para sobrescrever a existente.
- **C)** executar ALTER TABLE para limpar os dados e remover a definição do objeto.
- **D)** executar DROP TABLE para remover a tabela e seus dados do banco.
- **E)** executar DELETE sem WHERE para eliminar a estrutura e os metadados.

Gabarito: sem gabarito confiável

### Q50 · #3863379 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Deseja-se obter a apuração do total de ICMS por município e, a partir desse resultado intermediário, retornar apenas municípios cujo total esteja acima da média estadual, usando SQL Oracle com legibilidade e reúso do resultado agregado. Para isso, a estrutura adequada deve usar

- **A)** Common Table Expression (WITH) para total por município e, na consulta final, filtrar por comparação com a média.
- **B)** SUM e AVG na mesma lista SELECT sem separar níveis de agregação.
- **C)** HAVING com subconsulta que referencia a própria consulta agregada sem CTE.
- **D)** subconsulta correlacionada no SELECT para recalcular o total de cada município em cada linha.
- **E)** GROUP BY e aplicar WHERE comparando diretamente com AVG(total) no mesmo nível.

Gabarito: sem gabarito confiável

### Q51 · #3823796 · FCC Gestor Governamental - Planejamento, Orçamento e Gestão (SEPLAG PE) 2026 · sem resposta

Considere que no banco de dados relacional da SEPLAG, instalado e funcionando em condições ideais, foi criada a tabela metas_planejamento e alguns dados adicionais foram nela inseridos, conforme mostram os comandos SQL abaixo.

CREATE TABLE metas_planejamento (
id INTEGER PRIMARY KEY,
descricao VARCHAR(30),
valor_previsto NUMERIC(10,2)
);

INSERT INTO metas_planejamento (id, descricao, valor_previsto) VALUES
(1, 'Digitalização de Documentos', 500000.00),
(2, 'Sistema de Compras Integrado', 1200000.00),
(3, 'Capacitação de Funcionários', 300000.00),
(4, 'Implantação de BI', 900000.00),
(5, 'Modernização de Infraestrutura', 1500000.00);

Um Gestor de planejamento executou um comando SQL que apresentou o seguinte resultado:

descricao valor_previsto

- - - - - - - - - - - - - - - - - - - - - - - - -

Sistema de Compras Integrado 1200000.00
Implantação de BI 900000.00
Modernização de Infraestrutura 1500000.00

O comando SQL executado pelo Gestor foi:

- **A)** SELECT descricao, valor_previsto FROM metas_planejamento WHERE valor_previsto > (SELECT SUM(valor_previsto)/COUNT() FROM metas_planejamento);
- **B)** SELECT descricao, valor_previsto FROM metas_planejamento WHERE valor_previsto > MEDIA(valor_previsto);
- **C)** SELECT descricao, valor_previsto FROM metas_planejamento WHERE valor_previsto > (SELECT MEDIA(valor_previsto) FROM metas_planejamento);
- **D)** SELECT descricao, valor_previsto FROM metas_planejamento WHERE valor_previsto > (SELECT AVG(valor_previsto) FROM metas_planejamento);
- **E)** SELECT descricao, valor_previsto FROM metas_planejamento HAVING valor_previsto > (SELECT MAX(valor_previsto) FROM metas_planejamento);

Gabarito: sem gabarito confiável

### Q52 · #3863377 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Um data warehouse relaciona NF-e (tabela T_NFE) a registros de pagamento (tabela T_PAGAMENTO, referenciada no SQL pelo alias p), com a necessidade de listar todas as NF-e autorizadas mesmo quando não exista pagamento associado e considere apenas pagamentos cuja coluna situacao esteja com valor 'CONFIRMADO'. Nesse caso, a forma de impor a condição sobre p.situacao sem eliminar NF-e sem pagamento é

- **A)** usar RIGHT JOIN preservando T_PAGAMENTO e filtrar p.situacao no WHERE.
- **B)** usar FULL OUTER JOIN e filtrar p.situacao no WHERE para manter o conjunto.
- **C)** aplicar p.situacao = 'CONFIRMADO' na cláusula ON do LEFT JOIN com T_PAGAMENTO.
- **D)** aplicar p.situacao = 'CONFIRMADO' na cláusula WHERE após o LEFT JOIN.
- **E)** substituir o LEFT JOIN por INNER JOIN e manter o predicado no ON.

Gabarito: sem gabarito confiável

### Q53 · #3863374 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Em uma consulta para totalizar ICMS por município e retornar apenas municípios cujo total agregado ultrapasse um limite legal, considerando a ordem de avaliação das cláusulas SQL, a cláusula usada para filtrar resultados agregados após o agrupamento é

- **A)** DISTINCT, por eliminar automaticamente grupos abaixo do limite.
- **B)** SELECT, por aplicar predicados condicionais depois do GROUP BY.
- **C)** HAVING, por restringir grupos com base em funções de agregação.
- **D)** WHERE, por avaliar condições após a agregação por município.
- **E)** ORDER BY, por remover grupos que não atendem ao limite ao ordenar.

Gabarito: sem gabarito confiável

### Q54 · #3905717 · FCC Analista do Ministério Público de Sergipe 2026 · sem resposta

Atenção: A tabela Processos deve ser utilizada para resolver a questão seguinte.

A tabela Processos armazena informações sobre processos judiciais e possui os campos id, classe (trabalhista, penal etc), status (ativo, inativo, encerrado etc) e valor (custas associadas).

Com o objetivo de permitir que, em um único arquivo .sql, seja possível criar e preencher a base de dados de Audiências e Juízes e depois obter um relatório consolidado de audiências concluídas por juiz, uma analista elaborou o script SQL abaixo.

CREATE TABLE Juizes (
id INT PRIMARY KEY,
nome VARCHAR(100)
);

CREATE TABLE Audiencias (
id INT PRIMARY KEY,
juiz_id INT,
status VARCHAR(20),
FOREIGN KEY (juiz_id) REFERENCES Juizes(id)
);

INSERT INTO Juizes (id, nome) VALUES (1, 'Juiz Carlos');
INSERT INTO Juizes (id, nome) VALUES (2, 'Juiza Maria');
INSERT INTO Juizes (id, nome) VALUES (3, 'Juiz Paulo');

INSERT INTO Audiencias (id, juiz_id, status) VALUES (1, 1, 'Concluída');
INSERT INTO Audiencias (id, juiz_id, status) VALUES (2, 1, 'Concluída');
INSERT INTO Audiencias (id, juiz_id, status) VALUES (3, 2, 'Pendente');
INSERT INTO Audiencias (id, juiz_id, status) VALUES (4, 2, 'Concluída');
INSERT INTO Audiencias (id, juiz_id, status) VALUES (5, 3, 'Concluída');
INSERT INTO Audiencias (id, juiz_id, status) VALUES (6, 3, 'Concluída');

CREATE VIEW Relatorio_Audiencias AS
SELECT j.nome AS juiz, COUNT(*) AS total_concluidas
FROM Audiencias a
JOIN Juizes j ON a.juiz_id = j.id
WHERE a.status = 'Concluída'
GROUP BY j.nome
HAVING COUNT(*) > 1;

Considerando que esse script foi executado em sua totalidade e em condições ideais, após a consulta SELECT * FROM Relatorio_Audiencias; o resultado apresenta

- **A)** “Juiz Carlos” com 2 e “Juiz Paulo” com 2 audiências concluídas.
- **B)** nenhum juiz, pois a cláusula HAVING exclui todos.
- **C)** apenas “Juíza Maria” com 1 audiência concluída.
- **D)** todos os juízes com pelo menos 1 audiência concluída.
- **E)** “Juiz Carlos” com 2, “Juíza Maria” com 1 e “Juiz Paulo” com 2 audiências concluídas.

Gabarito: sem gabarito confiável

### Q55 · #3361759 · FCC Analista (Pref SP) 2025 · sem resposta

Para atender aos requisitos de um departamento municipal de produtos agrícolas sobre a movimentação temporal entre locais dos produtos estocados, uma Analista criou e populou as seguintes tabelas Fato e Dimensões usando o modelo snowflake:

Tabela Fato:
CREATE TABLE FatoEstoque (
id INT PRIMARY KEY,
data DATE,
local_id INT,
produto_id INT,
volume lNT
);

Tabelas Dimensões:
CREATE TABLE DimLocal (
local_id INT PRIMARY KEY,
nome_ local VARCHAR(100),
endereco VARCHAR(255)
);
CREATE TABLE DimProduto (
produto_ id INT PRIMARY KEY,
nome_produto VARCHAR(100),
categoria VARCHAR(100)
);
CREATE TABLE DimData (
data DATE PRIMARY KEY,
ano INT,
mes INT,
dia INT
);

A seguir, ela escreveu corretamente a seguinte consulta SQL, que somou os produtos estocados em cada local para os anos de 2023 e 2024 e ordenou os resultados do local mais movimentado para o menos movimentado:

- **A)** SELECT l. nome_ local, SUM ( f . volume) AS total_ volume FROM FatoEstoque f JOIN DimLocal l LIKE f . local id = l . local id JOIN DimData d LIKE f . dat a = d .data WHERE d . ano SUM (2023, 2024) GROUP BY l . nome local ORDER BY total_volume DESC;
- **B)** SELECT l. nome_ local, ON(f.volume) AS total_ volume FROM FatoEstoque f JOIN DimLocal l ON f . local id = l. local id JOIN DimData d ON f .data = d .data WHERE d . ano MAX(2023, 2024) GROUP BY l . nome local ORDER BY total_volume DESC;
- **C)** SELECT l. nome_ local, FOR ( f . volume) AS total volume FROM FatoEstoque f JOIN DimLocal l WITH f . local id = l. local id JOIN DimData d WITH f . data = d .data WHERE d . ano IN (2023, 2024) GROUP BY l . nome local ORDER BY total_volume DESC;
- **D)** SELECT l. nome_ local, SUM (f . volume) AT total volume FROM FatoEstoque f JOIN DimLocal l IN f . local- id = l . local-id JOIN DimData d IN f . data = d . data WHERE d . ano SUM(2023, 2024) GROUP BY l . nome local ORDER BY total_volume DESC;
- **E)** SELECT l. nome_ local, SUM ( f . volume) AS total volume FROM FatoEstoque f JOIN DimLocal l ON f . local id = l. local id JOIN DimData d ON f .data = d .data WHERE d . ano IN (2023, 2024) GROUP BY l . nome local ORDER BY total_volume DESC;

Gabarito: sem gabarito confiável

### Q56 · #3561369 · FCC Auditor Fiscal da Fazenda Estadual (SEFAZ PI) 2025 · sem resposta

Suponha que uma Receita Federal está implementando um sistema para gerenciar a arrecadação de tributos como Imposto sobre a Renda das Pessoas Jurídicas (IRPJ) e Contribuição Social sobre o Lucro Líquido (CSLL). O banco de dados, aberto e em condições ideais, possui as seguintes tabelas:

tbl_contribuintes: Campos: id_contribuinte** **(PK), cnpj, razao_social.

tbl_tributos: Campos: id_tributo (PK), id_contribuinte** **(FK referenciando tbl_contribuintes),

tipo_tributo, valor, data_vencimento.

Uma Auditora Fiscal da Receita precisa da lista com o total de valores devidos por tipo de tributo, apenas para tributos com vencimento após 01/01/2025, ordenados pelo valor total em ordem decrescente. O comando SQL **correto**, considerando boas práticas de nomeação e integridade referencial, é
**

- **A)** ** SELECT t1.tipo_tributo, SUM(t1.valor) FROM tbl_tributos t1, tbl_contribuintes t2 WHERE t1.id_contribuinte = t2.id_contribuinte AND t2.data_vencimento > '2025-01-01' GROUP BY t1.tipo_tributo ORDER BY 2 DESC; **
- **B)** ** SELECT tipo_tributo, SUM(valor) AS total_valor FROM tbl_tributos WHERE data_vencimento > '2025-01-01' GROUP BY tipo_tributo ORDER BY total_valor DESC; **
- **C)** ** SELECT tipo_tributo, SUM(valor) FROM tributos WHERE vencimento > '2025-01-01' GROUP BY tipo_tributo ORDER BY 2; **
- **D)** ** SELECT tipo, SUM(val) AS total FROM tbl_tributos WHERE data_vencimento > '2025-01-01' ORDER BY total; **
- **E)** ** SELECT tipo_tributo, AVG(valor) AS total_valor FROM tbl_tributos WHERE data_vencimento > '2025-01-01' GROUP BY tipo_tributo ORDER BY total_valor DESC;

Gabarito: sem gabarito confiável

### Q57 · #3365789 · FCC Auditor Municipal de Controle Interno (CGM SP) 2025 · sem resposta

Um Auditor de uma Prefeitura está analisando o banco de dados do sistema responsável por gerenciar pagamentos realizados aos fornecedores. O sistema utiliza o modelo de dados relacional e apresenta a seguinte estrutura:

[imagem: https://cdn.tecconcursos.com.br/figuras/7b988b48-7dff-4d65-99a4-acf92147155b]

O Auditor deseja listar todos os pagamentos realizados, exibindo o NomeFornecedor, o CNPJ e o Valor Pagamento. É necessário relacionar as tabelas Pagamentos e Fornecedores, com base no modelo de dados relacional, para obter as informações corretamente.

A consulta SQL correta para essa auditoria é

- **A)** SELECT p . NomeFornecedor, f .CNPJ, p . Valor Pagamento FROM Pagamentos p JOIN Fornecedores f ON p . IDFornecedor = f . IDPagamento;
- **B)** SELECT f . NomeFornecedor , f . CNPJ, p . Valor Pagamento FROM Pagamentos p FULL JOIN Fornecedores f ;
- **C)** SELECT f . NomeFornecedor, f .CNPJ, p .Valor Pagamento FROM Pagamentos p INNER JOIN Fornecedores f ON p . IDFornecedor = f . IDFornecedor;
- **D)** SELECT NomeFornecedor, CNPJ, Valor Pagamento FROM Pagamentos , Fornecedores ;
- **E)** SELECT f . NomeFornecedor, f . CNPJ , p .Valor Pagamento FROM Pagamentos p LEFT JOIN Fornecedores f ON p .IDPagamento = f . IDFornecedor;

Gabarito: sem gabarito confiável

### Q58 · #3551793 · FCC Agente de Tributos da Fazenda Estadual (SEFAZ PI) 2025 · sem resposta

Uma Secretaria da Fazenda Estadual mantém a tabela multas_tributarias com informações sobre multas aplicadas a contribuintes. A estrutura da tabela é apresentada a seguir:

id_multa (INT) : Identificador único da multa

cnpj_contribuinte(VARCHAR): CNPJ do contribuinte

valor_multa(DECIMAL): Valor da multa

data_aplicacao(DATE) : Data de aplicação da multa

status(VARCHAR) : Status da multa (exemplo: "Pendente", "Paga")

Devido a uma decisão judicial, todas as multas pendentes aplicadas antes de 2023 devem ter seu valor reduzido em 10%. Em um banco de dados aberto e em condições ideais, o comando SQL que realiza essa atualização é:

- **A)** UPDATE multas_tributarias SET valor_multa = valor_multa * 1.9 WHERE status = 'Pendente' AND data_aplicacao < '2023-01-01';
- **B)** UPDATE multas_tributarias SET valor_multa = AVG (valor_multa) * 0.9 WHERE status = 'Pendente' AND data_aplicacao < '2023-01-01';
- **C)** UPDATE multas_tributarias SET valor_multa = valor_multa * 0.9 WHERE status = 'Pendente' AND data_aplicacao < '2023-01-01';
- **D)** UPDATE multas_tributarias SET valor_multa = valor_multa - 10 WHERE status = 'Pendente' AND data_aplicacao < '2023-01-01';
- **E)** UPDATE multas_tributarias SET valor_multa = valor_multa * 0.9 WHERE status = 'Paga' AND data_aplicacao < '2023-01-01';

Gabarito: sem gabarito confiável

### Q59 · #3554105 · FCC Agente de Tributos da Fazenda Estadual (SEFAZ PI) 2025 · sem resposta

Uma Secretaria da Fazenda mantém um banco de dados com informações sobre estabelecimentos comerciais. A tabela Estabelecimentos possui as colunas: id (identificador único); nome (nome do estabelecimento); cidade (cidade onde está localizado); tipo (categoria do estabelecimento, como 'Transportadora', 'Supermercado' etc.); faturamento_mensal (valor do faturamento no mês). É necessário que seja gerado um relatório que exiba a cidade e o faturamento médio das Transportadoras, agrupando os resultados por cidade. A consulta SQL que atende **corretamente **esta demanda é:

- **A)** SELECT cidade, AVG(faturamento_mensal)  FROM Estabelecimentos GROUP BY cidade HAVING tipo = 'Transportadora';
- **B)** SELECT cidade, AVG(faturamento_mensal)  FROM Estabelecimentos WHERE tipo = 'Transportadora';
- **C)** SELECT cidade, COUNT(faturamento_mensal)  FROM Estabelecimentos WHERE tipo = 'Transportadora' GROUP BY cidade;
- **D)** SELECT cidade, AVG(faturamento_mensal) AS faturamento_medio  FROM Estabelecimentos WHERE tipo = 'Transportadora' GROUP BY cidade;
- **E)** SELECT cidade, SUM(faturamento_mensal)  FROM Estabelecimentos WHERE tipo = 'Transportadora' GROUP BY tipo;

Gabarito: sem gabarito confiável

### Q60 · #3295474 · FCC Analista Judiciário (TRT 6ª Região) 2025 · sem resposta

Considere que as tabelas, relacionamentos, atributos e restrições utilizadas no comando abaixo existem em um banco de dados Oracle aberto e em condições ideais.

SELECT d.departamento_id, d.departamento_nome, d.local_id, COUNT (e.colaborador_id)

FROM colaboradores e RIGHT OUTER JOIN departamentos d

ON e.departamento_id = d.departamento_id

GROUP BY d.departamento_id, d.departamento_nome, d.local_id;

Este comando

- **A)** está incorreto, pois não existe a instrução RIGHT OUTER JOIN no Oracle, mas sim OUTER JOIN.
- **B)** exibirá o id, nome, local e número de colaboradores de cada departamento, incluindo aqueles sem colaboradores.
- **C)** exibirá o id, nome, local dos departamentos e o id dos colaboradores agrupando os colaboradores por departamento.
- **D)** contará o número total de colaboradores e exibirá como se fosse de cada departamento, juntamente com o id, nome e local do departamento, pois há um erro na junção.
- **E)** exibirá o nome, local e número de colaboradores de cada departamento somente se a instrução RIGHT OUTER JOIN for trocada por LEFT OUTER JOIN.

Gabarito: sem gabarito confiável

### Q61 · #3358401 · FCC Analista (Pref SP) 2025 · sem resposta

A equipe de Analistas de uma Prefeitura foi requisitada para providenciar e facilitar consultas aos processos municipais que se encontram registrados na tabela Processos em um Banco de Dados Relacional, com a seguinte estrutura:

- id (INT): Identificador único do processo

- numero_processo (VARCHAR): Número do processo

- descricao (VARCHAR): Descrição do processo

- data_inicio (DATE): Data de início do processo

- status (VARCHAR): Status atual do processo (ex: 'Em andamento', 'Concluído', 'Pendente')

- responsável (VARCHAR): Nome do responsável pelo processo

A consulta SQL correta que retorna todos os processos que estão 'Em andamento' e foram iniciados no ano de 2023, ordenados pela data de início em ordem crescente, é

- **A)** SELECT * FROM processos WHERE processo = 'Em andamento' AND data_inicio = 2023 ORDER BY data_inicio ASC;
- **B)** SELECT * FROM processos WHERE status = 'Em andamento' AND data_inicio = 2023 ORDER BY descricao ASC· ,
- **C)** SELECT * FROM processos WHERE descricao = 'Em andamento' AND YEAR (data_inicio) = 2023 ORDER BY numero _processo ASC;
- **D)** SELECT * FROM processos WHERE status = 'Em andamento' AND YEAR (data_inicio) = 2023 ORDER BY data_inicio ASC;
- **E)** SELECT * FROM processos WHERE status = 'Em andamento' AND YEAR (data inicio) = 2023 ORDER BY responsavel ASC;

Gabarito: sem gabarito confiável

### Q62 · #3365805 · FCC Auditor Municipal de Controle Interno (CGM SP) 2025 · sem resposta

Uma Prefeitura está implantando um Data Warehouse para análise de dados financeiros com foco em receitas e despesas públicas. O modelo multidimensional utilizado possui uma tabela fato principal chamada FatosFinanceiros e três dimensões: Tempo, Categoria e Localidade cujas estruturas são:

[imagem: https://cdn.tecconcursos.com.br/figuras/f7e552df-ba2c-411f-8a75-5802155896e6]

Um Auditor necessita fazer uma análise para identificar o valor total das receitas e despesas por ano e por categoria. A consulta deve ser otimizada para o modelo multidimensional cuja melhor prática, considerando o modelo descrito, é

- **A)** SELECT t. Ano, l.NomeLocalidade , SUM(f.Valor) AS Total FROM FatosFinanceiros f JOIN Tempo t ON f . IDTempo = t . IDTempo JOIN Localidade 1 ON f . IDLocalidade l . IDLocalidade GROUP BY t . Ano, l . NomeLocalidade ;
- **B)** SELECT t . Ano, c . NomeCategoria, SUM(f . Valor) AS Total FROM FatosFinanceiros f JOIN Tempo t ON f . IDTempo = t.IDTempo JOIN Categoria c ON f . I DCategoria = c . I DCategoria GROUP BY t .Ano, c . NomeCategoria;
- **C)** SELECT l . NomeLocalidade, c . NomeCategoria, SUM(f. Valor) AS Total FROM FatosFinanceiros f JOIN Localidade 1 ON f . IDLocalidade = l .IDLocalidade JOIN Categoria c ON f . IDCategoria = c . I DCategoria GROUP BY l . NomeLocalidade , c .NomeCategoria;
- **D)** SELECT t . Mes , c . NomeCategoria , SUM (f. Valor) AS Total FROM FatosFinanceiros f JOIN Tempo t ON f . IDTempo = t .IDTempo JOIN Categoria e ON f . IDCategoria = c. I DCategoria GROUP BY t . Mes , c . NomeCategoria;
- **E)** SELECT c . NomeCategoria , l . NomeLocal idade, SUM(f.Valor) AS Total FROM FatosFinanceiros f J OIN Categoria e ON f.I DCategoria = c . I DCategoria JOIN Localidade l ON f . IDLocalidade = l .IDLocalidade GROUP BY c . NomeCategoria , l . NomeLocalidade;

Gabarito: sem gabarito confiável

### Q63 · #3569724 · FCC Analista Judiciário (TRT 2ª Região) 2025 · sem resposta

Um Analista Judiciário de um Tribunal Regional do Trabalho está desenvolvendo uma rotina em Transact-SQL (T-SQL) para gerar um relatório de auditoria. O sistema registra alterações em tabelas sensíveis, como "Processos", "Partes" e "Audiências". A tabela: log_alteracoes armazena os dados com as seguintes colunas:

id_log (int): identificador da alteração;
tabela_afetada (varchar): nome da tabela alterada;
usuario (varchar): usuário que realizou a alteração;
data_alteracao (datetime): data e hora da alteração.

O objetivo é retornar, para cada usuário, a última data em que ele alterou qualquer registro da tabela "Processos", mediante o uso correto da consulta

- **A)** SELECT usuario, data_alteracao  FROM log_alteracoes  WHERE tabela_afetada = 'Processos'  GROUP BY usuario, data_alteracao  HAVING data_alteracao = MAX(data_alteracao)
- **B)** SELECT usuario, MAX(data_alteracao) AS ultima_alteracao  FROM log_alteracoes  WHERE tabela_afetada = 'Processos'  GROUP BY usuario;
- **C)** SELECT usuario, MAX(data_alteracao)  FROM log_alteracoes  WHERE tabela_afetada = 'Processos';
- **D)** SELECT DISTINCT usuario, data_alteracao  FROM log_alteracoes  WHERE tabela_afetada = 'Processos'  ORDER BY data_alteracao DESC;
- **E)** SELECT usuario, data_alteracao  FROM log_alteracoes  WHERE tabela_afetada = 'Processos'  AND data_alteracao = MAX(data_alteracao)  GROUP BY usuario;

Gabarito: sem gabarito confiável

### Q64 · #3376989 · FCC Analista Judiciário (TRT 15ª Região) 2025 · sem resposta

Considere a tabela t_audiencias que armazena informações sobre audiências marcadas.

CREATE TABLE t audiencias (
id_audiencia INT PRIMARY KEY,
numero processo VARCHAR (50) NOT NULL,
data audiencia DATETIME NOT NULL,
status VARCHAR (20) NOT NULL,
vara trabalho INT NOT NULL

);

Considerando que esta tabela está criada e contém valores adequados, em um banco de dados MySQL aberto e funcionando em condições ideias, o comando que seleciona todas as audiências que estão marcadas como "Pendente", cuja data de audiência seja posterior ao dia e hora atuais e que pertençam às varas de trabalho 1, 2 ou 3, é:

SELECT * FROM t_audiencias WHERE status = 'Pendente' AND

- **A)** data_audiencia > CURRENT_DATE_TIME ( ) AND vara_trabalho IN (1, 2, 3);
- **B)** data_audiencia > NOW ( ) AND vara_trabalho IN (1, 2, 3);
- **C)** data_audiencia > SYSDATE ( ) AND vara_trabalho BETWEEN 1 .. 3;
- **D)** data_audiencia > NOW ( ) OR vara_trabalho = 1 OR vara_trabalho = 2 OR vara_trabalho = 3;
- **E)** data_audiencia > CURDATE ( ) AND vara_trabalho IN (1 . . 3);

Gabarito: sem gabarito confiável

### Q65 · #3358371 · FCC Analista (Pref SP) 2025 · sem resposta

A Secretaria Municipal de Mobilidade e Trânsito de uma Prefeitura solicitou um estudo para determinar a melhor rota entre dois bairros (A e B) considerando diversos fatores, tais como distância, tempo estimado de viagem, condições da estrada e custo do combustível. Os dados estão nas duas tabelas seguintes de um Banco de Dados Relacional Oracle:

■ Bairros: Contém informações sobre cada bairro, incluindo um ID único, nome e coordenadas geográficas.

■ Rotas: Contém informações sobre as rotas existentes entre os bairros, como ID da rota, bairro de origem, bairro de destino, distância, tempo estimado, condição da estrada e custo estimado.

Em uma consulta utilizando INNER JOIN, a expressão SQL correta para encontrar a rota mais eficiente entre dois bairros específicos, com base nos critérios definidos pelo órgão, é

- **A)** SELECT * FROM ROTAS WHERE bairro_origem = 'Bairro A' AND bairro_destino = 'Bairro B' AND MIN (r . distancia) INNER JOIN ROTAS AND BAIRROS;
- **B)** SELECT r . id_rota, MIN (r . distancia) FROM ROTAS r INNER JOIN BAIRROS b ON r . bairro_ origem - b . id bairro WHERE b . nome= 'Bairro A' GROUP BY r . id rota ;
- **C)** SELECT r . id_rota , r .distancia, r . tempo_estimado FROM ROTAS r INNER JOIN BAIRROS b ON r . bairro_origem = b . id_bairro WHERE b . nome= 'Bairro A' AND r . bairro_destino = 'Bairro B' ORDER BY r . distancia ASC, r . tempo_estimado ASC;
- **D)** SELECT INNER JOIN r . id_rota, r . distancia, r . tempo_estimado FROM ROTAS r WHERE bairro_origem = 'Bairro A' ANDAND bairro_destino = 'Bairro B' ORDER BY r . distancia ASC;
- **E)** SELECT r . id_rota , r . distancia, r . tempo_estimado FROM ROTAS r INNER JOIN BAIRROS b ON r .bairro_origem = b . id_bairro WHERE b . nome= 'Bairro A';

Gabarito: sem gabarito confiável

### Q66 · #3295462 · FCC Analista Judiciário (TRT 6ª Região) 2025 · sem resposta

Em um banco de dados Oracle aberto e em condições ideais, o comando utilizado para adicionar uma coluna custas do tipo NUMBER (10,2) à tabela processo, estabelecendo uma restrição que impede que valores de custas menores ou iguais a 10000 sejam inseridos, é

- **A)** ADD COLUMN custas NUMBER (10,2) TO processo WITH CONSTRAINT processo_custas_ck CHECK (custas > 10000);
- **B)** ALTER TABLE processo ADD custas NUMBER (10,2) ADD CONSTRAINT processo_custas_ck CHECK (custas >= 10000);
- **C)** ALTER TABLE processo ADD custas NUMBER (10,2) CONSTRAINT processo_custas_ck WHERE (custas > 10000);
- **D)** ADD COLUMN custas NUMBER (10,2) TO processo WHERE custas > 10000;
- **E)** ALTER TABLE processo ADD custas NUMBER (10,2) CONSTRAINT processo_custas_ck CHECK (custas > 10000);

Gabarito: sem gabarito confiável

### Q67 · #3563153 · FCC Auditor Fiscal da Fazenda Estadual (SEFAZ PI) 2025 · sem resposta

A Secretaria da Fazenda (Sefaz) deseja identificar contribuintes do regime normal de apuração do ICMS que apresentaram valores a recolher maiores que R$ 20.000,00 no mês de março de 2025, conforme os dados da tabela declaracoes_fiscais (com campos: cnpj, regime, periodo, valor_icms_recolher). Para isso, um técnico escreveu a seguinte consulta SQL padrão ANSI:

SELECT cnpj, valor_icms_recolher

FROM declaracoes_fiscais

WHERE regime = 'NORMAL'

AND periodo = '2025-03'

AND valor_icms_recolher > 20000;

Uma Auditora Fiscal afirmou que a consulta

- **A)** precisa obrigatoriamente agrupar o campo valor_icms_recolher com GROUP BY para que o filtro > 20000 funcione corretamente.
- **B)** deveria usar a cláusula HAVING em vez de WHERE para filtrar o valor do ICMS a recolher.
- **C)** deveria usar a função CAST para garantir que o valor seja comparado como DECIMAL, evitando erros de tipo.
- **D)** deveria substituir a cláusula WHERE por ON, por se tratar de dados condicionais.
- **E)** está tecnicamente correta dentro do padrão ANSI SQL e atende ao objetivo proposto.

Gabarito: sem gabarito confiável

### Q68 · #3113360 · FCC Analista em Gestão da Receita (Pref J Guararapes) 2024 · sem resposta

Utilizando SQL ANSI em um banco de dados aberto e em condições ideais, para excluir da tabela "cidadao” o cidadão que possui no conteúdo do campo CPF o valor fictício 158.234.089.12 utiliza-se o comando

- **A)** SELECT * FROM cidadao AND DELETE CPF = '158.234.089.12';
- **B)** DELETE * FROM cidadao WHERE CPF = '158.234.089.12';
- **C)** ERASE FROM cidadao WHERE CPF = '158.234.089.12';
- **D)** DELETE FROM cidadao WHERE CPF = '158.234.089.12';
- **E)** ERASE * FROM cidadao WHERE CPF = '158,234.089,12';

Gabarito: sem gabarito confiável

### Q69 · #3115996 · FCC Auditor Fiscal Tributário (Pref J Guararapes) 2024 · sem resposta

Em um banco de dados aberto e em condições ideais. a tabela imposto_cidadao contém os campos Idimposto, CPFCidadao e valorPago (valor numérico real). A chave primária é composta pelos campos Idimposto e CPFCidadao, que são chaves estrangeiras. Para somar o conteúdo do campo valorPago de todos os registros da tabela imposto_cidadao utiliza-se a instrução SQL:

- **A)** SELECT * FROM valorPago IN imposto_cidadao;
- **B)** SUM valorPago FROM imposto_cidadao;
- **C)** SELECT SUM (valorPago) IN imposto_cidadao;
- **D)** SELECT SUM (valorPago) FROM imposto_cidadao;
- **E)** SUM( * ) FIELD valorPago FROM imposto_cidadao;

Gabarito: sem gabarito confiável

### Q70 · #3410653 · FCC Analista Governamental (SEAD PI) 2024 · sem resposta

Considere o seguinte código exemplo escrito em SOL Server.

MERGE INTO Funcionarios AS alvo
USING NovoFuncionarios AS origem
ON alvo. ID = origem. ID
WHEN (I) Nome = origem Nome, Cargo = origem.Cargo, Salario = origem.salario
WHEM (II) (ID, Nome, Cargo, DataContratacao, Salario)
(III) (origem.ib, origem.Nome, origem.Cargo, origem.DataContratacao, origem.Salario);

O código testa a existência em alvo de cada novo funcionário (origem). Caso já exista, ele atualiza, caso contrário, inclui.

As lacunas I, II e III são preenchidas, correta e respectivamente, por

- **A)** SEACHED THEN UPDATE SET - NOT SEARCHED THEN INSERT - VALUES
- **B)** SEEKED THEN REALIZE SET - NOT SEEKED THEN INCLUDE - DATA
- **C)** MATCHED THEN UPDATE SET - NOT MATCHED THEN INSERT - VALUES
- **D)** SEEKED THEN UPDATE SET - NOT SEEKED THEN INSERT - VALUES
- **E)** MATCHED THEN UPDATE SET - NOT MATCHED THEN INSERT - DATA

Gabarito: sem gabarito confiável

### Q71 · #2163506 · FCC Auditor da Receita Estadual (SEFAZ AP) 2022 · sem resposta

Em um banco de dados SQL aberto em condições ideais, considere a existência de uma tabela chamada clientes com os campos clienteID e nomeCliente e de uma tabela chamada pedidos com os campos pedidoID, clienteID e dataPedido.

A coluna clienteID na tabela pedidos se refere ao clienteID na tabela clientes, ou seja, a relação entre elas ocorre por meio da coluna clienteID.

Para selecionar pedidoID, nomeCliente e dataPedido apenas de registros que possuam valores correspondentes nas duas tabelas utiliza-se a instrução SQL

- **A)** SELECT pedidos.pedidoID, clientes.nomeCliente, pedidos.dataPedido FROM pedidos INNER JOIN clientes ON pedidos.clienteID=clientes.clienteID;
- **B)** SELECT pedidos.pedidoID, clientes.nomeCliente, pedidos.dataPedido FROM pedidos AND SELECT clientes WHERE pedidos.clienteID=clientes.clienteID;
- **C)** SELECT pedidos.pedidoID, clientes.nomeCliente, pedidos.dataPedido FROM pedidos UNION clientes ON pedidos.clienteID=clientes.clienteID;
- **D)** SELECT pedidos.pedidoID, clientes.nomeCliente, pedidos.dataPedido FROM pedidos FULL INTER JOIN clientes ON pedidos.clienteID=clientes.clienteID;
- **E)** SELECT pedidos.pedidoID, clientes.nomeCliente, pedidos.dataPedido FROM pedidos INNER JOIN FROM clientes WHERE pedidos.clienteID=clientes.clienteID;

Gabarito: sem gabarito confiável

### Q72 · #2235762 · FCC Auditor Fiscal do Tesouro Estadual (SEFAZ PE) 2022 · sem resposta

CREATE TABLE nfe ( Numero_NFe VARCHAR(9) NOT NULL, Modelo_NFe VARCHAR(2) NULL, Serie_NFe VARCHAR(3) NULL, codigo_UF VARCHAR(2) NULL, ano_Emissao VARCHAR(2) NULL, mes_Emissao VARCHAR(2) NULL, CNPJ_Emitente VARCHAR(14) NULL, Codigo_Chave VARCHAR(8) NULL, Digito_Chave VARCHAR(1) NULL, PRIMARY KEY (Numero_NFe));

Para selecionar na tabela nfe todas as notas fiscais eletrônicas cujo conteúdo do campo codigo_UF inicie pela letra S e tenha qualquer letra na sequência, utiliza-se a instrução SQL:

SELECT * FROM nfe WHERE

- **A)** codigo_UF CONTAINS 'S*';
- **B)** codigo_UF LIKE 'S%';
- **C)** codigo_UF LIKE 'S*';
- **D)** codigo_UF = 'S%';
- **E)** codigo_UF LIKE '%S';

Gabarito: sem gabarito confiável

### Q73 · #2163712 · FCC Fiscal da Receita Estadual (SEFAZ AP) 2022 · sem resposta

Usando a linguagem SQL, um fiscal escreveu corretamente, em uma consulta, a expressão WHERE Nome-Contribuinte LIKE 'p%o'. Com isso ele obteve nomes de contribuintes como, por exemplo,

- **A)** Paulo ou Pedro.
- **B)** Augusto e Jordão.
- **C)** Paulo ou Paula.
- **D)** Álvaro ou Augusto.
- **E)** Paula ou Patricio.

Gabarito: sem gabarito confiável

### Q74 · #2235759 · FCC Auditor Fiscal do Tesouro Estadual (SEFAZ PE) 2022 · sem resposta

CREATE TABLE nfe (
Numero_NFe VARCHAR(9) NOT NULL,
Modelo_NFe VARCHAR(2) NULL,
Serie_NFe VARCHAR(3) NULL,
codigo_UF VARCHAR(2) NULL,
ano_Emissao VARCHAR(2) NULL,
mes_Emissao VARCHAR(2) NULL,
CNPJ_Emitente VARCHAR(14) NULL,
Codigo_Chave VARCHAR(8) NULL,
Digito_Chave VARCHAR(1) NULL,
PRIMARY KEY (Numero_NFe));

Para inserir um registro com valores de teste na tabela nfe, utiliza-se a instrução SQL:

- **A)** INSERT INTO nfe VALUES('123456789','55','1','RJ','22','10','15145076000106','87654321','6');
- **B)** APPEND TO nfe VALUES('123456789','55','1','RJ','22','10','15145076000106','87654321','6');
- **C)** INSERT INTO nfe('123456789','55','1','RJ','22','10','15145076000106','87654321','6');
- **D)** INSERT TO nfe VALUES('123456789','55','1','RJ','22','10','15145076000106','87654321','6');
- **E)** ADD INTO nfe('123456789','55','1','RJ','22','10','15145076000106','87654321','6');

Gabarito: sem gabarito confiável

### Q98 · #3852710 · FCC Analista Ministerial (MPE AP) 2026 · sem resposta

Um Ministério Público mantém uma tabela processos em um banco de dados MySQL aberto e em condições ideais, com as colunas id (PK), descricao e valor_causa. A equipe deseja atualizar os registros para que todos os processos com valor da causa inferior a 30000 reais tenham o valor aumentado em 10%, em virtude de uma reavaliação.

O comando SQL que realiza essa atualização corretamente é UPDATE processos SET

- **A)** valor_causa = valor_causa * 1.10 TO valor_causa < 30000;
- **B)** valor_causa = valor_causa + 10% WHERE valor_causa < 30000;
- **C)** valor_causa = valor_causa * 1.10 WHERE valor_causa < 30000;
- **D)** valor_causa = valor_causa * 10% TO valor_causa < 30000;
- **E)** valor_causa += valor_causa * 0.10 WHERE valor_causa < 30000;

Gabarito: sem gabarito confiável

### Q99 · #3823425 · FCC Gestor Governamental (SCGE PE) 2026 · sem resposta

No banco de dados PostgreSQL da SCGE, instalado e funcionando em condições ideais, a tabela controle possui os campos id (SERIAL), descricao (VARCHAR(100)), valor (NUMERIC(10,2)) e data (DATE). Foi identificado que alguns lançamentos da tabela controle podiam estar duplicados. Com o objetivo de realizar uma auditoria e a correção, o comando SQL que elimina corretamente as duplicidades, mantendo apenas um registro de cada grupo, é:

- **A)** DELETE FROM controle WHERE id IN(SELECT MAX(id)  FROM controle  GROUP BY id, descricao, valor, data  HAVING COUNT(*) > 1);
- **B)** DELETE FROM controle WHERE id IN (SELECT MIN(id) FROM controle  GROUP BY descricao, data);
- **C)** UPDATE controle SET valor=0 WHERE id IN (SELECT MIN(id)  FROM controle  GROUP BY descrecao, valor,data);
- **D)** DELETE FROM controle c1 USING controle c2  WHERE c1.id < c2.id  AND c1.descricao=c2.descricao AND c1.valor=c2.valor AND c1.data= c2.data;
- **E)** UPDATE controle SET descricao = descricao || '-duplicado' WHERE id IN (SELECT id FROM (SELECT id, ROW_NUMBER() OVER (PARTITION BY descricao, valor, data ORDER BY id) AS rn FROM controle) t WHERE rn > 1);

Gabarito: sem gabarito confiável

### Q101 · #3846452 · FCC Auditor Fiscal de Receita Estadual (SEFAZ SP) 2026 · sem resposta

Uma base tributária de uma SEFAZ possui duas tabelas:

contribuinte (id, cpf_cnpj, nome, situação)
débitos (id, contribuinte_id, valor, tipo_tributo, data_vencimento)

A equipe de Banco de Dados deseja listar contribuintes ativos, exibindo o nome e o valor total de débitos vencidos, considerando apenas tributos do tipo IPTU (isto é, data_vencimento anterior à data atual). Considerando consultas escritas em um SGBD em que não há mais de um contribuinte com o mesmo nome na base de dados e em que CURRENT_DATE retorna a data atual, a consulta SQL que atende ao requisito é:

- **A)** SELECT c.nome, SUM(d.valor) FROM contribuinte c JOIN debitos d ON c.id = d.id WHERE c.situacao = 'ATIVO' AND d.tipo_tributo = 'IPTU' AND d.data_vencimento < CURRENT_DATE GROUP BY c.nome;
- **B)** SELECT nome, SUM(valor) FROM contribuinte c LEFT JOIN debitos d ON c.id = d.contribuinte_id WHERE situacao = 'ATIVO' GROUP BY nome HAVING tipo_tributo = 'IPTU';
- **C)** SELECT c.nome, SUM(d.valor) AS total_debitos FROM contribuinte c JOIN debitos d ON c.id = d.contribuinte_id WHERE c.situacao = 'ATIVO' AND d.tipo_tributo = 'IPTU' AND d.data_vencimento < CURRENT_DATE GROUP BY c.nome;
- **D)** SELECT c.nome, valor FROM contribuinte c JOIN debitos d ON c.id = d.contribuinte_id WHERE c.situacao = 'ATIVO' AND d.data_vencimento < CURRENT_DATE;
- **E)** SELECT c.nome, SUM(d.valor) FROM contribuinte c WHERE c.situacao = 'ATIVO' AND d.tipo_tributo = 'IPTU' GROUP BY c.nome;

Gabarito: sem gabarito confiável

## Normalização (8)

### Q29 · #3863461 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Uma Secretaria da Fazenda Estadual mantém um sistema corporativo de controle de lançamentos tributários. O modelo inicial utiliza:

LANÇAMENTO_FISCAL (CPF_Contribuinte, Nome_Contribuinte, Endereço, Código_Tributo, Descrição_Tributo, Alíquota, Número_Lançamento, Data_Lançamento, Valor_Devido)

Auditorias internas identificaram redundâncias, anomalias de atualização e inconsistências históricas, especialmente quando há alteração de alíquotas e atualização cadastral de contribuintes. Diante disso, a equipe de TI decidiu reestruturar o modelo aplicando normalização até a Terceira Forma Normal (3FN), sob a perspectiva estritamente estrutural, desconsiderando requisitos de histórico temporal ou versionamento de dados e respeitando dependências funcionais clássicas e integridade referencial. Considerando a aplicação prática das formas normais nesse contexto, a técnica que representa corretamente um modelo em 3FN é:

- **A)** Modelar entidades distintas para Contribuinte, Tributo e Lançamento Fiscal, assegurando que os atributos cadastrais do contribuinte dependam exclusivamente do CPF; os atributos descrição e alíquota dependam apenas do Código_Tributo; e a tabela de Lançamento contenha somente chaves estrangeiras e atributos diretamente relacionados ao evento do lançamento.
- **B)** Estruturar o modelo em Contribuinte, Tributo e Lançamento Fiscal, mantendo, porém, a alíquota também na tabela de lançamento para garantir rastreabilidade histórica, considerando que a duplicidade é aceitável desde que exista consistência lógica controlada por regras de aplicação.
- **C)** Decompor a relação original em tabelas de Contribuinte e Lançamento Fiscal, mantendo os atributos de tributo (descrição e alíquota) na tabela de lançamento, sob o argumento de que a alíquota está funcionalmente associada ao momento do lançamento e, portanto, não caracteriza dependência transitiva.
- **D)** Criar tabelas independentes para Contribuinte, Tributo e Lançamento Fiscal, permitindo que a tabela de Tributo possua múltiplos registros por código, diferenciados pela data de vigência da alíquota, mesmo sem uma entidade específica de histórico, assumindo que isso não compromete a 3FN por se tratar de dependência temporal.
- **E)** Separar Contribuinte e Tributo em entidades próprias, mas manter na tabela de lançamento Fiscal tanto o Código_Tributo quanto a Descrição_Tributo, visando reduzir junções em consultas analíticas, aceitando a duplicação controlada como compatível com a 3FN em ambientes de Data Warehouse operacional.

Gabarito: sem gabarito confiável

### Q30 · #3806119 · FCC Analista do Ministério Público de Sergipe 2026 · sem resposta

Em um Ministério Público, há uma tabela AtuacaoInfracao, que relaciona promotores a infrações que investigam:

**PromotorID** |
**InfracaoID** |
**NomePromotor** |
**TipoInfracao** |
**DataInicioInvestigacao** |

101 |
301 |
Mauro Azevedo |
Ambiental |
10/03/2025 |

101 |
302 |
Mauro Azevedo |
Corrupção |
01/04/2025 |

102 |
301 |
Marcelo Costa |
Ambiental |
10/03/2025 |

A chave primária é composta: (PromotorID, InfracaoID).

Para garantir que a tabela atenda à 2ª Forma Normal (2NF), a melhor solução é

- **A)** criar um identificador artificial único chamado AtuacaoID para substituir a chave composta, mantendo todos os atributos (incluindo NomePromotor e TipoInfracao) na mesma tabela.
- **B)** deixar NomePromotor e TipoInfracao como atributos calculados que são buscados em outras fontes durante a consulta, evitando redundância, mas sem mudar o esquema original.
- **C)** criar duas tabelas: Promotor (PromotorID, NomePromotor) e Infracao (InfracaoID, TipoInfracao), mantendo a tabela original.
- **D)** dividir em três tabelas: Promotor (PromotorID, NomePromotor), Infracao (InfracaoID, TipoInfracao) e AtuacaoInfracao (PromotorID, InfracaoID, DataInicioInvestigacao).
- **E)** eliminar o campo TipoInfracao da tabela principal, registrando apenas o código InfracaoID e recuperando o nome em consultas, sem alterar a estrutura das demais colunas.

Gabarito: sem gabarito confiável

### Q31 · #3806042 · FCC Analista do Ministério Público de Sergipe 2026 · sem resposta

Uma organização registra seus colaboradores e os telefones associados no sistema com a seguinte tabela:

**ColaboradorID** |
**Nome** |
**Telefones** |

1 |
Ana Paula |
(11) 95678-8976; (11) 9887-1267 |

2 |
Carlos Pereira |
(41) 9789-2234 |

3 |
Joana Silva |
(11) 9689-3393; (21) 9523-4962 |

Nesse caso, ColaboradorID é chave primária e a coluna Telefones armazena múltiplos valores (separados por ";").

Para garantir que a tabela esteja em 1ª forma normal (1NF), deve-se

- **A)** repetir o registro do colaborador para cada telefone dentro da mesma tabela, resultando em múltiplas linhas com o mesmo ColaboradorID.
- **B)** colocar os telefones em um campo aninhado (array ou lista) JSON, mantendo ColaboradorID e Nome na tabela atual.
- **C)** manter a tabela, mas garantir que não haja duplicatas de linha e tornar a coluna Telefones do tipo texto com separador padrão.
- **D)** substituir a coluna Telefone por duas colunas fixas Telefone1 e Telefone2, reservado espaço para até 2 telefones por colaborador.
- **E)** quebrar a tabela em duas: uma tabela Colaborador (ColaboradorID, Nome) e outra tabela Telefones (ColaboradorID, Telefone), com cada telefone em uma linha.

Gabarito: sem gabarito confiável

### Q32 · #3569765 · FCC Analista Judiciário (TRT 2ª Região) 2025 · sem resposta

Uma equipe de TI de um Tribunal do Trabalho está revisando a modelagem lógica de um sistema de controle de intimações judiciais. Inicialmente, havia uma única tabela chamada Intimacoes com os seguintes atributos:

- id_intimacao (chave primária)

- nome_servidor

- cargo_servidor

- data_intimacao

- tipo_intimacao

- descricao_intimacao

Durante uma auditoria, identificou-se que:

- Servidores podem ser intimados várias vezes, mas têm nome e cargo fixos.

- O tipo_intimacao é escolhido de uma lista padronizada.

- Há repetição de dados e dificuldade de atualização nas colunas nome_servidor, cargo_servidor e tipo_intimacao.

Para resolver o problema, a equipe decide aplicar corretamente a terceira forma normal (3FN) por meio da ação:

- **A)** Agrupar os dados por tipo_intimacao usando uma view e aplicar restrições de chave estrangeira apenas na visualização lógica do banco.
- **B)** Normalizar apenas os dados de descricao_intimacao para uma nova tabela, pois ela representa um campo de texto variável, o que reduz o custo de armazenamento.
- **C)** Separar os dados em tabelas relacionadas: Servidores, Tipos_Intimacao e Intimacoes, usando chaves estrangeiras para remover dependências transitivas e garantir integridade referencial.
- **D)** Manter todos os atributos na mesma tabela, mas criar índices compostos sobre nome_servidor e tipo_intimacao para melhorar o desempenho e evitar redundância lógica.
- **E)** Eliminar a coluna cargo_servidor da tabela e normalizar apenas até a segunda forma normal, já que dividir em mais tabelas tornaria o sistema mais lento.

Gabarito: sem gabarito confiável

### Q33 · #2817172 · FCC Analista Judiciário (TRT 12ª Região) 2023 · sem resposta

Uma tabela está na segunda forma normal (2FN) se e somente se

- **A)** não contém atributos multivalorados, mas contém tabelas aninhadas e atributos candidatos que dependem de somente uma parte da chave primária.
- **B)** contém atributos multivalorados, mas não contém tabelas aninhadas e nem atributos candidatos que dependem de somente uma parte da chave primária.
- **C)** contém tabelas aninhadas, mas não contém atributos multivalorados e nem atributos não chave que dependem de somente uma parte da chave primária.
- **D)** não contém tabelas aninhadas e nem atributos multivalorados.
- **E)** não contém tabelas aninhadas nem atributos multivalorados e todos seus atributos não chave são dependentes da totalidade da chave primária.

Gabarito: sem gabarito confiável

### Q34 · #2454877 · FCC Analista Ministerial (MPE PB) 2023 · sem resposta

O banco de dados de um órgão do Judiciário foi modelado conforme imagem abaixo, utilizando o Modelo Entidade-Relacionamento (MER).

[imagem: https://cdn.tecconcursos.com.br/figuras/1a4eb5ec-8138-4db1-9735-e05d36c84168]

Foi criado um banco de dados chamado MPEPB123 com as tabelas referentes ao modelo e os dados abaixo foram cadastrados. Considere para todas as questões que o banco de dados está aberto e em condições ideais.

**Tabela Processo**

numeroProc
|
orgaoProc |
tribunalProc |
origemProc
|

0001842672017
|
5 |
01 |
0246 |

0045613912014
|
8 |
19 |
0004 |

0056712432022
|
6 |
14 |
0023 |

0002347652022
|
8 |
02 |
0341 |

**Tabela Advogado**

numeroOABAdv
|
nomeAdv
|

28H418
|
Marcos Vieira Dias
|

34.443
|
Fabiana Duque Zanon
|

**Tabela Advogado_Processo**

numeroOABAdv
|
numeroProc |
papel
|

28H418
|
0001842672017 |
Defesa
|

34.443
|
0045613912014 |
Defesa
|

28H418
|
0056712432022 |
Acusação
|

28H418
|
0045613912014 |
Acusação
|

34.443
|
0056712432022 |
Acusação
|

34.443
|
0001842672017 |
Acusação
|

A afirmação de que o atributo papel identifica a forma como o advogado (numeroOABAdv) atuará em determinado processo (numeroProc), sendo papel dependente da chave primária composta e não somente de parte dela, é requisito básico para indicar que a entidade “Advogado_Processo” está na

- **A)** 3ª FN.
- **B)** 6ª FN.
- **C)** 4ª FN.
- **D)** 2ª FN.
- **E)** 5ª FN.

Gabarito: sem gabarito confiável

### Q35 · #2163709 · FCC Fiscal da Receita Estadual (SEFAZ AP) 2022 · sem resposta

**Atenção**: Para responder à questão utilize as informações abaixo.

Considere as seguintes tabelas relacionais e seus respectivos campos:
Tabela1: CPF-Contribuinte, Nome-Contribuinte, Idade-Contribuinte
Tabela2: CNPJ-Contribuinte, RazaoSocial, UF, CPF-Contribuinte
CPF-Contribuinte e CNPJ-Contribuinte são definidos como Primary-Key, Unique.

Com base nessas informações, é correto afirmar:

- **A)** A Tabela1 não seria uma entidade no Modelo Entidade-Relacionamento porque o CPF-Contribuinte está em duas tabelas.
- **B)** Ambas as tabelas se relacionam em cardinalidade n:m.
- **C)** A Tabela1 se relaciona com a Tabela2 na ordem de cardinalidade 1:n.
- **D)** A Tabela2 e a Tabela1 podem ser unificadas em uma única tabela relacional normalizada.
- **E)** A Tabela1 se relaciona com a Tabela2 na ordem de cardinalidade n:1.

Gabarito: sem gabarito confiável

### Q36 · #2324704 · FCC Analista (DETRAN AP) 2022 · sem resposta

Um analista modelou a entidade Motorista com os seguintes atributos:

CPF (identificador)

Endereco1

Endereco2

...

EnderecoN

Categoria

DataDeNascimento

Considerando que cada motorista pode ter vários endereços, a entidade Motorista

- **A)** não está normalizada.
- **B)** está na primeira forma normal.
- **C)** é uma primitiva funcional.
- **D)** é uma entidade primitiva.
- **E)** está potencialmente na segunda forma normal.

Gabarito: sem gabarito confiável

## Conceitos e Fundamentos de Modelo Relacional (7)

### Q22 · #3863460 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

O arquiteto de dados de uma Secretaria da Fazenda está projetando o novo banco de dados para o sistema de Arrecadação. O modelo precisa garantir que nenhum Pagamento seja registrado sem estar vinculado a um Contribuinte válido e que cada Estabelecimento seja identificado de forma exclusiva. Para assegurar a integridade e a consistência do ecossistema fiscal, o analista deve

- **A)** tratar os Atributos como as conexões entre tabelas distintas e usar os Relacionamentos para descrever as colunas internas. Nesse cenário, permitir que a Chave Primária receba valores nulos (null) em casos de cadastros provisórios de empresas.
- **B)** considerar que Entidades e Atributos são elementos facultativos no modelo relacional, desde que os dados estejam em Terceira Forma Normal, utilizando chaves primárias e estrangeiras apenas para acelerar as buscas (Índices).
- **C)** utilizar os relacionamentos lógicos para substituir as chaves estrangeiras, confiando que a integridade entre as tabelas será garantida apenas pelo código do sistema, o que torna as restrições (constraints) do banco de dados opcionais.
- **D)** definir as Entidades como os objetos do mundo real, usar os Atributos para detalhar suas características e estabelecer a Chave Primária para identificar cada registro de forma única, enquanto a Chave Estrangeira é utilizada para conectar as tabelas e garantir a Integridade Referencial.
- **E)** configurar a Chave Estrangeira para identificar cada linha dentro de sua própria tabela e reservar a Chave Primária para fazer o vínculo com tabelas externas, especialmente em tabelas de grande volume como a de Notas Fiscais.

Gabarito: sem gabarito confiável

### Q23 · #3565051 · FCC Auditor Governamental (CGE PI) 2025 · sem resposta

No sistema fiscal estadual, a tabela contribuintes armazena CPFs (chave primária) e a tabela Notas Fiscais registra emissões de notas, referenciando o CPF como chave estrangeira. Durante uma exclusão de dados, o sistema impede a remoção de um contribuinte com notas associadas. O conceito que explica essa restrição é:

- **A)** Chave primária duplicada, que bloqueia alterações em tabelas relacionadas.
- **B)** Integridade de domínio, que limita os valores aceitáveis em campos numéricos.
- **C)** Integridade referencial, que impede a exclusão de registros referenciados por chaves estrangeiras.
- **D)** No SQL, que rejeita exclusões em bancos relacionais SQL.
- **E)** Agregação de dados, que exige a execução de cálculos de valores antes de exclusões.

Gabarito: sem gabarito confiável

### Q24 · #3556266 · FCC Analista do Tesouro Estadual (SEFAZ PI) 2025 · sem resposta

Uma Secretaria da Fazenda está estruturando seu banco de dados para garantir a integridade e a eficiência das consultas sobre as fiscalizações historicamente realizadas. Para isso, foi criada uma estrutura relacional robusta, da qual fazem parte as tabelas abaixo. Considera-se que uma empresa pode ser fiscalizada várias vezes.

CREATE TABLE EMPRESA (

id_empresa INT PRIMARY KEY,

nome VARCHAR(255) NOT NULL

);

CREATE TABLE FISCALIZACAO (

id_fiscalizacao INT PRIMARY KEY,

id_empresa INT,

data_fiscalizacao DATE NOT NULL,

status VARCHAR(20) NOT NULL,

FOREIGN KEY (id_empresa) REFERENCES EMPRESA (id_empresa) ON DELETE CASCADE

);

Em condições ideais, um comportamento **correto **resultante dessa estrutura é:

- **A)** Caso um registro da tabela EMPRESA seja excluído, a exclusão será impedida pelo SGBD, pois há uma relação de integridade referencial entre as tabelas.
- **B)** Para garantir a integridade referencial, seria necessário adicionar um índice à coluna id_empresa na tabela FISCALIZACAO, pois a integridade referencial só pode ser aplicada em colunas indexadas.
- **C)** Se uma empresa for removida da tabela EMPRESA, todas as fiscalizações associadas a essa empresa na tabela FISCALIZACAO serão automaticamente excluídas, devido à cláusula ON DELETE CASCADE definida na FK.
- **D)** Durante a exclusão em cascata (cascading delete), os bloqueios são aplicados apenas às linhas da tabela EMPRESA, garantindo que as operações de exclusão na tabela FISCALIZACAO ocorram sem afetar a concorrência do banco de dados.
- **E)** O comando DELETE FROM EMPRESA WHERE id_empresa = 3 resultará em erro, caso existam registros correspondentes na tabela FISCALIZACAO, pois a integridade referencial impede a exclusão de registros referenciados.

Gabarito: sem gabarito confiável

### Q25 · #3561365 · FCC Auditor Fiscal da Fazenda Estadual (SEFAZ PI) 2025 · sem resposta

Um Departamento Estadual está projetando um banco de dados para gerenciar o Imposto sobre Propriedade de Veículos Automotores (IPVA). O sistema deve incluir as tabelas:

Proprietarios: Dados dos proprietários de veículos (CPF, nome, endereco). Veiculos: Informações dos veículos (placa, modelo, ano, CPF). Pagamentos_IPVA: Registro dos pagamentos do IPVA (Codigo_pagamento, valor, data_pagamento, veiculo_associado).

A configuração **correta **de chaves primárias (PKs) e estrangeiras (FKs) para esse sistema é

- **A)** PK de Proprietarios: CPF; PK de Veiculos: Placa; PK de Pagamentos_IPVA: Codigo_pagamento; sem FK nas tabelas.
- **B)** PK de Proprietarios: CPF; PK de Veiculos: Placa; PK de Pagamentos_IPVA: Data de Pagamento; FK em Veiculos: CPF (ref. Proprietarios); FK em Pagamentos_IPVA: Ano (ref. Veiculos).
- **C)** PK de Proprietarios: Nome; PK de Veiculos: Modelo; PK de Pagamentos_IPVA: Data_Pagamento; FK em Veiculos: Nome (ref. Proprietarios); FK em Pagamentos_IPVA: Modelo (ref. Veiculos).
- **D)** PK de Proprietarios: CPF; PK de Veiculos: Placa; PK de Pagamentos_IPVA: Codigo_pagamento; FK em Veiculos: CPF (ref. Proprietarios); FK em Pagamentos_IPVA: Placa (ref. Veiculos).
- **E)** PK de Proprietarios: CPF; PK de Veiculos: Placa; PK de Pagamentos_IPVA: Codigo_pagamento; FK em Veiculos: Placa (ref. Pagamentos_IPVA); FK em Pagamentos_IPVA: CPF (ref. Proprietarios).

Gabarito: sem gabarito confiável

### Q26 · #3115941 · FCC Auditor Fiscal Tributário (Pref J Guararapes) 2024 · sem resposta

Uma prefeitura está implementando um banco de dados para gerenciar as informações dos cidadãos. A técnica que deve ser usada para garantir que a inserção de novos registros no banco de dados não viole as regras de integridade referencial é a

- **A)** criação de views.
- **B)** utilização de chaves estrangeiras.
- **C)** aplicação de triggers.
- **D)** definição de índices.
- **E)** implementação de stored procedures.

Gabarito: sem gabarito confiável

### Q27 · #2456140 · FCC Analista Ministerial (MPE PB) 2023 · sem resposta

Em um modelo relacional de dados, a restrição de chave serve para garantir que as tuplas de uma relação sejam únicas. Para isso, identifica um conjunto mínimo de atributos que devem ter valores diferentes em todas as tuplas de uma instância da relação. Este conjunto de atributos denomina-se

- **A)** chave estrangeira da relação.
- **B)** chave candidata da relação.
- **C)** chave primária permanente, mas não única.
- **D)** tupla-mãe da relação.
- **E)** tupla-primária da relação.

Gabarito: sem gabarito confiável

### Q28 · #2163711 · FCC Fiscal da Receita Estadual (SEFAZ AP) 2022 · sem resposta

**Atenção**: Para responder à questão utilize as informações abaixo.

Considere as seguintes tabelas relacionais e seus respectivos campos:
Tabela1: CPF-Contribuinte, Nome-Contribuinte, Idade-Contribuinte
Tabela2: CNPJ-Contribuinte, RazaoSocial, UF, CPF-Contribuinte
CPF-Contribuinte e CNPJ-Contribuinte são definidos como Primary-Key, Unique.

O campo

- **A)** CNPJ-Contribuinte é considerado chave estrangeira na Tabela1.
- **B)** CPF-Contribuinte é considerado chave estrangeira na Tabela2.
- **C)** CPF-Contribuinte não é considerado chave estrangeira na Tabela2 porque é Unique na Tabela1.
- **D)** CPF-Contribuinte é considerado chave estrangeira na Tabela1.
- **E)** CNPJ-Contribuinte é considerado chave estrangeira na Tabela2.

Gabarito: sem gabarito confiável

## Modelo Entidade-Relacionamento (MER) (6)

### Q16 · #3226513 · FCC Analista Judiciário (TRT 20ª Região) 2024 · sem resposta

Considere que um processo trabalhista pode ser distribuído em diversos volumes que são identificados pelo número do processo principal a que se referem. Cada volume tem um número que vai de 01 a nn, sequencialmente na medida em que são anexados ao processo principal, como por exemplo: P01V01, P01V02, P02V01, P02V02 e P02V03, onde P é o número do processo e V é o número do volume.

Em um modelo conceitual entidade x relacionam Volume** **,é

- **A)** uma especialização da entidade Processo** **que é a entidade genérica.
- **B)** uma entidade associativa cardinalidade n:m em relação à entidade Processo.
- **C)** uma entidade fraca com cardinalidade n:1 em relação à entidade Processo.
- **D)** um auto relacionamento com cardinalidade** **n: m
- **E)** um relacionamento complementar com cardinalidade 1 : n relação entidade e Processo.

Gabarito: sem gabarito confiável

### Q17 · #3410611 · FCC Analista Governamental (SEAD PI) 2024 · sem resposta

Um analista está desenvolvendo um modelo conceitual entidade relacionamento (MER) para o sistema de recursos humanos (RH) e observou que os funcionários informam os dados dos seus dependentes no departamento de RH com a finalidade ajuste do imposto de renda e, também, para incluí-los no plano médico oferecido pela Secretaria.

Os dependentes recebem, então, um número sequencial de registro (NSR) vinculado à matrícula do funcionário nó órgão. O NSR é repetível para cada funcionário. Em um MER normalizado, a entidade que representa os dependentes em relação à entidade que representa os funcionários

- **A)** tem seus dados incluídos na entidade que representa os funcionários.
- **B)** É um auto-relacionamento.
- **C)** é uma entidade associativa.
- **D)** um relacionamento muitos para muitos.
- **E)** é uma entidade fraca.

Gabarito: sem gabarito confiável

### Q18 · #3204376 · FCC Analista de Processos Organizacionais (BAHIAGÁS) 2024 · sem resposta

Considere o seguinte diagrama de relacionamento (notação pé-de-galinha) entre duas entidades projetadas para um banco de dados relacional:

[imagem: https://cdn.tecconcursos.com.br/figuras/dbebc58c-77f3-4f21-b6dd-75c263772196]

As cardinalidades minima & máxima representadas no Relacionamento no sentido A para B são, correta e respectivamente,

- **A)** nenhum ou muitos = um ou muitos.
- **B)** um ou nenhum - um e somente um.
- **C)** um ou nenhum — um ou muitos.
- **D)** um e somente um nenhum ou muitos.
- **E)** um ou muitos nenhum ou muitos.

Gabarito: sem gabarito confiável

### Q19 · #3171217 · FCC Analista Judiciário (TRT 7ª Região) 2024 · sem resposta

Considere o seguinte diagrama:

[imagem: https://cdn.tecconcursos.com.br/figuras/d666c90d-8b1a-4c1c-a212-654fcb67c68b]

No Modelo Entidade-Relacionamento, para que o relacionamento identificado por Faz referência à seja adequado, é necessário que ele seja representado conceitualmente como

- **A)** entidade corelacionada.
- **B)** auto relacionamento.
- **C)** entidade fraca.
- **D)** entidade associativa.
- **E)** relacionamento de domínio.

Gabarito: sem gabarito confiável

### Q20 · #2817162 · FCC Analista Judiciário (TRT 12ª Região) 2023 · sem resposta

Considere o seguinte diagrama hipotético de Entidade x Relacionamento:

[imagem: https://cdn.tecconcursos.com.br/figuras/5fa3c159-f8bc-4d8a-8c35-26580da8d754]

Se um Processo puder ser analisado por, no minimo, um ou por mais de um Juiz, então as cardinalidades, na respectiva ordem minima e máxima, descritas como (1,1)

- **A)** permanecem inalteradas e as (0,n) passam a ser (1,n).
- **B)** permanecem inalteradas e as (0,n) também permanecem inalteradas.
- **C)** passam a ser (n,1) e as (0,n) permanecem inalteradas.
- **D)** passam a ser (1,n) e as (0,n) permanecem inalteradas.
- **E)** passam a ser (n,n) e as (0,n) passam a ser (1,n).

Gabarito: sem gabarito confiável

### Q21 · #2295252 · FCC Analista Judiciário (TRT 5ª Região) 2022 · sem resposta

Atenção: O Modelo Entidade-Relacionamento abaixo deve ser utilizado para responder a questão.

[imagem: https://cdn.tecconcursos.com.br/figuras/94ca284b-324a-4fb7-970e-0a859bda1ce9]

Observando o Modelo Entidade-Relacionamento apresentado, é possível concluir corretamente que

- **A)** o atributo nomeDepartamento é chave estrangeira na entidade Departamento.
- **B)** a entidade Login não tem chave estrangeira nem primária.
- **C)** a cardinalidade do relacionamento entre as entidades Funcionario e Login é um-para-um.
- **D)** o atributo telefoneFuncionario é adequado para ser chave primária na entidade Funcionario.
- **E)** a chave primária da entidade Login é composta, pois emailFuncionario é chave primaria e chave estrangeira ao mesmo tempo.

Gabarito: sem gabarito confiável

## Segurança em Banco de Dados (4)

### Q94 · #3863033 · FCC Especialista em Regulação de Transporte (ARTESP) 2026 · sem resposta

Uma agência adotou o PostgreSQL como SGBD principal e iniciou a organização de acessos para equipes de desenvolvimento. O administrador do banco precisa permitir que o usuário analista_app possa consultar registros da tabela vendas e inserir novos registros, porém sem permissão para atualizar ou excluir dados existentes.

Os requisitos são:

- O banco já possui o usuário analista_app criado;

- A tabela vendas pertence ao esquema padrão public;

- O analista deve ter privilégios apenas de leitura e inserção.

A política interna determina que cada privilégio deve ser concedido diretamente via comandos SQL executados pelo DBA, sem uso de funções especiais ou extensões externas.

Considerando esse cenário, o conjunto de comandos que configura as permissões desejadas é:

- **A)** GRANT SELECT ON DATABASE postgres TO analista_app;
- **B)** GRANT ALL PRIVILEGES ON TABLE public.vendas TO analista_app;
- **C)** GRANT UPDATE, DELETE ON TABLE public.vendas TO analista_app;
- **D)** GRANT SELECT, INSERT ON TABLE public.vendas TO analista_app;
- **E)** REVOKE ALL ON TABLE public.vendas FROM analista_app;

Gabarito: sem gabarito confiável

### Q95 · #3905651 · FCC Analista do Ministério Público de Sergipe 2026 · sem resposta

Uma equipe de desenvolvimento de software está desenvolvendo uma aplicação web para consultas de processos. O sistema utilizará um banco de dados relacional e o DBA (analista de banco de dados) foi consultado para garantir a segurança e o desempenho. A aplicação, que é acessada por advogados e cidadãos, executa consultas complexas e consultas a dados sensíveis.

Para mitigar os riscos de segurança, como ataques de injeção de SQL (SQL Injection), e otimizar o desempenho das consultas, a prática que a equipe de desenvolvimento e o DBA devem adotar é

- **A)** adotar Prepared Statements (consultas parametrizadas) para todas as interações com o banco de dados, pois essa técnica separa o código SQL dos dados de entrada do usuário, prevenindo ataques de injeção de SQL e, ao mesmo tempo, permite que o banco de dados reutilize planos de execução otimizados para um melhor desempenho.
- **B)** concatenar strings de entrada do usuário diretamente na consulta SQL, pois é uma prática comum e eficiente para criar consultas dinâmicas.
- **C)** utilizar Stored Procedures para todas as consultas, pois elas são compiladas e executadas mais rapidamente que comandos SQL dinâmicos, e previnem ataques de injeção de SQL se os parâmetros forem concatenados em texto dentro da procedure.
- **D)** manter as permissões de acesso ao banco de dados em um nível de superusuário para a aplicação, simplificando a gestão de privilégios e garantindo que o sistema sempre terá acesso a todos os dados necessários.
- **E)** usar Views para simplificar a lógica de consultas complexas, mas conceder acesso direto às tabelas subjacentes para que a aplicação possa realizar operações de INSERT e UPDATE sem restrições.

Gabarito: sem gabarito confiável

### Q96 · #3365800 · FCC Auditor Municipal de Controle Interno (CGM SP) 2025 · sem resposta

Ao analisar o código SQL utilizado para criar e manipular as tabelas do IPTU e de pagamentos de um banco de dados relacional de uma Prefeitura com o objetivo de avaliar a conformidade das linguagens de definição e manipulação de dados utilizadas, um Auditor identificou um potencial risco de segurança. Representam a melhor descrição de um risco e da ação de mitigação mais adequada:

- **A)** Risco: ausência de normalização das tabelas, levando à redundância de dados e inconsistências.  Mitigação: normalizar as principais tabelas até a 5ª Forma Normal e manter as demais até a 2ª Forma Normal. Relatar procedimentos em desacordo com as normas.
- **B)** Risco: utilização de joins complexos, impactando o desempenho das consultas.  Mitigação: criar views para simplificar as consultas. Obter os dez últimos Report Clock Times de desempenho, reportar conduta e recomendar ajustes.
- **C)** Risco: utilização excessiva de índices, impactando o desempenho do banco de dados.  Mitigação: eliminar índices não utilizados e obter todos os pagamentos realizados no último ano para constatação de procedimentos Out of Compliance.
- **D)** Risco: ausência de chaves primárias em todas as tabelas.  Mitigação: criar chaves primárias compostas para garantir a unicidade dos registros e uma lista dos IPTUs em atraso há mais de um ano para constatação e Report de falhas anteriores.
- **E)** Risco: utilização de comandos com privilégios para todos os usuários, permitindo alterações na estrutura do banco de dados.  Mitigação: implementar um sistema de controle de acesso baseado em papéis (Role-based Access Control - RBAC), concedendo apenas os privilégios necessários a cada usuário.

Gabarito: sem gabarito confiável

### Q97 · #2456009 · FCC Analista Ministerial (MPE PB) 2023 · sem resposta

Dentre os ataques possíveis a vulnerabilidades de bancos de dados relacionais, existe um que consiste em inserções diretas, via Web, de código nos campos de entrada de dados que serão concatenados com comandos SQL e posteriormente executados podendo causar grandes prejuízos à organização atacada. Trata-se de

- **A)** privilégios SQL excessivos.
- **B)** vulnerabilidade SQL no sistema operacional.
- **C)** autenticação SQL fraca.
- **D)** SQL injection.
- **E)** SQL insertion mode.

Gabarito: sem gabarito confiável

## Modelagem e Mapeamento ER-relacional (3)

### Q37 · #3113320 · FCC Analista em Gestão da Receita (Pref J Guararapes) 2024 · sem resposta

Considere uma tabela “cidadao” com os campos CPF (chave primária), nome, contato e uma tabela “imposto” com os campos IDImposto (chave primária), nomeImposto e periodicidade. Cada cidadão paga diversos impostos. Em um banco de dados relacional, considerando o mundo real, bem como as regras de modelagem de dados, a cardinalidade da relação entre as tabelas “cidadao" e “imposto” é

- **A)** muitos-para-muitos e pode ser modelada repetindo-se a chave primária de uma entidade na outra de forma cruzada.
- **B)** muitos-para-muitos e pode ser modelada criando-se uma tabela associativa entre “cidadao' e “imposto”.
- **C)** um-para-muitos e pode ser modelada utilizando as notações pé-de-galinha. UML, Chen ou Information Engineering.
- **D)** um-para-um, poiz cada pagamento de imposto está associado única e exclusivamente a um único cidadão.
- **E)** muitos-para-um, pois muitos cidadãos pagam o mesmo tipo de imposto em periodicidades variáveis (anualmente, mensalmente etc.).

Gabarito: sem gabarito confiável

### Q38 · #2163513 · FCC Auditor da Receita Estadual (SEFAZ AP) 2022 · sem resposta

Considere que durante a modelagem de um banco de dados relacional observou-se a existência de duas entidades, Produto e Venda, que se relacionam com cardinalidade muitos-para-muitos, uma vez que em uma venda pode haver vários produtos e um determinado produto pode estar qualificado em várias vendas (no caso, unidades diferentes do mesmo produto). Como os sistemas gerenciadores de banco de dados relacionais existentes não implementam relacionamento muitos-para-muitos, para criar as tabelas referentes às entidades no banco de dados será necessário

- **A)** estabelecer uma relação de herança, onde a tabela Venda herdará os atributos da tabela Produto.
- **B)** criar uma tabela filha para Produto e uma para Venda e relacionar estas tabelas filhas com cardinalidade um-para- muitos.
- **C)** que a chave primária da tabela Venda apareça como chave estrangeira na tabela Produto e que a chave primária da tabela Produto apareça como chave estrangeira na tabela Venda.
- **D)** criar uma tabela de ligação entre Produto e Venda, onde o relacionamento muitos-para-muitos será dividido em dois relacionamentos um-para-um.
- **E)** criar uma tabela associativa, onde o relacionamento muitos-para-muitos será desmembrado em dois relacionamentos do tipo um-para-muitos.

Gabarito: sem gabarito confiável

### Q39 · #2223882 · FCC Auditor de Controle Externo (TCE-GO) 2022 · sem resposta

Em um modelo de banco de dados há 2 entidades: Gestor e Gasto. Em um levantamento preliminar um analista identificou para a entidade Gestor os atributos idGestor e nomeGestor e para a entidade Gasto os atributos idGasto, descricaoGasto e valorGasto. Considerando que 1 gestor pode realizar muitos gastos diferentes e que um determinado gasto identificado só pode ter sido realizado por um gestor, a cardinalidade entre as entidades Gestor e Gasto é de 1:n. Nesse caso,

- **A)** se idGasto for chave primária na entidade Gasto, deverá aparecer como chave estrangeira na entidade Gestor.
- **B)** será necessário criar uma entidade associativa entre Gestor e Gasto, que terá como chave primária composta idGasto e idGestor.
- **C)** se idGestor for chave primária na entidade Gestor, deverá aparecer como chave estrangeira na entidade Gasto.
- **D)** idGasto deverá aparecer como chave estrangeira na entidade Gestor e idGestor como chave estrangeira na entidade Gasto.
- **E)** nomeGestor é o atributo mais apropriado para ser chave primária na entidade Gestor.

Gabarito: sem gabarito confiável

## Transações (Locks, ACID, etc.) (3)

### Q78 · #3113263 · FCC Analista em Gestão da Receita (Pref J Guararapes) 2024 · sem resposta

Uma prefeitura está criando um banco de dados para gerenciar suas transações e contas de cidadãos. Para assegurar a precisão dos dados, implementaram várias regras para restringir os valores inseridos nas tabelas, como valores não nulos para certas colunas e correspondência entre chaves estrangeiras e primárias. Considerando o modelo de dados relacional, no contexto descrito, uma restrição de integridade

- **A)** assegura a conformidade dos dados com regras especificas, como a unicidade e a validade dos valores.
- **B)** assegura que as transações sejam revertidas em caso de falha, sendo as informações de erros armazenadas em logs de auditoria.
- **C)** impede a criação de índices na tabela e chaves primárias compostas na tabela ou multivaloradas.
- **D)** impede a atualização de qualquer registro no banco de dados sem uso de assinatura digital,
- **E)** garante que todos 05 usuários tenham os mesmos privilégios de acesso provendo unicidade de acesso e transparência.

Gabarito: sem gabarito confiável

### Q79 · #2454918 · FCC Analista Ministerial (MPE PB) 2023 · sem resposta

O banco de dados de um órgão do Judiciário foi modelado conforme imagem abaixo, utilizando o Modelo Entidade-Relacionamento (MER).

[imagem: https://cdn.tecconcursos.com.br/figuras/1a4eb5ec-8138-4db1-9735-e05d36c84168]

Foi criado um banco de dados chamado MPEPB123 com as tabelas referentes ao modelo e os dados abaixo foram cadastrados. Considere para todas as questões que o banco de dados está aberto e em condições ideais.

**Tabela Processo**

numeroProc
|
orgaoProc |
tribunalProc |
origemProc
|

0001842672017
|
5 |
01 |
0246 |

0045613912014
|
8 |
19 |
0004 |

0056712432022
|
6 |
14 |
0023 |

0002347652022
|
8 |
02 |
0341 |

**Tabela Advogado**

numeroOABAdv
|
nomeAdv
|

28H418
|
Marcos Vieira Dias
|

34.443
|
Fabiana Duque Zanon
|

**Tabela Advogado_Processo**

numeroOABAdv
|
numeroProc |
papel
|

28H418
|
0001842672017 |
Defesa
|

34.443
|
0045613912014 |
Defesa
|

28H418
|
0056712432022 |
Acusação
|

28H418
|
0045613912014 |
Acusação
|

34.443
|
0056712432022 |
Acusação
|

34.443
|
0001842672017 |
Acusação
|

Em uma transação Oracle, uma analista criou um ponto de salvamento chamado pontoA e inseriu 3 novos advogados na tabela Advogado. Em seguida, criou um ponto de salvamento chamado pontoB e inseriu mais 2 advogados. Se esta analista quiser reverter a inserção dos 2 últimos advogados, mantendo somente as 3 primeiras inserções, ela poderá utilizar o comando

- **A)** ROLLBACK TRANSACTION UNTIL pontoB;
- **B)** RESTORE DATABASE to pontoB;
- **C)** ROLLBACK TO pontoB;
- **D)** RESTORE TRANSACTION TO pontoB;
- **E)** ROLLBACK UNTIL pontoB WITH REVERT STATE;

Gabarito: sem gabarito confiável

### Q80 · #2167412 · FCC Analista Judiciário (TRT 23ª Região) 2022 · sem resposta

Considere o conjunto de instruções abaixo, executadas na tabela colaborador de um banco de dados Oracle aberto e em condições ideais.

INSERT INTO colaborador(matricula, nome) VALUES (5, 'Manoel da Silva');
SAVEPOINT a1;
INSERT INTO colaborador(matricula, nome) VALUES (6, 'Andrea Teixeira');
INSERT INTO colaborador(matricula, nome) VALUES (7, 'Marcos Moraes');

Se na sequência forem executados os comandos ROLLBACK TO a1; e COMMIT;,

- **A)** apenas o insert do colaborador Marcos Moraes será realizado.
- **B)** todos os inserts serão cancelados.
- **C)** apenas os inserts dos colaboradores Andrea Teixeira e Marcos Moraes serão realizados.
- **D)** todos os inserts serão realizados.
- **E)** apenas o insert referente ao colaborador Manoel da Silva será realizado.

Gabarito: sem gabarito confiável

## Triggers (3)

### Q81 · #3863398 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Em um sistema estadual, toda inserção ou alteração de lançamentos fiscais deve gerar auditoria automática com valores anteriores e novos, sem intervenção da aplicação. Respeitando os modelos de estrutura DML do Oracle, a solução técnica mais adequada consiste na criação de

- **A)** um trigger de nível de instrução que calcula agregações e grava um resumo da mudança.
- **B)** um job agendado que varre periodicamente a tabela e infere mudanças por comparação.
- **C)** uma procedure executada após cada INSERT/UPDATE na tabela.
- **D)** uma função armazenada associada à tabela para capturar alterações em tempo de execução.
- **E)** um trigger DML de nível de linha usando qualificadores :OLD e :NEW para registrar auditoria.

Gabarito: sem gabarito confiável

### Q82 · #2456007 · FCC Analista Ministerial (MPE PB) 2023 · sem resposta

Um analista deseja executar um procedimento previamente armazenado em um banco de dados, quando da ocorrência de um evento SQL do tipo delete. Essa execução está corretamente relacionada ao conceito de

- **A)** Broker.
- **B)** Instanciação.
- **C)** Trigger.
- **D)** Generalização.
- **E)** Docker.

Gabarito: sem gabarito confiável

### Q83 · #2132595 · FCC Analista Judiciário (TRT 19ª Região) 2022 · sem resposta

No PostgreSQL 13 um trigger

- **A)** permite chamar uma função se uma cláusula INSERT, UPDATE, DELETE ou TRUNCATE ocorrer em uma tabela.
- **B)** pode modificar os dados na tabela virtual somente após a modificação ocorrer na tabela real.
- **C)** deve ser único em uma tabela, ou seja, não pode haver mais de um trigger para a mesma tabela.
- **D)** pode chamar funções que exibem dados, mas não funções para modificá-los.
- **E)** pode ser acionado para uma tabela, mas não para uma view, chamando sempre uma procedure após o acionamento.

Gabarito: sem gabarito confiável

## Otimização (Tuning) em Banco de Dados (3)

### Q91 · #3905739 · FCC Analista do Ministério Público de Sergipe 2026 · sem resposta

Um analista precisa otimizar o desempenho da consulta SQL abaixo, que é crítica para o acompanhamento de processos, mas que está apresentando alto custo de execução devido ao volume superior a 10 milhões de registros na tabela Investigacao:

SELECT p.nome, COUNT(i.id_investigacao) AS total_investigacoes
FROM Promotor p
INNER JOIN Investigacao i ON p.id_promotor = i.fk_promotor
WHERE i.data_abertura >= '2025-01-01'
GROUP BY p.nome
ORDER BY total_investigacoes DESC;

Considerando a necessidade de otimizar, em uma única estrutura de índice na tabela Investigacao, as operações de JOIN (fk_promotor), FILTER (data_abertura) e AGGREGATION (COUNT), a ação de indexação mais completa e tecnicamente adequada para possibilitar um index-only scan (consulta baseada em índice de cobertura) e minimizar o acesso à tabela principal é:

- **A)** CREATE INDEX idx_investigacao_id ON Investigacao (id_investigacao);
- **B)** CREATE INDEX idx_investigacao_fk_data_id ON Investigacao (fk_promotor, data_abertura, id_investigacao);
- **C)** CREATE INDEX idx_investigacao_data ON Investigacao (data_abertura);
- **D)** CREATE INDEX idx_investigacao_fk ON Investigacao (fk_promotor);
- **E)** CREATE INDEX idx_investigacao_fk_data ON Investigacao (fk_promotor, data_abertura);

Gabarito: sem gabarito confiável

### Q92 · #3905734 · FCC Analista do Ministério Público de Sergipe 2026 · sem resposta

Um Ministério Público mantém uma base de dados com investigações em andamento. Um analista precisa identificar rapidamente quais promotores possuem maior volume de investigações registradas e, para isso, escreveu a seguinte consulta SQL:

SELECT p.nome, COUNT(i.id_investigacao) AS total_investigacoes
FROM Promotor p
JOIN Investigacao i ON p.id_promotor = i.id_promotor
GROUP BY p.nome
ORDER BY total_investigacoes DESC;

Considerando a necessidade de otimizar essa consulta em um banco de dados relacional com grande volume de registros, a ação mais adequada (em condições ideais) para melhorar a performance, sem alterar a lógica do resultado, é

- **A)** criar um índice na coluna id_promotor da tabela Investigacao, que é a chave estrangeira utilizada na condição de junção.
- **B)** criar um índice apenas sobre a coluna nome da tabela Promotor.
- **C)** criar um índice sobre a coluna total_investigacoes, pois ela é utilizada na ordenação.
- **D)** substituir o JOIN por um CROSS JOIN entre as tabelas Promotor e Investigacao e aplicar a condição de junção no WHERE, gerando primeiro o produto cartesiano e filtrando depois.
- **E)** incluir a cláusula DISTINCT no comando SELECT antes do GROUP BY evitando duplicidades.

Gabarito: sem gabarito confiável

### Q93 · #3905761 · FCC Analista do Ministério Público de Sergipe 2026 · sem resposta

No Ministério Público, a análise e o devido ajuste dos recursos de hardware e software para bancos de dados são fundamentais para garantir a disponibilidade de informações em processos judiciais eletrônicos. Considerando as boas práticas de gestão de desempenho e otimização de ambientes de dados, a ação mais adequada para assegurar o funcionamento eficiente do sistema é:

- **A)** Direcionar esforços para o aumento da área de swap do sistema operacional, pois a memória virtual resolve integralmente as necessidades de caching do banco de dados.
- **B)** Priorizar o aumento da capacidade de CPU como estratégia de otimização, uma vez que maior poder de processamento elimina gargalos de desempenho.
- **C)** Focar em técnicas de compressão de dados para reduzir espaço de armazenamento, já que a diminuição do volume físico é suficiente para manter a performance estável.
- **D)** Realizar monitoramento contínuo de métricas críticas, como tempo de resposta, uso de I/O e bloqueios de transação, ajustando parâmetros do banco e recursos de hardware conforme a demanda real identificada.
- **E)** Optar pela troca de plataforma de banco de dados quando a aplicação apresentar lentidão recorrente, considerando que novas tecnologias tendem a oferecer ganhos imediatos de desempenho.

Gabarito: sem gabarito confiável

## PL/SQL e Outras Extensões SQL (2)

### Q75 · #3905759 · FCC Analista do Ministério Público de Sergipe 2026 · sem resposta

O banco de dados tribunal_db armazena milhões de registros de processos. Para manter a integridade e desempenho, foi criado o script abaixo em T-SQL que deve ser executado semanalmente:

BACKUP DATABASE tribunal_db
TO DISK = 'C:\Backups\tribunal_db.bak'
WITH INIT, NAME = 'BackupCompletoTribunal';
___I___

Em condições ideais e considerando que a execução ocorre regularmente, o comando que deve constar na lacuna **I** de forma a reduzir a fragmentação de índices, otimizar o acesso aos dados da tabela processo e melhorar a performance das consultas é:

- **A)** CREATE CLUSTERED INDEX ON processo(id_processo);
- **B)** ALTER INDEX ALL ON processo REORGANIZE;
- **C)** BACKUP LOG processo;
- **D)** UPDATE STATISTICS processo;
- **E)** DROP INDEX processo;

Gabarito: sem gabarito confiável

### Q76 · #3452975 · FCC Analista Judiciário (TRT 1ª Região) 2025 · sem resposta

Considere o seguinte trecho de código em PL/SQL:

SELECT nome, FLOOR(MONTHS_BETWEEN(SYSDATE, data_admissao) / 12) AS anos_servico,
MOD(MONTHS_BETWEEN(SYSDATE, data_admissao), 12) AS meses_servico
FROM funcionarios
WHERE status = 'Ativo';

Ao ser executado em condições ideais, este comando

- **A)** erra ao calcular o tempo de serviço, pois deveria ter sido usado EXTRACT (YEAR FROM SYSDATE) - EXTRACT (YEAR FROM data_admissao), uma vez que EXTRACT já retorna a diferença correta de anos e meses.
- **B)** erra ao calcular o tempo de serviço, pois deveria ter sido usado DATEDIFF(YEAR, data_admissao, SYSDATE), que retorna diretamente os anos completos.
- **C)** calcula o tempo de serviço dos funcionários ativos somando diretamente os meses obtidos pela função MONTHS_BETWEEN, sem necessidade de divisão ou modulação.
- **D)** calcula o tempo de serviço dos funcionários ativos, obtendo a diferença total de meses entre a data atual SYSDATE e data_admissao, convertendo os valores em anos e meses utilizando FLOOR e MOD.
- **E)** erra ao calcular o tempo de serviço, pois deveria ter sido utilizado apenas ROUND(MONTHS_BETWEEN(SYSDATE, data_admissao) / 12), pois não há necessidade de calcular separadamente os anos e meses.

Gabarito: sem gabarito confiável

## Conceitos Gerais de NoSQL (2)

### Q90 · #719912 · FCC Auditor Fiscal da Receita Estadual (SEF SC) 2018 · sem resposta

Como não existe um modelo de armazenamento de dados único adequado para atender a todos os cenários e necessidades das aplicações de Big Data, em complemento ao modelo relacional, foram criados quatro novos tipos de armazenamento NoSQL (Not only SQL). Dentre esses, aqueles que modelam os dados usando o formato de linhas e colunas são APENAS os tipos de bancos de dados orientados a colunas,

- **A)** chave-valor e grafos.
- **B)** chave-valor e documentos.
- **C)** documentos e grafos.
- **D)** chave-valor.
- **E)** grafos.

Gabarito: sem gabarito confiável

### Q100 · #3975943 · FCC Auditor Fiscal da Receita Estadual (SEFAZ GO) 2026 · sem resposta

Considerando uma investigação de fraude fiscal em que a Receita Estadual precisa modelar relações entre empresas, sócios, operações, notas fiscais e intermediários, com consultas profundas de vizinhança e caminhos entre entidades, o tipo de banco NoSQL que atende ao cenário descrito é

- **A)** banco colunar distribuído voltado a agregações massivas, priorizando scans por coluna para métricas.
- **B)** banco de grafos com nós, relacionamentos e propriedades, com consultas orientadas a padrões e caminhos.
- **C)** banco chave-valor com acesso por chave única, priorizando leitura de valores completos e mantendo registros autônomos.
- **D)** banco orientado a documentos com desnormalização hierárquica, mantendo vinculação com acesso controlado.
- **E)** cache em memória para respostas de baixa latência, mantendo dados efêmeros com expiração configurável.

Gabarito: sem gabarito confiável

## Oracle (1)

### Q43 · #3863365 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Um relatório de fiscalização foi elaborado para classificar contribuintes por valor total de crédito tributário, exigindo que empates recebam a mesma posição e que a numeração não apresente lacunas após empates. A função analítica Oracle que atende corretamente ao requisito é

- **A)** LAG() com ordenação por valor do crédito para determinar posição relativa.
- **B)** COUNT() como função analítica para produzir a posição sem empates.
- **C)** ROW_NUMBER() com ordenação por valor do crédito em ordem decrescente.
- **D)** RANK() com ordenação por valor do crédito em ordem decrescente.
- **E)** DENSE_RANK() com ordenação por valor do crédito em ordem decrescente.

Gabarito: sem gabarito confiável

## Catálogo e Dicionário de Dados (1)

### Q77 · #2023564 · FCC Técnico em Gestão Procuratorial (PGE AM) 2022 · sem resposta

A principal utilidade de um Dicionário de Dados é

- **A)** armazenar os valores de dados, desde que textuais (não numéricos) em uma base de dados operacional.
- **B)** controlar os parâmetros que são recebidos e enviados a uma base de dados por um processo qualquer.
- **C)** armazenar metadados ou seja, dados sobre os dados, tais como restrições de uso de um dado, suas nomenclaturas, sua semântica, suas características, os valores que podem assumir, dentre outros.
- **D)** controlar o tamanho e/ou o valor de um dado de acordo com definições previamente estabelecidas, desde que estes estejam registrados em modo não estruturado.
- **E)** controlar os metadados organizacionais, ou seja, dados sobre os dados de negócio, e somente estes, tais como restrições de uso, nomenclaturas, semântica, características, valores que podem assumir, dentre outros.

Gabarito: sem gabarito confiável

## Organização de Arquivos e Métodos de Acesso (1)

### Q84 · #2132557 · FCC Analista Judiciário (TRT 19ª Região) 2022 · sem resposta

Considere os dados abaixo relativos a um método hashing.

**chave**
|
**hash (chave)** |

Carlos |
6 |

Maria |
2 |

Fernando |
6 |

Luísa
|
1 |

Adriano
|
1 |

Jorge
|
7 |

Pedro
|
2 |

**vetor** |

1
2
3
4
5
6
7
8
|
**Luísa**
|

**Maria** |

**Adriano** |

|

|

**Carlos**
|

**Fernando**
|

|

Com base no método apresentado acima e na sua continuação, é** correto **afirmar que

- **A)** não há colisões.
- **B)** Jorge ocupará a posição 7 do vetor e Fernando será deslocado para a posição 8.
- **C)** serão realizadas, na pesquisa por Adriano, apenas 2 comparações para encontrá-lo.
- **D)** ocorreu uma pseudocolisão entre Adriano e Luísa.
- **E)** Pedro ocupará a posição 4 do vetor.

Gabarito: sem gabarito confiável

## Chave-Valor (Redis, DynamoDB) (1)

### Q85 · #3847052 · FCC Auditor Fiscal de Receita Estadual (SEFAZ SP) 2026 · sem resposta

Um sistema estadual de arrecadação consolida diariamente indicadores tributários provenientes de múltiplas fontes e, para acelerar leituras repetitivas desses indicadores já consolidados, a equipe de Dados está avaliando armazená-los em um banco NoSQL do tipo chave-valor.

Considerando as características desse modelo de dados, a justificativa que melhor fundamenta essa escolha é:

- **A)** Suporte para recuperação de valores por chave com latência muito baixa, adequado a leituras repetitivas.
- **B)** Habilidade de distribuir grandes volumes de indicadores entre diversos nós utilizando estratégias de particionamento por chave, favorecendo escalabilidade horizontal em cenários de alta demanda e leituras repetitivas.
- **C)** Integração com frameworks de análise em lote que utilizam chaves de agrupamento para processar periodicamente grandes volumes de dados tributários consolidados com leituras repetitivas.
- **D)** Possibilidade de organizar indicadores tributários em estruturas desnormalizadas onde cada conjunto consolidado é tratado como um registro chaveado, reduzindo a dependência de consultas internas e externas.
- **E)** Capacidade de aplicar políticas de replicação baseadas em chaves de partição, garantindo que indicadores críticos permaneçam disponíveis e acelerando leituras repetitivas, mesmo sob falhas de nós.

Gabarito: sem gabarito confiável

## Família de Colunas (Cassandra) (1)

### Q86 · #3563157 · FCC Auditor Fiscal da Fazenda Estadual (SEFAZ PI) 2025 · sem resposta

Um Departamento de Arrecadação Tributária precisa de um sistema que processe até 200 milhões de transações diárias com inserções em alta velocidade, armazenando dados fiscais detalhados com alta disponibilidade, baixa latência e escalabilidade horizontal. O sistema também deve permitir consultas rápidas para detecção de fraudes em tempo quase real. Dada essa necessidade, o mais adequado é

- **A)** optar por banco de dados orientado a grafos (como o Neo4j), para modelar relações entre estabelecimentos e detectar padrões complexos.
- **B)** utilizar banco relacional com replicação e sharding manual, priorizando consistência, mesmo com maior complexidade.
- **C)** escolher NoSQL chave-valor (como o Redis), para armazenar permanentemente transações e realizar consultas analíticas.
- **D)** adotar NoSQL orientado a documentos (como o MongoDB), para flexibilidade de esquema e indexação em registros JSON.
- **E)** implementar NoSQL orientado a colunas (como o Cassandra), com ingestão em massa, escalabilidade horizontal e alta disponibilidade distribuída.

Gabarito: sem gabarito confiável

## Grafos (Neo4j) (1)

### Q87 · #3295655 · FCC Analista Judiciário (TRT 6ª Região) 2025 · sem resposta

Uma equipe de Analistas, considerando as características especificas de cada modelo, optou pelo uso do banco de dados NoSQL orientado a

- **A)** grafos, pois estrutura dados em coleções, com suporte a esquemas flexíveis, ideais para o armazenamento de objetos JSON ou BSON.
- **B)** colunas, que armazena dados em pares de chave-valor, o que permite uma estrutura altamente flexível para armazenar diferentes tipos de dados estruturados e semiestruturados.
- **C)** documentos, pois é ideal para o armazenamento de séries temporais, otimizando a leitura sequencial de grandes volumes de dados, como eventos de sensores.
- **D)** grafos, pois, além de implementar algoritmos como Depth-First Search (DFS) e Breadth-First Search (BFS), que otimizam consultas complexas, também pode fazer uma prevenção sofisticada contra fraudes.
- **E)** documentos, pois organiza dados em tabelas semelhantes ao modelo relacional, mas armazenando-as de forma independente, o que permite maior compressão e desempenho em operações de leitura.

Gabarito: sem gabarito confiável

## Questões Mescladas de SGBDs NoSQL (1)

### Q88 · #3554795 · FCC Analista Ministerial (MPE PI) 2025 · sem resposta

Um determinado Ministério Público pretende modernizar seu sistema de informações para lidar com o grande volume de dados heterogêneos e não estruturados, provenientes de processos judiciais digitais, movimentações processuais, e relacionamentos entre partes, advogados e magistrados. No contexto da utilização de bancos de dados NoSQL, a solução mais adequada para representar e consultar as conexões e relações complexas entre os envolvidos nos processos judiciais é utilizar um banco de dados orientado a

- **A)** colunas para gerenciar os dados de casos judiciais, utilizando a estrutura de colunas para realizar consultas complexas sobre o histórico de decisões judiciais.
- **B)** documentos para armazenar os textos dos processos judiciais, permitindo a flexibilidade na estrutura dos dados e facilitando a busca por informações específicas dentro dos documentos.
- **C)** colunas para armazenar os registros de audiências judiciais, permitindo a rápida recuperação de transcrições completas de cada audiência.
- **D)** grafos para mapear as relações entre diferentes partes envolvidas em processos judiciais, facilitando a identificação de conexões e padrões de comportamento entre os envolvidos.
- **E)** documentos para armazenar os dados estruturados de processos judiciais, garantindo a integridade e a consistência dos dados através de esquemas rígidos.

Gabarito: sem gabarito confiável

## Documentos (MongoDB e CouchDB) (1)

### Q89 · #3551767 · FCC Agente de Tributos da Fazenda Estadual (SEFAZ PI) 2025 · sem resposta

Uma auditoria tributária precisa armazenar e gerenciar dados de impostos pagos por empresas ao longo de vários anos. Os dados incluem informações estruturadas, como identificação da empresa, valores de impostos e datas de pagamento, mas também dados não estruturados, como relatórios de auditoria em PDF, notas fiscais digitalizadas e comentários dos auditores em texto livre. O modelo de banco de dados mais adequado para atender às necessidades de escalabilidade e flexibilidade da empresa nesse caso é o Modelo

- **A)** NoSQL do tipo grafo, pois é ideal para representar relações entre empresas e categorias de impostos.
- **B)** NoSQL do tipo documento, pois permite armazenar dados estruturados e não estruturados em um único registro, com alta escalabilidade.
- **C)** relacional, pois suporta esquemas flexíveis e é ideal para grandes volumes de dados não estruturados.
- **D)** NoSQL do tipo chave-valor, pois é otimizado para consultas complexas com junções entre tabelas.
- **E)** relacional padrão MongoDB, pois garante consistência forte e é adequado para dados estruturados com relações definidas, como impostos e empresas.

Gabarito: sem gabarito confiável
