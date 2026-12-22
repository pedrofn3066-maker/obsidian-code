# Registro do lote (Passo 7 da /aula; vale para /revisao, /slot, /vespera e /caderno)

Roda sozinho, sem pedir "sim", **antes** da mensagem da correção (ordem fixa do Passo 5). Um comando por lote:

```bash
python3 PY/aula-registrar.py - <<'JSON'
{ "lote": "3", "origem": "/aula", "inicio": "14:05", "itens": [ … ] }
JSON
```

O script grava o log (`Questoes/Aula/AAAA-MM-DD.md`), a entrada de cada erro em `Erradas/ERRO <MATÉRIA>.md` no layout do `/tirar-duvida`, a análise enxuta em `Claude/Claude - <Nota>.md` com a linha no Controle de Estudos Diários, o grifo vermelho na nota, roda `erros-dias.py`, `aula-diario.py`, `erros-banco.py`, `learnkit-erros.py --gravar` (baralhos de erros do LearnKit em `LearnKit/Erros/`, todas as matérias) e as conferências, e imprime o relato. **Não escreva essas notas à mão nem leia os layouts de outras skills**: o layout está no script. `--dry` mostra sem gravar; `--modelo` imprime um JSON completo de exemplo.

Se sair `ERRO: …`, nada foi gravado: corrija o JSON e rode de novo. Lote repetido é pulado (o script reconhece lote + heading + conceito). `ATENÇÃO` no relato pede conferência à mão do arquivo citado.

## Campos

**Do lote:** `lote` (`1`, `2`… na `/aula`; `R1`… `/revisao`; `P1`… `/slot`; `V1`… `/vespera`; `CD1`… `/caderno`), `origem` (entra no título da entrada: `/aula`, `/revisao S1`, `/slot S3`), `inicio` (ver abaixo) e `hora` opcional (só entra no título da entrada de erro).

**Causa (desde 04/12/2026):** item errado aceita `causa` (`d` não sabia, `a` desatenção, `e` exceção, `!` tinha certeza) quando ela já é conhecida no registro; errado com `conf: "!"` vira `confianca` sozinho. O normal é a causa chegar depois da correção: aí rode `python3 PY/aula-registrar.py --causa <AAAA-MM-DD> <lote> "d, a"` (um valor por linha errada do lote, na ordem do log). Vai na coluna `Causa` do log, vira o `erro_tipo` da nota `(aula)` do Diario e a `causa` do banco de erros.

**Tempo (desde 04/12/2026):** ao **mostrar** as questões do lote (ou da bateria), rode `date +%H:%M` e guarde a saída; no registro, mande-a como `"inicio"`. O script divide o tempo do lote (até 180 min) pelos itens, grava na coluna `Seg` do log, e o `aula-diario.py` soma isso no `tempo_min` do Diario. O fim é o relógio da máquina na hora do registro, então use o `date` da mesma máquina que roda o script (na nuvem o relógio é UTC, e tudo bem: só a diferença conta). Lote sem `inicio` fica sem tempo, e o relato avisa.

**De cada item:**

| Campo | Valor |
| --- | --- |
| `heading` | `[[Nota#Heading exato]]`, sem alias, no **heading mais específico onde o conceito está escrito** (o `###` do território). O plano credita o item ao tópico cujo heading é esse ou o contém. Conceito escrito num vizinho fora do heading pedido: grave no vizinho e diga na correção que o ✓ do plano não marca sozinho ali. O script recusa heading que não existe. |
| `conceito` | a ideia em até ~12 palavras, sem `|`. Número de dispositivo sozinho não é conceito. **Conceito que já está no log volta com a redação exata** (copie da saída da `aula-fila.py`: a fila junta o histórico pelo texto). |
| `resultado` | `certa`, `errada` ou `certa-motivo-errado`. Lacuna com duas partes: `errada` se uma falhou. |
| `angulo` | `definição`, `caso prático`, `exceção`, `comparação` ou `sequência` (conta para o dominado: 2 certas seguidas em **dias** e ângulos diferentes). |
| `marcou`, `gab` | letra, ou `Certo`/`Errado` no drill. |
| `estilo` | `FGV` (padrão desde 05/12/2026, a banca-alvo de `PY/banca_alvo.py`), `FCC` nos logs antigos, ou `drill`. |
| `conf` | `!` certeza, `?` sem certeza (dúvida ou chute), vazio se ele não marcou (o relato avisa: lembre-o numa linha). |
| `nivel` | `iniciante`, `intermediário` ou `avançado`. |
| `questao` | em toda questão que veio do banco, também reescrita ou encurtada, em qualquer skill: `<idCaderno>:Q<n>` (caderno do TEC) ou `<prova>#Q<n>` (prova resolvida, nome do arquivo sem `.md`), várias separadas por vírgula. |

**Item combinado:** em vez de `heading`/`conceito`/`resultado`, use `"pontos": [{heading, conceito, resultado}, …]`, um por ponto, cada um no seu heading. `errada` só no ponto que o Pedro errou (a alternativa marcada veio dele, ou a certa veio dele e ele não a marcou); os outros ficam `certa`. Vira uma linha de log por ponto.

**Não entram:** o pré-teste do Passo 3. O aquecimento é um lote comum.

## Bloco `erro` (obrigatório em `errada` e `certa-motivo-errado`)

| Campo | Valor |
| --- | --- |
| `caderno` | `ERRO <MATÉRIA>` da matéria do heading (`ls Erradas`). Não existe: pergunte antes de criar. |
| `materia`, `tema`, `resumo` | rótulos do título: `… · <materia> · Treino de <tema> pela <origem> (…) — <resumo>`. O `resumo` é o conceito em poucas palavras. |
| `enunciado`, `alternativas` | completos, como saíram no chat (`{"A": "…", …}`; drill não tem alternativas). O script pinta o gabarito de verde e a marcada de vermelho. |
| `resposta` | abre com o **conceito** em linguagem simples (regra do endereço); 2 a 5 linhas; por que a marcada erra; núcleo em `==termo==`; grifos `<span class="g-prazo">`, `g-cond`, `g-comp`, `g-num` só no dado que a banca troca. |
| `fonte` | `nota:linha` e `PDF (arquivo, p. N)`. |
| `quadro` | opcional, tabela Markdown de 2 a 4 colunas, quando há comparação ou a banca embaralha itens. |
| `pegadinha`, `macete` | opcionais, uma linha, só com conteúdo de verdade. Reincidência: diga aqui. |
| `literal` | opcional, `{"titulo": "art. 12, V, LC 87/96", "texto": "…"}`, da fonte lida no Passo 1, quando a banca cobra literalidade. |
| `tutor` | 3 a 4 linhas para `Claude/` (o que ele precisa lembrar na hora da prova, com `==termo==`). Com ele, o script grava a análise enxuta (Explicação, Quadro, Na matéria). `quadro_tutor` troca o quadro, se o do caderno não servir. |
| `grifos` | `[{"nota": "MATERIAS/<nota>.md", "linha": 812, "trecho": "filhos menores"}]`: o **dado exato que o Pedro trocou**, copiado da linha lida, no resumo da nota **e** no `Texto literal` do mesmo dispositivo, quando houver. Trecho curto, sem marcação no meio, nunca a linha toda. Nunca em heading, wikilink, frontmatter, bloco de código, lupa ou ponte. Dispositivo que a nota não traz: sem grifo, e diga "não está na nota" na correção. |
| `heading` | opcional: o link de "Na matéria" (padrão: o heading do ponto errado). |

Texto com várias linhas usa `\n`; aspas dentro do texto, `\"`.

**Padrão comportamental** repetido na sessão (ex.: marcar Errado em item literal por desconfiança) não vai em cada entrada: acrescente **uma vez**, à mão, em "🎯 Mapeamento de Pontos Cegos" do caderno.

## Relato

Linha `🧱 DESTRAVAR`: tópico com erro repetido, siga `_shared/destravar.md`. Linha `Questões reais do banco … abaixo da meta`: corrija no próximo lote. As duas são para você, não para colar.

Cole na mensagem da correção, em até 3 linhas, o que o script imprimiu: itens gravados, entradas no caderno, grifos, Diario e headings que receberam item.

**Concluído** quando o script rodou sem `ERRO`, cada `ATENÇÃO` foi conferida e o relato está na correção.
