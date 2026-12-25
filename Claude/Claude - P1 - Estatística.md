---
materia: P1 - Estatística
tipo: gemini-resumos
tags:
---

# 🤖 Resumos Claude: [[P1 - Estatística]]

## 💭 Dúvidas respondidas

### 25/12

> [!question]- 25/12/2026 · P1 - Estatística · pelo menos um dia sem chuva = 1 − P(chuva nos dois) (análise enxuta do lote P5 da /slot S4)
> **Explicação do Tutor:**
> "Pelo menos um dia **sem** chuva" tem como contrário ==chuva nos dois dias==. A conta é 1 − 0,3 × 0,4 = 88%. O 58% sai de 1 − 0,7 × 0,6 e responde a outra pergunta: pelo menos um dia **com** chuva. Na prova, escreva o contrário da frase antes de multiplicar.
>
> > [!example]- 📊 Quadro de Confronto
> > | Pedido | Contrário | Conta | Resultado |
> > | --- | --- | --- | --- |
> > | pelo menos um dia **sem** chuva | chuva nos dois | 1 − 0,3 × 0,4 | **88%** |
> > | pelo menos um dia **com** chuva | nenhum com chuva | 1 − 0,7 × 0,6 | 58% |
> > | nenhum dia com chuva | pelo menos um com chuva | 0,7 × 0,6 | 42% |
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Probabilidade do Evento Complementar]] — `MATERIAS/P1 - Estatística.md:1117` · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q27]]

### 23/12

> [!question]- 23/12/2026 · P1 - Estatística · variância pede raiz; valor dentro do intervalo não se rejeita (análise enxuta do lote R2 da /revisao)
> **Explicação do Tutor:**
> Média ± Zé Sigma sobre a raiz de n: ==x̄ ± z·σ/√n==.
> Deu variância? Tire a raiz antes de qualquer conta.
> Valor testado dentro do intervalo: não rejeita. Fora: rejeita.
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Intervalo de confiança: da amostra para a população]] — P1 - Estatística:1727-1745 e 1842; questão base 993785034:Q43 (FGV, Prefeitura de Vitória, 2024)

### 22/12

> [!question]- 22/12/2026 · P1 - Estatística · p0 fora do intervalo rejeita H0; não existe decisão inconclusiva (análise enxuta do lote R4 da /revisao)
> **Explicação do Tutor:**
> Com o intervalo de confiança pronto, ==não há conta==: olhe se p0 está ==dentro== (não rejeita) ou ==fora== (rejeita). IC de 95% corresponde ao teste bilateral a 5%.
>
> > [!example]- 📊 Quadro de Confronto
> > | p0 | Posição | Decisão a 5% |
> > | --- | --- | --- |
> > | 0,20 | dentro | não rejeita |
> > | 0,15 | fora | rejeita |
> > | 0,23 | fora | rejeita |
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]] — `MATERIAS/P1 - Estatística.md:2197` e `:2203` · FGV 2023 RFB Auditor (Gerais) Q31

### 13/12

> [!question]- 13/12/2026 · P1 - Estatística · pelo menos 2 = exatamente 2 + exatamente 3 (análise enxuta do lote SM1 da /simulado)
> **Explicação do Tutor:**
> Probabilidade sem reposição = ==C(favoráveis)/C(total)==. "Pelo menos k" = soma de exatamente k, k+1… até o máximo (ou 1 − complementar). Aqui: (C(3,2)·5 + 1)/C(8,3) = 16/56 = 2/7.
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Cálculo de Probabilidades Usando Análise Combinatória]] — `MATERIAS/P1 - Estatística.md:1271` · TEC 108013227 Q10 (FCC Pref SP 2025, adaptada)

### 12/12

> [!question]- 12/12/2026 · P1 - Estatística · potência = 1-β, não β (análise enxuta do lote R2 da /revisao)
> **Explicação do Tutor:**
> ==Potência = 1-β = P(rejeitar H0 | H0 falsa)==. Calcule a probabilidade da região de rejeição usando o parâmetro verdadeiro; o complemento é o β. Moeda 3 lançamentos, rejeita em 3 iguais, p = 2/3: potência 1/3, β 2/3.
>
> > [!example]- 📊 Quadro de Confronto
> > | Decisão | H0 verdadeira | H0 falsa |
> > | --- | --- | --- |
> > | Rejeitar H0 | erro tipo I (α) | acerto: potência (1-β) |
> > | Não rejeitar H0 | acerto | erro tipo II (β) |
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Testes de Hipóteses]] — MATERIAS/P1 - Estatística.md:1496 e 1561 · FCC 2026 SEFAZ-GO Q16

### 11/12

> [!question]- 11/12/2026 · P1 - Estatística · potência 1-β × confiança 1-α (análise enxuta do lote R3 da /revisao)
> **Explicação do Tutor:**
> Rejeitar H0 falsa = ==potência (1 − β)==: pega o sonegador. Não rejeitar H0 verdadeira = ==1 − α==: deixa o regular em paz. Primeiro decida se H0 é verdadeira ou falsa no caso; depois escolha a letra grega.
>
> > [!example]- 📊 Quadro de Confronto
> > | | H0 verdadeira (regular) | H0 falsa (sonegador) |
> > | --- | --- | --- |
> > | Autuar (rejeitar H0) | erro tipo I (α) | potência (1 − β) |
> > | Não autuar | confiança (1 − α) | erro tipo II (β) |
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Testes de Hipóteses]] — MATERIAS/P1 - Estatística.md:1496 e 1525

### 06/12

> [!question]- 06/12/2026 · P1 - Estatística · na Poisson, média e variância são ambas iguais a lambda (não 1/lambda) (análise enxuta do lote R2 da /revisao)
> **Explicação do Tutor:**
> Quando n é grande e p é pequeno (evento raro), a Binomial aproxima-se da ==Poisson com λ = n·p==. Na Poisson, ==média e variância são sempre iguais a λ== (aqui, 4 e 4; desvio padrão = √4 = 2). Não misture com a Exponencial, que usa 1/λ na média e 1/λ² na variância.
>
> > [!example]- 📊 Quadro de Confronto
> > | Distribuição | Média E(X) | Variância V(X) | Desvio padrão |
> > | --- | --- | --- | --- |
> > | **Poisson (λ)** | **λ** | **λ** | **√λ** |
> > | **Exponencial (λ)** | 1/λ | 1/λ² | 1/λ |
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Distribuições Discretas]] — MATERIAS/P1 - Estatística.md:1081, 1098, 1114-1119

> [!question]- 06/12/2026 · P1 - Estatística · reincidência: na Poisson, E(X) = V(X) = λ e DP = √λ (1/λ é da Exponencial) (análise enxuta do lote R3 da /revisao)
> **Explicação do Tutor:**
> Fique com uma imagem só: na ==Poisson==, ==E(X) = λ==, ==V(X) = λ== e ==DP = √λ== (nunca aparece fração 1/λ). Se vir 1/λ ou 1/λ², é ==Exponencial== (tempo entre chegadas), não Poisson (contagem de eventos).
>
> > [!example]- 📊 Quadro de Confronto
> > | Distribuição | Média E(X) | Variância V(X) | Desvio padrão |
> > | --- | --- | --- | --- |
> > | **Poisson (λ)** | **λ** | **λ** | **√λ** |
> > | **Exponencial (λ)** | 1/λ | 1/λ² | 1/λ |
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Distribuições Discretas]] — MATERIAS/P1 - Estatística.md:1081, 1098, 1114-1119

### 03/12

> [!question]- 03/12/2026 · P1 - Estatística · eventos mutuamente excludentes com P>0 nunca são independentes (análise enxuta do lote P6 da /slot S4)
> **Explicação do Tutor:**
> Com P(A) > 0 e P(B) > 0, ==excludentes e independentes são incompatíveis==. Excludentes têm interseção zero e P(B | A) = 0 ≠ P(B), logo são ==fortemente dependentes==. Só poderiam ser ambos se algum evento tivesse probabilidade zero.
>
> > [!example]- 📊 Quadro de Confronto
> > | Propriedade | Independentes | Mutuamente excludentes (P > 0) |
> > |---|---|---|
> > | Interseção | P(A ∩ B) = P(A)·P(B) > 0 | P(A ∩ B) = 0 |
> > | Condicional | P(B \| A) = P(B) | P(B \| A) = 0 (fortemente dependentes) |
> > | União | P(A) + P(B) − P(A)·P(B) | P(A) + P(B) |
> > | Podem ser ambos? | Nunca (com P > 0) | Nunca (com P > 0) |
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Probabilidade da União]] — MATERIAS/P1 - Estatística.md:856-857, 891-899

> [!question]- 03/12/2026 · P1 - Estatística · regra empírica da normal (μ±2σ é 95%, não 68%) e aproximação Binomial→Poisson (análise enxuta do lote P7 da /slot S4)
> **Explicação do Tutor:**
> Antes de aplicar a ==regra empírica== (68–95–99,7), divida a distância até a média por σ para ver quantos desvios padrão são: 80k ± 20k = ±2σ → ==95%== (68% é só ±1σ = 70k a 90k).
>
> > [!example]- 📊 Quadro de Confronto
> > | Intervalo | Desvios padrão | Regra empírica | Valores (μ=80k, σ=10k) |
> > |---|---|---|---|
> > | μ ± 1σ | 1σ | ≈ 68% | R$ 70.000 a R$ 90.000 |
> > | μ ± 2σ | 2σ | ≈ 95% | R$ 60.000 a R$ 100.000 |
> > | μ ± 3σ | 3σ | ≈ 99,7% | R$ 50.000 a R$ 110.000 |
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Distribuições Contínuas]] — MATERIAS/P1 - Estatística.md:1137-1141; 108833083:Q104 (FCC 2026 SEFAZ-MT)

> [!question]- 03/12/2026 · P1 - Estatística · probabilidade total em árvore com quatro caminhos (análise enxuta do lote P7 da /slot S4)
> **Explicação do Tutor:**
> Em árvore de 2 níveis, monte os 4 ramos em tabela (Chuva/Sem chuva × Trânsito/Sem trânsito), multiplique ao longo de cada ramo e ==reduza todos ao mesmo denominador== antes de somar.
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Teorema da Probabilidade Total]] — Questoes/Provas/FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Básicos).md:281-299

> [!question]- 03/12/2026 · P1 - Estatística · diferença de normais independentes soma as variâncias (nunca subtrai) (análise enxuta do lote P7 da /slot S4)
> **Explicação do Tutor:**
> Em D = X1 − X2 (independentes), ==média subtrai, variância SOMA==: Var(aX + bY) = a²Var(X) + b²Var(Y), e (−1)² = +1. Aqui: μ = 50−30 = 20, σ² = 9+16 = 25 → σ = 5.
>
> > [!example]- 📊 Quadro de Confronto
> > | Operação (X1, X2 indep.) | Média | Variância | Desvio padrão |
> > |---|---|---|---|
> > | X1 + X2 | μ1 + μ2 | σ1² + σ2² | √(σ1² + σ2²) |
> > | X1 − X2 | μ1 − μ2 | σ1² + σ2² (SOMA!) | √(σ1² + σ2²) |
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Distribuições Contínuas]] — MATERIAS/P1 - Estatística.md:1166-1169

### 26/11

> [!question]- 26/11/2026 · P1 - Estatística · binomial: o fracasso vai elevado a n − k (análise enxuta do lote P3 da /slot S4)
> **Explicação do Tutor:**
> Binomial: ==C(n,k)·p^k·q^(n−k)==. Os expoentes somam n: k sucessos e n − k fracassos.
> Erro de 26/11: elevei o q a 1 (9/32). Antes de marcar, some os expoentes.
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] — MATERIAS/P1 - Estatística.md:1040

### 22/11

> [!question]- 22/11/2026 · P1 - Estatística · X − Y: subtrai médias, soma variâncias (análise enxuta do lote P3 da /slot S4)
> **Explicação do Tutor:**
> X ± Y (independentes): ==média = μ1 ± μ2==; ==variância = σ1² + σ2²== nos dois casos. Desvio padrão não se soma: soma-se a variância e tira-se a raiz.
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Distribuições Contínuas]] — `MATERIAS/P1 - Estatística.md:1166` e `:1168`

> [!question]- 22/11/2026 · P1 - Estatística · não ocorrem ambos é 1 − P(A∩B), não 1 − P(A∪B) (ilusão de saber, reincidente) (análise enxuta do lote P5 da /slot S4)
> **Explicação do Tutor:**
> "Não ocorrem ambos" = ==1 − P(A∩B)==: só o miolo sai.
> "Nem A nem B" = ==1 − P(A∪B)==: sai tudo que tem A ou B.
> Pergunte: o enunciado nega o "e" ou o "ou"?
>
> > [!example]- 📊 Quadro de Confronto
> > | Expressão | Complementar de | Fórmula |
> > | --- | --- | --- |
> > | não ocorrem ambos | interseção | 1 − P(A∩B) |
> > | nem A nem B | união | 1 − P(A∪B) |
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Probabilidade do Evento Complementar]] — MATERIAS/P1 - Estatística.md:924-926 e lupa :931

> [!question]- 22/11/2026 · P1 - Estatística · nem A nem B = produto dos complementares (0,42); 0,88 é não ocorrem ambos (troca do par, 2ª vez no dia) (análise enxuta do lote P6 da /slot S4)
> **Explicação do Tutor:**
> ==Nem A nem B== = fora dos dois círculos = 1 − P(A∪B); com independentes, (1−P(A))(1−P(B)).
> ==Não ocorrem ambos== = fora só do miolo = 1 − P(A∩B).
> Antes de calcular, desenhe a região que sobra.
>
> > [!example]- 📊 Quadro de Confronto
> > | Pergunta | Fórmula | Aqui |
> > | --- | --- | --- |
> > | nem A nem B (nenhum) | 1 − P(A∪B) = (1−P(A))(1−P(B)) | 0,42 |
> > | não ocorrem ambos | 1 − P(A∩B) | 0,88 |
> > | pelo menos um | P(A∪B) | 0,58 |
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Probabilidade do Evento Complementar]] — MATERIAS/P1 - Estatística.md:924 e lupa :930

### 20/11

> [!question]- 20/11/2026 · P1 - Estatística · excludentes com P > 0 são dependentes (análise enxuta do lote R1 da /revisao S1)
> **Explicação do Tutor:**
> Com P(A) > 0 e P(B) > 0, ==mutuamente excludentes nunca são independentes==: P(A∩B) = 0, mas P(A)·P(B) > 0. Teste rápido: P(B | A) = 0 ≠ P(B).
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Eventos Independentes e Eventos Mutuamente Excludentes]] — MATERIAS/P1 - Estatística.md:831 e 834

> [!question]- 20/11/2026 · P1 - Estatística · não ocorrem ambos é 1 − P(A∩B) (análise enxuta do lote R2 da /revisao S1)
> **Explicação do Tutor:**
> ==Não ocorrem ambos== = 1 − P(A∩B). ==Nem A nem B== = 1 − P(A∪B). A palavra 'ambos' puxa a interseção.
>
> > [!example]- 📊 Quadro de Confronto
> > | Frase | Evento | Conta |
> > | --- | --- | --- |
> > | não ocorrem ambos | (A∩B)ᶜ | 1 − P(A∩B) |
> > | nem A nem B | (A∪B)ᶜ | 1 − P(A∪B) |
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Probabilidade do Evento Complementar]] — MATERIAS/P1 - Estatística.md:857 a 862

### 19/11

> [!question]- 19/11/2026 · P1 - Estatística · P(A) = 0 não quer dizer evento impossível (análise enxuta do lote P4 da /slot S4)
> **Explicação do Tutor:**
> ==P(∅) = 0==, mas ==P(A) = 0 não implica A = ∅== (ponto exato na contínua).
> Monotonicidade: A ⊆ B ⇒ P(A) ≤ P(B).
> Diferença: P(A − B) = P(A) − P(A ∩ B), nunca − P(B).
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Axiomas de Kolmogorov e Propriedades]] — P1 - Estatística:725 e :729 (lupa)

> [!question]- 19/11/2026 · P1 - Estatística · medida da amostra é estatística (análise enxuta do lote P4 da /slot S4)
> **Explicação do Tutor:**
> Amostra → ==estatística==; população → ==parâmetro==.
> Não existe "parâmetro amostral": a estatística é o que estima o parâmetro.
>
> > [!example]- 📊 Quadro de Confronto
> > | | Estatística | Parâmetro |
> > | --- | --- | --- |
> > | De onde sai | amostra | população |
> > | Exemplos | média, variância, mediana amostrais | média, variância, mediana populacionais |
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Bloco A: Estatística Descritiva]] — P1 - Estatística:53-54

> [!question]- 19/11/2026 · P1 - Estatística · excludentes com probabilidade positiva são dependentes (análise enxuta do lote P4 da /slot S4)
> **Explicação do Tutor:**
> Excludente = ==não ocorrem juntos== (P(A∩B) = 0).
> Independente = ==um não altera o outro== (P(A∩B) = P(A)P(B)).
> Com P(A) e P(B) positivas, as duas coisas ==nunca valem juntas==.
>
> > [!example]- 📊 Quadro de Confronto
> > | | Independentes | Excludentes |
> > | --- | --- | --- |
> > | P(A∩B) | P(A)·P(B) | 0 |
> > | P(B dado A) | P(B) | 0 |
> > | P(A∪B) | P(A)+P(B)−P(A)P(B) | P(A)+P(B) |
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Eventos Independentes e Eventos Mutuamente Excludentes]] — P1 - Estatística:831 e lupa logo abaixo

> [!question]- 19/11/2026 · P1 - Estatística · favoráveis e possíveis contados do mesmo jeito (análise enxuta do lote P4 da /slot S4)
> **Explicação do Tutor:**
> P = favoráveis / possíveis, ==contados da mesma forma==.
> Sem ordem: C em cima e C embaixo. Com ordem: A em cima e A embaixo.
> Confira pela cascata: 4/6 × 3/5.
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Cálculo de Probabilidades Usando Análise Combinatória]] — P1 - Estatística:906

> [!question]- 19/11/2026 · P1 - Estatística · na subtração as variâncias se somam (análise enxuta do lote P4 da /slot S4)
> **Explicação do Tutor:**
> X₁ − X₂ independentes: ==média μ₁ − μ₂==, ==variância σ₁² + σ₂²==.
> Motivo: Var(aX) = a²Var(X), e (−1)² = 1.
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Distribuições Contínuas]] — P1 - Estatística:1071 (callout Normal: combinações lineares)

> [!question]- 19/11/2026 · P1 - Estatística · P(nenhum) de independentes é o produto dos complementares (reincidência) (análise enxuta do lote P4 da /slot S4)
> **Explicação do Tutor:**
> ==Independentes: P(nenhum) = (1 − P(A))(1 − P(B))==.
> 1 − P(A) − P(B) desconta a interseção duas vezes (só serve para excludentes).
> Pelo menos um = 1 − nenhum.
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Probabilidade da União]] — P1 - Estatística:797, :819 e :856

> [!question]- 19/11/2026 · P1 - Estatística · "não ocorrem ambos" é o complementar da interseção (análise enxuta do lote P4 da /slot S4)
> **Explicação do Tutor:**
> ==Nem A nem B== → 1 − P(A ∪ B).
> ==Não ambos== → 1 − P(A ∩ B).
> "Não ambos" só tira o caso dos dois juntos.
>
> > [!example]- 📊 Quadro de Confronto
> > | Frase | Evento | Conta |
> > | --- | --- | --- |
> > | nem A nem B | (A ∪ B)ᶜ | 1 − P(A∪B) |
> > | não ocorrem ambos | (A ∩ B)ᶜ | 1 − P(A∩B) |
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Probabilidade do Evento Complementar]] — P1 - Estatística:851-853

### 15/11

> [!question]- 15/11/2026 · P1 - Estatística · falso positivo é erro tipo I, de probabilidade α (análise enxuta do lote R5 da /revisao simulado)
> **Explicação do Tutor:**
> Tipo I = ==falso positivo== (rejeita H0 verdadeira, prob. α). Tipo II = falso negativo (não rejeita H0 falsa, prob. β).
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Testes de Hipóteses]] — `MATERIAS/P1 - Estatística.md:1311-1312`

### 14/11

> [!question]- 14/11/2026 · P1 - Estatística · Ogiva nos limites, de novo (análise enxuta do R2 da /revisao S1)
> **Explicação do Tutor:**
> A ==ogiva== é ==acumulada== e usa os ==limites das classes==; o ==ponto médio== é do polígono de frequências, que é simples. Separe os dois eixos: que frequência (simples ou acumulada) e onde se plota (ponto médio ou limite).
>
> > [!example]- 📊 Quadro de Confronto
> > | Gráfico | Frequência | Eixo horizontal |
> > | --- | --- | --- |
> > | Polígono | simples | pontos médios |
> > | Ogiva | acumulada | limites das classes |
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Distribuição de frequências]] — `MATERIAS/P1 - Estatística.md:148`

### 13/11

> [!question]- 13/11/2026 · P1 - Estatística · Ogiva nos limites, polígono nos pontos médios (análise enxuta do R1 da /revisao S1)
> **Explicação do Tutor:**
> O ==polígono de frequências== liga os ==pontos médios== do topo dos retângulos do histograma e fecha nas pontas com classes fictícias de frequência 0, por isso tem a mesma área do histograma. A ==ogiva== é de frequência ==acumulada==: o acumulado de uma classe só fica completo quando ela termina, então a ogiva usa os ==limites das classes==.
>
> > [!example]- 📊 Quadro de Confronto
> > | Gráfico | Frequência | Eixo horizontal |
> > | --- | --- | --- |
> > | Polígono | simples | pontos médios |
> > | Ogiva | acumulada | limites das classes |
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Distribuição de frequências]] — `MATERIAS/P1 - Estatística.md:148`

### 12/11

> [!question]- 12/11/2026 · P1 - Estatística · Erro tipo I é rejeitar H0 verdadeira (análise enxuta do lote P16)
> **Explicação do Tutor:**
> Erro tipo I é o ==falso positivo==: rejeitar H0 quando ela é ==verdadeira==. O nome não vem da conclusão isolada, vem do cruzamento entre a **decisão** e o **estado real**: rejeitar + H0 verdadeira = tipo I (α); não rejeitar + H0 falsa = tipo II (β). "Não rejeitar H0 falsa" é o tipo II, não o I.
>
> > [!example]- 📊 Quadro de Confronto
> > | | H0 verdadeira | H0 falsa |
> > | --- | --- | --- |
> > | **Rejeitar H0** | Erro Tipo I (α) | decisão correta (potência) |
> > | **Não rejeitar H0** | decisão correta | Erro Tipo II (β) |
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Testes de Hipóteses]] — `MATERIAS/P1 - Estatística.md:620`

> [!question]- 12/11/2026 · P1 - Estatística · Potência é 1 − β, não o p-valor (análise enxuta do lote P16)
> **Explicação do Tutor:**
> Potência é a chance de o teste ==acertar quando deve acusar==: rejeitar H0 quando ela é de fato ==falsa==, igual a ==1 − β==. Com potência 0,80, β = 0,20 — e β é o erro de **não rejeitar** H0 falsa. O ==p-valor== sai dos dados da amostra; ==α== é fixado antes de olhar a amostra. Quatro números que a banca troca de propósito.
>
> > [!example]- 📊 Quadro de Confronto
> > | Grandeza | O que mede |
> > | --- | --- |
> > | α | P(rejeitar H0 verdadeira) — fixado antes |
> > | β | P(não rejeitar H0 falsa) |
> > | potência | P(rejeitar H0 falsa) = 1 − β |
> > | p-valor | P(resultado tão extremo quanto o observado, sob H0) |
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Testes de Hipóteses]] — `MATERIAS/P1 - Estatística.md:629`

### 12/11

> [!question]- 12/11/2026 · P1 - Estatística · Erro tipo II, 2ª vez no dia (análise enxuta do lote P17)
> **Explicação do Tutor:**
> O erro se nomeia pelo par ==decisão + estado real==, nunca pelo que "deveria ter sido feito". Não rejeitar H0 + H0 falsa = ==erro tipo II (β)==. A letra que parecia certa ("a hipótese era falsa e ele deveria rejeitar") descreve a situação, mas o nome continua tipo II. Segunda ocorrência no mesmo dia: o nó é o mesmo do P16.
>
> > [!example]- 📊 Quadro de Confronto
> > | Decisão × realidade | Nome |
> > | --- | --- |
> > | Rejeitar H0, H0 verdadeira | Erro tipo I (α) |
> > | Não rejeitar H0, H0 falsa | Erro tipo II (β) |
> > | Rejeitar H0, H0 falsa | acerto (potência) |
> > | Não rejeitar H0, H0 verdadeira | acerto (1 − α) |
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Testes de Hipóteses]] — `MATERIAS/P1 - Estatística.md:621`

### 12/11

> [!question]- 12/11/2026 · P1 - Estatística · Poisson: média e variância iguais a λ (análise enxuta do lote P19)
> **Explicação do Tutor:**
> Na ==Poisson== os dois primeiros momentos coincidem: ==E(X) = V(X) = λ==. Não existe "média 5 e variância 0,2": isso seria a ==exponencial==, onde média = 1/λ e variância = 1/λ². E √5 é o desvio padrão (raiz da variância), não a variância.
>
> > [!example]- 📊 Quadro de Confronto
> > | Distribuição | E(X) | V(X) |
> > | --- | --- | --- |
> > | Poisson(λ) | λ | λ |
> > | Exponencial(λ) | 1/λ | 1/λ² |
> > | Binomial(n,p) | n·p | n·p·q |
> >
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Distribuições Discretas]] — `MATERIAS/P1 - Estatística.md:477` e `:510`

### 12/11

> [!question]- 12/11/2026 · P1 - Estatística · Sem reposição é hipergeométrica, não binomial (análise enxuta do lote P21)
> **Explicação do Tutor:**
> A pergunta que decide é a ==reposição==: sem repor, a chance muda a cada retirada e a distribuição é a ==hipergeométrica== (N população, S sucessos, n amostra). A letra que você marcou confundiu o ==tamanho da população== (N = 50) com o número de ensaios (n = 5).
>
> > [!example]- 📊 Quadro de Confronto
> > | Retirada | Distribuição |
> > | --- | --- |
> > | Com reposição / população infinita | binomial (n, p) |
> > | Sem reposição, população finita | hipergeométrica (N, S, n) |
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Distribuições Discretas]] — `MATERIAS/P1 - Estatística.md:476` e `:510`

> [!question]- 12/11/2026 · P1 - Estatística · Binomial aproximada por Poisson (análise enxuta do lote P21)
> **Explicação do Tutor:**
> n ==muito grande== e p ==muito pequeno==, com λ = n·p: a binomial vira **Poisson** (aqui λ = 400 × 0,01 = 4). "Bastam os pedidos até o 4º erro" seria ==geométrica==, mas o enunciado pede o total de erros nos 400 pedidos, não a espera até o primeiro.
>
> > [!example]- 📊 Quadro de Confronto
> > | Pergunta do enunciado | Distribuição |
> > | --- | --- |
> > | Exatamente k eventos, n grande e p pequeno | Poisson (λ = n·p) |
> > | Quantos ensaios até o 1º sucesso | geométrica |
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Distribuições Discretas]] — `MATERIAS/P1 - Estatística.md:494`

### 12/11

> [!question]- 12/11/2026 · P1 - Estatística · Valores equiprováveis é uniforme discreta (análise enxuta do lote P22)
> **Explicação do Tutor:**
> Um único sorteio em que cada valor de a a b tem a mesma chance é ==uniforme discreta== (P = 1/(b−a+1)). Chamou de binomial porque "8" apareceu no enunciado, mas binomial exige ==n tentativas independentes== com sucesso/fracasso — aqui há **um** sorteio, e o 8 é o intervalo, não o n.
>
> > [!example]- 📊 Quadro de Confronto
> > | Enunciado | Distribuição |
> > | --- | --- |
> > | Um sorteio, valores equiprováveis | uniforme discreta |
> > | n tentativas independentes | binomial |
> >
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Distribuições Discretas]] — `MATERIAS/P1 - Estatística.md:478`

### 05/11

> [!question]- 05/11/2026 · P1 - Estatística · Probabilidade por combinação sem reposição (análise enxuta do lote P10)
> **Explicação do Tutor:**
> Retirar ==de uma vez== não tem ordem: favoráveis e possíveis se contam os dois por ==combinação==. 4 brancas e 2 pretas, 2 brancas: C(4,2)/C(6,2) = 6/15 = ==2/5==. Em cascata dá o mesmo: 4/6 × 3/5. Multiplicar 4/6 × 4/6 = 4/9 é ==com reposição==.
>
> > [!example]- 📊 Quadro de Confronto
> > | Situação | Conta | P |
> > | --- | --- | --- |
> > | Sem reposição (de uma vez) | C(4,2)/C(6,2) | 2/5 |
> > | Com reposição | (4/6)² | 4/9 |
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Cálculo de Probabilidades Usando Análise Combinatória]]

> [!question]- 05/11/2026 · P1 - Estatística · Padronização da normal: Z usa o desvio padrão (análise enxuta do lote P12)
> **Explicação do Tutor:**
> ==Z== conta quantos ==desvios padrão== o valor está longe da média: Z = (X − μ)/σ. Se a banca der a ==variância==, tire a raiz antes: variância 16 → σ = 4; (58 − 50)/4 = ==2,0==. Dividir por 16 (0,5) é o erro clássico.
>
> > [!example]- 📊 Quadro de Confronto
> > | Dado do enunciado | O que entra no Z |
> > | --- | --- |
> > | Desvio padrão σ | σ direto |
> > | Variância σ² | √σ² |
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Distribuições Contínuas]]

> [!question]- 05/11/2026 · P1 - Estatística · Regra empírica 68-95-99,7 (análise enxuta do lote P13)
> **Explicação do Tutor:**
> Sem tabela: conte ==quantos σ== o intervalo tem de cada lado da média. μ = 60, σ = 5: de 50 a 70 é ±10 = ==±2σ== → ==95%==. ±1σ → 68%; ±3σ → 99,7%.
>
> > [!example]- 📊 Quadro de Confronto
> > | Intervalo | % |
> > | --- | --- |
> > | μ ± 1σ | 68% |
> > | μ ± 2σ | 95% |
> > | μ ± 3σ | 99,7% |
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Distribuições Contínuas]]

> [!question]- 05/11/2026 · P1 - Estatística · Fórmula do Z: padronizar é contar passos de σ
> **Pergunta:** entender a ideia da fórmula do Z (padronização da normal), como tutor, depois dos lotes P12 a P14 da /slot S4.
>
> **Explicação do Tutor:**
> O ==Z== não mede valor: mede ==quantos desvios padrão== o valor está da média. Existem infinitas normais (cada uma com seu μ e σ), mas só a ==normal padrão N(0,1)== está tabelada; o Z traduz qualquer uma para ela. Primeiro **X − μ** leva o centro ao zero (o sinal diz se está acima ou abaixo); depois **÷ σ** troca a régua para "passos". Na volta, desfaça ao contrário: <mark style="background:#fff88f">x = μ + z·σ</mark>. Se o enunciado der a variância, tire a <span class="g-cond">raiz</span> antes.
>
> > [!example]- 📊 Quadro de Confronto
> > | Situação | O que fazer | Erro esperado pela banca |
> > | --- | --- | --- |
> > | Dá o σ | Z = (X − μ)/σ direto | não dividir (8 em vez de 2) |
> > | Dá a ==variância== | tire a raiz e use σ | dividir pela variância (0,5 em vez de 2) |
> > | Intervalo em 1, 2 ou 3σ redondos | 68-95-99,7, sem tabela | marcar 99,7% em ±2σ |
> > | "Acima de" +2σ | (100% − 95%)/2 = 2,5% | marcar 5%, sem dividir entre as pontas |
> > | Dá o Z e pede o valor | x = μ + z·σ | ignorar o sinal de z |
>
> > [!todo]- 🌿 Mapa Conceitual
> > - 🔔 Normal: P(a < X < b) ➔ padroniza ➔ tabela ou regra empírica
> > - 📏 Intervalo de confiança: x̄ ± z·(σ/√n) ➔ o mesmo Z, para a média da amostra
> > - 🎯 z famosos: 90% ➔ 1,645 · 95% ➔ 1,96 · 99% ➔ 2,576
> > - ⚖️ Teste de hipóteses: a estatística de teste é um Z (quantos passos a amostra caiu longe do esperado)
>
> > [!success]- ✅ Palácio da Memória / Mnemônica
> > *(exemplo ilustrativo, sem lastro)* **Edifício Gauss.** O porteiro **μ** fica no térreo, andar 0. (1) Na porta, a placa manda subtrair o térreo: X − μ; quem desce ganha andar negativo. (2) O elevador tem degraus de tamanho **σ**; o ascensorista desconfiado só aceita desvio padrão e, se você entrega a variância, grita "**tira a raiz!**". (3) O painel mostra o andar em Z: subiu 8 com degraus de 4, andar 2. (4) Os andares 1, 2 e 3 têm placas pintadas: 68%, 95% e 99,7% dos moradores entre −n e +n. (5) Saída de emergência: desça pela escada multiplicando pelo degrau e some o térreo, μ + z·σ.
>
> > [!warning]- ⚠️ Pegadinha da Banca
> > A troca é **variância** por **desvio padrão**: a lupa da nota avisa que a banca costuma dar a variância. Outra: na regra empírica, ==±2σ== é 95% (não 99,7%), e "acima de +2σ" é metade do que fica fora, 2,5%.
>
> > [!quote]- 🧠 Dica de Comportamento
> > Em 05/11 ([[ERRO ESTATÍSTICA#💭 Dúvidas respondidas]]), no P12 você não marcou nada ("esqueci a fórmula") e no P13 marcou 99,7% achando que precisava da tabela: os dois vêm de tratar o Z como fórmula decorada, não como **contar passos**. Antes de qualquer conta de normal, pergunte "quantos σ cabem aqui?". Se der redondo, a regra empírica responde. No P14 você fechou 3 de 3.
>
> > [!info]- 🔗 Na matéria / Diagnóstico
> > **Onde está:** [[P1 - Estatística#Distribuições Contínuas]] (`MATERIAS/P1 - Estatística.md:532` padronização, `:534` regra empírica) · grifado em vermelho nos lotes P12 e P13
> > **Peso:** 9,9% VINTEUM · dom 2
> > **Seus erros:** [[ERRO ESTATÍSTICA#💭 Dúvidas respondidas]] · Z com variância (P12) e regra empírica em ±2σ (P13), 05/11
> > **Provas:** nenhuma prova do cofre cobra a padronização sozinha; o Z aparece no intervalo de confiança: [[FCC 2026 - ISS Manaus - AFTM (Gerais)#Q24]], [[FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Básicos)#Q12]], [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q30]]
> > **Vizinhas:** [[P1 - Estatística#Amostragem e Intervalos de Confiança]], [[P1 - Estatística#Medidas de Dispersão]]
> > **Diagnóstico do cofre:** ok para a fórmula (linha 532) e a regra empírica (linha 534); parcial no despadronizar, que só aparece dentro da lupa da normal
> > **Recomendação:** levar "x = μ + z·σ" ao texto principal e o Palácio do Edifício Gauss num callout recolhido na linha 532, via /triar-inbox
> > **Fonte:** cofre `MATERIAS/P1 - Estatística.md:532-546` e `:578-584`

### 13/10

> [!question]- 13/10/2026 · P1 - Estatística · CV quando se soma uma constante (análise enxuta do lote 21)
> **Explicação do Tutor:**
> Medida ==absoluta== (variância, desvio padrão) olha só o espalhamento: somar constante não muda, multiplicar por k muda. O ==CV== divide o desvio padrão pela média, então fica ao contrário: somar constante ==altera== o CV (a média muda) e multiplicar por k não altera (o k cancela).
>
> > [!example]- 📊 Quadro de Confronto
> > | Operação | Desvio padrão | Média | CV |
> > | --- | --- | --- | --- |
> > | Soma k | igual | muda | muda |
> > | Multiplica por k | × \|k\| | × k | igual |
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Medidas de Dispersão]]

> [!question]- 13/10/2026 · P1 - Estatística · Independentes × excludentes: P(nenhum) (análise enxuta do lote 23)
> **Explicação do Tutor:**
> Se A e B são ==independentes==, a chance de não ocorrer nenhum é o ==produto dos complementares==: (1−0,5)×(1−0,4) = 0,30. O 0,10 vem de 1 − P(A) − P(B), que só vale para ==mutuamente excludentes==.
>
> > [!example]- 📊 Quadro de Confronto
> > | Relação | P(A∩B) | P(nenhum) |
> > | --- | --- | --- |
> > | Independentes | P(A)·P(B) | (1−P(A))·(1−P(B)) |
> > | Excludentes | 0 | 1 − P(A) − P(B) |
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Probabilidade da União]]

> [!question]- 13/10/2026 · P1 - Estatística · Independentes × excludentes: interseção e união (análise enxuta do lote 24)
> **Explicação do Tutor:**
> ==Independentes== se multiplicam (P(A∩B) = P(A)·P(B)) e a união desconta esse produto. ==Mutuamente excludentes== nunca ocorrem juntos: interseção ==zero== e a união só soma. O 0,15 da letra D é o produto de independentes colado em excludentes.
>
> > [!example]- 📊 Quadro de Confronto
> > | Relação | P(A∩B) | P(A∪B) (0,3 e 0,5) |
> > | --- | --- | --- |
> > | Independentes | 0,15 | 0,65 |
> > | Excludentes | 0 | 0,80 |
>
> > [!info]- 🔗 Na matéria
> > [[P1 - Estatística#Probabilidade da União]]
