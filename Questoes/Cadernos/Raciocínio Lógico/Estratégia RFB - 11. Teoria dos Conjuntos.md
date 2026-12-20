---
tipo: caderno-estrategia
data: 2026-12-20
idCaderno: 944318473
caderno: "Estratégia RFB · 11. Teoria dos Conjuntos"
materia: Raciocínio Lógico
questoes: 23
banca: "FGV"
bancas: {"FGV": 23}
ano_min: 2001
ano_max: 2026
fiscal_pct: 13
fonte: "inbox/RFB/Raciocinio-Logico-Matematico/md/11. Teoria dos Conjuntos.md"
pontos: "[[Questoes/Cadernos/Raciocínio Lógico/Estratégia RFB - 11. Teoria dos Conjuntos]]"
---
# Caderno — Estratégia RFB · 11. Teoria dos Conjuntos

Questões FGV do PDF do curso (`inbox/RFB/Raciocinio-Logico-Matematico/md/11. Teoria dos Conjuntos.md`), gravadas por `PY/estrategia-caderno.py`. Não edite à mão: regerar sobrescreve. Gabarito do próprio PDF. O heading de cada questão está na tabela do fim (o /simulado e o /caderno só sorteiam as que estão nela; ⚠️ = depende de figura ou tem fórmula quebrada na extração, fora da tabela).

Questões: 23. No mapa de headings: 21.

## Teoria dos Conjuntos (21)

### Q1 · #4002417839 · FGV Técnico em Desenvolvimento de Tecnologia Nuclear e Defesa - Assistente Administrativo (AMAZUL) 2026 · sem resposta

*Amazônia Azul Tecnologias de Defesa S.A.* · p. 29

Dois conjuntos A e B são tais que:
A possui, no mínimo, 15 elementos e, no máximo, 27 elementos.
B possui, no mínimo, 8 elementos e, no máximo, 10 elementos.
Considere o conjunto 𝐴 − 𝐵 = {𝑥/𝑥 ∈ 𝐴 𝑒 𝑥 ∉ 𝐵}. A quantidade mínima de elementos que o conjunto A – B pode ter é

- **A)** 2.
- **B)** 5. ✅
- **C)** 7.
- **D)** 10.
- **E)** 17.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Vamos lá! O conjunto
>  representa os elementos que pertencem a
> , mas não pertencem a
> .
> Matematicamente, o número de elementos é:
> Questões Comentadas - FGV
> Operações com Conjuntos
> A −B
> A
> B
> n(A  −  B)  =  n(A)  −  n(A ∩  B)
>
> Para que esse resultado seja mínimo,
>  deve ser o menor possível e
>  o maior possível (para retirar
> o máximo de elementos de A).
> Sendo assim, como
>  possui, no mínimo, 15 elementos, devemos escolher esse valor para
> .
> Por sua vez, o maior valor que
>  pode assumir é o tamanho do próprio conjunto B e como a maior
> quantidade de elementos possível para B é 10, temos:
> Com isso, temos:

### Q2 · #4001470016 · FGV Auxiliar Técnico da Fiscalização - TI (TCE SP) 2023 · sem resposta

*Tribunal de Contas do Estado de São Paulo* · p. 30

Considere o conjunto 𝐴 = {2, 3, 4, 6, 7, 8}.
O número de subconjuntos de 𝐴 com 3 elementos, sendo pelo menos um elemento ímpar, é:

- **A)** 16; ✅
- **B)** 15;
- **C)** 14;
- **D)** 12;
- **E)** 8.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Podemos resolver mais rapidamente esse exercício por meio de análise combinatória. No entanto, vamos por outro
> caminho para treinarmos o que vimos na teoria. Nesse caminho, vamos escrever os subconjuntos de A que possuem
> três elementos.
> n(A)
> n A ∩B
> (
> )
> A
> n(A)
> n(A)
> ​ =
> min
> 15
> n A ∩B
> (
> )
> n(A ∩B)
> ​ =
> max
> 10
> n(A −B)
> ​  =
> min
> n(A)
>   −
> min
> n(A ∩  B)
> ​
> max
> n(A −B)
> ​  =
> min
> 15 −10
> n A −B
> ​  = 5
> (
> )min
>
> Observe que temos 20 subconjuntos de A com três elementos. Agora, vamos marcar aqueles que têm pelo menos
> um elemento ímpar.
> Pronto! São 16 subconjuntos com pelo menos 1 elemento ímpar! Podemos marcar a alternativa A.

### Q3 · #4001505028 · FGV Consultor Técnico Legislativo - Contador (CM São Paulo/SP) 2024 · sem resposta

*Câmara Municipal de São Paulo (SP)* · p. 31

Sabe-se que os conjuntos 𝐴 = {1, 3, 5, 𝑥, 8} e 𝐵 = {2, 3, 𝑦, 7, 8} têm, cada um, 5 elementos. Sabe-se, também, que a
interseção de 𝐴 e 𝐵 tem 4 elementos.
A soma dos elementos da união de 𝐴 e 𝐵 é

- **A)** 26. ✅
- **B)** 27.
- **C)** 28.
- **D)** 29.
- **E)** 30.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> O enunciado informa que a intersecção entre A e B tem 4 elementos.
> De imediato, conseguimos identificar dois elementos em comum.
> O que podemos concluir?
> x só pode ser 2 ou 7.
> y só pode ser 1 ou 5.
> Apenas dessa forma teremos os 4 elementos da intersecção, concordam?
> O enunciado pede a soma dos elementos da união entre A e B.
> Agora vem o "pulo do gato"!
> "x" e "y" fazem parte da intersecção. Não precisamos repetir esses valores no conjunto união! Sendo assim:
> A soma dos elementos fica:

### Q4 · #4001333432 · FGV Técnico Bancário (BANESTES) 2023 · sem resposta

*Banco do Estado do Espírito Santo* · p. 32

Sejam A e B dois conjuntos finitos tais que A∪B = {1, 2, 3, 4, 5, 6, 7} e {1, 2, 5} é o conjunto de elementos que estão em A e
não estão em B.
O conjunto dos elementos que não estão em A ou estão em B é

- **A)** {3, 4}.
- **B)** {3, 6}.
- **C)** {3, 4, 6}.
- **D)** {4, 6, 7}.
- **E)** {3, 4, 6, 7}. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> De acordo com o enunciado, temos que:
> A questão pede o conjunto dos elementos que não estão em A ou estão em B. Como estamos falando da união de
> um subconjunto de B com o próprio B, o conjunto pedido é o próprio B. Vamos esquematizar.
> Observe que para encontrar o B, podemos fazer:
> Sendo assim, para encontrar B, basta retirarmos da união aqueles elementos que estão apenas em A!
> Isso resulta em:

### Q6 · #2224913639 · FGV Auxiliar de Copa e Cozinha (Pref Osasco/SP) 2014 · sem resposta

*Prefeitura de Osasco (SP)* · p. 35

Conjunto é o nome dado, na Matemática, a qualquer coleção. Entretanto, uma coleção pode não ter elementos. Nesse caso,
diz-se que esse é um conjunto vazio.
Um exemplo de conjunto vazio é a coleção:

- **A)** de meses do ano que começam pela letra J;
- **B)** de dias da semana que começam pela letra T;
- **C)** dos números que são, ao mesmo tempo, pares e ímpares; ✅
- **D)** dos números menores que 10 e maiores que 6;
- **E)** das pessoas brasileiras que são casadas.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Vamos procurar uma coleção que não possua elementos. Devemos analisar alternativa por alternativa.
> a) de meses do ano que começam pela letra J;
> ERRADO. Temos vários meses que começam pela letra J: Janeiro, Junho e Julho.
> b) de dias da semana que começam pela letra T;
> ERRADO. Terça-feira é um dia da semana que começa pela letra T. Portanto, uma coleção formada por esses dias não
> é vazia.
> c) dos números que são, ao mesmo tempo, pares e ímpares;
> CERTO. Não existe nenhum número que seja ao mesmo tempo par ou ímpar. Ou é ímpar, ou é par. Portanto, um
> conjunto formado por esses números seria vazio.
> d) dos números menores que 10 e maiores que 6;
> ERRADO. Considerando apenas o conjunto dos inteiros, os números que são menores que 10 e maiores que 6 são: 7,
> 8 e 9. Portanto, não é um conjunto vazio.
> e) das pessoas brasileiras que são casadas.
> ERRADO. Muitos brasileiros são casados. Portanto, não seria um conjunto vazio.
> n(B) = 50 + z      →        n(B) = 50 + 20        →
> ​
> n B = 70
> (
> )

### Q7 · #4001458149 · FGV Assistente Técnico Operacional (CODEBA) 2010 · sem resposta

*Companhia das Docas do Estado da Bahia* · p. 36

Sejam A = {0,1,2,3} e B = {0,2,4} dois conjuntos. Com relação aos conjuntos A e B, analise as afirmativas a seguir:
I. B ⊂  A
II. A ⋃ B = {0,1,2,3,4}
III. A ∩ B = {0,2}
Está(ão) correta(s) somente

- **A)** I.
- **B)** II.
- **C)** III.
- **D)** I e II.
- **E)** II e III. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Devemos analisar cada afirmativa.
> I.
> ERRADO. Para que B estivesse contido em A, todos os seus elementos também devem ser elementos de A. Note
> que B possui o elemento 4, enquanto A não possui. Logo, B não pode estar contido em A.
> II.
> CERTO. A união dos dois conjuntos é a reunião de seus elementos. Assim, quando juntamos "todo mundo",
> realmente ficamos com
> .
> III.
> B  ⊂  A
> A ∪B  =  {0, 1, 2, 3, 4}
> A ∪B = {0, 1, 2, 3, 4}
> A  ∩  B  =  {0,2}
>
> CERTO. A intersecção é formada pelos elementos em comum dos dois conjuntos. Perceba que o 0 e o 2 são os
> elementos que estão nos dois conjuntos, ao mesmo tempo. Portanto, é correto dizer que
> .

### Q8 · #975746514 · FGV Técnico de Fomento C - Advogado (BADESC) 2010 · sem resposta

*Agência de Fomento do Estado de Santa Catarina* · p. 37

Dado um conjunto A, chamamos subconjunto próprio não vazio de A a qualquer conjunto que pode ser formado com parte
dos elementos do conjunto A, desde que:
 algum elemento de A seja escolhido;
 não sejam escolhidos todos os elementos de A.
Sabemos que a quantidade de subconjuntos próprios não vazios de A é 14. A quantidade de elementos de A é igual a:

- **A)** 4 ✅
- **B)** 5
- **C)** 6
- **D)** 7
- **E)** 8

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Estudamos que o número de subconjuntos é dado por uma relação bem conhecida:
> Aqui,
>  representa a quantidade de elementos de A. Por exemplo! Considere que
> . Nessa
> situação, o conjunto A tem 5 elementos, portanto, o número de subconjuntos seria:
> Logo, A tem 32 subconjuntos. Agora, vamos entender a questão em si. O enunciado fala de subconjunto próprio. Esse
> subconjunto obedece a duas propriedades.
> - algum elemento de A seja escolhido;
> Em outras palavras, o enunciado está dizendo que para ser um subconjunto próprio, o subconjunto não pode estar
> vazio, é preciso ter pelo menos um elemento.
> - não sejam escolhidos todos os elementos de A.
> Em outras palavras, o enunciado está dizendo que para ser um subconjunto próprio, o subconjunto não pode
> coincidir com o A.
> A ∩B =  {0,2}
> N mero de Subconjuntos de B =
> uˊ
> 2n
> n
> B = {1,  2,  3,  4,  5}
> N mero de Subconjuntos de B =
> uˊ
> 2n
> N mero de Subconjuntos de B =
> uˊ
> 25
> N mero de Subconjuntos de B =
> uˊ
> 32
>
> Logo, se temos 14 subconjuntos próprios devemos somar mais 2 subconjuntos, para obter a quantidade total,
> calculada pela fórmula. Se A tem 14 subconjuntos próprios, então ele tem
>  subconjuntos ao total.
> Assim,
> Assim, A tem 4 elementos.

### Q9 · #4000072510 · FGV Agente Técnico Legislativo - Analista de Desenvolvimento Organizacional (ALE SP) 2001 · sem resposta

*Assembleia Legislativa do Estado de São Paulo* · p. 38

São dados os conjuntos: D = divisores de 24 (divisores positivos), M = múltiplos de 3 (múltiplos positivos), S = D⋂M e n =
números de subconjuntos de S. Portanto, n é igual a:

- **A)** 64
- **B)** 16 ✅
- **C)** 32
- **D)** 8

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Vamos listar os divisores de 24:
> Agora, vamos começar a listar os múltiplos positivos de 3.
> Note que já deixei marcado os elementos em comum aos dois conjuntos. Assim,
> Portanto, S tem 4 elementos. Na teoria, vimos que o número de subconjuntos de um conjunto é dado por:
> 14 + 2 = 16
> N mero de Subconjuntos de A =
> uˊ
> 2n
> 16 = 2n
> n = 4.
> D(24) = {1,  2,  3,  4,  6,  8,  12,  24}
> M(3) = 3,  6,  9,  12,  15,  18,  21,  24,  27,  30,  …
> {
> }
> S = D ∩M = 3,  6,  12,  24
> {
> }
> N mero de subconjuntos de S =
> uˊ
> 2n(S)
> N mero de subconjuntos de S =
> uˊ
> 24

### Q10 · #1045565998 · FGV Agente Tributário Estadual (SEFAZ MS) 2006 · sem resposta

*Secretaria de Estado da Fazenda de Mato Grosso do Sul* · p. 39

Os conjuntos A, B e C satisfazem A - (B ⋂ C) = (A - B) ⋃ (A - C):

- **A)** nunca.
- **B)** se e somente se A = B = C.
- **C)** se e somente se B = C.
- **D)** se e somente se B ⋂ C = ⊘.
- **E)** sempre. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Na minha opinião, o melhor jeito de resolver essas questões é desenhando o diagrama. Vamos primeiros identificar o
> que significa cada lado da equação:
>  Elementos de A que não são elementos da intersecção de B com C.
> Conjunto
>  Conjunto
>  Conjunto
> : Elementos de A que não são elementos de B ou Elementos de A que não elementos de
> C.
> N mero de subconjuntos de S =
> uˊ
> 16
> A −B ∩C :
> (
> )
> A
> B ∩C
> A−B ∩C
> (
> )
> (A −B) ∪(A −C)
>
> Conjunto
>  Conjunto
>  Conjunto
> Quando desenhamos as duas regiões, percebemos que elas são iguais. Logo, a igualdade é sempre verdade.
> 11.2 Princípio da Inclusão-Exclusão
> Pessoal, muitas vezes vamos precisar determinar o número de elementos de um conjunto.
> Essa tarefa de contar pode ficar um pouco complicada quando temos elementos que
> pertencem a mais de um conjunto, pois, nesses casos, devemos eliminar as repetições para
> não contar o mesmo elemento duas vezes.
> Nesse sentido, surge o Princípio da Inclusão-Exclusão (PIE). Esse princípio possibilita uma
> contagem exata da quantidade de elementos de um conjunto formado pela união de vários
> outros, mesmo que contenham intersecções.
> 2 Conjuntos
> Imagine dois conjuntos
>  e
>  com elementos em comum. Se
>  é o número de
> elementos de
>  e
>  é o número de elementos de
> , quanto vale
>  ?
> Vamos tentar entender o caminho das pedras para chegar na relação acima. Considere os
> conjuntos:
> A −B
> A −C
> (A −B) ∪(A −C)
> 
> Para assistir ao vídeo correspondente, acesse o LDI.
> 
> Para assistir ao vídeo correspondente, acesse o LDI.
> 
> Para ouvir ao áudio correspondente, acesse o LDI.
> Princípio da Inclusão-Exclusão
> A
> B
> n(A)
> A
> n(B)
> B
> n(A ∪B)
> ​
> n A ∪B = n A +n B −n(A ∩B)
> (
> )
> (
> )
> (
> )
>
> Observe que apesar da união entre A e B ser uma espécie de fusão entre os dois conjuntos,
> o número de elementos na união, na maioria dos casos, não é a soma direta do número de
> elementos de A com o número de elementos de B.
> Perceba que o elemento 3 aparece tanto em A como em B e ao somar o número de
> elementos dos dois conjuntos devemos considerar que estamos somando o mesmo elemento
> duas vezes! É por isso esse motivo que devemos subtrair a quantidade de elementos que estão
> na intersecção. Já para conjuntos disjuntos temos que:
> pois:
> .
> A = 1,  2,  3       ⟹
> {
> }
> n(A) = 3
> B = {3,  4,  5}      ⟹      n(B) = 3
> A ∪B = 1,  2,  3,  4,  5       ⟹
> {
> }
> n(A ∪B) = 5
> A ∩B = {3}       ⟹      n(A ∩B) = 1
> ​
> n A ∪B = n A +n B
> (
> )
> (
> )
> (
> )
> n A ∩B = 0
> (
> )

### Q11 · #4001621579 · FGV Analista Legislativo III - Curso Superior em Qualquer Área (ALE SC) 2024 · sem resposta

*Assembleia Legislativa do Estado de Santa Catarina* · p. 52

Em uma prateleira há 15 latas iguais e vazias. Em algumas delas são colocadas bolinhas pretas e bolinhas brancas. Sabe-se
que 7 latas contêm bolinhas pretas, 5 latas contêm bolinhas brancas e 3 latas contém bolinhas pretas e bolinhas brancas.
O número de latas que ficaram vazias é igual a

- **A)** 3.
- **B)** 4.
- **C)** 5.
- **D)** 6. ✅
- **E)** 7.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Para resolver a questão, podemos usar o princípio da inclusão-exclusão, que afirma que, se temos dois conjuntos A e
> B, então:
> Onde
>  representa o número de elementos de A.
> Neste caso, podemos considerar os conjuntos P (latas com bolinhas pretas) e B (latas com bolinhas brancas).
> De acordo com o enunciado, tem-se que:
> Então, podemos aplicar o princípio da inclusão-exclusão:
> n(A ∪B) = 50                     n(A) = 35                     n(B) = 27
> 50 = 35 + 27 −n(A ∩B)
> n(A ∩B) = 62 −50
> ​
> n A ∩B = 12
> (
> )
> n(A ∪B) = n(A) + n(B) −n(A ∩B)
> n(A)
> n(P) =  7             n(B) = 5             n(P ∩B) = 3
> n(P ∪B) = n(P) + n(B) −n(P ∩B)
>
> Pronto! Isso significa que temos um total de 9 latas com bolinhas, sejam elas pretas ou brancas.
> Como na prateleira temos 15 latas, o total de latas vazias é:
> Portanto, o número de latas que ficaram vazias é igual a 6.

### Q12 · #4001581016 · FGV Agente Administrativo (CM Fortaleza/CE) 2024 · sem resposta

*Câmara Municipal de Fortaleza (CE)* · p. 53

Uma turma é composta por 40 alunos, dos quais:
• 12 gostam de Matemática, mas não de História;
• 19 não gostam de Matemática.
A quantidade de alunos dessa turma que gostam, simultaneamente, de Matemática e de História é

- **A)** 6.
- **B)** 7.
- **C)** 8.
- **D)** 9. ✅
- **E)** 10.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Para resolver esta questão, podemos usar o diagrama de Venn para representar os conjuntos de alunos que gostam de
> Matemática e História. Observe a figura abaixo:
> No diagrama, M é o conjunto dos alunos que gostam de Matemática, H é o conjunto dos alunos que gostam de
> História e U é o conjunto universo, que corresponde à turma inteira. Podemos obter as seguintes informações a partir
> do enunciado:
> n(P ∪B) = 7 + 5 −3
> n(P ∪B) = 9
> V = 15 −9      →
> ​
> V = 6
>
> - Como o total de alunos é 40, podemos escrever:
> - Como 19 não gostam de matemática:
> Substituindo (2) em (1):
> Ora, "x" é exatamente a quantidade de alunos que gostam, simultaneamente, das duas matérias.

### Q13 · #4001579156 · FGV Analista Legislativo - Assessor Legislativo (ALEP) 2024 · sem resposta

*Assembleia Legislativa do Estado do Paraná* · p. 54

Uma escola de ensino médio oferece a seus estudantes cursos extras de francês, italiano e alemão. Os estudantes
podem frequentar um ou mais desses cursos. Uma turma dessa escola tem 50 alunos no total. Todos os estudantes dessa
turma frequentam pelo menos um dos três cursos extras de idiomas oferecidos pela escola, sendo que 30 frequentam o curso
de francês, 20 frequentam italiano e 10 frequentam alemão. Sabe-se ainda que 10 frequentam simultaneamente francês e
italiano, 8 frequentam simultaneamente francês e alemão e 6 frequentam simultaneamente italiano e alemão.
Assinale a opção que indica o número de alunos da turma frequentam simultaneamente os três cursos de idiomas oferecidos
pela escola.

- **A)** 6
- **B)** 10
- **C)** 14 ✅
- **D)** 34
- **E)** 86

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> 12 + x + y + z = 40           (1)
> y + z = 19        (2)
> 12 + x + 19 = 40
> x + 31 = 40
> ​
> x = 9
>
> GABARITO: ANULADA.
> Para resolver esse problema, podemos usar o princípio de inclusão e exclusão, que diz que:
> Nesse caso, F, I e A são os conjuntos dos alunos que frequentam francês, italiano e alemão, respectivamente.
> De acordo com as informações do enunciado, temos:
> - Uma turma dessa escola tem 50 alunos no total:
> - 30 frequentam o curso de francês, 20 frequentam italiano e 10 frequentam alemão.
> - 10 frequentam simultaneamente francês e italiano, 8 frequentam simultaneamente francês e alemão e 6
> frequentam simultaneamente italiano e alemão.
> Substituindo os valores dados, temos:
> Simplificando, obtemos:
> Portanto, existem 14 alunos que frequentam simultaneamente os três cursos de idiomas.

### Q15 · #4002026947 · FGV Cabo (PM SP) 2022 · sem resposta

*Polícia Militar do Estado de São Paulo* · p. 58

Em um conjunto de 20 objetos, 12 têm a característica A e 9 têm a característica B. Apenas 3 dos objetos não possuem nem a
característica A, nem a característica B.
Assim, a quantidade de objetos desse conjunto que possuem simultaneamente as características A e B é igual a

- **A)** 1.
- **B)** 2.
- **C)** 3.
- **D)** 4. ✅

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Se 12 objetos têm a característica A, podemos escrever:
> Se 9 objetos têm a característica B, então:
> 2(39 −x) + 3x = 86
> 78 −2x + 3x = 86
> x = 86 −78
> ​
> x = 8
> n(A) = 12
> n(B) = 9
>
> Nesse conjunto de 20 objetos, 3 não possuem nenhuma dessas duas características. Sendo assim:
> Pronto. Agora, para determinar quantos objetos possuem as duas características simultaneamente, vamos usar o
> princípio da inclusão-exclusão:
> Substituindo o que temos:

### Q16 · #4001334647 · FGV Oficial de Promotoria I (MP SP) 2023 · sem resposta

*Ministério Público do Estado de São Paulo* · p. 59

Em um grupo de 55 pessoas, 32 jogam pôquer, 36 jogam truco, 34  jogam buraco, 18 jogam pôquer e truco, 21 jogam truco
e buraco  e 20 jogam buraco e pôquer.
Se há, no grupo, uma única pessoa que não joga quaisquer desses  três jogos de cartas, então a quantidade de pessoas que
jogam  esses três jogos é

- **A)** 12
- **B)** 11 ✅
- **C)** 9
- **D)** 7
- **E)** 6

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Mais uma questão para usarmos o Princípio da Inclusão-Exclusão! Dessa vez, usaremos três conjuntos. Antes de
> qualquer coisa, vamos organizar as informações do enunciado.
> 32 pessoas jogam pôquer:
> 36 pessoas jogam truco:
> 34 pessoas jogam buraco:
> 18 pessoas jogam pôquer e truco:
> 21 pessoas jogam truco e buraco:
> 20 pessoas jogam buraco e pôquer:
> n(A ∪B) = 20 −3        →          n(A ∪B) = 17
> n(A ∪B) = n(A) + n(B) −n(A ∩B)
> 17 = 12 + 9 −n(A ∩B)
> ​
> n(A ∩B) = 4
> n(P) = 32
> n(T) = 36
> n(B) = 34
> n(P ∩T) = 18
> n(T ∩B) = 21
> n(B ∩P) = 20
>
> Como do grupo de 55 pessoas apenas uma não joga nenhum dos jogos, podemos escrever:
> Agora, podemos usar o PIE para determinar quantos jogam os três jogos.
> Substituindo o que temos:

### Q17 · #4001301201 · FGV Auditor Fiscal da Receita Estadual - Auditoria e Fiscalização (SEFAZ MG) 2023 · sem resposta

*Secretaria de Estado da Fazenda de Minas Gerais* · p. 60

Sobre 3 conjuntos 𝐴, 𝐵 e 𝐶, sabe-se que:
- 𝐴 tem 16 elementos;
- 𝐵 tem 24 elementos;
- 𝐶 tem 18 elementos;
-  𝐴 ∩ 𝐵 tem 5 elementos;
- 𝐵 ∩ C tem 7 elementos;
-  𝐴 ∩ 𝐵 ∩ C tem 3 elementos;
-  𝐴 − (𝐵 ∪ 𝐶) tem 8 elementos.
O número de elementos do conjunto 𝐴 ∪ 𝐵 ∪ 𝐶 é igual a

- **A)** 35
- **B)** 43 ✅
- **C)** 47
- **D)** 48
- **E)** 58

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Questão bem legal sobre conjuntos que nos remete ao Princípio da Inclusão-Exclusão.
> n(P ∪T ∪B) = 55 −1               →              n(P ∪T ∪B) = 54
> n(P ∪T ∪B) = n(P) + n(T) + n(B) −n(P ∩T) −n(T ∩B) −n(B ∩P) + n(P ∩T ∩B)
> 54 = 32 + 36 + 34 −18 −21 −20 + n(P ∩T ∩B)
> 54 = 43 + n(P ∩T ∩B)
> ​
> n(P ∩T ∩B) = 11
>
> Perceba que a única informação que não temos é
> . Todas as outras informações o enunciado deu!
> Ademais, o enunciado nos forneceu
> . Certamente será com esse valor que encontraremos o que
> nos falta. Para entender como isso vai nos ajudar, vamos desenhar o conjunto
> .
> Note que o conjunto
>  é formado por todos os elementos de A que não são elementos da união de
> B com C. É exatamente a região destacada em amarelo na figura acima. Logo, perceba que:
> Muito cuidado na hora de escrever a expressão acima. Muitos alunos podem achar que:
> Mas está errado! A expressão correta é:
> Nós devemos retirar de A apenas o que ele tem em comum com B e C.
> Professor, qual motivo de somar o
> ?
> Pessoal, devemos somar o
>  pois caso exista um elemento que seja comum aos três conjuntos, quando
> fazemos
>  retiramos ele duas vezes! Sendo assim, devemos "devolver" esses elementos
> retirados mais de uma vez. Fazemos isso somando o
> . Esclarecido esses pontos, observe que a
> expressão contém exatamente o que estamos procurando.
> Ademais, temos todos os outros valores. Vamos substituí-los na expressão.
> Pronto! Agora sim temos tudo que precisamos para usar o Princípio da Inclusão-Exclusão.
> n(A ∪B ∪C) = n(A) + n(B) + n(C) −n(A ∩B) −n(B ∩C) −n(A ∩C) + n(A ∩B ∩C)
> n(A ∩C)
> n A −(B ∪C)
> (
> )
> A −(B ∪C)
> A −(B ∪C)
> n A −(B ∪C) =
> (
> )
> n(A) −n(A ∩C) −n(A ∩B) + n(A ∩B ∩C)
> n A −(B ∪C) =
> (
> )
> n(A) −n(B ∪C)  ×
> ​
> n A −(B ∪C) = n(A) −n(A ∩C) −n(A ∩B) + n(A ∩B ∩C)
> (
> )
> n(A ∩B ∩C)
> n(A ∩B ∩C)
> " −n(A ∩C) −n(A ∩B)"
> n(A ∩B ∩C)
> n A −(B ∪C) =
> (
> )
> n(A) −n A ∩C −
> (
> )
> n(A ∩B) + n(A ∩B ∩C)
> 8 = 16 −n(A ∩C) −5 + 3
> n(A ∩C) = 14 −8
> n(A ∩C) = 6
> n(A ∪B ∪C) = n(A) + n(B) + n(C) −n(A ∩B) −n(B ∩C) −n(A ∩C) + n(A ∩B ∩C)
> n(A ∪B ∪C) = 16 + 24 + 18 −5 −7 −6 + 3

### Q18 · #4001246705 · FGV Técnico Legislativo - Área Polícia Legislativa - Especialidade Policial Legislativo Federal (SF) 2022 · sem resposta

*Senado Federal* · p. 62

Um clube tem 180 associados que participam de suas duas atividades sociais. Há 130 frequentadores da cinemateca, enquanto
92 sócios participam das aulas de dança de salão.
Sendo assim, é correto afirmar que

- **A)** mais de 40 sócios participam das duas atividades. ✅
- **B)** menos de 30 sócios participam das duas atividades.
- **C)** mais de 55 sócios só vão às aulas de dança.
- **D)** menos de 80 sócios só vão à cinemateca.
- **E)** menos de 45 sócios só vão às aulas de dança.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Para responder essa questão, vamos usar o Princípio da Inclusão-Exclusão. Seja “C” o conjunto formado por aqueles
> que frequentam a cinemateca e “D” o conjunto formado por aqueles que participam da dança de salão. Como 180
> associados participam de alguma dessas duas atividades, podemos escrever:
> Por sua vez, como 130 frequentam a cinemateca:
> Sabemos ainda que 92 frequentam a dança de salão:
> Do Princípio da Inclusão-Exclusão, podemos escrever que:
> Substituindo o que temos:
> n(A ∪B ∪C) = 61 −18
> ​
> n A ∪B ∪C = 43
> (
> )
> n(C ∪D) = 180
> n(C) = 130
> n(D) = 92
> n(C ∪D) = n(C) + n(D) −n(C ∩D)
> 180 = 130 + 92 −n(C ∩D)
> n(C ∩D) = 222 −180
> n(C ∩D) = 42
>
> Logo, podemos concluir que 42 sócios participam das duas atividades. A alternativa que está de acordo com o
> nosso resultado é a A.

### Q19 · #4001217567 · FGV Cerimonialista Legislativo (CM Taubaté/SP) 2022 · sem resposta

*Câmara Municipal de Taubaté (SP)* · p. 63

Em uma assembleia com 172 votantes, duas propostas independentes, A e B, foram colocadas em votação. Cada votante
votou a favor ou contra cada uma das duas propostas. Sabe-se que 138 votaram a favor da proposta A, 74 votaram a favor da
proposta B e 32 votaram contra as duas propostas.
O número de votantes que votaram a favor da proposta A e contra a proposta B é

- **A)** 66 ✅
- **B)** 69
- **C)** 72
- **D)** 74
- **E)** 140

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Vamos resolver essa questão usando Diagramas de Venn. Como temos duas propostas:
> Com o diagrama pré-esquematizado, vamos inserir as informações do enunciado.
> Vou explicar melhor o diagrama acima! Observe que o enunciado não falou quantos votaram a favor das duas
> propostas. Sendo assim, coloquei o “x” na intersecção dos conjuntos. Ademais, como sabemos que 32 votou contra
>
> as duas propostas, deixei essa quantidade fora de A e B, mas ainda dentro do universo dos votantes. Por fim, devemos
> saber que, após organizar essas regiões, a soma de todas as quantidades deve resultar nos 172 votantes da
> assembleia.
> Pronto, com o valor de “x”, vamos complementar o diagrama.
> Como o enunciado quer o número de votantes a favor de A e contra B, então queremos a seguinte região:

### Q20 · #4001216841 · FGV Contador Legislativo (CM Taubaté/SP) 2022 · sem resposta

*Câmara Municipal de Taubaté (SP)* · p. 64

A prefeitura de certo município formou com seus funcionários 3 comissões para examinar assuntos diferentes.
Sabe-se que:
• há funcionários que participam de mais de uma comissão.
• cada comissão é formada por 15 funcionários.
• em cada comissão há 5 funcionários que não participam de mais nenhuma outra comissão.
• há 2 funcionários que participam das três comissões.
O número de funcionários que participam de, pelo menos, uma comissão é igual a

- **A)** 29 ✅
- **B)** 31
- **C)** 36
- **D)** 39
- **E)** 43

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Como são três comissões, vamos chamá-las de “A”, “B” e “C”.
> Agora, vamos inserir no diagrama algumas informações que a questão passou.
> As informações que usamos foram: (i) em cada comissão há 5 funcionários que não participam de mais nenhuma
> outra comissão; e (ii) há 2 funcionários que participam das três comissões.
> Nas intersecções duplas, colocamos as incógnitas “x”, “y” e “z” pois nada conseguimos afirmar no momento sobre
> elas. Agora, vamos usar a seguinte informação: cada comissão é composta por 15 funcionários. Com isso, podemos
> equacionar:
> Agora, vamos somar as três equações acima, membro a membro.
> 5 + x + y + 2 = 15          →          x + y = 8
> 5 + x + z + 2 = 15          →          x + z = 8
> 5 + z + y + 2 = 15          →         z + y = 8
> (x + y) + (x + z) + (z + y) = 24
> 2 ⋅(x + y + z) = 24
> x + y + z = 12
>
> Professor, o que vamos fazer com essa soma?
> Galera, vamos lá! Observe que o enunciado pede o número de funcionários que participam de pelo menos uma
> comissão. Isso compreende tudo que está dentro dos diagramas.
> Sendo assim, o que estamos procurando é:
> Podemos usar a soma “
> ” que determinamos anteriormente.

### Q21 · #4001220920 · FGV Apresentador Legislativo de Rádio e Televisão (CM Taubaté/SP) 2022 · sem resposta

*Câmara Municipal de Taubaté (SP)* · p. 66

Uma empresa disponibilizou 3 cursos de aperfeiçoamento para seus funcionários: o Curso A, o Curso B e o Curso C. Como o
horário permitia, cada funcionário poderia se matricular em mais de um curso. Terminado o prazo de matrículas, verificou-se
que 8 funcionários se matricularam no curso A, 10 no curso B e 12 no curso C. Havia 4 funcionários matriculados nos cursos
A e B, 4 funcionários nos cursos B e C e, também, 4 nos cursos A e C. Sabe-se ainda que há 1 único funcionário matriculado
apenas no curso A.
O número de funcionários que estão matriculados em ao menos 1 curso é

- **A)** 19 ✅
- **B)** 21
- **C)** 23
- **D)** 27
- **E)** 30

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Vamos resolver esse exercício usando apenas os Diagramas de Venn! O primeiro passo é desenhá-los.
> T = 5 + 5 + 5 + 2 + x + y + z          →           T = 17 + x + y + z
> x + y + z
> T = 17 + 12          →
> ​
> T = 29
>
> Nesse momento, devemos inserir as informações que possuímos. Ressalto que essas informações não podem ser
> colocadas de qualquer forma no diagrama. Existe uma ordem que deve ser observada! Começamos inserindo a
> quantidade referente à intersecção tripla, depois colocamos aquelas referentes às intersecções duplas e, por fim,
> aquelas referentes aos conjuntos isoladamente.
> Professor, o enunciado não falou quantos alunos se matricularam nos três cursos!
> Então vamos chamar essa quantidade de “x”.
> Agora, vamos para as intersecções duplas. O enunciado nos disse que:
> - 4 funcionários matriculados nos cursos A e B;
> - 4 funcionários nos cursos B e C;
> - 4 funcionários nos cursos A e C.
> No diagrama, ficamos:
> Por fim, vamos analisar as informações sobre cada conjunto. Esse momento é mais delicado! Note que devemos ter 8
> funcionários em A. No nosso desenho até agora, temos:
>
> Queremos determinar o “y” para preencher o diagrama. Devemos somar tudo dentro de A e igualar a 8, pois A deve
> ter 8 funcionários matriculados (conforme informado na questão).
> Com isso:
> Vamos seguir esse mesmo raciocínio para as demais regiões que ainda faltam.
> - 10 funcionários no curso B:
> - 12 funcionários no curso C:
> (4 −x) + x + (4 −x) + y = 8       →        y = x
> (4 −x) + x + (4 −x) + z = 10        →        z = 2 + x
>
> Pronto! Temos nosso diagrama esquematizado e preenchido!
> Agora vem uma informação superimportante: há 1 único funcionário matriculado apenas no curso A.
> Qual região do diagrama representa exatamente esse grupo?
> Logo,
> Com o valor de “x”, podemos usá-lo em todo diagrama.
> (4 −x) + x + (4 −x) + w = 12        →        w = 4 + x
> x = 1
>
> Como a questão pede o número de funcionários matriculados em pelo menos um curso, basicamente queremos a
> soma dos valores em todas as regiões.

### Q22 · #4001215298 · FGV Agente de Segurança Penitenciário (SEJUSP MG) 2022 · sem resposta

*Secretaria de Estado de Justiça e Segurança Pública de Minas Gerais* · p. 70

Um grupo de 60 estudantes que se formaram juntos no Ensino Médio resolveu formar 2 grupos no WhatsApp: GP1 e GP2.
Sabe-se que dos 60 estudantes, 7 resolveram não participar do GP1 nem do GP2 e que os números de participantes do GP1 e
do GP2 são, respetivamente, 41 e 32.
O número de estudantes que participam simultaneamente dos dois grupos é

- **A)** 7.
- **B)** 13.
- **C)** 20. ✅
- **D)** 23.
- **E)** 32.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Vamos aproveitar essa questão para treinar um pouco a fórmula do Princípio da Inclusão-Exclusão. Inicialmente, note
> que temos 60 estudantes, mas 7 deles não participaram de qualquer dos grupos. Com isso, podemos escrever que:
> Além disso, como o número de participantes dos grupos GP1 e GP2 são, respectivamente, 41 e 32, então:
> Pronto! Agora, vamos escrever a fórmula.
> T = 1 + 3 + 1 + 3 + 3 + 3 + 5          →
> ​
>  T = 19
> n(GP1 ∪GP2) = 60 −7       →        n(GP1 ∪GP2) = 53
> n(GP1) = 41           e         n(GP2) = 32
> n(GP1 ∪GP2) = n(GP1) + n(GP2) −n(GP1 ∩GP2)
>
> A questão pede o número de estudantes que participam simultaneamente dos dois grupos. Logo, queremos
> determinar
> . Para isso, vamos substituir as informações que temos na fórmula acima.

### Q23 · #4001215325 · FGV Agente de Segurança Penitenciário (SEJUSP MG) 2022 · sem resposta

*Secretaria de Estado de Justiça e Segurança Pública de Minas Gerais* · p. 71

Os conjuntos A, B e C possuem, cada um, 10 elementos e são tais que: A e B possuem elementos em comum, B e C possuem
elementos em comum, mas A e C não possuem elementos comuns. Entre os elementos da união dos três conjuntos sabe-se
que 8 elementos pertencem apenas ao conjunto A e 5 elementos pertencem apenas ao conjunto C.
O número de elementos que pertencem apenas ao conjunto B é

- **A)** 1.
- **B)** 2.
- **C)** 3. ✅
- **D)** 4.
- **E)** 5.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Questão boa, vamos resolvê-la utilizando diagramas. Para começar, temos:
> Ora, se A e C não possuem elementos em comum, já podemos escrever:
> n(GP1 ∩GP2)
> 53 = 41 + 32 −n(GP1 ∩GP2)
> n(GP1 ∩GP2) = 73 −53
> ​
> n GP1 ∩GP2 = 20
> (
> )
>
> Como 8 elementos pertencem apenas ao conjunto A:
> Ainda, sabemos que 5 elementos pertencem apenas ao conjunto C:
> Pronto, esse é o diagrama inicial que conseguimos desenhar com as informações que o enunciado passou.
> Agora, nas regiões que não temos informações, vamos colocar algumas incógnitas.
> Observe que a questão pede o número de elementos que pertencem apenas ao conjunto B. No nosso diagrama, esse
> número corresponde a “x”. Para encontrá-lo, vamos usar a informação que cada conjunto possui 10 elementos.
> Sendo assim, podemos escrever que:

## (sem heading) (2)

### Q5 · #4000990913 · FGV Técnico de Nível Superior (SSP AM) 2022 · sem resposta ⚠️ fórmula

*Secretaria de Segurança Pública do Estado do Amazonas* · p. 33

Sobre dois conjuntos A e B sabe-se que:
• A união de A e B tem 130 elementos.
A ∪B = 1,  2,  3,  4,  5,  6,  7                   A −
{
}
B = {1,  2,  5}
A ∪B = {1,  2,  3,  4,  5,  6,  7}
A −B = {1,  2,  5}
​
B = 3,  4,  6,  7
{
}

• A diferença B – A tem 50 elementos.
• A diferença A – B tem 60 elementos.
Sendo x o número de elementos de A e y o número de elementos de B, o valor de x + y é igual a

- **A)** 110.
- **B)** 120.
- **C)** 130.
- **D)** 140.
- **E)** 150. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Primeiramente, vamos relembrar o que significa os conjuntos diferenças apontados no enunciado.
> 1)
>  é o conjunto formado por todos os elementos de B que não são elementos de A.
> 2) Analogamente,
>  é o conjunto formado por todos os elementos de A que não são elementos de B.
> Agora, visualize esses conjuntos para melhor compreensão.
> O conjunto
>  está representado pela região verde. Note que é tudo de
>  menos a parte vermelha. Essa parte
> vermelha representa os elementos de A que também são elementos de
> , ou seja, a intersecção dos dois
> conjuntos. Por sua vez, a região azul representa o conjunto
> .
> Observe que já colocamos as quantidades de cada desses conjuntos. Como não sabemos quantos elementos
> pertencem a
>  e a
>  simultaneamente, então vamos chamar essa quantidade de "z". O enunciado nos diz que a
> união desses dois conjuntos possui 130 elementos. Na prática, isso significa que se somamos todas as regiões
> destacadas no diagrama de Venn acima, então devemos obter esses 130 elementos.
> Pronto, temos "z". Com ele, podemos determinar quantos elementos possui cada um dos conjuntos.
> B −A
> A −B
> A −B
> A
> B
> B −A
> A
> B
> 60 + z + 50 = 130        →        z = 130 −110       →
> ​
> z = 20
> n(A) = 60 + z      →        n(A) = 60 + 20        →
> ​
> n A = 80
> (
> )

### Q14 · #4001477682 · FGV Analista Legislativo - Contador (CD) 2023 · sem resposta ⚠️ fórmula/texto misturado

*Câmara dos Deputados* · p. 55

Dra. Míriam é a responsável pelo atendimento psicológico de 97 estudantes de uma escola, às segundas, quartas e sextas. Há
21 estudantes que só procuram a Dra. Míriam na segunda-feira, 20 que só comparecem às quartas e 17 que só vão às sextas.
Dra. Míriam atende 48 estudantes às segundas, 53 às quartas e 43 às sextas.
O número de estudantes que são atendidos três vezes por semana é igual a

- **A)** 7.
- **B)** 8. ✅
- **C)** 9. n(F ∪I ∪A) = n(F) + n(I) + n(A) −n(F ∩I) −n(F ∩A) −n(I ∩A) + n(F ∩I ∩A) n(F ∪I ∪A) = 50 n(F) = 30 n(I) = 20 n(A) = 10 n(F ∩I) = 10 n(F ∩A) = 8 n(I ∩A) = 6 50 = 30 + 20 + 10 −10 −8 −6 + n(F ∩I ∩A) ​ n F ∩I ∩A   =  14 ( )
- **D)** 10.
- **E)** 11.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Organizaremos as informações da questão em um diagrama de Venn.
> Como há 21 estudantes que só procuram a Dra. Míriam na segunda-feira, 20 que só comparecem às quartas e 17
> que só vão às sextas, podemos escrever:
> Como nenhuma informação foi dada sobre as intersecções, vamos colocar incógnitas.
>
> Queremos determinar o "x", pois ele retrata justamente a quantidade de estudantes que são atendidos três vezes na
> semana. Agora, com o diagrama pré-esquematizado, vamos para as próximas informações dadas pelo enunciado:
> - Dra. Míriam atende 48 estudantes às segundas.
> Nesse caso, somamos todas as quantidades dentro de "SEG" e igualamos a 48.
> Vamos repetir esse raciocínio sabendo que a Dra. Mirian atende 53 às quartas e 43 às sextas:
> Por fim, o enunciado ainda fala que a quantidade de alunos atendidos é 97. Dessa forma, a soma de todas as
> quantidades no diagrama deve resultar nesse número.
> Observe que temos 4 equações e 4 incógnitas.
> Para resolver esse sistema, vamos somar as equações (1), (2) e (3).
> Da equação (4), podemos tirar que:
> 21 + a + b + x = 48                        →                    a + b + x = 27             (1)
> 20 + a + c + x = 53                        →                    a + c + x = 33               (2)
> 17 + b + c + x = 43                        →                    b + c + x = 26                (3)
> 21 + a + b + x + 21 + c + 17 = 97                       →                    x + (a + b + c) = 39            (4)
> (a + b + x) + (a + c + x) + (b + c + x) = 27 + 33 + 26
> 2(a + b + c) + 3x = 86                 (5)
> (a + b + c) = 39 −x
>
> Vamos substituir esse resultado em (5):
> Logo, temos oito estudantes que são atendidos 3 vezes na semana.

## Mapa de headings

Lido pelo simulado-banco, banco-questoes e bloco-banco (coluna Ref. TEC = #id da questão).

| # | Heading | Ref. TEC | Como |
| --- | --- | --- | --- |
| 1 | [[P1 - Raciocínio Lógico#- Teoria dos Conjuntos;]] | #4002417839 | página |
| 2 | [[P1 - Raciocínio Lógico#- Teoria dos Conjuntos;]] | #4001470016 | página |
| 3 | [[P1 - Raciocínio Lógico#- Teoria dos Conjuntos;]] | #4001505028 | página |
| 4 | [[P1 - Raciocínio Lógico#- Teoria dos Conjuntos;]] | #4001333432 | página |
| 6 | [[P1 - Raciocínio Lógico#- Teoria dos Conjuntos;]] | #2224913639 | página |
| 7 | [[P1 - Raciocínio Lógico#- Teoria dos Conjuntos;]] | #4001458149 | página |
| 8 | [[P1 - Raciocínio Lógico#- Teoria dos Conjuntos;]] | #975746514 | página |
| 9 | [[P1 - Raciocínio Lógico#- Teoria dos Conjuntos;]] | #4000072510 | página |
| 10 | [[P1 - Raciocínio Lógico#- Teoria dos Conjuntos;]] | #1045565998 | página |
| 11 | [[P1 - Raciocínio Lógico#- Teoria dos Conjuntos;]] | #4001621579 | página |
| 12 | [[P1 - Raciocínio Lógico#- Teoria dos Conjuntos;]] | #4001581016 | página |
| 13 | [[P1 - Raciocínio Lógico#- Teoria dos Conjuntos;]] | #4001579156 | página |
| 15 | [[P1 - Raciocínio Lógico#- Teoria dos Conjuntos;]] | #4002026947 | página |
| 16 | [[P1 - Raciocínio Lógico#- Teoria dos Conjuntos;]] | #4001334647 | página |
| 17 | [[P1 - Raciocínio Lógico#- Teoria dos Conjuntos;]] | #4001301201 | página |
| 18 | [[P1 - Raciocínio Lógico#- Teoria dos Conjuntos;]] | #4001246705 | página |
| 19 | [[P1 - Raciocínio Lógico#- Teoria dos Conjuntos;]] | #4001217567 | página |
| 20 | [[P1 - Raciocínio Lógico#- Teoria dos Conjuntos;]] | #4001216841 | página |
| 21 | [[P1 - Raciocínio Lógico#- Teoria dos Conjuntos;]] | #4001220920 | página |
| 22 | [[P1 - Raciocínio Lógico#- Teoria dos Conjuntos;]] | #4001215298 | página |
| 23 | [[P1 - Raciocínio Lógico#- Teoria dos Conjuntos;]] | #4001215325 | página |
