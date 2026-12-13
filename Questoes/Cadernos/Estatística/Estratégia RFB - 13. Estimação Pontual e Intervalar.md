---
tipo: caderno-estrategia
data: 2026-12-13
idCaderno: 993785034
caderno: "Estratégia RFB · 13. Estimação Pontual e Intervalar"
materia: Estatística
questoes: 60
banca: "FGV"
bancas: {"FGV": 60}
ano_min: 2016
ano_max: 2025
fiscal_pct: 22
fonte: "inbox/RFB/Estatistica/md/13. Estimação Pontual e Intervalar.md"
pontos: "[[Questoes/Cadernos/Estatística/Estratégia RFB - 13. Estimação Pontual e Intervalar]]"
---
# Caderno — Estratégia RFB · 13. Estimação Pontual e Intervalar

Questões FGV do PDF do curso (`inbox/RFB/Estatistica/md/13. Estimação Pontual e Intervalar.md`), gravadas por `PY/estrategia-caderno.py`. Não edite à mão: regerar sobrescreve. Gabarito do próprio PDF. O heading de cada questão está na tabela do fim (o /simulado e o /caderno só sorteiam as que estão nela; ⚠️ = depende de figura ou tem fórmula quebrada na extração, fora da tabela).

Questões: 60. No mapa de headings: 41.

## Dimensionamento da Amostra e ICs Complementares (41)

### Q1 · #1810315288 · FGV Tecnologista - Estatística (IBGE) 2016 · sem resposta

*Instituto Brasileiro de Geografia e Estatística* · p. 28

Suponha que uma amostra de tamanho n = 5 é extraída de uma população Normal, com média desconhecida, obtendo as
seguintes observações:
X₁ = 3, X₂ = 5, X₃ = 6, X₄ = 9 e X₅ = 12.
São dados ainda os seguintes valores, retirados da tabela da distribuição Qui-Quadrado:
P (
 < 5) ≅ 0,713 e P (
 < 12,5) ≅ 0,986
P (
 > 5) ≅ 0,854 e P (
 > 12,5) ≅ 0,971
Se a população tem variância verdadeira σ² = 4, em nova amostra (n=5), a probabilidade de se observar uma variância
amostral maior do que a anterior é de:

- **A)** 0,014; ✅
- **B)** 0,029;
- **C)** 0,146;
- **D)** 0,287;
- **E)** 0,713.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Para resolver essa questão, vamos primeiro calcular a variância amostral obtida nessa primeira amostra:
> Para isso, precisamos da média amostral:
> s =
> 2
> ​
> n −1
> ​(X
> ​ −
> )
> ∑
> i
> X
> 2
> =
> X
> ​ =
> 5
> 3 + 5 + 6 + 9 + 12
> ​ =
> 5
> 35
> 7
>
> Agora, podemos calcular a variância dessa primeira amostra:
> Para calcular a probabilidade de a variância amostral ser
> , consideramos que esse estimador segue uma
> distribuição qui-quadrado com n – 1 graus de liberdade, multiplicada por
> :
> Sabendo que a variância populacional é
>  e que o tamanho da amostra é
> , então:
> Portanto, a variância amostral segue a mesma distribuição de
> . A probabilidade de
>  é, portanto:
> O enunciado informa que
> . A probabilidade
>  é complementar:
> Para uma amostragem estratificada, com  estratos, a média amostral será calculada como:
> Nessa expressão,
>  é o tamanho de cada estrato;
>  é o tamanho total da população; e
> , a
> média amostral observada para cada estrato.
> Ou seja, calculamos a média
>  para cada estrato , multiplicamos pelo tamanho do estrato
> e dividimos pelo tamanho total
> .
> Para ilustrar, vamos supor uma população dividida em 3 estratos, com os seguintes tamanhos N
> e os seguintes valores de média amostral
>  para cada estrato i:
> s
> ​ =
> 1
> 2
> 4
> (3 −7) + (5 −7) + (6 −7) + (9 −7) + (12 −7)
> 2
> 2
> 2
> 2
> 2
> s
> ​ =
> 1
> 2
> ​ =
> 4
> (−4) + (−2) + (−1) + (2) + (5)
> 2
> 2
> 2
> 2
> 2
> ​ =
> 4
> 16 + 4 + 1 + 4 + 25
> ​ =
> 4
> 50
> 12,5
> s >
> 2
> 12,5
> ​
> (n −1
> σ2
> )
> s =
> 2
> ​
> .X
> ​
> (n −1
> σ2
> )
> n−1
> 2
> σ =
> 2
> 4
> n = 5
> s =
> 2
> ​
> .X
> ​ =
> (5 −1
> 4
> )
> 5−1
> 2
> X
> ​4
> 2
> X
> ​4
> 2
> s >
> 2
> 12,5
> P s > 12,5 =
> ( 2
> )
> P(X
> ​ >
> 4
> 2
> 12,5)
> P X
> ​ < 12,5 =
> (
> 4
> 2
> )
> 0,986
> P(X
> ​ >
> 4
> 2
> 12,5)
> P X
> ​ > 12,5 =
> (
> 4
> 2
> )
> 1 −P X
> ​ < 12,5 =
> (
> 4
> 2
> )
> 1 −0,986 = 0,014
> Distribuições para Amostragem Estratificada
> k
> =
> X
> ​
> ​
> ​
> ∑i=1
> k
> N
> N
> ​i x
> ​i
> N
> ​i
> N
> ​
> x
> ​i
> ​
> x
> ​i
> i
> N
> ​i
> N
> ​i
> ​
> x
> ​i
>
> A média amostral para toda a população corresponde às médias amostrais dos estratos,
> ponderadas pelos respectivos tamanhos dos estratos:
> A razão entre o tamanho do estrato
>  e o tamanho total da população
>  pode ser chamada
> de peso do estrato (
> ).
> Nessa situação, para calcular a média amostral, basta multiplicar a média de cada estrato pelo
> respectivo peso e somar todos os resultados:
> Podemos calcular, ainda, a variância da média amostral:
> Pelas propriedades da variância, temos:
> Em que a variância da média amostral de cada estrato
>  é calculada pela razão entre a
> variância populacional do estrato e o tamanho da amostra do estrato:
> ​
> Estrato
> N ​i
> n ​i
> ​
> ​
> x
> ​i
> 1
> 50
> 5
> 2
> 2
> 30
> 3
> 3
> 3
> 20
> 2
> 4
> ​
> =
> X
> ​ =
> 50 + 30 + 20
> 50 × 2 + 30 × 3 + 20 × 4
> ​ =
> […]

### Q3 · #4001730576 · FGV Auditor de Controle Externo - Área Administrativa - Especialidade Ciência de Dados (TCE PA) 2024 · sem resposta

*Tribunal de Contas do Estado do Pará* · p. 38

Os candidatos de um concurso público realizaram um teste de redação que vale até 1000 pontos. 5000 candidatos realizaram
o teste, o que gerou uma distribuição das notas cuja média foi de 600 pontos e cujo desvio padrão foi de 90 pontos.

Dessa distribuição são retiradas 40 novas amostras, com 100 notas em cada amostra, sem reposição.

Dados: √4999 =70,7; 100/101 =0,99

O desvio-padrão da distribuição das 40 médias obtidas a partir das novas amostras (de 100 notas) retiradas é igual a

- **A)** 8,91. ✅
- **B)** 9.
- **C)** 60.
- **D)** 89,1.
- **E)** 90.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Precisamos calcular o desvio padrão das médias amostrais. Para uma população infinita, a variância da média amostral
> é a razão entre a variância da população e a média:
> Considerando que a população é finita e que as amostras foram selecionadas sem reposição, devemos multiplicar
> pelo fator de correção:
> E o desvio padrão (ou erro padrão) da média amostral é a raiz quadrada desse resultado:
> Var
> =
> (X)
> ​
> n
> σ2
> Var
> =
> (X)
> ​ ×
> n
> σ2
> ​
> N −1
> N −n
> EP
> =
> (X)
> ​ =
> Var(
> )
> X
> ​
> ​ ×
> ​
> n
> σ2
> N −1
> N −n
>
> O enunciado informa que:
> O número total de candidatos que realizaram o teste (população) é
> ;
> O desvio padrão da população é
> ;
> O tamanho de cada amostra é
> .
> Com isso, podemos calcular o desvio padrão:
> Agora, vamos utilizar o dado fornecido de que
> :
> Logo, o desvio padrão é:

### Q4 · #4001328337 · FGV Auditor de Controle Externo - Auditoria Governamental (TCE ES) 2022 · sem resposta

*Tribunal de Contas do Estado do Espírito Santo* · p. 39

A distribuição do comprimento de pranchas de surfe fabricadas por um artesão segue uma distribuição uniforme em [t-1/2,
t+1/2], com t > 0.
Suponha que uma amostra aleatória de 12 pranchas é medida, e a média amostral, X_b, é calculada.
Nesse caso:

- **A)** a esperança de X_b é t e Pr (X_b < t - 1/6) é aproximadamente 95%;
- **B)** a esperança de X_b é t/2 e Pr (X_b > t + 1/6) é aproximadamente 95%;
- **C)** a esperança de X_b é t/2 e Pr (X_b <= t - 1/6) é aproximadamente 97%;
- **D)** a esperança de X_b é t/4 e Pr (X_b > t + 1/6) é aproximadamente 2,5%;
- **E)** a esperança de X_b é t e Pr (X_b <= t - 1/6) é aproximadamente 2,5%. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> O enunciado informa que a variável segue distribuição uniforme no intervalo
> . Assim, a média e a
> variância de cada variável são:
> N = 5000
> σ = 90
> n = 100
> EP
> =
> (X)
> ​ =
> ​ ×
> ​
> 100
> 902
> 5000 −1
> 5000 −100
> ​ ×
> 10
> 90
> ​ =
> ​
> 4999
> 4900
> 9 ×
> ​ =
> ​
> 4999
> 70
> 9 ×
> ​
> 70,7
> 70
> ​ =
> 101
> 100
> 0,99
> ​ =
> 70,7
> 70
> ​ =
> 707
> 700
> ​ =
> 7 × 101
> 7 × 100
> ​ =
> 101
> 100
> 0,99
> EP
> =
> (X)
> 9 × 0,99 = 8,91
> t −
> ​, t +
> ​
> [
> 2
> 1
> 2
> 1]
>
> Com base no teorema central do limite, podemos aproximar a média de 12 variáveis a uma distribuição normal, cuja
> média é:
> Com isso, verificamos que as alternativas B, C e D estão erradas. Ademais, a variância é:
> E o desvio padrão é a raiz quadrada:
> Portanto, a transformação para a normal padrão é:
> Assim, a probabilidade associada a
>  corresponde ao seguinte valor de z:
> Em outras palavras, a probabilidade indicada nas alternativas A e E
>  corresponde à probabilidade
> , que é aproximadamente 2,5% (e não 95%).

### Q6 · #4001270127 · FGV Analista Judiciário - Área Administrativa - Estatístico (Poder Judiciário da União) 2022 · sem resposta

*Tribunal Regional do Trabalho da Paraíba (13ª Região)* · p. 41

Considere uma amostra aleatória simples X₁, X₂ ..., Xₙ de uma variável normalmente distribuída com média  e variância σ² e
as estatísticas suficientes x̅ e ∑ (Xᵢ - x̅ )².
Analise as afirmativas a seguir e assinale V para a verdadeira e F para a falsa.
I. x̅ tem distribuição N(μ, σ²/N)
II. ∑ (Xᵢ - X)² / σ² tem distribuição qui-quadrado com (n – 1) graus de liberdade.
III. x̅ e ∑(Xᵢ - x̅)² são independentes.
As afirmativas são, respectivamente,

- **A)** V, F e F.
- **B)** F, V e V.
- **C)** V, F e V.
- **D)** F, V e F.
- **E)** V, V e V. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Quando a população segue distribuição normal, com média
>  e variância
> , a média amostral segue distribuição
> normal, com média
>  e variância
> . Logo, a afirmativa I é verdadeira.
> Nessa situação, o estimador para a variância (variância amostral)
> , multiplicado pelo fator
> , segue distribuição qui-quadrado com
>  graus de liberdade:
> Assim, de fato,
>  segue distribuição qui-quadrado com
>  graus de liberdade e a afirmativa II
> é verdadeira. Por fim, a afirmativa III também é verdadeira, pois a média amostral e a variância amostral, para uma
> população normal, são independentes.

### Q9 · #4001271038 · FGV Analista Judiciário - Área Administrativa - Estatístico (Poder Judiciário da União) 2022 · sem resposta

*Tribunal Regional do Trabalho da Paraíba (13ª Região)* · p. 53

Suponha que X₁, X₂, ..., Xₙ seja uma amostra aleatória da densidade f(x; θ) = θxᵒ ⁻¹, se 0 < x < 1, f( x ) = 0 nos demais casos, θ
> 0. Uma estatística suficiente para θ é dada por

- **A)** S = ∑ⁿᵢ = 1 Xᵢ
- **B)** S = 1/∑ⁿᵢ = 1 Xᵢ
- **C)** S = ∑ⁿᵢ = 1 X²ᵢ
- **D)** S = ∏ⁿᵢ = 1 Xᵢ ✅
- **E)** S = máx{Xᵢ}

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Para resolver essa questão, vamos utilizar o teorema de Neyman-Fisher. A função conjunta da amostra é:
> Para a estatística
> , temos:
> Que não depende de qualquer valor da amostra além da estatística. Assim, temos
> , tal
> que:
> Assim concluímos que
>  é uma estatística suficiente para
> . Com qualquer outra estatística indicada
> dentre as alternativas, não será possível aplicar o teorema.
> Não viés
> g = θ .(1 −
> t
> θ)3−t
> θ
> t
> h =
> θ
> .(1 −
> −x
> ​.x
> ​+x
> ​+x
> ​
> 2
> 3
> 2
> 3
> θ)x
> ​.x
> ​−x
> ​−x
> ​
> 2
> 3
> 2
> 3
> θ
> f(x, θ)
> g(θ, t)
> h(x)
> f(x, θ) = θ.x
> ​ ×
> 1
> θ−1
> … × θ.x
> ​ =
> n
> θ−1
> θ
> x
> ​ × … × x
> ​
> n (
> 1
> n)θ−1
> S =
> ​X
> ​ =
> ∏i=1
> n
> i
> x
> ​ ×
> 1
> … × x
> ​n
> f(x, θ) = θ .S
> n
> θ−1
> f(x, θ) = g(θ, S) × h(x)
> g(θ, S) = θ .S
> n
> θ−1
> h(x) = 1
> S =
> ​X
> ​
> ∏i=1
> n
> i
> θ
>
> Dizemos que um estimador
>  é não viesado (também chamado de não viciado ou não
> tendencioso) quando a sua esperança é igual ao parâmetro populacional  sendo estimado:
> Em relação aos principais estimadores que mencionamos anteriormente, temos:
> Logo, podemos afirmar que a média amostral
>  é um estimador não viesado (ENV) para a
> média populacional; o parâmetro amostral  é um ENV para o parâmetro populacional; e
>  é
> um ENV para a variância populacional.
> Apesar de
>  ser um estimador não tendencioso para a variância populacional, a sua raiz
> quadrada
>  é um estimador tendencioso para o desvio padrão populacional, ou seja, a
> esperança de
>  é diferente do desvio padrão populacional¹, embora seja o estimador mais
> comum.
> θ
> θ
> ​
> ​
> E
> ​ =
> (θ
> ​
> NT )
> θ
> ​
> E
> =
> (X)
> μ
> E
> ​ =
> (p)
> p
> E s
> =
> ( 2)
> σ2
> X
> ​p
> s2
> ​
> O estimador não tendencioso para a variância populacional é
> definido como:
> ​
> Já o estimador
> , com a divisão por
>  em vez
> de
> , é tendencioso, ou seja:
> ​
> s =
> 2
> ​
> n −1
> ​ (X
> ​ −
> )
> ∑
> i
> X
> 2
> s
> ​ =
> ∗
> 2
> ​
> n
> ​ (X
> ​ −
> )
> ∑
> i
> X
> 2
> n
> n −1
> E s
> ​ =
> ( ∗
> 2) σ2
> ​
> s2
> s =
> ​
> s2
> s
>
> Outra forma de descrever essa propriedade é com base no erro, que é a diferença entre o
> estimador e o parâmetro populacional:
> A esperança do erro é chamada de viés do estimador (ou tendenciosidade), denotado por
> :
> O viés pode ser calculado pelas propriedades da esperança:
> Assim, o viés representa a diferença entre a média (ou esperança) da estimativa e o parâmetro
> populacional estimado. Para um estimador
>  não tendencioso, a sua esperança é igual ao
> parâmetro populacional
> . Logo, o viés do estimador (esperança do erro) é nulo:
> ¹ Essa aparente discrepância decorre do fato de que a esperança da raiz quadrada é diferente
> da raiz quadrada da esperança:
> Cálculo do Viés para a Média
> […]

### Q10 · #4001243894 · FGV Analista Judiciário - Área Administrativa - Estatístico (Poder Judiciário da União) 2022 · sem resposta

*Tribunal Regional do Trabalho do Maranhão (16ª Região)* · p. 65

Atenção: tabelas das distribuições Normal-padrão e t-Student encontram-se abaixo. Use-as, se precisar.
Distribuição t de Student
μ
T

Suponha uma amostra X₁, X₂, X₃, X₄ de uma variável populacional com média μ e variância σ². Se 𝑋̅ é a média amostral,
assinale a opção que apresenta uma estatística não tendenciosa para σ²

- **A)** (X₁²+ X₂²+ X₃²+X₄²- 4𝑋̅²)/3 ✅
- **B)** (X₁²+ X₂²+ X₃²+X₄²)/3
- **C)** (X₁²+ X₂²+ X₃²+X₄²)/4
- **D)** (X₁²+ X₂²+ X₃²+X₄² -𝑋̅²)/3
- **E)** (X₁²+ X₂²+ X₃²+X₄² - 4𝑋̅²)/4

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Para identificar o estimador não tendencioso para a variância
> , precisamos calcular a sua esperança.
> A esperança do estimador da alternativa A é:
> Sendo
>  e
> , com
> , então:
> σ2
> E θ
> ​ =
> ( A)
> E
> ​
> =
> (
> 3
> X
> ​ + X
> ​ + X
> ​ + X
> ​ −4.
> 1
> 2
> 2
> 2
> 3
> 2
> 4
> 2
> X
> 2
> )
> ​
> 3
> E(X
> ​) + E(X
> ​) + E(X
> ​) + E(X
> ​) −4.E(
> )
> 1
> 2
> 2
> 2
> 3
> 2
> 4
> 2
> X
> 2
> E X
> ​ =
> (
> i
> 2)
> σ +
> 2
> μ2
> E
> =
> (X
> 2)
> ​ +
> n
> σ2
> μ2
> n = 4
> E θ
> ​ =
> ( A)
> ​
> 3
> σ + μ + σ + μ + σ + μ + σ + μ −4
> ​ + μ
> 2
> 2
> 2
> 2
> 2
> 2
> 2
> 2
> ( 4
> σ2
> 2)
>
> Que é igual ao parâmetro
>  estimado. Logo, esse estimador é não tendencioso.
> Mas, vejamos as demais alternativas. A esperança do estimador da alternativa B é:
> Sendo
> :
> Que é diferente de
> . Logo, esse estimador é tendencioso.
> Em relação ao estimador da alternativa C, temos:
> Sendo
> :
> Que também é diferente de
> . Logo, esse estimador é tendencioso. Vejamos o estimador da alternativa D:
> Sendo
>  e
> , com
> , então:
> Que é diferente de
> . Logo, esse estimador é tendencioso.
> Por fim, a esperança do estimador da alternativa E é:
> Sendo
>  e
> , com
> , então:
> E θ
> ​ =
> ( A)
> ​ =
> 3
> 4.σ + 4.μ −σ −4.μ
> 2
> 2
> 2
> 2
> ​ =
> 3
> 3.σ2
> σ2
> σ2
> E θ
> ​ =
> ( B)
> E
> ​
> =
> (
> 3
> X
> ​ + X
> ​ + X
> ​ + X
> ​
> 1
> 2
> 2
> 2
> 3
> 2
> 4
> 2
> )
> ​
> 3
> E(X ) + E(X
> ​) + E(X
> ​) + E(X
> ​)
> 1
> 2
> 2
> 2
> 3
> 2
> 4
> 2
> E X
> ​ =
> (
> i
> 2)
> σ +
> 2
> μ2
> E θ
> ​ =
> ( B)
> ​ =
> 3
> σ + μ + σ + μ + σ + μ + σ + μ
> 2
> 2
> 2
> 2
> 2
> 2
> 2
> 2
> ​ =
> 3
> 4.σ + 4.μ
> 2
> 2
> ​(σ +
> 3
> 4
> 2
> μ )
> 2
> σ2
> E θ
> ​ =
> ( C)
> E
> ​
> =
> (
> 4
> X
> ​ + X
> ​ + X
> ​ + X
> ​
> 1
> 2
> 2
> 2
> 3
> 2
> 4
> 2
> )
> ​
> 4
> E(X
> ​) + E(X
> ​) + E(X
> ​) + E(X
> ​)
> 1
> 2
> 2
> 2
> 3
> 2
> 4
> 2
> E X
> ​ =
> (
> i
> 2)
> σ +
> 2
> μ2
> E θ
> ​ =
> ( C)
> ​ =
> 4
> σ + μ + σ + μ + σ + μ + σ + μ
> 2
> 2
> 2
> 2
> 2
> 2
> 2
> 2
> ​ =
> 4
> 4.σ + 4.μ
> 2
> 2
> σ +
> 2
> μ2
> σ2
> E θ
> ​ =
> ( D)
> E
> ​
> =
> (
> 3
> X
> ​ + X
> ​ + X
> ​ + X
> ​ −
> 1
> 2
> 2
> 2
> 3
> 2
> 4
> 2
> X
> 2
> )
> ​
> 3
> E(X
> ​) + E(X
> ​) + E(X
> ​) + E(X
> ​) −E(
> )
> 1
> 2
> 2
> 2
> 3
> 2
> 4
> 2
> X
> 2
> E X
> ​ =
> (
> i
> 2)
> σ +
> 2
> μ2
> E
> =
> (X
> 2)
> ​ +
> n
> σ2
> μ2
> n = 4
> E θ
> ​ =
> ( D)
> ​
> 3
> σ + μ + σ + μ + σ + μ + σ + μ −
> ​ + μ
> 2
> 2
> 2
> 2
> 2
> 2
> 2
> 2
> ( 4
> σ2
> 2)
> E θ
> ​ =
> ( D)
> ​ =
> 3
> 4.σ + 4.μ −
> −4.μ
> 2
> 2
> 4
> σ2
> 2
> ​ −
> 3
> 4.σ2
> ​ =
> 12
> σ2
> ​ =
> 12
> 16.σ −σ
> 2
> 2
> =
> ​σ
> 12
> 15.σ2
> 4
> 5
> 2
> σ2
> E θ
> ​ =
> ( E)
> E
> ​
> =
> (
> 4
> X
> ​ + X
> ​ + X
> ​ + X
> ​ −4.
> 12
> 22
> 32
> 42
> X
> 2
> )
> ​
> 4
> E(X
> ​) + E(X
> ​) + E(X
> ​) + E(X
> ​) −4.E(
> )
> 12
> 22
> 32
> 42
> X
> 2
> E X
> ​ =
> (
> i
> 2)
> σ +
> 2
> μ2
> E
> =
> (X
> 2)
> ​ +
> n
> σ2
> μ2
> n = 4
> E θ
> ​ =
> ( D)
> ​
> 4
> σ + μ + σ + μ + σ + μ + σ + μ −4
> ​ + μ
> 2
> 2
> 2
> 2
> 2
> 2
> 2
> 2
> ( 4
> σ2
> 2)
>
> Que também é diferente de
> . Logo, esse estimador também é tendencioso.

### Q11 · #4000971695 · FGV Consultor do Tesouro Estadual - Ciências Econômicas (SEFAZ ES) 2021 · sem resposta

*Secretaria de Estado da Fazenda do Espírito Santo* · p. 98

Uma amostra aleatória simples de tamanho 4 de uma população normalmente distribuída forneceu os seguintes dados:
2,1 3,8 3,1 3,0
As estimativas de máxima verossimilhança da média e da variância populacionais são respectivamente

- **A)** 3,0 e 0,486.
- **B)** 2,8 e 0,386.
- **C)** 2,8 e 0,535.
- **D)** 3,0 e 0,544.
- **E)** 3,0 e 0,365. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Essa questão trabalha com o método de máxima verossimilhança para estimar a média e a variância de uma
> população com distribuição normal. Para estimar a média populacional, utilizamos a média amostral:
> Já a estimativa de máxima verossimilhança para a variância é o estimador tendencioso, em que dividimos a soma dos
> quadrados dos desvios por
> , e não por
> :
> Para calcular o numerador, vamos construir uma tabela com os desvios:
> E o numerador é a soma dos valores da última linha:
> =
> X
> ​ =
> n
> ​x
> ∑
> ​ =
> 4
> 2,1 + 3,8 + 3,1 + 3,0
> ​ =
> 4
> 12
> 3
> n
> n −1
> ​ =
> σ
> ​
> MV
> 2
> ​
> n
> ​ x
> ​ −
> ∑(
> i
> X)
> 2
>
> Para calcular o estimador da variância, dividimos esse resultado por
> :

### Q13 · #4001928519 · FGV Auditor de Controle Externo - Área Comum (TCE PI) 2025 · sem resposta

*Tribunal de Contas do Estado do Piauí* · p. 102

Um bom estimador de um parâmetro θ deve

- **A)** ser não tendencioso e ter variância grande.
- **B)** ser tendencioso e ter variância pequena.
- **C)** ser não tendencioso e ter variância pequena. ✅
- **D)** ser tendencioso e ter variância grande.
- **E)** ter tendência pequena, compensada por variância razoavelmente grande.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Dentre as propriedades dos estimadores, há o não viés, ou seja, um bom estimador deve ser não tendencioso. Além
> disso, ele deve ser eficiente, o que é inversamente relacionado à variância, ou seja, um bom estimador deve ter
> variância pequena.

### Q14 · #4001635567 · FGV Estatístico (SES-MT) 2024 · sem resposta

*Secretaria de Estado de Saúde de Mato Grosso* · p. 102

Uma amostra aleatória simples X₁, X₂, X₂, X₄, de tamanho 4, será obtida de uma variável populacional com média μ.
Considere os seguintes possíveis estimadores de μ:
T₁ = (X₁ + X₂ + X₃ + X₄) / 4
Questões Comentadas - FGV
Estimação Pontual

T₂ = (X₁ + 2X₂ + 3X₃ + 4X₄) / 10
T₃ = X₄
T₄ = (X₁- X₂ + 3X₃- X₄) / 4
São estimadores não tendenciosos de μ:

- **A)** T₁ e T₃ , apenas.
- **B)** T₁ e T₂ , apenas.
- **C)** T₁, T₂ e T₃, apenas. ✅
- **D)** T₁, T₂,T₃ e T₄.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Para verificar se os estimadores são não tendenciosos, devemos calcular a esperança desses estimadores. Em relação ao
> primeiro estimador, temos:
> Considerando que a amostra segue a mesma distribuição da população, temos
> :
> Como a esperança do estimador é igual à esperança da variável, concluímos que o estimador é não tendencioso. Em
> relação ao segundo estimador, temos:
> Assim, o segundo estimador também é não tendencioso. Em relação ao terceiro estimador, temos:
> Logo, o terceiro estimador também é não tendencioso. Em relação ao quarto estimador, temos:
> Que é diferente de
> . Portanto, o quarto estimador é tendencioso.
> E T
> ​ =
> (
> 1)
> E
> ​
> =
> (
> 4
> X
> ​ + X
> ​ + X
> ​ + X
> ​
> 1
> 2
> 3
> 4 )
> ​
> 4
> E X
> ​ + E X
> ​ + E X
> ​ + E(X
> ​)
> (
> 1)
> (
> 2)
> (
> 3)
> 4
> E X
> ​ =
> (
> 1)
> E X
> ​ =
> (
> 2)
> E X
> ​ =
> (
> 3)
> E X
> ​ =
> (
> 4)
> E(X)
> E T
> ​ =
> (
> 1)
> ​ =
> 4
> E(X) + E(X) + E(X) + E(X)
> ​ =
> 4
> 4.E(X)
> E(X)
> E T
> ​ =
> (
> 2)
> E
> ​
> =
> (
> 10
> X
> ​ + 2.X
> ​ + 3.X
> ​ + 4.X
> ​
> 1
> 2
> 3
> 4 )
> ​
> 10
> E X
> ​ + 2.E X
> ​ + 3.E X
> ​ + 4.E(X
> ​)
> (
> 1)
> (
> 2)
> (
> 3)
> 4
> E T
> ​ =
> (
> 2)
> ​ =
> 10
> E(X) + 2.E(X) + 3.E(X) + 4.E(X)
> ​ =
> 10
> 10.E(X)
> E(X)
> E T
> ​ =
> (
> 3)
> E X
> ​ =
> (
> 4)
> E(X)
> E T
> ​ =
> (
> 4)
> E
> ​
> =
> (
> 4
> X
> ​ −X
> ​ + 3.X
> ​ −X
> ​
> 1
> 2
> 3
> 4 )
> ​
> 4
> E X
> ​ −E X
> ​ + 3.E X
> −E X
> ​
> (
> 1)
> (
> 2)
> (
> 3)
> (
> 4)
> E T
> =
> (
> 4)
> ​ =
> 4
> E(X) −E(X) + 3.E(X) −E(X)
> ​ =
> 4
> 2.E(X)
> ​
> 2
> E(X)
> E(X)

### Q15 · #4001693701 · FGV Tecnologista Pleno I - Desenvolvimento ou Aprimoramento de Sistema de Assimilação de Dados nas 2024 · sem resposta

*Instituto Nacional de Pesquisas Espaciais* · p. 104

Componentes do Sistema Terrestre (INPE)
Cientistas interessados em estimar os parâmetros de modelos de assimilação oceânica, utilizaram um método de estimação
cujo objetivo é minimizar a soma dos quadrados das diferenças entre o valor estimado e valor real.
Diante do exposto, assinale a opção que apresenta o método que se enquadra na descrição do objetivo acima.

- **A)** da máxima verossimilhança.
- **B)** bayesiano.
- **C)** do problema inverso.
- **D)** dos momentos.
- **E)** dos mínimos quadrados. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> O método de estimação que minimiza a soma dos quadrados das diferenças entre o valor estimado e o valor real é o
> método dos mínimos quadrados, como descrito na alternativa E. Em outras palavras, ele minimiza o erro quadrático
> total da amostra.
> O método de máxima verossimilhança (A) busca a estimativa para a qual a probabilidade de obter a amostra
> observada é a maior possível.
> O método dos momentos (D) iguala os momentos amostrais aos teóricos (ou populacionais).

### Q16 · #4001809933 · FGV Analista em Gestão Pública - Estatístico (Pref Vitória/ES) 2024 · sem resposta

*Prefeitura de Vitória (ES)* · p. 104

Avalie se as afirmativas a seguir, acerca das características de um bom estimador são falsas (F) ou verdadeiras (V).
(   ) Um bom estimador de um parâmetro θ deve ser não tendencioso para θ.
(   ) Um bom estimador de um parâmetro θ deve ter a maior variância possível.
(   ) Um bom estimador de um parâmetro θ deve ter erro médio quadrático máximo.
As afirmativas são, respectivamente,

- **A)** F – F – F.
- **B)** F – V – F.
- **C)** V – V – V.
- **D)** V – F – F. ✅
- **E)** V – F – V.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Para resolver essa questão precisamos conhecer as propriedades dos estimadores.
> A primeira afirmativa é verdadeira, porque a não tendência (ou o não viés) é, de fato, uma das propriedades dos
> estimadores. Logo, um bom estimador deve realmente ser não tendencioso.
> A segunda afirmativa é falsa, porque a variância está inversamente relacionada à precisão do estimador, de modo que
> quanto maior a variância, menor a precisão. Assim, um bom estimador deve ter a menor variância possível.
> A terceira afirmativa também é falsa, porque o erro quadrático médio, que é a soma da variância com o quadrado do
> viés, também deve ser o menor possível.

### Q17 · #4001662864 · FGV Analista de Controle Externo - Especialidade: Controle Externo (TCE GO) 2024 · sem resposta

*Tribunal de Contas do Estado de Goiás* · p. 105

Num processo de estimação pontual de um parâmetro θ por um estimador T, avalie se as seguintes propriedades de T são
desejáveis:
I. T deve ser tendencioso para θ.
II. T deve ter variância pequena.
III. T deve ter o maior erro quadrático médio possível.
Está correto apenas o que se afirma em

- **A)** I.
- **B)** II. ✅
- **C)** III.
- **D)** I e III.
- **E)** II e III.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Novamente, precisamos das propriedades dos estimadores.
> Em relação à afirmativa I, a um bom estimador deve ser não tendencioso, isto é, a sua esperança deve ser igual ao
> parâmetro populacional estimado. Logo, a afirmativa I é falsa.
> Em relação à afirmativa II, a variância está inversamente relacionada à precisão do estimador, de modo que quanto
> maior a variância, menor a precisão. Assim, um bom estimador deve ter variância pequena. Logo, a afirmativa II é
> verdadeira.
> Em relação à afirmativa III, o erro quadrático médio, que é a soma da variância com o quadrado do viés, deve ser o
> menor possível. Logo, a afirmativa III é falsa.

### Q18 · #4001684358 · FGV Auditor Federal de Finanças e Controle - Econômico Financeira (STN) 2024 · sem resposta

*Secretaria do Tesouro Nacional* · p. 106

Suponha que uma amostra aleatória simples X₁, X₂, ...,
, de tamanho n, será observada para se estimar a média μ de
uma variável populacional suposta normalmente distribuída com média μ e variância σ².
O pesquisador cogita usar a média amostral 𝑋̅ como estimador de μ. Avalie se, nessas condições, as seguintes afirmativas
acerca das propriedades de 𝑋̅ estão corretas:
I. 𝑋̅ é estimador não tendencioso de variância uniformemente mínima de μ.
II. 𝑋̅ é estimador de máxima verossimilhança de μ.
III. 𝑋̅ é uma estatística suficiente.
Está correto o que se afirma em

- **A)** I, apenas.
- **B)** I e II, apenas.
- **C)** I e III, apenas.
- **D)** II e III, apenas.
- **E)** I, II e III. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Vamos analisar as afirmativas, em relação à média amostral.
> Em relação à afirmativa I, a média amostral é, de fato, um estimador eficiente para a média de uma população normal,
> ou seja, ele é não tendencioso e de variância mínima. Logo, a afirmativa I está certa.
>
> Em relação à afirmativa II, a média amostral é, de fato, o estimador para a média de uma população normal, obtido
> pelo método da máxima verossimilhança, logo, a afirmativa II está certa.
> Em relação à afirmativa III, a média amostral é, sim, uma estatística suficiente, pois ela captura todas as informações
> disponíveis na amostra, para estimar a média populacional.

### Q19 · #4001864581 · FGV Analista Judiciário - Estatística (TJ RR) 2024 · sem resposta

*Tribunal de Justiça do Estado de Roraima* · p. 107

Considere uma amostra aleatória simples X₁, X₂,..., Xₙ de uma variável aleatória populacional X com média μ e variância σ².
Sejam: 𝑋̅ =
 e 𝑆² =
Em relação à estimação de μ e de σ², avalie se as seguintes afirmativas são verdadeiras (V) ou falsas (F).
(  ) 𝑋̅ é estimador não tendencioso de variância uniformemente mínima de μ.
(  ) 𝑆² é estimador não tendencioso de σ².
(  ) 𝑋̅ é estimador de máxima verossimilhança de μ.
(  ) 𝑆² é estimador de máxima verossimilhança de σ².
As afirmativas são, respectivamente,

- **A)** V – V – V – V.
- **B)** V – F – V – V. ✅
- **C)** V – V – F – F.
- **D)** F – V – F – V.
- **E)** F – F – V – V.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Vamos analisar as afirmativas, em relação aos estimadores
>  e
> .
> Em relação à primeira afirmativa, a média amostral
>  é realmente o estimador não tendencioso de variância mínima
> para a média populacional. Logo, essa afirmativa é verdadeira.
> Em relação à segunda afirmativa, o estimador
> , em que dividimos a soma dos quadrados dos desvios por
> , é um
> estimador tendencioso para a variância populacional. O estimador não tendencioso é aquele em que dividimos por
> . Logo, essa afirmativa é falsa.
> Ademais, quando utilizamos o método da máxima verossimilhança, para uma população normal, obtemos a média
> amostral
>  como estimador para a média populacional (logo, a terceira afirmativa é verdadeira) e
>  como estimador
> (tendencioso) para a variância populacional (logo, a quarta afirmativa é verdadeira).
> X
> S2
> X
> S2
> n
> n −1
> X
> S2

### Q20 · #4001635558 · FGV Estatístico (SES-MT) 2024 · sem resposta

*Secretaria de Estado de Saúde de Mato Grosso* · p. 108

Uma amostra aleatória simples X₁, X₂, ..., Xₙ de tamanho n será obtida de uma variável aleatória populacional
normalmente distribuída com média μ e variância σ².
Se 𝑋̅ e s² =
 /(𝑛 − 1) são a média amostral e a variância amostral de μ e de σ², respectivamente, então
os estimadores de máxima verossimilhança de μ e de σ² são, respectivamente,

- **A)** n𝑋̅ e (n – 1)s²/n.
- **B)** (n – 1) 𝑋̅/n e s².
- **C)** 𝑋̅ e s².
- **D)** 𝑋̅ e (n – 1)s²/n. ✅

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> O estimador de máxima verossimilhança para a média de uma população com distribuição normal é a média amostral
> .
> E para a variância da população é o estimador tendencioso, em que dividimos a soma dos quadrados dos desvios por
> :
> Portanto, a partir do estimador não tendencioso para a variância
> , devemos multiplicá-lo
> por
>  e dividi-lo por
>  para obter o estimador de máxima verossimilhança:

### Q22 · #4001864596 · FGV Analista Judiciário - Estatística (TJ RR) 2024 · sem resposta

*Tribunal de Justiça do Estado de Roraima* · p. 111

A seguinte amostra aleatória simples foi observada de uma distribuição Bernoulli(p):
1 1 0 0 0 1 0 1 0 1 0 0 0 0 1 0 1 1 1 0 1 1 0 0 1
Nesse caso, a estimativa de máxima verossimilhança de p é igual a

- **A)** 0,24
- **B)** 0,30
- **C)** 0,36
- **D)** 0,48 ✅
- **E)** 0,54

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> P(X < 2) = P(X = 0) + P(X = 1) = e
> +
> −4
> 4.e
> =
> −4
> 5.e
> ≅
> −4
> 5 × 0,018 = 0,09
> P(X ≥2) = 1 −0,09 = 0,91
> f(θ, x) =
> ​
> x!
> e
> .θ
> −θ
> x
> L(θ,  x
> ​)
> i
> L θ,  x
> ​ =
> (
> i)
> ​f(θ, x
> ​) =
> ∏i=1
> n
> i
> ​ ×
> x
> ​!
> 1
> e
> .θ
> −θ
> x
> ​1
> ​ ×
> x
> ​!
> 2
> e
> .θ
> −θ
> x
> ​2
> … ×
> ​ =
> x
> ​!
> n
> e
> .θ
> −θ
> x
> ​n
> ​
> ​ x
> ​!
> ∏i=1
> n
> (
> i )
> e
> .θ
> −n.θ
> ​ x
> ​
> ∑i=1
> n
> i
> ln L θ,  x
> ​ =
> (
> i)
> ln (e
> ) +
> −n.θ
> ln θ
> −
> (
> ​ x
> ​
> ∑i=1
> n
> i)
> ​ln x
> ​! =
> ∑i=1
> n
> (
> i )
> −n.θ +
> ​x
> ​. ln θ −
> ∑i=1
> n
> i
> ​ln (x
> ​!)
> ∑i=1
> n
> i
> θ
> ​ =
> ∂θ
> ∂ln L θ,  x
> ​
> (
> i)
> −n +
> ​ =
> θ
> ​x
> ​
> ∑i=1
> n
> i
> 0
> ​ =
> θ
> ​x
> ​
> ∑i=1
> n
> i
> n
> θ =
> ​
> n
> ​x
> ​
> ∑i=1
> n
> i
>
> A estimativa de máxima verossimilhança para a proporção populacional p é a proporção amostral, dada pela soma dos
> elementos, dividida pela quantidade total de elementos:

### Q24 · #4001693697 · FGV Tecnologista Pleno I - Desenvolvimento ou Aprimoramento de Sistema de Assimilação de Dados nas 2024 · sem resposta

*Instituto Nacional de Pesquisas Espaciais* · p. 113

Componentes do Sistema Terrestre (INPE)
Uma empresa faz pesquisas na área ambiental. Sabe-se que o tempo entre secas (em anos) em determinada região no Brasil
segue uma distribuição exponencial com parâmetro β.

Considere uma amostra de tamanho 5 cujos elementos são 15, 18, 20, 22 e 25.

Aplicando o método da máxima verossimilhança, o valor da estimativa de β é

- **A)** 0,01.
- **B)** 0,03.
- **C)** 0,05. ✅
- **D)** 0,10.
- **E)** 0,12.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> =
> θ
> ​ =
> X
> 1
> ​
> ​X
> ​
> ∑i=1
> n
> i
> n
> f(θ, x) =
> θ.e−θ.x
> L(θ,  x
> ​)
> i
> L θ,  x
> ​ =
> (
> i)
> θ.e
> ×
> −θ.x
> ​1
> θ.e
> ×
> −θ.x
> ​2
> … × θ.e
> =
> −θ.x
> ​n
> θ .e
> n
> −θ.
> ​ x
> ​
> ∑i=1
> n
> i
> ln L θ,  x
> ​ =
> (
> i)
> ln θ .e
> =
> ( n
> −θ.
> ​ x
> ​
> ∑i=1
> n
> i)
> n. ln θ −θ.
> ​x
> ​
> ∑i=1
> n
> i
> ​ =
> ∂θ
> ∂ln L θ,  x
> ​
> (
> i)
> ​ −
> θ
> n
> ​x
> ​ =
> ∑i=1
> n
> i
> 0
> ​ =
> θ
> n
> ​x
> ​
> ∑i=1
> n
> i
> θ =
> ​ =
> ​x
> ​
> ∑i=1
> n
> i
> n
> ​
> X
> 1
>
> GABARITO: LETRA C.
> Para a distribuição exponencial, a média é o inverso do parâmetro:
> , e a estimativa de máxima
> verossimilhança para  é o inverso da média amostral:
> A média da amostra é:
> E o seu inverso, que corresponde à estimativa do parâmetro desejado, é:

### Q27 · #4001582514 · FGV Analista Judiciário - Área Apoio Especializado - Especialidade Estatístico (TJ AP) 2024 · sem resposta

*Tribunal de Justiça do Estado do Amapá* · p. 117

Seja uma variável aleatória Xᵢ com distribuição Normal de parâmetros desconhecidos. Se
 e
, então a variância estimada pelo método dos momentos será:

- **A)** 1;
- **B)** 2;
- **C)** 3;
- **D)** 4;
- **E)** 5. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> O estimador para a variância obtida pelo método dos momentos é igual à soma dos quadrados dos desvios dividida
> pelo número de elementos
>  (que é um estimador tendencioso para a variância):
> Uma fórmula alternativa para esse estimador é:
> Sabendo que
>  e que
> , temos:

### Q28 · #4001864795 · FGV Analista Judiciário - Estatística (TJ RR) 2024 · sem resposta

*Tribunal de Justiça do Estado de Roraima* · p. 119

Avalie se as seguintes afirmativas acerca de suficiência estão corretas.
I. Se X₁, X₂, ... Xₙ é uma amostra aleatória de uma densidade f parametrizada por um parâmetro θ, então uma estatística S é
suficiente se e somente se a distribuição condicional de X₁, X₂, ... Xₙ dado S = s é independente de θ para todo valor s de S.
II. Se X₁, X₂, ... Xₙ é uma amostra aleatória de uma densidade f parametrizada por um parâmetro θ, uma estatística S = s(X₁, X₂,
... Xₙ) é suficiente se e somente se a densidade conjunta de X₁, X₂, ... Xₙ fatora como uma função g(s; θ) não negativa que
depende de x₁, x₂, ... xₙ apenas por meio de s multiplicada por uma função h(x₁, x₂, ... xₙ) não negativa e independente de θ.
III. Um estimador de máxima verossimilhança de um parâmetro θ só depende da amostra por meio de uma estatística
suficiente.
Está correto o que se afirma em

- **A)** I, apenas.
- **B)** I e II, apenas.
- **C)** I e III, apenas.
- **D)** II e III, apenas.
- **E)** I, II e III. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Vamos analisar as afirmativas, em relação à propriedade da suficiência. Em relação à afirmativa I, uma estatística
>  é
> dita
> suficiente
> se
> a
> função
> densidade
> conjunta
> aplicada
> à
> amostra,
> condicionada
> à
> estatística
> , não depende do parâmetro estimado
> . Assim, a afirmativa I apresenta a definição de
> estatística suficiente e, portanto, está correta.
> Em relação à afirmativa II, o Teorema de Neyman-Fisher (ou da Fatorização) afirma que uma estatística  é considerada
> suficiente se, e somente se, a função densidade conjunta aplicada à amostra
>  puder ser fatorada
> como o produto de uma função
> , que só depende da amostra por meio da estatística
> , por uma função
> , que não depende do parâmetro . Assim, a afirmativa II apresenta o referido teorema e, portanto,
> está correta.
> Em relação à afirmativa III, um estimador de máxima verossimilhança realmente não depende diretamente da amostra,
> somente por meio da estatística, desde que ela seja suficiente.
> S
> f x
> ​, x
> ​, … , x
> ​∣S = s
> (
> 1
> 2
> n
> )
> θ
> s
> f x
> ​, x
> ​, … , x
> ​
> (
> 1
> 2
> n)
> g(s, θ)
> s
> h(x
> ​, x
> ​, … , x
> ​)
> 1
> 2
> n
> θ
>
> Essa conclusão é consequência do mesmo Teorema de Neyman-Fisher. De acordo com ele, podemos indicar a função
> de máxima verossimilhança como:
> O logaritmo dessa função é:
> Para obter o estimador de máxima verossimilhança, igualamos a zero a derivada dessa função em relação a . Como a
> função
>  não depende de , a sua derivada é nula, logo:
> Em outras palavras, a função que permite calcular o estimador de máxima verossimilhança não depende diretamente
> da amostra
> , apenas por meio da estatística . Assim, a afirmativa III está correta.

### Q30 · #4001888788 · FGV Analista Legislativo - Técnico em Material e Patrimônio (CD) 2023 · sem resposta

*Câmara dos Deputados* · p. 121

Uma amostra aleatória simples
 de uma população descrita por uma variável aleatória com distribuição
normal de parâmetros
 e
 desconhecidos será observada. Nesse caso, avalie se as seguintes afirmativas estão corretas
I - A média amostral
 é estimador não tendencioso de
II - A média amostral
 é estimador de máxima verossimilhança de
III - Um estimador não tendencioso de
 é dado por
Está correto o que se afirma em

- **A)** I, apenas
- **B)** I e II, apenas ✅
- **C)** I e III, apenas
- **D)** II e III, apenas
- **E)** I, II e III

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> ​ =
> λMV
> ​
> ​X
> ​
> n
> 1 ∑i=1
> n
> i
> ​ =
> σMV
> ​ =
> ​
> λMV
> ​
> ​
> ​X
> ​
> n
> 1 ∑i=1
> n
> i
> X
> ​, X
> ​, … ,X
> ​
> 1
> 2
> n
> μ
> σ2
> X
> μ
> X
> μ
> σ2
> ​
> n
> ​ X
> ​ −
> ∑i=1
> n
> (
> i
> X)
> 2
>
> GABARITO: LETRA B.
> A média amostral é um estimador não tendencioso para a média populacional, uma vez que a esperança do estimador
> é igual ao parâmetro populacional. Logo, a afirmativa I está correta. Ademais, a média amostral é o estimador de
> máxima verossimilhança para a média populacional, quando a população segue distribuição normal, logo a afirmativa
> II está correta.
> Em relação à variância, o estimador
> , em que dividimos a soma dos quadrados por
> , é
> tendencioso. O estimador não tendencioso para a variância é
> , em que dividimos a soma dos
> quadrados por
> . Logo, a afirmativa III está errada.

### Q31 · #4001371959 · FGV Auditor do Estado - Economia (CGE SC) 2023 · sem resposta

*Controladoria-Geral do Estado de Santa Catarina* · p. 122

Seja uma amostra aleatória {2,2,4,4} extraída de uma variável populacional X que segue distribuição com média µ e variância
σ² .
São estimativas não viesadas para µ e σ² , respectivamente,

- **A)** 3 e 0.
- **B)** 3 e 4/3. ✅
- **C)** 3 e 1.
- **D)** 4 e 1.
- **E)** 4 e 4/3.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> A estimativa não viesada (ou não tendenciosa) para a média populacional é a média amostral:
> E a estimativa não viesada para a variância populacional é a variância amostral:
> ​
> n
> ​ X
> ​ −
> ∑i=1
> n
> (
> i
> X)
> 2
> n
> ​
> n −1
> ​ X
> ​ −
> ∑i=1
> n
> (
> i
> X)
> 2
> n −1
> =
> X
> ​ =
> n
> ​X
> ​
> ∑
> i
> ​ =
> 4
> 2 + 2 + 4 + 4
> ​ =
> 4
> 12
> 3
> s =
> 2
> ​
> n −1
> ​ X
> ​ −
> ∑(
> i
> X)
> 2
> s =
> 2
> ​ =
> 4 −1
> (2 −3) + (2 −3) + (4 −3) + (4 −3)
> 2
> 2
> 2
> 2
> ​ =
> 3
> (−1) + (−1) + (1) + (1)
> 2
> 2
> 2
> 2
> ​3
> 4

### Q32 · #4001243874 · FGV Analista Judiciário - Área Administrativa - Estatístico (Poder Judiciário da União) 2022 · sem resposta

*Tribunal Regional do Trabalho do Maranhão (16ª Região)* · p. 123

Atenção: tabelas das distribuições Normal-padrão e t-Student encontram-se abaixo. Use-as, se precisar.
Distribuição t de Student
Suponha uma amostra aleatória simples X₁, X₂, X₃, X₄ de uma variável populacional com média μ. Assinale a opção que
apresenta um estimador não tendencioso de μ.

- **A)** X₁ + X₂
- **B)** X₁,- X₂  -X₃ - X₄
- **C)** (2X₃ + 3X₄) / 5 ✅
- **D)** (2X₁ + 3X₂ + 2X₃ + 3X₄)/5
- **E)** 5X₄

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Para um estimador não tendencioso, a sua esperança deve ser igual ao parâmetro sendo estimado:
> A esperança do estimador da alternativa A é:
> Considerando que os elementos da amostra seguem a mesma distribuição da população, temos
> :
> Assim, a esperança do estimador é o dobro do parâmetro (e não igual ao parâmetro). Logo, o estimador definido na
> alternativa A é tendencioso.
> A esperança do estimador da alternativa B é:
> Sabendo que
> , então:
> Assim, a esperança do estimador é nula (e não igual ao parâmetro). Logo, o estimador definido na alternativa B é
> tendencioso.
> A esperança do estimador da alternativa C é:
> Sendo
> , então:
> Assim, a esperança do estimador é igual ao parâmetro
> . Logo, o estimador definido na alternativa C é não
> tendencioso.
> A esperança do estimador da alternativa D é:
> E(θ) = μ
> E θ
> ​ =
> ( A)
> E X
> ​ + X
> ​ =
> (
> 1
> 2)
> E X
> ​ +
> (
> 1)
> E(X
> ​)
> 2
> E X
> ​ =
> (
> 1)
> E X
> ​ =
> (
> 2)
> μ
> E θ
> ​ =
> ( A)
> μ + μ = 2.μ
> E θ
> ​ =
> ( B)
> E X
> ​ −X
> ​ + X
> ​ −X
> ​ =
> (
> 1
> 2
> 3
> 4)
> E X
> ​ −
> (
> 1)
> E X
> ​ +
> (
> 2)
> E X
> ​ −
> (
> 3)
> E(X
> ​)
> 4
> E X
> ​ =
> (
> 1)
> E X
> =
> (
> 2)
> E X
> ​ =
> (
> 3)
> E(X
> ​) =
> 4
> μ
> E θ
> ​ =
> ( B)
> μ −μ + μ −μ = 0
> E θ
> ​ =
> ( C)
> E
> ​
> =
> (
> 5
> 2.X
> ​ + 3.X
> ​
> 3
> 4 )
> ​
> 5
> 2.E X
> ​ + 3.E(X
> ​)
> (
> 3)
> 4
> E X
> ​ =
> (
> 3)
> E(X
> ​) =
> 4
> μ
> E θ
> ​ =
> ( C)
> ​ =
> 5
> 2.μ + 3.μ
> ​ =
> 5
> 5.μ
> μ
> μ
>
> Sendo
> , então:
> Assim, a esperança do estimador é o dobro do parâmetro (e não igual ao parâmetro). Logo, o estimador definido na
> alternativa D é tendencioso.
> Por fim, a esperança do estimador da alternativa E é:
> Portanto, a esperança do estimador é 5 vezes o parâmetro (e não igual ao parâmetro). Logo, o estimador definido na
> alternativa E é tendencioso.

### Q36 · #4001080573 · FGV Analista de Dados e Pesquisas (MP SC) 2022 · sem resposta

*Ministério Público do Estado de Santa Catarina* · p. 144

O tempo, em horas diárias, que homens com idades entre os 40 e 50 anos acessam redes sociais segue uma distribuição
Normal com média 2,5 e desvio padrão 1,5. Para o mesmo grupo etário de mulheres, esse tempo segue também uma
distribuição Normal com média 3 e desvio padrão 1. Serão retiradas duas amostras casuais e independentes, uma de homens e
outra de mulheres.
O tamanho mínimo da amostra da população das mulheres que se pretende com probabilidade pelo menos 0,95 e cuja
diferença em valor absoluto entre a média amostral e a média populacional não exceda 0,1 é, aproximadamente:

- **A)** 20
- **B)** 100
- **C)** 250
- **D)** 385 ✅
- **E)** 500

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Essa questão também trabalha com o tamanho amostral, para um intervalo de confiança para a média, com variância
> conhecida:
> Em que  é o valor da tabela normal padrão associado ao nível de confiança desejado;
>  é a margem de erro e
>  é o
> desvio padrão.
> A questão pede o tamanho mínimo para o tempo das mulheres, em que o desvio padrão é
> .
> O enunciado informa, ainda, que a probabilidade do intervalo (nível de confiança) é de 95%, logo, z = 1,96.
> Ademais, a questão informa que a diferença máxima entre a média amostral e a média populacional, que corresponde
> à margem de erro, é E = 0,1. Substituindo esses dados na fórmula, temos:
> Logo, o menor tamanho amostral, isto é, o menor número inteiro maior que o valor calculado, é 385.
> n =
> z.
> ​
> (
> E
> σ )
> 2
> n =
> 1,96.
> ​
> =
> (
> 0,49
> 6 )
> 2
> (24) =
> 2
> 576
> n =
> ​.σ
> (E
> z
> )
> 2
> z
> E
> σ
> σ = 1
> n =
> ​.1
> =
> ( 0,1
> 1,96
> )
> 2
> (19,6) =
> 2
> 384,16

### Q38 · #4001328535 · FGV Auditor de Controle Externo - Estatística (TCE ES) 2022 · sem resposta

*Tribunal de Contas do Estado do Espírito Santo* · p. 154

Duas máquinas de empacotar, X e Y, estão reguladas de modo que cada pacote tenha média de 5 quilos e desvio padrão de
0,2 quilo.
Seja 𝑋̅ o peso médio dos pacotes enchidos pela máquina X e 𝑌̅ o peso médio dos pacotes enchidos pela máquina Y. Suponha
que as máquinas operem de forma independente e que os pesos dos pacotes enchidos por elas sigam uma distribuição
normal.
Selecionou-se uma amostra aleatória de 128 pacotes de cada máquina. A probabilidade de que a diferença entre os pesos
médios não ultrapasse 5%, isto é, 𝑃𝑟𝑜𝑏(−0,05 < 𝑋̅ − 𝑌̅ < 0,05), é:

- **A)** 𝑃𝑟𝑜𝑏(−2,5 < 𝑍 < 2,5), 𝑠𝑒𝑛𝑑𝑜 𝑍~𝑁(0,1);
- **B)** 𝑃𝑟𝑜𝑏(−2 < 𝑍 < 2), 𝑠𝑒𝑛𝑑𝑜 𝑍~𝑁(0,1); ✅
- **C)** 𝑃𝑟𝑜𝑏(−1,25 < 𝑍 < 1,25), 𝑠𝑒𝑛𝑑𝑜 𝑍~𝑁(0,1);
- **D)** 𝑃𝑟𝑜𝑏(−1 < 𝑍 < 1), 𝑠𝑒𝑛𝑑𝑜 𝑍~𝑁(0,1);
- **E)** 𝑃𝑟𝑜𝑏(−0,25 < 𝑍 < 0,25), 𝑠𝑒𝑛𝑑𝑜 𝑍~𝑁(0,1)

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> ​
> Se a questão fornecer os desvios padrão das populações, é
> necessário elevá-los ao quadrado, para obter as variâncias, antes de
> aplicar a fórmula.
> Não some os desvios padrão populacionais diretamente.
> ​
> X
> Y
> s
> ​ =
> −
> ​
> x
> y
> ​
> ​ +
> ​
> n
> ​
> X
> s
> ​
> X
> 2
> n
> ​
> Y
> s
> ​
> Y
> 2
>
> Para resolver essa questão, precisamos utilizar a fórmula da normal padrão para a diferença entre as médias:
> Em que o erro padrão do estimador da diferença é dado por:
> O enunciado informa que o desvio padrão de ambas as populações é igual a 0,2, logo a variância é:
> Sabendo que o tamanho da amostra de cada população é
> , temos:
> Sabendo que as médias são iguais, temos
> . Assim, o valor de z associado a uma diferença
>  é:
> Para estimar a proporção populacional , utilizamos a proporção observada na amostra .
> Para viabilizar os cálculos, as questões consideram a aproximação da distribuição desse
> estimador a uma normal. Assim, devemos encontrar os valores limites que delimitam uma área
> sob a curva normal, correspondente a
> :
> A variância da proporção amostral é dada por:
> Sendo
> . O desvio padrão (erro padrão do estimador) é, portanto:
> z =
> ​
> σ
> ​
> −
> ​
> x
> y
> −
> ​ −μ
> ​ −μ
> ​
> (x
> y)
> (
> X
> Y )
> σ
> ​ =
> −
> ​
> x
> y
> ​
> ​ +
> ​
> n
> ​
> X
> Var(X)
> n
> ​
> Y
> Var(Y )
> Var(X) = Var(Y ) = 0,2 =
> 2
> 0,04
> n
> ​ =
> X
> n
> ​ =
> Y
> 128
> σ
> ​ =
> −
> ​
> x
> y
> ​ =
> ​ +
> ​
> 128
> 0,04
> 128
> 0,04
> ​ =
> 2 ×
> ​
> 128
> 0,04
> ​ =
> ​
> 64
> 0,04
> ​ =
> 8
> 0,2
> 0,025
> μ
> ​ −
> X
> μ
> ​ =
> Y
> 0
> −
> ​ =
> ∣x
> y∣
> 0,05
> z =
> ​ =
> 0,025
> 0,05 −0
> 2
> Intervalo de Confiança para a Proporção
> p
> ​p
> 1 −α
> V
> ​ =
> (p)
> ​
> n
> ​.
> ​
> p q
> ​ =
> q
> 1 −
> ​p
>
> Sabendo que a média da distribuição é a proporção amostral , então a transformação para a
> normal padrão de
>  é:
> Reorganizando essa expressão, obtemos a fórmula do erro do intervalo de confiança:
> E o intervalo de confiança será
> .
> Vamos supor que tenhamos estimado a proporção amostral de defeito em
>  (logo,
> ), considerando uma amostra de
>  peças.
> Nesse caso, o desvio padrão (ou erro padrão) é dado por:
> Considerando um nível de confiança de 95% (z = 1,96), a margem de erro será:
> Então, o intervalo de confiança para a proporção será:
> Tamanho Amostral
> EP
> ​ =
> (p)
> ​ =
> V
> ​
> (p)
> ​
> ​
> n
> ​.
> ​
> p q
> ​p
> ​ +
> p
> E
> z =
> desvio padr o
> a~
> valor procurado −m dia
> eˊ
> z =
> ​ =
> ​
> ​
> n
> ​.
> ​
> p q
> ​ + E  −
> ​
> p
> p
> ​
> ​
> n
> ​.p q
> E
> ​
> ​
> E = z.
> ​
> ​
> n
> ​.
> ​
> p q
> ​
> ​ ±
> p
> E =
> ​ −z.
> ​;
> ​ + z.
> ​
> (p
> ​
> n
> ​.
> ​
> p q p
> ​
> n
> ​.
> ​
> p q )
> ​ =
> p
> 0,2
> ​ =
> q
> 1 −
> ​ =
> p
> 0,8
> n = 100
> EP
> ​ =
> (p)
> ​ =
> ​
> n
> ​.
> ​
> p q
> ​ =
> ​
> 100
> 0,2 × 0,8
> ​ =
> ​
> 100
> ​
> 0,16
> ​ =
> 10
> 0,4
> 0,04
> E = z.
> ​ =
> ​
> n
> ​.
> ​
> p q
> 1,96 × 0,04 = 0,0784 ≅0,08
> ​ +
> p
> z.
> ​ ≅
> ​
> n
> ​.
> ​
> p q
> 0,2 + 0,08 = 0,28
> […]

### Q39 · #4001080618 · FGV Analista de Dados e Pesquisas (MP SC) 2022 · sem resposta

*Ministério Público do Estado de Santa Catarina* · p. 161

Uma empresa recebeu um lote muito grande, milhões de peças de refugo, e deseja saber quantas peças deverá examinar para
estimar a proporção de itens defeituosos, de modo que o erro de estimação seja no máximo 2%. Será empregada uma seleção
aleatória de itens onde cada um será classificado como defeituoso ou não defeituoso. Deseja-se extrair uma amostra aleatória
de tamanho 𝑛.
Tendo como padrão um grau de confiança de 95%, o tamanho da amostra necessário para garantir o processo é:

- **A)** 189
- **B)** 384
- **C)** 600
- **D)** 1681
- **E)** 2401 ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Essa questão também trabalha com o tamanho amostral, para a estimação de proporções:
> Em que  é o valor da tabela normal padrão associado ao nível de confiança desejado;
>  é a margem de erro (ou erro
> máximo de estimação);  é a estimativa para a proporção de sucesso e  é a estimativa para a proporção de fracasso,
> n =
> ​
> ​.
> ​
> (E
> z )
> 2
> p q
> z = 1,96
> E = 0,03
> ​p
> ​ =
> p
> 0,3
> ​ =
> q
> 1 −
> ​ =
> p
> 0,7
> n =
> ​
> ×
> (0,03
> 1,96)
> 2
> 0,3 × 0,7 ≅897
> n =
> ​
> .
> ​.
> ​
> (E
> z )
> 2
> p q
> z
> E
> ​p
> ​q
>
> sendo
> .
> O enunciado informa que o erro máximo é
> ; e que o grau de confiança é de 95%, logo, z=1,96.
> A questão não informa a estimativa para a proporção de sucesso, logo, devemos considerar aquela que maximiza o
> tamanho da amostra, qual seja
> . Substituindo esses dados na fórmula, temos:
> O estimador da variância
>  (variância amostral), multiplicado pelo fator
> , segue
> uma distribuição qui-quadrado com
>  graus de liberdade:
> Como essa distribuição é assimétrica, utilizaremos a tabela da distribuição qui-quadrado para
> encontrar tanto o limite superior
>  quanto o limite inferior
>  do intervalo de confiança:
> Isolando
>  nessa expressão, temos:
> Ou seja, para calcular o limite inferior, dividimos pelo valor crítico superior da tabela
> , e
> para calcular o limite superior dividimos pelo valor crítico inferior da tabela
> .
> Isso porque
>  é maior que
> . Assim, quando dividimos por
> , obtemos um valor
> menor (limite inferior) do que quando dividimos por
>  (limite superior).
> Assim, o intervalo de confiança para a variância é da forma:
> Os valores
>  e
>  são obtidos a partir da tabela da distribuição qui-quadrado,
> dependendo do nível de confiança
>  desejado:
> ​ =
> q
> 1 −
> ​p
> E = 2% = 0,02
> ​ =
> p
> ​ =
> q
> 0,5
> n =
> ​
> ×
> (0,02
> 1,96)
> 2
> 0,5 × 0,5 = (98) ×
> 2
> 0,25 = 2401
> Intervalo de Confiança para a Variância
> s2
> ​
> ( σ2
> n −1)
> n −1
> X
> ​ =
> n−1
> 2
> ​
> s
> ( σ2
> n −1)
> 2
> X
> ​
> SUP
> 2
> X
> ​
> INF
> 2
> X
> ​ <
> INF
> 2
> ​
> s <
> ( σ2
> n −1)
> 2
> X
> ​
> SUP
> 2
> σ2
> ​ <
> X
> ​
> SUP
> 2
> (n −1).s2
> σ <
> 2
> ​
> X
> ​
> INF
> 2
> (n −1).s2
> X
> ​
> SUP
> 2
> X
> ​
> INF
> 2
> X
> ​
> SUP
> 2
> X
> ​
> INF
> 2
> X
> ​
> SUP
> 2
> X
> ​
> INF
> 2
> ​
> ​
> ​;
> ​
> (
> X
> ​
> SUP
> 2
> (n −1).s2
> X
> ​
> INF
> 2
> (n −1).s2
> )
> ​
> X
> ​
> SUP
> 2
> X
> ​
> INF
> 2
> 1 −α
>
> Observamos que o valor
>  deixa
>  da distribuição abaixo e o valor
>  deixa
>  da
> distribuição acima, assim como vimos para os outros intervalos de confiança. A diferença é que
> agora não estamos mais lidando com uma distribuição simétrica:
> Os valores da tabela da distribuição qui-quadrado também dependem do número de graus de
> liberdade, igual ao tamanho da amostra menos 1.
> […]

### Q41 · #4001928518 · FGV Auditor de Controle Externo - Área Comum (TCE PI) 2025 · sem resposta

*Tribunal de Contas do Estado do Piauí* · p. 171

Suponha que uma amostra aleatória simples de tamanho n de uma distribuição normal com média μ e variância σ² será
obtida.

Sejam 𝑥̅ 𝑒 𝑠 a média amostral e o desvio padrão amostral usuais. Se z denota o 97,5% percentil da distribuição normal
padrão, então o intervalo de 95% de confiança usual para μ será dado por

- **A)** (𝑥̅ – √𝑛 zs/2; 𝑥̅ + √𝑛 zs/2).
- **B)** (𝑥̅ – 2zs/√𝑛; 𝑥̅ + 2zs/√𝑛).
- **C)** (𝑥̅ – z/𝑠√𝑛; 𝑥̅ + z/𝑠√𝑛).
- **D)** (𝑥̅ – zs/√𝑛; 𝑥̅ + zs/√𝑛). ✅
- **E)** (𝑥̅ – zs; 𝑥̅ + zs).

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> O intervalo de confiança para a média, quando a variância é estimada a partir da amostra, é:
> Essa questão utilizou a distribuição normal, em vez da t-Student, o que pode ser feito para amostras suficientemente
> grandes:
> Questões Comentadas - FGV
> Estimação Intervalar
> IC =
> ±
> x
> E =
> ±
> x
> t.
> ​
> ​n
> s
> IC =
> ±
> x
> z.
> ​
> ​n
> s
>
> O enunciado informa que
>  denota o 97,5% percentil da distribuição normal padrão, ou seja,
> .
> Portanto, ao utilizarmos  como valor crítico, construímos um intervalo de 95% de confiança (que é justamente o que
> a questão pede), pois temos 2,5% acima de  e 2,5% abaixo de
> , conforme ilustrado a seguir:
> Assim, o intervalo de confiança é realmente
> .

### Q42 · #4001635535 · FGV Estatístico (SES-MT) 2024 · sem resposta

*Secretaria de Estado de Saúde de Mato Grosso* · p. 172

Uma amostra aleatória simples de tamanho 25 de uma variável aleatória populacional suposta normalmente distribuída
com média
 desconhecida e variância suposta igual a 100 revelou uma média amostral igual a 20,8.
Lembre-se que se Z tem distribuição normal padrão, então
P[ - 1,96 < Z < 1,96 ] = 0,95.
Assim, um intervalo de 95% de confiança para
 será dado, aproximadamente, por

- **A)** (16,9; 24,7) ✅
- **B)** (16,4; 25,2)
- **C)** (15,9; 25,7)
- **D)** (15,4; 26,2)

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Precisamos construir um intervalo de confiança para a média de uma população normal com variância conhecida,
> dado por:
> O enunciado informa que:
> z
> P(Z < z) = 97,5%
> z
> z
> −z
> IC =
> ±
> x
> z.
> ​ =
> ​n
> s
> ( −
> x
> z.s/
> ​ ;
> +
> n
> x
> z.s/
> ​)
> n
> IC =
> ±
> X
> z.
> ​
> ​n
> σ
>
> A média amostral observada é
> ;
> O tamanho da amostra é
> ;
> A variância da população é
> , logo o desvio padrão é
> ;
> Para 95% de confiança, o escore da normal padrão é
> .
> Substituindo esses dados na fórmula, temos:

### Q43 · #4001808637 · FGV Analista em Gestão Pública - Administrador (Pref Vitória/ES) 2024 · sem resposta

*Prefeitura de Vitória (ES)* · p. 173

Uma amostra aleatória simples de tamanho 25 de uma variável populacional com média desconhecida  μ e variância suposta
igual a 4 foi obtida e resultou numa média amostral igual a 5,48.
Lembre-se de que, se Z tem distribuição normal padrão, então P[ -1,96 < Z < 1,96] = 0,95.
Um intervalo de 95% de confiança para  μ será então dado aproximadamente por

- **A)** (4,70; 6,26) ✅
- **B)** (4,50; 6,46)
- **C)** (4,30; 6,66)
- **D)** (4,10; 6,86)
- **E)** (3,90; 7,06)

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Precisamos construir um intervalo de confiança para a média de uma população normal com variância conhecida,
> dado por:
> =
> X
> 20,8
> n = 25
> σ =
> 2
> 100
> σ =
> ​ =
> 100
> 10
> z = 1,96
> IC = 20,8 ± 1,96.
> ​ =
> ​
> 25
> 10
> 20,8 ± 1,96.
> ​ =
> 5
> 10
> 20,8 ± 1,96 × 2 = 20,8 ± 3,92
> IC ≅(16,9; 24,7)
> IC =
> ±
> X
> z.
> ​
> ​n
> σ
>
> O enunciado informa que:
> A média amostral observada é
> ;
> O tamanho da amostra é
> ;
> A variância da população é
> , logo o desvio padrão é
> ;
> Para 95% de confiança, o escore da normal padrão é
> .
> Substituindo esses dados na fórmula, temos:

### Q44 · #4001809914 · FGV Analista em Gestão Pública - Estatístico (Pref Vitória/ES) 2024 · sem resposta

*Prefeitura de Vitória (ES)* · p. 174

Uma amostra aleatória simples x₁, x₂,..., x₂₅, de tamanho 25 foi obtida de uma variável populacional normalmente distribuída
com média μ desconhecida e variância σ² = 100. A média amostral obtida foi x̅ = 60.
Lembre-se de que, se Z tem distribuição normal padrão, então P [ Z < 1.96 ] = 0,975.
Um intervalo de 95% de confiança para  μ será então dado por

- **A)** (50,16; 69,84)
- **B)** (53,88; 66,12)
- **C)** (56,08; 63,92) ✅
- **D)** (57,25; 62,75)
- **E)** (57,99; 62,01)

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Precisamos construir novamente um intervalo de confiança para a média de uma população normal com variância
> conhecida, dado por:
> =
> X
> 5,48
> n = 25
> σ =
> 2
> 4
> σ =
> ​ =
> 4
> 2
> z = 1,96
> IC = 5,48 ± 1,96.
> ​ =
> ​
> 25
> 2
> 5,48 ± 1,96.
> ​ =
> 5
> 2
> 5,48 ± 0,784
> IC ≅(4,70; 6,26)
>
> O enunciado informa que:
> A média amostral observada é
> ;
> O tamanho da amostra é
> ;
> A variância da população é
> , logo o desvio padrão é
> ;
> Para 95% de confiança, o escore da normal padrão é
> .
> Substituindo esses dados na fórmula, temos:

### Q45 · #4001864593 · FGV Analista Judiciário - Estatística (TJ RR) 2024 · sem resposta

*Tribunal de Justiça do Estado de Roraima* · p. 175

Uma amostra aleatória simples X₁, X₂,..., X₄₀₀, de tamanho 400, foi obtida de uma distribuição normal com média
desconhecida μ.
Os seguintes dados foram observados:
𝑥 = 6 e
= 17.991
Um intervalo aproximado de 95% de confiança para μ será então dado por

- **A)** (5,9; 6,1).
- **B)** (5,8; 6,2).
- **C)** (5,7; 6,3). ✅
- **D)** (5,6; 6,4).
- **E)** (5,5; 6,5).

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Precisamos construir um intervalo de confiança para a média de uma população normal. O enunciado fornece dados
> que nos permitem calcular a variância amostral, pela fórmula:
> IC =
> ±
> X
> z.
> ​
> ​n
> σ
> =
> X
> 60
> n = 25
> σ =
> 2
> 100
> σ =
> ​ =
> 100
> 10
> z = 1,96
> IC = 60 ± 1,96.
> ​ =
> ​
> 25
> 10
> 60 ± 1,96.
> ​ =
> 5
> 10
> 60 ± 3,92
> IC = (56,08; 63,92)
> s =
> 2
> ​ −
> ×
> (
> n
> ​x
> ​
> ∑
> i
> 2
> x2)
> ​
> n −1
> n
>
> Entre parêntesis, temos a fórmula alternativa para o cálculo da variância populacional. Em seguida, precisamos
> multiplicá-la por
>  e dividi-la por
> , para obter a variância amostral. Essa expressão pode ser indicada como:
> O enunciado informa que
> ,
>  e
> , logo a variância amostral é:
> Logo, o desvio padrão amostral é
> .
> Agora, podemos obter o intervalo de confiança. Considerando que a amostra é suficientemente grande, podemos
> utilizar a aproximação para a distribuição normal padrão, em que o nível de confiança de 95% está associado ao
> escore
> :

### Q46 · #4001622763 · FGV Técnico de Nível Superior - Estatístico - Estatística (TJ MS) 2024 · sem resposta

*Tribunal de Justiça do Estado de Mato Grosso do Sul* · p. 176

Um estatístico precisa estimar a quantidade média de processos administrativos com 99% de confiança. Assuma que o
desvio padrão é conhecido e igual a 10 processos, e que a margem de erro aceita é de 1 processo. O menor tamanho amostral
que ele deve usar é de, aproximadamente:
Observação: Considere a estatística teste utilizada como sendo exatamente igual a 2,58 para o grau de confiança desejado.

- **A)** 15;
- **B)** 26;
- **C)** 100;
- **D)** 258;
- **E)** 666. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> n
> n −1
> s =
> 2
> ​ −
> ×
> (
> n
> ​x
> ​
> ∑
> i
> 2
> x2)
> ​ =
> n −1
> n
> ​
> n −1
> ​x
> ​ −n.
> ∑
> i
> 2
> x2
> =
> x
> 6
> ​x
> ​ =
> ∑
> i
> 2
> 17.991
> n = 400
> s =
> 2
> ​ =
> 400 −1
> 17.991 −400 × 62
> ​ =
> 399
> 17.991 −14.400
> ​ =
> 399
> 17.991 −14.400
> ​ =
> 399
> 3591
> 9
> s =
> ​ =
> s2
> ​ =
> 9
> 3
> z = 1,96
> IC =
> ±
> x
> z.
> ​ =
> ​n
> s
> 6 ± 1,96 ×
> ​ =
> ​
> 400
> 3
> 6 ± 1,96 ×
> =
> 20
> 3
> 6 ± 0,294 ≅(5,7; 6,3)
>
> Precisamos calcular o tamanho da amostra necessária, para estimar a média de uma população, com variância
> conhecida, dado por:
> O enunciado informa que:
> O desvio padrão da população é
> ;
> A margem de erro é
> ;
> O escore da normal padrão associado ao nível de confiança desejado é
> .
> Substituindo esses dados na fórmula, temos:

### Q47 · #4001635707 · FGV Estatístico (SES-MT) 2024 · sem resposta

*Secretaria de Estado de Saúde de Mato Grosso* · p. 177

Para estimar um parâmetro p (uma proporção de “sucessos”) de uma distribuição Bernoulli, uma amostra aleatória simples
de tamanho 625 foi obtida e mostrou um número de “sucessos” igual a 344.
Lembre que se Z ~N (0, 1), então P[ - 1,96 < Z < 1,96 ] = 0,95; assim, um intervalo de 95% de confiança estimado para p, no
pior caso, será dado aproximadamente por

- **A)** (0,53; 0,57).
- **B)** (0,51; 0,59). ✅
- **C)** (0,48; 0,62).
- **D)** (0,45; 0,65).

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Precisamos construir um intervalo de confiança para a proporção, dado por:
> O enunciado informa que o tamanho da amostra é
> , dos quais 344 correspondem ao sucesso. Assim, a
> proporção amostral é:
> Considerando que o escore da normal padrão associado ao nível de confiança desejado é
> , temos:
> n =
> ​.σ
> (E
> z
> )
> 2
> σ = 10
> E = 1
> z = 2,58
> n =
> ​ × 10
> =
> ( 1
> 2,58
> )
> 2
> 25,8 ≅
> 2
> 665,6
> IC =
> ​±
> p
> z.
> ​
> ​
> n
> ​× (1 −
> ​)
> p
> p
> n = 625
> ​ =
> p
> ​ ≅
> 625
> 344
> 0,55
> z = 1,96

### Q48 · #4001809915 · FGV Analista em Gestão Pública - Estatístico (Pref Vitória/ES) 2024 · sem resposta

*Prefeitura de Vitória (ES)* · p. 178

Uma amostra aleatória simples de tamanho 100 foi obtida para estimar uma proporção p populacional de indivíduos
que apresentam uma característica A. Como resultado, 36 indivíduos amostrais apresentaram a característica A.
Lembre-se que de, se Z tem distribuição normal padrão, então P [ Z < 1.96 ] = 0,975. Usando a estimativa de p no lugar do
valor desconhecido, um intervalo de 95% de confiança para p será dado aproximadamente por

- **A)** (0,304; 0,416)
- **B)** (0,266; 0,454) ✅
- **C)** (0,210; 0,510)
- **D)** (0,202; 0,518)
- **E)** (0,199; 0,601)

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Precisamos construir um intervalo de confiança para a proporção, dado por:
> O enunciado informa que o tamanho da amostra é
> , dos quais 36 correspondem ao sucesso. Assim, a
> proporção amostral é:
> Considerando que o escore da normal padrão associado ao nível de confiança desejado é
> , temos:
> IC = 0,55 ± 1,96.
> ​ =
> ​
> 625
> 0,55 × (1 −0,55)
> 0,55 ± 1,96.
> ​
> ​
> 625
> 0,55 × 0,45
> IC ≅0,55 ± 1,96.
> ​ =
> ​
> 625
> 0,25
> 0,55 ± 1,96.
> ​ ≅
> 25
> 0,5
> 0,55 ± 0,04 = (0,51; 0,59)
> IC =
> ​±
> p
> z.
> ​
> ​
> n
> ​× (1 −
> ​)
> p
> p
> n = 100
> ​ =
> p
> ​ =
> 100
> 36
> 0,36
> z = 1,96

### Q49 · #4001666468 · FGV Tecnologista Júnior I - Metrologia Mecânica e Metrologia Física (INPE) 2024 · sem resposta

*Instituto Nacional de Pesquisas Espaciais* · p. 179

Uma empresa do ramo de turismo procurou um analista de mercado para realizar uma pesquisa de satisfação do seu serviço.
Supondo que o nível de significância adotado pelo analista foi de 5% e que o tamanho da amostra foi de 2401 indivíduos,
assinale a opção que indica o erro amostral utilizado na pesquisa.
Dado:
.

- **A)** 1%
- **B)** 2% ✅
- **C)** 3%
- **D)** 4%
- **E)** 5%

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Precisamos calcular a margem de erro, na pesquisa de satisfação realizada. Considerando que o objetivo é estimar a
> proporção de clientes satisfeitos, a margem de erro é dada por:
> O enunciado informa que o tamanho da amostra é
>  indivíduos e que o escore da normal padrão associado
> ao nível de confiança desejado é
> .
> Como não há qualquer informação sobre a proporção, utilizamos aquela que maximiza o erro, quais sejam,
> .
> Assim, temos:
> IC = 0,36 ± 1,96.
> ​ =
> ​
> 100
> 0,36 × (1 −0,36)
> 0,36 ± 1,96.
> ​
> ​
> 100
> 0,36 × 0,64
> IC = 0,36 ± 1,96.
> ​ =
> 10
> 0,6 × 0,8
> 0,36 ± 0,196 × 0,48 ≅0,36 ± 0,094 = (0,266; 0,454)
> E = z.
> ​
> ​
> n
> p × (1 −p)
> n = 2401
> z = 1,96
> p = 0,5
> E = 1,96.
> ​ =
> ​
> 2401
> 0,5 × 0,5
> 1,96.
> ​ =
> 49
> 0,5
> ​ =
> 49
> 0,98
> 0,02 = 2%

### Q50 · #4001635764 · FGV Estatístico (SES-MT) 2024 · sem resposta

*Secretaria de Estado de Saúde de Mato Grosso* · p. 180

Pretende-se estimar a proporção populacional de pessoas p que têm um certo atributo. Planeja-se obter uma amostra
aleatória simples que assegure que a probabilidade de a proporção amostral de pessoas com o tal atributo na amostra não
difira do valor de p por mais de 3% com 95% de confiança.
Lembrando que o valor de percentil 97,5% da distribuição normal padrão é 1,96, o tamanho da amostra deve ser, no
mínimo, aproximadamente igual a

- **A)** 987.
- **B)** 1026.
- **C)** 1067. ✅
- **D)** 1234.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Precisamos calcular o tamanho da amostra necessária, para estimar a proporção de uma população:
> O enunciado informa que:
> A margem de erro é
> ;
> O escore da normal padrão associado ao nível de confiança desejado é
> .
> Considerando que a proporção não é fornecida, devemos utilizar aquela que maximiza o tamanho amostral, qual seja,
> . Substituindo esses dados na fórmula, temos:

### Q54 · #4001425849 · FGV Analista Judiciário - Área Apoio Especializado - Estatística (TJ SE) 2023 · sem resposta

*Tribunal de Justiça do Estado de Sergipe* · p. 185

Numa tentativa de melhorar o esquema de atendimento, um médico procurou estimar o tempo médio que gasta com cada
paciente. Uma amostra de 30 pacientes acusou uma média de 40 minutos, com desvio padrão de 4 minutos.
Se, em vez da amostra de 30 pacientes, tivesse sido adotada uma amostra de 60 pacientes:

- **A)** a estimativa do tempo médio de atendimento seria menor;
- **B)** a estimativa do tempo médio de atendimento seria maior;
- **C)** o erro da estimativa do tempo médio de atendimento dos pacientes seria maior;
- **D)** o erro da estimativa do tempo médio de atendimento dos pacientes seria menor; ✅
- **E)** nada poderia ser afirmado sobre o erro da estimativa do tempo médio de atendimento.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Essa questão trabalha com um intervalo para a média. O erro da estimativa corresponde ao produto do valor de z
> associado ao nível de confiança pelo erro padrão do estimador, que, por sua vez, é a razão entre o desvio padrão da
> população e a raiz quadrada do tamanho amostral:
> Assim, quando aumentamos o tamanho da amostra, diminuímos o erro. Portanto, a alternativa D está certa e as
> alternativas C e E estão erradas. Em relação às alternativas A e B, não temos como saber qual seria a média da nova
> amostra, que pode aumentar ou diminuir.

### Q55 · #4001301517 · FGV Auditor Fiscal da Receita Estadual - Auditoria e Fiscalização (SEFAZ MG) 2023 · sem resposta

*Secretaria de Estado da Fazenda de Minas Gerais* · p. 186

O menor tamanho da amostra aleatória simples para que possamos garantir, com 99% de confiança, que a proporção de
sucessos amostral não diferirá da proporção de sucessos populacional por mais de 1% deve ser aproximadamente igual
a [dado: se Z
N(0, 1), P[ Z < 2,58] = 0,995]

- **A)** 1.032.
- **B)** 4.236.
- **C)** 6.488.
- **D)** 16.642. ✅
- **E)** 18.544

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> O enunciado pede o tamanho da amostra necessário, na construção de um intervalo de confiança para a proporção:
> O enunciado informa que a proporção amostral não deve se afastar da proporção populacional por mais de 1%, o
> que corresponde ao erro amostral: E = 0,01.
> Para um nível de 99% de confiança, temos 0,5% abaixo do limite inferior e 0,5% acima do limite superior. Assim,
> precisamos do valor de z que delimita uma probabilidade P(Z < z) = 0,5% + 99% = 99,5% = 0,995.
> Pelos dados fornecidos, observamos que z = 2,58, pois P(Z < 2,58) = 0,995.
> E = z.σ
> ​ =
> x
> z.
> ​
> ​n
> σ
> n =
> ​
> ​.
> ​
> (E
> z )
> 2
> p q
>
> Como o enunciado não forneceu uma estimativa para a proporção, devemos utilizar a proporção que maximiza o
> tamanho amostral, para que possamos garantir que ele estará adequado.
> Essa proporção é
> , logo:

### Q56 · #4001269964 · FGV Analista Judiciário - Área Administrativa - Estatístico (Poder Judiciário da União) 2022 · sem resposta

*Tribunal Regional do Trabalho da Paraíba (13ª Região)* · p. 187

Supondo amostra aleatória simples, usando o teorema central do limite e considerando, ainda, o pior caso, o tamanho da
amostra para que possamos garantir, com 99% de confiança, que o valor de uma proporção amostral não diferirá do valor da
proporção populacional por mais de 2% é, no mínimo, aproximadamente igual a

- **A)** 1.640.
- **B)** 2.720.
- **C)** 3.105.
- **D)** 3.458.
- **E)** 4.160. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Essa questão trabalha com o tamanho da amostra necessário, na construção de um intervalo de confiança para a
> proporção:
> O enunciado informa que a proporção amostral não deve se afastar da proporção população por mais de 2%, o que
> corresponde ao erro amostral: E = 0,02.
> Para um nível de 99% de confiança, temos 0,5% abaixo do limite inferior e 0,5% acima do limite superior. Assim,
> precisamos do valor de z que delimita uma probabilidade P(Z < z) = 0,5% + 99% = 99,5%.
> Pela tabela fornecida na prova, observamos que z = 2,58, pois P(Z < 2,58) = 0,9951
>  0,995.
> O enunciado considera o pior caso, para que possamos garantir o intervalo de confiança. Em outras palavras,
> devemos utilizar a proporção que maximiza o tamanho amostral, qual seja
> , logo:
> ​ =
> p
> ​ =
> q
> 0,5
> n =
> ​
> ×
> (0,01
> 2,58)
> 2
> 0,5 × 0,5 = (258) ×
> 2
> 0,25 = 16.641
> n =
> ​
> ​.
> ​
> (E
> z )
> 2
> p q
> ≅
> ​ =
> p
> ​ =
> q
> 0,5
> n =
> ​
> ×
> (0,02
> 2,58)
> 2
> 0,5 × 0,5 = (129) ×
> 2
> 0,25 ≅4160

### Q57 · #4000999659 · FGV Auditor Federal de Finanças e Controle - Contabilidade Pública e Finanças (CGU) 2021 · sem resposta

*Controladoria-Geral da União* · p. 188

Um analista da CGU gostaria de estimar a quantidade média de processos administrativos contra um certo ente federativo
com 95% de confiança. Assuma que o desvio padrão é conhecido e é igual a cinco processos. A margem de erro aceita é
0,25.
O menor tamanho amostral que o analista deve usar é:

- **A)** 30;
- **B)** 1.500;
- **C)** 1.535;
- **D)** 1.536;
- **E)** 1.537. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Essa questão trabalha com o tamanho amostral para construir um intervalo de confiança para a média, com variância
> conhecida, cuja fórmula é:
> Em que  é o valor da tabela normal padrão associado ao nível de confiança desejado;
>  é a margem de erro e
>  é o
> desvio padrão.
> O enunciado informa que o nível de confiança é de 95% (logo, z = 1,96); margem de erro E = 0,25 e desvio padrão
> = 5:
> Logo, o menor tamanho amostral, que corresponde ao menor número inteiro maior que o valor calculado, é 1537.

### Q59 · #4001270128 · FGV Analista Judiciário - Área Administrativa - Estatístico (Poder Judiciário da União) 2022 · sem resposta

*Tribunal Regional do Trabalho da Paraíba (13ª Região)* · p. 190

Uma amostra aleatória simples de tamanho 16 de uma densidade normal com média   e variância 2 apresentou os
seguintes resultados:
x̅ = 20,5 e ∑ (Xᵢ - x̅)² = 60
Um intervalo de 95% de confiança para   será dado aproximadamente por

- **A)** (19,43; 21,57) ✅
- **B)** (19,14; 21,86)
- **C)** (18,62; 22,38)
- **D)** (18,32; 22,68)
- **E)** (18,00; 23,00)

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Essa questão pede o intervalo de confiança para a média, com variância populacional desconhecida (estimada a partir
> da amostra), dado por:
> Em que o erro é calculado como:
> E a estimativa para o desvio padrão (amostral) é:
> Sabendo que
>  e que o tamanho da amostra é
> , a estimativa para o desvio padrão
> (amostral) é:
> Para um nível de confiança de 95%, temos 2,5% abaixo do limite inferior (e 2,5% acima do limite superior).
> Considerando que é fornecida a tabela da distribuição acumulada de t-Student
> , precisamos do valor de
> que delimita uma probabilidade
>  para
>  graus de liberdade. Observamos que
> . Assim, o erro é dado por:
> (28,2 −0,26; 28,2 + 0,26) = (27,94; 28,46)
> ±
> X
> E
> E = t.
> ​
> ​n
> s
> s =
> ​ =
> s2
> ​
> ​
> n −1
> ​ X
> ​ −
> ∑(
> i
> X)
> 2
> ​ X
> ​ −
> =
> ∑(
> i
> X)
> 2
> 60
> n = 16
> s =
> ​ =
> ​
> 16 −1
> 60
> ​ =
> ​
> 15
> 60
> ​ =
> 4
> 2
> P(T ≤t)
> t
> P(T ≤t) = 97,5%
> n −1 = 15
> t =
> 2,131
>
> Sabendo que a média amostral é
> , o intervalo de confiança é:

### Q60 · #4001041608 · FGV Auditor Fiscal de Tributos Estaduais (SEFAZ AM) 2022 · sem resposta

*Secretaria de Estado da Fazenda do Amazonas* · p. 191

Uma mostra aleatória simples de 1.600 eleitores mostrou que 800 disseram que, se a eleição fosse naquele momento, votariam
no candidato X.
Um intervalo de 95% de confiança para p, a verdadeira proporção de leitores que pretendiam, naquele momento, votar em X,
é aproximadamente dado por
[use P[Z < 1,96] = 0,975]

- **A)** (0,45; 0,55).
- **B)** (0,465; 0,535).
- **C)** (0,468; 0,532).
- **D)** (0,471; 0,529).
- **E)** (0,475; 0,525). ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Essa questão trabalha com um intervalo de confiança para a proporção, dada por:
> Em que
> .
> O enunciado informa que o tamanho da amostra é n = 1600, dos quais 800 votariam no candidato, logo a proporção
> de sucessos é:
> E a proporção de fracassos também é
> .
> Um nível de confiança de 95% deixa 2,5% abaixo do limite mínimo (e 2,5% acima do limite máximo), de modo que
> precisamos do valor de z, para o qual P(Z < z) = 95% + 2,5% = 97,5% = 0,975. O enunciado informou justamente que
> z = 1,96.
> Substituindo os dados na fórmula do intervalo de confiança, temos:
> E = 2,131.
> ​ =
> ​
> 16
> 2
> 2,131.
> ​ ≅
> 4
> 2
> 1,07
> =
> X
> 20,5
> ±
> X
> E = (20,5 −1,07; 20,5 + 1,07) = (19,43; 21,57)
> ​±
> p
> z.
> ​
> ​
> n
> ​.
> ​
> p q
> ​ =
> q
> 1 −
> ​p
> ​ =
> p
> ​ =
> 1600
> 800
> 2 = 0,5
> ​ =
> q
> 1 −
> ​ =
> p
> 0,5
>
> 0,5 ± 1,96.
> ​ =
> ​
> 1600
> 0,5 × 0,5
> 0,5 ± 1,96.
> ​ ≅
> 40
> 0,5
> 0,5 ± 0,025 = (0,475; 0,525)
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

## (sem heading) (19)

### Q2 · #4001748992 · FGV Analista de Gestão Corporativa - Tecnologia da Informação - Ciência de Dados (EPE) 2024 · sem resposta ⚠️ fórmula

*Empresa de Pesquisa Energética* · p. 36

Seja 𝑋 uma variável aleatória, cujo valor esperado é desconhecido e a variância é igual a 123 𝑢², onde 𝑢 é a unidade de
medida.

Sejam 𝑋 e 𝑆², a média e a variância amostrais de 𝑋, respectivamente. Com o objetivo de estimar o valor esperado de 𝑋, foi
coletada uma amostra aleatória de tamanho 300, cuja média e variância são, respectivamente, 34 𝑢 e 52 𝑢².

Considerando o exposto, de acordo com os conceitos da inferência estatística, analise os itens a seguir.

I. O valor esperado de 𝑋 não depende do tamanho da amostra.

II. A estimativa do valor esperado de 𝑋 é 34 𝑢.

III. A variância de 𝑋 é 52 𝑢².
​
=
( N
N
​
A )
2
​
=
(200000
30000 )
2
0,0225
​
=
( N
N
​
B )
2
​
=
(200000
40000 )
2
0,04
​
=
( N
N
​
C )
2
​
=
(200000
50000 )
2
0,0625
​
=
​
=
( N
N
​
D )
2
(200000
80000 )
2
0,16
s
​ =
x
2
​
​
× s
​
∑h=1
L
( N
N
​h )
2
​
xh
2
s
​ =
x
2
(0,0225 ⋅0,0099 + 0,04 ⋅0,0396 + 0,0625 ⋅0,0099 + 0,16 ⋅0,0099)
s
​ =
x
2
(0,0225 + 0,0625 + 0,16) ⋅0,0099 + 0,04 ⋅0,0396 ≅0,0041.
Questões Comentadas - FGV

Está correto o que se afirma em

- **A)** I, apenas.
- **B)** II, apenas.
- **C)** III, apenas.
- **D)** I e II, apenas. ✅
- **E)** II e III, apenas.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Em relação à afirmativa I, o valor esperado da média amostral é igual à média populacional:
> O que independe do tamanho da amostra. Logo, a afirmativa I está certa.
> Em relação à afirmativa II, para estimar o valor esperado (ou média) da variável, utilizamos a média observada na
> amostra. Como a média amostral fornecida no enunciado é
> , essa é a estimativa do valor esperado de X. Logo,
> a afirmativa II está certa.
> Em relação à afirmativa III, a variância da média amostral é dada pela razão entre a variância da população e o
> tamanho da amostra:
> O enunciado informa que a variância da população é
>  e que o tamanho amostral é
> :
> Que é diferente de 52. Ainda que a variância da população fosse desconhecida, ela seria estimada a partir da amostra,
> utilizando a variância amostral. Nessa situação, a variância da média amostral seria estimada como:
> E
> =
> (X)
> μ
> =
> X
> 34
> Var
> =
> (X)
> ​
> n
> Var(X)
> Var(X) = 123
> n = 300
> Var
> =
> (X)
> ​
> 300
> 123
> Var
> =
> (X)
> ​ =
> n
> s2
> ​
> 300
> 52
>
> Que também é diferente de 52. Logo, o item III está errado.

### Q5 · #4001072453 · FGV Agente de Tributos Estaduais - Administração e Finanças (SEFAZ BA) 2022 · sem resposta ⚠️ fórmula/texto misturado

*Secretaria de Estado da Fazenda da Bahia* · p. 40

Uma amostra aleatória simples X₁, X₂ X₃, X₄, de tamanho 4, será obtida de uma distribuição de probabilidades populacional
com média μ e variância σ².
Considere que o seguinte estimador de μ será usado
 𝑋̅ = (X₁ + X₂ + X₃ + X₄)/4.
A média e a variância de 𝑋̅ valem, respectivamente,

- **A)** μ e σ²/2.
- **B)** μ/2 e σ²/4.
- **C)** μ/4 e σ²/4.
- **D)** μ e σ²/4. E(X) = ​ = 2 a + b ​ = 2 t − ​ + t + ​ 2 1 2 1 ​ = 2 2t t Var(X) = ​ = 12 (b −a)2 ​ = 12 t + ​ − t − ​ (( 2 1) ( 2 1)) 2 ​ = 12 (1)2 ​ 12 1 E = (X) E(X) = t Var = (X) ​ = n Var(X) ​ = 12 ​ 122 1 σ ​ = X ​ = ​ 122 1 ​ 12 1 z = ​ ​ 12 1 −t X = X t − ​6 1 z = ​ = ​ 12 1 t − ​ −t 6 1 − ​ × 6 1 12 = −2 P < t − ​ (X 6 1) P(Z < −2) ✅
- **E)** 2μ e σ².

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Podemos observar que o estimador
>  corresponde à média amostral, cuja esperança (ou média) é igual à esperança
> (ou média) populacional:
> E a variância corresponde à razão entre a variância da população e o tamanho da amostra:
> Sabendo que o tamanho da amostra é n = 4, a variância é:

### Q7 · #4001243857 · FGV Analista Judiciário - Área Administrativa - Estatístico (Poder Judiciário da União) 2022 · sem resposta ⚠️ fórmula

*Tribunal Regional do Trabalho do Maranhão (16ª Região)* · p. 42

Atenção: tabelas das distribuições Normal-padrão e t-Student encontram-se abaixo. Use-as, se precisar.
Distribuição t de Student
μ
σ2
μ
​
n
σ2
s =
2
​
n −1
​ X
​ −
∑i=1
n
(
i
X)
2
​
σ2
n −1
n −1
X
​ =
n−1
2
​
s =
(
σ2
n −1)
2
​ ×
σ2
n −1
​ =
n −1
​ X
​ −
∑i=1
n
(
i
X)
2
​
σ2
​ X
​ −
∑i=1
n
(
i
X)
2
​
σ2
​ X
​ −
∑i=1
n
(
i
X)
2
(n −1)

Uma amostra aleatória simples de tamanho 784 será obtida para se estimar o valor de uma média populacional. Se σ é o valor
do desvio padrão populacional, a probabilidade de que o valor da média amostral não difira do valor da média populacional
por mais de 0,1σ, é aproximadamente igual a

- **A)** 0,995. ✅
- **B)** 0,975.
- **C)** 0,957.
- **D)** 0,946.
- **E)** 0,933.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> O enunciado pede a probabilidade de a média de uma amostra
>  de tamanho
>  não diferir (para cima ou
> para baixo) da média populacional
>  por mais que
> :
> Em que
>  é o desvio padrão populacional. Para calcular essa probabilidade, vamos utilizar a transformação da média
> amostral para a normal padrão:
> X
> n = 784
> μ
> 0,1σ
> P
> ​
> −μ
> ​ ≤0,1σ =
> (∣∣X
> ∣∣
> )
> P(−0,1σ ≤
> −
> X
> μ ≤0,1σ)
> σ
> Z =
> ​
> ​
> ​n
> σ
> −μ
> X
>
> Fazendo
>  e
> , temos:
> Similarmente, o valor de Z para
>  é
> .
> Assim, a probabilidade desejada corresponde à seguinte probabilidade na normal padrão:
> Por sua vez, a probabilidade
>  pode ser calculada como:
> Pela simetria da normal padrão, temos:
> Assim:
> Pela tabela fornecida, observamos que
> , logo a probabilidade desejada é:

### Q8 · #4001243923 · FGV Analista Judiciário - Área Administrativa - Estatístico (Poder Judiciário da União) 2022 · sem resposta ⚠️ fórmula

*Tribunal Regional do Trabalho do Maranhão (16ª Região)* · p. 44

Atenção: tabelas das distribuições Normal-padrão e t-Student encontram-se abaixo. Use-as, se precisar.
−
X
μ = 0,1σ
n = 784
Z =
​ =
​
​
784
σ
0,1σ
​ =
​
28
1
0,1
0,1 × 28 = 2,8
−
X
μ = −0,1σ
Z = −2,8
P −0,1σ ≤
−μ ≤0,1σ =
(
X
)
P(−2,8 ≤Z ≤2,8)
P(−2,8 ≤Z ≤2,8)
P(−2,8 ≤Z ≤2,8) = P(Z < 2,8) −P(Z < −2,8)
P(Z < −2,8) = P(Z > 2,8) = 1 −P(Z < 2,8)
P(−2,8 ≤Z ≤2,8) = P(Z < 2,8) −1 −P(Z < 2,8) =
[
]
2 × P(Z < 2,8) −1
P(Z < 2,8) = 0,9974
P(−2,8 ≤Z ≤2,8) = 2 × 0,9974 −1 = 1,9948 −1 = 0,9948 ≅0,995

Distribuição t de Student
Numa dada população, 50% das pessoas são do sexo feminino. Usando o teorema central do limite, se uma amostra aleatória
simples de tamanho n = 1.225 dessa população for observada, a probabilidade de que, na amostra, a porcentagem de pessoas
do sexo feminino seja menor do que 0,46 ou maior do que 0,54 é aproximadamente igual a

- **A)** 0. ✅
- **B)** 0,045.
- **C)** 0,085.
- **D)** 0,125.
- **E)** 0,150.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> O enunciado pede a probabilidade de a proporção amostral ser menor que 0,46 ou maior que 0,54:
> Considerando a aproximação pelo Teorema Central do Limite, podemos utilizar a transformação para a normal padrão,
> considerando que a média da distribuição é  e o desvio padrão (erro padrão do estimador) é
> :
> O enunciado informa que
> , logo
> , e
> . Para
> , temos:
> Assim,
> .
> Como
>  apresenta a mesma distância de 0,04 à média, a probabilidade
>  é igual à
> , haja vista a simetria da curva normal em torno da média:
> Por sua vez, a probabilidade
>  pode ser calculada pelo seu complemento:
> Pela tabela fornecida na prova, observamos que
> . O seu complemento é:
> E a probabilidade desejada é o dobro desse resultado:
> Dentre as probabilidades indicadas nas alternativas, a que mais se aproxima é P = 0.
> 13.2 Estimação Pontual
> P
> ​ < 0,46 ou
> ​ > 0,54 =
> (p
> p
> )
> P
> ​ < 0,46  +
> (p
> )
> P(
> ​ >
> p
> 0,54)
> p
> ​
> ​
> n
> p.q
> z =
> ​
>
> ​
> ​
> n
> p.q
> ​−p
> p
> p = 0,5
> q = 1 −p = 0,5
> n = 1225
> ​ =
> p
> 0,54
> z =
> ​ =
> ​
> ​
> 1225
> 0,5 × 0,5
> 0,54 −0,5
> ​ =
> ​
> 35
> 0,5
> 0,04
> ​ =
> ​
> 70
> 1
> 0,04
> 2,8
> P
> ​ > 0,54 =
> ( p
> )
> P(Z > 2,8)
> ​ =
> p
> 0,46
> P
> ​ < 0,46
> ( p
> )
> P
> ​ > 0,54
> ( p
> )
> P
> ​ < 0,46  +
> (p
> )
> P
> ​ > 0,54 =
> ( p
> )
> 2 × P(Z > 2,8)
> P(Z > 2,8)
> P(Z > 2,8) = 1 −P(Z < 2,8)
> P(Z < 2,8) = 0,9974
> P(Z > 2,8) = 1 −0,9974 = 0,0026
> P
> ​ < 0,46  +
> (p
> )
> P
> ​ > 0,54 =
> ( p
> )
> 2 × 0,0026 = 0,0052 < 0,01
>
> A estimação pontual é o valor (número) calculado para o estimador. Os principais estimadores
> são a média amostral
> , a proporção amostral  e a variância amostral
> .
> Agora, vamos estudar as propriedades dos estimadores e os métodos utilizados para obtê-los.
> Um estimador é uma função dos dados observados (na amostra), o que chamamos de
> estatística.
> Para que uma estatística possa ser considerada um bom estimador, ela deve apresentar
> determinadas características desejáveis, o que chamamos de propriedades.
> Suficiência
> Uma estatística é considerada suficiente se ela captura, a partir da amostra obtida, toda a
> informação possível sobre o parâmetro populacional desconhecido, de modo que qualquer
> outra informação associada à amostra não contribuirá com a estimação do parâmetro
> populacional.
> Em outras palavras, uma estatística suficiente é uma forma de resumir as informações presentes
> na amostra, sem perder as informações necessárias para estimar o parâmetro populacional.
> Por exemplo, a média amostral captura toda a informação, disponível na amostra, necessária
> para estimar a média populacional. Qualquer outra informação, como a média geométrica ou a
> […]

### Q12 · #4001112449 · FGV Analista Censitário - Métodos Quantitativos (IBGE) 2017 · sem resposta ⚠️ fórmula

*Instituto Brasileiro de Geografia e Estatística* · p. 99

Seja X uma variável aleatória com função de probabilidade dada por P(X =𝑥 ) = p.(1 - p)ˣ⁻¹ para x = 1, 2, 3,..., onde p é
um parâmetro desconhecido. Dispondo de uma amostra de tamanho n, 𝑥₁, 𝑥₂, 𝑥₃, ..., 𝑥ₙ, o estimador de Máxima
Verossimilhança de p é:

- **A)** 
- **B)** 
- **C)** 
- **D)**  ✅
- **E)** 

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Podemos observar que a função de probabilidade fornecida na questão é de uma variável com distribuição
> geométrica. Para essa variável, o estimador de máxima verossimilhança é o inverso da média amostral:

### Q21 · #4001670714 · FGV Inspetor - Perfil 1 - Mercado de Capitais (CVM) 2024 · sem resposta ⚠️ fórmula

*Comissão de Valores Mobiliários* · p. 108

Para a resolução da questão, pode ser necessário utilizar alguns dos resultados a seguir.
• Probabilidades aproximadas da Normal padrão (Z ~ N(0,1):
X
n
s
​ =
MV
2
​
n
​ X
​ −
∑i=1
n
(
i
X)
2
s =
​
( 2
n −1
​ X
​ −
∑i=1
n
(
i
X)
2
)
n −1
n
s
​ =
MV
2
s ×
2
​
n
n −1

• Valores aproximados da função exponencial:
• Valores aproximados da função logaritmo natural:
Também podem ser úteis os trechos de tabelas das distribuições a seguir.
• Distribuição t de Student:
• Distribuição qui-quadrado:
• Distribuição qui-quadrado:

O número de denúncias a um órgão em um certo período segue distribuição de Poisson, cujo parâmetro é desconhecido. Nas
últimas 5 horas, chegaram ao órgão as seguintes quantidades de reclamações/hora: 3, 2, 1, 1 e 3.
Com base nesses dados, e considerando-os como observações de uma amostra aleatória simples, a estimativa de máxima
verossimilhança para a probabilidade de que, nas próximas 2 horas, cheguem à agência ao menos 2 denúncias é:

- **A)** 0,10;
- **B)** 0,14;
- **C)** 0,59;
- **D)** 0,91; ✅
- **E)** 0,95.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> O estimador de máxima verossimilhança para o parâmetro da distribuição de Poisson (que corresponde à média da
> variável) é a média amostral¹. A média da amostra é:
> Essa é a estimativa de reclamações por hora. Para 2 horas, o parâmetro será o dobro:
> Para calcular a probabilidade de chegar pelo menos 2 denúncias, nesse período de 2 horas, utilizamos a probabilidade
> complementar:
> Essas probabilidades são:
> ​ =
> λMV
> =
> X
> ​ =
> 5
> 3 + 2 + 1 + 1 + 3
> ​ =
> 5
> 10
> 2
> λ = 2 × 2 = 4
> P(X ≥2) = 1 −P(X < 2) = 1 −[P(X = 0) + P(X = 1)]
> P(X = k) =
> ​
> k!
> e
> .λ
> −λ
> k
> P(X = 0) =
> ​ =
> 0!
> e
> .4
> −4
> 0
> e−4
> P(X = 1) =
> ​ =
> 1!
> e
> .4
> −4
> 1
> 4.e−4
>
> E a soma é:
> Por fim, a probabilidade desejada é complementar:
> ¹ Vamos calcular o estimador de máxima verossimilhança para a distribuição de Poisson, cuja função de distribuição de
> probabilidade é
> . A função de máxima verossimilhança
>  corresponde ao produto das
> funções de probabilidade, aplicadas para cada resultado da amostra:
> O logaritmo natural dessa função é:
> Agora, derivamos essa função em relação a  e igualamos a zero (equação de log-verossimilhança):

### Q23 · #4001809924 · FGV Analista em Gestão Pública - Estatístico (Pref Vitória/ES) 2024 · sem resposta ⚠️ fórmula

*Prefeitura de Vitória (ES)* · p. 112

Uma amostra aleatória simples X₁, X₂,..., Xₙ será obtida de uma densidade dada por f(x) =θe
, se x > 0, θ > 0, f(x) = 0, nos demais casos.
O estimador de máxima verossimilhança de θ é dado por

- **A)** 
- **B)** 
- **C)** 
- **D)** 
- **E)**  ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> A função densidade fornecida corresponde à distribuição exponencial, cuja média é o inverso do parâmetro:
> A estimativa de máxima verossimilhança para  é o inverso da média amostral²:
> ​ =
> p
> ​ =
> n
> ​X
> ∑
> ​ =
> 25
> 12
> 0,48
> ​X
> ​/n
> ∑i=1
> n
> i
> ​X
> ​/n
> ∑i=1
> n
> i
> 2
> ​X
> ​/n²
> ∑i=1
> n
> i
> 2
> ​X
> ​
> ∑i=1
> n
> i
> 2
> n/
> ​X
> ​
> ∑i=1
> n
> i
> n/
> ​X
> ​
> ∑i=1
> n
> i
> E(X) =
> ​θ
> 1
> θ
>
> ² Vamos calcular o estimador de máxima verossimilhança para a distribuição exponencial, cuja f.d.p. é
> .
> Primeiro, calculamos a função de máxima verossimilhança
> , que corresponde ao produto da função
> densidade de probabilidade, aplicada para os resultados da amostra:
> Agora, aplicamos o logaritmo natural dessa função:
> Em seguida, igualamos a derivada dessa função a zero (equação de log-verossimilhança):

### Q25 · #4001678023 · FGV Analista - Tecnologia da Informação - Ciências de Dados - Perfil 7 (CVM) 2024 · sem resposta ⚠️ fórmula

*Comissão de Valores Mobiliários* · p. 114

Para a resolução da questão, pode ser necessário utilizar alguns dos resultados a seguir.
• Probabilidades aproximadas da Normal padrão (Z ~ N(0,1):
• Valores aproximados da função exponencial:
• Valores aproximados da função logaritmo natural:
Também podem ser úteis os trechos de tabelas das distribuições a seguir.
• Distribuição t de Student:
E(X) =
​θ
1
θ
​ =
β
​
X
1
=
X
​ =
5
15 + 18 + 20 + 22 + 25
​ =
5
100
20
​ =
β
​ =
20
1
0,05

• Distribuição qui-quadrado:
• Distribuição qui-quadrado:
Suponha que o tempo X, em dias, até que uma debênture incentivada aumente seu valor de mercado em 30%, seja uma
variável aleatória com função de densidade
f(x) = θ²xe
; x > 0.
O tempo médio registrado, com base nas observações de uma amostra aleatória simples, foi de 400 dias.
Com base nessa amostra, a estimativa de máxima verossimilhança do parâmetro θ é:

- **A)** 1/40;
- **B)** 1/80;
- **C)** 1/100;
- **D)** 1/200; ✅
- **E)** 1/400.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> A função densidade de probabilidade fornecida se assemelha à distribuição exponencial, em que o parâmetro é
> estimado pelo inverso da média amostral. No entanto, em vez de , a função exponencial é multiplicada por
> .
> Para calcular o estimador de máxima verossimilhança para a função densidade fornecida, vamos primeiro calcular a
> função de máxima verossimilhança
> , que corresponde ao produto das funções de probabilidade, aplicadas
> para os resultados da amostra:
> Agora, aplicamos o logaritmo natural dessa função:
> Em seguida, igualamos a derivada dessa função a zero (equação de log-verossimilhança):
> Sabendo que a média amostral observada foi
> , a estimativa de máxima verossimilhança é:

### Q26 · #4001693694 · FGV Tecnologista Pleno I - Desenvolvimento ou Aprimoramento de Sistema de Assimilação de Dados nas 2024 · sem resposta ⚠️ fórmula/texto misturado

*Instituto Nacional de Pesquisas Espaciais* · p. 116

Componentes do Sistema Terrestre (INPE)
No estudo de dispositivos semicondutores usados na construção de satélites, optou-se por utilizar o método da máxima
verossimilhança na estimação dos parâmetros do estudo. Segundo os especialistas, esse método foi escolhido por apresentar
boas propriedades.

Assinale a opção que apresenta as propriedades que pertencem ao método escolhido.

- **A)** Não tendenciosidade e consistência.
- **B)** Invariância e tem distribuição assintoticamente normal. ✅
- **C)** Não tendenciosidade e tem distribuição assintoticamente normal.
- **D)** Invariância e tem distribuição normal independentemente do tamanho da amostra.
- **E)** Assintoticamente não tendenciosos e tem distribuição normal independentemente do tamanho da amostra. θ θ2 L(θ,  x ​) i L θ,  x ​ = ( i) θ .e × 2 −θ.x ​1 θ .e × 2 −θ.x ​2 … × θ .e = 2 −θ.x ​n θ .e 2.n −θ. ​ x ​ ∑i=1 n i ln L θ,  x ​ = ( i) ln θ .e = ( 2.n −θ. ​ x ​ ∑i=1 n i) 2.n. ln θ −θ. ​x ​ ∑i=1 n i ​ = ∂θ ∂ln L θ,  x ​ ( i) ​ − θ 2.n ​x ​ = ∑i=1 n i 0 2. ​ = θ n ​x ​ ∑i=1 n i θ = ​ = ​x ​ ∑i=1 n i 2.n ​ X 2 = X 400 = θ ​ = 400 2 ​ 200 1

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Os estimadores de máxima verossimilhança apresentam as seguintes propriedades:
> Consistência, ou seja, convergem para o parâmetro estimado. Isso implica que, para grandes amostras, eles são
> não viciados e de variância mínima (eficiência assintótica).
> Distribuição aproximadamente normal, para grandes amostras (distribuição assintoticamente normal).
> Invariância, ou seja, se se
>  é o estimador de máxima verossimilhança para , então qualquer função desse
> estimador
>  também será o estimador de máxima verossimilhança para
> .
> Agora, vamos analisar as alternativas. Os estimadores de máxima verossimilhança não apresentam a propriedade de
> não tendência, exceto para grandes amostras. Por esse motivo, as alternativas A e C estão erradas.
> Em relação à alternativa B, os estimadores de máxima verossimilhança apresentam tanto a propriedade de invariância
> quanto de distribuição assintoticamente normal. Logo, a alternativa B está certa.
> Ademais, a distribuição desses estimadores é normal apenas para grandes amostras (e não para qualquer tamanho de
> amostra. Por isso, as alternativas D e E estão erradas.

### Q29 · #4001425877 · FGV Analista Judiciário - Área Apoio Especializado - Estatística (TJ SE) 2023 · sem resposta ⚠️ fórmula

*Tribunal de Justiça do Estado de Sergipe* · p. 120

Seja X₁, X₂, ..., Xₙ uma amostra aleatória da distribuição de Poisson com média λ, λ > 0. O estimador de máxima
verossimilhança do desvio padrão é dado por:

- **A)**  ✅
- **B)** 
- **C)** 
- **D)** 
- **E)** 

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> L θ,  x
> ​ =
> (
> i)
> ​f(θ, x
> ​) =
> ∏i=1
> n
> i
> ​[g(θ, t) × h x
> ​ ] =
> ∏i=1
> n
> (
> i)
> g(θ, t) ×
> ​h(x
> ​)
> ∏i=1
> n
> i
> ln L θ,  x
> ​ =
> (
> i)
> ln g(θ, t) +
> ​h(x
> ​)
> ∑i=1
> n
> i
> θ
> h(x
> ​)
> i
> θ
> ​ =
> ∂θ
> ∂[ln L θ,  x
> ​ ]
> (
> i)
> ​ =
> ∂θ
> ∂[ln g(θ, t)]
> 0
> x
> ​i
> t
>
> A distribuição de Poisson possui um único parâmetro 𝜆, que corresponde tanto à média quanto à variância da
> distribuição. Pelo método de máxima verossimilhança, a estimativa desse parâmetro é a média amostral:
> Sabendo que esse parâmetro corresponde à variância da distribuição, então o desvio padrão é estimado pela raiz
> quadrada da média amostral:

### Q33 · #4001418039 · FGV Perito Criminal 4ª Classe - Economia (PC AM) 2021 · sem resposta ⚠️ fórmula

*Polícia Civil do Estado do Amazonas* · p. 125

Suponha que X tenha distribuição normal com média µ e variância σ₂ . Considere uma amostra aleatória X₁, X₂ e X₃.
Dos estimadores da média populacional a seguir, assinale o que é viesado.

- **A)** 
- **B)** 
- **C)** 
- **D)**  ✅
- **E)** X₂.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> O enunciado pede para reconhecermos o estimador viesado. Para um estimador viesado (ou tendencioso), a sua
> esperança é diferente do parâmetro sendo estimado, no caso, a média populacional
> .
> A esperança do estimador indicado na alternativa A é:
> Pelas propriedades da esperança, a esperança da soma é igual à soma das esperanças:
> E θ
> ​ =
> ( D)
> E
> ​
> =
> (
> 5
> 2X
> ​ + 3X
> ​ + 2X
> ​ + 3X
> ​
> 1
> 2
> 3
> 4 )
> ​
> 5
> 2.E X
> ​ + 3E X
> ​ + 2.E X
> ​ + 3.E(X
> ​)
> (
> 1)
> (
> 2)
> (
> 3)
> 4
> E X
> ​ =
> (
> 1)
> E X
> ​ =
> (
> 2)
> E X
> =
> (
> 3)
> E(X
> ​) =
> 4
> μ
> E θ
> ​ =
> ( D)
> ​ =
> 5
> 2.μ + 3.μ + 2.μ + 3.μ
> ​ =
> 5
> 10.μ
> 2.μ
> E θ
> ​ =
> ( E)
> E 5.X
> ​ =
> (
> 4)
> 5.E X
> ​ =
> (
> 4)
> 5.μ
> μ
> E T
> ​ =
> (
> A)
> E
> ​X
> ​ +
> ​X
> ​
> (2
> 1
> 1
> 2
> 1
> 2)
>
> Ademais, quando multiplicamos a variável por uma constante, a esperança é multiplicada pela mesma constante, logo:
> Considerando que a amostra segue a mesma distribuição da população, temos
>  e
> :
> Como a esperança desse estimador é igual ao parâmetro populacional sendo estimado ( ), concluímos que esse
> estimador é não tendencioso (ou não viesado).
> O estimador indicado na alternativa B é muito similar ao da alternativa A:
> Considerando que a amostra segue a mesma distribuição da população, temos
>  e
> :
> Logo, esse também é um estimador não viesado.
> A esperança do estimador indicado na alternativa C é:
> Sendo
> ,
>  e
> , temos:
> Portanto, esse estimador também é não viesado. Para o estimador da alternativa D, a esperança é:
> Sendo
> ,
>  e
> , temos:
> Que é diferente de
> , logo, esse estimador é viesado. Por fim, para a alternativa E, temos:
> Sendo
> , então:
> E T
> ​ =
> (
> A)
> E
> ​X
> ​
> +
> (2
> 1
> 1)
> E
> ​X
> ​
> (2
> 1
> 2)
> E T
> ​ =
> (
> A)
> ​.E X
> ​ +
> 2
> 1
> (
> 1)
> ​.E X
> ​
> 2
> 1
> (
> 2)
> E X
> ​ =
> (
> 1)
> μ
> E X
> ​ =
> (
> 2)
> μ
> E T
> ​ =
> (
> A)
> ​.μ +
> 2
> 1
> ​.μ =
> 2
> 1
> μ
> μ
> E T
> ​ =
> (
> B)
> E
> ​X
> ​ +
> ​X
> ​
> =
> (2
> 1
> 1
> 2
> 1
> 3)
> E
> ​X
> ​
> +
> (2
> 1
> 1)
> E
> ​X
> ​
> =
> (2
> 1
> 3)
> ​.E X
> ​ +
> 2
> 1
> (
> 1)
> ​.E X
> ​
> 2
> 1
> (
> 3)
> E X
> ​ =
> (
> 1)
> μ
> E X
> ​ =
> (
> 3)
> μ
> E T
> ​ =
> (
> B)
> ​.μ +
> 2
> 1
> ​.μ =
> 2
> 1
> μ
> E T
> ​ =
> (
> C)
> E
> ​X
> ​ +
> ​X
> ​ +
> ​X
> ​
> =
> (2
> 1
> 1
> 4
> 1
> 2
> 4
> 1
> 3)
> E
> ​X
> ​
> +
> (2
> 1
> 1)
> E
> ​X
> ​
> +
> (4
> 1
> 2)
> E
> ​X
> ​
> =
> (4
> 1
> 3)
> ​.E X
> ​ +
> 2
> 1
> (
> 1)
> ​.E X
> ​ +
> 4
> 1
> (
> 2)
> ​.E X
> ​
> 4
> 1
> (
> 3)
> E X
> ​ =
> (
> 1)
> μ E X
> =
> (
> 2)
> μ
> E X
> ​ =
> (
> 3)
> μ
> E T
> ​ =
> (
> C)
> ​.μ +
> 2
> 1
> ​.μ +
> 4
> 1
> ​.μ =
> 4
> 1
> μ
> E T
> ​ =
> (
> D)
> E
> ​X
> ​ +
> ​X
> ​ +
> ​X
> ​
> =
> (2
> 1
> 1
> 2
> 1
> 2
> 2
> 1
> 3)
> E
> ​X
> ​
> +
> (2
> 1
> 1)
> E
> ​X
> ​
> +
> (2
> 1
> 2)
> E
> ​X
> ​
> =
> (2
> 1
> 3)
> ​.E X
> ​ +
> 2
> 1
> (
> 1)
> ​.E X
> ​ +
> 2
> 1
> (
> 2)
> ​.E X
> ​
> 2
> 1
> (
> 3)
> E X
> ​ =
> (
> 1)
> μ E X
> =
> (
> 2)
> μ
> E X
> ​ =
> (
> 3)
> μ
> E T
> ​ =
> (
> D)
> ​.μ +
> 2
> 1
> ​.μ +
> 2
> 1
> ​.μ =
> 2
> 1
> ​.μ
> 2
> 3
> μ
> E T
> ​ =
> (
> E)
> E X
> ​
> (
> 2)
> E X
> ​ =
> (
> 2)
> μ
> E T
> ​ =
> (
> E)
> μ
>
> Ou seja, o estimador é não viesado.

### Q34 · #4001244144 · FGV Analista Judiciário - Área Administrativa - Estatístico (Poder Judiciário da União) 2022 · sem resposta ⚠️ fórmula

*Tribunal Regional do Trabalho do Maranhão (16ª Região)* · p. 127

Atenção: tabelas das distribuições Normal-padrão e t-Student encontram-se abaixo. Use-as, se precisar.
Distribuição t de Student

Considere X₁, X₂, ..., Xₙ uma amostra aleatória simples de uma função de densidade exponencial parâmetro θ, ou seja,
f(x; θ) = θexp{-θx}, se x > 0, f(x, θ) = 0, se x ≤ 0.
O estimador não tendencioso de variância uniformemente mínima de 1/θ é

- **A)** 
- **B)**  ✅
- **C)** 
- **D)** 
- **E)** 

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> O enunciado pede o estimador eficiente, isto é, não tendencioso e de variância mínima para
> , sendo  o parâmetro
> de uma distribuição exponencial.
> O estimador eficiente para o parâmetro da distribuição exponencial, que usualmente indicamos como
> , é o inverso
> da média amostral:
> ​θ
> 1
> θ
> λ
> =
> λ
> ​
> X
> 1
>
> Assim, para estimar o inverso do parâmetro, temos:
> Sabendo que a média amostral é
> , então:
> 13.3 Estimação Intervalar
> Após obtermos uma estimativa para o parâmetro populacional desejado (estimação pontual),
> calculamos um intervalo associado a esse parâmetro. Ou seja, na estimação intervalar (ou
> estimação por intervalos), a estimativa deixa de ser um ponto (isto é, um valor único) e passa a
> ser um intervalo. Esse intervalo, chamado intervalo de confiança, fornece uma noção da
> precisão da estimativa.
> O intervalo de confiança é construído em torno da estimativa pontual
> , da forma
> , que também pode ser indicado como
> . Esse intervalo indica que o
> parâmetro populacional  deve estar entre o limite inferior,
> , e o limite superior
> . O
> valor
>  corresponde à metade da amplitude do intervalo, podendo ser chamado de margem
> de erro, erro de precisão, erro máximo.
> Como assim o parâmetro “deve” estar no intervalo? É possível que o parâmetro  esteja fora
> desse intervalo? Por se tratar de um intervalo construído em torno de uma variável aleatória,
> sim! Em Inferência Estatística, sempre convivemos com um nível de dúvida. Mas, felizmente, é
> possível dimensionar esse nível de dúvida.
> Assim, atribuímos ao intervalo um nível (ou grau) de confiança
> , indicado em forma
> percentual, por exemplo, 95%. A interpretação desse nível é a seguinte: repetindo o
> procedimento para a construção do intervalo muitas vezes, em
>  (por exemplo, 95%)
> dessas vezes, o intervalo construído incluirá o parâmetro populacional.
> Ou seja, o nível de confiança é uma probabilidade. Porém, não se trata da probabilidade de o
> parâmetro populacional pertencer ao intervalo, uma vez que o parâmetro populacional é fixo
> (embora seja desconhecido). O nível de confiança representa a probabilidade de o intervalo, o
> qual é construído a partir de variáveis aleatórias, incluir o parâmetro populacional.
> Quanto maior o nível de confiança (
> ), ou seja, quanto maior for a probabilidade de o
> intervalo incluir o parâmetro populacional, maior será o tamanho do intervalo, se mantivermos
> ​ =
> λ
> 1
> ​ =
> ​
> X
> 1
> 1
> X
> =
> X
> ​
> n
> ​X
> ​
> ∑i=1
> n
> i
> ​ =
> λ
> 1
> ​
> n
> ​X
> ​
> ∑i=1
> n
> i
> 
> Para assistir ao vídeo correspondente, acesse o LDI.
> […]

### Q35 · #4001067273 · FGV Analista Judiciário - Área Apoio Especializado - Estatística (TJDFT) 2022 · sem resposta ⚠️ fórmula

*Tribunal de Justiça do Distrito Federal e dos Territórios* · p. 140

Tabelas para consulta
Tabela da distribuição t-student
Tabela da distribuição Qui-quadrado
1200 ± 1,96 ×
​
​
225
150
1200 ± 1,96 ×
​
15
150
1200 ± 1,96 × 10
1200 ± 19,6
1200 −19,6 = 1180,4;  1200 + 19,6 = 1219,6

Tabela da distribuição Normal padrão
Uma grande amostra foi selecionada para estimar o tempo médio de tramitação de um tipo particular de ação em uma
comarca. Essa amostra demonstrou que o intervalo bilateral de 95% de confiança para o tempo médio de tramitação estava
entre 8 e 10 anos.
Com o objetivo de aumentar a precisão dessa estimativa, um estatístico resolveu diminuir a confiança para 85%.
O novo intervalo de confiança passou a ser, aproximadamente, igual a:

- **A)** 9 ± 0,26;
- **B)** 9 ± 0,34;
- **C)** 9 ± 0,72; ✅
- **D)** 9 ± 0,88;
- **E)** 9 ± 1,44.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> A questão informa que, para um nível de 95% de confiança, o intervalo para estimar a média foi (8; 10), ou seja, 9
>  1.
> O erro portanto é dado por:
> E a questão pede o novo intervalo, quando reduzimos o nível de confiança para 85%, sabendo que os demais
> parâmetros continuarão os mesmos.
> Assim, precisamos comparar o valor de z para 95% de confiança e o valor de z para 85% de confiança.
> A prova apresenta a tabela normal da forma P(Z > Z ). Para um nível de
>  de confiança, resta
> abaixo do limite inferior do intervalo e
>  acima do limite superior do intervalo.
> Logo, precisamos do valor de Z associado a uma probabilidade P(Z > Z ) = 2,5% = 0,025. Pela tabela fornecida,
> temos que Z = 1,96
>  2.
> Para um nível de
>  de confiança, temos
>  abaixo do limite inferior e
>  acima do
> limite superior do intervalo.
> Logo, precisamos do valor de Z associado a uma probabilidade P(Z > Z ) = 7,5% = 0,075. Pela tabela fornecida,
> temos que Z = 1,44.
> Agora, vamos calcular a razão entre os valores de z:
> Considerando que o erro é diretamente proporcional ao valor de z, a razão entre os erros segue essa mesma
> proporção:
> Sabendo que o erro a 95% de confiança é igual a 1, então o erro a 85% de confiança é:
> ±
> E = z
> ​.
> ​ =
> 95%
> ​n
> σ
> 1
> ​0
> 1 −α = 95%
> ​ =
> 2
> α
> 2,5%
> ​ =
> 2
> α
> 2,5%
> ​0
> ​0
> ​0
> ≅
> 1 −α = 85%
> ​ =
> 2
> α
> 7,5%
> ​ =
> 2
> α
> 7,5%
> ​0
> ​0
> ​0
> ​ ≅
> z
> ​
> 95%
> z
> ​
> 85%
> ​ =
> 2
> 1,44
> 0,72
> ​ ≅
> E
> ​
> 95%
> E
> ​
> 85%
> 0,72
> E
> ​ ≅
> 85%
> 0,72 × E
> ​ =
> 95%
> 0,72 × 1 = 0,72
>
> Logo, o intervalo de confiança é da forma 9
>  0,72.

### Q37 · #4001067578 · FGV Analista Judiciário - Área Apoio Especializado - Estatística (TJDFT) 2022 · sem resposta ⚠️ figura

*Tribunal de Justiça do Distrito Federal e dos Territórios* · p. 150

Tabelas para consulta
Tabela da distribuição t-student
Tabela da distribuição Qui-quadrado
Tabela da distribuição Normal padrão

Em um modelo de simulação de uma fila com apenas um servidor para atendimento, foram realizadas 9 replicações para
determinar o número médio de pessoas em fila.
Os resultados obtidos para cada replicação estão no quadro a seguir.
O intervalo bilateral de confiança de 95% para a média é, aproximadamente:

- **A)** [1,83;3,39];
- **B)** [1,73;3,50];
- **C)** [1,69;3,53]; ✅
- **D)** [0,33;4,83];
- **E)** [0,04;5,12].

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Essa questão trabalha com um intervalo de confiança para a média, com variância desconhecida:
> ±
> X
> t.
> ​
> ​n
> s
>
> Em que  é a estimativa para o desvio padrão. Pela tabela fornecida na questão, temos
>  e
> .
> Ademais, o enunciado informa que
>  (logo,
> ).
> Um intervalo com 95% de confiança deixa 2,5% abaixo do limite inferior e 2,5% acima do limite superior.
> Logo, precisamos do valor de t associada a uma probabilidade P(T > t ) = 2,5% = 0,025.
> Pela tabela de t-Student fornecida, observamos que, para n - 1 = 8 graus de liberdade e 0,025 de área da cauda
> superior, temos t = 2,306
>  2,3. Substituindo esses dados na fórmula do intervalo de confiança:
> Diferença entre populações
> Para comparar os resultados provenientes de duas populações independentes, podemos
> construir um intervalo de confiança para a diferença entre as médias de duas populações.
> Suponha que desejamos comparar o tempo médio de estudo entre os concurseiros solteiros e
> os concurseiros casados. Para isso, selecionamos uma amostra de cada um dos grupos e
> calculamos as médias de cada uma delas,
>  e
> . Em seguida, construímos um intervalo para
> a diferença
> .
> Analogamente ao intervalo de confiança para a média de uma população, somamos e
> subtraímos um erro da diferença observada nas amostras:
> E o erro corresponde ao produto do valor crítico tabelado, associado ao nível de confiança
> desejado, , multiplicado pelo erro padrão (ou desvio padrão) do estimador, assim como vimos
> anteriormente:
> A diferença está no cálculo do erro padrão
> . Vejamos.
> A variância da diferença entre as médias corresponde à soma das variâncias, uma vez que as
> médias são variáveis independentes:
> Como vimos antes, a variância da média amostral de cada população é a razão entre a variância
> da população e o tamanho da amostra:
> Sabendo que o erro padrão é a raiz quadrada da variância, temos:
> s
> =
> X
> 2,61
> s = 1,20
> n = 9
> ​ =
> n
> ​ =
> 9
> 3
> ​0
> ​0
> ​0
> ≅
> 2,61 ± 2,3.
> ​ =
> 3
> 1,2
> 2,61 ± 2,3 × 0,4 = 2,61 ± 0,92 = (1,69; 3,53)
> ​
> x
> ​S
> ​
> x
> ​
> C
> ​ −
> x
> ​S
> ​
> x
> ​
> C
> IC =
> ​ −
> ​ ±
> (x
> ​S
> x
> ​
> C)
> E
> z
> E = z.σ
> ​
> ​−
> ​
> x
> ​
> S
> x
> ​
> C
> σ
> ​
> ​−
> ​
> x
> ​
> S
> x
> ​
> C
> Var
> ​ −
> ​ =
> (x
> ​S
> x
> ​
> C)
> Var
> ​) + Var(
> ​
> (x
> ​S
> x
> ​
> C)
> Var
> ​ −
> ​ =
> (x
> ​S
> x
> ​
> C)
> +
> n
> ​S
> Var(X )
> S
> ​
> n
> ​
> C
> Var(X
> ​)
> C
>
> Vamos supor que a variância da população de solteiros seja
>  e a de casados seja
> . Supondo que tenha sido extraída uma amostra de tamanho 100 de cada
> população, ou seja,
>  e
> , o erro padrão da diferença entre médias é:
> Para
> , que corresponde a um nível de aproximadamente 95% de confiança, a margem de
> erro é:
> […]

### Q40 · #62133097 · FGV Técnico Superior Especializado - Estatística (DPE RJ) 2018 · sem resposta ⚠️ fórmula

*Defensoria Pública do Estado do Rio de Janeiro* · p. 164

Com o objetivo de produzir uma estimativa por intervalo para a variância populacional, realiza-se uma amostra de tamanho n
= 4, obtendo-se, após a extração, os seguintes resultados:

X₁ = 6,    X₂ = 3,    X₃ = 11    e X₄ = 12
Informações adicionais:
x
P X
< x =
(
2
)
0,025
x = X
​ =
INF
2
0,48
x
P X
< x =
(
2
)
0,975
x = X
​ =
SUP
2
11,14
s =
2
0,0125
​ =
X
​
SUP
2
(n −1).s2
​ =
11,14
4 × 0,0125
​ ≅
11,14
0,05
0,004
​ =
X
​
INF
2
(n −1).s2
​ =
0,48
4 × 0,0125
​ ≅
0,48
0,05
0,104
(0,004;0,104)
​ X
​ −
∑(
i
X)
2
s2
IC =
​;
​
(
X
​
SUP
2
(n −1).s2
X
​
INF
2
(n −1).s2
)
s =
2
​
n −1
X
​ −
∑(
i
X)
2
IC =
​ ×
​;
​ ×
​
( X
​
SUP
2
(n −1)
n −1
X
​ −
∑(
i
X)
2
X
​
INF
2
(n −1)
n −1
​ X
​ −
∑(
i
X)
2
)
IC =
​;
​
(
X
​
SUP
2
X
​ −
∑(
i
X)
2
X
​
INF
2
​ X
​ −
∑(
i
X)
2
)

Então, sobre o resultado da estimação, e considerando-se um grau de confiança de 90%, tem-se que:

- **A)** 
- **B)** 
- **C)**  ✅
- **D)** 
- **E)** 

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> O intervalo de confiança para a variância é dado por:
> Primeiro, precisamos calcular a estimativa para variância
>  (variância amostral):
> Para isso, precisamos da média amostral:
> Logo, o estimador da variância é:
> O enunciado informa que o tamanho da amostra é n = 4, logo, o número de graus de liberdade é n – 1 = 3.
> Sabendo que o intervalo de confiança é de
> , precisamos dos valores da tabela que delimitam as
> probabilidades
>  e
> .
> O enunciado informa que
> , logo
> ; e
> , logo
> .
> ​;
> ​
> (
> X
> ​
> SUP
> 2
> (n −1).s2
> X
> ​
> INF
> 2
> (n −1).s2
> )
> s2
> s =
> 2
> ​
> n −1
> ​ X
> ​ −
> ∑i=1
> n
> (
> i
> X)
> 2
> =
> X
> ​ =
> n
> ​X
> ​
> ∑
> i
> ​ =
> 4
> 6 + 3 + 11 + 12
> ​ =
> 4
> 32
> 8
> s =
> 2
> ​ =
> 4 −1
> (6 −8) + (3 −8) + (11 −8) + (12 −8)
> 2
> 2
> 2
> 2
> ​
> 3
> (−2) + (−5) + (3) + (4)
> 2
> 2
> 2
> 2
> s =
> 2
> ​ =
> 3
> 4 + 25 + 9 + 16
> ​ =
> 3
> 54
> 18
> 1 −α = 90% = 0,9
> P X < X
> ​ =
> (
> 2
> INF
> 2
> )
> ​ =
> 2
> α
> 0,05
> P X < X
> ​ =
> (
> 2
> SUP
> 2
> )
> 1 −
> ​ =
> 2
> α
> 0,95
> P X
> ​ < 0,40 =
> (
> 3
> 2
> )
> 0,05
> X
> ​ =
> INF
> 2
> 0,4
> P X
> ​ < 0,9 =
> (
> 3
> 2
> )
> 0,95
> X
> ​ =
> Sup
> 2
> 9
>
> Assim, os limites inferior e superior são:
> Nota: O próximo tópico é bem avançado, tendo sido desenvolvido em razão de uma questão da
> FCC/2025.
> Para construir um intervalo de confiança para o parâmetro
>  de uma variável com distribuição
> exponencial, devemos considerar que a soma de
>  variáveis independentes com distribuição
> exponencial segue distribuição gama, com parâmetros
>  e
>  (essa distribuição também pode
> ser chamada de hipoexponencial ou de Erlang).
> Quando multiplicamos a soma dessas variáveis por
> , o resultado segue distribuição qui-
> quadrado com
>  graus de liberdade².
> Assim, o intervalo de confiança para a soma das distribuições exponenciais pode ser
> representado como:
> Isolando  nessa expressão, temos:
> Portanto, o intervalo de confiança para o parâmetro  é dado por:
> Em que
>  são os valores tabelados da distribuição qui-quadrado, com
>  graus de
> liberdade e
>  é o valor da soma das variáveis exponenciais observada na amostra.
> ² Para demonstrar isso, vamos utilizar a Função Geradora de Momentos (FGM) da distribuição
> exponencial:
> L
> ​ =
> Inf
> ​ =
> 9
> 3 × 18
> 6
> L
> ​ =
> Sup
> ​ =
> 0,4
> 3 × 18
> 135
> Intervalo de Confiança para a Distribuição Exponencial
> λ
> n
> n
> λ
> 2.λ
> 2.n
> X
> ​ <
> INF
> 2
> 2.λ.
> ​ X <
> ∑
> X
> ​
> SUP
> 2
> λ
> ​ <
> 2.
> ​ X
> ∑
> X
> ​
> INF
> 2
> λ <
> ​
> 2.
> ​ X
> ∑
> X
> ​
> SUP
> 2
> λ
> IC =
> ​;
> ​
> (2.
> ​ X
> ∑
> X
> ​
> INF
> 2
> 2.
> ​ X
> ∑
> X
> ​
> SUP
> 2
> )
> X
> ​,  X
> ​
> INF
> 2
> SUP
> 2
> 2n
> ​ X
> ∑
> M
> ​(t) =
> X
> ​
> λ −t
> λ
>
> Pelas propriedades da FGM, a FGM da soma de variáveis independentes é igual ao produto das
> FGM. Logo, a FGM da soma de
>  variáveis exponenciais independentes com o mesmo
> parâmetro  é:
> […]

### Q51 · #4001670715 · FGV Inspetor - Perfil 1 - Mercado de Capitais (CVM) 2024 · sem resposta ⚠️ fórmula

*Comissão de Valores Mobiliários* · p. 180

Para a resolução da questão, pode ser necessário utilizar alguns dos resultados a seguir.
• Probabilidades aproximadas da Normal padrão (Z ~ N(0,1):
n =
​
.p.(1 −
(E
z )
2
p)
E = 3% = 0,03
z = 1,96
p = 1 −p = 0,5
n =
​
×
(0,03
1,96)
2
0,5 × 0,5 = 65,33 ×
2
0,25 ≅4268 × 0,25 ≅1067

• Valores aproximados da função exponencial:
• Valores aproximados da função logaritmo natural:
Também podem ser úteis os trechos de tabelas das distribuições a seguir.
• Distribuição t de Student:
• Distribuição qui-quadrado:
• Distribuição qui-quadrado:

Um investidor quer construir um intervalo de confiança para a variância dos retornos de um ativo, com base em uma amostra
aleatória de 11 dias. A variância amostral dos retornos no período foi 19,7.
Supondo que os retornos sigam distribuição normal, o limite superior do intervalo de 90% para a variância (considerando
probabilidades iguais em cada cauda) é:

- **A)** 35;
- **B)** 40;
- **C)** 45;
- **D)** 50; ✅
- **E)** 55.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Essa questão pede o limite superior do intervalo de confiança para a variância, dado por:
> O enunciado informa que o tamanho da amostra é
>  e que a variância amostral observada é
> .
> Para um nível de 90% de confiança, temos 5% abaixo do limite inferior e 5% acima do limite superior. Assim, o limite
> inferior está associado a 95% de área da extremidade superior, ou seja,
> . Para
> graus de liberdade, observamos que
> .
> Assim, o limite superior do intervalo é:

### Q52 · #4001678024 · FGV Analista - Tecnologia da Informação - Ciências de Dados - Perfil 7 (CVM) 2024 · sem resposta ⚠️ fórmula

*Comissão de Valores Mobiliários* · p. 182

IC =
​;
​
(
X
​
Sup
2
(n −1)s2
X
​
Inf
2
(n −1)s2
)
n = 11
s =
2
19,7
P
X > X
​
=
(
2
Inf
2 )
0,95
n −1 = 10
X
​ =
Inf
2
3,94
L
​ =
Sup
​ =
X
​
Inf
2
(n −1)s2
=
3,94
(11 −1) × 19,7
​ =
3,94
197
50

Para a resolução da questão, pode ser necessário utilizar alguns dos resultados a seguir.
• Probabilidades aproximadas da Normal padrão (Z ~ N(0,1):
• Valores aproximados da função exponencial:
• Valores aproximados da função logaritmo natural:
Também podem ser úteis os trechos de tabelas das distribuições a seguir.
• Distribuição t de Student:
• Distribuição qui-quadrado:
• Distribuição qui-quadrado:

Um indicador de desempenho das instituições que atuam no mercado financeiro brasileiro é avaliado com base nas 8
observações de uma amostra aleatória simples, considerando 8 dessas instituições. O desvio padrão amostral do indicador foi
igual a 8.
Supondo que a distribuição dos valores do indicador no universo em estudo seja Normal, o limite inferior do intervalo de
confiança de 95% para a variância populacional é, aproximadamente (considere probabilidades iguais nas caudas):

- **A)** 16;
- **B)** 20;
- **C)** 24;
- **D)** 28; ✅
- **E)** 32.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Essa questão pede o limite superior do intervalo de confiança para a variância, dado por:
> O enunciado informa que o tamanho da amostra é
>  e que o desvio padrão amostral é
> , logo a variância
> amostral é
> .
> Para um nível de 95% de confiança, temos 2,5% abaixo do limite inferior e 2,5% acima do limite superior. Assim, o
> limite inferior está associado a 2,5% de área da extremidade superior, ou seja,
> . Para
>  graus de liberdade, observamos que
> . Assim, o limite superior do intervalo é:

### Q53 · #4001425899 · FGV Analista Judiciário - Área Apoio Especializado - Estatística (TJ SE) 2023 · sem resposta ⚠️ fórmula

*Tribunal de Justiça do Estado de Sergipe* · p. 184

IC =
​;
​
(
X
​
Sup
2
(n −1)s2
X
​
Inf
2
(n −1)s2
)
n = 8
s = 8
s =
2
8 =
2
64
P X > X
​ =
(
2
Sup
2 )
0,025
n −
1 = 7
X
​ =
Sup
2
16,013
L
​ =
Inf
​ =
X
​
Sup
2
(n −1)s2
​ =
16,013
(8 −1) × 64
​ ≅
16,013
448
28

Um analista gostaria de estimar a quantidade média de processos administrativos com 95% de confiança. Assuma que o
desvio padrão é conhecido e igual a 5 processos. A margem de erro aceita é 0,25.
O menor tamanho amostral que o analista deve usar é, aproximadamente:
Obs: assuma que a estatística teste utilizada é 1,96.

- **A)** 6;
- **B)** 39;
- **C)** 307;
- **D)** 384;
- **E)** 1.537. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Essa questão trabalha com o tamanho amostral para construir um intervalo de confiança para a média, com variância
> conhecida. A fórmula do tamanho amostral é:
> O enunciado informa que z = 1,96; que a margem de erro E = 0,25 e que o desvio padrão  = 5:
> Logo, o menor tamanho amostral, que corresponde ao menor número inteiro maior que o valor calculado, é 1537.

### Q58 · #4000971672 · FGV Consultor do Tesouro Estadual - Ciências Econômicas (SEFAZ ES) 2021 · sem resposta ⚠️ fórmula

*Secretaria de Estado da Fazenda do Espírito Santo* · p. 188

Uma amostra aleatória simples X₁, X₂ ..., X₂₂₅, de tamanho 225, de uma população suposta normal com média e
variância desconhecidas forneceu os seguintes dados:
 𝑥̅= 28,2
 ∑(𝑥𝑖 − 𝑥̅)² = 896
Lembre que se Z tem distribuição normal padrão então P[Z < 1,64] = 0,95, P[Z < 1,96] = 0,975.
Um intervalo de 95% de confiança para a média populacional será dado aproximadamente por

- **A)** (27,94; 28,46) n = ​.σ (E z ) 2 z E σ σ n = ​.5 = (0,25 1,96 ) 2 (39,2) = 2 1536,64 ✅
- **B)** (27,76; 28,64)
- **C)** (27,38; 29,02)
- **D)** (27,18; 29,22)
- **E)** (26,16; 30,24)

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Essa questão trabalha com um intervalo de confiança para a média. Se a variância fosse conhecida, teríamos:
> O enunciado informa que a variância não é conhecida, sendo necessário estimá-la a partir da variância amostral. O
> estimador não tendencioso para a variância é:
> Nessa situação, utilizaríamos a distribuição de t-Student, mas como a amostra é significativamente grande (
> ), podemos utilizar a distribuição normal. Então, passemos aos cálculos. Sabendo que
> , então a estimativa para a variância é:
> Logo, a estimativa para o desvio padrão é a raiz quadrada:
> Para um intervalo de 95% de confiança, que deixa 2,5% abaixo do limite inferior do intervalo e 2,5% acima do limite
> superior, precisamos do valor de z que delimita uma probabilidade P(Z < z) = 97,5%.
> Pelos dados fornecidos no enunciado, observamos que z = 1,96. Logo, o erro do intervalo de confiança é:
> E o intervalo de confiança é:
> −z.
> ​;
> + z.
> ​
> (x
> ​n
> σ
> x
> ​n
> σ )
> s =
> 2
> ​
> n −1
> ​ x
> ​ −
> ∑i=1
> n
> (
> i
> x)2
> n =
> 225 > 30
> ​ x
> ​ −
> =
> ∑i=1
> n
> (
> i
> x)2
> 896
> s =
> 2
> ​ =
> 224
> 896
> 4
> s =
> ​ =
> s2
> ​ =
> 4
> 2
> E = z.
> ​ =
> ​n
> s
> 1,96.
> ​ =
> ​
> 225
> 2
> ​ ≅
> 15
> 3,92
> 0,26

## Mapa de headings

Lido pelo simulado-banco, banco-questoes e bloco-banco (coluna Ref. TEC = #id da questão).

| # | Heading | Ref. TEC | Como |
| --- | --- | --- | --- |
| 1 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #1810315288 | PDF de um tema |
| 3 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001730576 | página |
| 4 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001328337 | página |
| 6 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001270127 | página |
| 9 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001271038 | PDF de um tema |
| 10 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001243894 | PDF de um tema |
| 11 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4000971695 | PDF de um tema |
| 13 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001928519 | página |
| 14 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001635567 | página |
| 15 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001693701 | página |
| 16 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001809933 | página |
| 17 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001662864 | página |
| 18 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001684358 | página |
| 19 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001864581 | página |
| 20 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001635558 | página |
| 22 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001864596 | página |
| 24 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001693697 | página |
| 27 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001582514 | página |
| 28 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001864795 | página |
| 30 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001888788 | página |
| 31 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001371959 | página |
| 32 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001243874 | página |
| 36 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001080573 | PDF de um tema |
| 38 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001328535 | PDF de um tema |
| 39 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001080618 | PDF de um tema |
| 41 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001928518 | página |
| 42 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001635535 | página |
| 43 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001808637 | página |
| 44 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001809914 | página |
| 45 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001864593 | página |
| 46 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001622763 | página |
| 47 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001635707 | página |
| 48 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001809915 | página |
| 49 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001666468 | página |
| 50 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001635764 | página |
| 54 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001425849 | página |
| 55 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001301517 | página |
| 56 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001269964 | página |
| 57 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4000999659 | página |
| 59 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001270128 | página |
| 60 | [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] | #4001041608 | página |
