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
| **02** | [[02 - Previsão Bayesiana de Temas, Pesos e Valor Esperado (EV)]] | Inferência Bayesiana (Beta-Binomial e Dirichlet-Multinomial) e ranking por pontos em jogo; validação em `PY/analise-backtest.py` | `[peso::]`, `[dom::]` e `[prova:: N]` em `MATERIAS/`, `Questoes/Diario/`, [[Ganho potencial]] e [[Leitura de provas anteriores]] | `PY/analise-ev.py` |
| **03** | [[03 - Calibração Metacognitiva, Confiança e Brier Score]] | Metacognição, *Brier Score*, decomposição de Murphy (Resolução vs. Confiabilidade) e utilidade esperada do chute parcial | `Questoes/Aula/*.md` (marcas `!` e `?`) e `PY/aula-fila.py --calibracao` | `PY/analise-calibracao.py` |
| **04** | [[04 - Correlação no Grafo, Dependência Local e Fadiga por Slot]] | Coeficiente $\phi$ (Matthews), correlação tetracórica, difusão de risco em grafos e regressão de desempenho por janela circadiana | Pontes `[[Nota#Heading]]` (`PY/checar-pontes.py`), `erro_tipo` em [[Diagnóstico de erro]] e [[Slots (Grade Semanal)]] | `PY/analise-correlacao.py` |
| **05** | [[05 - Roadmap de Implementação em Python (PY) e Painéis]] | Arquitetura de execução, parâmetros dos modelos e comandos de terminal | Todos os scripts `PY/analise-*.py` | `PY/analise-painel.py` |

## 2. Síntese Executiva das Descobertas Empíricas no Cofre (revisada em 31/10/2026)

> [!warning] Revisão estatística de 31/10/2026
> A primeira versão (07:23) tinha erros de método que inflavam os achados: rótulos sem teste e com $n$ de 3 a 4, base de acaso errada na matriz pessoal, "EV/hora" acima do teto do tópico, prior da LTE vindo da lei de outros estados, erro da `/aula` contado duas vezes no grafo e "fadiga" sem controlar a matéria. Scripts e notas foram corrigidos; o que sobrou está abaixo. Toda estimativa nova de acerto passa pelo `PY/analise-backtest.py` antes de entrar no plano.

| Frente | O que se sustenta (com teste) | O que caiu | Ação |
| :--- | :--- | :--- | :--- |
| **[[01 - Psicometria, TRI e Engenharia de Distratores (FCC)\|01. Distratores FCC]]** | • A FCC repete a letra da questão anterior em **10,3%** dos casos (acaso 20,1%; $p < 0{,}001$)<br>• O gabarito está no **Par Gêmeo** em **58,8%** (acaso 40%; $p < 0{,}001$)<br>• Alternativa com palavra absoluta (qualquer do grupo) é gabarito em **12,6%** (acaso 20%; $p = 0{,}002$); `nos termos / observado` em **37,5%** ($p = 0{,}009$)<br>• Nos seus erros, você marca `A` a mais (25,7% contra 21,3% esperado) e evita `E` | • Nenhuma palavra isolada (`somente`, `vedado`, `ainda que`, `desde que`) tem amostra para ser "armadilha"<br>• "Ponto cego na C" não se sustenta (falta denominador)<br>• Parada precoce existe, mas é de ~5 p.p. | Em dúvida entre duas: prefira o Par Gêmeo e desconfie da letra da questão vizinha; leia até a `E` antes de marcar `A`. |
| **[[02 - Previsão Bayesiana de Temas, Pesos e Valor Esperado (EV)\|02. Bayesiano]]** | • Com o prior corrigido, o bayesiano **empata** com a média de 30 dias do plano no backtest (5,1 p.p. de erro nos dois)<br>• Ranking por **pontos em jogo**: PTA RS (2,6), ITCD RS (2,2), Penal/funcionário público (1,5) | • "EV/hora" (14 pts/h no PTA RS, acima dos 2,8 pts que o tópico tem em jogo)<br>• "O painel subestimava Cont. Avançada e LTE" (era o prior da lei de outros estados) | Usar como segunda opinião de ordem, não para trocar o Ganho potencial. |
| **[[03 - Calibração Metacognitiva, Confiança e Brier Score\|03. Calibração]]** | • `!` acerta **95%** (57/60) e `?` acerta **53%**: a marca separa bem (+41,7 p.p.)<br>• As 3 ilusões de saber estão em `exceção` (3/9 contra 0/51 nos outros ângulos; Fisher $p = 0{,}0025$) | • "100%/exclusivamente" e "42,9%" (são só 3 casos; hoje 33%, IC95 12–65%)<br>• Brier e REL dependem das probabilidades supostas pelo script | Em item de exceção, confira o quadro de confronto antes de marcar `!`. Reavaliar com 10+ ilusões. |
| **[[04 - Correlação no Grafo, Dependência Local e Fadiga por Slot\|04. Grafo e Fadiga]]** | • Pontos cegos (sem dupla contagem): *Dívida Ativa CTN* via Lei 6.537/73, *Impostos em espécie* via ITCD-RS, *Guia Prático da EFD* via SPED<br>• Sábado é o pior dia ajustado (−7,9 p.p.), mas $p = 0{,}08$ com 17 cadernos | • "Vale de fadiga de −11,5 p.p." (era a mistura de matérias)<br>• "Baterias curtas no sábado" (bateria longa não piora o acerto) | Puxar os vizinhos contaminados para a `/aula`; não mudar a grade por fadiga. Preencher `erro_tipo` (127 de 191 cadernos sem). |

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

*Gerado por `PY/analise-painel.py` em **01/11/2026 21:10**.*

### Termômetro Instantâneo do Cofre

- **Acervo FCC Analisado:** `697` questões de prova · `794` erros A–E mapeados (parada precoce: **54.4%**, letra-ímã de erro: **`A`** com `209` marcações).
- **Calibração na `/aula` (`769` itens):** *Brier Score* = **`0.1575`** ($\text{REL} = 0.0254$, $\text{RES} = 0.0284$) · Ilusão de saber (`!` + ❌): **`6.2%`** (`8/130`) · Acerto no chute (`?`): **`59.6%`** (`53/89`).
- **Top 3 Blocos por Ganho Esperado Bayesiano (provas FCC de outros estados + `Diario`; ranking relativo, não previsão):** **1. Cont. Avançada e de Custos** (`10.16 pts`, $\hat{\theta}=59.6\%$) · **2. Legislação Tributária** (`4.16 pts`, $\hat{\theta}=74.6\%$) · **3. Direito Tributário** (`3.47 pts`, $\hat{\theta}=76.3\%$).

### Top 8 Subtópicos por Pontos em Jogo (teto do que o tópico ainda pode render, não ganho por hora)

| # | Matéria | Subtópico | Ação | $\hat{\pi}$ (Queda) | $\hat{\theta}$ (Domínio) | min | **Em jogo** |
| :-: | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | `Legislação Tributária Estadual (RS)` | ITCD (Lei 8.821/89 e Decreto 33.156/89) | `revisar` | 27.2% | 65% | 12 | **2.15 pts** |
| 2 | `Penal` | Crimes Praticados por Funcionário Público contra a Administração em Geral | `questoes` | 25.7% | 36% | 25 | **1.50 pts** |
| 3 | `Reforma Tributária` | Disposições Preliminares. IBS/CBS sobre Operações I | `ler` | 9.8% | 48% | 20 | **1.45 pts** |
| 4 | `Penal` | Lei nº 8.137/1990 (Crimes contra a Ordem Tributária) | `questoes` | 18.6% | 26% | 25 | **1.32 pts** |
| 5 | `Legislação Tributária Estadual (RS)` | IPVA (Lei 8.115/85 e Decreto 32.144/85) | `questoes` | 14.0% | 63% | 25 | **1.21 pts** |
| 6 | `Reforma Tributária` | Administração do IBS/CBS. Comitê Gestor | `revisar` | 9.8% | 62% | 12 | **0.89 pts** |
| 7 | `Reforma Tributária` | Comitê Gestor — LC nº 227/2026 | `questoes` | 9.8% | 65% | 25 | **0.79 pts** |
| 8 | `Direito Tributário` | Jurisprudência em Matéria Tributária | `revisar` | 11.4% | 69% | 12 | **0.75 pts** |

### Top 5 Pontos Cegos por Vizinhança no Grafo (`[[Nota#Heading]]`)

| # | Heading Vizinho (Pouco Testado) | Risco Herdado | Contaminado por (Ponte com Erro) |
| :-: | :--- | :---: | :--- |
| 1 | `[[P2 - Direito Tributário#Dívida Ativa Tributária (arts. 201 a 204 do CTN)]]` | **+1.86** | `[[P2 - Legislação Tributária Estadual (RS)#- Lei 6.537/73: infrações e penalidades]]` |
| 2 | `[[P2 - Direito Tributário#Impostos Federais, Estaduais, Municipais]]` | **+1.80** | `[[P2 - Legislação Tributária Estadual (RS)#- Lei 8.821/89 e Decreto 33.156/89]]` |
| 3 | `[[P1 - Auditoria#2.1 Guia Prático da EFD-ICMS/IPI — Estrutura de Blocos e Registros]]` | **+1.54** | `[[P1 - Auditoria#1.1 Conceitos de SPED e seus Módulos]]` |
| 4 | `[[P1 - Direito Financeiro#Classificação por Fonte / Destinação de Recursos]]` | **+1.42** | `[[P1 - Direito Financeiro#Lei de Responsabilidade Fiscal (LRF) — Bloco VII (disposições, planejamento, receita, despesa)]]` |
| 5 | `[[P1 - Macro Economia#- Dívida Pública, NFSP e Tipos de Déficit Público no Brasil]]` | **+1.39** | `[[P1 - Direito Financeiro#Lei de Responsabilidade Fiscal (LRF) — Bloco VII (disposições, planejamento, receita, despesa)]]` |
