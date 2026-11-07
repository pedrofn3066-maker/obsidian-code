---
tipo: painel
cssclasses:
  - inicio
atualizado: 2026-11-06
---

# 00 INÍCIO

Foco: **SEFAZ-RS (FCC)**, edital pendente. Sentar, abrir esta nota e seguir a ordem. Nada além do que está aqui precisa ser aberto durante o estudo.

<div class="botoes-painel"><a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=planodia01">📅 Plano do dia</a> <a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=s1ontem01">🧠 Revisão de ontem</a> <a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=fechasemana01">📊 Fechamento da semana</a> <a class="botao" href="https://claude.ai/artifact/6Gf6nFPVSjm5NCjZu71nfA">📈 Progresso: leitura e tempo</a></div>

```dataviewjs
// Cards do topo (06/11/2026): lê Questoes/Diario e a linha "Hoje" do Painel/Fila de revisão por tópico.
const iso = (d) => d.toFormat ? d.toFormat("yyyy-MM-dd") : String(d).slice(0, 10);
const hojeD = dv.date("today");
const hoje = iso(hojeD);
const cad = dv.pages('"Questoes/Diario"').where((p) => p.tipo === "caderno" && p.data && !p.file.name.startsWith("_"));
const porDia = {};
for (const p of cad) { const k = iso(p.data); (porDia[k] ??= { t: 0, a: 0 }); porDia[k].t += Number(p.total) || 0; porDia[k].a += Number(p.acertos) || 0; }
const dias = (n) => [...Array(n)].map((_, i) => iso(hojeD.minus({ days: n - 1 - i })));
const ult7 = dias(7);
let t7 = 0, a7 = 0; for (const k of ult7) if (porDia[k]) { t7 += porDia[k].t; a7 += porDia[k].a; }
const pct7 = t7 ? Math.round((100 * a7) / t7) : null;
let seq = 0; for (let i = 0; ; i++) { const k = iso(hojeD.minus({ days: i })); if (porDia[k]?.t) seq++; else if (i === 0) continue; else break; }
const qHoje = porDia[hoje]?.t ?? 0;

// Fila de revisão (gerada por PY/revisao-fila.py)
let voltam = null, ilusao = null, gerado = "";
try {
  const fila = await dv.io.load("Painel/Fila de revisão por tópico.md");
  gerado = (fila.match(/^gerado:\s*(.+)$/m) || [])[1] || "";
  const linha = (fila.match(/^\*\*Hoje \(.+$/m) || [""])[0];
  voltam = Number((linha.match(/(\d+) conceito\(s\) voltam hoje/) || [])[1] ?? NaN);
  ilusao = Number((linha.match(/(\d+) ilusão\(ões\) de saber/) || [])[1] ?? NaN);
} catch (e) {}
const selo = (p) => p == null ? "—" : `<span class="nx-selo ${p < 60 ? "ruim" : p < 80 ? "medio" : "bom"}">${p}%</span>`;
const el = (html) => { const d = dv.el("div", ""); d.innerHTML = html; return d; };

const filaHoje = gerado.startsWith(hojeD.toFormat("dd/MM/yyyy"));
if (!filaHoje) el(`<div class="nx-alerta"><div><b>Fila de revisão desatualizada</b><small>Gerada em ${gerado || "?"}. Os números de revisão abaixo são dessa data.</small></div><a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=filarevisao01">🔁 Regerar</a></div>`);
else if (ilusao > 0) el(`<div class="nx-alerta"><div><b>${ilusao} ilusão(ões) de saber esperando</b><small>Errou com certeza: vão primeiro na /revisao. Fila gerada em ${gerado}.</small></div></div>`);

el(`<div class="nx-cards">
<div class="nx-card"><div class="nx-num ${voltam > 0 ? "alerta" : ""}">${Number.isFinite(voltam) ? voltam : "—"}</div><div class="nx-rot">Conceitos voltam hoje</div></div>
<div class="nx-card"><div class="nx-num">${qHoje}</div><div class="nx-rot">Questões hoje</div></div>
<div class="nx-card"><div class="nx-num">${selo(pct7)}</div><div class="nx-rot">Acerto 7 dias · ${t7} questões</div></div>
<div class="nx-card"><div class="nx-num">${seq}</div><div class="nx-rot">Dias seguidos</div></div>
</div>`);

const q14 = dias(14).map((k) => `<div class="nx-dia ${porDia[k]?.t ? "cheio" : ""} ${k === hoje ? "hoje" : ""}" title="${k.slice(8)}/${k.slice(5, 7)}: ${porDia[k]?.t ?? 0} questões"></div>`).join("");
el(`<div class="nx-seq"><div class="nx-rot">Últimos 14 dias</div><div class="nx-dias">${q14}</div></div>`);
```

## Hoje

```dataviewjs
// Lê a grade da semana (Painel/Slots) e mostra só a linha de hoje.
const txt = await dv.io.load("Painel/Slots (Grade Semanal).md");
const linhas = txt.split("\n");
const i0 = linhas.findIndex((l) => /^## Grade semanal.*SEFAZ-RS/.test(l));
const tab = [];
for (let i = i0 + 1; i0 >= 0 && i < linhas.length; i++) {
  const l = linhas[i];
  if (/^## /.test(l)) break;
  if (l.startsWith("|") && !/^\|\s*-/.test(l)) tab.push(l.split("|").slice(1, -1).map((c) => c.trim()));
}
const nomes = ["Domingo", "Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado"];
const hoje = nomes[new Date().getDay()];
const cab = tab[0];
const dia = tab.find((r) => r[0].normalize("NFC") === hoje.normalize("NFC"));
if (!dia) {
  dv.paragraph("Não achei a linha de hoje na grade. Abra o [[Slots (Grade Semanal)]].");
} else {
  const slots = cab.slice(1).map((h, k) => [h, dia[k + 1]]);
  dv.paragraph(`**${hoje}**`);
  dv.table(["Ordem", "Quando", "O que"], [
    [1, "S1 · 30 min", "Revisar o que errei ontem"],
    ...slots.map(([h, m], k) => [k + 2, h, m]),
    [slots.length + 2, "Depois de cada slot", "Registrar os erros (leitura, lacuna ou exceção)"],
  ]);
}
```

## Ordem do dia

Uma ferramenta por momento (desde 03/11/2026):

| Passo | Faça | Com |
| --- | --- | --- |
| 1 | Revisar o que errei ontem (S1 em texto) e o que ficou devendo | `/revisao` |
| 2 | Cada slot da tabela acima, na ordem e no tempo do plano | `/slot` · [[Plano do dia]] |
| 3 | Atividade do Guruja da semana no TEC; erro entra na hora | [[Meta Guruja]] · `/tec-erros` (no Mac) |
| 4 | Fechar o dia: cadernos do TEC no Diario | `/importar-tec` (no Mac) |
| Domingo | Simulado, correção e balanço da semana | [[Fechamento da semana]] |

**Sob demanda, fora da ordem:** `/aula` (um trecho que eu escolho), `/tutor` (entender ou memorizar), `/tirar-duvida` (uma pergunta), `/absorver-caderno` (pontos de um caderno do TEC).

## O que fazer na próxima sessão de cada matéria

[[Agenda]] traz a tabela viva, uma linha por matéria que já treinei.

> [!abstract]- Semana inteira (grade SEFAZ-RS)
> Fonte: [[Slots (Grade Semanal)]]. Cada dia tem no máximo 4 matérias; nada fica esquecido, só não é hoje.
>
> | Dia | S2 · 90 min | S3 · 90 min | S4 · 60 min | S5 · 90 min |
> | --- | --- | --- | --- | --- |
> | Segunda | LTE gaúcha (RS) | Contabilidade Avançada | Constitucional e Administrativo | Direito Tributário |
> | Terça | LTE nacional | Contabilidade Avançada e Custos | Rodízio: Empresarial, Civil, Penal | Fluência de Dados |
> | Quarta | LTE gaúcha (RS) | Direito Tributário | Economia e Finanças Públicas | Reforma Tributária |
> | Quinta | Contabilidade Avançada | LTE (RS): ITCD, IPVA, PAT | Mat. Financeira, Estatística, RLM | Auditoria fiscal (EFD/NF-e) |
> | Sexta | LTE gaúcha (RS) | Direito Tributário | Português, Inglês e Administração | Fluência de Dados e TI |
> | Sábado | Contabilidade de Custos | LTE: questões FCC | Direito Financeiro e CASP | Discursiva |
> | Domingo | Simulado FCC | Simulado FCC | Correção com caderno de erros (2 h) | Fechamento da semana (1 h) |

> [!pilulas] Quando o plano mandar
> [[Fila de revisão por tópico|🔁 Fila de revisão]] [[Agenda de releitura|📖 Releitura]] [[Ganho potencial|🎯 Ganho potencial]] [[Hoje|✅ Feito hoje]] [[SEFAZ RS|🏛️ SEFAZ RS]] [[Plano de ação SEFAZ RS|🗺️ Plano de ação]] [[Capturas|📥 Capturas]] [[Duvidas|❓ Dúvidas]]

> [!note]- Consultar (não é para estudar agora)
> Abrir só para **procurar uma coisa específica**, nunca para "dar uma olhada".
>
> - Matérias: [[MATERIAS]] · Cadernos de erros: [[Erradas]]
> - Aulas já feitas: [[Questoes/Aula/Aula|Aula]] · [[Claude - Controle de Estudos Diários]]
> - PDFs a absorver: pasta `inbox/` · Biblioteca: `MATERIAL/`, `wiki/concepts`
> - Provas e cobertura: [[Leitura de provas anteriores]] · [[Cobertura VINTEUM]]
> - Painéis do domingo e de consulta: [[Fila de reforço]] · [[Diagnóstico de erro]] · [[Dia]] (em `Detalhes/Painel/`)
> - Análise quantitativa (TRI, Bayes, Brier): [[Análise]] (em `Detalhes/Análise/`)
> - Tudo o que não é do estudo diário: [[Detalhes/Detalhes|Detalhes]] (nada foi apagado)
