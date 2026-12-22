---
name: simulado
description: 'Simulado no chat com questões reais do cofre (provas fiscais resolvidas da FGV e da FCC e cadernos do TEC), reescritas em estilo FGV, curtas, médias e grandes, na proporção do edital da RFB de 2026 (FGV; Módulo II com peso 2), em partes de 10 corrigidas uma a uma: treino de conteúdo, não de resistência. Digite /simulado.'
disable-model-invocation: true
---

# Simulado (uma prova emulada no estilo da banca-alvo, FGV, com foco no conteúdo)

Paths relativos à raiz do cofre (`nexus/`). **Palavra-guia: prova.** O simulado imita o **caderno de prova** da banca-alvo (FGV, `_shared/banca-alvo.md`): questões reais do banco, matérias na proporção do edital da RFB de 2026 (FGV, pesos de `RFB/RFB.md`; prova em 21/03/2027), tamanhos misturados (curta, média e grande), aplicado em **partes de 10** com correção ao fim de cada parte. O que ele treina é **conteúdo**: não há cronômetro, pausa proibida nem maratona de horas. O Pedro responde no tempo dele e a correção ensina.

Vizinhos: a `/slot` cumpre o Plano do dia em baterias; a `/caderno` cobre um bloco de uma matéria; a `/revisao` puxa as filas; a `/aula` ensina o ponto fraco, e é para lá que vai o que o simulado mostrar que ele não entende.

Reaproveita em vez de repetir. Antes de montar a primeira prova, e só uma vez na sessão: leia `.agents/skills/_shared/questao-nucleo.md` (resumo dos Passos 4 e 5 da `/aula`: estilo da banca-alvo, regra do endereço, gabarito embaralhado, confiança, correção) e o `.agents/skills/aula/registro.md`. Não abra a `/aula` inteira. **Registro** é **um comando por parte**, `PY/aula-registrar.py`, com `Lote` = `SM1`, `SM2`… pelo dia todo (uma parte, um lote) e `origem` = `/simulado`.

## Passo 0 — formato da prova

Pergunte numa linha, com opção clicável:
- **tamanho:** 20 questões (padrão), 30 ou 40, sempre em **partes de 10**;
- **recorte:** prova geral (padrão), só o Módulo I (`--modulo 1`, peso 1: Português, Inglês, RLM e Estatística, Constitucional, Administrativo, Economia e Finanças Públicas, Administração Geral e Pública, Fluência de Dados), só o Módulo II (`--modulo 2`, ou `--especifico`, peso 2: Contabilidade Geral e Avançada, Auditoria, Tributário, Previdenciário, Legislação Tributária, Comércio Internacional, Aduaneira), ou as matérias que ele disser (`--materias`).

**Concluído** quando tamanho e recorte estão definidos.

## Passo 1 — sortear a prova

Rode `python3 PY/simulado-banco.py --sortear <N>` (mais `--modulo 1`, `--modulo 2` ou `--materias "<parte do nome>,…"` no recorte). Ele lê as provas da banca-alvo e da FCC de `Questoes/Provas/` (`PY/banca_alvo.py`) e os cadernos do TEC de `Questoes/Cadernos/`, tira o que já foi usado em algum log (`questao` no registro), reparte as vagas na proporção do **edital da RFB de 2026** (FGV, 140 questões: Contabilidade, Tributário, Legislação Tributária, Comércio Internacional e Aduaneira com 12; Português, Fluência, Auditoria e Previdenciário com 10; Constitucional e Administrativo com 8; Inglês, RLM e Estatística, Economia e Administração com 6; o `FORMATOS["FGV"]` do script, tirado de `RFB/RFB.md`; até 17/12/2026 era a prova de 2023; com `BANCA_ALVO = "FCC"` volta o formato CE 2026). Notas fora da prova da RFB (Civil, Empresarial, Penal, Dir. Financeiro, Mat. Financeira) continuam no sorteio com peso 1 (decisão de 07/12/2026), então quase nunca saem na prova geral; para treiná-las, use `--materias`. Ele também mistura os tamanhos (30% curtas, 45% médias, 25% grandes). Matéria com banco menor que a cota fica abaixo dela. Cada linha traz chave, fonte, tamanho, gabarito, **peso** (1 ou 2), `[[Nota#Heading]]` e o endereço `arquivo:linha`. O sorteio é **ponderado pela prioridade** de `_shared/busca-questoes.md` (seção 4: ano, incidência nas provas da FGV e da FCC, ponto errado); `--sem-pesos` volta ao sorteio uniforme. Siga o protocolo (ordem de fontes, filtros, anti-repetição, checklist da seção 8 e o de `_shared/banca-alvo.md`); só gabarito oficial ou confiável. Índice: `python3 PY/banco-questoes.py --buscar --fiscal`. Se não gostar do sorteio, rode outro com `--semente 1`, `2`…

Para cada questão sorteada:
1. salve o sorteio (`python3 PY/simulado-banco.py --sortear <N> > /tmp/sorteio.txt`) e leia a parte com `python3 PY/questao-compacta.py /tmp/sorteio.txt --itens 1-10`: questão enxuta, gabarito e **LASTRO** (linha do heading e linha da nota que cita a questão), sem abrir o bloco `### Q<n>` na mão;
2. `⚠ sem lastro direto`: confira o heading na nota (`python3 PY/indice-materia.py "<nota>"`) e o dispositivo; lastro `provável` (página e ano) vale se a linha apontada trata do mesmo ponto;
3. decida o gabarito pela nota e pela lei. `gab sem` (TEC sem gabarito confiável) tem o gabarito tirado da nota e da lei. Gabarito da prova ou do TEC que contradiz o cofre: a lei oficial manda. Nos dois casos, se não dá para apontar a linha, troque a questão por outra da mesma matéria e do mesmo tamanho (`--semente`).

**Concluído** quando toda questão da prova tem gabarito com linha lida da nota ou da lei, ou foi trocada.

## Passo 2 — aplicar a prova

**Questão real, redação nova.** Cada questão mantém o que a banca cobrou (o ponto, os distratores reais e o **tamanho**), mas é reescrita no estilo FGV (questão FCC: o comando também vira FGV): troque nomes, valores, datas e a ordem das alternativas, sem mudar a resposta pela lei. Nunca cole o texto do TEC ou da prova.
- **curta:** enunciado de 1 a 3 linhas, alternativas de uma linha;
- **média:** enunciado de até ~6 linhas, alternativas completas, às vezes I, II e III;
- **grande:** o caso inteiro (situação, valores, cálculo em cadeia, tabela pequena) e alternativas completas. Não encurte para virar média: o caso grande é o treino de interpretar.

Gabarito embaralhado e regra do endereço do Passo 4 da `/aula`. Cabeçalho numa linha, sem a fonte para não dar pista: `**7** · Direito Tributário`. A ordem das matérias é a do sorteio (misturada), não por bloco, e a numeração continua de uma parte para a outra.

**Partes de 10:** mande uma parte por vez (questões 1–10, depois 11–20…), na ordem do sorteio. Ele responde a parte, você corrige e registra (Passo 3), e só então sai a parte seguinte, já sorteada: a correção não muda a prova. A última linha de cada parte é o molde, só os números, um por linha (o `Tab` do chat preenche):

```text
Responda um por linha (! certeza, ? chute):
1
2
3
```

Aceite também tudo numa linha (`1 A! 2 D 3 B?`). Nunca mostre gabarito no molde.

**Concluído** quando a parte saiu inteira, cada questão no tamanho sorteado, com gabarito embaralhado, passando no teste do endereço e terminando com o molde.

## Passo 3 — corrigir, registrar, triar (a cada parte)

- **Travas** (`🧱 DESTRAVAR` no relato): nada durante a prova. Guarde e liste no fim, junto da *→ /aula* (`_shared/destravar.md`).
- **Ordem fixa** do Passo 5 da `/aula`: primeiro o registro (sem texto); depois uma mensagem só de texto com a correção. Nunca `AskUserQuestion` na vez da correção.
- **Registro:** um comando para a parte. Em cada item, `questao` = a chave do sorteio; `nivel` pelo tamanho (curta = iniciante, média = intermediário, grande = avançado); `heading` no `###` mais específico onde o conceito está escrito; conceito que já está no log volta com a redação exata (`python3 PY/aula-fila.py "<nota>" "<heading>"`). Questão grande que cobra dois pontos de headings diferentes entra como combinado (`pontos`).
- **Correção pelo conteúdo:** certa sem chute, uma linha. Certa com `?`, errada ou `certa-motivo-errado`: o **conceito** em uma frase, `X → Y`, o que a alternativa marcada trocou e a fonte (`nota:linha` e dispositivo). Na grande, mostre a conta ou o passo em que ele saiu do caminho.
- **Placar da parte** por matéria em tabela, com acertos e **pontos ponderados** (questão do Módulo II vale 2, pelo `peso` de cada linha do sorteio; a prova vale 220), mais ilusões de saber (`!` errado) e chutes certos (`?` certo), e o acumulado da prova numa linha. Placar por tamanho (curtas, médias, grandes) numa linha: mostra se o erro está no conteúdo ou na interpretação do caso.
- Depois da correção, na mesma mensagem, vem a parte seguinte; se era a última, o Passo 4.
- **Triagem para a `/aula`:** vai para a lista *→ /aula* o heading com ilusão de saber, erro por **desconhecimento**, 2 erros ou mais na prova, ou matéria abaixo de 60%.

**Concluído** quando o script de registro rodou sem `ERRO`, cada `ATENÇÃO` foi conferida e a correção saiu em texto puro, com o placar da parte por matéria e por tamanho, o acumulado e a lista *→ /aula* (mesmo vazia).

## Passo 4 — fechar

Depois da última parte, ficha curta com a linha **Ficha da bateria** (seção 9 do protocolo): placar total da prova (acertos e pontos ponderados sobre o máximo possível), por matéria e por tamanho, as provas e cadernos de onde vieram as questões, ilusões de saber, a lista *→ /aula* e **uma ação** (outra prova com outro recorte, ou a `/aula` no ponto mais fraco). O simulado no chat não marca o ✓ do item "Simulado" do Plano do dia: se ele fez a prova para cumprir o S2 ou o S3, lembre da caixinha manual do HTML.

## Regras

- Só registra: nunca edita `MATERIAS/` além do grifo vermelho de erro, nem `Agenda.md`, nem as provas resolvidas e os cadernos.
- Sem questão sem lastro. Nunca invente artigo, número, prazo ou exceção.
- Banca-alvo FGV, com FCC como conteúdo; foco RFB: legislação estadual fica fora (o script já filtra).
- Português do Brasil, direto. Nunca commita nem apaga arquivo.
