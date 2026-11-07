---
tipo: analise-quantitativa
frente: "1. Psicometria e Engenharia de Distratores"
banca: FCC
status: modelagem-iniciada
script_alvo: "PY/analise-distratores.py"
criado: 2026-10-31
tags:
  - estudo/controle
  - banca/fcc
  - pegadinha
---

# 01 - Psicometria, TRI e Engenharia de Distratores (FCC)

Modelagem psicométrica aplicada às provas de múltipla escolha de 5 alternativas (`A–E`) da **FCC**, usando como base empírica as provas absorvidas em `Questoes/Provas/` (**SEFAZ-CE 2026**, **SEFAZ-GO 2026**, **SEFAZ-MT 2026** e **SEFAZ-SP 2025**) e o histórico de erros reais em `Erradas/ERRO *.md`.

> [!abstract] Objetivo Prático
> Transformar o "chute" de um evento aleatório uniforme ($P = 0{,}20$) em uma **decisão sob incerteza parcial assistida por evidência estrutural**, elevando a taxa de acerto nas questões em que você elimina parte das alternativas ou fica em dúvida no "par gêmeo" da banca.

## 1. Fundamentos Psicométricos: TCT e TRI na Múltipla Escolha

### 1.1. Modelo Logístico de 3 Parâmetros (TRI — 3PL)
Na Teoria de Resposta ao Item, a probabilidade de um candidato com nível de proficiência latente $\theta$ acertar o item $i$ é dada por:

$$P(Y_i = 1 \mid \theta) = c_i + (1 - c_i) \frac{1}{1 + e^{-a_i (\theta - b_i)}}$$

Onde:
- $b_i$: **parâmetro de dificuldade** do item (ponto na escala $\theta$ onde o candidato domina metade do caminho entre o chute e a certeza).
- $a_i$: **parâmetro de discriminação** (inclinação da Curva Característica do Item — itens com $a_i$ alto separam fortemente quem domina o detalhe normativo de quem tem só noção geral).
- $c_i$: **parâmetro de acerto casual (*pseudo-guessing*)**. Em uma prova de 5 alternativas (`A–E`), o valor teórico ingênuo é $c_i = 0{,}20$, mas na prática **varia entre $0{,}08$ e $0{,}35$** dependendo da qualidade dos **distratores** construídos pelo examinador.

### 1.2. A Matemática da Eliminação Parcial e Modelo Nominal (Bock)
Pelo **Modelo de Resposta Nominal** (Bock), cada alternativa $k \in \{A, B, C, D, E\}$ possui uma propensão de atração $z_k(\theta) = \alpha_k \theta + \gamma_k$, de modo que a probabilidade de escolha da alternativa $k$ é:

$$P(Y_i = k \mid \theta) = \frac{e^{\alpha_k \theta + \gamma_k}}{\sum_{j=1}^5 e^{\alpha_j \theta + \gamma_j}}$$

Quando você estuda a matéria no nível de **72,5% de acerto bruto** (patamar medido no CE e no MT em [[Leitura de provas anteriores]]), você raramente chuta entre 5 opções. O seu ganho marginal vem de dois mecanismos:

1. **Redução do Espaço Amostral ($k$ eliminações seguras):**
   - Zero eliminações (chute cego): $P = 1/5 = 20{,}0\%$
   - 1 eliminação: $P = 1/4 = 25{,}0\%$ (+5,0 p.p.)
   - 2 eliminações: $P = 1/3 = 33{,}3\%$ (+13,3 p.p.)
   - 3 eliminações (**Par Gêmeo**): $P = 1/2 = 50{,}0\%$ (+30,0 p.p.)
2. **Desempate Assintótico no Par Gêmeo ($50\% \rightarrow 65\text{–}75\%$):**
   - Quando restam 2 alternativas, o examinador da FCC não sorteia a errada ao acaso: ele constrói o **distrator principal** trocando um único operador lógico, prazo, sujeito ou competência da alternativa correta. Identificar a **assinatura de construção do item** permite quebrar a simetria de 50/50.

## 2. Taxonomia de Distratores da FCC no Seu Cofre

Cruzando o script `PY/risco-heading.py` (que já separa seus erros em `LITERAL` vs. `TROCADO`) com os seus registros recentes em `Erradas/` e `Claude/`, a FCC opera com 4 arquétipos de engenharia de alternativas:

| Arquétipo de Distrator FCC | Como o Examinador Constrói | Exemplo Real no Seu Cofre | Heurística de Desempate (Chute Técnico) |
| :--- | :--- | :--- | :--- |
| **1. Par Gêmeo (Contraste Mínimo)** | Duas alternativas compartilham 80–90% da estrutura sintática e divergem exatamente na variável-alvo (ex.: *origem × destino*, *ostensivo × participante*, *10% × 20%*). | **LC 192/2022 (Combustíveis):** derivado de petróleo vai ao *consumo*, não derivado a não contribuinte fica na *origem* (`Claude - P2 - LTE RS`, 28/10). | Se duas alternativas formam um par mínimo oposto e as outras três tratam de elementos periféricos, **a probabilidade a posteriori de o gabarito estar dentro do par gêmeo supera 80%**. Concentre a decisão exclusivamente no eixo que diferencia as duas. |
| **2. Inversão de Condição / Restritor Absoluto (`TROCADO`)** | Insere operadores restritivos absolutos (*"em qualquer hipótese"*, *"exclusivamente"*, *"só se inscrito em dívida ativa"*, *"independe de lei complementar"*) onde a lei traz condição ou exceção. | **Simples Nacional (LC 123):** dizer que débito só veda a opção *"se inscrito em dívida ativa"* ou **ISS Guarulhos Q62:** *"impede certidão em qualquer hipótese"*. | Em questões de Direito Tributário, Constitucional, Administrativo e LTE da FCC, alternativas com restritores absolutos sem âncora literal expressa (como o rol taxativo do CTN) têm **probabilidade de serem distratores significativamente maior que a média**. |
| **3. Blindagem de Recurso (Assimetria de Comprimento e Ressalva)** | Para evitar anulação na fase de recursos, o examinador precisa incluir a ressalva legal ou a condição exata (*"salvo disposição em contrário"*, *"sem prejuízo do disposto..."*, *"sempre que possível"*). | **CTN art. 196:** lavratura do termo *"sempre que possível"* em livro fiscal exibido (`Claude - P2 - Direito Tributário`, 13/10). | Na dúvida entre uma assertiva seca/absoluta e uma assertiva mais longa que carrega cláusula de modulação jurídica (*"salvo"*, *"observado"*, *"desde que"*), a alternativa qualificada tende a ser a cópia literal blindada pela banca. |
| **4. Distrator Numérico de "Meio de Caminho" (Exatas e Contabilidade)** | Em Contabilidade Avançada, Custos e Matemática Financeira, as 4 alternativas erradas não são números aleatórios: são os resultados exatos de **esquecer a última etapa** ou **aplicar o critério simétrico errado**. | **Custos (24/10):** rateio em partes iguais (R$ 10.000) vs. proporcional aos diretos (R$ 12.000 e R$ 8.000); **MEP (28/10):** jogar ajuste de conversão no resultado em vez do AAC no PL. | Em questões numéricas onde você não sabe fazer a conta inteira: (a) elimine o outlier isolado que não compartilha escala ou dezena com os demais; (b) valores que aparecem em "pares complementares" (ex.: R$ 12.000 e R$ 8.000 somando R$ 20.000) denunciam a base do rateio correta. |

## 3. Modelagem Estatística a Executar nas Provas do Cofre

A partir dos arquivos em `Questoes/Provas/FCC *.md` e `Erradas/ERRO *.md`, vamos rodar quatro baterias de testes estatísticos:

### 3.1. Teste de Uniformidade do Gabarito ($\chi^2$) e Dependência Sequencial (Markov)
- **Hipótese Nula ($H_0$):** a distribuição das letras `A, B, C, D, E` nas provas da FCC para Área Fiscal é uniforme ($p_A = p_B = p_C = p_D = p_E = 0{,}20$).
- **Estatística de Teste:**
  $$\chi^2 = \sum_{k \in \{A..E\}} \frac{(O_k - E_k)^2}{E_k}, \quad gl = 4$$
- **Análise Condicional por Tipo de Questão:**
  - *Questões de texto/lei seca* vs. *Questões de cálculo* (em bancas tradicionais, examinadores de exatas frequentemente evitam colocar a resposta correta na alternativa `A` para forçar o candidato a testar as alternativas seguintes quando a questão permite engenharia reversa).
  - *Matriz de Transição de 1ª Ordem $P(G_{t} \mid G_{t-1})$:* verificar a probabilidade de repetição da mesma letra em questões consecutivas ($P(G_t = k \mid G_{t-1} = k)$) para calibrar o desempate na revisão final do cartão-resposta.

### 3.2. Matriz de Confusão Pessoal (`Marquei × Gabarito`)
Utilizando os registros `**Marquei:** X · **Gabarito:** Y` já padronizados nos seus cadernos `Erradas/ERRO *.md` e no JSON do `PY/tec-erradas.py`:
- Construir a matriz $5 \times 5$ onde a linha $i$ é a letra que você marcou quando errou e a coluna $j$ é o gabarito oficial.
- **O que ela revela:**
  1. **Viés de Posição na Dúvida:** você tem preferência inconsciente por alguma letra (ex.: `B` ou `C`) quando está inseguro?
  2. **Efeito "Impaciência de Leitura" ($i < j$, ex.: Marcou `A` ou `B` quando o gabarito era `D` ou `E`):** indica que você parou na primeira alternativa plausível sem ler todas até a `E` — armadilha clássica da FCC, onde a `A` traz a regra geral incompleta e a `D`/`E` traz a regra específica aplicável ao caso do enunciado.

### 3.3. Regressão Logística de Features Estruturais da Alternativa Correta
Para cada questão $q$ das provas FCC absorvidas, extrair das 5 alternativas $k \in \{A..E\}$ o vetor de atributos $X_{q,k}$:
- $x_1$: razão entre o comprimento (em palavras/caracteres) da alternativa $k$ e a média das 5 alternativas da questão ($\text{len}_k / \overline{\text{len}}_q$).
- $x_2$: presença de marcadores restritivos absolutos (*"apenas"*, *"somente"*, *"exclusivamente"*, *"em nenhuma hipótese"*, *"jamais"*, *"independe"*).
- $x_3$: presença de marcadores de ressalva/condição legal (*"salvo"*, *"exceto"*, *"sem prejuízo"*, *"observado"*, *"desde que"*, *"ainda que"*).
- $x_4$: **similaridade média de Jaccard/cosseno** da alternativa $k$ com as outras 4 alternativas da mesma questão (mede a **centralidade no par gêmeo**: a alternativa correta costuma compartilhar mais termos com os distratores do que um distrator periférico compartilha com os demais!).

> [!tip] Insight da Centralidade Semântica ($x_4$)
> Quando o examinador cria a questão, ele parte da **alternativa correta** (o artigo da lei) e gera os distratores derivando/alterando partes dela. Por consequência, no grafo de similaridade textual entre as 5 opções `A–E`, a alternativa correta frequentemente é o **centroide** (a que tem maior sobreposição de vocabulário com as outras alternativas somadas)! Vamos testar essa hipótese diretamente nas provas da FCC em `Questoes/Provas/`.

## 4. Conexões no Cofre
- Painel central: [[Análise]]
- Próxima frente: [[02 - Previsão Bayesiana de Temas, Pesos e Valor Esperado (EV)]]
- Especificação do script: [[05 - Roadmap de Implementação em Python (PY) e Painéis]]
- Scripts existentes relacionados: `PY/risco-heading.py`, `PY/prova-questoes.py`, `PY/tec-erradas.py`

## 5. Resultados Empíricos Reais do Cofre (`PY/analise-distratores.py` — 31/10/2026)

Dados extraídos de **697 questões válidas da FCC** nas 9 provas absorvidas em `Questoes/Provas/` (SEFAZ-CE 2026, SEFAZ-GO 2026, SEFAZ-MT 2026 e SEFAZ-SP 2025) e de **724 erros reais A–E** (576 em `Erradas/ERRO *.md` + 148 em `Questoes/Aula/*.md`).

### 5.1. Distribuição de Gabaritos e Anti-Repetição Sequencial (Markov)

| Letra | Geral FCC ($n=697$) | Textual / Caso ($n=520$) | Itens Romanos ($n=36$) | Cálculo / Contábil ($n=141$) |
| :---: | :---: | :---: | :---: | :---: |
| **A** | 127 (18,2%) | 94 (18,1%) | 6 (16,7%) | 27 (19,1%) |
| **B** | 145 (20,8%) | 112 (21,5%) | 7 (19,4%) | 26 (18,4%) |
| **C** | **155 (22,2%)** | **113 (21,7%)** | **11 (30,6%)** | **31 (22,0%)** |
| **D** | 139 (19,9%) | 108 (20,8%) | 4 (11,1%) | 27 (19,1%) |
| **E** | 131 (18,8%) | 93 (17,9%) | 8 (22,2%) | 30 (21,3%) |
| **Teste $\chi^2$** | $\chi^2 = 3{,}58$ ($p = 0{,}466$) | $\chi^2 = 3{,}67$ ($p = 0{,}45$) | $\chi^2 = 3{,}72$ ($p = 0{,}44$) | $\chi^2 = 0{,}67$ ($p = 0{,}96$) |

> [!important] Descoberta 1: Forte Anti-Repetição Sequencial na FCC ($10{,}3\%$ vs. $20{,}0\%$)
> Embora a distribuição marginal global seja equilibrada (leve liderança da letra **C** com **22,2%** e de **C = 30,6%** em itens romanos), na cadeia de Markov de 1ª ordem ($n = 672$ pares consecutivos $Q_t \to Q_{t+1}$) **a probabilidade de a FCC repetir a mesma letra na questão imediatamente seguinte é de apenas $10{,}3\%$ (69/672)** — quase metade do acaso uniforme ($20{,}0\%$).
> - **Regra prática de desempate no cartão-resposta:** se você cravou com certeza a letra da questão $Q_{t-1}$ e a da $Q_{t+1}$, evite chutar essas mesmas letras na questão intermediária $Q_t$.

### 5.2. Assimetria de Comprimento, Centroide e Par Gêmeo ($n = 661$)

| Métrica Estrutural | Valor Medido na FCC | Piso do Acaso | Ganho Relativo |
| :--- | :---: | :---: | :---: |
| **Alternativa mais longa da questão é o gabarito** | **25,9%** (171,5 / 661) | 20,0% | **+29,5%** |
| **Alternativa mais curta da questão é o gabarito** | **16,7%** (110,5 / 661) | 20,0% | **-16,5%** |
| **Alternativa Centroide (maior sobreposição vocabular) é o gabarito** | **23,6%** (126,1 / 534) | 20,0% | **+18,0%** |
| **Gabarito está dentro do Par Gêmeo ($\text{Jaccard} \ge 45\%$, $n=131$)** | **58,8%** (77 / 131) | 40,0% (2 em 5) | **+18,8 p.p.** |

### 5.3. Probabilidade Empírica de Acerto por Gatilho Lexical ($n = 516$ questões textuais de comando "correta")

> [!warning] Revisão estatística de 31/10/2026
> A versão anterior desta tabela rotulava como "armadilha" toda taxa abaixo de 17%, sem teste e sem tamanho mínimo (chegou a chamar 0/4 de "armadilha extrema" e 1/3 de "blindagem"). Refeito com teste binomial exato contra 20%, rótulo só com $n \ge 20$ e $p < 0{,}05$. Os comandos "INCORRETA/EXCETO" (onde o gabarito é a afirmação falsa e o sinal das palavras se inverte) foram separados: são só 4 questões, então a tabela é dos itens de comando "correta".

| Termo / Operador na Alternativa | Corretas / Total | Taxa | $p$ (binomial vs. 20%) | Diagnóstico |
| :--- | :---: | :---: | :---: | :--- |
| **Qualquer restritivo/absoluto** (agregado abaixo) | **35 / 277** | **12,6%** | **0,002** | ⚠️ **Armadilha** (o único sinal robusto do grupo) |
| `obrigatoriamente` / `sempre` | 2 / 28 | 7,1% | 0,10 | não difere do acaso sozinho |
| `somente` | 4 / 38 | 10,5% | 0,22 | não difere do acaso sozinho |
| `vedado` / `proibido` | 5 / 46 | 10,9% | 0,14 | não difere do acaso sozinho |
| `apenas` *(fora de "I e II, apenas")* | 16 / 115 | 13,9% | 0,13 | não difere do acaso sozinho |
| `exclusivamente` | 6 / 38 | 15,8% | 0,69 | não difere do acaso |
| `independe` / `independentemente` | 5 / 27 | 18,5% | 1,00 | neutro |
| `em nenhuma hipótese` / `jamais` / `nunca` | 0 / 4 | 0,0% | 1,00 | inconclusivo ($n$ pequeno) |
| **Qualquer ressalva/modulação** (agregado) | 51 / 249 | 20,5% | 0,87 | neutro |
| `ainda que` / `mesmo que` | 7 / 50 | 14,0% | 0,38 | não difere do acaso |
| `desde que` / `contanto que` | 9 / 65 | 13,8% | 0,28 | não difere do acaso |
| `salvo` / `exceto` / `ressalvado` | 10 / 46 | 21,7% | 0,72 | neutro |
| `poderá` / `poderão` *(faculdade legal)* | 16 / 65 | 24,6% | 0,35 | neutro |
| `sem prejuízo` | 1 / 3 | 33,3% | 0,49 | inconclusivo ($n$ pequeno) |
| `observado` / `nos termos` / `na forma` | 15 / 40 | **37,5%** | **0,009** | ✅ **Blindagem literal** |

**Leitura correta:** "palavra absoluta na alternativa" é sinal fraco de distrator **em conjunto** (12,6% contra 20%), mas nenhuma palavra isolada tem amostra para virar regra; `ainda que` e `desde que` não são armadilha. A remissão à lei (`nos termos`, `observado`) é o único sinal favorável que se sustenta.

### 5.4. Sua Matriz de Confusão Pessoal (`Marquei × Gabarito`, $n = 724$ erros)

| Marquei $\backslash$ Gabarito | **A** | **B** | **C** | **D** | **E** | **Total Marquei** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **A** | — | **74** | 52 | 41 | 18 | **185 (25,6%)** |
| **B** | 44 | — | 41 | 33 | 18 | **136 (18,8%)** |
| **C** | 31 | 41 | — | 31 | **60** | **163 (22,5%)** |
| **D** | 21 | 45 | 51 | — | 20 | **137 (18,9%)** |
| **E** | 13 | 10 | **67** | 13 | — | **103 (14,2%)** |
| **Total Gabarito** | **109 (15,1%)** | **170 (23,5%)** | **211 (29,1%)** | **118 (16,3%)** | **116 (16,0%)** | **724 (100%)** |

> [!warning] Diagnóstico Comportamental da Matriz de Confusão (revisado em 31/10/2026, 742 erros)
> A versão anterior comparava com "acaso de 50%" e com a fatia de cada letra entre os gabaritos errados, o que não é a base certa. Refeito com o acaso **dado o gabarito de cada erro** (o erro cai numa das 4 outras letras com 1/4):
> 1. **Ímã da `(A)` existe, mas é moderado:** você marca `A` em 25,7% dos erros, contra 21,3% esperados ($p = 0{,}003$). A `E` é **evitada** (14,4% contra 20,9%, $p < 0{,}001$) e a `C` é marcada a mais (23,0% contra 17,9%, $p < 0{,}001$).
> 2. **Parada precoce é pequena:** 53,9% dos erros caem em letra anterior ao gabarito, contra 48,9% esperados ($p < 0{,}001$): efeito real de ~5 p.p., não uma regra para "nunca marcar A".
> 3. **"Ponto cego na C" não pode ser afirmado com estes dados:** a coluna Total Gabarito mostra onde caem os erros, não a taxa de erro por letra (os cadernos do TEC só gravam os erros). Na `/aula`, único lugar com denominador, gabarito C tem 35,2% de erro contra 28,6% de média ($p = 0{,}07$, não significativo), e esses gabaritos foram escolhidos pelo Claude, não pela FCC.
> 4. **Regra prática que sobra:** antes de marcar `A`, leia até a `E`; a confusão `C ↔ E` (67 e 64 casos) merece o quadro de confronto.
