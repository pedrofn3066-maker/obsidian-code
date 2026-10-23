### Q1

> [!question]- Q1 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Oracle: função analítica de ranking sem lacunas
> Um relatório de fiscalização foi elaborado para classificar contribuintes por valor total de crédito tributário, exigindo que empates recebam a mesma posição e que a numeração não apresente lacunas após empates. A função analítica Oracle que atende corretamente ao requisito é
>
> (A) `LAG()` com ordenação por valor do crédito para determinar posição relativa.
> (B) `COUNT()` como função analítica para produzir a posição sem empates.
> (C) `ROW_NUMBER()` com ordenação por valor do crédito em ordem decrescente.
> (D) `RANK()` com ordenação por valor do crédito em ordem decrescente.
> (E) <mark style="background:#affad1">`DENSE_RANK()` com ordenação por valor do crédito em ordem decrescente.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > <mark style="background:#fff88f">`DENSE_RANK()` repete a posição nos empates e não deixa lacunas</mark>. `RANK()` repete a posição mas pula números depois do empate; `ROW_NUMBER()` numera sem repetir; `LAG()` acessa a linha anterior; `COUNT()` conta.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#Consultas (SELECT)]] — vizinho · heading sem o tópico
> > — lacuna: SQL analítico (janela, CTE, JOIN, HAVING) não está no cofre.
> > **Fonte:** resolução própria (texto)

### Q2

> [!question]- Q2 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Oracle: INSERT … SELECT com agregação
> Em um processo anual de consolidação de arrecadação, totais de ICMS por município devem ser inseridos em uma tabela histórica a partir da tabela operacional, garantindo consistência do agregado no momento da inserção. A abordagem SQL no Oracle que melhor atende ao requisito é INSERT
>
> (A) `ALL` sem agregação, delegando totalização para relatórios posteriores.
> (B) <mark style="background:#affad1">`INTO … SELECT …` com `GROUP BY` por município para gerar uma linha por município.</mark>
> (C) com subconsulta correlacionada no `SELECT` retornando múltiplas linhas por município.
> (D) `INTO … SELECT …` com `SUM(...) OVER(PARTITION BY município)` mantendo todas as linhas.
> (E) linha a linha por cursor implícito para cada município encontrado.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > <mark style="background:#fff88f">`INSERT INTO … SELECT … GROUP BY município`</mark> insere um total por município numa só instrução. A janela analítica (D) mantém todas as linhas; cursor (E) é linha a linha; subconsulta no `SELECT` (C) não retorna várias linhas.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#Remover, limpar, inserir e atualizar]] — vizinho · o heading trata de INSERT simples, não de INSERT … SELECT
> > — lacuna: SQL analítico (janela, CTE, JOIN, HAVING) não está no cofre.
> > **Fonte:** resolução própria (texto)

### Q3

> [!question]- Q3 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Arquitetura do SGBD Oracle: instância
> Uma Secretaria da Fazenda usa um sistema de arrecadação estadual em Oracle Database por onde múltiplos usuários executam consultas simultâneas como necessidade de processamento consistente de SQL. Nesse cenário e levando em conta a arquitetura básica do Sistema Gerenciador de banco de Dados, o componente que processa instruções SQL por meio de memória compartilhada e processos é
>
> (A) a tablespace SYSTEM, que provê CPU e memória para execução de comandos.
> (B) o dicionário de dados, que executa consultas e armazena os resultados em *cache* permanente.
> (C) o Oracle Net Services, responsável por autenticação e execução de SQL no servidor.
> (D) <mark style="background:#affad1">a instância Oracle, composta pela System Global Area e processos de segundo plano para executar SQL.</mark>
> (E) o banco de dados físico, formado por *datafiles* e *control files* para interpretação de SQL.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > <mark style="background:#fff88f">A instância Oracle (SGA + processos em segundo plano) é o que executa o SQL</mark>; o banco físico (datafiles, control files) só armazena, o dicionário descreve e o Net Services conecta.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]] — vizinho · heading genérico sobre SGBD
> > — lacuna: arquitetura Oracle (instância, SGA) não está no cofre.
> > **Fonte:** resolução própria (texto)

### Q4

> [!question]- Q4 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — SQL: filtro de resultados agregados
> Em uma consulta para totalizar ICMS por município e retornar apenas municípios cujo total agregado ultrapasse um limite legal, considerando a ordem de avaliação das cláusulas SQL, a cláusula usada para filtrar resultados agregados após o agrupamento é
>
> (A) DISTINCT, por eliminar automaticamente grupos abaixo do limite.
> (B) SELECT, por aplicar predicados condicionais depois do GROUP BY.
> (C) <mark style="background:#affad1">HAVING, por restringir grupos com base em funções de agregação.</mark>
> (D) WHERE, por avaliar condições após a agregação por município.
> (E) ORDER BY, por remover grupos que não atendem ao limite ao ordenar.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > <mark style="background:#fff88f">`HAVING` filtra os grupos já agregados</mark>; `WHERE` atua antes do `GROUP BY`, sobre as linhas.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#Consultas (SELECT)]] — vizinho · heading sem o tópico
> > — lacuna: SQL analítico (janela, CTE, JOIN, HAVING) não está no cofre.
> > **Fonte:** resolução própria (texto)

### Q5

> [!question]- Q5 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — SQL: condição no ON do LEFT JOIN
> Um *data warehouse* relaciona NF-e (tabela `T_NFE`) a registros de pagamento (tabela `T_PAGAMENTO`, referenciada no SQL pelo alias p), com a necessidade de listar todas as NF-e autorizadas mesmo quando não exista pagamento associado e considera apenas pagamentos cuja coluna `situacao` esteja com valor 'CONFIRMADO'. Nesse caso, a forma de impor a condição sobre `p.situacao` sem eliminar NF-e sem pagamento é
>
> (A) usar `RIGHT JOIN` preservando `T_PAGAMENTO` e filtrar `p.situacao` no `WHERE`.
> (B) usar `FULL OUTER JOIN` e filtrar `p.situacao` no `WHERE` para manter o conjunto.
> (C) <mark style="background:#affad1">aplicar `p.situacao = 'CONFIRMADO'` na cláusula `ON` do `LEFT JOIN` com `T_PAGAMENTO`.</mark>
> (D) aplicar `p.situacao = 'CONFIRMADO'` na cláusula `WHERE` após o `LEFT JOIN`.
> (E) substituir o `LEFT JOIN` por `INNER JOIN` e manter o predicado no `ON`.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > <mark style="background:#fff88f">Condição sobre a tabela da direita fica no `ON`</mark>: no `WHERE` ela descarta as NF-e sem pagamento (linhas com `NULL`) e transforma o `LEFT JOIN` em `INNER JOIN`.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#Consultas (SELECT)]] — vizinho · heading sem o tópico
> > — lacuna: SQL analítico (janela, CTE, JOIN, HAVING) não está no cofre.
> > **Fonte:** resolução própria (texto)

### Q6

> [!question]- Q6 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Oracle: CTE para reuso do agregado
> Deseja-se obter a apuração do total de ICMS por município e, a partir desse resultado intermediário, retornar apenas municípios cujo total esteja acima da média estadual, usando SQL Oracle com legibilidade e reúso do resultado agregado. Para isso, a estrutura adequada deve usar
>
> (A) <mark style="background:#affad1">Common Table Expression (`WITH`) para total por município e, na consulta final, filtrar por comparação com a média.</mark>
> (B) `SUM` e `AVG` na mesma lista `SELECT` sem separar níveis de agregação.
> (C) `HAVING` com subconsulta que referencia a própria consulta agregada sem CTE.
> (D) subconsulta correlacionada no `SELECT` para recalcular o total de cada município em cada linha.
> (E) `GROUP BY` e aplicar `WHERE` comparando diretamente com `AVG(total)` no mesmo nível.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > <mark style="background:#fff88f">`WITH` nomeia o resultado agregado e o reutiliza</mark> na consulta final; as outras repetem cálculo (D), misturam níveis de agregação (B, E) ou omitem a CTE (C).
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#Consultas (SELECT)]] — vizinho · heading sem o tópico
> > — lacuna: SQL analítico (janela, CTE, JOIN, HAVING) não está no cofre.
> > **Fonte:** resolução própria (texto)

### Q7

> [!question]- Q7 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — NumPy: broadcasting
> Uma auditoria fiscal mantém um `ndarray` 3D com dimensões `[exercicio, municipio, tributo]` e precisa aplicar um vetor 1D de ajustes aditivos por exercício sem laços explícitos, preservando vetorização. Para isso, deve-se
>
> (A) <mark style="background:#affad1">somar o vetor 1D ao *array* 3D usando *broadcasting* no eixo de exercício (com forma compatível).</mark>
> (B) transpor eixos e iterar com `for` para aplicar a correção em cada fatia.
> (C) aplicar `np.tile()` para replicar explicitamente o vetor em todas as dimensões antes de somar.
> (D) converter o `ndarray` para listas aninhadas e aplicar a correção com compreensões de lista.
> (E) usar `np.vectorize()` para iterar «implicitamente» e manter desempenho equivalente à vetorização.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > <mark style="background:#fff88f">*Broadcasting* alinha o vetor ao eixo do exercício sem laço nem cópia</mark> (com o vetor remodelado para `(n, 1, 1)`). `np.tile` copia, `for` e listas perdem a vetorização e `np.vectorize` é um laço disfarçado.
>
> > [!info] 🔗 Na matéria
> > — lacuna: NumPy não está no cofre.
> > **Fonte:** resolução própria (texto)

### Q8

> [!question]- Q8 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Pandas: total mensal por município
> Em Python, utilizando a biblioteca Pandas, considere um DataFrame com arrecadação diária de ICMS, coluna `municipio` e índice `datetime`, e a necessidade de obter o total mensal por município sem perder granularidade temporal correta. Nesse caso, a operação que atende corretamente ao requisito apresentado é
>
> (A) converter o índice em string e usar `pivot_table` para forçar agregação mensal.
> (B) usar `rolling('30D').sum()` por município para aproximar o mês civil.
> (C) `df.groupby('municipio').sum().resample('M')` para agregar e depois reagrupar por mês.
> (D) `df.resample('M').sum().groupby('municipio')` para somar e depois agrupar por município.
> (E) <mark style="background:#affad1">`df.groupby(['municipio', pd.Grouper(freq='M')]).sum()` para agrupar por município e mês.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > <mark style="background:#fff88f">`groupby(['municipio', pd.Grouper(freq='M')])` agrupa por município e por mês civil</mark> em uma só operação. `rolling('30D')` é janela móvel, não mês civil; `resample` antes ou depois do `groupby` perde a coluna ou o índice.
>
> > [!info] 🔗 Na matéria
> > — lacuna: Pandas não está no cofre.
> > **Fonte:** resolução própria (texto)

### Q9

> [!question]- Q9 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — SQL DDL: remover tabela e dados
> Considere a descontinuidade de um módulo tributário após mudança normativa e a necessidade de remover definitivamente uma tabela de arrecadação e seus dados do esquema Oracle, respeitando regras de DDL. Nesse caso, a ação mais adequada é
>
> (A) executar TRUNCATE TABLE para remover a definição do objeto do dicionário.
> (B) criar outra tabela com o mesmo nome para sobrescrever a existente.
> (C) executar ALTER TABLE para limpar os dados e remover a definição do objeto.
> (D) <mark style="background:#affad1">executar DROP TABLE para remover a tabela e seus dados do banco.</mark>
> (E) executar DELETE sem WHERE para eliminar a estrutura e os metadados.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > <mark style="background:#fff88f">`DROP TABLE` remove a tabela (estrutura e dados)</mark>. `TRUNCATE` esvazia as linhas e mantém a estrutura; `DELETE` sem `WHERE` apaga as linhas, também mantendo a estrutura; `ALTER TABLE` altera a definição.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#Remover, limpar, inserir e atualizar]] — marcado (callout `Prova anterior`) · DROP × TRUNCATE × DELETE (l.798)
> > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados BD.md:798`

### Q10

> [!question]- Q10 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Oracle: trigger de linha para auditoria
> Em um sistema estadual, toda inserção ou alteração de lançamentos fiscais deve gerar auditoria automática com valores anteriores e novos, sem intervenção da aplicação. Respeitando os modelos de estrutura DML do Oracle, a solução técnica mais adequada consiste na criação de
>
> (A) um *trigger* de nível de instrução que calcula agregações e grava um resumo da mudança.
> (B) um *job* agendado que varre periodicamente a tabela e infere mudanças por comparação.
> (C) uma *procedure* executada após cada `INSERT/UPDATE` na tabela.
> (D) uma função armazenada associada à tabela para capturar alterações em tempo de execução.
> (E) <mark style="background:#affad1">um *trigger* DML de nível de linha usando qualificadores `:OLD` e `:NEW` para registrar auditoria.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > <mark style="background:#fff88f">*Trigger* de linha acessa o valor antigo (`:OLD`) e o novo (`:NEW`)</mark> de cada linha afetada, sem depender da aplicação. O *trigger* de instrução não vê as linhas; *job*, *procedure* e função não disparam sozinhos.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]] — vizinho · as pontes citam triggers, mas o heading dedicado não existe
> > — lacuna: triggers (:OLD, :NEW) não estão no cofre.
> > **Fonte:** resolução própria (texto)

### Q11

> [!question]- Q11 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — SQL: subconsulta correlacionada
> Em uma SEFAZ, a tabela `PAGAMENTO_ICMS` possui valores pagos por contribuinte e exercício, e a necessidade de retornar apenas contribuintes cujo pagamento em um exercício seja maior que a média do próprio exercício, calculada dinamicamente. Nesse caso, a construção SQL que atende corretamente ao que se deseja é
>
> (A) <mark style="background:#affad1">*subquery* correlacionada no `WHERE` comparando o valor com a média do mesmo exercício.</mark>
> (B) *subquery* escalar no `SELECT` que calcula a média, substituindo a necessidade de filtragem.
> (C) *subquery* no `FROM` que calcula média global e compara sem separar por exercício.
> (D) `AVG(...) OVER(...)` aplicado diretamente na cláusula `WHERE` da mesma consulta.
> (E) `HAVING` sem `GROUP BY` para restringir pagamentos acima da média do exercício.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > <mark style="background:#fff88f">A subconsulta correlacionada recalcula a média de cada exercício</mark> para a linha em análise. Função analítica não pode ficar no `WHERE`; `HAVING` sem `GROUP BY` e a média global ignoram o exercício.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#Consultas (SELECT)]] — vizinho · heading sem o tópico
> > — lacuna: SQL analítico (janela, CTE, JOIN, HAVING) não está no cofre.
> > **Fonte:** resolução própria (texto)

### Q12

> [!question]- Q12 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — SQL: função de janela (SUM OVER PARTITION BY)
> Em uma *data warehouse* em que `ARRECADACAO_ICMS` registra valores mensais por contribuinte e exercício, e sendo necessário exibir cada mês mantendo a granularidade, mas também o total anual por contribuinte em cada linha, a abordagem mais adequada é utilizar `SUM(valor_icms)`
>
> (A) `OVER(PARTITION BY exercicio)` e filtrar contribuinte em etapa posterior.
> (B) em subconsulta correlacionada por mês para simular janela analítica, pois reduz a complexidade.
> (C) `OVER()` para retornar o total geral do estado em todas as linhas.
> (D) <mark style="background:#affad1">`OVER(PARTITION BY contribuinte_id, exercicio)` para total anual por contribuinte.</mark>
> (E) `OVER(ORDER BY exercicio)` para total anual isolado por contribuinte.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > <mark style="background:#fff88f">`SUM() OVER (PARTITION BY contribuinte_id, exercicio)`</mark> soma o ano de cada contribuinte e mantém cada mês em sua linha. Particionar só por exercício (A) soma todos os contribuintes; `OVER()` (C) soma tudo; `ORDER BY` (E) gera soma acumulada.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#Consultas (SELECT)]] — vizinho · heading sem o tópico
> > — lacuna: SQL analítico (janela, CTE, JOIN, HAVING) não está no cofre.
> > **Fonte:** resolução própria (texto)

### Q13

> [!question]- Q13 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Python puro: acumulador por chave
> Uma SEFAZ recebe uma lista de dicionários Python com `{cnpj, valor_icms, status}` e precisa totalizar o ICMS por CNPJ, desconsiderando registros com `status != "VALIDO"`, sem bibliotecas externas. Nesse caso, a abordagem mais adequada é
>
> (A) converter a lista em tuplas e aplicar `reduce()` sem filtragem, pois a redução substitui validações condicionais.
> (B) <mark style="background:#affad1">implementar um dicionário acumulador por CNPJ, somando `valor_icms` apenas quando `status == "VALIDO"`.</mark>
> (C) ordenar a lista por CNPJ e aplicar `sum()` sobre todos os valores, assumindo que o `status` não altera o total.
> (D) aplicar `max()` por CNPJ para representar o total devido, pois o maior lançamento reflete a arrecadação.
> (E) converter os registros em *set* para remover duplicidades e então aplicar `sum()` nos valores remanescentes quando `status == "VALIDO"`.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > <mark style="background:#fff88f">Dicionário acumulador com filtro de `status`</mark>: soma só os válidos, por CNPJ, sem biblioteca. As demais ignoram o filtro (A, C), usam o máximo (D) ou eliminam duplicidades legítimas com `set` (E).
>
> > [!info] 🔗 Na matéria
> > — lacuna: Python (listas, dicionários) não está no cofre.
> > **Fonte:** resolução própria (texto)

### Q14

> [!question]- Q14 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Data Lake: schema-on-read
> Uma SEFAZ precisa armazenar grandes volumes de NF-e/CT-e e declarações em múltiplos formatos, preservando dados originais para auditoria e permitindo leitura com esquemas definidos na consulta. A arquitetura que atende adequadamente a essa necessidade é:
>
> (A) Banco OLTP com `schema-on-select` normalizado com histórico analítico consolidado e consultas agregadas.
> (B) *Data Warehouse* com ETL completo antes de qualquer persistência no armazenamento.
> (C) *Data Warehouse* relacional com `schema-on-write` e modelagem dimensional prévia.
> (D) *Data Mart* departamental com escopo restrito a relatórios de arrecadação configurados com `schema-on-search`.
> (E) <mark style="background:#affad1">*Data Lake* com `schema-on-read` para ingestão e retenção de dados brutos multiformato.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > <mark style="background:#fff88f">*Data Lake* guarda dados brutos multiformato e aplica o esquema só na leitura (*schema-on-read*)</mark>. O *Data Warehouse* é *schema-on-write* (esquema e ETL antes da carga); *Data Mart* é recorte departamental; OLTP é transacional.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#Data Lake]] — marcado (callout `Prova anterior`) · schema-on-read (l.936)
> > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados CD.md:936`

### Q15

> [!question]- Q15 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Hadoop e Spark: armazenamento e processamento
> Considere um ambiente fazendário com *petabytes* de documentos fiscais em *cluster*, exigindo armazenamento distribuído tolerante a falhas e também execução de análises iterativas com menor leitura repetida em disco. Nesse cenário, a combinação de sistema/*framework* que atende corretamente às necessidades é:
>
> (A) Spark SQL para replicação de blocos e HDFS para execução de *jobs* em memória.
> (B) Sqoop para armazenamento distribuído e Flume para processamento analítico iterativo.
> (C) YARN para armazenamento e Hive para processamento iterativo em memória.
> (D) HBase para armazenamento de arquivos e MapReduce para análises iterativas com *cache* em memória.
> (E) <mark style="background:#affad1">HDFS para armazenamento distribuído e Apache Spark para processamento distribuído com uso intensivo de memória.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > <mark style="background:#fff88f">HDFS armazena (blocos replicados) e Spark processa em memória</mark>, o que reduz a releitura de disco nas análises iterativas. As outras trocam os papéis (A), usam ferramentas de ingestão (B), de gerência de recursos (C) ou o MapReduce, que grava em disco entre etapas (D).
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#Hadoop]] — vizinho · o heading tem 4 linhas e não traz HDFS nem Spark
> > — lacuna: HDFS, Spark, YARN, Hive, HBase, Sqoop e Flume não estão no cofre.
> > **Fonte:** resolução própria (texto)

### Q16

> [!question]- Q16 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Pandas: preservar todos os registros do DataFrame da esquerda
> Em Python, utilizando a biblioteca Pandas, uma fiscalização estadual cruza um DataFrame de autos de infração (`df_autos`) com outro de cadastro de contribuintes (`df_cad`), ambos indexados por CNPJ, e precisa preservar todos os autos mesmo sem cadastro correspondente. Nessa situação, a operação adequada é
>
> (A) `df_cad.merge(df_autos, how="right", on="CNPJ")` sem alinhar índices explicitamente.
> (B) `df_autos.merge(df_cad, how="outer", left_index=True, right_index=True)` para incluir todos.
> (C) `df_autos.merge(df_cad, how="inner", left_index=True, right_index=True)`
> (D) <mark style="background:#affad1">`df_autos.join(df_cad, how="left")`</mark>
> (E) `pd.concat([df_autos, df_cad], axis=1, join="inner")`
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > <mark style="background:#fff88f">`df_autos.join(df_cad, how="left")`</mark> junta pelo índice (CNPJ) e preserva todas as linhas de `df_autos`. `inner` descarta autos sem cadastro; `outer` traz também cadastros sem auto. Gabarito preliminar; a alternativa (A) também preservaria os autos, mas depende do nome do nível do índice.
>
> > [!info] 🔗 Na matéria
> > — lacuna: Pandas não está no cofre.
> > **Fonte:** resolução própria (texto)

### Q17

> [!question]- Q17 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Visualização: série temporal em gráfico de linha
> Em Python, utilizando bibliotecas de visualização de dados, uma SEFAZ precisa comunicar a evolução mensal de arrecadação (índice temporal) em relatório institucional, com título e rótulos explícitos de eixos. Nesse caso, o tipo de gráfico e a prática que atendem corretamente ao requisito apresentado é usar
>
> (A) gráfico de barras empilhadas por mês como padrão para séries contínuas.
> (B) gráfico de área para indicar total acumulado mesmo quando a métrica não é cumulativa.
> (C) <mark style="background:#affad1">gráfico de linha e ajustar título/rótulos via `Matplotlib` (`set_title`, `set_xlabel`, `set_ylabel`).</mark>
> (D) `boxplot` mensal para representar tendência temporal pela mediana de cada mês.
> (E) gráfico de dispersão para substituir linha e evitar ordenação temporal do índice.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > <mark style="background:#fff88f">Evolução no tempo pede gráfico de linha</mark>, com título e rótulos pelos métodos do `Matplotlib`. Barras empilhadas e área sugerem composição ou acúmulo; `boxplot` mostra distribuição; dispersão sem ordem perde a leitura temporal.
>
> > [!info] 🔗 Na matéria
> > — lacuna: Matplotlib/Seaborn não estão no cofre.
> > **Fonte:** resolução própria (texto)

### Q18

> [!question]- Q18 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Visualização: boxplot para assimetria e outliers
> Em Python, utilizando bibliotecas de visualização de dados, um setor de fiscalização compara valores de autos de infração por tipo de tributo para identificar assimetria e possíveis *outliers* de forma padronizada. Nesse caso, a técnica de visualização que atende corretamente ao requisito apresentado é:
>
> (A) Gráfico de área empilhada por tributo, destacando proporções relativas.
> (B) Flexplot por dispersão com *jitter* sem estatística resumida por categoria.
> (C) Gráfico de linhas, usando o tipo de tributo no eixo X para sugerir continuidade.
> (D) <mark style="background:#affad1">Boxplot por categoria com Seaborn, permitindo comparar quartis e *outliers* entre tributos.</mark>
> (E) Gráfico de barras de médias por tributo, pois a média é suficiente para detectar *outliers*.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > <mark style="background:#fff88f">*Boxplot* por categoria mostra mediana, quartis e *outliers*</mark> e compara assimetria entre tributos. Barras de médias escondem a dispersão; linhas sugerem continuidade onde há categorias; área empilhada mostra proporção.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#Outliers: identificação e tratamento]] — vizinho · o heading não menciona boxplot
> > — lacuna: boxplot e Seaborn não estão no cofre.
> > **Fonte:** resolução própria (texto)

### Q19

> [!question]- Q19 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — ETL: o que caracteriza a transformação
> Considerando um *pipeline* diário que consolida arquivos fiscais CSV/JSON de sistemas legados para relatórios de arrecadação e que utiliza Pandas para padronizar datas, normalizar códigos e agregar valores, a etapa que caracteriza corretamente a transformação no processo ETL é
>
> (A) extrair incrementalmente dos sistemas transacionais por conectores de origem.
> (B) <mark style="background:#affad1">padronizar tipos, corrigir chaves de referência e agregar por contribuinte antes da carga final.</mark>
> (C) ler CSV/JSON e armazenar os arquivos brutos em diretório central sem alterações.
> (D) replicar dados brutos no data *lake* para retenção histórica e auditoria.
> (E) persistir os dados consolidados em banco analítico para consumo de BI.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > <mark style="background:#fff88f">Transformar é padronizar, corrigir chaves e agregar antes de carregar</mark>. Extrair (A), guardar bruto (C, D) e persistir o resultado (E) são as outras etapas ou o ELT.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#Transformação]] — marcado (callout `Prova anterior`) · fase de transformação (l.681)
> > [[P2 - Fluência de Dados CD#- ETL (Extração, Transformação e Carga)]] — vizinho
> > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados BD.md:681`

### Q20

> [!question]- Q20 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — ELT: carga primeiro, transformação depois
> Uma SEFAZ carrega dados fiscais brutos em um *data lake* para retenção e só realiza transformações sob demanda no ambiente analítico. Nesse caso, o padrão de engenharia de dados adequado é
>
> (A) <mark style="background:#affad1">ELT, pois a carga ocorre primeiro e a transformação é posterior conforme necessidade.</mark>
> (B) ETL, pois o *data lake* é necessariamente um destino final e não permite transformação posterior.
> (C) ETL, pois a transformação precisa ocorrer antes de qualquer persistência.
> (D) *Streaming* ETL, pois retenção histórica implica processamento em tempo real.
> (E) ETL paralelo, pois o *data lake* substitui a etapa de transformação por particionamento.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > <mark style="background:#fff88f">Carregar bruto e transformar depois é ELT</mark>; o *data lake* admite transformação posterior. No ETL, a transformação vem antes da carga.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#- ETL (Extração, Transformação e Carga)]] — marcado (callout `Prova anterior`) · lupa ETL × ELT (l.992–995)
> > [[P2 - Fluência de Dados CD#Data Lake]] — vizinho · l.947
> > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados CD.md:995` e `:947`

### Q21

> [!question]- Q21 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — K-Means: inicialização e inércia
> Considere a segmentação de contribuintes por perfil de comportamento fiscal com variáveis numéricas padronizadas e a necessidade de reduzir sensibilidade à inicialização e estabilizar agrupamentos ao longo do tempo. A prática técnica mais adequada ao aplicar K-Means ao cenário descrito é
>
> (A) definir k apenas por julgamento especialista, evitando métricas internas de validação.
> (B) trocar a distância para Manhattan, o que impacta positivamente na geometria e na convergência do algoritmo.
> (C) <mark style="background:#affad1">usar k-means++ e múltiplas inicializações, selecionando a solução com menor inércia.</mark>
> (D) fixar centroides por quartis das variáveis originais, garantindo melhor separação dos grupos.
> (E) manter os dados padronizados, mas priorizar a magnitude fiscal original na distância (por reponderação), sendo positivo para a formação dos *clusters*.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > <mark style="background:#fff88f">k-means++ e várias inicializações, ficando com a menor inércia</mark> reduzem a sensibilidade à inicialização. Manhattan muda o critério do algoritmo (que usa distância euclidiana); fixar centroides, descartar validação e reponderar a magnitude original desfazem a padronização.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#Clusterização: K-Means, DBSCAN e SOM]] — marcado (callout `Prova anterior`) · K-Means (l.569)
> > — lacuna: k-means++ e inércia não constam na nota.
> > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados CD.md:569` · resolução própria (texto)

### Q22

> [!question]- Q22 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Isolation Forest: detecção de anomalias
> Considerando a aplicação de Isolation Forest para identificar contribuintes com comportamento atípico em dados sem rótulos de fraude, com variáveis contínuas e distribuição assimétrica, o princípio técnico que fundamenta corretamente a detecção de anomalias no cenário descrito é:
>
> (A) <mark style="background:#affad1">Pontos isolados com menos partições aleatórias tendem a ter menor profundidade média e maior escore de anomalia.</mark>
> (B) O método assume relação linear entre variáveis para projetar uma fronteira separável em espaço reduzido.
> (C) A técnica mede distância ao centroide global e classifica como anomalia o que excede um limiar fixo.
> (D) Pontos anômalos são aqueles com maior densidade local quando comparados aos vizinhos mais próximos.
> (E) O método ajusta distribuições paramétricas por variável e sinaliza desvios por baixa probabilidade conjunta.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > <mark style="background:#fff88f">Anomalias são isoladas com poucos cortes aleatórios</mark>: caminho médio curto nas árvores, escore de anomalia alto. Não pressupõe linearidade, distância ao centroide, densidade alta ou distribuição paramétrica.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#Detecção de Anomalias: tipos e classificação]] — vizinho · o heading não traz Isolation Forest
> > — lacuna: Isolation Forest não está no cofre.
> > **Fonte:** resolução própria (texto)

### Q23

> [!question]- Q23 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Dados sem rótulo: aprendizado não supervisionado
> Uma Secretaria da Fazenda analisa declarações fiscais sem rótulos prévios para identificar padrões de comportamento econômico atípico entre contribuintes, visando a subsidiar auditorias. A abordagem de aprendizado de máquina corretamente aplicada ao cenário descrito é aprendizado
>
> (A) por reforço, com recompensas associadas a decisões de fiscalização em sequência temporal.
> (B) supervisionado, com uso de curva ROC para separar contribuintes sem histórico rotulado.
> (C) supervisionado, com treinamento a partir de classes de regularidade tributária.
> (D) <mark style="background:#affad1">não supervisionado, com identificação de estruturas e agrupamentos sem variável-alvo definida.</mark>
> (E) supervisionado, com definição manual de regras fiscais como variável-alvo do treinamento.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > <mark style="background:#fff88f">Sem rótulos, o aprendizado é não supervisionado</mark> (estruturas e agrupamentos sem variável-alvo). Supervisionado exige rótulo; reforço trabalha com recompensas em sequência.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#Aprendizado de máquina: tipos de aprendizado e tipos de problema]] — marcado (callout `Prova anterior`) · «não tem rótulo → não supervisionado» (l.496, l.505)
> > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados CD.md:496` e `:505`

### Q24

> [!question]- Q24 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Overfitting em classificador de inadimplência
> Um classificador de risco de inadimplência foi treinado com histórico fiscal, que apresenta desempenho elevado no treino e queda consistente em dados novos, mesmo com validação adequada. O fenômeno técnico caracterizado no cenário descrito é
>
> (A) <mark style="background:#affad1">*Overfitting*, por adaptação excessiva ao conjunto de treinamento e baixa generalização.</mark>
> (B) *Underfitting*, por ocorrer quando há divisão entre treino e teste sem estratificação.
> (C) *Underfitting*, por incapacidade de representar os padrões presentes no conjunto de treinamento.
> (D) *Underfitting*, por decorrer de baixa variância do modelo em problemas desbalanceados.
> (E) *Overfitting*, por ocorrer quando a AUC-ROC do teste se aproxima do desempenho aleatório.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > <mark style="background:#fff88f">Alto no treino e baixo em dados novos é *overfitting*</mark>: adaptação excessiva ao treino e baixa generalização. *Underfitting* é desempenho ruim também no treino.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#Overfitting e underfitting]] — marcado (callout `Prova anterior`) · tabela (l.588)
> > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados CD.md:588`

### Q25

> [!question]- Q25 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Random Forest: redução de variância
> Uma SEFAZ faz a análise de milhões de notas fiscais eletrônicas com relações não lineares, presença de ruído e necessidade de reduzir autuações indevidas decorrentes de variância do modelo. Nesse cenário, o algoritmo adequado para ser utilizado é
>
> (A) XGBoost, por maximizar ajuste aos dados sem necessidade de controle de profundidade.
> (B) Sistema baseado em regras fiscais, por incorporar conhecimento especialista e reduzir ruído estatístico.
> (C) Regressão Logística, por capturar relações não lineares sem engenharia de atributos.
> (D) Classificador linear, por minimizar complexidade e manter desempenho em padrões heterogêneos.
> (E) <mark style="background:#affad1">Random Forest, por reduzir variância via agregação de múltiplas árvores treinadas com amostragem.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > <mark style="background:#fff88f">Random Forest agrega várias árvores treinadas com amostragem e reduz a variância</mark>. XGBoost sem controle de profundidade sobreajusta; regressão logística e classificador linear não captam relações não lineares sem engenharia de atributos.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#Algoritmos de classificação: KNN, SVM, Naive Bayes e redes neurais]] — vizinho · Random Forest só na lupa visual (l.547)
> > — lacuna: Random Forest e XGBoost aparecem só como lupa de TEC.
> > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados CD.md:547` · resolução própria (texto)

### Q26

> [!question]- Q26 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Estatística descritiva para valores assimétricos
> Ao analisar grandes volumes de notas fiscais eletrônicas para apoio à fiscalização estadual, uma equipe de TI aplica estatística descritiva para compreender o comportamento dos valores declarados por contribuintes, considerando distribuições assimétricas, presença de valores extremos e necessidade de subsidiar modelos de inteligência artificial. A aplicação tecnicamente adequada das medidas de tendência central e de dispersão nesse cenário ocorre quando se
>
> (A) adota a moda como principal medida de tendência central para séries numéricas contínuas, associando-a à variância como medida de dispersão, por refletirem com maior precisão o comportamento predominante dos dados fiscais.
> (B) prioriza o uso do desvio padrão, o qual substitui outras medidas de dispersão, porque assim, assumindo normalidade implícita dos dados e empregando a média ponderada para reduzir o impacto de *outliers* na análise fiscal, as medidas serão precisas.
> (C) aplicam a média e a variância após exclusão prévia de valores extremos, garantindo homogeneidade da amostra, e se utiliza a amplitude total como medida suficiente para caracterizar a dispersão dos dados e a dessincronização dos parâmetros que interferem nas medições.
> (D) <mark style="background:#affad1">combina a mediana como medida de tendência central mais robusta em distribuições assimétricas com a utilização do intervalo interquartil como medida de dispersão, reduzindo a influência de valores extremos e fornecendo base estatística mais estável para análises exploratórias e modelos analíticos de fiscalização.</mark>
> (E) utiliza a média aritmética como medida representativa dos valores fiscais, complementando a análise com o desvio padrão, mesmo em distribuições assimétricas, por ser a abordagem mais utilizada em sistemas analíticos corporativos.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > <mark style="background:#fff88f">Mediana (tendência central) e intervalo interquartil (dispersão) resistem a valores extremos</mark> e a assimetria. Média, variância e desvio padrão são sensíveis a *outliers*; a amplitude total é a medida mais frágil.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Estatística#Medidas de Posição]] — vizinho · a nota trata de mediana, não de interquartil
> > [[P1 - Estatística#Medidas de Dispersão]] — vizinho
> > — lacuna: intervalo interquartil não está no cofre.
> > **Fonte:** resolução própria (texto)

### Q27

> [!question]- Q27 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Teste de hipóteses: H0, p-valor e erros I e II
> Uma Secretaria da Fazenda utiliza um sistema analítico para identificar subdeclaração de receitas. O sistema funciona testando a conformidade dos dados de um contribuinte contra um padrão esperado (Hipótese Nula). O analista de TI, ao configurar os parâmetros do teste, interpretar os resultados para decidir se uma auditoria presencial será aberta e fundamentar a fiscalização tecnicamente deve considerar que
>
> (A) a estatística descritiva (média e desvio padrão) torna os testes de hipóteses e o p-valor desnecessários, pois qualquer valor fora de dois desvios padrão deve ser considerado fraude comprovada, sem necessidade de inferência probabilística.
> (B) o Erro Tipo I e o Erro Tipo II são falhas exclusivas do algoritmo de inteligência artificial e não podem ser controlados ou minimizados pelo analista através do ajuste do nível de significância (alfa) do teste.
> (C) a hipótese alternativa (H₁) seja formulada como a situação de normalidade, enquanto a hipótese nula (H₀) deve expressar a fraude; nesse cenário, o Erro Tipo I ocorre quando o sistema falha em detectar uma irregularidade real.
> (D) o p-valor representa a probabilidade exata de o contribuinte ser inocente; portanto, ao encontrar um p-valor elevado, o sistema deve automaticamente gerar um alerta de fraude para evitar a ocorrência do Erro Tipo II.
> (E) <mark style="background:#affad1">a hipótese nula (H₀) é a afirmação de «não irregularidade» a ser testada; o p-valor mede quão compatíveis os dados observados são com essa hipótese, sendo que o Erro Tipo I ocorre ao acusar indevidamente um contribuinte (rejeitar H₀ verdadeira) e o Erro Tipo II ocorre ao liberar um fraudador (não rejeitar H₀ falsa).</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > <mark style="background:#fff88f">H₀ é «não irregularidade»; o p-valor mede a compatibilidade dos dados com H₀; erro I = rejeitar H₀ verdadeira; erro II = não rejeitar H₀ falsa</mark>. O p-valor não é a probabilidade de inocência (D), o analista controla α (B) e H₀ não pode expressar a fraude (C).
>
> > [!info] 🔗 Na matéria
> > [[P1 - Estatística#Testes de Hipóteses]] — marcado (callout `Prova anterior`) · p-valor (l.601) e quadro dos erros (l.582)
> > **Fonte:** cofre `MATERIAS/P1 - Estatística.md:601` e `:582`

### Q28

> [!question]- Q28 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Regressão e correlação: modelo robusto de ICMS esperado
> Um Fiscal de uma Secretaria da Fazenda está desenvolvendo um modelo para prever o ICMS esperado de empresas do setor varejista. Ele analisa variáveis como faturamento bruto, número de funcionários e volume de notas emitidas. Para garantir que o modelo seja robusto e resista a questionamentos técnicos, ele deve
>
> (A) <mark style="background:#affad1">utilizar a correlação para medir a força da associação entre as variáveis e aplicar a regressão para modelar como o ICMS reage a variações no faturamento e outras variáveis, respeitando pressupostos como a análise de resíduos e a ausência de multicolinearidade.</mark>
> (B) confiar que sistemas de Inteligência Artificial eliminam a necessidade de validação estatística, uma vez que a regressão múltipla automatizada gera coeficientes que ignoram a distribuição original dos dados e a relação entre as variáveis de entrada.
> (C) utilizar o coeficiente de correlação para provar a causalidade direta, ou seja, demonstrar que o aumento no número de funcionários causa o aumento do ICMS, o que permite dispensar modelos de regressão complexos na malha fiscal.
> (D) evitar o uso de regressão linear simples quando houver alta correlação entre variáveis independentes, pois esse fenômeno, chamado multicolinearidade, é restrito à regressão simples e impede a identificação de comportamentos atípicos.
> (E) aplicar a regressão linear múltipla apenas se todas as variáveis explicativas tiverem correlação forte e positiva entre si, garantindo que o modelo de detecção de inconsistências não apresente margem de erro.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > <mark style="background:#fff88f">Correlação mede a associação; regressão modela o efeito; o modelo exige análise de resíduos e ausência de multicolinearidade</mark>. Correlação não prova causalidade (C); multicolinearidade é problema da regressão **múltipla** (D); correlação forte entre as explicativas é justamente o defeito (E); IA não dispensa validação (B).
>
> > [!info] 🔗 Na matéria
> > [[P1 - Estatística#Regressão Linear Simples]] — vizinho · a nota não trata de pressupostos nem de multicolinearidade
> > — lacuna: multicolinearidade e pressupostos da regressão não estão no cofre.
> > **Fonte:** resolução própria (texto)

### Q29

> [!question]- Q29 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Normal, binomial e Poisson no monitoramento de riscos
> O corpo técnico de uma Secretaria da Fazenda planeja implementar um sistema de monitoramento de riscos para lotes de notas fiscais. O histórico aponta que 2% das declarações apresentam erros graves. Paralelamente, os valores de ICMS por operação seguem uma distribuição normal com média de R$ 80.000 e desvio padrão de R$ 10.000. Ao configurar os parâmetros de alerta do sistema, o auditor deve aplicar os modelos probabilísticos de forma que
>
> (A) as notas fiscais com valores superiores a R$ 110.000 sejam classificadas como risco máximo por representarem valores que excedem três desvios padrão acima da média, o que estatisticamente atinge cerca de 5% da população total de notas em uma distribuição normal.
> (B) a Distribuição Exponencial seja utilizada para prever o valor total de ICMS a ser arrecadado no mês, assumindo que a soma de variáveis aleatórias independentes (como os valores das notas) converge para uma distribuição de decaimento constante.
> (C) <mark style="background:#affad1">o número de erros graves em lotes fixos de 500 declarações seja modelado pela Distribuição Binomial, com parâmetros n = 500 e p = 0,02, podendo, para fins de simplificação no cálculo de probabilidades como P(X > N), ser aproximado pela Distribuição de Poisson, com parâmetro λ = n·p = 10.</mark>
> (D) o intervalo de confiança para valores de ICMS considerados esperados seja definido entre R$ 60.000 e R$ 100.000, o que, pela regra empírica da distribuição normal, cobrirá aproximadamente 68% de todas as operações fiscais, sinalizando como atípicas aquelas fora desse intervalo.
> (E) a probabilidade de um fiscal encontrar a primeira declaração irregular após a décima tentativa seja calculada por meio da Distribuição Binomial, utilizando n = 10 e p = 0,02, por ser este o modelo adequado para descrever o tempo ou número de ensaios até a ocorrência do primeiro sucesso.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > <mark style="background:#fff88f">Binomial (n = 500, p = 0,02) com aproximação de Poisson (λ = n·p = 10)</mark>: n grande e p pequeno. (A) R$ 110.000 está a 3σ, que deixa cerca de 0,13% na cauda, não 5%; (B) a soma converge para a normal, não para a exponencial; (D) R$ 60 mil a R$ 100 mil é ±2σ, ou seja, cerca de 95%; (E) o número de ensaios até o primeiro sucesso é geométrico, não binomial.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Estatística#Distribuições Discretas]] — marcado (callout `Prova anterior`) · Poisson como limite da Binomial (l.467)
> > **Fonte:** cofre `MATERIAS/P1 - Estatística.md:467` · resolução própria (conta e texto)

### Q30

> [!question]- Q30 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Intervalo de confiança e margem de erro
> Um analista de uma Secretaria da Fazenda precisa apresentar um relatório sobre a arrecadação média de ICMS de um setor comercial. Para que o relatório tenha validade técnica, ele decide utilizar uma amostra aleatória e construir um intervalo de confiança para a média populacional. Visando a otimizar a precisão da fiscalização, garantindo a correta aplicação dos fundamentos de inferência, e a reduzir a margem de erro, mantendo um nível de confiança elevado, o analista deve
>
> (A) interpretar o intervalo de confiança como uma garantia de que qualquer nota fiscal selecionada individualmente no futuro apresentará um valor de ICMS situado entre os limites inferior e superior estabelecidos pela amostra atual.
> (B) restringir a utilização da média aritmética da amostra como valor absoluto de arrecadação, variando a moda na construção do intervalo de confiança sempre que a população de contribuintes for considerada finita e conhecida pela base de dados da Secretaria.
> (C) reduzir o nível de confiança de 99% para 90% caso o objetivo seja obter uma faixa de valores mais estreita e precisa, aceitando um risco maior de que a verdadeira média populacional não esteja contida no intervalo calculado.
> (D) <mark style="background:#affad1">aumentar o tamanho da amostra quando desejar reduzir a margem de erro da estimativa sem precisar abrir mão de um nível de confiança elevado, garantindo assim uma estimativa mais robusta para o orçamento estadual.</mark>
> (E) considerar a média ponderada durante o cálculo do erro padrão, uma vez que, em auditorias de grandes volumes de dados (*Big Data*), a variabilidade dos valores declarados deixa de influenciar a largura do intervalo de confiança.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > Margem de erro = z·σ/√n: <mark style="background:#fff88f">aumentar n reduz a margem sem abrir mão da confiança</mark>. A (C) também estreita o intervalo, mas abandona a confiança elevada exigida no enunciado. (A) confunde IC da média com intervalo de valores individuais; (E) nega o efeito da variabilidade.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Estatística#Amostragem e Intervalos de Confiança]] — marcado (callout `Prova anterior`) · margem de erro (l.531)
> > **Fonte:** cofre `MATERIAS/P1 - Estatística.md:531`

### Q31

> [!question]- Q31 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Modelo relacional: entidades, chaves e integridade referencial
> O arquiteto de dados de uma Secretaria da Fazenda está projetando o novo banco de dados para o sistema de Arrecadação. O modelo precisa garantir que nenhum Pagamento seja registrado sem estar vinculado a um Contribuinte válido e que cada Estabelecimento seja identificado de forma exclusiva. Para assegurar a integridade e a consistência do ecossistema fiscal, o analista deve
>
> (A) tratar os Atributos como as conexões entre tabelas distintas e usar os Relacionamentos para descrever as colunas internas. Nesse cenário, permitir que a Chave Primária receba valores nulos (*null*) em casos de cadastros provisórios de empresas.
> (B) considerar que Entidades e Atributos são elementos facultativos no modelo relacional, desde que os dados estejam em Terceira Forma Normal, utilizando chaves primárias e estrangeiras apenas para acelerar as buscas (índices).
> (C) utilizar os relacionamentos lógicos para substituir as chaves estrangeiras, confiando que a integridade entre as tabelas será garantida apenas pelo código do sistema, o que torna as restrições (*constraints*) do banco de dados opcionais.
> (D) <mark style="background:#affad1">definir as Entidades como os objetos do mundo real, usar os Atributos para detalhar suas características e estabelecer a Chave Primária para identificar cada registro de forma única, enquanto a Chave Estrangeira é utilizada para conectar as tabelas e garantir a Integridade Referencial.</mark>
> (E) configurar a Chave Estrangeira para identificar cada linha dentro de sua própria tabela e reservar a Chave Primária para fazer o vínculo com tabelas externas, especialmente em tabelas de grande volume como a de Notas Fiscais.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > <mark style="background:#fff88f">Entidade = objeto do mundo real; atributo = característica; chave primária identifica a linha; chave estrangeira liga as tabelas e garante a integridade referencial</mark>. As demais trocam os papéis das chaves (E), admitem chave primária nula (A) ou tornam as *constraints* opcionais (C).
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#- Conceitos e Fundamentos de Modelo Relacional;]] — marcado (callout `Prova anterior`) · chave primária × nula (l.303)
> > [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]] — vizinho
> > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados BD.md:303`

### Q32

> [!question]- Q32 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Normalização até a 3FN
> Uma Secretaria da Fazenda Estadual mantém um sistema corporativo de controle de lançamentos tributários. O modelo inicial utiliza:
> `LANÇAMENTO_FISCAL (CPF_Contribuinte, Nome_Contribuinte, Endereço, Código_Tributo, Descrição_Tributo, Alíquota, Número_Lançamento, Data_Lançamento, Valor_Devido)`
> Auditorias internas identificaram redundâncias, anomalias de atualização e inconsistências históricas, especialmente quando há alteração de alíquotas e atualização cadastral de contribuintes. Diante disso, a equipe de TI decidiu reestruturar o modelo aplicando normalização até a Terceira Forma Normal (3FN), sob a perspectiva estritamente estrutural, desconsiderando requisitos de histórico temporal ou versionamento de dados e respeitando dependências funcionais clássicas e integridade referencial. Considerando a aplicação prática das formas normais nesse contexto, a técnica que representa corretamente um modelo em 3FN é:
>
> (A) <mark style="background:#affad1">Modelar entidades distintas para `Contribuinte`, `Tributo` e `Lançamento Fiscal`, assegurando que os atributos cadastrais do contribuinte dependam exclusivamente do CPF; os atributos `descrição` e `alíquota` dependam apenas do `Código_Tributo`; e a tabela de Lançamento contenha somente chaves estrangeiras e atributos diretamente relacionados ao evento do lançamento.</mark>
> (B) Estruturar o modelo em `Contribuinte`, `Tributo` e `Lançamento Fiscal`, mantendo, porém, a alíquota também na tabela de lançamento para garantir rastreabilidade histórica, considerando que a duplicidade é aceitável desde que exista consistência lógica controlada por regras de aplicação.
> (C) Decompor a relação original em tabelas de `Contribuinte` e `Lançamento Fiscal`, mantendo os atributos de tributo (`descrição` e `alíquota`) na tabela de `lançamento`, sob o argumento de que a alíquota está funcionalmente associada ao momento do lançamento e, portanto, não caracteriza dependência transitiva.
> (D) Criar tabelas independentes para `Contribuinte`, `Tributo` e `Lançamento Fiscal`, permitindo que a tabela de `Tributo` possua múltiplos registros por código, diferenciados pela data de vigência da alíquota, mesmo sem uma entidade específica de histórico, assumindo que isso não compromete a 3FN por se tratar de dependência temporal.
> (E) Separar `Contribuinte` e `Tributo` em entidades próprias, mas manter na tabela de `Lançamento Fiscal` tanto o `Código_Tributo` quanto a `Descrição_Tributo`, visando reduzir junções em consultas analíticas, aceitando a duplicação controlada como compatível com a 3FN em ambientes de *Data Warehouse* operacional.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > Na 3FN cada atributo depende da chave, de toda a chave e só dela: <mark style="background:#fff88f">dados do contribuinte dependem do CPF; descrição e alíquota, do código do tributo; o lançamento guarda só chaves estrangeiras e dados do evento</mark>. Manter alíquota ou descrição no lançamento (B, C, E) é dependência transitiva; (D) mistura histórico, que o enunciado manda ignorar.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#- Normalização]] — vizinho · 2 linhas; a 3FN só aparece em prova anterior (l.316)
> > — lacuna: 3FN e dependência transitiva não estão no cofre.
> > **Fonte:** resolução própria (texto)

### Q33

> [!question]- Q33 · Tecnologia da Informação · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Dados estruturados, semiestruturados e não estruturados
> O Diretor de TI de uma Secretaria da Fazenda precisa modernizar a arquitetura de dados da fiscalização, que atualmente lida com cadastros de contribuintes armazenados em tabelas relacionais, Notas Fiscais Eletrônicas em formato XML e relatórios de fiscalização em PDF e texto livre (linguagem natural), em geral tratados como dados não estruturados para fins arquiteturais e analíticos, podendo demandar técnicas de extração e processamento para uso sistemático. Para garantir que a estratégia de armazenamento e análise seja eficiente e compatível com as características desses diferentes tipos de dados, o analista responsável deve classificá-los e tratá-los considerando que
>
> (A) a infraestrutura fazendária deve focar em dados estruturados, pois qualquer informação textual ou documental de fiscalização pode ser convertida automaticamente em colunas de tabelas sem perda de contexto ou significado para o fisco.
> (B) <mark style="background:#affad1">os dados estruturados possuem esquema rígido e organização tabular; os semiestruturados possuem metadados e organização hierárquica que permitem flexibilidade; e os não estruturados carecem de um modelo predefinido, exigindo ferramentas específicas de processamento e análise para coexistirem no ecossistema de fiscalização.</mark>
> (C) os dados estruturados, como os cadastros de contribuintes, possuem esquema flexível e ausência de organização fixa, sendo ideais para armazenar documentos XML sem necessidade de validação ou transformação para o modelo relacional.
> (D) os dados não estruturados possuem esquemas rígidos e tabelas normalizadas previamente definidas, o que permite sua inserção direta em bancos de dados SQL transacionais para consultas imediatas.
> (E) os dados semiestruturados, como o XML das Notas Fiscais, são caracterizados pela ausência de metadados e organização hierárquica, devendo ser tratados apenas como objetos binários para evitar a complexidade da extração de campos específicos.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > <mark style="background:#fff88f">Estruturado = esquema rígido e tabular; semiestruturado = metadados e hierarquia (XML, JSON); não estruturado = sem modelo predefinido</mark>. As demais trocam as características (C, D, E) ou prometem converter tudo em tabelas (A).
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#- Big Data]] — marcado (callout `Prova anterior`) · «estruturados, semiestruturados, não estruturados» (l.574)
> > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados BD.md:574`

### Q34

> [!question]- Q34 · Tecnologia da Informação (NF-e e EFD) · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Estrutura padronizada da NF-e e da EFD ICMS/IPI
> Em uma Secretaria da Fazenda, a fiscalização eletrônica utiliza dados da Nota Fiscal Eletrônica (NF-e) e da Escrituração Fiscal Digital (EFD ICMS/IPI) para cruzamentos automatizados, identificação de inconsistências e apoio à auditoria tributária. Esses documentos possuem estruturas padronizadas que organizam informações cadastrais, fiscais e operacionais em campos e registros específicos. Para tanto, a equipe técnica responsável por essa implementação deve considerar que:
>
> (A) A estrutura da NF-e não prevê separação entre dados do emitente e do destinatário, pois essas informações são inferidas a partir do certificado digital; na EFD ICMS/IPI, os blocos são organizados por período fiscal, sem distinção entre registros cadastrais, documentos fiscais e apuração de tributos.
> (B) Tanto a NF-e quanto a EFD ICMS/IPI utilizam estruturas livres de padronização rígida de campos e registros, permitindo que cada unidade federativa defina seus próprios grupos XML e blocos de escrituração conforme necessidades locais de fiscalização.
> (C) <mark style="background:#affad1">No XML da NF-e, informações essenciais para a fiscalização, como `identificação da operação, emitente, destinatário, produtos, tributos e totais`, estão organizadas em grupos como *ide, emit, dest, det e total*; já na EFD ICMS/IPI, dados fiscais relevantes são estruturados em blocos, como Bloco C (documentos fiscais de mercadorias), Bloco E (apuração do ICMS) e Bloco 0 (cadastro e abertura do arquivo), permitindo validações e cruzamentos eletrônicos.</mark>
> (D) A NF-e concentra os dados fiscais principais no grupo *infAdic*, enquanto os dados cadastrais do contribuinte são armazenados fora do XML principal; na EFD ICMS/IPI, os registros de apuração do imposto estão restritos ao Bloco C, sendo os demais blocos utilizados para informações acessórias sem impacto fiscal.
> (E) No XML da NF-e, os tributos incidentes sobre as operações são informados no grupo `total`, sem detalhamento por item; na EFD ICMS/IPI, os dados de documentos fiscais são consolidados diretamente no Bloco E, dispensando a escrituração detalhada de notas fiscais nos registros do Bloco C.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > <mark style="background:#fff88f">O XML da NF-e se organiza em grupos padronizados (ide, emit, dest, det, total) e a EFD em blocos: 0 (cadastro), C (documentos fiscais), E (apuração)</mark>. As demais negam a padronização (B), misturam blocos (D, E) ou apagam a distinção cadastral (A).
>
> > [!info] 🔗 Na matéria
> > [[P1 - Auditoria#2.1 Guia Prático da EFD-ICMS/IPI — Estrutura de Blocos e Registros]] — marcado (callout `Prova anterior`) · blocos da EFD (l.1506)
> > [[P1 - Auditoria#3. AJUSTE SINIEF Nº 07/2005 — NF-e]] — vizinho · a nota traz a NF-e, mas não os grupos do XML
> > — lacuna: grupos do XML da NF-e (ide, emit, dest, det, total) não constam.
> > **Fonte:** cofre `MATERIAS/P1 - Auditoria.md:1506` · resolução própria (texto)

### Q35

> [!question]- Q35 · Tecnologia da Informação (gestão de projetos) · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Métodos tradicionais × ágeis
> Em uma Secretaria da Fazenda, a área de TI conduz projetos de desenvolvimento e evolução de sistemas corporativos, como módulos de arrecadação, fiscalização eletrônica e integração com o SPED – Sistema Público de Escrituração Digital. Parte desses projetos possui requisitos bem definidos e estabilidade normativa, enquanto outros demandam adaptações frequentes em função de mudanças legais e necessidades da fiscalização. A não atenção às características específicas que distinguem modelos de gestão de projetos tradicionais daquelas dos métodos ágeis pode conduzir ao sucesso ou ao fracasso do projeto. Para a aplicação da metodologia correta, a equipe técnica deve considerar que
>
> (A) a principal diferença entre métodos tradicionais e ágeis está no uso de ferramentas tecnológicas, sendo que métodos ágeis exigem plataformas específicas de automação e os modelos tradicionais dependem de controles manuais e relatórios físicos.
> (B) métodos tradicionais e ágeis em projetos de TI no setor público apresentam abordagens idênticas quanto ao tratamento de riscos, comunicação com *stakeholders* e gestão de mudanças, diferenciando-se apenas na nomenclatura das etapas do projeto.
> (C) <mark style="background:#affad1">os modelos tradicionais priorizam planejamento detalhado e definição prévia de escopo, sendo mais adequados a projetos com requisitos estáveis e baixa incerteza; os métodos ágeis trabalham com ciclos curtos e incrementais, aceitam mudanças ao longo do projeto e enfatizam a colaboração contínua com o usuário.</mark>
> (D) os métodos ágeis eliminam a fase de planejamento e documentação, focando na entrega de código funcional, enquanto os modelos tradicionais são incompatíveis com qualquer tipo de revisão de requisitos após o início do projeto.
> (E) as entregas nos modelos tradicionais ocorrem de forma contínua e incremental, permitindo ajustes frequentes, enquanto os métodos ágeis concentram a entrega ao final do projeto para garantir estabilidade arquitetural e conformidade institucional.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > <mark style="background:#fff88f">Tradicional: planejamento detalhado e escopo prévio, para requisitos estáveis. Ágil: ciclos curtos e incrementais, aceita mudança, colaboração contínua</mark>. As outras trocam os modelos (E), exageram («eliminam o planejamento», D) ou negam a diferença (A, B).
>
> > [!info] 🔗 Na matéria
> > — lacuna: gestão de projetos (tradicional × ágil) não está no cofre.
> > **Fonte:** resolução própria (texto)

### Q36

> [!question]- Q36 · Tecnologia da Informação (BI) · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Modelagem dimensional: Star Schema × Snowflake Schema
> Uma Secretaria da Fazenda está implantando um ambiente analítico para acompanhar a arrecadação de ICMS ao longo dos anos. O objetivo é permitir análises por período, contribuinte, atividade econômica e localidade, bem como cálculos de totais, médias e comparações temporais. O time de TI optou por utilizar modelagem dimensional, avaliando o uso de *Star Schema* e *Snowflake Schema* conforme as necessidades de desempenho e manutenção do modelo. Nessa avaliação, o time observou que
>
> (A) o *Snowflake Schema* elimina a necessidade de chaves substitutas nas dimensões, pois prioriza chaves naturais oriundas dos sistemas transacionais, garantindo consistência entre os dados operacionais e o ambiente analítico fiscal.
> (B) <mark style="background:#affad1">a modelagem dimensional organiza os eventos de arrecadação em uma tabela fato contendo métricas, enquanto dimensões fornecem o contexto analítico; no *Star Schema* essas dimensões se ligam diretamente à tabela fato de forma desnormalizada, enquanto no *Snowflake Schema* algumas dimensões são normalizadas para representar hierarquias, com impacto em desempenho e manutenção.</mark>
> (C) a tabela que registra cada documento fiscal com seu respectivo valor de ICMS deve ser modelada como dimensão, pois concentra atributos descritivos relevantes ao negócio, enquanto as informações de tempo e contribuinte devem compor tabelas fato para viabilizar agregações e análises cruzadas no ambiente analítico.
> (D) as dimensões no *Star Schema* são obrigatoriamente normalizadas em múltiplas tabelas para representar hierarquias como tempo e localização, reduzindo redundância e aumentando a eficiência das consultas analíticas em ambientes de grande volume de dados fiscais.
> (E) a modelagem dimensional pressupõe que métricas como valor arrecadado e quantidade de documentos sejam armazenadas em tabelas separadas por tipo de análise, evitando a centralização em uma única tabela fato e facilitando o controle de integridade referencial.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > <mark style="background:#fff88f">Fato = métricas; dimensões = contexto. No Star as dimensões são desnormalizadas e ligadas direto ao fato; no Snowflake, algumas são normalizadas em hierarquias</mark>. (D) inverte («Star obrigatoriamente normalizado»); (C) inverte fato e dimensão; (E) nega a tabela fato central; (A) nega as chaves substitutas.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#- Modelagem Dimensional]] — vizinho · 2 linhas; Star e Snowflake não constam
> > — lacuna: Star Schema e Snowflake Schema não estão no cofre.
> > **Fonte:** resolução própria (texto)

### Q37

> [!question]- Q37 · Tecnologia da Informação (gestão ágil) · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Kanban: fluxo, WIP e métricas
> Uma Secretaria da Fazenda utiliza Kanban para gerenciar a fila de demandas da área de TI relacionada à fiscalização eletrônica, como ajustes em regras de validação de NF-e, correções em cruzamentos da EFD ICMS/IPI e melhorias em relatórios analíticos com o objetivo de aumentar a previsibilidade das entregas, reduzir acúmulo de trabalho e melhorar o fluxo contínuo das atividades. Para isso, a equipe que acompanha as métricas operacionais e aplica os princípios do método deve considerar que, na aplicação prática,
>
> (A) a principal métrica do Kanban é a taxa de utilização individual dos membros da equipe, pois o método prioriza eficiência local; o fluxo é avaliado pela quantidade de tarefas iniciadas, independentemente de sua conclusão.
> (B) as mudanças no processo no Kanban só podem ocorrer ao final de períodos previamente definidos, sendo as métricas de fluxo utilizadas para relatórios históricos, não impactando na gestão diária das demandas.
> (C) o Kanban exige iterações com duração fixa e planejamento formal no início de cada ciclo, utilizando velocidade (*velocity*) como principal métrica para prever a capacidade da equipe ao longo do tempo.
> (D) o limite de trabalho em progresso (WIP) é definido para fins de controle gerencial, não influenciando diretamente o tempo de entrega; métricas como *lead time* e *cycle time* são secundárias em relação ao volume total de demandas concluídas.
> (E) <mark style="background:#affad1">o Kanban orienta a visualização do fluxo de trabalho e a limitação do WIP para melhorar a fluidez das atividades; métricas como *lead time*, *cycle time* e *throughput* apoiam decisões de melhoria contínua no atendimento às demandas fiscais.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > <mark style="background:#fff88f">Kanban visualiza o fluxo, limita o WIP e mede *lead time*, *cycle time* e *throughput* para melhoria contínua</mark>. Iterações fixas e *velocity* são do Scrum (C); o WIP limita o tempo de entrega (D); o Kanban não espera período para mudar (B).
>
> > [!info] 🔗 Na matéria
> > — lacuna: Kanban não está no cofre.
> > **Fonte:** resolução própria (texto)

### Q38

> [!question]- Q38 · Tecnologia da Informação (arquitetura) · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Arquitetura monolítica × microsserviços
> Uma Secretaria da Fazenda mantém um sistema corporativo que integra cadastro de contribuintes, arrecadação, fiscalização eletrônica e relatórios gerenciais. Com o aumento do volume de acessos e a necessidade de evoluir módulos de forma independente, a equipe de TI avalia manter a arquitetura atual ou migrar gradualmente para microsserviços, entendendo que
>
> (A) <mark style="background:#affad1">os módulos em uma arquitetura monolítica compartilham o mesmo ciclo de implantação e execução, o que simplifica o desenvolvimento inicial; já em microsserviços, cada serviço pode ser implantado e escalado de forma independente, exigindo maior maturidade em integração, monitoramento e gestão operacional.</mark>
> (B) a adoção de microsserviços elimina a necessidade de testes integrados e observabilidade, pois cada serviço funciona de maneira isolada, enquanto sistemas monolíticos dependem de ferramentas externas para garantir confiabilidade.
> (C) a arquitetura monolítica impede qualquer tipo de escalabilidade seletiva, pois todos os componentes precisam ser replicados integralmente, enquanto microsserviços eliminam dependências entre módulos e dispensam mecanismos de comunicação entre serviços.
> (D) microsserviços são indicados apenas para sistemas pequenos e estáveis, pois a fragmentação do sistema aumenta a complexidade de implantação, tornando inviável o uso em ambientes críticos como os de arrecadação estadual.
> (E) a arquitetura monolítica facilita a governança e o controle transacional distribuído entre módulos independentes, enquanto microsserviços concentram dados e regras de negócio em um único repositório para simplificar a consistência.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > <mark style="background:#fff88f">Monolito: mesmo ciclo de implantação, mais simples no início. Microsserviços: implantação e escala independentes, com mais exigência de integração, monitoramento e operação</mark>. As demais prometem eliminar testes (B) ou dependências (C), proíbem o uso em sistemas críticos (D) ou invertem os papéis (E).
>
> > [!info] 🔗 Na matéria
> > — lacuna: monolito × microsserviços não está no cofre.
> > **Fonte:** resolução própria (texto)

### Q39

> [!question]- Q39 · Tecnologia da Informação (gestão ágil) · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Scrum e Manifesto Ágil
> Uma Secretaria da Fazenda iniciou a modernização de seus sistemas de arrecadação e fiscalização, optando pela adoção de métodos ágeis para lidar com mudanças frequentes de requisitos legais e priorização dinâmica de demandas. A equipe de TI passou a utilizar o *framework* Scrum como base de trabalho, alinhando-se aos valores do Manifesto Ágil. Na aplicação dos princípios do Manifesto Ágil e da estrutura do Scrum na condução dos projetos,
>
> (A) os eventos do Scrum substituem o planejamento tradicional de projetos, com pouca necessidade de definição de metas. Os artefatos são utilizados para registro histórico.
> (B) o Scrum segue rigidamente um plano predefinido, tentando evitar mudanças frequentes de requisitos legais.
> (C) o Scrum Master é responsável por definir o escopo do produto e aprovar entregas ao final de cada Sprint. Os eventos são opcionais e podem ser suprimidos para aumentar a velocidade do time.
> (D) <mark style="background:#affad1">o Product Owner é responsável por maximizar o valor do produto, o Scrum Master atua como facilitador do *framework*. Os eventos estruturam o ciclo iterativo.</mark>
> (E) os papéis no Scrum são hierárquicos e o gerente de projetos exerce autoridade direta sobre o time. Os artefatos do Scrum têm função mais administrativa do que decisória.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > <mark style="background:#fff88f">O Product Owner maximiza o valor do produto; o Scrum Master facilita o *framework*; os eventos estruturam a iteração</mark>. Não é o Scrum Master que define escopo (C), o Scrum não segue plano rígido (B) nem tem hierarquia de gerente (E).
>
> > [!info] 🔗 Na matéria
> > — lacuna: Scrum não está no cofre.
> > **Fonte:** resolução própria (texto)

### Q40

> [!question]- Q40 · Tecnologia da Informação (segurança) · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Princípios da segurança da informação e controles
> Uma Secretaria da Fazenda está implantando um novo sistema para recepção, processamento e auditoria de documentos fiscais eletrônicos. O sistema permite o envio de arquivos por contribuintes, valida a autoria dos documentos, garante que os dados não sejam alterados durante o tráfego ou armazenamento, assegura a continuidade do serviço mesmo diante de falhas e impede que o emissor negue posteriormente o envio das informações. No setor público, ao alinhar as práticas de governança de TI aos princípios fundamentais da Segurança da Informação, deve-se considerar que
>
> (A) a confidencialidade é assegurada por segregação de ambientes, a integridade por *backups* incrementais, a disponibilidade por criptografia assimétrica, a autenticidade por controle de perfis de acesso e o não repúdio por autenticação multifator sem uso de certificados.
> (B) o emprego de *logs* de acesso e *hash* garante a autenticidade dos documentos, a assinatura digital assegura a integridade, a criptografia garante a disponibilidade do sistema, o uso de certificados digitais foca na confidencialidade e o não repúdio depende de políticas administrativas.
> (C) <mark style="background:#affad1">o uso de criptografia no tráfego protege a confidencialidade, a validação por *hash* assegura a integridade dos dados, a infraestrutura redundante garante a disponibilidade do sistema, os certificados digitais confirmam a autenticidade dos emissores, e as assinaturas digitais vinculam o envio ao responsável, assegurando o não repúdio.</mark>
> (D) a adoção de *backups* periódicos atende à confidencialidade das informações, enquanto o controle de acesso lógico garante a integridade dos dados fiscais, sendo a disponibilidade assegurada por autenticação forte, e o não repúdio, obtido por registros de *log* do sistema.
> (E) a integridade dos documentos fiscais é garantida por criptografia simétrica, a confidencialidade por controle de versões, a disponibilidade por trilhas de auditoria, a autenticidade por balanceamento de carga e o não repúdio por autenticação baseada em usuário e senha.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > <mark style="background:#fff88f">Criptografia = confidencialidade; *hash* = integridade; redundância = disponibilidade; certificado digital = autenticidade; assinatura digital = não repúdio</mark>. As demais associam cada controle ao princípio errado.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Segurança da informação; malwares; backup]] — marcado (callout `Prova anterior`) · pilares (l.86) e certificação digital (l.275)
> > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:86` e `:275`

### Q41

> [!question]- Q41 · Tecnologia da Informação (segurança) · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Gestão de riscos e privilégio mínimo
> Durante uma auditoria preventiva nos *logs* do sistema de arrecadação da Secretaria da Fazenda, a equipe de TI detecta que uma conta de serviço, utilizada para integração com bancos, está realizando tentativas de acesso a tabelas de sigilo fiscal que não pertencem ao seu escopo. O Fiscal suspeita de um código malicioso explorando uma configuração de permissões excessivas. Para mitigar o risco de exfiltração de dados e restabelecer a governança de segurança, a ação prática mais adequada, baseada em gestão de riscos, é
>
> (A) implementar imediatamente um processo de classificação de toda a base de dados como «sigilosa» para eliminar a ameaça detectada, porque as vulnerabilidades de sistema são corrigidas automaticamente por essa mudança de rótulo e, então, o risco residual será aceitável após o reinício dos serviços.
> (B) substituir a política de controle de acesso discricionário por uma autenticação multifator para a conta de serviço, focando no bloqueio de ameaças externas, uma vez que vulnerabilidades internas de permissão de acesso não geram impacto financeiro ou legal significativo para o fisco.
> (C) priorizar a atualização das políticas formais de segurança para incluir novas punições disciplinares, partindo do princípio de que ameaças internas são neutralizadas por normas administrativas, e manter os perfis de acesso atuais até que a classificação das informações seja revisada pela diretoria.
> (D) <mark style="background:#affad1">realizar o mapeamento do agente causador da atividade atípica e identificar a falha de configuração ou falta de controle que permitiu o desvio; em seguida, aplicar o princípio do privilégio mínimo para reduzir o risco, ajustando os controles de acesso com base na criticidade da informação atacada.</mark>
> (E) isolar o servidor afetado para tratar a vulnerabilidade técnica de *hardware*, pois o risco é inerente aos sistemas legados e a classificação da informação não deve ser usada para restringir integrações automatizadas entre sistemas fiscais e bancários.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > <mark style="background:#fff88f">Identificar a causa e a falha de controle e aplicar o privilégio mínimo, com acesso proporcional à criticidade</mark> é o ciclo de gestão de risco. Mudar rótulo (A), só autenticar (B), só punir (C) ou culpar *hardware* (E) não reduzem a permissão excessiva.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Segurança da informação; malwares; backup]] — vizinho · controles de segurança (l.176) e ISO 27002 (l.538); «privilégio mínimo» não consta
> > — lacuna: «privilégio mínimo» não consta.
> > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:176` e `:538` · resolução própria (texto)

### Q42

> [!question]- Q42 · Tecnologia da Informação (integração) · FCC 2026 (SEFAZ-MT, FTE, Específicos) — APIs REST e JSON
> Uma Secretaria da Fazenda precisa integrar sistemas internos de fiscalização com aplicações externas, como portais de serviços ao contribuinte e plataformas de análise de dados. Para isso, a equipe de TI aplica APIs baseadas em *Web Services* REST, utilizando JSON como formato de troca de dados, porque
>
> (A) *Web Services* REST exigem o uso exclusivo do protocolo SOAP e contratos formais WSDL, garantindo padronização rígida e validação estrutural das mensagens trocadas entre os sistemas integrados.
> (B) <mark style="background:#affad1">APIs REST utilizam recursos identificados por URIs, que operam de forma *stateless*, exploram métodos HTTP para ações sobre esses recursos e frequentemente empregam JSON como formato leve de representação.</mark>
> (C) em serviços REST, o formato JSON é utilizado nas requisições, sendo as respostas obrigatoriamente retornadas em XML para garantir compatibilidade com navegadores e sistemas legados da administração pública.
> (D) APIs REST focam em sessões mantidas no servidor para identificar o estado do cliente, o que facilita o controle transacional em integrações entre sistemas fiscais e garante maior segurança nas comunicações.
> (E) o uso de APIs REST elimina a necessidade de versionamento, pois mudanças nos contratos de dados são automaticamente absorvidas pelos consumidores, desde que o formato JSON seja mantido.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > <mark style="background:#fff88f">REST: recursos por URI, sem estado (*stateless*), métodos HTTP e, em geral, JSON</mark>. SOAP/WSDL é outro estilo (A); REST não obriga XML na resposta (C); não guarda sessão no servidor (D); versionamento continua necessário (E).
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#APIs]] — vizinho · a nota define API, mas não REST nem JSON
> > — lacuna: REST, JSON e *stateless* não constam.
> > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados CD.md:780` · resolução própria (texto)

### Q43

> [!question]- Q43 · Tecnologia da Informação (LGPD) · FCC 2026 (SEFAZ-MT, FTE, Específicos) — LGPD: tratamento pelo Poder Público e papel da ANPD
> Uma Secretaria da Fazenda realiza o tratamento de dados pessoais de contribuintes para fins de arrecadação, fiscalização tributária, cobrança administrativa e cumprimento de obrigações legais. Parte desses dados é compartilhada com outros órgãos públicos e processada por empresas contratadas para manutenção de sistemas e análise de dados fiscais. O Fiscal e a equipe de TI da Secretaria devem fundamentalmente conhecer as hipóteses legais de tratamento de dados pelo Poder Público, os direitos dos titulares, as responsabilidades dos agentes de tratamento e o papel da Autoridade Nacional de Proteção de Dados (ANPD) porque, na aplicação da legislação de proteção de dados,
>
> (A) <mark style="background:#affad1">o Poder Público pode tratar dados pessoais sem consentimento quando necessário para o cumprimento de obrigação legal ou para a execução de políticas públicas previstas em leis e regulamentos, devendo assegurar os direitos dos titulares compatíveis com a finalidade do tratamento.</mark>
> (B) os direitos dos titulares de dados pessoais são automaticamente suspensos quando o tratamento ocorre no âmbito da administração tributária. A ANPD limita-se a registrar incidentes de segurança, sem poder para emitir normas ou aplicar sanções administrativas.
> (C) o Poder Público pode tratar dados pessoais somente mediante consentimento expresso do titular, sendo vedado o tratamento para fins de fiscalização tributária sem autorização individual. A ANPD atua como órgão consultivo, sem competência normativa ou fiscalizatória sobre órgãos estaduais.
> (D) o tratamento de dados pessoais pelo Poder Público limita-se às atividades de políticas públicas previstas em planos governamentais formais, sendo proibido o compartilhamento com operadores contratados. Os direitos dos titulares não se aplicam a dados utilizados para arrecadação de tributos.
> (E) a responsabilidade pelo tratamento de dados pessoais recai sobre o operador contratado, desde que este utilize infraestrutura própria. A ANPD possui atuação restrita a empresas privadas, não alcançando órgãos da administração pública direta.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > <mark style="background:#fff88f">O Poder Público trata dados sem consentimento para cumprir obrigação legal ou executar políticas públicas previstas em lei, e mantém os direitos do titular</mark> (LGPD, arts. 7º e 23). Os direitos não se suspendem na área tributária (B, D), o consentimento não é a única base (C) e a ANPD alcança o Poder Público (B, C, E).
>
> > [!info] 🔗 Na matéria
> > [[P1 - Direito Administrativo#LGPD — Poder Público (arts. 23 a 32)]] — marcado (callout `Prova anterior`) · art. 23 (l.779)
> > **Fonte:** cofre `MATERIAS/P1 - Direito Administrativo.md:779`

### Q44

> [!question]- Q44 · Tecnologia da Informação (segurança) · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Controles técnicos para CIA, autenticidade e não repúdio
> No contexto de uma Secretaria da Fazenda, que mantém sistemas corporativos para recepção, processamento e auditoria de documentos fiscais eletrônicos, considere as práticas de Governança e Segurança da Informação, a combinação de controles técnicos que atende simultaneamente aos princípios de confidencialidade, integridade, disponibilidade, autenticidade e não repúdio. Nesse contexto, a boa prática de segurança
>
> (A) utiliza segregação de redes e *firewalls* perimetrais para restringir acessos indevidos, adota políticas de *backup* diário para preservação dos dados, aplica autenticação multifator nos sistemas críticos e mantém registros operacionais para posterior análise de eventos.
> (B) centraliza os dados fiscais em ambiente controlado com permissões hierarquizadas, utiliza rotinas de auditoria periódica para verificação de consistência, mantém alta disponibilidade por balanceamento de carga e adota termos de responsabilidade para atribuição de ações aos usuários do sistema.
> (C) <mark style="background:#affad1">emprega criptografia em repouso e em trânsito para proteção dos dados fiscais, utiliza mecanismos de *hash* e controle de versões para garantir integridade, adota infraestrutura redundante com monitoramento contínuo para assegurar disponibilidade, aplica autenticação forte baseada em certificados digitais para validação da identidade dos usuários e registra assinaturas digitais vinculadas a *logs* imutáveis para garantir não repúdio.</mark>
> (D) prioriza o controle de acesso lógico por perfis administrativos, mantém cópias periódicas de segurança para recuperação de dados, utiliza autenticação por usuário e senha reforçada, e centraliza os registros de auditoria em banco relacional protegido por permissões de leitura.
> (E) implementa criptografia nos canais externos de comunicação, assegura a integridade por meio de validações aplicacionais internas, mantém servidores de contingência ativados sob demanda e utiliza autenticação federada para facilitar o acesso aos sistemas fiscais corporativos.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > <mark style="background:#fff88f">Só a (C) cobre os cinco princípios</mark>: criptografia (confidencialidade), *hash* e versões (integridade), redundância e monitoramento (disponibilidade), certificado digital (autenticidade) e assinatura digital com *logs* imutáveis (não repúdio). As demais deixam algum princípio sem controle (por exemplo, sem assinatura digital não há não repúdio).
>
> > [!info] 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Segurança da informação; malwares; backup]] — marcado (callout `Prova anterior`) · pilares (l.86) e MFA (l.194)
> > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:86` e `:194`

### Q45

> [!question]- Q45 · Tecnologia da Informação (LGPD) · FCC 2026 (SEFAZ-MT, FTE, Específicos) — LGPD: incidente de segurança (phishing) e comunicação à ANPD
> O Centro de Operações de Segurança (SOC) de uma Secretaria da Fazenda detectou uma campanha de *e-mails* fraudulentos direcionada aos auditores fiscais. Alguns servidores clicaram em *links* que simulavam o portal interno, resultando na instalação de *malware* e no potencial acesso não autorizado a dados pessoais de contribuintes. Considerando as obrigações da Secretaria como Controladora de dados e as diretrizes da Lei Geral de Proteção de Dados (LGPD), especialmente quanto à adoção de medidas de segurança, prevenção e responsabilização, a equipe de TI deve
>
> (A) instalar ferramentas de antivírus para eliminar as ameaças, considerando que *malware* e *phishing* são independentes do comportamento dos servidores. No relatório de conformidade, informar que a LGPD não abrange incidentes de destruição ou acesso indevido, focando na coleta inicial dos dados.
> (B) comunicar o incidente à Autoridade Nacional de Proteção de Dados (ANPD), para que ela proceda à análise de causa raiz ou treinamento de usuários, visto que a LGPD restringe-se ao cumprimento de bases legais para o tratamento, e não à gestão ativa de riscos de engenharia social.
> (C) tratar o incidente como uma falha técnica de *firewall*, uma vez que a LGPD não se aplica a vazamentos causados por ações humanas, limitando-se a erros em processos de processamento automatizado.
> (D) classificar o *phishing* como um tipo de *hardware* malicioso, pois a LGPD não obriga o órgão público a implementar controles preventivos de segurança da informação.
> (E) <mark style="background:#affad1">identificar a engenharia social como método de manipulação humana e o *phishing* como vetor do ataque, adotando medidas de contenção e remediação. Deve, ainda, tratar o acesso não autorizado como incidente de segurança envolvendo dados pessoais e avaliar a necessidade de comunicação à ANPD e aos titulares, conforme o risco e o impacto.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > <mark style="background:#fff88f">A engenharia social é a manipulação humana; o *phishing* é o vetor</mark>; o acesso não autorizado é incidente de segurança com dados pessoais, e o controlador avalia a comunicação à ANPD e aos titulares conforme o risco (LGPD, art. 48). A LGPD alcança acesso indevido (A), vazamentos por ação humana (C) e impõe controles preventivos ao órgão público (D); a ANPD não faz a gestão do risco por ele (B).
>
> > [!info] 🔗 Na matéria
> > [[P1 - Direito Administrativo#LGPD — Segurança e governança (arts. 46 a 51)]] — marcado (callout `Prova anterior`) · art. 48 (l.896)
> > **Fonte:** cofre `MATERIAS/P1 - Direito Administrativo.md:896`

### Q46

> [!question]- Q46 · Legislação Tributária Estadual (MT) · FCC 2026 (SEFAZ-MT, FTE, Específicos) — RICMS/MT: disposições comuns aos benefícios fiscais
> O RICMS/MT contém um capítulo que trata das disposições comuns à aplicação de benefícios fiscais. Ressalvada disposição expressa em contrário,
>
> (A) quando for exigido termo de credenciamento, de opção, de adesão ou de migração para fruição de benefício fiscal, o termo será firmado, em unidade da Sefaz, pessoalmente, pelo titular, sócio ou administrador da empresa, portando documentos que lhe outorguem poderes para o ato.
> (B) <mark style="background:#affad1">a falta de regularidade fiscal implicará a suspensão do direito à fruição de benefício fiscal, caso o contribuinte, após ser notificado para regularização, não o faça, no prazo de 30 dias.</mark>
> (C) a fruição dos benefícios fiscais nunca será condicionada à opção pelo regime de substituição tributária, com encerramento da cadeia tributária mediante utilização do Regime Optativo de Tributação da Substituição Tributária, com renúncia à repetição do indébito, no caso de a operação efetiva vir a ser realizada por valor inferior ao que serviu de base de cálculo do ICMS retido.
> (D) financiamento de imposto, crédito para investimento e anistia não serão considerados como benefícios fiscais, para fins do disposto no Regulamento.
> (E) o benefício concedido para determinada operação sempre alcança e se aplica à correspondente prestação de serviço, com ela relacionada.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** — (só gabarito aceito; sem fonte independente)
>
> > [!success] ✅ Resposta — B
> > Gabarito: <mark style="background:#fff88f">suspensão do benefício se, notificado, o contribuinte não regularizar a falta de regularidade fiscal no prazo de 30 dias</mark>. Não conferi o RICMS/MT.
>
> > [!info] 🔗 Na matéria
> > — lacuna: legislação de Mato Grosso (RICMS/MT, Decreto 2.212/2014, e leis estaduais) fora do cofre; CLAUDE.md: legislação específica de outro concurso não se mistura
> > **Fonte:** gabarito preliminar da FCC (sem fonte oficial consultada)

### Q47

> [!question]- Q47 · Legislação Tributária Estadual (MT) · FCC 2026 (SEFAZ-MT, FTE, Específicos) — RICMS/MT: cassação da inscrição no Cadastro de Contribuintes
> O RICMS/MT trata de estabelecimento e de inscrição no Cadastro de Contribuintes do ICMS. Segundo o RICMS/MT, a inscrição no Cadastro de Contribuintes do ICMS poderá ser cassada, mediante prévia notificação, se verificada
>
> (A) inexistência de estabelecimento para o qual foi efetuada a inscrição, a indicação incorreta de sua localização ou, ainda, a suspensão das atividades do estabelecimento, por período superior a 180 dias, dentro de um mesmo exercício.
> (B) geração de créditos de ICMS, com compra e recebimento de mercadorias, destinadas à posterior revenda, no Estado ou em outro Estado.
> (C) <mark style="background:#affad1">identificação incorreta, falta ou recusa de identificação dos controladores e/ou beneficiários de empresas de investimento sediadas no exterior, que figurem no quadro societário ou acionário de empresa envolvida em ilícitos fiscais.</mark>
> (D) discordância da autoridade fiscal em relação a negócios jurídicos praticados na gestão da empresa.
> (E) prática de atos ilícitos, que tenham repercussão no âmbito sanitário, ambiental e trabalhista.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** — (só gabarito aceito; sem fonte independente)
>
> > [!success] ✅ Resposta — C
> > Gabarito: <mark style="background:#fff88f">identificação incorreta, falta ou recusa de identificação dos controladores ou beneficiários de empresas de investimento no exterior, em empresa envolvida em ilícitos fiscais</mark>. Não conferi o RICMS/MT.
>
> > [!info] 🔗 Na matéria
> > — lacuna: legislação de Mato Grosso (RICMS/MT, Decreto 2.212/2014, e leis estaduais) fora do cofre; CLAUDE.md: legislação específica de outro concurso não se mistura
> > **Fonte:** gabarito preliminar da FCC (sem fonte oficial consultada)

### Q48

> [!question]- Q48 · Legislação Tributária Estadual (MT) · FCC 2026 (SEFAZ-MT, FTE, Específicos) — RICMS/MT: conceitos de transferência, benefício fiscal, produto primário, exportadora e conserto
> Conforme o RICMS/MT considera-se
>
> (A) <mark style="background:#affad1">transferência, para os efeitos da aplicação da legislação do ICMS, a operação de que decorra a saída de mercadoria ou bem de um estabelecimento, com destino a outro, pertencente ao mesmo titular.</mark>
> (B) como «benefícios fiscais» apenas as seguintes espécies: isenção, redução da base de cálculo, alíquota inferior a 12%, crédito presumido e transação.
> (C) primário, para os efeitos da aplicação da legislação do ICMS, o produto tal como se encontra na natureza, que não tenha sido submetido a nenhum processo de industrialização, nem mesmo beneficiamento, acondicionamento ou reacondicionamento.
> (D) empresa comercial exportadora, para fins de não incidência de ICMS, a empresa comercial que realiza operações mercantis, com mercadorias, inscrita no CNPJ da Receita Federal do Brasil.
> (E) conserto, para fins do referido Regulamento, qualquer operação que, executada sobre o produto usado ou partes remanescentes de produto deteriorado ou inutilizado, o renove ou restaure para utilização.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** — (só gabarito aceito; sem fonte independente)
>
> > [!success] ✅ Resposta — A
> > Gabarito: <mark style="background:#fff88f">transferência = saída de um estabelecimento para outro do mesmo titular</mark>. Não conferi o RICMS/MT.
>
> > [!info] 🔗 Na matéria
> > — lacuna: legislação de Mato Grosso (RICMS/MT, Decreto 2.212/2014, e leis estaduais) fora do cofre; CLAUDE.md: legislação específica de outro concurso não se mistura
> > **Fonte:** gabarito preliminar da FCC (sem fonte oficial consultada)

### Q49

> [!question]- Q49 · Legislação Tributária Estadual (MT) · FCC 2026 (SEFAZ-MT, FTE, Específicos) — RICMS/MT: exigência do ICMS sobre saída para exportação não realizada
> Será exigido o ICMS da saída de mercadoria, inicialmente não exigido, sob alegação de saída para exportação, segundo o RICMS/MT, na hipótese de
>
> (A) a empresa comercial exportadora ou o comerciante atacadista, que houver adquirido a mercadoria com o fim específico de exportação para o exterior, não efetivar a exportação no prazo de 30 dias contados da data da emissão da Nota Fiscal pela vendedora, com acréscimos de juros de mora e multa.
> (B) o montante efetivamente exportado, findo o prazo de um ano, contado da remessa inicial, ser maior ou menor do que o remetido para fins de exportação, considerados os estoques iniciais e finais do período, as diferenças de pesagem, a umidade, a perda ou o ganho natural de peso dos produtos e a quantidade retida pela Receita Federal.
> (C) remessa de mercadorias para formação de lote em armazém não alfandegado, localizado fora do Estado do Mato Grosso, em outra unidade federada, com objetivo de exportação, ainda que atendidas as demais condições previstas no referido Regulamento.
> (D) <mark style="background:#affad1">perda, furto, roubo, incêndio, calamidade, perecimento e sinistro da mercadoria, antes do embarque para o exterior.</mark>
> (E) produtos primários e semielaborados, que não atendam aos requisitos para serem classificados como produtos industrializados.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** — (só gabarito aceito; sem fonte independente)
>
> > [!success] ✅ Resposta — D
> > Gabarito: <mark style="background:#fff88f">perda, furto, roubo, incêndio, calamidade, perecimento ou sinistro antes do embarque</mark>. Não conferi o RICMS/MT.
>
> > [!info] 🔗 Na matéria
> > — lacuna: legislação de Mato Grosso (RICMS/MT, Decreto 2.212/2014, e leis estaduais) fora do cofre; CLAUDE.md: legislação específica de outro concurso não se mistura
> > **Fonte:** gabarito preliminar da FCC (sem fonte oficial consultada)

### Q50

> [!question]- Q50 · Legislação Tributária Estadual (MT) · FCC 2026 (SEFAZ-MT, FTE, Específicos) — RICMS/MT: medida cautelar administrativa e regime especial de fiscalização
> O RICMS/MT dispõe sobre o Regime Especial de Fiscalização de Pagamento do Imposto e sobre Medida Administrativa Cautelar.
> Neste contexto, quando o contribuinte, reiteradamente, deixar de cumprir suas obrigações fiscais, a Administração Tributária poderá impor-lhe um regime que assegure o cumprimento desses deveres.
> A medida cautelar administrativa aplicada, provisoriamente, a estabelecimento especificado no sistema eletrônico de registro e controle cadastrais da Secretaria de Estado de Fazenda, durante a sua vigência, implicará, inclusive,
>
> (A) o enquadramento do contribuinte como devedor contumaz, sendo aplicados todos os efeitos decorrentes do referido enquadramento aos estabelecimentos localizados no Estado.
> (B) <mark style="background:#affad1">a inclusão em medida cautelar administrativa de todos os estabelecimentos interligados, coligados ou controlados pelo sujeito passivo, sócios, gerentes ou diretores.</mark>
> (C) a obrigatoriedade de recolher e anexar GNRE *On-Line* a cada Nota Fiscal eletrônica que emitir, ou que constar como destinatário, para permitir o trânsito da mercadoria ou a prestação do serviço, e para comprovar o recolhimento do valor do ICMS devido, inclusive o devido a título de substituição tributária ou DIFAL, a cada operação interestadual ou interna.
> (D) a exigência de depósito administrativo, penhora de imóvel ou apresentação de fiança bancária, quantificada com base no valor médio dos débitos dos últimos 12 meses, para o período mínimo de 24 meses, para garantir o fiel cumprimento das obrigações tributárias.
> (E) a suspensão, por 24 meses, dos credenciamentos, reduções e benefícios fiscais, relativos aos tributos estaduais, de caráter geral ou especial, aplicáveis aos estabelecimentos do contribuinte, às empresas de seu sócio ou titular, suas interligadas, controladas, controladoras e quadro diretivo, exceto as imunidades constitucionais.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** — (só gabarito aceito; sem fonte independente)
>
> > [!success] ✅ Resposta — B
> > Gabarito: <mark style="background:#fff88f">inclusão dos estabelecimentos interligados, coligados ou controlados, e dos sócios, gerentes ou diretores</mark>. Não conferi o RICMS/MT.
>
> > [!info] 🔗 Na matéria
> > — lacuna: legislação de Mato Grosso (RICMS/MT, Decreto 2.212/2014, e leis estaduais) fora do cofre; CLAUDE.md: legislação específica de outro concurso não se mistura
> > **Fonte:** gabarito preliminar da FCC (sem fonte oficial consultada)

### Q51

> [!question]- Q51 · Legislação Tributária Estadual (MT) · FCC 2026 (SEFAZ-MT, FTE, Específicos) — RICMS/MT: conceitos no transporte (tomador do serviço)
> O RICMS/MT prevê que, para efeito de aplicação da legislação do ICMS, em relação à prestação de serviço de transporte, considera-se
>
> (A) emitente o prestador de serviço contábil que emite o documento fiscal relativo à prestação do serviço de transporte para o transportador.
> (B) obrigatório identificar cada volume transportado, com as seguintes informações: remetente, destinatário, conteúdo, número do conhecimento de transporte e nome da seguradora.
> (C) <mark style="background:#affad1">tomador do serviço a pessoa que, contratualmente, é a responsável pelo pagamento do serviço de transporte, podendo ser o remetente, o destinatário ou um terceiro interveniente.</mark>
> (D) subcontratação de serviço de transporte o contrato entre transportador pessoa jurídica e transportador autônomo, em que um prestador de serviço de transporte contrata outro prestador de serviço de transporte, para efetuar a prestação de serviço em área urbana do trajeto, sujeita ao imposto municipal.
> (E) permitido o uso de carta de correção para a anulação de valores relativos à prestação de serviço de transporte de cargas, em virtude de erro devidamente comprovado, e desde que não descaracterize a prestação, mas apenas altere o valor do imposto a pagar.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** — (só gabarito aceito; sem fonte independente)
>
> > [!success] ✅ Resposta — C
> > Gabarito: <mark style="background:#fff88f">tomador = quem é responsável pelo pagamento do transporte, podendo ser remetente, destinatário ou terceiro</mark>. Não conferi o RICMS/MT.
>
> > [!info] 🔗 Na matéria
> > — lacuna: legislação de Mato Grosso (RICMS/MT, Decreto 2.212/2014, e leis estaduais) fora do cofre; CLAUDE.md: legislação específica de outro concurso não se mistura
> > **Fonte:** gabarito preliminar da FCC (sem fonte oficial consultada)

### Q52

> [!question]- Q52 · Legislação Tributária Estadual (MT) · FCC 2026 (SEFAZ-MT, FTE, Específicos) — RICMS/MT: fórmula do DIFAL
> O RICMS/MT trata do valor da DIFAL a ser pago em relação à entrada, no estabelecimento de contribuinte, de bem ou de mercadoria, adquiridos em outra unidade federada, destinados a uso, consumo ou ativo imobilizado, bem como na utilização, por contribuinte, de serviço cuja prestação tenha sido iniciada fora do território mato-grossense e não esteja vinculada à operação ou prestação subsequente, alcançada pela incidência do imposto.
> Segundo o Regulamento, o valor do ICMS DIFAL a recolher corresponderá à seguinte fórmula:
>
> (A) [(V oper – ICMS origem) × (ALQ interna – ALQ interestadual)].
> (B) (V oper – ICMS origem) × (ALQ interna).
> (C) (V oper origem) × (ALQ interna – ALQ interestadual).
> (D) <mark style="background:#affad1">[(V oper – ICMS origem) / (1 – ALQ interna)] × ALQ interna – (V oper × ALQ interestadual).</mark>
> (E) (V oper × ALQ interna) – (ICMS origem).
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** — (só gabarito aceito; sem fonte independente)
>
> > [!success] ✅ Resposta — D
> > Gabarito: <mark style="background:#fff88f">base «por dentro»: (V oper − ICMS origem) ÷ (1 − alíquota interna), vezes alíquota interna, menos V oper × alíquota interestadual</mark> (fórmula da LC 190/2022). Não conferi o texto do RICMS/MT.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Legislação Tributária Estadual (BA)#Alíquotas interestaduais e DIFAL (EC 87/2015 e LC 190/2022)]] — vizinho · heading vazio
> > — lacuna: legislação de Mato Grosso (RICMS/MT, Decreto 2.212/2014, e leis estaduais) fora do cofre; CLAUDE.md: legislação específica de outro concurso não se mistura · o heading de DIFAL da nota da Bahia está vazio
> > **Fonte:** gabarito preliminar da FCC (sem fonte oficial consultada)

### Q53

> [!question]- Q53 · Legislação Tributária Estadual (MT) · FCC 2026 (SEFAZ-MT, FTE, Específicos) — RICMS/MT: apuração por mercadoria, a cada operação
> O RICMS/MT trata dos regimes de apuração e do pagamento do ICMS no Estado.
> Conforme o Regulamento, o imposto será apurado por mercadoria, dentro de determinado período; ou por mercadoria, à vista de cada operação, quando se tratar de contribuinte dispensado de efetuar e manter escrituração fiscal; ou de estabelecimentos pertencentes a pessoa jurídica, sempre que promoverem saídas interestaduais, entre outras, de
>
> (A) <mark style="background:#affad1">gergelim em grão; grão de bico; café cru, em coco ou em grão; gado em pé, carnes e miudezas comestíveis das espécies bovina, bufalina, suína, ovina e caprina, frescas, refrigeradas ou congeladas.</mark>
> (B) folhas, legumes e frutas; sementes, caules e raízes; mamíferos, aves, ovos e peixes; resinas plásticas, borrachas e seus artefatos; bebidas contendo etanol, destiladas ou fermentadas.
> (C) tecido ou malha de algodão; roupas de couro bovino ou bufalino; e répteis vivos ou abatidos, suas carnes e miudezas comestíveis, frescas, refrigeradas ou congeladas.
> (D) móveis de madeira; óleo vegetal de mamona e girassol; farinha de trigo e massas secas; peixes vivos ou abatidos, suas carnes e miudezas comestíveis, frescas, refrigeradas ou congeladas.
> (E) feijão em casca e beneficiado; mandioca natural, com casca ou descascada, cozida ou congelada; farinha de milho e derivados; metanol; cacau em bagas; trigo, farinha de trigo, farelo de trigo, pães e massas secas.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** — (só gabarito aceito; sem fonte independente)
>
> > [!success] ✅ Resposta — A
> > Gabarito: <mark style="background:#fff88f">gergelim, grão-de-bico, café cru e gado em pé com carnes</mark>. Rol de mercadorias do RICMS/MT, não conferido.
>
> > [!info] 🔗 Na matéria
> > — lacuna: legislação de Mato Grosso (RICMS/MT, Decreto 2.212/2014, e leis estaduais) fora do cofre; CLAUDE.md: legislação específica de outro concurso não se mistura
> > **Fonte:** gabarito preliminar da FCC (sem fonte oficial consultada)

### Q54

> [!question]- Q54 · Legislação Tributária Estadual (MT) · FCC 2026 (SEFAZ-MT, FTE, Específicos) — RICMS/MT: substituição tributária, disposições gerais
> O RICMS/MT dispõe sobre sujeição passiva por substituição tributária e tem uma seção que trata das disposições gerais.
> Nesse contexto, conforme o citado Regulamento, observadas as demais normas complementares relativas ao regime de substituição tributária, o imposto será arrecadado e pago,
>
> (A) antecipadamente, pelo industrial, comerciante atacadista, distribuidor ou engarrafador, conforme o caso, em relação a todas as subsequentes saídas promovidas por quaisquer estabelecimentos para o território do Estado, com quaisquer mercadorias.
> (B) se não indicado o valor no documento fiscal, no momento da entrada no estabelecimento, localizado neste Estado, de comerciante, industrial, cooperativa ou outra pessoa jurídica de direito público ou privado, contribuinte do ICMS, em relação às saídas de mercadorias promovidas por produtor mato-grossense.
> (C) no caso de animais vivos e produtos do reino animal da fauna nacional; no prazo de 60 dias contados da emissão do documento fiscal referente à saída de estabelecimento localizado neste Estado, de comerciante, industrial, cooperativa ou outra pessoa jurídica de direito público ou privado, contribuinte do ICMS.
> (D) na hipótese de operações que destinem produtos para integração ou consumo em processo de industrialização; o imposto da operação própria e das subsequentes será pago no prazo de 10 dias contados da saída da mercadoria promovida por remetente mato-grossense.
> (E) <mark style="background:#affad1">antecipadamente, pelo remetente, comerciante, industrial, produtor, cooperativa, ou outra pessoa jurídica de direito público ou privado, relativamente às subsequentes saídas de mercadorias promovidas por representantes, mandatários, comissários, gestores de negócios ou adquirentes neste Estado das respectivas mercadorias, quando estiverem dispensados da inscrição no Cadastro de Contribuintes do imposto.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** — (só gabarito aceito; sem fonte independente)
>
> > [!success] ✅ Resposta — E
> > Gabarito: <mark style="background:#fff88f">antecipação pelo remetente quanto às saídas promovidas por representantes, mandatários, comissários, gestores de negócios ou adquirentes dispensados de inscrição</mark>. Não conferi o RICMS/MT.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Legislação Tributária Estadual (BA)#Substituição tributária — regras gerais e modalidades]] — vizinho · heading vazio
> > — lacuna: legislação de Mato Grosso (RICMS/MT, Decreto 2.212/2014, e leis estaduais) fora do cofre; CLAUDE.md: legislação específica de outro concurso não se mistura · o heading de ST da nota da Bahia está vazio
> > **Fonte:** gabarito preliminar da FCC (sem fonte oficial consultada)

### Q55

> [!question]- Q55 · Legislação Tributária Estadual (MT) · FCC 2026 (SEFAZ-MT, FTE, Específicos) — RICMS/MT: devolução por não contribuinte (garantia ou troca)
> Conforme RICMS/MT, o estabelecimento de contribuinte de ICMS localizado no Estado que receber, em virtude de garantia ou troca, mercadoria devolvida por qualquer pessoa natural ou jurídica, não considerada contribuinte do ICMS,
>
> (A) não poderá aceitar a devolução, a título de troca, e, caso a aceite, terá que emitir Nota Fiscal de Entrada e recolher o imposto por guia especial.
> (B) não poderá se creditar do imposto referente à venda, mas poderá emitir Nota Fiscal de Entrada, sem destaque do imposto, para colocar a mercadoria no estoque para posterior revenda com desconto de coisa usada, trocada ou com defeito.
> (C) poderá, no caso de troca, creditar-se do imposto debitado por ocasião da saída da mercadoria, dentro do prazo de 60 dias, contados da data da venda; mas não poderá se creditar desse imposto, no caso de defeito, dentro do prazo de garantia.
> (D) <mark style="background:#affad1">poderá creditar-se do imposto debitado por ocasião da saída da mercadoria, desde que haja prova cabal da devolução, e o retorno se verifique dentro do prazo de 45 dias, contados da data da saída, no caso de troca.</mark>
> (E) poderá receber a mercadoria e vendê-la novamente, sem débito do imposto, no prazo de 180 dias, contados da data da devolução.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** — (só gabarito aceito; sem fonte independente)
>
> > [!success] ✅ Resposta — D
> > Gabarito: <mark style="background:#fff88f">crédito do imposto debitado, com prova cabal da devolução e retorno em até 45 dias da saída, na troca</mark>. Não conferi o RICMS/MT.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Legislação Tributária Estadual (BA)#Não cumulatividade — direito ao crédito]] — vizinho · heading vazio
> > — lacuna: legislação de Mato Grosso (RICMS/MT, Decreto 2.212/2014, e leis estaduais) fora do cofre; CLAUDE.md: legislação específica de outro concurso não se mistura · o heading de crédito da nota da Bahia está vazio
> > **Fonte:** gabarito preliminar da FCC (sem fonte oficial consultada)

### Q56

> [!question]- Q56 · Legislação Tributária Estadual (MT) · FCC 2026 (SEFAZ-MT, FTE, Específicos) — ITCD de Mato Grosso: excesso de meação em divórcio
> André e Berenice, domiciliados há décadas em Cuiabá/MT, casados pelo regime da comunhão parcial de bens em 2010, divorciaram-se em julho de 2025. O patrimônio total deles, por ocasião da formalização do divórcio, era de R$ 5.280.000,00 e estava composto dos seguintes itens:
> I. Bens comuns do casal: R$ 3.840.000,00.
> II. Herança recebida por André, em março de 2022: R$ 360.000,00.
> III. Bens de André, adquiridos antes de seu casamento com Berenice: R$ 480.000,00.
> IV. Bens de Berenice, adquiridos antes de seu casamento com André: R$ 600.000,00.
> Com base nessas informações, no disposto na Lei estadual mato-grossense nº 7.850, de 18 de dezembro de 2002, e considerando que o valor da UPF-MT era de R$ 251,48, na data do divórcio, caso André receba bens no valor de R$ 2.680.000,00 e Berenice receba bens no valor de R$ 2.600.000,00, haverá excesso de meação a favor de
>
> (A) Berenice, e também haverá imposto a ser pago, em razão da inocorrência de isenção.
> (B) André, no montante de R$ 40.000,00, e também haverá imposto a ser pago, em razão da inocorrência de isenção.
> (C) <mark style="background:#affad1">Berenice, mas não haverá imposto a ser pago, em razão da ocorrência de isenção.</mark>
> (D) André, e também haverá imposto a ser pago, em razão da inocorrência de isenção.
> (E) André, mas não haverá imposto a ser pago, em razão da ocorrência de não incidência.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** — (só gabarito aceito; sem fonte independente)
>
> > [!success] ✅ Resposta — C
> > Meação: cada um fica com metade dos bens comuns (R$ 1.920.000) mais os bens particulares (André: 360.000 + 480.000; Berenice: 600.000). André teria direito a R$ 2.760.000 e Berenice a R$ 2.520.000; recebendo 2.680.000 e 2.600.000, <mark style="background:#fff88f">o excesso de R$ 80.000 é de Berenice</mark> (conta conferida). A isenção (R$ 80.000 ≈ 318 UPF-MT) vem do gabarito: não conferi a Lei 7.850/2002.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Reforma Tributária#ITCMD: sujeição ativa, competência por bem (arts. 158 e 159)]] — vizinho · excesso de meação na LC 227 (art. 159, § 1º), não na lei de MT
> > — lacuna: legislação de Mato Grosso (RICMS/MT, Decreto 2.212/2014, e leis estaduais) fora do cofre; CLAUDE.md: legislação específica de outro concurso não se mistura
> > **Fonte:** resolução própria (conta do excesso de meação) · gabarito preliminar da FCC (sem fonte oficial consultada)

### Q57

> [!question]- Q57 · Direito Tributário (IPVA) · FCC 2026 (SEFAZ-MT, FTE, Específicos) — IPVA na CF após a EC 132
> De acordo com a redação dada pela Emenda Constitucional nº 132, de 20 de dezembro de 2023, relativamente ao Imposto sobre a Propriedade de Veículos Automotores – IPVA, a Constituição Federal prevê que
>
> (A) esse imposto não incidirá sobre a propriedade de veículos automotores aquáticos, que efetuem o transporte de pessoas enfermas ou que prestem serviços de combate ao fogo na região amazônica, assim definidos em lei complementar federal.
> (B) <mark style="background:#affad1">esse imposto poderá ter alíquotas diferenciadas em função do impacto ambiental, mas não incidirá sobre plataformas destinadas à exploração de petróleo em águas territoriais brasileiras, sempre que elas forem suscetíveis de se locomoverem na água, por meios próprios.</mark>
> (C) esse imposto não incidirá sobre a propriedade de aeronaves que efetuem o transporte de pessoas enfermas ou que prestem serviços de combate ao fogo nos rios da região amazônica, ou que supervisionem as áreas de reservas florestais e indígenas localizadas nas proximidades das fronteiras internacionais do Brasil.
> (D) as alíquotas máxima e mínima do imposto serão fixadas por meio de Resolução do Senado Federal.
> (E) são equiparadas a balsas as jangadas com capacidade para mais de quinze pessoas, que prestem exclusivamente serviços de travessia a pessoas em rios e lagos que façam a divisa entre dois ou mais Estados federados, ou o Distrito Federal.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > Art. 155, § 6º: <mark style="background:#fff88f">o IPVA pode ter alíquotas diferenciadas pelo impacto ambiental e não incide sobre plataformas suscetíveis de se locomover na água por meios próprios</mark>. **(D)** a CF dá ao Senado só as alíquotas **mínimas**; **(A)** e **(C)** inventam exceções para enfermos e combate ao fogo.
>
> > [!warning] ⚠️ Pegadinha da banca
> > A banca mistura as exceções reais (aeronaves agrícolas, embarcações de transporte aquaviário, plataformas, tratores) com «enfermos e combate ao fogo na Amazônia», que a CF não traz, e troca as alíquotas «mínimas» por «máxima e mínima».
>
> > [!info] 🔗 Na matéria
> > [[P2 - Reforma Tributária#Impostos dos Estados e DF: ITCMD, energia e telecomunicações, IPVA (art. 155)]] — marcado (callout `Prova anterior`) · IPVA, § 6º (l.598–601)
> > — lacuna: a exceção das plataformas não aparece na nota (grep sem resultado).
> > **Fonte:** cofre `MATERIAS/P2 - Reforma Tributária.md:601` · resolução própria (texto)

### Q58

> [!question]- Q58 · Legislação Tributária Estadual (MT) · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Processo administrativo tributário de MT: Lei 7.692/2019
> O processo administrativo tributário do Estado de Mato Grosso encontra-se disciplinado, parcialmente, no Regulamento do ICMS do Estado de Mato Grosso, aprovado pelo Decreto estadual nº 2.212, de 20 de março de 2014, e na Lei Ordinária estadual nº 8.797, de 08 de janeiro de 2008, cujos dispositivos, em sua maior parte, foram revogados. Por sua vez, a Lei Ordinária estadual nº 7.692, de 27 de setembro de 2019, regula os atos e procedimentos administrativos da Administração Pública centralizada e descentralizada do Estado de Mato Grosso.
> Diante das afirmações acima e considerando os motivos de sua edição, as normas da Lei Ordinária nº 7.692/2019
>
> (A) deverão ser aplicadas ao processo administrativo tributário mato-grossense, em matéria de prazos, em substituição à aplicação das normas que se encontram no RICMS/MT e na Lei estadual nº 8.797/2008.
> (B) poderão ser aplicadas ao processo administrativo tributário mato-grossense, em matéria de prazos, em substituição à aplicação das normas que se encontram no RICMS/MT.
> (C) poderão ser aplicadas integralmente ao processo administrativo tributário mato-grossense, em substituição à aplicação das normas que se encontram no RICMS/MT e na Lei estadual nº 8.797/2008.
> (D) deverão ser aplicadas integralmente ao processo administrativo tributário mato-grossense, em substituição à aplicação das normas que se encontram no RICMS/MT e na Lei estadual nº 8.797/2008.
> (E) <mark style="background:#affad1">serão aplicadas, subsidiariamente, aos atos e procedimentos administrativos com disciplina legal específica, observada a hierarquia das normas jurídicas.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** — (só gabarito aceito; sem fonte independente)
>
> > [!success] ✅ Resposta — E
> > Gabarito: <mark style="background:#fff88f">aplicação subsidiária à disciplina legal específica, observada a hierarquia das normas</mark>. Não conferi a Lei 7.692/2019.
>
> > [!info] 🔗 Na matéria
> > — lacuna: legislação de Mato Grosso (RICMS/MT, Decreto 2.212/2014, e leis estaduais) fora do cofre; CLAUDE.md: legislação específica de outro concurso não se mistura
> > **Fonte:** gabarito preliminar da FCC (sem fonte oficial consultada)

### Q59

> [!question]- Q59 · Legislação Tributária Estadual (MT) · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Processo administrativo tributário de MT: desistência tácita (Lei 8.797/2008)
> De acordo com a Lei estadual nº 8.797, de 08 de janeiro de 2008, o sujeito passivo pode desistir de litigar no processo administrativo tributário estadual mato-grossense, sendo que essa desistência pode se dar de maneira expressa ou tácita. A desistência se dará de maneira tácita
>
> (A) pela ocorrência de prescrição intercorrente e pelo pedido de parcelamento.
> (B) por todas as formas de extinção e de suspensão do crédito tributário, previstas no CTN, e pela não substituição, no prazo legal de 15 dias úteis, de advogado que tenha renunciado ao seu mandato.
> (C) <mark style="background:#affad1">pela propositura de ação judicial relativa à mesma matéria objeto do processo administrativo tributário, reconhecida pela autoridade julgadora e, também, pelo pagamento.</mark>
> (D) por todas as formas de suspensão da exigibilidade do crédito tributário, previstas no CTN, bem como pela compensação do crédito tributário em litígio.
> (E) pela apresentação de impugnação sem provas do alegado e pela omissão de indicação de garantias do débito fiscal.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** — (só gabarito aceito; sem fonte independente)
>
> > [!success] ✅ Resposta — C
> > Gabarito: <mark style="background:#fff88f">ação judicial sobre a mesma matéria, reconhecida pela autoridade julgadora, e pagamento</mark>. Não conferi a Lei 8.797/2008.
>
> > [!info] 🔗 Na matéria
> > — lacuna: legislação de Mato Grosso (RICMS/MT, Decreto 2.212/2014, e leis estaduais) fora do cofre; CLAUDE.md: legislação específica de outro concurso não se mistura
> > **Fonte:** gabarito preliminar da FCC (sem fonte oficial consultada)

### Q60

> [!question]- Q60 · Legislação Tributária Estadual (MT) · FCC 2026 (SEFAZ-MT, FTE, Específicos) — IPVA de Mato Grosso: contribuinte em 1º de janeiro (Lei 7.301/2000)
> Anésio, domiciliado em Sorriso/MT, adquiriu um veículo automotor de passeio, novo, em maio de 2025, da empresa XYZ, localizada em São Paulo/SP, em 60 prestações, mediante assinatura de notas promissórias para a empresa vendedora, que foi transferido imediatamente para seu nome, tão logo o contrato foi fechado.
> Seu irmão Adoniran, o segundogênito, domiciliado em Rondonópolis/MT, assinou, em junho de 2025, um contrato de alienação fiduciária de três anos, com a empresa ABCD, para a aquisição de uma motocicleta nova, sendo que a empresa (credora fiduciária) é domiciliada em Cuiabá/MT.
> Adamastor, o terceirogênito e caçula, domiciliado em Sinop/MT, assinou um contrato de arrendamento mercantil (*leasing*), em agosto de 2025, por quatro anos, com a empresa «Corremuito», domiciliada em Tangará da Serra/MT, tendo como objeto um quadriciclo, com o qual vai participar de competições.
> Com base nessas informações e na disciplina estabelecida pela Lei estadual nº 7.301, de 17 de julho de 2000, verifica-se que, em 1º de janeiro de 2026, os contribuintes do IPVA incidente sobre a propriedade desses três veículos foram, respectivamente,
>
> (A) Anésio, Adoniram e a empresa de arrendamento mercantil.
> (B) a empresa paulista, Adoniram e a empresa de arrendamento mercantil.
> (C) a empresa paulista, Adoniram e Adamastor.
> (D) <mark style="background:#affad1">Anésio, a empresa credora fiduciária e a empresa de arrendamento mercantil.</mark>
> (E) a empresa paulista, a empresa credora fiduciária e Adamastor.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** — (só gabarito aceito; sem fonte independente)
>
> > [!success] ✅ Resposta — D
> > Gabarito: <mark style="background:#fff88f">Anésio (propriedade transferida), a credora fiduciária e a arrendadora</mark>. Não conferi a Lei 7.301/2000; a nota da Bahia trata do IPVA baiano (Lei 6.348/1991), outra unidade federada.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Legislação Tributária Estadual (BA)#Vinculação ao Veículo e Responsabilidade (art. 13)]] — vizinho · IPVA da Bahia, não de MT
> > — lacuna: legislação de Mato Grosso (RICMS/MT, Decreto 2.212/2014, e leis estaduais) fora do cofre; CLAUDE.md: legislação específica de outro concurso não se mistura
> > **Fonte:** gabarito preliminar da FCC (sem fonte oficial consultada)

### Q61

> [!question]- Q61 · Contabilidade Geral e de Custos · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Erro no estoque inicial e efeito no resultado
> A Gama Indústria e Comércio Ltda., que apura seus resultados periodicamente por meio do regime de competência, realizou uma conferência física de seus estoques no início do exercício de 2026. Após essa verificação, identificou-se que o estoque inicial de 2025 havia sido registrado por valor inferior ao real, em razão de falhas no processo de inventário do exercício de 2024.
> Admite-se que, ao longo do exercício de 2025, as compras foram corretamente apuradas e contabilizadas e que todo o estoque inicial desse exercício foi vendido, não havendo outros erros nas demonstrações contábeis.
> Nesse caso, no exercício social de 2025, em decorrência da subavaliação do estoque inicial, ocorreu
>
> (A) superavaliação do estoque final.
> (B) neutralidade sobre o resultado de 2025, uma vez que o erro ocorreu antes do início deste exercício.
> (C) subavaliação do lucro bruto.
> (D) superavaliação do valor das compras em 2025.
> (E) <mark style="background:#affad1">subavaliação do custo dos produtos vendidos.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > CMV = estoque inicial + compras − estoque final. <mark style="background:#fff88f">Estoque inicial menor ⇒ CMV menor (subavaliado)</mark> e, por consequência, lucro bruto **maior**. O erro afeta 2025 porque o estoque inicial entra no CMV; as compras estão corretas e o estoque final não é afetado, pois todo o estoque inicial foi vendido.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Contabilidade Avançada e de Custos#- Estoques (CPC 16)]] — vizinho · a nota traz custo e VRL, não o efeito do erro de inventário
> > [[P1 - Contabilidade Geral#Estoques e custo das mercadorias vendidas]] — vizinho · dica do razonete (l.267)
> > — lacuna: efeito do erro de inventário no CMV e no lucro bruto não está no cofre.
> > **Fonte:** resolução própria (texto)

### Q62

> [!question]- Q62 · Contabilidade Geral e de Custos · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Reserva de Reavaliação anterior a 2008
> A Pedra Negra Maquinário Pesado S.A. (companhia fechada) atua na fabricação de equipamentos para construção civil e elabora suas demonstrações contábeis de acordo com a legislação e as normas contábeis brasileiras.
> Em 31/12/2024, durante o processo de auditoria, foi identificado que a companhia ainda apresentava, no Patrimônio Líquido, saldo na conta «Reserva de Reavaliação», originado de reavaliações registradas antes de 2008. Nesse contexto, este saldo
>
> (A) pode permanecer indefinidamente no Patrimônio Líquido, desde que a companhia divulgue em notas explicativas o laudo de reavaliação que lhe deu origem.
> (B) <mark style="background:#affad1">pode ser mantido até sua efetiva realização ou deveria ter sido estornado até o final do exercício social em que a Lei nº 11.638/2007 entrou em vigor.</mark>
> (C) deve ser levado diretamente ao resultado do exercício de 2024, para atender ao regime de competência estabelecido pela Lei nº 11.941/2009.
> (D) deveria ter sido eliminado (baixado) do Patrimônio Líquido, pois a Lei nº 11.941/2009 extinguiu essa conta.
> (E) deveria ter sido reclassificado para Ajustes de Avaliação Patrimonial, por se tratar de conta que registra contrapartidas de aumentos/diminuições de valor atribuídos a elementos do ativo e passivo.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** — (só gabarito aceito; sem fonte independente)
>
> > [!success] ✅ Resposta — B
> > Gabarito: <mark style="background:#fff88f">a reserva de reavaliação anterior podia ser mantida até a realização, ou estornada até o fim do exercício em que a Lei 11.638/2007 entrou em vigor</mark> (regra transitória). A nota diz que a reavaliação está vedada desde a Lei 11.638/2007, mas não traz a regra transitória; não conferi o texto da lei.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Contabilidade Avançada e de Custos#Reavaliação]] — marcado (callout `Prova anterior`) · «vedada desde a Lei 11.638/2007» (l.1281)
> > [[P2 - Contabilidade Avançada e de Custos#- Reserva de Reavaliação (Extinta)]] — vizinho · 1 linha
> > — lacuna: regra transitória da Lei 11.638/2007 (manter até a realização ou estornar) não consta.
> > **Fonte:** cofre `MATERIAS/P2 - Contabilidade Avançada e de Custos.md:1281` · gabarito preliminar da FCC (sem fonte oficial consultada)

### Q63

> [!question]- Q63 · Contabilidade Geral e de Custos · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Estrutura de capital: capital próprio sobre capital total
> A empresa Visionária Consultoria Empresarial Ltda., que atua na área de planejamento estratégico e assessoria financeira, apresentou em seu balanço patrimonial, em 31/12/2024, as seguintes contas e saldos que compõem integralmente as contas de ativos e passivos da empresa:
>
> | Conta | Saldo (R$) |
> | --- | --- |
> | Caixa e Equivalentes de Caixa | 25.000,00 |
> | Obrigações Fiscais e Trabalhistas | 25.000,00 |
> | Realizável a Longo Prazo | 40.000,00 |
> | Imobilizado | 110.000,00 |
> | Empréstimos Bancários de Curto Prazo | 30.000,00 |
> | Clientes (Contas a Receber) | 45.000,00 |
> | Empréstimos e Financiamentos de Longo Prazo | 120.000,00 |
> | Fornecedores | 35.000,00 |
> | Provisões de Longo Prazo | 30.000,00 |
> | Estoques | 30.000,00 |
>
> A proporção de capital próprio que financia as operações da Visionária Consultoria Empresarial Ltda., em relação ao capital total, é de (a tabela foi reconstituída a partir do OCR, que separou as contas dos saldos; conferir a imagem da p. 16)
>
> (A) 18%
> (B) 16%
> (C) <mark style="background:#affad1">4%</mark>
> (D) 14%
> (E) 25%
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > Ativo = 25 + 40 + 110 + 45 + 30 = R$ 250 mil; passivo = 25 + 30 + 120 + 35 + 30 = R$ 240 mil. PL = 250 − 240 = 10 mil; <mark style="background:#fff88f">capital próprio ÷ capital total = 10 ÷ 250 = 4%</mark>.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Contabilidade Geral#Índices de Endividamento (Estrutura de Capital)]] — marcado (callout `Prova anterior`) · participação de capital de terceiros (l.361)
> > — lacuna: a razão PL/ativo total (capital próprio sobre capital total) não consta; a nota traz (PC + PNC) / PL.
> > **Fonte:** cofre `MATERIAS/P1 - Contabilidade Geral.md:361` · resolução própria (conta)

### Q64

> [!question]- Q64 · Contabilidade Geral e de Custos · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Intangível: amortização e baixa
> A SoftPrime Sistemas Empresariais Ltda., empresa que desenvolve *softwares* de gestão, realizou em 2024 diversos dispêndios relacionados à criação e exploração de ativos intangíveis. Nesse contexto,
>
> (A) <mark style="background:#affad1">um ativo intangível com vida útil definida deve ser amortizado ao longo de sua vida útil estimada, iniciando-se a amortização quando o ativo estiver disponível para uso.</mark>
> (B) os ganhos ou perdas decorrentes da baixa ou alienação de ativos intangíveis devem ser reconhecidos diretamente no patrimônio líquido, sem transitar pelo resultado.
> (C) na alienação de um ativo intangível, o valor recebido deve ser reconhecido como receita operacional, independentemente do valor contábil do ativo baixado.
> (D) todos os gastos incorridos na geração interna de um ativo intangível devem ser reconhecidos como despesas no resultado.
> (E) a amortização de um ativo intangível deve ser interrompida quando a entidade apresentar prejuízo no exercício, uma vez que não há geração de benefícios econômicos suficientes para justificar o reconhecimento da despesa.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > CPC 04 (R1), item 97: <mark style="background:#fff88f">vida útil definida é amortizada de forma sistemática, a partir do momento em que o ativo está disponível para uso</mark>. Ganho ou perda na baixa vai ao **resultado** (B), pela diferença contra o valor contábil (C); gastos de **desenvolvimento** podem ser ativados (D); prejuízo não interrompe a amortização (E).
>
> > [!info] 🔗 Na matéria
> > [[P2 - Contabilidade Avançada e de Custos#- Intangível (CPC 04);]] — marcado (callout `Prova anterior`) · amortização (l.1293)
> > **Fonte:** cofre `MATERIAS/P2 - Contabilidade Avançada e de Custos.md:1293` · resolução própria (texto) para as erradas

### Q65

> [!question]- Q65 · Contabilidade Geral e de Custos · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Custo de aquisição do imobilizado
> Em junho de 2025, a empresa Aurora Eventos Corporativos S.A., especializada na organização de grandes convenções empresariais, adquiriu um painel de LED de alta definição para ser utilizado em seus eventos. O preço de tabela do equipamento era de R$ 120.000,00 e, no momento da negociação, foram pactuadas as seguintes condições:
> – Pagamento à vista via transferência eletrônica, o que concedeu um desconto comercial de 10% sobre o preço de tabela;
> – Gastos com frete e seguro no valor de R$ 4.500,00, necessários para trazer o equipamento até a sede da empresa;
> – Gastos com instalação técnica especializada, no valor de R$ 3.500,00, indispensáveis para que o painel estivesse em condições de uso.
> Os lançamentos contábeis em conformidade com as normas vigentes estão expressos em:
>
> (A) D – Ativo Imobilizado – R$ 120.000,00
D – Despesas – R$ 8.000,00
C – Receita Operacional – R$ 12.000,00
C – Caixa e equivalentes de caixa – R$ 116.000,00
> (B) D – Caixa e equivalentes de caixa – R$ 116.000,00
C – Ativo Imobilizado – R$ 116.000,00
> (C) D – Ativo Imobilizado – R$ 112.500,00
D – Despesas Operacionais – R$ 3.500,00
C – Caixa e equivalentes de caixa – R$ 116.000,00
> (D) <mark style="background:#affad1">D – Ativo Imobilizado – R$ 116.000,00
C – Caixa e equivalentes de caixa – R$ 116.000,00</mark>
> (E) D – Ativo Imobilizado – R$ 108.000,00
D – Despesas – R$ 8.000,00
C – Caixa e equivalentes de caixa – R$ 116.000,00
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > Custo = preço líquido do desconto comercial (120.000 − 10% = 108.000) + frete e seguro (4.500) + instalação (3.500) = <mark style="background:#fff88f">R$ 116.000, debitado no imobilizado contra o caixa</mark> (conta conferida). Frete e instalação necessários ao uso integram o custo, não são despesa; o desconto comercial reduz o custo, não é receita.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Contabilidade Avançada e de Custos#- Imobilizado (CPC 27);]] — vizinho · a nota só define o imobilizado
> > — lacuna: composição do custo do imobilizado (CPC 27) não consta.
> > **Fonte:** resolução própria (conta)

### Q66

> [!question]- Q66 · Contabilidade Geral e de Custos · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Imobilizado: revisão da vida útil e baixa por venda
> A Platinum Equipamentos Industriais S.A., sociedade anônima de capital fechado, atua na fabricação de estruturas metálicas para obras de infraestrutura pesada. Em 02/01/2021, a companhia adquiriu uma prensa hidráulica para uso em sua linha produtiva, com as seguintes características:
> – Preço de aquisição: R$ 1.000.000
> – Impostos não recuperáveis: R$ 50.000
> – Custos de transporte e instalação: R$ 30.000
> – Testes necessários para colocar o ativo em condições de operação: R$ 20.000
> – Treinamento dos operadores: R$ 15.000
> A vida útil econômica estimada foi de 10 anos, com valor residual nulo, e a depreciação passou a ser reconhecida a partir do momento em que o ativo ficou disponível para uso. Por simplificação, admita que o ativo ficou disponível para uso na data de sua aquisição e que o método de depreciação utilizado pela empresa é o de cotas constantes. Em 31/12/2023, após uma revisão técnica conduzida pelo departamento de engenharia e operações, a estimativa de vida útil remanescente do equipamento foi alterada para 4 anos, em razão de seu maior desgaste. Em 30/06/2025, a prensa hidráulica foi vendida por R$ 420.000. Nessa situação,
>
> (A) <mark style="background:#affad1">a perda de R$ 61.250,00 decorrente da venda do ativo deve ser reconhecida no resultado do exercício.</mark>
> (B) o ganho de R$ 130.000,00 decorrente da venda do ativo deve ser reconhecido como ajuste de avaliação patrimonial, pois esse valor não passa pelo resultado operacional da empresa.
> (C) a perda de R$ 52.500,00 decorrente da venda do ativo deve ser reconhecida como redução direta do patrimônio líquido.
> (D) o ganho de R$ 420.000,00 decorrente da venda do ativo deve ser reconhecido como receita de venda.
> (E) a diferença negativa de R$ 45.937,50 entre o valor contábil líquido e o valor de venda do ativo deve ser reconhecida como despesa operacional e classificada fora do resultado operacional principal.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > Custo = 1.000.000 + 50.000 + 30.000 + 20.000 = R$ 1.100.000 (o treinamento não entra). Depreciação 2021–2023: 3 × 110.000 = 330.000; valor contábil em 31/12/2023 = 770.000. A nova vida útil (4 anos, **prospectiva**) dá 192.500 por ano; até 30/06/2025, 1,5 ano = 288.750; valor contábil = **481.250**. Venda por 420.000 ⇒ <mark style="background:#fff88f">perda de R$ 61.250, no resultado</mark> (conta conferida em Python).
>
> > [!info] 🔗 Na matéria
> > [[P2 - Contabilidade Avançada e de Custos#- Políticas, erros e estimativas contábeis (CPC 23);]] — marcado (callout `Prova anterior`) · mudança de estimativa → prospectiva (l.753)
> > [[P2 - Contabilidade Avançada e de Custos#- Depreciação, Amortização e Exaustão;]] — vizinho
> > — lacuna: composição do custo (treinamento excluído) e baixa por venda não constam.
> > **Fonte:** cofre `MATERIAS/P2 - Contabilidade Avançada e de Custos.md:753` · resolução própria (conta)

### Q67

> [!question]- Q67 · Contabilidade Geral e de Custos · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Estrutura Conceitual: características qualitativas da informação útil
> A InovaTech S.A., companhia aberta do setor de tecnologia, está revisando suas políticas de divulgação de informações contábeis com o objetivo de aprimorar a utilidade de seus relatórios financeiros para os usuários de suas informações contábeis. Durante esse processo, a administração identificou que determinadas informações eram divulgadas de forma extensa e detalhada, porém não auxiliavam de forma efetiva a tomada de decisão dos usuários externos, enquanto outras, mais sintéticas, mostravam-se decisivas para avaliação de desempenho e posição financeira da companhia.
> Nesse contexto, o contador da empresa deve informar à administração que, segundo a NBC TG Estrutura Conceitual, para que uma informação financeira seja considerada útil, independentemente do nível de detalhamento ou da forma de apresentação, ela deve ser
>
> (A) compreensível e representar fidedignamente aquilo que pretende representar, e sua utilidade pode ser aumentada se for comparável, verificável, tempestiva e relevante.
> (B) verificável e compreensível, e sua utilidade pode ser aumentada se for comparável, fidedigna, tempestiva e relevante.
> (C) fidedigna e tempestiva, e sua utilidade pode ser aumentada se for compreensível, verificável, comparável e relevante.
> (D) <mark style="background:#affad1">relevante e representar fidedignamente aquilo que pretende representar, e sua utilidade pode ser aumentada se for comparável, verificável, tempestiva e compreensível.</mark>
> (E) compreensível e relevante, e sua utilidade pode ser aumentada se for fidedigna, comparável, verificável e tempestiva.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > <mark style="background:#fff88f">Fundamentais: relevância e representação fidedigna. De melhoria: comparabilidade, verificabilidade, tempestividade e compreensibilidade</mark>. As demais trocam uma característica fundamental por uma de melhoria (compreensível, tempestiva, verificável) ou o inverso.
>
> > [!warning] ⚠️ Pegadinha da banca
> > A FCC embaralha as seis características entre «fundamentais» e «de melhoria» e acerta a ordem só em (D). Você já errou essa distinção (CPC 00, QC19–QC22).
>
> > [!info] 🔗 Na matéria
> > [[P2 - Contabilidade Avançada e de Custos#Estrutura conceitual, princípios e regimes (CPC 00);]] — marcado (callout `Prova anterior`) · características qualitativas fundamentais (l.123)
> > **Fonte:** cofre `MATERIAS/P2 - Contabilidade Avançada e de Custos.md:123`–`:135`

### Q68

> [!question]- Q68 · Contabilidade Geral e de Custos · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Custos: fator limitante e margem de contribuição por hora-máquina
> A empresa GoldenLab BioTech S.A., fabricante de equipamentos laboratoriais, produz dois produtos: GB-Delta e GB-Sigma. Diante de restrições relacionadas à capacidade produtiva da empresa, a administração está analisando a viabilidade de curto prazo da GoldenLab. Os dados do último mês são os seguintes:
>
> | Item | GB-Delta | GB-Sigma |
> | --- | --- | --- |
> | Preço de venda unitário | R$ 500 | R$ 400 |
> | Custo variável unitário | R$ 300 | R$ 220 |
> | Horas-máquina por unidade (h) | 4 | 2 |
> | Demanda máxima mensal (unidades) | 1.200 | 1.800 |
>
> A capacidade máxima mensal da fábrica é de 4.800 horas-máquina e os custos fixos totais mensais totalizam R$ 360.000,00.
> Considerando o fator limitante de horas-máquina, a decisão que maximiza o resultado operacional mensal é
>
> (A) produzir ambos os produtos até o limite da demanda, pois ambos apresentam margem de contribuição positiva.
> (B) <mark style="background:#affad1">priorizar a fabricação de GB-Sigma, pois é o produto que apresenta maior margem de contribuição por hora-máquina, utilizando a capacidade restante para o GB-Delta.</mark>
> (C) priorizar a fabricação do GB-Delta, pois é o produto que absorve a maior parcela dos custos fixos totais.
> (D) priorizar exclusivamente a fabricação de GB-Delta, pois é o produto que apresenta maior margem de contribuição unitária.
> (E) priorizar exclusivamente a fabricação de GB-Sigma, pois é o produto que apresenta maior margem de contribuição total.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > MC unitária: Delta 200, Sigma 180. Por hora-máquina: Delta 200 ÷ 4 = **50**; Sigma 180 ÷ 2 = **90**. <mark style="background:#fff88f">Com capacidade limitante, prioriza-se o maior MC por hora: Sigma primeiro</mark> (1.800 × 2 = 3.600 h) e as 1.200 h restantes vão ao Delta (300 unidades). Produzir os dois até a demanda (A) pede 1.200 × 4 + 1.800 × 2 = 8.400 h, acima das 4.800 h.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Contabilidade Avançada e de Custos#Margem de Contribuição]] — marcado (callout `Prova anterior`) · MCu (l.3875)
> > — lacuna: fator limitante (MC por hora-máquina) não consta.
> > **Fonte:** cofre `MATERIAS/P2 - Contabilidade Avançada e de Custos.md:3875` · resolução própria (conta)

### Q69

> [!question]- Q69 · Contabilidade Geral e de Custos · FCC 2026 (SEFAZ-MT, FTE, Específicos) — CPC 25: provisão × passivo contingente
> A FarmaLog Serviços Integrados S.A., atuante no setor de logística e armazenagem para produtos regulados pela Anvisa, encerrou o exercício social de 2025 com diversas ações judiciais em andamento. Entre elas, destaca-se um processo ambiental, no qual a FarmaLog é ré por supostos danos ao meio ambiente causados durante a ampliação de um de seus centros de distribuição.
> A banca de advogados que auxilia o diretor jurídico da FarmaLog emitiu parecer contendo as seguintes informações:
> – a probabilidade de perda desse processo é classificada como provável;
> – não existe, até o momento, uma base confiável para mensuração do valor da obrigação, pois o laudo pericial judicial ainda não foi produzido;
> – avalia-se que a decisão judicial final ocorrerá apenas após o exercício de 2027.
> Nesse contexto e de acordo com a legislação e as normas contábeis vigentes, a contabilidade da empresa
>
> (A) não deve reconhecer a provisão, nem divulgar o processo em nota explicativa, em razão da incerteza quanto ao valor.
> (B) deve reconhecer uma provisão assim que houver definição do valor pelo perito judicial, independentemente da probabilidade de perda.
> (C) <mark style="background:#affad1">não deve reconhecer uma provisão no balanço patrimonial, mas deve divulgar o processo em nota explicativa como passivo contingente.</mark>
> (D) deve reconhecer uma provisão no passivo não circulante, pelo valor estimado pela administração, com contrapartida em despesa.
> (E) deve reconhecer uma provisão no passivo circulante, pelo valor mínimo estimado pela administração, ainda que a mensuração não seja confiável.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > Para provisionar são necessárias obrigação presente, saída de recursos **provável** e **estimativa confiável**. Sem estimativa confiável, o que há é <mark style="background:#fff88f">passivo contingente: não se reconhece, mas se divulga em nota explicativa</mark>. **(A)** erra ao dispensar a divulgação; **(B)** ignora a probabilidade; **(D)** e **(E)** provisionam sem estimativa confiável.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Contabilidade Avançada e de Custos#Provisão × passivo contingente × ativo contingente]] — marcado (callout `Prova anterior`) · tabela de probabilidade (l.2020–2030)
> > — lacuna: a condição «sem estimativa confiável ⇒ passivo contingente» só aparece em prova anterior (l.2010).
> > **Fonte:** cofre `MATERIAS/P2 - Contabilidade Avançada e de Custos.md:2020` e `:2010`

### Q70

> [!question]- Q70 · Contabilidade Geral e de Custos · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Custos: ponto de equilíbrio contábil
> A Solaris Ltda. é uma empresa que fabrica mesas de reunião para grandes escritórios. Sua administração está revisando seu planejamento financeiro para o próximo exercício. O gerente financeiro e o *controller* da empresa levantaram as seguintes informações mensais:
> – Preço de venda unitário: R$ 1.200,00
> – Custo variável unitário: R$ 720,00
> – Custos e despesas fixas mensais: R$ 180.000,00
> Para que a Solaris consiga, pelo menos, evitar o prejuízo contábil, ela deve vender, por mês,
>
> (A) 250 unidades.
> (B) <mark style="background:#affad1">375 unidades.</mark>
> (C) 400 unidades.
> (D) 150 unidades.
> (E) 300 unidades.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > MCu = 1.200 − 720 = 480. Ponto de equilíbrio contábil = custos e despesas fixos ÷ MCu = 180.000 ÷ 480 = <mark style="background:#fff88f">375 unidades</mark> (conta conferida).
>
> > [!info] 🔗 Na matéria
> > [[P2 - Contabilidade Avançada e de Custos#Ponto de Equilíbrio]] — vizinho · a nota só traz o arredondamento (l.3870), não a fórmula
> > [[P2 - Contabilidade Avançada e de Custos#Margem de Contribuição]] — marcado (callout `Prova anterior`) · MCu (l.3875)
> > — lacuna: fórmula do ponto de equilíbrio contábil (custos fixos ÷ MCu) não consta.
> > **Fonte:** cofre `MATERIAS/P2 - Contabilidade Avançada e de Custos.md:3875` · resolução própria (conta)

### Q71

> [!question]- Q71 · Matemática Financeira · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Equivalência de capitais a juros compostos
> Antônio deverá pagar para José o valor de R$ 16.500,00 daqui a 1 ano, R$ 18.150,00 daqui a 2 anos e R$ 15.972,00 daqui a 3 anos. Antônio propõe a José pagar toda a dívida por meio de um pagamento único daqui a 3 anos a uma taxa de juros compostos de 10% ao ano. Se José aceitar, este pagamento único será de um valor P, em reais, tal que
>
> (A) P ≥ 56.000
> (B) <mark style="background:#affad1">55.500 ≤ P < 56.000</mark>
> (C) 54.500 ≤ P < 55.000
> (D) P < 54.500
> (E) 55.000 ≤ P < 55.500
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > Capitalizando cada parcela até o ano 3: 16.500 × 1,1² + 18.150 × 1,1 + 15.972 = 19.965 + 19.965 + 15.972 = <mark style="background:#fff88f">R$ 55.902</mark> (conta conferida).
>
> > [!info] 🔗 Na matéria
> > [[P2 - Matemática Financeira#- Juros Simples e Compostos;]] — marcado (callout `Prova anterior`) · montante composto
> > — lacuna: equivalência de capitais não tem heading próprio no cofre.
> > **Fonte:** resolução própria (conta)

### Q72

> [!question]- Q72 · Matemática Financeira · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Taxa instantânea equivalente à taxa efetiva
> Considere que ln(A) é o logaritmo neperiano de A, sendo ln(e) = 1. Uma operação financeira foi realizada com uma taxa efetiva de 10% ao ano. A taxa instantânea equivalente é igual a
>
> (A) <mark style="background:#affad1">ln(1,10)</mark>
> (B) e^1,10 − 1
> (C) [1 + ln(0,10)]
> (D) e^0,10
> (E) 1 + e^−0,10
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > Capitalização contínua: M = C·e^(δ·n). Igualando a (1 + i) = 1,10: e^δ = 1,10 ⇒ <mark style="background:#fff88f">δ = ln(1,10)</mark>.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Matemática Financeira#- Capitalização Contínua.]] — marcado (callout `Prova anterior`) · M = C·e^(i·n) (l.467)
> > — lacuna: a relação entre taxa efetiva e instantânea (δ = ln(1 + i)) não consta; a nota só traz a fórmula do montante.
> > **Fonte:** cofre `MATERIAS/P2 - Matemática Financeira.md:467` · resolução própria (conta)

### Q73

> [!question]- Q73 · Matemática Financeira · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Juros simples e montante de segundo capital
> Um capital é aplicado, durante 10 meses, a uma taxa de juros simples de 15% ao ano apresentando um valor de juros igual a R$ 2.812,50 no final do período de aplicação. Um outro capital de valor igual à metade do capital anterior é aplicado, durante 8 meses, a uma taxa de juros de 14,4% ao ano, apresentando no final do período de aplicação um montante igual a
>
> (A) R$ 13.250,00
> (B) R$ 12.560,00
> (C) R$ 12.250,00
> (D) <mark style="background:#affad1">R$ 12.330,00</mark>
> (E) R$ 13.520,00
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > Primeiro capital: 2.812,50 ÷ (0,15 × 10/12) = 22.500. Segundo: 11.250 a 14,4% a.a. por 8 meses (9,6%): <mark style="background:#fff88f">M = 11.250 × 1,096 = R$ 12.330</mark>.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Matemática Financeira#- Juros Simples e Compostos;]] — marcado (callout `Prova anterior`) · M = C·(1 + i·n)
> > **Fonte:** cofre `MATERIAS/P2 - Matemática Financeira.md:58` · resolução própria (conta)

### Q74

> [!question]- Q74 · Matemática Financeira · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Juros compostos: taxa por trimestre e por semestre
> Sejam 2 capitais aplicados em uma mesma instituição financeira, sendo que o primeiro foi aplicado, durante 1 semestre, a uma taxa de juros compostos de 3% ao trimestre, resultando em um montante igual a R$ 21.218,00 no final do período de aplicação. O segundo capital com um valor que supera o primeiro capital em R$ 5.000,00 foi aplicado, durante 1 ano, a uma taxa de juros compostos de 6% ao semestre, resultando em um total de juros no final do período de aplicação de
>
> (A) <mark style="background:#affad1">R$ 3.090,00</mark>
> (B) R$ 2.472,00
> (C) R$ 3.045,00
> (D) R$ 2.940,00
> (E) R$ 2.454,00
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > Primeiro capital: 21.218 ÷ 1,03² = 20.000. Segundo: 25.000 a 6% a.s. por 2 semestres: <mark style="background:#fff88f">juros = 25.000 × (1,06² − 1) = R$ 3.090</mark>.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Matemática Financeira#- Juros Simples e Compostos;]] — marcado (callout `Prova anterior`) · montante composto
> > [[P2 - Matemática Financeira#- Taxas Efetivas, Nominais e Equivalentes;]] — vizinho
> > **Fonte:** cofre `MATERIAS/P2 - Matemática Financeira.md:58` · resolução própria (conta)

### Q75

> [!question]- Q75 · Matemática Financeira · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Taxa real e inflação
> Uma aplicação no início de um período no valor de R$ 20.000,00 permitiu ao investidor resgatar no final do período o montante igual a R$ 23.850,00. Sabendo que a taxa real de juros correspondente desta aplicação foi de 12,5%, tem-se que a taxa de inflação neste período foi de
>
> (A) 7,00%
> (B) 5,50%
> (C) <mark style="background:#affad1">6,00%</mark>
> (D) 6,25%
> (E) 6,75%
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > Taxa aparente = 23.850 ÷ 20.000 − 1 = 19,25%. (1 + aparente) = (1 + real)(1 + inflação): 1,1925 ÷ 1,125 = 1,06 ⇒ <mark style="background:#fff88f">inflação = 6%</mark>.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Matemática Financeira#- Inflação;]] — marcado (callout `Prova anterior`) · taxa real × aparente
> > **Fonte:** cofre `MATERIAS/P2 - Matemática Financeira.md:477` · resolução própria (conta)

### Q76

> [!question]- Q76 · Matemática Financeira · FCC 2026 (SEFAZ-MT, FTE, Específicos) — SAC: valor da décima prestação
> Uma dívida correspondente à aquisição de um imóvel deverá ser liquidada por meio de 60 prestações mensais e consecutivas, vencendo a primeira prestação 1 mês após a data da aquisição do imóvel. Um plano de pagamentos foi elaborado, com base no Sistema de Amortização Constante (SAC) a uma taxa de juros de 3% ao mês. Se a primeira prestação do plano é igual a R$ 5.600,00, então o valor da décima prestação é igual a
>
> (A) R$ 4.880,00
> (B) <mark style="background:#affad1">R$ 5.060,00</mark>
> (C) R$ 5.120,00
> (D) R$ 5.000,00
> (E) R$ 4.940,00
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > 1ª prestação = A + 0,03 × 60A = 2,8A = 5.600 ⇒ A = 2.000 (dívida de 120.000). 10ª prestação = 2.000 + 0,03 × (120.000 − 9 × 2.000) = <mark style="background:#fff88f">R$ 5.060</mark>.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Matemática Financeira#- Sistemas de Amortização;]] — marcado (callout `Prova anterior`) · juro sobre o saldo devedor do período anterior (l.652)
> > [[P2 - Matemática Financeira#Sistema de Amortização Constante (SAC)]] — vizinho
> > **Fonte:** cofre `MATERIAS/P2 - Matemática Financeira.md:652` · resolução própria (conta)

### Q77

> [!question]- Q77 · Matemática Financeira · FCC 2026 (SEFAZ-MT, FTE, Específicos) — TIR: dois fluxos com a mesma taxa interna de retorno
> Sejam os 2 fluxos de caixa abaixo (A e B), mutuamente excludentes, que apresentaram a mesma taxa interna de retorno positiva de 8% ao ano e com o mesmo desembolso inicial (D) no ano 0.
>
> | Ano | Fluxo A (R$) | Fluxo B (R$) |
> | --- | --- | --- |
> | 0 | −D | −D |
> | 1 | 6.264,00 | X |
> | 2 | 17.496,00 | X |
>
> O valor de X, correspondente ao fluxo de caixa B (anos 1 e 2), é igual a
>
> (A) 10.400,00
> (B) 10.816,00
> (C) 10.800,00
> (D) 11.232,00
> (E) <mark style="background:#affad1">11.664,00</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > TIR de 8% ⇒ VPL = 0: D = 6.264 ÷ 1,08 + 17.496 ÷ 1,08² = 5.800 + 15.000 = 20.800. No fluxo B: X × (1/1,08 + 1/1,08²) = 20.800 ⇒ <mark style="background:#fff88f">X = 11.664</mark> (conta conferida em Python).
>
> > [!info] 🔗 Na matéria
> > [[P2 - Matemática Financeira#Taxa Interna de Retorno (TIR) e Taxa Mínima de Atratividade (TMA)]] — marcado (callout `Prova anterior`) · TIR: VPL = 0
> > — lacuna: o cálculo de dois fluxos com a mesma TIR não consta.
> > **Fonte:** resolução própria (conta; tabela lida na imagem)

### Q78

> [!question]- Q78 · Matemática Financeira · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Desconto comercial × racional simples
> Uma duplicata é descontada em um banco 4 meses antes de seu vencimento a uma taxa de desconto de 1,5% ao mês. Sejam D₁ o valor do desconto caso seja considerada a operação de desconto racional simples e D₂ o valor do desconto caso seja considerada a operação de desconto comercial simples. Se (D₂ − D₁) é igual a R$ 90,00, então o valor atual segundo a operação de desconto comercial simples é igual a
>
> (A) R$ 26.320,00
> (B) R$ 24.440,00
> (C) R$ 25.380,00
> (D) R$ 25.850,00
> (E) <mark style="background:#affad1">R$ 24.910,00</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > Taxa total 6%: D₂ = 0,06·N; D₁ = 0,06·N ÷ 1,06. D₂ − D₁ = 0,06·N × (0,06 ÷ 1,06) = 90 ⇒ N = 26.500. Valor atual comercial = N × (1 − 0,06) = <mark style="background:#fff88f">R$ 24.910</mark>.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Matemática Financeira#- Descontos Simples e Compostos (racional e comercial);]] — marcado (callout `Prova anterior`) · desconto comercial > racional (l.203)
> > **Fonte:** cofre `MATERIAS/P2 - Matemática Financeira.md:203` · resolução própria (conta)

### Q79

> [!question]- Q79 · Matemática Financeira · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Desconto racional composto × comercial composto
> Um título é resgatado 2 anos antes de seu vencimento segundo a operação de desconto racional composto a uma taxa de desconto de 10% ao ano. Se o valor atual do título foi igual a R$ 50.000,00, então, caso fosse utilizada a operação de desconto comercial composto, também a uma taxa de desconto de 10% ao ano, o valor resgatado seria de
>
> (A) R$ 48.400,00
> (B) R$ 49.200,00
> (C) R$ 47.795,00
> (D) <mark style="background:#affad1">R$ 49.005,00</mark>
> (E) R$ 48.800,00
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > Racional composto: N = 50.000 × 1,1² = 60.500. Comercial composto: A = N × (1 − 0,10)² = 60.500 × 0,81 = <mark style="background:#fff88f">R$ 49.005</mark>.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Matemática Financeira#- Descontos Simples e Compostos (racional e comercial);]] — marcado (callout `Prova anterior`) · desconto composto
> > **Fonte:** resolução própria (conta)

### Q80

> [!question]- Q80 · Matemática Financeira · FCC 2026 (SEFAZ-MT, FTE, Específicos) — Sistema Price: soma dos juros da 1ª e da 2ª prestações
> Em um plano de pagamento referente a um empréstimo em que foi utilizado o Sistema Price (francês), verifica-se que se trata da liquidação de uma dívida por meio de 20 prestações mensais, iguais e consecutivas, vencendo a primeira prestação 1 mês após a realização do empréstimo. Sabe-se que a taxa de juros considerada foi de 2,5% ao mês, o valor de cada prestação igual a R$ 25.660,00 e o valor da amortização incluído no valor da segunda prestação igual a R$ 16.051,50. A soma dos valores dos juros incluídos nos valores da primeira e da segunda prestações é igual a
>
> (A) R$ 20.400,60
> (B) R$ 19.217,00
> (C) <mark style="background:#affad1">R$ 19.608,50</mark>
> (D) R$ 20.250,50
> (E) R$ 19.475,00
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > No Price, a amortização cresce à taxa dos juros: A₁ = 16.051,50 ÷ 1,025 = 15.660. Juros₁ = 25.660 − 15.660 = 10.000; juros₂ = 25.660 − 16.051,50 = 9.608,50. Soma = <mark style="background:#fff88f">R$ 19.608,50</mark>.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Matemática Financeira#- Sistemas de Amortização;]] — marcado (callout `Prova anterior`) · quotas de amortização crescentes, P.G. de razão (1 + i) (l.689)
> > [[P2 - Matemática Financeira#Sistema de Amortização Francês (Price)]] — vizinho · 3 linhas
> > **Fonte:** cofre `MATERIAS/P2 - Matemática Financeira.md:689` · resolução própria (conta)
