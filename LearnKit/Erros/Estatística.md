# Erros · Estatística

Gerado por `python3 PY/learnkit-erros.py` em 13/12/2026: erros ainda errando, sem retreino do `Erradas/Banco`. **Não edite à mão**: regerar sobrescreve (as linhas de id do LearnKit são mantidas). As letras (A)–(E) são as da questão original, para a explicação fazer sentido mesmo com as alternativas embaralhadas.

^learnkit-949933385
T | 12/11 13:05 · não rejeitar H0 falsa é erro tipo II (2ª vez no dia) |
MCQ | Um auditor testa se o tempo médio de resposta de um sistema é igual a 2 segundos. Os dados **não permitem rejeitar** H0, e ele conclui que o sistema está dentro do padrão — mas, na verdade, o tempo médio é **maior** que 2 segundos. Nessa situação, ele cometeu: |
A | (B) erro do tipo II, porque não rejeitou uma hipótese nula que era falsa. |
O | (A) erro do tipo I, porque deixou de rejeitar uma hipótese que era verdadeira. |
O | (C) erro do tipo I, porque a hipótese nula era falsa e ele deveria tê-la rejeitado. |
O | (D) erro do tipo II, porque rejeitou a hipótese nula sendo ela verdadeira. |
O | (E) nenhum erro, porque "não rejeitar H0" e "aceitar H0" são a mesma coisa. |
I | Você marcou C; gabarito B. O erro **não é nomeado pelo que "deveria ter sido feito"**, e sim pelo par (decisão tomada + estado real). Decisão: não rejeitar H0. Estado real: H0 é falsa. Esse cruzamento é o **erro tipo II (β)**. A letra C parece certa porque "a hipótese era falsa e ele deveria rejeitar" é verdade em conteúdo, mas o nome do erro continua sendo tipo II — renomear não muda o canto da tabela. Fonte: `MATERIAS/P1 - Estatística.md:621`; PDF-fonte não localizado, baseado só na nota.. [[P1 - Estatística#Testes de Hipóteses]] |

T | 19/11 16:11 · favoráveis e possíveis contados do mesmo jeito |
MCQ | Uma urna tem 4 bolas brancas e 2 pretas, e retiram-se 2 bolas de uma só vez. A probabilidade de as duas serem brancas é dada por |
A | (A) C(4,2) / C(6,2) |
O | (B) A(4,2) / C(6,2) |
O | (C) (4/6) × (4/6) |
O | (D) C(4,2) / A(6,2) |
O | (E) 4/6 + 3/5 |
I | Você marcou B; gabarito A. Numerador e denominador têm de ser contados do mesmo jeito. Tirar "de uma vez" não tem ordem, então os dois vão por combinação: C(4,2) / C(6,2) = 6/15 = 2/5. A marcada põe arranjo (com ordem, 12) em cima e combinação (sem ordem, 15) embaixo: dá 12/15, mais que o dobro do certo. Conferência em cascata: 4/6 × 3/5 = 2/5. Fonte: P1 - Estatística:906. [[P1 - Estatística#Cálculo de Probabilidades Usando Análise Combinatória]] |

^learnkit-413170740
T | 19/11 16:11 · excludentes com probabilidade positiva são dependentes |
MCQ | A e B são mutuamente excludentes, com P(A) = 0,2 e P(B) = 0,5. Então |
A | (A) A e B são dependentes, pois P(B / A) = 0, diferente de P(B). |
O | (B) A e B são independentes, pois P(A ∩ B) = 0. |
O | (C) P(A ∩ B) = 0,10. |
O | (D) P(A ∪ B) = 0,60. |
O | (E) A e B podem ser independentes, desde que P(A) + P(B) < 1. |
I | Você marcou B; gabarito A. Independência não é "não ter nada em comum": é um não mudar a chance do outro. Se A e B são excludentes e A ocorre, B fica impossível: P(B dado A) = 0, longe de P(B) = 0,5. Por isso excludentes com P > 0 são dependentes. Para serem independentes, P(A ∩ B) teria de ser 0,2 × 0,5 = 0,10, e é 0. A alternativa marcada confunde "interseção vazia" com independência. Fonte: P1 - Estatística:831 e lupa logo abaixo. [[P1 - Estatística#Eventos Independentes e Eventos Mutuamente Excludentes]] |

^learnkit-154858383
T | 20/11 07:33 · excludentes com P > 0 são dependentes |
MCQ | Um dado honesto é lançado uma vez. Sejam A = sai a face 1 e B = sai a face 2. É correto afirmar que A e B são: |
A | (A) mutuamente excludentes e dependentes, porque P(B / A) = 0 ≠ P(B). |
O | (B) independentes, porque P(A ∩ B) = P(A) · P(B). |
O | (C) ao mesmo tempo mutuamente excludentes e independentes. |
O | (D) independentes, porque a ocorrência de um não altera o lado do dado. |
O | (E) compatíveis, com P(A ∪ B) = 1/36. |
I | Você marcou C; gabarito A. Excludentes não acontecem juntos; independentes não se influenciam. Se A ocorreu, B ficou impossível: P(B / A) = 0, enquanto P(B) = 1/6. Logo A **influencia** B: são dependentes. Os dois rótulos só convivem se um dos eventos tiver probabilidade zero. Aqui P(A∩B) = 0 ≠ 1/6 · 1/6 = 1/36. Fonte: MATERIAS/P1 - Estatística.md:831 e 834. [[P1 - Estatística#Eventos Independentes e Eventos Mutuamente Excludentes]] |

^learnkit-192120193
T | 03/12 21:57 · probabilidade total em árvore com quatro caminhos |
MCQ | Chove em 1/3 dos dias. Dado que chove, há trânsito pesado com probabilidade 1/2; dado que não chove, há trânsito pesado com probabilidade 1/4. A probabilidade de atraso é: 1/2 com chuva e trânsito pesado; 1/8 sem chuva e sem trânsito pesado; e 1/4 nas outras duas situações (chuva sem trânsito, ou sem chuva com trânsito). Em um dia qualquer, a probabilidade de atraso é |
A | (A) 11/48 |
O | (B) 7/48 |
O | (C) 19/48 |
O | (D) 17/48 |
O | (E) 13/48 |
I | Você marcou B; gabarito A. Causa: chute. No Teorema da Probabilidade Total em árvore, somam-se os quatro caminhos completos: chuva (1/3) dá (1/2·1/2 + 1/2·1/4) = 3/8, contribuindo com (1/3)·(3/8) = 6/48; sem chuva (2/3) dá (1/4·1/4 + 3/4·1/8) = 5/32, contribuindo com (2/3)·(5/32) = 5/48. Total = 6/48 + 5/48 = 11/48 (A), não 7/48 (B). Fonte: Questoes/Provas/FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Básicos).md:281-299. [[P1 - Estatística#Teorema da Probabilidade Total]] |

^learnkit-672799417
T | 03/12 21:57 · regra empírica da normal (μ±2σ é 95%, não 68%) e aproximação Binomial→Poisson |
MCQ | Em um sistema de monitoramento fiscal, 2% das declarações apresentam erros graves, e os valores de ICMS por operação seguem distribuição normal com média de R$ 80.000 e desvio padrão de R$ 10.000. Ao configurar os alertas, é correto afirmar que |
A | (C) o número de erros graves em lotes de 500 declarações segue Binomial (n = 500, p = 0,02), podendo ser aproximado por Poisson com λ = n·p = 10. |
O | (A) notas acima de R$ 110.000 excedem três desvios padrão acima da média, o que atinge cerca de 5% da população total na normal. |
O | (B) a distribuição Exponencial prevê o valor total de ICMS mensal, pois a soma de variáveis independentes converge para decaimento constante. |
O | (D) o intervalo entre R$ 60.000 e R$ 100.000 cobre, pela regra empírica da normal, aproximadamente 68% de todas as operações fiscais. |
O | (E) a probabilidade de encontrar a primeira declaração irregular após a 10ª tentativa é calculada pela Binomial (n = 10, p = 0,02). |
I | Você marcou D; gabarito C. Causa: chute. Pela regra empírica da normal, 68% estão em μ ± 1σ (R$ 70.000 a R$ 90.000), 95% em μ ± 2σ (R$ 60.000 a R$ 100.000) e 99,7% em μ ± 3σ (R$ 50.000 a R$ 110.000). A alternativa (D) erra ao atribuir 68% ao intervalo de ±2σ. A correta é (C): com n = 500 grande e p = 0,02 pequeno, a Binomial aproxima-se por Poisson com λ = n·p = 10. Fonte: MATERIAS/P1 - Estatística.md:1137-1141; 108833083:Q104 (FCC 2026 SEFAZ-MT). [[P1 - Estatística#Distribuições Contínuas]] |

T | 13/12 18:02 · pelo menos 2 = exatamente 2 + exatamente 3 |
MCQ | Uma equipe de fiscalização é formada por cinco auditores e três auditoras. Para uma diligência, serão sorteadas três pessoas dessa equipe. A probabilidade de o grupo sorteado ter **pelo menos duas auditoras** é igual a |
A | (D) 2/7 |
O | (A) 15/56 |
O | (B) 3/8 |
O | (C) 1/2 |
O | (E) 5/14 |
I | Você marcou E; gabarito D. Causa: chute. "Pelo menos duas" = exatamente 2 + exatamente 3, cada caso contado por combinação. Total: C(8,3) = 56. Duas auditoras e um auditor: C(3,2)·C(5,1) = 3·5 = 15. Três auditoras: C(3,3) = 1. Favoráveis = 16 → 16/56 = **2/7**. **(A)** 15/56 esquece o caso das 3 auditoras. Fonte: `MATERIAS/P1 - Estatística.md:1271` · TEC 108013227 Q10 (FCC Pref SP 2025, adaptada). [[P1 - Estatística#Cálculo de Probabilidades Usando Análise Combinatória]] |
