---
disciplina: Estatística
bloco: Mat. Fin./Estat./RLM
revisado:
prova: I
peso: 1
pontos: 3
pontos_2023: 6
origem: BA 2019 · CE 2026 (com Mat. Financeira e RL)
prioridade: importante
pontos_rs: 14
peso_rs: 2
prioridade_rs: importante
prova_rs: I
foco: RFB 2023 (FGV) · desde 2026-12-05
cssclasses:
  - estudo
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

> **Edital RFB 2026 (FGV): Raciocínio Lógico e Estatística somam 6 questões · peso 1 (Módulo I); esta nota conta 3 pontos**

Matéria de acúmulo lento para poucos pontos: priorize o que a FGV já cobrou.

---

> [!info]- Como preencher
> Cada `- [ ]` é um tópico. Ajuste `[dom:: N]` de 0 a 5 ao estudar; acrescente `[rev:: AAAA-MM-DD]` para
> o painel te cobrar. Escreva o conteúdo logo abaixo do cabeçalho do tópico, no formato que quiser.


# Bloco A: Estatística Descritiva

**A ideia em uma frase:** resumir os dados é escolher uma medida: a <mark style="background:#fff88f">média zera a soma dos desvios e minimiza os quadrados</mark>; a mediana minimiza os módulos.

**1. De onde vem a medida: amostra ou população**

><font color="#00b050">A questão traz dois conceitos fundamentais referentes à amostras e populações:  </font>
- **estatística** é <mark style="background:rgba(255,0,0,0.25)">qualquer medida descritiva dos dados coletados de uma</mark> _amostra_. Por exemplo, média amostral, variância amostral e mediana amostral são estatísticas;
- **parâmetro** é uma medida de uma _população_: média populacional, variância populacional e mediana populacional são exemplos de parâmetros.

**2. Os desvios em torno da média e da mediana**

**Independentemente da assimetria**, a soma dos desvios quadrados é mínima quando feita com relação à **média aritmética da amostra**. Ou seja, o menor valor de ∑ni=1(xi−m)2 ocorre quando m=x¯.
Assim, independente se moda < mediana < média, a resposta continua sendo a média aritmética.
Vale notar duas outras importantes relações:
- a soma dos desvios **absolutos** é minimizada na **<font color="#f79646"><mark style="background:#fdbfff">mediana</mark></font>**: ∑ni=1|xi−md|
- a soma dos desvios com relação à **<mark style="background:#fff88f">média</mark>** é, por construção, sempre zero: ∑ni=1(xi−x¯)=0.

***Desvio absoluto médio = basicamente iremos calcular a média e subtrair cada elemento do rol pela média. Como trata do desvio absoluto, iremos considerar os valores em módulo. Basta somá-los e dividir por ‘n’, que é o número de elementos do rol.**
**Média = (5 + 6 + 6 + 7 + 7 + 8 + 8 + 9 + 9 + 10)/10 = 7,5**
**DAM = |5-7,5| + |6-7,5|+ |6-7,5|+ |7-7,5|+ |7-7,5|+ |8-7,5|+ |8-7,5|+ |9-7,5| + |9-7,5| + |10-7,5| / 10 = (2,5 + 1,5 + 1,5 + 0,5 + 0,5 + 0,5 + 0,5 + 1,5 + 1,5 + 2,5) / 10 = 13 / 10 = 1,3**

**3. Os gráficos: dispersão e box plot**

**Correto:** Visualiza a relação (por exemplo, correlação linear) entre dois atributos.

![[Pasted image 20260813143948.png|348]]

<center><p align="left"></p>BOX PLOT</center>

![[Pasted image 20260813151710.png|567]]![[Pasted image 20260813151730.png|605]]

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Gerais e Básicos) · Q63 (gab. E · preliminar)
> **Trecho usado:** "a soma dos desvios quadrados é mínima quando feita com relação à média aritmética da amostra"
> **Como cobrou:** conceito — a certa é «(E) a média aritmética da amostra»; a condição moda < mediana < média é isca
> **Lastro:** PDF p. 18 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Gerais e Básicos)#Q63]]

## Conceitos iniciais, variáveis e séries

**A ideia em uma frase:** antes de qualquer conta, identifique <mark style="background:#fff88f">de onde vêm os dados</mark> (população ou amostra) e de que tipo é a variável, porque é o tipo que diz se há ordem, distância e zero absoluto.

**1. O vocabulário básico**

> [!tip]- Bizu do Guruja: população, amostra, amostragem e censo
> - **População:** é tudo. **Amostra:** parte da população. **Amostragem:** análise da amostra para saber o comportamento da população. **Censo:** considera todos os elementos da população.
> - ⚠️ Amostra não é amostragem. (Ponte: a distinção estatística × parâmetro, no início do Bloco A, é o mesmo par população × amostra.)
> **Lastro:** bizu Guruja, atividade ESTAT.3749.107576 (Bloco A: Estatística Descritiva) · `inbox/guruja-meta-20261020-1648.md`

> [!tip]- Ramos da Estatística, Método Estatístico e Rol (Aula 1)
> - **Os 3 ramos:** **Descritiva (ou dedutiva)** (coleta, organiza e resume dados); **Probabilística** (modela incerteza); **Inferencial (ou indutiva)** (generaliza conclusões da amostra para a população com margem de erro).
> - **Método Experimental × Método Estatístico:** o experimental mantém todas as causas constantes variando apenas uma; o estatístico admite variação simultânea de múltiplos fatores e isola efeitos via dados.
> - **Dados brutos × Rol:** dados brutos são os valores na ordem original de coleta; **rol** é o conjunto após **ordenação** crescente ou decrescente (obrigatório antes de calcular mediana e separatrizes).
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 1 (Apresentação de Dados), p. 242–244.

**2. As variáveis e as escalas de medida**

> [!tip]- Bizu do Guruja: variáveis estatísticas
> - **Quantitativa** (tem valor numérico): **discreta** (há saltos entre os valores, em geral inteiros; ex.: idades) ou **contínua** (sem saltos, infinitos valores; ex.: temperaturas).
> - **Qualitativa** (sem valor numérico): **ordinal** (há ordem ou hierarquia; ex.: patentes militares) ou **nominal** (sem ordem).
> - O bizu avisa que as bancas gostam de cobrar a diferença entre discreta e contínua.
> **Lastro:** bizu Guruja, atividade ESTAT.3749.107576 (Bloco A: Estatística Descritiva) · `inbox/guruja-meta-20261020-1648.md`

**Complementos do curso RFB e recalibração FGV — Conceitos Iniciais, Variáveis e Escalas** *(Estratégia RFB · Estatística, PDF 2 — Apresentação de Dados, p. 3–31)*

- **Escalas de mensuração** *(p. 15–25)*:
  - **Nominal** (qualitativa): apenas classifica/rotula, sem ordem (ex.: UF, estado civil).
  - **Ordinal** (qualitativa): <mark style="background:#fff88f">classifica com **hierarquia/ordem**</mark>, mas sem distância métrica definida entre categorias (ex.: grau de satisfação, escolaridade).
  - **Intervalar** (quantitativa): diferenças fazem sentido, mas o <mark style="background:rgba(255,0,0,0.25)">**zero é arbitrário**</mark> (não indica ausência absoluta; <mark style="background:#fff88f">razões não valem</mark> — ex.: temperatura em °C, ano calendário).
  - **Razão** (quantitativa): <mark style="background:#fff88f">possui **zero absoluto**</mark> (ausência da grandeza; razões fazem sentido — ex.: altura, renda, temperatura em Kelvin) (PC-PI 2026; TJ-MS 2024).
- **Séries estatísticas — nomenclatura clássica** *(p. 27–31)*: **Histórica/Temporal/Cronológica** (<mark style="background:#fff88f">varia o tempo</mark>), **Geográfica/Espacial/Territorial** (<mark style="background:#fff88f">varia o local</mark>), **Específica/Categórica** (<mark style="background:#fff88f">varia o fenômeno/espécie</mark>) e **Conjugada/Mista** (tabela de dupla entrada com dois ou mais fatores variando).

**3. As séries**

> [!tip]- Bizu do Guruja: séries estatísticas
> - **Série simples** (só um fator varia): **temporal** (varia o tempo), **geográfica** (varia o local) ou **específica** (varia o fato).
> - **Série mista:** vários fatores variam ao mesmo tempo.
> **Lastro:** bizu Guruja, atividade ESTAT.3749.107576 (Bloco A: Estatística Descritiva) · `inbox/guruja-meta-20261020-1648.md`

> [!question]- Cobrado em prova (FGV, 6 questões do PDF Est. 02 — Conceitos Iniciais e Variáveis)
> - **Conceitos Iniciais (1):** TJ-AP 2024 (população, amostra e parâmetro no tempo de espera em fila, gab. C, p. 11).
> - **Variáveis e Escalas (5):** PC-PI 2026 (temperatura em °C — quantitativa contínua/intervalar, gab. B, p. 22) · TJ-MS 2024 (relações entre variáveis quantitativas e qualitativas, gab. A, p. 23) · TJ-MS 2024 (identificação de variável qualitativa, gab. B, p. 24) · TJ-MS 2024 (classificação de altura — quantitativa contínua, gab. B, p. 25) · COMPESA 2018 (pesquisa de satisfação — qualitativa ordinal, gab. B, p. 25).

> [!question]- Cobrado nos cadernos do cofre (FCC 1): 1 questão(ões)
> - #3846397 · FCC SEFAZ SP 2026 · gab. a conferir (TEC sem gabarito confiável)

## Distribuição de frequências

**A ideia em uma frase:** a distribuição de frequências conta quantos dados caem em cada valor ou classe; no histograma, <mark style="background:#fff88f">quem guarda essa contagem é a área</mark>, não a altura.

**1. Os tipos de frequência e os elementos da tabela**

> [!tip]- Bizu do Guruja: tipos de frequência
> - **Absoluta:** contagem de quantas vezes a variável assume o valor.
> - **Relativa:** proporção (percentual): frequência absoluta ÷ tamanho total do conjunto.
> - **Acumulada:** proporção de vezes que a variável assume valor **igual ou menor** que o de referência; soma-se em ordem crescente ou decrescente.
> - **Densidade de frequência:** compara classes de amplitudes diferentes: `DF = FRc / Hc` (FRc = frequência da classe; Hc = amplitude da classe).
> **Lastro:** bizu Guruja, atividade ESTAT.3749.107576 (Bloco A: Estatística Descritiva) · `inbox/guruja-meta-20261020-1648.md`

> [!tip]- Elementos da Distribuição de Frequências e Gráficos Complementares (Aula 1)
> | Elemento | Fórmula / Regra |
> |---|---|
> | **Nº de classes ($k$)** | **Regra de Sturges:** $k = 1 + 3{,}3 \log_{10} n$ $\quad$ ou $\quad$ **Raiz quadrada:** $k = \sqrt{n}$ |
> | **Amplitude da classe ($h$)** | $h = l_{\text{sup}} - l_{\text{inf}}$ |
> | **Amplitude total ($AT$)** | $AT = l_{\max} - l_{\min} = h \cdot k$ (quando amplitudes constantes) |
> | **Ponto Médio ($PM_i$)** | $PM_i = \frac{l_{\text{inf}} + l_{\text{sup}}}{2} = l_{\text{inf}} + \frac{h}{2} = l_{\text{sup}} - \frac{h}{2}$ |
>
> - **Gráficos complementares:**
>   - **Hastes ou Bastões:** para dados **discretos** não agrupados em classes.
>   - **Polígono de Frequências:** gráfico em linha que liga os **pontos médios ($PM_i$)** das bases superiores dos retângulos do histograma, fechando nas pontas com duas classes fictícias de frequência $0$ (possui a **mesma área** do histograma).
>   - **Ogiva (Polígono de Frequências Acumuladas):** representa frequências acumuladas ($f_{\text{ac}}$ ou $F_{\text{ac}}$); **diferente do polígono comum**, usa os <mark style="background:rgba(255,0,0,0.25)">**limites extremos** das classes</mark> no eixo horizontal (e não os pontos médios).
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 1 (Apresentação de Dados), p. 187–188 e 246–249.
>
> > [!example]- 📊 Gráfico: ogiva × polígono de frequências (exemplo ilustrativo, sem lastro)
> > ![[Grafico - ogiva x poligono.excalidraw]]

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

**2. Os gráficos**

> [!tip]- Bizu do Guruja: gráfico de barras × histograma (já cobrado)
> - **Barras:** dados discretos ou categóricos; cada barra é uma categoria e a altura é a frequência. Serve para comparar quantidades entre categorias.
> - **Histograma:** dados contínuos; as barras são intervalos (classes) e a altura é a frequência naquele intervalo. Serve para ver a forma da distribuição e os picos.
> **Lastro:** bizu Guruja, atividade ESTAT.3749.107576 (Bloco A: Estatística Descritiva) · `inbox/guruja-meta-20261020-1648.md`

⚠️ Dizer que a altura do histograma é a frequência só serve para classes de **mesma amplitude**; com amplitudes diferentes, a altura é a **densidade**, como explicado a seguir.

**Complementos do curso RFB e recalibração FGV — Distribuição de Frequências e Gráficos** *(Estratégia RFB · Estatística, PDF 2 — Apresentação de Dados, p. 32–120)*

- **Histograma com classes de amplitudes diferentes** *(p. 65–76)*: a <mark>**área** do retângulo representa a frequência</mark> (absoluta ou relativa) e a **altura** representa a **densidade de frequência** ($d_i = \frac{f_i}{h_i}$ ou $\frac{f_{r,i}}{h_i}$). Com amplitudes iguais, a altura é diretamente proporcional à frequência (TCU 2021).
- **Escolha do gráfico por tipo de variável** *(p. 77–120)*:
  - **Quantitativa contínua:** histograma, polígono de frequências, ogiva, ramo-e-folhas, *box plot*, dispersão. ⚠️ Gráfico de setores (pizza) ou barras separadas <mark style="background:rgba(255,0,0,0.25)">**não** são próprios para contínuas</mark> sem discretização/agrupamento (Senado 2008).
  - **Qualitativa / Discreta:** colunas/barras (separadas), setores (pizza — <mark style="background:#fff88f">partes de um todo, soma 100%</mark>), gráfico de bastões/hastes (discreta), diagrama de Pareto (<mark style="background:#fff88f">barras em ordem decrescente</mark> + linha de frequência acumulada).

> [!tip]- Lupa FGV: leitura de histograma com classes desiguais e ogiva
> **A ideia em uma frase:** no histograma, quem guarda a frequência é a <mark style="background:#fff88f">**área** (base × altura)</mark>; na ogiva, o eixo horizontal usa os **limites das classes** (não o ponto médio).
>
> | Gráfico | O que ler |
> | --- | --- |
> | Histograma | a área da barra |
> | Ogiva | os limites das classes |
> | Polígono de frequências | o ponto médio |
> | Setores (CODEBA 2010) | ângulo do setor = $f_{r,i} \times 360^\circ$ |
>
> **O passo a passo:**
> 1. **Verifique se as amplitudes $h_i$ são iguais.** Se forem desiguais, converta altura em área: $f_i = d_i \cdot h_i$ (e $\sum d_i h_i = 1$ se for densidade relativa).
> 2. **Intervalo `a ⊢ b`:** o valor $a$ entra na classe; o valor $b$ <span class="g-cond">só entra na classe seguinte</span>.
>
> **O erro clássico:**
> - ler a altura da barra como frequência quando as <mark style="background:rgba(255,0,0,0.25)">classes têm larguras diferentes</mark>;
> - usar o ponto médio na ogiva (ponto médio é no **polígono de frequências**).

> [!example]- Prova anterior: FGV 2025 · CAGE-RS (Manhã) · Q33 (gab. E · oficial, definitivo)
> **Trecho usado:** "Histograma com classes de amplitudes diferentes *(p. 65–76)*: a área do retângulo representa a frequência (absoluta ou relativa) e a altura representa a densidade de…"
> **Como cobrou:** Tabela de distribuição de frequências — frequência relativa acumulada — Calcular apenas a frequência relativa da classe 31–40 ($4/30 = 13,33\%$, alternativa A) em vez da acumulada; a certa é "(E) 90,00%."
> **Lastro:** [[FGV 2025 - CAGE-RS - Auditor do Estado (Manhã)#Q33]]

> [!example]- Prova anterior: FGV 2025 · CAGE-RS (Manhã) · Q35 (gab. D · oficial, definitivo)
> **Trecho usado:** "Histograma com classes de amplitudes diferentes *(p. 65–76)*: a área do retângulo representa a frequência (absoluta ou relativa) e a altura representa a densidade de…"
> **Como cobrou:** Histograma e simetria unimodal — Trocar dados quantitativos contínuos (histograma) por dados qualitativos (gráfico de barras); a certa é "(D) F – V – V."
> **Lastro:** [[FGV 2025 - CAGE-RS - Auditor do Estado (Manhã)#Q35]]

> [!question]- Cobrado em prova (FGV, 8 questões do PDF Est. 02 — Frequências, Histograma e Gráficos)
> - **Distribuição de Frequências (3):** PC-PI 2026 (tabela de frequências / proficiência em inglês, gab. B, p. 56) · TRT-13 PB 2022 (distribuição do módulo da diferença de dois dados, gab. B, p. 58) · **ALBA 2014** (saldos de 200 contas-correntes em classes, gab. D, p. 59).
> - **Histograma (1):** **TCU 2021** (histograma de faixas de preço de refeições, gab. D, p. 76).
> - **Outros Gráficos e Representações (4):** IBGE 2017 (crítica de dados / representação gráfica, gab. E, p. 110) · **CGE-MA 2013** (auditoria de ligações — tabela/gráfico de frequências, gab. D, p. 113) · CODEBA 2010 (gráfico de setores/pizza com 20 mulheres, gab. C, p. 115) · Senado 2008 (representação gráfica incompatível com variável contínua, gab. C, p. 119).

> [!example]- Prova anterior: FCC 2026 · ISS Manaus (Gerais) · Q22 (gab. D · preliminar)
> **Trecho usado:** "Bizu do Guruja: gráfico de barras × histograma (já cobrado)"
> **Como cobrou:** cálculo — histograma de densidades 0,01/0,03/0,04/0,015/0,005 em classes de 10 kg; a certa é "(D) 22,5 kg"
> **Lastro:** PDF p. 7 · [[FCC 2026 - ISS Manaus - AFTM (Gerais)#Q22]]

> [!question]- Cobrado nos cadernos do cofre (FCC 2): 2 questão(ões)
> - #2872860 · FCC MPE AM 2024 · gab. a conferir (TEC sem gabarito confiável)
> - #3407064 · FCC SEAD PI 2024 · gab. a conferir (TEC sem gabarito confiável)

> [!info]- Ponte
> Liga-se a [[P2 - Estatística Aplicada#Estatística descritiva aplicada a dados fiscais]], [[#Médias]] (média para dados agrupados via ponto médio $PM_i$) e [[#Mediana e Separatrizes]] (interpolação linear na classe mediana e *box plot*).

## Medidas de Posição

**A ideia em uma frase:** medida de posição mostra <mark style="background:#fff88f">onde os dados estão</mark>: ou aponta o centro (média, mediana, moda), ou corta a série em partes com a mesma quantidade de elementos (separatrizes).

> [!tip]- Bizu do Guruja: tendência central × separatrizes
> - **Tendência central:** buscam o centro ou valor típico: médias, mediana e moda.
> - **Separatrizes:** separam a série em partes com a mesma quantidade de elementos: mediana, quartis, decis e percentis.
> **Lastro:** bizu Guruja, atividade ESTAT.3749.107576 (Bloco A: Estatística Descritiva) · `inbox/guruja-meta-20261020-1648.md`

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova I) · Q23 (gab. C · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Média, moda e mediana; a certa é "(C) 95."
> **Lastro:** PDF p. 6 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova I)#Q23]]

> [!example]- Prova anterior: FCC 2026 · ISS Manaus (Gerais) · Q21 (gab. A · preliminar)
> **Trecho usado:** "Tendência central: buscam o centro ou valor típico: médias, mediana e moda."
> **Como cobrou:** cálculo — oito tempos; a certa é "(A) [12,0; 13,5]" (moda 12, mediana 12,5, média 13,5); a (E) [12,0; 13,0] deixa a média de fora
> **Lastro:** PDF p. 6 · [[FCC 2026 - ISS Manaus - AFTM (Gerais)#Q21]]

> [!question]- Cobrado nos cadernos do cofre (FCC 10): 10 questão(ões)
> - #3863449 · FCC MT 2026 · gab. a conferir (TEC sem gabarito confiável)
> - #3804524 · FCC Analista do Ministério Público de Sergipe 2026 · gab. a conferir (TEC sem gabarito confiável)
> - #3843006 · FCC SEFAZ SP 2026 · gab. a conferir (TEC sem gabarito confiável)
> - #3357871 · FCC Pref SP 2025 · gab. a conferir (TEC sem gabarito confiável)
> - #3362700 · FCC CGM SP 2025 · gab. a conferir (TEC sem gabarito confiável)
> - #2235608 · FCC SEFAZ PE 2022 · gab. a conferir (TEC sem gabarito confiável)
> - #3383080 · FCC TRT 15ª Região 2025 · gab. a conferir (TEC sem gabarito confiável)
> - #3170284 · FCC TRT 7ª Região 2024 · gab. a conferir (TEC sem gabarito confiável)
> - #3932188 · FCC ALMS 2026 · gab. a conferir (TEC sem gabarito confiável)
> - #3932192 · FCC ALMS 2026 · gab. a conferir (TEC sem gabarito confiável)

### Médias

**A ideia em uma frase:** a média é a soma dividida pela quantidade; por isso, para juntar grupos ou trocar elementos, <mark style="background:#fff88f">volte primeiro à soma total</mark>.

**Qual média usar** *(leitura didática)*:

| O enunciado traz | Média |
| --- | --- |
| valores soltos, ou velocidades em **tempos iguais** | aritmética simples |
| pesos, frequências ou grupos de tamanhos diferentes | ponderada |
| taxas acumuladas e fatores multiplicativos | geométrica |
| velocidades em **distâncias iguais** | harmônica |

**1. Média aritmética**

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

> [!quote]- Resumo da aula: propriedades do somatório e desvios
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

**2. Média geométrica, média harmônica e a relação entre as três**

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

**3. Pegadinhas e atalhos**

> [!tip]- Lupa didática: soma quadrática vs. soma absoluta
> **Ideia central:**
> - A **média** aritmética minimiza a soma dos desvios <mark style="background:#fff88f">**quadráticos**</mark> ($\sum (x_i - a)^2$).
> - A **mediana** minimiza a soma dos desvios <mark style="background:rgba(255,0,0,0.25)">**absolutos**</mark> ($\sum |x_i - a|$).
>
> **Pegadinha clássica de prova:**
> - "A soma dos desvios absolutos é mínima na média": **ERRADO**. É mínima na mediana.
> - "A soma dos desvios em relação à média é mínima": **ERRADO**. Ela não é mínima, <mark style="background:rgba(255,0,0,0.25)">é **zero**</mark>; o que é mínima é a soma dos *quadrados* dos desvios.
>
> **Passo a passo com somatórios:** ao aplicar $\sum (x_i + k)$, não esqueça que a <span class="g-num">constante é somada $n$ vezes</span>:
>
> $\sum_{i=1}^n (x_i + k) = (\sum x_i) + n \cdot k$
>
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 2 (Médias), p. 30–37.

**Complementos do curso RFB e recalibração FGV — Médias** *(Estratégia RFB · Estatística, PDF 3 — Médias, p. 3–125)*

- **Padrão FGV em Médias** *(p. 34–108)*: a banca privilegia <mark style="background:#fff88f">**média combinada de subgrupos**</mark> ($\bar{x}_{\text{global}} = \frac{n_1\bar{x}_1 + n_2\bar{x}_2}{n_1+n_2}$), **impacto de entrada/saída de elemento** ($\sum x_i = n\bar{x}$), **dados agrupados em classes** via ponto médio $PM_i$ (AMAZUL 2026; CGE-MA 2013) e <mark style="background:#fff88f">**média geométrica**</mark> para taxas compostas (Câmara 2023; TCE-GO 2024; TCE-TO 2022).

> [!tip]- Lupa FGV: atalho da soma total e armadilha da média das médias
> **A ideia em uma frase:** sempre converta médias em <mark style="background:#fff88f">**somas totais**</mark> ($S = n \cdot \bar{x}$) antes de juntar grupos, retirar outliers ou alterar elementos.
>
> ```text
> média do grupo 1 × n₁ ──┐
>                         ├─→ soma total
> média do grupo 2 × n₂ ──┘       │
>                                 │ ÷ (n₁+n₂)
>                                 ▼
>                           média global
> ```
>
> **As fórmulas:**
> 1. **Grupo 1 + Grupo 2:** $S_{\text{total}} = n_1 \bar{x}_1 + n_2 \bar{x}_2 \implies \bar{x}_{\text{global}} = \frac{S_{\text{total}}}{n_1 + n_2}$.
> 2. **Novo elemento $x$ altera a média de $\bar{x}$ para $\bar{x}'$:** $x = (n+1)\bar{x}' - n\bar{x}$.
> 3. **Desigualdade das médias ($x_i > 0$):** $\bar{x} \ge G \ge H$ (<span class="g-cond">igualdade só se todos os valores forem iguais</span>).
>
> **O erro clássico:**
> - tirar média aritmética simples das médias de dois subgrupos de <mark style="background:rgba(255,0,0,0.25)">tamanhos diferentes</mark> ($n_1 \ne n_2$);
> - usar média aritmética em vez de geométrica para taxas percentuais acumuladas.

> [!example]- Prova anterior: FGV 2023 · RFB Analista (Gerais) · Q32 (gab. C · oficial)
> **Trecho usado:** "Quociente entre a soma… / Dados não agrupados (sempre ordenar em rol primeiro!)"
> **Como cobrou:** cálculo — média (2,5) − mediana ordenada (2,3) = 0,2 (armadilha D = 0,3 pega o 6º termo sem ordenar o rol)
> **Lastro:** PDF p. 9 · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q32]]

> [!question]- Cobrado em prova (FGV, 35 questões únicas do PDF Est. 03 — Médias)
> - **Média Aritmética Simples (23):** AMAZUL 2026 (gab. C, p. 34) · **TCE-GO 2024** (gab. C, p. 34) · Câmara 2023 (gab. B, p. 35) · FUNSAÚDE-CE 2021 (gab. A, p. 36) · Pref. Paulínia 2021 (gab. E, p. 38) · IMBEL 2021 (gab. E, p. 39) · Pref. Angra dos Reis 2019 (gab. B, p. 40) · Pref. Salvador 2019 (gab. B, p. 40) · ALE-RO 2018 (gab. C, p. 41) · BANESTES 2018 (gab. A, p. 42) · COMPESA 2018 (gab. A, p. 44) · Pref. Niterói 2018 (gab. D, p. 45) · Pref. Boa Vista 2018 (gab. D, p. 46) · Pref. Salvador 2017 (gab. C, p. 46) · COMPESA 2016 (gab. D, p. 47) · Pref. Paulínia 2016 (gab. E, p. 48) · Pref. Paulínia 2016 (gab. B, p. 49) · SSP-AM 2015 (gab. A, p. 51) · SSP-AM 2015 (gab. D, p. 52) · **TCE-SE 2015** (gab. E, p. 53) · TJ-RO 2015 (gab. C, p. 54) · Pref. Osasco 2014 (gab. B, p. 55) · ALE-MA 2013 (gab. E, p. 56).
> - **Média Ponderada e Combinada (7):** **TCE-TO 2022** (gab. C, p. 63) · IMBEL 2021 (gab. B, p. 64) · BANESTES 2018 (gab. D, p. 65) · TJ-SC 2018 (gab. E, p. 66) · SEDUC-PE 2015 (gab. C, p. 67) · BNB 2014 (gab. D, p. 68) · Pref. Osasco 2014 (gab. E, p. 69).
> - **Média para Dados Agrupados (3):** AMAZUL 2026 (gab. A, p. 87) · BANESTES 2018 (gab. B, p. 89) · **CGE-MA 2013** (gab. D, p. 90).
> - **Média Geométrica e Desigualdade (2):** Secretaria de Estado da Fazenda do Rio de Janeiro 2011 (gab. C, p. 98) · Câmara 2023 (gab. B, p. 108).

> [!question]- Cobrado nos cadernos do cofre (FCC 9): 9 questão(ões)
> - #3858414 · FCC ARTESP 2026 · gab. a conferir (TEC sem gabarito confiável)
> - #3842989 · FCC SEFAZ SP 2026 · gab. a conferir (TEC sem gabarito confiável)
> - #3454633 · FCC TRT 1ª Região 2025 · gab. a conferir (TEC sem gabarito confiável)
> - #3454440 · FCC TRT 1ª Região 2025 · gab. a conferir (TEC sem gabarito confiável)
> - #3452829 · FCC TRT 1ª Região 2025 · gab. a conferir (TEC sem gabarito confiável)
> - #3569992 · FCC TRT 2ª Região 2025 · gab. a conferir (TEC sem gabarito confiável)
> - #3446343 · FCC TRT 1ª Região 2025 · gab. a conferir (TEC sem gabarito confiável)
> - #3218866 · FCC SEAD PI 2024 · gab. a conferir (TEC sem gabarito confiável)
> - #3169683 · FCC TRT 7ª Região 2024 · gab. a conferir (TEC sem gabarito confiável)

> [!info]- Ponte do cofre: Mediana e Separatrizes
> - A minimização dos desvios quadráticos pela média aritmética fundamenta o conceito de Variância e Desvio-Padrão em [[P1 - Estatística#Medidas de Dispersão]].
> - A minimização dos desvios absolutos pela mediana é detalhada em [[MATERIAS/P1 - Estatística#Mediana e Separatrizes]].

### Moda

**A ideia em uma frase:** a moda é o <mark style="background:#fff88f">valor que mais aparece</mark>, e não a quantidade de vezes que ele aparece.

**1. O conceito e as propriedades**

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

> [!tip]- Propriedades da Moda (Robustez e Transformações Lineares)
> - **Robustez a valores extremos (*outliers*):** a moda **não** é influenciada por valores discrepantes. Ex.: $\{1, 2, 3, 3, 3, 4\}$ e $\{1, 2, 3, 3, 3, 987.631\}$ possuem exatamente a mesma moda ($M_o = 3$).
> - **Transformação linear ($y_i = a \cdot x_i + b$):**
>   - **Soma/subtração de constante ($b$):** soma ou subtrai $b$ da moda.
>   - **Multiplicação/divisão por constante ($a$):** multiplica ou divide a moda por $a$.
>   - Em resumo: $M_{o(y)} = a \cdot M_{o(x)} + b$.
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 4 (Moda), p. 256–257 · bizu Guruja `inbox/guruja-meta-20261020-1648.md`

**2. O cálculo com dados em classes**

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

> [!quote]- Resumo da aula: hipóteses de Czuber, King e amplitudes não constantes
> - **Hipótese de Czuber:** a moda divide o intervalo da classe modal em distâncias proporcionais às diferenças entre a frequência da classe modal e as frequências das classes adjacentes ($\Delta_1$ e $\Delta_2$).
> - **Hipótese de King:** a moda divide o intervalo da classe modal em distâncias inversamente proporcionais às frequências das classes adjacentes (por isso $f_{\text{post}}$ vai ao numerador).
> - **Distribuições com amplitudes não constantes ($h_i$ diferentes):** para utilizar Czuber e King, é necessário substituir as frequências absolutas ($f_i$) pelas respectivas **densidades de frequência** ($d_i = \frac{f_i}{h_i}$):
>   $$M_{o(\text{Czuber})} = l_{\text{inf}} + \left[\frac{d_{Mo} - d_{\text{ant}}}{(d_{Mo} - d_{\text{ant}}) + (d_{Mo} - d_{\text{post}})}\right] \cdot h_{Mo}$$
>   $$M_{o(\text{King})} = l_{\text{inf}} + \left(\frac{d_{\text{post}}}{d_{\text{ant}} + d_{\text{post}}}\right) \cdot h_{Mo}$$
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 4 (Moda), p. 196, 208–211 e 259–260.

> [!tip]- Lupa didática: Czuber × King e a armadilha das classes desiguais
> **Como não confundir Czuber com King na hora da prova:**
> - **Czuber** olha os *degraus* ($\Delta_1$ e $\Delta_2$) e usa $f_{Mo}$. Quanto maior o degrau da esquerda ($\Delta_1$), mais a moda se afasta da esquerda.
> - **King** <mark style="background:rgba(255,0,0,0.25)">ignora $f_{Mo}$</mark> e joga $f_{\text{post}}$ em cima. Se a classe posterior for mais pesada ($f_{\text{post}}$ grande), ela "puxa" a moda para a direita ($+ \frac{f_{\text{post}}}{f_{\text{ant}} + f_{\text{post}}} h$).
>
> **Armadilha mortal (amplitudes diferentes):** a classe modal **não** é a de frequência $80$, e sim a de <mark style="background:#fff88f">maior **densidade**</mark>.
>
> ```text
> frequência   largura   densidade
>     80         20        d =  4
>     75          5        d = 15  → modal
> ```
>
> <span class="g-cond">Só após achar a classe modal pela densidade</span> aplica-se Czuber ou King, com as densidades $d_i$.
>
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 4 (Moda), p. 208–211.

**Complementos do curso RFB e recalibração FGV — Moda** *(Estratégia RFB · Estatística, PDF 5 — Moda, p. 3–61)*

- **Padrão FGV em Moda** *(p. 8–55)*: cobrança direta em conjuntos discretos combinada com média/mediana (**SEFAZ-MG 2023**, **SEFAZ-AM 2022 Q23** — [[FGV 2022 - SEFAZ-AM - AFTE (Prova I)#Q23]]) e <mark style="background:#fff88f">aplicação de **Czuber/King**</mark> em tabelas com classes (AMAZUL 2026; IBGE 2017; MP-BA 2017; DPE-RJ 2014).

> [!question]- Cobrado em prova (FGV, 9 questões inéditas do PDF Est. 05 — Moda; +2 compartilhadas com PDF 04)
> - **Moda — Dados Não Agrupados e Agrupados em Classes (9):** **SEFAZ-MG 2023** (gab. E, p. 8) · MP-GO 2022 (gab. C, p. 9) · CBM-AM 2021 (gab. E, p. 10) · **SEFAZ-AM 2022** (gab. C, p. 11) · IMBEL 2021 (gab. E, p. 13) · AMAZUL 2026 (gab. B, p. 51) · IBGE 2017 (gab. D, p. 52) · MPE-BA 2017 (gab. B, p. 53) · DPE-RJ 2014 (gab. A, p. 54).
> - *Nota de deduplicação:* ALE-RO 2018 (p. 14), IBGE 2016 (p. 19) também constam no PDF 04 (contabilizadas em [[#Mediana e Separatrizes]]).

> [!question]- Cobrado nos cadernos do cofre (FCC 2, FGV 1): 3 questão(ões)
> - #2872893 · FCC MPE AM 2024 · gab. a conferir (TEC sem gabarito confiável)
> - #878019 · FCC SEFAZ BA 2019 · gab. a conferir (TEC sem gabarito confiável)
> - #1600504100 · FGV DPE RJ 2014 · gab. D

> [!info]- Ponte do cofre: Histograma, Densidade e Assimetria
> - A regra de **densidade de frequência** ($d_i = f_i / h_i$) para classes de largura desigual é a mesma que rege a altura dos retângulos no **Histograma** em [[P1 - Estatística#Distribuição de frequências]].
> - A relação empírica de Pearson ($M_o = 3 M_d - 2 \bar{x}$) é a base para classificar a **Assimetria** de uma distribuição (positiva: $\bar{x} > M_d > M_o$; negativa: $\bar{x} < M_d < M_o$) em [[MATERIAS/P1 - Estatística#Assimetria e Curtose]].

### Mediana e Separatrizes

**A ideia em uma frase:** separatrizes cortam a série <mark style="background:#fff88f">já ordenada</mark> em partes iguais: a mediana em 2, os quartis em 4, os decis em 10 e os percentis em 100.

**1. As medidas e o cálculo**

> [!tip]- Mediana ($M_d$): cálculo nos 3 tipos de dados e propriedades
> É simultaneamente medida de posição, tendência central e separatriz (divide o **rol** ordenado em 50% / 50%).
> - **Dados não agrupados (sempre ordenar em rol primeiro!):**
>   - $n$ **ímpar:** $M_d = x_{\frac{n+1}{2}}$ (elemento central único).
>   - $n$ **par:** $M_d = \frac{x_{n/2} + x_{n/2 + 1}}{2}$ (média aritmética dos dois centrais).
> - **Dados agrupados sem intervalos de classe:** calcula-se a posição $\frac{n+1}{2}$ (ímpar) ou média das posições $\frac{n}{2}$ e $\frac{n}{2}+1$ (par) na coluna de **frequência acumulada ($f_{\text{ac}}$)**.
> - **Dados agrupados em classes (interpolação linear):**
>   1. Localiza-se a **classe mediana** (1ª classe com $f_{\text{ac}} \ge \frac{\sum f_i}{2}$).
>   2. Aplica-se:
>      $$M_d = l_{\text{inf}} + \left(\frac{\frac{\sum f_i}{2} - f_{\text{ac,ant}}}{f_{Md}}\right) \cdot h$$
>      onde $l_{\text{inf}}$ é o limite inferior da classe mediana, $f_{\text{ac,ant}}$ a frequência acumulada da classe anterior, $f_{Md}$ a frequência simples da classe mediana e $h$ a amplitude da classe.
> - **Propriedades:**
>   1. **Robustez:** não é afetada por *outliers* (valores extremos).
>   2. **Transformação linear ($y_i = a x_i + b$):** $M_{d(y)} = a \cdot M_{d(x)} + b$.
>   3. **Mínimo dos desvios absolutos:** $\min_{a \in \mathbb{R}} \sum |x_i - a| \iff a = M_d$.
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 3 (Medidas Separatrizes), p. 3–65 e 345–347.

> [!tip]- Quartis ($Q_k$), Decis ($D_k$) e Percentis ($P_k$)
> Separam a série ordenada em $4$, $10$ ou $100$ partes iguais:
> - **Equivalências clássicas:** $M_d = Q_2 = D_5 = P_{50}$; $\quad Q_1 = P_{25}$; $\quad Q_3 = P_{75}$.
> - **Fórmula geral (dados agrupados em classes):** trocando o divisor $M \in \{4, 10, 100\}$ conforme o quantil ($Q_k: M=4$, $D_k: M=10$, $P_k: M=100$):
>   $$\text{Posição} = \frac{k \cdot \sum f_i}{M} \implies \text{Separatriz}_k = l_{\text{inf}} + \left(\frac{\frac{k \cdot \sum f_i}{M} - f_{\text{ac,ant}}}{f_k}\right) \cdot h$$
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 3 (Medidas Separatrizes), p. 347–351.

**2. O box plot e os outliers**

> [!tip]- Box Plot (Diagrama de Caixa) e Detecção de Outliers
> Resume **5 medidas descritivas**: $\min$, $Q_1$, $M_d$ ($Q_2$), $Q_3$ e $\max$. A caixa concentra os **50% centrais** dos dados; cada bigode (*whisker*) representa ~25%.
> - **Distância Interquartílica ($DIQ$ / Amplitude Interquartílica):**
>   $$DIQ = Q_3 - Q_1$$
> - **Desvio Quartílico ($D_q$ / Amplitude Semi-interquartílica):**
>   $$D_q = \frac{Q_3 - Q_1}{2} = \frac{DIQ}{2}$$
> - **Cercas para *Outliers* (valores discrepantes):** pontos abaixo de $LI$ ou acima de $LS$ são plotados isoladamente como asteriscos/pontos, e os bigodes vão até o último ponto dentro das cercas:
>   $$LI = Q_1 - 1{,}5 \cdot DIQ, \qquad LS = Q_3 + 1{,}5 \cdot DIQ$$
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 3 (Medidas Separatrizes), p. 330–333.

> [!warning]- Lupa: 2 armadilhas de prova em Separatrizes e Box Plot
> 1. **Esquecer de ordenar o rol:** calcular mediana ou quartis diretamente na ordem em que os números vêm no enunciado <mark style="background:#fff88f">invalida o resultado</mark>.
> 2. **$DIQ \times D_q$:** a cerca de *outliers* usa <mark style="background:rgba(255,0,0,0.25)">$1{,}5 \times \mathbf{DIQ}$</mark> ($Q_3 - Q_1$), e **não** $D_q$ ($\frac{Q_3 - Q_1}{2}$).

**Complementos do curso RFB e recalibração FGV — Mediana, Separatrizes e Box Plot** *(Estratégia RFB · Estatística, PDF 4 — Medidas Separatrizes ou Quantis, p. 3–140)*

- **Padrão FGV em Separatrizes e Box Plot** *(p. 45–138)*: a FGV testa com alta recorrência (i) <mark style="background:#fff88f">**mediana em listas ordenadas e com frequências acumuladas**</mark> (SEFAZ-MG 2023 Q9 — [[FGV 2023 - SEFAZ-MG - AFRE Tributação (Gerais)#Q9]]; TCE-TO 2022; CGE-MA 2013), (ii) **interpolação linear de mediana/quartis em classes** (IBGE 2016; DPE-RJ 2014) e (iii) <mark style="background:#fff88f">**leitura de Box Plot e detecção de *outliers***</mark> via cercas $Q_1 - 1{,}5\cdot DIQ$ e $Q_3 + 1{,}5\cdot DIQ$ (**CGE-SP 2025**, **CVM 2024**, Câmara 2023, TRT-13 PB 2022).

> [!tip]- Lupa FGV: Box Plot, assimetria visual e cercas de outliers
> **A ideia em uma frase:** no Box Plot, a caixa vai de $Q_1$ a $Q_3$ (largura $= DIQ = Q_3 - Q_1$), a linha interna é a <mark style="background:#fff88f">**mediana ($Q_2$)**</mark> e os *outliers* ficam fora de $[Q_1 - 1{,}5\,DIQ;\; Q_3 + 1{,}5\,DIQ]$.
>
> ```text
> outlier │       ┌────┬────┐       │ outlier
>         │  ─────┤    │    ├─────  │
>         │       └────┴────┘       │
>       cerca     Q1   Q2   Q3    cerca
>     inferior    └── DIQ ──┘   superior
> ```
>
> **Assimetria no Box Plot:**
> - mediana mais próxima de $Q_1$ (cauda direita mais longa) $\implies$ <mark style="background:rgba(255,0,0,0.25)">**assimetria positiva**</mark> (à direita);
> - mediana mais próxima de $Q_3$ $\implies$ **assimetria negativa** (à esquerda).
>
> **Cerca de *outliers* (CGE-SP 2025, Câmara 2023):** calcule $DIQ = Q_3 - Q_1$; qualquer ponto $< Q_1 - 1{,}5\,DIQ$ ou $> Q_3 + 1{,}5\,DIQ$ é *outlier*.
>
> **O erro clássico:**
> - achar que a linha no meio da caixa é a **média** (é a **mediana**);
> - multiplicar $1{,}5$ pelo desvio quartílico ($DIQ/2$) em vez do <mark style="background:rgba(255,0,0,0.25)">$DIQ$ inteiro</mark>.

> [!example]- Prova anterior: FGV 2023 · SEFAZ-MG (Gerais) · Q9 (gab. D · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Mediana de lista com quadrados; a certa é "(D) 91,5."
> **Lastro:** PDF p. 4 · [[FGV 2023 - SEFAZ-MG - AFRE Tributação (Gerais)#Q9]]

> [!example]- Prova anterior: FGV 2023 · RFB Analista (Gerais) · Q32 (gab. C · oficial)
> **Trecho usado:** "Quociente entre a soma… / Dados não agrupados (sempre ordenar em rol primeiro!)"
> **Como cobrou:** cálculo — média (2,5) − mediana ordenada (2,3) = 0,2 (armadilha D = 0,3 pega o 6º termo sem ordenar o rol)
> **Lastro:** PDF p. 9 · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q32]]

> [!tip]- Lupa de prova: Mediana exige rol ordenado
> **O padrão:** a mediana caiu em 2 provas FGV (SEFAZ-MG 2023 Q9 e ATRFB 2023 Q32); na ATRFB, com amostra de 11 valores.
>
> **A armadilha:** pegar o 6º elemento na ordem em que veio no enunciado.
> - Sem ordenar o rol: 2,8 → diferença 0,3 (alternativa D).
> - Com o rol ordenado: <mark style="background:rgba(255,0,0,0.25)">2,3 → diferença 0,2</mark>.
>
> **Como resolver:** <mark style="background:#fff88f">sempre ordene os dados em rol crescente</mark> antes de localizar o termo central `(n+1)/2`.

> [!question]- Cobrado em prova (FGV, 30 questões únicas do PDF Est. 04 — Mediana, Separatrizes e Box Plot)
> - **Mediana (22):** AMAZUL 2026 (gab. D, p. 45) · Tribunal de Contas do Estado do Pará 2024 (gab. C, p. 46) · TJ-AP 2024 (gab. D, p. 48) · Receita Federal do Brasil 2023 (gab. C, p. 48) · **SEFAZ-MG 2023** (gab. D, p. 49) · Tribunal de Contas do Estado do Espírito Santo 2022 (gab. B, p. 51) · CBM-AM 2021 (gab. B, p. 53) · Secretaria de Estado da Fazenda do Espírito Santo 2021 (gab. C, p. 53) · **TCE-TO 2022** (gab. B, p. 54) · TRT-16 MA 2022 (gab. ver PDF, p. 54) · TRT-13 PB 2022 (gab. B, p. 60) · TRT-13 PB 2022 (gab. B, p. 61) · IMBEL 2021 (gab. B, p. 62) · FUNSAÚDE-CE 2021 (gab. C, p. 63) · FUNSAÚDE-CE 2021 (gab. E, p. 64) · ALE-RO 2018 (gab. E, p. 65) · ALE-RO 2018 (gab. A, p. 66) · CODEBA 2015 (gab. B, p. 68) · IBGE 2016 (gab. E, p. 68) · **ALBA 2014** (gab. B, p. 69) · **CGE-MA 2013** (gab. B, p. 70) · Pref. Recife 2014 (gab. B, p. 71).
> - **Quartis, Decis e Percentis (3):** DPE-RJ 2014 (gab. A, p. 105) · TJ-AL 2017 (gab. D, p. 107) · IBGE 2016 (gab. B, p. 109).
> - **Box Plot e Outliers (5):** MP-BA 2017 (gab. E, p. 121) · **CGE-SP 2025** (gab. E, p. 131) · **CVM 2024** (gab. ver PDF, p. 132) · Câmara 2023 (gab. A, p. 137) · TRT-13 PB 2022 (gab. D, p. 138).

> [!question]- Cobrado nos cadernos do cofre (FCC 3): 3 questão(ões)
> - #3930592 · FCC ALMS 2026 · gab. a conferir (TEC sem gabarito confiável)
> - #3681771 · FCC TRT 2ª Região 2025 · gab. a conferir (TEC sem gabarito confiável)
> - #3113178 · FCC Pref J Guararapes 2024 · gab. a conferir (TEC sem gabarito confiável)

## Medidas de Dispersão
- [x] status [dom:: 1] [peso:: 0] [prova:: 3] ✅ 2026-09-26

**A ideia em uma frase:** a dispersão mede <mark style="background:#fff88f">o quanto os dados se afastam do centro</mark>: somar uma constante não muda as medidas absolutas, multiplicar muda.

As medidas de dispersão indicam **o quanto os dados se afastam** de uma medida de tendência central (geralmente a média). Dividem-se em duas famílias, e a diferença entre elas é justamente o que a banca testa com "somar/multiplicar uma constante":

| Dispersão | Medidas | Soma/subtrai constante | Multiplica/divide por k |
| --- | --- | --- | --- |
| **Absoluta** | amplitude total, amplitude interquartílica, desvio médio, variância, desvio padrão | <mark style="background:#fff88f">não altera</mark> | altera (variância por k²; demais por \|k\|) |
| **Relativa** | coeficiente de variação, variância relativa | altera | <mark style="background:#fff88f">não altera</mark> |

**1. As amplitudes e o desvio médio**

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

**2. Variância e desvio padrão**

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

**3. Coeficiente de variação**

<mark class="prova" style="background:rgba(0,170,170,0.28)">**Coeficiente de Variação (CV) = (desvio padrão / média) × 100%.**</mark>
$$CV = \frac{\sigma}{\mu} \times 100\% \quad (\text{pop.}) \qquad \text{ou} \qquad CV = \frac{s}{\bar{x}} \times 100\% \quad (\text{amostra})$$
É a medida de dispersão **relativa** — usada quando o enunciado pede para comparar a dispersão de **dois conjuntos com médias ou unidades diferentes**, porque variância e desvio padrão sozinhos não são comparáveis nesse caso (ex.: comparar a variabilidade de salários em reais com a de idades em anos). Leitura informal, mas cobrada como interpretação: $CV < 15\%$ = dispersão baixa · $15\%$ a $30\%$ = média · $> 30\%$ = alta (dados heterogêneos; homogêneos quando $< 30\%$). **Variância relativa:** $V_R = \frac{\sigma^2}{\mu^2} = CV^2$ (menos cobrada que o CV puro).

**4. Exemplo resolvido (população × amostra)**

> [!tip]- Lupa: o mesmo conjunto de dados, respostas diferentes conforme população ou amostra
> **A ideia em uma frase:** trocar "população" por "amostra" no enunciado <mark style="background:#fff88f">muda só o denominador</mark> (N vs n−1); o resto da conta é igual.
>
> **Passo a passo** (conjunto {1,2,3,5,9}, exemplo ilustrativo Estratégia Concursos):
>
> ```text
> média = (1+2+3+5+9)/5 = 4
>
> soma dos desvios ao quadrado
>   (1−4)² + (2−4)² + (3−4)²
>   + (5−4)² + (9−4)²
>   = 9 + 4 + 1 + 1 + 25 = 40
>   │
>   ├─ população inteira (N = 5)
>   │    variância = 40/5 = 8
>   │    desvio padrão = √8 ≈ 2,83
>   │
>   └─ amostra (n = 5, n−1 = 4)
>        variância = 40/4 = 10
>        desvio padrão = √10 ≈ 3,16
> ```
>
> **Coeficiente de variação** (usando a versão amostral): CV = (3,16/4) × 100% ≈ <span class="g-num">79%</span>, dispersão bem alta para um conjunto tão pequeno e espalhado.
>
> **O erro clássico:** usar N no lugar de n−1 (ou o contrário) porque o enunciado não deixou claro se é população ou amostra.
>
> A IBAM costuma marcar isso de forma explícita: "foram coletados dados <mark style="background:rgba(255,0,0,0.25)">de uma amostra</mark> de..." × "<mark style="background:rgba(255,0,0,0.25)">todos os servidores</mark> do órgão". Leia essa palavra antes de bater a fórmula. E desconfie de tabelas/situações práticas que só fazem sentido lidas com atenção ao enunciado inteiro, não só aos números.

**5. Somar ou multiplicar por uma constante**

**Propriedades das medidas de dispersão** (o que a banca testa com "somando/multiplicando uma constante" em todos os valores do conjunto):
- Somar ou subtrair uma constante $k$ de todos os valores: amplitude, amplitude interquartílica, desvio médio, variância e desvio padrão <mark style="background:rgba(255,0,0,0.25)">**não mudam**</mark> — a dispersão continua a mesma, só desloca a régua toda.
- Multiplicar ou dividir todos os valores por uma constante $k$: <mark style="background:#fff88f">a variância fica multiplicada</mark> por **$k^2$**; amplitude, $A_{IQ}$, desvio médio e <mark style="background:rgba(255,0,0,0.25)">desvio padrão ficam multiplicados</mark> por **$|k|$** (não $k^2$).
- Essas duas regras valem só para as medidas **absolutas**. O coeficiente de variação (relativa) faz o oposto: <mark style="background:rgba(255,0,0,0.25)">soma/subtração de constante **altera** o CV</mark> (muda a média sem mudar o desvio padrão), e multiplicação/divisão por constante **não altera** (desvio padrão e média mudam na mesma proporção — o $k$ cancela na divisão).

> [!example] 📊 Figura: transformação linear na dispersão ($Y = aX + b$), CV e denominador amostral
> Exemplo ilustrativo (sem lastro). Mostra por que somar constante desloca a curva sem mudar $\sigma$ (mas muda o CV), enquanto multiplicar estica $\sigma$ por $|a|$ e $\sigma^2$ por $a^2$ (mantendo o CV).
> ![[Grafico - transformacao linear dispersao.svg]]

> [!tip]- Foco FCC (SEFAZ-RS): receita rápida para resolver $Y = aX + b$ sem travar
> Quando a banca pede qual transformação linear leva uma série de $(\bar{x}, s_x^2)$ para $(\bar{y}, s_y^2)$:
> 1. **Ache $a$ primeiro pela variância (ou desvio padrão):** $s_y^2 = a^2 \cdot s_x^2 \implies |a| = \sqrt{s_y^2 / s_x^2}$ (o $+b$ some da variância!).
> 2. **Ache $b$ depois pela média:** $\bar{y} = a \cdot \bar{x} + b \implies b = \bar{y} - a \cdot \bar{x}$.
> 3. **Conferência de prova:** se o enunciado compara dois grupos deslocados ($B = A + k$), as variâncias do **mesmo tipo** são iguais, mas $s^2_{\text{amostral}} > \sigma^2_{\text{populacional}}$ sempre.

**Complementos do curso RFB e recalibração FGV** *(Estratégia RFB · Estatística, PDF 6 — Medidas de Dispersão, p. 11, 28–38, 68–117)*

- **Amplitude Total em dados agrupados em classes (duas convenções)** *(p. 11)*: pode ser calculada como $A_T = L_{\text{sup (última)}} - l_{\text{inf (primeira)}}$ ou como a <mark style="background:#fff88f">diferença entre os pontos médios das classes extremas</mark>, $A_T = PM_{\text{última}} - PM_{\text{primeira}}$.
- **As três propriedades dos desvios (Média × Mediana)** *(p. 28–38)*:
  1. $\sum (x_i - \bar{x}) = 0$ — a soma algébrica dos desvios em relação à **média aritmética** é sempre zero (⚠️ **não** vale em geral para a mediana).
  2. $\sum (x_i - a)^2$ é **mínima** quando $a = \bar{x}$ (média aritmética).
  3. <mark>$\sum |x_i - a|$ (soma dos módulos dos desvios) é **mínima** quando $a = \text{Mediana}$</mark>; se $n$ é **par**, o mínimo é atingido em **qualquer valor no intervalo entre os dois termos centrais** (p. 33–35).
- **Comparação de desvio-padrão sem conta (padrão AFRFB 2023 Q27)** *(p. 99)*: o desvio-padrão depende <mark style="background:#fff88f">apenas do **espaçamento entre os termos**</mark> (<mark style="background:rgba(255,0,0,0.25)">nunca da ordem de grandeza</mark> ou do deslocamento por constante). Em amostras de mesmo tamanho, a que tiver passos menores/valores mais concentrados tem menor desvio-padrão, ainda que centrada em números muito maiores (ex.: $\{100, 101, 102, 103\}$ tem menor $\sigma$ que $\{1, 3, 5, 7\}$).

> [!tip]- Lupa FGV: comparação sem conta (Q27), desvios mínimos e denominador `N` × `n − 1`
> **A ideia em uma frase:** na FGV, antes de abrir conta de desvio-padrão, teste as propriedades (passo/constante); antes de dividir a variância, leia o que o enunciado diz.
>
> | O enunciado pede | Use | Provas |
> | --- | --- | --- |
> | mínimo dos desvios **quadráticos** | **Média** | SEFAZ-MS |
> | mínimo dos desvios **absolutos (módulos)** | **Mediana** | SEFAZ-MS |
> | *"variância amostral"* | divida por <mark style="background:#fff88f">**$n - 1$**</mark> | AMAZUL 2026, CGE-SP 2025, TCE-GO 2024, SEFAZ-MG 2023 |
> | *"variância entendida como a média dos quadrados dos desvios"* | divida por <mark style="background:rgba(255,0,0,0.25)">**$N$**</mark> | Câmara 2023 |
>
> **Amostras para comparar $\sigma$ (Q27/RFB 2023, BANESTES, AMAZUL):** subtraia o menor elemento de cada amostra (somar/subtrair constante não altera $\sigma$) e compare só os espaçamentos.
>
> **CV com aumento linear (TJ-AP 2024):** somar $+b$ mantém $\sigma$ igual e desloca a média para $\mu + b$. Use $CV_{\text{novo}} = \sigma / (\mu + b)$ para achar $\mu$ e depois $CV_{\text{antigo}} = \sigma / \mu$.
>
> **O erro clássico:**
> - fazer conta braçal na Q27/RFB 2023;
> - trocar soma dos módulos (Mediana) por soma dos quadrados (Média);
> - esquecer que multiplicar por $k$ não altera o CV, enquanto <mark style="background:rgba(255,0,0,0.25)">somar $b$ altera</mark>.

> [!example]- Prova anterior: FGV 2023 · RFB (Gerais) · Q27 (gab. C · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Desvio padrão: comparação sem conta; a certa é "(C) 3."
> **Lastro:** PDF p. 8 · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q27]]

> [!example]- Prova anterior: FGV 2025 · CAGE-RS (Manhã) · Q34 (gab. E · oficial, definitivo)
> **Trecho usado:** "Essas duas regras valem só para as medidas absolutas. O coeficiente de variação (relativa) faz o oposto: soma/subtração de constante altera o CV (muda a…"
> **Como cobrou:** Medidas de posição, dispersão e correlação de Pearson — Achar que correlação de Pearson igual a zero significa independência ou ausência de *qualquer* relação; a certa é "(E) F – F – F."
> **Lastro:** [[FGV 2025 - CAGE-RS - Auditor do Estado (Manhã)#Q34]]

> [!example]- Prova anterior: FGV 2024 · SMF-Cuiabá (Manhã) · Q11 (gab. B · oficial, definitivo)
> **Trecho usado:** "3. $\sum |x_i - a|$ (soma dos módulos dos desvios) é mínima quando $a = \text{Mediana}$; se $n$ é par, o mínimo é atingido em…"
> **Como cobrou:** Outliers (regra de Tukey) e média aritmética — Errar o cálculo de $Q_1/Q_3$ em rol de 12 elementos ou descartar também o 7; a certa é "(B) 12,0."
> **Lastro:** [[FGV 2024 - SMF-Cuiabá - Auditor Fiscal Tributário (Manhã)#Q11]]

> [!example]- Cobrado em prova (FGV, 28 questões do PDF Est. 6)
> - **Amplitude Total (2):** Pref. SJC 2024 (IPCA mensal: mediana e amplitude, gab. C, p. 15) · DPE-RJ 2014 (amplitude e classificação de variáveis, gab. E, p. 16).
> - **Amplitude Interquartílica / Boxplot (3):** STN 2024 (amostra ordenada de 52 idades, $A_{IQ} = 5$, gab. D, p. 22) · TRT-13 PB 2022 (turma mais homogênea pelo boxplot: turma 3, gab. C, p. 23) · IBGE 2017 (estratos de renda e mediana/quartis, gab. B, p. 25).
> - **Desvios em relação à Média e Mediana (2):** SEFAZ-MS 2006 (média: I soma = 0 e III soma dos quadrados mínima; II módulos é falsa, gab. C, p. 37) · SEFAZ-MS 2006 (mediana: só II correta — soma dos valores absolutos dos resíduos é mínima, gab. A, p. 38).
> - **Variância (9):** AMAZUL 2026 (tabela de frequências, $n=15$, variância amostral = $1{,}495$, gab. B, p. 68) · CGE-SP 2025 (amostra de 5 salários, $s^2 = 0{,}78$, gab. B, p. 70) · TCE-GO 2024 (idades 20, 21, 19, 20, 20, $s^2 = 0{,}50$, gab. A, p. 72) · BANESTES 2023 (média, mediana e variância: só III, gab. B, p. 73) · Câmara dos Deputados 2023 ("média dos quadrados dos desvios" = denominador $N$: $3{,}2$, gab. C, p. 75) · SEFAZ-MG 2023 (amostra aleatória simples, variância = $5{,}1$, gab. B, p. 75) · TCE-ES 2022 (80 observações, variância = $0{,}75$, gab. B, p. 76) · CGU 2021 (ativo A tem menor média e menor variância, gab. D, p. 79) · TRT-16 MA 2022 (V.A. discreta, $Var = 8{,}8$, gab. E, p. 80).
> - **Desvio-Padrão (8):** PC-PI 2026 (30 notas com média $M$ e desvio-padrão $D$, gab. A = 0, p. 95) · AMAZUL 2026 (comparação de 4 turmas, I, II e III corretas, gab. E, p. 96) · Pref. SJC 2024 (V.A. com momentos: $\sigma = \sqrt{E(X^2) - [E(X)]^2}$, gab. A, p. 98) · **AFRFB 2023 (Q27)** (menor desvio-padrão entre 5 amostras sem conta: amostra 3, gab. C, p. 99) · BANESTES 2023 (4 grupos de 4 crianças: II e III, gab. D, p. 101) · TRT-13 PB 2022 (amostra de idades, $s = 4$, gab. C, p. 102) · Pref. Paulínia 2021 (10 notas, $\sigma \approx 1{,}1$, gab. C, p. 104) · IMBEL 2021 (desvio-padrão $\approx 2{,}6$, gab. C, p. 105).
> - **Coeficiente de Variação (4):** PC-PI 2026 (álcool na gasolina: $s = 0{,}79$ e $CV = 2{,}7\%$, gab. E, p. 113) · TJ-MS 2024 (amostra de pesos: média coincide com mediana, gab. C, p. 114) · TJ-AP 2024 (salários com $\sigma = 1$ mil + aumento linear de $2{,}5$ mil $\rightarrow$ CV anterior = $25\%$, gab. E, p. 116) · PC-AM 2021 ($\bar{x}=5$, $s^2=25$ $\rightarrow$ $CV = 1$, gab. A, p. 117).

> [!example]- Prova anterior: IBAM 2026 · São Vicente · Q15 (gab. C · preliminar)
> **Trecho usado:** "Coeficiente de Variação (CV) = (desvio padrão / média) × 100%"
> **Como cobrou:** cálculo — equipe A: média R$ 50.000,00 e desvio-padrão R$ 7.500,00; equipe B: média R$ 60.000,00 e desvio-padrão R$ 9.000,00. CV de A = 15% e de B = 15%: a certa é "(C) I, II e III, apenas" (mesma dispersão relativa).
> **Lastro:** PDF p. 8 · Q15

> [!question]- Cobrado nos cadernos do cofre (FCC 24): 24 questão(ões)
> - #3362715 · FCC CGM SP 2025 · gab. a conferir (TEC sem gabarito confiável)
> - #2875992 · FCC MPE AM 2024 · gab. a conferir (TEC sem gabarito confiável)
> - #2273753 · FCC TRT 17ª Região 2022 · gab. a conferir (TEC sem gabarito confiável)
> - #2112462 · FCC TRT 4ª Região 2022 · gab. a conferir (TEC sem gabarito confiável)
> - #2165243 · FCC TRT 23ª Região 2022 · gab. a conferir (TEC sem gabarito confiável)
> - #2235609 · FCC SEFAZ PE 2022 · gab. a conferir (TEC sem gabarito confiável)
> - #877380 · FCC SEFAZ BA 2019 · gab. a conferir (TEC sem gabarito confiável)
> - #675511 · FCC TCE-RS 2018 · gab. a conferir (TEC sem gabarito confiável)
> - #674224 · FCC TRT 14ª Região 2018 · gab. a conferir (TEC sem gabarito confiável)
> - #3358297 · FCC Pref SP 2025 · gab. a conferir (TEC sem gabarito confiável)
> - #3560061 · FCC SEFAZ PI 2025 · gab. a conferir (TEC sem gabarito confiável)
> - #2338934 · FCC TRT 18ª Região 2023 · gab. a conferir (TEC sem gabarito confiável)
> - #758687 · FCC Pref Recife 2019 · gab. a conferir (TEC sem gabarito confiável)
> - #758239 · FCC Pref Recife 2019 · gab. a conferir (TEC sem gabarito confiável)
> - #3407062 · FCC SEAD PI 2024 · gab. a conferir (TEC sem gabarito confiável)
> - #2339197 · FCC TRT 18ª Região 2023 · gab. a conferir (TEC sem gabarito confiável)
> - #2294607 · FCC TRT 5ª Região 2022 · gab. a conferir (TEC sem gabarito confiável)
> - #489891 · FCC ARTESP 2017 · gab. a conferir (TEC sem gabarito confiável)
> - #3863297 · FCC MT 2026 · gab. a conferir (TEC sem gabarito confiável)
> - #3549887 · FCC SEFAZ PI 2025 · gab. a conferir (TEC sem gabarito confiável)
> - #3297353 · FCC TRT 6ª Região 2025 · gab. a conferir (TEC sem gabarito confiável)
> - #2297070 · FCC SEC BA 2022 · gab. a conferir (TEC sem gabarito confiável)
> - #1240050 · FCC ALAP 2020 · gab. a conferir (TEC sem gabarito confiável)
> - #687266 · FCC TRT 2ª Região 2018 · gab. a conferir (TEC sem gabarito confiável)

> [!info]- Ponte do cofre: Medidas Separatrizes, Boxplot e Variância
> - A **Amplitude Interquartílica ($A_{IQ} = Q_3 - Q_1$)** define a altura da caixa do **Boxplot** e a regra de detecção de *outliers* ($Q_1 - 1,5\cdot A_{IQ}$ e $Q_3 + 1,5\cdot A_{IQ}$) em [[MATERIAS/P1 - Estatística#Mediana e Separatrizes]].
> - A soma dos desvios em relação à média ser nula ($\sum (x_i - \bar{x}) = 0$) e a minimização da soma dos desvios quadráticos na média são demonstradas em [[MATERIAS/P1 - Estatística#Médias]].

*Fonte: Estratégia Concursos, "Resumo das Medidas de Dispersão" (ISS-BH) + LDI Estatística, Aula 5 (Medidas de Variabilidade ou Dispersão).*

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
> **O erro clássico:** achar que quanto maior $C_P$, mais afilada (*leptocúrtica*) é a curva. **É o oposto!**
>
> **Por que são inversos:**
>
> | Coeficiente | Leptocúrtica | Por quê |
> | --- | --- | --- |
> | **Momento ($\alpha_4$)** | <span class="g-num">**$\alpha_4 > 3$**</span> | desvios grandes elevados à 4ª potência e concentrações nas caudas aumentam $\alpha_4$ |
> | **Percentílico ($C_P$)** | <mark style="background:rgba(255,0,0,0.25)">**$C_P < 0,263$**</mark> | na curva afilada, $Q_1$ e $Q_3$ ficam muito próximos do centro, diminuindo o numerador ($Q_3 - Q_1$) |
>
> E $C_P > 0,263 \implies$ Platicúrtica.
>
> **Mnemônica:** no Percentílico (**P**), <mark style="background:#fff88f">quem é grande ($> 0,263$) é **P**laticúrtica</mark>.
>
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 6 (Assimetria e Curtose), p. 111–116.

> [!example] 📊 Figura: assimetria ($M_o, M_d, \bar{x}$) e curtose (Leptocúrtica × Mesocúrtica × Platicúrtica)
> Figura ilustrativa (sem lastro). Observe que a cauda longa puxa a média ($\bar{x}$) e que os sinais de $\alpha_4$ e $C_P$ apontam em sentidos opostos.
> ![[Grafico - assimetria e curtose.svg]]

> [!tip]- Foco FCC (SEFAZ-RS): como identificar assimetria olhando um Box Plot
> Sem precisar de conta, olhe a posição da linha da mediana ($Q_2$) dentro da caixa e o comprimento dos bigodes:
> - **Assimétrica positiva (à direita):** mediana mais próxima de $Q_1$, parte superior da caixa ($Q_3 - M_d$) e bigode direito mais longos (típico de **distribuição de renda e faturamento de empresas** — muitos pequenos, poucos muito grandes).
> - **Assimétrica negativa (à esquerda):** mediana mais próxima de $Q_3$, parte inferior da caixa ($M_d - Q_1$) e bigode esquerdo mais longos.
> - **Simétrica:** mediana centralizada na caixa e bigodes de mesmo comprimento ($A_q = 0$).

> [!info]- Ponte do cofre: Moda de Pearson e Desvio Quartílico
> - A dedução do 2º Coeficiente de Pearson ($A_{Md}$) usa diretamente a fórmula empírica da **Moda de Pearson** ($M_o = 3 M_d - 2\bar{x}$) vista em [[MATERIAS/P1 - Estatística#Moda]].
> - O numerador do Coeficiente Percentílico de Curtose ($C_P$) é a **Amplitude Semi-interquartílica / Desvio Quartílico** ($D_Q$) detalhada em [[MATERIAS/P1 - Estatística#Medidas de Dispersão]].


> [!question]- Cobrado nos cadernos do cofre (FCC 3): 3 questão(ões)
> - #2112463 · FCC TRT 4ª Região 2022 · gab. a conferir (TEC sem gabarito confiável)
> - #674219 · FCC TRT 14ª Região 2018 · gab. a conferir (TEC sem gabarito confiável)
> - #2872909 · FCC MPE AM 2024 · gab. a conferir (TEC sem gabarito confiável)

## Medidas de Desigualdade e Concentração
- [ ] status [dom:: 2] [peso:: 2]

**A ideia em uma frase:** mede-se a desigualdade pela distância entre a <mark style="background:#fff88f">curva de Lorenz</mark> e a diagonal da igualdade perfeita; o Gini transforma essa distância em um número de 0 a 1.

Medem o grau de **concentração** de uma variável não negativa (como renda, patrimônio ou **arrecadação de ICMS por contribuinte**) — tema clássico de provas fiscais (Estatística e Finanças Públicas).

- **Curva de Lorenz:** plota no eixo horizontal a <mark style="background:#fff88f">**% acumulada da população**</mark> (ordenada do menor para o maior valor) e no eixo vertical a <mark style="background:#fff88f">**% acumulada da renda/arrecadação**</mark>.
  - A **diagonal de 45°** representa a **igualdade perfeita** (ex.: 40% da população detém exatamente 40% da renda).
  - Quanto mais afastada ("barriguda") a curva ficar abaixo da diagonal, **maior a desigualdade / concentração**.
- **Índice de Gini ($G$):** razão entre a área $A$ (entre a diagonal e a curva de Lorenz) e a área total do triângulo inferior ($A + B = 0{,}5$):
  $$G = \frac{A}{A + B} = 2A, \qquad 0 \le G \le 1$$
  - **$G = 0$:** igualdade perfeita (todos têm o mesmo valor; curva coincide com a diagonal).
  - **$G = 1$:** concentração máxima (um único indivíduo/contribuinte detém 100% do total).
  - **Propriedade de escala:** multiplicar a renda de todos por uma constante positiva $k$ <mark style="background:rgba(255,0,0,0.25)">**não altera** o Índice de Gini</mark> (é invariante à escala, mas somar constante positiva a todos <mark style="background:#fff88f">**reduz** o Gini</mark>).

> [!example] 📊 Figura: curva de Lorenz e Índice de Gini
> Figura ilustrativa (sem lastro). Visualização das áreas $A$ e $B$ e interpretação fiscal do coeficiente de Gini.
> ![[Grafico - curva de lorenz e gini.svg]]

(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/3337?indice=1&materia=982)

## Números Índices
- [ ] status [dom:: 2] [peso:: 2]

**A ideia em uma frase:** Laspeyres e Paasche comparam o preço da <mark style="background:#fff88f">mesma cesta</mark> em dois períodos; o que muda entre eles é de qual período vêm as quantidades.

| Índice de preços | Quantidades usadas |
| --- | --- |
| **Laspeyres** | do período **base** |
| **Paasche** | do período de **interesse** |
| **Fisher** | média geométrica dos dois |

Tanto o índice de Paasche quanto o de Laspeyres são dados justamente pela divisão do preço da cesta em X2 (ano de interesse) pelo preço da cesta em X0 (ano base).

Para uma comparação adequada, a cesta tem que ser exatamente a mesma. Ou seja, só podemos comparar preços se as cestas tiverem as mesmas quantidades dos mesmos produtos. Só podemos comparar uma cesta com duas maçãs e cinco bananas com outra cesta que também contenha duas maçãs e cinco bananas.
O problema é que as quantidades comercializadas, de cada uma das mercadorias (A, B e C), foram se alterando ao longo dos anos. O que fazer?

**No índice de Laspeyres, adotam-se as quantidades do período base.** *No índice de Paasche adotam-se as quantidades do período de interesse.*

![[Captura de Tela 2026-09-02 às 11.07.27.png|752]]

<mark style="background:rgba(163, 67, 31, 0.2)">Nenhum destes dois índices apresenta a propriedade circular.</mark>

**Os índices de quantidade**

![[Captura de Tela 2026-09-02 às 11.08.37.png|814]]

**ÍNDICE DE PREÇOS DE FISHER**
É desejável que, multiplicando-se um índice de preços pelo correspondente índice de quantidades, obtenhamos o índice relativo de valor.

Já vimos que essa igualdade ocorre quando multiplicamos o relativo de preços pelo relativo de quantidades.
Contudo, essa mesma igualdade não ocorre quando multiplicamos o índice de preços de Paasche pelo índice de quantidade de Paasche.

Também não ocorre quando multiplicamos o índice de preços de Laspeyres pelo índice de quantidade de Laspeyres.

Desse modo, foi criado o índice de Fischer, que é a média geométrica entre os índices de Laspeyres e Paasche. O índice de Fischer supre esta lacuna, deixada pelos índices de Laspeyres e Paasche.

O índice de **preços** de Fischer fica:
![[Captura de Tela 2026-09-02 às 11.10.02.png]]

(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/871?indice=1&materia=982)

# Probabilidade
- [ ] status [dom:: 2] [peso:: 20.1]
## Eventos e Espaço Amostral
(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/883?indice=1&materia=882)

- **Experimento / Fenômeno Aleatório:** aquele que possui duas características simultâneas:
  1. Pode ser **repetido indefinidamente** sob condições inalteradas;
  2. Apresenta resultado **incerto**, porém com **padrão conhecido** no longo prazo.
- **Espaço Amostral ($U$ ou $\Omega$):** conjunto de **todos os resultados possíveis** do experimento aleatório.
- **Evento ($A \subseteq U$):** qualquer subconjunto do espaço amostral.
  - **Evento impossível:** $\emptyset$.
  - **Evento certo:** o próprio espaço amostral $U$.
  - **Eventos mutuamente excludentes (disjuntos):** $A \cap B = \emptyset$ (não podem ocorrer juntos).
  - **Eventos exaustivos:** $A \cup B = U$ (a união cobre todo o espaço amostral).

### Axiomas de Kolmogorov e Propriedades

1. **Não negatividade:** $P(A) \ge 0$ para qualquer evento $A$.
2. **Normalização (certeza):** $P(U) = 1$.
3. **Aditividade (eventos disjuntos):** se $A \cap B = \emptyset$, então $P(A \cup B) = P(A) + P(B)$.

Dessas três regras decorrem as propriedades operacionais:
- $0 \le P(A) \le 1$
- $P(\emptyset) = 0$
- $P(A - B) = P(A) - P(A \cap B)$
- Se $A \subseteq B$, então $P(A) \le P(B)$ (monotonicidade)

> [!warning]- Lupa: $P(A) = 0$ não implica $A = \emptyset$!
> - **Ida verdadeira:** $A = \emptyset \implies P(A) = 0$.
> - **Volta FALSA:** <mark style="background:rgba(255,0,0,0.25)">$P(A) = 0 \not\implies A = \emptyset$</mark>.
>
> Em [[#Distribuições Contínuas]], por exemplo, a probabilidade de a variável assumir um valor pontual exato é $0$, embora o ponto pertença ao espaço amostral.

> [!tip]- Ponte com o cofre
> Os conceitos de espaço amostral, eventos e axiomas sustentam [[#Distribuições Discretas]] e [[#Distribuições Contínuas]].
## Problemas Introdutórios de Probabilidade: Eventos Equiprováveis e Abordagem Frequentista

**A ideia em uma frase:** probabilidade é uma fração: <mark style="background:#fff88f">casos favoráveis sobre casos possíveis</mark> quando tudo tem a mesma chance, ou a frequência observada quando se repete o experimento muitas vezes.

- **Definição Clássica (Laplace — eventos equiprováveis):** quando todos os resultados elementares de $U$ têm a mesma chance de ocorrer:

$$P(A) = \frac{n(A)}{n(U)} = \frac{\text{nº de casos favoráveis}}{\text{nº de casos possíveis}}$$

- **Definição Frequentista (ou Empírica):** baseada na <mark style="background:#fff88f">repetição observada do experimento</mark>. Se um evento ocorre $n$ vezes em $N$ repetições, sua **frequência relativa** é:

$$f = \frac{n}{N}$$

  - Pela aproximação empírica (ligada à <mark style="background:#fff88f">**Lei dos Grandes Números**</mark>), quanto maior o número de repetições $N$, mais a frequência relativa se aproxima da probabilidade teórica:

$$P(A) = \lim_{N \to \infty} \frac{n}{N}$$

**Complementos do curso RFB e recalibração FGV — Definições, Combinações de Eventos e Axiomas** *(Estratégia RFB · Estatística, PDF 8 — Probabilidade, p. 3–74)*

- **Três definições de probabilidade** *(p. 8–24)*: **Clássica (Laplace)** (<mark style="background:#fff88f">espaço finito e equiprovável</mark>: $P(A) = n(A)/n(\Omega)$), **Frequentista (Estatística)** (<mark style="background:#fff88f">limite da frequência relativa</mark> quando $n \to \infty$) e **Subjetiva** (<mark style="background:#fff88f">grau de crença pessoal</mark>).
- **Identidades de união e complementar mais cobradas pela FGV** *(p. 39–74)*: $P(A \cup B) = P(A) + P(B) - P(A \cap B)$; inclusão-exclusão para 3 eventos $P(A \cup B \cup C) = P(A)+P(B)+P(C) - P(A\cap B) - P(A\cap C) - P(B\cap C) + P(A\cap B\cap C)$; e Leis de De Morgan $P(\bar{A} \cap \bar{B}) = 1 - P(A \cup B)$.

> [!question]- Cobrado em prova (FGV, 27 questões únicas do PDF Est. 08 — Conceitos, Definições, Combinações e Axiomas)
> - **Conceitos e Definições de Probabilidade (18):** Pref. São Paulo 2022 (gab. D, p. 8) · Pref. Angra dos Reis 2019 (gab. D, p. 11) · PC-RJ 2021 (gab. C, p. 13) · Pref. Salvador 2019 (gab. D, p. 17) · **TCE-RR 2025** (gab. E, p. 24) · TRT-24 MS 2025 (gab. C, p. 25) · Pref. São José dos Campos 2024 (gab. C, p. 26) · TJ-SE 2023 (gab. D, p. 28) · **AFRFB 2023** (gab. B, p. 29) · MP-SC 2022 (gab. B, p. 30) · Pref. Manaus 2021 (gab. C, p. 30) · TRT-16 MA 2022 (gab. C, p. 31) · TRT-13 PB 2022 (gab. D, p. 33) · CBM-RJ 2022 (gab. A, p. 34) · CM Taubaté 2022 (gab. C, p. 35) · CM Taubaté 2022 (gab. B, p. 36) · **TCE-TO 2022** (gab. A, p. 37) · TRT-13 PB 2022 (gab. A, p. 38).
> - **Combinações de Eventos e Axiomas (9):** ALE-RO 2018 (gab. B, p. 43) · SEPOG-RO 2017 (gab. D, p. 56) · Pref. São Paulo 2022 (gab. C, p. 60) · AGENERSA-RJ 2023 (gab. E, p. 61) · Polícia Civil do Estado do Amazonas 2021 (gab. C, p. 62) · Secretaria de Segurança Pública do Estado do Amazonas 2022 (gab. C, p. 63) · Pref. Manaus 2021 (gab. B, p. 64) · TRT-13 PB 2022 (gab. A, p. 65) · Secretaria de Estado de Educação do Rio Grande do Norte 2025 (gab. E, p. 73).

(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/885?indice=1&materia=882)

## Probabilidade Condicional

**A ideia em uma frase:** saber que H ocorreu <mark style="background:#fff88f">encolhe o universo</mark>: a conta passa a ser feita só dentro de H.

Calcula a probabilidade de um evento $E$ ocorrer **sabendo que** o evento $H$ já ocorreu (o que **reduz o espaço amostral** para $H$):

$$P(E \mid H) = \frac{P(E \cap H)}{P(H)}, \quad \text{com } P(H) > 0$$

- **Complementar na condicional:** mantida a mesma condição $H$, vale o complementar:

$$P(E^c \mid H) = 1 - P(E \mid H)$$

> [!warning]- Lupa: não inverta $P(E \mid H)$ com $P(H \mid E)$!
> ```text
> P( E │ H )
>        └─ depois da barra: já aconteceu
>           → denominador: P(H)
> ```
>
> O evento **depois da barra** ($\mid H$) é o que **já aconteceu** e <mark style="background:#fff88f">vai para o **denominador**</mark> ($P(H)$).
>
> Sempre que precisar inverter a ordem da condição ("sabendo o efeito, qual a probabilidade da causa?"), use o [[#Teorema de Bayes]].

> [!tip]- Ponte com o cofre
> Daqui saem diretamente o Teorema da Multiplicação em [[#Probabilidade da Intersecção]] e a partição do universo em [[#Teorema da Probabilidade Total]].

(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/886?indice=1&materia=882)

## Probabilidade da Intersecção

**A ideia em uma frase:** para dois eventos ocorrerem, multiplique a chance do primeiro pela chance do segundo <mark style="background:#fff88f">já contando com o primeiro</mark>.

**P(A∩B) = P(A) × P(B|A)** — fórmula geral da interseção para eventos dependentes.

Generalização para n eventos, mesma lógica encadeada:
- três eventos: P(A∩B∩C) = P(A) × P(B|A) × P(C|A,B)
- quatro eventos: P(A∩B∩C∩D) = P(A) × P(B|A) × P(C|A,B) × P(D|A,B,C)

**Exemplos resolvidos**

Exemplo (sorteio sem reposição): urna com 2 bolas vermelhas e 3 pretas, duas sorteadas sem reposição. P(1ª vermelha e 2ª preta)?
- P(A) = 2/5 (vermelha na 1ª extração)
- P(B|A) = 3/4 (preta na 2ª, restando 1 vermelha e 3 pretas de 4)
- P(A∩B) = 2/5 × 3/4 = 6/20 = 3/10

⚠️ Sem reposição, a probabilidade da 2ª extração muda conforme o resultado da 1ª — eventos dependentes exigem condicionar (P(B|A)), não multiplicar P(A) por P(B) isolados.

Exemplo (3 eventos): Jorge viaja a trabalho. P(avião) = 0,6 (A); dado que vai de avião, P(escala) = 0,4 (B|A); dado que faz escala, P(escala em JK) = 0,3 (C|A,B).
P(A∩B∩C) = 0,6 × 0,4 × 0,3 = 0,072 = 7,2%

(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/887?indice=1&materia=882)

## Probabilidade da União

**A ideia em uma frase:** na união, some as duas chances e <mark style="background:#fff88f">desconte uma vez o que foi contado em dobro</mark>.

**P(A∪B) = P(A) + P(B) − P(A∩B)** — probabilidade de ocorrer A **ou** B (pelo menos um dos dois). O "ou" é inclusivo: vale A sozinho, B sozinho e os dois juntos.

⚠️ Somar P(A) + P(B) conta a interseção duas vezes; por isso se subtrai P(A∩B) uma vez. Esquecer o desconto é a pegadinha clássica.

Dois casos particulares:
- **<mark class="prova" style="background:rgba(0,170,170,0.28)">Mutuamente excludentes** (A∩B = ∅, não ocorrem juntos)</mark>: P(A∩B) = 0, então P(A∪B) = P(A) + P(B).
- **Independentes**: P(A∩B) = P(A) × P(B), então P(A∪B) = P(A) + P(B) − P(A)×P(B).

Três eventos (inclusão–exclusão, os sinais alternam):
- P(A∪B∪C) = P(A) + P(B) + P(C) − P(A∩B) − P(A∩C) − P(B∩C) + P(A∩B∩C)

**Exemplos resolvidos**

Exemplo (dado): A = número par = {2, 4, 6}; B = número maior que 3 = {4, 5, 6}. A∩B = {4, 6}.
P(A∪B) = 3/6 + 3/6 − 2/6 = 4/6 = 2/3

Exemplo (pesquisa): 60% leem o jornal A, 50% leem o B, 30% leem os dois.
- P(A∪B) = 0,6 + 0,5 − 0,3 = 0,8 → 80% leem pelo menos um
- P(nenhum) = 1 − 0,8 = 0,2 → 20% (atalho: o complementar de "A ou B" é "nem A nem B")

> [!example]- Prova anterior: FCC 2026 · SEFAZ-GO (Básicos) · Q14 (gab. C · preliminar)
> **Trecho usado:** "Mutuamente excludentes (A∩B = ∅, não ocorrem juntos): P(A∩B) = 0, então P(A∪B) = P(A) + P(B)."
> **Como cobrou:** cálculo — A e B disjuntos, P(A∪C) = 2/3, P(B∪C) = 3/4 e P(A∪B∪C) = 11/12; a certa é "(C) 1/2"
> **Lastro:** PDF p. 5 · [[FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Básicos)#Q14]]

Ver [[#Probabilidade da Intersecção]] (cálculo de P(A∩B)) e [[#Eventos Independentes e Eventos Mutuamente Excludentes]] (qual dos dois casos particulares usar).

(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/889?indice=1&materia=882)

## Eventos Independentes e Eventos Mutuamente Excludentes

**A ideia em uma frase:** independentes são eventos em que um <mark style="background:#fff88f">não muda a chance do outro</mark>; excludentes são eventos em que um impede o outro.

| Critério | Eventos Independentes | Eventos Mutuamente Excludentes |
|---|---|---|
| **Definição** | $P(A \cap B) = P(A) \cdot P(B)$ | $A \cap B = \emptyset \implies P(A \cap B) = 0$ |
| **Condicional** | $P(B \mid A) = P(B)$ | $P(B \mid A) = 0$ (se $P(A) > 0$) |
| **União** | $P(A \cup B) = P(A) + P(B) - P(A)P(B)$ | $P(A \cup B) = P(A) + P(B)$ |
| **Compatibilidade** | Se $P(A)>0$ e $P(B)>0$, **NUNCA** são mutuamente excludentes | Se $P(A)>0$ e $P(B)>0$, **NUNCA** <mark style="background:rgba(255,0,0,0.25)">são independentes</mark> |

**A independência em detalhe**

- **Eventos Independentes:** a ocorrência de um **não altera** a probabilidade do outro:

$$P(B \mid A) = P(B) \iff P(A \cap B) = P(A) \cdot P(B)$$

  - **Ida e volta:** se são independentes, $P(A \cap B) = P(A)\cdot P(B)$; reciprocamente, se $P(A \cap B) = P(A)\cdot P(B)$, então são independentes.
  - **Extensão aos complementares:** se $A$ e $B$ são independentes, então $(A^c, B)$, $(A, B^c)$ e $(A^c, B^c)$ **<mark style="background:rgba(255,0,0,0.25)">também são independentes</mark>**.
- **Independência de 3 eventos ($A, B, C$):** <mark style="background:#fff88f">exige **todas** as quatro condições</mark> simultaneamente (independência **dois a dois** + independência da **tripla**):

$$P(A \cap B) = P(A)P(B), \quad P(A \cap C) = P(A)P(C), \quad P(B \cap C) = P(B)P(C) \quad \text{e} \quad P(A \cap B \cap C) = P(A)P(B)P(C)$$

  - **Atenção:** saber apenas que $P(A \cap B \cap C) = P(A)P(B)P(C)$ <mark style="background:rgba(255,0,0,0.25)">**não** garante que</mark> $A, B, C$ sejam independentes (nem que sejam independentes dois a dois).

> [!example]- 📊 Gráfico: excludentes × independentes × nem um nem outro (um lançamento de dado)
> Exemplo ilustrativo (sem lastro). Os números saem das fórmulas da tabela acima.
> ![[Grafico - eventos excludentes x independentes.png]]

> [!example]- 📊 Gráfico: independência vista como área
> Exemplo ilustrativo (sem lastro). $P(A \cap B)$ é o retângulo de lados $P(A)$ e $P(B)$.
> ![[Grafico - independencia como area.png]]

> [!warning]- Lupa: a pegadinha clássica de banca!
> Se $P(A) > 0$ e $P(B) > 0$, eventos **mutuamente excludentes são <mark style="background:rgba(255,0,0,0.25)">fortemente dependentes</mark>**:
>
> ```text
> A ocorre
>   │
>   ▼
> a chance de B cai a zero
>   │
>   ▼
> B depende de A
> ```
>
> Em símbolos: $P(B \mid A) = 0 \ne P(B)$. Só poderiam ser ambos <span class="g-cond">se pelo menos um deles</span> tivesse probabilidade $0$.

> [!tip]- Ponte com o cofre
> A independência entre ensaios repetidos é a hipótese central de Bernoulli e Binomial em [[#Distribuições Discretas]].

(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/888?indice=1&materia=882)

## Probabilidade do Evento Complementar

**A ideia em uma frase:** quando for mais fácil contar o que não se quer, calcule isso e <mark style="background:#fff88f">tire de 1</mark>.

O evento complementar $A^c$ (ou $\bar{A}$) reúne todos os elementos de $U$ que **não** pertencem a $A$:

$$P(A^c) = 1 - P(A)$$

Também se aplica a combinações de eventos:
- $P((A \cup B)^c) = 1 - P(A \cup B)$
- $P((A \cap B)^c) = 1 - P(A \cap B)$

- **Leis de De Morgan (tradução direta de enunciados):**

$$P(A^c \cap B^c) = P((A \cup B)^c) = 1 - P(A \cup B) \quad \text{("nem } A \text{ nem } B\text{")}$$

$$P(A^c \cup B^c) = P((A \cap B)^c) = 1 - P(A \cap B) \quad \text{("não ocorrem ambos")}$$

> [!example] 📊 Figura: Leis de De Morgan no Diagrama de Venn (as 4 frases-armadilha)
> Figura ilustrativa (sem lastro). Compare os quadros (3) e (4) para não trocar "nem A nem B" por "não ocorrem ambos".
> ![[Grafico - de morgan venn.svg]]

> [!tip]- Lupa: atalho para "pelo menos um", "nem A nem B" e "não ocorrem ambos"
> | A frase | O evento | A conta |
> | --- | --- | --- |
> | **"Pelo menos um"** | união ($A \cup B$) ou complementar de "nenhum" | $P(\text{pelo menos um}) = 1 - P(\text{nenhum})$ |
> | **"Nem A nem B"** (nenhum) | $(A \cup B)^c = A^c \cap B^c$ | $1 - P(A \cup B)$ |
> | **"Não ocorrem ambos"** | $(A \cap B)^c = A^c \cup B^c$ | $1 - P(A \cap B)$ |
>
> **"Nem A nem B" com eventos independentes:** use <mark style="background:#fff88f">$P(\text{nenhum}) = (1 - P(A))(1 - P(B))$</mark>. **Nunca** $1 - P(A) - P(B)$, que <span class="g-cond">só vale para excludentes</span>.
>
> **"Não ocorrem ambos"** inclui só $A$, só $B$ e nenhum; <mark style="background:rgba(255,0,0,0.25)">exclui apenas o miolo</mark> $A \cap B$.

> [!example]- Prova anterior: FGV 2023 · RFB Analista (Gerais) · Q27 (gab. D · oficial)
> **Trecho usado:** “$P(A^c \cup B^c) = P((A \cap B)^c) = 1 - P(A \cap B) \quad \text{("não ocorrem ambos")}$”
> **Como cobrou:** cálculo — pelo menos 1 dia sem chuva com eventos independentes (0,3 e 0,4): 1 − 0,3×0,4 = 88%
> **Lastro:** PDF p. 8 · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q27]]

> [!tip]- Lupa de prova: Complementar da interseção ('não ocorrem ambos') (padrão de 1 prova)
> **O padrão:** na ATRFB 2023 Q27 (padrão de 1 prova, mas com 6 erros recentes no caderno), a banca pede 'pelo menos um dia sem chuva' com eventos independentes (0,3 e 0,4).
>
> **A armadilha:** trocar um par pelo outro.
>
> ```text
> 1 − P(A∩B)           → 0,88
>   pelo menos um não ocorre
>
> (1 − P(A))(1 − P(B)) → 0,42
>   nenhum dos dois ocorre
> ```
>
> **Como resolver:** traduza a frase antes da conta. 'Pelo menos um sem chuva' = <mark style="background:#fff88f">complementar de 'chuva nos dois'</mark> = `1 − P(S)·P(D)`.

(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/890?indice=1&materia=882)

## Teorema da Probabilidade Total

**A ideia em uma frase:** quando A pode acontecer por vários caminhos, <mark style="background:#fff88f">multiplique dentro de cada caminho e some os caminhos</mark>.

Serve para achar a probabilidade de um evento A <mark class="prova" style="background:rgba(0,170,170,0.28)">quando ele pode acontecer por **caminhos diferentes**</mark>, cada um com a sua probabilidade.

**Condição:** os eventos B₁, B₂, …, Bₙ formam uma **partição** do espaço amostral: são mutuamente excludentes e juntos cobrem tudo, então **P(B₁) + … + P(Bₙ) = 1**.

**P(A) = P(B₁)×P(A|B₁) + P(B₂)×P(A|B₂) + … + P(Bₙ)×P(A|Bₙ)**

Em palavras: percorra cada caminho, multiplique a probabilidade de entrar nele pela probabilidade de A dentro dele (é a [[#Probabilidade da Intersecção]], P(Bᵢ∩A)) e some os caminhos. Na árvore de probabilidades, cada ramo é um produto e a resposta é a soma dos ramos que terminam em A.

**Exemplo resolvido**

Exemplo (fábrica): as máquinas X, Y e Z produzem 50%, 30% e 20% das peças, com 2%, 3% e 5% de defeito. P(peça defeituosa)?
- X: 0,50 × 0,02 = 0,010
- Y: 0,30 × 0,03 = 0,009
- Z: 0,20 × 0,05 = 0,010
- P(defeito) = 0,010 + 0,009 + 0,010 = 0,029 = **2,9%**

⚠️ Antes de aplicar, confira se os P(Bᵢ) somam 100%. Se os caminhos não cobrem tudo, falta um ramo e a conta sai menor.

⚠️ Não confundir com Bayes. A probabilidade total pergunta "qual a chance de A?" e a resposta é a soma acima. Bayes pergunta "sabendo que A ocorreu, qual a chance de ter vindo de Bᵢ?" e usa a probabilidade total como denominador. No exemplo, P(Z | defeito) = 0,010 / 0,029 ≈ 34,5%. Ver [[#Teorema de Bayes]].

> [!example]- Prova anterior: FGV 2023 · RFB (Gerais) · Q25 (gab. E · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Probabilidade total; a certa é "(E) 52%."
> **Lastro:** PDF p. 8 · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q25]]

> [!example]- Prova anterior: FGV 2023 · RFB (Gerais) · Q19 (gab. D · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Probabilidade total (tabela); a certa é "(D) 0,5 e 0,6."
> **Lastro:** PDF p. 7 · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q19]]

> [!example]- Prova anterior: FGV 2023 · RFB Analista (Gerais) · Q29 (gab. B · oficial)
> **Trecho usado:** "P(A) = P(B₁)×P(A|B₁) + P(B₂)×P(A|B₂) + …"
> **Como cobrou:** cálculo — Probabilidade Total com complementar por categoria em tabela = 0,41 (distratora C usa média simples 0,375)
> **Lastro:** PDF p. 8 · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q29]]

> [!tip]- Lupa de prova: Probabilidade Total com tabela de complementares
> **O padrão:** a probabilidade total caiu em 3 provas: SEFAZ-GO 2026 Q15, AFRFB 2023 (Q19 e Q25) e ATRFB 2023 Q29. O padrão é <mark style="background:#fff88f">ponderar as probabilidades condicionais</mark> pelo peso de cada grupo.
>
> **A armadilha:** fazer <mark style="background:rgba(255,0,0,0.25)">média aritmética simples</mark> das taxas (0,375 → faixa C), ignorando a participação de cada categoria.
>
> **Como resolver:**
>
> ```text
> complementar dentro de cada linha
> 1 − p1 − p2
>    │
>    │ × peso da respectiva categoria
>    ▼
> some as categorias
> ```

> [!example]- Prova anterior: FCC 2026 · SEFAZ-GO (Básicos) · Q15 (gab. A · preliminar)
> **Trecho usado:** "quando ele pode acontecer por caminhos diferentes, cada um com a sua probabilidade."
> **Como cobrou:** cálculo — árvore de chuva, trânsito e atraso; a certa é "(A) 11/48" (1/3·3/8 + 2/3·5/32)
> **Lastro:** PDF p. 5 · [[FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Básicos)#Q15]]

> [!tip]- Lupa de prova: Teorema da Probabilidade Total
> **O padrão:** o enunciado dá probabilidades condicionais em quatro caminhos. (padrão de 1 prova, não confirmado)
>
> ```text
> quatro caminhos
> ├─ chuva
> │    ├─ com trânsito → ramo × condicional
> │    └─ sem trânsito → ramo × condicional
> └─ sem chuva
>      ├─ com trânsito → ramo × condicional
>      └─ sem trânsito → ramo × condicional
>
> resposta = soma dos quatro caminhos
> ```
>
> **A armadilha:** as erradas vêm de <mark style="background:rgba(255,0,0,0.25)">somar só dois caminhos</mark> ou de esquecer o peso de cada ramo (1/3 e 2/3); a de 7/48 e a de 13/48 são parciais.
>
> **Como resolver:** monte uma linha por caminho (probabilidade do ramo × probabilidade condicional) e some. Confira que <mark style="background:#fff88f">os pesos do ramo somam 1</mark>.

(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/892?indice=1&materia=882)

## Teorema de Bayes

**A ideia em uma frase:** Bayes responde de trás para a frente: <mark style="background:#fff88f">sabendo o resultado, qual a chance de cada causa</mark>.

Usado quando a questão fornece as probabilidades condicionais na ordem $P(B \mid A_i)$ e pede a probabilidade **invertida** $P(A_i \mid B)$ — ou seja, **inverte eventos *a priori* e *a posteriori***:

$$P(A_i \mid B) = \frac{P(B \mid A_i) \cdot P(A_i)}{\sum_{j=1}^{n} P(B \mid A_j) \cdot P(A_j)} = \frac{P(A_i \cap B)}{P(B)}$$

- **Roteiro prático em 3 passos:**
  1. Identifique a partição inicial (causas / grupos *a priori* $A_1, A_2, \dots, A_n$) e o evento observado *a posteriori* ($B$).
  2. Calcule o **denominador** $P(B)$ pelo [[#Teorema da Probabilidade Total]].
  3. Coloque no **numerador** apenas a parcela do grupo desejado: $P(B \mid A_i) \cdot P(A_i)$.

> [!note]- Exemplo rápido de leitura do enunciado
> Conhece a taxa de inadimplência por faixa de risco ($P(I \mid A), P(I \mid B), P(I \mid C)$) e as proporções de cada faixa ($P(A), P(B), P(C)$), e pergunta: *"dado que o cliente ficou inadimplente, qual a probabilidade de ser do grupo $A$?"* ($P(A \mid I)$) $\implies$ **Bayes**.

> [!example] 📊 Figura: árvore de probabilidade — Probabilidade Total × Teorema de Bayes (cenário fiscal)
> Exemplo ilustrativo (sem lastro). Mostra a diferença visual entre avançar e somar os ramos (Probabilidade Total) e voltar dividindo o ramo específico pela soma total (Bayes).
> ![[Grafico - arvore probabilidade total e bayes.svg]]

**Complementos do curso RFB e recalibração FGV — Condicional, Probabilidade Total, Bayes e Independência** *(Estratégia RFB · Estatística, PDF 8 — Probabilidade, p. 75–183)*

- **Padrão FGV em Probabilidade Condicional e Bayes** *(p. 114–144)*: maior concentração de questões da prova fiscal e de controle (**AFRFB 2023**, **ATRFB 2023**, **TCE-RR 2025** ×5, **CGM Cuiabá 2025**, **TCE-ES 2022**, **TCE-TO 2022**). A banca usa <mark style="background:#fff88f">tabelas de contingência</mark> ($2\times 2$), testes diagnósticos (sensibilidade/especificidade/falso positivo) e urnas/extrações sem reposição.
- **Independência × Exclusão Mútua** *(p. 145–175)*: dois eventos $A$ e $B$ com $P(A) > 0$ e $P(B) > 0$ são **independentes** se $P(A \cap B) = P(A)\cdot P(B)$ (equivalente a $P(A \mid B) = P(A)$), e **mutuamente excludentes** se $P(A \cap B) = 0$. Logo, dois eventos possíveis <mark style="background:rgba(255,0,0,0.25)">**nunca** podem ser simultaneamente independentes e mutuamente excludentes</mark>.

> [!tip]- Lupa FGV: árvore de Bayes, teste diagnóstico e a pegadinha da independência
> **A ideia em uma frase:** se o enunciado já restringe o universo ("sabendo que deu positivo...", "dado que foi sorteado..."), o denominador vira a <mark style="background:#fff88f">soma apenas dos ramos que satisfazem a condição</mark> (Bayes).
>
> **O passo a passo:**
> 1. **Monte a tabela $2\times 2$ com base $1000$ (ou $100$).** Evita erro de fração composta em problemas de falso positivo/auditoria fiscal (AFRFB 2023, TCE-RR 2025).
> 2. **Independência em série/paralelo.** Para $k$ eventos independentes, $P(\text{pelo menos 1 ocorrer}) = 1 - P(\text{nenhum ocorrer}) = 1 - \prod (1 - p_i)$.
>
> **O erro clássico:**
> - confundir <mark style="background:rgba(255,0,0,0.25)">$P(A \mid B)$ com $P(B \mid A)$</mark> (falácia da transposição da condicional);
> - afirmar que eventos mutuamente excludentes são independentes.

> [!question]- Cobrado em prova (FGV, 36 questões únicas do PDF Est. 08 — Condicional, Bayes e Independência)
> - **Probabilidade Condicional, Total e Bayes (31):** Secretaria de Estado da Fazenda do Espírito Santo 2021 (gab. D, p. 82) · ALE-RO 2018 (gab. C, p. 87) · Pref. Angra dos Reis/RJ 2019 (gab. C, p. 92) · DPE RJ Adaptada 2019 (gab. B, p. 94) · FEMPAR 2021 (gab. C, p. 98) · TJ-AL 2017 (gab. D, p. 101) · ALE-RO 2018 (gab. D, p. 105) · DPE-RJ 2018 (gab. A, p. 108) · PC-MG 2025 (gab. D, p. 114) · **CGM Cuiabá 2025** (gab. C, p. 115) · **TCE-RR 2025** (gab. E, p. 116) · **TCE-RR 2025** (gab. B, p. 118) · **TCE-RR 2025** (gab. A, p. 119) · PC-MG 2025 (gab. B, p. 121) · **TCE-RR 2025** (gab. A, p. 123) · **TCE-RR 2025** (gab. D, p. 124) · Pref. São José dos Campos 2024 (gab. C, p. 125) · Pref. São José dos Campos 2024 (gab. C, p. 126) · Pref. São José dos Campos 2024 (gab. B, p. 127) · TJ-SE 2023 (gab. C, p. 128) · Pref. São Paulo 2022 (gab. A, p. 129) · **ATRFB 2023** (gab. D, p. 130) · BANESTES 2023 (gab. B, p. 130) · BANESTES 2023 (gab. D, p. 132) · BANESTES 2023 (gab. B, p. 133) · **AFRFB 2023** (gab. E, p. 134) · **TCE-ES 2022** (gab. C, p. 134) · BANESTES 2023 (gab. A, p. 137) · Pref. Manaus 2021 (gab. C, p. 138) · **TCE-TO 2022** (gab. A, p. 139) · Pref. Manaus 2021 (gab. E, p. 140).
> - **Eventos Independentes (5):** MP-SC 2022 (gab. E, p. 163) · CBM-AM 2021 (gab. D, p. 164) · FUNSAÚDE-CE 2021 (gab. C, p. 174) · FUNSAÚDE-CE 2021 (gab. A, p. 174) · FUNSAÚDE-CE 2021 (gab. A, p. 175).
> - **Complemento de IDs distintos com enunciado compartilhado (2):** TRT-16 MA 2022 (gab. A, p. 141) · TRT-16 MA 2022 (gab. E, p. 143) *(total PDF Est. 08 = 65 FGV únicas)*.

(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/891?indice=1&materia=882)

## Cálculo de Probabilidades Usando Análise Combinatória

**A ideia em uma frase:** a combinatória entra só para <mark style="background:#fff88f">contar os casos favoráveis e os possíveis</mark>; a probabilidade continua sendo a divisão de um pelo outro.

**<mark class="prova" style="background:rgba(0,170,170,0.28)">P = casos favoráveis / casos possíveis</mark>**, <mark style="background:rgba(255,0,0,0.25)">contando os dois por combinação quando a ordem não importa</mark>. As fórmulas de contagem estão em [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]].

Exemplo: urna com 2 bolas vermelhas e 3 pretas; sorteiam-se 2 de uma vez. P(as duas pretas) = C(3,2) / C(5,2) = 3 / 10. Confere com o cálculo em cascata da [[#Probabilidade da Intersecção]]: 3/5 × 2/4 = 3/10.

> [!example]- Prova anterior: FGV 2023 · RFB (Gerais) · Q28 (gab. B · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Probabilidade com combinação; a certa é "(B) 0,5."
> **Lastro:** PDF p. 8 · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q28]]

> [!example]- Prova anterior: FCC 2026 · ISS Manaus (Gerais) · Q25 (gab. C · preliminar)
> **Trecho usado:** "P = casos favoráveis / casos possíveis, contando os dois por combinação quando a ordem não importa. As fórmulas de contagem estão em P1 -…"
> **Como cobrou:** cálculo — 5 relatórios, 2 com erro, os dois primeiros revisados; a certa é "(C) 0,10"
> **Lastro:** PDF p. 7 · [[FCC 2026 - ISS Manaus - AFTM (Gerais)#Q25]]

> [!info]- Ponte (Análise Combinatória — PDF 7 centralizado em RLM)
> Para evitar duplicação entre as fichas de Estatística (Ficha 04, PDF 7 — 55 FGV) e RLM (Ficha 09), a teoria completa de contagem (PFC, permutações, arranjos, combinações e combinações completas) e as respectivas questões FGV ficam concentradas em [[P1 - Raciocínio Lógico#Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)]]. Aqui em Estatística fica o uso aplicado ao cálculo de probabilidades (como [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q28]]).

(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/893?indice=1&materia=882)

## Cálculo de Probabilidade a Partir de Áreas

**A ideia em uma frase:** quando os resultados são pontos de um segmento ou de uma região, <mark style="background:#fff88f">medir substitui contar</mark>: divide-se a medida favorável pela medida total.

Quando o espaço amostral é **contínuo** (um segmento de reta, uma região plana ou um sólido) e todos os pontos têm a mesma chance de escolha (**distribuição uniforme** no domínio), a probabilidade é a razão entre a medida favorável e a medida total (**probabilidade geométrica**):

$$P(A) = \frac{\text{Comprimento / Área / Volume de } A}{\text{Comprimento / Área / Volume de } \Omega}$$

- **Consequência direta (ponte com contínuas):** <mark style="background:#fff88f">um ponto isolado tem área zero</mark>, logo $P(X = x_0) = 0$ — mesmo que o ponto pertença ao espaço amostral (ver [[#Axiomas de Kolmogorov e Propriedades]] e [[#Distribuições Contínuas]]).
- **Aplicação típica em prova:** problemas de encontro em intervalos de tempo (quadrado $[0, T] \times [0, T]$ com faixa $|x - y| \le d$) ou áreas sob funções densidade de probabilidade (f.d.p.) triangulares/retangulares, onde a <mark style="background:#fff88f">área total sob o gráfico</mark> vale sempre **$1$**.

(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/9328?indice=1&materia=882)

---

# Distribuições Discretas
- [ ] status [dom:: 2] [peso:: 9.3] [prova:: 3]

*Fonte: Estratégia Concursos, "Resumo das Distribuições Discretas" (ISS-BH) — seção nova; o cofre não tinha nada sobre distribuições de probabilidade além do que está em Probabilidade (acima).*

## Variáveis Aleatórias Discretas: Esperança, Variância e Covariância

**A ideia em uma frase:** variável discreta assume valores que dá para contar; a prova pede <mark style="background:#fff88f">a conta da média e da variância</mark> ou o reconhecimento da distribuição pelo enunciado.

**1. Esperança, variância e covariância**

- **Função de Distribuição Acumulada (FDA):** $F(x) = P(X \le x)$ (<mark style="background:#fff88f">monótona não decrescente</mark>, de $0$ a $1$; mediana é o valor com $F(\text{Med}) \ge 0{,}5$ e $P(X \ge \text{Med}) \ge 0{,}5$).
- **Esperança Matemática ($\mu = E(X) = \sum x \cdot P(X = x)$) e Variância ($\sigma^2 = \text{Var}(X) = E(X^2) - [E(X)]^2$):**
  - $E(k) = k$, $E(aX + b) = aE(X) + b$, $E(X \pm Y) = E(X) \pm E(Y)$ (sempre!).
  - Se $X, Y$ são **independentes**: $E(X \cdot Y) = E(X) \cdot E(Y)$.
  - $\text{Var}(k) = 0$, $\text{Var}(aX + b) = a^2\text{Var}(X)$ (translação $+b$ **não** muda variância).
- **Covariância, Correlação e Variância da Soma/Diferença:**

$$\text{Cov}(X, Y) = E(XY) - E(X)E(Y), \qquad \rho(X, Y) = \frac{\text{Cov}(X, Y)}{\sigma_X \cdot \sigma_Y}$$

$$\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\,\text{Cov}(X, Y), \qquad \text{Var}(X - Y) = \text{Var}(X) + \text{Var}(Y) - 2\,\text{Cov}(X, Y)$$

  - Se $X, Y$ são **independentes**, então $\text{Cov}(X, Y) = 0$, $\rho = 0$ e $\text{Var}(X \pm Y) = \text{Var}(X) + \text{Var}(Y)$ (<mark style="background:rgba(255,0,0,0.25)">**soma** mesmo na diferença</mark>!).
- **Distribuição Multinomial (generalização da Binomial para $k$ categorias):** em $N$ ensaios independentes com probabilidades $p_1 + \dots + p_k = 1$ e contagens $n_1 + \dots + n_k = N$:

$$P(X_1 = n_1, \dots, X_k = n_k) = \frac{N!}{n_1!\,n_2!\dots n_k!}\,p_1^{n_1} p_2^{n_2}\dots p_k^{n_k}$$

> [!warning]- Lupa: independência $\implies \text{Cov}=0$, mas a recíproca é FALSA!
> ```text
> X e Y independentes ──→ covariância zero
>
> covariância zero
>   ├─ garante: ausência de relação linear
>   └─ não impede: dependência não linear
> ```
>
> Se $X$ e $Y$ são independentes, $\text{Cov}(X, Y) = 0$. Porém, $\text{Cov}(X, Y) = 0$ indica apenas <mark style="background:#fff88f">**ausência de relação linear**</mark>: $X$ e $Y$ <mark style="background:rgba(255,0,0,0.25)">ainda podem ser dependentes</mark> de forma não linear (ex.: $Y = X^2$ com $X$ simétrica em torno de $0$).

**Jogo honesto / justo:** um jogo é matematicamente honesto quando o <mark style="background:#fff88f">valor esperado (esperança) do ganho líquido é zero</mark>: $E(\text{ganho}) = 0 \implies p_{\text{ganhar}} \cdot V_{\text{ganho}} = p_{\text{perder}} \cdot V_{\text{perda}}$.

**2. Qual distribuição usar**

Variável aleatória **discreta** assume valores **enumeráveis** (contagem: 0, 1, 2, 3…). O que a banca testa, além das fórmulas, é **reconhecer no enunciado qual distribuição se aplica** — a palavra-chave que aparece no texto é a pista.

| Distribuição | Quando usar (palavra-chave do enunciado) | P(X=k) | E(X) | V(X) |
| --- | --- | --- | --- | --- |
| **Bernoulli** | um único ensaio, sucesso/fracasso | P(1)=p, P(0)=q | p | p·q |
| **Binomial** | n ensaios **independentes**, **com reposição**, mesma probabilidade p | C(n,k)·pᵏ·<mark style="background:rgba(255,0,0,0.25)">q^(n-k)</mark> | n·p | n·p·q |
| **Geométrica** | nº de ensaios **até o 1º sucesso** | q^(k-1)·p | 1/p | q/p² |
| **Hipergeométrica** | seleção **sem reposição** de população **finita** (N itens, S "sucessos") | [C(S,k)·C(N-S,n-k)] / C(N,n) | n·S/N | n·p·q·(N−n)/(N−1) |
| **Poisson** | nº de eventos **num intervalo fixo** (tempo/espaço), taxa média λ conhecida, sem n definido | e^(-λ)·λᵏ/k! | λ | λ |
| **Uniforme discreta** | todos os valores de a a b <mark style="background:rgba(255,0,0,0.25)">**igualmente prováveis**</mark> | 1/(b-a+1) | (a+b)/2 | [(b-a+1)²-1]/12 |

(q = 1-p em todas as linhas que usam q.)

> [!example] 📊 Figura: mapa de decisão — qual distribuição discreta escolher pelo enunciado
> Figura ilustrativa (sem lastro). Fluxograma com as 4 perguntas em ordem + lembrete dos pares que mais geram confusão (Poisson × Exponencial e Binomial × Hipergeométrica).
> ![[Grafico - mapa decisao distribuicoes discretas.svg]]

**Poisson como limite da Binomial:** <mark style="background:rgba(255,0,0,0.25)">quando n é muito grande e p é muito pequeno</mark> (evento raro), mantendo n·p = λ constante, a Binomial se aproxima da Poisson — é por isso que Poisson não tem "número de tentativas" explícito, só a taxa média λ.

**3. As distribuições em detalhe**

> [!tip]- Distribuição de Bernoulli ($X \sim \text{Ber}(p)$)
> - **Estrutura:** um **único ensaio** com apenas 2 resultados possíveis: **sucesso ($X = 1$)** com probabilidade $p$, ou **fracasso ($X = 0$)** com probabilidade complementar $q = 1 - p$.
> - **Parâmetro único:** $p$ (a distribuição fica totalmente determinada apenas sabendo $p$).
> - **Esperança e Variância:**
>   $$E(X) = 1 \cdot p + 0 \cdot q = p$$
>   $$E(X^2) = 1^2 \cdot p + 0^2 \cdot q = p \implies V(X) = E(X^2) - [E(X)]^2 = p - p^2 = p(1 - p) = p \cdot q$$
> - *Nota:* a média ($p$) corresponde exatamente à frequência relativa de sucessos (valor $1$).
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 10 (Distribuições Discretas), p. 3–7.

> [!tip]- Distribuição Binomial ($X \sim B(n, p)$): soma, simetria e atalhos
> - **Relação com Bernoulli:** a Binomial é a **soma de $n$ variáveis de Bernoulli independentes** com mesmo parâmetro $p$:
>   $$E(X_{\text{Bin}}) = n \cdot E(X_{\text{Ber}}) = n \cdot p \qquad \text{e} \qquad V(X_{\text{Bin}}) = n \cdot V(X_{\text{Ber}}) = n \cdot p \cdot q$$
> - **Propriedade aditiva (soma de Binomiais):** se $X \sim B(n_1, p)$ e $Y \sim B(n_2, p)$ são **independentes** e possuem o **mesmo $p$**, então:
>   $$S = X + Y \sim B(n_1 + n_2,\ p)$$
> - **Simetria e Assimetria da Binomial:**
>   - $p = 0,5$ ($p = q$): distribuição **simétrica**;
>   - $p < 0,5$: **assimétrica positiva** (à direita — cauda mais longa nos valores altos, mais raros);
>   - $p > 0,5$: **assimétrica negativa** (à esquerda — cauda mais longa nos valores baixos);
>   - **Caso especial:** sempre que $n \cdot p$ for um **número inteiro**, esse valor coincide com a média, a mediana e a moda ($M_o = M_d = \bar{x} = n \cdot p$).
> - **Atalho do complementar ("pelo menos um"):**
>   $$P(X \ge 1) = 1 - P(X = 0) = 1 - q^n$$
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 10 (Distribuições Discretas), p. 14–25.

**Complementos do curso RFB e recalibração FGV** *(Estratégia RFB · Estatística, PDFs 9 e 10 — Variáveis e Distribuições Discretas)*

- **Combinação linear de V.A.s e Covariância** *(PDF 9, p. 137–154)*:
  - $\text{Var}(aX \pm bY) = a^2\text{Var}(X) + b^2\text{Var}(Y) \pm 2ab\,\text{Cov}(X, Y)$ e $\text{Cov}(aX + b,\, cY + d) = a \cdot c \cdot \text{Cov}(X, Y)$.
  - **Teste do sinal da correlação:** se $\text{Var}(X + Y) < \text{Var}(X) + \text{Var}(Y)$, então $\text{Cov}(X, Y) < 0$ (variáveis <mark style="background:#fff88f">**negativamente correlacionadas**</mark> — IBGE).
- **Variância da Hipergeométrica (fator de correção para população finita)** *(PDF 10, p. 79–82)*: sendo $p = S/N$ e $q = 1 - p$, a variância é a da Binomial <mark style="background:#fff88f">multiplicada pelo fator de correção</mark> $(N - n)/(N - 1) < 1$:
  $$\text{Var}(X) = n \cdot p \cdot q \cdot \frac{N - n}{N - 1}$$
  Quando $N \gg n$, o fator tende a $1$ e a Hipergeométrica se aproxima da Binomial. Limites do suporte: $\max\{0,\, n - (N - S)\} \le k \le \min\{n, S\}$.
- **Geométrica — falta de memória e parametrização alternativa** *(PDF 10, p. 68–74)*:
  - <mark style="background:#fff88f">**Falta de memória:**</mark> $P(X = m + k \mid X > m) = P(X = k)$ e $P(X \ge k) = q^{k-1}$ (DPE-RJ 2018: já havendo 18 pessoas na fila, a chance de atingir 20 é igual a $P(X = 2) = q \cdot p$).
  - **Parametrização alternativa (nº de fracassos antes do 1º sucesso):** $P(X = k) = q^k \cdot p$ ($k = 0, 1, 2, \dots$), com $E(X) = q/p$.
- **Poisson — propriedade aditiva, mudança de escala e sobredispersão** *(PDF 10, p. 107–117)*:
  - Se $X \sim \text{Poisson}(\lambda_1)$ e $Y \sim \text{Poisson}(\lambda_2)$ são **independentes**, então $X + Y \sim \text{Poisson}(\lambda_1 + \lambda_2)$. Mudando o tamanho do intervalo por um fator $c$, <mark style="background:#fff88f">a taxa vira</mark> $c \cdot \lambda$ (SEFAZ-AM 2022 Q28).
  - <mark>**Sobredispersão**</mark> (TCE-ES 2022): na Poisson, $\text{Var}(X) = E(X) = \lambda$; quando a variância observada é muito maior que a média (razão $R = s^2 / \bar{x} > 1$, na questão $R > 2$), há **sobredispersão** e os dados não se ajustam bem à Poisson.
- **Distribuição Binomial Negativa (ou de Pascal)** *(PDF 10, p. 118–124)*: modela o **número total de ensaios $X$ <mark style="background:#fff88f">até obter o</mark> $k$-ésimo sucesso** (generaliza a Geométrica, que é o caso $k = 1$; na Binomial fixa-se $n$ e conta-se $k$, na Binomial Negativa fixa-se $k$ e conta-se $n$):
  $$P(X = x) = \binom{x - 1}{k - 1} p^k q^{x - k} \quad (x = k, k+1, \dots), \qquad E(X) = \frac{k}{p}, \qquad \text{Var}(X) = \frac{k \cdot q}{p^2}$$
- **Binomial pelo complementar ("mais de um sucesso" — padrão AFRFB 2023 Q29)** *(PDF 10, p. 44)*:
  $$P(X > 1) = 1 - P(X = 0) - P(X = 1) = 1 - q^n - n \cdot p \cdot q^{n-1}$$

**4. Pegadinhas e lupas**

> [!tip]- Lupa: qual distribuição usar — o teste da "reposição" e do "intervalo"
> **A ideia em uma frase:** primeiro pergunte "tem número fixo de tentativas ou é uma taxa por intervalo?"; se tem tentativas fixas, pergunte "é com ou sem reposição?".
>
> ```text
> O que o enunciado dá?
> ├─ taxa média por intervalo, sem número
> │  máximo de ocorrências → Poisson
> ├─ número fixo de tentativas (n), cada
> │  uma sucesso/fracasso
> │    ├─ independentes → Binomial
> │    └─ sem reposição, de grupo pequeno
> │       e finito → Hipergeométrica
> └─ "quantas tentativas até o primeiro
>    sucesso?" → Geométrica
> ```
>
> - **Taxa por intervalo** é de tempo/espaço: "em média 3 clientes por hora", "2 defeitos por metro".
> - **Independentes** quer dizer com reposição, ou população tão grande que reposição não importa.
>
> **O erro clássico:** aplicar Binomial num sorteio <mark style="background:rgba(255,0,0,0.25)">**sem reposição** de uma amostra pequena</mark> (é Hipergeométrica). Quando N é muito maior que n, a diferença entre repor ou não é desprezível e a banca pode aceitar a aproximação binomial; mas, se N e n forem próximos, o erro é grosseiro.
>
> **Outro erro:** esquecer que <mark style="background:rgba(255,0,0,0.25)">**Poisson tem sempre E(X) = V(X) = λ**</mark>. Se a questão der médias e variâncias diferentes chamando de Poisson, ou o enunciado está mal formulado ou a resposta é "não é Poisson".

> [!warning]- 🎯 Meus erros neste heading (12/11/2026) — reconhecer a distribuição
> **O que eu troquei (P19, P21, P22):** usei o **N do lote** como número de ensaios (n é quantas eu tiro), li **contagem total** como **espera até o 1º sucesso**, chamei de binomial um **sorteio único equiprovável** e dei à Poisson a variância da exponencial (1/λ).
> **As três perguntas, nesta ordem:** tem número fixo de tentativas? (não → **Poisson**, taxa por intervalo) → as tentativas repõem? (sim → **binomial**; não → **hipergeométrica**) → a pergunta é "quantas até o 1º sucesso"? (**geométrica**). Um sorteio com todos os valores de a a b igualmente prováveis é **uniforme discreta** — não passa pelas perguntas.
> **Os números que eu troquei:** na hipergeométrica E(X) = **n·S/N**; na Poisson **E = V = λ**, então desvio padrão = **√λ**; na exponencial (vizinho `# Distribuições Contínuas`) média **1/λ** e variância **1/λ²**.
> **Ainda sem item:** Bernoulli e a variância da hipergeométrica.
>
> > [!example]- 📊 Gráfico: binomial(n = 20; p = 0,20) e Poisson(λ = n·p = 4)
> > ![[Grafico - binomial x Poisson.png]]

> [!tip]- Lupa FGV: atalhos de cálculo em Discretas (Q29/RFB 2023 + ERRO 06/12)
> **A ideia em uma frase:** na FGV, "mais de um sucesso" resolve-se pelo <mark style="background:#fff88f">**complementar**</mark> ($1 - P(0) - P(1)$), soma/diferença de V.A.s exige checar o sinal de $\pm 2ab\,\text{Cov}(X,Y)$, e Poisson com variância maior que a média é **sobredispersão**.
>
> **O passo a passo:**
> 1. **Binomial "mais de 1" (AFRFB 2023 Q29):** $n = 4, p = 0{,}5 \implies P(X > 1) = 1 - (1/16) - (4/16) = 11/16 = 0{,}6875$.
> 2. **Geométrica com condição ("já ocorreram $m$..."):** aplique **falta de memória** e reinicie a contagem do zero (DPE-RJ 2018).
> 3. **Poisson em intervalo diferente:** faça regra de três no $\lambda$ antes de jogar em $e^{-\lambda}\lambda^k / k!$.
> 4. **Poisson com $s^2$ dado:** se a questão pedir adequação à Poisson, calcule $R = s^2 / \bar{x}$ (TCE-ES 2022).
> 5. **Combinação linear:** $\text{Var}(aX - bY)$ <mark style="background:rgba(255,0,0,0.25)">**soma** $a^2\text{Var}(X) + b^2\text{Var}(Y)$</mark> e **subtrai** $2ab\,\text{Cov}(X,Y)$.
>
> **O erro clássico:**
> - esquecer de elevar $a$ e $b$ ao quadrado em $\text{Var}(aX \pm bY)$;
> - confundir Binomial ($n$ fixo) com Binomial Negativa ($k$ sucessos fixos);
> - esquecer o fator $(N-n)/(N-1)$ na variância da Hipergeométrica.

> [!example]- Prova anterior: FGV 2023 · RFB (Gerais) · Q29 (gab. D · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Binomial: mais de um sucesso; a certa é "(D) 0,6875."
> **Lastro:** PDF p. 8 · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q29]]

> [!example]- Prova anterior: FGV 2023 · RFB Analista (Gerais) · Q26 (gab. C · oficial)
> **Trecho usado:** "Esperança Matemática ($\mu = E(X) = \sum x \cdot P(X = x)$)"
> **Como cobrou:** cálculo — jogo honesto exige E(ganho) = 0: (1/4)·V − (3/4)·10 = 0 ⇒ V = 30
> **Lastro:** PDF p. 8 · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q26]]

> [!example]- Prova anterior: FGV 2023 · RFB Analista (Gerais) · Q33 (gab. B · oficial)
> **Trecho usado:** "Função de Distribuição Acumulada (FDA): $F(x) = P(X \le x)$"
> **Como cobrou:** conceito — desigualdade estrita P(X > 2) = P(X = 3) = 20% (armadilha D = 30% inclui X = 2)
> **Lastro:** PDF p. 9 · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q33]]

> [!tip]- Lupa de prova: Esperança matemática em jogo honesto e desigualdade estrita
> **O padrão:** ATRFB 2023 Q26, jogo honesto, E(X) = 0; esta regra só apareceu aqui até agora (padrão de 1 prova, não confirmado). A Q33 da mesma prova cobrou a leitura da distribuição com desigualdade estrita. As outras provas do heading trazem outros ângulos (SEFAZ-AM 2022 Q24, esperança; AFRFB 2023 Q29, binomial).
>
> **A armadilha:**
> - **Q33:** incluir o extremo em P(X > 2), marcando 30% (somando X=2) em vez de <span class="g-num">20%, só com X=3</span>;
> - **Q26:** errar o espaço amostral de '> 3' no dado.
>
> **Como resolver:**
> 1. Em variável discreta, cheque se o sinal é <mark style="background:rgba(255,0,0,0.25)">estrito (`>`) ou inclusivo (`≥`)</mark>.
> 2. Em jogo honesto, <mark style="background:#fff88f">iguale ganho esperado a perda esperada</mark> (E(X)=0).

> [!example]- Prova anterior: FGV 2024 · SMF-Cuiabá (Manhã) · Q14 (gab. B · oficial, definitivo)
> **Trecho usado:** "Distribuição Binomial Negativa (ou de Pascal) *(PDF 10, p. 118–124)*: modela o número total de ensaios $X$ até obter o $k$-ésimo sucesso (generaliza a Geométrica,…"
> **Como cobrou:** Distribuição Binomial — variância máxima — Não lembrar que o máximo de $p(1-p)$ ocorre sempre em $p = 1/2$ ($0,25$); a certa é "(B) 10."
> **Lastro:** [[FGV 2024 - SMF-Cuiabá - Auditor Fiscal Tributário (Manhã)#Q14]]

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova I) · Q24 (gab. D · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Média de variável discreta; a certa é "(D) 0,0."
> **Lastro:** PDF p. 6 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova I)#Q24]]

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova I) · Q25 (gab. A · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Variância de variável discreta; a certa é "(A) 1,8."
> **Lastro:** PDF p. 6 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova I)#Q25]]

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova I) · Q28 (gab. A · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Poisson em intervalo de 2 minutos; a certa é "(A) 0,09."
> **Lastro:** PDF p. 6 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova I)#Q28]]

> [!example]- Cobrado em prova (FGV, 36 questões do PDF Est. 9 — Variáveis Discretas)
> - **V.A. Discreta (1):** ATRFB 2023 (distribuição de probabilidade, gab. B = 20%, p. 18).
> - **Esperança / Tendência Central (12):** ATRFB 2023 ($E = 30$ reais, gab. C, p. 45) · PC-AM 2022 (gab. E, p. 46) · SEFAZ-BA 2022 ($E = 6{,}2$, gab. D, p. 47) · **SEFAZ-AM 2022 (Q24)** ($E = 0{,}0$, gab. D, p. 48) · TCE-TO 2022 ($0{,}3$, gab. C, p. 49) · TRT-16 MA 2022 ($8{,}1$ e $10$, gab. A, p. 50) · TRT-13 PB 2022 (I e II, gab. B, p. 55) · Senado 2022 ($13$ reais, gab. B, p. 56) · TJDFT 2022 (decisão de produção por esperança, gab. C, p. 57) · ALE-RO 2018 ($0$, gab. D, p. 58) · COMPESA 2018 ($86{,}12$ L, gab. B, p. 59) · MP-BA 2017 (indiferente se $p=0{,}70$, gab. D, p. 60).
> - **Variância e Desvio-Padrão (13):** TCE-PI 2025 ($4{,}2$, gab. E, p. 100) · Pref. SJC 2024 (momentos, gab. A, p. 101) · TJ-SE 2023 ($0$ e $100$, gab. C, p. 102) · Câmara 2023 (f.p. discreta, gab. A, p. 103) · Câmara 2023 ($3{,}2$, gab. C, p. 104) · **SEFAZ-AM 2022 (Q25)** ($1{,}8$, gab. A, p. 105) · TRT-16 MA 2022 ($8{,}8$, gab. E, p. 106) · TRT-13 PB 2022 ($45{,}8$, gab. D, p. 107) · TRT-13 PB 2022 ($150$, gab. A, p. 108) · FUNSAÚDE-CE 2021 ($3{,}2$, gab. D, p. 109) · IMBEL 2021 ($0{,}65$ e $0{,}1525$, gab. C, p. 110) · FUNSAÚDE-CE 2021 ($10$ e $98$, gab. D, p. 112) · ALE-RO 2018 ($1$, gab. C, p. 113).
> - **Covariância e Correlação (3):** Câmara 2023 (afirmativas sobre correlação, gab. D, p. 137) · TCU 2021 ($\text{Cov} = 0$, gab. D, p. 139) · TJ-AL 2018 (variáveis $X, Y, W$, gab. B, p. 140).
> - **Variância da Soma e Diferença (6):** TJ-SE 2023 ($5$, gab. D, p. 148) · MPE-SC 2022 ($12$, gab. E, p. 148) · IBGE 2017 ($X$ e $Y$ negativamente correlacionadas, gab. E, p. 149) · MP-BA 2017 ($306$, gab. C, p. 150) · IBGE 2016 (gab. B, p. 152) · TJ-BA 2014 ($\rho(X,Z)=0{,}75$ e $\text{Var}(Z+Y)=53$, gab. A, p. 154).
> - **CV e Variância Relativa (1):** TJ-SE 2023 (coeficiente de variação, gab. C, p. 159).

> [!example]- Cobrado em prova (FGV, 37 questões do PDF Est. 10 — Distribuições Discretas)
> - **Uniforme Discreta (1):** FUNSAÚDE-CE 2021 (identificação da Uniforme, gab. B, p. 7).
> - **Binomial (21):** TCE-PE 2025 ($4{,}9\%$, gab. C, p. 33) · CGE-SP 2025 ($0{,}25$, gab. C, p. 34) · TRT-24 MS 2025 ($18\%$, gab. B, p. 35) · CNU 2025 ($91/243$, gab. D, p. 37) · TCE-PI 2025 ($0{,}35$, gab. C, p. 39) · Pref. SJC 2024 (gab. C, p. 40) · TJ-SE 2023 ($25$, gab. B, p. 41) · TJ-SE 2023 Adaptada (Certo, p. 42) · Câmara 2023 ($0{,}20$, gab. E, p. 42) · BANESTES 2023 ($0{,}751$ e $0{,}839$, gab. C, p. 43) · **AFRFB 2023 (Q29)** ($P(X > 1) = 11/16 = 0{,}6875$, gab. D, p. 44) · SEFAZ-MG 2023 ($14\%$, gab. A, p. 45) · TRT-16 MA 2022 ($2{,}5$, gab. D, p. 46) · SEFAZ-ES 2021 ($0{,}34$, gab. A, p. 47) · EPE 2022 ($0{,}98$, gab. E, p. 48) · EPE 2022 ($14{,}5\%$, gab. A, p. 49) · TCU 2021 ($25$, gab. C, p. 50) · TJDFT 2022 (gab. A, p. 51) · FUNSAÚDE-CE 2021 ($np$ e $np(1-p)$, gab. A, p. 54) · ALE-RO 2018 ($18{,}75\%$, gab. D, p. 55) · TJ-AL 2018 (8 pessoas, gab. A, p. 56).
> - **Geométrica (4):** DPE-RJ 2018 (falta de memória: $P(X=20 \mid X>18) = 0{,}16$, gab. D, p. 70) · SEFAZ-MT 2023 ($45\%$ e $50\%$, gab. D, p. 71) · TRT-16 MA 2022 (I, II e III, gab. E, p. 72) · FUNSAÚDE-CE 2021 (identificação da geométrica, gab. C, p. 74).
> - **Hipergeométrica (1):** TJ-AL 2017 ($14/22$, gab. C, p. 89).
> - **Poisson (10):** TRT-24 MS 2025 ($0{,}012$, gab. A, p. 107) · TCE-ES 2023 (anulada, p. 108) · TCE-ES 2022 ($1 - 5e^{-2}$, gab. A, p. 109) · TCE-ES 2022 (**sobredispersão** $R > 2$, gab. A, p. 110) · MPE-SC 2022 ($8{,}5e^{-3}$, gab. D, p. 111) · EPE 2022 (média igual à variância e modelo para eventos raros, gab. C, p. 112) · TRT-16 MA 2022 (identificação de Poisson, gab. E, p. 113) · TRT-16 MA 2022 ($0{,}195$, gab. B, p. 115) · Pref. Paulínia AFT 2021 ($30e^{-0{,}6}$, gab. E, p. 117) · MP-BA 2017 (gab. D, p. 117).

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

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q29 (gab. C · preliminar)
> **Trecho usado:** "Poisson como limite da Binomial: quando n é muito grande e p é muito pequeno"
> **Como cobrou:** conceito — a certa é «(C) … Distribuição Binomial, com parâmetros n = 500 e p = 0,02, … aproximado pela Distribuição de Poisson, com parâmetro λ = n·p = 10»; (E) usa a binomial para o tempo até o primeiro sucesso
> **Lastro:** PDF p. 6 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q29]]

---

# Distribuições Contínuas
- [ ] status [dom:: 2] [peso:: 9.9] [prova:: 2]

**A ideia em uma frase:** em variável contínua, <mark style="background:#fff88f">probabilidade é área sob a curva</mark>; por isso um valor exato tem probabilidade zero e só interessa o intervalo.

Variável aleatória **contínua** assume qualquer valor dentro de um intervalo (não dá pra enumerar). Usa **função densidade de probabilidade (f.d.p.)** em vez da função de probabilidade discreta — a f.d.p. nunca é negativa e a **área total sob a curva vale 1 (100%)**. Consequência importante: **P(X = um valor exato) = 0** sempre; só faz sentido calcular P(a < X < b), a área entre dois pontos.

**1. Uniforme e exponencial**

**Uniforme contínua:** f(x) = 1/(b-a) para a≤x≤b (densidade constante — mesma "altura" em todo o intervalo). E(X) = (a+b)/2, V(X) = (b-a)²/12. Probabilidade de um sub-intervalo = proporção do comprimento (ex.: X uniforme em [0,50], P(X>20) = 30/50 = 0,6).

**Exponencial:** f(x) = λ·e^(-λx), x≥0; F(x) = 1 - e^(-λx) (função acumulada). E(X) = 1/λ, V(X) = 1/λ². <mark class="prova" style="background:rgba(0,170,170,0.28)">Modela **tempo até o próximo evento**</mark> (fila, falha de equipamento). Liga direto com a Poisson: se o número de eventos por intervalo segue Poisson(λ), o **tempo entre eventos** segue Exponencial(λ) — mesma taxa λ, duas perguntas diferentes (quantos eventos × quanto tempo até o próximo).

> [!tip]- Exponencial: falta de memória, confiabilidade e propriedades
> - **Propriedade da falta de memória (sem memória):** o tempo futuro de espera não depende do tempo que já decorreu sem falha:
>   $$P(X > t + s \mid X > s) = P(X > t) = e^{-\lambda t}$$
> - **Confiabilidade / Sobrevivência:** $R(x) = P(X \ge x) = 1 - F(x) = e^{-\lambda x}$. Para $n$ componentes **independentes e redundantes** (em paralelo — só falha se todos falharem), $F_{\text{sistema}}(x) = \prod_{i=1}^n F_i(x)$.
> - **Identidade útil:** na Exponencial, $\sigma = \mu = \frac{1}{\lambda}$, logo o Coeficiente de Variação é sempre **$CV = 1$ ($100\%$)** para qualquer $\lambda > 0$.
> - **Transformação de escala e mínimo:**
>   - Se $X \sim \text{Exp}(\lambda)$ e $Y = k \cdot X$ ($k > 0$), então $Y \sim \text{Exp}(\lambda / k)$.
>   - O **mínimo** de $n$ exponenciais independentes ($Z = \min\{X_1, \dots, X_n\}$) segue $\text{Exp}(\lambda_1 + \dots + \lambda_n)$.
>   - **Pegadinha clássica:** a *soma* de exponenciais independentes **não** segue distribuição Exponencial (segue Erlang / Gama). Além disso, ajuste sempre $x$ e $\lambda$ para a **mesma unidade de tempo** antes de calcular $e^{-\lambda x}$.
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 12 (Distribuições Contínuas), p. 24–31 e 144.

**2. Normal**

**Normal (Gaussiana):** a distribuição contínua mais cobrada em prova. Simétrica em torno da média μ, parametrizada por μ e σ² (ou σ).

**Padronização:** <mark style="background:rgba(255,0,0,0.25)">Z = (X - μ) / σ</mark> transforma qualquer normal em **normal padrão** N(0,1), a única que está tabelada (é assim que se calcula qualquer probabilidade normal na prova — sempre padroniza primeiro, depois consulta a tabela ou usa o Z dado pelo enunciado).

**Regra empírica (68-95-99,7):** aproximadamente 68% dos dados caem em μ±1σ; <mark style="background:rgba(255,0,0,0.25)">95% em μ±2σ</mark>; 99,7% em μ±3σ.

> [!example] 📊 Figura: distribuição Normal — regra empírica (68% – 95% – 99,7%), padronização $Z$ e combinação de normais
> Figura ilustrativa (sem lastro). Note as fatias simétricas ($34{,}1\%$, $13{,}6\%$, $2{,}1\%$) e os dois alertas clássicos: usar $\sigma$ (não $\sigma^2$) em $Z$ e **somar** variâncias mesmo em $X_1 - X_2$.
> ![[Grafico - normal regra empirica e z.svg]]

> [!tip]- Lupa: padronizar e ler o resultado (exemplo ilustrativo)
> **A ideia em uma frase:** toda questão de normal se resolve em dois passos: padronizar (achar Z) e depois olhar a tabela (ou usar o Z que a própria questão fornece).
>
> **Passo a passo** (nota média μ=6,5, variância=4; aprovam os 10% com melhor nota):
>
> ```text
> desvio padrão   σ = √variância = √4 = 2
> 10% melhores    percentil 90 → z ≈ 1,28
> nota mínima     μ + z·σ
>                 = 6,5 + 1,3×2
>                 = 9,1
> ```
>
> - ⚠️ A banca costuma dar **variância**, não desvio padrão: <mark style="background:#fff88f">tire a raiz antes de usar Z</mark>.
> - O z ≈ 1,28 vem da tabela normal padrão e é arredondado a 1,3 em bancas que só tabelam 1 casa.
>
> **O erro clássico:** usar variância (σ²) no lugar de desvio padrão (σ) direto na fórmula de Z. <mark style="background:rgba(255,0,0,0.25)">Z = (X-μ)/σ, nunca /σ²</mark>.
>
> **Outro erro:** esquecer que a tabela normal padrão geralmente só dá a <span class="g-cond">área de 0 até Z</span> (metade da curva). Para P(X>valor) ou P(a<X<b) é preciso somar/subtrair 0,5 (metade da curva) conforme o caso, olhando o desenho antes de decidir a conta.

> [!tip]- Normal: combinações lineares e Aproximação da Binomial
> - **Soma e diferença de Normais independentes:** se $X_1 \sim N(\mu_1, \sigma_1^2)$ e $X_2 \sim N(\mu_2, \sigma_2^2)$ são independentes:
>   - $X_1 + X_2 \sim N(\mu_1 + \mu_2,\ \sigma_1^2 + \sigma_2^2)$
>   - $X_1 - X_2 \sim N(\mu_1 - \mu_2,\ \sigma_1^2 + \sigma_2^2)$ *(atenção: **soma** <mark style="background:rgba(255,0,0,0.25)">as variâncias mesmo na subtração</mark>!)*
>   - Transformação linear: $Y = a X + b \implies Y \sim N(a\mu + b,\ a^2 \sigma^2)$.
> - **Aproximação da Binomial pela Normal (via TCL):** para $X \sim B(n, p)$ com $n$ grande ($np \ge 5$ e $nq \ge 5$), aproxima-se por:
>   $$Y \sim N\big(\mu = np,\ \sigma^2 = np(1-p)\big)$$
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 12 (Distribuições Contínuas), p. 98–106.

**3. Distribuições derivadas da normal e resultados de amostra**

> [!tip]- Distribuições derivadas da Normal: Qui-Quadrado ($\chi^2$), t de Student ($t$) e F de Snedecor ($F$)
> | Distribuição | Construção | Forma e Suporte | Média e Variância | Relações-chave de prova |
> | --- | --- | --- | --- | --- |
> | **Qui-Quadrado ($\chi^2_k$)** | $\sum_{i=1}^k Z_i^2$ ($Z_i \sim N(0,1)$ indep.) | Assimétrica à direita; $(0, +\infty)$ | $E(X) = k$ · $V(X) = 2k$ | Soma de $\chi^2$ indep. soma graus de liberdade; $\chi^2_2 \equiv \text{Exp}(\lambda = 1/2)$; tende à Normal para $k$ grande |
> | **t de Student ($t_k$)** | $T = \frac{Z}{\sqrt{\chi^2_k / k}}$ ($Z$ e $\chi^2_k$ indep.) | Simétrica em $0$; $(-\infty, +\infty)$; **caudas mais pesadas** que $N(0,1)$ | $E(T) = 0$ ($k>1$) · $V(T) = \frac{k}{k-2} > 1$ ($k>2$) | Converge para $N(0,1)$ quando $k \to \infty$; **$k = 1 \implies$ Cauchy** (razão $Z_1/Z_2$, sem média/variância) |
> | **F de Snedecor ($F_{k_1, k_2}$)** | $F = \frac{\chi^2_{k_1} / k_1}{\chi^2_{k_2} / k_2}$ (indep.) | Assimétrica à direita; $(0, +\infty)$ | $E(F) = \frac{k_2}{k_2 - 2} > 1$ ($k_2 > 2$, **só depende de $k_2$**) | **$T_k^2 \sim F_{1, k}$** (quadrado de uma $t_k$ é uma $F$ com $k_1=1, k_2=k$) |
>
> - **Lupa (Cebraspe/FGV):** Se $X, Y \sim N(0, 1)$ independentes, então $\frac{X}{Y} \sim t_1 \equiv \text{Cauchy}$ (não confundir com Normal!). E se a questão pedir a média de $F_{k_1, k_2}$, ignore $k_1$ — ela depende exclusivamente do grau de liberdade do **denominador** ($k_2$).
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 12 (Distribuições Contínuas), p. 121–125, 134–141 e 145–147.

**Complementos do curso RFB e recalibração FGV** *(Estratégia RFB · Estatística, PDF 11 — Distribuições Contínuas, p. 15–144)*

- **Teorema de Fisher-Cochran (<mark style="background:#fff88f">amostra aleatória de população Normal</mark> — base da AFRFB 2023 Q30)** *(p. 116–123)*: se $X_1, \dots, X_n \stackrel{\text{i.i.d.}}{\sim} N(\mu, \sigma^2)$ e $Q = \sum_{i=1}^n (X_i - \bar{X})^2 = (n - 1)S^2$, então:
  1. $\bar{X} \sim N\!\left(\mu,\, \frac{\sigma^2}{n}\right)$;
  2. $\frac{Q}{\sigma^2} = \frac{(n - 1)S^2}{\sigma^2} \sim \chi^2_{n-1}$;
  3. <mark>$\bar{X}$ e $Q$ (logo, $\bar{X}$ e $S^2$) são **independentes**</mark>.
- **Teorema Central do Limite (TCL)** *(p. 103–109)*: para $X_1, \dots, X_n$ i.i.d. com média $\mu$ e variância $\sigma^2$ finitas (<mark style="background:rgba(255,0,0,0.25)">qualquer que seja a distribuição original</mark>) e $n$ <span class="g-cond">suficientemente grande</span>, $\bar{X} \approx N(\mu, \sigma^2/n)$ e $\sum X_i \approx N(n\mu, n\sigma^2)$.
- **Relações cobradas pela FGV** *(p. 54, 88, 141)*:
  - **Soma de $n$ Exponenciais independentes** $\text{Exp}(\lambda)$ segue **Gama($n, \lambda$)** (TRT-13 PB 2022).
  - **Lognormal:** se $\ln(X) \sim N(\mu, \sigma^2)$, padroniza-se $\ln(X)$ para consultar a tabela Normal $\Phi$ (CGU 2021).
  - **Álgebra da $F$ de Snedecor:** se $X \sim \chi^2_n$ e $Y \sim \chi^2_m$ são independentes, então $F = \frac{X/n}{Y/m} = \frac{mX}{nY} \sim F_{n, m}$ (⚠️ <mark style="background:rgba(255,0,0,0.25)">atenção à inversão</mark> de $m$ e $n$ na simplificação — TRT-16 MA 2022).

> [!tip]- Lupa FGV: Fisher-Cochran (Q30), padronização e álgebra de $\chi^2 / t / F$
> **A ideia em uma frase:** na FGV, população Normal dá três resultados simultâneos (Fisher-Cochran), padronização usa <mark style="background:rgba(255,0,0,0.25)">$\sigma$ (não $\sigma^2$)</mark> e a razão de duas $\chi^2$ inverte os graus de liberdade na fração ($mX / nY$).
>
> **Amostra Normal ($\bar{X}$ e $Q$, Q30/RFB 2023):**
> - $\bar{X} \sim N(\mu, \sigma^2/n)$;
> - $Q/\sigma^2 \sim \chi^2_{n-1}$ (<span class="g-cond">nunca $n$ g.l.</span>);
> - $\bar{X} \perp Q$ (<mark style="background:#fff88f">independentes</mark>).
>
> **As outras três contas:**
> 1. **Padronização (SEFAZ-PR 2025, Câmara 2023):** $Z = (X - \mu)/\sigma$; se derem **variância** $\sigma^2$, tire $\sqrt{\sigma^2}$ antes.
> 2. **Combinação de Normais independentes (TJ-AL 2017):** em $3X_5 - 2X_2$ com $X_i \sim N(0,1)$, a variância é $3^2(1) + (-2)^2(1) = 9 + 4 = \mathbf{13}$ (soma sempre).
> 3. **Razão de Qui-Quadrados (TRT-16 MA 2022):** $(X/n) \div (Y/m) = (mX)/(nY) \sim F_{n,m}$.
>
> **O erro clássico:**
> - dizer que $\bar{X}$ e $S^2$ são dependentes na Normal (Q30, falso);
> - usar $n$ graus de liberdade em $Q/\sigma^2$ (o certo é <mark style="background:rgba(255,0,0,0.25)">$n-1$</mark>);
> - esquecer de inverter $m/n$ ao simplificar $F$.

> [!example]- Prova anterior: FGV 2023 · RFB (Gerais) · Q30 (gab. C · oficial)
> **Trecho usado:** o pivô (n−1)S²/σ² ~ qui-quadrado com n−1 g.l. (item III) e a média amostral normal com variância σ²/n (item I). ⚠️ A independência entre a média amostral e Q na população normal, que derruba o item II, vem do teorema de Fisher-Cochran, neste mesmo heading.
> **Como cobrou:** conceito — Distribuição da média e da variância amostral (normal); a certa é "(C) I e III, apenas."
> **Lastro:** PDF p. 8 · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q30]]

> [!tip]- Lupa de prova: Distribuição da média e da variância amostral (normal)
> **O padrão:** a FGV cobrou por conceito (padrão de 1 prova FGV, não confirmado); o heading já tinha caído em 1 prova(s) de outras bancas e tem 6 entrada(s) suas no caderno de erros.
>
> **A armadilha:**
> - **I e III:** X̄ é normal com variância σ²/n, e Q/σ² é qui-quadrado com <span class="g-num">n − 1 g.l.</span>
> - **II erra:** na população normal, <mark style="background:rgba(255,0,0,0.25)">X̄ e Q são independentes</mark>.
>
> **Como resolver:** volte ao trecho da nota: "Qui-Quadrado".

> [!example]- Cobrado em prova (FGV, 53 questões do PDF Est. 11 — Distribuições Contínuas)
> - **Uniforme Contínua (9):** CGE-SC 2023 ($E=1/2$, $V=1/12$, gab. C, p. 15) · BANESTES 2023 ($1$, gab. A, p. 15) · TCE-ES 2022 (gab. A, p. 16) · EPE 2022 ($3{,}0$, gab. B, p. 17) · Pref. Manaus 2021 (I, II e III, gab. C, p. 18) · ALE-RO 2018 (I, II e III, gab. D, p. 19) · ALE-RO 2018 (uniforme em $(0,1)$, gab. A, p. 19) · FUNSAÚDE-CE 2021 (exponencial $\lambda=2$, gab. D, p. 33) · IBGE 2016 (gab. A, p. 36).
> - **Exponencial (12):** TRT-24 MS 2025 (gab. C, p. 46) · TRT-24 MS 2025 (eventos em $t$ horas, gab. A, p. 47) · BANESTES 2023 ($29$ meses, gab. C, p. 49) · TJ-SE 2023 Adaptada (Errado, p. 50) · TCE-TO 2022 ($4$, gab. D, p. 50) · Pref. Manaus 2021 (I e II, gab. B, p. 51) · TCE-TO 2022 (Exponencial, gab. E, p. 52) · TRT-16 MA 2022 ($V = 1/\lambda^2$, gab. C, p. 52) · TRT-13 PB 2022 (V, V, V, gab. E, p. 53) · TRT-13 PB 2022 (soma de $n$ exponenciais $\sim$ **Gama($n, \lambda$)**, gab. B, p. 54) · AMAZUL 2026 ($0{,}162$, gab. A, p. 77) · EPE 2022 ($4960{,}00$, gab. C, p. 78).
> - **Normal (16):** SEFAZ-PR 2025 ($Z = (X-100)/10$, gab. E, p. 79) · Pref. SJC 2025 (V–V–V, gab. A, p. 80) · TRT-24 MS 2025 ($93\%$, gab. E, p. 81) · CPRM 2025 (gab. A, p. 82) · Câmara 2023 ($Z=(X-50)/10$, gab. A, p. 83) · TCE-ES 2022 ($P(-2\le Y\le 2)=68\%$, gab. D, p. 84) · MPE-SC 2022 ($50\%$, gab. D, p. 85) · MPE-SC 2022 (média 12 e variância 16, gab. D, p. 85) · EPE 2022 (I e III, gab. C, p. 86) · TCE-TO 2022 ($Z=(X-\mu)/\sigma$, gab. A, p. 87) · CGU 2021 (Lognormal: $\Phi(2\log 2 + 0{,}2)$, gab. B, p. 88) · FUNSAÚDE-CE 2021 ($0{,}6\%$, gab. B, p. 89) · FUNSAÚDE-CE 2021 (I apenas, gab. A, p. 90) · AMAZUL 2026 ($2$ e $8$, gab. A, p. 93) · IBGE 2017 ($0{,}106$, gab. D, p. 97) · TRT-24 MS 2025 ($7{,}8\%$, gab. B, p. 103).
> - **Soma de Variáveis e TCL (5):** TCE-ES 2022 ($99{,}7\%$, gab. B, p. 106) · PC-AM 2021 (V–V–F, gab. B, p. 107) · TRT-13 PB 2022 ($0{,}42$, gab. C, p. 107) · SEFAZ-ES 2021 (ordenação $y > x > z$, gab. A, p. 109) · FUNSAÚDE-CE 2021 ($\chi^2_n$, gab. B, p. 116).
> - **Qui-Quadrado (4):** TRT-16 MA 2022 ($\chi^2_n$, gab. D, p. 119) · TRT-13 PB 2022 ($\chi^2_{10}$, gab. D, p. 121) · Pref. Manaus 2022 (gab. E, p. 122) · TJ-AL 2018 Adaptada (Errado, p. 123).
> - **t de Student (4):** TJ-SE 2023 (gab. B, p. 131) · ALE-RO 2018 (gab. C, p. 132) · TJ-AL 2018 Adaptada (Errado, p. 133) · MPE-BA 2017 Adaptada (Errado, p. 134).
> - **F de Snedecor (3):** TRT-16 MA 2022 ($mX/nY \sim F_{n,m}$, gab. D, p. 141) · TJ-AL 2017 ($3X_5 - 2X_2 \sim N(0, 13)$, gab. D, p. 143) · MPE-BA 2017 (gab. D, p. 144).

> [!example]- Prova anterior: FCC 2026 · SEFAZ-GO (Básicos) · Q11 (gab. E · preliminar)
> **Trecho usado:** "Modela tempo até o próximo evento (fila, falha de equipamento). Liga direto com a Poisson: se o número de eventos por intervalo segue Poisson(λ), o…"
> **Como cobrou:** conceito — componente que já funciona 500 horas, com vida exponencial; a certa é "(E) é exatamente a mesma, pois a distribuição assume que a chance de falha futura não depende do tempo que já passou". A nota traz a exponencial (tempo até o próximo evento) e a falta de memória; as erradas falam em tempo máximo fixo (A), desgaste (C) e qualidade (D)
> **Lastro:** PDF p. 4 · [[FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Básicos)#Q11]]

> [!info]- Ponte do cofre: TCL, Binomial e Inferência
> - A aproximação da Binomial pela Normal e o uso da tabela $t_{n-1}$ em amostras pequenas ($n < 30$, $\sigma$ desconhecido) conectam-se diretamente a [[MATERIAS/P1 - Estatística#Amostragem e Intervalos de Confiança]].
> - A distribuição $F$ e a $\chi^2$ fundamentam os testes de variância e ANOVA em [[MATERIAS/P1 - Estatística#Testes de Hipóteses]].

*Fonte: Estratégia Concursos, "Resumo das Variáveis Aleatórias Contínuas" (ISS-BH).*

## Variáveis Aleatórias Contínuas e Desigualdade de Chebyshev

- **FDP e FDA contínuas:** $f(x) \ge 0$, $\int_{-\infty}^{+\infty} f(x)\,dx = 1$, $F(x) = P(X \le x) = \int_{-\infty}^{x} f(t)\,dt$ e $P(a < X < b) = P(a \le X \le b) = F(b) - F(a)$ (pois $P(X = x_0) = 0$).
- **Esperança e Variância:** $E(X) = \int_{-\infty}^{+\infty} x\,f(x)\,dx$ e $\text{Var}(X) = E(X^2) - [E(X)]^2 = \int_{-\infty}^{+\infty} x^2 f(x)\,dx - [E(X)]^2$.
- **Desigualdade de Chebyshev (vale para QUALQUER distribuição com média $\mu$ e variância $\sigma^2$ finitas):**

$$P(|X - \mu| \ge \delta) \le \frac{\sigma^2}{\delta^2} \qquad \text{ou, tomando } \delta = k\sigma:\quad P(|X - \mu| \ge k\sigma) \le \frac{1}{k^2}$$

- **Desigualdade Unilateral de Cantelli (apenas uma cauda):**

$$P(X - \mu \ge \delta) \le \frac{\sigma^2}{\sigma^2 + \delta^2}$$

> [!example]- Prova anterior: FGV 2024 · SMF-Cuiabá (Manhã) · Q17 (gab. D · oficial, definitivo)
> **Trecho usado:** — (sem frase decisiva destacada; ver a prova resolvida)
> **Como cobrou:** Distribuição Normal — simetria em torno da média — Esquecer de dividir 19,8% por 2 antes de subtrair de 39,4%; a certa é "(D) 29,5%."
> **Lastro:** [[FGV 2024 - SMF-Cuiabá - Auditor Fiscal Tributário (Manhã)#Q17]]

## Distribuições Conjuntas, Condicionais, FGM e Transformações

- **Momentos e Função Geradora de Momentos (F.G.M.):**
  - $k$-ésimo momento: $\mu'_k = E(X^k)$; $k$-ésimo momento central: $\mu_k = E[(X - \mu)^k]$ ($\mu_1 = 0$, $\mu_2 = \sigma^2$).
  - **F.G.M.:** $M_X(t) = E(e^{tX})$, com $M_X^{(k)}(0) = E(X^k)$ (unicidade: se $M_X(t) = M_Y(t)\ \forall t$, então $X \stackrel{d}{=} Y$).
  - **Propriedades:** $M_{aX+b}(t) = e^{bt} M_X(at)$; se $X, Y$ **independentes**, $M_{X+Y}(t) = M_X(t)\cdot M_Y(t)$.

| Distribuição | F.G.M. $M_X(t)$ |
|---|---|
| **Binomial** $B(n, p)$ | $(p e^t + q)^n$ |
| **Geométrica** $\text{Geo}(p)$ | $\frac{p e^t}{1 - q e^t}$ |
| **Poisson** $\text{Po}(\lambda)$ | $e^{\lambda(e^t - 1)}$ |
| **Exponencial** $\text{Exp}(\lambda)$ | $\frac{\lambda}{\lambda - t}$ ($t < \lambda$) |
| **Normal** $N(\mu, \sigma^2)$ | $\exp\left(\mu t + \frac{\sigma^2 t^2}{2}\right)$ |
| **Qui-Quadrado** $\chi^2_k$ | $(1 - 2t)^{-k/2}$ ($t < 1/2$) |

- **Distribuições Conjuntas, Marginais e Condicionais:**
  - **Independência:** $P(X=x, Y=y) = P(X=x)P(Y=y)$ (discreta) ou $f(x, y) = f_X(x)f_Y(y)$ (contínua).
  - **Condicional:** $P(Y=y \mid X=x) = \frac{P(X=x, Y=y)}{P(X=x)}$ e $f(y \mid x) = \frac{f(x, y)}{f_X(x)}$.
  - **Lei da Esperança Total:** $E(X) = E_Y\big[E(X \mid Y)\big]$.
  - **Lei da Variância Total:** $\text{Var}(X) = E_Y\big[\text{Var}(X \mid Y)\big] + \text{Var}_Y\big[E(X \mid Y)\big]$.
- **Transformação de Variáveis ($Y = h(X)$):**
  - **Discreta:** $P(Y = y) = P(X = h^{-1}(y))$ (somando se $h$ não for injetora).
  - **Contínua pela FDA:** $F_Y(y) = F_X(h^{-1}(y))$ se $h$ é crescente; $F_Y(y) = 1 - F_X(h^{-1}(y))$ se $h$ é decrescente.
  - **Contínua pela FDP (Método Jacobiano 1D):** para $h$ monótona e diferenciável, $f_Y(y) = f_X\big(h^{-1}(y)\big) \cdot \left|\frac{dh^{-1}(y)}{dy}\right|$.
  - **Caso clássico não monótono ($Y = X^2$, $y > 0$):** soma os dois ramos ($+\sqrt{y}$ e $-\sqrt{y}$):

$$f_Y(y) = \frac{f_X(\sqrt{y}) + f_X(-\sqrt{y})}{2\sqrt{y}}, \quad y > 0$$

---

# Amostragem e Intervalos de Confiança
- [ ] status [dom:: 2] [peso:: 7.6] [prova:: 4]

## Técnicas de Amostragem e Erros Amostrais

- **Erro Amostral vs. Erro Não Amostral vs. Viés:**
  - **Erro amostral ($e = \hat{\theta} - \theta$):** inerente ao fato de usar apenas uma amostra em vez do censo; é aleatório, mensurável pelo plano amostral, **diminui com o aumento de $n$** e é <mark style="background:#fff88f">**nulo no censo**</mark>.
  - **Erro não amostral (sistemático / alheio à amostragem):** decorre de falhas no processo (especificação incorreta da população, erro de cobertura / *selection bias*, não-resposta, *volunteer bias*, *attrition bias*). <mark style="background:rgba(255,0,0,0.25)">**Não** é reduzido</mark> aumentando $n$ e <mark style="background:#fff88f">**existe mesmo no censo**</mark>.
  - **Viés do estimador ($b(\hat{\theta}) = E(\hat{\theta}) - \theta$):** <mark style="background:#fff88f">tendência sistemática da fórmula do estimador</mark>; pode e deve ser evitado (ver `## Estimação Pontual`).

### Amostragem Probabilística (cada elemento tem probabilidade conhecida e $> 0$ de ser sorteado)

| Técnica | Como funciona | Característica da população | Fórmula / Regra-chave |
|---|---|---|---|
| **Aleatória Simples (AAS)** | Sorteio equiprovável (com ou sem reposição) | **Homogênea** | $p = \frac{n}{N}$; peso amostral $w = \frac{1}{p} = \frac{N}{n}$ |
| **Sistemática** | Ordena os $N$ elementos, sorteia 1º ponto entre $1$ e $R$ e extrai de $R$ em $R$ | **Homogênea** e finita (evitar periodicidade oculta!) | Razão de extração $R = \lfloor N/n \rfloor$ |
| **Estratificada** | Divide em **estratos** e sorteia elementos **de cada** estrato | **Heterogênea** | Estratos **homogêneos por dentro** e **heterogêneos entre si**; alocação uniforme, proporcional ($n_i = \frac{n}{N}N_i$) ou ótima |
| **Por Conglomerados (Clusters)** | Divide em **grupos** e sorteia **alguns grupos** para analisar **todos** os elementos deles (ou em múltiplos estágios) | **Heterogênea** (unidade amostral = o grupo!) | Conglomerados **heterogêneos por dentro** e **homogêneos entre si** (cada grupo é uma miniatura da população) |
| **Múltipla / Multiestágio** | Combina técnicas em etapas sucessivas (ex.: sorteia municípios $\to$ bairros $\to$ domicílios) | Grande escala / dispersão geográfica | Reduz custo mantendo validade probabilística |

> [!warning]- Lupa: Estratificada vs. Conglomerados (não inverta!)
> | | Estratificada | Conglomerados |
> | --- | --- | --- |
> | Dentro do grupo | <mark style="background:#fff88f">**homogêneos**</mark> | <mark style="background:rgba(255,0,0,0.25)">**heterogêneos**</mark> |
> | Entre os grupos | **diferentes** | **similares** |
> | Sorteio | **alguns de TODOS** os estratos | **ALGUNS grupos**, e analisa **todos** os seus elementos |
> | Unidade amostral | indivíduo | o conglomerado |

### Amostragem Não Probabilística (escolha sem probabilidade conhecida de seleção)

**A ideia em uma frase:** se não há sorteio com chance conhecida, a amostra é <mark style="background:#fff88f">não probabilística</mark>; com sorteio, dá para estimar a população com margem de erro.

**1. Como escolher a amostra**

- **Conveniência (acessibilidade):** seleciona quem está mais próximo/acessível; sem rigor estatístico.
- **Julgamento (intencional):** pesquisador escolhe segundo **critério próprio**.
- **Cotas:** respeita as **proporções** dos subgrupos da população (como na estratificada proporcional), **mas** a seleção final dentro de cada cota é <mark style="background:rgba(255,0,0,0.25)">**não probabilística**</mark>.
- **Tipicidade:** seleciona casos julgados "típicos" ou representativos de cada subgrupo.
- **Voluntários:** próprios indivíduos se oferecem para responder (gera **viés de autosseleção**).
- **Bola de Neve (*snowball*):** participantes iniciais indicam conhecidos; útil para **populações raras ou de difícil acesso**.

> [!warning]- Lupa: pegadinha clássica de FGV e CESPE — Cotas é NÃO probabilística!
> ```text
> Há sorteio aleatório?
> ├─ sim → probabilísticas
> │    AAS, Sistemática, Estratificada
> │    e Conglomerados
> └─ falta dentro dos subgrupos
>      → Cotas: NÃO probabilística
> ```
>
> A amostragem por **cotas** até usa proporções conhecidas da população, mas <mark style="background:rgba(255,0,0,0.25)">falta o sorteio aleatório</mark> dentro dos subgrupos.

**Complementos do curso RFB e recalibração FGV — Amostragem e Lei dos Grandes Números** *(Estratégia RFB · Estatística, PDF 12 — Amostragem e Lei dos Grandes Números, p. 3–76)*

- **Alocação na Amostragem Estratificada** *(p. 20–30)*:
  - **Uniforme:** $n_i = n / L$ (mesmo tamanho em todos os $L$ estratos).
  - **Proporcional:** $n_i = n \cdot \frac{N_i}{N}$ (proporcional ao tamanho do estrato; amostra autoponderada).
  - **Ótima de Neyman:** minimiza a variância de $\bar{x}_{\text{est}}$ para $n$ fixo alocando mais unidades nos estratos <mark style="background:#fff88f">**maiores e mais heterogêneos**</mark>: $n_i = n \cdot \frac{N_i S_i}{\sum_{j=1}^L N_j S_j}$ (com custos distintos $c_i$, divide-se por $\sqrt{c_i}$).
- **Lei dos Grandes Números (LGN)** *(p. 3–13)*: para variáveis aleatórias i.i.d. com média $\mu$, à medida que $n \to \infty$, a média amostral $\bar{X}_n$ converge para $\mu$ — <mark style="background:#fff88f">**em probabilidade**</mark> (LGN Fraca: $\lim_{n\to\infty} P(|\bar{X}_n - \mu| > \varepsilon) = 0$) e <mark style="background:#fff88f">**quase certamente**</mark> (LGN Forte). ⚠️ <mark style="background:rgba(255,0,0,0.25)">Não confundir **LGN**</mark> (diz que $\bar{X}_n$ converge para o **valor** $\mu$) com **TCL** (diz que a **distribuição** padronizada de $\bar{X}_n$ converge para a **Normal**).

## Distribuições Amostrais: Fator de Correção e Variância

- **Fator de correção para população finita (<span class="g-cond">amostragem sem reposição</span>):** quando a população tem tamanho $N$ finito (regra prática: $n/N > 5\%$), multiplica-se a variância da média (ou proporção) amostral por $\frac{N - n}{N - 1}$:

$$\text{Var}(\bar{X}) = \frac{\sigma^2}{n} \cdot \frac{N - n}{N - 1}, \qquad EP(\bar{X}) = \frac{\sigma}{\sqrt{n}} \cdot \sqrt{\frac{N - n}{N - 1}}$$

  - Como $\frac{N - n}{N - 1} < 1$, a correção **reduz** a variância e o erro padrão (aumenta a precisão).
- **Distribuição amostral da variância ($S^2$):** para amostra de uma população normal, o estimador não viesado é:

$$s^2 = \frac{\sum_{i=1}^n (X_i - \bar{X})^2}{n - 1}, \qquad \frac{(n - 1)S^2}{\sigma^2} \sim \chi^2_{n - 1}$$

## Estimação Pontual: Propriedades e Métodos

| Propriedade | Definição / Critério | Observação de prova |
|---|---|---|
| **Suficiência** | O estimador utiliza **toda** a informação da amostra sobre $\theta$ | Condição necessária para eficiência máxima |
| **Não viés (Não tendencioso)** | $E(\hat{\theta}) = \theta$ (viés $b(\hat{\theta}) = E(\hat{\theta}) - \theta = 0$) | $s^2$ com $n-1$ é não viesado; com $n$ é viesado |
| **Eficiência** | Entre os não viesados, possui a **menor variância** possível | Limite inferior de Cramér-Rao: $\text{Var}(\hat{\theta}) \ge \frac{1}{I(\theta)}$ |
| **Consistência** | $\lim_{n \to \infty} P(\|\hat{\theta}_n - \theta\| > \varepsilon) = 0$ (converge em probabilidade) | $\bar{X}$, $\hat{p}$ e $s^2$ são todos consistentes |

- **Erro Quadrático Médio (EQM):** mede a qualidade global combinando variância e viés:

$$EQM(\hat{\theta}) = E\big[(\hat{\theta} - \theta)^2\big] = \text{Var}(\hat{\theta}) + \big[b(\hat{\theta})\big]^2$$

  - Para estimador não viesado ($b = 0$), $EQM(\hat{\theta}) = \text{Var}(\hat{\theta})$.

- **Métodos de Estimação (comparativo direto):**
  - **Método dos Momentos:** <mark style="background:#fff88f">iguala momentos amostrais aos populacionais</mark>. Gera $\bar{X}$ para $\mu$ e $\frac{\sum(X_i - \bar{X})^2}{n}$ para $\sigma^2$ (**viesado**).
  - **Método da Máxima Verossimilhança (EMV):** maximiza $L(\theta)$ / $\ln L(\theta)$. Gera $\hat{p}$ para proporção; na Normal, gera $\bar{X}$ para $\mu$ e $\frac{\sum(X_i - \bar{X})^2}{n}$ para $\sigma^2$ (**viesado**, <mark style="background:rgba(255,0,0,0.25)">mas consistente e assintoticamente eficiente</mark>).
  - **Método dos Mínimos Quadrados (MQO):** minimiza a soma dos quadrados dos desvios; gera $\bar{X}$ para $\mu$ e $\hat{p}$ para $p$.

> [!warning]- Lupa: eficiência e EMV da variância
> **Eficiência:** <span class="g-cond">só compare eficiência</span> entre estimadores **com mesmo viés**.
>
> ```text
> Os estimadores têm o mesmo viés?
> ├─ sim (em regra, ambos não viesados)
> │    → compare a eficiência
> └─ não, um tem viés menor/maior
>      → compare pelo EQM
> ```
>
> **EMV da variância:** divide por $n$ (não por $n-1$), logo é <mark style="background:rgba(255,0,0,0.25)">**viesado**, porém **consistente**</mark> (o viés desaparece quando $n \to \infty$).

## Intervalo de confiança: da amostra para a população
- [ ] status [dom:: 2] [peso:: 3]

**2. Da amostra para a população: a distribuição da média e da proporção**

**Distribuição amostral da média:** se tiramos várias amostras de tamanho n de uma população com média μ e variância σ², a média de cada amostra (x̄) também é uma variável aleatória, com **E(X̄) = μ** e **Var(X̄) = σ²/n** (população infinita, ou amostragem com reposição) — o **erro padrão** da média é <mark style="background:rgba(255,0,0,0.25)">√(σ²/n) = σ/√n</mark>. Quanto maior n, menor a dispersão de x̄ em torno de μ.

**Teorema Central do Limite (TCL):** para n **suficientemente grande** (regra prática: n≥30), a distribuição amostral da média se aproxima de uma **Normal**, mesmo que a população original não seja normal. É o TCL que autoriza usar Z (em vez de outra distribuição) em praticamente qualquer teste/IC com amostra grande.

**Distribuição amostral da proporção:** E(p̂) = p, Var(p̂) = p(1-p)/n — mesma lógica da média, aplicada a uma proporção amostral.

**3. O intervalo de confiança**

**Intervalo de Confiança (IC) para a média:**
- σ **conhecido** (ou n≥30, usando s no lugar de σ pelo TCL): **<mark class="prova" style="background:rgba(0,170,170,0.28)">IC = x̄ ± z_(α/2) · (σ/√n)</mark>**
- σ **desconhecido** e n<30 (população normal): **IC = x̄ ± t_(α/2, n-1) · (s/√n)**, com n-1 graus de liberdade

<mark class="prova" style="background:rgba(0,170,170,0.28)">**Margem de erro** = a metade do intervalo</mark> = z_(α/2)·(σ/√n) (ou o termo equivalente com t).

**IC para proporção:** p̂ ± z_(α/2) · √[p̂(1-p̂)/n]

**Valores de z tabelados (decorar, caem direto em prova):**

| Nível de confiança | α | z_(α/2) |
| --- | --- | --- |
| 90% | 0,10 | 1,645 |
| 95% | 0,05 | 1,96 |
| 99% | 0,01 | 2,576 |

> [!example] 📊 Figura: amostragem probabilística (4 técnicas) e interpretação frequentista do Intervalo de Confiança
> Figura ilustrativa (sem lastro). À esquerda: contraste visual entre Estratificada (homogêneo dentro, sorteia de todos) e Conglomerados (heterogêneo dentro, sorteia alguns grupos inteiros). À direita: 95% dos ICs construídos capturam o $\mu$ fixo, e como $n$ e $(1-\alpha)$ alteram a largura do intervalo.
> ![[Grafico - amostragem e intervalo confianca.svg]]

> [!tip]- Foco FCC (SEFAZ-RS): amostragem e IC na prática da auditoria fiscal
> - **Estratificada na fiscalização:** dividir notas fiscais por **faixa de valor** (pequenas, médias, grandes) — cada faixa é homogênea por dentro e o auditor sorteia notas de **todas** as faixas (garantindo cobertura nas notas de alto valor).
> - **Conglomerados na fiscalização:** escolher aleatoriamente **algumas filiais ou meses** (cada um contendo operações variadas) e auditar **100%** das notas daqueles grupos selecionados.
> - **Relação quadrática no tamanho da amostra ($n \propto 1/e^2$):** para **reduzir a margem de erro pela metade** mantendo o mesmo nível de confiança, a FCC cobra direto que é preciso **quadruplicar ($4\times$)** o tamanho da amostra $n$ (não dobrar!).

> [!tip]- Lupa: mais confiança não é de graça — a troca entre confiança e precisão
> **A ideia em uma frase:** aumentar n **encolhe** o intervalo; aumentar o nível de confiança **alarga** o intervalo. São <mark style="background:#fff88f">efeitos opostos</mark>, e a banca gosta de misturar os dois numa mesma questão.
>
> ```text
> intervalo de partida     ├────────┤
>
> n aumenta                  ├────┤
> (mais preciso)
>
> confiança 95% → 99%    ├────────────┤
> (menos preciso)
> ```
>
> **O erro clássico:** achar que 95% de confiança significa "95% de chance de o parâmetro estar dentro **deste** intervalo calculado". Tecnicamente errado: o parâmetro populacional é **fixo** (não é aleatório); <mark style="background:rgba(255,0,0,0.25)">o que varia é o intervalo</mark>, que muda a cada amostra nova.
>
> **A leitura correta (frequentista):** se o processo de amostragem fosse repetido muitas vezes, <span class="g-num">**95% dos intervalos construídos**</span> conteriam o verdadeiro parâmetro.
>
> É sutil, mas é exatamente esse tipo de frase que a banca usa para testar (V/F) se o candidato decorou a fórmula sem entender o conceito.

> [!tip]- Lupa FGV: Estratificada × Conglomerados × Cotas e LGN × TCL
> **A ideia em uma frase:** a FGV ama cobrar o contraste entre estes três tipos.
>
> | Tipo | Marca | Seleção |
> | --- | --- | --- |
> | **Estratificada** | homogênea por dentro | sorteia de todos |
> | **Conglomerados** | heterogênea por dentro | sorteia alguns grupos inteiros |
> | **Cotas** | proporções fixadas | <mark style="background:rgba(255,0,0,0.25)">**não probabilística**</mark> |
>
> **O passo a passo:**
> 1. **Cheque se há <mark style="background:#fff88f">sorteio aleatório com $p_i > 0$ conhecido</mark>.** Se não há (conveniência, julgamento, cotas, bola de neve), é **não probabilística** (EPE 2024; TJ-AL 2018; IBGE 2017).
> 2. **Amostragem sistemática ($R = N/n$):** sorteia-se o 1º elemento em $[1, R]$ e somam-se múltiplos de $R$. Cuidado se a lista tiver **periodicidade** (viés sistemático).
> 3. **LGN:** garante convergência da média amostral para $\mu$.
> 4. **TCL:** garante forma Normal para a distribuição de $\bar{X}$ com $n$ grande.
>
> **O erro clássico:** classificar **cotas** como probabilística ou inverter a homogeneidade interna/externa de estratos e conglomerados.

> [!example]- Prova anterior: FGV 2023 · RFB Analista (Gerais) · Q34 (gab. A · oficial)
> **Trecho usado:** "IC = x̄ ± z_(α/2) · (σ/√n)"
> **Como cobrou:** cálculo — σ² = 100 ⇒ σ = 10, n = 64, z = 1,96 ⇒ 44,65 ± 2,45 = (42,2; 47,1)
> **Lastro:** PDF p. 9 · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q34]]

> [!tip]- Lupa de prova: IC para média com variância populacional dada
> **O padrão:** o intervalo para a média com variância conhecida caiu em 2 provas (ISS Manaus 2026 Q24 e ATRFB 2023 Q34). O heading tem 4 provas; as outras cobraram tamanho de amostra (SEFAZ-GO 2026 Q12) e margem de erro (SEFAZ-MT 2026 Q30).
>
> **A armadilha:** usar a variância `σ² = 100` direto na fórmula em vez de <mark style="background:rgba(255,0,0,0.25)">extrair o desvio padrão `σ = 10`</mark>.
>
> ```text
> O enunciado deu...
> ├─ variância σ² = 100
> │    → extraia o desvio: σ = 10
> │         → só então divida por √n
> └─ desvio padrão σ
>      → divida por √n
> ```
>
> **Como resolver:** <mark style="background:#fff88f">confira sempre se o enunciado deu variância</mark> (`σ²`) ou desvio padrão (`σ`) antes de dividir por `√n`.

> [!question]- Cobrado em prova (FGV, 31 questões únicas do PDF Est. 12 — Amostragem)
> - **Amostragem Probabilística (25):** DPE-RJ Adaptada 2019 (gab. B, p. 22) · TJDFT 2022 (gab. C, p. 27) · IBGE 2017 (gab. A, p. 43) · **TCE-RR 2025** (gab. A, p. 44) · TJ-AP 2024 (gab. B, p. 45) · EPE 2024 (gab. A, p. 46) · SES-MT 2024 (gab. C, p. 47) · **CVM 2024** (gab. E, p. 48) · TJ-SE 2023 (gab. E, p. 50) · TJ-SE 2023 (gab. B, p. 50) · TRT-13 PB 2022 (gab. D, p. 51) · TRT-16 MA 2022 (gab. C, p. 52) · MP-SC 2022 (gab. B, p. 54) · FUNSAÚDE-CE 2021 (gab. E, p. 54) · DPE-RJ 2018 (gab. B, p. 55) · ALE-RO 2018 (gab. A, p. 56) · ALE-RO 2018 (gab. D, p. 56) · TJ-AL 2017 (gab. B, p. 57) · TJ-AL 2017 (gab. E, p. 58) · MP-BA 2017 (gab. D, p. 59) · IBGE 2016 (gab. E, p. 60) · TJ-RO 2015 (gab. A, p. 61) · TJ-BA 2014 (gab. D, p. 61) · DPE-RJ 2014 (gab. B, p. 62) · DPE-RJ 2014 (gab. D, p. 63).
> - **Amostragem Não Probabilística (6):** IBGE 2017 (gab. A, p. 69) · EPE 2024 (gab. B, p. 70) · TJ-AL 2018 (gab. C, p. 71) · MP-BA 2017 (gab. B, p. 72) · IBGE 2017 (gab. D, p. 73) · IBGE 2016 (gab. C, p. 74).

> [!example]- Prova anterior: FCC 2026 · ISS Manaus (Gerais) · Q24 (gab. C · preliminar)
> **Trecho usado:** "σ conhecido (ou n≥30, usando s no lugar de σ pelo TCL): IC = x̄ ± z(α/2) · (σ/√n)"
> **Como cobrou:** cálculo — n = 400, x̄ = 100, σ = 20, z = 1,96; a certa é "(C) [98,04; 101,96]"; a (A) dobra a margem
> **Lastro:** PDF p. 7 · [[FCC 2026 - ISS Manaus - AFTM (Gerais)#Q24]]

> [!example]- Prova anterior: FCC 2026 · SEFAZ-GO (Básicos) · Q12 (gab. D · preliminar) e FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q30 (gab. D · preliminar)
> **Trecho usado:** "Margem de erro = a metade do intervalo = z_(α/2)·(σ/√n) (ou o termo equivalente com t)."
> **Como cobrou:** cálculo — menor tamanho de amostra para estimar uma proporção com erro menor que 2% e confiança de 90% (Z = 1,64); a certa é "(D) 1681" (n = z²·p(1−p)/e² com p = 0,5). A nota traz a margem de erro, não o isolamento do n
> **Como cobrou:** conceito — a certa é «(D) aumentar o tamanho da amostra … sem precisar abrir mão de um nível de confiança elevado»; (C) reduz a confiança de 99% para 90%
> **Lastro:** PDF p. 4 · [[FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Básicos)#Q12]] · PDF p. 6 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q30]]

> [!info]- Ponte
> Liga-se a [[P2 - Estatística Aplicada#Amostragem aplicada à seleção de contribuintes]], [[#Estimação Pontual: Propriedades e Métodos]] (consistência via LGN) e [[#Dimensionamento da Amostra e ICs Complementares]] (cálculo de $n$ mínimo).

*Fonte: Estratégia Concursos, "Resumo sobre Distribuição Amostral" (ISS-BH), mais fórmulas-padrão de intervalo de confiança.*

## Dimensionamento da Amostra e ICs Complementares

**A ideia em uma frase:** quanto <mark style="background:#fff88f">menor o erro que se aceita, maior a amostra</mark>; e, como o erro entra ao quadrado, a amostra cresce rápido.

**1. O tamanho da amostra**

- **Tamanho mínimo da amostra ($n$) dado o erro máximo tolerado ($e$):**
  - **Para a média ($\sigma$ conhecido):**

$$n = \left(\frac{z_{\alpha/2} \cdot \sigma}{e}\right)^2$$

  - **Para a proporção ($p$):**

$$n = \frac{z_{\alpha/2}^2 \cdot p(1 - p)}{e^2}$$

    - Sem estimativa prévia de $p$, adota-se o <mark style="background:#fff88f">**pior caso (variância máxima)**</mark>: $p = 0{,}5 \implies p(1-p) = 0{,}25$ (sempre arredonde $n$ <mark style="background:rgba(255,0,0,0.25)">**para cima**</mark>).

**2. Os outros intervalos de confiança**

- **IC para diferença de médias (duas populações independentes, variâncias conhecidas):**

$$IC(\mu_1 - \mu_2) = (\bar{X}_1 - \bar{X}_2) \pm z_{\alpha/2} \sqrt{\frac{\sigma_1^2}{n_1} + \frac{\sigma_2^2}{n_2}}$$

- **IC para a variância populacional ($\sigma^2$) via Qui-Quadrado ($\chi^2_{n-1}$):**

$$IC(\sigma^2) = \left[\frac{(n - 1)s^2}{\chi^2_{\text{sup}}} \; ; \; \frac{(n - 1)s^2}{\chi^2_{\text{inf}}}\right]$$

> [!warning]- Lupa: atenção à assimetria da Qui-Quadrado no IC de $\sigma^2$
> A distribuição $\chi^2$ é **assimétrica à direita** e <mark style="background:#fff88f">vai no **denominador**</mark>. Por isso os limites se cruzam:
>
> ```text
> χ² MAIOR (cauda direita, α/2)
>    └─→ limite INFERIOR do IC
>
> χ² MENOR (cauda esquerda, α/2)
>    └─→ limite SUPERIOR do IC
> ```
>
> - O valor crítico **maior** é $\chi^2_{\text{sup}}$ e produz o <mark style="background:rgba(255,0,0,0.25)">limite **inferior**</mark>.
> - O valor crítico **menor** é $\chi^2_{\text{inf}}$ e produz o limite **superior**.

**3. Máxima verossimilhança e a ligação do intervalo com o teste**

**Complementos do curso RFB e recalibração FGV — Estimação** *(Estratégia RFB · Estatística, PDF 13 — Estimação Pontual e Intervalar, p. 36–191)*

- **Propriedades extras do EMV (Máxima Verossimilhança)** *(p. 108, 116)*: possui <mark>**invariância**</mark> (se $\hat{\theta}$ é EMV de $\theta$, então $g(\hat{\theta})$ é EMV de $g(\theta)$) e **distribuição assintoticamente normal** (INPE 2024). Na Normal, o EMV de $(\mu, \sigma^2)$ é $\left(\bar{X},\; \frac{(n-1)s^2}{n}\right)$ (SES-MT 2024).
- **Dualidade IC × Teste Bilateral (padrão AFRFB 2023 Q31)** *(p. 171–191)*: dado um IC de confiança $1 - \alpha$ (ex.: $95\% \implies \alpha = 5\%$), qualquer valor hipotético $\theta_0$ **dentro** do IC <mark style="background:rgba(255,0,0,0.25)">**não é rejeitado**</mark> no teste bilateral a $\alpha$; qualquer $\theta_0$ **fora** do IC <mark style="background:#fff88f">**é rejeitado**</mark> a $\alpha$ ([[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q31]]).

> [!tip]- Lupa FGV: EMV, dimensionamento de $n$ e dualidade IC × Teste (Q31)
> **A ideia em uma frase:** na FGV, o EMV da variância divide por $n$ (escreve-se $\frac{n-1}{n}s^2$), o dimensionamento de proporção sem $p$ prévio usa $p=0{,}5$ com arredondamento **para cima**, e o IC decide o teste bilateral sem conta.
>
> **Q31/AFRFB 2023 (IC 95% = $(0{,}18;\, 0{,}22)$):**
>
> ```text
> Onde está p₀?
> ├─ dentro do intervalo
> │    → NÃO rejeita H₀ a 5%
> └─ fora do intervalo
>      → rejeita H₀ a 5%
> ```
>
> **Dimensionamento de $n$ (SEFAZ-MG 2023, CGU 2021, TJ-SE 2023):** $n = \frac{z^2 \cdot p(1-p)}{e^2}$. Sem $p$, use $p(1-p)=0{,}25$ e <mark style="background:#fff88f">arredonde **sempre para cima**</mark> (ex.: $1536{,}6 \rightarrow 1537$).
>
> **Estimador "bom" (TCE-PI 2025):** **não tendencioso** ($E(\hat{\theta}) = \theta$) e **variância pequena** (eficiente).
>
> **O erro clássico:**
> - arredondar $n$ para baixo;
> - usar $\hat{p}$ no denominador do teste de proporção (<mark style="background:rgba(255,0,0,0.25)">no IC é $\hat{p}$, no teste é $p_0$</mark>);
> - esquecer que o EMV tem **invariância**.

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova I) · Q26 (gab. E · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Intervalo de confiança para proporção; a certa é "(E) (0,475; 0,525)."
> **Lastro:** PDF p. 6 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova I)#Q26]]

> [!example]- Cobrado em prova (FGV, 50 questões do PDF Est. 13 — Estimação Pontual e Intervalar)
> - **Distribuição Amostral (7):** EPE 2024 (I e II, gab. D, p. 36) · TCE-PA 2024 ($8{,}91$, gab. A, p. 38) · TCE-ES 2022 ($E(\bar{X})=t$, $P \approx 2{,}5\%$, gab. E, p. 39) · SEFAZ-BA 2022 ($\mu$ e $\sigma^2/4$, gab. D, p. 40) · TRT-13 PB 2022 (V–V–V, gab. E, p. 41) · TRT-16 MA 2022 ($0{,}995$, gab. A, p. 42) · TRT-16 MA 2022 ($0$, gab. A, p. 44).
> - **Estimação Pontual (23):** TCE-PI 2025 (não tendencioso e variância pequena, gab. C, p. 102) · SES-MT 2024 ($T_1, T_2, T_3$, gab. C, p. 102) · INPE 2024 (mínimos quadrados, gab. E, p. 104) · Pref. Vitória 2024 (V–F–F, gab. D, p. 104) · TCE-GO 2024 (II, gab. B, p. 105) · STN 2024 (I, II e III, gab. E, p. 106) · TJ-RR 2024 (V–F–V–V, gab. B, p. 107) · SES-MT 2024 (EMV: $\bar{X}$ e $(n-1)s^2/n$, gab. D, p. 108) · CVM 2024 ($0{,}91$, gab. D, p. 108) · TJ-RR 2024 ($0{,}48$, gab. D, p. 111) · Pref. Vitória 2024 (gab. E, p. 112) · INPE 2024 ($0{,}05$, gab. C, p. 113) · CVM 2024 ($1/200$, gab. D, p. 114) · INPE 2024 (EMV: **invariância** e **assintoticamente normal**, gab. B, p. 116) · TJ-AP 2024 ($5$, gab. E, p. 117) · TJ-AP 2024 (propriedades dos estimadores, gab. D, p. 118) · TJ-RR 2024 (I, II e III, gab. E, p. 119) · TJ-SE 2023 (gab. A, p. 120) · Câmara 2023 (I e II, gab. B, p. 121) · CGE-SC 2023 ($3$ e $4/3$, gab. B, p. 122) · TRT-16 MA 2022 ($(2X_3+3X_4)/5$, gab. C, p. 123) · PC-AM 2021 (gab. D, p. 125) · TRT-16 MA 2022 (gab. B, p. 127).
> - **Estimação Intervalar e Dimensionamento (20):** TCE-PI 2025 ($\bar{x} \pm zs/\sqrt{n}$, gab. D, p. 171) · SES-MT 2024 ($(16{,}9;\, 24{,}7)$, gab. A, p. 172) · Pref. Vitória 2024 ($(4{,}70;\, 6{,}26)$, gab. A, p. 173) · Pref. Vitória 2024 ($(56{,}08;\, 63{,}92)$, gab. C, p. 174) · TJ-RR 2024 ($(5{,}7;\, 6{,}3)$, gab. C, p. 175) · TJ-MS 2024 ($n=666$, gab. E, p. 176) · SES-MT 2024 ($(0{,}51;\, 0{,}59)$, gab. B, p. 177) · Pref. Vitória 2024 ($(0{,}266;\, 0{,}454)$, gab. B, p. 178) · INPE 2024 ($2\%$, gab. B, p. 179) · SES-MT 2024 ($n=1067$, gab. C, p. 180) · CVM 2024 ($50$, gab. D, p. 180) · CVM 2024 ($28$, gab. D, p. 182) · TJ-SE 2023 ($n=1.537$, gab. E, p. 184) · TJ-SE 2023 (erro menor com $n$ maior, gab. D, p. 185) · **SEFAZ-MG 2023** ($n=16.642$, gab. D, p. 186) · TRT-13 PB 2022 ($n=4.160$, gab. E, p. 187) · **CGU 2021** ($n=1.537$, gab. E, p. 188) · **SEFAZ-ES 2021** ($(27{,}94;\, 28{,}46)$, gab. A, p. 188) · TRT-13 PB 2022 ($(19{,}43;\, 21{,}57)$, gab. A, p. 190) · **SEFAZ-AM 2022 (Q26)** ($(0{,}475;\, 0{,}525)$, gab. E, p. 191).

> [!tip]- Ponte com o cofre
> O pivô $\frac{(n-1)S^2}{\sigma^2} \sim \chi^2_{n-1}$ usa [[#Distribuições Contínuas]] e fundamenta o teste qui-quadrado de variância em [[#Testes de Hipóteses]].

---

# Testes de Hipóteses
- [ ] status [dom:: 2] [peso:: 9.9] [prova:: 3]

**A ideia central:** parte de uma afirmação sobre um parâmetro populacional (**H0**) e usa os dados de uma amostra para decidir se há evidência estatística suficiente para **rejeitá-la**.

**H0 (hipótese nula):** <mark class="prova" style="background:rgba(0,170,170,0.28)">a afirmação testada, assumida verdadeira até prova em contrário</mark> — geralmente vem com "=", "≤" ou "≥".
**H1 (hipótese alternativa):** o que se aceita **se** H0 for rejeitada — é a negação de H0, com "≠", "<" ou ">".

**1. Os tipos de teste e os dois erros**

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

**α (nível de significância)** = P(erro tipo I) = <mark style="background:rgba(255,0,0,0.25)">probabilidade de rejeitar H0 sendo ela verdadeira</mark>. Fixado **antes** de olhar a amostra (valores usuais: 5% e 1%).
**β** = P(erro tipo II) = <mark class="prova" style="background:rgba(0,170,170,0.28)">probabilidade de não rejeitar H0 sendo ela falsa</mark>. <mark style="background:rgba(255,0,0,0.25)">**Potência do teste = 1-β**</mark> = probabilidade de rejeitar H0 corretamente quando ela é de fato falsa.

⚠️ α e β **não** têm relação direta simples (não somam 1) — para n fixo, reduzir um tende a aumentar o outro; a forma de reduzir os dois ao mesmo tempo é **aumentar o tamanho da amostra**.

**2. As estatísticas de teste e o p-valor**

**Estatística de teste para a média** (mesma lógica do IC, "de trás para frente"):
- σ conhecido (ou n≥30, usa s): **Z = (x̄ - μ) / (σ/√n)**
- σ desconhecido e n<30: **t = (x̄ - μ) / (s/√n)**, com n-1 graus de liberdade

**Estatística de teste para proporção:** Z = (p̂ - p) / √[p(1-p)/n]

**p-valor:** probabilidade de obter uma estatística de teste **igual ou mais extrema** que a observada, assumindo H0 verdadeira. Regra de decisão equivalente à comparação com o valor crítico: **p-valor < α → rejeita H0**; **p-valor ≥ α → não rejeita H0**.

**3. O passo a passo e um exemplo resolvido**

**Passo a passo padrão de resolução:**
1. Escrever H0 e H1 a partir do enunciado (a palavra-chave — "igual", "maior", "diferente" — define o tipo de teste).
2. Fixar α (o nível de significância, normalmente dado na questão).
3. Calcular a estatística de teste (Z ou t) com os dados da amostra.
4. Comparar com o valor crítico tabelado (de acordo com α e o tipo de teste) **ou** comparar o p-valor com α.
5. Decidir: estatística dentro da região crítica (ou p-valor < α) → **rejeita H0**. Fora (ou p-valor ≥ α) → **não rejeita H0** — nunca "aceita H0"; é só "não há evidência suficiente para rejeitar".

> [!tip]- Lupa: um teste de hipóteses inteiro, do enunciado à decisão
> **A ideia em uma frase:** o teste é sempre a mesma sequência de 5 passos; só muda se usa Z ou t, e se a região crítica é de um lado só ou dos dois.
>
> **O caso** (exemplo ilustrativo): um órgão afirma que o tempo médio de atendimento é de 10 minutos. Um auditor suspeita que na prática é **maior** que isso. Colhe uma amostra de n=36 atendimentos: x̄=10,8 min, desvio padrão amostral s=2,4 min. Usa α=5%.
>
> ```text
> 1. H0: μ = 10    H1: μ > 10
>    "maior que" → unilateral à direita
>
> 2. n = 36 ≥ 30 → pelo TCL, usa Z
>
> 3. Z = (10,8 − 10) / (2,4/√36)
>      = 0,8 / (2,4/6)
>      = 0,8 / 0,4
>      = 2,0
>
> 4. z crítico = 1,645
>    2,0 > 1,645 → dentro da região crítica
>
> 5. rejeita H0
> ```
>
> - **O Z:** entra mesmo sem conhecer o σ populacional (usa s no lugar de σ).
> - **O z crítico:** 1,645 é tabelado para α=5%, unilateral à direita; decorar junto com os valores do IC.
> - **A conclusão:** há evidência estatística, a 5% de significância, de que o tempo médio de atendimento é maior que 10 minutos.
>
> **O erro clássico:**
> - montar teste bilateral quando o enunciado pede unilateral, ou o contrário. <mark style="background:#fff88f">Quem decide é a palavra em H1</mark>: "diferente de" → bilateral; "maior/menor que" → unilateral;
> - no teste bilateral, usar z_(α) em vez de <mark style="background:rgba(255,0,0,0.25)">**z_(α/2)**</mark> no valor crítico (o α se divide entre as duas caudas);
> - trocar Z por t (ou o contrário). Decida **antes** de calcular, olhando se σ é conhecido e se n≥30.
>
> **Ponte com IC:** o intervalo de confiança (1-α) em torno do parâmetro corresponde à região de **não rejeição** de um teste **bilateral** com o mesmo α. Se o valor de H0 cai <span class="g-cond">**fora** do IC</span>, o teste bilateral equivalente rejeitaria H0. É um atalho útil quando a questão já deu o IC pronto e só pergunta se "rejeitaria H0" para um valor específico.

**4. Os outros testes**

> [!tip]- Testes paramétricos complementares: 2 médias, pareado, proporção e variância ($\chi^2$ e $F$)
> - **Teste para 2 Médias Independentes:**
>   - Variâncias conhecidas: $Z = \frac{(\bar{x}_1 - \bar{x}_2) - (\mu_1 - \mu_2)}{\sqrt{\frac{\sigma_1^2}{n_1} + \frac{\sigma_2^2}{n_2}}}$
>   - **Teste $t$ para Amostras Pareadas** (*antes e depois* nos mesmos indivíduos): trabalha-se com a diferença $d_i = x_{1i} - x_{2i}$:
>     $$t = \frac{\bar{d} - \Delta_0}{s_d / \sqrt{n}} \sim t_{n-1}$$
> - **Teste para Proporção (1 população):**
>   $$Z = \frac{\hat{p} - p_0}{\sqrt{\frac{p_0(1 - p_0)}{n}}}$$
>   - **Pegadinha clássica ($IC \times \text{Teste}$):** no **Teste de Hipóteses**, o denominador usa **$p_0$** (valor da hipótese nula $H_0$, assumida verdadeira), enquanto no **Intervalo de Confiança** usa-se $\hat{p}$ (da amostra)!
> - **Teste para 1 Variância (Distribuição $\chi^2$):**
>   $$\chi^2_{n-1} = \frac{(n - 1) \cdot s^2}{\sigma_0^2}$$
> - **Comparação de 2 Variâncias / Homogeneidade (Distribuição $F$):** sob $H_0: \sigma_A^2 = \sigma_B^2$, usa-se a razão das variâncias amostrais:
>   $$F_{n_A-1,\ n_B-1} = \frac{s_A^2}{s_B^2}$$
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 16 (Testes de Hipóteses), p. 51–95, 111–125 e 197.

> [!tip]- Testes Qui-Quadrado ($\chi^2$): Aderência, Independência e Homogeneidade
> Aplicável a variáveis qualitativas nominais ou categóricas. A estatística de teste mede o afastamento entre as frequências observadas ($O_i$) e esperadas ($E_i$) sob $H_0$:
> $$\chi^2_{\text{obs}} = \sum \frac{(O_i - E_i)^2}{E_i}$$
> - **Regra de decisão (sempre unilateral à direita):** rejeita $H_0$ se $\chi^2_{\text{obs}} > \chi^2_{\text{crítico}}$ (quanto maior a discrepância entre observado e esperado, maior o $\chi^2_{\text{obs}}$).
> - **Os 3 tipos de Teste Qui-Quadrado:**
>   1. **Aderência:** testa se uma amostra segue um modelo probabilístico / proporções teóricas especificadas em $H_0$ (generalização multinomial). Graus de liberdade: $k = C - 1$ (ou $C - 1 - m$, se $m$ parâmetros forem estimados da amostra).
>   2. **Independência (Tabela de Contingência $L \times C$):** testa se duas variáveis categóricas são independentes ($H_0$: não há associação). Frequência esperada da célula $(i, j)$:
>      $$E_{ij} = \frac{\text{Total da Linha } i \times \text{Total da Coluna } j}{\text{Total Geral}}$$
>      Graus de liberdade: $k = (L - 1)(C - 1)$.
>   3. **Homogeneidade:** testa se diferentes subpopulações (grupos) possuem a mesma distribuição de probabilidade para uma variável categórica ($H_0$: distribuições idênticas). Mesma fórmula de $E_{ij}$ e $k = (L - 1)(C - 1)$.
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 16 (Testes de Hipóteses), p. 146–152 e 197.

> [!tip]- Testes Não Paramétricos: Kappa, Wilcoxon e Mann-Whitney
> Usados quando **não** se pode assumir normalidade ou os dados estão em escala nominal/ordinal:
> - **Coeficiente Kappa de Cohen ($\kappa$):** avalia a **concordância entre dois avaliadores/diagnósticos** descontando o acaso ($H_0: \kappa = 0$):
>   $$\kappa = \frac{p_o - p_e}{1 - p_e}$$
>   onde $p_o$ é a proporção observada de concordâncias e $p_e$ é a proporção esperada ao acaso.
> - **Teste de Wilcoxon (postos sinalizados):** alternativa não paramétrica ao **teste $t$ pareado** (2 amostras **dependentes/pareadas**, ex.: antes e depois). Descarta empates ($d=0$), ordena $|d_i|$ em postos e compara as somas dos postos positivos e negativos ($T = \min(|S_+|, |S_-|)$; rejeita $H_0$ se $T < T_{\text{crítico}}$).
> - **Teste de Mann-Whitney (soma de postos / $U$):** alternativa não paramétrica ao **teste $t$ para amostras independentes** (2 grupos não pareados, escala pelo menos ordinal). Ordena todos os valores juntos em postos e calcula $U_1, U_2$ a partir das somas dos postos $R_1, R_2$.
> - **Lupa de prova:** **W**ilcoxon = **pareado**; **M**ann-Whitney = **independente**!
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 16 (Testes de Hipóteses), p. 177–192.

**5. Pegadinhas e lupas**

> [!tip]- Foco FCC (SEFAZ-RS): analogia da autuação fiscal (Erro Tipo I × Tipo II × p-valor)
> Para nunca mais inverter os dois erros quando a banca escreve o caso como narrativa (padrão FCC em SEFAZ-CE e SEFAZ-MT 2026), traduza imediatamente para uma **auditoria fiscal**:
> - **$H_0$ (presunção inicial):** contribuinte **regular** (sem irregularidade / sem efeito).
> - **$H_1$ (suspeita do fisco):** contribuinte **irregular** (há sonegação / há efeito).
>
> | Decisão do Auditor | Contribuinte Regular ($H_0$ verdadeira) | Contribuinte Irregular ($H_0$ falsa) |
> | --- | --- | --- |
> | **Autuar (Rejeitar $H_0$)** | **Erro Tipo I ($\alpha$)** — falso positivo: autua quem está regular | **Acerto — Potência ($1 - \beta$)** — pega o sonegador |
> | **Não autuar (Não rejeitar $H_0$)** | **Acerto ($1 - \alpha$)** — libera quem está regular | **Erro Tipo II ($\beta$)** — falso negativo: deixa passar a sonegação |
>
> - **Pegadinha nº 1 da FCC sobre o p-valor:** o p-valor **NÃO** é a probabilidade de $H_0$ ser verdadeira (nem a "probabilidade de inocência do contribuinte"). Ele é a probabilidade de observar dados tão ou mais extremos que os da amostra **assumindo que $H_0$ é verdadeira** — na prática, é o **menor nível de significância $\alpha$** com o qual ainda se rejeita $H_0$.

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

> [!tip]- Lupa FGV: Testes de Hipóteses — $\alpha$ discreto, p-valor e g.l. em $t$ e $\chi^2$ (ERRO 12/11)
> **A ideia em uma frase:** na FGV, $\alpha = P(\text{cair na região crítica} \mid H_0)$ vale até para Poisson/Binomial; não rejeitar a $5\%$ implica $\text{p-valor} > 5\%$; e os graus de liberdade decidem a alternativa em $t$ e $\chi^2$.
>
> **Erro Tipo I em distribuição discreta (Nova Iguaçu AFTM 2024):** se a regra rejeita $H_0: \lambda=20$ quando $X \ge 27$, então $\alpha = P(X \ge 27 \mid \lambda = 20)$.
>
> **Decisão pelo p-valor (CGE-SC 2023, TCE-RR 2025):**
> - <mark style="background:#fff88f">rejeitou a $5\%$ $\iff$ $\text{p-valor} < 5\%$</mark>;
> - **não rejeitou** a $5\%$ $\iff$ $\text{p-valor} > 5\%$;
> - p-valor exatamente igual a $5\%$: muitos livros rejeitam ($\text{p-valor} \le \alpha$); siga a regra do enunciado.
>
> **Graus de liberdade:**
>
> | Situação | $g.l.$ | Prova |
> | --- | --- | --- |
> | $t$, uma só média, $\sigma$ desconhecido | $n - 1$ | SEFAZ-AM 2022 Q27: $n = 16$, $15$ g.l. |
> | $t$, 2 médias independentes, $\sigma$ igual desconhecido | $n_1 + n_2 - 2$ | |
> | $\chi^2$, tabela de contingência $L \times C$ | <mark style="background:rgba(255,0,0,0.25)">$(L-1)(C-1)$</mark> | SEFAZ-AM 2022 / TJ-SE 2023: $20$ g.l. |
>
> **O erro clássico:**
> - chamar p-valor de "probabilidade de $H_0$ ser verdadeira";
> - confundir $\alpha$ com $\beta$;
> - usar $L \times C$ em vez de $(L-1)(C-1)$ no Qui-Quadrado.

> [!example]- Cobrado em prova (FGV, 46 questões do PDF Est. 14 — Testes de Hipóteses)
> - **Conceitos Fundamentais (3):** TCE-RR 2025 Adaptada 1 (Errado, p. 13) · TCE-RR 2025 Adaptada 2 (Errado, p. 14) · EPE 2024 ($H_a: \mu < 720$, gab. A, p. 14).
> - **Tipos de Erros (6):** Pref. Nova Iguaçu AFTM 2024 ($\alpha = P(X \ge 27 \mid \lambda=20)$, gab. D, p. 29) · TJ-RR 2024 ($0{,}64$, gab. C, p. 30) · TJ-SE 2023 (potência = rejeitar $H_0$ falsa, gab. A, p. 30) · TRT-13 PB 2022 ($0{,}02$ e $0{,}79$, gab. A, p. 31) · TRT-13 PB 2022 (I e II, gab. B, p. 32) · IMBEL 2021 (I somente, gab. A, p. 33).
> - **Testes para a Média (10):** SES-MT 2024 ($\alpha = P(Z > 2) \approx 0{,}023$, gab. A, p. 73) · SES-MT 2024 ($37{,}968$, gab. B, p. 73) · Pref. Vitória 2024 ($31{,}312$, gab. C, p. 74) · CVM 2024 ($2{,}4$, gab. C, p. 75) · CVM 2024 (gab. D, p. 78) · TJ-RR 2024 ($t = 3{,}0 > 1{,}711 \rightarrow$ rejeita $H_0$, gab. D, p. 80) · **SEFAZ-AM 2022** ($t$-Student com $15$ g.l., gab. B, p. 81) · TRT-16 MA 2022 ($n=144$, gab. D, p. 82) · TJDFT 2022 ($19$, gab. E, p. 83) · FUNSAÚDE-CE 2021 ($0{,}067$ e não rejeitar $H_0$, gab. C, p. 86).
> - **Testes para Proporções (6):** EPE 2024 (não rejeita $H_0$, gab. A, p. 94) · TJ-SE 2023 (provavelmente falsa, gab. A, p. 96) · TJ-SE 2023 (acima do normal, gab. E, p. 97) · TRT-16 MA 2022 ($0{,}09$, gab. D, p. 98) · EPE 2022 ($Z=3{,}0$, rejeita, gab. B, p. 99) · FUNSAÚDE-CE 2021 ($0{,}01$, gab. A, p. 100).
> - **Testes para Binomial (3):** SES-MT 2024 ($0{,}41$, gab. B, p. 106) · Pref. Vitória 2024 ($P(Z > 2{,}8) = 0{,}0026$, gab. B, p. 107) · TRT-13 PB 2022 ($0{,}05$, gab. C, p. 108).
> - **Testes para Variância (2):** Pref. Manaus 2021 ($1{,}52$, gab. A, p. 121) · TJ-AL 2018 (duas populações normais, gab. B, p. 122).
> - **p-Valor (6):** TCE-RR 2025 (I, II e III, gab. D, p. 131) · TCE-RR 2025 (F–V–F, gab. D, p. 132) · TCE-RR 2025 (F–F–F, gab. E, p. 133) · TJ-SE 2023 (gab. B, p. 134) · TRT-13 PB 2022 ($0{,}12$, gab. D, p. 134) · **CGE-SC 2023** (não rejeita a 5% $\implies$ **p-valor > 5%**, gab. D, p. 135).
> - **Testes Qui-Quadrado (9):** TJ-MS 2024 (seleção aleatória dos elementos, gab. C, p. 158) · TJ-RR 2024 ($10$, gab. C, p. 158) · SES-MT 2024 ($4$, gab. D, p. 159) · TJ-SE 2023 ($\chi^2$ com $20$ g.l., gab. A, p. 160) · **SEFAZ-AM 2022** ($\chi^2$ com $20$ g.l., gab. B, p. 161) · TJDFT 2022 (gab. E, p. 162) · TRT-16 MA 2022 ($1{,}07$, gab. A, p. 165) · TRT-13 PB 2022 ($44{,}4$, gab. D, p. 167) · FUNSAÚDE-CE 2021 ($20$, gab. C, p. 169).
> - **Testes Não Paramétricos (1):** TJ-RR 2024 ($20$, gab. C, p. 190).

> [!example]- Prova anterior: FCC 2026 · SEFAZ-CE (Gerais) · Q22 (gab. E · preliminar)
> **Trecho usado:** "a afirmação testada, assumida verdadeira até prova em contrário"
> **Como cobrou:** conceito — H0 do teste "no máximo, 2 segundos"; "(A) A hipótese nula deve ser definida como o tempo médio de resposta sendo maior do que 2 segundos" inverte H0; a certa é "(E) O Erro Tipo I ocorreria se o auditor concluísse que o sistema é lento… quando na verdade o sistema opera dentro do tempo prometido"
> **Lastro:** PDF p. 6 · [[FCC 2026 - SEFAZ-CE - Auditor Fiscal 1ª Classe (Gerais)#Q22]]

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Gerais e Básicos) · Q61 (gab. A · preliminar)
> **Trecho usado:** "Rejeitar H0 Erro Tipo I (α) decisão correta"
> **Como cobrou:** conceito — a certa é «(A) concluir que a política reduziu a inadimplência, quando na verdade ela não produziu efeito algum»; (C) e (E) descrevem o erro tipo II
> **Lastro:** PDF p. 18 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Gerais e Básicos)#Q61]]

> [!example]- Prova anterior: FCC 2026 · SEFAZ-GO (Básicos) · Q16 (gab. C · preliminar)
> **Trecho usado:** "probabilidade de não rejeitar H0 sendo ela falsa. Potência do teste = 1-β = probabilidade de rejeitar H0 corretamente quando ela é de fato falsa."
> **Como cobrou:** cálculo — erro tipo II de um teste (rejeita H0: p = 1/2 com 3 caras ou 3 coroas) quando p = 2/3; a certa é "(C) 2/3" (β = 1 − 1/3)
> **Lastro:** PDF p. 5 · [[FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Básicos)#Q16]]

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q27 (gab. E · preliminar)
> **Trecho usado:** "p-valor: probabilidade de obter uma estatística de teste igual ou mais extrema que a observada, assumindo H0 verdadeira"
> **Como cobrou:** conceito — a certa é «(E) a hipótese nula (H₀) é a afirmação de "não irregularidade" … o Erro Tipo I ocorre ao acusar indevidamente um contribuinte»; (C) inverte H₀ e H₁ e (D) diz que o p-valor é a probabilidade de inocência
> **Lastro:** PDF p. 6 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q27]]

*Fonte: Estratégia Concursos, "Resumo sobre Teste de Hipóteses" (ISS-BH) — seção nova, era o principal ponto de dificuldade relatado.*

## Poder do teste e função potência
- [ ] status [dom:: 0] [peso:: 3]

**A ideia em uma frase:** o poder é a chance de o teste <mark style="background:#fff88f">rejeitar uma H0 que é mesmo falsa</mark>.

**Definição:** <mark>poder do teste = 1 − β = P(rejeitar H0 | H0 falsa)</mark>, a decisão correta da célula "rejeitar H0 falsa" do quadro acima. O poder (e o β) **só se calcula com um valor verdadeiro do parâmetro**, diferente do de H0: a questão dá esse valor, ou ele é o da H1 quando a H1 é simples (ex.: H0: μ = 2 × H1: μ = 1,5) *(PDF 14, pp. 17–18 e 21)*.

**O que aumenta o poder** *(PDF 14, pp. 22–23)*:

| Se aumenta… | Poder | Por quê |
| --- | --- | --- |
| a **distância** entre o valor verdadeiro e o valor de H0 | <mark>aumenta</mark> | a distribuição verdadeira se afasta da região de não rejeição, e β encolhe |
| o **tamanho da amostra n** | <mark>aumenta</mark> | o erro-padrão σ/√n cai e a região de não rejeição estreita |
| o **nível de significância α** | <mark>aumenta</mark> | a região crítica cresce; com n fixo, mais α = menos β |

⚠️ Com n fixo, **diminuir α aumenta β e reduz o poder**. Para baixar α e β ao mesmo tempo, só aumentando n.

**Função potência π(θ):** o poder escrito em função do valor verdadeiro do parâmetro *(PDF 14, pp. 21–24)*.

| Teste | Forma de π |
| --- | --- |
| Unilateral à esquerda (H1: μ < μ0) | estritamente **decrescente**: quanto menor o μ verdadeiro, maior o poder |
| Unilateral à direita (H1: μ > μ0) | estritamente **crescente** |
| Bilateral (H1: μ ≠ μ0) | <mark>não é monótona</mark>: decresce até μ0 e cresce depois (forma de "U") |

O menor valor da curva fica no valor de H0 e é igual a <mark>α, também chamado **tamanho do teste**</mark>: ali H0 é verdadeira, e "rejeitar" deixa de ser poder e vira erro tipo I.

> [!tip]- Lupa: como calcular o poder (e o β)
> **A ideia:** dois gráficos. A região crítica se acha com a distribuição **de H0**; o poder se mede com a <mark style="background:#fff88f">distribuição **verdadeira**</mark>.
>
> ```text
> Gráfico de H0
> └─ dá o limite crítico L
>       │
>       ▼  o mesmo L
> Gráfico verdadeiro
> ├─ área da região crítica → PODER
> └─ área de não rejeição   → β
> ```
>
> **O passo a passo:**
> 1. Limite crítico com o valor de H0: $L = \mu_0 \pm z_\alpha \cdot \sigma/\sqrt{n}$ (ou a questão já dá o critério).
> 2. Padronize esse mesmo limite com o valor **verdadeiro**: $z = (L - \mu_{verd}) / (\sigma/\sqrt{n})$.
> 3. Poder = área da **região crítica** sob a distribuição verdadeira; β = o complemento.
>
> **Na prova (FGV, TJ-RR 2024):** $N(\mu, 25)$, $n = 100$, rejeita H0: μ ≤ 10 se $\bar{X} > 10{,}82$; poder quando μ = 11?
> - Erro-padrão $= 5/10 = 0{,}5$.
> - $z = (10{,}82 - 11)/0{,}5 = -0{,}36$.
> - Poder $= P(Z > -0{,}36) = P(Z < 0{,}36) \approx$ <span class="g-num">0,64</span> *(PDF 14, p. 30)*.
>
> **Na prova (FGV, TRT-13 2022):** σ = 50, n = 400 (erro-padrão 2,5), rejeita se $\bar{X} > 105$ com H0: μ = 100.
> - $\alpha = P(Z > 2) \approx 0{,}02$.
> - Se μ = 103, $\beta = P(\bar{X} \le 105) = P(Z \le 0{,}8) \approx 0{,}79$ *(PDF 14, pp. 31–32)*.
>
> **O erro clássico:**
> - padronizar o limite com o μ de H0 no passo 2 (<mark style="background:rgba(255,0,0,0.25)">isso dá α, não o poder</mark>);
> - devolver β quando a questão pede o poder.

> [!info]- Teste mais poderoso, UMP e teste ótimo
> - **Mais poderoso:** um teste é mais poderoso que outro quando seu poder é maior **para todo** valor verdadeiro do parâmetro. Ex.: no bilateral, a curva de n = 100 fica acima da de n = 25 em todos os pontos, e as duas valem 5% (α) no valor de H0 *(PDF 14, p. 24)*.
> - **Uniformemente mais poderoso (UMP)** de tamanho α: (I) a probabilidade de rejeitar H0 verdadeira é **no máximo α** (sup π = α em H0); (II) seu poder é **maior ou igual** ao de qualquer outro teste de tamanho ≤ α, para todo valor da H1. Não é condição do UMP rejeitar **mais** que outro teste quando H0 é verdadeira (FGV, TRT-13 2022, gab. "I e II, apenas") *(PDF 14, pp. 24–25 e 32–33)*.
> - **Teste ótimo:** minimiza $a\alpha + b\beta$ ($a, b > 0$) e usa a **razão de verossimilhanças** $RV = p_0/p_1$ (verossimilhança sob H0 sobre a verossimilhança sob H1): rejeita H0 se $RV < k$, não rejeita se $RV > k$, inconclusivo se $RV = k$. Razão **pequena** → rejeita *(PDF 14, p. 19)*.

> [!tip]- Lupa FGV: as quatro trocas que a banca faz no poder
> **A ideia:** a FGV cobra o poder quase sempre por afirmação conceitual, e a errada é uma das trocas abaixo.
>
> | Afirmação | Certo/errado | Questão |
> | --- | --- | --- |
> | "O poder independe do nível de significância." | **Errado**: <mark style="background:#fff88f">mais α, mais poder</mark> | PC-AM 2021 (era a "não é possível afirmar") |
> | "O poder aumenta quando a probabilidade do erro tipo I diminui." | **Errado**: com n fixo, cai | TJ-SE 2023 |
> | "Em testes bilaterais com a normal, a função potência é estritamente monótona." | **Errado**: decresce e depois cresce | DPE-RJ 2019 (adaptada) |
> | "O erro tipo II é 1 − α." | **Errado**: o complemento de α é o nível de confiança; <mark style="background:rgba(255,0,0,0.25)">o de β é o poder</mark> | HCPA 2018 (no PDF 14, p. 21) |
>
> **O erro clássico:** pensar no poder como "confiança do teste" e ligá-lo a 1 − α.
> - **Confiança (1 − α)** mora no mundo em que H0 é verdadeira.
> - **Poder (1 − β)** mora no mundo em que <span class="g-cond">H0 é falsa</span>.

> [!example]- Cobrado em prova (FGV, poder do teste; PDF 14 do Estratégia RFB)
> - **Definição:** TJ-SE 2023 (função poder = rejeitar a hipótese nula falsa, gab. A, p. 30) · TJ-SE 2023 (erro tipo II = H0 falsa não rejeitada; "poder aumenta quando α diminui" é errado, gab. B, p. 134).
> - **Fatores:** PC-AM 2021 (a incorreta: "independe do nível de significância", gab. E, p. 28).
> - **Cálculo:** TJ-RR 2024 (poder ≈ 0,64, gab. C, p. 30) · TRT-13 2022 (α ≈ 0,02 e β ≈ 0,79, gab. A, p. 31) · TJDFT 2022 (poder com H1: μ > 600, μ = 608, n = 100, σ² = 400, α = 2,5%, gab. D "97,7%", pp. 46–48).
> - **Função potência e UMP:** DPE-RJ 2019 adaptada (bilateral não monótona, Errado, p. 26) · DPE-RJ 2019 adaptada (UMP minimiza o erro tipo II, Certo, p. 27) · TRT-13 2022 (condições do UMP, "I e II, apenas", gab. B, p. 32).

> [!info]- Ponte
> - [[P1 - Estatística#Testes de Hipóteses]]: o quadro decisão × estado real, o gráfico α, β e potência e os erros de 12/11 (tipo I × tipo II, potência × p-valor).
> - [[P1 - Estatística#Amostragem e Intervalos de Confiança]]: o erro-padrão σ/√n, que cai com n, é o mesmo que estreita o intervalo e aumenta o poder.
> - [[P2 - Fluência de Dados CD#Avaliação de modelos: holdout, K-Fold, acurácia, matriz de confusão e MSE]]: analogia (sem lastro na fonte do teste) — poder = sensibilidade (recall), a fração de "positivos verdadeiros" detectada; α = taxa de falso positivo.

*(Item 2.3.6 do conteúdo programático provisório da RFB, 2026. Lastro: Estratégia, Estatística para Receita Federal, PDF 14 (Testes de Hipóteses), pp. 17–25, e questões FGV comentadas nas pp. 26–48; caderno [[Estratégia RFB - 14. Testes de Hipóteses]]. Gravado em 18/12/2026.)*

## Análise de Variância (ANOVA — 1 Fator)

Compara simultaneamente as médias de **$k \ge 3$ grupos (tratamentos)** sem inflar o erro tipo I de múltiplos testes $t$:
- **Hipóteses:**
  - $H_0: \mu_1 = \mu_2 = \dots = \mu_k$ (todas as médias populacionais são iguais — o fator não tem efeito).
  - $H_1:$ existe pelo menos um par $(i, j)$ com $\mu_i \ne \mu_j$ (**pelo menos uma média difere**).
- **Pressupostos sobre os erros / observações:** <mark style="background:#fff88f">**Independência**, **Normalidade**</mark> ($\varepsilon \sim N(0, \sigma^2)$) e <mark style="background:#fff88f">**Homocedasticidade**</mark> (variâncias iguais nos $k$ grupos).
  - **Alternativa não paramétrica:** <span class="g-cond">quando os pressupostos falham</span> (sem exigir normalidade nem homocedasticidade, apenas independência e escala pelo menos ordinal), usa-se o <mark style="background:#fff88f">**Teste de Kruskal-Wallis**</mark> (extensão de Mann-Whitney para $k \ge 3$ grupos).

### Tabela ANOVA (One-Way) — $k$ grupos e $N = \sum_{i=1}^k n_i$ observações

Partição da variabilidade total: $SQ_{\text{Total}} = SQ_{\text{Trat}} + SQ_{\text{Erro}}$.

| Fonte de Variação | Graus de Liberdade | Soma dos Quadrados | Quadrado Médio | Estatística $F$ |
|---|---|---|---|---|
| **Entre grupos (Tratamento / Modelo)** | $k - 1$ | $SQ_{\text{Trat}} = \sum_{i=1}^k n_i(\bar{x}_i - \bar{\bar{x}})^2$ | $QM_{\text{Trat}} = \frac{SQ_{\text{Trat}}}{k - 1}$ | $F = \frac{QM_{\text{Trat}}}{QM_{\text{Erro}}} \sim F_{k-1,\, N-k}$ |
| **Dentro dos grupos (Erro / Resíduo)** | $N - k$ | $SQ_{\text{Erro}} = \sum_{i=1}^k \sum_{j=1}^{n_i} (x_{ij} - \bar{x}_i)^2$ | $QM_{\text{Erro}} = \frac{SQ_{\text{Erro}}}{N - k}$ | — |
| **Total** | $N - 1$ | $SQ_{\text{Total}} = \sum_{i=1}^k \sum_{j=1}^{n_i} (x_{ij} - \bar{\bar{x}})^2$ | — | — |

- Em <mark style="background:#fff88f">grupos **balanceados**</mark> ($n$ repetições em cada um dos $k$ grupos), $N = k \cdot n$, logo $GL_{\text{Erro}} = k(n - 1)$ e $GL_{\text{Total}} = kn - 1$.

> [!warning]- Lupa: 2 pegadinhas clássicas da ANOVA
> 1. **Sempre <mark style="background:#fff88f">unilateral à direita</mark>.** Rejeita-se $H_0$ quando $F_{\text{obs}} > F_{\text{crítico}}(k-1,\, N-k)$, pois diferenças entre médias inflam apenas o numerador ($QM_{\text{Trat}}$).
> 2. **Rejeitar $H_0$ não diz QUAIS médias diferem.** A ANOVA indica apenas que <mark style="background:rgba(255,0,0,0.25)">*pelo menos um grupo*</mark> tem média distinta. Identificar os pares diferentes exige teste *post-hoc* (ex.: Tukey).

> [!tip]- Ponte com o cofre — ANOVA e Teste $t$ na Regressão
> Na [[#Regressão Linear Simples]], além da ANOVA global ($F^* = QMM/QMR$), avalia-se a significância individual de cada coeficiente $\hat{\beta}_i$ via **teste $t$**: $t = \frac{\hat{\beta}_i - \beta_0}{s_{\hat{\beta}_i}}$ (sob $H_0: \beta_i = 0$, $t = \frac{\hat{\beta}_i}{s_{\hat{\beta}_i}}$), com $F^* = t^2$ na regressão simples.


# - Análise Bidimensional
    
### Análise Bidimensional: Introdução, Tabelas de Dupla Entrada, Diagrama de Dispersão
- [ ] status [dom:: 2] [peso:: 2]
(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/5957?indice=1&materia=982)
        
### Coeficiente de Correlação Linear entre Dois Conjuntos de Dados
- [ ] status [dom:: 2] [peso:: 2]

**A ideia em uma frase:** o coeficiente de Pearson diz se duas variáveis <mark style="background:#fff88f">andam juntas em linha reta</mark>, em que sentido e com que força.

O **coeficiente de correlação de Pearson (r)** mede a força e o sentido da relação **linear** entre duas variáveis X e Y: **r = Cov(X,Y) / (σ_X × σ_Y)** — a covariância entre as duas, dividida pelo produto dos desvios padrão de cada uma. Sempre entre <mark style="background:#fff88f">-1 e +1</mark>.

| Valor de r | Interpretação |
| --- | --- |
| r = 1 | correlação linear positiva perfeita |
| 0 < r < 1 | correlação positiva (X e Y crescem juntos) |
| r = 0 | sem correlação **linear** (não descarta relação não linear, ex.: parábola) |
| -1 < r < 0 | correlação negativa (um cresce, o outro cai) |
| r = -1 | correlação linear negativa perfeita |

**Propriedades:** somar/subtrair uma constante de X ou Y **não muda** r (desloca a nuvem de pontos, não a forma dela). Multiplicar X ou Y por uma constante positiva **não muda** r; por uma constante **negativa**, r **inverte o sinal** (a força continua a mesma, só o sentido troca).

**As fórmulas para a conta**

- **Fórmula computacional de Pearson (prática para prova):**

$$r = \frac{n\sum X_i Y_i - \left(\sum X_i\right)\left(\sum Y_i\right)}{\sqrt{\left[n\sum X_i^2 - \left(\sum X_i\right)^2\right]\left[n\sum Y_i^2 - \left(\sum Y_i\right)^2\right]}}$$

**Complementos do curso RFB e recalibração FGV — Correlação Linear** *(Estratégia RFB · Estatística, PDF 15 — Correlação e Regressão Linear Simples, p. 3–40)*

- **Invariância afim e sinal** *(p. 35–37)*: se $Y = aX + b$ com $a > 0$, então <mark>$r(X, Y) = +1$</mark> (e se $a < 0$, $r(X, Y) = -1$); somar constante não altera $r$ e multiplicar por constante positiva não altera $r$ (CGE-SP 2025).
- **Cálculo via momentos populacionais** *(p. 36–40)*: $\text{Cov}(X, Y) = E[XY] - E[X]E[Y]$ e $\rho_{XY} = \frac{\text{Cov}(X, Y)}{\sqrt{\text{Var}(X)\,\text{Var}(Y)}}$ (STN 2024; SEFAZ-MG 2023; TRT-13 PB 2022).

**Correlação parcial e autocorrelação**

- **Correlação Parcial ($r_{XY,Z}$):** mede a relação linear direta entre $X$ e $Y$ <mark style="background:#fff88f">**controlando (removendo) o efeito**</mark> de uma terceira variável confundidora $Z$:

$$r_{XY,Z} = \frac{r_{XY} - r_{XZ} \cdot r_{YZ}}{\sqrt{(1 - r_{XZ}^2)(1 - r_{YZ}^2)}}$$

- **Autocorrelação (correlação serial):** mede a correlação de uma mesma variável $X$ <mark style="background:#fff88f">consigo mesma ao longo do tempo</mark> ou do espaço. Em regressão, autocorrelação nos resíduos viola o pressuposto de independência dos erros (comum em séries temporais).

> [!example] 📊 Figura: diagramas de dispersão e padrões do coeficiente de Pearson ($r$)
> Figura ilustrativa (sem lastro). Destaque para o 4º quadro: relação quadrática forte (parábola) com $r = 0$ — $r = 0$ significa ausência de relação **linear**, nunca independência.
> ![[Grafico - correlacao dispersao.svg]]

> [!warning]- Lupa: correlação alta não prova causalidade (efeito de $Z$)
> Se $r_{XY}$ muda bastante quando calculamos $r_{XY,Z}$, a relação inicial entre $X$ e $Y$ estava <mark style="background:#fff88f">distorcida pela variável $Z$</mark> (relação espúria ou confundida).

> [!question]- Cobrado em prova (FGV, 5 questões do PDF Est. 15 — Correlação Linear)
> - **CGE-SP 2025** ($Y = 2X + 3 \implies r = 1$, gab. D, p. 35) · **STN 2024** ($\rho$ via $E[XY] - E[X]E[Y]$, gab. B, p. 36) · **Câmara dos Deputados 2023** (propriedades do coeficiente de correlação linear, gab. D, p. 37) · **SEFAZ-MG 2023** (tabela de probabilidade conjunta e $\rho$, gab. A, p. 38) · **TRT-13 PB 2022** ($\rho$ via $E[X], E[Y], \text{Var}(X), \text{Var}(Y)$, gab. A, p. 40).

*Fonte: Estratégia Concursos, "Resumo sobre Correlação Linear e Regressão" (ISS-BH).*

(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/870?indice=1&materia=982)

### Coeficiente de Correlação Ordinal de Spearman
- [ ] status [dom:: 2] [peso:: 2]

**A ideia em uma frase:** Spearman compara a <mark style="background:#fff88f">posição de cada par no ranking</mark>, e não o valor bruto; por isso serve para dados ordinais e resiste a *outliers*.

Medida **não paramétrica** de associação entre duas variáveis baseada nos **postos (rankings)** atribuídos às observações, em vez dos valores brutos. Varia de **$-1$ a $+1$**, como Pearson, mas avalia qualquer relação **monótona** (crescente ou decrescente), mesmo que **não linear**.

- **Fórmula (sem empates nos postos):**
  $$r_s = 1 - \frac{6 \sum_{i=1}^n d_i^2}{n(n^2 - 1)}$$
  onde $d_i = \text{posto}(x_i) - \text{posto}(y_i)$ é a diferença entre os postos de cada par e $n$ é o número de pares observados.

| Critério | Pearson ($r$) | Spearman ($r_s$) |
| --- | --- | --- |
| **Tipo de relação** | Apenas **linear** | Qualquer relação **monótona** (linear ou curva crescente/decrescente) |
| **Escala de dados** | Quantitativa (intervalar/razão) | **Ordinal** (rankings) ou quantitativa convertida em postos |
| **Sensibilidade a *outliers*** | **Alta** (muito afetado por extremos) | **Baixa** (robusto, pois usa apenas a ordem) |
| **Pressuposto de normalidade** | Exigido nos testes paramétricos | **Não** exige normalidade (não paramétrico) |

> [!tip]- Foco FCC (SEFAZ-RS): quando escolher Spearman em vez de Pearson
> Se o enunciado trouxer **ranking de auditores/contribuintes**, escala **ordinal** (baixo/médio/alto), presença de ***outliers* fortes** ou uma curva sempre crescente (ex.: exponencial) sem linearidade, a resposta da banca é **Spearman** (e não Pearson). Na prática, $r_s$ nada mais é do que o próprio Pearson aplicado aos postos.

(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/1969?indice=1&materia=982)

### Regressão Linear Simples
- [ ] status [dom:: 2] [peso:: 14.0] [prova:: 4]

**A ideia em uma frase:** a regressão simples <mark style="background:#fff88f">ajusta uma reta aos pontos</mark> para estimar quanto Y muda quando X muda; o R² diz quanto dessa variação a reta explica.

**1. A reta e os coeficientes**

A regressão linear simples estima **como Y varia em função de X**, <mark class="prova" style="background:rgba(0,170,170,0.28)">ajustando uma reta: **Yᵢ = α + β·Xᵢ + εᵢ**</mark>, onde α é o coeficiente **linear** (intercepto, valor de Y quando X=0), β é o coeficiente **angular** (quanto Y varia para cada unidade de X) e εᵢ é o erro/resíduo de cada ponto em relação à reta.

**Método dos mínimos quadrados** — a reta "que melhor ajusta" é a que **minimiza a soma dos quadrados dos resíduos** (as distâncias verticais entre os pontos observados e a reta). Fórmulas dos coeficientes:
- β (angular) = Cov(X,Y) / Var(X) — covariância de X e Y dividida pela variância de X (repare a semelhança com o r de Pearson: aqui a razão não é normalizada pelos dois desvios padrão, <mark style="background:rgba(255,0,0,0.25)">só pelo de X</mark>).
- α (linear) = ȳ − β·x̄ — a reta sempre passa pelo ponto (x̄, ȳ), a média das duas variáveis.

**2. A qualidade do ajuste**

**Coeficiente de determinação (R²)** — mede **<mark class="prova" style="background:rgba(0,170,170,0.28)">quanto da variação de Y o modelo explica</mark>**, de 0 a 1 (ou 0% a 100%): **R² = SQM/SQT**, soma dos quadrados do modelo dividida pela soma dos quadrados totais (SQT = SQM + SQR, sendo SQR a soma dos quadrados dos resíduos — o que o modelo **não** explica). R² = 1 → ajuste perfeito, todos os pontos na reta; R² = 0 → o modelo não explica nada da variação de Y. Numa regressão **simples** (uma só variável X), R² = r² (o quadrado do coeficiente de correlação de Pearson).

**3. Variância dos erros, reta pela origem e máxima verossimilhança**

- **Variância dos erros e dos estimadores (MQO):**

$$s^2 = \hat{\sigma}^2 = QMR = \frac{SQR}{n - 2} = \frac{\sum (Y_i - \hat{Y}_i)^2}{n - 2}$$

$$\text{Var}(\hat{\beta}) = \frac{\sigma^2}{\sum (X_i - \bar{X})^2}, \qquad \text{Var}(\hat{\alpha}) = \sigma^2 \left(\frac{1}{n} + \frac{\bar{X}^2}{\sum (X_i - \bar{X})^2}\right)$$

  - O **erro padrão da estimativa** (muito cobrado em interpretação de saída de regressão) é $s_e = \sqrt{QMR} = \sqrt{\frac{SQR}{n-2}}$.
- **Reta passando pela origem ($\alpha = 0 \implies Y_i = \beta X_i + \varepsilon_i$):**

$$b = \frac{\sum X_i Y_i}{\sum X_i^2}$$

  - **Pegadinha:** no modelo sem intercepto, <mark style="background:rgba(255,0,0,0.25)">**não há garantia**</mark> de que $\sum e_i = 0$ (diferente do modelo com intercepto $\hat{\alpha}$, em que $\sum e_i = 0$ sempre vale).
- **Estimativa por Máxima Verossimilhança (EMV):** assumindo $\varepsilon_i \stackrel{\text{iid}}{\sim} N(0, \sigma^2)$, os estimadores $\hat{a}$ e $\hat{b}$ da EMV **coincidem** com os do MQO, mas o estimador da variância dos erros <mark style="background:rgba(255,0,0,0.25)">difere no denominador</mark>:

$$\hat{\sigma}^2_{\text{EMV}} = \frac{\sum (Y_i - \hat{Y}_i)^2}{n} = \frac{SQR}{n} \quad (\text{viesado, ao contrário do } \frac{SQR}{n-2} \text{ do MQO})$$

> [!tip]- Lupa: β não é o mesmo r — cuidado ao trocar as fórmulas
> **A ideia em uma frase:** r (correlação) é **simétrico** entre X e Y; β (coeficiente angular da regressão) <mark style="background:#fff88f">**não é simétrico**</mark>.
>
> | | r | β |
> | --- | --- | --- |
> | Trocar X por Y | não muda | depende de qual variável é X e qual é Y |
> | Valores | sempre entre -1 e 1 | qualquer valor |
> | Divide a Cov por | os dois desvios padrão (σ_X e σ_Y) | <mark style="background:rgba(255,0,0,0.25)">só a variância de X</mark> |
>
> **O erro clássico:**
> - usar a fórmula de β (Cov/Var(X)) achando que é r, ou vice-versa;
> - trocar o sinal: se r é negativo, β também é negativo (<span class="g-cond">mesmo sinal sempre</span>, mas magnitudes em geral diferentes: só coincidem se os desvios padrão de X e Y forem iguais ou se ambos forem zero).

> [!example]- Prova anterior: FGV 2023 · RFB (Gerais) · Q32 (gab. D · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Coeficiente de determinação; a certa é "(D) 0,57."
> **Lastro:** PDF p. 9 · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q32]]

> [!example]- Prova anterior: FGV 2025 · CAGE-RS (Manhã) · Q36 (gab. A · oficial, definitivo)
> **Trecho usado:** "Coeficiente de determinação (R²) — mede quanto da variação de Y o modelo explica, de 0 a 1 (ou 0% a 100%): R² = SQM/SQT,…"
> **Como cobrou:** Regressão Linear Simples — mínimos quadrados — Errar o denominador $n\sum x^2 - (\sum x)^2$ ou esquecer de calcular o intercepto $a = \bar{y} - b\bar{x}$; a certa é "(A) y = 45 + 2,5x."
> **Lastro:** [[FGV 2025 - CAGE-RS - Auditor do Estado (Manhã)#Q36]]

> [!example]- Prova anterior: FCC 2026 · SEFAZ-CE (Gerais) · Q19 (gab. D · preliminar)
> **Trecho usado:** "mede quanto da variação de Y o modelo explica"
> **Como cobrou:** interpretação de modelo — regressão com R² = 0,92 e erro padrão de R$ 10.000,00; o gabarito é "(D) Como as vendas declaradas estão dentro de dois erros padrão da estimativa, o auditor deve aceitar o valor sem realizar testes adicionais" (por eliminação); (B) chama de outlier um resíduo de 1 erro padrão, (C) inverte X e Y, (E) erra o r (≈ 0,96)
> **Lastro:** PDF p. 5 · [[FCC 2026 - SEFAZ-CE - Auditor Fiscal 1ª Classe (Gerais)#Q19]]

> [!warning]- Gabarito × nota
> **Gabarito:** (D), preliminar, FCC 2026 · SEFAZ-CE (Gerais) · Q19.
> **Nota:** define R² como "quanto da variação de Y o modelo explica"; não autoriza concluir que o auditor pode aceitar o valor "sem realizar testes adicionais".
> **Pendência:** conferir se o gabarito definitivo mantém a D · [[FCC 2026 - SEFAZ-CE - Auditor Fiscal 1ª Classe (Gerais)#Q19]]

> [!example]- Prova anterior: IBAM 2026 · São Vicente · Q19 (gab. A · preliminar)
> **Trecho usado:** "A regressão linear simples estima como Y varia em função de X, ajustando uma reta: Yᵢ = α + β·Xᵢ + εᵢ"
> **Como cobrou:** cálculo — os pares (2, 40), (4, 52), (6, 64), (8, 76) e (10, 88) seguem y = 6x + 28: a certa é "(A) V, V, F, V" (tendência linear crescente; +12 mil a cada 2 ações; correlação positiva, não negativa).
> **Lastro:** PDF p. 10 · Q19

*Fonte: Estratégia Concursos, "Resumo sobre Correlação Linear e Regressão" (ISS-BH) — tópico "Regressão" do VINTEUM (14,0%, o maior peso individual da matéria) não tinha conteúdo no cofre até agora.*

#### Tabela ANOVA da Regressão e R² Ajustado

Partição da variabilidade total: $SQT = SQM + SQR$.

| Fonte de Variação | GL | Soma dos Quadrados | Quadrado Médio | Estatística $F$ |
|---|---|---|---|---|
| Modelo (Regressão) | $1$ | $SQM = \sum (\hat{Y}_i - \bar{Y})^2$ | $QMM = \frac{SQM}{1}$ | $F^* = \frac{QMM}{QMR} \sim F_{1,\, n-2}$ |
| Resíduos (Erro) | $n - 2$ | $SQR = \sum (Y_i - \hat{Y}_i)^2$ | $QMR = \frac{SQR}{n - 2}$ | — |
| Total | $n - 1$ | $SQT = \sum (Y_i - \bar{Y})^2$ | $QMT = \frac{SQT}{n - 1}$ | — |

- **Teste $F$ da regressão:** testa $H_0: \beta = 0$ contra $H_1: \beta \ne 0$. Se $F^* > F_{\text{crítico}}(1,\, n-2)$, rejeita-se $H_0$ (<mark style="background:#fff88f">há relação linear significativa</mark>). Na regressão simples, $F^* = t^2$ do teste para $\beta$.
- **Coeficiente de Determinação Ajustado ($R^2_{\text{aj}}$):** ajusta $R^2$ pelos graus de liberdade:

$$R^2_{\text{aj}} = 1 - \frac{SQR/(n - 2)}{SQT/(n - 1)} = 1 - \frac{QMR}{QMT} = 1 - \frac{n - 1}{n - 2}(1 - R^2)$$

> [!warning]- Lupa: por que usar $R^2_{\text{aj}}$ em regressão múltipla?
> ```text
> Entrou variável nova no modelo
> ├─ R² comum: nunca diminui
> │    (mesmo com variável irrelevante)
> └─ R² ajustado: penaliza a que não
>      reduz suficientemente o QMR
> ```
>
> O $R^2$ comum **nunca diminui** quando se adicionam variáveis explicativas. Por isso o $R^2_{\text{aj}}$ é a métrica correta para comparar modelos com <mark style="background:#fff88f">quantidades diferentes de variáveis</mark>.

#### Análise de Resíduos e Diagnóstico dos Pressupostos

Os resíduos $e_i = y_i - \hat{y}_i$ servem para diagnosticar as 4 suposições do modelo linear clássico:

| Pressuposto | O que é esperado no gráfico | Sinal de violação e correção |
|---|---|---|
| **Linearidade** | Resíduos $e_i \times X_i$ (ou $\hat{y}_i$) dispersos aleatoriamente em torno de $0$ | Padrão **curvilíneo / parabólico** $\implies$ falta termo quadrático ($X^2$) ou transformação |
| **Independência** | Resíduos $\times$ tempo/ordem sem tendência | Padrão oscilatório ou persistência de sinais $\implies$ **autocorrelação** (comum em séries temporais) |
| **Normalidade** | Pontos alinhados na diagonal do gráfico **Q-Q** (ou P-P) normal | Desvios sistemáticos da diagonal (caudas pesadas/assimetria); ~95% dos resíduos padronizados $d_i = e_i/\sqrt{\hat{\sigma}^2}$ devem estar em $(-2, +2)$ |
| **Homocedasticidade** | Faixa horizontal (retangular) de dispersão constante | Formato **triangular / funil** $\implies$ **heterocedasticidade**; corrigir via **Mínimos Quadrados Ponderados** ou transformações ($\ln(y)$, $1/y$) |

> [!example] 📊 Figura: reta de MQO, resíduos ($e_i$) e diagnóstico visual dos 4 pressupostos
> Figura ilustrativa (sem lastro). À esquerda: a reta sempre passa por $(\bar{X}, \bar{Y})$ e minimiza $\sum e_i^2$. À direita: compare o gráfico ideal (faixa horizontal) com as três violações clássicas cobradas em prova.
> ![[Grafico - regressao mqo e residuos.svg]]

> [!tip]- Foco FCC (SEFAZ-RS): leitura rápida de saídas de regressão em auditoria fiscal
> Em provas fiscais recentes da FCC (como SEFAZ-CE 2026), a banca entrega os números prontos ($R^2$, $s_e$, $\hat{\alpha}$, $\hat{\beta}$) e cobra interpretação:
> - **Não inverta $X$ e $Y$:** $\hat{\beta}$ mede a variação média de **$Y$** para cada $+1$ unidade de **$X$** (não o contrário).
> - **Sinal de $r$:** na regressão simples, $r = \pm\sqrt{R^2}$ — o sinal de $r$ é **sempre o mesmo sinal de $\hat{\beta}$**.
> - **Erro padrão da estimativa ($s_e = \sqrt{QMR}$):** mede o desvio típico dos resíduos em torno da reta; resíduos dentro de $\pm 2 s_e$ são esperados (~95% sob normalidade), enquanto desvios além de $\pm 2 s_e$ ou $\pm 3 s_e$ sinalizam *outliers* / indícios para malha fiscal.

> [!tip]- Ponte com o cofre
> A estatística $F = QMM/QMR$ da tabela ANOVA usa diretamente a distribuição F, em [[#Distribuições Contínuas]].


**Complementos do curso RFB e recalibração FGV — Regressão Linear Simples e ANOVA** *(Estratégia RFB · Estatística, PDF 15 — Correlação e Regressão Linear Simples, p. 41–105)*

- **Propriedades algébricas dos resíduos no MQO com intercepto** *(p. 64–72)*: <mark>$\sum e_i = 0$</mark>, $\sum X_i e_i = 0$, $\sum \hat{Y}_i e_i = 0$ e $\bar{\hat{Y}} = \bar{Y}$ (a reta ajustada passa obrigatoriamente por $(\bar{X}, \bar{Y})$).
- **Relação entre $r$, $\hat{\beta}$ e $R^2$ (padrão AFRFB/ATRFB 2023)** *(p. 66–68, 100–105)*: na regressão simples, $\hat{\beta} = r \cdot \frac{s_Y}{s_X}$ e <mark>$R^2 = r^2 = \frac{SQM}{SQT} = 1 - \frac{SQR}{SQT}$</mark>. Em **AFRFB 2023 Q32** ([[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q32]]), dado $r$ ou as somas de quadrados, calcula-se diretamente $R^2 = 0{,}57$; em **ATRFB 2023** (p. 67), $r = 0{,}9 \implies R^2 = 0{,}81 > 60\%$ (e $a = 3{,}4$ é a inclinação de $Y = aX + b$: o sinal positivo indica associação positiva; o intercepto é $b = 0{,}5$).
- **Consistência entre MQO e EMV** *(p. 60–61)*: sob $\varepsilon_i \stackrel{\text{iid}}{\sim} N(0, \sigma^2)$, os estimadores de $\alpha$ e $\beta$ por EMV coincidem com MQO, mas $\hat{\sigma}^2_{\text{EMV}} = \frac{SQR}{n}$ <mark style="background:rgba(255,0,0,0.25)">é viesado</mark>, enquanto $QMR = \frac{SQR}{n-2}$ <mark style="background:#fff88f">é não viesado</mark> (TJ-MS 2024).

> [!tip]- Lupa FGV: fechando Q32/AFRFB 2023 e pegadinhas clássicas de Regressão Simples
> **A ideia em uma frase:** na FGV, quase toda questão de regressão simples gira em torno de três identidades:
> - $\hat{\beta} = r \cdot \frac{s_Y}{s_X}$
> - $\hat{\alpha} = \bar{Y} - \hat{\beta}\bar{X}$
> - $R^2 = r^2 = \frac{SQM}{SQT}$
>
> **O passo a passo:**
> 1. **Achar $\text{Cov}(X, Y)$ a partir de $r$ (CGE-SC 2023, p. 65–66):** $\text{Cov}(X, Y) = r \cdot s_X \cdot s_Y$; depois $\hat{\beta} = \frac{\text{Cov}(X, Y)}{s_X^2}$ e $\hat{\alpha} = \bar{Y} - \hat{\beta}\bar{X}$.
> 2. **Achar $R^2$ na ANOVA (TJ-AP 2024, AFRFB 2023 Q32):** $SQT = SQM + SQR \implies R^2 = \frac{SQM}{SQT} = 1 - \frac{SQR}{SQT}$.
> 3. **Checar sinal de $r$:** $r = \pm \sqrt{R^2}$, sempre com o <mark style="background:#fff88f">**mesmo sinal de $\hat{\beta}$**</mark>.
>
> **O erro clássico:**
> - confundir o intercepto $\hat{\alpha}$ com inclinação $\hat{\beta}$ (ATRFB 2023);
> - esquecer de elevar $r$ ao quadrado para obter $R^2$;
> - dividir $\text{Cov}(X,Y)$ por $s_Y^2$ em vez de <mark style="background:rgba(255,0,0,0.25)">$s_X^2$</mark>.

> [!question]- Cobrado em prova (FGV, 23 questões do PDF Est. 15 — Regressão Linear Simples e ANOVA)
> - **Regressão Linear Simples (16):** TJ-MS 2024 (EMV na regressão simples, gab. E, p. 61) · TJ-AP 2024 (cilindrada × potência, gab. C, p. 62) · TJ-AP 2024 (propriedades MQO/resíduos, gab. A, p. 64) · BANESTES 2023 (interpretação RLS, gab. E, p. 65) · **CGE-SC 2023** ($a=10, b=1$ via $r, s_X, s_Y$, gab. D, p. 65) · **ATRFB 2023** ($r=0{,}9 \implies R^2=81\%$, intercepto × inclinação, gab. B, p. 66) · **AFRFB 2023 (Q32)** (coeficiente de determinação $R^2 = 0{,}57$, gab. D, p. 68) · **TCE-ES 2022** ($n=30$, RLS, gab. C, p. 68) · EPE 2022 (RLS, gab. B, p. 70) · ALE-RO 2018 (estimativas MQO, gab. D, p. 71) · ALE-RO 2018 (propriedades dos resíduos, gab. E, p. 72) · MP-BA 2017 (projeção linear, gab. C, p. 74) · DPE-RJ 2014 (equação de regressão, gab. B, p. 75) · Senado 2011 (modelo linear 1ª ordem, gab. B, p. 77) · **SEFAZ-RJ 2011** (cálculo reta MQO, gab. C, p. 77) · Senado 2008 (diagrama de dispersão e reta, gab. B, p. 79).
> - **Análise de Variância da Regressão e $R^2$ (7):** TJ-AP 2024 ($SQT, SQM, SQR$, gab. B, p. 100) · EPE 2022 (propriedades de $R^2$, gab. E, p. 101) · MP-SC 2022 (regressão e $R^2$, gab. C, p. 102) · FUNSAÚDE-CE 2021 (afirmativas sobre $R^2$, gab. D, p. 102) · IBGE 2017 (ANOVA da regressão, gab. A, p. 103) · Pref. Recife 2014 ($r \implies R^2$, gab. D, p. 104) · **SEAD-AP 2010** (ajuste RLS e $R^2$, gab. E, p. 105).

> [!example]- Prova anterior: FGV 2023 · RFB Analista (Gerais) · Q35 (gab. B · oficial)
> **Trecho usado:** "$R^2 = r^2 = \frac{SQM}{SQT} = 1 - \frac{SQR}{SQT}$"
> **Como cobrou:** troca de termo — R² = 0,9² = 81% (> 60%); inversão de notação Y = αX + β + e faz a = 3,4 ser inclinação, não intercepto
> **Lastro:** PDF p. 9 · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q35]]

> [!tip]- Lupa de prova: Notação invertida na reta de regressão (FGV)
> **O padrão:** a FGV cobrou o coeficiente de determinação nas duas provas da RFB de 2023 (AFRFB Q32 e ATRFB Q35). A notação invertida da reta só apareceu na ATRFB (padrão de 1 prova, não confirmado).
>
> ```text
> Usual:   Y = α + βX
>
> Na FGV:  Y = αX + β + e
>              │    │
>              │    └─ isolado → intercepto
>              └─ multiplica X → inclinação
> ```
>
> **A armadilha:** a banca escreveu `Y = αX + β + e` (invertendo o usual `α + βX`) e chamou `a = 3,4` de 'intercepto' na afirmativa III.
>
> **Como resolver:** olhe sempre qual coeficiente multiplica `X` na equação do enunciado (<mark style="background:#fff88f">esse é a inclinação</mark>); <mark style="background:rgba(255,0,0,0.25)">o termo isolado é o intercepto</mark>.

### Regressão Linear Múltipla, Variáveis Dummy e Regressão Logística
- [ ] status [dom:: 0] [peso:: 2]

*Fonte: Estratégia RFB · Estatística, PDF 16 — Regressão Linear Múltipla e Regressão Logística (p. 3–75).*

- **Regressão Linear Múltipla (RLM)** *(p. 3–29)*: modela $Y$ em função de $k$ variáveis explicativas ($p = k + 1$ parâmetros contando o intercepto):

$$Y_i = \beta_0 + \beta_1 X_{1i} + \beta_2 X_{2i} + \dots + \beta_k X_{ki} + \varepsilon_i$$

  - **Interpretação *ceteris paribus*:** $\beta_j$ mede a variação média de $Y$ para $+1$ unidade em $X_j$, <mark style="background:#fff88f">**mantendo todas as demais explicativas constantes**</mark>.
  - **Graus de liberdade e variância dos resíduos** *(p. 14–16)*: $GL_{\text{modelo}} = k$, $GL_{\text{resíduo}} = n - k - 1$ (ou $n - p$), $GL_{\text{total}} = n - 1$; $QMR = \frac{SQR}{n - k - 1}$ é <mark style="background:#fff88f">estimador não viesado</mark> de $\sigma^2$, enquanto $\hat{\sigma}^2_{\text{EMV}} = \frac{SQR}{n}$ é viesado.
  - **Coeficiente de Determinação Ajustado ($R^2_{\text{aj}}$):** penaliza a inclusão de variáveis irrelevantes:

$$R^2_{\text{aj}} = 1 - \frac{SQR/(n - k - 1)}{SQT/(n - 1)} = 1 - \frac{n - 1}{n - k - 1}(1 - R^2)$$

  - **Teste $F$ global × Teste $t$ individual** *(p. 21–25)*: o **Teste $F$** testa a <mark style="background:#fff88f">significância **conjunta**</mark> ($H_0: \beta_1 = \beta_2 = \dots = \beta_k = 0$) com $F \sim F_{k,\, n-k-1}$; o **Teste $t$** testa a <mark style="background:#fff88f">significância **individual**</mark> de cada $\beta_j$ ($H_0: \beta_j = 0$) com $t \sim t_{n-k-1}$ (TJ-AP 2024).
  - **Multicolinearidade** *(p. 4–6, 24, 52)*: alta correlação linear entre variáveis explicativas ($X_i$ e $X_j$). <mark style="background:rgba(255,0,0,0.25)">**Não** causa viés</mark> nos estimadores de MQO, mas <mark style="background:#fff88f">**infla as variâncias e erros padrão**</mark> dos coeficientes $\hat{\beta}_j$, tornando testes $t$ individualmente não significativos mesmo com $R^2$ alto e Teste $F$ significativo (BANESTES 2023). ⚠️ Se houver multicolinearidade **perfeita**, a matriz $(X'X)$ torna-se singular (não invertível) e o MQO não tem solução única.

- **Variáveis Binárias (Dummy) e Armadilha das Dummies** *(p. 30–41)*:
  - Variável **dummy** assume valores $0$ (<mark style="background:#fff88f">categoria de referência/base</mark>) ou $1$ (presença do atributo qualitativo), evitando ponderação numérica arbitrária de categorias.
  - <mark>**Regra $m - 1$ (armadilha da variável dummy)**</mark> *(p. 36–37)*: se um atributo qualitativo possui **$m$ categorias** e o modelo tem **intercepto $\beta_0$**, incluem-se no máximo **$m - 1$ variáveis dummy**. Incluir todas as $m$ dummies junto com o intercepto gera **multicolinearidade perfeita** ($\sum_{j=1}^m D_j = 1$). A categoria omitida é a **categoria de referência**, absorvida no intercepto $\beta_0$.
  - **Dummy aditiva** ($\beta_0 + \delta D_i + \beta_1 X_i$): <mark style="background:#fff88f">desloca o **intercepto**</mark> (retas paralelas). **Dummy interativa** ($\gamma D_i X_i$): <mark style="background:#fff88f">altera a **inclinação**</mark> (coeficiente angular) entre os grupos.

- **Problema da Especificação e Elasticidade Log-Log** *(p. 42–48)*: escolha da forma funcional adequada entre $Y$ e $X$.

| Modelo | Equação | Interpretação de $\beta$ |
|---|---|---|
| **Linear (Lin-Lin)** | $Y = \alpha + \beta X$ | $\Delta Y = \beta\,\Delta X$ (variação absoluta em $Y$ por $+1$ unidade de $X$) |
| **Log-Log (Potência)** | $\ln Y = \alpha + \beta \ln X$ (de $Y = e^\alpha X^\beta$) | <mark>**Elasticidade constante**</mark>: $+1\%$ em $X \implies +\beta\%$ em $Y$ |
| **Log-Lin (Exponencial)** | $\ln Y = \alpha + \beta X$ | Taxa de crescimento relativa: $+1$ unidade em $X \implies \approx (100\beta)\%$ em $Y$ |
| **Lin-Log** | $Y = \alpha + \beta \ln X$ | $+1\%$ em $X \implies \Delta Y \approx \beta / 100$ unidades |

- **Transformação de Box-Cox** *(p. 49–55)*: família de transformações de potência aplicada à variável resposta $Y > 0$ para corrigir <mark style="background:#fff88f">**heterocedasticidade**, **não normalidade**</mark> e **linearizar** relações não lineares:

$$Y^{(\lambda)} = \begin{cases} \dfrac{Y^\lambda - 1}{\lambda}, & \text{se } \lambda \ne 0 \\ \ln(Y), & \text{se } \lambda = 0 \end{cases}$$

  - Casos particulares cobrados: $\lambda = 1$ (sem transformação, linear), $\lambda = 0{,}5$ (raiz quadrada), <mark>$\lambda = 0$ (logaritmo natural $\ln Y$)</mark>, $\lambda = -1$ (inverso $1/Y$) (IBGE 2017, p. 50).

- **Regressão Logística** *(p. 55–75)*: usada quando a variável dependente $Y$ é <mark style="background:#fff88f">**qualitativa binária**</mark> ($Y \in \{0, 1\}$, ex.: inadimplência, fraude fiscal, doença), modelando a probabilidade de sucesso $p = P(Y = 1 \mid X) \in (0, 1)$.
  - **Função logística (sigmoide):** garante previsão sempre entre $0$ e $1$:

$$p(X) = \frac{1}{1 + e^{-Z}} = \frac{e^Z}{1 + e^Z}, \qquad Z = \beta_0 + \beta_1 X_1 + \dots + \beta_k X_k$$

  - **Chance (*Odds*):** razão entre a probabilidade de ocorrência e a de não ocorrência:

$$\text{Odds} = c = \frac{p}{1 - p} = e^Z \iff p = \frac{c}{1 + c}$$

  - **Logito (*Logit*):** logaritmo natural da chance — é a transformação que **lineariza** o modelo nos parâmetros:

$$\text{logit}(p) = \ln\!\left(\frac{p}{1 - p}\right) = \beta_0 + \beta_1 X_1 + \dots + \beta_k X_k$$

  - **Razão de Chances (*Odds Ratio*, $OR$):** aumento de $+1$ unidade em $X_j$ (mantendo demais constantes) **multiplica a chance** por <mark>$OR_j = e^{\beta_j}$</mark> (se $\beta_j > 0 \implies OR > 1$, aumenta a chance; se $\beta_j < 0 \implies OR < 1$, reduz a chance; se $\beta_j = 0 \implies OR = 1$, sem efeito).
  - **Estimação:** feita por <mark>**Máxima Verossimilhança (EMV)**</mark> — **não** por MQO (pois os erros são binomiais/heterocedásticos e o modelo linear direto poderia prever $p < 0$ ou $p > 1$).

> [!tip]- Lupa FGV: armadilha das dummies, Box-Cox e Logit/Odds Ratio
> **A ideia em uma frase:** em RLM e Logística, a FGV testa quatro pontos secos: $m-1$ dummies, efeito da multicolinearidade, $\lambda = 0$ no Box-Cox ($\ln Y$) e a conversão entre probabilidade $p$, chance $c = \frac{p}{1-p}$ e $OR = e^{\beta}$.
>
> **Dummies (TJ-MS 2024):** $3$ tratamentos + intercepto $\implies 3 - 1 = 2$ dummies; nunca $3$.
>
> **Box-Cox (IBGE 2017):**
> - perguntou $\lambda = 0$? É <mark style="background:#fff88f">**$\ln(Y)$**</mark>;
> - perguntou para que serve? Corrigir **heterocedasticidade** e **falta de normalidade** (e linearizar).
>
> **Logística (TJDFT 2022, CGE-SC 2023, TJ-AP 2024):** $c = \frac{p}{1-p} \implies p = \frac{c}{1+c}$; estimação por **EMV**.
>
> ```text
> O coeficiente β atua sobre...
> ├─ o logito, ln(c) → linearmente
> └─ a chance, c     → multiplicando por e^β
> ```
>
> Em símbolos: $\beta_j$ age sobre $\ln(c)$; $e^{\beta_j}$ multiplica $c$.
>
> **O erro clássico:**
> - achar que multicolinearidade torna o MQO **viesado** (não torna: <mark style="background:rgba(255,0,0,0.25)">só infla a variância dos estimadores</mark>);
> - usar $m$ dummies com intercepto;
> - dizer que a regressão logística é estimada por MQO.

> [!info]- Ponte
> Liga-se a [[P2 - Estatística Aplicada#Correlação e regressão]], [[#Estimação Pontual: Propriedades e Métodos]] (EMV e propriedades dos estimadores), [[#Análise de Variância (ANOVA — 1 Fator)]] (teste $F$ global) e [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q32]].

> [!question]- Cobrado em prova (FGV, 12 questões do PDF Est. 16 — Regressão Múltipla, Box-Cox e Logística)
> - **Regressão Linear Múltipla e Dummies (8):** TJ-AP 2024 (Teste $F$ para significância conjunta de parâmetros, gab. D, p. 21) · TJ-MS 2024 (RLM: interpretação de parâmetros/ajuste, gab. D, p. 22) · TJ-MS 2024 (três tratamentos / variáveis dummy $m-1$, gab. A, p. 23) · BANESTES 2023 (pressupostos e multicolinearidade na RLM, gab. B, p. 24) · BANESTES 2023 (termo de erro na RLM, gab. E, p. 25) · MP-BA 2017 (RLM pós-estimação, gab. E, p. 25) · IBGE 2016 (RLM por MQO, gab. E, p. 27) · SEDUC-AM 2014 ($SQT, SQM, SQR$ em RLM, gab. D, p. 29).
> - **Transformação de Box-Cox (1):** IBGE 2017 (forma funcional / transformação Box-Cox com $\lambda = 0 \implies \ln$, gab. C, p. 50).
> - **Regressão Logística (3):** TJ-AP 2024 (probabilidade em estudo de RH / regressão logística, gab. E, p. 73) · **CGE-SC 2023** (modelo estimado com dummy/logística, gab. B, p. 74) · TJDFT 2022 (definição de chance $c = p/(1-p)$ e logito, gab. A, p. 75).

### Análise Bidimensional: Outros Temas
- [ ] status [dom:: 2] [peso:: 2]
(https://www.tecconcursos.com.br/aulas/materias/61/assuntos/5956?indice=1&materia=982)
        
## Séries Temporais
- [ ] status [dom:: 0] [peso:: 2] [prova:: 1]

*Fonte: Estratégia RFB · Estatística, PDF 17 — Séries Temporais (p. 3–109).*

- **Modelo Clássico de Decomposição** *(p. 6–16)*: uma série temporal $Z_t$ combina 4 componentes: **Tendência ($T_t$)** (movimento de longo prazo), **Ciclo ($C_t$)** (<mark style="background:rgba(255,0,0,0.25)">oscilações plurianuais de médio/longo prazo sem período fixo</mark>), **Sazonalidade ($S_t$)** (<mark style="background:#fff88f">flutuações periódicas regulares de curto prazo</mark>, ex.: meses/trimestres) e **Componente Irregular / Ruído ($a_t$)**.
  - **Modelo Aditivo:** $Z_t = T_t + C_t + S_t + a_t$ — adequado quando a amplitude sazonal é **constante** ao longo do tempo.
  - **Modelo Multiplicativo:** $Z_t = T_t \cdot C_t \cdot S_t \cdot a_t$ — adequado quando a amplitude sazonal cresce/decresce <mark style="background:#fff88f">**proporcionalmente ao nível**</mark> da série (linearizável via $\ln Z_t$) (IBGE 2016).
- **Tendência e Suavização** *(p. 17–38)*:
  - <mark class="prova" style="background:rgba(0,170,170,0.28)">**Médias Móveis (MM):** substituem cada observação pela média de uma janela de $k$ períodos</mark> (reduzem ruído e eliminam sazonalidade de período $k$; perdem observações nas extremidades; **ATRFB 2023**, **TCU 2021**).
  - **Suavização Exponencial Simples (SES):** pondera observações com pesos que decaem exponencialmente no passado:

$$\hat{Z}_{t+1} = \alpha Z_t + (1 - \alpha)\hat{Z}_t, \qquad 0 < \alpha < 1$$

    - Quanto maior $\alpha$ (próximo de $1$), <mark style="background:#fff88f">maior o peso do dado mais recente</mark> (reage rápido a mudanças); quanto menor $\alpha$ (próximo de $0$), <mark style="background:#fff88f">maior a suavização</mark>. Extensões: **Holt** (adiciona tendência) e **Holt-Winters** (adiciona tendência + sazonalidade).
- **Operadores de Defasagem ($B$) e Diferença ($\Delta$)** *(p. 39–41)*:
  - **Retardo/Defasagem ($B$ ou $L$):** $B Z_t = Z_{t-1}$ e $B^k Z_t = Z_{t-k}$.
  - **Diferença ($\Delta = 1 - B$):** $\Delta Z_t = Z_t - Z_{t-1}$. A 1ª diferença remove tendência linear; $\Delta^d = (1-B)^d$ remove tendência polinomial de grau $d$; <mark style="background:#fff88f">a diferença sazonal</mark> $\Delta_s = 1 - B^s$ remove sazonalidade de período $s$.
- **Estacionariedade (Fraca / de 2ª Ordem) e Ruído Branco** *(p. 42–47)*:
  - Uma série $Z_t$ é **fracamente estacionária** se satisfaz simultaneamente: (1) <mark>$E[Z_t] = \mu$ constante</mark>, (2) <mark>$\text{Var}(Z_t) = \sigma^2 < \infty$ constante</mark>, e (3) <mark>$\text{Cov}(Z_t, Z_{t+k}) = \gamma_k$ depende apenas da defasagem $k$</mark> (e não do tempo $t$).
  - **Ruído Branco ($\varepsilon_t$):** $E[\varepsilon_t] = 0$, $\text{Var}(\varepsilon_t) = \sigma^2$ constante e $\gamma_k = 0$ para todo $k \ne 0$ (<mark style="background:#fff88f">sem autocorrelação</mark>).
  - **Passeio Aleatório (*Random Walk*, $Z_t = Z_{t-1} + \varepsilon_t$):** <mark style="background:rgba(255,0,0,0.25)">**não estacionário**</mark> ($\text{Var}(Z_t) = t\sigma^2$ cresce com o tempo; possui raiz unitária), mas <mark style="background:#fff88f">sua 1ª diferença</mark> $\Delta Z_t = \varepsilon_t$ é ruído branco estacionário $\implies$ série integrada de ordem 1, $I(1)$ (TRT-16 MA 2022; CGE-SC 2023).
- **Autocovariância ($\gamma_k$), Autocorrelação (FAC, $\rho_k = \gamma_k/\gamma_0$) e Modelos $ARIMA(p, d, q)$** *(p. 48–106)*:
  - $p$: <mark style="background:#fff88f">ordem **Autorregressiva ($AR$)**</mark> — dependência em $p$ valores passados $Z_{t-1}, \dots, Z_{t-p}$ (estacionariedade do $AR(1)$: $|\phi_1| < 1$).
  - $d$: ordem de **Integração ($I$)** — número de diferenciações $\Delta^d$ para tornar a série estacionária.
  - $q$: ordem de **Médias Móveis ($MA$)** — dependência em $q$ choques passados $\varepsilon_{t-1}, \dots, \varepsilon_{t-q}$ (invertibilidade do $MA(1)$: $|\theta_1| < 1$; todo $MA(q)$ finito <mark style="background:rgba(255,0,0,0.25)">é sempre estacionário</mark>).

Identificação Box-Jenkins pela FAC e FACP:

| Modelo | Comportamento da FAC ($\rho_k$) | Comportamento da FACP ($\phi_{kk}$) |
|---|---|---|
| **$AR(p)$** | Decai exponencialmente ou em ondas senoidais | <mark>**Corta (zera) após a defasagem $p$**</mark> |
| **$MA(q)$** | <mark>**Corta (zera) após a defasagem $q$**</mark> | Decai exponencialmente ou em ondas senoidais |
| **$ARMA(p, q)$** | Decai gradualmente (infinita) | Decai gradualmente (infinita) |

> [!tip]- Lupa FGV: quadro FAC × FACP e pegadinha do Passeio Aleatório
> **A ideia em uma frase:** para identificar $AR(p)$ vs $MA(q)$ na FGV, decore a simetria e lembre que $MA(q)$ é sempre estacionário, enquanto $AR(1)$ exige $|\phi_1| < 1$.
>
> **Olhou o correlograma (CVM 2024, TJDFT 2022, DPE-RJ 2018):**
>
> | Modelo | FAC | FACP |
> | --- | --- | --- |
> | $MA(q)$ | <mark style="background:#fff88f">**corta**</mark> (pico só até o lag $q$) | decai |
> | $AR(p)$ | decai | <mark style="background:rgba(255,0,0,0.25)">**corta**</mark> (pico só até o lag $p$) |
>
> **Checou estacionariedade de $Z_t = c + \phi Z_{t-1} + \varepsilon_t$ (CGE-SC 2023):**
> - $|\phi| < 1 \implies$ estacionário com média $\mu = \frac{c}{1 - \phi}$ e $\text{Var}(Z_t) = \frac{\sigma^2}{1 - \phi^2}$;
> - $\phi = 1 \implies$ passeio aleatório (<span class="g-cond">**não estacionário**</span>, precisa de $d = 1$); $\phi = -1$ também não é estacionário, mas não é passeio aleatório.
>
> **O erro clássico:**
> - inverter FAC e FACP (achar que FAC corta em $AR(p)$);
> - achar que passeio aleatório é estacionário só porque, sem a constante $c$, tem média constante (sua variância explode com $t$).

> [!info]- Ponte
> Liga-se a [[P2 - Estatística Aplicada#Números-índice e séries temporais]], [[#Números Índices]] e [[#Coeficiente de Correlação Linear entre Dois Conjuntos de Dados]] (autocorrelação serial nos resíduos).

> [!question]- Cobrado em prova (FGV, 15 questões únicas do PDF Est. 17 — Séries Temporais)
> - **Modelo Clássico e Tendência / Médias Móveis (3):** IBGE 2016 (componentes da série temporal, gab. E, p. 16) · **ATRFB 2023** (tendência / médias móveis, gab. B, p. 29) · **TCU 2021** (médias móveis / tendência, gab. A, p. 30).
> - **Autocovariância e Autocorrelação (1):** TRT-16 MA 2022 (FAC / estacionariedade, gab. A, p. 46).
> - **Modelos ARIMA, FAC × FACP e Estacionariedade (11):** DPE-RJ 2018 (ARIMA / correlograma, gab. E, p. 64) · **CVM 2024** (ARIMA — estudo de caso 1, gab. B, p. 83) · **CVM 2024** (ARIMA — estudo de caso 2, gab. E, p. 85) · **CVM 2024** (ARIMA — estudo de caso 3, gab. E, p. 88) · **CGE-SC 2023** (estacionariedade / $AR(1)$, gab. A, p. 90) · TJDFT 2022 (ARIMA — bloco 1, gab. B, p. 92) · TJDFT 2022 (ARIMA — bloco 2, gab. D, p. 95) · TJDFT 2022 (ARIMA — bloco 3, gab. A, p. 99) · EPE 2022 (modelos ARIMA, gab. C, p. 102) · FEMPAR 2021 (média móvel de 7 dias / série temporal, gab. D, p. 103) · MP-BA 2017 (ARIMA, gab. D, p. 106).

> [!example]- Prova anterior: FGV 2023 · RFB Analista (Gerais) · Q58 (gab. B · oficial)
> **Trecho usado:** "Médias Móveis (MM): substituem cada observação pela média de uma janela de k períodos"
> **Como cobrou:** cálculo — média móvel simples k=2 sobre os 2 termos imediatamente anteriores: (148 + 144)/2 = 146
> **Lastro:** PDF p. 13 · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q58]]

> [!tip]- Lupa de prova: Médias móveis simples de janela k (padrão de 1 prova)
> **O padrão:** ATRFB 2023 Q58, projeção do próximo período com janela `k = 2`; esta regra só apareceu aqui até agora (padrão de 1 prova, não confirmado).
>
> ```text
> Janela k = 2
>
> série:   ...  ...  [t−2]  [t−1]  →  t
>                     └─ média ─┘   previsão
> ```
>
> **A armadilha:** usar toda a série ou deslocar a janela em vez de pegar os <mark style="background:rgba(255,0,0,0.25)">`k` termos imediatamente anteriores</mark> ao valor previsto.
>
> **Como resolver:** para prever o termo `t` com média móvel de `k` pontos, faça a <mark style="background:#fff88f">média aritmética exata</mark> dos `k` termos anteriores (`t-1` até `t-k`).
