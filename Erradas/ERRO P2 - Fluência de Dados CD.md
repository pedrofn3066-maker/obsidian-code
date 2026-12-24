---
materia: P2 - Fluência de Dados CD
tipo: caderno-de-erros
tags:
---
# 📉 Caderno de Erros: [[MATERIAS/P2 - Fluência de Dados CD]]

> [!info] Regra de Ouro
> Copie apenas o estritamente necessário. O objetivo não é reescrever a aula, é registrar a "pegadinha" da banca e a lacuna do seu conhecimento.

---

## 🎯 Mapeamento de Pontos Cegos
> [!example]- 🗺️ Mapa mental: Erros e chutes do S5 de 17/11 (Fluência de Dados e LGPD)
> ![[Mapa de erros - S5 (17-11).excalidraw]]

- **DAMA-DMBOK (governança e qualidade de dados): 6 erros em 29/09, todos de conteúdo.** Misturei itens da mesma família: categoria × dimensão (intrínseca/contextual/representacional/acessibilidade × acurácia/completude), MAR × MNAR, governança centralizada × compartilhada × colegiada, disponibilidade × performance, Integração × Dados Mestres, accuracy × consistency. Estudar por **quadro comparativo** e por pergunta-chave de cada item.
- **Machine Learning e Data Mining (07/10/2026, caderno C05): 9 erros, todos de conteúdo (nenhum padrão de comportamento).** (1) **Métodos de treino/teste:** troquei holdout, bootstrap e K-Fold nos dois sentidos (#3603549 e #1921415); no cofre só há holdout e K-Fold, **bootstrap, leave-one-out, estratificado e resubstituição faltam**. (2) **Overfitting = baixo viés + alta variância** (#3879019): a nota só tem treino × dados novos, **viés × variância falta**. (3) **Algoritmos que não estão no cofre:** árvore de decisão e MLP × "todos conectados" (#3258717), regressão logística multinomial × ordinal (#3975962), Random Forest × Naive Bayes (#2346889). (4) **Outliers e MSE:** GMM não está no cofre (#3235138); "menor MSE = melhor" só vale para o mesmo problema (#3195655). (5) **MAR × MNAR** (#3401316): a causa estar em outra variável observada é MAR.
- **IA fraca/estreita (10/11/2026, caderno C04 CD, CD15 e CD16): 2 erros seguidos no mesmo ponto.** Aceitei "infraestrutura proprietária" como justificativa e depois como definição de IA fraca. Padrão: tomo um critério vizinho (propriedade, fornecedor) pelo critério da classificação (capacidade, escopo). Teste: a frase explica por que a IA não generaliza?
- 

---

## 💭 Dúvidas respondidas

*(Dúvidas tiradas com `/tirar-duvida`, com a questão e o apontamento. Uma por callout, agrupadas por dia: o dia mais novo fica no topo e cada dia é um bloco recolhível.)*

### 24/12

> [!calendar]- 📅 24/12/2026 (2 dúvidas · clique para expandir)
> > [!question]- 24/12 00:34 · Fluência de Dados CD · Treino de agentes de IA pela /slot S5 (estilo FGV, item ilustrativo, sem lastro de prova) — agente baseado em modelo guarda estado interno; o reativo, não
> > Num recinto alfandegado, um robô de inspeção não enxerga todo o pátio de uma vez. Para decidir, ele mantém uma representação interna do ambiente, atualizada com os estados passados e o atual. Não compara alternativas por pontuação nem melhora com a experiência. Trata-se de agente
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">reativo simples.</mark>
> > (B) baseado em utilidade.
> > (C) <mark style="background:#affad1">baseado em modelo.</mark>
> > (D) de aprendizado.
> > (E) multiagente.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > O agente ==baseado em modelo== mantém um modelo interno, com estados passados e atuais, e por isso lida com ambiente <span class="g-cond">parcialmente observável</span>. **(A)** é o contrário: o reativo decide só pela percepção atual, por regras se–então, sem memória nem modelo interno.
> >
> > > [!example]- 🧩 Quadro
> > > | Agente | Como decide |
> > > | --- | --- |
> > > | Reativo | percepção atual, sem memória |
> > > | Baseado em modelo | estado interno, passado e atual |
> > > | Baseado em objetivo | aproxima-se de uma meta |
> > > | Baseado em utilidade | maximiza uma função |
> > > | De aprendizado | melhora com a experiência |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Não aprender com a experiência não torna o agente reativo: o que separa os dois é ter ou não estado interno.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Agentes de IA]]
> > > **Fonte:** `MATERIAS/P2 - Fluência de Dados CD.md:1508-1509` · PDF (Estratégia RFB, IA, p. 142)
>
> > [!question]- 24/12 00:34 · Fluência de Dados CD · Treino de IA fraca e IA forte pela /slot S5 (estilo FGV, item ilustrativo, sem lastro de prova) — o que separa IA fraca de forte é escopo e consciência, não hardware
> > Um órgão adota um assistente que redige textos e responde a perguntas com fluência. O gestor sustenta que se trata de IA forte. Diante desse cenário, assinale a afirmativa **correta**.
> >
> > (A) O gestor tem razão, pois a fluência em linguagem natural demonstra compreensão geral.
> > (B) <mark style="background:#affad1">O gestor se equivoca, pois o assistente simula inteligência em tarefas delimitadas, sem consciência.</mark>
> > (C) O gestor tem razão, pois a IA fraca se limita a regras fixas, sem uso de dados.
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">O gestor se equivoca, pois a IA forte exige apenas maior capacidade de *hardware*.</mark>
> > (E) O gestor se equivoca, pois a IA fraca é a que replica a consciência humana.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > O assistente é ==IA fraca==: faz tarefas delimitadas, <span class="g-cond">sem compreensão nem consciência</span>. **(D)** acerta que o gestor se equivoca, mas dá o motivo errado: a IA forte se define por raciocínio geral e autoconsciência, e não por mais *hardware*.
> >
> > > [!example]- 🧩 Quadro
> > > | | IA fraca | IA forte |
> > > | --- | --- | --- |
> > > | Escopo | tarefa específica | qualquer tarefa cognitiva |
> > > | Consciência | não tem | teria |
> > > | Existe hoje? | sim | não |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Conclusão certa com justificativa errada: leia o que vem depois do pois.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Conceitos Iniciais e Gerais de IA]]
> > > **Fonte:** `MATERIAS/P2 - Fluência de Dados CD.md:1411-1414` · PDF (Estratégia RFB, IA, p. 124)

### 13/12

> [!calendar]- 📅 13/12/2026 (1 dúvida · clique para expandir)
> > [!question]- 13/12 18:31 · Fluência de Dados CD · Treino de validação cruzada k-fold pela /simulado (estilo FGV, item ilustrativo, sem lastro de prova) — estratificado preserva a proporção das classes
> > Uma equipe de ciência de dados da Receita vai avaliar um modelo de classificação de contribuintes de alto risco usando validação cruzada com *k* conjuntos (*k-fold*). Uma característica desse método é que ele
> >
> > (A) <mark style="background:#affad1">em sua versão estratificada, mantém em cada subconjunto, mutuamente exclusivo, a proporção de exemplos de cada classe.</mark>
> > (B) divide os registros, uma única vez e ao acaso, em treino e teste nas proporções p e (1 − p).
> > (C) gera subconjuntos com interseção não vazia, usados a cada rodada ao mesmo tempo como treino e teste.
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">penaliza o conjunto de treino com *k* sorteios aleatórios para equilibrá-lo frente ao conjunto de teste.</mark>
> > (E) monta o conjunto de treino a partir de N sorteios com reposição sobre os dados originais.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > O k-fold divide os dados em ==k dobras mutuamente exclusivas==; em cada rodada, uma valida e as outras treinam. Na versão ==estratificada==, cada dobra mantém a <span class="g-cond">proporção de cada classe</span> da base inteira (útil em base desbalanceada, como contribuinte de alto risco). **(D)** não existe: o k-fold não "penaliza" nem sorteia o treino. **(B)** é o holdout; **(E)** é o bootstrap; **(C)** erra porque as dobras não se sobrepõem. Reincidência: você marcou D nesta mesma questão no TEC.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Distrator com jargão ("penaliza", "k sorteios") que soa técnico e não descreve método nenhum.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Avaliação de modelos: holdout, K-Fold, acurácia, matriz de confusão e MSE]]
> > > **Fonte:** `MATERIAS/P2 - Fluência de Dados CD.md:1191` (a nota não traz a versão estratificada) · TEC 102398442 Q20 (FGV DATAPREV 2024, adaptada)

### 06/12

> [!calendar]- 📅 06/12/2026 (1 dúvida · clique para expandir)
> > [!question]- 06/12 09:47 · Fluência de Dados CD · Treino de Naive Bayes — passos e significado de ingênuo (FGV 2023 RFB Q71) pela /revisao (estilo FGV, item ilustrativo, sem lastro de prova) — Naive Bayes calcula P(atributo|classe) para cada atributo isoladamente (independência condicional) e escolhe a classe mais provável
> > No contexto dos algoritmos utilizados em análise de dados, considere os passos a seguir: 1. recebe os dados de treinamento como entrada, que incluem atributos e categorias; 2. calcula a probabilidade de cada categoria ocorrer com base na quantidade de exemplos de cada categoria no conjunto de dados; 3. calcula a probabilidade condicional para cada atributo, ou seja, a probabilidade de um atributo dada uma categoria; 4. para uma nova entrada, calcula a probabilidade de cada categoria dada a entrada; 5. seleciona a categoria com a maior probabilidade condicional como a previsão para a nova entrada; 6. repete os passos 4 e 5 para todas as entradas desconhecidas. Assinale o algoritmo que é implementado nos passos acima.
> >
> > (A) Regressão Logística.
> > (B) <mark style="background:#affad1">Naive Bayes.</mark>
> > (C) K-Means.
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">Random Forest.</mark>
> > (E) Regressão Linear.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > O algoritmo descrito é exatamente o ==Naive Bayes==: calcula a probabilidade a priori de cada categoria (passo 2) e a ==probabilidade condicional de cada atributo isoladamente dada a categoria== (passo 3), aplicando o Teorema de Bayes para escolher a classe mais provável. Ele é chamado de "ingênuo" (*naive*) justamente por assumir ==independência condicional== entre os atributos dada a classe — por isso calcula `P(atributo | categoria)` **um atributo de cada vez**, e não atributos interligados. A (D) erra porque **Random Forest** é um conjunto de árvores de decisão (voto majoritário), sem cálculo de prioris nem probabilidades condicionais por atributo.
> >
> > > [!example]- 🧩 Quadro
> > > | Algoritmo | Como decide |
> > > | --- | --- |
> > > | **Naive Bayes** | Probabilidade a priori da classe × P(cada atributo \| classe), assumindo independência condicional |
> > > | **Random Forest** | Conjunto de árvores de decisão (votação/média), sem Teorema de Bayes |
> > > | **Regressão Logística** | Função sigmoide (curva logística) sobre combinação linear dos atributos |
> > > | **K-Means** | Agrupamento não supervisionado por centróides (distância) |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Ler "probabilidade condicional de um atributo dada uma categoria" como dependência entre atributos — na verdade é justamente o contrário: o Naive Bayes estima cada atributo isoladamente (por isso é ingênuo).
> >
> > > [!tip] 💡 Macete
> > > Viu "probabilidade de cada categoria" + "probabilidade condicional de cada atributo dada a categoria" = Naive Bayes na hora.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Algoritmos de classificação: KNN, SVM, Naive Bayes e redes neurais]]
> > > **Fonte:** MATERIAS/P2 - Fluência de Dados CD.md:606, 619-623 · FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q71

### 04/12

> [!calendar]- 📅 04/12/2026 (2 dúvidas · clique para expandir)
> > [!question]- 04/12 21:29 · Fluência de Dados · Treino de técnicas de mineração pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — associação descobre relações frequentes, não prevê resultado
> > Um órgão de justiça quer aplicar mineração de dados aos seus processos. A aplicação mais adequada é
> >
> > (A) detecção de anomalias, para achar os processos que seguem o fluxo padrão.
> > (B) regras de associação, para prever a probabilidade de improcedência.
> > (C) classificação, para agrupar processos por conteúdo sem categorias predefinidas.
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">regras de associação, para achar crimes cometidos em conjunto, com o objetivo de prever o resultado de um julgamento.</mark>
> > (E) <mark style="background:#affad1">clusterização, para agrupar processos semelhantes e descobrir novas relações entre os dados.</mark>
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 E
> >
> > > [!success] ✅ Resposta — E
> > > Regras de associação ==descobrem relações frequentes entre itens== (crimes que andam juntos) e são <span class="g-cond">tarefa não supervisionada</span>: não preveem o resultado de um caso. **(D)** começa certa e estraga no fim, com o objetivo de **prever** o julgamento. **(E)** é a certa: clusterização forma grupos por similaridade, sem rótulos prévios, e revela relações novas. (C) erra porque classificação exige categorias predefinidas (rótulo).
> >
> > > [!example]- 🧩 Quadro
> > > | Técnica | Faz | Não faz |
> > > | --- | --- | --- |
> > > | Associação | relações frequentes entre itens | prever o resultado de um caso |
> > > | Clusterização | grupos por similaridade, sem rótulo | usar categorias prévias |
> > > | Classificação | atribuir classe com rótulo | agrupar sem categorias |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > FCC põe a técnica certa no começo e um objetivo de outra técnica (prever) no fim da alternativa.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Regras de Associação: Apriori e FP-Growth]]
> > > **Fonte:** `MATERIAS/P2 - Fluência de Dados CD.md:697` e `:565` · Questoes/Cadernos 108835908:Q146 (FCC MPE-PI 2025)
>
> > [!question]- 04/12 21:29 · Fluência de Dados · Treino de fases do KDD pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — transformação vem antes da mineração; quatro primeiras fases = pré-processamento
> > O KDD aparece em seis fases (Navathe) ou em cinco (seleção → pré-processamento → transformação → mineração → interpretação/avaliação). É **correto**:
> >
> > (A) a interpretação/avaliação do modelo de cinco fases corresponde à mineração do modelo de seis.
> > (B) <mark style="background:#affad1">no modelo de seis fases, as quatro primeiras compõem o pré-processamento, e a mineração identifica padrões e relacionamentos.</mark>
> > (C) o enriquecimento é a última fase nos dois modelos.
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">a mineração antecede a transformação nos dois modelos.</mark>
> > (E) no modelo de seis fases, a limpeza vem depois da mineração.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > Nos dois modelos a ==transformação vem antes da mineração==: primeiro se preparam os dados, depois se buscam padrões. No de seis fases, <span class="g-num">as quatro primeiras</span> (seleção, limpeza, enriquecimento, transformação) são o pré-processamento; a 5ª, mineração, identifica padrões e relacionamentos. **(D)** inverte a ordem; o próprio enunciado mostrava transformação → mineração.
> >
> > > [!example]- 🧩 Quadro
> > > | Navathe (6) | Estratégia (5) |
> > > | --- | --- |
> > > | seleção | seleção |
> > > | limpeza + enriquecimento | pré-processamento |
> > > | transformação | transformação |
> > > | mineração | mineração |
> > > | relatório e exibição | interpretação/avaliação |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A ordem estava no próprio enunciado (transformação → mineração).
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Data Mining: fases do KDD (Knowledge Discovery in Databases)]]
> > > **Fonte:** `MATERIAS/P2 - Fluência de Dados CD.md:321-328` e `:352`

### 01/12

> [!calendar]- 📅 01/12/2026 (1 dúvida · clique para expandir)
> > [!question]- 01/12 20:20 · Fluência de Dados · Treino de Governança de Dados (papéis) pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — engenheiro faz a infraestrutura; modelos preditivos são do cientista
> > Numa equipe de auditoria que passa a trabalhar com análise de dados, cabe ao engenheiro de dados
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">elaborar modelos estatísticos preditivos e algoritmos de aprendizado de máquina.</mark>
> > (B) definir as estratégias de auditoria e validar os achados da fiscalização.
> > (C) gerir o orçamento dos projetos de infraestrutura de dados.
> > (D) <mark style="background:#affad1">projetar, implementar e manter pipelines, integração, armazenamento e disponibilização dos dados.</mark>
> > (E) elaborar painéis de visualização e a experiência do usuário dos indicadores.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > O engenheiro de dados constrói o ==encanamento==: <span class="g-comp">projeta, implementa e mantém pipelines</span>, integração, armazenamento e disponibilização, deixando os dados limpos e acessíveis. ==Modelos preditivos e aprendizado de máquina== (A) são do ==cientista de dados==, que usa o que o engenheiro entrega. Reincidente: é a mesma troca anotada na nota.
> >
> > > [!example]- 🧩 Quadro
> > > | Papel | Faz |
> > > | --- | --- |
> > > | Engenheiro de dados | pipelines, integração, armazenamento, disponibilização |
> > > | Cientista de dados | modelos estatísticos preditivos, machine learning |
> > > | Analista de BI | painéis e visualização |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Reincidente: a FCC dá ao engenheiro a tarefa do cientista (modelo preditivo).
> >
> > > [!tip] 💡 Macete
> > > Engenheiro = encanador (leva o dado); cientista = quem tira previsão da água.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Engenheiro de dados × cientista de dados]]
> > > **Fonte:** MATERIAS/P2 - Fluência de Dados CD.md:225 e :232 · FCC 2026 SEFAZ-CE Q68

### 27/11

> [!calendar]- 📅 27/11/2026 (4 dúvidas · clique para expandir)
> > [!question]- 27/11 14:58 · Fluência de Dados · Treino de Aprendizado de máquina: classificação × regressão × clusterização pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — número contínuo é regressão, não classificação
> > Um órgão fazendário identificou duas demandas: estimar o número de dias até o encerramento de cada processo administrativo tributário, com base em processos já concluídos, e detectar grupos de autos de infração com características parecidas, sem nenhuma classificação prévia. A solução adequada envolve
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">classificação supervisionada para o número de dias e clusterização não supervisionada para os grupos de autos.</mark>
> > (B) regressão não supervisionada para o número de dias e clusterização supervisionada, com rótulos, para os grupos.
> > (C) regressão supervisionada para o número de dias e classificação supervisionada, com rótulos prévios, para os grupos.
> > (D) <mark style="background:#affad1">regressão supervisionada para o número de dias e clusterização não supervisionada para os grupos de autos.</mark>
> > (E) clusterização não supervisionada para o número de dias e regressão supervisionada para os grupos de autos.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > O tipo de problema vem da saída. Categoria é ==classificação==, número contínuo é ==regressão==, grupos por similaridade sem rótulo são ==clusterização== (não supervisionada). Dias até o encerramento é um número, então regressão supervisionada. A alternativa A chamou de classificação uma saída numérica.
> >
> > > [!example]- 🧩 Quadro
> > > | Problema | Saída |
> > > | --- | --- |
> > > | Classificação | Categoria |
> > > | Regressão | Número contínuo |
> > > | Clusterização | Grupos sem rótulo |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Prever algo não é sempre regressão, e prever um número não é classificação.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Aprendizado de máquina: tipos de aprendizado e tipos de problema]]
> > > **Fonte:** MATERIAS/P2 - Fluência de Dados CD.md:564
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading, outro ângulo — FGV 2022 SEFAZ-AM (Prova II) Q30 (gab. E, oficial), aprendizado sem rótulos · [[FGV 2022 - SEFAZ-AM - AFTE (Prova II)#Q30]]
> >
> > **Prova anterior (17/12 · 28 provas absorvidas):** 🔶 Mesmo tópico, outro ângulo — FGV 2023 RFB Analista (Gerais) Q57 (gab. E, oficial) separou algoritmos de agrupamento de Regressão Linear (supervisionado) · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q57]]
>
> > [!question]- 27/11 15:34 · Fluência de Dados BD · Treino de Independência de dados × múltiplas visões pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — Campo novo sem alterar programas = independência de dados
> > A equipe de TI da SEFAZ incluiu o campo e-mail do contador na tabela de contribuintes. Os programas que emitem certidões, que leem apenas o CNPJ e a razão social dessa mesma tabela, não foram alterados e continuaram funcionando normalmente. Assinale a alternativa que identifica **corretamente** o fenômeno.
> >
> > (A) É a natureza autodescritiva, pela qual cada programa de aplicação guarda a descrição da estrutura da tabela.
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">São as múltiplas visões, pelas quais cada grupo de usuários enxerga apenas os campos de seu interesse.</mark>
> > (C) É a independência de dados do programa, que só existe no processamento tradicional de arquivos.
> > (D) É o controle de redundância, pelo qual o SGBD evita duplicar o campo novo nas aplicações.
> > (E) <mark style="background:#affad1">É a independência de dados do programa, viabilizada pela abstração de dados oferecida pelo SGBD.</mark>
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 E
> >
> > > [!success] ✅ Resposta — E
> > > Se a estrutura muda e os programas ==continuam funcionando sem alteração==, o fenômeno é a ==independência de dados do programa==, viabilizada pela ==abstração de dados==. Múltiplas visões é outra coisa: cada grupo de usuários vê só o que lhe interessa. B erra por trocar o fenômeno. C erra porque a independência é característica do SGBD, não do processamento de arquivos.
> >
> > > [!example]- 🧩 Quadro
> > > | Característica | Ideia |
> > > | --- | --- |
> > > | Independência de dados | estrutura muda, programa não muda |
> > > | Múltiplas visões | cada grupo vê só o seu interesse |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A banca descreve o resultado (programa intacto) e oferece uma característica vizinha como distrator.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]]
> > > **Fonte:** MATERIAS/P2 - Fluência de Dados BD.md:84
>
> > [!question]- 27/11 15:34 · Fluência de Dados BD · Treino de Processamento de arquivos × SGBD pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — Em arquivos, campo novo obriga alterar a aplicação
> > Um SGBD informa à aplicação de arrecadação apenas que o campo data_emissao devolve uma data no formato dd/mm/aaaa. Não revela quantos bytes o campo ocupa nem em que ponto do disco ele fica. Considere as afirmações:
> > I. A situação descreve a abstração de dados, que é o meio que viabiliza a independência de dados do programa.
> > II. A independência de dados do programa é a causa, e a abstração de dados é o resultado que dela decorre.
> > III. No processamento tradicional de arquivos, a estrutura dos dados fica embutida nos programas, e incluir um campo obriga a alterar a aplicação.
> > Está correto o que se afirma em
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">I, apenas.</mark>
> > (B) <mark style="background:#affad1">I e III, apenas.</mark>
> > (C) II e III, apenas.
> > (D) III, apenas.
> > (E) I, II e III.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > No processamento tradicional de arquivos a estrutura está ==embutida nos programas==, então incluir um campo obriga a alterar a aplicação. É o contraste que mostra a independência de dados do SGBD. A alternativa A errou ao descartar a III, que é literal da nota.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A banca inverte causa e efeito (II) e deixa certa a afirmação literal (III).
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]]
> > > **Fonte:** MATERIAS/P2 - Fluência de Dados BD.md:94
>
> > [!question]- 27/11 15:34 · Fluência de Dados BD · Treino de Compartilhamento multiusuário e ACID pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — ACID: atomicidade, consistência, isolamento, durabilidade
> > Dois auditores fiscais atualizam ao mesmo tempo o cadastro do mesmo contribuinte, cada um por uma aplicação diferente que acessa o mesmo banco de dados. Sobre a característica do SGBD envolvida nessa situação, assinale a alternativa **correta**.
> >
> > (A) <mark style="background:#affad1">É o compartilhamento de dados, e o SGBD precisa garantir o controle de concorrência entre os usuários.</mark>
> > (B) É o compartilhamento de dados, e o controle de concorrência entre os auditores fica a cargo de cada aplicação.
> > (C) <mark style="background:rgba(163, 67, 31, 0.2)">É o compartilhamento de dados, e as transações têm atomicidade, consistência, integridade e durabilidade.</mark>
> > (D) É o compartilhamento de dados, e as transações são unidades físicas de armazenamento dos dados no disco.
> > (E) São as múltiplas visões, e o SGBD deve garantir que cada auditor veja apenas os dados que ele mesmo alterou.
> >
> > **Marquei:** 🟥 C · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > Com vários usuários no mesmo dado, o ==SGBD== garante o ==controle de concorrência==. As transações têm propriedades ACID: atomicidade, consistência, ==isolamento== e durabilidade. A alternativa C trocou isolamento por integridade.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Em ACID, o I é isolamento, não integridade.
> >
> > > [!tip] 💡 Macete
> > > ACID: A-C-I-D = Atomicidade, Consistência, Isolamento, Durabilidade.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]]
> > > **Fonte:** MATERIAS/P2 - Fluência de Dados BD.md:86

### 24/11

> [!calendar]- 📅 24/11/2026 (2 dúvidas · clique para expandir)
> > [!question]- 24/11 16:32 · Fluência de Dados CD · Treino de Data Warehouse e Data Mart pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — Data Mesh é descentralizado por domínios, não subconjunto do DW
> > Sobre o Data Mesh, é correto afirmar:
> >
> > (A) é uma arquitetura centralizada, em que a TI central responde por todos os dados.
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">é um subconjunto especializado do DW, voltado a KPIs por setor.</mark>
> > (C) guarda dados brutos centralizados, com schema-on-read.
> > (D) adota governança centralizada e rígida, como a do DW corporativo.
> > (E) <mark style="background:#affad1">descentraliza por domínios de negócio, que tratam os dados como produtos, com governança federada.</mark>
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 E
> >
> > > [!success] ✅ Resposta — E
> > > ==Data Mesh== é a abordagem ==descentralizada==: cada ==domínio de negócio== cuida dos próprios dados e os entrega como ==produtos de dados==, com governança ==federada== (diretrizes comuns, autonomia por domínio). A B descreve o ==Data Mart== (subconjunto especializado do DW, KPIs por setor). A C é o Data Lake; A e D são o DW corporativo.
> >
> > > [!example]- 🧩 Quadro
> > > | Repositório | Arquitetura | Governança |
> > > | --- | --- | --- |
> > > | Data Warehouse | centralizada e estruturada | centralizada e rígida |
> > > | Data Mart | subconjunto especializado do DW | local, sob as diretrizes do DW |
> > > | Data Lake | centralizada, dados brutos | inicialmente flexível |
> > > | Data Mesh | descentralizada por domínios | federada |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A FCC troca a linha da tabela: dá ao Data Mesh o atributo do Data Mart (setor) ou do DW (centralizado).
> >
> > > [!tip] 💡 Macete
> > > Mesh = malha: vários nós (domínios), nenhum centro.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Data Lakehouse e Data Mesh]]
> > > **Fonte:** P2 - Fluência de Dados CD:1212 e 1216 (tabela DW × Data Mart × Data Lake × Data Mesh)
>
> > [!question]- 24/11 18:05 · Fluência de Dados CD · Treino de Data Warehouse e Data Mart pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — DW é schema-on-write; Data Lake é schema-on-read
> > Comparando DW, Data Lake e Data Lakehouse, é correto afirmar:
> >
> > (A) o Data Lake oferece transações ACID, e o Lakehouse, não.
> > (B) o Lakehouse aceita só dados estruturados, como o DW.
> > (C) <mark style="background:#affad1">o Lakehouse aceita todos os tipos de dado e tem transações ACID, como o DW.</mark>
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">o DW define o esquema na leitura, e o Data Lake, na escrita.</mark>
> > (E) o Lakehouse tem governança baixa e custo alto.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > O ==DW== modela antes de guardar: ==schema-on-write== (dado tratado pelo ETL antes da carga). O ==Data Lake== guarda bruto e só estrutura na hora de usar: ==schema-on-read==. A D inverteu os dois. A certa é a C: o ==Lakehouse== aceita todos os tipos de dado (como o lake) e tem ==transações ACID== (como o DW).
> >
> > > [!example]- 🧩 Quadro
> > > | | DW | Data Lake | Lakehouse |
> > > | --- | --- | --- | --- |
> > > | Esquema | na escrita (write) | na leitura (read) | na leitura ou na escrita |
> > > | Tipos de dado | estruturados | todos | todos |
> > > | ACID | sim | não | sim |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A FCC inverte write/read entre DW e lake; na P4 você acertou a mesma ideia no caso da SEFAZ-GO, aqui caiu na troca direta.
> >
> > > [!tip] 💡 Macete
> > > DW = Warehouse = Write (modela antes). Lake = Leitura.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Data Lake]]
> > > **Fonte:** P2 - Fluência de Dados CD:1165 e tabela DW × Lake × Lakehouse (1199-1207)

### 18/11

> [!calendar]- 📅 18/11/2026 (1 dúvida · clique para expandir)
> > [!question]- 18/11 06:33 · Fluência de Dados CD · Treino de ferramentas de BI pela /revisao S1 (estilo FCC, item ilustrativo, sem lastro de prova) — Data Warehouse é repositório, não ferramenta de dashboard
> > Considere sobre Business Intelligence:
> > I. Tableau e Qlik Sense são exemplos de ferramentas de BI para visualização de dados.
> > II. Data Warehouse é uma ferramenta de montagem de dashboards, como o Power BI.
> > III. Data Lake e Data Warehouse são repositórios de dados, não ferramentas de visualização.
> > Está correto o que se afirma em
> >
> > (A) I, apenas.
> > (B) <mark style="background:#affad1">I e III, apenas.</mark>
> > (C) II e III, apenas.
> > (D) I e II, apenas.
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">I, II e III.</mark>
> >
> > **Marquei:** 🟥 E · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > ==Ferramenta de BI== (Power BI, Tableau, Qlik Sense) é o que o usuário abre para montar painéis; o ==Data Warehouse== é o <span class="g-cond">repositório</span> integrado de onde essas ferramentas leem. A II põe o DW no lugar da ferramenta, e por isso a E erra. A II contradiz a III, então as duas não podiam estar certas juntas.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Reincidente (17/11, Q174 e Q175, e 18/11): você troca componente ou repositório (OLAP, DW, Data Lake, ETL) por ferramenta de BI.
> >
> > > [!tip] 💡 Macete
> > > Se você abre e arrasta gráfico, é ferramenta; se guarda ou transporta dado, é componente.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#- Ferramentas de BI e Visualização de Dados]]
> > > **Fonte:** P2 - Fluência de Dados CD.md:992 e :1267

### 17/11

> [!calendar]- 📅 17/11/2026 (7 dúvidas · clique para expandir)
> > [!question]- 17/11 07:59 · Fluência de Dados [CD] · Treino de ferramentas de BI pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — ferramenta de BI (QlikView) ≠ componente técnico (OLAP)
> > Uma prefeitura quer analisar em tempo real dados de saúde, educação e transporte vindos de várias fontes. A **ferramenta** de BI adequada é
> >
> > (A) Data Warehouse.
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">OLAP.</mark>
> > (C) ETL.
> > (D) Microsoft Access.
> > (E) <mark style="background:#affad1">QlikView.</mark>
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 E
> >
> > > [!success] ✅ Resposta — E
> > > O comando pede ==ferramenta== (produto de mercado), não peça da arquitetura. QlikView é ferramenta de BI, como Power BI, Tableau e Qlik Sense. **(B) OLAP** é técnica/componente de análise multidimensional; DW é repositório e ETL é processo. Reincidência: é a mesma dúvida #3116008 já registrada neste caderno.
> >
> > > [!example]- 🧩 Quadro
> > > | Item | É |
> > > | --- | --- |
> > > | Power BI, Tableau, QlikView, Qlik Sense | ferramenta de BI |
> > > | OLAP | componente/técnica de análise |
> > > | Data Warehouse, Data Lake | repositório |
> > > | ETL | processo de integração |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A FCC põe a peça técnica (OLAP) ao lado da ferramenta e o comando diz "ferramenta".
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#- Ferramentas de BI e Visualização de Dados]]
> > > **Fonte:** `MATERIAS/P2 - Fluência de Dados CD.md:1267` e ponte em `:1273`; `:1184` (DW e Data Lake são repositórios)
>
> > [!question]- 17/11 07:59 · Fluência de Dados [CD] · Treino de Gestor de Dados (data steward) pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — steward gerencia metadados e glossário, dentro do negócio
> > Entre as atividades típicas do Gestor de Dados está
> >
> > (A) <mark style="background:#affad1">criar e gerenciar metadados de negócio, respondendo muitas vezes pelo Glossário de Negócios.</mark>
> > (B) projetar e manter os pipelines que levam os dados das fontes ao data warehouse.
> > (C) desenvolver modelos preditivos de aprendizado de máquina.
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">atuar como especialista externo, independente da área de negócios.</mark>
> > (E) definir sozinho a estratégia de TI da organização.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > O Gestor de Dados é quem ==responde e presta contas pelos dados== em nome da organização: cria e gerencia os ==metadados de negócio== (terminologia, valores válidos) e costuma responder pelo Glossário de Negócios; documenta regras, trata problemas de qualidade e executa a governança no dia a dia. **(D)** erra porque o steward atua <span class="g-comp">dentro da área de negócios</span>, não como externo independente.
> >
> > > [!example]- 🧩 Quadro
> > > | Papel | Faz |
> > > | --- | --- |
> > > | Gestor de dados (steward) | metadados, glossário, regras, qualidade |
> > > | Engenheiro de dados | pipelines e integração |
> > > | Cientista de dados | modelos preditivos e ML |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Steward "externo e independente" — a mesma armadilha voltou na questão 23 desta bateria.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Gestor de Dados (Data Steward)]]
> > > **Fonte:** `MATERIAS/P2 - Fluência de Dados CD.md:203-221` e `:189`
>
> > [!question]- 17/11 07:59 · Fluência de Dados [CD] · Treino de alfabetização de dados pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — questionar criticamente fontes e dados = data literacy
> > Antes de decidir, um auditor questiona criticamente a fidedignidade das fontes, a metodologia e a neutralidade dos dados de um painel. Essa competência é
> >
> > (A) data profiling.
> > (B) governança colegiada.
> > (C) <mark style="background:rgba(163, 67, 31, 0.2)">quality by design.</mark>
> > (D) gestão de dados mestres.
> > (E) <mark style="background:#affad1">alfabetização de dados (data literacy).</mark>
> >
> > **Marquei:** 🟥 C · **Gabarito:** 🟩 E
> >
> > > [!success] ✅ Resposta — E
> > > ==Alfabetização de dados== é a capacidade de ler, analisar e ==raciocinar criticamente== com dados: questionar fontes, método e neutralidade antes da decisão. **(C) Quality by Design** é embutir qualidade desde o projeto dos dados, não a postura crítica de quem os lê. Reincidência do caso Cebraspe já anotado na nota ("criteriosa" → questionamento crítico).
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > "Criteriosa", "criticamente", "fidedignidade" no enunciado apontam para data literacy.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Alfabetização de dados (data literacy)]]
> > > **Fonte:** `MATERIAS/P2 - Fluência de Dados CD.md:236-238`
>
> > [!question]- 17/11 07:59 · Fluência de Dados [CD] · Treino de governança de dados no DMBOK pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — data stewards atuam dentro da área de negócios
> > Sobre a governança de dados, é **correto**:
> >
> > (A) é um programa estritamente de TI.
> > (B) a ética no manejo de dados vale só para modelos de aprendizado de máquina.
> > (C) cabe à governança executar o processo de ETL.
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">os data stewards são especialistas externos e independentes.</mark>
> > (E) <mark style="background:#affad1">as responsabilidades são compartilhadas entre a TI e as áreas de negócio, e os data stewards atuam dentro da área de negócios.</mark>
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 E
> >
> > > [!success] ✅ Resposta — E
> > > Governança de dados ==não é programa só de TI==: as responsabilidades são ==compartilhadas entre tecnologia e negócio==, e os data stewards atuam e respondem <span class="g-comp">dentro da área de negócios</span>. **(D)** os põe fora da organização. Reincidência na mesma bateria: a questão 5 também caiu no steward "externo".
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > "Especialista externo independente" soa técnico e neutro, mas o steward é gente do negócio.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#4 Governança de Dados: papéis, políticas, accountability, stewardship e alinhamento estratégico.]]
> > > **Fonte:** `MATERIAS/P2 - Fluência de Dados CD.md:186` e `:189`
>
> > [!question]- 17/11 07:59 · Fluência de Dados [CD] · Treino de ferramentas de BI pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — dashboard interativo = Power BI, não OLTP
> > Uma prefeitura precisa de uma plataforma para criar relatórios e dashboards interativos que acompanhem campanhas em tempo real. A ferramenta adequada é
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">OLTP.</mark>
> > (B) Data Lake.
> > (C) SQL Database.
> > (D) <mark style="background:#affad1">Power BI.</mark>
> > (E) Data Warehouse.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > Relatório e dashboard interativo saem de ==ferramenta de BI== (Power BI, Tableau, Qlik Sense). **(A) OLTP** é o processamento transacional dos sistemas de origem (lançar a operação), o oposto do lado analítico; DW e Data Lake são repositórios. Segunda vez na bateria que a peça da arquitetura passou por ferramenta (ver questão 3).
> >
> > > [!example]- 🧩 Quadro
> > > | Pede | Resposta |
> > > | --- | --- |
> > > | ferramenta / dashboard | Power BI, Tableau, Qlik |
> > > | registrar transação | OLTP |
> > > | guardar dado analítico | DW, Data Lake |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > "Tempo real" puxa para OLTP, mas o comando pede dashboard: ferramenta de BI.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#- Ferramentas de BI e Visualização de Dados]]
> > > **Fonte:** `MATERIAS/P2 - Fluência de Dados CD.md:1267`; `:985-998` (fontes OLTP → ETL → DW → ferramentas)
>
> > [!question]- 17/11 08:18 · Fluência de Dados [CD] · Treino de XML pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — XSLT estiliza o XML; XSD valida
> > Para aplicar estilo e transformação a um documento XML, usa-se a linguagem
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">XSD.</mark>
> > (B) <mark style="background:#affad1">XSLT.</mark>
> > (C) JSON.
> > (D) SQL.
> > (E) DTD.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > O XML só organiza a estrutura (marcação); para ==estilizar e transformar== o documento usa-se o ==XSLT==, como o CSS faz numa página. **(A) XSD** é o XML Schema: ==valida== estrutura e valores (como no *pattern*), não estiliza.
> >
> > > [!example]- 🧩 Quadro
> > > | Sigla | Faz |
> > > | --- | --- |
> > > | XSD (XML Schema) | valida estrutura e valores |
> > > | XSLT | estiliza e transforma o XML |
> > > | CSS | estiliza página web |
> >
> > > [!tip] 💡 Macete
> > > XSL**T** = **T**ransforma; XS**D** = **D**efine o que vale.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#XML]]
> > > **Fonte:** `MATERIAS/P2 - Fluência de Dados CD.md:437` e `:464-465`
>
> > [!question]- 17/11 08:18 · Fluência de Dados [CD] · Treino de Apriori × FP-Growth pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — princípio Apriori: superconjunto de infrequente nunca é frequente
> > Comparando Apriori e FP-Growth, é **correto**:
> >
> > (A) os dois geram candidatos explicitamente a cada nível.
> > (B) o FP-Growth faz uma leitura da base por nível, como o Apriori.
> > (C) o Apriori busca em profundidade, e o FP-Growth em largura.
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">pelo princípio Apriori, todo superconjunto de um conjunto infrequente pode ser frequente.</mark>
> > (E) <mark style="background:#affad1">o FP-Growth não gera candidatos e usa uma FP-Tree, com normalmente duas leituras da base.</mark>
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 E
> >
> > > [!success] ✅ Resposta — E
> > > O ==FP-Growth não gera candidatos==: monta uma ==FP-Tree== e lê a base normalmente ==duas vezes==. **(D)** inverte o princípio Apriori: se um conjunto ==não é frequente, nenhum superconjunto dele será== (é isso que permite podar candidatos). A e B descrevem só o Apriori; C inverte largura e profundidade.
> >
> > > [!example]- 🧩 Quadro
> > > | Critério | Apriori | FP-Growth |
> > > | --- | --- | --- |
> > > | Busca | largura | profundidade |
> > > | Candidatos | gera | não gera |
> > > | Leituras | uma por nível | normalmente duas |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > "pode ser frequente" troca o "nenhum" do princípio. Reincidência: FP-Growth sem candidatos já caiu em 01/11.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Regras de Associação: Apriori e FP-Growth]]
> > > **Fonte:** `MATERIAS/P2 - Fluência de Dados CD.md:704` e tabela `:706-713`

### 13/11

> [!calendar]- 📅 13/11/2026 (1 dúvida · clique para expandir)
> > [!question]- 13/11 17:58 · Fluência de Dados CD · Revisão de Machine Learning pela /slot S5 P11 (estilo FCC, item ilustrativo, sem lastro de prova) — agrupar sem rótulos é K-Means; KNN classifica (supervisionado) — ilusão de saber
> > A Receita quer agrupar empresas por similaridade nos dados declarados, sem rótulos prévios. A técnica adequada e a justificativa estão em:
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">KNN, porque classifica cada empresa pelos vizinhos mais próximos.</mark>
> > (B) SVM, porque traça o hiperplano que separa as empresas.
> > (C) <mark style="background:#affad1">K-Means, que particiona em K grupos definidos previamente e é sensível a outliers.</mark>
> > (D) Floresta aleatória, porque o ensemble de árvores dispensa rótulos.
> > (E) Naive Bayes, porque estima a probabilidade de cada grupo.
> >
> > **Marquei:** 🟥 A (certeza) · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > "Sem rótulos" e "agrupar" apontam para ==não supervisionado==, isto é, ==clusterização==, e o algoritmo da lista é o ==K-Means==: particiona em ==K grupos==, exige ==K prévio== e é ==sensível a outliers==. O ==KNN== também fala em "vizinhos", mas ==classifica== uma observação nova a partir de exemplos ==rotulados==: é ==supervisionado==. Os dois "K" enganam: no K-Means, K é o número de grupos; no KNN, é o número de vizinhos.
> >
> > > [!example]- 🧩 Quadro
> > > | | K-Means | KNN |
> > > | --- | --- | --- |
> > > | aprendizado | não supervisionado | supervisionado |
> > > | tarefa | agrupar (clusterização) | classificar |
> > > | o K é | número de grupos | número de vizinhos |
> > > | rótulos | dispensa | precisa |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A FCC (SEFAZ-MT 2026, Q66) pôs k-NN, SVM, Random Forest e regressão logística ao lado do k-means: só o k-means é não supervisionado. A FCC SEFAZ-SP 2025 (Q79) deu como certa "K-means clustering, pois agrupa empresas por similaridade sem necessidade de rótulos prévios".
> >
> > > [!quote]- 📜 Texto literal
> > > Bizu Guruja, Fluência de Dados, 07/10/2026: "**K-Means** | Particiona os dados em **K** grupos e busca reduzir a dispersão intracluster; é **sensível a outliers** e exige definir **K previamente**." · "**KNN** (K-Nearest Neighbors) | Classifica a nova observação pelos **exemplos mais próximos**, segundo uma medida de distância."
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Clusterização: K-Means, DBSCAN e SOM]] (`MATERIAS/P2 - Fluência de Dados CD.md:650`) · [[P2 - Fluência de Dados CD#Algoritmos de classificação: KNN, SVM, Naive Bayes e redes neurais]] (`:599`)
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados CD.md:566, 599, 650`
> >
> > **Prova anterior (17/12 · 27 provas absorvidas):** 🔶 Mesmo heading, outro ângulo — FGV 2023 RFB (Gerais) Q71 (gab. B, oficial), naive Bayes: passos · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q71]] — **SEFAZ-AM:** 🔶 Mesmo heading, outro ângulo — FGV 2022 SEFAZ-AM (Prova II) Q33 (gab. D, oficial), passos do K-Means · [[FGV 2022 - SEFAZ-AM - AFTE (Prova II)#Q33]]; ✅ Condiz — FGV 2021 SEFAZ-ES (Específicos) Q44 (gab. B, oficial) cobrou a mesma regra: agrupar sem rótulo é clusterização · [[FGV 2021 - SEFAZ-ES - AFRE (Específicos)#Q44]]
> >
> > **Prova anterior (17/12 · 28 provas absorvidas):** 🔶 Mesmo tópico, outro ângulo — FGV 2023 RFB Analista (Gerais) Q57 (gab. E, oficial) cobrou algoritmos de agrupamento × Regressão Linear · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q57]]

### 10/11

> [!calendar]- 📅 10/11/2026 (4 dúvidas · clique para expandir)
> > [!question]- 10/11 · Fluência de Dados CD · Treino de IA fraca pela /caderno CD15 (estilo FCC, item ilustrativo, sem lastro de prova) — IA fraca é limite de escopo, não infraestrutura proprietária
> > Assistentes virtuais como Siri e Alexa são IA fraca porque:
> >
> > I. realizam tarefas específicas, sem habilidades cognitivas completas.
> > II. usam o ChatGPT como base de conhecimento.
> > III. operam dentro de funções predefinidas e não fazem tarefas fora do escopo treinado.
> > IV. usam só a infraestrutura proprietária do fabricante.
> >
> > Está correto o que se afirma apenas em:
> >
> > (A) I e II.
> > (B) II e IV.
> > (C) <mark style="background:rgba(163, 67, 31, 0.2)">I, III e IV.</mark>
> > (D) III e IV.
> > (E) <mark style="background:#affad1">I e III.</mark>
> >
> > **Marquei:** 🟥 C · **Gabarito:** 🟩 E
> >
> > > [!success] ✅ Resposta — E
> > > A IA é ==fraca (estreita)== pelo que ela **consegue fazer**: só ==tarefas específicas==, dentro de ==funções predefinidas==, sem habilidades cognitivas completas (I e III). **Quem é dono** da infraestrutura (IV) não tem relação com isso: uma IA forte também poderia rodar em servidor proprietário. II erra porque ChatGPT é só um dos modelos existentes, não o critério.
> >
> > > [!example]- 🧩 Quadro
> > > | Afirmação | Critério | Vale? |
> > > | --- | --- | --- |
> > > | I. tarefas específicas | capacidade (escopo) | sim |
> > > | II. usa ChatGPT | tecnologia usada | não |
> > > | III. funções predefinidas | capacidade (escopo) | sim |
> > > | IV. infraestrutura proprietária | propriedade | não |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Justificativa que soa técnica, mas fala de **propriedade** ou de **fornecedor**, não da **limitação cognitiva**. O teste: a afirmação explica por que a IA não generaliza? Se não explica, sai.
> >
> > > [!quote]- 📜 Texto literal
> > > Nota: "IA Fraca (Estreita): modela a inteligência humana para tarefas específicas, sem habilidades cognitivas completas — opera só dentro de um conjunto de funções predefinidas, sem desviar do caminho programado."
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Conceitos Iniciais e Gerais de IA]] (`MATERIAS/P2 - Fluência de Dados CD.md:838`) · caderno C04 TINFO [CD] do Guruja, Q14 (FGV, SEDUC-SP 2024)
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados CD.md:838`
>
> > [!question]- 10/11 · Fluência de Dados CD · Treino de IA estreita pela /caderno CD16 (estilo FCC, item ilustrativo, sem lastro de prova) — reincidência: IA estreita se define pelo escopo predefinido, não pela infraestrutura
> > Sobre a Inteligência Artificial Estreita (ANI), está correto:
> >
> > (A) Evolui sozinha até a IA Geral (AGI), sem intervenção humana.
> > (B) <mark style="background:#affad1">Opera só dentro de um conjunto de funções predefinidas, sem desviar do caminho programado.</mark>
> > (C) Tem habilidades cognitivas completas, como as do cérebro humano.
> > (D) Faz tarefas fora do escopo treinado quando o usuário pede.
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">É chamada de estreita porque roda em infraestrutura proprietária.</mark>
> >
> > **Marquei:** 🟥 E (chute) · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > ==Estreita== quer dizer ==estreita no escopo==: a IA só faz o que está no ==conjunto de funções predefinidas== e não desvia do caminho programado. É a mesma regra do CD15, agora pelo outro lado: lá a infraestrutura proprietária era justificativa falsa; aqui virou definição falsa. (A) também erra: a ANI não ==evolui sozinha== até a AGI.
> >
> > > [!example]- 🧩 Quadro
> > > | Alternativa | Fala de | Vale? |
> > > | --- | --- | --- |
> > > | funções predefinidas, sem desviar | escopo | sim |
> > > | infraestrutura proprietária | propriedade | não |
> > > | evolui sozinha para AGI | autonomia | não |
> > > | cognição completa | é a IA forte | não |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Reincidência (CD15 → CD16): o distrator de propriedade ganhou de novo. "Estreita" e "fraca" são sobre capacidade, nunca sobre quem é dono.
> >
> > > [!quote]- 📜 Texto literal
> > > Nota: "IA Fraca (Estreita): modela a inteligência humana para tarefas específicas, sem habilidades cognitivas completas — opera só dentro de um conjunto de funções predefinidas, sem desviar do caminho programado."
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Conceitos Iniciais e Gerais de IA]] (`MATERIAS/P2 - Fluência de Dados CD.md:838`) · caderno C04 TINFO [CD] do Guruja, Q18 (FGV, STN 2024)
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados CD.md:838`
>
> > [!question]- 10/11 · Fluência de Dados CD · Treino de Random Forest pela /caderno CD17 (estilo FCC, item ilustrativo, sem lastro de prova) — Random Forest é ensemble de árvores; independência condicional é o Naive Bayes
> > O algoritmo Random Forest (floresta aleatória) é:
> >
> > (A) um algoritmo não supervisionado de agrupamento.
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">um classificador probabilístico que supõe independência condicional entre os atributos.</mark>
> > (C) um algoritmo que busca o hiperplano de margem máxima entre as classes.
> > (D) um classificador que decide pela distância aos vizinhos mais próximos.
> > (E) <mark style="background:#affad1">um ensemble de várias árvores de decisão, usado na classificação supervisionada.</mark>
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 E
> >
> > > [!success] ✅ Resposta — E
> > > ==Floresta== = ==muitas árvores==: o Random Forest junta várias ==árvores de decisão== (*ensemble*) para classificar melhor, com dados rotulados (supervisionado). ==Probabilidade com independência condicional== é o selo do ==Naive Bayes==. Reincidência invertida: em 07/10 você deu Random Forest para a descrição do Naive Bayes; agora deu Naive Bayes para o Random Forest.
> >
> > > [!example]- 🧩 Quadro
> > > | Algoritmo | Selo |
> > > | --- | --- |
> > > | Random Forest | várias árvores (ensemble) |
> > > | Naive Bayes | probabilidade, independência condicional |
> > > | SVM | hiperplano, margem máxima |
> > > | KNN | vizinhos mais próximos |
> > > | K-Means | agrupamento, não supervisionado |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Cada alternativa é o selo de outro algoritmo da mesma tabela. Ligue o nome ao selo: floresta → árvores.
> >
> > > [!quote]- 📜 Texto literal
> > > Nota: "as florestas aleatórias (ensemble de várias árvores para melhorar a classificação)"; "Naive Bayes: classificador probabilístico, baseado no Teorema de Bayes, que assume independência condicional entre atributos dada a classe."
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Algoritmos de classificação: KNN, SVM, Naive Bayes e redes neurais]] (`MATERIAS/P2 - Fluência de Dados CD.md:600, 634`) · caderno C04 TINFO [CD] do Guruja, Q21 (CEBRASPE, ANP 2022)
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados CD.md:600, 634`
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading, outro ângulo — FGV 2023 RFB (Gerais) Q71 (gab. B, oficial), naive Bayes: passos · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q71]] (Random Forest foi o distrator que você marcou na própria Q71 da RFB 2023)
>
> > [!question]- 10/11 · Fluência de Dados CD · Treino de LLMs pela /caderno CD17 (estilo FCC, item ilustrativo, sem lastro de prova) — BERT e RoBERTa também são LLMs, ao lado de GPT e Llama
> > Sobre os grandes modelos de linguagem (LLMs), marque V ou F:
> >
> > ( ) Respondem perguntas, traduzem, resumem documentos e geram código.
> > ( ) GPT, Llama, BERT e RoBERTa são exemplos de LLMs.
> > ( ) Representam cada palavra por um número inteiro isolado, sem relação de proximidade entre palavras de sentido parecido.
> >
> > (A) <mark style="background:#affad1">V – V – F.</mark>
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">V – F – F.</mark>
> > (C) V – V – V.
> > (D) F – V – V.
> > (E) F – V – F.
> >
> > **Marquei:** 🟥 B (chute) · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > Os exemplos estão certos: ==GPT== e ==Llama== são LLMs, e ==BERT== e ==RoBERTa== também, como ==codificadores bidirecionais==. A III é falsa porque as palavras viram ==vetores multidimensionais== (embeddings), e palavras de sentido parecido ficam ==próximas== no espaço vetorial.
> >
> > > [!example]- 🧩 Quadro
> > > | Afirmação | Veredito | Por quê |
> > > | --- | --- | --- |
> > > | funções (responder, traduzir, resumir, código) | V | lista da nota |
> > > | GPT, Llama, BERT, RoBERTa | V | BERT/RoBERTa = codificadores bidirecionais |
> > > | palavra = número inteiro isolado | F | é vetor, com proximidade semântica |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Desconfiar de lista de exemplos com nome menos famoso (BERT, RoBERTa). A FGV cobrou essa mesma lista como verdadeira.
> >
> > > [!quote]- 📜 Texto literal
> > > Nota: "Outros exemplos: Llama, e os codificadores bidirecionais BERT e RoBERTa"; "os LLMs representam as palavras por vetores multidimensionais, de modo que palavras com significados contextuais semelhantes [...] fiquem próximas entre si no espaço vetorial."
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Processamento de Linguagem Natural e LLMs]] (`MATERIAS/P2 - Fluência de Dados CD.md:889, 893`) · caderno C04 TINFO [CD] do Guruja, Q23 (FGV, TCE-PE 2025)
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados CD.md:889, 893`
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading, outro ângulo — FGV 2023 RFB (Gerais) Q75 (gab. A, oficial), processamento de linguagem natural · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q75]]

### 06/11

> [!calendar]- 📅 06/11/2026 (9 dúvidas · clique para expandir)
> > [!question]- 06/11 (mesma captura, sem hora registrada) · Fluência de Dados CD · CEBRASPE (EMBRAPA, 2025, #3436585) — Regressão linear: intercepto = Y com X = 0; inclinação × ΔX = ΔY
> > Julgue o item a seguir, relativo a aprendizado de máquina. Considere que, em um modelo de regressão linear ajustado para prever a produção de soja (Y, em sacas por hectare) com base na quantidade de fertilizante aplicado (X, em kg/ha), a equação estimada foi Y = 30 + 0,8X. Nesse caso, o coeficiente angular dessa equação indica que, ao aplicar 10 kg/ha a mais de fertilizante, espera-se um aumento de 8 sacas por hectare na produção de soja, e, sem aplicação de fertilizante, a produção esperada de soja será de 30 sacas por hectare.
> >
> > (A) <mark style="background:#affad1">Certo</mark>
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">Errado</mark>
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > Em Y = 30 + 0,8X, o <mark style="background:#fff88f">intercepto</mark> (30) é a produção esperada com X = 0, e o **coeficiente angular** (0,8) é a variação de Y por unidade de X: 10 kg × 0,8 = <span class="g-num">8 sacas</span>. Item certo nas duas partes.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Bloco C: ML e algoritmos]] (`MATERIAS/P2 - Fluência de Dados CD.md:474-486`) · o cofre já trazia esta mesma questão resolvida
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados CD.md:474-486`
> >
> > **Prova anterior (17/12 · 28 provas absorvidas):** 🔶 Mesmo tópico, outro ângulo — FGV 2023 RFB Analista (Gerais) Q57 (gab. E, oficial) cobrou que Regressão Linear é supervisionado (não agrupamento) · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q57]]
>
> > [!question]- 06/11 (mesma captura, sem hora registrada) · Fluência de Dados CD · CEBRASPE (PF Escrivão, 2025, #3552919) — Classificação e regressão são aplicações do aprendizado supervisionado
> > Julgue o item subsecutivo, no que se refere a aprendizado de máquina e API (application programming interface). Em aprendizado de máquina, as técnicas de classificação e regressão são exemplos de aplicações práticas para a solução de problemas.
> >
> > (A) <mark style="background:#affad1">Certo</mark>
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">Errado</mark>
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > O aprendizado <mark style="background:#fff88f">supervisionado</mark> treina com exemplos rotulados e resolve problemas de **classificação** (categoria) e **regressão** (valor numérico). Item certo: são aplicações práticas típicas de ML.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Aprendizado de máquina: tipos de aprendizado e tipos de problema]] (`MATERIAS/P2 - Fluência de Dados CD.md:557`)
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados CD.md:557`
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading, outro ângulo — FGV 2022 SEFAZ-AM (Prova II) Q30 (gab. E, oficial), aprendizado sem rótulos · [[FGV 2022 - SEFAZ-AM - AFTE (Prova II)#Q30]]
> >
> > **Prova anterior (17/12 · 28 provas absorvidas):** 🔶 Mesmo tópico, outro ângulo — FGV 2023 RFB Analista (Gerais) Q57 (gab. E, oficial) cobrou a mesma separação (Regressão Linear = supervisionado × clustering) · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q57]]
>
> > [!question]- 06/11 (mesma captura, sem hora registrada) · Fluência de Dados CD · FCC (TRT 15ª, 2025, #3377094) — Pré-processamento: imputação, escalonamento e seleção de variáveis por importância
> > Uma equipe está trabalhando em um projeto de análise preditiva com base em dados estruturados provenientes de diferentes fontes de um Tribunal Regional do Trabalho. Durante a etapa de pré-processamento, o time precisa lidar com valores ausentes/faltantes, escalonar os dados para uniformizar as unidades e selecionar as variáveis mais importantes para treinar um modelo supervisionado. Para realizar estas tarefas nesta etapa, a equipe deve
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">utilizar uma Convolutional Neural Network (CNN) para preencher valores ausentes, normalizar os dados com a técnica Principal Component Analysis (PCA) e realizar redução dimensional com regressão logística.</mark>
> > (B) aplicar a imputação de valores ausentes, escalonar os dados utilizando-se CNN e identificar variáveis importantes por meio da análise de cluster K-means.
> > (C) <mark style="background:#affad1">preencher os valores ausentes com imputação (média ou mediana), escalonar os dados com standard scaler e realizar a seleção de variáveis com base na importância de features calculada por um modelo de árvore de decisão.</mark>
> > (D) remover diretamente todas as linhas com valores ausentes, normalizar os dados com decomposição em valores singulares (SVD) e utilizar o algoritmo K-means para selecionar variáveis mais relevantes.
> > (E) usar o algoritmo supervisionando análise de cluster hierárquico (HCA) para prever valores ausentes, aplicar normalização z-score nos dados e calcular a importância das variáveis com uma rede neural profunda.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > Pré-processamento clássico: <mark style="background:#fff88f">imputar</mark> ausentes (média ou mediana), **escalonar** (standard scaler / z-score) e **selecionar** variáveis pela importância de features de uma árvore.
> > >
> > > **(A)** CNN não imputa, PCA não normaliza e regressão logística não reduz dimensionalidade. **(B)** CNN não escalona; K-means agrupa, não seleciona variáveis. **(D)** SVD reduz dimensão, não normaliza; K-means não seleciona variáveis. **(E)** HCA é **não supervisionado**.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A FCC põe cada técnica na etapa errada: algoritmo de modelo (CNN, K-means, HCA) fazendo trabalho de pré-processamento.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#- 3 Ciclo de Vida dos Dados: coleta, armazenamento, processamento, compartilhamento, retenção e descarte.|Ciclo de Vida dos Dados]] (`MATERIAS/P2 - Fluência de Dados CD.md:134`, imputação) · escalonamento e importância de features não estão no cofre
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados CD.md:134`; resto pelo gabarito do TEC
>
> > [!question]- 06/11 (mesma captura, sem hora registrada) · Fluência de Dados CD · CEBRASPE (CTI, 2024, #2798142) — Regras de associação: suporte mínimo E confiança mínima
> > Julgue o item a seguir, a respeito de algoritmos e técnicas supervisionadas e não supervisionadas de aprendizado de máquina e aprendizagem profunda. O objetivo das regras de associação é encontrar todos os conjuntos de itens que possuem confiança mínima com máximo de dados observados.
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">Certo</mark>
> > (B) <mark style="background:#affad1">Errado</mark>
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > As regras de associação buscam itens frequentes pelo <mark style="background:#fff88f">suporte mínimo</mark> e, deles, as regras com **confiança mínima**. Definir só pela confiança, "com máximo de dados observados", está errado. Item errado.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Troca suporte por confiança. O Apriori filtra primeiro pelo suporte.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Regras de Associação: Apriori e FP-Growth]] (`MATERIAS/P2 - Fluência de Dados CD.md:698-704`)
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados CD.md:698-704`
>
> > [!question]- 06/11 (mesma captura, sem hora registrada) · Fluência de Dados CD · FCC (TRT 22ª, 2022, #2160555) — RMSE = raiz da média dos erros ao quadrado
> > No âmbito do Aprendizado de Máquina, uma das métricas mais conhecidas para problemas de regressão é o RMSE (Root Mean Squared Error). Considere os dados abaixo (valores fornecidos: raiz quadrada de 81,25 = 9,01; raiz quadrada de 325 = 18,03; raiz quadrada de 100 = 10; raiz quadrada de 25 = 5). Com base nos dados fornecidos,
> >
> > (A) <mark style="background:#affad1">a média de X (erro elevado ao quadrado) é 325/4 = 81,25 e o RMSE corresponde a 9,01.</mark>
> > (B) o RMSE corresponde à média da soma dos valores da coluna X, ou seja, 325/4 = 81,25.
> > (C) o RMSE corresponde à raiz quadrada da soma dos valores da coluna X, ou seja, 18,03.
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">X corresponde ao RMSE de cada valor do modelo comparado ao valor real.</mark>
> > (E) o RMSE de cada valor do modelo comparado ao valor real é a raiz quadrada de X, ou seja: 10, 10, 5 e 10.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > <mark style="background:#fff88f">RMSE = √MSE</mark>: eleva cada erro ao quadrado (coluna X), tira a **média** (325/4 = 81,25) e, por fim, a **raiz** (<span class="g-num">9,01</span>).
> > >
> > > **(B)** para no MSE, sem a raiz. **(C)** tira a raiz da soma, sem a média. **(D)** e **(E)** chamam de RMSE o erro de cada observação; o RMSE é um número só para o modelo.
> >
> > > [!tip] 💡 Macete
> > > R-M-S-E de trás pra frente: Erro → Squared (quadrado) → Mean (média) → Root (raiz).
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Avaliação de modelos: holdout, K-Fold, acurácia, matriz de confusão e MSE]] (`MATERIAS/P2 - Fluência de Dados CD.md:804`, só o MSE; RMSE não está no cofre)
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados CD.md:804` (MSE)
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading, outro ângulo — FGV 2023 RFB (Gerais) Q72 (gab. A, oficial), métricas: recall quando o falso negativo é crítico · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q72]]
>
> > [!question]- 06/11 (mesma captura, sem hora registrada) · Fluência de Dados CD · FCC (TRT 15ª, 2025, #3377708) — Pipeline scikit-learn: OneHotEncoder + DecisionTreeClassifier
> > Uma Analista está desenvolvendo um modelo de aprendizado de máquina em Python 3, em condições ideais, Após dividir o conjunto de dados em treinamento e teste, deseja criar um pipeline no scikit-learn para pré-processamento e treino do modelo. O pipeline deve lidar com variáveis categóricas utilizando OneHotEncoder e treinar um modelo de árvore de decisão com os parâmetros padrão. Isso pode ser feito com base no trecho de código abaixo. from sklearn.pipeline import Pipeline from sklearn.preprocessing import OneHotEncoder from sklearn.tree import DecisionTreeClassifier pipeline = Pipeline ([ **I** ]) pipeline.fit (X_train, y_train) A lacuna **I** deve ser corretamente preenchida com:
> >
> > (A) ('encoder', OneHotEncoder (handle_unknown" 'error') ), ('modelo', DecisionTreeRegressor ( ) )
> > (B) ('encoder', OneHotEncoder (sparse = 'False') ) , ('modelo', DecisionTreeRegressor (criterion =' gini'} )
> > (C) <mark style="background:rgba(163, 67, 31, 0.2)">('encoder', Label_Encoder ( ) ), ('modelo', DecisionTreeClassifier ( ) )</mark>
> > (D) <mark style="background:#affad1">('encoder', OneHotEncoder (handle_unknown=' ignore') ), ('modelo', DecisionTreeClassifier ( ) )</mark>
> > (E) ('encoder', LabelBinarizer ( ) ), ('modelo', DecisionTreeClassifier (maxdepth=) )
> >
> > **Marquei:** 🟥 C · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > Variável categórica na entrada → <mark style="background:#fff88f">OneHotEncoder</mark> (com `handle_unknown='ignore'` para categorias novas no teste); árvore de **classificação** com parâmetros padrão → `DecisionTreeClassifier()`.
> > >
> > > **(A)** e **(B)** usam `DecisionTreeRegressor` (regressão, e nem foi importado). **(C)** `Label_Encoder` não existe com esse nome e o enunciado pediu OneHotEncoder. **(E)** `LabelBinarizer` é para o rótulo e `maxdepth=` não é parâmetro padrão.
> >
> > > [!info] 🔗 Na matéria
> > > não está no cofre (scikit-learn)
> > > **Fonte:** (sem fonte confirmada no cofre; gabarito do TEC, sem comentário publicado)
>
> > [!question]- 06/11 (mesma captura, sem hora registrada) · Fluência de Dados CD · FGV (DATAPREV, 2024, #3172950) — K-fold estratificado preserva a proporção das classes em partições disjuntas
> > A validação cruzada é uma importante técnica em aprendizado de máquina, usada para obter uma estimativa mais robusta do erro de generalização. Dessa forma, ela contribui para a construção de modelos mais confiáveis, permitindo uma avaliação mais precisa de sua capacidade preditiva em diferentes cenários. Uma das características da validação cruzada com k conjuntos é que esse método
> >
> > (A) <mark style="background:#affad1">considera, na sua versão estratificada, a proporção de exemplos de cada classe quando da geração de subconjuntos mutuamente exclusivos.</mark>
> > (B) divide aleatoriamente registros em treinamento e teste em proporções p e (1-p), respectivamente.
> > (C) gera conjuntos cuja interseção é não vazia, utilizados a cada iteração como conjunto de treino e teste.
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">penaliza os conjuntos de treino com k sorteios aleatórios, de modo a torná-lo equilibrado frente ao conjunto de teste.</mark>
> > (E) produz o conjunto de treinamento a partir de N sorteios aleatórios com reposição a partir dos dados originais.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > No k-fold, os dados se dividem em K partes <span class="g-cond">mutuamente exclusivas</span>; na versão <mark style="background:#fff88f">estratificada</mark>, cada parte mantém a proporção das classes.
> > >
> > > **(B)** é o holdout. **(C)** as partes não se sobrepõem. **(D)** não há "penalização" de treino. **(E)** sorteio com reposição é bootstrap.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Os distratores descrevem outras técnicas de validação: holdout (B) e bootstrap (E).
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Avaliação de modelos: holdout, K-Fold, acurácia, matriz de confusão e MSE]] (`MATERIAS/P2 - Fluência de Dados CD.md:799`; a versão estratificada não está no cofre)
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados CD.md:798-799`
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading, outro ângulo — FGV 2023 RFB (Gerais) Q72 (gab. A, oficial), métricas: recall quando o falso negativo é crítico · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q72]]
>
> > [!question]- 06/11 (mesma captura, sem hora registrada) · Fluência de Dados CD · FGV (TCE SP, 2023, #2690383) — Modelo interpretável em dado tabular com regras complexas: árvore de decisão
> > João precisa criar um modelo interpretável de previsão de cancelamento de serviços com base em dados de cliente, demográficos e de tipo de serviço. Para tanto, João deve considerar que o problema é tabular, com vários atributos e regras de escolha complexas. No contexto de técnicas de classificação, o tipo de algoritmo que João deverá utilizar é:
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">naive bayes;</mark>
> > (B) <mark style="background:#affad1">árvore de decisão;</mark>
> > (C) k-vizinhos mais próximos;
> > (D) rede neural convolucional;
> > (E) máquina de vetores de suporte.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > A <mark style="background:#fff88f">árvore de decisão</mark> é o classificador interpretável por excelência: o caminho raiz → folha é uma regra legível, e lida bem com dado tabular e regras de escolha.
> > >
> > > **(A)** naive bayes supõe atributos independentes e não expressa regras. **(C)** KNN não gera modelo explícito. **(D)** CNN é para imagem e é caixa-preta. **(E)** SVM é pouco interpretável.
> >
> > > [!tip] 💡 Macete
> > > "Interpretável" + "regras" no enunciado = árvore de decisão.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Algoritmos de classificação: KNN, SVM, Naive Bayes e redes neurais]] (`MATERIAS/P2 - Fluência de Dados CD.md:626`)
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados CD.md:626`
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading, outro ângulo — FGV 2023 RFB (Gerais) Q71 (gab. B, oficial), naive Bayes: passos · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q71]]
>
> > [!question]- 06/11 (mesma captura, sem hora registrada) · Fluência de Dados CD · FGV (TCE SP, 2023, #2690382) — Rótulo categórico (cachorro, gato…): tarefa supervisionada de classificação
> > João está trabalhando em um projeto de reconhecimento de animais por imagens, em que o conjunto de dados possui um atributo como rótulo, o qual indica o nome do animal retratado, como "cachorro", "gato", "pássaro" e "peixe". Para treinar o modelo de reconhecimento de imagens de animais, a tarefa de aprendizado supervisionado que João deverá utilizar é:
> >
> > (A) regressão;
> > (B) associação;
> > (C) <mark style="background:#affad1">classificação;</mark>
> > (D) agrupamento;
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">redução de dimensionalidade.</mark>
> >
> > **Marquei:** 🟥 E · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > Com rótulo de <mark style="background:#fff88f">categoria</mark>, a tarefa supervisionada é **classificação**; regressão seria para rótulo numérico.
> > >
> > > **(B)** associação e **(D)** agrupamento são não supervisionados. **(E)** redução de dimensionalidade é técnica de pré-processamento, não tarefa de rotular.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Aprendizado de máquina: tipos de aprendizado e tipos de problema]] (`MATERIAS/P2 - Fluência de Dados CD.md:557`)
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados CD.md:557`
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading, outro ângulo — FGV 2022 SEFAZ-AM (Prova II) Q30 (gab. E, oficial), aprendizado sem rótulos · [[FGV 2022 - SEFAZ-AM - AFTE (Prova II)#Q30]]

### 01/11

> [!calendar]- 📅 01/11/2026 (2 dúvidas · clique para expandir)
> > [!question]- 01/11 · Fluência de Dados [CD] · Treino de regras de associação (estilo FCC, item ilustrativo, sem lastro de prova) — suporte é simétrico, confiança não; FP-Growth não gera candidatos
> > Sobre as medidas de relevância das regras de associação, é correto afirmar que
> >
> > (A) <mark style="background:#affad1">o suporte de X → Y é igual ao de Y → X, mas a confiança das duas regras pode diferir.</mark>
> > (B) a confiança de X → Y usa como denominador o total de transações da base.
> > (C) o suporte mede a probabilidade de Y ser comprado dado que X foi comprado.
> > (D) as regras de associação são uma tarefa de aprendizado supervisionado.
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">o FP-Growth gera explicitamente os conjuntos candidatos a cada nível, como o Apriori.</mark>
> >
> > **Marquei:** 🟥 E (chute `?`) · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > O <mark style="background:#fff88f">suporte</mark> conta as transações que têm X **e** Y, então a regra de ida e a de volta têm o mesmo suporte. A <mark style="background:#fff88f">confiança</mark> divide pelas transações que têm o antecedente, e esse denominador muda quando a regra se inverte. **(B)** erra o denominador (é só quem levou X, não a base toda); **(C)** descreve a confiança, não o suporte; **(D)** erra: é tarefa não supervisionada; **(E)** troca as máquinas: quem gera candidatos a cada nível é o Apriori, e o FP-Growth <mark style="background:rgba(255,0,0,0.25)">não gera candidatos</mark> (usa a FP-Tree e, em geral, duas leituras da base).
> > >
> > > > [!example]- 🧩 Quadro
> > > > | Item | Apriori | FP-Growth |
> > > > | --- | --- | --- |
> > > > | Candidatos | gera a cada nível | **não gera** |
> > > > | Estrutura | listas de candidatos | FP-Tree |
> > > > | Leituras da base | várias, uma por nível | em geral duas |
> > >
> > > > [!warning] ⚠️ Pegadinha da banca
> > > > A banca põe uma característica do Apriori na boca do FP-Growth ("gera candidatos") e inverte o que muda ao virar a regra. Foi chute: antes de marcar, pergunte "quem gera candidatos?".
> > >
> > > > [!info] 🔗 Na matéria
> > > > [[P2 - Fluência de Dados CD#Regras de Associação: Apriori e FP-Growth]] (`MATERIAS/P2 - Fluência de Dados CD.md:699`; lupa em `:707`) · grifado em vermelho
> > > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados CD.md:684-711`
>
> > [!question]- 01/11 · Fluência de Dados [CD] · Treino de pré-processamento (estilo FCC, item ilustrativo, sem lastro de prova) — discretização transforma contínuo em faixas; normalização só muda a escala
> > Converter o atributo numérico "renda mensal" em faixas (baixa, média e alta) é uma operação de pré-processamento chamada
> >
> > (A) <mark style="background:#affad1">discretização.</mark>
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">normalização.</mark>
> > (C) imputação.
> > (D) agregação.
> > (E) redução de dimensionalidade.
> >
> > **Marquei:** 🟥 B (chute `?`) · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > <mark style="background:#fff88f">Discretização</mark> faz o atributo contínuo virar categorias ou faixas. <mark style="background:#fff88f">Normalização</mark> só põe os valores numa escala comum (Min-Max, Z-Score) e eles continuam numéricos, por isso a palavra "numérico" no enunciado não decide: o que decide é o resultado, "faixas". **(C)** imputação preenche valor ausente; **(D)** agregação soma, tira média ou conta e muda a granularidade; **(E)** redução de dimensionalidade tira atributos.
> > >
> > > > [!example]- 🧩 Quadro
> > > > | Operação | O que faz |
> > > > | --- | --- |
> > > > | **Discretização** | contínuo → categorias ou faixas |
> > > > | Normalização | escala comum (Min-Max, Z-Score) |
> > > > | Imputação | estima valor ausente |
> > > > | Agregação | soma, média, contagem; muda a granularidade |
> > > > | Redução de dimensionalidade | menos atributos, preservando os relevantes |
> > >
> > > > [!warning] ⚠️ Pegadinha da banca
> > > > O enunciado cita um atributo "numérico" e puxa a normalização, mas o produto da operação é categórico. Foi chute: leia o que sai (faixas), não o que entra.
> > >
> > > > [!info] 🔗 Na matéria
> > > > [[P2 - Fluência de Dados CD#Bloco B: Data mining, CSV, XML, JSON, CRISP-DM]] (`MATERIAS/P2 - Fluência de Dados CD.md:356`; também `:305`, onde a nota a trata como parte da redução, e `:314`, na transformação do KDD) · grifado em vermelho
> > > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados CD.md:305` e `:352-357`
> >
> > **Prova anterior (17/12 · 28 provas absorvidas):** 🔶 Mesmo tópico, outro ângulo — FGV 2023 RFB Analista (Gerais) Q56 (gab. B, oficial) cobrou redução de dimensionalidade (PCA) na mesma tabela de pré-processamento · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q56]]

### 07/10

> [!calendar]- 📅 07/10/2026 (9 dúvidas · clique para expandir)
> > [!question]- 07/10 (mesma captura, sem hora registrada) · Fluência de Dados (Data Mining) · FGV (Auditor de Controle Externo, TCE-PI, 2025) — Técnicas de detecção de outliers
> > #3235138 FGV - 2025 - Auditor de Controle Externo (TCE-PI)
> > Com relação às técnicas de Detecção de Outliers, analise as afirmativas a seguir e assinale (V) para a verdadeira e (F) para a falsa.
> >
> > ( ) A Distância de Mahalanobis é uma técnica eficaz para detectar outliers em dados multivariados, pois leva em consideração a média e a covariância dos dados, permitindo identificar pontos que são outliers em relação à distribuição conjunta das variáveis.
> > ( ) Modelos de Misturas Gaussianas (GMM) não devem ser utilizados para detectar outliers com distribuições não normais, pois levam em consideração apenas distribuições Gaussianas.
> > ( ) A Transformação Logarítmica é uma técnica comum e eficiente para remover outliers de forma definitiva em conjuntos de dados simétricos e assimétricos.
> >
> > As afirmativas são, respectivamente,
> >
> > (A) V – V – V.
> > (B) <mark style="background:#affad1">V – V – F.</mark>
> > (C) <mark style="background:rgba(163, 67, 31, 0.2)">V – F – F.</mark>
> > (D) F – F – F.
> > (E) F – V – V.
> >
> > **Marquei:** 🟥 C · **Gabarito:** 🟩 B
> > **Obs.:** o comentário do TEC traz só links (Mahalanobis, GMM, transformação logarítmica), sem explicar item a item.
> >
> > > [!success] ✅ Resposta — B
> > > Item I **V**: a <mark style="background:#fff88f">Distância de Mahalanobis</mark> considera <span class="g-comp">média e covariância</span>, por isso serve a dados multivariados. Item III **F**: transformação <mark style="background:#fff88f">reduz assimetria</mark>, mas não é <span class="g-cond">remoção definitiva</span> de outliers.
> > >
> > > Item II **V** pelo gabarito do TEC (marquei F, e foi aí que errei). **(sem fonte confirmada)**: o comentário não explica por que a restrição do GMM a distribuições gaussianas vale como verdadeira; o cofre só tem "modelos probabilísticos" em geral.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Dois itens com cara de armadilha (um com "definitiva", outro com "não devem… apenas") e um deles é a regra da banca, não a intuição: o item II fecha a questão como verdadeiro. Em item longo e negativo, **leia o gabarito como regra da banca** e não pela dedução própria.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Outliers: identificação e tratamento]] — Mahalanobis (linha 418) e transformações (linha 420) já estavam; grifado agora o que a questão testou. **GMM não está no cofre.**
> > > **Fonte:** comentário do TEC (só links) · cofre `MATERIAS/P2 - Fluência de Dados CD.md:418-420`
>
> > [!question]- 07/10 (mesma captura, sem hora registrada) · Fluência de Dados (Data Mining) · FGV (Auditor de Controle Externo, TCE-RR, 2025) — Árvore de decisão, MLP e SVM
> > #3258717 FGV - 2025 - Auditor de Controle Externo (TCE RR)
> > Acerca dos algoritmos de mineração de dados, analise as afirmativas a seguir, e assinale (V) para a verdadeira e (F) para a falsa.
> >
> > (   ) Uma árvore de decisão é um grafo cíclico direcionado em que cada nó é um nó de divisão.
> > (   ) Em uma rede neural artificial multicamadas os neurônios estão conectados a todos os neurônios da camada anterior.
> > (   ) As máquinas de vetores de suporte (SVM - Support Vector Machine) são aplicadas em problemas de classificação nos quais busca-se dividir os dados por meio de um hiperplano.
> >
> > As afirmativas são, respectivamente,
> >
> > (A) V – V – F.
> > (B) V – F – V.
> > (C) F – V – F.
> > (D) <mark style="background:#affad1">F – F – V.</mark>
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">V – V – V.</mark>
> >
> > **Marquei:** 🟥 E · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > **I – F:** árvore de decisão é <mark style="background:#fff88f">hierárquica e acíclica</mark>, e nem todo nó é de divisão (há **raiz, nós internos e folhas**; a folha traz a decisão final). **II – F:** só a **MLP tradicional** tem camadas totalmente conectadas; "multicamadas" é categoria mais ampla (CNN, conexões esparsas). **III – V:** SVM é classificação com <mark style="background:#fff88f">hiperplano de maior margem</mark> entre as classes; os <span class="g-comp">vetores de suporte</span> definem a fronteira.
> >
> > > [!example]- 🧩 Quadro
> > > | Item | Afirmou | Correto |
> > > | --- | --- | --- |
> > > | Árvore de decisão | grafo **cíclico**, todo nó divide | **acíclica**; raiz, internos (testes) e folhas (decisão) |
> > > | Rede multicamadas | conectada a **todos** os da camada anterior | só na MLP densa (*fully connected*); CNN etc. não |
> > > | SVM | hiperplano p/ classificação | certo: maximiza a **margem**; vetores de suporte |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Palavras absolutas ("todos os neurônios", "cada nó é de divisão") sobre uma categoria ampla. O que vale para a MLP tradicional foi estendido a toda rede multicamadas.
> >
> > > [!tip] 💡 Macete
> > > Árvore = **sem ciclo**; "todos conectados" = **MLP densa**, não toda rede; SVM = **hiperplano de maior margem**.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Algoritmos de classificação: KNN, SVM, Naive Bayes e redes neurais]] — SVM (linha 472) e redes neurais "densamente conectadas" (linha 474) já estavam; **árvore de decisão não está no cofre** (entrou pelo comentário do TEC). Nada grifado.
> > > **Fonte:** comentário do TEC · cofre `MATERIAS/P2 - Fluência de Dados CD.md:472-474`
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading, outro ângulo — FGV 2023 RFB (Gerais) Q71 (gab. B, oficial), naive Bayes: passos · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q71]]
>
> > [!question]- 07/10 (mesma captura, sem hora registrada) · Fluência de Dados (Data Mining) · FGV (Analista de Controle Externo, TCE-PE, 2025) — Bootstrap × K-Fold × Holdout
> > #3603549 FGV - 2025 - Analista de Controle Externo (TCE-PE)
> > A Mineração de Dados é a etapa do processo de KDD responsável por extrair modelos de conhecimento a partir dos dados disponíveis. Após a construção desses modelos, é fundamental avaliar sua qualidade. Para garantir uma avaliação imparcial, os dados utilizados na criação do modelo não devem ser os mesmos empregados em sua validação. Assim, o processo de KDD deve utilizar, no mínimo, dois conjuntos distintos de dados: um conjunto de treinamento e um conjunto de testes.
> >
> > Selecione a opção que identifica o método de particionamento de dados em que o “conjunto de treinamento” é gerado por N sorteios aleatórios com reposição a partir do conjunto de dados original (que contém N registros). Já o “conjunto de testes” é composto pelos registros não selecionados para o “conjunto de treinamento”.
> >
> > (A) Holdout.
> > (B) <mark style="background:#affad1">Bootstrap.</mark>
> > (C) Leave-One-Out.
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">K-Fold CrossValidation.</mark>
> > (E) Stratifield K-Fold CrossValidation.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > <mark style="background:#fff88f">Bootstrap</mark>: treino por <span class="g-cond">N sorteios com reposição</span> do conjunto original (N registros); teste = os registros <span class="g-cond">não sorteados</span>.
> > >
> > > **(A)** holdout divide em percentual fixo p (treino) e 1−p (teste), normalmente p > 1/2. **(C)** leave-one-out é o caso de K-Fold em que cada subconjunto tem 1 registro. **(D)** K-Fold: K subconjuntos disjuntos de ~N/K, cada um é teste uma vez, K modelos. **(E)** estratificado: K-Fold que mantém a proporção das classes.
> >
> > > [!example]- 🧩 Quadro
> > > | Método | Como forma treino e teste |
> > > | --- | --- |
> > > | Holdout | uma divisão aleatória, % fixa (p > 1/2 treino) |
> > > | K-Fold | K partes **disjuntas**; cada uma é teste uma vez; K modelos |
> > > | Stratified K-Fold | K-Fold com a **proporção das classes** preservada |
> > > | Leave-One-Out | K-Fold com **1 registro** por parte (caro; amostra pequena) |
> > > | Bootstrap | **N sorteios com reposição**; teste = não sorteados |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > "Com reposição" e "registros não selecionados" são o selo do bootstrap. K-Fold particiona em partes disjuntas, **sem reposição**. Mesmo gesto do erro em #1921415 (hoje): confundir método de reamostragem com método de partição.
> >
> > > [!tip] 💡 Macete
> > > **Reposição → bootstrap. Fatias disjuntas → K-Fold.**
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Avaliação de modelos: holdout, K-Fold, acurácia, matriz de confusão e MSE]] — só **holdout e K-Fold** (linhas 541-542); **bootstrap, leave-one-out e estratificado não estão no cofre** (entraram pelo comentário do TEC). Nada grifado.
> > > **Fonte:** comentário do TEC (Ferlin, 2008) · cofre `MATERIAS/P2 - Fluência de Dados CD.md:539-542`
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading, outro ângulo — FGV 2023 RFB (Gerais) Q72 (gab. A, oficial), métricas: recall quando o falso negativo é crítico · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q72]]
>
> > [!question]- 07/10 (mesma captura, sem hora registrada) · Fluência de Dados (Machine Learning) · FCC (Auditor Fiscal da Receita Estadual, SEFAZ-GO, 2026) — Regressão logística multinomial
> > #3975962 FCC - 2026 - Auditor Fiscal da Receita Estadual (SEFAZ GO)
> > Um sistema de triagem de um órgão estadual classifica contribuintes em “regular”, “indício” e “alto risco” com base em múltiplos indicadores fiscais, com categorias sem ordenação assumida e necessidade de probabilidades por classe. O modelo de regressão logística multinomial estimado no cenário descrito é
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">a estimação de uma probabilidade agregada para o conjunto de classes, obtida por regressão linear dos indicadores fiscais e aplicada às três categorias.</mark>
> > (B) um modelo que impõe ordem natural entre classes (regular < indício < alto risco) por construção dos coeficientes.
> > (C) <mark style="background:#affad1">a probabilidade de cada classe em relação a uma categoria de referência, através do uso de funções logísticas por classe e normalização.</mark>
> > (D) um escore contínuo de risco, proporcional linearmente aos indicadores fiscais, aplicável às três classes.
> > (E) um conjunto de regressões lineares autônomas, uma por classe, assumindo resíduos aproximadamente normais.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > Na multinomial o algoritmo escolhe uma <mark style="background:#fff88f">categoria de referência</mark> (âncora) e estima, por classe, funções logísticas que comparam as chances (log-odds) contra ela; uma <span class="g-cond">normalização</span> (ex.: softmax) faz as probabilidades das classes somarem 1.
> > >
> > > **(A)** não existe probabilidade agregada nem regressão linear para obtê-la. **(B)** ordem imposta é a regressão logística **ordinal**; o enunciado diz "sem ordenação". **(D)** a saída passa pela função logística (limitada a 0-1), não é escore linear. **(E)** regressão linear não serve a classificação (pode dar −20% ou 150%) e o modelo logístico não pressupõe resíduos normais.
> >
> > > [!example]- 🧩 Quadro
> > > | Modelo | Saída | Classes |
> > > | --- | --- | --- |
> > > | Regressão linear | valor contínuo | — |
> > > | Logística (binária) | P(Y=1), entre 0 e 1 | 2 |
> > > | **Multinomial** | P de cada classe vs. **referência** + normalização | 3 ou mais, **sem ordem** |
> > > | Ordinal | P com **ordem natural** entre classes | 3 ou mais, **ordenadas** |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > O nome "regressão" engana: a logística é **classificação**. Quem lê "regressão" e pensa em regressão linear cai na (A), (D) ou (E). O detalhe do enunciado ("sem ordenação assumida") decide entre multinomial e ordinal.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Aprendizado de máquina: tipos de aprendizado e tipos de problema]] — o quadro define **regressão = valor numérico contínuo** (linha 452) e classificação = categoria; **regressão logística e a multinomial não estão no cofre** (entraram pelo comentário do TEC). Nada grifado.
> > > **Fonte:** comentário do TEC (Hastie et al., 2009; Fávero & Belfiore, 2017) · cofre `MATERIAS/P2 - Fluência de Dados CD.md:446-453`
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading (aprendizado de máquina), outro ângulo — FCC 2025 SEFAZ-SP (Específicos) Q79 (gab. D, oficial) cobrou o aprendizado não supervisionado: agrupar contribuintes sem exemplos rotulados é K-means; a regressão logística aparece só como distrator (C), técnica de classificação com histórico de autuações · [[FCC 2025 - SEFAZ-SP - Auditor Fiscal da Receita Estadual (Específicos)#Q79]] — **SEFAZ-AM:** 🔶 Mesmo heading, outro ângulo — FGV 2022 SEFAZ-AM (Prova II) Q30 (gab. E, oficial), aprendizado sem rótulos · [[FGV 2022 - SEFAZ-AM - AFTE (Prova II)#Q30]]
>
> > [!question]- 07/10 (mesma captura, sem hora registrada) · Fluência de Dados (Qualidade e preparação de dados) · FGV (Auditor Fiscal, SEFAZ-PR, 2025) — Dados ausentes: MAR
> > #3401316 FGV - 2025 - Auditor Fiscal (SEFAZ PR)
> > Em uma planilha do Excel contendo dados de uma pesquisa sobre saúde mental, observa-se que a taxa de resposta sobre a severidade da depressão é menor entre os homens em comparação com as mulheres.
> >
> > Considere que a primeira coluna da planilha representa o campo “sexo” e está completamente preenchida, mas há dados ausentes na segunda coluna – “severidade da depressão”.
> >
> > Sabendo que a ausência dessas respostas está relacionada ao sexo dos respondentes (uma variável observável), mas não à severidade em si, assinale a opção que indica como podemos classificar os valores não preenchidos na coluna B da planilha.
> >
> > (A) MCAR – Missing Completely at Random.
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">MNAR – Missing Not at Random.</mark>
> > (C) <mark style="background:#affad1">MAR – Missing at Random.</mark>
> > (D) NAR – Not at Random.
> > (E) NCNAR – Not Completely not at Random.
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > <mark style="background:#fff88f">MAR</mark>: a ausência se explica por <span class="g-cond">outra variável observada</span> (aqui, o sexo, completo), e **não** pela própria severidade. Se dependesse do valor ausente, seria MNAR; se fosse puro acaso para todos, MCAR. **(D)** e **(E)** não são tipos de dado ausente.
> >
> > > [!example]- 🧩 Quadro
> > > | Tipo | A ausência depende de… |
> > > | --- | --- |
> > > | MCAR | de nada: igual probabilidade para todos os casos |
> > > | **MAR** | de **outra variável observada** (sexo) |
> > > | MNAR | da **própria variável ausente** ou de algo **não observado** |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > "Não aleatório" soa como "tem causa", mas MNAR exige causa **na própria variável faltante**. Aqui a causa é observável (sexo): é MAR, apesar do nome "at Random" parecer o contrário.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#-  3 Ciclo de Vida dos Dados: coleta, armazenamento, processamento, compartilhamento, retenção e descarte.]] — tabela "1.5 Tipos de Dados Ausentes" (linhas 147-150): MAR ("outras variáveis observadas") **já estava grifado**.
> > > **Fonte:** comentário do TEC · cofre `MATERIAS/P2 - Fluência de Dados CD.md:148-150`
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo tópico (preparação de dados), outro ângulo — FCC 2025 SEFAZ-SP (Específicos) Q76 (gab. E, oficial) cobrou o tratamento de dados faltantes por análise contextual (imputar por média, mediana ou KNN, ou excluir conforme a criticidade), sem tratar do mecanismo de ausência (MAR) · [[FCC 2025 - SEFAZ-SP - Auditor Fiscal da Receita Estadual (Específicos)#Q76]]
>
> > [!question]- 07/10 (mesma captura, sem hora registrada) · Fluência de Dados (Machine Learning) · FGV (Auditor Fiscal Tributário da Receita Municipal, Pref Cuiabá, 2024) — Erro médio quadrático
> > #3195655 FGV - 2024 - Auditor Fiscal Tributário da Receita Municipal (Pref Cuiabá)
> > Considere dois conjuntos de dados distintos, denotados por C1 e C2, ambos do mesmo tamanho. A cada conjunto foi aplicado o mesmo método de regressão linear. O erro médio quadrático obtido para C1 foi menor do que para C2. Com base no exposto, analise as afirmativas a seguir, e assinale V para a verdadeira e F para a falsa.
> >
> > ( ) O erro médio quadrático é uma métrica típica de erro em problemas de regressão cujo valor varia entre 0 e 1.
> > ( ) Pode-se afirmar que o conjunto de dados C1 está melhor ajustado ao modelo do que o conjunto de dados C2.
> > ( ) Pode-se afirmar que para melhorar o ajuste do conjunto de dados C2 é preciso aumentar seu tamanho.
> >
> > As afirmativas são, respectivamente,
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">F-V-F.</mark>
> > (B) F-F-V.
> > (C) V-F-V.
> > (D) V-V-F.
> > (E) <mark style="background:#affad1">F-F-F.</mark>
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 E
> >
> > > [!success] ✅ Resposta — E
> > > **1 – F:** o MSE é métrica de regressão, mas <span class="g-cond">não fica entre 0 e 1</span>; vale 0 no modelo perfeito e pode passar de 1. **2 – F** (meu erro): só o MSE menor **não permite afirmar** que C1 está melhor ajustado, porque são conjuntos distintos e o valor depende do contexto/escala (comentário: temperatura com MSE 38 × preço de carros com MSE 25.000). **3 – F:** aumentar o tamanho não melhora o ajuste por si; ajuda **adicionar variáveis influentes**.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > "Quanto menor o erro, melhor o ajuste" vale para comparar **modelos no mesmo problema**; a banca trocou isso por "C1 melhor que C2" em conjuntos diferentes. E "mais dados" não é sinônimo de melhor ajuste.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Avaliação de modelos: holdout, K-Fold, acurácia, matriz de confusão e MSE]] — o MSE (linha 546) já traz "menor = melhor" e "não fica obrigatoriamente entre 0 e 1: a escala depende da variável", **já grifado como ⚠️**. Falta o limite da comparação entre conjuntos distintos (entrou pelo comentário).
> > > **Fonte:** comentário do TEC · cofre `MATERIAS/P2 - Fluência de Dados CD.md:546`
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading, outro ângulo — FGV 2023 RFB (Gerais) Q72 (gab. A, oficial), métricas: recall quando o falso negativo é crítico · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q72]]
>
> > [!question]- 07/10 (mesma captura, sem hora registrada) · Fluência de Dados (Machine Learning) · FADESP (Auditor Fiscal de Receitas Estaduais, SEFA-PA, 2026) — Overfitting: viés e variância
> > #3879019 FADESP - 2026 - Auditor Fiscal de Receitas Estaduais (SEFA PA)
> > Em aprendizado de máquina supervisionado, o fenômeno overfitting ocorre quando o modelo apresenta
> >
> > (A) alto viés e baixa variância, com acurácia em treino inferior à observada em teste.
> > (B) baixo viés e baixa variância, com acurácia em treino superior à observada em validação.
> > (C) alto viés e alta variância, com acurácia em validação superior à observada em treino.
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">baixa variância, com acurácia em treino superior à observada em teste.</mark>
> > (E) <mark style="background:#affad1">baixo viés e alta variância, com acurácia em teste inferior à observada em treino.</mark>
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 E
> >
> > > [!success] ✅ Resposta — E
> > > <mark style="background:#fff88f">Overfitting = baixo viés + alta variância</mark>: o modelo se ajustou ao treino (viés baixo), mas decorou o ruído e não generaliza (variância alta); a acurácia em **teste fica abaixo** da de treino.
> > >
> > > **(D)** meu erro: o "erro fatal" é dizer **baixa variância**; a marca do overfitting é a variância alta. **(A)** alto viés + baixa variância é **underfitting**. **(B)** baixo viés + baixa variância é o **modelo ideal**. **(C)** alto viés + alta variância não é a definição de overfitting.
> >
> > > [!example]- 🧩 Quadro
> > > | Problema | Descrição | Desempenho | Causa |
> > > | --- | --- | --- | --- |
> > > | **Underfitting** (subajuste) | modelo simples demais | ruim no treino **e** no teste | **alto viés**, baixa variância |
> > > | **Overfitting** (sobreajuste) | complexo demais; "decora" o treino, incluindo o ruído | ótimo no treino, ruim no teste | baixo viés, **alta variância** |
> > >
> > > Viés (bias) = erro por suposições simplistas (não captura a complexidade). Variância = erro por excesso de complexidade (sensível ao treino, não generaliza). O modelo ideal tem bom desempenho em treino **e** teste: equilíbrio entre viés e variância (material de estudo, seção 3.8).
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A banca mistura **os dois eixos** (viés/variância e treino/teste) em pares trocados: (A) é o underfitting, (B) o ideal, (D) corta o viés e erra a variância. Decore o par completo, não metade.
> >
> > > [!tip] 💡 Macete
> > > **OVER decorou: viés baixo, VARIÂNCIA ALTA.** **UNDER nem aprendeu: VIÉS ALTO, variância baixa.**
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Overfitting e underfitting]] — a nota traz o comportamento **treino × dados novos**, mas **não traz viés × variância** (entrou pelo comentário do TEC e pelo material 3.8).
> > > **Fonte:** comentário do TEC (Hastie et al., 2009; Faceli et al., 2021) · material de estudo do Pedro (seção 3.8, imagem) · cofre `MATERIAS/P2 - Fluência de Dados CD.md:509-519`
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** ✅ Condiz — a FCC 2026 SEFAZ-MT (FTE, Específicos) Q24 (gab. A, preliminar) cobrou o mesmo conceito: desempenho alto no treino e queda em dados novos é overfitting (baixa generalização); a Q67 de Gerais (gab. D) também · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q24]]
>
> > [!question]- 07/10 (mesma captura, sem hora registrada) · Fluência de Dados (Machine Learning) · FGV (Auditor Fiscal da Receita Federal, RFB, 2023) — Algoritmo dos passos: Naive Bayes
> > #2346889 FGV - 2023 - Auditor Fiscal da Receita Federal do Brasil
> > No contexto dos algoritmos utilizados em análise de dados, considere os passos a seguir:
> >
> > 1. recebe os dados de treinamento como entrada, que incluem atributos e categorias;
> > 2. calcula a probabilidade de cada categoria ocorrer com base na quantidade de exemplos de cada categoria no conjunto de dados;
> > 3. calcula a probabilidade condicional para cada atributo, ou seja, a probabilidade de um atributo dada uma categoria;
> > 4. para uma nova entrada, calcula a probabilidade de cada categoria dada a entrada;
> > 5. seleciona a categoria com a maior probabilidade condicional como a previsão para a nova entrada;
> > 6. repete os passos 4 e 5 para todas as entradas desconhecidas.
> >
> > Assinale o algoritmo que é implementado nos passos acima.
> >
> > (A) Regressão Logística.
> > (B) <mark style="background:#affad1">Naive Bayes.</mark>
> > (C) K-Means.
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">Random Forest.</mark>
> > (E) Regressão Linear.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > <mark style="background:#fff88f">Naive Bayes</mark>: estima P(categoria) por contagem e P(atributo | categoria), e para a nova entrada escolhe a categoria de **maior probabilidade** (produto das condicionais, assumindo atributos independentes).
> > >
> > > **(D)** Random Forest é um **conjunto de árvores de decisão** (amostras aleatórias, voto majoritário ou média). **(C)** K-Means é agrupamento. **(A)** logística modela P por função sigmoide, não conta categorias. **(E)** regressão linear ajusta Y = β0 + β1X1 + … minimizando o quadrado dos resíduos.
> >
> > > [!example]- 🧩 Quadro
> > > | | Naive Bayes | K-Means |
> > > | --- | --- | --- |
> > > | Tipo | **classificação** | **agrupamento** |
> > > | Suposição | atributos **independentes** | nenhuma |
> > > | Objetivo | maximizar a probabilidade condicional | minimizar a distância quadrática |
> > > | Centroides | não | sim |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > "Probabilidade condicional" e "categoria de maior probabilidade" são o selo do Naive Bayes. Floresta aleatória não calcula probabilidade por contagem de categorias.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Algoritmos de classificação: KNN, SVM, Naive Bayes e redes neurais]] — o Naive Bayes **em passos** (linhas 476-478) **já estava**, grifado agora; **Random Forest não está no cofre** (entrou pelo comentário).
> > > **Fonte:** comentário do TEC (Webb et al., 2005) · cofre `MATERIAS/P2 - Fluência de Dados CD.md:473-478`
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🟰 É a própria questão da prova — FGV 2023 RFB (Gerais) Q71 (gab. B, oficial), naive Bayes: passos · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q71]]; você marcou D (Random Forest), o mesmo distrator; registro e gabarito batem
>
> > [!question]- 07/10 (mesma captura, sem hora registrada) · Fluência de Dados (Treinamento e avaliação de modelos) · FADESP (Fiscal de Receitas Estaduais, SEFA-PA, 2022) — Holdout
> > #1921415 FADESP - 2022 - Fiscal de Receitas Estaduais (SEFA PA)
> > Considerando-se as estratégias para treinamento, validação e teste nas análises preditivas, a estratégia que pressupõe a criação de dois subconjuntos de dados disjuntos, a partir do conjunto de dados disponível para uso na indução do modelo, em que um dos subconjuntos será usado para treinamento (indução) do modelo preditivo e o segundo, para teste após o término de treinamento e, consequentemente, para aplicação das medidas de avaliação do modelo, é
> >
> > (A) resubstituição.
> > (B) <mark style="background:#affad1">holdout.</mark>
> > (C) validação cruzada.
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">bootstrap.</mark>
> > (E) validação cruzada leave-one-out.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > <mark style="background:#fff88f">Holdout</mark>: <span class="g-cond">dois subconjuntos disjuntos</span>, um para treino (indução) e outro para teste; proporções usuais **70/30 ou 60/40**.
> > >
> > > **(A)** resubstituição: treino e teste são **idênticos**. **(C)** validação cruzada: em algum momento **todos** os dados servem de teste. **(D)** bootstrap: **reamostragem** que gera um novo conjunto a partir do original. **(E)** leave-one-out: n−1 para treino e 1 para teste, repetindo.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > "Dois subconjuntos disjuntos" = holdout. Bootstrap também separa treino e teste, mas por **reamostragem**, não por partição única. Par do erro em #3603549 (hoje): troquei os dois métodos nos dois sentidos.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Avaliação de modelos: holdout, K-Fold, acurácia, matriz de confusão e MSE]] — o holdout (linha 541) já diz "subconjuntos distintos, treinamento e teste"; os percentuais 70/30 e 60/40 e **resubstituição, bootstrap e leave-one-out não estão no cofre**.
> > > **Fonte:** comentário do TEC · cofre `MATERIAS/P2 - Fluência de Dados CD.md:541`
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading, outro ângulo — FGV 2023 RFB (Gerais) Q72 (gab. A, oficial), métricas: recall quando o falso negativo é crítico · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q72]]

### 29/09

> [!calendar]- 📅 29/09/2026 (6 dúvidas · clique para expandir)
> > [!question]- 29/09 (mesma captura, sem hora registrada) · Fluência de Dados (Governança e Qualidade de Dados) · FGV (Analista Legislativo, ALEGO, 2026) — Categorias da qualidade de dados
> > #3822377 FGV - 2026 - Analista Legislativo (ALEGO)
> > A importância da qualidade dos dados é um dos fundamentos da Ciência da Dados, é essencial nos projetos desenvolvidos na ALEGO. Tais características são bem delineadas e classificadas na literatura e, em essência, servem de indicadores para avaliar quais conjuntos de dados são importantes ou não para um determinado estudo.
> >
> > A classificação das características básicas da qualidade de dados são, respectivamente,
> >
> > (A) <mark style="background:#affad1">intrínseca, contextual, representacional e acessibilidade, apenas.</mark>
> > (B) encontrável, acessível, interpolável e reusável, apenas.
> > (C) contextualização, completude e acurácia, apenas.
> > (D) consistência, singularidade e relevância, apenas.
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">completude, acurácia e acessibilidade, apenas.</mark>
> >
> > **Marquei:** 🟥 E · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > A qualidade de dados se classifica em **quatro categorias**: <mark style="background:#fff88f">intrínseca, contextual, representacional e acessibilidade</mark> (Wang & Strong; DAMA-DMBOK). **Acurácia** e **completude** são **dimensões** que ficam dentro das categorias, não categorias.
> > > 
> > > **(B)** são os princípios FAIR (Findable, Accessible, Interoperable, Reusable), e ainda troca "interoperável" por "interpolável". **(C)** e **(D)** listam só dimensões soltas. **(E)** mistura duas dimensões (completude, acurácia) com uma categoria (acessibilidade).
> >
> > > [!example]- 🧩 Quadro
> > > | Categoria | Avalia | Dimensões |
> > > | --- | --- | --- |
> > > | Intrínseca | o dado em si | acurácia, objetividade, credibilidade, reputação |
> > > | Contextual | adequação à tarefa | relevância, valor agregado, tempestividade, completude |
> > > | Representacional | formato e sentido | interpretabilidade, facilidade de entendimento, consistência de representação |
> > > | Acessibilidade | chegar ao dado | acessibilidade, segurança de acesso |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Trocar o **nível**: lista dimensões (acurácia, completude, consistência) onde a pergunta pede as categorias. Outro distrator é o FAIR, que é de dados científicos/abertos e não é a classificação de qualidade.
> >
> > > [!tip] 💡 Macete
> > > Quatro grupos = I-C-R-A (Intrínseca, Contextual, Representacional, Acessibilidade); o que tiver nome de métrica (acurácia, completude, unicidade) é dimensão, não grupo.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Dimensões de qualidade de dados]] — o cofre só diz "quatro categorias de dimensões" e não as nomeia; **não está no cofre** (entrou pelo comentário do TEC), então nada foi grifado.
> > > **Fonte:** comentário do TEC (DAMA-DMBOK 2; Wang & Strong, 1996) · cofre `MATERIAS/P2 - Fluência de Dados CD.md:221`
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading (Dimensões de qualidade de dados), outro ângulo — FCC 2026 ISS Manaus (Específicos) Q14 (gab. C, preliminar), qualidade de dados cadastrais · [[FCC 2026 - ISS Manaus - AFTM (Específicos)#Q14]].
>
> > [!question]- 29/09 (mesma captura, sem hora registrada) · Fluência de Dados (Governança e Qualidade de Dados) · FGV (CNU, 2025) — Dados ausentes: MCAR × MAR × MNAR
> > #3645035 FGV - 2025 - Servidor Público Federal (CNU)
> > A tipologia sobre mecanismos de dados faltantes, estabelecida por Rubin (1976), define diferentes tratamentos estatísticos adequados no tratamento de tais dados.
> >
> > Uma equipe de analistas do governo federal está tratando os dados de uma pesquisa aplicada a jornalistas, comunicadores institucionais e profissionais da imprensa. O objetivo do estudo é entender como a cobertura de temas sociais evoluiu nos veículos de comunicação entre 2022 e 2024.
> >
> > Durante o tratamento da base, dois padrões de ausência chamaram atenção:
> >
> > • parte dos respondentes deixou em branco a variável “tempo de leitura semanal de portais de notícia”, o que ocorreu com mais frequência entre comunicadores de áreas como cultura, entretenimento e arte;
> > • parte dos respondentes deixou em branco a variável “data de início da carreira”, o que ocorreu com mais frequência nos respondentes com menor tempo de atuação profissional.
> >
> > Considerando essa pesquisa, os analistas podem concluir que tais dados ausentes:
> >
> > (A) são do tipo omissos completamente ao acaso (missing completely at random – MCAR), pois os respondentes omitiram espontaneamente suas respostas e, portanto, devem ser excluídos da base de dados sem impacto estatístico;
> > (B) irão enviesar os resultados da pesquisa, a despeito de serem classificados como MCAR, MNAR ou MAR, e, portanto, devem ser excluídos da base de dados, bem como as demais informações fornecidas pelos respectivos respondentes;
> > (C) são do tipo omissos completamente ao acaso (missing completely at random – MCAR), pois não dependem de qualquer variável observável ou não observável e, portanto, podem ser estimados conforme as técnicas de imputação apropriadas;
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">são do tipo omissos não aleatoriamente (missing not at random – MNAR), pois a ausência depende do próprio valor faltante, e, portanto, devem ser excluídos da base de dados, bem como as demais informações fornecidas pelos respectivos respondentes;</mark>
> > (E) <mark style="background:#affad1">são do tipo dados omissos aleatoriamente (missing at random – MAR), pois a ausência está relacionada a outras variáveis observadas, como área de atuação e tempo de carreira, e, portanto, podem ser estimados conforme as técnicas de imputação apropriadas.</mark>
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 E
> >
> > > [!success] ✅ Resposta — E
> > > Nos dois casos a ausência pode ser explicada por **outra variável que a base tem** (área de atuação; tempo de carreira) → <mark style="background:#fff88f">MAR</mark>. MAR é <span class="g-cond">ignorável</span> e admite <span class="g-comp">imputação</span> (múltipla, modelagem), não exclusão.
> > > 
> > > **(D)** define o MNAR certo, mas o caso não é esse: nenhuma ausência depende do **próprio valor** que faltou, e ainda manda excluir os respondentes. **(A)** e **(C)** dizem MCAR, mas a ausência tem padrão (área, tempo de carreira). **(B)** generaliza que qualquer mecanismo enviesa e manda excluir.
> >
> > > [!example]- 🧩 Quadro
> > > | Mecanismo | A ausência depende de… | Ignorável? | Tratamento |
> > > | --- | --- | --- | --- |
> > > | MCAR | de nada | sim | exclusão, imputação simples |
> > > | MAR | **outra variável observada** | sim | imputação múltipla, modelagem |
> > > | MNAR | do **próprio valor** faltante (ou de variável não observada) | não | modelar o padrão de ausência |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Alternativas com **definição correta aplicada ao caso errado**: (D) descreve MNAR direito, mas o enunciado dá exemplos de MAR. Toda vez que o enunciado citar "mais frequente entre [grupo]", a ausência tem relação com uma variável observada.
> >
> > > [!tip] 💡 Macete
> > > Pergunte: "outra coluna que eu tenho prevê a falta?" Sim → MAR; não, é sorte → MCAR; só o próprio valor explica → MNAR.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD]] — seção 1.5 Tipos de Dados Ausentes (tabela MCAR/MAR/MNAR, `:142-145`, sem heading próprio) — já cobre a definição; grifei agora o núcleo do MAR.
> > > **Fonte:** comentário do TEC · cofre `MATERIAS/P2 - Fluência de Dados CD.md:144`
>
> > [!question]- 29/09 (mesma captura, sem hora registrada) · Fluência de Dados (Governança e Qualidade de Dados) · FGV (Auditor do Estado, CAGE RS, 2025) — Governança de dados centralizada
> > #3227972 FGV - 2025 - Auditor do Estado (CAGE RS)
> > Em uma estrutura de governança de dados centralizada, é comum que
> >
> > (A) <mark style="background:#affad1">um único departamento, geralmente TI, seja responsável pela gestão e pelo controle dos dados da organização.</mark>
> > (B) a responsabilidade pela governança de dados seja dividida igualmente entre todas as equipes.
> > (C) <mark style="background:rgba(163, 67, 31, 0.2)">as decisões de dados sejam tomadas de maneira colaborativa entre diferentes departamentos.</mark>
> > (D) as tomadas de decisões relacionadas aos dados sejam totalmente distribuídas e autônomas.
> > (E) não haja uma política formal para a gestão de dados.
> >
> > **Marquei:** 🟥 C · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > Na governança **centralizada** <mark style="background:#fff88f">uma única unidade (geralmente a TI)</mark> define e controla a organização e o gerenciamento dos dados. Decisão colaborativa entre departamentos é a governança <span class="g-comp">compartilhada</span> (só áreas internas); com participantes também <span class="g-comp">externos</span>, é a <span class="g-comp">colegiada</span>.
> > > 
> > > **(B)**, **(C)** e **(D)** descrevem modelos compartilhados/distribuídos. **(E)** está errada em qualquer modelo: todos têm política formal.
> >
> > > [!example]- 🧩 Quadro
> > > | Modelo | Quem decide | Composição |
> > > | --- | --- | --- |
> > > | Centralizada | uma unidade central (em geral TI) | um só departamento |
> > > | Compartilhada | equipe de vários departamentos | só internos |
> > > | Colegiada | vários departamentos, com diretrizes gerais e cada setor cuida do seu | internos **e externos** |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A banca descreve a compartilhada ("colaborativa entre departamentos") e chama de centralizada. A palavra que decide é **"único"** departamento.
> >
> > > [!tip] 💡 Macete
> > > Centralizada = **um** manda; compartilhada = **vários internos** decidem juntos; colegiada = vários, **com gente de fora**.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Governança colegiada]] — a colegiada está no cofre; **centralizada e compartilhada não estão** (entraram pelo comentário do TEC), nada foi grifado.
> > > **Fonte:** comentário do TEC (DAMA-DMBOK 2) · cofre `MATERIAS/P2 - Fluência de Dados CD.md:172`
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo tópico, outro ângulo — a FCC 2026 SEFAZ-CE Q67 (gab. E, preliminar) cobrou a rastreabilidade na governança de IA e trouxe a governança centralizada só como distrator, na alternativa (A) · [[FCC 2026 - SEFAZ-CE - Auditor Fiscal 1ª Classe (Específicos)#Q67]] · E a FCC 2025 SEFAZ-SP (Específicos) Q80 (gab. B, oficial) cobrou outro ângulo da governança: comitê com representantes de várias áreas é governança colegiada; a centralizada aparece só como distrator (C) (🔶) · [[FCC 2025 - SEFAZ-SP - Auditor Fiscal da Receita Estadual (Específicos)#Q80]]
>
> > [!question]- 29/09 (mesma captura, sem hora registrada) · Fluência de Dados (Governança e Qualidade de Dados) · FGV (Analista Administrativo, TCE-RR, 2025) — Dimensão de qualidade: tempo de resposta e acesso
> > #3251573 FGV - 2025 - Analista Administrativo (TCE-RR)
> > O guia DAMA-DMBOK® prevê onze dimensões de Qualidade de Dados que devem ser atingidas para considerar um dado de qualidade. As dimensões recomendadas pelo guia são: acuracidade, completude, consistência, valor corrente, precisão, privacidade, razoabilidade, integridade referencial, em tempo adequado, unicidade e validade.
> >
> > A dimensão que indica se o tempo de resposta e acesso aos dados é satisfatório para os requisitos de uso é a
> >
> > (A) <mark style="background:#affad1">performance.</mark>
> > (B) manutenibilidade.
> > (C) unicidade.
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">disponibilidade.</mark>
> > (E) confiabilidade.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > <mark style="background:#fff88f">Performance</mark> mede o <span class="g-cond">tempo de resposta e de acesso</span> aos dados nos sistemas e se as métricas são razoáveis para o uso. **(D)** disponibilidade diz respeito ao sistema estar no ar quando necessário, não à velocidade do acesso. **(B)** é manutenção de sistemas; **(C)** é dado duplicado; **(E)** é dado íntegro e adequado ao contexto.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A banca dá o gabarito por "performance" com base no comentário do TEC, mas a lista de onze dimensões do próprio enunciado **não traz** "performance": a questão pede pelo conceito ("tempo de resposta"), não pela lista. Aqui prevalece a leitura do enunciado: velocidade de acesso = performance; sistema no ar = disponibilidade.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Dimensões de qualidade de dados]] — a dimensão performance **não está no cofre** (entrou pelo comentário do TEC), nada foi grifado.
> > > **Fonte:** comentário do TEC · cofre `MATERIAS/P2 - Fluência de Dados CD.md:221`
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading (Dimensões de qualidade de dados), outro ângulo — FCC 2026 ISS Manaus (Específicos) Q14 (gab. C, preliminar), qualidade de dados cadastrais · [[FCC 2026 - ISS Manaus - AFTM (Específicos)#Q14]].
>
> > [!question]- 29/09 (mesma captura, sem hora registrada) · Fluência de Dados (Governança e Qualidade de Dados) · FGV (Auditor de Controle Externo, TCE-PA, 2024) — Área do DMBOK: dados mestres
> > #3046640 FGV - 2024 - Auditor de Controle Externo (TCE-PA)
> > O DMBOK é estruturado em torno de onze (11) áreas de conhecimento do Framework de Gerenciamento de Dados DAMA-DMBOK. Essas áreas descrevem o escopo e o contexto de diversos conjuntos de atividades de gerenciamento de dados, e nelas estão incorporados os objetivos e princípios fundamentais do gerenciamento de dados.
> >
> > A área do conhecimento que inclui a reconciliação e a manutenção contínuas dos dados críticos, compartilhados e essenciais para permitir o uso consistente entre sistemas da versão mais precisa, oportuna e relevante da verdade sobre entidades empresariais essenciais é a
> >
> > (A) Governança de Dados.
> > (B) Segurança de Dados.
> > (C) <mark style="background:#affad1">Referência e Dados Mestres.</mark>
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">Integração e Interoperabilidade de Dados.</mark>
> > (E) Data Warehouse e Business Intelligence.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > <mark style="background:#fff88f">Referência e Dados Mestres</mark>: <span class="g-cond">reconciliação e manutenção contínuas</span> de dados críticos compartilhados, para que todos os sistemas usem a <span class="g-cond">versão mais precisa, oportuna e relevante da verdade</span> sobre as entidades essenciais.
> > > 
> > > **(D)** Integração e Interoperabilidade trata de **movimentação e consolidação** de dados entre bases, sistemas e organizações, não da versão única e confiável. **(A)** dá direção e direitos de decisão; **(B)** privacidade e confidencialidade; **(E)** dados de apoio à decisão, análise e relatórios.
> >
> > > [!example]- 🧩 Quadro
> > > | Área | O que faz |
> > > | --- | --- |
> > > | Dados Mestres e de Referência | mantém a **versão única da verdade** das entidades essenciais |
> > > | Integração e Interoperabilidade | **move e consolida** dados entre sistemas |
> > > | Governança | direitos de decisão sobre os dados |
> > > | Segurança | privacidade, confidencialidade, acesso adequado |
> > > | DW e BI | dados para decisão, análise e relatórios |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > "Uso consistente entre sistemas" lembra integração, mas o núcleo é **reconciliar e manter a versão mais precisa** ("verdade") das entidades: isso é dado mestre.
> >
> > > [!tip] 💡 Macete
> > > Integração = **transporta**; dado mestre = **decide qual versão vale**.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#- 6 DMBOK: áreas de conhecimento, governança, arquitetura de dados, metadados, qualidade, segurança e master data.]] — tabela das áreas (linha 10, `:260`); grifado agora.
> > > **Fonte:** comentário do TEC · cofre `MATERIAS/P2 - Fluência de Dados CD.md:260`
>
> > [!question]- 29/09 (mesma captura, sem hora registrada) · Fluência de Dados (Governança e Qualidade de Dados) · FGV (Analista em Gestão Municipal, Pref SJC, 2024) — Dimensão: dados representam a vida real
> > #2773076 FGV - 2024 - Analista em Gestão Municipal (Pref SJC)
> > As dimensões de qualidade de dados discutidas no DAMA- DMBOK2 descrevem características mensuráveis dos dados que ajudam a definir seus requisitos de qualidade.
> >
> > A dimensão que se refere ao grau em que os dados representam corretamente entidades da “vida real” é denominada
> >
> > (A) validity.
> > (B) <mark style="background:#affad1">accuracy.</mark>
> > (C) <mark style="background:rgba(163, 67, 31, 0.2)">consistency.</mark>
> > (D) uniqueness.
> > (E) completeness.
> >
> > **Marquei:** 🟥 C · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > <mark style="background:#fff88f">Accuracy (precisão/acurácia)</mark>: grau em que os dados descrevem corretamente o objeto ou evento do <span class="g-cond">mundo real</span>. Difícil de medir sem uma fonte verificada como correta (sistema de registro, fonte confiável).
> > > 
> > > **(C)** consistency é a ausência de diferença entre duas ou mais representações da mesma coisa, sem olhar o mundo real. **(A)** validity é conformidade com sintaxe, formato, tipo, intervalo. **(D)** uniqueness: nenhuma instância registrada mais de uma vez. **(E)** completeness: proporção de dados presentes em relação ao potencial de 100%.
> >
> > > [!example]- 🧩 Quadro
> > > | Dimensão | Pergunta que responde |
> > > | --- | --- |
> > > | Accuracy | reflete o mundo real? |
> > > | Validity | obedece a sintaxe/formato/intervalo? |
> > > | Consistency | duas representações da mesma coisa batem? |
> > > | Uniqueness | está registrada só uma vez? |
> > > | Completeness | está tudo que devia estar? |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Consistência e acurácia se confundem: consistência compara **dados com dados** (ou com a definição); acurácia compara **dado com a realidade**. O dado pode ser consistente nos dois sistemas e errado nos dois.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados CD#Dimensões de qualidade de dados]] — cita acurácia, completude, consistência, tempestividade e unicidade só de nome; as **definições de cada dimensão não estão no cofre** (entraram pelo comentário do TEC), nada foi grifado.
> > > **Fonte:** comentário do TEC (DAMA-DMBOK 2, cap. 13) · cofre `MATERIAS/P2 - Fluência de Dados CD.md:221`
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading (Dimensões de qualidade de dados), outro ângulo — FCC 2026 ISS Manaus (Específicos) Q14 (gab. C, preliminar), qualidade de dados cadastrais · [[FCC 2026 - ISS Manaus - AFTM (Específicos)#Q14]].

### 21/09

> [!calendar]- 📅 21/09/2026 (1 dúvida · clique para expandir)
> > [!question]- 21/09 22:12 · Fluência de Dados (Ferramentas de BI e Visualização de Dados) · FCC (Auditor Fiscal Tributário, Pref J Guararapes) — Ferramenta de BI para análise em tempo real
> > #3116008 FCC - 2024 - Auditor Fiscal Tributário (Pref J Guararapes)
> > Uma prefeitura, que possui grandes volumes de dados provenientes de várias fontes, busca otimizar a gestão de dados relacionados a serviços públicos, como saúde, educação e transporte. Para realizar análises em tempo real desses dados provenientes de várias fontes essa prefeitura deve usar a ferramenta de Business Intelligence (BI)
> > (A) Data Warehouse.
> > (B) OLAP (Online Analytical Processing).
> > (C) ETL (Extract, Transform, Load).
> > (D) Microsoft Access.
> > (E) QlikView.
> >
> > **Marquei:** B · **Gabarito:** E
> > **Obs.:** resposta de colegas do TEC — QlikView é BI conhecida por análise associativa, em memória, com dashboards interativos e conexão a diversas fontes; consegue lidar com grandes volumes e se integrar a tecnologias de Big Data.
> >
> > > [!success] Resposta
> > > A pergunta pede uma **ferramenta** de BI, ou seja, um produto pronto para análise em tempo real de várias fontes — é o que o QlikView é. As outras alternativas são conceitos/componentes, não produtos: OLAP é o modelo de análise multidimensional (o "como"), Data Warehouse é o repositório dos dados, ETL é o processo de extração/transformação/carga — nenhum deles é, sozinho, "a ferramenta" que a prefeitura contrataria. Access (D) é SGBD de uso pessoal, não ferramenta de BI para grande volume.
> > >
> > > **Pegadinha:** a banca troca o componente técnico (OLAP, DW, ETL) pelo produto final (QlikView, Power BI, Tableau).
> > >
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados BD.md:297` (Business Intelligence e Analytics) e `:180` (OLAP). O nome "QlikView" como exemplo de ferramenta não está no cofre; a distinção conceito × ferramenta é do professor/análise, não do cofre.

## 📎 Anotações antigas (por banca)

*(Anotações de antes do formato atual, guardadas sem edição. As entradas novas vão em 💭 Dúvidas respondidas.)*

> [!note]- CEBRASPE
> - A <font color="#ff0000">regressão</font> tem como objetivos a CESP:
> <mark style="background:rgba(240, 200, 0, 0.2)">Controle</mark>
> <mark style="background:rgba(240, 200, 0, 0.2)">Estimação</mark>
> <mark style="background:rgba(240, 200, 0, 0.2)">Sumarização</mark>
> <mark style="background:rgba(240, 200, 0, 0.2)">Predição</mark>
>
> - Os <font color="#ff0000">comentários</font> que adicionamos em nosso arquivo JSON <mark style="background:rgba(240, 200, 0, 0.2)">são incluídos no objeto JSON.</mark> Em outras palavras, os comentários **são tratados como dados.**

> [!note]- FGV
> - <font color="#ff0000">Errado</font>. A questão inverteu os conceitos nos itens I e II
> I. ~~Reuso e redistribuição~~ (Disponibilidade e acesso): os dados precisam estar disponíveis integralmente, devendo estar em um formato conveniente e modificável e sob custo não maior que um custo razoável de reprodução.
> II. ~~Disponibilidade e acesso~~ (Reuso e redistribuição): os dados precisam ser fornecidos em condições de reuso e redistribuição, podendo ser recombinados com outros dados.
