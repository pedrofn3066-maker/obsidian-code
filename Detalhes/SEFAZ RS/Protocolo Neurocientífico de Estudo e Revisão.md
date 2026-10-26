---
tipo: protocolo
concurso: SEFAZ-RS
banca: FCC
atualizado: 2026-10-16
---

# 🧠 Protocolo Neurocientífico de Estudo e Revisão — SEFAZ-RS (FCC)

Este guia traduz resultados consolidados da **psicologia cognitiva da aprendizagem** (Dunlosky et al., Bjork, Roediger & Karpicke, Sweller) para a rotina de **6h/dia (Slots S1 a S5)** e para a matriz de prioridades do [[SEFAZ RS|Painel SEFAZ-RS]] e do [[Plano de ação SEFAZ RS]].

> [!tip] Quadro Visual Interativo (Obsidian Canvas)
> Para ver o fluxo em tela cheia, com blocos espaçados, cores e setas, abra o quadro nativo: **[[Mapa Visual - Fluxo de Estudo e Revisão.canvas]]**.

> [!info] Divisão de trabalho: este texto diz *como* estudar; o motor do cofre diz *quando* volta
> O **método** (o que fazer em cada matéria e em cada slot) está nas seções 1 a 3. O **calendário de revisão** não é definido aqui: quem decide é o motor que já roda no cofre (`PY/aula-fila.py`, `PY/plano-dia.py` e a [[Agenda de releitura]]), descrito na seção 4. Se uma escada de intervalos parecer errada, ajuste a constante do script; não crie uma escada nova neste texto.

---

## 1. Os 5 Princípios que Governam o Protocolo

1. **Prática de recuperação (*retrieval practice* — Roediger & Karpicke):** reler PDF ou resumo grifado rende **pouco** e dá a *ilusão de competência* (você reconhece a regra, mas não consegue evocá-la). A memória se fortalece mais quando você puxa a regra **sem olhar a fonte** (via `/aula`, questões do TEC ou evocação de olhos fechados antes de abrir um callout).
2. **Dificuldades desejáveis (*desirable difficulties* — Bjork):** estudo confortável demais (ler teoria corrida, fazer 20 questões idênticas em bloco) dá a sensação de aprender e retém pouco a longo prazo. O esforço de tentar lembrar um requisito, ou de resolver uma questão da FCC sem olhar a fórmula, é o que produz retenção durável. A dificuldade só ajuda se você **consegue** acertar com esforço: se não sabe nada do assunto, primeiro estude, depois teste.
3. **Efeito da hipercorreção (*hypercorrection effect* — Butterfield & Metcalfe):** erros cometidos **com alta confiança** tendem a ser corrigidos com mais firmeza do que erros de chute, desde que você veja a resposta certa logo em seguida. Por isso o erro "tinha certeza e errei" é o mais valioso do caderno: registre-o na hora (`/tec-erros` → `Erradas/`) e anote quais questões foram chute (o plano do simulado já pede isso).
4. **Teoria da carga cognitiva (Sweller):** a memória de trabalho aguenta **poucos elementos novos de uma vez** (a estimativa corrente é de uns 4). Em matéria inédita, como a **LTE-RS**, engolir uma lei inteira de uma vez estoura a carga. O avanço deve ser fatiado em micro-blocos seguidos de teste imediato.
5. **Tipo de conteúdo muda o método:** Direito e Legislação (declarativo, literal), Contabilidade e Exatas (procedimento que se aprende fazendo) e Economia/TI (conceitual, sistêmico) pedem treinos diferentes. Estudar Contabilidade Avançada como se fosse Constitucional, ou RICMS-RS como se fosse Estatística, é o erro de método mais comum.

---

## 2. Mapa Metodológico por Natureza da Matéria (O Que Fazer em Cada Uma)

> [!abstract] Diagrama Estruturado (Mermaid)
> ```mermaid
> flowchart TD
>     Grade["Grade Semanal SEFAZ-RS (Slots S1 a S5)"]
>
>     Grade --> G1["1. Legislação Tributária (LTE e Reforma)"]
>     Grade --> G2["2. Exatas e Contabilidade Avançada/Custos"]
>     Grade --> G3["3. Direitos e Auditoria"]
>     Grade --> G4["4. Fluência de Dados, TI e Economia"]
>
>     G1 --> M1["Declarativo literal (esquece rápido)"]
>     G2 --> M2["Procedimento (execução no papel)"]
>     G3 --> M3["Semântico e contrastivo"]
>     G4 --> M4["Sistêmico e conceitual"]
>
>     M1 --> A1["Avanço: /absorver-pdf + Grifo Semântico"]
>     A1 --> R1["Revisão: /aula em S1 + Lei recolhida + Questões FCC"]
>
>     M2 --> A2["Avanço: 1 exemplo curto, depois papel e caneta"]
>     A2 --> R2["Revisão: Baterias Intercaladas no TEC"]
>
>     M3 --> A3["Avanço: Quadros de Confronto (Pares Vizinhos)"]
>     A3 --> R3["Revisão: Caça à palavra trocada + Erradas/"]
>
>     M4 --> A4["Avanço: Esquemas Visuais + Régua SEFAZ-SP"]
>     A4 --> R4["Revisão: Questões FCC (CE/GO/SP)"]
> ```

### 🔄 O Fluxo Completo: Estudo, Leitura, Fixação e Revisão

![[SEFAZ RS - Fluxo Neurocientífico - 4 Fases de Estudo e Revisão.jpg]]

> [!abstract]- Diagrama Estruturado (Mermaid)
> ```mermaid
> flowchart TD
>     subgraph F1["FASE 1: AVANÇO E LEITURA ATIVA (Slot S2 - 90 min)"]
>         P1["1. Pré-Teste (5 min): Ler headings ou 2 questões"] --> P2["2. Leitura Ativa Fatiada (50 min): Pausa a cada 15m para evocar"]
>         P2 --> P3["3. Fixação Imediata (35 min): 15 questões ou /aula do tópico"]
>     end
>
>     subgraph F2["FASE 2: CONSOLIDAÇÃO DE 24H (Sono + Slot S1 - 30 min)"]
>         S1["4. Sono: consolida o que foi estudado"] --> S2["5. Slot S1 Matinal (30 min): Evocação sem olhar a nota (/aula)"]
>     end
>
>     subgraph F3["FASE 3: REVISÃO ESPAÇADA (ESCADAS DO COFRE, seção 4)"]
>         Q1["6. Bateria Intercalada no TEC (Slots S3 e S4)"] --> Q2{"Taxa de Acerto?"}
>         Q2 -->|">= 80% (sinal verde)"| Q3["7A. Sem releitura da nota: a escada do cofre marca a próxima volta"]
>         Q2 -->|"< 80% ou Dúvida"| Q4["7B. Hipercorreção: Registra em Erradas/ (/tec-erros)"]
>     end
>
>     subgraph F4["FASE 4: LOOP DE CORREÇÃO E VACINA"]
>         E1["8. Abre a nota de MATERIAS/ só no parágrafo do erro"] --> E2["9. Cria Vacina / Quadro de Pares Vizinhos"]
>         E2 --> E3["10. Volta pelo Plano do dia e, se treinado na /aula, pela fila do S1"]
>     end
>
>     P3 --> S1
>     S2 --> Q1
>     Q4 --> E1
>     E3 -.->|"Re-teste pela escada do cofre"| S2
> ```

### 📜 Grupo 1: Legislação Tributária (LTE Nacional + LTE Gaúcha + Reforma Tributária)
* **Notas-alvo:** [[P2 - Legislação Tributária Estadual (RS)]], [[P2 - Legislação Tributária Estadual (BA)]] (parte nacional: LC 87, LC 24/160, LC 123), [[P2 - Reforma Tributária]].
* **Diagnóstico:** é onde está sua **maior perda ponderada nas provas FCC (40%–60%)**. A legislação estadual tem regras arbitrárias (alíquotas, prazos, hipóteses de diferimento, substituição tributária, vedação ao crédito) que se esquecem rápido e se **confundem entre si** (regra da LC 87 com a da Lei 8.820/89, ou com a Reforma).
* **Como estudar (Slots S2 de Seg/Ter/Qua/Sex e S3 de Qui/Sáb):**
  1. **Ingestão em fatias (`/absorver-pdf`):** uma lei por vez (começando pela Lei 8.820/89 e RICMS-RS), sempre com o **texto literal recolhido** (`PY/lei-literal.py`).
  2. **Codificação por contraste:** nunca leia uma regra da LTE-RS solta; crie a ponte com a regra geral da Lei Kandir (LC 87) destacando só **o que o RS especificou, restringiu ou fixou em percentual/prazo**.
  3. **Literalidade cirúrgica:** aplique a regra do seu `Agenda.md`: na FCC/IBAM, antes de julgar um item de legislação, nomeie mentalmente **"o que o item garante e o que ele nega"**. Desconfie de palavra trocada (prazo, sujeito, "vedado/permitido", "salvo/inclusive"), nunca de item que apenas omitiu parte do artigo.

---

### 📐 Grupo 2: Contabilidade Avançada, Custos e Exatas (Mat. Financeira, Estatística, RLM)
* **Notas-alvo:** [[P2 - Contabilidade Avançada e de Custos]], [[P2 - Matemática Financeira]], [[P1 - Estatística]], [[P2 - Estatística Aplicada]], [[P1 - Raciocínio Lógico]].
* **Diagnóstico:** Contabilidade Geral já está em 100% (modo manutenção), mas **Contabilidade Avançada/Custos (50%–55%)** e **Mat. Financeira/Estatística (50%–67%)** são procedimento: só se aprende fazendo. Ler teoria ou assistir resolução passiva rende pouco.
* **Como estudar (Slots S3 de Seg/Ter, S2 de Qui/Sáb e S4 de Qui):**
  1. **Exemplo curto, depois exercício (*worked-example effect*, Sweller):** em tópico novo (ex.: *ARIMA, Lasso, SVM* em Estatística, ou um pronunciamento contábil menos visto), estude **1 exemplo resolvido passo a passo** para ver o algoritmo e passe logo para problemas no papel, sem consultar a nota. À medida que o tópico fica familiar, reduza o exemplo e aumente o exercício (o exemplo resolvido ajuda iniciante e atrapalha quem já domina).
  2. **Intercalação (*interleaving*):** em Contabilidade Avançada e Custos, a FCC derruba pelo detalhe do pronunciamento (taxa efetiva × contratual, VJORA × VJR, dividendo proposto × adicional, mais-valia × goodwill, custeio por absorção × variável). Não faça 15 questões seguidas só de Equivalência Patrimonial; monte cadernos no TEC **misturando 4 ou 5 CPCs**. Assim você treina a *identificar qual regra aplicar* a cada questão.
  3. **Dissecção de armadilha numérica:** quando errar uma conta (como o CV com soma de constante em Estatística, ou o DFC em Contabilidade), anote no caderno de erros o **passo exato** onde a mão desviou e refaça a conta limpa 24h depois.

---

### ⚖️ Grupo 3: Direitos (Tributário, Constitucional, Administrativo, Empresarial, Financeiro) e Auditoria
* **Notas-alvo:** [[P2 - Direito Tributário]], [[P1 - Direito Constitucional]], [[P1 - Direito Administrativo]], [[P1 - Direito Financeiro]], [[P1 - Direito Civil]], [[P1 - Penal]], `P1 - Direito Empresarial.md` (Fase 3), [[P1 - Auditoria]].
* **Diagnóstico:** você já tem base forte em várias dessas matérias (Auditoria 90–100%, Constitucional/Adm 83% no CE, Direito Tributário 60–73%). O teto aqui não é falta de leitura; é **confusão entre institutos vizinhos** (ex.: *ECD × ECF*, *EFD-Contribuições × EFD-Reinf*, *intermediação × fornecimento na Súmula 524 STJ*, *competência × caixa na LRF*) e jurisprudência específica.
* **Como estudar (Slots S5 de Seg/Qui, S3 de Qua/Sex, S4 de Seg/Ter/Sáb):**
  1. **Zero releitura linear:** não abra `P2 - Direito Tributário.md` (6,2 mil linhas) para ler do começo ao fim. O estudo entra **puxado por diagnóstico** (`PY/risco-heading.py`, `PY/aula-fila.py` e cadernos da FCC).
  2. **Pares vizinhos (*contrastive drills*):** sempre que o caderno `Erradas/` mostrar que você trocou o conceito A pelo B, use a `/aula` ou monte um quadro de 3 colunas na nota (`Critério | Instituto A | Instituto B`). Gravar a diferença funciona melhor do que decorar definições isoladas.
  3. **Matéria nova (Direito Empresarial na Fase 3):** use a **engenharia reversa calibrada**: mapeie os artigos da Lei 6.404/76, do Código Civil (arts. 966 a 1.195) e da Lei 11.101/05 mais cobrados nas últimas 3 provas da FCC antes de construir a nota.

---

### 💻 Grupo 4: Fluência de Dados, TI e Economia da Tributação / Finanças Públicas
* **Notas-alvo:** `P2 - Fluência de Dados *`, [[P2 - Tecnologia da Informação]], [[P2 - Finanças Públicas]], [[P1 - Micro e Finanças Públicas]], [[P1 - Macro Economia]].
* **Diagnóstico:** Fluência de Dados/TI tem **resultado instável (80%, 84%, 40%)** porque a FCC alterna entre questões conceituais clássicas (bancos de dados, modelagem, segurança) e detalhes técnicos modernos (governança de IA, Python/SQL, registros específicos). Já Economia da Tributação (Ramsey, Laffer, Tiebout, Coase, peso morto) tem lacuna teórica real no cofre.
* **Como estudar (Slots S5 de Ter/Sex e S4 de Qua):**
  1. **Fechar lacunas pela régua FCC:** use a [[Régua FCC - SEFAZ-SP 2025 - Anexo III]] como checklist. Para cada tópico sem cobertura (ex.: *Tiebout, Regra de Ramsey, Excesso de Gravame/Peso Morto*), faça uma absorção curta focada em **(a) premissa do modelo, (b) fórmula/gráfico intuitivo, (c) conclusão de política fiscal que a FCC cobra**.
  2. **Codificação visual e prática em TI/Dados:** para SQL, Python e estruturas de dados, não decore texto corrido; leia a tabela/query como um fluxograma de entrada e saída.

---

## 3. Como Operar os Slots Diários (S1 a S5)

Sua grade semanal tem **6h/dia (`S1` de 30m, `S2/S3/S5` de 90m, `S4` de 60m)**. A divisão abaixo usa o fato prático de que leitura nova rende mais quando você está descansado e que, no fim do dia, tarefas curtas e interativas funcionam melhor do que leitura longa.

| Slot | Duração | Papel | Protocolo de execução |
| :--- | :--- | :--- | :--- |
| **S1** | **30 min** | **Recuperação sem consulta** | **Não leia teoria.** Rode `python3 PY/aula-fila.py` e ataque o que "volta hoje" + os reincidentes de `Erradas/`, via `/aula`. Tente lembrar prazos, alíquotas e distinções **antes** de abrir qualquer nota. |
| **S2** | **90 min** | **Avanço (LTE ou Cont. Avançada)** | Você está mais descansado: aproveite para o conteúdo novo e pesado.<ul><li>**5 min:** *pre-testing* (olhe 2 questões ou a árvore de headings, para saber o que procurar).</li><li>**50 min:** absorção ativa da lei nova (LTE-RS) ou resolução no papel (Cont. Avançada).</li><li>**35 min:** fixação imediata (`/aula` do heading recém-absorvido ou 15 questões FCC no TEC).</li></ul> |
| **S3** | **90 min** | **Aprofundamento prático e discriminação** | **Cont. Avançada/Custos:** 10 a 12 problemas cabeludos da FCC no papel, com cronômetro, e dissecção imediata dos erros.<br/>**Direito Tributário / LTE:** bateria de 25 questões FCC mistas + abertura da nota *apenas* nos dispositivos das questões erradas ou duvidosas. |
| **S4** | **60 min** | **Contraste (matérias secundárias / bloco geral)** | Mudança de assunto (Exatas, Economia, Direito Financeiro/CASP, rodízio de Direitos). Vá direto para **baterias de 15–20 questões** (se já tiver base) ou **estudo cirúrgico de 1 subtópico da Fase 3** seguido de 10 questões. |
| **S5** | **90 min** | **Consolidação no fim do dia / Discursiva (Sáb)** | À noite, leitura longa rende menos; prefira **tarefa interativa curta** (questões de TI/Fluência de Dados, Reforma Tributária, Auditoria Fiscal).<br/>**No sábado:** estudo de caso discursivo (20 linhas): exige recuperar a norma da memória e escrevê-la, que é a forma mais exigente de recuperação. |
| **Dom** | **S1+S2+S3, S4, S5** | **Teste cumulativo** | Simulado FCC (80 q), correção com o caderno de erros (2 h) e fechamento da semana (1 h). É o teste que cobre tudo o que foi estudado, então use o resultado para decidir a semana seguinte (seção 4). |

---

## 4. Quando Cada Coisa Volta (o Motor de Revisão do Cofre)

O protocolo **não tem calendário próprio**. Três mecanismos do cofre respondem a perguntas diferentes, e todos já rodam. Em vez de reler matérias, você revisa **erros e lacunas**, na data que eles apontam.

| Pergunta | Quem responde | Regra real (constantes dos scripts) |
| :--- | :--- | :--- |
| **O conceito que treinei ou errei na `/aula` volta quando?** (S1) | `PY/aula-fila.py` | Errou: volta no dia seguinte. Acertou depois de ter errado: volta em 2 dias. **Dominado** = as 2 últimas respostas certas, em lotes e ângulos diferentes; não some, e volta em **7, 21 e 45 dias** (um erro zera e reinicia o ciclo de 1 dia). Desde 19/10 a fila oculta as notas de Santos e não usa data de prova (só com `--prova`). **Reincidente do caderno** = heading com 2 ou mais erros nos últimos 60 dias e nenhuma linha no log da `/aula`. |
| **O heading lido ou testado precisa de revisão ou de questões?** (Plano do dia) | `PY/plano-dia.py` | Intervalo desde o último contato (caderno ou escrita) conforme o **domínio** (`dom`) do heading: `dom` 0–2 → 7 dias, 3 → 15, 4 → 30, 5 → 60. Erro de caderno puxa revisão por 30 dias. Acerto abaixo de 70% no tópico entra na Fila de reforço; abaixo de 60% o plano manda reler antes de refazer. |
| **Qual resumo releio primeiro?** | [[Agenda de releitura]] | Intervalo pelo acerto do bloco nos últimos 30 dias: < 50% → 2 dias, < 65% → 5, < 75% → 10, < 85% → 21, ≥ 85% → 45 (sem dado: 7). A ordem vem do [[Ganho potencial]]: entre dois resumos vencidos, vai primeiro o que vale mais ponto. |

**Regras de bolso que o protocolo adiciona por cima:**

1. **Caderno com ≥ 80% de acerto = não reabra a nota.** Acertar já foi o ato de revisar. O 80% é só um sinal de triagem; a **data da próxima volta** vem das escadas acima (a meta do Ganho potencial é 85%, e o corte de erro do plano é 70%).
2. **Leitura só no que falhou:** nas matérias já estudadas, a nota só é aberta nos itens que você errou ou acertou chutando entre duas alternativas.
3. **Chute certo é lacuna.** Marque o que chutou; no caderno de erros, ele entra como dúvida.
4. **Fim do dia:** nos últimos 15 minutos (ou logo depois do `/importar-tec`), passe o olho nas "vacinas" de 1 linha das questões erradas do dia. Há evidência de que dormir logo depois de estudar ajuda a consolidar o que foi visto, e o S1 do dia seguinte fecha o ciclo.
5. **Intercale:** os cadernos de revisão misturam subtópicos e matérias parecidas (ver Grupo 2); blocos de questões idênticas em sequência dão a sensação de domínio sem o efeito.

> [!warning] Pendência conhecida do motor
> **Erro isolado do TEC não entra na `aula-fila`**: ela só traz reincidentes (2 ou mais erros no heading e sem log na `/aula`). Ele volta pelo Plano do dia (janela de 30 dias) ou quando você o trouxer para a `/aula`.
>
> Resolvido em 16/10/2026: a fila do S1 oculta `LTM ISS SANTOS` desde 19/10 (`--concurso todos` traz tudo), deixou de usar a prova de 18/10 como data fixa (`--prova AAAA-MM-DD` quando houver edital) e o conceito dominado agora volta em 7, 21 e 45 dias. A revisão de longo prazo dos headings segue também o `dom` do `plano-dia.py`, que precisa estar atualizado.
