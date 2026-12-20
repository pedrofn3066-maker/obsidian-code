---
tipo: caderno-estrategia
data: 2026-12-20
idCaderno: 993900179
caderno: "Estratégia RFB · 8. Probabilidade"
materia: Estatística
questoes: 62
banca: "FGV"
bancas: {"FGV": 62}
ano_min: 2017
ano_max: 2025
fiscal_pct: 19
fonte: "inbox/RFB/Estatistica/md/8. Probabilidade.md"
pontos: "[[Questoes/Cadernos/Estatística/Estratégia RFB - 8. Probabilidade]]"
---
# Caderno — Estratégia RFB · 8. Probabilidade

Questões FGV do PDF do curso (`inbox/RFB/Estatistica/md/8. Probabilidade.md`), gravadas por `PY/estrategia-caderno.py`. Não edite à mão: regerar sobrescreve. Gabarito do próprio PDF. O heading de cada questão está na tabela do fim (o /simulado e o /caderno só sorteiam as que estão nela; ⚠️ = depende de figura ou tem fórmula quebrada na extração, fora da tabela).

Questões: 62. No mapa de headings: 37.

## Problemas Introdutórios de Probabilidade: Eventos Equiprováveis e Abordagem Frequentista (16)

### Q1 · #4001313896 · FGV Professor de Ensino Fundamental II e Médio - Matemática (Pref São Paulo/SP) 2022 · sem resposta

*Prefeitura de São Paulo (SP)* · p. 8

Considere o seguinte experimento aleatório: de uma caixa contendo 5 bolas verdes e 5 bolas laranjas, retiram-se em
sequência e sem reposição 3 bolas da caixa, observando-se, a cada retirada, a cor da bola.
O número de elementos do espaço amostral dessa experiência é

- **A)** 15
- **B)** 12
- **C)** 9
- **D)** 8 ✅
- **E)** 4

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> O número de elementos do espaço amostral desse experimento corresponde ao número de maneiras de tirar 3 bolas,
> em sequência, da caixa, que contém bolas verdes e laranjas. As possibilidades são:
> Todas as bolas verdes: 1 possibilidade;
> Uma bola laranja e as demais verdes: como a ordem da retirada importa, há 3 possibilidades, pois a bola laranja
> pode ser a primeira, a segunda ou a terceira retirada;
> Uma bola verde e as demais laranjas: similarmente, há 3 possibilidades, pois a bola verde pode ser a primeira, a
> segunda ou a terceira retirada;
> Todas as bolas laranjas: 1 possibilidade.
> Assim, o número de elementos do Espaço Amostral é a soma dessas possibilidades:
> 8.2 Definições de Probabilidade
> Conceitos Iniciais
> n = 1 + 3 + 3 + 1 = 8
> 
> Para assistir ao vídeo correspondente, acesse o LDI.
> Definições de Probabilidade
>
> A probabilidade representa as chances de um evento ocorrer. Agora, veremos como ela pode
> ser calculada.
> A principal definição é a clássica, que veremos primeiro. Porém, em alguns casos, ela não pode
> ser utilizada, sendo necessário recorrer à definição frequentista de probabilidade, que veremos
> em seguida.
> Sendo U o Espaço Amostral, a probabilidade de ocorrer o evento A é, pela definição clássica:
> Ou seja, a probabilidade de um evento é a razão entre o número de elementos do Evento,
> , e o número de elementos do Espaço Amostral,
> .
> Por exemplo, no lançamento de 2 moedas, o Espaço Amostral (U
> ) é:
> U
>  = {(CARA, CARA), (CARA, COROA), (COROA, CARA), (COROA, COROA)}
> E o número de elementos desse Espaço Amostral é:
> n(U
> ) = 4
> O evento em que ambas as moedas fornecem o mesmo resultado, que vamos chamar de A, é
> o subconjunto:
> A = {(CARA, CARA), (COROA, COROA)}
> E o número de elementos do evento A é:
> n(A) = 2
> Portanto, a probabilidade de o evento A ocorrer é:
> Também podemos dizer que a probabilidade é a razão entre o número de casos favoráveis ao
> evento e o número de casos totais:
> Definição Clássica
> ​
> ​
> P(A) =
> ​
> n(U)
> n(A)
> ​
> n(A)
> n(U)
> ​
> 2M
> ​
> 2M
> ​
> 2M
> P(A) =
> ​ =
> n(U
> ​)
> 2M
> n(A)
> ​ =
> 4
> 2
> 0,5
> P =
> ​
> n mero de casos totais
> uˊ
> n mero de casos favor veis
> uˊ
> aˊ

### Q4 · #4001947353 · FGV Auditor Substituto de Conselheiro (TCE RR) 2025 · sem resposta

*Tribunal de Contas do Estado de Roraima* · p. 24

Uma caixa contém nove cartões com as nove letras da palavra MARAVILHA. Cada cartão apresenta uma das letras (a letra A é
a única que aparece repetida; há três cartões com a letra A).

Retiram-se aleatoriamente, em sequência e sem reposição, dois cartões da caixa.

A probabilidade de que sejam retiradas duas vogais diferentes é

- **A)** 4/9.
- **B)** 2/9.
- **C)** 1/27.
- **D)** 1/24.
- **E)** 1/12. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Vamos calcular essa probabilidade pela razão entre o número de casos favoráveis e o número total de casos possíveis.
> Para retirar duas vogais diferentes, precisamos retirar um "A" e um "I". Como há 3 cartões com a letra A, há 3
> possibilidades de isso ocorrer:
> E o número total de casos possíveis corresponde à retirada de quaisquer 2 cartões, dentre 9. Como a ordem não
> importa, temos a combinação de 9 escolhe 2:
> A probabilidade é a razão entre esses resultados:

### Q7 · #4001425820 · FGV Analista Judiciário - Área Apoio Especializado - Estatística (TJ SE) 2023 · sem resposta

*Tribunal de Justiça do Estado de Sergipe* · p. 28

Joaquim jogou um dado de seis faces, não viciado, por duas vezes, uma após a outra. A probabilidade de o resultado do
segundo lançamento ser maior que o do primeiro lançamento é de:

- **A)** 1/12;
- **B)** 1/6;
- **C)** 1/3;
- **D)** 5/12; ✅
- **E)** 1/2.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Vamos pensar nos possíveis cenários para resolver essa questão.
> Se o resultado do primeiro lançamento for igual a 1, o resultado do segundo lançamento pode ser qualquer uma das
> faces de 2 a 6 (5 possibilidades). Se o resultado do primeiro lançamento for igual a 2, o resultado do segundo pode
> ser as faces 3 a 6 (4 possibilidades). E assim seguimos, diminuindo uma possibilidade, até que a face 6 seja a única
> possibilidade. Assim, o número de casos favoráveis é:
> E os casos possíveis correspondem às 6 faces no primeiro lançamento e às 6 faces no segundo lançamento:
> E a probabilidade é a razão entre esses resultados:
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
> n(U) = 15 × 6 = 90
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
> n(A) = 5 + 4 + 3 + 2 + 1 = 15
> n(U) = 6 × 6 = 36

### Q8 · #4001336038 · FGV Auditor Fiscal da Receita Federal do Brasil (RFB) 2023 · sem resposta

*Receita Federal do Brasil* · p. 29

Uma equipe de trabalho reúne 4 auditores e 6 analistas. Se três pessoas dessa equipe forem selecionadas aleatoriamente
para formar um pequeno grupo de trabalho, a probabilidade de que esse grupo seja formado por dois analistas e um auditor
é igual a

- **A)** 0,2.
- **B)** 0,5. ✅
- **C)** 0,6.
- **D)** 0,7.
- **E)** 0,8.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> A probabilidade é a razão entre a quantidade de eventos favoráveis e a quantidade total de eventos possíveis
> O total de eventos possíveis correspondem às maneiras de escolher 3 pessoas, dentre 10, no total. Como a ordem não
> importa, temos a combinação de 10 escolhe 3:
> E os eventos favoráveis correspondem às maneiras de escolher 1 auditor, dentre 4, e 2 analistas, dentre 6. Para a
> escolha do auditor, há 4 possibilidades. E para a escolha dos analistas, temos a combinação de 6 escolhe 2:
> Pelo princípio multiplicativo, a quantidade de eventos favoráveis é o produto:
> E a probabilidade é a razão:
> P =
> ​ =
> n(U)
> n(A)
> ​ =
> 36
> 15
> ​
> 12
> 5
> P =
> ​ =
> eventos poss veis
> ıˊ
> eventos favor veis
> aˊ
> ​
> n(U)
> n(F)
> n(U) = C
> ​ =
> 10,3
> ​ =
> (10 −3)! × 3!
> 10!
> ​ =
> 7! × 3!
> 10 × 9 × 8 × 7!
> ​ =
> 3 × 2
> 10 × 9 × 8
> 10 × 3 × 4 = 120
> C
> ​ =
> 6,2
> ​ =
> (6 −2)! × 2!
> 6!
> ​ =
> 4! × 2
> 6 × 5 × 4!
> 3 × 5 = 15
> n(F) = 4 × 15 = 60
> P =
> ​ =
> 120
> 60
> 0,5

### Q9 · #4001080550 · FGV Analista de Dados e Pesquisas (MP SC) 2022 · sem resposta

*Ministério Público do Estado de Santa Catarina* · p. 30

Há evidências de que uma alta pressão sanguínea esteja associada a um aumento de óbitos por problemas cardiovasculares.
Em um estudo foram examinados 3.000 homens com alta pressão sanguínea e 2.400 homens com baixa pressão. Durante o
período do estudo, 12 homens do grupo de baixa pressão e 30 do grupo de alta pressão faleceram por problemas
cardiovasculares.
A chance de morrer de problemas cardiovasculares no grupo de alta pressão é dada, aproximadamente, por:

- **A)** 0,005;
- **B)** 0,01; ✅
- **C)** 0,1;
- **D)** 0,05;
- **E)** 0,5.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Essa questão trabalha com o conceito frequentista, em que aproximamos a probabilidade à frequência observada:
> O enunciado informa que foram observadas
>  mortes no grupo de alta pressão e que foram examinados
>  homens com alta pressão.
> Assim, a frequência observada é a razão:
> Que é aproximadamente igual à probabilidade correspondente.

### Q10 · #4001042367 · FGV Especialistas em Saúde - Estatístico (Pref Manaus/AM) 2021 · sem resposta

*Prefeitura de Manaus (AM)* · p. 30

Lançamos ao acaso dois dados não viciados no chão. Se S é a soma dos valores obtidos nas faces superiores, então
a probabilidade de que S seja maior do 9 é igual a

- **A)** 1/12.
- **B)** 1/8.
- **C)** 1/6. ✅
- **D)** 1/5.
- **E)** 1/4.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Calculamos a probabilidade pela razão entre os eventos favoráveis e o total de eventos possíveis:
> O total de eventos possíveis corresponde a todos os resultados possíveis dos dois dados. Sabendo que há 6
> possibilidades para cada dado, temos:
> E os eventos favoráveis são aqueles cuja soma é maior que 9, ou seja, 10, 11 ou 12.
> Para somar 10, as possibilidades são {(5,5), (6,4), (4,6)} - 3 possibilidades;
> Para somar 11, as possibilidades são {(5,6), (6,5)} - 2 possibilidades; e
> Para somar 12, a única possibilidade é {(6,6)} - 1 possibilidade.
> Por serem eventos mutuamente exclusivos, o número de possibilidades favoráveis é a soma:
> E a probabilidade é a razão:

### Q12 · #4001269758 · FGV Analista Judiciário - Área Administrativa - Estatístico (Poder Judiciário da União) 2022 · sem resposta

*Tribunal Regional do Trabalho da Paraíba (13ª Região)* · p. 33

Se escolhemos ao acaso um número de três algarismos, a probabilidade de que seus três algarismos sejam distintos é igual a

- **A)** 46%.
- **B)** 50%.
- **C)** 60%.
- **D)** 72%. ✅
- **E)** 78%.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> n(U) = 6 × 6 = 36
> n(A) = 2 × 3 = 6
> P =
> ​ =
> total de eventos
> eventos favor veis
> aˊ
> ​ =
> n(U)
> n(A)
> ​ =
> 36
> 6
> ​6
> 1
>
> GABARITO: LETRA D.
> A probabilidade é a razão entre o número de eventos favoráveis e o número total de eventos possíveis:
> O número total de eventos corresponde a todas as possibilidades de formar números de 3 algarismos.
> Para a primeira posição, há 9 possibilidades (algarismos de 1 a 9), uma vez que o número não pode iniciar com o
> algarismo 0 (nessa situação, o número seria formado por apenas 2 algarismos, e não 3). Para as demais posições, há 10
> possibilidades (algarismos de 0 a 9).
> Pelo princípio multiplicativo, a quantidade total de números com 3 algarismos possíveis é:
> Já, os eventos favoráveis correspondem às possibilidades de formar números com 3 algarismos distintos.
> Para a primeira posição, há 9 possibilidades (algarismos de 1 a 9); para a segunda posição, há 9 possibilidades (8
> possibilidades dentre os algarismos de 1 a 9, exceto o algarismo escolhido para a primeira posição, e mais o algarismo
> 0); e para a terceira posição, há 8 possibilidades, dentre os algarismos de 0 a 9, não selecionados para as posições
> anteriores.
> Pelo princípio multiplicativo, a quantidade de números com 3 algarismos distintos é:
> E a probabilidade é a razão entre esses resultados:

### Q16 · #4001215774 · FGV Assistente de Controle Externo (TCE TO) 2022 · sem resposta

*Tribunal de Contas do Estado do Tocantins* · p. 37

Em um saco há 9 bolinhas iguais, numeradas de 1 a 9. Duas bolinhas são retiradas do saco ao acaso.
A probabilidade de que as bolinhas retiradas tenham números consecutivos é, aproximadamente, igual a:

- **A)** 22%; ✅
- **B)** 28%;
- **C)** 33%;
- **D)** 39%;
- **E)** 45%.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> A probabilidade é a razão entre o número de eventos favoráveis e o número total de eventos possíveis:
> Os eventos favoráveis correspondem ao número de maneiras de selecionar 2 bolas consecutivos, quais sejam {(1 e 2),
> (2 e 3), (3 e 4), (4 e 5), (5 e 6), (6 e 7), (7 e 8), (8 e 9)}. Logo, há
>  eventos favoráveis.
> O total de eventos corresponde ao número de maneiras de sortear 2 bolas, dentre 9, sem que a ordem importe:
> n(+, +) = C
> ​ =
> 4,2
> ​ =
> (4 −2)! × 2!
> 4!
> ​ =
> 2! × 2
> 4 × 3 × 2!
> 6
> n(−, −) = C
> ​ =
> 3,2
> ​ =
> (3 −2)! × 2!
> 3!
> ​ =
> 1! × 2!
> 3 × 2!
> 3
> n(A) = 6 + 3 = 9
> P =
> ​ =
> total de eventos
> eventos favor veis
> aˊ
> ​ =
> n(U)
> n(A)
> ​
> 28
> 9
> P =
> ​ =
> total de eventos
> eventos favor veis
> aˊ
> ​
> n(U)
> n(A)
> n(A) = 8
> n(U) = C
> ​ =
> 9,2
> ​ =
> (9 −2)! × 2!
> 9!
> ​ =
> 7! × 2
> 9 × 8 × 7!
> 36
>
> E a probabilidade é a razão:

### Q17 · #4001269930 · FGV Analista Judiciário - Área Administrativa - Estatístico (Poder Judiciário da União) 2022 · sem resposta

*Tribunal Regional do Trabalho da Paraíba (13ª Região)* · p. 38

Numa empresa há seis gerentes e quatro superintendentes. Se quatro dessas pessoas forem selecionadas ao acaso para
formar uma comissão de quatro membros, a probabilidade de que dois gerentes e dois superintendentes sejam escolhidos
é aproximadamente igual a

- **A)** 0,43. ✅
- **B)** 0,50.
- **C)** 0,54.
- **D)** 0,59.
- **E)** 0,63

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> A probabilidade é a razão entre o número de eventos favoráveis e o número total de eventos possíveis:
> O total de eventos possíveis é o número de maneiras de selecionar quaisquer 4 pessoas, dentre todas as 10.
> Considerando que a ordem não importa, temos a combinação de 10 escolhe 4:
> E os eventos favoráveis correspondem ao número de maneiras de selecionar 2 gerentes, dentre 6, e 2
> superintendentes, dentre 4. O número de maneiras de selecionar 2 gerentes, dentre 6, é:
> E o número de maneiras de selecionar 2 superintendentes, dentre 4, é:
> Pelo princípio multiplicativo, o número de maneiras de escolher os 2 gerentes E os 2 superintendentes é o produto:
> E a probabilidade é a razão entre esses resultados:
> P =
> ​ =
> n(U)
> n(A)
> ​ =
> 36
> 8
> ​ ≅
> 9
> 2
> 22%
> P =
> ​ =
> total de eventos
> eventos favor veis
> aˊ
> ​
> n(U)
> n(A)
> n(U) = C
> ​ =
> 10,4
> ​ =
> (10 −4)! × 4!
> 10!
> ​ =
> 6! × 4 × 3 × 2
> 10 × 9 × 8 × 7 × 6!
> 10 × 3 × 7 = 210
> C
> ​ =
> 6,2
> ​ =
> (6 −2)! × 2!
> 6!
> ​ =
> 4! × 2
> 6 × 5 × 4!
> 3 × 5 = 15
> C
> ​ =
> 4,2
> ​ =
> (4 −2)! × 2!
> 4!
> ​ =
> 2! × 2
> 4 × 3 × 2!
> 2 × 3 = 6
> n(A) = 15 × 6 = 90
>
> 8.3 Combinações de Eventos
> Nessa seção, veremos formas de combinar eventos. Para esse estudo, pode ser bastante
> proveitoso utilizar o Diagrama de Venn, ilustrado abaixo para dois eventos A e B quaisquer,
> dentro de um Espaço Amostral (U).
> A união do evento A com o evento B, que representamos como A ∪ B, é um novo evento, em
> que estão incluídos tanto os elementos de A quanto os elementos de B.
> Dizemos que, para ocorrer o evento união, pode ocorrer o evento A ou o evento B (ou ambos).
> A união corresponde a toda a região cinza indicada no diagrama abaixo.
> Por exemplo, considerando o lançamento de um dado, se o evento A representa os resultados
> menores que 4 e o evento B representa os resultados maiores que 3, então a união dos
> eventos corresponde aos valores menores que 4 ou maiores que 3.
> Temos, portanto, os seguintes subconjuntos:
> P =
> ​ =
> 210
> 90
> ​ ≅
> 7
> 3
> 0,43
> 
> Para assistir ao vídeo correspondente, acesse o LDI.
> 
> Para assistir ao vídeo correspondente, acesse o LDI.
> Combinações de Eventos
> Teorema da União
>
> A = {1, 2, 3}
> B = {4, 5, 6}
> A ∪ B = {1, 2, 3, 4, 5, 6}
> No exemplo que acabamos de ver, a união corresponde à soma dos elementos de A e os
> elementos de B.
> Agora vamos supor que o evento C corresponda aos resultados menores que 5 e o evento D,
> aos resultados maiores que 3:
> C = {1, 2, 3, 4}
> D = {4, 5, 6}
> C ∪ D = {1, 2, 3, 4, 5, 6}
> Nesse caso, somamos os elementos de C e os elementos de D, mas com atenção para não
> […]

### Q18 · #62120906 · FGV Consultor Legislativo - Especialidade: Assessoramento em Orçamentos (ALE-RO) 2018 · sem resposta

*Assembleia Legislativa do Estado de Rondônia* · p. 43

Dois eventos A e B ocorrem, respectivamente, com 40% e 30% de probabilidade. A probabilidade de que A ocorra ou B
ocorra é 50%. Assim, a probabilidade de que A e B ocorram é igual a

- **A)** 10%.
- **B)** 20%. ✅
- **C)** 30%.
- **D)** 40%.
- **E)** 50%.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> A probabilidade de A OU B ocorrer corresponde à união desses eventos, dada por:
> O enunciado informa que:
> P(A) = 40%
> P(B) = 30%
>  = 50%
> Substituindo esses valores na equação da união, temos:

### Q20 · #4001313888 · FGV Professor de Ensino Fundamental II e Médio - Matemática (Pref São Paulo/SP) 2022 · sem resposta

*Prefeitura de São Paulo (SP)* · p. 60

Em um saco, há 50 bolinhas iguais numeradas de 1 até 50. Retirando uma delas ao acaso, a probabilidade de que seu número
não seja nem par nem múltiplo de 3 é igual a

- **A)** 30%.
- **B)** 32%.
- **C)** 34%. ✅
- **D)** 36%.
- **E)** 38%.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Precisamos calcular a probabilidade de o número não ser par e não ser múltiplo de 3, que corresponde ao
> complementar da união:
> Por sua vez, a probabilidade da união é dada por:
> Metade das bolinhas de 1 a 50 são pares, logo:
> Para calcular a quantidade de múltiplos de 3, dividimos o número de bolinhas por 3 e consideramos o valor inteiro
>  Assim, há 16 bolinhas múltiplas de 3:
> P
> =
> (A ∪B ∪C)
> 1 −
> ​ =
> 200
> 182
> ​ =
> 200
> 18
> 9%
> Questões Comentadas – FGV
> Combinações de Eventos
> P
> ​∩
> ​ =
> (par
> m
> ​3)
> P
> ​ =
> (par ∪m
> ​3)
> 1 −P(par ∪m
> ​)
> 3
> P par ∪m
> ​ =
> (
> 3)
> P(par) + P m
> ​ −
> (
> 3)
> P(par ∩m
> ​)
> 3
> P(par) =
> ​
> 50
> 25
> ​ =
> 3
> 50
> 16,3…
> P m
> ​ =
> (
> 3)
> ​
> 50
> 16
>
> Dentre os múltiplos de 3, metade é par. Logo, das 16 bolinhas múltiplas de 3, 8 são pares:
> Portanto, a probabilidade da união é:
> E a probabilidade desejada é complementar:

### Q21 · #4001460648 · FGV Assistente Técnico de Regulação (AGENERSA) 2023 · sem resposta

*AGENERSA - Agência Reguladora de Energia e Saneamento Básico do Estado do Rio de Janeiro* · p. 61

Em uma caixa há 5 cartas e cada uma delas contém um dos números: 1, 3, 4, 5, 8. Não aparece o mesmo número em
duas cartas.
Duas cartas são retiradas da caixa ao acaso.
A probabilidade de que o produto dos números dessas cartas seja um número par é de

- **A)** 30%.
- **B)** 40%.
- **C)** 50%.
- **D)** 60%.
- **E)** 70%. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Para que o produto de dois números seja par, é necessário que ao menos um deles seja par. Por isso, vamos calcular
> essa probabilidade pelo seu complemento, qual seja, de que ambos os números sejam ímpares:
> A probabilidade de selecionar 2 números ímpares é a razão entre o número de casos em que essa situação ocorre e o
> número total de casos possíveis:
> Os casos favoráveis correspondem à retirada de 2 cartas, dentre as 3 com números ímpares (1, 3 ou 5). Como a ordem
> não importa, temos a combinação de 3 escolhe 2:
> P par ∩m
> ​ =
> (
> 3)
> ​
> 50
> 8
> P par ∪m
> ​ =
> (
> 3)
> ​ +
> 50
> 25
> ​ −
> 50
> 16
> ​ =
> 50
> 8
> ​
> 50
> 33
> P
> ​∩
> ​ =
> (par
> m
> ​3)
> 1 −
> ​ =
> 50
> 33
> ​ =
> 50
> 17
> 34%
> P(par) = 1 −P( mpar)
> ıˊ
> P( mpar) =
> ıˊ
> ​
> n(U)
> n( mpar)
> ıˊ
>
> E total de casos corresponde à retirada de 2 cartas quaisquer, dentre todas as 5:
> Assim, a probabilidade de o produto ser ímpar é a razão:
> E a probabilidade de ser par é complementar:

### Q22 · #4000991468 · FGV Assistente Operacional (SSP AM) 2022 · sem resposta

*Secretaria de Segurança Pública do Estado do Amazonas* · p. 63

Seis cartas estão em uma caixa; em cada uma delas está escrita uma das seis letras: A, B, C, D, E, F, e cada letra só aparece
uma vez.

Retirando da caixa, simultaneamente e ao acaso, duas cartas, a probabilidade de que as cartas A ou C sejam sorteadas é

- **A)** 1/2.
- **B)** 2/5.
- **C)** 3/5. ✅
- **D)** 7/15.
- **E)** 8/15.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> O enunciado informa que 2 letras serão sorteadas dentre as 6 letras A, B, C, D, E e F. Os eventos possíveis
> (denominador da fórmula da probabilidade) correspondem à seleção de 2 elementos, dentre todos os 6, sem que a
> ordem importe (combinação):
> Em relação à probabilidade de sortear a letra A, os eventos favoráveis correspondem à seleção de qualquer uma das
> outras 5 letras como segunda letra sorteada:
> Similarmente, em relação à probabilidade de sortear a letra C, os eventos favoráveis correspondem à seleção de
> qualquer uma das outras 5 letras como segunda letra sorteada:
> Em relação à probabilidade da interseção, os eventos favoráveis correspondem à única possibilidade de selecionar as
> letras A e C:
> Logo, a probabilidade de selecionar A ou C (união) é dada por:
> n(U) = C
> ​ =
> 6,2
> ​ =
> (6 −2)! × 2!
> 6!
> ​ =
> 4! × 2!
> 6 × 5 × 4!
> ​ =
> 2
> 6 × 5
> 15
> P(A) =
> ​
> 15
> 5
> P(C) =
> ​
> 15
> 5
> P(A ∩C) =
> ​
> 15
> 1
> P(A ∪C) = P(A) + P(C) −P(A ∩C) =
> ​ +
> 15
> 5
> ​ −
> 15
> 5
> ​ =
> 15
> 1
> ​ =
> 15
> 9
> ​5
> 3

### Q23 · #4001041028 · FGV Especialistas em Saúde - Economista (Pref Manaus/AM) 2021 · sem resposta

*Prefeitura de Manaus (AM)* · p. 64

Suponha que um professor decida escolher aleatoriamente um estudante da sua sala de aula para responder a uma
pergunta. Considere dois atributos: gênero e cor do aluno. O conjunto gênero se divide entre mulher e homem. O conjunto
cor se divide entre negros e brancos.
Sabe-se que a proporção de mulheres na sala é de 40%, a proporção de negros é de 60% e a proporção de mulheres negras é
de 24%. Logo, a probabilidade de o aluno escolhido não ser homem branco é igual a

- **A)** 80%.
- **B)** 76%. ✅
- **C)** 54%.
- **D)** 46%.
- **E)** 24%.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Como a questão menciona 2 atributos (gênero e cor), vamos utilizar uma tabela para preencher os dados:
> O enunciado informa que
>  dos alunos são mulheres, logo a proporção de homens é complementar:
> Ademais,
>  dos alunos são negros, logo a proporção de brancos é complementar:
> Cor
> Totais
> Negra
> Branca
> Gênero
> Mulher
> ​
> ​
> ​
> Homem
> ​
> ​
> ​
> Totais
> ​
> ​
> 100%
> ​
> P(M) = 40%
> P(H) = 100% −40% = 60%
> P(N) = 60%
> P(B) = 100% −60% = 40%
>
> Além disso, sabemos que
>  dos alunos são mulheres negras (interseção). Os demais campos da
> tabela podem ser preenchidos, verificando-se os totais das linhas/colunas:
> A probabilidade de um aluno ser homem e branco é
> . Logo, a probabilidade de um aluno não ser
> homem branco é complementar:

### Q24 · #4001269813 · FGV Analista Judiciário - Área Administrativa - Estatístico (Poder Judiciário da União) 2022 · sem resposta

*Tribunal Regional do Trabalho da Paraíba (13ª Região)* · p. 65

Se A, B e C são eventos tais que P[A] = 0,4, P[B] = 0,5 e P[C] = 0,6, então os valores mínimo e máximo de P[A B C]
valem, respectivamente,

- **A)** 0 e 0,4. ✅
- **B)** 0,1 e 0,3.
- **C)** 0,3 e 0,4.
- **D)** 0,2 e 0,3.
- **E)** 0,1 e 0,4.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Cor
> Totais
> Negra
> Branca
> Gênero
> Mulher
> ​
> ​
> 40%
> Homem
> ​
> ​
> 60%
> Totais
> 60%
> 40%
> 100%
> ​
> P(M ∩N) = 24%
> ​
> Cor
> Totais
> Negra
> Branca
> Gênero
> Mulher
> 24%
> 16%
> 40%
> Homem
> 36%
> 24%
> 60%
> Totais
> 60%
> 40%
> 100%
> ​
> P(H ∩B) = 24%
> P
> =
> (H ∩B)
> 100% −24% = 76%
>
> GABARITO: LETRA A.
> A interseção entre os 3 eventos é máxima quando os eventos menores estiverem contidos nos eventos maiores.
> Nessa situação, a interseção será igual ao evento menor:
> Em relação à interseção mínima entre os 3 eventos, devemos verificar se ela pode ser nula, ou seja, se pelo menos 2
> eventos podem ser disjuntos (sem interseção), de modo que a soma das suas probabilidades (que corresponde à
> probabilidade da união) não ultrapasse P(U) = 1.
> Nessa questão, os eventos A e B podem ser disjuntos, pois a soma das probabilidades é 0,4 + 0,5 = 0,9 (que é inferior
> a 1):
> Alternativamente, A e C podem ser disjuntos, pois a soma das probabilidades é 0,4 + 0,6 = 1. Nessa situação, o evento
> B deve estar contido no evento C, para que a probabilidade da união dos 3 eventos não ultrapasse P(U) = 1:
> Em ambas as situações, a interseção entre os 3 eventos é nula, sendo essa a interseção mínima:
> 8.4 Axiomas de Probabilidade
> P(A ∩B ∩C)
> ​ =
> max
> P(A) = 0,4
> P(A ∩B ∩C)
> ​ =
> min
> 0
>
> Os chamados axiomas são verdades tão básicas que dispensam qualquer demonstração. É a
> partir dessas verdades, que as propriedades e os teoremas são desenvolvidos. Em probabilidade,
> temos os Axiomas de Kolmogorov. São eles:
> 1.
> A probabilidade de qualquer evento é maior ou igual a 0, ou seja, não há probabilidade
> negativa.
> 2.
> A probabilidade associada a todo o Espaço Amostral, ou seja, a todos os eventos possíveis, é
> igual a 1 (100%). Por exemplo, considerando o lançamento de um dado, qual é a probabilidade
> de ocorrer um dos resultados 1, 2, 3, 4, 5 ou 6? Como teremos algum desses resultados,
> certamente, então a probabilidade de ocorrer um desses eventos é 100% = 1.
> 3. Se A e B são mutuamente excludentes (
> , então a probabilidade da união
> desses eventos corresponde à soma das probabilidades dos eventos:
> Com base nesses três axiomas, é possível deduzir as propriedades de probabilidade:
> i) Evento impossível: Sendo A um evento impossível, a sua probabilidade é igual a zero:
> Se
> , então
> Axiomas de Probabilidade
> P(A) ≥0
> P U =
> (
> )
> 1
> A ∩B = ∅)
> P A ∪B =
> (
> )
> P A +
> (
> )
> P(B)
> A = ∅
> P(A) = 0
>
> ii) Sendo A um evento qualquer, a sua probabilidade está entre 0 e 1:
> iii) Sendo A e B eventos quaisquer, a probabilidade de ocorrer A e não ocorrer B, que
> […]

### Q56 · #260653868 · FGV Inspetor de Alunos (Pref Angra dos Reis/RJ) 2019 · sem resposta

*Prefeitura de Angra dos Reis (RJ)* · p. 146

Uma pesquisa feita com os alunos de uma sala mostrou que 7 alunos torcem pelo Flamengo, 6 pelo Vasco, 5 pelo
Fluminense, 4 pelo Botafogo e 3 não torcem por time nenhum.
Escolhendo ao acaso um dos alunos dessa turma, a probabilidade de que ele seja torcedor do Vasco é de

- **A)** 12%.
- **B)** 18%.
- **C)** 20%.
- **D)** 24%. ✅
- **E)** 30%.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> A probabilidade de escolher um torcedor do Vasco equivale à razão entre o número de torcedores do Vasco (casos
> favoráveis) e o número de alunos (casos totais):
> O número total de alunos é de:
> O número de torcedores do Vasco é n(V) = 6.
> Logo, a probabilidade desejada é:
> Nessa seção, vamos calcular a probabilidade de eventos que resultam de combinações de
> outros eventos.
> Teorema da União
> A união do evento A com o evento B, que representamos como A ∪ B (A OU B), é um novo
> evento, em que estão incluídos tanto os elementos de A quanto os de B, conforme indicado no
> diagrama abaixo.
> Por exemplo, considerando o lançamento de um dado, se o evento A representa os resultados
> menores que 5 e o evento B representa os resultados maiores que 3, então a união dos eventos
> corresponde aos valores menores que 5 OU maiores que 3:
> A = {1, 2, 3, 4}
> B = {4, 5, 6}
> P =
> ​ =
> n mero de casos totais
> uˊ
> n mero de casos favor veis
> uˊ
> aˊ
> ​
> n(U)
> n(V )
> n(U) = 7 + 6 + 5 + 4 + 3 = 25
> P =
> ​ =
> 25
> 6
> 0,24 = 24%
> Combinações de Eventos
>
> A ∪ B = {1, 2, 3, 4, 5, 6}
> A união corresponde à soma dos elementos de A e B, mas sem duplicar os elementos que
> constam em ambos os eventos (nesse exemplo, o número 4).
> Os elementos que constam em ambos os eventos pertencem à interseção, que representamos
> como A ∩ B (A E B), e corresponde à região cinza no diagrama abaixo.
> Nesse exemplo, temos:
> A ∩ B = {4}
> Para calcular o número de elementos na união, sem duplicar os elementos da interseção,
> somamos os elementos de ambos os eventos e subtraímos os elementos da interseção, para
> que não sejam somados duas vezes:
> Assim, a probabilidade da união é dada por:
> Sendo A = {1, 2, 3, 4}, B = {4, 5, 6} e A ∩ B = {4}, as probabilidades dos eventos A, B e da
> interseção, considerando o Espaço Amostral U = {1, 2, 3, 4, 5, 6}, são:
> E a probabilidade da união é:
> n(A ∪B) = n(A) + n(B) −n(A ∩B)
> ​
> P(A ∪B) = P(A) + P(B) −P(A ∩B)
> ​
> P(A) =
> ​ =
> n(U)
> n(A)
> ​,   P(B) =
> 6
> 4
> ​ =
> n(U)
> n(B)
> ​,   P(A ∩
> 6
> 3
> B) =
> ​ =
> n(U)
> n(A ∩B)
> ​6
> 1
> P(A ∪B) = P(A) + P(B) −P(A ∩B) =
> ​ +
> 6
> 4
> ​ −
> 6
> 3
> ​ =
> 6
> 1
> ​ =
> 6
> 6
> 1

## (sem heading) (25)

### Q2 · #4000943055 · FGV Agente de Polícia Científica (PC RJ) 2021 · sem resposta ⚠️ fórmula

*Polícia Civil do Estado do Rio de Janeiro* · p. 13

Treze cadeiras numeradas consecutivamente de 1 a 13 formam uma fila. Quatro pessoas devem sentar-se nelas e o número da
cadeira em que cada uma deve se sentar será decidido por sorteio. Para as três primeiras pessoas foram sorteados os números
P =
​ =
casos totais
casos favor veis
aˊ
​
n(U)
n(D)
P(D) =
​ =
120
3
​ =
40
1
2,5%

3, 8 e 11 e será feito o sorteio para a última cadeira a ser ocupada.
A probabilidade de que a quarta pessoa NÃO se sente ao lado de nenhuma pessoa já sentada é:

- **A)** 1/2;
- **B)** 1/4;
- **C)** 2/5; ✅
- **D)** 7/10;
- **E)** 4/13.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> O enunciado informa que há 13 cadeiras e que três pessoas ocupam as cadeiras 3, 8 e 11; e pede a probabilidade de a
> quarta pessoa não se sentar ao lado de ninguém.
> A probabilidade é a razão entre o número de eventos favoráveis e o número total de eventos possíveis:
> Os eventos possíveis correspondem às 13 - 3 = 10 cadeiras restantes:
> E os eventos favoráveis correspondem às cadeiras que não estão ao lado de ninguém sentado, ilustradas a seguir, em
> que P representa uma pessoa sentada e X representa uma cadeira ao lado de uma pessoa sentada:
> Podemos observar que há 4 cadeiras que não estão ao lado de ninguém sentado (eventos favoráveis):
> E a probabilidade é a razão:
> Para resolver diversas questões de probabilidade, envolvendo a definição clássica, será
> necessário utilizar as técnicas de análise combinatória, para calcular o número de elementos
> do evento e/ou o número de elementos do Espaço Amostral.
> P =
> ​ =
> eventos poss veis
> ıˊ
> eventos favor veis
> aˊ
> ​
> n(U)
> n(A)
> n(U) = 10
> n(A) = 4
> P =
> ​ =
> n(U)
> n(A)
> ​ =
> 10
> 4
> ​5
> 2
>
> E se a ordem importasse?
> ​
> Vamos supor haja 5 peças amarelas e 6 peças verdes dentro de um saco e que
> teremos que retirar 2 peças sem olhar. Qual é a probabilidade de retirar 2 peças
> amarelas?
> A probabilidade é a razão entre o número de casos favoráveis e o número de casos
> totais:
> ​
> Os casos favoráveis são as maneiras de retirar 2 dentre as 5 peças amarelas. Como a
> ordem não importa, temos a combinação 2, dentre 5 elementos:
> ​
> Os casos totais são as maneiras de retirar 2 peças, de um total de 11 peças (entre
> amarelas e verdes), também sem importância de ordem:
> ​
> Logo, a probabilidade de retirar 2 peças amarelas é:
> P =
> ​ =
> casos totais
> casos favor veis
> aˊ
> ​
> n(U)
> n(A)
> n(A) = C
> ​ =
> 5,2
> ​ =
> (5 −2)! × 2!
> 5!
> ​ =
> 3! × 2!
> 5 × 4 × 3!
> ​ =
> 2
> 5 × 4
> 10
> n(U) = C
> ​ =
> 11,2
> ​ =
> (11 −2)! × 2!
> 11!
> ​ =
> 9! × 2!
> 11 × 10 × 9!
> ​ =
> 2
> 11 × 10
> 55
> P =
> ​
> 55
> 10
> ​
>
> Esse é o mesmo resultado que obtivemos antes!
> ​
> Vamos supor, então, que há 5 mulheres e 6 homens, dos quais 2 serão escolhidos para
> ocupar a posição de presidente e vice-presidente do grupo. Qual seria a probabilidade
> de escolher mulheres para ambos os cargos?
> A probabilidade é calculada pela razão:
> ​
> Os casos favoráveis são as maneiras de escolher 2 mulheres, dentre as 5, sendo que a
> ordem importa, por serem cargos distintos:
> ​
> Os casos totais são as maneiras de escolher 2 pessoas, de um total de 11 (dentre
> mulheres e homens), também com importância de ordem:
> ​
> […]

### Q3 · #316660347 · FGV Fiscal de Serviços Municipais (Pref Salvador/BA) 2019 · sem resposta ⚠️ fórmula/texto misturado

*Prefeitura de Salvador (BA)* · p. 17

Entre 6 deputados, 3 do Partido A e 3 do Partido B, serão sorteados 2 para uma comissão.
A probabilidade de os 2 deputados sorteados serem do Partido A é de

- **A)** ​ Quando estivermos escolhendo o mesmo número de elementos, com o mesmo critério em relação à importância da ordem, tanto nos casos favoráveis, quanto nos casos totais, não faz diferença se consideramos que a ordem importa ou não! Se a ordem importa, temos o arranjo, tanto para os casos favoráveis, quanto para os totais. Para o nosso exemplo das 5 mulheres e 6 homens, a probabilidade de escolher 2 mulheres para cargos distintos foi calculada como: ​ Se a ordem não importa, temos a combinação, tanto para os casos favoráveis, quanto para os casos totais. Para o nosso exemplo das 5 peças amarelas e 6 peças verdes, a probabilidade de escolher 2 peças amarelas, sem importância de ordem, foi: ​ Ou seja, o cálculo da probabilidade será o mesmo, independentemente de a ordem importar ou não! P = ​ = A ​ 11,2 A ​ 5,2 ​ ​ 11 −2 ! ( ) 11! ​ 5 −2 ! ( ) 5! P = ​ = C ​ 11,2 C ​ 5,2 = ​ (11 −2)! × 2! 11! ​ (5 −2)! × 2! 5! ​ ​ 11 −2 ! ( ) 11! ​ 5 −2 ! ( ) 5! ​
- **B)** 
- **C)** 
- **D)**  ✅
- **E)** 

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> A probabilidade é a razão entre o número de casos favoráveis e o número de casos totais:
> Os casos totais são as maneiras de escolher 2 deputados, dentre todos os 6 (sem importância de ordem):
> Os casos favoráveis são as maneiras de escolher 2 deputados, dentre os 3 do Partido A (também sem importância de
> ordem):
> Logo, a probabilidade desejada é:
> P =
> ​ =
> n(casos totais)
> n(casos favor veis)
> aˊ
> ​
> n(U)
> n(A)
> n(U) = C
> ​ =
> 6,2
> ​ =
> (6 −2)! × 2!
> 6!
> ​ =
> 4! × 2!
> 6 × 5 × 4!
> ​ =
> 2
> 6 × 5
> 15
> n(A) = C
> ​ =
> 3,2
> ​ =
> (3 −2)! × 2!
> 3!
> ​ =
> 1! × 2!
> 3 × 2!
> 3
> P =
> ​ =
> 15
> 3
> ​5
> 1

### Q5 · #4002009510 · FGV Técnico Judiciário - Área Administrativa - Especialidade Agente da Polícia Judicial (Poder Judiciário da União) 2025 · sem resposta ⚠️ fórmula

*Tribunal Regional do Trabalho de Mato Grosso do Sul (24ª Região)* · p. 25

Seis homens e oito mulheres estão reunidos. Uma comissão de três pessoas será formada, entre essas pessoas, para compor
um grupo de trabalho.
A probabilidade de que a comissão seja composta por duas mulheres e um homem é igual a

- **A)** 
- **B)** 
- **C)**  ✅
- **D)** 
- **E)** 

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> A probabilidade é a razão entre o número de casos favoráveis e o número total de casos possíveis:
> Em relação aos casos possíveis, temos a seleção de 3 pessoas quaisquer para formar a comissão, dentre todas as 14
> pessoas (6 homens + 8 mulheres). Como a ordem dessa escolha não importa, utilizamos a combinação:
> Em relação aos casos favoráveis, precisamos selecionar 2 mulheres, dentre 8:
> Também precisamos selecionar um dos 6 homens. Considerando o princípio multiplicativo, o número de casos
> favoráveis é:
> E a probabilidade é:

### Q6 · #4001726561 · FGV Agente Operacional (Pref São José dos Campos/SP) 2024 · sem resposta ⚠️ fórmula/texto misturado

*Prefeitura de São José dos Campos (SP)* · p. 26

Em uma urna há 6 bolas: 2 brancas, 2 vermelhas e 2 azuis. A probabilidade de qualquer uma das bolas ser sorteada
aleatoriamente é a mesma.
Antônia sorteia, em sequência e aleatoriamente, 2 bolas da urna. A seguir, Beatriz também sorteia, em sequência e
aleatoriamente, 2 bolas das 4 que restaram na urna. Finalmente, Carla retira da urna as 2 bolas que sobraram.
A probabilidade de que as 2 bolas retiradas por Carla sejam da mesma cor é

- **A)** 
- **B)** 
- **C)** P = ​ n(total de caso) n(casos favor veis) aˊ n(total de casos) = C ​ = 14,3 ​ = (14 −3)! × 3! 14! ​ = 11! × 3! 14 × 13 × 12 × 11! ​ = 3 × 2 14 × 13 × 12 14 × 13 × 2 C ​ = 8,2 ​ = (8 −2)! × 2! 8! ​ = 6! × 2 8 × 7 × 6! 4 × 7 n(casos favor veis) = aˊ C ​ × 8,2 6 = 4 × 7 × 6 P = ​ = 14 × 13 × 2 4 × 7 × 6 ​ 13 6 ✅
- **D)** 
- **E)** 

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> A probabilidade é a razão entre o número de eventos favoráveis e o número total de eventos possíveis.
> Em relação ao total de eventos possíveis, temos uma partição de
>  bolas para 3 pessoas diferentes (partição
> ordenada)¹, de modo que cada pessoa fica com 2 bolas (
> ):
> Em relação aos eventos favoráveis, Carla precisa retirar bolas da mesma cor. Vamos primeiro escolher uma cor
> específica, por exemplo, bolas brancas. Para isso ocorrer, as outras 4 bolas precisam ser particionadas entre Antônia e
> Beatriz²:
> Se as bolas de Carla forem vermelhas ou azuis, o número de maneiras de distribuir as demais bolas entre Antônia e
> Beatriz é o mesmo, logo, precisamos multiplicar esse resultado por 3, pois há 3 possibilidades de cores para as bolas
> de Carla:
> E a probabilidade é a razão entre esses resultados:
> ¹ Temos uma partição quando dividimos os elementos originais (no caso, as 6 bolas) em grupos, sem sobras. A
> partição ordenada ocorre quando esses grupos são diferentes, que é o caso, já que as pessoas são diferentes.
> O resultado da partição pode ser obtido por sucessivas combinações. Primeiro, temos o sorteio das bolas da Antônia,
> isto é, uma combinação de 2 bolas, dentre 6:
> Em seguida, temos o sorteio das bolas de Beatriz, isto é, uma combinação de 2 bolas, dentre 4:
> N = 6
> n
> ​ =
> 1
> n
> ​ =
> 2
> n
> ​ =
> 3
> 2
> n(U) =
> ​
> =
> (
> N
> n
> ​, n
> ​, n
> ​
> 1
> 2
> 3)
> ​
> n
> ​!n
> ​!n
> ​!
> 1
> 2
> 3
> N!
> n(U) =
> ​
> =
> (
> 6
> 2, 2, 2)
> ​ =
> 2!2!2!
> 6!
> ​ =
> 2 × 2 × 2
> 6 × 5 × 4 × 3 × 2
> 6 × 5 × 3 = 90
> ​
> =
> ( 4
> 2,2)
> ​ =
> 2!2!
> 4!
> ​ =
> 2 × 2
> 4 × 3 × 2
> 3 × 2 = 6
> n(A) = 3 × 6 = 18
> P =
> ​ =
> n(U)
> n(A)
> ​ =
> 90
> 18
> ​5
> 1
> C
> ​ =
> 6,2
> ​ =
> (6 −2)! × 2!
> 6!
> ​ =
> 4! × 2
> 6 × 5 × 4!
> 15
>
> E Carla ficará com as 2 bolas que restaram, o que corresponde a uma única possibilidade.
> E o número de maneiras de esses sorteios ocorrerem corresponde ao produto:
> Que é o mesmo resultado que obtemos, quando aplicamos a fórmula da partição.
> ² Aqui, podemos pensar que Antônia precisa sortear 2 bolas dentre as 4 (combinação de 4 escolhe 2):
> Em seguida, Beatriz ficará com as 2 bolas restantes, o que corresponde a uma única possibilidade.

### Q11 · #4001243787 · FGV Analista Judiciário - Área Administrativa - Estatístico (Poder Judiciário da União) 2022 · sem resposta ⚠️ fórmula

*Tribunal Regional do Trabalho do Maranhão (16ª Região)* · p. 31

Atenção: tabelas das distribuições Normal-padrão e t-Student encontram-se abaixo. Use-as, se precisar.
P =
​ =
eventos poss veis
ıˊ
eventos favor veis
aˊ
​
n(U)
n(F)
n(U) = 6 × 6 = 36
n(A) = 3 + 2 + 1 = 6
P =
​ =
36
6
​6
1

Distribuição t de Student
Dois dados serão lançados aleatoriamente sobre uma mesa e os números resultantes nas faces superiores serão anotados.
Se X é o valor absoluto de diferença entre os dois números, então a probabilidade de que X seja igual a 3 é igual a

- **A)** 1/12.
- **B)** 1/8.
- **C)** 1/6. ✅
- **D)** 1/3.
- **E)** 1/2.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> A probabilidade pode ser calculada pela razão entre o número de eventos favoráveis e o número total de eventos
> possíveis. Sabendo que cada dado possui 6 faces e que serão lançados dois dados, o número total de eventos
> possíveis é o produto (princípio multiplicativo):
> Em relação aos eventos favoráveis, para que a diferença entre os resultados seja igual a 3, temos as seguintes
> possibilidades:
> {(1, 4), (2, 5), (3, 6)}
> Essa quantidade deve ser multiplicada por 2, porque, para cada um desses resultados, há 2 possibilidades: o menor
> resultado (por exemplo, a face 1) pode vir no primeiro dado e o maior (no caso, a face 4) no segundo dado; OU o
> maior (a face 4) no primeiro dado e o menor (a face 1) no segundo. Assim, o número de eventos favoráveis é:
> E a probabilidade é:

### Q13 · #4001262419 · FGV Cadete BM - 1º CFO (CBM RJ) 2022 · sem resposta ⚠️ fórmula/texto misturado

*Corpo de Bombeiros Militar do Estado do Rio de Janeiro* · p. 34

Solange e Marcelo fazem parte de um grupo de 10 pessoas. Sorteiam-se duas pessoas desse grupo, em sequência e sem
reposição.
A probabilidade de Solange ser sorteada e Marcelo não ser sorteado é de

- **A)** 8/45. ✅
- **B)** 1/10. P = ​ = total de eventos eventos favor veis aˊ ​ n(U) n(A) ​ ​ ​ ​ 9 10 10 ​ n(U) = 9 × 10 × 10 9 9 8 ​ n(A) = 9 × 9 × 8 P = ​ = n(U) n(A) ​ = 9 × 10 × 10 9 × 9 × 8 ​ = 100 72 72%
- **C)** 1/5.
- **D)** 4/25.
- **E)** 3/40.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Precisamos calcular a probabilidade de Solange ser sorteada e Marcelo não, independentemente da ordem do sorteio.
> Para que Solange seja uma das duas pessoas sorteadas e Marcelo não, é necessário que a outra pessoa selecionada
> seja uma das 8 pessoas que restaram, diferente de Marcelo. Logo, o número de eventos favoráveis é
> .
> E o número total de maneiras de selecionar 2 pessoas, dentre 10, sem que a ordem da escolha importe, é a
> combinação de 10 escolhe 2:
> E a probabilidade desejada é a razão entre o número de eventos favoráveis e o número total de eventos possíveis:

### Q14 · #4001221658 · FGV Recepcionista Legislativo (CM Taubaté/SP) 2022 · sem resposta ⚠️ fórmula

*Câmara Municipal de Taubaté (SP)* · p. 35

Em uma urna há 6 bolas numeradas de 1 a 6.
Retiram-se da urna, aleatoriamente, 2 bolas em sequência e sem reposição.
A probabilidade de o maior número nas bolas retiradas ser igual a 4 é

- **A)** 
- **B)** 
- **C)**  ✅
- **D)** 
- **E)** 

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> n(F) = 8
> n(U) = C
> ​ =
> 10,2
> ​ =
> (10 −2)! × 2!
> 10!
> ​ =
> 8! × 2
> 10 × 9 × 8!
> 5 × 9 = 45
> P =
> ​ =
> n(U)
> n(F)
> ​
> 45
> 8
>
> GABARITO: LETRA C.
> Precisamos calcular a probabilidade de o maior número das bolas retiradas ser igual a 4, independentemente da ordem
> do sorteio. Para que isso ocorra, é necessário que uma bola seja a de número 4 e a outra seja a de número 1, 2 ou 3 (3
> possibilidades). Logo, o número de eventos favoráveis é
> .
> E o número total de maneiras de selecionar 2 bolas, dentre 6, sem que a ordem da escolha importe, é a combinação
> de 6 escolhe 2:
> E a probabilidade desejada é a razão entre o número de eventos favoráveis e o número total de eventos possíveis:

### Q15 · #4001217574 · FGV Cerimonialista Legislativo (CM Taubaté/SP) 2022 · sem resposta ⚠️ fórmula

*Câmara Municipal de Taubaté (SP)* · p. 36

Dois números diferentes serão sorteados, aleatoriamente, entre os números −3, −2, −1, 0, 1, 2, 3, 4.
A probabilidade de que o produto dos dois números sorteados seja maior do que zero é:

- **A)** 
- **B)**  ✅
- **C)** 
- **D)** 
- **E)** 

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> A probabilidade é a razão entre o número de eventos favoráveis e o número total de eventos possíveis.
> O total de eventos corresponde ao número de maneiras de sortear 2 números, dentre 8. Como vamos calcular o
> produto, a ordem não importa:
> Para que o produto seja maior do que zero, precisamos sortear dois números positivos ou dois números negativos. O
> número de maneiras de sortear 2 números positivos, dentre 4 possibilidades, sem que a ordem importe é a
> combinação:
> n(F) = 3
> n(U) = C
> ​ =
> 6,2
> =
> (6 −2)! × 2!
> 6!
> ​ =
> 4! × 2
> 6 × 5 × 4!
> 3 × 5 = 15
> P =
> ​ =
> n(U)
> n(F)
> ​ =
> 15
> 3
> ​5
> 1
> n(U) = C
> ​ =
> 8,2
> ​ =
> (8 −2)! × 2!
> 8!
> ​ =
> 6! × 2
> 8 × 7 × 6!
> 28
>
> E o número de maneiras de sortear 2 números negativos, dentre 3 possibilidades, sem que a ordem importe é a
> combinação:
> Os eventos favoráveis correspondem a soma dessas possibilidades, por serem mutuamente exclusivas (princípio
> aditivo):
> E a probabilidade é a razão:

### Q19 · #956783578 · FGV Analista de Planejamento e Finanças (SEPOG/RO) 2017 · sem resposta ⚠️ fórmula/texto misturado

*Secretaria de Estado do Planejamento, Orçamento e Gestão de Rondônia* · p. 56

A probabilidade de que certo evento A ocorra é de 20%, a probabilidade de que o evento B ocorra é de 30% e a
probabilidade de que A e B ocorram é de 10%.
Assim, a probabilidade de que nem A nem B ocorra é igual a:

- **A)** 30%.
- **B)** 40%. P ∪ = (A B) 1 −P(A ∩ B) ​ → ​ → ​ ∩ A ∩ B = C A ∪B ∪C P ∩ ∩ = P = 1 −P(A ∪B ∪C) (A B
- **C)** (A ∪B ∪C) ∪ A ∪ B = C A ∩B ∩C P ∪ ∪ = P = 1 −P(A ∩B ∩C) (A B C) (A ∩B ∩C) ​ ​ Probabilidade Complementar: Interseção dos complementares = complementar da união: ​ União dos complementares = complementar da interseção: ​ P = 1 −P(A) (A) P ∩ = (A B) P( ) = A ∪B 1 −P(A ∪B) P ∪ = (A B) P( ) = A ∩B 1 −P(A ∩B) ​ C) 50%.
- **D)** 60%. ✅
- **E)** 70%.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> A probabilidade de que nem A nem B ocorra corresponde à interseção dos complementares, que, por sua vez, equivale
> ao complementar da união:
> E a probabilidade da união é dada por:
> O enunciado informa que:
> P(A) = 20%
> P(B) = 30%
>  = 10%
> Substituindo esses valores na equação da união, temos:
> O complementar da união, que a questão exige, é, portanto:

### Q25 · #4001948721 · FGV Professor de Matemática (SEEC RN) 2025 · sem resposta ⚠️ fórmula

*Secretaria de Estado de Educação do Rio Grande do Norte* · p. 73

Texto de apoio 
n(C) + n(F) −n(C ∩F) = 90
80 + 50 −n(C ∩F) = 90
n(C ∩F) = 40
F\C
n(F\C) = n(F) −n(F ∩C) = 50 −40 = 10
F\C
P(F\C) =
​ =
n(U)
n(F\C)
​ =
100
10
10%
Questões Comentadas – FGV
Axiomas de Probabilidade

Em um jogo, só existe a possibilidade de serem sorteados 3 números: 2, 3 e 4. A probabilidade de que cada um desses
números seja o resultado do sorteio é inversamente proporcional ao quadrado do próprio número.
Enunciado
Sorteando-se um desses números aleatoriamente, a probabilidade de que tal número seja par é

- **A)** 36/61.
- **B)** 38/61.
- **C)** 41/61.
- **D)** 43/61.
- **E)** 45/61. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> O enunciado informa que a probabilidade de cada resultado é proporcional ao inverso do quadrado do número, ou
> seja, a probabilidade de sair o número 2 é proporcional a
> , a de sair o número 3 é proporcional a
>  e a de sair
> o número 4 é proporcional a
> . Vamos considerar que esses fatores multiplicados por
>  são iguais às respectivas
> probabilidades.
> Sabendo que a soma das probabilidades é igual a 1, temos:
> A probabilidade de sortear um número par pode ser calculada pela probabilidade complementar, que corresponde ao
> número 3:
> x
> P(2) + P(3) + P(4) = 1
> ​ +
> 22
> x
> +
> 32
> x
> ​ =
> 42
> x
> ​ +
> 4
> x
> ​ +
> 9
> x
> ​ =
> 16
> x
> 1
> ​ =
> 144
> 36x + 16x + 9x
> ​ =
> 144
> 61x
> 1
> x =
> ​
> 61
> 144
>
> E a probabilidade complementar é:

### Q29 · #59323306 · FGV Analista Judiciário - Área Apoio Especializado - Área Estatística (TJ AL) 2017 · sem resposta ⚠️ fórmula

*Tribunal de Justiça do Estado de Alagoas* · p. 101

Os eventos A, B e C de um espaço amostral são tais que A é independente de B, e B é independente de C. Sabe-se ainda que
os três têm probabilidade não nula de ocorrência.
Com tais informações, é correto afirmar que:

- **A)** A é independente de C;
- **B)** A, B e C são mutuamente independentes;
- **C)** A e C são mutuamente exclusivos;
- **D)** B é independente do evento complementar de C; ✅
- **E)** p = ​3 1 q = 1 −p = ​3 2 n = 3 P(X = 0) = C ​ × 3,0 ​ × (3 1) 0 ​ = (3 2) 3 1 × 1 × ​ = 27 8 ​ 27 8

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Sabendo que A é independente de B e que B é independente de C, não podemos afirmar nada a respeito da
> dependência entre A e C, muito menos a respeito da dependência dos 3 eventos. Por esses motivos, as alternativas A e
> B estão incorretas. Por outro lado, podemos afirmar que os complementares dos eventos apresentam a mesma
> relação de independência dos respectivos eventos. Logo, a afirmativa D está correta.
> Em relação à alternativa C, se 2 eventos são mutuamente exclusivos, a sua interseção é nula. Como o enunciado não
> menciona a respeito da interseção, não podemos saber se os eventos são mutuamente exclusivos, ou não. Logo, a
> alternativa C está incorreta.
> Em relação à alternativa E, pela definição de probabilidade condicional, temos:
> Como não sabemos se A, B e C são independentes e considerando que o enunciado não forneceu elementos que nos
> permitem calcular
> , não podemos calcular
> . Logo, a alternativa E está incorreta.
> O Teorema da Probabilidade Total permite calcular a probabilidade de um evento B, quando
> conhecemos as probabilidades condicionais desse evento.
> Por exemplo, suponha que, em um banco, o nível de inadimplência dos pagadores do grupo A
> (melhores pagadores) seja 1%; o nível de inadimplência dos pagadores do grupo B seja 5%; e o
> nível de inadimplência dos pagadores do grupo C seja de 10%.
> Além disso, suponha que o grupo A represente 50% dos pagadores; o grupo B represente 30%;
> e o grupo C represente 20%. Com base nesses valores, podemos calcular a probabilidade total
> de inadimplência, ou seja, a probabilidade de inadimplência de um cliente qualquer, sem saber
> a que grupo ele pertence.
> Para isso, consideramos que a probabilidade do evento I (inadimplência) está “espalhada” nos
> três grupos, ou seja, temos os inadimplentes do grupo A, os inadimplentes do grupo B e os
> inadimplentes do grupo C, como representado a seguir.
> P A ∩B C =
> (
> ∣)
> P(C)
> P(A ∩B ∩C)
> P(A ∩B ∩C)
> P A ∩B C
> (
> ∣)
> Teorema da Probabilidade Total
>
> Portanto, a probabilidade total de inadimplência é a soma dos inadimplentes de cada grupo, ou
> seja, a soma das interseções de I com os grupos A, B e C:
> Pelo Teorema da Multiplicação, substituímos as interseções pelos produtos das probabilidades:
> Nesse exemplo, temos P(A) = 0,5, P(B) = 0,3, P(C) = 0,2, P(I|A) = 0,01, P(I|B) = 0,05 e P(I|C) =
> 0,1. Logo, a probabilidade de um cliente qualquer ser inadimplente é:
> Essa relação vale para qualquer número de eventos. Havendo apenas 2 eventos a priori, como
> […]

### Q31 · #62132254 · FGV Técnico Superior Especializado - Estatística (DPE RJ) 2018 · sem resposta ⚠️ fórmula

*Defensoria Pública do Estado do Rio de Janeiro* · p. 108

A abrangência do atendimento da Defensoria Pública depende da condição econômica do cidadão e também do tipo de
causa envolvida. Sabe-se que 80% das demandas surgem em função da hipossuficiência econômica, e os outros 20% devem-
se a causas no âmbito criminal. Entre aqueles que não dispõem de recursos, 90% têm suas necessidades atendidas, enquanto
entre os envolvidos em ações criminais, só 40% são beneficiados com a gratuidade.
Suponha que um indivíduo do cadastro dos que procuram a Defensoria seja sorteado ao acaso, verificando-se tratar-se de
alguém atendido gratuitamente.
Então, a probabilidade de que o sorteado seja um dos que procuraram a Defensoria por causa de questões criminais é igual
a:

- **A)**  ✅
- **B)** 
- **C)** 
- **D)** 
- **E)** 

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> P A I =
> ( ∣)
> ​ =
> 0,04
> 0,01 × 0,5
> ​ =
> 0,04
> 0,005
> ​ =
> 8
> 1
> 0,125 = 12,5%
> n
> A
> ​i
> P(B∣A
> ​)
> i
> Am
> B
> P A
> ​ B =
> (
> m∣
> )
> ​
> P B∣A
> ​).P(A
> ​ +P B∣A
> ​ .P A
> ​ + … + P B∣A
> ​ .P(A
> ​)
> (
> 1
> 1)
> (
> 2)
> (
> 2)
> (
> n)
> n
> P B A
> ​ .P(A
> ​)
> (
> ∣
> m)
> m
>
> GABARITO: LETRA A.
> A questão trabalha com o Teorema de Bayes, pois informa as probabilidades de gratuidade condicionadas aos tipos de
> situação e pergunta pela probabilidade do tipo de situação, condicionada à gratuidade, isto é, inverte os eventos a
> priori e a posteriori.
> O enunciado informa que:
> 80% das demandas surgem por hipossuficiência econômica: P(H) = 0,8;
> Os outros 20% das demandas surgem por causas criminais: P(C) = 0,2;
> 90% das demandas de hipossuficiência econômica conseguem gratuidade: P(G|H) = 0,9
> 40% das demandas por causas criminais conseguem gratuidade: P(G|C) = 0,4
> Assim, a probabilidade de a demanda ser por causas criminais, sabendo que conseguiu gratuidade, P(C|G), é dada pela
> fórmula de Bayes:
> Substituindo os valores do enunciado, temos:

### Q33 · #4001926838 · FGV Auditor Público Interno (CGM Cuiabá/MT) 2025 · sem resposta ⚠️ figura/fórmula/texto misturado

*Controladoria-Geral do Município de Cuiabá (MT)* · p. 115

Uma roleta apresenta todos os números inteiros desde o zero até  o 36. Cada número figura em uma célula distinta e cada
célula possui cor única.
Estão em células pretas os seguintes números:
{2, 4, 6, 8, 10, 11, 13, 15, 17, 20, 22, 24, 26, 28, 29, 31, 33, 35}.
Estão em células vermelhas os seguintes números:
{1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36}.
O número zero é o único a figurar em uma célula verde.
Sorteando-se, ao acaso, um desses números, a probabilidade de que o número esteja em uma célula vermelha, dado que ele
é múltiplo de 5 é

- **A)** 3/7.
- **B)** 4/7.
- **C)** 3/8. ✅
- **D)** 1/2.
- **E)** 5/9. P ​ = 1 ​ 10 1 P ​ = 2 ​ × 10 9 ​ = 9 1 ​ 10 1 P ​ = 3 ​ × 10 9 ​ × 9 8 ​ = 8 1 ​ 10 1 P = P ​ + 1 P ​ + 2 P ​ = 3 ​ + 10 1 ​ + 10 1 ​ = 10 1 ​ = 10 3 30%

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> A probabilidade condicional de o número estar em uma célula, dado que é múltiplo de 5, é igual à probabilidade da
> interseção (estar em uma célula vermelha E ser múltiplo de 5), dividida pela probabilidade do evento a priori (ser
> múltiplo de 5).
> Considerando que o Espaço Amostral é o mesmo para as duas probabilidades, temos:
> Os múltiplos de 5 entre 0 e 36 são {0, 5, 10, 15, 20, 25, 30 e 35}, ou seja, há 8 múltiplos de 5.
> Pelos dados fornecidos, os múltiplos de 5 que estão em células vermelhas são {5, 25 e 30}, ou seja, há 3 elementos
> nessas condições. Logo, a probabilidade é:

### Q34 · #4001947603 · FGV Auditor Substituto de Conselheiro (TCE RR) 2025 · sem resposta ⚠️ fórmula

*Tribunal de Contas do Estado de Roraima* · p. 116

Um experimento consiste em lançar dois dados honestos (não viciados) simultaneamente e observar o resultado da soma de
seus valores.
Considere os seguintes eventos:
• A: a soma dos valores é um número par.
• B: a soma dos valores é maior que 8.
Com base nesse experimento, considere as seguintes perguntas:
1. Qual a probabilidade de A?
2. Qual a probabilidade de B?
3. Sabendo que A ocorreu, qual é a probabilidade de B?
As respostas às perguntas 1, 2 e 3 acima são, respectivamente,
P V M
​ =
( ∣
5)
​
P(M
​)
5
P(V ∩M
​)
5
P V M
​ =
( ∣
5)
​
n(M
​)
5
n(V ∩M
​)
5
P V M
​ =
( ∣
5)
​8
3

- **A)** 1/2, 1/4 e 2/9.
- **B)** 1/3, 5/18 e 1/4.
- **C)** 1/2, 5/18 e 1/4.
- **D)** 1/3, 5/12 e 1/6.
- **E)** 1/2, 5/18 e 2/9. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> O enunciado informa que serão lançados 2 dados não viciados. O evento A corresponde a uma soma par. Sabendo
> que há a mesma quantidade de números pares e ímpares, então metade dos totais será par e metade ímpar, logo:
> O evento B corresponde a uma soma maior que 8, ou seja, a uma soma igual a 9, 10, 11 ou 12.
> Para que a soma seja igual a 9, as possibilidades são {(3 e 6), (4 e 5), (5 e 4), (6 e 3)}. Sabendo que há 36 resultados
> possíveis, a probabilidade de ocorrer um desses 4 é:
> Para que a soma seja igual a 10, as possibilidades são {(4 e 6), (5 e 5), (6 e 4)}. A probabilidade de ocorrer um desses 3
> resultados é:
> Para que a soma seja igual a 11, as possibilidades são {(5 e 6), (6 e 5)}. A probabilidade de ocorrer um desses 2
> resultados é:
> Para que a soma seja igual a 12, a possibilidade é {(6 e 6)}, cuja probabilidade é:
> P(A) =
> ​2
> 1
> P(S = 9) =
> ​
> 36
> 4
> P(S = 10) =
> ​
> 36
> 3
> P(S = 11) =
> ​
> 36
> 2
> P(S = 12) =
> ​
> 36
> 1
>
> O evento B corresponde à união de todos esses eventos. Como eles são mutuamente excludentes, a probabilidade da
> união corresponde à soma:
> Em relação à 3ª pergunta, a probabilidade condicional de ocorrer o evento B dado que ocorreu o evento A é igual à
> probabilidade da interseção dividida pela probabilidade do evento A:
> A interseção (ser par E maior que 8) ocorre quando a soma é igual a 10 ou 12. A sua probabilidade é a soma:
> Sabendo que
> , a probabilidade condicional é:

### Q35 · #4001947605 · FGV Auditor Substituto de Conselheiro (TCE RR) 2025 · sem resposta ⚠️ fórmula/texto misturado

*Tribunal de Contas do Estado de Roraima* · p. 118

Em uma fábrica, 30% dos funcionários pertencem ao turno da manhã e os demais pertencem ao turno da tarde.
Sabe-se que:
• a probabilidade de um funcionário usar transporte público dado que ele pertence ao turno da manhã é igual a 0,6.
• a probabilidade de um funcionário usar transporte público dado que ele pertence ao turno da tarde é igual a 0,6.
• a probabilidade geral de um funcionário usar transporte público é 0,6.
Com base nesses dados, considere as seguintes perguntas:
1. Os eventos turno da manhã e uso de transporte público são independentes?
2. Qual a probabilidade de um funcionário pertencer ao turno da manhã, dado que ele usa transporte público?
As respostas às perguntas 1 e 2 são, respectivamente,

- **A)** Sim e 0,15.
- **B)** Sim e 0,30. ✅
- **C)** Sim e 0,60.
- **D)** Não e 0,30. P(B) = P(S = 9) + P(S = 10) + P(S = 11) + P(S = 12) = ​ = 36 4 + 3 + 2 + 1 ​ = 36 10 ​ 18 5 P B A = ( ∣) ​ P(A) P(B ∩A) P(B ∩A) = P(S = 10) + P(S = 12) = ​ = 36 3 + 1 ​ = 36 4 ​9 1 P(A) = ​2 1 P B A = ( ∣) ​ = ​9 2
- **E)** Não e 0,60.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> O enunciado informa que a probabilidade de um funcionário usar transporte público é igual a 0,6, que é a mesma
> probabilidade de ele usar transporte público, dado que é do turno da manhã e dado que é do turno da tarde:
> Como a probabilidade condicionada é igual à probabilidade não condicionada, podemos concluir que esses eventos
> são independentes.
> Em relação à pergunta 2, a probabilidade de um funcionário pertencer ao turno da manhã, dado que ele usa
> transporte público, é igual à probabilidade não condicionada de ele pertencer ao turno da manhã, uma vez que os
> eventos são independentes:

### Q37 · #4001942720 · FGV Investigador de Polícia (PC MG) 2025 · sem resposta ⚠️ fórmula

*Polícia Civil do Estado de Minas Gerais* · p. 121

Uma delegacia recebeu, no mês de dezembro de 2024, denúncias relacionadas a três tipos de crimes: roubo, fraude eletrônica
e tráfico de drogas.
Após uma triagem, constatou-se que:
• 44% das denúncias são sobre roubos;
n(casos favor veis) =
aˊ
3
n(casos poss veis) =
ıˊ
C
​ =
9,2
​ =
(9 −2)! × 2!
9!
​ =
7! × 2
9 × 8 × 7!
9 × 4 = 36
P =
​ =
36
3
​
12
1

• 36% das denúncias são sobre fraudes eletrônicas;
• 20% das denúncias são sobre tráfico de drogas.
Historicamente, sabe-se que 30% das denúncias contra fraudes eletrônicas são improcedentes, assim como 10% das
denúncias contra roubo e 20% das denúncias contra tráfico de drogas.
Se uma denúncia é escolhida ao acaso, a probabilidade de ela ser contra roubo, sabendo-se que é uma denúncia procedente,
é de aproximadamente

- **A)** 50%.
- **B)** 49%. ✅
- **C)** 48%.
- **D)** 47%.
- **E)** 46%.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Essa questão trabalha com o teorema de Bayes, porque fornece dados que nos permitem calcular a probabilidade de
> uma denúncia ser procedente, dado que é contra roubo, mas pede a probabilidade de uma denúncia ser contra roubo,
> dado que é procedente, ou seja, ela inverte os eventos a priori e a posteriori. Essa probabilidade é dada por:
> O enunciado informa que:
> 44% das denúncias são sobre roubo, ou seja,
> ;
> 36% das denúncias são fraudes eletrônicas, ou seja,
> ;
> 20% das denúncias são sobre tráfico de drogas, ou seja,
> ;
> 30% das denúncias contra fraudes são improcedentes, portanto, 70% são procedentes, ou seja,
> ;
> 10% das denúncias contra roubo são improcedentes, portanto, 90% são procedentes, ou seja,
> ;
> 20% das denúncias contra tráfico de drogas são improcedentes, portanto, 80% são procedentes, ou seja,
> .
> Substituindo esses dados na fórmula de Bayes, temos:
> P R Pr =
> ( ∣
> )
> ​ =
> P(Pr)
> P(R ∩Pr)
> ​
> P Pr R × P(R) + P Pr F × P(F) + P Pr D × P(D)
> (
> ∣)
> (
> ∣)
> (
> ∣
> )
> P Pr R × P(R)
> (
> ∣)
> P(R) = 0,44
> P(F) = 0,36
> P(D) = 0,2
> P Pr F
> =
> (
> ∣)
> 0,7
> P Pr R =
> (
> ∣)
> 0,9
> P Pr D =
> (
> ∣
> )
> 0,8
> P R Pr =
> ( ∣
> )
> ​ =
> 0,9 × 0,44 + 0,7 × 0,36 + 0,8 × 0,2
> 0,9 × 0,44
> ​ =
> 0,396 + 0,252 + 0,16
> 0,396
> ​ ≅
> 0,808
> 0,396
> 0,49 = 49%

### Q40 · #4001722772 · FGV Analista em Gestão Municipal - Administração de Empresas (Pref São José dos Campos/SP) 2024 · sem resposta ⚠️ fórmula/texto misturado

*Prefeitura de São José dos Campos (SP)* · p. 125

Uma moeda é viciada de modo que, cada vez que ela é lançada, a probabilidade de ocorrer cara é igual a
 e a
probabilidade de ocorrer coroa é
 A cada lançamento o resultado é independente de lançamentos anteriores.
Essa moeda é lançada 3 vezes consecutivas.
A probabilidade de que os 3 resultados sejam iguais é

- **A)** 
- **B)** P A B = ( ∣ ) P(A) P A B = ( ∣ ) ​ P(B) P(A ∩B) P(B) > 0 P(B) = 0 P A B = ( ∣ ) ​ = P(B) P(A ∩B) ​ = P(B) 0 0 P(A ∩B) = 0,   se A e B mutuamente exclusivos P(A ∩B) = P(A) × P(B),   se A e B independentes
- **C)**  ✅
- **D)** 
- **E)** 

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Considerando que os lançamentos são independentes, temos uma distribuição binomial, com
>  lançamentos.
> Considerando que a face CARA corresponde ao sucesso, temos
>  e
> .
> A probabilidade de obter nenhum sucesso (3 resultados iguais) é:
> E a probabilidade de obter somente sucessos (3 resultados iguais) é:
> E a probabilidade de obter 3 resultados iguais, de uma forma ou de outra, corresponde à soma:

### Q41 · #4001507586 · FGV Analista em Gestão Municipal - Tecnologia da Informação (Pref São José dos Campos/SP) 2024 · sem resposta ⚠️ fórmula/texto misturado

*Prefeitura de São José dos Campos (SP)* · p. 126

Sempre que o dia é frio, Tebaldo bebe chá. A probabilidade de que amanhã seja um dia frio é de 40%.
A probabilidade de que Tebaldo beba chá amanhã é de 58%. A probabilidade de que Tebaldo beba chá amanhã mesmo que
não seja um dia frio é de

- **A)** 60%.
- **B)** 42%.
- **C)** 30%. ✅
- **D)** 24%. n = 3 p = ​4 1 q = ​4 3 P(X = k) = C ​ × n,k p × k qn−k P(X = 0) = C ​ × 3,0 ​ × (4 1) 0 ​ = (4 3) 3 1 × 1 × ​ = 43 33 ​ 64 27 P(X = 3) = C ​ × 3,3 ​ × (4 1) 3 ​ = (4 3) 0 1 × ​ × 43 1 1 = ​ 64 1 P(X = 0 ou X = 3) = ​ + 64 27 ​ = 64 1 ​ = 64 28 ​ 16 7
- **E)** 18%.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> O enunciado fornece as probabilidades de Tebaldo beber chá condicionada ao dia de amanhã, bem como a não
> condicionada. Assim, para resolver essa questão, devemos utilizar o Teorema da Probabilidade Total:
> O enunciado informa que:
> Sempre que o dia é frio, Tebaldo bebe chá, ou seja, a probabilidade de Tebaldo beber chá, dado que o dia é frio
> é
> ;
> A probabilidade de que amanhã seja um dia frio é
> ;
> Logo, a probabilidade de que amanhã não seja um dia frio é complementar:
> A probabilidade de que Tebaldo beba chá amanhã é
> .
> Substituindo esses dados na fórmula da Probabilidade Total, podemos calcular a probabilidade de Tebaldo beber chá,
> dado que o dia não seja frio:

### Q42 · #4001725632 · FGV Analista em Gestão Municipal - Ciências Econômicas (Pref São José dos Campos/SP) 2024 · sem resposta ⚠️ fórmula/texto misturado

*Prefeitura de São José dos Campos (SP)* · p. 127

Sejam A, B e C três eventos quaisquer e P(.) a função probabilidade.
Se A, B e C são independentes, então P(A ∩ B ∩ C) é igual a

- **A)** P(A)+P(B)+P(C).
- **B)** P(A)P(B)P(C). P(Ch ) = aˊ P Ch Frio × ( aˊ∣ ) P(Frio) + P(Ch ∣ ) × aˊ Frio P( ) Frio P Ch Frio = ( aˊ∣ ) 1 P(Frio) = 0,4 P = (Frio) 1 −0,4 = 0,6 P(Ch ) = aˊ 0,58 0,58 = 1 × 0,4 + P(Ch ∣ ) × aˊ Frio 0,6 0,6 × P Ch ​ = ( aˊ∣∣Frio) 0,58 −0,4 = 0,18 P Ch ​ = ( aˊ∣∣Frio) ​ = 0,6 0,18 0,3 = 30% ✅
- **C)** P(A)P(B)P(C) - P(A U B U C).
- **D)** P(A)P(B)P(C) - P(A ∩ B) - P(A ∩ C) - P(A ∩ B) + P(A U B U C).
- **E)** 0.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Para eventos independentes, a probabilidade da interseção é igual ao produto das probabilidades:

### Q46 · #4001334106 · FGV Analista Econômico Financeiro - Gestão Estatística (BANESTES) 2023 · sem resposta ⚠️ figura/fórmula

*Banco do Estado do Espírito Santo* · p. 130

A figura a seguir ilustra duas urnas onde estão depositadas bolas brancas e pretas.
p
​ =
pp
1 −
​ =
4
1
​4
3
P
​∪
​ =
(C
​S
C
​

- **A)** é maior que 55%.
- **B)** está entre 45% e 55%. ✅
- **C)** está entre 35% e 45%.
- **D)** está entre 25% e 35%.
- **E)** é menor que 25%.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> O enunciado informa que será sorteada uma bola da urna 1, caso o resultado do dado seja 1, 2, 3 ou 4. Sabendo que
> há 6 faces no dado, a probabilidade de isso ocorrer é:
> Na urna 1, há 5 bolas no total, das quais 3 são pretas. Considerando que será extraída uma bola da urna 1, a
> probabilidade de a bola preta ser preta é:
> E a probabilidade de sortear a urna 1 E extrair dela uma bola preta é o produto (interseção):
> Já, a urna 2 será escolhida, caso o resultado do dado seja 5 ou 6, cuja probabilidade é:
> Na urna 2, há 6 bolas no total, sendo 1 preta. Considerando que será extraída uma bola da urna 2, a probabilidade de
> a bola preta ser preta é:
> E a probabilidade de sortear a urna 2 E extrair dela uma bola preta é o produto (interseção):
> P(U1) =
> ​ =
> 6
> 4
> ​3
> 2
> P Pr U1 =
> (
> ∣
> )
> ​5
> 3
> P(Pr ∩U1) =
> ​ ×
> 3
> 2
> ​ =
> 5
> 3
> ​ =
> 5
> 2
> 40%
> P(U2) =
> ​ =
> 6
> 2
> ​3
> 1
> P Pr U2 =
> (
> ∣
> )
> ​6
> 1
> P(Pr ∩U2) =
> ​ ×
> 3
> 1
> ​ =
> 6
> 1
> ​ ≅
> 18
> 1
> 5,56%
>
> A probabilidade total de extrair uma bola preta é a soma dessas probabilidades (união de eventos mutuamente
> excludentes):
> Que está entre 45% e 55%.

### Q50 · #4001328527 · FGV Auditor de Controle Externo - Estatística (TCE ES) 2022 · sem resposta ⚠️ fórmula

*Tribunal de Contas do Estado do Espírito Santo* · p. 134

Um certo tipo de componente eletrônico tem 0,2% de chance de chegar adulterado em uma fábrica.
Um equipamento testa e detecta quando o componente é adulterado com probabilidade de 90% de acerto e indica a
inexistência de adulteração com probabilidade de 98% de acerto. Supondo que o teste foi aplicado em um componente e
que o resultado foi positivo para adulteração, a probabilidade de esse componente ser realmente adulterado é,
aproximadamente, de:
P(V ) = P V P ×
( ∣)
P(P) + P(V ∣) ×
P
P( )
P
P(P) = 60% = 0,6
P
=
(P)
1 −0,6 = 0,4
P V P
=
( ∣)
​ =
10
7
0,7
P V
​
=
( ∣∣P)
​ =
4
1
0,25
P(V ) = 0,7 × 0,6 + 0,25 × 0,4 = 0,42 + 0,1 = 0,52 = 52%

- **A)** 0,2%;
- **B)** 2%;
- **C)** 8%; ✅
- **D)** 18%;
- **E)** 48%.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> O enunciado informa as probabilidades dos resultados do teste, condicionadas à condição do componente, e pede a
> probabilidade da condição do componente, condicionada ao resultado do teste, invertendo assim os eventos a priori e
> a posteriori.
> Assim, para calcular a probabilidade de o componente ser adulterado, dado que o resultado do teste foi positivo,
> devemos utilizar a fórmula de Bayes:
> O enunciado informa que:
> A probabilidade de o componente ser adulterado é:
> Portanto, a probabilidade de o componente não ser adulterado é complementar:
> Quando o componente é adulterado, a probabilidade de o equipamento detectar a adulteração, isto é, dar
> resultado positivo é:
> A probabilidade de o equipamento indicar corretamente a inexistência de adulteração, isto é, dar resultado
> negativo, quando o componente não é adulterado, é
> . Portanto, a probabilidade de o
> resultado ser positivo, quando o componente não é adulterado, é complementar:
> Substituindo esses dados na fórmula de Bayes, temos:
> 2023
> FGV
> Banco do Estado do Espírito Santo
> P A∣P
> =
> (
> )
> ​ =
> P(P)
> P(A ∩P)
> ​
> P P A × P(A) + P(P∣) × P( )
> ( ∣)
> A
> A
> P P A × P(A)
> ( ∣)
> P(A) = 0,2% = 0,002
> P
> =
> (A)
> 1 −0,002 = 0,998
> P P A =
> ( ∣)
> 90% = 0,9
> P N
> ​
> =
> (
> ∣∣A)
> 98% = 0,98
> P P
> ​
> =
> ( ∣∣A)
> 1 −0,98 = 0,02
> P A∣P
> =
> (
> )
> ​ =
> 0,9 × 0,002 + 0,02 × 0,998
> 0,9 × 0,002
> ​ =
> 0,0018 + 0,01996
> 0,0018
> ​ =
> 0,02176
> 0,0018
> ​ ≅
> 2176
> 180
> 0,08 = 8%

### Q54 · #4001243780 · FGV Analista Judiciário - Área Administrativa - Estatístico (Poder Judiciário da União) 2022 · sem resposta ⚠️ fórmula

*Tribunal Regional do Trabalho do Maranhão (16ª Região)* · p. 141

Atenção: tabelas das distribuições Normal-padrão e t-Student encontram-se abaixo. Use-as, se precisar.
Distribuição t de Student
P(P1) =
​ =
10
6
0,6
P B2 B1 =
(
∣
)
​ =
10
5
0,5
P B2 P1 =
(
∣
)
​ =
10
4
0,4
P(B2) = 0,5 × 0,4 + 0,4 × 0,6 = 0,2 + 0,24 = 0,44

A e B são dois eventos independentes com probabilidades P[A] = 0,2 e P[B] = 0,5. A probabilidade condicional P[A|B] e as
probabilidades P[A∪B] e P[A∩B] valem respectivamente

- **A)** 0,2; 0,6; 0,1. ✅
- **B)** 0,1; 0,6; 0,2.
- **C)** 0,2; 0,3; 0,1.
- **D)** 0,2; 0,5; 0,1.
- **E)** 0,1; 0,6; 0,1.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> O enunciado informa que os eventos A e B são independentes. Portanto, a probabilidade condicional P(A|B) é igual à
> não condicional:
> Ademais, a probabilidade da interseção é o produto das probabilidades:
> Conhecendo a probabilidade da interseção, podemos calcular a probabilidade da união, pela fórmula correspondente:
> P A B =
> ( ∣
> )
> P(A) = 0,2
> P(A ∩B) = P(A) × P(B) = 0,2 × 0,5 = 0,1
> P(A ∪B) = P(A) + P(B) −P(A ∩B) = 0,2 + 0,5 −0,1 = 0,6
>
> As probabilidades de
>
>  e
>  são, respectivamente: 0,2; 0,6; 0,1.

### Q57 · #4001042363 · FGV Especialistas em Saúde - Estatístico (Pref Manaus/AM) 2021 · sem resposta

*Prefeitura de Manaus (AM)* · p. 162

Se A e B são dois eventos quaisquer com probabilidades maiores do que zero, avalie se as afirmativas a seguir são falsas (F)
ou verdadeiras (V).
I. Se A e B são independentes então são mutuamente exclusivos.
II. Se P[ A ] = 0,5 e P[ B ] = 0,8 então o menor valor possível de
 é 0,8.
III. Se A e B são mutuamente exclusivos então não são independentes.
As afirmativas são respectivamente

- **A)** F, F e F.
- **B)** V, V e F.
- **C)** F, V e V. ✅
- **D)** V, F e V.
- **E)** V, V e V.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Em relação à primeira afirmativa, se A e B são independentes, então a probabilidade da interseção é igual ao produto
> das probabilidades, que será maior que zero (já que as probabilidades de A e B são maiores que zero). Assim,
> podemos concluir que os eventos não são mutuamente exclusivos; logo, a afirmativa I é falsa.
> Em relação à segunda afirmativa, o menor valor possível para a probabilidade da união é a maior probabilidade dos
> eventos, no caso, P(B) = 0,8. Logo, a afirmativa II é verdadeira.
> Em relação à terceira afirmativa, se A e B são mutuamente exclusivos, então a probabilidade da interseção é igual a
> zero, a qual é diferente do produto das probabilidades (já que as probabilidades de A e B são maiores que zero).
> Assim, concluímos que os eventos não são independentes; logo, a afirmativa III é verdadeira.
> P B A =
> (
> ∣)
> P(B)
> P(A ∩B) = P(B) × P(A)
> Questões Comentadas – Multibancas
> Eventos Independentes

### Q58 · #4001080256 · FGV Analista de Dados e Pesquisas (MP SC) 2022 · sem resposta ⚠️ fórmula

*Ministério Público do Estado de Santa Catarina* · p. 163

Duas urnas A e B têm, cada uma, 9 bolas numeradas.  Na urna A há 4 bolas com números ímpares e 5 bolas com números
pares. Na urna B há 5 bolas com números ímpares e 4 bolas com números pares.
Retira-se, aleatoriamente, uma bola de cada urna. A probabilidade de que o produto dos números das bolas retiradas seja par
é:

- **A)** 
- **B)** 
- **C)** 
- **D)** 
- **E)**  ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Para que o produto seja par é necessário que pelo menos uma das bolas seja par. Assim, vamos calcular a
> probabilidade complementar, qual seja, a de ambas as bolas serem ímpares, o que resulta em um produto ímpar:
> Sabendo que, na urna A, há 4 bolas ímpares, dentre 9 no total, a probabilidade de retirar uma bola ímpar da urna A é:
> Sabendo que, na urna B, há 5 bolas ímpares, dentre 9 no total, a probabilidade de retirar uma bola ímpar da urna B é:
> E a probabilidade de retirar uma bola ímpar da urna A E uma bola ímpar da urna B (interseção de eventos
> independentes) é o produto:
> A probabilidade de o produto ser par é complementar:
> P(par) = 1 −P( mpar)
> ıˊ
> P
> ​( mpar) =
> A ıˊ
> ​9
> 4
> P
> ​( mpar) =
> B ıˊ
> ​9
> 5
> P( mpar) =
> ıˊ
> ​ ×
> 9
> 4
> ​ =
> 9
> 5
> ​
> 81
> 20
> P(par) = 1 −
> ​ =
> 81
> 20
> ​
> 81
> 61

### Q62 · #4000868535 · FGV Engenheiro Eletricista (FUNSAÚDE CE) 2021 · sem resposta ⚠️ fórmula

*Fundação Regional de Saúde do Estado do Ceará (CE)* · p. 175

Em uma caixa há 7 fichas numeradas com 1, 3, 4, 6, 7, 8, 9. Retira-se aleatoriamente uma ficha da caixa, anota-se o número e
a mesma é, então, recolocada na caixa. A seguir, retira-se, também aleatoriamente, uma ficha da caixa e anota-se o número.
A probabilidade de o produto dos dois números sorteados ser par é:

- **A)**  ✅
- **B)** 
- **C)** 
- **D)** 
- **E)** 

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Para que o produto seja par, um dos dois números (ou ambos) deve ser par. Assim, podemos calcular a probabilidade
> de o produto ser par pelo seu complemento, qual seja a probabilidade de o produto ser ímpar:
> P(pelo menos um) = 1 −P(nenhum)
> P(sem) = 1 −P(com) = 1 −0,1 = 0,9
> P(nenhum) = 0,9 × 0,9 × 0,9 × 0,9 ≅0,66
> P(ganhar pelo menos um) = 1 −0,66 = 0,34
>
> Para que o produto seja ímpar, é necessário que ambos os produtos sejam ímpares. Sabendo que há 4 números
> ímpares {1, 3, 7 e 9}, dentre 7, a probabilidade de selecionar um número ímpar é:
> E a probabilidade de ambos os números serem ímpares é o produto (interseção de eventos independentes):
> Logo, a probabilidade de o produto ser par é complementar:

## Eventos Independentes e Eventos Mutuamente Excludentes (1)

### Q26 · #4001015754 · FGV Perito Criminal 4ª Classe - Economia (PC AM) 2021 · sem resposta

*Polícia Civil do Estado do Amazonas* · p. 75

Considere dois eventos A e B mutuamente exclusivos e que Prob(.) indica a probabilidade do evento indicado
entre parênteses. Logo

- **A)** 𝑃𝑟𝑜𝑏(A ∩ B) = Prob(A)Prob(B).
- **B)** 𝑃𝑟𝑜𝑏(A U B) = Prob(A)Prob(B).
- **C)** 𝑃𝑟𝑜𝑏(A ∩ B) = 0. ✅
- **D)** 𝑃𝑟𝑜𝑏(A U B) = 0.
- **E)** 𝑃𝑟𝑜𝑏(A U B) = 1.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Eventos mutuamente exclusivos (ou excludentes) são aqueles que não apresentam interseção (conjunto vazio). Logo, a
> probabilidade da interseção é igual a zero:
> Prob(A ∩ B) = 0, se A e B são eventos mutuamente exclusivos
> Logo, a alternativa A está incorreta e a alternativa C está correta. Em relação às demais alternativas, a probabilidade da
> união é dada pela soma das probabilidades:
> Prob(A U B) = Prob(A) + Prob(B)
> Logo, as alternativas B, D e E estão incorretas.
> 8.5 Probabilidade Condicional
> P(3) =
> ​ =
> 32
> x
> .
> ​ =
> 61
> 144
> 9
> 1
> 61
> 16
> P(2 ou 4) = 1 −P(3) = 1 −
> ​ =
> 61
> 16
> ​
> 61
> 45
> 
> Para assistir ao vídeo correspondente, acesse o LDI.
> 
> Para assistir ao vídeo correspondente, acesse o LDI.
>
> A probabilidade condicional trabalha com a probabilidade de um evento ocorrer, sabendo que
> outro já ocorreu.
> Por exemplo, vamos supor que, em um auditório, existam enfermeiros e dentistas, tanto homens
> quanto mulheres. Podemos calcular a probabilidade de uma pessoa escolhida aleatoriamente
> ser enfermeiro, sabendo que é homem.
> O fato de sabermos que a pessoa escolhida é homem corresponde a uma redução do universo
> de possibilidades – não estamos mais considerando todo o auditório, mas apenas os homens
> nesse auditório. Com esse “novo” universo, calculamos a probabilidade de esse homem ser
> enfermeiro.
> Para ilustrar, vamos atribuir números a esse exemplo, conforme tabela abaixo:
> Nesse caso, o “novo” universo são os 120 homens, ao invés de todas as 200 pessoas no
> auditório. Assim, a probabilidade de ser um enfermeiro pode ser calculado pela razão entre os
> casos favoráveis (número de enfermeiros) e os casos possíveis (número de homens), nesse
> "novo" universo:
> O que fizemos foi dividir o número de enfermeiros e homens (interseção) pelo número de
> homens (evento que se sabe ter ocorrido).
> Dividindo tanto o numerador quanto o denominador pelo número de elementos de todo o
> Espaço Amostral n(U), obtemos a fórmula da probabilidade de condicional do evento E, dado o
> evento H, indicada por P(E|H):
> Probabilidade Condicional
> ​
> ​
> Homens
> Mulheres
> Totais
> Enfermeiros
> 40
> 50
> 90
> Dentistas
> 80
> 30
> 110
> Totais
> 120
> 80
> 200
> ​
> P =
> ​ =
> casos poss veis
> ıˊ
> casos favor veis
> aˊ
> ​
> n U
> (
> ′)
> n(A)
> P =
> ​ =
> 120
> 40
> ​3
> 1
> P =
> ​
> n(H)
> n(E ∩H)
>
> O evento que sabemos ter ocorrido (o evento "homem", no nosso exemplo) é chamado de
> evento a priori (ocorre antes). O outro evento é aquele cuja probabilidade queremos calcular
> (no nosso exemplo, o evento "enfermeiro"). Esse evento é chamado de evento a posteriori
> […]

## Teorema de Bayes (20)

### Q27 · #4000971559 · FGV Consultor do Tesouro Estadual - Ciências Econômicas (SEFAZ ES) 2021 · sem resposta

*Secretaria de Estado da Fazenda do Espírito Santo* · p. 82

As probabilidades de dois eventos A e B são P[A] = 0,5, P[B] = 0,8. A probabilidade condicional de A ocorrer dado que
B ocorre é P[A|B] = 0,6.
Assim, a probabilidade de que A ou B ocorram é igual a

- **A)** 0,56.
- **B)** 0,60.
- **C)** 0,76.
- **D)** 0,82. ✅
- **E)** 0,94.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> P G H =
> ( ∣
> )
> ​ =
> P(H)
> P(G ∩H)
> ​
> n(H)
> n(G ∩H)
> n(G ∩H) = n(G) −n G ∩
> =
> (
> H)
> 120 −60 = 60
> P G H =
> ( ∣
> )
> ​ =
> n(H)
> n(G ∩H)
> ​ =
> 180
> 60
> ​3
> 1
>
> GABARITO: LETRA D.
> O enunciado informa as probabilidades de A,
>  de B,
> ; e a probabilidade condicional de A
> dado B:
> Conhecendo a probabilidade da interseção, podemos calcular a probabilidade da união:
> O Teorema da Multiplicação pode ser visto como uma forma diferente de escrever a fórmula da
> probabilidade condicional.
> Como vimos, a probabilidade condicional é:
> O Teorema da Multiplicação fornece a probabilidade da interseção, a partir da probabilidade
> condicional:
> Ou seja, a probabilidade da interseção de dois eventos é o produto da probabilidade
> condicional pela probabilidade do evento a priori.
> Para o nosso exemplo anterior, vimos que a probabilidade de ter sido selecionado um
> enfermeiro, sabendo que foi homem é:
> Assim, conhecendo a probabilidade de selecionar um homem (evento a priori), podemos
> calcular a probabilidade de selecionar um enfermeiro homem (interseção).
> Para isso, vejamos novamente a tabela desse exemplo:
> P(A) = 0,5;
> P(B) = 0,8
> P A B =
> ( ∣
> )
> =
> P(B)
> P(A ∩B)
> 0,6
> ​ =
> 0,8
> P(A ∩B)
> 0,6
> P(A ∩B) = 0,8 × 0,6 = 0,48
> P(A ∪B) = P(A) + P(B) −P(A ∩B) = 0,5 + 0,8 −0,48 = 0,82
> Teorema da Multiplicação
> P B A =
> (
> ∣)
> ​
> P(A)
> P(A ∩B)
> ​
> ​
> P A ∩B = P B A ×P A
> (
> )
> ( ∣
> )
> (
> )
> ​
> P E H =
> ( ∣
> )
> ​3
> 1
>
> A probabilidade de selecionar um homem (evento a priori) é, pela definição clássica:
> Agora, podemos calcular a probabilidade da interseção P(E
>  H), pelo Teorema da
> Multiplicação:
> De fato, aplicando a definição clássica de probabilidade para calcular a interseção, a partir da
> tabela, temos:
> Observe que podemos aplicar o Teorema da Multiplicação, invertendo-se os eventos a priori e
> a posteriori. Se, em vez de
> , conhecêssemos
> , poderíamos calcular a
> probabilidade da interseção
>  como:
> Já conhecemos a probabilidade da interseção, mas vamos efetuar os cálculos com essa
> inversão?
> A probabilidade condicional de a pessoa selecionada ser homem, dado que é enfermeiro
> (homem ou mulher) é, pela tabela:
> E a probabilidade de selecionar um enfermeiro é, pela tabela (definição clássica):
> Com
>  e
> , podemos calcular a probabilidade da interseção
> ,
> aplicando-se o Teorema da Multiplicação:
> ​
> ​
> Homens
> Mulheres
> Totais
> Enfermeiros
> 40
> 50
> 90
> Dentistas
> 80
> 30
> 110
> Totais
> 120
> 80
> 200
> ​
> P(H) =
> ​ =
> n(U)
> n(H)
> ​ =
> 200
> 120
> 5
> 3
> ∩
> P E ∩H = P E H ×P H =
> (
> )
> ( ∣
> )
> (
> )
> ​ ×
> 3
> 1
> ​ =
> 5
> 3
> ​5
> 1
> P(E ∩H) =
> ​ =
> n(U)
> n(E ∩H)
> ​ =
> 200
> 40
> ​5
> 1
> P E H
> (
> ∣
> )
> P H E
> (
> ∣)
> P(E ∩H)
> […]

### Q28 · #62624738 · FGV Analista Legislativo - Especialidade: Estatística (ALE-RO) 2018 · sem resposta

*Assembleia Legislativa do Estado de Rondônia* · p. 87

Uma urna I contém inicialmente 4 bolas azuis e 6 bolas vermelhas; nessa ocasião, a urna II contém 5 bolas azuis e 4 bolas
vermelhas, e a urna III, 2 azuis e 7 vermelhas.
Uma bola é sorteada da urna I e colocada na urna II. Em seguida, uma bola é sorteada da urna II e colocada na urna III. Por
fim, uma bola é sorteada da urna III.
A probabilidade de que a bola sorteada da urna III seja azul é igual a

- **A)** 0,166.
- **B)** 0,182.
- **C)** 0,254. ✅
- **D)** 0,352.
- **E)** 0,368.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> P
> =
> (I)
> 1 −P(I)
> P(I) = P(F1) × P(F2∣F1)
> P(I) =
> ​ ×
> 20
> 1
> ​ =
> 20
> 1
> ​ =
> 400
> 1
> 0,0025
> P
> =
> (I)
> 1 −P(I) = 1 −0,0025 = 0,9975 = 99,75%
>
> A probabilidade de retirar uma bola azul da urna III depende de qual bola é retirada da urna II, que, por sua vez,
> depende de qual bola é retirada da urna I, conforme ilustrado abaixo:
> Na figura, temos as quantidades de bolas nas urnas, para cada caso, o que nos permite calcular a probabilidade de
> retirar uma bola azul ou vermelha, em cada etapa.
> Para encontrar a probabilidade de tirar uma bola azul, precisamos da interseção dos eventos subsequentes (retirada da
> urna 1, da urna 2 e da urna 3) e da união das possibilidades alternativas (isto é, dos diferentes caminhos).
> A probabilidade do primeiro caminho (superior) é dada por:
> A probabilidade do segundo caminho é:
> A probabilidade do terceiro caminho é dada por:
> A probabilidade do quarto caminho (inferior) é dada por:
> E a probabilidade de retirar uma bola azul, considerando todas essas possibilidades (mutuamente exclusivas) é, pelo
> princípio aditivo:
> P(A1 ∩A2 ∩A3) = P(A1) × P A2 A1 ×
> (
> ∣
> )
> P A3 A2 =
> (
> ∣
> )
> 0,4 × 0,6 × 0,3 = 0,072
> P(A1 ∩V 2 ∩A3) = P(A1) × P V 2 A1 ×
> (
> ∣
> )
> P A3 V 2 =
> (
> ∣
> )
> 0,4 × 0,4 × 0,2 = 0,032
> P(V 1 ∩A2 ∩A3) = P(V 1) × P A2 V 1 ×
> (
> ∣
> )
> P A3 A2 =
> (
> ∣
> )
> 0,6 × 0,5 × 0,3 = 0,09
> P(V 1 ∩V 2 ∩A3) = P(V 1) × P V 2 V 1 ×
> (
> ∣
> )
> P A3 V 2 =
> (
> ∣
> )
> 0,6 × 0,5 × 0,2 = 0,06
> P(A3) = P(A1 ∩A2 ∩A3) + P(A1 ∩V 2 ∩A3) + P(V 1 ∩A2 ∩A3) + P(V 1 ∩V 2 ∩A3)
> P(A3) = 0,072 + 0,032 + 0,09 + 0,06 = 0,254
> Independência de Eventos
>
> Eventos independentes são aqueles que não influenciam uns nos outros. Por exemplo, o
> resultado do lançamento de um dado em nada influencia o resultado de outro lançamento.
> Como fica a probabilidade condicional desses eventos, então?
> Vamos supor que o resultado de um lançamento de um dado tenha sido o número 3: A = {3}.
> Sabendo disso, qual é a probabilidade de um novo lançamento do dado ser B = {4}?
> Bem, o resultado do 1º lançamento (evento A) em nada influencia o 2º lançamento (evento B).
> Portanto, a probabilidade de o 2º lançamento ser 4 é a mesma (P = 1/6), independentemente
> do resultado do 1º lançamento.
> Isso quer dizer que, sendo A e B eventos independentes, a probabilidade condicional de B,
> sabendo que o evento A ocorreu, é igual à probabilidade de B (e vice-versa):
> Vamos a mais uma pergunta: sabendo que o resultado do 1º lançamento foi A = {3}, qual é a
> probabilidade de não sair 4 no 2º lançamento (evento
> )?
> […]

### Q30 · #62616131 · FGV Analista Legislativo - Especialidade: Estatística (ALE-RO) 2018 · sem resposta

*Assembleia Legislativa do Estado de Rondônia* · p. 105

10% das lâmpadas fabricadas pela empresa A queimam antes de 1000h de funcionamento. Das fabricadas pela empresa B, 5%
queima antes de 1000h de funcionamento. Das fabricadas pela empresa C, 1% queima antes de 1000h de funcionamento. Em
uma grande loja de varejo, 20% das lâmpadas em estoque são da marca A, 30% são da marca B e 50% são da marca C.
Uma lâmpada é escolhida ao acaso do estoque dessa loja. A probabilidade de que ela não queime antes de 1000h de
funcionamento é igual a

- **A)** 0,76.
- **B)** 0,84.
- **C)** 0,92.
- **D)** 0,96. ✅
- **E)** 0,98.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> A questão trabalha com o Teorema da Probabilidade Total, pois informa as probabilidades de durabilidade,
> condicionadas aos fabricantes, e pede a probabilidade de durabilidade, não condicionada.
> A probabilidade de a lâmpada não queimar antes de 1000h é complementar à probabilidade de ela queimar antes de
> 1000h:
> O enunciado informa que:
> 10% das lâmpadas fabricadas por A queimam antes de 1000h: P(Q|A) = 0,1;
> 5% das lâmpadas fabricadas por B queimam antes de 1000h: P(Q|B) = 0,05;
> 1% das lâmpadas fabricadas por C queimam antes de 1000h: P(Q|C) = 0,01;
> 20% das lâmpadas são fabricadas por A: P(A) = 0,2;
> 30% das lâmpadas são fabricadas por B: P(B) = 0,3;
> 50% das lâmpadas são fabricadas por C: P(C) = 0,5.
> Pelo Teorema da Probabilidade Total, temos:
> Substituindo os valores fornecidos, temos:
> P(C) = 0,4 × 0,1 + 0,7 × 0,9 = 0,04 + 0,63 = 0,67
> P
> ​ =
> (Q)
> 1 −P(Q)
> P(Q) = P Q A ×
> ( ∣)
> P(A) + P Q B ×
> ( ∣
> )
> P(B) + P(Q∣C) × P(C)
>
> Portanto, a probabilidade de a lâmpada não queimar é complementar:

### Q32 · #4001943776 · FGV Perito Criminal - Área I (PC MG) 2025 · sem resposta

*Polícia Civil do Estado de Minas Gerais* · p. 114

Um perito criminal está investigando o furto, sem arrombamento, do conteúdo em um cofre que bloqueia automaticamente a
sua abertura após três tentativas incorretas e consecutivas de se digitar a senha. A perícia indica que o suspeito tinha um
conjunto de 10 sequências possíveis de dígitos no momento do sinistro, sendo apenas uma a senha correta. O perito supõe
que o suspeito não tinha qualquer preferência entre as sequências que detinha e, por essa razão, todas teriam a mesma
probabilidade de serem escolhidas.Com base nessas informações e sabendo-se que uma sequência, uma vez utilizada, foi
descartada de novas escolhas, antes de o suspeito fazer qualquer tentativa, a probabilidade de ele conseguir abrir o cofre,
antes do bloqueio, por meio da senha correta era

- **A)** 8,1%.
- **B)** 25,0 %.
- **C)** 27,1%.
- **D)** 30,0%. ✅
- **E)** 32,1%.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Para abrir o cofre antes do bloqueio, o suspeito precisa acertar a senha na 1ª, na 2ª ou na 3ª tentativa. Sabendo que
> ele tem 10 sequências possíveis a serem testadas, sendo uma delas a senha correta, a probabilidade de ele acertar na 1ª
> tentativa é:
> Para acertar na 2ª tentativa, o suspeito precisa errar na 1ª tentativa (9 possibilidades, dentre 10) e acertar na 2ª,
> sabendo que restarão 9 sequências possíveis de serem testadas. A probabilidade de isso ocorrer é:
> Para acertar na 3ª tentativa, o suspeito precisa errar na 1ª tentativa (9 possibilidades, dentre 10), errar na 2ª tentativa (8
> possibilidades, dentre 9) e acertar na 3ª tentativa (1 possibilidade, dentre 8):
> Considerando que esses eventos são mutuamente excludentes, a probabilidade de um desses eventos ocorrer (união) é
> a soma das probabilidades:

### Q36 · #4001987088 · FGV Técnico Administrativo (TCE RR) 2025 · sem resposta

*Tribunal de Contas do Estado de Roraima* · p. 119

Para escapar do rebaixamento em um campeonato de futebol, o time F precisa ganhar pelo menos um dos dois jogos
restantes do campeonato.
Baseado no histórico desse time no campeonato, estima-se que a probabilidade de ele ganhar um jogo, dado que ele ganhou
o jogo anterior, é de 50%, e que a probabilidade de ele ganhar um jogo, dado que ele não ganhou o jogo anterior, é de 30%.
Sabendo que o time F vem de uma derrota, a probabilidade de que ele não seja rebaixado é estimada em

- **A)** 51%. ✅
- **B)** 50%.
- **C)** 49%.
- **D)** 45%. P TP M = ( ∣ ) P TP T = ( ∣) P(TP) P M TP = ( ∣ ) P(M) = 30%
- **E)** 40%.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Para que o time F não seja rebaixado, é necessário que ele ganhe pelo menos um de 2 jogos. Vamos calcular essa
> probabilidade pelo seu complementar, qual seja, de ele não ganhar ambos os jogos.
> Sabendo que a probabilidade de um time ganhar um jogo, dado que ele não ganhou o anterior é igual a 30%, então a
> probabilidade de ele não ganhar um jogo, dado que ele não ganhou o anterior é complementar:
> Sabendo que o time vem de uma derrota, a probabilidade de ele não ganhar o primeiro dos 2 jogos restantes é igual a
> 70% (0,7). E, sabendo que ele não ganhou o primeiro jogo, a probabilidade de ele não ganhar o segundo jogo é
> também igual a 70% (0,7). Portanto, a probabilidade de o time F ser rebaixado é o produto:
> E a probabilidade de o time não ser rebaixado é complementar:

### Q38 · #4001987424 · FGV Auditor de Controle Externo - Engenharia Civil (TCE RR) 2025 · sem resposta

*Tribunal de Contas do Estado de Roraima* · p. 123

Considere as seguintes afirmações sobre probabilidade e seus axiomas:
I. A probabilidade do espaço amostral S é igual a 1, ou seja, P(S) = 1.
II. Se dois eventos A e B são mutuamente exclusivos, então a probabilidade de sua união é dada por P(A∪B) = P(A) + P(B).
III. Se A e B são quaisquer eventos no espaço amostral, então P(Aᶜ) = 1 − P(A), em que Aᶜ é o complementar de A.
IV. Se A e B são eventos independentes, então a probabilidade de sua interseção é zero.
Está correto o que se afirma em

- **A)** I, II e III, apenas. ✅
- **B)** I, II e IV, apenas.
- **C)** I e II, apenas.
- **D)** II, III e IV, apenas.
- **E)** I, II, III e IV.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Vamos analisar as afirmativas. Em relação à primeira, a probabilidade associada a todo o Espaço Amostral é, de fato,
> igual a 1. Logo, a afirmativa I está correta.
> Em relação à segunda, a probabilidade da união de 2 eventos A e B quaisquer é:
> Se A e B forem mutuamente exclusivos, a probabilidade da interseção é nula, logo, a probabilidade da união é igual
> à soma das probabilidades:
> Portanto, a afirmativa II está correta.
> P(A ∪B) = P(A) + P(B) −P(A ∩B)
> P(A ∪B) = P(A) + P(B)
>
> Em relação à terceira, a probabilidade do evento complementar é igual a 1 menos a probabilidade do evento:
> Logo, a afirmativa III está correta.
> Em relação à quarta, se A e B forem independentes, então a probabilidade da interseção é igual ao produto das
> probabilidades. A probabilidade da interseção é nula para eventos mutuamente excludentes. Logo, a afirmativa IV está
> errada.

### Q39 · #4001987425 · FGV Auditor de Controle Externo - Engenharia Civil (TCE RR) 2025 · sem resposta

*Tribunal de Contas do Estado de Roraima* · p. 124

Considere dois eventos A e B em um espaço amostral S. Sobre esses eventos, são feitas as seguintes afirmações:
I. Dois eventos A e B são independentes se P(A∩B) = P(A)⋅P(B).
II. Se P(A∣B) = P(A), então A e B são independentes.
III. A probabilidade condicional de A dado B é calculada por P(A∣B) = P(A∩B)/P(B), desde que P(B) > 0.
IV. Se A e B forem mutuamente exclusivos, então P(A∣B) = 0 para P(B) > 0.
V. Eventos mutuamente exclusivos são sempre independentes.
Estão corretas as afirmativas

- **A)** I, II e III, apenas.
- **B)** I, III e IV, apenas.
- **C)** III, IV e V, apenas.
- **D)** I, II, III e IV, apenas. ✅
- **E)** I, II, III, IV e V.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> P A
> =
> (
> c)
> 1 −P(A)
>
> GABARITO: LETRA D.
> Vamos analisar as afirmativas. Em relação à primeira, se dois eventos são independentes, então a probabilidade da
> interseção é igual ao produto das probabilidades. E vice-versa! Se a probabilidade da interseção de 2 eventos é igual
> ao produto das probabilidades, podemos concluir que os eventos são independentes. Portanto, a afirmativa I está
> correta.
> Em relação à segunda, para eventos independentes, a probabilidade condicionada é igual à não condicionada.
> Portanto, se
> , podemos concluir que A e B são independentes. Logo, a afirmativa II está correta.
> Em relação à terceira, a probabilidade condicional de A dado B é igual à probabilidade da interseção dividida pela
> probabilidade do evento a priori (B):
> Isso vale sempre que
> , porque para
> , a razão se torna infinita. Logo, a afirmativa III está correta.
> Em relação à quarta, para eventos mutuamente exclusivos, a probabilidade da interseção é nula, logo a probabilidade
> condicional também é:
> De fato, se ocorreu um dos eventos, o outro não pode ocorrer. Portanto, a afirmativa IV está correta.
> Em relação à quinta, para eventos mutuamente exclusivos, a probabilidade da interseção é nula; e para eventos
> independentes, a probabilidade da interseção é igual ao produto das probabilidades:
> Portanto, eventos mutuamente exclusivos são necessariamente dependentes (a menos que a probabilidade de um dos
> eventos seja nula, para que o produto seja igual a zero). Logo, a afirmativa V está errada.

### Q43 · #4001425866 · FGV Analista Judiciário - Área Apoio Especializado - Estatística (TJ SE) 2023 · sem resposta

*Tribunal de Justiça do Estado de Sergipe* · p. 128

Se P(B) = P(A | B) = P(C | A ∩ B) = 1/2 , então P(A ∩ B ∩ C) é igual a:

- **A)** 1/2;
- **B)** 1/4;
- **C)** 1/8; ✅
- **D)** 1/16;
- **E)** 1/32.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Para resolver essa questão, podemos utilizar o teorema da multiplicação, para calcular a probabilidade da interseção,
> pelo produto da probabilidade condicional pela probabilidade do evento a priori:
> P(A ∩B ∩C) = P(A).P(B).P(C)
> P(A ∩B ∩C) = P C A ∩B ×
> ( ∣
> )
> P(A ∩B)
>
> Sabemos que
> . Para calcular
> , utilizamos o teorema da multiplicação novamente:
> Sabendo que
>  e
> , temos:
> E a probabilidade da interseção dos 3 eventos é:

### Q44 · #4001315672 · FGV Professor - Educação Infantil e Ensino Fundamental (Pref São Paulo/SP) 2022 · sem resposta

*Prefeitura de São Paulo (SP)* · p. 129

A professora da turma do 4º ano propôs um jogo de “Par ou Ímpar” diferente.
Para isso, ela organizou a turma em duplas e entregou 2 dados convencionais para cada dupla. Na sua vez de jogar, os
jogadores decidem quem será par e quem será ímpar, lançam os 2 dados e multiplicam os pontos sorteados. Por exemplo, se
o jogador escolher par, lançar os dados e sortear 2 e 4, ele ganha a rodada (2 x 4 = 8 e 8 é par), mas se sair 3 e 5, o seu
adversário será o vencedor da rodada (3 x 5 = 15 e 15 é ímpar). Ao final de 10 rodadas, ganha o jogo quem tiver sucesso em
mais rodadas.
Sobre esse jogo, é correto afirmar que

- **A)** o jogador que escolher par tem mais chance de ganhar a rodada. ✅
- **B)** o jogador que ganhar a primeira rodada tem mais chance de vencer o jogo.
- **C)** o jogador que escolher ímpar tem mais chance de ganhar a rodada.
- **D)** o jogador que sortear 6 em cada dado tem mais chance de ganhar a rodada.
- **E)** os dois jogadores têm a mesma chance de ganhar a rodada.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> O produto de números será par se ao menos um deles for par; e será ímpar apenas se ambos forem ímpares.
> Considerando que, em cada dado, há 3 números ímpares, dentre 6, a probabilidade de sair um número ímpar é
> E a probabilidade de sair um número ímpar em ambos os dados (interseção de eventos independentes), que
> corresponde à probabilidade de o jogador que escolher ímpar ganhar, é o produto:
> P C A ∩B =
> ( ∣
> )
> ​2
> 1
> P(A ∩B)
> P(A ∩B) = P(A∣B) × P(B)
> P A B =
> ( ∣
> )
> ​2
> 1
> P(B) =
> ​2
> 1
> P(A ∩B) =
> ​ ×
> 2
> 1
> ​ =
> 2
> 1
> ​4
> 1
> P(A ∩B ∩C) =
> ​ ×
> 2
> 1
> ​ =
> 4
> 1
> ​8
> 1
> p
> ​ =
> i
> ​ =
> 6
> 3
> ​2
> 1
> p
> ​ =
> ii
> ​ ×
> 2
> 1
> ​ =
> 2
> 1
> ​4
> 1
>
> Logo, a probabilidade de o jogador que escolher par ganhar é o complemento:
> Assim, a probabilidade de o jogador que escolher par ganhar é maior do que a do jogador que escolher ímpar.

### Q45 · #4001335346 · FGV Analista Tributário da Receita Federal do Brasil (RFB) 2023 · sem resposta

*Receita Federal do Brasil* · p. 130

Ana vai passar o fim de semana em sua casa de praia. A previsão do tempo diz que a probabilidade de chuva no sábado é de
30%, e a probabilidade de chuva no domingo é de 40%.
Nesse caso, a probabilidade de que Ana consiga ir à praia no fim de semana sem pegar chuva é de

- **A)** 46%.
- **B)** 55%.
- **C)** 63%.
- **D)** 88%. ✅
- **E)** 92%.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Para que Ana consiga ir à praia no fim de semana, ela pode ir sábado OU domingo, ou seja, é necessário que não
> chova sábado OU não chova domingo, que corresponde ao complemento da interseção de chover sábado e domingo:
> Por serem eventos independentes, a probabilidade da interseção é o produto das probabilidades. Sendo a
> probabilidade de chover sábado
>  e a probabilidade de chover domingo
> , então a
> probabilidade da interseção é:
> E a probabilidade desejada é complementar:

### Q47 · #4001377810 · FGV Analista Econômico Financeiro - Gestão Estatística (BANESTES) 2023 · sem resposta

*Banco do Estado do Espírito Santo* · p. 132

Uma seguradora trabalha com 2 tipos de seguros de saúde: um básico e outro não básico (porque inclui alguns itens
adicionais). Ontem, ela vendeu dois seguros. Admitindo que são iguais as probabilidades de venda de seguros básicos e não
básicos, a probabilidade condicional de que um desses seguros seja básico, dado que o outro era não básico, é igual a

- **A)** 1/4.
- **B)** 1/3.
- **C)** 1/2.
- **D)** 2/3. ✅
- **E)** 3/4.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> O enunciado informa que foram vendidos dois seguros e pede a probabilidade condicional de que um dos seguros
> vendidos tenha sido o plano básico, dado que o outro não era básico, que pode ser calculada como:
> Sabendo que a probabilidade de a seguradora vender o seguro básico é igual à probabilidade de ela vender o seguro
> não básico (50% cada), então:
> a probabilidade de ela vender 2 seguros básicos é
> ;
> a probabilidade de ela vender 2 seguros não básicos é
> ; e
> a probabilidade de ela vender um seguro básico e um seguro não básico, em qualquer ordem, é
> .
> E a probabilidade de ter sido vendido um seguro não básico é a soma:
> Assim, a probabilidade condicional desejada é:
> P Pr =
> (
> )
> 40% + 5,56% = 45,56%
> P B N
> =
> (
> ∣
> )
> ​
> P(N)
> P(B ∩N)
> P(B ∩B) =
> ​ ×
> 2
> 1
> ​ =
> 2
> 1
> ​4
> 1
> P(N ∩N) =
> ​ ×
> 2
> 1
> ​ =
> 2
> 1
> ​4
> 1
> P(B ∩N) =
> 2 ×
> ​ ×
> 2
> 1
> ​ =
> 2
> 1
> ​2
> 1
> P(N) = P(N ∩N) + P(B ∩N) =
> ​ +
> 4
> 1
> ​ =
> 2
> 1
> ​ =
> 4
> 1 + 2
> ​4
> 3

### Q48 · #4001377867 · FGV Analista Econômico Financeiro - Gestão Estatística (BANESTES) 2023 · sem resposta

*Banco do Estado do Espírito Santo* · p. 133

Considere o lançamento de um dado equilibrado (ou seja, todas as seis faces do dado têm a mesma chance). Se o número
de pontos obtidos for no máximo 5, diz-se que o evento X ocorreu.
Se o número de pontos obtidos for par, diz-se que o evento Y ocorreu.
A probabilidade condicional de X dado Y é igual a

- **A)** 1/2.
- **B)** 2/3. ✅
- **C)** 2/5.
- **D)** 1/3.
- **E)** 5/6.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> A probabilidade condicional de X dado Y é dada por:
> Sabendo que Y representa os números pares do dado, temos:
> Considerando que X representa os números menores ou iguais a 5, então a interseção entre X e Y corresponde aos
> números pares menores ou iguais a 5, quais sejam, 2 e 4:
> E a probabilidade condicional desejada é:
> P B N
> =
> (
> ∣
> )
> ​ =
> ​ ×
> 2
> 1
> ​ =
> 3
> 4
> ​3
> 2
> P X Y
> =
> (
> ∣)
> ​
> P(Y )
> P(X ∩Y )
> P(Y ) =
> ​6
> 3
> P(X ∩Y ) =
> ​6
> 2
> P X Y
> =
> (
> ∣)
> ​ =
> ​3
> 2

### Q49 · #4001335996 · FGV Auditor Fiscal da Receita Federal do Brasil (RFB) 2023 · sem resposta

*Receita Federal do Brasil* · p. 134

A partida decisiva Maiorais x Geniais envolve uma grande incógnita. O goleiro Pega tudo, dos Geniais, está machucado, e
a probabilidade de sua presença em campo é de 60%. Das últimas 10 partidas entre as equipes com Pega tudo no gol,
os Geniais ganharam 7 e perderam 3. Porém, nas últimas 4 vezes em que Pega tudo esteve ausente, os Maiorais venceram 3 e
só perderam 1.
Usando esses dados, a probabilidade que os Geniais saiam vencedores do confronto é estimada em

- **A)** 76%.
- **B)** 68%.
- **C)** 60%.
- **D)** 58%.
- **E)** 52%. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> A probabilidade de o time Geniais vencer, independentemente de o goleiro Pegatudo jogar ou não, pode ser calculada
> pelo Teorema da Probabilidade Total:
> O enunciado informa que:
> A probabilidade de o goleiro Pegatudo jogar é
> ; logo, a probabilidade de ele não jogar é
> complementar
> ;
> O time Geniais venceu 7 de 10 partidas, quando o goleiro esteve presente
> ; e
> O time Geniais venceu 1 de 4 partidas, quando o goleiro não esteve presente
> .
> Substituindo esses dados na fórmula da Probabilidade Total, temos:

### Q51 · #4001377794 · FGV Analista Econômico Financeiro - Gestão Estatística (BANESTES) 2023 · sem resposta

*Banco do Estado do Espírito Santo* · p. 137

Em relação a probabilidade de eventos, avalie se as afirmativas a seguir são falsas (F) ou verdadeiras (V).
( ) Segundo o enfoque frequentista, a probabilidade de ocorrência de um evento A é igual ao quociente entre o número de
elementos que estão em A e o número total de elementos no espaço amostral.
( ) Dois eventos mutuamente excludentes são necessariamente independentes entre si.
( ) Se a probabilidade condicional de um evento A dado um evento B é igual à probabilidade de B ocorrer, então A e B
são independentes.
As afirmativas são, respectivamente,

- **A)** F – F – F. ✅
- **B)** F – V – V.
- **C)** V – V – F.
- **D)** V – F – F.
- **E)** F – V – F.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Em relação à primeira afirmativa, a probabilidade é igual ao quociente entre o número de elementos do evento e o
> número total de elementos do espaço amostral, segundo o enfoque clássico. Segundo o enfoque frequentista, a
> probabilidade é o limite do quociente entre o número de ocorrências do evento e o número total de repetições,
> quando este tende a infinito:
> Assim, a primeira afirmativa é falsa.
> Em relação à segunda afirmativa, eventos mutuamente excludentes são aqueles sem interseção, enquanto eventos
> independentes são aqueles cuja probabilidade da interseção é igual ao produto das probabilidades. Portanto, eventos
> mutuamente excludentes (com probabilidade diferente de zero) são necessariamente dependentes, pois a
> probabilidade da interseção (que é nula) é diferente do produto das probabilidades. Assim, a segunda afirmativa é
> falsa.
> Em relação à terceira afirmativa, se a probabilidade do evento A dado B é igual à probabilidade do evento B, então:
> P D∣P
> =
> (
> )
> ​ =
> 0,8 × 0,1 + 0,05 × 0,9
> 0,8 × 0,1
> ​ =
> 0,08 + 0,045
> 0,08
> ​ =
> 0,125
> 0,08
> ​ =
> 125
> 80
> 0,64 = 64%
> P = lim
> ​
> ​
> N→∞N
> n
> P A B =
> ( ∣
> )
> ​ =
> P(B)
> P(A ∩B)
> P(B)
> P(A ∩B) = P(B)
> [
> ]2
>
> Como a probabilidade da interseção é diferente do produto das probabilidades, então concluímos que os eventos não
> são independentes. Logo, a terceira afirmativa é falsa.

### Q52 · #4001228284 · FGV Analista Técnico - Especialidade Nível Superior/Qualquer área de formação (TCE TO) 2022 · sem resposta

*Tribunal de Contas do Estado do Tocantins* · p. 139

Dois eventos A e B têm probabilidades iguais a 0,5 e 0,6, respectivamente. A probabilidade condicional de A ocorrer
dado que B ocorre é igual a 0,8.
Assim, a probabilidade de B ocorrer dado que A ocorre é igual a:

- **A)** 0,96; ✅
- **B)** 0,82;
- **C)** 0,54;
- **D)** 0,36;
- **E)** 0,24.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> P(A) = 0,5;
> P(B) = 0,8
> P A B =
> ( ∣
> )
> =
> P(B)
> P(A ∩B)
> 0,6
> ​ =
> 0,8
> P(A ∩B)
> 0,6
> P(A ∩B) = 0,8 × 0,6 = 0,48
> P(A ∪B) = P(A) + P(B) −P(A ∩B) = 0,5 + 0,8 −0,48 = 0,82
>
> GABARITO: LETRA A.
> O enunciado informa as probabilidades de A,
>  de B,
> ; e a probabilidade condicional de A
> dado B:
> Agora, podemos calcular a probabilidade condicional de B dado A:

### Q53 · #4001042364 · FGV Especialistas em Saúde - Estatístico (Pref Manaus/AM) 2021 · sem resposta

*Prefeitura de Manaus (AM)* · p. 140

A urna I contém quatro bolas brancas e seis pretas; a urna II contém quatro bolas brancas e cinco pretas. Sorteamos uma
bola da urna I e a colocamos na urna II. Em seguida, sorteamos uma bola da urna II.
A probabilidade de que essa segunda bola sorteada seja branca é igual a

- **A)** 0,24.
- **B)** 0,30.
- **C)** 0,36.
- **D)** 0,40.
- **E)** 0,44. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Precisamos calcular a probabilidade de a segunda bola ser branca, independentemente da primeira bola, que pode ser
> branca ou preta. Para isso, podemos utilizar o Teorema da Probabilidade Total:
> A primeira bola é retirada da urna 1, que possui 4 bolas brancas e 6 bolas pretas. A probabilidade de retirar uma bola
> branca é:
> P(A) = 0,5;
> P(B) = 0,6
> P A B =
> ( ∣
> )
> =
> P(B)
> P(A ∩B)
> 0,8
> ​ =
> 0,6
> P(A ∩B)
> 0,8
> P(A ∩B) = 0,8 × 0,6 = 0,48
> P B A =
> (
> ∣)
> ​ =
> P(A)
> P(A ∩B)
> ​ =
> 0,5
> 0,48
> 0,96
> P(B2) = P B2 B1 ×
> (
> ∣
> )
> P(B1) + P(B2∣P1) × P(P1)
> P(B1) =
> ​ =
> 10
> 4
> 0,4
>
> E a probabilidade de retirar uma bola preta é:
> Supondo que a primeira bola é branca, então na urna 2 haverá 5 bolas brancas e 5 bolas pretas. A probabilidade de
> retirar uma bola branca nessa situação é:
> Supondo que a primeira bola é preta, então na urna 2 haverá 4 bolas brancas e 6 bolas pretas. A probabilidade de
> retirar uma bola branca nessa situação é:
> Substituindo esses dados na fórmula da Probabilidade Total, temos:

### Q55 · #4001243783 · FGV Analista Judiciário - Área Administrativa - Estatístico (Poder Judiciário da União) 2022 · sem resposta

*Tribunal Regional do Trabalho do Maranhão (16ª Região)* · p. 143

Atenção: tabelas das distribuições Normal-padrão e t-Student encontram-se abaixo. Use-as, se precisar.
Distribuição t de Student
P A B ,
( ∣
) P(A ∪B)
P(A ∩B)

Avalie se as afirmativas a seguir, acerca de dois eventos A e B com probabilidades P[A] > 0 e P[B] > 0, são falsas (F) ou
verdadeiras (V):
I. Se A e B são mutuamente exclusivos então não são independentes.
II. Se A e B são independentes então P[A∩B] > 0.
III. Se A e B não são independentes, então P[A|B] ≠ P[A].
As afirmativas são respectivamente

- **A)** V, V e F.
- **B)** V, F e F.
- **C)** F, F e F.
- **D)** F, V e V.
- **E)** V, V e V. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> O enunciado informa que A e B são eventos com probabilidade maior que zero. Em relação à afirmativa I, eventos
> mutuamente exclusivos são aqueles em que um não ocorre se o outro ocorre, o que caracteriza eventos
> dependentes. Afinal, a probabilidade de um ocorrer, dado que o outro ocorreu, é nula e, portanto, diferente da
> probabilidade não condicionada:
> P A B =
> ( ∣
> )
> 0 =P(A)
>
> Assim, a afirmativa I é verdadeira, pois, de fato, esses eventos não são independentes.
> Em relação à afirmativa II, a probabilidade da interseção de eventos independentes é o produto das probabilidades:
> Sabendo que ambas as probabilidades são maiores que zero, então o produto também é maior que zero. Portanto, a
> afirmativa II é verdadeira.
> Em relação à afirmativa III, para eventos dependentes, a probabilidade condicionada é diferente da probabilidade
> não condicionada:
> Logo, a afirmativa III também é verdadeira.
> 8.6 Eventos Independentes
> Eventos independentes são aqueles que não influenciam uns nos outros. Por exemplo, se
> lançarmos um dado e uma moeda, o resultado do lançamento do dado em nada influencia o
> resultado do lançamento da moeda.
> O estudo desses eventos faz parte da Teoria da Probabilidade, por isso, vamos começar esta
> aula com alguns conceitos dessa matéria.
> A Teoria da Probabilidade é o ramo da Estatística que estuda experimentos e fenômenos
> aleatórios, cujos resultados são incertos, como o lançamento de um dado ou de uma moeda e
> sorteios.
> Embora os resultados sejam incertos, se tais experimentos ou fenômenos são repetidos muitas
> vezes, é possível encontrar certo padrão em seus resultados. Se lançarmos uma moeda comum
> muitas vezes esperamos que, em torno de metade das vezes, a face superior seja cara e, na
> outra metade, coroa.
> O Espaço Amostral (U) é o conjunto de todos os resultados possíveis. Por exemplo, no
> lançamento de um dado (com 6 faces), o Espaço Amostral é o conjunto:
> U = {1, 2, 3, 4, 5, 6}
> Observamos que o Espaço Amostral apresenta 6 elementos, o que podemos representar como:
> n(U) = 6
> P B A =
> (
> ∣)
> 0 =P(B)
> P(A ∩B) = P(A) × P(B)
> P A B =
> ( ∣
> ) P(A)
> Eventos Independentes
> Noções de Probabilidade
>
> Um evento é todo e qualquer subconjunto do Espaço Amostral. No lançamento de um dado,
> podemos chamar de evento A que representa resultados pares. Portanto, o evento A é o
> subconjunto:
> A = {2, 4, 6}
> Observamos que o evento A apresenta 3 elementos, o que podemos representar como:
> n(A) = 3
> […]

### Q59 · #4000988827 · FGV Soldado Bombeiro Militar (CBM AM) 2021 · sem resposta

*Corpo de Bombeiros Militar do Estado do Amazonas* · p. 164

Márcia tem uma ficha amarela, uma ficha verde e duas vermelhas. Joana tem duas fichas amarelas e uma ficha verde.
Cada uma delas escolhe aleatoriamente uma de suas fichas e mostra para a outra.
A probabilidade de que as fichas mostradas tenham a mesma cor é:

- **A)** 1/12.
- **B)** 1/7.
- **C)** 1/6.
- **D)** 1/4. ✅
- **E)** 1/3.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> As duas fichas mostradas terão a mesma cor, caso ambas selecionem fichas amarelas ou ambas selecionem fichas
> verdes. Considerando que Márcia possui 1 ficha amarela, dentre 4 fichas no total, a probabilidade de Márcia selecionar
> uma ficha amarela é a razão:
> Considerando que Joana possui 2 fichas amarelas, dentre 3 fichas no total, a probabilidade de Joana selecionar uma
> ficha amarela é:
> E a probabilidade de ambas selecionarem fichas amarelas (uma E outra) é o produto (interseção de eventos
> independentes):
> Similarmente, considerando que Márcia possui 1 ficha verde, dentre 4 fichas, a probabilidade de ela selecionar uma
> verde é:
> E considerando que Joana possui 1 ficha verde, dentre 3 fichas, a probabilidade de ela selecionar uma ficha verde é:
> Portanto, a probabilidade de ambas selecionarem fichas verde é o produto (interseção de independentes):
> P
> ​(A) =
> M
> ​4
> 1
> P
> ​(A) =
> J
> ​3
> 2
> P(A) =
> ​ ×
> 4
> 1
> ​ =
> 3
> 2
> ​
> 12
> 2
> P
> ​(V ) =
> M
> ​4
> 1
> P
> ​(V ) =
> J
> ​3
> 1
>
> Considerando que esses eventos são mutuamente excludentes, a probabilidade de ocorrer um OU outro (união) é a
> soma:

### Q60 · #4000873792 · FGV Analista de Pesquisa E Informações - Estatística (FUNSAÚDE CE) 2021 · sem resposta

*Fundação Regional de Saúde do Estado do Ceará (CE)* · p. 174

Dois eventos independentes A e B têm probabilidades respectivas iguais a 0,4 e 0,5. A probabilidade de A∪B ocorrer é igual a

- **A)** 0,5
- **B)** 0,6
- **C)** 0,7 ✅
- **D)** 0,8
- **E)** 0,9

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> A probabilidade da interseção de eventos independentes é o produto das probabilidades de cada evento:
> Logo, a probabilidade da união é:

### Q61 · #4000874038 · FGV Analista de Pesquisa E Informações - Estatística (FUNSAÚDE CE) 2021 · sem resposta

*Fundação Regional de Saúde do Estado do Ceará (CE)* · p. 174

Em uma população, 10% das pessoas têm uma dada comorbidade. Se quatro pessoas forem aleatoriamente sorteadas, com
reposição, dessa população, a probabilidade de que ao menos uma apresente a referida comorbidade é, aproximadamente,
igual a

- **A)** 0,34. ✅
- **B)** 0,42.
- **C)** 0,54.
- **D)** 0,66.
- **E)** 0,78.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> A probabilidade de pelo menos uma de 4 pessoas sorteadas apresentar comorbidade pode ser calculada pelo seu
> complemento, qual seja de que as 4 pessoas não apresentem comorbidade:
> Sabendo que 10% das pessoas apresentam comorbidade, a proporção de pessoas que não apresentam comorbidade é
> complementar:
> E a probabilidade de as 4 pessoas não apresentarem comorbidade é o produto (interseção de eventos independentes):
> E a probabilidade de pelo menos uma pessoa apresentar comorbidade é complementar:

## Mapa de headings

Lido pelo simulado-banco, banco-questoes e bloco-banco (coluna Ref. TEC = #id da questão).

| # | Heading | Ref. TEC | Como |
| --- | --- | --- | --- |
| 1 | [[P1 - Estatística#Problemas Introdutórios de Probabilidade: Eventos Equiprováveis e Abordagem Frequentista]] | #4001313896 | página |
| 4 | [[P1 - Estatística#Problemas Introdutórios de Probabilidade: Eventos Equiprováveis e Abordagem Frequentista]] | #4001947353 | página |
| 7 | [[P1 - Estatística#Problemas Introdutórios de Probabilidade: Eventos Equiprováveis e Abordagem Frequentista]] | #4001425820 | página |
| 8 | [[P1 - Estatística#Problemas Introdutórios de Probabilidade: Eventos Equiprováveis e Abordagem Frequentista]] | #4001336038 | página |
| 9 | [[P1 - Estatística#Problemas Introdutórios de Probabilidade: Eventos Equiprováveis e Abordagem Frequentista]] | #4001080550 | página |
| 10 | [[P1 - Estatística#Problemas Introdutórios de Probabilidade: Eventos Equiprováveis e Abordagem Frequentista]] | #4001042367 | página |
| 12 | [[P1 - Estatística#Problemas Introdutórios de Probabilidade: Eventos Equiprováveis e Abordagem Frequentista]] | #4001269758 | página |
| 16 | [[P1 - Estatística#Problemas Introdutórios de Probabilidade: Eventos Equiprováveis e Abordagem Frequentista]] | #4001215774 | página |
| 17 | [[P1 - Estatística#Problemas Introdutórios de Probabilidade: Eventos Equiprováveis e Abordagem Frequentista]] | #4001269930 | página |
| 18 | [[P1 - Estatística#Problemas Introdutórios de Probabilidade: Eventos Equiprováveis e Abordagem Frequentista]] | #62120906 | página |
| 20 | [[P1 - Estatística#Problemas Introdutórios de Probabilidade: Eventos Equiprováveis e Abordagem Frequentista]] | #4001313888 | página |
| 21 | [[P1 - Estatística#Problemas Introdutórios de Probabilidade: Eventos Equiprováveis e Abordagem Frequentista]] | #4001460648 | página |
| 22 | [[P1 - Estatística#Problemas Introdutórios de Probabilidade: Eventos Equiprováveis e Abordagem Frequentista]] | #4000991468 | página |
| 23 | [[P1 - Estatística#Problemas Introdutórios de Probabilidade: Eventos Equiprováveis e Abordagem Frequentista]] | #4001041028 | página |
| 24 | [[P1 - Estatística#Problemas Introdutórios de Probabilidade: Eventos Equiprováveis e Abordagem Frequentista]] | #4001269813 | página |
| 26 | [[P1 - Estatística#Eventos Independentes e Eventos Mutuamente Excludentes]] | #4001015754 | curadoria |
| 27 | [[P1 - Estatística#Teorema de Bayes]] | #4000971559 | página |
| 28 | [[P1 - Estatística#Teorema de Bayes]] | #62624738 | página |
| 30 | [[P1 - Estatística#Teorema de Bayes]] | #62616131 | página |
| 32 | [[P1 - Estatística#Teorema de Bayes]] | #4001943776 | página |
| 36 | [[P1 - Estatística#Teorema de Bayes]] | #4001987088 | página |
| 38 | [[P1 - Estatística#Teorema de Bayes]] | #4001987424 | página |
| 39 | [[P1 - Estatística#Teorema de Bayes]] | #4001987425 | página |
| 43 | [[P1 - Estatística#Teorema de Bayes]] | #4001425866 | página |
| 44 | [[P1 - Estatística#Teorema de Bayes]] | #4001315672 | página |
| 45 | [[P1 - Estatística#Teorema de Bayes]] | #4001335346 | página |
| 47 | [[P1 - Estatística#Teorema de Bayes]] | #4001377810 | página |
| 48 | [[P1 - Estatística#Teorema de Bayes]] | #4001377867 | página |
| 49 | [[P1 - Estatística#Teorema de Bayes]] | #4001335996 | página |
| 51 | [[P1 - Estatística#Teorema de Bayes]] | #4001377794 | página |
| 52 | [[P1 - Estatística#Teorema de Bayes]] | #4001228284 | página |
| 53 | [[P1 - Estatística#Teorema de Bayes]] | #4001042364 | página |
| 55 | [[P1 - Estatística#Teorema de Bayes]] | #4001243783 | página |
| 56 | [[P1 - Estatística#Problemas Introdutórios de Probabilidade: Eventos Equiprováveis e Abordagem Frequentista]] | #260653868 | curadoria |
| 59 | [[P1 - Estatística#Teorema de Bayes]] | #4000988827 | página |
| 60 | [[P1 - Estatística#Teorema de Bayes]] | #4000873792 | página |
| 61 | [[P1 - Estatística#Teorema de Bayes]] | #4000874038 | página |
