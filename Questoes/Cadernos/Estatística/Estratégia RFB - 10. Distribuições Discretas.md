---
tipo: caderno-estrategia
data: 2026-12-20
idCaderno: 981060711
caderno: "Estratégia RFB · 10. Distribuições Discretas"
materia: Estatística
questoes: 38
banca: "FGV"
bancas: {"FGV": 38}
ano_min: 2017
ano_max: 2025
fiscal_pct: 32
fonte: "inbox/RFB/Estatistica/md/10. Distribuições Discretas.md"
pontos: "[[Questoes/Cadernos/Estatística/Estratégia RFB - 10. Distribuições Discretas]]"
---
# Caderno — Estratégia RFB · 10. Distribuições Discretas

Questões FGV do PDF do curso (`inbox/RFB/Estatistica/md/10. Distribuições Discretas.md`), gravadas por `PY/estrategia-caderno.py`. Não edite à mão: regerar sobrescreve. Gabarito do próprio PDF. O heading de cada questão está na tabela do fim (o /simulado e o /caderno só sorteiam as que estão nela; ⚠️ = depende de figura ou tem fórmula quebrada na extração, fora da tabela).

Questões: 38. No mapa de headings: 25.

## Variáveis Aleatórias Discretas: Esperança, Variância e Covariância (23)

### Q1 · #4000874121 · FGV Analista de Pesquisa E Informações - Estatística (FUNSAÚDE CE) 2021 · sem resposta

*Fundação Regional de Saúde do Estado do Ceará (CE)* · p. 7

As distribuições de probabilidade, apresentadas a seguir, pertencem à família exponencial, exceto uma. Assinale-a.

- **A)** Bernoulli.
- **B)** Uniforme. ✅
- **C)** Geométrica.
- **D)** Poisson.
- **E)** Hipergeométrica.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Boa parte das distribuições teóricas conhecidas fazem parte da família exponencial. Isso inclui todas as distribuições
> mencionadas, exceto a distribuição uniforme.
> 10.2 Distribuição de Bernoulli
> Uma variável aleatória discreta
>  com Distribuição de Bernoulli assume apenas 2 valores
> possíveis, 0 ou 1, em um experimento realizado uma única vez. Esse experimento é chamado
> de Ensaio de Bernoulli ou Experimento de Bernoulli.
> Um exemplo clássico dessa distribuição é o lançamento de uma moeda.
> Chamamos os resultados possíveis de sucesso (em que a variável assume o valor X = 1) ou
> fracasso (em que a variável assume o valor X = 0). Se estivermos interessados na face CARA,
> esta representaria o sucesso e COROA representaria o fracasso (ou o contrário, se
> estivéssemos interessados na outra face).
> Nesse exemplo, não faz muita diferença qual face corresponde ao sucesso ou ao fracasso,
> porque a probabilidade de ambas é a mesma: 50%.
> Agora, vamos considerar que estamos torcendo para que o resultado do lançamento de um
> dado seja um múltiplo de 3. Nesse caso, os resultados 3 e 6 correspondem ao sucesso e os
> demais resultados correspondem ao fracasso.
> Assim, teríamos 2 resultados de sucesso (em que X = 1) e 4 resultados de fracasso (em que X =
> 0). Logo, as probabilidades seriam as seguintes:
> Normalmente, indicamos a probabilidade de sucesso como
>  e a probabilidade de fracasso
> como
> .
> 
> Para assistir ao vídeo correspondente, acesse o LDI.
> Distribuição de Bernoulli
> X
> P(X = 1) =
> ​ =
> 6
> 2
> ​3
> 1
> P(X = 0) =
> ​ =
> 6
> 4
> ​3
> 2
> p
> q
> p =P(X = 1)
> q =P(X = 0)
>
> Para esse exemplo, temos
>  e
> .
> Outro exemplo de uma distribuição de Bernoulli é associar o sucesso a apenas uma das faces
> do dado, por exemplo, a face 3. Nesse caso, temos 1 resultado de sucesso (X = 1) e 5 resultados
> de fracasso (X = 0):
> Como há apenas 2 resultados possíveis, as probabilidades de sucesso e de fracasso são
> complementares, isto é, a soma dessas 2 probabilidades é igual a 1:
> A probabilidade de sucesso
>  é a única informação necessária para caracterizar uma
> distribuição de Bernoulli, uma vez que a probabilidade de fracasso é calculada a partir dela. Por
> isso, podemos indicar que uma variável
>  segue distribuição de Bernoulli como
> .
> Esse dado que caracteriza uma distribuição de probabilidade é chamado de parâmetro.
> Agora, vamos calcular a esperança da distribuição de Bernoulli. A fórmula geral da esperança
> é:
> p =
> ​3
> 1
> q =
> ​3
> 2
> p = P(X = 1) =
> ​6
> 1
> q = P(X = 0) =
> ​6
> 5
> ​
> ​
> p + q = 1
> q = 1 −p
> ​
> p
> X
> X ∼Ber(p)
> ​
> […]

### Q3 · #4000991064 · FGV Auditor Federal de Controle Externo - Área de Controle Externo (TCU) 2021 · sem resposta

*Tribunal de Contas da União* · p. 32

A média e a variância de uma distribuição binomial são, respectivamente, 20 e 4.
O número de ensaios (n) dessa distribuição é:

- **A)** 20;
- **B)** 22;
- **C)** 25; ✅
- **D)** 50;
- **E)** 100.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> A média e a variância da distribuição binomial são dadas por, respectivamente:
> Podemos obter o valor da probabilidade de fracasso , pela razão entre a variância e a média:
> Sabendo que
>  e
> , temos:
> ​ =
> E(X)
> Var(X)
> ​ =
> n × p
> n × p × q
> q
> q =
> ​ =
> 12
> 2,4
> 0,2
> p = 1 −q = 1 −0,2 = 0,8
> ​ =
> q
> p
> ​ =
> 0,2
> 0,8
> 4
> E(X) = n × p
> Var(X) = n × p × q
> q
> ​ =
> E(X)
> Var(X)
> ​ =
> n × p
> n × p × q
> q
> E(X) = 20
> Var(X) = 4
> ​ =
> E(X)
> Var(X)
> q =
> ​ =
> 20
> 4
> ​5
> 1
>
> E a probabilidade de sucesso é complementar:
> Substituindo esse resultado na fórmula da média, obtemos o número n de ensaios:
> 10.3.1 Questões Comentadas - FGV

### Q4 · #4002271760 · FGV Auditor de Controle Externo - Obras Públicas (TCE PE) 2025 · sem resposta

*Tribunal de Contas do Estado de Pernambuco* · p. 33

Numa dada população, 10% dos eleitores votaram num certo candidato C a prefeito nas últimas eleições.
Se quatro desses eleitores foram aleatoriamente sorteados (com reposição), a probabilidade de que exatamente dois tenham
votado em C (e dois não tenham nele votado) é aproximadamente igual a:

- **A)** 0,1%.
- **B)** 1,2%.
- **C)** 4,9%. ✅
- **D)** 8,2%.
- **E)** 14,8%.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Nessa população, os eleitores podem votar no candidato C (que corresponde ao sucesso) ou não (que corresponde
> ao fracasso). Como as pessoas são sorteadas com reposição para a amostra, os eventos são independentes.
> Portanto, temos uma distribuição binomial, em que a probabilidade de sucesso (proporção de eleitores que votam em
> C) é
>  (logo, a probabilidade de fracasso é
> ) e o número de pessoas sorteadas para a
> amostra é
> .
> A probabilidade de encontrar 2 sucessos na amostra é dada por:
> A combinação é:
> E a probabilidade desejada é:

### Q7 · #4002290666 · FGV Bloco Temático 9 - Nível Intermediário - Regulação (CNU) 2025 · sem resposta

*Concurso Público Nacional Unificado* · p. 37

Texto de apoio 
Cinco velas acesas são dispostas em círculo. De repente, uma rajada de vento sopra e cada vela tem 2/3 de probabilidade de
apagar.
Enunciado
A probabilidade de que, após a rajada de vento, cada vela ainda esteja acesa ou esteja ao lado de, pelo menos, uma vela
acesa é:

- **A)** 17/81;
- **B)** 32/81;
- **C)** 64/81;
- **D)** 91/243; ✅
- **E)** 152/243.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Para calcular a probabilidade de cada vela estar acesa ou estar ao lado de pelo menos uma vela acesa, vamos trabalhar
> com os diferentes cenários, quais sejam: de nenhuma vela apagar, de 1 vela apagar, de 2 velas apagarem e de 3 velas
> apagarem.
> Pontue-se que não é possível que 4 velas se apaguem, ou seja, apenas 1 fique acesa, pois nem todas as velas estarão
> ao lado de, pelo menos, uma vela acesa. Inclusive, como as velas estão dispostas em um círculo, as 4 velas apagadas
> ficarão necessariamente juntas.
> A probabilidade de nenhuma vela apagar pode ser calculada pela distribuição binomial, com n= 5 e p = ⅔, em que o
> sucesso corresponde à vela apagada:
> P(X = k) = C
> ​ ×
> n,k
> p ×
> k
> (1 −p)n−k
>
> A probabilidade de 1 vela apagar também pode ser calculada pela distribuição binomial, porque qualquer vela pode se
> apagar, atendendo à restrição imposta:
> A probabilidade de 2 velas apagarem também pode ser calculada pela distribuição binomial, porque quaisquer 2 velas
> podem se apagar, pois em qualquer caso, cada uma delas estará ao lado de pelo menos uma vela acesa (ainda que as
> 2 velas apagadas estejam juntas):
> A combinação é
> , logo:
> Agora, vamos pensar no cenário de 3 velas se apagarem. Elas não podem estar todas juntas, pois a vela do meio não
> atenderá à restrição do enunciado, conforme ilustrado a seguir, em que os retângulos pretos representam as velas
> apagadas e os retângulos amarelos representam as velas acesas:
> O número de maneiras de dispor as velas nesse cenário pode ser calculado pelo total de maneiras de escolher 3 velas
> para se apagarem dentre 5 (combinação de 5 escolhe 3), menos o número de maneiras de ter 3 velas juntas. Há 5
> possibilidades de ter 3 velas juntas, o que pode ser visualizado girando a representação acima, para as 5 velas, logo:
> Portanto, há 5 possibilidades de organizar as 3 velas apagadas, atendendo à restrição do enunciado. Vamos visualizá-
> las:
> Assim sendo, a probabilidade de 3 velas se apagarem é:
> E a probabilidade de um desses cenários ocorrer é a soma:
> P(X = 0) = C
> ​ ×
> 5,0
> ​
> ×
> (3
> 2)
> 0
> ​
> =
> (3
> 1)
> 5
> 1 × 1 ×
> ​ =
> 35
> 1
> ​
> 243
> 1
> P(X = 1) = C
> ​ ×
> 5,1
> ​
> ×
> (3
> 2)
> 1
> ​
> =
> (3
> 1)
> 4
> 5 ×
> ​ ×
> 3
> 2
> ​ =
> 34
> 1
> ​
> 243
> 10
> P(X = 2) = C
> ​ ×
> 5,2
> ​
> ×
> (3
> 2)
> 2
> ​
> (3
> 1)
> 3
> C
> ​ =
> 5,2
> ​ =
> (5 −2)! × 2!
> 5!
> ​ =
> 3! × 2
> 5 × 4 × 3!
> 10
> P(X = 2) = 10 ×
> ​ ×
> 32
> 4
> ​ =
> 33
> 1
> ​
> 243
> 40
> n
> ​ =
> 3
> C
> ​ −
> 5,3
> 5 = 10 −5 = 5
> P(X = 3) = 5 ×
> ​
> ×
> (3
> 2)
> 3
> ​
> =
> (3
> 1)
> 2
> 5 ×
> ​ ×
> 33
> 8
> ​ =
> 32
> 1
> ​
> 243
> 40
> P =
> ​ +
> 243
> 1
> ​ +
> 243
> 10
> ​ +
> 243
> 40
> ​ =
> 243
> 40
> 243
> 91

### Q8 · #4001928510 · FGV Auditor de Controle Externo - Área Comum (TCE PI) 2025 · sem resposta

*Tribunal de Contas do Estado do Piauí* · p. 39

Numa determinada população, 40% das famílias moram em locais sem acesso a saneamento básico.
Se quatro famílias dessa população forem sorteadas ao acaso, sem reposição, a probabilidade de que duas morem em locais
sem saneamento básico é, aproximadamente, igual a

- **A)** 0,25.
- **B)** 0,30.
- **C)** 0,35. ✅
- **D)** 0,40.
- **E)** 0,45.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Aqui, temos uma distribuição binomial, com uma amostra de tamanho
>  e probabilidade de sucesso (morar em
> local sem saneamento básico)
> . A probabilidade de encontrar
>  famílias nessa situação é:
> A combinação é:
> E a probabilidade desejada é:
> n = 4
> p = 0,4
> k = 2
> P(X = k) = C
> ​ ×
> n,k
> p ×
> k
> (1 −p)n−k
> P(X = 2) = C
> ​ ×
> 4,2
> 0,4 ×
> 2
> 0,62
> C
> ​ =
> 4,2
> ​ =
> (4 −2)! × 2!
> 4!
> ​ =
> 2! × 2
> 4 × 3 × 2!
> 6

### Q9 · #4001425902 · FGV Analista Judiciário - Área Apoio Especializado - Estatística (TJ SE) 2023 · sem resposta

*Tribunal de Justiça do Estado de Sergipe* · p. 41

A média e o desvio padrão de uma distribuição binomial são, respectivamente, 20 e 2.
O número de ensaios (n) dessa distribuição é:

- **A)** 1;
- **B)** 25; ✅
- **C)** 40;
- **D)** 80;
- **E)** 400.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Sabendo que a média (ou esperança) da variável é igual a 20, temos:
> Sabendo que o desvio padrão é igual a 2, então a variância é igual ao quadrado disso:
> Agora, calculamos a razão entre a variância e a média, para obter a probabilidade de fracasso:
> E a probabilidade de sucesso é complementar:
> Por fim, substituímos esse resultado na fórmula da esperança:
> P(X = 3) = C
> ​ ×
> 3,3
> ​
> ×
> (4
> 1)
> 3
> ​
> =
> (4
> 3)
> 0
> 1 ×
> ​ ×
> 43
> 1
> 1 =
> ​
> 64
> 1
> P(X = 0 ou X = 3) =
> ​ +
> 64
> 27
> ​ =
> 64
> 1
> ​ =
> 64
> 28
> ​
> 16
> 7
> E(X) = n × p = 20
> Var(X) = n × p × q = 2 =
> 2
> 4
> ​ =
> n × p
> n × p × q
> ​
> 20
> 4
> q =
> ​5
> 1
> p = 1 −q = 1 −
> ​ =
> 5
> 1
> ​5
> 4

### Q10 · #4001888778 · FGV Analista Legislativo - Técnico em Material e Patrimônio (CD) 2023 · sem resposta

*Câmara dos Deputados* · p. 42

Numa população, 50% dos indivíduos já contraíram covid-19. Se uma amostra aleatória simples de 10 indivíduos for obtida
dessa população, a probabilidade de que 6 tenham contraído covid-19 é aproximadamente igual a

- **A)** 0,02.
- **B)** 0,05.
- **C)** 0,08.
- **D)** 0,10.
- **E)** 0,20. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Para resolver essa questão, utilizamos a distribuição binomial, em que as probabilidades são calculadas como:
> O enunciado informa que o tamanho da amostra é
> , que a proporção de indivíduos que contraíram covid é
> , logo a proporção de indivíduos que não contraíram é
> . Assim, a probabilidade de encontrar
> 6 pessoas que tenham contraído covid é:
> A combinação é:
> E a probabilidade desejada é¹:
> ¹ Para fazer essa conta, você pode considerar que
> .
> Assim, temos
> .

### Q12 · #4001336039 · FGV Auditor Fiscal da Receita Federal do Brasil (RFB) 2023 · sem resposta

*Receita Federal do Brasil* · p. 44

Numa população, 50% das pessoas têm uma certa característica C.
Se 4 pessoas forem aleatoriamente selecionadas, com reposição, a probabilidade de que mais de uma tenha a característica C
é igual a

- **A)** 0,3125.
- **B)** 0,3650.
- **C)** 0,4245.
- **D)** 0,6875. ✅
- **E)** 0,7225.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> n = 1000
> p =
> ​5
> 1
> P(X ≤210)
> P(X ≤208)
> P(X ≤212)
> 0,751 < P(X ≤210) < 0,839
>
> GABARITO: LETRA D.
> A probabilidade de que mais de uma pessoa, dentre 4, ter a característica pode ser calculada pela probabilidade
> complementar:
> Como as pessoas são extraídas com reposição, tornando as extrações independentes, essas probabilidades são
> calculadas pela distribuição binomial:
> Sendo
> ,
> , logo
> , temos:
> E a probabilidade desejada é:

### Q13 · #4001301501 · FGV Auditor Fiscal da Receita Estadual - Auditoria e Fiscalização (SEFAZ MG) 2023 · sem resposta

*Secretaria de Estado da Fazenda de Minas Gerais* · p. 45

Numa população, 50% das pessoas têm uma certa característica C. Se oito pessoas desta população foram aleatoriamente
sorteadas com reposição, a probabilidade de que mais de cinco tenham a referida característica é aproximadamente igual a

- **A)** 14%. ✅
- **B)** 18%.
- **C)** 22%.
- **D)** 25%.
- **E)** 29%.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Como o sorteio das pessoas é feito com reposição, as extrações são independentes, o que caracteriza uma distribuição
> binomial. O enunciado informa que a proporção de pessoas da população que apresentam a referida característica é p
> = 50%, logo, a proporção de pessoas que não apresentam é q = 1 - p = 50%.
> A probabilidade de que mais de que mais de 5 pessoas, dentre n = 8, apresentem a referida característica é a soma:
> P(X > 1) = 1 −P(X ≤1) = 1 −[P(X = 0) + P(X = 1)]
> P(X = k) = C
> ​ ×
> n,k
> p ×
> k
> qn−k
> n = 4 p = 0,5
> q = 1 −p = 0,5
> P(X = 0) = C
> ​ ×
> 4,0
> 0,5 ×
> 0
> 0,5 =
> 4
> 1 × 1 × 0,0625 = 0,0625
> P(X = 1) = C
> ​ ×
> 4,1
> 0,5 ×
> 1
> 0,5 =
> 3
> 4 × 0,5 × 0,125 = 0,25
> P(X > 1) = 1 −[0,0625 + 0,25) = 1 −0,3125 = 0,6875
>
> Na distribuição binomial, as probabilidades são calculadas como:
> E a soma é:

### Q15 · #4000971563 · FGV Consultor do Tesouro Estadual - Ciências Econômicas (SEFAZ ES) 2021 · sem resposta

*Secretaria de Estado da Fazenda do Espírito Santo* · p. 47

Sabe-se que numa cidade muito populosa 60% das pessoas adultas foram vacinadas contra a ação de um vírus.
V (X) = n × p × q = 10 × 0,5 × 0,5 = 2,5

Se uma amostra aleatória simples de 5 pessoas adultas dessa população for observada, a probabilidade de que mais de
3 tenham sido vacinadas é aproximadamente igual a

- **A)** 0,34. ✅
- **B)** 0,40.
- **C)** 0,46.
- **D)** 0,50.
- **E)** 0,56.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> A questão informa que serão selecionadas 5 pessoas e pede a probabilidade de obter mais de 3 sucessos (pessoas
> vacinadas):
> Sabendo que a probabilidade de sucesso é p = 60% = 0,6 (proporção de pessoas vacinadas), logo a probabilidade de
> fracasso (proporção de pessoas não vacinadas) é o complemento:
> q = 1 - p = 1 - 0,6 = 0,4
> Considerando que a cidade é muito populosa, consideramos que as extrações são independentes. Assim, a
> probabilidade de encontrar 4 sucessos é dada pela distribuição binomial, com n = 5 e p = 0,6 (logo, q = 0,4), para k =
> 4:
> E a probabilidade de encontrar 5 sucessos é:
> A probabilidade desejada é a soma:

### Q19 · #4000874188 · FGV Analista de Pesquisa E Informações - Estatística (FUNSAÚDE CE) 2021 · sem resposta

*Fundação Regional de Saúde do Estado do Ceará (CE)* · p. 54

Se X tem distribuição binomial (n, p), então a média e a variância de X são, respectivamente,

- **A)** np e np(1 – p). ✅
- **B)** p e p(1 – p)/n.
- **C)** np e np².
- **D)** p e np(1 – p).
- **E)** np e p(1 – p).

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> p =
> ​
> 1000
> 600
> q =
> ​
> 1000
> 400
> P(X = k) = C
> ​ ×
> n,k
> p ×
> k
> q(n−k)
> n = 100,   p =
> ​
> 1000
> 600
> q =
> ​
> 1000
> 400
> P(X = k) = C
> ​ ×
> 100,k
> ​
> ×
> (1000
> 600 )
> k
> ​
> (1000
> 400 )
> (100−k)
> C
> ​ =
> 100,k
> ​
> ( 100
> k )
> P(X = k) =
> ​
> ×
> ( 100
> k )
> ​ ×
> 1000k
> 600k
> ​ =
> 1000(100−k)
> 400(100−k)
> ​
> 1000 × 1000
> k
> (100−k)
> ​
> × 600 × 400
> ( 100
> k )
> k
> (100−k)
> P(X = k) =
> ​ =
> 1000(k+100−k)
> ​
> × 600 × 400
> ( 100
> k )
> k
> (100−k)
> ​
> 1000100
> ​
> × 600 × 400
> ( 100
> k )
> k
> (100−k)
>
> GABARITO: LETRA A.
> Para uma distribuição binomial com n ensaios e probabilidade de sucesso p, a média (ou esperança) é:
> E a variância é:
> Sabendo que
> , temos:

### Q20 · #62120919 · FGV Consultor Legislativo - Especialidade: Assessoramento em Orçamentos (ALE-RO) 2018 · sem resposta

*Assembleia Legislativa do Estado de Rondônia* · p. 55

Numa população muito grande, 50% das pessoas são do sexo feminino. Se 5 pessoas dessa população forem aleatoriamente
escolhidas, a probabilidade de que pelo menos 4 delas sejam do sexo feminino é igual a

- **A)** 10,25%.
- **B)** 12,50%.
- **C)** 15,80%.
- **D)** 18,75%. ✅
- **E)** 32,40%.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> A questão informa que a população é muito grande para pontuar que a escolha de uma pessoa não afeta a população
> (isto é, o número de pessoas disponíveis), de modo que as seleções são eventos independentes.
> Para escolher pelo menos 4 mulheres, de um total de 5 pessoas selecionadas, podemos escolher 4 OU 5 mulheres.
> Considerando que são eventos mutuamente exclusivos, a probabilidade de escolher 4 OU 5 mulheres (união de
> eventos exclusivos) é:
> P(X = 4 ou X = 5) = P(X = 4) + P(X = 5)
> Em ambos os casos, temos uma distribuição binomial com n = 5 e p = 0,5 (logo, q = 1 – p = 0,5).
> A probabilidade de ter k = 5 é:
> E(X) = n × p
> V (X) = n × p × q
> q = 1 −p
> V (X) = n × p × (1 −p)
> P(X = k) = C
> ​ ×
> n,k
> p ×
> k
> qn−k
> P(X = 5) = C
> ​ ×
> 5,5
> 0,5 ×
> 5
> 0,5 =
> 0
> 1 × 0,03125 × 1 = 0,03125
>
> A probabilidade de ter k = 4 é:
> Logo, a probabilidade desejada é:

### Q22 · #62132305 · FGV Técnico Superior Especializado - Estatística (DPE RJ) 2018 · sem resposta

*Defensoria Pública do Estado do Rio de Janeiro* · p. 70

Para que as pessoas que aguardam atendimento em uma repartição pública fiquem acomodadas com relativo conforto, é
necessário que o recinto seja dimensionado à razão de um metro quadrado de espaço para cada cidadão em espera.
Se o número de pessoas que comparece, por dia, tem distribuição geométrica, com parâmetro p = 0,2, é correto afirmar que:

- **A)** em função da distribuição do número de pessoas, o tamanho médio ideal do recinto deve ser de 16 metros quadrados;
- **B)** a probabilidade de que uma sala de espera com 4 metros quadrados não seja confortável em certo dia é ;
- **C)** a probabilidade de que uma sala com 3 metros quadrados fique subutilizada em certo dia é igual a 0,448;
- **D)** considerando uma sala de espera que tem 20 metros quadrados e o fato de que 18 pessoas já estão aguardando, a probabilidade de que atinja sua lotação exata é igual a 0,16; ✅
- **E)** a distribuição de probabilidade do tamanho (A) de sala ideal, a cada dia, é dada por

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Sabendo que X é uma variável que segue uma distribuição geométrica com parâmetro p = 0,2 e que o recinto deve ter
> 1m para cada cidadão, então:
> Em relação à alternativa A, o tamanho médio ideal corresponde à média E(X):
> Sabendo que uma sala de 5 m atende, em média, esse é o tamanho ideal. Logo, alternativa A está incorreta.
> Em relação à alternativa B, a probabilidade de uma sala com 4m não ser adequada é igual à probabilidade de
> chegarem mais que 4 pessoas, ou seja, X
>  5:
> A alternativa forneceu a resposta para
> . Entretanto, essa é apenas uma das possibilidades de
> a sala não ser adequada. Portanto, a alternativa B está incorreta.
> Em relação à alternativa C, para que uma sala de 3m fique subutilizada, é necessário ter X < 3:
> Em relação à alternativa D, sabendo que há 18 pessoas aguardando, então a probabilidade de atingir a lotação de 20m
>  é igual à probabilidade de chegarem 2 pessoas a mais, que é igual à probabilidade de chegarem X = 2 pessoas
> 2
> μ = E(X) =
> ​ =
> p
> 1
> ​ =
> 0,2
> 1
> 5
> 2
> 2
> ≥
> P(X ≥k) =
> ​ =
> p
> P(X = k)
> qk−1
> P(X ≥5) = (0,8)4
> P(X = 5) = (0,8) .0,2
> 4
> 2
> P(X < 3) = P(X = 1) + P(X = 2) = p + q.p = 0,2 + 0,8 × 0,2 = 0,2 + 0,16 = 0,36
> 2
>
> (propriedade da falta de memória):
> A distribuição de probabilidade do tamanho da sala é igual à distribuição de probabilidade das pessoas que chegam,
> dada por:
> 10.4.1 Questões Comentadas - FGV

### Q23 · #4001361268 · FGV Fiscal de Tributos Estaduais (SEFAZ MT) 2023 · sem resposta

*Secretaria de Estado da Fazenda de Mato Grosso* · p. 71

Marcelo adora quermesses e costuma arriscar uns trocados no jogo de bola ao cesto. Em média, ele acerta uma bola em
cada 5 tentativas. Amanhã, Marcelo vai tentar novamente a sorte, pagando 30 reais para ter 3 chances de acertar uma cesta e
ganhar como prêmio uma bola de basquete.
A probabilidade de que Marcelo saia vencedor situa-se entre

- **A)** 30% e 35%.
- **B)** 35% e 40%.
- **C)** 40% e 45%.
- **D)** 45% e 50%. ✅
- **E)** 50% e 55%.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Para que Marcelo saia vencedor é necessário que ele acerte na primeira, na segunda ou na terceira tentativa.
> Essas probabilidades podem ser calculadas pela distribuição geométrica, considerando que a probabilidade de sucesso
> é
> , logo, a probabilidade de fracasso é
> .
> A probabilidade de Marcelo acertar a primeira tentativa é:
> A probabilidade de ele acertar a cesta na segunda tentativa é:
> P(X = 2) = 0,8 × 0,2 = 0,16
> P(X = k) = (0,8)
> ×
> k−1
> 0,2 para k = {1, 2, 3, …}
> Questões Comentadas – FGV
> Distribuição Geométrica
> p =
> ​ =
> 5
> 1
> 0,2
> q = 1 −p = 0,8
> P(X = 1) = p = 0,2
>
> E a probabilidade de ele acertar na terceira tentativa é:
> Por serem eventos mutuamente excludentes, a probabilidade da união corresponde à soma das probabilidades:
> Que está entre 45% e 50%.

### Q24 · #4001243940 · FGV Analista Judiciário - Área Administrativa - Estatístico (Poder Judiciário da União) 2022 · sem resposta

*Tribunal Regional do Trabalho do Maranhão (16ª Região)* · p. 72

Atenção: tabelas das distribuições Normal-padrão e t-Student encontram-se abaixo. Use-as, se precisar.
Distribuição t de Student
P(X = 2) = q × p = 0,8 × 0,2 = 0,16
P(X = 3) = q ×
2
p = 0,8 ×
2
0,2 = 0,128
P = P(X = 1) + P(X = 2) + P(X = 3) = 0,2 + 0,16 + 0,128 = 0,488 = 48,8%

Suponha que experimentos Bernoulli independentes sejam realizados até que o primeiro “sucesso” aconteça. Se X é o número
de tentativas anteriores a esse primeiro “sucesso”, avalie se as afirmativas a seguir sobre a distribuição de X estão corretas.
I. X tem distribuição geométrica.
II. E[X] = (1 – p)/p
III. Var[X] = (1 – p)/p²
Está correto o que se afirma em

- **A)** I, apenas.
- **B)** I e II, apenas.
- **C)** I e III, apenas.
- **D)** II e III, apenas.
- **E)** I, II e III. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> O enunciado informa serão realizados ensaios independentes de Bernoulli, até a ocorrência do primeiro sucesso, o
> que corresponde à distribuição geométrica.
> O enunciado esclarece que X corresponde ao número de tentativas (ensaios de Bernoulli) anteriores a esse primeiro
> sucesso, que corresponde à parametrização alternativa da distribuição geométrica. Assim, a afirmativa I está correta.
> A média da variável geométrica com essa parametrização é:
>
> Logo, a afirmativa II está correta.
> A variância da distribuição geométrica (em qualquer parametrização):
> Logo, a afirmativa III também está correta.

### Q25 · #4000874030 · FGV Analista de Pesquisa E Informações - Estatística (FUNSAÚDE CE) 2021 · sem resposta

*Fundação Regional de Saúde do Estado do Ceará (CE)* · p. 74

Em uma população muito grande, pessoas serão aleatoriamente escolhidas até que uma pessoa acometida por uma certa
doença seja encontrada.
A variável aleatória que contará quantas pessoas serão observadas até que tal pessoa seja encontrada, tem distribuição de
probabilidades

- **A)** binomial.
- **B)** Poisson.
- **C)** geométrica. ✅
- **D)** hipergeométrica.
- **E)** binomial negativa.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Para essa questão, podemos considerar que a seleção de uma pessoa com a doença corresponda ao sucesso do
> experimento e que a seleção de uma pessoa sem a doença corresponda ao fracasso do experimento. Considerando
> que a população é muito grande, concluímos que as seleções são independentes umas das outras.
> Portanto, a questão pede a variável que representa o número de extrações (ou ensaios) até que seja encontrado o
> primeiro sucesso (para extrações independentes). Essa é a distribuição geométrica (C).
> A variável binomial (A) representa o número de sucessos observados em uma amostra de tamanho fixo, para extrações
> independentes; e a de Poisson (B) faz o mesmo que a binomial, sendo uma aproximação da binomial para amostras
> grandes com pequena probabilidade de sucesso.
> A variável hipergeométrica (D) também representa o número de sucessos em uma amostra de tamanho fixo, para
> extrações dependentes, uma vez que os elementos são extraídos sem reposição, de populações finitas (e não muito
> grandes).
> E a variável binomial negativa (E) ou de Pascal representa o número de ensaios até que seja encontrado o k-ésimo
> sucesso (para extrações independentes), sendo, portanto, uma generalização da distribuição geométrica.
> E(X) =
> ​ =
> p
> q
> ​
> p
> 1 −p
> V (X) =
> ​ =
> p2
> q
> ​
> p2
> 1 −p
>
> 10.5 Distribuição Hipergeométrica
> A Distribuição Hipergeométrica considera uma população de elementos com dois possíveis
> atributos (sucesso ou fracasso), isto é, uma população com distribuição de Bernoulli, da qual
> será selecionada uma amostra de alguns elementos, assim como a distribuição binomial.
> Porém, diferentemente desta, na distribuição hipergeométrica, a população é finita e a amostra
> é extraída sem reposição, ou seja, as extrações não são independentes.
> Vamos chamar o tamanho da amostra de
>  e o tamanho da população de
> . Dessa população,
>  elementos possuem o atributo sucesso e, consequentemente,
>  elementos possuem o
> atributo fracasso.
> Esses três parâmetros
>  caracterizam a distribuição geométrica e, assim, podemos
> representá-la como
> .
> Por exemplo, vamos supor que haja
>  peças, no total, das quais
>  peças sejam
> defeituosas (sucesso), logo, haverá
>  peças não defeituosas (fracasso).
> Se formos extrair
>  peças sem reposição, então o número de peças defeituosas (sucesso)
> encontradas na amostra seguirá uma Distribuição Hipergeométrica.
> A probabilidade de haver
>  elementos com o atributo sucesso na amostra (e,
> consequentemente
>  com o atributo fracasso) é dada por:
> 
> […]

### Q27 · #59326859 · FGV Analista Judiciário - Área Apoio Especializado - Área Estatística (TJ AL) 2017 · sem resposta

*Tribunal de Justiça do Estado de Alagoas* · p. 89

De um lote de 12 processos, três serão sorteados para fins de avaliação por parte do Conselho Nacional de Justiça (CNJ). Em
cinco dos processos originais houve condenação do réu, e nos demais, absolvição.
Assim, a probabilidade de que a maior parte dos processos a serem sorteados seja de absolvições é igual a:

- **A)** 9/33;
- **B)** 7/22;
- **C)** 14/22; ✅
- **D)** 5/33;
- **E)** 15/22.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> n →∞
> p →0
>
> A probabilidade de que a maior parte dos 3 processos selecionados seja de absolvições corresponde a selecionar 2 OU
> 3 processos de absolvições.
> Como os processos podem ser de absolvição (sucesso) ou de condenação (fracasso), a seleção aleatória de um único
> processo segue uma distribuição Bernoulli. Observe, ainda, que a seleção dos processos ocorre sem reposição, por
> isso, temos uma distribuição hipergeométrica:
> O enunciado informa que:
> Há 12 processos no total, logo N = 12;
> 5 dos 12 processos tratam de condenação, portanto, 12 – 5 = 7 tratam de absolvição. Logo: S = 7 e N – S = 5
> Serão selecionados 3 processos, logo: n = 3
> Assim, a probabilidade de selecionar k = 2 processos de absolvições e, consequentemente, n – k = 1 processo de
> condenação, é:
> Resolvendo cada uma dessas combinações em separado, temos:
> Substituindo esses resultados na probabilidade
> , temos:
> Além disso, a probabilidade de selecionar k = 3 processos de absolvições e, consequentemente, n – k = 0 processo de
> condenação, é:
> Calculando os numeradores (já que o denominador é o mesmo), temos:
> P(X = k) =
> ​
> ​
> (N
> n )
> ​
> ​
> (S
> k) (N −S
> n −k )
> P(X = 2) =
> ​
> ​
> (12
> 3 )
> ​
> ×
> ​
> (7
> 2)
> (5
> 1)
> ​
> =
> (7
> 2)
> ​ =
> (7 −2)! × 2!
> 7!
> ​ =
> 5! × 2!
> 7 × 6 × 5!
> ​ =
> 2
> 7 × 6
> 21
> ​
> =
> (5
> 1)
> ​ =
> (5 −1)! × 1!
> 5!
> ​ =
> 4! × 1
> 5 × 4!
> 5
> ​
> =
> (12
> 3 )
> ​ =
> (12 −3)! × 3!
> 12!
> ​ =
> 9! × 3!
> 12 × 11 × 10 × 9!
> ​ =
> 3 × 2
> 12 × 11 × 10
> 2 × 11 × 10 = 220
> P(X = 2)
> P(X = 2) =
> ​ =
> 220
> 21 × 5
> ​
> 220
> 105
> P(X = 3) =
> ​
> ​
> (12
> 3 )
> ​
> ×
> ​
> (7
> 3)
> (5
> 0)
> ​
> =
> (7
> 3)
> ​ =
> (7 −3)! × 3!
> 7!
> ​ =
> 4! × 3!
> 7 × 6 × 5 × 4!
> ​ =
> 3 × 2
> 7 × 6 × 5
> 7 × 5 = 35
>
> Substituindo esses resultados na probabilidade
> , temos:
> Logo, a probabilidade de selecionar 2 OU 3 processos é a soma dessas probabilidades:
> 10.6 Distribuição de Poisson
> A Distribuição de Poisson descreve a probabilidade de ocorrências aleatórias em determinado
> intervalo, como o tempo, mas com uma taxa média constante.
> O número de ligações recebidas por hora ou o número de clientes que comparecem
> diariamente em um estabelecimento são exemplos em que podemos aplicar a distribuição de
> Poisson.
> Nessas situações, a probabilidade de o evento ocorrer em um instante específico (determinado
> segundo, por exemplo) é tão baixa, que não é possível ocorrer mais de um evento ao mesmo
> tempo. Por isso, dizemos que a probabilidade de ocorrência
>  em uma distribuição de Poisson
> é muito pequena (tende a zero).
> Por outro lado, o tamanho da amostra
> , que corresponde ao "número de instantes" no intervalo
> […]

### Q29 · #4002122546 · FGV Analista Judiciário - Área Apoio Especializado - Especialidade Estatística (Poder Judiciário da União) 2025 · sem resposta

*Tribunal Regional do Trabalho de Mato Grosso do Sul (24ª Região)* · p. 107

Suponha que o número de carros que passam por uma estrada vicinal possa ser considerada uma variável aleatória com
distribuição Poisson com taxa média de ocorrência de dois carros por dia.
A probabilidade de que, em um período de quatro dias, passem no máximo dois carros por essa estrada é, aproximadamente,
igual a
[Se precisar, use
,
,
,
]

- **A)** 0,012. ✅
- **B)** 0,054.
- **C)** 0,088.
- **D)** 0,102.
- **E)** 0,140.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> O enunciado informa que o número de carros segue uma distribuição de Poisson com parâmetro
>  carros por
> dia. Para um período de 4 dias, o parâmetro será:
> Questões Comentadas – FGV
> Distribuição de Poisson
> e
> =
> −2
> 0, 135 e
> =
> −4
> 0, 02 e
> =
> −6
> 0, 0025 e
> =
> −8
> 0, 0003
> λ
> ​ =
> 0
> 2
> λ = 4 × λ
> ​ =
> 0
> 4 × 2 = 8
>
> A probabilidade de passar no máximo 2 carros nesse período é a soma:
> Essas probabilidades são:
> E a soma é:
> Considerando
> , temos:

### Q30 · #4001328551 · FGV Auditor de Controle Externo - Estatística (TCE ES) 2022 · sem resposta

*Tribunal de Contas do Estado do Espírito Santo* · p. 109

O número de carros que passam por um posto de gasolina em meia hora pode ser modelado como uma variável aleatória X
com distribuição Poisson de taxa w = 2.
A probabilidade de X exceder a média é:

- **A)** 1 - 5e^-2; ✅
- **B)** 1 + 5e^-2;
- **C)** 5e^-2;
- **D)** 1 - 5e^-0,5;
- **E)** 5e^-0,5.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> O enunciado informa que X segue distribuição de Poisson com taxa
> , o que corresponde à média da
> distribuição, uma vez que
> .
> A probabilidade de X exceder a média pode ser calculada pela probabilidade complementar:
> Essas probabilidades são:
> λ = 5v
> X = 0
> P(X = 0) =
> ​ =
> 0!
> e
> .(5v)
> −5v
> 0
> e−5v
> e−5v
> λ = 2
> E(X) = λ
> P(X > 2) = 1 −P(X ≤2) = 1 −[P(X = 0) + P(X = 1) + P(X = 2)]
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
> .2
> −2
> 0
> e−2
>
> E a probabilidade desejada é:

### Q31 · #4001328335 · FGV Auditor de Controle Externo - Auditoria Governamental (TCE ES) 2022 · sem resposta

*Tribunal de Contas do Estado do Espírito Santo* · p. 110

A sobredispersão, isto é, a variância maior que a média, é uma característica de dados de contagem que não se adequam bem
à distribuição de Poisson. Suponha que os números de gols marcados por um jogador de futebol em dez temporadas tenham
sido:

3, 2, 8, 3, 12, 11, 17, 11, 15, 14.

A variância desse conjunto de dados é 19,34.

Sobre a razão R entre a variância observada e a variância esperada sob o modelo Poisson, é correto afirmar que:

- **A)** R > 2, indicando sobredispersão; ✅
- **B)** R > 1/2, sem indicação de sobredispersão;
- **C)** R < 1/2, indicando sobredispersão;
- **D)** R > 2, sem indicação de sobredispersão;
- **E)** R < 1/2, sem indicação de sobredispersão.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Na distribuição de Poisson, temos
> , ou seja, a média é igual à variância. Assim, para um
> conjunto de dados que siga uma distribuição de Poisson, espera-se que a variância seja igual a média.
> A média do conjunto de dados fornecido é:
> P(X = 1) =
> ​ =
> 1!
> e
> .2
> −2
> 1
> 2.e−2
> P(X = 2) =
> ​ =
> 2!
> e
> .2
> −2
> 2
> 2.e−2
> P(X > 2) = 1 −e
> + 2.e
> + 2.e
> =
> ( −2
> −2
> −2)
> 1 −5.e−2
> E(X) = Var(X) = λ
> =
> x
> ​ =
> n
> ​x
> ​
> ∑
> i
> ​ =
> 10
> 3 + 2 + 8 + 3 + 12 + 11 + 17 + 11 + 15 + 14
> ​ =
> 10
> 96
> 9,6
>
> O enunciado informa que R é a razão entre a variância observada e a variância esperada; e que a variância observada é
> igual a 19,34. Considerando que a variância esperada é igual à média
> , temos:
> Ou seja, a variância observada é mais do que o dobro da variância esperada, o que indica sobredispersão.

### Q33 · #4001012355 · FGV Analista de Pesquisa Energética - Economia de Energia (EPE) 2022 · sem resposta

*Empresa de Pesquisa Energética* · p. 112

Assinale a opção que apresente características da distribuição de Poisson.

- **A)** Ter função de probabilidade simétrica e ser adequada como modelo para eventos abundantes.
- **B)** Ter função de probabilidade simétrica e ser adequada como modelo para eventos abundantes.
- **C)** Ter média igual à variância e ser adequada como modelo para eventos raros. ✅
- **D)** Ter média maior do que a variância e ser adequada como modelo para eventos raros.
- **E)** Ter média maior do que a variância e ser adequada como modelo para eventos abundantes.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> A distribuição de Poisson é aplicável quando a probabilidade de sucesso é muito pequena
> , ou seja, para
> eventos raros, logo, as alternativas A e E estão erradas.
> Nessa distribuição, tanto a média quanto a variância são iguais ao parâmetro
> , logo, a alternativa D está errada e a
> alternativa C está certa.
> Em relação à alternativa B, a variável pode assumir qualquer valor inteiro positivo, não sendo uma distribuição
> simétrica.

### Q34 · #4001243937 · FGV Analista Judiciário - Área Administrativa - Estatístico (Poder Judiciário da União) 2022 · sem resposta

*Tribunal Regional do Trabalho do Maranhão (16ª Região)* · p. 113

Atenção: tabelas das distribuições Normal-padrão e t-Student encontram-se abaixo. Use-as, se precisar.
Distribuição t de Student
(p →0)
λ

Um exemplo de variável aleatória cuja distribuição de probabilidades é tal que a média é sempre igual a variância é a

- **A)** binomial.
- **B)** exponencial.
- **C)** uniforme discreta.
- **D)** hipergeométrica.
- **E)** Poisson. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> O enunciado pede a distribuição em que a média é sempre igual à variância. Na distribuição de Poisson (alternativa
> E), temos:
> Ou seja, a média e a variância são sempre iguais na distribuição de Poisson. Mas vejamos as demais alternativas.
> Para a distribuição binomial (A), a média e a variância são diferentes:
> E X
> ​ =
> (
> P o)
> λ
> V X
> ​ =
> (
> P o)
> λ
> E X
> ​ =
> (
> Bi)
> n × p
> V X
> ​ =
> (
> Bi)
> n × p × q
>
> Em relação à distribuição hipergeométrica (D), a média é igual à média da distribuição binomial e a variância é
> multiplicada pelo fator de correção:
> Assim, também temos média diferente de variância.
> Para a distribuição exponencial, a média e a variância também são diferentes:
> Em relação à distribuição uniforme discreta, a média e a variância são diferentes:

### Q36 · #4000899971 · FGV Auditor Fiscal Tributário (Pref Paulínia/SP) 2021 · sem resposta

*Prefeitura de Paulínia (SP)* · p. 117

Em 30 dias, um auditor autua a uma taxa média de 18 empreendimentos em decorrência de recolhimento de tributo a menor.
O valor esperado do número de dias em que esse auditor não autua nenhum empreendimento é de

- **A)** 18/30 e¹,⁶
- **B)** 30/18 e⁰,⁶
- **C)** 30/18 e¹,⁶
- **D)** 18/30 e⁻⁰,⁶
- **E)** 30 e⁻⁰,⁶ ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Segundo o enunciado, um auditor autua 18 empreendimentos em 30 dias. Logo, a média de autuações por dia:
> Seguindo a distribuição de Poisson, a probabilidade de o auditor não autuar um empreendimento (ou seja, autuar k =
> 0 empreendimento) em determinado dia é:
> Para calcular o número esperado de dias sem autuação, dentre 30 dias, consideramos uma distribuição binomial com n
> = 30 dias e probabilidade de sucesso
> :

## (sem heading) (13)

### Q2 · #4002019462 · FGV Engenheiro de Segurança do Trabalho (EBSERH) 2025 · sem resposta ⚠️ figura/fórmula

*Empresa Brasileira de Serviços Hospitalares* · p. 23

Em uma empresa, 4% dos empregados se ausentam a cada dia útil de trabalho, em média, em virtude de alguma virose.
P(Y ≤1) = 0,729 + 0,243 = 0,972
P(X ≤1) = P(X = 0) + P(X = 1)
P(X = k) = C
​ ×
n,k
p ×
k
qn−k
P(X = 0) = C
​ ×
3,0
0,4 ×
0
0,6 =
3
1 × 1 × 0,216 = 0,216
P(X = 1) = C
​ ×
3,1
0,4 ×
1
0,6 =
2
3 × 0,4 × 0,36 = 0,432
P(X ≤1) = 0,216 + 0,432 = 0,648 = 64,8%

Considere a hipótese de que todos os empregados têm igual probabilidade de adquirir virose em determinado dia, e consulte,
nos cálculos dessa questão, os valores da tabela a seguir.
Em um setor composto por 10 empregados, a probabilidade de pelo menos dois se ausentarem em um dia de trabalho, em
função de alguma virose, é de aproximadamente,

- **A)** 4,9%.
- **B)** 5,8%. ✅
- **C)** 6,4%.
- **D)** 7,3%.
- **E)** 8,2%.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> A probabilidade de pelo menos 2 empregados se ausentarem pode ser calculada como:
> Sabendo que X segue distribuição binomial, com
>  e probabilidade de sucesso (ausência por virose)
>  (logo, a probabilidade de fracasso é
> ), essas probabilidades são:
> P(X ≥2) = 1 −P(X < 2) = 1 −[P(X = 0) + P(X = 1)]
> n = 10
> p = 4% =
> 0,04
> 1 −p = 0,96
> P(X = k) = C
> ​ ×
> n,k
> p ×
> k
> (1 −p)n−k
> P(X = 0) = C
> ​ ×
> 10,0
> (0,04) ×
> 0
> (0,96)
> =
> 10
> 1 × 1 × 0,665 = 0,665
>
> Note que os resultados de
>  e
>  foram fornecidos na tabela. A soma é:
> E a probabilidade complementar é:
> E quanto à esperança dessa distribuição?
> Vamos considerar o experimento de lançar uma moeda 100 vezes. Quantos resultados “CARA”
> você espera? 50, certo? Qual é a intuição por trás desse valor?
> Se a probabilidade de sucesso é
>  e se estamos realizando esse experimento
>  vezes, espera-
> se que o número de sucessos obtidos mantenha essa proporção. Ou seja, o valor esperado é:
> Para o exemplo dos 3 lançamentos de uma moeda, temos
>  e
> . Então, o número de
> vezes que esperamos obter a face CARA é:
> Mas esse valor não é inteiro! Tudo bem! Algumas vezes obteremos mais CARAS, outras vezes
> menos, de modo que, em média, obteremos 1,5 CARA.
> E a variância da distribuição binomial? A sua fórmula é:
> Para esse mesmo exemplo, com
> , a variância é:
> E o desvio padrão é a raiz quadrada da variância:
> P(X = 1) = C
> ​ ×
> 10,1
> (0,04) ×
> 1
> (0,96) =
> 9
> 10 × 0,04 × 0,693 = 0,2772
> (0,96)10
> (0,96)9
> P(X < 2) = 0,665 + 0,2772 = 0,9422
> P(X ≥2) = 1 −0,9422 = 0,0578 ≅5,8%
> Esperança e Variância
> p
> n
> ​
> E X = n ×
> (
> )
> p
> ​
> p =
> ​2
> 1
> n = 3
> E(X) = n × p = 3 ×
> ​ =
> 2
> 1
> ​ =
> 2
> 3
> 1,5
> ​
> Var X = n ×
> (
> )
> p × q
> ​
> q =
> ​2
> 1
> V (X) = n × p × q = 3 ×
> ​ ×
> 2
> 1
> ​ =
> 2
> 1
> ​ =
> 4
> 3
> 0,75
> DP X =
> (
> )
> ​
> n × p × q
>
>
> ​
> A combinação de
>  elementos, dentre
> , é igual à combinação de
>  elementos, dentre :
> .
> Ou seja, o número de maneiras de obter 0 sucesso é igual ao de
> obter
>  sucessos; o número de maneiras de obter 1 sucesso é igual
> ao de obter
>  sucessos; etc.
> Assim, se tivermos
> , a probabilidade de obter 0 sucesso será
> igual à probabilidade de obter
>  sucessos; a probabilidade de obter
> 1 sucesso será igual à de
>  sucessos etc.
> Portanto, temos uma distribuição simétrica se
> , isto é, se
> , conforme ilustrado a seguir.
> Quando a probabilidade de sucesso for maior
> , teremos
> uma distribuição assimétrica negativa, conforme ilustrado a seguir.
> Analogamente, quando a probabilidade de sucesso for menor
> , teremos uma distribuição assimétrica positiva, conforme
> ilustrado a seguir.
> k
> n
> n −k
> n C
> ​ =
> n,k
> C
> ​
> n,n−k
> n
> […]

### Q5 · #4002377287 · FGV Auditor Estadual de Controle - Contabilidade Pública e Finanças (CGE SP) 2025 · sem resposta ⚠️ fórmula/texto misturado

*Controladoria-Geral do Estado de São Paulo* · p. 34

Texto de apoio 
Em uma população muito grande, sabe-se que 20% dos eleitores votaram no candidato A nas últimas eleições.
Enunciado
Se seis eleitores dessa população forem aleatoriamente sorteados, a probabilidade de que 2 tenham votado em A nas últimas
eleições é aproximadamente igual a

- **A)** 0,12.
- **B)** 0,20.
- **C)** 0,25. p = 10% = 0,1 q = 1 −p = 0,9 n = 4 P(X = k) = C ​ × n,k p × k (1 −p)n−k P(X = 2) = C ​ × 4,2 0,1 × 2 0,92 C ​ = 4,2 ​ = (4 −2)! × 2! 4! ​ = 2! × 2 4 × 3 × 2! 6 P(X = 2) = 6 × 0,01 × 0,81 = 0,0486 ≅4,9% ✅
- **D)** 0,32.
- **E)** 0,37.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Nessa população, os eleitores podem votar no candidato A (que corresponde ao sucesso) ou não (que corresponde ao
> fracasso). Considerando que a população é muito grande, podemos considerar que as pessoas sorteadas para a
> amostra são eventos independentes.
> Portanto, temos uma distribuição binomial, em que a probabilidade de sucesso (proporção de eleitores que votam em
> A) é
>  (logo, a probabilidade de fracasso é
> ) e o número de pessoas sorteadas para a
> amostra é
> .
> A probabilidade de encontrar 2 sucessos na amostra é dada por:
> A combinação é:
> E a probabilidade desejada é:

### Q6 · #4002122547 · FGV Analista Judiciário - Área Apoio Especializado - Especialidade Estatística (Poder Judiciário da União) 2025 · sem resposta ⚠️ fórmula

*Tribunal Regional do Trabalho de Mato Grosso do Sul (24ª Região)* · p. 35

Em uma população muito grande, 20% das pessoas torcem pelo Flamengo.
Se quatro pessoas dessa população forem sorteadas ao acaso, a probabilidade de que ao menos duas torçam pelo Flamengo
é aproximadamente igual a
p = 20% = 0,2
q = 1 −p = 0,8
n = 6
P(X = k) = C
​ ×
n,k
p ×
k
(1 −p)n−k
P(X = 2) = C
​ ×
6,2
0,2 ×
2
0,84
C
​ =
6,2
​ =
(6 −2)! × 2!
6!
​ =
4! × 2
6 × 5 × 4!
15
P(X = 2) = 15 × 0,04 × 0,4096 = 0,24576 ≅0,25

- **A)** 15%.
- **B)** 18%. ✅
- **C)** 24%.
- **D)** 30%.
- **E)** 36%.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Nessa população, as pessoas podem torcer para o Flamengo (que corresponde ao sucesso) ou não (que corresponde
> ao fracasso). Considerando que a população é muito grande, podemos considerar que as pessoas sorteadas para a
> amostra são eventos independentes.
> Portanto, temos uma distribuição binomial, em que a probabilidade de sucesso (proporção de pessoas que torcem para
> o Flamengo) é
>  (logo, a probabilidade de fracasso é
> ) e o número de pessoas
> sorteadas para a amostra é
> .
> A probabilidade de encontrar pelo menos 2 sucessos na amostra pode ser calculada como:
> Considerando a distribuição binomial, essas probabilidades são:
> E a probabilidade desejada é:
> p = 20% = 0,2
> q = 1 −p = 0,8
> n = 4
> P(X ≥2) = 1 −P(X < 2) = 1 −[P(X = 0) + P(X = 1)]
> P(X = k) = C
> ​ ×
> n,k
> p ×
> k
> (1 −p)n−k
> P(X = 0) = C
> ​ ×
> 4,0
> 0,2 ×
> 0
> 0,8 =
> 4
> 1 × 1 × 0,4096 = 0,4096
> P(X = 1) = C
> ​ ×
> 4,1
> 0,2 ×
> 1
> 0,8 =
> 3
> 4 × 0,2 × 0,512 = 0,4096
> P(X ≥2) = 1 −(0,4096 + 0,4096) = 1 −0,8192 = 0,1808 ≅18%

### Q11 · #4001377811 · FGV Analista Econômico Financeiro - Gestão Estatística (BANESTES) 2023 · sem resposta ⚠️ fórmula

*Banco do Estado do Espírito Santo* · p. 43

O Comitê organizador de um congresso científico contratou 5 hotéis da cidade onde vai se realizar esse evento para
hospedar os 1.000 congressistas inscritos. Cada um desses hotéis só tem quartos individuais e só poderá hospedar os
participantes do congresso durante o período do evento. Cada congressista escolherá de forma aleatória para qual dos 5
hotéis vai se dirigir. O Hotel H é um desses 5 hotéis e tem capacidade para acomodar
210 pessoas. Para facilitar, informam-se a seguir as probabilidades de que uma variável aleatória X seja menor ou igual a k,
para alguns valores de k, em que X tem distribuição Binomial (n,p), com n = 1000 e p = 1/5.
P(X = k) = C
​ ×
n,k
p ×
k
qn−k
n = 10
p = 0,5
q = 1 −p = 0,5
P(X = 6) = C
​ ×
10,6
0,5 ×
6
0,54
C
​ =
10,6
​ =
(10 −6)! × 6!
10!
​ =
4! × 6!
10 × 9 × 8 × 7 × 6!
​ =
4 × 3 × 2
10 × 9 × 8 × 7
10 × 3 × 7 = 210
P(X = 6) = 210 × 0,5
≅
10
0,2
0,5
=
10
​
=
(2
1)
10
​
1024
1
P(X = 6) =
​ ≅
1024
210
0,2

Sobre a probabilidade p de que o Hotel H consiga acomodar todos os congressistas que o procurarem, é correto afirmar que
o valor de p está entre

- **A)** 0,519 e 0,642.
- **B)** 0,642 e 0,751.
- **C)** 0,751 e 0,839. ✅
- **D)** 0,839 e 0,903.
- **E)** 0,903 e 0,946.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> A probabilidade de o hotel H ser capaz de acomodar todos os congressistas que o procurarem, corresponde à
> probabilidade de o número de congressistas que o procuram ser menor ou igual à sua capacidade, que é de 210
> pessoas.
> Considerando que há 1000 congressistas que escolhem cada um dos 5 hotéis aleatoriamente, então, a variável que
> representa o número de congressistas que procuram o hotel H segue uma distribuição binomial com
>  e
> .
> Em atenção à tabela fornecida, referente a essa distribuição, sabemos que a probabilidade
>  está entre
>  e
> , logo:

### Q14 · #4001243793 · FGV Analista Judiciário - Área Administrativa - Estatístico (Poder Judiciário da União) 2022 · sem resposta ⚠️ fórmula

*Tribunal Regional do Trabalho do Maranhão (16ª Região)* · p. 46

Atenção: tabelas das distribuições Normal-padrão e t-Student encontram-se abaixo. Use-as, se precisar.
Distribuição t de Student
P(X > 5) = P(X = 6) + P(X = 7) + P(X = 8)
P(X = k) = C
​ ×
n,k
p ×
k
qn−k
P(X = 6) = C
​ ×
8,6
​
×
(2
1)
6
​
=
(2
1)
2
​ ×
(8 −6)! × 6!
8!
​
=
(2
1)
8
​ ×
2! × 6!
8 × 7 × 6!
​
=
(2
1)
8
28 ×
​
(2
1)
8
P(X = 7) = C
​ ×
8,7
​
×
(2
1)
7
​
=
(2
1)
1
​ ×
(8 −7)! × 7!
8!
​
=
(2
1)
8
​ ×
1! × 7!
8 × 7!
​
=
(2
1)
8
8 ×
​
(2
1)
8
P(X = 8) = C
​ ×
8,8
​
×
(2
1)
6
​
=
(2
1)
2
​ ×
(8 −8)! × 8!
8!
​
=
(2
1)
8
1 ×
​
(2
1)
8
P(X > 5) = 28 ×
​
+
(2
1)
8
8 ×
​
+
(2
1)
8
1 ×
​
=
(2
1)
8
37 ×
​
=
(2
1)
8
​ ≅
256
37
14,4%

Uma moeda honesta será lançada 10 vezes. Se X é o número de caras observadas, então a variância de X vale

- **A)** 1,0.
- **B)** 1,5.
- **C)** 2,0.
- **D)** 2,5. ✅
- **E)** 3,0.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Sendo X o número de CARAS observadas (sucessos) em 10 lançamentos de uma moeda honesta (ensaios
> independentes), temos uma distribuição binomial, com n=10 lançamentos e probabilidade de sucesso p=0,5, sendo a
> probabilidade de fracasso: q = 1 - p = 0,5. A variância da distribuição binomial é:

### Q16 · #4001016692 · FGV Analista de Pesquisa Energética - Petróleo/Exploração e Produção (EPE) 2022 · sem resposta ⚠️ fórmula/texto misturado

*Empresa de Pesquisa Energética* · p. 48

Em uma vila, 10% das pessoas são canhotas. Se, nessa vila, seis pessoas forem aleatoriamente escolhidas, com reposição (de
modo que uma mesma pessoa pode ser escolhida mais de uma vez), então a probabilidade de que, no máximo, duas sejam
canhotas é aproximadamente igual a

- **A)** 0,52.
- **B)** 0,64.
- **C)** 0,87.
- **D)** 0,90. P(X > 3) = P(X = 4) + P(X = 5) P(X = 4) = C ​ × 5,4 0,6 × 4 0,4 = 1 5 × 0,1296 × 0,4 = 0,2592 P(X = 5) = C ​ × 5,5 0,6 × 5 0,4 = 0 1 × 0,07776 × 1 = 0,0776 P(X > 3) = P(X = 4) + P(X = 5) = 0,2592 + 0,0776 ≅0,337
- **E)** 0,98. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> A probabilidade de no máximo 2 pessoas, dentre 6, serem canhotas é a soma:
> Como as extrações são feitas com reposição, elas são independentes, logo, temos uma variável com distribuição
> binomial, em que a probabilidade de sucesso é
>  e, portanto, a probabilidade de fracasso é
> :
> A combinação
>  é:
> Assim, a probabilidade de obter 2 sucessos é:
> E a soma é:

### Q17 · #4001013086 · FGV Analista de Pesquisa Energética - Gás e Bioenergia (EPE) 2022 · sem resposta ⚠️ fórmula

*Empresa de Pesquisa Energética* · p. 49

Em uma população, 50% das pessoas já tiveram diagnóstico de Covid-19. Se oito pessoas dessa população forem sorteadas
com reposição, (ou seja, uma mesma pessoa pode ser sorteada mais de uma vez), a probabilidade de que, das oito, ao menos
seis já tenham sido diagnosticadas com Covid-19 é, aproximadamente, igual a

P(X ≤2) = P(X = 0) + P(X = 1) + P(X = 2)
p = 10% = 0,1
q = 1 −
p = 0,9
P(X = k) = C
​ ×
n,k
p ×
k
qn−k
P(X = 0) = C
​ ×
6,0
0,1 ×
0
0,9 =
6
1 × 1 × 0,9 ≅
6
0,53
P(X = 1) = C
​ ×
6,1
0,1 ×
1
0,9 =
5
6 × 0,1 × 0,9 ≅
5
0,35
P(X = 2) = C
​ ×
6,2
0,1 ×
2
0,94
C
​
6,2
C
​ =
6,2
​ =
(6 −2)! × 2!
6!
​ =
4! × 2
6 × 5 × 4!
15
P(X = 2) = 15 × 0,01 × 0,9 ≅
4
0,10
P(X ≤2) = 0,53 + 0,35 + 0,10 = 0,98

- **A)** 14,5%. ✅
- **B)** 20,5%.
- **C)** 25,0%.
- **D)** 30,5%.
- **E)** 35,0%.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> A probabilidade de pelo menos 6 pessoas, dentre 8, terem sido diagnosticadas com COVID é a soma:
> Como os sorteios são feitas com reposição, eles são independentes, logo, temos uma variável com distribuição
> binomial, em que a probabilidade de sucesso é
>  e, portanto, a probabilidade de fracasso é
> :
> A combinação
>  é:
> Assim, a probabilidade de obter 6 sucessos é:
> E as demais probabilidades são:
> E a soma é:

### Q18 · #4001067254 · FGV Analista Judiciário - Área Apoio Especializado - Estatística (TJDFT) 2022 · sem resposta ⚠️ fórmula

*Tribunal de Justiça do Distrito Federal e dos Territórios* · p. 51

Tabelas para consulta
Tabela da distribuição t-student
E(X) = n × p
Var(X) = n × p × q
q
​ =
E(X)
Var(X)
​ =
n × p
n × p × q
q
E(X) = 20
Var(X) = 4
​ =
E(X)
Var(X)
q =
​ =
20
4
​5
1
p = 1 −q = 1 −
​ =
5
1
​5
4
E(X) = n ×
​ =
5
4
20
n =
​ =
4
100
25

Tabela da distribuição Qui-quadrado
Tabela da distribuição Normal padrão

O Tribunal de Justiça de uma determinada Unidade da Federação almeja analisar o perfil socioeconômico das pessoas
integrantes do polo ativo das 1.000 ações de família distribuídas em uma determinada Comarca. Dessas 1.000 demandas, 600
são julgadas pela 1ª Vara de Família e 400 pela 2ª Vara de Família.
Para isso, seleciona-se uma amostra aleatória simples, com reposição, de 100 ações.
A probabilidade de ocorrer a extração de exatamente k, (k<100) ações da 1ª Vara entre as 100 ações selecionadas, é:

- **A)**  ✅
- **B)** 
- **C)** 
- **D)** 
- **E)** 

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> O enunciado informa que as demandas são julgadas pela 1ª Vara ou pela 2ª Vara; e que será selecionada uma amostra
> de 100 processos, com reposição. Pelo fato de haver reposição, temos extrações independentes, o que caracteriza
> uma distribuição binomial, no caso, com n = 100.
>
> A probabilidade de sucesso (1ª Vara) corresponde à razão entre o número de processos da 1ª Vara e o número total de
> processos:
> E a probabilidade de fracasso (2ª Vara) corresponde à razão entre o número de processos da 2ª Vara e o número total
> de processos (que é complementar à probabilidade de sucesso):
> Em uma distribuição binomial, a probabilidade de encontrar k sucessos é dada por:
> Sendo
>  e
> , temos:
> Para encontrar a resposta da questão, precisamos considerar que
>  (outra forma de representar a
> combinação), bem como segregar o numerador do denominador das frações:
> Por fim, precisamos considerar que para multiplicar potências de mesma base, somamos os expoentes:

### Q21 · #1847507910 · FGV Especialidade Ciências Contábeis (Pref Salvador/BA) 2017 · sem resposta ⚠️ fórmula

*Prefeitura de Salvador (BA)* · p. 64

Abel tem uma moeda que dá “cara” com probabilidade 1/2  e Breno tem uma moeda que dá “cara” com probabilidade 1/3.
Abel e Breno lançam suas respectivas moedas, alternadamente. O primeiro que obtiver “cara”, ganha. Abel é o primeiro a
lançar, e os lançamentos são todos independentes.
A probabilidade de Abel ganhar no seu terceiro lançamento é de:

- **A)** 
- **B)** 
- **C)** 
- **D)** 
- **E)**  ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> A probabilidade de Abel, que é o primeiro a lançar, ganhar em seu 3º lançamento corresponde a ele obter CARA
> exatamente em seu 3º lançamento E Breno obter COROA em seus 1º e 2º lançamentos.
> p = 0,02
> q = 1 −p = 0,98
> P(X = k) = q
> ×
> k−1
> p
> P(X = 3) = 0,98 ×
> 2
> 0,02
>
> O enunciado informou que a probabilidade de Abel obter CARA (sucesso) é
> , logo a probabilidade de obter
> COROA (fracasso) é complementar
> .
> Assim, a probabilidade de Abel obter CARA (sucesso) exatamente no 3º lançamento corresponde a uma distribuição
> geométrica com
> :
> O enunciado informou que a probabilidade de Breno obter CARA (sucesso) é
> , logo a probabilidade de obter
> COROA (fracasso) é complementar
> .
> Assim, a probabilidade de Breno obter COROA no 1º E 2º lançamentos é:
> Portanto, a probabilidade de Abel ganhar no 3º lançamento corresponde à interseção desses 2 eventos (produto das
> probabilidades):

### Q26 · #4001067261 · FGV Analista Judiciário - Área Apoio Especializado - Estatística (TJDFT) 2022 · sem resposta ⚠️ fórmula

*Tribunal de Justiça do Distrito Federal e dos Territórios* · p. 84

Tabelas para consulta
Tabela da distribuição t-student
k = 2
P(X = 2) =
​
​
(30
3 )
​
​
(5
2) (25
1 )
​
=
(5
2)
​ =
(5 −2)! × 2!
5!
​ =
3! × 2
5 × 4 × 3!
10
​
=
(25
1 )
​ =
(25 −1)! × 1!
25!
​ =
24! × 1
25 × 24!
25
​
=
(30
3 )
​ =
(30 −3)! × 3!
30!
​ =
27! × 3!
30 × 29 × 28 × 27!
​ =
3 × 2
30 × 29 × 28
10 × 29 × 14
P(X = 2) =
​ =
10 × 29 × 14
10 × 25
​ ≅
406
25
0,06

Tabela da distribuição Qui-quadrado
Tabela da distribuição Normal padrão
A Vara Cível de determinada comarca realiza 200 audiências por mês. No mês passado, em 120 audiências o autor era
assistido pela Defensoria Pública e, nas outras 80 audiências restantes, o demandante esteve representado por advogado
particular. Sorteiam-se, aleatoriamente e sem reposição, 80 audiências desse último mês.
O número mais provável de audiências em que atuam os defensores públicos é de:

- **A)** 48; ✅
- **B)** 49;
- **C)** 50;
- **D)** 51;
- **E)** 52.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Nessa questão, a população de 200 audiências é segregada em assistência por Defensoria Pública (sucesso) e por
> advogado particular (fracasso).
> Considerando que uma amostra de 80 audiências é extraída sem reposição, concluímos que as extrações são
> dependentes, o que caracteriza uma distribuição hipergeométrica.
> A média (ou esperança) dessa distribuição é dada por:
> A probabilidade de sucesso é a razão entre o número de audiências em que o autor é assistido pela Defensoria Pública
> (120) e o número total de audiências no mês (200):
> Sabendo que o tamanho da amostra é n = 80, a esperança é:

### Q32 · #4001080541 · FGV Analista de Dados e Pesquisas (MP SC) 2022 · sem resposta ⚠️ fórmula

*Ministério Público do Estado de Santa Catarina* · p. 111

A procura diária de conserto de celulares numa assistência técnica é uma variável aleatória cuja função de probabilidade é
dada por 𝑓(𝑥) =
, para valores de 𝑥 = 0, 1, 2, …
=
x
9,6
R =
​ =
Var_esp
Var_obs
​ >
9,6
19,6
2
λ

A probabilidade de, em determinado dia, a procura de conserto de celulares ser inferior à variância da distribuição é:

- **A)** 𝑒⁻³;
- **B)** 3𝑒⁻³;
- **C)** 5,5𝑒⁻³;
- **D)** 8,5𝑒⁻³; ✅
- **E)** 9𝑒⁻³.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Pela função de probabilidade fornecida no enunciado, verificamos que a variável segue distribuição de Poisson, com
> parâmetro
> .
> Para essa distribuição, a variância é igual ao parâmetro, logo, a probabilidade de a variável ser inferior ao parâmetro
> corresponde à soma:
> Essas probabilidades são dadas por:
> E a soma é:

### Q35 · #4001243853 · FGV Analista Judiciário - Área Administrativa - Estatístico (Poder Judiciário da União) 2022 · sem resposta ⚠️ fórmula

*Tribunal Regional do Trabalho do Maranhão (16ª Região)* · p. 115

Atenção: tabelas das distribuições Normal-padrão e t-Student encontram-se abaixo. Use-as, se precisar.
Distribuição t de Student
E X
​ =
(
Hg)
n × p
V X
​ =
(
Hg)
n × p × q ×
​
N −1
N −n
E X
​ =
(
Ex)
​λ
1
V X
​ =
(
Ex)
​
λ2
1
E X
​ =
(
U)
​
2
a + b
V X
​ =
(
U)
​
12
(b −a)2

Suponha que um processo Poisson esteja ocorrendo no tempo a uma taxa média de 0,5/min. Usando e⁻⁰,²⁵ = 0,7788, a
probabilidade de que ocorra um acontecimento num intervalo de 30s é, aproximadamente, igual a

- **A)** 0,104.
- **B)** 0,195. ✅
- **C)** 0,256.
- **D)** 0,348.
- **E)** 0,360.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> O enunciado informa que o processo segue distribuição de Poisson com parâmetro
>  por minuto.
> O parâmetro para 30 segundos (meio minuto) é a metade:
> A probabilidade de ocorrer k = 1 acontecimento nesse intervalo é:
> λ
> ​ =
> 0
> 0,5
> λ =
> ​ =
> 2
> λ
> ​0
> ​ =
> 2
> 0,5
> 0,25
> P(X = k) =
> ​
> k!
> e
> × λ
> −λ
> k
>
> Considerando que
> :

### Q37 · #1947224802 · FGV Analista Técnico - Estatística (MP BA) 2017 · sem resposta ⚠️ fórmula

*Ministério Público do Estado da Bahia* · p. 117

Suponha que o número de denúncias oferecidas por mês (30 dias) pelo Ministério Público seja uma variável aleatória discreta
com distribuição de Poisson, com parâmetro 𝞴 = 12.
P(X = 1) =
​ =
1!
e
× 0,25
−0,25
1
0,25.e−0,25
e
=
−0,25
0,7788
P(X = 1) = 0,25 × 0,7788 = 0,1947 ≅0,195
λ =
​ =
30
18
0,6
P(X = 0) =
​ =
0!
e
× 0,6
−0,6
0
​ =
1
e
× 1
−0,6
e−0,6
p = e−0,6
E(X) = n × p = 30 × e−0,6

Se até o 10º dia de certo mês já tenham sido oferecidas três denúncias, a probabilidade de que até o final do mês (+20 dias)
se tenham acumulado exatamente seis denúncias é igual a:

- **A)** 
- **B)** 
- **C)** 
- **D)**  ✅
- **E)** 

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> A probabilidade de uma distribuição de Poisson é dada por:
> Se já foram oferecidas 3 denúncias em 10 dias, a probabilidade de acumular 6 denúncias no total dos 30 dias
> corresponde à probabilidade de serem oferecidas 3 denúncias nos 20 dias restantes.
> Sabendo que a média é de 12 denúncias a cada 30 dias, então em 20 dias, a média de denúncias será de:
> Assim, a probabilidade de haver k = 3 denúncias nesse período é:
> |k e y -ite m-1| 10.7 Distribuição Binomial Negativa
> A distribuição binomial negativa ou distribuição de Pascal estuda o número de ensaios de
> Bernoulli necessários para se obter
>  sucessos.
> P(X = k) =
> ​
> k!
> e
> × λ
> −λ
> k
> λ =
> ​ ×
> 30
> 20
> 12 =
> ​ =
> 3
> 2 × 12
> 8
> P(X = 3) =
> ​ =
> 3!
> e
> × 8
> −8
> 3
> ​.e
> 3!
> (8)3
> −8
> 
> Para assistir ao vídeo correspondente, acesse o LDI.
> Distribuição Binomial Negativa
> k
>
> Vamos utilizar um exemplo para ilustrar melhor essa diferença. Vamos supor que o ensaio de
> Bernoulli seja o lançamento de uma moeda, e que o sucesso corresponda à face CARA.
> Se definirmos que vamos jogar a moeda 10 vezes para estudar quantos sucessos obtemos,
> temos uma distribuição binomial (original); se definirmos que vamos jogar a moeda até
> obtermos 5 sucessos, temos uma distribuição binomial negativa.
> A probabilidade de realizarmos
>  ensaios para obter  sucessos é dada por:
> Para o nosso exemplo de lançamento da moeda, a probabilidade de obter CARA (sucesso) em
> um único lançamento é
>  e de obter COROA é
> . Assim, a
> probabilidade de obtermos
>  sucessos em
>  lançamentos é:
> A combinação
>  é igual a:
> Então, a probabilidade
>  é:
> O que muda, em relação à fórmula da binomial (original), são os parâmetros da combinação:
> enquanto na binomial (original) a combinação é de
> , na binomial negativa, a combinação é
> ​
> Enquanto a binomial (original) estuda o número de sucessos (
> ) obtidos em
>  ensaios de Bernoulli, com
>  fixo; a binomial
> negativa estuda o número de ensaios (
> ) necessários para se
> obter  sucessos, com  fixo.
> X =
> k
> n
> n
> X = x
> k
> k
> ​
> X = n
> k
> ​
> P(X = x) =
> ​
> p .q
> (x −1
> k−1 )
> k
> x−k
> ​
> p = 0,5
> q = 1 −p = 0,5
> k = 5
> x = 8
> P(X = 8) =
> ​
> 0,5 .0,5
> =
> (8 −1
> 5 −1)
> 5
> 8−5
> ​
> 0,5 .0,5 =
> (7
> 4)
> 5
> 3
> ​
> 0,5
> (7
> 4)
> 8
> ​
> (7
> 4)
> ​
> =
> (7
> 4)
> ​ =
> (7 −4)! × 4!
> 7!
> ​ =
> 3! × 4!
> 7 × 6 × 5 × 4!
> ​ =
> 3 × 2
> 7 × 6 × 5
> 7 × 5 = 35
> P(X = 8)
> P(X = 8) = 35 × 0,5 ≅
> 8
> 0,137
> ​
> (n
> k)
>
> de
> .
> Para o nosso exemplo, em vez de termos a combinação
> , como seria o caso para
> a distribuição binomial, temos a combinação
> .
> Essa diferença ocorre porque, na distribuição binomial negativa, a última tentativa será
> necessariamente o
> […]

## Distribuições Discretas (2)

### Q28 · #4001041611 · FGV Auditor Fiscal de Tributos Estaduais (SEFAZ AM) 2022 · sem resposta

*Secretaria de Estado da Fazenda do Amazonas* · p. 104

Suponha que o número de carros que chega a uma praça de pedágio siga uma distribuição Poisson, com uma média de 2
carros por minuto.
A probabilidade de que, num intervalo de 2 minutos, passe no máximo um carro é aproximadamente igual a
[use e⁻⁴ = 0,0183]

- **A)** 0,09. ✅
- **B)** 0,12.
- **C)** 0,17.
- **D)** 0,20.
- **E)** 0,22.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> O enunciado informa que a média é de 2 carros por minuto e pede a probabilidade associada a um tempo de 2
> minutos. O primeiro passo é calcular a média de carros a cada 2 minutos:
> S −X = X + Y + Z −X = Y + Z
> λ
> ​ =
> S−X
> λ
> ​ +
> Y
> λ
> ​ =
> Z
> 2 + 3 = 5
>
> A probabilidade de passar no máximo um carro, ou seja, 0 ou 1 carro é a soma:
> A probabilidade da distribuição de Poisson é dada por:
> Para k = 0, sendo
> , temos:
> Para k = 1, temos:
> E a soma é:
> Sendo
> , temos:

### Q38 · #4001015509 · FGV Analista de Pesquisa Energética - Petróleo/Abastecimento (EPE) 2022 · sem resposta

*Empresa de Pesquisa Energética* · p. 124

Sabe-se que sempre que um consumidor vai a um supermercado, a probabilidade de ele comprar um determinado item é de
20%. Suponha que se deseja saber a probabilidade desse consumidor ter que ir ao supermercado 10 vezes para que ele
compre o referido item metade das vezes.

A distribuição de probabilidade mais apropriada para modelar esse problema é a

- **A)** binomial.
- **B)** geométrica.
- **C)** binomial negativa. ✅
- **D)** Poisson.
- **E)** hipergeométrica.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> A distribuição que estuda o número de ensaios necessários para obter
>  sucessos (no caso,
> ) é a distribuição
> binomial negativa.
> ​
> Distribuição Binomial Negativa
> ​
> Número de Ensaios de Bernoulli até o -ésimo sucesso
> Esperança:
> ; Variância:
> ​
> (p, k)
> k
> P X = k =
> (
> )
> ​
> p .q
> (x −1
> k−1 )
> k
> x−k
> E(X) =
> ​p
> k
> V (X) =
> ​
> p2
> q.k
> ​
> k
> k = 5

## Mapa de headings

Lido pelo simulado-banco, banco-questoes e bloco-banco (coluna Ref. TEC = #id da questão).

| # | Heading | Ref. TEC | Como |
| --- | --- | --- | --- |
| 1 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4000874121 | página |
| 3 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4000991064 | órgão+ano+p. |
| 4 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4002271760 | página |
| 7 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4002290666 | página |
| 8 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4001928510 | página |
| 9 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4001425902 | página |
| 10 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4001888778 | página |
| 12 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4001336039 | página |
| 13 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4001301501 | página |
| 15 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4000971563 | página |
| 19 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4000874188 | página |
| 20 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #62120919 | página |
| 22 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #62132305 | página |
| 23 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4001361268 | página |
| 24 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4001243940 | página |
| 25 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4000874030 | página |
| 27 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #59326859 | página |
| 28 | [[P1 - Estatística#Distribuições Discretas]] | #4001041611 | curadoria |
| 29 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4002122546 | página |
| 30 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4001328551 | página |
| 31 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4001328335 | página |
| 33 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4001012355 | página |
| 34 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4001243937 | página |
| 36 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | #4000899971 | página |
| 38 | [[P1 - Estatística#Distribuições Discretas]] | #4001015509 | curadoria |
