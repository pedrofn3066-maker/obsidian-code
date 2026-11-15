---
name: exportar-cofre
description: Gera um zip do cofre sem as métricas do Pedro (Diario, logs da /aula, cadernos de erro, Claude/, Agenda, painéis, mapas de erro, cookie do TEC), para outra pessoa usar com os dados dela. Use quando o Pedro pedir "exportar o cofre", "zip do cofre limpo", "cópia do vault sem minhas métricas" ou digitar /exportar-cofre.
---

# /exportar-cofre

Tudo está no script `PY/exportar-cofre.py`. Ele **nunca mexe no cofre**: copia para uma pasta temporária, limpa lá e grava `~/Downloads/nexus-limpo-AAAA-MM-DD.zip`.

## Passos

1. Rode, em segundo plano (leva alguns minutos, o zip tem ~750 MB):

   ```bash
   python3 PY/exportar-cofre.py
   ```

   O sandbox não deixa gravar em `~/Downloads`. Se falhar por isso, rode de novo fora do sandbox (é só esse comando) ou use `--saida` numa pasta permitida e diga ao Pedro o comando `mv` para Downloads.

2. Mostre ao Pedro o resumo que o script imprime (o que foi zerado, linhas `!!` de marcador não achado, `FALHOU` de painel) e o caminho/tamanho do zip.

3. Se aparecer `!!` ou `FALHOU`, diga qual arquivo ficou sem limpar; não conserte à mão no cofre. Se o formato de uma nota mudou (cabeçalho novo em `ERRO *.md`, `Claude/`, Agenda), ajuste o marcador no script e rode de novo.

## O que o zip leva (escolhas do Pedro em 15/11/2026)

- **Vai:** MATERIAS (com os grifos vermelhos de erro), SEFAZ RS, provas resolvidas (sem o "Marquei:"), PY, skills, TEMPLATE, plugins, e o material de terceiros (MATERIAL, inbox, Cadernos do TEC, Anki).
- **Zerado mantendo a estrutura:** Diario, Questoes/Aula, ERRO *.md, Claude/, Agenda, Capturas/Duvidas, painéis gerados, S1, Análise, Meta Guruja.
- **Fora:** .git, worktrees, .vault-meta, conversas Copilot/Claudian, layout das abas, `PY/.tec-cookie`, mapas de erro do Excalidraw.

Para mudar essas escolhas, edite as listas e a função `limpar()` do script.

## Avisos para quem recebe (repita ao Pedro)

- `CLAUDE.md` e as skills falam do Pedro e do SEFAZ-RS: adaptar.
- O botão do S1 precisa de `git init` no cofre.
- 🔬 Atualizar Análises dá erro até haver registros da `/aula`.
- Os botões dos painéis usam `vault=nexus`: abrir a pasta com o nome `nexus`.
