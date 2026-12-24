# Erros · Fluência de Dados BD

Gerado por `python3 PY/learnkit-erros.py` em 23/12/2026: erros ainda errando, sem retreino do `Erradas/Banco`. **Não edite à mão**: regerar sobrescreve (as linhas de id do LearnKit são mantidas). As letras (A)–(E) são as da questão original, para a explicação fazer sentido mesmo com as alternativas embaralhadas.

^learnkit-301736010
T | 22/10 · Recuperação: paginação de sombra |
MCQ | No contexto de recuperação de transações em banco de dados, a paginação de sombra é a técnica que mantém as informações originais modificadas por uma transação que foi cancelada.
Assinale a opção que corresponde a um aspecto da paginação de sombra. |
A | (B) Durante a execução da transação, o diretório de sombra nunca é modificado. |
O | (A) Exige o uso de um log em um ambiente monousuário. |
O | (C) Como a recuperação envolve desfazer e refazer itens de dados, pode ser classificada como UNDO/REDO. |
O | (D) Para fins de recuperação, considera a base de dados formada por uma série de páginas de disco de tamanho variável. |
O | (E) O diretório de sombra nunca é mantido na memória principal. |
I | Você marcou E; gabarito B. Ao iniciar a transação, o diretório ativo é copiado para um diretório de sombra, gravado em disco e não modificado durante a transação. As páginas alteradas vão para blocos novos e só o diretório ativo é atualizado. Se falhar, basta descartar o ativo e voltar ao de sombra. **(A)** em ambiente monousuário a técnica **não exige** log (em multiusuário, sim, com checkpoints). **(C)** é **NO-UNDO/NO-REDO**: não desfaz nem refaz. **(D)** páginas de tamanho fixo, não variável. **(E)** o diretório de sombra **pode** ficar na memória principal se não for muito grande. Fonte: TEC #3176031 · comentário do TEC · cofre `MATERIAS/P2 - Fluência de Dados BD.md:420`. [[P2 - Fluência de Dados BD#RECUPERAÇÃO DE DADOS]] |

^learnkit-169669169
T | 22/10 · Fases do projeto de banco de dados: lógico × físico |
MCQ | Um projeto de banco de dados é composto de várias etapas (também chamadas de projetos ou subprojetos), como o projeto de esquema de banco de dados, o projeto dos programas que acessam e atualizam os dados e o projeto de segurança para controlar o acesso aos dados. Com relação ao projeto de banco de dados, considere as afirmações abaixo:
I. A fase inicial do projeto é especificar as necessidades de dados dos prováveis usuários do sistema, através de descrições textuais e gráficas.
II. O projeto conceitual traduz as necessidades dos usuários para um esquema conceitual, como por exemplo o modelo entidade-relacionamento. Bem como, nesta fase, é elaborado uma especificação das necessidades funcionais (os usuários descrevem os tipos de operações que serão realizadas sobre os dados).
III. O projeto lógico mapeia o esquema conceitual de alto nível para um modelo físico do sistema de banco de dados, como definição de tabela e seus relacionamentos.
IV. Na fase do projeto físico, o projetista especifica os recursos físicos do esquema resultante do modelo lógico. Esses recursos incluem a forma de organização do arquivo e as estruturas de armazenamento internas.
Está correto o que se afirma em |
A | (D) I, II e IV apenas. |
O | (A) I, apenas. |
O | (B) I e II, apenas. |
O | (C) I e III, apenas. |
O | (E) I, II, III, IV. |
I | Você marcou E; gabarito D. **III** é a única errada: o projeto lógico mapeia o esquema conceitual para um modelo lógico (no relacional: tabelas, chaves, domínios), e só o **projeto físico** lida com recursos físicos (SGBD, armazenamento, índices). **I** (levantamento de requisitos), **II** (conceitual, com MER) e **IV** (físico: organização de arquivo e estruturas internas) estão certas. Fonte: TEC #3195677 · comentário do TEC (Elmasri/Navathe, Heuser, Date) · cofre `MATERIAS/P2 - Fluência de Dados BD.md:428`. [[P2 - Fluência de Dados BD#modelagem de um banco de dados]] |

^learnkit-741866932
T | 22/10 · Transações: o que evita dirty read |
MCQ | Na operação normal de um banco de dados relacional, as transações que alteram dados podem incluir os comandos commit e rollback.
O mecanismo usualmente utilizado nos gerenciadores de bancos de dados para evitar o dirty read, enquanto a transação não for encerrada, é conhecido como: |
A | (C) Exclusive lock; |
O | (A) Trigger; |
O | (B) Shared lock; |
O | (D) Two-phase commit; |
O | (E) Three-phase commit. |
I | Você marcou D; gabarito C. Exclusive lock (bloqueio de escrita): enquanto T1 altera o dado e não dá commit/rollback, nenhuma outra transação lê nem escreve nele. Sem ele, T2 leria dado não confirmado que T1 pode reverter (leitura suja). **(D)** 2PC e **(E)** 3PC são protocolos de **efetivação em sistemas distribuídos** (atomicidade: ou todos confirmam, ou todos cancelam), não de bloqueio. **(B)** shared lock permite que outros leiam, então não impede dirty read; está mais ligado à leitura não repetitiva. **(A)** trigger é gatilho por evento, sem relação com concorrência. Fonte: TEC #2792738 · comentário do TEC · cofre `MATERIAS/P2 - Fluência de Dados BD.md:452`. [[P2 - Fluência de Dados BD#Banco de dados relacional; modelo entidade-relacionamento; normalização]] |

^learnkit-899807494
T | 03/11 · Normalização: 3FN × FNBC × 4FN |
MCQ | Leia o fragmento a seguir.
"Uma tabela está na (1) se, e somente se, para cada (2), onde X e A são atributos simples ou compostos, uma das duas condições precisam ser mantidas: ou o atributo X é uma (3), ou o atributo A é uma chave candidata. Se o atributo A é membro de uma chave candidata."
Assinale a opção cujos itens completam corretamente as lacunas do fragmento acima. |
A | (D) terceira forma normal – dependência funcional não trivial X → A – superchave. |
O | (A) forma normal boyce-codd – dependência multivalorada – chave primária. |
O | (B) forma normal boyce-codd – dependência funcional não trivial X →→ A – chave primária. |
O | (C) terceira forma normal – dependência funcional trivial X →→ A – chave candidata. |
O | (E) quarta forma normal – dependência funcional trivial X →→ A – chave candidata. |
I | Você marcou B; gabarito D. O fragmento é a definição da 3FN: para cada dependência funcional **não trivial** X → A, ou X é superchave, ou A é membro de uma chave candidata. A cláusula final "A é membro de chave candidata" é a que a FNBC **não tem** (a FNBC só aceita X superchave). **(B)** erra três vezes: →→ é dependência **multivalorada** (4FN), não funcional; e "chave primária" não é "superchave". **(A)** mistura FNBC com multivalorada. **(C)** e **(E)** usam dependência **trivial** e →→. Fonte: enunciado + comentário do TEC (Date; Machado). A distinção por cláusula sai do próprio enunciado; o comentário explica a 3FN por dependência transitiva.. [[P2 - Fluência de Dados BD#- Normalização]] |

^learnkit-309173251
T | 03/11 · Índices clusterizados |
MCQ | A respeito de índices clusterizados em tabelas de bancos de dados relacionais, analise as afirmativas a seguir.
I. Separam completamente as chaves e os registros da tabela indexada.
II. Podem resultar em ganhos significativos de performance na execução de consultas que acessam registros associados a um certo valor, como os itens de uma ordem de compra, por exemplo.
III. São raramente utilizados, porque demandam mais espaço de armazenagem.
Está correto o que se afirma em |
A | (E) II, somente. |
O | (A) I, II e III. |
O | (B) I e II, somente. |
O | (C) I e III, somente. |
O | (D) II e III, somente. |
I | Você marcou B; gabarito E. Só a **II** é verdadeira: o índice clusterizado ordena fisicamente as linhas pela chave, o que acelera consulta por valor ou faixa. **I** é falsa: no clusterizado, índice e dados ficam no mesmo arquivo (quem guarda só ponteiro e mantém dados e índice separados é o **não clusterizado**). **III** é falsa: índice clusterizado é muito usado (o SQL Server cria um por padrão na chave primária); ocupar espaço é custo de índice em geral, não motivo de uso raro. Fonte: comentário do TEC (Navathe; documentação do SQL Server). [[P2 - Fluência de Dados BD#- Visão (View), Triggers, Índices]] |

^learnkit-683339458
T | 27/11 16:29 · SGBD é o software; banco são os dados; sistema = banco + SGBD |
MCQ | Uma Secretaria da Fazenda usa o PostgreSQL para guardar os dados de contribuintes e de notas fiscais eletrônicas. Os sistemas de arrecadação consultam e atualizam esses dados. Na terminologia de banco de dados, é **correto** afirmar: |
A | (B) O PostgreSQL é o SGBD, que cria e mantém o banco; o banco somado ao SGBD forma o sistema de banco de dados. |
O | (A) O PostgreSQL é o banco de dados, e os registros de contribuintes e notas formam o SGBD que os processa. |
O | (C) O sistema de banco de dados é apenas o PostgreSQL, ou seja, o conjunto de programas instalado no servidor. |
O | (D) O SGBD são os registros de contribuintes e notas, e o PostgreSQL é o sistema de banco de dados completo. |
O | (E) O PostgreSQL é o SGBD, e o sistema de banco de dados é formado apenas pelos registros de contribuintes e notas. |
I | Você marcou A; gabarito B. São três coisas diferentes. O SGBD é o conjunto de programas que cria e mantém o banco (PostgreSQL, Oracle, MySQL). O banco de dados são os dados em si (registros de contribuintes e notas). O sistema de banco de dados é os dois juntos. A alternativa A troca os papéis: põe os registros como se fossem o SGBD. Fonte: MATERIAS/P2 - Fluência de Dados BD.md:71; MATERIAS/P2 - Fluência de Dados BD.md:73. [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]] |

^learnkit-743039165
T | 04/12 22:20 · quem recebe a FK é o lado N: Tabela1 1:n Tabela2 |
MCQ | Tabela1 (CPF PK, Nome, Idade) e Tabela2 (CNPJ PK, RazaoSocial, UF, CPF). É **correto**: |
A | (B) a Tabela1 se relaciona com a Tabela2 na ordem 1:n. |
O | (A) a Tabela1 não seria entidade no MER, porque o CPF está em duas tabelas. |
O | (C) as tabelas se relacionam em n:m. |
O | (D) as duas podem ser unificadas numa única tabela normalizada. |
O | (E) a Tabela1 se relaciona com a Tabela2 na ordem n:1. |
I | Você marcou E; gabarito B. Causa: desatenção. A chave estrangeira mora no lado N. O CPF aparece como FK na Tabela2: um CPF pode estar em vários CNPJs, e cada CNPJ tem um só CPF. Lida na ordem do enunciado (Tabela1 → Tabela2), a cardinalidade é 1:n. **(E)** n:1 inverte a leitura: seria o certo só lido de Tabela2 para Tabela1. Fonte: `MATERIAS/P2 - Fluência de Dados BD.md:600` · Questoes/Cadernos 108835908:Q35 (FCC SEFAZ-AP 2022). [[P2 - Fluência de Dados BD#- Modelagem e Mapeamento ER-relacional]] |

^learnkit-772012873
T | 07/12 07:35 · no arquivo tradicional a estrutura fica embutida no programa; controle de concorrência é do SGBD |
MCQ | No processamento tradicional de arquivos, em contraste com a abordagem de banco de dados: |
A | (D) a estrutura dos dados fica embutida nos programas, e incluir um campo no arquivo obriga a alterar a aplicação. |
O | (A) os programas não precisam mudar quando a estrutura dos dados muda. |
O | (B) o SGBD garante o controle de concorrência entre os usuários. |
O | (C) a abstração de dados esconde dos programas os detalhes de armazenamento. |
O | (E) as transações funcionam como unidades lógicas de trabalho que preservam a consistência no acesso multiusuário. |
I | Você marcou B; gabarito D. Causa: chute. O enunciado pede o que é próprio do processamento de arquivos: lá a estrutura fica embutida nos programas, e incluir um campo no arquivo obriga a alterar a aplicação. A B descreve o banco de dados: quem garante o controle de concorrência é o SGBD, que nem existe no processamento de arquivos. A, C e E também são características do banco de dados (independência, abstração, transações). Fonte: MATERIAS/P2 - Fluência de Dados BD.md:89-91 e 99. [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]] |

T | 23/12 · COUNT(coluna), NULLIF e comparação com NULL |
MCQ | Considere a tabela funcionarios, que possui os campos id (inteiro), nome (texto), salario (numérico) e comissao (numérico).
**Sobre o tratamento de valores faltantes em SQL, analise as afirmativas a seguir.**
**I**. A instrução SELECT COUNT(salario) FROM funcionarios; conta todos os registros da tabela funcionarios.
**II**. A expressão NULLIF(comissao, 0) retorna NULL apenas quando o valor de comissao é exatamente igual a zero.
**III**. A cláusula WHERE nome &lt;> NULL é adequada para retornar todos os nomes não nulos em uma tabela.
Está **correto** o que se afirma em |
A | (B) II, apenas. |
O | (A) I, apenas. |
O | (C) I e II, apenas. |
O | (D) II e III, apenas. |
O | (E) I, II e III. |
I | Você marcou D; gabarito B. Só a II, pelo gabarito. NULL só se testa com `IS NULL` ou `IS NOT NULL`. **I** é falsa: `COUNT(salario)` ignora os nulos; quem conta todos os registros é `COUNT(*)`. **III** é falsa: `nome <> NULL` dá UNKNOWN e não traz nenhuma linha. **Ressalva na II:** `NULLIF(comissao, 0)` devolve NULL se a comissão for zero, mas também se ela já for NULL. O "apenas" é impreciso; a banca deu como certa. Fonte: cofre `MATERIAS/P2 - Fluência de Dados BD.md:1427` · comentário do TEC · documentação do PostgreSQL (NULLIF). [[P2 - Fluência de Dados BD#NULL e lógica de três valores]] |

T | 23/12 · Subconsulta correlacionada no HAVING |
MCQ | Seja um banco de dados relacional especificado em SQL de uma empresa de correspondência entre clientes, instituições financeiras e empréstimos contratados por esses clientes nessas instituições, previamente implementado em um banco de dados como a seguir:
```sql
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
```
**OBS**: Neste banco de dados, cadeias de caracteres (strings) são representadas envoltas em aspas simples.
Com vistas à detecção de movimentações atípicas, um auditor desenvolveu uma consulta que identificasse médias de empréstimos em meses de 2024 que fossem destoantes do comportamento da média de empréstimos desse mesmo ano.
Para isso, ele desenvolveu a consulta a seguir, que necessita ser complementada:
```sql
select f.id_financeira, c.id_cliente, e.mes, avg(e.valor) from tb_cliente c natural join tb_emprestimo e
natural join tb_financeira f
where e.ano = 2024
group by f.id_financeira, c.id_cliente, e.mes, e.ano
having avg(e.valor) >=
( /* COMPLEMENTAR */ )
```
A fim de substituir o trecho da consulta, marcado com o comentário **/* COMPLEMENTAR */**, assinale a subconsulta que corretamente atende ao objetivo almejado pelo auditor. |
A | (D) `select avg(e2.valor) from tb_emprestimo e2 where e2.id_cliente = c.id_cliente and e2.id_financeira = f.id_financeira and e2.ano = e.ano group by f.id_financeira, e2.ano` |
O | (A) `select avg(e.valor) from tb_financeira f2 where e.id_cliente = c.id_cliente and f2.id_financeira = f.id_financeira group by f2.id_financeira, e.ano` |
O | (B) `select avg(e2.valor) from tb_emprestimo e2 group by e2.ano` |
O | (C) `select avg(e2.valor) from tb_emprestimo e2 where e.id_cliente = c.id_cliente and e.id_financeira = f.id_financeira and e.ano = e.ano group by f.id_financeira, e2.ano` |
O | (E) `select avg(e2.valor) from tb_emprestimo where e2.id_cliente = c.id_cliente and e2.id_financeira = f.id_financeira group by f.id_financeira, e2.ano` |
I | Você marcou B; gabarito D. A média do mês tem de ser comparada com a média anual do mesmo cliente, na mesma financeira e no mesmo ano. A (D) amarra os três a `e2`, a tabela de dentro. **(B)**, sem filtro, mistura todos os clientes e devolve uma média por ano, mas o `>=` só aceita um valor. **(A)** faz a média de `e`, a tabela de fora. **(C)** filtra `e`, não `e2`, e `e.ano = e.ano` não filtra nada. **(E)** não declara o apelido `e2` nem filtra o ano. Fonte: cofre `MATERIAS/P2 - Fluência de Dados BD.md:1492` · o TEC não publicou comentário. [[P2 - Fluência de Dados BD#Subconsultas: IN, EXISTS e anti-junção]] |

T | 23/12 · WHERE × HAVING: condição sobre cada venda |
MCQ | Em um banco de dados SQL, suponha que existe uma tabela chamada Vendas com as colunas VendaID, VendedorID e ValorVenda.
Para listar, sem duplicatas, os VendedorID de todos os vendedores que tenham realizado vendas superiores ao valor de 10.000, poderíamos usar a seguinte consulta: |
A | (D) `SELECT DISTINCT VendedorID FROM Vendas WHERE ValorVenda > 10000;` |
O | (A) `SELECT VendedorID FROM Vendas WHERE ValorVenda > 10000;` |
O | (B) `SELECT DISTINCT VendedorID FROM Vendas GROUP BY VendedorID HAVING ValorVenda > 10000;` |
O | (C) `SELECT VendedorID FROM Vendas WHERE SUM(ValorVenda) > 10000;` |
O | (E) `SELECT VendedorID FROM Vendas WHERE MAX(ValorVenda) > 10000 GROUP BY VendedorID;` |
I | Você marcou B; gabarito D. "Vendas superiores a 10.000" é condição sobre cada linha: vai no `WHERE`. O `DISTINCT` tira os vendedores repetidos. **(A)** filtra certo, mas repete o vendedor. **(B)** põe no HAVING uma coluna solta: depois do GROUP BY, `ValorVenda` só entra dentro de uma agregação ou se estiver no GROUP BY. **(C)** e **(E)** põem agregação no WHERE. Fonte: cofre `MATERIAS/P2 - Fluência de Dados BD.md:1657` · comentário do TEC · documentação do PostgreSQL (SELECT, *HAVING Clause*). [[P2 - Fluência de Dados BD#SQL: consulta, agregação, junção]] |

T | 23/12 · = × ILIKE: maiúsculas e minúsculas |
MCQ | Observe os registros incluídos na tabela Processo pelo seguinte script SQL:
```sql
INSERT INTO Processo (processoID, descricao)
VALUES (1, 'Tributário');
INSERT INTO Processo (processoID, descricao)
VALUES (2, 'Divórcio');
INSERT INTO Processo (processoID, descricao)
VALUES (3, 'Trabalhista');
SELECT * FROM PROCESSO;
```
Para consultar apenas os Processos (Processo) que possuem o termo “trabalhista” no campo descrição (descricao), deve-se complementar a consulta com a cláusula WHERE e a seguinte condição: |
A | (B) `descricao ilike 'trabalhista';` |
O | (A) `descricao = 'trabalhista';` |
O | (C) `'_trabalhista_' != descricao;` |
O | (D) `'%trabalhista%' IN descricao;` |
O | (E) `POSITION('trabalhista' IN descricao);` |
I | Você marcou A; gabarito B. O valor gravado é 'Trabalhista', com T maiúsculo. O `ilike` compara sem distinguir maiúsculas de minúsculas; o `=` distingue. **(C)** pede o contrário (diferente). **(D)** o IN pede uma lista entre parênteses. **(E)** POSITION devolve a posição, não verdadeiro ou falso. **Ressalva:** o comentário do TEC diz que a (A) também traria o registro; isso contraria a nota. O ILIKE é do PostgreSQL, não do SQL padrão. Fonte: cofre `MATERIAS/P2 - Fluência de Dados BD.md:1408` · comentário do TEC. [[P2 - Fluência de Dados BD#Consultas (SELECT)]] |

T | 23/12 · CTE × view: isolar uma lógica antes da consulta |
MCQ | Um Auditor do TCE-SC está analisando uma base de dados de pagamentos governamentais para identificar possíveis duplicidades. Ele precisa criar uma consulta que retorne apenas os pagamentos cujo valor seja superior à média de pagamentos daquele mesmo órgão no mês correspondente.
Para realizar essa análise de forma otimizada, legível, utilizando o SQL Server (T-SQL), o recurso de linguagem, entre os apresentados a seguir, mais indicado para isolar a lógica da média por órgão antes da consulta principal, é |
A | (B) utilizar uma Common Table Expression. |
O | (A) utilizar uma VIEW temporária indexada. |
O | (C) aplicar um CROSS JOIN entre a tabela de pagamentos e a de órgãos. |
O | (D) criar um CURSOR para iterar sobre cada linha da tabela. |
O | (E) utilizar a função DATEDIFF dentro de um WHERE simples. |
I | Você marcou A; gabarito B. A **CTE** (cláusula `WITH`) dá nome a um resultado temporário, definido antes da consulta principal e usado nela como tabela. **(A)** a view é objeto salvo no banco; a CTE só existe enquanto a consulta roda. **(C)** o CROSS JOIN combina todas as linhas e não calcula média. **(D)** o cursor percorre linha a linha. **(E)** DATEDIFF calcula diferença entre datas. Fonte: cofre `MATERIAS/P2 - Fluência de Dados BD.md:1593` · o TEC não publicou comentário. [[P2 - Fluência de Dados BD#CTE (WITH) e window functions]] |

T | 23/12 · HAVING: filtro sobre a média do grupo |
MCQ | Em consultas SQL que envolvem funções agregadas, é essencial compreender a sintaxe e a lógica no uso das cláusulas relevantes.
Considere uma tabela chamada funcionarios, que possui os seguintes campos: id (inteiro), nome (texto), salario (numérico), e departamento (texto).
Deseja-se escrever uma consulta que liste os departamentos cujo salário médio dos funcionários seja superior a 3000. Assinale a alternativa que apresenta a consulta SQL com sintaxe correta para esse caso. |
A | (D) `SELECT departamento, AVG(salario) FROM funcionarios GROUP BY departamento HAVING AVG(salario) > 3000;` |
O | (A) `SELECT departamento, AVG(salario) FROM funcionarios WHERE AVG(salario) > 3000 GROUP BY departamento;` |
O | (B) `SELECT departamento, AVG(salario) FROM funcionarios GROUP BY departamento WHERE AVG(salario) > 3000;` |
O | (C) `SELECT departamento, AVG(salario) FROM funcionarios GROUP BY AVG(salario) HAVING AVG(salario) > 3000;` |
O | (E) `SELECT departamento, AVG(salario) FROM funcionarios HAVING AVG(salario) > 3000;` |
I | Você marcou A; gabarito D. A média é do departamento, isto é, do grupo: `GROUP BY departamento` e depois `HAVING AVG(salario) > 3000`. **(A)** e **(B)** põem AVG no WHERE, que roda antes de agrupar, quando a média ainda não existe. **(C)** agrupa pela média, e não pelo departamento. **(E)** não tem GROUP BY, embora traga `departamento` fora de agregação. Fonte: cofre `MATERIAS/P2 - Fluência de Dados BD.md:1639` · comentário do TEC. [[P2 - Fluência de Dados BD#SQL: consulta, agregação, junção]] |
