---
name: reescrever-fonte-primaria
description: "Reescreve notas de MATERIAS/ a partir da fonte primária (lei, súmula, norma) para tirar a derivação de terceiros (Estratégia, Guruja, TEC, VINTEUM) e deixar o material autêntico para venda. Lê o trecho, confere com o texto oficial da inbox, PROPÕE a tabela de distribuição sem escrever e só grava depois do 'sim' do Pedro, com texto literal extraído por script, lupa, ponte e pendências. Use sempre que o Pedro pedir para continuar a reescrita, propor a próxima tabela, tirar plágio ou derivação de curso, deixar o material autêntico ou original, reescrever a Penal (ou Improbidade, Tributário etc.), ou nomear um heading da Penal que ainda tem citação de terceiro, mesmo que ele não diga o nome da skill. Se for retomar o trabalho de onde parou, comece por references/estado-penal.md."
---

# Reescrever a partir da fonte primária

Objetivo: o Pedro quer vender material de estudo. O que ele estudou veio em parte de cursos (Estratégia, Guruja), do TEC e do guia VINTEUM, e as notas de `MATERIAS/` ainda trazem esse conteúdo com citação de página. Esta skill reconstrói cada trecho a partir de **lei, súmula, norma oficial, provas do próprio cofre e doutrina rotulada**, e não a partir do texto do curso. Trocar a ordem ou as palavras de um material que se seguiu de perto não basta; o que torna o texto autêntico é partir do dispositivo.

Não é parecer jurídico. Em dúvida sobre direito autoral, o Pedro deve consultar um advogado, e a skill diz isso quando ele perguntar.

Pasta da skill: `.agents/skills/reescrever-fonte-primaria/` (os caminhos `scripts/...` e `references/...` abaixo são relativos a ela). Os scripts rodam a partir da **raiz do cofre**: `python3 .agents/skills/reescrever-fonte-primaria/scripts/cp_extrai.py 316 317`.

## Retomar o trabalho (leia isto primeiro)

1. Leia `references/estado-penal.md`: o que já foi reescrito, a fila do que falta, as pendências de fonte e as decisões já tomadas.
2. Leia `references/armadilhas.md` antes de escrever qualquer script de gravação. Cada item custou uma correção.
3. A próxima ação é sempre **propor a tabela do próximo bloco da fila e parar** para o Pedro aprovar. Não grave nada em `MATERIAS/` antes do "sim" dele (regra 1 do `CLAUDE.md`).

## Regras que não mudam, e por quê

- **Propor antes de escrever.** O Pedro aprova a tabela e depois manda gravar; foi assim em todos os blocos. Ele prefere pergunta curta e uma ação recomendada.
- **Lastro, ponte, lupa** (as mesmas do `/absorver-pdf`). Fato de lei vem só da fonte e é citado. Ponte liga ao que o cofre já tem e não traz fato novo. Lupa é explicação didática em callout recolhido.
- **Texto literal vem do arquivo oficial da inbox, extraído por script**, nunca digitado de memória. Assim cada callout `[!quote]-` é auditável e a linha do arquivo vai no título. O CP está em `inbox/CP - Decreto-Lei 2.848-1940 (Planalto, compilado).txt`.
- **Doutrina é rotulada** `(doutrina, sem lastro em lei)`. Ideia não tem proteção autoral, mas a expressão de um curso tem; por isso a doutrina é reescrita do zero e marcada. Todo exemplo inventado leva `exemplo ilustrativo (sem lastro)`.
- **O que veio do curso e o cofre não tem na fonte vira pendência**, não fato: súmula, acórdão, tema de repercussão, lei fora do cofre. Um callout `[!warning]- Pendência` lista cada um como pista, sem dizer o que decidiu. Nunca afirme número de artigo, súmula ou prazo de memória.
- **Confira o texto atual da lei contra a nota.** A nota antiga errou várias vezes (ver `armadilhas.md`), e leis mudam: o art. 92 do CP, por exemplo, foi alterado em 2024 e 2026.
- **Não commite, não apague nada de `inbox/`, não mexa em `.raw/`.** Imagens em `Z IMG/` ficam onde estão, mesmo quando o embed sai da nota.
- **Só FCC é treino** (desde 21/10/2026). Questões do IBAM ou de outras bancas entram só como diagnóstico em palavras próprias e link; nunca com as alternativas.
- Tabelas na margem, `<mark style="background:#fff88f">` no núcleo da regra, ⚠️ na pegadinha.

## Fluxo de cada bloco

Um "bloco" é um heading ou grupo de headings vizinhos (por exemplo, "Peculato (arts. 312 e 313)").

**1. Ler o trecho atual.** `python3 PY/indice-materia.py "MATERIAS/P1 - Penal.md"` dá a árvore com a linha. Ache o heading com `python3 PY/achar-heading.py "<nota>" "<trecho>"` e leia só aquele trecho (`Read` com offset). Notas chegam a 2.300 linhas: não leia inteira.

**2. Conferir contra a fonte.** Extraia o texto oficial dos artigos com `scripts/cp_extrai.py` e compare com a nota. Anote cada divergência (palavra trocada, "poderá" virando "terá", elemento omitido, redação antiga).

**3. Levantar o que o cofre tem em volta**, em paralelo:
- provas: `grep -rn -i "<tema>" Questoes/Provas/*.md` (leia a questão de verdade; veja `armadilhas.md`);
- seus erros: `Questoes/Diario/*.md` e `Erradas/ERRO DIREITO PENAL.md`;
- quem linka o heading: `grep -rn --include='*.md' -F "[[P1 - Penal#<heading>" .` (ignore `.claude/worktrees`);
- frases que outras seções citam entre aspas e que **precisam sobreviver** (ex.: "ato preparatório que a lei pune como crime autônomo").

**4. Montar a tabela e parar.** Use o modelo de `references/modelos.md` (7 colunas: localizador, assunto, destino, ação, recurso, ponte). Depois da tabela: o que não foi distribuído, decisões que dependem do Pedro, onde estudar primeiro. Termine perguntando se aprova.

**5. Gravar, só depois do "sim".** Escreva um script Python por bloco, a partir de `scripts/gravar_modelo.py`: asserts de borda (heading, tracker, linhas conhecidas), listas de linhas novas, texto literal extraído, substituição **por índice de linha** (nunca `old_string` exato: há NBSP escondido), de baixo para cima quando houver mais de uma troca. Preserve o heading, o tracker `- [ ] status [dom:: N] [peso:: 2]` e linhas de revisão (`#dominio/... [prox:: ...]`).

**6. Atualizar as provas** ("Na matéria"), só as linhas aprovadas. Formato e exemplos em `modelos.md`.

**7. Verificar.** `bash scripts/verificar.sh "MATERIAS/P1 - Penal.md" <baseline>` roda o diff de conteúdo perdido, `PY/checar-markdown.py` e `PY/checar-pontes.py`. O diff é contra o HEAD e acumula, então registre o número anterior como baseline. Nenhuma linha com `dom::`, `prox::` ou `prova::` pode aparecer como perdida.

**8. Relatar.** Tabela do que entrou e onde (com linha), correções contra a lei, o que saiu de propósito, verificação com os números reais, pendências novas, e o próximo passo com **uma ação recomendada**, de preferência como opção clicável. Diga o que não foi verificado.

## Convenções de escrita

- Bullets curtos com o dispositivo em negrito e o fim específico, a pena e os verbos do tipo como no texto. Tabela por crime ou instituto quando houver troca de termos.
- **Lupa** só se o tópico é difícil: banca troca termos, mecânica com passos, ou erro seu. Três partes, nesta ordem: ideia em uma frase, passo a passo, erro clássico; exemplo rotulado entre o passo a passo e o erro.
- **Prova anterior**: callout `[!example]- Prova anterior: <banca> · <órgão> · Q<n> (gab. X · oficial|preliminar)` com Diagnóstico, Padrão e Lastro (link). Só diagnóstico em palavras próprias; nunca as alternativas.
- **Ponte** liga só o que existe, com heading verificado. Não use `Questoes/Provas` como fonte de fato: é lastro de prova, não de lei.
- Headings novos sob um heading que já tem tracker herdam `dom:: 3` na Teoria do crime (decisão registrada) e `dom:: 1` nos demais; mantenha o `dom` dos headings existentes.
- Heading existente com backlink: **não renomeie** sem atualizar os links na mesma passada.

## Quando o Pedro pedir outra matéria

O método vale para qualquer nota de `MATERIAS/` (Direito Administrativo: Improbidade, Penal já em andamento, Tributário, Financeiro etc.). Rode antes a auditoria (`scripts/auditoria_proveniencia.py`) para achar onde está a derivação, comece pelos blocos de maior peso VINTEUM (`indice-materia.py`), e peça o texto consolidado da lei antes de propor: se não estiver em `inbox/`, avise o Pedro em vez de escrever de memória. Baixar do Planalto pelo terminal não funcionou no sandbox do Claude; quem salvou foi o Pedro (imprimir a página como PDF, ou salvar o texto).
