---
disciplina: Estatística Aplicada
bloco: Mat. Fin./Estat./RLM
revisado:
prova: I
peso: 1
pontos: 0
origem: BA 2019
prioridade: importante
pontos_rs: 15
peso_rs: 3
prioridade_rs: importante
prova_rs: II
foco: RFB 2023 (FGV) · desde 2026-12-05
cssclasses:
  - estudo
---

# Estatística Aplicada

## Percentual de cobrança (VINTEUM Fiscal 4.0)

*Fonte: Guia de Estudo Regular Fiscal 4.0 (VINTEUM) — bancas FCC, FGV e CEBRASPE. Mesma tabela em `P1 - Estatística.md` (o guia trata como uma disciplina só).*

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

> Complemento de [[P1 - Estatística]], que conta os pontos da disciplina no edital RFB 2026.

---

> [!info]- Como preencher
> Cada `- [ ]` é um tópico. Ajuste `[dom:: N]` de 0 a 5 ao estudar; acrescente `[rev:: AAAA-MM-DD]` para
> o painel te cobrar. Escreva o conteúdo logo abaixo do cabeçalho do tópico, no formato que quiser.


- # Variáveis aleatórias
    
    - **Variável aleatória contínua**
        
        ### - Função densidade de probabilidade
    - **2.2 Função Densidade de Probabilidade (FDP)**

- Para **variáveis contínuas**, as probabilidades correspondem à **área abaixo de um intervalo da função de densidade de probabilidade.**

📚Por exemplo:

- Dada uma determinada variável aleatória contínua X, em que “a” e “b” são valores entre o intervalo de possibilidades dessa variável, a probabilidade de que X pertença ao intervalo [a, b] é <mark style="background:#fff88f">igual à área abaixo da função</mark>. Assim:

**P(a<X<b) = área da superfície hachurada.**

![[P2 - Estatística Aplicada - 5225b806.png]]

- Para calcular a área abaixo de uma curva é que são utilizados os conhecimentos de cálculo integral.

![[Captura de Tela 2026-08-15 às 22.07.37.png|379]]

⚠️ Se perguntarem qual a probabilidade de que X seja exatamente igual a “a” ou “b”, **a resposta é zero.**

**2.2.1 FDP utilizando propriedades de figuras geométricas** 

- Muitas vezes as bancas fornecem a FDP de uma distribuição contínua e questionam acerca da probabilidade de algum evento nessa distribuição. Para encontrar esse valor, é necessário descobrir a <mark style="background:#fff88f">área abaixo da FDP</mark>. Em regra, esse cálculo exige aplicação de matemática diferencial (derivadas e integral).  
      
    
- Todavia, quando a função apresentada envolve <span class="g-cond">apenas equações de 1º grau</span>, é possível calcular a área apenas utilizando o cálculo de áreas de triângulo, retângulo ou trapézio.

    - 
        ### - FDP para variáveis contínuas
            
        ### - Esperança, moda e quantis de variáveis contínuas
            
        ### - Medidas de dispersão para variáveis contínuas
            
    - **Introdução: conceito de variável, variáveis discretas e contínuas**
        
    - **Variável aleatória discreta**
        
        ### - Distribuição de probabilidade para variáveis discretas
            
        ### - Esperança, moda e quantis de variáveis discretas
            
        ### - Medidas de dispersão para variáveis discretas
            
    - **Teorema de Chebyshev**
        
    - **Funções de variáveis aleatórias discretas**
        
    - **Funções de variáveis contínuas**
        
- **Principais distribuições discretas**
    
    ### - Distribuição uniforme discreta
        
    ### - Distribuição de Bernoulli
        
    ### - Distribuição binomial
        
    ### - Distribuição de Poisson







### Estatística descritiva aplicada a dados fiscais
- [ ] status [dom:: 2] [peso:: 3]

### Amostragem aplicada à seleção de contribuintes
- [ ] status [dom:: 2] [peso:: 3]

### Estimação e intervalos de confiança
- [ ] status [dom:: 2] [peso:: 3]

### Testes de hipóteses
- [x] status [dom:: 2] [peso:: 3] [prova:: 2] ✅ 2026-09-18

> [!example]- Prova anterior: FGV 2023 · RFB (Gerais) · Q31 (gab. E · oficial)
> **Trecho usado:** dualidade IC × teste bilateral em [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]]: p0 dentro do IC de 95% não é rejeitado a 5%; fora, é rejeitado (PDF 13 de Estatística, p. 171–191).
> **Como cobrou:** conceito — Teste de hipótese pelo intervalo de confiança; a certa é "(E) F, F e F."
> **Lastro:** PDF p. 8 · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q31]]

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova I) · Q27 (gab. B · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Teste da média com variância desconhecida; a certa é "(B) t-student com 15 graus de liberdade."
> **Lastro:** PDF p. 6 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova I)#Q27]]

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova I) · Q29 (gab. B · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Qui-quadrado de independência; a certa é "(B) qui-quadrado com 20 graus de liberdade."
> **Lastro:** PDF p. 7 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova I)#Q29]]

### Correlação e regressão
- [ ] status [dom:: 2] [peso:: 3]

### Números-índice e séries temporais
- [ ] status [dom:: 2] [peso:: 3]


> [!info]- Ponte (conteúdo completo centralizado em P1 - Estatística)
> A teoria completa de decomposição clássica, suavização exponencial, operadores $B$/$\Delta$, estacionariedade, FAC × FACP, modelos $ARIMA(p, d, q)$ e as 15 questões FGV únicas do PDF Est. 17 estão em [[P1 - Estatística#Séries Temporais]]; números-índice em [[P1 - Estatística#Números Índices]].
