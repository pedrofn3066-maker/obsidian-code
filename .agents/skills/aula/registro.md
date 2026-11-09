# Registro da /aula (Passo 7)

Roda **sozinho, depois de a correção do lote já ter sido escrita no chat** (Passo 5: correção primeiro, ferramentas depois), sem pedir "sim" (pedido do Pedro, 13/10/2026): todo item feito, certo ou errado, fica registrado. Paths relativos à raiz do cofre.

## 1. Log do dia: `Questoes/Aula/AAAA-MM-DD.md`

Uma linha por **item**, certo ou errado. Se o arquivo do dia existe, acrescente linhas no fim da tabela; se não, crie (e a pasta, se faltar) a partir do molde:

```
---
tipo: aula-registro
data: 2026-10-13
---
# Treino /aula — 13/10/2026

| Lote | Heading | Conceito | Estilo | Ângulo | Marcou | Gab | Resultado | Caderno | Conf | Nível |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [[P2 - Direito Tributário#Lançamento]] | lançamento por homologação: paga antes, o Fisco confere depois | FCC | definição | B | D | errada | [[ERRO DIREITO TRIBUTÁRIO#13/10]] | ! | iniciante |
```

- **Heading:** wikilink `[[Nota#Heading exato]]` da nota de `MATERIAS/` (ou `SEFAZ RS/`), no **heading mais específico onde o conceito do item está escrito** (o `###` do território, não o heading que abriu a sessão). O `plano-dia.py` credita o item ao tópico cujo heading é esse ou o contém, então o filho também marca o pai. Conceito escrito num vizinho fora do heading pedido: grave no vizinho e diga no relato que o ✓ do plano não marca sozinho ali. Sem wikilink válido a linha não conta no painel. Sem `|` dentro das células (nada de alias no wikilink).
- **Conceito:** a ideia treinada em até ~12 palavras. Número de dispositivo sozinho não é conceito (regra do endereço, Passo 4). **Conceito que já está no log volta com a redação exata** (a fila `PY/aula-fila.py` junta o histórico pelo texto): copie da saída da fila, não reescreva.
- **Estilo:** `FCC` ou `drill` (Certo/Errado e lacuna). `IBAM` só aparece em logs antigos.
- **Ângulo:** `definição`, `caso prático`, `exceção`, `comparação` ou `sequência`. Conta para o critério de dominado (2 certas seguidas, em lotes e ângulos diferentes).
- **Resultado:** `certa`, `errada` ou `certa-motivo-errado`. Lacuna com duas partes: `errada` se uma falhou.
- **Caderno:** o wikilink da entrada gravada (item 2), ou `—` se o item foi certo limpo.
- **Conf (desde 27/10/2026):** a confiança que o Pedro declarou na resposta: `!` (certeza), `?` (chute) ou vazio (sem marca). Última coluna, de propósito: os scripts leem pelo cabeçalho (`aula-fila.py`, `aula-diario.py`, `revisao-fila.py`), então logs antigos sem ela continuam válidos. **Arquivo do dia que já existe sem a coluna:** acrescente `Conf` ao cabeçalho, `---` ao separador e uma célula vazia ao fim das linhas já gravadas, antes de acrescentar as novas. `python3 PY/aula-fila.py --calibracao` lê essa coluna: `!` com `errada` vira "ilusão de saber" (🎯 no histórico da fila) e `?` com `certa` vira "acerto frágil".
- **Nível (desde 06/11/2026):** `iniciante`, `intermediário` ou `avançado` (tabela no Passo 4 da `/aula`). Coluna depois de `Conf`, pelo mesmo motivo: os scripts leem pelo cabeçalho. Arquivo do dia sem a coluna: acrescente-a como manda o item `Conf`, com célula vazia nas linhas antigas.
- **Questão (desde 09/11/2026, só a `/caderno`):** a chave da questão do caderno que o item cobriu, `<idCaderno>:Q<n>` (o `PY/caderno-mapa.py` mostra a chave), várias separadas por vírgula no combinado. Coluna depois de `Nível`, pelo mesmo motivo; as outras skills deixam a célula vazia. Arquivo do dia sem a coluna: acrescente-a como manda o item `Conf`. É dela que o `caderno-mapa.py` tira a cobertura.
- **Item combinado = uma linha por ponto** (escolha do Pedro, 06/11/2026): cada ponto do item vai no **seu** heading, com o seu conceito, o mesmo `Lote` e o mesmo `Marcou`/`Gab`. `Resultado` por linha: `errada` só nas linhas cujo ponto o Pedro errou (a alternativa marcada veio dele, ou a alternativa certa veio dele e ele não a marcou); as outras ficam `certa`. Assim a fila acompanha cada conceito, e o item conta como N questões no Diario.
- O **pré-teste** do Passo 3 da `/aula` e o aquecimento não mudam o formato: o pré-teste não é registrado; o aquecimento é um lote comum.
- **Concluído** quando o lote tem uma linha por item e nenhuma linha repetida (confira o número do lote antes de acrescentar).

## 2. Errados → caderno de erros, no padrão do `/tec-erros`

Entra **todo item errado** e todo `certa-motivo-errado`. Acerto limpo só vai no log. O layout é **o mesmo do `/tec-erros`** (Passo 3) e do `/tirar-duvida` ("Arrumar o layout…"): leia esse trecho, não copie daqui. O que muda por ser item da `/aula`:

- **Enunciado e alternativas completos** na entrada, com a alternativa do gabarito em verde e a marcada em vermelho, e a linha `**Marquei:** 🟥 B · **Gabarito:** 🟩 D`. Item `drill`: `Marquei: 🟥 Errado · Gabarito: 🟩 Certo`.
- **Título:** `dd/mm hh:mm · <Matéria> · Treino de <tema> (estilo FCC, item ilustrativo, sem lastro de prova) — <o conceito em poucas palavras>`. O lastro é o dispositivo, não o item.
- **`[!success] Resposta`** abre com o **conceito** em linguagem simples; o dispositivo vem depois, na Fonte (regra do endereço). `📜 Texto literal` sai do PDF-fonte lido no Passo 1.
- **`🔗 Na matéria`** com `[[Nota#Heading exato]]`: obrigatório, porque a `aula-fila.py` e o `risco-heading.py` acham o erro por esse link. A Fonte traz `nota:linha` e `PDF (arquivo, p. N)`.
- **Qual caderno:** `Erradas/ERRO <MATÉRIA>.md` da matéria do heading. Sem caderno da matéria, pergunte antes de criar.
- **Dia:** `### dd/mm` antes da primeira entrada do dia; se o dia já tem bloco `[!calendar]-`, acrescente dentro dele, com um `>` a mais em toda linha (inclusive a que fecha a Resposta antes do 🧩 Quadro: `> >`, não `> > >`; regra "Callout irmão fecha o anterior" do `/tirar-duvida`). Depois de gravar o lote: `python3 PY/erros-dias.py "<caderno>"` (uma vez) e `grep -n '\[!.*\]-\]' "<caderno>"`, que tem de sair vazio. Se o script avisar "consertei N callout(s)", a entrada recém-gravada tinha um callout dentro do anterior: confira se ficou certa.
- **Padrão comportamental** repetido na sessão (ex.: marcar Errado em item literal por desconfiança) vai **uma vez** em "🎯 Mapeamento de Pontos Cegos", como no `/tec-erros` (Passo 4).
- Caderno novo sem link em `Questoes/Duvidas.md`: acrescente como o `/tec-erros` faz.
- **Análise tutor enxuta (pedido do Pedro, 13/10/2026):** cada erro também ganha uma entrada em `Claude/Claude - <Matéria>.md` (formato de `.agents/skills/tutor/salvar.md`, nota criada se faltar, heading `### DD/MM`, registro no `Claude - Controle de Estudos Diários.md`), **só com três blocos**: **Explicação do Tutor** (3 a 4 linhas, `==termo==` e grifos), **📊 Quadro de Confronto** e **🔗 Na matéria**. Sem Palácio, mapa conceitual, dica de comportamento nem texto literal (esse fica no caderno `ERRO`, que o painel lê). Sem pedir "sim".
- **Concluído** quando cada linha `errada` ou `certa-motivo-errado` do log tem a entrada no caderno e o link dela na coluna Caderno.

## 2b. Grifo vermelho do erro na nota (pedido do Pedro, 21/10/2026)

Para cada item `errada` ou `certa-motivo-errado`, grife **na nota** o trecho que o item testou, para ele ver o ponto fraco quando reler a matéria. Roda junto do item 2, sem pedir "sim".

- **Marcação:** `<mark style="background:rgba(255,0,0,0.25)">trecho</mark>` (vermelho; o amarelo `#fff88f` continua sendo o grifo do `/tirar-duvida`). Pode ficar dentro ou fora de `g-prazo`/`g-cond`/`g-comp`/`g-num`; não aninhe dois vermelhos.
- **Onde:** o **dado exato que o Pedro trocou** (ex.: `filhos menores`, `salga, secagem ou desidratação`), no resumo da nota **e** no `Texto literal` recolhido do mesmo dispositivo, quando houver. Trecho curto, nunca a linha toda. Já tem vermelho ali (erro anterior): não duplique, só acrescente se o dado for outro.
- **Nunca:** lupa, ponte, heading, tracker, frontmatter, wikilink, bloco de código, callout de resposta. Nada de acrescentar ou reescrever texto: o texto sem os spans tem de ser o mesmo.
- **Dispositivo que a nota não traz:** não acrescente (isso é `/triar-inbox` ou `/absorver-pdf`); diga no relato "não está na nota".
- **Edição:** por índice de linha em Python (NBSP escondido), nunca `old_string` exato. Valide:
  ```bash
  python3 PY/grifos.py "<nota>"
  git show HEAD:"<nota>" | python3 PY/grifos.py --limpo - > "$TMPDIR/antes.md"
  python3 PY/grifos.py --limpo "<nota>" > "$TMPDIR/depois.md"
  diff "$TMPDIR/antes.md" "$TMPDIR/depois.md" | grep -v '<mark' | head   # só pode mudar <mark>
  ```
  Se a nota tinha alteração não commitada antes, compare com a cópia que você leu antes de editar.
- **Reincidência:** o vermelho fica. Quando o Pedro dominar o ponto (fila `Dominados`), ele mesmo remove ou pede para remover.
- No relato (item 5) acrescente: `grifei em vermelho: <trechos> (nota:linha)`.

## 3. Filas

A fila de revisão (`python3 PY/aula-fila.py`) lê o mesmo log e não precisa de passo extra: usa o que foi gravado no item 1.

## 4. Diario (itens contam como questões feitas)

Depois do log, rode `python3 PY/aula-diario.py` (só o dia de hoje; `--dry` mostra sem gravar). Ele regera `Questoes/Diario/AAAA-MM-DD <Matéria> (aula).md`, uma nota por matéria do dia: `total` = itens, `acertos` = só `certa` (`certa-motivo-errado` conta como erro), `origem: aula`, e em `## Erros a revisar` cada heading com erro como `- Heading — acertos/total`. É idempotente (regera do log, sem duplicar) e preserva `slot`, `tempo_min`, `erro_tipo` e `tec` se o Pedro os preencheu. Confira com `python3 PY/validar-cadernos.py "Questoes/Diario/<nota>.md"`.

## 5. Relato (3 linhas)

`Registrei N itens (x certos, y errados) em Questoes/Aula/…` · `y entrada(s) em <caderno>` · `Diario: <nota>(s) (aula) atualizada(s)` · `headings: <sub-headings que receberam item>`.

Desde 16/10/2026 a `/aula` alimenta o `Diario` (pedido do Pedro), então os itens contam para Plano do dia, Ganho potencial e Fila de reforço. As notas `(aula)` ficam distinguíveis por `origem: aula`; `Painel/` ainda não lê `Questoes/Aula/` diretamente.
