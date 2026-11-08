---
tipo: caderno-tec
data: 2026-11-06
idCaderno: 108013227
caderno: "C02. ESTAT Básica (Questões - FCC) - Ninja - Guruja"
materia: Estatística
questoes: 15
pontos: "[[Questoes/Pontos/2026-11-06 C02 ESTAT Básica (Questões - FCC) - Ninja - Guruja]]"
---
# Caderno — C02. ESTAT Básica (Questões - FCC) - Ninja - Guruja (06/11/2026)

Texto do TEC, gravado por `PY/tec-caderno-nota.py` para a `/absorver-caderno` montar itens combinados. Não edite à mão: regerar sobrescreve. O ponto cobrado de cada questão fica na nota de [[Questoes/Pontos/2026-11-06 C02 ESTAT Básica (Questões - FCC) - Ninja - Guruja|pontos]].

Status: sem resposta 15. Bancas: FCC 13, FUNDATEC 1, VUNESP 1.

## Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações) (5)

### Q11 · #3820403 · FCC Analista de Regulação de Serviços Públicos Delegados (ARPE) 2026 · sem resposta

Os irmãos Santos são 4: Ana, Bete, Daniel e Diego. Daniel e Diego são gêmeos e usam roupas distintas. Os quatro irmãos querem tirar uma foto, com todos sentados em fila, mas os gêmeos querem ficar um ao lado do outro. Eles podem se sentar para tirar a foto de

- **A)** 18 maneiras.
- **B)** 4 maneiras.
- **C)** 8 maneiras.
- **D)** 16 maneiras.
- **E)** 12 maneiras. ✅

Gabarito: **E**

> [!quote]- Comentário do TEC
> Como Daniel e Diego necessariamente devem ficar lado a lado, podemos inicialmente considerá-los como uma única pessoa. Vamos chamar essa pessoa de "D"
>
> É como se nós os amarrássemos com uma corda, e tratássemos esse conjunto como uma única pessoa.
>
> No final da resolução, vamos considerar que essas 2 pessoas podem trocar de lugar entre si.
>
> Vamos lá?
>
> Tínhamos 4 pessoas: A, B, D1, D2 (sendo D1 = Daniel e D2 = Diego).
>
> Como amarramos D1 e D2, agora eles formam uma única pessoa "D".
>
> Assim, ficamos com 3 pessoas: A, B e D.
>
> A quantidade de maneiras de ordenar essas 3 pessoas é dada pela permutação de 3 elementos:
>
> 3! = 3 \times 2 \times 1 = 6
>
> Vamos listar alguns desses casos, somente para ajudar na visualização? Ou melhor, como são pouco casos, podemos listar todos:
>
>  ABD
>  ADB
>  BAD
>  BDA
>  DAB
>  DBA
>
> Acontece que, para cada um desses 6 casos acima, temos 2 opções:
>
>  "D" com D1 à esquerda de D2
>  "D" com D1 à direita de D2
>
> Para cada um dos 6 casos, temos 2 opções.
>
> Logo, para os 6 casos, temos um total de 6 \times 2 = 12 possibilidades. Vejamos alguns casos:
>
>  ABD1D2, ABD2D1
>  AD1D2B, AD2D1B
>  assim sucessivamente
>
> Portanto, eles podem se sentar de 12 maneiras diferentes.
>
> **Gabarito: Letra E.**

### Q12 · #3560062 · FCC Auditor Fiscal da Fazenda Estadual (SEFAZ PI) 2025 · sem resposta

O secretário de obras de uma prefeitura precisa distribuir 7 projetos de melhoria entre 3 departamentos. Devido à sua complexidade, o Departamento Central deve receber exatamente 3 projetos, enquanto os outros dois departamentos devem receber, cada um, exatamente 2 projetos. O número de maneiras que essa distribuição pode ser realizada é:

- **A)** 420
- **B)** 630
- **C)** 210
- **D)** 105
- **E)** 315

Gabarito: sem gabarito confiável

> [!quote]- Comentário do TEC
> Nesta questão usaremos a **combinação** de elementos para calcular de quantas maneiras os projetos podem ser distribuídos. O uso da combinação se justifica porque a ordem das distribuições não têm importância dentro de um mesmo departamento.
>
> Então teremos:
>
>  C_{7,3} maneiras de distribuir 3 projetos para o Departamento Central
>  C_{4,2} maneiras de distribuir 2 projetos para o próximo departamento
>  C_{2,2} maneiras de distribuir 2 projetos para o último departamento
>
> Multiplicando:
>
> C_{7,3}\times C_{4,2}\times C_{2,2}
>
> = \dfrac{7!}{3!\times 4!} \times \dfrac{4!}{2!\times 2!} \times 1
>
> = 35 \times 6
>
> = \color{#3498db}{210}
>
> **Gabarito**: **LETRA C**.
>
> As demais alternativas estão **ERRADAS**.

### Q13 · #3549883 · FCC Agente de Tributos da Fazenda Estadual (SEFAZ PI) 2025 · sem resposta

Um comitê de 4 membros deve ser formado a partir de 6 auditores e 5 especialistas em tributos, com a condição de que o comitê contenha, pelo menos, 2 especialistas. O número possível de formações distintas é

- **A)** 190
- **B)** 240
- **C)** 215
- **D)** 205
- **E)** 225

Gabarito: sem gabarito confiável

> [!quote]- Comentário do TEC
> Como o comitê terá **pelo menos 2 especialistas**, devemos considerar estes três cenários:
>
>  2 especialistas e 2 auditores;
>  3 especialistas e 1 auditor;
>  4 especialistas.
>
> Para cada um desses casos calcularemos as **combinações** correspondentes, observando que há ao todo 5 especialistas e 6 auditores.
>
> **2 especialistas e 2 auditores**:
>
> \dbinom{5}{2} \dbinom{6}{2} =\dfrac{5!}{2! \times 3!} \times \dfrac{6!}{2! \times 4!}= 150
>
> **3 especialistas e 1 auditor**:
>
> \dbinom{5}{3} \dbinom{6}{1} =\dfrac{5!}{3! \times 2!} \times 6 = 60
>
> **4 especialistas**:
>
> \dbinom{5}{4} =\dfrac{5!}{4! \times 1!}= 5
>
> Por fim, como as três situações acima ocorrem de modo alternativo (OU), devemos **somar** as probabilidades correspondentes:
>
> 150+60+5=215
>
> Há 215 possíveis formações distintas.
>
> **Gabarito**: **LETRA C**.
>
> As demais alternativas estão **ERRADAS**.

### Q14 · #3113183 · FCC Analista em Gestão da Receita (Pref J Guararapes) 2024 · sem resposta

Maria deve oferecer monitoria de Cálculo em 12 horas distribuídas pela semana de segunda-feira a sexta-feira. Ela deve trabalhar no mínimo duas horas por dia e sempre um número inteiro de horas. À quantidade de horários semanais distintos que ela pode organizar é

- **A)** 12.
- **B)** 5.
- **C)** 15. ✅
- **D)** 10.
- **E)** 8.

Gabarito: **C**

> [!quote]- Comentário do TEC
> Ela trabalha ao menos 2 horas por dia. Aqui já alocamos 2 \times 5 = 10 horas.
>
> Falta decidir sobre as 12- 10 = 2 horas restantes.
>
> Maria tem um total de 2 horas para distribuir livremente entre os dias da semana:
>
>  segunda
>  terça
>  quarta
>  quinta
>  sexta
>
>  x_1
>  x_2
>  x_3
>  x_4
>  x_5
>
> Em que x_1+x_2+x_3+x_4+x_5 = 2.
>
> Podemos resolver a questão utilizando do esquema com barrinhas e bolinhas:
>
> Cada bola corresponde a 1 hora.
>
> A função das barras é separar os dias da semana:
>
>  antes da 1a barra é o campo pertencente à segunda-feira
>  entre as duas primeiras barras é o campo pertencente à terça-feira
>  assim sucessivamente
>
> Na figura acima, foi distribuído 1 hora na segunda-feira e 1 hora na sexta-feira.
>
> Veja outro exemplo:
>
> \circ ~ | ~ \circ ~ | ~~ | ~ ~ |
>
> Na figura acima temos 1 hora alocada na segunda, e 1 hora alocada na terça.
>
> Veja outro exemplo:
>
> | ~ ~ | ~~ \circ ~ | ~ \circ ~ | ~~
>
> Acima temos:
>
>  0 horas na segunda, pois há nenhum círculo antes da 1a barra
>  0 horas na terça, pois as duas primeiras barras isolam o espaço da terça-feira, e nesse campo não há nenhum círculo
>  1 hora na quarta
>  1 hora na quinta
>  0 horas na sexta
>
> As diferentes maneiras de distribuir as 2 horas são dadas pela permutação dos 6 símbolos (2 bolas e 4 barras). Em seguida, para remover os casos repetidos, dividimos pela permutação de 2 bolas e pela permutação de 4 barras:
>
> \dfrac{6!}{4! \times 2!}
>
> \dfrac{6 \times 5}{2} = 15
>
> São 15 maneiras de distribuir os horários dentre os dias da semana.
>
> **Gabarito: Letra C.**
>
> **Segunda solução.**
>
> Há quem prefira resolver esse tipo de questão utilizando a** fórmula de combinação com repetição**. Vamos a ela.
>
> Vimos na primeira solução que a quantidade de casos possíveis é dada pela permutação com repetição destes elementos:
>
> | ~ ~ | ~~ \circ ~ | ~ \circ ~ | ~~
>
> As 2 bolas representam as 2 horas. Chamamos essa quantidade de p.
>
> p = 2
>
> Essa quantidade será dividida entre n = 5 dias, e na representação utilizamos n-1 = 4 barras.
>
> n - 1 = 4
>
> A permutação dos elementos acima é dada pela fórmula: C_{n-1 +p, p}, que corresponde a \dfrac{ (n-1 +p) ! }{p! \times (n-1)!}:
>
> C_{n-1 +p, p} = \dfrac{ (n-1 +p)! }{p! \times (n-1)!}
>
> Substituindo valores, obtemos:
>
> C_{n-1 +p, p}
>
> C_{5-1 +2, 2}
>
> C_{6, 2}
>
> \dfrac{6!}{2! \times (6-2)!}
>
> \dfrac{6!}{2! \times 4!}
>
> \dfrac{6 \times 5}{2} = 15
>
> Portanto, o número total de formas diferentes de distribuir as 12 horas de trabalho é 15.
>
> **Gabarito: Letra C.**

### Q15 · #3218855 · FCC Analista Governamental (SEAD PI) 2024 · sem resposta

Seis livros devem ser arrumados em uma prateleira, de forma que três deles permaneçam sempre juntos. O número de maneiras possíveis para essa arrumação é:

- **A)** 144 ✅
- **B)** 248
- **C)** 196
- **D)** 72
- **E)** 120

Gabarito: **A**

> [!quote]- Comentário do TEC
> Temos que arrumar **6 livros** em uma prateleira...
>
> Mas, **3** desses 6 livros devem ficar sempre **juntos**...
>
> Dessa forma, esses **3 livros** que deverão ficar **juntos**, formarão um **bloco** que, com ou outros 3 livros, vão formar um conjunto de **4 elementos**...
>
> E, para sabermos que **quantas maneiras** poderemos organizar esse conjunto (bloco mais 3 livros), vamos fazer uma **permutação simples** de **4 elementos**...
>
> Porém, os **três livros** do bloco também poderão **permutar** entre si... E, o número de maneiras que isso poderá ser feito é obtido com uma **permutação simples** de **3 elementos**...
>
> Portanto, o **número total de maneiras** de organizar esses 6 livros na prateleira será a **multiplicação** dessas **permutações**... Então,
>
> P_4\cdot P_3
>
> 4!\times 3\times 2\times 1\cdot 3\times 2\times 1
>
> 24\cdot 6
>
> =144\,\,\mbox{maneiras}
>
> **Gabarito: Letra A**

## Probabilidade Condicional (2)

### Q2 · #3863298 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Sabe-se que 12% dos contribuintes de uma determinada base são selecionados em uma malha fiscal. Dentre os selecionados, 65% apresentam inconsistências graves, enquanto esse índice é de apenas 4% entre os contribuintes não selecionados. Ao escolher aleatoriamente um contribuinte que apresenta inconsistência grave, a probabilidade aproximada de ele ter sido selecionado na malha fiscal é de

- **A)** 69%
- **B)** 95%
- **C)** 12%
- **D)** 33%
- **E)** 57%

Gabarito: sem gabarito confiável

> [!quote]- Comentário do TEC
> Primeiro vamos calcular as probabilidades de inconsistências graves:
>
>  **65% dos selecionados na malha fiscal**: 65% x 12% = 0,65 x 0,12 = 0,078 = **7,8%**
>  **4% dos não selecionados na malha fiscal**: 4% x 88% = 0,04 x 0,88 = 0,0352 = **3,52%**
>
> Portanto, a probabilidade de que haja inconsistência grave é:
>
> 7,8\% + 3,52\% = 11,32\%
>
> Assim, escolhendo aleatoriamente um desses com inconsistência grave, a probabilidade de que ele tenha sido selecionado na malha fiscal (7,8%) é:
>
> \dfrac{7,8\%}{11,32\%} \approx \color{#3498db}{69\%}
>
> **Gabarito**: **LETRA A**.
>
> As demais alternativas estão **ERRADAS**.

### Q3 · #3295389 · FCC Analista Judiciário (TRT 6ª Região) 2025 · sem resposta

Considere um dado piramidal com 4 faces numeradas de 1 a 4. A face 2 é duas vezes mais provável do que a 1. A face 3 é 3 vezes mais provável que a face 2 e a face 4 é 4 vezes mais provável que a face 3. A probabilidade condicional de sair a face 1 ou a face 3 sabendo-se que saiu a face 1 ou a face 4 é de

- **A)** 1/25
- **B)** 1/6
- **C)** 1/2
- **D)** 1/4
- **E)** 1/50

Gabarito: sem gabarito confiável

> [!quote]- Comentário do TEC
> Denotemos por P(1) a probabilidade de ocorrer a face 1.
>
> Sabemos que:
>
>  A face 2 é duas vezes mais provável do que a 1
>  A face 3 é 3 vezes mais provável que a face 2
>  A face 4 é 4 vezes mais provável que a face 3.
>
> Então:
>
>  P(2) = 2p
>  P(3) = 3\times 2p = 6p
>  P(4) = 4\times 6p = 24p
>
> Nosso objetivo é calcular a probabilidade condicional de sair 1 ou 3 sabendo que saiu 1 ou 4.
>
> Ora, se saiu **1 ou 4**, então já sabemos que a face 3 não ocorreu. Sendo assim, o evento "1 ou 3" fica resumido ao evento "1".
>
> Isso nos permite concluir que:
>
>  os casos possíveis são 1 e 4, pois já sabemos que saiu 1 ou 4.
>  os casos favoráveis é 1, pois é a probabilidade que queremos.
>
> Com isso, a probabilidade condicional buscada ficará assim:
>
> P(1 \text{ ou } 3 \mid 1 \text{ ou } 4) = P(1 \mid 1\text{ ou } 4 )=\dfrac{P(1)}{P(1\text{ ou } 4)} = \dfrac{p}{p+24p} =\dfrac{\cancel{p}}{25\cancel{p}} = \dfrac{1}{25}
>
> **Gabarito**: **LETRA A**.
>
> As demais alternativas estão **ERRADAS**.

## Probabilidade da Intersecção (2)

### Q4 · #3570422 · FCC Analista Judiciário (TRT 15ª Região) 2025 · sem resposta

Uma peça é processada sequencialmente por três máquinas (M1, M2 e M3), cada uma com uma
 probabilidade específica de sucesso ao realizar o processamento. A probabilidade de sucesso da máquina M1 é de 0,95, da máquina M2 é de 0,90, e da máquina M3 é de 0,85. A peça é considerada aprovada apenas se for processada com sucesso pelas três máquinas. A probabilidade de

- **A)** a peça ser processada com sucesso pela máquina M1 e falhar na máquina M2 é de 0,095.
- **B)** falha total (a peça falhar em todas as máquinas) é igual a 0,001125.
- **C)** a peça ser aprovada, considerando o sucesso nas três máquinas, é inferior a 70%.
- **D)** a peça ser processada com sucesso pelas três máquinas é maior do que 75%.
- **E)** falha em pelo menos uma das máquinas é de 0,3575.

Gabarito: sem gabarito confiável

> [!quote]- Comentário do TEC
> As probabilidades de sucesso são:
>
>  P(M1) = 0,95
>  P(M2) = 0,90
>  P(M3) = 0,85
>
> A partir delas já vamos encontrar as probabilidades de falha:
>
>  P(\overline{M1}) = 0,05
>  P(\overline{M2}) = 0,10
>  P(\overline{M3}) = 0,15
>
> Por fim, sabemos que o processamento é feito de forma sequencial.
>
> Com isso, vamos analisar os itens.
>
> **a)  a peça ser processada com sucesso pela máquina M1 e falhar na máquina M2 é de 0,095. **
>
> **CERTO**. Queremos os eventos M1 e \overline{M2}. Multiplicando as probabilidades:
>
> 0,95 \times 0,10 = 0,095
>
> **b)  falha total (a peça falhar em todas as máquinas) é igual a 0,001125. **
>
> **ERRADO**. Multiplicando as probabilidades individuais de falha:
>
> 0,05 \times 0,10 \times 0,15 = 0,00075
>
> **c)  a peça ser aprovada, considerando o sucesso nas três máquinas, é inferior a 70%. **
>
> **ERRADO**. A aprovação ocorre quando há sucesso nas três máquinas. Então devemos multiplicar as probabilidades individuais de sucesso:
>
> 0,95\times 0,90\times 0,85 = 0,72675= 72,675\%
>
> O resultado é superior a 70%.
>
> **d)  a peça ser processada com sucesso pelas três máquinas é maior do que 75%. **
>
> **ERRADO**. Calculando o item anterior, o resultado é menor do que 75%.
>
> **e)  falha em pelo menos uma das máquinas é de 0,3575.**
>
> **ERRADO**. Ocorre falha em pelo menos uma quando não ocorre sucesso em todas:
>
> 1 - 0,72675 = 0,27325
>
> **Gabarito**: **LETRA A**.

### Q5 · #3560063 · FCC Auditor Fiscal da Fazenda Estadual (SEFAZ PI) 2025 · sem resposta

Em uma auditoria tributária, 20% das declarações apresentam erros. Se, dentre as declarações com erros, 40% são efetivamente sinalizadas pelo sistema automatizado e 10% das declarações sem erros geram falso positivo (são sinalizadas), então a probabilidade de uma declaração ser sinalizada pelo sistema é:

- **A)** 18%
- **B)** 20%
- **C)** 14%
- **D)** 10%
- **E)** 16%

Gabarito: sem gabarito confiável

> [!quote]- Comentário do TEC
> A probabilidade de uma declaração ser sinalizada pelo sistema é a probabilidade de que seja sinalizada e tenha erros, ou de que seja sinalizada e não tenha erros.
>
> P(S) = P(S\cap E) + P(S \cap \bar{E})
>
> Se 20% das declarações apresentam erros e 40% destas são sinalizadas, então
>
> P(S \cap E) = 0,4\times 0,2 = 0,08
>
> E se 80% das declarações não apresentam erros e destas 10% são sinalizadas, então
>
> P(S \cap \bar{E}) = 0,1\times 0,8 = 0,08
>
> Então nosso resultado será:
>
> P(S) = 0,08 + 0,08 = 0,16 = \color{#3498db}{16\%}
>
> **Gabarito**: **LETRA E**.
>
> As demais alternativas estão **ERRADAS**.

## Probabilidade do Evento Complementar (2)

### Q7 · #3975514 · FCC Auditor Fiscal da Receita Estadual (SEFAZ GO) 2026 · sem resposta

Um fabricante de computadores descobre que 10% de seus chips falham no teste de controle de qualidade. A probabilidade de que pelo menos um dos primeiros três chips que saem da linha de produção seja defeituoso é

- **A)** 0,729
- **B)** 0,199
- **C)** 0,999
- **D)** 0,271 ✅
- **E)** 0,001

Gabarito: **D**

> [!quote]- Comentário do TEC
> Se **10%** dos chips **falham** no teste de controle de qualidade, então 100\%-10\%=90\% dos chips **não falham** no teste de controle de qualidade...
>
> Agora, temos que calcular a **probabilidade** de que pelo menos um dos primeiros três chips que saem da linha de produção seja **defeituoso**...
>
> Notem que sair "pelo menos um" chip defeituoso, indica que podem sair 1, 2 ou 3 chips defeituosos... O que **não pode** é sair 3 chips bons... Dessa forma, se **subtrairmos** **do total**, a probabilidade dos 3 chips serem bons, teremos a probabilidade de pelo menos um ser defeituoso... Então,
>
> \boxed{\,\,P=1-P_{3b}\,\,}\,\,\to(i)
>
> Já vimos que a **probabilidade** de um chip sair "**bom**" do teste de qualidade é **90%**... Então,
>
> P_b=90\%
>
> P_b=0{,}9
>
> Agora, a probabilidade dos três primeiros saírem "bons" é:
>
> P_{3b}=P_{b_1}\cdot P_{b_2}\cdot P_{b_3}
>
> P_{3b}=0{,}9\cdot 0{,}9\cdot 0{,}9
>
> P_{3b}=0{,}729
>
> **Pronto!!**... Substituindo, em (i), a probabilidade de que pelo menos um dos primeiros três chips que saem da linha de produção seja **defeituoso **é...
>
> P=1-0{,}729
>
> P=0{,}271
>
> **Gabarito: Letra D**

### Q8 · #2455600 · FUNDATEC Analista Estatístico (SPGG RS) 2022 · sem resposta

Um homem, uma mulher e uma criança necessitaram de internação hospitalar devido à contaminação por uma mesma doença. Sabendo que a probabilidade de sobrevivência do homem é de 2/5; da mulher, 3/4 e da criança, 8/10, qual a probabilidade de pelo menos um sobreviver?

- **A)** 68%.
- **B)** 75%.
- **C)** 80%.
- **D)** 90%.
- **E)** 97%. ✅

Gabarito: **E**

> [!quote]- Comentário do TEC
> Seja:
>
>  P(H) = probabilidade de sobrevivência do homem = 2/5.
>  P(M) = probabilidade de sobrevivência da mulher = 3/4.
>  P(C) = probabilidade de sobrevivência da criança = 8/10.
>
> A probabilidade de ninguém sobreviver é:
>
> (1 - P(H)) \times (1 - P(M)) \times (1 - P(C)) = (1 - \dfrac{2}{5}) \times (1 - \dfrac{3}{4}) \times (1 - \dfrac{8}{10}) = \dfrac{3}{5}\times \dfrac{1}{4} \times \dfrac{2}{10}  = \dfrac{3}{5} \times \dfrac{1}{4} \times \dfrac{1}{5} = \dfrac{3}{100}
>
> Logo, a probabilidade de haver pelo menos um sobreviver é:
>
> 1 - \dfrac{3}{100} = \dfrac{97}{100} = 97%
>
> **Gabarito: Letra E**

## Problemas Introdutórios de Probabilidade: Eventos Equiprováveis e Abordagem Frequentista (1)

### Q1 · #3231334 · FCC Analista Previdenciário (PIAUÍPREV) 2024 · sem resposta

Um dado tem 6 faces numeradas de 1 a 6. Para esse dado, sabe-se que, ao jogá-lo, a probabilidade de sair uma face par é o dobro da probabilidade de sair uma face ímpar. A probabilidade de sair 1 ou 4 ao jogarmos esse dado é

- **A)** 116
- **B)** 1/2
- **C)** 1/9
- **D)** 2/3
- **E)** 1/3

Gabarito: sem gabarito confiável

> [!quote]- Comentário do TEC
> **Gabarito: ****Letra E**
>
> Uma vez que a probabilidade de sair par é o dobro da probabilidade de sair ímpar, então
>
> P(Par) + P(ímpar) = 1
>
> 2P(ímpar) + P(ímpar) = 1
>
> 3P(ímpar) = 1
>
> P(ímpar) = \dfrac{1}{3}.
>
> Logo,
>
> P(par) = \dfrac{2}{3}.
>
> Como consequência,
>
> P(1) = P(3) = P(5) = \dfrac{1}{9}
>
> P(2) = P(4) = P(6) = \dfrac{2}{9}.
>
> Assim, a probabilidade de sair 1 ou 4 ao jogarmos esse dado é
>
> P(1) + P(4) = \dfrac{1}{9} + \dfrac{2}{9} = \dfrac{3}{9} =\dfrac{1}{3}

## Probabilidade da União (1)

### Q6 · #3170299 · FCC Analista Judiciário (TRT 7ª Região) 2024 · sem resposta

Em uma caixa branca há bolas azuis e vermelhas. As azuis correspondem a 2/5 do total. Em uma caixa preta há bolas verdes e vermelhas e as verdes correspondem a 1/4 do total. Sorteou-se uma caixa ao acaso e retirou-se uma bola. A probabilidade de a bola retirada ser vermelha é:

- **A)** 5/8
- **B)** 3/5
- **C)** 27/40
- **D)** 3/8
- **E)** 23/40

Gabarito: sem gabarito confiável

> [!quote]- Comentário do TEC
> Vamos primeiro obter as proporções de bolas **vermelhas **em cada caixa. Essas proporções serão as **probabilidades** correspondentes de se retirar uma bola vermelha desta caixa.
>
> Na primeira caixa as azuis correspondem a 2/5 do total. Então as vermelhas são **3/5**.
>
> Na segunda caixa as verdes correspondem a 1/4 do total. Então as vermelhas são **3/4**.
>
> Sorteia-se uma caixa ao acaso e retira-se uma bola. Queremos calcular a probabilidade de que ela seja vermelha.
>
> Precisamos observar que o primeiro evento que acontece é o sorteio da caixa. Como são duas caixas e a seleção é feita ao acaso, atribuímos iguais chances de seleção para cada uma delas: **1/2**.
>
> A partir daqui ramificamos em duas situações:
>
>  **Probabilidade de selecionar a primeira caixa e dela retirar uma bola vermelha**:
>
> \dfrac{1}{2} \times \dfrac{3}{5} = \dfrac{3}{10}
>
>  **Probabilidade de selecionar a segunda caixa e dela retirar uma bola vermelha**:
>
> \dfrac{1}{2}\times \dfrac{3}{4} = \dfrac{3}{8}
>
> Com isso, a probabilidade de que a bola seja vermelha, independente da caixa, será a **soma** das probabilidades calculadas acima:
>
> \dfrac{3}{10} + \dfrac{3}{8} = \dfrac{12+15}{40} = \dfrac{27}{40}
>
> **Gabarito**: **LETRA C**.
>
> As demais alternativas estão **ERRADAS**.

## Teorema da Probabilidade Total (1)

### Q9 · #2769900 · VUNESP Analista Judiciário (TRF 3ª Região) 2023 · sem resposta

Por seu histórico, o júri J condena 90% dos culpados e absolve 99% dos inocentes. Se o próximo réu submetido a ele vier de um grupo de 80% de culpados (e 20% de inocentes), então a probabilidade de ele ser absolvido é de aproximadamente:

- **A)** 99%.
- **B)** 90%.
- **C)** 28%. ✅
- **D)** 50%.
- **E)** 20%.

Gabarito: **C**

> [!quote]- Comentário do TEC
> Para calcular a probabilidade de o réu ser absolvido, devemos considerar tanto os culpados que são erroneamente absolvidos quanto os inocentes que são corretamente absolvidos.
>
> Vamos definir os eventos:
>
>  A: réu é absolvido.
>  C: réu é culpado.
>  I: réu é inocente.
>
> Dadas as probabilidades:
>
>  P(C) = 80%, a probabilidade de um réu ser culpado.
>  P(I) = 20%, a probabilidade de um réu ser inocente.
>  P(A|C) = 10%, a probabilidade de um réu culpado ser absolvido (100% - 90% de condenação).
>  P(A|I) = 99%, a probabilidade de um réu inocente ser absolvido.
>
> A probabilidade total de um réu ser absolvido, P(A), pode ser calculada pela Lei Total da Probabilidade:
>
> P(A) = P(A|C) \cdot P(C) + P(A|I) \cdot P(I) = 0,10 \cdot 0,80 + 0,99 \cdot 0,20 = 0,08 + 0,198  = 0,278
>
> Portanto, a probabilidade de o réu ser absolvido é aproximadamente 27,8%.
>
> **Gabarito: Letra C**

## Cálculo de Probabilidades Usando Análise Combinatória (1)

### Q10 · #3357880 · FCC Analista (Pref SP) 2025 · sem resposta

De um conjunto de analistas formado por seis homens e quatro mulheres, deverá ser formada uma comissão de três pessoas, escolhidas aleatoriamente, para realizar uma determinada tarefa. A probabilidade de esta comissão conter pelo menos duas mulheres é igual a

- **A)** 1/4
- **B)** 1/2
- **C)** 3/10
- **D)** 2/3
- **E)** 1/3 ✅

Gabarito: **E**

> [!quote]- Comentário do TEC
> **Gabarito: LETRA E. **
>
> A probabilidade é dada pela razão entre o número de casos favoráveis e o número total de casos possíveis, ou seja:
>
> P(E) = \dfrac{\text{número de comissões com pelo menos duas mulheres}}{\text{número total de comissões}}
>
> O total de comissões de 3 pessoas que podem ser formadas é:
>
> C(10, 3) = \dfrac{10 \cdot 9 \cdot 8}{3 \cdot 2 \cdot 1} = 120
>
> Escolhendo 2 mulheres entre as 4 disponíveis e 1 homem entre os 6, temos:
>
> C(4, 2) = \dfrac{4 \cdot 3}{2 \cdot 1} = 6 \\ C(6, 1) = 6 \\ 6 \cdot 6 = 36
>
> Já para 3 mulheres, temos:
>
> C(4, 3) = 4
>
> Assim, o total de casos favoráveis é:
>
> 36+4=40
>
> Portanto, a probabilidade de a comissão ter pelo menos duas (2 ou 3) mulheres será:
>
> P = \dfrac{40}{120} = \dfrac{1}{3}
>
> Gabarito** LETRA E**.
