---
tipo: caderno-estrategia
data: 2026-12-20
idCaderno: 942697253
caderno: "Estratégia RFB · 8. Linguagens de programação- R. Bib"
materia: Fluência de Dados BD
questoes: 8
banca: "FGV"
bancas: {"FGV": 8}
ano_min: 2022
ano_max: 2024
fiscal_pct: 25
fonte: "inbox/RFB/Fluencia-Dados/md/8. Linguagens de programação- R. Bib.md"
pontos: "[[Questoes/Cadernos/Fluência de Dados BD/Estratégia RFB - 8. Linguagens de programação- R. Bib]]"
---
# Caderno — Estratégia RFB · 8. Linguagens de programação- R. Bib

Questões FGV do PDF do curso (`inbox/RFB/Fluencia-Dados/md/8. Linguagens de programação- R. Bib.md`), gravadas por `PY/estrategia-caderno.py`. Não edite à mão: regerar sobrescreve. Gabarito do próprio PDF. O heading de cada questão está na tabela do fim (o /simulado e o /caderno só sorteiam as que estão nela; ⚠️ = depende de figura ou tem fórmula quebrada na extração, fora da tabela).

Questões: 8. No mapa de headings: 6.

## Vetores, c() e indexação (1)

### Q1 · #4001328549 · FGV Auditor de Controle Externo - Estatística (TCE ES) 2022 · sem resposta

*Tribunal de Contas do Estado do Espírito Santo* · p. 36

No contexto da linguagem de programação R, analise o código a seguir.

x <- c(4, NA)
x <- 2
x^2

A saída (output) da última linha será:

- **A)** [1] 16;
- **B)** [1] 4; ✅
- **C)** [1] 16 4;
- **D)** [1] NA;
- **E)** [1] 16 NA

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> antes de entrarmos nos detalhes da resolução da questão, é importante entender o que é “NA”. No R, NA (Not
> Available) representa um valor ausente ou indefinido. Ele é utilizado para indicar que um dado está faltando em um
> conjunto de dados ou que uma operação resultou em um valor indefinido. O NA pode aparecer em diversos
> contextos, como em vetores numéricos, de caracteres, ou lógicos, e é frequentemente utilizado ao trabalhar com
> grandes datasets onde alguns valores podem estar incompletos ou indisponíveis. Seguindo...
> Na primeira linha, a variável x é atribuída a um vetor contendo dois elementos: 4 e NA (Valor Ausente). Na segunda
> linha, a variável x é sobrescrita com o valor 2. Logo, o vetor anterior c(4, NA) é completamente substituído pelo valor
> escalar 2. Logo, agora x contém apenas o número 2. Por fim, na última linha, o valor de x, que agora é 2, é elevado
> ao quadrado e o resultado será 2^2 = 4. Logo, a saída da última linha será [1] 4 (Letra B).
> 8. Linguagens de programação R. Bibliotecas de visualização de dados para R.
>
> Função seq( )
> Agora vamos falar sobre a função seq(). Essa função é utilizada para gerar sequências
> numéricas, podendo ser crescentes ou decrescentes. Ela permite criar vetores com valores
> sequenciais definidos pelo usuário. A função seq() é muito flexível, pois além de especificar os
> valores de início e fim da sequência, também permite definir o incremento ou decremento
> (também passo ou salto) entre os valores. Vejamos sua sintaxe básica:
> seq(from, to, by)
> Sendo que from é o valor inicial da sequência; to é o valor final da sequência; by é o valor do
> incremento/decremento entre os valores da sequência. Se omitido, o valor padrão é 1 ou -1.
> Vejamos um exemplo de Sequência Crescente (Incremento):
> seq(1, 10)
> Neste exemplo, a função seq() gera uma sequência de números de 1 a 10, com um incremento
> padrão de 1. O vetor resultante será:
> [1] 1 2 3 4 5 6 7 8 9 10
> Agora vejamos um exemplo de Sequência Decrescente (Decremento):
> seq(10, 1)
> Nesse caso, a função cria uma sequência decrescente de 10 a 1, mas agora com um incremento
> de -1 (que é um decremento):
> 8. Linguagens de programação R. Bibliotecas de visualização de dados para R.
>
> [1] 10 9 8 7 6 5 4 3 2 1
> Agora vejamos um exemplo de Sequência com Incremento Definido:
> seq(1, 10, by = 2)
> Neste caso, especificamos um incremento de 2, de modo que a sequência vai de 1 até 10,
> somando 2 a cada passo. O resultado será:
> [1] 1 3 5 7 9
> […]

## Matrizes, arrays e data frames (3)

### Q2 · #4001328550 · FGV Auditor de Controle Externo - Estatística (TCE ES) 2022 · sem resposta

*Tribunal de Contas do Estado do Espírito Santo* · p. 81

Analise o código da linguagem de programação R a seguir.

mat <- matrix(c(16:1), ncol = 4, nrow = 4)
print (diag(mat)[1:3])

A saída (output) do print será:

- **A)** [1] 16 11 6; ✅
- **B)** [1] 1 6 11;
- **C)** [1] 11 6 1;
- **D)** [1] 16 11 6 1;
- **E)** [1] 1 6 11 16.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> na primeira linha, cria-se uma matriz 4x4 a partir de um vetor sequencial de 16 a 1: 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5,
> 4, 3, 2, 1. A função matrix() organiza os elementos do vetor em uma matriz, preenchendo-a por colunas. Logo, a
> matriz resultante será:
>
>          [,1] [,2] [,3] [,4]
> [1,]   16   12    8    4
> [2,]   15   11    7    3
> [3,]   14   10    6    2
> [4,]   13    9     5    1
>
> A função diag() extrai a diagonal principal de uma matriz, ou seja, os elementos que estão nas posições (1,1), (2,2),
> (3,3), e assim por diante. Para a matriz mat, a diagonal principal é: 16, 11, 6, 1. Vejamos:
>
> 8. Linguagens de programação R. Bibliotecas de visualização de dados para R.
>
>          [,1] [,2] [,3] [,4]
> [1,]   16   12    8    4
> [2,]   15   11    7    3
> [3,]   14   10    6    2
> [4,]   13    9     5    1
>
> Por fim, a expressão diag(mat)[1:3] está selecionando os três primeiros elementos da diagonal. No caso da diagonal 16
> 11 6 1, os três primeiros elementos são: 16 11 6. Logo, ao imprimir, a saída será:
>
> [1] 16 11 6 (Letra A).
> Função det( )
> A função det() em R é utilizada para calcular o determinante de uma matriz quadrada. O
> propósito do cálculo do determinante de uma matriz é identificar se um sistema linear é
> possível e determinado, quando seu resultado é diferente de zero. O cálculo do determinante
> varia de acordo com a ordem da matriz, então há uma maneira de calcular para matrizes 1x1,
> outra maneira para matrizes 2x2 e a assim por diante (vamos nos preocupar até 2x2).
> O determinante de uma matriz 1x1 é o próprio valor. Logo, vamos criar uma matriz 1x1 para
> servir de exemplo:
> A <- matrix(c(10), nrow = 1, ncol = 1)
> Esse código geraria a seguinte matriz:
> [1] 10
> Para gerar o determinante dessa matriz, poderíamos fazer:
> 8. Linguagens de programação R. Bibliotecas de visualização de dados para R.
>
> det(A)
> Se executarmos esse código, o resultado será:
> [1] 10
> Note que o determinante é o próprio elemento (10). Já o determinante de uma matriz 2x2 é o
> produto da diagonal principal subtraído do produto da diagonal secundária. Vejamos:
> B <- matrix(c(1, 2, 3, 4), nrow = 2, ncol = 2)
> Esse código geraria a seguinte matriz:
>      [,1] [,2]
> [1,]    1    3
> [2,]    2    4
> A diagonal primária será (1, 4):
>      [,1] [,2]
> [1,]    1    3
> [2,]    2    4
> 8. Linguagens de programação R. Bibliotecas de visualização de dados para R.
>
> Já a diagonal secundária será (2, 3):
>      [,1] [,2]
> [1,]    1    3
> [2,]    2    4
> Para gerar o determinante dessa matriz, poderíamos fazer:
> det(B)
> […]

### Q3 · #4001080695 · FGV Analista de Dados e Pesquisas (MP SC) 2022 · sem resposta

*Ministério Público do Estado de Santa Catarina* · p. 88

Analise o código da linguagem de programação R a seguir.
8. Linguagens de programação R. Bibliotecas de visualização de dados para R.

Na execução desse código, o print produz o valor:

- **A)** 5
- **B)** 7 ✅
- **C)** 10
- **D)** 18
- **E)** 19

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> na primeira linha, utiliza-se a função array() para criar um array tridimensional a partir de um vetor de números e
> especificando suas dimensões. c(1:24) gera um vetor contendo os números inteiros de 1 a 24:
>
> Saída: [1] 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24
>
> Já dim = c(4, 3, 2) define as dimensões do array – ele terá quatro linhas, três colunas e duas camadas. Este array
> contém 4 × 3 × 2 = 24 elementos, o que corresponde ao número de elementos do vetor 1:24. Os valores do vetor são
> organizados no array por colunas, primeiro dentro de cada camada. O resultado será:
>
> Camada 1:
>
>      [,1] [,2] [,3]
> [1,]    1    5    9
> [2,]    2    6   10
> [3,]    3    7   11
> [4,]    4    8   12
>
> Camada 2:
>
>      [,1] [,2] [,3]
> [1,]   13   17   21
> [2,]   14   18   22
> 8. Linguagens de programação R. Bibliotecas de visualização de dados para R.
>
> [3,]   15   19   23
> [4,]   16   20   24
>
> A segunda linha acessa e imprime um elemento específico do array xpto usando índices. Logo, estamos acessando o
> valor que está na 3ª linha, 2ª coluna, da 1ª camada. Logo, ele retornará 7 (Letra B). Vejamos:
>
> Camada 1:
>
>      [,1] [,2] [,3]
> [1,]    1    5    9
> [2,]    2    6   10
> [3,]    3    7   11
> [4,]    4    8   12
> #VamosPraticar#
> (AOCP / MJ-SP – 2020)
> Um analista do MJSP necessita criar a seguinte matriz em linguagem R:
>     [1]    [2]
> [1] 45     51
> [2] 75   0.17
> Sabendo disso, assinale a alternativa que apresenta corretamente o código que o analista
> deverá escrever em linguagem R.
> a) array(data=c(45,75,51,0.17),nrow=2,ncol=2).
> b) array(c=(45,75,51,0.17),row=2,col=2).
> c) data=c(45,75,51,0.17),nrow=2,ncol=2.
> d) matrix(data=c(45,75,51,0.17),nrow=2,ncol=2).
> e) matrix(c=(45,75,51,0.17),row=2,col=2).
> _______________________
> Comentários: (LetraD)
> (a) Errado. Os argumentos nrow e ncol são parâmetros da função matrix() e, não, array();
> 8. Linguagens de programação R. Bibliotecas de visualização de dados para R.
>
> (b) Errado. A sintaxe está incorreta: utiliza-se nrow e ncol e, não, row e col;
> (c) Errado. A sintaxe está incorreta, pois não está dentro de uma função válida para criar uma
> matriz em R;
> (d) Correto. A função matrix() com os parâmetros data, nrow e ncol é a forma correta de criar
> uma matriz;
> (e) Errado. A sintaxe está incorreta: utiliza-se nrow e ncol e, não, row e col;
> #VamosPraticar#
> Os data frames são uma das estruturas de dados mais utilizadas no R, e eles permitem
> armazenar dados de maneira tabular (tabela), com colunas de diferentes tipos de dados
> […]

### Q6 · #7108087463 · FGV AL-PR 2024 · sem resposta

*AL-PR* · p. 187

Analise o código, escrito na linguagem R, a seguir.
a.x <- c(1,2,5:8)
b.x <- as.matrix(a.x)
(dim(b.x))
is.matrix(b.x)
A saída por ele produzida será:

- **A)** [1] 3 1 [1] TRUE
- **B)** [1] 3 1 [1] FALSE
- **C)** [1] 4 1 [1] FALSE
- **D)** [1] 6 1 [1] TRUE ✅
- **E)** [1] 6 1 [1] FALSE

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> Na primeira linha, cria-se um vetor a.x utilizando a função c() (que concatena ou cria um vetor).
> O vetor a.x contém os valores: 1, 2, 5, 6, 7, 8. O operador 5:8 cria uma sequência de números
> de 5 até 8. Assim, o vetor completo será: 1, 2, 5, 6, 7, 8.
> [1] 1 2 5 6 7 8
> Na segunda linha, o vetor a.x é convertido para uma matriz usando a função as.matrix(). A
> função as.matrix() transforma o vetor em uma matriz com uma única coluna. Cada elemento do
> vetor a.x será um elemento da matriz b.x.
>
>      [,1]
> [1,]    1
> [2,]    2
> [3,]    5
> [4,]    6
> [5,]    7
> [6,]    8
> Na terceira linha, utiliza-se a função dim() para obter as dimensões da matriz b.x. Como b.x foi
> gerada a partir de um vetor de 6 elementos, a matriz terá 6 linhas e 1 coluna.
> [1] 6 1  # 6 linhas e 1 coluna
> Na quarta linha, verifica-se se b.x é uma matriz utilizando a função is.matrix(). Como b.x foi
> convertido para matriz, o resultado será TRUE.
> [1] TRUE
> Logo, o resultado será:
> [1] 6 1
> [1] TRUE

## (sem heading) (2)

### Q4 · #4001425909 · FGV Analista Judiciário - Área Apoio Especializado - Estatística (TJ SE) 2023 · sem resposta ⚠️ figura

*Tribunal de Justiça do Estado de Sergipe* · p. 120

A análise dos dados multivariados, como a correlação linear entre dois atributos do conjunto de dados X, pode ser facilitada
pelo uso do gráfico de:

- **A)** pizza;
- **B)** boxplot;
- **C)** densidade;
- **D)** histograma;
- **E)** scatter plot. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> (a) Errado. Gráficos de pizza são usados para representar proporções, não correlação entre variáveis;
> A letra B está incorreta.
> (b) Errado. O boxplot é usado para mostrar a distribuição de uma variável, não a correlação entre duas;
> A letra C está incorreta.
> (c) Errado. Gráficos de densidade mostram a distribuição de uma variável contínua, sem focar na relação entre duas
> variáveis;
> A letra D está incorreta.
> (d) Errado. O histograma é utilizado para representar a distribuição de uma variável, não a correlação entre duas
> variáveis;
> A letra E está correta.
> 8. Linguagens de programação R. Bibliotecas de visualização de dados para R.
>
> (e) Correto. O scatter plot (gráfico de dispersão) é ideal para visualizar a correlação entre dois atributos de um
> conjunto de dados (Letra E).
> Função boxplot( )
> A função boxplot()é usada para criar gráficos de caixa (boxplots), que são uma ferramenta visual
> útil para descrever a distribuição de dados numéricos. O Gráfico de Caixas também é uma
> disposição gráfica comparativa. As medidas de estatísticas descritivas como mínimo, primeiro
> quartil, mediana (ou segundo quartil), terceiro quartil e máximo formam o boxplot.
>
> Esse gráfico é utilizado para representar a variação de dados observados de uma variável
> numérica por meio de quartis. O boxplot tem uma reta que estende–se verticalmente ou
> horizontalmente a partir da caixa, indicando a variabilidade fora do quartil superior e do quartil
> inferior. Os valores atípicos ou outliers (valores discrepantes) podem ser plotados como pontos
> individuais.
> 8. Linguagens de programação R. Bibliotecas de visualização de dados para R.
>
> A diferença entre o valor máximo (considerando outliers) e o valor mínimo (considerando
> outliers) é chamada de Amplitude Total. O boxplot pode ter uma reta (também chamado de
> whisker ou fio de bigode) que se estende verticalmente ou horizontalmente a partir da caixa,
> indicando a variabilidade fora do quartil superior e do quartil inferior. E os valores atípicos ou
> outliers (valores discrepantes) podem ser plotados como pontos individuais.

### Q8 · #7150030270 · FGV RECEITA FEDERAL 2023 · sem resposta

*RECEITA FEDERAL* · p. 197

Analise o código R a seguir.:

Assinale os valores exibidos pela execução desse código, na ordem.

- **A)** 45, 30, 18, 9, 3, 0
- **B)** 63, 45, 30, 18, 9, 3
- **C)** 0, 0, 0, 0, 0, 0
- **D)** 0, 3, 9, 18, 30, 45 ✅
- **E)** 3, 9, 18, 30, 45, 63

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> Análise do código
> A função lista() é uma função recursiva que continua chamando a si mesma até que o valor de
> param seja menor ou igual a -3. Nesse ponto, a função retorna 0. Durante cada chamada
> recursiva, ela soma o valor de param com o resultado da chamada recursiva anterior e imprime
> o resultado. Ao ser chamada com param = 15, a função executa da seguinte forma:
> 1. Primeira chamada: param = 15
>    - Chama lista(15 - 3) = lista(12).
> 2. Segunda chamada: param = 12
>    - Chama lista(12 - 3) = lista(9).
> 3. Terceira chamada: param = 9
>    - Chama lista(9 - 3) = lista(6).
> 4. Quarta chamada: param = 6
>    - Chama lista(6 - 3) = lista(3).
> 5. Quinta chamada: param = 3
>    - Chama lista(3 - 3) = lista(0).
> 6. Sexta chamada: param = 0
>    - Chama lista(0 - 3) = lista(-3).
>
> 7. Sétima chamada: param = -3
>    - Aqui, a função retorna 0.
> Agora, a recursão começa a retornar e imprimir valores:
> - Para param = 0: temp = 0 + 0 = 0, então imprime 0.
> - Para param = 3: temp = 3 + 0 = 3, então imprime 3.
> - Para param = 6: temp = 6 + 3 = 9, então imprime 9.
> - Para param = 9: temp = 9 + 9 = 18, então imprime 18.
> - Para param = 12: temp = 12 + 18 = 30, então imprime 30.
> - Para param = 15: temp = 15 + 30 = 45, então imprime 45.

## Gráficos, estatística e pacotes (1)

### Q5 · #7271489077 · FGV EPE 2024 · sem resposta

*EPE* · p. 184

Na Ciência de Dados é muito comum a utilização da linguagem Python e do R para visualização
de dados.
Sobre as diferenças entre essas duas ferramentas, analise as afirmativas a seguir.
I. Python possui um padrão mais bem definido, permitindo que diferentes tipos de
funcionalidades sejam escritos da mesma forma, enquanto no R, a mesma funcionalidade pode
ser escrita de diversas formas diferentes.
II. Python é principalmente usada quando a análise de dados precisa ser integrada com
aplicativos web ou se o código estatístico precisa ser integrado em um servidor em ambiente
de produção, que vai servir muitos usuários, enquanto o R é principalmente usado quando as
atividades de análise de dados requerem computação standalone (em um único computador) ou
análise em servidores individuais.
III. Tanto o Python quanto o R foram criados inicialmente para análise de dados.
Está correto o que se afirma em:

- **A)** I, apenas.
- **B)** I e II, apenas. ✅
- **C)** I e III, apenas.
- **D)** II e III, apenas.
- **E)** I, II e III.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (I) Correto. Python possui um estilo mais uniforme e consistente, seguindo o princípio "There
> should be one – and preferably only one – obvious way to do it". Isso facilita a padronização e
> manutenção do código. Em R, há mais flexibilidade, permitindo diferentes abordagens para
> resolver o mesmo problema, o que pode resultar em menor consistência no código.
> (II) Correto. Python é amplamente utilizada para integração com aplicações web e ambientes de
> produção devido à sua versatilidade e robustez. Já R é mais comum em análises estatísticas
> standalone ou em servidores específicos, sendo preferido por estatísticos e pesquisadores
> devido às suas bibliotecas especializadas em análises de dados. Python se destaca em cenários
> de produção e escalabilidade, enquanto R é forte em análises acadêmicas e estatísticas.
> (III) Errado. Python foi criado em 1991 como uma linguagem de propósito geral, focada em
> simplicidade e legibilidade, e só mais tarde foi amplamente adotado para análise de dados com
> o desenvolvimento de bibliotecas como Pandas e NumPy. R, por outro lado, foi criado em 1993
> especificamente para análise estatística e gráfica, sendo direcionado desde o início para
> cientistas de dados e estatísticos.

## Funções, laços e recursão (1)

### Q7 · #7100953149 · FGV SMPOG de Belo Horizonte-MG 2023 · sem resposta

*SMPOG de Belo Horizonte-MG* · p. 190

Analise o código R a seguir.
xpto <- function(k) {
   if (k > 0) {
       a <- k + xpto(k - 2)
       print(a)
  } else {
     a = 0

     return(a)
  }
}
xpto(7)
Assinale o conjunto completo de valores exibidos na execução desse código, na ordem em que
foram gerados.

- **A)** 1 4 9
- **B)** 1 4 9 16 ✅
- **C)** 9 4 1
- **D)** 1 6 9 4 1

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> Este código define uma função recursiva chamada xpto(), que opera sobre um número k. A
> função chama a si mesma repetidamente, diminuindo o valor de k em 2 a cada vez, até que k
> seja igual ou menor que zero. Quando isso ocorre, ela começa a "desempilhar" as chamadas
> recursivas, somando os valores intermediários e imprimindo o valor de a a cada etapa. A função
> é chamada com k = 7, logo vejamos passo a passo:
> Primeira chamada: xpto(7): k = 7 (maior que 0), então a função chama xpto(5).
> Segunda chamada: xpto(5): k = 5 (maior que 0), então a função chama xpto(3).
> Terceira chamada: xpto(3): k = 3 (maior que 0), então a função chama xpto(1).
> Quarta chamada: xpto(1): k = 1 (maior que 0), então a função chama xpto(-1).
> Quinta chamada: xpto(-1): k = -1 (não é maior que 0), então a função retorna 0.
> Agora, começamos a retornar os valores a cada chamada recursiva anterior:
> Quarta chamada: xpto(1): o retorno de xpto(-1) é 0, então a <- 1 + 0, ou seja, a = 1. A função
> imprime 1 e retorna a = 1.
> Terceira chamada: xpto(3): o retorno de xpto(1) é 1, então a <- 3 + 1, ou seja, a = 4. A função
> imprime 4 e retorna a = 4.
> Segunda chamada: xpto(5): o retorno de xpto(3) é 4, então, a <- 5 + 4, ou seja, a = 9. A função
> imprime 9 e retorna a = 9.
> Primeira chamada: xpto(7): o retorno de xpto(5) é 9, então a <- 7 + 9, ou seja, a = 16. A função
> imprime 16 e retorna a = 16.
> Logo, ao chamar xpto(7), o programa imprime os seguintes valores à medida que a função
> desempilha as chamadas recursivas:
> 1
>
> 4
> 9
> 16

## Mapa de headings

Lido pelo simulado-banco, banco-questoes e bloco-banco (coluna Ref. TEC = #id da questão).

| # | Heading | Ref. TEC | Como |
| --- | --- | --- | --- |
| 1 | [[P2 - Fluência de Dados BD#Vetores, c() e indexação]] | #4001328549 | página |
| 2 | [[P2 - Fluência de Dados BD#Matrizes, arrays e data frames]] | #4001328550 | página |
| 3 | [[P2 - Fluência de Dados BD#Matrizes, arrays e data frames]] | #4001080695 | página |
| 5 | [[P2 - Fluência de Dados BD#Gráficos, estatística e pacotes]] | #7271489077 | página |
| 6 | [[P2 - Fluência de Dados BD#Matrizes, arrays e data frames]] | #7108087463 | página |
| 7 | [[P2 - Fluência de Dados BD#Funções, laços e recursão]] | #7100953149 | página |
