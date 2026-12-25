# Erros · Estatística

Gerado por `python3 PY/learnkit-erros.py` em 25/12/2026: erros ainda errando, sem retreino do `Erradas/Banco`. **Não edite à mão**: regerar sobrescreve (as linhas de id do LearnKit são mantidas). As letras (A)–(E) são as da questão original, para a explicação fazer sentido mesmo com as alternativas embaralhadas.

^learnkit-949933385
T | 12/11 13:05 · não rejeitar H0 falsa é erro tipo II (2ª vez no dia) |
MCQ | Um auditor testa se o tempo médio de resposta de um sistema é igual a 2 segundos. Os dados **não permitem rejeitar** H0, e ele conclui que o sistema está dentro do padrão — mas, na verdade, o tempo médio é **maior** que 2 segundos. Nessa situação, ele cometeu: |
A | (B) erro do tipo II, porque não rejeitou uma hipótese nula que era falsa. |
O | (A) erro do tipo I, porque deixou de rejeitar uma hipótese que era verdadeira. |
O | (C) erro do tipo I, porque a hipótese nula era falsa e ele deveria tê-la rejeitado. |
O | (D) erro do tipo II, porque rejeitou a hipótese nula sendo ela verdadeira. |
O | (E) nenhum erro, porque "não rejeitar H0" e "aceitar H0" são a mesma coisa. |
I | Você marcou C; gabarito B. O erro **não é nomeado pelo que "deveria ter sido feito"**, e sim pelo par (decisão tomada + estado real). Decisão: não rejeitar H0. Estado real: H0 é falsa. Esse cruzamento é o **erro tipo II (β)**. A letra C parece certa porque "a hipótese era falsa e ele deveria rejeitar" é verdade em conteúdo, mas o nome do erro continua sendo tipo II — renomear não muda o canto da tabela. Fonte: `MATERIAS/P1 - Estatística.md:621`; PDF-fonte não localizado, baseado só na nota.. [[P1 - Estatística#Testes de Hipóteses]] |

T | 19/11 16:11 · "não ocorrem ambos" é o complementar da interseção |
MCQ | Com P(A) = 0,40, P(B) = 0,35 e P(A ∩ B) = 0,15, a probabilidade de A e B não ocorrerem ambos é |
A | (B) 0,85 |
O | (A) 0,40 |
O | (C) 0,60 |
O | (D) 0,15 |
O | (E) 0,25 |
I | Você marcou A; gabarito B. Duas frases parecidas, dois complementares diferentes: "não ocorrem ambos" = 1 − P(A ∩ B) = 0,85; "nem A nem B" = 1 − P(A ∪ B) = 1 − 0,60 = 0,40. Você respondeu "nem A nem B". "Não ambos" inclui A sozinho, B sozinho e nenhum; só exclui os dois juntos. Fonte: P1 - Estatística:851-853. [[P1 - Estatística#Probabilidade do Evento Complementar]] |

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

T | 20/11 07:42 · não ocorrem ambos é 1 − P(A∩B) |
MCQ | Sejam A e B eventos com P(A) = 0,5, P(B) = 0,4 e P(A ∩ B) = 0,2. A probabilidade de que A e B não ocorram ambos é: |
A | (E) 0,8 |
O | (A) 0,3 |
O | (B) 0,7 |
O | (C) 0,2 |
O | (D) 0,5 |
I | Você marcou A; gabarito E. "Não ocorrem ambos" nega só o "os dois juntos": é o complementar da interseção, 1 − P(A∩B) = 1 − 0,2 = 0,8. Já "nem A nem B" nega a união: 1 − P(A∪B) = 1 − (0,5 + 0,4 − 0,2) = 1 − 0,7 = 0,3, que foi a A marcada. Fonte: MATERIAS/P1 - Estatística.md:857 a 862. [[P1 - Estatística#Probabilidade do Evento Complementar]] |

T | 22/11 11:58 · não ocorrem ambos é 1 − P(A∩B), não 1 − P(A∪B) (ilusão de saber, reincidente) |
MCQ | Sejam A e B eventos com P(A ∩ B) = 0,2. A probabilidade de A e B não ocorrerem ambos é: |
A | (B) 0,8 |
O | (A) 0,2 |
O | (C) 1 − P(A ∪ B), qualquer que seja P(A ∪ B) |
O | (D) P(A) + P(B) |
O | (E) 0,04 |
I | Você marcou C; gabarito B. Causa: ilusão de saber. "Não ocorrem ambos" tira só o miolo: é o complementar da interseção, 1 − P(A∩B) = 1 − 0,2 = 0,8. Inclui só A, só B e nenhum. A (C) é a fórmula de "nem A nem B" (complementar da união), que exclui também só A e só B. Você trocou interseção por união, com certeza. Fonte: MATERIAS/P1 - Estatística.md:924-926 e lupa :931. [[P1 - Estatística#Probabilidade do Evento Complementar]] |

T | 22/11 15:54 · nem A nem B = produto dos complementares (0,42); 0,88 é não ocorrem ambos (troca do par, 2ª vez no dia) |
MCQ | A e B são independentes, com P(A) = 0,3 e P(B) = 0,4. A probabilidade de não ocorrer nem A nem B é: |
A | (D) 0,42 |
O | (A) 0,30 |
O | (B) 0,88 |
O | (C) 0,12 |
O | (E) 0,58 |
I | Você marcou B; gabarito D. Causa: chute. "Nem A nem B" = nenhum dos dois = complementar da união. Com independentes, é o produto dos complementares: (1 − 0,3)(1 − 0,4) = 0,7 × 0,6 = 0,42. Os 0,88 que você marcou são 1 − P(A∩B) = 1 − 0,12, ou seja, "não ocorrem ambos", o par trocado de novo, agora no sentido oposto ao da P5. 0,30 é o atalho proibido 1 − P(A) − P(B); 0,58 é a própria união. Fonte: MATERIAS/P1 - Estatística.md:924 e lupa :930. [[P1 - Estatística#Probabilidade do Evento Complementar]] |

^learnkit-672799417
T | 03/12 21:57 · regra empírica da normal (μ±2σ é 95%, não 68%) e aproximação Binomial→Poisson |
MCQ | Em um sistema de monitoramento fiscal, 2% das declarações apresentam erros graves, e os valores de ICMS por operação seguem distribuição normal com média de R$ 80.000 e desvio padrão de R$ 10.000. Ao configurar os alertas, é correto afirmar que |
A | (C) o número de erros graves em lotes de 500 declarações segue Binomial (n = 500, p = 0,02), podendo ser aproximado por Poisson com λ = n·p = 10. |
O | (A) notas acima de R$ 110.000 excedem três desvios padrão acima da média, o que atinge cerca de 5% da população total na normal. |
O | (B) a distribuição Exponencial prevê o valor total de ICMS mensal, pois a soma de variáveis independentes converge para decaimento constante. |
O | (D) o intervalo entre R$ 60.000 e R$ 100.000 cobre, pela regra empírica da normal, aproximadamente 68% de todas as operações fiscais. |
O | (E) a probabilidade de encontrar a primeira declaração irregular após a 10ª tentativa é calculada pela Binomial (n = 10, p = 0,02). |
I | Você marcou D; gabarito C. Causa: chute. Pela regra empírica da normal, 68% estão em μ ± 1σ (R$ 70.000 a R$ 90.000), 95% em μ ± 2σ (R$ 60.000 a R$ 100.000) e 99,7% em μ ± 3σ (R$ 50.000 a R$ 110.000). A alternativa (D) erra ao atribuir 68% ao intervalo de ±2σ. A correta é (C): com n = 500 grande e p = 0,02 pequeno, a Binomial aproxima-se por Poisson com λ = n·p = 10. Fonte: MATERIAS/P1 - Estatística.md:1137-1141; 108833083:Q104 (FCC 2026 SEFAZ-MT). [[P1 - Estatística#Distribuições Contínuas]] |

T | 25/12 20:13 · pelo menos um dia sem chuva = 1 − P(chuva nos dois) |
MCQ | Ana vai passar o fim de semana na praia. A probabilidade de chuva é de 30% no sábado e de 40% no domingo, e os eventos são independentes. A probabilidade de que ela tenha **pelo menos um dia sem chuva** é de |
A | (D) 88%. |
O | (A) 42%. |
O | (B) 46%. |
O | (C) 58%. |
O | (E) 92%. |
I | Você marcou C; gabarito D. Causa: desatenção. O contrário de "pelo menos um dia **sem** chuva" é chover nos dois dias. Como os dias são independentes, a chance de chover nos dois é 0,3 × 0,4 = 0,12. Logo, 1 − 0,12 = 88%. **(C)** 58% é 1 − 0,7 × 0,6: a chance de pelo menos um dia **com** chuva, que é a pergunta trocada. Fonte: `MATERIAS/P1 - Estatística.md:1117` · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q27]]. [[P1 - Estatística#Probabilidade do Evento Complementar]] |
