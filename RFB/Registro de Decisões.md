---
tipo: registro-decisoes
concurso: RFB
banca: FGV
atualizado: 2026-12-07
---

# Registro de Decisões — RFB

Log das decisões estruturais aprovadas para a organização do cofre na preparação para Auditor-Fiscal da Receita Federal (banca FGV).

## 2026-12-05 — Absorção inicial de `inbox/RFB/Direito-Tributario/`

1. **Pasta dedicada para fichas temáticas RFB/FGV:** criada `RFB/Direito Tributário/` com 12 notas temáticas (um arquivo por tema), preservando intactos os nomes canônicos em `MATERIAS/` (`P2 - Direito Tributário.md`, `P2 - Reforma Tributária.md` e `P1 - Penal.md`) para não quebrar `PY/plano-dia.py` nem duplicar teoria já consolidada.
2. **Conversão centralizada no inbox:** criado `inbox/RFB/_ferramentas/pdf_para_md.py` (sem tocar em `PY/`) para extração em texto simples (`page.get_text()`) com marcador `[p. N]`, convertendo os 22 PDFs (1.864 páginas, 0 páginas sem texto) em `inbox/RFB/Direito-Tributario/md/`.
3. **PDF 1 fora da criação de nota:** `1. Apresentação do Curso.pdf` (4 páginas) não gera nota temática por conter apenas apresentação comercial do curso.
4. **Lacunas de numeração registradas:** capítulos 8, 22 e 23 ausentes em `inbox/RFB/Direito-Tributario/`; registrados como pendência sem preenchimento de memória.
5. **Prioridade de lacunas absolutas:** notas 01 (Decreto 70.235/1972) e 02 (Leis 8.137/1990 e 4.729/1965) e nota 03 (Impostos da União) classificadas como prioridade alta.
6. **Regra de status de fonte:** todas as 12 notas foram criadas com `status: nao-lido`; nenhuma fonte muda para `fichado` antes de leitura integral e conferência completa dos trechos literais com página.
7. **Ausência de Plano de Fechamento prévio:** como não existia arquivo chamado "Plano de Fechamento", o acompanhamento ficou concentrado em [[Plano de ação RFB]] e [[Registro de Decisões]].

## 2026-12-05 — Fichamento integral da Nota 01 (Decreto 70.235/1972)

1. **Passagem para `fichado`:** após leitura integral das 66 páginas de `inbox/RFB/Direito-Tributario/md/21. Decreto 70.235-1972 - Processo A.md` e conferência dos dispositivos literais com página, [[01 - Processo Administrativo Fiscal Federal (Decreto 70.235-1972)]] passou de `nao-lido` para `fichado`.
2. **Atualizações legislativas consolidadas:** incorporadas na ficha a LC 227/2026 (arts. 5º, 5º-A, 5º-B, 7º § 2º, 10 V, 15, 27 § 2º, 33 e 37 § 5º) e a Lei 14.689/2023 (voto de qualidade e regime especial dos arts. 25 e 25-A).
3. **Ressalvas registradas sobre as questões do PDF:** documentadas na seção 10 da ficha três falhas do material de questões (comentários desatualizados com prazo antigo de 30 dias nas p. 50, 53 e 62; contradição interna na questão 4002207444 nas p. 49-50; erro de transcrição na questão 1874147696 na p. 60).

## 2026-12-05 — Absorção inicial de `inbox/RFB/LTC-Reforma-Consumo/`

1. **Pasta dedicada para fichas de Reforma Tributária (LTC):** criada `RFB/Reforma Tributária/` com 5 notas temáticas (`status: nao-lido`), preservando intacta a nota canônica `MATERIAS/P2 - Reforma Tributária.md` (4.119 linhas).
2. **Conversão em lote:** os 7 PDFs do Prof. Eduardo da Rocha (744 páginas, 0 páginas sem texto) foram convertidos em `inbox/RFB/LTC-Reforma-Consumo/md/` via `inbox/RFB/_ferramentas/pdf_para_md.py`.
3. **Prioridade de lacunas reais:** notas 01 (Regimes Aduaneiros Especiais, ZPE e Bens de Capital — lacuna absoluta no corpo de `P2 - Reforma Tributária.md`) e 02 (Imposto Seletivo — apenas 33 linhas no cofre) classificadas como prioridade alta, seguidas da conferência das alterações da LC 227/26 nos PDFs 2 a 5.
4. **Estratégia de ritmo aprovada:** avançar por pastas para diagnóstico, conversão e mapeamento de lacunas reais antes de concentrar os fichamentos integrais nas lacunas prioritárias, mantendo estrita a regra `nao-lido` até leitura integral.

## 2026-12-05 — Absorção inicial de `inbox/RFB/Economia-Financas-Publicas/`

1. **Pasta dedicada para fichas de Economia e Finanças Públicas:** criada `RFB/Economia e Finanças Públicas/` com 10 notas temáticas (`status: nao-lido`), preservando intactas as 4 notas canônicas de `MATERIAS/` (`P1 - Micro e Finanças Públicas.md`, `P1 - Macro Economia.md`, `P2 - Finanças Públicas.md` e `P1 - Direito Financeiro.md`).
2. **Conversão em lote:** os 24 PDFs do Prof. Celso Natale (2.442 páginas, 0 páginas sem texto) foram convertidos em `inbox/RFB/Economia-Financas-Publicas/md/` via `inbox/RFB/_ferramentas/pdf_para_md.py`.
3. **Prioridade de lacunas reais e foco RFB 2026:** Notas 01 a 06 classificadas como prioridade alta (resultados fiscais/regras fiscais, economia da tributação, economia comportamental, livre comércio/vantagem comparativa, ciclos reais/neokeynesianos e planos de estabilização).
4. **Separação de pasta auxiliar:** `inbox/RFB/Economia-AFO-Topicos/` (2 PDFs, sem duplicata por MD5) mantida separada para avaliação independente.

## 2026-12-05 — Absorção inicial de `inbox/RFB/Legislacao-Tributaria-Federal/`

1. **Priorização das 5 matérias em esqueleto:** iniciada a fila das 5 disciplinas sem teoria (42 de 140 questões na AFRFB 2023) por Legislação Tributária Federal (8 questões).
2. **Pasta dedicada e pontes no esqueleto:** criada `RFB/Legislação Tributária Federal/` com 10 notas temáticas (`status: nao-lido`, todas `prioridade: alta`) e adicionadas pontes sob os 10 headings de `MATERIAS/P2 - Legislação Tributária Federal.md`, preservando intactos frontmatter (`status: esqueleto`), checkboxes `[dom:: 0]` e questões da AFRFB 2023.
3. **Conversão padronizada em lote:** os 17 PDFs do Prof. Fábio Dutra (982 páginas, 0 páginas sem texto) foram convertidos em `inbox/RFB/Legislacao-Tributaria-Federal/md/` via `inbox/RFB/_ferramentas/pdf_para_md.py`; `1. Apresentação do Curso.pdf` (5 p.) ficou fora da criação de nota.
4. **Separação de pasta auxiliar:** `inbox/RFB/Passo-Legislacao-Tributaria/` (16 PDFs) mantida separada.

## 2026-12-05 — Absorção inicial de `inbox/RFB/Legislacao-Aduaneira/`

1. **Segunda matéria da fila de esqueletos:** estruturada Legislação Aduaneira (10 questões na AFRFB 2023, cobertura zero prévia).
2. **Pasta dedicada e pontes 1:1 no esqueleto:** criada `RFB/Legislação Aduaneira/` com 7 notas temáticas (`status: nao-lido`, todas `prioridade: alta`) correspondendo 1:1 aos 7 PDFs e aos 7 headings de `MATERIAS/P2 - Legislação Aduaneira.md`, preservando frontmatter (`status: esqueleto`) e checkboxes `[dom:: 0]`.
3. **Conversão padronizada em lote:** os 7 PDFs do Prof. Ricardo Vale (872 páginas, 0 páginas sem texto) foram convertidos em `inbox/RFB/Legislacao-Aduaneira/md/` via `inbox/RFB/_ferramentas/pdf_para_md.py`.

## 2026-12-05 — Absorção inicial de `inbox/RFB/Comercio-Internacional/`

1. **Terceira matéria da fila de esqueletos:** estruturado Comércio Internacional (8 questões na AFRFB 2023, cobertura zero prévia).
2. **Pasta dedicada e pontes no esqueleto:** criada `RFB/Comércio Internacional/` com 12 notas temáticas (`status: nao-lido`, todas `prioridade: alta`, agrupando os PDFs 9 e 10 na Nota 08) e adicionadas pontes sob os 13 headings de `MATERIAS/P2 - Comércio Internacional.md`, preservando frontmatter (`status: esqueleto`) e checkboxes `[dom:: 0]`.
3. **Conversão padronizada em lote e lacuna de origem:** os 13 PDFs (977 páginas, 0 páginas sem texto) foram convertidos em `inbox/RFB/Comercio-Internacional/md/` via `inbox/RFB/_ferramentas/pdf_para_md.py`; mantido registro da ausência do capítulo 5 na pasta de origem.

## 2026-12-05 — Absorção inicial de `inbox/RFB/Direito-Previdenciario/`

1. **Quarta matéria da fila de esqueletos:** estruturado Direito Previdenciário (8 questões na AFRFB 2023, foco em custeio, cobertura zero prévia).
2. **Pasta dedicada e pontes 1:1 no esqueleto:** criada `RFB/Direito Previdenciário/` com 8 notas temáticas (`status: nao-lido`, todas `prioridade: alta`) correspondendo 1:1 aos 8 PDFs e aos 8 headings de `MATERIAS/P2 - Direito Previdenciário.md`, preservando frontmatter (`status: esqueleto`) e checkboxes `[dom:: 0]`.
3. **Conversão padronizada em lote e pasta auxiliar:** os 8 PDFs (1.040 páginas, 0 páginas sem texto) foram convertidos em `inbox/RFB/Direito-Previdenciario/md/` via `inbox/RFB/_ferramentas/pdf_para_md.py`; `inbox/RFB/Passo-Direito-Previdenciario/` (15 PDFs) mantida separada.

## 2026-12-05 — Absorção inicial de `inbox/RFB/Lingua-Inglesa/` (fechamento das 5 matérias em esqueleto)

1. **Quinta e última matéria da fila de esqueletos:** estruturada Língua Inglesa (8 questões na AFRFB 2023, cobertura zero prévia), encerrando a etapa de estruturação inicial das 5 matérias sem teoria (42 de 140 questões).
2. **Pasta dedicada e pontes no esqueleto:** criada `RFB/Língua Inglesa/` com 7 notas temáticas (`status: nao-lido`, todas `prioridade: alta`, agrupando os PDFs 5 e 6 em Tempos Verbais) e adicionadas pontes em `MATERIAS/P1 - Língua Inglesa.md`, preservando frontmatter (`status: esqueleto`) e checkboxes `[dom:: 0]`.
3. **Conversão padronizada em lote e atualização do plano:** os 8 PDFs do curso completo FGV (995 páginas, 0 páginas sem texto) foram convertidos em `inbox/RFB/Lingua-Inglesa/md/` via `inbox/RFB/_ferramentas/pdf_para_md.py`; corrigida em `RFB/Plano de ação RFB.md` a nota antiga de que só havia o Passo Estratégico; `inbox/RFB/Passo-Ingles/` (9 PDFs) mantida separada como auxiliar.

## 2026-12-05 — Absorção inicial de `inbox/RFB/Discursivas/`

1. **Pasta dedicada para Discursivas RFB/FGV:** criada `RFB/Discursivas/` com 5 notas temáticas (`status: nao-lido`, todas `prioridade: alta`), preservando intacta a pasta histórica `Questoes/Discursivas/` (29 arquivos da preparação anterior).
2. **Conversão padronizada em lote:** os 6 PDFs (325 páginas, 0 páginas sem texto) foram convertidos em `inbox/RFB/Discursivas/md/` via `inbox/RFB/_ferramentas/pdf_para_md.py`.
3. **Divisão das 7 rodadas de temas (PDF 6):** separadas em duas fichas temáticas — Notas 04 (rodadas 1 a 4, p. 3 a 107) e 05 (rodadas 5 a 7, p. 108 a 189) — e adicionada linha dedicada para Discursivas (2 questões) na tabela do Módulo II de `RFB/RFB.md`.

## 2026-12-05 — Absorção inicial de `inbox/RFB/Auditoria/` e `inbox/RFB/Contabilidade-Geral/`

1. **Pastas dedicadas preservando notas canônicas:** criadas `RFB/Auditoria/` (12 fichas temáticas cobrindo 22/22 PDFs, 1.788 páginas) e `RFB/Contabilidade Geral/` (12 fichas temáticas cobrindo 37/37 PDFs, 2.294 páginas), todas com `status: nao-lido`, preservando intactas `MATERIAS/P1 - Auditoria.md`, `MATERIAS/P1 - Contabilidade Geral.md` e `MATERIAS/P2 - Contabilidade Avançada e de Custos.md`.
2. **Conversão padronizada em lote:** os 59 PDFs (4.082 páginas, 0 páginas sem texto) foram convertidos via `inbox/RFB/_ferramentas/pdf_para_md.py` para `inbox/RFB/Auditoria/md/` e `inbox/RFB/Contabilidade-Geral/md/`, sem alterar originais.
3. **Priorização por lacunas reais:** em Auditoria, Notas 01 a 05 (`prioridade: alta`) cobrem lacunas efetivas de `P1 - Auditoria.md` (NBC TA 450, NBC TA 610/620, Gestão de Risco Pública/Compliance, headings vazios/rasos de NBC TA 550 e 580, e NBC TA 501 estoques/reservas/subvenções). Em Contabilidade Geral, Notas 01 a 04 (`prioridade: alta`) fecham as lacunas registradas em `MATERIAS/MOC - Contabilidades.md` (atos e fatos administrativos, hierarquia de níveis do CPC 46, exercícios FGV de Análise das Demonstrações com `dom: 0`) e reforçam CPC 47/23/32/07.
4. **Atualização de MOC e pastas auxiliares:** adicionada ponte de lastro em `MATERIAS/MOC - Contabilidades.md`; registrado que nenhum dos 37 PDFs de Contabilidade Geral menciona `CPC 51` ou `IFRS 18`; mantidas separadas `inbox/RFB/Analise-Demonstracoes-Contabeis/` (3 PDFs com sobreposição temática ao PDF 37, sem duplicata MD5) e `inbox/RFB/Contabilidade-Publica/` (21 PDFs, CASP, pendente de absorção).

## 2026-12-05 — Absorção inicial de `inbox/RFB/Administracao-Geral/` e `inbox/RFB/Administracao-Publica/`

1. **Pastas dedicadas preservando notas canônicas:** criadas `RFB/Administração Geral/` (10 fichas temáticas cobrindo PDFs 2 a 18, 1.800 páginas) e `RFB/Administração Pública/` (7 fichas temáticas cobrindo PDFs 2 a 11, 841 páginas), todas com `status: nao-lido`, preservando intactas `MATERIAS/P1 - Administração Geral.md` e `MATERIAS/P1 - Administração e Governança Pública.md`. Os dois arquivos `1. Apresentação do Curso.pdf` (7 p. cada) ficaram fora da criação de notas.
2. **Conversão padronizada em lote:** os 29 PDFs (2.655 páginas, 0 páginas sem texto) foram convertidos via `inbox/RFB/_ferramentas/pdf_para_md.py` para `inbox/RFB/Administracao-Geral/md/` e `inbox/RFB/Administracao-Publica/md/`, sem alterar originais.
3. **Priorização por blocos vazios:** em Administração Geral, Notas 01 a 08 (`prioridade: alta`) fecham os Blocos C, D e E inteiramente vazios de `P1 - Administração Geral.md` (mais Conflitos e Negociação). Em Administração Pública, Notas 01 a 05 (`prioridade: alta`) fecham `Accountability`/`Governança`, o Bloco C vazio da nota canônica, os headings vazios de Qualidade/FNQ/Gespública da `P1 - Administração Geral.md` (via PDF 10) e Atendimento/Lei 13.460/2017.
4. **Lacunas de pacote registradas sem preenchimento de memória:** confirmado que `inbox/RFB/Administracao-Geral/` não tem aulas dedicadas para Gestão de Projetos/PMBOK, Gestão do Conhecimento nem Processo Decisório, e que `inbox/RFB/Administracao-Publica/` tem 0 ocorrências de Ciclo de Políticas Públicas/Modelo de Fluxos (Kingdon) e Estado-rede (cobrados na AFRFB 2023), mantidos como pendência explícita de fonte complementar.
5. **Pastas irmãs separadas:** `inbox/RFB/Administracao-Compras/` (8 PDFs, 561 p.) e `inbox/RFB/Administracao-Financeira/` (3 PDFs, 295 p.), ambas com 0 duplicatas MD5 frente às demais, mantidas separadas para avaliação conforme o edital.

## 2026-12-05 — Absorção inicial de `inbox/RFB/Direito-Constitucional/` e `inbox/RFB/Direito-Administrativo/`

1. **Pastas dedicadas preservando notas canônicas:** criadas `RFB/Direito Constitucional/` (12 fichas temáticas cobrindo 23/23 PDFs, 2.619 páginas) e `RFB/Direito Administrativo/` (12 fichas temáticas cobrindo 23/23 PDFs, 3.416 páginas), todas com `status: nao-lido`, preservando intactas `MATERIAS/P1 - Direito Constitucional.md` e `MATERIAS/P1 - Direito Administrativo.md`.
2. **Conversão padronizada em lote:** os 46 PDFs (6.035 páginas, 0 páginas sem texto) foram convertidos via `inbox/RFB/_ferramentas/pdf_para_md.py` para `inbox/RFB/Direito-Constitucional/md/` e `inbox/RFB/Direito-Administrativo/md/`, sem alterar originais.
3. **Priorização por lacunas reais e peso FGV:** em Constitucional, Notas 01 a 06 (`prioridade: alta`) fecham as 4 lacunas absolutas da `P1` (Executivo, Defesa do Estado, Ordem Econômica, Ordem Social/ADCT) e reforçam Controle de Constitucionalidade e Finanças/STN (já atualizado com EC 132/2023). Em Administrativo, Notas 01 a 05 (`prioridade: alta`) reforçam Improbidade pós-Lei 14.230/2021 (Discursiva 2 em 2023), headings curtos da `P1` (Ato, Poderes, Estatais, Terceiro Setor, Consórcios, Intervenção na Propriedade) e Agentes/Lei 8.112/1990.
4. **Lacunas de pacote registradas sem preenchimento de memória:** confirmado que `inbox/RFB/Direito-Administrativo/` não possui aulas dedicadas para Parcerias Público-Privadas (Lei 11.079/2004 — 3 linhas na `P1`) nem para LINDB arts. 20 a 30 / Decreto 9.830/2019 (14 linhas na `P1`, cobrada na SEFAZ-MG 2023); Lei Anticorrupção (12.846/2013) também não tem aula dedicada, mas já possui 72 linhas na `P1`.
5. **Pastas auxiliares separadas:** `inbox/RFB/Passo-Direito-Constitucional/` (34 PDFs, 1.508 p.) e `inbox/RFB/Passo-Direito-Administrativo/` (28 PDFs, 1.257 p.), ambas com 0 duplicatas MD5 frente aos cursos completos, mantidas separadas.

## 2026-12-05 — Absorção inicial de `inbox/RFB/Contabilidade-Publica/` e `inbox/RFB/Portugues-Luccas/`

1. **Pastas dedicadas preservando notas canônicas:** criadas `RFB/Contabilidade Pública/` (10 fichas temáticas cobrindo 21/21 PDFs, 1.620 páginas) e `RFB/Língua Portuguesa/` (10 fichas temáticas cobrindo 16/16 PDFs, 1.795 páginas), todas com `status: nao-lido`, preservando intactas `MATERIAS/P2 - CASP.md` e `MATERIAS/P1 - Língua Portuguesa.md`.
2. **Conversão padronizada em lote:** os 37 PDFs (3.415 páginas, 0 páginas sem texto) foram convertidos via `inbox/RFB/_ferramentas/pdf_para_md.py` para `inbox/RFB/Contabilidade-Publica/md/` e `inbox/RFB/Portugues-Luccas/md/`, sem alterar originais.
3. **Priorização por lacunas reais e padrão FGV:** em Contabilidade Pública, Notas 01 a 05 (`prioridade: alta`) cobrem a lacuna absoluta de `NBC TSP 30–33`, headings muito curtos em `P2 - CASP.md` (DVP, DMPL, Notas Explicativas e NBC TSPs esparsas) e o recorte contábil de PCO e LRF (com `P1 - Direito Financeiro` complementar fora da RFB). Em Língua Portuguesa, Notas 01 a 07 (`prioridade: alta`) fecham os headings quase vazios de Morfologia (5 linhas) e Pontuação (10 linhas), cobrem Variação Linguística (ausente na `P1`) e recalibram interpretação, semântica, reescrita, conectivos, regência e voz verbal para o padrão FGV (1.065 menções FGV nos 16 arquivos).
4. **Ressalva de edição do MCASP registrada:** documentado no MOC e nas fichas afetadas que o PDF 2 cita o MCASP 11ª edição, enquanto os PDFs 3, 6, 12 e 13 citam o MCASP 9ª edição, exigindo conferência contra a tabela de vigência de `MATERIAS/P2 - CASP.md` durante o fichamento integral.

## 2026-12-07 — Blocos FGV do QuestFlow em `Painel/Lacunas.md`

1. **Blocos FGV adicionados:** levantamento no QuestFlow (REGULAR FISCAL 4.0) de 20 disciplinas com grupo FGV (5.869 questões, nenhum bloco feito), gravado como segundo bloco JSON "Dados do QuestFlow — banca FGV" em `Painel/Lacunas.md`. O primeiro bloco (FCC), o painel dataviewjs e o `PY/plano-dia.py` não foram alterados.
2. **Link por disciplina:** o QuestFlow não filtra por banca na URL; cada linha traz o link estável da disciplina (`qf_discipline=ID`) e a FGV fica na sanfona. Links de bloco usam nonce e vencem, por isso não foram gravados.
3. **Escolhas pragmáticas:** 193 e 194 entraram na lista FGV (o painel FCC mantém a 193 fora desde 05/12 e a 194 fora); Bloco VII da 193 ficou "(sem tema)". Reforma Tributária (135) e Adm Geral (1687) não têm grupo FGV.
4. **Backup e diff:** `.vault-meta/Lacunas.md.bak-fgv-20261207` e `.vault-meta/Lacunas.md.diff-fgv-20261207`.
5. **Bloco VII da 193:** confirmado sem tema e sem prioridade no QuestFlow; mantido "(sem tema)" e registrado em "Pendências do levantamento" do `Painel/Lacunas.md`. Item do QuestFlow marcado como concluído no [[Plano de ação RFB]].

## 2026-12-13 — Fichas de RLM, Estatística e Fluência de Dados

1. **Lacuna da contagem:** o "161/161" deixava de fora três disciplinas do Módulo I sem pasta em `RFB/`: Raciocínio Lógico-Matemático (8 questões em 2023), Estatística (6) e Fluência de Dados (10), 24 das 140 questões. O total passou a 192 fichas.
2. **Conversão:** PDFs de `inbox/RFB/Estatistica/` (17) e `inbox/RFB/Fluencia-Dados/` (24; os PDFs 2, 7, 9 e 20 não vieram no pacote) convertidos em `md/` pelo `inbox/RFB/_ferramentas/pdf_para_md.py`. O `inbox/` não foi alterado além da pasta `md/` nova.
3. **Fichas:** 10 de RLM, 10 de Estatística e 11 de Fluência, criadas por script com sumário e contagem estimada de FGV tirados do texto do PDF e pontes conferidas pelo `PY/checar-pontes.py`. Todas `nao-lido`, menos a 02 de RLM (`parcial`: PDF 4 já gravado em 09/12/2026). Nada foi escrito em `MATERIAS/`.
4. **Sobreposição:** combinatória e probabilidade aparecem nos dois cursos (RLM 23–24 e Estatística 7–8): absorver uma vez, pela ficha 09 de RLM, e registrar na 04 de Estatística só o que faltar.
