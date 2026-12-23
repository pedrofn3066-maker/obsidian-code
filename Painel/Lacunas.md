---
tipo: painel
---

# Lacunas

Onde estão as lacunas por bloco do QuestFlow (REGULAR FISCAL 4.0) da banca-alvo: desde 07/12/2026, **FGV**, com os blocos e o link por disciplina em [[#Dados do QuestFlow — banca FGV]]; a banca sai de `PY/banca_alvo.py` (`BANCA_ALVO = "FCC"` volta aos blocos de [[#Dados do QuestFlow]]) e nota do Diario com `banca` de outra banca fica de fora. O painel mostra o que você errou ou acertou com dúvida, dividido pelo total do bloco. Lê os contadores (`acertos_seguros`, `acertos_duvida`, `erros_desconhecimento`, `erros_desatencao`, `erros_confianca`) das notas de `Questoes/Diario` (ver [[Questoes/LEIA-ME|LEIA-ME]]). Nota sem nenhum contador maior que zero fica de fora, para caderno antigo não aparecer com lacuna 0%. **Não edite os números à mão:** se algo parecer errado, confira o frontmatter da nota de origem.

A disciplina do QuestFlow de cada nota sai do `materia` (tabela de equivalência no bloco JSON da banca-alvo; Legislação Tributária Estadual (193) e Municipal (194) da FGV não têm nota equivalente e só aparecem como blocos ainda não abertos). Só `Contabilidade Avançada e de Custos` é ambígua (disciplinas 136 e 192): nela, preencha `disciplina_qf` na nota. Para limitar o painel a algumas disciplinas, troque `"ativas": "todas"` desse bloco por uma lista de nomes. O `PY/plano-dia.py` e o `PY/qf-diario.py` leem o mesmo bloco de dados para mostrar até 3 linhas no [[Plano do dia]]: mantenha-o como JSON válido.

Requer **Enable JavaScript Queries** ativado nas configurações do Dataview.

```dataviewjs
// Painel de lacunas (01/12/2026). Fonte: frontmatter de Questoes/Diario + bloco JSON "Dados do QuestFlow" desta nota.
const F = "`".repeat(3);
const texto = await dv.io.load(dv.current().file.path);
// Banca-alvo (desde 07/12/2026): a mesma de PY/banca_alvo.py; o bloco JSON sem "banca" é o da FCC.
let BANCA = "FCC";
try { BANCA = (await dv.io.load("PY/banca_alvo.py")).match(/^BANCA_ALVO\s*=\s*"([^"]+)"/m)?.[1] || "FCC"; } catch (e) {}
let Q;
try {
  const blocos = texto.split(F + "json\n").slice(1).map((b) => JSON.parse(b.split("\n" + F)[0]));
  Q = blocos.find((b) => String(b.banca || "FCC").toUpperCase() === BANCA.toUpperCase()) || blocos[0];
} catch (e) { dv.paragraph("⚠️ Bloco JSON de Dados do QuestFlow inválido: " + e.message); return; }
dv.paragraph(`Banca: **${Q.banca || "FCC"}** (de \`PY/banca_alvo.py\`). Notas do Diario com \`banca\` de outra banca ficam de fora.`);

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
for (const d of DISC) if (!d.complemento) for (const m of d.materias) (porMateria[m] ??= []).push(d);
// disciplina da nota: disciplina_qf (nome ou id) manda; sem ele, a única disciplina do materia
const disciplina = (p) => {
  const dq = String(p.disciplina_qf ?? "").trim();
  if (dq) return DISC.find((d) => semAcento(d.nome) === semAcento(dq) || String(d.id) === dq) || "?";
  const c = porMateria[p.materia] || [];
  return c.length === 1 ? c[0] : c.length > 1 ? "?" : null;
};
const conta = (p) => [num(p.acertos_seguros), num(p.acertos_duvida), num(p.erros_desconhecimento), num(p.erros_desatencao), num(p.erros_confianca)];

const daBanca = (p) => { const b = String(p.banca ?? "").trim().toUpperCase(); return !b || b === BANCA.toUpperCase(); };
const notas = dv.pages('"Questoes/Diario"').array().filter(daBanca).map((p) => ({ p, d: disciplina(p) })).filter((x) => x.d);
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
- **Sem par no QuestFlow:** Administração e Governança Pública, Administração Geral (material sem blocos). Ficam só no Diario. A 193 (Legislação Tributária Estadual) saiu em 05/12/2026, com o arquivamento do RS. A 194 (Legislação Tributária Municipal) ficou de fora: não há matéria equivalente no cofre.
- **Bloco VII da 193 (FGV):** QuestFlow sem tema e sem prioridade; o caderno do TEC ("Legislação Tributária Estadual - Bloco VII - FGV (Fiscal 4.0)") mostra só 6 questões (5 de Legislação Tributária Federal, 1 de Direito Econômico), o que não confirma tema. Fica "(sem tema)"; conferir quando o QuestFlow atualizar.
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

## Dados do QuestFlow — banca FGV

Levantamento de 07/12/2026 no QuestFlow (REGULAR FISCAL 4.0, só banca FGV, nenhum bloco feito ainda). Mesmo formato do bloco FCC acima: `[bloco, tema, prioridade, questões]`. Desde 07/12/2026 é este o bloco que o painel, o `PY/plano-dia.py` e o `PY/qf-diario.py` leem (pela chave `"banca"`), com `materias` e `notas` copiados do bloco FCC (mesmos ids) e `"ativas": "todas"`. O QuestFlow não tem filtro por banca na URL: o link abre a disciplina e a FGV fica na sanfona "FGV" (em Contabilidade Geral, Auditoria e Fluência de Dados o rótulo é "BANCA FGV"). Reforma Tributária (135) e Adm Geral (1687) não têm grupo FGV. Tema do Bloco VII da 193 vem em branco no QuestFlow.

| Disciplina | Blocos | Questões | Link (aba FGV) |
|---|---|---|---|
| Português (131) | 10 | 400 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=131&qf_last_discipline=131&qf_view=questions) |
| Direito Administrativo (132) | 10 | 400 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=132&qf_last_discipline=132&qf_view=questions) |
| Direito Tributário (133) | 12 | 435 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=133&qf_last_discipline=133&qf_view=questions) |
| Direito Constitucional (134) | 10 | 400 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=134&qf_last_discipline=134&qf_view=questions) |
| Contabilidade Geral e Avançada (136) | 12 | 405 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=136&qf_last_discipline=136&qf_view=questions) |
| Auditoria Fiscal (137) | 9 | 316 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=137&qf_last_discipline=137&qf_view=questions) |
| Fluência de Dados (138) | 10 | 400 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=138&qf_last_discipline=138&qf_view=questions) |
| Raciocínio Lógico-Matemático (188) | 8 | 210 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=188&qf_last_discipline=188&qf_view=questions) |
| Estatística (189) | 8 | 210 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=189&qf_last_discipline=189&qf_view=questions) |
| Direito Civil (190) | 8 | 320 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=190&qf_last_discipline=190&qf_view=questions) |
| Direito Penal (191) | 6 | 220 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=191&qf_last_discipline=191&qf_view=questions) |
| Contabilidade de Custos (192) | 6 | 170 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=192&qf_last_discipline=192&qf_view=questions) |
| Legislação Tributária Estadual (193) | 8 | 135 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=193&qf_last_discipline=193&qf_view=questions) |
| Legislação Tributária Municipal (194) | 6 | 113 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=194&qf_last_discipline=194&qf_view=questions) |
| Economia (286) | 10 | 400 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=286&qf_last_discipline=286&qf_view=questions) |
| Matemática Financeira (287) | 6 | 115 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=287&qf_last_discipline=287&qf_view=questions) |
| Direito Empresarial (288) | 6 | 210 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=288&qf_last_discipline=288&qf_view=questions) |
| Direito Financeiro (AFO) (289) | 8 | 320 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=289&qf_last_discipline=289&qf_view=questions) |
| Tecnologia da Informação (290) | 10 | 385 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=290&qf_last_discipline=290&qf_view=questions) |
| Contabilidade Pública (291) | 8 | 305 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=291&qf_last_discipline=291&qf_view=questions) |
| Direito Previdenciário (2331) · Sprint | 5 | 200 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=435&qf_discipline=2331&qf_view=questions) |
| Legislação Tributária (2332) · Sprint | 10 | 355 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=435&qf_discipline=2332&qf_view=questions) |
| Comércio Internacional (2333) · Sprint | 10 | 385 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=435&qf_discipline=2333&qf_view=questions) |
| Legislação Aduaneira (2334) · Sprint | 9 | 305 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=435&qf_discipline=2334&qf_view=questions) |
| Língua Inglesa (2321) · Sprint | 6 | 180 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=435&qf_discipline=2321&qf_view=questions) |
| Administração Geral (2326) · Sprint | 10 | 395 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=435&qf_discipline=2326&qf_view=questions) |
| Administração Pública (2379) · Sprint | 5 | 200 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=435&qf_discipline=2379&qf_view=questions) |
| Direito Tributário (2330) · Sprint | 2 | 65 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=435&qf_discipline=2330&qf_view=questions) |
| Contabilidade Geral e Avançada (2328) · Sprint | 3 | 75 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=435&qf_discipline=2328&qf_view=questions) |
| Auditoria (2329) · Sprint | 1 | 30 | [abrir](https://vinteumconcursos.com.br/questflow/?qf_tracker=435&qf_discipline=2329&qf_view=questions) |

Total: 30 linhas, 8059 questões (5869 do REGULAR FISCAL 4.0; 2190 em 61 cadernos do Sprint AFRFB).

**Sprint AFRFB (cadastrado em 23/12/2026):** as linhas marcadas "Sprint" (`qf_tracker=435`) vêm de `inbox/RFB/Vinteum/sprint-afrfb.json`. Entraram as sete matérias que não tinham caderno FGV e seis cadernos com temas que os antigos não mostram (Tributário XI e XII, Contabilidade XII, Extra I e Extra II, Auditoria VIII). Estes ficam em disciplina própria, com "(Sprint)" no nome e `"complemento": true`, porque a numeração dos dois cursos não coincide. `"reveza": true`: quando as duas matérias dividem o slot, a vez é da que tem menos questões feitas (Português × Inglês, Administração Geral × Pública). Os demais cadernos do Sprint repetem temas e ficaram de fora.

**Prioridades (23/12/2026):** nos blocos do REGULAR FISCAL com o mesmo tema no Sprint, vale a prioridade do Sprint, feita para a RFB. Exceção: Auditoria IV (Amostragem) continua alta (o Sprint diz média), porque está em "Treinar primeiro" no [[Plano de ação RFB]]. Bloco sem tema equivalente manteve a sua. Bloco "Extra" está sem tema e sem prioridade no site e vai para o fim da fila. A ordem das linhas no JSON é a ordem de escolha dentro da mesma prioridade; desde 23/12/2026 ela segue a lacuna do Pedro, sem mudar a prioridade do VINTEUM: Previdenciário começa pelo III e pelo II, Comércio Internacional pelo V e pelo VII, Tributária Federal pelo II.

```json
{
  "banca": "FGV",
  "ativas": "todas",
  "levantado_em": "2026-12-07",
  "disciplinas": [
    {"id": 131, "nome": "Português", "reveza": true, "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=131&qf_last_discipline=131&qf_view=questions", "materias": ["Língua Portuguesa"], "notas": ["P1 - Língua Portuguesa"], "blocos": [
      ["I","Ortografia, Classes de Palavras 1 e Colocação Pronominal","media",40],
      ["II","Classes de Palavras 3 e Estrutura e Formação de Palavras","media",40],
      ["III","Semântica","media",40],
      ["IV","Sintaxe","media",40],
      ["V","Pontuação, Regência e Crase","baixa",40],
      ["VI","Concordância e Vozes Verbais","media",40],
      ["VII","Coerência, Coesão, Clareza e Correção","alta",40],
      ["VIII","Reescrita de Frases","media",40],
      ["IX","Linguagem e Tipologia Textual","alta",40],
      ["X","Interpretação de Textos","alta",40]
    ]},
    {"id": 132, "nome": "Direito Administrativo", "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=132&qf_last_discipline=132&qf_view=questions", "materias": ["Direito Administrativo"], "notas": ["P1 - Direito Administrativo"], "blocos": [
      ["I","Organização Administrativa e Regime Jurídico","baixa",40],
      ["II","Atos e Poderes Administrativos","baixa",40],
      ["III","Responsabilidade Civil e Controle","media",40],
      ["IV","Servidores Públicos e Processo Administrativo","media",40],
      ["V","Serviços Públicos e 3º Setor","baixa",40],
      ["VI","Licitações","alta",40],
      ["VII","Contratos Administrativos","alta",40],
      ["VIII","Improbidade e Anticorrupção","media",40],
      ["IX","LGPD e LAI","alta",40],
      ["X","Jurisprudência","alta",40]
    ]},
    {"id": 133, "nome": "Direito Tributário", "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=133&qf_last_discipline=133&qf_view=questions", "materias": ["Direito Tributário"], "notas": ["P2 - Direito Tributário"], "blocos": [
      ["I","Introdução e Tributos","alta",40],
      ["II","Limitações Constitucionais ao Poder de Tributar","alta",40],
      ["III","Competência Tributária e Repartição de Receitas","media",40],
      ["IV","Legislação Tributária e Obrigação Tributária","alta",40],
      ["V","Sujeição Passiva e Responsabilidade Tributária","alta",40],
      ["VI","Crédito Tributário: Lançamento e Suspensão","media",40],
      ["VII","Extinção e Exclusão do Crédito Tributário","alta",40],
      ["VIII","Garantias, Privilégios e Administração Tributária","media",40],
      ["IX","Impostos Federais","baixa",20],
      ["X","Impostos Estaduais","media",30],
      ["XI","Impostos Municipais","media",25],
      ["XII","Jurisprudência Tributária","alta",40]
    ]},
    {"id": 134, "nome": "Direito Constitucional", "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=134&qf_last_discipline=134&qf_view=questions", "materias": ["Direito Constitucional"], "notas": ["P1 - Direito Constitucional"], "blocos": [
      ["I","Direitos Fundamentais e Remédios Constitucionais","alta",40],
      ["II","Direitos Sociais, Nacionalidade e Direitos Políticos","alta",40],
      ["III","Organização do Estado e Administração Pública","alta",40],
      ["IV","Poder Legislativo","alta",40],
      ["V","Processo Legislativo e Poder Executivo","alta",40],
      ["VI","Poder Judiciário e Funções Essenciais à Justiça","media",40],
      ["VII","Sistema Tributário Nacional","media",40],
      ["VIII","Controle de Constitucionalidade","media",40],
      ["IX","Eficácia das Normas e Poder Constituinte","baixa",40],
      ["X","Jurisprudência Constitucional","alta",40]
    ]},
    {"id": 136, "nome": "Contabilidade Geral e Avançada", "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=136&qf_last_discipline=136&qf_view=questions", "materias": ["Contabilidade Geral", "Contabilidade Avançada e de Custos"], "notas": ["P1 - Contabilidade Geral", "P2 - Contabilidade Avançada e de Custos"], "blocos": [
      ["I","Base Conceitual, CPC 00, Escrituração e Regimes Contábeis","alta",35],
      ["II","Estoques","media",30],
      ["III","Disponibilidades, Imobilizado, Intangível e PCLD","alta",35],
      ["IV","Depreciação, Amortização e Impairment","media",30],
      ["V","Investimentos, MEP, Instrumentos Financeiros, Goodwill","alta",35],
      ["VI","Passivo Exigível e CPC 25","alta",35],
      ["VII","Patrimônio Líquido","media",30],
      ["VIII","Elaboração das Demonstrações, BP e DRE","alta",35],
      ["IX","DLPA, DMPL, DRA, Notas Explicativas","baixa",35],
      ["X","DFC e DVA","alta",35],
      ["XI","CPC 02, CPC 06 e CPC 07","media",35],
      ["XII","CPC 12, CPC 23, CPC 46 e CPC 47","alta",35]
    ]},
    {"id": 137, "nome": "Auditoria Fiscal", "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=137&qf_last_discipline=137&qf_view=questions", "materias": ["Auditoria"], "notas": ["P1 - Auditoria"], "blocos": [
      ["I","Normas do Auditor Independente e Planejamento","media",35],
      ["II","Materialidade, Relevância, Risco e Fraude e Erro","alta",35],
      ["III","Evidência, Testes e Procedimentos","alta",40],
      ["IV","Amostragem","alta",35],
      ["V","Documentação e Relatórios","alta",40],
      ["VI","Auditoria Interna","alta",35],
      ["VII","Testes em Áreas Específicas das Demonstrações","alta",30],
      ["VIII","Tópicos de Auditoria Fiscal (NFe e EFD)","media",36],
      ["Extra","Contingências, Partes Relacionadas, Eventos Subsequentes, Uso de Outros Profissionais","baixa",30]
    ]},
    {"id": 138, "nome": "Fluência de Dados", "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=138&qf_last_discipline=138&qf_view=questions", "materias": ["Fluência de Dados BD", "Fluência de Dados CD", "Fluência de Dados SGE-C", "Fluência de Dados SGE"], "notas": ["P2 - Fluência de Dados BD", "P2 - Fluência de Dados CD", "P2 - Fluência de Dados SGE-C", "P2 - Fluência de Dados SGE"], "blocos": [
      ["I","Ciência de Dados e Governança","baixa",40],
      ["II","Modelagem, Modelo Relacional e SGBD","media",40],
      ["III","Linguagem SQL","alta",40],
      ["IV","BI e Data Warehouse","media",40],
      ["V","NoSQL e Ferramentas de Análise de Dados","baixa",40],
      ["VI","Data Mining e Big Data","alta",40],
      ["VII","Inteligência Artificial","alta",40],
      ["VIII","Machine Learning","alta",40],
      ["IX","Python e Linguagem R","media",40],
      ["X","Segurança da Informação e LGPD","alta",40]
    ]},
    {"id": 188, "nome": "Raciocínio Lógico-Matemático", "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=188&qf_last_discipline=188&qf_view=questions", "materias": ["Raciocínio Lógico"], "notas": ["P1 - Raciocínio Lógico"], "blocos": [
      ["I","Tabelas Verdade, Tautologia, Contradição e Contingência, Equivalências Lógicas","media",25],
      ["II","Argumentos, Métodos Decorrentes da Tabela Verdade, Diagramas Lógicos","baixa",30],
      ["III","Raciocínio Crítico e Outras Questões de Lógica de Argumentação","alta",15],
      ["IV","Associação de Informações, Exercícios de Verdade/Mentira","baixa",30],
      ["V","Sequências de Números, Figuras, Letras e Palavras, Orientação no Plano, no Espaço e no Tempo","media",30],
      ["VI","Conjuntos, Números Inteiros, Racionais e Reais e suas Operações","media",30],
      ["VII","Grandezas Proporcionais, Regra de Três, Porcentagem","alta",25],
      ["VIII","Raciocínio Lógico em Problemas Aritméticos, Geométricos e Matriciais","alta",25]
    ]},
    {"id": 189, "nome": "Estatística", "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=189&qf_last_discipline=189&qf_view=questions", "materias": ["Estatística"], "notas": ["P1 - Estatística", "P2 - Estatística Aplicada"], "blocos": [
      ["I","Conceitos Iniciais e Medidas de Posição","alta",30],
      ["II","Medidas de Dispersão, Assimetria e outros","alta",25],
      ["III","Análise Combinatória e Probabilidade","alta",30],
      ["IV","Distribuições Discretas","media",25],
      ["V","Distribuições Contínuas","media",25],
      ["VI","Amostragem e Intervalos de Confiança","media",25],
      ["VII","Testes de Hipóteses","baixa",25],
      ["VIII","Correlação e Regressão Linear","baixa",25]
    ]},
    {"id": 190, "nome": "Direito Civil", "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=190&qf_last_discipline=190&qf_view=questions", "materias": ["Direito Civil"], "notas": ["P1 - Direito Civil"], "blocos": [
      ["I","Pessoas Naturais e Pessoas Jurídicas","alta",40],
      ["II","Negócio Jurídico, Prescrição e Decadência","alta",40],
      ["III","Bens e Responsabilidade Civil","media",40],
      ["IV","Direito das Obrigações","media",40],
      ["V","Contratos em Geral e Contratos em Espécie","alta",40],
      ["VI","Direito das Coisas (Posse e Propriedade)","media",40],
      ["VII","Direito de Família e Direito das Sucessões","alta",40],
      ["VIII","LINDB","alta",40]
    ]},
    {"id": 191, "nome": "Direito Penal", "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=191&qf_last_discipline=191&qf_view=questions", "materias": ["Penal"], "notas": ["P1 - Penal"], "blocos": [
      ["I","Crimes contra a Administração Pública - Parte 1","alta",40],
      ["II","Crimes contra a Administração Pública - Parte 2","media",40],
      ["III","Crimes contra a Ordem Tributária (Lei 8.137/90) e Abuso de Autoridade (Lei 13.869/19)","alta",30],
      ["IV","Crimes contra a Fé Pública e contra as Finanças Públicas","alta",40],
      ["V","Princípios e Aplicação da Lei Penal","media",35],
      ["VI","Teoria do Crime","alta",35]
    ]},
    {"id": 192, "nome": "Contabilidade de Custos", "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=192&qf_last_discipline=192&qf_view=questions", "materias": ["Contabilidade Avançada e de Custos"], "notas": ["P2 - Contabilidade Avançada e de Custos"], "blocos": [
      ["I","Definições e Classificação de Custos","alta",40],
      ["II","Custeio por Absorção, Departamentalização e Equivalente de Produção","alta",30],
      ["III","Materiais Diretos, Custeio Variável e Margem de Contribuição","alta",30],
      ["IV","Ponto de Equilíbrio e Margem de Segurança","alta",30],
      ["V","Custeio ABC, RKW e Tópicos Mesclados de Custos para Decisão","media",10],
      ["VI","Alavancagem, Custo Padrão e Comparação entre Sistemas","media",30]
    ]},
    {"id": 193, "nome": "Legislação Tributária Estadual", "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=193&qf_last_discipline=193&qf_view=questions", "materias": [], "notas": [], "blocos": [
      ["I","IPVA - Imposto sobre Veículos Automotores","media",12],
      ["II","ITCMD - Imposto sobre Transmissão Causa Mortis e Doação","alta",14],
      ["III","ICMS - Imposto sobre Circulação de Mercadorias e Serviços","alta",22],
      ["IV","Lei Complementar nº 87/1996 - Lei Kandir","alta",19],
      ["V","Lei Complementar nº 87/1996 - Lei Kandir","alta",6],
      ["VI","Lei Complementar nº 87/1996 - Lei Kandir","alta",7],
      ["VII","(sem tema)","",15],
      ["VIII","Lei Complementar nº 123/2006 - Simples Nacional","alta",40]
    ]},
    {"id": 194, "nome": "Legislação Tributária Municipal", "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=194&qf_last_discipline=194&qf_view=questions", "materias": [], "notas": [], "blocos": [
      ["I","IPTU (CF/1988)","alta",20],
      ["II","ITBI (CF/1988)","alta",20],
      ["III","ISS (CF/1988)","alta",5],
      ["IV","Lei Complementar nº 116/2003 (ISS)","alta",15],
      ["V","Lei Complementar nº 116/2003 (ISS)","alta",13],
      ["VI","Lei Complementar nº 123/2006 (Simples Nacional)","alta",40]
    ]},
    {"id": 286, "nome": "Economia", "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=286&qf_last_discipline=286&qf_view=questions", "materias": ["Macro Economia", "Micro e Finanças Públicas"], "notas": ["P1 - Macro Economia", "P1 - Micro e Finanças Públicas"], "blocos": [
      ["I","Conceitos Básicos, Demanda e Oferta, Elasticidades","media",40],
      ["II","Teoria do Consumidor e Produção","media",40],
      ["III","Custos e Estruturas de Mercado","alta",40],
      ["IV","Eficiência Econômica e Falhas de Mercado","baixa",40],
      ["V","Bem-Estar e Funções do Governo, Dívida Pública, NFSP e Tipos de Déficit Público e Federalismo Fiscal","alta",40],
      ["VI","Tributação e Incidência Tributária, Impacto da Carga Tributária sobre a Economia","alta",40],
      ["VII","Contas Nacionais e Balanço de Pagamentos","alta",40],
      ["VIII","Política Fiscal e Política Monetária, Moeda","media",40],
      ["IX","Economia Clássica, Modelo Keynesiano e Modelo IS-LM","baixa",40],
      ["X","Inflação e Regimes Cambiais","baixa",40]
    ]},
    {"id": 287, "nome": "Matemática Financeira", "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=287&qf_last_discipline=287&qf_view=questions", "materias": ["Matemática Financeira"], "notas": ["P2 - Matemática Financeira"], "blocos": [
      ["I","Juros Simples, Inflação, Juros Reais e Aparentes","media",20],
      ["II","Juros Compostos, Taxas Efetivas/Nominais/Equivalentes e Comparação entre Juros Simples e Compostos","alta",20],
      ["III","Equivalência de Capitais e Capitalização Contínua","baixa",15],
      ["IV","Descontos Simples e Compostos, Racional e Comercial","alta",20],
      ["V","Amortizações: SAC, Price, Sistema Misto e outras questões","alta",20],
      ["VI","Análise de Investimentos: VPL, TIR/TMA, Payback e outras questões","media",20]
    ]},
    {"id": 288, "nome": "Direito Empresarial", "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=288&qf_last_discipline=288&qf_view=questions", "materias": ["Direito Empresarial"], "notas": ["P1 - Direito Empresarial"], "blocos": [
      ["I","Teoria da Empresa, Empresário e Registro de Empresas","alta",40],
      ["II","Direito Societário, Classificação das Sociedades, Nome Empresarial, Sociedades Não Personificadas, Sociedade em Nome Coletivo, Sociedade Cooperativa","media",30],
      ["III","Sociedade Simples e Sociedade Limitada","baixa",30],
      ["IV","Sociedade Anônima e Operações Societárias","alta",40],
      ["V","Falência e Recuperação Judicial e Extrajudicial","alta",40],
      ["VI","Títulos de Crédito","baixa",30]
    ]},
    {"id": 289, "nome": "Direito Financeiro (AFO)", "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=289&qf_last_discipline=289&qf_view=questions", "materias": ["Direito Financeiro"], "notas": ["P1 - Direito Financeiro"], "blocos": [
      ["I","Introdução à AFO, Orçamento Público, Classificações e Princípios Orçamentários","alta",40],
      ["II","Instrumentos Orçamentários (PPA, LDO e LOA)","alta",40],
      ["III","Créditos Adicionais, Ciclo Orçamentário e Processo Orçamentário","baixa",40],
      ["IV","Receita Pública","alta",40],
      ["V","Classificação da Despesa e Estágios da Despesa Pública","media",40],
      ["VI","Dívida Pública, Despesas de Exercícios Anteriores e Suprimento de Fundos","media",40],
      ["VII","LRF: Disposições Preliminares, Planejamento, Receita e Despesa","alta",40],
      ["VIII","LRF: Transferências Voluntárias, Destinação de Recursos ao Setor Privado, Dívida Pública e Endividamento, Gestão Patrimonial e Transparência, Controle e Fiscalização","alta",40]
    ]},
    {"id": 290, "nome": "Tecnologia da Informação", "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=290&qf_last_discipline=290&qf_view=questions", "materias": ["Tecnologia da Informação"], "notas": ["P2 - Tecnologia da Informação"], "blocos": [
      ["I","Conceitos de Governança de TI e Planejamento Estratégico de TI","alta",40],
      ["II","Gerenciamento de Processos de Negócio, BPM, BPMN","media",40],
      ["III","PMBOK","alta",40],
      ["IV","COBIT 2019","media",40],
      ["V","ITIL 4","media",40],
      ["VI","CMMI 3.0 e MPS.BR 2023","baixa",25],
      ["VII","Metodologias de Desenvolvimento","alta",40],
      ["VIII","UML e Engenharia de Requisitos","baixa",40],
      ["IX","Testes de Software e Análise de Pontos de Função (APF)","baixa",40],
      ["X","Segurança da Informação","alta",40]
    ]},
    {"id": 291, "nome": "Contabilidade Pública", "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=14&qf_discipline=291&qf_last_discipline=291&qf_view=questions", "materias": ["CASP"], "notas": ["P2 - CASP"], "blocos": [
      ["I","Introdução à Contabilidade Aplicada ao Setor Público","alta",40],
      ["II","Aspectos Patrimoniais da Contabilidade Pública - Parte 01","alta",40],
      ["III","Aspectos Patrimoniais da Contabilidade Pública - Parte 02","alta",40],
      ["IV","Plano de Contas (PCASP)","baixa",30],
      ["V","Demonstrações Contábeis Aplicadas ao Setor Público - Parte 01","media",40],
      ["VI","Demonstrações Contábeis Aplicadas ao Setor Público - Parte 02","baixa",40],
      ["VII","Demonstrações Contábeis Aplicadas ao Setor Público - Parte 03","media",40],
      ["VIII","NBC TSP 34 - Custos no Setor Público","media",35]
    ]},
    {"id": 2331, "nome": "Direito Previdenciário", "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=435&qf_discipline=2331&qf_view=questions", "materias": ["Direito Previdenciário"], "notas": ["P2 - Direito Previdenciário"], "blocos": [
      ["III","Financiamento da Seguridade Social e salário de contribuição","alta",45],
      ["II","Regime Geral de Previdência Social: segurados e dependentes","alta",40],
      ["I","Seguridade Social: conceitos, origem e princípios","alta",40],
      ["II - Extra","(sem tema no site)","",40],
      ["IV","Responsabilidade solidária, isenções, parcelamentos e ilícitos previdenciários","media",35]
    ]},
    {"id": 2332, "nome": "Legislação Tributária", "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=435&qf_discipline=2332&qf_view=questions", "materias": ["Legislação Tributária Federal"], "notas": ["P2 - Legislação Tributária Federal"], "blocos": [
      ["II","Tributação das pessoas jurídicas (IRPJ)","alta",40],
      ["I","Princípios constitucionais do Imposto sobre a Renda e IRPF","alta",40],
      ["III","Imposto sobre Produtos Industrializados (IPI)","alta",40],
      ["IV","ITR e Imposto Seletivo (IS)","media",30],
      ["V","Imposto sobre Operações Financeiras (IOF)","baixa",30],
      ["VI","Contribuições sociais, PIS/Pasep e Cofins","alta",40],
      ["VII","CSLL e Cide-Combustíveis","media",40],
      ["VIII","Simples Nacional","media",40],
      ["IX","Contribuição Social sobre Bens e Serviços (CBS)","alta",30],
      ["X","Jurisprudência sobre tributos federais","baixa",25]
    ]},
    {"id": 2333, "nome": "Comércio Internacional", "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=435&qf_discipline=2333&qf_view=questions", "materias": ["Comércio Internacional"], "notas": ["P2 - Comércio Internacional"], "blocos": [
      ["V","Práticas Desleais de Comércio, Defesa Comercial e valoração aduaneira","alta",40],
      ["VII","Mercosul e Classificação aduaneira","alta",40],
      ["I","Teorias do comércio e sistema monetário internacional","alta",40],
      ["II","Integração econômica e sistemas preferenciais","alta",40],
      ["III","OMC: estrutura e funcionamento","media",35],
      ["IV","Acordos administrados pela OMC","media",35],
      ["VI","Políticas comerciais","media",35],
      ["VIII","Sistema administrativo e instituições intervenientes","media",40],
      ["IX","Contratos internacionais e INCOTERMS","media",40],
      ["X","Pagamentos, câmbio, seguros e controles","alta",40]
    ]},
    {"id": 2334, "nome": "Legislação Aduaneira", "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=435&qf_discipline=2334&qf_view=questions", "materias": ["Legislação Aduaneira"], "notas": ["P2 - Legislação Aduaneira"], "blocos": [
      ["I","Jurisdição aduaneira e Controle aduaneiro de veículos","media",30],
      ["II","Imposto de Importação","alta",35],
      ["III","Imposto de Exportação e demais tributos sobre o comércio exterior","alta",35],
      ["IV","Regimes aduaneiros especiais","alta",40],
      ["IV - Extra","(sem tema no site)","",30],
      ["V","Regimes aduaneiros aplicados em áreas especiais","media",40],
      ["VI","Controle aduaneiro de mercadorias","alta",40],
      ["VII","Infrações e Penalidades aduaneiras","baixa",30],
      ["VIII","Crédito tributário, Processo fiscal e Programas de conformidade","media",25]
    ]},
    {"id": 2321, "nome": "Língua Inglesa", "reveza": true, "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=435&qf_discipline=2321&qf_view=questions", "materias": ["Língua Inglesa"], "notas": ["P1 - Língua Inglesa"], "blocos": [
      ["I","Interpretação de textos – Parte 1","alta",30],
      ["II","Interpretação de textos – Parte 2","alta",30],
      ["III","Interpretação de textos – Parte 3","alta",30],
      ["IV","Interpretação de textos – Parte 4","alta",30],
      ["V","Interpretação de textos – Parte 5","alta",30],
      ["VI","Vocabulário","media",30]
    ]},
    {"id": 2326, "nome": "Administração Geral", "reveza": true, "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=435&qf_discipline=2326&qf_view=questions", "materias": ["Administração Geral"], "notas": ["P1 - Administração Geral"], "blocos": [
      ["I","Teorias da administração e Funções administrativas","media",40],
      ["II","Planejamento: conceitos e níveis","alta",40],
      ["III","Planejamento: diagnóstico, BSC e outras ferramentas","alta",40],
      ["IV","Organização, Direção e Liderança","alta",40],
      ["V","Comportamento organizacional, Controle e Governança corporativa","media",40],
      ["VI","Gestão de Pessoas","alta",40],
      ["VII","Gestão do desempenho e Gestão por competências","media",35],
      ["VIII","Gestão de Processos","baixa",40],
      ["IX","Gestão por Resultados e indicadores de desempenho","baixa",40],
      ["X","Gestão de Riscos","media",40]
    ]},
    {"id": 2379, "nome": "Administração Pública", "reveza": true, "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=435&qf_discipline=2379&qf_view=questions", "materias": ["Administração e Governança Pública"], "notas": ["P1 - Administração e Governança Pública"], "blocos": [
      ["I","Evolução da Administração Pública, participação e controle social","alta",40],
      ["II","Governança, gestão e planejamento no setor público","alta",40],
      ["III","Transparência e accountability","media",40],
      ["IV","Resultados, valor público e foco no usuário","media",40],
      ["V","Governo digital, serviços públicos e inovação","media",40]
    ]},
    {"id": 2330, "nome": "Direito Tributário (Sprint)", "complemento": true, "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=435&qf_discipline=2330&qf_view=questions", "materias": ["Direito Tributário"], "notas": ["P2 - Direito Tributário"], "blocos": [
      ["XI","Sigilo fiscal, Código de Defesa do Contribuinte e PAF","media",30],
      ["XII","Ilícito tributário e Ação Cautelar Fiscal","baixa",35]
    ]},
    {"id": 2328, "nome": "Contabilidade Geral e Avançada (Sprint)", "complemento": true, "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=435&qf_discipline=2328&qf_view=questions", "materias": ["Contabilidade Geral", "Contabilidade Avançada e de Custos"], "notas": ["P1 - Contabilidade Geral", "P2 - Contabilidade Avançada e de Custos"], "blocos": [
      ["XII","CPCs 15, 23, 31 e 46","alta",25],
      ["Extra I","SPED Contábil","baixa",25],
      ["Extra II","Análise das Demonstrações","media",25]
    ]},
    {"id": 2329, "nome": "Auditoria (Sprint)", "complemento": true, "url": "https://vinteumconcursos.com.br/questflow/?qf_tracker=435&qf_discipline=2329&qf_view=questions", "materias": ["Auditoria"], "notas": ["P1 - Auditoria"], "blocos": [
      ["VIII","Sigilo das operações de instituições financeiras (LC nº 105/2001)","baixa",30]
    ]}
  ]
}
```
