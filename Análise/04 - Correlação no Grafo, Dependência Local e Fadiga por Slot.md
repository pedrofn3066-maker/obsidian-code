---
tipo: analise-quantitativa
frente: "4. Correlação no Grafo e Fadiga por Slot"
banca: FCC
status: modelagem-iniciada
script_alvo: "PY/analise-correlacao.py"
criado: 2026-10-31
tags:
  - estudo/controle
  - planejamento
  - banca/fcc
---

# 04 - Correlação no Grafo, Dependência Local e Fadiga por Slot

Modelagem de **dependência estatística entre tópicos/matérias** (usando a topologia de links `[[Nota#Heading]]` do próprio cofre) e **correlação entre variáveis de contexto da rotina** (slot do dia `S1`–`S5`, duração da bateria e tipo de erro em [[Diagnóstico de erro]]).

> [!abstract] O Cofre como um Grafo de Conhecimento Correlacionado
> Na Teoria de Resposta ao Item tradicional, assume-se **Independência Local** (acertar ou errar uma questão dependeria apenas de $\theta$, sem correlação residual entre itens). No estudo para Fisco Estadual, essa premissa é falsa: quem confunde a regra da LDO no art. 165, § 2º da CF em **Direito Constitucional** tem alta probabilidade de errar o mesmo dispositivo em **Direito Financeiro** e em **CASP**. As pontes que você mantém com `PY/checar-pontes.py` já desenham esse grafo — falta usá-lo para propagar prioridade de estudo e diagnóstico.

## 1. Correlação de Desempenho entre Tópicos e Matérias

### 1.1. Coeficiente Phi ($\phi$ / Correlação de Matthews) e Correlação Tetracórica
Para dois tópicos ou disciplinas $A$ e $B$ avaliados nos mesmos ciclos/provas ou conectados por sobreposição temática, montamos a tabela de contingência $2 \times 2$ de acertos ($1$) e erros ($0$):

| | **Tópico $B$ Certo ($1$)** | **Tópico $B$ Errado ($0$)** |
| :--- | :---: | :---: |
| **Tópico $A$ Certo ($1$)** | $n_{11}$ | $n_{10}$ |
| **Tópico $A$ Errado ($0$)** | $n_{01}$ | $n_{00}$ |

O **Coeficiente Phi ($\phi$)** mede a associação binária direta:

$$\phi_{AB} = \frac{n_{11} n_{00} - n_{10} n_{01}}{\sqrt{(n_{11}+n_{10})(n_{01}+n_{00})(n_{11}+n_{01})(n_{10}+n_{00})}}$$

Já a **Correlação Tetracórica ($r_{\text{tet}}$)** estima a correlação entre os domínios contínuos subjacentes $(\theta_A, \theta_B)$ assumindo uma normal bivariada latente (ideal quando um tópico é mais difícil que o outro, o que reduz artificialmente o $\phi$ bruto).

### 1.2. Decomposição de Variância em Sub-provas Compostas
Em [[Leitura de provas anteriores]], você já identificou empiricamente dois casos críticos de **mascaramento por agregação**:
1. **Contabilidade Geral (100% no SP) + Contabilidade Avançada/Custos (50% no SP):** quando vieram juntas no MT, mostraram 80%.
2. **Finanças Públicas (90% no CE) + Economia (60% no CE):** quando vieram juntas no MT (0/5) e no SP (7/15 = 47%), o bloco desabou.

Pela lei da probabilidade total num bloco composto $C = A \cup B$ com pesos $w_A, w_B$:
$$\theta_C = w_A \theta_A + w_B \theta_B \implies \theta_A = \frac{\theta_C - w_B \theta_B}{w_A}$$
Ao cruzar os dados do `Questoes/Diario/` (onde cada caderno registra os assuntos-folha do TEC em `assuntos:` e `## Erros a revisar`) com as sub-provas compostas, podemos **desagregar matematicamente** a taxa de acerto de cada sub-ramo, impedindo que o `Ganho potencial` subestime o buraco da metade fraca.

## 2. Propagação de Risco no Grafo de Pontes (`[[Nota#Heading]]`)

As notas de `MATERIAS/` e `SEFAZ RS/` são costuradas por wikilinks de ponte (`🔗 Ponte`, validados por `PY/checar-pontes.py`). Exemplos reais do seu cofre:
- `[[P1 - Direito Financeiro#LDO]]` $\leftrightarrow$ `[[P1 - Direito Financeiro#Anexo de Metas Fiscais]]` $\leftrightarrow$ `[[P1 - Direito Constitucional#Disposições Gerais]]` (tese do RE 905.357).
- `[[P2 - Legislação Tributária Estadual (RS)#- ICMS na CF/88 e leis complementares nacionais: combustíveis (LC 192/2022)]]` $\leftrightarrow$ `[[P2 - Direito Tributário]]`.
- `[[P1 - Contabilidade Geral]]` $\leftrightarrow$ `[[P2 - Contabilidade Avançada e de Custos]]` $\leftrightarrow$ `[[P2 - CASP]]`.

### Modelo de Difusão de Risco (1-Hop Graph Propagation)
Seja $R_0(u)$ o risco próprio do heading $u$ (calculado a partir de erros recentes no caderno + ilusões de saber `!` na `/aula`). Definimos o **Risco Propagado $R(u)$** somando uma fração de amortecimento $\gamma \in [0{,}15; 0{,}25]$ do risco dos headings vizinhos $v \in \mathcal{N}(u)$ conectados por ponte:

$$R(u) = R_0(u) + \gamma \sum_{v \in \mathcal{N}(u)} \frac{R_0(v)}{\sqrt{\text{deg}(u) \cdot \text{deg}(v)}}$$

**Efeito prático:** se você errou 3 vezes *Emendas ao PLOA* em Direito Financeiro, o heading irmão em Direito Constitucional sobe automaticamente na fila de atenção da `/aula`, mesmo que você ainda não tenha feito um caderno específico de Constitucional naquela semana!

## 3. Correlação Fisiologia / Horário × Tipo de Erro (`erro_tipo`)

O cofre já classifica os cadernos de `Questoes/Diario/` em três naturezas de falha ([[Diagnóstico de erro]]):
1. `desconhecimento` (lacuna teórica real — remédio: reler a regra e fazer resumo/recuperação ativa).
2. `excecao` (conhecia a regra geral, mas caiu na exceção ou jurisprudência — remédio: quadro de confronto e lupa).
3. `desatencao` (sabia a matéria, mas leu "correto" onde estava "incorreto", ou pulou uma palavra no enunciado — remédio: controle de velocidade e grifo de comando).

### Hipóteses Estatísticas para Testar nos Dados do `Diario` e `Aula`
Cruzando a data/slot da nota (`S1`, `S2`, `S3`, `S4`, `S5` de [[Slots (Grade Semanal)]]) com o `erro_tipo` e com a taxa de acerto:
- **Hipótese 1 (Curva de Fadiga Pré-Frontal por Slot):** a proporção de erros por `desatencao` e `excecao` (e de "Certeza Errada" `!` na `/aula`) cresce nos slots do fim da tarde (`S4`/`S5`) em comparação aos blocos matinais (`S2`/`S3`, pico de foco pós-08:00)?
- **Hipótese 2 (Efeito Tamanho do Caderno):** em baterias longas (> 25 questões seguidas no TEC), a taxa de acerto nos últimos 20% das questões cai significativamente em relação aos primeiros 50% (*vigilance decrement*)?
- **Aplicação na Grade Semanal:** se uma matéria exige leitura minuciosa de pegadinha literal ou cálculo em múltiplas etapas (ex.: **Contabilidade Avançada** e **LTE**), alocá-la num slot de alta taxa histórica de `desatencao` destrói o rendimento do treino.

## 4. Conexões no Cofre
- Painel central: [[Análise]]
- Frente anterior: [[03 - Calibração Metacognitiva, Confiança e Brier Score]]
- Próxima frente: [[05 - Roadmap de Implementação em Python (PY) e Painéis]]
- Scripts e painéis relacionados: `PY/checar-pontes.py`, `PY/plano-dia.py`, [[Diagnóstico de erro]], [[Slots (Grade Semanal)]]

## 5. Resultados Empíricos Reais do Cofre (`PY/analise-correlacao.py` — 31/10/2026)

Dados extraídos da varredura completa do grafo de notas de estudo (`MATERIAS/` + `SEFAZ RS/`: **653 headings conectados por 905 pontes bidirecionais**) e dos **242 registros do `Questoes/Diario/`** (`191` cadernos do TEC somando `3.761` questões + `51` baterias da `/aula`).

### 5.1. Dependência Local Confirmada entre Matérias Diferentes (Erro nos DOIS lados da Ponte)

Os 8 pares interdisciplinares abaixo comprovam a violação da independência local: você errou questões **nos dois extremos da mesma ponte conceitual**:

| # | Polo A (Matéria / Heading / Erros) | $\leftrightarrow$ | Polo B (Matéria / Heading / Erros) | Núcleo Conceitual Compartilhado |
| :-: | :--- | :-: | :--- | :--- |
| **1** | `[[P1 - Direito Financeiro#Lei de Responsabilidade Fiscal (LRF) — Bloco VII (disposições, planejamento, receita, despesa)]]` (**27 erros**) | $\leftrightarrow$ | `[[P2 - CASP#1.REGIMES ORÇAMENTÁRIO E PATRIMONIAL]]` (**2 erros**) | Competência patrimonial vs. regime orçamentário e restos a pagar / despesa |
| **2** | `[[P1 - Direito Financeiro#Lei de Responsabilidade Fiscal (LRF) — Bloco VII (disposições, planejamento, receita, despesa)]]` (**27 erros**) | $\leftrightarrow$ | `[[P1 - Direito Constitucional#Dos Orçamentos (Finanças Públicas, arts. 165 a 169 da CF/1988)]]` (**2 erros**) | PPA × LDO × LOA, Anexo de Metas Fiscais e revisão geral anual (RE 905.357) |
| **3** | `[[P1 - Direito Financeiro#Lei de Responsabilidade Fiscal (LRF) — Bloco VII (disposições, planejamento, receita, despesa)]]` (**27 erros**) | $\leftrightarrow$ | `[[P1 - Direito Constitucional#- Competências para Fiscalização e Tribunal de Contas da União (arts. 70 a 75)]]` (**2 erros**) | Parecer prévio, tribunais de contas e fiscalização financeira |
| **4** | `[[P2 - Direito Tributário#Decadência e prescrição (arts. 173 e 174)]]` (**14 erros**) | $\leftrightarrow$ | `[[P1 - Direito Civil#- Prescrição e decadência;]]` (**10 erros**) | O que cada instituto extingue, conhecimento de ofício e causas interruptivas/suspensivas |
| **5** | `[[P2 - Legislação Tributária Estadual (RS)#- Lei 6.537/73: infrações e penalidades]]` (**18 erros**) | $\leftrightarrow$ | `[[P2 - Direito Tributário#Dívida Ativa Tributária (arts. 201 a 204 do CTN)]]` (**1 erro**) | Termo de inscrição, presunção relativa de liquidez e certeza e momento da inscrição |
| **6** | `[[P2 - Direito Tributário#Responsabilidade Tributária]]` (**7 erros**) | $\leftrightarrow$ | `[[P1 - Direito Administrativo#- Controle da administração pública;]]` (**9 erros**) | Responsabilidade pessoal do agente/gestor, dolo/excesso de poderes |
| **7** | `[[P2 - Direito Tributário#Decadência e prescrição (arts. 173 e 174)]]` (**14 erros**) | $\leftrightarrow$ | `[[P1 - Direito Constitucional#Dos Princípios Gerais (Sistema Tributário Nacional, arts. 145 a 149-B da CF/1988)]]` (**3 erros**) | Reserva de Lei Complementar (art. 146, III, b) para prescrição e decadência tributárias |
| **8** | `[[P2 - Direito Tributário#Dos Tributos e Contribuições (arts. 12 a 41 da LC nº 123/2006)]]` (**12 erros**) | $\leftrightarrow$ | `[[P2 - Reforma Tributária#Regimes de apuração: opção pelo regime regular ou Simples (art. 41)]]` (**2 erros**) | Transferência de créditos de IBS/CBS e ICMS por optante pelo Simples Nacional |

### 5.2. Top 8 "Pontos Cegos por Vizinhança" (Difusão 1-Hop, $\gamma = 0{,}25$)

Headings que estão com **risco próprio zero ou baixo** (pouco ou nenhum teste direto recente), mas que recebem alta contaminação por estarem conectados a tópicos onde você está errando:

| # | Heading Vizinho (Ponto Cego a Testar) | Risco Próprio | Risco Herdado | Fonte da Contaminação (Ponte Direta) |
| :-: | :--- | :---: | :---: | :--- |
| **1** | `[[P2 - Direito Tributário#Impostos Federais, Estaduais, Municipais]]` | 0,0 | **+4,05** | `[[P2 - Legislação Tributária Estadual (RS)#- Lei 8.821/89 e Decreto 33.156/89]]` (12 erros em ITCD) |
| **2** | `[[P1 - Auditoria#2.1 Guia Prático da EFD-ICMS/IPI — Estrutura Geral]]` | 0,0 | **+3,22** | `[[P1 - Auditoria#1.1 Conceitos de SPED e seus Módulos]]` (15 erros) |
| **3** | `[[P2 - Direito Tributário#Dívida Ativa Tributária (arts. 201 a 204 do CTN)]]` | 1,5 | **+3,12** | `[[P2 - Legislação Tributária Estadual (RS)#- Lei 6.537/73: infrações e penalidades]]` (18 erros + 1 ilusão) |
| **4** | `[[P2 - Direito Tributário#Jurisprudência em Matéria Tributária]]` | 0,0 | **+2,22** | `[[P2 - Direito Tributário#Decadência e prescrição (arts. 173 e 174)]]` (14 erros) |
| **5** | `[[P1 - Auditoria#Presunção de omissão de receitas (o Bizu máximo de Auditoria)]]` | 0,0 | **+1,96** | `[[P2 - Reforma Tributária#Fiscalização: omissão de receita e presunções]]` (8 erros) |
| **6** | `[[P1 - Direito Financeiro#Classificação por Fonte / Destinação de Recursos]]` | 0,0 | **+1,85** | `[[P1 - Direito Financeiro#Lei de Responsabilidade Fiscal (LRF) — Bloco VII (disposições, planejamento, receita, despesa)]]` (27 erros) |
| **7** | `[[P2 - Contabilidade Avançada e de Custos#- Escrituração, Balancete, Atos e Fatos;]]` | 0,0 | **+1,78** | `[[P1 - Contabilidade Geral#Escrituração, partidas dobradas, fatos contábeis]]` (6 erros) |
| **8** | `[[P1 - Direito Empresarial#Escrituração: obrigatoriedade, livros e fichas]]` | 1,5 | **+1,72** | `[[P2 - Contabilidade Avançada e de Custos#Livros contábeis]]` (8 erros + 1 ilusão) |

### 5.3. Análise de Fadiga Semanal e Natureza da Falha no `Diario` (`191` Cadernos TEC, `3.761` Questões)

#### A. Decomposição por `erro_tipo`
- **`desconhecimento` (`37` cadernos, `708` q):** taxa de acerto cai para **65,1%** (`247` erros) — é o único tipo de falha que derruba o caderno para a faixa de releitura (< 65%).
- **`desatencao` (`14` cadernos, `258` q):** taxa de acerto em **71,7%** (`73` erros) — mantém o patamar bruto, mas drena os 3 a 5 pontos que separam a aprovação do corte.
- **`excecao` (`13` cadernos, `276` q):** taxa de acerto alta (**80,4%**, `54` erros) — confirma o achado da Nota 03: você já domina a matéria em nível de 80%+, e os poucos erros vêm de ressalvas específicas plantadas pela FCC.
- **`(vazio)` (`127` cadernos, `2.519` q):** acerto de **75,2%** (`624` erros sem classificação).

#### B. Curva Semanal de Fadiga Cognitiva (Segunda a Domingo)

| Dia da Semana | Cadernos TEC | Acertos / Questões | Taxa de Acerto | Diagnóstico Fisiológico / Rotina |
| :--- | :---: | :---: | :---: | :--- |
| **Segunda-feira** | 30 | 511 / 674 | **75,8%** | ✅ Alta energia pós-domingo |
| **Terça-feira** | 22 | 330 / 426 | **77,5%** | 🏆 **Pico Semanal de Performance** |
| **Quarta-feira** | 26 | 359 / 492 | **73,0%** | ⚪ Estável (média de prova) |
| **Quinta-feira** | 40 | 538 / 721 | **74,6%** | ⚪ Maior volume semanal de questões (`721q`) |
| **Sexta-feira** | 29 | 409 / 575 | **71,1%** | ⚠️ Início da fadiga acumulada da semana (-6,4 p.p. vs. terça) |
| **Sábado** | 17 | 215 / 326 | **66,0%** | 🚨 **Vale de Fadiga Semanal (-11,5 p.p. vs. terça)** |
| **Domingo** | 27 | 401 / 547 | **73,3%** | ✅ Recuperação em simulado/fechamento |

> [!tip] Ajuste Estratégico na Grade Semanal
> O seu aproveitamento no TEC cai de **77,5% na terça-feira** para **66,0% no sábado** (-11,5 pontos percentuais), puxado pelo acúmulo de carga cognitiva de quinta (`721` questões) e sexta (`575` questões). No sábado, priorize revisões guiadas (`/revisao`, leitura de quadros de confronto e baterias curtas de $\le 15$ questões, onde seu acerto médio é **73,6%** vs. **71,9%** nas baterias médias), evitando abrir tópicos inéditos densos de Contabilidade Avançada ou Economia quando a reserva pré-frontal da semana está baixa.
