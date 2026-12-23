---
name: caderno
description: 'Caderno de questões de um bloco de matéria (como os do Guruja): baterias de 15 a 25 questões em rodízio por todos os tópicos do bloco, tiradas do TEC, da fila de revisão e das provas antigas, até cobrir o bloco. Também faz um caderno do TEC sozinho. Digite /caderno.'
disable-model-invocation: true
---

# Caderno (um bloco da matéria em baterias, até a cobertura)

Paths relativos à raiz do cofre (`nexus/`). Um caderno do Guruja é um **bloco** de uma nota de `MATERIAS/` (`# Bloco A:` de `P2 - Direito Tributário.md` = Conceito, Classificação, Natureza jurídica, Espécies e Limitações). A `/caderno` monta esse caderno no chat: **baterias** de 15 a 25 questões em **rodízio** pelos tópicos do bloco, tiradas dos bancos que o cofre já tem, corrigidas e registradas até a **cobertura** do bloco.

**Palavras-guia:**
- **Bateria:** 15 a 25 questões de uma vez, respondidas em bloco e corrigidas em bloco, como na `/slot`.
- **Rodízio:** nenhuma bateria fica num tópico só. Toda bateria passa por **todos** os tópicos (`##`) do bloco, e dentro deles pelos sub-headings, antes de repetir um.
- **Lastro:** a questão sai de um banco (TEC, fila, prova) e o fato sai da nota e da lei, lidas agora. Sem linha lida, sem questão.
- **Cobertura:** o bloco fecha quando toda questão de banco ligada a ele foi coberta ou descartada com motivo, e todo tópico tem item certo no log.

Vizinhos: a `/aula` ensina e aprofunda um heading (é para lá que vai o que travar); a `/slot` cumpre o Plano do dia; a `/revisao` puxa as filas de todas as matérias. A `/caderno` treina um bloco inteiro, misturado.

Reaproveita, sem repetir aqui: **níveis, estilo da banca-alvo (FGV), regra do endereço e resposta com confiança** são o Passo 4 de `.agents/skills/aula/SKILL.md`; **correção** é o Passo 5 de lá; **registro** é o `.agents/skills/aula/registro.md`, um comando por bateria (`PY/aula-registrar.py`), com `Lote` = `CD1`, `CD2`… (numerados pelo dia), `origem` = `/caderno` e o campo `questao`. Antes da primeira bateria, e só uma vez na sessão: leia `.agents/skills/_shared/questao-nucleo.md` (resumo desses dois passos) e o `registro.md`; não abra a `/aula`.

## Passo 0 — escolher o bloco

1. O Pedro deu matéria e bloco (`/caderno DTRIB Bloco A`)? Use. Deu só a matéria: `python3 PY/bloco-banco.py "<nota>" --blocos` lista os blocos com os tópicos; pergunte qual, com opção clicável.
2. Não deu nada: use o bloco do slot atual no `python3 PY/plano-dia.py --texto`, ou pergunte qual bloco.
3. Deu o nome de **um caderno do TEC** (`/caderno C04 DTRIB`, ou um VINTEUM `Completo`): é o ramo *Caderno avulso*, no fim.

**Concluído** quando a nota e o heading do bloco estão escolhidos e o `bloco-banco.py` os acha.

## Passo 1 — o banco do bloco

Rode `python3 PY/bloco-banco.py "<nota>" "<bloco>"` uma vez na sessão (`--pendentes` ao retomar um bloco já começado). Para cada tópico ele traz: log (itens, erros, `NUNCA TREINADO`), **fila** (volta hoje, ilusão de saber, dominado que vence, só acertos), **caderno de erros**, questões do **TEC** ligadas pela nota de pontos (chave `<idCaderno>:Q<n>`, status, gabarito, endereço) e questões das **provas** resolvidas (chave `<prova>#Q<n>`, endereço). No fim, os assuntos do TEC sem heading, com um tópico **sugerido** por palavras em comum.

- **Assuntos sem heading:** a sugestão do script é só um palpite. Leia a questão no endereço e decida: cabe num sub-heading do bloco (anote qual) ou fica de fora (é de outro bloco). Assunto marcado `?` ou de outro bloco não entra.
- Mostre uma tabela curta por tópico: questões de banco (TEC / provas / fila), **ano mais recente** do banco do tópico, não cobertas, nunca treinado, e a cota de cada tópico na bateria.

**Cotas:** cada tópico recebe pelo menos 2 questões por bateria; o resto se divide pelo peso de ameaça, nesta ordem: fila (volta hoje e ilusão de saber), erro no caderno de erros ou no TEC, tópico `NUNCA TREINADO`, mais questões de banco não cobertas.

- **Travas:** `python3 PY/destravar.py --notas "<matéria>"`. Tópico do bloco com trava aberta: ofereça destravar antes da bateria (`_shared/destravar.md`).

**Concluído** quando todo tópico do bloco tem cota e toda questão de banco listada tem um sub-heading ou motivo de fora (`outro bloco`, `anulada`, `sem lastro no cofre`).

## Passo 2 — montar a bateria

**Tamanho:** a primeira tem 20 questões; as próximas, o que a 📍 Leitura do Passo 3 decidir, entre 15 e 25. Pedro pediu outro número: vale o dele, dentro da faixa.

**Fontes**, preenchendo a cota de cada tópico nesta ordem. Siga `_shared/busca-questoes.md` (ordem de fontes, filtros, cotas, diversificação, anti-repetição, dificuldade, checklists); índice: `python3 PY/banco-questoes.py --bateria <N> --materias "<matéria>"`. **Provas fiscais (FGV, depois FCC reescrita) antes do TEC**; IBAM e outras bancas só como conteúdo reescrito em estilo FGV (item gerado sem questão pronta: rode antes `python3 PY/insumos-questao.py --heading "<Nota#Heading>" --n <N>`, siga a seção 10 de `_shared/busca-questoes.md` e cite na ficha o que veio de caderno, prova, nota e externa):
1. **Fila de revisão:** conceito que volta hoje ou ilusão de saber, com ângulo novo e a redação exata do conceito. Erro do caderno de erros volta no **mesmo ponto com outro ângulo**, sem repetir o enunciado.
2. **TEC:** questão não coberta do tópico, nesta ordem: errou, sem resposta, acertou. Vira **questão leve** (layout abaixo).
3. **Provas antigas:** questão não coberta marcada no tópico, lida no endereço `### Q<n>`, também em questão leve. Prova FCC entra como conteúdo, reescritas em estilo FGV.
4. **Nota:** sub-heading sem nenhuma questão de banco recebe uma questão lida da nota (iniciante se nunca treinado). É a única fonte sem banco, e serve para o rodízio não pular sub-heading.

Para ler cada questão de banco, use `python3 PY/questao-compacta.py "<arquivo>:<linha>" --nota "<Nota#Heading>"` (enxuta, com gabarito e lastro) em vez de abrir o bloco `### Q<n>` na mão.

Questão de banco já coberta só volta como fila (fonte 1). Nunca invente questão sem linha lida para fechar número: o tópico sem material fica abaixo da cota, e a falta é dita na tabela.

**Rodízio e nível:**
- Intercale os tópicos: duas seguidas do mesmo tópico só quando não há outro. Erros e ilusões de saber espalhados, não todos no começo.
- Dentro do tópico, sub-headings diferentes antes de repetir um.
- Nível por conceito, pela tabela do Passo 4 da `/aula` (sem histórico, iniciante; certo da última vez, um acima; errado, um abaixo). Questão leve de banco entra no nível dela. Até 1 em cada 5 pode ser **avançada combinada**: dois pontos de tópicos diferentes do bloco (`A ← Q3, C ← Q7` na correção).
- **Contrapeso** (pedido de 19/12/2026): em bloco de matéria pesada para ele, cerca de **1 em cada 4 ou 5 questões** (no máximo 20% da bateria) vem de uma matéria que ele domina mais: itens pendentes do Plano do dia (`plano-dia.py --texto`) ou conceitos vencidos da `aula-fila.py` nessa matéria. Vai **espalhado**, como respiro, nunca em bloco nem no começo. O contrapeso **não conta para a cobertura** do bloco, não entra na 📍 Leitura (que decide a próxima bateria só pelo bloco) e não ocupa vaga do bloco: as questões do bloco seguem sendo pelo menos 80% da bateria. Marque no cabeçalho (`**7** · contrapeso · AGP · eficiência`) e registre normalmente, sem o campo `questao` de chave do bloco quando a questão não for dele. Pedro pediu bateria só do bloco: sem contrapeso.

**Gabarito:** questão `gab sem` (sem gabarito confiável) tem o gabarito tirado da nota e da lei, lidas agora; se não dá para apontar a linha, ela não entra (`sem lastro no cofre`). Gabarito do TEC ou da prova que contradiz o cofre: diga e tire a questão; a lei oficial manda.

**Layout da questão leve** (a mesma cobrança, menos leitura; nunca cópia):
- **Cabeçalho numa linha:** `**7** · Espécies · taxa de polícia *(FCC · SEFAZ-SP 2025, reescrita)*`. Questão de nota, sem a fonte entre parênteses. Sem ID da questão nem nome completo do cargo.
- **Enunciado:** até 3 linhas, sem texto-base, sem "De acordo com a Constituição Federal" quando o tema já diz.
- **Alternativas:** A–E, uma por linha, cortadas até o detalhe que a banca troca. Mantenha os distratores reais, só encurtados.
- **I, II, III:** vira julgamento das afirmações (`I certo/errado`), cada uma cortada até o ponto.
- **Questão grande** (caso, tabela, cálculo): destrinche em 1 ou 2 itens que testem os pontos dela; a questão conta como coberta.

Bateria acima de 15: mande em duas mensagens seguidas, sem esperar resposta entre elas. A última linha é o molde, só os números, um por linha:

```text
Responda um por linha (! certeza, ? chute):
1
2
3
```

Aceite também tudo numa linha (`1 A! 2 D 3 B?`). Nunca mostre gabarito no molde.

**Concluído** quando a bateria tem entre 15 e 25 questões, passa por todos os tópicos do bloco, cada questão tem sub-heading, nível, fonte (chave do banco ou linha da nota) e linha lida da nota ou da lei, e passa no teste do endereço.

## Passo 3 — corrigir, registrar, ler a bateria

**Ordem fixa** do Passo 5 da `/aula`: primeiro o registro, sem texto; depois uma mensagem só de texto com a correção, a tabela, o placar e a **📍 Leitura**. Nunca `AskUserQuestion` na vez da correção.

- **Registro:** `registro.md`, um comando para a bateria inteira, cada linha no heading mais específico onde o ponto está escrito. Questão de banco leva no campo `questao` a chave do Passo 1 (`<idCaderno>:Q<n>` ou `<prova>#Q<n>`; no combinado, as duas separadas por vírgula). Fila e nota: `questao` vazio.
- **Correção enxuta:** certa sem chute, 1 linha; certa com `?`, errada ou `certa-motivo-errado`, 2 a 4 linhas com o conceito, por que a marcada erra e a fonte.
- **Placar por tópico** na tabela, mais ilusões de saber (`!` errado) e chutes certos (`?` certo).
- **📍 Leitura** (até 4 linhas):
  - **Padrão:** o que os erros têm em comum (termo trocado, contaminação de outro tópico, número, leitura apressada).
  - **Próxima bateria**, por esta tabela (fonte única):

| Bateria | Próxima |
| --- | --- |
| ≥ 85%, sem ilusão de saber | +5 questões (até 25), um nível acima nos tópicos limpos |
| 60–84% | mesmo tamanho; os erros voltam em outro ângulo, um nível abaixo |
| < 60% ou 3 ilusões de saber ou mais | 15 questões, um nível abaixo, metade nos tópicos que erraram |

  Erros e chutes desta bateria voltam na próxima, no máximo 1 em cada 4 questões; o resto são questões de banco ainda não cobertas.
  - **→ /aula:** tópico com 2 erros ou mais, erro por desconhecimento ou ilusão de saber. Ganha 3 linhas na correção e o heading anotado; a aula longa não é aqui.
  - **Travou (`🧱 DESTRAVAR` no relato):** siga `_shared/destravar.md`. O tópico sai do rodízio até a explicação e volta com 2 questões; a regra de passar por todos os tópicos cede a isso.
  - **Cobertura:** `x de N questões de banco` e os tópicos ainda sem item certo.
- **Próximo passo** em texto, recomendação primeiro: a próxima bateria (já descrita), `/aula` no primeiro heading da lista, ou fechar.

**Concluído** quando o script de registro rodou sem `ERRO`, cada `ATENÇÃO` foi conferida, toda questão de banco levou a chave em `questao`, e a Leitura saiu com o tamanho e o nível da próxima bateria.

## Passo 4 — fechar

Quando a cobertura fecha ou o Pedro para: rode `python3 PY/bloco-banco.py "<nota>" "<bloco>" --pendentes` e `python3 PY/aula-fila.py --calibracao`, e escreva a ficha (com a linha **Ficha da bateria**, seção 9 de `_shared/busca-questoes.md`):
- cobertura (`x de N`), as questões pendentes por tópico e os tópicos sem item certo;
- tabela por bateria (lote, questões, placar) e placar por tópico;
- ilusões de saber e chutes certos da sessão;
- **padrão da banca** neste bloco (FGV quando houver prova FGV; senão, o que a FCC cobrou, como conteúdo) em 1 ou 2 linhas (o que ela troca, que comando usa, em que anos), tirado das provas FCC que cobraram os tópicos (`python3 PY/provas-recorrencia.py --heading "<Nota#Heading>"` nos tópicos com mais provas) e não só desta bateria, registrado onde a regra 6 do `CLAUDE.md` manda;
- as `sem lastro no cofre`, para o `/triar-inbox`, e os assuntos do TEC que ficaram sem heading;
- a lista *→ /aula* e **uma ação**: outra bateria, `/aula` no ponto mais fraco, ou o próximo bloco.

Cobertura completa de um bloco: diga no relatório final, sem gravar nada além do registro.

## Ramo: Caderno avulso (um caderno do TEC sozinho)

Quando o Pedro nomeia um caderno (Passo 0, item 3). `python3 PY/caderno-mapa.py "<nome>"` dá o mapa (questões por assunto, status, gabarito, heading, coberta), e `--pendentes` só as que faltam. As baterias seguem os Passos 2 e 3, com duas trocas: a fonte é só o caderno (erradas primeiro, depois o assunto com mais questões, sem resposta e acertou), e o **rodízio** é pelos assuntos (`##`) do caderno. Heading `?`: `python3 PY/achar-heading.py "<nota>" "<assunto>"`; sem heading achado, a questão fica `sem lastro no cofre`. Fecha como no Passo 4, com o `caderno-mapa.py` no lugar do `bloco-banco.py`.

**Bloco do QuestFlow** (`<MATÉRIA> - Bloco <romano> - <BANCA> (Fiscal 4.0) VINTEUM`, desde 01/12/2026, ou do Sprint AFRFB, desde 23/12/2026, com "Bloco … - Extra" e "Suprassumo …"; se o nome não disser o curso, o `qf-diario.py` pede `--disciplina <id>`): é o que o Plano do dia pode dar como *Caderno do slot*, e ali ele **mede** a lacuna no TEC. Se o bloco ainda não foi resolvido no TEC (sem nota no Diario com aquele `bloco_qf`), avise que a `/caderno` antes gasta as questões e recomende resolver no TEC primeiro (📚 + exceções → `PY/qf-diario.py`) e voltar aqui depois, nas erradas e nos `?`.

## Regras

- Só registra, como a `/aula`: nunca edita `MATERIAS/` além do grifo vermelho de erro, nem as notas de `Questoes/Cadernos/`, `Questoes/Provas/` ou `Questoes/Diario/`.
- Texto do TEC e da prova não sai da nota deles: a questão leve é reescrita, e o lastro é a nota da matéria e a lei, nunca o comentário do TEC.
- Estilo FGV, foco RFB (legislação estadual só como noção). Nunca invente artigo, número, prazo ou exceção.
- Português do Brasil, direto. Nunca commita nem apaga arquivo.
