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

### 5.1. Curva de Calibração e Decomposição de Murphy

| Faixa de Confiança | Acertos / Total | Taxa Real ($\bar{y}_k$) | Taxa de Erro | Confiança de Referência ($p_k$) | Diagnóstico |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Certeza (`!`)** | 46 / 49 | **93,9%** | **6,1%** (TIS) | ~90,0% | ✅ Excelente calibração (abaixo do teto de 8% de ilusão) |
| **Sem marca (Padrão)** | 335 / 484 | **69,2%** | 30,8% | ~75,0% | ⚪ Consistente com o patamar de prova (72,5%) |
| **Chute / Dúvida (`?`)** | 22 / 43 | **51,2%** | 48,8% | ~35,0% | ✅ **+31,2 p.p. acima do acaso (20%)** e **+1,2 p.p. acima do piso de Par Gêmeo (50%)** |

- **Brier Score ($\text{BS}$ nos itens marcados):** `0,1604`
  - **$\text{REL}$ (Descalibração):** `0,0130` (muito baixo — você não sofre de excesso de confiança generalizado).
  - **$\text{RES}$ (Resolução Metacognitiva):** `0,0454` (discriminação metacognitiva $\Delta_{\text{meta}} = 93{,}9\% - 51{,}2\% = +42{,}7\text{ p.p.}$).
  - **$\text{UNC}$ (Incerteza Base):** `0,1928`.

### 5.2. Descoberta Crítica: Onde Nascem 100% das Suas "Ilusões de Saber"

Cruzando a marca de certeza (`!`) com o **ângulo de cobrança** da questão na `/aula`:

| Ângulo de Cobrança | Acerto Geral | Acerto com Certeza (`!`) | Ilusões de Saber (`!` + ❌) | Acerto na Dúvida (`?`) |
| :--- | :---: | :---: | :---: | :---: |
| **`definição`** | 93 / 124 (75,0%) | **18 / 18 (100%)** | **0 / 18 (0,0%)** | 12 / 20 (60,0%) |
| **`caso prático`** | 91 / 115 (79,1%) | **14 / 14 (100%)** | **0 / 14 (0,0%)** | 6 / 12 (50,0%) |
| **`comparação`** | 51 / 77 (66,2%) | **10 / 10 (100%)** | **0 / 10 (0,0%)** | 3 / 8 (37,5%) |
| **`exceção`** | 40 / 56 (71,4%) | **4 / 7 (57,1%)** | 🚨 **3 / 7 (42,9%)** | 1 / 3 (33,3%) |
| **`sequência`** | 6 / 10 (60,0%) | — | — | — |

> [!danger] Achado Central: A Cegueira de Certeza mora exclusivamente no ângulo `exceção`
> Nos ângulos de `definição`, `caso prático` e `comparação`, a sua marca de certeza (`!`) teve **100% de aproveitamento (42 acertos em 42 itens)**.
> Porém, quando a questão cobra uma **`exceção`**, a sua certeza (`!`) falha em **42,9% das vezes (3 erros em 7 certezas)**! Isso acontece porque o cérebro reconhece a regra geral com fluência imediata, dispara o sinal de certeza (`!`) e ignora a ressalva específica (ex.: *Livros contábeis — Razão facultativo na legislação comercial mas obrigatório no IRPJ*; *LC 123 — crédito pelo destino vs. âmbito interestadual*; *Lei 6.537/73 — desistência da impugnação*).

### 5.3. Calibração por Matéria (Itens Marcados)

| Matéria | Acerto Geral `/aula` | Certeza (`!`) | Ilusões (`TIS`) | Chute / Dúvida (`?`) |
| :--- | :---: | :---: | :---: | :---: |
| `P2 - Legislação Tributária Estadual (RS)` | 68 / 95 (72%) | 22 / 23 (96%) | 1 (4%) | **7 / 21 (33%)** *(chute abaixo de 50%)* |
| `P2 - Direito Tributário` | 67 / 89 (75%) | 4 / 5 (80%) | 1 (20%) | 2 / 3 (67%) |
| `P2 - Contabilidade Avançada e de Custos` | 21 / 33 (64%) | 4 / 5 (80%) | 1 (20%) | 0 / 1 (0%) |
| `P1 - Auditoria` | 21 / 33 (64%) | 6 / 6 (100%) | 0 (0%) | 2 / 3 (67%) |
| `P1 - Macro Economia` | 16 / 18 (89%) | 5 / 5 (100%) | 0 (0%) | 7 / 9 (78%) |
| `P1 - Direito Empresarial` | 4 / 7 (57%) | 2 / 2 (100%) | 0 (0%) | 1 / 3 (33%) |
