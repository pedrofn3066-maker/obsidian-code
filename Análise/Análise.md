---
tipo: painel
concurso: SEFAZ-RS
banca: FCC
criado: 2026-10-31
tags:
  - estudo/controle
  - planejamento
  - banca/fcc
---

# Análise Quantitativa e Psicometria Aplicada ao Cofre

<div class="botoes-painel"><a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=analise01">🔬 Atualizar Análises</a> <a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=planodia01">📅 Plano do dia</a> <a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=s1ontem01">🧠 S1 - Revisão de ontem</a> <a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=fechasemana01">📊 Fechamento da semana</a></div>

Centro de pesquisa e modelagem estatística do **nexus** para otimizar a pontuação líquida nas provas da **FCC** (foco atual: **[[SEFAZ RS|SEFAZ-RS]]**). O objetivo é transformar os dados que o cofre já coleta todos os dias (`Questoes/Provas/`, `Questoes/Diario/`, `Questoes/Aula/`, `Erradas/` e os trackers VINTEUM em `MATERIAS/`) em vantagem estatística real: **chutar melhor quando houver dúvida parcial, calibrar a confiança metacognitiva, prever os temas de maior retorno marginal e mapear correlações de erro**.

> [!info] Como Atualizar com 1 Clique
> Clique em **🔬 Atualizar Análises** acima (ou `Cmd+P` → *Execute: Atualizar Análises Quantitativas*, ou no terminal `python3 "$HOME/Documents/nexus/PY/analise-painel.py"`). O script lê todo o cofre em modo somente leitura e atualiza a seção **[[#4. Painel Vivo (Atualizado Automaticamente)]]** no fim desta nota.

## 1. Mapa das Frentes de Pesquisa e Modelagem

| # | Nota da Frente | Núcleo Teórico | Fontes de Dados no Cofre | Script em `PY/` |
| :--- | :--- | :--- | :--- | :--- |
| **01** | [[01 - Psicometria, TRI e Engenharia de Distratores (FCC)]] | Teoria Clássica dos Testes (TCT), Teoria de Resposta ao Item (TRI — 3PL) e heurísticas de eliminação em múltipla escolha (`A–E`) | `Questoes/Provas/FCC *.md` (SP, CE, GO, MT), `Erradas/ERRO *.md` e `Questoes/Aula/` | `PY/analise-distratores.py` |
| **02** | [[02 - Previsão Bayesiana de Temas, Pesos e Valor Esperado (EV)]] | Inferência Bayesiana (Beta-Binomial e Dirichlet-Multinomial), decaimento temporal e alavancagem no Escore Padronizado ($NP$) | `[peso::]`, `[dom::]` e `[prova:: N]` em `MATERIAS/`, `Questoes/Diario/`, [[Ganho potencial]] e [[Leitura de provas anteriores]] | `PY/analise-ev.py` |
| **03** | [[03 - Calibração Metacognitiva, Confiança e Brier Score]] | Metacognição, *Brier Score*, decomposição de Murphy (Resolução vs. Confiabilidade) e utilidade esperada do chute parcial | `Questoes/Aula/*.md` (marcas `!` e `?`) e `PY/aula-fila.py --calibracao` | `PY/analise-calibracao.py` |
| **04** | [[04 - Correlação no Grafo, Dependência Local e Fadiga por Slot]] | Coeficiente $\phi$ (Matthews), correlação tetracórica, difusão de risco em grafos e regressão de desempenho por janela circadiana | Pontes `[[Nota#Heading]]` (`PY/checar-pontes.py`), `erro_tipo` em [[Diagnóstico de erro]] e [[Slots (Grade Semanal)]] | `PY/analise-correlacao.py` |
| **05** | [[05 - Roadmap de Implementação em Python (PY) e Painéis]] | Arquitetura de execução, parâmetros dos modelos e comandos de terminal | Todos os scripts `PY/analise-*.py` | `PY/analise-painel.py` |

## 2. Síntese Executiva das Descobertas Empíricas no Cofre

| Frente | Principal Achado nos Dados do Cofre | Ação Tática Derivada |
| :--- | :--- | :--- |
| **[[01 - Psicometria, TRI e Engenharia de Distratores (FCC)\|01. Distratores FCC]]** | • **Anti-repetição sequencial:** a FCC só repete a mesma letra seguida em **10,3%** dos casos (acaso = 20%)<br>• **Par Gêmeo ($\text{Jaccard} \ge 45\%$):** contém o gabarito em **58,8%** das vezes (acaso = 40%)<br>• **Gatilhos:** `sempre/obrigatoriamente` (7,1%), `somente` (10,5%), `vedado` (10,9%), `apenas` (13,8%), `ainda que` (14,0%) e `desde que` (14,5%) são armadilhas; `observado / nos termos / na forma` acerta **37,5%**<br>• **Sua Matriz (`724` erros):** parada precoce na **`(A)` (25,6% dos erros)**, com pico em **`Marquei A → Gab B` (74×)** e ponto cego em **`Gab C` (29,1% dos erros)** | Nunca marcar `(A)` sem antes contrastar com `(B)` e `(C)`; em dúvida entre duas alternativas, priorizar o Par Gêmeo e desconfiar da letra repetida da questão vizinha. |
| **[[02 - Previsão Bayesiana de Temas, Pesos e Valor Esperado (EV)\|02. EV Bayesiano]]** | • O painel `Ganho potencial` de 30 dias subestimava **Contabilidade Avançada (+4,65 pts, EV real = 10,99)** e **LTE (+3,76 pts, EV real = 7,76)** por ignorar as 580 questões de provas reais da FCC<br>• **Economia** salta da 8ª para a **5ª posição** (`EV = 2,57`), enquanto **Administração** e **Auditoria** caem para o fim da fila<br>• **Top 3 Subtópicos em $\text{EV}/\text{hora}$:** *ITCD RS* (`12,51 pts/h`), *PTA RS — Lei 6.537/73* (`11,07 pts/h`) e *Administração do IBS/CBS* (`4,50 pts/h`) | Usar o `PY/analise-ev.py` no fechamento de domingo para calibrar a cota extra e o rodízio sem cair na distorção de amostras pequenas de 30 dias. |
| **[[03 - Calibração Metacognitiva, Confiança e Brier Score\|03. Calibração]]** | • **Brier Score = `0,1604`** ($\text{REL} = 0{,}0130$, $\text{RES} = 0{,}0454$)<br>• Certeza (`!`): **93,9%** (`46/49`) · Chute (`?`): **51,2%** (`22/43`, +31,2 p.p. acima do acaso)<br>• **100% das Ilusões de Saber (`!` + ❌)** ocorreram no ângulo **`exceção` (42,9% de erro quando tem certeza)**; em `definição`, `caso prático` e `comparação`, sua certeza acertou **42/42 (100%)** | Sempre que uma questão cobrar `exceção` ou ressalva legal, bloquear o impulso de marcar `!` por fluência da regra geral e checar o quadro de confronto. |
| **[[04 - Correlação no Grafo, Dependência Local e Fadiga por Slot\|04. Grafo e Fadiga]]** | • **8 pares interdisciplinares** com erro confirmado nos dois lados da ponte (ex.: *LRF em Dir. Financeiro* $\leftrightarrow$ *CASP* e *CF Orçamentos*; *Decadência/Prescrição em Tributário* $\leftrightarrow$ *Civil*)<br>• **Top Pontos Cegos por Vizinhança:** *Impostos em Espécie no DT* (`+4,05` via ITCD-RS), *Guia Prático EFD* (`+3,22` via SPED) e *Dívida Ativa CTN* (`+3,12` via Lei 6.537/73)<br>• **Fadiga semanal:** acerto no TEC cai de **77,5% na terça** para **66,0% no sábado (-11,5 p.p.)** | Puxar os headings vizinhos contaminados para a fila da `/aula` e usar o sábado para revisão guiada e baterias curtas ($\le 15$ questões), poupando leitura inédita pesada. |

## 3. Notas desta Pasta (Índice Dataview)

```dataview
TABLE WITHOUT ID
  file.link AS "Nota de Análise",
  frente AS "Frente",
  status AS "Status",
  script_alvo AS "Script / Integração"
FROM "Análise"
WHERE file.name != "Análise"
SORT file.name ASC
```

## 4. Painel Vivo (Atualizado Automaticamente)

*Gerado por `PY/analise-painel.py` em **31/10/2026 07:23**.*

### Termômetro Instantâneo do Cofre

- **Acervo FCC Analisado:** `697` questões de prova · `724` erros A–E mapeados (parada precoce: **53.6%**, letra-ímã de erro: **`A`** com `185` marcações).
- **Calibração na `/aula` (`576` itens):** *Brier Score* = **`0.1604`** ($\text{REL} = 0.0130$, $\text{RES} = 0.0454$) · Ilusão de saber (`!` + ❌): **`6.1%`** (`3/49`) · Acerto no chute (`?`): **`51.2%`** (`22/43`).
- **Top 3 Blocos por Ganho Esperado Bayesiano (580q Provas + `Diario`):** **1. Cont. Avançada e de Custos** (`10.99 pts`, $\hat{\theta}=57.5\%$) · **2. Legislação Tributária** (`7.76 pts`, $\hat{\theta}=65.6\%$) · **3. Direito Tributário** (`3.56 pts`, $\hat{\theta}=76.1\%$).

### Top 8 Subtópicos de Maior Retorno Marginal ($\text{EV}/\text{hora}$)

| # | Matéria | Subtópico | Ação | $\hat{\pi}$ (Queda) | $\hat{\theta}$ (Domínio) | **EV/hora** |
| :-: | :--- | :--- | :---: | :---: | :---: | :---: |
| 1 | `Legislação Tributária Estadual (RS)` | ITCD (Lei 8.821/89 e Decreto 33.156/89) | `revisar` | 27.2% | 62% | **12.51 pts/h** |
| 2 | `Legislação Tributária Estadual (RS)` | Procedimento Tributário Administrativo e TARF (Lei 6.537/73) | `revisar` | 17.5% | 53% | **11.07 pts/h** |
| 3 | `Reforma Tributária` | Administração do IBS/CBS. Comitê Gestor | `revisar` | 9.8% | 62% | **4.50 pts/h** |
| 4 | `Reforma Tributária` | Disposições Preliminares. IBS/CBS sobre Operações I | `ler` | 9.8% | 48% | **4.35 pts/h** |
| 5 | `Legislação Tributária Estadual (RS)` | ICMS (Lei 8.820/89 e RICMS, Decreto 37.699/97) | `questoes` | 27.2% | 69% | **4.07 pts/h** |
| 6 | `Legislação Tributária Estadual (RS)` | IPVA (Lei 8.115/85 e Decreto 32.144/85) | `questoes` | 14.0% | 56% | **3.94 pts/h** |
| 7 | `Direito Tributário` | Jurisprudência em Matéria Tributária | `revisar` | 11.4% | 69% | **3.76 pts/h** |
| 8 | `Penal` | Crimes Praticados por Funcionário Público contra a Administração em Geral | `questoes` | 25.7% | 35% | **3.70 pts/h** |

### Top 5 Pontos Cegos por Vizinhança no Grafo (`[[Nota#Heading]]`)

| # | Heading Vizinho (Pouco Testado) | Risco Herdado | Contaminado por (Ponte com Erro) |
| :-: | :--- | :---: | :--- |
| 1 | `[[P2 - Direito Tributário#Impostos Federais, Estaduais, Municipais]]` | **+4.05** | `[[P2 - Legislação Tributária Estadual (RS)#- Lei 8.821/89 e Decreto 33.156/89]]` |
| 2 | `[[P1 - Auditoria#2.1 Guia Prático da EFD-ICMS/IPI — Estrutura de Blocos e Registros]]` | **+3.22** | `[[P1 - Auditoria#1.1 Conceitos de SPED e seus Módulos]]` |
| 3 | `[[P2 - Direito Tributário#Dívida Ativa Tributária (arts. 201 a 204 do CTN)]]` | **+3.12** | `[[P2 - Legislação Tributária Estadual (RS)#- Lei 6.537/73: infrações e penalidades]]` |
| 4 | `[[P2 - Direito Tributário#Jurisprudência em Matéria Tributária]]` | **+2.22** | `[[P2 - Direito Tributário#Decadência e prescrição (arts. 173 e 174)]]` |
| 5 | `[[P1 - Auditoria#Presunção de omissão de receitas (o Bizu marca 💣 os itens mais cobrados)]]` | **+1.96** | `[[P2 - Reforma Tributária#Fiscalização: omissão de receita e presunções (art. 335)]]` |
