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
> Hoje o painel [[Ganho potencial]] olha apenas para os últimos 30 dias de `Questoes/Diario/` (ignorando as **580 questões reais** de fazendas estaduais registradas em [[Leitura de provas anteriores]]), enquanto o `[prova:: N]` de `PY/provas-recorrencia.py` soma todas as provas com peso igual (sem diferenciar uma prova FCC de 2026 de outra banca ou ano). O modelo Bayesiano abaixo funde essas três fontes numa única distribuição de probabilidade.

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

## 6. Resultados Empíricos Reais do Cofre (`PY/analise-ev.py` — 31/10/2026)

Execução do modelo **Beta-Binomial + Dirichlet-Multinomial** integrando as **580 questões das 3 provas reais da FCC** ([[Leitura de provas anteriores]]: SEFAZ-CE 2026, SEFAZ-MT 2025, SEFAZ-SP 2025) à janela móvel de 30 dias do `Questoes/Diario/` ($\eta = 0{,}75$, $K_{\text{prior}} = 15$, $M_0 = 25$).

### 6.1. Comparativo de Blocos: Só `Diario` (30d) vs. Modelo Bayesiano Integrado

| # | Bloco | Pts | Provas Reais FCC | `Diario` (30d) | $\hat{\theta}_{\text{Bayes}}$ | EV `Diario` | **EV Bayesiano** | Diferença ($\Delta\text{EV}$) |
| :-: | :--- | :-: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | **Cont. Avançada e de Custos** | 40 | 21 / 40 (**52%**) | 34q (59%) | **57,5%** | 6,34 | **10,99** | **+4,65 pts** 🚨 |
| **2** | **Legislação Tributária** | 40 | 40 / 75 (**53%**) | 124q (75%) | **65,6%** | 4,00 | **7,76** | **+3,76 pts** 🚨 |
| **3** | **Direito Tributário** | 40 | 50 / 75 (67%) | 518q (78%) | **76,1%** | 2,86 | **3,56** | +0,70 pts |
| **4** | **Finanças Públicas** | 20 | 13 / 18 (72%) | 0q (—) | **70,6%** | 2,00 | **2,87** | +0,87 pts |
| **5** | **Economia** | 10 | 9 / 22 (**41%**) | 38q (68%) | **59,3%** | 1,25 | **2,57** | **+1,32 pts** ⚠️ |
| **6** | **Direito Financeiro** | 8 | 6 / 8 (75%) | 55q (55%) | **60,4%** | 1,58 | **1,97** | +0,39 pts |
| **7** | **Const./Adm./Civil/Penal** | 12 | 27 / 45 (60%) | 358q (70%) | **68,7%** | 1,70 | **1,96** | +0,26 pts |
| **8** | **Fluência de Dados** | 20 | 50 / 65 (77%) | 109q (81%) | **78,1%** | 1,26 | **1,38** | +0,12 pts |
| **9** | **Mat. Fin./Estat./RLM** | 12 | 28 / 39 (72%) | 45q (82%) | **75,3%** | 0,83 | **1,17** | +0,34 pts |
| **10** | **Cont. Geral e Pública** | 10 | 30 / 35 (86%) | 277q (75%) | **75,9%** | 1,02 | **0,91** | -0,11 pts |
| **11** | **Adm. e Governança** | 10 | 21 / 25 (84%) | 0q (—) | **78,3%** | 1,00 | **0,67** | -0,33 pts ✅ |
| **12** | **Língua Portuguesa** | 10 | 40 / 50 (80%) | 72q (81%) | **78,8%** | 0,70 | **0,62** | -0,08 pts |
| **13** | **Auditoria** | 8 | 26 / 28 (**93%**) | 123q (81%) | **82,3%** | 0,46 | **0,22** | -0,24 pts ✅ |

> [!important] O Que o Modelo Bayesiano Revelou sobre o Painel Atual
> 1. **Subestimação Severa de Contabilidade Avançada (+4,65 pts) e LTE (+3,76 pts):** como você fez apenas 34 questões de Contabilidade Avançada nos últimos 30 dias, a suavização de `K_BLOCO = 60` do `PY/fechamento-semana.py` puxava o acerto de 59% para perto da média geral (~73%), escondendo metade do ganho potencial! Já em LTE, os 75% de acerto no treino recente mascaravam o piso real de 53% nas provas da FCC.
> 2. **Promoção de Economia para o Top 5 (+1,32 pts):** integrando os 41% das provas reais da FCC com os 68% do `Diario`, Economia salta da 8ª para a **5ª posição** em retorno líquido.
> 3. **Corte de Ganho Fantasma em Administração (-0,33 pts):** por estar com `0` questões nos últimos 30 dias, Administração recebia a média geral e aparentava ter `1,00` ponto de ganho; com os **84% reais nas provas da FCC**, o modelo reduz sua urgência para `0,67`.

### 6.2. Top 15 Subtópicos por Valor Esperado Marginal por Hora ($\text{EV}/\text{h}$)

| # | Matéria | Subtópico (VINTEUM / Heading) | Ação | $\hat{\pi}_{d,h}$ | $\hat{\theta}_{d,h}$ | **$\text{EV}/\text{hora}$** |
| :-: | :--- | :--- | :---: | :---: | :---: | :---: |
| **1** | `Legislação Tributária Estadual (RS)` | ITCD (Lei 8.821/89 e Decreto 33.156/89) | `revisar` (12m) | 27,2% | 62% | **12,51 pts/h** |
| **2** | `Legislação Tributária Estadual (RS)` | Procedimento Tributário Administrativo (Lei 6.537/73) | `revisar` (12m) | 17,5% | 53% | **11,07 pts/h** |
| **3** | `Reforma Tributária` | Administração do IBS/CBS e Comitê Gestor | `revisar` (12m) | 9,8% | 62% | **4,50 pts/h** |
| **4** | `Reforma Tributária` | Disposições Preliminares: IBS/CBS sobre o consumo | `ler` (20m) | 9,8% | 48% | **4,35 pts/h** |
| **5** | `Legislação Tributária Estadual (RS)` | ICMS (Lei 8.820/89 e RICMS, Decreto 37.699/97) | `questoes` (25m) | 27,2% | 69% | **4,07 pts/h** |
| **6** | `Legislação Tributária Estadual (RS)` | IPVA (Lei 8.115/85 e Decreto 32.144/86) | `questoes` (25m) | 14,0% | 56% | **3,94 pts/h** |
| **7** | `Direito Tributário` | Jurisprudência em Matéria Tributária | `revisar` (12m) | 11,4% | 69% | **3,76 pts/h** |
| **8** | `Penal` | Crimes Praticados por Funcionário Público contra a Adm. | `questoes` (25m) | 25,7% | 35% | **3,70 pts/h** |
| **9** | `Penal` | Lei nº 8.137/1990 (Crimes contra a Ordem Tributária) | `questoes` (25m) | 18,6% | 25% | **3,21 pts/h** |
| **10** | `Contabilidade Avançada e de Custos` | Demonstração de Fluxo de Caixa (DFC — CPC 03) | `revisar` (12m) | 7,7% | 66% | **2,91 pts/h** |
| **11** | `Reforma Tributária` | PAT, Distribuição e Transição do ICMS | `revisar` (12m) | 7,6% | 66% | **2,88 pts/h** |
| **12** | `CASP` | Plano de Contas Aplicado ao Setor Público (PCASP) | `revisar` (12m) | 10,8% | 39% | **2,52 pts/h** |
| **13** | `Direito Tributário` | Extinção do Crédito Tributário | `revisar` (12m) | 8,5% | 73% | **2,05 pts/h** |
| **14** | `Estatística` | Probabilidades | `revisar` (12m) | 17,3% | 66% | **1,99 pts/h** |
| **15** | `Legislação Tributária Estadual (RS)` | Taxas (Lei 8.109/85 e Lei 14.634/2014) | `questoes` (25m) | 7,0% | 56% | **1,97 pts/h** |
