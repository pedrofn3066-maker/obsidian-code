"""Prévia do tema claro do cofre (não altera o Obsidian): desenha em HTML as telas 00 INÍCIO e Leitura do dia
com a paleta da marca e gera os PNGs. Uso: python3 previa-tema.py"""
import subprocess,tempfile,pathlib
d=pathlib.Path(__file__).resolve().parent; S=pathlib.Path(tempfile.mkdtemp()); W,H=1440,900
CSS='''@font-face{font-family:NY;src:url(file:///System/Library/Fonts/NewYork.ttf);font-weight:100 900}
:root{--moldura:#ECEAE2;--papel:#F8F7F2;--card:#FFFEFB;--linha:#DEDACF;--fio:#E9E5DA;--tinta:#101629;--mudo:#5C6072;
--roxo:#6F3BD0;--roxo2:#E9E1F8;--ouro:#C9A44C;--ouro2:#F3E6BF;--ourotx:#7A5C14;--laranja:#E5683A;--laranja2:#FADFD2;--lartx:#B0441B}
*{box-sizing:border-box;margin:0}body{width:1440px;height:900px;overflow:hidden;background:var(--moldura);color:var(--tinta);font:15px/1.55 -apple-system,"SF Pro Text",sans-serif}
.s{font-family:NY,Georgia,serif}svg{fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round;display:block}
.topo{height:46px;display:flex;align-items:flex-end;padding-left:16px;color:var(--mudo)}
.rib{width:224px;display:flex;gap:18px;align-self:center}
.aba{height:38px;padding:0 16px;display:flex;align-items:center;gap:44px;font-size:13.5px;border-radius:9px 9px 0 0}
.aba.on{background:var(--papel);color:var(--tinta);font-weight:600;box-shadow:inset 0 2px 0 var(--ouro);border:1px solid var(--linha);border-width:0 1px}
.lado{position:absolute;left:0;top:46px;width:240px;bottom:0;padding:14px 12px}
.it{height:30px;display:flex;align-items:center;gap:10px;padding:0 10px;font-size:13.5px;color:#454A5E;border-radius:7px}
.it svg{color:#A79F8A}.it.on{background:var(--papel);color:var(--tinta);font-weight:600;box-shadow:0 0 0 1px var(--linha)}.it.on svg{color:var(--roxo)}
.sep{height:1px;background:var(--linha);margin:9px 10px}
.pe{position:absolute;left:22px;bottom:16px;font-weight:600;font-size:13px}
.nota{position:absolute;left:240px;top:46px;right:0;bottom:0;background:var(--papel);border:1px solid var(--linha);border-width:1px 0 0 1px;border-radius:12px 0 0 0;overflow:hidden}
.mig{height:42px;display:flex;align-items:center;padding:0 26px;font-size:13px;color:var(--mudo)}.mig b{color:var(--tinta);font-weight:500}
.st{position:absolute;right:0;bottom:0;padding:7px 18px;font-size:12px;color:var(--mudo);background:var(--papel);border:1px solid var(--linha);border-width:1px 0 0 1px;border-radius:9px 0 0 0;display:flex;gap:18px}
.c{width:1040px;margin:0 auto}.rot{font-size:11.5px;letter-spacing:.11em;text-transform:uppercase;color:var(--mudo);font-weight:600}
a{color:var(--roxo);font-weight:500}'''
PASTA='<svg width="16" height="16" viewBox="0 0 16 16"><path d="M1.8 12.5v-9h4l1.6 2h6.8v7z"/></svg>'
NOTA='<svg width="16" height="16" viewBox="0 0 16 16"><path d="M3.5 1.8h6l3 3v9.4h-9zM6 7.5h4M6 10.3h4"/></svg>'
RIB='<svg width="18" height="18" viewBox="0 0 16 16" style="color:var(--roxo)"><path d="M1.8 12.5v-9h4l1.6 2h6.8v7z"/></svg><svg width="18" height="18" viewBox="0 0 16 16"><circle cx="7" cy="7" r="4.6"/><path d="M10.5 10.5l3.5 3.5"/></svg><svg width="18" height="18" viewBox="0 0 16 16"><path d="M4 2h8v12l-4-3-4 3z"/></svg>'
def tela(abas,aberta,mig,miolo,status,extra=''):
    lado=''.join(f'<div class="it">{PASTA}{p}</div>' for p in 'Claude,Detalhes,Erradas,Excalidraw,inbox,LearnKit,MATERIAL,MATERIAS,Painel,PY,Questoes,RFB,TEMPLATE,wiki,Z IMG'.split(','))
    lado+='<div class="sep"></div>'+''.join(f'<div class="it{" on" if n==aberta else ""}">{NOTA}{n}</div>' for n in ('00 INÍCIO','Agenda','CLAUDE','Flashcards','GEMINI','Revisar hoje'))
    ab=''.join(f'<div class="aba{" on" if i==0 else ""}">{a}{"<span style=font-weight:400;color:var(--mudo)>×</span>" if i==0 else ""}</div>' for i,a in enumerate(abas))
    return (f'<!doctype html><meta charset="utf-8"><style>{CSS}{extra}</style><div class="topo"><div class="rib">{RIB}</div>{ab}<div class="aba" style="font-size:18px">+</div></div>'
            f'<div class="lado">{lado}<div class="pe">nexus</div></div><div class="nota"><div class="mig">{mig}</div>{miolo}<div class="st">{status}</div></div>')
X1='''.hero{display:flex;justify-content:space-between;align-items:center}h1{font:600 39px/1.15 NY,serif;letter-spacing:-.01em;margin:5px 0 7px}
.dias{background:var(--tinta);color:#F4F3EE;border-radius:14px;padding:12px 24px 13px;display:flex;gap:16px;align-items:center;font-size:13px;line-height:1.45}.dias b{font:600 46px/1 NY,serif;color:#E2C06A}
.fases{display:grid;grid-template-columns:19.5fr 45fr 26fr 9.5fr;gap:5px;margin:20px 0 20px;font-size:12.5px;color:var(--mudo)}.fases i{display:block;height:5px;border-radius:3px;background:#E2DED2;margin-bottom:7px;overflow:hidden}.fases i u{display:block;height:5px;background:var(--roxo)}.fases b{color:var(--tinta)}.fases span{white-space:nowrap}
.ac{display:flex;align-items:center;gap:24px;font-size:14px}.bt{background:var(--roxo);color:#fff;font-weight:600;font-size:15px;padding:11px 22px;border-radius:10px}.ac span{color:#3A4056;border-bottom:1px solid #CFC9B9;line-height:1.5}
.num{display:grid;grid-template-columns:repeat(4,1fr);background:var(--card);border:1px solid var(--linha);border-radius:14px;margin:20px 0 18px}.num>div{padding:16px 24px 15px;border-left:1px solid var(--fio)}.num>div:first-child{border:0}
.num b{font:600 38px/1.15 NY,serif;display:block;margin-top:3px}.num small{font-size:13px;color:var(--mudo)}.num b small{font-size:18px}
.g{display:grid;grid-template-columns:1.45fr 1fr;gap:18px}.cx{background:var(--card);border:1px solid var(--linha);border-radius:14px;padding:17px 24px 60px}.cx h2{font:600 20px NY,serif;display:flex;justify-content:space-between;align-items:baseline;margin-bottom:7px}.cx h2 a{font:500 13px -apple-system,"SF Pro Text",sans-serif}
.li{display:grid;grid-template-columns:42px 1fr auto;align-items:center;height:38px;border-top:1px solid var(--fio);font-size:15px}.li i{font:600 13px NY,serif;color:var(--ourotx)}.li em{font-style:normal;font-size:13px;color:var(--mudo)}'''
hoje=''.join(f'<div class="li"><i>S{i+1}</i>{n}<em>{t} min</em></div>' for i,(n,t) in enumerate((('Revisar o que errei ontem',30),('Legislação Tributária Federal',90),('Direito Tributário',90),('Constitucional e Administrativo',60),('Auditoria',90),('Comércio Internacional',60))))
bl=''.join(f'<i style="height:22px;border-radius:5px;background:{"var(--roxo)"};{"box-shadow:0 0 0 2px var(--card),0 0 0 4px var(--ouro)" if k==13 else ""}"></i>' for k in range(14))
M1=f'''<div class="c"><div class="hero"><div><div class="rot">Segunda-feira, 21 de dezembro</div><h1>Auditor-Fiscal da Receita Federal</h1><div style="color:var(--mudo)">Fase <b style="color:var(--tinta)">Núcleo</b> · semana 3 de 16</div></div>
<div class="dias"><b>90</b><div>dias para a prova<br><span style="color:#AEB4CC">21/03/2027</span></div></div></div>
<div class="fases"><span><i><u style="width:78%"></u></i><b>Núcleo</b> até 25/12</span><span><i></i>Amplitude até 12/02</span><span><i></i>Consolidação até 12/03</span><span><i></i>Reta Final</span></div>
<div class="ac"><div class="bt">Começar o plano do dia →</div><span>Revisar hoje</span><span>Leitura do dia</span><span>Revisão de ontem</span><span>Fechamento da semana</span><span>Edital</span><span>Progresso</span></div>
<div class="num"><div><div class="rot">Para revisar hoje</div><b style="color:var(--laranja)">38</b><small><a>abrir a lista →</a></small></div><div><div class="rot">Questões hoje</div><b>149</b><small>49 dias seguidos</small></div>
<div><div class="rot">Acerto em 7 dias</div><b>73%</b><small>975 questões</small></div><div><div class="rot">Nota estimada</div><b>165<small> /220</small></b><div style="position:relative;height:4px;border-radius:2px;background:#E2DED2;margin:7px 0 3px"><i style="position:absolute;height:4px;width:75%;border-radius:2px;background:var(--roxo)"></i><i style="position:absolute;left:87.3%;top:-4px;width:2px;height:12px;background:var(--ouro)"></i></div><small style="font-size:12px">alvo 192</small></div></div>
<div class="g"><div class="cx"><h2>Hoje<a>plano →</a></h2>{hoje}</div><div class="cx"><h2>Semana<a>fechamento →</a></h2><div style="border-top:1px solid var(--fio);padding-top:13px"><b class="s" style="font-size:28px;font-weight:600">149</b> <span style="color:var(--mudo)">de 860 questões</span></div>
<div style="height:5px;border-radius:3px;background:#E2DED2;margin:9px 0 20px"><i style="display:block;height:5px;width:17.3%;border-radius:3px;background:var(--roxo)"></i></div><div style="display:grid;grid-template-columns:repeat(14,1fr);gap:7px">{bl}</div><div style="margin-top:16px;font-size:13.5px;color:var(--mudo)">› Por bloco</div></div></div></div>'''
X2='''.c{width:960px;padding-top:12px}h2{font:600 27px/1.25 NY,serif;letter-spacing:-.005em}.meta{display:flex;gap:10px;margin:10px 0 18px;font-size:13px;color:var(--mudo);align-items:center}.er{background:var(--laranja2);color:var(--lartx);font-weight:600;border-radius:20px;padding:2px 11px}
ul{padding-left:20px;font-size:16px;line-height:1.62}li{margin-bottom:7px}li::marker{color:var(--ouro)}
table{border-collapse:collapse;width:100%;margin-top:20px;font-size:15px;line-height:1.55}th{text-align:left;font-size:11.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--mudo);padding:0 20px 10px 0;border-bottom:2px solid var(--ouro)}
td{vertical-align:top;padding:15px 24px 16px 0;border-bottom:1px solid var(--linha)}td:first-child{width:235px}td:nth-child(3){width:310px;padding-right:0}td .s{font-weight:600;font-size:16.5px;line-height:1.35;display:block}
.n{color:var(--ourotx);margin-right:7px}mark{background:var(--ouro2);color:inherit;padding:1px 3px;border-radius:3px;-webkit-box-decoration-break:clone}mark.p{background:var(--laranja2)}'''
def lin(n,a,b,c): return f'<tr><td><span class="s"><span class="n">{n}</span>{a}</span></td><td>{b}</td><td>{c}</td></tr>'
M2=f'''<div class="c"><h2>Estágios de integração regional: ZPT, ALC, União Aduaneira, Mercado Comum, União…</h2><div class="meta">6 min de leitura <span class="er">errei 8×</span></div>
<ul><li><b>Conceito e origens (PDF 3, p. 3–4):</b> associação voluntária entre Estados com relações comerciais privilegiadas para obter desenvolvimento econômico conjunto e maior poder de negociação internacional (origens filosóficas/políticas em <b>Kant</b> e <b>Simón Bolívar</b>; sistematização econômica por <b>Bela Balassa</b>, década de 1960).</li><li><b>Os estágios em ordem crescente de integração (p. 4–12):</b></li></ul>
<table><tr><th>Estágio</th><th>Características essenciais</th><th>Exemplos / observações de prova</th></tr>
{lin(0,'Zona de Preferências Tarifárias (ZPT)','Concessão mútua de <b>margens de preferência</b> (reduções tarifárias parciais) intrabloco','<b>ALADI</b> hoje. <b>Não</b> <mark class="p">integra os 5 estágios originais de</mark> <b>Bela Balassa</b> (só incluir se a banca não citar Balassa)')}
{lin(1,'Área de Livre Comércio (ALC / Zona de Livre Troca)','<mark>Livre circulação interna de bens e serviços</mark> (eliminação de tarifas e barreiras não tarifárias para "substancialmente todo o comércio"), mantendo cada país sua própria política externa','<b>NAFTA / USMCA</b>; <b>CAN</b> hoje (na prática). Prevista no <b>GATT, art. XXIV, § 8º, b</b>')}
{lin(2,'União Aduaneira (UA)','Tudo da ALC + <mark>política comercial comum</mark> perante terceiros','<b>Mercosul</b> (UA <b>imperfeita</b>)')}</table></div>'''
for nome,h in (('Prévia 1 - Início',tela(['00 INÍCIO','Leitura 2026-12-21'],'00 INÍCIO','<b>00 INÍCIO</b>',M1,'<span>302 palavras</span><span>main</span>',X1)),
               ('Prévia 2 - Leitura',tela(['Leitura 2026-12-21','00 INÍCIO'],'','Painel &nbsp;/&nbsp; Dia &nbsp;/&nbsp; <b>Leitura 2026-12-21</b>',M2,'<span>1.145 palavras</span><span>main</span>',X2))):
    (S/'x.html').write_text(h)
    subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--user-data-dir='+str(S/'cr'),'--hide-scrollbars','--force-device-scale-factor=2',f'--window-size={W},{H}','--screenshot='+str(d/f'{nome}.png'),(S/'x.html').as_uri()],stderr=subprocess.DEVNULL,timeout=120)
print('ok')
