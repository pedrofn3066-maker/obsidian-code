---
materia: P1 - Estatística
tipo: gemini-resumos
tags:
---

# 🤖 Resumos Claude: [[P1 - Estatística]]

## 💭 Dúvidas respondidas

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
