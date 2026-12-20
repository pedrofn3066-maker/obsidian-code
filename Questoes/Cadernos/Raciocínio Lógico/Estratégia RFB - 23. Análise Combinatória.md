---
tipo: caderno-estrategia
data: 2026-12-20
idCaderno: 954163692
caderno: "Estratégia RFB · 23. Análise Combinatória"
materia: Raciocínio Lógico
questoes: 57
banca: "FGV"
bancas: {"FGV": 57}
ano_min: 2015
ano_max: 2025
fiscal_pct: 9
fonte: "inbox/RFB/Raciocinio-Logico-Matematico/md/23. Análise Combinatória.md"
pontos: "[[Questoes/Cadernos/Raciocínio Lógico/Estratégia RFB - 23. Análise Combinatória]]"
---
# Caderno — Estratégia RFB · 23. Análise Combinatória

Questões FGV do PDF do curso (`inbox/RFB/Raciocinio-Logico-Matematico/md/23. Análise Combinatória.md`), gravadas por `PY/estrategia-caderno.py`. Não edite à mão: regerar sobrescreve. Gabarito do próprio PDF. O heading de cada questão está na tabela do fim (o /simulado e o /caderno só sorteiam as que estão nela; ⚠️ = depende de figura ou tem fórmula quebrada na extração, fora da tabela).

Questões: 57. No mapa de headings: 43.

## Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações) (43)

### Q1 · #4000873164 · FGV Curso de Formação de Oficiais Combatentes (PM PB) 2021 · sem resposta

*Polícia Militar do Estado da Paraíba* · p. 7

Cada vértice de um quadrado ABCD deverá ser pintado com uma cor. Há 5 cores diferentes disponíveis para essa tarefa. A
única restrição é que os vértices que estejam em extremidades opostas de qualquer diagonal do quadrado (AC e BD) sejam
pintados com cores diferentes.
O número de maneiras diferentes de pintar os vértices desse quadrado é:

- **A)** 18;
- **B)** 60;
- **C)** 120;
- **D)** 240;
- **E)** 400. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> A questão informa que temos 5 cores disponíveis para pintar 4 vértices de um quadrado:
> No entanto, a cor do vértice A deve ser diferente da cor do vértice C; e a cor do vértice B deve ser diferente da cor
> do vértice D.
> Assim, há 5 possibilidades para o vértice A e 4 possibilidades para o vértice C.
> Similarmente, há 5 possibilidades para o vértice B e 4 possibilidades para o vértice D.
> Pelo princípio multiplicativo, o número total de possibilidades para todos os 4 vértices é:
> 5 x 5 x 4 x 4 = 400
> Contagem de Divisores
>
> Com base no princípio multiplicativo, é possível calcular a quantidade de divisores de um
> número natural. O primeiro passo é fatorar o número natural em números primos.
> Por exemplo, vamos fatorar o número 60:
> Assim, podemos representar o número 60, a partir dos seus divisores primos, da seguinte
> forma:
> Agora é o pulo do gato: Todos os divisores de um número são formados pelo produto de um
> subconjunto dos seus divisores primos. Por exemplo, o número 15 é produto de 3 e 5 e pode
> ser representado como:
> Assim, todos os divisores de 60, que indicamos como
> , podem ser representados da
> seguinte forma:
> Logo, as possibilidades para cada expoente são:
> : 0, 1 ou 2 (3 possibilidades);
> : 0 ou 1 (2 possibilidades);
> : 0 ou 1 (2 possibilidades).
> Pelo princípio multiplicativo, devemos multiplicar as possibilidades desses eventos para
> encontrar o número de possibilidades, no total:
> 3 x 2 x 2 = 12
> Logo, há 12 divisores de 60.
> ​
> 60
> 2
> 30
> 2
> 15
> 3
> 5
> 5
> 1
> ​
> ​
> 60 = 2 ×
> 2
> 3 ×
> 1
> 51
> 15 = 2 ×
> 0
> 3 ×
> 1
> 51
> d
> ​
> 60
> d
> ​ =
> 60
> 2 ×
> x
> 3 ×
> y
> 5 ,   sendo x ≤2,  y ≤1,z ≤1
> z
> x
> y
> z
>
> Isso porque o número de possibilidades que cada expoente pode assumir é igual ao seu valor,
> mais 1, correspondente ao zero.

### Q2 · #4002009511 · FGV Técnico Judiciário - Área Administrativa - Especialidade Agente da Polícia Judicial (Poder Judiciário da União) 2025 · sem resposta

*Tribunal Regional do Trabalho de Mato Grosso do Sul (24ª Região)* · p. 20

Na distante galáxia de XPTO3 será disputado o torneio de YZW. Cada jogo do torneio reúne dois contendores. O vencedor
segue para a próxima etapa, o perdedor é eliminado. O torneio segue até que o campeão vença a última contenda e,
portanto, o torneio.
Se 23.987 contendores participarão do torneio, o número total de jogos que será disputado é igual a

- **A)** 18.560.
- **B)** 23.986. ✅
- **C)** 383.792.
- **D)** 767.584.
- **E)** 1.535.168.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Cada jogo elimina exatamente 1 competidor. Se inicialmente temos 23.987 competidores e o torneio segue até que
> reste 1 competidor, então deve haver 23.987 - 1 = 23.986 competidores eliminados. Para isso, são necessários 23.986
> jogos.
> 23.1.1 Questões Comentadas - FGV

### Q3 · #4001943710 · FGV Perito Criminal - Área I (PC MG) 2025 · sem resposta

*Polícia Civil do Estado de Minas Gerais* · p. 21

Um perito criminal precisa analisar um conjunto de quatro amostras coletadas de uma cena de crime.
As amostras incluem os seguintes itens distintos:
• cinco fibras de tecido;
• três fios de cabelo;
• dois fragmentos de vidro; e
• uma amostra de solo.
Para realizar a análise, ele precisa escolher exatamente três itens entre as amostras, mas cada item deve pertencer a uma
amostra diferente.
O número total de diferentes trios de itens que o perito pode escolher é

- **A)** 59.
- **B)** 60.
- **C)** 61. ✅
- **D)** 62.
- **E)** 63.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> Questões Comentadas – FGV
> Princípios de Contagem
>
> GABARITO: LETRA C.
> Como os itens escolhidos devem ser de amostras diferentes, as possibilidades são:
> uma fibra de tecido E um fio de cabelo E um fragmento de vidro (que vamos chamar de A). Sabendo que há 5
> fibras de tecido, 3 fios de cabelo e 2 fragmentos de vidro, o número de maneiras de selecionar uma amostra
> com essas características é o produto (princípio multiplicativo):
> uma fibra de tecido E um fio de cabelo E uma amostra de solo (que vamos chamar de B). Sabendo que há 5
> fibras de tecido, 3 fios de cabelo e 1 amostra de solo, o número de maneiras de selecionar uma amostra com
> essas características é o produto (princípio multiplicativo):
> uma fibra de tecido E um fragmento de vidro E uma amostra de solo (que vamos chamar de C). Sabendo que há
> 5 fibras de tecido, 2 fragmentos de vidro e 1 amostra de solo, o número de maneiras de selecionar uma amostra
> com essas características é o produto (princípio multiplicativo):
> um fio de cabelo E um fragmento de vidro E uma amostra de solo (que vamos chamar de D). Sabendo que há 3
> fios de cabelo, 2 fragmentos de vidro e 1 amostra de solo, o número de maneiras de selecionar uma amostra com
> essas características é o produto (princípio multiplicativo):
> Considerando que esses cenários são mutuamente excludentes, o número de maneira de selecionar uma amostra do
> tipo A OU do tipo B OU do tipo C OU do tipo D é a soma (princípio aditivo):

### Q5 · #4002009508 · FGV Técnico Judiciário - Área Administrativa - Especialidade Agente da Polícia Judicial (Poder Judiciário da União) 2025 · sem resposta

*Tribunal Regional do Trabalho de Mato Grosso do Sul (24ª Região)* · p. 23

Um palíndromo numérico, ou capicua, é um número que lido de trás para a frente é igual ao número original. Por exemplo:
121, 35653, 8778, 108801 são palíndromos. Entre os números de seis algarismos, a quantidade de palíndromos numéricos é
igual a

- **A)** 600. n = 2 × 2 = 4
- **B)** 900. ✅
- **C)** 8.100.
- **D)** 18.000.
- **E)** 180.000.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Para definir um palíndromo de 6 algarismos, precisamos pensar nos 3 primeiros algarismos, pois os outros 3 estarão
> definidos: o último algarismo deve ser igual ao primeiro; o penúltimo algarismo deve ser igual ao segundo; e o quarto
> algarismo deve ser igual ao terceiro.
> Para o primeiro algarismo, podemos selecionar qualquer dígito de 1 a 9 (9 possibilidades); para o segundo algarismo,
> podemos selecionar qualquer dígito de 0 a 9 (10 possibilidades), uma vez que a repetição é permitida; para o terceiro
> algarismo, também podemos selecionar qualquer dígito de 0 a 9 (10 possibilidades).
> Pelo princípio multiplicativo, o número de possibilidades é:

### Q6 · #4001980927 · FGV Soldado 2ª Classe (PM SP) 2025 · sem resposta

*Polícia Militar do Estado de São Paulo* · p. 24

Para receber o novo comandante, o 1º Tenente Ramiro deverá organizar, no pátio do quartel da PM, uma formação retangular
com 72 soldados dispostos regularmente em linhas (horizontais) e colunas (verticais). Sabe-se que essa formação retangular
deve ter, no mínimo, três linhas e, no mínimo, oito colunas.
O número de arrumações diferentes que Ramiro poderá fazer é igual a

- **A)** 2.
- **B)** 3. n = 9 × 10 × 10 = 900
- **C)** 4.
- **D)** 5. ✅
- **E)** 6.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Para formar retângulos exatos com 72 soldados, precisamos que o número de linhas vezes o número de colunas seja
> igual a 72. Por isso, precisamos pensar nos divisores de 72, quais sejam
> O enunciado informa que a formação deve ter no mínimo 3 linhas e, no mínimo 8 colunas (ou seja, no máximo 9
> linhas). Assim, a formação pode ter 3, 4, 6, 8 ou 9 linhas, o que corresponde a 5 arrumações possíveis.

### Q7 · #4001245841 · FGV Técnico Judiciário - Área Administrativa (Poder Judiciário da União) 2022 · sem resposta

*Tribunal Regional do Trabalho do Maranhão (16ª Região)* · p. 25

Em um jogo, as peças têm a forma abaixo, formada por 6 quadradinhos.
Na primeira fase do jogo, as peças devem ter exatamente 2 quadradinhos pretos e os outros brancos, mas os dois
quadradinhos pretos não podem ser vizinhos, ou seja, não podem ter um lado em comum.
O número de peças diferentes na primeira fase desse jogo é

- **A)** 9. ✅
- **B)** 10.
- **C)** 12.
- **D)** 14.
- **E)** 16.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Precisamos encontrar o número de peças diferentes com 2 quadradinhos pretos e 4 brancos, de modo que os
> quadradinhos pretos não sejam vizinhos. Se um dos quadrados de cima seja preto, restarão 3 possibilidades para o
> outro quadrado preto:
> Caso o outro quadrado de cima seja preto, o número de possibilidades é o mesmo. Logo, o número de peças
> diferentes com um quadrado preto em cima é (princípio aditivo):
> 3 + 3 = 6
> Se ambos os quadrados de cima forem brancos, os quadrados inferiores terão as seguintes possibilidades:
> i) PBPB
> ii) BPBP
> iii) PBBP
> O número total de peças diferentes é (princípio aditivo):
> 6 + 3 = 9

### Q8 · #4001216839 · FGV Contador Legislativo (CM Taubaté/SP) 2022 · sem resposta

*Câmara Municipal de Taubaté (SP)* · p. 26

Utilizando apenas os elementos do conjunto {0, 1, 2, 3, 4, 5} a quantidade de números ímpares de 3 algarismos distintos que
podem ser formados é

- **A)** 24.
- **B)** 26.
- **C)** 48. ✅
- **D)** 60.
- **E)** 96.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
>
> A questão pede para formarmos números ímpares de 3 algarismos distintos do conjunto {0, 1, 2, 3, 4, 5}. Para isso, o
> último algarismo deve ser ímpar. Sabendo que há 3 números ímpares {1, 3, 5}, há 3 possibilidades para o último
> algarismo:
> Considerando que 0 não pode ser escolhido como primeiro algarismo, restarão 4 possibilidades (2 números ímpares e
> os números 2 e 4) para a escolha do primeiro algarismo:
> Para a escolha do segundo algarismo, restarão 4 possibilidades, uma vez que o número 0 pode ser escolhido para essa
> posição:
> Pelo princípio multiplicativo, o número total de maneiras de formar um número nessas condições é o produto:

### Q10 · #4001033170 · FGV Secretário Assistente (MP GO) 2022 · sem resposta

*Ministério Público do Estado de Goiás* · p. 28

No código Morse, as “letras” são · e – (ponto e traço). Certa instrução é formada por “símbolos” e cada símbolo é
formado por uma sequência de duas, três ou quatro letras do código Morse. Por exemplo, “– · –” e “– – ·” são símbolos
diferentes.
O número de símbolos diferentes que essa instrução possui é

- **A)** 18.
- **B)** 20.
- **C)** 24.
- **D)** 26.
- **E)** 28. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> O enunciado afirma que os símbolos do código Morse são sequências de 2, 3 ou 4 "letras", as quais podem ser um
> ponto (·) ou traço (-). Assim, há 2 possibilidades para cada "letra".
> O número de símbolos com 2 "letras" é, pelo princípio multiplicativo:
> O número de símbolos com 3 "letras" é:
> 3
> ​ ​
> ​
> 3
> 2
> 2
> ​
> n = 3 × 2 × 2 = 12
> 2
> 2
> ​
> 2 × 2 = 4
>
> Por fim, o número de símbolos com 4 "letras" é:
> Como essas possibilidades são mutuamente excludentes, o número total de símbolos é a soma (princípio aditivo):

### Q12 · #4001372347 · FGV Professor de Educação Básica II - Matemática (Pref Paulínia/SP) 2021 · sem resposta

*Prefeitura de Paulínia (SP)* · p. 32

Dois dados comuns, um azul e outro vermelho, são lançados. Sejam:
x, o número de maneiras diferentes de se obter soma 3;
y, o número de maneiras diferentes de se obter soma 6;
z, o número de maneiras diferentes de se obter soma 9.
É correto afirmar que:

- **A)** x < y < z
- **B)** x = y = z
- **C)** x = y < z
- **D)** x < z < y ✅
- **E)** z < y < x

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Para que a soma de dois dados seja igual a 3, é necessário termos 1 em um dado e 2 no outro dado. Como podemos
> ter 1 - azul e 2 - vermelho ou o contrário, há 2 possibilidades de obtermos a soma 3:
> x = 2
> Para que a soma seja igual a 6, o primeiro dado pode apresentar qualquer resultado de 1 a 5, enquanto o segundo
> dado apresenta o complemento para formar 6. Ou seja, podemos ter 1 e 5, 2 e 4, 3 e 3, 4 e 2, 5 e 1. Portanto, há 5
> possibilidades de obtermos a soma 6:
> y = 5
> Por fim, para que a soma seja 9, o primeiro dado pode obter qualquer resultado de 3 a 6, enquanto o segundo dado
> apresenta o complemento para formar 9. Ou seja, podemos ter 3 e 6, 4 e 5, 5 e 4, 6 e 3. Logo, há 4 possibilidades:
> z = 4
> Portanto, temos x < z < y.
> 2021
> FGV
> Indústria de Material Bélico do Brasil

### Q13 · #4000760303 · FGV Guarda de Segurança Patrimonial (IMBEL) 2021 · sem resposta

*Indústria de Material Bélico do Brasil* · p. 33

Uma empresa solicita a seus funcionários que cadastrem uma senha de 4 dígitos (algarismos de 0 a 9) com a condição de
que essa senha não contenha três dígitos iguais juntos.
O número de senhas possível é

- **A)** 9760.
- **B)** 9780.
- **C)** 9800.
- **D)** 9810. ✅
- **E)** 9820.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> A questão informa que a senha precisa ser de 4 dígitos, mas não pode haver 3 dígitos iguais juntos. Primeiro, vamos
> formar a senha, desconsiderando-se qualquer restrição, sabendo que há 10 algarismos possíveis (de 0 a 9) para cada
> dígito:
> Pelo princípio multiplicativo, o total de senhas possíveis é:
> 10 x 10 x 10 x 10 = 10.000
> Agora, vejamos as senhas que não atendem à condição indicada. Supondo que um algarismo será repetido 3 vezes e
> que haverá um algarismo diferente para formar a senha de 4 dígitos, há 10 possibilidades para escolher o algarismo
> que será repetido e 9 possibilidades para escolher o algarismo diferente.
> Ademais, os algarismos repetidos podem ocupar as três posições iniciais da senha (A A A X) ou as três posições finais
> da senha (X A A A). Assim, para cada possibilidade de escolher o algarismo repetido e o algarismo diferente, há 2
> maneiras de organizá-los.
> Pelo princípio multiplicativo, o número de senhas que podem ser formadas com um algarismo repetido 3 vezes e um
> algarismo diferente é:
> 10 x 9 x 2 = 180
> Também temos que remover os casos em que todos os algarismos são iguais, pois neste caso também haverá 3
> algarismos iguais juntos, o que não é permitido. Nessa situação, há 10 possibilidades para a escolha do único
> algarismo da senha. Assim, o número de senhas que não apresentam 3 algarismos iguais juntos é:
> 10.000 - 180 - 10 = 9.810

### Q14 · #193890711 · FGV Assistente Legislativo - Especialidade: Técnico em Eletroeletrônica (ALE-RO) 2018 · sem resposta

*Assembleia Legislativa do Estado de Rondônia* · p. 36

Em um circuito elétrico há 4 disjuntores que podem ficar, cada um deles, independente dos demais, nas posições “ligado” ou
“desligado”.
O número de maneiras diferentes de se posicionar (“ligado” ou “desligado”) esses 4 disjuntores é

- **A)** 4.
- **B)** 6.
- **C)** 8.
- **D)** 12.
- **E)** 16. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Há 4 disjuntores e duas posições para cada um. Pelo princípio multiplicativo, o número de maneiras diferentes de
> posicionar o conjunto desses 4 disjuntores é:
> 2 x 2 x 2 x 2 = 16

### Q15 · #62122828 · FGV Analista Legislativo - Especialidade: Processo Legislativo (ALE-RO) 2018 · sem resposta

*Assembleia Legislativa do Estado de Rondônia* · p. 36

O presidente e o vice-presidente de uma comissão serão escolhidos entre os 10 deputados do Partido X e os 6 deputados do
Partido Y. Os Partidos acordaram que os dois cargos não poderão ser ocupados por deputados de um mesmo Partido.
O número de maneiras diferentes de se escolher o presidente e o vice-presidente dessa comissão, é

- **A)** 16.
- **B)** 32.
- **C)** 60.
- **D)** 64.
- **E)** 120. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
>
> Se o presidente for do Partido X, haverá 10 possibilidades para o presidente, e 6 possibilidades para escolher o vice-
> presidente, dentre os membros do Partido Y.
> Analogamente, se o presidente for do Partido Y, haverá 6 possibilidades para o presidente, e 10 possibilidades para o
> vice-presidente, dentre os membros do Partido X.
> Por serem opções alternativas, pelo princípio aditivo, o número de possibilidades no total é:
> 60 + 60 = 120

### Q16 · #62120135 · FGV Consultor Legislativo - Especialidade: Assessoramento em Orçamentos (ALE-RO) 2018 · sem resposta

*Assembleia Legislativa do Estado de Rondônia* · p. 37

Manoel possui tintas de 5 cores diferentes e deve pintar a bandeira abaixo de forma que:
• cada região será pintada com uma única cor.
• duas regiões vizinhas não podem ter a mesma cor.
O número de maneiras diferentes que Manoel pode pintar essa bandeira é

- **A)** 120.
- **B)** 180.
- **C)** 240.
- **D)** 360.
- **E)** 720. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Vamos representar as regiões da bandeira por números para facilitar a referência.
>
> É importante que a ordem da escolha das cores importa.
> Para a primeira região, Manuel pode escolher qualquer das 5 cores: 5 possibilidades;
> Para a segunda região, Manuel pode escolher qualquer cor, exceto a cor escolhida para a 1ª região (pois são regiões
> vizinhas): 4 possibilidades;
> Para a terceira região, Manuel pode escolher qualquer cor, exceto as cores escolhidas para a 1ª e 2ª regiões (pois são
> todas vizinhas): 3 possibilidades;
> Para a quarta região, Manuel pode escolher qualquer cor, exceto as cores escolhidas para a 1ª e 3ª regiões (pois as três
> regiões são vizinhas): 3 possibilidades;
> Para a quinta região, Manuel pode escolher qualquer cor, exceto a cor escolhida para a 4ª região: 4 possibilidades.
> Pelo princípio multiplicativo, o número de possibilidades de pintar todas as regiões é:
> 5 x 4 x 3 x 3 x 4 = 720

### Q17 · #2102310736 · FGV Especialidade em Direito (Pref Salvador/BA) 2017 · sem resposta

*Prefeitura de Salvador (BA)* · p. 38

Cinco pessoas de diferentes alturas devem ocupar as cinco cadeiras abaixo para uma fotografia.
O fotógrafo pediu que nem o mais baixo nem o mais alto ocupassem as cadeiras das extremidades. Respeitando essa
condição, o número de maneiras como as pessoas podem se posicionar para a fotografia é:

- **A)** 12.
- **B)** 18.
- **C)** 24.
- **D)** 36. ✅
- **E)** 72.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Sabendo que, de 5 pessoas, nem o mais baixo nem o mais alto podem se sentar nos extremos, há apenas 3
> possibilidades uma das extremidades (por exemplo, a da esquerda) e 2 possibilidades para a outra:
> Selecionados as 2 pessoas dos extremos, restarão 3 pessoas para a primeira das três posições centrais, 2 para a
> segunda e 1 para a última:
> 3
> ​ ​ ​
> 2
> ​
>
> Pelo princípio multiplicativo, o número de maneiras de sentar as 5 pessoas nessas condições é:
> 3 x 3 x 2 x 1 x 2 = 36
> 23.2 Fatorial de um Número Natural
> Para resolvermos diversas questões de análise combinatória, utilizamos o chamado fatorial.
> O fatorial de um número natural (0, 1, 2, 3, ...) é representado como:
> Por exemplo:
> 2! = 2 x 1 = 2
> 3! = 3 x 2 x 1 = 6
> 4! = 4 x 3 x 2 x 1 = 24
> 5! = 5 x 4 x 3 x 2 x 1 = 120
> 6! = 6 x 5 x 4 x 3 x 2 x 1 = 720
> Note que podemos escrever o fatorial de um número natural em função do fatorial de qualquer
> outro número natural menor, por exemplo:
> 3
> 3
> 2
> 1
> 2
> ​
> Fatorial de um número natural
> n!
> ​
> O fatorial representa o produto de todos os números inteiros positivos
> menores ou iguais àquele número, conforme indicado a seguir:
> n! = n× n −1 ×
> (
> )
> n −2 × … × 2 × 1
> (
> )
> ​
>
> Esse tipo de mudança facilita o cálculo das divisões entre fatoriais (muito comuns em
> combinatória):
> ​ =
> 3!
> 6!
> =
> 3!
> 6 × 5 × 4 × 3!
> ​ =
> 3!
> 6 × 5 × 4 × 3!
> 6 × 5 × 4 = 120
> ​ =
> 7!
> 10!
> =
> 7!
> 10 × 9 × 8 × 7!
> ​ =
> 7!
> 10 × 9 × 8 × 7!
> 10 × 9 × 8 = 720
> ​ =
> 13!
> 15!
> ​ =
> 13!
> 15 × 14 × 13!
> ​ =
> 13!
> 15 × 14 × 13!
> 15 × 14 = 210
>
> Agora, vejamos dois casos especiais do fatorial. O fatorial de 1 pode ser entendido pela própria
> definição de fatorial. Como não há número inteiro positivo menor do que 1, apenas igual, então
> esse será o único fator:
> 1! = 1
> O segundo caso especial é 0! Você pode considerar que o seguinte resultado é uma
> convenção:
> 0! = 1
> ​
> Nesses casos, aplicamos o fatorial antes de efetuar a divisão. Quando
> for necessário realizar a divisão antes, utilizaremos o parêntesis. Por
> exemplo:
> ​
> Em
> , calculamos os fatoriais antes:
> ; já em
> , efetuamos a divisão entre parêntesis,
> antes do fatorial:
> ​
> Analogamente, em um produto, temos:
> !
> Em
> , calculamos o fatorial de 4 antes da multiplicação:
> ​
> Em
> !, multiplicamos os fatores, antes de aplicar o fatorial:
> ​
> O mesmo vale para as demais operações:
> !
> Pois
> ; e
> .
> !
> Pois
> ; e
> .
> ​ =
> 3!
> 6! 
> ​ !
> (3
> 6)
> ​
> 3!
> 6!
> ​ =
> 3!
> 6!
> ​ =
> 3!
> 6 × 5 × 4 × 3!
> 6 ×
> 5 × 4 = 120
> ​ !
> (3
> 6)
> ​ ! =
> (3
> 6)
> 2! = 2 × 1 = 2
> 2 × 4! =(2 × 4)
> 2 × 4!
> 2 × 4! = 2 × 4 × 3 × 2 × 1 = 48
> (2 × 4)
> […]

### Q18 · #316665752 · FGV Fiscal de Serviços Municipais (Pref Salvador/BA) 2019 · sem resposta

*Prefeitura de Salvador (BA)* · p. 46

Trocando-se a ordem das letras da sigla PMS de todas as maneiras possíveis, obtêm-se os anagramas dessa sigla. O número
desses anagramas é

- **A)** 16.
- **B)** 12.
- **C)** 9.
- **D)** 8
- **E)** 6. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> ​
> Portanto, a permutação simples de n elementos distintos, que
> representamos
> como
> ,
> que
> corresponde
> ao
> número
> de
> possibilidades de ordenar n elementos distintos, é:
> P
> ​n
> P
> ​= n!
> n
> ​
>
> Considerando que todas as 3 letras de PMS são distintas, o número de anagramas, ou seja, de formas de se reordenar
> essas letras é a permutação de 3 elementos:
> P = 3! = 3 x 2 x 1 = 6

### Q19 · #4001947347 · FGV Auditor Substituto de Conselheiro (TCE RR) 2025 · sem resposta

*Tribunal de Contas do Estado de Roraima* · p. 65

Considere as 5 letras da sigla TCERR.

O número de maneiras distintas de escrever essas 5 letras em sequência de modo que as duas letras R não fiquem juntas é

- **A)** 60.
- **B)** 48.
- **C)** 36. ✅
- **D)** 24.
- **E)** 12.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Para calcular o número de maneiras de ordenar as 5 letras TCERR, de modo que os dois R´s não fiquem juntos, vamos
> calcular o número total de maneiras de ordenar as 5 letras e subtrair o número de maneiras de maneiras que não
> atendem à restrição.
> O número de maneiras de ordenar as 5 letras, sabendo que 2 delas são repetidas, corresponde à permutação de 5
> elementos, com repetição de 2:
> Gabarito: ERRADO.
> Questões Comentadas – FGV
> Permutação
>
> Agora, precisamos calcular o número de maneiras de ordenar as letras, de modo que os dois R´s fiquem juntos. Para
> isso, devemos considerar os dois R´s como um único elemento e permutar os 4 elementos (T. C. E, RR):
> E o número de possibilidades que atendem à restrição é a diferença:

### Q20 · #4001987084 · FGV Técnico Administrativo (TCE RR) 2025 · sem resposta

*Tribunal de Contas do Estado de Roraima* · p. 66

Os meninos Bruno e Luís, e as meninas Olívia e Ana formam uma fila na seguinte ordem: Bruno, Olívia, Luís, Ana.
Uma nova fila deverá ser formada de forma que nenhum dos dois meninos ocupe o lugar em que estava antes.
O número de novas filas possíveis é

- **A)** 10.
- **B)** 12.
- **C)** 14. ✅
- **D)** 16.
- **E)** 18.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Para calcular o número de maneiras de ordenar as 4 pessoas, de modo que os 2 meninos não ocupem o mesmo lugar
> de antes, vamos calcular o número total de maneiras de ordenar as 4 pessoas e subtrair o número de maneiras de
> maneiras que não atendem à restrição.
> P
> ​ =
> 5
> 2
> ​ =
> 2!
> 5!
> ​ =
> 2!
> 5 × 4 × 3 × 2!
> 5 × 4 × 3 = 60
> P
> ​ =
> 4
> 4! = 4 × 3 × 2 × 1 = 24
> n = 60 −24 = 36
>
> Para ordenar a 4 pessoas, sem qualquer restrição, temos a permutação de 4 elementos:
> Agora, vamos calcular o número de maneiras de ordenar os 4 elementos, de modo que Bruno fique na mesma posição.
> Para isso, temos uma permutação das outras 3 pessoas:
> Similarmente, o número de maneiras de ordenar os 4 elementos, de modo que Luís fique na mesma posição,
> corresponde a uma permutação dos outros 3 elementos:
> Agora, devemos pensar na interseção entre esses cenários, para que ela não seja contada em duplicidade. O número
> de maneiras de ordenar os 4 elementos, de modo que Bruno E Luís fiquem na mesma posição, corresponde a uma
> permutação dos outros 2 elementos:
> Portanto, o número de casos que não atendem à restrição é:
> E o número de maneiras de ordenar os 4 elementos, atendendo à restrição, é a diferença:

### Q21 · #4001080004 · FGV Auxiliar do Ministério Público (MP SC) 2022 · sem resposta

*Ministério Público do Estado de Santa Catarina* · p. 67

Quatro casais foram ao cinema e vão sentar em 8 cadeiras consecutivas em uma mesma fileira.
O número de maneiras distintas de os 4 casais se sentarem nas 8 cadeiras, de modo que cada mulher se sente ao lado de seu
marido, é:

- **A)** 24
- **B)** 96
- **C)** 256
- **D)** 384 ✅
- **E)** 576

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Inicialmente, vamos imaginar que cada um dos 4 casais são elementos únicos. Assim, temos 4 elementos para serem
> permutados:
> P
> ​ =
> 4
> 4! = 4 × 3 × 2 × 1 = 24
> P
> ​ =
> 3
> 3! = 3 × 2 × 1 = 6
> P
> ​ =
> 3
> 3! = 3 × 2 × 1 = 6
> P
> ​ =
> 2
> 2! = 2
> n
> ​ =
> n o
> a~
> 6 + 6 −2 = 10
> n = 24 −10 = 14
>
> Considerando que há 2 maneiras de casal se organizar (mulher à direta e homem à esquerda ou o contrário),
> precisamos multiplicar esse resultado pelo número de maneiras de cada um dos 4 casais se organizar entre si:

### Q22 · #4001217572 · FGV Cerimonialista Legislativo (CM Taubaté/SP) 2022 · sem resposta

*Câmara Municipal de Taubaté (SP)* · p. 68

Três meninos e duas meninas vão posar para uma fotografia e o fotógrafo sugere que eles fiquem em fila, em qualquer
ordem, mas de modo que fique um menino em cada extremidade da fila.
O número de maneiras diferentes que eles as 5 crianças podem posar para a fotografia é

- **A)** 6
- **B)** 12
- **C)** 24
- **D)** 36 ✅
- **E)** 48

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> A questão pede o número de maneiras de organizar 5 crianças em uma fila, sendo 3 meninos e 2 meninas, de modo
> que as extremidades sejam ocupadas por meninos.
> Assim, temos 3 possibilidades para a 1ª posição e 2 possibilidades para a última posição:
> Para organizar as outras 3 crianças nas três posições restantes, calculamos a permutação de 3 elementos:
> Pelo princípio multiplicativo, o número de maneiras de reordenar todas as 5 crianças é o produto:

### Q25 · #4001093997 · FGV Técnico Judiciário - Informática (TJ TO) 2022 · sem resposta

*Tribunal de Justiça do Estado do Tocantins* · p. 70

Considere as 4 letras da sigla TJTO.
O número de maneiras de escrever essas 4 letras em sequência, de modo que as 2 letras T não fiquem juntas, é:

- **A)** 24;
- **B)** 12;
- **C)** 8;
- **D)** 6; ✅
- **E)** 4.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> P
> ​ =
> 4
> 4! = 4 × 3 × 2 × 1 = 24
> P
> ​ =
> 3
> 3! = 3 × 2 × 1 = 6
> P
> ​ =
> 4
> 4! = 4 × 3 × 2 × 1 = 24
> n = 24 × 6 × 24 = 3456
>
> Para encontrar o número de maneiras de escrever "TJTO", de modo que as duas letras T não fiquem juntas, vamos
> calcular o número total de anagramas da sigla, sem restrição, e subtrair o número de anagramas com dois T´s juntos.
> A sigla "TJTO" apresenta 4 letras ao total, com repetição de 2 T´s. Assim, o número total de anagramas corresponde a
> uma permutação de 4 elementos com repetição de 2:
> Para calcular o número de anagramas com os 2 T´s juntos, devemos tratá-lo como elemento único. Nessa situação,
> teremos uma permutação de 3 elementos (as 2 letras e o elemento com os 2 S´s), todos diferentes:
> A diferença corresponde ao número de anagramas desejado:

### Q26 · #4001080258 · FGV Analista de Dados e Pesquisas (MP SC) 2022 · sem resposta

*Ministério Público do Estado de Santa Catarina* · p. 71

O número de anagramas da palavra ASSADO que não têm as 2 letras S juntas é:
OBS.: Anagramas de uma palavra são as permutações das letras dessa palavra.

- **A)** 720
- **B)** 360
- **C)** 120 ✅
- **D)** 84
- **E)** 72

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Para calcular o número de anagramas de "ASSADO", em que as duas letras S não aparecem juntas, devemos calcular o
> número total de anagramas da palavra, sem restrição, e subtrair o número de anagramas com dois S´s juntos.
> A palavra "ASSADO" apresenta 6 letras ao total, com repetição de 2 A´s e 2 S´s. Assim, o número total de anagramas
> corresponde a uma permutação de 6 elementos com repetição de 2 e de 2:
> Para calcular o número de anagramas com os 2 S´s juntos, devemos tratá-lo como elemento único. Nessa situação,
> teremos uma permutação de 5 elementos (as 4 letras e o elemento com os 2 S´s), com repetição de 2 A´s:
> A diferença corresponde ao número de anagramas desejado:
> P
> ​ =
> 4
> 2
> ​ =
> 2!
> 4!
> ​ =
> 2!
> 4 × 3 × 2!
> 4 × 3 = 12
> P
> ​ =
> 3
> 3! = 3 × 2 × 1 = 6
> n = 12 −6 = 6
> P
> ​ =
> 6
> 2,2
> ​ =
> 2!2!
> 6!
> ​ =
> 2 × 2
> 6 × 5 × 4 × 3 × 2
> 6 × 5 × 3 × 2 = 180
> P
> ​ =
> 52
> ​ =
> 2!
> 5!
> ​ =
> 2
> 5 × 4 × 3 × 2
> 5 × 4 × 3 = 60

### Q27 · #4001037524 · FGV Especialistas em Saúde - Analista de Banco de Dados (Pref Manaus/AM) 2021 · sem resposta

*Prefeitura de Manaus (AM)* · p. 72

O número de maneiras diferentes de se escrever as 5 letras da sigla SEMSA sem que as vogais fiquem juntas é igual a

- **A)** 60.
- **B)** 48.
- **C)** 36. ✅
- **D)** 24.
- **E)** 12.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Similarmente ao que fizemos na questão anterior, devemos calcular o número de anagramas de "SEMSA", em que as
> duas vogais não estão juntas. Para isso, vamos calcular o número total de anagramas, e subtrair o número de
> anagramas que não atendem à restrição.
> A palavra "SEMSA" apresenta 5 letras ao total, com repetição de 2 S´s, o que corresponde à permutação de 5
> elementos, com repetição de 2:
> Para calcular o número de anagramas com as duas vogais juntas, vamos primeiro tratá-las como elemento único.
> Nessa situação, teremos uma permutação de 4 elementos (as 3 letras e o elemento com as duas vogais), com repetição
> de 2 S´s:
> Para cada uma das maneiras de ordenar os 4 elementos, é possível trocar a ordem das vogais de 2 maneiras (primeiro
> A e depois E ou primeiro E e depois A). Assim, o número de anagramas com as 2 vogais juntas, em qualquer ordem, é
> o dobro do resultado que calculamos:
> A diferença corresponde ao número de anagramas desejado:
> 2022
> FGV
> Senado Federal
> n = 180 −60 = 120
> P
> ​ =
> 52
> ​ =
> 2!
> 5!
> ​ =
> 2"
> 5 × 4 × 3 × 2!
> 5 × 4 × 3 = 60
> P
> ​ =
> 4
> 2
> ​ =
> 2!
> 4!
> ​ =
> 2
> 4 × 3 × 2
> 4 × 3 = 12
> 2 × 12 = 24
> n = 60 −24 = 36

### Q28 · #4000971519 · FGV Consultor do Tesouro Estadual - Ciências Econômicas (SEFAZ ES) 2021 · sem resposta

*Secretaria de Estado da Fazenda do Espírito Santo* · p. 74

Dois casais irão se sentar em 4 cadeiras consecutivas de uma fila de um cinema.
O número de maneiras de eles sentarem nas 4 cadeiras, de modo que cada casal se sente junto, é igual a

- **A)** 4.
- **B)** 6.
- **C)** 8. ✅
- **D)** 12.
- **E)** 16.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Inicialmente, vamos imaginar que os 2 casais são um elemento único. Assim, temos 2 elementos para serem
> permutados:
> Agora, vamos organizar os casais. Primeiro, permutamos as pessoas do primeiro casal:
> Em seguida, permutamos as pessoas do segundo casal:
> Pelo princípio multiplicativo, o número de possibilidades de organizar os casais é: 2 x 2 x 2 = 8.

### Q29 · #4001039783 · FGV Assistente Administrativo da Fazenda Estadual (SEFAZ AM) 2022 · sem resposta

*Secretaria de Estado da Fazenda do Amazonas* · p. 74

Um grupo formado por 2 homens e 3 mulheres formará uma fila. Essa fila deverá começar por um homem ou terminar por
um homem.
O número de filas distintas possíveis é:

- **A)** 36.
- **B)** 48.
- **C)** 84. ✅
- **D)** 96.
- **E)** 120.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> A questão pede o número de possibilidades de ordenar 2 homens e 3 mulheres em uma fila começando por um
> homem OU terminando por um homem.
> Para começar com um homem, há 2 possibilidades para escolher o homem inicial. Em relação às demais posições,
> temos uma permutação de 4 pessoas:
> Pelo princípio multiplicativo, o número de maneiras de organizar a fila começando por um homem é:
> 2 x 24 = 48
> Similarmente, em relação às filas que terminam com um homem, há 2 possibilidades para escolher o homem final,
> enquanto as outras 4 pessoas devem ser permutadas entre as demais posições. Sabendo que a permutação de 4
> elementos é igual a 24, o número de maneiras de organizar a fila terminando por um homem é, pelo princípio
> multiplicativo:
> 2 x 24 = 48
> Agora, devemos subtrair os casos em comum, contados em dobro, quais sejam, as filas que se iniciam e terminam por
> homens. Há 2 possibilidades de organizar os 2 homens nessas 2 posições (inicial e final). Ademais, temos uma
> permutação das 3 mulheres nas posições intermediárias:
> Pelo princípio multiplicativo, o número de filas que se iniciam e terminam por homens é:
> 2 x 6 = 12
> Logo, o número de maneiras de organizar uma fila que se inicia OU termina por um homem é:
> 48 + 48 - 12 = 84

### Q31 · #4000999994 · FGV Técnico Federal de Finanças e Controle (CGU) 2021 · sem resposta

*Controladoria-Geral da União* · p. 76

O número de anagramas da palavra CONCURSO que começam por C ou terminam por O é:

- **A)** 1.260;
- **B)** 1.440;
- **C)** 4.320; ✅
- **D)** 5.040;
- **E)** 10.080.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> P
> ​ =
> 5
> 5! = 5 × 4 × 3 × 2 × 1 = 120
> P
> ​ =
> 4
> 4! = 4 × 3 × 2 × 1 = 24
>
> A questão pede o número de anagramas de CONCURSO, que começam com C OU terminam por O.
> Os anagramas que começam com C correspondem à permutação das letras ONCURSO nas demais posições. Logo,
> temos uma permutação de 7 elementos, com repetição 2 O's:
> E os anagramas que terminam por O correspondem à permutação das letras CONCURS nas demais posições. Logo,
> temos uma permutação de 7 elementos, com repetição de 2 C´s:
> Agora, precisamos subtrair os casos contados em dobro, quais sejam os casos que começam com C e terminam com
> O.
> Nessa situação, temos a permutação das letras ONCURS nas demais posições. Assim, temos a permutação de 6
> elementos, sem repetição:
> Portanto, o número de anagramas que começam com C ou terminam por O é:
> 2520 + 2520 - 720 = 4.320

### Q32 · #4000918085 · FGV Analista em Tecnologia da Informação - Desenvolvimento de Sistemas (BANESTES) 2021 · sem resposta

*Banco do Estado do Espírito Santo* · p. 77

Considere a sequência dos 120 anagramas da palavra BANCO escritos em ordem alfabética.
O anagrama CANBO ocupa a posição de número:

- **A)** 50;
- **B)** 51; ✅
- **C)** 52;
- **D)** 53;
- **E)** 54.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Os anagramas que começam com C são depois de todos os anagramas que começam com A e com B. O número de
> anagramas que começam com A é igual à permutação das outras 4 letras:
> E o número de anagramas que começam com B também é igual a 24. Ou seja, há 48 anagramas que começam com A
> ou B e o primeiro anagrama que começa com a letra C ocupa a posição 49. Assim, os primeiros anagramas que
> P
> ​ =
> 7
> 2
> ​ =
> 2!
> 7!
> ​ =
> 2!
> 7 × 6 × 5 × 4 × 3 × 2!
> 7 × 6 × 5 × 4 × 3 = 2520
> P
> ​ =
> 72
> ​ =
> 2!
> 7!
> ​ =
> 2!
> 7 × 6 × 5 × 4 × 3 × 2!
> 7 × 6 × 5 × 4 × 3 = 2520
> P
> ​ =
> 6
> 6! = 6 × 5 × 4 × 3 × 2 × 1 = 720
> P
> ​ =
> 4
> 4! = 4 × 3 × 2 × 1 = 24
>
> começam com C e as posições correspondentes são:
> 49) CABNO
> 50) CABON
> 51) CANBO
> Logo, o anagrama CANBO ocupa a posição 51.

### Q33 · #4000740695 · FGV Oficial (PM SP) 2020 · sem resposta

*Polícia Militar do Estado de São Paulo* · p. 78

Considere todos os anagramas da palavra BRASIL.
O número de anagramas que não têm as vogais juntas é

- **A)** 720.
- **B)** 600.
- **C)** 480. ✅
- **D)** 240.
- **E)** 120.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Essa questão pede os anagramas de BRASIL que não apresentam as vogais (A e I) juntas. Para fazermos esse cálculo,
> devemos obter o número total de possibilidades e subtrair os casos em que as vogais estão juntas. O número total de
> anagramas de BRASIL corresponde à permutação de 6 elementos:
> Em relação aos anagramas em que as vogais ficam juntas, vamos primeiro considerá-las como elemento único. Assim,
> temos a permutação de 5 elementos (B, R, S, L e A-I):
> Para cada uma dessas possibilidades, podemos reorganizar as vogais de 2 maneiras (A-I e I-A). Pelo princípio
> multiplicativo, o número de anagramas em que as vogais ficam juntas em qualquer ordem é:
> 120 x 2 = 240
> E o número de anagramas em que as vogais não estão juntas é a diferença:
> 720 - 240 = 480
> P
> ​ =
> 6
> 6! = 6 × 5 × 4 × 3 × 2 × 1 = 720
> P
> ​ =
> 5
> 5! = 5 × 4 × 3 × 2 × 1 = 120

### Q34 · #257564684 · FGV Monitor de Educação Especial (Pref Angra dos Reis/RJ) 2019 · sem resposta

*Prefeitura de Angra dos Reis (RJ)* · p. 79

O número de filas que pode ser formado com três pessoas, X, Y e Z, é

- **A)** 2.
- **B)** 3.
- **C)** 4.
- **D)** 5.
- **E)** 6. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> O número de filas que podem ser formadas com 3 pessoas corresponde à permutação de 3 elementos:
> 23.4 Outros Tipos de Permutação
> Nesta seção, veremos tipos de permutação mais complexos e menos frequentes nas provas de
> concursos, quais sejam, a permutação com elementos ordenados e a permutação caótica (ou
> desarranjo).
> Na permutação com elementos ordenados, determinados elementos devem seguir uma ordem
> definida, não podendo ser permutados livremente.
> Vamos considerar o exemplo do grupo de estudo dos 3 alunos Ana, Beto e Caio. De quantas
> maneiras, podemos ordená-los, de acordo com as suas notas (sem empates), sabendo que a
> nota da Ana foi maior do que a nota do Beto?
> Para responder, vamos primeiro relacionar todas as possibilidades, ignorando essa restrição
> (sabemos que são P = 3! = 6 possibilidades):
> P
> ​ =
> 3
> 3! = 3 × 2 × 1 = 6
> 
> Para assistir ao vídeo correspondente, acesse o LDI.
> Outros Tipos de Permutação
> Permutação com Elementos Ordenados
> ​3
>
> i) Ana, Beto, Caio ii) Ana, Caio, Beto iii) Beto, Ana, Caio
> iv) Beto, Caio, Ana v) Caio, Ana, Beto vi) Caio, Beto, Ana
> Agora vamos eliminar as possibilidades em que Beto está à frente de Ana (ordem incorreta):
> i) Ana, Beto, Caio ii) Ana, Caio, Beto iii) Beto, Ana, Caio
> iv) Beto, Caio, Ana v) Caio, Ana, Beto vi) Caio, Beto, Ana
> Claramente, há uma redução das ordenações possíveis, em relação à permutação simples. Mas
> por quê?
> Na permutação simples, se mantivermos constantes as posições dos demais elementos, haverá
> sempre uma opção em que Ana fica à frente de Beto e outra em que Beto ficará à frente de
> Ana. Entretanto, apenas uma dessas opções atende à restrição de ordenação.
> Por esse motivo, precisamos dividir o resultado pelo número de vezes em que os elementos
> ordenados trocam de posição.
> Já sabemos como fazer isso! Dividindo a permutação simples pela permutação dos elementos
> ordenados!
> Nesse exemplo, dividimos P por P :
> Esta fórmula é igual à da permutação com repetição!
> ​3
> ​2
> ​ =
> P
> ​2
> P
> ​3
> ​ =
> 2!
> 3!
> ​ =
> 2!
> 3 × 2!
> 3
> ​
> De maneira geral, havendo
>  elementos, dos quais
>  elementos
> devem respeitar uma ordem específica, o número de possibilidades
> de ordená-los é:
> n
> k
> ​ =
> P
> ​k
> P
> ​n
> ​
> k!
> n!
> ​
>
> Em geral, havendo
>  elementos que devam seguir uma ordem e outros
>  elementos que
> devam seguir outra ordem, dividimos a permutação dos
>  elementos pela permutação de
>  e
> de
>  (o que também é similar à permutação com repetição):
> Por exemplo, vamos supor a palavra ORDEM. O número de anagramas que podem ser
> […]

### Q35 · #4000899041 · FGV Advogado do CREAS (Pref Paulínia/SP) 2021 · sem resposta

*Prefeitura de Paulínia (SP)* · p. 105

Eva tem 9 maçãs indistinguíveis e deseja distribuí-las a 3 amigos de forma que cada um deles fique com, ao menos, 2 maçãs.
O número de maneiras distintas de Eva distribuir as maçãs é

- **A)** 12
- **B)** 10 ✅
- **C)** 9
- **D)** 8
- **E)** 6

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Essa questão trabalha com combinação completa, em que precisamos distribuir 9 maçãs para 3 amigos. Primeiro,
> distribuímos as maçãs obrigatórias, quais sejam, 2 para cada amigo. Após a distribuição das 6 maçãs, restarão 3 a
> serem distribuídas livremente.
> A figura a seguir ilustra uma forma de distribuir as 3 maçãs:
> A combinação completa, entre
>  amigos e
>  objetos, pode ser vista como a permutação dos 3 objetos e das
> 2 barras que separam os amigos, que corresponde a permutação de 5 elementos no total, com repetição de 3 e de 2
> elementos:
> Número de Soluções Inteiras de Equações
> Os problemas de combinação completa, que acabamos de ver, podem ser analisados de outra
> perspectiva.
> Vamos considerar o mesmo exemplo da compra de 3 potes de sorvete, dentre 5 marcas
> distintas.
> Podemos representá-lo por uma equação, em que
>  representa a quantidade de potes de
> sorvete adquiridos da marca A;
>  representa a quantidade de potes de sorvete da marca B;
> , a quantidade de potes da marca C;
> , a quantidade de potes da marca D; e
>  a
> quantidade de potes da marca E.
> Sabendo que o total de potes de sorvete adquiridos é igual a 3, então a soma dos potes
> adquiridos de todas as marcas é igual a 3:
> Como os valores de
>  representam as quantidades de potes adquiridos de cada uma das 5
> marcas, de modo que o total de potes seja igual a 3, o número de maneiras de escolher os 3
> potes de sorvete corresponde ao número de maneiras de encontrar os valores de
>  que
> resolvem essa equação.
> Ou seja, o problema de combinação completa, que vimos antes, corresponde ao número de
> soluções possíveis para essa equação.
> n = 3
> p = 3
> CR
> ​ =
> 3
> 3
> P
> ​ =
> 5
> 3,2
> ​ =
> 3! × 2!
> 5!
> ​ =
> 3! × 2
> 5 × 4 × 3!
> 5 × 2 = 10
> x
> ​
> A
> x
> ​
> B
> x
> ​
> C
> xD
> x
> ​,
> E
> x
> ​ +
> A
> x
> ​ +
> B
> x
> ​ +
> C
> x
> ​ +
> D
> x
> ​ =
> E
> 3
> x
> x
>
> Afinal, podemos representar os diferentes
>  por espaços entre os símbolos de e os valores que
> eles assumem por , de forma que o total seja igual a 3. Um exemplo dessa representação é:
> Aqui, temos
> ,
> ,
> . Outra opção seria:
> Nesse exemplo, temos
>
>
>  e
> Ou seja, o número de maneiras de encontrar os possíveis valores de
> , isto é, o número de
> soluções possíveis para a equação, corresponde a uma permutação de p = 3 com n – 1 = 4
> símbolos de
> Em outras palavras, a combinação completa
>  também indica o número de soluções
> possíveis para a equação
> .
> x
> ​i
> x
> ​ =
> A
> 1 x
> ​ =
> B
> 2 x
> ​ =
> C
> 0,   x
> ​ =
> D
> 0,   x
> ​ =
> E
> 0
> x
> ​ =
> A
> 0, x
> ​ =
> B
> 0, x
> ​ =
> C
> 0,   x
> ​ =
> D
> 0
> x
> ​ =
> E
> 3.
> x
> CR
> ​ =
> 5
> 3
> P
> ​ =
> 7
> 4,3
> ​
> 4! × 3!
> 7!
> CR
> ​5
> 3
> x +
> A
> x
> ​ +
> B
> x
> ​ +
> C
> x
> ​ +
> D
> […]

### Q38 · #4000943032 · FGV Agente de Polícia Científica (PC RJ) 2021 · sem resposta

*Polícia Civil do Estado do Rio de Janeiro* · p. 112

Do grupo dos 6 novos policiais de uma delegacia, 2 deles serão escolhidos para um treinamento especial.
O número de pares diferentes de policiais que podem ser enviados para o treinamento especial é:

- **A)** 10;
- **B)** 12;
- **C)** 15; ✅
- **D)** 16;
- **E)** 18.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> n(A, B) = 5 × 2 = 10
> n(C, D) = A
> ​ =
> 4,2
> ​ =
> (4 −2)!
> 4!
> ​ =
> 2!
> 4 × 3 × 2!
> 12
> n(A, B, C, D) = 10 × 12 = 120
>
> Para calcular o número de maneiras de escolher 2 policiais, dentre 6, sem que a ordem importe, uma vez que os
> escolhidos terão o mesmo destino, utilizamos a combinação:

### Q39 · #4001340108 · FGV Assistente em Administração 40h (Pref Manaus/AM) 2022 · sem resposta

*Prefeitura de Manaus (AM)* · p. 113

Um conjunto é formado por peças de mesma forma e tamanho da que está abaixo. Cada peça tem bolinhas nos vértices e
uma no interior.
As peças do conjunto são todas diferentes entre si, pois em cada uma, duas bolinhas são pretas e as demais brancas, como
mostra o exemplo a seguir.
O número máximo de peças desse conjunto é

- **A)** 8.
- **B)** 9.
- **C)** 10. ✅
- **D)** 16.
- **E)** 20.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> As peças se diferenciam pela localização das duas bolinhas pretas, sendo as outras três bolinhas brancas. Assim, o
> número de peças corresponde ao número de maneiras de selecionar 2 bolinhas, dentre as 5, para serem pretas, uma
> vez que as demais serão necessariamente brancas.
> Considerando que a ordem dessa escolha não importa, temos a combinação de 2 elementos, dentre 5:

### Q42 · #4000991481 · FGV Assistente Operacional (SSP AM) 2022 · sem resposta

*Secretaria de Segurança Pública do Estado do Amazonas* · p. 116

Para o novo cartão de crédito, Renato precisa cadastrar uma senha de 4 dígitos de 0 a 9. Como nasceu em 1998 decidiu que
sua senha terá dois “noves” em qualquer posição, mais dois dígitos diferentes de 9 e diferentes entre si. Por exemplo, 0959 e
2399 são senhas que Renato pode escolher.
O número total de senhas que Renato poderá escolher

- **A)** é menor que 300.
- **B)** está entre 300 e 350.
- **C)** está entre 351 e 400.
- **D)** está entre 401 e 450. ✅
- **E)** é maior que 451.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> C
> ​ =
> 4,2
> ​ =
> (4 −2)! × 2!
> 4!
> ​ =
> 2! × 2!
> 4 × 3 × 2!
> ​ =
> 2
> 4 × 3
> 6
>
> GABARITO: LETRA D.
> Para encontrar o número de possibilidades de senha nessa situação, vamos primeiro escolher os 2 dígitos diferentes de
> 9 que farão parte da senha, dentre os 9 algarismos disponíveis (de 0 a 8). Como neste primeiro momento estamos
> apenas selecionando os números, temos a combinação de 2 elementos, dentre 9:
> Agora, vamos organizar os números selecionados. Temos 4 números, sendo 2 deles iguais. Logo, temos a permutação
> de 4 elementos com 2 repetições:
> Pelo princípio multiplicativo, o número de possibilidades de formar a senha é:
> 36 x 12 = 432

### Q43 · #4000988193 · FGV 2º Tenente Bombeiro Militar (CBM AM) 2021 · sem resposta

*Corpo de Bombeiros Militar do Estado do Amazonas* · p. 117

A senha bancária de João possui quatro dígitos. Ele esqueceu a senha, mas lembra-se que ela possui dois dígitos iguais e
ímpares e mais dois dígitos pares e diferentes entre si.
Lembrando que 0 (zero) é par, o número de senhas diferentes que cumprem essas condições é

- **A)** 540.
- **B)** 600. ✅
- **C)** 720.
- **D)** 960.
- **E)** 1200.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Para encontrar o número de senhas com 2 algarismos ímpares iguais e 2 algarismos pares diferentes, devemos primeiro
> selecionar os números utilizados. Como há 5 algarismos ímpares, há 5 possibilidades para a escolha do número ímpar
> que estará repetido na senha.
> Em relação aos números pares, há 5 possibilidades, das quais 2 serão selecionadas para a senha. Como neste primeiro
> momento estamos apenas selecionando os números, temos a combinação de 2 elementos, dentre 5:
> C
> ​ =
> 9,2
> ​ =
> (9 −2)! × 2!
> 9!
> ​ =
> 7! × 2!
> 9 × 8 × 7!
> ​ =
> 2
> 9 × 8
> 36
> P
> ​ =
> 42
> ​ =
> 2!
> 4!
> ​ =
> 2!
> 4 × 3 × 2!
> 4 × 3 = 12
> C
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
>
> Agora, vamos organizar os números selecionados. Para isso, temos 4 números, sendo 2 deles iguais. Logo, temos a
> permutação de 4 elementos com 2 repetições:
> Pelo princípio multiplicativo, o número de possibilidades de formar a senha é:
> 5 x 10 x 12 = 600

### Q44 · #4001067255 · FGV Analista Judiciário - Área Apoio Especializado - Estatística (TJDFT) 2022 · sem resposta

*Tribunal de Justiça do Distrito Federal e dos Territórios* · p. 118

Um restaurante oferece 7 sabores de pizza, sendo que cada pizza só pode ter 1 sabor, isto é, o restaurante não permite a
mistura de sabores dentro da mesma pizza.
Um grupo de amigos pretende pedir 4 pizzas.
O número possível de escolhas é:

- **A)** 35;
- **B)** 40;
- **C)** 55;
- **D)** 105;
- **E)** 210. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Precisamos encontrar o número de maneiras de os amigos pedirem 4 pizzas, havendo um total de 7 sabores
> disponíveis, considerando que as pizzas podem ser do mesmo sabor ou de sabores distintos. Assim, temos uma
> combinação completa com
>  tipos diferentes e
>  objetos iguais ou diferentes.
> Para resolver essa questão, podemos imaginar que os 7 sabores de pizza correspondem a seções espaçadas por barras
> e que as 4 pizzas são representadas por círculos. Nessa situação, a ordem das barras e das pizzas corresponde às
> possibilidades de escolha dos sabores.
> A seguir, representamos a escolha de três pizzas do sabor 1 e uma pizza do sabor 4.
> Assim, o número de maneiras de escolher os sabores de 4 pizzas, havendo um total de 7 sabores, pode ser
> interpretada como uma permutação das 6 barras e dos 4 círculos, ou seja, uma permutação de 10 elementos, com
> repetição de 6 e de 4:
> P
> ​ =
> 4
> 2
> ​ =
> 2!
> 4!
> ​ =
> 2!
> 4 × 3 × 2!
> 4 × 3 = 12
> n = 7
> k = 4

### Q45 · #4001372401 · FGV Técnico de Enfermagem (FUNSAÚDE CE) 2021 · sem resposta

*Fundação Regional de Saúde do Estado do Ceará (CE)* · p. 119

Em um setor de uma empresa trabalham 6 pessoas. Dessas pessoas, duas serão escolhidas para trabalhar em um projeto novo.
Com essas pessoas, o número de pares diferentes que podem ser formados é

- **A)** 10
- **B)** 12
- **C)** 13
- **D)** 14
- **E)** 15 ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Novamente, o número de pares que podem ser formados, de um total de 6 pessoas corresponde à combinação de 2
> elementos dentre 6, já que a ordem da seleção não importa:

### Q46 · #263098462 · FGV Especialista em Desportos (Pref Angra dos Reis/RJ) 2019 · sem resposta

*Prefeitura de Angra dos Reis (RJ)* · p. 119

Em um torneio de handebol, no qual cada time joga uma única vez com cada um dos outros, há 6 times participantes.
O número de jogos desse torneio é

- **A)** 30.
- **B)** 24.
- **C)** 21.
- **D)** 20.
- **E)** 15. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Considerando que cada time joga uma vez com cada um dos outros times, o número de jogos corresponde à
> combinação dos times dois a dois. Sabendo que há 6 times participantes, então:

### Q47 · #329947385 · FGV Guarda Civil (Pref Salvador/BA) 2019 · sem resposta

*Prefeitura de Salvador (BA)* · p. 120

Os cinco times de futebol de certo município disputarão um torneio em que cada time jogará uma vez com cada um dos
outros times.
O número de partidas que serão realizadas é

- **A)** 8.
- **B)** 9.
- **C)** 10. ✅
- **D)** 15.
- **E)** 20.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Considerando que todos os times jogam com os outros times uma vez, então o número de partidas entre 2 times
> corresponde ao número de maneiras de selecionar 2 times, dentre o total de 5 times. Tendo em vista que a ordem não
> importa, temos a combinação de 2 elementos, dentre 5:

### Q49 · #62123325 · FGV Analista Processual (MP RJ) 2019 · sem resposta

*Ministério Público do Estado do Rio de Janeiro* · p. 121

Considere quatro cartões, cada um deles com uma das letras M, P, R, J e três urnas numeradas 1, 2 e 3.
O número de maneiras diferentes de distribuir os quatro cartões pelas três urnas, de tal modo que uma das urnas fique com
dois cartões e cada uma das outras duas urnas fique com um cartão, é:

- **A)** 36; ✅
- **B)** 32;
- **C)** 24;
- **D)** 18;
- **E)** 12.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Vamos resolver essa questão por etapas.
> C
> ​ =
> 5,2
> ​ =
> (5 −2)! × 2!
> 5!
> ​ =
> 3! × 2
> 5!
> ​ =
> 3! × 2
> 5 × 4 × 3!
> ​ =
> 2
> 5 × 4
> 10
>
> Primeiro, vamos calcular o número de maneiras diferentes de selecionar a urna que receberá 2 cartões. Como há 3
> urnas, há 3 possibilidades (C
>  = 3).
> Em seguida, vamos calcular o número de maneiras diferentes de selecionar 2 cartões para essa urna. Sabendo que há
> 4 cartões disponíveis, temos a combinação de 2 elementos, dentre 4:
> Por fim, vamos calcular o número de maneiras de distribuir os 2 cartões restantes pelas 2 urnas que receberão apenas 1
> cartão. Assim, temos a permutação de 2 elementos:
> Pelo princípio multiplicativo, o número de maneiras de distribuir os 4 cartões pelas 3 urnas é:
> 3 x 6 x 2 = 36

### Q50 · #62970474 · FGV Analista Legislativo - Especialidade: Matemática (ALE-RO) 2018 · sem resposta

*Assembleia Legislativa do Estado de Rondônia* · p. 122

O número de subconjuntos do conjunto {2,3,4,5,6,7,8} que têm, pelo menos, um número ímpar é

- **A)** 112. ✅
- **B)** 113.
- **C)** 114.
- **D)** 115.
- **E)** 116.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> O número de subconjuntos formados, com pelo menos 1 número ímpar, a partir de um conjunto de 7 elementos
> corresponde ao total de possibilidades de combinações com 1, 2, ... e 7 elementos, de forma que pelo menos 1 número
> seja ímpar, dentre um total de 7 elementos no total. Vamos então por etapas.
> - Subconjuntos de 1 elemento: Apenas números ímpares são possíveis, logo há 3 possibilidades (3, 5 e 7);
> - Subconjuntos de 2 elementos: A quantidade de subconjuntos com pelo menos 1 número ímpar corresponde ao
> total de combinações possíveis de 2 elementos, dentre 7, menos as possibilidades em que não haja números ímpares
> (isto é, a combinação de 2 elementos, dentre os 4 números pares):
> ​
> 3,1
> C
> ​ =
> 4,2
> ​ =
> (4 −2)! × 2!
> 4!
> ​ =
> 2! × 2
> 4!
> ​ =
> 2! × 2
> 4 × 3 × 2!
> ​ =
> 2
> 4 × 3
> 6
> P
> ​ =
> 2
> 2! = 2
> C
> ​ −
> 7,2
> C
> ​ =
> 4,2
> ​ −
> (7 −2)!2!
> 7!
> ​ =
> (4 −2)!2!
> 4!
>
> - Subconjuntos de 3 elementos: Similarmente, para selecionarmos 3 elementos com pelo menos 1 número ímpar,
> basta calcularmos a combinação de 3 elementos, dentre 7, menos a combinação de 3 elementos, dentre os 4 números
> pares:
> A combinação
>  é um caso especial:
> , logo:
> - Subconjuntos de 4 elementos: Para selecionarmos 4 elementos com pelo menos 1 número ímpar, basta calcularmos
> a combinação de 4 elementos, dentre 7, menos a única possibilidade de selecionarmos os 4 números pares existentes (
> ):
> Sabemos que
> , pois 3 + 4 = 7. Acabamos de calcular
> , logo
> :
> - Subconjuntos de 5 elementos: Como há somente 4 números pares, ao selecionarmos 5 elementos, necessariamente
> estaremos selecionando pelo menos 1 número ímpar. Assim, temos a combinação de 5 elementos, dentre 7:
> Já havíamos calculado
> , logo, pudemos obter rapidamente o resultado.
> - Subconjuntos de 6 elementos: Novamente, precisamos apenas da combinação de 6 elementos, dentre 7, que
> corresponde a um caso especial de combinação:
> - Subconjunto de 7 elementos: Há apenas uma forma de selecionarmos 7 elementos, dentre 7:
> Como essas possibilidades são alternativas, pelo princípio aditivo, temos:
> 3 + 15 + 31 + 34 + 21 + 7 + 1 = 112
> 23.6 Partições
> ​ −
> 5!2!
> 7 × 6 × 5!
> ​ =
> 2!2!
> 4 × 3 × 2!
> ​ −
> 2
> 7 × 6
> ​ =
> 2
> 4 × 3
> 21 −6 = 15
> C
> ​ −
> 7,3
> C
> ​
> 4,3
> C
> ​
> 4,3
> C
> ​ =
> 4,3
> 4
> C
> ​ −
> 7,3
> C
> ​ =
> 4,3
> ​ −
> (7 −3)!3!
> 7!
> 4 =
> ​ −
> 4!3!
> 7 × 6 × 5 × 4!
> 4 =
> ​ −
> 3 × 2
> 7 × 6 × 5
> 4 = 35 −4 = 31
> C
> ​ =
> 4,4
> 1
> C
> ​ −
> 7,4
> C
> ​ =
> 4,4
> C
> ​ −
> 7,4
> 1
> C
> ​ =
> 7,4
> C
> ​
> 7,3
> C
> ​ =
> 7,3
> 35
> C
> ​ =
> 7,4
> 35
> C
> ​ −
> 7,4
> 1 = 35 −1 = 34
> C
> ​ =
> 7,5
> C
> ​ =
> 7,2
> 21
> C
> ​
> 7,2
> C
> ​ =
> 7,6
> 7
> C
> ​ =
> 7,7
> 1
> 
> […]

### Q52 · #4000884314 · FGV Médico - Alergia e Imunologia Pediátrica (FUNSAÚDE CE) 2021 · sem resposta

*Fundação Regional de Saúde do Estado do Ceará (CE)* · p. 146

Eduardo deseja escrever as 4 letras da palavra RATO de modo que a letra A esteja à esquerda da letra O. Por exemplo, uma
das maneiras de escrevê-las respeitando a restrição dada é ARTO. O número de maneiras distintas que Eduardo tem para
satisfazer o seu desejo é:

- **A)** 24.
- **B)** 18.
- **C)** 16.
- **D)** 12. ✅
- **E)** 8.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Essa questão trata de permutação com elementos ordenados, em que determinados elementos devem seguir uma
> ordem específica, no caso, a letra A deve estar sempre à esquerda da letra O. Nessa situação, precisamos dividir a
> permutação de todos os elementos pela permutação dos elementos que devem seguir uma ordem específica. Como há
> 4 letras no total, sendo que 2 devem seguir uma ordem específica, temos:
> m
> p
> m × p
> ​ =
> m!
> ​
> ( m × p
> p,p,… ,p)
> ​
> m!(p!)m
> (m × p)!
> p
> n
> f(n,p) = C
> ​
> n−p+1,p
> p
> n
> g(n,p) =
> ​C
> ​
> n −p
> n
> n−p,p
> Questões Comentadas – FGV
> Outros Tipos de Permutação

### Q53 · #4001372391 · FGV Analista Especializado - Analista Administrativo (IMBEL) 2021 · sem resposta

*Indústria de Material Bélico do Brasil* · p. 147

Considere as cinco letras da sigla IMBEL. Deseja-se arrumar essas cinco letras em sequência, de modo que tanto as vogais
quanto as consoantes apareçam na ordem alfabética, isto é, as vogais na ordem E, I e as consoantes na ordem B, L, M. Por
exemplo, uma dessas arrumações é BELMI. O número de arrumações diferentes é

- **A)** 18
- **B)** 12
- **C)** 10 ✅
- **D)** 8
- **E)** 6

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Essa questão também trabalha com elementos ordenados, mas dessa vez, duas vogais devem seguir determinada
> ordem e 3 consoantes devem seguir uma ordem também. Assim, dividimos a permutação de todos os 5 elementos pela
> permutação das 2 vogais e das 3 consoantes que devem estar em ordem:

### Q56 · #4000907060 · FGV Professor de Educação Básica II - Matemática (Pref Paulínia/SP) 2021 · sem resposta

*Prefeitura de Paulínia (SP)* · p. 149

O número de anagramas da palavra PAULINIA que não têm duas consoantes juntas é

- **A)** 3600 ✅
- **B)** 4800
- **C)** 4800
- **D)** 10800
- **E)** 14400

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> Podemos utilizar o primeiro lema de Kaplansky para garantir que não teremos duas consoantes juntas.
> Nesse sentido, vamos primeiro escolher os lugares das 3 consoantes entre as 5 vogais, sem nos preocuparmos, neste
> primeiro momento, com qual letra ocupará cada posição:
> n = 7
> p = 2
> g(n, p) =
> ​C
> ​
> n −p
> n
> n−p,p
> g(7,2) =
> ​C
> ​ =
> 7 −2
> 7
> 5,2
> ​ ×
> 5
> 7
> ​
> (5 −2)! × 2!
> 5!
> g(7,2) =
> ​ ×
> 5
> 7
> =
> 3! × 2
> 5 × 4 × 3!
> ​ ×
> 5
> 7
> 10 = 14
>
> __ V __ V __ V __ V __ V __
> As consoantes ocuparão 3 desses 6 espaços, pois assim garantimos que não haverá consoantes juntas. O número de
> maneiras de escolher 3 desses 6 lugares é a combinação de 3 elementos, dentre 6:
> Agora que encontramos o número de maneiras de organizar as posições das consoantes e das vogais, precisamos
> encontrar o número de maneiras de reorganizar as diferentes consoantes e as vogais em cada posição.
> Por exemplo, supondo uma posição fixa V C V V C V C V, de quantas maneiras podemos organizar as 3 consoantes e
> as 5 vogais nessas posições.
> Como há 3 consoantes diferentes, o número de maneiras de reorganizá-las corresponde à permutação de 3 elementos:
> Como há 5 vogais, sendo 2 As e 2 Is, o número de maneiras de reorganizá-las corresponde à permutação de 5
> elementos com repetição de 2 elementos e de 2 elementos:
> Pelo princípio multiplicativo, o número de anagramas que não apresentam duas vogais juntas é:
> 20 x 6 x 30 = 3600

### Q57 · #1055265442 · FGV Assistente Operacional (SSP AM) 2015 · sem resposta

*Secretaria de Segurança Pública do Estado do Amazonas* · p. 150

Sete pessoas formam uma fila e duas delas serão escolhidas para receber um brinde. O número de maneiras diferentes de
escolher duas pessoas da fila que não sejam vizinhas é:

- **A)** 15 ✅
- **B)** 18
- **C)** 20
- **D)** 24
- **E)** 30

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA A.
> f(n, p) = C
> ​
> n−p+1,p
> f(8,3) = C
> ​ =
> 8−3+1,3
> C
> ​
> 6,3
> C
> ​ =
> 6,3
> ​ =
> (6 −3)! × 3!
> 6!
> ​ =
> 3! × 3!
> 6 × 5 × 4 × 3!
> ​ =
> 3 × 2 × 1
> 6 × 5 × 4
> 5 × 4 = 20
> P
> ​ =
> 3
> 3! = 3 × 2 × 1 = 6
> P
> ​ =
> 5
> 2,2
> ​ =
> 2! × 2!
> 5!
> ​ =
> 2! × 2!
> 5 × 4 × 3 × 2!
> ​ =
> 2
> 5 × 4 × 3
> 5 × 2 × 3 = 30
>
> Considerando que duas pessoas vizinhas não podem ser escolhidas, podemos utilizar o 1º lema de Kaplansky para
> resolver essa questão.
> Sabendo que há 7 pessoas na fila e que 2 serão escolhidas, então 5 pessoas não serão escolhidas (N). Assim, as
> pessoas escolhidas ocuparão 2 posições dentre as seguintes possibilidades ( _ ):
> _ N _ N _ N _ N _ N _
> Logo, há 6 posições possíveis para a escolha de 2 (combinação):
> C
> ​ =
> 6,2
> ​ =
> (6 −2)! × 2!
> 6!
> ​ =
> 4! × 2
> 6!
> ​ =
> 4! × 2
> 6 × 5 × 4!
> ​ =
> 2
> 6 × 5
> 15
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

## (sem heading) (14)

### Q4 · #4001948664 · FGV Professor de Matemática (SEEC RN) 2025 · sem resposta ⚠️ fórmula

*Secretaria de Estado de Educação do Rio Grande do Norte* · p. 22

Seis pessoas (𝐴, 𝐵, 𝐶, 𝐷, 𝐸 e 𝐹) devem ser separadas em dois grupos: um formado por 4 desses indivíduos e o outro com os
demais. Por razões particulares, 𝐴 e 𝐵 devem ficar em grupos distintos e, além disso, 𝐸 e 𝐹 devem ficar no mesmo grupo.

O número de diferentes formas nas quais esses grupos podem ser constituídos é

- **A)** 3.
- **B)** 4. ✅
- **C)** 6. n ​ = A 5 × 3 × 2 = 30 n ​ = B 5 × 3 × 1 = 15 n ​ = C 5 × 2 × 1 = 10 n ​ = D 3 × 2 × 1 = 6 N = 30 + 15 + 10 + 6 = 61
- **D)** 8.
- **E)** 10.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> Precisamos separar 6 pessoas em dois grupos, sendo um de 4 e o outro com os outros 2. Se E e F devem ficar no
> mesmo grupo e A e B devem ficar em grupos diferentes, então E e F não podem ficar no grupo de 2, porque isso
> obrigaria A e B a ficarem no mesmo grupo.
> Fixando E e F no grupo grande, podemos escolher A ou B para ficar no grupo grande (2 possibilidades).
> Em seguida, devemos escolher mais uma pessoa, dentre as opções C ou D, para ficar no grupo grande também (2
> possibilidades).
> Uma vez definido o grupo grande, o grupo pequeno ficará com os demais. Pelo princípio multiplicativo, o número de
> possibilidades é:
> Nesse caso, há tão poucas opções, que podemos identificá-las:
> A, C, E, F / B, D
> B, C, E, F / A, D
> A, D, E, F / B, C
> B, D, E, F / A, C

### Q9 · #4001340001 · FGV Assistente em Administração 40h (Pref Manaus/AM) 2022 · sem resposta ⚠️ figura

*Prefeitura de Manaus (AM)* · p. 27

Cada quadradinho da figura a seguir contém um algarismo do conjunto {1, 2, 3, 4, 5} que juntos formam, em sequência, a
senha que abre um cofre.
O primeiro quadradinho (o da esquerda) só aceita algarismo ímpar e os outros dois só aceitam algarismos pares, distintos
ou não.
O número de senhas diferente possíveis é

- **A)** 9
- **B)** 40.
- **C)** 11.
- **D)** 12. ✅
- **E)** 13.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> ​ ​
> 3
> ​
> 4
> ​
> 3
> ​
> 4
> 4
> 3
> ​
> 4 × 4 × 3 = 48
>
> Precisamos calcular o número de senhas que pode ser formada a partir dos algarismos {1, 2, 3, 4, 5}, nas condições
> descritas. Sabendo que o primeiro algarismo deve ser ímpar, há 3 possibilidades para ele:
> Os demais algarismos devem ser pares, podendo ser iguais ou diferentes. Assim, há 2 possibilidades para o segundo
> algarismo e 2 possibilidades para o terceiro:
> Pelo princípio multiplicativo, o número de maneiras de escolher toda a senha (eventos concomitantes) é o produto:

### Q11 · #4001246694 · FGV Técnico Legislativo - Área Polícia Legislativa - Especialidade Policial Legislativo Federal (SF) 2022 · sem resposta ⚠️ figura

*Senado Federal* · p. 29

Determine quantos retângulos existem na figura a seguir.

- **A)** 70
- **B)** 90
- **C)** 110
- **D)** 130
- **E)** 150 ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Precisamos encontrar o número total de retângulos que podem ser formados.
> Vamos considerar que o menor retângulo que pode ser formado possui 1 medida na horizontal e 1 medida na vertical,
> como ilustrado a seguir:
> 2
> 2
> 2
> ​
> 2 × 2 × 2 = 8
> 2
> 2
> 2
> 2
> ​
> 2 × 2 × 2 × 2 = 16
> n = 4 + 8 + 16 = 28
>
> Considerando que há 5 desses retângulos na horizontal, então os retângulos podem apresentar 1, 2, 3, 4 ou 5 medidas
> na horizontal:
> há 5 possibilidades com 1 medida;
> há 4 possibilidades com 2 medidas;
> há 3 possibilidades com 3 medidas;
> há 2 possibilidades com 4 medidas; e
> há 1 possibilidade com 5 medidas.
>
> Considerando que os eventos são mutuamente exclusivos, o número total de possibilidades de escolher uma medida
> na horizontal para formar um retângulo é a soma (princípio aditivo):
> 5 + 4 + 3 + 2 + 1 = 15
> Considerando que há 4 retângulos mínimos na vertical, então os retângulos podem apresentar 1, 2, 3 ou 4 medidas na
> vertical:
> há 4 possibilidades com 1 medida;
> há 3 possibilidades com 2 medidas;
> há 2 possibilidades com 3 medidas; e
> 1 possibilidades com 4 medidas.
> Considerando que os eventos são mutuamente exclusivos, o número total de possibilidades de escolher uma medida
> na vertical para formar um retângulo é a soma (princípio aditivo):
> 4 + 3 + 2 + 1 = 10
>
> Considerando que a escolha de uma medida na horizontal e na vertical são eventos concomitantes, o número total de
> maneiras de formar um retângulo é o produto (princípio multiplicativo):
> 15 x 10 = 150

### Q23 · #4001031595 · FGV Analista Jurídico (MP GO) 2022 · sem resposta ⚠️ figura/fórmula

*Ministério Público do Estado de Goiás* · p. 68

P
​ =
4
4! = 4 × 3 × 2 × 1 = 24
n = 24 × 2 × 2 × 2 × 2 = 384
3
​ ​ ​
2
​
P
​ =
3
3! = 3 × 2 × 1 = 6
3 × 2 × 6 = 36

Uma mesa retangular está encostada em uma parede, possui dois lugares de um lado, dois lugares do outro e um na
cabeceira como mostra a figura.
Alberto e mais 4 amigos vão ocupar esses 5 lugares, mas Alberto não quer ficar na cabeceira.
O número de maneiras que as 5 pessoas podem ficar dispostas em volta dessa mesa e atender à restrição de Alberto é

- **A)** 48.
- **B)** 60.
- **C)** 72.
- **D)** 96. ✅
- **E)** 120.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Precisamos alocar 5 amigos em 5 cadeiras distintas, de modo que Alberto não fique na cabeceira. Assim, há 4
> possibilidades para Alberto sentar-se.
> Em seguida, restarão 4 amigos que podem se sentar em quaisquer das 4 cadeiras restantes. Assim, temos a permutação
> de 4 elementos:
> Pelo princípio multiplicativo, o número de maneiras de Alberto e seus amigos se sentarem é o produto:

### Q24 · #4001239330 · FGV Professor de Educação Básica e Profissional - Matemática (SEAD AP) 2022 · sem resposta ⚠️ fórmula

*Secretaria de Estado de Administração do Amapá* · p. 69

Arnaldo tem 3 livros de Química, 4 de Física e 2 de Matemática, todos diferentes entre si e deseja arrumá-los em uma
prateleira de modo que os livros de Química fiquem juntos e os de Física também.
O número de maneiras distintas de Arnaldo arrumar os seus livros na prateleira é igual a

- **A)** 288.
- **B)** 576.
- **C)** 1152.
- **D)** 3456. ✅
- **E)** 6912. P ​ = 4 4! = 4 × 3 × 2 × 1 = 24 n = 4 × 24 = 96

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Para que os livros de Química fiquem juntos, vamos primeiro tratá-los como elemento único (Q), assim como os livros
> de Física (F). Assim, temos inicialmente a permutação de 4 elementos (Q, F e os 2 livros de Matemática):
> Sabendo que os livros de Química podem ser arrumados em qualquer ordem, assim como os de Física, precisamos
> multiplicar esse resultado pelo número de maneiras de reordenar os livros de ambos os grupos.
> O número de maneiras de reordenar os 3 livros de Química é:
> E o número de maneiras de reordenar os 4 livros de Física é:
> Logo, o número de maneiras de arrumar todos os livros, nessas condições, é o produto:

### Q30 · #4000990885 · FGV Técnico de Nível Superior (SSP AM) 2022 · sem resposta ⚠️ fórmula

*Secretaria de Segurança Pública do Estado do Amazonas* · p. 75

Os algarismos 1, 2, 3, 4, 5, devem formar um número de cinco algarismos de forma que cada um desses algarismos apareça
uma vez e que os algarismos pares não fiquem juntos. Por exemplo, o número 34152 é um desses números.
A quantidade de números que cumprem essas condições é

- **A)** 12.
- **B)** 12.
- **C)** 36
- **D)** 60
- **E)** 72. P ​ = 4 4! = 4 × 3 × 2 × 1 = 24 P ​ = 3 3! = 3 × 2 × 1 = 6 ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> A questão pede para organizarmos os algarismos de 1 a 5, de modo que os algarismos pares não fiquem juntos. Uma
> forma de fazer esse cálculo é obtendo o número total de possibilidades e subtraindo os casos que não atendem à
> restrição.
> O número total de maneiras de organizar 5 algarismos corresponde à permutação de 5 elementos:
> Agora, calculamos o número de possibilidades em que os algarismos pares ficam juntos. Para isso, vamos considerá-los
> inicialmente como elemento único. Nessa situação, temos 4 elementos (1, 3, 5 e 2-4) a serem permutados:
> Para cada uma dessas possibilidades, podemos reorganizar os números pares de 2 maneiras (2-4 e 4-2). Pelo princípio
> multiplicativo, o número de senhas em que os números pares ficam juntos em qualquer ordem é:
> 24 x 2 = 48
> E o número de senhas em que os algarismos pares não estão juntos é a diferença:
> 120 - 48 = 72

### Q36 · #4001945057 · FGV Analista Administrativo - Tecnologia da Informação Especialidade em Banco de Dados (TCE RR) 2025 · sem resposta ⚠️ figura/fórmula/texto misturado

*Tribunal de Contas do Estado de Roraima* · p. 110

Os números 1, 2, 3 e 4 devem ser colocados cada um em um dos quadradinhos da figura abaixo (permanecendo dois
quadradinhos vazios) de forma que, da esquerda para a direita, mantenham a ordem crescente.
O número de maneiras diferentes em que os quatro números podem ser colocados da forma descrita acima é

- **A)** 10.
- **B)** 12.
- **C)** 15. ✅
- **D)** 20.
- **E)** 30. ​ (FUNVAPI/Pref. Espigão d´Oeste/2024) Quantas soluções inteiras não negativas tem a equação ? a) 2024 b) 1012 c) 506 d) 253 Comentários: O número de soluções inteiras não negativas para essa equação com variáveis ( sinais de +), cujo resultado é , pode ser calculado pela combinação completa: ​ Gabarito: Letra A. a + b + c + d = 21 n = 4 n −1 = 3 p = 21 CR ​ = 4 21 P ​ = 24 3,21 ​ = 3! × 21! 24! ​ = 3! × 21! 24 × 23 × 22 × 21! ​ = 3 × 2 24 × 23 × 22 4 × 23 × 22 = 2.024 ​ Questões Comentadas – FGV Arranjo e Combinação

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Como os 4 números serão colocados em determinada ordem, então o número de maneiras de colocá-los nos 6
> quadradinhos corresponde ao número de maneiras de selecionar os 4 quadradinhos, dentre os 6 disponíveis, para
> colocarmos os números; ou os 2 quadradinhos, dentre os 6, que ficarão vazios (o resultado é o mesmo).
> Para isso, a ordem da escolha não importa. Pensando nos quadradinhos que ficarão vazios, se eu selecionar, por
> exemplo, o segundo quadradinho primeiro e o quarto depois, teremos o mesmo resultado de selecionarmos o quarto
> quadradinho primeiro e o segundo depois.
> Em ambos os casos, teremos:
> Por isso, para selecionar os 4 quadradinhos para colocarmos os números (ou os 2 para ficarem vazios), utilizamos a
> combinação:

### Q37 · #4001301217 · FGV Auditor Fiscal da Receita Estadual - Auditoria e Fiscalização (SEFAZ MG) 2023 · sem resposta ⚠️ fórmula

*Secretaria de Estado da Fazenda de Minas Gerais* · p. 111

Os carros A, B, C e D ocupam quatro das seis vagas do estacionamento representado abaixo.
Sabe-se que os carros A e B estão em vagas vizinhas.
O número de maneiras diferentes em que os carros podem estar dispostos nesse estacionamento é igual a

- **A)** 30
- **B)** 60
- **C)** 80
- **D)** 120 ✅
- **E)** 240 1 X 2 X 3 4 ​ C ​ = 6,4 ​ = (6 −4)! × 4! 6! ​ = 2! × 4! 6 × 5 × 4! ​ = 2 6 × 5 15

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Precisamos selecionar 4 das 6 vagas, com importância da ordem, com a restrição de que A e B estão em vagas
> vizinhas.
> Como primeiro passo, vamos selecionar as vagas dos carros A e B. Há 5 possibilidades de escolher vagas vizinhas
> ({1,2},{2,3},{3,4},{4,5},{5,6}). Para cada uma dessas possibilidades, há 2 possibilidades de posicionar os carros (A-B ou
> B-A). Pelo princípio multiplicativo, o número de vagas possíveis para A e B é o produto:
> Após a escolha dessas vagas, restarão 2 carros a serem posicionados em 4 vagas distintas, o que corresponde ao
> arranjo:
> E o número de maneiras de alocar todos os carros é o produto (princípio multiplicativo):

### Q40 · #4001016683 · FGV Analista de Pesquisa Energética - Petróleo/Exploração e Produção (EPE) 2022 · sem resposta ⚠️ fórmula

*Empresa de Pesquisa Energética* · p. 113

C
​ =
6,2
​ =
(6 −2)! × 2!
6!
​ =
4! × 2
6 × 5 × 4!
3 × 5 = 15
C
​ =
5,2
​ =
(5 −2)! × 2!
5!
​ =
3! × 2
5 × 4 × 3!
5 × 2 = 10

De um grupo composto por cinco homens e cinco mulheres, serão sorteados ao acaso dois homens e duas mulheres para
formar um subgrupo representativo do grupo.

O número de diferentes subgrupos que podem ser formados é igual a

- **A)** 60.
- **B)** 80.
- **C)** 100. ✅
- **D)** 120.
- **E)** 160.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> O número de maneiras de escolher 2 homens, dentre 5, sem que a ordem importe, corresponde à combinação de 2
> elementos, dentre 5:
> Similarmente, também há 10 maneiras de escolher 2 mulheres, dentre 5.
> Pelo princípio multiplicativo, o número de maneiras de escolher os homens E as mulheres é o produto:

### Q41 · #4001013082 · FGV Analista de Pesquisa Energética - Gás e Bioenergia (EPE) 2022 · sem resposta ⚠️ fórmula

*Empresa de Pesquisa Energética* · p. 114

Doze pessoas, representantes de torcidas organizadas, estão reunidas numa sala: quatro flamenguistas, quatro tricolores e
quatro vascaínos. Elas decidem formar um grupo de trabalho composto por dois flamenguistas, dois tricolores e dois
vascaínos.

O número de diferentes grupos que podem ser formados é igual a

- **A)** 27.
- **B)** 54.
- **C)** 108. C ​ = 5,2 ​ = (5 −2)! × 2! 5! ​ = 3! × 2 5 × 4 × 3! 5 × 2 = 10 n = 10 × 10 = 100
- **D)** 216. ✅
- **E)** 432.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Precisamos escolher 2 flamenguistas, dentre 4; 2 tricolores, dentre 4; e 2 vascaínas, dentre 4.
> A escolha de cada um deles corresponde à combinação de 2 elementos, dentre 4:
> Portanto, há 6 maneiras de escolher os flamenguistas, 6 maneiras de escolher os tricolores e 6 maneiras de escolher os
> vascaínos. Pelo princípio multiplicativo, o número de maneiras de escolher todos os membros do grupo (eventos
> concomitantes) é o produto:

### Q48 · #261371688 · FGV Docente II - Arte (Pref Angra dos Reis/RJ) 2019 · sem resposta ⚠️ fórmula/texto misturado

*Prefeitura de Angra dos Reis (RJ)* · p. 120

Deseja-se pintar os lados de um quadrado feito de madeira, sendo cada lado de uma única cor. Lados opostos devem ter a
mesma cor e lados adjacentes devem ter cores diferentes. Dispõe-se de 5 cores diferentes.
O número de maneiras diferentes de pintar o quadrado nas condições dadas é

- **A)** 20. C ​ = 6,2 ​ = (6 −2)! × 2! 6! ​ = 4! × 2 6! ​ = 4! × 2 6 × 5 × 4! ​ = 2 6 × 5 15 C ​ = 5,2 ​ = (5 −2)! × 2! 5! ​ = 3! × 2 5! ​ = 3! × 2 5 × 4 × 3! ​ = 2 5 × 4 10
- **B)** 16.
- **C)** 12.
- **D)** 10. ✅
- **E)** 8.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Para pintar os lados de um quadrado de modo que lados opostos tenham a mesma cor e lados adjacentes tenham
> cores diferentes, precisamos de 2 cores diferentes.
> Havendo 5 cores disponíveis, o número de maneiras de pintar o quadro corresponde ao número de maneiras de
> selecionar 2 cores, dentre 5.
> Por se tratar de um quadrado (lados iguais), a ordem dessa seleção não importa, logo, temos uma combinação de 2
> elementos, dentre 5:

### Q51 · #62130069 · FGV Oficial (MP RJ) 2019 · sem resposta ⚠️ fórmula/texto misturado

*Ministério Público do Estado do Rio de Janeiro* · p. 138

Valdo é estagiário em um escritório de advocacia e, na semana que vem, deverá escolher para trabalhar três dias de segunda a
sábado. O escritório não permite que um estagiário trabalhe dois dias consecutivos.
O número de possibilidades que Valdo tem para escolher seus dias de trabalho é:

- **A)** 2;
- **B)** 3;
- **C)** 4; C ​ = 6,3 ​ = (6 −3)!3! 6! ​ = 3! × 3! 6 × 5 × 4 × 3! ​ = 3 × 2 6 × 5 × 4 20 p n n −p n −p + 1 n −p + 1 p p n −p + 1 ​ O 1º lema de Kaplansky, indicado por , é: f n, p ( ) f n, p = ( ) C ​ n−p+1,p ​ f 8,2 = ( ) C ​ = 7,2 ​ = (7 −2)!2! 7! ​ = 5! × 2 7 × 6 × 5! 7 × 3 = 21 ✅
- **D)** 5;
- **E)** 6.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA C.
> Como o conjunto original é formado pelos dias da semana de segunda a sábado, os extremos não são dias
> consecutivos. Assim, temos o primeiro lema de Kaplansky com n = 6 e p = 3.
> Primeiro representamos os 6 – 3 = 3 dias em que Valdo não irá trabalhar, com os espaços antes e depois de cada dia
> não trabalhado, totalizando n – p + 1 = 4 espaços, os quais representam os possíveis dias de trabalho:
> _ N _ N _ N _
> Desses n – p + 1 = 4 espaços, devem ser escolhidos p = 3 elementos:
> Para facilitar as contas, lembre-se que a seleção de n – 1 elementos, dentre n, é um caso particular de combinação:
> :

### Q54 · #4001372392 · FGV Guarda (IMBEL) 2021 · sem resposta ⚠️ fórmula

*Indústria de Material Bélico do Brasil* · p. 147

Artur, Breno, Caio e Diogo fizeram uma fila nessa ordem para uma fotografia. Em seguida, o fotógrafo pediu que fizessem
uma fila diferente para outra fotografia, de forma que apenas uma das quatro pessoas ficasse no seu lugar original. Indique o
número de maneiras diferentes que a nova fila pode ser feita.

- **A)** 2
- **B)** 4
- **C)** 6
- **D)** 8 ​ = P ​2 P ​4 ​ = 2! 4! ​ = 2! 4 × 3 × 2! 4 × 3 = 12 ​ = P ​ × P ​ 2 3 P ​5 ​ = 2! × 3! 5! ​ = 2 × 3! 5 × 4 × 3! 5 × 2 = 10 ✅
- **E)** 10

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA D.
> Essa questão trabalha com a permutação caótica ou desarranjo, em que os elementos não podem retornar para a
> sua posição original. O número de possibilidades nessa situação é dado pela seguinte fórmula, em que os
> denominadores são os fatoriais de 0 até n e os sinais das frações se alternam, sendo positivo para números pares e
> positivos para números ímpares:
> Das 4 pessoas, 3 não podem voltar ao seu lugar original, logo temos uma permutação caótica de 3 elementos:
> Esse resultado deve ser multiplicado pelo número de possibilidades de escolher a pessoa que vai continuar no mesmo
> lugar (princípio multiplicativo). Como há 4 pessoas, temos:
> 2 x 4 = 8
> 23.9 Questões Comentadas - FGV

### Q55 · #4001240257 · FGV Analista Judiciário - Área Judiciária (Poder Judiciário da União) 2022 · sem resposta ⚠️ fórmula/texto misturado

*Tribunal Regional do Trabalho do Maranhão (16ª Região)* · p. 148

Alberto deverá fazer um tratamento contínuo de fisioterapia durante longo tempo. Para isso, deverá fixar 2 dias na semana
(de 7 dias) para realizar as atividades do tratamento, mas esses dias não podem ser seguidos.
O número de maneiras diferentes em que esses 2 dias podem ser fixados é igual a

- **A)** 12.
- **B)** 14. ✅
- **C)** 15.
- **D)** 18. D ​ = n n! × ​ − ​ + ​ − ​ + … + ​ [0! 1 1! 1 2! 1 3! 1 n! (−1)n ] D ​ = 3 3! × ​ − ​ + ​ − ​ = [0! 1 1! 1 2! 1 3! 1 ] 6 × 1 −1 + − ​ = [ 2 1 6 1] 3 −1 = 2 Questões Comentadas – FGV Lemas de Kaplansky
- **E)** 20.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> A questão informa que devem ser selecionados 2 dias não consecutivos, dentre os 7 dias da semana.
> Considerando que o primeiro e o último dia da semana de 7 dias (segunda e domingo) são considerados consecutivos,
> devemos aplicar o 2º lema de Kaplansky, com
>  e
> :

## Mapa de headings

Lido pelo simulado-banco, banco-questoes e bloco-banco (coluna Ref. TEC = #id da questão).

| # | Heading | Ref. TEC | Como |
| --- | --- | --- | --- |
| 1 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4000873164 | página |
| 2 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4002009511 | página |
| 3 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4001943710 | página |
| 5 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4002009508 | página |
| 6 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4001980927 | página |
| 7 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4001245841 | página |
| 8 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4001216839 | página |
| 10 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4001033170 | página |
| 12 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4001372347 | página |
| 13 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4000760303 | página |
| 14 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #193890711 | página |
| 15 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #62122828 | página |
| 16 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #62120135 | página |
| 17 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #2102310736 | página |
| 18 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #316665752 | página |
| 19 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4001947347 | página |
| 20 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4001987084 | página |
| 21 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4001080004 | página |
| 22 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4001217572 | página |
| 25 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4001093997 | página |
| 26 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4001080258 | página |
| 27 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4001037524 | página |
| 28 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4000971519 | página |
| 29 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4001039783 | página |
| 31 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4000999994 | página |
| 32 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4000918085 | página |
| 33 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4000740695 | página |
| 34 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #257564684 | página |
| 35 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4000899041 | página |
| 38 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4000943032 | órgão+ano+p. |
| 39 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4001340108 | página |
| 42 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4000991481 | página |
| 43 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4000988193 | página |
| 44 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4001067255 | página |
| 45 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4001372401 | página |
| 46 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #263098462 | página |
| 47 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #329947385 | página |
| 49 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #62123325 | página |
| 50 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #62970474 | página |
| 52 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4000884314 | página |
| 53 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4001372391 | página |
| 56 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #4000907060 | página |
| 57 | [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]] | #1055265442 | página |
