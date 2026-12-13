---
tipo: caderno-estrategia
data: 2026-12-13
idCaderno: 909375664
caderno: "Estratégia RFB · 15. Correlação e Regressão Linear Si"
materia: Estatística
questoes: 25
banca: "FGV"
bancas: {"FGV": 25}
ano_min: 2008
ano_max: 2025
fiscal_pct: 36
fonte: "inbox/RFB/Estatistica/md/15. Correlação e Regressão Linear Si.md"
pontos: "[[Questoes/Cadernos/Estatística/Estratégia RFB - 15. Correlação e Regressão Linear Si]]"
---
# Caderno — Estratégia RFB · 15. Correlação e Regressão Linear Si

Questões FGV do PDF do curso (`inbox/RFB/Estatistica/md/15. Correlação e Regressão Linear Si.md`), gravadas por `PY/estrategia-caderno.py`. Não edite à mão: regerar sobrescreve. Gabarito do próprio PDF. O heading de cada questão está na tabela do fim (o /simulado e o /caderno só sorteiam as que estão nela; ⚠️ = depende de figura ou tem fórmula quebrada na extração, fora da tabela).

Questões: 25. No mapa de headings: 14.

## Coeficiente de Correlação Linear entre Dois Conjuntos de Dados (2)

### Q1 · #4002377290 · FGV Auditor Estadual de Controle - Contabilidade Pública e Finanças (CGE SP) 2025 · sem resposta

*Controladoria-Geral do Estado de São Paulo* · p. 35

Se X é uma variável aleatória e se Y = 2X + 3, então o coeficiente de correlação entre X e Y é igual a

- **A)** 0.
- **B)** 2/3.
- **C)** 1/2.
- **D)** 1. ✅
- **E)** 3/2.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Deseja-se o coeficiente de correlação entre
> e
> , com
> . Pela definição,
> Para a covariância, temos:
> Usando as propriedades
>  e
> , segue que:
> Para o desvio padrão de
> , temos:
> logo,
> Para a correlação, temos:
> desde que
>  (isto é, caso
>  não seja constante; caso contrário, a correlação fica indefinida).
> Portanto, o coeficiente de correlação entre
>  e
>  é 1.

### Q4 · #4001269962 · FGV Analista Judiciário - Área Administrativa - Estatístico (Poder Judiciário da União) 2022 · sem resposta

*Tribunal Regional do Trabalho da Paraíba (13ª Região)* · p. 40

X e Y são variáveis aleatórias tais que
E[ X ] = 5, E[ Y ] = 3, Var[X ] = 16, Var[ Y ] = 4, E[ XY ] = 10.
O coeficiente de correlação entre X e Y é igual a

- **A)** – 0,625. ✅
- **B)** – 0,240.
- **C)** 0,166.
- **D)** 0,348.
- **E)** 0,765.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> ​
> Valores de Y
> Total
> -2
> 0
> 2
> Valores de X
> -1
> 0,2
> 0,1
> 0,2
> 0,5
> 1
> 0,2
> 0,1
> 0,2
> 0,5
> Total
> 0,4
> 0,2
> 0,4
> 1
> ​
> E(X) =
> x.p(x)
> ∑
> E(X) = −1 × 0,5 + 1 × 0,5 = 0
> E(Y ) = −2 × 0,4 + 0 × 0,2 + 2 × 0,4 = 0
> Cov(X, Y ) = 0 −0 × 0 = 0
> 15. Correlação e Regressão Linear Simples
>
> O coeficiente de correlação entre X e Y é determinado pela divisão entre a covariância de X e Y e os desvios-padrões
> de X e de Y:
> A questão nos forneceu os valores das variâncias de X e de Y, então, podemos facilmente encontrar os valores dos
> desvios-padrões:
> A covariância é determinada pela seguinte expressão:
> Portanto, nosso coeficiente de correlação será:
> 15.2 Regressão Linear Simples
> A regressão simples é uma continuação do conceito de correlação/covariância. A regressão
> tenta explicar a relação de uma variável chamada dependente, usando outra variável chamada
> independente.
> Na regressão linear simples queremos calcular a expressão matemática que relaciona Y (variável
> dependente) em função de X (variável independente). Como estamos falando de regressão
> linear simples, trata-se da equação que representa uma reta. Essa equação pode ser escrita
> como:
> ρ =
> ​
> σ
> ​ × σ
> ​
> x
> y
> Cov(X, Y )
> σ
> ​ =
> x
> ​ =
> Var[X]
> ​ =
> 16
> 4
> σ
> ​ =
> y
> ​ =
> Var[Y ]
> ​ =
> 4
> 2
> Cov(X, Y ) = E[XY ] −E[X] × E[Y ]
> Cov(X, Y ) = 10 −5 × 3
> Cov(X, Y ) = −5
> ρ =
> ​
> 2 × 4
> −5
> ρ =
> ​
> 8
> −5
> ρ = −0,625
> 
> Para assistir ao vídeo correspondente, acesse o LDI.
> 
> Para assistir ao vídeo correspondente, acesse o LDI.
> Regressão Linear Simples
> y = m ∙x + b
> 15. Correlação e Regressão Linear Simples
>
> O coeficiente
>  é conhecido como taxa de variação ou coeficiente angular da reta. Esse
> coeficiente indica que uma função é crescente se
> ; decrescente se
> ; ou
> constante se
> . Para uma reta que passa pelos pontos
>  e
> , o coeficiente
> angular é expresso por:
> O coeficiente b é conhecido como coeficiente linear da reta e determina o ponto em que a
> reta intercepta o eixo .
> Vamos calcular a reta apresentada na figura abaixo, que passa pelos pontos (2, 7) e (4, 11).
> O coeficiente angular da reta
>  é o quociente entre a variação de
>  e a variação de
> .
> Podemos escolher qualquer um dos pontos como referência para o cálculo da variação, desde
> que tenhamos atenção na hora de aplicar os dados na fórmula. A ordem a ser considerada é
> sempre
>  e
> , em que
>  e
>  são as coordenadas do ponto tomado como
> referência. Assim, se adotarmos o ponto
>  como referência, teremos:
> Dessa forma, a equação da reta fica:
> Para calcular o valor de , podemos usar qualquer ponto da reta, a exemplo de (2, 7).
> […]

## (sem heading) (11)

### Q2 · #4001684359 · FGV Auditor Federal de Finanças e Controle - Econômico Financeira (STN) 2024 · sem resposta ⚠️ fórmula/texto misturado

*Secretaria do Tesouro Nacional* · p. 36

Considere duas variáveis aleatórias X e Y tais que E[ X ] = 5, Var[ X ] = 4, E[ Y ] = 4, Var[ Y ] = 9 e E [ XY ] = 18.

O coeficiente de correlação entre X e Y é, então, igual a

- **A)** - 1/2.
- **B)** - 1/3. ✅
- **C)** 0. X Y Y = 2X + 3 ρ ​ = X,Y ​. σ ​σ ​ X Y Cov(X, Y ) Cov(X, Y ) = Cov(X, 2X + 3). Cov(X, aX + b) = a Var(X) Cov(X, b) = 0 Cov(X, Y ) = 2Var(X). Y Var(Y ) = Var(2X + 3) = 2 Var(X) = 2 4Var(X), σ ​ = Y ​ = Var(Y ) ​ = 4Var(X) 2σ ​. X ρ ​ = X,Y ​ = σ ​ ⋅2σ ​ X X 2Var(X) ​ = 2Var(X) 2Var(X) 1, Var(X) > 0 X X Y 15. Correlação e Regressão Linear Simples
- **D)** 1/3.
- **E)** 1/2.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Para calcular o coeficiente de correlação entre duas variáveis aleatórias X e Y, precisamos usar a fórmula:
> onde:
>  é a covariância entre
>  e
> ;
>  é o desvio padrão de
> ;
>  é o desvio padrão de
> .
> Primeiro, vamos calcular a covariância
> . A covariância é dada por:
> Substituindo os valores fornecidos:
> Agora, precisamos dos desvios padrões de
>  e
> . O desvio padrão é a raiz quadrada da variância. Então, temos:
> Agora, podemos calcular o coeficiente de correlação
> :
> Portanto, o coeficiente de correlação entre
>  e
>  é
> .

### Q3 · #4001301504 · FGV Auditor Fiscal da Receita Estadual - Auditoria e Fiscalização (SEFAZ MG) 2023 · sem resposta ⚠️ figura/fórmula

*Secretaria de Estado da Fazenda de Minas Gerais* · p. 38

A tabela a seguir mostra a função de probabilidade conjunta de duas variáveis aleatórias
 e
:
Assim, por exemplo,
.
O coeficiente de correlação entre
 e
 é igual a
ρ
ρ = 0
ρ
X
Y
​
Valores de Y
-2
0
2
Valores de X
-1
0,2
0,1
0,2
1
0,2
0,1
0,2
​
P[X = 5; Y = 0] = 0, 1
X
Y
15. Correlação e Regressão Linear Simples

- **A)** 0. ✅
- **B)** 0,1.
- **C)** 0,2.
- **D)** 0,5.
- **E)** 1,0.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> O coeficiente de correlação é a razão entre a covariância e o produto dos desvios padrão das variáveis:
> Por sua vez, a covariância é a diferença entre a esperança do produto e o produto das esperanças:
> Para calcular E(X.Y), multiplicamos cada possível valor das variáveis pela probabilidade correspondente e somamos os
> produtos:
> Sabendo que X assume os valores -1 ou 1 e Y assume os valores -2, 0 ou 2, temos:
> Essas probabilidades constam na tabela da distribuição conjunta, fornecida:
> Para calcular as esperanças marginais, vamos primeiro obter as probabilidades marginais para todos os valores de cada
> variável:
> ρ(X, Y ) =
> ​
> σ
> ​.σ
> ​
> X
> Y
> Cov(X, Y )
> Cov(X, Y ) = E(X.Y ) −E(X).E(Y )
> E(X.Y ) =
> ​
> ​x
> ​.y
> ​.p(x
> ​, y
> ​)
> ∑i ∑j
> i
> j
> i
> j
> E(X.Y ) = (−1) × (−2) × P(X = −1, Y = −2) + (−1) × 0 × P(X = −1, Y = 0) + (−1) × 2 × P(X =
> −1, Y = 2) + 1 × (−2) × P(X = 1, Y = −2) + 1 × 0 × P(X = 1, Y = 0) + 1 × 2 × P(X = 1, Y = 2)
> E(X.Y ) = (−1) × (−2) × 0,2 + (−1) × 0 × 0,1 + (−1) × 2 × 0,2 + 1 × (−2) × 0,2 + 1 × 0 × 0,1 + 1 ×
> 2 × 0,2
> E(X.Y ) = 0,4 + 0 −0,4 −0,4 + 0 + 0,4 = 0
> 15. Correlação e Regressão Linear Simples
>
> A esperança marginal de X pode ser calculada como:
> E a esperança marginal de Y é:
> Logo, a covariância é:
> Consequentemente, o coeficiente de correlação também será igual a 0.

### Q5 · #4001622774 · FGV Técnico de Nível Superior - Estatístico - Estatística (TJ MS) 2024 · sem resposta ⚠️ fórmula/texto misturado

*Tribunal de Justiça do Estado de Mato Grosso do Sul* · p. 61

Em um modelo de regressão linear simples, o estimador de máxima verossimilhança para o coeficiente angular (inclinação)
é igual a:

- **A)** correlação (x,y) / desvio padrão (x);
- **B)** correlação (x,y) / variância (x);
- **C)** covariância (x,y) / correlação (x,y); ​ = ∂b ∂log  L ​ ​ Y ​ −a −bX ​ X ​ = σ2 1 ∑i=1 n ( i i) i 0. ​ b = ​ ​ X ​ − ∑i=1 n ( i X) 2 ​ X ​ − Y ​ − ∑i=1 n ( i X) ( i Y ) ​ a = − Y bX σ2 ​ = σ2 ​ ​ Y ​ − ​ = n 1 ∑i=1 n ( i Y ​i) 2 ​ ​ Y ​ −a −bX ​ n 1 ∑i=1 n ( i i)2 a Y X = 0 b Y X σ2 Questões Comentadas – FGV Regressão Linear Simples 15. Correlação e Regressão Linear Simples
- **D)** covariância (x,y) / desvio padrão (x);
- **E)** covariância (x,y) / variância (x). ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Em um modelo de regressão linear simples, o estimador de máxima verossimilhança para os coeficientes é o mesmo
> que o estimador de mínimos quadrados ordinários (MQO). Ambos os métodos fornecem os mesmos valores para os
> coeficientes de regressão sob as suposições clássicas do modelo de regressão linear. Nesse caso, o coeficiente angular
> (
> ) é calculado como a covariância entre  e  dividida pela variância de :

### Q6 · #4001582545 · FGV Analista Judiciário - Área Apoio Especializado - Especialidade Estatístico (TJ AP) 2024 · sem resposta ⚠️ figura

*Tribunal de Justiça do Estado do Amapá* · p. 62

Uma pesquisa realizada em motores de carros relacionou a cilindrada à sua potência, obtendo os resultados da tabela abaixo.
Potência (cavalos)                       Cilindrada (litros)
105__________________________________1,4
135__________________________________1,8
150__________________________________2,0
O valor da potência (em cavalos) estimada para um carro de 1.6 litro de cilindrada, ao se utilizar um modelo de regressão
linear simples pelo método dos mínimos quadrados ordinários, é:

- **A)** 110;
- **B)** 115;
- **C)** 120; ✅
- **D)** 125;
- **E)** 130.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> b
> ​1
> x
> y
> x
> b
> ​ =
> 1
> ​
> Var(x)
> Cov(x, y)
> 15. Correlação e Regressão Linear Simples
>
> GABARITO: LETRA C.
> Para encontrar a potência estimada para um carro de 1.6 litros de cilindrada usando um modelo de regressão linear
> simples pelo método dos mínimos quadrados ordinários, primeiro precisamos calcular os coeficientes da equação da
> reta de regressão.
> A equação da regressão linear simples é dada por:
> Onde
>  é a variável dependente (potência em cavalos);
>  é a variável independente (cilindrada em litros);
>  é o
> intercepto da reta de regressão;  é o coeficiente angular.
> Os coeficientes  e  podem ser calculados usando as fórmulas:
> Vamos calcular os coeficientes usando os dados fornecidos. Antes, teremos que descobrir os valores das médias de
> e
> :
> Agora vamos utilizar uma tabela auxiliar para calcular as demais informações necessárias:
> Assim, o coeficiente  será:
> O coeficiente  será:
> Y = a + bX
> Y
> X
> a
> b
> a
> b
> a =
> −
> Y
> bX
> b =
> ​
> ​ X
> ​ −
> ∑(
> i
> X)
> 2
> ​ X
> ​ −
> Y
> ​ −
> ∑(
> i
> X) (
> i
> Y )
> X
> Y
> =
> X
> ​ =
> n
> ​X
> ​
> ∑i=1
> n
> i
> ​ =
> 3
> 1,4 + 1,8 + 2,0
> ​ =
> 3
> 5,2
> 1,733
> =
> Y
> ​ =
> n
> ​Y
> ​
> ∑i=1
> n
> i
> ​ =
> 3
> 105 + 135 + 150
> ​ =
> 3
> 390
> 130
> Potência (
> )
> Y
> Cilindrada (
> )
> X
> ​
> X −X
> ​
> Y −Y
> ​
> X
> ​ −
> Y
> ​ −
> (
> i
> X) (
> i
> Y)
> ​
> X
> ​ −
> (
> i
> X)
> 2
> 105
> 1,4
> -0,333
> -25
> 8,333
> 0,111
> 135
> 1,8
> 0,067
> 5
> 0,333
> 0,004
> 150
> 2,0
> 0,267
> 20
> 5,333
> 0,071
> ∑
> 14
> 0,1866667
> b
> b =
> ​ =
> ​ X
> ​ −
> ∑(
> i
> X)
> 2
> ​ X
> ​ −
> Y
> ​ −
> ∑(
> i
> X) (
> i
> Y )
> ​ =
> 0,18666
> 14
> 75
> a
> a =
> −
> Y
> b
> =
> X
> 130 −(75) × 1,733 = 130 −130 = 0
> 15. Correlação e Regressão Linear Simples
>
> Portanto, a equação da reta será
> , bastando substituirmos
>  por 1,6:

### Q10 · #4001335445 · FGV Analista Tributário da Receita Federal do Brasil (RFB) 2023 · sem resposta ⚠️ fórmula

*Receita Federal do Brasil* · p. 66

ρ =
​
s
​ × s
​
x
y
cov(x, y)
cov(x, y)
s
0,5 =
​
5 × 10
cov(x, y)
0,5 =
​
50
cov(x, y)
cov(x, y) = 0,5 × 50
cov(x, y) = 25
=
b
​
var(x)
cov(x, y)
var(x) = s
​ =
x
2
52
=
b
​ =
52
25
​ =
25
25
1
a
a =
−
Y
bX
a = 20 −1 × 10
a = 10
a
b
15. Correlação e Regressão Linear Simples

Uma reta de regressão linear simples foi obtida a partir do modelo
Y = aX + β  + e
pelo método de mínimos quadrados usual e mostrou as seguintes estimativas dos coeficientes: a = 3,4 e b = 0,5; além disso,
obteve-se um coeficiente de correlação amostral igual a 0,9.
Com base nesses dados, avalie se as afirmativas a seguir estão corretas.
I. A porcentagem da variação total dos dados que é explicada pela regressão é menor do que 60%.
II. A reta de regressão obtida ajusta bem o modelo.
III. O intercepto a = 3,4 mostra que a valor grandes de x correspondem valores grandes de y.
Está correto o que se afirma em

- **A)** I, apenas.
- **B)** II, apenas. ✅
- **C)** I e III, apenas.
- **D)** II e III, apenas.
- **E)** I e II, apenas.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Analisando as afirmativas, temos:
> I - O coeficiente de determinação mede a qualidade do ajuste proporcionado pela reta de regressão. Ele determina a
> parcela da variação total de
>  que é explicada pelo modelo de regressão, sendo calculado pela fórmula:
> O valor do coeficiente de correlação foi dado na questão, assim, basta fazermos:
> Ou seja, é maior que 60%. Logo, a afirmação I está errada.
> II – Quanto à análise feita pelo coeficiente de determinação, sabemos que quanto mais próximo o coeficiente estiver
> de 1, mais forte será a correlação entre as variáveis. Implica dizer que grande parte da variação de
>  é explicada pela
> modelo de regressão linear, ou seja, a reta de regressão é capaz de explicar as diferenças entre os valores observados (
> ) e a média (
> ). Ora, o valor do coeficiente foi de 0,81, ou seja, podemos afirmar que a reta se ajusta bem ao
> modelo. Portanto, a afirmativa está correta.
> III – O modelo de regressão dado é:
> O intercepto do modelo é o termo independente que, nesse caso, é dado por
> , ou seja, o intercepto é
> .
> Portanto, a afirmativa está errada.
> Y
> R =
> 2
> ​
> SQT
> SQM
> R =
> 2
> 0,9 =
> 2
> 0,81 ⟹81%
> Y
> Y
> ​i
> Y
> Y = αX + β + e
> β
> b = 0,5
> 15. Correlação e Regressão Linear Simples
>
> Portanto, apenas a afirmativa II está correta.

### Q12 · #4001328545 · FGV Auditor de Controle Externo - Estatística (TCE ES) 2022 · sem resposta ⚠️ fórmula

*Tribunal de Contas do Estado do Espírito Santo* · p. 68

Um modelo de regressão linear foi utilizado para relacionar 30 observações da variável dependente 𝑌 com a variável
independente 𝑋₁.
O coeficiente angular estimado foi de -0,10, com erro padrão igual a 0,01. O valor da soma dos quadrados totais foi 32.
A variância residual do modelo foi de:

- **A)** 0,01;
- **B)** 0,10;
- **C)** 0,25; R = ​ ​ SQT SQM Y R = 2 ​ SQT SQM R = 2 0,756 ≅ 2 0,57 15. Correlação e Regressão Linear Simples ✅
- **D)** 0,35;
- **E)** 0,40.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Para responder essa questão, precisaremos de todas as informações fornecidas no enunciado. Primeiro, temos que
> saber que o erro padrão do coeficiente angular é igual:
> Manipulando essa expressão, podemos verificar que:
> Como
>  é igual à soma dos quadrados dos resíduos, podemos dizer que:
> Agora, vamos usar a relação da soma dos quadrados totais, cujo valor foi fornecido no enunciado:
> A soma dos quadrados do modelo pode ser calculada a partir parâmetro
> , por meio da expressão:
> Voltando à soma dos quadrados totais, temos que:
> s
> ​
> ​
> =
> (β1)
> ​ =
> ​
> (n −2)
> ​ x
> ​ −
> ​
> ∑i=1
> n
> (
> i
> xi)2
> ​ y
> ​ −
> ​
> ​
> ∑i=1
> n
> ( i
> yi)2
> 0,01
> ​
> =
> (
> ​
> (n −2)
> ​ x
> ​ −
> ​
> ∑i=1
> n
> (
> i
> xi)2
> ​ y
> ​ −
> ​
> ​
> ∑i=1
> n
> ( i
> yi)2
> )
> 2
> (0,01)2
> ​ =
> (n −2)
> ​ x
> ​ −
> ​
> ∑i=1
> n
> (
> i
> xi)2
> ​ y
> ​ −
> ​
> ​
> ∑i=1
> n
> ( i
> yi)2
> (0,01)2
> ​ y
> ​ −
> ​
> ​
> =
> ∑i=1
> n
> ( i
> yi)2
> (0,01) (n −
> 2
> 2)
> ​ x
> ​ −
> ​
> ∑i=1
> n
> (
> i
> xi)2
> ​ y
> ​ −
> ​
> ​
> ∑i=1
> n
> ( i
> yi)2
> SQR = (0,01) (n −
> 2
> 2)
> ​ x
> ​ −
> ​
> ∑i=1
> n
> (
> i
> xi)2
> SQR = (0,01) (30 −
> 2
> 2)
> ​ x
> ​ −
> ​
> ∑i=1
> n
> (
> i
> xi)2
> SQR = (0,01) (28)
> ​ x
> ​ −
> ​
> 2
> ∑i=1
> n
> (
> i
> xi)2
> SQR = 0,0028
> ​ x
> ​ −
> ​
> ∑i=1
> n
> (
> i
> xi)2
> SQT = SQR + SQM = 32
> ​
> ​
> β1
> SQM =
> ​
> ​
> ×
> (β1)
> 2
> ​ x
> ​ −
> ​
> ∑i=1
> n
> (
> i
> xi)2
> SQM = (−0,1) ×
> 2
> ​ x
> ​ −
> ​
> ∑i=1
> n
> (
> i
> xi)2
> SQM = 0,01 ×
> ​ x
> ​ −
> ​
> ∑i=1
> n
> (
> i
> xi)2
> 15. Correlação e Regressão Linear Simples
>
> Por fim, a variância residual do modelo é igual ao quadrado médio dos resíduos
> Já derivamos uma expressão similar a essa no início da resolução. Vamos relembrar:
> Logo,

### Q14 · #62861412 · FGV Analista Legislativo - Especialidade: Estatística (ALE-RO) 2018 · sem resposta ⚠️ fórmula

*Assembleia Legislativa do Estado de Rondônia* · p. 71

Se
 são as estimativas por mínimos quadrados de
respectivamente, então seus valores são
dados por

- **A)** 
- **B)** 
- **C)** 
- **D)**  ✅
- **E)** 

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> ​
> ​ =
> β1
> ​
> ​ X
> ​ −n ×
> ∑i=1
> n
> (
> i
> 2)
> X
> 2
> ​ X
> ​Y
> ​ −n ×
> ×
> ∑i=1
> n
> (
> i
> i)
> X
> Y
> ​
> ​ =
> β1
> ​ =
> 300 −20 ×
> ​
> (20
> 60)
> 2
> 510 −20 ×
> ​
> ×
> ​
> (20
> 60)
> (20
> 90)
> ​ =
> 300 −180
> 510 −270
> ​ =
> 120
> 240
> 2
> ​ =
> y
> x +
> a
> b
> ( , )
> x y
> ​
> ​ =
> β0
> ​
> −
> (20
> 90)
> 2
> ​
> =
> (20
> 60)
> 4,5 −6 = −1,5
> 15. Correlação e Regressão Linear Simples
>
> GABARITO: LETRA D.
> Dado o modelo de regressão linear apresentado a seguir:
> Temos que os estimadores de mínimos quadrados (EMQ) são calculados por meio das seguintes expressões:

### Q17 · #1601213900 · FGV Técnico Superior Especializado - Estatística (DPE RJ) 2014 · sem resposta ⚠️ fórmula

*Defensoria Pública do Estado do Rio de Janeiro* · p. 75

Considere a equação de regressão Yᵢ = α + β.Xᵢ + εᵢ, onde Y e X são as variáveis explicada e explicativa, respectivamente, ε é o
erro aleatório e α e β os parâmetros a estimar. São supostos válidos todos os pressupostos clássicos do Modelo de Regressão
​ =
β
​
​ PC
​ −n ×
∑i=1
n
(
i
2)
PC
2
​ PC
​NS
​ −n ×
×
∑i=1
n
(
i
i)
PC
NS
​ =
β
​
72.000 −20 × 402
12.000 −20 × 40 × 10
​ =
β
​ =
40.000
4.000
0,1
=
α
−
NS
​
​ ×
β1
PC
=
α
10 −0,1 × 40
=
α
6
NS = 6 + 0,1 × PC
PC = 40
NS = 6 + 0,1 × 40 = 10.
r =
​
​
Y
​ −n ×
∑i=1
n
i
2
(Y )
2
​×
​ X
​ × Y
​ −
×
​Y
​
β
[∑i=1
n
(
i
i)
X
∑i=1
n
i]
r =
​
​
18.000 −20 × 102
0,1 × [12.000 −40 × 200]
r =
​
​
16.000
0,1 × 4.000
r ≅0,158
15. Correlação e Regressão Linear Simples

Linear Simples (MRLS). Além disso, para determinada amostra de pares (X,Y), foram calculadas as estatísticas ρ(X,Y) = 0,8,
 = 6,
 = 15, DP(X) = 2. Portanto, a partir do método de Mínimos Quadrados Ordinários os estimadores de α e β são

- **A)** 2 e 3.
- **B)** 3 e 2. ✅
- **C)** -9 e 4.
- **D)** 4 e -9.
- **E)** 6 e 1,5.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Como vimos, o coeficiente de correlação entre as variáveis X e Y também pode ser expresso da seguinte forma:
> O enunciado nos informou que
> ,
>  e
> . Daí, podemos deduzir que:
> A partir da covariância já podemos encontrar o coeficiente
>  estimado pelo método dos mínimos quadrados:
> Nesse momento, já poderíamos assinalar a resposta correta (Letra B). Contudo, vamos ver o cálculo do intercepto
> (coeficiente
> ). Para tanto, devemos lembrar que a reta de regressão estimada pelo método dos mínimos quadrados
> sempre passa pelo ponto (
> ). Desse modo,
> .
> ρ(X, Y ) =
> ​
> σ
> ​ × σ
> ​
> X
> Y
> Cov(X, Y )
> ρ(X, Y ) = 0,8 σ
> ​ =
> Y
> 5
> σ
> ​ =
> X
> 2
> ρ(X, Y ) =
> ​
> σ
> ​ × σ
> ​
> X
> Y
> Cov(X, Y )
> 0,8 =
> ​
> 5 × 2
> Cov(X, Y )
> Cov(X, Y ) = 8
> ​β
> ​ =
> β
> ​
> σ
> ​
> X
> 2
> Cov(X, Y )
> ​ =
> β
> ​
> 22
> 8
> ​ =
> β
> 2.
> α
> ,
> X Y
> =
> Y
> +
> α
> ​βX
> 15 =
> +
> α
> 2 × 6
> =
> α
> 3
> 15. Correlação e Regressão Linear Simples

### Q19 · #32882634 · FGV Auditor Fiscal da Receita Estadual (SEFAZ RJ) 2011 · sem resposta ⚠️ figura/fórmula

*Secretaria de Estado da Fazenda do Rio de Janeiro* · p. 77

A tabela abaixo mostra os valores de duas variáveis, X e Y.
X      Y
4     4.5
4       5
E(ε) = 0
E(ε
​) =
i
0
E(y∣X = x) = β
​ +
0
β
​x
1
y
β
​ +
0
β
​x
1
β
​1
β
​0
​
​
β1
​
​
β0
15. Correlação e Regressão Linear Simples

3       5
2      5.5
Sabe-se que:
ΣX = 13
ΣY = 20
ΣXY = 64
ΣX² = 45
(ΣX)²= 169
O valor de b na regressão simples Y = a + bX é

- **A)** 11/5.
- **B)** –3/8.
- **C)** –4/11. ✅
- **D)** –4/17.
- **E)** –11/65.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Primeiro calculamos as médias de X e de Y:
> O valor de  é calculado pela seguinte relação:
> Multiplicando numerador e denominador por 4, temos:
> =
> X
> ​ =
> n
> ​X
> ∑
> 134 = 3,25
> =
> Y
> =
> n
> Y
> ∑
> ​ =
> 4
> 20
> 5
> b
> b =
> ​
> X −n × (
> )
> ∑
> 2
> X
> 2
> XY −n ×
> ×
> ∑
> X
> Y
> b =
> ​
> 45 −4 × 3, 252
> 64 −4 × 3, 25 × 5
> b =
> ​
> 45 −42, 25
> 64 −65
> b = −
> ​
> 2, 75
> 1
> b = −
> ​
> 11
> 4
> 15. Correlação e Regressão Linear Simples

### Q20 · #4000655875 · FGV Analista Legislativo - Área Comunicação Social, Eventos e Contatos - Especialidade Estatístico (SF) 2008 · sem resposta ⚠️ figura

*Senado Federal* · p. 79

A figura a seguir representa o diagrama de dispersão de dez pontos
 e a reta de regressão ajustada pelo método de
mínimos quadrados dada por Y = 0, 42 + 2, 45 X. Quanto ao ponto de coordenadas X=8 e Y=8, pode-se afirmar que ele:

- **A)** é o ponto com maior desvio da reta de regressão.
- **B)** é um ponto influente nessa regressão. ✅
- **C)** é um dado legítimo que indica a relação linear entre X e Y.
- **D)** indica que o modelo é provavelmente heterocedástico.
- **E)** é uma observação incorreta que deve ser eliminada da análise.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Vamos analisar cada alternativa:
> Letra A: Errada. Um desvio é representado pela distância vertical de um ponto até a reta de regressão. No caso do
> ponto em destaque, está representado pela reta vermelha tracejada.
> 15. Correlação e Regressão Linear Simples
>
> Letra B: Correta. Caso o ponto X = 8 e Y = 8 fosse desconsiderado na regressão, a reta de regressão seria algo como
> a reta verde. Isso indica que o ponto em questão tem forte influência na regressão.
> Letra C: Errada. Um ponto qualquer de um conjunto de dados não diz nada sobre a linearidade ou não da relação
> entre duas variáveis. O que vai determinar a natureza dessa relação é o conjunto de dados como um todo. E a relação
> depende de cada caso.
> Letra D: Errada. Não há dados suficiente para dizermos que ocorre heterocedasticidade. Para isso, é necessário fazer
> alguns testes de homocedasticidade, uma análise da normalidade dos resíduos.
> Letra E: Errada. Não podemos afirmar que se trata de uma medição incorreta. Existem testes específicos para a
> detecção de outliers em um conjunto de dados, entretanto, não significa que o dado é incorreto.
> 15. Correlação e Regressão Linear Simples
>
> 15.3 Análise de Variância da Regressão
> A estratégia que adotamos para verificar se compensa ou não utilizar um modelo de regressão
> linear,
> , é observar a redução no resíduo (desvio) quando comparado com
> um modelo aproximadamente uniforme
> .
> Se a redução é muito pequena, significa dizer que os dois modelos são praticamente
> equivalentes. Isso ocorre quando a inclinação
>  for zero ou um valor muito pequeno, não
> compensando usar um modelo mais complexo. Assim, estamos interessados em testar a
> hipótese:
> Se a hipótese nula é aceita, concluímos que não existe relação linear significativa entre as
> variáveis 𝑋 e 𝑌.
> O resultado da análise de variância da regressão é uma tabela que resume várias medidas
> usadas no teste de hipóteses anterior. Para montar a tabela de análise de variância (ANOVA),
> precisamos conhecer: os graus de liberdade, as somas dos quadrados e os quadrados médios do
> modelo, dos resíduos (erros ou desvios) e total.
> A seguir, veremos como construir a tabela de análise de variância da regressão.
> O número total de graus de liberdade de uma amostra de tamanho 𝑛 é:
> Como vimos anteriormente, a equação de regressão possui apenas dois parâmetros (
> ).
> Portanto, o número de graus de liberdade do modelo é:
> Agora, temos que descobrir o número de graus de liberdade dos resíduos. Para isso, utilizamos
> […]

### Q21 · #4001582599 · FGV Analista Judiciário - Área Apoio Especializado - Especialidade Estatístico (TJ AP) 2024 · sem resposta ⚠️ fórmula/texto misturado

*Tribunal de Justiça do Estado do Amapá* · p. 100

Suponha que foram calculados a soma quadrática total (SQT), a soma quadrática explicada (SQE) e a soma quadrática dos
resíduos (SQR) de uma regressão.

A partir disso, o cálculo da medida que representa o coeficiente de determinação R² é dado por:

- **A)** 1 - SQE / SQT;
- **B)** SQE / SQT; ✅
- **C)** SQR / SQT;
- **D)** SQE / SQR; QMT = ​ n −1 SQT F F = ∗ ​ QMR QMM F > ∗ F ​ cr tico ıˊ F < ∗ F ​ cr tico ıˊ Fonte de Variação Graus de Liberdade Soma dos Quadrados Quadrados Médios Estatística F (Razão F) Modelo 1 SQM QMM = ​ 1 SQM F = ∗ ​ QMR QMM Resíduos n −2 SQR QMR = ​ n −2 SQR Total n −1 SQT QMT = ​ n −1 SQT Questões Comentadas – FGV Análise de Variância da Regressão 15. Correlação e Regressão Linear Simples
- **E)** SQT / SQE.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> O coeficiente de determinação
>  é definido como a proporção da variabilidade total da variável dependente que é
> explicada pela regressão. Matematicamente, é calculado como:
> em que SQE é a soma quadrática explicada, que representa a variabilidade explicada pelo modelo de regressão; e SQT
> é a soma quadrática total, que representa a variabilidade total da variável dependente.

## Análise de Resíduos e Diagnóstico dos Pressupostos (12)

### Q7 · #4001582591 · FGV Analista Judiciário - Área Apoio Especializado - Especialidade Estatístico (TJ AP) 2024 · sem resposta

*Tribunal de Justiça do Estado do Amapá* · p. 64

Sejam (
), (
), ..., (
), os dados da modelagem de uma  regressão linear simples
 obtida
pelo método dos mínimos quadrados.
É correto afirmar que:

- **A)** o estimador de beta é dado pela covariância entre e dividido pela variância de ; ✅
- **B)** o estimador de beta é dado pela covariância entre e dividido pela variância de ;
- **C)** o estimador de alfa pode ser definido a partir da média de somada com o estimador de beta multiplicado pela média de ;
- **D)** a estimativa de alfa pode ser interpretada como o coeficiente angular da equação da reta no plano cartesiano bidimensional;
- **E)** a estimativa de beta pode ser interpretada como o coeficiente linear ou intercepto da equação da reta no plano cartesiano bidimensional.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> De acordo com o modelo de regressão linear, podemos afirmar que o estimador de beta é dado pela covariância entre
> X e Y dividido pela variância de X:
> Além disso, o estimador de alfa pode ser definido a partir da média de Y subtraída do estimador de beta multiplicado
> pela média de X;
> Y = 75X
> X
> Y = 75X = 75 × 1,6 = 120
> x
> ​, y
> ​
> 1
> 1
> x
> ​, y
> ​
> 2
> 2
> x
> ​, y
> ​
> n
> n
> Y =
> i
> α + βX
> ​ +
> i
> ε
> ​i
> X
> Y
> X
> X
> Y
> Y
> Y
> X
> X
> Y
> X
> b =
> ​ =
> ​ X
> ​ −
> ∑(
> i
> X)
> 2
> ​ X
> ​ −
> Y
> ​ −
> ∑(
> i
> X) (
> i
> Y )
> ​ =
> ​
> n
> ​ X
> ​ −
> ∑(
> i
> X)
> 2
> ​
> n
> ​ X
> ​ −
> Y
> ​ −
> ∑(
> i
> X) (
> i
> Y )
> ​
> Var(X)
> Cov(X, Y )
> 15. Correlação e Regressão Linear Simples

### Q8 · #4001377815 · FGV Analista Econômico Financeiro - Gestão Estatística (BANESTES) 2023 · sem resposta

*Banco do Estado do Espírito Santo* · p. 65

Quando se ajusta um modelo de Regressão Linear Simples no qual y é a variável a explicar e x é a variável explicativa, se r é
o valor do coeficiente de correlação entre x e y, assinale a afirmativa correta.

- **A)** Não existe relação entre r e o coeficiente de determinação R² da regressão.
- **B)** O valor de r depende do ângulo formado pela reta de regressão de y contra x com o eixo horizontal.
- **C)** Se r for igual a zero, não existe nenhum tipo de dependência entre x e y.
- **D)** r pode assumir qualquer valor real entre -∞ e +∞.
- **E)** Quanto mais próximo r estiver de +1 ou de -1, mais próximos os pontos estarão da reta de regressão. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> O coeficiente de correlação pode assumir quaisquer valores entre 1 e -1. Assim, quanto mais próximo o coeficiente
> estiver de 0, menor será a relação linear entre as duas variáveis. Por sua vez, quanto mais próximo estiver de (1 ou -1),
> maior será a relação linear entre as duas variáveis.

### Q9 · #4001371961 · FGV Auditor do Estado - Economia (CGE SC) 2023 · sem resposta

*Controladoria-Geral do Estado de Santa Catarina* · p. 65

Considere o modelo de regressão linear simples:
yᵢ= a + bxᵢ + uᵢ,
em que y é a variável dependente, x é a variável explicativa, a é o intercepto, b é o coeficiente de inclinação e u, o termo
aleatório do modelo.
A partir de uma amostra aleatória, obtém-se as seguintes informações:
𝑥̅= 10, 𝑦̅ = 20, 𝐶𝑜𝑟𝑟(𝑥, 𝑦) = 0,5, 𝑠𝑥 = 5 e 𝑠𝑦 = 10.
Assim, os estimadores dos parâmetros a e b que minimizam a soma dos quadrados dos resíduos são, respectivamente, iguais a

- **A)** 30 e 1.
- **B)** - 20 e 4.
- **C)** 0 e 2.
- **D)** 10 e 1. ✅
- **E)** 17,5 e 0,25.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Uma das maneiras de se determinar o coeficiente de correlação é por meio da fórmula:
> em que
>  representa a covariância entre x e y; e
>  representa o desvio padrão da variável aleatória. O
> enunciado nos forneceu os valores da correlação e do desvio padrão, então, aplicando a fórmula, descobrimos que:
> O estimador do coeficiente b é dado por:
> Já temos o valor da covariância que é igual a 25. Como a variância é o desvio padrão ao quadrado então temos:
> Substituindo na fórmula, obtemos:
> O valor de  é calculado por:
> Portanto, os valores de  e  são, respectivamente, 10 e 1.

### Q11 · #4001336042 · FGV Auditor Fiscal da Receita Federal do Brasil (RFB) 2023 · sem resposta

*Receita Federal do Brasil* · p. 68

Numa regressão linear simples, verificou-se um coeficiente de correlação amostral igual a 0,756. Nesse caso, o coeficiente
de determinação é aproximadamente igual a

- **A)** 0,48.
- **B)** 0,51.
- **C)** 0,54.
- **D)** 0,57. ✅
- **E)** 0,60.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> O coeficiente de correlação linear é calculado pela expressão:
> Já o coeficiente de determinação mede a qualidade do ajuste proporcionado pela reta de regressão. Ele determina a
> parcela da variação total de
>  que é explicada pelo modelo de regressão, sendo calculado pela fórmula:
> Ora, se já temos o valor de R, basta calcularmos R²:

### Q13 · #4001432758 · FGV Analista de Pesquisa Energética - Petróleo/Abastecimento (EPE) 2022 · sem resposta

*Empresa de Pesquisa Energética* · p. 70

Considere o modelo de regressão linear simples, a seguir.
Para uma amostra de 20 observações, foram obtidos os seguintes resultados:
Os estimadores de mínimos quadrados do modelo são, respectivamente,

- **A)** –1,5 e 0,5.
- **B)** –1,5 e 2. ✅
- **C)** –4,5 e 3.
- **D)** 0,5 e 0,5.
- **E)** 0,5 e 2.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> O coeficiente angular da reta de regressão é estimado por
> Substituindo os valores fornecidos no enunciado, temos:
> Segundo o método dos mínimos quadrados, a reta de regressão sempre passa pelo ponto formado pela média das
> variáveis dependente e independente. Ou seja, se
> é a reta de regressão, então o ponto
>  pertence a ela.
> Assim, temos que:

### Q15 · #62867563 · FGV Analista Legislativo - Especialidade: Estatística (ALE-RO) 2018 · sem resposta

*Assembleia Legislativa do Estado de Rondônia* · p. 72

Se
é a reta ajustada pela regressão e se
é o resíduo da observação
 avalie as afirmativas a seguir.
Está correto o que se afirma em

- **A)** I, apenas.
- **B)** I e II, apenas.
- **C)** I e III, apenas.
- **D)** II e III, apenas.
- **E)** I, II e III. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Y
> ​ =
> i
> ​
> ​ +
> β0
> ​ X
> ​ +
> β1
> i
> ε
> ​.
> i
> ​
> ​ =
> β1
> ​ =
> ​ X
> ​ −n ×
> ∑i=1
> n
> (
> i
> 2)
> X
> 2
> ​ X
> ​Y
> ​ −n ×
> ×
> ∑i=1
> n
> (
> i
> i)
> X
> Y
> ​
> ​[ X
> ​ −
> ]
> ∑i=1
> n
> (
> i
> X)
> 2
> ​[ X
> ​ −
> × Y
> ​ −
> ]
> ∑i=1
> n
> (
> i
> X)
> (
> i
> Y )
> ​
> ​ =
> β0
> ​ −
> n
> ​Y
> ​
> ∑i=1
> n
> i
> ​
> ​
> ​ =
> β1
> n
> ​x
> ​
> ∑i=1
> n
> i
> −
> Y
> ​
> ​
> β1X
> 15. Correlação e Regressão Linear Simples
>
> O próprio enunciado nos disse que os resíduos correspondem às diferenças entre os valores observados,
> , e os
> correspondentes valores ajustados,
> :
> Essa medida é importante porque nos permite verificar o ajuste do modelo.
> A principais propriedades do método dos mínimos quadrados são:
> i) a soma dos resíduos é sempre nula:
> Para confirmar isso, basta substituirmos os estimadores de mínimos quadrados
> Da terceira propriedade, temos que:
> Substituindo na expressão anterior, temos:
> ii) a soma dos valores observados
>  é igual à soma dos valores ajustados
> .
> Decorre exatamente do item anterior, pois:
> iii) A reta de regressão de mínimos quadrados passa pelo ponto (
> ).
> Realmente,
> com
> . Assim, a reta de regressão ajustada é dada por
> Y
> ​i
> ​
> Y i
> e
> ​ =
> i
> Y
> ​ −
> i
> ​ =
> Y i
> Y
> ​ −
> i
> (
> ​
> ​ +
> β0
> ​
> ​x
> ​)
> β1
> i
> ​e
> ​ =
> ∑i=1
> n
> i
> ​ Y −
> ​
> =
> ∑i=1
> n
> (
> i
> Y i)
> 0
> ​e
> ​ =
> ∑i=1
> n
> i
> ​Y
> ​ −
> ∑i=1
> n
> i
> n
> ​
> ​ −
> β0
> ​
> ​
> ​x
> ​
> β1 ∑i=1
> n
> i
> =
> Y
> ​
> ​ +
> β0
> ​
> ​
> β1x
> ​
> ​ =
> β0
> −
> Y
> ​
> ​
> β1x
> ​e
> ​ =
> ∑i=1
> n
> i
> ​Y
> ​ −
> ∑i=1
> n
> i
> n
> −
> ​
> ​
> −
> (Y
> β1x)
> ​
> ​
> ​x
> ​
> β1 ∑i=1
> n
> i
> ​e
> ​ =
> ∑i=1
> n
> i
> ​Y
> ​ −
> ∑i=1
> n
> i
> n
> +
> Y
> n
> ​
> ​ −
> β1x
> ​
> ​
> ​x
> ​
> β1 ∑i=1
> n
> i
> ​e
> ​ =
> ∑i=1
> n
> i
> n
> −
> Y
> n
> +
> Y
> n
> ​
> ​ −
> β1x
> n
> ​
> ​
> =
> β1x
> 0
> Y
> ​i
> ​
> Y
> ​i
> ​Y
> ​ =
> ∑i=1
> n
> i
> ​
> ​
> ∑i=1
> n
> Y
> ​i
> ​e
> ​ =
> ∑i=1
> n
> i
> ​ Y −
> ​
> =
> ∑i=1
> n
> (
> i
> Y i)
> 0
> ​Y
> ​ −
> ∑i=1
> n
> i
> ​
> ​ =
> ∑i=1
> n
> Y i
> 0
> ​Y
> ​ =
> ∑i=1
> n
> i
> ​
> ∑i=1
> n
> Y
> ,
> X Y
> Y
> ​ =
> i
> β
> ​ +
> 0
> β
> ​x
> ​ +
> 1
> i
> ε
> ​ =
> i
> β
> ​ +
> 0
> β
> ​(x
> ​ −
> 1
> i
> ) +
> x
> β
> ​ +
> 1x
> ε
> ​i
> = β
> ​ + β
> ​
> +
> (
> 0
> 1x)
> β
> ​ x
> ​ −
> +
> 1 (
> i
> x)
> ε
> ​ =
> i
> β
> ​ +
> 0∗
> β
> ​ x
> ​ −
> +
> 1 (
> i
> x)
> ε
> ​,
> i
> β
> ​ =
> 0
> ∗
> β
> ​ +
> 0
> β
> ​1x
> =
> Y
> ​ +
> β0
> ∗
> ​
> ​ x
> ​ −
> =
> β1 (
> i
> x)
> ​
> ​ +
> β0
> ​
> ​ +
> β1x
> ​
> ​ x −
> β1 (
> i
> x)
> 15. Correlação e Regressão Linear Simples
>
> Logo, no ponto
> , temos que:
> Portanto, temos que a reta ajustada passa por (
> ).
> Dessa forma, todos os itens estão corretos.

### Q16 · #1982767756 · FGV Analista Técnico - Estatística (MP BA) 2017 · sem resposta

*Ministério Público do Estado da Bahia* · p. 74

Com o objetivo de realizar uma projeção sobre a necessidade de novos servidores para o Ministério Público, foi elaborado um
modelo de regressão associando o número de procedimentos em curso e a variável de interesse. A equação do modelo é:
NSᵢ = α + β. PCᵢ + εᵢ
onde NS é o número de novos servidores e PC a quantidade de procedimentos em curso.
Através de uma amostra representativa (n=20), em diversas unidades no MP, foram obtidas as seguintes estatísticas:
Com base no modelo e nas estatísticas, é correto afirmar que:

- **A)** ainda que o número de procedimentos não sofra incrementos, novos servidores serão necessários a cada período;
- **B)** se o número de procedimentos sofrer um incremento de 40 unidades, serão necessários mais oito novos servidores;
- **C)** as estimativas de MQO são ; ✅
- **D)** a correlação entre o volume de procedimentos e o número de novos servidores é 0,7, comprovando a qualidade do modelo;
- **E)** sendo estimativa de β positiva, o número de funcionários do MP deverá crescer a uma taxa de 10% ao período.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Em uma regressão linear na forma
> , os estimadores mínimos quadrados são dados pelas relações:
> em que
>  e
> .
> =
> −
> ​
> ​
> +
> (Y
> β1x)
> ​
> ​ +
> β1x
> ​
> ​ x
> ​ −
> =
> β1 (
> i
> x)
> +
> Y
> ​
> ​ x
> ​ −
> .
> β1 (
> i
> x)
> x
> ​ =
> i
> X
> =
> Y
> +
> Y
> ​
> ​ x
> ​ −
> =
> β1 (
> i
> x)
> .
> Y
> ,
> X Y
> Y
> ​ =
> i
> +
> α
> ​X
> ​ +
> β
> i
> ε
> ​.
> i
> ​
> ​ =
> β1
> ​
> ​ X
> ​ −n ×
> ∑i=1
> n
> (
> i
> 2)
> X
> 2
> ​ X
> ​Y
> ​ −n ×
> ×
> ∑i=1
> n
> (
> i
> i)
> X
> Y
> ​
> ​ =
> β0
> −
> Y
> ​
> ​
> β1X
> =
> X
> ​
> n
> ​X
> ​
> ∑i=1
> n
> i
> =
> Y
> ​
> n
> ​Y
> ​
> ∑i=1
> n
> i
> 15. Correlação e Regressão Linear Simples
>
> Utilizando as fórmulas acima, temos que:
> Dessa forma, o modelo de regressão será:
> Assim, podemos concluir que a alternativa correta é a Letra C.
> Vejamos agora as demais alternativas:
> Letra A: Errada. A demanda inicial não necessariamente será a mesma a cada período.
> Letra B: Errada. Tomando
>  no modelo de regressão, teremos:
> Letra D: Errada. O coeficiente de correlação é dado pela relação:
> Substituindo os valores fornecidos, temos:
> Letra E: Errada. Deverá crescer a uma taxa de 10% para cada procedimento novo.

### Q18 · #4000671556 · FGV Consultor Legislativo - Assessoramento em Orçamentos (SF) 2011 · sem resposta

*Senado Federal* · p. 77

Um modelo probabilístico de primeira ordem, ou seja, de regressão linear pode ser representado da seguinte forma: 𝑦 = β₀ + β₁
𝑥 + = ε . Com base nessa equação, avalie as afirmativas a seguir:
I. Neste modelo, pode-se sempre assumir que ε , o componente de erro aleatório, seja um ruído branco.
II. Uma vez que o valor esperado do erro, E(ε) , nem sempre será igual a zero, não é correto afirmar que o valor esperado de
y, E (y), será igual ao seu componente determinístico, β₀ +β₁ 𝑥 .
 III. Os símbolos gregos  β₀ e  β₁ são parâmetros populacionais que somente serão conhecidos se tiver acesso às medidas de
toda a população de (x, y).
Assinale:

- **A)** se apenas as afirmativas I e II forem verdadeiras.
- **B)** se apenas as afirmativas I e III forem verdadeiras. ✅
- **C)** se apenas as afirmativas II e III forem verdadeiras.
- **D)** se todas as afirmativas forem verdadeiras.
- **E)** se nenhuma afirmativa for verdadeira.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Vamos analisar cada um dos itens:
> I. Correto. O modelo de regressão linear supõe que o erro segue uma distribuição normal com média zero, o que
> caracteriza ser chamado de ruído branco. Por isso, tem-se que
> .
> II. Incorreto. No modelo de regressão linear, assume-se que os resíduos têm distribuição com média zero:
> .
> Sendo assim,
> ,
> ou seja, o valor esperado de  é igual a
> .
> III. Correto. O coeficiente de inclinação
>  e o intercepto
>  são de fato parâmetros populacionais e, portanto,
> desconhecidos. Os estimadores
>  e
>  são utilizados no modelo de regressão linear para o melhor ajuste entre
> valores observados e valores esperados.

### Q22 · #4001080568 · FGV Analista de Dados e Pesquisas (MP SC) 2022 · sem resposta

*Ministério Público do Estado de Santa Catarina* · p. 102

É possível que o comportamento das bolsas de valores em determinado mês prediga o seu comportamento o ano inteiro.
Considere que a variável explicativa X seja a variação percentual do índice da bolsa em janeiro e que a variável de resposta Y
seja a variação desse índice para o ano inteiro. O cálculo feito com dados do período de 5 anos teve como resultados:
𝑥̅ = 1,75%
𝑦̅ = 9,07%
𝑆ₓ = 5,36%
𝑆ᵧ = 15,35%
𝑟 = 0,59
O percentual de variação observado nas alterações anuais do índice que é explicado pela relação linear com a alteração de
janeiro é:

- **A)** 2,86%;
- **B)** 5,18%;
- **C)** 34,81%; ✅
- **D)** 35,50%;
- **E)** 59%.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> O coeficiente de determinação
>  mede a variabilidade da variável dependente explicada pelas variáveis
> independentes. Além disso, é igual ao quadrado do coeficiente de correlação amostral. Assim, temos que:

### Q23 · #4000874226 · FGV Analista de Pesquisa E Informações - Estatística (FUNSAÚDE CE) 2021 · sem resposta

*Fundação Regional de Saúde do Estado do Ceará (CE)* · p. 102

Numa regressão linear, as afirmativas a seguir, acerca do coeficiente de determinação, estão corretas, exceto uma.
Assinale-a.

- **A)** Mede a porcentagem da variação total da variável resposta que é explicada pela regressão.
- **B)** É o quadrado do coeficiente de correlação estimado.
- **C)** É um número entre 0 e 1.
- **D)** Determina se as estimativas e predições dos coeficientes são tendenciosas. ✅
- **E)** Em geral, mas nem sempre, quanto maior seu valor, melhor o modelo se ajusta aos dados.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> O coeficiente de determinação
>  mede a variabilidade da variável dependente explicada pelas variáveis
> independentes. Como principais características, temos:
> mede a porcentagem da variação total da variável resposta que é explicada pela regressão.
> é igual o quadrado do coeficiente de correlação estimado.
> é um número entre 0 e 1.
> em geral, quanto maior seu valor, melhor o modelo se ajusta aos dados.

### Q24 · #497077604 · FGV Analista de Controle Interno - Finanças Públicas (Pref Recife/PE) 2014 · sem resposta

*Prefeitura de Recife (PE)* · p. 104

Numa regressão linear simples, obteve-se um coeficiente de correlação igual a 0,78. O coeficiente de determinação é
aproximadamente igual a

- **A)** 0,36.
- **B)** 0,48.
- **C)** 0,50.
- **D)** 0,61. ✅
- **E)** 0,69.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> O coeficiente de determinação é o quadrado do coeficiente de correlação:
> R =
> 2
> ​ =
> 750
> 450
> 0,6 = 60%.
> σ2
> σ =
> 2
> QM
> ​ =
> Res
> 37,50
> α
> α
> X
> ​ −
> ∑(
> i
> X)
> 2
> R =
> 2
> 0,78 =
> 2
> 0,6084
> 15. Correlação e Regressão Linear Simples

### Q25 · #4001432895 · FGV Fiscal da Receita Estadual (SEAD AP) 2010 · sem resposta

*Secretaria de Estado de Administração do Amapá* · p. 105

Se no ajuste de uma reta de regressão linear simples de uma variável Y em uma variável X o coeficiente de determinação
observado foi igual a 0,64, então o módulo do coeficiente de correlação amostral entre X e Y é igual a:

- **A)** 0,24
- **B)** 0,36
- **C)** 0,50
- **D)** 0,64
- **E)** 0,80 ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Seja
>  o coeficiente de determinação e  o coeficiente de correlação.
> Logo,
> O módulo de
>  vale 0,8.
> R2
> r
> R =
> 2
> 0,64
> R = ±
> ​
> 0,64
> R = ±0,8
> R
> 15. Correlação e Regressão Linear Simples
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
> 15. Correlação e Regressão Linear Simples

## Mapa de headings

Lido pelo simulado-banco, banco-questoes e bloco-banco (coluna Ref. TEC = #id da questão).

| # | Heading | Ref. TEC | Como |
| --- | --- | --- | --- |
| 1 | [[P1 - Estatística#Coeficiente de Correlação Linear entre Dois Conjuntos de Dados]] | #4002377290 | página |
| 4 | [[P1 - Estatística#Coeficiente de Correlação Linear entre Dois Conjuntos de Dados]] | #4001269962 | página |
| 7 | [[P1 - Estatística#Análise de Resíduos e Diagnóstico dos Pressupostos]] | #4001582591 | página |
| 8 | [[P1 - Estatística#Análise de Resíduos e Diagnóstico dos Pressupostos]] | #4001377815 | página |
| 9 | [[P1 - Estatística#Análise de Resíduos e Diagnóstico dos Pressupostos]] | #4001371961 | página |
| 11 | [[P1 - Estatística#Análise de Resíduos e Diagnóstico dos Pressupostos]] | #4001336042 | página |
| 13 | [[P1 - Estatística#Análise de Resíduos e Diagnóstico dos Pressupostos]] | #4001432758 | página |
| 15 | [[P1 - Estatística#Análise de Resíduos e Diagnóstico dos Pressupostos]] | #62867563 | página |
| 16 | [[P1 - Estatística#Análise de Resíduos e Diagnóstico dos Pressupostos]] | #1982767756 | página |
| 18 | [[P1 - Estatística#Análise de Resíduos e Diagnóstico dos Pressupostos]] | #4000671556 | página |
| 22 | [[P1 - Estatística#Análise de Resíduos e Diagnóstico dos Pressupostos]] | #4001080568 | página |
| 23 | [[P1 - Estatística#Análise de Resíduos e Diagnóstico dos Pressupostos]] | #4000874226 | página |
| 24 | [[P1 - Estatística#Análise de Resíduos e Diagnóstico dos Pressupostos]] | #497077604 | página |
| 25 | [[P1 - Estatística#Análise de Resíduos e Diagnóstico dos Pressupostos]] | #4001432895 | página |
