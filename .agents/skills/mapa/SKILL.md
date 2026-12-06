---
name: mapa
description: 'Mapa mental no Excalidraw dos erros do Pedro numa matéria, de um tema, de um trecho de nota ou do caminho do erro (ilusão de saber, contaminação por outra matéria ou por erro antigo), embutido no heading de onde o conteúdo vem. Use quando ele pedir "mapa mental", "desenho", "esquema visual" ou "Excalidraw" de algo do cofre, ou quiser ver por que erra, de onde vem a resposta errada ou o padrão das ilusões de saber.'
---

# Mapa (mapa mental no Excalidraw)

Paths relativos à raiz do cofre (`nexus/`). O mapa é uma **síntese visual** do que o cofre já tem: cada caixa sai de uma nota ou de um caderno de erros e aponta de volta para o heading de onde saiu. Não ensina nada novo (isso é da `/aula` e do `/tutor`).

O desenho é gerado por `PY/mapa-excalidraw.py` a partir de um JSON (formato no docstring do script). Nunca escreva o `.excalidraw.md` à mão.

## Passo 0 — o que mapear

Quatro ramos, pelo que o Pedro indicou:

- **erros** — "mapa dos meus erros de X": a matéria inteira ou um tema dentro dela.
- **tema** — um heading de `MATERIAS/` (ou da nota da LTE em `Detalhes/SEFAZ RS/`), com os sub-headings.
- **trecho** — linhas ou texto que ele selecionou ou anexou.
- **raciocínio** — "por que eu erro", "de onde vem a resposta errada", "minhas ilusões de saber": o **caminho do erro** (gatilho → origem → resposta → regra), agrupado por padrão de raciocínio, de uma matéria ou de todas. Neste ramo, os Passos 1 e 2 são os de [raciocinio.md](raciocinio.md): leia o arquivo antes de colher. Os Passos 3 e 4 são os daqui.

Se não der para saber o ramo ou o alvo, pergunte numa linha com opção clicável.

**Concluído** quando ramo e alvo (matéria, heading, trecho ou recorte) estão definidos.

## Passo 1 — colher o material

- **erros**: `python3 PY/erros-recentes.py "Erradas/ERRO <MATÉRIA>.md" [--dias N]` dá uma linha por erro. Para agrupar, leia de cada entrada o título (o que vem depois do "—"), **Marquei × Gabarito**, a ⚠️ Pegadinha e o link de `🔗 Na matéria`. Sem `--dias`, pegue os erros dos últimos 30 dias; se der mais de 25, pergunte se corta por tema.
- **tema**: `python3 PY/indice-materia.py "<nota>"` para a linha do heading; leia só o heading e os sub-headings dele. Cruze com o caderno de erros da matéria (grep pelo nome do heading nos links `🔗 Na matéria`) para marcar onde ele já errou.
- **trecho**: o próprio trecho, mais o heading onde ele está.

**Concluído** quando cada fato que vai virar caixa tem a linha de origem anotada (nota:linha ou entrada do caderno de erros).

## Passo 2 — montar a árvore

Regras da árvore:

- **Raiz** = o tema em até 5 palavras. **Ramos** = sub-headings ou os eixos que a banca cobra (quem, prazo, marco inicial, exceção, consequência). **Folhas** = a regra, curta.
- Caixa com **até 12 palavras**: palavra-chave, número, prazo. Nada de frase de lei inteira nem texto de questão (enunciado e alternativas não entram).
- **Lastro**: toda caixa sai do material do Passo 1. Fato que não está no cofre não entra; não complete de cabeça artigo, prazo ou alíquota.
- **Tipos** (cor): `regra` (verde, o certo), `erro` (vermelho, o que ele marcou), `pegadinha` (laranja, o detalhe que a banca troca), `lei` (azul, artigo), `ponte` (cinza, outra nota). No ramo **erros**, cada erro vira o par `erro` → `regra` sob o heading onde mora, e reincidência (mesmo ponto errado 2+ vezes) ganha "(2×)" no texto.
- **Links**: todo ramo leva `link` para `<nota sem .md>#<heading exato>`, copiado do índice ou do `🔗 Na matéria`, nunca digitado de memória.
- **Tamanho**: até ~25 caixas por ramo de 1º nível. Mapa maior não se divide mais em dois arquivos: cada ramo já sai num **frame** próprio (abaixo) e cada heading mostra só o seu.
- **Frames por ramo (desde 23/11/2026, Excalidraw 2.29.3+)**: o script põe cada ramo de 1º nível num frame com o nome dele (`"frame": "<nome curto>"` no nó, se o texto da caixa for longo). Ramo de 1º nível com `"embutir_em": {"nota", "heading"}` próprio entra **só com o frame dele** no heading dele. Assim um mapa por matéria (ou por bloco) serve a vários headings. O `embutir_em` do topo embute o mapa inteiro e pode ser omitido. `"frames": false` só se o Pedro pedir mapa sem moldura.
- **Leitura limpa (pedido do Pedro, 06/11/2026)**: caixas com **fundo liso e claro, sem hachura interna**. O `"estilo": "lapis"` (fonte manuscrita, traço solto) já sai com fundo liso; o hachurado só volta com `"preenchimento": "hachura"`, e só se ele pedir. Padrão do spec: `"layout": "misto"`, `"estilo": "lapis"`.
- **Sem sobreposição e letra grande (pedido do Pedro, 06/11/2026)**: o `"rotulo"` (o porquê do erro) vai no nó `erro`. No misto, o script o grava como **rótulo preso à seta** horizontal erro → regra (desde 09/11/2026: texto solto "voava" ao mexer nas caixas), nunca sobre a linha do ramo. Rótulo com até ~4 palavras, para caber na seta sem quebrar em duas linhas. A fonte já é maior (raiz 36, ramo 26, caixas 21, rótulos 17): não reduza. Antes de propor, confira que nenhum rótulo cruza caixa ou linha.

Grave o spec em `$TMPDIR/mapa-spec.json` (fora do cofre), com `arquivo`, `titulo`, `raiz` e o `embutir_em` (do topo, dos ramos ou dos dois).

**Concluído** quando o spec existe e `python3 PY/mapa-excalidraw.py "$TMPDIR/mapa-spec.json" --esboco` imprime a árvore sem erro.

## Passo 3 — propor

Mostre ao Pedro, sem gravar nada no cofre:

1. a árvore do `--esboco`;
2. o arquivo do desenho e onde ele será embutido (regras abaixo);
3. se o arquivo já existe, o aviso de que regerar **apaga o que ele desenhou à mão** nele.

Termine com opção clicável (gravar / ajustar). É a regra 1 do cofre: nada entra em `MATERIAS/` antes do "sim".

**Concluído** quando o Pedro aprovou ou pediu ajuste (aí volte ao Passo 2).

### Onde fica

- **Desenho**: `Excalidraw/<Matéria>/Mapa - <heading>.excalidraw.md` (tema e trecho) ou `Excalidraw/<Matéria>/Mapa de erros - <tema ou matéria>.excalidraw.md`. `Excalidraw/` é a pasta configurada no plugin; `<Matéria>` é o nome sem `P1 -`/`P2 -`.
- **Embed** (callout recolhido `🗺️ Mapa mental` logo abaixo do heading e da linha `- [ ] status`, com largura de 700 px; `"largura"` no spec muda):
  - ramo com `embutir_em` próprio → `![[<desenho>#^frame=<id>|700]]` no heading do ramo, só aquele pedaço. O ID do frame é fixo (nome do arquivo + nome do ramo), então regerar o mapa não quebra o embed; **renomear o ramo** gera outro ID e pede embed novo (apague o antigo à mão);
  - tema e trecho → no heading da nota de onde o conteúdo saiu;
  - erros concentrados num heading → nesse heading da nota da matéria;
  - erros espalhados por vários headings → no `ERRO <MATÉRIA>.md`, heading `🎯 Mapeamento de Pontos Cegos`.

## Passo 4 — gravar e conferir

1. Se o desenho já existe, peça ao Pedro para **fechar a aba dele no Obsidian** antes de regerar: com a aba aberta, o plugin junta a cena velha à nova (em 23/11/2026 isso duplicou as caixas). Os IDs agora são fixos por arquivo, o que evita a duplicação, mas caixa que saiu do spec ainda pode ficar na aba aberta. Depois rode `python3 PY/mapa-excalidraw.py "$TMPDIR/mapa-spec.json" --embutir`.
2. `python3 PY/checar-pontes.py "<arquivo do desenho>" --tudo` confere os links das caixas; link quebrado → corrija o spec e rode de novo.
3. Diga ao Pedro onde está o desenho e cada embed (o script lista os frames com o link de cada um), e que ele pode mover caixas à vontade no Excalidraw (o plugin comprime o arquivo ao salvar). Caixa arrastada para fora do frame sai do embed daquele heading; no Excalidraw, a tecla W põe ou tira elementos de um frame, e "Navigate to frame" pula entre os ramos.

**Concluído** quando o desenho e o embed existem e o `checar-pontes` sai sem problema.
