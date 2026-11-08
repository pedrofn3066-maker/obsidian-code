---
name: absorver-caderno
description: 'Guarda o caderno do TEC inteiro (JSON do favorito 📚), extrai os pontos cobrados e treina com mini-itens FCC curtos, simples ou combinados. Digite /absorver-caderno.'
disable-model-invocation: true
---

# Absorver caderno (do caderno do TEC ao ponto cobrado)

Paths relativos à raiz do cofre (`nexus/`). Duas notas por caderno: a **nota do caderno** (`Questoes/Cadernos/`, texto do TEC inteiro, gravada só por script, decisão do Pedro de 06/11/2026) é a **base** dos itens; a **nota de pontos** (`Questoes/Pontos/`) é o que a skill escreve de cabeça própria: o conceito e o detalhe que a banca explora, ligado ao heading da matéria. Dos dois saem mini-itens no padrão da `/aula`: a questão do TEC é **destrinchada**, nunca reapresentada inteira.

**Palavra-guia: ponto cobrado.** Uma questão grande vira uma linha: *o que a banca testou* + *o detalhe que ela troca*. Cinco questões que testam o mesmo ponto são **um** ponto com contagem, e é essa repetição que mostra o que a FCC gosta de cobrar.

Reaproveita em vez de repetir: **estilo FCC, enunciado curto, regra do endereço, resposta com confiança e correção** são os Passos 4 e 5 de `.agents/skills/aula/SKILL.md` (leia os dois antes do primeiro lote). **Registro** é o `.agents/skills/aula/registro.md`, com `Lote` = `T1`, `T2`… Só FCC (regra 8 do `CLAUDE.md`): questão de outra banca rende o ponto, mas o mini-item sai em estilo FCC.

## Passo 0 — fonte

- **JSON do TEC (Mac):** o arquivo que ele apontar, ou o `tec-caderno-*.json` mais novo de `~/Downloads`. Leia só pelo resumo: `python3 PY/tec-pontos.py [<json>]`. Nunca abra o JSON inteiro.
- **Notas já gravadas:** `Questoes/Pontos/<nota>.md` e a nota do caderno de mesmo nome em `Questoes/Cadernos/` (pelo `pontos:` do frontmatter). Pule para o Passo 4 (serve na nuvem, onde não há Downloads).
- JSON `parcial` ou com `avisos`: diga o que faltou antes de seguir.
- A matéria vem do **nome do caderno**, como no Passo 1 do `/tec-erros`; sem casamento confiável, pergunte (`AskUserQuestion`), não crie nada.

**Concluído** quando a fonte está lida pelo resumo e a matéria definida.

## Passo 0b — guardar o caderno inteiro

Sem pedir aprovação (é cópia, não redação): `python3 PY/tec-caderno-nota.py <json> --materia "<matéria>"`. Grava `Questoes/Cadernos/<Matéria>/AAAA-MM-DD <Caderno>.md` (subpasta por matéria desde 08/11/2026; o `nota_caderno:` da nota de pontos leva esse caminho completo) com **todas** as questões (também as acertadas e anuladas), por assunto: enunciado, alternativas, gabarito ✅, o que ele marcou e o comentário do TEC recolhido. Regerar sobrescreve; não edite a nota à mão. JSON `parcial`: grave mesmo assim e diga quantas faltaram.

**Concluído** quando o script disse `gravado` e o número de questões bate com o `total` do JSON.

## Passo 1 — escolher o que vira ponto

O resumo já vem filtrado (`errou` e `sem_resposta`). Entram, nesta ordem:
1. questão que ele **errou** e que ainda não está em `Erradas/ERRO *` (`[no ERRO]` marca as que o `/tec-erros` já gravou: para elas não se cria erro de novo, só ponto);
2. questão **sem resposta**: a banca ensina mesmo sem ele ter feito;
3. questão **acertada** só se o ponto aparece em 2 ou mais questões do caderno (`--tudo`).

`anulada` e sem gabarito confiável ficam de fora, com uma linha dizendo quantas.

**Concluído** quando toda questão do resumo foi escolhida ou descartada com motivo.

## Passo 2 — extrair o ponto cobrado

Para cada questão escolhida, de **cabeça própria, nunca copiando**:
- **Conceito:** a regra que a alternativa correta afirma, em até ~25 palavras.
- **Detalhe trocado:** o que os distratores ou a marcada mexem (prazo, sujeito, abrangência, exceção, periodicidade).
- **Heading:** `python3 PY/achar-heading.py "MATERIAS/<nota>.md" "<assunto>"`. Não achou: `não está no cofre` (candidato a `/triar-inbox` ou `/absorver-pdf`, não se resolve aqui).
- **Lastro:** o fato vem da nota e do dispositivo, lidos agora (Passo 1 da `/aula`), não do comentário do TEC. Se o comentário contradiz o cofre, diga e pare naquele ponto: PDF ou lei oficial manda.

Agrupe pontos iguais num só, com a contagem de questões e o resultado dele (`errou 2 de 3`).

**Concluído** quando todo ponto tem conceito, detalhe trocado, heading (ou `não está no cofre`) e linha de lastro lida.

## Passo 3 — propor a tabela (sem gravar)

Mostre no chat a tabela por heading, mais repetido primeiro:

| Heading | Ponto cobrado | Detalhe trocado | Vezes | Pedro | Ref. TEC |
| --- | --- | --- | --- | --- | --- |

Mais 2 linhas de **padrão da FCC** neste caderno (ex.: "troca abrangência", "troca periodicidade"). Grave `Questoes/Pontos/AAAA-MM-DD <Caderno>.md` (frontmatter `tipo: pontos-tec`, `data`, `idCaderno`, `materia`, `nota_caderno: "[[Questoes/Cadernos/<mesmo nome>]]"`, a mesma tabela, `Ref. TEC` = `#idQuestao` sem texto da questão) **só depois do "sim"**. Padrão novo de cobrança da FCC vai onde a regra 8 do `CLAUDE.md` manda registrar.

**Concluído** quando o Pedro aprovou (ou recusou) e a nota foi gravada com a tabela aprovada.

## Passo 4 — mini-itens no chat

Lotes de 3 a 5 itens, ordem: ponto que ele errou e repete > ponto repetido no caderno > sem resposta > questão acertada da nota do caderno. Leia na nota do caderno só a(s) questão(ões) `### Q<n>` do item. Todo item segue o Passo 4 da `/aula` (A–E, endereço testado, rótulo `item ilustrativo (sem lastro de prova)`) e é **mais leve que a questão de origem**. O **nível** de cada item é o da tabela de níveis do Passo 4 da `/aula` (fonte única): o lote começa no **intermediário** (ponto simples com o detalhe trocado, ou combinado de 2 pontos do mesmo heading) e sobe para o **avançado** (combinado de headings diferentes, ou caso curto destrinchado) quando ele acerta. No combinado, os distratores são as **alternativas erradas reais** do caderno, encurtadas para o detalhe trocado, e embaixo vai de onde veio cada alternativa (`A ← Q3, C ← Q7`).

Questão grande (caso, tabela, cálculo) se **destrincha**: cada alternativa vira uma afirmação curta, e só as que testam um ponto entram em itens. Termine o lote com a linha de resposta com confiança (`1 B!, 2 D, 3 A?`).

**Concluído** quando cada alternativa de cada item aponta para uma linha lida (nota da matéria ou dispositivo), o combinado diz de que questão veio cada uma, e o lote passa no teste do endereço.

## Passo 5 — corrigir e registrar

Correção primeiro (Passo 5 da `/aula`), depois o registro do `registro.md`: log do dia com `Lote` = `T<n>`, errados no `Erradas/ERRO *`, grifo vermelho, `python3 PY/aula-diario.py`. Itens contam como questões feitas. Feche oferecendo outro lote do mesmo caderno ou parar.

**Concluído** quando o log tem uma linha por item e cada errado tem entrada no caderno.

## Regras

- O JSON fica em `~/Downloads`. Texto do TEC entra no cofre **só** pela nota do caderno, gravada pelo `PY/tec-caderno-nota.py`; nunca em `MATERIAS/`, na nota de pontos ou no caderno de erros. O lastro do item continua sendo a nota da matéria e a lei, não o comentário do TEC.
- Não escreve em `MATERIAS/` além do grifo vermelho do registro, nem em `Questoes/Diario/` pela mão (só o `aula-diario.py`). Nunca edita as notas do TEC (`/tec-erros`, `/importar-tec`).
- Nunca invente artigo, número, prazo ou exceção. Sem linha lida, sem item.
- Português do Brasil, direto. Nunca commita nem apaga arquivo.
