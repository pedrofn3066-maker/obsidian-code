---
disciplina: Matemática Financeira
bloco: Mat. Fin./Estat./RLM
revisado:
prova:
peso: 2
pontos: 0
origem: BA 2019 · CE 2026
prioridade: complementar
pontos_rs: 30
peso_rs: 3
prioridade_rs: importante
prova_rs: II
foco: RFB 2023 (FGV) · desde 2026-12-05
cssclasses:
  - estudo
---

# Matemática e Raciocínio Lógico

## Percentual de cobrança (VINTEUM Fiscal 4.0)

*Fonte: Guia de Estudo Regular Fiscal 4.0 (VINTEUM) — bancas FCC, FGV e CEBRASPE. Disciplina "Matemática Financeira" no guia.*

| Tópico | % |
| --- | --- |
| Juros Compostos | 11,5% |
| Sistema de Amortização Constante (SAC) | 8,9% |
| Inflação, Juros Reais e Juros Aparentes | 8,3% |
| Taxa Interna de Retorno (TIR) e Taxa Mínima de Atratividade (TMA) | 8,3% |
| Juros Simples | 7,6% |
| Valor Presente Líquido (VPL) | 7,6% |
| Sistema de Amortização Francês (Price) | 7,0% |
| Desconto Comercial Simples | 5,7% |
| Equivalência de Capitais | 5,7% |
| Taxas Efetivas, Nominais e Equivalentes no Regime Composto | 4,5% |
| Comparação entre Juros Simples e Juros Compostos | 4,5% |

## Checklist por importância (VINTEUM)

- [ ] Juros Compostos [dom:: 4] [peso:: 11.5]
- [ ] Sistema de Amortização Constante (SAC) [dom:: 4] [peso:: 8.9]
- [ ] Inflação, Juros Reais e Juros Aparentes [dom:: 5] [peso:: 8.3]
- [ ] Taxa Interna de Retorno (TIR) e Taxa Mínima de Atratividade (TMA) [dom:: 2] [peso:: 8.3]
- [ ] Juros Simples [dom:: 3] [peso:: 7.6]
- [ ] Valor Presente Líquido (VPL) [dom:: 4] [peso:: 7.6]
- [ ] Sistema de Amortização Francês (Price) [dom:: 3] [peso:: 7.0]
- [ ] Desconto Comercial Simples [dom:: 4] [peso:: 5.7]
- [ ] Equivalência de Capitais [dom:: 4] [peso:: 5.7]
- [ ] Taxas Efetivas, Nominais e Equivalentes no Regime Composto [dom:: 4] [peso:: 4.5]
- [ ] Comparação entre Juros Simples e Juros Compostos [dom:: 3] [peso:: 4.5]

> **10 questões · peso 3 · **30 pontos** · 9,1% da nota**
> Prioridade: **importante**

Retorno alto por hora se você já tem base: lógica proposicional e argumentação são mecânicas. Os problemas de juros ficam menos abstratos quando aplicados a acréscimos moratórios e atualização de débito do COTEB.

---

> [!info]- Como preencher
> Cada `- [ ]` é um tópico. Ajuste `[dom:: N]` de 0 a 5 ao estudar; acrescente `[rev:: AAAA-MM-DD]` para
> o painel te cobrar. Escreva o conteúdo logo abaixo do cabeçalho do tópico, no formato que quiser.

# Bloco A
## - Juros Simples e Compostos;
- [ ] status [dom:: 2] [peso:: 3] [prova:: 8]

**1. ANÁLISE DOS TÓPICOS**

**1.1 Juros Simples**

1 - A banca explora bastante situações envolvendo as principais fórmulas de juros simples, pedindo principalmente o capital inicial aplicado, a taxa de juros e o tempo utilizado na operação. Fique atento nas cobranças em que a banca exige a utilização de sistemas para encontrar determinado valor.      

**1.2 Juros Compostos**

**1 -** A banca explora bastante situações envolvendo as principais fórmulas de juros compostos, pedindo principalmente o montante, a taxa de juros e o tempo utilizado na operação. Fique atento nas cobranças em que a banca exige a utilização de conceitos de matemática básica, como as propriedades do logaritmo.  
**1 DEFINIÇÕES**

**1.1 JURO**

- Custo do capital de terceiros colocado à nossa disposição. 

**1.2 ELEMENTOS ENVOLVIDOS NUMA OPERAÇÃO DE JUROS:** 

- i: taxa de juros 
- C: capital, capital inicial, valor presente, valor atual 
- n: prazo, tempo, número de períodos 
- M: montante, valor futuro 
- J: juro 

**1.3 Fórmulas:** 

- J=M−CJ=M−C (Aplicadas em qualquer regime)
- M=C+JM=C+J (Aplicadas em qualquer regime)

**1.4 OBSERVAÇÕES:**

- Deve haver harmonia entre a unidade da taxa de juros (i) e a unidade de tempo (n). 
- uma taxa percentual de juros sempre se refere a uma unidade de tempo: ano, semestre, trimestre, mês, dia. Por exemplo:
    - 5% a.d.
    - 10% a.m.
    - 15% a.b.
- Detalhe que pode cair na sua prova sobre nomenclatura de taxas (i):
    - 6% - Taxa percentual
    - 0,06 - Taxa unitária (nos cálculos use a taxa unitária)
- Detalhe que pode cair na sua prova sobre período de tempo
    - Mês Comercial = 30 dias 
    - Ano comercial = 360 dias 

> [!tip]- Bizu do Guruja: juro exato, comercial e bancário
> - **Exato:** considera o ano civil (365 dias, ou 366 se for bissexto).
> - **Comercial ou ordinário:** considera o ano comercial (360 dias). Se o enunciado for omisso, considera-se o comercial.
> - **Bancário:** mistura dos dois anteriores.
> **Lastro:** bizu Guruja, atividade MATFI.3750.107610 (Bloco A: Juros e Descontos Simples) · `inbox/guruja-meta-20261020-1648.md`

**2. REGIMES DE CAPITALIZAÇÃO:**

**2.1 JUROS SIMPLES:**

**2.1.1 PROPRIEDADES**

- O juro em cada período é o mesmo. 
- O montante (M) no regime de capitalização simples cresce de acordo com uma progressão aritmética (PA)
- M cresce linearmente 
- Dizemos que os juros simples NÃO são capitalizáveis

**2.1.2 FÓRMULAS DOS JUROS SIMPLES**

- J=C.i.nJ=C.i.n - Fórmula do juro total
- M=C.(1+i.n)M=C.(1+i.n) - <mark class="prova" style="background:rgba(0,170,170,0.28)">Fórmula do montante no regime de capitalização simples</mark> 

> [!example]- Prova anterior: FCC 2026 · SEFAZ-GO (Básicos) · Q19 (gab. B · preliminar) e FCC 2026 · SEFAZ-CE (Gerais) · Q11 (gab. A · preliminar)
> **Trecho usado:** "Fórmula do montante no regime de capitalização simples"
> **Q19 (SEFAZ-GO, 2026) — como cobrou:** cálculo — duas aplicações de R$ 10.000 (juros simples de 2% ao mês e compostos de 1% ao mês) por dois meses; a certa é "(B) R$ 199,00" (10.400 − 10.201)
> **Q11 (SEFAZ-CE (Gerais), 2026) — como cobrou:** cálculo — capital a partir do montante em juros simples: "juros simples de 1,0% ao mês, que gerou um montante de R$ 11.842,00 após 24 meses"; a certa é "(A) 9.550,00" (11.842 ÷ 1,24)
> **Lastro:** Q19: PDF p. 6 · [[FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Básicos)#Q19]] · Q11: PDF p. 4 · [[FCC 2026 - SEFAZ-CE - Auditor Fiscal 1ª Classe (Gerais)#Q11]]

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q73 (gab. D · preliminar)
> **Trecho usado:** "M=C.(1+i.n)"
> **Como cobrou:** cálculo — juros simples e montante de R$ 11.250 a 9,6%; a certa é «(D) R$ 12.330,00»
> **Lastro:** PDF p. 19 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q73]]

❗Veja a aplicação das fórmulas de juros simples na cobrança recente da FCC na **⚡Q**uestão** [#793932](https://www.tecconcursos.com.br/questoes/793932)**  

**Obs:** Uma característica importante dos juros simples é que eles são calculados apenas sobre o valor principal, sem considerar os juros acumulados em períodos anteriores. Isso significa que a taxa de juros permanece constante ao longo do tempo.

**Obs 2:** Em algumas questões, poderemos utilizar uma ou outra dessas equações para encontrar a mesma resposta. Com o treino você identificará qual equação se adequará melhor a determinado tipo de enunciado. 

**3.1 JUROS COMPOSTOS:**

**1.1 CONCEITOS**

- Juros sobre juros - No regime de capitalização composta, <mark class="prova" style="background:rgba(0,170,170,0.28)">o juro gerado em cada período agrega-se ao capital</mark>, e essa soma passa a render juros para o próximo período.
- Período de capitalização - Número de vezes que você calcula os juros e incorpora ao capital. 
- O período (n) e a taxa (i) devem ter a mesma referência. Exemplo: n = 10 trimestres e i = 3% ao trimestre

> [!example]- Prova anterior: IBAM 2026 · Guarulhos · Q17 (gab. B · preliminar)
> **Trecho usado:** "Juros sobre juros - No regime de capitalização composta, o juro gerado em cada período agrega-se ao capital"
> **Como cobrou:** conceito — item de V ou F "(__)No segundo ano, os juros seriam calculados novamente apenas sobre os R$ 40.000,00 iniciais." A certa é "(B) V, F, V, F, F": esse item é F, porque em capitalização composta os juros do 2º ano incidem sobre 44.000 (o capital mais o juro do 1º ano).
> **Lastro:** PDF p. 9 · [[IBAM 2026 - Guarulhos - Auditor Fiscal VI Manhã#Q17]]

> [!tip]- Lupa de prova: juros compostos × juros simples em item de V ou F
> **O padrão:** o heading já foi cobrado em Mauá Q14 e São Vicente Q12 (cálculo do montante); em Guarulhos Q17 vem como V ou F que mistura os dois regimes dentro de um enunciado de capitalização composta (padrão de 1 prova, não confirmado).
> **A armadilha:** o item "(__)No segundo ano, os juros seriam calculados novamente apenas sobre os R$ 40.000,00 iniciais." descreve juros simples e é falso; os outros itens falsos trocam o número: "(__)O valor presente necessário corresponde a R$ 44.000,00." (o certo é 40.000) e "(__)O total de juros acumulados nos dois anos corresponde a R$ 8.000,00." (o certo é 8.400).
> **Como resolver:** pela nota, no regime composto o juro de cada período agrega-se ao capital e passa a render juros; já os juros simples incidem só sobre o valor principal. Com M=C.(1+i)n: fator (1,1)² = 1,21, valor presente 48.400 / 1,21 = 40.000 e juros totais 48.400 − 40.000 = 8.400.

**1.2 FÓRMULAS**

- <mark class="prova" style="background:rgba(0,170,170,0.28)">M=C.(1+i)nM=C.(1+i)n</mark>
- M=C+JM=C+J
- J=C.[(1+i)n−1]J=C.[(1+i)n−1]

> [!example]- Prova anterior: FCC 2026 · SEFAZ-GO (Básicos) · Q19 (gab. B · preliminar) e IBAM 2026 · São Vicente · Q12 (gab. C · preliminar) e IBAM 2025 · Mauá · Q14 (gab. D · preliminar) e FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q71 e Q74 (gab. B e A · preliminar)
> **Trecho usado:** "M=C.(1+i)n - Fórmula do montante no regime de capitalização composta"
> **Q19 (SEFAZ-GO, 2026) — como cobrou:** cálculo — o montante composto de 1% ao mês em dois meses é 10.000 × 1,01² = 10.201, base da diferença para o simples (certa: "(B) R$ 199,00")
> **Q12 (São Vicente, 2026) — como cobrou:** cálculo — "Um município aplicou R$ 150.000,00 em um fundo financeiro de curto prazo que remunera 1,2% ao mês, em regime de capitalização composta… por 10 meses… (considere (1,012)10 = 1,1267)". A certa é "(C) R$ 169.005,00" (150.000 × 1,1267).
> **Q14 (Mauá, 2025) — como cobrou:** cálculo — "R$ 25.000,00 em um fundo que rende juros compostos à taxa de 1,6% ao ano, com capitalização anual… valor futuro desse investimento ao final [de 2 anos]". A certa é "(D) R$ 25.806,40" (25.000 × 1,016²).
> **Q71 (SEFAZ-MT, Específicos) — como cobrou:** cálculo — pagamento único no ano 3 a 10% ao ano (R$ 55.902); a certa é «(B) 55.500 ≤ P < 56.000»
> **Q74 (SEFAZ-MT, Específicos) — como cobrou:** cálculo — 2º capital de R$ 25.000 a 6% ao semestre por 2 semestres; a certa é «(A) R$ 3.090,00»
> **Lastro:** Q19: PDF p. 6 · [[FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Básicos)#Q19]] · Q12: PDF p. 7 · [[IBAM 2026 - São Vicente - Auditor Fiscal Tributário#Q12]] · Q14: PDF p. 3 · [[IBAM 2025 - Mauá - AFTM#Q14]] · Q71: PDF p. 19 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q71]] · Q74: PDF p. 19 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q74]]

> [!example]- Prova anterior: FGV 2023 · SEFAZ-MG (Gerais) · Q12 (gab. E · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Saldo devedor com pagamentos parciais; a certa é "(E) R$ 3.624,57."
> **Lastro:** PDF p. 4 · [[FGV 2023 - SEFAZ-MG - AFRE Tributação (Gerais)#Q12]]

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova I) · Q30 (gab. A · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Saldo devedor com pagamento parcial; a certa é "(A) R$5.304,00."
> **Lastro:** PDF p. 7 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova I)#Q30]]

Onde: 

- MM é o montante,
- CC é o capital inicial,
- ii é a taxa de juros,
- nn é o período.

❗Veja como a banca cobrou a aplicação das fórmulas de juros compostos recentemente na **⚡Questão [#2875981](https://www.tecconcursos.com.br/questoes/2875981)**  

**❗Em questões de Juros Compostos é comum encontrarmos enunciados em que temos que usar propriedades de logaritmo.** 

❗Caso não tenha uma boa base em logaritmos, sugerimos o seguinte vídeo: [Matemática - Logaritmos](https://www.youtube.com/watch?v=ofwjOx-V1BU)

❗Veja a⚡**Questão** **[#2395577](https://www.tecconcursos.com.br/questoes/2395577)**  em que a banca cobra o conhecimento das propriedades de logaritmo em juros compostos. 

**3. COMPARAÇÃO ENTE REGIMES SIMPLES E COMPOSTOS**

**3.1 RELAÇÃO DOS REGIMES COM SÉRIES MATEMÁTICAS**

- **Regime simples** - Os montantes formam uma P.A. de razão (C.I)(C.I), ou seja, existe um crescimento linear. 
- **Regime composto** - Os montantes foram uma P.G.. de razão (1+I)(1+I), ou seja, existe um crescimento exponencial. 

**3.2 RELAÇÃO DOS REGIMES COM O PERÍODO**

|                        |                                                        |
| ---------------------- | ------------------------------------------------------ |
| **Número de períodos** | **Relação entre os montantes**                         |
| n=1                    | O montante simples é igual ao montante composto.       |
| 0<n<1                  | O montante simples é maior do que o montante composto. |
| n>1                    | O montante simples é menor do que o montante composto. |

> [!example] 📊 Figura: Juros Simples × Compostos (PA vs. PG) e Convenções Linear × Exponencial
> Figura ilustrativa (sem lastro). Destaque para o trecho $0 < n < 1$, onde o montante simples supera o composto — exatamente o motivo de a Convenção Linear gerar montante maior que a Exponencial em prazos fracionários.
> ![[Grafico - juros simples x compostos e convencoes.svg]]
## - Descontos Simples e Compostos (racional e comercial);
- [ ] status [dom:: 2] [peso:: 3] [prova:: 5]

**1.3 Descontos**

**1 - <mark class="prova" style="background:rgba(0,170,170,0.28)">Desconto simples (comercial > racional )</mark>:** A FCC possui um histórico consideravelmente maior de descontos simples do que de descontos compostos. A maioria das questões cobra a aplicação das fórmulas (o que torna essencial saber todas elas), entretanto cuidado com alguns raciocínios peculiares para a aplicação dessas fórmulas.  

> [!example]- Prova anterior: FCC 2026 · SEFAZ-CE (Gerais) · Q12 (gab. D · preliminar) e FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q78 (gab. E · preliminar)
> **Trecho usado:** "Desconto simples (comercial > racional )"
> **Como cobrou:** cálculo — quitar R$ 5.000,00 (em 3 meses) e R$ 12.000,00 (em 6 meses) no mês 4, a 2% ao mês de juros simples; a certa é "(D) R$ 16.550,00 e R$ 16.850,00" (≈ 16.638)
> **Como cobrou:** cálculo — D₂ − D₁ = R$ 90 (desconto comercial × racional simples); a certa é «(E) R$ 24.910,00»
> **Lastro:** PDF p. 4 · [[FCC 2026 - SEFAZ-CE - Auditor Fiscal 1ª Classe (Gerais)#Q12]] · PDF p. 20 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q78]]

**2 - Desconto composto (racional > comercial):** Mesma observação do tópico anterior, precisaremos das fórmulas para resolver a imensa maioria dos enunciados. 

**3 - Comparação entre os regimes de desconto:** A banca tem cobrado também a diferenciação dos regimes de desconto, por isso é importante, além de saber as fórmulas, entender bem a sistemática dos regimes pois uma questão teórica sobre esse ponto tem boa chance de aparecer.

**1.4 Equivalência de capitais:** 

**1 -** Nesse tópico, a banca geralmente apresenta uma situação específica e pede para comparar dois cenários, seja pedindo as taxas ou os retornos do investimento. 

**1.5 Rendas:** 

**1 - Valor atual de uma série de pagamentos -** A maior incidência de cobrança da banca está nesse subtópico, as questões pedem vários elementos da operação, como a taxa de juros e o valor total/parcelas de uma determinada situação.

**OPERAÇÕES COM DESCONTO**

**1.1 VALOR NOMINAL, VALOR DE FACE, VALOR FUTURO (N)**

- É o valor que está escrito no título.
- É o valor que deve ser pago na data do vencimento. 
- Independe do tipo de desconto. 

**1.2 VALOR ATUAL, VALOR PRESENTE, VALOR LÍQUIDO, VALOR DESCONTADO (A)**

- O valor líquido é obtido pela diferença entre o valor nominal e o desconto.
- A depender do tipo de operação de desconto, o valor atual pode mudar. 

**1.3 DESCONTO (D)**

- Desconto é o abatimento que se faz no valor de uma dívida quando ela é negociada antes da data de vencimento. É a diferença entre o valor nominal e o valor atual. 
- D=N−AD=N−A

**2. TIPOS DE DESCONTOS**

**2.1 SIMPLES** 

- RACIONAL (POR DENTRO)
- COMERCIAL (POR FORA)

**2.2 COMPOSTOS** - Descontos compostos não serão nosso objeto de estudo nessa atividade

- RACIONAL (POR DENTRO)
- COMERCIAL (POR FORA)

**3. DESCONTO RACIONAL SIMPLES** 

- Funciona como uma operação de juros simples 
- A taxa incide sobre o valor atual (A): N=A.(1+i.n)N=A.(1+i.n)
-  D=A.i.nD=A.i.n
- Há correspondência entre os elementos das operações de juros simples

❗Veja na ⚡**questão [#1896675](https://www.tecconcursos.com.br/questoes/1896675)**  uma das formas de cobrança da banca na aplicação das fórmulas de desconto racional simples.

**4. DESCONTO COMERCIAL SIMPLES**

- É um desconto teoricamente incorreto. 
- <mark class="prova" style="background:rgba(0,170,170,0.28)">A taxa incide sobre o valor nominal (N): A=N.(1−i.n)A=N.(1−i.n)</mark>
- Dc=N.i.nDc=N.i.n 
- Não há correspondência entre os elementos das operações de juros simples

> [!example]- Prova anterior: IBAM 2026 · Guarulhos · Q16 (gab. D · preliminar)
> **Trecho usado:** "A taxa incide sobre o valor nominal (N): A=N.(1−i.n)"
> **Como cobrou:** cálculo — "título de valor nominal de R$ 50.000,00 com vencimento previsto para 5 meses… desconto simples comercial à taxa de 2% ao mês, calculado sobre o valor nominal do título… Qual será o valor líquido recebido". A certa é "(D) R$ 45.000,00": A = 50.000 × (1 − 0,02 × 5).
> **Lastro:** PDF p. 9 · [[IBAM 2026 - Guarulhos - Auditor Fiscal VI Manhã#Q16]]

❗A⚡**questão [#1896857](https://www.tecconcursos.com.br/questoes/1896857)**  mostra como a banca cobrou desconto comercial simples. 

**5. COMPARAÇÃO ENTRE DESCONTOS SIMPLES:**

**5.1 TABELA**

|   |   |
|---|---|
|Desconto RACIONAL simples (por dentro)|Desconto COMERCIAL simples (por fora)|
|D=A.i.nD=A.i.n|D=N.i.nD=N.i.n|
|N=A.(1+i.n)N=A.(1+i.n)|A=N.(1−i.n)A=N.(1−i.n)|

- ⚠️ Taxa e prazo na <mark>mesma unidade</mark>. O desconto comercial é a modalidade <mark>adotada pelos bancos</mark>. Isolando N no racional simples: $A = \frac{N}{1 + i \times t}$. (Guruja Bizu Mat. Fin., p. 3-4)

> [!example]- Prova anterior: FGV 2021 · SEFAZ-ES (Gerais) · Q13 (gab. B · oficial)
> **Trecho usado:** "O desconto comercial é a modalidade adotada pelos bancos."
> **Como cobrou:** cálculo — Juros compostos e desconto por fora equivalente; a certa é "(B) 75% ao bimestre."
> **Lastro:** PDF p. 4 · [[FGV 2021 - SEFAZ-ES - AFRE (Gerais)#Q13]]

> [!tip]- Lupa de prova: Juros compostos × desconto por fora
> **O padrão:** a banca pede a taxa de desconto equivalente a um empréstimo a juros. (padrão de 1 prova, não confirmado)
> **A armadilha:** "200%" ou "150%", que medem o ganho sobre outra base.
> **Como resolver:** ache o fator do período; no desconto comercial, a base é o valor nominal.

**5.2 RELAÇÃO ENTRE DESCONTOS SIMPLES**

- Dc=Dr.(1+i.n)Dc=Dr.(1+i.n)

> [!tip]- Bizu do Guruja: relação entre as taxas dos descontos simples
> Para o mesmo título e o mesmo desconto, a taxa do desconto comercial e a do racional se relacionam por `1/i_CS − 1/i_RS = t`, ou seja, `i_CS = i_RS / (1 + i_RS·t)`.
> A captura veio com a segunda fórmula embaralhada; conferi a álgebra a partir de `D_CS = D_RS·(1 + i·t)` (item 5.2) e as duas formas batem.
> **Lastro:** bizu Guruja, atividade MATFI.3750.107610 (Bloco A: Juros e Descontos Simples) · `inbox/guruja-meta-20261020-1648.md`

**5.3 COMERCIAL × RACIONAL (MESMO TÍTULO, MESMA TAXA E PRAZO)**

- <mark>Desconto comercial maior que o racional e valor atual comercial menor que o racional</mark>: $D_C > D_R$ e $A_C < A_R$. (Guruja Bizu Mat. Fin., p. 7)

> [!warning]- Conflito com "Desconto composto (racional > comercial)"
> O PDF (p. 7) não restringe o regime. No início desta seção (item 2 de 1.3 Descontos) a nota diz "Desconto composto (racional > comercial)". Para a mesma taxa e prazo isso não confere: exemplo ilustrativo (sem lastro), $N = 1.000$, $i = 10\%$, $t = 2$: racional composto $A = 826{,}45$ ($D = 173{,}55$); comercial composto $A = 810{,}00$ ($D = 190{,}00$), ou seja $D_C > D_R$ também no composto. Conferir com o TEC ou uma questão FCC antes de confiar na linha antiga; ela não foi alterada.

**6. DESCONTO RACIONAL COMPOSTO (POR DENTRO OU REAL)**

**6.1 CONCEITOS**

- Operação de desconto equivale a uma operação de juros compostos. 

|   |   |
|---|---|
|**Juros Compostos**|**Desconto Racional Composto (por dentro)**|
|Capital Inicial (C)|Valor Atual (A)|
|Montante (M)|Valor Nominal (N)|
|Juro (J)|Desconto (D)|

**6.2 FÓRMULAS**

- <mark class="prova" style="background:rgba(0,170,170,0.28)">N=A.(1+i)nN=A.(1+i)n</mark>
- D=A.[(1+i)n−1]D=A.[(1+i)n−1]

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q79 (gab. D · preliminar)
> **Trecho usado:** "N=A.(1+i)nN=A.(1+i)n"
> **Como cobrou:** cálculo — desconto racional composto (N = R$ 60.500) × comercial composto; a certa é «(D) R$ 49.005,00»
> **Lastro:** PDF p. 20 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q79]]

❗Veja como a banca cobrou o cálculo do desconto racional composto na**⚡questão** **[#1240026](https://www.tecconcursos.com.br/questoes/1240026)** 

**7. DESCONTO COMERCIAL COMPOSTO (POR FORA)**

**7.1 CONCEITOS**

- Operação de desconto não equivale a uma operação de juros compostos. 

**7.2 FÓRMULAS**

- A=N.(1−i)nA=N.(1−i)n

**8. TAXA EFETIVA EM DESCONTOS**

- Falou em <mark>taxa efetiva</mark>, aplica-se o conceito de <mark>desconto racional</mark>. Se vem a taxa nominal pelo desconto comercial e pedem a efetiva: (1) a taxa nominal (desconto comercial) é dada; (2) usa-se a fórmula do desconto comercial para achar o valor presente; (3) esse valor presente entra na fórmula do desconto racional, para achar a taxa efetiva; (4) sem valores: $i_{ef} = \frac{i_{CS}}{1 - i_{CS} \times t}$. (Guruja Bizu Mat. Fin., p. 6)

> [!tip]- Lupa: taxa efetiva em desconto comercial
> **A ideia:** o banco anuncia a taxa "por fora" (sobre o nominal), mas o dinheiro que sai é menor que o nominal; a taxa efetiva é a que se obtém medindo o mesmo desconto "por dentro", sobre o que foi de fato recebido. Por isso sai maior que a anunciada.
>
> **Passo a passo** (exemplo ilustrativo (sem lastro)): título de $N = 1.000$, desconto comercial simples de 10% ao mês por 3 meses. (1) $A = 1.000 \times (1 - 0{,}10 \times 3) = 700$. (2) Racional simples: $1.000 = 700 \times (1 + i \times 3)$, logo $i \approx 14{,}29\%$ ao mês. (3) Atalho: $0{,}10 / (1 - 0{,}30) \approx 14{,}29\%$. O PDF não diz o regime do atalho; ele confere com o comercial simples, porque sai de $N = A(1 + i_{ef} t)$ com $A = N(1 - i_{CS} t)$.
>
> **Erro clássico:** responder com a taxa nominal do desconto comercial quando o enunciado pede a efetiva, ou aplicar o desconto racional direto sobre o nominal sem passar antes pelo valor atual "por fora".

> [!info]- Ponte
> Mesma lógica de nominal × efetiva de [[P2 - Matemática Financeira#- Taxas Efetivas, Nominais e Equivalentes;]]: a anunciada não é a que vale nas contas. O desconto racional simples está no item 3 desta seção.

**EQUIVALÊNCIA DE CAPITAIS**

**1. TEORIA**

Dinheiro tem valor no tempo. Isso quer dizer que 10 reais hoje têm valores diferente no futuro e no passado, mesmo assim, esses valores são ditos equivalentes.

Dois ou mais conjuntos de capitais, com datas diferentes, são ditos equivalentes quando, transportados para uma mesma data, a uma mesma taxa de juros, produzem, nessa data, valores iguais - perceba, entretanto, que equivalência não é igualdade.

Se dois conjuntos de capitais são equivalentes em determinada data focal, então eles também serão equivalentes em qualquer outra data focal. 

Assim, para resolver os problemas de equivalência composta de capitais, podemos escolher qualquer data para ser a data focal.

Nunca podemos comparar dois valores que estão em datas diferentes. 

O valor do dinheiro está diretamente associado a uma data. 

Perceba, então, que tudo em matemática financeira gira em torno do conceito de Equivalência de Capitais: 

- Operações de juros: transporte de C (capital inicial) para o futuro, encontrando M (montante);
- Operações de desconto: transporte de N (valor nominal) para o passado, encontrando A (valor atual)

**2. PRÁTICA**

**2.1. FÓRMULA**

- F=A.(1+i)nF=A.(1+i)n 

onde:

- F: valor futuro;
- A: valor atual (muitas vezes denotado por P, como valor presente);
- i: taxa de juros;
- n: período.

**2.2. USO**

- Para avançar um valor para o futuro, multiplicamos por (1+i)n(1+i)n
    
- Para retroceder um valor para o presente, dividimos por (1+i)n(1+i)n
    
- Dado que, para analisar a equivalência de capitais será necessário escolher uma data focal, é recomendado escolher uma data futura, pois transportar valores por multiplicação é mais fácil que fazê-lo por meio de divisão.

❗Veja como a banca cobrou esse tópico em uma prova de área fiscal recentemente na**⚡Questão** **[#2163562](https://www.tecconcursos.com.br/questoes/2163562)** 

**3. BIZUS**

- Monte o diagrama para facilitar a resolução das questões; 
    
- Em operações de juros, use o regime composto;
- Em operações de desconto, use o desconto composto racional;
    
- Em alguns problemas, é indicado trocar (1+i)(1+i) por X e resolver a equação do segundo grau para encontrar o valor da taxa de juros. 

> [!example] 📊 Figura: Desconto Comercial × Racional, Taxa Efetiva e Equivalência na Data Focal
> Figura ilustrativa (sem lastro). Visualiza por que $D_C > D_R$ e $A_C < A_R$ para o mesmo título, taxa e prazo, e como transportar fluxos para a data focal (avançando com $\times(1+i)^n$ e voltando com $\div(1+i)^n$).
> ![[Grafico - descontos comercial x racional e equivalencia.svg]]

> [!example]- Prova anterior: FCC 2025 · SEFAZ-SP (AFRE) · Q35 (Gerais)
> **Q35 (Gerais, gab. C · oficial, definitivo)**
> **Trecho usado:** "Desconto RACIONAL simples (por dentro)|Desconto COMERCIAL simples (por fora)|"
> **Como cobrou:** cálculo — a certa diz: "R$ 4.400,00"
> **Lastro:** PDF, caderno A, tipo 4 · [[FCC 2025 - SEFAZ-SP - Auditor Fiscal da Receita Estadual (Gerais)#Q35]]
## - Taxas Efetivas, Nominais e Equivalentes;
- [ ] status [dom:: 2] [peso:: 3] [prova:: 1]

**TAXAS**

**1. TAXAS PROPORCIONAIS**

São taxas que mantêm proporção direta com o período de tempo. 

**i1i2=t1t2i2i1​=t2t1​**

EXEMPLO

3% ao mês é proporcional a 36% ao ano, já que 1 ano tem 12 meses:

3% a.m. é proporcional a 36% a.a. (3% .12 = 36%)

A⚡**Q****uestão [#1896855](https://www.tecconcursos.com.br/questoes/1896855)**  mostra o cálculo do juros simples aliado da interpretação da taxa de juros proporcionais. 

**2. TAXAS EQUIVALENTES**

> [!example]- Prova anterior: FCC 2026 · ISS Manaus (Gerais) · Q16 (gab. E · preliminar)
> **Trecho usado:** "2. TAXAS EQUIVALENTES"
> **Como cobrou:** cálculo — 3% a.t. contra 12,55% a.a.; a certa é "(E) … as taxas são equivalentes, visto que 3% ao trimestre resulta em, aproximadamente, 12,55% ao ano"; a (C) usa a taxa proporcional, 12%
> **Lastro:** PDF p. 5 · [[FCC 2026 - ISS Manaus - AFTM (Gerais)#Q16]]

- Duas taxas são ditas equivalentes quando, aplicadas a um mesmo capital inicial, pelo mesmo prazo, produzem o mesmo montante. 
- No regime simples, taxas proporcionais são equivalentes, portanto, para se achar a taxa equivalente, basta usar regra de três.
- No regime composto, taxas proporcionais não são equivalentes, portanto, é necessário igualar montantes compostos: 
- M1=M2M1​=M2​, logo: (1+i1)ˆn1=(1+i2)ˆn2(1+i1​)ˆn1​=(1+i2​)ˆn2​

Onde, 

- M1,M2M1​,M2​: montantes.
- i1,i2i1​,i2​: taxas de juros.
- n1,n2n1​,n2​: períodos.

- <mark>Conversão direta:</mark> $i_{quero} = (1+i_{enunciado})^{n_{quero}/n_{enunciado}} - 1$. Forma equivalente: $(1+i_1) = (1+i_2)^t$, com $i_1$ = taxa equivalente, $i_2$ = taxa efetiva e $t$ = período de capitalização. (Guruja Bizu Mat. Fin., p. 1)
- ⚠️ A taxa do enunciado <mark>deve ser a efetiva</mark>. A banca gosta de dar a nominal; nesse caso converte-se nominal para efetiva antes. (Guruja Bizu Mat. Fin., p. 1)

> [!info]- Ponte
> Nominal e efetiva estão logo abaixo (itens 3 e 4). Nos descontos, o mesmo cuidado aparece em [[P2 - Matemática Financeira#- Descontos Simples e Compostos (racional e comercial);]] (item 8, taxa efetiva em descontos). Fisher em [[P2 - Matemática Financeira#- Inflação;]].

**3. TAXA NOMINAL**

- Quando o período da taxa não coincide com o período da capitalização. 
- Exemplo: 24% ao ano com capitalização mensal. No exemplo, a taxa nominal é 24% ao ano e a efetiva é de 2% ao mês
- Para cálculos, usar-se-á a taxa EFETIVA. Além disso, a efetiva é **sempre** encontrada por proporcionalidade, independente do regime.

**4. TAXA EFETIVA**

- Quando o período da taxa coincide com o período da capitalização. 
- Exemplo: 2% ao mês com capitalização mensal. 

> [!example] 📊 Figura: pipeline de conversão de taxas (Nominal → Efetiva → Equivalente) e Equação de Fisher
> Figura ilustrativa (sem lastro). Resume a ordem obrigatória na FCC (nominal $\xrightarrow{\text{proporcional}}$ efetiva $\xrightarrow{\text{composta}}$ equivalente) e por que a taxa real em Fisher é sempre menor que a subtração direta.
> ![[Grafico - taxas nominal efetiva equivalente e fisher.svg]]

## - Convenção Linear e Exponencial;
- [ ] status [dom:: 2] [peso:: 3]

Aplicam-se no **regime de juros compostos** quando o prazo $n$ não é um número inteiro de períodos de capitalização: $n = k + f$, sendo $k$ a parte inteira e $0 < f < 1$ a parte fracionária (ex.: 2 anos e 6 meses $\implies k = 2$ e $f = 0{,}5$).

| Convenção | Como capitaliza | Fórmula | Comparação |
| --- | --- | --- | --- |
| **Linear** | Composto na parte inteira ($k$) + **simples** na fração ($f$) | $M_L = C \cdot (1+i)^k \cdot (1 + i \cdot f)$ | **$M_L > M_E$** sempre (para $0 < f < 1$) |
| **Exponencial** | Composto na parte inteira e na fração | $M_E = C \cdot (1+i)^{k+f}$ | Menor que a linear na fração; exige raiz/tabela |

> [!tip]- Foco FCC (SEFAZ-RS): por que a Convenção Linear é sempre maior
> Como visto na comparação dos regimes em [[#- Juros Simples e Compostos;]], para qualquer prazo $0 < f < 1$ o regime **simples** rende mais que o **composto** ($1 + i\cdot f > (1+i)^f$). Se a banca não indicar qual convenção usar em prova sem tabela de raízes, costuma aplicar a **linear** — mas sempre confira se o enunciado entrega uma potência fracionária (pista da exponencial).
## - Capitalização Contínua.
- [ ] status [dom:: 2] [peso:: 3] [prova:: 1]

**4. CAPITALIZAÇÃO CONTÍNUA**

**4.1 CONCEITOS**

- Capitalização a todo instante. Espécie de Regime Composto

**4.2 FÓRMULAS**

- <mark class="prova" style="background:rgba(0,170,170,0.28)">M=C.ei.n</mark>M=C.ei.n

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q72 (gab. A · preliminar)
> **Trecho usado:** "M=C.ei.n"
> **Como cobrou:** conceito — taxa instantânea equivalente à efetiva de 10%; a certa é «(A) ln(1,10)»
> **Lastro:** PDF p. 19 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q72]]

**5. PERÍODO**

- Ano comercial: 360 dias (mês comercial: 30 dias)
- Ano normal: 365 dias 
- Ano bissexto: 366 dias

Obs.: atentar para o comando da questão. Se nada for mencionado, considerar o ano como sendo comercial.
# Bloco B
## - Inflação;
- [ ] status [dom:: 2] [peso:: 3] [prova:: 2]

1. **INFLAÇÃO, TAXA REAL E TAXA APARENTE**

**5.1 RELAÇÃO DE FISHER**

- (1+A)=(1+R).(1+I)(1+A)=(1+R).(1+I)

> [!example]- Prova anterior: IBAM 2026 · São Vicente · Q11 (gab. A · preliminar) e FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q75 (gab. C · preliminar)
> **Trecho usado:** "(1+A)=(1+R).(1+I)"
> **Como cobrou:** cálculo — "rendimento nominal anual de 12%, enquanto o índice de inflação do mesmo período foi de 6%". A certa é "(A) I, III e IV, apenas": a taxa real vem de Fisher, (1 + 0,12) / (1 + 0,06) − 1 ≈ 5,66%, e não da diferença simples (6%).
> **Como cobrou:** cálculo — taxa real de 12,5% e aparente de 19,25%; a certa é «(C) 6,00%»
> **Lastro:** PDF p. 6 · [[IBAM 2026 - São Vicente - Auditor Fiscal Tributário#Q11]] · PDF p. 19 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q75]]

Onde: 

- A: Taxa aparente.
- I: Inflação.
- R: Taxa real.

❗Veja a cobrança da banca na **⚡Questão [#2275921](https://www.tecconcursos.com.br/questoes/2275921)** 

- <mark>Taxa real não sai por subtração</mark> (aparente menos inflação); sai de Fisher. (Guruja Bizu Mat. Fin., p. 2)
- Versão com montante: $\frac{M}{C} = (1+i_r) \times (1+i_i)$, com $M$ = montante nominal e $C$ = capital. A forma a usar depende do enunciado. (Guruja Bizu Mat. Fin., p. 2)
- Exemplo do PDF: R$ 100.000,00 emprestados, R$ 110.000,00 a pagar em 1 ano, inflação de 5% no período. Aparente: $110.000 = 100.000 \times (1+N)^1$, ou seja <mark>10%</mark>. Real: $(1+0{,}10) = (1+R) \times (1+0{,}05)$, ou seja <mark>≈ 4,76%</mark>. Converter os percentuais (÷ 100) antes. (Guruja Bizu Mat. Fin., p. 2)
- Em concursos fiscais e de controle a banca costuma cobrar a diferença entre os conceitos e a aplicação da fórmula; segundo o PDF, a grande maioria das questões cobra a fórmula. (Guruja Bizu Mat. Fin., p. 1-2)

> [!info]- Ponte
> A pegadinha "real = aparente − inflação" é a mesma da prova IBAM acima: [[IBAM 2026 - São Vicente - Auditor Fiscal Tributário#Q11]] (a certa vem de Fisher, não da diferença simples).


**5.2 INFLAÇÃO ACUMULADA** 

- (1+I)=(1+i1).(1+i2).(1+i3)...(1+in)(1+I)=(1+i1​).(1+i2​).(1+i3​)...(1+in​)

Onde:

- _II_: taxa de inflação acumulada (resultante).
- i1,i2,i3,...ini1​,i2​,i3​,...in​: taxas de inflação dos períodos.

❗Veja a cobrança da banca nas **⚡Questões** **[#1896855](https://www.tecconcursos.com.br/questoes/1896855)** e **[#1817796](https://www.tecconcursos.com.br/questoes/1817796)**      

**5.3 FISHER EXPANDIDO (VÁRIOS PERÍODOS)**

- Com mais de um período, os fatores de cada período se multiplicam: $(1+i_a) = (1+i_{r1})(1+i_{r2})\cdots(1+i_{rn})(1+i_{i1})(1+i_{i2})\cdots(1+i_{in})$ e, em função do montante, $\frac{M}{C} = (1+i_{r1})\cdots(1+i_{rn})(1+i_{i1})\cdots(1+i_{in})$. (Guruja Bizu Mat. Fin., p. 3)
- ⚠️ Qual forma usar depende dos períodos que a banca dá no enunciado. (Guruja Bizu Mat. Fin., p. 3)

> [!info]- Ponte
> A inflação acumulada do item 5.2 é o caso em que só entram os fatores de inflação.

## - Juros Reais x Aparentes;
- [ ] status [dom:: 2] [peso:: 3] [prova:: 1]

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova I) · Q21 (gab. D · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Taxa nominal do empréstimo; a certa é "(D) 30%."
> **Lastro:** PDF p. 6 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova I)#Q21]]

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova I) · Q22 (gab. D · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Taxa real com inflação de 8%; a certa é "(D) 20%."
> **Lastro:** PDF p. 6 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova I)#Q22]]
## - Equivalência de Capitais;
- [ ] status [dom:: 2] [peso:: 3]
## - Série de Pagamentos - Rendas.
- [ ] status [dom:: 2] [peso:: 3] [prova:: 1]

> [!example]- Prova anterior: FGV 2023 · SEFAZ-MG (Gerais) · Q78 (gab. D · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Quitação antecipada de financiamento Price; a certa é "(D) R$ 80.102,00."
> **Lastro:** PDF p. 19 · [[FGV 2023 - SEFAZ-MG - AFRE Tributação (Gerais)#Q78]]

**SÉRIES UNIFORMES**

**1 ELEMENTOS DE UMA SÉRIE UNIFORME**

- Intervalo de tempo de pagamento: é o intervalo de tempo entre 2 pagamentos seguidos. 
- Anuidade ou renda: é o valor de cada pagamento efetuado em intervalos de tempo iguais. 

**2 TIPO DE RENDAS**

**2.1 ANTECIPADAS X POSTECIPADAS**

- Antecipadas: pagamentos efetuados no início de cada período (no ato do negócio).
- Postecipadas: pagamentos efetuados no final de cada período (um período após a negociação do negócio). 

**2.2 IMEDIATAS X DIFERIDAS**

- Imediatas: quando o primeiro pagamento é efetuado no primeiro período. 
- Diferidas: quando houver carência para o pagamento da primeira anuidade. 

**3 VALOR FUTURO OU MONTANTE DE UMA RENDA CERTA POSTECIPADA**

- F=P.[(1+i)n−1]iF=P.i[(1+i)n−1]​
- O número [(1+i)n−1]ii[(1+i)n−1]​ é denominado fator de valor futuro de séries uniformes ou fator de acumulação de capitais em uma série de pagamentos, e é representado por Sn¬iSn¬i​ ou S(n,i)S(n,i). 

**4 VALOR ATUAL OU VALOR PRESENTE DE UMA RENDA CERTA POSTECIPADA**

- Apostecipado=F(1+i)nApostecipado​=(1+i)nF​
- Apostecipado=P.[(1+i)n−1][i.(1+i)n]Apostecipado​=P.[i.(1+i)n][(1+i)n−1]​
- Apostecipado=P.[1−(1+i)−n]iApostecipado​=P.i[1−(1+i)−n]​
- Aantecipado=Apostecipado.(1+i)Aantecipado​=Apostecipado​.(1+i)
- O número [(1+i)n−1]i.(1+i)ni.(1+i)n[(1+i)n−1]​ é denominado fator de valor atual de séries uniformes fator de valor atual, e é representado por an¬ian¬i​ ou a(n,i)a(n,i). 

**5 VALOR FUTURO E VALOR ATUAL DE SÉRIES UNIFORMES ANTECIPADAS**

Como regra geral nas questões de Matemática Financeira, as séries de rendas serão postecipadas, salvo se a questão dispuser de modo diverso. Assim, caso seja necessário encontrar os valores futuro e atual das rendas, basta multiplicá-los por (1+i)(1+i)

- Fantecipado=Fpostecipado.(1+i)Fantecipado​=Fpostecipado​.(1+i)
- Aantecipado=Apostecipado.(1+i)Aantecipado​=Apostecipado​.(1+i)

> [!warning]- Guruja Bizu Mat. Fin., p. 10-11: VF antecipado
> O PDF mostra, na p. 11, a mesma fórmula do VF para série antecipada e postecipada, $P \times [((1+i)^n - 1)/i]$, e diz que são iguais. Isso conflita com a regra desta nota: $F_{antecipado} = F_{postecipado} \cdot (1+i)$. Vale a regra da nota; o PDF parece ter omitido o fator $(1+i)$ (conferido por derivação: cada pagamento antecipado rende um período a mais que o postecipado).

❗Veja como a banca cobrou esse tópico em uma prova de área fiscal recentemente na**⚡Questã****o** **[#877516](https://www.tecconcursos.com.br/questoes/877516)**

❗Veja como a banca cobrou esse tópico em uma prova de área fiscal recentemente na⚡**Questão** **[#253356](https://www.tecconcursos.com.br/questoes/253356)**

**6 FATORES**

Muitas vezes, questões disponibilizam os fatores para possibilitar as resolução. São eles:

- O número [(1+i)n−1]ii[(1+i)n−1]​ é denominado fator de valor futuro de séries uniformes ou fator de acumulação de capitais em uma série de pagamentos, e é representado por Sn¬iSn¬i​ ou S(n,i)S(n,i). 
- O número 1Sn¬iSn¬i​1​ é denominado fator de formação de capital

- O número [(1+i)n−1]i.(1+i)ni.(1+i)n[(1+i)n−1]​ é denominado fator de valor atual, e é representado por an¬ian¬i​ ou a(n,i)a(n,i). 
- O número 1an¬ian¬i​1​ é denominado fator de recuperação de capital.

**7 RENDAS VARIÁVEIS EM PROGRESSÃO GEOMÉTRICA**

- <mark>Valor futuro:</mark> $VF = P \times \left[\frac{(1+q)^n - (1+i)^n}{q - i}\right]$, com $P$ = valor do primeiro depósito, $q$ = taxa de progressão dos depósitos, $i$ = taxa de juros e $n$ = quantidade de depósitos. (Guruja Bizu Mat. Fin., p. 11)
- <mark>Valor presente:</mark> $VP = \frac{VF}{(1+i)^n}$. (Guruja Bizu Mat. Fin., p. 11)

> [!warning]- Pendência
> O PDF (Guruja Bizu Mat. Fin., p. 11) não diz em que data cai o primeiro depósito (fim ou início do período) e não traz exemplo numérico. Conferir esse ponto numa questão resolvida antes de depender da fórmula em prova.

> [!tip]- Lupa: renda em progressão geométrica
> **A ideia:** os depósitos não são iguais; cada um é maior que o anterior numa taxa fixa $q$. A fórmula leva a série inteira ao valor futuro de uma vez, e o valor presente é só trazer esse VF $n$ períodos para trás.
>
> **Passo a passo** (exemplo ilustrativo (sem lastro)): 1º depósito $P = 100$, $q = 10\%$, $i = 20\%$, $n = 2$, supondo que o 1º depósito cai no fim do 1º período (premissa que o PDF não confirma). Depósitos: 100 e 110. Pela fórmula: $100 \times \frac{1{,}1^2 - 1{,}2^2}{0{,}1 - 0{,}2} = 100 \times \frac{1{,}21 - 1{,}44}{-0{,}1} = 230$. Na unha: $100 \times 1{,}2 + 110 = 230$. Valor presente: $230 / 1{,}2^2 \approx 159{,}72$.
>
> **Erro provável** (sem lastro, não vem do PDF): usar $q$ e $i$ como fator (1,10 e 1,20) em vez de taxa (0,10 e 0,20), já que o PDF define os dois como taxas; ou esquecer que o VP é o VF dividido por $(1+i)^n$.

> [!info]- Ponte
> Renda uniforme postecipada, para comparar com a progressiva: seção 3 acima, [[P2 - Matemática Financeira#- Série de Pagamentos - Rendas.]]. Série sem aviso de data: ver a regra "postecipada salvo disposição" na seção 5.

**RENDAS PERPÉTUAS E DIFERIDAS**

**1 RENDAS CERTAS PERPÉTUAS**

- O número de pagamentos tende ao infinito. 
- Não há sentido em falar no valor futuro de uma perpetuidade, visto que este valor tende ao infinito. 

**1.1 RENDAS CERTAS PERPÉTUAS SEM CRESCIMENTO OU PERPETUIDADES SEM CRESCIMENTO**

- A=PiA=iP​
- Se a primeira prestação é P, as seguintes também serão todas P (não há crescimento).

**1.2 RENDAS CERTAS PERPÉTUAS COM CRESCIMENTO OU PERPETUIDADES COM CRESCIMENTO**

- A=P(i−g)A=(i−g)P​ , desde que i>gi>g
- Se a primeira prestação é de P, as seguintes serão P.(1+g)P.(1+g), P.(1+g)2P.(1+g)2, e assim por diante.

❗Veja como a banca cobrou esse tópico em uma prova de área fiscal recentemente na**⚡Questão** [#150783](https://www.tecconcursos.com.br/questoes/150783)

**1.3 RENDA PERPÉTUA ANTECIPADA**

- <mark>Perpétua antecipada:</mark> $VA = \frac{P}{i} \times (1+i)$. (Guruja Bizu Mat. Fin., p. 12)
- ⚠️ Questão que fala só em "rendas perpétuas", sem dizer quando se paga, <mark>usa a fórmula da postecipada</mark> ($VA = P/i$). (Guruja Bizu Mat. Fin., p. 12)

> [!info]- Ponte
> Mesma regra da seção 5 acima (série sem aviso é postecipada; antecipada é a postecipada vezes $(1+i)$), em [[P2 - Matemática Financeira#- Série de Pagamentos - Rendas.]]. As fórmulas sem crescimento e com crescimento estão em 1.1 e 1.2.

**2 RENDAS DIFERIDAS** 

- Quando a primeira prestação não está no primeiro período (há carência de $c$ períodos antes do início da série postecipada — ou seja, a 1ª parcela vence em $t = c + 1$).
- Ex.: Compra de um eletrodoméstico em 12 vezes, começando a pagar em 3 meses ($c = 2$ períodos de carência; 1ª parcela em $t = 3$).
- **Fórmula do Valor Atual (traz para $t = c$ como postecipada e depois desconta $c$ períodos até $t = 0$):**
  $$A_{\text{dif}} = \frac{P \cdot a_{n\neg i}}{(1 + i)^c}$$

> [!example] 📊 Figura: diagramas de fluxo de caixa — Postecipada, Antecipada, Diferida e Perpétua
> Figura ilustrativa (sem lastro). Compare a data do 1º pagamento em cada série para escolher o fator correto sem errar o expoente de desconto.
> ![[Grafico - fluxos series uniformes e diferidas.svg]]
# Bloco C
## - Sistemas de Amortização;


**SISTEMAS DE AMORTIZAÇÃO**

**1. SISTEMA DE AMORTIZAÇÃO CONSTANTE (SAC)**

**1.1 CONCEITOS**

- As amortizações são constantes 
- As prestações são decrescentes 
- Os juros são decrescentes 
- <mark class="prova" style="background:rgba(0,170,170,0.28)">O juro pago em cada prestação é calculado incidindo a taxa de juros sobre o saldo devedor do período anterior.</mark> 
- Os juros e as prestações formam progressões aritméticas decrescentes de razão (−i.A)(−i.A).

> [!example]- Prova anterior: FGV 2021 · SEFAZ-ES (Gerais) · Q15 (gab. B · oficial)
> **Trecho usado:** "O juro pago em cada prestação é calculado incidindo a taxa de juros sobre o saldo devedor do período anterior."
> **Como cobrou:** cálculo — De SAC para Price no saldo devedor; a certa é "(B) R$ 3.500,00"
> **Lastro:** PDF p. 5 · [[FGV 2021 - SEFAZ-ES - AFRE (Gerais)#Q15]]

> [!example]- Prova anterior: FCC 2026 · ISS Manaus (Gerais) · Q18 (gab. E · preliminar) e IBAM 2026 · Guarulhos · Q18 (gab. B · preliminar) e FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q76 (gab. B · preliminar)
> **Trecho usado:** "O juro pago em cada prestação é calculado incidindo a taxa de juros sobre o saldo devedor do período anterior."
> **Q18 (ISS Manaus, 2026) — como cobrou:** conceito — a certa é "(E) na primeira parcela, o valor cobrado a título de juros será exatamente o mesmo (R$ 1.200,00) em ambos os sistemas"; a (B) inverte a comparação da 1ª prestação
> **Como cobrou:** cálculo — "financiamento de R$ 120.000,00 para pagamento em 6 prestações mensais pelo Sistema de Amortização Constante (SAC), com taxa de juros de 2% ao mês incidente sobre o saldo devedor antes de cada amortização… qual será o valor da terceira prestação?". A certa é "(B) R$ 21.600,00": amortização de 20.000 (120.000 / 6) + juros de 2% sobre o saldo de 80.000 (1.600).
> **Como cobrou:** cálculo — SAC, 60 prestações a 3% ao mês e 1ª prestação de R$ 5.600; a certa é «(B) R$ 5.060,00»
> **Lastro:** Q18: PDF p. 6 · [[FCC 2026 - ISS Manaus - AFTM (Gerais)#Q18]] · PDF p. 10 · [[IBAM 2026 - Guarulhos - Auditor Fiscal VI Manhã#Q18]] · PDF p. 20 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q76]]

> [!tip]- Lupa de prova: SAC, prestação de um mês específico
> **O padrão:** a questão pede uma prestação intermediária (a 3ª de 6), não a primeira; o SAC já tinha caído em São Vicente Q18 e volta em Guarulhos Q18 (o distrator de contar o período errado é padrão de 1 prova, não confirmado).
> **A armadilha:** as alternativas erradas são prestações de outro mês: "(A) R$ 21.200,00." é a 4ª e "(D) R$ 22.000,00." é a 2ª; quem conta o período errado cai nelas.
> **Como resolver:** pela fórmula da nota, a parcela t é D/n.[1+(n−t+1).i]: com D/n = 20.000, t = 3, n = 6 e i = 2%, fica 20.000 × (1 + 4 × 0,02) = 21.600. Conferindo pelo conceito: juros = taxa sobre o saldo devedor do período anterior (120.000 − 2 × 20.000 = 80.000, juros de 1.600) + amortização de 20.000.

**1.2 FÓRMULAS**

- Calcular a quota de amortização: A=DnA=nD​
- Juro da parcela t, dentre n períodos: Jt=Dn.(n−t+1).iJt​=nD​.(n−t+1).i
- Valor da parcela t, dentre n períodos: Jt=Dn.[1+(n−t+1).i]Jt​=nD​.[1+(n−t+1).i]
- Saldo devedor após o pagamento da prestação no período n: Dn=D−n.ADn​=D−n.A

A⚡**questão [#881562](https://www.tecconcursos.com.br/questoes/881562)** aborda uma das formas de cobrança da banca em SAC.   

**2. SISTEMA FRANCÊS DE AMORTIZAÇÃO | TABELA PRICE**

**2.1 INTRODUÇÃO**

- Pn=An+JnPn​=An​+Jn​, ou seja, em um mesmo período nn, temos que: prestação = amortização + juros
- Amortização: processo de liquidação de uma dívida
- Há várias formas de amortização de uma dívida. Estudaremos as seguintes:
    - Sistema Francês (TABELA PRICE).
    - Sistema de Amortização Constante (SAC).
    - Sistema de Amortização Misto (SAM).
    - Sistema Americano (SA).

**2.2 SISTEMA FRANCÊS**

- Prestações constantes (mas a composição das prestações não é). 
- <mark class="prova" style="background:rgba(0,170,170,0.28)">As quotas de amortização são crescentes e formam uma P.G. de razão (1+i</mark>)(1+i).
- As quotas de juros são decrescentes .
- Esse sistema corresponde à sequência de anuidades periódicas postecipadas. 

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q80 (gab. C · preliminar)
> **Trecho usado:** "As quotas de amortização são crescentes e formam uma P.G. de razão (1+i)"
> **Como cobrou:** cálculo — Price com 20 prestações a 2,5% ao mês; a certa é «(C) R$ 19.608,50»
> **Lastro:** PDF p. 20 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q80]]

**2.3 FÓRMULAS**

- D=P.[(1+i)n−1][i.(1+i)n]D=P.[i.(1+i)n][(1+i)n−1]​
- D=P.[1−(1+i)−n]iD=P.i[1−(1+i)−n]​
- D=P.an¬iD=P.an¬i​
- P=D.1an¬iP=D.an¬i​1​
- P=D.FRCn,iP=D.FRCn,i​

- J1=D.iJ1​=D.i
- An=A1.(1+i)n−1An​=A1​.(1+i)n−1
- A1=P(1+i)nA1​=(1+i)nP​

onde,

DD: valor do empréstimo na data t=0.

PP: valor de cada prestação.

AnAn​: amortização no período nn.

JnJn​: juro do período nn.

an¬ian¬i​: fator de valor atual.

1an¬ian¬i​1​: fator de recuperação de capital (FRC).

**2.4 SISTEMA PRICE**

- Tem as mesmas características do sistema francês. O único detalhe é que a taxa de juros será dada em termos nominais .
- Nem sempre as bancas são rigorosas com essas definições, de modo que usam sistema Price e Francês como sinônimos.

Veja a⚡**questão** **[#1896862](https://www.tecconcursos.com.br/questoes/1896862)** em que a banca cobra o conhecimento do cálculo em PRICE.

**3. SAC X PRICE**

- Tudo o mais constante, a primeira prestação será maior no SAC e a última será maior no PRICE . 

> [!example] 📊 Figura: SAC × Price × SAM × Americano — composição das parcelas e evolução do saldo devedor
> Figura ilustrativa (sem lastro). Simulação exata ($D = 120$, $i = 10\%$, $n = 6$): observe que os juros da 1ª parcela são iguais ($J_1 = D \cdot i$), o SAC amortiza mais rápido (menor total de juros) e a Price mantém a prestação constante com amortização em PG.
> ![[Grafico - sac x price x sam x americano.svg]]

**4. SISTEMA DE AMORTIZAÇÃO MISTO | SISTEMA AMERICANO DE AMORTIZAÇÃO | SINKING FUND (FUNDO DE AMORTIZAÇÃO)**

**4.1 SISTEMA DE AMORTIZAÇÃO MISTO (SAM)**

- A prestação do SAM é obtida pela média aritmética entre as prestações do SAC e do sistema francês (tabela price). 
- PSAM=(PSAC+PSF)/2PSAM​=(PSAC​+PSF​)/2
- Há autores que chamam o SAM de SACRE - Sistema de Amortização Crescente. 

> [!example]- Prova anterior: FCC 2025 · SEFAZ-SP (AFRE) · Q31 (Gerais)
> **Q31 (Gerais, gab. B · oficial, definitivo)**
> **Trecho usado:** "Pn=An+JnPn​=An​+Jn​, ou seja, em um mesmo período nn, temos que: prestação = amortização + juros"
> **Como cobrou:** cálculo — a certa diz: "R$ 168.259,55"
> **Lastro:** PDF, caderno A, tipo 4 · [[FCC 2025 - SEFAZ-SP - Auditor Fiscal da Receita Estadual (Gerais)#Q31]]
### Sistema de Amortização Constante (SAC)
- [ ] status [dom:: 3] [peso:: 3] [prova:: 3]

(https://www.tecconcursos.com.br/aulas/materias/20/assuntos/714?indice=1&materia=713)

(Esaf) Um financiamento no valor de R$ 360.000,00 deve ser pago em 180 prestações mensais, pelo Sistema de Amortizações Constantes - SAC, a uma taxa nominal de 12% ao ano, vencendo a primeira prestação ao fim do primeiro mês, a segunda ao fim do segundo mês e assim sucessivamente. Calcule o valor mais próximo da décima prestação.
a) R$ 5.600,00
b) R$ 5.420,00
c) R$ 5.400,00
d) R$ 5.380,00
e) R$ 5.500,00
**Resolução:**
A amortização mensal é dada por:
q=360.000/180=2.000
Após a nona prestação, já teremos amortizado 9 vezes a dívida:
9×2.000=18.000

A dívida remanescente será de:

360.000−18.000=342.000

<mark class="prova" style="background:rgba(0,170,170,0.28)">No décimo mês, teremos juros de 1% incidindo sobre o valor acima</mark>:

J10=1%×342.000=3.420

Além disso, teremos o pagamento da amortização de 2.000,00. Somando tudo, a prestação será de:
2.000+3.420=5.420

> [!example]- Prova anterior: IBAM 2026 · Guarulhos · Q18 (gab. B · preliminar) e IBAM 2026 · São Vicente · Q18 (gab. D · preliminar)
> **Trecho usado:** "No décimo mês, teremos juros de 1% incidindo sobre o valor acima … 2.000+3.420=5.420"
> **Q18 (Guarulhos, 2026) — como cobrou:** cálculo — "financiamento de R$ 120.000,00 para pagamento em 6 prestações mensais pelo Sistema de Amortização Constante (SAC), com taxa de juros de 2% ao mês incidente sobre o saldo devedor antes de cada amortização… qual será o valor da terceira prestação?". A certa é "(B) R$ 21.600,00": amortização de 20.000 (120.000 / 6) + juros de 2% sobre o saldo de 80.000 (1.600).
> **Q18 (São Vicente, 2026) — como cobrou:** cálculo — "financiamento de R$ 500.000,00… Sistema de Amortização Constante em 10 parcelas anuais, com taxa de juros de 8% ao ano". A certa é "(D) R$ 90.000,00": amortização de 50.000 + juros de 8% sobre o saldo de 500.000 (40.000).
> **Lastro:** Guarulhos: PDF p. 10 · [[IBAM 2026 - Guarulhos - Auditor Fiscal VI Manhã#Q18]] · São Vicente: PDF p. 9 · [[IBAM 2026 - São Vicente - Auditor Fiscal Tributário#Q18]]

> [!tip]- Lupa de prova: SAC, prestação de um mês específico
> **O padrão:** o exemplo resolvido acima é o molde das duas provas: São Vicente Q18 usa juros sobre o saldo inicial e Guarulhos Q18 pede a 3ª prestação, com o saldo já reduzido por duas amortizações.
> **A armadilha:** em Guarulhos Q18 as alternativas erradas são prestações de outro mês: "(A) R$ 21.200,00." é a 4ª e "(D) R$ 22.000,00." é a 2ª; quem conta o período errado cai nelas (padrão de 1 prova, não confirmado).
> **Como resolver:** como no exemplo acima: amortização = dívida / nº de prestações; o saldo devedor cai a cada amortização paga; os juros do mês incidem sobre esse saldo e a prestação soma amortização + juros (3ª prestação: 20.000 + 2% × 80.000 = 21.600).

> [!example]- Prova anterior: FCC 2025 · SEFAZ-SP (AFRE) · Q37 (Gerais)
> **Q37 (Gerais, gab. E · oficial, definitivo)**
> **Trecho usado:** "(Esaf) Um financiamento no valor de R$ 360.000,00 deve ser pago em 180 prestações mensais, pelo Sistema de Amortizações Constantes - SAC, a uma taxa"
> **Como cobrou:** cálculo — a certa diz: "R$ 27.200,00"
> **Lastro:** PDF, caderno A, tipo 4 · [[FCC 2025 - SEFAZ-SP - Auditor Fiscal da Receita Estadual (Gerais)#Q37]]

### Sistema de Amortização Francês (Price)
- [ ] status [dom:: 2] [peso:: 3]
(https://www.tecconcursos.com.br/aulas/materias/20/assuntos/715?indice=1&materia=713)



![[Captura de Tela 2026-09-03 às 10.13.50.png|705]]

![[Captura de Tela 2026-09-03 às 10.15.16.png|708]]

### Sistema de Amortização Americano
- [ ] status [dom:: 2] [peso:: 3]
(https://www.tecconcursos.com.br/aulas/materias/20/assuntos/716?indice=1&materia=713)

- **Funcionamento:** o devedor paga **apenas os juros** periodicamente ($J_t = D \cdot i$, constantes) e devolve **100% do principal ($D$)** de uma só vez no último período ($P_n = D + D \cdot i$).
- **Saldo devedor:** permanece igual a $D$ até o penúltimo período e zera no último. Por isso, é o sistema com **maior total de juros pagos** ($\sum J = n \cdot D \cdot i$).
- **Sinking Fund (Fundo de Amortização):** opcionalmente, o devedor faz depósitos periódicos num fundo paralelo que rende taxa $i_f$ para acumular $D$ até o vencimento ($Dep = \frac{D}{S_{n\neg i_f}}$).

### Sistema de Amortização Alemão
- [ ] status [dom:: 2] [peso:: 3]
(https://www.tecconcursos.com.br/aulas/materias/20/assuntos/717?indice=1&materia=713)

- **Marca registrada (pegadinha FCC):** os **juros são pagos antecipadamente** (o 1º juro $J_0 = D \cdot i$ é pago já na **data 0**, no ato do empréstimo!).
- **Prestações:** constantes de $t = 1$ até $t = n$ (apenas o desembolso em $t = 0$ é diferente, igual a $J_0$).
- **Amortizações:** crescentes em PG; a última prestação ($t = n$) é composta **100% por amortização** (pois os juros do último período já foram pagos em $t = n - 1$).

### Sistemas Mistos de Amortização
- [ ] status [dom:: 2] [peso:: 3] [prova:: 1]
(https://www.tecconcursos.com.br/aulas/materias/20/assuntos/718?indice=1&materia=713)

> [!example]- Prova anterior: FGV 2023 · SEFAZ-MG (Gerais) · Q79 (gab. B · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Prestação no Sistema de Amortização Misto; a certa é "(B) R$ 2.208,41."
> **Lastro:** PDF p. 19 · [[FGV 2023 - SEFAZ-MG - AFRE Tributação (Gerais)#Q79]]

- **SAM (Sistema de Amortização Misto):** cada elemento (prestação, juros, amortização e saldo devedor) em qualquer período $t$ é exatamente a **média aritmética** entre o SAC e a Price:
  $$P_{\text{SAM},t} = \frac{P_{\text{SAC},t} + P_{\text{Price},t}}{2}, \qquad A_{\text{SAM},t} = \frac{A_{\text{SAC},t} + A_{\text{Price},t}}{2}$$
- Fica sempre entre o SAC e a Price em total de juros pagos: **SAC < SAM < Price < Americano**.

## Fluxo de caixa, VPL e TIR
- [x] status [dom:: 3] [peso:: 3] [prova:: 1] ✅ 2026-09-18

**1. ANÁLISE DE INVESTIMENTOS**

**1. TAXA MÍNIMA DE ATRATIVIDADE (TMA)**

- Não existe uma fórmula única para se calcular a TMA.
- A TMA também é conhecida como custo de capital. 
- É a menor taxa que o investidor aceita para entrar no projeto. 
- A TMA geralmente deriva do Custo de Oportunidade ou WACC (uma fórmula que você, concurseiro, não precisa conhecer).

**2. FLUXO DE CAIXA** 

- Graficamente, setas para cima representam recebimento (positivo) e setas para baixo pagamentos (negativo). 
- Em questões teóricas, costuma-se representar valores positivos e negativos diretamente, sem flechas.

**3. VALOR PRESENTE LÍQUIDO (VPL)**

- É a soma algébrica dos valores presentes (data 0) dos fluxos de caixa, valor obtido mediante o desconto dos fluxos de caixa (positivos e negativos) a uma taxa de reflita o custo de oportunidade do capital investido. 
- <mark style="background:#fff88f">No método do VPL, utilizaremos a TMA como taxa para efetuar o transporte dos valores.</mark>
- Para calcular o VPL, devemos transportar todos os valores para a data 0 e realizar a soma algébrica. 
- Quanto maior o VPL, melhor é o projeto. 
- Caso haja 2 ou mais formas de investimento, será escolhida aquela que possuir o maior VPL. 
- Caso haja apenas 1 alternativa para o projeto, o VPL de seu fluxo de caixa indicará se o projeto é viável, inviável ou indiferente. 
    - Se VPL > 0, o projeto é viável. 
    - Se VPL < 0, o projeto é inviável
    - Se VPL = 0, o projeto é indiferente. 

> [!example]- Prova anterior: FGV 2021 · SEFAZ-ES (Gerais) · Q16 (gab. D · oficial)
> **Trecho usado:** "Se VPL < 0, o projeto é inviável"
> **Como cobrou:** cálculo — VPL com manutenção crescente; a certa é "(D) torna-se inviável, pois o valor atual do fluxo de caixa é de, aproximadamente, - R$ 545,45."
> **Lastro:** PDF p. 5 · [[FGV 2021 - SEFAZ-ES - AFRE (Gerais)#Q16]]

**⚡**questão [#3557996](https://www.tecconcursos.com.br/questoes/3557996) aborda uma das formas de cobrança da banca sobre VPL.   

Voltando ao exemplo do Alberto, suponha que se apresente diante dele um investimento Beta que exige aplicação de 1 milhão de reais e que, após um ano, devolve R$ 1.200.000,00. Pergunta: este investimento atende o requisito da mínima atratividade, definido por Alberto?

Vamos aos cálculos!

Se Alberto investe 1 milhão, e depois de um ano resgata 1,2 milhões, seu rendimento terá sido de 0,2 milhões. A taxa de rendimento será:

i=0,21=20%
### Taxa Interna de Retorno (TIR) e Taxa Mínima de Atratividade (TMA)

(https://www.tecconcursos.com.br/aulas/materias/20/assuntos/722)

Este investimento rendeu 20% num ano, ou seja, rentabilidade de 20% ao ano. É superior à Taxa mínima de atratividade, fixada em 10% ao ano. Portanto, este segundo investimento é sim vantajoso para Alberto, pois tem rentabilidade superior à TMA. Esta taxa de 20% ao ano, fornecida pelo projeto em análise, é chamada de **Taxa Interna de Retorno (TIR).**

Note que são duas taxas diferentes:

- TMA: é a taxa que indica o mínimo que Alberto aceita ganhar para entrar num projeto. No nosso exemplo, foi 10% ao ano
- <mark class="prova" style="background:rgba(0,170,170,0.28)">TIR: é a taxa inerente a determinado projeto</mark>. No nosso exemplo, foi de 20% ao ano

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q77 (gab. E · preliminar)
> **Trecho usado:** "TIR: é a taxa inerente a determinado projeto"
> **Como cobrou:** cálculo — dois fluxos com a mesma TIR de 8%; a certa é «(E) 11.664,00»
> **Lastro:** PDF p. 20 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q77]]


- <mark style="background:rgba(255,0,0,0.25)">Taxa de juros que anula o VPL do fluxo de caixa do investimento (VPL=0)</mark>
- A TIR indica o quanto o capital rendeu no projeto.
- Em fluxos de caixa em que há alternância entre recebimentos e pagamentos, é possível existir mais de 1 TIR ou nenhuma TIR. Nesse caso, o método se torna inconclusivo 
- A TIR supõe que os recebimentos serão aplicados à mesma taxa do projeto, o que nem sempre é verdade. Por isso, foi criada a TIRM - último tópico do bizu.

**⚡**questão  [#3562876](https://www.tecconcursos.com.br/questoes/3562876) aborda uma das formas de cobrança da banca sobre TIR.   
![](https://cdn.tecconcursos.com.br/img/teoria/fique-ligado.png)
Como calcular a Taxa interna de retorno
(i) Traga todos os capitais para a data 0, adotando sinal positivo para receitas e sinal negativo para despesas. Assim obteremos os valores presentes.
(ii) Some os valores presentes obtidos no item (i). Assim obteremos o valor presente líquido (VPL)
(iii) Faça VPL = 0. A taxa de juros que garantir tal igualdade será a taxa interna de retorno.


**6. RELAÇÃO ENTRE VPL, TMA E TIR**

- Se TMA > TIR, então VPL < 0
- Se TMA = TIR, então VPL = 0
- Se TMA < TIR, então <mark style="background:rgba(255,0,0,0.25)">VPL &gt; 0</mark>

> [!example] 📊 Figura: perfil VPL(i) × TIR × TMA e conflito entre projetos (Interseção de Fisher)
> Figura ilustrativa (sem lastro). Mostra a curva decrescente do VPL em função da TMA e por que, em projetos mutuamente exclusivos abaixo da Taxa de Fisher, o projeto com menor TIR pode ter maior VPL.
> ![[Grafico - perfil vpl tir tma e intersecao fisher.svg]]

> [!tip]- Foco FCC (SEFAZ-RS): desempate entre VPL e TIR em projetos mutuamente exclusivos
> - **Projeto isolado (fluxo convencional):** VPL e TIR sempre dão a **mesma decisão** ($VPL > 0 \iff TIR > TMA$).
> - **Projetos mutuamente exclusivos (só pode escolher um):** se houver conflito entre maior VPL e maior TIR (por escala diferente ou perfil temporal diferente, abaixo da **Taxa de Interseção de Fisher**), <mark style="background:rgba(255,0,0,0.25)">o critério teoricamente superior e cobrado como gabarito é o</mark> **VPL** (ou a **TIR incremental** aplicada ao fluxo diferencial $B - A$).

<mark style="background:#b1ffff">1º Problema: multiplicidade de taxas</mark>

Quando um projeto alternar receitas e despesas ao longo do tempo, é possível que, matematicamente, tenhamos mais de um valor de taxa que faz com que o VPL seja nulo. Neste caso, fica prejudicada a análise pela TIR.

<mark style="background:#b1ffff">2º Problema: reinvestimento à TIR</mark>

Outra crítica que se faz à TIR é a seguinte. Ela tem um pressuposto (implícito) de que todos os recebimentos de dinheiro podem ser reaplicados no projeto, à taxa de juros igual a TIR. Este pressuposto não é compatível com as situações reais do dia a dia.

<mark style="background:#b1ffff">3º problema: A TIR não lida adequadamente com investimentos de escalas diferentes. </mark>

Vou usar um exemplo extraído do livro "Administração Financeira", dos autores Ross, Westerfield e Jaffe. Suponha que, numa sala de aula, o professor diga a um de seus alunos.
Você aceitaria me emprestar um dinheiro?
Se você aceitar me emprestar R$ 1,00 agora, te devolvo R$ 1,50 no final da aula.
Mas se você aceitar me emprestar R$ 10,00 agora, te devolvo R$ 11,00 ao final da aula.
Caso você aceite me emprestar, só pode escolher uma das duas opções acima.
Qual delas você escolheria?

![](https://cdn.tecconcursos.com.br/img/teoria/veja-como-foi-cobrado.png)
(Cesgranrio) Uma empresa tem três opções de investimento, chamados de projetos A, B e C, que são mutuamente exclusivos (excludentes), com custos iniciais de 100, 200 e 300 mil reais, respectivamente, e vida útil de 5 anos.
O fluxo de caixa, alguns dados complementares e a taxa interna de retorno, TIR, estão representados na tabela.

|   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
|Valores em mil reais|   |   |   |   |   |   |
|**Anos**|**Projeto A**|**Projeto B**|**Projeto C**|**Projeto diferencial** <br><br>**(B - A)**|**Projeto diferencial** <br><br>**(C - B)**|**Projeto diferencial** <br><br>**(C - A)**|
|0|-100,00|-200,00|-300,00|-100,00|-100,00|-200,00|
|1|33,00|62,00|94,00|29,00|32,00|61,00|
|2|33,00|62,00|94,00|29,00|32,00|61,00|
|3|33,00|62,00|94,00|29,00|32,00|61,00|
|4|33,00|62,00|94,00|29,00|32,00|61,00|
|5|33,00|62,00|94,00|29,00|32,00|61,00|
|**TR**|**19,4%**|**16,6%**|**17,1%**|**13,8%**|**18,0%**|**15,9%**|

Considerando-se que a taxa mínima de atratividade da empresa é de 12% ao ano, conclui-se que
a) A é melhor que B, que é melhor que C.
b) A é melhor que C, que é melhor que B.
c) B é melhor que A, que é melhor que C.
d) C é melhor que B, que é melhor que A.
e) C é melhor que A, que é melhor que B.

**7. TIR MODIFICADA (TIRM)**

- Resolve-se o problema de alternância de fluxos presentes na análise por meio da TIR, trazendo os fluxos de caixa negativos para o valor presente e os fluxos de caixa positivos para o valor valor futuro.
- Como benefício adicional, pode-se trabalhar com duas taxas: taxa de financiamento e taxa de reinvestimento (geralmente, TMA)

**8. TIR INCREMENTAL** 

- Diferente da TIR simples, a TIR incremental compara dois projetos mutuamente exclusivos, avaliando o retorno gerado pelo investimento adicional entre eles.

## Problemas aplicados a cálculo tributário
- [ ] status [dom:: 2] [peso:: 3]

Na carreira fiscal (SEFAZ-RS / FCC), os conceitos de equivalência de capitais, VPL/TIR e juros aparecem com frequência em dois contextos práticos:

1. **Tributo à vista com desconto × parcelamento (IPVA, IPTU, ICMS):**
   - Compare sempre na **data 0** descontando as parcelas pela **TMA** (taxa de aplicação financeira do contribuinte): se $VP_{\text{parcelado}} > VP_{\text{à vista}}$, compensa pagar à vista.
   - "Parcelamento sem juros" quando existe desconto para pagamento à vista **possui taxa de juros embutida** (calculada igualando $VP_{\text{à vista}}$ ao valor presente das parcelas — isto é, a TIR da operação).
2. **Atualização de crédito tributário em atraso (principal + multa + juros de mora):**
   - No CTN e na regra geral da **SELIC** em tributos, os juros moratórios acumulam-se em **regime simples** (soma das taxas mensais da SELIC), mas em questões de Matemática Financeira siga **estritamente** o regime e a base de incidência (só principal ou principal + multa) especificados no enunciado.

> [!example] 📊 Figura: decisão fiscal (à vista × parcelamento) e composição de crédito tributário em atraso
> Figura ilustrativa (sem lastro). Liga equivalência de capitais e VPL/TIR ao cotidiano da auditoria e arrecadação tributária.
> ![[Grafico - calculo tributario parcelamento x a vista.svg]]

