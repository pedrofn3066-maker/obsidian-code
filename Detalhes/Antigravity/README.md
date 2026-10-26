---
tipo: agente-doc
agente: Antigravity (Google DeepMind)
criado: 2026-10-14
tags:
  - #agente/antigravity
  - #agente/coexistencia
  - #meta
---

# 🛸 Antigravity no Vault Nexus

Esta pasta documenta a presença e atuação do **Antigravity** (plataforma agêntica do Google DeepMind) como agente colaborador no cofre de estudos do Pedro.

---

## 🎯 Papel do Antigravity no Cofre

O Antigravity atua em paridade e cooperação com o **Claude Code** (utilizado pelo Pedro via terminal ou plugin Claudian). Ambos compartilham o mesmo repositório local, as mesmas regras de negócio e o mesmo catálogo de habilidades.

### Principais atribuições do Antigravity:
1. **Sessões de Estudo & Treino:** Execução das skills `/aula`, `/vespera`, `/tutor` e `/treino`.
2. **Triagem e Caderno de Erros:** Execução de `/tec-erros`, `/importar-tec`, `/triar-inbox` e absorção de provas/PDFs.
3. **Automação & Manutenção:** Execução dos scripts em `PY/` (`aula-fila.py`, `revisao-vespera.py`, `erros-dias.py`, `checar-pontes.py`, etc.).
4. **Atualização de Estado:** Registro de logs diários em `Questoes/Aula/`, alimentação dos cadernos de erros em `Erradas/` e atualização da `Agenda.md`.

---

## 🤝 Protocolo de Coexistência entre Agentes (Antigravity & Claude Code)

Para garantir que ambos os agentes trabalhem de forma harmônica sem sobrescrever dados ou gerar conflitos de edição:

1. **Fonte Única da Verdade:** O disco local é sempre o estado real. Todo agente deve inspecionar/ler o estado mais recente do arquivo antes de aplicar qualquer alteração.
2. **Modificações Externas São Legítimas:** Se o Claude Code ou o Antigravity notar alterações recentes em `Agenda.md`, cadernos de erros (`Erradas/`), logs de aula (`Questoes/Aula/`) ou notas de matéria que não foram geradas na sua própria sessão atual, deve reconhecê-las como edições válidas feitas pelo outro agente.
3. **Sem Rollbacks Involuntários:** Nunca descartar nem reverter edições recentes feitas pelo outro agente.
4. **Idempotência dos Scripts:** Sempre utilizar os scripts em `PY/` para validação e consolidação de dados (ex.: contagens de blocos de erros, índices de matérias e filas de revisão).
5. **Mesmo Catálogo de Skills:** Ambos os agentes utilizam a pasta `.agents/skills/` como diretório canônico de instruções e seguem rigorosamente as diretrizes consolidadas no `CLAUDE.md`.

---

## 📂 Estrutura de Arquivos

* `README.md` — Esta visão geral de integração e protocolo de colaboração.
* `Prompt-Coexistencia-Claude.md` — Diretrizes explícitas injetadas no ecossistema para orientação do Claude Code / Claudian sobre modificações multi-agente.
