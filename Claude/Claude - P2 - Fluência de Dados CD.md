---
materia: P2 - Fluência de Dados CD
tipo: gemini-resumos
tags:
---

# 🤖 Resumos Claude: [[P2 - Fluência de Dados CD]]

## 💭 Dúvidas respondidas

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
