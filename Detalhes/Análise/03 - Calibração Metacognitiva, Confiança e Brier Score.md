---
tipo: analise-quantitativa
frente: "3. Calibração Metacognitiva e Confiança"
banca: FCC
status: modelagem-iniciada
script_alvo: "PY/analise-calibracao.py"
criado: 2026-10-31
tags:
  - estudo/controle
  - banca/fcc
---

# 03 - Calibração Metacognitiva, Confiança e Brier Score

Modelagem da relação entre **confiança subjetiva declarada** e **acerto objetivo**, expandindo o mecanismo implementado em 27/10/2026 nos logs de `Questoes/Aula/*.md` e na função `calibracao()` de `PY/aula-fila.py --calibracao`.

> [!abstract] Por que Medir Confiança no Estudo para a FCC?
> Dois erros na mesma questão não têm o mesmo custo cognitivo nem a mesma causa:
> - **Erro com Dúvida (`?` + ❌):** é uma **lacuna consciente** (*known unknown*). Na prova, você sabe que não sabe, gasta tempo tentando eliminar alternativas e busca pistas estruturais.
> - **Erro com Certeza (`!` + ❌ — Ilusão de Saber):** é uma **armadilha internalizada** (*unknown unknown*). Na prova, você marca o distrator da FCC em 20 segundos, não revisa a questão e entrega o ponto de bandeja.

## 1. Como o Seu Cofre já Coleta Confiança Hoje

Na skill `/aula` e `/revisao`, cada resposta nos lotes de treino pode carregar uma marca na coluna `Conf` de `Questoes/Aula/AAAA-MM-DD.md`:
- `!` (**Certeza**): você afirma dominar a regra e não ter dúvida entre alternativas.
- *(vazio)* (**Confiança Padrão / Moderada**): resolução normal sem marcação extrema.
- `?` (**Chute / Dúvida**): você ficou em dúvida entre duas ou mais alternativas.

Hoje, `PY/aula-fila.py --calibracao` agrupa essas três faixas e destaca:
1. **Ilusão de saber (`!` + `errada` ou `certa-motivo-errado`):** ganha peso 5 na prioridade do baralho de véspera.
2. **Acerto frágil (`?` + `certa`):** pede confirmação com outro ângulo (`definição`, `caso prático`, `exceção`, `comparação`, `sequência`).

## 2. Métricas Formais de Calibração para Implementar

Para transformar os logs de `Questoes/Aula/` num termômetro psicométrico por matéria, mapeamos cada nível de confiança $k \in \{\text{?}, \text{vazio}, \text{!}\}$ a uma probabilidade subjetiva de acerto $p_i$ (ex.: $p_{\text{!}} = 0{,}92$, $p_{\text{vazio}} = 0{,}75$, $p_{\text{?}} = 0{,}45$) e seja $y_i \in \{0, 1\}$ o resultado real ($1$ só quando `res == "certa"`, tratando `certa-motivo-errado` como $y_i = 0$ na calibração de domínio!).

### 2.1. Brier Score ($\text{BS}$) e Decomposição de Murphy
O **Brier Score** mede o erro quadrático médio das suas probabilidades subjetivas (quanto menor, mais calibrado você está; $\text{BS} = 0$ é calibração perfeita):

$$\text{BS} = \frac{1}{N} \sum_{i=1}^{N} (p_i - y_i)^2$$

Pela **Decomposição de Murphy (1973)**, com $K$ categorias de confiança ($k = 1, \dots, K$), onde $N_k$ é o número de questões respondidas na categoria $k$, $p_k$ é a confiança associada, $\bar{y}_k$ é a taxa real de acerto naquela categoria e $\bar{y}$ é a sua taxa geral de acerto:

$$\text{BS} = \underbrace{\frac{1}{N} \sum_{k=1}^{K} N_k (p_k - \bar{y}_k)^2}_{\text{REL (Descalibração / Overconfidence)}} - \underbrace{\frac{1}{N} \sum_{k=1}^{K} N_k (\bar{y}_k - \bar{y})^2}_{\text{RES (Resolução Metacognitiva)}} + \underbrace{\bar{y}(1 - \bar{y})}_{\text{UNC (Incerteza Base)}}$$

- **$\text{REL}$ (*Reliability / Descalibração* — queremos minimizar para $0$):** mede o quão distante o seu acerto real $\bar{y}_k$ está da confiança que você sente $p_k$. Se em Direito Empresarial ou LTE você marca `!` (esperando $\sim 90\%$) e acerta $65\%$, o seu $\text{REL}$ dispara (**excesso de confiança / cegueira para exceções da FCC**).
- **$\text{RES}$ (*Resolution* — queremos maximizar):** mede a sua capacidade de **separar o que você sabe do que você não sabe**. Uma resolução alta significa que quando você marca `!` você acerta $\sim 95\%$, e quando marca `?` você realmente estava num terreno perigoso ($\sim 40\%$).

### 2.2. Taxa de Ilusão de Saber ($\text{TIS}$) e Taxa de Subconfiança ($\text{TSC}$) por Matéria
Para cada nota $d$ de `MATERIAS/`:
- **Taxa de Ilusão de Saber ($\text{TIS}_d$):**
  $$\text{TIS}_d = P(Y = 0 \mid \text{Conf} = \text{!}, \, \text{Matéria} = d) = \frac{\#(\text{! e Erro em } d)}{\#(\text{! em } d)}$$
  *Meta operacional:* $\text{TIS}_d < 8\%$. Qualquer matéria com $\text{TIS}_d > 15\%$ indica que os resumos ou a leitura estão gerando **falsa fluência** (você reconhece o tema, mas cai na troca de detalhe da FCC — ex.: *sociedade em conta de participação*, *MEP no PL*, *LC 192 origem × destino*).
- **Índice de Discriminação Metacognitiva ($\Delta_{\text{meta}}$):**
  $$\Delta_{\text{meta}}(d) = P(Y = 1 \mid \text{!}, d) - P(Y = 1 \mid \text{?}, d)$$

## 3. Evolução Proposta: Separar Chute Binário (`?2`) de Chute Aberto (`?`)

Para conectar a **Frente 03 (Confiança)** com a **Frente 01 (Engenharia de Distratores)** sem criar atrito na digitação durante a `/aula`:

| Marca na `/aula` | Significado Operacional | Piso Aleatório ($P_{\text{acaso}}$) | O que Medimos com Isso |
| :--- | :--- | :---: | :--- |
| `1 B!` | Certeza na alternativa `B` | — | **Ilusão de saber** se errar (`TIS`) |
| `1 B?2` *(ou `1 B/D?`)* | Dúvida restrita entre **2 alternativas** (Par Gêmeo identificado) | **$50{,}0\%$** | **Alfa de Desempate ($\alpha_{\text{par}} = \bar{y}_{?2} - 0{,}50$):** mede se a sua escolha final entre as duas finalistas bate uma moeda justa ou se a pegadinha da FCC está te atraindo sistematicamente ($\bar{y}_{?2} < 50\%$) |
| `1 B?` | Chute aberto (3 a 5 alternativas vivas) | **$20{,}0\% \text{ a } 33{,}3\%$** | **Alfa de Eliminação Geral ($\alpha_{\text{chute}} = \bar{y}_{?} - 0{,}25$)** |

> [!example] Regra de Ouro do Alfa Negativo ($\alpha_{\text{par}} < 0$)
> Na psicometria de provas de alto nível, quando um candidato preparado fica entre 2 alternativas (`B` e `D`) num tópico específico e acerta **menos de 50%** das vezes (ex.: acerta apenas 30% nos pares gêmeos de *Competência Constitucional* ou *Prazos do PAF*), isso prova que o seu modelo mental daquele tópico contém exatamente o **viés que o examinador usou para desenhar o distrator**. Identificar onde $\alpha_{\text{par}} < 0$ permite corrigir o gatilho mental de desempate!

## 4. Conexões no Cofre
- Painel central: [[Análise]]
- Frente anterior: [[02 - Previsão Bayesiana de Temas, Pesos e Valor Esperado (EV)]]
- Próxima frente: [[04 - Correlação no Grafo, Dependência Local e Fadiga por Slot]]
- Script atual de base: `PY/aula-fila.py` (`calibracao()`), logs em `Questoes/Aula/`

## 5. Resultados Empíricos Reais do Cofre (`PY/analise-calibracao.py` — 31/10/2026)

Dados extraídos de **576 itens treinados** em `Questoes/Aula/*.md` (foco SEFAZ-RS, excluindo `LTM ISS SANTOS`), sendo **92 itens com marcação explícita de confiança (`!` ou `?`)**.

### 5.1. Curva de Calibração e Decomposição de Murphy (atualizada em 31/10/2026, 612 itens, 120 marcados)

> [!warning] Revisão estatística de 31/10/2026
> - **O Brier depende de uma suposição.** Você marca `!` ou `?`, não uma probabilidade. O script atribui 90% ao `!` e 35% ao `?`; o BS, o REL e o ECE mudam se essas probabilidades mudarem. Só a **RES** (quanto o `!` separa do `?`) é medida pura dos seus dados.
> - **Amostras pequenas ganharam intervalo de confiança** (Wilson 95%). Taxa com $n < 20$ é indício, não regra.
> - A primeira versão foi escrita às 07:23 com 576 itens; os números abaixo já incluem a `/revisao` de 31/10.

| Faixa de Confiança | Acertos / Total | Taxa Real | Taxa de Erro | Probabilidade suposta pelo script | Diagnóstico |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Certeza (`!`)** | 57 / 60 | **95,0%** | **5,0%** (TIS; IC95 2–14%) | 90% | ✅ Certeza confiável |
| **Sem marca (Padrão)** | 341 / 492 | **69,3%** | 30,7% | 75% | ⚪ Levemente abaixo do suposto |
| **Chute / Dúvida (`?`)** | 32 / 60 | **53,3%** | 46,7% | 35% | ✅ Bem acima do acaso de 20% (seu `?` costuma ser dúvida entre duas) |

- **Resolução ($\text{RES}$, não depende da suposição):** `0,0434` — o `!` acerta **+41,7 p.p.** a mais que o `?`. É o dado mais sólido desta nota: sua marca de confiança informa.
- **Brier ($\text{BS}$) `0,1662`, $\text{REL}$ `0,0181`, ECE 11,7%:** valem só para as probabilidades supostas acima.

### 5.2. Onde Nascem as Ilusões de Saber (3 casos)

Cruzando a marca de certeza (`!`) com o **ângulo de cobrança** da questão na `/aula`:

| Ângulo de Cobrança | Acerto Geral | Acerto com Certeza (`!`) | Ilusões de Saber (`!` + ❌) | Acerto na Dúvida (`?`) |
| :--- | :---: | :---: | :---: | :---: |
| **`definição`** | 107 / 142 (75,4%) | 22 / 22 (100%) | 0 / 22 (IC95 0–15%) | 18 / 29 (62,1%) |
| **`caso prático`** | 95 / 123 (77,2%) | 16 / 16 (100%) | 0 / 16 (IC95 0–19%, $n<20$) | 7 / 16 (43,8%) |
| **`comparação`** | 57 / 84 (67,9%) | 13 / 13 (100%) | 0 / 13 (IC95 0–23%, $n<20$) | 5 / 11 (45,5%) |
| **`exceção`** | 43 / 59 (72,9%) | 6 / 9 (67%) | 🚨 **3 / 9 (33%; IC95 12–65%, $n<20$)** | 2 / 4 (50,0%) |
| **`sequência`** | 6 / 10 (60,0%) | — | — | — |

> [!danger] Achado (revisado): as ilusões se concentram em `exceção`, mas são só 3
> As 3 ilusões de saber caíram em `exceção`, contra 0 em 51 certezas dos outros ângulos. O teste exato de Fisher dá $p = 0{,}0025$: dificilmente é acaso. Mas são **3 eventos**, e a taxa de 33% tem intervalo de 12% a 65%. A versão anterior falava em "42,9%" e "mora exclusivamente": com os 2 acertos de exceção com `!` de 31/10, já caiu para 33%.
> **Uso prático:** em item de exceção ou ressalva, confira o quadro de confronto antes de marcar `!`. É hipótese forte a confirmar, não lei: reavalie quando houver 10+ ilusões registradas.

### 5.3. Calibração por Matéria (Itens Marcados)

| Matéria | Acerto Geral `/aula` | Certeza (`!`) | Ilusões (`TIS`) | Chute / Dúvida (`?`) |
| :--- | :---: | :---: | :---: | :---: |
| `P2 - Legislação Tributária Estadual (RS)` | 68 / 95 (72%) | 22 / 23 (96%) | 1 (4%) | **7 / 21 (33%)** *(chute abaixo de 50%)* |
| `P2 - Direito Tributário` | 67 / 89 (75%) | 4 / 5 (80%) | 1 (20%) | 2 / 3 (67%) |
| `P2 - Contabilidade Avançada e de Custos` | 21 / 33 (64%) | 4 / 5 (80%) | 1 (20%) | 0 / 1 (0%) |
| `P1 - Auditoria` | 21 / 33 (64%) | 6 / 6 (100%) | 0 (0%) | 2 / 3 (67%) |
| `P1 - Macro Economia` | 16 / 18 (89%) | 5 / 5 (100%) | 0 (0%) | 7 / 9 (78%) |
| `P1 - Direito Empresarial` | 4 / 7 (57%) | 2 / 2 (100%) | 0 (0%) | 1 / 3 (33%) |
