---
name: voz-autoral
description: Audita e reescreve textos para remover assinaturas de escrita gerada por IA (dramatização, enumeração mecânica, metacomentário, simetria espelhada, regra de três, paralelismo negativo, conectivos formulaicos, léxico inflacionado, ritmo metronômico) e também compõe textos novos já livres dessas marcas. Use SEMPRE que o usuário pedir para "tirar cara de IA", "despadronizar", "humanizar", "deixar mais natural", "não parecer ChatGPT", "revisar para banca", "adequar academicamente", ou enviar um trecho perguntando se soa artificial — mesmo que o pedido seja informal ("dá uma limpada nisso", "ficou robótico"). Use também, de forma preventiva, quando o usuário pedir para ESCREVER prosa contínua que será submetida a leitura humana avaliadora (dissertação, artigo, discursiva, parecer, relatório, ofício).
---

# Voz autoral

Modelos de linguagem não escrevem mal: escrevem na **média**. O resultado é competente e anônimo. O texto denuncia autoria de máquina por meio de **assinaturas** — regularidades formais que nenhum autor humano produz com aquela constância.

Remover assinaturas não é disfarce nem jogo contra detectores automáticos (que erram muito e não são árbitros confiáveis). É devolver ao texto o raciocínio específico de quem assina embaixo. Um capítulo em que não se identifica a posição do autor é um capítulo fraco, independentemente de como foi produzido.

## O lastro é intocável

**Lastro** é o conteúdo que sustenta o texto: fatos, dispositivos legais, números, jurisprudência, referências, cadeia argumentativa, terminologia técnica consagrada.

A reescrita opera **apenas** sobre a forma. Nunca acrescente fato, fonte, exemplo, autor, data ou dispositivo que não esteja no original. Quando a correção de uma assinatura exigir substância nova — trocar um exemplo genérico por um concreto, converter neutralidade em tese, preencher uma contextualização vazia — **não invente: registre como pendência de autoria** e devolva ao usuário. Essa é a diferença entre corrigir e falsificar.

Segundo intocável: **registro**. Humanizar não é informalizar. Em texto acadêmico, jurídico ou militar, a cura da assinatura de IA é precisão e assimetria, não gíria, contração ou coloquialismo. Nunca "solte" o tom para parecer humano.

## Dois modos

Identifique qual está em jogo antes de agir:

- **AUDITAR** — o usuário traz texto pronto (colado, .docx, .pdf, .md). Aplique o protocolo de varredura abaixo.
- **COMPOR** — o usuário pede um texto novo. Não há varredura; aplique as regras de composição da seção final e, ao terminar, releia o próprio produto contra o catálogo de assinaturas antes de entregar.

---

## Protocolo de varredura (modo AUDITAR)

### 1. Medir antes de opinar

Rode o script de diagnóstico. Ele conta o que o olho não conta: distribuição de comprimento de frase, palavras iniciais repetidas, uniformidade de parágrafo, travessões, e ocorrências do léxico marcado.

```bash
python3 scripts/varredura.py <caminho-do-arquivo>
```

Aceita `.txt`, `.md`, `.docx`. Para `.pdf`, extraia o texto antes (consulte a skill `pdf-reading`). Se o texto veio colado no chat, salve em `/tmp/texto.txt` e rode ali.

O script diagnostica; ele **não** reescreve. As reescritas são sempre suas, caso a caso.

### 2. Classificar cada ocorrência

Percorra o texto contra o catálogo de assinaturas (seção seguinte). Para cada trecho marcado, registre: trecho original, classe da assinatura, reescrita proposta.

Critério de conclusão: **toda** ocorrência apontada pelo script foi julgada — inclusive as julgadas como falso positivo. Um marcador usado uma vez, com intenção, não é assinatura; assinatura é o padrão que se repete. Diga explicitamente quando decidir manter.

### 3. Reescrever

Regras de reescrita, em ordem de preferência:

1. **Cortar** — a maioria das assinaturas some por subtração. Metacomentário, marcador de importância e fecho vazio quase nunca precisam de substituto.
2. **Condensar** — enumeração mecânica de cinco parágrafos vira um parágrafo com lista alfabética ou numérica direta.
3. **Reordenar** — quebrar a simetria: se três parágrafos abrem com a mesma fórmula, varie a estrutura de dois deles.
4. **Substituir** — só quando o corte destrói informação. Troque o adjetivo inflacionado pelo termo técnico exato.

Nunca compense um corte inflando outro trecho. O texto corrigido é quase sempre mais curto que o original.

### 4. Entregar

Formato fixo da entrega:

```
## Diagnóstico
[3–6 linhas: quais classes dominam, com os números do script]

## Ocorrências e reescritas
| Trecho original | Assinatura | Reescrita |
[uma linha por ocorrência; trechos curtos, entre aspas]

## Pendências de autoria
[o que só o autor pode resolver — vagueza que pede dado concreto, seção sem tese, exemplo genérico]

## Texto corrigido
[texto integral já reescrito, ou o arquivo revisado se o original era .docx]
```

Se o original era `.docx` e o usuário quer o arquivo de volta, edite preservando formatação (consulte a skill `docx`). Não devolva prosa solta quando pediram documento.

---

## Catálogo de assinaturas

Quinze classes. As cinco primeiras são as que mais denunciam texto acadêmico em português.

**1. Dramatização** — adjetivação valorativa e tensão emocional em domínio técnico: "carregam tanto peso simbólico", "e ele não vai durar", "direta e desconfortável", "nenhuma delas trivial". *Correção: descrever, não encenar.*

**2. Enumeração mecânica** — a contagem explícita como andaime: "O primeiro momento… O segundo momento… O terceiro momento…", "A base da pirâmide é… A segunda camada é…". *Correção: fundir em prosa contínua, ou converter em lista rotulada (1)…(5) de uma vez só.*

**3. Metacomentário** — o texto narrando a si mesmo: "A maior contribuição deste modelo para esta dissertação é…", "Seis capítulos depois, a resposta pode ser condensada em…", "Como veremos adiante". *Correção: cortar a moldura e afirmar o conteúdo.*

**4. Simetria espelhada** — a mesma fórmula sintática replicada em parágrafos ou seções paralelas. É a assinatura mais invisível e a mais fatal: seções 5.1 e 5.2 abrindo com a mesma construção. *Correção: manter a fórmula em um, reconstruir o outro.*

**5. Regra de três automática** — tríades onde o argumento tem dois ou quatro pontos; três adjetivos empilhados. *Correção: deixar a estrutura seguir o argumento, não o inverso.*

**6. Paralelismo negativo** — "não é X, é Y", "não apenas X, mas também Y", "mais do que X, trata-se de Y". *Correção: afirmar direto.*

**7. Marcadores de importância** — "é fundamental", "é crucial", "cabe destacar", "vale ressaltar", "é importante notar que", distribuídos um por parágrafo. *Correção: cortar. O argumento carrega o próprio peso.*

**8. Conectivos formulaicos** — "Além disso", "Ademais", "Nesse sentido", "Em suma", "Por fim", "À luz do exposto", "Diante do exposto" em cadência fixa. *Correção: reduzir; muitos parágrafos não precisam de conectivo inicial.*

**9. Léxico inflacionado** — "robusto", "abrangente", "multifacetado", "holístico", "nuances", "intersecção", "paradigma", "aprofundar", "significativo", "desafios e oportunidades". *Correção: substituir pelo termo técnico exato ou cortar.*

**10. Ritmo metronômico** — frases sucessivas na faixa de 17–24 palavras, parágrafos de tamanho quase idêntico, maioria das frases abrindo com "A", "O", "Esse", "Isso", "Em". *Correção: quebrar deliberadamente — uma frase de seis palavras entre duas longas; um parágrafo de três linhas entre dois de doze.*

**11. Parágrafo auto-contido** — cada parágrafo com frase-tópico, dois exemplos e frase de fechamento que repete a abertura. Teste: se cada parágrafo faz sentido isolado, o texto é redação escolar em escala. *Correção: deixar a ideia atravessar o corte de parágrafo.*

**12. Pontuação de máquina** — travessão em excesso e cercado de espaços onde caberia vírgula ou parêntese; negrito decorativo; bullets onde prosa serve. *Correção: em texto corrido acadêmico, converter a maioria dos travessões e eliminar negrito ornamental.*

**13. Abertura panorâmica** — "Em um mundo cada vez mais…", "Nas últimas décadas, tem-se observado um crescente interesse…". *Correção: começar pelo objeto.*

**14. Fecho vazio** — conclusão que reafirma a introdução sem acrescentar. *Correção: cortar, ou fazer a conclusão afirmar algo que só era demonstrável depois do desenvolvimento.*

**15. Neutralidade sem tese** — "por um lado X, por outro Y, ambos têm méritos", sem posição. Em pesquisa, isso é jornalismo descritivo. *Correção: pendência de autoria — pergunte ao usuário qual é a posição dele; não a fabrique.*

Inventário lexical completo em português, com as variantes de cada classe: [`references/lexico-ptbr.md`](references/lexico-ptbr.md). Consulte quando a varredura automática parecer incompleta ou quando o texto for de gênero não acadêmico.

Pares antes/depois em registro acadêmico brasileiro: [`references/exemplos.md`](references/exemplos.md). Consulte antes da primeira reescrita, para calibrar o quanto cortar.

---

## Modo COMPOR

Ao escrever texto novo que será lido por avaliador humano:

- Deixe o argumento definir a contagem. Dois pontos, dois; quatro, quatro.
- Varie o comprimento das frases de propósito. Alterne também a palavra inicial dos parágrafos.
- Comece pelo objeto, não pelo panorama.
- Assuma posição quando o gênero pedir posição, e sinalize incerteza real onde ela existe — a hesitação honesta é a marca humana mais difícil de imitar.
- Reserve ênfase para o que de fato precisa de ênfase, e travessão para o que de fato precisa de travessão.
- Sem metacomentário: o texto faz, não anuncia que fará.

Antes de entregar, releia o próprio produto contra as quinze classes. Corrija em silêncio o que encontrar; não exiba a auditoria a menos que o usuário peça.
