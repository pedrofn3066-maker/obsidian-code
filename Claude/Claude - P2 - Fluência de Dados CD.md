---
materia: P2 - Fluência de Dados CD
tipo: gemini-resumos
tags:
---

# 🤖 Resumos Claude: [[P2 - Fluência de Dados CD]]

## 💭 Dúvidas respondidas

### 24/12

> [!question]- 24/12/2026 · P2 - Fluência de Dados CD · agente baseado em modelo guarda estado interno; o reativo, não (análise enxuta do lote P2 da /slot S5)
> **Explicação do Tutor:**
> Reativo: só a percepção atual, ==sem memória nem modelo interno==.
> Baseado em modelo: ==guarda estados passados e atuais==.
> Pista do caso: não vê tudo de uma vez, então precisa lembrar.
> Objetivo busca a meta; utilidade compara por uma função; aprendizado melhora com a experiência.
>
> > [!example]- 📊 Quadro de Confronto
> > | Agente | Como decide |
> > | --- | --- |
> > | Reativo | percepção atual, sem memória |
> > | Baseado em modelo | estado interno, passado e atual |
> > | Baseado em objetivo | aproxima-se de uma meta |
> > | Baseado em utilidade | maximiza uma função |
> > | De aprendizado | melhora com a experiência |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#Agentes de IA]] — `MATERIAS/P2 - Fluência de Dados CD.md:1508-1509` · PDF (Estratégia RFB, IA, p. 142)

> [!question]- 24/12/2026 · P2 - Fluência de Dados CD · o que separa IA fraca de forte é escopo e consciência, não hardware (análise enxuta do lote P2 da /slot S5)
> **Explicação do Tutor:**
> IA fraca = tarefa específica, ==sem compreensão ou consciência==. É a que existe hoje, inclusive o ChatGPT.
> IA forte = raciocínio geral e autoconsciência, ainda teórica.
> O critério é ==escopo e cognição==, nunca hardware ou infraestrutura.
> Em alternativa com pois, confira a justificativa separada da conclusão.
>
> > [!example]- 📊 Quadro de Confronto
> > | | IA fraca | IA forte |
> > | --- | --- | --- |
> > | Escopo | tarefa específica | qualquer tarefa cognitiva |
> > | Consciência | não tem | teria |
> > | Existe hoje? | sim | não |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#Conceitos Iniciais e Gerais de IA]] — `MATERIAS/P2 - Fluência de Dados CD.md:1411-1414` · PDF (Estratégia RFB, IA, p. 124)

### 13/12

> [!question]- 13/12/2026 · P2 - Fluência de Dados CD · estratificado preserva a proporção das classes (análise enxuta do lote SM2 da /simulado)
> **Explicação do Tutor:**
> ==Holdout== = uma divisão p/(1−p). ==K-fold== = k dobras disjuntas, cada uma valida uma vez. ==Estratificado== = cada dobra com a mesma proporção de classes. ==Bootstrap== = sorteio com reposição.
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#Avaliação de modelos: holdout, K-Fold, acurácia, matriz de confusão e MSE]] — `MATERIAS/P2 - Fluência de Dados CD.md:1191` (a nota não traz a versão estratificada) · TEC 102398442 Q20 (FGV DATAPREV 2024, adaptada)

### 06/12

> [!question]- 06/12/2026 · P2 - Fluência de Dados CD · Naive Bayes calcula P(atributo|classe) para cada atributo isoladamente (independência condicional) e escolhe a classe mais provável (análise enxuta do lote R4 da /revisao)
> **Explicação do Tutor:**
> ==Naive Bayes== = Teorema de Bayes com ==independência condicional== entre os atributos dada a classe. É por ser "ingênuo" que o passo 3 calcula `P(atributo | categoria)` para **cada atributo separadamente**, sem interligar os atributos entre si. ==Random Forest== usa várias árvores de decisão votando — não calcula prioris nem probabilidades condicionais de atributos.
>
> > [!example]- 📊 Quadro de Confronto
> > | Algoritmo | Como decide |
> > | --- | --- |
> > | **Naive Bayes** | Probabilidade a priori da classe × P(cada atributo \| classe), assumindo independência condicional |
> > | **Random Forest** | Conjunto de árvores de decisão (votação/média), sem Teorema de Bayes |
> > | **Regressão Logística** | Função sigmoide (curva logística) sobre combinação linear dos atributos |
> > | **K-Means** | Agrupamento não supervisionado por centróides (distância) |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#Algoritmos de classificação: KNN, SVM, Naive Bayes e redes neurais]] — MATERIAS/P2 - Fluência de Dados CD.md:606, 619-623 · FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q71

### 04/12

> [!question]- 04/12/2026 · P2 - Fluência de Dados CD · associação descobre relações frequentes, não prevê resultado (análise enxuta do lote P4 da /slot S5)
> **Explicação do Tutor:**
> Leia a alternativa até o fim: ==associação descobre o que anda junto== e é não supervisionada; quem prevê é classificação ou regressão. Grupo por semelhança, sem rótulo, é ==clusterização==.
>
> > [!example]- 📊 Quadro de Confronto
> > | Técnica | Faz | Não faz |
> > | --- | --- | --- |
> > | Associação | relações frequentes entre itens | prever o resultado de um caso |
> > | Clusterização | grupos por similaridade, sem rótulo | usar categorias prévias |
> > | Classificação | atribuir classe com rótulo | agrupar sem categorias |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#Regras de Associação: Apriori e FP-Growth]] — `MATERIAS/P2 - Fluência de Dados CD.md:697` e `:565` · Questoes/Cadernos 108835908:Q146 (FCC MPE-PI 2025)

> [!question]- 04/12/2026 · P2 - Fluência de Dados CD · transformação vem antes da mineração; quatro primeiras fases = pré-processamento (análise enxuta do lote P4 da /slot S5)
> **Explicação do Tutor:**
> No KDD, ==prepara antes, minera depois==: seleção, limpeza, enriquecimento e transformação são o pré-processamento; só então a mineração acha padrões, e o relatório fecha.
>
> > [!example]- 📊 Quadro de Confronto
> > | Navathe (6) | Estratégia (5) |
> > | --- | --- |
> > | seleção | seleção |
> > | limpeza + enriquecimento | pré-processamento |
> > | transformação | transformação |
> > | mineração | mineração |
> > | relatório e exibição | interpretação/avaliação |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#Data Mining: fases do KDD (Knowledge Discovery in Databases)]] — `MATERIAS/P2 - Fluência de Dados CD.md:321-328` e `:352`

### 01/12

> [!question]- 01/12/2026 · P2 - Fluência de Dados CD · engenheiro faz a infraestrutura; modelos preditivos são do cientista (análise enxuta do lote P3 da /slot S5)
> **Explicação do Tutor:**
> ==Engenheiro de dados== = infraestrutura: pipelines, integração, armazenamento, disponibilização. ==Cientista de dados== = modelos preditivos e ML. Se a alternativa fala em prever ou treinar algoritmo, não é o engenheiro.
>
> > [!example]- 📊 Quadro de Confronto
> > | Papel | Faz |
> > | --- | --- |
> > | Engenheiro de dados | pipelines, integração, armazenamento, disponibilização |
> > | Cientista de dados | modelos estatísticos preditivos, machine learning |
> > | Analista de BI | painéis e visualização |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#Engenheiro de dados × cientista de dados]] — MATERIAS/P2 - Fluência de Dados CD.md:225 e :232 · FCC 2026 SEFAZ-CE Q68

### 27/11

> [!question]- 27/11/2026 · P2 - Fluência de Dados CD · número contínuo é regressão, não classificação (análise enxuta do lote P7 da /slot S5)
> **Explicação do Tutor:**
> Olhe a saída: ==número== → regressão, ==categoria== → classificação, ==grupos sem rótulo== → clusterização. Regressão e classificação são supervisionadas. Clusterização é não supervisionada.
>
> > [!example]- 📊 Quadro de Confronto
> > | Problema | Saída |
> > | --- | --- |
> > | Classificação | Categoria |
> > | Regressão | Número contínuo |
> > | Clusterização | Grupos sem rótulo |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#Aprendizado de máquina: tipos de aprendizado e tipos de problema]] — MATERIAS/P2 - Fluência de Dados CD.md:564

### 24/11

> [!question]- 24/11/2026 · P2 - Fluência de Dados CD · Data Mesh é descentralizado por domínios, não subconjunto do DW (análise enxuta do lote P4 da /slot S5)
> **Explicação do Tutor:**
> ==Data Mesh== = malha de ==domínios de negócio==, cada um dono dos seus ==produtos de dados==, governança ==federada==.
> ==Data Mart== = pedaço do DW para um setor (KPIs). Não confundir "por setor" (Mart) com "por domínio" (Mesh): o Mart depende do DW central; o Mesh não tem centro.
>
> > [!example]- 📊 Quadro de Confronto
> > | Repositório | Arquitetura | Governança |
> > | --- | --- | --- |
> > | Data Warehouse | centralizada e estruturada | centralizada e rígida |
> > | Data Mart | subconjunto especializado do DW | local, sob as diretrizes do DW |
> > | Data Lake | centralizada, dados brutos | inicialmente flexível |
> > | Data Mesh | descentralizada por domínios | federada |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#Data Lakehouse e Data Mesh]] — P2 - Fluência de Dados CD:1212 e 1216 (tabela DW × Data Mart × Data Lake × Data Mesh)

> [!question]- 24/11/2026 · P2 - Fluência de Dados CD · DW é schema-on-write; Data Lake é schema-on-read (análise enxuta do lote P5 da /slot S5)
> **Explicação do Tutor:**
> ==DW== = ==schema-on-write==: modela antes de guardar (ETL). ==Data Lake== = ==schema-on-read==: guarda bruto, estrutura ao ler (ELT).
> ==Lakehouse== = todos os tipos de dado do lake + ==ACID== e governança do DW. Macete: Warehouse = Write.
>
> > [!example]- 📊 Quadro de Confronto
> > | | DW | Data Lake | Lakehouse |
> > | --- | --- | --- | --- |
> > | Esquema | na escrita (write) | na leitura (read) | na leitura ou na escrita |
> > | Tipos de dado | estruturados | todos | todos |
> > | ACID | sim | não | sim |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#Data Lake]] — P2 - Fluência de Dados CD:1165 e tabela DW × Lake × Lakehouse (1199-1207)

### 18/11

> [!question]- 18/11/2026 · P2 - Fluência de Dados CD · Data Warehouse é repositório, não ferramenta de dashboard (análise enxuta do lote R1 da /revisao S1)
> **Explicação do Tutor:**
> ==Ferramenta de BI== (Power BI, Tableau, Qlik Sense, Excel avançado) monta o painel. ==DW e Data Lake== guardam o dado; ==ETL== o transporta; ==OLAP== o analisa em cubo. Na prova, a FCC põe um componente na lista de ferramentas.
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#- Ferramentas de BI e Visualização de Dados]] — P2 - Fluência de Dados CD.md:992 e :1267

### 17/11

> [!question]- 17/11/2026 · P2 - Fluência de Dados CD · ferramenta de BI (QlikView) ≠ componente técnico (OLAP) (análise enxuta do lote P1 da /slot S5)
> **Explicação do Tutor:**
> Quando o comando pede ==ferramenta== de BI, a resposta é um produto (Power BI, Tableau, QlikView, Qlik Sense). OLAP, DW, Data Lake e ETL são ==componentes== da arquitetura, nunca a ferramenta.
>
> > [!example]- 📊 Quadro de Confronto
> > | Item | É |
> > | --- | --- |
> > | Power BI, Tableau, QlikView, Qlik Sense | ferramenta de BI |
> > | OLAP | componente/técnica de análise |
> > | Data Warehouse, Data Lake | repositório |
> > | ETL | processo de integração |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#- Ferramentas de BI e Visualização de Dados]] — `MATERIAS/P2 - Fluência de Dados CD.md:1267` e ponte em `:1273`; `:1184` (DW e Data Lake são repositórios)

> [!question]- 17/11/2026 · P2 - Fluência de Dados CD · steward gerencia metadados e glossário, dentro do negócio (análise enxuta do lote P1 da /slot S5)
> **Explicação do Tutor:**
> O ==data steward== mora na ==área de negócios== e responde pelos dados: metadados de negócio, Glossário de Negócios, regras e qualidade. Não é externo, não faz pipeline (engenheiro) nem modelo de ML (cientista).
>
> > [!example]- 📊 Quadro de Confronto
> > | Papel | Faz |
> > | --- | --- |
> > | Gestor de dados (steward) | metadados, glossário, regras, qualidade |
> > | Engenheiro de dados | pipelines e integração |
> > | Cientista de dados | modelos preditivos e ML |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#Gestor de Dados (Data Steward)]] — `MATERIAS/P2 - Fluência de Dados CD.md:203-221` e `:189`

> [!question]- 17/11/2026 · P2 - Fluência de Dados CD · questionar criticamente fontes e dados = data literacy (análise enxuta do lote P1 da /slot S5)
> **Explicação do Tutor:**
> Enunciado com ==avaliar criticamente== fontes, método e neutralidade = ==alfabetização de dados==. Quality by design é qualidade desde o projeto; data profiling é examinar o conteúdo da base.
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#Alfabetização de dados (data literacy)]] — `MATERIAS/P2 - Fluência de Dados CD.md:236-238`

> [!question]- 17/11/2026 · P2 - Fluência de Dados CD · data stewards atuam dentro da área de negócios (análise enxuta do lote P1 da /slot S5)
> **Explicação do Tutor:**
> Data steward = ==gente do negócio== que responde pelos dados, não consultor externo. Governança: responsabilidade ==compartilhada TI + negócio==; ela supervisiona, não executa ETL; ética vale para todo o ciclo de vida.
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#4 Governança de Dados: papéis, políticas, accountability, stewardship e alinhamento estratégico.]] — `MATERIAS/P2 - Fluência de Dados CD.md:186` e `:189`

> [!question]- 17/11/2026 · P2 - Fluência de Dados CD · dashboard interativo = Power BI, não OLTP (análise enxuta do lote P1 da /slot S5)
> **Explicação do Tutor:**
> No fluxo de BI, ==OLTP== é a fonte (transações), ==DW/Data Lake== guardam e a ==ferramenta== (Power BI, Tableau, Qlik) faz o dashboard. "Tempo real" no enunciado não transforma OLTP em ferramenta de BI.
>
> > [!example]- 📊 Quadro de Confronto
> > | Pede | Resposta |
> > | --- | --- |
> > | ferramenta / dashboard | Power BI, Tableau, Qlik |
> > | registrar transação | OLTP |
> > | guardar dado analítico | DW, Data Lake |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#- Ferramentas de BI e Visualização de Dados]] — `MATERIAS/P2 - Fluência de Dados CD.md:1267`; `:985-998` (fontes OLTP → ETL → DW → ferramentas)

> [!question]- 17/11/2026 · P2 - Fluência de Dados CD · XSLT estiliza o XML; XSD valida (análise enxuta do lote P2 da /slot S5)
> **Explicação do Tutor:**
> No XML, ==XSD valida== (estrutura e valores, ex.: pattern) e ==XSLT estiliza e transforma==. Não trocar as duas siglas.
>
> > [!example]- 📊 Quadro de Confronto
> > | Sigla | Faz |
> > | --- | --- |
> > | XSD (XML Schema) | valida estrutura e valores |
> > | XSLT | estiliza e transforma o XML |
> > | CSS | estiliza página web |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#XML]] — `MATERIAS/P2 - Fluência de Dados CD.md:437` e `:464-465`

> [!question]- 17/11/2026 · P2 - Fluência de Dados CD · princípio Apriori: superconjunto de infrequente nunca é frequente (análise enxuta do lote P2 da /slot S5)
> **Explicação do Tutor:**
> Princípio Apriori: conjunto ==infrequente== → ==nenhum superconjunto== é frequente (poda). FP-Growth: ==sem candidatos==, FP-Tree, profundidade, ~2 leituras; Apriori: candidatos, largura, uma leitura por nível.
>
> > [!example]- 📊 Quadro de Confronto
> > | Critério | Apriori | FP-Growth |
> > | --- | --- | --- |
> > | Busca | largura | profundidade |
> > | Candidatos | gera | não gera |
> > | Leituras | uma por nível | normalmente duas |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#Regras de Associação: Apriori e FP-Growth]] — `MATERIAS/P2 - Fluência de Dados CD.md:704` e tabela `:706-713`

### 13/11

> [!question]- 13/11/2026 · P2 - Fluência de Dados CD · K-Means × KNN, ilusão de saber (P11 da /slot S5)
> **Explicação do Tutor:**
> Os dois têm "K" e falam de proximidade, mas fazem coisas opostas. ==K-Means== ==agrupa== sem rótulos (==não supervisionado==; K = número de grupos, definido antes). ==KNN== ==classifica== um caso novo pelos vizinhos rotulados (==supervisionado==; K = número de vizinhos). "Sem rótulos" + "agrupar" = K-Means.
>
> > [!example]- 📊 Quadro de Confronto
> > | | K-Means | KNN |
> > | --- | --- | --- |
> > | tipo | não supervisionado | supervisionado |
> > | faz | agrupa | classifica |
> > | K | nº de grupos | nº de vizinhos |
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#Clusterização: K-Means, DBSCAN e SOM]]

### 10/11

> [!question]- 10/11/2026 · P2 - Fluência de Dados CD · IA fraca é limite de escopo e cognição, não de infraestrutura proprietária
> **Pergunta:** erro da `/caderno` (lote CD15): aceitei "usa só infraestrutura proprietária do fabricante" como justificativa de IA fraca.
>
> **Explicação do Tutor:**
> A ==IA fraca== se define pelo ==limite do que faz==: ==tarefas específicas==, dentro de ==funções predefinidas==, sem cognição completa. Propriedade da infraestrutura ou fornecedor do modelo (ChatGPT) não mudam a classificação. Teste: a frase explica por que ela ==não generaliza==? Se não, é distrator.
>
> > [!example]- 📊 Quadro de Confronto
> > | Justificativa | Fala de | Classifica como fraca? |
> > | --- | --- | --- |
> > | tarefas específicas, escopo predefinido | capacidade | sim |
> > | infraestrutura proprietária | propriedade | não |
> > | usa ChatGPT | tecnologia usada | não |
>
> > [!info]- 🔗 Na matéria
> > **Onde está:** [[P2 - Fluência de Dados CD#Conceitos Iniciais e Gerais de IA]] (`MATERIAS/P2 - Fluência de Dados CD.md:838`) · grifado em vermelho
> > **Seus erros:** [[ERRO P2 - Fluência de Dados CD#10/11]]

> [!question]- 10/11/2026 · P2 - Fluência de Dados CD · Reincidência: IA estreita é escopo predefinido, não infraestrutura
> **Pergunta:** erro da `/caderno` (lote CD16, chute): marquei que a ANI é estreita "porque roda em infraestrutura proprietária".
>
> **Explicação do Tutor:**
> ==Estreita== é ==estreita no escopo==: só o ==conjunto de funções predefinidas==, sem desviar do programado. É o mesmo ponto do CD15, com o distrator agora como definição. A ANI também ==não evolui sozinha== até a AGI.
>
> > [!example]- 📊 Quadro de Confronto
> > | Tipo | O que define |
> > | --- | --- |
> > | IA fraca/estreita | tarefas específicas, funções predefinidas |
> > | IA forte/geral | cognição completa (não vem da estreita sozinha) |
> > | infraestrutura proprietária | nada: não classifica |
>
> > [!info]- 🔗 Na matéria
> > **Onde está:** [[P2 - Fluência de Dados CD#Conceitos Iniciais e Gerais de IA]] (`MATERIAS/P2 - Fluência de Dados CD.md:838`) · grifado em vermelho
> > **Seus erros:** [[ERRO P2 - Fluência de Dados CD#10/11]]

> [!question]- 10/11/2026 · P2 - Fluência de Dados CD · Random Forest é ensemble de árvores; independência condicional é Naive Bayes
> **Pergunta:** erro da `/caderno` (lote CD17): dei a descrição do Naive Bayes para o Random Forest (o inverso do erro de 07/10).
>
> **Explicação do Tutor:**
> ==Floresta== = ==muitas árvores==: o Random Forest é um ==ensemble de árvores de decisão==, supervisionado. ==Independência condicional== e ==probabilidade== são do ==Naive Bayes==. Amarre nome e selo: floresta → árvores; Bayes → probabilidade.
>
> > [!example]- 📊 Quadro de Confronto
> > | Algoritmo | Selo |
> > | --- | --- |
> > | Random Forest | várias árvores (ensemble) |
> > | Naive Bayes | probabilidade, independência condicional |
> > | SVM | hiperplano |
> > | KNN | vizinhos |
>
> > [!info]- 🔗 Na matéria
> > **Onde está:** [[P2 - Fluência de Dados CD#Algoritmos de classificação: KNN, SVM, Naive Bayes e redes neurais]] (`MATERIAS/P2 - Fluência de Dados CD.md:600, 634`) · grifado em vermelho
> > **Seus erros:** [[ERRO P2 - Fluência de Dados CD#10/11]]

> [!question]- 10/11/2026 · P2 - Fluência de Dados CD · BERT e RoBERTa também são LLMs (codificadores bidirecionais)
> **Pergunta:** erro da `/caderno` (lote CD17, chute): marquei F na lista "GPT, Llama, BERT e RoBERTa são LLMs".
>
> **Explicação do Tutor:**
> A lista da nota tem ==GPT==, ==Llama== e os ==codificadores bidirecionais BERT e RoBERTa==: todos são LLMs. O nome menos conhecido não torna a lista falsa. As palavras viram ==vetores== (embeddings), não números isolados.
>
> > [!example]- 📊 Quadro de Confronto
> > | Modelo | Tipo |
> > | --- | --- |
> > | GPT-3/GPT-4 | LLM (via ChatGPT) |
> > | Llama | LLM |
> > | BERT, RoBERTa | LLM, codificador bidirecional |
>
> > [!info]- 🔗 Na matéria
> > **Onde está:** [[P2 - Fluência de Dados CD#Processamento de Linguagem Natural e LLMs]] (`MATERIAS/P2 - Fluência de Dados CD.md:889`) · grifado em vermelho
> > **Seus erros:** [[ERRO P2 - Fluência de Dados CD#10/11]]

### 01/11

> [!question]- 01/11/2026 · P2 - Fluência de Dados CD · Regras de associação: suporte é simétrico, confiança não; FP-Growth não gera candidatos
> **Pergunta:** erro da `/absorver-caderno` (lote T7, chute): marquei que o FP-Growth gera candidatos como o Apriori.
>
> **Explicação do Tutor:**
> O ==suporte== conta quem tem X **e** Y, então vale igual nos dois sentidos. A ==confiança== divide só por quem tem o antecedente, e muda quando a regra se inverte. Quem ==gera candidatos== a cada nível é o Apriori; o ==FP-Growth não gera== (FP-Tree).
>
> > [!example]- 📊 Quadro de Confronto
> > | Medida | Denominador | Muda ao inverter a regra? |
> > | --- | --- | --- |
> > | Suporte | total de transações | não |
> > | Confiança | transações com o antecedente | sim |
>
> > [!info]- 🔗 Na matéria
> > **Onde está:** [[P2 - Fluência de Dados CD#Regras de Associação: Apriori e FP-Growth]] (`MATERIAS/P2 - Fluência de Dados CD.md:699`) · grifado em vermelho
> > **Seus erros:** [[ERRO P2 - Fluência de Dados CD#01/11]]

> [!question]- 01/11/2026 · P2 - Fluência de Dados CD · Discretização transforma contínuo em faixas; normalização só muda a escala
> **Pergunta:** erro da `/absorver-caderno` (lote T7, chute): marquei normalização para converter renda numérica em faixas.
>
> **Explicação do Tutor:**
> Se a saída são ==faixas== (categorias), é ==discretização==. A ==normalização== só reescala (Min-Max, Z-Score) e o atributo segue numérico. A palavra "numérico" no enunciado é a isca.
>
> > [!example]- 📊 Quadro de Confronto
> > | Operação | Entrada → saída |
> > | --- | --- |
> > | Discretização | contínuo → faixas |
> > | Normalização | contínuo → contínuo, em escala comum |
> > | Imputação | ausente → valor estimado |
> > | Agregação | muitos registros → um, por grupo |
>
> > [!info]- 🔗 Na matéria
> > **Onde está:** [[P2 - Fluência de Dados CD#Bloco B: Data mining, CSV, XML, JSON, CRISP-DM]] (`MATERIAS/P2 - Fluência de Dados CD.md:356`) · grifado em vermelho
> > **Seus erros:** [[ERRO P2 - Fluência de Dados CD#01/11]]
