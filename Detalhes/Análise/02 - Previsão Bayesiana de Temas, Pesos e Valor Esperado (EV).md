---
tipo: analise-quantitativa
frente: "2. Previsão de Temas, Pesos e Valor Esperado (EV)"
banca: FCC
status: modelagem-iniciada
script_alvo: "PY/analise-ev.py"
criado: 2026-10-31
tags:
  - estudo/controle
  - planejamento
  - banca/fcc
---

# 02 - Previsão Bayesiana de Temas, Pesos e Valor Esperado (EV)

Modelagem quantitativa para prever a probabilidade de cobrança de cada tópico/heading na **[[SEFAZ RS|SEFAZ-RS (FCC)]]** e calcular o **Valor Esperado Marginal de Pontos por Hora de Estudo ($\text{EV}/\text{h}$)**, evoluindo a arquitetura atual de `PY/fechamento-semana.py`, `PY/plano-dia.py`, `PY/provas-recorrencia.py` e [[Ganho potencial]].

> [!abstract] O Gargalo Atual que esta Modelagem Resolve
> Hoje o painel [[Ganho potencial]] olha apenas para os últimos 30 dias de `Questoes/Diario/` (ignorando as provas FCC de outros estados resolvidas em [[Leitura de provas anteriores]]; na revisão de 31/10 ficou claro que isso não piora a previsão: ver seção 6), enquanto o `[prova:: N]` de `PY/provas-recorrencia.py` soma todas as provas com peso igual (sem diferenciar uma prova FCC de 2026 de outra banca ou ano). O modelo Bayesiano abaixo funde essas três fontes numa única distribuição de probabilidade.

## 1. Previsão da Probabilidade de Cobrança do Tópico ($P(\text{Cair}_{d,h})$)

Seja $d$ uma disciplina (nota de `MATERIAS/` ou `SEFAZ RS/`) e $h \in \{1, \dots, H_d\}$ um subtópico/heading dentro dela. Queremos estimar a probabilidade $\pi_{d,h}$ de uma questão da disciplina $d$ na prova da FCC cobrar o heading $h$.

### 1.1. Prior Informado (Checklist VINTEUM) + Verossimilhança das Provas FCC (Dirichlet-Multinomial)
1. **Prior ($\alpha_{d,h}^{(0)}$):** vem do `[peso:: w_{d,h}]` do Checklist por Importância (VINTEUM) da nota, renormalizado para somar 1 dentro da matéria ($\tilde{w}_{d,h} = \frac{w_{d,h}}{\sum_j w_{d,j}}$), escalado por uma força de crença a priori $M_0$ (ex.: $M_0 = 20$ questões equivalentes):
   $$\alpha_{d,h}^{(0)} = M_0 \cdot \tilde{w}_{d,h}$$
2. **Verossimilhança Ponderada por Recorrência e Recência ($c_{d,h}$):** cada questão em `Questoes/Provas/` que cobrou o heading $h$ recebe um peso composto $\omega_p = \omega_{\text{banca}}(p) \cdot e^{-\lambda (2026 - \text{ano}_p)}$:
   - $\omega_{\text{banca}} = 1{,}0$ para provas **FCC de Fisco Estadual recente** (**SEFAZ-CE 2026**, **SEFAZ-GO 2026**, **SEFAZ-MT 2026**, **SEFAZ-SP 2025**).
   - $\omega_{\text{banca}} = 0{,}25$ para provas de outras bancas (ex.: IBAM em matérias comuns, ou Cebraspe RS 2018 na estrutura de LTE-RS).
3. **Probabilidade a Posteriori de Cobrança ($\hat{\pi}_{d,h}$):**
   $$\hat{\pi}_{d,h} = \frac{\alpha_{d,h}^{(0)} + c_{d,h}}{\sum_{j=1}^{H_d} \left(\alpha_{d,j}^{(0)} + c_{d,j}\right)}$$

Se a disciplina $d$ tem expectativa de $Q_d$ questões na prova (ex.: $Q_{\text{LTE}} = 20$, $Q_{\text{Cont.Av}} = 20$, $Q_{\text{DT}} = 20$ no Cenário A de [[SEFAZ RS]]), o **número esperado de questões** do heading $h$ na prova é:

$$\mathbb{E}[Q_{d,h}] = Q_d \cdot \hat{\pi}_{d,h}$$

## 2. Estimativa Bayesiana do Seu Domínio Real ($\hat{\theta}_{d,h}$)

No `PY/fechamento-semana.py`, você já usa a ideia de *Empirical Bayes Shrinkage* com `K_BLOCO = 60` e `K_NOTA = 30`. Podemos formalizá-la no nível do **heading/tópico** usando um modelo conjugado **Beta-Binomial** que integra três camadas de evidência:

$$\hat{\theta}_{d,h} = \frac{K_0 \cdot \bar{\theta}_d + a_{d,h}^{\text{provas}} + \eta \cdot a_{d,h}^{\text{diario/aula}}}{K_0 + n_{d,h}^{\text{provas}} + \eta \cdot n_{d,h}^{\text{diario/aula}}}$$

Onde:
- $\bar{\theta}_d$: sua taxa de acerto estrutural na matéria $d$ medida nas **3 provas reais da FCC** ([[Leitura de provas anteriores]]: ex. $\bar{\theta}_{\text{LTE}} \approx 0{,}55$, $\bar{\theta}_{\text{Cont.Av}} \approx 0{,}525$, $\bar{\theta}_{\text{DT}} \approx 0{,}68$, $\bar{\theta}_{\text{Auditoria}} \approx 0{,}93$).
- $K_0$: peso de ancoragem na matéria (ex.: $K_0 = 10$ para o tópico herdar a realidade da matéria enquanto tiver poucas questões próprias).
- $(a^{\text{provas}}, n^{\text{provas}})$: acertos e total em provas reais ou simulados fechados.
- $(a^{\text{diario/aula}}, n^{\text{diario/aula}})$: acertos e questões feitas nos cadernos do TEC (`Questoes/Diario/`) e lotes da `/aula` (`Questoes/Aula/`), ponderados por um fator de desconto $\eta \in [0{,}6; 0{,}8]$ (já que o acerto em treino imediato costuma ser ligeiramente superior ao acerto sob estresse de prova real).

## 3. Alavancagem nos Dois Sistemas de Pontuação da FCC

Como documentado em [[Leitura de provas anteriores]], a FCC utiliza dois sistemas distintos nos fiscos estaduais:

### 3.1. Sistema 1: Bruto Ponderado (formato SP 2025 / MT 2025)
$$\text{Nota} = \sum_{d} P_d \cdot X_d$$
Onde $P_d$ é o peso da questão no bloco ($P_{\text{Específicas}} = 2$, $P_{\text{Gerais}} = 1$). Aqui, cada acerto adicional em LTE, Direito Tributário, Contabilidade Avançada ou Fluência de Dados vale **exatamente o dobro** de um acerto no bloco geral.

### 3.2. Sistema 2: Escore Padronizado (formato CE 2026)
$$NP_b = 50 + 10 \cdot \frac{X_b - \mu_b}{\sigma_b}$$
Quando a nota padronizada é calculada por prova/disciplina ou possui corte mínimo por disciplina:
- O valor marginal de 1 questão certa a mais é proporcional a $\frac{P_b}{\sigma_b}$.
- Em provas onde a média da concorrência $\mu_b$ é baixa e a dispersão $\sigma_b$ é comprimida pela dificuldade (tipicamente **Contabilidade Avançada/Custos** e **LTE**), cada questão ganha além da média gera um salto padronizado maior do que em matérias de alta média (como Administração ou Auditoria).

## 4. A Equação Mestra de Valor Esperado por Hora ($\text{EV}/\text{h}$)

Combinando a probabilidade de queda $\mathbb{E}[Q_{d,h}]$, o peso do bloco $P_d$, a lacuna até a meta de segurança ($\theta_{\text{meta}} = 0{,}85$, ou o teto atingível $1 - c_i$) e o tempo estimado de estudo $T_{\text{ação}}$ (`MIN_ACAO` do `PY/plano-dia.py`: Ler = 20 min, Questões = 25 min, Revisar = 12 min), definimos o **Ganho Marginal Esperado por Hora** de estudar o heading $h$:

$$\text{EV}_{\text{hora}}(d, h) = \frac{60}{T_{\text{ação}}(h)} \times \underbrace{\left( Q_d \cdot \hat{\pi}_{d,h} \cdot P_d \right)}_{\text{Pontos em Jogo no Tópico}} \times \underbrace{\max\left(0, \; \theta_{\text{meta}} - \hat{\theta}_{d,h}\right)}_{\text{Lacuna Real Suavizada}} \times \underbrace{\kappa_{\text{aprendizado}}(h)}_{\text{Taxa de Conversão}}$$

### Por que essa fórmula melhora a decisão diária no Cofre?
1. **Desmascara "Sub-provas Compostas":** como você descobriu em [[Leitura de provas anteriores]], juntar *Contabilidade Geral (100%)* com *Custos (50%)* ou *Finanças Públicas (90%)* com *Economia (60%)* esconde onde você perde pontos. O cálculo por nota e heading ($\hat{\theta}_{d,h}$) impede que uma matéria forte mascare a vizinha do mesmo bloco.
2. **Corrige a Distorção de Volume Alto × Percentual Alto:** no MT, **Fluência de Dados/TI** teve 84% de acerto, mas por ter 45 questões de peso 2 ($Q_d \cdot P_d = 90$ pontos em jogo!), os 16% de erro custaram **14 pontos líquidos** (2ª maior perda da prova). Pela equação acima, o termo $Q_d \cdot \hat{\pi}_{d,h} \cdot P_d$ mantém tópicos de alto volume no topo da fila mesmo quando $\hat{\theta}$ já está em 80%.

## 5. Conexões no Cofre
- Painel central: [[Análise]]
- Frente anterior: [[01 - Psicometria, TRI e Engenharia de Distratores (FCC)]]
- Próxima frente: [[03 - Calibração Metacognitiva, Confiança e Brier Score]]
- Painéis e scripts base: [[Ganho potencial]], [[Leitura de provas anteriores]], `PY/fechamento-semana.py`, `PY/plano-dia.py`, `PY/provas-recorrencia.py`

## 6. Resultados Empíricos Reais do Cofre (`PY/analise-ev.py` — revisado em 31/10/2026)

> [!warning] Revisão estatística de 31/10/2026
> A primeira versão desta seção tinha três erros, corrigidos no script e nos números abaixo:
> 1. **"EV/hora" passava do teto.** Multiplicava o ganho de uma sessão de 12 a 25 min por 60/t, como se cada sessão fechasse a lacuna inteira de novo. O PTA RS, com 2,8 pontos em jogo, aparecia com 14 pts/h. Agora o ranking é por **pontos em jogo** (pts do tópico × lacuna até 85%), que nunca passa do que o tópico vale; o tempo da ação fica ao lado, sem dividir.
> 2. **O prior da Legislação Tributária vinha da lei de outros estados.** As provas de SP, CE e MT cobram a legislação delas, não a do RS; a LTE agora usa só o `Diario`. Finanças Públicas perdeu a "metade forte estimada" de SP (estimativa não é dado). As provas não foram **prestadas**: são provas de outros estados resolvidas no cofre.
> 3. **"O painel subestimava Contabilidade Avançada e LTE" não se confirmou.** No `PY/analise-backtest.py` (prever o acerto das 2 semanas seguintes, 44 cortes × bloco, 01/09 a 31/10), a média de 30 dias suavizada do plano errou 5,1 p.p. e o bayesiano corrigido 5,1 p.p.: **empate**. Com a LTE de outros estados, o bayesiano perdia (5,5 p.p.) e subestimava a LTE em 11 p.p. Conclusão: o modelo serve de **ranking relativo**, não substitui o Ganho potencial nem prevê nota.

Modelo **Beta-Binomial + Dirichlet-Multinomial** com 442 questões de provas FCC de outros estados (sem a LTE) e a janela de 30 dias do `Questoes/Diario/` ($\eta = 0{,}75$, $K_{\text{prior}} = 15$, $M_0 = 25$).

### 6.1. Comparativo de Blocos: Só `Diario` (30d) vs. Modelo Bayesiano

| # | Bloco | Pts | Provas FCC (outros estados) | `Diario` (30d) | $\hat{\theta}_{\text{Bayes}}$ | Ganho `Diario` | **Ganho Bayes** | Diferença |
| :-: | :--- | :-: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | Cont. Avançada e de Custos | 40 | 21 / 40 (52%) | 36q (61%) | 58,9% | 6,08 | **10,46** | +4,38 |
| 2 | Legislação Tributária | 40 | — (fora do prior) | 141q (74%) | 74,1% | 4,15 | **4,35** | +0,20 |
| 3 | Direito Tributário | 40 | 50 / 75 (67%) | 533q (78%) | 76,1% | 2,90 | **3,55** | +0,65 |
| 4 | Economia | 10 | 9 / 22 (41%) | 38q (68%) | 59,9% | 1,25 | **2,51** | +1,26 |
| 5 | Const./Adm./Civil/Penal | 12 | 27 / 45 (60%) | 360q (70%) | 68,9% | 1,69 | **1,93** | +0,24 |
| 6 | Direito Financeiro | 8 | 6 / 8 (75%) | 55q (55%) | 61,1% | 1,58 | **1,91** | +0,33 |
| 7 | Fluência de Dados | 20 | 50 / 65 (77%) | 109q (81%) | 78,4% | 1,26 | **1,33** | +0,07 |
| 8 | Finanças Públicas | 20 | 9 / 10 (90%) | 0q (—) | 79,0% | 2,00 | **1,19** | -0,81 |
| 9 | Mat. Fin./Estat./RLM | 12 | 28 / 39 (72%) | 45q (82%) | 75,8% | 0,83 | **1,11** | +0,28 |
| 10 | Cont. Geral e Pública | 10 | 30 / 35 (86%) | 277q (75%) | 76,0% | 1,02 | **0,90** | -0,12 |
| 11 | Língua Portuguesa | 10 | 40 / 50 (80%) | 72q (81%) | 79,2% | 0,70 | **0,58** | -0,12 |
| 12 | Adm. e Governança | 10 | 21 / 25 (84%) | 0q (—) | 79,4% | 1,00 | **0,56** | -0,44 |
| 13 | Auditoria | 8 | 26 / 28 (93%) | 123q (81%) | 82,6% | 0,46 | **0,19** | -0,27 |

> [!important] Como ler (revisado)
> - **Contabilidade Avançada** continua no topo pelos dois cálculos; a diferença entre eles vem das provas de outros estados (52%), que ficam abaixo do seu treino.
> - **Economia** sobe pelas provas (41% em 22 questões, amostra pequena): sinal a observar, não a seguir sozinho.
> - O ganho é **teto de pontos em jogo pela régua de 85%**, não previsão de pontos ganhos por estudar.

### 6.2. Top 15 Subtópicos por Pontos em Jogo

`Q.FCC = 0` quer dizer que a recorrência das provas não achou o heading: a posição vem só do peso VINTEUM.

| # | Matéria | Subtópico (VINTEUM / Heading) | Ação (min) | Q.FCC | $\hat{\pi}_{d,h}$ | $\hat{\theta}_{d,h}$ | **Pontos em jogo** |
| :-: | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | `Legislação Tributária Estadual (RS)` | Procedimento Tributário Administrativo e TARF (Lei 6.537/73) | `revisar` (12) | 0 | 17,5% | 48% | **2,58** |
| 2 | `Legislação Tributária Estadual (RS)` | ITCD (Lei 8.821/89 e Decreto 33.156/89) | `revisar` (12) | 0 | 27,2% | 65% | **2,16** |
| 3 | `Penal` | Crimes Praticados por Funcionário Público contra a Administração em Geral | `questoes` (25) | 0 | 25,7% | 35% | **1,54** |
| 4 | `Reforma Tributária` | Disposições Preliminares. IBS/CBS sobre Operações I | `ler` (20) | 0 | 9,8% | 48% | **1,45** |
| 5 | `Penal` | Lei nº 8.137/1990 (Crimes contra a Ordem Tributária) | `questoes` (25) | 0 | 18,6% | 25% | **1,33** |
| 6 | `Legislação Tributária Estadual (RS)` | IPVA (Lei 8.115/85 e Decreto 32.144/85) | `questoes` (25) | 0 | 14,0% | 63% | **1,23** |
| 7 | `Reforma Tributária` | Administração do IBS/CBS. Comitê Gestor | `revisar` (12) | 0 | 9,8% | 62% | **0,90** |
| 8 | `Reforma Tributária` | Comitê Gestor — LC nº 227/2026 | `questoes` (25) | 0 | 9,8% | 65% | **0,80** |
| 9 | `Fluência de Dados BD` | Aprendizado de Máquina (Machine Learning) | `questoes` (25) | 3 | 18,8% | 65% | **0,75** |
| 10 | `Direito Tributário` | Jurisprudência em Matéria Tributária | `revisar` (12) | 0 | 11,4% | 69% | **0,75** |
| 11 | `Contabilidade Avançada e de Custos` | CPC 23 — Políticas Contábeis | `questoes` (25) | 4 | 8,3% | 65% | **0,67** |
| 12 | `Reforma Tributária` | IBS/CBS sobre Operações II | `questoes` (25) | 1 | 14,3% | 74% | **0,65** |
| 13 | `Penal` | Crimes contra as Finanças Públicas | `questoes` (25) | 2 | 17,4% | 55% | **0,62** |
| 14 | `Legislação Tributária Estadual (RS)` | Taxas (Lei 8.109/85 e Lei 14.634/2014) | `questoes` (25) | 0 | 7,0% | 63% | **0,62** |
| 15 | `Reforma Tributária` | EC nº 132/2023 (geral) | `questoes` (25) | 0 | 9,8% | 70% | **0,60** |
