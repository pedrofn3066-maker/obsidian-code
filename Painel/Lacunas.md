---
tipo: painel
---

# Lacunas

Onde estão as lacunas por bloco do QuestFlow: o que você errou ou acertou com dúvida, dividido pelo total do bloco. Lê os contadores (`acertos_seguros`, `acertos_duvida`, `erros_desconhecimento`, `erros_desatencao`) das notas de `Questoes/Diario` (ver [[Questoes/LEIA-ME|LEIA-ME]]). Nota sem nenhum contador maior que zero fica de fora, para caderno antigo não aparecer com lacuna 0%. **Não edite os números à mão:** se algo parecer errado, confira o frontmatter da nota de origem.

Escopo inicial: Direito Tributário. Para ampliar, acrescente a matéria em `MATERIAS_QF` e a tabela dela em `BLOCOS_QF`, no topo do código. O `PY/plano-dia.py` lê essas duas listas daqui para mostrar os 3 piores blocos no [[Plano do dia]]: mantenha uma linha por bloco, no formato `["I", "Tema", "alta", 35]`.

Requer **Enable JavaScript Queries** ativado nas configurações do Dataview.

```dataviewjs
// Painel de lacunas (Fase 1, 01/12/2026). Fonte: frontmatter de Questoes/Diario. Campo ausente = 0.
const MATERIAS_QF = ["Direito Tributário"];

// Blocos FCC do QuestFlow (REGULAR FISCAL 4.0). Questões = tamanho do caderno no TEC.
const BLOCOS_QF = {
  "Direito Tributário": [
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
    ["XII", "Jurisprudência Tributária", "a confirmar", null],
  ],
};

const num = (v) => { const n = Number(v); return Number.isFinite(n) ? n : 0; };
const semAcento = (s) => String(s ?? "").normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase().trim();
const romano = (s) => String(s ?? "").replace(/^\s*bloco\s+/i, "").trim().toUpperCase(); // "Bloco I" -> "I"
const ref = (mat, b) => (BLOCOS_QF[mat] || []).find((r) => r[0] === b);
const ORDEM_PRI = { alta: 0, media: 1, baixa: 2 };
const pct = (x) => (x * 100).toFixed(1).replace(".", ",") + "%";
const selo = (taxa) => {
  const s = document.createElement("span"); // .nx-selo do painel.css; aqui é taxa de LACUNA (alto = ruim)
  s.className = "nx-selo " + (taxa > 0.4 ? "ruim" : taxa > 0.2 ? "medio" : "bom");
  s.textContent = pct(taxa);
  return s;
};

const notas = dv.pages('"Questoes/Diario"').where((p) => MATERIAS_QF.includes(p.materia));
const comContador = notas.where((p) =>
  num(p.acertos_seguros) + num(p.acertos_duvida) + num(p.erros_desconhecimento) + num(p.erros_desatencao) > 0);

// ① Ranking por matéria e bloco do QuestFlow
dv.header(2, "① Ranking de lacunas por bloco");
const agg = {};
for (const p of comContador) {
  const b = romano(p.bloco_qf) || "(sem bloco_qf)";
  const k = p.materia + "|" + b;
  agg[k] ??= { mat: p.materia, b, pri: p.prioridade_qf, total: 0, seg: 0, dub: 0, desc: 0, desat: 0, notas: [], aviso: [] };
  const a = agg[k];
  const c = [num(p.acertos_seguros), num(p.acertos_duvida), num(p.erros_desconhecimento), num(p.erros_desatencao)];
  a.total += num(p.total); a.seg += c[0]; a.dub += c[1]; a.desc += c[2]; a.desat += c[3];
  a.notas.push(p.file.link);
  if (c.reduce((x, y) => x + y, 0) !== num(p.total)) a.aviso.push(p.file.link);
  if (!a.pri && p.prioridade_qf) a.pri = p.prioridade_qf;
}
const linhas = Object.values(agg).map((a) => {
  const r = ref(a.mat, a.b);
  const pri = semAcento(a.pri || (r ? r[2] : "")) || "—";
  const taxa = a.total ? (a.desc + a.desat + a.dub) / a.total : 0;
  return { a, r, pri, taxa };
}).sort((x, y) => y.taxa - x.taxa || (ORDEM_PRI[x.pri] ?? 9) - (ORDEM_PRI[y.pri] ?? 9));
if (!linhas.length) {
  dv.paragraph("Ainda sem nota com contadores do QuestFlow. Assim que o primeiro bloco for registrado, ele aparece aqui.");
} else {
  dv.table(["Matéria", "Bloco", "Tema", "Prioridade", "Questões", "Lacuna", "Desconh.", "Desat.", "Dúvida", "Notas"],
    linhas.map(({ a, r, pri, taxa }) => [a.mat, a.b, r ? r[1] : "—", pri, a.total, selo(taxa),
      a.desc, a.desat, a.dub, a.notas]));
  const avisos = linhas.flatMap(({ a }) => a.aviso);
  if (avisos.length) dv.paragraph("⚠️ Contadores que não somam o `total`: " + avisos.join(", ") + ". Corrija a nota, não o painel.");
}

// ② Blocos de prioridade ALTA ainda não abertos
dv.header(2, "② Blocos ALTA ainda não abertos");
const abertos = new Set(notas.where((p) => p.bloco_qf).array().map((p) => p.materia + "|" + romano(p.bloco_qf)));
const fechados = [];
for (const mat of MATERIAS_QF)
  for (const [b, tema, pri, q] of BLOCOS_QF[mat] || [])
    if (pri === "alta" && !abertos.has(mat + "|" + b)) fechados.push([mat, "Bloco " + b, tema, q]);
if (fechados.length) dv.table(["Matéria", "Bloco", "Tema", "Questões"], fechados);
else dv.paragraph("Todos os blocos ALTA já têm pelo menos uma nota.");

// ③ Soma por classe: falta de teoria × falta de atenção
dv.header(2, "③ Soma por classe");
const soma = (k) => comContador.array().reduce((s, p) => s + num(p[k]), 0);
const classes = [
  ["Erro por desconhecimento (falta de teoria)", soma("erros_desconhecimento")],
  ["Erro por desatenção (leitura)", soma("erros_desatencao")],
  ["Acerto com dúvida", soma("acertos_duvida")],
  ["Acerto seguro", soma("acertos_seguros")],
];
const tot = classes.reduce((s, c) => s + c[1], 0);
dv.table(["Classe", "Questões", "%"], classes.map(([n, v]) => [n, v, tot ? pct(v / tot) : "—"]));
```

## ④ Revisões vencidas hoje

Não se calcula aqui: a revisão do dia mora em [[Revisar hoje]] (lê a [[Fila de revisão por tópico]] e a [[Agenda de releitura]], com a escada de `PY/espacamento.py`).
