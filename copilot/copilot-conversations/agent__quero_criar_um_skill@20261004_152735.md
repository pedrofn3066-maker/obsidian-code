---
epoch: 1791138455353
mode: agent
backendId: opencode
sessionId: "ses_ef7d76d65ffe0eNABBKIVdUcQj"
agentLabel: "Criar nova skill"
usage: '{"usedTokens":21648,"contextWindow":1048576,"updatedAt":1791138552012}'
tags:
  - copilot-conversation
---

**user**: quero criar um skill
[Timestamp: 2026/10/04 15:27:35]

**ai**: **Error:** Internal error: This model models/gemini-2.5-flash is no longer available to new users. Please update your code to use models/gemini-3.8-flash for the latest features and improvements. We recommend you to use the Interactions API (https://ai.google.dev/gemini-api/docs/get-started).
[Timestamp: 2026/10/04 15:27:35]

**user**: quero criar um skill
[Timestamp: 2026/10/04 15:27:46]

**ai**: Excelente! Você quer criar uma nova **Skill** (habilidade personalizada) para o seu Copilot. No ecossistema do **OpenCode / Obsidian Copilot**, as skills são conjuntos de instruções e regras que ensinam o assistente a agir de uma forma muito específica e automatizar fluxos de trabalho dentro do seu cofre (como você já tem com as de `/tirar-duvida`, `/obsidian-bases`, etc.).

Para podermos criar e configurar perfeitamente a sua nova skill, me conte:

1. **Qual é o objetivo principal da skill?** (Ex: Triar notas de um assunto, formatar cadernos de questões, resumir PDFs de leis, gerar flashcards, gerenciar tarefas...)
2. **Quais pastas ou notas do seu cofre ela deve ler ou editar?** (Ex: Pastas de `MATERIAS`, `Erradas`, `Questoes` etc.)
3. **Qual deve ser o comando ou gatilho para ela ser ativada?** (Ex: `/gerar-flashcard`, `/organizar-estudos`, ou ser ativada automaticamente quando você fizer certas perguntas).

Se você tiver alguma ideia ou rascunho em mente, pode mandar! Vou te ajudar a estruturar o arquivo de configuração e as diretrizes detalhadas da skill.
[Timestamp: 2026/10/04 15:27:46]

**user**: essa seria a skill
[Timestamp: 2026/10/04 15:28:48]

**ai**: Perfeito! Vamos transformar o seu prompt `Tutor.md` em uma **Skill oficial do Copilot** no seu cofre. 

Para fazer isso, criaremos uma estrutura de skill dentro do diretório `copilot/skills/`. Como padrão do seu cofre, criaremos a pasta `copilot/skills/tutor/` com dois arquivos principais:
1. `SKILL.md`: Onde fica o cabeçalho de metadados (YAML) que diz ao Copilot o nome, descrição e quando ativá-lo automaticamente, seguido pelas regras de atuação da skill.
2. `tutor.md`: Onde consolidamos a inteligência e o comportamento de tutor explicados no seu prompt original.

Vou criar essa estrutura agora mesmo!

### O que faremos:
1. Criar a pasta `copilot/skills/tutor/`.
2. Criar o arquivo `copilot/skills/tutor/SKILL.md` contendo os metadados e as regras estruturadas.
3. Criar o arquivo `copilot/skills/tutor/tutor.md` com as diretrizes de tutor e mnemônicas de forma detalhada.

Vamos começar escrevendo os arquivos:Pronto! A sua skill **Tutor** foi criada com sucesso e já está integrada no seu cofre em `copilot/skills/tutor/`. 

O sistema já reconheceu a nova skill e ela está disponível para ser usada:
* **ID:** `tutor`
* **Descrição:** Tutor acadêmico brilhante, bem-humorado e mestre em mnemônicas e Palácios da Memória.

A partir de agora, sempre que você quiser acionar essa skill para tirar dúvidas com analogias divertidas, palácios da memória bizarros e marcações de flashcards (`==termo==`), basta me chamar usando o comando ou pedindo para eu ativar a skill **Tutor**! 

Quer testar a nova skill com alguma dúvida agora? É só mandar!
[Timestamp: 2026/10/04 15:28:48]