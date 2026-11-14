---
name: caderno
description: 'Estuda um caderno do TEC já incorporado em Questoes/Cadernos/ (meta do Guruja ou outro) em lotes de 3 a 6 questões leves, com leitura de cada lote que decide o próximo, até cobrir todas as questões. Digite /caderno.'
disable-model-invocation: true
---

# Caderno (fazer o caderno do TEC no chat, até a cobertura)

Paths relativos à raiz do cofre (`nexus/`). O caderno já está no cofre (nota em `Questoes/Cadernos/<Matéria>/`, gravada pela `/absorver-caderno`). Aqui ele é **feito**: cada questão vira uma **questão leve** no chat, corrigida e registrada, até a **cobertura** fechar.

Vizinhos: a `/absorver-caderno` incorpora o caderno e extrai os pontos; a `/aula` treina um heading; a `/slot` cumpre o plano. A `/caderno` segue o caderno, questão por questão.

**Duas palavras-guia:**
- **Cobertura:** o caderno acaba quando **toda** questão foi coberta por um item corrigido e registrado, ou descartada com motivo. É ela, não o placar, que diz se terminou.
- **Questão leve:** a mesma cobrança da questão do TEC, com menos leitura. Não é cópia: é a questão destrinchada até sobrar o que testa o ponto.

Reaproveita, sem repetir aqui: **níveis, estilo FCC, regra do endereço, layout e resposta com confiança** são o Passo 4 de `.agents/skills/aula/SKILL.md`; **correção** é o Passo 5 de lá; **registro** é o `.agents/skills/aula/registro.md`, (um comando por lote, `PY/aula-registrar.py`), com `Lote` = `CD1`, `CD2`… (numerados pelo dia), `origem` = `/caderno` e o campo `questao`.

**Economia de leitura.** Antes do primeiro lote, e só uma vez na sessão: `grep -n '^## Passo' .agents/skills/aula/SKILL.md` e leia com `offset`/`limit` só os Passos 4 e 5, mais o `registro.md`. O mapa do Passo 1 vale para a sessão inteira: marque você mesmo as questões cobertas e só rode o `caderno-mapa.py` de novo ao fechar.

## Passo 0 — escolher o caderno

1. Rode `python3 PY/caderno-mapa.py`. Ele lista os cadernos incorporados na janela da Meta Guruja (com a cobertura de cada um) e as atividades pendentes da meta.
2. O Pedro deu o caderno (`/caderno C04 DCON`)? Use. Senão, case a atividade pendente da meta com o caderno pela **disciplina** e pelos **assuntos** (`##`) da nota (a captura não traz o nome do caderno). Exemplo: #13 DCON Bloco D (controle, sistema tributário, finanças) ↔ o caderno DCON cujos `##` são esses temas.
3. Mais de um candidato: pergunte numa linha, com opção clicável, o de menor cobertura primeiro.

**Concluído** quando um caderno está escolhido e o `caderno-mapa.py "<nome>"` o acha sozinho.

## Passo 1 — mapa

Rode `python3 PY/caderno-mapa.py "<nome>"`: cada questão com assunto, status (errou, acertou, sem resposta), gabarito (`sem` = sem gabarito confiável), heading (da nota de pontos) e se já foi coberta. Mostre uma tabela curta por assunto (questões, cobertas, heading) e a ordem:
1. questão que ele **errou**;
2. assunto com mais questões (é o que a FCC repete);
3. **sem resposta**;
4. **acertou**.

Heading `?`: `python3 PY/achar-heading.py "<nota da matéria>" "<assunto>"`. Não achou: a questão fica `sem lastro no cofre` (vai para o `/triar-inbox`, não vira item).

Caderno já começado: siga só as pendentes (`--pendentes`) e diga em uma linha quantas faltam.

**Concluído** quando toda questão tem lugar na ordem ou motivo de descarte (`anulada`, `sem lastro no cofre`).

## Passo 2 — lote de questões leves

**Tamanho e nível:** o primeiro lote tem 4 questões, no nível do Passo 4 da `/aula` (heading sem item no log começa no iniciante). Depois, o tamanho e o nível vêm da **📍 Leitura** do lote anterior (Passo 3). Um lote fica num assunto ou em dois vizinhos.

**Gabarito:** quando a nota do caderno traz `sem gabarito confiável`, o gabarito sai da nota da matéria e da lei, lidos agora (Passo 1 da `/aula`). Se não dá para apontar a linha, a questão não vira item: `sem lastro no cofre`. Gabarito do TEC que contradiz o cofre: diga e pare naquela questão; a lei oficial manda.

**Layout da questão leve** (mais curto que o TEC, não idêntico):
- **Cabeçalho numa linha:** `**Q7** · IBS: exportação *(FCC · Barueri 2026)*`. Sem ID da questão nem nome completo do cargo.
- **Enunciado:** até 3 linhas, sem texto-base, sem "De acordo com a Constituição Federal" quando o tema já diz.
- **Alternativas:** A–E, uma por linha, cortadas até o detalhe que a banca troca. Mantenha as alternativas erradas reais (são os distratores da FCC), só encurtadas.
- **I, II, III:** vira julgamento das afirmações (`I certo/errado`), cada uma cortada até o ponto.
- **Questão grande** (caso, tabela, cálculo): destrinche e cubra com 1 ou 2 itens que testem os pontos dela; a questão conta como coberta.
- Combinado de 2 questões do caderno num item: vale no avançado, com `A ← Q3, C ← Q7` na correção.

Feche o lote com a linha de resposta com confiança do Passo 4 da `/aula`, com `X` no lugar das letras (`Q7 X!, Q8 X?`), nunca o gabarito.

**Concluído** quando cada item tem a questão de origem, o nível e a linha lida da nota ou da lei; o lote passa no teste do endereço; e termina com a linha de resposta.

## Passo 3 — corrigir, registrar, ler o lote

Na ordem fixa do Passo 5 da `/aula`: primeiro o registro, sem texto; depois uma mensagem só de texto com a correção item por item, a tabela parcial, o placar e, por último, a **📍 Leitura**. Nunca `AskUserQuestion` na vez da correção.

**Registro:** `registro.md`. Cada item leva no campo `questao` a chave que o `caderno-mapa.py` mostra (`<idCaderno>:Q<n>`; no combinado, `108013354:Q3, 108013354:Q7`). O heading é o mais específico do cofre onde o ponto está escrito.

**📍 Leitura** (o insight do lote, sempre, em até 4 linhas):
- **Padrão:** o que os erros têm em comum (termo trocado, contaminação de outra regra, número, leitura apressada), as ilusões de saber (`!` errado) e os chutes certos (`?` certo).
- **Próximo lote**, decidido por esta tabela (fonte única):

| Lote | Próximo lote |
| --- | --- |
| tudo certo, sem chute | +1 questão (até 6) e um nível acima |
| tudo certo, com chute | mesmo tamanho; o chute volta em outro ângulo |
| 1 erro | mesmo tamanho; o erro volta em outro ângulo, um nível abaixo |
| 2 erros ou mais, ou ilusão de saber | 3 questões, um nível abaixo, começando pelo erro |

O que volta (erro ou chute) ocupa **1 lugar** do próximo lote; o resto são questões pendentes do caderno, na ordem do Passo 1. Ponto que ele não entendeu: 3 linhas na correção e o heading anotado para a `/aula`.

- **Cobertura:** `x de N questões`.
- **Próximo passo** em texto, com a recomendação primeiro: o próximo lote (já descrito), trocar de assunto, ou fechar.

**Concluído** quando o script de registro rodou sem `ERRO`, cada item levou a chave em `questao`, e a Leitura saiu com o tamanho e o nível do próximo lote.

## Passo 4 — fechar

Quando a cobertura fecha ou o Pedro para: rode `python3 PY/caderno-mapa.py "<nome>"` e `python3 PY/aula-fila.py --calibracao`, e escreva a ficha:
- cobertura (`x de N`) e as questões pendentes, por assunto;
- tabela por lote (lote, assunto, placar) e placar total;
- ilusões de saber e chutes certos da sessão;
- **padrão da FCC** neste caderno em 1 ou 2 linhas (o que ela troca), registrado onde a regra 8 do `CLAUDE.md` manda;
- as `sem lastro no cofre`, para o `/triar-inbox`;
- **uma ação**: continuar o caderno, `/aula` num heading que travou, ou o próximo caderno da meta.

Cobertura completa de um caderno da meta: proponha acrescentar o número da atividade em `feitas:` de `SEFAZ RS/Meta Guruja.md` e só grave depois do "sim".

## Regras

- Só registra, como a `/aula`: nunca edita `MATERIAS/` além do grifo vermelho de erro, nem a nota do caderno (gravada por script), nem as notas do TEC em `Questoes/Diario/`.
- Texto do TEC não sai da nota do caderno: o item é reescrito, e o lastro é a nota da matéria e a lei, nunca o comentário do TEC.
- Só FCC: questão de outra banca no caderno vira questão leve em estilo FCC.
- Nunca invente artigo, número, prazo ou exceção. Sem linha lida, sem item.
- Português do Brasil, direto. Nunca commita nem apaga arquivo.
