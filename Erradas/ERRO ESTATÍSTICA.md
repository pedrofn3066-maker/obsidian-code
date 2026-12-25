---
materia: estatística
tipo: caderno-de-erros
tags:
---
# 📉 Caderno de Erros: [[P1 - Estatística]]

> [!info] Regra de Ouro
> Copie apenas o estritamente necessário. O objetivo não é reescrever a aula, é registrar a "pegadinha" da banca e a lacuna do seu conhecimento.

---

## 🎯 Mapeamento de Pontos Cegos

> [!example]- 🗺️ Mapa mental: Estatística — meus erros mais comuns
> ![[Mapa de erros - Estatística (padrões).excalidraw]]

- **Matéria inteiramente nova** — primeiro caderno de Estatística (C02, 25/09/2026): 6 erros em 5 assuntos diferentes, todos dentro de Medidas de Dispersão (desvio em relação à média, desvio médio, variância/desvio padrão, coeficiente de variação, propriedades). Faz tempo que não revisa Estatística — o bloco inteiro precisa de reforço, não só um ponto isolado.
- **Propriedades das Medidas de Dispersão — 2 erros no caderno C02 (25/09/2026):** não aplicou corretamente que somar/subtrair constante não altera variância nem desvio padrão (grupos deslocados) e errou o sistema para achar `a` e `b` de uma transformação linear `Y = aX + b`. Padrão: sabe a regra de cor, mas trava ao aplicá-la num problema com números.

- **Erro tipo I × erro tipo II — 2 erros em 12/11** (lotes P16 e P17, /slot S4): nas duas vezes chamou de tipo I a situação "não rejeitar H0 falsa", que é o **tipo II**. O nó não é decorar a definição, é cruzar **decisão × estado real**; a banca escreve o caso como narrativa para não dar a pista do verbo.
- **Escolher a distribuição pelo enunciado — 3 erros em 12/11** (lotes P21 e P22, /slot S4): chamou de binomial um sorteio **sem reposição** (confundiu o tamanho da população N com o número de ensaios n), de geométrica uma **contagem total** de eventos e de binomial um **único sorteio equiprovável** (que é uniforme discreta). Ordem de decisão: "tem n fixo?" → "repõe?" → "é total de eventos, espera até o 1º, taxa por intervalo, ou um só sorteio equiprovável?".
---

## 💭 Dúvidas respondidas

*(Dúvidas tiradas com `/tirar-duvida`, com a questão e o apontamento. Uma por callout, agrupadas por dia: o dia mais novo fica no topo e cada dia é um bloco recolhível.)*

### 25/12

> [!calendar]- 📅 25/12/2026 (1 dúvida · clique para expandir)
> > [!question]- 25/12 20:13 · Estatística · Treino de evento complementar pela /slot S4 (estilo FGV, item ilustrativo, sem lastro de prova) — pelo menos um dia sem chuva = 1 − P(chuva nos dois)
> > Ana vai passar o fim de semana na praia. A probabilidade de chuva é de 30% no sábado e de 40% no domingo, e os eventos são independentes. A probabilidade de que ela tenha **pelo menos um dia sem chuva** é de
> >
> > (A) 42%.
> > (B) 46%.
> > (C) <mark style="background:rgba(163, 67, 31, 0.2)">58%.</mark>
> > (D) <mark style="background:#affad1">88%.</mark>
> > (E) 92%.
> >
> > **Marquei:** 🟥 C · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > O contrário de "pelo menos um dia **sem** chuva" é ==chover nos dois dias==. Como os dias são independentes, a chance de chover nos dois é 0,3 × 0,4 = 0,12. Logo, 1 − 0,12 = <span class="g-num">88%</span>. **(C)** 58% é 1 − 0,7 × 0,6: a chance de pelo menos um dia **com** chuva, que é a pergunta trocada.
> >
> > > [!example]- 🧩 Quadro
> > > | Pedido | Contrário | Conta | Resultado |
> > > | --- | --- | --- | --- |
> > > | pelo menos um dia **sem** chuva | chuva nos dois | 1 − 0,3 × 0,4 | **88%** |
> > > | pelo menos um dia **com** chuva | nenhum com chuva | 1 − 0,7 × 0,6 | 58% |
> > > | nenhum dia com chuva | pelo menos um com chuva | 0,7 × 0,6 | 42% |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Reincidência: o par "não ocorrem ambos" × "nenhum" já caiu em erros anteriores. Aqui a troca foi do evento: 58% responde "com chuva".
> >
> > > [!tip] 💡 Macete
> > > Escreva o contrário da frase antes da conta: "pelo menos um sem" → "todos com".
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Probabilidade do Evento Complementar]]
> > > **Fonte:** `MATERIAS/P1 - Estatística.md:1117` · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q27]]

### 23/12

> [!calendar]- 📅 23/12/2026 (1 dúvida · clique para expandir)
> > [!question]- 23/12 11:55 · Estatística · Treino de intervalo de confiança e teste bilateral pela /revisao (estilo FGV, item ilustrativo, sem lastro de prova) — variância pede raiz; valor dentro do intervalo não se rejeita
> > Uma amostra aleatória simples de tamanho 25, de uma população normal com variância igual a 4, resultou em média amostral de 5,48. Considere P(−1,96 < Z < 1,96) = 0,95. O intervalo de 95% de confiança para μ e a decisão sobre H₀: μ = 6, contra H₁: μ ≠ 6, a 5% de significância, são, **respectivamente**,
> >
> > (A) (3,91; 7,05) e não rejeitar H₀.
> > (B) (4,70; 6,26) e rejeitar H₀.
> > (C) <mark style="background:#affad1">(4,70; 6,26) e não rejeitar H₀.</mark>
> > (D) (5,17; 5,79) e rejeitar H₀.
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">(3,91; 7,05) e rejeitar H₀.</mark>
> >
> > **Marquei:** 🟥 E · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > O intervalo é ==média ± z · σ/√n==. A variância é 4, então o desvio padrão é <span class="g-num">2</span>. Erro padrão = 2/5 = 0,4; margem = 1,96 × 0,4 = 0,784; intervalo (4,70; 6,26). O 6 está ==dentro== do intervalo, logo não se rejeita H₀. A letra E usa a variância 4 no lugar do desvio 2 e ainda rejeita um valor que está dentro do próprio intervalo.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > O enunciado dá a variância, e a fórmula pede o desvio padrão.
> >
> > > [!tip] 💡 Macete
> > > Média, mais ou menos, Zé Sigma na raiz: x̄ ± z·σ/√n.
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Intervalo de confiança: da amostra para a população]]
> > > **Fonte:** P1 - Estatística:1727-1745 e 1842; questão base 993785034:Q43 (FGV, Prefeitura de Vitória, 2024)

### 22/12

> [!calendar]- 📅 22/12/2026 (1 dúvida · clique para expandir)
> > [!question]- 22/12 10:08 · Estatística · Treino de intervalo de confiança × teste de hipótese pela /revisao (estilo FGV, item ilustrativo, sem lastro de prova) — p0 fora do intervalo rejeita H0; não existe decisão inconclusiva
> > Com uma amostra de 1.600 trabalhadores, obteve-se para a proporção populacional p o intervalo de 95% de confiança (0,18; 0,22). Deseja-se testar H0: p = p0 contra a alternativa bilateral, ao nível de significância de 5%. Avalie: I. Se p0 = 0,20, a hipótese nula deve ser rejeitada. II. Se p0 = 0,15, a hipótese nula não deve ser rejeitada. III. Se p0 = 0,23, a decisão fica inconclusiva. As afirmativas são, respectivamente:
> >
> > (A) V, V e F.
> > (B) V, F e F.
> > (C) <mark style="background:rgba(163, 67, 31, 0.2)">F, F e V.</mark>
> > (D) F, V e F.
> > (E) <mark style="background:#affad1">F, F e F.</mark>
> >
> > **Marquei:** 🟥 C · **Gabarito:** 🟩 E
> >
> > > [!success] ✅ Resposta — E
> > > O intervalo de 95% reúne os valores compatíveis com a amostra a <span class="g-num">5%</span>. p0 ==dentro== do intervalo: não se rejeita H0. p0 ==fora==: rejeita-se. **(C)** acerta I e II, mas trata 0,23 como inconclusivo; 0,23 está fora de (0,18; 0,22), então H0 é rejeitada.
> >
> > > [!example]- 🧩 Quadro
> > > | p0 | Posição | Decisão a 5% |
> > > | --- | --- | --- |
> > > | 0,20 | dentro | não rejeita |
> > > | 0,15 | fora | rejeita |
> > > | 0,23 | fora | rejeita |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > "Inconclusiva": o teste sempre termina em rejeitar ou não rejeitar.
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Dimensionamento da Amostra e ICs Complementares]]
> > > **Fonte:** `MATERIAS/P1 - Estatística.md:2197` e `:2203` · FGV 2023 RFB Auditor (Gerais) Q31

### 13/12

> [!calendar]- 📅 13/12/2026 (1 dúvida · clique para expandir)
> > [!question]- 13/12 18:02 · Estatística · Treino de probabilidade com combinação pela /simulado (estilo FGV, item ilustrativo, sem lastro de prova) — pelo menos 2 = exatamente 2 + exatamente 3
> > Uma equipe de fiscalização é formada por cinco auditores e três auditoras. Para uma diligência, serão sorteadas três pessoas dessa equipe. A probabilidade de o grupo sorteado ter **pelo menos duas auditoras** é igual a
> >
> > (A) 15/56
> > (B) 3/8
> > (C) 1/2
> > (D) <mark style="background:#affad1">2/7</mark>
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">5/14</mark>
> >
> > **Marquei:** 🟥 E · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > "Pelo menos duas" = ==exatamente 2 + exatamente 3==, cada caso contado por combinação. Total: C(8,3) = <span class="g-num">56</span>. Duas auditoras e um auditor: C(3,2)·C(5,1) = 3·5 = 15. Três auditoras: C(3,3) = 1. Favoráveis = 16 → 16/56 = **2/7**. **(A)** 15/56 esquece o caso das 3 auditoras.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > "Pelo menos" soma todos os casos a partir do mínimo; 15/56 é só o "exatamente 2".
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Cálculo de Probabilidades Usando Análise Combinatória]]
> > > **Fonte:** `MATERIAS/P1 - Estatística.md:1271` · TEC 108013227 Q10 (FCC Pref SP 2025, adaptada)

### 12/12

> [!calendar]- 📅 12/12/2026 (1 dúvida · clique para expandir)
> > [!question]- 12/12 11:19 · Estatística · Treino de potência do teste pela /revisao (estilo FGV, item ilustrativo, sem lastro de prova) — potência = 1-β, não β
> > Para testar se uma moeda é honesta (H0: p = 1/2 contra H1: p ≠ 1/2), um auditor a lança 3 vezes e rejeita H0 se saírem 3 caras ou 3 coroas. Se, na verdade, p = 2/3, a potência do teste é:
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">2/3</mark>
> > (B) 1/6
> > (C) 5/6
> > (D) <mark style="background:#affad1">1/3</mark>
> > (E) 2/5
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > A ==potência é a chance de rejeitar H0 quando ela é falsa==, ou seja, 1-β. Com p = 2/3, rejeita-se com 3 caras ou 3 coroas: (2/3)³ + (1/3)³ = 8/27 + 1/27 = <span class="g-num">1/3</span>. O 2/3 que você marcou é o β (não rejeitar H0 falsa), o complemento. Na prova original (FCC SEFAZ-GO 2026, Q16) a pergunta era o β e o gabarito era 2/3: aqui foi trocada para a potência.
> >
> > > [!example]- 🧩 Quadro
> > > | Decisão | H0 verdadeira | H0 falsa |
> > > | --- | --- | --- |
> > > | Rejeitar H0 | erro tipo I (α) | acerto: potência (1-β) |
> > > | Não rejeitar H0 | acerto | erro tipo II (β) |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Reincidente (11/12 e 12/12): a banca põe o β entre as alternativas para quem calcula a probabilidade de não rejeitar.
> >
> > > [!tip] 💡 Macete
> > > Potência = P(rejeitar | H0 falsa): calcule direto a região de rejeição com o p verdadeiro.
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Testes de Hipóteses]]
> > > **Fonte:** MATERIAS/P1 - Estatística.md:1496 e 1561 · FCC 2026 SEFAZ-GO Q16

### 11/12

> [!calendar]- 📅 11/12/2026 (1 dúvida · clique para expandir)
> > [!question]- 11/12 15:40 · ESTATÍSTICA · Treino de testes de hipóteses pela /revisao (estilo FGV, item ilustrativo, sem lastro de prova) — potência 1-β × confiança 1-α
> > Um auditor-fiscal testa H0: "o contribuinte está regular" contra H1: "o contribuinte sonega". A probabilidade de autuar um contribuinte que de fato sonega corresponde a:
> >
> > (A) <mark style="background:#affad1">a potência do teste, 1 − β.</mark>
> > (B) o nível de significância, α.
> > (C) β, a probabilidade do erro tipo II.
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">o nível de confiança, 1 − α.</mark>
> > (E) o p-valor do teste.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > Autuar = rejeitar H0. Rejeitar H0 quando ela é ==falsa== (o contribuinte sonega de verdade) é o acerto chamado <span class="g-cond">potência, 1 − β</span>. Já 1 − α é a probabilidade de ==não rejeitar H0 verdadeira==: deixar em paz quem está regular. A pergunta é sempre: H0 é verdadeira ou falsa no caso? Verdadeira → α / 1−α; falsa → β / 1−β.
> >
> > > [!example]- 🧩 Quadro
> > > | | H0 verdadeira (regular) | H0 falsa (sonegador) |
> > > | --- | --- | --- |
> > > | Autuar (rejeitar H0) | erro tipo I (α) | potência (1 − β) |
> > > | Não autuar | confiança (1 − α) | erro tipo II (β) |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > 1 − α e 1 − β são os dois acertos; o que muda é se H0 é verdadeira (regular) ou falsa (sonegador).
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Testes de Hipóteses]]
> > > **Fonte:** MATERIAS/P1 - Estatística.md:1496 e 1525

### 06/12

> [!calendar]- 📅 06/12/2026 (2 dúvidas · clique para expandir)
> > [!question]- 06/12 09:14 · Estatística · Treino de Aproximação da Binomial pela Poisson (média e variância) pela /revisao (estilo FGV, item ilustrativo, sem lastro de prova) — na Poisson, média e variância são ambas iguais a lambda (não 1/lambda)
> > Em uma malha fiscal, um lote independente de n = 400 declarações apresenta probabilidade constante p = 0,01 de conter certo erro raro de preenchimento. Para modelar a quantidade X de declarações com esse erro no lote, assinale a afirmativa correta.
> >
> > (A) <mark style="background:#affad1">A variável X segue distribuição Binomial e, por ser n grande e p pequeno, pode ser aproximada pela distribuição de Poisson com parâmetro λ = 4, cuja média e variância valem 4.</mark>
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">A variável X segue distribuição Binomial e, ao ser aproximada pela distribuição de Poisson com λ = 4, apresenta média igual a 4 e variância igual a 1/4.</mark>
> > (C) A variável X deve ser modelada obrigatoriamente pela distribuição Hipergeométrica, pois o lote de 400 declarações é finito, inviabilizando qualquer aproximação por Poisson.
> > (D) A variável X segue distribuição Geométrica com parâmetro p = 0,01, pois conta o número total de declarações com erro em um lote fixo.
> > (E) A variável X pode ser aproximada pela distribuição de Poisson com λ = 4, cujo desvio padrão é igual a 4 e cuja variância é igual a 16.
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > Na aproximação da Binomial pela ==Poisson== (n grande, p pequeno), o parâmetro é ==λ = n·p = 400 × 0,01 = 4==. Na distribuição de Poisson, ==média e variância são iguais a λ== (<span class="g-num">E(X) = V(X) = 4</span>), e o desvio padrão é √λ = 2. A (B) acertou a aproximação e a média, mas trocou a variância da Poisson (λ) por 1/λ — contaminação da distribuição Exponencial (cuja média é 1/λ e variância é 1/λ²).
> >
> > > [!example]- 🧩 Quadro
> > > | Distribuição | Média E(X) | Variância V(X) | Desvio padrão |
> > > | --- | --- | --- | --- |
> > > | **Poisson (λ)** | **λ** | **λ** | **√λ** |
> > > | **Exponencial (λ)** | 1/λ | 1/λ² | 1/λ |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Reincidência (12/11): dar à Poisson a fração 1/λ da distribuição Exponencial em vez de manter E(X) = V(X) = λ.
> >
> > > [!tip] 💡 Macete
> > > Poisson é gêmea: média = variância = λ (sem fração). Quem tem 1/λ é a Exponencial.
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Distribuições Discretas]]
> > > **Fonte:** MATERIAS/P1 - Estatística.md:1081, 1098, 1114-1119
>
> > [!question]- 06/12 09:37 · Estatística · Treino de Poisson (média, variância e desvio padrão) pela /revisao (estilo FGV, item ilustrativo, sem lastro de prova) — reincidência: na Poisson, E(X) = V(X) = λ e DP = √λ (1/λ é da Exponencial)
> > Sobre a aproximação da distribuição Binomial pela distribuição de Poisson e os parâmetros desta última, avalie como verdadeiras (V) ou falsas (F) as afirmativas a seguir:
> > ( ) Quando uma variável Binomial tem número de ensaios n muito grande e probabilidade de sucesso p muito pequena, pode ser aproximada pela distribuição de Poisson com parâmetro λ = n·p.
> > ( ) Na distribuição de Poisson com parâmetro λ, a esperança matemática é igual a λ, mas a variância é igual a 1/λ.
> > ( ) O desvio padrão de uma variável com distribuição de Poisson de parâmetro λ é igual a √λ.
> > As afirmativas são, respectivamente,
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">V – V – F.</mark>
> > (B) F – V – F.
> > (C) V – V – V.
> > (D) F – F – V.
> > (E) <mark style="background:#affad1">V – F – V.</mark>
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 E
> >
> > > [!success] ✅ Resposta — E
> > > Na distribuição de ==Poisson==, a média e a variância são **sempre iguais ao mesmo parâmetro λ**: <span class="g-num">E(X) = V(X) = λ</span>. Como o desvio padrão é a raiz quadrada da variância, <span class="g-num">DP = √λ</span> (logo a 2ª afirmativa é F e a 3ª é V). A (A) inverteu exatamente essas duas afirmativas, trazendo a fração 1/λ da distribuição Exponencial para dentro da Poisson.
> >
> > > [!example]- 🧩 Quadro
> > > | Distribuição | Média E(X) | Variância V(X) | Desvio padrão |
> > > | --- | --- | --- | --- |
> > > | **Poisson (λ)** | **λ** | **λ** | **√λ** |
> > > | **Exponencial (λ)** | 1/λ | 1/λ² | 1/λ |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Reincidência dupla hoje (R2 e R3, além de 12/11): atribuir 1/λ à variância da Poisson e negar DP = √λ.
> >
> > > [!tip] 💡 Macete
> > > Poisson: tudo é λ (E = λ, V = λ, DP = √λ). Fração 1/λ só aparece na Exponencial.
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Distribuições Discretas]]
> > > **Fonte:** MATERIAS/P1 - Estatística.md:1081, 1098, 1114-1119

### 03/12

> [!calendar]- 📅 03/12/2026 (4 dúvidas · clique para expandir)
> > [!question]- 03/12 15:58 · Estatística · Treino de Probabilidade da União pela /slot S4 (estilo FCC, item ilustrativo, sem lastro de prova) — eventos mutuamente excludentes com P>0 nunca são independentes
> > Dois eventos A e B de um mesmo espaço amostral têm probabilidades estritamente positivas (P(A) > 0 e P(B) > 0). Sobre independência e exclusão mútua, assinale a alternativa incorreta.
> >
> > (A) Se A e B são mutuamente excludentes, então P(A ∩ B) = 0 e P(A ∪ B) = P(A) + P(B).
> > (B) Se A e B são independentes, então P(A ∩ B) = P(A)·P(B) e P(B | A) = P(B).
> > (C) <mark style="background:#affad1">Se A e B são mutuamente excludentes, eles podem ser simultaneamente independentes desde que P(A) + P(B) <= 1.</mark>
> > (D) Se A e B são independentes, então seus complementares A^c e B^c também são eventos independentes.
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">Se A e B são mutuamente excludentes, então P(B | A) = 0, o que os torna dependentes.</mark>
> >
> > **Marquei:** 🟥 E · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > Com P(A) > 0 e P(B) > 0, eventos ==mutuamente excludentes nunca são independentes== (e vice-versa): se são excludentes, P(A ∩ B) = 0, enquanto a independência exigiria P(A ∩ B) = P(A)·P(B) > 0 — contradição. A alternativa (E) está correta porque, se A ocorre, B não pode ocorrer: <span class="g-cond">P(B | A) = 0 ≠ P(B)</span>, o que prova dependência forte. A incorreta é (C), pois P(A) + P(B) <= 1 não torna possível conciliar P(A ∩ B) = 0 com P(A)·P(B) > 0.
> >
> > > [!example]- 🧩 Quadro
> > > | Propriedade | Independentes | Mutuamente excludentes (P > 0) |
> > > |---|---|---|
> > > | Interseção | P(A ∩ B) = P(A)·P(B) > 0 | P(A ∩ B) = 0 |
> > > | Condicional | P(B \| A) = P(B) | P(B \| A) = 0 (fortemente dependentes) |
> > > | União | P(A) + P(B) − P(A)·P(B) | P(A) + P(B) |
> > > | Podem ser ambos? | Nunca (com P > 0) | Nunca (com P > 0) |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Achar que mutuamente excludentes são 'independentes' por não terem interseção — é o oposto: se um ocorre, o outro zera (P(B|A)=0), logo são fortemente dependentes. Reincidente (errou em 13/10).
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Probabilidade da União]]
> > > **Fonte:** MATERIAS/P1 - Estatística.md:856-857, 891-899
>
> > [!question]- 03/12 21:57 · Estatística · Treino de Distribuições Contínuas pela /slot S4 (estilo FCC, item ilustrativo, sem lastro de prova) — regra empírica da normal (μ±2σ é 95%, não 68%) e aproximação Binomial→Poisson
> > Em um sistema de monitoramento fiscal, 2% das declarações apresentam erros graves, e os valores de ICMS por operação seguem distribuição normal com média de R$ 80.000 e desvio padrão de R$ 10.000. Ao configurar os alertas, é correto afirmar que
> >
> > (A) notas acima de R$ 110.000 excedem três desvios padrão acima da média, o que atinge cerca de 5% da população total na normal.
> > (B) a distribuição Exponencial prevê o valor total de ICMS mensal, pois a soma de variáveis independentes converge para decaimento constante.
> > (C) <mark style="background:#affad1">o número de erros graves em lotes de 500 declarações segue Binomial (n = 500, p = 0,02), podendo ser aproximado por Poisson com λ = n·p = 10.</mark>
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">o intervalo entre R$ 60.000 e R$ 100.000 cobre, pela regra empírica da normal, aproximadamente 68% de todas as operações fiscais.</mark>
> > (E) a probabilidade de encontrar a primeira declaração irregular após a 10ª tentativa é calculada pela Binomial (n = 10, p = 0,02).
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > Pela ==regra empírica da normal==, <span class="g-num">68%</span> estão em μ ± 1σ (R$ 70.000 a R$ 90.000), <span class="g-num">95%</span> em μ ± 2σ (R$ 60.000 a R$ 100.000) e <span class="g-num">99,7%</span> em μ ± 3σ (R$ 50.000 a R$ 110.000). A alternativa (D) erra ao atribuir 68% ao intervalo de ±2σ. A correta é (C): com n = 500 grande e p = 0,02 pequeno, a Binomial aproxima-se por ==Poisson com λ = n·p = 10==.
> >
> > > [!example]- 🧩 Quadro
> > > | Intervalo | Desvios padrão | Regra empírica | Valores (μ=80k, σ=10k) |
> > > |---|---|---|---|
> > > | μ ± 1σ | 1σ | ≈ 68% | R$ 70.000 a R$ 90.000 |
> > > | μ ± 2σ | 2σ | ≈ 95% | R$ 60.000 a R$ 100.000 |
> > > | μ ± 3σ | 3σ | ≈ 99,7% | R$ 50.000 a R$ 110.000 |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Trocar 95% (μ±2σ) por 68% (μ±1σ) sem contar quantos desvios padrão cabem no intervalo. Reincidente (errou em 05/11).
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Distribuições Contínuas]]
> > > **Fonte:** MATERIAS/P1 - Estatística.md:1137-1141; 108833083:Q104 (FCC 2026 SEFAZ-MT)
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading, outro ângulo — FGV 2023 RFB (Gerais) Q30 (gab. C, oficial), distribuição da média e da variância amostral (normal) · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q30]]
>
> > [!question]- 03/12 21:57 · Estatística · Treino de Teorema da Probabilidade Total pela /slot S4 (estilo FCC, item ilustrativo, sem lastro de prova) — probabilidade total em árvore com quatro caminhos
> > Chove em 1/3 dos dias. Dado que chove, há trânsito pesado com probabilidade 1/2; dado que não chove, há trânsito pesado com probabilidade 1/4. A probabilidade de atraso é: 1/2 com chuva e trânsito pesado; 1/8 sem chuva e sem trânsito pesado; e 1/4 nas outras duas situações (chuva sem trânsito, ou sem chuva com trânsito). Em um dia qualquer, a probabilidade de atraso é
> >
> > (A) <mark style="background:#affad1">11/48</mark>
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">7/48</mark>
> > (C) 19/48
> > (D) 17/48
> > (E) 13/48
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > No ==Teorema da Probabilidade Total== em árvore, somam-se os quatro caminhos completos: chuva (1/3) dá (1/2·1/2 + 1/2·1/4) = 3/8, contribuindo com (1/3)·(3/8) = <span class="g-num">6/48</span>; sem chuva (2/3) dá (1/4·1/4 + 3/4·1/8) = 5/32, contribuindo com (2/3)·(5/32) = <span class="g-num">5/48</span>. Total = 6/48 + 5/48 = ==11/48== (A), não 7/48 (B).
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Esquecer um dos ramos intermediários ou errar o denominador comum (48) ao somar os quatro caminhos da árvore.
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Teorema da Probabilidade Total]]
> > > **Fonte:** Questoes/Provas/FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Básicos).md:281-299
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** ✅ Condiz — FGV 2023 RFB (Gerais) Q19 (gab. D, oficial), probabilidade total (tabela) · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q19]]; FGV 2023 RFB (Gerais) Q25 (gab. E, oficial), probabilidade total · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q25]], cobrou a mesma regra
> >
> > **Prova anterior (17/12 · 28 provas absorvidas):** ✅ Condiz — FGV 2023 RFB Analista (Gerais) Q29 (gab. B, oficial) cobrou a mesma regra (Teorema da Probabilidade Total ponderado por categoria) · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q29]]
>
> > [!question]- 03/12 21:57 · Estatística · Treino de Distribuições Contínuas pela /slot S4 (estilo FCC, item ilustrativo, sem lastro de prova) — diferença de normais independentes soma as variâncias (nunca subtrai)
> > Duas variáveis aleatórias independentes seguem distribuição Normal: X1 ~ N(μ1 = 50, σ1² = 9) e X2 ~ N(μ2 = 30, σ2² = 16). Definindo-se D = X1 - X2, é correto afirmar que D segue distribuição Normal com
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">média 20 e variância 7, pois a subtração das variáveis reduz a variância pela diferença |σ1² - σ2²|.</mark>
> > (B) média 20 e desvio padrão 7, pois somam-se os desvios padrão (σ1 + σ2 = 3 + 4).
> > (C) <mark style="background:#affad1">média 20 e desvio padrão 5, pois a diferença de normais independentes subtrai as médias e soma as variâncias.</mark>
> > (D) média 80 e variância 25, pois tanto as médias quanto as variâncias são somadas em combinações lineares.
> > (E) média 20 e desvio padrão 1, pois o desvio padrão resultante é |σ1 - σ2|.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > Na ==diferença de normais independentes== (D = X1 − X2), as médias se subtraem (μD = 50 − 30 = 20), mas as ==variâncias sempre se somam==: <span class="g-cond">Var(X1 − X2) = Var(X1) + Var(X2)</span> = 9 + 16 = 25, logo o desvio padrão é σD = √25 = 5 (C). A alternativa (A) cai na armadilha clássica de subtrair as variâncias (|9 − 16| = 7), pois Var(−X2) = (−1)²·Var(X2) = +Var(X2).
> >
> > > [!example]- 🧩 Quadro
> > > | Operação (X1, X2 indep.) | Média | Variância | Desvio padrão |
> > > |---|---|---|---|
> > > | X1 + X2 | μ1 + μ2 | σ1² + σ2² | √(σ1² + σ2²) |
> > > | X1 − X2 | μ1 − μ2 | σ1² + σ2² (SOMA!) | √(σ1² + σ2²) |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Subtrair as variâncias na diferença X1 − X2 — a incerteza sempre acumula porque (−1)² = +1. Reincidente (errou em 19/11, 22/11 e agora 03/12 — 3ª vez!).
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Distribuições Contínuas]]
> > > **Fonte:** MATERIAS/P1 - Estatística.md:1166-1169
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading, outro ângulo — FGV 2023 RFB (Gerais) Q30 (gab. C, oficial), distribuição da média e da variância amostral (normal) · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q30]]

### 26/11

> [!calendar]- 📅 26/11/2026 (1 dúvida · clique para expandir)
> > [!question]- 26/11 17:23 · Estatística · Treino de Distribuições Discretas pela /slot S4 (estilo FCC, item ilustrativo, sem lastro de prova) — binomial: o fracasso vai elevado a n − k
> > A probabilidade de uma declaração ter erro é 1/4. Examinando 4 declarações de forma independente, a probabilidade de exatamente 2 terem erro é
> >
> > (A) <mark style="background:#affad1">27/128</mark>
> > (B) 27/256
> > (C) 9/256
> > (D) 27/64
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">9/32</mark>
> >
> > **Marquei:** 🟥 E · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > Na binomial, cada caminho com k sucessos tem ==k sucessos e n − k fracassos==, e todos entram no produto. Aqui: C(4,2)·(1/4)²·(3/4)² = 6·(1/16)·(9/16) = 54/256 = 27/128. A marcada (9/32 = 6·1/16·3/4) elevou o fracasso a 1, em vez de <span class="g-num">n − k = 2</span>: só contou um dos dois fracassos.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > o distrator 9/32 é exatamente o resultado de esquecer um fracasso; 9/256 é esquecer o C(n,k).
> >
> > > [!tip] 💡 Macete
> > > confira: o expoente do p e o do q somam n (2 + 2 = 4).
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]]
> > > **Fonte:** MATERIAS/P1 - Estatística.md:1040
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** ✅ Condiz — FGV 2023 RFB (Gerais) Q29 (gab. D, oficial), binomial: mais de um sucesso · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q29]], cobrou a mesma regra — **SEFAZ-AM:** 🔶 Mesmo heading, outro ângulo — FGV 2022 SEFAZ-AM (Prova I) Q24 (gab. D, oficial), média de variável discreta · [[FGV 2022 - SEFAZ-AM - AFTE (Prova I)#Q24]]; FGV 2022 SEFAZ-AM (Prova I) Q25 (gab. A, oficial), variância de variável discreta · [[FGV 2022 - SEFAZ-AM - AFTE (Prova I)#Q25]]; FGV 2022 SEFAZ-AM (Prova I) Q28 (gab. A, oficial), poisson em intervalo de 2 minutos · [[FGV 2022 - SEFAZ-AM - AFTE (Prova I)#Q28]]

### 22/11

> [!calendar]- 📅 22/11/2026 (3 dúvidas · clique para expandir)
> > [!question]- 22/11 08:16 · Estatística · Treino de diferença de normais pela /slot S4 (estilo FCC, item ilustrativo, sem lastro de prova) — X − Y: subtrai médias, soma variâncias
> > X ~ N(50; 16) e Y ~ N(30; 9), independentes (o segundo parâmetro é a variância). A variável X − Y tem:
> >
> > (A) média 20 e variância 7
> > (B) média 80 e variância 25
> > (C) média 20 e desvio padrão 7
> > (D) <mark style="background:#affad1">média 20 e variância 25</mark>
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">média 80 e variância 7</mark>
> >
> > **Marquei:** 🟥 E · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > Na diferença de normais independentes, a ==média subtrai== (50 − 30 = <span class="g-num">20</span>) e a ==variância sempre soma== (16 + 9 = <span class="g-num">25</span>). **(E)** inverteu as duas operações: somou as médias e subtraiu as variâncias. A incerteza das duas variáveis se acumula, nunca se cancela. Reincidente (19/11).
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Subtrair variâncias porque a variável é uma diferença.
> >
> > > [!tip] 💡 Macete
> > > Média segue o sinal; variância só soma.
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Distribuições Contínuas]]
> > > **Fonte:** `MATERIAS/P1 - Estatística.md:1166` e `:1168`
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading, outro ângulo — FGV 2023 RFB (Gerais) Q30 (gab. C, oficial), distribuição da média e da variância amostral (normal) · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q30]]
>
> > [!question]- 22/11 11:58 · Estatística · Treino de evento complementar pela /slot S4 (estilo FCC, item ilustrativo, sem lastro de prova) — não ocorrem ambos é 1 − P(A∩B), não 1 − P(A∪B) (ilusão de saber, reincidente)
> > Sejam A e B eventos com P(A ∩ B) = 0,2. A probabilidade de A e B não ocorrerem ambos é:
> >
> > (A) 0,2
> > (B) <mark style="background:#affad1">0,8</mark>
> > (C) <mark style="background:rgba(163, 67, 31, 0.2)">1 − P(A ∪ B), qualquer que seja P(A ∪ B)</mark>
> > (D) P(A) + P(B)
> > (E) 0,04
> >
> > **Marquei:** 🟥 C · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > "Não ocorrem ambos" tira só o miolo: é o complementar da ==interseção==, 1 − P(A∩B) = 1 − 0,2 = <span class="g-num">0,8</span>. Inclui só A, só B e nenhum. A (C) é a fórmula de "nem A nem B" (complementar da ==união==), que exclui também só A e só B. Você trocou interseção por união, com certeza.
> >
> > > [!example]- 🧩 Quadro
> > > | Expressão | Complementar de | Fórmula |
> > > | --- | --- | --- |
> > > | não ocorrem ambos | interseção | 1 − P(A∩B) |
> > > | nem A nem B | união | 1 − P(A∪B) |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Reincidente (19/11 e 20/11) e agora com certeza: a palavra "ambos" puxa a união, mas o que se nega é o "e".
> >
> > > [!tip] 💡 Macete
> > > Negou o E (ambos) → 1 − interseção. Negou o OU (nem um nem outro) → 1 − união.
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Probabilidade do Evento Complementar]]
> > > **Fonte:** MATERIAS/P1 - Estatística.md:924-926 e lupa :931
> >
> > **Prova anterior (17/12 · 28 provas absorvidas):** ✅ Condiz — FGV 2023 RFB Analista (Gerais) Q27 (gab. D, oficial) cobrou a mesma regra: complementar da interseção `1 − P(A ∩ B)` ('não ocorrem ambos') · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q27]]
>
> > [!question]- 22/11 15:54 · Estatística · Treino de nem A nem B com independentes pela /slot S4 (estilo FCC, item ilustrativo, sem lastro de prova) — nem A nem B = produto dos complementares (0,42); 0,88 é não ocorrem ambos (troca do par, 2ª vez no dia)
> > A e B são independentes, com P(A) = 0,3 e P(B) = 0,4. A probabilidade de não ocorrer nem A nem B é:
> >
> > (A) 0,30
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">0,88</mark>
> > (C) 0,12
> > (D) <mark style="background:#affad1">0,42</mark>
> > (E) 0,58
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > "Nem A nem B" = nenhum dos dois = complementar da ==união==. Com independentes, é o ==produto dos complementares==: (1 − 0,3)(1 − 0,4) = 0,7 × 0,6 = <span class="g-num">0,42</span>. Os 0,88 que você marcou são 1 − P(A∩B) = 1 − 0,12, ou seja, "não ocorrem ambos", o par trocado de novo, agora no sentido oposto ao da P5. 0,30 é o atalho proibido 1 − P(A) − P(B); 0,58 é a própria união.
> >
> > > [!example]- 🧩 Quadro
> > > | Pergunta | Fórmula | Aqui |
> > > | --- | --- | --- |
> > > | nem A nem B (nenhum) | 1 − P(A∪B) = (1−P(A))(1−P(B)) | 0,42 |
> > > | não ocorrem ambos | 1 − P(A∩B) | 0,88 |
> > > | pelo menos um | P(A∪B) | 0,58 |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Segunda troca do par no mesmo dia (P5, questão 3, foi ao contrário). As duas frases negam coisas diferentes.
> >
> > > [!tip] 💡 Macete
> > > "Nem" = nenhum = fora dos dois círculos. "Não ambos" = fora só do miolo.
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Probabilidade do Evento Complementar]]
> > > **Fonte:** MATERIAS/P1 - Estatística.md:924 e lupa :930
> >
> > **Prova anterior (17/12 · 28 provas absorvidas):** 🔶 Mesmo tópico, outro ângulo — FGV 2023 RFB Analista (Gerais) Q27 (gab. D, oficial) usou os mesmos números (0,3 e 0,4 → 0,88) pedindo o outro lado do par (`1 − P(A∩B)`) · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q27]]

### 20/11

> [!calendar]- 📅 20/11/2026 (2 dúvidas · clique para expandir)
> > [!question]- 20/11 07:33 · Estatística · Treino de independência × exclusão pela /revisao S1 (estilo FCC, item ilustrativo, sem lastro de prova) — excludentes com P > 0 são dependentes
> > Um dado honesto é lançado uma vez. Sejam A = sai a face 1 e B = sai a face 2. É correto afirmar que A e B são:
> >
> > (A) <mark style="background:#affad1">mutuamente excludentes e dependentes, porque P(B | A) = 0 ≠ P(B).</mark>
> > (B) independentes, porque P(A ∩ B) = P(A) · P(B).
> > (C) <mark style="background:rgba(163, 67, 31, 0.2)">ao mesmo tempo mutuamente excludentes e independentes.</mark>
> > (D) independentes, porque a ocorrência de um não altera o lado do dado.
> > (E) compatíveis, com P(A ∪ B) = 1/36.
> >
> > **Marquei:** 🟥 C · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > Excludentes não acontecem juntos; independentes não se influenciam. Se A ocorreu, B ficou ==impossível==: P(B | A) = 0, enquanto P(B) = 1/6. Logo A **influencia** B: são ==dependentes==. Os dois rótulos só convivem se um dos eventos tiver probabilidade zero. Aqui P(A∩B) = 0 ≠ 1/6 · 1/6 = 1/36.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Reincidente: 'excludente' soa como 'não se misturam', e a cabeça traduz por 'independentes'. É o contrário.
> >
> > > [!tip] 💡 Macete
> > > Excludente = se um acontece, o outro morre: isso é a maior dependência possível.
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Eventos Independentes e Eventos Mutuamente Excludentes]]
> > > **Fonte:** MATERIAS/P1 - Estatística.md:831 e 834
>
> > [!question]- 20/11 07:42 · Estatística · Treino de leis de De Morgan pela /revisao S1 (estilo FCC, item ilustrativo, sem lastro de prova) — não ocorrem ambos é 1 − P(A∩B)
> > Sejam A e B eventos com P(A) = 0,5, P(B) = 0,4 e P(A ∩ B) = 0,2. A probabilidade de que A e B não ocorram ambos é:
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">0,3</mark>
> > (B) 0,7
> > (C) 0,2
> > (D) 0,5
> > (E) <mark style="background:#affad1">0,8</mark>
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 E
> >
> > > [!success] ✅ Resposta — E
> > > "Não ocorrem ambos" nega só o "os dois juntos": é o complementar da ==interseção==, 1 − P(A∩B) = 1 − 0,2 = 0,8. Já "nem A nem B" nega a ==união==: 1 − P(A∪B) = 1 − (0,5 + 0,4 − 0,2) = 1 − 0,7 = 0,3, que foi a A marcada.
> >
> > > [!example]- 🧩 Quadro
> > > | Frase | Evento | Conta |
> > > | --- | --- | --- |
> > > | não ocorrem ambos | (A∩B)ᶜ | 1 − P(A∩B) |
> > > | nem A nem B | (A∪B)ᶜ | 1 − P(A∪B) |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Reincidente: ontem trocou as mesmas duas frases.
> >
> > > [!tip] 💡 Macete
> > > 'Ambos' = interseção; 'nem…nem' = nenhum = fora da união.
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Probabilidade do Evento Complementar]]
> > > **Fonte:** MATERIAS/P1 - Estatística.md:857 a 862
> >
> > **Prova anterior (17/12 · 28 provas absorvidas):** ✅ Condiz — FGV 2023 RFB Analista (Gerais) Q27 (gab. D, oficial) cobrou a mesma regra: `1 − P(A ∩ B)` · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q27]]

### 19/11

> [!calendar]- 📅 19/11/2026 (7 dúvidas · clique para expandir)
> > [!question]- 19/11 16:11 · Estatística · Treino de axiomas de probabilidade pela /slot S4 (estilo FCC, item ilustrativo, sem lastro de prova) — P(A) = 0 não quer dizer evento impossível
> > Assinale a correta (axiomas de probabilidade).
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">Se P(A) = 0, então A é o evento impossível.</mark>
> > (B) P(A − B) = P(A) − P(B), para quaisquer eventos.
> > (C) <mark style="background:#affad1">Se A ⊆ B, então P(A) ≤ P(B).</mark>
> > (D) P(A ∪ B) = P(A) + P(B) vale para quaisquer eventos A e B.
> > (E) P(A) pode passar de 1 quando A é o evento certo.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > A ida vale e a volta não: ==evento impossível tem probabilidade 0, mas probabilidade 0 não prova que o evento é vazio== (numa variável contínua, um ponto exato tem probabilidade 0 e existe). A certa é a ==monotonicidade==: se A está contido em B, P(A) ≤ P(B). B erra porque P(A − B) = P(A) − P(A ∩ B).
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Inverter uma implicação verdadeira: ∅ ⇒ P = 0 vira P = 0 ⇒ ∅.
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Axiomas de Kolmogorov e Propriedades]]
> > > **Fonte:** P1 - Estatística:725 e :729 (lupa)
>
> > [!question]- 19/11 16:11 · Estatística · Treino de estatística × parâmetro pela /slot S4 (estilo FCC, item ilustrativo, sem lastro de prova) — medida da amostra é estatística
> > A média do valor de 200 notas fiscais sorteadas entre as emitidas no mês por um contribuinte é
> >
> > (A) <mark style="background:#affad1">uma estatística, porque descreve uma amostra.</mark>
> > (B) um parâmetro, porque descreve todas as notas do mês.
> > (C) um parâmetro, porque toda média é um parâmetro.
> > (D) uma estatística só se o sorteio usar reposição.
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">um parâmetro amostral.</mark>
> >
> > **Marquei:** 🟥 E · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > O nome vem de onde o número sai: ==medida calculada na amostra é estatística; medida da população é parâmetro==. As 200 notas sorteadas são amostra, então a média delas é estatística (média amostral). "Parâmetro amostral" mistura os dois conceitos e não existe.
> >
> > > [!example]- 🧩 Quadro
> > > | | Estatística | Parâmetro |
> > > | --- | --- | --- |
> > > | De onde sai | amostra | população |
> > > | Exemplos | média, variância, mediana amostrais | média, variância, mediana populacionais |
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Bloco A: Estatística Descritiva]]
> > > **Fonte:** P1 - Estatística:53-54
>
> > [!question]- 19/11 16:11 · Estatística · Treino de independentes × excludentes pela /slot S4 (estilo FCC, item ilustrativo, sem lastro de prova) — excludentes com probabilidade positiva são dependentes
> > A e B são mutuamente excludentes, com P(A) = 0,2 e P(B) = 0,5. Então
> >
> > (A) <mark style="background:#affad1">A e B são dependentes, pois P(B | A) = 0, diferente de P(B).</mark>
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">A e B são independentes, pois P(A ∩ B) = 0.</mark>
> > (C) P(A ∩ B) = 0,10.
> > (D) P(A ∪ B) = 0,60.
> > (E) A e B podem ser independentes, desde que P(A) + P(B) < 1.
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > Independência não é "não ter nada em comum": é ==um não mudar a chance do outro==. Se A e B são excludentes e A ocorre, B fica impossível: P(B dado A) = 0, longe de P(B) = 0,5. Por isso ==excludentes com P > 0 são dependentes==. Para serem independentes, P(A ∩ B) teria de ser 0,2 × 0,5 = 0,10, e é 0. A alternativa marcada confunde "interseção vazia" com independência.
> >
> > > [!example]- 🧩 Quadro
> > > | | Independentes | Excludentes |
> > > | --- | --- | --- |
> > > | P(A∩B) | P(A)·P(B) | 0 |
> > > | P(B dado A) | P(B) | 0 |
> > > | P(A∪B) | P(A)+P(B)−P(A)P(B) | P(A)+P(B) |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > "Não ocorrem juntos" soa como "não se influenciam", e é o contrário.
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Eventos Independentes e Eventos Mutuamente Excludentes]]
> > > **Fonte:** P1 - Estatística:831 e lupa logo abaixo
>
> > [!question]- 19/11 16:11 · Estatística · Treino de probabilidade por combinação pela /slot S4 (estilo FCC, item ilustrativo, sem lastro de prova) — favoráveis e possíveis contados do mesmo jeito
> > Uma urna tem 4 bolas brancas e 2 pretas, e retiram-se 2 bolas de uma só vez. A probabilidade de as duas serem brancas é dada por
> >
> > (A) <mark style="background:#affad1">C(4,2) / C(6,2)</mark>
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">A(4,2) / C(6,2)</mark>
> > (C) (4/6) × (4/6)
> > (D) C(4,2) / A(6,2)
> > (E) 4/6 + 3/5
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > Numerador e denominador têm de ser ==contados do mesmo jeito==. Tirar "de uma vez" não tem ordem, então os dois vão por ==combinação==: C(4,2) / C(6,2) = 6/15 = 2/5. A marcada põe arranjo (com ordem, 12) em cima e combinação (sem ordem, 15) embaixo: dá 12/15, mais que o dobro do certo. Conferência em cascata: 4/6 × 3/5 = 2/5.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Misturar arranjo e combinação na mesma fração.
> >
> > > [!tip] 💡 Macete
> > > Se usar arranjo, use arranjo nos dois: A(4,2)/A(6,2) = 12/30 = 2/5, mesmo resultado.
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Cálculo de Probabilidades Usando Análise Combinatória]]
> > > **Fonte:** P1 - Estatística:906
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** ✅ Condiz — FGV 2023 RFB (Gerais) Q28 (gab. B, oficial), probabilidade com combinação · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q28]], cobrou a mesma regra
>
> > [!question]- 19/11 16:11 · Estatística · Treino de diferença de normais pela /slot S4 (estilo FCC, item ilustrativo, sem lastro de prova) — na subtração as variâncias se somam
> > X₁ ~ N(10; 9) e X₂ ~ N(4; 16) são independentes, com a variância como segundo parâmetro. A diferença D = X₁ − X₂ segue
> >
> > (A) <mark style="background:#affad1">N(6; 25)</mark>
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">N(6; 7)</mark>
> > (C) N(14; 25)
> > (D) N(6; 1)
> > (E) N(14; 7)
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > A média segue o sinal (10 − 4 = 6), mas ==a variância nunca diminui ao somar incerteza==: Var(X₁ − X₂) = Var(X₁) + (−1)²·Var(X₂) = 9 + 16 = 25. A marcada subtraiu as variâncias (16 − 9 = 7). O (−1) da subtração sai ao quadrado, por isso ==soma as variâncias mesmo na subtração==.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Subtrair variâncias porque a operação é subtração.
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Distribuições Contínuas]]
> > > **Fonte:** P1 - Estatística:1071 (callout Normal: combinações lineares)
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading, outro ângulo — FGV 2023 RFB (Gerais) Q30 (gab. C, oficial), distribuição da média e da variância amostral (normal) · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q30]]
>
> > [!question]- 19/11 16:11 · Estatística · Treino de união de independentes e complementar pela /slot S4 (estilo FCC, item ilustrativo, sem lastro de prova) — P(nenhum) de independentes é o produto dos complementares (reincidência)
> > A e B são independentes, com P(A) = 0,4 e P(B) = 0,5. A probabilidade de nenhum dos dois ocorrer e a de pelo menos um ocorrer são, respectivamente,
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">0,10 e 0,90</mark>
> > (B) <mark style="background:#affad1">0,30 e 0,70</mark>
> > (C) 0,20 e 0,80
> > (D) 0,30 e 0,90
> > (E) 0 e 1
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > Fazer 1 − 0,4 − 0,5 só vale para ==excludentes==, porque esquece a interseção. Com independentes, ==nenhum = P(não A) × P(não B)== = 0,6 × 0,5 = 0,30; pelo menos um = 1 − 0,30 = 0,70. Conferência pela união: 0,4 + 0,5 − 0,2 = 0,7. A segunda parte (pelo menos um = 1 − nenhum) você aplicou certo; o erro foi a primeira conta.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Reincidência: o mesmo 1 − P(A) − P(B) de 13/10.
> >
> > > [!tip] 💡 Macete
> > > Independentes e "nenhum": multiplique os complementares. Nunca subtraia os dois de 1.
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Probabilidade da União]]
> > > **Fonte:** P1 - Estatística:797, :819 e :856
> >
> > **Prova anterior (17/12 · 28 provas absorvidas):** 🔶 Mesmo tópico, outro ângulo — FGV 2023 RFB Analista (Gerais) Q27 (gab. D, oficial) cobrou complementar de eventos independentes · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q27]]
>
> > [!question]- 19/11 16:11 · Estatística · Treino de complementar e De Morgan pela /slot S4 (estilo FCC, item ilustrativo, sem lastro de prova) — "não ocorrem ambos" é o complementar da interseção
> > Com P(A) = 0,40, P(B) = 0,35 e P(A ∩ B) = 0,15, a probabilidade de A e B não ocorrerem ambos é
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">0,40</mark>
> > (B) <mark style="background:#affad1">0,85</mark>
> > (C) 0,60
> > (D) 0,15
> > (E) 0,25
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > Duas frases parecidas, dois complementares diferentes: =="não ocorrem ambos" = 1 − P(A ∩ B)== = 0,85; =="nem A nem B" = 1 − P(A ∪ B)== = 1 − 0,60 = 0,40. Você respondeu "nem A nem B". "Não ambos" inclui A sozinho, B sozinho e nenhum; só exclui os dois juntos.
> >
> > > [!example]- 🧩 Quadro
> > > | Frase | Evento | Conta |
> > > | --- | --- | --- |
> > > | nem A nem B | (A ∪ B)ᶜ | 1 − P(A∪B) |
> > > | não ocorrem ambos | (A ∩ B)ᶜ | 1 − P(A∩B) |
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Probabilidade do Evento Complementar]]
> > > **Fonte:** P1 - Estatística:851-853
> >
> > **Prova anterior (17/12 · 28 provas absorvidas):** ✅ Condiz — FGV 2023 RFB Analista (Gerais) Q27 (gab. D, oficial) cobrou a mesma regra: `1 − P(A ∩ B)` · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q27]]

### 15/11

> [!calendar]- 📅 15/11/2026 (1 dúvida · clique para expandir)
> > [!question]- 15/11 10:04 · Estatística · Treino de testes de hipóteses pela /revisao simulado (estilo FCC, item ilustrativo, sem lastro de prova) — falso positivo é erro tipo I, de probabilidade α
> > Um teste concluiu que uma política reduziu a inadimplência, quando, na verdade, ela não teve efeito nenhum. Houve:
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">erro do tipo II, cuja probabilidade é β.</mark>
> > (B) <mark style="background:#affad1">erro do tipo I, cuja probabilidade é o nível de significância α.</mark>
> > (C) erro do tipo I, cuja probabilidade é a potência do teste, 1 − β.
> > (D) erro do tipo II, cuja probabilidade é 1 − α.
> > (E) nenhum erro, porque a hipótese nula foi rejeitada.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > H0 é "a política não tem efeito". Concluir que teve efeito é ==rejeitar H0 verdadeira==: erro tipo I, com probabilidade α. **(A)** é o caso oposto: não rejeitar H0 falsa (deixar de ver um efeito que existe).
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Reincidente: é o mesmo nó das P16–P17 (tipo I × tipo II).
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Testes de Hipóteses]]
> > > **Fonte:** `MATERIAS/P1 - Estatística.md:1311-1312`

### 14/11

> [!calendar]- 📅 14/11/2026 (1 dúvida · clique para expandir)
> > [!question]- 14/11 08:04 · Estatística · Treino de Distribuição de frequências pela /revisao S1 (estilo FCC, item ilustrativo, sem lastro de prova) — ogiva usa os limites das classes, não os pontos médios
> > Sobre a **ogiva** de uma distribuição de frequências em classes, é **correto** afirmar que ela
> >
> > (A) representa frequências simples e liga os pontos médios das classes.
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">representa frequências acumuladas e liga os pontos médios das classes, como o polígono de frequências.</mark>
> > (C) é o mesmo que o histograma, com retângulos justapostos.
> > (D) <mark style="background:#affad1">representa frequências acumuladas e usa os limites das classes no eixo horizontal, não os pontos médios.</mark>
> > (E) representa frequências relativas simples e usa os limites das classes.
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > A ==ogiva== é de frequência ==acumulada==, e o acumulado de uma classe só fica completo quando ela termina; por isso a ogiva é plotada nos ==limites das classes==. O ==ponto médio== é do **polígono de frequências** (simples). A B acertou a metade "acumulada" e trouxe do polígono o ponto médio.
> >
> > > [!example]- 🧩 Quadro
> > > | Gráfico | Frequência | Eixo horizontal |
> > > | --- | --- | --- |
> > > | Polígono de frequências | simples | pontos médios |
> > > | Ogiva | acumulada | limites das classes |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Uma metade certa (acumulada) e outra emprestada do polígono (ponto médio). Reincidência de 13/11.
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Distribuição de frequências]]
> > > **Fonte:** `MATERIAS/P1 - Estatística.md:148`.

### 13/11

> [!calendar]- 📅 13/11/2026 (1 dúvida · clique para expandir)
> > [!question]- 13/11 05:55 · Estatística · Treino de Distribuição de frequências pela /revisao S1 (estilo FCC, item ilustrativo, sem lastro de prova) — ogiva usa os limites das classes; o polígono, os pontos médios
> > Sobre a representação de uma distribuição de frequências, é **correto** afirmar:
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">A ogiva liga os pontos médios das classes, plotados contra as frequências acumuladas.</mark>
> > (B) <mark style="background:#affad1">O polígono de frequências liga os pontos médios das bases superiores dos retângulos do histograma e tem a mesma área do histograma.</mark>
> > (C) O gráfico de hastes é indicado para dados contínuos agrupados em classes.
> > (D) A ogiva representa as frequências simples de cada classe.
> > (E) O rol é o conjunto dos dados brutos na ordem original da coleta.
> >
> > **Marquei:** 🟥 A (chute) · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > Quem usa **pontos médios** é o ==polígono de frequências==, que liga o topo dos retângulos do histograma (com duas classes fictícias de frequência 0 nas pontas) e por isso tem a ==mesma área== do histograma. A ==ogiva== mostra a frequência **acumulada**, que só está completa no fim da classe, então é plotada nos ==limites das classes==, não nos pontos médios (A). Hastes servem para dado **discreto** não agrupado (C); a ogiva é acumulada, não simples (D); o rol é o conjunto **ordenado**, e dados brutos ficam na ordem da coleta (E).
> >
> > > [!example]- 🧩 Quadro
> > > | Gráfico | Frequência | Eixo horizontal |
> > > | --- | --- | --- |
> > > | Polígono de frequências | simples | **pontos médios** das classes (mesma área do histograma) |
> > > | Ogiva | **acumulada** | **limites** das classes |
> > > | Hastes ou bastões | simples | valores discretos, sem classes |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Passar para a ogiva o "ponto médio" do polígono. Acumulado se marca onde a classe termina.
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Distribuição de frequências]] — gráficos complementares nas linhas 145-148; rol na 84 ([[P1 - Estatística#Conceitos iniciais, variáveis e séries]]).
> > > **Fonte:** `MATERIAS/P1 - Estatística.md:145`–`:148` e `:84`; lastro da nota: Estratégia Concursos LDI Estatística, Aula 1, p. 187–188 e 242–249 (PDF não lido nesta sessão).

### 12/11

> [!calendar]- 📅 12/11/2026 (7 dúvidas · clique para expandir)
> > [!question]- 12/11 12:40 · Estatística · Treino de Testes de Hipóteses (estilo FCC, item ilustrativo, sem lastro de prova) — erro tipo I é rejeitar H0 verdadeira
> > Em um teste sobre o efeito de uma campanha de cobrança na inadimplência, cometer o **erro do tipo I** significa:
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">não rejeitar a hipótese nula quando ela é falsa, mantendo uma campanha que não funcionou.</mark>
> > (B) <mark style="background:#affad1">rejeitar a hipótese nula quando ela é verdadeira, concluindo que a campanha reduziu a inadimplência quando ela não produziu efeito algum.</mark>
> > (C) rejeitar a hipótese alternativa quando ela é verdadeira, mantendo a campanha sem efeito.
> > (D) fixar o nível de significância depois de observar os dados da amostra.
> > (E) calcular o p-valor com o sinal da estatística de teste invertido.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > O erro tipo I é o **falso positivo**: rejeitar H0 (afirmar que o efeito existe) quando ela é ==verdadeira==. A tabela dos dois erros cruza a **decisão** com o **estado real do mundo**, não com o que se gostaria que fosse: rejeitar H0 verdadeira é tipo I (α); não rejeitar H0 falsa é tipo II (β). A (A) descreve exatamente o tipo II — é o erro do outro lado da tabela.
> >
> > > [!example]- 🧩 Quadro de confronto
> > > | | H0 verdadeira | H0 falsa |
> > > | --- | --- | --- |
> > > | **Rejeitar H0** | <mark style="background:#fff88f">Erro Tipo I (α)</mark> | decisão correta = potência (1 − β) |
> > > | **Não rejeitar H0** | decisão correta | Erro Tipo II (β) |
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Testes de Hipóteses]] — tabela dos dois erros na linha 620; α e β na 628-629.
> > > **Fonte:** `MATERIAS/P1 - Estatística.md:620`; PDF-fonte não localizado, baseado só na nota.
>
> > [!question]- 12/11 12:45 · Estatística · Treino de Testes de Hipóteses (estilo FCC, item ilustrativo, sem lastro de prova) — potência do teste é 1 − β
> > Um teste de hipóteses tem potência igual a 0,80. Isso significa que:
> >
> > (A) <mark style="background:#affad1">há 80% de probabilidade de rejeitar a hipótese nula quando ela é de fato falsa.</mark>
> > (B) há 80% de probabilidade de rejeitar a hipótese nula quando ela é verdadeira.
> > (C) há 80% de probabilidade de não rejeitar a hipótese nula quando ela é verdadeira.
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">o p-valor do teste é 0,20.</mark>
> > (E) o nível de significância adotado é de 20%.
> >
> > **Marquei:** 🟥 D (chute) · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > A potência é a chance de o teste **acertar quando deve acusar**: rejeitar H0 quando ela é de fato ==falsa==, e vale ==1 − β==. Com potência 0,80, β = 0,20 — mas β é o erro do **outro** lado (não rejeitar H0 falsa). O p-valor da (D) não é uma probabilidade de erro prefixada: ele se calcula com os dados de uma amostra concreta, e a (E) troca potência por nível de significância (α), que é fixado antes de olhar a amostra.
> >
> > > [!example]- 🧩 Quadro de confronto
> > > | Grandeza | O que mede | Valor no item |
> > > | --- | --- | --- |
> > > | α | P(rejeitar H0 verdadeira) — fixado antes | não é 0,20 |
> > > | β | P(não rejeitar H0 falsa) | 0,20 |
> > > | potência | P(rejeitar H0 falsa) = 1 − β | <mark style="background:#fff88f">0,80</mark> |
> > > | p-valor | P(resultado tão extremo quanto o observado, sob H0) | calculado com a amostra, não prefixado |
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Testes de Hipóteses]] — β e potência na linha 629.
> > > **Fonte:** `MATERIAS/P1 - Estatística.md:629`; PDF-fonte não localizado, baseado só na nota.
>
> > [!question]- 12/11 13:05 · Estatística · Treino de Testes de Hipóteses (estilo FCC, item ilustrativo, sem lastro de prova) — não rejeitar H0 falsa é erro tipo II (2ª vez no dia)
> > Um auditor testa se o tempo médio de resposta de um sistema é igual a 2 segundos. Os dados **não permitem rejeitar** H0, e ele conclui que o sistema está dentro do padrão — mas, na verdade, o tempo médio é **maior** que 2 segundos. Nessa situação, ele cometeu:
> >
> > (A) erro do tipo I, porque deixou de rejeitar uma hipótese que era verdadeira.
> > (B) <mark style="background:#affad1">erro do tipo II, porque não rejeitou uma hipótese nula que era falsa.</mark>
> > (C) <mark style="background:rgba(163, 67, 31, 0.2)">erro do tipo I, porque a hipótese nula era falsa e ele deveria tê-la rejeitado.</mark>
> > (D) erro do tipo II, porque rejeitou a hipótese nula sendo ela verdadeira.
> > (E) nenhum erro, porque "não rejeitar H0" e "aceitar H0" são a mesma coisa.
> >
> > **Marquei:** 🟥 C · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > O erro **não é nomeado pelo que "deveria ter sido feito"**, e sim pelo par (decisão tomada + estado real). Decisão: ==não rejeitar== H0. Estado real: H0 é ==falsa==. Esse cruzamento é o **erro tipo II (β)**. A letra C parece certa porque "a hipótese era falsa e ele deveria rejeitar" é verdade em conteúdo, mas o nome do erro continua sendo tipo II — renomear não muda o canto da tabela.
> >
> > > [!example]- 🧩 Quadro de confronto
> > > | O que aconteceu no caso | Nome | Probabilidade |
> > > | --- | --- | --- |
> > > | Rejeitar H0 e H0 verdadeira | Erro tipo I | α |
> > > | <mark style="background:#fff88f">Não rejeitar H0 e H0 falsa</mark> | Erro tipo II | β |
> > > | Rejeitar H0 e H0 falsa | acerto | potência (1 − β) |
> > > | Não rejeitar H0 e H0 verdadeira | acerto | 1 − α |
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Testes de Hipóteses]] — tabela dos dois erros (linha 621) e a lupa "um teste de hipóteses inteiro" (linha 658).
> > > **Fonte:** `MATERIAS/P1 - Estatística.md:621`; PDF-fonte não localizado, baseado só na nota.
>
> > [!question]- 12/11 13:20 · Estatística · Treino de Distribuições Discretas (estilo FCC, item ilustrativo, sem lastro de prova) — Poisson: média e variância iguais a λ
> > O número de chamadas por minuto recebidas em uma central segue distribuição de **Poisson** com λ = 5. A média e a variância desse número de chamadas são, respectivamente:
> >
> > (A) 5 e √5.
> > (B) <mark style="background:#affad1">5 e 5.</mark>
> > (C) 5 e 25.
> > (D) √5 e 5.
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">5 e 1/5.</mark>
> >
> > **Marquei:** 🟥 E (chute) · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > Na Poisson, ==média = variância = λ==. Com λ = 5, os dois valem 5. A (E) 5 e 1/5 mistura Poisson com a **exponencial**, onde a média é 1/λ e a variância é 1/λ²; a (C) 25 troca λ pela variância e a (A)/(D) usam a raiz no lugar do λ — √5 é o **desvio padrão** na Poisson, não a variância.
> >
> > > [!example]- 🧩 Quadro de confronto
> > > | Distribuição | E(X) | V(X) |
> > > | --- | --- | --- |
> > > | Poisson(λ) | <mark style="background:#fff88f">λ</mark> | <mark style="background:#fff88f">λ</mark> |
> > > | Exponencial(λ) | 1/λ | 1/λ² |
> > > | Binomial(n,p) | n·p | n·p·q |
> > > | Geométrica(p) | 1/p | q/p² |
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Distribuições Discretas]] — tabela das distribuições (linha 477) e a lupa "o erro clássico" (linha 510).
> > > **Fonte:** `MATERIAS/P1 - Estatística.md:477` e `:510`; PDF-fonte não localizado, baseado só na nota.
>
> > [!question]- 12/11 13:30 · Estatística · Treino de Distribuições Discretas (estilo FCC, item ilustrativo, sem lastro de prova) — sem reposição de população finita é hipergeométrica
> > Um lote tem 50 peças, das quais 10 são defeituosas. Retiram-se **5 peças sem reposição** e conta-se o número de defeituosas na amostra. A distribuição dessa contagem é:
> >
> > (A) binomial, porque cada peça é sucesso ou fracasso.
> > (B) <mark style="background:#affad1">hipergeométrica, porque a retirada é sem reposição e a população é finita.</mark>
> > (C) de Poisson, porque defeito é um evento raro.
> > (D) geométrica, porque interessa o número de retiradas até o primeiro defeito.
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">binomial com n = 50 e p = 0,2, porque o lote tem 50 peças.</mark>
> >
> > **Marquei:** 🟥 E (chute) · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > A pergunta que decide é a ==reposição==: com reposição (ou população infinita) → **binomial**; **sem reposição** de população finita → ==hipergeométrica==. Aqui o lote é finito (50) e a retirada não repõe, então a probabilidade de defeito muda a cada peça retirada. A (E) é a armadilha do tamanho: n = 50 é o **tamanho da população (N)**, não o número de ensaios (n = 5).
> >
> > > [!example]- 🧩 Quadro de confronto
> > > | Retirada | Distribuição | Parâmetros |
> > > | --- | --- | --- |
> > > | Com reposição / população infinita | binomial | n (ensaios), p |
> > > | <mark style="background:#fff88f">Sem reposição, população finita</mark> | hipergeométrica | N, S (sucessos), n |
> > > | Taxa por intervalo, sem n | Poisson | λ |
> > > | Até o 1º sucesso | geométrica | p |
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Distribuições Discretas]] — tabela das distribuições (linha 476) e a lupa "o erro clássico" (linha 510).
> > > **Fonte:** `MATERIAS/P1 - Estatística.md:476` e `:510`; PDF-fonte não localizado, baseado só na nota.
>
> > [!question]- 12/11 13:32 · Estatística · Treino de Distribuições Discretas (estilo FCC, item ilustrativo, sem lastro de prova) — n grande e p pequeno: binomial aproximada por Poisson
> > Uma empresa registra 400 pedidos, e cada pedido tem 1% de chance de erro, de forma independente. Para calcular a probabilidade de **exatamente 4** pedidos com erro, o caminho mais adequado é:
> >
> > (A) <mark style="background:#affad1">Poisson com λ = 4, que aproxima bem uma binomial de n grande e p pequeno.</mark>
> > (B) hipergeométrica, porque os 400 pedidos formam uma população finita.
> > (C) <mark style="background:rgba(163, 67, 31, 0.2)">geométrica, porque bastam os pedidos até o 4º erro.</mark>
> > (D) binomial com p = 4, já que a média de erros é 4.
> > (E) uniforme discreta, porque todos os números de 0 a 4 são igualmente prováveis.
> >
> > **Marquei:** 🟥 C (chute) · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > Quando n é ==muito grande== e p é ==muito pequeno== com ==n·p = λ== constante, a binomial se aproxima da **Poisson**: aqui λ = 400 × 0,01 = 4. A (C) troca "até o 1º sucesso" (geométrica) por "exatamente 4 erros no total" (contagem num intervalo/população fixa) — e a (D) usa a média como se fosse probabilidade.
> >
> > > [!example]- 🧩 Quadro de confronto
> > > | O que o enunciado pede | Distribuição |
> > > | --- | --- |
> > > | Exatamente k eventos, n grande e p pequeno | <mark style="background:#fff88f">Poisson com λ = n·p</mark> |
> > > | Quantos ensaios até o 1º sucesso | geométrica |
> > > | Contagem com n fixo e p constante, sem reposição | hipergeométrica |
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Distribuições Discretas]] — "Poisson como limite da Binomial" na linha 494.
> > > **Fonte:** `MATERIAS/P1 - Estatística.md:494`; PDF-fonte não localizado, baseado só na nota.
>
> > [!question]- 12/11 13:42 · Estatística · Treino de Distribuições Discretas (estilo FCC, item ilustrativo, sem lastro de prova) — valores equiprováveis é uniforme discreta
> > Uma urna tem bolas numeradas de 1 a 8, e sorteia-se uma única bola. Sendo X o número sorteado, a distribuição de X é:
> >
> > (A) <mark style="background:#affad1">uniforme discreta.</mark>
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">binomial com n = 8.</mark>
> > (C) de Poisson com λ = 8.
> > (D) geométrica.
> > (E) hipergeométrica.
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > Quando **todos os valores de a a b são ==igualmente prováveis==**, a distribuição é a ==uniforme discreta== — um único sorteio, cada resultado com probabilidade 1/(b−a+1) = 1/8. A (B) é a armadilha: binomial exige **n tentativas independentes com sucesso/fracasso**, e aqui há **um** sorteio, não 8.
> >
> > > [!example]- 🧩 Quadro de confronto
> > > | Enunciado | Distribuição |
> > > | --- | --- |
> > > | Um sorteio, valores de a a b igualmente prováveis | <mark style="background:#fff88f">uniforme discreta</mark> |
> > > | n tentativas independentes, sucesso/fracasso | binomial |
> > > | Contagem por intervalo, sem n | Poisson |
> > > | Tentativas até o 1º sucesso | geométrica |
> > > | Amostra sem reposição de população finita | hipergeométrica |
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Distribuições Discretas]] — tabela das distribuições, linha da uniforme discreta (478).
> > > **Fonte:** `MATERIAS/P1 - Estatística.md:478`; PDF-fonte não localizado, baseado só na nota.

### 05/11

> [!calendar]- 📅 05/11/2026 (3 dúvidas · clique para expandir)
> > [!question]- 05/11 16:45 · Estatística · Treino de Distribuições Contínuas (estilo FCC, item ilustrativo, sem lastro de prova) — regra empírica 68-95-99,7: quantos desvios cabem no intervalo
> > X segue distribuição normal com média 60 e desvio padrão 5. Pela regra empírica, a porcentagem **aproximada** de valores de X entre 50 e 70 é
> >
> > (A) 68%
> > <mark style="background:#affad1">(B) 95%</mark>
> > <mark style="background:rgba(163, 67, 31, 0.2)">(C) 99,7%</mark>
> > (D) 50%
> > (E) 34%
> >
> > **Marquei:** 🟥 C (chute) · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B (95%)
> > > A regra empírica dispensa a tabela do Z: basta contar **quantos desvios padrão** o intervalo tem de cada lado da média. 50 = 60 − 10 e 70 = 60 + 10; com σ = 5, 10 = **2σ**. O intervalo é μ ± 2σ → <mark style="background:#fff88f">95%</mark>. 99,7% seria μ ± 3σ (de 45 a 75); 68% seria μ ± 1σ (de 55 a 65).
> >
> > > [!example]- 🧩 Quadro de confronto
> > > | Intervalo | Com μ = 60 e σ = 5 | % aproximada |
> > > | --- | --- | --- |
> > > | μ ± 1σ | 55 a 65 | 68% |
> > > | μ ± 2σ | 50 a 70 | <mark style="background:#fff88f">95%</mark> |
> > > | μ ± 3σ | 45 a 75 | 99,7% |
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Distribuições Contínuas]] — regra empírica na linha 534.
> > > **Fonte:** `MATERIAS/P1 - Estatística.md:534`; PDF-fonte não localizado, baseado só na nota.
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading, outro ângulo — FGV 2023 RFB (Gerais) Q30 (gab. C, oficial), distribuição da média e da variância amostral (normal) · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q30]]
>
> > [!question]- 05/11 16:30 · Estatística · Treino de Distribuições Contínuas (estilo FCC, item ilustrativo, sem lastro de prova) — padronização da normal: Z usa o desvio padrão
> > X segue distribuição normal com média 50 e **variância** 16. O valor padronizado (Z) correspondente a x = 58 é
> >
> > (A) 0,5
> > <mark style="background:#affad1">(B) 2,0</mark>
> > (C) 8,0
> > (D) 4,0
> > (E) 1,0
> >
> > **Marquei:** 🟥 — (chute, esqueci a fórmula) · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B (2,0)
> > > Z mede **quantos desvios padrão** o valor está acima (ou abaixo) da média: Z = (X − μ) / σ. A questão deu a **variância** (σ² = 16), então primeiro se tira a raiz: σ = 4. Distância até a média: 58 − 50 = 8. Z = 8 / 4 = <mark style="background:#fff88f">2,0</mark>. A (A) 0,5 divide pela variância (8/16); a (C) 8,0 esquece de dividir; a (D) 4,0 é o próprio σ.
> >
> > > [!example]- 🧩 Quadro de confronto
> > > | Conta | Resultado | O que errou |
> > > | --- | --- | --- |
> > > | (58 − 50) / 4 | <mark style="background:#fff88f">2,0</mark> | certo: divide pelo desvio padrão |
> > > | (58 − 50) / 16 | 0,5 | dividiu pela variância |
> > > | 58 − 50 | 8,0 | não dividiu |
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Distribuições Contínuas]] — padronização na linha 532 e a lupa "o erro clássico: usar variância no lugar de desvio padrão".
> > > **Fonte:** `MATERIAS/P1 - Estatística.md:532`; PDF-fonte não localizado, baseado só na nota.
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading, outro ângulo — FGV 2023 RFB (Gerais) Q30 (gab. C, oficial), distribuição da média e da variância amostral (normal) · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q30]]
>
> > [!question]- 05/11 16:07 · Estatística · Treino de Probabilidade (estilo FCC, item ilustrativo, sem lastro de prova) — probabilidade por combinação sem reposição
> > Uma urna tem 4 bolas brancas e 2 pretas. Retiram-se 2 bolas de uma vez, ao acaso. A probabilidade de as duas serem brancas é
> >
> > (A) 4/9
> > <mark style="background:#affad1">(B) 2/5</mark>
> > <mark style="background:rgba(163, 67, 31, 0.2)">(C) 1/3</mark>
> > (D) 2/3
> > (E) 8/15
> >
> > **Marquei:** 🟥 C · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B (2/5)
> > > Probabilidade = casos favoráveis / casos possíveis, e os **dois** lados se contam por combinação, porque retirar "de uma vez" não tem ordem. Favoráveis: escolher 2 das 4 brancas, C(4,2) = 6. Possíveis: escolher 2 das 6 bolas, C(6,2) = 15. P = 6/15 = <mark style="background:#fff88f">2/5</mark>. Conferindo em cascata: 4/6 × 3/5 = 12/30 = 2/5. A (A) 4/9 é (4/6)², que seria **com reposição**; a (C) 1/3 não sai de nenhuma das duas contas corretas (provável troca no denominador ou contar só um dos lados por combinação).
> >
> > > [!example]- 🧩 Quadro de confronto
> > > | Situação | Conta | Resultado |
> > > | --- | --- | --- |
> > > | 2 de uma vez (sem reposição) | C(4,2)/C(6,2) ou 4/6 × 3/5 | <mark style="background:#fff88f">2/5</mark> |
> > > | Com reposição | 4/6 × 4/6 | 4/9 |
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Cálculo de Probabilidades Usando Análise Combinatória]] — a nota traz a regra e o exemplo da urna 2 vermelhas e 3 pretas (C(3,2)/C(5,2) = 3/10).
> > > **Fonte:** `MATERIAS/P1 - Estatística.md:450` e `:457`; PDF-fonte não localizado, baseado só na nota.
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** ✅ Condiz — FGV 2023 RFB (Gerais) Q28 (gab. B, oficial), probabilidade com combinação · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q28]], cobrou a mesma regra

### 13/10

> [!calendar]- 📅 13/10/2026 (3 dúvidas · clique para expandir)
> > [!question]- 13/10 · Estatística · Treino de Probabilidade (estilo IBAM, item ilustrativo, sem lastro de prova) — independentes × mutuamente excludentes: interseção e união
> > Os eventos A e B têm P(A) = 0,3 e P(B) = 0,5. Assinale a alternativa **correta**:
> >
> > (A) Se A e B são mutuamente excludentes, então P(A∪B) = 0,65.
> > <mark style="background:#affad1">(B) Se A e B são independentes, então P(A∪B) = 0,65.</mark>
> > (C) Se A e B são independentes, então P(A∪B) = 0,80.
> > <mark style="background:rgba(163, 67, 31, 0.2)">(D) Se A e B são mutuamente excludentes, então P(A∩B) = 0,15.</mark>
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > Independentes se **multiplicam**: P(A∩B) = 0,3 × 0,5 = 0,15, e P(A∪B) = 0,3 + 0,5 − 0,15 = <mark style="background:#fff88f">0,65</mark>. Mutuamente excludentes **não ocorrem juntos**: P(A∩B) = 0 e P(A∪B) = 0,3 + 0,5 = 0,80. A letra D usou o 0,15 (produto, que é de independentes) numa situação de excludentes; as letras A e C trocaram os dois valores de união.
> >
> > > [!example]- 🧩 Quadro de confronto
> > > | Relação | P(A∩B) | P(A∪B) com 0,3 e 0,5 |
> > > | --- | --- | --- |
> > > | Independentes | P(A)·P(B) = 0,15 | 0,3 + 0,5 − 0,15 = <mark style="background:#fff88f">0,65</mark> |
> > > | Mutuamente excludentes | 0 | 0,3 + 0,5 = <mark style="background:#fff88f">0,80</mark> |
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Probabilidade da União]] — a nota traz os dois casos (linhas 274-276). **Reincidência** do erro do lote 23: de novo trocou a regra de independentes pela de excludentes.
> > > **Fonte:** `MATERIAS/P1 - Estatística.md:274-276`; PDF-fonte não localizado, baseado só na nota.
>
> > [!question]- 13/10 · Estatística · Treino de Probabilidade (estilo IBAM, item ilustrativo, sem lastro de prova) — eventos independentes: probabilidade de não ocorrer nenhum
> > Os eventos A e B são **independentes**, com P(A) = 0,5 e P(B) = 0,4. A probabilidade de **não ocorrer nenhum dos dois** é:
> >
> > <mark style="background:rgba(163, 67, 31, 0.2)">(A) 0,10</mark>
> > (B) 0,20
> > <mark style="background:#affad1">(C) 0,30</mark>
> > (D) 0,50
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C (0,30)
> > > Independentes: "não A" e "não B" também são independentes, então P(nenhum) = (1 − 0,5) × (1 − 0,4) = 0,5 × 0,6 = <mark style="background:#fff88f">0,30</mark>. Conferindo pela união: P(A∪B) = 0,5 + 0,4 − 0,5×0,4 = 0,7, e 1 − 0,7 = 0,3. A letra A (0,10) sai de 1 − 0,5 − 0,4, que só vale para eventos **mutuamente excludentes** (sem interseção).
> >
> > > [!example]- 🧩 Quadro de confronto
> > > | Relação entre A e B | P(A∩B) | P(A∪B) | P(nenhum) |
> > > | --- | --- | --- | --- |
> > > | Independentes | P(A)·P(B) | P(A) + P(B) − P(A)·P(B) | (1−P(A))·(1−P(B)) |
> > > | Mutuamente excludentes | 0 | P(A) + P(B) | 1 − P(A) − P(B) |
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Probabilidade da União]] — a nota traz os dois casos particulares (linhas 274-276) e o atalho "complementar de A ou B é nem A nem B" (linha 288).
> > > **Fonte:** `MATERIAS/P1 - Estatística.md:274-288`; PDF-fonte não localizado, baseado só na nota.
> >
> > **Prova anterior (17/12 · 28 provas absorvidas):** 🔶 Mesmo tópico, outro ângulo — FGV 2023 RFB Analista (Gerais) Q27 (gab. D, oficial) cobrou eventos independentes com complementar · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q27]]
>
> > [!question]- 13/10 · Estatística · Treino de Medidas de Dispersão (estilo IBAM, item ilustrativo, sem lastro de prova) — coeficiente de variação quando se soma uma constante
> > Considere dois conjuntos de dados. O conjunto X tem média 40 e desvio-padrão 8. O conjunto Y tem média 200 e desvio-padrão 30. Analise as assertivas:
> >
> > I. Y tem maior desvio-padrão, logo apresenta maior dispersão relativa.
> > II. O coeficiente de variação de X é 20%.
> > III. X apresenta maior dispersão relativa que Y.
> > IV. Somando 10 a todos os valores de X, o coeficiente de variação de X continua 20%.
> >
> > <mark style="background:#affad1">(A) II e III, apenas.</mark>
> > (B) I e II, apenas.
> > <mark style="background:rgba(163, 67, 31, 0.2)">(C) II, III e IV, apenas.</mark>
> > (D) I, III e IV, apenas.
> >
> > **Marquei:** 🟥 C · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A (II e III)
> > > O CV é o desvio padrão dividido pela média: mede a dispersão **relativa**. Somar uma constante muda a média e não muda o desvio padrão, então o CV <mark style="background:#fff88f">muda</mark>: X + 10 tem média 50 e desvio padrão 8, CV = 16%, não 20%. CV de X = 8/40 = 20%; CV de Y = 30/200 = 15%; X é mais disperso em termos relativos, mesmo com desvio padrão menor.
> >
> > > [!example]- 🧩 Quadro de confronto
> > > | Operação em todos os valores | Variância / desvio padrão (absolutas) | CV (relativa) |
> > > | --- | --- | --- |
> > > | Soma ou subtrai k | não muda | <mark style="background:#fff88f">muda</mark> (a média muda) |
> > > | Multiplica por k | × k² / × \|k\| | <mark style="background:#fff88f">não muda</mark> (k cancela) |
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Medidas de Dispersão]] — reincidência: já trocou a regra das medidas absolutas pela das relativas.
> > > **Fonte:** `MATERIAS/P1 - Estatística.md:81-84` e `:121`; PDF-fonte (Estratégia, "Resumo das Medidas de Dispersão") não localizado, baseado só na nota.
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading, outro ângulo — FGV 2023 RFB (Gerais) Q27 (gab. C, oficial), desvio padrão: comparação sem conta · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q27]]

### 25/09

> [!calendar]- 📅 25/09/2026 (6 dúvidas · clique para expandir)
> > [!question]- 25/09 (mesma captura, sem hora registrada) · Estatística · VUNESP (Pref Campinas 2019, #1028374) — Desvio em relação à média: quadro de frequência
> > Considere a tabela-1 e o enunciado seguintes para responder a questão.
> >
> > A tabela-1 de distribuição de frequência mostra a organização e síntese de 18 dados xᵢ colhidos como amostra para um estudo estatístico, onde a coluna fᵢ é a que registra os valores das frequências, enquanto a coluna (xᵢ − x̄)² contém os valores dos quadrados dos desvios.
> >
> > Os valores substituídos pelas letras A, B e C na tabela são, respectivamente:
> >
> > <mark style="background:rgba(163, 67, 31, 0.2)">(A) 0, 16, 0.</mark>
> > (B) 4, 4, 4.
> > <mark style="background:#affad1">(C) 16, 0, 16.</mark>
> > (D) 0, 4, 0.
> > (E) 16, 4, 16.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C (16, 0, 16)
> > > Média: x̄ = (1·2 + 3·4 + 5·6 + 7·4 + 9·2) / 18 = 90/18 = <mark style="background:#fff88f">5</mark>. Desvio quadrático de cada linha: A = (1−5)² = 16, B = (5−5)² = 0, C = (9−5)² = 16.
> >
> > > [!example]- 🧩 Quadro — tabela reconstituída a partir do comentário
> > > A tabela-1 original é uma imagem e não veio em texto; estes valores foram reconstituídos a partir da conta do comentário.
> > >
> > > | xᵢ | fᵢ | (xᵢ−x̄)² |
> > > | --- | --- | --- |
> > > | 1 | 2 | **A = 16** |
> > > | 3 | 4 | 4 |
> > > | 5 | 6 | **B = 0** |
> > > | 7 | 4 | 4 |
> > > | 9 | 2 | **C = 16** |
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Bloco A: Estatística Descritiva|Bloco A]] — a propriedade da soma dos desvios² em relação à média já está no cofre; não achei trecho literal específico pra grifar (é um cálculo numérico da questão, não texto de lei/norma).
> > > **Fonte:** TEC (comentário da questão)
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading (Medidas de Dispersão), outro ângulo — a IBAM 2026 São Vicente Q15 (gab. C) cobrou o coeficiente de variação; este cobra o desvio em relação à média em quadro de frequência · [[IBAM 2026 - São Vicente - Auditor Fiscal Tributário#Q15]]
>
> > [!question]- 25/09 (mesma captura, sem hora registrada) · Estatística · VUNESP (Pref Peruíbe 2023, #2430569) — Desvio médio do último trimestre
> > A tabela a seguir mostra o comportamento sazonal da receita do Imposto Territorial Rural (ITR), em out/nov/dez de 20X1, 20X2 e 20X3. Em 20X3: outubro R$ 32.700,00 · novembro R$ 25.600,00 · dezembro R$ 22.500,00.
> >
> > O desvio-médio do último trimestre de 20X3 é de, aproximadamente:
> >
> > (A) 3.688,89.
> > <mark style="background:#affad1">(B) 3.844,44.</mark>
> > (C) 3.888,89.
> > <mark style="background:rgba(163, 67, 31, 0.2)">(D) 4.269,53.</mark>
> > (E) 4.392,67.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B (R$ 3.844,44)
> > > Média do trimestre: (32.700 + 25.600 + 22.500) / 3 = <mark style="background:#fff88f">26.933,33</mark>. Desvio médio = média dos módulos das diferenças de cada mês em relação a essa média: (|32.700−26.933,33| + |25.600−26.933,33| + |22.500−26.933,33|) / 3 = **3.844,44**.
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Bloco A: Estatística Descritiva|Bloco A]] — a fórmula do desvio absoluto médio (DAM) já está no cofre; não grifado (fórmula genérica, não os valores desta questão).
> > > **Fonte:** TEC (comentário da questão)
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading (Medidas de Dispersão), outro ângulo — a IBAM 2026 São Vicente Q15 (gab. C) cobrou o coeficiente de variação; este cobra o desvio médio · [[IBAM 2026 - São Vicente - Auditor Fiscal Tributário#Q15]]
>
> > [!question]- 25/09 (mesma captura, sem hora registrada) · Estatística · VUNESP (ARSESP 2025, #3768696) — Variância populacional por tabela de frequência
> > Uma pesquisa com 100 funcionários de uma empresa investigou o número de dias da semana trabalhados em regime de home office: 1 dia (5 funcionários), 2 dias (5), 3 dias (20), 4 dias (25), 5 dias (45).
> >
> > Com base nesses dados, o valor da variância populacional do número de dias da semana trabalhados em regime de home office é:
> >
> > (A) 1,1.
> > <mark style="background:#affad1">(B) 1,3.</mark>
> > (C) 1,2.
> > <mark style="background:rgba(163, 67, 31, 0.2)">(D) 1,4.</mark>
> > (E) 1,5.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B (1,3)
> > > Média: x̄ = (1·5 + 2·5 + 3·20 + 4·25 + 5·45) / 100 = 400/100 = 4. Variância populacional = <mark style="background:#fff88f">soma dos desvios² ponderada pelas frequências, dividida por N</mark> = (5·9 + 5·4 + 20·1 + 25·0 + 45·1) / 100 = 130/100 = **1,3**.
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Medidas de Dispersão|Medidas de Dispersão]] — fórmula σ² = Σ(xᵢ−x̄)²/N, já grifada (N em amarelo, linha do denominador populacional); já estava grifado.
> > > **Fonte:** TEC (comentário da questão)
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading (Medidas de Dispersão), outro ângulo — a IBAM 2026 São Vicente Q15 (gab. C) cobrou o coeficiente de variação; este cobra a variância populacional · [[IBAM 2026 - São Vicente - Auditor Fiscal Tributário#Q15]] · Também 🔶 Mesmo heading, outro ângulo — FGV 2023 RFB (Gerais) Q27 (gab. C, oficial), desvio padrão: comparação sem conta · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q27]]
>
> > [!question]- 25/09 (mesma captura, sem hora registrada) · Estatística · VUNESP (Pref Ilhabela 2020, #1620663) — Coeficiente de Variação: o que ele indica
> > O Coeficiente de variação (CV) indica:
> >
> > <mark style="background:#affad1">(A) uma medida de dispersão relativa que é útil ao se comparar o risco de ativos com retornos distintos esperados.</mark>
> > <mark style="background:rgba(163, 67, 31, 0.2)">(B) o indicador estatístico mais comum do risco de um ativo que mostra a dispersão em torno do valor esperado.</mark>
> > (C) o indicador estatístico mais comum do risco de um ativo que sinaliza a dispersão em torno do retorno esperado.
> > (D) o retorno mais provável de um dado ativo.
> > (E) um modelo que relaciona probabilidades com os resultados associados.
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > CV = <mark style="background:#fff88f">desvio padrão / média</mark>, expresso em %. É a medida de dispersão **relativa**, usada para comparar a variabilidade de conjuntos com médias ou unidades diferentes (ex.: risco de ativos com retornos esperados distintos) — variância e desvio padrão sozinhos não servem para essa comparação.
> > >
> > > As opções B e C erram ao chamar o CV de "o indicador mais comum do risco" tout court, sem a ideia de comparação relativa; D e E descrevem outra coisa (retorno esperado e distribuição de probabilidade).
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Medidas de Dispersão|Medidas de Dispersão]] — definição do CV como medida de dispersão relativa já no cofre, com "relativa" em negrito; já estava com destaque, não precisei regrifar.
> > > **Fonte:** TEC (comentário da questão)
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** ✅ Condiz — a IBAM 2026 São Vicente Q15 (gab. C) cobrou o coeficiente de variação como medida de dispersão relativa (as duas equipes têm CV de 15%: mesma dispersão relativa) · [[IBAM 2026 - São Vicente - Auditor Fiscal Tributário#Q15]] · Também 🔶 Mesmo heading, outro ângulo — FGV 2023 RFB (Gerais) Q27 (gab. C, oficial), desvio padrão: comparação sem conta · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q27]]
>
> > [!question]- 25/09 (mesma captura, sem hora registrada) · Estatística · VUNESP (EsFCEx 2025, #3641655) — Propriedades das medidas de dispersão: grupo deslocado
> > Sejam os dados do grupo A = {2, 3, 4, 5, 6} e do grupo B = {5, 6, 7, 8, 9}. É correto afirmar que a variância:
> >
> > (A) amostral do grupo A é igual à variância amostral do grupo B, e o desvio padrão amostral do grupo A é menor do que o desvio padrão populacional do grupo B.
> > <mark style="background:#affad1">(B) amostral do grupo A é igual à variância amostral do grupo B, e o desvio padrão amostral do grupo A é maior do que o desvio padrão populacional do grupo B.</mark>
> > (C) populacional do grupo A é maior do que a variância amostral do grupo B, e o desvio padrão amostral do grupo A é igual ao desvio padrão amostral do grupo B.
> > (D) populacional do grupo A é menor do que a variância populacional do grupo B, e o desvio padrão amostral do grupo A é igual ao desvio padrão amostral do grupo B.
> > <mark style="background:rgba(163, 67, 31, 0.2)">(E) amostral do grupo A é igual à variância populacional do grupo B, e o desvio padrão amostral do grupo A é igual ao desvio padrão amostral do grupo B.</mark>
> >
> > **Marquei:** 🟥 E · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > B = A + 3 (grupo B é o A "deslocado" em 3 unidades). Somar uma constante a todos os elementos <mark style="background:#fff88f">não altera a variância nem o desvio padrão</mark>, logo var(B) = var(A) e os desvios padrão são iguais entre si. Além disso, o desvio padrão **amostral** é sempre **maior** que o **populacional** do mesmo conjunto (fator de correção n/(n−1) > 1) — por isso o desvio padrão amostral do grupo A é maior que o desvio padrão populacional do grupo B.
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Medidas de Dispersão|Medidas de Dispersão]] — as duas regras usadas ("somar constante não altera variância" e "variância/desvio padrão amostral ≥ populacional") já estão no cofre, ambas em negrito; não precisei regrifar.
> > > **Fonte:** TEC (comentário da questão)
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading (Medidas de Dispersão), outro ângulo — a IBAM 2026 São Vicente Q15 (gab. C) cobrou o coeficiente de variação; este cobra as propriedades da dispersão num grupo deslocado · [[IBAM 2026 - São Vicente - Auditor Fiscal Tributário#Q15]] · Também ✅ Condiz — FGV 2023 RFB (Gerais) Q27 (gab. C, oficial), desvio padrão: comparação sem conta · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q27]], cobrou a mesma regra
>
> > [!question]- 25/09 (mesma captura, sem hora registrada) · Estatística · VUNESP (TJ SP 2025, #3751628) — Propriedades das medidas de dispersão: transformação linear de série
> > Um algoritmo funciona para séries com média 75 e variância 180. Uma série de teste tem média 84 e variância 245. Para alterar linearmente a série e torná-la apta ao teste, é necessário que cada observação seja:
> >
> > (A) multiplicada por 13/14 e diminuída de 3.
> > <mark style="background:#affad1">(B) multiplicada por 6/7 e adicionada de 3.</mark>
> > (C) multiplicada por 6/7 e adicionada de 6.
> > (D) multiplicada por 13/14 e diminuída de 5.
> > <mark style="background:rgba(163, 67, 31, 0.2)">(E) multiplicada por 11/14 e adicionada de 9.</mark>
> >
> > **Marquei:** 🟥 E · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B (×6/7, +3)
> > > Transformação Y = aX + b, com X de média 84 e variância 245, buscando Var(Y) = 180 e E[Y] = 75. Pela propriedade da variância, <mark style="background:#fff88f">Var(aX+b) = a²·Var(X)</mark>: 180 = a²·245 → a² = 36/49 → a = 6/7. Pela propriedade da média, E[aX+b] = a·E[X] + b: 75 = 84·(6/7) + b = 72 + b → b = 3.
> >
> > > [!info] 🔗 Na matéria
> > > [[P1 - Estatística#Medidas de Dispersão|Medidas de Dispersão]] — a propriedade "multiplicar por k multiplica a variância por k²" já está no cofre, em negrito; não precisei regrifar.
> > > **Fonte:** TEC (comentário da questão)
> >
> > **Prova anterior (07/12 · 24 provas absorvidas):** 🔶 Mesmo heading (Medidas de Dispersão), outro ângulo — a IBAM 2026 São Vicente Q15 (gab. C) cobrou o coeficiente de variação; este cobra as propriedades da dispersão sob transformação linear · [[IBAM 2026 - São Vicente - Auditor Fiscal Tributário#Q15]] · Também ✅ Condiz — FGV 2023 RFB (Gerais) Q27 (gab. C, oficial), desvio padrão: comparação sem conta · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q27]], cobrou a mesma regra
