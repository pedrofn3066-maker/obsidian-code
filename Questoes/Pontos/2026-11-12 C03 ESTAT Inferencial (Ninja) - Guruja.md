---
tipo: pontos-tec
data: 2026-11-12
idCaderno: 108560398
caderno: C03. ESTAT Inferencial (Ninja) - Guruja
materia: Estatística Aplicada
banca: FCC
questoes: 18
nota_caderno: "[[Questoes/Cadernos/Estatística Aplicada/2026-11-12 C03 ESTAT Inferencial (Ninja) - Guruja]]"
---
# Pontos cobrados — C03. ESTAT Inferencial (Ninja) - Guruja (12/11/2026)

Extraídos do caderno 108560398 pela `/absorver-caderno` em 15/11/2026. Caderno **todo sem resposta** (18), com comentário do TEC; 6 FCC + 7 CEBRASPE + 5 FGV: o ponto vale, o mini-item sai em estilo FCC. Lastro = headings de `MATERIAS/P1 - Estatística.md`, onde o conteúdo de verdade está (a convenção do C02 Inferencial apontava pros stubs vazios de `P2 - Estatística Aplicada`). **Séries temporais** (4 questões) não está em nota nenhuma — candidato a `/absorver-pdf`. Regressão múltipla matricial também não está explícita no P1. Sem texto de questão do TEC.

| # | Heading | Ponto cobrado | Detalhe que a banca troca | Vezes | Pedro | Ref. TEC | Lastro |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [[P1 - Estatística#Variáveis Aleatórias Discretas: Esperança, Variância e Covariância]] | **Covariância e variância da soma/diferença:** Cov(X,Y)=E(XY)−E(X)E(Y); Var(X±Y)=Var(X)+Var(Y)±2Cov; ρ=Cov/(σX·σY). Var(X−Y)>Var(X+Y) ⇒ Cov<0 ⇒ correlação **negativa**. | Trocar o sinal (±2Cov) na diferença; esquecer E(X)E(Y) na definição de Cov; errar o sinal da correlação. | 2 | sem resposta | #3875260 #3238407 | 925 |
| 2 | [[P1 - Estatística#Testes de Hipóteses]] | **Erros, potência e p-valor:** tipo I = rejeitar H0 verdadeira (α = nível de significância); tipo II = não rejeitar H0 falsa (β); potência = 1−β; p-valor = P(estatística tão ou mais extrema que a observada, sob H0). α e β não somam 1. | Inverter tipo I×II; "p-valor = P(H0 verdadeira)"; achar que α+β=1; confundir nível de significância com outra coisa. | 3 | sem resposta | #3863451 #866950 #3258746 | 1276 |
| 3 | [[P1 - Estatística#Testes de Hipóteses]] | **Estatística de teste para a média:** σ conhecido ou n≥30 → Z=(x̄−μ)/(σ/√n); σ desconhecido e n<30 → **t de Student** com n−1 gl. | Trocar Z por t (ou o contrário); errar o denominador √n. | 2 | sem resposta | #3362741 #2295827 | 1276 |
| 4 | [[P1 - Estatística#Testes de Hipóteses]] | **Teste para proporção:** Z=(p̂−p₀)/√(p₀(1−p₀)/n); no **teste** o denominador usa p₀ (H0), no **IC** usa p̂. | Usar p̂ em vez de p₀ no denominador do teste; errar a conta. | 1 | sem resposta | #700913 | 1276 |
| 5 | [[P1 - Estatística#Testes de Hipóteses]] | **Qui-quadrado de independência:** E_ij = (total da linha × total da coluna)/total geral; χ² = Σ(O−E)²/E. | Errar o valor esperado da célula; trocar o tipo (aderência × independência × homogeneidade). | 1 | sem resposta | #3975595 | 1276 |
| 6 | [[P1 - Estatística#Regressão Linear Simples]] | **Variância de Y na regressão:** incondicional Var(Y)=β²Var(X)+Var(ε) (X aleatória) × condicional Var(Y para x fixo)=Var(ε). | Tratar X fixa como aleatória (condicional × incondicional). | 1 | sem resposta | #3547159 | 566 |
| 7 | [[P1 - Estatística#Análise de Resíduos e Diagnóstico dos Pressupostos]] | **Pressupostos dos resíduos:** resíduos (eᵢ=yᵢ−ŷᵢ) **independentes** e com variância constante (homocedasticidade); resíduo ≠ erro (ε, não observado). | "Resíduos dependentes" (são independentes); confundir resíduo com erro; heterocedasticidade. | 1 | sem resposta | #3495402 | 633 |
| 8 | [[P1 - Estatística#Tabela ANOVA da Regressão e R² Ajustado]] | **R² e ANOVA da regressão:** R²=SQM/SQT = % da variação de Y explicada (na simples, R²=r²); SQT=SQM+SQR; F=QMM/QMR. | Errar a partição SQT=SQM+SQR; R²=r² (não r); a conta do SQM. | 2 | sem resposta | #2346645 #2591516 | 615 |
| 9 | [[P1 - Estatística#Regressão Linear Simples]] | **Regressão múltipla (matricial):** estimador MQO β̂=(XᵀX)⁻¹XᵀY. | Errar a fórmula matricial (trocar XᵀX por XXᵀ). | 1 | sem resposta | #2219256 | 566* |
| 10 | não está no cofre (séries temporais) | **Validação de modelo preditivo:** maximizar R² ajustado sobre a série histórica só mede ajuste dentro da amostra, **não** capacidade preditiva futura; valida-se fora da amostra/backtesting, sem usar informação futura. | Achar que R² ajustado alto garante boa previsão futura. | 1 | sem resposta | #3975959 | — |
| 11 | não está no cofre (séries temporais) | **Componentes de série temporal:** sazonalidade = oscilações periódicas em intervalos regulares; tendência = crescimento/decrescimento consistente. | Trocar sazonalidade por tendência. | 1 | sem resposta | #3407049 | — |
| 12 | não está no cofre (séries temporais) | **Random walk × ruído branco:** x_t=x_{t−1}+ε_t é **random walk** (tem memória); ruído branco é ε_t iid com média zero e variância constante (sem memória). | Chamar random walk de ruído branco. | 1 | sem resposta | #619053 | — |
| 13 | não está no cofre (séries temporais) | **FAC × FACP:** AR(p) FAC decai, FACP trunca em p; MA(q) FAC trunca em q, FACP decai; ARMA ambas decaem. | Inverter a tabela FAC/FACP. | 1 | sem resposta | #3320231 | — |

`*` regressão múltipla matricial não está explícita no P1 (só a simples); o conceito sai da nota + do MQO.

**Padrão da FCC neste caderno:** 6 FCC, todas com **cenário fiscal** (subdeclaração, arrecadação de ICMS, impostos tempestivos) — a FCC dá a narrativa e cobra o **conceito** por trás (H0/erro tipo I/nível de significância/sazonalidade), não só a conta; quando cobra cálculo (t de Student, qui-quadrado), entrega os dados prontos.
