---
tipo: agenda
atualizado: 2026-12-17
cssclasses:
  - agenda
---

# Agenda

Por onde recomeçar cada matéria. Para a revisão de hoje, [[Revisar hoje]].

```dataviewjs
// Resumo vivo: lê as seções abaixo (um "## matéria" com o callout "Próxima sessão") e monta a tabela.
// A /aula grava nesse formato, então matéria nova aparece aqui sozinha.
const txt = await dv.io.load("Agenda.md");
const limpa = (t) => t
  .replace(/\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|([^\]]+))?\]\]/g, (m, a, b) => b || a)
  .replace(/[*`_]/g, "")
  .replace(/\s+/g, " ").trim();
const alvo = (n) => n.replace(/[#^\[\]|:?]/g, " ").replace(/\s+/g, " ").trim();
const linhas = txt.split(/^## /m).slice(1).map((sec) => {
  const nome = sec.split("\n")[0].trim();
  const m = sec.match(/>\s*\[!todo\][^\n]*\n((?:>[^\n]*\n?)+)/);
  let acao = m ? limpa(m[1].replace(/^>\s?/gm, "")) : "—";
  // Só a 1ª frase, sem o prefixo de data "17/11 (S1):" (23/11/2026): o texto inteiro fica na seção da matéria.
  acao = acao.replace(/^\d{2}\/\d{2}(\s*\([^)]*\))?:\s*/, "").replace(/^\d+[.)]\s*/, "");
  const frase = (acao.match(/^.+?[^\d\s][.!?](?=\s+[A-ZÀ-Ú*("]|$)/) || [acao])[0];
acao = frase.length > 110 ? frase.slice(0, 110).replace(/\s\S*$/, "") + "…" : frase;
  // Data: a mais recente citada em "O que já treinei" e no título do Desempenho. % só com "**X de Y** (NN%)".
  const trechos = (sec.match(/\[!note\][^\n]*treinei\n>[^\n]*/) || [""])[0] + (sec.match(/\[!info\][^\n]*Desempenho[^\n]*/) || [""])[0];
  const hoje = dv.date("today");
  const datas = [...trechos.matchAll(/(?:^|[\s(>])(\d{2})\/(\d{2})(?=[\s,:;)])/g)].map((m) => {
    const x = dv.luxon.DateTime.local(hoje.year, +m[2], +m[1]); return x > hoje ? x.minus({ years: 1 }) : x;
  }).filter((x) => x.isValid).sort((a, b) => b - a);
  const d = sec.match(/\[!info\][^\n]*Desempenho \((\d{2}\/\d{2})[^\n]*\n>\s*\*\*(\d+) de (\d+)\*\*/);
  const p = d ? Math.round((100 * Number(d[2])) / Number(d[3])) : null;
  return { nome, acao, data: datas[0], p };
}).sort((a, b) => (b.data || 0) - (a.data || 0));
const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;");
const linha = (r) => `<div class="nx-linha"><span class="t"><a class="internal-link" data-href="Agenda#${esc(alvo(r.nome))}" href="Agenda#${esc(alvo(r.nome))}">${esc(r.nome)}</a><small>${esc(r.acao)}</small></span>${r.p == null ? "" : `<span class="nx-selo ${r.p < 60 ? "ruim" : r.p < 80 ? "medio" : "bom"}">${r.p}%</span>`}<span class="d">${r.data ? r.data.toFormat("dd/MM") : ""}</span></div>`;
const N = 10; // as mais recentes; as outras ficam fechadas
dv.el("div", "").innerHTML = `<div class="nx-linhas">${linhas.slice(0, N).map(linha).join("")}</div>
<details class="nx-mais"><summary>Mais ${linhas.length - N} matérias, da mais recente para a mais antiga</summary><div class="nx-linhas">${linhas.slice(N).map(linha).join("")}</div></details>`;
```

> [!tip]- Regra de ouro dos erros
> Em quase todos os cadernos o erro foi **de leitura, não de conteúdo**: marcar Errado em cópia fiel da lei, ou aceitar uma palavra, número ou instituto vizinho. Antes de marcar, nomeio o que o item **garante** e o que ele **nega**. Item que só **corta** texto não está errado. Só marco Errado quando uma palavra for **trocada**.

## Direito Previdenciário (Seguridade Social: princípios e financiamento constitucional)

> [!note]- O que já treinei
> 11/12 (/slot S2, bateria P1; /aula lotes 1 e 2): [[P2 - Direito Previdenciário#Tripé da Seguridade: Saúde, Assistência Social e Previdência Social (CF, arts. 196 a 204)]], [[P2 - Direito Previdenciário#SUS: financiamento mínimo, agentes comunitários, piso da enfermagem e competências (CF, arts. 198, §§ 2º a 15, e 200)]], [[P2 - Direito Previdenciário#Jurisprudência do STF na seguridade: saúde, previdência e assistência]] e uma questão em cada princípio. 08/12 (/slot S4, bateria P1; /aula lotes 4 a 7): [[P2 - Direito Previdenciário#Princípios constitucionais da Seguridade Social (I a III): universalidade, uniformidade/equivalência e seletividade/distributividade (CF, art. 194, parágrafo único, I a III)]], [[P2 - Direito Previdenciário#Princípios constitucionais da Seguridade Social (V a VII) e solidariedade: equidade, diversidade da base de financiamento e gestão quadripartite (CF, arts. 194, parágrafo único, V a VII, 195 e 3º, I)]], [[P2 - Direito Previdenciário#Irredutibilidade do valor dos benefícios × preservação do valor real e deflação (CF, arts. 194, parágrafo único, IV, e 201, § 4º)]], [[P2 - Direito Previdenciário#Anterioridade nonagesimal, evolução histórica (Q20 RFB) e mapa de cobrança (FGV 2023 + 123 questões do PDF 1)]], [[P2 - Direito Previdenciário#Seguridade Social: conceito constitucional, tripé e organização (CF, arts. 194 e 195)]], [[P2 - Direito Previdenciário#Tripé da Seguridade: Saúde, Assistência Social e Previdência Social (CF, arts. 196 a 204)]]. Caderno de erros: [[ERRO DIREITO PREVIDENCIÁRIO]].

> [!todo] Próxima sessão
> **12/12, `/revisao`** nos 4 conceitos do Tripé que voltam: **critérios diferenciados** primeiro (só deficiência e efetiva exposição a agentes nocivos; **vedada a caracterização por categoria profissional ou ocupação**; pedir pela vedação), **capital estrangeiro na saúde** (vedado, salvo casos previstos em lei), **vinculação de até 0,5% da RTL** (só Estados e DF; vedado pessoal, dívida e custeio) e **conversão de tempo especial** (só até a EC 103/2019). Em 13/12, confirmar a **subvenção vedada a instituição com fins lucrativos**. Depois `/aula` em *Legislação previdenciária: conteúdo, fontes e autonomia* e em *Vigência, validade e eficácia*, nunca treinados.

> [!info]- Desempenho (11/12, /slot S2 e /aula)
> **13 de 22** (59%): bateria P1 10/15; aula 1/4 e 2/3. Tripé 3/11; SUS 3/3, Jurisprudência 2/3, princípios e irredutibilidade 6/6. Sem ilusão de saber. Calibração: certeza 2/2, sem marca 8/11, chute 3/9 (metade das questões sem marca). Padrões: **exceção da CF não memorizada** (6: capital estrangeiro, subvenção, categoria profissional), **sujeito trocado** (2: Município na vinculação), **marco temporal** (1: conversão até a EC 103) e **jurisprudência** (1: pensão do viúvo, RE 659.424). Causas: 7 por desconhecimento e 2 por exceção. Funcionou: o mesmo ponto em outro ângulo no lote seguinte virou vinculação, conversão e subvenção. O núcleo dos critérios diferenciados já fixou; falta a vedação.

## Legislação Aduaneira

> [!note]- O que já treinei
> 16/12 (/aula lotes 4 a 9): [[P2 - Legislação Aduaneira#Território aduaneiro, zona primária e zona secundária (RA, arts. 2º e 3º)]], [[P2 - Legislação Aduaneira#Zonas de vigilância aduaneira (RA, art. 4º)]], [[P2 - Legislação Aduaneira#Recintos alfandegados e portos secos (RA, arts. 9º a 12)]], [[P2 - Legislação Aduaneira#REPEX (RA, arts. 463 a 470)]], [[P2 - Legislação Aduaneira#IPI na importação: incidência, fato gerador e base de cálculo (RA, arts. 237 a 242)]], [[P2 - Legislação Aduaneira#II: não ocorrência e não incidência]] e mais 1 ou 2 questões em fato gerador, compensação do II e tributação da exportação · 15/12 (/slot S2, baterias P1 e P2; /aula lotes 1 a 6): [[P2 - Legislação Aduaneira#II: fato gerador e seu momento]], [[P2 - Legislação Aduaneira#IPI na importação: incidência, fato gerador e base de cálculo (RA, arts. 237 a 242)]], [[P2 - Legislação Aduaneira#Imposto de Exportação (RA, arts. 212 a 217)]], [[P2 - Legislação Aduaneira#II: restituição e compensação]] · 08/12 (/slot S2, baterias P1 e P2; /aula lotes 1 a 3): [[P2 - Legislação Aduaneira#Território aduaneiro, zona primária e zona secundária (RA, arts. 2º e 3º)]], [[P2 - Legislação Aduaneira#Zonas de vigilância aduaneira (RA, art. 4º)]], [[P2 - Legislação Aduaneira#Recintos alfandegados e portos secos (RA, arts. 9º a 12)]], [[P2 - Legislação Aduaneira#Siscomex e Portal Único: conceito, gestão, anuentes e o Novo Processo de Importação (Decreto 660/1992, arts. 2º, 3º, 4º e 9º-A)]] e mais 1 a 2 questões em cada sub-heading de Jurisdição, Tributos e Regimes especiais · **Caderno:** [[ERRO LEGISLAÇÃO ADUANEIRA]] (blocos `16/12`, `15/12` e `08/12`) · **Aula:** [[Claude - P2 - Legislação Aduaneira]]

> [!todo] Próxima sessão
> **17/12, `/revisao`** nos 5 erros da aula de 16/12, em ângulo novo e com `!` ou `?`: **base do IPI** = base do II + II + encargos cambiais ([[P2 - Legislação Aduaneira#IPI na importação: incidência, fato gerador e base de cálculo (RA, arts. 237 a 242)]]); **exportação temporária descumprida** gera multa, não II ([[P2 - Legislação Aduaneira#II: não ocorrência e não incidência]]); **prazo do REPEX** começa no desembaraço, não no registro, e **venda interna** exige exportar o equivalente nacional ([[P2 - Legislação Aduaneira#REPEX (RA, arts. 463 a 470)]]); **zona de vigilância** abrange o Município inteiro atravessado pela linha ([[P2 - Legislação Aduaneira#Zonas de vigilância aduaneira (RA, art. 4º)]]). Junto, o **piso do IE** = (custo + tributos) + 15%, vencido desde 16/12 e ainda não revisto ([[P2 - Legislação Aduaneira#Imposto de Exportação (RA, arts. 212 a 217)]]). Depois, `/aula` em [[P2 - Legislação Aduaneira#Siscomex e Portal Único: conceito, gestão, anuentes e o Novo Processo de Importação (Decreto 660/1992, arts. 2º, 3º, 4º e 9º-A)]]: a anuência (LPCO) é exigida **para o desembaraço**, não para registrar a DUIMP. Ainda sem aula em Tributos: sujeitos do II, regimes simplificados, isenções e similaridade. Erros de bateria sem aula: RADAR, busca em veículo, manifesto não apresentado, guarda de documentos, fiscalização (ininterrupta, em horários determinados ou eventual) e RA como norma infralegal. Seguem de 08/12: prazo geral dos regimes especiais (1 ano + até 5) × REPEX (90 + 90 dias), os três controles e denúncia espontânea no despacho.

> [!info]- Desempenho (16/12, /aula de Jurisdição, REPEX e Tributos)
> **13 de 18** (72%): L1 2/3, L2 3/3, L3 1/3, L4 3/3, L5 3/3, L6 1/3 (no log, lotes 4 a 9). Padrão: **perder o complemento final da regra** ("ainda que parte fique fora", "ainda que descumprido", a terceira parcela da base do IPI), em 3 dos 5 erros; os outros 2 foram no REPEX (data do registro no lugar do desembaraço; repor estoque no lugar de exportar). 4 dos 5 erros são reincidentes. Funcionou: zona primária × secundária, porto seco × loja franca e, sem explicação antes, exportação só com IE e compensação do II. Confiança: 4 de 6 com `?`, 9 de 12 sem marca, nenhuma com `!`. Causas não informadas. Acertos do mesmo dia: confirmar em outro.

## Reforma Tributária

> [!note]- O que já treinei
> 14/12 (/slot S3, bateria P3, e /aula, lotes 4 a 6): [[P2 - Reforma Tributária#Split payment: procedimento simplificado e regras gerais (arts. 33 a 35)]], [[P2 - Reforma Tributária#Recolhimento pelo adquirente e pelo responsável (arts. 36 e 37)]] e [[P2 - Reforma Tributária#ADCT: transição do IBS e da CBS e extinção do ICMS e do ISS (arts. 124 a 129)]] · 07/12 (/slot S3, bateria P3): [[P2 - Reforma Tributária#Split payment: procedimento simplificado e regras gerais (arts. 33 a 35)]], [[P2 - Reforma Tributária#Importações: incidência e bens imateriais e serviços (arts. 63 e 64)]], [[P2 - Reforma Tributária#Representação administrativa e judicial do IBS (art. 156-B, § 2º, V, CF)]], [[P2 - Reforma Tributária#Contencioso administrativo: Comitê de Harmonização e delegação do julgamento]] e os vizinhos dos Blocos 4 e 5 · [[P2 - Reforma Tributária#ITCMD: sujeição ativa, competência por bem (arts. 158 e 159)]] (04/12, /aula lotes 1 a 3), [[P2 - Reforma Tributária#Recolhimento pelo adquirente e pelo responsável (arts. 36 e 37)]] (30/10, lotes 1 e 2), [[P2 - Reforma Tributária#Ressarcimento (arts. 39 e 40)]] (30/10, lote 3), [[P2 - Reforma Tributária#Ressarcimento: prazos (art. 39, §§ 3º a 11)]] (30/10, lote 4), [[P2 - Reforma Tributária#Split payment: procedimento simplificado e regras gerais (arts. 33 a 35)]] (21/10, art. 33), [[P2 - Reforma Tributária#Exportações (arts. 79 a 83)]], [[P2 - Reforma Tributária#Fiscalização: omissão de receita e presunções (art. 335)]], [[P2 - Reforma Tributária#Imposto Seletivo: incidência única, fato gerador e base de cálculo]], [[P2 - Reforma Tributária#Importação de bens materiais (arts. 65 a 78)]] e [[P2 - Reforma Tributária#Operacionalização: plataforma, cadastro e documento fiscal (arts. 58 a 62)]] · **Caderno:** [[ERRO REFORMA TRIBUTÁRIA]] (blocos `14/12`, `07/12`, `04/12`, `03/12`, `30/10`, `21/10` e `13/10`) · **Aula:** [[Claude - P2 - Reforma Tributária]]

> [!todo] Próxima sessão
> **Abrir pela `/revisao` do split** (vencem 15/12): **simplificado não gera crédito** ao adquirente do regime regular (errado 2× em 14/12, acertos seguintes no chute e sem marca; âncora: *percentual estimado → sem relação com o débito → sem crédito → sobra volta ao fornecedor em 3 dias úteis*) e **simplificado opcional, mas imposto por ato conjunto** nas vendas a não contribuintes do regime regular (reincidente desde 12/10). Junto, os outros erros da P3 de 14/12 em outro ângulo: **recolhimento pelo adquirente** (a opção é o próprio recolhimento, sem comunicação prévia; o valor só paga débitos das respectivas operações) e **ADCT 2027–2028** (IBS 0,05% + 0,05% e CBS − 0,1 p.p.; 0,1% e 0,9% é só 2026; reincidente de 30/11). Confirmar com `!`: parcelado proporcional e antecipação de recebíveis (art. 34, II e III), implantação simultânea no varejo e gradual por ato conjunto (art. 35). Ainda sem item no split: art. 34, I (data da liquidação financeira), art. 35, caput, e o procedimento padrão (art. 32, heading *Split payment (arts. 31 a 35)*). **Cashback:** os prazos de 15 e 10 dias da sessão de 07/12 **não estão na nota** (conferido em 14/12): pendência de `/absorver-pdf`, não de questão. Seguem em aberto: **DF-e constitui confissão** do valor devido (art. 60, § 1º); os 3 erros de ITCMD de 04/12 (exterior: primeira ponta no Brasil; excesso de meação proporcional) e os do CGIBS (teto de 0,2% × 0,05%; Secretaria-Geral = 2º Vice); autônomo **de carga** pode optar pelo regular (art. 26, § 1º); ressarcimento (art. 40 primeiro: 30/60/180 dias); guarda de documentos até a decadência. Ainda sem treino: Tabaco em folhas tratadas, Disposições Preliminares (heading sem texto: `/absorver-pdf`), ITCMD (arts. 156, 157 e 160 a 164), CGIBS (art. 7º, arts. 30 a 39, 42 e 49 a 53), art. 81 (exportação sem saída do território).

> [!info]- Desempenho (14/12, /slot S3 P3 e /aula do split)
> **/slot S3 P3: 9 de 15** (Recolhimento pelo adquirente 3/5, ADCT 3/4, split simplificado 1/3, sigilo bancário da LC 105 2/3; 4 de 15 de provas: IBAM Guarulhos Q111 e Q125, FGV SEFAZ-AM Q44, TEC FCC SEFAZ-PE Q24). **/aula do split: 8 de 9** (L4 2/3, L5 3/3, L6 3/3 no avançado). Padrão do dia: **tratar o simplificado como o procedimento padrão** (obrigatório, imposto exato, com crédito), 4 erros. Funcionou: a cadeia *estimativa → sem relação com o débito → sem crédito → sobra em 3 dias úteis* e a conta R$ 900 → 600 → 200 → 100. Ordem cronológica do simplificado ficou dominada (volta em 21/12). Calibração da aula: certeza 2/2, chute 3/4, sem marca 3/3; nenhuma ilusão de saber. Causas dos erros não informadas.

## Administração Geral e Pública (absorção das fichas RFB)

**Absorvido (07 e 08/12):** Adm Geral **10/10** fichas em [[P1 - Administração Geral]] (Blocos A a E); Adm Pública **7/7**: fichas 01 a 03, 06 e 07 (Modelos e Reformas, Bloco A) em [[P1 - Administração e Governança Pública]] (governança, accountability, gestão por resultados, empreendedorismo, processos participativos, LAI, governo aberto, governo eletrônico e digital) e 04 e 05 no Bloco C de [[P1 - Administração Geral]] (qualidade, FNQ, Gespública, atendimento) · **Plano:** [[Plano de ação RFB]] · **Prova:** [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q40]] a Q48

> [!note]- O que já treinei
> 17/12 (/slot S5 e /aula): [[P1 - Administração Geral#- Administrador e Administração]]; [[P1 - Administração e Governança Pública#2. REFORMAS NO BRASIL]] (1930, DL 200/67, CF/88 e PDRAE); [[P1 - Administração e Governança Pública#Nova Gestão Pública: eficiência, eficácia, efetividade e os três estágios]] (só no slot) · **Caderno:** [[ERRO ADMINISTRAÇÃO GERAL]] e [[ERRO ADMINISTRAÇÃO E GOVERNANÇA PÚBLICA]] (blocos `17/12`)

> [!todo] Próxima sessão
> Fazer 3 questões A a E de **papéis de Mintzberg** ([[P1 - Administração Geral#- Administrador e Administração]]), sem explicação antes: **porta-voz** (errado 2 vezes em 2) contra disseminador, elemento de ligação e empreendedor. Depois, confirmar 1967 × 1988 (política × gestão) e os setores do PDRAE, e abrir a `/aula` da **Nova Gestão Pública**: três estágios (contribuinte, cliente, cidadão) e governo como "parte do problema". **Ainda sem treino:** `/aula` em [[P1 - Administração Geral#- Processo organizacional e função administrativa]], na polêmica organização × direção (na FGV, distribuir tarefas e recursos é **organização**; designar e coordenar **pessoas** é direção), que foi a Q40 de 2023. Depois, as trocas das Teorias Administrativas (unidade de comando × de direção, característica × disfunção da burocracia, mecanicista × orgânica) e, na Adm Pública, LAI (25/15/5 anos da produção, 100 anos da informação pessoal, ativa × passiva) e os estágios do governo eletrônico. Seguem sem fonte no pacote: Kingdon, Estado-rede e accountability dialógica (Q48). Os quadros em imagem anotados como pendência em cada ficha ainda precisam ser conferidos no PDF.

> [!info]- Desempenho (17/12, /slot S5 e /aula)
> **/slot S5:** 10 de 18 (Adm. Pública 8 de 13, Adm. Geral 2 de 5). **/aula:** 15 de 17: reformas 3/3 e 3/3, Administrador 2/3 e 7/8 (relâmpago). Padrão do erro: **inversão** (1967 × 1988, norma no topo dos objetivos, governo como solução) e **palavra lida no sentido comum** ("estratégico", "ligação"). Funcionou: separar "quem manda" de "quem executa" e perguntar o que ele leva da conversa. Sem ilusões de saber; as 6 respostas com `?` do slot estavam erradas.

## Direito Financeiro (LRF, Bloco VII)

**Caderno:** [[ERRO DIREITO FINANCEIRO]] (bloco `12/10`, 6 entradas)

> [!todo] Próxima sessão
> Repetir o que errei **em mais de um lote**: Anexo de Metas Fiscais (+2 exercícios, +3 só para a União) e refinanciamento da dívida na LOA ("separadamente"). Depois, a janela da RCL (mês de referência mais 11 anteriores) e o regime de competência na despesa com pessoal.

> [!info]- Desempenho
> Reincidência no mesmo dia: 2 pontos errados em lotes diferentes, mesmo com outra redação. Os outros erros foram detalhe trocado (competência × caixa, janela da RCL) e escolha de alternativa (art. 21, III × IV).

## Direito Administrativo (Lei 14.133, licitações e contratação direta)

> [!note]- O que já treinei
> [[P1 - Direito Administrativo#Formalização dos contratos (arts. 89 a 95)]] (14/12, /slot S4 P4, 3 de 4) · [[P1 - Direito Administrativo#Formalização dos contratos (arts. 89 a 95)]], [[P1 - Direito Administrativo#Garantias (arts. 96 a 102)]], [[P1 - Direito Administrativo#Alocação de riscos e prerrogativas (arts. 103 e 104)]] e [[P1 - Direito Administrativo#Duração e execução dos contratos (arts. 105 a 123)]] (30/11, /slot S4, lote P5) · **Caderno:** [[ERRO DIREITO ADMINISTRATIVO]] (blocos `30/11`, `01/11` e `12/10`) · **Pontos do caderno C03:** [[Questoes/Pontos/2026-11-01 C03 DADM (Ninja - FCC) - Guruja]] · **Aula:** [[Claude - P1 - Direito Administrativo]]

> [!todo] Próxima sessão
> **14/12 (/slot S4 P4):** o art. 95 errou de novo (3º erro, agora no chute): a substituição do termo de contrato tem **duas** portas — dispensa por valor **e** entrega imediata e integral sem obrigações futuras, *independentemente do valor*. Abrir pela `/revisao` desse ponto em ângulo de caso. Remanescentes (negociar acima do adjudicatário), recusa (adjudicatário perde a garantia, remanescente sem sanção) e prorrogação do prazo de assinatura saíram certos.
>
> **30/11 (S4 adiado na metade):** `/aula` nos 2 erros de Contratos da P5 — **formalização (art. 95)**: entrega imediata sem obrigações futuras substitui o contrato *independentemente do valor*, enquanto contrato verbal só vale em pronto pagamento até R$ 10 mil / R$ 13.098,41; e **duração contínua (art. 106, § 2º)**: até **5 anos** iniciais (inclusive software e aluguel de equipamentos; benfeitorias reversíveis é do art. 110). Depois, concluir os itens adiados da bateria S4 (11–20): limite de **25%** (`107462548:Q23`), extinção por inexecução (`107462548:Q25`), pagamentos (arts. 141 e 145) e nulidade (arts. 147–149). Seguem pendentes em C03: sanção × aditamento, fato do príncipe (art. 134), foro internacional, e trazer Estatais (Lei 13.303) e PPP (Lei 11.079) via `/absorver-pdf`.

> [!info]- Desempenho (14/12, /slot S4 P4)
> **3 de 4** na formalização: errou só o art. 95 (`B?`, ficou presa ao valor). Sem ilusão de saber.

> [!info]- Desempenho (30/11, /slot S4 P5; antes: 01/11 C03)
> **30/11 (P5 Contratos):** **2 de 4** — garantias (`107462548:Q19`, chute certo) e matriz de riscos/prerrogativas (certo); errou art. 95 (inverteu onde há teto de valor) e art. 106 (`107462548:Q21`, trocou contínuo até 5 anos por investimento reversível). Sem ilusão de saber. **Antes (01/11 C03):** 11 de 13.

## Direito Administrativo (Bloco B: LAI, LGPD, bens públicos e serviço público)

**Absorvido (11/12, sem treino ainda):** ficha 05 da RFB, com 15 `###` novos e 87 questões FGV: [[P1 - Direito Administrativo#- Intervenção do Estado na propriedade.]] (requisição, ocupação e limitação, servidão, tombamento e desapropriação em 3 `###`), [[P1 - Direito Administrativo#- Bens Públicos.]] (estatais, bens da União e dos Estados, faixa de domínio) e [[P1 - Direito Administrativo#- Serviço Público.]] (Lei 8.987: modalidades, tarifa, subconcessão e transferência, intervenção e extinção) · **Plano:** [[Plano de ação RFB]] (103/161; Administrativo 5/12) · **Caderno:** [[ERRO DIREITO ADMINISTRATIVO]] · **Pontos do caderno C02:** [[Questoes/Pontos/2026-11-01 C02 DADM (Ninja - FCC) - Guruja]]

> [!todo] Próxima sessão
> 1. **Primeiro treino da ficha 05** (`/aula`), pelo que a RFB cobrou: [[P1 - Direito Administrativo#Requisição administrativa (CF, art. 5º, XXV)]] (Q4 de 2023: Estado não requisita bem da União; só a União, no estado de defesa e no de sítio), [[P1 - Direito Administrativo#Uso de bem público: faixa de domínio e direito real de uso]] (Q6 de 2023: a concessionária não cobra da autarquia de saneamento) e [[P1 - Direito Administrativo#Contrato, terceiros, subconcessão e transferência (arts. 23 a 27)]] (ATRFB 2023: subconcessão exige concorrência; transferência de controle só anuência). Depois, [[P1 - Direito Administrativo#Encargos, intervenção e extinção da concessão (arts. 29 a 39)]] (16 questões FGV: 30 × 180 dias, decreto × lei, indenização prévia × posterior).
> 2. **Absorção que segue:** ficha 06 (Licitações, Lei 14.133, partes 1 e 2), com proposta antes de gravar (`/absorver-pdf`).
> 3. Seguem do C02: transparência ativa e informação restrita na LAI, a troca fundamento × princípio da LGPD (chute certo) e o art. 12 da LGPD (dado anonimizado), que não está na nota.

> [!info]- Desempenho (01/11)
> Sessão da `/absorver-caderno` com 3 lotes: **13 de 13**. Certeza 10 de 10, sem marca 2 de 2 e chute 1 de 1 (fundamento × princípio da LGPD, acerto frágil). Sem erro, então não há padrão de erro; o padrão da FCC no caderno (rótulo trocado em instituto vizinho, absolutização) não pegou. Funcionou: nomear o instituto e o que ele nega antes de ler as alternativas.

## Direito Administrativo (Bloco A: Controle da Administração, TCU)

**Caderno:** [[ERRO DIREITO ADMINISTRATIVO]] (bloco `24/10`) · **Trecho:** [[P1 - Direito Administrativo#- Controle da administração pública no direito brasileiro.]] · **Meta Guruja:** atividade #15 (Bloco A), já feita no Guruja

> [!todo] Próxima sessão
> 1. **TCU: ato × contrato** volta pela fila em **25/10**, com um caso prático novo. Antes de ler as alternativas, pergunte: é ato (o TCU susta sozinho) ou contrato (Congresso, depois Executivo, 90 dias e só então o TCU)?
> 2. Seguir para a **Parte 2: Lei 9.784 e LINDB** (5 erros seus, reincidentes). A Lei 9.784 não está no cofre; trazer o texto oficial antes.
> 3. Ainda não treinado no Controle: controle judicial (jurisdição una, motivos determinantes, Súmula 665 do STJ) e controle social. Partes 3 (Organização, Poderes e Atos) e 4 (conceito, fontes, Terceiro Setor) do Bloco A também.

> [!info]- Desempenho (24/10)
> Sessão de `/aula` com 2 lotes (11 e 12): **4 de 6**. Acertou Súmula 347, apreciar × julgar contas, decadência de 5 anos e recursos administrativos (próprio × impróprio). Errou duas vezes o rito do TCU: exigiu autorização do Congresso para sustar ato e depois aplicou ao contrato a regra do ato. É o 4º erro no mesmo ponto (24/09, TEC de hoje, lotes 11 e 12). Funcionou: escolher a alternativa pela regra do ato e do contrato em separado, e não pela frase mais familiar.

## Contabilidade Geral

> [!note]- O que já treinei
> [[P2 - Contabilidade Avançada e de Custos#5. Aplicação do MEP]] (28/10, ajuste de conversão, dividendos e resultado de equivalência) · DMPL em [[P2 - Contabilidade Avançada e de Custos#- Demonstração de Mudança do Patrimônio Líquido (DMPL);]] (11/11, `/aula`, lotes 1 a 5) · **Caderno:** [[ERRO CONTABILIDADE GERAL]] (blocos `12/10`, `27/10` e `28/10`) e [[ERRO CONTABILIDADE AVANÇADA#11/11]] · **Aula:** [[Claude - P2 - Contabilidade Avançada e de Custos]]

> [!todo] Próxima sessão
> **Aquecimento em 12/11:** a fila devolve "reserva de lucros não altera o total do PL" (❌→✅; falta um acerto em ângulo novo para dominar) e "custos de emissão de ações reduzem o PL, sem passar pela DRE" (chute certo). Depois, **`/aula` em [[P2 - Contabilidade Avançada e de Custos#- Demonstração de Lucro e Prejuízo Acumulado (DLPA);]]** (dom 2, nenhum item): fechar DLPA × DMPL, porque a coluna de lucros acumulados é justamente o que a DMPL absorve. Seguem sem item: DRA (dom 1) e Contas do PL (dom 1); o `## - DMPL` do CASP (NBC TSP 11) é território à parte.

> [!info]- Desempenho (11/11, `/aula` de DMPL)
> **12 de 15** (80%). 5 lotes (2/3, 3/3, 1/3, 3/3, 3/3), mais o pré-teste, que errou (colunas × linhas) e não conta. Os 3 erros são 2 padrões: permutação lida como "mexe no total" (reserva de lucros no lote 1; absorção de prejuízo no lote 3) e ajuste retrospectivo mandado para a DRE (lote 3, mesma família do CPC 23 de 03/11). Funcionou: a tabela "o que altera o PL" no lote 2 (3 de 3), o combinado dos dois pontos no lote 5 e **nenhuma ilusão de saber** — as 5 marcas `!` caíram no gabarito, inclusive a do ponto que ele errou 3 vezes em 09/11 com certeza.

## Auditoria (SPED)

**Caderno:** [[ERRO AUDITORIA]] (bloco `12/10`, 9 entradas)

> [!todo] Próxima sessão
> Lote só de **pares vizinhos** em lacuna: ECD × ECF, EFD-Contribuições × EFD-Reinf, CT-e × MDF-e, e "usuários × quem entrega" no Decreto 6.022/2007 (órgãos usuários são da administração federal).

> [!info]- Desempenho
> Troca entre escriturações e documentos fiscais parecidos, mais um item de dispensa da ECD literal marcado Errado. Duas lacunas ficaram em branco ou com "não sei".

## Direito Constitucional (tributário)

> [!note]- O que já treinei
> [[P1 - Direito Constitucional#Dos Princípios Gerais (Sistema Tributário Nacional, arts. 145 a 149-B da CF/1988)]], [[P1 - Direito Constitucional#Limitações do Poder de Tributar (arts. 150 a 152 da CF/1988)]], [[P1 - Direito Constitucional#Dos Impostos dos Estados e Distrito Federal (art. 155 da CF/1988)]], [[P1 - Direito Constitucional#Dos Impostos dos Municípios (art. 156 da CF/1988)]], [[P1 - Direito Constitucional#Da Repartição das Receitas Tributárias (arts. 157 a 162 da CF/1988)]] · **Caderno:** [[ERRO DIREITO CONSTITUCIONAL]] (blocos `12/10` e `08/11`)

> [!todo] Próxima sessão
> Abrir pelo **ISS**: a exclusão da exportação de serviços é da **lei complementar** (art. 156, § 3º, II), não do Senado nem imunidade direta (reincidência de 12/10, errado de novo em 08/11). Depois, o **§ 4º do art. 150** (alíneas **b e c**, não a), a **imunidade recíproca × tarifa** (§ 3º na letra; Tema 1140 no STF) e o **teto de 20%** do IPI-exportações (acerto frágil). Ainda **sem item**: Impostos da União (arts. 153 e 154) e o IBS (arts. 156-A e 156-B).

> [!info]- Desempenho (08/11, /aula, Meta Guruja 13)
> **5 de 6** em 2 lotes da fila (L6 e L7; 1 item anulado por ambiguidade com o Tema 1140). Voltaram certos: capacidade contributiva em imposto real, Senado nas alíquotas máximas do ICMS, isenção heterônoma × tratado, anterioridades (IR e base do IPTU) e art. 152. O erro foi de **contaminação** (o Senado do ICMS passou para o ISS).

## Direito Tributário (CTN: Fiscalização e ISS)

> [!note]- O que já treinei
> [[P2 - Direito Tributário#1. Introdução ao Imposto Predial e Territorial Urbano - IPTU]], [[P2 - Direito Tributário#2. Imposto sobre Serviços - ISS]], [[P2 - Direito Tributário#IPTU, ISS e ITBI: jurisprudência nova]] e [[P2 - Direito Tributário#7. Imposto sobre a Transmissão de Bens Imóveis — ITBI (arts. 35 a 42)]] (25/11, S3; 30/11, /slot S5 P3–P4); [[P2 - Direito Tributário#Fiscalização Tributária (arts. 194 a 200 do CTN)]] (13/10) · **Caderno:** [[ERRO DIREITO TRIBUTÁRIO]] (bloco `13/10`, 5 entradas; 0 em 25/11 e 30/11) · **Aula:** [[Claude - P2 - Direito Tributário#13/10]]

> [!todo] Próxima sessão
> **30/11 (S5):** impostos municipais **8 de 8** (100%, 5 certezas `!`), fechando SV 31 (`107966918:Q16`), Tema 379 (farmácia de manipulação), Súmula 524/STJ, eventos (12.13), IPTU (`107966918:Q14`, Súm. 614 e 626) e ITBI (Temas 1.124, 796 e 1.348). Para a próxima rodada dos municipais: exportação e substituição tributária do ISS, ITBI na alienação fiduciária (garantia não incide; consolidação é novo fato gerador), base de cálculo do art. 38 (LC 227/26) e conferir a Súmula 588 do STF (bancos), que diverge da nota.

> [!info]- Desempenho (30/11, /slot S5 P3–P4; antes: 25/11 S3)
> **30/11 (S5):** **8 de 8** (100%) nos municipais — IPTU 2/2 (`107966918:Q14`, Súm. 614/626), ISS 2/2 (Súm. 524, item 12.13), Jurisprudência 2/2 (Tema 379, SV 31 `107966918:Q16`), ITBI 2/2 (Temas 1.124, 796 e 1.348); certeza 5 de 5, 0 chutes. **Antes (25/11):** 15 de 15 (crédito + municipais).

## Simples Nacional (LC 123/2006)

> [!note]- O que já treinei
> [[P2 - Direito Tributário#Das Disposições Preliminares (arts. 1º e 2º da LC nº 123/2006)]], [[P2 - Direito Tributário#Dos Tributos e Contribuições (arts. 12 a 41 da LC nº 123/2006)]] (retenção de ISS, vedações à opção e crédito de ICMS na compra de optante, §§ 1º a 3º do art. 58) (e, em 07/11, o rol do art. 61, o crédito de 1,36% × 1,44% e o ICMS fora do DAS) e [[P2 - Direito Tributário#Da Inscrição e da Baixa (arts. 4º a 11 da LC nº 123/2006)]] (baixa presumida, responsabilidade solidária e opção em início de atividade) · **Caderno:** [[ERRO DIREITO TRIBUTÁRIO]] (blocos `13/10`, `27/10`, `28/10` e `03/11` e `07/11`) · **Mapas:** 3 mapas de erros do Simples (07/11) no `🎯 Mapeamento de Pontos Cegos` · **Aula:** [[Claude - P2 - Direito Tributário]]

> [!todo] Próxima sessão
> A fila traz de volta o **rol do art. 61** em **09/11** (o emitente não consigna o crédito em 6 casos: **fixo, fora, faixa, imune, caixa, serviço**; foram 3 erros em 07/11, cada vez faltando um item) e o **ICMS fora do DAS** em **11/11**. Ainda sem treino: os **sublimites** de ICMS e ISS (R$ 1,8 mi e R$ 3,6 mi), **Fórum, CGSN e CGSIM**, a **isenção do IR sobre lucros distribuídos**, as **Vedações da LC 123**, a Definição de ME/EPP e o MEI, e da parte 2 de Tributos e Contribuições: regime de caixa, alíquota efetiva, fator "r", Anexos III, IV e V e PGDAS-D.

> [!info]- Desempenho (07/11, /aula S3)
> Parte LC 123 da sessão: **6 de 9** em 4 lotes. O único ponto que falhou foi o **rol do art. 61**: 2 erros e 1 chute certo em redações diferentes, e o 4º lote (2 drills) mostrou que a separação emitente × comprador já funciona. Falta decorar o rol inteiro. O 1,36% × 1,44% (errado em 03/11) veio com certeza e acerto, e o ICMS fora do DAS também. Funcionou: o drill em par gêmeo (regra do emitente × regra do comprador).

## Estatística

**Headings:** [[P1 - Estatística#Probabilidade]], [[P1 - Estatística#Bloco A: Estatística Descritiva]], [[P1 - Estatística#Distribuições Contínuas]], [[P1 - Estatística#Medidas de Dispersão]], [[P1 - Estatística#Testes de Hipóteses]], [[P1 - Estatística#Distribuições Discretas]] e [[P2 - Matemática Financeira#- Juros Simples e Compostos;]] · **Caderno:** [[ERRO ESTATÍSTICA]] (blocos `19/11`, 7 entradas, `12/11`, 7, e `13/10`, 3) · **Aula:** [[Claude - P1 - Estatística#19/11]]

> [!todo] Próxima sessão
> /aula em **Probabilidade da União e do Evento Complementar**, no iniciante e em pares de frases: "nenhum" de independentes = produto dos complementares (reincidência de 13/10 e 19/11) × "não ocorrem ambos" = 1 − P(A∩B) × "nem A nem B" = 1 − P(A∪B). Depois, **análise combinatória** (favoráveis e possíveis contados do mesmo jeito; errou de novo em 19/11), **independentes × excludentes** e **axiomas** (P(A) = 0 não implica vazio). Ainda pendente de 12/11: reconhecimento da distribuição pelo enunciado, Z × t e teste para proporção. Sem treino: Probabilidade Total e Intersecção nesta rodada, cálculo por áreas (sem texto), Bernoulli, variância da hipergeométrica e, em Matemática Financeira, tudo além de Juros Simples.

> [!info]- Desempenho no `/slot S4` de 19/11 (bateria P4, 11 de 18)
> Matemática Financeira 4/4 (juros simples, comparação com composto e duas leves do caderno C01 MFIN). Estatística 7/14: Probabilidade 3/8, Descritiva 3/4, Contínuas 1/2.
> - **Frases parecidas trocadas (5 erros):** excludente × independente, "nenhum" × "não ambos", arranjo × combinação, estatística × parâmetro, P(A) = 0 × evento impossível.
> - **Diferença de normais (1 erro, chute):** subtraiu as variâncias; elas somam.
> - **Calibração:** zero ilusão de saber, zero chute certo.
> - **Funcionou:** condicional, Bayes, frequentista, P(X = a) = 0 na contínua, propriedades da média e da mediana, desvio absoluto médio e todo o cálculo de juros simples.

## Tecnologia da Informação (Segurança da informação)

**Heading:** [[P2 - Tecnologia da Informação#Gestão de Continuidade de Negócio (PCN)]], [[P2 - Tecnologia da Informação#BACKUP]], [[P2 - Tecnologia da Informação#Autenticação: os 3 Fatores e MFA]] · **Caderno:** [[ERRO TECNOLOGIA DA INFORMAÇÃO]] (bloco `04/12`, 6 entradas) · **Aula:** [[Claude - P2 - Tecnologia da Informação]]

> [!todo] Próxima sessão
> **Ação recomendada:** `/aula` nos subplanos do PCN, no par **Recuperação de Desastres × Continuidade Operacional** (3 erros em 04/12: P5, P6 e P7, todos por desconhecimento). Abrir pela pergunta "a crise já passou?": passou e volta ao nível original = Recuperação; caindo agora, ativo principal = Continuidade.
> **Confirmar em outro dia e outro ângulo:** incremental × diferencial (errado no P5 e no P6, certo 3 de 3 no P7); cold × hot site (errado no P5, certo no P6 e no P7); chutes certos de MFA (TOTP × HOTP, FPIR × FNIR, identificação × autenticação) e do PCN (BIA, Administração de Crises, testes, recursos da NBR 15999).
> **Ainda não treinado:** "Certificação digital e assinatura eletrônica" (criptografia simétrica, assimétrica e híbrida), pendente desde 14/10; malware quase sem regra na nota.

> [!info]- Desempenho no `/slot S5` de 04/12 (4 lotes: 22 de 28)
> Lotes (só TI): P4 6/6 (MFA), P5 10/13 (PCN e backup), P6 1/3 (retornos), P7 5/6 (retreino dos erros).
> - **Par trocado (6 erros):** Recuperação × Continuidade Operacional (3), incremental × diferencial (2), cold × hot site (1). Sabe os nomes e cola a definição no vizinho; o erro volta quando a definição vem disfarçada de caso.
> - **Funcionou:** MFA inteiro (3 fatores, senha + PIN, autorização, biometria), testes e exceções do PCN, backup contra ransomware; retreino em ângulo novo recuperou incremental × diferencial e cold × hot.
> - Antes (13 e 14/10, `/aula`): 8 de 9 em 3 lotes.

## Direito Constitucional (Direitos Políticos e Jurisprudência)

> [!note]- O que já treinei
> [[P1 - Direito Constitucional#Inelegibilidades (Direitos Políticos)]], [[P1 - Direito Constitucional#Jurisprudência: remédios constitucionais]] e [[P1 - Direito Constitucional#Jurisprudência: direitos e garantias fundamentais]] (24/10) · **Caderno:** [[ERRO DIREITO CONSTITUCIONAL#💭 Dúvidas respondidas]] (bloco `24/10`, 4 entradas)

> [!todo] Próxima sessão
> Abrir pela fila de **25/10**: ressalva da reeleição (parente que já é titular e disputa a reeleição), quem e onde da inelegibilidade reflexa (2º grau, território do titular), ADI 5.668 e SV 21. Em 26/10 voltam SV 18, sucessão × substituição do Vice, Tema 1.229, reclamação contra decisão que viola súmula vinculante e SV 40. Depois, lote do **art. 5º** (extradição do naturalizado, tráfico antes ou depois da naturalização) e dos fundamentos do art. 1º (SO CI DI VA PLU). Ainda sem treino: unicidade sindical (art. 8º, II), mutação constitucional e a desincompatibilização do § 6º. Trazer o **Tema 624** para a nota com `/triar-inbox`.

> [!info]- Desempenho (24/10, /aula)
> **12 de 16** (75%) em 5 lotes, estilo FCC. Padrão dos 4 erros: acertar a ideia geral e errar o **detalhe fino** (grau 3º no lugar do 2º, efeito do divórcio na SV 18, ressalva da reeleição, metade da tese do Tema 624). Os pontos de inelegibilidade melhoraram ao longo do dia (lote 3 fechou 4 de 4). A SV 56 ficou **dominada** (volta em 31/10). Hábito que funcionou: ler a lista inteira da tese antes de marcar.

## Contabilidade de Custos (Definições e Custeio por Absorção)

> [!note]- O que já treinei
> [[P2 - Contabilidade Avançada e de Custos#Definições — diferença entre gastos, despesas, custos e perdas]] (24/10 e 21/11, partes 1 a 3), [[P2 - Contabilidade Avançada e de Custos#Custeio por Absorção: Caso Geral sem Departamentalização]] (24/10 e 21/11, com capacidade normal), [[P2 - Contabilidade Avançada e de Custos#Margem de Contribuição]], [[P2 - Contabilidade Avançada e de Custos#Custo Padrão]] e [[P2 - Contabilidade Avançada e de Custos#Custeio Baseado em Atividades (ABC)]] (21/11, /slot S2), [[P2 - Contabilidade Avançada e de Custos#Ponto de Equilíbrio]] (28/11, /aula, depois do /absorver-pdf), [[P2 - Contabilidade Avançada e de Custos#Departamentalização]], [[P2 - Contabilidade Avançada e de Custos#Custeio Direto/Variável — comparação com Absorção, RKW e ABC]], [[P2 - Contabilidade Avançada e de Custos#Equivalente de Produção. Custo por Ordem e por Processo.]] e [[P2 - Contabilidade Avançada e de Custos#3. Classificação dos Custos]] (28/11, /slot S2) · **Caderno:** [[ERRO CONTABILIDADE AVANÇADA#28/11]] (3 entradas de 28/11), [[ERRO CONTABILIDADE AVANÇADA#21/11]] (3 entradas de 21/11) e [[ERRO CONTABILIDADE AVANÇADA#24/10]]

> [!todo] Próxima sessão
> Aquecer pelos 3 erros de 28/11: **custo primário × secundário** (primário nasce no setor; secundário vem transferido, não é direto × indireto), **custo do hh** (custo total do departamento ÷ hh do **próprio** departamento, não da fábrica) e a **ordem da absorção** (separar custos e despesas → diretos → indiretos). Depois, **Ponto de Equilíbrio direto no avançado**: casos que cruzam MCu com despesa variável sobre o preço e custo de oportunidade, a ordem PEE ≥ PEC ≥ PEF num caso numérico e o GAO perto do PE. Ainda sem treino: **lucro desejado e margem de segurança** (só no caderno C03, não estão na nota), **Alavancagem Operacional (GAO)**, **Subprodutos, Sucatas e Coprodutos** e **CPP, CPA e CPV**; gasto × desembolso (reincidente de 24/10) segue pendente.

> [!info]- Desempenho (28/11, /slot S2 e /aula)
> **/slot S2: 17 de 20** em 1 bateria (questões 1–10: 8 de 10, com o item 3 corrigido; questões 11–20: 9 de 10): Custeio Variável 5 de 5, Departamentalização 3 de 5, Classificação 3 de 3, Absorção 2 de 3, Equivalente 2 de 2, Margem 2 de 2. Erros: **primário × secundário** trocado por direto × indireto, **custo do hh** dividido pelo total de hh da fábrica e **etapas da absorção** invertidas (chute). Nenhuma ilusão de saber (a certeza errada no item 3 foi digitação, corrigida no log); 2 chutes certos. **/aula Ponto de Equilíbrio: 6 de 6** (lote 1 iniciante, lote 2 intermediário), pré-teste certo. Funcionou: tirar imposto e comissão da MCu e mexer só no numerador do PEE e do PEF.

## CASP (Provisões, passivos e ativos contingentes: NBC TSP 03 R1)

> [!note]- O que já treinei
> [[P2 - CASP#Passivo contingente × Ativo contingente]], [[P2 - CASP#Mensuração da provisão (itens 44 a 60)]], [[P2 - CASP#Reembolso, mudança e uso]], [[P2 - CASP#Reconhecimento da provisão (itens 22 a 34)]] e [[P2 - CASP#Perda futura e contrato oneroso]] (24/10) · **Caderno:** [[ERRO CASP#24/10]] (1 entrada)

> [!todo] Próxima sessão
> Abrir pela fila de **25/10**: contrato oneroso e alcance (contrato a executar só entra se for oneroso; impairment dos ativos antes da provisão; custo inevitável é o **menor** entre cumprir e a penalidade), com outra redação e atenção ao "a menos que". Em **26/10** voltam os 8 conceitos acertados, em ângulos novos (só a provisão é reconhecida, ativo contingente provável só divulga, obrigação solidária, melhor estimativa, valor esperado, reembolso, valor esperado com números, caso sem estimativa confiável). Ainda sem treino: obrigação presente duvidosa e evento passado (itens 23 a 30), valor presente e eventos futuros (53 a 60), perda operacional futura, reestruturação, divulgação e a árvore de decisão. Não passe a outro heading do CASP antes de confirmar os reincidentes de 25/09 em outro ângulo.

> [!info]- Desempenho (24/10, /aula)
> **8 de 9** (89%) em 3 lotes, estilo FCC. Os três reincidentes do caderno de 25/09 (só a provisão é reconhecida, ativo contingente provável só divulga, melhor estimativa) saíram certos, mas ainda não dominados (1 acerto cada). O único erro foi de **alcance**: cortar a ressalva "a menos que sejam onerosos" e achar que o contrato a executar entra na norma; é o mesmo padrão dos "exceto" e "salvo". Funcionou: seguir a ordem das três perguntas da árvore (obrigação presente, saída provável, estimativa confiável). A R1 só vale a partir de 1º/1/2027: confira a tabela de vigência do CASP antes de usar o texto de 2016.

## Direito Empresarial

> [!note]- O que já treinei
> [[P1 - Direito Empresarial#Sociedade em conta de participação]], [[P1 - Direito Empresarial#Sociedade em comum]], [[P1 - Direito Empresarial#Sociedade: disposições gerais e personalidade jurídica]], [[P1 - Direito Empresarial#Prepostos e gerente]] e [[P1 - Direito Empresarial#Escrituração: obrigatoriedade, livros e fichas]] (28/10); [[P1 - Direito Empresarial#Disposições comuns: o que suspende e o que não se exige]], [[P1 - Direito Empresarial#Âmbito e competência]] e [[P1 - Direito Empresarial#Recuperação judicial: quem pede, o que se sujeita e meios]] (17/11, /aula depois do /slot S4) · **Caderno:** [[ERRO DIREITO EMPRESARIAL]] (blocos `27/10`, `28/10`, `10/11` e `17/11`) · **Aula:** [[Claude - P1 - Direito Empresarial]]

> [!todo] Próxima sessão
> Abrir por **[[P1 - Direito Empresarial#Ineficácia e ação revocatória]]** (errou na P2 de 17/11: exigiu fraude no art. 129, que é objetivo; a revocatória do art. 130 é que pede conluio e prejuízo), nível iniciante. Depois, a fila de **18/11 e 19/11** no art. 6º (quantia ilíquida prossegue; o "inclusive" do sócio solidário, errado 3x antes de acertar no par gêmeo) e em Âmbito (estatais fora; principal estabelecimento). Erros do slot de 17/11 ainda sem /aula: **ordem de pagamento** (extraconcursais antes do art. 83), **juízo universal** (ressalvas trabalhista, fiscal e falido autor), **desistência da RJ** (só com AGC), **restituição** (15 dias, se não alienada), **inabilitação do falido**, **recuperação extrajudicial**. Ainda sem item na Lei 11.101: Credores (AGC), Arrecadação, Crimes falimentares; fora dela, registro e nome empresarial, limitada e S.A.

> [!info]- Desempenho (17/11, /slot S4 + /aula)
> **/slot S4:** P1 12/18 e P2 6/15 (18/33). Sociedades 10/11; Lei 11.101 8/21, quase tudo desconhecimento (primeiro contato) e 7 de 10 chutes errados na P2. **/aula:** **9 de 10** em 3 lotes: 2/3 (art. 6º), 4/4 (art. 6º e Âmbito) e 3/3 intermediário (juízo competente, requisitos da RJ 2/5 anos, créditos e meios). Padrão do dia: trocar **quem decide** (AJ × AGC, juiz × Fazenda) e o **verbo ou a exceção** do art. 6º (interrompe × suspende; salvo × inclusive). Funcionou: o par gêmeo Certo/Errado fixou o sócio solidário; sócio de serviço e parcelamento fiscal voltaram certos. Sem ilusões de saber.

## Macroeconomia

> [!note]- O que já treinei
> 17/12 (/aula e /slot S4): [[P1 - Macro Economia#- Balanço de Pagamentos;]] e [[P1 - Macro Economia#- Curva de Phillips.]]; antes: [[P1 - Macro Economia#Conceitos e Identidades Macroeconômicos]], [[P1 - Macro Economia#Medidas do produto (PIB, PNB, PIL e PNLcf)]], [[P1 - Macro Economia#PRODUTO NOMINAL x PRODUTO REAL (DEFLATOR DO PIB)]] e [[P1 - Macro Economia#- Balanço de Pagamentos;]] (29/10); IS-LM ([[P1 - Macro Economia#Os 4 casos extremos]], [[P1 - Macro Economia#Eficácia das políticas monetária e fiscal pela inclinação das curvas]], [[P1 - Macro Economia#Curva LM: demanda por moeda, inclinação e deslocamentos]]), [[P1 - Macro Economia#- Oferta e Demanda Agregada.]] e [[P1 - Macro Economia#- Curva de Phillips.]] (11/11, /caderno C02 MACRO e /aula) · **Caderno:** [[ERRO MACRO]] (blocos `29/10` e `11/11`) · **Aula:** [[Claude - P1 - Macro Economia]]

> [!todo] Próxima sessão
> Fazer 3 questões A a E de **Balanço de Pagamentos** ([[P1 - Macro Economia#- Balanço de Pagamentos;]]), sem explicação antes: somar as **quatro** contas das transações correntes (faltou a renda secundária), variação das reservas pelo **sinal da soma** e classificação (conta capital × financeira × renda primária). Um conceito por questão, sempre com `!` ou `?`. Depois, Curva de Phillips ([[P1 - Macro Economia#- Curva de Phillips.]]): andar na curva × deslocar a curva, e o longo prazo vertical. Ainda sem treino no Balanço de Pagamentos: residentes × não residentes. Pendentes de antes: inclinação da DA e a sua dedução pelo IS-LM; Modelo Keynesiano (multiplicador e função consumo), Sistema Monetário e Regimes Cambiais.

> [!info]- Desempenho (17/12, /aula Balanço de Pagamentos)
> **16 de 26** em 6 lotes: L1 1/3, L2 1/3, L3 1/3, L4 5/8 (relâmpago), L5 6/6 (relâmpago), L6 2/3 (intermediário). Antes, no /slot S4, 1 de 4 em Macro. Padrão do erro: **compra de ativo tratada como renda** (ação, patente, mina), conta capital × financeira trocadas, e sinal das reservas invertido (2 vezes, depois certo). Funcionou: a pergunta "alguém é remunerado por trabalho ou capital?" e o treino relâmpago de classificação. Sem ilusões de saber; 21 das 26 respostas vieram sem marca de confiança.

## Direito Financeiro (Atividade financeira e peças do orçamento: PPA, LDO, LOA)

> [!note]- O que já treinei
> [[P1 - Direito Financeiro#A Atividade Financeira do Estado]], [[P1 - Direito Financeiro#LOA - Lei Orçamentária Anual (CF/1988 e Lei nº 4.320/1964)]] e [[P1 - Direito Financeiro#PPA - Plano Plurianual (CF/1988 e Lei nº 4.320/1964)]] (01/11) · **Caderno:** [[ERRO DIREITO FINANCEIRO#01/11]] (3 entradas)

> [!todo] Próxima sessão
> Abrir pela fila de **02/11**: Ciência das Finanças × Direito Financeiro, com um lote só de **"assinale a incorreta"** (testar cada alternativa como verdadeira ou falsa e ler até a E antes de marcar). Em **03/11** voltam o demonstrativo regionalizado (acompanha o projeto da LOA, não o PPA nem a LDO) e o PPA regionalizado, em ângulos novos. Ainda não treinado: Operação Especial × Projeto × Atividade e os princípios orçamentários (discriminação, orçamento bruto).

> [!info]- Desempenho (01/11, /revisao e /aula)
> **4 de 7** (57%) em 2 lotes, estilo FCC (rodada 2 da `/revisao`: 2 de 4; lote da `/aula`: 2 de 3). Padrões: associação automática ("regionalizado" = plano), termo trocado entre peças vizinhas (LDO no lugar do projeto da LOA) e leitura incompleta em item de "incorreta" (marquei uma alternativa verdadeira). Ciência × Direito: 3 erros em 26/10 e 01/11, ainda não dominado.

## CASP (Variação patrimonial e estoque: enfoque orçamentário × patrimonial)

> [!note]- O que já treinei
> [[P2 - CASP#- Variação patrimonial]] e [[P2 - CASP#Exemplo — enfoque orçamentário × patrimonial]] (01/11) · **Caderno:** [[ERRO CASP#01/11]] (2 entradas)

> [!todo] Próxima sessão
> Abrir pela fila de **03/11**: o 13º como VPD quantitativa, material (Estoques) × serviço pago adiantado (VPD paga antecipadamente) e a VPD só no consumo, em ângulos novos. Antes de marcar, a pergunta-teste: **o patrimônio líquido mudou?** (o caixa não decide). Ainda não treinado: reversão de provisão e lançamento de tributos (VPA), baixa de estoque por distribuição gratuita e o empenho como fato só orçamentário.

> [!info]- Desempenho (01/11, /revisao e /aula)
> **3 de 5** (60%) em 2 lotes, estilo FCC (rodada 2 da `/revisao`: 0 de 2; lote da `/aula`: 3 de 3). Os dois erros foram o mesmo critério trocado ("sem caixa = permutativo"); depois da explicação o lote saiu 3 de 3, mas nenhum conceito está dominado ainda (1 acerto cada).

## Direito Constitucional (Organização do Estado e Administração Pública)

> [!note]- O que já treinei
> [[P1 - Direito Constitucional#- Intervenção Federal e Estadual (arts. 34 a 36 da CF/1988);]] (14/12, /slot S4 P4, 4 de 6) · [[P1 - Direito Constitucional#Da Organização Político-Administrativa (arts. 18 e 19 da CF/1988)]], [[P1 - Direito Constitucional#União: Bens e Competências Exclusivas, Privativas, Comuns e Concorrentes (arts. 20 a 24 da CF/1988)]], [[P1 - Direito Constitucional#Estados Federados - Organização, Competências, Bens (arts. 25 a 28 da CF/1988)]], [[P1 - Direito Constitucional#Municípios - Organização e Competências (arts. 29 a 31 da CF/1988)]] e [[P1 - Direito Constitucional#- Intervenção Federal e Estadual (arts. 34 a 36 da CF/1988);]] (01/11, `/absorver-caderno`, lotes T1 a T7) · **Caderno:** [[ERRO DIREITO CONSTITUCIONAL#01/11]] (7 entradas)

> [!todo] Próxima sessão
> **14/12 (/slot S4 P4):** `/aula` curta em **intervenção**: quadro de *quem intervém em quem* (União → Estado/DF e Município de Território; Estado → seus Municípios; a União nunca pula o Estado) e *quem provoca* (lei federal descumprida: só o PGR, representação ao STF; o Congresso não provoca nem aprecia). Os dois erros foram chute trocando o ator (TCE-PA 2024 e Município de Estado).
>
> Abrir por **02/11** com o endereço dos artigos de competência: o Município suplementa pelo **art. 30, II** (não pelo art. 24, caput) e a competência **plena** do Estado é o **art. 24, § 3º** (não o parágrafo único do art. 22). Depois, a dívida fundada (**dois** anos consecutivos) e a lei orgânica (**mínimo** de dez dias e a ordem: 1º turno, interstício, 2º turno, promulgação). Em **05/11** confirmar os chutes certos com outro ângulo: Prefeito julgado pelo TJ, art. 23 como "fazer", intervenção federal para garantir os Poderes e região metropolitana. Ainda sem treino: art. 43, DF (art. 32), ADCT 69 e art. 198.

> [!info]- Desempenho (14/12, /slot S4 P4)
> **4 de 6**: sequência do art. 35, IV, decisão judicial × mínimo em saúde, mínimo em ensino (PC-SC 2024) e União × Estado no mínimo de saúde (Senado 2022) certos; errou a representação por lei federal (`A?`) e a União intervindo em Município de Estado (`A?`).

> [!info]- Desempenho (01/11, /absorver-caderno)
> **28 de 34** (82%) em 7 lotes, estilo FCC. Os 6 erros foram de **detalhe trocado** (dois anos × três, mínimo × exato, metade certa colada a metade trocada) ou de **endereço de artigo** (art. 30, II e art. 24, § 3º); 3 deles com certeza (ilusão de saber). Todos os chutes acertaram (5 de 5), mas são acertos frágeis. Grifos vermelhos na nota (linhas 1250 a 1683).

## Direito Penal (Prescrição da pretensão punitiva: arts. 109 a 119 do CP)

> [!note]- O que já treinei
> [[P1 - Penal#Prescrição da Pretensão Punitiva (arts. 109 a 119 do CP)]] (04/11) · **Caderno:** [[ERRO DIREITO PENAL]] (bloco `04/11`) · **Aula:** [[Claude - P1 - Direito Penal]]

> [!todo] Próxima sessão
> **Recomendado pela /revisao de 23/11:** `/aula` neste heading, que segue como ilusão de saber na fila (+1/3 do reincidente). A revisão não conseguiu montar item porque a regra (art. 110, *caput*) não está escrita na nota: a aula precisa primeiro do texto oficial. Abrir pela fila de **05/11**: trânsito para a acusação, pena aplicada com termo inicial **nunca anterior à denúncia ou queixa** (o último resultado foi erro). Em **06/11**, o **+1/3 do reincidente incide sobre o prazo da tabela**, não sobre a pena, e a fuga do condenado ou revogação do livramento (prescrição pelo tempo que resta da pena). Em **08/11**, pena máxima antes do trânsito, pena aplicada nos degraus e a fronteira do "até 12". Depois, ainda sem treino: causas suspensivas e interruptivas, redução etária pela metade e prescrição executória. Pendência na nota: o art. 110, *caput* e os arts. 111 a 114, 116, 118 e 119 não estão em `P1 - Penal`.

> [!info]- Desempenho (04/11, /aula e /revisao)
> **11 de 19** (58%): prescrição na `/aula` 10 de 17 em 4 lotes (3/5, 1/4, 2/4 e 4/4), mais 1 de 2 na `/revisao`. Padrão do erro: tratar a **pena como se fosse o prazo** (a pena só escolhe a faixa da tabela), **fase trocada** (pena aplicada antes do trânsito), **fronteira do "até"** (12 exatos prescrevem em 16) e o **+1/3 somado à pena**; 4 dos 8 erros foram com certeza (ilusão de saber). Funcionou: o drill de faixa → prazo, que deixou o lote 4 em 4 de 4, com as duas mecânicas que falharam voltando certas. Nenhum conceito está dominado ainda (precisa de duas certas em lotes diferentes). Grifos vermelhos na nota (linhas 1293 a 1341).

## Direito Constitucional (Bloco D: Controle de Constitucionalidade)

> [!note]- O que já treinei
> [[P1 - Direito Constitucional#Controle Concentrado — ADI e ADC (art. 102, I, "a", e art. 103 da CF/1988)]] (14/12, /slot S4 P4, 4 de 5) · [[P1 - Direito Constitucional#Classificações Gerais (momento, órgão, via e sistema)]], [[P1 - Direito Constitucional#Controle Difuso e a Reserva de Plenário (art. 97 da CF/1988)]], [[P1 - Direito Constitucional#Controle Concentrado — ADI e ADC (art. 102, I, "a", e art. 103 da CF/1988)]], [[P1 - Direito Constitucional#ADPF — Argüição de Descumprimento de Preceito Fundamental (Lei nº 9.882/1999)]], [[P1 - Direito Constitucional#Efeitos das Decisões e Modulação Temporal]], [[P1 - Direito Constitucional#Controle de Constitucionalidade Estadual (art. 125, § 2º, da CF/1988)]], [[P1 - Direito Constitucional#Dos Precatórios (art. 100 da CF/1988)]], [[P1 - Direito Constitucional#Jurisprudência: remédios constitucionais]] · **Caderno:** [[ERRO DIREITO CONSTITUCIONAL]] (blocos `08/11` e `07/12`)

> [!todo] Próxima sessão
> **14/12 (/slot S4 P4):** objeto da ADC recuperado (2 certas, inclusive SEFAZ-ES 2021). Erros novos: o **requisito da controvérsia judicial relevante** (uma sentença isolada não basta; TJ-AL 2017, `987344523:Q29`) e a **pertinência temática** do legitimado especial (Mesa de Assembleia pode atacar lei federal; o filtro é a pertinência, não a esfera da lei). `/aula` curta: legitimados universais × especiais e os dois filtros próprios da ADC.
>
> 07/12 (/slot S4, P1 e P2): /aula curta em [[P1 - Direito Constitucional#Controle Concentrado — ADI e ADC (art. 102, I, "a", e art. 103 da CF/1988)]], separando as ações pelo objeto e pelo legitimado: a ADC só alcança lei federal (errada 2x na P1, recuperada na P2); o Procurador-Geral de Justiça não está no art. 103 (errado na P2); lei municipal vai por ADPF ou por representação no TJ. Depois, o sequestro de precatório (Presidente do Tribunal, a requerimento do credor, só por preterição ou falta de verba). Acertos frágeis com `?` para confirmar: Súm. 430 (reincidente), reserva de plenário dispensada, súmula vinculante 2/3, pertinência temática. Sem questão ainda: regime especial do ADCT (arts. 101 a 105).

> [!info]- Desempenho (14/12, /slot S4 P4)
> **4 de 5**: ADI × ADC, objeto estadual da ADC e ADO certos (2 com `!`); errou a controvérsia judicial relevante e a pertinência temática (`B?`).

> [!info]- Desempenho (07/12, /slot S4)
> **24 de 30** (P1 11/15, P2 13/15), com 10 questões reais (FGV SEFAZ-AM, FCC e IBAM). Erros: objeto da ADC (2), Súm. 430 (4º erro, agora "suspende"), Súm. 266 com a 629 por trás, sequestro de precatório e legitimidade do PGJ. Os três erros da P1 voltaram em outro ângulo na P2 e saíram certos. Nenhuma ilusão de saber; 22 dos 30 itens ficaram sem marca de confiança.

## CASP (Balanço Orçamentário)

> [!note]- O que já treinei
> [[P2 - CASP#- Balanço Orçamentário]] (08/11 e 09/11, /revisao) · **Caderno:** [[ERRO CASP]] (blocos `08/11` e `09/11`) · **Aula:** [[Claude - P2 - CASP]]

> [!todo] Próxima sessão
> **17/11 (S1):** restos a pagar não processados errou de novo (descontou os **liquidados**; o saldo é inscritos − pagos − cancelados). Reincidente: abrir por ele, num caso numérico. Depois, confirmar com outro ângulo que a despesa **executada é a empenhada** (nem a liquidada nem a paga) e as exclusões das colunas: Liquidadas sem a liquidação de restos a pagar não processados; Pagas sem o pagamento de restos a pagar. Os dois últimos acertos foram um chute e uma certeza.

> [!info]- Desempenho (09/11, /revisao)
> **4 de 6** (67%). Os 2 erros foram o mesmo, com roupas diferentes: "executada" lida como **paga** (S1-2) e como **liquidada** (F2, combinado com DMPL). Funcionou: caso numérico (800 empenhado = executado, com chute), a coluna Liquidadas com RP não processados (chute) e a incorreta "executada é a paga" (certeza).

## Direito Tributário (Jurisprudência: multa isolada e Súmulas 436 e 653)

> [!note]- O que já treinei
> [[P2 - Direito Tributário#Jurisprudência em Matéria Tributária]] e [[P2 - Direito Tributário#Lançamento]] (06/11 a 09/11) · **Caderno:** [[ERRO DIREITO TRIBUTÁRIO]] (blocos `06/11` a `09/11`) · **Aula:** [[Claude - P2 - Direito Tributário]]

> [!todo] Próxima sessão
> Multa isolada: **coluna antes do número** (o caso tem agravantes?). Com tributo vinculado, 60% (100% com agravantes); só com valor da operação, 20% (30% com agravantes). Acertou as duas linhas na F4 com certeza, depois de 2 ilusões de saber no dia: confirmar em outro dia e ângulo. Súmula 653 (parcelamento, ainda que indeferido, interrompe a prescrição) e Súmula 436 saíram certas com certeza.

> [!info]- Desempenho (09/11, /revisao)
> **3 de 5** (60%). Os 2 erros foram ilusão de saber, ambos o teto **com agravantes** num caso **sem** (100% no lugar de 60%; 30% no lugar de 20%). Funcionou: o combinado declaração e confissão (Súmula 436, Súmula 653 e Lei 6.537) e o caso com dois autos na F4.

## Direito Tributário (CTN: obrigação, responsabilidade e legislação tributária)

> [!note]- O que já treinei
> [[P2 - Direito Tributário#Fato Gerador (arts. 114 a 118 do CTN)]] (art. 113), [[P2 - Direito Tributário#Responsabilidade Tributária]] (arts. 131, 134, 135 e 138), [[P2 - Direito Tributário#Sujeito Ativo]] (art. 120), [[P2 - Direito Tributário#Sujeito Passivo]] (arts. 121 e 123), [[P2 - Direito Tributário#Lançamento]] (Súmula 360), [[P2 - Direito Tributário#VIGÊNCIA DA LEGISLAÇÃO TRIBUTÁRIA(arts. 101 a 106 do CTN);]], [[P2 - Direito Tributário#Interpretação e Integração da Legislação Tributária (arts. 107 a 112 do CTN);]], [[P2 - Direito Tributário#Competência na CF/88: quem institui o quê (arts. 24, 145 a 156-A)]] e [[P2 - Direito Tributário#Competência × capacidade tributária ativa (arts. 6º a 8º)]] · **Caderno:** [[ERRO DIREITO TRIBUTÁRIO]] (bloco `11/11`, 3 entradas) · **Pontos:** [[Questoes/Pontos/2026-11-11 C09 DTRIB (Ninja - FCC) - Guruja|C09 DTRIB, 17 pontos]] · **Aula:** [[Claude - P2 - Direito Tributário#11/11]]

> [!todo] Próxima sessão
> **Art. 134, o caput:** foi o único ponto que falhou, 2 erros no mesmo dia, até acertar no caso da fundação solvente. Confirmar em outro ângulo, partindo da condição: se o Fisco ainda pode cobrar o contribuinte, o terceiro não entra — "sentença de insolvência" e "desde que seja herdeiro" são acrescentos da banca. O resto do caderno está firme (art. 113, arts. 121/123, 131 × 135, art. 138 e Súmula 360). **O que falta no cofre:** o **art. 101** (vigência e LINDB) e a **Lei 9.430/96** (IRRF e retenção na fonte) — Q4 e Q18 ficaram `sem lastro no cofre` e vão pelo `/triar-inbox`; no art. 146, III, "b" a nota só escreve "prescrição e decadência" (falta o "lançamento") e o **Tema 61 do STJ** (parcelamento) não está na nota.

> [!info]- Desempenho (11/11, /caderno C09 DTRIB)
> **16 de 19 itens** (84%) em 5 lotes: CD6 4/4, CD7 3/5, CD8 2/3, CD9 3/3, CD10 4/4. Cobertura do caderno: **16 de 18** questões. Os 3 erros foram o **art. 134** (2, no mesmo dia: primeiro a condição trocada por "sentença de insolvência", depois o caput descartado diante do rol) e o **art. 121/123** (locatário tomado por contribuinte do IPTU). Nenhuma ilusão de saber e nenhum chute. Funcionou: isolar o caput do rol no art. 134 e separar art. 111 (literal) × art. 112 (favorável ao acusado) × art. 106 (retroatividade).


## Direito Tributário (Decadência e prescrição: arts. 173 e 174)

> [!note]- O que já treinei
> [[P2 - Direito Tributário#Decadência e prescrição (arts. 173 e 174)]] (11/11, /aula, lotes A1 e A2) · **Caderno:** [[ERRO DIREITO TRIBUTÁRIO]] (bloco `11/11`) · **Aula:** [[Claude - P2 - Direito Tributário#11/11]]

> [!todo] Próxima sessão
> Abrir pelo 🎯certeza do **vício formal**, em redação nova e um nível abaixo (intermediário): o novo prazo conta da **decisão definitiva**, não do 1º dia do exercício seguinte. Emendar a **medida preparatória** (art. 173, parágrafo único: antecipa a contagem, não interrompe) em outro ângulo, para tirar o chute. Depois, **SV 8** (quem pode dispor de prescrição e decadência) e o vizinho `1.3 Inscrição em Dívida Ativa e Suspensão da Prescrição`, que segue com zero itens no log. Firme: interrupção só da prescrição, termo inicial sem pagamento antecipado e termo final em 31/12.

> [!info]- Desempenho (11/11, /aula)
> **5 de 6** (83%) em 2 lotes: A1 3/3, A2 2/3. O único erro foi o termo inicial do art. 173, II (vício formal) trocado pelo do inciso I, marcado com certeza — ilusão de saber. 1 acerto frágil (medida preparatória, de chute). Dominou o termo inicial sem pagamento antecipado (5 erros no histórico) e o termo final em 31/12 do quinto ano.

## Ilusões de saber (revisão transversal)

> [!note]- O que já treinei
> [[P2 - Contabilidade Avançada e de Custos#Livros contábeis]], [[P1 - Direito Constitucional#Municípios - Organização e Competências (arts. 29 a 31 da CF/1988)]], [[P1 - Direito Constitucional#- Intervenção Federal e Estadual (arts. 34 a 36 da CF/1988);]], [[P1 - Penal#Prescrição da Pretensão Punitiva (arts. 109 a 119 do CP)]], [[P2 - Direito Tributário#Dos Tributos e Contribuições (arts. 12 a 41 da LC nº 123/2006)]], [[P1 - Macro Economia#- Balanço de Pagamentos;]], [[P2 - Legislação Tributária Estadual (RS)#- Lei 8.821/89 e Decreto 33.156/89]], [[P2 - Legislação Tributária Estadual (RS)#- Lei Complementar nº 87/96]], [[P2 - Legislação Tributária Estadual (RS)#- Lei 6.537/73: início do procedimento, lançamento, intimações e nulidades]], [[P2 - Legislação Tributária Estadual (RS)#- Lei 6.537/73: processo contencioso, recursos e definitividade]] e [[P2 - Reforma Tributária#Fiscalização: omissão de receita e presunções (art. 335)]] (13/11, lotes 2 a 6) · **Cadernos:** [[ERRO DIREITO CONSTITUCIONAL]], [[ERRO P2 - Legislação Tributária Estadual (RS)]] e [[ERRO REFORMA TRIBUTÁRIA]] (blocos `13/11`) · **Lista:** `python3 PY/aula-fila.py --calibracao`

> [!todo] Próxima sessão
> **03/12 (/revisao):** três ilusões de saber da fila saíram certas, sem marca de certeza: prescrição do reincidente (+1/3 sobre o prazo da tabela), BP (exportação a crédito, aumento de reservas a débito) e prazos do ressarcimento (30/15/180). Ainda não estão dominados: confirmar cada um em outro ângulo e outro dia (`python3 PY/aula-fila.py --calibracao`). **Pendências de 13/11:** prazo da **impugnação** (**30 dias** da notificação) × **recurso voluntário** (**15 dias** da intimação, efeito suspensivo, só prova documental), em drill de par gêmeo; **BP** (aumento de reservas vai a **débito**) e **intervenção estadual** (TJ provê representação: decreto só suspende o ato, sem Assembleia), os dois acertados no chute, em ângulo novo. Em **17/11**, confirmar em outro ângulo: Município suplementa no que couber, transporte no **início** da prestação, IPVA lançado (novo no registro, usado em 1º/1) e omissão de receita (terceiros **superiores**; ativo oculto entra). **Ainda sem revisita nesta rodada:** multa isolada (60% e 20% do valor da operação), ITCD diretor com excesso de poderes (volta 14/11), Súmula 653, contas próprias do empréstimo contratado e não liberado.

> [!info]- Desempenho (13/11, /aula das ilusões de saber)
> **11 de 15** (73%) em 5 lotes: L2 2/3, L3 3/3, L4 2/3, L5 2/3, L6 2/3. Certeza 8 de 8; nenhuma ilusão de saber nova. Os 4 erros, todos reincidências sem marca: exceção no lugar da regra (ato final do transporte), leitura de rol (Município fora do art. 24; ativo oculto) e número trocado (impugnação 20 em vez de 30). Funcionou: voltar o erro no lote seguinte, um nível abaixo; os três primeiros saíram certos. Dominados: Diário × Razão, usufruto com acrescer, prescrição do reincidente e antes do trânsito, crédito do não optante.

## Direito Tributário (Impostos na CF e no CTN: ICMS)

> [!note]- O que já treinei
> [[P2 - Direito Tributário#8. ICMS — energia, telecomunicações e combustíveis; serviços (arts. 68 a 70, 74 a 76)]] (13/11, /slot S3, lotes P5 e P6; 18/11, /slot S3, lotes P3 e P4) e [[P2 - Direito Tributário#10. ITCMD e IPVA (art. 155, I e III, CF)]] (18/11, lotes P3 e P4, primeira vez) · **Caderno:** [[ERRO DIREITO TRIBUTÁRIO]] (sem entrada nova)

> [!todo] Próxima sessão
> **18/11 (S3):** os impostos estaduais saíram 10 de 10. O art. 18-A (o chute de 13/11) voltou certo, com certeza. ITCMD e IPVA foram treinados pela primeira vez, todos no iniciante: subir para o **intermediário** (Tema 708 em caso de locadora, alíquota máxima do Senado × lei complementar no exterior, e a anterioridade da base de cálculo do IPVA combinada com outras exceções da noventena). Depois, os **Impostos Municipais** do mesmo contêiner, lidos e nunca testados em caderno, e o `### 7. ITBI` (dom 2). O contêiner ainda não tem ponto de caderno: os itens saem só da nota.

> [!info]- Desempenho (18/11, /slot S3)
> **10 de 10** (100%): P3 8/8 (ICMS 3/3, ITCMD e IPVA 5/5) e P4 2/2 (ITCMD no exterior, imposto de guerra). Certeza 4 de 4. Nenhuma ilusão de saber e nenhum chute. Antes, em 13/11: 6 de 6.

## Reforma Tributária (EC 132/2023: IBS, art. 156-A)

> [!note]- O que já treinei
> [[P2 - Reforma Tributária#Art. 156-A: princípios e características do IBS]], [[P2 - Reforma Tributária#Art. 156-A, § 5º: reservas de lei complementar]], [[P2 - Reforma Tributária#Art. 156-A, § 6º: regimes específicos de tributação]], [[P2 - Reforma Tributária#Art. 156-A, §§ 7º a 13: isenção, imunidade, alíquotas de referência e cashback]], [[P2 - Reforma Tributária#Art. 156-B: Comitê Gestor do IBS]] e [[P2 - Reforma Tributária#ADCT: transição do IBS e da CBS e extinção do ICMS e do ISS (arts. 124 a 129)]] (30/11, /slot S5 P3–P4); [[P2 - Reforma Tributária#Fundeb e IBS (CF art. 212-A, II)]] e bloco 5 da LC 214 (25/11) · **Caderno:** [[ERRO REFORMA TRIBUTÁRIA]] (2 entradas em 30/11; 25/11; `26/10`) · **Aula:** [[Claude - P2 - Reforma Tributária]]

> [!todo] Próxima sessão
> **30/11 (S5):** `/aula` em [[P2 - Reforma Tributária#Art. 156-A, § 5º: reservas de lei complementar]] (0/1 hoje: PAF e forma/prazo de ressarcimento são de **LC nacional**, enquanto o ente fixa só a alíquota própria por lei específica) e voltar **ADCT art. 127** (`2027–2028`: IBS `0,05%` estadual + `0,05%` municipal e CBS reduzida em `0,1 p.p.`). Confirmar os 3 chutes certos (anterioridade do IBS × alíquotas de referência, IPI em 2027 salvo ZFM e rol do § 6º). Adiado de S5 para leitura: **Disposições Preliminares. IBS/CBS sobre Operações I** (`/absorver-pdf`). Seguem pendentes do bloco 25/11: lote 3 da `/aula` do § 6º/Fundeb, § 3º/§ 4º do 156-A e crédito condicionado (`26/10`).

> [!info]- Desempenho (30/11, /slot S5 P3–P4; antes: 25/11 S3)
> **30/11 (Reforma no S5): 10 de 12 (83,3%)** — `EC nº 132/2023 (IBS)` 7/8 (todos os 5 sub-headings cobertos; 1 erro no § 5º) e `ADCT transição` 3/4 (1 erro em 2027–2028). Certeza 4 de 4, 3 chutes certos, 0 ilusões de saber. (S5 completo com Tributário: 18/20). **Antes (25/11):** 10/12 no S3 e 6/6 na `/aula`.

## CASP (Balanço Patrimonial: NBC TSP 11 e MCASP)

> [!note]- O que já treinei
> [[P2 - CASP#- BP]], [[P2 - CASP#Três bases de apresentação de ativos e passivos]], [[P2 - CASP#Itens mínimos do Balanço Patrimonial (NBC TSP 11)]] e o vizinho [[P2 - CASP#Passivo contingente × Ativo contingente]] (14/11, /slot S4 e /aula) · **Caderno:** [[ERRO CASP]] (bloco `14/11`) · **Aula:** [[Claude - P2 - CASP]]

> [!todo] Próxima sessão
> Abrir pela classificação **financeiro × permanente** num caso numérico (dívida fundada = permanente, porque depende de autorização legislativa; crédito empenhado a liquidar e RP não processados a liquidar = passivo financeiro; saldo patrimonial ≠ superávit financeiro). Depois, confirmar em ângulo novo a **tempestividade** (6 meses; complexidade não justifica atraso, só lei dilata) e os **4 quadros** do BP no MCASP (vencem em 15 e 16/11). A nota não traz os 4 quadros, a classe 6 no passivo financeiro nem refinanciamento e carência (MCASP Parte V, cap. 4, pp. 571-575): candidato a `/absorver-pdf`.

> [!info]- Desempenho (14/11, /aula)
> **12 de 18** (67%): lotes 2/3, 2/3, 3/3, 1/3 (avançado), 2/3, 2/3. No /slot S4 do mesmo dia, o BP fez 1/5 (P16) e 4/5 (P17). Padrões: **lacuna da nota** (4 erros: 4 quadros, classe 6 no passivo financeiro 2×, cláusula descumprida); **seleção do número** (2×, o mesmo padrão de 02/10); **critério da outra lente** (prazo ou origem para financeiro × permanente; tamanho da carência sem a data). Sem ilusão de saber; certeza 2/2, chute 3/7. Funcionou: drill de lacuna e caso com a data como corte.

## Auditoria (Testes em áreas específicas)

> [!note]- O que já treinei
> [[P1 - Auditoria#Testes de superavaliação e subavaliação]], [[P1 - Auditoria#Que teste vai com qual conta]], [[P1 - Auditoria#Rastreamento × vouching]], [[P1 - Auditoria#Testes de corte (cut-off)]] e [[P1 - Auditoria#Presunção de omissão de receitas (o Bizu marca 💣 os itens mais cobrados)]] (15/11, /aula) · **Caderno:** [[ERRO AUDITORIA]] (bloco `15/11`) · **Aula:** [[Claude - P1 - Auditoria]] · **Mapa:** [[Mapa de erros - Testes em áreas específicas (15-11)]]

> [!todo] Próxima sessão
> **17/11 (S1):** vouching confirmado; o **saldo credor de caixa** saiu no chute e o ponto ainda não está entendido: `/aula` curta nele antes de tudo. Abrir pela `/revisao` dos 4 erros de hoje: **saldo credor de caixa** (entrada omitida derruba o Caixa; saída omitida o infla), num caso com lançamento, e confirmar em ângulo novo direção sub (documento → razão), vouching (existência) e cut-off (competência). Depois, `/aula` em [[P1 - Auditoria#Objetivos de auditoria por conta do balanço]] (erro de 05/11, despesa antecipada). Ainda sem item: ordem dos procedimentos, imobilizado, perda de valor, investimentos, contas de resultado e passivo.

> [!info]- Desempenho (15/11, /aula)
> **8 de 12** (67%): lotes 1/3, 3/3, 2/3, 2/3. Padrões: **rótulo trocado, assunto certo** (3 erros: caminho do sub, nome do vouching, corte × liquidação subsequente); **lado do Caixa sem fazer a conta** (1); uma **contaminação** do lote 1 no lote 3. Sem ilusão de saber; certeza 1/1, chute 0/1. Funcionou: repetir o conceito errado em outro ângulo no lote seguinte (3/3).

## Direito Tributário (Bloco A: natureza jurídica e espécies)

> [!note]- O que já treinei
> [[P2 - Direito Tributário#Correntes sobre as espécies e o critério da base de cálculo]], [[P2 - Direito Tributário#Classificações doutrinárias (o que a banca troca)]] e [[P2 - Direito Tributário#Conceito de Tributo;]] (16/11, /aula), depois da bateria CD1 do `/caderno` nos 5 tópicos do Bloco A (Conceito, Classificação, Natureza Jurídica, Espécies e Limitações) · **Caderno:** [[ERRO DIREITO TRIBUTÁRIO]] (bloco `16/11`, 8 entradas) · **Aula:** [[Claude - P2 - Direito Tributário]]

> [!todo] Próxima sessão
> **17/11 (S1):** preço público, art. 149, legalidade, finalísticos, empréstimo compulsório e dação voltaram certos. Os **três sentidos de "vinculado"** erraram pela 3ª vez (não estão dominados) e abrem a CD2, junto com o **art. 100** (decreto é complementado, não é norma complementar). Retomar o `/caderno DTRIB Bloco A` (bateria CD2, 20 questões): faltam 18 de 26 questões de banco (6 do TEC sem gabarito confiável, nos cadernos C06 e C01 Revisão, e 12 de provas). Na CD2 voltam os 3 reincidentes da CD1: **preço público × taxa** (uso facultativo de bem público; taxa de carnê é inconstitucional), **art. 149** (contribuições não incidem na exportação e incidem também na importação) e **legalidade** (a CIDE-combustíveis só reduz e restabelece). A fila traz os **finalísticos** e a base de cálculo × fato gerador em 18/11, o empréstimo compulsório em 20/11 e os três sentidos de "vinculado" (dominado) em 23/11. Ainda sem item: a corrente **dualista**.

> [!info]- Desempenho (16/11, /caderno CD1 e /aula)
> **CD1: 14 de 20** (70%). Por tópico: Conceito 2/3, Classificação 3/3, Natureza Jurídica 0/2, Espécies 4/6 e Limitações 5/6. **Aula de Natureza Jurídica: 9 de 12** (lotes 2/3, 3/3, 2/3, 3/3). Padrões: **"vinculado" lido no sentido errado** (3 erros: fato gerador × destino × cobrança × situação autorizadora), que sumiu nos lotes 2 e 4; **letra do CTN contra a CF/88** (1, a ilusão de saber da Q7: o destino importa nos finalísticos). Certeza 2/2 na aula. Funcionou: a tabela dos três sentidos de "vinculado" e voltar ao ponto errado por três ângulos no lote seguinte.

## Contabilidade Avançada (CPC 26 e CPC 25: DRE, DRA e apresentação)

> [!note]- O que já treinei
> [[P2 - Contabilidade Avançada e de Custos#- Demonstração do Resultado Abrangente (DRA); e]], [[P2 - Contabilidade Avançada e de Custos#Métodos de Apresentação das Despesas Operacionais (CPC 26, itens 99 a 105)]], [[P2 - Contabilidade Avançada e de Custos#Confronto Estrutural: Lei 6.404/76 × CPC 26]], [[P2 - Contabilidade Avançada e de Custos#Reclassificação (Reciclagem) para a DRE]], [[P2 - Contabilidade Avançada e de Custos#Deduções da Receita Bruta — Pegadinhas Clássicas de Prova]], [[P2 - Contabilidade Avançada e de Custos#Aspectos Teóricos e Divulgações Complementares]], [[P2 - Contabilidade Avançada e de Custos#Reembolso por Terceiros ou Seguradora (itens 53 a 58)]], [[P2 - Contabilidade Avançada e de Custos#Casos Peculiares e Exemplos Oficiais do Apêndice do CPC 25]] e [[P2 - Contabilidade Avançada e de Custos#5. Transferências e Mudança de Uso (CPC 28, itens 57 a 65)]] (16/11, /slot; 17/11, /revisao S1) · **Caderno:** [[ERRO CONTABILIDADE AVANÇADA]] (blocos `16/11` e `17/11`) · **Aula:** [[Claude - P2 - Contabilidade Avançada e de Custos]]

> [!todo] Próxima sessão
> **`/aula` em [[P2 - Contabilidade Avançada e de Custos#- Demonstração do Resultado Abrangente (DRA); e]]**, que errou 4 vezes em 2 dias. RA total = lucro líquido + ORA; transações com sócios ficam fora; a perda atuarial está **dentro**, só não volta para a DRE; separar o RA total da variação do PL. Emendar o CPC 26 de apresentação: **função → nota com a natureza** (a ilusão de saber de 17/11), **nenhum item extraordinário** (DRE, DRA e notas) e, do CPC 25, **reembolso** (balanço separa, DRE pode ser líquida). Confirmar o chute certo da devolução de venda de exercício anterior (outras despesas operacionais).

> [!info]- Desempenho (17/11, /revisao S1)
> **5 de 10** (50%) nos erros de 16/11. Certos: PPI para uso próprio, atuariais, vistoria, devolução (chute) e JCP. Errados: DRA 2× (capital e dividendos dentro do resultado abrangente; a perda atuarial fora), função × natureza (**ilusão de saber**), item extraordinário (desconfiou da regra certa) e reembolso na DRE. Padrão: **regra certa no lugar errado**: a vedação do balanço levada à DRE, o "não recicla" lido como "fora do RA", e a obrigação de divulgar inflada para "reapresentar a DRE".

## Revisão S1 (erros do dia anterior)

> [!note]- O que já treinei
> `/revisao` S1 + fila em 30/11 (R1 a R4, 24 itens) · **Log:** [[Questoes/Aula/2026-11-30]] · **Cadernos de 30/11:** [[ERRO AUDITORIA#30/11]], [[ERRO DIREITO PENAL#30/11]], [[ERRO TECNOLOGIA DA INFORMAÇÃO#30/11]], [[ERRO CASP#30/11]], [[ERRO P2 - Legislação Tributária Estadual (RS)#30/11]], [[ERRO REFORMA TRIBUTÁRIA#30/11]], [[ERRO DIREITO CONSTITUCIONAL#30/11]], [[ERRO DIREITO ADMINISTRATIVO#30/11]]

> [!todo] Próxima sessão
> No S1 de **01/12** voltam os **10 erros dos slots de 30/11** (`LTE S2`: 4 em CE-RS/Taxas/Conformidade; `Reforma S5`: 2 em art. 156-A § 5º e ADCT art. 127; `Const./Adm. S4`: 4 em Tema 624, Precatórios art. 100, Lei 14.133 arts. 95 e 106), mais a confirmação em ângulo novo de `Risco de Auditoria` (chute em R3, certo em R4), `PMBOK 7` (chute em R4), `Primário Financeiro` (chute em R1), `DFC CASP` (chute em R1) e os demais **chutes certos** de 30/11 (13 no dia). **Ação recomendada:** `/aula` em [[P2 - Reforma Tributária#Art. 156-A, § 5º: reservas de lei complementar]] ou nos 2 erros de Contratos da P5.

> [!info]- Desempenho (30/11, dia completo: 58 de 74)
> **`/revisao` (R1–R4): 19 de 24 (79%)** — R1 4/6, R2 6/6, R3 3/6, R4 6/6. Recuperou no dia Risco de Auditoria (R3/R4), Lei 8.137 art. 2º II (R3), Balanço Orçamentário (R4), LRF refinanciamento/janela RCL (R4) e PMBOK 7 (R4); DFC Direto/Indireto, MEP, Consulta art. 161 § 2º e Prescrição intercorrente fecharam em R2. **Dia inteiro (30/11):** **58 de 74 (78%)** (R1–R4 19/24, S2 15/20, S5 18/20, S4 parcial 6/10). **Calibração do dia:** certeza `12/12` (100% · **0 ilusões de saber**), sem marca `33/40` (82,5%), chute `13/22` (59%).

## Contabilidade Avançada (S3 de 17/11: DVA, Imobilizado, Mercadorias, AVP, Livros e CPC 02 câmbio)

> [!note]- O que já treinei
> [[P2 - Contabilidade Avançada e de Custos#- Demonstração do Valor Adicionado (CPC 09);]], [[P2 - Contabilidade Avançada e de Custos#Software: Ativo Imobilizado vs Ativo Intangível (CPC 04, item 4)]], [[P2 - Contabilidade Avançada e de Custos#- Imobilizado (CPC 27);]], [[P2 - Contabilidade Avançada e de Custos#Operações com Mercadoria(CMV, RCM, Tributos, Frete, etc.)]], [[P2 - Contabilidade Avançada e de Custos#- Intangível (CPC 04);]], [[P2 - Contabilidade Avançada e de Custos#- Ajuste a Valor Presente (CPC 12); e]], [[P2 - Contabilidade Avançada e de Custos#Livros contábeis]], [[P2 - Contabilidade Avançada e de Custos#- Ajustes de Conversão de Câmbio (CPC 02);]], [[P2 - Contabilidade Avançada e de Custos#Variações Cambiais em Moeda Estrangeira (CPC 02)]] e [[P2 - Contabilidade Avançada e de Custos#Ágio de controlada no exterior — conversão cambial]] (17/11, `/slot S3` P3 a P5 e `/aula` lotes 4 a 6; 26/11, `/slot S2` P1 e `/aula` lotes 1 a 3; 27/11, revisão R8 no app Nexus Estudos) · **Caderno:** [[ERRO CONTABILIDADE AVANÇADA#17/11]], [[ERRO CONTABILIDADE AVANÇADA#26/11]] · **Aula:** [[Claude - P2 - Contabilidade Avançada e de Custos]]

> [!todo] Próxima sessão
> O câmbio voltou certo em 27/11 (conversão ao fechamento com capital à histórica, com certeza; capital à histórica e lucros à média, no chute). Falta o **caso que misture transação e conversão na mesma empresa**, em nível avançado, e confirmar sem chute o capital à histórica e lucros à média. Em 28/11 voltam goodwill no exterior (ativo da entidade no exterior; variação → ORA) e venda em US$. Moeda funcional está dominada (volta 03/12). Depois, **`/aula` iniciante em [[P2 - Contabilidade Avançada e de Custos#5. As Quatro Técnicas Contábeis Fundamentais]]** (função × técnica, errou no P1 de 26/11). Ainda sem item: monetário × não monetário. Pendência de fonte: o CPC 02 oficial não está no cofre (`/absorver-pdf` quando tiver o PDF).

> [!info]- Desempenho (27/11, revisão R8 no app Nexus Estudos)
> **4 de 4**: câmbio 2/2 (conversão com certeza; capital à histórica e lucros à média no chute) e componentes patrimoniais 2/2 (marca e patente como bem imaterial, distribuições aos sócios reduzem o PL e nunca são despesa), os dois erros do slot de 26/11 refeitos certos. Antes (26/11): slot P1 20 de 25 e aula de câmbio 7 de 9; padrão principal era o destino da diferença cambial.

## Direito Tributário (Crédito tributário: lançamento e suspensão, LC 236/2026)

> [!note]- O que já treinei
> [[P2 - Direito Tributário#Constituição do crédito e lançamento (LC 236/2026)]], [[P2 - Direito Tributário#Suspensão do Crédito tributário]] e [[P2 - Direito Tributário#Art. 151 atualizado (LC 236/2026), parcelamento e depósito]] (18/11; 25/11, /slot S3, lote P2), [[P2 - Direito Tributário#Moratória (arts. 152 a 155)]] (25/11, primeira vez) e [[P2 - Direito Tributário#Lançamento]] (18/11) · **Caderno:** [[ERRO DIREITO TRIBUTÁRIO]] (bloco `18/11`, 3 entradas; nenhuma em 25/11) · **Aula:** [[Claude - P2 - Direito Tributário]]

> [!todo] Próxima sessão
> **25/11 (S3):** os três erros antigos voltaram certos em ângulo novo (depósito sem mérito → conversão em renda; pagamento parcial → decadência do fato gerador; parcelamento não exclui juros e multas), e a avançada do lançamento preventivo com depósito (multa afastada só se a suspensão precede o procedimento de ofício) saiu certa. Confirmar o **chute certo** do parcelamento de ofício (não interrompe a prescrição; a adesão interrompe). Ainda sem item: o **rol novo de 10 causas** do art. 151 (transação, mediação, arbitragem, seguro garantia e fiança aceitos), as percentagens da dosimetria (art. 142, §§ 5º a 10, e teto do art. 113-A), o rol completo do art. 149 e a moratória geral × individual.

> [!info]- Desempenho (25/11, /slot S3, lote P2)
> **Direito Tributário: 15 de 15** na parte de crédito e municipais da P2 (LC 236 3/3 com uma avançada, suspensão e art. 151 4/4, moratória 1/1; IPTU, ISS e ITBI 8/8 com uma avançada ISS × IBS). Certeza 4 de 4, 1 chute certo. Slot S3 inteiro: **23 de 25**.

## Finanças Públicas

> [!note]- O que já treinei
> [[P2 - Finanças Públicas#Bens públicos, externalidades e monopólio natural]] (18/11, /slot S4 P1 e P2 e /aula, lotes 3 a 6; instrumentos contra a poluição e Coase), mais [[P2 - Finanças Públicas#Funções do Estado e falhas de mercado]] e [[P2 - Finanças Públicas#Despesa pública: classificação e estágios]] no /slot S4 · **Caderno:** [[ERRO MICRO E FINANÇAS PÚBLICAS#18/11]] · **Aula:** [[Claude - P2 - Finanças Públicas]]

> [!todo] Próxima sessão
> Abrir pelo **preço da licença** (decidido livremente no mercado; acerto por chute no lote 6, a fila devolve em 19/11) e por **limite × taxa** num caso **avançado**, com Pigou × Coase tirado do caderno (Q80, Q83 e Q86 ainda não cobertas). Âncoras: **teto + menor custo = licenças; custo certo = Pigou; sem governo = Coase**. Em 20/11 a fila devolve o resto (licenças, incentivo do limite, taxa com boa informação, Pigou eficiente, superoferta, Coase com muitas vítimas). Ainda sem item na /aula: **bens privados × públicos** e as teorias de **Musgrave, Lindahl e Tiebout** (Q68, Q71 e Q72 do caderno).

> [!info]- Desempenho (18/11, /slot S4 e /aula)
> **/aula:** 10 de 12 em 4 lotes (L3 3/3 iniciante, L4 1/3 intermediário, L5 3/3 iniciante, L6 3/3 intermediário). Os 2 erros: **trocar o que o instrumento produz** (incentivo contínuo dado ao limite; titular do direito tratado como se mudasse a eficiência em Coase), o mesmo padrão dos erros 9 e 12 da P2. Funcionou: as âncoras acima; o Coase do titular do direito ficou dominado (volta em 25/11). **/slot S4:** P1 16/19 e P2 9/12 (25 de 31). Calibração da aula: certeza 0 itens, sem marca 9/10, chute 1/2; nenhuma ilusão de saber.

## Contabilidade Avançada (Debêntures: mensuração e Lei 6.404)

> [!note]- O que já treinei
> [[P2 - Contabilidade Avançada e de Custos#2. Mensuração Inicial e o Fim das Reservas de Prêmio no PL (CPC 08)]] e [[P2 - Contabilidade Avançada e de Custos#1. Características e Debêntures Perpétuas]] (19/11, /slot S2 P1 e P2 e /aula, lotes 1 a 4). Caderno: [[ERRO CONTABILIDADE AVANÇADA]].

> [!todo] Próxima sessão
> **`/revisao` com ângulo novo:** abrir pela **garantia flutuante** (privilégio geral sem impedir negociar os bens; nova emissão atrás das anteriores; acerto por chute no lote 4) e por um **cálculo com custos de transação** (base = preço de venda − custos, × taxa efetiva; errado 3× no dia antes de firmar). Ainda não treinado (só na Lei 6.404, fora da nota): **subordinação** da debênture sem garantia aos quirografários, **arquivamento da ata** antes da emissão e **conversíveis**. Depois, `/aula` em [[P2 - Contabilidade Avançada e de Custos#4. Regras Específicas do Balanço Patrimonial (itens 54 a 80A)]] (tributo diferido e waiver) e em [[P2 - Contabilidade Avançada e de Custos#2.3. Roteiro de Cálculo e Reconhecimento da Perda]] (contrapartida da perda e teto da reversão).

> [!info]- Desempenho (19/11, /slot S2 e /aula de Debêntures)
> **Slot S2: 19 de 35** (54%): P1 8/20 (CPC 00 4/7, Debêntures 1/5, CPC 26 3/8), P2 11/15 (Roteiro 2/4, BP 3/4, CPC 23 4/4, retornos 2/3). **Aula: 10 de 12** (L1 3/3 iniciante, L2 1/3 intermediário, L3 3/3 iniciante, L4 3/3 intermediário). Padrão do dia: **sinal dos custos de transação** (despesa ou soma ao passivo, 4 erros até firmar no cálculo) e regras da Lei 6.404 que a nota não traz (séries, garantias). Funcionou: a regra "passivo inicial = o que entrou no caixa" e fazer a conta em três passos (tirar custos, taxa efetiva, abater a parcela). Calibração da aula: certeza 4/4, chute 1/2, nenhuma ilusão de saber.

## CASP (Redução ao valor recuperável: NBC TSP 09 e 10)

> [!note]- O que já treinei
> [[P2 - CASP#- Redução ao valor recuperável]], [[P2 - CASP#Mecânica do teste — igual nas duas normas]] e [[P2 - CASP#Reversão]] (21/11) · **Caderno:** [[ERRO CASP#21/11]] (4 entradas)

> [!todo] Próxima sessão
> Abrir no **avançado** por um caso combinado: perda anterior no enunciado (valor contábil = custo − depreciação − **perda já registrada**; ilusão de saber em 21/11), depreciação recalculada sobre o valor revisado e reversão como VPA com teto (o valor que existiria sem a perda, líquido de depreciação). Em 23/11 volta o lançamento (D VPD classe 3 / C redutora classe 1, saldo credor). Ainda sem treino: quadro gerador × não gerador de caixa, valor em uso de cada um e reclassificação (só com clara evidência, sem refazer o teste); usar as Q16, Q17, Q19 e Q21 do caderno CASP Bloco III, ainda não cobertas.

> [!info]- Desempenho (21/11, /slot S4 e /aula)
> **Aula: 6 de 9** (67%): L4 1/3 intermediário, L5 2/3 iniciante, L6 3/3 iniciante, com as Q10–Q15 e Q18 do caderno FCC do Bloco III. Antes, na bateria P5 do /slot S4, a perda como VPD errou de novo (2ª vez desde 14/11). Padrões: **esquecer a perda anterior** no valor contábil (2×, a 2ª com certeza) e negar a reversão (1×, chute). Funcionou: montar a conta do valor contábil antes de olhar as alternativas (3/3 no L6) e a regra "o maior entre líquido de venda e valor em uso", com valor justo bruto e custo de reposição como distratores.

## Contabilidade Avançada (CPC 00: Bases de Mensuração)

> [!note]- O que já treinei
> [[P2 - Contabilidade Avançada e de Custos#Capítulo 6: Bases de Mensuração]] (22/11, `/aula`, lotes 1 e 2; antes, /slot S4 P3 e P4) · **Caderno:** [[ERRO CONTABILIDADE AVANÇADA#22/11]] · **Aula:** [[Claude - P2 - Contabilidade Avançada e de Custos]]

> [!todo] Próxima sessão
> **23/11 (/revisao):** custos de transação (caso numérico: histórico 103.000 × justo 97.000) certo; custo corrente × valor justo certo, mas por **chute**: volta em 24/11 em outro ângulo. Antes: aquecimento em 23/11 com o **custo corrente** em outro ângulo (caso de reposição × venda: corrente = repor, com custos de transação; justo = vender, sem eles). Em 24/11 voltam valor em uso e custos de transação (passivo: deduzidos). Depois, **`/aula` em [[P2 - Contabilidade Avançada e de Custos#7. Confronto Crítico: CPC 46 × Art. 183 e VRL]]**, ainda sem item. Valor justo volta em 29/11 para confirmar o domínio.

> [!info]- Desempenho (22/11, /aula)
> **4 de 6**: L1 2/3, L2 2/3, ambos iniciante. Padrões: **troca entre bases** (2×, ambos chute): custo de transação no passivo (deduzido) e custo corrente lido como valor justo (entrada × saída). Funcionou: o quadro de duas perguntas (entrada ou saída? mercado ou entidade?) — o valor justo, errado 4× desde 19/11, saiu certo duas vezes, a segunda com certeza.

## Contabilidade Avançada (PL na DMPL e dividendos)

> [!note]- O que já treinei
> [[P2 - Contabilidade Avançada e de Custos#O que altera o PL Total vs Mutações Permutativas]] e [[P2 - Contabilidade Avançada e de Custos#- Dividendos e Juros sobre Capital Próprio; e]] (24/11, `/aula`, lotes 5 e 6; antes, `/slot S3` P2 e P3 e `/caderno` temático CD1 e CD2) · **Caderno:** [[ERRO CONTABILIDADE AVANÇADA#24/11]] · **Aula:** [[Claude - P2 - Contabilidade Avançada e de Custos]]

> [!todo] Próxima sessão
> **25/11 (/revisao ou /aula):** lote intermediário, um item por ponto, nos três frágeis: **dividendo adicional proposto** declarado antes do encerramento fica no **PL** (C Dividendo Adicional Proposto; só o mínimo vai ao passivo), **teste da contrapartida** (capitalização de reservas e absorção de prejuízo por reserva não mudam o PL total) e o **piso de 25%** do lucro ajustado quando a assembleia altera estatuto omisso. Depois, um **caso combinado** de PL final para ver se o reflexo segura. Lucro ajustado com reversão de contingência dominado (volta em 01/12). Ainda sem item: JCP e art. 202, §§ 3º a 6º.

> [!info]- Desempenho (24/11, /aula)
> **3 de 6**: lote 5 (intermediário) 3/3, lote 6 (avançado) 0/3. No dia, somando slot S3 e caderno temático: 28 de 36. Padrão: **tirar do PL o que é troca interna** (3×, reincidente do CD1: adicional proposto, capitalização, absorção de prejuízo); conteúdo novo: piso de 25% (1). Isolados os pontos saem certos; combinados num caso, o reflexo antigo volta. Sem ilusão de saber; quase tudo sem marca de confiança.

## Direito Penal (Crimes contra a Administração Pública)

> [!note]- O que já treinei
> [[P1 - Penal#- Crimes contra a Administração Pública]] e os 9 sub-headings (24/11: /slot S4, lote P1, e /aula, lotes 7 a 14; arts. 312 a 337 e 327) · **Caderno:** [[ERRO DIREITO PENAL#24/11]] · **Aula:** [[Claude - P1 - Penal]]

> [!todo] Próxima sessão
> **25/11 (/revisao ou /aula):** abrir com lote **iniciante** só em **tráfico de influência × corrupção ativa** (errou 3× nos lotes 11 e 14), pela pergunta "a oferta chegou ao funcionário?": ofereceu ao funcionário = corrupção ativa; cobrou de terceiro a pretexto de influir = tráfico, e insinuar que parte vai ao funcionário é só o **aumento da metade**. Depois, o **art. 336** (edital e lacre: qualquer pessoa pratica; detenção de 1 mês a 1 ano, ou multa) e os chutes certos dos arts. 322 a 326 (sigilo com dano = reclusão de 2 a 6 anos; violência arbitrária soma a pena da violência). Em **26/11**, a fila devolve o aumento da terça parte só para chefia. Funcionário por equiparação dominado (volta em 01/12). Pendência na nota: o excesso de exação está descrito como pena maior que a da concussão, mas a concussão é reclusão de 2 a 12 anos desde a Lei 13.964/2019 (CP do Planalto); corrigir pelo `/triar-inbox`.

> [!info]- Desempenho (24/11, /slot S4 e /aula)
> **27 de 46** no dia: slot S4 (P1) 9/18; /aula 18/28 em 8 lotes (7: 4/4, 8: 2/4, 9: 0/3, 10: 3/3, 11: 3/4, 12: 3/3, 13: 2/3, 14: 1/4). Padrões: **número trocado entre vizinhos** (5: 1/3 × metade, chefia como metade, pena do 336 × 337) e **tráfico × corrupção ativa** (3, aberto). Funcionou: âncoras ("chefe ganha a terça", "o traficante racha meio a meio", "ato saiu? detenção; não saiu? reclusão") e o drill de lacuna (lote 10 3/3); resistência e privilegiada × prevaricação com 3 acertos seguidos. Calibração: certeza 3/3, sem marca 11/18, chute 4/7; nenhuma ilusão de saber.

## Tecnologia da Informação (Governança de TI, ISO/IEC 27002, ITIL 4)

> [!note]- O que já treinei
> 27/11/2026, /slot S5 no app Nexus Estudos, lotes P7, P8 e P9: [[P2 - Tecnologia da Informação#Conceitos de Governança de TI]], [[P2 - Tecnologia da Informação#- ISO/IEC 27002 — Controles de Segurança da Informação]], [[P2 - Tecnologia da Informação#Conceitos-chave de gerenciamento de serviços]], [[P2 - Tecnologia da Informação#Modelo de quatro dimensões]], [[P2 - Tecnologia da Informação#Sistema de Valor de Serviço (SVS)]], [[P2 - Tecnologia da Informação#As 34 práticas de gerenciamento]].
**Caderno:** erros de 27/11/2026 (S5): gestor da informação e autorizações de acesso lógico (2 erros, P7 e P8); ISO/IEC 27002, quatro temas (1 erro, P7); propriedades CID (2 erros, P7 e P8); controles da 27002 referenciados no Anexo da 27001 (2 erros, P7 e P8); Injection (1 erro, P7); utilidade × garantia (1 erro, P7); SVS, CVS e práticas (1 erro, P7).

> [!todo] Próxima sessão
> **Amanhã (28/11):** voltam os itens errados hoje: gestor da informação e autorizações de acesso lógico; ISO/IEC 27002 (quatro temas, propriedades CID, controles referenciados no Anexo da 27001); Injection; utilidade × garantia; SVS (CVS, práticas, entradas e saída).
> **Confirmar em outro ângulo (chutes certos):** os acertos com confiança "?" no P7 (nenhum nesta matéria; os "?" foram todos erros). Os acertos de P9 em gestor da informação, propriedades CID e controles do Anexo da 27001 ainda vêm após erros no mesmo dia, então reconfirmar em outro ângulo.
> **Pendente da versão anterior:** nada registrado nesta seção, que é nova.
> **Ação recomendada:** começar pelo caderno de erros de hoje e refazer a ISO/IEC 27002 (quatro temas e CID) com caso prático, que concentrou a maior parte dos erros.

> [!info]- Desempenho (27/11, /slot S5)
> **Lotes P7, P8 e P9 da sessão: 12 de 20 (60%) no P7, 17 de 25 (68%) no P8, 4 de 5 (80%) no P9** (placar geral da sessão, incluindo as outras matérias; esta matéria aparece nos três lotes).
> **Padrões de erro:** ISO/IEC 27002 (CID, quatro temas, Anexo da 27001) errada 5 vezes nos lotes P7 e P8; gestor da informação errado 2 vezes (P7 e P8), acertado no P9 em comparação; Injection e utilidade × garantia errados 1 vez cada; SVS errado 1 vez.
> **Calibração:** os acertos com confiança "—" foram em maioria de ITIL 4 e OWASP; os erros com "?" (quatro temas, CID, Anexo da 27001, utilidade × garantia, SVS) indicam que a insegurança era justificada.
> **O que funcionou:** caso prático em ITIL 4 (mudança padrão × emergencial, incidente sem causa-raiz, cliente × usuário × patrocinador, comece onde você está), em OWASP (força bruta, Broken Access Control) e em preventivo × detectivo × corretivo.
> Antes (27/11 não havia callout anterior): seção criada hoje.

## Fluência de Dados (Aprendizado de máquina e Conceitos iniciais de Banco de Dados)

> [!note]- O que já treinei
> 04/12/2026, `/slot S5`, lotes P4 a P7: [[P2 - Fluência de Dados CD#Data Mining: fases do KDD (Knowledge Discovery in Databases)]], [[P2 - Fluência de Dados CD#- Ferramentas de BI e Visualização de Dados]], [[P2 - Fluência de Dados CD#- Business Intelligence e Analytics]], [[P2 - Fluência de Dados CD#Regras de Associação: Apriori e FP-Growth]], [[P2 - Fluência de Dados BD#- Modelagem e Mapeamento ER-relacional]], [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]].
**Caderno:** [[ERRO P2 - Fluência de Dados CD]] e [[ERRO Fluência de Dados BD]], erros de 04/12: associação com objetivo de "prever" (P4, desatenção); transformação antes da mineração no KDD (P4, desatenção); multivalorado = elipse de borda dupla (P6); participação total = linha dupla (P6); composto × multivalorado (P6); 1:n × n:1 pela chave estrangeira (P6, desatenção); cardinalidade mínima 0 = participação parcial (P7).

> [!todo] Próxima sessão
> **Ação recomendada:** resolver no TEC o caderno do slot que ficou pendente em 04/12 (QuestFlow, Bloco II, Modelagem, Modelo Relacional e SGBD, 15 q, turno 2/3: https://www.tecconcursos.com.br/questoes/cadernos/110366871) e depois `/aula` em MER, em participação e cardinalidade mínima (mínimo 0 = opcional = parcial = linha simples; errou a definição no P7 depois de acertar o caso).
> **Confirmar em outro dia e outro ângulo:** os pontos errados e recuperados no retreino P7 (associação não prevê, transformação antes da mineração, multivalorado em borda dupla, participação total, composto, 1:n pela FK); chutes certos: ordem do KDD, PK composta da associativa, data mining preditivo.
> **Ainda não treinado no território:** MER estendido, entidade fraca e chave parcial em caso, autorrelacionamento (papel); pendentes de 27/11: SGBD × banco × sistema e independência de dados.

> [!info]- Desempenho no `/slot S5` de 04/12 (4 lotes: 25 de 32)
> Lotes (só Fluência de Dados): P4 7/9 (KDD, BI, técnicas), P5 2/2 (retornos), P6 8/12 (ER-relacional e MER), P7 8/9 (retreino dos erros).
> - **Par trocado (5 erros):** multivalorado × chave, total × parcial (2), composto × multivalorado, 1:n × n:1. **Leitura até o fim (2):** a alternativa começa certa e estraga no fim (P4).
> - **Funcionou:** mapeamento 1:N e N:N com questões FCC (6 de 6, ISS Manaus 2026 e SEFAZ-AP 2022), Ferramentas de BI (os 2 conceitos da fila confirmados), técnicas de mineração em caso.
> - Antes (27/11, `/slot S5`): aprendizado de máquina e conceitos iniciais de BD, 12/20, 17/25 e 4/5.

## Simulados FCC (prova emulada)

> [!note]- O que já treinei
> 3 simulados de 20 questões reais em 29/11 (/simulado): prova geral, só o bloco específico e as matérias que erraram no dia, em 6 partes (SM1 a SM6) · **Log:** [[Questoes/Aula/2026-11-29]] · **Cadernos:** [[ERRO CONTABILIDADE AVANÇADA#29/11]], [[ERRO DIREITO TRIBUTÁRIO#29/11]], [[ERRO DIREITO FINANCEIRO#29/11]], [[ERRO DIREITO CIVIL#29/11]], [[ERRO PORTUGUÊS#29/11]], [[ERRO P2 - Legislação Tributária Estadual (RS)#29/11]]

> [!todo] Próxima sessão
> 29/11 (/simulado): `/aula` em [[P2 - Contabilidade Avançada e de Custos#Método direto × indireto]], porque a DFC caiu duas vezes no simulado 3: no indireto, o lucro na venda de terreno sai do lucro (o caixa da venda vai para investimento); no direto, a DFC mostra recebimentos e pagamentos brutos (recebido de clientes = inicial + vendas − final), sem lucro ajustado nem variação de clientes. Depois, `/aula` em [[P2 - Direito Tributário#Extinção do Crédito tributário]]: a consulta pendente do art. 161, § 2º, errada pela 3ª vez (condição = consulta dentro do prazo legal de pagamento; afasta juros, multa e garantias). Na `/revisao`: MEP com ajuste de conversão ([[P2 - Contabilidade Avançada e de Custos#5. Aplicação do MEP]], investimento = % × PL final), art. 10 da LC 24 ([[P2 - Legislação Tributária Estadual (RS)#- Lei Complementar nº 24/75]], isenção e crédito outorgado não são unilaterais), prescrição intercorrente ([[P1 - Direito Civil#- Prescrição e decadência;]], "observadas" as causas) e haver de + infinitivo ([[P1 - Língua Portuguesa#Concordância nominal e verbal]]). Confirmar em outro ângulo os chutes certos: DVA (PECLD e tributos recuperáveis), interrupção da prescrição e fiador, vacância da herança, créditos adicionais, LC 87 art. 24, LEF art. 4º, ITBI sobre usufruto, LGPD (solidariedade) e verdades e mentiras. Ainda sem simulado: o próximo pode ser 30 questões de prova geral.

> [!info]- Desempenho (29/11, /simulado)
> **52 de 60** (87%): simulado 1 (geral) 17/20 (SM1 10/10, SM2 7/10); simulado 2 (bloco específico) 17/20 (SM3 8/10, SM4 9/10); simulado 3 (matérias que erraram) 18/20 (SM5 9/10, SM6 9/10; a Q16 foi marcada errada por engano e corrigida para certa). Por tamanho: curtas 14/15, médias 23/26, grandes 15/19.
> **Padrões de erro (8):** montar o caso contábil grande, 3 (MEP sem o AAC no investimento, DFC indireto sem tirar o lucro na venda, DFC direto, por não saber o método); termo trocado na letra da lei, 2 (intercorrente "observadas" → "sem"; rol do art. 10 da LC 24 com isenção); marco temporal reincidente, 1 (consulta pendente, 3ª vez); concordância com haver de, 1; resultado primário com juros, 1 (acertado no simulado 3).
> **Calibração (linhas do log):** certeza 12/12, sem marca 33/36, chute 10/15; nenhuma ilusão de saber.
> **O que funcionou:** refazer no simulado 3 as matérias dos erros: LTE 5/5 (inclusive o quórum da LC 24), Civil 3/3, Financeiro 2/2 (primário certo) e Português 2/2.

## Slot S4: Constitucional e Administrativo (30/11)

> [!note]- O que já treinei
> 30/11/2026, `/slot S4` parcial (lote P5, itens 1 a 10; itens 11 a 20 adiados) · **Log:** [[Questoes/Aula/2026-11-30]] · **Cadernos:** [[ERRO DIREITO CONSTITUCIONAL#30/11]], [[ERRO DIREITO ADMINISTRATIVO#30/11]]

> [!todo] Próxima sessão
> **30/11 (/slot S4 adiado na metade):** `/aula` nos headings que ficaram com erro na P5 — **[[P1 - Direito Administrativo#Formalização dos contratos (arts. 89 a 95)]]** (art. 95: entrega imediata dispensa contrato sem teto; verbal tem teto de R$ 10 mil/R$ 13.098,41), **[[P1 - Direito Administrativo#Duração e execução dos contratos (arts. 105 a 123)]]** (art. 106: contínuos e software até 5 anos iniciais), **[[P1 - Direito Constitucional#Dos Precatórios (art. 100 da CF/1988)]]** (3× RPV no art. 100 × 5× no ADCT 102; cessão afasta §§ 2º e 3º) e **[[P1 - Direito Constitucional#Jurisprudência: remédios constitucionais]]** (Tema 624: MI cabível, Judiciário só declara mora e manda o Executivo manifestar-se — trazer Tema 624 para a nota via `/triar-inbox`). Os itens **11 a 20** do S4 (reserva de plenário dispensa/confirmação, 25% aditivo `Q23`, ADPF 893 veto 15d, pagamentos arts. 141/145, legitimados súmula vinculante, EC 131/23 perda da nacionalidade, extinção `Q25`, SV 56 `Q23` e combinada ADCT+nulidade) e a leitura de **Poder Executivo (arts. 76 a 91)** (`/absorver-pdf`) ficam pendentes.

> [!info]- Desempenho (30/11, /slot S4 P5 — parcial 1–10)
> **6 de 10 (60%)** no lote P5: Direito Constitucional 4/6 (Súmula 430 recuperada sem chute, súmula vinculante 2/3 certa, SV 10, retomada art. 102 e extradição no chute certo; errou Tema 624 `106735526:Q24` e Precatórios art. 100) e Contratos Administrativos 2/4 (acertou garantias `107462548:Q19` e matriz de riscos; errou formalização art. 95 e duração contínua art. 106 `107462548:Q21`). **Calibração:** 0 ilusões de saber; 3 chutes certos (SV 10, retomada art. 102 da Lei 14.133, extradição) e todos os 4 erros vieram no chute (`?`). Antes (29/11 S4): 50/61 linhas.

## Direito Tributário (Sigilo bancário: LC 105/2001)

> [!note]- O que já treinei
> [[P2 - Direito Tributário#Sigilo bancário e acesso do Fisco (LC 105/2001)]] · **Log:** [[Questoes/Aula/2026-12-02]] · **Caderno:** [[ERRO DIREITO TRIBUTÁRIO#02/12]]

> [!todo] Próxima sessão
> **02/12 (/aula depois do /slot S3):** voltam em **03/12** as duas listas do art. 1º erradas na bateria P1 e acertadas na aula: **cartão de crédito está no rol (§ 1º, VI), factoring só obedece às normas (§ 2º)**; e o cadastro de cheques sem fundos e inadimplentes vai **só à proteção ao crédito** (§ 3º, II). Volta hoje ainda o sigilo do resultado dos exames do Fisco e a exclusão das operações do poder público do informe (art. 5º, § 3º). **Ainda sem item:** art. 3º (Judiciário; comissão de inquérito de servidor depende de autorização judicial), art. 4º (Legislativo e CPI, aprovação do Plenário), art. 9º (BACEN e CVM comunicam o MP em até 15 dias) e art. 10 (quebra fora das hipóteses: reclusão de 1 a 4 anos). Próximo lote no intermediário com esses artigos.

> [!info]- Desempenho (02/12, /slot S3 P1 + /aula lote 1)
> **Sigilo na bateria P1:** 3 de 5. Errou as duas questões de lista: factoring × cartão de crédito (`108013466:Q24`) e o § 3º com "varejistas" e o § 4º amplo (SEFAZ-MT 2026 Q45, chute). Acertou o exame pelo Fisco (art. 6º) e os dois pontos do informe (art. 5º, §§ 2º e 4º).
> **/aula lote 1:** **3 de 3**, duas certezas certas: rol × equiparação, proteção ao crédito e Banco Central com quebra em qualquer fase.
> **Padrão:** o erro é de **quem está em cada lista** do art. 1º, não do acesso pelo Fisco; frase ampla do § 4º é texto da lei, não pegadinha.

## Contabilidade Avançada (CPC 23 e Operações com Mercadorias)

> [!note]- O que já treinei
> [[P2 - Contabilidade Avançada e de Custos#- Políticas, erros e estimativas contábeis (CPC 23);]] e [[P2 - Contabilidade Avançada e de Custos#Operações com Mercadoria(CMV, RCM, Tributos, Frete, etc.)]] (03/12, `/slot S2`, lote P1) · **Log:** [[Questoes/Aula/2026-12-03]] · **Caderno:** [[ERRO CONTABILIDADE AVANÇADA#03/12]] · **Aula:** [[Claude - P2 - Contabilidade Avançada e de Custos]]

> [!todo] Próxima sessão
> **03/12 (/slot S2 P1):** fazer `/aula` curta na **ilusão de saber reincidente** de [[P2 - Contabilidade Avançada e de Custos#- Políticas, erros e estimativas contábeis (CPC 23);]] (dificuldade de separar política de estimativa → trata-se como **estimativa**, aplicação prospectiva; errou com `!` em 03/11 e 03/12) e nos 2 erros de [[P2 - Contabilidade Avançada e de Custos#Operações com Mercadoria(CMV, RCM, Tributos, Frete, etc.)]] (Conta Mista de Mercadorias: EI e Compras a débito, Vendas a crédito; devolução de vendas reintegra estoque pelo CMV e estorna tributos sobre vendas), confirmando sem chute descontos comercial × financeiro e frete FOB/CIF. Pendente no TEC: 15 q do *Caderno do slot* S2 (Bloco I — Base Conceitual, CPC 00, Escrituração e Regimes Contábeis).

> [!info]- Desempenho (03/12, /slot S2 P1)
> **12 de 15 (80%)** em bateria mista: **CPC 23** 7/8 (100% nas 6 questões reais FCC, incluindo cálculos de SEFAZ-CE 2026 e SEFAZ-MT 2026; 1 erro = ilusão de saber na zona cinzenta política × estimativa) e **Operações com Mercadorias** 5/7 (cálculos de SEFAZ-GO 2026 firmes; errou Conta Mista e estorno de tributos na devolução de vendas; 1 chute certo em descontos/frete). **Calibração da sessão:** certeza 2/3 (1 ilusão de saber), sem marca 9/10, chute 1/2 (1 acerto frágil). **Global (`aula-fila.py --calibracao`):** certeza 94% (1058/1116), sem marca 77% (2205/2833), chute 57% (545/951).

## Contabilidade Avançada (Balanço Patrimonial: conciliação, ARLP, depósitos judiciais e covenants)

> [!note]- O que já treinei
> [[P2 - Contabilidade Avançada e de Custos#Conciliação Bancária (NBC T 2.7 / ITG 2000)]], [[P2 - Contabilidade Avançada e de Custos#Ativo Não Circulante (ANC) — Estrutura dos 4 Subgrupos (art. 178, § 1º, II)]], [[P2 - Contabilidade Avançada e de Custos#Ativo Circulante (AC) — Critérios de Composição (art. 179, I)]], [[P2 - Contabilidade Avançada e de Custos#Depósitos Judiciais e Bloqueios Judiciais (BACENJUD)]] e [[P2 - Contabilidade Avançada e de Custos#Descumprimento de Cláusulas Contratuais (*Covenants*) e Perdão (*Waiver*) (CPC 26, itens 74 e 75)]] (08/12, `/slot S3` P3 e `/aula` lotes 8 a 11) · **Caderno:** [[ERRO CONTABILIDADE AVANÇADA#08/12]], [[ERRO CONTABILIDADE GERAL#08/12]] · **Aula:** [[Claude - P2 - Contabilidade Avançada e de Custos]]

> [!todo] Próxima sessão
> Voltar à **conciliação** num caso novo, sem pista (3 erros em 08/12; só o último lote saiu limpo): o que vai ao Razão é só o que o banco fez sozinho. Confirmar **depósito judicial** pelo prazo de levantamento (até 12 meses AC; indeterminado ARLP; nunca compensa com provisão) e **banco em liquidação extrajudicial** (ARLP), os dois que ele generalizou. Confirmar sem chute o **mútuo usual com coligada** (segue o prazo). Ainda sem item: [[P2 - Contabilidade Avançada e de Custos#Confronto Direto: Propriedade para Investimento × Imobilizado × Estoques]] (1 prova), refinanciamento (roll-over) em caso numérico e passivos operacionais no ciclo.

> [!info]- Desempenho (08/12, /aula lotes 8 a 11)
> **8 de 12 (67%)**: lote 8 2/3, lote 9 1/3, lote 10 3/3 (drill com pista no enunciado: não confirma), lote 11 2/3. Antes, na bateria `/slot S3` P3, 12 de 15 (erros: conciliação, usuários primários do RCPG e empréstimo a diretor). Certos: ARLP de partes relacionadas fora do negócio usual, mútuo usual (chute), ciclo operacional maior que o exercício (FCC SEFAZ-GO 2026), covenant quebrado com waiver posterior (corrigiu a ilusão de saber de 21/11). Padrões: **inverter os lados da conciliação** (3×) e **generalizar o caso do lote anterior** (depósito judicial "sempre" ARLP; depósito à vista "sempre" disponível). Sem ilusão de saber na sessão.

## Língua Inglesa

> [!note]- O que já treinei
> 12/12 (/slot S4, baterias P4 e P5; /aula lotes 1 a 4): [[P1 - Língua Inglesa#Cognatos verdadeiros, falsos cognatos (false friends) e vocabulário fiscal-econômico de base]], [[P1 - Língua Inglesa#Técnicas de interpretação de textos: contexto, sinônimos, skimming, scanning e padrão FGV (AFRFB 2023)]], [[P1 - Língua Inglesa#Vocabulário, sinônimos e equivalências FGV (PDF 1: 25 verbetes + 15 pares de prova)]] e 1 questão em Não verbais, Conjunções e Idioms · **Caderno:** [[ERRO LÍNGUA INGLESA]] (criado em 12/12) · **Aula:** [[Claude - P1 - Língua Inglesa]]

> [!todo] Próxima sessão
> **13/12, `/revisao`** nos conceitos de Cognatos que voltam, com `!` ou `?` em toda resposta: **duty = imposto aduaneiro** (reincidente: lido 2× como dívida; âncora *duty-free*), *enroll* = inscrever-se, *resume* = retomar e *taxing* = exaustivo (os dois últimos, chutes certos). Depois, `/aula` no quadro de **vocabulário-base fiscal-econômico** do mesmo heading (*allow*, *assessment*, *budget*, *bill*, *surveillance*, *sluggish*, *turmoil*, *boost*). Ainda sem treino: os outros falsos amigos do quadro (*alms*, *anthem*, *costume*, *notorious*, *prejudice*, *several*), Fatores pragmáticos e o Glossário de TI. Os pares *bond*, *cartoon*, *diversion*, *enroll*, *gratuity*, *idiom* e *resume* estão só no PDF 1 (p. 12–13), não na nota: entram pelo `/triar-inbox`.

> [!info]- Desempenho (12/12, /slot S4 e /aula)
> **21 de 30** (70%): S4 P4 6/11 e P5 4/6 (Interpretação 7/9, Cognatos 3/8); aula 2/3, 4/4, 2/3 e 3/3 (11/13). Padrão: **marcar a tradução "parecida" com o português** (duty → dívida, sensible → sensível, comprehensive → compreensivo, return → restituição, policy → lawsuit, taxing → rewarding, enroll → enrolar): 9 erros, 8 por desconhecimento e 1 por desatenção (*scolding* no objetivo do Text II). O que funcionou: o contraste duty imposto × duty dever e o quadro "a isca é o sentido do português" fecharam os lotes 2 a 4. Sem ilusão de saber; muitas respostas sem marca de confiança. As 6 questões de interpretação e vocabulário da FGV RFB 2023 (Q11, Q14 a Q17) já foram usadas; sobram Q12, Q13 e Q18.

## Legislação Tributária Federal (IPI: exportação)

> [!note]- O que já treinei
> [[P2 - Legislação Tributária Federal#IPI: imunidade na exportação, exportação sem saída e por conta e ordem (RIPI, arts. 18, § 2º, 19 e 19-A)]] (14/12, /aula, lotes 1 a 3, depois do /slot S2 P1 e P2 em IPI e IR: noções gerais) · **Caderno:** [[ERRO LEGISLAÇÃO TRIBUTÁRIA FEDERAL]] · **Aula:** [[Claude - P2 - Legislação Tributária Federal]]

> [!todo] Próxima sessão
> Abrir pela **`/revisao`**: em 15/12 a fila devolve 5 conceitos do heading (conta e ordem nas duas redações, comprador na exportação sem saída, moeda e usuário no País, destinos do § 3º). Depois, um lote curto só do **§ 3º do art. 19**, destino por destino, ainda sem item: loja franca (autorizada, em consignação), brinde de subsidiária ou coligada, missão diplomática (integrante estrangeiro), aeronáutico por encomenda estrangeira, aeronaves em admissão temporária e Defesa. Âncora: **o produto fica, o pé lá fora é o comprador ou o contratante**. Em seguida, `/aula` em [[P2 - Legislação Tributária Federal#IPI: momento de ocorrência do fato gerador (RIPI, art. 36)]] (comercial exportadora: FG retroage à nota do industrial) e o resto da lista do slot: [[P2 - Legislação Tributária Federal#IR: vedação ao confisco (CF, art. 150, IV)]], universalidade × generalidade, campo de incidência (NT × isento), disponibilidade e imunidades subjetivas.

> [!info]- Desempenho (14/12, /slot S2 e /aula)
> **/aula: 6 de 9** (L1 2/3, L2 2/3, L3 2/3, intermediário). Os 3 erros têm o mesmo padrão: **trocar o elemento estrangeiro por um nacional** (comprador sediado no Brasil; plataforma contratada por empresa do Brasil; "sem saída nunca é exportação"). Funcionou: separar **conta e ordem** (contrata, não vende → imune, 30 dias da contratação) de **venda à comercial exportadora** (vende → suspenso, 180 dias); "venda à trading não é conta e ordem" ficou dominado (volta em 21/12). **/slot S2:** P1 10/15 e P2 11/15 (21 de 30), só com questões geradas da nota (o cofre não tem questão real de IPI e IR geral). Calibração da aula: certeza 0 itens, sem marca 4/5, chute 2/4; nenhuma ilusão de saber.


## Direito Administrativo (Atos: desfazimento, classificação e vícios)

> [!note]- O que já treinei
> caderno do slot S4 de 14/12 (QuestFlow Bloco II FGV, turno 1/3, 8/15); /aula aberta em [[P1 - Direito Administrativo#Extinção: modalidades, autotutela e anulação]] e [[P1 - Direito Administrativo#Revogação e convalidação]] (lote 1 enviado, sem resposta; nada registrado) · **Pontos:** [[Questoes/Pontos/2026-12-14 DIREITO ADMINISTRATIVO - Bloco II - FGV (Fiscal 4.0) VINTEUM]] · **Caderno do TEC:** [[Questoes/Cadernos/Direito Administrativo/2026-12-14 DIREITO ADMINISTRATIVO - Bloco II - FGV (Fiscal 4.0) VINTEUM]]

> [!todo] Próxima sessão
> **14/12:** retomar a `/aula` no **desfazimento**, refazendo o lote 1 com outra redação: cassação × caducidade × contraposição (errou 2 no TEC), o que **não se revoga** (vinculado, exaurido, precluso) e anulação × revogação (quem, sobre que ato, ex tunc × ex nunc). Depois, os outros erros do caderno: ordem de serviço = ordinatório; licença = unilateral; finalidade × motivo no ato de polícia; desvio de finalidade (insanável) × agente de fato (competência, sanável). Turnos 2 e 3 do Bloco II (Q16 a Q40) no TEC.

> [!info]- Desempenho (14/12, caderno do slot S4)
> **8 de 15** no TEC (FGV): desfazimento 3/6, classificação 1/3, elementos 1/2, convalidação 0/1. Padrão FGV registrado no item 93 da Inteligência FGV: definição no enunciado pedindo o nome; distrator que soma categorias.

## Comércio Internacional (GATT e OMC)

> [!note]- O que já treinei
> 16/12 (/slot S3, bateria P3; /aula lotes 1 a 3): [[P2 - Comércio Internacional#Cláusula da nação mais favorecida (GATT, art. I)]], [[P2 - Comércio Internacional#Listas de concessões: tarifa consolidada × tarifa aplicada (GATT, art. II)]], [[P2 - Comércio Internacional#Tratamento nacional: produto similar, diretamente concorrente e regulamentos (GATT, art. III e nota interpretativa)]], [[P2 - Comércio Internacional#Integração regional e Cláusula de Habilitação: as exceções à nação mais favorecida (GATT, art. XXIV; Decisão de 1979)]], [[P2 - Comércio Internacional#Estrutura institucional e processo decisório da OMC (Acordo Constitutivo, arts. IV, VI, VIII e IX)]], [[P2 - Comércio Internacional#Do Bretton Woods ao GATT 1947: a OIC que não nasceu, o GATT como acordo e as rodadas de negociação]] e 1 questão em [[P2 - Comércio Internacional#Transparência, câmbio, subvenções e indústria nascente (GATT, arts. X, XV, XVI e XVIII)]] · **Caderno:** [[ERRO COMÉRCIO INTERNACIONAL]] (bloco `16/12`) · **Aula:** [[Claude - P2 - Comércio Internacional]]

> [!todo] Próxima sessão
> **17/12, `/revisao`** nos conceitos do GATT que voltam, em ângulo novo e com `!` ou `?`: **nação mais favorecida** (a vantagem pode ter sido dada a qualquer país; só os **membros** têm direito à extensão), **órgão máximo da OMC** = Conferência Ministerial, com o Conselho Geral só nos intervalos, **OIC** (a que não nasceu em Bretton Woods) e **barreiras vedadas pelo GATT** (errada na bateria e ainda sem aula). Junto, os 5 conceitos de teorias do comércio já vencidos (Smith, Ricardo e Krugman). Depois, `/aula` em [[P2 - Comércio Internacional#Restrições quantitativas: a proibição do art. XI e as exceções, inclusive balanço de pagamentos (GATT, arts. XI e XII)]], [[P2 - Comércio Internacional#Exceções gerais e de segurança (GATT, arts. XX e XXI)]] e [[P2 - Comércio Internacional#Conferências Ministeriais da OMC: de Singapura (1996) a Yaoundé (2026)]], nunca treinados. Também sem item: Marrakesh, Funções da OMC e Anexos (acordos multilaterais × plurilaterais).

> [!info]- Desempenho (16/12, /aula de GATT e OMC)
> **7 de 9** (78%): L1 2/3, L2 3/3, L3 2/3. Antes, no /slot S3 (P3), 8 de 15 na matéria e 3 de 8 em GATT e OMC. Padrão: **sujeito trocado** (2 na aula: "todos os países" no lugar de "todos os membros"; Conselho Geral no lugar da Conferência Ministerial). Na nação mais favorecida errou para os dois lados no mesmo dia: restrita demais na bateria, ampla demais na aula. Funcionou: separar "quem recebeu a vantagem" de "quem tem direito à extensão" e a linha do tempo do GATT à OMC. Nenhuma ilusão de saber; 7 de 9 sem marca de confiança. Causas não informadas. Acertos do mesmo dia: confirmar em outro.
