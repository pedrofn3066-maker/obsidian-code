---
tipo: caderno-estrategia
data: 2026-12-13
idCaderno: 903787071
caderno: "Estratégia RFB · 16. Regressão Linear Múltipla e Regr"
materia: Estatística
questoes: 10
banca: "FGV"
bancas: {"FGV": 10}
ano_min: 2014
ano_max: 2024
fiscal_pct: 10
fonte: "inbox/RFB/Estatistica/md/16. Regressão Linear Múltipla e Regr.md"
pontos: "[[Questoes/Cadernos/Estatística/Estratégia RFB - 16. Regressão Linear Múltipla e Regr]]"
---
# Caderno — Estratégia RFB · 16. Regressão Linear Múltipla e Regr

Questões FGV do PDF do curso (`inbox/RFB/Estatistica/md/16. Regressão Linear Múltipla e Regr.md`), gravadas por `PY/estrategia-caderno.py`. Não edite à mão: regerar sobrescreve. Gabarito do próprio PDF. O heading de cada questão está na tabela do fim (o /simulado e o /caderno só sorteiam as que estão nela; ⚠️ = depende de figura ou tem fórmula quebrada na extração, fora da tabela).

Questões: 10. No mapa de headings: 8.

## Regressão Linear Múltipla, Variáveis Dummy e Regressão Logística (8)

### Q1 · #4001582576 · FGV Analista Judiciário - Área Apoio Especializado - Especialidade Estatístico (TJ AP) 2024 · sem resposta

*Tribunal de Justiça do Estado do Amapá* · p. 21

Para testar a significância de um conjunto de parâmetros do modelo de regressão linear múltipla, deve-se utilizar o seguinte
teste estatístico:

- **A)** Friedman;
- **B)** Z da Normal;
- **C)** t de Student;
- **D)** F de Fisher-Snedecor; ✅
- **E)** Qui-Quadrado de Pearson.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Para testar a significância de um conjunto de parâmetros (ou seja, testar a significância global do modelo) no contexto
> de regressão linear múltipla, devemos utilizar o teste estatístico F de Fisher-Snedecor.
> R =
> 2
> ​
> SQ
> ​
> Totais
> SQ
> ​
> Modelo
> SQ
> ​ =
> Modelo
> 60.000
> SQ
> ​ =
> Erro
> 15.000
> SQ
> ​ =
> Total
> SQ
> ​ +
> Modelo
> SQ
> ​
> Erro
> SQ
> ​ =
> Total
> 60.000 + 15.000 = 75.000
> R =
> 2
> ​ =
> 75.000
> 60.000
> 0,8
> Questões Comentadas – FGV
> Regressão Múltipla
> 16. Regressão Linear Múltipla e Regressão Logística
>
> O teste F é usado para testar a significância conjunta de um conjunto de variáveis independentes no modelo de
> regressão linear múltipla. Ele compara a variabilidade explicada pelo modelo (variabilidade ajustada) com a
> variabilidade não explicada (variabilidade residual).
> Se a relação entre esses dois tipos de variabilidade for estatisticamente significativa, isso sugere que pelo menos uma
> das variáveis independentes tem um efeito significativo sobre a variável dependente.

### Q3 · #4001622792 · FGV Técnico de Nível Superior - Estatístico - Estatística (TJ MS) 2024 · sem resposta

*Tribunal de Justiça do Estado de Mato Grosso do Sul* · p. 23

Um pesquisador investiga a eficácia de três diferentes tratamentos para reduzir o colesterol no sangue. Ele
divide aleatoriamente os pacientes em três grupos. Após um mês, realiza exames em cada paciente e deseja determinar se
há diferença entre os tratamentos.
A estatística de teste que deve ser usada para avaliar se há diferença significativa entre os tratamentos é:

- **A)** teste ANOVA (análise de variância); ✅
- **B)** teste de Kruskal-Wallis;
- **C)** teste de Qui-Quadrado;
- **D)** teste t de Student;
- **E)** teste de Wilcoxon-Mann-Whitney.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Vamos analisar cada alternativa:
> Alternativa A: Correta. O teste ANOVA é usado para comparar as médias de três ou mais grupos para ver se pelo
> menos uma média é diferente das outras. Como o pesquisador está comparando três grupos, o teste ANOVA é
> apropriado.
> Alternativa B: Incorreta. O teste de Kruskal-Wallis é um teste não paramétrico usado para comparar três ou mais
> grupos independentes quando os pressupostos do ANOVA não são atendidos, especialmente quando os dados não
> são normalmente distribuídos.
> Alternativa C: Incorreta. O teste de Qui-Quadrado é usado para analisar associações entre variáveis categóricas, não
> para comparar médias de grupos.
> Alternativa D: Incorreta. O teste t de Student é usado para comparar as médias de dois grupos, não três ou mais.
> Alternativa E: Incorreta. O teste de Wilcoxon-Mann-Whitney é um teste não paramétrico usado para comparar duas
> amostras independentes, não três ou mais.

### Q4 · #4001377930 · FGV Analista Econômico Financeiro - Gestão Estatística (BANESTES) 2023 · sem resposta

*Banco do Estado do Espírito Santo* · p. 24

Ao adotar um modelo de Regressão Linear Múltipla para expressar matematicamente a forma como determinada
variável resposta depende de um conjunto de variáveis explicativas, constatou-se que a complexidade do modelo adotado era
alta demais, tendo em vista o número de observações disponíveis.
Neste caso, temos um fenômeno de

- **A)** multicolinearidade.
- **B)** sobreajuste (overfitting) ✅
- **C)** presença de observações discrepantes (outliers ou pontos de alavanca).
- **D)** não normalidade do erro aleatório.
- **E)** autocorrelação do erro aleatório.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Ocorrendo o fenômeno de sobreajuste (overfitting), o modelo estimado será capaz de explicar “perfeitamente” a
> variável de resposta. Isso ocorre, com frequência, em modelos muito complexos, isto é, quando muitas variáveis
> 16. Regressão Linear Múltipla e Regressão Logística
>
> explicativas são consideradas. A tendência é que modelos sobreajustados errem bastante para a previsão de dados
> futuros (não observados).

### Q5 · #4001377914 · FGV Analista Econômico Financeiro - Gestão Estatística (BANESTES) 2023 · sem resposta

*Banco do Estado do Espírito Santo* · p. 25

No contexto de Regressão Linear Múltipla, se o termo referente  ao erro aleatório segue uma distribuição de
probabilidade  específica, pode ser provado que os estimadores de máxima  verossimilhança dos coeficientes do modelo
coincidem com os respectivos estimadores de mínimos quadrados.
Assinale a opção que apresenta essa distribuição.

- **A)** Normal.
- **B)** Exponencial.
- **C)** Uniforme.
- **D)** Gama.
- **E)** Beta. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Assim como no caso da regressão linear simples, os estimadores de mínimos quadrados são lineares, não viesados e
> têm variância mínima na classe de estimadores lineares. Além disso, os estimadores de mínimos quadrados dos
> parâmetros do modelo de regressão linear múltipla são equivalentes aos estimadores de máxima verossimilhança, sob a
> suposição de normalidade dos erros. Logo, a distribuição de probabilidade do erro aleatório deveria ser a normal
> (letra A). A banca, entretanto, considerou erroneamente como gabarito a letra E.

### Q6 · #372195064 · FGV Estatístico (SEDUC AM) 2014 · sem resposta

*Secretaria de Estado de Educação do Amazonas* · p. 29

Em uma regressão linear múltipla, se a soma quadrática total, devido à regressão e devido ao erro são representadas
respectivamente por SQT, SQR e SQE, então o coeficiente de determinação pode ser calculado como

- **A)** SQE/SQT
- **B)** SQR/SQE
- **C)** 1 – SQR/SQE
- **D)** 1 – SQE/SQT ✅
- **E)** SQT/SQR

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> O coeficiente de determinação é dado por:
> Em que:
> , soma dos quadrados totais.
> , soma dos quadrados dos resíduos/erros;
> , soma dos quadrados do modelo de regressão.
> Logo, verificando a nomenclatura apresentada na questão, temos:
> O coeficiente de determinação,
> , geralmente aumenta quando é adicionada uma nova variável explicativa ao
> modelo de regressão. Nesse ponto, retomamos a ideia dos graus de liberdade da equação no modelo de regressão. O
> número de graus de liberdade ainda é
> . Portanto, no modelo de regressão temos que os graus de liberdade são
> iguais ao número de parâmetros estimados (p) menos 1:
> .
> 16.2 Variável Binária ou Variável Dummy
> As variáveis binárias são utilizadas para indicar a presença ou ausência de determinada
> característica, ou seja, para incorporar aspectos qualitativos ao modelo de regressão. Esses
> aspectos qualitativos normalmente aparecem na forma de uma informação binária, isto é, que
> assume apenas os valores 0 (zero) ou 1 (um). Uma variável binária é também chamada de
> variável dummy.
> Aspectos que podem ser representados por meio de informações binárias são, por exemplo:
> sexo (0 - homem; 1 - mulher); estações do ano (0 - inverno; 1 - verão); volume (0 - cheio; 1 -
> vazio); ocupação (0 - empregado; 1 - desempregado).
> As variáveis dummy podem ser usadas para representar mudanças no intercepto do modelo ou
> para estimar efeitos não lineares. Quando incluídas diretamente no modelo de regressão, como
> R =
> 2
> ​
> SQT
> SQM
> R =
> 2
> ​ =
> SQT
> SQT −SQR
> ​ −
> SQT
> SQT
> ​
> SQT
> SQR
> R =
> 2
> 1 −
> ​
> SQT
> SQR
> SQT
> SQR
> SQM
> R =
> 2
> ​ =
> SQT
> SQR
> 1 −
> ​
> SQT
> SQE
> R2
> n −1
> p −1
> Variável Binária ou Variável Dummy
> 16. Regressão Linear Múltipla e Regressão Logística
>
> ocorre nas questões apresentadas a seguir, objetivam estimar as diferenças de intercepto.
> Podem também ser usadas interagindo com outras variáveis explicativas, nesse caso objetivam
> indicar diferenças na inclinação da reta de regressão para diferentes grupos.

### Q8 · #4001582557 · FGV Analista Judiciário - Área Apoio Especializado - Especialidade Estatístico (TJ AP) 2024 · sem resposta

*Tribunal de Justiça do Estado do Amapá* · p. 73

Um departamento de recursos humanos está conduzindo um estudo sobre a probabilidade de os funcionários serem
promovidos. Foram coletados dados sobre o desempenho, nível educacional e anos de experiência de uma amostra de
funcionários. Ao realizar uma análise estatística, eles identificaram que a técnica mais apropriada para prever a probabilidade
de promoção é a Regressão Logística.

Nesse contexto, essa técnica é utilizada para:

- **A)** calcular a média de promoções nos últimos anos dentro da empresa;
- **B)** prever o salário dos funcionários com base em suas características pessoais;
- **C)** calcular a correlação entre variáveis como desempenho, educação e experiência;
- **D)** identificar funcionários mais antigos na empresa com chances elevadas de promoção;
- **E)** prever a probabilidade de promoção dos funcionários, considerando variáveis independentes. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Nesse contexto, a técnica de Regressão Logística é utilizada para prever a probabilidade de promoção dos
> funcionários, considerando variáveis independentes.
> A regressão logística é uma técnica estatística usada para modelar a relação entre uma variável dependente binária
> (como sim ou não, sucesso ou fracasso, promoção ou não promoção) e uma ou mais variáveis independentes (como
> desempenho, nível educacional, anos de experiência).
> Ela é especialmente útil quando a variável dependente é categórica. Portanto, é uma escolha adequada para prever a
> probabilidade de promoção dos funcionários com base em suas características pessoais, como desempenho, nível
> educacional e anos de experiência.
> chance
> α
> chance
> Questões Comentadas – FGV
> Regressão Logística
> 16. Regressão Linear Múltipla e Regressão Logística

### Q9 · #4001371968 · FGV Auditor do Estado - Economia (CGE SC) 2023 · sem resposta

*Controladoria-Geral do Estado de Santa Catarina* · p. 74

Considere o modelo de regressão estimado:
Wi = 0,5 + 0,1*Ei + 0,2*Di + ui,
em que Wi é o logaritmo neperiano do salário, Ei é o logaritmo neperiano dos anos de estudo e Di é uma variável binária
igual a 1 se homem e a 0 se mulher.
Considere que todas as estimativas são estatisticamente significativas a 1%.
A partir das estimativas acima, é possível concluir que, em média,

- **A)** para cada ano adicional de estudo, o salário cresce 10%.
- **B)** para cada aumento de 1% nos anos de estudo, o salário cresce 0,1%. ✅
- **C)** os homens ganham 0,2% a mais do que as mulheres.
- **D)** os homens ganham 20% a mais do que as mulheres.
- **E)** as mulheres ganham 0,1% a mais do que os homens para cada ano adicional de estudo.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Nessa questão, temos um modelo de regressão logística do tipo
> , em que tanto a variável resposta quanto a
> variável independente estão expressas em logaritmo neperiano. Sabendo disso, vamos transformar as variáveis
>  e
>  do modelo de regressão original nas variáveis
> , correspondente ao salário; e
> , relativa aos anos de estudo:
> Então, nosso modelo passa a ser:
> Quando  aumenta em
> , passamos a ter
> , e a razão, em relação a situação anterior, fica:
> Ou seja, para cada aumento de 1% nos anos de estudo (em
> ), o salário cresce 0,1%.
> Agora vamos analisar o efeito da binária
>  no salário. Comparando-se o que ocorre no salário dos homens (
> )
> com relação ao salário das mulheres (
> ).
> log −log
> W
> ​i
> E
> ​i
> y
> ​i
> x
> ​i
> W
> ​ =
> i
> 0,5 + 0,1E
> ​ +
> i
> 0,2D
> ​ +
> i
> u
> ​i
> ln y
> ​ =
> ( i)
> 0,5 + 0,1ln x
> ​ +
> (
> i)
> 0,2D
> ​ +
> i
> u
> ​i
> y
> ​ =
> i
> e 0,5+0,1ln x
> ​ +0,2D
> ​+u
> ​
> (
> (
> i)
> i
> i)
> y
> ​ =
> i
> e
> ×
> 0,5+0,2D
> ​+u
> ​
> (
> i
> i)
> x
> ​i0,1
> x
> 1%
> 1,01x
> ​ =
> e
> × x
> ​
> 0,5+0,2D
> ​+u
> ​
> (
> i
> i)
> i0,1
> e
> × 1,01x
> ​
> 0,5+0,2D
> ​+u
> ​
> (
> i
> i)
> (
> i)0,1
> ​ =
> x
> ​i0,1
> 1,01x
> ​
> (
> i)0,1
> (1,01)
> ≅
> 0,1
> 1,001
> x
> ​i
> D
> ​i
> D
> ​ =
> i
> 1
> D
> ​ =
> i
> 0
> 16. Regressão Linear Múltipla e Regressão Logística
>
> Logo, os homens ganham, em média,
>  a mais do que as mulheres.

### Q10 · #4001068080 · FGV Analista Judiciário - Área Apoio Especializado - Análise de Dados (TJDFT) 2022 · sem resposta

*Tribunal de Justiça do Distrito Federal e dos Territórios* · p. 75

A chance de um evento que ocorre com probabilidade p é definida como c = p/(1-p).
Quando queremos entender a associação de um fator com um evento de interesse, em geral computamos a razão de
chances, r = c₀/c₁, onde c₀ é a chance sem a exposição e c₁ é a chance com a exposição.
Suponha que um analista dispõe de um conjunto de dados binários Y = (Y₁,..., Yₙ), com Yᵢ tomando valores em {0, 1}
contendo o resultado de um teste de Covid-19 em n pacientes e que X = (X₁, ..., Xₙ) é um conjunto de covariáveis também
binárias que indicam se o indivíduo foi (Xᵢ = 1) ou não (Xᵢ = 0) a uma festa nos últimos dez dias.
O analista quer determinar se a variável X está significativamente associada com o resultado do teste, Y.
Para tanto, ajusta um modelo de regressão logística utilizando Y como variável resposta, um termo de intercepto e X como
covariável.
Ele obtém uma estimativa b0 para o intercepto, com erro padrão s0 e, para o coeficiente de X, uma estimativa b1 erro padrão
s1.
O intervalo de confiança de 90% para a razão de chances é:

- **A)** (exp(b1 - 1.64*s1), exp(b1 + 1.64*s1)); ✅
- **B)** (invlogit(b1-b0 - 1.64*(s0 + s1), invlogit(b1-b0 + 1.64*(s0 + s1)));
- **C)** (invlogit(b1 - 1.96*s1), invlogit(b1 + 1.96*s1));
- **D)** (invlogit(b1-b0 - 1.96*(s0 + s1), invlogit(b1-b0 + 1.96*(s0 + s1)));
- **E)** (exp(b1 - 1.96*s1), exp(b1 + 1.96*s1)).

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> O intervalo de confiança da chance de ocorrência do evento de interesse para cada parâmetro
>
> , ao nível de confiança de 95%, pode ser escrito da seguinte forma:
> ​ =
> e
> × x
> ​
> 0,5+0,2×0+u
> ​
> (
> i)
> i0,1
> e
> × x
> ​
> 0,5+0,2×1+u
> ​
> (
> i)
> i0,1
> ​ =
> e 0,5+u
> ​
> (
> i)
> e 0,5+0,2+u
> ​
> (
> i)
> e
> =
> 0,5+0,2+u
> ​ −0,5+u
> ​
> (
> i) (
> i)
> e(0,2)
> e
> −
> (0,2)
> 1 = 22%
> β
> ​j (j =
> 1,  2,  ⋯  ,  k)
> eβ
> ​±1, 64× s.e.(β
> ​)
> j
> [
> j ]
> 16. Regressão Linear Múltipla e Regressão Logística
>
> em que 1,64 é o
>  para q nível de confiança de 90% (nível de significância de 10%); e
>  é o erro padrão para a
> estimativa do parâmetro
> .
> z
> ​c
> s.e.(β
> ​)
> j
> β
> ​j
> 16. Regressão Linear Múltipla e Regressão Logística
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
> 16. Regressão Linear Múltipla e Regressão Logística

## (sem heading) (2)

### Q2 · #4001622790 · FGV Técnico de Nível Superior - Estatístico - Estatística (TJ MS) 2024 · sem resposta ⚠️ fórmula

*Tribunal de Justiça do Estado de Mato Grosso do Sul* · p. 22

Em um modelo de regressão linear múltipla, onde há uma  variável dependente Y e k variáveis independentes X, o
estimador não viesado para a variância do modelo com n observações é dado por:
Obs. O chapéu em
indica valor estimado e o traço em
indica a média.

- **A)** 
- **B)** 
- **C)** 
- **D)**  ✅
- **E)** 

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> 16. Regressão Linear Múltipla e Regressão Logística
>
> GABARITO: LETRA D.
> Em um modelo de regressão linear múltipla, onde há uma variável dependente
>  e
>  variáveis independentes
> , o
> estimador não viesado para a variância do modelo com 𝑛 observações é dado por:
> onde:
>  é o estimador não viesado da variância do modelo.
>  é o número de observações.
>  é o número de variáveis independentes.
>  é o valor observado da variável dependente.
>  é o valor predito da variável dependente.
>  são os resíduos ao quadrado, ou seja, os quadrados das diferenças entre os valores observados e os
> valores preditos da variável dependente.

### Q7 · #4001112405 · FGV Analista Censitário - Métodos Quantitativos (IBGE) 2017 · sem resposta ⚠️ fórmula

*Instituto Brasileiro de Geografia e Estatística* · p. 50

Com o objetivo de verificar qual seria a forma funcional mais  adequada a um modelo é feita uma transformação Box-
Cox, estimando-se repetidas vezes o seguinte modelo:
Onde
 e
 , sendo  e  os parâmetros que mudam a cada nova rodada de estimações.
As distribuições de  e  foram identificadas para os testes de hipóteses:
x
​,  x
​,… ,  x
​
1
2
n
​
X
=
(λ)
​
​
⎩
⎨
⎧
​ ,   (λ =0)
​
λ
x
−1
(λ)

log x,   (λ =0)
x > 0.
​
X
=
(λ)
​
{
​ ,   (λ =0)
x(λ)

log x,   (λ =0)
x
​
xλ
Y
=
∗
α + β × X +
∗
ε
Y
=
∗
​
λ
Y
−1
λ
Y
=
∗
X =
∗
​
δ
X −1
δ
λ
δ
λ
δ
H
​ :
0
λ = 0 vs H
​ :
a
λ = 1
16. Regressão Linear Múltipla e Regressão Logística

Em ambos os testes
 foi rejeitada.
Então a forma funcional mais adequada ao modelo inicial é:

- **A)** 
- **B)** 
- **C)**  ✅
- **D)** 
- **E)** 

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Conforme o enunciado a hipótese
>  foi rejeitada nos dois testes. Portanto, temos que
> e
> .
> Segundo a transformação de Box-Cox, quando o parâmetro é 0, devemos tirar o logaritmo da variável. Logo,
> Para a variável 𝑌, temos que 𝜆 = 1. Logo,
> Agora, vamos substituir essas expressões no modelo
> .
> H
> ​ :
> 0
> δ = 1 vs H
> ​ :
> a
> δ = 0
> H
> ​o
> Y = α +
> ∗
> β × X + ε
> ln Y = α +
> ∗
> β × X + ε
> Y = α +
> ∗
> β × ln X + ε
> ln Y = α +
> ∗
> β × ln X + ε
> Y = α +
> ∗
> β ×
> ​
> +
> (X
> 1 )
> ε
> Y = α +
> ∗
> β × ln X + ε
> H
> ​0
> λ = 1
> δ = 0
> X =
> ∗
> ln X
> Y
> =
> ∗
> ​ =
> λ
> Y
> ​ −1
> i
> λ
> Y −1
> Y
> =
> ∗
> α + β ∙X +
> ∗
> ε
> 16. Regressão Linear Múltipla e Regressão Logística
>
> Por fim, tomando
> , temos que:
> REGRESSÃO MÚLTIPLA
> - Propriedades
> Sobre a Regressão Múltipla, podemos afirmar que:
> I –
>  A média dos erros deve ser igual a zero.
> II –
>  A variância do erro deve ser constante. Essa propriedade é denominada
> de homocedasticia. Isto somente é possível se a variável ε tiver variância constante:
> III –
>  Essa propriedade garante que os erros cometidos pelo
> modelo são independentes, isto é, não se correlacionam.
> IV – Os erros têm distribuição normal: Outro importante pressuposto é de que não pode existir
> nenhuma relação linear entre as variáveis independentes. Se no modelo tivermos duas variáveis
> explicativas ou independentes proporcionais, ou seja, altamente correlacionadas, teremos um
> problema denominado de multicolinearidade.
> - Equação Matricial
> ​ =
> Y −1
> ​
> Y ∗
> α + β ∙
> ​+
> ln X
> ​
> X∗
> ε
> Y −1 = α + β ∙ln X + ε
> Y = 1 + α + β ∙ln X + ε
> α =
> ∗
> α + 1
> Y =
> ​+
> α∗
> ​
> 1 + α
> β ∙ln X + ε
> Y = α +
> ∗
> β ∙X +
> ∗
> ε
> Resumo da Aula
>  E ε
> ​ = 0 :
> ( i)
> Var ε
> ​ = σ :
> ( i)
> 2
> Corr ε
> ​,ε
> ​ = 0,  para i = j :
> ( i
> j)
> 
> 16. Regressão Linear Múltipla e Regressão Logística
>
> Pelo método dos mínimos quadrados ordinários (MQO), podemos demonstrar que o estimador
> de
>  é expresso por:
> Análise de Regressão Múltipla
> Na interpretação da regressão múltipla, buscamos identificar se existe alguma variável
> independente capaz de explicar o comportamento de uma outra variável dependente.
> A ANOVA testa a hipótese nula de que todos os valores de 𝛽 são iguais a 0 contra a
> hipótese alternativa de que pelo menos um 𝛽 não é zero:
> Se a hipótese nula é aceita, então não há relação linear entre 𝑌 (variável dependente) e
> qualquer uma das variáveis independentes.
> - Coeficiente de Determinação Ajustado
> O coeficiente de determinação da Regressão múltipla,
> , é expresso por:
> - Graus de Liberdade
> Para os graus de liberdade dos resíduos, temos:
> Em que:
> :
> :
> :
> - Coeficiente de Determinação
> […]

## Mapa de headings

Lido pelo simulado-banco, banco-questoes e bloco-banco (coluna Ref. TEC = #id da questão).

| # | Heading | Ref. TEC | Como |
| --- | --- | --- | --- |
| 1 | [[P1 - Estatística#Regressão Linear Múltipla, Variáveis Dummy e Regressão Logística]] | #4001582576 | página |
| 3 | [[P1 - Estatística#Regressão Linear Múltipla, Variáveis Dummy e Regressão Logística]] | #4001622792 | página |
| 4 | [[P1 - Estatística#Regressão Linear Múltipla, Variáveis Dummy e Regressão Logística]] | #4001377930 | página |
| 5 | [[P1 - Estatística#Regressão Linear Múltipla, Variáveis Dummy e Regressão Logística]] | #4001377914 | página |
| 6 | [[P1 - Estatística#Regressão Linear Múltipla, Variáveis Dummy e Regressão Logística]] | #372195064 | página |
| 8 | [[P1 - Estatística#Regressão Linear Múltipla, Variáveis Dummy e Regressão Logística]] | #4001582557 | página |
| 9 | [[P1 - Estatística#Regressão Linear Múltipla, Variáveis Dummy e Regressão Logística]] | #4001371968 | página |
| 10 | [[P1 - Estatística#Regressão Linear Múltipla, Variáveis Dummy e Regressão Logística]] | #4001068080 | página |
