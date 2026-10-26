# Armadilhas aprendidas (cada uma custou uma correção)

## Sobre o conteúdo

- **Leia a questão antes de usá-la como ponte.** Duas vezes o Claude afirmou tema de prova sem abrir a questão. A "questão do art. 330 da FCC GO" era do **Código Civil** (pagamento), não do CP (desobediência): o `grep "art. 330"` achou a sigla e a pressa fez o resto. Abra a questão, leia o enunciado e o gabarito, e só então diga o que ela cobra. Se não houver questão, diga "não há prova do cofre sobre este grupo" e não invente ponte.
- **A nota antiga errou o texto da lei em vários pontos.** Compare sempre com o arquivo oficial. Exemplos já corrigidos:
  - art. 25: "meios moderados" (a lei diz "usando moderadamente dos meios **necessários**");
  - art. 24, § 2º: "terá" a pena reduzida (a lei diz "**poderá**");
  - art. 26: "bem como de determinar-se" (a lei diz "**ou**");
  - art. 16: "sem violência ou grave ameaça" (falta "**à pessoa**");
  - art. 17: "ineficiência absoluta" (a lei diz "**ineficácia**");
  - art. 14, II: faltava "**iniciada a execução**";
  - art. 311-A, § 1º: "crime próprio" (o texto diz "**quem** permite ou facilita", sem restringir o sujeito);
  - art. 92 do CP: o parágrafo único virou **§ 1º** e há § 2º novo (Leis 14.994/2024 e 15.358/2026).
- **Leis mudam.** Confira a redação vigente (o arquivo do Planalto já traz as anotações "Redação dada pela Lei..."). Anotações do tipo "(Vide ADPF 779)" ficam como **pendência**: o conteúdo da decisão não está no cofre.
- **"Revogado tacitamente" é doutrina.** Os arts. 303 e 326 do CP e o inciso III do art. 293 aparecem no Planalto **sem** anotação de revogação. Escreva o texto vigente, rotule a revogação como doutrina e abra pendência.
- **O que o curso trouxe e o cofre não tem na fonte não vira fato.** Jurisprudência, súmula e lei extra ficam num callout de pendência, como pista, sem dizer o que decidem. Súmula "transcrita" na nota veio do PDF do curso, não do site do tribunal.
- **Doutrina é ideia, não é lastro.** Escreva do zero e rotule `(doutrina, sem lastro em lei)`. Exemplos de curso (caçador, Fulano e Beltrano, DARF, "Pedro" e o chefe) saem; entram exemplos próprios rotulados `exemplo ilustrativo (sem lastro)`.
- **Frases que outras seções citam.** Antes de reescrever, `grep` quem linka o heading e anote o que a ponte afirma sobre ele ("a nota registra que...", "a nota marca..."). A frase tem de continuar verdadeira no texto novo. Já aconteceu com: "ato preparatório que a lei pune como crime autônomo" (art. 291), "consumação formal, admite tentativa" (art. 297), "prevalece que não admite tentativa" (art. 294), "o recibo falso usado só para sonegar é absorvido pelo crime tributário", "o falso previdenciário" (art. 297, §§ 3º e 4º), a linha 307 × 304 na lupa.
- **Heading com backlink não se renomeia.** Se precisar renomear, atualize todos os links na mesma passada (e a prova que o linka). Ignore as cópias em `.claude/worktrees/`.

## Sobre ferramentas e arquivos

- **NBSP escondido.** Muitas linhas e headings têm `\xa0`. Nunca use `old_string` exato em `MATERIAS/`; edite por índice de linha em Python e normalize com `s.replace("\xa0", " ")` nos asserts. (`### 1 - CRIME` termina em NBSP; `### 3 -  ILICITUDE...` tem dois espaços.)
- **Índices 0-based × números de linha.** O `sed -n` mostra a linha N (1-based); em Python a mesma linha é `L[N-1]`. Um assert errado por um índice já abortou um script (sem gravar, graças ao assert). Mantenha os asserts de borda.
- **Extração de artigo** (`cp_extrai.py`) já trata: anotações de redação, `§ 1o` → `§ 1º`, incisos com travessão `–` e com hífen `-`, `Pena:` com dois-pontos (art. 319-A), parágrafo único sem indentação (art. 298), "Vigência" no fim da linha, artigo repetido (art. 74 aparece duas vezes seguidas). Sempre confira a **contagem de linhas** esperada com `assert len(...) == N`: pega título que virou linha e linha que sumiu.
- **O padrão `Art. 313`** também casa `Art. 313-A.`; a extração pega a primeira ocorrência (a de `313 -`) e corta no próximo `Art.`. Para `313-A` use `"313-A"` como string.
- **zsh:** `echo "====="` vira `command not found: ====`; use `echo '------'`. `grep --include=*.md` sem aspas falha por glob; use `--include='*.md'`. macOS não tem `cat -A`; use `cat -vet`. Um `&&` quebrado deixa variáveis vazias e o `git diff -- ""` reclama: separe os comandos.
- **Baixar do Planalto no sandbox do Claude falhou** (curl expira; trocar o User-Agent foi barrado como contorno de bot-check e não deve ser tentado). O que funcionou: o navegador do app abre a página, o Pedro salva o arquivo; ele pode imprimir como PDF ou salvar o texto. Copie para `inbox/` sem apagar o original.
- **`checar-pontes.py`** trata `![[Pasted image ...png]]` como link para nota inexistente. Esses avisos são embeds de imagem antigos (em `Z IMG/`) que reaparecem no diff quando as linhas mudam de posição; confirme que o arquivo existe e siga. Ele **não** valida âncoras da mesma nota (`[[#Heading]]`): confira esses links à mão, no Obsidian.
- **`git diff` acumula contra o HEAD.** O número de "removidas sem equivalente" cresce a cada bloco. Compare com o número da rodada anterior para saber o que foi perdido **nesta** rodada. Nada com `dom::`, `prox::` ou `prova::` pode aparecer.
- **Skills em `.agents/skills/` são protegidas no sandbox do Claude** (o Bash não grava lá); o `Write` funciona. Quem for editar a skill pelo shell pode precisar de permissão.
- **Arquivos em `Questoes/Provas/` têm callouts aninhados `> > [!info]`.** Edite só o bloco "Na matéria" aprovado, com índice de linha e assert nas linhas vizinhas.
- O hook ou o lembrete de "arquivo mudou em disco" que aparece no Claude Code é o Pedro/Obsidian/outro agente editando: releia antes de gravar.

## Sobre o jeito de trabalhar com o Pedro

- Ele aprova em bloco: "Aprovo a tabela de X ... Pode gravar", às vezes com um ajuste (preservar uma frase, manter títulos, atualizar uma prova). Cumpra o ajuste à letra.
- Respostas objetivas, em português do Brasil. Explique o que fez, o que não deu para verificar e o que ficou pendente.
- Termine com uma recomendação clara do próximo passo. Se o próximo passo depende de um arquivo que só ele pode trazer (Lei 8.137, DL 3.914), diga qual e como salvar.
- Admita o erro quando acontecer (como o do art. 330) e diga o que foi corrigido.
- Não commite, não faça push, não apague arquivo.
