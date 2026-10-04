# Flashcards no Anki (padrão da skill `treino`)

Lido no Passo 6 da skill. Flashcards passam por aqui sempre, sem o Pedro precisar pedir; ele só precisa pedir para NÃO mandar. Gere os cards (Passo 3), ancore (Passo 2) e escreva na sintaxe do plugin **Flashcards** (perfil Anki `vault-ba`), direto no cofre.

## Onde escrever

Na **nota de estudo**, logo depois do parágrafo ou heading que ensina o dispositivo (`MATERIAS/<nota>.md`, ou `LTM ISS SANTOS/P2 - Legislação Tributária Municipal de Santos.md` para LTM): o card fica ao lado do texto que o ensina, e é assim que os cards de LTM já estão escritos. Só cai em `Erradas/ERRO <MATÉRIA>.md` (ou no caderno de erros de LTM) quando o dispositivo **não está** na nota de estudo. Antes de inserir, `grep` a nota pelo trecho da frente do card (ou por `` ```flashcard ``) para não duplicar.

## Sintaxe exata

Extraída do código do plugin (`flashcards-obsidian/main.js`): o parser só reconhece as chaves `front`, `back`, `content` e `type`. Não invente `deck:` nem `tags:` dentro do bloco.

````
```flashcard
front: <pergunta ou conceito curto>
back: <resposta, com o núcleo em **negrito** ou ==highlight==>
```
**Fonte:** arquivo.md:linha
````

- `type:` é opcional (omitido = `basic`). Use `type: reversed` no card de contraste A × B. Não use `type: cloze` nesta skill.
- **Fonte** vai como texto normal **fora** do bloco, logo abaixo; dentro do fence o parser não reconhece e o card não sincroniza.
- O plugin acrescenta sozinho um `^q-xxxx` depois do bloco depois da primeira sincronização; não mexa nele.
- **Deck é automático pela pasta** (`folderBasedDecks`): card em `MATERIAS/*.md` cai no deck `MATERIAS`, em `Erradas/*.md` no `Erradas`, em `LTM ISS SANTOS/*.md` no da pasta. Não dá para escolher deck por card.
- Depois de escrever, avise o Pedro que ele ainda precisa sincronizar dentro do Obsidian ("Update Anki from current note" ou "Update Anki from vault"); você não consegue disparar.

## Cuidados

- **O modo "inline" do plugin colide com o cofre.** Com "Inline cards" ligado, ele varre qualquer `Frente::Verso` solto, e o cofre usa `[dom:: N]`, `[peso:: N]`, `[cad:: N]`, `[prox:: N]` em quase todo heading. Já gerou cards fantasma tipo "[x] status [dom" (28/09/2026). Antes do primeiro lote, confirme que "Inline cards" está **desligado**; se aparecerem mais cards do que blocos que você escreveu, ache os extras via AnkiConnect (`findNotes`/`notesInfo` no deck) e apague com `deleteNotes`.
- **Seja mais conservador que nas questões**: o erro persiste numa fila de repetição espaçada por semanas. Se a ancoragem for frágil (parafraseando demais, ou juntando dois trechos distantes), deixe de fora e avise.
- Card de número, prazo ou data só nasce com o artigo lido na nota; o verso diz também o valor que a banca costuma trocar, e esse valor tem de existir num artigo vizinho da mesma nota.
