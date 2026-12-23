---
name: absorver-caderno
description: 'Guarda o caderno do TEC inteiro (JSON do favorito 📚), extrai os pontos cobrados e passa o treino para a /caderno. Digite /absorver-caderno.'
disable-model-invocation: true
---

# Absorver caderno (do caderno do TEC ao ponto cobrado)

Paths relativos à raiz do cofre (`nexus/`). Duas notas por caderno: a **nota do caderno** (`Questoes/Cadernos/`, texto do TEC inteiro, gravada só por script, decisão do Pedro de 06/11/2026) é a **base** dos itens; a **nota de pontos** (`Questoes/Pontos/`) é o que a skill escreve de cabeça própria: o conceito e o detalhe que a banca explora, ligado ao heading da matéria. Dos dois sai o treino da `/caderno` (Passo 4).

**Palavra-guia: ponto cobrado.** Uma questão grande vira uma linha: *o que a banca testou* + *o detalhe que ela troca*. Cinco questões que testam o mesmo ponto são **um** ponto com contagem, e é essa repetição que mostra o que a banca gosta de cobrar.

Banca-alvo FGV (regra 6 do `CLAUDE.md`); caderno FCC e de outra banca também rende ponto, com a banca na tabela. Lotes `T1`, `T2`… nos logs antigos são o treino que esta skill fazia até 09/11/2026.

## Passo 0 — fonte

- **JSON do TEC (Mac):** o arquivo que ele apontar, ou o `tec-caderno-*.json` mais novo de `~/Downloads`. Leia só pelo resumo: `python3 PY/tec-pontos.py [<json>]`. Nunca abra o JSON inteiro.
- **Notas já gravadas:** `Questoes/Pontos/<nota>.md` e a nota do caderno de mesmo nome em `Questoes/Cadernos/` (pelo `pontos:` do frontmatter). Pule para o Passo 4 (serve na nuvem, onde não há Downloads).
- JSON `parcial` ou com `avisos`: diga o que faltou antes de seguir.
- A matéria vem do **nome do caderno**, como no Passo 1 do `/tec-erros`; sem casamento confiável, pergunte (`AskUserQuestion`), não crie nada.
- **Bloco do QuestFlow resolvido no TEC** (`<MATÉRIA> - Bloco <romano> - <BANCA> (Fiscal 4.0) VINTEUM`, desde 01/12/2026, ou do Sprint AFRFB, desde 23/12/2026, com "Bloco … - Extra" e "Suprassumo …"; se o nome não disser o curso, o `qf-diario.py` pede `--disciplina <id>`): o Diario é do `python3 PY/qf-diario.py <json> "<exceções>" --slot <slot>`, não desta skill. Se o Pedro mandou as exceções (`Q3 ?, Q7 d, Q12 !`), rode a prévia, mostre e grave com `--gravar` depois do "sim", antes do Passo 0b. Caderno já guardado sem resposta (os VINTEUM de 08/11): o Passo 0b regrava a nota com as respostas dele, e a nota de pontos que já existe só ganha as linhas novas (os erros dele), propostas no Passo 3.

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

Mais 2 linhas de **padrão da banca do caderno** (FGV ou FCC) (ex.: "troca abrangência", "troca periodicidade"). Grave `Questoes/Pontos/AAAA-MM-DD <Caderno>.md` (frontmatter `tipo: pontos-tec`, `data`, `idCaderno`, `materia`, `nota_caderno: "[[Questoes/Cadernos/<mesmo nome>]]"`, a mesma tabela, `Ref. TEC` = `#idQuestao` sem texto da questão) **só depois do "sim"**. Padrão novo de cobrança da FCC vai onde a regra 6 do `CLAUDE.md` manda registrar.

**Concluído** quando o Pedro aprovou (ou recusou) e a nota foi gravada com a tabela aprovada.

## Passo 4 — treinar o caderno

Desde 09/11/2026 o treino do caderno incorporado é da `/caderno` (`.agents/skills/caderno/SKILL.md`): questões leves em lotes de 3 a 6, com leitura de cada lote e cobertura por questão (`PY/caderno-mapa.py`). Depois de gravar a nota de pontos, ofereça em uma linha seguir com a `/caderno` neste caderno, ou parar.

**Concluído** quando o Pedro escolheu seguir com a `/caderno` ou parar.

## Regras

- O JSON fica em `~/Downloads`. Texto do TEC entra no cofre **só** pela nota do caderno, gravada pelo `PY/tec-caderno-nota.py`; nunca em `MATERIAS/`, na nota de pontos ou no caderno de erros. O lastro do item continua sendo a nota da matéria e a lei, não o comentário do TEC.
- Não escreve em `MATERIAS/` além do grifo vermelho do registro, nem em `Questoes/Diario/` pela mão (só o `aula-diario.py` e, para bloco do QuestFlow, o `qf-diario.py`). Nunca edita as notas do TEC (`/tec-erros`, `/importar-tec`).
- Nunca invente artigo, número, prazo ou exceção. Sem linha lida, sem item.
- Português do Brasil, direto. Nunca commita nem apaga arquivo.
