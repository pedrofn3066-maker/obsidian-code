#!/usr/bin/env python3
"""Minimaterial "Os tributos menos lembrados da importação": gera HTML e PDF (A5) nas versões clara e escura da Marca Nexus.
Uso: python3 "Detalhes/Divulgação/Minimaterial/gerar.py". O texto foi escrito da lei; não puxa nada das notas."""
import base64, subprocess
from pathlib import Path
AQUI = Path(__file__).resolve().parent
MARCA = AQUI.parent / "marca" / "logo"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
CORES = {
 "claro": dict(fundo="#F4F3EE", card="#FFFFFF", linha="#E2DFD6", texto="#101629", mudo="#5C6072", acao="#6F3BD0", suave="#F1ECFB", ouro="#C9A44C", ourotx="#7A5C14"),
 "escuro": dict(fundo="#101629", card="#182040", linha="#2E3862", texto="#F4F3EE", mudo="#AEB4CC", acao="#BFA6FA", suave="#2C2358", ouro="#D8B65C", ourotx="#E8CB7A")}
CSS = """
@page{size:148mm 210mm;margin:0}
@font-face{font-family:NY;src:url(file:///System/Library/Fonts/NewYork.ttf)}
@font-face{font-family:NY;font-style:italic;src:url(file:///System/Library/Fonts/NewYorkItalic.ttf)}
*{box-sizing:border-box;margin:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{background:var(--fundo);color:var(--texto);font:9.4pt/1.45 "Helvetica Neue",Helvetica,sans-serif}
.pg{width:148mm;height:210mm;position:relative;overflow:hidden;background:var(--fundo);break-after:page}
.pg:last-child{break-after:auto}
.pg::before{content:"";position:absolute;inset:6mm;border:.3mm solid var(--ouro);opacity:.6}
.pg::after{content:"";position:absolute;inset:7.2mm;border:.2mm solid var(--linha)}
.in{position:absolute;inset:13mm 15mm 18mm;z-index:1}
.cab{display:flex;justify-content:space-between;font-size:6.6pt;letter-spacing:.2em;text-transform:uppercase;color:var(--mudo);padding-bottom:2mm;border-bottom:.25mm solid var(--texto);margin-bottom:6mm}
.pe{position:absolute;left:15mm;right:15mm;bottom:10.5mm;display:flex;justify-content:space-between;font-size:7pt;color:var(--mudo);z-index:1}
h1,h2,h3,.sr,.n{font-family:NY,"New York",Charter,Georgia,serif;font-weight:400}
h2{font-size:22pt;line-height:1.06;letter-spacing:-.01em;margin-bottom:3mm}h2 em,h1 em{color:var(--acao)}
h3{font-size:12.5pt;line-height:1.2;margin:4.5mm 0 1.5mm}
.lead{font-family:NY,"New York",Charter,Georgia,serif;font-style:italic;font-size:11pt;line-height:1.35;color:var(--mudo);margin-bottom:4mm}
p+p{margin-top:2mm}p+table{margin-top:2.5mm}ul{padding:0;list-style:none}li{padding:1.35mm 0;border-top:.2mm solid var(--linha)}li:first-child{border-top:0}
b{font-weight:600}.a{color:var(--mudo);font-size:8pt;white-space:nowrap}
.tb{width:100%;border-collapse:collapse;font-size:8.5pt;line-height:1.35;border-top:.25mm solid var(--texto);border-bottom:.25mm solid var(--texto)}
.tb th{text-align:left;font-weight:600;color:var(--ourotx);padding:1.7mm 2mm 1.7mm 0;vertical-align:bottom}
.tb td{padding:1.8mm 2mm 1.8mm 0;border-top:.2mm solid var(--linha);vertical-align:top}.tb td:first-child{font-weight:600}
.r{text-align:right!important;padding-right:0!important;font-variant-numeric:tabular-nums}
.cx{background:var(--suave);padding:3mm 4mm;margin-top:4mm;border-radius:1.5mm}.cx b:first-child{color:var(--acao)}
.n{font-style:italic;color:var(--ouro);font-size:13pt}
.sum{border-top:.25mm solid var(--texto);border-bottom:.25mm solid var(--texto)}.sum div{display:grid;grid-template-columns:11mm 1fr auto;align-items:baseline;padding:2.4mm 0;border-top:.2mm solid var(--linha);font-size:10pt}.sum div:first-child{border:0}
.q{padding:3mm 0;border-top:.2mm solid var(--linha);font-size:8.9pt;line-height:1.4}.q:first-of-type{border-top:0;padding-top:0}.q ol{list-style:none;padding:0;margin-top:1.4mm}.q ol li{border:0;padding:.55mm 0 .55mm 6mm;text-indent:-6mm}.q ol b{display:inline-block;width:6mm;text-indent:0;color:var(--acao)}
.g{display:grid;grid-template-columns:15mm 1fr;padding:2.6mm 0;border-top:.2mm solid var(--linha);font-size:8.7pt;line-height:1.4}.g:first-of-type{border:0}.g>.sr{font-size:14pt;color:var(--acao)}
.capa .in{display:flex;flex-direction:column;align-items:center;text-align:center;inset:17mm 15mm}
.capa .cab{width:100%}.capa img{width:46mm;margin:9mm 0 10mm}.capa h1{font-size:33pt;line-height:1.03;letter-spacing:-.02em}
.capa .lead{margin-top:6mm}.capa .fim{margin-top:auto;font-size:8pt;color:var(--mudo)}
"""
A = lambda s: f'<span class="a">({s})</span>'
def ul(*x): return "<ul>" + "".join(f"<li>{i}</li>" for i in x) + "</ul>"
def tb(cab, *lin, r=()):
    c = lambda t, k, i: f'<{t}{" class=r" if i in r else ""}>{k}</{t}>'
    return '<table class="tb"><tr>' + "".join(c("th", k, i) for i, k in enumerate(cab)) + "</tr>" + "".join("<tr>" + "".join(c("td", k, i) for i, k in enumerate(l)) + "</tr>" for l in lin) + "</table>"
def cx(t, x): return f'<div class="cx"><b>{t}</b> {x}</div>'
def h(a, b, lead=""): return f"<h2>{a} <em>{b}</em></h2>" + (f'<p class="lead">{lead}</p>' if lead else "")
def q(n, t, *alt): return f'<div class="q"><p><span class="n">{n}.</span> {t}</p><ol>' + "".join(f"<li><b>{l}</b>{a}</li>" for l, a in zip("ABCDE", alt)) + "</ol></div>"
def g(n, l, t): return f'<div class="g"><span class="sr">{n}. {l}</span><div>{t}</div></div>'

P = []
P.append(h("O que você", "vai ver", "As cobranças que aparecem na mesma importação e a regra que diz de onde a mercadoria é.") +
 '<div class="sum">' + "".join(f'<div><span class="n">{n}</span><span>{t}</span><span class="a">p. {p}</span></div>' for n, t, p in [
 ("i","O mapa: fato gerador, base e pagamento",3),("ii","AFRMM",4),("iii","Isenções do AFRMM e Taxa do Mercante",5),("iv","CBS e IBS na importação",6),("v","Imposto Seletivo na importação",8),("vi","A conta inteira, passo a passo",9),("vii","Origem não preferencial",10),("viii","Oito questões inéditas e comentários",12)]) + "</div>" +
 '<h3>Como usar</h3><p>Leia o mapa, feche a página e tente refazê-lo de memória. Depois estude cada tributo e responda às questões antes de abrir os comentários.</p><p>Entre parênteses está o artigo de onde saiu cada regra. As leis de cada parte estão na última página.</p>')
P.append(h("O mapa", "em uma página", "Quase todo erro aqui é de momento: quando nasce e quando se paga não são a mesma data.") +
 tb(["Cobrança","Nasce","Sobre o quê","Paga-se"],
 ["II","registro da DI para consumo","valor aduaneiro","no registro da DI"],
 ["AFRMM","início do descarregamento; no longo curso, registro da DI","frete, com as despesas portuárias","antes da autorização de entrega"],
 ["Taxa do Mercante","emissão do CE-Mercante","valor fixo, até R$ 50 por conhecimento","junto com o AFRMM"],
 ["Seletivo","liberação dos bens","valor aduaneiro + II","no registro da DI"],
 ["CBS e IBS","liberação dos bens","valor aduaneiro + quase tudo, menos IPI, ICMS e ISS","até a entrega dos bens"]) +
 cx("Repare no Seletivo.","O fato gerador é o da CBS, na liberação, mas o pagamento vem antes, já no registro da declaração (LC 214, art. 434, III e § 3º).") +
 cx("Repare na CBS.","O prazo é a entrega. Se a entrega ocorrer antes da liberação, o pagamento também vem antes dela (LC 214, art. 76)."))
P.append(h("AFRMM:", "o adicional é sobre o frete", "Quem recebe a carga por navio ajuda a financiar a marinha mercante.") + ul(
 f"<b>Para que serve.</b> Custeia a intervenção da União no apoio à marinha mercante e à indústria naval. É a fonte básica do Fundo da Marinha Mercante {A('art. 3º')}.",
 f"<b>Fato gerador.</b> Início efetivo do descarregamento em porto brasileiro {A('art. 4º')}. No <b>longo curso</b>, considera-se ocorrido no registro da declaração de importação {A('§ 3º, da LC 227/2026')}.",
 f"<b>Base.</b> O frete porto a porto, com as despesas portuárias de manipulação da carga {A('art. 5º')}. O valor da mercadoria não entra.",
 f"<b>Contribuinte.</b> O consignatário do conhecimento de embarque. O dono da carga responde solidariamente {A('art. 10')}.",
 f"<b>Câmbio.</b> O mesmo do II, sem ajuste posterior {A('art. 9º')}.") +
 "<h3>Alíquotas (art. 6º)</h3>" + tb(["Navegação","Carga","Alíquota"],["Longo curso","qualquer","8%"],["Cabotagem","qualquer","8%"],["Fluvial e lacustre, Norte e Nordeste","granel líquido","40%"],["Fluvial e lacustre, Norte e Nordeste","granel sólido e outras","8%"],r=(2,)) +
 cx("Atenção.","O Executivo pode dar desconto, mas não pode diferenciá-lo por tipo de carga ou de navegação (art. 6º, § 4º)."))
P.append(h("Quando o AFRMM", "não é pago") + tb(["Situação","O que acontece","Exemplos"],
 ["Não incidência","o adicional nem nasce","mercadoria sujeita a perdimento; navegação interior fora do Norte e do Nordeste (art. 4º)"],
 ["Isenção","a lei dispensa","livros e o papel para imprimi-los; bagagem; importação por União, estados, DF e municípios; loja franca (art. 14)"],
 ["Suspensão","a conta espera","regime aduaneiro especial, até a DI para consumo (art. 15)"]) +
 cx("Amazônia Ocidental.","A carga para consumo ou industrialização ali é isenta, <b>exceto</b> armas, munições, fumo, bebidas alcoólicas, perfumes, veículos de carga, automóveis de passageiros e granéis líquidos (art. 14, V, g).") +
 "<h3>Taxa de Utilização do Mercante (art. 37)</h3>" + ul(
 "<b>Nasce</b> na emissão do número do conhecimento eletrônico, o CE-Mercante.",
 "<b>Custa</b> até R$ 50,00 por unidade. O Executivo pode reduzir e recompor o valor, sem passar desse teto.",
 "<b>Não incide</b> sobre carga destinada ao exterior, carga isenta do AFRMM ou sujeita a perdimento, nem na cabotagem e na navegação interior com origem ou destino em porto do Norte ou do Nordeste.",
 "<b>Vai para o FUNDAF.</b> O AFRMM vai para o Fundo da Marinha Mercante.",
 f"<b>Compensação.</b> A do art. 74 da Lei 9.430 não vale para nenhum dos dois {A('art. 52-B')}."))
P.append(h("CBS e IBS", "na entrada do bem", "Basta importar. Não é preciso ser empresa nem estar no regime regular.") + ul(
 f"<b>Quem é alcançado.</b> Pessoa física, jurídica ou entidade sem personalidade, qualquer que seja a finalidade {A('art. 63')}.",
 f"<b>Fato gerador.</b> A entrada de bem de procedência estrangeira no território nacional. O bem extraviado presume-se entrado, salvo malas e remessas postais {A('art. 65')}.",
 f"<b>Câmbio.</b> O do Imposto de Importação, sem ajuste {A('art. 70')}.",
 f"<b>Alíquota.</b> Em regra, a mesma da compra daquele bem no País {A('art. 71')}. Em 2026, ano de teste, 0,9% de CBS e 0,1% de IBS {A('arts. 343 e 346')}.") +
 "<h3>Quando se considera ocorrido (art. 67)</h3>" + tb(["Situação","Momento"],["Despacho para consumo","liberação dos bens"],["Admissão temporária para utilização econômica","liberação dos bens"],["Bagagem, extravio de bem manifestado ou importação sem declaração","lançamento do crédito"]) +
 "<h3>O que entra na base (art. 69)</h3>" + tb(["Entra","Fica&nbsp;fora"],["valor aduaneiro, II, Seletivo, taxa Siscomex, AFRMM, Cide-Combustíveis, antidumping, direitos compensatórios, salvaguardas e outros incidentes até a liberação","IPI, ICMS e ISS"]))
P.append(h("CBS e IBS:", "quem paga e quando") + tb(["Posição","Quem é"],
 ["Contribuinte","o importador e o adquirente de mercadoria entrepostada (art. 72)"],
 ["Responsável por substituição","o transportador, no extravio até o fim da descarga; o depositário, no extravio posterior, ambos salvo caso fortuito ou força maior; o beneficiário de regime especial, nos casos da lei (art. 73)"],
 ["Responsável solidário","quem registra a DI de bem comprado por outro; o encomendante predeterminado; o representante do transportador estrangeiro, entre outros (art. 74)"]) +
 cx("Conta e ordem.","Quem promove a entrada é o adquirente dos bens no exterior. É ele o contribuinte (art. 72, parágrafo único).") +
 "<h3>Pagamento (art. 76)</h3>" + ul(
 "<b>Regra.</b> Até a entrega dos bens, que só ocorre depois do pagamento.",
 "<b>Antecipação.</b> O importador pode pagar já no registro da DI. Se houver diferença depois, ela é cobrada sem acréscimo de mora.",
 "<b>Adiamento.</b> O regulamento pode prever para operador certificado no Programa OEA e para remessa no regime simplificado.",
 "<b>Extinção.</b> Só por recolhimento.") +
 "<h3>Crédito (art. 78)</h3><p>O importador do regime regular aproveita o que foi <b>efetivamente pago</b> na importação.</p>")
P.append(h("Imposto Seletivo:", "quase uma CBS", "Incide uma única vez, sem crédito, sobre bens e serviços prejudiciais à saúde ou ao meio ambiente (arts. 409 e 410).") +
 tb(["","CBS e IBS","Seletivo"],["Fato gerador","entrada do bem","igual"],["Momento e sujeitos","liberação; arts. 72 a 74","iguais"],["Base","a do Seletivo + ele e os demais","valor aduaneiro + II"],["Pagamento","até a entrega","registro da DI"],["Crédito","há, no regime regular","não há"]) +
 "<h3>A partir de 2 de fevereiro de 2027</h3><p>A Lei 15.588/2026 traz as alíquotas iniciais. Quando a base é valor aduaneiro + II, a alíquota percentual ainda é multiplicada por um <b>fator de ajuste</b> (art. 24).</p>" +
 tb(["Bem importado","Fator"],["Veículos, embarcações e aeronaves","1,17"],["Bebidas alcoólicas e açucaradas","1,45"],["Demais casos","1,00"],r=(1,)) +
 "<h3>Suspensão e isenção</h3>" + ul("<b>Regimes especiais.</b> Pagamento suspenso. Na admissão temporária para utilização econômica, a suspensão é parcial (art. 434, §§ 4º e 6º).","<b>Isentos.</b> Bagagem na tributação especial e remessa internacional na simplificada (art. 435)."))
P.append(h("A conta", "inteira", "Uma máquina chega por navio. Os valores e as alíquotas são inventados para treinar a ordem do cálculo.") +
 tb(["Passo","Conta","Resultado"],
 ["Valor aduaneiro","dado do problema","R$ 100.000"],
 ["II, a 10%","100.000 × 10%","R$ 10.000"],
 ["Seletivo, a 10%","(100.000 + 10.000) × 10%","R$ 11.000"],
 ["AFRMM, a 8%","frete de 52.500 × 8%","R$ 4.200"],
 ["Taxa Siscomex","valor suposto","R$ 150"],
 ["Base da CBS e do IBS","100.000 + 10.000 + 11.000 + 4.200 + 150","R$ 125.350"],
 ["CBS, a 0,9%","125.350 × 0,9%","R$ 1.128,15"],
 ["IBS, a 0,1%","125.350 × 0,1%","R$ 125,35"],r=(2,)) +
 cx("A ordem importa.","O II entra na base do Seletivo. Depois, os dois entram na base da CBS e do IBS. O caminho inverso não existe.") +
 "<h3>Três conferências</h3>" + ul("O AFRMM usou o frete, não o valor da máquina.","O AFRMM não entrou na base do Seletivo, mas entrou na da CBS.","Se houvesse IPI ou ICMS, eles ficariam fora da base da CBS e do IBS.") +
 '<p class="a" style="white-space:normal;margin-top:4mm">As alíquotas de 2026 da CBS e do IBS aparecem junto do Seletivo só para treino: ele começa em 2027.</p>')
P.append(h("Origem:", "de onde a mercadoria é", "Trocar a embalagem em outro país não muda o país de origem.") +
 "<p>As regras de origem <b>não preferenciais</b> servem a instrumentos como antidumping, salvaguardas e cotas (art. 28). A origem preferencial, que dá direito a tarifa menor, segue o acordo comercial de cada caso.</p><h3>O teste, em ordem (art. 31)</h3>" +
 '<div class="sum">' + "".join(f'<div style="grid-template-columns:11mm 1fr"><span class="n">{n}</span><span>{t}</span></div>' for n,t in [
 ("i","<b>Foi toda obtida ou feita só com material do país?</b> É originária dele."),
 ("ii","<b>Usou material de fora?</b> Houve transformação substancial se o produto mudou de posição no SH, os 4 primeiros dígitos, <b>ou</b> se esse material não passou de 50% do valor FOB."),
 ("iii","<b>Foi só operação mínima?</b> Montagem, embalagem, fracionamento, seleção, marcação e simples diluição não dão origem, mesmo que o passo anterior tenha sido cumprido."),
 ("iv","<b>Não houve transformação substancial?</b> Vale o país dos materiais de maior participação no valor FOB.")]) + "</div>" +
 cx("Critério específico.","O Executivo pode fixar requisitos próprios para um produto, e eles prevalecem sobre o teste geral (art. 32)."))
P.append(h("Origem:", "quem verifica") + tb(["","Secex","Receita Federal"],
 ["Quando","por denúncia ou de ofício, havendo indícios (art. 36)","no despacho ou em ação fiscal iniciada após o desembaraço (art. 39)"],
 ["Aplica multa?","não","sim (art. 39)"]) +
 "<h3>Se a origem não for comprovada</h3>" + tb(["Produto","Consequência"],
 ["Com restrição quantitativa","devolução ao exterior por conta do importador (art. 40) e, no curso do despacho, multa de R$ 5.000 por dia, do registro da DI até a devolução (art. 41)"],
 ["Demais casos","multa de 30% do valor aduaneiro (art. 42)"]) +
 cx("As multas não substituem a medida.","Antidumping, direito compensatório e salvaguarda continuam podendo ser cobrados (art. 43).") +
 cx("Quem não colabora sai perdendo.","Se o produtor, o exportador ou o importador nega acesso, atrasa as informações ou cria obstáculo, a mercadoria é presumida originária do país gravado com a medida que motivou a investigação (art. 34, § 3º).") +
 "<h3>Como se comprova (art. 34)</h3><p>Com informações sobre o local do estabelecimento produtor, a capacidade operacional, o processo de fabricação, as matérias-primas e o índice de materiais não originários. A fiscalização ainda pode fazer diligência.</p>")
P.append(h("Questões", "inéditas", "No estilo da FGV, escritas a partir da lei.") +
 q(1,"A sociedade Alfa importou máquinas por navegação de longo curso. O navio iniciou o descarregamento em 10 de março, a declaração de importação foi registrada em 15 de março e a entrega foi autorizada em 20 de março. Nesse contexto hipotético, o fato gerador do AFRMM considera-se ocorrido na data","do início do descarregamento.","da emissão do CE-Mercante.","da autorização de entrega.","do registro da declaração.","do desembaraço das máquinas.") +
 q(2,"Sobre as alíquotas do AFRMM, assinale a afirmativa correta.","É de 40% na cabotagem de granéis líquidos.","É de 40% no transporte fluvial de granéis líquidos no Norte e no Nordeste.","É de 8% no transporte fluvial em qualquer região do País.","É de 8% no longo curso, salvo para granéis líquidos.","Pode ter desconto do Executivo conforme o tipo de carga.") +
 q(3,"Destinada à industrialização na Amazônia Ocidental, é isenta do AFRMM a carga de","bebidas alcoólicas.","automóveis de passageiros.","perfumes.","granéis líquidos.","componentes eletrônicos."))
P.append(h("Questões", "inéditas") +
 q(4,"Integra a base de cálculo da CBS incidente na importação de bens materiais o valor","do Imposto Seletivo.","do IPI.","do ICMS.","do ISS.","da margem de lucro do importador."))
P[-1] += (
 q(5,"Sobre o IBS e a CBS na importação de bens materiais, analise as afirmativas a seguir.<br>I. O sujeito passivo pode antecipar o pagamento para o registro da declaração.<br>II. O débito pode ser extinto por compensação com créditos do importador.<br>III. No despacho para consumo, o fato gerador considera-se ocorrido na liberação dos bens.<br>Está correto apenas o que se afirma em","I.","II.","I e III.","II e III.","I, II e III.") +
 q(6,"Na importação de bebida açucarada sujeita a alíquota percentual do Imposto Seletivo, a base de cálculo do imposto é o valor aduaneiro","sem acréscimos.","acrescido do II.","acrescido do II e do IPI.","acrescido do II e do AFRMM.","acrescido do II, da CBS e do IBS."))
P.append(h("Questões", "inéditas") +
 q(7,"Uma empresa do país Y compra pneus prontos do país X, faz apenas a embalagem e a marcação e os exporta para o Brasil como originários de Y. Pelas regras de origem não preferenciais, é correto afirmar que os pneus","são originários de Y, onde ocorreu a última operação.","são originários de Y, se os pneus não excederem 50% do valor FOB.","são originários de Y, se houver mudança de posição tarifária.","têm a origem declarada pelo exportador, vedada a diligência.","não são originários de Y, pois a operação realizada não confere origem.") +
 q(8,"A sociedade Beta importou produto sujeito a direito antidumping e sem restrição quantitativa, mas não comprovou a origem declarada. Diante desse cenário, Beta está sujeita a","multa de 30% do valor aduaneiro, sem prejuízo do antidumping.","multa de 30% do valor aduaneiro, em substituição ao antidumping.","multa de R$ 5.000 por dia, até a devolução do produto.","devolução obrigatória do produto, sem multa.","multa de 50% do valor FOB, sem prejuízo do antidumping."))
P.append(h("Comentários", "1 a 4") +
 g(1,"D","No longo curso, vale o registro da declaração (Lei 10.893, art. 4º, § 3º). A letra A traz a regra geral, que não se aplica a essa navegação. A emissão do CE-Mercante (B) é o fato gerador da taxa. A autorização de entrega (C) é o limite do pagamento. O desembaraço (E) não aparece na regra do AFRMM.") +
 g(2,"B","É a única hipótese de 40% (art. 6º, III). Cabotagem e longo curso pagam 8%, sem distinção de carga (A e D). A navegação interior só é alcançada no Norte e no Nordeste (C). O desconto existe, mas não pode variar conforme a carga (E).") +
 g(3,"E","O art. 14, V, g, isenta a carga para consumo ou industrialização na Amazônia Ocidental e lista as exceções. Bebidas alcoólicas, automóveis de passageiros, perfumes e granéis líquidos estão na lista. Componentes eletrônicos, não.") +
 g(4,"A","O Seletivo está no art. 69, II, da LC 214. O § 2º do mesmo artigo exclui IPI, ICMS e ISS (B, C e D). A margem de lucro do importador (E) não aparece entre os acréscimos.") +
 cx("Se você errou a 1,","volte ao mapa da página 3 e refaça só a coluna “Nasce”. É a que mais confunde."))
P.append(h("Comentários", "5 a 8") +
 g(5,"C","A afirmativa I está no art. 76, § 1º, e a III, no art. 67, I. A II é falsa: na importação, os dois tributos se extinguem exclusivamente por recolhimento (art. 76, § 5º). O crédito do art. 78 nasce do valor pago; não serve para quitar a própria importação.") +
 g(6,"B","O art. 434, § 2º, soma ao valor aduaneiro apenas o II. O AFRMM (D) entra na base da CBS, não na do Seletivo. O Seletivo compõe a base da CBS e do IBS, e não o contrário (E). O IPI (C) não foi incluído pela lei.") +
 g(7,"E","Embalagem e marcação são operações mínimas (Lei 12.546, art. 31, § 3º). Elas não conferem origem nem quando se cumpre o limite de 50% (B) ou a mudança de posição (C). O lugar da última operação não basta (A), e a diligência é permitida (D, art. 34, § 1º).") +
 g(8,"A","Sem restrição quantitativa, aplica-se a multa de 30% do valor aduaneiro (art. 42), e o antidumping continua devido (art. 43), o que derruba a B. A multa diária e a devolução (C e D) são do produto com restrição quantitativa (arts. 40 e 41). A multa da E não existe na lei."))
P.append(h("Fontes", "e data do texto", "Legislação lida no portal do Planalto. Confira a redação vigente antes da prova.") +
 tb(["Parte","Lei"],["AFRMM e Taxa do Mercante","Lei 10.893/2004, com as alterações da Lei 14.301/2022 e da LC 227/2026"],["CBS, IBS e Seletivo","LC 214/2025, com as alterações da LC 227/2026"],["Fator de ajuste do Seletivo","Lei 15.588/2026"],["Origem não preferencial","Lei 12.546/2011, arts. 28 a 45, com as alterações da Lei 14.195/2021"],["Momento do II, no mapa","Decreto 6.759/2009, art. 73, I, e art. 107"]) +
 "<h3>Siglas</h3>" + ul("<b>AFRMM</b> Adicional ao Frete para a Renovação da Marinha Mercante","<b>CE-Mercante</b> conhecimento de embarque eletrônico","<b>DI</b> declaração de importação. A Duimp vem substituindo esse documento; aqui se usa o termo da lei","<b>OEA</b> Operador Econômico Autorizado","<b>SH</b> Sistema Harmonizado, a base da classificação de mercadorias") +
 cx("Prévia de 22/12/2026.","Texto em revisão, não distribuir. As questões são inéditas e não reproduzem prova nem material de curso."))

def html(v):
    img = base64.b64encode((MARCA / f"Símbolo - Selo ({v}).png").read_bytes()).decode()
    raiz = ":root{" + "".join(f"--{k}:{c};" for k, c in CORES[v].items()) + "}"
    capa = f'<section class="pg capa"><div class="in"><div class="cab"><span>Nexus</span><span>Legislação Aduaneira</span><span>RFB</span></div><img src="data:image/png;base64,{img}" alt=""><h1>Os tributos<br>menos lembrados<br><em>da importação</em></h1><p class="lead">AFRMM, Taxa do Mercante, CBS, IBS,<br>Seletivo e regras de origem, direto da lei</p><p class="fim">Prévia · 22 de dezembro de 2026</p></div></section>'
    corpo = "".join(f'<section class="pg"><div class="in"><div class="cab"><span>Os tributos da importação</span><span>Nexus</span></div><div class="ct">{p}</div></div><div class="pe"><span>Prévia, não distribuir</span><span>{i}</span></div></section>' for i, p in enumerate(P, 2))
    return f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>Os tributos menos lembrados da importação</title><style>{raiz}{CSS}</style>{capa}{corpo}</html>'

if __name__ == "__main__":
    for v in CORES:
        f = AQUI / f"Minimaterial - Tributos da importação ({v}).html"
        f.write_text(html(v), encoding="utf-8")
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--allow-file-access-from-files", f"--print-to-pdf={f.with_suffix('.pdf')}", f.as_uri()], check=True, capture_output=True, timeout=90)
        print(f.with_suffix(".pdf").name)
