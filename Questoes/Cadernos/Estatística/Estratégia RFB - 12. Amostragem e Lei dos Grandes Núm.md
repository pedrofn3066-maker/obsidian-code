---
tipo: caderno-estrategia
data: 2026-12-13
idCaderno: 963656051
caderno: "Estratégia RFB · 12. Amostragem e Lei dos Grandes Núm"
materia: Estatística
questoes: 29
banca: "FGV"
bancas: {"FGV": 29}
ano_min: 2014
ano_max: 2025
fiscal_pct: 3
fonte: "inbox/RFB/Estatistica/md/12. Amostragem e Lei dos Grandes Núm.md"
pontos: "[[Questoes/Cadernos/Estatística/Estratégia RFB - 12. Amostragem e Lei dos Grandes Núm]]"
---
# Caderno — Estratégia RFB · 12. Amostragem e Lei dos Grandes Núm

Questões FGV do PDF do curso (`inbox/RFB/Estatistica/md/12. Amostragem e Lei dos Grandes Núm.md`), gravadas por `PY/estrategia-caderno.py`. Não edite à mão: regerar sobrescreve. Gabarito do próprio PDF. O heading de cada questão está na tabela do fim (o /simulado e o /caderno só sorteiam as que estão nela; ⚠️ = depende de figura ou tem fórmula quebrada na extração, fora da tabela).

Questões: 29. No mapa de headings: 25.

## (sem heading) (4)

### Q1 · #4001067314 · FGV Analista Judiciário - Área Apoio Especializado - Estatística (TJDFT) 2022 · sem resposta ⚠️ fórmula/texto misturado

*Tribunal de Justiça do Distrito Federal e dos Territórios* · p. 27

Tabelas para consulta
Tabela da distribuição t-student
​
(FUNDATEC/Pref Porto Alegre/2020) Assinale a alternativa que indica uma
desvantagem da técnica de amostragem sistemática.
a) Não ser probabilística.
b) Exigir grandes tamanhos de amostragem.
c) Podem ocorrer problemas se existir algum tipo de periodicidade oculta.
d) Alta complexidade.
e) Erro elevado
Comentários:
A amostragem sistemática é probabilística (logo, a alternativa A está errada) e pode
ser aplicada para qualquer tamanho de amostra (logo, a alternativa B está errada).
Ela também não é complexa e não apresenta erro elevado (alternativas D e E erradas).
Porém, se houver alguma periodicidade nos dados, a amostra selecionada pode não
representar bem a população.
Gabarito: Letra C.
​
12. Amostragem e Lei dos Grandes Números

Tabela da distribuição Qui-quadrado
Tabela da distribuição Normal padrão
12. Amostragem e Lei dos Grandes Números

Um Tribunal de Justiça deseja obter uma amostra de tamanho 3.000 de uma população de 60.000 ações. Esse Tribunal
possui um cadastro em que cada ação está associada, sequencialmente, a um número (começando com o número 1 e
terminando com o número 60.000).
De posse do referido cadastro e considerando o tamanho da amostra solicitada, o pesquisador utilizou o seguinte
procedimento para a seleção da amostra:
1. Determinou o intervalo de seleção da amostra dividindo o total da população pelo tamanho da amostra: 60.000/3.000=20;
2. Elegeu aleatoriamente um número inteiro, entre [1, 20]. Essa foi a primeira ação selecionada;
3. A próxima ação selecionada foi definida pela soma do intervalo de seleção ao número selecionado na etapa 2.
E, assim, sucessivamente, foram determinados os próximos elementos, acrescentando-se ao selecionado anteriormente o
intervalo de seleção da amostra.
O número escolhido na etapa de número 2 foi 17; logo, a primeira ação selecionada foi a de número 17; a seguinte, a de
número 37, seguida da de número 57, e assim sucessivamente.
O milésimo elemento selecionado nessa amostra foi a ação de número:

- **A)** 19.937;
- **B)** 19.957;
- **C)** 19.977;
- **D)** 19.997; ✅
- **E)** 20.017.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> 12. Amostragem e Lei dos Grandes Números
>
> O enunciado descreve a amostragem sistemática, em que primeiro calculamos a razão R entre o número de elementos
> da população e o número de elementos da amostra (aqui, temos R = 20); e, em seguida, selecionamos aleatoriamente
> a posição do primeiro elemento (aqui, temos A = 17).
> A posição do n-ésimo elemento pode ser calculada, utilizando-se a fórmula da Progressão Aritmética:
> Para
>  e
> , temos:
> Amostragem por Estratificação
> A amostragem por estratificação (ou estratificada) é aplicável para populações heterogêneas,
> isto é, que apresentam perfis distintos em relação ao objeto do levantamento.
> Para aplicar a amostragem estratificada, a população deve ser segmentada em grupos,
> denominados estratos (ou subpopulações), de modo que os elementos de um mesmo estrato
> sejam homogêneos (similares entre si, com baixa variabilidade) e que os diferentes estratos
> sejam heterogêneos (diferentes, com alta variabilidade).
> A amostragem estratificada consiste em extrair uma amostra, utilizando uma técnica de
> probabilística, como a amostragem simples, de cada estrato.
> O objetivo desse procedimento é obter estimativas mais precisas para populações com as
> citadas características. Quanto mais homogêneo forem os elementos dentro de cada estrato e
> mais heterogêneos forem os diferentes estratos, mais eficiente será o plano amostral, ou seja,
> o erro amostral será menor.
> Por exemplo, para uma população de N = 20 pessoas, sendo 10 homens e 10 mulheres, temos
> um estrato para os 10 homens e outro para as 10 mulheres. Em seguida, sorteamos 2
> elementos, por exemplo, do estrato dos homens e 2 elementos do estrato das mulheres, como
> ilustrado abaixo:
> Na figura, podemos observar que os elementos de um mesmo grupo são similares e que os
> grupos são diferentes entre si. Além disso, observamos que selecionamos apenas alguns
> elementos (no caso, 2) de cada estrato.
> Mas os tamanhos dos estratos (também chamados de área) não precisam ser iguais, como no
> exemplo acima. Vamos supor agora uma população de N = 100 pessoas, das quais N
>  = 10
> possuem alta renda, N
>  = 50 possuem baixa renda e N
>  = 40 são de classe média.
> E como definimos o tamanho da amostra de cada estrato?
> A amostra pode ser de mesmo tamanho para todos os estratos, o que chamamos de
> amostragem uniforme.
> ​1
> A
> ​ =
> n
> A
> ​ +
> 1
> (n −1) × R
> A
> ​ =
> 1
> 17,  n = 1000
> R = 20
> A
> ​ =
> 1000
> 17 + 999 × 20 = 17 + 19980 = 19997
> ​
> T
> ​
> T
> ​
> Alta
> ​
> Baixa
> ​
> M dia
> eˊ
> 12. Amostragem e Lei dos Grandes Números
>
> […]

### Q18 · #59345593 · FGV Analista Judiciário - Área Apoio Especializado - Área Estatística (TJ AL) 2017 · sem resposta ⚠️ fórmula

*Tribunal de Justiça do Estado de Alagoas* · p. 58

Para o planejamento de uma pesquisa de campo, do ponto de vista estatístico, existem três aspectos fundamentais a definir,
quais sejam: a população alvo, o modo de seleção e o tamanho da amostra.
Esses aspectos estão logicamente interligados e sobre eles é correto afirmar que:

- **A)** a pesquisa por conglomerados tende a ampliar o tamanho de amostra necessário;
- **B)** os indivíduos que serão alvo da pesquisa não precisam de uma característica em comum para delimitar população;
- **C)** em comum, os modos de seleção demandam a existência de um cadastro exaustivo;
- **D)** o cálculo do tamanho da amostra depende do conhecimento a respeito do tamanho da população;
- **E)** mesmo quando a população é finita, é possível sortear uma amostra grande, com probabilidades de ocorrência iguais. Ordem da amostra Ordem da população Idade do indivíduo 1 4 64 2 4 + 3 = 7 41 3 7 + 3 = 10 14 4 10 + 3 = 13 22 5 13 + 3 = 16 28 6 16 + 3 = 19 71 ​ = X ​ = n ​X ∑ ​ = 6 64 + 41 + 14 + 22 + 28 + 71 ​ = 6 240 40 12. Amostragem e Lei dos Grandes Números ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Essa questão trabalha com conceitos e técnicas da Teoria da Amostragem.
> Em relação à alternativa A, a pesquisa por conglomerados é uma técnica indicada para populações que são divididas
> em subpopulações compostas de elementos distintos entre si.
> Por ser mais eficiente do que outras técnicas de amostragem nessa situação, o tamanho da amostra necessário tende a
> ser menor do que se fosse empregada outra técnica. Logo, a alternativa A está incorreta.
> Em relação à alternativa B, uma população no sentido estatístico é justamente um conjunto de elementos que
> apresenta uma característica (ou um conjunto de características) de interesse em comum. Assim, a alternativa B está
> incorreta.
> Em relação à alternativa C, nem todas as técnicas de amostragem demandam um cadastro exaustivo. A amostragem
> por conglomerados, por exemplo, não exige tal cadastro. Logo, a alternativa C está incorreta.
> Em relação à alternativa D, o cálculo do tamanho da amostra, via de regra, não depende do tamanho da população.
> Assim, a alternativa D está incorreta.
> Em relação à alternativa E, é possível sortear uma amostra em que todos os elementos apresentam a mesma
> probabilidade de serem selecionados, por meio da Amostragem Aleatória Simples, quando a população é infinita (ou
> muito grande em relação à amostra) ou, para uma população finita, quando a amostra é extraída com reposição.
> Logo, a alternativa E está correta.

### Q23 · #1604228581 · FGV Técnico Superior Especializado - Estatística (DPE RJ) 2014 · sem resposta ⚠️ figura

*Defensoria Pública do Estado do Rio de Janeiro* · p. 62

Em determinado dia um postos da Defensoria Pública atendeu um total de 120 cidadãos. Para avaliar a qualidade do
atendimento (QA) é realizada uma amostra aleatória sistemática, cujos primeiros passos da seleção podem ser visualizados na
tabela a seguir, que transcreve uma parte ordenada do cadastro e dos selecionados (fundo em destaque).
Então, pode-se afirmar que a amostra selecionada terá tamanho

- **A)** n = 12.
- **B)** n = 15. ✅
- **C)** n = 18.
- **D)** n = 9.
- **E)** n = 10.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> A questão trata da amostragem sistemática. Pela figura, podemos observar que foram selecionados o 4º e 12º
> elemento. Ou seja, o intervalo entre as extrações é de:
> 12 – 4 = 8
> Sabendo que há 120 elementos, no total, o número de elementos na amostra é de:

### Q26 · #4001752645 · FGV Analista de Pesquisa Energética - Recursos Energéticos (EPE) 2024 · sem resposta ⚠️ texto misturado

*Empresa de Pesquisa Energética* · p. 70

Um pesquisador deseja obter dados das concessionárias de transmissão de energia elétrica do Brasil, mas, sabendo que
existem muitas concessionárias, decidiu retirar uma amostra utilizando duas técnicas de amostragem.
Sabe-se que optou por uma técnica probabilística e outra não probabilística, respectivamente.
Assinale a opção que apresenta a escolha do pesquisador.

- **A)** Amostragem por conglomerado e amostragem aleatória simples
- **B)** Amostragem sistemática e amostragem por cota ✅
- **C)** Amostragem por julgamento e amostragem conglomerado Questões Comentadas – FGV Amostragem Não Probabilística 12. Amostragem e Lei dos Grandes Números
- **D)** Amostragem aleatória simples e amostragem sistemática
- **E)** Amostragem por cota e amostragem por julgamento

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Precisamos identificar a alternativa que relaciona um tipo probabilístico de amostragem e um tipo não probabilístico,
> nessa ordem. Em relação à alternativa A, tanto a amostragem por conglomerado quanto a amostragem aleatória
> simples são tipos probabilísticos.
> Em relação à alternativa B, a amostragem sistemática é um tipo probabilístico e a amostragem por cota é um tipo não
> probabilístico. Assim, essa alternativa apresenta uma técnica de cada tipo e na ordem certa.
> Em relação à alternativa C, a amostragem por julgamento é não probabilística e a amostragem conglomerado é
> probabilística. Assim, essa alternativa apresenta uma técnica de cada tipo, mas na ordem errada.
> Em relação à alternativa D, tanto a amostragem aleatória simples quanto a amostragem sistemática são tipos
> probabilísticos.
> Em relação à alternativa D, tanto a amostragem por cota quanto a amostragem por julgamento são tipos não
> probabilísticos.

## Amostragem Não Probabilística (escolha sem probabilidade conhecida de seleção) (25)

### Q2 · #4001112554 · FGV Analista Censitário - Métodos Quantitativos (IBGE) 2017 · sem resposta

*Instituto Brasileiro de Geografia e Estatística* · p. 43

Dentre os métodos de amostragem probabilística, podem ser destacados os de amostras aleatórias simples, sistemáticas,
por estratos, por cluster e múltipla.
Sobre cada um desses métodos, e nessa mesma ordem, poderiam ser associadas, relativamente, as seguintes palavras-chave
ou expressões:

- **A)** equiprováveis, periodicidade, grupos homogêneos, grupos heterogêneos e sequencial; ✅
- **B)** uniforme, sem cadastro, maior variância por grupo, menor variância por grupo e parada endógena;
- **C)** uniforme, periodicidade, menor custo, maior custo e geométrica;
- **D)** hipergeométrica, cadastral, grupos homogêneos, grupos heterogêneos e geométrica;
- **E)** equiprováveis, periodicidade, grupos heterogêneos, grupos homogêneos e “por etapas”.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Na amostragem aleatória simples (AAS), a probabilidade de seleção de um elemento é a mesma para todos os
> elementos, ou seja, os elementos são equiprováveis.
> Na amostragem sistemática, os elementos são selecionados em períodos iguais, ou seja, a seleção é periódica
> (periodicidade).
> Na amostragem por estratos, os grupos são compostos de elementos homogêneos; e na amostragem por
> conglomerados ou cluster, os grupos são compostos de elementos heterogêneos.
> Na amostragem múltipla, as amostras são extraídas em etapas sequenciais.
> 12. Amostragem e Lei dos Grandes Números
>
> 12.3.1 Questões Comentadas - FGV

### Q3 · #4001947608 · FGV Auditor Substituto de Conselheiro (TCE RR) 2025 · sem resposta

*Tribunal de Contas do Estado de Roraima* · p. 44

Relacione os métodos de amostragem a seguir às respectivas descrições.
1. Amostragem Aleatória Simples
2. Amostragem Estratificada
3. Amostragem Sistemática
4. Amostragem por Conglomerados
( ) Numeração de todos os indivíduos da população e seleção aleatória direta.
( ) Divisão da população em subgrupos homogêneos e realização de amostragem proporcional em cada grupo.
( ) Seleção de um ponto de partida aleatório e escolha de elementos em intervalos regulares na lista da população.
( ) Divisão da população em grupos, com seleção aleatória de alguns grupos inteiros para análise.
Assinale a opção que indica a relação correta, na ordem apresentada.

- **A)** 1 – 2 – 3 – 4. ✅
- **B)** 1 – 3 – 2 – 4.
- **C)** 1 – 4 – 3 – 2.
- **D)** 2 – 1 – 4 – 3.
- **E)** 3 – 4 – 2 – 1.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Precisamos relacionar os tipos de amostragem com as descrições correspondentes.
> Em relação à primeira descrição, a seleção aleatória de alguns indivíduos, dentre todos os da população corresponde à
> amostragem aleatória simples (1).
> Em relação à segunda descrição, quando dividimos a população em grupos homogêneos, ou seja, cujos elementos são
> similares entre si, e selecionamos alguns elementos de cada grupo, temos uma amostragem estratificada (2).
> Em relação à terceira descrição, a seleção de elementos em intervalos regulares, partindo de um ponto definido
> aleatoriamente, corresponde à amostragem sistemática (3).
> Em relação à quarta descrição, quando dividimos a população em grupos e selecionamos alguns grupos para a
> amostra, dos quais todos os elementos são analisados, temos uma amostragem por conglomerados (4).

### Q4 · #4001582595 · FGV Analista Judiciário - Área Apoio Especializado - Especialidade Estatístico (TJ AP) 2024 · sem resposta

*Tribunal de Justiça do Estado do Amapá* · p. 45

Para pesquisas eleitorais, as populações geralmente têm subgrupos distintos que precisam ser representados na amostra,
como diferentes faixas etárias, regiões geográficas, níveis de renda ou afiliações políticas. Ao segmentar a população com
base nesses fatores, os pesquisadores pretendem garantir que todos os grupos relevantes sejam incluídos na amostra, o que
ajuda a garantir uma representação mais precisa e equitativa das opiniões e tendências dentro da população em estudo.
O conceito se refere à técnica de amostragem do tipo:

- **A)** sistemática;
- **B)** estratificada; ✅
- **C)** por julgamento;
- **D)** aleatória simples;
- **E)** por conglomerados.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> O enunciado informa que a população é dividida em grupos e que a amostra irá incluir todos esses grupos, o que
> corresponde a uma amostragem estratificada (alternativa B).
> Na amostragem sistemática (alternativa A) e na amostragem aleatória simples (alternativa D), a população não é
> dividida em grupos, sendo selecionados alguns elementos dentre todos os elementos da população.
> A amostragem por julgamento (alternativa C) é um tipo não probabilístico de amostragem, em que a amostra é
> extraída de acordo com os critérios do pesquisador.
> 12. Amostragem e Lei dos Grandes Números
>
> Na amostragem por conglomerados (alternativa E), a população é dividida em grupos, mas são selecionados alguns
> grupos, dos quais todos os elementos são analisados, e não uma amostra de cada grupo, como descrito no enunciado.

### Q5 · #4001753779 · FGV Analista de Pesquisa Energética - Meio Ambiente/Geoprocessamento/Meio Físico (EPE) 2024 · sem resposta

*Empresa de Pesquisa Energética* · p. 46

Relacione os tipos de amostragem às respectivas descrições.
1. Amostragem sistemática
2. Amostragem por meio de conglomerados
3. Amostragem estratificada
4. Amostragem múltipla
(  ) Amostra onde os elementos são escolhidos periodicamente a partir de uma população ordenada.
(  ) Amostra onde pequenos grupos subdivididos são sorteados para constituir a amostra.
(  ) Amostra onde a população é dividida em subpopulações e a amostra é sorteada de cada subpopulação.
(  ) Amostra retirada em diversas etapas sucessivas, podendo dispensar etapas suplementares dependendo dos resultados
observados.
Assinale a opção que indica a relação correta, na ordem apresentada.

- **A)** 1 – 2 – 3 – 4. ✅
- **B)** 2 – 3 – 4 – 1.
- **C)** 3 – 4 – 1 – 2.
- **D)** 4 – 1 – 2 – 3.
- **E)** 1 – 3 – 4 – 2.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Precisamos relacionar os tipos de amostragem com as descrições correspondentes.
> Em relação à primeira descrição, a seleção de elementos de forma periódica, a partir de uma população ordenada,
> corresponde à amostragem sistemática (1) em que os elementos são selecionados de acordo com intervalos fixos.
> Em relação à segunda descrição, quando dividimos a população em grupos e selecionamos grupos inteiros para a
> amostra, temos uma amostragem por conglomerados (2). Nesse tipo de amostragem, os grupos (chamados
> conglomerados) são constituídos de elementos diferentes entre si, enquanto os grupos são similares uns dos outros.
> 12. Amostragem e Lei dos Grandes Números
>
> Em relação à terceira descrição, quando dividimos a população em grupos e sorteamos (ou seja, selecionamos
> aleatoriamente) alguns elementos de cada grupo, temos uma amostragem estratificada (3). Nesse tipo de
> amostragem, os grupos ou subpopulações (estratos) são constituídos de elementos similares entre si, enquanto os
> grupos são diferentes uns dos outros.
> Em relação à quarta descrição, quando extraímos a amostra em etapas sucessivas, podendo dispensar as etapas
> subsequentes, dependendo do resultado observado, temo uma amostragem múltipla. As etapas subsequentes são
> dispensadas quando optamos por rejeitar ou aceitar o lote, sem extrair novas amostras.

### Q6 · #4001635766 · FGV Estatístico (SES-MT) 2024 · sem resposta

*Secretaria de Estado de Saúde de Mato Grosso* · p. 47

Quando usamos o método de amostragem estratificada devemos especificar quantos elementos da amostra serão retirados
em cada estrato. Há três tipos usualmente empregados com este fim: a uniforme, a proporcional e a ótima.
Em relação à amostragem estratificada, avalie as afirmativas a seguir:
I. Na amostragem estratificada uniforme, sorteia-se um mesmo número de elementos em cada estrato; esse método
é particularmente indicado quando não se pode supor que os estratos têm aproximadamente o mesmo tamanho.
II. Na amostragem estratificada proporcional, o número de elementos sorteados em cada estrato é proporcional ao número de
elementos existentes no estrato.
III. A amostragem estratificada ótima sorteia, em cada estrato, um número de elementos proporcional ao número de elementos
do estrato e também à variação da variável de interesse no estrato, medida pelo seu desvio-padrão.
Está correto o que se afirma em

- **A)** I e II, apenas.
- **B)** I e III, apenas.
- **C)** II e III, apenas. ✅
- **D)** I, II e III.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Precisamos analisar as afirmativas, em relação à amostragem estratificada.
> Em relação à afirmativa I, na alocação uniforme, seleciona-se a mesma quantidade de elementos para cada estrato,
> como descrito. No entanto, essa alocação é indicada quando os estratos têm aproximadamente o mesmo tamanho.
> Logo, essa afirmativa está errada.
> Em relação à afirmativa II, na alocação proporcional, o número de elementos selecionados para a amostra é
> proporcional ao número de elementos do estrato populacional. Portanto, a afirmativa está correta.
> Em relação à afirmativa III, na alocação ótima de Neyman, o número de elementos da amostra para cada estrato é
> calculado como:
> n
> ​ =
> x
> n
> ​ ×
> T
> ​
> ​N
> ​ × D
> ​
> ∑i
> i
> i
> N
> ​ × D
> ​
> x
> x
> 12. Amostragem e Lei dos Grandes Números
>
> Em outras palavras, o tamanho da amostra é proporcional ao tamanho da população do estrato e à sua variação,
> medida pelo desvio padrão. Portanto, a afirmativa está correta.

### Q7 · #4001670705 · FGV Inspetor - Perfil 1 - Mercado de Capitais (CVM) 2024 · sem resposta

*Comissão de Valores Mobiliários* · p. 48

Para a resolução da questão, pode ser necessário utilizar alguns dos resultados a seguir.
• Probabilidades aproximadas da Normal padrão (Z ~ N(0,1):
• Valores aproximados da função exponencial:
• Valores aproximados da função logaritmo natural:
Também podem ser úteis os trechos de tabelas das distribuições a seguir.
• Distribuição t de Student:
• Distribuição qui-quadrado:
12. Amostragem e Lei dos Grandes Números

• Distribuição qui-quadrado:
Uma corretora decide inspecionar os procedimentos de seus escritórios por amostragem. Para isso, ela conduz uma
amostragem de conglomerados simples e, em seguida, avalia todos os escritórios dentro de cada conglomerado selecionado.
Esse procedimento, em relação à amostragem aleatória simples de todas as corretoras, costuma ter como principal(is)
vantagem(ns):

- **A)** o ganho de eficiência estatística, mantendo-se o tamanho da amostra, embora operacionalmente seja mais complexo;
- **B)** redução do custo operacional e menor tamanho de amostra, apesar de demandar um cadastro de todos os escritórios;
- **C)** o menor tamanho de amostra necessário, mantendo-se a eficiência estatística de uma amostragem aleatória simples;
- **D)** o ganho de eficiência estatística e o menor tamanho de amostra necessário, além da redução do custo operacional;
- **E)** o fato de não demandar um cadastro de todos os escritórios e possível redução do custo operacional, apesar da perda de eficiência. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> A amostragem por conglomerados permite a redução dos custos operacionais e não exige um cadastro de todos os
> elementos da população, uma vez que as unidades selecionadas para a amostra são os próprios conglomerados, e não
> os elementos individuais. Por outro lado, os resultados podem ser menos precisos, pois os conglomerados
> selecionados podem não refletir corretamente a diversidade da população.
> Agora vamos analisar as alternativas. A alternativa A está errada porque afirma que a amostragem por conglomerados é
> operacionalmente mais complexa. Pelo contrário, ela é mais simples. A alternativa B está errada porque a amostragem
> 12. Amostragem e Lei dos Grandes Números
>
> por conglomerados não demanda um cadastro de todos os elementos.
> Por outro lado, os resultados podem ser menos precisos, ou seja, pode haver perda de eficiência estatística, motivo
> pelo qual as alternativas C e D estão erradas e a alternativa E está certa.

### Q8 · #4001426145 · FGV Analista Judiciário - Área Apoio Especializado - Medicina do Trabalho (TJ SE) 2023 · sem resposta

*Tribunal de Justiça do Estado de Sergipe* · p. 50

Em Bioestatística podemos dizer que Amostra Estratificada é aquela:

- **A)** sinônimo de amostra randomizada casual;
- **B)** cujos elementos são escolhidos por um sistema;
- **C)** composta por elementos retirados ao acaso da população;
- **D)** composta por seleção de elementos de maior conveniência para a hipótese em estudo;
- **E)** composta por todos os elementos originados de todos os estratos da população. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Na amostragem estratificada, é extraída uma amostra de todos os estratos da população, como descrito na alternativa
> E.
> Em relação à alternativa A, os termos randomizada e casual referem-se à aleatoriedade. Assim, a alternativa A não
> define, por completo, a amostragem estratificada.
> Em relação à alternativa B, a seleção dos elementos por um sistema não define a amostragem estratificada.
> Similarmente, a seleção de elementos de maior conveniência (alternativa D) também não.
> A alternativa C refere-se à amostragem aleatória simples, em que toda a população é considerada homogênea para os
> propósitos da pesquisa;

### Q9 · #4001425880 · FGV Analista Judiciário - Área Apoio Especializado - Estatística (TJ SE) 2023 · sem resposta

*Tribunal de Justiça do Estado de Sergipe* · p. 50

Suponha uma população composta de N unidades populacionais. Deseja-se realizar um planejamento amostral dividindo-se a
população em grupos segundo algumas características conhecidas na população sob estudo, e de cada um desses grupos são
selecionadas amostras em proporções convenientes.
A técnica de amostragem indicada nesse caso é:

- **A)** aleatória simples;
- **B)** estratificada; ✅
- **C)** sistemática;
- **D)** por conveniência;
- **E)** por conglomerados. 12. Amostragem e Lei dos Grandes Números

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> O enunciado informa que a população é dividida em grupos, sendo selecionada uma amostra de cada um desses
> grupos, o que corresponde a uma amostragem estratificada (alternativa B).
> Na amostragem aleatória simples (alternativa A) e na amostragem sistemática (alternativa C), a população não é
> dividida em grupos, sendo selecionados alguns elementos dentre todos os elementos da população.
> A amostragem por conveniência (alternativa D) não é um tipo probabilístico de amostragem e não segue um critério
> específico, apenas a conveniência do pesquisador.
> Na amostragem por conglomerados (alternativa E), a população é dividida em grupos, mas são selecionados alguns
> grupos, dos quais todos os elementos são analisados, e não uma amostra de cada grupo, como descrito no enunciado.

### Q10 · #4001270785 · FGV Analista Judiciário - Área Administrativa - Estatístico (Poder Judiciário da União) 2022 · sem resposta

*Tribunal Regional do Trabalho da Paraíba (13ª Região)* · p. 51

Avalie se as seguintes afirmativas acerca da amostragem estratificada estão corretas:
I. A amostragem estratificada consiste em se dividir a população em grupos (os estratos) de acordo com uma ou mais
características conhecidas dessa população.
II. Em cada estrato uma amostra aleatória é observada.
III. Os principais objetivos são produzir estimativas mais precisas e, também, obter estimativas para a população completa
e para subpopulações.
IV. Em geral, quanto menos os elementos de cada estrato forem parecidos entre si e parecidos entre os estratos, mais
precisos serão os estimadores.
Estão corretas as afirmativas

- **A)** I e II, apenas.
- **B)** III e IV, apenas.
- **C)** II e III, apenas.
- **D)** I, II e III, apenas. ✅
- **E)** II, III e IV, apenas.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> 12. Amostragem e Lei dos Grandes Números
>
> GABARITO: LETRA D.
> Essa questão trabalha com a amostragem estratificada.
> Em relação à afirmativa I, nesse tipo de amostragem, a população é dividida conforme a característica (ou as
> características da população), em grupos, chamados estratos. Logo, a afirmativa I está correta.
> Em relação à afirmativa II, é extraída uma amostra de cada estrato populacional. Logo, a afirmativa II está correta.
> Em relação à afirmativa III, o objetivo desse processo é obter estimativas mais precisas, tanto para a população como
> um todo, quanto para os estratos (ou subpopulações). Logo, a afirmativa III está correta.
> Em relação à afirmativa IV, quanto mais similares forem os elementos entre si e mais distintos forem os estratos, mais
> precisa será a estimação. A afirmativa IV inverteu essas características e, por isso, ela está incorreta.

### Q11 · #4001244121 · FGV Analista Judiciário - Área Administrativa - Estatístico (Poder Judiciário da União) 2022 · sem resposta

*Tribunal Regional do Trabalho do Maranhão (16ª Região)* · p. 52

Atenção: tabelas das distribuições Normal-padrão e t-Student encontram-se abaixo. Use-as, se precisar.
Distribuição t de Student
12. Amostragem e Lei dos Grandes Números

“Este esquema amostral é usado quando há uma subdivisão da população em grupos que sejam bastante semelhantes entre
si, mas com fortes discrepâncias dentro dos grupos, de modo que cada um possa ser uma pequena representação da
população de interesse específico.”
O trecho faz referência à amostragem

- **A)** aleatória simples.
- **B)** estratificada.
- **C)** por conglomerados. ✅
- **D)** sistemática.
- **E)** não probabilística.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> O enunciado pede o tipo de amostragem a que o texto faz referência, que informa que a população dividida em
> grupos similares entre si e com discrepâncias dentro dos grupos. Trata-se, então, da amostragem por
> conglomerados, que é uma amostragem probabilística.
> Em relação à alternativa A, a amostragem simples é conduzida quando a população é homogênea, isto é, não dividida
> em grupos. A amostragem sistemática (alternativa D) também é conduzida quando a população é homogênea e, além
> disso, finita.
> 12. Amostragem e Lei dos Grandes Números
>
> Em relação à alternativa B, na amostragem estratificada, a população é divida em grupos, mas os grupos são
> diferentes, enquanto os elementos dentro de cada grupo são similares.

### Q12 · #4001080563 · FGV Analista de Dados e Pesquisas (MP SC) 2022 · sem resposta

*Ministério Público do Estado de Santa Catarina* · p. 54

Uma organização trabalhista deseja estudar as opiniões dos professores universitários em relação às negociações coletivas da
categoria. Essa opiniões parecem ser diferentes de acordo com o tipo de instituição em que esses profissionais trabalham.
Considere que as faculdades e universidades são classificadas da seguinte forma:
▪ Grupo 1: Oferecem doutorado e formam um mínimo de 15 doutores por ano.
▪ Grupo 2: Oferecem graus acima do bacharelado mas não oferecem doutorado.
▪ Grupo 3: Não oferecem nenhum grau acima do bacharelado.
Considere que há uma lista de todos os professores das universidades, mas, para facilitar o estudo, foi pensado em coletar
uma amostra probabilística representativa dessa população.
O tipo de amostra mais indicada nesse caso seria:

- **A)** amostra aleatória simples;
- **B)** amostra estratificada; ✅
- **C)** amostra conglomerada;
- **D)** amostra por conveniência;
- **E)** amostra voluntária.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> A questão informa que as faculdades são classificadas em grupos. Pela descrição dos grupos, podemos observar que
> os elementos dentro de cada grupo são similares e que os grupos são distintos entre si. Nessa situação, a amostragem
> probabilística indicada é a amostragem estratificada.
> Pontue-se que os tipos de amostragem por conveniência e voluntária não são probabilísticos.

### Q13 · #4000874215 · FGV Analista de Pesquisa E Informações - Estatística (FUNSAÚDE CE) 2021 · sem resposta

*Fundação Regional de Saúde do Estado do Ceará (CE)* · p. 54

Avalie se os seguintes tipos de amostragem são probabilísticas.
I. Amostragem estratificada.
II. Amostragem por conglomerados.
III. Amostragem sistemática.
12. Amostragem e Lei dos Grandes Números

Assinale a opção que indica as amostragens probabilísticas.

- **A)** I, apenas.
- **B)** I e II, apenas.
- **C)** I e III, apenas.
- **D)** II e III, apenas.
- **E)** I, II e III. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> A amostragem estratificada, a amostragem por conglomerados e a amostragem sistemática são tipos probabilísticos de
> amostragem.

### Q14 · #62133281 · FGV Técnico Superior Especializado - Estatística (DPE RJ) 2018 · sem resposta

*Defensoria Pública do Estado do Rio de Janeiro* · p. 55

Numa amostragem estratificada, a alocação das unidades amostrais pode ser realizada a partir de diferentes critérios. Sobre o
assunto, cabe destacar que:

- **A)** o número de estratos depende do tamanho da amostra, devendo ser proporcional a esse;
- **B)** na Alocação Ótima de Neyman, a amostra para cada estrato é proporcional, não às respectivas áreas, mas sim às variâncias ponderadas pelas áreas; ✅
- **C)** na amostra estratificada proporcional, o tamanho da amostra em cada estrato é definido pelo coeficiente de variação da variável de interesse naquele estrato;
- **D)** a população deverá ser considerada finita ou infinita conforme o número planejado de estratos, não dependendo, portanto, do tamanho de cada um deles;
- **E)** na Alocação Proporcional, a intensidade da amostra é definida com base na área de cada estrato, empregando, assim como na AAS, a estimativa da variância da amostra como um todo.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Essa questão trata da amostragem estratificada.
> Em relação à alternativa A, o número de estratos depende das características da população e de como ela é dividida
> nos estratos. Logo, a alternativa A está errada.
> 12. Amostragem e Lei dos Grandes Números
>
> Em relação à alternativa B, na alocação ótima, a amostra de cada estrato não considera somente o tamanho de cada
> estrato, mas também a variabilidade (variância) de cada estrato. Logo, a alternativa B está correta.
> Em relação à alternativa C, na amostragem proporcional, o tamanho da amostra é proporcional ao tamanho do estrato
> populacional, não tendo relação com o coeficiente de variação. Logo, a alternativa C está incorreta.
> Em relação à alternativa D, a população pode ser considerada infinita se for muito grande, em comparação com o
> tamanho da amostra. Ou seja, há relação direta com o tamanho da população e por isso a alternativa D está incorreta.
> Em relação à alternativa E, na alocação proporcional o tamanho da amostra é, de fato, definido com base no tamanho
> de cada estrato, mas a variância não é levada em conta, nem na alocação proporcional, nem na amostragem simples
> (AAS). Logo, a alternativa E está incorreta.

### Q15 · #62855788 · FGV Analista Legislativo - Especialidade: Estatística (ALE-RO) 2018 · sem resposta

*Assembleia Legislativa do Estado de Rondônia* · p. 56

Acerca da amostragem estratificada, analise as afirmativas a seguir.
I. Visa a produzir estimativas mais precisas, produzir estimativas para a população toda e para subpopulações.
II. Em geral, quanto menos os elementos de cada estrato forem parecidos entre si e também entre os estratos, maior será a
precisão dos estimadores.
III. A estratificação produz necessariamente estimativas mais eficientes do que a amostragem aleatória simples.
Está correto o que se afirma em

- **A)** I, apenas. ✅
- **B)** I e II, apenas.
- **C)** I e III, apenas.
- **D)** II e III, apenas.
- **E)** I, II e III.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Em relação à afirmativa I, o objetivo da amostragem estratificada é, de fato, obter estimativas mais precisas para uma
> população heterogênea, dividida em estratos (subpopulações). Logo, a afirmativa I está correta.
> Em relação à afirmativa II, quanto mais parecidos (homogêneos) forem os elementos de um mesmo estrato e menos
> parecidos (heterogêneos) forem os estratos, maior a precisão dos estimadores. Como a primeira parte está errada, a
> afirmativa II está errada.
> Em relação à afirmativa III, o objetivo da estratificação é produzir estimativas mais precisas, porém não é possível
> garantir uma estimativa mais eficiente, pois os estimadores são variáveis aleatórias. Logo, a afirmativa III está incorreta.

### Q16 · #62876865 · FGV 12. Amostragem e Lei dos Grandes Números 2018 · sem resposta

*Assembleia Legislativa do Estado de Rondônia* · p. 56

Analista Legislativo - Especialidade: Estatística (ALE-RO)
Sobre as vantagens da amostragem por conglomerados, avalie as afirmativas a seguir.
I. O plano amostral é mais eficiente já que dentro dos conglomerados os elementos tendem a ser mais parecidos.
II. Não há necessidade de uma lista de identificação dos elementos da população.
III. Tem, em geral, menor custo por elemento, principalmente quando o custo por observação cresce se aumenta a distância
entre os elementos.
Está correto o que se afirma em

- **A)** I, apenas.
- **B)** I e II, apenas.
- **C)** I e III, apenas.
- **D)** II e III, apenas. ✅
- **E)** I, II e III.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Em relação à afirmativa I, os elementos dentro dos conglomerados são heterogêneos. Logo, a afirmativa I está
> incorreta.
> Em relação à afirmativa II, de fato, não é necessária uma lista de identificação dos elementos, apenas dos
> conglomerados. Logo, a afirmativa II está correta.
> Em relação à afirmativa III, o custo da amostragem por conglomerados tende a ser menor do que as demais técnicas,
> principalmente quando o custo de análise aumentar conforme a distância entre os elementos. Logo, a afirmativa III
> está correta.

### Q17 · #4001418662 · FGV Analista Judiciário - Área Apoio Especializado - Área Estatística (TJ AL) 2017 · sem resposta

*Tribunal de Justiça do Estado de Alagoas* · p. 57

Suponha que uma amostra de tamanho n = 6 será extraída de uma população de 20 indivíduos, sendo a idade a variável de
interesse. A população é mostrada na íntegra a seguir.
A extração seguirá a técnica de amostragem sistemática, iniciando pelo indivíduo de ordem 4, acima grifado.
Se o intervalo de seleção é igual a três, a estimativa não tendenciosa da média populacional será igual a:

- **A)** 34;
- **B)** 40; ✅
- **C)** 41;
- **D)** 47; 12. Amostragem e Lei dos Grandes Números
- **E)** 52.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> O enunciado informa que será conduzida uma amostragem sistemática, para selecionar n = 6 elementos, em que o
> indivíduo de ordem 4 (indicado em amarelo) será o primeiro elemento selecionado, considerando um intervalo de 3
> elementos.
> Assim, os indivíduos selecionados e as respectivas idades (variável de interesse) serão os seguintes:
> A média de idade dessa amostra é:

### Q19 · #1995529188 · FGV Analista Técnico - Estatística (MP BA) 2017 · sem resposta

*Ministério Público do Estado da Bahia* · p. 59

Um estatístico resolve realizar um levantamento de campo através de uma amostra por conglomerados, selecionando todos os
indivíduos dos clusters previamente selecionados.
Sobre esse desenho amostral, é correto afirmar que:

- **A)** é bem mais dispendioso do que a maior parte dos outros desenhos utilizados, pois implica elevados custos de deslocamento das equipes de coleta;
- **B)** o coeficiente de variação de cada um dos clusters tende a ser menor do que no caso da utilização de estratos;
- **C)** apresenta uma fragilidade intrínseca, já que parcelas consideráveis da população não são passíveis de seleção;
- **D)** depende da validade de hipóteses sobre a semelhança de composição das unidades amostrais que, internamente, devem ser heterogêneas; ✅
- **E)** o recurso à amostra por conglomerados pode estar relacionado à disponibilidade de cadastros, indispensáveis à adoção dessa técnica em qualquer nível de seleção.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> A questão trata da amostragem por conglomerados.
> Em relação à alternativa A, a amostragem por conglomerados tende a ser menos custosa, então, a alternativa está
> incorreta.
> Em relação à alternativa B, dentro de cada grupo os elementos são heterogêneos, ou seja, há uma maior variação do
> que na amostragem por estratos. Por isso, a alternativa está incorreta.
> Em relação à alternativa C, a amostragem por conglomerados é uma amostragem probabilística, ou seja, todos os
> elementos possuem uma probabilidade conhecida de serem selecionados. Logo, a alternativa está incorreta.
> Em relação à alternativa D, a amostragem por conglomerados é indicada quando os elementos dentro de cada grupo
> (unidade amostral) são heterogêneos. Logo, a alternativa D está correta.
> Em relação à alternativa E, na amostragem por conglomerados, é necessário ter um cadastro dos conglomerados,
> apenas. Uma vez selecionados os conglomerados, todos os elementos são analisados, não havendo necessidade de um
> cadastro para eles. Logo, a alternativa E está incorreta.

### Q20 · #1729483674 · FGV Tecnologista - Estatística (IBGE) 2016 · sem resposta

*Instituto Brasileiro de Geografia e Estatística* · p. 60

Existem diversas situações que, se observadas na prática, são indicativas da oportunidade de emprego da amostragem por
conglomerados. Entre os requisitos e/ou características para sua correta aplicação, está:

- **A)** a realização de dois estágios de seleção, com vantagem de que a segunda etapa dispensa a existência de um cadastro;
- **B)** a divisão da amostra em grupos de indivíduos para fins de seleção, que devem ser os mais homogêneos possíveis internamente;
- **C)** a vantagem de produzir resultados, via de regra, mais precisos do que os obtidos nos métodos estratificado e sistemático;
- **D)** que os conglomerados sejam definidos geograficamente, mas sem dispensar a existência de um cadastro das unidades secundárias;
- **E)** ser mais econômica do que por outros métodos. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> A questão trata da amostragem por conglomerados.
> 12. Amostragem e Lei dos Grandes Números
>
> Em relação à alternativa A, de fato, é possível realizar a amostragem por conglomerados em 2 estágios. Sabemos
> também que não é necessário ter um cadastro com todos os elementos da população, porém há necessidade de um
> cadastro com os conglomerados, em ambas as etapas. Ou seja, não há uma dispensa da existência de um cadastro e
> a alternativa está incorreta.
> Em relação à alternativa B, a população é dividida em grupos (conglomerados), compostos de elementos
> heterogêneos (e não homogêneos). Por isso, a alternativa está incorreta.
> Em relação à alternativa C, a precisão dos resultados depende das características da população. Ou seja, sem conhece-
> la, não podemos dizer que a amostragem por conglomerados produz resultados mais precisos, logo a alternativa está
> incorreta.
> Em relação à alternativa D, os conglomerados não precisam ser definidos segundo critérios geográficos, logo, a
> alternativa está incorreta.
> Em relação à alternativa E, de fato, a amostragem por conglomerados tende a ser mais econômica.

### Q21 · #1643404166 · FGV Analista Judiciário - Especialidade Estatístico (TJ RO) 2015 · sem resposta

*Tribunal de Justiça do Estado de Rondônia* · p. 61

Para que uma amostra seja organizada por estratos ou por conglomerados, é necessário que as unidades, para fins de
sorteios, sejam organizadas por grupos, respectivamente:

- **A)** homogêneos e heterogêneos; ✅
- **B)** independentes e homogêneos;
- **C)** heterogêneos e independentes;
- **D)** heterogêneos e homogêneos;
- **E)** independentes e heterogêneos.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Na amostragem estratificada, os grupos são compostos de elementos homogêneos; e na amostragem por
> conglomerados, os grupos são compostos de elementos heterogêneos.

### Q22 · #1526538868 · FGV Analista Judiciário - Apoio Especializado - Estatística (TJ BA) 2014 · sem resposta

*Tribunal de Justiça do Estado da Bahia* · p. 61

Existem diversas técnicas e desenhos amostrais que podem ser aplicados às pesquisas de campo. A respeito das práticas mais
difundidas evidencia-se o seguinte:

- **A)** em amostras por conglomerados a população é particionada segundo grupos homogêneos de indivíduos, que são definidos por uma variável que guarde relação direta com o objetivo do levantamento;
- **B)** as pesquisas de cunho qualitativo são realizadas, em geral regra, através de métodos amostrais não causais, como são os casos da amostra sistemática e seleção em bola de neve; 12. Amostragem e Lei dos Grandes Números
- **C)** em amostras por estratos procura-se identificar grupos de indivíduos que sejam heterogêneos e que possam, por si só, representar a população como um todo. O levantamento das informações concentra-se, então, nesses grupos;
- **D)** os métodos probabilísticos se sobrepõem aos não métodos não probabilísticos, dentre outro motivos, por comportarem métodos de expansão, capazes de generalizar os resultados obtidos para a amostra; ✅
- **E)** no método de Amostragem Aleatória Simples a seleção é realizada através do sorteio inicial de um dos indivíduos da população, adotando-se, em seguida, uma regra, a partir deste, para a seleção dos demais elementos da amostra.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> A questão trata dos tipos probabilísticos e não probabilísticos de amostragem. Em relação à alternativa A, na
> amostragem por conglomerados, os indivíduos em cada grupo são heterogêneos (não homogêneos). Por isso, a
> alternativa A está incorreta.
> Em relação à alternativa B, a amostragem sistemática é um tipo probabilístico (casual) de amostragem. Por isso, a
> alternativa B está incorreta.
> Em relação à alternativa C, na amostragem por estratos, os indivíduos em cada grupo são homogêneos (não
> heterogêneos). Por isso, a alternativa C está incorreta.
> Em relação à alternativa D, os métodos probabilísticos seguem critérios científicos que permitem aplicar algumas
> técnicas, como os métodos de expansão, que generalizam os resultados obtidos. Logo, a alternativa D está correta.
> A alternativa E descreve o procedimento da amostragem sistemática (sorteio inicial de um elemento e regra a partir
> dele para selecionar os demais elementos), e não da Amostragem Aleatória Simples. Por isso, a alternativa E está
> incorreta.

### Q24 · #1604248619 · FGV Técnico Superior Especializado - Estatística (DPE RJ) 2014 · sem resposta

*Defensoria Pública do Estado do Rio de Janeiro* · p. 63

Uma amostra, planejada em dois estágios, será extraída com o objetivo de estimar o nível de escolaridade dos indivíduos que
buscaram ajuda na Defensoria Publica do Estado, em certo período. Além da informação sobre o posto de atendimento ao
qual o cidadão recorreu, estão disponíveis ainda o nível de renda e a sua idade. Se o primeiro estágio emprega
conglomerados e o segundo emprega estratos, as variáveis que podem servir para as definições desses grupos são,
respectivamente

- **A)** idade e nível de renda.
- **B)** nível de renda e nível de escolaridade.
- **C)** posto de atendimento e nível de escolaridade.
- **D)** posto de atendimento e nível de renda. ✅
- **E)** nível de renda e idade.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> O enunciado informa que estão disponíveis as seguintes informações, a respeito dos cidadãos que buscaram ajuda da
> Defensoria:
> Posto de atendimento
> Nível de renda
> Idade
> O enunciado informa, ainda, que o objetivo do estudo é estimar o nível de escolaridade de tais indivíduos.
> n =
> ​ =
> 8
> 120
> 15
> 12. Amostragem e Lei dos Grandes Números
>
> Se no primeiro estágio, será utilizada a amostragem por conglomerados, então os grupos devem ser compostos de
> elementos heterogêneos. Dentre as informações disponíveis, aquela que divide os cidadãos nos grupos mais
> heterogêneos possíveis em termos de escolaridade é o posto de atendimento (os cidadãos que procuram cada posto
> tendem a apresentar níveis distintos de escolaridade).
> Para o segundo estágio, em que será utilizada a amostragem estratificada, os grupos devem ser homogêneos. Dentre
> as informações disponíveis, aquela que divide os cidadãos nos grupos mais homogêneos possíveis em termos de
> escolaridade é o nível de renda.
> 12.4 Tipos de Amostragem Não Probabilísticos
> Nesta seção, veremos tipos não probabilísticos de amostragem, quais sejam aqueles que
> envolvem uma escolha deliberada do pesquisador/entrevistador e não seguem métodos
> científicos rigorosos. Esses métodos são indicados quando os métodos probabilísticos não forem
> possíveis ou viáveis, por exemplo, quando a população alvo não for conhecida ou quando parte
> dela estiver inacessível.
> A amostragem por conveniência, também chamada de amostragem por acessibilidade,
> depende da conveniência do pesquisador, não havendo critérios científicos pré-definidos. A sua
> grande vantagem é a sua praticidade.
> Um exemplo clássico desse método é a pesquisa em um local de grande circulação de pessoas,
> em que as pessoas selecionadas para a entrevista (ou seja, a amostra selecionada), são aquelas
> que passam perto do entrevistador e concordam com a entrevista.
> 
> Para assistir ao vídeo correspondente, acesse o LDI.
> Tipos de Amostragem Não Probabilística
> Amostragem por Conveniência
> 12. Amostragem e Lei dos Grandes Números

### Q25 · #4001112555 · FGV Analista Censitário - Métodos Quantitativos (IBGE) 2017 · sem resposta

*Instituto Brasileiro de Geografia e Estatística* · p. 69

Dentre os métodos de amostragem não probabilística, podem ser destacados os realizados por conveniência, por cotas,
por julgamento, por tipicidade e as bolas de neve.
Sobre cada um dos métodos, e nessa exata ordem, poderiam ser associadas às seguintes palavras-chave ou expressões:

- **A)** praticidade, efeito de estratificação, arbitragem, para um subgrupo e indicações técnicas; ✅
- **B)** proximidade, juízo de valor, para um subgrupo, avaliações em sequência e baixíssimo custo;
- **C)** baixo custo, arbitragem, seleção endógena, efeito cluster e para um subgrupo;
- **D)** seleção endógena, para um subgrupo, indicações técnicas, efeito de estratificação e efeito cluster;
- **E)** proximidade, avaliações em sequência, baixíssimo custo, efeito de estratificação e longa duração.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> A amostragem por conveniência não segue critério específico, sendo utilizado por sua praticidade.
> 12. Amostragem e Lei dos Grandes Números
>
> Na amostragem por cotas, as amostras são proporcionais aos estratos da população.
> Na amostragem por julgamento, o pesquisador seleciona a amostra com base em seu julgamento, arbítrio.
> Na amostragem por tipicidade, o pesquisador seleciona elementos que ele entende representar os subgrupos da
> população.
> Na amostragem por bola de neve, a amostra é paulatinamente selecionada com base nas indicações dos
> participantes.
> Logo, a alternativa A está correta.
> 12.4.1 Questões Comentadas - FGV

### Q27 · #1995592973 · FGV Analista Técnico - Estatística (MP BA) 2017 · sem resposta

*Ministério Público do Estado da Bahia* · p. 72

As amostras, quanto à forma de seleção, podem ser do tipo probabilístico ou não probabilístico. Como exemplos dessas
últimas, podem ser citados os casos de amostras obtidas por cotas, por conveniência ou em bola de neve.
12. Amostragem e Lei dos Grandes Números

Sobre essas três modalidades, e nessa ordem, é correto afirmar que:

- **A)** tem baixo custo de execução, é selecionada de forma recorrente e guarda semelhança com a amostra estratificada;
- **B)** guarda semelhança com a amostra estratificada, tem baixo custo de execução e é selecionada de forma recorrente; ✅
- **C)** tem alto custo de execução, é selecionada de forma recorrente e guarda semelhança com a amostra estratificada;
- **D)** é selecionada de forma recorrente, guarda semelhança com a amostra estratificada e tem baixo custo de execução;
- **E)** guarda semelhança com a amostra estratificada, é realizada de forma recorrente e tem baixo custo de execução.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> A questão deseja basicamente que associemos os tipos de amostragem não probabilística: por cotas, por conveniência
> e bola de neve com as seguintes afirmações:
> Baixo custo de execução (apenas a alternativa C menciona alto custo de execução);
> Seleção de forma recorrente; e
> Semelhança com a amostra estratificada.
> Na amostragem por cotas, a amostra é proporcional aos grupos populacionais e por isso guarda semelhança com a
> amostragem estratificada (proporcional).
> Na amostragem bola de neve, os indivíduos que participaram da amostra vão convidando novos participantes, então
> podemos dizer que a seleção é feita de forma recorrente. A amostragem por conveniência não segue qualquer critério
> científico e por isso apresenta baixo custo.

### Q28 · #4001112553 · FGV Analista Censitário - Métodos Quantitativos (IBGE) 2017 · sem resposta

*Instituto Brasileiro de Geografia e Estatística* · p. 73

Os processos de seleção amostral podem ser de dois tipos, probabilísticos e não probabilísticos.
Sobre cada um desses tipos de obtenção das amostras, pode-se destacar que:

- **A)** nos probabilísticos, todos os indivíduos da população têm igual probabilidade de ser selecionado;
- **B)** nos probabilísticos, a tarefa de seleção é simplificada pela dispensa de um cadastro exaustivo das unidades amostrais;
- **C)** nos não probabilísticos, a aplicação das técnicas de inferência estatística são facilitadas pelo uso da distribuição uniforme;
- **D)** nos probabilísticos, a distribuição de probabilidades de seleção dos indivíduos da população é conhecida; 12. Amostragem e Lei dos Grandes Números ✅
- **E)** nos não probabilísticos, a probabilidade de seleção de cada indivíduo amostrado só é conhecida a posteriori.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Em relação à alternativa A, todos os indivíduos possuem a mesma probabilidade de serem selecionados na amostragem
> simples, mas não em todos os processos probabilísticos. Portanto, a alternativa A está incorreta. Em relação à
> alternativa B, em alguns processos probabilísticos (como a amostragem por conglomerados), de fato, não é necessário
> um cadastro exaustivo de todas as unidades, mas isso não vale para todos os processos probabilísticos. Na
> amostragem sistemática, por exemplo, é necessário ordenar todos os elementos da população. Logo, a alternativa B
> está incorreta.
> Em relação à alternativa C, os processos não probabilísticos não seguem critérios científicos, logo, não há que se falar
> em distribuição uniforme – alternativa C incorreta. Em relação à alternativa D, as probabilidades de seleção dos
> indivíduos são conhecidas e maiores que zero. Portanto, a alternativa D está correta. Em relação à alternativa E, os
> processos não probabilísticos não seguem critérios científicos, então não é possível calcular as probabilidades de
> seleção dos indivíduos – alternativa E incorreta.

### Q29 · #1729414334 · FGV Tecnologista - Estatística (IBGE) 2016 · sem resposta

*Instituto Brasileiro de Geografia e Estatística* · p. 74

A elaboração do Plano Amostral de uma pesquisa de campo demanda três especificações: a unidade amostral, a forma de
seleção da amostra e o tamanho da amostra. Para seleções de natureza aleatórias, existem algumas alternativas, sobre as quais
é correto afirmar que:

- **A)** a amostragem estratificada divide a população em grupos que devem ser os mais heterogêneos possíveis para algum atributo da população;
- **B)** a amostragem sistemática é realizada em dois estágios, sendo que apenas no segundo se chega a unidade amostral;
- **C)** na amostragem estratificada proporcional, o número de elementos da amostra, em cada estrato, é proporcional ao tamanho do estrato; ✅
- **D)** na amostra aleatória simples, as probabilidades de seleção dos indivíduos da população podem ser diferentes, porém devem ser conhecidas;
- **E)** na amostragem por cotas, a probabilidade de seleção deve ser proporcional ao tamanho da cota, essa determinada de forma aleatória.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> A questão trata dos tipos probabilísticos de amostragem (natureza aleatória).
> 12. Amostragem e Lei dos Grandes Números
>
> Em relação à alternativa A, na amostragem estratificada, a população é dividida em grupos (estratos) compostos de
> elementos homogêneos. Por isso, a alternativa está incorreta.
> Em relação à alternativa B, a amostragem sistemática que pode ser realizada em 2 estágios é a amostragem por
> conglomerados (e não sistemática). Por isso, a alternativa está incorreta.
> Em relação à alternativa C, na amostragem estratificada proporcional, o número de elementos na amostra de cada
> estrato é, de fato, proporcional ao tamanho (populacional) de cada estrato. Logo, a alternativa C está correta.
> Em relação à alternativa D, na amostragem aleatória simples (AAS), todos os indivíduos têm a mesma probabilidade
> de serem selecionados. Por isso, a alternativa está incorreta.
> Em relação à alternativa E, na amostragem por cotas (amostragem não probabilística), a amostra é proporcional ao
> tamanho dos grupos populacionais, mas extraída de forma não aleatória. Por isso, a alternativa está incorreta.
> 12. Amostragem e Lei dos Grandes Números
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
> 12. Amostragem e Lei dos Grandes Números

## Mapa de headings

Lido pelo simulado-banco, banco-questoes e bloco-banco (coluna Ref. TEC = #id da questão).

| # | Heading | Ref. TEC | Como |
| --- | --- | --- | --- |
| 2 | [[P1 - Estatística#Amostragem Não Probabilística (escolha sem probabilidade conhecida de seleção)]] | #4001112554 | página |
| 3 | [[P1 - Estatística#Amostragem Não Probabilística (escolha sem probabilidade conhecida de seleção)]] | #4001947608 | página |
| 4 | [[P1 - Estatística#Amostragem Não Probabilística (escolha sem probabilidade conhecida de seleção)]] | #4001582595 | página |
| 5 | [[P1 - Estatística#Amostragem Não Probabilística (escolha sem probabilidade conhecida de seleção)]] | #4001753779 | página |
| 6 | [[P1 - Estatística#Amostragem Não Probabilística (escolha sem probabilidade conhecida de seleção)]] | #4001635766 | página |
| 7 | [[P1 - Estatística#Amostragem Não Probabilística (escolha sem probabilidade conhecida de seleção)]] | #4001670705 | página |
| 8 | [[P1 - Estatística#Amostragem Não Probabilística (escolha sem probabilidade conhecida de seleção)]] | #4001426145 | página |
| 9 | [[P1 - Estatística#Amostragem Não Probabilística (escolha sem probabilidade conhecida de seleção)]] | #4001425880 | página |
| 10 | [[P1 - Estatística#Amostragem Não Probabilística (escolha sem probabilidade conhecida de seleção)]] | #4001270785 | página |
| 11 | [[P1 - Estatística#Amostragem Não Probabilística (escolha sem probabilidade conhecida de seleção)]] | #4001244121 | página |
| 12 | [[P1 - Estatística#Amostragem Não Probabilística (escolha sem probabilidade conhecida de seleção)]] | #4001080563 | página |
| 13 | [[P1 - Estatística#Amostragem Não Probabilística (escolha sem probabilidade conhecida de seleção)]] | #4000874215 | página |
| 14 | [[P1 - Estatística#Amostragem Não Probabilística (escolha sem probabilidade conhecida de seleção)]] | #62133281 | página |
| 15 | [[P1 - Estatística#Amostragem Não Probabilística (escolha sem probabilidade conhecida de seleção)]] | #62855788 | página |
| 16 | [[P1 - Estatística#Amostragem Não Probabilística (escolha sem probabilidade conhecida de seleção)]] | #62876865 | página |
| 17 | [[P1 - Estatística#Amostragem Não Probabilística (escolha sem probabilidade conhecida de seleção)]] | #4001418662 | página |
| 19 | [[P1 - Estatística#Amostragem Não Probabilística (escolha sem probabilidade conhecida de seleção)]] | #1995529188 | página |
| 20 | [[P1 - Estatística#Amostragem Não Probabilística (escolha sem probabilidade conhecida de seleção)]] | #1729483674 | página |
| 21 | [[P1 - Estatística#Amostragem Não Probabilística (escolha sem probabilidade conhecida de seleção)]] | #1643404166 | página |
| 22 | [[P1 - Estatística#Amostragem Não Probabilística (escolha sem probabilidade conhecida de seleção)]] | #1526538868 | página |
| 24 | [[P1 - Estatística#Amostragem Não Probabilística (escolha sem probabilidade conhecida de seleção)]] | #1604248619 | página |
| 25 | [[P1 - Estatística#Amostragem Não Probabilística (escolha sem probabilidade conhecida de seleção)]] | #4001112555 | página |
| 27 | [[P1 - Estatística#Amostragem Não Probabilística (escolha sem probabilidade conhecida de seleção)]] | #1995592973 | página |
| 28 | [[P1 - Estatística#Amostragem Não Probabilística (escolha sem probabilidade conhecida de seleção)]] | #4001112553 | página |
| 29 | [[P1 - Estatística#Amostragem Não Probabilística (escolha sem probabilidade conhecida de seleção)]] | #1729414334 | página |
