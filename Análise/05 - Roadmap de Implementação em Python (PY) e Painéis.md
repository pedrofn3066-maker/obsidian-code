---
tipo: analise-quantitativa
frente: "5. Roadmap de Implementação e Protótipos"
banca: FCC
status: pronto-para-codar
script_alvo: "PY/analise-*.py"
criado: 2026-10-31
tags:
  - estudo/controle
  - planejamento
  - banca/fcc
---

# 05 - Roadmap de Implementação em Python (PY) e Painéis

Plano de engenharia para implementar os modelos das notas **01 a 04** usando exclusivamente a infraestrutura que já existe no **nexus** (`Python 3` padrão na pasta `PY/` + `DataviewJS` no Obsidian), sem dependências pesadas e sem tocar nas notas de `MATERIAS/` ou no `PY/plano-dia.py` até que cada módulo esteja validado.

## 1. Arquitetura dos Scripts Propostos (`PY/`)

| Ordem | Script Proposto | Lê de (Somente Leitura) | O que Calcula e Imprime | Como Conecta ao Cofre Depois |
| :---: | :--- | :--- | :--- | :--- |
| **Fase 1** | `PY/analise-distratores.py` | `Questoes/Provas/FCC *.md`, `Erradas/ERRO *.md`, `.vault-meta/provas/*.md` | • Distribuição de gabaritos `A–E` por matéria e teste $\chi^2$<br>• Matriz de confusão `Marquei × Gabarito` ($5 \times 5$)<br>• Efeito de parada precoce (`Marquei < Gabarito`)<br>• Razão de comprimento da alternativa correta vs. distratores<br>• Índice de centralidade semântica (par gêmeo) e palavras-gatilho (`salvo`, `exclusivamente`, etc.) | Gera o guia empírico de **Heurísticas de Chute Técnico FCC** para consulta rápida antes de simulados e provas |
| **Fase 2** | `PY/analise-calibracao.py` | `Questoes/Aula/*.md`, `Erradas/ERRO *.md` | • *Brier Score* global e por matéria<br>• Decomposição de Murphy ($\text{REL}$ Descalibração vs. $\text{RES}$ Resolução)<br>• Ranking de matérias por **Taxa de Ilusão de Saber** ($P(\text{erro} \mid \text{!})$)<br>• Retorno líquido do chute binário (`?2`) vs. aberto (`?`) | Pode ser integrado como flag `--brier` dentro do próprio `PY/aula-fila.py` |
| **Fase 3** | `PY/analise-ev.py` | `MATERIAS/*.md`, `SEFAZ RS/*.md`, `Questoes/Provas/FCC *.md`, `Questoes/Diario/*.md`, `Questoes/Aula/*.md` | • Prior VINTEUM `[peso::]` atualizado pela recorrência FCC ponderada por recência<br>• Domínio Bayesiano ($\hat{\theta}_{d,h}$) fundindo as 3 provas reais (580 q) com o `Diario` e a `/aula`<br>• Ranking de subtópicos por **$\text{EV}/\text{hora}$** nos cenários Bruto Ponderado e Escore Padronizado | Alimenta uma seção opcional no `PY/fechamento-semana.py` e um painel Dataview em `Análise/` |
| **Fase 4** | `PY/analise-correlacao.py` | `MATERIAS/*.md`, `Questoes/Diario/*.md`, `Questoes/Aula/*.md`, `Painel/Slots (Grade Semanal).md` | • Grafo de pontes `[[Nota#Heading]]` e difusão de risco (1-hop) para headings vizinhos<br>• Desagregação matemática de sub-provas compostas<br>• Tabela cruzada `Slot (S1–S5) × erro_tipo × % Acerto` | Sugere ajustes de alocação de matérias nos slots da Grade Semanal e alerta vizinhos na `/aula` |

## 2. Mapeamento dos Dados já Disponíveis no Cofre para o Primeiro Script

Na inspeção inicial do cofre, já temos massa crítica pronta para rodar a **Fase 1 (`PY/analise-distratores.py`)** e a **Fase 2 (`PY/analise-calibracao.py`)** hoje mesmo:

1. **9 arquivos de provas da FCC em `Questoes/Provas/`:**
   - `FCC 2025 - SEFAZ-SP - Auditor Fiscal da Receita Estadual (Básicos / Gerais / Específicos).md`
   - `FCC 2026 - SEFAZ-CE - Auditor Fiscal 1ª Classe (Gerais / Específicos).md`
   - `FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Básicos / Específicos).md`
   - `FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Gerais e Básicos / Específicos).md`
2. **Cadernos de Erros (`Erradas/ERRO *.md`):**
   - Já contêm as linhas padronizadas `**Marquei:** X · **Gabarito:** Y` (extraídas pelo regex que o `PY/risco-heading.py` já utiliza na linha 115) e os links `[[Nota#Heading]]`.
3. **Logs de Treino Ativo (`Questoes/Aula/AAAA-MM-DD.md`):**
   - Já contêm o histórico de itens com `res` (`certa`, `errada`, `certa-motivo-errado`), `conf` (`!`, `?`, vazio), `estilo` e `angulo`.

## 3. Checklist de Execução Passo a Passo



- [x] Criar a pasta `Análise/` e estruturar as 5 notas de base teórica e modelagem
- [x] **Passo 1:** Escrever e rodar `PY/analise-distratores.py` sobre as 9 provas da FCC em `Questoes/Provas/` (697 questões) e os cadernos `Erradas/ERRO *.md` (724 erros), gravando o relatório empírico na nota [[01 - Psicometria, TRI e Engenharia de Distratores (FCC)#5. Resultados Empíricos Reais do Cofre (`PY/analise-distratores.py` — 31/10/2026)]]
- [x] **Passo 2:** Escrever e rodar `PY/analise-calibracao.py` sobre `Questoes/Aula/*.md` (576 itens) para extrair o *Brier Score* (`0,1604`) e a matriz de Ilusão de Saber por disciplina e ângulo, gravando na nota [[03 - Calibração Metacognitiva, Confiança e Brier Score#5. Resultados Empíricos Reais do Cofre (`PY/analise-calibracao.py` — 31/10/2026)]]
- [x] **Passo 3:** Implementar e rodar `PY/analise-ev.py` cruzando VINTEUM + Recorrência FCC + Histórico real (580 questões de provas reais + `Diario`), gravando o ranking de blocos e os Top 15 subtópicos por $\text{EV}/\text{hora}$ em [[02 - Previsão Bayesiana de Temas, Pesos e Valor Esperado (EV)#6. Resultados Empíricos Reais do Cofre (`PY/analise-ev.py` — 31/10/2026)]]
- [x] **Passo 4:** Implementar e rodar `PY/analise-correlacao.py` mapeando as 905 pontes entre 653 headings, os 8 pares de dependência local interdisciplinar, os 8 pontos cegos por vizinhança e a curva semanal de fadiga no `Diario`, gravando em [[04 - Correlação no Grafo, Dependência Local e Fadiga por Slot#5. Resultados Empíricos Reais do Cofre (`PY/analise-correlacao.py` — 31/10/2026)]]

- [x] **Passo 5 (31/10/2026): revisão estatística.** Testes de significância e $n$ mínimo nos distratores; acaso da matriz pessoal pela distribuição dos gabaritos; "EV/hora" trocado por pontos em jogo; LTE fora do prior das provas de outros estados; erro da `/aula` sem dupla contagem no grafo; fadiga ajustada pela matéria; intervalos de confiança na calibração. Criado `PY/analise-backtest.py`: estimativa nova só entra no `PY/plano-dia.py` se ganhar da média de 30 dias (hoje o bayesiano empata). Os intervalos de revisão viraram uma regra só em `PY/espacamento.py`.

## 5. Como Rodar os Scripts no Terminal

```bash
python3 "$HOME/Documents/nexus/PY/analise-backtest.py"
python3 "$HOME/Documents/nexus/PY/analise-distratores.py"
python3 "$HOME/Documents/nexus/PY/analise-calibracao.py"
python3 "$HOME/Documents/nexus/PY/analise-ev.py" --top 20
python3 "$HOME/Documents/nexus/PY/analise-correlacao.py"
```

## 4. Conexões no Cofre
- Painel central: [[Análise]]
- Frentes teóricas:
  - [[01 - Psicometria, TRI e Engenharia de Distratores (FCC)]]
  - [[02 - Previsão Bayesiana de Temas, Pesos e Valor Esperado (EV)]]
  - [[03 - Calibração Metacognitiva, Confiança e Brier Score]]
  - [[04 - Correlação no Grafo, Dependência Local e Fadiga por Slot]]
