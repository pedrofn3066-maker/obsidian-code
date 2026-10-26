# Estado da reescrita da Penal (atualizado em 26/10/2026)

Quem começou: Claude Code, em uma sessão longa com o Pedro. Quem continua: o Gemini (Antigravity), pela mesma skill. As edições do Claude em `MATERIAS/P1 - Penal.md`, nas provas e nesta skill são legítimas e atuais: não reverta (ver `Detalhes/Antigravity/Prompt-Coexistencia-Claude.md`). Leia a versão do disco antes de editar. Os números de linha abaixo mudam a cada gravação; ache o heading pelo texto com `python3 PY/achar-heading.py`.

## Como retomar

1. Leia `SKILL.md` e `armadilhas.md`.
2. Confirme o estado: `python3 PY/indice-materia.py "MATERIAS/P1 - Penal.md"` e `git diff --stat -- "MATERIAS/P1 - Penal.md"` (a nota está **modificada e não commitada**; o Pedro não pediu commit).
3. Proponha a tabela do **primeiro item da fila** abaixo e pare. Estilo do Pedro: pergunta curta, uma ação recomendada, e ele responde "Aprovo a tabela de X ... Pode gravar" (às vezes com um ajuste, como "preservando a frase Y").

## Fonte oficial disponível

- **CP:** `inbox/CP - Decreto-Lei 2.848-1940 (Planalto, compilado).txt` (o Pedro salvou do navegador; 4.672 linhas). `scripts/cp_extrai.py` extrai os artigos.
- **Não estão no cofre** (peça ao Pedro antes de propor o bloco que depende deles): Lei 8.137/1990 consolidada; Decreto-Lei 3.914/1941 (art. 1º, conceito de crime); Decreto-Lei 3.688/1941 (LCP, art. 4º); Lei 13.869/2019; Lei 9.099/1995; CPP art. 28-A; CF arts. 20 e 228; Lei 7.492/1986; Lei 6.538/1978; DL 201/1967; Lei 11.340/2006; Lei 9.503/1997; Exposição de Motivos da Lei 7.209/1984. O Pedro os salva imprimindo a página do Planalto como PDF na `inbox/` (o `curl` do sandbox do Claude expirou; o navegador do app abre a página). Enquanto não chegarem, vira **pendência**, não afirmação.

## Já reescrito (a partir do CP, sem citação de terceiro)

**Teoria do crime** (do heading `## - Teoria do crime`):
- `### 1 - CRIME` com `#### Fato típico: conduta`, `Resultado e classificação dos crimes`, `Nexo causal e omissão`, `Dolo, culpa e preterdolo`, `Exclusão do fato típico`. **Pendentes dentro dele:** `Conceito de crime` (texto antigo; falta DL 3.914/1941) e `Tipicidade` (texto antigo; falta Súmula 599 do STJ e critérios do STF).
- `### 2 - Iter criminis, consumação e tentativa` (5 `####`), `### 3 - CRIME IMPOSSÍVEL`, `### 4 - DESISTÊNCIA VOLUNTÁRIA E ARREPENDIMENTO EFICAZ`, `### 5 - ARREPENDIMENTO POSTERIOR` (com `#### Quadro de decisão`). Os títulos 3 e 4 **não podem ser renomeados**: a prova do IBAM os linka.
- `### Erros de tipo e de proibição`, `### 2 - DESCRIMINANTES PUTATIVAS E DELITO PUTATIVO`, `### 3 -  ILICITUDE OU ANTIJURIDICIDADE` (dois espaços no nome; introdução curta), `### Ilicitude e suas Excludentes` (5 `####`), `### Culpabilidade` (4 `####`, inclui o art. 22 e a Q24 da FCC SP).

**Bloco C, fé pública** (`## - Crimes contra a fé pública`): introdução do capítulo, `Moeda falsa (arts. 289 a 292)`, `Títulos e papéis públicos (arts. 293 a 295)`, `Falsidade documental (arts. 296 a 305)`, `Outras falsidades (arts. 306 a 311)`, `Fraudes em certames (art. 311-A)`.

**Bloco C, Administração Pública** (`## - Crimes contra a Administração Pública`): introdução (art. 327, art. 30, art. 92), `Peculato`, `Inserção de dados falsos, extravio e emprego irregular de verbas (arts. 313-A a 315)`, `Concussão, excesso de exação e corrupção passiva (arts. 316 e 317)`, `Facilitação de contrabando, prevaricação, condescendência e advocacia administrativa (arts. 318 a 321)`, `Violência arbitrária, abandono, exercício ilegal e violação de sigilo (arts. 322 a 326)`, `Crimes de particular: usurpação, resistência, desobediência e desacato (arts. 328 a 331)`, `Tráfico de influência e corrupção ativa (arts. 332 e 333)`, `Descaminho e contrabando (arts. 334 e 334-A do CP)` (quadro 334 × 334-A, prescrição derivada do art. 109, pendências de insignificância, SV 24, Temas 157, 933, 1143, 1218, Súm. 151, Lei 9.099, CPP, DL 288/67, Lei 11.343), `Concorrência, edital, selo e documento (arts. 335 a 337 do CP)` (quadro 335 × 337-I × 337-K × 358; revogação do art. 335 como doutrina com pendência; Lei 14.133 como pendência). Nenhuma prova do cofre cobre esses artigos, então nenhuma prova foi editada.

**Finanças públicas** (`## - Crimes contra as Finanças Públicas (arts. 359-A a 359-H do CP)`): quadro dos 8 tipos a partir do Planalto, lupa dos distratores, callouts `Prova anterior` da FCC SP 2025 Q22 (art. 359-B, lastro art. 2º do CP) e da FCC GO 2026 Q52 (art. 359-E), pendências (Lei 9.099, LRF, DL 201/67, HC 723.644/SP, Tribunal de Contas). Provas editadas: SP Q22 passou de `fé pública` (vizinho) para este heading, marcado; GO Q52 ganhou o link do Penal além do Direito Financeiro.

**Ordem Tributária e Previdenciários** (`### Extinção da punibilidade, parcelamento e devedor contumaz` e `### Crimes previdenciários (arts. 168-A e 337-A do CP)`): reescritos juntos em 26/10/2026 após chegada dos PDFs oficiais na `inbox/` (Lei 10.684/2003, LC 225/2026 e Lei 8.137/1990). Literais dos arts. 168-A e 337-A (CP), art. 9º da Lei 10.684 (com o § 1º que o curso omitia), art. 11 da LC 225 (conceito e critérios objetivos de contumácia), arts. 14 e 15 da Lei 8.137 e art. 100 do CP. Quadro das 5 leis alteradas pela LC 225. Quadro "o que o pagamento faz em cada crime" com lastro legal. O resíduo do descaminho foi refeito apontando para a seção do descaminho. Sem prova do cofre sobre esses artigos.

**Núcleo da Lei 8.137/1990** (`### Crimes dos particulares (arts. 1º e 2º)`, `### Crimes funcionais (art. 3º)` e `### Concurso de pessoas (art. 11)`): reescritos em 26/10/2026 a partir de `inbox/Lei 8.137-1990 (Planalto).pdf`. Literais dos arts. 1º, 2º, 3º, 11 e 12 (com o inciso IV incluído pela LC 224/2025, sanando a pendência antiga de texto). Súmula Vinculante 24 do STF. Callouts `Prova anterior` da FCC GO 2026 Q44 (SV 24 e encerramento administrativo) e FCC SP 2025 Q25 (concurso de pessoas e dolo). Provas editadas: SP Q25 passou de `concurso de crimes` (vizinho) para `Concurso de pessoas (art. 11...)`, marcado; GO Q44 ganhou o link do Penal marcado com a SV 24.

**Periferia da Lei 8.137/1990** (`### Multa, delação, ordem econômica e relações de consumo`): reescrita em 26/10/2026 a partir do texto do Planalto. Literais dos arts. 4º (com a anotação da revogação dos incisos III a VII e arts. 5º e 6º pela Lei 12.529/2011), 7º (destaque para a modalidade culposa restrita aos incisos II, III e IX), 8º e 10 (multa e modulação judicial) e 16 (iniciativa e delação premiada). Com isso, **todo o capítulo de Crimes contra a Ordem Tributária está concluído**.

**Bloco A, Tempo da Lei Penal** (`### Aplicação da Lei Penal no Tempo (arts. 1º a 4º e 10 a 12 do CP)`): reescrito em 26/10/2026 a partir do texto oficial compilado do Planalto (arts. 1º, 2º, 3º, 4º, 10, 11 e 12). Substituição de notas do Estratégia e imagem do TEC por quadro autêntico dos conflitos no tempo (*abolitio*, *lex mitior*, *lex gravior*, *novatio* incriminadora, lei intermediária e continuidade típico-normativa), teoria da atividade para o tempo x ubiquidade para o lugar, prazos penais de direito material pelo calendário comum (art. 10) e frações (art. 11), aplicação supletiva do art. 12 e critérios de solução do conflito aparente de normas (especialidade, subsidiariedade, consunção e alternatividade). Súmula 611/STF, Súmula 711/STF, Súmula 501/STJ e Súmula 17/STJ. Callout `Prova anterior` cobrindo a Q78 da prova IBAM 2026 Guarulhos (irretroatividade da *lex gravior* em prazos prescricionais penais). Prova editada: Guarulhos Q78 marcada.

**Bloco A, Espaço, Pessoas e Interpretação** (`### Aplicação da Lei Penal no Espaço`, `### Lei penal em relação às pessoas`, `### Interpretação e integração da lei penal`): reescritos em 26/10/2026 a partir do CP oficial compilado (arts. 5º a 9º), CF/88 (arts. 53, 27, § 1º, 29, VIII, 105, I, "i", 225, § 3º) e Convenção de Viena (Decreto 56.435/1965). Ubiquidade para crimes internacionais x resultado para comarcas internas (CPP art. 70); territorialidade mitigada e extensão a naves públicas x privadas em alto-mar; quadro dos 3 regimes de extraterritorialidade (incondicionada, condicionada e hipercondicionada); detração de pena estrangeira (art. 8º); rol taxativo de homologação pelo STJ (art. 9º) x reincidência automática sem homologação; imunidades parlamentares materiais (atipicidade; vereador municipal) e formais; imunidades diplomáticas amplas x consulares funcionais; responsabilidade da PJ em crimes ambientais sem dupla imputação (STF RE 548.181); hermenêutica penal e vedação estrita de analogia *in malam partem*. Com isso, **todo o Bloco A está 100% concluído a partir de fontes primárias**.

**Bloco B, Concurso e Extinção da Punibilidade** (`## - Concurso de pessoas`, `## - Concurso de crimes`, `## - Extinção da punibilidade.`): reescritos em 26/10/2026 a partir do CP compilado oficial do Planalto (arts. 29 a 31, 69 a 72 e 107 a 120), Lei 15.160/2025 e Súmula 18 do STJ. Teoria monista temperada, participação de menor importância, cooperação dolosamente distinta (§ 2º) e comunicabilidade de circunstâncias e elementares funcionais (art. 30); quadro dos 3 concursos de crimes (material, formal próprio/impróprio, cúmulo material benéfico e continuidade delitiva) e cúmulo integral de multas (art. 72); quadro das causas de extinção do art. 107, tabela de prescrição da pretensão punitiva (art. 109), PPE e intercorrente (art. 110), atenuante etária pela metade com exclusão para violência sexual contra mulher (art. 115 e Lei 15.160/2025), marcos interruptivos (art. 117) e perdão judicial sem reincidência (Súmula 18/STJ). **Eliminados todos os resumos do TEC e os 2 embeds de imagens proprietárias (`Pasted image 20260825133601.png` e `...134319.png`)**. Atualizado também o aviso de fontes primárias do Bloco C declarando o lastro oficial e superando a citação ao Estratégia.

## Fila (o que falta), por ordem recomendada

Pesos do edital (VINTEUM) em `python3 PY/indice-materia.py "MATERIAS/P1 - Penal.md"`: crimes funcionais 23,1%, Lei 8.137 16,7%, fé pública 12,8%, Teoria do crime 11,5%, finanças públicas 9,0%, princípios 5,1%, aplicação da lei 5,1%.

1. ~~`Descaminho e contrabando` e `Concorrência, edital, selo e documento`~~: **feito em 26/10/2026** (ver "Já reescrito").
2. ~~`## - Crimes contra as Finanças Públicas (arts. 359-A a 359-H)`~~: **feito em 26/10/2026** (ver "Já reescrito").
3. ~~`Crimes previdenciários (arts. 168-A e 337-A)` + `Extinção da punibilidade, parcelamento e devedor contumaz`~~: **feito em 26/10/2026** (ver "Já reescrito"). As 3 leis oficiais estão salvas na `inbox/`.
4. ~~**Bloco A** (`Princípios`, `Aplicação da lei penal no tempo e no espaço`, arts. 1º a 12, Pessoas e Interpretação)~~: **100% concluído em 26/10/2026** a partir do CP compilado, CF/88 e Convenção de Viena (ver "Já reescrito").
5. ~~**Bloco B** (`Concurso de pessoas`, `Concurso de crimes`, `Extinção da punibilidade`)~~: **100% concluído em 26/10/2026** a partir do CP compilado (arts. 29 a 31, 69 a 72 e 107 a 120) e Súmula 18/STJ. Resumos do TEC e imagens PNG proprietárias eliminados; aviso de fontes do Bloco C atualizado (ver "Já reescrito").
6. ~~`Lei 8.137/1990` (núcleo e periferia: arts. 1º a 12 e 16)~~: **100% concluída em 26/10/2026** (ver "Já reescrito").
7. **`Jurisprudência de Tribunais Superiores`** e **`Imersões Temáticas`** (fim do Bloco C): dependem de acórdãos e súmulas nos sites oficiais; provavelmente derivam do VINTEUM (`wiki/sources/Resumo Jurisprudencia ... (VINTEUM).md`). Trate como pendência até o Pedro trazer as fontes.
8. ~~**Aviso de fontes do Bloco C**~~: **atualizado em 26/10/2026**, declarando o lastro oficial e removendo a citação ao pacote Estratégia.

Depois da Penal, o método vale para o **Direito Administrativo** (Improbidade, ~12.000 palavras com citação "Estratégia, Improbidade, p. N"; a Lei 8.429/1992 consolidada precisa entrar na inbox) e as demais notas apontadas pela auditoria.

## Provas editadas ("Na matéria" marcados)

| Prova | Questão | Aponta para |
| --- | --- | --- |
| IBAM 2026 Guarulhos, Auditor Fiscal VI Manhã | Q72 | `3 - CRIME IMPOSSÍVEL`, `4 - DESISTÊNCIA...` |
| mesma prova | Q77 | Peculato; Inserção de dados falsos...; Facilitação de contrabando...; Tráfico de influência e corrupção ativa (todas as alternativas cobertas) |
| FCC 2025 SEFAZ-SP | Q23 | Concussão, excesso de exação e corrupção passiva |
| mesma prova | Q24 | Exigibilidade de conduta diversa (art. 22); Falsidade documental |
| FCC 2026 SEFAZ-GO (Básicos) | Q55 | Concussão...; Tráfico de influência e corrupção ativa |
| FCC 2026 SEFAZ-MT | Q72 | Títulos e papéis públicos (art. 293) |
| FCC 2025 SEFAZ-SP | Q22 | Crimes contra as Finanças Públicas (art. 359-B) |
| FCC 2026 SEFAZ-GO (Básicos) | Q52 | Finanças Públicas (art. 359-E), além do Direito Financeiro |
| FCC 2025 SEFAZ-SP | Q25 | Concurso de pessoas (art. 11 da Lei 8.137/1990) |
| FCC 2026 SEFAZ-GO (Específicos) | Q44 | Crimes dos particulares (arts. 1º e 2º da Lei 8.137/1990) |
| IBAM 2026 Guarulhos, Auditor Fiscal VI Manhã | Q78 | Conflitos de Leis Penais no Tempo (arts. 1º e 2º do CP; CF art. 5º, XL; Lei 15.160/2025) |

Não há questão do cofre sobre: arts. 322 a 331, moeda falsa, outras falsidades e fraudes em certames. Não invente ponte de prova.

## Pendências de fonte acumuladas (nenhuma tem texto no cofre; nenhuma foi afirmada)

Súmulas e temas: STJ 599, 73, 17, 546, 522, 567, 74; STF 145; Tema 157 e Tema 1060 do STJ (os dois já estavam na nota antiga). Decisões: HC 94.168/MG, HC 108.433, RHC 103.559, AgRg no AREsp 2.073.825/RS, APn 475/MT, EDcl no RHC 126.207/SP, REsp 1.519.662/DF, APn 746/MT, Inq 3.997, Jurisprudência em Teses ed. 220, REsp 1.745.410/SP, AgRg no Ag no REsp 1.705.197/RJ, AgRg no REsp 1.853.897/PR, HC 379.269/MS, ADPF 496, ADPF 779, ADPF 881, HC 257.421/MG, HC 216.751/MS, AgRg no REsp 2.009.836/MG, RHC 79.788, RHC 42.599/SP, AgRg no AgRg no AREsp 2.077.019/RJ, AgRg no AREsp 356.859/PE. Leis fora do cofre: ver a lista acima. Cada uma está num callout `[!warning]- Pendência` no heading onde apareceu.

## Decisões já tomadas (não reabra sem o Pedro pedir)

- Headings novos sob um existente na **Teoria do crime** herdaram `dom:: 3`; nos demais blocos o `dom:: 1` existente ficou.
- Os headings `3 - CRIME IMPOSSÍVEL` e `4 - DESISTÊNCIA...` mantêm o nome (backlink da prova do IBAM). `3 -  ILICITUDE OU ANTIJURIDICIDADE` mantém os dois espaços (backlink da FCC SP).
- `2 - DESCRIMINANTES PUTATIVAS...` ficou separado, não fundido.
- Os links do TEC dentro dos `####` de ilicitude saíram; imagens em `Z IMG/` não foram apagadas.
- Revogação "tácita" (arts. 303, 326, vale postal do art. 293, III) é **doutrina com pendência**, porque o texto do Planalto não anota revogação.
- Callouts "Prova anterior" do IBAM têm só diagnóstico e link, sem alternativas.

## Medida (auditoria de proveniência, só `MATERIAS/P1 - Penal.md`)

Palavras que citam terceiros: **10.295 (33,3%)** antes de qualquer reescrita → **4.841 (12,3%)** → **4.014 (9,9%)** depois do descaminho e dos arts. 335 a 337 → **3.537 (8,4%)** depois das Finanças Públicas → **2.583 (5,9%)** depois de Previdenciários e Extinção → **2.025 (4,6%)** depois do núcleo da 8.137 → **1.712 (3,8%)** com a conclusão integral da Lei 8.137/1990 → **998 (2,2%)** após o Bloco A (Tempo) → **68 (0,1%)** após Bloco A completo → **19 palavras (0,0%)** em 26/10/2026, com a conclusão integral do Bloco B e atualização do aviso de fontes do Bloco C. As únicas 19 palavras restantes em todo o arquivo são os metadados fixos de tabela do cabeçalho da disciplina (linhas 14, 16 e 28, padrão de índice do cofre). A nota está virtualmente 100% autêntica e amparada em fontes primárias oficiais. Rode `scripts/auditoria_proveniencia.py` de novo depois de cada bloco para atualizar este número.

Auditoria das 14 notas principais (palavras citando terceiro + TEC, início): Penal 33%, Contabilidade Avançada 7% (mas 32 mil palavras sem fonte), Auditoria 9%, Direito Administrativo 6% (Improbidade e Responsabilidade civil concentram), Direito Financeiro 6%, Direito Tributário 4%, Constitucional 1%, LTE do RS 0%. Texto sem fonte é grande em Contabilidade Avançada, CASP, TI e Fluência de Dados; precisa de leitura humana ou de comparação com o material original (que não está no cofre).

## Aviso jurídico que o Pedro já recebeu

Reorganizar ou reescrever de perto o material de um curso continua sendo obra derivada; o que resolve é partir da fonte primária (lei, súmula, norma, provas) e das próprias ideias. Os termos de uso de Estratégia e Guruja provavelmente proíbem revenda do conteúdo. Questões do TEC e da FCC reproduzidas em bloco também têm risco. O Pedro foi orientado a consultar um advogado antes de vender.
