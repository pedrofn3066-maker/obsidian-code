---
tipo: caderno-estrategia
data: 2026-12-13
idCaderno: 941478753
caderno: "Estratégia RFB · 17. Séries Temporais"
materia: Estatística
questoes: 14
banca: "FGV"
bancas: {"FGV": 14}
ano_min: 2016
ano_max: 2024
fiscal_pct: 21
fonte: "inbox/RFB/Estatistica/md/17. Séries Temporais.md"
pontos: "[[Questoes/Cadernos/Estatística/Estratégia RFB - 17. Séries Temporais]]"
---
# Caderno — Estratégia RFB · 17. Séries Temporais

Questões FGV do PDF do curso (`inbox/RFB/Estatistica/md/17. Séries Temporais.md`), gravadas por `PY/estrategia-caderno.py`. Não edite à mão: regerar sobrescreve. Gabarito do próprio PDF. O heading de cada questão está na tabela do fim (o /simulado e o /caderno só sorteiam as que estão nela; ⚠️ = depende de figura ou tem fórmula quebrada na extração, fora da tabela).

Questões: 14. No mapa de headings: 6.

## Séries Temporais (6)

### Q1 · #1675088643 · FGV Analista - Recursos Materiais e Logística (IBGE) 2016 · sem resposta

*Instituto Brasileiro de Geografia e Estatística* · p. 16

Os métodos estatísticos mais comuns para previsão de demandas, de acordo com o tamanho, a complexidade e o tipo de
demanda são: (1) média aritmética; (2) média móvel; (3) média ponderada exponencialmente; (4) regressão; e (5) modelos
econométricos. Entre essas variedades, o conceito mais preciso para a média móvel é:

- **A)** forma de média aritmética empregada para prever demandas sazonais;
- **B)** média que aplica dados empíricos, incorporando termos residuais diversos, não disponíveis na série histórica;
- **C)** média aritmética, calculada período a período, empregada, principalmente, para a projeção de demandas;
- **D)** medida de tendência central, obtida a partir de uma massa dispersa de dados;
- **E)** média aritmética, de uma série de dados, com a substituição, a cada período, do dado mais antigo pelo mais recente. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> A média móvel é um indicador que calcula a média de uma série de dados em um determinado período. Esse
> indicador é bastante utilizado para prever tendências de comportamento. A ideia do cálculo da média móvel é eliminar
> a observação mais antiga em detrimento de uma mais nova.
> Assim, temos que, quanto mais termos forem empregados no cálculo da média móvel, menos sensível será a média, e
> quanto menos termos forem empregados no cálculo, mais sensível será a média.
> 17.3 Tendência
> A tendência se refere ao movimento dos dados a longo prazo, para cima e para baixo. Há
> duas finalidades básicas ao isolar a tendência numa série temporal. Uma é identificar a
> tendência e usá-la, digamos, em previsões. A outra é remover a tendência, de modo a
> permitir o estudo das outras componentes da série.
> Os movimentos de tendência podem ofuscar outros componentes de uma série temporal.
> Os padrões sazonal e cíclico podem se tomar menos evidentes quando a tendência está
> presente. Em geral, estratégias a curto prazo dependem mais de fatores sazonais e cíclicos do
> que de uma tendência a longo prazo.
> Há dois métodos gerais para isolar a tendência. No primeiro, empregamos modelos de
> regressão para estimar a linha de tendência. No outro, usamos médias móveis para eliminar os
> outros componentes.
> Se substituirmos a variável independente
>  pelo tempo (
> ) e usarmos os
> correspondentes valores da série temporal como variável dependente, podemos aplicar os
> modelos de regressão à análise de dados de séries temporais.
> A tabela a seguir contém dados de uma série temporal para um período de 20 (vinte) anos.
> 
> Para assistir ao vídeo correspondente, acesse o LDI.
> Tendência
> Regressão Linear
> x
> t = 1,  2,  3,⋯,  n
>
> Reparem que o gráfico dessa série temporal sugere a existência de uma tendência linear:
> Vejamos como aplicar a técnica de regressão linear para obter a reta de tendência. Substituindo
> a escala ( ) da variável independente por uma escala de tempo
> , obtemos uma equação da
> forma:
> em que:
> ​
> Ano
> Toneladas
> Ano
> Toneladas
> 2001
> 12
> 2011
> 18
> 2002
> 14
> 2012
> 20
> 2003
> 13
> 2013
> 21
> 2004
> 12
> 2014
> 18
> 2005
> 14
> 2015
> 17
> 2006
> 16
> 2016
> 19
> 2007
> 17
> 2017
> 23
> 2008
> 18
> 2018
> 25
> 2009
> 15
> 2019
> 21
> 2010
> 16
> 2020
> 23
> ​
> x
> (t)
> Z
> ​ =
> t
> a + b × t
>
> : valor previsto da série temporal;
> : valor de
>  quando
> ;
> : coeficiente angular da reta; e
> : número de períodos.
> As equações para  e  são expressas pelas seguintes fórmulas:
> em que
>  é o número de observações.
> A tabela a seguir calcula os valores necessários nas fórmulas:
> ,
> ,
>  e
> .
> […]

### Q3 · #4000991075 · FGV Auditor Federal de Controle Externo - Área de Controle Externo (TCU) 2021 · sem resposta

*Tribunal de Contas da União* · p. 30

A demanda de um certo serviço público no mês t é modelada pela equação 20 + 3t + 2D(t) +εₜ, onde D(t) = 1, se t = 6, e 0,
caso contrário, e εₜ é um ruído com média zero e variância 4.
As previsões de demanda nos meses 6 e 12 são, respectivamente:

- **A)** 40 e 56; ✅
- **B)** 40 e 58;
- **C)** 42 e 58;
- **D)** 44 e 60;
- **E)** 56 e 40.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> O enunciado nos forneceu os valores da média e da variância do ruído: E(
> ) = 0 e Var(
> ) = 4. Além disso, foi
> informado que a demanda é modelada pela equação:
> X =
> ​ =
> 2
> 148 + 144
> 146
> ε
> ​t
> ε
> ​t
> D = 20 + 3t + 2D(t) + ε
> ​t
>
> Para t=6, temos que D(t) = 1:
> O valor esperado para a demanda quando t=6 é:
> Para t=12, temos que D(t) = 0:
> O valor esperado para a demanda quando t=12 é:
> 17.4 Suavização Exponencial
> A suavização exponencial é uma técnica que utiliza uma equação de médias móveis
> ponderadas exponencialmente para regularizar variações aleatórias em dados de séries
> temporais. A finalidade é a obtenção de uma imagem mais clara de padrões não aleatórios que
> possam estar presentes nos dados.
> De modo geral, ao empregarmos uma técnica de médias móveis, devemos considerar a
> quantidade de períodos a serem incluídos na média. Quanto maior o número de períodos,
> menos sensível será a média a cada novo dado; quanto menor o número de períodos, mais
> sensível será a média a novos dados.
> O grau de suavização depende da magnitude das flutuações aleatórias. Se tivermos muitas
> flutuações aleatórias, precisaremos de um elevado grau de regularização para reduzir o
> impacto delas; se tivermos poucas flutuações aleatórias, haverá menor necessidade de
> regularização.
> A equação de suavização exponencial é
> D  =  20  +  3.6  +  2.D(t)  +  ε
> ​t
> D  =  20  +  18  +  2.1  +  ε
> ​t
> D  =  20  +  18  +  2  +  ε
> ​t
> D  =  40  +  ε
> ​t
> E(D)  =  E(40  +  ε
> ​)  =
> t
> 40.
> D  =  20  +  3.12  +  2.0  +  ε
> ​t
> D  =  20  +  36  +  ε
> ​t
> D  =  56  +  ε
> ​t
> E(D)  =  E(56  +  ε
> ​)  =
> t
> 56.
> 
> Para assistir ao vídeo correspondente, acesse o LDI.
> Suavização Exponencial
>
> em que
>  é o valor exponencialmente suavizado e
>  é a constante de suavização,
> .
> Reparem que o efeito do fator de suavização é tomar uma percentagem da diferença entre
> a última média e o próximo dado individual e somá-la à última média para obter a nova
> média. Por exemplo, sendo 80 a última média, 100 a nova observação, e
> . A nova
> média se calcula como:
> Como cada média anterior é calculada exatamente da mesma maneira, todos as observações
> passadas estão incorporadas a
> . Com isso, a necessidade de armazenar dados históricos é
> reduzida, pois as únicas informações necessárias são o valor anterior, o novo valor e o fator de
> suavização.
> Quando os dados apresentam grandes variações, adotamos um fator de suavização,
> , pequeno.
> Inversamente, na presença de pequenas variações aleatórias, empregamos um valor maior para
> […]

### Q5 · #62133074 · FGV Técnico Superior Especializado - Estatística (DPE RJ) 2018 · sem resposta

*Defensoria Pública do Estado do Rio de Janeiro* · p. 64

Após uma análise sobre a série de tempo que reflete o volume de recursos envolvidos nos feitos em que a Defensoria Pública
atua, verificou-se a existência de um processo do tipo MA(2).
Adicionalmente, estimou-se essa equação que modela a série sendo dada por:
Onde
 é uma constante e um ruído branco,
 e
Daí pode-se concluir que:

- **A)** a média do processo é dada por
- **B)** a variância do processo é dada por Var
- **C)** se as raízes do polinômio estiverem fora do círculo unitário, o processo será estacionário
- **D)** a correlação entre e é igual a
- **E)** a correlação entre e é igual a ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Vamos analisar cada uma das alternativas:
> Alternativa A: Errada.
> Inicialmente, vamos calcular a média. Sabemos que
> . Assim,
> y
> ​ =
> t
> K + (0, 4 × ε
> ​) +
> t−2
> (0, 2 × ε
> ​) +
> t−1
> ε
> ​t
> K
> E(ε
> ​) =
> t
> 0
> E(ε
> ​) =
> t
> 2
> σ2
> ​
> (1 −0, 4 −0, 2)
> K
> (y
> ​) =
> t
> 0, 20σ2
> 0, 4D +
> 2
> 0, 2D + 1
> y
> ​t y
> ​
> t−2
> 0, 4 × σ2
> y
> ​t y
> ​
> t−1
> ​
> 30
> 7
> y
> ​t y
> ​
> t−1
> ​
> 30
> 7
> E ε
> ​ =
> ( t)
> E ε
> ​ =
> ( t−1)
> E ε
> ​ =
> ( t−2)
> 0
> y
> ​ =
> t
> k +  0,4ε
> ​ +
> t−2
> 0,2ε
> ​ +
> t−1
> ε
> ​t
> E y
> ​ =
> ( t)
> E k +  0,4ε
> ​ + 0,2ε
> ​ + ε
> ​
> (
> t−2
> t−1
> t)
>
> Alternativa B: Errada.
> Para a variância, temos que:
> Alternativa C: Errada.
> Para que um processo de médias móveis seja estacionário é necessário que o polinômio característico tenha raízes
> dentro do círculo unitário. No presente caso, o polinômio característico é gerado pela troca de variável
> .
> Utilizando a relação, temos:
> Colocando
>  em evidência, temos:
> Alternativa D: Errada.
> Em um processo de médias móveis da forma
> A função de correlação entre
>  e
>  é dada por:
> Substituindo os valores
>  e
> , temos:
> Alternativa E: Correta.
> A função de correlação entre
>  é dada por:
> E y
> ​ =
> ( t)
> E(k) +  0,4 × E ε
> ​ +
> ( t−2)
> 0,2 × E ε
> ​ +
> ( t−1)
> E a
> ​
> (
> t)
> E(y
> ​) =
> t
> k
> Var y
> ​ =
> ( t)
> Var k + 0,4ε
> ​ + 0,2ε
> ​ + ε
> ​
> (
> t−2
> t−1
> t)
> Var(y
> ​) =
> t
> Var(k) +  0,4 ×
> 2
> Var ε
> ​ +
> ( t−2)
> 0,2 ×
> 2
> Var ε
> ​ +
> ( t−1)
> Var ε
> ​
> ( t)
> Var(y
> ​) =
> t
> 0 + 0,16σ +
> 2
> 0,04σ +
> 2
> σ2
> Var(y ) =
> t
> 1,2σ2
> D a
> ​ =
> j
> t
> a
> ​
> t−j
> y
> ​ =
> t
> k + 0,4D a
> ​ +
> 2
> t
> 0,2Da
> ​ +
> t
> a
> ​t
> a
> ​t
> y
> ​ =
> t
> k +
> a
> ​
> polin mio caracter stico
> o^
> ıˊ
> (0,4D + 0,2D + 1
> 2
> )
> t
> Z
> ​ =
> t
> δ + θ
> ​ε
> ​ +
> 1 t−1
> θ
> ​ε
> ​ +
> 2 t−2
> ⋯+ ε
> ​t
> Z
> ​t
> Z
> ​
> t−2
> ρ
> ​ =
> 2
> −
> ​
> 1 + θ
> ​ + θ
> ​
> 1
> 2
> 2
> 2
> θ
> ​2
> θ
> ​ =
> 1
> 0,2
> θ
> ​ =
> 2
> 0,4
> ρ
> ​ =
> 2
> −
> ​
> 1 + 0,2 + 0,4
> 2
> 2
> 0,4
> ρ
> ​ =
> 2
> ​
> 1,2
> 0,4
> ρ
> ​ =
> 2
> ​3
> 1
> Z
> ​, Z
> ​
> t
> t−1
> ρ
> ​ =
> 1
> −
> ​
> 1 + θ
> ​ + θ
> ​
> 1
> 2
> 2
> 2
> θ
> ​ + θ
> ​θ
> ​
> 1
> 1 2
>
> Substituindo os valores
>  e
> , temos:
> O modelo ARMA é basicamente a mistura dos processos Autorregressivos AR(p) e Médias
> Móveis MA(q).
> O modelo ARMA(p,q) será estacionário se as raízes do polinômio
>  estiverem fora do
> círculo unitário.
> O modelo ARMA(p,q) será invertível se as raízes do polinômio
>  estiverem fora do
> círculo unitário.
> De maneira geral, para o modelo ARMA temos um caso análogo a estacionariedade do modelo
> AR e a invertibilidade do modelo MA.
> θ
> ​ =
> 1
> 0,2
> θ
> ​ =
> 2
> 0,4
> ρ
> ​ =
> 1
> −
> ​
> 1 + 0,2 + 0,4
> 2
> 2
> 0,2 + 0,2 × 0,4
> ρ
> ​ =
> 1
> ​
> 1,2
> 0,28
> ρ
> ​ =
> 1
> ​
> 120
> 28
> ρ
> ​ =
> 1
> ​
> 30
> 7
> Modelos Autorregressivos de Médias Móveis (ARMA)
> Z
> ​ =
> t
> δ + ϕ
> ​Z
> ​ +
> 1
> t−1
> ϕ
> ​Z
> ​ +
> 2
> t−2
> … + ϕ
> ​Z
> ​ +
> p
> t−p
> ε
> ​ −
> t
> θ
> ​ε
> ​ −
> 1 t−1
> θ
> ​ε
> ​ −
> 2 t−2
> … −θ
> ​ε
> ​
> q t−q
> Z
> ​ ×
> t
> […]

### Q12 · #4001067520 · FGV Analista Judiciário - Área Apoio Especializado - Estatística (TJDFT) 2022 · sem resposta

*Tribunal de Justiça do Distrito Federal e dos Territórios* · p. 99

Tabelas para consulta
Tabela da distribuição t-student
Tabela da distribuição Qui-quadrado
Tabela da distribuição Normal padrão

No contexto de Séries Temporais são impostas restrições de estacionariedade e invertibilidade para os modelos ARIMA(p, d,
q). Considerando a notação na forma de operador retardo (1-Φ₁B-⋯-ΦₚBᵖ)Zₜ=(1-θ₁B-...-θ₁Bᵠ )εₜ
sendo εₜ~N(0,σ²), o modelo, na forma de equação de diferenças, que está de acordo com as restrições é:

- **A)** Zₜ =0,5Zₜ ₋₁ +εₜ; ✅
- **B)** Zₜ =0,5Zₜ ₋₁ - 1,3εₜ - 0,4εₜ₋₂+εₜ;
- **C)** Zₜ=1,5Zₜ ₋₁+0,6Zₜ ₋₂+εₜ;
- **D)** Zₜ=1,5Zₜ ₋₁+εₜ;
- **E)** Zₜ=0,5Zₜ ₋₁ - 1,3εₜ₋₁ +εₜ.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Um processo
>  é estacionário somente se as raízes da equação característica estiverem fora do círculo unitário:
> Já um processo MA(q) é invertível somente se as raízes da sua equação característica estiverem fora do círculo
> unitário:
> Sabendo disso, analisaremos cada série:
> AR(p)
> 1 −ϕ
> ​z −
> 1
> … −ϕ
> ​z =
> p
> p
> 0   ⇒   ∣z∣> 1
> 1 + θ
> ​z +
> 1
> … + θ
> ​z =
> q
> p
> 0   ⇒   ∣z∣> 1
>
> a)
> Correta. A série representa um processo AR(1), cuja condição de estacionariedade pode ser verificada fazendo-se:
> Além disso, todo processo autoregressivo também é invertível.
> b)
> Incorreta. A série representa um processo ARMA(1,2), cuja condição de estacionariedade pode ser verificada fazendo-
> se:
> Portanto, o processo é estacionário. Já para a condição de invertibilidade, precisamos verificar:
> O processo não é invertível, pois uma das raízes é interna ao círculo unitário.
> c)
> Incorreta. A série representa um processo AR(2). A equação característica é:
> O processo não é estacionário, pois uma das raízes é interna ao círculo unitário.
> d)
> Incorreta. A série representa um modelo AR
> . Verificando-se a regra apresentada anteriormente, temos:
> Portanto, não é estacionário.
> e)
> Z
> ​ =
> t
> 0,5Z
> ​ +
> t−1
> ε
> ​t
> Z
> ​ −
> t
> 0,5Z
> ​
> t−1
> (1 −0,5B)Zt
> 1 −0,5z = 0   ⇒   z = 2 > 1
> Z
> ​ =
> t
> 0,5Z
> ​ −
> t−1
> 1,3ε
> ​ −
> t−1
> 0,4ε
> ​ +
> t−2
> ε
> ​t
> Z
> ​ −
> t
> 0,5Z
> ​
> t−1
> (1 −0,5B)Zt
> 1 −0,5z = 0   ⇒   z = 2 > 1
> −1,3z −0,4z +
> 2
> 1 = 0
> Δ = 1,69 + 1,6 = 3,29
> z =
> ​ =
> −0,8
> 1,3 ± 1,8
> ​
> {
> −3,87
> −0,625
> Z
> ​ =
> t
> 1,5Z
> ​ +
> t−1
> 0,6Z
> ​ +
> t−2
> ε
> ​t
> 1 −1,5z −0,6z =
> 2
> 0
> Δ = 2,25 + 2,4 = 4,65
> z =
> ​ =
> −1,2
> 1,5 ± 2,15
> ​
> { −3,04
> 0,54
> Z
> ​ =
> t
> 1,5Z
> ​ +
> t−1
> ε
> ​t
> (1)
> 1 −1,5z = 0 ⇒z = 0,66 < 1
> Z
> ​ =
> t
> 0,5Z
> ​ −
> t−1
> 1,3ε
> ​ +
> t−1
> ε
> ​t
>
> Incorreta. A série representa um modelo
> . A parte autorregressiva foi analisada anteriormente e já
> sabemos que o modelo é estacionário. Porém, não é invertível:

### Q13 · #4001012434 · FGV Analista de Pesquisa Energética - Economia de Energia (EPE) 2022 · sem resposta

*Empresa de Pesquisa Energética* · p. 102

Considere o seguinte modelo de séries temporais:
Yₜ=Xₜ+0,8Xₜ₋₁-0,3ₜ₋₂
no qual Xt  é o ruído branco.
A média e a variância desse modelo são respectivamente iguais a

- **A)** 0 e 0,64.
- **B)** 0 e 1,55
- **C)** 0 e 1,73. ✅
- **D)** 1,5 e 0,64.
- **E)** 1,5 e 1,55.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Como
> , temos
>  e
> . Sabendo disso, podemos calcular o valor esperado do
> processo:
> Calculando a variância, temos:
> ARMA(1,1)
> −1,3z + 1 = 0 ⇒z ≈0,77 < 1
> X
> ​ ∼
> t
> N(0,1)
> E[X
> ​] =
> t
> 0
> Var X
> ​ =
> [
> t]
> 1
> E[Y
> ​] =
> t
> E[X
> ​ +
> t
> 0,8X
> ​ −
> t−1
> 0,3X
> ​]
> t−2
> E Y
> ​ =
> [ t]
> E X
> ​ +
> [
> t]
> E 0,8X
> ​ −
> [
> t−1]
> E[0,3X
> ​]
> t−2
> E Y
> ​ =
> [ t]
> E X
> ​ +
> [
> t]
> 0,8 × E X
> ​ −
> [
> t−1]
> 0,3 × E[X
> ​]
> t−2
> E Y
> ​ =
> [ t]
> 0 + 0,8 × 0 −0,3 × 0 = 0
> Var[Y
> ​] =
> t
> Var[X
> ​ +
> t
> 0,8X
> ​ −
> t−1
> 0,3X
> ​]
> t−2
> Var Y
> ​ =
> [ t]
> Var X
> ​ +
> [
> t]
> Var 0,8X
> ​ +
> [
> t−1]
> Var −0,3X
> ​
> [
> t−2]
> Var Y
> ​ =
> [ t]
> Var X
> ​ +
> [
> t]
> 0,8 ×
> 2
> Var X
> ​ +
> [
> t−1]
> 0,3 ×
> 2
> Var[X
> ​]
> t−2

### Q14 · #1995763294 · FGV Analista Técnico - Estatística (MP BA) 2017 · sem resposta

*Ministério Público do Estado da Bahia* · p. 106

O comportamento da variável que reflete o nível de violência em determinado centro urbano parece ter uma dinâmica
própria, do ponto de vista estatístico, adaptada à seguinte estrutura modelar:
Yₜ=12+0,25.yₜ₋₁+εₜ onde yₜ  é o nível de violência em t e εₜ o erro aleatório com os pressupostos usuais.
Considerando os valores dos parâmetros estimados por MQO, conclui-se que:

- **A)** o nível da violência tende a subir com o passar do tempo;
- **B)** o nível da violência tende a reduzir com o passar do tempo;
- **C)** não se pode prever se a violência tende a crescer ou baixar por causa da presença do termo aleatório;
- **D)** o nível de violência tende a oscilar, mas permanecendo, em média, ao redor do valor 16; ✅
- **E)** a variância da medida do nível de violência tende a se reduzir com o passar do tempo.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Vamos analisar cada uma das alternativas:
> Alternativa A: Errada.
> Precisamos verificar se o processo autorregressivo de ordem 1, AR(1), dado na questão é estacionário. O operador
> autorregressivo estacionário é dado por:
> Agora, vamos resolver a equação
> :
> Como a raiz é maior do que 1, isto é, como a raiz está situada fora do círculo unitário, o processo é dito estacionário,
> portanto, tende a oscilar em torno de sua própria média.
> Alternativa B: Errada. Conforme visto no item anterior, a série é estacionária. Portanto, ela tende a oscilar em torno de
> sua média.
> Alternativa C: Errada. Uma vez determinado o modelo matemático, podemos analisar o comportamento da série
> temporal, determinando os prováveis valores que assumirão as variáveis aleatórias futuras. O horizonte de previsão está
> relacionado ao erro de previsão, que, por sua vez, está associado a cada componente de erro aleatório.
> Alternativa D: Correta. Como vimos, a série é estacionária, portanto, tende a oscilar em torno de sua média. Como
> esse valor médio se mantém constante ao longo do tempo, podemos fazer:
> A média do ruído branco é zero,
> . Além disso, como a média é constante, temos que
> . Assim,
> ϕ(B) = 1 −ϕ
> ​B
> 1
> ϕ(B) = 1 −0,25 × B
> ϕ(B) = 0
> 1 −0,25 × B = 0
> 0,25 × B = 1
> B =
> ​ =
> 0,25
> 1
> ​ =
> 25
> 100
> 4
> y
> ​ =
> t
> 12 +  0,25y
> ​ +
> t−1
> ε
> ​t
> E(y
> ​) =
> t
> E 12 +  0,25y
> ​ +  ε
> ​
> (
> t−1
> t)
> E(y
> ​) =
> t
> E(12) +  0,25 × E y
> ​ +
> ( t−1)
> E ε
> ​
> ( t)
> E ε
> ​ =
> ( t)
> 0
> E(y
> ​) =
> t
> E(y
> ​) =
> t−1
> μ
> μ = 12 + 0,25μ + 0
> μ −0,25μ = 12
> 0,75μ = 12
>
> Alternativa E: Errada. Tanto a variância como a média são constantes ao longo do tempo.
> μ =
> ​
> 0,75
> 12
> μ = 16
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

### Q2 · #4001335490 · FGV Analista Tributário da Receita Federal do Brasil (RFB) 2023 · sem resposta ⚠️ fórmula

*Receita Federal do Brasil* · p. 29

Considere a seguinte série temporal:
{130, 140, 135, 145, 141, 148, 144, X}.
Aplicando o método de previsão de médias móveis de dois pontos de dados, o valor para a projeção do oitavo item (X) será
=
x
​
12
​ +
​ +
​ + ⋯+
​
T 1
T 2
T 3
T 12
t = 1,  2,  3,  ⋯,  12
​ =
T t
70 + 4 × t
=
x
​
12
(70 + 4 × 1) + (70 + 4 × 2) + ⋯+ (70 + 4 × 12)
=
x
​
12
(70 × 12) + 4 × (1 + 2 + 3 + ⋯+ 12)
=
x
​
12
840 + 312
=
x
96
Questões Comentadas – FGV
Tendência

- **A)** 148.
- **B)** 146. ✅
- **C)** 122.
- **D)** 138.
- **E)** 141.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Para encontrarmos o valor de X aplicando o método de previsão de médias móveis de dois pontos de dados, basta
> calcularmos a média dos dois últimos valores da amostra:
> Portanto, a projeção do oitavo item (X) será 146.

### Q4 · #4001244220 · FGV Analista Judiciário - Área Administrativa - Estatístico (Poder Judiciário da União) 2022 · sem resposta ⚠️ fórmula

*Tribunal Regional do Trabalho do Maranhão (16ª Região)* · p. 46

Atenção: tabelas das distribuições Normal-padrão e t-Student encontram-se abaixo. Use-as, se precisar.
Distribuição t de Student
Z
​t
Z
​,Z
​,Z
​
t−1
t−2
t−3
β
​,β
​,β
1
2
3
β
​3
ϕ
​3
Z
​t
Z
​
t−3
Questões Comentadas – FGV
Funções de Autocovariância e Autocorrelação

Em relação a características das séries temporais, avalie se as afirmativas a seguir são falsas (F) ou verdadeiras (V):
I. A autocorrelação avalia o modo como uma observação, num dado instante, está relacionada com as observações passadas;
em particular, a autocorrelação de primeira ordem caracteriza séries nas quais uma observação está correlacionada com a
observação imediatamente anterior.
II. A tendência de uma série temporal é uma medida do padrão de crescimento (positivo ou negativo) da variável em um certo
período de tempo.
III. A sazonalidade mede se há padrões de comportamento que se repetem em épocas específicas.
IV. Dizemos que uma série temporal apresenta estacionariedade se a variável em estudo se comporta de modo aleatório ao
longo do tempo ao redor de uma média constante.
As afirmativas são respectivamente

- **A)** V, V, V e V. ✅
- **B)** V, V, F e F.
- **C)** F, F, V e V.
- **D)** V, F, V e V.
- **E)** V, V, V e F.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Vamos analisar cada uma das afirmativas:
>
> I. A autocorrelação avalia o modo como uma observação, num dado instante, está relacionada com as observações
> passadas; em particular, a autocorrelação de primeira ordem caracteriza séries nas quais uma observação está
> correlacionada com a observação imediatamente anterior.
> Correto. A função de autocorrelação mede a dependência linear entre os valores de uma série temporal com atraso
> (lag) igual a , ou seja, a autocorrelação avalia a relação de uma observação com outras observações passadas em um
> dado período. Quando falamos em autocorrelação de primeira ordem, estamos nos referindo às séries nas quais uma
> observação está correlacionada com a observação imediatamente anterior.
> II. A tendência de uma série temporal é uma medida do padrão de crescimento (positivo ou negativo) da variável em
> um certo período de tempo.
> Correto. A tendência diz respeito ao comportamento geral dos dados de aumentarem, diminuírem ou estagnarem por
> um longo período. A tendência pode ser linear ou não. Caso não seja linear, podemos escolher outro tipo de função
> (exponencial, logarítmica, quadrática) que melhor se adapte à representação gráfica da série temporal.
> III. A sazonalidade mede se há padrões de comportamento que se repetem em épocas específicas.
> Correto. As variações sazonais referem-se às mudanças que ocorrem devido às forças rítmicas que atuam de forma
> regular e periódica. Essas forças geralmente seguem um padrão semelhante ano após ano. Dessa forma, as variações
> sazonais são variações cíclicas a prazo relativamente curto (um ano ou menos). Então, a sazonalidade avalia se há
> padrões de comportamentos que se repetem em épocas específicas.
> IV. Dizemos que uma série temporal apresenta estacionariedade se a variável em estudo se comporta de modo
> aleatório ao longo do tempo ao redor de uma média constante.
> Correto. Uma série temporal é estacionária quando ela se desenvolve no tempo, de modo aleatório, ao redor de uma
> média constante, refletindo, assim, alguma forma de equilíbrio estável.
> Assim, temos que todas as afirmativas são verdadeiras.
> 17.8 Modelos ARIMA
> Os modelos autorregressivos integrados de médias móveis (ARIMA, do inglês autoregressive
> integrated moving average) podem ser ajustados aos dados de uma série temporal para que
> possamos entender melhor os dados dessa série ou para prever seus valores futuros. Os
> modelos ARIMA também são conhecidos como modelos de Box-Jenkins.
> […]

### Q6 · #4001670771 · FGV Inspetor - Perfil 1 - Mercado de Capitais (CVM) 2024 · sem resposta ⚠️ fórmula

*Comissão de Valores Mobiliários* · p. 83

Para a resolução da questão, pode ser necessário utilizar alguns dos resultados a seguir.
• Probabilidades aproximadas da Normal padrão (Z ~ N(0,1):
• Valores aproximados da função exponencial:
• Valores aproximados da função logaritmo natural:
Também podem ser úteis os trechos de tabelas das distribuições a seguir.
• Distribuição t de Student:
Modelo Autorregressivo de Médias Móveis de Ordem 1 - ARMA(1,1)
Z
​ =
t
0,9 × Z
​ +
t−1
ε
​ −
t
0,8 × ε
​
t−1
Z
​ =
t
−0,9 × Z
​ +
t−1
ε
​ −
t
0,8 × ε
​
t−1
Questões Comentadas – FGV
Modelos ARIMA

• Distribuição qui-quadrado:
• Distribuição qui-quadrado:
Seja o modelo de séries temporais MA(2): Yₜ = ℇₜ – kℇₜ ₋ ₁ + 0,5ℇₜ ₋ ₂, em que E(ℇₜ) = 0, V(ℇₜ) = 2 e corr(ℇₜ, ℇₜ ₋ ₛ) = 0, para
s = 1, 2, ... . O coeficiente k assume um valor que não é fornecido. Sabemos, porém, que a função de autocovariância teórica
desse modelo, avaliada no lag (defasagem) 1, assume um valor negativo igual a - 0,75.
Assim, o valor de k é:

- **A)** 0,15;
- **B)** 0,25; ✅
- **C)** 0,45;
- **D)** 0,65;
- **E)** 0,75.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Sabemos que a função de autocovariância teórica no lag 1 assume um valor negativo igual a -0,75.
> A função de autocovariância para um modelo MA(2) no lag 1 é dada por:
> onde
>  é a média de
> . Dado que
>  tem média zero, simplificamos para:
> Substituindo
>  e
> :
> Expandindo o produto e utilizando o fato de que
>  é um processo de ruído branco:
> Dado que
>  é ruído branco, todos os termos onde aparecem
>  e
>  multiplicados, com
> , têm valor esperado
> zero. Portanto, os únicos termos que permanecem são:
> Sabemos que
> , então:
> Portanto:
> Foi dado que a autocovariância no lag 1 é igual a -0,75:
> Resolvendo para :

### Q7 · #4001670818 · FGV Inspetor - Perfil 1 - Mercado de Capitais (CVM) 2024 · sem resposta ⚠️ fórmula

*Comissão de Valores Mobiliários* · p. 85

Para a resolução da questão, pode ser necessário utilizar alguns dos resultados a seguir.
• Probabilidades aproximadas da Normal padrão (Z ~ N(0,1):
γ(1) = E
Y
​ −μ
Y
​ −μ
,
[(
t
) (
t−1
)]
μ
Y
​t
Y
​t
γ(1) = E Y
​Y
​
[ t
t−1]
Y
​t
Y
​
t−1
γ(1) = E
ε
​ −kε
​ + 0,5ε
​
ε
​ −kε
​ + 0,5ε
​
[( t
t−1
t−2) ( t−1
t−2
t−3)]
ε
​t
γ(1) = E ε
​ε
​ −
[ t t−1]
kE ε
​ε
​ +
[ t t−2]
0,5E ε
​ε
​ −
[ t t−3]
kE ε
​ε
​ +
[ t−1 t−1]
k E ε
​ε
​ −
2
[ t−1 t−2]
0,5kE ε
​ε
​ +
[ t−1 t−3]
0,5E ε
​ε
​ −
[ t−2 t−1]
0,5kE ε
​ε
​ +
[ t−2 t−2]
0,25E ε
​ε
​
[ t−2 t−3]
ε
​t
ε
​t
ε
​
t−s
s  =0
γ(1) = −kE ε
​ −
[ t−1
2
]
0,5kE ε
​
[ t−2
2
]
V ε
​ =
( t)
2
E ε
​ =
[ t−1
2
]
E ε
​ =
[ t−2
2
]
2
γ(1) = −k ⋅2 −0,5 ⋅k ⋅2 = −3k
−3k = −0,75
k
k =
​ =
3
0,75
0,25.

• Valores aproximados da função exponencial:
• Valores aproximados da função logaritmo natural:
Também podem ser úteis os trechos de tabelas das distribuições a seguir.
• Distribuição t de Student:
• Distribuição qui-quadrado:

• Distribuição qui-quadrado:
Um assessor de investimentos tenta prever a rentabilidade mensal futura y de um ativo. Ele considera que y (em %) siga um
modelo AR(1): yₜ = Φ₀ + Φ₁ yₜ₋ ₁ + ℇₜ, em que E(ℇt) = 0 e corr(ℇₜ, ℇₜ ₋ ₛ) = 0, para s = 1, 2, ... . A estimativa obtida para Φ₀ foi
8.
A rentabilidade prevista pelo modelo, no longuíssimo prazo, é:

- **A)** 4%, se a estimativa de Φ₁ foi igual a -1;
- **B)** 5%, se a estimativa de Φ₁ foi igual a 0,6;
- **C)** 10%, se a estimativa de Φ₁ foi igual a 0,8;
- **D)** 16%, se a estimativa de Φ₁ foi igual a -0,5;
- **E)** 20%, se a estimativa de Φ₁ foi igual a 0,6. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Para resolver essa questão, precisamos determinar a rentabilidade prevista no longo prazo de um modelo
> autorregressivo AR(1). No modelo AR(1):
> a rentabilidade prevista no longo prazo,
> , ocorre quando
>  converge para uma constante (ou seja, não muda mais
> com o tempo). Nesse caso, podemos definir
> .
> Substituindo
>  e
>  por
>  na equação, temos:
> Para encontrar
> , resolvemos a equação para
> :
> Isolando
> :
> y
> ​ =
> t
> ϕ
> ​ +
> 0
> ϕ
> ​y
> ​ +
> 1 t−1
> ε
> ​,
> t
> μ
> y
> ​t
> y
> ​ =
> t
> y
> ​ =
> t−1
> μ
> y
> ​t
> y
> ​
> t−1
> μ
> μ = ϕ
> ​ +
> 0
> ϕ
> ​μ
> 1
> μ
> μ
> μ = ϕ
> ​ +
> 0
> ϕ
> ​μ
> 1
> μ
> μ −ϕ
> ​μ =
> 1
> ϕ
> ​0
>
> Sabemos que a estimativa de
>  é 8. Agora, vamos calcular
>  para cada valor de
>  fornecido nas opções:
> Alternativa A: Correta. 4%, se a estimativa de
>  foi igual a -1;
> Alternativa B: Incorreta. 5%, se a estimativa de
>  foi igual a 0,6;
> Alternativa C: Incorreta. 10%, se a estimativa de
>  foi igual a 0,8;
> Alternativa D: Incorreta. 16%, se a estimativa de
>  foi igual a -0,5;
> Alternativa E: Correta. 20%, se a estimativa de
>  foi igual a 0,6.
> Como vimos, portanto, a questão possui duas alternativas corretas. No entanto, a banca organizadora deu como
> gabarito preliminar a alternativa E.

### Q8 · #4001678029 · FGV Analista - Tecnologia da Informação - Ciências de Dados - Perfil 7 (CVM) 2024 · sem resposta ⚠️ fórmula

*Comissão de Valores Mobiliários* · p. 88

Para a resolução da questão, pode ser necessário utilizar alguns dos resultados a seguir.
• Probabilidades aproximadas da Normal padrão (Z ~ N(0,1):
• Valores aproximados da função exponencial:
μ 1 −ϕ
​ =
(
1)
ϕ
​0
μ =
​
1 −ϕ
​1
ϕ
​0
ϕ
​0
μ
ϕ
​1
ϕ
​1
μ =
​ =
1 −(−1)
8
​ =
2
8
4%
ϕ
​1
μ =
​ =
1 −(0,6)
8
​ =
0,4
8
20%
ϕ
​1
μ =
​ =
1 −(0,8)
8
​ =
0,2
8
40%
ϕ
​1
μ =
​ =
1 −(−0,5)
8
​ =
1,5
8
5,33%
ϕ
​1
μ =
​ =
1 −(0,6)
8
​ =
0,4
8
20%

• Valores aproximados da função logaritmo natural:
Também podem ser úteis os trechos de tabelas das distribuições a seguir.
• Distribuição t de Student:
• Distribuição qui-quadrado:
• Distribuição qui-quadrado:
Um analista financeiro tenta prever a rentabilidade anual futura de um ativo, em termos reais. Ele considera que a
rentabilidade real (em %) siga, ao longo dos anos, um modelo AR(1): yₜ = Φ₀ + Φ₁ yₜ₋₁ + ℇₜ, em que t é o ano, E(ℇₜ) = 0 e
corr(ℇₜ, ℇₜ₋ₛ) = 0, para s = 1, 2, ... . Sabe-se que a rentabilidade real prevista pelo modelo para o longuíssimo prazo foi de 4%
ao ano. Se a estimativa obtida para o parâmetro Φ₁ foi 0,8, a estimativa do parâmetro Φ₀ foi:

- **A)** 0,2;
- **B)** 0,4;
- **C)** 0,5;
- **D)** 0,6;
- **E)** 0,8. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> A equação do modelo AR(1) é:
> No longo prazo, a rentabilidade esperada
>  converge para um valor constante μ. Substituímos
>  por
> :
> Rearranjamos para resolver
> :
> Dado que a rentabilidade real prevista pelo modelo para o longo prazo é de 4% ao ano (
> ) e que
> ,
> substituímos esses valores na equação:
> Multiplicamos ambos os lados da equação por 0,2:
> Portanto, a estimativa correta do parâmetro
>  é 0,8.

### Q9 · #4001371967 · FGV Auditor do Estado - Economia (CGE SC) 2023 · sem resposta ⚠️ fórmula

*Controladoria-Geral do Estado de Santa Catarina* · p. 90

Considere o modelo de séries temporais
y
​ =
t
ϕ
​ +
0
ϕ
​y
​ +
1 t−1
ϵ
​t
y
​t
y
​t
μ
μ = ϕ
​ +
0
ϕ
​μ
1
μ
μ −ϕ
​μ =
1
ϕ
​0
μ 1 −ϕ
​ =
(
1)
ϕ
​0
μ =
​
1 −ϕ
​1
ϕ
​0
μ =  4
ϕ
​ =
1
0,8
4 =
​
1 −0,8
ϕ
​0
4 =
​
0,2
ϕ
​0
ϕ
​ =
0
4 × 0,2
ϕ
​ =
0
0,8
ϕ
​0

yₜ = bₜ + yₜ₋₁ + uₜ.
em que t é uma tendência temporal, b é o parâmetro do modelo, e uₜ é um ruído branco que segue distribuição N(0, σ² ) e
apresenta autocovariância nula.
Considere y0 = 0.
Logo, a média e a variância de yₜ serão iguais, respectivamente, a

- **A)** bt e tσ². ✅
- **B)** bt e σ².
- **C)** bt e 0.
- **D)** 0 e σ².
- **E)** 0 e tσ².

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Essa questão deveria ter sido anulada, pois, no formato proposto, com a tendência no formato
> , não apresenta
> resposta correta. A partir daqui, portanto, vamos considerar que a série temporal em questão é
> ,
> cujo componente de tendência é uma constante . Assim, vamos começar expandindo a série temporal:
> Unindo todos os termos em uma única expressão, temos:
> Sabemos que
> , pois
> , e que
> , então, calculando o valor médio, temos:
> bt
> y
> ​ =
> t
> b + y
> ​ +
> t−1
> u
> ​t
> b
> y
> ​ =
> t
> b + y
> ​ +
> t−1
> u
> ​t
> y
> ​ =
> t−1
> b + y
> ​ +
> t−2
> u
> ​
> t−1
> y
> ​ =
> t−2
> b + y
> ​ +
> t−3
> u
> ​
> t−2
> ⋮
> y
> ​ =
> t−(t−1)
> b + y
> ​ +
> t−t
> u
> ​ ⇒
> t−(t−1)
> y
> ​ =
> 1
> b + y
> ​ +
> 0
> u
> ​1
> y
> ​ =
> t
> b + b + y
> ​ + u
> ​ +
> (
> t−2
> t−1)
> u
> ​t
> y
> ​ =
> t
> b + b + b + y
> ​ + u
> ​ + u
> ​ +
> (
> (
> t−3
> t−2)
> t−1)
> u
> ​t
> y
> ​ =
> t
> ​b +
> ∑i=0
> t−1
> y
> ​ +
> 0
> ​u
> ​
> ∑i=0
> t−1
> t−i
> E y
> ​ =
> [ 0]
> 0
> y
> ​ =
> 0
> 0
> E u
> ​ =
> [ t]
> 0
> E y
> ​ =
> [ t]
> E
> ​b +
> [∑i=0
> t−1 ]
> E y
> ​ +
> [ 0]
> E
> ​u
> ​
> [∑i=0
> t−1
> t−i]
> E y
> ​ =
> [ t]
> bt + 0 + 0
> E y
> ​ =
> [ t]
> bt
>
> Sabemos que
> , pois
> , e que
> , então, calculando a variância, temos:

### Q10 · #4001067332 · FGV Analista Judiciário - Área Apoio Especializado - Estatística (TJDFT) 2022 · sem resposta ⚠️ fórmula

*Tribunal de Justiça do Distrito Federal e dos Territórios* · p. 92

Tabelas para consulta
Tabela da distribuição t-student
Tabela da distribuição Qui-quadrado
Var y
​ =
[ 0]
0
y
​ =
0
0
Var u
​ =
[ t]
σ2
Var y
​ =
[ t]
Var
​b +
[∑i=0
t−1 ]
Var y
​ +
[ 0]
Var
​u
​
[∑i=0
t−1
t−i]
Var y
​ =
[ t]
0 + 0 + tσ2
Var y
​ =
[ t]
tσ2

Tabela da distribuição Normal padrão
Sejam os modelos ARIMA(2,0,0) a seguir.
I. zₜ=0,4zₜ₋₁+0,8zₜ₋₂+εₜ
II. zₜ=0,8zₜ₋₁-0,4zₜ₋₂+εₜ
III. zₜ=-0,4zₜ₋₁+0,8zₜ₋₂+εₜ
Sendo (ε₁,ε₂, ..., εₜ ) variáveis aleatórias independentes e identicamente distribuídas, iid, com média zero e variância constante,
ou seja, os , formam uma sequência de ruídos brancos.
A condição de estacionariedade é satisfeita somente no(s) modelo(s):

- **A)** I;
- **B)** II; ✅
- **C)** III;
- **D)** I e II;
- **E)** I e III.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Os modelos em questão são autorregressivos do tipo AR(2), os quais podem ser representados por:
> Um processo
>  é estacionário somente se as raízes da equação característica estiverem fora do círculo unitário:
> Vamos analisar cada modelo:
> I.
> A equação característica é:
> O processo não é estacionário, pois uma das raízes é interna ao círculo unitário.
> II.
>  (Estacionário)
> A equação característica é:
> O processo é estacionário, pois as duas raízes estão fora do círculo unitário.
> III.
>  (Não estacionário)
> A equação característica é:
> Z
> ​ =
> t
> ϕ
> ​Z
> ​ +
> 1
> t−1
> ϕ
> ​Z
> ​ +
> 2
> t−2
> ε
> ​t
> AR(2)
> 1 −ϕ
> ​z −
> 1
> ϕ
> ​z =
> 1
> 2
> 0   ⇒   ∣z∣> 1
> z
> ​ =
> t
> 0,4z
> ​ +
> t−1
> 0,8z
> ​ +
> t−2
> ε
> ​t
> 1 −0,4z −0,8z =
> 2
> 0
> Δ = 0,16 + 3,2 = 3,36
> z =
> ​ =
> −1,6
> 0,4 ± 1,833
> ​
> { −1,395
> 0,895
> z
> ​ =
> t
> 0,8z
> ​ −
> t−1
> 0,4z
> ​ +
> t−2
> ε
> ​t
> 1 −0,8z + 0,4z =
> 2
> 0
> Δ = 0,64 −1,6 = −0,96
> z =
> ​ =
> 0,8
> 0,8 ± 0,98i
> ​
> { 1 + 1,11i
> 1 −1,11i
> z
> ​ =
> t
> −0,4z
> ​ +
> t−1
> 0,8z
> ​ +
> t−2
> ε
> ​t
>
> O processo não é estacionário, pois uma das raízes é interna ao círculo unitário.

### Q11 · #4001067349 · FGV Analista Judiciário - Área Apoio Especializado - Estatística (TJDFT) 2022 · sem resposta ⚠️ figura/fórmula

*Tribunal de Justiça do Distrito Federal e dos Territórios* · p. 95

Tabelas para consulta
Tabela da distribuição t-student
Tabela da distribuição Qui-quadrado
1 + 0,4z −0,8z =
2
0
Δ = 0,16 + 3,2 = 3,36
z =
​ =
−1,6
−0,4 ± 1,833
​
{ −0,895
1,395

Tabela da distribuição Normal padrão
O gráfico a seguir representa uma série temporal.

Com a finalidade de identificar o modelo, devem ser observadas a função de autocorrelação (FAC) e a função de
autocorrelação parcial (FACP) da série com uma diferença que está ilustrada nos gráficos a seguir.
Função de Autocorrelação (FAC)
Função de Autocorrelação Parcial (FACP)

Seja a notação de modelo tipo ARIMA (p, d, q), sendo p, a ordem da parte autorregressiva; d, o grau da diferenciação; e q, a
ordem da parte de médias móveis.
O modelo que melhor representa a série temporal é:

- **A)** ARIMA(0,0,1);
- **B)** ARIMA(0,1,1);
- **C)** ARIMA(1,0,1);
- **D)** ARIMA(1,1,0); ✅
- **E)** ARIMA(1,1,1).

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Ao analisarmos o primeiro gráfico, percebemos que a série em questão não é estacionária, sendo necessária uma
> integração de ordem 1. É, portanto, uma série temporal que se torna estacionária com a primeira diferença, logo, d=1.
> A partir do segundo gráfico, conseguimos verificar que a função de autocorrelação apresenta decaimento exponencial
> e, com base no terceiro, verificamos que a função de autocorrelação parcial é truncada na primeira defasagem, vez
> que para as demais defasagens os valores são muito próximos de zero.
> Isso ocorre quando a série temporal é do tipo autorregressiva. Quando a função de autocorrelação parcial trunca a
> partir da defasagem , temos um indicativo de que o processo é do tipo
> . Portanto, na presente questão, temos
> .
> Por fim, o modelo não indica a presença de médias móveis, vez que, se fosse o caso, os gráficos apresentariam o
> comportamento inverso. Assim, considerando a notação ARIMA(p, d, q), temos um modelo do tipo ARIMA(1,1,0).
> p
> AR(p)
> p = 1

## Mapa de headings

Lido pelo simulado-banco, banco-questoes e bloco-banco (coluna Ref. TEC = #id da questão).

| # | Heading | Ref. TEC | Como |
| --- | --- | --- | --- |
| 1 | [[P1 - Estatística#Séries Temporais]] | #1675088643 | página |
| 3 | [[P1 - Estatística#Séries Temporais]] | #4000991075 | página |
| 5 | [[P1 - Estatística#Séries Temporais]] | #62133074 | página |
| 12 | [[P1 - Estatística#Séries Temporais]] | #4001067520 | página |
| 13 | [[P1 - Estatística#Séries Temporais]] | #4001012434 | página |
| 14 | [[P1 - Estatística#Séries Temporais]] | #1995763294 | página |
