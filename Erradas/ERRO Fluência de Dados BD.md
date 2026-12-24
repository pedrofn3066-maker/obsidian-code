---
materia:
tipo: caderno-de-erros
tags:
---
# 📉 Caderno de Erros: [[P2 - Fluência de Dados BD]]

> [!info] Regra de Ouro
> Copie apenas o estritamente necessário. O objetivo não é reescrever a aula, é registrar a "pegadinha" da banca e a lacuna do seu conhecimento.

---

## 🎯 Mapeamento de Pontos Cegos
- **Bloco A de BD, primeiro caderno (C01 TINFO [BD] Ninja, 22/10/2026): 5 erros em 5 tópicos diferentes** (projeto lógico × físico, locks, federado, chave-valor, paginação de sombra), o que aponta para matéria ainda nova (todos os headings do Bloco A estão com domínio 0). Dois pontos para voltar: (1) **isolamento × atomicidade distribuída**: lock exclusivo evita dirty read, 2PC/3PC só confirmam transação distribuída (#2792738); (2) **"nunca"/"exige" em recuperação**: diretório de sombra nunca é alterado, mas pode ficar na memória e não exige log em monousuário (#3176031). Federado (#3076413) não está no cofre; o heading "Outros Tipos e Modelos" está vazio.
- **Padrão comportamental, CEBRASPE (22/10/2026):** os 2 itens C/E do TCE-AC (#3076413 e #3076438) eram **Certo** e marquei **Errado** nos dois. Em ambos o item era literal ao livro; o que pesou foi a desconfiança de frase que parece forçada ("autonomia × centralizado", "menos adequados"). Em item C/E de TI, procurar o que está errado antes de marcar Errado: se nada contradiz o conceito, é Certo.
- **Bloco B de BD, primeiro caderno (C02 TINFO [BD] Ninja, 03/11/2026): 7 erros, 5 deles em "Conceitos e Fundamentos de Modelo Relacional".** Conteúdo para voltar: (1) **FNBC × 3FN** (#2217485 e #2046914): na FNBC o teste é o **determinante ser superchave**; a 3FN tem uma segunda saída ("A é membro de chave candidata"); `→→` é 4FN. O heading **Normalização** está vazio e a 3FN/4FN não estão no cofre. (2) **UNIQUE × PRIMARY KEY** (#3685193): única aceita NULL, primária não. (3) **Relacional × NoSQL × vetorial** (#3600984 e #3076416): cada distrator descreve outro tipo de banco; "exclusiva" mata o item NoSQL. (4) **Entidade associativa** (#3041222) e **vetorial** não estão no cofre.
- **Padrão comportamental, CEBRASPE (03/11/2026):** nos 2 itens C/E do lote (#3041222 e #3076416) marquei **Certo** e os dois eram **Errado**; em um deles o gatilho é a palavra absoluta "exclusiva". É o contrário do padrão de 22/10 (Errado em item Certo): a calibração do C/E ainda oscila. Em C/E de TI, procurar a palavra absoluta ("exclusivamente", "sempre", "somente") antes de marcar Certo.
- **Bloco C de BD, primeiro caderno (C03 TINFO [BD] Ninja, 03/11/2026): 7 erros, 4 em Cloud Computing** (#3173385, #2876871, #3052940, #2589540): a fronteira **IaaS × PaaS**. Pergunta de decisão: **quem instala e administra o sistema operacional?** Cliente = IaaS (administra VM, SO, middleware, aplicação); provedor = PaaS (cliente só com **aplicações e dados**). Pontos isolados: **B-tree** é o índice padrão do relacional, não o bitmap (#2792736); **drill down detalha, drill up resume** (#2579736); **decomposição = slice/dice**, vista bidimensional do cubo (#3663365). A nota tem as definições de cloud, mas a divisão de responsabilidades só aparece em imagens; "decomposição" não aparece.
- **Padrão comportamental, CEBRASPE (03/11/2026, C03):** nos 2 itens com palavra restritiva ("**necessariamente**" no #3173385, "**apenas**" no #2589540) marquei **Certo** e os dois eram **Errado**; nos itens que descreviam fato literal (#3663365 e #2876871) marquei **Errado** e eram **Certo**. Antes de julgar, ache o termo que muda a frase (palavra restritiva) e cheque se o conceito dela sustenta: na dúvida de frase longa e bem escrita, tende a ser Certo.
- **Bloco II do QuestFlow (01/12/2026): 2 erros, os 2 em MER, na leitura da cardinalidade** (#3204376 e #2817162). Conteúdo para voltar: (1) **(x, y) = (mínimo, máximo)**, mínimo só 0 ou 1; mudar uma condição de um lado não mexe no outro; (2) **pé de galinha**: o símbolo junto da entidade se lê a partir do lado oposto, e o círculo dá o mínimo zero, não o "muitos". As 4 questões de diagrama do caderno dependem de figura.
- **Linguagem SQL, Suprassumo III (23/12/2026): 6 erros em 15, todos em "Consultas e Comandos em SQL".** O ponto cego é **WHERE × HAVING** (#3235029 e #3401341, com dúvida na #3401337): agregação não entra no WHERE; coluna solta não entra no HAVING. Pergunta de decisão: a condição vale para **cada linha** (WHERE) ou para **o grupo** (HAVING)? Pontos isolados: CTE × view, NULL, `ilike` e subconsulta correlacionada.

---

## 💭 Dúvidas respondidas

*(Dúvidas tiradas com `/tirar-duvida`, com a questão e o apontamento. Uma por callout, agrupadas por dia: o dia mais novo fica no topo e cada dia é um bloco recolhível.)*

### 24/12

> [!calendar]- 📅 24/12/2026 (1 dúvida · clique para expandir)
> > [!question]- 24/12 10:55 · Fluência de Dados BD · Treino de NULL em SQL pela /revisao (estilo FGV, item ilustrativo, sem lastro de prova) — coluna <> NULL não traz nenhuma linha
> > A tabela servidores tem 10 linhas, e em 3 delas o campo salario é nulo. Considere: I. o valor de SELECT COUNT(*) FROM servidores; II. o valor de SELECT COUNT(salario) FROM servidores; III. o número de linhas de SELECT * FROM servidores WHERE salario <> NULL. Os resultados são, respectivamente:
> >
> > (A) 10, 10 e 7.
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">10, 7 e 7.</mark>
> > (C) <mark style="background:#affad1">10, 7 e 0.</mark>
> > (D) 7, 7 e 0.
> > (E) 10, 10 e 0.
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > NULL quer dizer ==valor desconhecido==. Perguntar se 5.000 é diferente de um desconhecido não dá verdadeiro nem falso: dá ==UNKNOWN==. O WHERE só deixa passar o que é verdadeiro, então nenhuma linha sai: <span class="g-num">0</span>.
> > > A B erra ao ler <> NULL como "preenchido". Para as 7 linhas preenchidas, use <span class="g-cond">IS NOT NULL</span>.
> >
> > > [!example]- 🧩 Quadro
> > > | Condição | Linhas trazidas |
> > > | --- | --- |
> > > | salario <> NULL | 0 |
> > > | salario = NULL | 0 |
> > > | salario IS NULL | 3 |
> > > | salario IS NOT NULL | 7 |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > <> NULL parece dizer "não nulo". Reincidência: a mesma troca derrubou a Q10 do caderno de 23/12.
> >
> > > [!tip] 💡 Macete
> > > Com NULL, sinal não funciona; só IS.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#NULL e lógica de três valores]]
> > > **Fonte:** MATERIAS/P2 - Fluência de Dados BD.md:1427, :1457 e :1641 · FGV 2025, SEFAZ-PR (caderno TEC, Q10)

### 23/12

> [!calendar]- 📅 23/12/2026 (6 dúvidas · clique para expandir)
> > [!question]- 23/12 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · FGV (TCE-SC, Auditor Fiscal, 2026, #3996474) — CTE × view: isolar uma lógica antes da consulta
> > Um Auditor do TCE-SC está analisando uma base de dados de pagamentos governamentais para identificar possíveis duplicidades. Ele precisa criar uma consulta que retorne apenas os pagamentos cujo valor seja superior à média de pagamentos daquele mesmo órgão no mês correspondente.
> >
> > Para realizar essa análise de forma otimizada, legível, utilizando o SQL Server (T-SQL), o recurso de linguagem, entre os apresentados a seguir, mais indicado para isolar a lógica da média por órgão antes da consulta principal, é
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">utilizar uma VIEW temporária indexada.</mark>
> > (B) <mark style="background:#affad1">utilizar uma Common Table Expression.</mark>
> > (C) aplicar um CROSS JOIN entre a tabela de pagamentos e a de órgãos.
> > (D) criar um CURSOR para iterar sobre cada linha da tabela.
> > (E) utilizar a função DATEDIFF dentro de um WHERE simples.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > A **CTE** (cláusula `WITH`) dá <mark style="background:#fff88f">nome a um resultado temporário, definido antes da consulta principal</mark> e usado nela como tabela.
> > >
> > > **(A)** a view é objeto <span class="g-cond">salvo no banco</span>; a CTE só existe enquanto a consulta roda. **(C)** o CROSS JOIN combina todas as linhas e não calcula média. **(D)** o cursor percorre linha a linha. **(E)** DATEDIFF calcula diferença entre datas.
> >
> > > [!tip] 💡 Macete
> > > `WITH` = "com este resultado em mãos, faça a consulta".
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#CTE (WITH) e window functions]] — já estava grifado
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados BD.md:1593` · o TEC não publicou comentário
> >
> > - Revisar CTE (WITH) × view: resultado temporário com nome × objeto salvo no banco #tec/erro [cad:: 3d] [prox:: 2026-12-26]
>
> > [!question]- 23/12 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · FGV (TCE-PI, Auditor, 2025, #3235029) — WHERE × HAVING: condição sobre cada venda
> > Em um banco de dados SQL, suponha que existe uma tabela chamada Vendas com as colunas VendaID, VendedorID e ValorVenda.
> >
> > Para listar, sem duplicatas, os VendedorID de todos os vendedores que tenham realizado vendas superiores ao valor de 10.000, poderíamos usar a seguinte consulta:
> >
> > (A) `SELECT VendedorID FROM Vendas WHERE ValorVenda > 10000;`
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">`SELECT DISTINCT VendedorID FROM Vendas GROUP BY VendedorID HAVING ValorVenda > 10000;`</mark>
> > (C) `SELECT VendedorID FROM Vendas WHERE SUM(ValorVenda) > 10000;`
> > (D) <mark style="background:#affad1">`SELECT DISTINCT VendedorID FROM Vendas WHERE ValorVenda > 10000;`</mark>
> > (E) `SELECT VendedorID FROM Vendas WHERE MAX(ValorVenda) > 10000 GROUP BY VendedorID;`
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > "Vendas superiores a 10.000" é condição sobre <mark style="background:#fff88f">cada linha</mark>: vai no `WHERE`. O `DISTINCT` tira os vendedores repetidos.
> > >
> > > **(A)** filtra certo, mas repete o vendedor. **(B)** põe no HAVING uma coluna solta: depois do GROUP BY, `ValorVenda` só entra <span class="g-cond">dentro de uma agregação</span> ou se estiver no GROUP BY. **(C)** e **(E)** põem agregação no WHERE.
> >
> > > [!example]- 🧩 Quadro
> > > | | Filtra | Aceita agregação? |
> > > | --- | --- | --- |
> > > | WHERE | linhas, **antes** do GROUP BY | não |
> > > | HAVING | grupos, **depois** do GROUP BY | sim, ou coluna do GROUP BY |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Oferecer GROUP BY e HAVING num pedido que não fala de grupo.
> >
> > > [!tip] 💡 Macete
> > > A condição vale para cada linha? WHERE. Vale para o grupo? HAVING.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#SQL: consulta, agregação, junção]] — corrigido em 23/12/2026: a coluna tem de estar no `GROUP BY`, não no `SELECT`
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados BD.md:1657` · comentário do TEC · documentação do PostgreSQL (SELECT, *HAVING Clause*)
> >
> > - Revisar WHERE × HAVING: condição sobre cada linha vai no WHERE; coluna solta não entra no HAVING #tec/erro [cad:: 3d] [prox:: 2026-12-26]
>
> > [!question]- 23/12 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · FGV (SEFAZ-PR, Auditor Fiscal, 2025, #3401358) — COUNT(coluna), NULLIF e comparação com NULL
> > Considere a tabela funcionarios, que possui os campos id (inteiro), nome (texto), salario (numérico) e comissao (numérico).
> >
> > **Sobre o tratamento de valores faltantes em SQL, analise as afirmativas a seguir.**
> >
> > **I**. A instrução SELECT COUNT(salario) FROM funcionarios; conta todos os registros da tabela funcionarios.
> >
> > **II**. A expressão NULLIF(comissao, 0) retorna NULL apenas quando o valor de comissao é exatamente igual a zero.
> >
> > **III**. A cláusula WHERE nome &lt;> NULL é adequada para retornar todos os nomes não nulos em uma tabela.
> >
> > Está **correto** o que se afirma em
> >
> > (A) I, apenas.
> > (B) <mark style="background:#affad1">II, apenas.</mark>
> > (C) I e II, apenas.
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">II e III, apenas.</mark>
> > (E) I, II e III.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 B
> > **Obs.:** chute; bastante dúvida no item II.
> >
> > > [!success] ✅ Resposta — B
> > > Só a II, pelo gabarito. NULL <mark style="background:#fff88f">só se testa com `IS NULL` ou `IS NOT NULL`</mark>.
> > >
> > > **I** é falsa: `COUNT(salario)` ignora os nulos; quem conta todos os registros é `COUNT(*)`. **III** é falsa: `nome <> NULL` dá UNKNOWN e não traz nenhuma linha.
> > >
> > > **Ressalva na II:** `NULLIF(comissao, 0)` devolve NULL se a comissão for zero, mas também <span class="g-cond">se ela já for NULL</span>. O "apenas" é impreciso; a banca deu como certa.
> >
> > > [!example]- 🧩 Quadro
> > > | Expressão | Resultado |
> > > | --- | --- |
> > > | `COUNT(*)` | conta todas as linhas |
> > > | `COUNT(coluna)` | ignora os nulos da coluna |
> > > | `NULLIF(a, b)` | NULL se a = b; senão, a |
> > > | `x <> NULL` | UNKNOWN: nenhuma linha |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Tratar NULL como um valor comum, comparável com `=` ou `<>`.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#NULL e lógica de três valores]] — já estava grifado; `NULLIF` não está no cofre
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados BD.md:1427` · comentário do TEC · documentação do PostgreSQL (NULLIF)
> >
> > - Revisar NULL: COUNT(coluna) ignora nulos; só IS NULL / IS NOT NULL testa nulo; NULLIF #tec/erro [cad:: 3d] [prox:: 2026-12-26]
>
> > [!question]- 23/12 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · FGV (SEFAZ-PR, Auditor Fiscal, 2025, #3401341) — HAVING: filtro sobre a média do grupo
> > Em consultas SQL que envolvem funções agregadas, é essencial compreender a sintaxe e a lógica no uso das cláusulas relevantes.
> >
> > Considere uma tabela chamada funcionarios, que possui os seguintes campos: id (inteiro), nome (texto), salario (numérico), e departamento (texto).
> >
> > Deseja-se escrever uma consulta que liste os departamentos cujo salário médio dos funcionários seja superior a 3000. Assinale a alternativa que apresenta a consulta SQL com sintaxe correta para esse caso.
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">`SELECT departamento, AVG(salario) FROM funcionarios WHERE AVG(salario) > 3000 GROUP BY departamento;`</mark>
> > (B) `SELECT departamento, AVG(salario) FROM funcionarios GROUP BY departamento WHERE AVG(salario) > 3000;`
> > (C) `SELECT departamento, AVG(salario) FROM funcionarios GROUP BY AVG(salario) HAVING AVG(salario) > 3000;`
> > (D) <mark style="background:#affad1">`SELECT departamento, AVG(salario) FROM funcionarios GROUP BY departamento HAVING AVG(salario) > 3000;`</mark>
> > (E) `SELECT departamento, AVG(salario) FROM funcionarios HAVING AVG(salario) > 3000;`
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > A média é do departamento, isto é, do grupo: <mark style="background:#fff88f">`GROUP BY departamento` e depois `HAVING AVG(salario) > 3000`</mark>.
> > >
> > > **(A)** e **(B)** põem AVG no WHERE, que roda <span class="g-cond">antes de agrupar</span>, quando a média ainda não existe. **(C)** agrupa pela média, e não pelo departamento. **(E)** não tem GROUP BY, embora traga `departamento` fora de agregação.
> >
> > > [!example]- 🧩 Quadro
> > > | | Filtra | Aceita agregação? |
> > > | --- | --- | --- |
> > > | WHERE | linhas, **antes** do GROUP BY | não |
> > > | HAVING | grupos, **depois** do GROUP BY | sim, ou coluna do GROUP BY |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A (A) põe tudo na ordem de escrita certa (WHERE antes do GROUP BY); o erro é só a agregação dentro do WHERE.
> >
> > > [!tip] 💡 Macete
> > > FROM → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY → LIMIT.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#SQL: consulta, agregação, junção]] — `MATERIAS` já traz a regra e a ordem de execução
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados BD.md:1639` · comentário do TEC
> >
> > - Revisar HAVING com AVG depois do GROUP BY; agregação não entra no WHERE #tec/erro [cad:: 3d] [prox:: 2026-12-26]
>
> > [!question]- 23/12 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · FGV (MPU, Analista, 2025, #3387638) — = × ILIKE: maiúsculas e minúsculas
> > Observe os registros incluídos na tabela Processo pelo seguinte script SQL:
> >
> > ```sql
> > INSERT INTO Processo (processoID, descricao)
> > VALUES (1, 'Tributário');
> > INSERT INTO Processo (processoID, descricao)
> > VALUES (2, 'Divórcio');
> > INSERT INTO Processo (processoID, descricao)
> > VALUES (3, 'Trabalhista');
> > SELECT * FROM PROCESSO;
> > ```
> >
> > Para consultar apenas os Processos (Processo) que possuem o termo “trabalhista” no campo descrição (descricao), deve-se complementar a consulta com a cláusula WHERE e a seguinte condição:
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">`descricao = 'trabalhista';`</mark>
> > (B) <mark style="background:#affad1">`descricao ilike 'trabalhista';`</mark>
> > (C) `'_trabalhista_' != descricao;`
> > (D) `'%trabalhista%' IN descricao;`
> > (E) `POSITION('trabalhista' IN descricao);`
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > O valor gravado é 'Trabalhista', com T maiúsculo. O `ilike` <mark style="background:#fff88f">compara sem distinguir maiúsculas de minúsculas</mark>; o `=` distingue.
> > >
> > > **(C)** pede o contrário (diferente). **(D)** o IN pede uma lista entre parênteses. **(E)** POSITION devolve a posição, não verdadeiro ou falso.
> > >
> > > **Ressalva:** o comentário do TEC diz que a (A) também traria o registro; isso contraria a nota. <span class="g-cond">O ILIKE é do PostgreSQL</span>, não do SQL padrão.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Escrever o termo no enunciado com grafia diferente da gravada no INSERT. Compare letra a letra.
> >
> > > [!tip] 💡 Macete
> > > **I** de ILIKE = *insensitive*, não liga para maiúsculas.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#Consultas (SELECT)]] — já estava na nota
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados BD.md:1408` · comentário do TEC
> >
> > - Revisar ILIKE × =: maiúsculas e minúsculas #tec/erro [cad:: 3d] [prox:: 2026-12-26]
>
> > [!question]- 23/12 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · FGV (Nova Iguaçu, Auditor Fiscal, 2024, #3093347) — Subconsulta correlacionada no HAVING
> > Seja um banco de dados relacional especificado em SQL de uma empresa de correspondência entre clientes, instituições financeiras e empréstimos contratados por esses clientes nessas instituições, previamente implementado em um banco de dados como a seguir:
> >
> > ```sql
> > create table tb_cliente
> > (
> > id_cliente integer primary key,
> > num_cpf char(11) unique,
> > nome varchar(50) not null,
> > email varchar(20),
> > telefone varchar(20),
> > endereco varchar(100),
> > cidade varchar(20),
> > estado char(2)
> > );
> > create table tb_financeira
> > (
> > id_financeira integer primary key,
> > razao_social varchar(30) not null,
> > cidade varchar(30) not null,
> > estado char(2) not null
> > );
> > create table tb_emprestimo
> > (
> > id_financeira integer references tb_financeira,
> > id_cliente integer references tb_cliente,
> > valor real not null check(valor > 0),
> > dia integer not null check(dia >= 1 and dia <= 31),
> > mes integer not null check(mes >= 1 and mes <= 12),
> > ano integer not null check(ano >= 1980 and ano <= 2100),
> > primary key(id_financeira, id_cliente, dia, mes, ano)
> > );
> > ```
> >
> > **OBS**: Neste banco de dados, cadeias de caracteres (strings) são representadas envoltas em aspas simples.
> >
> > Com vistas à detecção de movimentações atípicas, um auditor desenvolveu uma consulta que identificasse médias de empréstimos em meses de 2024 que fossem destoantes do comportamento da média de empréstimos desse mesmo ano.
> >
> > Para isso, ele desenvolveu a consulta a seguir, que necessita ser complementada:
> >
> > ```sql
> > select f.id_financeira, c.id_cliente, e.mes, avg(e.valor) from tb_cliente c natural join tb_emprestimo e
> > natural join tb_financeira f
> > where e.ano = 2024
> > group by f.id_financeira, c.id_cliente, e.mes, e.ano
> > having avg(e.valor) >=
> > ( /* COMPLEMENTAR */ )
> > ```
> >
> > A fim de substituir o trecho da consulta, marcado com o comentário **/* COMPLEMENTAR */**, assinale a subconsulta que corretamente atende ao objetivo almejado pelo auditor.
> >
> > (A) `select avg(e.valor) from tb_financeira f2 where e.id_cliente = c.id_cliente and f2.id_financeira = f.id_financeira group by f2.id_financeira, e.ano`
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">`select avg(e2.valor) from tb_emprestimo e2 group by e2.ano`</mark>
> > (C) `select avg(e2.valor) from tb_emprestimo e2 where e.id_cliente = c.id_cliente and e.id_financeira = f.id_financeira and e.ano = e.ano group by f.id_financeira, e2.ano`
> > (D) <mark style="background:#affad1">`select avg(e2.valor) from tb_emprestimo e2 where e2.id_cliente = c.id_cliente and e2.id_financeira = f.id_financeira and e2.ano = e.ano group by f.id_financeira, e2.ano`</mark>
> > (E) `select avg(e2.valor) from tb_emprestimo where e2.id_cliente = c.id_cliente and e2.id_financeira = f.id_financeira group by f.id_financeira, e2.ano`
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 D
> > **Obs.:** chute; dúvida também na D.
> >
> > > [!success] ✅ Resposta — D
> > > A média do mês tem de ser comparada com a média anual <mark style="background:#fff88f">do mesmo cliente, na mesma financeira e no mesmo ano</mark>. A (D) amarra os três a `e2`, a tabela de dentro.
> > >
> > > **(B)**, sem filtro, mistura todos os clientes e devolve uma média por ano, mas o `>=` <span class="g-cond">só aceita um valor</span>. **(A)** faz a média de `e`, a tabela de fora. **(C)** filtra `e`, não `e2`, e `e.ano = e.ano` não filtra nada. **(E)** não declara o apelido `e2` nem filtra o ano.
> >
> > > [!example]- 🧩 Quadro
> > > | Pergunta | Na (D) |
> > > | --- | --- |
> > > | A média é de qual tabela? | `e2`, a de dentro |
> > > | Mesmo cliente e financeira? | `e2.id_cliente = c.id_cliente` e `e2.id_financeira = f.id_financeira` |
> > > | Mesmo ano? | `e2.ano = e.ano` |
> >
> > > [!tip] 💡 Macete
> > > Leia só o WHERE de dentro: cada filtro precisa ligar a tabela de dentro (`e2`) à de fora.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#Subconsultas: IN, EXISTS e anti-junção]] — já estava grifado (correlacionada referencia coluna da externa)
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados BD.md:1492` · o TEC não publicou comentário
> >
> > - Revisar subconsulta correlacionada: ligar a tabela de dentro à de fora (cliente, financeira, ano) #tec/erro [cad:: 3d] [prox:: 2026-12-26]

### 20/12

> [!calendar]- 📅 20/12/2026 (1 dúvida · clique para expandir)
> > [!question]- 20/12 12:19 · Fluência de Dados · Treino de operadores do Python pela /simulado (estilo FGV, item ilustrativo, sem lastro de prova) — potência é ** no Python
> > Considere os seguintes operadores, nesta ordem: módulo (resto da divisão), exponenciação e comparação de igualdade. Assinale a opção que traz os símbolos que representam esses operadores no Python, respectivamente.
> >
> > (A) <mark style="background:#affad1">% ** ==</mark>
> > (B) mod ^ =
> > (C) % ** =
> > (D) mod ** ==
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">% ^ ==</mark>
> >
> > **Marquei:** 🟥 E · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > No Python a ==potência é **==; o ^ é o OU exclusivo bit a bit (XOR), não exponenciação. O ^ como potência é do R. Resto é %, comparação de igualdade é == (o = sozinho é atribuição). Você acertou % e ==, mas trocou ** por ^.
> >
> > > [!example]- 🧩 Quadro
> > > | Operação | Python | R |
> > > | --- | --- | --- |
> > > | potência | ** | ^ ou ** |
> > > | resto | % | %% |
> > > | igualdade | == | == |
> > > | atribuição | = | <- ou = |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Contaminação com o R (e com a calculadora): ^ parece potência, mas no Python é XOR.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#Características, sintaxe e operadores]]
> > > **Fonte:** MATERIAS/P2 - Fluência de Dados BD.md:2733 e 2746

### 13/12

> [!calendar]- 📅 13/12/2026 (1 dúvida · clique para expandir)
> > [!question]- 13/12 18:31 · Fluência de Dados BD · Treino de modelos de serviço em nuvem pela /simulado (estilo FGV, item ilustrativo, sem lastro de prova) — cliente instala VM e SO = IaaS, não PaaS
> > A Secretaria de Fazenda do Estado Alfa migrou seu sistema de processos administrativos do datacenter próprio para um provedor de nuvem. Depois da migração, a equipe de TI deixou de cuidar de servidores físicos, armazenamento, rede, energia e refrigeração. Continuou responsável, porém, por criar as máquinas virtuais, instalar e atualizar os sistemas operacionais, configurar o software e gerenciar as permissões de usuários. O modelo de serviço contratado foi
> >
> > (A) SaaS (Software as a Service).
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">PaaS (Platform as a Service).</mark>
> > (C) DaaS (Datacenter as a Service).
> > (D) <mark style="background:#affad1">IaaS (Infrastructure as a Service).</mark>
> > (E) CaaS (Computer as a Service).
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > Quem decide é ==a linha da responsabilidade==: se o cliente ainda <span class="g-comp">cria as máquinas virtuais e instala o sistema operacional</span>, o provedor só entrega infraestrutura → **IaaS**. No **PaaS** o provedor já entrega o SO e o ambiente de execução; o cliente cuida só da aplicação e dos dados. **(B)** subiu um degrau a mais do que o caso permite. Reincidência: você marcou PaaS nesta mesma questão no TEC.
> >
> > > [!example]- 🧩 Quadro
> > > | Modelo | O provedor cuida | O cliente cuida |
> > > | --- | --- | --- |
> > > | IaaS | hardware, rede, energia, virtualização | VM, SO, middleware, aplicação, dados |
> > > | PaaS | tudo do IaaS + SO e runtime | aplicação e dados |
> > > | SaaS | tudo | só uso e configuração de usuários |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Ver "software" e "configuração" e pular para PaaS; o que define é quem instala o SO.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- Cloud Computing (Computação em Nuvem)]]
> > > **Fonte:** `MATERIAS/P2 - Fluência de Dados BD.md:1113` · TEC 102392047 Q23 (FGV TCE-PA 2024, adaptada)

### 07/12

> [!calendar]- 📅 07/12/2026 (1 dúvida · clique para expandir)
> > [!question]- 07/12 07:35 · Fluência de Dados BD · Treino de arquivos × banco de dados pela /revisao (estilo FGV, item ilustrativo, sem lastro de prova) — no arquivo tradicional a estrutura fica embutida no programa; controle de concorrência é do SGBD
> > No processamento tradicional de arquivos, em contraste com a abordagem de banco de dados:
> >
> > (A) os programas não precisam mudar quando a estrutura dos dados muda.
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">o SGBD garante o controle de concorrência entre os usuários.</mark>
> > (C) a abstração de dados esconde dos programas os detalhes de armazenamento.
> > (D) <mark style="background:#affad1">a estrutura dos dados fica embutida nos programas, e incluir um campo no arquivo obriga a alterar a aplicação.</mark>
> > (E) as transações funcionam como unidades lógicas de trabalho que preservam a consistência no acesso multiusuário.
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > O enunciado pede o que é próprio do ==processamento de arquivos==: lá a estrutura fica ==embutida nos programas==, e <span class="g-cond">incluir um campo no arquivo obriga a alterar a aplicação</span>. A B descreve o ==banco de dados==: quem garante o controle de concorrência é o <span class="g-comp">SGBD</span>, que nem existe no processamento de arquivos. A, C e E também são características do banco de dados (independência, abstração, transações).
> >
> > > [!example]- 🧩 Quadro
> > > | | Arquivos | Banco de dados (SGBD) |
> > > | --- | --- | --- |
> > > | Estrutura | embutida no programa | no catálogo (autodescritiva) |
> > > | Mudou a estrutura | altera a aplicação | programa não muda (independência) |
> > > | Multiusuário | sem controle central | SGBD controla concorrência (ACID) |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Todas as alternativas erradas são verdades sobre o banco de dados; a pergunta é sobre o arquivo tradicional. Reincidente: errou o mesmo conceito em 27/11.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]]
> > > **Fonte:** MATERIAS/P2 - Fluência de Dados BD.md:89-91 e 99

### 04/12

> [!calendar]- 📅 04/12/2026 (5 dúvidas · clique para expandir)
> > [!question]- 04/12 22:20 · Fluência de Dados · Treino de MER, notação de atributos pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — multivalorado = elipse de borda dupla
> > No diagrama ER, o atributo **multivalorado** (ex.: telefone) é representado por
> >
> > (A) elipse de bordas pontilhadas.
> > (B) <mark style="background:#affad1">elipse de borda dupla.</mark>
> > (C) <mark style="background:rgba(163, 67, 31, 0.2)">nome sublinhado.</mark>
> > (D) losango de borda dupla.
> > (E) retângulo dentro de retângulo.
> >
> > **Marquei:** 🟥 C · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > O multivalorado ==pode conter vários valores== (vários telefones), e a borda **dupla** lembra "mais de um". **(C)** nome sublinhado é o **atributo-chave**, único por registro. Pontilhada (A) é o derivado; losango duplo (D), o relacionamento de identificação; retângulo duplo (E), a entidade fraca.
> >
> > > [!example]- 🧩 Quadro
> > > | Símbolo | Significa |
> > > | --- | --- |
> > > | elipse de borda dupla | multivalorado |
> > > | elipse pontilhada | derivado |
> > > | nome sublinhado | atributo-chave |
> > > | retângulo duplo | entidade fraca |
> > > | losango duplo | relacionamento de identificação |
> >
> > > [!tip] 💡 Macete
> > > Duplo no MER = "mais" ou "depende": borda dupla (vários valores), retângulo duplo (fraca), losango duplo (identifica a fraca), linha dupla (participação total).
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]]
> > > **Fonte:** `MATERIAS/P2 - Fluência de Dados BD.md:497-512` · TEC, MER, p. 1-11
>
> > [!question]- 04/12 22:20 · Fluência de Dados · Treino de MER, participação pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — participação total = linha dupla
> > No MER, a participação **total** de uma entidade num relacionamento
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">é representada por linha simples.</mark>
> > (B) significa que a entidade não precisa estar no relacionamento.
> > (C) equivale à cardinalidade mínima 0.
> > (D) só existe em relacionamento ternário.
> > (E) <mark style="background:#affad1">é representada por linha dupla e indica dependência de existência (cardinalidade mínima 1).</mark>
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 E
> >
> > > [!success] ✅ Resposta — E
> > > Participação **total**: a entidade ==precisa estar no relacionamento para existir== (dependência de existência, mínimo 1), desenhada com <span class="g-cond">linha dupla</span>. A **linha simples (A)** é a participação **parcial** (mínimo 0, opcional). Ex. da nota: Departamento tem participação total (precisa de um gerente); Empregado, parcial.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]]
> > > **Fonte:** `MATERIAS/P2 - Fluência de Dados BD.md:510-511` e `:527` · TEC, MER, p. 5-10
>
> > [!question]- 04/12 22:20 · Fluência de Dados · Treino de MER, composto × multivalorado pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — composto não contém mais de um valor
> > É **correto** afirmar:
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">o atributo composto pode conter mais de um valor para o mesmo registro.</mark>
> > (B) o multivalorado precisa ter, obrigatoriamente, mais de um valor.
> > (C) o atributo derivado é representado por elipse de borda dupla.
> > (D) <mark style="background:#affad1">o composto se divide em atributos simples (Endereço → rua, número); o multivalorado pode assumir vários valores, inclusive nenhum ou um só.</mark>
> > (E) o atributo simples pode ser dividido em subatributos.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > O **composto** ==se divide em partes== (Endereço → rua, número, bairro), mas cada registro tem <span class="g-cond">um só endereço</span>: não contém mais de um valor. Quem tem vários valores é o **multivalorado** (telefones), e mesmo ele não é obrigado a ter mais de um. **(A)** deu ao composto a característica do multivalorado.
> >
> > > [!example]- 🧩 Quadro
> > > | Atributo | Divide em partes? | Vários valores? |
> > > | --- | --- | --- |
> > > | Composto | sim | não |
> > > | Multivalorado | não | pode (0, 1 ou vários) |
> > > | Simples | não | não |
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]]
> > > **Fonte:** `MATERIAS/P2 - Fluência de Dados BD.md:515` · TEC, MER, p. 4
>
> > [!question]- 04/12 22:20 · Fluência de Dados · Treino de cardinalidade pela chave estrangeira pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — quem recebe a FK é o lado N: Tabela1 1:n Tabela2
> > Tabela1 (CPF PK, Nome, Idade) e Tabela2 (CNPJ PK, RazaoSocial, UF, CPF). É **correto**:
> >
> > (A) a Tabela1 não seria entidade no MER, porque o CPF está em duas tabelas.
> > (B) <mark style="background:#affad1">a Tabela1 se relaciona com a Tabela2 na ordem 1:n.</mark>
> > (C) as tabelas se relacionam em n:m.
> > (D) as duas podem ser unificadas numa única tabela normalizada.
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">a Tabela1 se relaciona com a Tabela2 na ordem n:1.</mark>
> >
> > **Marquei:** 🟥 E · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > A ==chave estrangeira mora no lado N==. O CPF aparece como FK na Tabela2: um CPF pode estar em vários CNPJs, e cada CNPJ tem um só CPF. Lida na ordem do enunciado (Tabela1 → Tabela2), a cardinalidade é <span class="g-num">1:n</span>. **(E)** n:1 inverte a leitura: seria o certo só lido de Tabela2 para Tabela1.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A FCC fixa a ordem ("Tabela1 com Tabela2"): o primeiro número é o da primeira tabela citada.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- Modelagem e Mapeamento ER-relacional]]
> > > **Fonte:** `MATERIAS/P2 - Fluência de Dados BD.md:600` · Questoes/Cadernos 108835908:Q35 (FCC SEFAZ-AP 2022)
>
> > [!question]- 04/12 22:35 · Fluência de Dados · Treino de MER, cardinalidade mínima pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — mínimo 0 = parcial, opcional; dependência de existência é mínimo 1
> > A cardinalidade mínima **0** corresponde à
> >
> > (A) participação total, com linha dupla.
> > (B) entidade fraca.
> > (C) associação obrigatória.
> > (D) <mark style="background:#affad1">participação parcial: a associação é opcional.</mark>
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">dependência de existência.</mark>
> >
> > **Marquei:** 🟥 E · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > Mínimo <span class="g-num">0</span> = a entidade pode não estar no relacionamento: ==associação opcional, participação parcial== (linha simples). **Dependência de existência (E)** é o oposto: participação **total**, mínimo <span class="g-num">1</span>, linha dupla. A restrição de participação é só outra forma de mostrar a cardinalidade mínima.
> >
> > > [!example]- 🧩 Quadro
> > > | Mínimo | Associação | Participação | Linha |
> > > | --- | --- | --- | --- |
> > > | 0 | opcional | parcial | simples |
> > > | 1 | obrigatória | total (dependência de existência) | dupla |
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]]
> > > **Fonte:** `MATERIAS/P2 - Fluência de Dados BD.md:529-530` · TEC, MER, p. 5-10

### 01/12

> [!calendar]- 📅 01/12/2026 (2 dúvidas · clique para expandir)
> > [!question]- 01/12 (mesma captura, sem hora registrada) · Fluência de Dados BD · FCC (BAHIAGÁS, Analista de Processos Organizacionais, 2024, #3204376) — Pé de galinha: cardinalidade de A para B
> > Considere o seguinte diagrama de relacionamento (notação pé-de-galinha) entre duas entidades projetadas para um banco de dados relacional:
> >
> > [imagem do diagrama no TEC: https://cdn.tecconcursos.com.br/figuras/dbebc58c-77f3-4f21-b6dd-75c263772196]
> >
> > As cardinalidades mínima e máxima representadas no Relacionamento no sentido A para B são, correta e respectivamente,
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">nenhum ou muitos — um ou muitos.</mark>
> > (B) um ou nenhum — um e somente um.
> > (C) <mark style="background:#affad1">um ou nenhum — um ou muitos.</mark>
> > (D) um e somente um — nenhum ou muitos.
> > (E) um ou muitos — nenhum ou muitos.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 C
> > **Obs.:** caderno do QuestFlow (Fluência de Dados · Bloco II), Q4; sem anotação.
> >
> > > [!success] ✅ Resposta — C
> > > No pé de galinha, o símbolo junto de cada entidade diz <mark style="background:#fff88f">quantas ocorrências dela se ligam a uma ocorrência da outra</mark>, então se lê olhando o lado oposto. Pela legenda da nota: traço + círculo = <span class="g-num">zero ou um</span>; "garra" + traço = <span class="g-num">um ou vários</span>; "garra" + círculo = <span class="g-num">zero ou vários</span>.
> > >
> > > O TEC não publicou comentário e o diagrama é imagem: o gabarito vem só da alternativa correta. **(A)** leu o círculo como "nenhum ou **muitos**": o círculo dá o mínimo zero, mas o máximo sai do outro traço (um), não da garra.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Troca "zero ou um" por "zero ou vários" (círculo + traço × círculo + garra) e inverte o lado de leitura do símbolo.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]] — não grifado (tabela da notação pé de galinha)
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados BD.md:533` (legenda) e `:544` (lupa "ler a cardinalidade do lado oposto"); gabarito do TEC, sem comentário
>
> > [!question]- 01/12 (mesma captura, sem hora registrada) · Fluência de Dados BD · FCC (TRT 12ª Região, Analista Judiciário, 2023, #2817162) — Cardinalidade (mín., máx.): mudar só o mínimo
> > Considere o seguinte diagrama hipotético de Entidade x Relacionamento:
> >
> > [imagem do diagrama no TEC: https://cdn.tecconcursos.com.br/figuras/5fa3c159-f8bc-4d8a-8c35-26580da8d754]
> >
> > Se um Processo puder ser analisado por, no mínimo, um ou por mais de um Juiz, então as cardinalidades, na respectiva ordem mínima e máxima, descritas como (1,1)
> >
> > (A) permanecem inalteradas e as (0,n) passam a ser (1,n).
> > (B) permanecem inalteradas e as (0,n) também permanecem inalteradas.
> > (C) passam a ser (n,1) e as (0,n) permanecem inalteradas.
> > (D) <mark style="background:#affad1">passam a ser (1,n) e as (0,n) permanecem inalteradas.</mark>
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">passam a ser (n,n) e as (0,n) passam a ser (1,n).</mark>
> >
> > **Marquei:** 🟥 E · **Gabarito:** 🟩 D
> > **Obs.:** ? ( faz sentido na cabeça mas ainda nao peguei os dois numeros de cada)
> >
> > > [!success] ✅ Resposta — D
> > > Na notação **(x, y)**, x é o <mark style="background:#fff88f">mínimo e y é o máximo</mark> de ocorrências associadas: mínimo <span class="g-num">1</span> = obrigatória; mínimo <span class="g-num">0</span> = opcional.
> > >
> > > "Analisado por, no mínimo, um ou por mais de um Juiz" mantém o mínimo em <span class="g-num">1</span> e só abre o máximo: **(1,1) → (1,n)**. O outro lado não foi mencionado, então o (0,n) fica como está. O TEC não publicou comentário; a leitura sai do enunciado e do gabarito.
> > > **(E)** põe "n" no mínimo, o que não existe (mínimo é 0 ou 1), e mexe no lado que o enunciado não alterou; **(A)** e **(B)** não abrem o máximo; **(C)** inverte a ordem (mín., máx.).
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Mudar uma condição de um lado só e oferecer alternativas que mexem nos dois lados ou trocam a ordem (mín., máx.).
> >
> > > [!tip] 💡 Macete
> > > Primeiro número = "precisa ter?" (0 não, 1 sim); segundo = "até quantos?" (1 ou n).
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]] — não grifado (definição de cardinalidade)
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados BD.md:529`; gabarito do TEC, sem comentário

### 27/11

> [!calendar]- 📅 27/11/2026 (3 dúvidas · clique para expandir)
> > [!question]- 27/11 15:34 · Fluência de Dados BD · Treino de Banco de dados, SGBD e sistema de banco de dados pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — Sistema de banco de dados = banco + SGBD
> > Num material de capacitação sobre a informatização da Receita Estadual, um analista precisa distinguir banco de dados, SGBD e sistema de banco de dados. Assinale a alternativa **correta**.
> >
> > (A) O SGBD corresponde aos dados armazenados, e o banco de dados é o software que os cria e mantém.
> > (B) O sistema de banco de dados corresponde apenas ao SGBD, sem incluir os dados que ele mantém.
> > (C) Oracle, MySQL e PostgreSQL são exemplos de sistemas de banco de dados, porque reúnem dados e aplicações.
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">O SGBD é o conjunto de programas que cria e mantém o banco, e o sistema de banco de dados reúne só as aplicações.</mark>
> > (E) <mark style="background:#affad1">O SGBD é o conjunto de programas que cria e mantém o banco, e o sistema de banco de dados reúne ambos.</mark>
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 E
> >
> > > [!success] ✅ Resposta — E
> > > São três coisas diferentes. O banco de dados são os dados. O ==SGBD== é o software que cria e mantém esses dados. O ==sistema de banco de dados== é os dois juntos (banco + SGBD). A alternativa D acerta o SGBD, mas diz que o sistema reúne só as aplicações, e isso não está na nota.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A banca acerta a definição de SGBD e troca só a segunda metade da frase.
> >
> > > [!tip] 💡 Macete
> > > Sistema = dados + software. Nada de aplicações na conta.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]]
> > > **Fonte:** MATERIAS/P2 - Fluência de Dados BD.md:71
>
> > [!question]- 27/11 15:34 · Fluência de Dados BD · Treino de Conceitos Iniciais de Banco de Dados pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — Princípios de Date × mecanismos que os realizam
> > Num parecer sobre a migração para um SGBD, um consultor associou princípios da abordagem de banco de dados, na visão de C. J. Date, aos mecanismos concretos que os realizam. Assinale a associação **correta**.
> >
> > (A) Garantia de integridade: controle de acesso e permissões definidos pelo SGBD.
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">Suporte a transações: estruturas, formatos e linguagens padronizados, como o SQL.</mark>
> > (C) Conciliação de conflitos: minimização da duplicação desnecessária dos dados.
> > (D) <mark style="background:#affad1">Garantia de integridade: chaves primárias e estrangeiras e restrições de domínio.</mark>
> > (E) Melhoria na segurança: propriedades ACID das transações executadas no banco.
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > Cada princípio de Date tem o seu mecanismo, e a banca embaralha as linhas da tabela.
> > > - ==Garantia de integridade== = chaves primárias e estrangeiras e restrições de domínio.
> > > - ==Suporte a transações== = propriedades ACID.
> > > - ==Padronização== = estruturas, formatos e linguagens padronizadas (SQL). Você associou o SQL a transações, mas ele pertence à padronização.
> > > - ==Melhoria na segurança== = controle de acesso e permissões.
> > > - ==Conciliação de conflitos== = harmoniza as necessidades de acesso de vários usuários e departamentos.
> >
> > > [!example]- 🧩 Quadro
> > > | Princípio (Date) | Mecanismo |
> > > | --- | --- |
> > > | Melhoria na segurança | controle de acesso e permissões |
> > > | Garantia de integridade | chaves PK/FK e restrições de domínio |
> > > | Suporte a transações | ACID |
> > > | Padronização | estruturas, formatos e linguagens (SQL) |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A banca troca o mecanismo de uma linha da tabela pelo de outra (SQL em transações, ACID em segurança).
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]]
> > > **Fonte:** MATERIAS/P2 - Fluência de Dados BD.md:137
>
> > [!question]- 27/11 16:29 · Fluência de Dados BD · Treino de SGBD × banco de dados × sistema de banco de dados pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — SGBD é o software; banco são os dados; sistema = banco + SGBD
> > Uma Secretaria da Fazenda usa o PostgreSQL para guardar os dados de contribuintes e de notas fiscais eletrônicas. Os sistemas de arrecadação consultam e atualizam esses dados. Na terminologia de banco de dados, é **correto** afirmar:
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">O PostgreSQL é o banco de dados, e os registros de contribuintes e notas formam o SGBD que os processa.</mark>
> > (B) <mark style="background:#affad1">O PostgreSQL é o SGBD, que cria e mantém o banco; o banco somado ao SGBD forma o sistema de banco de dados.</mark>
> > (C) O sistema de banco de dados é apenas o PostgreSQL, ou seja, o conjunto de programas instalado no servidor.
> > (D) O SGBD são os registros de contribuintes e notas, e o PostgreSQL é o sistema de banco de dados completo.
> > (E) O PostgreSQL é o SGBD, e o sistema de banco de dados é formado apenas pelos registros de contribuintes e notas.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > São três coisas diferentes. O ==SGBD== é o conjunto de programas que cria e mantém o banco (PostgreSQL, Oracle, MySQL). O ==banco de dados== são os dados em si (registros de contribuintes e notas). O ==sistema de banco de dados== é os dois juntos. A alternativa A troca os papéis: põe os registros como se fossem o SGBD.
> >
> > > [!example]- 🧩 Quadro
> > > | Termo | O que é |
> > > | --- | --- |
> > > | Banco de dados | os dados |
> > > | SGBD | o software (PostgreSQL) |
> > > | Sistema de banco de dados | banco + SGBD |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A banca troca qual dos termos é o software e qual é o dado.
> >
> > > [!tip] 💡 Macete
> > > SGBD tem 'G' de gerenciador: é programa, não dado.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]]
> > > **Fonte:** MATERIAS/P2 - Fluência de Dados BD.md:71; MATERIAS/P2 - Fluência de Dados BD.md:73

### 20/11

> [!calendar]- 📅 20/11/2026 (1 dúvida · clique para expandir)
> > [!question]- 20/11 18:06 · Fluência de Dados · Treino de Big Data, os 5 V's pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — dado incompleto ou de fonte duvidosa = Veracidade, não Valor
> > O Fisco cruza bilhões de registros de notas fiscais e percebe que muitos chegam incompletos ou de fontes duvidosas. A preocupação é com o V da:
> >
> > (A) Velocidade.
> > (B) Variedade.
> > (C) <mark style="background:rgba(163, 67, 31, 0.2)">Valor.</mark>
> > (D) <mark style="background:#affad1">Veracidade.</mark>
> > (E) Volume.
> >
> > **Marquei:** 🟥 C · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > Dado incompleto, impreciso ou de fonte questionável é problema de ==Veracidade==: a <span class="g-cond">qualidade e a confiabilidade</span> do dado, risco que cresce com o volume. ==Valor== é outra coisa: a capacidade de tirar conhecimento e benefício da análise, que é o objetivo final. **(C)** confundiu a confiança no dado com o benefício que ele gera.
> >
> > > [!example]- 🧩 Quadro
> > > | V | Pergunta |
> > > | --- | --- |
> > > | Veracidade | posso confiar no dado? |
> > > | Valor | o que ganho analisando? |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Ilusão de saber: marcou Valor com certeza. Na P5 (mesmo dia) acertou Veracidade só por chute.
> >
> > > [!tip] 💡 Macete
> > > Veracidade = verdade do dado; Valor = vantagem da análise.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- Big Data]]
> > > **Fonte:** `MATERIAS/P2 - Fluência de Dados BD.md:822-823`

### 13/11

> [!calendar]- 📅 13/11/2026 (2 dúvidas · clique para expandir)
> > [!question]- 13/11 15:54 · Fluência de Dados BD · Treino de SQL pela /slot S5 P7 (estilo FCC, item ilustrativo, sem lastro de prova) — o WHERE do DELETE filtra linhas, não colunas; DELETE sem WHERE esvazia e a tabela fica
> > Sobre os comandos DROP TABLE, TRUNCATE TABLE e DELETE, está correto afirmar:
> >
> > (A) O TRUNCATE TABLE remove a tabela do banco, junto com a estrutura dela.
> > (B) <mark style="background:#affad1">O DELETE sem WHERE remove todas as linhas, e a tabela continua no banco, vazia.</mark>
> > (C) O DROP TABLE apaga as linhas, mas mantém a estrutura da tabela.
> > (D) O DELETE tem desempenho melhor que o TRUNCATE para eliminar todas as linhas.
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">O DELETE com WHERE remove sempre todas as linhas, e o WHERE só filtra as colunas.</mark>
> >
> > **Marquei:** 🟥 E · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > O ==WHERE== escolhe ==linhas==, nunca colunas: o DELETE com WHERE apaga ==só as linhas em que a condição é verdadeira== (nenhuma, uma ou várias). Sem WHERE, o DELETE apaga ==todas== e a ==tabela fica, vazia==. A A e a C trocam o que faz o TRUNCATE e o DROP; a D inverte o desempenho (o TRUNCATE é o mais rápido).
> >
> > > [!example]- 🧩 Quadro
> > > | Comando | Linhas | Tabela continua? |
> > > | --- | --- | --- |
> > > | DROP TABLE | todas | não |
> > > | TRUNCATE TABLE | todas, mais rápido | sim |
> > > | DELETE sem WHERE | todas | sim (vazia) |
> > > | DELETE com WHERE | só as da condição | sim |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Dar ao WHERE o papel de escolher colunas (isso é a lista do SELECT) ou dizer que o DELETE com WHERE apaga tudo. Reincidência do mesmo dia: no P4 o WHERE também atrapalhou.
> >
> > > [!quote]- 📜 Texto literal
> > > Nota (resumo do TEC · SQL, p. 9-11; PDF não encontrado no texto extraído): "DELETE FROM nome; | remove todas as linhas | sim (vazia)"; "DELETE FROM nome WHERE condição; | remove só as linhas em que a condição é verdadeira (nenhuma, uma ou várias) | sim".
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#Remover, limpar, inserir e atualizar]] (`MATERIAS/P2 - Fluência de Dados BD.md:1058-1063`)
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados BD.md:1058-1063` (TEC · SQL, p. 9-11; baseado só na nota)
> >
> > **Prova anterior (17/12 · 28 provas absorvidas):** 🔶 Mesmo tópico, outro ângulo — FGV 2023 RFB Analista (Gerais) Q70 (gab. D, oficial) cobrou `DELETE ... WHERE` com subconsultas EXISTS/IN · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q70]]
>
> > [!question]- 13/11 15:39 · Fluência de Dados BD · Treino de SQL pela /slot S5 P4 (estilo FCC, item ilustrativo, sem lastro de prova) — esvaziar a tabela inteira mantendo a estrutura, com melhor desempenho, é TRUNCATE
> > Um analista precisa eliminar todas as linhas de uma tabela, mantendo a estrutura dela no banco e com o melhor desempenho. O comando adequado é
> >
> > (A) DROP TABLE nome;
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">DELETE FROM nome WHERE condição;</mark>
> > (C) <mark style="background:#affad1">TRUNCATE TABLE nome;</mark>
> > (D) UPDATE nome SET coluna = NULL;
> > (E) ALTER TABLE nome DROP COLUMN coluna;
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > Três pistas no enunciado: ==todas as linhas==, ==mantendo a estrutura== e ==melhor desempenho==. O ==TRUNCATE== faz as três: apaga tudo, a tabela continua e é ==mais rápido que o DELETE==. O ==DELETE com WHERE== tira só as linhas em que a condição é verdadeira, não necessariamente todas; o DELETE sem WHERE esvaziaria, mas perde no desempenho. O ==DROP== leva a própria tabela embora.
> >
> > > [!example]- 🧩 Quadro
> > > | Comando | Linhas | Tabela continua? | Nota |
> > > | --- | --- | --- | --- |
> > > | DROP TABLE | todas | não | remove a tabela |
> > > | TRUNCATE TABLE | todas | sim | melhor desempenho que o DELETE |
> > > | DELETE sem WHERE | todas | sim (vazia) | mais lento que o TRUNCATE |
> > > | DELETE com WHERE | só as da condição | sim | |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Pôr o WHERE no DELETE quando o enunciado pede "todas as linhas", ou dizer que o TRUNCATE "remove a tabela".
> >
> > > [!quote]- 📜 Texto literal
> > > Nota (resumo do TEC · SQL, p. 9-11; PDF não encontrado no texto extraído): "TRUNCATE TABLE nome; | elimina todas as linhas; desempenho melhor que o DELETE; internamente é como um DROP seguido de recriar a tabela | sim"; "DELETE FROM nome WHERE condição; | remove só as linhas em que a condição é verdadeira (nenhuma, uma ou várias) | sim".
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#Remover, limpar, inserir e atualizar]] (`MATERIAS/P2 - Fluência de Dados BD.md:1058-1063`)
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados BD.md:1058-1063` (TEC · SQL, p. 9-11; baseado só na nota)

### 06/11

> [!calendar]- 📅 06/11/2026 (3 dúvidas · clique para expandir)
> > [!question]- 06/11 (mesma captura, sem hora registrada) · Fluência de Dados BD · FURB (AFTM Florianópolis, 2025, #3517897) — Tuning: JOIN é custoso; otimizador por custo compara planos; desnormalizar cria redundância
> > Considere as seguintes assertivas sobre técnicas de otimização e projeto de bancos de dados e marque V, para as verdadeiras, e F, para as falsas: (__) A desnormalização do esquema de banco de dados é uma técnica que busca eliminar toda e qualquer redundância, garantindo a maior consistência possível dos dados. (__) A operação de junção (JOIN) é reconhecida como uma das operações que potencialmente mais consomem tempo no processamento de consultas. (__) Em um otimizador de consulta baseado em custo, o sistema estima e compara os custos de diferentes estratégias de execução para escolher a mais eficiente. (__) A criação de índices em atributos que não são usados em cláusulas de junção ou seleção melhora o desempenho das consultas, pois permite que todos os caminhos de acesso à tabela sejam otimizados igualmente. A alternativa que apresenta a sequência correta é:
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">F − V − F − V.</mark>
> > (B) F − F − V − F.
> > (C) V − V − F − F.
> > (D) <mark style="background:#affad1">F − V − V − F.</mark>
> > (E) V − F − V − V.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > Sequência **F − V − V − F**. <mark style="background:#fff88f">Desnormalizar</mark> é o contrário de eliminar redundância: introduz redundância de propósito para acelerar consultas (I falso). O JOIN está entre as operações mais caras (II verdadeiro). O otimizador baseado em custo estima e compara estratégias (III verdadeiro). Índice em atributo que não aparece em junção nem seleção não ajuda e ainda custa na escrita (IV falso).
> > >
> > > Marquei **F − V − F − V**: errei a III (otimizador por custo) e a IV (índice "inútil").
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Índice só acelera consulta que usa o atributo indexado. "Otimiza todos os caminhos igualmente" é falso.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- Otimização (Tuning) em Banco de Dados]] (`MATERIAS/P2 - Fluência de Dados BD.md:776`) · desnormalização em [[P2 - Fluência de Dados BD#- Modelagem Dimensional]] (`:639`). O otimizador por custo não está no cofre.
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados BD.md:639, 776-779`; comentário do TEC (análise item a item)
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading, outro ângulo — FGV 2022 SEFAZ-AM (Prova II) Q27 (gab. D, oficial), índices multiníveis dinâmicos · [[FGV 2022 - SEFAZ-AM - AFTE (Prova II)#Q27]]
>
> > [!question]- 06/11 (mesma captura, sem hora registrada) · Fluência de Dados BD · CEBRASPE (SEPLAN RR, 2023, #2271546) — Esquema estrela: fato no centro, dimensões ao redor, FKs da fato para as dimensões
> > Julgue o próximo item a respeito do conceito de data warehousing. O esquema em estrela é uma abordagem adotada por data warehouses relacionais e composta por tabela de fatos, várias tabelas de dimensão e chaves estrangeiras da tabela de fatos para as tabelas de dimensão.
> >
> > (A) <mark style="background:#affad1">Certo</mark>
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">Errado</mark>
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > O <mark style="background:#fff88f">esquema estrela</mark> tem uma tabela de **fatos** central e várias tabelas de **dimensão**; as chaves primárias das dimensões são <span class="g-cond">chaves estrangeiras na fato</span>. Item certo.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- Modelagem Dimensional]] (`MATERIAS/P2 - Fluência de Dados BD.md:629-630`)
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados BD.md:629-630`; comentário do TEC
>
> > [!question]- 06/11 (mesma captura, sem hora registrada) · Fluência de Dados BD · CEBRASPE (Pref Fortaleza, 2023, #2589560) — Zona de disponibilidade: datacenters próprios, não compartilhados com outras AZs
> > No que se refere a componentes da arquitetura em nuvem, julgue o item subsecutivo. Uma zona de disponibilidade é composta por um conjunto de datacenters que não são compartilhados com outras zonas de disponibilidade.
> >
> > (A) <mark style="background:#affad1">Certo</mark>
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">Errado</mark>
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > A <mark style="background:#fff88f">zona de disponibilidade</mark> é unidade isolada dentro de uma região, com um ou mais datacenters <span class="g-cond">próprios</span>, energia, refrigeração e rede independentes, para que a falha de uma não derrube as outras. Item certo.
> >
> > > [!tip] 💡 Macete
> > > Região contém AZs; AZ contém datacenters; datacenter não é dividido entre AZs.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- Cloud Computing (Computação em Nuvem)]] (`MATERIAS/P2 - Fluência de Dados BD.md:800-806`) · o cofre já trazia esta mesma questão resolvida
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados BD.md:800-806`

### 03/11

> [!calendar]- 📅 03/11/2026 (14 dúvidas · clique para expandir)
> > [!question]- 03/11 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · CEBRASPE (AFTM, Pref. Mossoró, 2024, #3041222) — MER: entidade associativa
> > Julgue o item subsequente, relativo a modelagem de dados e a análise de pontos de função.
> >
> > No modelo entidade-relacionamento a seguir, considerando que idDepartamento e idChefe são, respectivamente, chaves primárias de departamento e de chefe_departamento, é correto afirmar que funcionario é uma entidade associativa.
> >
> > *(A figura do modelo não veio no JSON do TEC; o raciocínio depende dela.)*
> >
> > (Certo) <mark style="background:rgba(163, 67, 31, 0.2)">Certo</mark>
> > (Errado) <mark style="background:#affad1">Errado</mark>
> >
> > **Marquei:** 🟥 Certo · **Gabarito:** 🟩 Errado
> >
> > > [!success] ✅ Resposta — Errado
> > > O TEC não publicou comentário. <mark style="background:#fff88f">Entidade associativa</mark> é o relacionamento tratado como entidade (em geral nasce de um relacionamento N:N que ganha atributos e chave próprios); no item, `funcionario` não cumpre esse papel. Sem a figura, o motivo exato não dá para reconstruir: refazer olhando o diagrama no TEC.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]] — **entidade associativa não está no cofre**; só aparece a tabela associativa do mapeamento N:N (`MATERIAS/P2 - Fluência de Dados BD.md:583`).
> > > **Fonte:** (sem fonte confirmada: item sem comentário e sem figura)
>
> > [!question]- 03/11 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · CEBRASPE (Auditor de Controle Externo, TCE-MS, 2025, #3685193) — UNIQUE aceita NULL; PRIMARY KEY não
> > Em um SGBD relacional, a restrição que garante que todos os valores em uma coluna sejam distintos entre si e que permite valor NULL é denominada
> >
> > (A) cardinalidade.
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">chave primária.</mark>
> > (C) índice.
> > (D) <mark style="background:#affad1">chave única.</mark>
> > (E) chave estrangeira.
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > <mark style="background:#fff88f">UNIQUE</mark> impede valores repetidos **e aceita** <span class="g-cond">NULL</span>; a chave primária é <span class="g-cond">UNIQUE + NOT NULL</span>. Na lógica de três valores, NULL = NULL dá UNKNOWN, então dois NULLs não contam como duplicata.
> > >
> > > **(A)** cardinalidade é o número de ocorrências do relacionamento. **(B)** é a pegadinha: também é única, mas nunca aceita NULL. **(C)** índice acelera consulta e não impõe unicidade por si. **(E)** a chave estrangeira cria vínculo entre tabelas e costuma ter valores repetidos.
> >
> > > [!example]- 🧩 Quadro
> > > | Restrição | Valores repetidos | NULL |
> > > | --- | --- | --- |
> > > | `UNIQUE` | não | **aceita** |
> > > | `PRIMARY KEY` | não | não |
> > > | `FOREIGN KEY` | aceita | aceita (relacionamento opcional) |
> > > | `NOT NULL` | aceita | não |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A banca descreve a chave primária **sem** dizer o NOT NULL: se a descrição admite NULL, não é primária. Esta é a 2ª vez que o cofre registra o par (já foi cobrado pela IBAM e pela FCC).
> >
> > > [!tip] 💡 Macete
> > > Primária = única + obrigatória; única = só não repete.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- Conceitos e Fundamentos de Modelo Relacional;]] (`MATERIAS/P2 - Fluência de Dados BD.md:370` e `:997`) — a primária sem NULL já estava grifada; a nota **não diz expressamente** que `UNIQUE` aceita NULL (só por contraste).
> > > **Fonte:** comentário do TEC (lógica de três valores; restrições NOT NULL/UNIQUE/PRIMARY KEY) · cofre `MATERIAS/P2 - Fluência de Dados BD.md:370`, `:996-997`
>
> > [!question]- 03/11 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · FGV (Auditor de Controle Externo, TCE-PE, 2025, #3600984) — Características do banco relacional
> > Bancos de dados são serviços que permitem armazenamento, gerenciamento e recuperação de dados, de forma eficiente e escalável. Considerando as características dos bancos de dados relacionais, assinale a afirmativa que descreve corretamente esse tipo de tecnologia.
> >
> > (A) Implementa um tipo de banco de dados distribuído focado em dados não estruturados e em vetores agrupados com base na similaridade.
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">Elimina a necessidade de vincular tabelas, possuindo recursos integrados de fragmentação e alta disponibilidade que facilitam o dimensionamento horizontal.</mark>
> > (C) <mark style="background:#affad1">Exige esquemas e vinculação de tabelas, com foco no gerenciamento de conjuntos de dados estruturados e semiestruturados em formatos específicos, tipicamente associados a bancos de dados transacionais.</mark>
> > (D) Implementa pontos de dados representados por vetores com número fixo de dimensões.
> > (E) Utiliza armazenamento de dados em estruturas de dados, como um documento JSON, sem utilizar esquema.
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > O banco relacional <span class="g-cond">exige esquema</span> definido antes e se baseia na <span class="g-cond">vinculação entre tabelas</span> (chave primária e estrangeira); é o modelo típico de sistemas transacionais.
> > >
> > > **(A)** mistura conceitos: "vetores agrupados por similaridade" é banco vetorial. **(B)** o vínculo entre tabelas é a ideia central do relacional. **(D)** descreve o banco vetorial. **(E)** descreve o NoSQL de documentos (JSON, sem esquema).
> >
> > > [!example]- 🧩 Quadro
> > > | Tipo | Traço que a banca usa |
> > > | --- | --- |
> > > | **Relacional** | esquema prévio, tabelas vinculadas, transacional |
> > > | NoSQL de documentos | JSON, sem esquema |
> > > | Vetorial | pontos como vetores de dimensão fixa, similaridade |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Cada distrator descreve **outro** tipo de banco com o rótulo "relacional"; na B, o traço de NoSQL (escala horizontal, fragmentação) vem junto com a negação do vínculo entre tabelas.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- Conceitos e Fundamentos de Modelo Relacional;]] e [[P2 - Fluência de Dados BD#NoSQL]] (`MATERIAS/P2 - Fluência de Dados BD.md:1164`, tipos de NoSQL) — **banco vetorial não está no cofre**.
> > > **Fonte:** comentário do TEC
>
> > [!question]- 03/11 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · CEBRASPE (Analista de TI, TCE-AC, 2024, #3076416) — NoSQL × relacional: "de forma exclusiva"
> > Em relação a banco de dados, julgue o item a seguir.
> >
> > Os bancos de dados não relacionais se diferenciam dos bancos de dados relacionais por utilizarem de forma exclusiva objetos codificados com estado armazenado em um atributo estruturado, em vez de tabelas com colunas e linhas.
> >
> > (Certo) <mark style="background:rgba(163, 67, 31, 0.2)">Certo</mark>
> > (Errado) <mark style="background:#affad1">Errado</mark>
> >
> > **Marquei:** 🟥 Certo · **Gabarito:** 🟩 Errado
> >
> > > [!success] ✅ Resposta — Errado
> > > O erro está em <span class="g-cond">de forma exclusiva</span>: o banco não relacional é mais flexível e aceita dados <span class="g-cond">estruturados, semiestruturados e não estruturados</span>, então não há formato único. O trecho "objetos codificados com estado em atributo estruturado" só diz, de outro jeito, que os dados são estruturados.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Palavra absoluta ("exclusiva") sobre uma característica que é só uma das possíveis. O NoSQL tem vários modelos (chave-valor, documento, colunas, grafo).
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#NoSQL]] (`MATERIAS/P2 - Fluência de Dados BD.md:1164-1169`) — a tabela traz quatro tipos de NoSQL, o que já nega o "exclusivo".
> > > **Fonte:** comentário do TEC · cofre `MATERIAS/P2 - Fluência de Dados BD.md:1166-1169`
>
> > [!question]- 03/11 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · FGV (Analista Técnico, TCE-TO, 2022, #2217485) — Normalização: Boyce-Codd (FNBC)
> > No contexto da Teoria de Projeto de bancos de dados relacionais, analise o script de criação de uma tabela.
> >
> > `CREATE TABLE T(A int not null UNIQUE, B int not null UNIQUE, C int)`
> >
> > Considere ainda as seguintes dependências funcionais acerca dos atributos A, B e C: A → B; B → A; A → C; B → C. As dependências necessárias para que o esquema relacional acima esteja normalizado até a Forma Normal Boyce-Codd são:
> >
> > (A) todas, exceto a primeira;
> > (B) todas, exceto a segunda;
> > (C) todas, exceto a terceira;
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">todas, exceto a quarta;</mark>
> > (E) <mark style="background:#affad1">todas.</mark>
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 E
> >
> > > [!success] ✅ Resposta — E
> > > Na FNBC, para cada dependência não trivial X → Y, o **determinante** X tem de ser <span class="g-cond">superchave</span>. Como A e B são `UNIQUE NOT NULL`, os dois são superchaves; então as quatro dependências (todas com A ou B à esquerda) atendem à FNBC. Quem está à **direita** (B, A ou C) não entra no teste.
> >
> > > [!example]- 🧩 Quadro
> > > | Dependência | Determinante | É superchave? | Respeita FNBC? |
> > > | --- | --- | --- | --- |
> > > | A → B | A | sim (UNIQUE NOT NULL) | sim |
> > > | B → A | B | sim | sim |
> > > | A → C | A | sim | sim |
> > > | B → C | B | sim | sim |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > O teste da FNBC é no **lado esquerdo** da dependência. C não ser chave é irrelevante, porque C nunca é determinante aqui.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- Conceitos e Fundamentos de Modelo Relacional;]] (`MATERIAS/P2 - Fluência de Dados BD.md:378-400`: a nota já traz esta questão e a definição de FNBC) · o heading [[P2 - Fluência de Dados BD#- Normalização]] (`:598`) está **vazio**, só com o tracker.
> > > **Fonte:** comentário do TEC (Silberschatz, Korth e Sudarshan)
>
> > [!question]- 03/11 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · FGV (Gestor de TI, SEFAZ-AM, 2022, #1989823) — Índices clusterizados
> > A respeito de índices clusterizados em tabelas de bancos de dados relacionais, analise as afirmativas a seguir.
> >
> > I. Separam completamente as chaves e os registros da tabela indexada.
> > II. Podem resultar em ganhos significativos de performance na execução de consultas que acessam registros associados a um certo valor, como os itens de uma ordem de compra, por exemplo.
> > III. São raramente utilizados, porque demandam mais espaço de armazenagem.
> >
> > Está correto o que se afirma em
> >
> > (A) I, II e III.
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">I e II, somente.</mark>
> > (C) I e III, somente.
> > (D) II e III, somente.
> > (E) <mark style="background:#affad1">II, somente.</mark>
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 E
> >
> > > [!success] ✅ Resposta — E
> > > Só a **II** é verdadeira: o índice clusterizado <mark style="background:#fff88f">ordena fisicamente as linhas</mark> pela chave, o que acelera consulta por valor ou faixa. **I** é falsa: no clusterizado, <span class="g-cond">índice e dados ficam no mesmo arquivo</span> (quem guarda só ponteiro e mantém dados e índice separados é o **não clusterizado**). **III** é falsa: índice clusterizado é muito usado (o SQL Server cria um por padrão na chave primária); ocupar espaço é custo de índice em geral, não motivo de uso raro.
> >
> > > [!example]- 🧩 Quadro
> > > | | Clusterizado | Não clusterizado |
> > > | --- | --- | --- |
> > > | Ordem física das linhas | segue o índice | não muda |
> > > | Quantos por tabela | **só um** | vários |
> > > | Índice × dados | mesmo arquivo | locais separados, com ponteiro |
> > > | Insert e update | mais custoso (reorganiza) | mais barato |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Na I, a banca passa ao clusterizado a característica do **não** clusterizado ("separam"). Na III, o absoluto "raramente" é o sinal do erro.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- Visão (View), Triggers, Índices]] (`MATERIAS/P2 - Fluência de Dados BD.md:289-290`) — grifado agora: "organiza fisicamente os dados da tabela". A nota **não traz** "só um por tabela" nem "índice e dados no mesmo arquivo".
> > > **Fonte:** comentário do TEC (Navathe; documentação do SQL Server)
>
> > [!question]- 03/11 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · FGV (Agente de Tributos Estaduais, SEFAZ-BA, 2022, #2046914) — Normalização: 3FN × FNBC × 4FN
> > Leia o fragmento a seguir.
> >
> > "Uma tabela está na (1) se, e somente se, para cada (2), onde X e A são atributos simples ou compostos, uma das duas condições precisam ser mantidas: ou o atributo X é uma (3), ou o atributo A é uma chave candidata. Se o atributo A é membro de uma chave candidata."
> >
> > Assinale a opção cujos itens completam corretamente as lacunas do fragmento acima.
> >
> > (A) forma normal boyce-codd – dependência multivalorada – chave primária.
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">forma normal boyce-codd – dependência funcional não trivial X →→ A – chave primária.</mark>
> > (C) terceira forma normal – dependência funcional trivial X →→ A – chave candidata.
> > (D) <mark style="background:#affad1">terceira forma normal – dependência funcional não trivial X → A – superchave.</mark>
> > (E) quarta forma normal – dependência funcional trivial X →→ A – chave candidata.
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > O fragmento é a definição da <mark style="background:#fff88f">3FN</mark>: para cada dependência funcional **não trivial** X → A, ou X é <span class="g-cond">superchave</span>, ou A é <span class="g-cond">membro de uma chave candidata</span>. A cláusula final "A é membro de chave candidata" é a que a FNBC **não tem** (a FNBC só aceita X superchave).
> > >
> > > **(B)** erra três vezes: →→ é dependência **multivalorada** (4FN), não funcional; e "chave primária" não é "superchave". **(A)** mistura FNBC com multivalorada. **(C)** e **(E)** usam dependência **trivial** e →→.
> >
> > > [!example]- 🧩 Quadro
> > > | Forma normal | Dependência | Condição |
> > > | --- | --- | --- |
> > > | **3FN** | funcional não trivial X → A | X é superchave **ou** A é membro de chave candidata |
> > > | FNBC | funcional não trivial X → Y | X é superchave (sem a 2ª saída) |
> > > | 4FN | multivalorada X →→ A | trata dependências multivaloradas |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > O sinal que separa 3FN de FNBC é a frase "ou A é membro de uma chave candidata". E a seta dupla →→ entrega a 4FN. Esta é a 2ª questão do lote em que a FNBC é o ponto (ver #2217485).
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- Normalização]] (`MATERIAS/P2 - Fluência de Dados BD.md:598`) — heading **vazio**; **3FN e 4FN não estão no cofre**, e a FNBC só aparece em `:378-384`, dentro de Conceitos e Fundamentos.
> > > **Fonte:** enunciado + comentário do TEC (Date; Machado). A distinção por cláusula sai do próprio enunciado; o comentário explica a 3FN por dependência transitiva.
>
> > [!question]- 03/11 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · FGV (Auditor de Contas Públicas, CGE-PB, 2024, #2792736) — Índice padrão dos SGBDs relacionais: B-tree
> > O desempenho e a otimização de consultas em bancos de dados, além dos cuidados básicos necessários, depende da indexação, uma vez que normalmente há uma enorme área de armazenagem. O índice mais utilizado, e usualmente adotado por default em gerenciadores de bancos de dados relacionais, é conhecido genericamente como:
> >
> > (A) <mark style="background:#affad1">B-tree;</mark>
> > (B) Cluster;
> > (C) <mark style="background:rgba(163, 67, 31, 0.2)">Bitmap;</mark>
> > (D) Tabela Hash;
> > (E) Árvore binária.
> >
> > **Marquei:** 🟥 C · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > O índice <mark style="background:#fff88f">padrão</mark> da maioria dos SGBDs relacionais é a **B-tree**: árvore <span class="g-cond">balanceada</span> que busca em tempo logarítmico, ordena as chaves e serve tanto para igualdade quanto para intervalo (maior/menor que). **(C)** o bitmap é bom para colunas de <span class="g-cond">baixa cardinalidade</span> e para DW, mas não está em todo SGBD e vai mal em tabela com muita atualização. **(D)** o hash só atende igualdade exata. **(E)** a árvore binária simples não se rebalanceia, a B-tree sim. **(B)** o índice de cluster define a ordem física dos dados.
> >
> > > [!example]- 🧩 Quadro
> > > | Índice | Melhor para | Limite |
> > > | --- | --- | --- |
> > > | **B-tree** (padrão) | consultas gerais, intervalo, `LIKE 'prefixo%'` | — |
> > > | Hash | igualdade exata | não atende intervalo |
> > > | Bitmap | baixa cardinalidade, BI/DW | atualizações frequentes; nem todo SGBD tem |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Bitmap aparece como "muito usado em BI" e atrai quem lembra do DW. A pergunta é pelo **default** do relacional, e esse é a B-tree.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- Otimização (Tuning) em Banco de Dados]] (`MATERIAS/P2 - Fluência de Dados BD.md:764`) — o resumo já separa B-tree, hash e bitmap; a nota não diz que a B-tree é o **padrão** (só aparece como "em geral B-Tree ou hash" em `:285`). Não grifei agora.
> > > **Fonte:** comentário do TEC (cita Navathe, p. 424); cofre `MATERIAS/P2 - Fluência de Dados BD.md:764` e `:285`.
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading, outro ângulo — FGV 2022 SEFAZ-AM (Prova II) Q27 (gab. D, oficial), índices multiníveis dinâmicos · [[FGV 2022 - SEFAZ-AM - AFTE (Prova II)#Q27]]
>
> > [!question]- 03/11 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · VUNESP (Analista de Políticas Públicas, Pref. SP, 2023, #2579736) — Drill down detalha; drill up resume (e floco de neve economiza disco)
> > Sobre conceitos, modelagem e técnicas relacionados ao uso de Business Intelligence (BI) nas organizações, assinale a alternativa **correta**.
> >
> > (A) <mark style="background:#affad1">O uso do modelo Floco de Neve, em relação ao modelo Estrela para o mesmo conjunto de dados traz como benefício a redução do espaço em disco utilizado pelo Data Warehouse.</mark>
> > (B) A consulta de dados no modelo Estrela é mais complexa do que no Floco de Neve em razão de todas as tabelas dimensão possuírem chave estrangeira para a tabela fato.
> > (C) <mark style="background:rgba(163, 67, 31, 0.2)">Nas dimensões do cubo OLAP, emprega-se o uso de operadores dimensionais Drill Up para aumento e Drill Down para diminuição do detalhamento dos dados.</mark>
> > (D) OLTP é o nome do processo de extração dos dados de fontes externas para o Data Warehouse, transformando suas tabelas e informações em dimensões e fatos.
> > (E) O modelo Estrela usa dados normalizados e possui maior facilidade em análise de dimensões.
> >
> > **Marquei:** 🟥 C · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > O <mark style="background:#fff88f">floco de neve</mark> normaliza as dimensões e, por isso, <span class="g-cond">economiza espaço</span> (menos redundância), ao custo de mais tabelas e consulta mais complexa. **(C)** inverte as operações: **drill down** <span class="g-cond">aumenta</span> o detalhe (ano → mês) e **drill up** o <span class="g-cond">diminui</span> (mês → ano). **(B)** inverte a complexidade: o floco de neve é que tem mais joins. **(D)** descreve o ETL/ELT, não o OLTP. **(E)** a estrela é **desnormalizada**.
> >
> > > [!example]- 🧩 Quadro
> > > | | Estrela | Floco de neve |
> > > | --- | --- | --- |
> > > | Dimensões | desnormalizadas | normalizadas |
> > > | Joins | menos | mais |
> > > | Espaço em disco | maior (redundância) | **menor** |
> > > | Consulta | mais simples | mais complexa |
> >
> > > [!tip] 💡 Macete
> > > **Down = desce ao detalhe** (ano → mês → dia). **Up = sobe e resume.**
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- OLAP e suas diferenças com OLTP]] (`MATERIAS/P2 - Fluência de Dados BD.md:721-722`, drill down e drill up) e [[P2 - Fluência de Dados BD#- Modelagem Dimensional]] (`:640-649`, estrela × floco de neve) — já estavam na nota, com a tabela grifada; não grifei agora.
> > > **Fonte:** comentário do TEC (Turban, BI); cofre `MATERIAS/P2 - Fluência de Dados BD.md:721-722` e `:640-649`.
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading, outro ângulo — FGV 2022 SEFAZ-AM (Prova II) Q28 (gab. C, oficial), drill-down no OLAP · [[FGV 2022 - SEFAZ-AM - AFTE (Prova II)#Q28]]
>
> > [!question]- 03/11 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · CEBRASPE (Auditor Público Externo, TCE-RS, 2025, #3663365) — OLAP: decomposição (*slice/dice*) cria a vista bidimensional do cubo
> > Julgue o próximo item, relativos a data warehouse, ETL e OLAP.
> >
> > No OLAP, a operação de decomposição é utilizada para a criação de uma exibição bidimensional do cubo.
> >
> > (Certo) <mark style="background:#affad1">Certo</mark>
> > (Errado) <mark style="background:rgba(163, 67, 31, 0.2)">Errado</mark>
> >
> > **Marquei:** 🟥 Errado · **Gabarito:** 🟩 Certo
> >
> > > [!success] ✅ Resposta — Certo
> > > A <mark style="background:#fff88f">decomposição (*slice/dice*)</mark> seleciona valores nas dimensões do cubo e projeta o resultado numa <span class="g-cond">vista de duas dimensões</span>, como uma planilha de produtos × cidades para um mês fixo.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > O nome "decomposição" não aparece no resumo do cofre, que só fala em *slice* e *dice*. Item literal ao livro que parece inventado: é a desconfiança de frase que parece forçada (o padrão do C01, 22/10).
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- OLAP e suas diferenças com OLTP]] (`MATERIAS/P2 - Fluência de Dados BD.md:718-719`) — traz *slice* e *dice*, mas **não** o termo "decomposição" nem a vista bidimensional. Não grifei.
> > > **Fonte:** comentário do TEC (referência: "O que é OLAP", AWS); cofre `MATERIAS/P2 - Fluência de Dados BD.md:718-719`.
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading, outro ângulo — FGV 2022 SEFAZ-AM (Prova II) Q28 (gab. C, oficial), drill-down no OLAP · [[FGV 2022 - SEFAZ-AM - AFTE (Prova II)#Q28]]
>
> > [!question]- 03/11 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · CEBRASPE (Auditor de Controle Externo, TC-DF, 2024, #3173385) — PaaS: o sistema operacional não é do usuário
> > A respeito de computação em nuvem, julgue o item a seguir.
> >
> > No modelo PaaS, o sistema operacional é um dos recursos computacionais que são necessariamente controlados pelo usuário.
> >
> > (Certo) <mark style="background:rgba(163, 67, 31, 0.2)">Certo</mark>
> > (Errado) <mark style="background:#affad1">Errado</mark>
> >
> > **Marquei:** 🟥 Certo · **Gabarito:** 🟩 Errado
> >
> > > [!success] ✅ Resposta — Errado
> > > O TEC não publicou comentário. No <mark style="background:#fff88f">PaaS</mark> o provedor entrega a plataforma de execução já com o **sistema operacional** (o comentário do #3052940 diz que o cliente "não instala nem gerencia máquinas virtuais ou sistemas operacionais"). É no **IaaS** que o usuário administra VM e SO. "Necessariamente controlados pelo usuário" é a troca do PaaS pelo IaaS.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > "Necessariamente" torna o item falso por si só: o SO é do usuário no IaaS, mas não no PaaS.
> >
> > > [!info] 🔗 Na matéria
> > > Veja a entrada do #3052940, logo abaixo (quadro de responsabilidades IaaS × PaaS × SaaS).
> > > **Fonte:** deduzido do comentário do #3052940 e do cofre `MATERIAS/P2 - Fluência de Dados BD.md:774-776`; (sem comentário próprio do TEC).
>
> > [!question]- 03/11 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · CEBRASPE (Analista de Planejamento e Orçamento, MPO, 2024, #2876871) — PaaS: usuário gerencia aplicações e dados; provedor, o resto
> > No que se refere à computação em nuvem, julgue o item subsecutivo.
> >
> > No modelo PaaS (platform as a service), o usuário gerencia as aplicações e os dados, e o provedor gerencia os servidores, runtime, middleware, o armazenamento e networking.
> >
> > (Certo) <mark style="background:#affad1">Certo</mark>
> > (Errado) <mark style="background:rgba(163, 67, 31, 0.2)">Errado</mark>
> >
> > **Marquei:** 🟥 Errado · **Gabarito:** 🟩 Certo
> >
> > > [!success] ✅ Resposta — Certo
> > > O TEC não publicou comentário. A divisão do <mark style="background:#fff88f">PaaS</mark> é: o <span class="g-cond">usuário</span> fica com **aplicações e dados**; o <span class="g-cond">provedor</span> fica com runtime, middleware, SO, servidores, armazenamento e rede. O item é a descrição literal dessa divisão (e consistente com o comentário do #3052940: no PaaS o SO fica com o provedor). Marquei Errado por desconfiança de uma frase longa que estava certa.
> >
> > > [!info] 🔗 Na matéria
> > > Veja a entrada do #3052940, logo abaixo.
> > > **Fonte:** gabarito do TEC e comentário do #3052940; cofre `MATERIAS/P2 - Fluência de Dados BD.md:776`; (sem comentário próprio do TEC).
>
> > [!question]- 03/11 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · FGV (Auditor de Controle Externo, TCE-PA, 2024, #3052940) — IaaS: o cliente ainda instala VMs e SO
> > Uma empresa possui uma aplicação corporativa em software, onde seus funcionários executam projetos e trocam informações. A equipe de TI contratou um serviço de computação em nuvem e migrou esta aplicação de seu datacenter corporativo para aquele ambiente. Depois disso, a equipe deixou de se preocupar com os ativos e serviços de infraestrutura (servidores, switches, roteadores, energia, refrigeração, conexão com internet etc.). Entretanto, manteve a necessidade da instalação de máquinas virtuais, sistemas operacionais, customização do software, gerenciamento de permissões de usuários etc. Assinale a opção que apresenta o tipo de computação em nuvem contratado pela empresa.
> >
> > (A) <mark style="background:#affad1">IaaS (Infrastructure as a Service).</mark>
> > (B) DaaS (Datacenter as a Service).
> > (C) <mark style="background:rgba(163, 67, 31, 0.2)">PaaS (Platform as a Service).</mark>
> > (D) CaaS (Computer as a Service).
> > (E) SaaS (Software as a Service).
> >
> > **Marquei:** 🟥 C · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > A empresa largou o datacenter físico, mas <mark style="background:#fff88f">continua instalando VMs e sistemas operacionais</mark>: isso é **IaaS**. No PaaS o cliente "não instala nem gerencia máquinas virtuais ou sistemas operacionais", essas camadas ficam com o provedor. **(B)** DaaS é *Desktop as a Service*. **(D)** não é um dos três modelos clássicos. **(E)** no SaaS a aplicação já vem pronta.
> >
> > > [!example]- 🧩 Quadro
> > > | | Usuário administra | Provedor administra |
> > > | --- | --- | --- |
> > > | **IaaS** | VMs, SO, middleware, aplicações, segurança e acessos | hardware, rede, virtualização (*hypervisor*) |
> > > | **PaaS** | **aplicações e dados** | runtime, middleware, SO, servidores, armazenamento, rede |
> > > | **SaaS** | só usa (e configura) a aplicação | tudo, inclusive a aplicação |
> >
> > > [!tip] 💡 Macete
> > > Pergunte: **"quem instala o sistema operacional?"** Se é o cliente, é **IaaS**. Se o SO já vem pronto e o cliente só coloca o código, é **PaaS**.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- Cloud Computing (Computação em Nuvem)]] (`MATERIAS/P2 - Fluência de Dados BD.md:774-776`) — a nota tem as definições de IaaS, PaaS e SaaS e duas imagens da divisão de responsabilidades (`Pasted image 20260902140859` e `…140845`); não confirmei o que as imagens mostram. Não grifei.
> > > **Fonte:** comentário do TEC (Schulze et al., *Computação em nuvem*, 2011); cofre `MATERIAS/P2 - Fluência de Dados BD.md:774-776`.
>
> > [!question]- 03/11 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · CEBRASPE (Analista Fazendário Municipal, Pref. Fortaleza, 2023, #2589540) — PaaS: o provedor cuida da infraestrutura, não o usuário
> > Julgue o item a seguir, relacionado a conceitos de nuvem computacional e suas tipologias.
> >
> > O modelo PaaS (Platform as a Service), que é um conjunto de serviços de nuvem que organiza um ambiente para o desenvolvimento de aplicativos, permite que novas soluções sejam desenvolvidas, sendo necessário apenas configurar os itens de infraestrutura.
> >
> > (Certo) <mark style="background:rgba(163, 67, 31, 0.2)">Certo</mark>
> > (Errado) <mark style="background:#affad1">Errado</mark>
> >
> > **Marquei:** 🟥 Certo · **Gabarito:** 🟩 Errado
> >
> > > [!success] ✅ Resposta — Errado
> > > O TEC não publicou comentário. No <mark style="background:#fff88f">PaaS</mark> o cliente <span class="g-cond">não configura infraestrutura</span>: servidores, SO e rede ficam com o provedor, e o cliente se concentra em **aplicação e dados**. "Configurar os itens de infraestrutura" é o IaaS. A palavra <span class="g-cond">"apenas"</span> também denuncia o item, porque esconde que a infraestrutura nem é do cliente.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > O começo do item está certo (PaaS = ambiente para desenvolver aplicativos) e dá confiança para engolir a segunda metade, que é a troca com o IaaS.
> >
> > > [!info] 🔗 Na matéria
> > > Veja a entrada do #3052940 (quadro IaaS × PaaS × SaaS) e [[P2 - Fluência de Dados BD#- Cloud Computing (Computação em Nuvem)]] (`MATERIAS/P2 - Fluência de Dados BD.md:776`).
> > > **Fonte:** deduzido do comentário do #3052940 e do cofre `MATERIAS/P2 - Fluência de Dados BD.md:776`; (sem comentário próprio do TEC).

### 01/11

> [!calendar]- 📅 01/11/2026 (1 dúvida · clique para expandir)
> > [!question]- 01/11 · Fluência de Dados [BD] · Treino de ETL, transformação (estilo FCC, item ilustrativo, sem lastro de prova) — pivotamento é linhas em colunas; derretimento é o inverso
> > Sobre as operações de transformação no ETL:
> >
> > (A) A junção cria novos valores por regra de negócio, a partir de valores já existentes.
> > (B) A derivação une registros de fontes diferentes por um campo-chave.
> > (C) <mark style="background:rgba(163, 67, 31, 0.2)">O pivotamento transforma colunas em linhas.</mark>
> > (D) <mark style="background:#affad1">O derretimento é o inverso do pivotamento e transforma colunas em linhas.</mark>
> > (E) A agregação (GROUP BY) não admite função de contagem.
> >
> > **Marquei:** 🟥 C (com certeza `!`, ilusão de saber) · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > <mark style="background:#fff88f">Pivotamento</mark> vira **linhas em colunas** (tabela dinâmica); o <mark style="background:#fff88f">derretimento</mark> faz o caminho de volta, **colunas em linhas**. A C e a D descrevem o mesmo movimento (colunas → linhas), e só o derretimento tem esse nome. **(A)** e **(B)** trocam junção (une por chave) e derivação (calcula valor novo). **(E)** erra: a agregação aceita soma, média, contagem, máximo e mínimo.
> >
> > > [!example]- 🧩 Quadro
> > > | Operação | O que faz |
> > > | --- | --- |
> > > | Pivotamento | linhas → colunas |
> > > | **Derretimento** | colunas → linhas |
> > > | Junção | une tabelas por chave |
> > > | Derivação | aplica regra de negócio e gera valor novo |
> > > | Agregação (GROUP BY) | agrupa; soma, média, contagem, máximo, mínimo |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A banca troca o **nome** da operação, não o efeito: a descrição "colunas em linhas" é verdadeira, mas pertence ao derretimento. Erro com certeza: releia a tabela da nota antes de refazer.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#Transformação]] (`MATERIAS/P2 - Fluência de Dados BD.md:923` e `:924`) · grifado em vermelho
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados BD.md:921-925`; agregação: [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q19]]

### 22/10

> [!calendar]- 📅 22/10/2026 (5 dúvidas · clique para expandir)
> > [!question]- 22/10 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · FGV (Auditor Fiscal Tributário, Pref. Cuiabá, 2024) — Fases do projeto de banco de dados: lógico × físico
> > Um projeto de banco de dados é composto de várias etapas (também chamadas de projetos ou subprojetos), como o projeto de esquema de banco de dados, o projeto dos programas que acessam e atualizam os dados e o projeto de segurança para controlar o acesso aos dados. Com relação ao projeto de banco de dados, considere as afirmações abaixo:
> >
> > I. A fase inicial do projeto é especificar as necessidades de dados dos prováveis usuários do sistema, através de descrições textuais e gráficas.
> > II. O projeto conceitual traduz as necessidades dos usuários para um esquema conceitual, como por exemplo o modelo entidade-relacionamento. Bem como, nesta fase, é elaborado uma especificação das necessidades funcionais (os usuários descrevem os tipos de operações que serão realizadas sobre os dados).
> > III. O projeto lógico mapeia o esquema conceitual de alto nível para um modelo físico do sistema de banco de dados, como definição de tabela e seus relacionamentos.
> > IV. Na fase do projeto físico, o projetista especifica os recursos físicos do esquema resultante do modelo lógico. Esses recursos incluem a forma de organização do arquivo e as estruturas de armazenamento internas.
> >
> > Está correto o que se afirma em
> >
> > (A) I, apenas.
> > (B) I e II, apenas.
> > (C) I e III, apenas.
> > (D) <mark style="background:#affad1">I, II e IV apenas.</mark>
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">I, II, III, IV.</mark>
> >
> > **Marquei:** 🟥 E · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > **III** é a única errada: o projeto lógico mapeia o esquema conceitual para um <mark style="background:#fff88f">modelo lógico</mark> (no relacional: tabelas, chaves, domínios), e só o **projeto físico** lida com recursos físicos (SGBD, armazenamento, índices). **I** (levantamento de requisitos), **II** (conceitual, com MER) e **IV** (físico: organização de arquivo e estruturas internas) estão certas.
> >
> > > [!example]- 🧩 Quadro
> > > | Fase | O que produz | Pergunta-chave |
> > > | --- | --- | --- |
> > > | Requisitos | Necessidades dos usuários, em texto e diagramas | O que o usuário precisa? |
> > > | Conceitual | Esquema de alto nível (MER), sem detalhe de implementação | Quais entidades e relacionamentos? |
> > > | **Lógico** | Esquema no modelo de dados escolhido (tabelas, chaves); <span class="g-cond">ainda sem SGBD obrigatório</span> | Como fica no modelo relacional? |
> > > | **Físico** | Escolha do SGBD, armazenamento, acesso, desempenho | Como fica no disco? |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A banca troca **físico** por **lógico** no destino do mapeamento (item III). Tabela e relacionamento são lógicos; arquivo e estrutura de armazenamento são físicos.
> >
> > > [!tip] 💡 Macete
> > > Conceitual = **O quê** (MER) · Lógico = **Como no modelo** (tabelas) · Físico = **Como no disco** (SGBD, índices).
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#modelagem de um banco de dados]] — **já estava no cofre** (as 4 fases, linhas 426–432, com o "ainda não existe a obrigatoriedade de definição de um SGBD específico" do projeto lógico). Nada a grifar agora. Heading de índice: [[P2 - Fluência de Dados BD#- Conceitos e Fases de Projeto e Modelagem de Dados]] (sem corpo).
> > > **Fonte:** TEC #3195677 · comentário do TEC (Elmasri/Navathe, Heuser, Date) · cofre `MATERIAS/P2 - Fluência de Dados BD.md:428`
>
> > [!question]- 22/10 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · FGV (Auditor de Contas Públicas, CGE-PB, 2024) — Transações: o que evita dirty read
> > Na operação normal de um banco de dados relacional, as transações que alteram dados podem incluir os comandos commit e rollback.
> >
> > O mecanismo usualmente utilizado nos gerenciadores de bancos de dados para evitar o dirty read, enquanto a transação não for encerrada, é conhecido como:
> >
> > (A) Trigger;
> > (B) Shared lock;
> > (C) <mark style="background:#affad1">Exclusive lock;</mark>
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">Two-phase commit;</mark>
> > (E) Three-phase commit.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > <mark style="background:#fff88f">Exclusive lock</mark> (bloqueio de escrita): enquanto T1 altera o dado e não dá commit/rollback, nenhuma outra transação lê nem escreve nele. Sem ele, T2 leria dado <span class="g-cond">não confirmado</span> que T1 pode reverter (leitura suja).
> > >
> > > **(D)** 2PC e **(E)** 3PC são protocolos de **efetivação em sistemas distribuídos** (atomicidade: ou todos confirmam, ou todos cancelam), não de bloqueio. **(B)** shared lock permite que outros leiam, então não impede dirty read; está mais ligado à leitura não repetitiva. **(A)** trigger é gatilho por evento, sem relação com concorrência.
> >
> > > [!example]- 🧩 Quadro
> > > | Anomalia | Ocorre em | Quem previne |
> > > | --- | --- | --- |
> > > | Leitura suja | READ UNCOMMITTED | Bloqueio **exclusivo** (T2 não lê o que T1 alterou sem confirmar) |
> > > | Leitura não repetitiva | READ UNCOMMITTED e READ COMMITTED | Bloqueio **compartilhado** mantido |
> > > | Fantasmas | READ UNCOMMITTED, READ COMMITTED e REPEATABLE READ | Isolamento mais forte |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > "Commit" aparece no enunciado e atrai **two-phase commit**. Mas 2PC trata de confirmar transação **distribuída**, e a pergunta é de **isolamento** (concorrência). Commit no nome ≠ controle de concorrência.
> >
> > > [!tip] 💡 Macete
> > > Isolamento (o "I" do ACID) = **locks**. Atomicidade em vários bancos = **2PC/3PC**.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#Banco de dados relacional; modelo entidade-relacionamento; normalização]] — o comentário das alternativas A–E (trigger, shared, exclusive, 2PC, 3PC) **já estava no cofre**, nas linhas 452–456, dentro dessa seção (fora do heading próprio [[P2 - Fluência de Dados BD#- Transações (Locks, ACID, etc.)]], que está sem corpo). Os níveis de isolamento × anomalias do quadro vieram só do comentário do TEC.
> > > **Fonte:** TEC #2792738 · comentário do TEC · cofre `MATERIAS/P2 - Fluência de Dados BD.md:452`
>
> > [!question]- 22/10 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · CEBRASPE (Analista de TI, TCE-AC, 2024) — Banco de dados federado
> > (C/E) Em um banco de dados federado, cada banco de dados mantém sua estrutura e gerenciamento próprios, enquanto a federação permite que os bancos sejam acessados e consultados de maneira centralizada.
> >
> > **Marquei:** 🟥 Errado · **Gabarito:** 🟩 Certo
> >
> > > [!success] ✅ Resposta — Certo
> > > No SGBD federado cada sistema membro é <mark style="background:#fff88f">autônomo</mark> (esquema, armazenamento e DBA próprios), e uma camada de integração (middleware) com <span class="g-comp">esquema global</span> permite consultar tudo de forma unificada. A autonomia é **local**; o acesso é **integrado**.
> >
> > > [!example]- 🧩 Quadro
> > > | | Federado | Multibanco de dados |
> > > | --- | --- | --- |
> > > | Autonomia local | Alta | Completa |
> > > | Esquema global | **Existe** (visão compartilhada pelas aplicações) | **Não existe** (construído conforme a aplicação) |
> > > | Acesso | Unificado, via middleware | Cada base pelo seu esquema |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > O item mistura duas ideias que parecem opostas (autonomia × acesso centralizado) e ambas são verdadeiras no federado. "Sem esquema global" é do **multibanco**, não do federado.
> >
> > > [!info] 🔗 Na matéria
> > > **Não está no cofre** (busquei "federado" em `P2 - Fluência de Dados BD.md` e não achei). Heading onde caberia: [[P2 - Fluência de Dados BD#- Outros Tipos e Modelos de Bancos de Dados]] (sem corpo). Conteúdo veio só do comentário do TEC (Elmasri/Navathe, 6ª ed.).
> > > **Fonte:** TEC #3076413 · comentário do TEC
>
> > [!question]- 22/10 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · CEBRASPE (Analista de TI, TCE-AC, 2024) — NoSQL chave-valor: limites de consulta entre armazenamentos
> > (C/E) Os armazenamentos de pares chave-valor são os menos adequados para uso em sistemas que precisam consultar dados em diferentes armazenamentos de pares chave-valor.
> >
> > **Marquei:** 🟥 Errado · **Gabarito:** 🟩 Certo
> >
> > > [!success] ✅ Resposta — Certo
> > > Chave-valor recupera dado <mark style="background:#fff88f">só pela chave exata</mark>: não tem linguagem de consulta padrão, junção nem filtro por atributo interno, e cada tecnologia usa comandos próprios. Consultar vários armazenamentos exige lógica na aplicação, então é o tipo **menos adequado** para esse cenário (relacionais ou colunares servem melhor).
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Frase na forma "menos adequados" sobre um modelo conhecido por velocidade e escala. O item está certo porque a força do modelo (acesso simples pela chave) é também o limite para consultas ricas ou cruzadas.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#NoSQL]] — **já estava no cofre**: tabela "Chave/Valor: cache, sessões, alta velocidade" e o comentário dessa mesma afirmativa (linhas 490–492). Nada a grifar agora.
> > > **Fonte:** TEC #3076438 · comentário do TEC (cita Aerospike e dev.to) · cofre `MATERIAS/P2 - Fluência de Dados BD.md:490`
> >
> > **Prova anterior (17/12 · 28 provas absorvidas):** 🔶 Mesmo tópico, outro ângulo — FGV 2023 RFB Analista (Gerais) Q68 (gab. B, oficial) cobrou o mesmo modelo NoSQL Key-Value (velocidade e ausência de esquema) · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q68]]
>
> > [!question]- 22/10 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · FGV (Analista de Políticas Públicas, SEPLAG Niterói, 2024) — Recuperação: paginação de sombra
> > No contexto de recuperação de transações em banco de dados, a paginação de sombra é a técnica que mantém as informações originais modificadas por uma transação que foi cancelada.
> >
> > Assinale a opção que corresponde a um aspecto da paginação de sombra.
> >
> > (A) Exige o uso de um log em um ambiente monousuário.
> > (B) <mark style="background:#affad1">Durante a execução da transação, o diretório de sombra nunca é modificado.</mark>
> > (C) Como a recuperação envolve desfazer e refazer itens de dados, pode ser classificada como UNDO/REDO.
> > (D) Para fins de recuperação, considera a base de dados formada por uma série de páginas de disco de tamanho variável.
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">O diretório de sombra nunca é mantido na memória principal.</mark>
> >
> > **Marquei:** 🟥 E · **Gabarito:** 🟩 B
> > **Obs.:** o cabeçalho do comentário do TEC diz "Gabarito: LETRA A", mas o JSON marca B como correta e o corpo do comentário também (A é "ERRADA"). Registrei B.
> >
> > > [!success] ✅ Resposta — B
> > > Ao iniciar a transação, o diretório ativo é copiado para um <mark style="background:#fff88f">diretório de sombra</mark>, gravado em disco e <span class="g-cond">não modificado</span> durante a transação. As páginas alteradas vão para blocos novos e só o diretório ativo é atualizado. Se falhar, basta descartar o ativo e voltar ao de sombra.
> > >
> > > **(A)** em ambiente <span class="g-cond">monousuário</span> a técnica **não exige** log (em multiusuário, sim, com checkpoints). **(C)** é **NO-UNDO/NO-REDO**: não desfaz nem refaz. **(D)** páginas de tamanho <span class="g-num">fixo</span>, não variável. **(E)** o diretório de sombra **pode** ficar na memória principal se não for muito grande.
> >
> > > [!example]- 🧩 Quadro
> > > | Alternativa | Afirma | Realidade |
> > > | --- | --- | --- |
> > > | A | Exige log em monousuário | Não exige; multiusuário sim |
> > > | C | UNDO/REDO | **NO-UNDO/NO-REDO** |
> > > | D | Páginas de tamanho variável | Tamanho **fixo** |
> > > | E | Diretório de sombra nunca na memória | Pode ficar na memória, se couber |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > B e E usam "**nunca**", e só B é certa: o diretório de sombra nunca muda, mas pode ficar na memória "se não for muito grande". O livro diz o segundo no condicional, então "nunca" ali é a troca. A ("exige") e D ("variável") também invertem um detalhe.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#RECUPERAÇÃO DE DADOS]] — o cofre só traz a definição geral (cópia "sombra" antes da modificação, evita logs complexos). **Faltam** diretório ativo × de sombra, NO-UNDO/NO-REDO, páginas de tamanho fixo e a condição do log em multiusuário; vieram do comentário do TEC (Navathe, p. 552–553).
> > > **Fonte:** TEC #3176031 · comentário do TEC · cofre `MATERIAS/P2 - Fluência de Dados BD.md:420`

## 📎 Anotações antigas (por banca)

*(Anotações de antes do formato atual, guardadas sem edição. As entradas novas vão em 💭 Dúvidas respondidas.)*

> [!note]- CEBRASPE
> - Para ser uma entidade **associativa** precisaria ser um <mark style="background:rgba(5, 117, 197, 0.2)">relacionamento muitos para muitos</mark>;
> Relacionamentos:
> 1:1 (Fusão de tabelas);
> 1:N ( Criação de mais uma coluna do lado N com a chave estrangeira do lado 1);
> N:N ( Criação de mais uma tabela chamada de ''entidade associativa a qual herda a chave primária das outras duas tabelas).
>
> - A **modelagem do tipo relacional** organiza os dados em forma de **tabelas**, **com linhas e colunas**, e utiliza os elementos de medidas e dimensões.
> - Logo, no modelo relacional de dados todas as relações necessitam de uma chave primária formada por uma ou mais ~~tuplas~~ <mark style="background:#fff88f">colunas</mark> que identificam um único registro <mark style="background:rgba(74, 82, 199, 0.2)">/ linha/ tupla.</mark>
> <mark style="background:rgba(5, 117, 197, 0.2)">- Tuplas = linhas = registros = instâncias;</mark>
> <mark style="background:rgba(5, 117, 197, 0.2)">- Colunas = Campos = Atributos = Domínios = Cabeçalhos;</mark>
> <mark style="background:rgba(5, 117, 197, 0.2)">- Tabelas = Relações = Entidades.</mark>
>
> - **ITEM CERTO**. Em questões de concurso, especialmente aquelas que abordam conceitos teóricos de normalização, o foco está no entendimento **canônico** das formas normais. Nesse contexto, a 5FN é considerada a forma normal que elimina todas as anomalias **passíveis de serem resolvidas por projeções**.
