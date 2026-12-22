# CLAUDE.md — nexus

Cofre Obsidian do Pedro para o concurso de **Auditor-Fiscal da Receita Federal (RFB)**, banca **FGV**. Fale em português do Brasil, direto e sem enrolação. Este arquivo traz só as regras em vigor; o histórico (desde quando, por quê) está em `Detalhes/CLAUDE-historico.md`.

## Objetivo

- **Prova em 21/03/2027** (`PROVA_RFB` do `PY/plano-dia.py`, que também limita os intervalos da `aula-fila.py`). Objetiva de 220: Módulo I com 60 questões de peso 1, Módulo II com 80 de **peso 2**; discursiva de 60 (uma de Direito Tributário, uma de Aduaneira). Pesos em `RFB/RFB.md`; o `pontos` de cada nota é questões × peso. Painel e plano em `RFB/RFB.md` e `RFB/Plano de ação RFB.md`; a análise da prova de 2023 está em `Detalhes/RFB/Inteligência FGV.md`.
- **Banca:** `PY/banca_alvo.py` (`BANCA_ALVO = "FGV"`, `BANCAS_APOIO = ("FCC",)`) decide a incidência, os cadernos reconhecidos, os blocos do QuestFlow e a repartição do `/simulado`. Questão FCC continua no banco como conteúdo, reescrita em estilo FGV.
- **Plano:** grade "RFB (FGV)" em `Painel/Slots (Grade Semanal).md`, com um S6 de 60 min só para específicas. A prioridade de cada tópico é multiplicada pela incidência FGV do heading (`fator_incidencia`: provas da RFB 3, outras provas fiscais 2, cadernos do Estratégia 1). Nas notas de peso 2 (`NOTAS_PESO_2`) o edital inteiro entra e o cobrado sobe; nas de peso 1, o que a FGV não cobrou cai à metade. Discursiva: duas sessões por semana (sábado S5 e quinta S6), DT e LA alternados, nível da `/redacao` por fase (`NIVEIS_DISCURSIVA`).
- **Só RFB no cofre.** O resto está só no git: tags `arquivo-sefaz-ba`, `arquivo-iss-santos`, `arquivo-sefaz-rs` e `arquivo-pre-rfb` (CASP, Dir. Financeiro, Civil, Empresarial, Mat. Financeira, cadernos, pontos, `Claude/`, mapas, baralhos, LTE, provas IBAM). Ver com `git show arquivo-pre-rfb:"<caminho>"`. **Não recrie nada disso sem o Pedro pedir.** A `aula-fila.py` (`oculta`) e o `pontos-banco.py` ignoram nota que não está em `MATERIAS/`. Penal fica como complementar (crimes tributários).

## Mapa de pastas

Pasta ou nota nova de rascunho, teste ou plugin morto vai para `Detalhes/` (índice em `Detalhes/Detalhes.md`), não para a raiz. Exceções que scripts e painéis leem, não mexa: `Detalhes/TEC - Árvore de assuntos.md` (`plano-dia.py`), `Detalhes/Anki/*.json` (`Flashcards.md`), `Detalhes/Análise/`, `Detalhes/Painel/` e `Detalhes/RFB/Inteligência FGV.md`. O resto de `Detalhes/` não é lido por script nem skill.

| Pasta | O que tem |
| --- | --- |
| `00 INÍCIO.md` | Painel do estudo: um `dataviewjs` que chama `dv.view("Painel/views/inicio")` (CSS na seção *Painel RFB* de `.obsidian/snippets/painel.css`). O mapa do edital vem de `Painel/dados/painel-rfb.json`, gravado por `PY/painel-rfb.py` (o `plano-dia.py` roda quando o JSON é de outro dia; não edite o JSON). Mudou disciplina do edital: ajuste `DISCIPLINAS` no script. |
| `Revisar hoje.md` | Ponto único da revisão: `dataviewjs` que lê a `Fila de revisão por tópico` e a `Agenda de releitura`. Não calcula nada: mudou o formato desses painéis, ajuste os regex dele. |
| `Painel/` | `Plano do dia`, `Fechamento da semana` (com a seção *Ganho potencial*; `PY/fechamento-semana.py`, que também roda o `PY/metas-historico.py` → `Painel/Histórico de metas.md`), `Fila de revisão por tópico` (`PY/revisao-fila.py`), `Agenda de releitura` (`PY/agenda-releitura.py`), `Slots (Grade Semanal)` e `Lacunas` (bloco JSON *Dados do QuestFlow*). Os gerados por script **não se editam à mão**. Leem o `Diario`, não os `ERRO *.md`. `PY/leitura-dia.py` (ou `plano-dia.py --leitura`) grava `Painel/Dia/Leitura AAAA-MM-DD.md`, temporária: apague ao fechar o dia. `PY/destravar.py` grava `Painel/Dia/Destravar AAAA-MM-DD.md`, também temporária (histórico em `Painel/dados/destravar.json`). O Pedro **não usa o Guruja** (não religue). **Painéis enxutos:** `00 INÍCIO`, `Revisar hoje` e `Agenda` mostram só o que serve para agir; não ponha neles motivo, critério, contagem ou data de script. |
| `Agenda.md` | Na raiz porque a `/aula` e a `/vespera` gravam nela. Tabela viva no topo lê o callout `Próxima sessão` de cada `##`; mantenha o formato. |
| `Flashcards.md` | Mini-app `dataviewjs` que lê os baralhos de `Detalhes/Anki/` (um `<Nota>.json` por matéria) e agenda pela escada de `PY/espacamento.py`. |
| `MATERIAS/` | Uma nota por matéria (`P1 -`/`P2 -`) e os `MOC -`; frontmatter com `bloco`, `peso`, `pontos`, `prioridade` e `cssclasses: estudo` (nota nova leva a mesma classe). Notas têm milhares de linhas: **não leia inteira**, use `python3 PY/indice-materia.py "MATERIAS/<nota>.md"`. |
| `Erradas/` | `ERRO <MATÉRIA>.md`, entradas em `## 💭 Dúvidas respondidas` por dia (`[!calendar]-`, mais novo no topo). Depois de gravar, rode `python3 PY/erros-dias.py "<nota>"`. `Erradas/Banco/` é derivado (`PY/erros-banco.py`, regerado pelo `aula-registrar.py`): não edite e não o ponha em *Excluded files*. `PY/erros-retreino.py` monta o retreino da `/revisao`. |
| `Questoes/Diario/` | Uma nota por caderno do TEC (`AAAA-MM-DD Slot Matéria`) e uma por matéria/dia da `/aula` (`… (aula)`). Regras em `Questoes/LEIA-ME.md`. |
| `Questoes/Capturas.md`, `Duvidas.md` | Caixa de entrada (esvaziada pelo `/triar-inbox`) e dúvidas respondidas. |
| `Questoes/Provas/` | Provas antigas resolvidas. |
| `Questoes/Pontos/` | Pontos cobrados dos cadernos do TEC (`/absorver-caderno`), lidos por `PY/pontos-heading.py "<nota>" "<heading>"`. `Questoes/Pontos/Banco/` é derivado (`PY/pontos-banco.py`). |
| `Questoes/Cadernos/` | Cadernos inteiros por matéria (TEC via `PY/tec-caderno-nota.py`; Estratégia RFB via `PY/estrategia-caderno.py <pasta> --gravar`). Não edite à mão. Questão com ⚠️ fica fora da tabela e não é sorteada. Regerar renumera as chaves `<idCaderno>:Q<n>`. |
| `RFB/` | `RFB.md` (o que se sabe, matriz de cobertura) e `Plano de ação RFB.md`. `Edital verticalizado.md` é gerado por `PY/edital-verticalizado.py` (o `plano-dia.py` roda uma vez por dia) a partir de `Edital 2026 - Conteúdo programático.md` (Anexo I, Auditor); não edite à mão: correções de nível vão em `Edital - domínio manual.md`. |
| `Claude/` | Respostas salvas do `/tutor` e o painel `Claude - Controle de Estudos Diários.md`. |
| `PY/` | Scripts de apoio. **Prefira rodá-los a ler arquivo na unha.** |
| `LearnKit/` | Baralhos de erros gerados por `PY/learnkit-erros.py` a cada lote; não edite à mão. |
| `MATERIAL/`, `TEMPLATE/` | Material de curso usado como fonte e modelos de nota. |
| `Excalidraw/` | Mapas da `/mapa` (`PY/mapa-excalidraw.py`; regerar sobrescreve o desenho à mão). |
| `inbox/`, `.raw/`, `wiki/` | PDFs a absorver, fontes imutáveis, wiki (`Detalhes/WIKI.md`). **Nunca apague nada de `inbox/` nem altere `.raw/`.** |

## Skills

Fonte única: `.agents/skills/<nome>/SKILL.md` (`.claude/skills` é link para lá). **Antes de executar uma skill, leia o `SKILL.md` dela.** As de questão (`/simulado`, `/slot`, `/caderno`, `/revisao`, `/vespera`) leem o resumo `.agents/skills/_shared/questao-nucleo.md` em vez da `/aula` inteira, e leem cada questão de banco com `PY/questao-compacta.py`.

- `/aula` — aula interativa num heading, lotes curtos no chat, registro de todos os itens. Alvo por `PY/aula-fila.py` e `PY/risco-heading.py`.
- `/slot` — cumpre um slot do Plano do dia em baterias de 15 a 25 questões (`Lote` P1…).
- `/revisao` — S1 em texto (`PY/s1-ontem.sh`) e rodadas mistas só em pontos já vistos; nunca ensina ponto novo (`Lote` R1…).
- `/caderno` — caderno de um bloco de matéria em rodízio, até a cobertura (`PY/bloco-banco.py`, também só com questões com lastro; `Lote` CD1…).
- `/simulado` — prova emulada FGV em partes de 10 (`PY/simulado-banco.py --sortear <N>`, que só sorteia questão com lastro: citada na nota, ligada ao heading por `Questoes/Pontos/` ou pela tabela do caderno do Estratégia (curadoria, ID, página, órgão+ano+p.), ou de prova resolvida (critério em `PY/questao-compacta.py`, `tem_lastro`); `Lote` SM1…). Não marca o ✓ do item Simulado do plano.
- `/vespera` — rodadas mistas só com conceitos já vistos (`aula-fila.py --vespera`).
- `/redacao` — discursivas de `Questoes/Discursivas/`, correção pelo espelho, pontos fracos em `Questoes/Discursivas/Pontos fracos.md`.
- `/tutor`, `/tirar-duvida`, `/treino`, `/mapa`, `/tec-erros`, `/importar-tec`, `/triar-inbox*`, `/absorver-*`, `/reescrever-fonte-primaria` — ver o `SKILL.md` de cada uma.

Comum às skills de questão: níveis iniciante/intermediário/avançado; território (registra no heading mais específico); marca de confiança em toda resposta (`!`/`?`); registro de cada lote é **um comando**, `PY/aula-registrar.py` (o layout mora no script); tópico travado (3 erros nas últimas 6 respostas, sem recuperar) ganha explicação por outro caminho antes de mais questão (`_shared/destravar.md`, `PY/destravar.py`); causa do erro com `--causa`. **Caderno do slot (QuestFlow):** quem grava o Diario é o `PY/qf-diario.py` (prévia, depois `--gravar`); **nunca preencha à mão** os contadores `acertos_seguros`, `acertos_duvida`, `erros_desconhecimento`, `erros_desatencao`, `erros_confianca`.

## Regras que valem sempre

1. **Propor antes de escrever em `MATERIAS/`.** Na absorção, nada entra na nota antes de o Pedro aprovar a tabela de distribuição.
2. **Lastro, ponte, lupa.** Fato de lei ou PDF vem só da fonte, citado. Ponte liga ao que o cofre já tem, sem fato novo. Explicação didática em callout recolhido; exemplo inventado é rotulado `exemplo ilustrativo (sem lastro)`.
3. **Cofre primeiro, internet depois, fonte oficial sempre.** Não invente artigo, prazo ou alíquota.
4. **Flashcards:** o `/treino` não gera flashcards por padrão (nem blocos ```` ```flashcard ````). Só se o Pedro pedir, e aí pergunte como quer receber. Questões do `/treino` só em Artifact.
5. **Timing do TEC:** `/tec-erros` ao longo do dia, `/importar-tec` só no fechamento. Diario sem o caderno do dia de manhã **não é falha**.
6. **Banca-alvo FGV:** itens seguem `.agents/skills/_shared/banca-alvo.md`. Questão FCC entra como conteúdo, reescrita em estilo FGV e rotulada. Jeito novo de a FGV cobrar: registre em `Detalhes/RFB/Inteligência FGV.md`. Não treine estilo IBAM.

## Coexistência de agentes

O Pedro usa Claude Code (terminal ou Claudian), Antigravity e Perplexity no mesmo cofre. Mudanças recentes em `Agenda.md`, `Questoes/Aula/`, `Erradas/`, `Claude/`, `MATERIAS/` etc. que não são desta sessão são **legítimas**: nunca faça rollback delas; leia sempre a versão do disco antes de editar. Todos seguem este arquivo, as mesmas skills e os mesmos scripts (`Detalhes/Antigravity/Prompt-Coexistencia-Claude.md`).

## Como trabalhar com o Pedro

- Fluxos passo a passo: perguntas curtas e **uma ação recomendada** no fim, de preferência clicável.
- Respostas objetivas; diga o que fez e o que não deu para verificar.
- **Não faça commit, push nem apague arquivos sem ele pedir.**
- Na nuvem rodam `/aula` e `/tutor`; no Mac, `/importar-tec` e `/tec-erros`. **Na nuvem, atualize a branch com a `main` antes de gravar** (`git fetch origin main`).

## Armadilhas técnicas

- **PDF escaneado** não tem texto: renderize, rode OCR com Apple Vision (`swift`, `VNRecognizeTextRequest`, pt-BR) e **leia a imagem** em tabelas, gráficos e frações. OCR bruto em `.vault-meta/provas/`.
- **Quando revisar:** uma regra só, a escada de `PY/espacamento.py` (1/2/4/7/15/30/60 dias). Mude intervalo lá, não nos scripts. A sequência de acertos conta **dias** (errar e acertar no mesmo dia é dia de erro); dominado pede 2 dias de acerto com ângulos diferentes. Estimativa nova de acerto só entra no plano se ganhar no `PY/analise-backtest.py`.
- `PY/agendar_revisoes.py` (tags `#revisar/Nd`) é mecanismo à parte; não unifique com o Plano do dia.
- **iCloud:** a pasta `nexus` está em "Manter baixado". Erro `Resource deadlock avoided` (errno 11) = arquivo só na nuvem: baixe com `brctl download <caminho>`. Script parado sem gastar CPU (lendo arquivo) é o mesmo sintoma: baixe tudo de uma vez com `find . -type f -flags dataless -print0 | xargs -0 -P 32 -n 4 cat > /dev/null`.
- **Painel "Progresso do Nexus"** (Artifact https://claude.ai/artifact/6Gf6nFPVSjm5NCjZu71nfA): quando o Pedro pedir "atualiza o painel", rode `PY/progresso-vault.py --json <pasta>/progresso.json`, suba o `nexus-topicos.json` gerado como asset e faça `update` do `url` e de `updated` em `datasets/topicos`; a linha do dia vai para `Detalhes/Painel/Histórico do progresso.md` (commite junto).
