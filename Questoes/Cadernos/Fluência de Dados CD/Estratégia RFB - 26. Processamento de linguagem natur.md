---
tipo: caderno-estrategia
data: 2026-12-20
idCaderno: 951090573
caderno: "Estratégia RFB · 26. Processamento de linguagem natur"
materia: Fluência de Dados CD
questoes: 30
banca: "FGV"
bancas: {"FGV": 30}
ano_min: 2022
ano_max: 2025
fiscal_pct: 10
fonte: "inbox/RFB/Fluencia-Dados/md/26. Processamento de linguagem natur.md"
pontos: "[[Questoes/Cadernos/Fluência de Dados CD/Estratégia RFB - 26. Processamento de linguagem natur]]"
---
# Caderno — Estratégia RFB · 26. Processamento de linguagem natur

Questões FGV do PDF do curso (`inbox/RFB/Fluencia-Dados/md/26. Processamento de linguagem natur.md`), gravadas por `PY/estrategia-caderno.py`. Não edite à mão: regerar sobrescreve. Gabarito do próprio PDF. O heading de cada questão está na tabela do fim (o /simulado e o /caderno só sorteiam as que estão nela; ⚠️ = depende de figura ou tem fórmula quebrada na extração, fora da tabela).

Questões: 30. No mapa de headings: 30.

## Representação de texto: Semântica Vetorial, BoW, TF-IDF e N-Gramas (6)

### Q1 · #7125010519 · FGV CAGE-RS 2025 · sem resposta

*CAGE-RS* · p. 97

No contexto de Processamento de Linguagem Natural, a técnica de word embeddings é

- **A)** uma representação vetorial de palavras em um espaço de baixa dimensão, que preserva relações semânticas entre elas. ✅
- **B)** um método de classificação que utiliza árvores de decisão para analisar o contexto das palavras.
- **C)** um modelo probabilístico que calcula a probabilidade condicional de uma sequência de palavras.
- **D)** uma técnica de visualização que organiza frases em categorias predefinidas.
- **E)** um tipo de filtragem de dados que remove palavras irrelevantes de um texto.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (a) Correto. Word embeddings representam palavras como vetores em espaço de baixa
> dimensão, capturando similaridades e relações semânticas (Ex: “rei” próximo de “rainha”).
> (b) Errado. Árvores de decisão são técnicas de classificação; não definem a representação
> vetorial contínua típica de embeddings.
> (c) Errado. Probabilidade condicional de sequências descreve modelos de linguagem (Ex: n-
> gram/LM), não a técnica de mapear palavras para vetores.
> (d) Errado. Visualização/categorização de frases não é o objetivo de embeddings, que focam
> em representar palavras numericamente.
> (e) Errado. Remoção de palavras irrelevantes é pré-processamento (stopwords/filtragem), não
> criação de vetores semânticos.

### Q2 · #7642229665 · FGV TCE-PI 2025 · sem resposta

*TCE-PI* · p. 97

Um conceito fundamental na modelagem probabilística de sequências de palavras é o de n-
grama. Com relação a esse conceito, analise as afirmativas a seguir e assinale (V) para a
verdadeira e (F) para a falsa.
( ) Um modelo bigrama assume a aproximação de que a probabilidade da próxima palavra em
uma frase, considerando todas as palavras anteriores, é dada pela probabilidade condicional
apenas da palavra imediatamente anterior.
( ) O modelo trigrama é também conhecido como modelo de Markov de terceira ordem.

( ) O cálculo de probabilidades em modelos n-grama é geralmente realizado utilizando
logaritmos para evitar o fenômeno do underflow numérico.
As afirmativas são, respectivamente,

- **A)** V – F – F.
- **B)** V – V – F.
- **C)** F – V – F.
- **D)** F – V – V.
- **E)** V – F – V. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (V) Essa é exatamente a definição de modelo bigrama (ou modelo de Markov de 1ª ordem). Ele
> simplifica a previsão da próxima palavra considerando apenas a palavra anterior.
> (F) O modelo trigrama considera as duas palavras anteriores para prever a próxima, ou seja, ele
> é um modelo de Markov de 2ª ordem, pois depende de duas palavras anteriores.
> (V) Ao multiplicar muitas probabilidades (valores pequenos), pode ocorrer underflow numérico
> (valores tão pequenos que se tornam zero). Por isso, usa-se logaritmos, transformando
> multiplicações em somatórios de log-probabilidades para manter a precisão computacional.

### Q3 · #7576738276 · FGV TCE-PI 2025 · sem resposta

*TCE-PI* · p. 98

A popularização da Internet permitiu que grande parcela da população pudesse expressar suas
opiniões na forma de fóruns, blogs, avaliações de produtos, entre outros. Assim, deixou de ser
necessário que empresas conduzam enquetes ou pesquisas para que possam saber a opinião
dos consumidores sobre seus produtos ou de concorrentes. O volume de textos opinativos
disponíveis é tal, que a tarefa de ler, sumarizar e organizar de forma útil essas informações é
desafiadora. O campo da análise de sentimento, no processamento de linguagem natural, trata
justamente dessa necessidade, da automatização da descoberta e da sumarização de opiniões.
Considerando este tema, avalie as afirmativas a seguir.
I. A análise de sentimentos pode ser tratada como um problema de classificação de textos,
onde é importante definir se o texto é objetivo ou subjetivo. Textos subjetivos são os de
principal interesse nesse campo de pesquisa.
II. A análise de sentimentos pode ser usada para a identificação de avaliações falsas em sites de
e-commerce. Uma limitação para essa aplicação é a dificuldade de obtenção de dados para
treinamento de modelos, uma vez que a marcação manual de avaliações com opiniões falsas
ou enganosas é muitas vezes difícil.
III. Um exemplo de algoritmo supervisionado de análise de sentimentos para avaliações de
produtos pode ser resumido nos seguintes passos: extração de frases com padrões
predeterminados de opinião; cálculo de um indicador de orientação de cada frase; obtenção da
orientação média da avaliação como um todo; e determinação se é positiva ou negativa.

Está correto o que se afirma em

- **A)** I, apenas.
- **B)** I e II, apenas. ✅
- **C)** I e III, apenas.
- **D)** II e III, apenas.
- **E)** I, II e III.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (I) Correto. Pode ser modelada como classificação; antes, costuma-se separar textos objetivos
> de subjetivos, pois opiniões (subjetividade) são o foco da análise de sentimentos.
> (II) Correto. Ajuda a detectar reviews enganosas; porém, rotular “falsa/verdadeira” para treinar
> modelos é caro e difícil, limitando a aplicação.
> (III) Errado. O roteiro descrito (padrões + indicador por frase + média) caracteriza abordagem
> mais heurística/lexical, não um fluxo típico de aprendizado supervisionado.

### Q22 · #7627539646 · FGV TCU 2022 · sem resposta

*TCU* · p. 113

Considere os documentos A e B a seguir.
A = “Há pessoas que choram por saber que as rosas têm espinho”
B = “Há outras que sorriem por saber que os espinhos têm rosas”
A submatriz da matriz de TF-IDF desses dois documentos correspondente aos termos “Rosas”,
“Choram” e “Sorriem”, nessa ordem, é:

- **A)** [ 0    0    1/11 0  log₂(11)  0 ]
- **B)** [ 1/11  1/11  0 1/11  0    1/11 ]
- **C)** [ 0  log₂(11)  0 0    0  log₂(11) ] ✅
- **D)** [ 0    0  log₂(11) 0  1/11  0 ]
- **E)** [ 1/11  log₂(11)  0 1/11  0    log₂(11) ]

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> Vamos lá! TF (Term Frequency) se refere à frequência de cada palavra em um texto; IDF
> (Inverse Document Frequency) se refere ao inverso da frequência de uma palavra em um texto.
> Como em um texto frequentemente temos muitas stopwords (conectores que não possui um
> valor significativo para o texto), o IDF é utilizado para reduzir o valor numérico dessas palavras
> – destacando as palavras mais relevantes. Vamos calcular o TF:
>
> Percebam que a palavra “Rosas” aparece 1 vez dentre as 11 palavras o Documento A e do
> Documento B; já a palavra “Choram” aparece 1 vez dentre as 11 palavras do Documento A e não
> aparece no Documento B; por fim, a palavra “Sorriem” aparece 1 vez dentre as 11 palavras do
> Documento B e não aparece no Documento A. Agora vamos calcular IDF:
> Percebam que o IDF utiliza o log(N/n), sendo que N representa a quantidade total de
> documentos; e n representa a quantidade de documentos em que uma determinada palavra
> aparece. Temos 2 documentos e as três palavras aparecem respectivamente em 2, 1 e 1
> documentos. Pronto, agora basta multiplicar o TF pelo IDF 🡪 TF x IDF. Dessa forma, teremos:
> 1/11 1/11 0/11 1/11 0/11 1/11     x 0 log 2  log 2  0 log 2  log 2      =    0 log 2/11  0 0 0 log 2/11

### Q23 · #7774010141 · FGV TCU 2022 · sem resposta

*TCU* · p. 114

Uma organização está implementando um sistema de busca de informações interno, e a equipe
de desenvolvimento resolveu avaliar diferentes modelos de linguagem vetoriais que ajudariam a
conectar melhor documentos e consultas em departamentos que usam terminologias distintas
em áreas de negócio que se sobrepõem. Um dos analistas ressaltou que seria interessante
guardar os vetores de todo o vocabulário do modelo em um cache, de forma a aumentar a
eficiência de acesso e reduzir certos custos de implantação.
Das alternativas abaixo, aquela que lista apenas os modelos compatíveis com essa estratégia de
caching é:

- **A)** TF-IDF, BERT;
- **B)** Word2Vec, BERT, GPT-2; ,
- **C)** GloVe, GPT-2;
- **D)** Word2Vec, GloVe; ✅
- **E)** GPT-2, BERT.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> Rosas
> Choram
> Sorriem
> Documento A
> Documento B
> Rosas
> Choram
> Sorriem
> Documento A
> log 2/2 = 0
> log 2/1 = log 2
> log 2/1 = log 2
> Documento B
> log 2/2 = 0
> log 2/1 = log 2
> log 2/1 = log 2
>
> (a) Errado. TF‑IDF não tem “vocabulário de vetores” fixo para cache; depende do corpus e gera
> pesos esparsos por termo. BERT até tem embeddings, mas a alternativa mistura com TF‑IDF,
> fugindo da estratégia proposta.
> (b) Errado. Word2Vec permite cache do vetor por palavra, mas BERT e GPT‑2 são contextuais:
> o vetor varia conforme a frase/posição, então não basta guardar “um vetor por vocábulo” para
> acelerar consultas.
> (c) Errado. GloVe tem vetor estático por termo (cacheável), porém GPT‑2 é contextual e não se
> resume a um vetor fixo por palavra para reaproveitamento direto em cache.
> (d) Correto. Word2Vec e GloVe geram embeddings estáticos por palavra do vocabulário; dá
> para armazenar todos os vetores em cache e reutilizá-los diretamente, reduzindo custo de
> acesso e implantação.
> (e) Errado. GPT‑2 e BERT produzem representações dependentes do contexto; o mesmo token
> pode ter vetores diferentes conforme a sentença, o que inviabiliza cache simples de “todo o
> vocabulário”.

### Q30 · #7490248163 · FGV TCU 2022 · sem resposta

*TCU* · p. 119

Um analista do TCU gostaria de aplicar um modelo de Latent Dirichlet Allocation (LDA) em um
conjunto de textos. A alternativa que melhor descreve o resultado do modelo é:

- **A)** uma lista de tópicos, cada um com um título diferente;
- **B)** uma lista das palavras mais importantes no conjunto de documentos;
- **C)** cada documento é classificado em somente um tópico, onde cada tópico é formado por uma lista de palavras;
- **D)** cada documento possui uma distribuição de probabilidade de pertencer a algum dos tópicos, onde cada tópico é formado por uma lista de palavras e cada palavra pertence a somente um tópico;
- **E)** cada documento possui uma distribuição de probabilidade de pertencer a algum dos tópicos, onde cada tópico é formado por uma distribuição de probabilidade sobre todas as palavras presentes nos documentos. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado, tópicos não possuem necessariamente um título próprio – e se tiver, ele é atribuído
> por um especialista e nem sequer precisa necessariamente ter relação com o tópico; (b)
> Errado, não há nenhuma relação com a importância das palavras; (c) Errado, cada documento
> pode ser associado a um conjunto de tópicos; (d) Errado, palavras podem pertencer a mais de
> um tópico; (e) Correto. A Alocação de Dirichlet Latente é um modelo estatístico generativo que
> permite que conjuntos de observações sejam explicados por grupos não observados que
> explicam por que algumas partes dos dados são semelhantes. Por exemplo: se as observações
> são palavras coletadas em documentos, isso pressupõe que cada documento é uma mistura de
> um pequeno número de tópicos e que a presença de cada palavra pode ser atribuída a um dos
> tópicos do documento.

## Pré-processamento, POS Tagging e NER (8)

### Q4 · #7747326138 · FGV SEDUC SP 2025 · sem resposta

*SEDUC SP* · p. 99

O Processamento de Linguagem Natural - PLN é uma área da ciência da computação e
subárea da Inteligência Artificial - IA, que estuda como os computadores podem entender e
processar a linguagem humana. Para tal, nessa área estão envolvidos diversos processos,
dentre os quais os mais comuns são: o de __________, que divide um texto em tokens (unidades
significativas: frases, palavras ou símbolos); o de__________ , que reduz uma palavra à sua forma
básica; o de __________, que atribui uma categoria gramatical a cada token; o de __________,
que identifica entidades nomeadas em um texto; e o de __________, que analisa a estrutura
sintática de um texto.
Em sequência, as palavras-chave que completam corretamente essas lacunas são:

- **A)** Stemming, POS Tagging (Part-of-Speech Taggin), NER (Named Entity Recognition), Parsing, Tokenization.
- **B)** POS Tagging (Part-of-Speech Taggin), NER (Named Entity Recognition), Parsing, Tokenization, Stemming.
- **C)** NER (Named Entity Recognition), Parsing, Tokenization, Stemming, POS Tagging (Part-of- Speech Tagging).
- **D)** Tokenization, Stemming, POS Tagging (Part-of-Speech Taggin), NER (Named Entity Recognition), Parsing. ✅
- **E)** Parsing, Stemming, POS Tagging (Part-of-Speech Taggin), Tokenization, NER (Named Entity Recognition).

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> Tokenization divide o texto em tokens; Stemming reduz à forma básica; POS Tagging rotula
> classes gramaticais; NER identifica entidades nomeadas; Parsing analisa a estrutura sintática.

### Q5 · #7678887334 · FGV TCE-GO 2024 · sem resposta

*TCE-GO* · p. 100

O Processamento de Linguagem Natural (PLN) é uma área de estudo dedicada à pesquisa e
desenvolvimento de métodos e sistemas que visam compreender e processar a linguagem
humana por meio de computadores. São paradigmas de PLN:

- **A)** Neural e Simbólico. ✅
- **B)** Neural e Regressivo.
- **C)** Estatístico e Sentimental.
- **D)** Neural e Sentimental.
- **E)** Simbólico e Sentimental.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (a) Correto. Paradigmas clássicos de PLN incluem o Simbólico (regras, gramáticas e
> conhecimento explícito) e o Neural (redes neurais e aprendizado profundo).
> (b) Errado. “Regressivo” é técnica/modelo de ML, não um paradigma consolidado de PLN como
> os enfoques simbólico e neural.
> (c) Errado. “Sentimental” remete à tarefa de análise de sentimentos, não a um paradigma;
> “estatístico” é abordagem, mas a dupla não representa paradigmas típicos como neural e
> simbólico.
> (d) Errado. “Sentimental” é aplicação/tarefa de PLN; o par correto de paradigmas, conforme a
> literatura, é neural e simbólico.
> (e) Errado. “Sentimental” novamente é tarefa; o paradigma que completa o par com “simbólico”
> é o neural, não “sentimental”.

### Q6 · #7639820974 · FGV CVM 2024 · sem resposta

*CVM* · p. 100

Para desenvolver uma aplicação de Processamento de Linguagem Natural (PLN), é necessário
realizar tarefas de pré-processamento no corpus de entrada, como a separação do texto em
palavras. Observe a execução do seguinte fragmento de uma tarefa de PLN:
Entrada: “Bia é uma forte candidata do concurso da CVM.”
Saída: quantidade de unidades linguísticas = 14
A tarefa de PLN que faz a separação do texto em unidades linguísticas mínimas é a:

- **A)** sentenciação;
- **B)** tokenização; ✅
- **C)** lematização;
- **D)** radicalização;
- **E)** etiquetagem.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Sentenciação segmenta o texto em sentenças (frases), não em unidades mínimas
> como palavras/pontuação.
> (b) Correto. Tokenização separa o texto em tokens (palavras, números e sinais), explicando a
> contagem de 14 unidades linguísticas na saída.
> (c) Errado. Lematização reduz palavras à sua forma canônica (lema), mas não é a etapa de
> segmentação do texto em unidades.
> (d) Errado. Radicalização (stemming) corta sufixos/prefixos para obter o radical, não realiza a
> separação inicial em unidades linguísticas.
> (e) Errado. Etiquetagem (POS tagging) atribui classes gramaticais aos tokens já obtidos; depende
> da tokenização prévia.

### Q7 · #7148499799 · FGV CVM 2024 · sem resposta

*CVM* · p. 101

Texto 1
Aline, cientista de dados da CVM, foi designada para aferir a reação à prova da CVM entre os
usuários de uma rede social de textos curtos usando técnicas de análise de sentimentos. Para
isso, ela realiza um processo de KDD. Nesse processo, Aline opta por representar os textos
obtidos da rede social no formato de vetores reais de baixa dimensionalidade, calculados a
partir das representações das palavras obtidas de um modelo de linguagem pré-treinado
utilizando a técnica word2vec.
Considerando o texto 1, a representação das palavras que será utilizada por Aline é chamada
de:

- **A)** TF-IDF;
- **B)** tokens;
- **C)** n-gramas;
- **D)** bag-of-words;
- **E)** word embeddings. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. TF-IDF pondera termos por frequência e raridade no corpus, gerando vetores
> esparsos, não representações densas aprendidas por modelo pré-treinado.
>
> (b) Errado. Tokens são as unidades (palavras/subpalavras) após tokenização; não são, por si,
> vetores reais de baixa dimensionalidade.
> (c) Errado. n-gramas são sequências de n tokens usadas como características; não
> correspondem a vetores densos aprendidos como no word2vec.
> (d) Errado. Bag-of-words conta ocorrências e ignora ordem, produzindo vetores esparsos; não é
> a técnica de vetores densos derivada de modelo de linguagem.
> (e) Correto. Word2vec aprende representações vetoriais densas e de baixa dimensionalidade
> para palavras: os chamados word embeddings.

### Q10 · #7828471307 · FGV TRF 1ª Região 2024 · sem resposta

*TRF 1ª Região* · p. 103

Bernardo, analista de dados do TRF-1, realiza o pré-processamento de um dataset que será
utilizado para treinar o chatbot do Tribunal. Em uma das etapas do pré-processamento, ele
utiliza uma ferramenta que deflexiona as palavras, retirando suas inflexões.
Nessa etapa, Bernardo realizou uma:

- **A)** anotação;
- **B)** codificação;
- **C)** estemização;
- **D)** extração;
- **E)** lematização. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Anotação é rotular/atribuir tags (Ex: POS, entidades) aos dados; não tem como foco
> retirar flexões das palavras.
> (b) Errado. Codificação transforma dados em representações (Ex: one-hot, embeddings); não é
> o processo de reduzir palavras à sua forma base.
> (c) Errado. Estemização (stemming) “corta” sufixos para chegar a um radical, podendo gerar
> formas não dicionarizadas; não é a deflexão por lema.
> (d) Errado. Extração é obter atributos/informações (features) do texto; não corresponde à
> retirada de flexões para forma canônica.
> (e) Correto. Lematização deflexiona as palavras, removendo inflexões e retornando o lema
> (forma canônica/dicionarizada), adequado ao pré-processamento de NLP.

### Q11 · #7398642415 · FGV TRF 1ª Região 2024 · sem resposta

*TRF 1ª Região* · p. 104

Carolina produz um relatório em que compara os modelos de representação vetorial de
palavras Word2Vec (em seus dois métodos: CBOW e Skip-Gram) e GloVe. Em seu relatório,
Carolina destaca corretamente que o:

- **A)** Word2Vec é treinado usando uma rede neural profunda;
- **B)** GloVe consegue capturar correlações globais, além das locais; ✅
- **C)** CBOW utiliza técnicas de fatoração de matrizes para aprender os vetores;
- **D)** Skip-gram prevê a palavra que melhor se encaixa em um contexto apresentado;
- **E)** Word2Vec necessita de mais memória de armazenamento durante o treinamento do que o GloVe.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. O Word2Vec costuma ser treinado com rede neural rasa (poucas camadas), não
> caracterizando “rede neural profunda” como regra.
> (b) Correto. O GloVe explora estatísticas de coocorrência em todo o corpus, capturando
> relações globais além das janelas locais de contexto.
> (c) Errado. CBOW aprende vetores ao prever a palavra-alvo a partir do contexto, não por
> fatoração de matrizes como técnica central do método.
> (d) Errado. Skip-gram faz o inverso: usa a palavra central para prever palavras do contexto, e
> não “a palavra que se encaixa” em um contexto dado.
>
> (e) Errado. A necessidade de memória no treinamento depende da implementação e estruturas
> usadas; não é uma característica definidora de que Word2Vec sempre exija mais memória que
> GloVe.

### Q17 · #7103405732 · FGV TJ-MT 2024 · sem resposta

*TJ-MT* · p. 108

O Processamento de Linguagem Natural (PLN) é uma subárea da inteligência artificial focada
em permitir que máquinas compreendam, interpretem, gerem e respondam à linguagem
humana de maneira natural e significativa. O objetivo do PLN é fazer com que sistemas
computacionais realizem tarefas que envolvem a linguagem humana, como leitura, escrita e
interpretação de forma semelhante à forma como os humanos processam o idioma.
Em Processamento de Linguagem Natural (PLN), a tokenização

- **A)** é a técnica que remove todas as palavras de um texto que não são substantivos, para focar apenas em entidades.
- **B)** consiste em dividir o texto em unidades menores, como palavras ou subpalavras, para facilitar o processamento do texto por modelos de PLN. ✅
- **C)** é o processo de sintetizar novas palavras com base em um modelo probabilístico, permitindo a expansão do vocabulário.
- **D)** é a técnica que converte palavras em números aleatórios para evitar vieses durante a análise textual.
- **E)** é o processo de combinar palavras em frases inteiras para entender o contexto completo de um texto.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Isso descreve uma filtragem por classe gramatical (manter só substantivos), não a
> etapa de tokenização.
> (b) Correto. Tokenização é segmentar o texto em unidades menores (tokens), como palavras ou
> subpalavras, para viabilizar o processamento por modelos de PLN.
> (c)
> Errado.
> Gerar/sintetizar
> novas
> palavras
> para
> ampliar
> vocabulário
> é
> tarefa
> de
> geração/modelagem, não de tokenização.
> (d) Errado. Tokenização não “randomiza” números; a conversão para IDs/índices é
> determinística e visa representar tokens, não evitar vieses.
> (e) Errado. Combinar palavras em frases para captar contexto é análise sintática/semântica;
> tokenização ocorre antes, ao quebrar o texto em partes.

### Q18 · #7200275779 · FGV TCE-ES 2023 · sem resposta

*TCE-ES* · p. 109

Ao ser contratado por uma empresa da área de e-commerce, o cientista de dados Pedro foi
alocado a um importante projeto: desenvolver um classificador para análise de sentimentos
considerando as opiniões emitidas no Twitter pelos clientes dessa empresa. Para o início do
trabalho, Pedro recebeu um pequeno conjunto de dados de tweets parcialmente anotados, que
foram coletados da rede social por intermédio de uma API, usando como palavras-chave na
busca os nomes de diversas empresas de e-commerce.
Como parte das escolhas de técnicas a serem utilizadas no projeto, Pedro optou pelo uso de
word embeddings, com o objetivo de resolver o problema muito comum em processamento de
linguagem natural de:

- **A)** falta de anotação nos tweets, pois essa técnica gera automaticamente a anotação a partir das palavras que compõem o texto;
- **B)** baixa quantidade de instâncias no conjunto de dados, pois essa técnica produz sobreamostragem da classe minoritária do conjunto de dados, incrementando-o;
- **C)** maldição da dimensionalidade, pois essa técnica permite a representação das palavras como vetores de baixa dimensionalidade; ✅
- **D)** presença de outliers, pois essa técnica elimina as instâncias que não apresentam similaridade ao conjunto de dados como um todo;
- **E)** flexão de palavras, pois essa técnica reduz substantivos flexionados em gênero ou número e verbos conjugados às suas formas mais básicas.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Word embeddings não anotam automaticamente tweets; eles apenas transformam
> palavras em vetores numéricos para uso em modelos.
>
> (b) Errado. Embeddings não fazem sobreamostragem nem aumentam o dataset; isso é papel de
> técnicas de reamostragem (Ex: SMOTE).
> (c) Correto. Embeddings representam palavras em vetores densos de baixa dimensão,
> reduzindo a esparsidade e mitigando a maldição da dimensionalidade.
> (d) Errado. Embeddings não removem outliers do conjunto; eles só fornecem uma
> representação vetorial para medir relações sem “limpar” dados.
> (e) Errado. Reduzir flexões à forma básica é lematização/stemming; embeddings não executam
> essa normalização morfológica.

## Embeddings (Word2Vec, GloVe, BERT), RAG e Dimensionalidade (5)

### Q8 · #7302736217 · FGV STN 2024 · sem resposta

*STN* · p. 102

No contexto do Processamento de Linguagem Natural, a geração aumentada de recuperação
(ou RAG, do inglês Retrieval-Augmented Generation) é uma técnica que visa a melhorar a
acurácia e a confiabilidade de modelos de IA Generativa. O objetivo principal dessa técnica é

- **A)** facilitar a interação entre modelos de IA generativa e interfaces de usuário, melhorando a experiência do usuário ao gerar respostas mais interativas.
- **B)** diminuir o volume de dados necessário para o treinamento de modelos de IA concentrando- se exclusivamente em dados de alta qualidade.
- **C)** aumentar a capacidade dos modelos de IA generativa de produzir conteúdo visual, como imagens e vídeos, a partir de descrições textuais.
- **D)** integrar técnicas de aprendizado por reforço para permitir que modelos de IA generativa aprendam com seus próprios erros e sucessos durante a geração de texto.
- **E)** enriquecer os modelos de IA generativa com informações obtidas de bases de dados externas no momento da geração, elevando a precisão e a riqueza dos textos gerados. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Trata de UX e interfaces; RAG não foca em tornar respostas “mais interativas”, e sim
> em fundamentá-las com recuperação de informação externa.
> (b) Errado. RAG não tem como objetivo principal reduzir dados de treinamento; ele atua na
> inferência, buscando conhecimento fora do modelo no momento da resposta.
> (c) Errado. Geração de imagens/vídeos é tema de modelos multimodais; RAG é uma estratégia
> para melhorar respostas textuais com base em fontes recuperadas.
> (d) Errado. Aprendizado por reforço (Ex: RLHF) é outra técnica de alinhamento/treinamento;
> RAG não se baseia em reforço, mas em recuperar e usar contexto externo.
> (e) Correto. RAG recupera informações de bases externas durante a geração e as injeta como
> contexto, aumentando precisão, atualidade e riqueza do texto gerado.

### Q9 · #7078029921 · FGV TCE-PA 2024 · sem resposta

*TCE-PA* · p. 102

Alguns dos primeiros modelos de linguagem de larga escala desenvolvidos tendiam a gerar
resultados incorretos com excesso de confiança, caracterizando o que se convencionou
chamar de alucinações dos modelos. Uma estratégia de mitigação das alucinações é o uso da
técnica de Geração Aumentada por Recuperação, ou Retrieval-Augmented Generation (RAG).
A respeito da RAG, avalie as afirmativas a seguir.
I. Baseia-se na combinação de sistemas de recuperação de informações e de modelos
generativos capazes de produzir novos textos.
II. Permite aos modelos buscarem informações relevantes em bases de dados mais confiáveis
durante o processamento das consultas dos usuários (user queries), viabilizando melhor
adequação a contextos e melhor qualidade das respostas.
III. Não altera os parâmetros dos modelos generativos, e, portanto, não influencia o treinamento
das redes neurais com informações recuperadas de bases de dados externas.
Está correto o que se afirma em

- **A)** I, apenas.
- **B)** II, apenas.
- **C)** III, apenas.
- **D)** I e II, apenas. ✅
- **E)** I, II e III.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (I) Correto. A RAG combina um componente de recuperação (busca em fontes) com um
> modelo generativo, unindo “retrieval” e “generation” para produzir respostas mais embasadas.
> (II) Correto. Ao recuperar trechos de bases mais confiáveis durante a consulta, a RAG melhora
> a adequação ao contexto e tende a elevar a qualidade, reduzindo alucinações.
> (III) Errado. A técnica atua no fluxo de geração ao incorporar conteúdo recuperado, não sendo
> descrita como algo “sem influência” do uso dessas informações no comportamento do modelo
> na resposta.

### Q12 · #7999638033 · FGV Prefeitura de Macaé-RJ 2024 · sem resposta

*Prefeitura de Macaé-RJ* · p. 105

Processamento de Linguagem Natural (PLN) é uma subárea da inteligência artificial (IA) que se
ocupa da interação entre computadores e linguagem humana. O objetivo do PLN é permitir
que os computadores compreendam, interpretem, e gerem linguagem natural de maneira que
seja útil e significativa. É um campo interdisciplinar que combina linguística, ciência da
computação e aprendizado de máquina.
Em Processamento de Linguagem Natural (PLN), assinale a técnica mais adequada, entre as
listadas, para capturar a dependência contextual de palavras em uma frase, permitindo que o
modelo compreenda o significado baseado no contexto.

- **A)** Bag of Words (BoW).
- **B)** TF-IDF (Term Frequency-Inverse Document Frequency).
- **C)** Word2Vec
- **D)** Redes Neurais Recorrentes (RNN). ✅
- **E)** Tokenização Simples.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Representa textos apenas pela frequência de palavras, ignorando completamente a
> ordem e o contexto;
> (b) Errado. Embora pese a importância das palavras, também não considera dependência
> contextual nem ordem das palavras na frase;
> (c) Errado. Aprende representações semânticas de palavras, mas gera vetores estáticos, não
> capturando o contexto específico da frase em que a palavra aparece;
> (d) Correto. As RNNs processam sequências palavra a palavra, mantendo um estado interno
> (memória) que permite capturar dependências contextuais e ordem dos termos na frase;
> (e) Errado. Apenas divide o texto em unidades (tokens), sem qualquer compreensão de contexto
> ou significado.

### Q13 · #7752268777 · FGV TRF 1ª Região 2024 · sem resposta

*TRF 1ª Região* · p. 105

A menor unidade dotada de significado em uma língua é chamada de:

- **A)** lema;
- **B)** lexema;
- **C)** morfema; ✅
- **D)** radical;
- **E)** raiz.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Lema é a forma “de dicionário” usada para representar uma palavra (entrada lexical),
> não a menor unidade significativa.
> (b) Errado. Lexema é a unidade lexical abstrata (a “palavra” no léxico), podendo conter
> morfemas; não é a menor unidade com significado.
> (c) Correto. Morfema é a menor unidade linguística dotada de significado (lexical ou
> gramatical), como prefixos, sufixos e desinências.
> (d) Errado. Radical é o núcleo do vocábulo, base para formar palavras, mas pode ser maior que
> um morfema e não é a menor unidade significativa.
> (e) Errado. Raiz é o elemento etimológico/originário do radical; não corresponde,
> necessariamente, à menor unidade significativa na análise morfológica.

### Q27 · #7345986461 · FGV TJDFT 2022 · sem resposta

*TJDFT* · p. 117

Um analista precisa construir um modelo de tópicos para uma grande base de documentos
legais, mas há uma preocupação quanto à interpretabilidade do modelo e à capacidade de
inspecionar os resultados.
Considerando essa preocupação, a técnica mais apropriada para a construção do modelo e a
razão da escolha são, respectivamente:

- **A)** Latent Semantic Analysis, devido à distância média dos tópicos gerados;
- **B)** Latent Dirichlet Allocation, devido à capacidade de capturar informação sintática em sua representação;
- **C)** Non-Negative Matrix Factorization, devido à representação esparsa e estritamente não negativa; ✅
- **D)** Explicit Semantic Analysis, devido à possibilidade de definir explicitamente tópicos a priori;
- **E)** Parallel Latent Dirichlet Allocation, devido à distância mínima dos tópicos gerados.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. LSA (SVD) gera fatores com pesos positivos e negativos e não foca “distância média”
> de tópicos; isso dificulta a leitura direta dos tópicos e a inspeção dos termos mais
> representativos.
> (b) Errado. LDA é um modelo probabilístico de tópicos, mas não tem como objetivo “capturar
> informação sintática”; sua interpretabilidade vem de distribuições termo-tópico, não de sintaxe.
>
> (c) Correto. NMF produz fatores estritamente não negativos e, em geral, mais esparsos,
> facilitando interpretar tópicos como combinações de termos com pesos positivos e inspecionar
> resultados de forma direta.
> (d) Errado. ESA representa textos em um espaço de conceitos pré-definidos (Ex: Wikipedia),
> mas não é a escolha típica para “construir” tópicos do corpus com foco em inspeção; não se
> resume a definir tópicos a priori.
> (e) Errado. “Parallel LDA” trata de escalabilidade/execução paralela; “distância mínima” entre
> tópicos não é o critério central de interpretabilidade nem uma justificativa padrão para
> inspeção.

## Conceitos básicos, níveis de análise e sumarização (9)

### Q14 · #7195510550 · FGV TRF 1ª Região 2024 · sem resposta

*TRF 1ª Região* · p. 106

Eriberto, analista de dados do TRF-1, desenvolve um aplicativo que gera resumos das sentenças
do Tribunal em linguagem coloquial, mantendo a coerência e a coesão textuais. O aplicativo de
Eriberto realiza a tarefa de:

- **A)** análise de sentimentos;
- **B)** classificação de textos;
- **C)** modelagem de tópicos;
- **D)** sumarização abstrativa; ✅
- **E)** sumarização extrativa.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Análise de sentimentos identifica polaridade/opinião (positivo/negativo etc.), não
> produz resumos nem reescreve sentenças em linguagem coloquial.
> (b) Errado. Classificação de textos apenas rotula documentos em categorias; não envolve gerar
> um novo texto resumido e coeso.
> (c) Errado. Modelagem de tópicos descobre temas recorrentes em um conjunto de textos; não
> cria um resumo em linguagem natural.
> (d) Correto. Sumarização abstrativa gera um novo texto, reescrevendo e condensando o
> conteúdo com coerência e coesão, podendo usar linguagem mais coloquial.
>
> (e) Errado. Sumarização extrativa seleciona trechos do texto original; não “gera” um resumo
> reescrito em linguagem coloquial.

### Q15 · #7944634597 · FGV TJ-RR 2024 · sem resposta

*TJ-RR* · p. 107

Modelos de linguagem de larga escala (Large Language Models - LLM) são frequentemente
utilizados em processamento de linguagem natural, e podem gerar resultados inesperados em
resposta às consultas dos usuários. Essas respostas são chamadas de alucinações dos modelos.
Uma técnica usada para se evitar tais alucinações consiste em combinar os modelos
generativos com sistemas de recuperação de informações, permitindo buscas em bases de
dados mais confiáveis e melhorando a qualidade das respostas geradas.
A essa técnica dá-se o nome de

- **A)** Lematização (Lemmatization).
- **B)** Recuperação por Análise de Dependência (Dependency Parsing Retrieval).
- **C)** Recuperação de Entidades Nomeadas (Named Entity Retrieval).
- **D)** Geração Aumentada por Recuperação (Retrieval-Augmented Generation). ✅
- **E)** Geração de Partes do Discurso (Part-of-Speech Generation).

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Lematização reduz palavras à forma canônica (lema), não envolve buscar fontes
> externas para embasar respostas e mitigar alucinações.
> (b) Errado. Dependency parsing é análise sintática de dependências; não caracteriza a
> integração de um gerador com um mecanismo de recuperação em bases confiáveis.
> (c) Errado. Recuperação de entidades nomeadas foca em identificar/recuperar nomes (pessoas,
> locais etc.), mas não é a técnica geral de acoplar LLM a um sistema de busca para reduzir
> alucinações.
> (d) Correto. Retrieval-Augmented Generation combina geração com recuperação de
> informações em bases confiáveis, trazendo contexto externo para melhorar a resposta e reduzir
> alucinações.
> (e) Errado. Part-of-speech trata de classes gramaticais; “geração de POS” não descreve o uso
> de recuperação de dados para apoiar respostas de LLM.

### Q16 · #7283070494 · FGV Prefeitura de Cuiabá 2024 · sem resposta

*Prefeitura de Cuiabá* · p. 107

Para a realização de análises preditivas e de agrupamento típicas de mineração de textos, os
dados não estruturados textuais devem ser preparados antes de serem analisados. Este
processo consiste em quatro etapas: análise lexical, eliminação de termos irrelevantes, redução
da palavra ao seus radical e construção de uma representação vetorial.
A etapa de análise lexical consiste na

- **A)** geração de uma lista de termos obtidas do texto original, a partir da eliminação da pontuação e de outros caracteres que são desnecessários no contexto em que o texto será analisado. ✅
- **B)** eliminação de artigos, pronomes, numerais, conjunções, advérbios e palavras de outras classes gramaticais do texto que são irrelevantes no processo de mineração de dados.
- **C)** uniformização dos termos a partir da remoção dos sufixos e prefixos das palavras.
- **D)** atribuição de pesos a cada termo presente no dicionário de termos.
- **E)** associação de cada termo do texto a um radical da biblioteca do corpus ao qual o documento está contido.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (a) Correto. Análise lexical (tokenização) é a geração da lista de termos do texto, com limpeza
> básica como remoção de pontuação e caracteres não relevantes ao contexto da análise.
> (b) Errado. Isso descreve a eliminação de termos irrelevantes (stopwords), etapa posterior à
> análise lexical.
> (c) Errado. Remoção de sufixos/prefixos remete à redução ao radical (stemming/lematização),
> não à análise lexical.
> (d) Errado. Atribuição de pesos aos termos é típica da representação vetorial (Ex: TF, TF-IDF),
> não da análise lexical.
> (e) Errado. Associar termos a um radical do corpus também se relaciona à etapa de redução ao
> radical/normalização, não à análise lexical.

### Q19 · #7123814624 · FGV Analista Tributário da Receita Federal do Brasil 2023 · sem resposta

*Analista Tributário da Receita Federal do Brasil* · p. 110

No contexto do desenvolvimento de chatbots baseados em prompt textuais, uma habilidade
importante é a resolução de ambiguidades, visando à compreensão completa do texto. Assinale
a técnica de NLP adequada nesse tipo de desenvolvimento.

- **A)** Processamento de Voz.
- **B)** Reconhecimento de Imagem.
- **C)** Aprendizado de Máquina.
- **D)** Análise Semântica. ✅
- **E)** Tokenização.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Processamento de voz trata de sinais de áudio (ASR/TTS), não de desambiguar
> sentido em prompts textuais.
> (b) Errado. Reconhecimento de imagem é voltado a visão computacional, sem foco na
> compreensão de texto e seus múltiplos sentidos.
> (c) Errado. Aprendizado de máquina é abordagem ampla; não é a técnica específica de NLP
> para resolver ambiguidades de significado no texto.
> (d) Correto. Análise semântica busca interpretar o significado e o contexto, ajudando a
> desambiguar termos e intenções em prompts.
> (e) Errado. Tokenização apenas segmenta o texto em unidades (tokens), etapa inicial que não
> resolve ambiguidades de sentido.

### Q20 · #7025402244 · FGV Auditor Fiscal da Receita Federal do Brasil 2023 · sem resposta

*Auditor Fiscal da Receita Federal do Brasil* · p. 110

Em relação ao processamento de linguagem natural (PLN), analise as afirmativas a seguir.
I. O PLN envolve a compreensão e a geração de linguagem natural humana.

II. A tarefa principal do PLN é traduzir textos de uma língua para outra.
III. O PLN não é utilizado para tarefas de processamento de voz.
IV. O PLN é aplicado em sistemas de recuperação de informações e assistentes virtuais.
Estão corretas as afirmativas

- **A)** I e IV, apenas. ✅
- **B)** II e III, apenas.
- **C)** I e III, apenas.
- **D)** I, II e III.
- **E)** I, II e IV.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (I) Correto. PLN abrange entender (compreensão) e produzir (geração) linguagem humana em
> texto, cobrindo desde análise semântica até produção de respostas.
> (II) Errado. Tradução automática é uma aplicação relevante, mas não é “a tarefa principal” do
> PLN, que engloba várias tarefas (classificação, sumarização, extração, etc).
> (III) Errado. O PLN pode ser usado em processamento de voz quando há tratamento linguístico
> do conteúdo (Ex: transcrição e interpretação), integrando-se a sistemas de fala.
> (IV) Correto. É comum em recuperação de informações (busca, ranqueamento) e em
> assistentes virtuais (entendimento de intenção e geração de respostas).

### Q21 · #7732236428 · FGV SEDUC SP 2023 · sem resposta

*SEDUC SP* · p. 111

No contexto do Processamento de Linguagem Natural, assinale a opção que apresenta o
principal objetivo da stemização e sua diferença em relação à lematização.

- **A)** O objetivo da stemização consiste em reduzir palavras à sua forma radical, eliminando afixos e sufixos, com a diferença de que a lematização preserva o significado original da palavra. ✅
- **B)** A stemização tem como principal objetivo encurtar palavras, tornando-as mais descritivas, enquanto a lematização as mantém inalteradas, economizando espaço de armazenamento.
- **C)** A stemização busca criar sinônimos para cada palavra, tornando-as mais legíveis para os humanos, ao passo que a lematização identifica as raízes das palavras em um documento.
- **D)** A stemização visa aumentar o tamanho das palavras para enfatizar seu significado, ao contrário da lematização, que reduz o tamanho das palavras para economizar espaço de armazenamento.
- **E)** A stemização simplifica palavras complexas, tornando-as mais fáceis de entender, enquanto a lematização torna o texto mais sofisticado, introduzindo complexidade nas palavras.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (a) Correto. A stemização reduz a palavra ao radical, removendo afixos/sufixos, podendo gerar
> formas não “de dicionário”; a lematização busca a forma canônica (lema), preservando o
> sentido e a classe gramatical.
> (b) Errado. Não se trata de “encurtar para ser mais descritiva” nem de manter palavras
> inalteradas; ambos os processos normalizam formas, com finalidades linguísticas, não de
> economia de armazenamento.
> (c) Errado. Stemização não cria sinônimos; ela corta/normaliza por radical. Lematização não
> “identifica raízes no documento” nesse sentido, e sim o lema (forma base) da palavra.
> (d) Errado. Stemização não aumenta tamanho de palavras; ela reduz. Lematização também não
> tem como foco economizar espaço, mas normalizar para uma forma base linguística.
> (e) Errado. Stemização não visa “facilitar entendimento humano”, e lematização não “sofistica” o
> texto; ambas são técnicas de normalização para melhorar tarefas de PLN (busca, indexação,
> análise).

### Q24 · #7014232973 · FGV CGU 2022 · sem resposta

*CGU* · p. 115

Durante a elaboração de um sistema de busca de informações biomédicas, foi construído um
modelo de linguagem vetorial não contextual para estimar relações de similaridade semântica
necessárias para comparação entre queries e documentos. Entretanto, verificou-se nos testes
iniciais que o desempenho do modelo ficou insatisfatório, devido a muitos termos técnicos
presentes nos documentos testados, que não haviam sido incorporados ao modelo.
Para aliviar esse problema, uma tarefa de processamento do texto e seu estágio
correspondente no processamento de linguagem natural que poderiam ser aplicados na
construção do modelo são, respectivamente:

- **A)** Word embedding; Análise léxica;
- **B)** Lematização; Análise sintática;
- **C)** Decomposição morfológica; Análise léxica; ✅
- **D)** Word embedding; Análise semântica;
- **E)** Decomposição morfológica; Análise sintática.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Word embedding é o próprio modelo vetorial; não é a tarefa de pré-processamento
> para lidar com termos técnicos fora do vocabulário, e “análise léxica” não resolve OOV por si
> só.
> (b) Errado. Lematização reduz variações flexionais, mas não trata bem termos técnicos
> compostos/novos; além disso, análise sintática foca estrutura de frases, não a formação de
> palavras.
>
> (c) Correto. Decomposição morfológica quebra termos em morfemas/subpartes, ajudando a
> representar tecnicismos não vistos; isso se encaixa no estágio de análise léxica, que trata
> unidades e formas das palavras.
> (d) Errado. Word embedding não é a tarefa indicada para “aliviar” OOV na construção; e análise
> semântica é etapa posterior, não o foco para incorporar termos técnicos ao vocabulário.
> (e) Errado. A decomposição morfológica é adequada, mas o estágio correspondente é a análise
> léxica (tratamento de palavras e morfemas), não a análise sintática (relações gramaticais na
> sentença).

### Q25 · #7867425093 · FGV SEFAZ-AM 2022 · sem resposta

*SEFAZ-AM* · p. 116

O índice de Jaccard, dado por J(A, B) = |A ∩ B| / |A ∪ B|, entre os conjuntos de palavras A =
{bolo, vela, faca, aniversário} e B = {crime, vela, faca, polícia} é

- **A)** 1/2.
- **B)** 2/3.
- **C)** 1/3. ✅
- **D)** 3/4.
- **E)** 1/4.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> Primeiro, buscamos a interseção A ∩ B, que contém palavras que existem nos dois conjuntos:
> vela e faca. Logo, temos que: |A ∩ B| = 2. Em seguida, buscamos a união A ∪ B, que contém
> todos os elementos únicos dos dois conjuntos: bloco, vela, faca, aniversário, crime e polícia,
> logo temos 6 elementos únicos. Agora basta aplicar a fórmula:
> J(A,B) =∣A∩B∣ / ∣A∪B∣ = 2/6 = 1/3

### Q26 · #7171838660 · FGV TJDFT 2022 · sem resposta

*TJDFT* · p. 116

Um cientista de dados está ponderando sobre a aplicação de um modelo Paragraph Vector (PV-
DM) sobre uma coleção de documentos, no lugar de usar a média de vetores de palavras em
cada documento.
Uma razão pela qual ele deveria aplicar PV-DM, e uma contrapartida à sua aplicação, são,
respectivamente:

- **A)** considera a ordem das palavras; maior custo computacional; ✅
- **B)** menor custo computacional; menor precisão;
- **C)** vetores mais compactos; menor expressividade dos vetores;
- **D)** maior expressividade dos vetores; não considera a ordem das palavras;
- **E)** vetores mais densos, não considera a ordem das sentenças.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (a) Correto. O PV-DM aprende representação do parágrafo considerando o contexto e a ordem
> das palavras (janela), capturando mais estrutura que a simples média; em contrapartida, exige
> treino/inferência mais caros computacionalmente.
> (b) Errado. PV-DM não é escolhido por reduzir custo; em geral, treinar/aplicar o modelo é mais
> pesado que calcular média de embeddings, e a “menor precisão” não é a contrapartida típica.
> (c) Errado. O ganho do PV-DM não é “compactação”, mas capturar contexto/ordem; e a
> contrapartida não é “menor expressividade”, pois o objetivo é justamente aumentar a
> expressividade do vetor do documento.
> (d) Errado. Embora aumente expressividade, o PV-DM considera a ordem/localidade das
> palavras no contexto; portanto, “não considera a ordem” não descreve a contrapartida
> adequada.
> (e) Errado. “Vetores mais densos” não é o ponto central, e PV-DM não se caracteriza por
> ignorar “ordem das sentenças” como contrapartida; a troca mais comum é custo computacional
> maior.

## Tarefas clássicas: Classificação, Análise de Sentimentos e Modelagem de Tópicos (2)

### Q28 · #7416214949 · FGV MPE-SC 2022 · sem resposta

*MPE-SC* · p. 118

A atividade de classificação de documentos envolve um grande número de tarefas de
processamento de linguagem natural, o que pode levar a dúvidas quanto a sua aplicação. A
alternativa que contém apenas tarefas que sejam exemplos de classificação de documentos é:

- **A)** análise de sentimento, tokenização;
- **B)** POS-tagging, reconhecimento de entidades nomeadas;
- **C)** filtragem de SPAM, análise de sentimento; ✅
- **D)** análise sintática, POS-tagging;
- **E)** filtragem de stopwords, reconhecimento de linguagem.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Tokenização é pré-processamento (segmentação do texto), não uma tarefa de
> classificação; análise de sentimento até classifica, mas a alternativa não traz apenas exemplos
> de classificação.
> (b) Errado. POS-tagging e reconhecimento de entidades nomeadas são tarefas de
> rotulação/extração em nível de token/trecho, não de classificação de documentos.
> (c) Correto. Filtragem de SPAM e análise de sentimento atribuem rótulos a textos (Ex:
> “spam/não spam”, “positivo/negativo”), caracterizando classificação de documentos.
> (d) Errado. Análise sintática e POS-tagging descrevem estrutura e classes gramaticais, não
> categorização do documento como um todo.
> (e) Errado. Filtragem de stopwords é limpeza/pré-processamento; reconhecimento de
> linguagem pode ser classificação, mas a alternativa não contém apenas tarefas de classificação.

### Q29 · #7037247339 · FGV MPE-SC 2022 · sem resposta

*MPE-SC* · p. 118

Um problema comum no processamento de texto é o tratamento de termos compostos por
mais de um token, tais como “Ministério Público”, tal que represente uma unidade linguística
distinta, em particular na construção de modelos de linguagem.

Considerando o problema acima descrito, a alternativa que apresenta uma técnica usada para
sua resolução é:

- **A)** representação por entidade;
- **B)** índice invertido;
- **C)** embedding;
- **D)** representação por n-gramas; ✅
- **E)** decomposição morfológica.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Representação por entidade (NER) identifica e rotula entidades, mas não é a técnica
> típica para unir tokens em uma única unidade no modelo de linguagem.
> (b) Errado. Índice invertido é estrutura de recuperação de informação (busca), não um método
> de representar termos compostos como uma unidade linguística.
> (c) Errado. Embedding é a forma de vetorizar unidades (palavras/subpalavras), mas não resolve,
> por si, a junção de múltiplos tokens em um único termo composto.
> (d) Correto. N-gramas permitem modelar sequências de tokens (Ex: bigrama “Ministério
> Público”) como uma unidade recorrente, capturando termos compostos no modelo.
> (e) Errado. Decomposição morfológica segmenta palavras em morfemas/subunidades, focando
> estrutura interna da palavra, não a composição de múltiplos tokens em uma expressão fixa.

## Mapa de headings

Lido pelo simulado-banco, banco-questoes e bloco-banco (coluna Ref. TEC = #id da questão).

| # | Heading | Ref. TEC | Como |
| --- | --- | --- | --- |
| 1 | [[P2 - Fluência de Dados CD#Representação de texto: Semântica Vetorial, BoW, TF-IDF e N-Gramas]] | #7125010519 | página |
| 2 | [[P2 - Fluência de Dados CD#Representação de texto: Semântica Vetorial, BoW, TF-IDF e N-Gramas]] | #7642229665 | página |
| 3 | [[P2 - Fluência de Dados CD#Representação de texto: Semântica Vetorial, BoW, TF-IDF e N-Gramas]] | #7576738276 | página |
| 4 | [[P2 - Fluência de Dados CD#Pré-processamento, POS Tagging e NER]] | #7747326138 | página |
| 5 | [[P2 - Fluência de Dados CD#Pré-processamento, POS Tagging e NER]] | #7678887334 | página |
| 6 | [[P2 - Fluência de Dados CD#Pré-processamento, POS Tagging e NER]] | #7639820974 | página |
| 7 | [[P2 - Fluência de Dados CD#Pré-processamento, POS Tagging e NER]] | #7148499799 | página |
| 8 | [[P2 - Fluência de Dados CD#Embeddings (Word2Vec, GloVe, BERT), RAG e Dimensionalidade]] | #7302736217 | página |
| 9 | [[P2 - Fluência de Dados CD#Embeddings (Word2Vec, GloVe, BERT), RAG e Dimensionalidade]] | #7078029921 | página |
| 10 | [[P2 - Fluência de Dados CD#Pré-processamento, POS Tagging e NER]] | #7828471307 | página |
| 11 | [[P2 - Fluência de Dados CD#Pré-processamento, POS Tagging e NER]] | #7398642415 | página |
| 12 | [[P2 - Fluência de Dados CD#Embeddings (Word2Vec, GloVe, BERT), RAG e Dimensionalidade]] | #7999638033 | página |
| 13 | [[P2 - Fluência de Dados CD#Embeddings (Word2Vec, GloVe, BERT), RAG e Dimensionalidade]] | #7752268777 | página |
| 14 | [[P2 - Fluência de Dados CD#Conceitos básicos, níveis de análise e sumarização]] | #7195510550 | página |
| 15 | [[P2 - Fluência de Dados CD#Conceitos básicos, níveis de análise e sumarização]] | #7944634597 | página |
| 16 | [[P2 - Fluência de Dados CD#Conceitos básicos, níveis de análise e sumarização]] | #7283070494 | página |
| 17 | [[P2 - Fluência de Dados CD#Pré-processamento, POS Tagging e NER]] | #7103405732 | página |
| 18 | [[P2 - Fluência de Dados CD#Pré-processamento, POS Tagging e NER]] | #7200275779 | página |
| 19 | [[P2 - Fluência de Dados CD#Conceitos básicos, níveis de análise e sumarização]] | #7123814624 | página |
| 20 | [[P2 - Fluência de Dados CD#Conceitos básicos, níveis de análise e sumarização]] | #7025402244 | página |
| 21 | [[P2 - Fluência de Dados CD#Conceitos básicos, níveis de análise e sumarização]] | #7732236428 | página |
| 22 | [[P2 - Fluência de Dados CD#Representação de texto: Semântica Vetorial, BoW, TF-IDF e N-Gramas]] | #7627539646 | página |
| 23 | [[P2 - Fluência de Dados CD#Representação de texto: Semântica Vetorial, BoW, TF-IDF e N-Gramas]] | #7774010141 | página |
| 24 | [[P2 - Fluência de Dados CD#Conceitos básicos, níveis de análise e sumarização]] | #7014232973 | página |
| 25 | [[P2 - Fluência de Dados CD#Conceitos básicos, níveis de análise e sumarização]] | #7867425093 | página |
| 26 | [[P2 - Fluência de Dados CD#Conceitos básicos, níveis de análise e sumarização]] | #7171838660 | página |
| 27 | [[P2 - Fluência de Dados CD#Embeddings (Word2Vec, GloVe, BERT), RAG e Dimensionalidade]] | #7345986461 | página |
| 28 | [[P2 - Fluência de Dados CD#Tarefas clássicas: Classificação, Análise de Sentimentos e Modelagem de Tópicos]] | #7416214949 | página |
| 29 | [[P2 - Fluência de Dados CD#Tarefas clássicas: Classificação, Análise de Sentimentos e Modelagem de Tópicos]] | #7037247339 | página |
| 30 | [[P2 - Fluência de Dados CD#Representação de texto: Semântica Vetorial, BoW, TF-IDF e N-Gramas]] | #7490248163 | página |
