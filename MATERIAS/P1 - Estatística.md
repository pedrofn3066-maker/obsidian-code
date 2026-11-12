---
disciplina: Estatística
bloco: Mat. Fin./Estat./RLM
revisado:
prova: I
peso: 2
pontos: 14
origem: BA 2019 · CE 2026 (com Mat. Financeira e RL)
prioridade: importante
---

# Estatística

## Percentual de cobrança (VINTEUM Fiscal 4.0)

*Fonte: Guia de Estudo Regular Fiscal 4.0 (VINTEUM) — bancas FCC, FGV e CEBRASPE. Mesma tabela em `P2 - Estatística Aplicada.md` (o guia trata como uma disciplina só).*

| Tópico | % |
| --- | --- |
| Probabilidades | 20,1% |
| Regressão | 14,0% |
| Medidas de Posição | 11,6% |
| Distribuições Contínuas | 9,9% |
| Testes de Hipóteses | 9,9% |
| Distribuições Discretas | 9,3% |
| Intervalos de Confiança | 7,6% |

## Checklist por importância (VINTEUM)

- [ ] Probabilidades [dom:: 0] [peso:: 20.1]
- [ ] Regressão [dom:: 3] [peso:: 14.0]
- [ ] Medidas de Posição [dom:: 3] [peso:: 11.6]
- [ ] Distribuições Contínuas [dom:: 0] [peso:: 9.9]
- [ ] Testes de Hipóteses [dom:: 0] [peso:: 9.9]
- [ ] Distribuições Discretas [dom:: 0] [peso:: 9.3]
- [ ] Intervalos de Confiança [dom:: 2] [peso:: 7.6]

> **7 questões · peso 2 · **14 pontos** · 4,3% da nota**
> Prioridade: **importante**

Matéria de **acúmulo lento** — a que mais se beneficia de tempo longo e a que o candidato mais adia por parecer menos urgente que a legislação.

---

> [!info]- Como preencher
> Cada `- [ ]` é um tópico. Ajuste `[dom:: N]` de 0 a 5 ao estudar; acrescente `[rev:: AAAA-MM-DD]` para
> o painel te cobrar. Escreva o conteúdo logo abaixo do cabeçalho do tópico, no formato que quiser.


# Bloco A: Estatística Descritiva

><font color="#00b050">A questão traz dois conceitos fundamentais referentes à amostras e populações:  </font>
- **estatística** é qualquer medida descritiva dos dados coletados de uma _amostra_. Por exemplo, média amostral, variância amostral e mediana amostral são estatísticas;
- **parâmetro** é uma medida de uma _população_: média populacional, variância populacional e mediana populacional são exemplos de parâmetros.

**Correto:** Visualiza a relação (por exemplo, correlação linear) entre dois atributos.

![[Pasted image 20260813143948.png|348]]

**Independentemente da assimetria**, a soma dos desvios quadrados é mínima quando feita com relação à **média aritmética da amostra**. Ou seja, o menor valor de ∑ni=1(xi−m)2 ocorre quando m=x¯.
Assim, independente se moda < mediana < média, a resposta continua sendo a média aritmética.
Vale notar duas outras importantes relações:
- a soma dos desvios **absolutos** é minimizada na **<font color="#f79646"><mark style="background:#fdbfff">mediana</mark></font>**: ∑ni=1|xi−md|
- a soma dos desvios com relação à **<mark style="background:#fff88f">média</mark>** é, por construção, sempre zero: ∑ni=1(xi−x¯)=0.

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Gerais e Básicos) · Q63 (gab. E · preliminar)
> **Trecho usado:** "a soma dos desvios quadrados é mínima quando feita com relação à média aritmética da amostra"
> **Como cobrou:** conceito — a certa é «(E) a média aritmética da amostra»; a condição moda < mediana < média é isca
> **Lastro:** PDF p. 18 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Gerais e Básicos)#Q63]]

<center><p align="left"></p>BOX PLOT</center>

![[Pasted image 20260813151710.png|567]]![[Pasted image 20260813151730.png|605]]

***Desvio absoluto médio = basicamente iremos calcular a média e subtrair cada elemento do rol pela média. Como trata do desvio absoluto, iremos considerar os valores em módulo. Basta somá-los e dividir por ‘n’, que é o número de elementos do rol.**
**Média = (5 + 6 + 6 + 7 + 7 + 8 + 8 + 9 + 9 + 10)/10 = 7,5**
**DAM = |5-7,5| + |6-7,5|+ |6-7,5|+ |7-7,5|+ |7-7,5|+ |8-7,5|+ |8-7,5|+ |9-7,5| + |9-7,5| + |10-7,5| / 10 = 0,5 + 1,5 + 1,5 + 0,5 + 0,5 + 0,5 + 0,5 + 1,5 + 2,5 / 10 = 1,3**

## Conceitos iniciais, variáveis e séries

> [!tip]- Bizu do Guruja: população, amostra, amostragem e censo
> - **População:** é tudo. **Amostra:** parte da população. **Amostragem:** análise da amostra para saber o comportamento da população. **Censo:** considera todos os elementos da população.
> - ⚠️ Amostra não é amostragem. (Ponte: a distinção estatística × parâmetro, no início do Bloco A, é o mesmo par população × amostra.)
> **Lastro:** bizu Guruja, atividade ESTAT.3749.107576 (Bloco A: Estatística Descritiva) · `inbox/guruja-meta-20261020-1648.md`

> [!tip]- Bizu do Guruja: variáveis estatísticas
> - **Quantitativa** (tem valor numérico): **discreta** (há saltos entre os valores, em geral inteiros; ex.: idades) ou **contínua** (sem saltos, infinitos valores; ex.: temperaturas).
> - **Qualitativa** (sem valor numérico): **ordinal** (há ordem ou hierarquia; ex.: patentes militares) ou **nominal** (sem ordem).
> - O bizu avisa que as bancas gostam de cobrar a diferença entre discreta e contínua.
> **Lastro:** bizu Guruja, atividade ESTAT.3749.107576 (Bloco A: Estatística Descritiva) · `inbox/guruja-meta-20261020-1648.md`

> [!tip]- Bizu do Guruja: séries estatísticas
> - **Série simples** (só um fator varia): **temporal** (varia o tempo), **geográfica** (varia o local) ou **específica** (varia o fato).
> - **Série mista:** vários fatores variam ao mesmo tempo.
> **Lastro:** bizu Guruja, atividade ESTAT.3749.107576 (Bloco A: Estatística Descritiva) · `inbox/guruja-meta-20261020-1648.md`

## Distribuição de frequências

> [!tip]- Bizu do Guruja: tipos de frequência
> - **Absoluta:** contagem de quantas vezes a variável assume o valor.
> - **Relativa:** proporção (percentual): frequência absoluta ÷ tamanho total do conjunto.
> - **Acumulada:** proporção de vezes que a variável assume valor **igual ou menor** que o de referência; soma-se em ordem crescente ou decrescente.
> - **Densidade de frequência:** compara classes de amplitudes diferentes: `DF = FRc / Hc` (FRc = frequência da classe; Hc = amplitude da classe).
> **Lastro:** bizu Guruja, atividade ESTAT.3749.107576 (Bloco A: Estatística Descritiva) · `inbox/guruja-meta-20261020-1648.md`

> [!tip]- Bizu do Guruja: ramos e folhas e intervalo `⊢`
> - **Diagrama de ramos e folhas:** o número da esquerda é a dezena (o "ramo") e os da direita são as unidades (as "folhas").
>
> | Representação | Números |
> | --- | --- |
> | 1 \| 0 1 2 | 10, 11, 12 |
> | 1 \| 5 6 7 | 15, 16, 17 |
> | 2 \| 0 1 2 | 20, 21, 22 |
> | 2 \| 5 6 7 | 25, 26, 27 |
> | 3 \| 0 1 2 | 30, 31, 32 |
> | 3 \| 5 6 7 | 35, 36, 37 |
>
> - **Intervalo de classe com `⊢`:** fechado à esquerda e aberto à direita (inclui o limite inferior e exclui o superior). Ex.: 154 ≤ x < 158 inclui o 154 e deixa o 158 de fora. O bizu diz que a distribuição de frequências "precisa estar no sangue".
> **Lastro:** bizu Guruja, atividade ESTAT.3749.107576 (Bloco A: Estatística Descritiva) · `inbox/guruja-meta-20261020-1648.md`

> [!tip]- Bizu do Guruja: gráfico de barras × histograma (já cobrado)
> - **Barras:** dados discretos ou categóricos; cada barra é uma categoria e a altura é a frequência. Serve para comparar quantidades entre categorias.
> - **Histograma:** dados contínuos; as barras são intervalos (classes) e a altura é a frequência naquele intervalo. Serve para ver a forma da distribuição e os picos.
> **Lastro:** bizu Guruja, atividade ESTAT.3749.107576 (Bloco A: Estatística Descritiva) · `inbox/guruja-meta-20261020-1648.md`

> [!example]- Prova anterior: FCC 2026 · ISS Manaus (Gerais) · Q22 (gab. D · preliminar)
> **Trecho usado:** "Bizu do Guruja: gráfico de barras × histograma (já cobrado)"
> **Como cobrou:** cálculo — histograma de densidades 0,01/0,03/0,04/0,015/0,005 em classes de 10 kg; a certa é "(D) 22,5 kg"
> **Lastro:** PDF p. 7 · [[FCC 2026 - ISS Manaus - AFTM (Gerais)#Q22]]

## Medidas de Posição

> [!tip]- Bizu do Guruja: tendência central × separatrizes
> - **Tendência central:** buscam o centro ou valor típico: médias, mediana e moda.
> - **Separatrizes:** separam a série em partes com a mesma quantidade de elementos: mediana, quartis, decis e percentis.
> **Lastro:** bizu Guruja, atividade ESTAT.3749.107576 (Bloco A: Estatística Descritiva) · `inbox/guruja-meta-20261020-1648.md`

> [!example]- Prova anterior: FCC 2026 · ISS Manaus (Gerais) · Q21 (gab. A · preliminar)
> **Trecho usado:** "Tendência central: buscam o centro ou valor típico: médias, mediana e moda."
> **Como cobrou:** cálculo — oito tempos; a certa é "(A) [12,0; 13,5]" (moda 12, mediana 12,5, média 13,5); a (E) [12,0; 13,0] deixa a média de fora
> **Lastro:** PDF p. 6 · [[FCC 2026 - ISS Manaus - AFTM (Gerais)#Q21]]

### Médias

> [!tip]- Média Aritmética Simples: definição e propriedades operatórias
> - **Definição:** Quociente entre a soma de todas as observações e o número total de observações:
>   $$\bar{x} = \frac{1}{n} \sum_{i=1}^n x_i = \frac{x_1 + x_2 + \dots + x_n}{n}$$
> - **Propriedades fundamentais:**
>   1. **Unicidade e existência:** toda distribuição finita possui uma única média aritmética.
>   2. **Intervalo:** situa-se sempre entre o valor mínimo e o máximo da distribuição:
>      $$\min(x_i) \le \bar{x} \le \max(x_i)$$
>      *(A igualdade só ocorre se todos os $x_i$ forem idênticos — distribuição degenerada).*
>   3. **Transformação linear (Escala e Translação):** se cada elemento $x_i$ sofrer transformação $y_i = a \cdot x_i + b$ (com $a, b \in \mathbb{R}$), a nova média será:
>      $$\bar{y} = a \cdot \bar{x} + b$$
>      - Somar/subtrair constante $c$: a média fica somada/subtraída de $c$.
>      - Multiplicar/dividir por constante $c$: a média fica multiplicada/dividida por $c$.
>   4. **Soma dos desvios em relação à média é NULA:**
>      $$\sum_{i=1}^n (x_i - \bar{x}) = 0$$
>      *Demonstração:* $\sum_{i=1}^n (x_i - \bar{x}) = \sum x_i - \sum \bar{x} = n\bar{x} - n\bar{x} = 0$. A média funciona como o centro de gravidade (ponto de equilíbrio) da distribuição.
>   5. **Soma dos quadrados dos desvios é MÍNIMA na média:**
>      $$\min_{a \in \mathbb{R}} \sum_{i=1}^n (x_i - a)^2 \iff a = \bar{x}$$
>      *Qualquer outro valor $a \ne \bar{x}$ resultará em uma soma de quadrados estritamente maior.*
>   6. **Sensibilidade a valores extremos (Outliers):** a média é fortemente afetada por valores discrepantes (não robusta), ao contrário da mediana e da moda.
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 2 (Médias), p. 19–38.

> [!quote]- Texto literal da fonte: propriedades do somatório e desvios
> - **Propriedades do operador somatório ($\sum$):**
>   1. Somatório de constante: $\sum_{i=1}^n c = n \cdot c$
>   2. Fator comum multiplicativo: $\sum_{i=1}^n c \cdot x_i = c \sum_{i=1}^n x_i$
>   3. Aditividade: $\sum_{i=1}^n (x_i \pm y_i) = \sum_{i=1}^n x_i \pm \sum_{i=1}^n y_i$
>   4. **Não distributividade:** $\sum (x_i y_i) \ne (\sum x_i)(\sum y_i)$ e $\sum x_i^2 \ne (\sum x_i)^2$.
> - **Teorema do mínimo quadrático:**
>   Seja $f(a) = \sum_{i=1}^n (x_i - a)^2$. Derivando em relação a $a$:
>   $f'(a) = -2 \sum_{i=1}^n (x_i - a) = 0 \implies \sum x_i - n a = 0 \implies a = \frac{\sum x_i}{n} = \bar{x}$.
>   Como $f''(a) = 2n > 0$, trata-se de um ponto de mínimo global estrito.
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 2 (Médias), p. 12–16 e 34–36.

> [!tip]- Lupa didática: soma quadrática vs. soma absoluta
> - **Ideia central:** A média aritmética minimiza a soma dos desvios quadráticos ($\sum (x_i - a)^2$), enquanto a **mediana** minimiza a soma dos desvios absolutos ($\sum |x_i - a|$).
> - **Pegadinha clássica de prova:**
>   - "A soma dos desvios absolutos é mínima na média": **ERRADO** (é mínima na mediana).
>   - "A soma dos desvios em relação à média é mínima": **ERRADO** (não é mínima, é **zero**; o que é mínima é a soma dos *quadrados* dos desvios!).
> - **Passo a passo com somatórios:**
>   Ao aplicar $\sum (x_i + k)$, não esqueça que a constante é somada $n$ vezes: $\sum_{i=1}^n (x_i + k) = (\sum x_i) + n \cdot k$.
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 2 (Médias), p. 30–37.

> [!info]- Ponte do cofre: Mediana e Separatrizes
> - A minimização dos desvios quadráticos pela média aritmética fundamenta o conceito de Variância e Desvio-Padrão em [[MATERIAS/P1 - Estatística#Medidas de Variabilidade ou Dispersão]].
> - A minimização dos desvios absolutos pela mediana é detalhada em [[MATERIAS/P1 - Estatística#Mediana e Separatrizes]].

> [!tip]- Média Ponderada e Agrupamento por Frequência
> - **Média Ponderada:** cada elemento $x_i$ possui um peso $w_i$:
>   $$\bar{x}_p = \frac{\sum_{i=1}^k x_i \cdot w_i}{\sum_{i=1}^k w_i} = \frac{x_1 w_1 + x_2 w_2 + \dots + x_k w_k}{w_1 + w_2 + \dots + w_k}$$
> - **Tabela de Frequências (Variável Discreta):** substitui-se o peso pela frequência absoluta $f_i$ (com $\sum f_i = n$):
>   $$\bar{x} = \frac{\sum_{i=1}^k x_i \cdot f_i}{n} = \sum_{i=1}^k x_i \cdot f_{r_i}$$
>   *(onde $f_{r_i} = \frac{f_i}{n}$ é a frequência relativa da classe/valor $i$).*
> - **Média Combinada (Média Global de Subgrupos):**
>   Se um grupo é composto por $k$ subamostras independentes, com tamanhos $n_1, n_2, \dots, n_k$ e médias respectivas $\bar{x}_1, \bar{x}_2, \dots, \bar{x}_k$, a média global é a média ponderada pelas quantidades:
>   $$\bar{x}_{\text{global}} = \frac{n_1 \bar{x}_1 + n_2 \bar{x}_2 + \dots + n_k \bar{x}_k}{n_1 + n_2 + \dots + n_k}$$
>   *(A média simples das médias só coincide com a global se todos os subgrupos tiverem o mesmo tamanho: $n_1 = n_2 = \dots = n_k$).*
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 2 (Médias), p. 212–225 e 260–269.

> [!tip]- Média para Dados Agrupados em Classes (Distribuição Contínua)
> - **Método do Ponto Médio ($PM_i$):** quando os dados estão tabelados em intervalos de classes $[l_i, L_i)$, adota-se o ponto médio como valor representativo de todos os indivíduos daquela classe:
>   $$PM_i = \frac{l_i + L_i}{2}$$
> - **Cálculo da Média Agrupada:**
>   $$\bar{x} \approx \frac{\sum_{i=1}^k PM_i \cdot f_i}{\sum_{i=1}^k f_i} = \frac{\sum_{i=1}^k PM_i \cdot f_i}{n}$$
> - **Viés de Agrupamento:** o cálculo assume que os valores se distribuem de maneira simétrica ou uniforme ao redor do ponto médio de cada intervalo. Por ser uma simplificação, a média calculada por classes é uma aproximação e pode divergir ligeiramente da média real dos dados brutos.
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 2 (Médias), p. 270–276.

> [!tip]- Média Geométrica ($G$)
> - **Definição:** Raiz enésima do produto de $n$ termos estritamente positivos ($x_i > 0$):
>   $$G = \sqrt[n]{\prod_{i=1}^n x_i} = \left(x_1 \cdot x_2 \cdot \dots \cdot x_n\right)^{\frac{1}{n}}$$
> - **Para dados agrupados com frequências:**
>   $$G = \left(\prod_{i=1}^k x_i^{f_i}\right)^{\frac{1}{n}} = \sqrt[n]{x_1^{f_1} \cdot x_2^{f_2} \cdot \dots \cdot x_k^{f_k}}$$
> - **Linearização por Logaritmos:**
>   O logaritmo da média geométrica é a média aritmética dos logaritmos:
>   $$\ln(G) = \frac{1}{n} \sum_{i=1}^n \ln(x_i) \implies G = \exp\left(\frac{1}{n}\sum_{i=1}^n \ln(x_i)\right)$$
> - **Quando usar em prova:**
>   - Séries de taxas percentuais acumuladas (inflação, taxas de rentabilidade composta, crescimento populacional relativo).
>   - Fatores multiplicativos e razões de índices.
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 2 (Médias), p. 335–342.

> [!tip]- Média Harmônica ($H$)
> - **Definição:** Inverso da média aritmética dos inversos das observações não nulas ($x_i > 0$):
>   $$H = \frac{n}{\sum_{i=1}^n \frac{1}{x_i}} = \frac{n}{\frac{1}{x_1} + \frac{1}{x_2} + \dots + \frac{1}{x_n}}$$
> - **Para dados agrupados com frequências:**
>   $$H = \frac{\sum_{i=1}^k f_i}{\sum_{i=1}^k \frac{f_i}{x_i}} = \frac{n}{\sum_{i=1}^k \frac{f_i}{x_i}}$$
> - **Fórmula rápida para 2 termos ($a$ e $b$):**
>   $$H = \frac{2 a b}{a + b}$$
> - **Aplicação clássica de concurso — Velocidade Média:**
>   - **Distâncias iguais:** se um veículo percorre distâncias iguais a velocidades $v_1$ e $v_2$, a velocidade média no percurso total é a **Média Harmônica**:
>     $$V_m = \frac{2 v_1 v_2}{v_1 + v_2}$$
>   - **Tempos iguais:** se o veículo viaja durante o mesmo intervalo de tempo com velocidades $v_1$ e $v_2$, a velocidade média é a **Média Aritmética Simples**:
>     $$V_m = \frac{v_1 + v_2}{2}$$
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 2 (Médias), p. 348–357.

> [!tip]- Desigualdade Fundamental e Relação entre as Médias
> - **Desigualdade das Médias:** para quaisquer valores reais estritamente positivos ($x_i > 0$):
>   $$\bar{x} \ge G \ge H$$
>   $$\text{Média Aritmética} \ge \text{Média Geométrica} \ge \text{Média Harmônica}$$
>   - A igualdade ($\bar{x} = G = H$) ocorre **se e somente se** todos os elementos forem rigorosamente iguais ($x_1 = x_2 = \dots = x_n$).
>   - Se houver ao menos dois valores distintos na série, a desigualdade é estrita: $\bar{x} > G > H$.
>   - *Mnemônica:* ordem alfabética decrescente: **A** $\ge$ **G** $\ge$ **H**.
> - **Relação Fundamental para 2 Termos ($a, b > 0$):**
>   $$G^2 = \bar{x} \cdot H \iff G = \sqrt{\bar{x} \cdot H}$$
>   *A média geométrica entre dois números é a média geométrica entre a média aritmética e a média harmônica desses mesmos números.*
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 2 (Médias), p. 370–381.

### Moda

> [!tip]- Moda: definição, classificação e dados sem intervalo de classe
> - **Definição:** É o valor (ou valores) que ocorre com **maior frequência** no conjunto de observações.
>   - **Atenção clássica:** A moda é o **valor observado**, e *não* a quantidade de vezes que ele se repete.
>   - **Variáveis qualitativas:** É a única medida de tendência central aplicável a **variáveis qualitativas nominais** (ex.: cor mais escolhida, profissão mais comum), pois não exige ordenação nem cálculo numérico.
> - **Classificação quanto ao número de modas (não vale existência nem unicidade):**
>   - **Amodal:** todos os elementos têm a mesma frequência (ex.: $\{1, 2, 3, 5, 6\}$).
>   - **Unimodal:** apenas um valor se destaca com maior frequência.
>   - **Bimodal / Multimodal (Plurimodal):** dois ou mais valores empatam com a maior frequência.
> - **Dados agrupados sem intervalos de classe (discretos):** basta identificar o valor $x_i$ associado à maior frequência absoluta ($f_i$) na tabela ou à barra mais alta no gráfico de barras.
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 4 (Moda), p. 4–9 e 103–107 · bizu Guruja `inbox/guruja-meta-20261020-1648.md`

> [!tip]- Moda para Dados Agrupados em Classes (Bruta, Pearson, Czuber e King)
> Quando os dados estão agrupados em intervalos de classe $[l_i, L_i)$ de **mesma amplitude**, a **classe modal** é a de maior frequência absoluta ($f_{Mo}$). Métodos de cálculo:
>
> 1. **Moda Bruta:** ponto médio da classe modal (método mais simples):
>    $$M_o = \frac{l_{\text{inf}} + l_{\text{sup}}}{2}$$
> 2. **Moda de Pearson (Relação Empírica):** válida para distribuições **moderadamente assimétricas** quando conhecidas a média ($\bar{x}$) e a mediana ($M_d$):
>    $$M_o = 3 \cdot M_d - 2 \cdot \bar{x}$$
> 3. **Moda de Czuber (Mais cobrada em provas):** estima a moda pela intersecção no histograma usando a frequência da classe modal ($f_{Mo}$) e das classes adjacentes ($f_{\text{ant}}$ e $f_{\text{post}}$):
>    $$M_o = l_{\text{inf}} + \left(\frac{\Delta_1}{\Delta_1 + \Delta_2}\right) \cdot h$$
>    em que:
>    - $l_{\text{inf}}$: limite inferior da classe modal;
>    - $h = l_{\text{sup}} - l_{\text{inf}}$: amplitude da classe modal;
>    - $\Delta_1 = f_{Mo} - f_{\text{ant}}$ (excesso em relação à classe anterior);
>    - $\Delta_2 = f_{Mo} - f_{\text{post}}$ (excesso em relação à classe posterior).
>    - *Forma expandida equivalente:*
>      $$M_o = l_{\text{inf}} + \left[\frac{f_{Mo} - f_{\text{ant}}}{(f_{Mo} - f_{\text{ant}}) + (f_{Mo} - f_{\text{post}})}\right] \cdot h = l_{\text{inf}} + \left[\frac{f_{Mo} - f_{\text{ant}}}{2 f_{Mo} - f_{\text{ant}} - f_{\text{post}}}\right] \cdot h$$
>    - **Casos de borda:** se a classe modal for a **1ª classe**, adota-se $f_{\text{ant}} = 0$; se for a **última classe**, adota-se $f_{\text{post}} = 0$.
> 4. **Moda de King:** método gráfico que utiliza **apenas** as frequências das classes adjacentes (ignora $f_{Mo}$):
>    $$M_o = l_{\text{inf}} + \left(\frac{f_{\text{post}}}{f_{\text{ant}} + f_{\text{post}}}\right) \cdot h$$
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 4 (Moda), p. 182–208 e 259–260.

> [!quote]- Texto literal da fonte: hipóteses de Czuber, King e amplitudes não constantes
> - **Hipótese de Czuber:** a moda divide o intervalo da classe modal em distâncias proporcionais às diferenças entre a frequência da classe modal e as frequências das classes adjacentes ($\Delta_1$ e $\Delta_2$).
> - **Hipótese de King:** a moda divide o intervalo da classe modal em distâncias inversamente proporcionais às frequências das classes adjacentes (por isso $f_{\text{post}}$ vai ao numerador).
> - **Distribuições com amplitudes não constantes ($h_i$ diferentes):** para utilizar Czuber e King, é necessário substituir as frequências absolutas ($f_i$) pelas respectivas **densidades de frequência** ($d_i = \frac{f_i}{h_i}$):
>   $$M_{o(\text{Czuber})} = l_{\text{inf}} + \left[\frac{d_{Mo} - d_{\text{ant}}}{(d_{Mo} - d_{\text{ant}}) + (d_{Mo} - d_{\text{post}})}\right] \cdot h_{Mo}$$
>   $$M_{o(\text{King})} = l_{\text{inf}} + \left(\frac{d_{\text{post}}}{d_{\text{ant}} + d_{\text{post}}}\right) \cdot h_{Mo}$$
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 4 (Moda), p. 196, 208–211 e 259–260.

> [!tip]- Lupa didática: Czuber × King e a armadilha das classes desiguais
> - **Como não confundir Czuber com King na hora da prova:**
>   - **Czuber** olha os *degraus* ($\Delta_1$ e $\Delta_2$): quanto maior o degrau da esquerda ($\Delta_1$), mais a moda se afasta da esquerda; usa $f_{Mo}$.
>   - **King** ignora $f_{Mo}$ e joga $f_{\text{post}}$ em cima: se a classe posterior for mais pesada ($f_{\text{post}}$ grande), ela "puxa" a moda para a direita ($+ \frac{f_{\text{post}}}{f_{\text{ant}} + f_{\text{post}}} h$).
> - **Armadilha mortal (amplitudes diferentes):** Se a tabela tiver uma classe com largura $20$ e frequência $80$ ($d = 4$) e outra classe com largura $5$ e frequência $75$ ($d = 15$), a classe modal **não** é a de frequência $80$, mas sim a de maior **densidade** ($d = 15$). Só após achar a classe modal pela densidade aplica-se Czuber ou King com as densidades $d_i$.
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 4 (Moda), p. 208–211.

> [!tip]- Propriedades da Moda (Robustez e Transformações Lineares)
> - **Robustez a valores extremos (*outliers*):** a moda **não** é influenciada por valores discrepantes. Ex.: $\{1, 2, 3, 3, 3, 4\}$ e $\{1, 2, 3, 3, 3, 987.631\}$ possuem exatamente a mesma moda ($M_o = 3$).
> - **Transformação linear ($y_i = a \cdot x_i + b$):**
>   - **Soma/subtração de constante ($b$):** soma ou subtrai $b$ da moda.
>   - **Multiplicação/divisão por constante ($a$):** multiplica ou divide a moda por $a$.
>   - Em resumo: $M_{o(y)} = a \cdot M_{o(x)} + b$.
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 4 (Moda), p. 256–257 · bizu Guruja `inbox/guruja-meta-20261020-1648.md`

> [!info]- Ponte do cofre: Histograma, Densidade e Assimetria
> - A regra de **densidade de frequência** ($d_i = f_i / h_i$) para classes de largura desigual é a mesma que rege a altura dos retângulos no **Histograma** em [[MATERIAS/P1 - Estatística#Apresentação de Dados]].
> - A relação empírica de Pearson ($M_o = 3 M_d - 2 \bar{x}$) é a base para classificar a **Assimetria** de uma distribuição (positiva: $\bar{x} > M_d > M_o$; negativa: $\bar{x} < M_d < M_o$) em [[MATERIAS/P1 - Estatística#Assimetria e Curtose]].


## Medidas de Dispersão
- [x] status [dom:: 1] [peso:: 0] [prova:: 1] ✅ 2026-09-26

*Fonte: Estratégia Concursos, "Resumo das Medidas de Dispersão" (ISS-BH) + LDI Estatística, Aula 5 (Medidas de Variabilidade ou Dispersão).*

As medidas de dispersão indicam **o quanto os dados se afastam** de uma medida de tendência central (geralmente a média). Dividem-se em duas famílias, e a diferença entre elas é justamente o que a banca testa com "somar/multiplicar uma constante":

| Dispersão | Medidas | Soma/subtrai constante | Multiplica/divide por k |
| --- | --- | --- | --- |
| **Absoluta** | amplitude total, amplitude interquartílica, desvio médio, variância, desvio padrão | <mark style="background:#fff88f">não altera</mark> | altera (variância por k²; demais por \|k\|) |
| **Relativa** | coeficiente de variação, variância relativa | altera | <mark style="background:#fff88f">não altera</mark> |

**Amplitude total:** $A_T = X_{\text{máx}} - X_{\text{mín}}$. Só usa os dois extremos — não olha o meio da distribuição, por isso é a mais sensível a *outlier*, tende a crescer com o tamanho da amostra e é a menos informativa das medidas de dispersão.

> [!tip]- Amplitude Interquartílica ($A_{IQ}$) e Desvio Quartílico ($D_Q$)
> - **Amplitude Interquartílica (ou Distância / Intervalo Interquartílico):** mede a dispersão dos **50% centrais** da distribuição, eliminando a influência dos extremos (*outliers*):
>   $$A_{IQ} = Q_3 - Q_1$$
> - **Desvio Quartílico (ou Amplitude Semi-interquartílica):** metade da distância interquartílica:
>   $$D_Q = \frac{Q_3 - Q_1}{2}$$
> - **Propriedades lineares:** idênticas às demais medidas absolutas — somar/subtrair constante **não altera** $A_{IQ}$ nem $D_Q$; multiplicar/dividir por $k$ multiplica ambos por $|k|$.
> - **Pegadinha clássica:** não confundir *Amplitude Interquartílica* ($Q_3 - Q_1$) com *Amplitude Semi-interquartílica / Desvio Quartílico* ($\frac{Q_3 - Q_1}{2}$).
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 5 (Medidas de Dispersão), p. 37–41.

> [!tip]- Desvio Absoluto Médio ($D_m$)
> - Como a soma simples dos desvios em relação à média é sempre nula ($\sum (x_i - \bar{x}) = 0$), o desvio médio toma o **módulo** dos desvios para impedir que sinais opostos se anulem:
>   - **Dados não agrupados:**
>     $$D_m = \frac{\sum_{i=1}^n |x_i - \bar{x}|}{n}$$
>   - **Dados agrupados (com frequência $f_i$ e $\sum f_i = n$):**
>     $$D_m = \frac{\sum_{i=1}^k |x_i - \bar{x}| \cdot f_i}{n}$$
> - Mais informativo que as amplitudes (usa todos os dados), mas o uso do módulo dificulta a manipulação algébrica, razão pela qual a variância (que eleva ao quadrado) é preferida na inferência.
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 5 (Medidas de Dispersão), p. 63–68 e 89–90.

**Variância — populacional × amostral.** A variância mede a dispersão ao quadrado em torno da média; a pegadinha de prova é sempre o **denominador**:

| | Fórmula | Denominador |
| --- | --- | --- |
| Variância **populacional** ($\sigma^2$) | $\sigma^2 = \frac{\sum_{i=1}^N (x_i - \mu)^2}{N}$ | <mark style="background:#fff88f">N</mark> (todo o conjunto) |
| Variância **amostral** ($s^2$) | $s^2 = \frac{\sum_{i=1}^n (x_i - \bar{x})^2}{n - 1}$ | <mark style="background:#fff88f">n − 1</mark> (correção de Bessel) |

> [!tip]- Fórmulas operacionais, dados agrupados e relação $s^2 \times \sigma^2$
> - **Fórmula alternativa (média dos quadrados menos quadrado da média):** evita calcular desvio por desvio quando a média é decimal:
>   $$\sigma^2 = \frac{\sum_{i=1}^N x_i^2}{N} - \mu^2 \qquad \text{e} \qquad s^2 = \frac{n}{n - 1}\left(\frac{\sum_{i=1}^n x_i^2}{n} - \bar{x}^2\right) = \frac{\sum_{i=1}^n x_i^2 - \frac{(\sum_{i=1}^n x_i)^2}{n}}{n - 1}$$
> - **Relação exata para o mesmo conjunto de $n$ números:** como $n - 1 < n$, a variância amostral é **sempre $\ge$** a populacional:
>   $$s^2 = \frac{n}{n - 1} \cdot \sigma^2 \qquad \text{e} \qquad s = \sqrt{\frac{n}{n - 1}} \cdot \sigma$$
> - **Por que $n - 1$ (graus de liberdade):** como $\sum (x_i - \bar{x}) = 0$, apenas $n - 1$ desvios são independentes (o último fica automaticamente determinado). Para amostras grandes ($n > 30$), a diferença entre $N$ e $n - 1$ torna-se desprezível.
> - **Dados agrupados (discretos com $x_i$ ou em classes com ponto médio $PM_i$):** basta multiplicar cada desvio quadrático pela sua frequência $f_i$:
>   $$\sigma^2 = \frac{\sum_{i=1}^k (x_i - \mu)^2 \cdot f_i}{N} \qquad \text{e} \qquad s^2 = \frac{\sum_{i=1}^k (x_i - \bar{x})^2 \cdot f_i}{n - 1}$$
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 5 (Medidas de Dispersão), p. 110–114 e 206–207.

**Desvio padrão** é a raiz quadrada da variância — devolve a dispersão à **mesma unidade dos dados** (a variância fica em unidade²): $\sigma = \sqrt{\sigma^2}$ (populacional), $s = \sqrt{s^2}$ (amostral). Sempre $\ge 0$; quanto mais perto de $0$, mais os dados se concentram na média (é $0$ se e somente se todos os elementos forem iguais).

<mark class="prova" style="background:rgba(0,170,170,0.28)">**Coeficiente de Variação (CV) = (desvio padrão / média) × 100%.**</mark>
$$CV = \frac{\sigma}{\mu} \times 100\% \quad (\text{pop.}) \qquad \text{ou} \qquad CV = \frac{s}{\bar{x}} \times 100\% \quad (\text{amostra})$$
É a medida de dispersão **relativa** — usada quando o enunciado pede para comparar a dispersão de **dois conjuntos com médias ou unidades diferentes**, porque variância e desvio padrão sozinhos não são comparáveis nesse caso (ex.: comparar a variabilidade de salários em reais com a de idades em anos). Leitura informal, mas cobrada como interpretação: $CV < 15\%$ = dispersão baixa · $15\%$ a $30\%$ = média · $> 30\%$ = alta (dados heterogêneos; homogêneos quando $< 30\%$). **Variância relativa:** $V_R = \frac{\sigma^2}{\mu^2} = CV^2$ (menos cobrada que o CV puro).

> [!example]- Prova anterior: IBAM 2026 · São Vicente · Q15 (gab. C · preliminar)
> **Trecho usado:** "Coeficiente de Variação (CV) = (desvio padrão / média) × 100%"
> **Como cobrou:** cálculo — equipe A: média R$ 50.000,00 e desvio-padrão R$ 7.500,00; equipe B: média R$ 60.000,00 e desvio-padrão R$ 9.000,00. CV de A = 15% e de B = 15%: a certa é "(C) I, II e III, apenas" (mesma dispersão relativa).
> **Lastro:** PDF p. 8 · [[IBAM 2026 - São Vicente - Auditor Fiscal Tributário#Q15]]

> [!tip]- Lupa: o mesmo conjunto de dados, respostas diferentes conforme população ou amostra
> **A ideia em uma frase:** trocar "população" por "amostra" no enunciado muda só o denominador (N vs n−1) — o resto da conta é igual.
>
> **Passo a passo** (conjunto {1, 2, 3, 5, 9}, exemplo ilustrativo Estratégia Concursos):
> 1. Média: x̄ = (1+2+3+5+9)/5 = 4.
> 2. Soma dos desvios ao quadrado: (1−4)² + (2−4)² + (3−4)² + (5−4)² + (9−4)² = 9+4+1+1+25 = 40.
> 3. Se {1,2,3,5,9} é a **população inteira** (N=5): variância = 40/5 = **8**; desvio padrão = √8 ≈ 2,83.
> 4. Se {1,2,3,5,9} é uma **amostra** (n=5, denominador n−1=4): variância = 40/4 = **10**; desvio padrão = √10 ≈ 3,16.
> 5. Coeficiente de variação (usando a versão amostral): CV = (3,16/4) × 100% ≈ 79% — dispersão bem alta para um conjunto tão pequeno e espalhado.
>
> **O erro clássico:** usar N no lugar de n−1 (ou o contrário) porque o enunciado não deixou claro se é população ou amostra. A IBAM costuma marcar isso de forma explícita ("foram coletados dados de uma amostra de..." × "todos os servidores do órgão") — leia essa palavra antes de bater a fórmula, e desconfie de tabelas/situações práticas que só fazem sentido lidas com atenção ao enunciado inteiro, não só aos números.

**Propriedades das medidas de dispersão** (o que a banca testa com "somando/multiplicando uma constante" em todos os valores do conjunto):
- Somar ou subtrair uma constante $k$ de todos os valores: amplitude, amplitude interquartílica, desvio médio, variância e desvio padrão **não mudam** — a dispersão continua a mesma, só desloca a régua toda.
- Multiplicar ou dividir todos os valores por uma constante $k$: a variância fica multiplicada por **$k^2$**; amplitude, $A_{IQ}$, desvio médio e desvio padrão ficam multiplicados por **$|k|$** (não $k^2$).
- Essas duas regras valem só para as medidas **absolutas**. O coeficiente de variação (relativa) faz o oposto: soma/subtração de constante **altera** o CV (muda a média sem mudar o desvio padrão), e multiplicação/divisão por constante **não altera** (desvio padrão e média mudam na mesma proporção — o $k$ cancela na divisão).

> [!info]- Ponte do cofre: Medidas Separatrizes, Boxplot e Variância
> - A **Amplitude Interquartílica ($A_{IQ} = Q_3 - Q_1$)** define a altura da caixa do **Boxplot** e a regra de detecção de *outliers* ($Q_1 - 1,5\cdot A_{IQ}$ e $Q_3 + 1,5\cdot A_{IQ}$) em [[MATERIAS/P1 - Estatística#Mediana e Separatrizes]].
> - A soma dos desvios em relação à média ser nula ($\sum (x_i - \bar{x}) = 0$) e a minimização da soma dos desvios quadráticos na média são demonstradas em [[MATERIAS/P1 - Estatística#Médias]].


## Assimetria e Curtose

> [!tip]- Momentos de uma Distribuição de Frequências ($m_t$ e $M_t$)
> Os momentos sintetizam de forma unificada as principais medidas descritivas de uma distribuição (média, variância, assimetria e curtose):
> - **Momento sobre a origem ($a = 0$) de ordem $t$:**
>   $$m_t = \frac{\sum_{i=1}^n x_i^t}{n} \implies m_1 = \frac{\sum_{i=1}^n x_i}{n} = \bar{x} \quad (\text{a própria média})$$
> - **Momento centrado (ou central, em torno da média $a = \bar{x}$) de ordem $t$:**
>   $$M_t = \frac{\sum_{i=1}^n (x_i - \bar{x})^t}{n}$$
>   - **1ª ordem ($M_1$):** sempre **$0$** ($\sum(x_i - \bar{x}) = 0$).
>   - **2ª ordem ($M_2$):** igual à **variância populacional** ($\sigma^2$).
>   - **3ª ordem ($M_3$):** mede a **Assimetria** (expoente ímpar preserva o sinal dos desvios).
>   - **4ª ordem ($M_4$):** mede a **Curtose**.
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 6 (Assimetria e Curtose), p. 3–6 e 116–117.

### Assimetria

Mede o grau de afastamento de uma distribuição unimodal em relação ao seu eixo de simetria. A **mediana ($M_d$)** situa-se sempre entre a moda (pico da curva) e a média (puxada para a cauda mais longa):

| Classificação | Cauda mais longa | Relação entre medidas | Sinal dos coeficientes ($A_{Mo}, A_{Md}, A_q, \alpha_3$) |
| --- | --- | --- | --- |
| **Simétrica** | Nenhuma (caudas iguais) | $\bar{x} = M_d = M_o$ | $= 0$ |
| **Assimétrica Positiva** (à direita) | Cauda longa à **direita** | $\bar{x} > M_d > M_o$ | $> 0$ |
| **Assimétrica Negativa** (à esquerda) | Cauda longa à **esquerda** | $\bar{x} < M_d < M_o$ | $< 0$ |

> [!tip]- Coeficientes de Assimetria (Momento, Pearson e Bowley)
> - **Coeficiente Momento de Assimetria ($\alpha_3$, 3º momento abstrato):**
>   $$\alpha_3 = \frac{M_3}{s^3}$$
> - **1º Coeficiente de Pearson ($A_{Mo}$):** usa média e moda:
>   $$A_{Mo} = \frac{\bar{x} - M_o}{s}$$
> - **2º Coeficiente de Pearson ($A_{Md}$):** substitui a moda pela relação empírica $M_o = 3 M_d - 2 \bar{x}$:
>   $$A_{Md} = \frac{3(\bar{x} - M_d)}{s}$$
> - **Intensidade da Assimetria de Pearson:**
>   - $|A| < 0,15 \implies$ assimetria **fraca**;
>   - $0,15 \le |A| \le 1 \implies$ assimetria **moderada**;
>   - $|A| > 1 \implies$ assimetria **forte**.
> - **Coeficiente Quartílico de Assimetria (Critério de Bowley, $A_q$):** robusto a *outliers* por usar apenas quartis:
>   $$A_q = \frac{(Q_3 - M_d) - (M_d - Q_1)}{Q_3 - Q_1} = \frac{Q_3 + Q_1 - 2 M_d}{Q_3 - Q_1}$$
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 6 (Assimetria e Curtose), p. 15–23.

### Curtose

Mede o grau de achatamento ou afilamento de uma distribuição em relação à **curva normal padrão** (concentração dos valores em torno do centro).

| Tipo de Curva | Forma em relação à Normal | Coeficiente Percentílico ($C_P$) | Coeficiente Momento ($\alpha_4$) |
| --- | --- | --- | --- |
| **Leptocúrtica** | Mais **alta e afilada** (forte concentração no centro) | $C_P < 0,263$ | $\alpha_4 > 3$ |
| **Mesocúrtica** | Curva **Normal padrão** | $C_P = 0,263$ | $\alpha_4 = 3$ |
| **Platicúrtica** | Mais **baixa e achatada** (fraca concentração no centro) | $C_P > 0,263$ | $\alpha_4 < 3$ |

> [!quote]- Fórmulas dos Coeficientes de Curtose
> - **Coeficiente Percentílico de Curtose ($C_P$):** quociente entre a amplitude semi-interquartílica ($D_q = \frac{Q_3 - Q_1}{2}$) e a distância entre o 90º e o 10º percentis ($P_{90} - P_{10}$ ou $D_9 - D_1$):
>   $$C_P = \frac{D_q}{P_{90} - P_{10}} = \frac{Q_3 - Q_1}{2 \cdot (P_{90} - P_{10})}$$
> - **Coeficiente Momento de Curtose ($\alpha_4$, 4º momento abstrato):**
>   $$\alpha_4 = \frac{M_4}{s^4}$$
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 6 (Assimetria e Curtose), p. 107–116.

> [!tip]- Lupa didática: a pegadinha dos sinais inversos na Curtose ($C_P \times \alpha_4$)
> - **O erro clássico:** achar que quanto maior $C_P$, mais afilada (*leptocúrtica*) é a curva — **é o oposto!**
> - **Por que são inversos:**
>   - No **Momento ($\alpha_4$)**, desvios grandes elevados à 4ª potência e concentrações nas caudas aumentam $\alpha_4$: **$\alpha_4 > 3 \implies$ Leptocúrtica**.
>   - No **Percentílico ($C_P$)**, quando a curva é afilada, $Q_1$ e $Q_3$ ficam muito próximos do centro, diminuindo o numerador ($Q_3 - Q_1$): **$C_P < 0,263 \implies$ Leptocúrtica** (e $C_P > 0,263 \implies$ Platicúrtica).
> - **Mnemônica:** no Percentílico (**P**), quem é grande ($> 0,263$) é **P**laticúrtica!
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 6 (Assimetria e Curtose), p. 111–116.

> [!info]- Ponte do cofre: Moda de Pearson e Desvio Quartílico
> - A dedução do 2º Coeficiente de Pearson ($A_{Md}$) usa diretamente a fórmula empírica da **Moda de Pearson** ($M_o = 3 M_d - 2\bar{x}$) vista em [[MATERIAS/P1 - Estatística#Moda]].
> - O numerador do Coeficiente Percentílico de Curtose ($C_P$) é a **Amplitude Semi-interquartílica / Desvio Quartílico** ($D_Q$) detalhada em [[MATERIAS/P1 - Estatística#Medidas de Dispersão]].


# - Análise Bidimensional
    
### Análise Bidimensional: Introdução, Tabelas de Dupla Entrada, Diagrama de Dispersão
- [ ] status [dom:: 2] [peso:: 2]
(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/5957?indice=1&materia=982)
        
### Coeficiente de Correlação Linear entre Dois Conjuntos de Dados
- [ ] status [dom:: 2] [peso:: 2]
(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/870?indice=1&materia=982)

*Fonte: Estratégia Concursos, "Resumo sobre Correlação Linear e Regressão" (ISS-BH).*

O **coeficiente de correlação de Pearson (r)** mede a força e o sentido da relação **linear** entre duas variáveis X e Y: **r = Cov(X,Y) / (σ_X × σ_Y)** — a covariância entre as duas, dividida pelo produto dos desvios padrão de cada uma. Sempre entre <mark style="background:#fff88f">-1 e +1</mark>.

| Valor de r | Interpretação |
| --- | --- |
| r = 1 | correlação linear positiva perfeita |
| 0 < r < 1 | correlação positiva (X e Y crescem juntos) |
| r = 0 | sem correlação **linear** (não descarta relação não linear, ex.: parábola) |
| -1 < r < 0 | correlação negativa (um cresce, o outro cai) |
| r = -1 | correlação linear negativa perfeita |

**Propriedades:** somar/subtrair uma constante de X ou Y **não muda** r (desloca a nuvem de pontos, não a forma dela). Multiplicar X ou Y por uma constante positiva **não muda** r; por uma constante **negativa**, r **inverte o sinal** (a força continua a mesma, só o sentido troca).

### Coeficiente de Correlação Ordinal de Spearman
- [ ] status [dom:: 2] [peso:: 2]
(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/1969?indice=1&materia=982)

### Regressão Linear Simples
- [ ] status [dom:: 2] [peso:: 14.0] [prova:: 2]

*Fonte: Estratégia Concursos, "Resumo sobre Correlação Linear e Regressão" (ISS-BH) — tópico "Regressão" do VINTEUM (14,0%, o maior peso individual da matéria) não tinha conteúdo no cofre até agora.*

A regressão linear simples estima **como Y varia em função de X**, <mark class="prova" style="background:rgba(0,170,170,0.28)">ajustando uma reta: **Yᵢ = α + β·Xᵢ + εᵢ**</mark>, onde α é o coeficiente **linear** (intercepto, valor de Y quando X=0), β é o coeficiente **angular** (quanto Y varia para cada unidade de X) e εᵢ é o erro/resíduo de cada ponto em relação à reta.

> [!example]- Prova anterior: IBAM 2026 · São Vicente · Q19 (gab. A · preliminar)
> **Trecho usado:** "A regressão linear simples estima como Y varia em função de X, ajustando uma reta: Yᵢ = α + β·Xᵢ + εᵢ"
> **Como cobrou:** cálculo — os pares (2, 40), (4, 52), (6, 64), (8, 76) e (10, 88) seguem y = 6x + 28: a certa é "(A) V, V, F, V" (tendência linear crescente; +12 mil a cada 2 ações; correlação positiva, não negativa).
> **Lastro:** PDF p. 10 · [[IBAM 2026 - São Vicente - Auditor Fiscal Tributário#Q19]]

**Método dos mínimos quadrados** — a reta "que melhor ajusta" é a que **minimiza a soma dos quadrados dos resíduos** (as distâncias verticais entre os pontos observados e a reta). Fórmulas dos coeficientes:
- β (angular) = Cov(X,Y) / Var(X) — covariância de X e Y dividida pela variância de X (repare a semelhança com o r de Pearson: aqui a razão não é normalizada pelos dois desvios padrão, só pelo de X).
- α (linear) = ȳ − β·x̄ — a reta sempre passa pelo ponto (x̄, ȳ), a média das duas variáveis.

**Coeficiente de determinação (R²)** — mede **<mark class="prova" style="background:rgba(0,170,170,0.28)">quanto da variação de Y o modelo explica</mark>**, de 0 a 1 (ou 0% a 100%): **R² = SQM/SQT**, soma dos quadrados do modelo dividida pela soma dos quadrados totais (SQT = SQM + SQR, sendo SQR a soma dos quadrados dos resíduos — o que o modelo **não** explica). R² = 1 → ajuste perfeito, todos os pontos na reta; R² = 0 → o modelo não explica nada da variação de Y. Numa regressão **simples** (uma só variável X), R² = r² (o quadrado do coeficiente de correlação de Pearson).

> [!tip]- Lupa: β não é o mesmo r — cuidado ao trocar as fórmulas
> **A ideia em uma frase:** r (correlação) é **simétrico** entre X e Y e sempre fica entre -1 e 1; β (coeficiente angular da regressão) **não é simétrico** (depende de qual variável é X e qual é Y) e pode assumir qualquer valor.
>
> **O erro clássico:** usar a fórmula de β (Cov/Var(X)) achando que é r, ou vice-versa — r divide pelos dois desvios padrão (σ_X e σ_Y), β divide só pela variância de X. Também é comum trocar o sinal: se r é negativo, β também é negativo (mesmo sinal sempre, mas magnitudes diferentes).

> [!example]- Prova anterior: FCC 2026 · SEFAZ-CE (Gerais) · Q19 (gab. D · preliminar)
> **Trecho usado:** "mede quanto da variação de Y o modelo explica"
> **Como cobrou:** interpretação de modelo — regressão com R² = 0,92 e erro padrão de R$ 10.000,00; o gabarito é "(D) Como as vendas declaradas estão dentro de dois erros padrão da estimativa, o auditor deve aceitar o valor sem realizar testes adicionais" (por eliminação); (B) chama de outlier um resíduo de 1 erro padrão, (C) inverte X e Y, (E) erra o r (≈ 0,96)
> **Lastro:** PDF p. 5 · [[FCC 2026 - SEFAZ-CE - Auditor Fiscal 1ª Classe (Gerais)#Q19]]

> [!warning]- Gabarito × nota
> **Gabarito:** (D), preliminar, FCC 2026 · SEFAZ-CE (Gerais) · Q19.
> **Nota:** define R² como "quanto da variação de Y o modelo explica"; não autoriza concluir que o auditor pode aceitar o valor "sem realizar testes adicionais".
> **Pendência:** conferir se o gabarito definitivo mantém a D · [[FCC 2026 - SEFAZ-CE - Auditor Fiscal 1ª Classe (Gerais)#Q19]]

### Análise Bidimensional: Outros Temas
- [ ] status [dom:: 2] [peso:: 2]
(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/5956?indice=1&materia=982)
        
## Medidas de Desigualdade e Concentração
- [ ] status [dom:: 2] [peso:: 2]
(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/3337?indice=1&materia=982)
    
## Números Índices
- [ ] status [dom:: 2] [peso:: 2]
(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/871?indice=1&materia=982)




____

Tanto o índice de Paasche quanto o de Laspeyres são dados justamente pela divisão do preço da cesta em X2 (ano de interesse) pelo preço da cesta em X0 (ano base).

Para uma comparação adequada, a cesta tem que ser exatamente a mesma. Ou seja, só podemos comparar preços se as cestas tiverem as mesmas quantidades dos mesmos produtos. Só podemos comparar uma cesta com duas maçãs e cinco bananas com outra cesta que também contenha duas maçãs e cinco bananas.
O problema é que as quantidades comercializadas, de cada uma das mercadorias (A, B e C), foram se alterando ao longo dos anos. O que fazer?

**No índice de Laspeyres, adotam-se as quantidades do período base.** *No índice de Paasche adotam-se as quantidades do período de interesse.*

![](https://cdn.tecconcursos.com.br/img/teoria/tome-nota.png)
Índice de Laspeyres: usar as quantidades do período base.

Índice de Paasche: usar as quantidades do período de interesse.

<mark style="background:rgba(163, 67, 31, 0.2)">Nenhum destes dois índices apresenta a propriedade circular.</mark>


![[Captura de Tela 2026-09-02 às 11.07.27.png|752]]



![[Captura de Tela 2026-09-02 às 11.08.37.png|814]]

**ÍNDICE DE PREÇOS DE FISHER**
É desejável que, multiplicando-se um índice de preços pelo correspondente índice de quantidades, obtenhamos o índice relativo de valor.

Já vimos que essa igualdade ocorre quando multiplicamos o relativo de preços pelo relativo de quantidades.
Contudo, essa mesma igualdade não ocorre quando multiplicamos o índice de preços de Paasche pelo índice de quantidade de Paasche.

Também não ocorre quando multiplicamos o índice de preços de Laspeyres pelo índice de quantidade de Laspeyres.

Desse modo, foi criado o índice de Fischer, que é a média geométrica entre os índices de Laspeyres e Paasche. O índice de Fischer supre esta lacuna, deixada pelos índices de Laspeyres e Paasche.

O índice de **preços** de Fischer fica:
![[Captura de Tela 2026-09-02 às 11.10.02.png]]



# Probabilidade
- [ ] status [dom:: 2] [peso:: 20.1]
## Eventos e Espaço Amostral
(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/883?indice=1&materia=882)
    
## Problemas Introdutórios de Probabilidade: Eventos Equiprováveis e Abordagem Frequentista
(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/885?indice=1&materia=882)
    
## Probabilidade Condicional
(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/886?indice=1&materia=882)
    
## Probabilidade da Intersecção
(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/887?indice=1&materia=882)

**P(A∩B) = P(A) × P(B|A)** — fórmula geral da interseção para eventos dependentes.

Exemplo (sorteio sem reposição): urna com 2 bolas vermelhas e 3 pretas, duas sorteadas sem reposição. P(1ª vermelha e 2ª preta)?
- P(A) = 2/5 (vermelha na 1ª extração)
- P(B|A) = 3/4 (preta na 2ª, restando 1 vermelha e 3 pretas de 4)
- P(A∩B) = 2/5 × 3/4 = 6/20 = 3/10

⚠️ Sem reposição, a probabilidade da 2ª extração muda conforme o resultado da 1ª — eventos dependentes exigem condicionar (P(B|A)), não multiplicar P(A) por P(B) isolados.

Generalização para n eventos, mesma lógica encadeada:
- três eventos: P(A∩B∩C) = P(A) × P(B|A) × P(C|A,B)
- quatro eventos: P(A∩B∩C∩D) = P(A) × P(B|A) × P(C|A,B) × P(D|A,B,C)

Exemplo (3 eventos): Jorge viaja a trabalho. P(avião) = 0,6 (A); dado que vai de avião, P(escala) = 0,4 (B|A); dado que faz escala, P(escala em JK) = 0,3 (C|A,B).
P(A∩B∩C) = 0,6 × 0,4 × 0,3 = 0,072 = 7,2%
    
## Probabilidade da União
(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/889?indice=1&materia=882)

**P(A∪B) = P(A) + P(B) − P(A∩B)** — probabilidade de ocorrer A **ou** B (pelo menos um dos dois). O "ou" é inclusivo: vale A sozinho, B sozinho e os dois juntos.

⚠️ Somar P(A) + P(B) conta a interseção duas vezes; por isso se subtrai P(A∩B) uma vez. Esquecer o desconto é a pegadinha clássica.

Dois casos particulares:
- **<mark class="prova" style="background:rgba(0,170,170,0.28)">Mutuamente excludentes** (A∩B = ∅, não ocorrem juntos)</mark>: P(A∩B) = 0, então P(A∪B) = P(A) + P(B).
- **Independentes**: P(A∩B) = P(A) × P(B), então P(A∪B) = P(A) + P(B) − P(A)×P(B).

> [!example]- Prova anterior: FCC 2026 · SEFAZ-GO (Básicos) · Q14 (gab. C · preliminar)
> **Trecho usado:** "Mutuamente excludentes (A∩B = ∅, não ocorrem juntos): P(A∩B) = 0, então P(A∪B) = P(A) + P(B)."
> **Como cobrou:** cálculo — A e B disjuntos, P(A∪C) = 2/3, P(B∪C) = 3/4 e P(A∪B∪C) = 11/12; a certa é "(C) 1/2"
> **Lastro:** PDF p. 5 · [[FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Básicos)#Q14]]

Exemplo (dado): A = número par = {2, 4, 6}; B = número maior que 3 = {4, 5, 6}. A∩B = {4, 6}.
P(A∪B) = 3/6 + 3/6 − 2/6 = 4/6 = 2/3

Exemplo (pesquisa): 60% leem o jornal A, 50% leem o B, 30% leem os dois.
- P(A∪B) = 0,6 + 0,5 − 0,3 = 0,8 → 80% leem pelo menos um
- P(nenhum) = 1 − 0,8 = 0,2 → 20% (atalho: o complementar de "A ou B" é "nem A nem B")

Três eventos (inclusão–exclusão, os sinais alternam):
- P(A∪B∪C) = P(A) + P(B) + P(C) − P(A∩B) − P(A∩C) − P(B∩C) + P(A∩B∩C)

Ver [[#Probabilidade da Intersecção]] (cálculo de P(A∩B)) e [[#Eventos Independentes e Eventos Mutuamente Excludentes]] (qual dos dois casos particulares usar).
    
## Eventos Independentes e Eventos Mutuamente Excludentes
(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/888?indice=1&materia=882)
    
## Probabilidade do Evento Complementar
(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/890?indice=1&materia=882)
    
## Teorema da Probabilidade Total
(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/892?indice=1&materia=882)

Serve para achar a probabilidade de um evento A <mark class="prova" style="background:rgba(0,170,170,0.28)">quando ele pode acontecer por **caminhos diferentes**</mark>, cada um com a sua probabilidade.

> [!example]- Prova anterior: FCC 2026 · SEFAZ-GO (Básicos) · Q15 (gab. A · preliminar)
> **Trecho usado:** "quando ele pode acontecer por caminhos diferentes, cada um com a sua probabilidade."
> **Como cobrou:** cálculo — árvore de chuva, trânsito e atraso; a certa é "(A) 11/48" (1/3·3/8 + 2/3·5/32)
> **Lastro:** PDF p. 5 · [[FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Básicos)#Q15]]

> [!tip]- Lupa de prova: Teorema da Probabilidade Total
> **O padrão:** o enunciado dá probabilidades condicionais em quatro caminhos (chuva e trânsito, chuva sem trânsito, sem chuva com trânsito, sem chuva sem trânsito). (padrão de 1 prova, não confirmado)
> **A armadilha:** as erradas vêm de somar só dois caminhos ou de esquecer o peso de cada ramo (1/3 e 2/3); a de 7/48 e a de 13/48 são parciais.
> **Como resolver:** monte uma linha por caminho (probabilidade do ramo × probabilidade condicional) e some; confira que os pesos do ramo somam 1.

**Condição:** os eventos B₁, B₂, …, Bₙ formam uma **partição** do espaço amostral: são mutuamente excludentes e juntos cobrem tudo, então **P(B₁) + … + P(Bₙ) = 1**.

**P(A) = P(B₁)×P(A|B₁) + P(B₂)×P(A|B₂) + … + P(Bₙ)×P(A|Bₙ)**

Em palavras: percorra cada caminho, multiplique a probabilidade de entrar nele pela probabilidade de A dentro dele (é a [[#Probabilidade da Intersecção]], P(Bᵢ∩A)) e some os caminhos. Na árvore de probabilidades, cada ramo é um produto e a resposta é a soma dos ramos que terminam em A.

Exemplo (fábrica): as máquinas X, Y e Z produzem 50%, 30% e 20% das peças, com 2%, 3% e 5% de defeito. P(peça defeituosa)?
- X: 0,50 × 0,02 = 0,010
- Y: 0,30 × 0,03 = 0,009
- Z: 0,20 × 0,05 = 0,010
- P(defeito) = 0,010 + 0,009 + 0,010 = 0,029 = **2,9%**

⚠️ Antes de aplicar, confira se os P(Bᵢ) somam 100%. Se os caminhos não cobrem tudo, falta um ramo e a conta sai menor.

⚠️ Não confundir com Bayes. A probabilidade total pergunta "qual a chance de A?" e a resposta é a soma acima. Bayes pergunta "sabendo que A ocorreu, qual a chance de ter vindo de Bᵢ?" e usa a probabilidade total como denominador. No exemplo, P(Z | defeito) = 0,010 / 0,029 ≈ 34,5%. Ver [[#Teorema de Bayes]].
    
## Teorema de Bayes
(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/891?indice=1&materia=882)
    
## Cálculo de Probabilidades Usando Análise Combinatória
(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/893?indice=1&materia=882)

**<mark class="prova" style="background:rgba(0,170,170,0.28)">P = casos favoráveis / casos possíveis</mark>**, <mark style="background:rgba(255,0,0,0.25)">contando os dois por combinação quando a ordem não importa</mark>. As fórmulas de contagem estão em [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]].

> [!example]- Prova anterior: FCC 2026 · ISS Manaus (Gerais) · Q25 (gab. C · preliminar)
> **Trecho usado:** "P = casos favoráveis / casos possíveis, contando os dois por combinação quando a ordem não importa. As fórmulas de contagem estão em P1 -…"
> **Como cobrou:** cálculo — 5 relatórios, 2 com erro, os dois primeiros revisados; a certa é "(C) 0,10"
> **Lastro:** PDF p. 7 · [[FCC 2026 - ISS Manaus - AFTM (Gerais)#Q25]]

Exemplo: urna com 2 bolas vermelhas e 3 pretas; sorteiam-se 2 de uma vez. P(as duas pretas) = C(3,2) / C(5,2) = 3 / 10. Confere com o cálculo em cascata da [[#Probabilidade da Intersecção]]: 3/5 × 2/4 = 3/10.
    
## Cálculo de Probabilidade a Partir de Áreas
(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/9328?indice=1&materia=882)

---

# Distribuições Discretas
- [ ] status [dom:: 2] [peso:: 9.3] [prova:: 3]

*Fonte: Estratégia Concursos, "Resumo das Distribuições Discretas" (ISS-BH) — seção nova; o cofre não tinha nada sobre distribuições de probabilidade além do que está em Probabilidade (acima).*

Variável aleatória **discreta** assume valores **enumeráveis** (contagem: 0, 1, 2, 3…). O que a banca testa, além das fórmulas, é **reconhecer no enunciado qual distribuição se aplica** — a palavra-chave que aparece no texto é a pista.

| Distribuição | Quando usar (palavra-chave do enunciado) | P(X=k) | E(X) | V(X) |
| --- | --- | --- | --- | --- |
| **Bernoulli** | um único ensaio, sucesso/fracasso | P(1)=p, P(0)=q | p | p·q |
| **Binomial** | n ensaios **independentes**, **com reposição**, mesma probabilidade p | C(n,k)·pᵏ·q^(n-k) | n·p | n·p·q |
| **Geométrica** | nº de ensaios **até o 1º sucesso** | q^(k-1)·p | 1/p | q/p² |
| **Hipergeométrica** | seleção **sem reposição** de população **finita** (N itens, S "sucessos") | [C(S,k)·C(N-S,n-k)] / C(N,n) | n·S/N | — |
| **Poisson** | nº de eventos **num intervalo fixo** (tempo/espaço), taxa média λ conhecida, sem n definido | e^(-λ)·λᵏ/k! | λ | λ |
| **Uniforme discreta** | todos os valores de a a b <mark style="background:rgba(255,0,0,0.25)">**igualmente prováveis**</mark> | 1/(b-a+1) | (a+b)/2 | [(b-a+1)²-1]/12 |

> [!example]- Prova anterior: FCC 2026 · ISS Manaus (Gerais) · Q20 (gab. E · preliminar) e FCC 2026 · SEFAZ-CE (Gerais) · Q18 (gab. C · preliminar) e FCC 2026 · SEFAZ-MT (FTE, Gerais e Básicos) · Q65 (gab. D · preliminar)
> **Trecho usado:** "Poisson | nº de eventos num intervalo fixo (tempo/espaço), taxa média λ conhecida, sem n definido"
> **Q20 (ISS Manaus, 2026) — como cobrou:** cálculo — Poisson λ = 3, "crítico" com 4 ou mais, primeiro crítico na 3ª hora; a certa é "(E) 0,1479"; a (D) para em P(X ≥ 4) = 0,35
> **Como cobrou:** cálculo — Poisson com média de 10 processos por turno e filtro de 20% de urgentes (exatamente três processos, dois urgentes); a certa é "(C) 16 × e^−10" (P(N=3) × C(3,2)·0,2²·0,8)
> **Como cobrou:** cálculo — Poisson com média de 2 fraudes por mês; a certa é «(D) 1 − e⁻²»
> **Lastro:** Q20: PDF p. 6 · [[FCC 2026 - ISS Manaus - AFTM (Gerais)#Q20]] · PDF p. 5 · [[FCC 2026 - SEFAZ-CE - Auditor Fiscal 1ª Classe (Gerais)#Q18]] · PDF p. 18 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Gerais e Básicos)#Q65]]

> [!example]- Prova anterior: FCC 2026 · ISS Manaus (Gerais) · Q19 (gab. D · preliminar)
> **Trecho usado:** "Binomial | n ensaios independentes, com reposição, mesma probabilidade p | C(n,k)·pᵏ·q^(n-k) | n·p | n·p·q"
> **Como cobrou:** cálculo — 4 requisições, p = 10%, exatamente 2 com erro; a certa é "(D) 0,0486"; a (C) desloca a vírgula
> **Lastro:** PDF p. 6 · [[FCC 2026 - ISS Manaus - AFTM (Gerais)#Q19]]

(q = 1-p em todas as linhas que usam q.)

**Poisson como limite da Binomial:** <mark style="background:rgba(255,0,0,0.25)">quando n é muito grande e p é muito pequeno</mark> (evento raro), mantendo n·p = λ constante, a Binomial se aproxima da Poisson — é por isso que Poisson não tem "número de tentativas" explícito, só a taxa média λ.

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q29 (gab. C · preliminar)
> **Trecho usado:** "Poisson como limite da Binomial: quando n é muito grande e p é muito pequeno"
> **Como cobrou:** conceito — a certa é «(C) … Distribuição Binomial, com parâmetros n = 500 e p = 0,02, … aproximado pela Distribuição de Poisson, com parâmetro λ = n·p = 10»; (E) usa a binomial para o tempo até o primeiro sucesso
> **Lastro:** PDF p. 6 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q29]]

> [!tip]- Lupa: qual distribuição usar — o teste da "reposição" e do "intervalo"
> **A ideia em uma frase:** primeiro pergunte "tem número fixo de tentativas ou é uma taxa por intervalo?"; se tem tentativas fixas, pergunte "é com ou sem reposição".
>
> **Passo a passo de decisão:**
> 1. O enunciado fala em **taxa média por intervalo de tempo/espaço** ("em média 3 clientes por hora", "2 defeitos por metro") sem número máximo de ocorrências? → **Poisson**.
> 2. Tem um número fixo de tentativas (n) e cada uma é sucesso/fracasso? Vá para o passo 3.
> 3. As tentativas são **independentes** (com reposição, ou população tão grande que reposição não importa)? → **Binomial**. São **sem reposição** de um grupo pequeno e finito? → **Hipergeométrica**.
> 4. A pergunta é "quantas tentativas até o primeiro sucesso"? → **Geométrica**.
>
> **O erro clássico:** aplicar Binomial num sorteio <mark style="background:rgba(255,0,0,0.25)">**sem reposição** de uma amostra pequena</mark> (é Hipergeométrica) — quando N é muito maior que n, a diferença entre repor ou não é desprezível e a banca pode aceitar a aproximação binomial, mas se N e n forem próximos, o erro é grosseiro. Outro erro: esquecer que <mark style="background:rgba(255,0,0,0.25)">**Poisson tem sempre E(X) = V(X) = λ**</mark> — se a questão der médias e variâncias diferentes chamando de Poisson, ou o enunciado está mal formulado ou a resposta é "não é Poisson".

> [!warning]- 🎯 Meus erros neste heading (12/11/2026) — reconhecer a distribuição
> **O que eu troquei (P19, P21, P22):** usei o **N do lote** como número de ensaios (n é quantas eu tiro), li **contagem total** como **espera até o 1º sucesso**, chamei de binomial um **sorteio único equiprovável** e dei à Poisson a variância da exponencial (1/λ).
> **As três perguntas, nesta ordem:** tem número fixo de tentativas? (não → **Poisson**, taxa por intervalo) → as tentativas repõem? (sim → **binomial**; não → **hipergeométrica**) → a pergunta é "quantas até o 1º sucesso"? (**geométrica**). Um sorteio com todos os valores de a a b igualmente prováveis é **uniforme discreta** — não passa pelas perguntas.
> **Os números que eu troquei:** na hipergeométrica E(X) = **n·S/N**; na Poisson **E = V = λ**, então desvio padrão = **√λ**; na exponencial (vizinho `# Distribuições Contínuas`) média **1/λ** e variância **1/λ²**.
> **Ainda sem item:** Bernoulli e a variância da hipergeométrica.
>
> > [!example]- 📊 Gráfico: binomial(n = 20; p = 0,20) e Poisson(λ = n·p = 4)
> > ![[Grafico - binomial x Poisson.png]]


---

# Distribuições Contínuas
- [ ] status [dom:: 2] [peso:: 9.9] [prova:: 1]

*Fonte: Estratégia Concursos, "Resumo das Variáveis Aleatórias Contínuas" (ISS-BH).*

Variável aleatória **contínua** assume qualquer valor dentro de um intervalo (não dá pra enumerar). Usa **função densidade de probabilidade (f.d.p.)** em vez da função de probabilidade discreta — a f.d.p. nunca é negativa e a **área total sob a curva vale 1 (100%)**. Consequência importante: **P(X = um valor exato) = 0** sempre; só faz sentido calcular P(a < X < b), a área entre dois pontos.

**Uniforme contínua:** f(x) = 1/(b-a) para a≤x≤b (densidade constante — mesma "altura" em todo o intervalo). E(X) = (a+b)/2, V(X) = (b-a)²/12. Probabilidade de um sub-intervalo = proporção do comprimento (ex.: X uniforme em [0,50], P(X>20) = 30/50 = 0,6).

**Exponencial:** f(x) = λ·e^(-λx), x≥0; F(x) = 1 - e^(-λx) (função acumulada). E(X) = 1/λ, V(X) = 1/λ². <mark class="prova" style="background:rgba(0,170,170,0.28)">Modela **tempo até o próximo evento**</mark> (fila, falha de equipamento). Liga direto com a Poisson: se o número de eventos por intervalo segue Poisson(λ), o **tempo entre eventos** segue Exponencial(λ) — mesma taxa λ, duas perguntas diferentes (quantos eventos × quanto tempo até o próximo).

> [!example]- Prova anterior: FCC 2026 · SEFAZ-GO (Básicos) · Q11 (gab. E · preliminar)
> **Trecho usado:** "Modela tempo até o próximo evento (fila, falha de equipamento). Liga direto com a Poisson: se o número de eventos por intervalo segue Poisson(λ), o…"
> **Como cobrou:** conceito — componente que já funciona 500 horas, com vida exponencial; a certa é "(E) é exatamente a mesma, pois a distribuição assume que a chance de falha futura não depende do tempo que já passou". A nota traz a exponencial (tempo até o próximo evento), não a falta de memória; as erradas falam em tempo máximo fixo (A), desgaste (C) e qualidade (D)
> **Lastro:** PDF p. 4 · [[FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Básicos)#Q11]]

**Normal (Gaussiana):** a distribuição contínua mais cobrada em prova. Simétrica em torno da média μ, parametrizada por μ e σ² (ou σ).

**Padronização:** <mark style="background:rgba(255,0,0,0.25)">Z = (X - μ) / σ</mark> transforma qualquer normal em **normal padrão** N(0,1), a única que está tabelada (é assim que se calcula qualquer probabilidade normal na prova — sempre padroniza primeiro, depois consulta a tabela ou usa o Z dado pelo enunciado).

**Regra empírica (68-95-99,7):** aproximadamente 68% dos dados caem em μ±1σ; <mark style="background:rgba(255,0,0,0.25)">95% em μ±2σ</mark>; 99,7% em μ±3σ.

> [!tip]- Lupa: padronizar e ler o resultado (exemplo ilustrativo)
> **A ideia em uma frase:** toda questão de normal se resolve em dois passos — padronizar (achar Z) e depois olhar a tabela (ou usar o Z que a própria questão fornece).
>
> **Passo a passo** (nota média μ=6,5, variância=4; aprovam os 10% com melhor nota):
> 1. Desvio padrão: σ = √variância = √4 = 2 (⚠️ a banca costuma dar **variância**, não desvio padrão — tirar a raiz antes de usar Z).
> 2. Os 10% melhores correspondem ao percentil 90; a tabela normal padrão dá z ≈ 1,28 (arredondado a 1,3 em bancas que só tabelam 1 casa).
> 3. Despadronizar: nota mínima = μ + z·σ = 6,5 + 1,3×2 = **9,1**.
>
> **O erro clássico:** usar variância (σ²) no lugar de desvio padrão (σ) direto na fórmula de Z — Z = (X-μ)/σ, nunca /σ². Outro erro: esquecer que a tabela normal padrão geralmente só dá a área de 0 até Z (metade da curva) — para P(X>valor) ou P(a<X<b) é preciso somar/subtrair 0,5 (metade da curva) conforme o caso, olhando o desenho antes de decidir a conta.

---

# Amostragem e Intervalos de Confiança
- [ ] status [dom:: 2] [peso:: 7.6] [prova:: 3]

*Fonte: Estratégia Concursos, "Resumo sobre Distribuição Amostral" (ISS-BH), mais fórmulas-padrão de intervalo de confiança.*

**Distribuição amostral da média:** se tiramos várias amostras de tamanho n de uma população com média μ e variância σ², a média de cada amostra (x̄) também é uma variável aleatória, com **E(X̄) = μ** e **Var(X̄) = σ²/n** (população infinita, ou amostragem com reposição) — o **erro padrão** da média é √(σ²/n) = σ/√n. Quanto maior n, menor a dispersão de x̄ em torno de μ.

**Teorema Central do Limite (TCL):** para n **suficientemente grande** (regra prática: n≥30), a distribuição amostral da média se aproxima de uma **Normal**, mesmo que a população original não seja normal. É o TCL que autoriza usar Z (em vez de outra distribuição) em praticamente qualquer teste/IC com amostra grande.

**Distribuição amostral da proporção:** E(p̂) = p, Var(p̂) = p(1-p)/n — mesma lógica da média, aplicada a uma proporção amostral.

**Intervalo de Confiança (IC) para a média:**
- σ **conhecido** (ou n≥30, usando s no lugar de σ pelo TCL): **<mark class="prova" style="background:rgba(0,170,170,0.28)">IC = x̄ ± z_(α/2) · (σ/√n)</mark>**
- σ **desconhecido** e n<30 (população normal): **IC = x̄ ± t_(α/2, n-1) · (s/√n)**, com n-1 graus de liberdade

> [!example]- Prova anterior: FCC 2026 · ISS Manaus (Gerais) · Q24 (gab. C · preliminar)
> **Trecho usado:** "σ conhecido (ou n≥30, usando s no lugar de σ pelo TCL): IC = x̄ ± z(α/2) · (σ/√n)"
> **Como cobrou:** cálculo — n = 400, x̄ = 100, σ = 20, z = 1,96; a certa é "(C) [98,04; 101,96]"; a (A) dobra a margem
> **Lastro:** PDF p. 7 · [[FCC 2026 - ISS Manaus - AFTM (Gerais)#Q24]]

<mark class="prova" style="background:rgba(0,170,170,0.28)">**Margem de erro** = a metade do intervalo</mark> = z_(α/2)·(σ/√n) (ou o termo equivalente com t).

> [!example]- Prova anterior: FCC 2026 · SEFAZ-GO (Básicos) · Q12 (gab. D · preliminar) e FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q30 (gab. D · preliminar)
> **Trecho usado:** "Margem de erro = a metade do intervalo = z_(α/2)·(σ/√n) (ou o termo equivalente com t)."
> **Como cobrou:** cálculo — menor tamanho de amostra para estimar uma proporção com erro menor que 2% e confiança de 90% (Z = 1,64); a certa é "(D) 1681" (n = z²·p(1−p)/e² com p = 0,5). A nota traz a margem de erro, não o isolamento do n
> **Como cobrou:** conceito — a certa é «(D) aumentar o tamanho da amostra … sem precisar abrir mão de um nível de confiança elevado»; (C) reduz a confiança de 99% para 90%
> **Lastro:** PDF p. 4 · [[FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Básicos)#Q12]] · PDF p. 6 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q30]]

**IC para proporção:** p̂ ± z_(α/2) · √[p̂(1-p̂)/n]

**Valores de z tabelados (decorar, caem direto em prova):**

| Nível de confiança | α | z_(α/2) |
| --- | --- | --- |
| 90% | 0,10 | 1,645 |
| 95% | 0,05 | 1,96 |
| 99% | 0,01 | 2,576 |

> [!tip]- Lupa: mais confiança não é de graça — a troca entre confiança e precisão
> **A ideia em uma frase:** aumentar n **encolhe** o intervalo (mais preciso); aumentar o nível de confiança (95%→99%) **alarga** o intervalo (menos preciso) — são efeitos opostos, e a banca gosta de misturar os dois numa mesma questão.
>
> **O erro clássico:** achar que 95% de confiança significa "95% de chance de o parâmetro estar dentro **deste** intervalo calculado". Tecnicamente errado: o parâmetro populacional é **fixo** (não é aleatório); o que varia é o intervalo, que muda a cada amostra nova. A leitura correta (frequentista): se o processo de amostragem fosse repetido muitas vezes, **95% dos intervalos construídos** conteriam o verdadeiro parâmetro. É sutil, mas é exatamente esse tipo de frase que a banca usa para testar (V/F) se o candidato decorou a fórmula sem entender o conceito.

---

# Testes de Hipóteses
- [ ] status [dom:: 2] [peso:: 9.9] [prova:: 3]

*Fonte: Estratégia Concursos, "Resumo sobre Teste de Hipóteses" (ISS-BH) — seção nova, era o principal ponto de dificuldade relatado.*

**A ideia central:** parte de uma afirmação sobre um parâmetro populacional (**H0**) e usa os dados de uma amostra para decidir se há evidência estatística suficiente para **rejeitá-la**.

**H0 (hipótese nula):** <mark class="prova" style="background:rgba(0,170,170,0.28)">a afirmação testada, assumida verdadeira até prova em contrário</mark> — geralmente vem com "=", "≤" ou "≥".
**H1 (hipótese alternativa):** o que se aceita **se** H0 for rejeitada — é a negação de H0, com "≠", "<" ou ">".

> [!example]- Prova anterior: FCC 2026 · SEFAZ-CE (Gerais) · Q22 (gab. E · preliminar)
> **Trecho usado:** "a afirmação testada, assumida verdadeira até prova em contrário"
> **Como cobrou:** conceito — H0 do teste "no máximo, 2 segundos"; "(A) A hipótese nula deve ser definida como o tempo médio de resposta sendo maior do que 2 segundos" inverte H0; a certa é "(E) O Erro Tipo I ocorreria se o auditor concluísse que o sistema é lento… quando na verdade o sistema opera dentro do tempo prometido"
> **Lastro:** PDF p. 6 · [[FCC 2026 - SEFAZ-CE - Auditor Fiscal 1ª Classe (Gerais)#Q22]]

**Tipos de teste, conforme H1** (a palavra do enunciado que define o tipo):

| Tipo | H1 | Região crítica |
| --- | --- | --- |
| Bilateral | parâmetro **≠** valor | nas duas pontas da distribuição |
| Unilateral à direita | parâmetro **>** valor | só na cauda direita |
| Unilateral à esquerda | parâmetro **<** valor | só na cauda esquerda |

**Tabela dos dois erros possíveis:**

| | H0 verdadeira | H0 falsa |
| --- | --- | --- |
| **Rejeitar H0** | <mark style="background:rgba(255,0,0,0.25)">Erro Tipo I (α)</mark> | decisão correta |
| **Não rejeitar H0** | decisão correta | <mark style="background:rgba(255,0,0,0.25)">Erro Tipo II (β)</mark> |

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Gerais e Básicos) · Q61 (gab. A · preliminar)
> **Trecho usado:** "Rejeitar H0 Erro Tipo I (α) decisão correta"
> **Como cobrou:** conceito — a certa é «(A) concluir que a política reduziu a inadimplência, quando na verdade ela não produziu efeito algum»; (C) e (E) descrevem o erro tipo II
> **Lastro:** PDF p. 18 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Gerais e Básicos)#Q61]]

**α (nível de significância)** = P(erro tipo I) = probabilidade de rejeitar H0 sendo ela verdadeira. Fixado **antes** de olhar a amostra (valores usuais: 5% e 1%).
**β** = P(erro tipo II) = <mark class="prova" style="background:rgba(0,170,170,0.28)">probabilidade de não rejeitar H0 sendo ela falsa</mark>. <mark style="background:rgba(255,0,0,0.25)">**Potência do teste = 1-β**</mark> = probabilidade de rejeitar H0 corretamente quando ela é de fato falsa.

> [!example]- Prova anterior: FCC 2026 · SEFAZ-GO (Básicos) · Q16 (gab. C · preliminar)
> **Trecho usado:** "probabilidade de não rejeitar H0 sendo ela falsa. Potência do teste = 1-β = probabilidade de rejeitar H0 corretamente quando ela é de fato falsa."
> **Como cobrou:** cálculo — erro tipo II de um teste (rejeita H0: p = 1/2 com 3 caras ou 3 coroas) quando p = 2/3; a certa é "(C) 2/3" (β = 1 − 1/3)
> **Lastro:** PDF p. 5 · [[FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Básicos)#Q16]]

⚠️ α e β **não** têm relação direta simples (não somam 1) — para n fixo, reduzir um tende a aumentar o outro; a forma de reduzir os dois ao mesmo tempo é **aumentar o tamanho da amostra**.

**Estatística de teste para a média** (mesma lógica do IC, "de trás para frente"):
- σ conhecido (ou n≥30, usa s): **Z = (x̄ - μ) / (σ/√n)**
- σ desconhecido e n<30: **t = (x̄ - μ) / (s/√n)**, com n-1 graus de liberdade

**Estatística de teste para proporção:** Z = (p̂ - p) / √[p(1-p)/n]

**p-valor:** probabilidade de obter uma estatística de teste **igual ou mais extrema** que a observada, assumindo H0 verdadeira. Regra de decisão equivalente à comparação com o valor crítico: **p-valor < α → rejeita H0**; **p-valor ≥ α → não rejeita H0**.

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q27 (gab. E · preliminar)
> **Trecho usado:** "p-valor: probabilidade de obter uma estatística de teste igual ou mais extrema que a observada, assumindo H0 verdadeira"
> **Como cobrou:** conceito — a certa é «(E) a hipótese nula (H₀) é a afirmação de "não irregularidade" … o Erro Tipo I ocorre ao acusar indevidamente um contribuinte»; (C) inverte H₀ e H₁ e (D) diz que o p-valor é a probabilidade de inocência
> **Lastro:** PDF p. 6 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q27]]

**Passo a passo padrão de resolução:**
1. Escrever H0 e H1 a partir do enunciado (a palavra-chave — "igual", "maior", "diferente" — define o tipo de teste).
2. Fixar α (o nível de significância, normalmente dado na questão).
3. Calcular a estatística de teste (Z ou t) com os dados da amostra.
4. Comparar com o valor crítico tabelado (de acordo com α e o tipo de teste) **ou** comparar o p-valor com α.
5. Decidir: estatística dentro da região crítica (ou p-valor < α) → **rejeita H0**. Fora (ou p-valor ≥ α) → **não rejeita H0** — nunca "aceita H0"; é só "não há evidência suficiente para rejeitar".

> [!tip]- Lupa: um teste de hipóteses inteiro, do enunciado à decisão
> **A ideia em uma frase:** o teste é sempre a mesma sequência de 5 passos — só muda se usa Z ou t, e se a região crítica é de um lado só ou dos dois.
>
> **Passo a passo** (exemplo ilustrativo): um órgão afirma que o tempo médio de atendimento é de 10 minutos. Um auditor suspeita que na prática é **maior** que isso. Colhe uma amostra de n=36 atendimentos: x̄=10,8 min, desvio padrão amostral s=2,4 min. Usa α=5%.
> 1. **H0:** μ = 10 · **H1:** μ > 10 → teste **unilateral à direita** (a suspeita é "maior que").
> 2. n=36 ≥ 30 → pelo TCL, usa **Z** mesmo sem conhecer o σ populacional (usa s no lugar de σ).
> 3. Z = (10,8 − 10) / (2,4/√36) = 0,8 / (2,4/6) = 0,8 / 0,4 = **2,0**.
> 4. Valor crítico para α=5%, unilateral à direita: **z_crítico = 1,645** (tabelado — decorar junto com os valores do IC). Z calculado (2,0) > z crítico (1,645) → está dentro da região crítica.
> 5. **Rejeita H0** — há evidência estatística, a 5% de significância, de que o tempo médio de atendimento é maior que 10 minutos.
>
> **O erro clássico:** montar teste bilateral quando o enunciado pede unilateral, ou o contrário — quem decide é a palavra em H1 ("diferente de" → bilateral; "maior/menor que" → unilateral). Segundo erro comum: no teste bilateral, usar z_(α) em vez de **z_(α/2)** no valor crítico (o α se divide entre as duas caudas). Terceiro erro: trocar Z por t (ou o contrário) — decida **antes** de calcular, olhando se σ é conhecido e se n≥30.
>
> **Ponte com IC:** o intervalo de confiança (1-α) em torno do parâmetro corresponde à região de **não rejeição** de um teste **bilateral** com o mesmo α — se o valor de H0 cai **fora** do IC, o teste bilateral equivalente rejeitaria H0. É um atalho útil quando a questão já deu o IC pronto e só pergunta se "rejeitaria H0" para um valor específico.

> [!warning]- 🎯 Meus erros neste heading (12/11/2026) — os quatro números do teste
> **O que eu troquei (P16–P17):** chamei de **tipo I** o caso "não rejeitar H0 falsa" — que é **tipo II** — e troquei **potência** por **p-valor**. O mesmo nó voltou duas vezes no dia e só fechou no P18 (3/3, tudo com certeza).
> **A régua:** o erro se nomeia pelo par **decisão + estado real do mundo**, nunca pelo que "deveria ter sido feito". A banca escreve o caso como narrativa justamente para tirar a pista do verbo.
>
> > [!example]- 📊 Quadro: decisão × estado real
> > | Decisão | H0 verdadeira | H0 falsa |
> > | --- | --- | --- |
> > | **Rejeitar H0** | erro tipo I (α) | acerto — potência (1 − β) |
> > | **Não rejeitar H0** | acerto (1 − α) | **erro tipo II** (β) |
>
> **Os quatro números:** α = P(rejeitar H0 verdadeira), fixado **antes** de olhar a amostra; β = P(não rejeitar H0 falsa); **potência = 1 − β**; **p-valor** = P(estatística igual ou mais extrema que a observada, sob H0), calculado com a amostra. Aumentar n reduz α e β ao mesmo tempo; α e β não somam 1.
>
> **Ainda sem item neste heading:** estatística de teste **Z × t** e **teste para proporção**.
>
> > [!example]- 📊 Gráfico: as regiões críticas (bilateral × unilateral)
> > ![[Grafico - regioes criticas.png]]
>
> > [!example]- 📊 Gráfico: α, β e potência na mesma figura
> > ![[Grafico - alfa beta potencia.png]]

