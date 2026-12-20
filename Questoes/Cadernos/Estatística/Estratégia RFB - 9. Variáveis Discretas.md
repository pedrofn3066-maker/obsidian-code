---
tipo: caderno-estrategia
data: 2026-12-20
idCaderno: 993605106
caderno: "Estratégia RFB · 9. Variáveis Discretas"
materia: Estatística
questoes: 30
banca: "FGV"
bancas: {"FGV": 30}
ano_min: 2014
ano_max: 2025
fiscal_pct: 23
fonte: "inbox/RFB/Estatistica/md/9. Variáveis Discretas.md"
pontos: "[[Questoes/Cadernos/Estatística/Estratégia RFB - 9. Variáveis Discretas]]"
---
# Caderno — Estratégia RFB · 9. Variáveis Discretas

Questões FGV do PDF do curso (`inbox/RFB/Estatistica/md/9. Variáveis Discretas.md`), gravadas por `PY/estrategia-caderno.py`. Não edite à mão: regerar sobrescreve. Gabarito do próprio PDF. O heading de cada questão está na tabela do fim (o /simulado e o /caderno só sorteiam as que estão nela; ⚠️ = depende de figura ou tem fórmula quebrada na extração, fora da tabela).

Questões: 30. No mapa de headings: 22.

## Variáveis Aleatórias Discretas: Esperança, Variância e Covariância (22)

### Q1 · #4001335360 · FGV Analista Tributário da Receita Federal do Brasil (RFB) 2023 · sem resposta

*Receita Federal do Brasil* · p. 18

Uma variável aleatória discreta
 tem função de probabilidade dada por
A probabilidade de que o valor de
 seja maior do que 2 é igual a

- **A)** 10%.
- **B)** 20%. ✅
- **C)** 25%.
- **D)** 30%.
- **E)** 50%.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Pela tabela, observamos que X assume os valores 0, 1, 2 e 3. Assim, a probabilidade de X ser maior que 2 corresponde
> à probabilidade de X ser igual a 3. Pela tabela, observamos que:
> x
> Questões Comentadas – FGV
> Variável Aleatória Discreta
> X
> x
> 0
> 1
> 2
> 3
> p(x)
> 0,5
> 0,2
> 0,1
> 0,2
> X
> P(X = 3) = 0,2
>
> 9.3 Medidas de Tendência Central
> Neste tópico, veremos três medidas de tendência central relevantes para distribuições de
> probabilidade, quais sejam a esperança, a moda e a mediana.
> O objetivo dessas medidas é resumir a posição central das variáveis aleatórias, no intuito de
> facilitar a análise dos seus resultados.
> A esperança matemática de uma variável corresponde ao seu valor médio, podendo ser
> chamada também de expectância, valor esperado ou média.
> Para ilustrar esse conceito, vamos supor que Maria enfrente trânsito de sua casa até o trabalho.
> Depois de algum tempo fazendo esse trajeto, Maria terá alguma noção de quanto tempo ela
> costuma levar para chegar no trabalho, isto é, uma média do tempo que ela leva.
> Essa noção de quanto tempo se “costuma” ou se “espera” levar é justamente a esperança da
> variável. Neste último exemplo, a esperança corresponde ao tempo médio que a pessoa leva de
> casa ao trabalho; e no exemplo da altura dos brasileiros, a esperança corresponde à média de
> altura dos brasileiros.
> Sendo
>  uma variável aleatória, a sua esperança é indicada por
>  ou
> .
> Para os exemplos dos lançamentos de moedas ou dados, em que os resultados são
> equiprováveis, a esperança corresponde à média aritmética dos resultados.
> Assim, para o lançamento de uma moeda, com faces 0 e 1, temos:
> Para o lançamento de um dado, com faces de 1 a 6, temos:
> Contudo, no caso geral, para qualquer variável aleatória discreta, a esperança é calculada
> multiplicando-se cada valor da variável pela sua respectiva probabilidade, e, em seguida,
> somando-se todos os resultados.
> 
> Para assistir ao vídeo correspondente, acesse o LDI.
> Medidas de Tendência Central
> Esperança Matemática
> X
> E X
> (
> )
> μ
> ​
> X
> E(X) =
> ​ =
> 2
> 0 + 1
> 0,5
> E(Y ) =
> ​ =
> 6
> 1 + 2 + 3 + 4 + 5 + 6
> ​ =
> 6
> 21
> 3,5
> ​
> ​
> E X =
> (
> )
> ​ x.P(X = x)
> ∑
> ​
>
> Aplicando essa fórmula geral¹ para a variável que representa o lançamento de uma moeda, em
> que
>  e
> , temos:
> Para o lançamento de um dado, em que todas as probabilidades são de
> , temos:
> Podemos efetuar esse mesmo cálculo, a partir da tabela de distribuição de probabilidade,
> criando uma coluna com o produto de
>  e
> .
> Assim, a esperança corresponderá à soma de todas as linhas dessa nova coluna.
> […]

### Q4 · #4001041605 · FGV Auditor Fiscal de Tributos Estaduais (SEFAZ AM) 2022 · sem resposta

*Secretaria de Estado da Fazenda do Amazonas* · p. 48

Atenção! Use os dados a seguir para responder à próxima questão.
Uma variável aleatória X tem a seguinte função de probabilidade, sendo k uma constante:
A média de X é igual a

- **A)** –0,4.
- **B)** –0,3.
- **C)** –0,2.
- **D)** 0,0. ✅
- **E)** 0,5.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> E(X) = 1 × 0,1 + 3 × 0,2 + 5 × 0,3 + 10 × 0,4 = 0,1 + 0,6 + 1,5 + 4 = 6,2
>
> GABARITO: LETRA D.
> Aqui, primeiro precisamos calcular o valor de k, considerando que a soma das probabilidades de todos os possíveis
> valores é igual a 1:
> E para calcular a esperança, somamos os produtos dos valores de x com as respectivas probabilidades

### Q5 · #4001240586 · FGV Analista Legislativo - Administração (SF) 2022 · sem resposta

*Senado Federal* · p. 56

João propõe a Maria um jogo de apostas. Ele joga dois dados, pagando a ela 5 reais se saírem dois números não
consecutivos.
Para que o jogo seja honesto, Maria deve, caso perca a aposta, pagar a João a quantia de

- **A)** 12 reais.
- **B)** 13 reais. ✅
- **C)** 14 reais.
- **D)** 15 reais.
- **E)** 16 reais.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Para que o jogo seja honesto, o ganho esperado de Maria deve ser igual ao ganho de João. Para isso, precisamos das
> probabilidades de cada um ganhar a aposta.
> O enunciado informa que Maria ganha a aposta se saírem dois números não consecutivos no lançamento de dois
> dados. Assim, ela perde se saírem dois números consecutivos.
> As possibilidades são:
> {(1,2), (2,3), (3,4), (4,5), (5,6)}
> O número menor pode estar no primeiro ou no segundo dado, logo, o número de possibilidades é o dobro:
> n(João) = 2 x 5 = 10
> E o número total de possibilidades é:
> n(U) = 6 x 6 = 36
> Assim, a probabilidade de João ganhar a aposta é a razão:
> E a probabilidade de Maria ganhar é complementar:
> P(Jo o) =
> a~
> ​
> 36
> 10
>
> Sabendo que Maria ganha 5 reais se ganhar a aposta, o seu ganho esperado é:
> Considerando que esse deve ser o ganho esperado de João, então o valor que ele deve receber, caso ganhe a aposta
> é:

### Q6 · #62633719 · FGV Analista Legislativo - Especialidade: Estatística (ALE-RO) 2018 · sem resposta

*Assembleia Legislativa do Estado de Rondônia* · p. 58

Uma variável aleatória discreta
 tem função de probabilidade dada por:
A média de
 é igual a

- **A)** -0,5.
- **B)** -0,2.
- **C)** -0,1.
- **D)** 0 ✅
- **E)** 0,1.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Para calcular a média (ou esperança), multiplicamos os possíveis resultados da variável pelas respectivas probabilidades
> e, em seguida, somamos todos os produtos:

### Q7 · #1024267234 · FGV Analista de Gestão - Especialidade: Administrador (COMPESA PE) 2018 · sem resposta

*Companhia Pernambucana de Saneamento* · p. 59

Analise a tabela sobre o consumo diário de água dos habitantes de um município de Pernambuco.
Selecionando de forma aleatória um indivíduo do município em questão, o valor esperado para seu consumo diário de água
será de

- **A)** 84,36 L.
- **B)** 86,12 L. ✅
- **C)** 87,5 L.
- **D)** 90 L.
- **E)** 112 L.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Para calcular o valor esperado do consumo diário, multiplicamos os valores de consumo pelas respectivas
> probabilidades e somamos os produtos:
> E(X) =
> ​x × P(X = x)
> ∑
> E(X) = (−2) × P(X = 2) + (−1) × P(X = −1) + 0 × P(X = 0) + 1 × P(X = 1)
> E(X) = −2 × 0,1 −1 × 0,2 + 0 × 0,3 + 1 × 0,4 = −0,2 −0,2 + 0,4 = 0
> E(X) =
> ​x × P(X = x)
> ∑
> E(X) = 13 × 0,05 + 20 × 0,07 + 38 × 0,08 + 50 × 0,1 + 64 × 0,09 + 83 × 0,11 + 90 × 0,11 + 112 ×
> 0,12 + 120 × 0,15 + 163 × 0,1 + 175 × 0,02

### Q8 · #1930466608 · FGV Analista Técnico - Estatística (MP BA) 2017 · sem resposta

*Ministério Público do Estado da Bahia* · p. 60

Um criminoso está avaliando se vale a pena ou não recorrer ao instituto da colaboração premiada. Caso não recorra, a sua
probabilidade de ser condenado é igual a p, com 12 anos de reclusão. Se resolver delatar, pode pegar 6 anos de prisão, com
probabilidade de 0,4, ou 10 anos, com a probabilidade complementar.
Supondo que a decisão será tomada com base na esperança matemática da pena, o criminoso deve:

- **A)** não delatar se o valor de p for inferior a 0,75;
- **B)** delatar se o valor de p for superior a 0,55;
- **C)** não delatar caso o valor de p seja superior a 0,80;
- **D)** mostrar-se indiferente caso o valor de p seja 0,70; ✅
- **E)** delatar caso o valor de p seja inferior a 0,60.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> O criminoso tem 2 alternativas: delatar ou não. Caso não faça a delação, poderá pegar 12 anos de reclusão, com
> probabilidade p (ou não ser recluso, com a probabilidade complementar). Assim, a esperança da pena, caso não delate,
> é de:
> Caso faça a delação, poderá pegar:
> 6 anos, com probabilidade de 0,4; ou
> 10 anos, com a probabilidade complementar de 1 – 0,4 = 0,6
> Assim, a esperança da pena caso delate é de:
> Essas esperanças são iguais para o seguinte valor de p:
> Assim, o criminoso:
> será indiferente se p = 0,7;
> E(X) = 0,65 + 1,4 + 3,04 + 5 + 5,76 + 9,13 + 9,9 + 13,44 + 18 + 16,3 + 3,5 = 86,12
> E X
> ​ =
> (
> D)
> 12.p
> E X
> ​ =
> (
> D)
> 6 × 0,4 + 10 × 0,6 = 2,4 + 6 = 8,4
> E X
> ​ =
> (
> D)
> E(X
> ​)
> D
> 12.p = 8,4
> p =
> ​ =
> 12
> 8,4
> ​ =
> 3
> 2,1
> 0,7
>
> irá delatar se p > 0,7;
> não irá delatar se p < 0,7.
> Logo, a única resposta correta é a alternativa D.
> 9.4 Função de Distribuição Acumulada
> A função de distribuição acumulada de uma variável aleatória (ou simplesmente f.d.a ou
> função de distribuição) apresenta a probabilidade acumulada de todos os valores menores ou
> iguais a determinado valor .
> Ou seja, equivale à soma de todas as probabilidades menores ou iguais ao valor .
> Por exemplo, no experimento de lançar um dado, a probabilidade de cada uma das faces,
> numeradas de 1 a 6, é
> . Assim, o valor da função de distribuição acumulada para X = 1 equivale
> à probabilidade de X = 1, uma vez que não há valor menor:
> Para X = 2, a f.d.a. corresponde à soma das probabilidades de X = 1 e de X = 2:
> 
> Para assistir ao vídeo correspondente, acesse o LDI.
> Função de Distribuição Acumulada
> x
> ​
> F x = P(X ≤x)
> ( )
> ​
> x
> ​6
> 1
> F(1) = P(X ≤1) = P(X = 1) =
> ​6
> 1
> F(2) = P(X ≤2) = P(X = 1) + P(X = 2)
> F(2) =
> ​ +
> 6
> 1
> ​ =
> 6
> 1
> ​6
> 2
>
> Para X = 3, temos a soma das probabilidades de X = 1, X = 2 e X = 3:
> E assim sucessivamente.
> Alternativamente, podemos somar a probabilidade no ponto
>  à função de distribuição
> acumulada no ponto anterior. Dessa forma, a função de distribuição acumulada para X = 3 é
> calculada como:
> Para X = 4, temos:
> E assim por diante.
> Também podemos calcular os valores da f.d.a., incluindo uma nova coluna na tabela da
> distribuição de probabilidade. Para preenchê-la, basta somarmos o valor da função acumulada
> acima (valor de X anterior), com o valor da probabilidade da linha em questão (valor de X atual),
> como ilustrado pelas setas para F(3).
> Algumas questões de prova apresentariam essa f.d.a. da seguinte forma:
> F(3) = P(X ≤3) = P(X = 1) + P(X = 2) + P(X = 3)
> F(3) =
> ​ +
> 6
> 1
> ​ +
> 6
> 1
> ​ =
> 6
> 1
> ​6
> 3
> […]

### Q9 · #4002024273 · FGV Analista Administrativo - Contabilidade (EBSERH) 2025 · sem resposta

*Empresa Brasileira de Serviços Hospitalares* · p. 68

A função de probabilidade de uma variável aleatória discreta X é dada por
O valor da função de distribuição acumulada de X quando x = 1,5 é igual a

- **A)** 0,4.
- **B)** 0,5.
- **C)** 0,6. ✅
- **D)** 0,7.
- **E)** 0,8.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> A função de distribuição acumulada para x = 1,5 corresponde à probabilidade P(X
>  1,5), dada pela soma:
> ≤

### Q10 · #62643275 · FGV Analista Legislativo - Especialidade: Estatística (ALE-RO) 2018 · sem resposta

*Assembleia Legislativa do Estado de Rondônia* · p. 69

Uma variável aleatória discreta
 tem função de probabilidade dada por:
Se
representa a função de distribuição de
,   real, então
 é igual a

- **A)** 0,3. ✅
- **B)** 0,4.
- **C)** 0,5.
- **D)** 0,6.
- **E)** 1,0.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> A função acumulada F(-0,8) corresponde à probabilidade P(X
> -0,8), que nesse caso é igual à soma das
> probabilidades P(X = –2) + P(X = –1):

### Q12 · #4002122544 · FGV Analista Judiciário - Área Apoio Especializado - Especialidade Estatística (Poder Judiciário da União) 2025 · sem resposta

*Tribunal Regional do Trabalho de Mato Grosso do Sul (24ª Região)* · p. 86

Uma variável aleatória discreta
 tem função de probabilidade dada por:
Se somarmos os valores da média, da mediana e da variância de
, obtemos

- **A)** 3,4.
- **B)** 3,8. ✅
- **C)** 4,2.
- **D)** 4,6.
- **E)** 5,0.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Essa questão pede para somarmos a média, a mediana e a variância da variável.
> Para calcularmos a média, multiplicamos os valores da variável pelas probabilidades correspondentes e somamos os
> produtos:
> V (X) = 1,8 −0 =
> 2
> 1,8
> X
> x
> -1
> 0
> 1
> 2
> 3
> p(x)
> 0,2
> 0,1
> 0,4
> 0,1
> 0,2
> X
> E(X) = −1 × 0,2 + 0 × 0,1 + 1 × 0,4 + 2 × 0,1 + 3 × 0,2
> E(X) = −0,2 + 0,4 + 0,2 + 0,6 = 1
>
> Para encontrar a mediana, vamos calcular o valor da função de distribuição acumulada:
> O menor valor da variável tal que
>  é
> . Esse é o valor da mediana.
> Por fim, para calcular a variância, primeiro multiplicamos o quadrado dos valores da variável pelas probabilidades
> correspondentes:
> A variância é a diferença entre esse resultado e o quadrado da média:
> E a soma é:
> Ao utilizarmos os quadrados dos desvios, perdemos um pouco a noção da grandeza dos
> resultados. Se estivermos interessados na altura dos brasileiros, por exemplo, a média adulta
> masculina seria algo em torno de 173cm e a variância, 400cm , por exemplo. Analisando
> somente esses números, não entendemos muito bem o que 400cm querem dizer.
> Por isso, existe o conceito do desvio padrão, que representamos por
> ,
>  ou
> ,
> definido como a raiz quadrada da variância:
> Nesse exemplo hipotético, o desvio padrão seria de:
> Ora, esse resultado é bem mais palatável – ele indica que uma boa parcela da população adulta
> masculina tem altura entre 153cm e 193cm. Agora, o quanto uma “boa parcela” representa
> depende de alguns fatores. Então, aguarde cenas dos próximos capítulos! Para o nosso exemplo
> da moeda equilibrada, em que calculamos a variância
> , o desvio padrão é a raiz
> quadrada desse valor:
> F(x) ≥0,5
> x = 1
> E X
> =
> (
> 2)
> (−1) ×
> 2
> 0,2 + 0 ×
> 2
> 0,1 + 1 ×
> 2
> 0,4 + 2 ×
> 2
> 0,1 + 3 ×
> 2
> 0,2
> E X
> =
> (
> 2)
> 0,2 + 0,4 + 0,4 + 1,8 = 2,8
> Var(X) = E X
> −
> (
> 2)
> E(X)
> =
> [
> ]2
> 2,8 −1 =
> 2
> 1,8
> s = 1 + 1 + 1,8 = 3,8
> Desvio Padrão
> 2
> 2
> σ D(X)
> DP(X)
> ​
> σ =
> ​
> σ2
> ​
> σ =
> ​ =
> 400
> 20cm
> σ =
> 2
> ​
> 12
> 35
> σ =
> ​ ≅
> ​
> 12
> 35
> 1,7

### Q14 · #4001425893 · FGV Analista Judiciário - Área Apoio Especializado - Estatística (TJ SE) 2023 · sem resposta

*Tribunal de Justiça do Estado de Sergipe* · p. 102

Se X é uma variável aleatória com média 20 e variância 4, então a variável Y = 5X – 100 tem média e variância iguais,
respectivamente, a:

- **A)** 0 e 4;
- **B)** 0 e 20;
- **C)** 0 e 100; ✅
- **D)** 100 e 4;
- **E)** 100 e 20.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> σ =
> 2
> E(X ) −
> 2
> E(X)
> [
> ]2
> σ =
> 2
> 25 −(4)2
> σ =
> 2
> 25 −16
> σ =
> 2
> 9
> σ =
> ​9
> σ = 3
>
> GABARITO: LETRA C.
> Para resolver essa questão, devemos considerar as propriedades da esperança e da variância.
> Sabendo que a esperança de X é igual a 20, temos
> E, sabendo que a variância de X é igual a 4; que a subtração de uma constante não afeta a variância; e que, quando
> multiplicamos a variável por uma constante, a variância é multiplicada pelo seu quadrado, temos:

### Q15 · #4001041606 · FGV Auditor Fiscal de Tributos Estaduais (SEFAZ AM) 2022 · sem resposta

*Secretaria de Estado da Fazenda do Amazonas* · p. 105

Atenção! Use os dados a seguir para responder à próxima questão.
Uma variável aleatória X tem a seguinte função de probabilidade, sendo k uma constante:
A variância de X é igual a

- **A)** 1,8. ✅
- **B)** 2,0.
- **C)** 2,2.
- **D)** 2,4.
- **E)** 2,6.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Para calcular a variância, primeiro precisamos calcular o valor de k, considerando que a soma das probabilidades de
> todos os possíveis valores é igual a 1:
> n
> σ =
> 2
> ​
> n
> ​ x −
> ∑(
> x)2
> =
> x
> ​ =
> 5
> 6 + 6 + 8 + 10 + 10
> ​ =
> 5
> 40
> 8
> σ =
> 2
> ​ =
> 5
> (6 −8) + (6 −8) + (8 −8) + (10 −8) + (10 −8)
> 2
> 2
> 2
> 2
> 2
> ​ =
> 5
> 4 + 4 + 0 + 4 + 4
> ​ =
> 5
> 16
> 3,2
> P(X = −2) + P(X = −1) + P(X = 0) + P(X = 1) + P(X = 2) = 1
>
> Também precisamos da esperança, dada pela soma dos produtos dos valores de x com as respectivas probabilidades
> Agora, podemos calcular a variância como:
> Para calcular
> , elevamos os valores de  ao quadrado e multiplicamos pela probabilidade correspondente:
> Como
> , esse é o valor da própria variância:

### Q16 · #4001269954 · FGV Analista Judiciário - Área Administrativa - Estatístico (Poder Judiciário da União) 2022 · sem resposta

*Tribunal Regional do Trabalho da Paraíba (13ª Região)* · p. 107

Uma variável aleatória discreta
 tem função de probabilidade dada por
A soma dos valores da média e da variância de
 é igual a

- **A)** 32,0
- **B)** 36,8.
- **C)** 40,2.
- **D)** 45,8. ✅
- **E)** 52,4.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Essa questão pede a soma da média com a variância de Y = 2X + 5. Para isso, vamos primeiro calcular a média e a
> variância de X.
> Calculamos a média de X, multiplicando cada um dos seus valores pela respectiva probabilidade e somamos os
> resultados:
> Para calcular a variância, calculamos o quadrado do desvio de cada elemento em relação à média, multiplicamos pela
> probabilidade do elemento e somamos os resultados:
> Agora, vamos calcular a média e a variância de Y = 2X + 5. Pelas propriedades da esperança, quando uma variável é
> multiplicada por uma constante, o valor esperado também é multiplicado pela mesma constante; e quando uma
> variável é adicionada de uma constante, o valor esperado também é adicionado da mesma constante:
> Pelas propriedades da variância, quando uma variável é multiplicada por uma constante, a variância é multiplicada pelo
> quadrado da constante; e quando uma variável é adicionada de uma constante, a variância não se altera:
> E a soma da esperança com a variância de Y é:

### Q20 · #4000874130 · FGV Analista de Pesquisa E Informações - Estatística (FUNSAÚDE CE) 2021 · sem resposta

*Fundação Regional de Saúde do Estado do Ceará (CE)* · p. 112

X e Y são variáveis aleatórias independentes, com médias E[ X ] = 2 e E[ Y ] = 4 e variâncias Var[ X ] = 2 e Var[ Y ] = 5.

A variável W = 4Y – 3 X tem média e variância iguais, respectivamente, a

- **A)** 8 e 56.
- **B)** 8 e 62.
- **C)** 8 e 74.
- **D)** 10 e 98. ✅
- **E)** 10 e 106.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Essa questão pede a esperança e a variância de W = 4Y - 3X, dadas as esperanças e variâncias de Y e X e sabendo que
> são variáveis independentes, ou seja, a covariância entre elas é nula.
> Vamos começar pela esperança:
> Pelas propriedades da esperança e sabendo que E(X) = 2 e E(Y) = 4, temos:
> ​
> X
> ​
> X −E(X)
> ​
> X −E(X)
> [
> ]2
> 0
> -0,65
> 0,4225
> 0,5
> -0,15
> 0,0225
> 1
> 0,35
> 0,1225
> ​
> V (X) =
> ​ X −E(X)
> × P(X = x)
> ∑[
> ]2
> V (X) = 0,4225 × 0,2 + 0,0225 × 0,3 + 0,1225 × 0,5 = 0,0845 + 0,00675 + 0,06125 = 0,1525
> E(W ) = E(4Y −3X)
> E(W ) = 4.E(Y ) −3.E(X) = 4 × 4 −3 × 2 = 16 −6 = 10
>
> Em relação à variância, sabendo que as variáveis são independentes, então a variância da diferença será igual à soma
> das variâncias:
> Pelas propriedades da variância, quando multiplicamos uma variável por uma constante, a variância é multiplicada pela
> constante ao quadrado:
> Sabendo que V(X) = 2 e V(Y) = 5, calculamos a variância de W:

### Q21 · #62637852 · FGV Analista Legislativo - Especialidade: Estatística (ALE-RO) 2018 · sem resposta

*Assembleia Legislativa do Estado de Rondônia* · p. 113

Uma variável aleatória discreta
 tem função de probabilidade dada por:
A variância de
 é igual a

- **A)** 0,16.
- **B)** 0,64.
- **C)** 1. ✅
- **D)** 1,2.
- **E)** 1,8.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Para calcular a variância, precisamos da média (ou esperança), dada pela soma dos produtos dos valores da variável
> pelas respectivas probabilidades:
> O próximo passo é calcular os desvios de cada valor da variável em relação à média (que será igual ao valor da própria
> variável, uma vez que a média é nula) e elevamos os desvios ao quadrado. Em seguida, multiplicamos cada quadrado
> pela respectiva probabilidade e somamos todos os resultados:
> V (W ) = V (4Y −3W ) = V (4Y ) + V (3W )
> V (W ) = 4 .V (Y ) +
> 2
> 3 .V (W ) =
> 2
> 16.V (Y ) + 9.V (W )
> V (W ) = 16 × 5 + 9 × 2 = 80 + 18 = 98
> X
> x
> -2
> -1
> 0
> 1
> p(x)
> 0,1
> 0,2
> 0,3
> 0,4
> X
> E(X) = −2 × 0,1 −1 × 0,2 + 0 × 0,3 + 1 × 0,4 = −0,2 −0,2 + 0,4 = 0
>
> A variância é a soma dos resultados da última linha:
> 9.6 Covariância e Correlação
> As medidas que estudaremos nesta seção representam a relação entre duas variáveis
> aleatórias. Variáveis relacionadas são aquelas em que o resultado de uma influencia o
> resultado de outra, ou seja, essas variáveis não são independentes.
> Por exemplo, a altura de uma criança é dependente da altura de seus pais; o volume de água
> em uma caixa d’água se tem relação com o seu peso; a demanda de certo produto varia de
> acordo com o seu preço.
> Há variáveis fortemente relacionadas, como o volume e o peso de água, e outras nem tanto,
> como a altura dos pais e a altura dos filhos. Também existem variáveis que se relacionam em
> um mesmo sentido (quanto mais altos são os pais, mais altos os filhos tendem a ser) e variáveis
> que se relacionam em sentidos opostos (quanto maior o preço, menor a demanda).
> No gráfico abaixo, ilustramos um exemplo hipotético de duas variáveis que se relacionam no
> mesmo sentido, como a altura dos pais e a altura dos filhos.
> V (X) =
> ​ X −E(X)
> × P(X = x)
> ∑[
> ]2
> x
> -2
> -1
> 0
> 1
> p(x)
> 0,1
> 0,2
> 0,3
> 0,4
> x - E(X)
> -2
> -1
> 0
> 1
> [x - E(X)] ​
> 2
> 4
> 1
> 0
> 1
> [x - E(X)] .p(x)
> 2
> 0,4
> 0,2
> 0
> 0,4
> ​
> V (X) = 0,4 + 0,2 + 0 + 0,4 = 1
> 
> Para assistir ao vídeo correspondente, acesse o LDI.
> Covariância e Correlação
>
> No gráfico a seguir, ilustramos um exemplo hipotético de duas variáveis que se relacionam em
> sentidos opostos, como o preço de um produto e a quantidade adquirida.
> A covariância e a correlação caracterizam tanto a força da relação entre duas variáveis, quanto
> a sua orientação (se variam no mesmo sentido ou em sentidos opostos).
> A covariância entre duas variáveis aleatórias
>  e
> , representada por
> , é, por
> definição:
> Nessa expressão,
>  corresponde à média (esperança) da variável X, e
>  corresponde à
> […]

### Q22 · #497038897 · FGV Analista de Controle Interno - Obras Públicas (Pref Recife/PE) 2014 · sem resposta

*Prefeitura de Recife (PE)* · p. 136

Uma variável aleatória X tem média igual a 2 e desvio padrão igual a 2. Se Y = 6 – 2X, então a média de Y, a variância de Y e
o coeficiente de correlação entre X e Y valem, respectivamente,

- **A)** −2, 4 e 1.
- **B)** −2, 16 e 1.
- **C)** 2, 16 e −1. ✅
- **D)** 10, 2 e −1.
- **E)** 2, 4 e −1.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Pelas propriedades da esperança, temos:
> E(Y) = E(6 – 2X) = 6 – 2.E(X)
> O enunciado informa que a média de X é E(X) = 2, logo:
> E(Y) = 6 – 2.2 = 2
> Pela propriedade da variância, temos:
> V(Y) = V(6 – 2X) = (-2) .V(X) = 4.V(X)
> O enunciado informa que o desvio padrão de X é DP(X) = 2. Assim, a variância é V(X) = 2 = 4:
> V(Y) = 4.4 = 16
> Como Y = 6 – 2X, o coeficiente de correlação de X e Y é:
> Sabemos que a soma de constantes não altera o coeficiente de correlação, logo:
> Aqui, temos uma constante negativa multiplicando uma das variáveis: k = -2 < 0. Logo, o coeficiente de correlação
> terá sinal contrário:
> Sabemos que
> , logo:
> 2
> 2
> ρ(X, Y ) = ρ(X, 6 −2X)
> ρ(X, Y ) = ρ(X, −2X)
> ρ(X, Y ) = −ρ(X, X)
> ρ(X, X) = 1
>
> 9.6.1 Questões Comentadas - FGV

### Q23 · #4000991039 · FGV Auditor Federal de Controle Externo - Área de Controle Externo (TCU) 2021 · sem resposta

*Tribunal de Contas da União* · p. 139

Considere a seguinte sequência de 2001 valores:
,
.
A covariância amostral entre essa sequência e a sequência de seus valores ao quadrado
 é:

- **A)** 1;
- **B)** 2001;
- **C)** 1001;
- **D)** 0; ✅
- **E)** -1.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> A covariância de variáveis aleatórias é dada por:
> Para uma sequência de N valores, a fórmula da covariância pode ser indicada como:
> A variável X assume todos os valores entre -1000 e 1000. Assim, os valores negativos compensam os positivos e a soma
> de todos os valores é igual a 0 e, consequentemente, a média de X também é igual a 0:
> Logo, a covariância entre as variáveis se torna:
> Sabendo que
> , então:
> A variável X assume os valores (-1000) , (-999) ,..., 999 e 1000 . Assim, os valores negativos também compensam os
> positivos e a soma é igual a 0:
> Cov(X, Y ) = E(X, Y ) −E(X).E(Y )
> Cov(X, Y ) =
> ​ −
> N
> ​x
> ​.y
> ​
> ∑i=1
> N
> i
> i
> .
> X Y
> =
> X
> ​ =
> N
> ​x
> ​
> ∑i=1
> N
> i
> ​ =
> N
> −1000 −999 −… + 999 + 1000
> ​ =
> N
> 0
> 0
> Cov(X, Y ) =
> ​
> N
> ​x
> ​.y
> ​
> ∑i=1
> N
> i
> i
> y
> ​ =
> i
> (x
> ​)
> i
> 2
> Cov(X, Y ) =
> ​ =
> N
> ​x
> ​.(x
> ​)
> ∑i=1
> N
> i
> i
> 2
> ​
> N
> ​(x
> ​)
> ∑i=1
> N
> i
> 3
> 3
> 3
> 3
> 3
> 3
> Cov(X, Y ) =
> ​ =
> N
> ​(x
> ​)
> ∑i=1
> N
> i
> 3
> ​ =
> N
> (−1000) + (−999) −… + (999) + (−1000)
> 3
> 3
> 3
> 3
> ​ =
> N
> 0
> 0

### Q24 · #4001425885 · FGV Analista Judiciário - Área Apoio Especializado - Estatística (TJ SE) 2023 · sem resposta

*Tribunal de Justiça do Estado de Sergipe* · p. 148

Sabe-se que a variância da variável aleatória X é igual a 8, enquanto a da variável aleatória Y é 2. Além disso, a variância de
X-Y é nula.

Então, a covariância entre X e Y vale:

- **A)** 0;
- **B)** 1;
- **C)** 3;
- **D)** 5; ✅
- **E)** 7.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> A variância da diferença é igual à soma das variâncias menos o dobro da covariância:
> Sabendo que Var(X) = 8, Var(Y) = 2 e Var(X - Y) = 0, então:

### Q26 · #4001112284 · FGV Analista Censitário - Métodos Quantitativos (IBGE) 2017 · sem resposta

*Instituto Brasileiro de Geografia e Estatística* · p. 149

Sejam X e Y duas variáveis aleatórias com variâncias iguais a 21 e 17, respectivamente. Além disso, sabe-se que a variável
Z representada pela diferença entre as duas tem variância igual a 44.
Com base em tais informações, é correto deduzir que:

- **A)** as variáveis Z e X são positivamente correlacionadas;
- **B)** o momento de segunda ordem de Y é maior do que o de Z;
- **C)** a média de Z é menor do que ambas as médias, de X e de Y;
- **D)** a covariância entre X e Y é positiva;
- **E)** as variáveis X e Y são negativamente correlacionadas. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> Var(Y −2X) = Var(Y ) + Var(2X) −2.Cov(Y , 2X)
> Var(Y −2X) = Var(Y ) + 2 .Var(X) −
> 2
> 2 × 2.Cov(Y , X)
> Var(Y −2X) = Var(Y ) + 4.Var(X) −4.Cov(Y , X)
> Var(X) = 1,  Var(Y ) = 4
> Cov(X, Y ) = −1
> Var(Y −2X) = 4 + 4 × 1 −4 × (−1) = 4 + 4 + 4 = 12
>
> GABARITO: LETRA E.
> A questão informa que Z é igual a diferença entre X e Y. A variância da diferença é dada por:
> A fórmula é a mesma para V(Y - X). Sabendo que V(X) = 21, V(Y) = 17 e V(Z) = V(X - Y) = 44, a covariância é:
> Como a covariância é negativa, podemos concluir que as variáveis são negativamente correlacionadas. Assim, a
> alternativa E está correta e as alternativas A e D estão incorretas.
> A alternativa C faz uma afirmação a respeito das médias, mas não podemos comparar as médias das variáveis, tendo
> como informação apenas as variâncias e covariância. Assim, a alternativa C está incorreta, porque ela não pode ser
> deduzida a partir das informações dadas no enunciado.
> Similarmente, a alternativa B faz uma afirmação a respeito do momento de segunda ordem das variáveis, o qual
> corresponde à soma da variância com o quadrado da média (fórmula da variância):
> Como não conhecemos a média das variáveis, não podemos comparar o segundo momento das variáveis. Assim, a
> alternativa B também está incorreta, porque ela não pode ser deduzida a partir das informações dadas.

### Q27 · #1947512725 · FGV Analista Técnico - Estatística (MP BA) 2017 · sem resposta

*Ministério Público do Estado da Bahia* · p. 150

Para duas variáveis aleatórias estão disponíveis as seguintes informações estatísticas:
Cov (Y, Z) = 18, E(Z) = 4, Var(Z) = 25, E(Y) = 4 e CV(Y) = 2.
Onde CV é o coeficiente de variação, além da nomenclatura usual.
Então a expressão E(Z²) + Var(2Y - 3Z) vale:

- **A)** 265;
- **B)** 274;
- **C)** 306; ✅
- **D)** 373;
- **E)** 405.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> O valor de
>  pode ser calculado pela fórmula da variância:
> O enunciado informa que Var(Z) = 25 e que E(Z) = 4, logo:
> E o valor de Var(2Y – 3Z) pode ser calculado pela fórmula da variância da diferença entre duas variáveis:
> Quando multiplicamos uma variável por uma constante, a variância dessa variável é multiplicada pelo quadrado dessa
> constante:
> Aplicando essa propriedade na fórmula anterior, temos:
> E quando multiplicamos uma variável por uma constante, a covariância envolvendo essa variável é multiplicada por
> essa constante:
> Aplicando essa propriedade na fórmula anterior, temos:
> O valor de Var(Y) pode ser obtido a partir do coeficiente de variação de Y fornecido, o qual corresponde à razão entre
> o desvio padrão e a média da variável:
> E a variância é o quadrado do desvio padrão:
> Substituindo esse resultado e os dados fornecidos, Var(Z) = 25 e Cov(Y, Z) = 18, na equação acima:
> E(Z )
> 2
> Var(Z) = E Z
> −
> (
> 2)
> E(Z)
> [
> ]2
> E Z
> =
> (
> 2)
> Var(Z) + E(Z)
> [
> ]2
> E Z
> =
> (
> 2)
> 25 + [4] =
> 2
> 25 + 16 = 41
> Var(A −B) = Var(A) + Var(B) −2.Cov(A, B)
> Var(2Y −3Z) = Var(2Y ) + Var(3Z) −2.Cov(2Y , 3Z)
> V (k.A) = k .V (A)
> 2
> Var(2Y −3Z) = 2 .Var(Y ) +
> 2
> 3 .Var(Z) −
> 2
> 2.Cov(2Y , 3Z)
> Var(2Y −3Z) = 4.Var(Y ) + 9.Var(Z) −2.Cov(2Y , 3Z)
> Cov(k.A, l.B) = k × l × Cov(A, B)
> Var(2Y −3Z) = 4.Var(Y ) + 9.Var(Z) −2 × 2 × 3.Cov(Y , Z)
> Var(2Y −3Z) = 4.Var(Y ) + 9.Var(Z) −12.Cov(Y , Z)
> C
> ​(Y ) =
> V
> ​
> E(Y )
> σ
> ​
> Y
> σ
> ​ =
> Y
> C
> ​(Y ) ×
> V
> E(Y ) = 2 × 4 = 8
> Var(Y ) = σ
> ​
> =
> (
> Y )2
> (8) =
> 2
> 64
>
> E o valor de toda a expressão indicada na questão é:

### Q28 · #1729823519 · FGV Tecnologista - Estatística (IBGE) 2016 · sem resposta

*Instituto Brasileiro de Geografia e Estatística* · p. 152

Sejam X, Z e W variáveis aleatórias tais que, Var(W) = 16, ρ(X,Z) = 1, Var(3.Z + 2.X) = 144, Cov(W,Z) = 4 e ρ(W,Z) = 0,5. Então
a variância de X é:

- **A)** 4;
- **B)** 9; ✅
- **C)** 16;
- **D)** 25;
- **E)** 36.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> Essa questão exige conhecimentos de estatística similares à questão anterior, porém, para resolver essa questão você
> precisará fazer mais contas.
> Vamos primeiro encontrar a variância de Z, utilizando a informação de que Cov(W,Z) = 4, que
> (W,Z) = 0,5 e que
> Var(W) = 16, considerando a definição de correlação:
> Agora, vamos utilizar a informação de que Var(3Z + 2X) = 144, considerando a fórmula da variância da soma de duas
> variáveis:
> Var(2Y −3Z) = 4. × 64 + 9 × 25 −12 × 18 = 256 + 225 −216 = 265
> E Z
> +
> (
> 2)
> Var(2Y −3Z) = 41 + 265 = 306
> ρ
> ρ(W , Z) =
> ​
> ​.
> ​
> Var(W )
> Var(Z)
> Cov(W , Z)
> 0,5 =
> ​
> ​.
> ​
> 16
> Var(Z)
> 4
> 4.
> ​.0,5 =
> Var(Z)
> 4
> 2.
> ​ =
> Var(Z)
> 4
> ​ =
> Var(Z)
> 2
> Var(Z) = 2 =
> 2
> 4
> Var(A + B) = Var(A) + Var(B) + 2.Cov(A, B)
> Var(3Z + 2X) = Var(3Z) + Var(2X) + 2.Cov(3Z, 2X) = 144
>
> Pelas propriedades da variância e da covariância, temos:
> Sabemos que Var(Z) = 4, então:
> Reorganizando a fórmula do coeficiente de correlação, temos que a covariância é dada por:
> O enunciado informa que
>  e sabemos que
> , logo:
> Substituindo esse resultado na equação acima, temos:
> Uma forma de resolver essa questão, a partir desse ponto, é substituindo os valores indicados nas alternativas para
> encontrar a alternativa correta.
> A outra forma é chamando
>  de x. Nessa situação, temos a seguinte equação de 2º grau:
> Aplicando a fórmula de Bhaskara, temos:
> Como x representa a raiz da variância, então necessariamente x é um número positivo, ou seja:
> Assim, a variância de X é:
> Gabarito: Letra B.
> Var(3Z + 2X) = 3 .Var(Z) +
> 2
> 2 .Var(X) +
> 2
> 2 × 3 × 2.Cov(Z, X) = 144
> Var(3Z + 2X) = 9.Var(Z) + 4.Var(X) + 12.Cov(Z, X) = 144
> Var(3Z + 2X) = 9 × 4 + 4.Var(X) + 12.Cov(Z, X) = 144
> 4.Var(X) + 12.Cov(Z, X) = 144 −36 = 108
> Cov(Z, X) = ρ(Z, X).
> ​.
> ​
> Var(Z)
> Var(X)
> ρ(X, Z) = ρ(Z, X) = 1
> ​ =
> Var(Z)
> 2
> Cov(Z, X) = 1 × 2.
> ​ =
> Var(X)
> 2.
> ​
> Var(X)
> 4.Var(X) + 12 × 2.
> ​ =
> Var(X)
> 108
> Var(X) + 6.
> ​ =
> Var(X)
> 27
> ​
> Var(X)
> x +
> 2
> 6x −27 = 0
> Δ = b −
> 2
> 4.a.c = 6 −
> 2
> 4 × 1 × (−27) = 36 + 108 = 144
> x =
> ​ =
> 2a
> −b ±
> ​
> Δ
> ​
> 2
> −6 ± 12
> x
> ​ =
> 1
> ​ =
> 2
> −6 + 12
> 3
> x
> ​ =
> 2
> ​ −
> 2
> −6 −12
> 9
> x =
> ​ =
> Var(X)
> 3
> Var(X) = 3 =
> 2
> 9

### Q29 · #1526434571 · FGV Analista Judiciário - Apoio Especializado - Estatística (TJ BA) 2014 · sem resposta

*Tribunal de Justiça do Estado da Bahia* · p. 154

Sejam X, Y e Z três variáveis aleatórias que apresentam as seguintes estatísticas elementares:
Var(X) = 4, Var(Y) = 25, Var(Z) = 16, Cov(X,Y) = Cov(Z,Y), Var(Z-X) = 8 e ρ(X,Y) = 0,6.
Com base em tais informações, é correto afirmar que:

- **A)** ρ (X,Z) = 0,75 e Var (Z+Y) = 53 ✅
- **B)** ρ (X,Z) = 0,25 e Var (Z+Y) = 65
- **C)** ρ (X,Z) = 0,80 e Var (Z+Y) = 41
- **D)** ρ (X,Z) = 0,75 e Var (Z+Y) = 65
- **E)** ρ (X,Z) = 0,25 e Var (Z+Y) = 53

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Para encontrar o coeficiente de correlação ρ(X,Z), precisamos da covariância Cov(X,Z). Esse valor pode ser obtido a
> partir do dado fornecido Var(Z – X). A variância da diferença é dada por:
> Substituindo os dados fornecidos, Var(X) = 4, Var (Z) = 16 e Var(X – Z) = 8, temos:
> Agora, podemos calcular o coeficiente de correlação:
> Para calcular a variância da soma Var(Z + Y), precisamos da covariância Cov(Z,Y).
> O enunciado informa que essa covariância é igual à covariância Cov(X,Y), que pode ser calculada a partir do valor da
> correlação
>  fornecido no enunciado:
> Substituindo os dados fornecidos, Var(X) = 4, Var(Y) = 25 e
> , temos:
> Sabendo que Var(Z) = 16 e Var(Y) = 25, a variância da soma Var(Z + Y) é, portanto:
> Var(Z −X) = Var(X) + Var(Z) −2 × Cov(X, Z)
> 8 = 4 + 16 −2 × Cov(X, Z)
> 2 × Cov(X, Z) = 20 −8 = 12
> Cov(X, Z) = 6
> ρ(X, Z) =
> ​ =
> ​×
> ​
> Var(X)
> Var(Z)
> Cov(X, Z)
> ​ =
> ​×
> ​
> 4
> 16
> Cov(X, Z)
> ​ =
> 2 × 4
> 6
> 0,75
> ρ(X, Y )
> Cov(X, Y ) = ρ(X, Y ) ×
> ​×
> Var(X)
> ​
> Var(Y )
> ρ(X, Y ) = 0,6
> Cov(X, Y ) = 0,6 ×
> ​×
> 4
> ​ =
> 25
> 0,6 × 2 × 5 = 6
> Cov(Z, Y ) = Cov(X, Y ) = 6
>
> 9.8 Coeficiente de Variação e Variância Relativa
> A definição de coeficiente de variação (também chamado de desvio padrão relativo ou, ainda,
> de coeficiente de variabilidade),
> , é:
> Podemos dizer que esse parâmetro representa uma normalização do desvio padrão pela
> média, para permitir a comparação da dispersão de variáveis com médias distintas.
> Por exemplo, vamos supor que a variável aleatória
>  apresente média
>  e desvio
> padrão
> ; e que a variável aleatória
>  apresente média
>  e desvio padrão
> .
> Nesse caso, não poderíamos afirmar que a dispersão de
>  é maior que a de
> , só porque
> . Para efetuarmos essa comparação, precisamos do Coeficiente de Variação. Para
> esse exemplo, temos:
> Portanto, concluímos que a dispersão de
>  é maior do que a de
> , porque
> .
> Como a média e o desvio padrão consideram a mesma unidade de medida (a mesma dos
> elementos da variável aleatória), o coeficiente de variação é adimensional, isto é, não possui
> unidade de medida, sendo apenas um número.
> A variância relativa,
> , também apresenta o mesmo objetivo, qual seja, de permitir
> comparações entre variáveis com médias distintas.
> A variância relativa é definida como o quadrado do coeficiente de variação:
> Var(Z + Y ) = Var(Z) + Var(Y ) + 2 × Cov(Z, Y ) = 16 + 25 + 2 × 6 = 41 + 12 = 53
> 
> Para assistir ao vídeo correspondente, acesse o LDI.
> Coeficiente de Variação e Variância Relativa
> C
> ​
> V
> ​
> C
> ​ =
> V
> ​μ
> σ
> ​
> X
> μ
> ​ =
> X
> 100
> σ
> ​ =
> X
> 20
> Y
> μ
> ​ =
> Y
> 10
> σ
> ​ =
> Y
> 5
> […]

### Q30 · #4001425845 · FGV Analista Judiciário - Área Apoio Especializado - Estatística (TJ SE) 2023 · sem resposta

*Tribunal de Justiça do Estado de Sergipe* · p. 159

A medida utilizada para comparar a variabilidade de variáveis com diferentes desvios padrões e diferentes médias é:

- **A)** coeficiente de correlação de Pearson;
- **B)** coeficiente de correlação de Spearman;
- **C)** coeficiente de variação; ✅
- **D)** covariância;
- **E)** quantil.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> A medida de variabilidade que permite comparar distribuições diferentes é o coeficiente de variação, que é a razão
> entre o desvio padrão e a média.
> C
> ​ =
> V
> ​μ
> σ
> V
> ​ =
> R
> C
> ​
> =
> (
> V)2
> ​
> μ2
> V X
> (
> )
> Questões Comentadas – FGV
> Coeficiente de Variação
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

## (sem heading) (8)

### Q2 · #4001335345 · FGV Analista Tributário da Receita Federal do Brasil (RFB) 2023 · sem resposta ⚠️ fórmula/texto misturado

*Receita Federal do Brasil* · p. 45

Edson e Roberto fazem uma aposta jogando dois dados, ambos regulares. Edson ganha a aposta se saírem dois números
maiores do que 3. Caso contrário, ganha Roberto.
Eles pretendem fazer um jogo honesto. Se perder, Edson pagará a Roberto 10 reais.
Então, se perder, Roberto deverá pagar a Edson

- **A)** 18 reais.
- **B)** 24 reais.
- **C)** 30 reais. ✅
- **D)** 42 reais.
- **E)** 46 reais. ​ Medidas de Tendência Central Esperança: ​ ​ ​ Se X e Y forem independentes, então ​ Moda: Valor da variável com maior probabilidade ​ ​ Mediana: divide a distribuição em duas partes: pelo menos 50% são menores ou iguais à mediana e pelo menos 50% são maiores ou iguais ​ ​ E(X) = ​ x.P(X = x) ∑ E(k.X) = k.E(X) E(X ± k) = E(X) ± k E(X ± Y ) = E(X) ± E(Y ) E(X × Y ) = E(X) × E(Y ) Mo(k.X) = k.Mo(X) Mo(X ± k) = Mo(X) ± k Md(k.X) = k.Md(X) Md(X ± k) = Md(X) ± k ​ Questões Comentadas – FGV Medidas de Tendência Central

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Para que o jogo seja honesto é necessário que o ganho esperado seja igual para ambos os jogadores.
> Edson ganha se saírem dois números maiores do que 3. Há 3 possibilidades para isso, em cada dado, logo a
> probabilidade é:
> Como esse resultado precisa ocorrer para ambos os dados (interseção de eventos independentes), a probabilidade de
> Edson ganhar é o produto:
> Considerando que Roberto ganhará nos demais casos, a probabilidade de ele ganhar é complementar:
> Sabendo que Roberto ganhará 10 reais se ganhar, o seu ganho esperado é:
> Para que esse também seja o ganho esperado de Edson, o valor que ele deve receber, caso ganhe é:

### Q3 · #4001072428 · FGV Agente de Tributos Estaduais - Administração e Finanças (SEFAZ BA) 2022 · sem resposta ⚠️ fórmula

*Secretaria de Estado da Fazenda da Bahia* · p. 47

Uma variável aleatória discreta X tem a seguinte distribuição de probabilidades:
​
X
Prob(X)
0
0
1
2
3
K
​
P(X = 0) + P(X = 1) + P(X = 2) + P(X = 3) = 1
0 +
​ +
4
1
​ +
4
1
K = 1
K = 1 −
​ =
4
2
​ =
4
2
​2
1
E(X) = 0 × 0 + 1 ×
​ +
4
1
2 ×
​ +
4
1
3 ×
​ =
4
2
​ +
4
1
​ +
4
2
​ =
4
6
​4
9

A média de X é igual a

- **A)** 3,5.
- **B)** 4,0.
- **C)** 5,4.
- **D)** 6,2. ✅
- **E)** 7,0.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> A média (ou esperança) de uma variável é o produto dos valores da variável pelas respectivas probabilidades:

### Q11 · #1640220409 · FGV Analista Judiciário - Especialidade Estatístico (TJ RO) 2015 · sem resposta ⚠️ texto misturado

*Tribunal de Justiça do Estado de Rondônia* · p. 69

A função distribuição de probabilidade acumulada da variável “número de anos de experiência de magistrados” de um dado
tribunal é dada por:
Então, a probabilidade de que um magistrado escolhido ao acaso tenha experiência maior do que cinco anos e menor ou
igual a 15 anos é igual a:

- **A)** 0,39; F(1,5) = P(X ≤1,5) = P(X = −5) + P(X = −2) + P(X = 1) = 0,1 + 0,3 + 0,2 = 0,6 X x -2 -1 0 1 p(x) 0,1 0,2 0,3 0,4 F(x) X ∀x F(−0, 8) ≤ F(−0,8) = P(X ≤−0,8) = P(X = −2) + P(X = −1) = 0,1 + 0,2 = 0,3 ✅
- **B)** 0,45;
- **C)** 0,48;
- **D)** 0,57;
- **E)** 0,61.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> A probabilidade de P(5 < X
>  15) é igual à diferença entre os valores da função acumulada F(15) – F(5), uma vez que
> o intervalo não precisa ser adaptado, pois o extremo superior está contemplado e o inferior, não:
> A partir da função de distribuição acumulada, podemos calcular a mediana da distribuição. A
> mediana é, assim como a esperança e a moda, uma medida de tendência central, mas também
> uma medida separatriz, ou seja, que separa a distribuição em partes iguais.
> Ela divide a distribuição em 2 partes iguais, de forma que 50% das observações fiquem abaixo
> dessa medida e 50% das observações fiquem acima. Portanto, a mediana é o valor de
>  para o
> qual a f.d.a. é igual a 50%.
> Outras medidas separatrizes são os quartis da distribuição (Q1, Q2 e Q3), os quais dividem a
> distribuição em 4 partes iguais.
> ≤
> P(5 < X ≤15) = P(X ≤15) −P(X ≤5) = F(15) −F(5) = 0,69 −0,30 = 0,39
> Quartis e Mediana
> X
> ​
> F x
> ​ = 50% = 0,5
> (
> Mediana)
> ​
>
> O primeiro quartil (Q1) deixa 25% das observações abaixo e 75%, acima; o segundo quartil (Q2)
> deixa 50% das observações abaixo e 50%, acima; e o terceiro quartil (Q3) deixa 75% das
> observações abaixo e 25%, acima. Note que a mediana equivale ao segundo quartil!
> Assim, os valores da f.d.a. no primeiro, no segundo e no terceiro quartis são:
> Para as variáveis discretas, pode não ser possível encontrar valores para
>  que separem a
> distribuição exatamente nesses percentuais. Nesses casos, devemos encontrar os valores de
> para os quais a f.d.a. apresenta valores maiores (ou iguais) a esses percentuais:
> Para ilustrar, replicamos a tabela com os valores da f.d.a. (em percentual) para o lançamento do
> dado:
> Podemos observar que não há um valor de X para o qual a f.d.a. é exatamente igual a 25%. Por
> isso, escolhemos a probabilidade imediatamente superior, qual seja, de 33,3%, associada a X =
> 2. Com isso, concluímos que o primeiro quartil é:
> Também observamos que não há um valor de X para o qual a f.d.a. seja exatamente igual a 75%.
> A probabilidade imediatamente superior é de 83,3%, associada a X = 5. Logo, o terceiro quartil
> F x
> ​ =
> (
> Q1)
> 25% = 0,25
> F x
> ​ =
> (
> Q2)
> F x
> ​ =
> (
> Med)
> 50% = 0,5
> F x
> ​ =
> (
> Q3)
> 75% = 0,75
> x
> X
> F x
> ​ ≥
> (
> Q1)
> 25%
> F x
> ​ =
> (
> Q2)
> F x
> ​ ≥
> (
> Med)
> 50%
> F x
> ​ ≥
> (
> Q3)
> 75%
> ​
> ​x
> ​
> F x = P(X ≤x)
> ( )
> ​1
> ​
> 16,7%
> ​2
> ​
> 33,3%
> ​3
> ​
> 50%
> ​4
> ​
> 66,7%
> ​5
> ​
> 83,3%
> ​6
> ​
> 100%
> ​
> x
> ​ =
> Q1
> 2
>
> é
> Em relação à mediana, podemos observar que a f.d.a. para X = 3 é exatamente
> .
> Isso significa que
> […]

### Q13 · #4001928514 · FGV Auditor de Controle Externo - Área Comum (TCE PI) 2025 · sem resposta ⚠️ texto misturado

*Tribunal de Contas do Estado do Piauí* · p. 100

Uma variável aleatória discreta X tem a seguinte função de probabilidade:

A variância de X é então igual a

- **A)** 3,4. ± 2 Questões Comentadas – FGV Variância e Desvio Padrão
- **B)** 3,6.
- **C)** 3,8.
- **D)** 4,0.
- **E)** 4,2. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> A variância pode ser calculada como:
> Para calcular a esperança, multiplicamos os valores da variável pelas probabilidades correspondentes:
> Para calcular
> , elevamos os valores da variável ao quadrado e multiplicamos pelas probabilidades
> correspondentes:
> Agora, podemos calcular a variância:

### Q17 · #4001270011 · FGV Analista Judiciário - Área Administrativa - Estatístico (Poder Judiciário da União) 2022 · sem resposta ⚠️ fórmula

*Tribunal Regional do Trabalho da Paraíba (13ª Região)* · p. 108

X₁, X₂, X₃ são variáveis aleatórias independentes tais que
E[ X₁ ] = = 2, Var[ X₁ ] = 9, E[ X₂ ] = - 1, Var [ X₂ ] = 4,
E[ X₃ ] = 2, Var[ X₃ ] =1.
μ = E(X) =
​x × p(x)
∑
E(X) = 2 × 0,2 + 4 × 0,1 + 6 × 0,4 + 8 × 0,1 + 10 × 0,2
E(X) = 0,4 + 0,4 + 2,4 + 0,8 + 2 = 6
Var(X) =
​(x −μ) × p(x)
∑
2
Var(X) = (2 −6) ×
2
0,2 + (4 −6) ×
2
0,1 + (6 −6) ×
2
0,4 + (8 −6) ×
2
0,1 + (10 −6) ×
2
0,2
Var(X) = (−4) ×
2
0,2 + (−2) ×
2
0,1 + (0) ×
2
0,4 + (2) ×
2
0,1 + (4) ×
2
0,2
Var(X) = 16 × 0,2 + 4 × 0,1 + 0 + 4 × 0,1 + 16 × 0,2
Var(X) = 3,2 + 0,4 + 0 + 0,4 + 3,2 = 7,2
E(Y ) = E(2.X + 5) = 2 × E(X) + 5 = 2 × 6 + 5 = 17
Var(Y ) = Var(2.X + 5) = 2 ×
2
Var(X) = 4 × 7,2 = 28,8
E(Y ) + Var(Y ) = 17 + 28,8 = 45,8

Se Y = 3X₁ - 3X₂ + 4X₃, então a soma dos valores da média e da variância de Y é igual a

- **A)** 150. ✅
- **B)** 160.
- **C)** 170.
- **D)** 180.
- **E)** 200.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Pelas propriedades da esperança, a esperança da soma de variáveis é igual à soma das esperanças; e a esperança da
> diferença entre variáveis é igual à diferença das esperanças. Além disso, quando uma variável é multiplicada por uma
> constante, a esperança da variável também é multiplicada pela mesma constante.
> Assim, a esperança de Y é dada por:
> Sabendo que
> ,
>  e
> , temos:
> Em relação à variância, para variáveis independentes, a variância tanto da soma quanto da diferença entre as variáveis
> é igual à soma das variâncias. Além disso, quando uma variável é multiplicada por uma constante, a variância da
> variável é multiplicada pelo quadrado dessa constante. Assim, a variância de Y é dada por:
> Sabendo que
> ,
>  e
> , temos:
> E a soma da variância com a esperança é:

### Q18 · #4000874019 · FGV Analista de Pesquisa E Informações - Estatística (FUNSAÚDE CE) 2021 · sem resposta ⚠️ fórmula

*Fundação Regional de Saúde do Estado do Ceará (CE)* · p. 109

Uma variável aleatória discreta X tem os seguintes valores possíveis e probabilidades associadas:
E(Y ) = E 3X
​ −3X
​ + 4X
​ =
(
1
2
3)
3.E X
​ −
(
1)
3.E X
​ +
(
2)
4.E(X
​)
3
E X
​ =
(
1)
2 E X
​ =
(
2)
−1
E X
​ =
(
3)
2
E(Y ) = 3 × 2 −3 × (−1) + 4 × 2 = 6 + 3 + 8 = 17
Var(Y ) = Var 3X
​ −3X
​ + 4X
​ =
(
1
2
3)
3 .Var X
​ +
2
(
1)
3 .Var X
​ +
2
(
2)
4 .Var X
​
2
(
3)
Var(Y ) = 9.Var X
​ +
(
1)
9.Var X
​ +
(
2)
16.Var(X
​)
3
Var X
​ =
(
1)
9 Var X
​ =
(
2)
4
Var X
​ =
(
3)
1
Var(Y ) = 9 × 9 + 9 × 4 + 16 × 1 = 81 + 36 + 16 = 133
E(Y ) + Var(Y ) = 17 + 133 = 150

A variância de X é igual a

- **A)** 2,0.
- **B)** 2,4.
- **C)** 2,8.
- **D)** 3,2. ✅
- **E)** 3,6.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Para calcular a variância, primeiro precisamos da média (ou esperança), dada pela soma dos produtos dos valores da
> variável pelas respectivas probabilidades:
> Agora, calculamos os desvios de cada resultado em relação à média e elevamos cada desvio ao quadrado.
> Em seguida, multiplicamos cada quadrado pela respectiva probabilidade e somamos todos os resultados:
> A variância é a soma dos resultados da última linha:

### Q19 · #4001416464 · FGV Engenheiro de Controle de Qualidade (IMBEL) 2021 · sem resposta ⚠️ fórmula

*Indústria de Material Bélico do Brasil* · p. 110

E(X) = (−1) × 0,4 + 1 × 0,2 + 3 × 0,4 = −0,4 + 0,2 + 1,2 = 1,0
V (X) =
​ X −E(X)
× P(X = x)
∑[
]2
x
-1
1
3
p(x)
0,4
0,2
0,4
x - E(X)
-2
0
2
[x - E(X)] ​
2
4
0
4
[x - E(X)] .p(x)
2
1,6
0
1,6
​
V (X) = 1,6 + 0 + 1,6 = 3,2

O estado de uma máquina pode ser representado por uma variável aleatória X, cujos valores indicam se a máquina está
funcionando (x=1), operando parcialmente (x=1/2) ou em manutenção (x=0).

A função de probabilidade desta variável aleatória é expressa a seguir:

p(𝑥) = {0,2, 𝑥 = 00,3, 𝑥 = 1/2 0,5, = 1}

O valor esperado e a variância desta variável valem, respectivamente,

- **A)** 0,50 e 0,1525
- **B)** 0,50 e 0,1575
- **C)** 0,65 e 0,1525 ✅
- **D)** 0,65 e 0,1575
- **E)** 0,75 e 0,1575

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Pela função de probabilidade apresentada:
> a probabilidade de
>  é
> ;
> a probabilidade de
>  é
> ; e
> a probabilidade de
>  é
> .
> Para calcular o valor esperado, multiplicamos os valores da variável pelas respectivas probabilidades e somamos os
> produtos:
> Para calcular a variância, primeiro calculamos os desvios de cada resultado em relação à média (ou esperança) e
> elevamos o resultado ao quadrado, conforme indicado na tabela a seguir:
> X = 0
> P(X = 0) = 0,2
> X =
> ​2
> 1
> P
> X =
> ​
> =
> (
> 2
> 1)
> 0,3
> X = 1
> P(X = 1) = 0,5
> E(X) =
> ​x × P(X = x)
> ∑
> E(X) = 0 × 0,2 +
> ​ ×
> 2
> 1
> 0,3 + 1 × 0,5 = 0 + 0,15 + 0,5 = 0,65
>
> Agora, multiplicamos esses resultados pelas respectivas probabilidades:

### Q25 · #4001080554 · FGV Analista de Dados e Pesquisas (MP SC) 2022 · sem resposta ⚠️ texto misturado

*Ministério Público do Estado de Santa Catarina* · p. 148

As variáveis aleatórias X e Y são tais que 𝑉𝑎𝑟(𝑋) = 1, 𝑉𝑎𝑟(𝑌) = 4 e 𝐶𝑜𝑣(𝑋, 𝑌) = −1.
O valor de 𝑉𝑎𝑟(𝑌 − 2𝑋) é:

- **A)** 0 Questões Comentadas – FGV Variância da Soma e da Diferença Var(X −Y ) = Var(X) + Var(Y ) −2 × Cov(X, Y ) 0 = 8 + 2 −2 × Cov(X, Y ) 2 × Cov(X, Y ) = 10 Cov(X, Y ) = 5
- **B)** 4
- **C)** 6
- **D)** 8
- **E)** 12 ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Para calcular a variância da diferença, somamos as variâncias e subtraímos o dobro da covariância:
> Quando multiplicamos uma variável por uma constante, a covariância é multiplicada pela mesma constante, enquanto
> a variância é multiplicada pelo quadrado da constante:
> O enunciado informa que
>  e
> , logo:

## Mapa de headings

Lido pelo simulado-banco, banco-questoes e bloco-banco (coluna Ref. TEC = #id da questão).

| # | Heading | Ref. TEC | Como |
| --- | --- | --- | --- |
| 1 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4001335360 | página |
| 4 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4001041605 | página |
| 5 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4001240586 | página |
| 6 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #62633719 | página |
| 7 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #1024267234 | página |
| 8 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #1930466608 | página |
| 9 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4002024273 | PDF de um tema |
| 10 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #62643275 | PDF de um tema |
| 12 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4002122544 | PDF de um tema |
| 14 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4001425893 | página |
| 15 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4001041606 | página |
| 16 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4001269954 | página |
| 20 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4000874130 | página |
| 21 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #62637852 | página |
| 22 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #497038897 | PDF de um tema |
| 23 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4000991039 | página |
| 24 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4001425885 | página |
| 26 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4001112284 | página |
| 27 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #1947512725 | página |
| 28 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #1729823519 | página |
| 29 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #1526434571 | página |
| 30 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4001425845 | página |
