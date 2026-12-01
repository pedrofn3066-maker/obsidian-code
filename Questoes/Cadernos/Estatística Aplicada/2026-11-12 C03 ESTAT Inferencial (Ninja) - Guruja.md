---
tipo: caderno-tec
data: 2026-11-12
idCaderno: 108560398
caderno: "C03. ESTAT Inferencial (Ninja) - Guruja"
materia: Estatística Aplicada
questoes: 18
banca: "CEBRASPE"
bancas: {"CEBRASPE": 7, "FCC": 6, "FGV": 5}
ano_min: 2018
ano_max: 2026
fiscal_pct: 56
pontos: "[[Questoes/Pontos/2026-11-12 C03 ESTAT Inferencial (Ninja) - Guruja]]"
---
# Caderno — C03. ESTAT Inferencial (Ninja) - Guruja (12/11/2026)

Texto do TEC, gravado por `PY/tec-caderno-nota.py` para a `/absorver-caderno` montar itens combinados. Não edite à mão: regerar sobrescreve. O ponto cobrado de cada questão fica na nota de [[Questoes/Pontos/2026-11-12 C03 ESTAT Inferencial (Ninja) - Guruja|pontos]].

Status: sem resposta 18. Bancas: CEBRASPE (CESPE) 7, FCC 6, FGV 5.

## Conceitos Iniciais e Cálculo das Estimativas dos Parâmetros (Regressão Linear Simples) (3)

### Q9 · #3547159 · CEBRASPE (CESPE) Perito Criminal Federal 2025 · sem resposta

Em um modelo de regressão linear simples, foi observado que y =2 + 2x + \epsilon, em que y representa a variável dependente, cujo desvio padrão amostral é igual a 6, e x denota a variável regressora, cuja média e desvio padrão amostrais são, respectivamente, iguais a 5 e 2,4. O termo \epsilon representa o erro aleatório com média zero e variância 4.

A partir das informações apresentadas na situação hipotética precedente, considerando que esse modelo foi obtido pelo método de mínimos quadrados ordinários, julgue o seguinte item.

Considerando que os coeficientes do modelo são estimativas obtidas pelo método de mínimos quadrados ordinários, a variância de y é igual a 4.

- **A)** Certo
- **B)** Errado

Gabarito: sem gabarito confiável

> [!quote]- Comentário do TEC
> Dado o modelo y = 2+2x+ \epsilon, quando falamos em variância da variável dependente y podemos estar nos referindo a duas coisas:
>
> - a variância "incondicional" trata x como variável aleatória:
>
> Var(y) = Var(2+2x+\epsilon) = 2^2Var(x) + Var(\epsilon)
>
> - a variância condicional, em que x é dado como um vetor de observações, e portanto constante:
>
> Var(y|x) = Var(2+2x+\epsilon|x) = Var(\epsilon)
>
> No primeiro caso, como Var(x) = 2,4^2 = 5,76 e Var(\epsilon) = 4, então:
>
> Var(y) = 4 \times 5,76 + 4 = 27,04
>
> E no segundo caso Var(y|x) = Var(\epsilon) = 4.
>
> Uma vez que a assertiva não menciona tratar-se de variância condicionada em x, devemos seguir o primeiro cenário. No entanto, em muitas questões fica implícito que a variância de y já se refere à variância condicional de y | x. Penso que haja margem para anulação.
>
> **Gabarito preliminar**: **ERRADO**.

### Q10 · #3495402 · CEBRASPE (CESPE) Estatístico (PF) 2025 · sem resposta

No que diz respeito à análise de regressão linear, julgue o item que se seguem.

Os resíduos (a diferença entre o valor observado e o valor previsto pelo modelo) devem ser dependentes uns dos outros, com variância constante (ou homoscedasticidade), para que se estimem bons parâmetros do modelo.

- **A)** Certo
- **B)** Errado ✅

Gabarito: **B**

> [!quote]- Comentário do TEC
> **Gabarito**: **ERRADO**.
>
> A assertiva está errada, mas não pelo motivo que parece.
>
> Primeiro é importante diferenciarmos **erro** de **resíduo**:
>
> - o **erro** é o termo aleatório não observado; é a diferença entre as observações da variável dependente a uma função desconhecida que a relaciona à variável independente;
>
> - o **resíduo** é a diferença entre o valor observado e o valor previsto pelo modelo.
>
> Conhecida esta distinção, vamos avaliar os pontos chaves abordados na questão:
>
> **Os resíduos devem ser dependentes uns dos outros**?
>
> **CERTO**. O método de mínimos quadrados sempre entregará soma residual igual a zero:
>
> \displaystyle \sum_{i=1}^n (y_i - \hat{y_i}) = 0
>
> E essa restrição linear só é possível se os resíduos forem não independentes. É uma decorrência matemática da forma como o modelo é construído.
>
> **Os erros devem ser dependentes uns dos outros?**
>
> **ERRADO**. Uma das pressuposições do modelo é independência dos erros. Os termos de erro são variáveis aleatórias independentes e identicamente distribuídas,
>
> **Os resíduos devem ter variância constante?**
>
> **ERRADO**. A suposição de homocedasticidade diz respeito aos erros, que são as variáveis aleatórias.
>
> **Os erros devem ter variância constante?**
>
> **CERTO**. Conforme comentado acima, a variância constante diz respeito aos termos de erro.
>
> Portanto, a assertiva não erra ao sugerir dependência dos resíduos, mas sim ao sugerir homocedasticidade residual.

### Q11 · #2346645 · FGV Analista Tributário da Receita Federal do Brasil 2023 · sem resposta

Uma reta de regressão linear simples foi obtida a partir do modelo

Y=\alpha X+\beta + e

pelo método de mínimos quadrados usual e mostrou as seguintes estimativas dos coeficientes: a = 3,4 e b = 0,5; além disso, obteve-se um coeficiente de correlação amostral igual a 0,9.

Com base nesses dados, avalie se as afirmativas a seguir estão **corretas**.

**I**. A porcentagem da variação total dos dados que é explicada pela regressão é menor do que 60%.
**II**. A reta de regressão obtida ajusta bem o modelo.
**III**. O intercepto \alpha = 3,4 mostra que a valor grandes de x correspondem valores grandes de y.

Está correto o que se afirma em

- **A)** **I**, apenas.
- **B)** **II**, apenas. ✅
- **C)** **I e III**, apenas.
- **D)** ** II e III**, apenas.
- **E)** **I e II**, apenas.

Gabarito: **B**

> [!quote]- Comentário do TEC
> Uma reta de regressão linear simples foi obtida a partir do modelo
>
> Y=\alpha X+\beta + e
>
> pelo método de mínimos quadrados usual e mostrou as seguintes estimativas dos coeficientes: a = 3,4 e b = 0,5; além disso, obteve-se um coeficiente de correlação amostral igual a 0,9.
>
> Com base nesses dados, avalie se as afirmativas a seguir estão **corretas**.
>
> **I**. A porcentagem da variação total dos dados que é explicada pela regressão é ~~menor~~ do que 60%. **(INCORRETO)**
>
> A porcentagem da variação total dos dados explicada pela regressão é o **coeficiente de determinação** do modelo (r²), o qual é o quadrado do coeficiente de correlação. Como este foi dado como **0,9**, tem-se que
>
> r^2 = (0,9)^2 = 0,81 = 81\%
>
> A porcentagem em questão em questão é **maior** do que 60%.
>
> **II**. A reta de regressão obtida ajusta bem o modelo. **(CORRETO)**
>
> Entendo que possa haver divergência quanto ao ponto a partir do qual se considera que o modelo está "bem" explicado pela reta regressora, mas, sem complicar muito, o coeficiente de determinação (que no caso é 81%) se traduz justamente na **qualidade** do ajuste, e, como ele varia de 0 a 1, os 81% obtidos estão relativamente próximos do máximo, o que nos permite dizer que a reta ajusta **bem** o modelo.
>
> Vale notar que esse não seria o caso se não estivéssemos lidando com o modelo mais simples de todos, que é o modelo de regressão linear simples. Na regressão múltipla o R² já passa a ser menos preciso, tendendo a aumentar conforme se adicionam variáveis explicativas no modelo. E no contexto das séries temporais é frequente que sejam obtidos valores bem altos para esse coeficiente, o que não se traduz, por si só, numa boa qualidade do ajuste.
>
> **III**. O ~~intercepto~~ \alpha = 3,4 mostra que a valor grandes de x correspondem valores grandes de y. **(INCORRETO)**
>
> O intercepto é o termo independente no modelo, que no caso em questão é \beta = 0,5.
>
> **Gabarito**: **alternativa B**.

## Conceitos Básicos, Componentes das Séries Temporais e Suavização Exponencial (3)

### Q14 · #3975959 · FCC Auditor Fiscal da Receita Estadual (SEFAZ GO) 2026 · sem resposta

Face a validação de modelos que preveem arrecadação mensal de ICMS para planejamento orçamentário, com risco de uso indevido de informação futura e necessidade de estimar desempenho sob condições operacionais reais, o critério de avaliação que atende ao requisito apresentado é a

- **A)** maximização do R^2 ajustado calculado sobre a série histórica disponível.
- **B)** comparação visual dos gráficos de previsto em contrapartida ao observado como critério decisório principal.
- **C)** seleção do modelo com menor número de parâmetros, com foco na simplicidade estrutural.
- **D)** utilização de validação fora da amostra com particionamento temporal que preserva a ordem cronológica (ex.: rolling origin). ✅
- **E)** minimização do erro médio no conjunto de treino para evitar instabilidade em dados recentes.

Gabarito: **D**

> [!quote]- Comentário do TEC
> **a) maximização do R^2 ajustado calculado sobre a série histórica disponível.**
>
> **ERRADO**. O R^2 ajustado mede a qualidade do ajuste do modelo, e sua maximização estará apenas significando um ótimo ajuste dentro da amostra observada, mas não a capacidade preditiva futura.
>
> **b) comparação visual dos gráficos de previsto em contrapartida ao observado como critério decisório principal.**
>
> **ERRADO**. A inspeção gráfica raramente será um critério decisório principal, mas sim complementar à análise, ou ainda com caráter sugestivo para a aplicação de testes e técnicas estatísticas rigorosas. Assim, a comparação entre os valores previstos e observados na série não deverá ser o critério principal de decisão.
>
> **c) seleção do modelo com menor número de parâmetros, com foco na simplicidade estrutural.**
>
> **ERRADO**. A simplicidade do modelo não garante melhor desempenho preditivo. Não raras vezes a complexidade estrutural se apresenta como um "mal necessário" para uma boa capacidade preditiva.
>
> **d) utilização de validação fora da amostra com particionamento temporal que preserva a ordem cronológica (ex.: rolling origin).**
>
> **CERTO**. Diante da previsão de arrecadação mensal de ICMS, os dados apresentam **ordem temporal**. Então a validação deverá reproduzir a situação real, na qual o modelo é treinado exclusivamente com informações passadas, mas avaliado em períodos futuros.
>
> O método rolling origin serve exatamente para esse propósito, definindo janelas temporais móveis para a previsão dos valores posteriores.
>
> Por exemplo, treinamos o modelo com as arrecadações de janeiro a junho, e o usamos para testar o valor de julho, confrontando o valor predito pelo modelo e o valor observado deste mês.
>
> Depois avançamos a janela temporal, treinando fevereiro a julho (ou janeiro a julho, dependendo do modelo desejado), e testamos agosto.
>
> Esse procedimento respeita todos os critérios enunciados: preserva a ordem cronológica dos dados, evita o uso indevido de informações futuras, avalia o modelo fora da amostra (out-sample), e aproxima-se das condições operacionais reais.
>
> **e) minimização do erro médio no conjunto de treino para evitar instabilidade em dados recentes.**
>
> **ERRADO**. A minimização do erro poderá favorecer o sobreajuste do modelo. Como o modelo é construído com base na série histórica observada, isso poderá comprometer o desempenho preditivo dos dados futuros.
>
> https://cran.r-project.org/web/packages/greybox/vignettes/ro.html. Acesso em 22/07/2026.
>
> **Gabarito**: **LETRA D**.

### Q15 · #3407049 · FCC Analista Governamental (SEAD PI) 2024 · sem resposta

A análise de séries temporais compreende a produção e compreensão de informações estatísticas de dados organizados cronologicamente, como as vendas mensais de uma loja, os registros semanais de uma epidemia, a taxa trimestral de inflação etc. A componente de uma série temporal que corresponde a oscilações periódicas nos dados com intervalos regulares de tempo é a

- **A)** tendência linear.
- **B)** sazonalidade. ✅
- **C)** regressão linear.
- **D)** variação cíclica.
- **E)** tendência não linear.

Gabarito: **B**

> [!quote]- Comentário do TEC
> **Gabarito**: **LETRA B**.
>
> Vamos buscar a alternativa que traz **a componente de uma série temporal que corresponde a oscilações periódicas nos dados com intervalos regulares de tempo**.
>
> **a) tendência linear.**
>
> **ERRADO**. A tendência linear é um tipo de padrão de crescimento ou decrescimento consistente ao longo do tempo, e não uma oscilação periódica.
>
> O gráfico abaixo exemplifica série com tendência crescente:
>
> [imagem: https://cdn.tecconcursos.com.br/figuras/512c3492-17e6-46b0-b7a0-477569a7ae64]
>
> **b) sazonalidade.**
>
> **CERTO**. Nosso gabarito. A sazonalidade corresponde a aquelas oscilações periódicas mencionadas, as quais ocorrem regularmente.
>
> [imagem: https://cdn.tecconcursos.com.br/figuras/3bece81d-0b7f-4cfb-b3b6-65569aeced92]
>
> **c) regressão linear. **
>
> **ERRADO**. A regressão linear é um método estatístico utilizado para se ajustar um conjunto de dados a uma reta.
>
> **d) variação cíclica. **
>
> **ERRADO**. Termo de epidemiologia que descreve variações regulares e periódicas no comportamento de alguns índices, como incidência e prevalência, mortalidade ou letalidade.
>
> **e) tendência não linear.**
>
> **ERRADO**. Tendência não linear pode se referir a outros tipos de tendência, em que o comportamento dos dados segue outro tipo de função, como exponencial, polinomial etc.

### Q16 · #619053 · CEBRASPE (CESPE) Oficial Técnico de Inteligência (ABIN) 2018 · sem resposta

A respeito de séries temporais, julgue o item seguinte.

A série temporal {xt; t = 0, 1, 2, ...} expressa por xt = xt-1 + et, em que et é um termo de variação com média zero e variância constante, é denominada ruído branco.

- **A)** Certo
- **B)** Errado ✅

Gabarito: **B**

> [!quote]- Comentário do TEC
> **A série temporal {xt; t = 0, 1, 2, ...} expressa por xt = xt-1 + et, em que et é um termo de variação com média zero e variância constante, é denominada ruído branco.**
>
> **Gabarito: ****ERRADO.**
>
> **Justificativa:** A série temporal apresentada é denotada um processo estocástico com memória**, onde cada valor de x_t​ depende do valor anterior somado a um erro aleatório. Tal processo é conhecido como um caminhada aleatória (random walk).
>
> Por outro lado, uma série \{e_t\} é chamada de ruído branco se:
>
> - E(e_t) = 0
>
> - Var(e_t) = \sigma^2 (constante)
>
> - {Cov}(e_t, e_s) = 0 para t\neq s.
>
> Ou seja, o ruído branco não tem memória, enquanto a série x_t = x_{t-1} + e_t​ tem dependência temporal.

## Teste de Hipóteses: Introdução (Nível de Significância, Erros Tipo I e II, Poder do Teste) (2)

### Q3 · #3863451 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Uma Secretaria da Fazenda utiliza um sistema analítico para identificar subdeclaração de receitas. O sistema funciona testando a conformidade dos dados de um contribuinte contra um padrão esperado (Hipótese Nula). O analista de TI, ao configurar os parâmetros do teste, interpretar os resultados para decidir se uma auditoria presencial será aberta e fundamentar a fiscalização tecnicamente deve considerar que

- **A)** a estatística descritiva (média e desvio padrão) torna os testes de hipóteses e o p-valor desnecessários, pois qualquer valor fora de dois desvios padrão deve ser considerado fraude comprovada, sem necessidade de inferência probabilística.
- **B)** o Erro Tipo I e o Erro Tipo II são falhas exclusivas do algoritmo de inteligência artificial e não podem ser controlados ou minimizados pelo analista através do ajuste do nível de significância (alfa) do teste.
- **C)** a hipótese alternativa (H1) seja formulada como a situação de irregularidade, enquanto a hipótese nula (H0) deve expressar a fraude; nesse cenário, o Erro Tipo I ocorre quando o sistema falha em detectar uma irregularidade real.
- **D)** o p-valor representa a probabilidade exata de o contribuinte ser inocente; portanto, ao encontrar um p-valor elevado, o sistema deve automaticamente gerar um alerta de fraude para evitar a ocorrência do Erro Tipo II.
- **E)** a hipótese nula (H0) é a afirmação de "não irregularidade" a ser testada; o p-valor mede quão compatíveis os dados observados são com essa hipótese, sendo que o Erro Tipo I ocorre ao acusar indevidamente um contribuinte (rejeitar H0 verdadeira) e o Erro Tipo II ocorre ao liberar um fraudador (não rejeitar H0 falsa). ✅

Gabarito: **E**

> [!quote]- Comentário do TEC
> **a) a estatística descritiva (média e desvio padrão) torna os testes de hipóteses e o p-valor desnecessários, pois qualquer valor fora de dois desvios padrão deve ser considerado fraude comprovada, sem necessidade de inferência probabilística.**
>
> **ERRADO**. Simplesmente não existe essa regra de que valores fora de dois desvios padrão (da média) devem ser considerados suficientes para uma prova definitiva contra determinada hipótese. Ainda que valores muito extremos sejam observados — mais do que dois, três, quatro desvios padrão —, ainda assim existe a possibilidade de que a hipótese nula seja verdadeira, sendo a amostra observada apenas improvável. Os testes de hipóteses servem justamente para chegarmos a alguma conclusão aliada a um nível de confiança, nunca definitiva.
>
> **b) o Erro Tipo I e o Erro Tipo II são falhas exclusivas do algoritmo de inteligência artificial e não podem ser controlados ou minimizados pelo analista através do ajuste do nível de significância (alfa) do teste.**
>
> **ERRADO**. Estes erros não são falhas do algoritmo, mas sim consequências de decisões dos testes de hipóteses: o primeiro acontece quando rejeitamos uma hipótese nula verdadeira, e o segundo quando não rejeitamos uma hipótese nula falsa. Eles são representados pelas letras gregas \alpha e \beta, respectivamente, e podem ser controlados pelo ajuste do nível de significância.
>
> **c) a hipótese alternativa (H1) seja formulada como a situação de irregularidade, enquanto a hipótese nula (H0) deve expressar a fraude; nesse cenário, o Erro Tipo I ocorre quando o sistema falha em detectar uma irregularidade real.**
>
> **ERRADO**. A hipótese alternativa é aquela que vai na direção oposta da hipótese nula. Como esta é o padrão esperado dos dados do contribuinte, então H1 será a irregularidade. Desta forma, o erro do tipo I acontece quando o sistema detecta uma irregularidade que não existe. Se o sistema não detecta uma irregularidade real o erro é do tipo II.
>
> **d) o p-valor representa a probabilidade exata de o contribuinte ser inocente; portanto, ao encontrar um p-valor elevado, o sistema deve automaticamente gerar um alerta de fraude para evitar a ocorrência do Erro Tipo II.**
>
> **ERRADO**. O p-valor é a probabilidade de obtermos uma amostra tão ou mais extrema do que aquela que foi observada, sob a hipótese nula verdadeira. Se o p-valor é elevado, isso significa que aqueles dados observados são bastante prováveis de serem obtidos caso H0 seja verdadeira (ausência de irregularidade). Portanto, nesse caso o sistema **não** deve gerar um alerta de fraude.
>
> **e) a hipótese nula (H0) é a afirmação de "não irregularidade" a ser testada; o p-valor mede quão compatíveis os dados observados são com essa hipótese, sendo que o Erro Tipo I ocorre ao acusar indevidamente um contribuinte (rejeitar H0 verdadeira) e o Erro Tipo II ocorre ao liberar um fraudador (não rejeitar H0 falsa).**
>
> **CERTO**. Este item sintetiza o que foi explicado nos itens anteriores:
>
> - **H0** é a situação padrão: não irregularidade;
>
> - **p-valor** é a compatibilidade dos dados observados com a hipótese nula: quão prováveis eles ocorrem sob H0 verdadeira;
>
> - **Erro Tipo I **é rejeitar a hipótese nula verdadeira: acusar indevidamente um contribuinte;
>
> - **Erro Tipo II **é não rejeitar a hipótese nula falsa: liberar um fraudados.
>
> **Gabarito**: **LETRA E**.

### Q4 · #866950 · FCC Auditor Fiscal de Tributos Municipais (Pref Manaus) 2019 · sem resposta

De um estudo, obtiveram-se informações de uma amostra aleatória extraída de uma população. Em um teste de hipóteses, foram formuladas as hipóteses H 0 (hipótese nula) e H1 (hipótese alternativa) para analisar um parâmetro da população com base nos dados da amostra. O nível de significância deste teste corresponde à probabilidade de

- **A)** não rejeitar H 0, dado que H 0 é falsa.
- **B)** rejeitar H 0, dado que H 0 é falsa.
- **C)** rejeitar H 0, dado que H 0 é verdadeira.
- **D)** não rejeitar H 0, independente de H 0 ser falsa ou verdadeira.
- **E)** rejeitar H 0, independente de H 0 ser falsa ou verdadeira.

Gabarito: sem gabarito confiável

> [!quote]- Comentário do TEC
> Em um teste de hipóteses há dois tipos de erro:
>
> - Erro de tipo 1: rejeitar H0, dado que é verdadeira. Sua probabilidade é indicada por \alpha, e é chamada de nível de significância.
>
> - Erro de tipo 2: aceitar H0, dado que é falsa. Sua probabilidade é indicada por \beta
>
> A questão se refere ao nível de significância, qual seja, à probabilidade de rejeitar H0, dado que é verdadeira.
>
> Bem, se estamos rejeitando H0, já podemos eliminar todas as alternativas que dizem o contrário.
>
> **a) ** ~~não rejeitar H0~~, dado que H0 é falsa.
>
> **b) ** rejeitar H0, dado que H0 é falsa.
>
> **c) ** rejeitar H0, dado que H0 é verdadeira.
>
> **d) ** ~~não rejeitar H0,~~ independente de H0 ser falsa ou verdadeira.
>
> **e) ** rejeitar H0, independente de H0 ser falsa ou verdadeira.
>
> Na letra B estamos rejeitando H0 quando ela é falsa. Oras, mas isso simplesmente não corresponde a nenhum tipo de erro. Na verdade, se rejeitamos algo que é mesmo falso, estamos é acertando, e não errando. Eliminamos a letra B.
>
> A letra C está perfeita, correspondendo à definição vista no início do comentário. **Resposta: C**.
>
> A letra E fala em rejeitar H0, independentemente de ela ser V ou F. Isso está errado, pois há sim dependência. Se não, vejamos:
>
> - caso H0 seja V, aí sim estamos cometendo o erro de tipo 1
>
> - caso H0 seja F, não cometemos erro algum em rejeitá-la.
>
> Então há sim dependência de H0 ser V ou F. Portanto, errada a letra E.

## Teste de Hipóteses para a Média (2)

### Q5 · #3362741 · FCC Auditor Municipal de Controle Interno (CGM SP) 2025 · sem resposta

Deseja-se saber se a nota média dos alunos (\mu) em Matemática de um colégio municipal é superior a 5 ao nível de significância de 5%. Supondo que a população formada pelas respectivas notas seja normalmente distribuída com variância desconhecida, extraiu-se uma amostra aleatória de tamanho 16, com reposição, obtendo uma nota média amostral igual a 6,08 e um desvio padrão Igual a 1,2. Foram formuladas as hipóteses H0: \mu = 5 (hipótese nula) e H1: \mu > 5 (hipótese alternativa) considerando os resultados apresentados pela amostra. Utililzando o teste t (distribuição de Student) encontra-se o valor da estatística tc (t calculado) para comparação com o valor t da tabela da distribuição t de Student. A razão entre tc e o número de graus de liberdade do teste é Igual a

- **A)** 0,360
- **B)** 0,240 ✅
- **C)** 0,225
- **D)** 0,270
- **E)** 0,250

Gabarito: **B**

> [!quote]- Comentário do TEC
> Sob a suposição de normalidade dos dados, variância populacional desconhecida e tamanho amostral reduzido (n < 30), adota-se a **estatística t de Student** no teste de hipótese da média populacional. A estatística do teste é:
>
> t_c = \dfrac{\bar x - \mu_0}{s/\sqrt{n}}, onde:
>
> - \bar x = 6,08: média amostral
>
> - \mu_0 = 5: média populacional de referência nas hipóteses
>
> - s = 1,2 : desvio padrão amostral
>
> - n = 16: tamanho amostral
>
> Utilizando esses dados, vamos calcular a estatística:
>
> t_c = \dfrac{6,08 - 5}{1,2/\sqrt{16}} = \dfrac{1,08}{1,2/4} = \dfrac{1,08}{0,3} = 3,6
>
> Por fim, a estatística distribui-se consoante a distribuição t de Student com n - 1 graus de liberdade. Sendo assim, a razão entre t_c e o número de graus de liberdade é:
>
> \dfrac{t_c}{n-1} = \dfrac{3,6}{16-1} = \color{#3498db}{0,24}
>
> **Gabarito**: **LETRA B**.
>
> As demais alternativas estão **ERRADAS**.

### Q6 · #2295827 · FGV Auditor do Estado (CGE SC) 2023 · sem resposta

Considere uma variável aleatória populacional X com distribuição Normal(μ,σ2), cujos parâmetros são desconhecidos.

Um pesquisador coletou uma amostra aleatória de 100 observações com o objetivo de testar as seguintes hipóteses:

Hipótese nula: μ = 200.
Hipótese alternativa: μ ≠ 200.

Na amostra coletada, obteve-se uma média igual a 203 e uma variância (baseada no estimador não viesado usual) igual a 100. O pesquisador considerou o nível de significância de 5% para esse teste, e que os valores críticos correspondentes são −2,06 e 2,06.

A esse respeito, assinale a afirmativa **incorreta**.

- **A)** A probabilidade de Erro do Tipo I é igual a 5%.
- **B)** A estatística de teste apropriada será igual a 3.
- **C)** A hipótese nula é rejeitada.
- **D)** O p-valor é maior do que 5%. ✅
- **E)** O Intervalo de confiança de 95% para μ é dado por [203 ± 2,06].

Gabarito: **D**

> [!quote]- Comentário do TEC
> **Gabarito: Letra D**.
>
> Vamos buscar a alternativa incorreta.
>
> **a) ** **A probabilidade de Erro do Tipo I é igual a 5%.**
>
> **Correto**. A probabilidade de se cometer um erro do tipo I é justamente o nível de **significância**, o qual foi definido em \alpha = 5\%.
>
> **b) ** **A estatística de teste apropriada será igual a 3.**
>
> **Correto**. A estatística do nosso teste terá esta forma:
>
> Z = \dfrac{\bar x - \mu_0}{s/\sqrt n}
>
> Os **dados** fornecidos são estes:
>
> - \bar x=203: média amostral
>
> - \mu_0 = 200: valor referência da hipótese nula
>
> - s = \sqrt{100} = 10: desvio padrão amostral
>
> - n= 100: tamanho amostral
>
> Substituindo os valores:
>
> = \dfrac{203 - 200}{10/\sqrt{100}} = 3
>
> Portanto, a estatística do teste é igual a 3.
>
> **c) A hipótese nula é rejeitada.**
>
> **Correto**. Observe que os valores críticos fornecidos são -2,06 e 2,06. Como calculamos a estatística teste em **3**, que é **superior** a 2,06, estaremos fora da região de aceitação da hipótese nula. Assim, ao nível de significância de 5% teremos evidências de que a média hipotética é **diferente** de 200, já que média observada (203) seria muito rara de ser verificada sob a hipótese nula verdadeira.
>
> Abaixo mostramos a distribuição da média sob a hipótese nula verdadeira, e a média amostral de 203 pertencente à **região crítica **do teste:
>
> [imagem: https://cdn.tecconcursos.com.br/figuras/48de65b1-69a7-4025-8657-7245990e0c64]
>
> **d) ** **O p-valor é ~~maior~~ do que 5%.**
>
> **Incorreto**. Lembre-se de que o p-valor é a probabilidade de se obter uma amostra tão extrema quanto a que foi observada sob a hipótese nula verdadeira. Como H0 foi rejeitada a 5%, isso significa que o p-valor precisa ser **inferior** a esse nível de significância. Em outras palavras: a probabilidade de se realizar um mesmo procedimento amostral e obter um valor para a média amostral tão ou mais extremo que **203** é inferior a 5%.
>
> **e) O Intervalo de confiança de 95% para μ é dado por [203 ± 2,06].**
>
> **Correto**. Como o tamanho amostral é consideravelmente grande (n > 30), usamos a estatística Z para cálculo do intervalo de confiança, ainda que **desconhecida** a variância populacional:
>
> IC = \bar x \pm z_{\alpha/2} \cdot \dfrac{s}{\sqrt n}
>
> Os níveis tabelados bilaterais a 95% de confiança de fato são são -1,96 e 1,96. No entanto, é o enunciado que nos informa os valores críticos de -2,06 e 2,06. Então é estes que devemos usar, respeitando ao comando da questão:
>
> IC = 203 \pm 2,06 \cdot \dfrac{10}{\sqrt{100}}
>
> IC = 203 \pm 2,06 \cdot 1
>
> = [203 \pm 2,06]
>
> Portanto, o intervalo de confiança está correto.

## Covariância; Matriz de Variâncias e Covariâncias. Variância da Soma e da Diferença (1)

### Q1 · #3875260 · CEBRASPE (CESPE) Agente Fazendário Estadual (SEFAZ PR) 2026 · sem resposta

Se U e V forem variáveis aleatórias que sigam distribuições normais padrão, de tal forma que o desvio-padrão da soma U + V seja igual a 1,5, então o valor esperado do produto U \times V será igual a

- **A)** −0,25.
- **B)** −0,125.
- **C)** 0,125. ✅
- **D)** 0,25.
- **E)** 0,5.

Gabarito: **C**

> [!quote]- Comentário do TEC
> Como U e V são **normais padrão**, então ambas têm média 0 e variância 1.
>
> Sabemos que a **variância da soma** é a soma das variâncias mais o dobro da covariância:
>
> Var(U+V) = Var(U) + Var(V) +2Cov(U,V)
>
> Como o desvio padrão da soma é 1,5, então a variância da soma é 1{,}5^2 = 2{,}25. Substituindo os valores:
>
> 2{,}25 = 1 + 1 + 2Cov(U,V)
>
> 2Cov(U,V) = 0{,}25
>
> Cov(U,V) = 0{,}125
>
> E usando agora definição da covariância:
>
> Cov(U,V) = E(UV) - E(U)E(V)
>
> 0{,}125 = E(UV) - 0 \cdot0
>
> E(UV) = \color{#3498db}{0{,}125}
>
> Portanto, o valor esperado do produto U\times V é igual a **0,125**.
>
> **Gabarito**: **LETRA C**.
>
> As demais alternativas estão **ERRADAS**.

## Correlação Linear entre Variáveis Aleatórias (1)

### Q2 · #3238407 · CEBRASPE (CESPE) Gestor de Apoio às Atividades Policiais Civis (PC DF) 2025 · sem resposta

Considerando duas variáveis, X e Y, cujas variâncias da diferença e da soma entre elas sejam, respectivamente, Var(X − Y) = 7 e Var(X + Y) = 5, julgue o item a seguir.

A correlação linear entre X e Y é negativa.

- **A)** Certo ✅
- **B)** Errado

Gabarito: **A**

> [!quote]- Comentário do TEC
> **Gabarito**: **CERTO**.
>
> A variância da soma é a soma das variâncias mais o dobro da covariância.
>
> A variância da diferença é a soma das variâncias menos o dobro da covariância.
>
> Var(X+Y) = Var(X) + Var(Y) + 2Cov(X,Y)
>
> Var(X-Y) = Var(X) + Var(Y) - 2Cov(X,Y)
>
> Substituindo Var(X-Y) = 7 e Var(X+Y) = 5:
>
> \begin{cases} 5 = Var(X) +Var(Y)+2Cov(X,Y) \\ 7 = Var(X) + Var(Y)-2Cov(X,Y)\end{cases}
>
> Subtraindo a segunda equação da primeira, vem:
>
> -2 = 4Cov(X,Y)
>
> Cov(X,Y) = -0,5
>
> Agora, a correlação linear é:
>
> corr(X,Y) = \dfrac{Cov(X,Y)}{\sqrt{Var(X)}\sqrt{Var(Y)}}
>
> E como a nossa covariância é negativa, também a correlação linear será negativa, já que o denominador é necessariamente positivo.

## P-valor (1)

### Q7 · #3258746 · FGV Auditor de Controle Externo (TCE RR) 2025 · sem resposta

Com relação às afirmativas a seguir sobre inferência estatística, avalie as afirmativas a seguir e assinale (V) para a afirmativa e (F) para a falsa.

( ) O p-valor indica a probabilidade de que a hipótese nula seja verdadeira, com base nos dados observados.

( ) O teste de hipótese presume que a negação da hipótese nula é verdadeira, cria um modelo para isso e testa se o efeito observado é plausível dentro de um intervalo de confiança.

( ) Em um teste de hipótese, se a hipótese alternativa contém o símbolo maior que (“>”), então tem-se um teste unilateral à esquerda.

As afirmativas são, respectivamente,

- **A)** F – V – F.
- **B)** F – F – V.
- **C)** V – V – V.
- **D)** V – F – F.
- **E)** F – F – F.

Gabarito: sem gabarito confiável

> [!quote]- Comentário do TEC
> **(F) O p-valor indica a probabilidade de que ~~a hipótese nula seja verdadeira~~, com base nos dados observados.**
>
> ** **
>
> O p-valor é a probabilidade de que seja calculada uma estatística tão ou mais extrema do que aquela que foi observada sob a hipótese nula verdadeira. Corresponde à área da curva mais extrema do que a estatística teste, no sentido da hipótese alternativa.
>
> **(F) O teste de hipótese presume que a ~~negação~~ da hipótese nula é verdadeira, cria um modelo para isso e testa se o efeito observado é plausível dentro de um intervalo de confiança.**
>
> O teste de hipótese presume que a hipótese nula é verdadeira. Por outro lado, a hipótese alternativa é aquilo que se "desconfia" que possa ser verdadeiro. O objetivo é confrontar a amostra com essas hipóteses, verificando se existe evidência estatística que suporta ou não a hipótese nula.
>
> ** **
>
> **(F) Em um teste de hipótese, se a hipótese alternativa contém o símbolo maior que (“>”), então tem-se um teste unilateral à ~~esquerda~~.**
>
> A classificação quanto à direção de um teste de hipóteses é feita com base na desigualdade expressa pela hipótese alternativa:
>
> - ≠ : bilateral
>
> - > ou ≥ : unilateral à direita
>
> - < ou ≤ : unilateral à esquerda

## Teste de Hipóteses para Proporções Usando a Distribuição Normal (1)

### Q8 · #700913 · FGV Analista Legislativo (ALERO) 2018 · sem resposta

Tabela da normal reduzida: https://www.tecconcursos.com.br/blog/noticias/tabela-da-normal-reduzida/

Para testar a hipótese nula H 0 de que a proporção populacional de pessoas acometidas por certa doença virótica não é maior do que 10% contra a hipótese alternativa de que ela é maior do que 10%, uma amostra aleatória simples de tamanho 256 foi observada e revelou que, dessas 256 pessoas, 32 estavam acometidas pela referida doença.

Usando a proporção de acometidos na amostra como estatística de teste e apoiado no teorema do limite central, o p-valor aproximado associado a esses dados e a respectiva decisão a ser tomada ao nível de significância de 5%, são

- **A)** P ≈ 0,24, não rejeitar H 0.
- **B)** P ≈ 0,03, rejeitar H 0.
- **C)** P ≈ 0,09, não rejeitar H 0. ✅
- **D)** P ≈ 0,09, rejeitar H 0.
- **E)** P ≈ 0,03, não rejeitar H 0.

Gabarito: **C**

> [!quote]- Comentário do TEC
> A questão trabalha sobre o teste de hipóteses para a **proporção**. A estatística do teste terá a seguinte forma:
>
> Z = \dfrac{\hat p - p}{\sqrt{\dfrac{p(1-p)}{n}}},
>
> onde \hat p é a proporção observada na amostra, p é a proporção hipotética e n é o tamanho amostral.
>
> Do enunciado extraímos estes dados:
>
> - \hat p = 32/256 = 0,125 foi a proporção observada
>
> - p = 0,1 é a proporção de referência na hipótese
>
> - n = 256 é o tamanho da amostra
>
> Calculando a estatística do teste:
>
> Z = \dfrac{0,125-0,1}{\sqrt{\dfrac{0,1 \cdot 0,9}{256}}} = \dfrac{0,025}{\dfrac{0,3}{16}} = 1,33
>
> Agora, o **p-valor** é a área sob a curva para além do valor crítico observado, no sentido da hipótese alternativa. Como a hipótese alternativa é de que a proporção é **maior** do que 10%, buscaremos a probabilidade P(Z > 1,33). Consultando a tabela, encontramos P(Z < 1,33) \approx 0,91.
>
> [imagem: https://cdn.tecconcursos.com.br/figuras/04ee819d-9a9b-484d-b74f-edfa330fb516]
>
> Assim, o p-valor é 1-0,91 = 0,09:
>
> [imagem: https://cdn.tecconcursos.com.br/figuras/7efb7134-8ee9-4e47-b732-83b3f702802c]
>
> Por fim, o critério de decisão para a rejeição da hipótese nula é:
>
> - se p-valor < nível de significância, rejeitar H0
>
> - se p-valor ≥ nível de significância, não rejeitar H0
>
> Assim, como o nosso p-valor se mostrou **maior** do que o nível de significância (9% > 5%), então não rejeitamos a hipótese nula.
>
> **Gabarito**: **LETRA C**.
>
> As demais alternativas estão **ERRADAS**.

## Análise de Variância da Regressão Linear Simples. Coeficiente de Determinação. Estatística F. (1)

### Q12 · #2591516 · CEBRASPE (CESPE) Analista Fazendário Municipal (Pref Fortaleza) 2023 · sem resposta

A partir de um modelo de regressão linear simples na forma y = ax + b + \epsilon, em que y denota a variável dependente, x é a variável regressora,  representa o erro aleatório, e a e b são os coeficientes do modelo, utilizando o método de mínimos quadrados ordinários e dispondo de um conjunto de dados constituído por 11 pares (x, y), um analista obteve os seguintes resultados para o referido modelo.

estimativa de a

|
0,9 |

estimativa de b

|
3 |

R quadrado (R^2) |
0,81 |

média amostral da variável x

|
0 |

variância amostral de y

|
10 |

Em relação a essa situação hipotética, julgue o item que se segue.

A estimativa da variância do erro aleatório \epsilon é igual ou inferior a 2.

- **A)** Certo
- **B)** Errado ✅

Gabarito: **B**

> [!quote]- Comentário do TEC
> **Gabarito**: **ERRADO**.
>
> Primeiramente, sabemos que a variância amostral da variável dependente y é dada por:
>
> var(y)= \dfrac{SQT}{n-1}
>
> Uma vez que var(y) = 10 e n = 11, obtemos:
>
> SQT = 10 \times 10 = 100
>
> Sabemos ainda que o **coeficiente de determinação** (R^2) é a soma dos quadrados do modelo dividida pela soma dos quadrados totais:
>
> R^2 = \dfrac{SQM}{SQT}
>
> 0,81 = \dfrac{SQM}{100} ~~ \Rightarrow ~~ SQM = 81
>
> E sabemos que a soma dos quadrados totais é a soma dos quadrados do modelo mais a soma dos quadrados residuais:
>
> SQT = SQM + SQR
>
> 100 = 81 + SQR ~~ \Rightarrow ~~ SQR = 19
>
> Finalmente, a** estimativa da variância do erro aleatório** será:
>
> s^2= \dfrac{SQR}{n-2}= \dfrac{19}{9} \approx 2,11 > 2
>
> Portanto, assertiva **ERRADA**.

## Expansão para Múltiplos Coeficientes e Notação Matricial (1)

### Q13 · #2219256 · FGV Auditor de Controle Externo (TCE TO) 2022 · sem resposta

Considere um modelo de regressão múltipla usual **Y = Xb + e,** baseado em n observações y, **b** é um vetor de k parâmetros, e é um vetor de k componentes aleatórios e X é uma matriz de observações de dimensões n por (k + 1).

Se **XT** denota a transposta de X, então o estimador de mínimos quadrados de b é igual a:

- **A)** (XXT)-1XTY
- **B)** (XTX)-1XY
- **C)** XTY (XTX)-1
- **D)** XTX(XTY)-1
- **E)** (XTX)-1XTY ✅

Gabarito: **E**

> [!quote]- Comentário do TEC
> Dois caminhos:
>
> - decorar a expressão matricial para o vetor de coeficientes do modelo de regressão linear múltipla;
>
> - deduzir a expressão no braço, utilizando conhecimento de derivadas de equações matriciais
>
> Idealmente é melhor decorar para não perder tempo. O estimador de mínimos quadrados do vetor \mathbf{b} dos coeficientes do modelo é dado por:
>
> \hat \beta = (X^TX)^{-1}X^TY
>
> Com isso, teremos o gabarito na letra **E**.
>
> Abaixo comentário complementar com os cálculos:
>
> Começaremos isolando o termo de erro na equação do modelo:
>
> e = Y - Xb
>
> O procedimento de mínimos quadrados é minimizarmos a soma dos quadrados do erro. Como aqui estamos trabalhando com matrizes e vetores, o desenvolvimento ficará assim:
>
> e^Te = (Y-Xb)^T(Y-Xb)
>
> Fazendo a distributiva:
>
> = Y^TY - Y^TXb - b^TX^TY + b^TX^TXb
>
> = Y^TY - 2b^TX^TY + b^TX^TXb
>
> E agora derivamos com relação a b e igualamos a zero:
>
> \dfrac{\partial }{\partial b} (Y^TY - 2b^TX^TY + b^TX^TXb) = 0
>
> 0 - 2 X^TY + 2 X^TX \hat \beta = 0
>
> X^TX \hat \beta = X^TY
>
> \hat \beta = (X^TX)^{-1}X^TY
>
> **Gabarito**: **LETRA E**.
>
> As demais alternativas estão **ERRADAS**.

## Gráficos e Funções de Autocovariância e Autocorrelação (1)

### Q17 · #3320231 · CEBRASPE (CESPE) Especialista em Recursos Minerais (ANM) 2025 · sem resposta

O seguinte gráfico diz respeito a uma série temporal simulada.

[imagem: https://cdn.tecconcursos.com.br/figuras/605e5a27-495c-47da-8f9a-699bacc81587]

Internet: <kaggle.com>.

As configurações mostradas nos seguintes gráficos referem-se, respectivamente, às funções de autocorrelação (ACF)e de autocorrelação parcial (PACF) calculadas a partir daquela série temporal.

[imagem: https://cdn.tecconcursos.com.br/figuras/74d7b7be-cc30-4678-bb91-5d305e996742]

A partir dessas informações, considerando que nenhuma cointegração nos dados tenha sido detectada e que esses dados sejam estacionários do modo que se apresentam, julgue o item seguinte.

A série pode ser modelada como um AR(2).

- **A)** Certo ✅
- **B)** Errado

Gabarito: **A**

> [!quote]- Comentário do TEC
> **Gabarito**: **CERTO**.
>
> Resumo sobre o comportamento das funções de autocorrelação (**FAC**) e autocorrelação parcial (**FACP**):
>
> ** Modelo ** |
> ** FAC ** |
> ** FACP ** |
>
> AR(p) |
>
> decai
>
> |
>
> trunca na defasagem
>
> de ordem p
>
> |
>
> MA(q) |
>
> trunca na defasagem
>
> de ordem q
>
> |
>
> decai
>
> |
>
> ARMA(p,q) |
> decai |
>
> decai
>
> |
>
> Assim a função de autocorrelação de um AR(2) terá decaimento, que pode ser exponencial ou geométrico:
>
> [imagem: https://cdn.tecconcursos.com.br/figuras/a49a60d4-2d8f-46aa-a458-e84be52ef67d]
>
> Quanto a função de autocorrelação parcial, ocorrerá truncamento na defasagem de ordem 2:
>
> [imagem: https://cdn.tecconcursos.com.br/figuras/7f6cb2e5-540c-4bcd-844d-f774eebf22c8]
>
> As duas situações estão observadas nos gráficos sugeridos na questão. Observe-se como a função de autocorrelação (primeiro gráfico) traz decaimento geométrico, enquanto a função de autocorrelação parcial traz truncamento após a segunda defasagem.
>
> Portanto, a série pode ser modelada como um AR(2).

## Teste de Qui-quadrado (1)

### Q18 · #3975595 · FCC Auditor Fiscal da Receita Estadual (SEFAZ GO) 2026 · sem resposta

O texto a seguir se refere à questão sobre Teste Qui-Quadrado.

Com o objetivo de identificar se há independência entre o tipo de indústria e o pagamento tempestivo ou não dos impostos, um auditor fiscal coletou os seguintes dados.

|
**Tipo de Indústria** |

|
**Farmacêutica** |
**Metalúrgica** |
**Têxtil** |
**Total**
|

**Tempestivo** |
60 |
25 |
15 |
100 |

**Intempestivo** |
20 |
50 |
30 |
100 |

**Total** |
80 |
75 |
45 |
200 |

Supondo que a hipótese de independência seja verdadeira, o número esperado de metalúrgicas que não pagam seus impostos em dia é

- **A)** 40,0
- **B)** 37,0
- **C)** 45,0
- **D)** 15,0
- **E)** 37,5 ✅

Gabarito: **E**

> [!quote]- Comentário do TEC
> Nesta questão só precisamos calcular a quantidade espera de metalúrgicas que **não** pagam seus impostos em dia (intempestivas).
>
> Sob a hipótese de independência entre as variáveis, o valor esperado de cada célula é o produto dos subtotais (por linha e por coluna) dividido pelo total geral.
>
> Então para as metalúrgicas intempestivas teremos:
>
> |
> **Tipo de Indústria** |
>
> |
> ** Farmacêutica ** |
> ** Metalúrgica ** |
> ** Têxtil** |
>
> ** Total **
>
> |
>
> **Tempestivo** |
> 60 |
> 25 |
> 15 |
> 100 |
>
> ** Intempestivo ** |
> 20 |
> 50 |
> 30 |
> **100** |
>
> **Total** |
> 80 |
> **75** |
> 45 |
> **200** |
>
> \dfrac{\color{#f39c12}{75} \times \color{#f39c12}{100}}{\color{#3498db}{200}} = 37,5
>
> Assim, sob a hipótese de independência, o número esperado de metalúrgicas que não pagam seus impostos em dia é **37,5**.
>
> **Gabarito**: **LETRA E**.
>
> As demais alternativas estão **ERRADAS**.
