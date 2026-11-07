# CLAUDE.md — nexus

Cofre Obsidian do Pedro para estudo de concursos fiscais. Fale em português do Brasil, direto e sem enrolação.

## Objetivo

- **Foco atual (desde 19/10/2026): SEFAZ-RS** (Auditor Fiscal da Receita Estadual), banca **FCC**, edital ainda não publicado. Painel e plano em `SEFAZ RS/SEFAZ RS.md` e `SEFAZ RS/Plano de ação SEFAZ RS.md`; a grade ativa é a tabela "SEFAZ-RS" de `Painel/Slots (Grade Semanal).md`.
- **Arquivado (27/10/2026): SEFAZ-BA** (foi o foco original). A nota da Bahia, o caderno de erros e o Claude/ dela saíram do cofre e estão só no histórico do git (tag `arquivo-sefaz-ba`, enviada ao GitHub; para ver, `git show arquivo-sefaz-ba:"MATERIAS/P2 - Legislação Tributária Estadual (BA).md"`). Não recrie esses arquivos. O que era nacional foi aproveitado nas notas do RS e de Direito Tributário. Bancas do vault: FCC, CESPE/CEBRASPE, VUNESP, FGV.
- **ISS Santos (AFTM, edital nº 74/2026, banca IBAM): encerrado.** A prova foi feita em 18/10/2026; `LTM ISS SANTOS/` e `REVISAO DE VESPERA/` foram removidos do cofre em 18/10/2026 e estão só no histórico do git (tag `arquivo-iss-santos`; para ver, `git show arquivo-iss-santos:"LTM ISS SANTOS/<arquivo>"`). Não recrie essas pastas. Desde 21/10/2026 o treino é **só FCC**: não se treina mais o estilo IBAM (provas IBAM já absorvidas no cofre ficam, só como fonte de conteúdo).
- Legislação **específica** de um concurso não se mistura: a de Santos ficou só no histórico do git (tag `arquivo-iss-santos`); a do RS, em `SEFAZ RS/P2 - Legislação Tributária Estadual (RS).md` (versionada, permanente) (a da Bahia ficou só no histórico do git, tag `arquivo-sefaz-ba`). Desde 27/10/2026 a parte **nacional** da LTE mora na nota do RS: o `# LTE nacional` (LC 87/96, LC 24/75, LC 160/17 e os institutos do ICMS, que o `PY/plano-dia.py` lê como o segmento do slot "LTE nacional") e, dentro do `# - ICMS`, o `##` "ICMS na CF/88 e leis complementares nacionais" (art. 155, § 2º da CF e LC 192/2022). A LC 105/2001 (sigilo bancário) está em `MATERIAS/P2 - Direito Tributário.md`, depois da Fiscalização Tributária. Em dúvida sobre onde algo entra, pergunte antes.
- Lei gaúcha só entra no cofre pelo texto consolidado oficial, via `/absorver-pdf` (proposta antes de escrever). Constituição do RS, administrativo gaúcho e "realidade do estado" **só depois de o edital confirmar**.

## Mapa de pastas

Ponto de entrada do estudo: `00 INÍCIO.md` (só o que o Pedro usa no dia a dia). O que não é do estudo diário fica em `Detalhes/`, com o caminho de origem preservado (índice em `Detalhes/Detalhes.md`). **Pasta ou nota nova de rascunho, teste ou plugin morto vai para `Detalhes/`**, não para a raiz. Nada lá é lido por script ou skill.

| Pasta | O que tem |
| --- | --- |
| `00 INÍCIO.md` | Roteiro do dia: mostra os slots de hoje (lidos de `Painel/Slots`), a ordem do dia e os links. Edite com cuidado: tem um bloco `dataviewjs` que lê a tabela SEFAZ-RS de `Painel/Slots (Grade Semanal).md`. |
| `Painel/` | Painéis de uso diário (desde 26/10/2026): `Plano do dia`, `S1 - Revisão de ontem`, `Hoje`, `Fechamento da semana`, `Fila de revisão por tópico` (gerada por `PY/revisao-fila.py`, por heading e conceito, todas as matérias do RS; não edite à mão), `Ganho potencial`, `Agenda de releitura` (gerada por `PY/agenda-releitura.py`; não edite à mão) e a grade `Slots (Grade Semanal)`. Leem o `Diario`, não os `ERRO *.md`. O `Fechamento da semana` é gravado por `PY/fechamento-semana.py`. Painéis de consulta (Cobertura VINTEUM, Leitura de provas anteriores, Por slot e, desde 03/11, Dia, Diagnóstico de erro, Fila de reforço e a Fila de revisão antiga) estão em `Detalhes/Painel/`. |
| `Agenda.md` | Fica na raiz porque a `/aula` e a `/vespera` gravam nela. Tem uma tabela viva no topo (`dataviewjs`) que lê o callout `Próxima sessão` de cada seção `##`; mantenha esse formato. |
| `Detalhes/` | Tudo que não é do estudo diário, sem apagar nada (desde 26/10/2026): `Anki/` (flashcards desativados; o `plano-dia.py` só mostra os chips 🃏 se `CARDS_DIR` apontar para cá), `Antigravity/`, `TAGs/`, `WIKI.md` (esquema da wiki), `Ciclos de estudo (VINTEUM).md`, `copilot/`, `README.md`, `TEC - Árvore de assuntos.md` (gerada por `PY/tec-arvore.py`), modelos antigos de caderno, `Questoes/Treino/` e painéis sem uso. |
| `MATERIAS/` | Uma nota por matéria (`P1 -` / `P2 -`) e os `MOC -`. O frontmatter traz `bloco`, `peso`, `pontos`, `prioridade`, e há uma tabela VINTEUM (peso × domínio). Notas chegam a 1400+ linhas: **não leia inteira**, use `python3 PY/indice-materia.py "MATERIAS/<nota>.md"` para ver a árvore de headings com a linha exata. |
| `Erradas/` | `ERRO <MATÉRIA>.md`: caderno de erros por matéria. Entradas ficam em `## 💭 Dúvidas respondidas`, agrupadas por dia em blocos recolhíveis (`[!calendar]-`), dia mais novo no topo. Depois de gravar qualquer entrada, rode `python3 PY/erros-dias.py "<nota>"`. |
| `Questoes/Diario/` | Uma nota por caderno do TEC (`AAAA-MM-DD Slot Matéria`) e, desde 16/10/2026, uma por matéria/dia da `/aula` (`AAAA-MM-DD Matéria (aula)`, `origem: aula`). Dados no frontmatter. Ver `Questoes/LEIA-ME.md`. |
| `Questoes/Capturas.md`, `Questoes/Duvidas.md` | Caixa de entrada de anotações rápidas (esvaziada pelo `/triar-inbox`) e dúvidas respondidas. |
| `Questoes/Provas/` | Provas antigas resolvidas. |
| `Questoes/Pontos/` | Pontos cobrados extraídos de cadernos do TEC pela `/absorver-caderno` (tabela por heading, sem texto de questão). Desde 06/11/2026 é fonte dos itens intermediários e avançados da `/aula`, `/revisao` e `/slot`, via `PY/pontos-heading.py "<nota>" "<heading>"` (que aponta a `### Q<n>` em `Questoes/Cadernos/`). As filas (`aula-fila.py`, `revisao-fila.py`) ainda não a leem. |
| `Questoes/Cadernos/` | Caderno do TEC inteiro (enunciado, alternativas, gabarito e comentário), gravado pelo `PY/tec-caderno-nota.py` na `/absorver-caderno` (desde 06/11/2026). Base dos itens combinados; não edite à mão. |
| `SEFAZ RS/` | Tudo do SEFAZ-RS: painel de transição, plano de ação, `Meta Guruja` e a nota da LTE do RS. A régua da FCC no edital de SP, a lista de leis do RS de 2018, o `Protocolo Neurocientífico` e o mapa visual ficam em `Detalhes/SEFAZ RS/`. |
| `Claude/` | Respostas do `/tutor` salvas por matéria (`Claude - <Matéria>.md`), mais o painel `Claude - Controle de Estudos Diários.md`. Antes se chamava `Gemini/`. |
| `Detalhes/Análise/` | Painel de Análise Quantitativa (TRI, Bayes, Brier), gravado por `PY/analise-painel.py` (desde 06/11/2026, antes na raiz). |
| `Detalhes/Antigravity/` | Documentação, diretrizes e histórico do agente Antigravity (Google DeepMind). |
| `PY/` | Scripts de apoio (TEC, planos, índices). Prefira rodá-los a ler arquivo na unha. |
| `Excalidraw/` | Mapas mentais da `/mapa`, uma subpasta por matéria (pasta configurada no plugin Excalidraw). Gerados por `PY/mapa-excalidraw.py`; regerar sobrescreve o que foi desenhado à mão. |
| `TEMPLATE/` | Modelos de nota. |
| `inbox/`, `.raw/`, `wiki/` | PDFs a absorver, fontes imutáveis e wiki gerada (esquema em `Detalhes/WIKI.md`). **Nunca apague nada de `inbox/` nem altere `.raw/`.** |

## Skills

O diretório real das skills é `.agents/skills/<nome>/SKILL.md`; `.claude/skills` é um **link** para `../.agents/skills`, então os dois caminhos funcionam e aparecem as mesmas skills. `.claude/commands/` não é mais usada (os comandos viraram skills). Todas são **pastas reais** em `.agents/skills/` (`aula`, `slot`, `revisao`, `vespera`, `tutor`, `tirar-duvida`, `treino`, `openartifacts-publish`, `mapa`, `tec-erros`, `importar-tec`, `triar-inbox*`, `absorver-*`, `reescrever-fonte-primaria`), que é a **fonte única**; o Pedro usa só o Claudian. Desde 03/11/2026 as `copilot-*` e as cópias locais de `obsidian-*` e `json-canvas` estão em `Detalhes/skills-desativadas/` (as `obsidian-*` e a `json-canvas` continuam vindo pelo plugin `anthropic-skills`). `Detalhes/copilot/skills/` é cópia antiga do plugin Copilot (desativado): não edite lá. Não use links para `copilot/skills`: o plugin Copilot os apagava ao abrir o Obsidian.

- `/tirar-duvida` — explica pelo cofre primeiro; só pesquisa na internet, em fonte oficial, se o cofre não cobrir.
- `/treino` — questões (Artifact) e flashcards a partir dos erros do TEC.
- `/tutor` — aula didática (humor, Palácio da Memória, `==termo crucial==`, que é cloze do plugin de flashcards e não os blocos ```` ```flashcard ```` do `/treino`) sempre costurada ao cofre: heading exato, peso VINTEUM, erros do Pedro, provas que cobraram e diagnóstico da nota. Nasceu para o Gemini e agora é compartilhado: os agentes usam o mesmo arquivo. Detalhes de gravação em `.agents/skills/tutor/salvar.md`; `PY/checar-pontes.py` confere os wikilinks da nota salva. Ao final pergunta se deve salvar em `Claude/Claude - <Matéria>.md` (callouts colapsáveis, agrupados por heading `### DD/MM` como nos `ERRO *.md`) e registrar em `Claude/Claude - Controle de Estudos Diários.md`. Só grava depois do "sim" do Pedro.
- `/aula` — aula interativa num heading: explica, treina em lotes curtos no chat (só estilo FCC, 5 alternativas A–E), corrige e registra **todos** os itens: log em `Questoes/Aula/`, errados no caderno de erros, **Diario** (`PY/aula-diario.py`, notas `(aula)` que contam como questões feitas) e painel de véspera atualizado. Os itens seguem o padrão das "inéditas" do TEC: curtos, um conceito, do básico ao avançado. Escolhe o alvo com `PY/aula-fila.py` (o que volta hoje, reincidentes, dominados) e `PY/risco-heading.py` (provas que cobraram × erros do Pedro). Desde 27/10/2026 (ajustes do cruzamento com *Make It Stick*): **aquecimento** de revisita antes de assunto novo (Passo 0b), **pré-teste** de 1 pergunta em heading nunca treinado (não registrado), e **marca de confiança** na resposta (`!` certeza, `?` chute), gravada na coluna `Conf` do log; `python3 PY/aula-fila.py --calibracao` mostra as ilusões de saber. Detalhes de registro em `.agents/skills/aula/registro.md`.
- `/slot` — (só digitado pelo Pedro, desde 03/11/2026) cumpre um slot do Plano do dia no chat: lê a foto do dia (`plano-dia.py --texto`), faz os itens de *Fazer questões* (lotes da `/aula`, sem aula longa) e de *Revisar* (recuperação ativa e rodada da `/revisao`) e confere o ✓ de cada um. *Ler* e a Meta Guruja ficam fora. `Lote` = `P1`…
- **Níveis** (desde 06/11/2026): todo item da `/aula` (e, por ela, da `/revisao`, `/slot` e `/absorver-caderno`) é `iniciante`, `intermediário` ou `avançado`; sobe um nível por lote certo e desce no erro; o avançado combina 2–3 pontos de headings ou matérias diferentes, ou adapta um caso dos cadernos. Tabela única no Passo 4 da `/aula`; coluna `Nível` no log; item combinado = uma linha de log por ponto.
- **Território** (desde 03/11/2026): a `/aula` (e, por ela, a `/slot`) monta os sub-headings e vizinhos do heading pedido, espalha os lotes por eles e registra cada item no heading **mais específico** onde o conceito está escrito, não no que abriu a sessão.
- `/vespera` — modo véspera (só digitado pelo Pedro): rodadas curtas e mistas de todas as matérias, só com conceitos já vistos na `/aula`. Usa `PY/aula-fila.py --vespera` e o mesmo registro da `/aula`.
- `/revisao` — retomada do dia a dia (só digitado pelo Pedro, desde 30/10/2026): começa pelo **S1 em texto** (erros e notas mexidas ontem, via `PY/s1-ontem.sh`, sem abrir o HTML) e segue com rodadas mistas de 5 itens (ou simulado) só em pontos que ele já viu e não fixou, puxados de `PY/aula-fila.py`, da Fila de reforço, do esquecimento e do `erro_tipo: desconhecimento`, com os "alicerces" da matéria primeiro. Nunca ensina ponto novo (isso é da `/aula`). Reaproveita os Passos 4 e 5 da `/aula` e o `registro.md` (`Lote` = `R1`…). A `/vespera` fica para a semana da prova.
- `/tec-erros` — JSON de erradas do TEC → entradas em `Erradas/ERRO <matéria>.md`.
- `/importar-tec` — export .xlsx de Desempenho → notas em `Questoes/Diario/`.
- `/triar-inbox` e `/triar-inbox-plus` — distribuem `Capturas.md` nas notas de `MATERIAS/`.
- `/absorver-pdf` e `/absorver-provas` — absorvem PDF ou prova antiga, **propondo antes de escrever**.
- `/absorver-caderno` — (só digitado pelo Pedro, no Mac; desde 01/11/2026) lê o JSON do favorito 📚 `PY/tec-caderno-bookmarklet.html` (via `PY/tec-pontos.py`), extrai o **ponto cobrado** (conceito + detalhe que a banca troca) em palavras próprias, **propõe a tabela** e só grava `Questoes/Pontos/` depois do "sim". Desde 06/11/2026 também guarda o caderno inteiro em `Questoes/Cadernos/` (por script, texto do TEC) e treina mini-itens FCC curtos no padrão da `/aula`, simples ou **combinados** (2–3 pontos do caderno num item só, mais leve que a questão inteira; `Lote` = `T1`…). Texto do TEC nunca vai para `MATERIAS/`; o JSON fica em `~/Downloads`.
- `/mapa` — (desde 04/11/2026) mapa mental no Excalidraw dos erros de uma matéria, de um tema ou de um trecho: monta a árvore só com o que o cofre tem (cada caixa linka o heading de origem), **propõe o esboço** e, depois do "sim", grava com `PY/mapa-excalidraw.py` em `Excalidraw/<Matéria>/` e embute num callout `🗺️ Mapa mental` recolhido sob o heading (erros espalhados: no `🎯 Mapeamento de Pontos Cegos` do `ERRO *.md`).
- `/reescrever-fonte-primaria` — reescreve notas de `MATERIAS/` a partir da lei e da norma oficial para tirar a derivação de cursos (Estratégia, Guruja, TEC), **propondo a tabela antes de gravar**. Estado e fila da Penal em `.agents/skills/reescrever-fonte-primaria/references/estado-penal.md`.

Antes de executar um desses, leia o `SKILL.md` dele: as regras estão lá.

## Regras que valem sempre

1. **Propor antes de escrever em `MATERIAS/`.** Nos comandos de absorção, nada entra na nota antes de o Pedro aprovar a tabela de distribuição.
2. **Lastro, ponte, lupa.** Fato de lei ou PDF vem só da fonte, citado. Ponte liga ao que o cofre já tem e não traz fato novo. Explicação didática vai em callout recolhido, e todo exemplo inventado é rotulado `exemplo ilustrativo (sem lastro)`.
3. **Cofre primeiro, internet depois, fonte oficial sempre.** Não invente número de artigo, prazo ou alíquota.
4. **Flashcards:** desde 07/10/2026 o Pedro não usa o plugin `flashcards-obsidian` (desativado) e não está criando cards novos; estuda pelo Claude Code no cofre, com a skill `/aula`. O `/treino` **não gera flashcards por padrão** (nem blocos ```` ```flashcard ````, nem aviso de sincronizar). Só se o Pedro pedir, e aí pergunte como ele quer receber. Questões continuam só em Artifact.
6. **Timing do TEC:** o Pedro roda `/tec-erros` ao longo do dia e `/importar-tec` só no fechamento. `Questoes/Diario/` sem o caderno do dia pela manhã **não é falha**. Não crie mecanismo paralelo.
7. **Contabilidade pública:** confira o número da NBC TSP contra a lista vigente do CFC antes de tratar fonte de 2018–2021 como atual. A NBC TSP 07 continua valendo até 1º/1/2027, quando entra a NBC TSP 37. `P2 - CASP.md` tem a tabela de vigência.
8. **Só FCC (desde 21/10/2026).** Itens da `/aula`, `/vespera` e `/treino` seguem o estilo FCC. Ao notar como a FCC cobra (estilo, pegadinha recorrente), registre. Não rotule nem treine estilo IBAM.

## Coexistência de Agentes (Claude Code & Antigravity)

O Pedro utiliza concorrentemente o **Claude Code** (via terminal ou Claudian) e o **Antigravity** (Google DeepMind) como agentes parceiros de estudo e automação neste mesmo cofre:
- **Modificações recentes:** Arquivos como `Agenda.md`, `Questoes/Aula/`, `Erradas/ERRO *.md`, `Claude/`, `Detalhes/Antigravity/`, `REVISAO DE VESPERA/` e `MATERIAS/` podem receber alterações que não foram geradas na sessão atual do Claude Code. Trate essas modificações como **legítimas e atuais**, realizadas pelo Antigravity ou por scripts em `PY/`.
- **Sem conflitos ou reversões:** Nunca faça rollback nem considere corrompidas edições recentes só porque não foram feitas pelo Claude Code. Sempre leia a versão mais recente do disco antes de editar para absorver o estado atual.
- **Padrões idênticos:** Ambos os agentes operam sob as mesmas regras deste `CLAUDE.md`, usam as mesmas skills em `.agents/skills/` e rodam os mesmos scripts em `PY/`. Detalhes em `[[Detalhes/Antigravity/Prompt-Coexistencia-Claude.md]]`.

## Como trabalhar com o Pedro

- Em fluxos passo a passo ("faz do 1 ao 6 uma por vez"), faça perguntas curtas e termine com **uma ação recomendada**, de preferência como opção clicável, para ele só confirmar. Isso é preferência de processo: não vai em nota nenhuma.
- Respostas objetivas. Explique o que fez e o que não deu para verificar.
- Não faça commit, push nem apague arquivos sem ele pedir.
- **Divisão do dia (desde 28/10/2026):** na **nuvem** (sessão do Claude Code na web/app) rodam `/aula` e `/tutor`; no **Mac** rodam `/importar-tec` e `/tec-erros`.
- **Na nuvem, atualize a branch com a `main` antes de gravar qualquer coisa** (`git fetch origin main` e trazer para a branch de trabalho).

## Armadilhas técnicas

- **PDF de prova escaneado** (FCC) não tem texto. Renderize as páginas, rode OCR com Apple Vision (`swift`, `VNRecognizeTextRequest`, pt-BR) e **leia a imagem** para tabelas, gráficos e frações, porque o OCR embaralha esses trechos. Guarde o OCR bruto em `.vault-meta/provas/`.
- **Quando revisar** tem uma regra só (desde 31/10/2026): a escada de `PY/espacamento.py` (1/2/4/7/15/30/60 dias), lida pelo `plano-dia.py`, pela `aula-fila.py` (e pela `revisao-fila.py`) e pela `agenda-releitura.py`. Mude intervalo lá, não nos scripts. Estimativa nova de acerto (ex.: a do `PY/analise-ev.py`) só entra no plano se ganhar no `PY/analise-backtest.py` da média de 30 dias que o plano já usa.
- `PY/agendar_revisoes.py` (tags `#revisar/Nd`) é um mecanismo à parte e pouco usado. Não tente unificá-lo com o Plano do dia.
- `.copilot/` e `Detalhes/copilot/copilot-conversations/` são gitignorados e mudam a cada mensagem.
- **Painel "Progresso do Nexus"** (Artifact privado, https://claude.ai/artifact/6Gf6nFPVSjm5NCjZu71nfA, linkado no `00 INÍCIO`): mostra o que o cofre tem visto, testado e pendente, por peso, e o tempo para fechar. Os dados saem de `PY/progresso-vault.py --json <pasta>/progresso.json`, que reaproveita a classificação do `PY/plano-dia.py`. Quando o Pedro pedir "atualiza o painel": rode o script (ele grava `nexus-topicos.json` ao lado do JSON), suba esse arquivo como asset do artefato e faça `update` do `url` e de `updated` em `datasets/topicos`. Os tempos de ler 20, testar 25 e revisar 12 min vêm de `MIN_ACAO` do `plano-dia.py`. As horas por semana (padrão 42, da grade de 6 h/dia) e a data da meta (padrão 31/01/2027, editável: o edital do RS não saiu) são controles da própria página. O painel não atualiza sozinho.
