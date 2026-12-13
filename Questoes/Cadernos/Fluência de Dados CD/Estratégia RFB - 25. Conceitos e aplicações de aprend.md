---
tipo: caderno-estrategia
data: 2026-12-13
idCaderno: 908498237
caderno: "Estratégia RFB · 25. Conceitos e aplicações de aprend"
materia: Fluência de Dados CD
questoes: 42
banca: "FGV"
bancas: {"FGV": 42}
ano_min: 2021
ano_max: 2025
fiscal_pct: 26
fonte: "inbox/RFB/Fluencia-Dados/md/25. Conceitos e aplicações de aprend.md"
pontos: "[[Questoes/Cadernos/Fluência de Dados CD/Estratégia RFB - 25. Conceitos e aplicações de aprend]]"
---
# Caderno — Estratégia RFB · 25. Conceitos e aplicações de aprend

Questões FGV do PDF do curso (`inbox/RFB/Fluencia-Dados/md/25. Conceitos e aplicações de aprend.md`), gravadas por `PY/estrategia-caderno.py`. Não edite à mão: regerar sobrescreve. Gabarito do próprio PDF. O heading de cada questão está na tabela do fim (o /simulado e o /caderno só sorteiam as que estão nela; ⚠️ = depende de figura ou tem fórmula quebrada na extração, fora da tabela).

Questões: 42. No mapa de headings: 38.

## Redes neurais e deep learning (12)

### Q1 · #4001165871 · FGV Analista de Tecnologia da Informação da Fazenda Estadual (SEFAZ AM) 2022 · sem resposta

*Secretaria de Estado da Fazenda do Amazonas* · p. 69

Sobre aprendizado profundo (Deep Learning), é correto afirmar que
25. Conceitos e aplicações de aprendizado de máquina

- **A)** só pode ser aplicado para produzir classificações binárias.
- **B)** consiste em aprendizado de um perceptron de uma camada única.
- **C)** é uma família de métodos de aprendizado de máquinas baseado em redes neurais com múltiplas camadas. ✅
- **D)** não é adequado para visão computacional.
- **E)** oferece a vantagem de sempre conter poucos parâmetros a ajustar durante o processo de aprendizagem.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> Vamos analisar as afirmativas:
> A letra A está incorreta.
> Errado. Deep Learning pode ser aplicado para classificações binárias ou multiclasse, além de regressão, detecção de
> objetos, tradução automática, entre outros;
> A letra B está incorreta.
> Errado. Um perceptron de camada única é uma estrutura simples e rasa, enquanto o deep learning envolve múltiplas
> camadas;
> A letra C está correta.
> Correto. Deep Learning é uma família de métodos baseada em redes neurais profundas, com múltiplas camadas
> ocultas, permitindo a modelagem de padrões complexos;
> A letra D está incorreta.
> Errado. Deep Learning é amplamente utilizado em visão computacional, sendo uma das áreas onde tem maior sucesso;
> A letra E está incorreta.
> Errado. Deep Learning geralmente envolve milhões de parâmetros, o que torna o treinamento computacionalmente
> intensivo
> Classificação de Redes Neurais
> Redes Neurais Feed-Forward
> INCIDÊNCIA EM PROVA: BAIXA
> 25. Conceitos e aplicações de aprendizado de máquina
>
> As Feed-Forward Neural Network (FFNN) são, digamos, o “arroz com feijão” do mundo das
> Redes Neurais Artificiais. Elas estão entre os modelos mais tradicionais e fáceis de entender —
> e talvez por isso mesmo continuem tão relevantes até hoje. O nome já dá uma pista: nelas, a
> informação sempre flui em uma única direção. Sai da camada de entrada, passa pelas camadas
> intermediárias (se houver) e chega até a camada de saída. Sem voltas, sem ciclos, sem aquele
> vai-e-volta típico de outras arquiteturas mais complexas.
> Essa característica — a ausência de realimentação — é justamente o que diferencia as FFNN
> de modelos como as RNN (Recurrent Neural Network), onde o sistema pode se “lembrar” de
> saídas anteriores e usá-las no processo atual (veremos no próximo tópico). Nas redes neurais
> feed-forward, nada disso acontece. Cada entrada é processada como se fosse a única.
> Historicamente, tudo começou com o Perceptron! Ele funcionava apenas para problemas bem
> comportados, do tipo linearmente separável. Com o tempo, essa ideia evoluiu para algo mais
> robusto: os chamados perceptrons multicamadas, que já conseguem lidar com situações bem
> mais complexas graças às camadas extras e a funções de ativação que quebram a linearidade.
> A estrutura de uma rede feed-forward pode variar bastante, dependendo da tarefa. Mas, em
> geral, ela é composta por três blocos: uma camada de entrada, uma ou mais camadas ocultas
> (também chamadas de intermediárias) e, claro, uma camada de saída. O funcionamento básico
> […]

### Q2 · #4001888164 · FGV Analista Legislativo - Informática Legislativa (CD) 2023 · sem resposta

*Câmara dos Deputados* · p. 92

A evolução das redes neurais impulsionou significativamente o avanço da inteligência artificial, resultando em
arquiteturas inovadoras.
Entre elas, uma se sobressai por sua habilidade em gerenciar sequências de tamanho variável, eficiência em treinamentos
com grandes volumes de dados e pela implementação do mecanismo de atenção, o que possibilita uma análise ponderada e
dinâmica das entradas.
Essa arquitetura é denominada

- **A)** Transformer. ✅
- **B)** Rede Neural Convolucional (CNN).
- **C)** Perceptron Multicamadas (MLP).
- **D)** Rede Neural Recorrente (RNN).
- **E)** Rede Neural de Memória Longa de Curto Prazo (LSTM).

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Vamos à avaliação da solução em cada alternativa:
>
> A letra A está correta.
> Correto. A arquitetura Transformer revolucionou o campo da inteligência artificial por sua capacidade de lidar com
> sequências de tamanho variável, com alta eficiência em grandes volumes de dados, graças ao mecanismo de atenção
> (attention mechanism). Ela é amplamente usada em processamento de linguagem natural (PLN) e modelos como BERT
> e GPT;
> A letra B está incorreta.
> Errado. CNNs são eficazes em visão computacional, mas não são especializadas em lidar com sequências ou atenção;
> A letra C está incorreta.
> Errado. MLPs (Perceptron Multicamadas) são redes básicas e não possuem mecanismos de atenção nem lidam bem
> com sequências;
> A letra D está incorreta.
> Errado. RNNs lidam com sequências, mas são menos eficientes com grandes volumes e não usam atenção de forma
> nativa;
> A letra E está incorreta.
> Errado. LSTMs melhoram as RNNs com memória de longo prazo, mas são menos eficientes que Transformers em
> escalabilidade e paralelismo
> Redes Neurais Generativas
> Redes neurais generativas são modelos de inteligência artificial projetados para criar novos
> dados que se assemelham ao conjunto de exemplos usados em seu treinamento. Ao contrário
> 
> Para assistir ao vídeo correspondente, acesse o LDI.
> INCIDÊNCIA EM PROVA: BAIXÍSSIMA
> REDES NEURAIS GENERATIVAS
> Modelos capazes de aprender a distribuição de probabilidade dos dados e gerar amostras novas e
> realistas que não estavam presentes no conjunto original. Elas são usadas para sintetizar imagens,
> áudio, texto, design molecular e outros tipos de dados. Exemplos de abordagens incluem GANs,
> VAEs e modelos de difusão, todos com o objetivo de modelar e amostrar distribuições complexas
> de maneira estável e expressiva.
> 25. Conceitos e aplicações de aprendizado de máquina
>
> de modelos discriminativos, que aprendem a classificar ou distinguir categorias (Ex: “gato vs.
> cachorro”), modelos generativos aprendem a modelar a distribuição dos dados — ou seja,
> entendem como os dados são estruturados — e, a partir disso, são capazes de gerar amostras
> originais. Esses dados podem ser imagens, textos, sons, vídeos e até estruturas tridimensionais
> ou moléculas.
> A intuição básica é: se você treina um modelo com milhares de imagens de rostos, ele aprende
> os padrões estatísticos que caracterizam um rosto humano — posição dos olhos, texturas,
> sombras, proporções — e, quando solicitado, pode criar um rosto totalmente novo, que nunca
> […]

### Q4 · #4002130229 · FGV Analista - Suporte e Infraestrutura (MPU) 2025 · sem resposta

*Ministério Público da União* · p. 172

O analista de suporte Theo está projetando e otimizando a infraestrutura de desenvolvimento de soluções de inteligência
artificial do MPU. Theo observou que a maior demanda de recurso computacional ocorre na fase de treinamento de redes
neurais, quando a demanda é diretamente proporcional à quantidade de iterações do modelo sobre o conjunto de dados de
treinamento. Considerando o observado, Theo deve analisar a quantidade de vezes que o modelo percorre todo o conjunto
de dados de treinamento.
Essa quantidade é representada por uma:

- **A)** TPU;
- **B)** NPU;
- **C)** época; ✅
- **D)** feature;
- **E)** camada.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> Vamos à avaliação da solução em cada alternativa:
> A letra A está incorreta.
> Errado. TPU é hardware (acelerador) para processamento de IA; não representa a contagem de passagens pelo dataset.
> A letra B está incorreta.
> Errado. NPU é unidade de processamento neural (hardware); não mede quantas vezes o modelo percorre os dados.
> A letra C está correta.
> Correto. Época é cada vez que o modelo percorre todo o conjunto de dados de treinamento (uma passagem
> completa).
> A letra D está incorreta.
> Errado. Feature é uma característica/variável de entrada usada pelo modelo, não a quantidade de passagens no treino.
> A letra E está incorreta.
> Errado. Camada é um componente da arquitetura da rede neural; não indica o número de percursos pelo dataset.

### Q6 · #4002270987 · FGV Analista de Controle Externo - Tecnologia da Informação (TCE PE) 2025 · sem resposta

*Tribunal de Contas do Estado de Pernambuco* · p. 174

Texto de apoio 
Redes neurais profundas revolucionaram áreas como reconhecimento de fala, visão computacional e processamento de
linguagem natural, ao permitir a modelagem de padrões complexos por meio de múltiplas camadas ocultas.
25. Conceitos e aplicações de aprendizado de máquina

Enunciado
A respeito das redes neurais profundas, assinale a afirmativa correta.

- **A)** Redes neurais profundas são compostas por uma única camada oculta entre a entrada e a saída, o que as torna ideais para problemas linearmente separáveis.
- **B)** A profundidade das redes refere-se exclusivamente ao número de conexões por neurônio, e não ao número de camadas.
- **C)** As redes neurais profundas aprendem representações hierárquicas dos dados por meio de múltiplas camadas, sendo capazes de extrair características de alto nível automaticamente. ✅
- **D)** O principal objetivo das redes neurais profundas é substituir completamente algoritmos supervisionados como SVM e árvores de decisão em qualquer contexto.
- **E)** Uma característica fundamental das redes neurais profundas é que elas não exigem grande capacidade computacional, podendo ser treinadas eficientemente em qualquer máquina convencional.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> Vamos à avaliação da solução em cada alternativa:
> A letra A está incorreta.
> Errado. Uma única camada oculta caracteriza redes rasas; redes profundas têm várias camadas e não se limitam a
> problemas linearmente separáveis.
> A letra B está incorreta.
> Errado. Profundidade diz respeito ao número de camadas (especialmente ocultas), não apenas à quantidade de
> conexões por neurônio.
> A letra C está correta.
> Correto. Com múltiplas camadas, a rede aprende representações hierárquicas e extrai automaticamente características
> de alto nível a partir dos dados.
> A letra D está incorreta.
> 25. Conceitos e aplicações de aprendizado de máquina
>
> Errado. Não há objetivo de “substituir” SVM/árvores em qualquer contexto; a escolha do modelo depende do
> problema, dados e restrições.
> A letra E está incorreta.
> Errado. Em geral, treinamento de redes profundas demanda alta capacidade computacional (GPU/TPU) e grande
> volume de dados, não “qualquer máquina”.

### Q7 · #4002272358 · FGV Analista de Procuradoria - Direito (PGM Rio de Janeiro/RJ) 2025 · sem resposta

*Procuradoria Geral do Município do Rio de Janeiro (RJ)* · p. 176

As redes neurais são modelos de aprendizado de máquina e podem ser classificadas em diferentes tipos, sendo usadas para
distintos propósitos.
O tipo de redes neurais que são bem-sucedidas no reconhecimento de imagens, reconhecimento de padrões e visão
computacional são denominadas de redes:

- **A)** neurais recorrentes.
- **B)** neurais convolucionais. ✅
- **C)** de algoritmos genéricos.
- **D)** de processamento de linguagem natural.
- **E)** evolucionárias de processamento discricional.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> Vamos à avaliação da solução em cada alternativa:
> A letra A está incorreta.
> Errado. Redes recorrentes (RNN) são mais usadas para dados sequenciais (texto, séries temporais), não sendo a
> arquitetura típica para visão computacional.
> A letra B está correta.
> 25. Conceitos e aplicações de aprendizado de máquina
>
> Correto. Redes neurais convolucionais (CNN) exploram convoluções e pooling para extrair características espaciais,
> sendo referência em reconhecimento de imagens e padrões.
> A letra C está incorreta.
> Errado. “Algoritmos genéricos” não define um tipo consagrado de rede neural voltado a visão computacional.
> A letra D está incorreta.
> Errado. Processamento de linguagem natural é uma área de aplicação; não nomeia, por si, um tipo de rede específico
> para imagens.
> A letra E está incorreta.
> Errado. A descrição não corresponde a uma classe padrão de redes neurais associada ao reconhecimento de imagens e
> visão computacional.

### Q24 · #4001876702 · FGV Analista de Políticas Públicas e Gestão Governamental - Gestão de Tecnologia da Informação e Comunicação 2024 · sem resposta

*Prefeitura de Niterói (RJ)* · p. 194

Sobre Redes Neurais Artificiais, analise as afirmativas a seguir.

I. A função ReLU é um exemplo de função de ativação. Ela retorna 0 ao receber um valor negativo ou o próprio valor,
caso contrário.

II. Uma rede do tipo feedforward apresenta um tipo de retroalimentação, sendo muito utilizada por exemplo
no processamento de linguagem natural.

III. Uma Multi-layer Perceptron (MLP) é uma rede neural composta de uma camada de entrada, uma ou mais camadas ocultas
e uma camada de saída.

Está correto o que se afirma em

- **A)** I, apenas.
- **B)** I e II, apenas.
- **C)** I e III, apenas. ✅
- **D)** II e III, apenas.
- **E)** I, II e III.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (I) Correto. ReLU é função de ativação: para entradas negativas, devolve 0; para entradas não negativas, devolve o
> próprio valor (max(0,x)).
> 25. Conceitos e aplicações de aprendizado de máquina
>
> (II) Errado. Feedforward não possui retroalimentação (não há ciclos); retroalimentação é característica de redes
> recorrentes, comuns em tarefas como PLN.
> (III) Correto. MLP é formada por camada de entrada, uma ou mais camadas ocultas e camada de saída, caracterizando
> uma rede densa com múltiplas camadas.
> Gabarito: Letra C

### Q29 · #4001730518 · FGV Auditor de Controle Externo - Área Administrativa - Especialidade Ciência de Dados (TCE PA) 2024 · sem resposta

*Tribunal de Contas do Estado do Pará* · p. 200

As redes neurais artificiais (Artificial Neural Networks - ANN) constituem um grupo de algoritmos inspirados nas funções dos
neurônios no cérebro humano. Diversas arquiteturas de redes neurais são utilizadas para diferentes problemas, conforme suas
funcionalidades.
25. Conceitos e aplicações de aprendizado de máquina

Existe uma arquitetura de rede neural específica, especialmente apropriada ao reconhecimento de padrões de imagens e
vídeos, por possuir as seguintes propriedades:

• As informações fluem apenas em uma direção.

• As informações são propagadas em diferentes camadas neurais que filtram características (isto é, as features).

• As informações são propagadas em diferentes camadas que reduzem sua dimensionalidade.

Das opções a seguir, as redes que mais aderem às propriedades listadas acima são as redes

- **A)** de alimentação direta (feedforward).
- **B)** recorrentes.
- **C)** convolucionais. ✅
- **D)** generativas adversárias (GANs).
- **E)** de Hopfield.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Feedforward descreve o fluxo unidirecional, mas não caracteriza, por si só, camadas típicas de extração de
> features e redução de dimensionalidade (convolução/pooling) voltadas a imagens e vídeos.
> (b) Errado. Redes recorrentes (RNN) têm realimentação/loops e são mais associadas a sequências temporais,
> contrariando a ideia de fluxo apenas em uma direção.
> (c) Correto. CNNs usam camadas convolucionais para filtrar características (features) e camadas de pooling/estrides
> para reduzir dimensionalidade, com propagação feedforward, sendo muito usadas em imagens e vídeos.
> (d) Errado. GANs são uma arquitetura generativa (gerador + discriminador) focada em síntese/geração; não é definida
> principalmente por camadas de convolução e pooling para reconhecimento conforme as propriedades listadas.
> (e) Errado. Redes de Hopfield são recorrentes e associativas (memória), não voltadas à extração hierárquica de features
> e redução de dimensionalidade típicas de visão computacional.
> 25. Conceitos e aplicações de aprendizado de máquina
>
> Gabarito: Letra C

### Q30 · #4001694396 · FGV Tecnologista Pleno I - Desenvolvimento ou Aprimoramento de Sistema de Assimilação de Dados nas 2024 · sem resposta

*Instituto Nacional de Pesquisas Espaciais* · p. 203

Componentes do Sistema Terrestre (INPE)
Assimilação de dados profunda (Deep Data Assimilation - DDA) é uma técnica recente que integra aprendizado profundo e
assimilação.

Utiliza-se uma rede neural recorrente para aprender o processo de assimilação, que por sua vez é treinada a partir dos estados
de um sistema dinâmico e de seus resultados de assimilação correspondentes. Tais redes neurais recorrentes são
implementadas com o uso de funções de ativação, que introduzem não linearidades às saídas dos neurônios das redes.

Assinale a opção que menos se adequa às características esperadas para funções de ativação.

- **A)** Softmax.
- **B)** Sigmoid.
- **C)** Transformação Afim. ✅
- **D)** Tangente Hiperbólico.
- **E)** Unidade Linear Retificada (Rectified Linear Unit – ReLU).

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Softmax é não linear e costuma ser usada na camada de saída para converter logits em probabilidades,
> atendendo ao papel de ativação.
> (b) Errado. Sigmoid é não linear, diferenciável e comprime a saída para (0,1), característica típica de funções de
> ativação.
> (c) Correto. Transformação afim é essencialmente linear (com viés) e, sozinha, não introduz não linearidade; por isso é
> a que menos se adequa ao objetivo de ativação.
> (d) Errado. Tangente hiperbólica é não linear, diferenciável e mapeia para (-1,1), sendo comum em redes recorrentes.
> 25. Conceitos e aplicações de aprendizado de máquina
>
> (e) Errado. ReLU é não linear e simples, muito usada por reduzir saturação em parte do domínio e facilitar o
> treinamento.
> Gabarito: Letra C

### Q32 · #4001849503 · FGV Analista de Tecnologia da Informação - Desenvolvimento de Software (DATAPREV) 2024 · sem resposta

*Empresa de Tecnologia e Informações da Previdência Social* · p. 205

A Inteligência Artificial (IA) é uma área da ciência da computação que visa desenvolver sistemas capazes de realizar tarefas
que normalmente exigiriam inteligência humana.

O conceito que está mais diretamente relacionado ao desenvolvimento de sistemas que aprendem com os dados e melhoram
seu desempenho ao longo do tempo é o de

- **A)** Algoritmo Genético.
- **B)** Redes Neurais Artificiais. ✅
- **C)** Lógica Booleana.
- **D)** Busca Heurística.
- **E)** Programação Linear.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Algoritmos genéticos fazem busca/otimização inspirada na evolução, mas não caracterizam, de forma
> direta, sistemas que aprendem com dados para melhorar desempenho ao longo do tempo.
> (b) Correto. Redes neurais artificiais ajustam seus parâmetros a partir de dados (treinamento), aprendendo padrões e
> aprimorando o desempenho conforme recebem mais exemplos.
> (c) Errado. Lógica booleana trata de operações lógicas (verdadeiro/falso) e regras, não de aprendizado a partir de
> dados.
> 25. Conceitos e aplicações de aprendizado de máquina
>
> (d) Errado. Busca heurística orienta a exploração de soluções com heurísticas, mas não implica aprendizado contínuo
> com dados.
> (e) Errado. Programação linear resolve problemas de otimização com restrições lineares; não é, por si, um mecanismo
> de aprendizado com dados.
> Gabarito: Letra B

### Q33 · #4001892988 · FGV Auditor Fiscal Tributário da Receita Municipal - Tecnologia da Informação (SMF Cuiabá/MT) 2024 · sem resposta

*Secretaria Municipal de Fazenda de Cuiabá (MT)* · p. 206

Deseja-se implementar uma rede neural simples composta de um  neurônio com limiar igual a T para computar a operação
booleana “E” entre duas entradas binárias x1 e x2. A saída y deve obedecer a Tabela verdade abaixo. w1 e w2 são os pesos
das entradas.
Os valores de w1, w2 e T são, respectivamente

- **A)** 1, -1 e 1.
- **B)** 1, 1 e 0.
- **C)** 0, 0 e 1.
- **D)** 1, 1 e 1,5. ✅
- **E)** -1, -1 e 0.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> 25. Conceitos e aplicações de aprendizado de máquina
>
> A saída do neurônio será:
> - y = 1, se (w1·x1 + w2·x2) ≥ T
> - y = 0, caso contrário
> E nós queremos encontrar valores de w1, w2 e T (limiar) que satisfaçam a tabela acima. Testemos agora as alternativas:
> (a) Errado.
> (0,0): s=1⋅0+(-1)⋅0=0→ 0<1⇒ y = 0 (Ok)
> (0,1): s=0+(-1)⋅1=-1→ -1<1⇒ y = 0 (Ok)
> (1,0): s=1⋅1+(-1)⋅0=1→ 1≥1⇒ y = 1 (queríamos 0)
> (1,1): s=1⋅1+(-1)⋅1=0→ 0<1⇒ y = 0 (queríamos 1)
> (b) Errado.
> (0,0): s=0+0=0→ 0≥0⇒ y = 1 (queríamos 0)
> (c) Errado.
> (0,0): s=0→ 0<1⇒ y = 0 (Ok)
> (0,1): s=0→ y = 0 (Ok)
> (1,0): s=0→ y = 0 (Ok)
> (1,1): s=0→ 0<1⇒ y = 0 (queríamos 1)
> (d) Correto.
> (0,0): s=0→ 0<1,5⇒ y = 0 (Ok)
> (0,1): s=1→ 1<1,5⇒ y = 0 (Ok)
> (1,0): s=1→ 1<1,5⇒ y = 0 (Ok)
> (1,1): s=2→ 2≥1,5⇒ y = 1 (Ok)
> (e) Errado.
> (0,0): s=0→ 0≥0⇒ y = 1 (queríamos 0).
> Gabarito: Letra D

### Q34 · #4001893002 · FGV Auditor Fiscal Tributário da Receita Municipal - Tecnologia da Informação (SMF Cuiabá/MT) 2024 · sem resposta

*Secretaria Municipal de Fazenda de Cuiabá (MT)* · p. 207

Considere um neurônio com três entradas x1, x2 e x3. A cada entrada é atribuído um peso: w1, w2 e w3, de acordo com a
tabela. O limiar é representado por T.
25. Conceitos e aplicações de aprendizado de máquina

O valor de y quando x1 = 1, x2 = 1 e x3 = 0 é igual a

- **A)** - 0,1.
- **B)** 0. ✅
- **C)** 0,1.
- **D)** 0,2.
- **E)** 1.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> Sabemos que um neurônio com limiar T é ativado (produzindo saída 1) apenas se a soma ponderada das suas entradas
> for maior ou igual a T; caso contrário, a saída é 0.
> Temos que: y = (x1​⋅w1​) + (x2​⋅w2​) + (x3​⋅w3​). Agora substituindo os valores apresentados na tabela e no enunciado,
> temos que:
> 25. Conceitos e aplicações de aprendizado de máquina
>
> Y = (1 ⋅ 0,4) + (1 ⋅ -0,5) + (0 ⋅ 0,6)
> Y = 0,4 - 0,5 + 0,0 = -0,1
> Ora, como o resultado foi -0,1 e esse valor é menor que T (0,2), então o resultado que será retornado será 0.
> Gabarito: Letra B

### Q35 · #4001816570 · FGV Analista Previdenciário - Analista de Sistemas (MACAEPREV) 2024 · sem resposta

*Instituto de Previdência Social do Município de Macaé (RJ)* · p. 209

Deep learning (aprendizado profundo) é uma subárea do aprendizado de máquina que se concentra em algoritmos baseados
em redes neurais artificiais profundas. Essas redes neurais têm várias camadas intermediárias entre a entrada e a saída,
permitindo que o sistema aprenda representações de dados em múltiplos níveis de abstração.

Em deep learning, o seguinte conceito se refere ao processo de ajustar os pesos de uma rede neural durante o treinamento,
de modo a minimizar a função de perda:

- **A)** Inicialização de Pesos.
- **B)** Normalização.
- **C)** Propagação para Frente (Forward Propagation).
- **D)** Backpropagation. ✅
- **E)** Dropout.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Inicialização de pesos define valores iniciais antes do treino; não é o mecanismo de ajuste para minimizar a
> perda ao longo das épocas.
> (b) Errado. Normalização ajusta a escala/distribuição dos dados (ou ativações), ajudando a estabilidade do treino, mas
> não é o processo de atualizar pesos pela perda.
> (c) Errado. Forward propagation apenas calcula as saídas e a perda a partir das entradas e pesos atuais; não realiza a
> correção/atualização dos pesos.
> 25. Conceitos e aplicações de aprendizado de máquina
>
> (d) Correto. Backpropagation calcula os gradientes da função de perda em relação aos pesos e permite ajustá-los para
> reduzir o erro durante o treinamento.
> (e) Errado. Dropout é regularização: desativa neurônios aleatoriamente para reduzir overfitting; não é o procedimento
> de ajuste de pesos para minimizar a perda.
> Gabarito: Letra D

## Overfitting e underfitting (10)

### Q3 · #4001853370 · FGV Analista de Tecnologia da Informação - Inteligência da Informação (DATAPREV) 2024 · sem resposta

*Empresa de Tecnologia e Informações da Previdência Social* · p. 119

Um conjunto de dados foi particionado em dois subconjuntos, sendo um de treinamento e outro de testagem, ambos
utilizados exclusivamente para serem usados em seus objetivos originais (dados de treino para treinamento, e de teste para
testagem).

Em relação ao ajuste e validação de modelos em aprendizado de máquina, um modelo sofre overfitting quando

- **A)** apresenta bom desempenho nos dados de treinamento, mas tem baixo desempenho nos dados de teste. ✅
- **B)** é simples demais para capturar os padrões subjacentes nos dados.
- **C)** minimiza o erro nos dados de treinamento e os de teste, aumentando a correlação entre esses dois conjuntos.
- **D)** oferece uma matriz de confusão para um classificador detalhando seu desempenho.
- **E)** relaciona-se aos altos viés e variância do conjunto de dados.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Vamos à avaliação da solução em cada alternativa:
> A letra A está correta.
> Correto. O overfitting ocorre quando o modelo se ajusta demais aos dados de treinamento, capturando até ruídos e
> exceções, o que resulta em bom desempenho no treino, mas baixo desempenho no teste, devido à baixa capacidade
> de generalização;
> A letra B está incorreta.
> Errado. Isso descreve o underfitting, não o overfitting;
> A letra C está incorreta.
> Errado. No overfitting, há alta discrepância entre erro de treino e teste — a correlação entre eles não aumenta;
> A letra D está incorreta.
> Errado. A matriz de confusão é uma ferramenta de avaliação, não uma definição de overfitting;
> A letra E está incorreta.
> Errado. O overfitting está associado a baixa viés e alta variância, não a altos viés e variância simultaneamente
> Validação Cruzada
> A validação cruzada é uma técnica para avaliar a capacidade de generalização de um modelo, a
> partir de um conjunto de dados – é empregada quando se deseja realizar predições. Busca-se
> estimar o quão preciso é um modelo na prática, ou seja, o seu desempenho em um novo
> conjunto de dados. Idealmente, o modelo deve ser avaliado em amostras que não foram usadas
> para construir ou ajustar o modelo, de modo que forneçam um senso imparcial de eficácia do
> modelo.
> INCIDÊNCIA EM PROVA: MÉDIA
> VALIDAÇÃO CRUZADA
> Técnica de avaliação de modelos preditivos que consiste em dividir o conjunto de dados em
> múltiplas partes (ou folds) e, em ciclos, utilizar algumas dessas partes para treinar o modelo e as
> restantes para testá-lo, alternando essas funções até que todos os dados tenham sido usados
> como teste ao menos uma vez. O resultado é obtido pela média das métricas de desempenho de
> todos os ciclos, produzindo uma estimativa mais estável e confiável da capacidade de
> generalização do modelo, especialmente útil quando a quantidade de dados é limitada.
> 25. Conceitos e aplicações de aprendizado de máquina
>
> A Validação Cruzada pode ocorrer de forma exaustiva ou não-exaustiva. Vejamos os detalhes de
> cada uma dessas formas a seguir:
> Forma Exaustiva: essa técnica basicamente envolve testar o modelo de todas as formas
> possíveis – dividem-se os dados originais definidos em conjuntos de treinamento e teste
> (Ex: Leave-P-Out – LpO e Leave-One-Out – LoO).
> Para provas de concurso, a forma não-exaustiva é mais cobrada, portanto – nesse momento –
> basta saber que o LpO é uma abordagem que deixa de fora p observações ao fazer a validação
> […]

### Q12 · #4001545894 · FGV Auditor de Contas Públicas - Auditoria de Tecnologia da Informação (CGE PB) 2024 · sem resposta

*Controladoria-Geral do Estado da Paraíba* · p. 182

O cientista de dados João deverá criar um modelo de aprendizado de máquina com o objetivo de classificar transações de
cartão de crédito como "fraudulentas" ou "não fraudulentas". Dentre as métricas de avaliação da qualidade geral do modelo
criado, João deverá utilizar a que avalia o equilíbrio entre precisão e sensibilidade (recall):

- **A)** acurácia;
- **B)** F1-score; ✅
- **C)** especificidade;
- **D)** índice Jaccard (J);
- **E)** área sob a curva ROC (AUC-ROC).

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Acurácia mede o total de acertos (TP+TN) sobre o total, mas não expressa diretamente o equilíbrio entre
> precisão e sensibilidade (recall), podendo mascarar desempenho em classes desbalanceadas.
> (b) Correto. F1-score é a média harmônica entre precisão e recall, sendo a métrica clássica para avaliar o equilíbrio
> entre essas duas medidas, especialmente em problemas como detecção de fraude.
> (c) Errado. Especificidade foca na taxa de verdadeiros negativos (TN/(TN+FP)), avaliando a capacidade de identificar
> “não fraudulentas”, e não o equilíbrio entre precisão e recall.
> (d) Errado. Índice Jaccard mede similaridade entre conjuntos (TP/(TP+FP+FN)); embora se relacione a acertos em
> positivos, não é a métrica padrão para balancear precisão e recall como o F1.
> (e) Errado. AUC-ROC resume o desempenho ao variar limiares (trade-off TPR vs FPR), mas não mede diretamente o
> equilíbrio entre precisão e sensibilidade (recall).
> Gabarito: Letra B

### Q13 · #4001545895 · FGV Auditor de Contas Públicas - Auditoria de Tecnologia da Informação (CGE PB) 2024 · sem resposta

*Controladoria-Geral do Estado da Paraíba* · p. 182

O auditor de contas públicas João está desenvolvendo um modelo de aprendizado de máquina para identificar transações
financeiras suspeitas em uma auditoria de contas. Após treinar o modelo, João observa que esse tem um desempenho
excelente nos dados de treinamento, mas apresenta um desempenho ruim nos dados de teste, com uma alta taxa de erro.
25. Conceitos e aplicações de aprendizado de máquina

Nesse contexto, o problema observado por João, do modelo ajustar-se excessivamente aos dados de treinamento, é
denominado:

- **A)** bias (viés);
- **B)** overfitting; ✅
- **C)** underfitting;
- **D)** oversampling;
- **E)** undersampling.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Viés (bias) é erro sistemático do modelo, típico de modelos simples que não capturam o padrão; não
> explica “ótimo no treino e ruim no teste”.
> (b) Correto. Overfitting é o ajuste excessivo aos dados de treinamento, com baixa generalização e alta taxa de erro em
> dados de teste.
> (c) Errado. Underfitting ocorre quando o modelo é simples demais e vai mal tanto no treinamento quanto no teste.
> (d) Errado. Oversampling é técnica de balanceamento (aumentar a classe minoritária), não o fenômeno de superajuste
> ao treino.
> (e) Errado. Undersampling reduz exemplos da classe majoritária para balancear dados; não caracteriza desempenho
> ótimo no treino e ruim no teste.
> Gabarito: Letra B

### Q18 · #4001753772 · FGV Analista de Pesquisa Energética - Meio Ambiente/Geoprocessamento/Meio Físico (EPE) 2024 · sem resposta

*Empresa de Pesquisa Energética* · p. 187

Durante o treinamento de um modelo de aprendizado de máquina, percebe-se que o modelo tem uma alta precisão no
conjunto de treinamento, mas uma baixa precisão para o conjunto de novos dados.
Valores previstos pelo
modelo
Valores reais
correspondentes
5,0
5,2
5,5
5,2
4,5
5,0
4,0
3,8
4,8
4,5
25. Conceitos e aplicações de aprendizado de máquina

Isso indica um(a)

- **A)** underfitting, já que a quantidade de dados é insuficiente, resultando em alta variabilidade nos resultados e baixa precisão no conjunto de teste.
- **B)** overfitting, já que o modelo é excessivamente ajustado aos dados de treinamento. ✅
- **C)** normalização incorreta dos dados, já que o modelo é muito simples para capturar as relações subjacentes nos dados.
- **D)** escolha incorreta do algoritmo, já que isso resulta em baixa precisão no conjunto de treinamento e no conjunto de teste.
- **E)** falta de dados suficientes, já que resulta em desempenho insatisfatório tanto no treinamento quanto no teste.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Underfitting tende a gerar baixo desempenho já no treinamento, pois o modelo não consegue aprender
> bem os padrões dos dados.
> (b) Correto. Alta precisão no treino e baixa em novos dados indica baixa generalização: o modelo “decorou” o
> conjunto de treinamento (overfitting).(c) Errado. O enunciado descreve problema de generalização; “modelo muito
> simples” remete a underfitting, não a normalização.
> (d) Errado. A alternativa fala em baixa precisão tanto no treino quanto no teste, o que não corresponde ao cenário
> (treino alto, teste baixo).
> (e) Errado. Falta de dados pode afetar, mas a descrição “ruim no treino e no teste” não é a do enunciado.

### Q22 · #4001926758 · FGV Auditor de Controle Externo - Tecnologia da Informação - Sistemas Engenharia de Dados e Ciência de Dados 2025 · sem resposta

*Tribunal de Contas do Estado do Piauí* · p. 192

Com relação ao ajuste de dados e a aplicação de modelos preditivos de aprendizado de máquina, analise os itens a seguir.

I. O subajuste (underfitting) indica baixa capacidade preditiva do modelo para os dados de treinamento.

II. O superajuste (overfitting) impacta negativamente a capacidade de generalização do modelo.

III. A presença de ruído nos dados favorece a ocorrência de superajuste (overfitting) do modelo.

Está correto o que se afirma em

- **A)** I, apenas.
- **B)** I e II, apenas.
- **C)** I e III, apenas.
- **D)** II e III, apenas.
- **E)** I, II e III. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (I) Correto. No underfitting, o modelo é simples demais e não aprende bem nem o padrão do treino, resultando em
> baixo desempenho preditivo já nos dados de treinamento.
> (II) Correto. No overfitting, o modelo “decora” particularidades do treino e perde capacidade de generalizar, piorando
> o desempenho em dados novos.
> 25. Conceitos e aplicações de aprendizado de máquina
>
> (III) Correto. Ruído (variações aleatórias/erros) pode ser aprendido como se fosse padrão, aumentando a chance de
> overfitting.
> Gabarito: Letra E

### Q27 · #4001892018 · FGV Analista Judiciário - Tecnologia da Informação (TJ MT) 2024 · sem resposta

*Tribunal de Justiça do Estado de Mato Grosso* · p. 198

A divisão dos dados por ocasião das tarefas de aprendizado de máquina deve ser feita com todo critério técnico para evitar
problemas nos modelos gerados.

No contexto dessa divisão dos dados, assinale a afirmativa correta acerca do processo de overfitting em aprendizado de
máquina.

- **A)** O modelo generaliza bem para dados novos, apresentando baixa taxa de erro tanto em dados de treino quanto em dados de teste.
- **B)** O modelo se ajusta excessivamente aos dados de treino, mas apresenta baixo desempenho em dados de teste. ✅
- **C)** O modelo apresenta alto desempenho em dados de teste, mas baixo desempenho em dados de treino.
- **D)** O modelo é incapaz de aprender padrões dos dados de treino, resultando em alto erro de treino e de teste.
- **E)** O modelo é robusto e apresenta desempenho constante independentemente do conjunto de dados analisado.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Baixo erro em treino e teste indica boa generalização; não caracteriza overfitting, que ocorre quando o
> modelo “decora” o treino e perde desempenho fora dele.
> (b) Correto. Overfitting é o ajuste excessivo ao conjunto de treino, com bom resultado no treino, mas piora ao avaliar
> dados novos (teste/validação).
> (c) Errado. Baixo desempenho no treino e alto no teste não é o padrão esperado; overfitting tende a elevar o
> desempenho no treino e reduzir no teste.
> (d) Errado. Alto erro em treino e teste indica underfitting (modelo simples/incapaz de capturar padrões), não
> overfitting.
> (e) Errado. Desempenho constante e robusto em diferentes conjuntos sugere boa generalização; overfitting, ao
> contrário, é sensível a dados novos.
> Gabarito: Letra B

### Q28 · #4001677843 · FGV Analista - Tecnologia da Informação - Ciências de Dados - Perfil 7 (CVM) 2024 · sem resposta

*Comissão de Valores Mobiliários* · p. 198

25. Conceitos e aplicações de aprendizado de máquina

Considere um modelo de rede neural projetado para tarefas de classificação de imagens. A arquitetura da rede consiste em
várias camadas, incluindo camadas de entrada, ocultas e de saída. Durante o treinamento, o modelo aprende a atribuir
imagens de entrada a classes predefinidas (por exemplo, “gato”, “cachorro”, “pássaro”, etc.).

Sobre o papel da camada de saída nessa rede neural, é correto afirmar que ela:

- **A)** garante que a rede neural generalize bem para dados não vistos, prevenindo o sobreajuste;
- **B)** ajusta os pesos dos neurônios ocultos para minimizar o erro de classificação durante o treinamento;
- **C)** mapeia as características aprendidas para rótulos de classe específicos com base em padrões aprendidos; ✅
- **D)** realiza a extração de características aprendendo representações hierárquicas a partir de valores de pixel brutos;
- **E)** calcula a soma ponderada das características de entrada e aplica uma função de ativação para produzir probabilidades de classe.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Generalização e prevenção de sobreajuste dependem de técnicas como regularização, dropout e validação;
> a camada de saída não “garante” isso por si só.
> (b) Errado. O ajuste de pesos ocorre via retropropagação e otimizador, afetando todas as camadas; a saída apenas
> fornece o sinal (predição/erro) para o cálculo da perda.
> (c) Correto. A camada de saída transforma as características aprendidas nas camadas anteriores em rótulos de classe,
> associando padrões internos às classes (“gato”, “cachorro” etc.).
> (d) Errado. Extração de características e representações hierárquicas é função típica das camadas ocultas (Ex:
> convolucionais), não da camada de saída.
> (e) Errado. Soma ponderada e ativação existem, mas “produzir probabilidades” é um caso específico (Ex: softmax). O
> papel central cobrado é o mapeamento das features para classes, como em (c).
> Gabarito: Letra C

### Q37 · #4001748956 · FGV Analista de Gestão Corporativa - Tecnologia da Informação - Ciência de Dados (EPE) 2024 · sem resposta

*Empresa de Pesquisa Energética* · p. 212

As técnicas de aprendizado supervisionado estão baseadas na determinação de modelos capazes de otimizar o mapeamento
entre entradas e saídas de um conjunto de dados. Por vezes, o processo de treinamento pode gerar modelos muito
complexos que “aprendem” o ruído existente nos conjuntos de dados, caracterizando o fenômeno de sobreajuste ou
overfitting.

Um método que pode ajudar a mitigar a ocorrência do overfitting consiste em

I. dividir o conjunto de dados em k partes;

II. utilizar uma das partes para teste e as outras k-1 para treinamento;

III. repetir o processo para cada uma das k partes do conjunto de dados; e

IV. avaliar a média das métricas de performance para o modelo.

O método acima é chamado de

- **A)** k vizinhos mais próximos (k nearest neighbors ou k-NN).
- **B)** retropropagação (backpropagation).
- **C)** validação cruzada (cross-validation). ✅
- **D)** regularização Lasso (Lasso regularization).
- **E)** comitê de modelos (model ensembling).

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. k-NN é um algoritmo de classificação/regressão baseado em vizinhos no espaço de atributos, não um
> procedimento de dividir dados em k partes e alternar treino/teste.
> (b) Errado. Backpropagation é o método de ajuste de pesos em redes neurais via cálculo de gradientes, não a
> estratégia de reamostragem descrita (k-partições e repetição).
> (c) Correto. A descrição (dividir em k partes, treinar em k-1, testar na restante, repetir e tirar a média) caracteriza a
> validação cruzada k-fold, usada para estimar desempenho e reduzir overfitting.
> (d) Errado. Lasso é regularização por penalidade L1 para reduzir complexidade/selecionar variáveis, mas não envolve o
> ciclo de k-partições com média de métricas.
> (e) Errado. Ensemble combina previsões de múltiplos modelos (bagging/boosting/stacking); embora ajude na
> generalização, não é o procedimento de k-fold descrito.
> Gabarito: Letra C

### Q38 · #4001888161 · FGV Analista Legislativo - Informática Legislativa (CD) 2023 · sem resposta

*Câmara dos Deputados* · p. 213

Joselito é um desenvolvedor especializado em inteligência artificial e trabalha para uma renomada indústria.
Recentemente, ele finalizou o treinamento de um modelo de visão computacional, cujo objetivo é identificar se
os colaboradores estão utilizando capacetes enquanto circulam pelo chão de fábrica, visando a assegurar o cumprimento das
normas de segurança. Durante a apresentação do projeto para a equipe de liderança, o modelo demonstrou alta acurácia na
maioria das situações.
Entretanto, houve um padrão atípico de erro: o chefe de Joselito, que é calvo, foi consistentemente identificado pelo modelo
como estando de capacete, ainda que estivesse sem capacete.
Com base nessas informações, assinale a opção que indica a causa mais provável do comportamento anômalo observado
no modelo de Joselito.

- **A)** O modelo foi treinado com um conjunto de dados desbalanceado tendo muito mais exemplos de pessoas usando capacetes do que sem.
- **B)** O chefe de Joselito tem características faciais únicas que o modelo não conseguiu aprender corretamente durante o treinamento.
- **C)** O modelo está superajustado (overfitting), capturando detalhes muito específicos do conjunto de treinamento que não generalizam bem para dados não vistos.
- **D)** O conjunto de dados de treinamento não tinha uma quantidade balanceada de pessoas calvas sem utilizar o capacete, fazendo o modelo associar erroneamente a calvície com o uso de capacete. ✅
- **E)** A resolução da câmera utilizada durante a demonstração era significativamente inferior à usada para coletar imagens do conjunto de dados de treinamento, levando o modelo a interpretar incorretamente características faciais.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Desbalanceamento geral (mais “com capacete”) tende a aumentar falsos positivos em vários perfis, não um
> erro sistemático concentrado em pessoas calvas.
> (b) Errado. “Características faciais únicas” explicaria falhas aleatórias/individuais, mas não a associação repetida de
> calvície com capacete.
> (c) Errado. Overfitting costuma gerar baixa generalização de forma ampla; aqui o padrão é específico e sugere viés de
> representatividade de um subgrupo no treino.
> (d) Correto. Poucos/nenhum exemplo de calvos sem capacete no treino leva o modelo a aprender correlação espúria:
> calvície → “com capacete”.
> (e) Errado. Resolução inferior afetaria o desempenho de modo mais generalizado, não um viés consistente apenas para
> pessoas calvas.
> Gabarito: Letra D

### Q42 · #4000998763 · FGV Auditor Federal de Finanças e Controle - Tecnologia da Informação (CGU) 2021 · sem resposta

*Controladoria-Geral da União* · p. 217

Um time de ciência de dados utilizou um modelo linear para resolver uma tarefa de análise de dados financeiros provenientes
de diferentes unidades de uma organização. Um membro do time, que não participou da modelagem, testa o modelo e
verifica que ele apresenta um péssimo resultado.

Preocupado, ele busca os resultados apresentados no treino e pode concluir que ocorreu:

- **A)** underfitting, se o resultado do treino foi ótimo. Uma possível solução é a utilização de um modelo mais complexo e a redução do tempo de treinamento;
- **B)** underfitting, se o resultado do treino também foi péssimo. Uma possível solução é a utilização de um modelo menos complexo e métodos de validação cruzada;
- **C)** overfitting, se o resultado do treino também foi péssimo. Uma possível solução é a utilização de técnicas de regularização e métodos de validação cruzada;
- **D)** overfitting, se o resultado do treino foi ótimo. Uma possível solução é a utilização de um modelo menos complexo e métodos de validação cruzada; ✅
- **E)** overfitting, se o resultado do treino foi ótimo. Uma possível solução é a utilização de um modelo mais complexo e o aumento do tempo de treinamento.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> 25. Conceitos e aplicações de aprendizado de máquina
>
> (a) Errado. Treino ótimo e teste ruim caracteriza overfitting, não underfitting; além disso, “reduzir tempo de
> treinamento” não é a medida típica para esse cenário.
> (b) Errado. Se treino e teste são ruins, o quadro é de underfitting, mas a solução proposta (modelo menos complexo)
> tende a piorar a capacidade de ajuste.
> (c) Errado. Overfitting não ocorre quando o treino também é péssimo; regularização e validação cruzada ajudam, mas
> o diagnóstico do item não bate.
> (d) Correto. Treino ótimo e teste péssimo indicam overfitting (memorização do treino). Mitiga-se com modelo menos
> complexo e validação cruzada para melhor generalização.
> (e) Errado. Em overfitting, aumentar complexidade e tempo de treinamento tende a agravar a falta de generalização,
> não a resolver.
> Gabarito: Letra D
> Referências e links deste capítulo
> 1
> 2
> 3
> 4
> 5
>  Trata-se de uma função estritamente crescente que varia [-∞,+∞] horizontalmente e [0,1]
> verticalmente. Por conta de seu formato, pode ser chamada de Função em S.
> Seria o equivalente a um hiperplano dentro de um espaço tridimensional.
> Esse termo se refere ao fato de que essa parte da rede neural não é vista diretamente nem
> pelas nem pelas entradas nem pelas saídas. É como se fosse uma caixa-preta em que
> entregamos um valor, ela faz uma série de processamentos e retorna um resultado.
> Não há um consenso sobre a quantidade mínima de camadas ocultas para se considerar
> uma rede neural como rede profunda.
> Apesar de complexo, é até possível modelar a aleatoriedade de um conjunto de dados, mas
> não de dados individuais.
> 25. Conceitos e aplicações de aprendizado de máquina
>
> Denuncie a pirataria
> Os cursos de nosso site são protegidos por direitos autorais (copyright), nos termos da Lei
> 9.610/98, que altera, atualiza e consolida a legislação sobre direitos autorais e dá outras
> providências.
> Grupos de rateio e pirataria são clandestinos, violam a lei e prejudicam os professores que elaboram
> os cursos.
> As pessoas que compram os cursos para revenda desenvolvem atividade ilegal, e já estão em curso
> diversas ações judiciais nos Tribunais de Justiça por este motivo.
> Garantimos o sigilo absoluto dos dados do denunciante, e pedimos que inclua em sua denúncia o
> link (ou e-mail) enviado pelos piratas.
> Caso tenha recebido proposta de participação em atividades desta natureza, faça sua denúncia!
> 25. Conceitos e aplicações de aprendizado de máquina

## (sem heading) (4)

### Q5 · #4002131766 · FGV Analista - Área Administrativa - Área Tecnologia da Informação (MP RJ) 2025 · sem resposta ⚠️ figura

*Ministério Público do Estado do Rio de Janeiro* · p. 173

A função sigmoide, cujo gráfico tem a forma de “S”, é uma das funções de ativação mais comumente usadas na construção
de redes neurais. A sigmoide é definida como uma função estritamente crescente que exibe um equilíbrio elegante entre
comportamento linear e não linear. Assinale a opção que define uma função sigmoide.

- **A)** σ(x) = (exp(x) – exp (-x))/ (1 + a(exp(x) + exp (-x))) onde a é o parâmetro de variação da função sigmoide.
- **B)** σ(x) = (exp(x) + exp (-x))/ (1 - a(exp(x) - exp (x))) onde a é o parâmetro de crescimento da função sigmoide.
- **C)** σ(x) = 1 / (exp(x) - exp (-ax)) onde a é o parâmetro de expansão da função sigmoide.
- **D)** σ(x) = 1/ (1 - exp (ax)), onde a é o parâmetro de desenvolvimento da função sigmoide. 25. Conceitos e aplicações de aprendizado de máquina
- **E)** σ(x) = 1/ (1 + exp (-ax)), onde a é o parâmetro de inclinação da função sigmoide. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> Vamos à avaliação da solução em cada alternativa:
> A letra A está incorreta.
> Errado. A expressão se assemelha a uma variação de funções hiperbólicas e não apresenta a forma logística padrão
> “1/(1+exp(…))” típica da sigmoide usada em redes neurais.
> A letra B está incorreta.
> Errado. A fórmula está inconsistente (denominador com termos mal definidos) e não corresponde ao formato sigmoidal
> em “S” baseado em 1/(1+exp(…)).
> A letra C está incorreta.
> Errado. A sigmoide clássica é limitada e bem definida como razão logística; “1/(exp(x) − exp(−ax))” não representa a
> forma padrão nem garante o comportamento sigmoidal descrito.
> A letra D está incorreta.
> Errado. “1/(1 − exp(ax))” pode ter descontinuidade (denominador pode zerar) e não caracteriza a curva suave em “S”
> típica de função de ativação sigmoide.
> A letra E está correta.
> Correto. A forma logística σ(x)=1/(1+exp(−ax)) é a definição clássica de sigmoide; o parâmetro “a” controla a inclinação
> (quão “íngreme” fica o “S”).

### Q9 · #4002300614 · FGV Analista de Gestão - Tecnologia da Informação (AgSUS) 2025 · sem resposta ⚠️ figura

*Agência Brasileira de Apoio à Gestão do Sistema Único de Saúde* · p. 178

Com relação à área de visão computacional, avalie as afirmativas a seguir e assinale (V) para verdadeira e (F) para falsa.
( ) A tecnologia Utiliza câmeras, sensores e algoritmos avançados treinados com grandes quantidades de dados visuais e
imagens para permitir que máquinas interpretem, analisem e extraiam dados significativos de imagens e vídeos, possibilitando
inclusive o reconhecimento, rastreamento e classificação de itens específicos.
( ) Algoritmos de machine learning (ML) que empregam redes neurais podem ser empregados, como: aprendizado profundo,
para realizar processamento automático de diferentes aspectos dos dados da imagem; redes neurais convolucionais (CNNs),
que utilizam um sistema de rotulagem para categorizar dados visuais; e, redes neurais recorrentes (RNNs), que podem analisar
vídeos e entender as relações entre as imagens.
( ) A visão computacional altera a imagem dando sentido ao seu conteúdo visual e realiza tarefas, como a rotulagem.
As afirmativas são, segundo a ordem apresentada,
25. Conceitos e aplicações de aprendizado de máquina

- **A)** F - V - V.
- **B)** V - V - F. ✅
- **C)** V - F - F.
- **D)** V - F - V.
- **E)** F - F - F.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (V) A Visão Computacional realmente utiliza câmeras, sensores e algoritmos (especialmente os baseados em IA) para
> interpretar imagens e vídeos, realizando tarefas como detecção, rastreamento, segmentação e classificação de objetos.
> (V)  Deep learning é realmente usado para processar automaticamente dados visuais; CNNs são as redes mais comuns
> para classificar imagens e detectar padrões espaciais; e RNNs, apesar de menos usadas para imagem estática, são
> aplicáveis em vídeos, pois conseguem modelar sequências temporais, analisando relações entre quadros.
> (F)  A visão computacional não altera a imagem para dar sentido a ela. O que ela faz é interpretar e extrair
> informações da imagem sem modificá-la. Tarefas como rotulagem, detecção de objetos, segmentação etc. são feitas
> com base na análise da imagem original, mas não há modificação do conteúdo visual como parte do processo de
> "entendimento".
> Gabarito: Letra B

### Q17 · #4001694398 · FGV Tecnologista Pleno I - Desenvolvimento ou Aprimoramento de Sistema de Assimilação de Dados nas 2024 · sem resposta ⚠️ figura

*Instituto Nacional de Pesquisas Espaciais* · p. 186

Componentes do Sistema Terrestre (INPE)
A integração de técnicas de inteligência artificial e aprendizado de máquina com assimilação de dados pode aumentar a
confiabilidade das previsões por introduzir modelos orientados a dados obtidos por meio de observações. A performance dos
modelos de aprendizado de máquina pode ser medida por algumas métricas, como por exemplo a métrica Mean Absolute
Error (MAE).
Considere um modelo de regressão usado para prever valores de uma variável, conforme a tabela a seguir.
25. Conceitos e aplicações de aprendizado de máquina

O MAE para o conjunto de dados representado na tabela será

- **A)** –0,1.
- **B)** –0,02.
- **C)** 0,02.
- **D)** 0,102.
- **E)** 0,3. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> Para calcular o MAE (Mean Absolute Error), soma-se o valor absoluto dos erros e divide-se pela quantidade de
> observações. Erros absolutos:
> |5,0 − 5,2| = 0,2
> |5,5 − 5,2| = 0,3
> |4,5 − 5,0| = 0,5
> |4,0 − 3,8| = 0,2
> |4,8 − 4,5| = 0,3
> Soma dos erros = 0,2 + 0,3 + 0,5 + 0,2 + 0,3 = 1,5. Logo, temos que: MAE = 1,5 ÷ 5 = 0,3.
> Gabarito: Letra

### Q31 · #4001753771 · FGV Analista de Pesquisa Energética - Meio Ambiente/Geoprocessamento/Meio Físico (EPE) 2024 · sem resposta ⚠️ figura

*Empresa de Pesquisa Energética* · p. 204

A respeito de um projeto de reconhecimento de imagem, em que foi decidido usar uma Rede Neural Convolucional (CNN).
Assinale a opção que apresenta a característica que a diferencia e a torna especialmente eficaz para tarefas de visão
computacional.

- **A)** Uso de funções de ativação não-lineares.
- **B)** Adoção de camadas convolucionais que capturam características espaciais. ✅
- **C)** Capacidade de realizar previsão de séries temporais.
- **D)** Uso de validação cruzada.
- **E)** Redução de dimensionalidade.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado. Funções de ativação não-lineares existem em várias redes neurais; não são o diferencial específico das CNNs
> para visão.
> A letra B está correta.
> Correto. Camadas convolucionais exploram a estrutura espacial da imagem, aprendendo filtros que detectam padrões
> locais (bordas, texturas, formas), o que as torna muito eficazes em visão computacional.
> Gabarito: Letra B
> A letra C está incorreta.
> Errado. Previsão de séries temporais é típica de modelos voltados a sequências (Ex: RNN/LSTM/Transformers), não a
> característica distintiva de CNNs em imagens.
> 25. Conceitos e aplicações de aprendizado de máquina
>
> A letra D está incorreta.
> Errado. Validação cruzada é técnica de avaliação/validação de modelos e pode ser usada com qualquer algoritmo, não
> é característica de CNN.
> A letra E está incorreta.
> Errado. Redução de dimensionalidade pode ocorrer em vários métodos (PCA, autoencoders etc.); em CNN, o ponto
> central é capturar relações espaciais via convolução.

## Detecção de Anomalias: tipos e classificação (1)

### Q8 · #4002300492 · FGV Analista de Gestão - Tecnologia da Informação (AgSUS) 2025 · sem resposta

*Agência Brasileira de Apoio à Gestão do Sistema Único de Saúde* · p. 177

Um analista de dados da AgSUS sabe que a detecção de anomalias, ou detecção de valores discrepantes, é a identificação de
uma observação, evento ou ponto de dados que se desvia do que é padrão ou esperado, tornando-o inconsistente em
relação ao resto do conjunto de dados. Relacione os tipos de anomalias de dados às suas respectivas definições.
1. Anomalias não intencionais.
2. Anomalias pontuais.
3. Anomalias contextuais.
4. Anomalias coletivas.
( ) Essas anomalias, também conhecidas como valores discrepantes globais, são pontos de dados individuais que estão muito
fora do restante do conjunto de dados. Um exemplo desses tipo anomalia é um saque de conta bancária que é
significativamente maior do que qualquer um dos saques anteriores do usuário;
( ) Essas anomalias envolvem um conjunto de instâncias de dados que juntas se desviam da norma, mesmo que as instâncias
individuais possam parecer normais. Um exemplo desse tipo de anomalia seria um conjunto de dados de tráfego de rede que
mostra um aumento repentino no tráfego de vários endereços IP ao mesmo tempo;
( ) Essas anomalias são pontos de dados que se desviam da norma devido a erros ou ruído no processo de coleta de dados.
Esses erros podem ser sistemáticos ou aleatórios, originados por problemas como sensores defeituosos ou erro humano
durante a entrada de dados. Esse tipo de anomalia pode distorcer o conjunto de dados, dificultando a obtenção de insights
precisos;
( ) Essas anomalias são pontos de dados que se desviam da norma dentro de um contexto específico. Essas anomalias não
são necessariamente valores discrepantes quando consideradas isoladamente, mas se tornam anômalas quando vistas dentro
de seu contexto específico. Por exemplo, considere o uso de energia. Se houver um aumento repentino no consumo de
energia ao meio-dia, quando normalmente nenhum membro da família está em casa. Este dado pode não ser um valor
discrepante quando comparado ao consumo de energia pela manhã ou à noite (quando as pessoas geralmente estão em
casa), mas é anômalo em relação ao horário em que ocorreu.
A relação correta, na ordem dada, é:
25. Conceitos e aplicações de aprendizado de máquina

- **A)** 4 – 3 – 1 – 2.
- **B)** 2 – 4 – 1 – 3. ✅
- **C)** 3 – 2 – 4 – 1.
- **D)** 1 – 2 – 3 – 4.
- **E)** 3 – 4 – 1 – 2.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> Anomalias pontuais são valores discrepantes individuais; coletivas envolvem grupos de dados; não intencionais
> decorrem de erros ou ruído; e contextuais dependem do contexto em que ocorrem;
> Gabarito: Letra B

## Aprendizado de máquina: tipos de aprendizado e tipos de problema (12)

### Q10 · #4002270986 · FGV Analista de Controle Externo - Tecnologia da Informação (TCE PE) 2025 · sem resposta

*Tribunal de Contas do Estado de Pernambuco* · p. 179

Texto de apoio 
Em aplicações modernas de ciência de dados, como reconhecimento de padrões e previsão de comportamento, o
aprendizado supervisionado tem se destacado por utilizar conjuntos de dados rotulados para treinar modelos capazes de
generalizar para novos exemplos.
Enunciado
25. Conceitos e aplicações de aprendizado de máquina

Assinale a afirmativa que descreve corretamente uma característica fundamental do aprendizado supervisionado em Machine
Learning.

- **A)** Modelos supervisionados não utilizam dados rotulados, pois aprendem padrões de forma autônoma com base em agrupamentos naturais.
- **B)** Em aprendizado supervisionado, o modelo é treinado com dados de entrada e suas respectivas saídas esperadas, permitindo que ele aprenda a prever rótulos para novos dados. ✅
- **C)** O aprendizado supervisionado é ideal apenas para problemas de agrupamento, como segmentação de clientes sem dados prévios.
- **D)** A principal vantagem do aprendizado supervisionado é que ele não requer validação ou avaliação do modelo, pois a acurácia é garantida pela presença de rótulos.
- **E)** Técnicas supervisionadas não podem ser aplicadas em regressão, sendo utilizadas exclusivamente para problemas de classificação binária.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Descreve aprendizado não supervisionado (agrupamentos) e nega o uso de rótulos, que é a base do
> supervisionado.
> (b) Correto. Treina com pares entrada–saída (rótulos), aprendendo uma função para prever o rótulo/valor de novos
> exemplos.
> (c) Errado. Agrupamento/segmentação sem rótulos é típico de aprendizado não supervisionado, não do
> supervisionado.
> (d) Errado. Mesmo com rótulos, é necessário validar/avaliar (Ex: teste/validação cruzada) para medir generalização e
> evitar overfitting.
> (e) Errado. Supervisionado aplica-se tanto a classificação quanto a regressão (previsão de valores contínuos), não só
> classificação binária.
> Gabarito: Letra B

### Q11 · #4001516230 · FGV 25. Conceitos e aplicações de aprendizado de máquina 2024 · sem resposta

*Prefeitura de Belo Horizonte (MG)* · p. 180

Auditor de Controle Interno -Ciência da Computação (Pref Belo Horizonte/MG)
Sobre o Aprendizado de Máquina, analise as afirmativas a seguir e assinale (V) para a verdadeira e (F) para a falsa.

( ) Aprendizado supervisionado é um tipo de aprendizado de máquina em que o modelo é treinado em um dataset rotulado.

( ) Aprendizado não supervisionado é um tipo de aprendizado de máquina em que o modelo é treinado em um dataset não
rotulado e a estrutura subjacente dos dados é descoberta pelo algoritmo.

( ) Aprendizado por reforço é um tipo de aprendizado de máquina em que o modelo é treinado para prever o resultado de
uma variável dependente com base em variáveis independentes.

As afirmativas são, respectivamente,

- **A)** V – V – V.
- **B)** F – V – F.
- **C)** V – F – F.
- **D)** V – V – F. ✅

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (V) Aprendizado supervisionado usa dados rotulados, ou seja, o modelo aprende com exemplos que já têm as
> respostas — Verdadeira;
> (V) Aprendizado não supervisionado lida com dados não rotulados, buscando padrões ou agrupamentos por conta
> própria — Verdadeira;
> (F) Aprendizado por reforço não é usado para prever variável dependente com base em independentes. Trata-se de um
> agente que aprende com base em recompensas e punições, interagindo com o ambiente
> Gabarito: Letra D
> 25. Conceitos e aplicações de aprendizado de máquina

### Q14 · #4001662295 · FGV Analista de Controle Externo - Especialidade: Tecnologia da Informação (TCE GO) 2024 · sem resposta

*Tribunal de Contas do Estado de Goiás* · p. 183

Os modelos de aprendizado de máquina desempenham um papel fundamental na análise e interpretação de dados em uma
variedade de domínios.

Uma característica dos modelos de aprendizado de máquina supervisionados e não supervisionados é que modelos
supervisionados
25. Conceitos e aplicações de aprendizado de máquina

- **A)** exploram a detecção de outliers, enquanto modelos não supervisionados usam dados representados em formatos como XML ou JSON para treinamento..
- **B)** geralmente têm menos tendência ao overfitting do que modelos não supervisionados.
- **C)** requerem dados rotulados para treinamento, enquanto modelos não supervisionados podem funcionar com dados não rotulados. ✅
- **D)** são mais adequados para tarefas de análise exploratória de dados, enquanto modelos não supervisionados são mais adequados para previsão de séries temporais.
- **E)** são usados apenas para classificação, enquanto modelos não supervisionados são usados apenas para agrupamento.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Detecção de outliers é típica de abordagens não supervisionadas; e o formato (XML/JSON) é apenas
> representação/armazenamento, não critério que diferencie o tipo de aprendizado.
> (b) Errado. Overfitting se relaciona a complexidade do modelo, volume de dados e regularização, não sendo uma
> “tendência geral” que separe supervisionado de não supervisionado.
> (c) Correto. Modelos supervisionados dependem de rótulos (classe/valor-alvo) para aprender a relação entrada →
> saída; já os não supervisionados extraem padrões/estrutura sem rótulos.
> (d) Errado. Análise exploratória costuma se beneficiar de técnicas não supervisionadas (Ex: clustering, redução de
> dimensionalidade); previsão de séries temporais é tipicamente tarefa supervisionada.
> (e) Errado. Supervisionado não se limita a classificação (há regressão, previsão etc.) e não supervisionado não se limita
> a agrupamento (há associação, redução de dimensionalidade, detecção de anomalias etc.).
> Gabarito: Letra C

### Q15 · #4001628789 · FGV Analista de Sistemas - Administrador de Banco de Dados; Infraestrutura e O&M (SES-MT) 2024 · sem resposta

*Secretaria de Estado de Saúde de Mato Grosso* · p. 184

Relacione os algoritmos populares listados a seguir, às suas respectivas definições.
1. Algoritmos de classificação

2. Algoritmos de clustering
3. Algoritmos de gradient boosting
25. Conceitos e aplicações de aprendizado de máquina

4. Algoritmos de regressão linear

(  ) Usam cálculos preditivos para atribuir dados a categorias predefinidas.

(  ) mostram ou preveem a relação entre duas variáveis ou dois fatores ajustando uma linha reta contínua aos dados.

(  ) Produzem um modelo de previsão que agrupa modelos de previsão fracos por meio de um processo de ensembling
que aprimora o desempenho geral do modelo

(  ) Dividem os dados em vários grupos determinando o nível de similaridade entre os pontos de dados.

Assinale a opção que indica a relação correta, segundo a ordem apresentada.

- **A)** 2, 3, 4 e 1.
- **B)** 3, 2, 1 e 4.
- **C)** 1, 4, 3 e 2. ✅
- **D)** 4, 1, 2 e 3.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> A Classificação (1) atribui dados a classes predefinidas; a Regressão Linear (4) ajusta uma linha para relacionar
> variáveis; o Gradient Boosting (3) combina modelos fracos (ensembling); e o Clustering (2) separa em grupos por
> similaridade.
> Gabarito: Letra C

### Q19 · #4001789070 · FGV Professor de Ensino Fundamental e Ensino Médio - Tecnologia da Informação (SEDUC SP) 2024 · sem resposta

*Secretaria de Estado de Educação de São Paulo* · p. 188

O Aprendizado de Máquina ou Machine Learning (ML) é uma área da ciência da computação diretamente relacionada à
Ciência de Dados (Data Science). Como sua própria terminologia diz, o Aprendizado de Máquina se concentra no
desenvolvimento de algoritmos que podem aprender com dados. Seus três principais tipos de algoritmos são Aprendizado
Supervisionado, Aprendizado Não Supervisionado e Aprendizado por Reforço.

Com relação aos três tipos de algoritmos mencionados, avalie as afirmativas a seguir:

25. Conceitos e aplicações de aprendizado de máquina

I. No aprendizado supervisionado, os algoritmos são treinados com dados rotulados, ou seja, dados que contêm exemplos de
entrada e saída correspondentes, e, portanto, associam tais entradas às saídas correspondentes.

II. No aprendizado não supervisionado os algoritmos são treinados em conjuntos de dados que não contêm exemplos de
entrada e saída correspondentes e, portanto, aprendem a identificar padrões nos dados sem saber o que os seus padrões
representam inicialmente.

III. O aprendizado por reforço envolve um agente (softbot) que aprende a tomar decisões em ambientes específicos,
interagindo com esses ambientes e recebendo recompensas ou punições por suas ações de exploração ou atuação.

A respeito das afirmações, assinale a alternativa correta.

- **A)** Apenas as afirmativas I e III estão corretas.
- **B)** As afirmativas I, II e III estão corretas. ✅
- **C)** Apenas a afirmativa III está correta.
- **D)** Apenas a afirmativa I está correta.
- **E)** Apenas a afirmativa II está correta.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (I) Correto. No aprendizado supervisionado, os dados de entrada são rotulados, ou seja, cada exemplo vem com uma
> saída esperada. O modelo aprende a mapear entradas para saídas com base nesses exemplos.
> (II) Correto. No aprendizado não supervisionado, os dados não têm rótulos. O objetivo é descobrir padrões,
> agrupamentos ou estruturas ocultas nos dados, como ocorre em algoritmos de clustering e redução de
> dimensionalidade.
> (III) Correta. No aprendizado por reforço, há um agente que interage com um ambiente e aprende com base em
> recompensas ou punições, ajustando suas ações para maximizar o retorno ao longo do tempo. É comum em jogos,
> robótica e navegação autônoma.
> Gabarito: Letra B

### Q20 · #4002154801 · FGV Analista da Defensoria Pública - Analista Programador - Classe B (DPE RO) 2025 · sem resposta

*Defensoria Pública do Estado de Rondônia* · p. 189

Em Inteligência Artificial existem diversos tipos de aprendizado sendo que cada um possui características e aplicações.
Com relação aos tipos de aprendizado, analise os itens a seguir.
I. No aprendizado não supervisionado, o agente aprende a partir de padrões na entrada, mesmo que nenhum feedback
explícito tenha sido fornecido anteriormente, sendo empregadas como as técnicas mais comuns a regressão e a classificação.
25. Conceitos e aplicações de aprendizado de máquina

II. No aprendizado acelerado, o agente usa grandes modelos de linguagens pré-existentes e aprende a partir de série de
contribuições de uma rede semântica composta por conceitos, recompensas ou punições. Por exemplo, a falta de gorjeta no
final da viagem dá ao agente uma indicação de que fez algo errado, cabe ao agente decidir quais das ações anteriores a
contribuição foram mais responsáveis por ele.
III. No aprendizado supervisionado, o agente observa e analisa alguns pares de dados rotulados de entrada-saída como
exemplo e aprende uma função que faz o mapeamento da entrada para a saída.
Está correto, o que se afirma em

- **A)** I, apenas.
- **B)** II, apenas.
- **C)** III, apenas. ✅
- **D)** I e II, apenas.
- **E)** II e III, apenas.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (I) Errado. No não supervisionado não há rótulos/saídas esperadas; busca-se descobrir estrutura nos dados (Ex:
> agrupamento e redução de dimensionalidade), e não regressão/classificação como técnicas “mais comuns” nesse
> contexto.
> (II) Errado. A descrição mistura conceitos (modelos de linguagem, rede semântica, e recompensas e punições) e não
> caracteriza adequadamente um tipo clássico de aprendizado; o exemplo de gorjeta remete a reforço, não a “acelerado”.
> (III) Correto. No supervisionado, aprende-se a partir de pares entrada–saída rotulados, ajustando uma função que
> mapeia entradas para as saídas.
> Gabarito: Letra C

### Q21 · #4001995541 · FGV 25. Conceitos e aplicações de aprendizado de máquina 2025 · sem resposta

*Tribunal de Contas do Estado de Roraima* · p. 190

Auditor de Controle Externo - Tecnologia com Especialidade em Análise de Dados (TCE RR)
Algoritmos de Aprendizado de Máquina (Machine Learning) podem ser classificados quanto ao tipo de aprendizado.
Em relação ao tema, avalie as afirmações a seguir e assinale (V) para a verdadeira e (F) para a falsa.
( ) Tarefas de classificação e regressão são exemplos típicos de aprendizado supervisionado.
( ) No aprendizado não supervisionado, os dados de treinamento não estão rotulados.
( ) SVM, árvores de decisão e regressão logística são exemplos de algoritmos de aprendizado supervisionado.
As afirmativas são, respectivamente,

- **A)** V – V – V. ✅
- **B)** F – V – F.
- **C)** F – F – V.
- **D)** V – F – V.
- **E)** F – V – V.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (V) Classificação e regressão usam dados rotulados (entrada + saída esperada), característica central do aprendizado
> supervisionado.
> (V) No não supervisionado, não há rótulos/variável-alvo; o algoritmo busca padrões, grupos ou estruturas nos próprios
> dados.
> (V) SVM, árvores de decisão e regressão logística aprendem a partir de exemplos rotulados para prever classes ou
> valores, sendo supervisionados.
> 25. Conceitos e aplicações de aprendizado de máquina
>
> Gabarito: Letra A

### Q23 · #4001853368 · FGV Analista de Tecnologia da Informação - Inteligência da Informação (DATAPREV) 2024 · sem resposta

*Empresa de Tecnologia e Informações da Previdência Social* · p. 193

Considere o seguinte cenário: Uma empresa de telecomunicações está analisando os dados de uso de seus clientes, como
frequência de chamadas, uso de dados móveis e envio de mensagens. Ela quer identificar grupos de clientes com
comportamentos semelhantes para oferecer promoções personalizadas.

Em uma escolha por uma solução de aprendizado de máquina, o cientista de dados deve observar que, se o aprendizado for

- **A)** híbrido, congregará as características dos modelos supervisionado e não supervisionado, em um modelo ensemble.
- **B)** não supervisionado oferecerá opções como os algoritmos back propagation, K-means e C4.5.
- **C)** não supervisionado demandará uma fase de pós-processamento que envolve visualização e análise do modelo.
- **D)** supervisionado considerará a abstração de um modelo de conhecimento da forma (entrada, saída desejada). ✅
- **E)** supervisionado, os algoritmos partirão dos dados, buscando relacionamento entre eles.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. “Híbrido” combina abordagens supervisionadas e não supervisionadas, mas isso não implica,
> necessariamente, um modelo ensemble (comitê de modelos).
> (b) Errado. Backpropagation é técnica de treino supervisionado; C4.5 é árvore de decisão supervisionada; K-means é
> não supervisionado, logo a lista mistura categorias.
> (c) Errado. No não supervisionado pode haver interpretação/visualização, mas não é uma exigência definidora
> (“demandará”) do tipo de aprendizado.
> (d) Correto. No supervisionado, aprende-se uma função a partir de pares (entrada, saída desejada/rotulada), abstraindo
> um modelo que mapeia entradas para saídas.
> (e) Errado. Buscar relacionamentos/padrões diretamente nos dados, sem rótulos, caracteriza o aprendizado não
> supervisionado, não o supervisionado.
> 25. Conceitos e aplicações de aprendizado de máquina
>
> Gabarito: Letra D

### Q25 · #4001809952 · FGV Analista em Gestão Pública - Estatístico (Pref Vitória/ES) 2024 · sem resposta

*Prefeitura de Vitória (ES)* · p. 196

No aprendizado de máquina, técnicas de classificação e agrupamento têm objetivos distintos.

Assinale a opção que descreve corretamente uma diferença fundamental entre técnicas de agrupamento e técnicas
de classificação.

- **A)** Técnicas de agrupamento agrupam dados não rotulados, enquanto técnicas de classificação usam dados rotulados para prever classes. ✅
- **B)** Técnicas de agrupamento dividem dados em classes predefinidas, enquanto técnicas de classificação descobrem novas classes.
- **C)** Técnicas de agrupamento são supervisionadas, enquanto técnicas de classificação são não supervisionadas.
- **D)** Técnicas de agrupamento são usadas exclusivamente em análise de texto, enquanto técnicas de classificação são usadas em análise de imagem.
- **E)** Técnicas de agrupamento utilizam modelos baseados em árvores de decisão, enquanto técnicas de classificação utilizam métodos de k-médias.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (a) Correto. Agrupamento (clustering) trabalha com dados não rotulados, buscando formar grupos por similaridade;
> classificação é supervisionada, usa dados rotulados no treino para prever a classe de novos exemplos.
> 25. Conceitos e aplicações de aprendizado de máquina
>
> (b) Errado. Aqui os papéis foram invertidos: classes predefinidas e rótulos são típicos de classificação, enquanto
> agrupamento não parte de classes previamente definidas.
> (c) Errado. Também inverte os conceitos: agrupamento é técnica não supervisionada; classificação é supervisionada,
> pois depende de rótulos para aprender.
> (d) Errado. Não há exclusividade por domínio: tanto agrupamento quanto classificação podem ser aplicados a texto,
> imagem, áudio e outros tipos de dados.
> (e) Errado. k-médias é método clássico de agrupamento; árvores de decisão são modelos comuns em classificação (e
> também podem aparecer em outros contextos), logo a associação proposta está trocada.
> Gabarito: Letra A

### Q26 · #4001892990 · FGV Auditor Fiscal Tributário da Receita Municipal - Tecnologia da Informação (SMF Cuiabá/MT) 2024 · sem resposta

*Secretaria Municipal de Fazenda de Cuiabá (MT)* · p. 197

A aprendizagem é o processo pelo qual os parâmetros livres de entrada de uma rede neural são ajustados a partir do processo
de estimulação pelo ambiente na qual a rede está inserida. O tipo de aprendizagem é determinado pela maneira pela qual
a modificação dos parâmetros ocorre. A aprendizagem que consiste na minimização da função custo, que é a diferença entre
o valor desejado e o valor da saída da rede neural, é conhecida por

- **A)** aprendizagem por correção de erro. ✅
- **B)** aprendizagem baseada em memória.
- **C)** aprendizagem hebbiana.
- **D)** aprendizagem competitiva.
- **E)** aprendizagem de Boltzmann.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (a) Correto. A aprendizagem por correção de erro ajusta os pesos para minimizar a função custo, baseada na diferença
> (erro) entre a saída desejada e a saída produzida pela rede.
> (b) Errado. Aprendizagem baseada em memória foca em armazenar e recuperar padrões/experiências, não em
> minimizar diretamente uma função custo por erro desejado vs. obtido.
> (c) Errado. A aprendizagem hebbiana reforça conexões pela coativação de neurônios (“disparam juntos, conectam-se”),
> sem depender de um sinal explícito de erro/custo.
> (d) Errado. A aprendizagem competitiva ajusta pesos por competição entre neurônios (vencedor-leva-tudo), típica de
> agrupamento, não por minimização do erro entre saída desejada e saída da rede.
> 25. Conceitos e aplicações de aprendizado de máquina
>
> (e) Errado. A aprendizagem de Boltzmann está associada a redes estocásticas e otimização probabilística/energia, não é
> a formulação direta de “diferença entre desejado e obtido” como função custo.
> Gabarito: Letra A

### Q40 · #4002559879 · FGV Analista Judiciário - Analista de Sistemas - Analista de Tecnologia da Informação - Desenvolvimento de 2021 · sem resposta

*Tribunal de Justiça do Estado de Rondônia* · p. 215

Texto de apoio 
A Inteligência Artificial (IA) apoia o desenvolvimento de soluções tecnológicas capazes de realizar atividades similares às
capacidades cognitivas humanas. Como exemplo, a plataforma Sinapses, desenvolvida pelo Tribunal de Justiça do Estado de
Rondônia (TJRO) e adaptada para uso nacional, gerencia o treinamento supervisionado de modelos de IA.
Enunciado
Em soluções de IA, a tecnologia que possui a capacidade de melhorar o desempenho na realização de alguma tarefa por meio
da experiência usando dados de treinamento, podendo ser supervisionado ou não, é o(a):

- **A)** Motor de Inferência (Inference Engine) de Sistemas Especialistas (Expert Systems);
- **B)** Raciocínio Automatizado (Automated Reasoning);
- **C)** Compreensão de Linguagem Natural (Natural-Language Understanding);
- **D)** Representação do Conhecimento (Knowledge Representation) usando Lógica de Primeira Ordem (First Logic Order);
- **E)** Aprendizado de Máquina (Machine Learning). ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> Vamos ás Soluções das Alternativas
> A letra A está incorreta.
> Errado. Motor de inferência aplica regras/base de conhecimento para deduzir conclusões; não “aprende” com dados
> de treinamento nem melhora por experiência.
> A letra B está incorreta.
> Errado. Raciocínio automatizado foca em provar/derivar conclusões logicamente; não é a tecnologia típica de
> treinamento com dados supervisionado/não supervisionado.
> A letra C está incorreta.
> Errado. Compreensão de linguagem natural é uma área/aplicação (entender texto/fala); pode usar modelos treinados,
> mas não define a tecnologia de aprender com dados.
> A letra D está incorreta.
> Errado. Representação do conhecimento em lógica de 1ª ordem descreve fatos/relações e permite inferência; não
> envolve treinamento para melhorar desempenho por experiência.
> A letra E está correta.
> Correto. Aprendizado de Máquina melhora o desempenho em tarefas a partir de dados de treinamento, podendo ser
> supervisionado ou não, como no treinamento gerenciado pela plataforma Sinapses.

### Q41 · #4001161430 · FGV Técnico da Fazenda Estadual (SEFAZ AM) 2022 · sem resposta

*Secretaria de Estado da Fazenda do Amazonas* · p. 216

O tipo de aprendizado máquina, que consiste em treinar um sistema a partir de dados que não estão rotulados e/ou
classificados e utilizar algoritmos que buscam descobrir padrões ocultos que agrupam as informações de acordo com
semelhanças ou diferenças, é denominado

- **A)** dinâmico.
- **B)** sistêmico.
- **C)** por reforço.
- **D)** supervisionado.
- **E)** não supervisionado. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. “Dinâmico” não é uma categoria clássica de aprendizado de máquina; não descreve treino com dados sem
> rótulos e descoberta de padrões.
> (b) Errado. “Sistêmico” também não é tipificação padrão de ML para indicar uso de dados não rotulados e
> agrupamento por similaridade.
> (c) Errado. Aprendizado por reforço aprende por recompensas/punições em interações com o ambiente, não por
> identificar clusters em dados sem rótulos.
> (d) Errado. No supervisionado, os dados são rotulados (há variável-alvo), e o modelo aprende a prever essas
> classes/valores.
> (e) Correto. No não supervisionado, os dados não têm rótulos e os algoritmos buscam padrões ocultos, como
> agrupamentos por semelhança/diferença (clustering).
> Gabarito: Letra E

## Avaliação de modelos: holdout, K-Fold, acurácia, matriz de confusão e MSE (2)

### Q16 · #4001677860 · FGV Analista - Tecnologia da Informação - Ciências de Dados - Perfil 7 (CVM) 2024 · sem resposta

*Comissão de Valores Mobiliários* · p. 185

Visando a maximizar a eficiência de uma equipe de auditores fiscais, um sistema de classificação de documentação foi
encomendado à equipe de ciência de dados, com o objetivo de decidir, com base nos documentos obtidos durante uma
fiscalização, se um exame detalhado de documentação é ou não necessário.

Idealmente, o sistema permitiria aos auditores direcionar mais tempo às auditorias complexas e agilizar a análise dos casos
mais simples, otimizando o custo de pessoal e equipamento especializado. Contudo, não examinar detalhadamente um caso
25. Conceitos e aplicações de aprendizado de máquina

complexo pode custar muito caro ao governo, a ponto de anular quaisquer ganhos obtidos usando o sistema com um
pequeno número de erros.

Considerando esse cenário, e o fato de o sistema de classificação responder apenas “sim” ou “não” quanto à necessidade de
exame detalhado, a métrica de classificação a ser maximizada pela equipe que irá implementar o sistema é:

- **A)** acurácia;
- **B)** revocação; ✅
- **C)** F1-score;
- **D)** precisão;
- **E)** AUC.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Acurácia pode mascarar o risco quando há desbalanceamento: poucos “casos complexos” perdidos (falsos
> negativos) podem ter alto custo, mesmo com alta taxa de acerto geral.
> (b) Correto. Revocação (sensibilidade) maximiza a detecção dos casos que realmente exigem exame detalhado,
> reduzindo falsos negativos — o erro mais caro no cenário descrito.
> (c) Errado. F1-score equilibra precisão e revocação; aqui, o foco é priorizar não deixar passar casos complexos, mesmo
> que aumentem falsos positivos.
> (d) Errado. Precisão foca em evitar falsos positivos (mandar casos simples para exame), mas o maior prejuízo é o falso
> negativo (não examinar um caso complexo).
> (e) Errado. AUC avalia desempenho global por limiares; o problema pede uma métrica diretamente alinhada ao custo
> de perder positivos (casos complexos), o que é capturado pela revocação.
> Gabarito: Letra B

### Q39 · #4001362014 · FGV Fiscal de Tributos Estaduais (SEFAZ MT) 2023 · sem resposta

*Secretaria de Estado da Fazenda de Mato Grosso* · p. 214

Maria treinou um classificador que distingue fotos de maçãs e laranjas. Após testar o classificador com uma amostra de 160
fotos, obteve a matriz de confusão a seguir.
Com base neste resultado, é correto afirmar que a acurácia deste classificador é

- **A)** 0,075.
- **B)** 0,325.
- **C)** 0,675.
- **D)** 0,925. ✅
- **E)** 0,982.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> - Fotos de maçã previstas corretamente como maçã: 50
> - Fotos de laranja previstas corretamente como laranja: 98
> Logo, o total de acertos = 50 + 98 = 148. Sabemos que foram usadas 160 fotos. Dessa forma, podemos calcular a
> acurácia:
> Gabarito: Letra D

## IA responsável e explicável (1)

### Q36 · #4001694393 · FGV Tecnologista Pleno I - Desenvolvimento ou Aprimoramento de Sistema de Assimilação de Dados nas 2024 · sem resposta

*Instituto Nacional de Pesquisas Espaciais* · p. 211

Componentes do Sistema Terrestre (INPE)
Recentemente, tem-se observado o aumento dos usos de algoritmos de Inteligência Artificial (IA) aplicados à assimilação de
dados. Muitos algoritmos de IA em assimilação são baseados em redes neurais e redes neurais profundas, que necessitam de
uma etapa de treinamento.

Essas etapas de treinamento nem sempre são de fácil execução. Por exemplo, há um fenômeno que ocorre quando um
algoritmo é treinado e apresenta bom desempenho para um conjunto particular de dados usado para treinamento, mas falha
ao prever respostas para dados de entrada não incluídos naquele conjunto.

A esse fenômeno dá-se o nome, em inglês, de

- **A)** Supertraining.
- **B)** Underfitting.
- **C)** Overfitting. ✅
- **D)** Reinforcement Learning.
- **E)** Kerneling.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. “Supertraining” não é o termo consagrado para o problema de generalização após o treino.
> (b) Errado. Underfitting é quando o modelo é simples demais e vai mal até nos dados de treinamento.
> (c) Correto. Overfitting ocorre quando o modelo “decora” o conjunto de treino, tem bom desempenho nele, mas falha
> em dados novos.
> (d) Errado. Reinforcement Learning é um paradigma de aprendizado por recompensa, não um fenômeno de erro de
> generalização.
> (e) Errado. “Kerneling” remete a métodos com kernels (Ex: SVM), não ao fenômeno descrito.
> 25. Conceitos e aplicações de aprendizado de máquina
>
> Gabarito: Letra C

## Mapa de headings

Lido pelo simulado-banco, banco-questoes e bloco-banco (coluna Ref. TEC = #id da questão).

| # | Heading | Ref. TEC | Como |
| --- | --- | --- | --- |
| 1 | [[P2 - Fluência de Dados CD#Redes neurais e deep learning]] | #4001165871 | página |
| 2 | [[P2 - Fluência de Dados CD#Redes neurais e deep learning]] | #4001888164 | página |
| 3 | [[P2 - Fluência de Dados CD#Overfitting e underfitting]] | #4001853370 | página |
| 4 | [[P2 - Fluência de Dados CD#Redes neurais e deep learning]] | #4002130229 | página |
| 6 | [[P2 - Fluência de Dados CD#Redes neurais e deep learning]] | #4002270987 | página |
| 7 | [[P2 - Fluência de Dados CD#Redes neurais e deep learning]] | #4002272358 | página |
| 8 | [[P2 - Fluência de Dados CD#Detecção de Anomalias: tipos e classificação]] | #4002300492 | página |
| 10 | [[P2 - Fluência de Dados CD#Aprendizado de máquina: tipos de aprendizado e tipos de problema]] | #4002270986 | página |
| 11 | [[P2 - Fluência de Dados CD#Aprendizado de máquina: tipos de aprendizado e tipos de problema]] | #4001516230 | página |
| 12 | [[P2 - Fluência de Dados CD#Overfitting e underfitting]] | #4001545894 | página |
| 13 | [[P2 - Fluência de Dados CD#Overfitting e underfitting]] | #4001545895 | página |
| 14 | [[P2 - Fluência de Dados CD#Aprendizado de máquina: tipos de aprendizado e tipos de problema]] | #4001662295 | página |
| 15 | [[P2 - Fluência de Dados CD#Aprendizado de máquina: tipos de aprendizado e tipos de problema]] | #4001628789 | página |
| 16 | [[P2 - Fluência de Dados CD#Avaliação de modelos: holdout, K-Fold, acurácia, matriz de confusão e MSE]] | #4001677860 | página |
| 18 | [[P2 - Fluência de Dados CD#Overfitting e underfitting]] | #4001753772 | página |
| 19 | [[P2 - Fluência de Dados CD#Aprendizado de máquina: tipos de aprendizado e tipos de problema]] | #4001789070 | página |
| 20 | [[P2 - Fluência de Dados CD#Aprendizado de máquina: tipos de aprendizado e tipos de problema]] | #4002154801 | página |
| 21 | [[P2 - Fluência de Dados CD#Aprendizado de máquina: tipos de aprendizado e tipos de problema]] | #4001995541 | página |
| 22 | [[P2 - Fluência de Dados CD#Overfitting e underfitting]] | #4001926758 | página |
| 23 | [[P2 - Fluência de Dados CD#Aprendizado de máquina: tipos de aprendizado e tipos de problema]] | #4001853368 | página |
| 24 | [[P2 - Fluência de Dados CD#Redes neurais e deep learning]] | #4001876702 | página |
| 25 | [[P2 - Fluência de Dados CD#Aprendizado de máquina: tipos de aprendizado e tipos de problema]] | #4001809952 | página |
| 26 | [[P2 - Fluência de Dados CD#Aprendizado de máquina: tipos de aprendizado e tipos de problema]] | #4001892990 | página |
| 27 | [[P2 - Fluência de Dados CD#Overfitting e underfitting]] | #4001892018 | página |
| 28 | [[P2 - Fluência de Dados CD#Overfitting e underfitting]] | #4001677843 | página |
| 29 | [[P2 - Fluência de Dados CD#Redes neurais e deep learning]] | #4001730518 | página |
| 30 | [[P2 - Fluência de Dados CD#Redes neurais e deep learning]] | #4001694396 | página |
| 32 | [[P2 - Fluência de Dados CD#Redes neurais e deep learning]] | #4001849503 | página |
| 33 | [[P2 - Fluência de Dados CD#Redes neurais e deep learning]] | #4001892988 | página |
| 34 | [[P2 - Fluência de Dados CD#Redes neurais e deep learning]] | #4001893002 | página |
| 35 | [[P2 - Fluência de Dados CD#Redes neurais e deep learning]] | #4001816570 | página |
| 36 | [[P2 - Fluência de Dados CD#IA responsável e explicável]] | #4001694393 | página |
| 37 | [[P2 - Fluência de Dados CD#Overfitting e underfitting]] | #4001748956 | página |
| 38 | [[P2 - Fluência de Dados CD#Overfitting e underfitting]] | #4001888161 | página |
| 39 | [[P2 - Fluência de Dados CD#Avaliação de modelos: holdout, K-Fold, acurácia, matriz de confusão e MSE]] | #4001362014 | página |
| 40 | [[P2 - Fluência de Dados CD#Aprendizado de máquina: tipos de aprendizado e tipos de problema]] | #4002559879 | página |
| 41 | [[P2 - Fluência de Dados CD#Aprendizado de máquina: tipos de aprendizado e tipos de problema]] | #4001161430 | página |
| 42 | [[P2 - Fluência de Dados CD#Overfitting e underfitting]] | #4000998763 | página |
