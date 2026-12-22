---
name: revisao
description: 'Retomada: primeiro o S1 em texto (o que errou e mexeu ontem), depois rodadas mistas ou simulado nos pontos mais críticos das filas de reforço e de releitura. Sem conteúdo novo.'
disable-model-invocation: true
---

# Revisao (retomar o que ficou devendo, mais revisar que aprender)

Paths relativos à raiz do cofre (`nexus/`). A `/aula` ensina o ponto que o Pedro indica; a `/revisao` **retoma** o que já passou por ele e não fixou. Mistura matérias à vontade, às vezes vira simulado. A `/vespera` fica para a semana da prova.

**Palavras-guia: S1 primeiro, alicerce depois.** O que ele errou e mexeu **ontem** vem antes de tudo (é o S1, aqui no chat, sem abrir o HTML). Depois, entre dois pontos críticos da fila, vai primeiro o **alicerce**: o que sustenta os headings seguintes da matéria. Compreensão antes de decoreba: ponto que ele não entende não ganha item de memória, ganha 3 linhas e vai para a `/aula`.

Reaproveita em vez de repetir: **estilo da banca-alvo (FGV), regra do endereço, ângulo, confiança (`!` certeza, `?` chute) e correção** são os Passos 4 e 5 da `/aula`, resumidos em `.agents/skills/_shared/questao-nucleo.md`. **Registro** é o `.agents/skills/aula/registro.md` (um comando por rodada, `PY/aula-registrar.py`), com `Lote` = `R1`, `R2`… (o simulado também usa `R`) e `origem` = `/revisao S1` ou `/revisao`.

**Economia de leitura.** Antes da primeira rodada, e só uma vez na sessão: leia `.agents/skills/_shared/questao-nucleo.md` e o `registro.md`; não abra a `/aula`. Rode `revisao-fila.py` uma vez; entre rodadas, reaproveite o painel já lido (o que errou na rodada volta pelo que você já sabe dela).

**Molde de resposta (Tab):** diferente da linha única da `/aula`, toda rodada da `/revisao` termina com `Responda um por linha (! certeza, ? chute):` seguido, nas **últimas linhas da mensagem**, **só dos identificadores das questões da rodada na ordem em que saíram, um por linha, sem letras e sem `X`** (para o `Tab` do chat preencher o molde direto):

```text
1
2
Q19
```

Aceite a resposta preenchida linha a linha (`1 A!`, `2 D`, `Q19 B?`) ou numa linha só.

## Passo 0 — situar

Mostre **sempre** estas opções em toda sessão. Pergunte numa linha, com opção clicável, o **tempo** (padrão 40 min: S1 de uns 15 + 2 rodadas da fila) e o **modo**:
- **S1 + fila** (padrão): Passo 1, depois Passo 2 em rodadas mistas;
- **só S1**: pare depois do Passo 1;
- **uma matéria**: o recorte pedido, no Passo 2;
- **simulado**: depois do S1, 10 a 20 itens no nível avançado (Passo 2), resposta no fim, correção só depois do último.
- **retreino de erros** (desde 04/12/2026): pula o S1 e o painel; a fila vem de `python3 PY/erros-retreino.py [--materia "<MATÉRIA>"] [--n 6]`, que lê o banco de erros (`Erradas/Banco/`) e lista, por heading, os erros **sem retreino** e os que seguem **ainda errando**, com ilusão de saber primeiro. Uma rodada de 5 itens por vez, um heading por item (ou dois itens no mesmo heading quando ele tem 3+ erros), sempre em **ângulo diferente** do erro original e no nível intermediário; o item vai no heading listado. Leia a entrada completa no `ERRO *.md` só do erro que virar item. Erro que vira acerto sai da lista sozinho, porque o banco é regerado no fim de cada lote.

**Concluído** quando tempo e modo estão definidos.

## Passo 1 — S1 em texto: o que errou e mexeu ontem

Nunca rode `PY/s1-ontem.py` (abre o HTML). Tudo sai no chat:

1. `sh PY/s1-ontem.sh`: lista as notas de ontem com a hora. "Ontem" é o dia anterior ao calendário; se não houve estudo (segunda-feira, folga), use o último dia com log em `Questoes/Aula/` e diga qual.
2. **Erros de ontem** (prioridade máxima): linhas `errada` e `certa-motivo-errado` de `Questoes/Aula/<ontem>.md`, e `## Erros a revisar` dos cadernos `Questoes/Diario/<ontem>*.md` (TEC). Cada um volta com **ângulo novo** e redação nova (`python3 PY/aula-fila.py "<nota>" "<heading>"` sugere o ângulo e a redação exata do conceito); 🎯certeza vem primeiro.
3. **O que ele mexeu**: notas de `MATERIAS/` da lista. O texto que entrou está em `sh PY/s1-ontem.sh -p > "$TMPDIR/s1.txt"` (saída grande: leia só o bloco das notas escolhidas, nunca despeje). Escolha **até 3 notas com conteúdo novo** (texto escrito ou corrigido); cada uma dá 1 item de **recuperação**, perguntado antes de ele reabrir a nota. Reorganização, grifo, link e formatação **não contam**.
4. Monte a rodada S1 (3 a 6 itens, matérias misturadas) no padrão do Passo 4 da `/aula`: estilo FGV, A–E, curto, endereço, linha lida da nota e do dispositivo; sem fonte lida, sem item. Feche com o **molde de resposta (Tab)**. Corrija e registre (Passo 3 abaixo) antes de seguir.

**Concluído** quando todo erro de ontem tem item na rodada (ou foi adiado com motivo dito em uma linha), as notas com conteúdo novo de ontem (até 3) têm 1 item de recuperação cada e o molde de resposta está nas últimas linhas.

## Passo 2 — a fila crítica (alicerce primeiro)

Só depois do S1. Rode `python3 PY/revisao-fila.py` (regrava `Painel/Fila de revisão por tópico.md`) e leia o painel: ele junta, por **heading** e por **conceito**, todas as matérias da RFB. Seções: 🎯 ilusão de saber · 1 reler antes de refazer · 2 refazer questões · 3 esquecimento ou agenda vencida · 4 conceitos que voltam hoje (com o ângulo sugerido) · 5 dominados que vencem · 6 reincidentes do caderno sem treino. Para ver uma matéria só: `python3 PY/plano-dia.py --diag "<matéria>"` ou `python3 PY/aula-fila.py "<nota>" "<heading>"`.

`erro_tipo: desconhecimento` nos cadernos é o sinal mais próximo de "não compreendi": o painel já o coloca na seção 1.

Ordem de escolha:
1. ilusão de saber (🎯certeza) e reincidente que **não melhorou**;
2. `desconhecimento` e acerto abaixo de 60%, **no heading mais cedo da nota** (alicerce: `python3 PY/indice-materia.py "MATERIAS/<nota>.md"` mostra a ordem);
3. volta hoje e esquecimento vencido, pelo peso (ganho potencial);
4. manutenção de dominado: no máximo 1 item em cada 5.

Ponto **nunca visto** (sem log na `/aula` e sem caderno) não entra: diga quais são e indique `/aula`. Ponto que ele não entende: 3 linhas, marque `errada`, indique `/aula`.

**Trava antes de tudo:** rode `python3 PY/destravar.py` junto com a fila. Tópico travado não ganha a quarta questão a frio: ofereça destravar primeiro (`_shared/destravar.md`), um por rodada, e ele volta na rodada seguinte com 2 itens.

**Rodada** (5 itens de matérias diferentes) no padrão do Passo 4 da `/aula` e de `_shared/busca-questoes.md` (ordem de fontes, filtros, diversificação, anti-repetição, checklists; índice: `python3 PY/banco-questoes.py --bateria 5 --materias "<matérias>"` (o índice, o sorteio e o `bloco-banco.py` só trazem questão com lastro: citada na nota, ligada ao heading por `Questoes/Pontos/` ou pela tabela do caderno do Estratégia (curadoria, ID, página, órgão+ano+p.), ou de prova resolvida; o `pontos-heading.py` marca ⚠ as outras; `--incluir-sem-lastro` traz de volta)), com **pelo menos 1 item por rodada de prova real** (`python3 PY/banco-questoes.py --bateria 5 --headings "<headings da rodada>"`; `Questoes/Provas/FGV*.md` primeiro, `FCC*.md` como conteúdo, reescrita em estilo FGV), com a chave em `questao`, ângulo diferente do último usado. **Nível** (tabela do Passo 4 da `/aula`): a rodada começa no **intermediário**, porque o ponto já foi visto; quem errou da última vez volta um nível abaixo, dominado vai no avançado. Pelo menos 1 item por rodada é **avançado combinado** de duas matérias da fila. Item gerado: rode antes `python3 PY/insumos-questao.py --heading "<Nota#Heading>" --n <N>` (seção 10 de `_shared/busca-questoes.md`) e cite na ficha o que veio de caderno, prova, nota e externa. Fonte do intermediário e do avançado: `python3 PY/pontos-heading.py "<nota>" "<heading>"` em cada heading escolhido (os cadernos absorvidos dão o caso e os distratores reais; o fato vem da nota e da lei). **Simulado:** todo item no **avançado** (enunciado de até ~6 linhas, alternativas completas), matérias na proporção do edital da RFB (Módulo II vale o dobro), ordem embaralhada, uns ~90 s por item, sem corrigir no meio.

**Concluído** quando cada item tem conceito, motivo (da lista acima), ângulo, nível e linha lida, e a rodada termina com o **molde de resposta (Tab)**.

## Passo 3 — corrigir e registrar (vale para o S1 e para cada rodada)

Ordem fixa do Passo 5 da `/aula`: primeiro o registro (`registro.md`, um comando, sem escrever nada antes); depois **uma mensagem de texto puro**, sem ferramenta nem `AskUserQuestion`, com a correção. Curta: acertou, uma linha; errou, **conceito** em uma frase, `X → Y` e a pegadinha. Destaque **certeza e errou** e **chute e acertou**. Relato com `🧱 DESTRAVAR`: a oferta de `_shared/destravar.md` fecha a mensagem. Só o placar (`3 de 5`) e as matérias que falharam; no simulado, placar por matéria e tempo médio por item. Itens da `/revisao` contam como questões feitas.

**Concluído** quando o script de registro rodou sem `ERRO` e a correção saiu em texto puro.

## Passo 4 — repetir ou fechar

Sobrou tempo: ofereça **outra rodada** da fila (recomendada; o que errou volta em outro ângulo), ou **fechar**. Ao fechar, ficha curta com a linha **Ficha da bateria** (seção 9 do protocolo: fontes e anos usados): placar total e por matéria, até 10 conceitos que ainda falharam (`[[Nota#Heading]]` + a regra em uma frase), o que ficou dominado, e **uma ação para amanhã** (ex.: `/aula` nos pontos nunca vistos ou nos que ele não compreendeu).

## Regras

- Só registra (como a `/aula`); nunca edita `MATERIAS/` além do grifo vermelho, nem `Agenda.md`.
- Sem conteúdo novo e sem item sem lastro. Nunca invente artigo, número, prazo ou exceção.
- Só RFB (o resto está no histórico do git, tag `arquivo-pre-rfb`). Em dúvida, pergunte.
- Português do Brasil, direto. Nunca commita nem apaga arquivo.
