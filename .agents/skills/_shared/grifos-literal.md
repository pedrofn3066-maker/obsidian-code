# Grifar texto literal de lei para revisão (concurso Auditor-Fiscal RFB, banca FGV)

Você lê `lote-N.txt` e aponta trechos para colorir. NÃO edite nenhuma nota nem outro arquivo: só escreva `grifos-N.tsv` nesta pasta.

Formato do lote: `=== título`, `[heading]`, `[o que a nota destaca]` (contexto: use para saber o que importa; não grife isso) e linhas `número| texto`.

Saída, uma por linha, separada por TAB:  número<TAB>categoria<TAB>trecho<TAB>ocorrência
- `trecho` é cópia EXATA de caracteres daquela linha (acentos, maiúsculas, pontuação), palavras inteiras, dentro de uma linha só.
- `ocorrência` só quando o trecho aparece mais de uma vez na linha e você quer a 2ª, 3ª… Senão omita.

Categorias:
- `prazo`: duração ou termo, com a unidade: "trinta dias", "cinco anos". Inclua o gatilho só se for a pegadinha ("dias úteis", "antes do desembaraço").
- `cond`: só a palavra-gatilho que proíbe, excepciona, restringe ou condiciona: "vedado", "salvo", "exceto", "somente", "desde que", "independentemente de", "ainda que", "poderá"/"deverá" SÓ quando a troca facultativo/obrigatório é a pegadinha.
- `comp`: órgão, ente ou autoridade que decide ou recebe a competência. Só quando a competência é cobrável, não em toda menção.
- `num`: percentual, valor, limite, fração, quórum. Número que mede tempo é prazo.
- `nucleo`: a expressão que É a regra e que a banca trocaria na alternativa errada: a consequência ("pena de perdimento", "não constitui fato gerador"), o elemento que define o conceito, o marco do fato gerador, o termo que separa um instituto do parecido. De 2 a 10 palavras. Pode conter um prazo/num/cond/comp dentro (mande as duas linhas); os outros quatro nunca se sobrepõem entre si.

Medida:
- O objetivo é que o Pedro abra o callout e o olho vá direto ao que importa. Cor demais não aponta nada: mire em 8% a 20% do texto colorido; nunca passe de 25% num callout.
- Todo callout recebe pelo menos 1 grifo. Artigo importante: 1 `nucleo` no caput, e nos parágrafos/incisos só o que distingue certo de errado. No máximo 1 `nucleo` por linha. Muitos incisos ficam sem nada, e tudo bem.
- Em rol (lista de incisos), grife em cada item no máximo a palavra-chave que identifica o caso, e só nos itens confundíveis ou destacados pela nota.
- Expressão mínima: "salvo", não a frase toda.
- Não grife numeração de artigo/inciso/lei, citação de norma entre parênteses, notas de redação, texto revogado, nem comentário que não seja o texto da norma.

Trabalhe lendo o lote de verdade, em partes (Read com offset/limit), e julgando artigo por artigo. Não gere os grifos por regex ou script de palavras-chave. Pode escrever o TSV em pedaços (Bash com heredoc `<<'X'` e >>, com TAB real; ou Write).
Ao terminar, confira com um script Python curto que cada trecho existe na linha indicada do lote e corrija os que falharem. Responda em até 5 linhas: quantos grifos por categoria e qualquer trecho de lei que pareça truncado ou estranho.

## Texto superado (não colorir)

Dispositivo que a nota ou o título do callout trata como revogado, superado ou desatualizado fica **sem cor** no ponto superado: a cor fixaria a resposta errada. Ex. de Aduaneira: 150% da multa qualificada (RA, art. 725), multa de 1% (RA, art. 711), decisão do Ministro em instância única (RA, art. 774, § 6º).

## Como rodar (quem coordena)

1. `python3 PY/grifar-literal.py extrair "MATERIAS/<nota>.md" <pasta temporária> --lotes 5` (pula callout já grifado); copie este arquivo para a pasta como `REGRAS.md`.
2. Um agente por lote, cada um escreve só o seu `grifos-N.tsv`.
3. Prévia: `python3 PY/grifar-literal.py aplicar "MATERIAS/<nota>.md" <pasta>`. Leia uma amostra e procure na nota "desatualizado", "superado" e "revogad" para tirar do TSV o que não vale mais.
4. Repita com `--gravar`, e valide com `python3 PY/grifos.py "MATERIAS/<nota>.md"`.
