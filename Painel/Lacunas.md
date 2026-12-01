---
tipo: painel
---

# Lacunas

Onde estão as lacunas por bloco do QuestFlow (REGULAR FISCAL 4.0, banca FCC): o que você errou ou acertou com dúvida, dividido pelo total do bloco. Lê os contadores (`acertos_seguros`, `acertos_duvida`, `erros_desconhecimento`, `erros_desatencao`, `erros_confianca`) das notas de `Questoes/Diario` (ver [[Questoes/LEIA-ME|LEIA-ME]]). Nota sem nenhum contador maior que zero fica de fora, para caderno antigo não aparecer com lacuna 0%. **Não edite os números à mão:** se algo parecer errado, confira o frontmatter da nota de origem.

A disciplina do QuestFlow de cada nota sai do `materia` (tabela de equivalência em [[#Dados do QuestFlow]]). Só `Contabilidade Avançada e de Custos` é ambígua (disciplinas 136 e 192): nela, preencha `disciplina_qf` na nota. Para limitar o painel a algumas disciplinas, troque `"ativas": "todas"` por uma lista de nomes. O `PY/plano-dia.py` lê o mesmo bloco de dados para mostrar até 3 linhas no [[Plano do dia]]: mantenha-o como JSON válido.

Requer **Enable JavaScript Queries** ativado nas configurações do Dataview.

```dataviewjs
// Painel de lacunas (01/12/2026). Fonte: frontmatter de Questoes/Diario + bloco JSON "Dados do QuestFlow" desta nota.
const F = "`".repeat(3);
const texto = await dv.io.load(dv.current().file.path);
const bruto = texto.split(F + "json\n")[1]?.split("\n" + F)[0];
let Q;
try { Q = JSON.parse(bruto); } catch (e) { dv.paragraph("⚠️ Bloco JSON de Dados do QuestFlow inválido: " + e.message); return; }

const semAcento = (s) => String(s ?? "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().trim();
const num = (v) => { const n = Number(v); return Number.isFinite(n) ? n : 0; };
const romano = (s) => String(s ?? "").replace(/^\s*bloco\s+/i, "").trim().toUpperCase(); // "Bloco I" -> "I"
const ORDEM_PRI = { alta: 0, media: 1, baixa: 2 };
const pct = (x) => (x * 100).toFixed(1).replace(".", ",") + "%";
const selo = (taxa) => {
  const s = document.createElement("span"); // .nx-selo do painel.css; aqui é taxa de LACUNA (alto = ruim)
  s.className = "nx-selo " + (taxa > 0.4 ? "ruim" : taxa > 0.2 ? "medio" : "bom");
  s.textContent = pct(taxa);
  return s;
};

const DISC = Q.disciplinas.filter((d) => Q.ativas === "todas" || (Q.ativas || []).includes(d.nome));
const porMateria = {};
for (const d of DISC) for (const m of d.materias) (porMateria[m] ??= []).push(d);
// disciplina da nota: disciplina_qf (nome ou id) manda; sem ele, a única disciplina do materia
const disciplina = (p) => {
  const dq = String(p.disciplina_qf ?? "").trim();
  if (dq) return DISC.find((d) => semAcento(d.nome) === semAcento(dq) || String(d.id) === dq) || "?";
  const c = porMateria[p.materia] || [];
  return c.length === 1 ? c[0] : c.length > 1 ? "?" : null;
};
const conta = (p) => [num(p.acertos_seguros), num(p.acertos_duvida), num(p.erros_desconhecimento), num(p.erros_desatencao), num(p.erros_confianca)];

const notas = dv.pages('"Questoes/Diario"').array().map((p) => ({ p, d: disciplina(p) })).filter((x) => x.d);
const ambiguas = notas.filter((x) => x.d === "?" && (x.p.bloco_qf || conta(x.p).some((v) => v > 0))).map((x) => x.p.file.link);
const validas = notas.filter((x) => x.d !== "?");
const comContador = validas.filter((x) => conta(x.p).some((v) => v > 0));

// ① Ranking por disciplina e bloco
dv.header(2, "① Ranking de lacunas por bloco");
const agg = {};
for (const { p, d } of comContador) {
  const b = romano(p.bloco_qf) || "(sem bloco_qf)";
  const k = d.nome + "|" + b;
  agg[k] ??= { d, b, pri: p.prioridade_qf, total: 0, seg: 0, dub: 0, desc: 0, desat: 0, conf: 0, notas: [], aviso: [] };
  const a = agg[k], c = conta(p);
  a.total += num(p.total); a.seg += c[0]; a.dub += c[1]; a.desc += c[2]; a.desat += c[3]; a.conf += c[4];
  a.notas.push(p.file.link);
  if (c.reduce((x, y) => x + y, 0) !== num(p.total)) a.aviso.push(p.file.link);
  if (!a.pri && p.prioridade_qf) a.pri = p.prioridade_qf;
}
const linhas = Object.values(agg).map((a) => {
  const r = a.d.blocos.find((x) => x[0].toUpperCase() === a.b);
  const pri = semAcento(a.pri || (r ? r[2] : "")) || "—";
  return { a, r, pri, taxa: a.total ? (a.desc + a.desat + a.conf + a.dub) / a.total : 0 };
}).sort((x, y) => y.taxa - x.taxa || (ORDEM_PRI[x.pri] ?? 9) - (ORDEM_PRI[y.pri] ?? 9));
if (!linhas.length) {
  dv.paragraph("Ainda sem nota com contadores do QuestFlow. Assim que o primeiro bloco for registrado, ele aparece aqui.");
} else {
  dv.table(["Disciplina", "Bloco", "Tema", "Prioridade", "Questões", "Lacuna", "Desconh.", "Desat.", "Confiança", "Dúvida", "Notas"],
    linhas.map(({ a, r, pri, taxa }) => [a.d.nome, a.b, r ? r[1] : "—", pri, a.total, selo(taxa), a.desc, a.desat, a.conf, a.dub, a.notas]));
  const avisos = linhas.flatMap(({ a }) => a.aviso);
  if (avisos.length) dv.paragraph("⚠️ Contadores que não somam o `total`: " + avisos.join(", ") + ". Corrija a nota, não o painel.");
}
if (ambiguas.length) dv.paragraph("⚠️ Sem disciplina definida (preencha `disciplina_qf`): " + ambiguas.join(", "));

// ② Blocos ALTA ainda não abertos (sem nota com bloco_qf no Diario nem feito no QuestFlow)
dv.header(2, "② Blocos ALTA ainda não abertos");
const abertos = new Set(validas.filter((x) => x.p.bloco_qf).map((x) => x.d.nome + "|" + romano(x.p.bloco_qf)));
for (const d of DISC) for (const b of d.feitos_questflow || []) abertos.add(d.nome + "|" + b.toUpperCase());
const fechados = DISC.map((d) => {
  const f = d.blocos.filter((b) => b[2] === "alta" && !abertos.has(d.nome + "|" + b[0].toUpperCase()));
  return [d.nome, f.length, f.map((b) => b[0]).join(", "), f.reduce((s, b) => s + (b[3] || 0), 0)];
}).filter((r) => r[1] > 0).sort((x, y) => y[1] - x[1]);
if (fechados.length) dv.table(["Disciplina", "ALTA fechados", "Blocos", "Questões"], fechados);
else dv.paragraph("Todos os blocos ALTA já têm pelo menos uma nota.");

// ③ Soma por classe: falta de teoria × falta de atenção
dv.header(2, "③ Soma por classe");
const porD = {};
for (const { p, d } of comContador) {
  porD[d.nome] ??= [0, 0, 0, 0, 0];
  conta(p).forEach((v, i) => (porD[d.nome][i] += v));
}
const tot = Object.values(porD).reduce((s, c) => s.map((v, i) => v + c[i]), [0, 0, 0, 0, 0]);
const linhaClasse = (nome, c) => {
  const n = c.reduce((x, y) => x + y, 0), erros = c[2] + c[3] + c[4];
  return [nome, c[2], c[3], c[4], c[1], c[0], n, erros ? pct((c[2] + c[4]) / erros) : "—"];
};
dv.table(["Disciplina", "Desconhecimento", "Desatenção", "Confiança", "Acerto c/ dúvida", "Acerto seguro", "Questões", "Erro por teoria"],
  [...Object.entries(porD).sort().map(([k, c]) => linhaClasse(k, c)), linhaClasse("**Total**", tot)]);
```

## ④ Revisões vencidas hoje

Não se calcula aqui: a revisão do dia mora em [[Revisar hoje]] (lê a [[Fila de revisão por tópico]] e a [[Agenda de releitura]], com a escada de `PY/espacamento.py`).

## Pendências do levantamento

- **Reforma Tributária (135):** títulos dos blocos não lidos; a disciplina entra sem blocos até a nova leitura.
- **Divisões 1 para N (só afetam o caderno de erros e a nota de `MATERIAS/`, não este painel):** 136 Contabilidade Geral e Avançada, 138 Fluência de Dados, 286 Economia. Propostas no campo `pendente` de cada uma.
- **Sem par no QuestFlow:** Administração e Governança Pública, Administração Geral (material sem blocos), Estatuto dos Servidores do RS e a parte gaúcha da LTE. Ficam só no Diario. A 194 (Legislação Tributária Municipal) ficou de fora: não há matéria equivalente no cofre.
- **Finanças Públicas (P2):** o Diario tem cadernos com esse `materia`, mas o levantamento deixou em dúvida se vão para a 289 (AFO) ou a 286 (Economia). Até decidir, a nota precisa de `disciplina_qf`.

## Dados do QuestFlow

Levantamento de 01/12/2026 no QuestFlow (só banca FCC). Cada bloco é `[bloco, tema, prioridade, questões]`; `feitos_questflow` são blocos completos no QuestFlow que não passaram pelo Diario e contam como abertos.

```json
{
  "ativas": "todas",
  "disciplinas": [
    {"id": 133, "nome": "Direito Tributário", "materias": ["Direito Tributário"], "notas": ["P2 - Direito Tributário"], "pendente": "Bloco XII: 20 de 40 feitas no QuestFlow (07/09/2026), fora do Diario", "blocos": [
      ["I", "Introdução e Tributos", "alta", 35],
      ["II", "Limitações Constitucionais ao Poder de Tributar", "alta", 30],
      ["III", "Competência Tributária e Repartição de Receitas", "media", 30],
      ["IV", "Legislação Tributária e Obrigação Tributária", "alta", 40],
      ["V", "Sujeição Passiva e Responsabilidade Tributária", "alta", 30],
      ["VI", "Crédito Tributário: Lançamento e Suspensão", "alta", 35],
      ["VII", "Extinção e Exclusão do Crédito Tributário", "alta", 40],
      ["VIII", "Garantias, Privilégios e Administração Tributária", "media", 30],
      ["IX", "Impostos Federais", "baixa", 20],
      ["X", "Impostos Estaduais", "media", 30],
      ["XI", "Impostos Municipais", "baixa", 20],
      ["XII", "Jurisprudência Tributária", "alta", 40]
    ]},
    {"id": 135, "nome": "Reforma Tributária", "materias": ["Reforma Tributária"], "notas": ["P2 - Reforma Tributária"], "pendente": "títulos dos blocos não lidos (EC 132/2023: 145 q.; LC 214/2025: 48 q.; LC 227/2026: sem questões)", "blocos": [
    ]},
    {"id": 136, "nome": "Contabilidade Geral e Avançada", "materias": ["Contabilidade Geral", "Contabilidade Avançada e de Custos"], "notas": ["P1 - Contabilidade Geral", "P2 - Contabilidade Avançada e de Custos"], "pendente": "divisão Geral × Avançada por bloco a confirmar (proposta: I–VII Geral, VIII–XII Avançada)", "blocos": [
      ["I", "Base Conceitual, CPC 00, Escrituração e Regimes Contábeis", "alta", 30],
      ["II", "Estoques", "media", 30],
      ["III", "Disponibilidades, Imobilizado, Intangível e PCLD", "alta", 30],
      ["IV", "Depreciação, Amortização e Impairment", "alta", 30],
      ["V", "Investimentos, MEP, Instrumentos Financeiros, Goodwill", "alta", 30],
      ["VI", "Passivo Exigível e CPC 25", "alta", 30],
      ["VII", "Patrimônio Líquido", "baixa", 30],
      ["VIII", "Elaboração das Demonstrações, BP e DRE", "alta", 30],
      ["IX", "DLPA, DMPL, DRA, Notas Explicativas", "media", 25],
      ["X", "DFC e DVA", "alta", 30],
      ["XI", "CPC 02, 06 e 07", "media", 25],
      ["XII", "CPC 12, 23, 46 e 47", "alta", 25]
    ]},
    {"id": 192, "nome": "Contabilidade de Custos", "materias": ["Contabilidade Avançada e de Custos"], "notas": ["P2 - Contabilidade Avançada e de Custos"], "feitos_questflow": ["I"], "blocos": [
      ["I", "Definições e Classificação de Custos", "alta", 20],
      ["II", "Custeio por Absorção, Departamentalização, Equivalente de Produção", "alta", 30],
      ["III", "Materiais Diretos, Custeio Variável, Margem de Contribuição", "alta", 30],
      ["IV", "Ponto de Equilíbrio e Margem de Segurança", "alta", 30],
      ["V", "Custeio ABC, RKW e Custos para Decisão", "media", 10],
      ["VI", "Alavancagem, Custo Padrão e Comparação entre Sistemas", "media", 10]
    ]},
    {"id": 193, "nome": "Legislação Tributária Estadual", "materias": ["Legislação Tributária Estadual (RS)"], "notas": ["P2 - Legislação Tributária Estadual (RS)"], "feitos_questflow": ["III"], "pendente": "só a parte nacional; Bloco VII sem título nem prioridade no site", "blocos": [
      ["I", "IPVA", "media", 13],
      ["II", "ITCMD", "alta", 12],
      ["III", "ICMS", "alta", 25],
      ["IV", "LC 87/1996 (Lei Kandir), parte 1", "alta", 25],
      ["V", "LC 87/1996, parte 2", "alta", 20],
      ["VI", "LC 87/1996, parte 3", "alta", 20],
      ["VII", "(sem título no site)", "", 35],
      ["VIII", "LC 123/2006 (Simples Nacional)", "alta", 40]
    ]},
    {"id": 131, "nome": "Português", "materias": ["Língua Portuguesa"], "notas": ["P1 - Língua Portuguesa"], "blocos": [
      ["I", "Ortografia, Classes de Palavras 1 e Colocação Pronominal", "media", 40],
      ["II", "Classes de Palavras 3 e Estrutura e Formação de Palavras", "media", 40],
      ["III", "Semântica", "media", 40],
      ["IV", "Sintaxe", "media", 40],
      ["V", "Pontuação, Regência e Crase", "media", 40],
      ["VI", "Concordância e Vozes Verbais", "media", 40],
      ["VII", "Coerência, Coesão, Clareza e Correção", "alta", 40],
      ["VIII", "Reescrita de Frases", "alta", 40],
      ["IX", "Linguagem e Tipologia Textual", "alta", 40],
      ["X", "Interpretação de Textos", "alta", 40]
    ]},
    {"id": 132, "nome": "Direito Administrativo", "materias": ["Direito Administrativo"], "notas": ["P1 - Direito Administrativo"], "blocos": [
      ["I", "Organização Administrativa e Regime Jurídico", "media", 40],
      ["II", "Atos e Poderes Administrativos", "alta", 40],
      ["III", "Responsabilidade Civil e Controle", "baixa", 40],
      ["IV", "Servidores Públicos e Processo Administrativo", "alta", 40],
      ["V", "Serviços Públicos e 3º Setor", "alta", 40],
      ["VI", "Licitações", "alta", 40],
      ["VII", "Contratos Administrativos", "media", 40],
      ["VIII", "Improbidade e Anticorrupção", "alta", 40],
      ["IX", "LGPD e LAI", "alta", 40],
      ["X", "Jurisprudência", "alta", 40]
    ]},
    {"id": 134, "nome": "Direito Constitucional", "materias": ["Direito Constitucional"], "notas": ["P1 - Direito Constitucional"], "blocos": [
      ["I", "Direitos Fundamentais e Remédios Constitucionais", "alta", 40],
      ["II", "Direitos Sociais, Nacionalidade e Direitos Políticos", "media", 40],
      ["III", "Organização do Estado e Administração Pública", "alta", 40],
      ["IV", "Poder Legislativo", "media", 30],
      ["V", "Processo Legislativo e Poder Executivo", "alta", 40],
      ["VI", "Poder Judiciário e Funções Essenciais à Justiça", "alta", 40],
      ["VII", "Sistema Tributário Nacional", "media", 40],
      ["VIII", "Controle de Constitucionalidade", "alta", 40],
      ["IX", "Eficácia das Normas e Poder Constituinte", "baixa", 25],
      ["X", "Jurisprudência Constitucional", "alta", 40]
    ]},
    {"id": 137, "nome": "Auditoria Fiscal", "materias": ["Auditoria"], "notas": ["P1 - Auditoria"], "blocos": [
      ["I", "Normas do Auditor Independente e Planejamento", "alta", 35],
      ["II", "Materialidade, Relevância, Risco, Fraude e Erro", "alta", 25],
      ["III", "Evidência, Testes e Procedimentos", "alta", 30],
      ["IV", "Amostragem", "alta", 25],
      ["V", "Documentação e Relatórios", "media", 25],
      ["VI", "Auditoria Interna", "alta", 30],
      ["VII", "Testes em Áreas Específicas das Demonstrações", "alta", 25],
      ["VIII", "Tópicos de Auditoria Fiscal (NFe e EFD)", "media", 35],
      ["EXTRA", "Contingências, Partes Relacionadas, Eventos Subsequentes, Uso de Outros Profissionais", "baixa", 20]
    ]},
    {"id": 138, "nome": "Fluência de Dados", "materias": ["Fluência de Dados BD", "Fluência de Dados CD", "Fluência de Dados SGE-C", "Fluência de Dados SGE"], "notas": ["P2 - Fluência de Dados BD", "P2 - Fluência de Dados CD", "P2 - Fluência de Dados SGE-C", "P2 - Fluência de Dados SGE"], "pendente": "divisão BD/CD/SGE-C por bloco a confirmar (proposta: BD II–V, CD VI–IX, SGE-C I e X)", "blocos": [
      ["I", "Ciência de Dados e Governança", "media", 10],
      ["II", "Modelagem, Modelo Relacional e SGBD", "alta", 40],
      ["III", "Linguagem SQL", "alta", 40],
      ["IV", "BI e Data Warehouse", "alta", 40],
      ["V", "NoSQL e Ferramentas de Análise de Dados", "media", 25],
      ["VI", "Data Mining e Big Data", "alta", 30],
      ["VII", "Inteligência Artificial", "alta", 25],
      ["VIII", "Machine Learning", "alta", 25],
      ["IX", "Python e Linguagem R", "baixa", 40],
      ["X", "Segurança da Informação e LGPD", "alta", 40]
    ]},
    {"id": 188, "nome": "Raciocínio Lógico-Matemático", "materias": ["Raciocínio Lógico"], "notas": ["P1 - Raciocínio Lógico"], "blocos": [
      ["I", "Tabelas Verdade, Tautologia, Contradição, Contingência, Equivalências", "alta", 20],
      ["II", "Argumentos, Métodos Decorrentes da Tabela Verdade, Diagramas Lógicos", "media", 25],
      ["III", "Raciocínio Crítico e Lógica de Argumentação", "alta", 20],
      ["IV", "Associação de Informações, Verdade e Mentira", "alta", 25],
      ["V", "Sequências, Orientação no Plano, no Espaço e no Tempo", "alta", 25],
      ["VI", "Conjuntos e Números Inteiros, Racionais e Reais", "media", 30],
      ["VII", "Grandezas Proporcionais, Regra de Três, Porcentagem", "alta", 30],
      ["VIII", "Problemas Aritméticos, Geométricos e Matriciais", "media", 25]
    ]},
    {"id": 189, "nome": "Estatística", "materias": ["Estatística"], "notas": ["P1 - Estatística", "P2 - Estatística Aplicada"], "blocos": [
      ["I", "Conceitos Iniciais e Medidas de Posição", "alta", 30],
      ["II", "Medidas de Dispersão, Assimetria e outros", "media", 25],
      ["III", "Análise Combinatória e Probabilidade", "alta", 25],
      ["IV", "Distribuições Discretas", "media", 25],
      ["V", "Distribuições Contínuas", "media", 25],
      ["VI", "Amostragem e Intervalos de Confiança", "alta", 25],
      ["VII", "Testes de Hipóteses", "media", 25],
      ["VIII", "Correlação e Regressão Linear", "alta", 25]
    ]},
    {"id": 190, "nome": "Direito Civil", "materias": ["Direito Civil"], "notas": ["P1 - Direito Civil"], "blocos": [
      ["I", "Pessoas Naturais e Pessoas Jurídicas", "alta", 40],
      ["II", "Negócio Jurídico, Prescrição e Decadência", "alta", 40],
      ["III", "Bens e Responsabilidade Civil", "media", 40],
      ["IV", "Direito das Obrigações", "media", 40],
      ["V", "Contratos em Geral e em Espécie", "alta", 40],
      ["VI", "Direito das Coisas (Posse e Propriedade)", "media", 40],
      ["VII", "Direito de Família e Sucessões", "alta", 40],
      ["VIII", "LINDB", "alta", 40]
    ]},
    {"id": 191, "nome": "Direito Penal", "materias": ["Penal"], "notas": ["P1 - Penal"], "blocos": [
      ["I", "Crimes contra a Administração Pública, parte 1", "alta", 40],
      ["II", "Crimes contra a Administração Pública, parte 2", "media", 40],
      ["III", "Crimes contra a Ordem Tributária (Lei 8.137/90) e Abuso de Autoridade (Lei 13.869/19)", "alta", 40],
      ["IV", "Crimes contra a Fé Pública e contra as Finanças Públicas", "alta", 30],
      ["V", "Princípios e Aplicação da Lei Penal", "media", 20],
      ["VI", "Teoria do Crime", "alta", 30]
    ]},
    {"id": 286, "nome": "Economia", "materias": ["Macro Economia", "Micro e Finanças Públicas"], "notas": ["P1 - Macro Economia", "P1 - Micro e Finanças Públicas"], "feitos_questflow": ["I"], "pendente": "divisão Micro × Macro por bloco a confirmar (proposta: Micro I–VI, Macro VII–X)", "blocos": [
      ["I", "Conceitos Básicos, Demanda e Oferta, Elasticidades", "alta", 20],
      ["II", "Teoria do Consumidor e Produção", "media", 20],
      ["III", "Custos e Estruturas de Mercado", "alta", 25],
      ["IV", "Eficiência Econômica e Falhas de Mercado", "media", 30],
      ["V", "Bem-Estar, Funções do Governo, Dívida Pública, NFSP, Déficit, Federalismo Fiscal", "alta", 35],
      ["VI", "Tributação e Incidência Tributária", "alta", 35],
      ["VII", "Contas Nacionais e Balanço de Pagamentos", "alta", 20],
      ["VIII", "Política Fiscal, Política Monetária e Moeda", "media", 25],
      ["IX", "Economia Clássica, Modelo Keynesiano e IS-LM", "media", 20],
      ["X", "Inflação e Regimes Cambiais", "baixa", 20]
    ]},
    {"id": 287, "nome": "Matemática Financeira", "materias": ["Matemática Financeira"], "notas": ["P2 - Matemática Financeira"], "blocos": [
      ["I", "Juros simples, inflação, juros reais e aparentes", "media", 20],
      ["II", "Juros compostos, taxas efetivas, nominais e equivalentes", "alta", 20],
      ["III", "Equivalência de Capitais e Capitalização Contínua", "baixa", 15],
      ["IV", "Descontos simples e compostos", "alta", 20],
      ["V", "Amortizações: SAC, Price, sistema misto", "alta", 20],
      ["VI", "Análise de Investimentos: VPL, TIR/TMA, Payback", "media", 15]
    ]},
    {"id": 288, "nome": "Direito Empresarial", "materias": ["Direito Empresarial"], "notas": ["P1 - Direito Empresarial"], "blocos": [
      ["I", "Teoria da Empresa, Empresário e Registro de Empresas", "alta", 30],
      ["II", "Direito Societário, Classificação, Nome Empresarial, Sociedades Não Personificadas", "media", 15],
      ["III", "Sociedade Simples e Sociedade Limitada", "baixa", 15],
      ["IV", "Sociedade Anônima e Operações Societárias", "alta", 20],
      ["V", "Falência e Recuperação Judicial e Extrajudicial", "alta", 20],
      ["VI", "Títulos de Crédito", "baixa", 20]
    ]},
    {"id": 289, "nome": "Direito Financeiro (AFO)", "materias": ["Direito Financeiro"], "notas": ["P1 - Direito Financeiro"], "blocos": [
      ["I", "Introdução à AFO, Orçamento Público, Classificações e Princípios", "alta", 40],
      ["II", "Instrumentos Orçamentários (PPA, LDO e LOA)", "alta", 40],
      ["III", "Créditos Adicionais, Ciclo e Processo Orçamentário", "baixa", 40],
      ["IV", "Receita Pública", "alta", 40],
      ["V", "Classificação da Despesa e Estágios da Despesa", "media", 40],
      ["VI", "Dívida Pública, Despesas de Exercícios Anteriores, Suprimento de Fundos", "media", 40],
      ["VII", "LRF: Disposições Preliminares, Planejamento, Receita e Despesa", "alta", 40],
      ["VIII", "LRF: Transferências, Dívida, Gestão Patrimonial, Transparência, Controle", "alta", 40]
    ]},
    {"id": 290, "nome": "Tecnologia da Informação", "materias": ["Tecnologia da Informação"], "notas": ["P2 - Tecnologia da Informação"], "blocos": [
      ["I", "Governança de TI e Planejamento Estratégico de TI", "alta", 30],
      ["II", "Gerenciamento de Processos de Negócio, BPM, BPMN", "media", 35],
      ["III", "PMBOK", "alta", 40],
      ["IV", "COBIT 2019", "media", 35],
      ["V", "ITIL 4", "media", 40],
      ["VI", "CMMI 3.0 e MPS.BR 2023", "baixa", 35],
      ["VII", "Metodologias de Desenvolvimento", "alta", 40],
      ["VIII", "UML e Engenharia de Requisitos", "baixa", 25],
      ["IX", "Testes de Software e Análise de Pontos de Função", "baixa", 35],
      ["X", "Segurança da Informação", "alta", 40]
    ]},
    {"id": 291, "nome": "Contabilidade Pública", "materias": ["CASP"], "notas": ["P2 - CASP"], "blocos": [
      ["I", "Introdução à Contabilidade Aplicada ao Setor Público", "alta", 30],
      ["II", "Aspectos Patrimoniais, parte 1", "alta", 40],
      ["III", "Aspectos Patrimoniais, parte 2", "alta", 40],
      ["IV", "Plano de Contas (PCASP)", "baixa", 25],
      ["V", "Demonstrações Contábeis no Setor Público, parte 1", "media", 40],
      ["VI", "Demonstrações Contábeis no Setor Público, parte 2", "baixa", 40],
      ["VII", "Demonstrações Contábeis no Setor Público, parte 3", "media", 40],
      ["VIII", "NBC TSP 34, Custos no Setor Público", "media", 15]
    ]}
  ]
}
```
