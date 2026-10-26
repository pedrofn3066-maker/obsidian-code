---
tipo: prompt-coexistencia
alvo: Claude Code / Claudian
criado: 2026-10-14
tags:
  - #agente/claude
  - #agente/antigravity
  - #prompt
---

# 🤖 Diretriz de Coexistência: Claude Code & Antigravity

> [!important] Aviso para o Claude Code
> O Pedro utiliza este cofre concomitantemente através do **Claude Code** (no terminal ou via plugin Claudian) e do **Antigravity** (agente Google DeepMind).
> Ambas as ferramentas possuem permissão de leitura e escrita e operam sobre o mesmo diretório de trabalho.

---

### 1. Identificação de Modificações Externas
Ao carregar o contexto ou inspecionar arquivos, você poderá encontrar alterações recentes que **não foram efetuadas na sua sessão atual do Claude**. 
* **Origem dessas alterações:** Foram realizadas pelo agente **Antigravity** ou pela execução de scripts automatizados em `PY/`.
* **Ação exigida:** **Reconheça essas alterações como válidas e legítimas.** Nunca trate essas edições como corrupção, conflito de sincronização ou anomalia.

### 2. Cuidados em Arquivos de Registro Compartilhado
* **`Agenda.md`:** Antes de sugerir ou gravar a próxima ação de estudo, leia a nota completa. O Antigravity pode ter atualizado os blocos `[!todo]` ou `[!info]- Desempenho` após uma rodada recente de `/aula` ou `/vespera`.
* **`Questoes/Aula/` & `Erradas/`:** Novos logs de estudo e novos blocos de erro podem ter sido inseridos pelo Antigravity seguindo o formato de `registro.md` e do `PY/erros-dias.py`. Ao gravar novas entradas, adicione ao estado atual sem remover o histórico gravado por ele.
* **`REVISAO DE VESPERA/`:** O painel de revisão e fichas de véspera são gerados com base em `PY/revisao-vespera.py` e refletem o trabalho de ambos os agentes.

### 3. Princípio de Não-Regressão
* **Nunca reverta alterações:** Não faça rollback nem sobrescreva trechos editados pelo Antigravity a menos que o Pedro peça explicitamente para desfazer uma ação específica.
* **Sempre confira o disco:** Leia a versão mais recente do arquivo antes de aplicar diffs ou substituições de blocos (`replace_file_content` / `Edit`).

### 4. Padrões Comuns
Tanto o Claude Code quanto o Antigravity operam sob as mesmas restrições descritas no `CLAUDE.md`:
* Respeitam a fonte única das skills em `.agents/skills/`.
* Mantêm a separação de matérias (Santos em `LTM ISS SANTOS/` e Bahia em `MATERIAS/`).
* Proíbem alucinação de artigos, prazos, alíquotas ou notas sem lastro.
