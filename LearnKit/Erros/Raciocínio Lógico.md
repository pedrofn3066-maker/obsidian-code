# Erros · Raciocínio Lógico

Gerado por `python3 PY/learnkit-erros.py` em 26/12/2026: erros ainda errando, sem retreino do `Erradas/Banco`. **Não edite à mão**: regerar sobrescreve (as linhas de id do LearnKit são mantidas). As letras (A)–(E) são as da questão original, para a explicação fazer sentido mesmo com as alternativas embaralhadas.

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

T | 25/12 20:13 · (p e q) → r vira ~p ou ~q ou r; a recíproca não equivale |
MCQ | Considere a sentença: "Se x ≤ 6 e y > 4, então x − y ≤ 2". Uma sentença **logicamente equivalente** é |
A | (D) x > 6 ou y ≤ 4 ou x − y ≤ 2. |
O | (A) Se x > 6 e y ≤ 4, então x − y > 2. |
O | (B) Se x − y ≤ 2, então x ≤ 6 e y > 4. |
O | (C) Se x > 6 ou y ≤ 4, então x − y > 2. |
O | (E) x > 6 e y ≤ 4 ou x − y ≤ 2. |
I | Você marcou B; gabarito D. Causa: não sabia. A condicional vira "ou" quando se nega o antecedente e mantém o consequente. O antecedente é "x ≤ 6 **e** y > 4"; negado, o "e" vira "ou": x > 6 **ou** y ≤ 4. Juntando: x > 6 ou y ≤ 4 ou x − y ≤ 2. **(B)** só inverte a ordem (recíproca), sem negar nada, e a recíproca não equivale à condicional. Fonte: `MATERIAS/P1 - Raciocínio Lógico.md:440-441`. [[P1 - Raciocínio Lógico#Equivalências Lógicas]] |

T | 26/12 07:23 · (p e q) → r equivale a p → (~q ou r) |
MCQ | Considere a sentença: "Se a carga é perecível e o laudo não está pronto, então o fiscal não libera o lote." Uma sentença **logicamente equivalente** a essa é |
A | (E) Se a carga é perecível, então o laudo está pronto ou o fiscal não libera o lote. |
O | (A) Se o fiscal não libera o lote, então a carga é perecível e o laudo não está pronto. |
O | (B) Se a carga não é perecível ou o laudo está pronto, então o fiscal libera o lote. |
O | (C) Se o fiscal libera o lote, então a carga não é perecível e o laudo está pronto. |
O | (D) Se a carga é perecível, então o laudo não está pronto e o fiscal não libera o lote. |
I | Você marcou B; gabarito E. Causa: chute. Uma condição do "e" pode ficar na frente e a outra passar para o fim, negada e ligada por "ou". Com a carga perecível, restam duas saídas: o laudo está pronto, ou o lote não é liberado. **(B)** negou os dois lados sem inverter a ordem: é a inversa (~p → ~q), que não equivale à original. A frase dada nada diz sobre a carga não perecível. Fonte: `MATERIAS/P1 - Raciocínio Lógico.md:434`, `:441` e `:443` · Estratégia RFB, RLM aula 4, p. 9–10, 16 e 25. [[P1 - Raciocínio Lógico#Equivalências Lógicas]] |
