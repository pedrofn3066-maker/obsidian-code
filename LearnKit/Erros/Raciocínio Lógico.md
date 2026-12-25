# Erros · Raciocínio Lógico

Gerado por `python3 PY/learnkit-erros.py` em 25/12/2026: erros ainda errando, sem retreino do `Erradas/Banco`. **Não edite à mão**: regerar sobrescreve (as linhas de id do LearnKit são mantidas). As letras (A)–(E) são as da questão original, para a explicação fazer sentido mesmo com as alternativas embaralhadas.

T | 16/12 · condicional verdadeira com o fim falso |
MCQ | A proposição lógica “se q ou t, então p e r e s” tem valor lógico verdadeiro.
Dado que o valor lógico de s é falso, conclui-se corretamente que |
A | (C) q tem valor lógico falso e t tem valor lógico falso. |
O | (A) p tem valor lógico falso e r tem valor lógico verdadeiro. |
O | (B) p tem valor lógico verdadeiro e r tem valor lógico falso. |
O | (D) q tem valor lógico falso e t tem valor lógico verdadeiro. |
O | (E) q tem valor lógico verdadeiro e t tem valor lógico falso. |
I | Você marcou D; gabarito C. Causa: não sabia. Se **s** é falso, “p e r e s” é falso. Para a condicional ser verdadeira, o começo tem de ser falso. E “q ou t” só é falso com **q e t falsos**. **(D)** deixa t verdadeiro: “q ou t” seria verdadeiro, e a condicional daria V → F, que é falsa. **(A)** e **(B)** não se concluem: basta s falso. Fonte: cofre `MATERIAS/P1 - Raciocínio Lógico.md:122`. [[P1 - Raciocínio Lógico#- Lógica de Proposição e Lógica de Argumentação.]] |

T | 16/12 · (p e q) → r em outra forma |
MCQ | Considere a sentença “Se a borracha é vermelha e o lápis é preto, então o caderno é azul”.
Uma sentença logicamente equivalente a essa é |
A | (A) Se a borracha é vermelha, então o lápis não é preto ou o caderno é azul. |
O | (B) Se a borracha não é vermelha ou o lápis não é preto, então o caderno não é azul. |
O | (C) Se o caderno não é azul, então a borracha não é vermelha e o lápis não é preto. |
O | (D) Se o caderno não é azul, então a borracha é vermelha ou o lápis é preto. |
O | (E) Se a borracha é vermelha, então o lápis é preto e o caderno é azul. |
I | Você marcou C; gabarito A. “p e q leva a r” equivale a “p leva a: não q ou r”. As duas só falham quando p e q são verdadeiros e r é falso. **(C)** na contrapositiva, negar “vermelha **e** preto” dá **ou**: não é vermelha **ou** não é preto. **(B)** é a inversa; **(D)** não nega o antecedente. Fonte: cofre `MATERIAS/P1 - Raciocínio Lógico.md:442`. [[P1 - Raciocínio Lógico#Equivalências Lógicas]] |

^learnkit-196882488
T | 16/12 16:01 · negar "Bruno não trabalhou" é "Bruno trabalhou" |
MCQ | Considere verdadeira a proposição: "Se Ana viajou ou Bruno não trabalhou, então Carla foi promovida e Davi foi transferido". Sabe-se que Davi não foi transferido. É correto concluir que |
A | (E) Ana não viajou e Bruno trabalhou. |
O | (A) Ana viajou e Bruno trabalhou. |
O | (B) Ana não viajou e Bruno não trabalhou. |
O | (C) Ana viajou e Bruno não trabalhou. |
O | (D) Ana não viajou e Carla não foi promovida. |
I | Você marcou B; gabarito E. Causa: não sabia. Com Davi não transferido, o "então" é falso; como a condicional é verdadeira, o "se" também é falso. Um "ou" falso tem as duas partes falsas. A segunda parte é "Bruno **não** trabalhou": se ela é falsa, Bruno trabalhou. **(B)** acertou Ana, mas repetiu a frase do Bruno em vez de negá-la. Fonte: `MATERIAS/P1 - Raciocínio Lógico.md:429`. [[P1 - Raciocínio Lógico#Equivalências Lógicas]] |

T | 25/12 16:08 · A negação de 'todo... ou...' troca todo por há, nega as duas partes e troca ou por e |
MCQ | A negação de "Todo candidato possui curso superior ou 5 anos de experiência" é: |
A | (B) Há candidato que não possui curso superior e não possui 5 anos de experiência. |
O | (A) Todo candidato não possui curso superior e não possui 5 anos de experiência. |
O | (C) Há candidato que não possui curso superior ou não possui 5 anos de experiência. |
O | (D) Todo candidato não possui curso superior ou não possui 5 anos de experiência. |
O | (E) Há candidato que possui curso superior, mas não possui 5 anos de experiência. |
I | Você marcou A; gabarito B. Causa: não sabia. Para desmentir um 'todo' basta um caso contrário: 'todo' vira 'há'. Dentro, a negação de 'P ou Q' é 'não P e não Q'. A alternativa A acertou a parte de dentro, mas manteve o 'todo'. Fonte: Leis de De Morgan para quantificadores; nota P1 - Raciocínio Lógico, heading Diagramas Lógicos e Lógica de Primeira Ordem. [[P1 - Raciocínio Lógico#Diagramas Lógicos e Lógica de Primeira Ordem]] |
