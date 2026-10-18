---
tipo: revisao-vespera
concurso: ISS Santos (AFTM, edital nº 74/2026, IBAM)
materia: Raciocínio Lógico, Estatística e Matemática Financeira
gerado: 2026-10-14
temporario: true
---

# Revisão de véspera — Raciocínio Lógico, Estatística e Matemática Financeira

> [!info] Como ler esta nota
> Faltam **4 dia(s)** para a prova. Seu desempenho geral na matéria (Diario): **71% em 99 questões**. Os tópicos estão ordenados por prioridade (peso do bloco × foco × seu acerto × seus erros × provas IBAM). Em cada tópico: o conteúdo do cofre (com lupas e quadros), seus erros anteriores e as questões das provas, em callouts recolhidos. Para regerar: `python3 PY/revisao-vespera.py` (o que você escreve no fim da nota é preservado).

## Visão geral

| Faixa | Heading do cofre | Tópico do edital | Acerto | Aula | Erros | Provas IBAM |
| --- | --- | --- | --- | --- | --- | --- |
| 🔴 | Medidas de Dispersão | Estatística descritiva e probabilidade | 42% | 5/6 | 5 | 1 |
| 🔴 | Probabilidade | Estatística descritiva e probabilidade | 56% | 7/9 | 4 | 2 |
| 🟡 | Juros Simples e Compostos | Juros simples e compostos, amortização | — | — | 0 | 5 |
| ⚪ | Descontos Simples e Compostos (racional e comercial) | Juros simples e compostos, amortização | — | — | 0 | 2 |
| ⚪ | Sistema de Amortização Constante (SAC) | Juros simples e compostos, amortização | 100% | — | 0 | 2 |
| ⚪ | Porcentagem | Lógica proposicional e argumentação | — | — | 0 | 0 |
| ⚪ | Sistema de Amortização Francês (Price) | Juros simples e compostos, amortização | — | — | 0 | 0 |
| ⚪ | Juros Reais x Aparentes | Juros simples e compostos, amortização | — | — | 0 | 0 |
| ⚪ | Equivalência de Capitais | Juros simples e compostos, amortização | — | — | 0 | 0 |
| ⚪ | Taxas Efetivas, Nominais e Equivalentes | Juros simples e compostos, amortização | — | — | 0 | 0 |
| ⚪ | Sequência de Números, Figuras, Letras | Lógica proposicional e argumentação | 100% | — | 0 | 0 |

## 🔴 Prioridade alta (2)

### Medidas de Dispersão

*Tópico do edital:* Estatística descritiva e probabilidade

*bloco peso 1 · foco 1 · acerto 42% em 1 caderno(s) · 5 erro(s) · 1 prova(s) IBAM · aula 5/6 certas* · score 68 · [[P1 - Estatística#Medidas de Dispersão|abrir no cofre]]

> [!tip] Como o IBAM cobra
> coeficiente de variação, boxplot de Tukey, esperança de variável discreta, classificação de variáveis.

![[P1 - Estatística#Medidas de Dispersão]]

> [!abstract]- 🎓 Treino /aula neste tópico (5 de 6 certas)
> - ✅ somar constante e multiplicar por k: média muda, desvio padrão só pelo fator (2026-10-13)
> - ❌ coeficiente de variação: somar constante altera o CV, multiplicar não (2026-10-13)
> - ✅ variância populacional divide por N; amostral, por n−1 (2026-10-13)
> - ✅ coeficiente de variação: somar constante altera o CV, multiplicar não (2026-10-13)
> - ✅ somar constante e multiplicar por k: média muda, desvio padrão só pelo fator (2026-10-13)
> - ✅ CV compara dispersão de unidades ou médias diferentes; desvio padrão e variância não (2026-10-13)

> [!failure]- 🟥 Meus erros anteriores neste tópico (5)
> - **13/10** · Treino de Medidas de Dispersão (estilo IBAM, item ilustrativo, sem lastro de prova) — coeficiente de variação quando se soma uma constante. Marquei **C**, gabarito **A**. [[ERRO ESTATÍSTICA#13/10|entrada]]
>   - ✅ O CV é o desvio padrão dividido pela média: mede a dispersão relativa. Somar uma constante muda a média e não muda o desvio padrão, então o CV muda: X + 10 tem média 50 e desvio padrão 8, CV = 16%, não 20%. CV de X = 8/40 = 20%; CV de Y = 30/200 = 15%; X é mais disperso em termos relativos, mesmo com desvio padrão men…
> - **25/09** · VUNESP (ARSESP 2025, #3768696) — Variância populacional por tabela de frequência. Marquei **D**, gabarito **B**. [[ERRO ESTATÍSTICA#25/09|entrada]]
>   - ✅ Média: x̄ = (1·5 + 2·5 + 3·20 + 4·25 + 5·45) / 100 = 400/100 = 4. Variância populacional = soma dos desvios² ponderada pelas frequências, dividida por N = (5·9 + 5·4 + 20·1 + 25·0 + 45·1) / 100 = 130/100 = 1,3.
> - **25/09** · VUNESP (Pref Ilhabela 2020, #1620663) — Coeficiente de Variação: o que ele indica. Marquei **B**, gabarito **A**. [[ERRO ESTATÍSTICA#25/09|entrada]]
>   - ✅ CV = desvio padrão / média, expresso em %. É a medida de dispersão relativa, usada para comparar a variabilidade de conjuntos com médias ou unidades diferentes (ex.: risco de ativos com retornos esperados distintos) — variância e desvio padrão sozinhos não servem para essa comparação.
> - **25/09** · VUNESP (EsFCEx 2025, #3641655) — Propriedades das medidas de dispersão: grupo deslocado. Marquei **E**, gabarito **B**. [[ERRO ESTATÍSTICA#25/09|entrada]]
>   - ✅ B = A + 3 (grupo B é o A "deslocado" em 3 unidades). Somar uma constante a todos os elementos não altera a variância nem o desvio padrão, logo var(B) = var(A) e os desvios padrão são iguais entre si. Além disso, o desvio padrão amostral é sempre maior que o populacional do mesmo conjunto (fator de correção n/(n−1) > 1…
> - **25/09** · VUNESP (TJ SP 2025, #3751628) — Propriedades das medidas de dispersão: transformação linear de série. Marquei **E**, gabarito **B**. [[ERRO ESTATÍSTICA#25/09|entrada]]
>   - ✅ Transformação Y = aX + b, com X de média 84 e variância 245, buscando Var(Y) = 180 e E[Y] = 75. Pela propriedade da variância, Var(aX+b) = a²·Var(X): 180 = a²·245 → a² = 36/49 → a = 6/7. Pela propriedade da média, E[aX+b] = a·E[X] + b: 75 = 84·(6/7) + b = 72 + b → b = 3.

> [!example]- 📚 Provas anteriores que cobraram este tópico (1 prova(s), 1 questão(ões))
> - **IBAM 2026 - São Vicente - Auditor Fiscal Tributário** · Q15 · gab **C** — Coeficiente de variação: duas equipes [[IBAM 2026 - São Vicente - Auditor Fiscal Tributário#Q15|questão]]
>   - ✅ CV = desvio-padrão / média: equipe A = 7.500 / 50.000 = 15%; equipe B = 9.000 / 60.000 = 15%. Logo I, II e III são verdadeiras e IV é falsa: a dispersão relativa é a mesma.

### Probabilidade

*Tópico do edital:* Estatística descritiva e probabilidade

*bloco peso 1 · foco 1 · acerto 56% em 4 caderno(s) · 4 erro(s) · 2 prova(s) IBAM · aula 7/9 certas* · score 61 · [[P1 - Estatística#Probabilidade|abrir no cofre]]

> [!tip] Como o IBAM cobra
> coeficiente de variação, boxplot de Tukey, esperança de variável discreta, classificação de variáveis.

![[P1 - Estatística#Probabilidade]]

> [!abstract]- 🎓 Treino /aula neste tópico (7 de 9 certas)
> - ✅ sem reposição: o total cai e a 2ª retirada depende da 1ª (2026-10-13)
> - ✅ probabilidade total: soma dos ramos, peso do ramo × chance dentro dele (2026-10-13)
> - ❌ independentes: P(nenhum) é o produto dos complementares, não 1 − P(A) − P(B) (2026-10-13)
> - ❌ independentes: interseção é o produto; excludentes: interseção é zero e a união soma (2026-10-13)
> - ✅ interseção encadeada: multiplicar cada condicional na ordem (2026-10-13)
> - ✅ união de três eventos: soma, tira as duplas, devolve a tripla (2026-10-13)
> - ✅ independentes: P(pelo menos um) é 1 menos o produto dos complementares (2026-10-13)
> - ✅ independentes: interseção é o produto; excludentes: interseção é zero e a união soma (2026-10-13)
> - ✅ independentes: P(nenhum) é o produto dos complementares, não 1 − P(A) − P(B) (2026-10-13)

> [!failure]- 🟥 Meus erros anteriores neste tópico (4)
> - **13/10** · Treino de Probabilidade (estilo IBAM, item ilustrativo, sem lastro de prova) — independentes × mutuamente excludentes: interseção e união. Marquei **D**, gabarito **B**. [[ERRO ESTATÍSTICA#13/10|entrada]]
>   - ✅ Independentes se multiplicam: P(A∩B) = 0,3 × 0,5 = 0,15, e P(A∪B) = 0,3 + 0,5 − 0,15 = 0,65. Mutuamente excludentes não ocorrem juntos: P(A∩B) = 0 e P(A∪B) = 0,3 + 0,5 = 0,80. A letra D usou o 0,15 (produto, que é de independentes) numa situação de excludentes; as letras A e C trocaram os dois valores de união.
> - **13/10** · Treino de Probabilidade (estilo IBAM, item ilustrativo, sem lastro de prova) — eventos independentes: probabilidade de não ocorrer nenhum. Marquei **A**, gabarito **C**. [[ERRO ESTATÍSTICA#13/10|entrada]]
>   - ✅ Independentes: "não A" e "não B" também são independentes, então P(nenhum) = (1 − 0,5) × (1 − 0,4) = 0,5 × 0,6 = 0,30. Conferindo pela união: P(A∪B) = 0,5 + 0,4 − 0,5×0,4 = 0,7, e 1 − 0,7 = 0,3. A letra A (0,10) sai de 1 − 0,5 − 0,4, que só vale para eventos mutuamente excludentes (sem interseção).
> - **01/10** · IBAM (Fiscal de Tributos, Pref. Cachoeiras de Macacu, 2024) — Probabilidade sem reposição: 1ª não vermelha e 2ª preta. Marquei **C**, gabarito **B**. [[ERRO RACIOCÍNIO LÓGICO#01/10|entrada]]
>   - ✅ "1ª não vermelha" abre dois caminhos: 1ª branca e 2ª preta, ou 1ª preta e 2ª preta. Sem reposição, o total cai de 10 para 9 bolas.
> - **01/10** · VUNESP (Analista Técnico Científico, MPE SP, 2025) — Teorema da Probabilidade Total. Marquei **E**, gabarito **A**. [[ERRO RACIOCÍNIO LÓGICO#01/10|entrada]]
>   - ✅ P(B) = P(B|A)·P(A) + P(B|Ā)·P(Ā), com P(Ā) = 1 − 1/3 = 2/3.

> [!example]- 📚 Provas anteriores que cobraram este tópico (2 prova(s), 4 questão(ões))
> - **FCC 2026 - SEFAZ-CE - Auditor Fiscal 1ª Classe (Gerais)** · Q18 · gab **C** — Poisson com filtro binomial [[FCC 2026 - SEFAZ-CE - Auditor Fiscal 1ª Classe (Gerais)#Q18|questão]]
>   - ✅ (C) Chegam 3 processos: P(N=3) = e⁻¹⁰·10³/3! = 1000·e⁻¹⁰/6. Dado que são 3, a chance de exatamente 2 serem urgentes é C(3,2)·0,2²·0,8 = 0,096. Produto: (1000/6)·0,096·e⁻¹⁰ = 16·e⁻¹⁰.
> - **FCC 2026 - SEFAZ-CE - Auditor Fiscal 1ª Classe (Gerais)** · Q22 · gab **E** — Teste de hipóteses — erro tipo I [[FCC 2026 - SEFAZ-CE - Auditor Fiscal 1ª Classe (Gerais)#Q22|questão]]
>   - ✅ (E) H0: μ ≤ 2 s (a afirmação da fábrica) contra H1: μ > 2 s. Erro tipo I = rejeitar H0 verdadeira: concluir "lento" quando o sistema opera em até 2 s. (A) inverte H0. (B) p = 0,03 < 0,05 ⇒ rejeita H0. (C) subir α para 0,10 aumenta a chance de erro tipo I. (D) descreve o erro tipo I, não o II.
> - **FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Básicos)** · Q14 · gab **C** — Probabilidade da união com eventos disjuntos [[FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Básicos)#Q14|questão]]
>   - ✅ (C) Com A e B disjuntos, P(A∪C) + P(B∪C) = P(A) + P(B) + 2P(C) − P(A∩C) − P(B∩C) = P(A∪B∪C) + P(C). Logo P(C) = 2/3 + 3/4 − 11/12 = 6/12 = 1/2.
> - **FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Básicos)** · Q15 · gab **A** — Probabilidade total em árvore [[FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Básicos)#Q15|questão]]
>   - ✅ (A) Teorema da probabilidade total sobre os quatro caminhos: chuva (1/3): 1/2·1/2 + 1/2·1/4 = 3/8; sem chuva (2/3): 1/4·1/4 + 3/4·1/8 = 5/32. P = 1/3·3/8 + 2/3·5/32 = 1/8 + 5/48 = 11/48.

## 🟡 Prioridade média (1)

### Juros Simples e Compostos

*Tópico do edital:* Juros simples e compostos, amortização

*bloco peso 1 · foco 1 · sem caderno ainda · 0 erro(s) · 5 prova(s) IBAM* · score 25 · [[P2 - Matemática Financeira#- Juros Simples e Compostos;|abrir no cofre]]

> [!tip] Como o IBAM cobra
> conta pronta, fator de potência dado (taxa real, montante composto, primeira parcela do SAC) — 1 a 2 minutos por questão.

![[P2 - Matemática Financeira#- Juros Simples e Compostos;]]

> [!example]- 📚 Provas anteriores que cobraram este tópico (5 prova(s), 5 questão(ões))
> - **FCC 2026 - SEFAZ-CE - Auditor Fiscal 1ª Classe (Gerais)** · Q11 · gab **A** — Juros simples — capital a partir do montante [[FCC 2026 - SEFAZ-CE - Auditor Fiscal 1ª Classe (Gerais)#Q11|questão]]
>   - ✅ (A) M = C·(1 + i·n) ⇒ C = 11.842 ÷ (1 + 0,01×24) = 11.842 ÷ 1,24 = R$ 9.550,00.
> - **FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Básicos)** · Q19 · gab **B** — Juros simples × compostos [[FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Básicos)#Q19|questão]]
>   - ✅ (B) A: 10.000 · (1 + 2 · 0,02) = 10.400. B: 10.000 · 1,01² = 10.201. Diferença = 10.400 − 10.201 = 199.
> - **IBAM 2025 - Mauá - AFTM** · Q14 · gab **D** — Montante a juros compostos [[IBAM 2025 - Mauá - AFTM#Q14|questão]]
>   - ✅ R$ 25.806,40: M = C·(1 + i)ⁿ = 25.000 × 1,016² = 25.000 × 1,032256 = 25.806,40.
> - **IBAM 2026 - Guarulhos - Auditor Fiscal VI Manhã** · Q17 · gab **B** — Juros compostos: M = C.(1+i)^n; juros sobre juros (o juro de… [[IBAM 2026 - Guarulhos - Auditor Fiscal VI Manhã#Q17|questão]]
>   - ✅ M = C(1+i)^n: fator (1,1)^2 = 1,21 (V); VP = 48.400/1,21 = 40.000, não 44.000 (F); 1º ano 40.000 x 10% = 4.000 (V); no 2º ano os juros incidem sobre 44.000, não só sobre o capital inicial (F, é a pegadinha de juros simples); juros totais = 48.400 - 40.000 = 8.400, não 8.000 (F). Sequência V, F, V, F, F.
> - **IBAM 2026 - São Vicente - Auditor Fiscal Tributário** · Q12 · gab **C** — Montante em juros compostos: R$ 150.000 a 1,2% a.m. por 10 meses [[IBAM 2026 - São Vicente - Auditor Fiscal Tributário#Q12|questão]]
>   - ✅ M = C · (1 + i)ⁿ = 150.000 × 1,1267 = R$ 169.005,00, com o fator dado no enunciado. o fator exato (1,012¹⁰ ≈ 1,12669) daria ≈ R$ 169.003,77, que não é opção; a questão manda usar 1,1267, e as demais alternativas não decorrem de nenhum fator.

## ⚪ Se sobrar tempo (8)

### Descontos Simples e Compostos (racional e comercial)

*Tópico do edital:* Juros simples e compostos, amortização

*bloco peso 1 · foco 1 · sem caderno ainda · 0 erro(s) · 2 prova(s) IBAM* · score 18 · [[P2 - Matemática Financeira#- Descontos Simples e Compostos (racional e comercial);|abrir no cofre]]

> [!tip] Como o IBAM cobra
> conta pronta, fator de potência dado (taxa real, montante composto, primeira parcela do SAC) — 1 a 2 minutos por questão.

![[P2 - Matemática Financeira#- Descontos Simples e Compostos (racional e comercial);]]

> [!example]- 📚 Provas anteriores que cobraram este tópico (2 prova(s), 2 questão(ões))
> - **FCC 2026 - SEFAZ-CE - Auditor Fiscal 1ª Classe (Gerais)** · Q12 · gab **D** — Juros simples — antecipar e adiar pagamentos [[FCC 2026 - SEFAZ-CE - Auditor Fiscal 1ª Classe (Gerais)#Q12|questão]]
>   - ✅ (D) Pagar tudo no mês 4: a dívida de R$ 5.000 (vencimento no mês 3) tem 1 mês de atraso: 5.000×(1 + 0,02×1) = 5.100; a de R$ 12.000 (vencimento no mês 6) é antecipada 2 meses: desconto racional 12.000 ÷ (1 + 0,02×2) = 11.538,46. Total ≈ R$ 16.638, na faixa (D). Com desconto comercial seria 5.100 + 11.520 = 16.620, tam…
> - **IBAM 2026 - Guarulhos - Auditor Fiscal VI Manhã** · Q16 · gab **D** — Desconto comercial simples: A = N.(1 - i.n); Dc = N.i.n;… [[IBAM 2026 - Guarulhos - Auditor Fiscal VI Manhã#Q16|questão]]
>   - ✅ Desconto comercial simples incide sobre o nominal: A = N(1 - i.n) = 50.000 x (1 - 0,02 x 5) = 45.000. O desconto é 5.000 (10%); as demais letras erram a base ou o número de meses.

### Sistema de Amortização Constante (SAC)

*Tópico do edital:* Juros simples e compostos, amortização

*bloco peso 1 · foco 1 · acerto 100% em 1 caderno(s) · 0 erro(s) · 2 prova(s) IBAM* · score 14 · [[P2 - Matemática Financeira#Sistema de Amortização Constante (SAC)|abrir no cofre]]

> [!tip] Como o IBAM cobra
> conta pronta, fator de potência dado (taxa real, montante composto, primeira parcela do SAC) — 1 a 2 minutos por questão.

![[P2 - Matemática Financeira#Sistema de Amortização Constante (SAC)]]

> [!example]- 📚 Provas anteriores que cobraram este tópico (2 prova(s), 2 questão(ões))
> - **IBAM 2026 - Guarulhos - Auditor Fiscal VI Manhã** · Q18 · gab **B** — SAC: A = D/n; juros = i x saldo devedor anterior; parcela t =… [[IBAM 2026 - Guarulhos - Auditor Fiscal VI Manhã#Q18|questão]]
>   - ✅ SAC: amortização = 120.000/6 = 20.000. Antes da 3ª prestação já foram amortizadas 2 cotas, saldo 80.000; juros 2% = 1.600; prestação = 20.000 + 1.600 = 21.600. As letras A (21.200) e D (22.000) são a 4ª e a 2ª prestações, armadilha de contar o período errado.
> - **IBAM 2026 - São Vicente - Auditor Fiscal Tributário** · Q18 · gab **D** — SAC: primeira prestação de R$ 500.000 em 10 parcelas a 8% a.a. [[IBAM 2026 - São Vicente - Auditor Fiscal Tributário#Q18|questão]]
>   - ✅ No SAC a amortização é constante: 500.000 / 10 = R$ 50.000. Os juros da 1ª parcela incidem sobre o saldo inteiro: 8% × 500.000 = R$ 40.000. 1ª prestação = 50.000 + 40.000 = R$ 90.000,00.

### Porcentagem

*Tópico do edital:* Lógica proposicional e argumentação

*bloco peso 1 · foco 1 · sem caderno ainda · 0 erro(s) · 0 prova(s) IBAM* · score 12 · [[P1 - Raciocínio Lógico#- Porcentagem;|abrir no cofre]]

![[P1 - Raciocínio Lógico#- Porcentagem;]]

### Sistema de Amortização Francês (Price)

*Tópico do edital:* Juros simples e compostos, amortização

*bloco peso 1 · foco 1 · sem caderno ainda · 0 erro(s) · 0 prova(s) IBAM* · score 12 · [[P2 - Matemática Financeira#Sistema de Amortização Francês (Price)|abrir no cofre]]

> [!tip] Como o IBAM cobra
> conta pronta, fator de potência dado (taxa real, montante composto, primeira parcela do SAC) — 1 a 2 minutos por questão.

![[P2 - Matemática Financeira#Sistema de Amortização Francês (Price)]]

### Juros Reais x Aparentes

*Tópico do edital:* Juros simples e compostos, amortização

*bloco peso 1 · foco 1 · sem caderno ainda · 0 erro(s) · 0 prova(s) IBAM* · score 12 · [[P2 - Matemática Financeira#- Juros Reais x Aparentes;|abrir no cofre]]

> [!tip] Como o IBAM cobra
> conta pronta, fator de potência dado (taxa real, montante composto, primeira parcela do SAC) — 1 a 2 minutos por questão.

![[P2 - Matemática Financeira#- Juros Reais x Aparentes;]]

### Equivalência de Capitais

*Tópico do edital:* Juros simples e compostos, amortização

*bloco peso 1 · foco 1 · sem caderno ainda · 0 erro(s) · 0 prova(s) IBAM* · score 12 · [[P2 - Matemática Financeira#- Equivalência de Capitais;|abrir no cofre]]

> [!tip] Como o IBAM cobra
> conta pronta, fator de potência dado (taxa real, montante composto, primeira parcela do SAC) — 1 a 2 minutos por questão.

![[P2 - Matemática Financeira#- Equivalência de Capitais;]]

### Taxas Efetivas, Nominais e Equivalentes

*Tópico do edital:* Juros simples e compostos, amortização

*bloco peso 1 · foco 1 · sem caderno ainda · 0 erro(s) · 0 prova(s) IBAM* · score 12 · [[P2 - Matemática Financeira#- Taxas Efetivas, Nominais e Equivalentes;|abrir no cofre]]

> [!tip] Como o IBAM cobra
> conta pronta, fator de potência dado (taxa real, montante composto, primeira parcela do SAC) — 1 a 2 minutos por questão.

![[P2 - Matemática Financeira#- Taxas Efetivas, Nominais e Equivalentes;]]

### Sequência de Números, Figuras, Letras

*Tópico do edital:* Lógica proposicional e argumentação

*bloco peso 1 · foco 1 · acerto 100% em 1 caderno(s) · 0 erro(s) · 0 prova(s) IBAM* · score 10 · [[P1 - Raciocínio Lógico#- Sequência de Números, Figuras, Letras;|abrir no cofre]]

![[P1 - Raciocínio Lógico#- Sequência de Números, Figuras, Letras;]]

## Lacunas

- **Lógica proposicional e argumentação**: tópico do edital sem heading no cofre (não há o que embutir; criar/absorver se sobrar tempo).
- **Lógica proposicional e argumentação**: tópico do edital sem heading no cofre (não há o que embutir; criar/absorver se sobrar tempo).
- **Lógica proposicional e argumentação**: tópico do edital sem heading no cofre (não há o que embutir; criar/absorver se sobrar tempo).
- **Lógica proposicional e argumentação**: tópico do edital sem heading no cofre (não há o que embutir; criar/absorver se sobrar tempo).
- **Lógica proposicional e argumentação**: tópico do edital sem heading no cofre (não há o que embutir; criar/absorver se sobrar tempo).
- **Lógica proposicional e argumentação**: tópico do edital sem heading no cofre (não há o que embutir; criar/absorver se sobrar tempo).
- **Estatística descritiva e probabilidade**: tópico do edital sem heading no cofre (não há o que embutir; criar/absorver se sobrar tempo).

## ✍️ Minhas anotações

*(escreva aqui o que quiser guardar; esta seção não é apagada ao regerar)*
