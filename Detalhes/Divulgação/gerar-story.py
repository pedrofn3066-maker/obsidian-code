"""Gera os stories da marca Nexus nas duas versões (claro e escuro), em PNG 1080x1920, no visual de folha de diário
(moldura fina em ouro, cabeçalho "Diário de estudos · Receita Federal · data", título em serifa; sem chamada nem pedido).
Uso: python3 gerar-story.py                                  plano de hoje, revisão de ontem (exemplo), contagem e capas
     python3 gerar-story.py "Questão que errei" "18 de dezembro"   só a capa, nas duas cores
     python3 gerar-story.py --plano [AAAA-MM-DD]                   "Planejamento do dia": lê a grade RFB de Painel/Slots (Grade Semanal).md
     python3 gerar-story.py --contagem [AAAA-MM-DD]                dias até a prova (PROVA_RFB e NIVEIS_DISCURSIVA do PY/plano-dia.py)
     python3 gerar-story.py --ponto "Matéria" "Pergunta" ["visto ontem" "volta em 2 dias"]   um ponto, com a resposta escondida
     python3 gerar-story.py --hoje [AAAA-MM-DD]                    "O que estudei hoje": lê Questoes/Diario e Erradas/Banco do dia
     python3 gerar-story.py --revisao [AAAA-MM-DD]                carrossel da /revisao do dia (lotes R… do log da /aula)
     python3 gerar-story.py --painel [AAAA-MM-DD]                  post no visual do painel Hoje (feed e story): lê Questoes/Diario e o log da /aula
(precisa do Chrome e do Pillow). Cores em PAL; textos no fim do laço."""
import datetime,html,os,re,subprocess,sys,tempfile,pathlib
from PIL import Image
d=pathlib.Path(__file__).resolve().parent; os.chdir(d); S=pathlib.Path(tempfile.mkdtemp())
Image.open('marca/nexus-claro.jpg').crop((340,600,1660,1175)).convert('RGB').point([min(255,int(i*255/k)) for k in (241,240,235) for i in range(256)]).save('marca/cristal-claro.jpg',quality=95)
Image.open('marca/nexus-escuro.jpg').crop((140,405,1460,980)).save('marca/cristal-escuro.jpg',quality=95)
PAL={
'claro':dict(fundo='#F4F3EE',card='#FFFFFF',linha='#E2DFD6',suave='#F1ECFB',texto='#101629',mudo='#5C6072',acao='#6F3BD0',ouro='#C9A44C',ourotx='#7A5C14',lilas='#A98BF0',neutro='#EFEDE6'),
'escuro':dict(fundo='#101629',card='#182040',linha='#2E3862',suave='#2C2358',texto='#F4F3EE',mudo='#AEB4CC',acao='#BFA6FA',ouro='#D8B65C',ourotx='#E8CB7A',lilas='#A98BF0',neutro='#232C52')}
def lum(h):
    v=[int(h[i:i+2],16)/255 for i in (1,3,5)]; v=[x/12.92 if x<=.03928 else ((x+.055)/1.055)**2.4 for x in v]
    return .2126*v[0]+.7152*v[1]+.0722*v[2]
def cr(a,b):
    a,b=sorted((lum(a),lum(b)),reverse=True); return round((a+.05)/(b+.05),1)
def shot(html,png,w,h):
    p=subprocess.Popen(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--user-data-dir='+str(S/'cr'),'--no-first-run','--hide-scrollbars','--force-device-scale-factor=1',f'--window-size={w},{h}','--screenshot='+str(d/png),(d/html).as_uri()],stderr=subprocess.DEVNULL)
    try:p.wait(40)
    except subprocess.TimeoutExpired:p.kill()
NY='@font-face{font-family:NY;src:url(file:///System/Library/Fonts/NewYork.ttf)}@font-face{font-family:NY;font-style:italic;src:url(file:///System/Library/Fonts/NewYorkItalic.ttf)}'
SERIF='NY,ui-serif,"New York",Charter,Georgia,serif'
CAPA=NY+'''*{box-sizing:border-box;margin:0}
body{width:1080px;height:1350px;overflow:hidden;position:relative;background:var(--fundo);color:var(--texto);text-align:center;font-family:"Helvetica Neue",Helvetica,sans-serif}
.mold{position:absolute;inset:56px;border:1.5px solid var(--ouro);opacity:.6}.mold i{position:absolute;inset:9px;border:1px solid var(--linha)}
img{position:absolute;top:200px;left:130px;width:820px;mix-blend-mode:var(--mix);-webkit-mask-image:radial-gradient(ellipse 50% 52% at 50% 50%,#000 78%,transparent)}
h1{position:absolute;top:660px;left:130px;right:130px;font-family:SERIF;font-weight:400;font-size:104px;line-height:1.06;letter-spacing:-.02em;text-wrap:balance}
.ln{position:absolute;top:1010px;left:0;right:0}
.orn{display:flex;align-items:center;justify-content:center;gap:18px;margin-bottom:40px}.orn i{width:120px;height:1px;background:var(--ouro)}.orn b{width:10px;height:10px;transform:rotate(45deg);border:1.5px solid var(--ouro)}
p{font-family:SERIF;font-style:italic;font-size:40px;color:var(--mudo)}'''.replace('SERIF',SERIF)
def variaveis(n,c): return ';'.join(f'--{k}:{x}' for k,x in c.items())+';--mix:'+('multiply' if n=='claro' else 'lighten')
def capa(titulo,linha):
    for n,c in PAL.items():
        f=f'Capa - {titulo} ({n})'
        (d/(f+'.html')).write_text(f'''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>{f}</title><style>:root{{{variaveis(n,c)}}}{CAPA}</style>
<div class="mold"><i></i></div><img src="marca/cristal-{n}.jpg" alt=""><h1>{titulo}</h1><div class="ln"><div class="orn"><i></i><b></b><i></i></div><p>{linha}</p></div></html>''')
        shot(f+'.html',f+'.png',1080,1350)
# Visual de folha de diário: moldura fina em ouro, cabeçalho de folha, título em serifa com a 2ª linha em itálico roxo, fios no lugar de cards.
FOLHA=NY+'''*{box-sizing:border-box;margin:0}
body{width:1080px;height:var(--h);overflow:hidden;position:relative;background:var(--fundo);color:var(--texto);font-family:"Helvetica Neue",Helvetica,sans-serif}
h1,h2,.sr{font-family:SERIF;font-weight:400}
.mold{position:absolute;inset:56px;border:1.5px solid var(--ouro);opacity:.6}.mold i{position:absolute;inset:9px;border:1px solid var(--linha)}
.pg{position:absolute;left:120px;right:120px;top:var(--top);bottom:var(--bot);display:flex;flex-direction:column}
.cab{display:flex;justify-content:space-between;font-size:20px;letter-spacing:.32em;text-transform:uppercase;color:var(--mudo);padding-bottom:18px;border-bottom:1px solid var(--texto);flex:none}
.arte{display:block;width:420px;height:183px;object-fit:cover;margin:16px auto 0;mix-blend-mode:var(--mix);-webkit-mask-image:radial-gradient(ellipse 46% 50% at 50% 50%,#000 70%,transparent);flex:none}
.arte.g{width:600px;height:261px;margin-top:40px}
.topo{margin-top:56px;flex:none}.arte+.topo{margin-top:6px}.c{text-align:center}
.k{font-size:22px;letter-spacing:.3em;text-transform:uppercase;color:var(--ourotx);margin-bottom:16px}
h1{font-size:92px;line-height:1.02;letter-spacing:-.02em}h1 em{color:var(--acao)}
.cap{font-size:21px;letter-spacing:.2em;text-transform:uppercase;color:var(--mudo)}
.rn{font-family:SERIF;font-style:italic;font-size:40px;line-height:1.1;color:var(--ouro)}
.lista{margin-top:44px;border-top:1px solid var(--texto);border-bottom:1px solid var(--texto)}
.it{display:grid;grid-template-columns:72px 1fr;column-gap:18px;padding:28px 0}.it+.it{border-top:1px solid var(--linha)}
.q{font-family:SERIF;font-size:38px;line-height:1.2;margin-top:10px}
.resp{font-family:SERIF;font-style:italic;font-size:30px;line-height:1.3;color:var(--acao);margin-top:14px}
.marca{font-size:21px;letter-spacing:.2em;text-transform:uppercase;color:var(--ourotx);margin-top:14px}
.pont{border-bottom:2px dotted var(--lilas);opacity:.75;margin-top:22px}.pont.c2{width:58%}
.esc{margin-top:auto;text-align:center;flex:none}
.esc ol{list-style:none;padding:0;display:flex;justify-content:space-between;position:relative}
.esc ol::before{content:"";position:absolute;left:9px;right:9px;top:9px;height:1px;background:var(--ouro)}
.esc li{position:relative;width:20px;display:flex;flex-direction:column;align-items:center;gap:12px;font-family:SERIF;font-size:28px}
.esc li::before{content:"";width:18px;height:18px;border-radius:50%;background:var(--fundo);border:1.5px solid var(--ouro)}.esc li:first-child::before{background:var(--ouro)}
.nota{font-family:SERIF;font-style:italic;font-size:26px;color:var(--mudo);margin-top:14px}
.num{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);column-gap:56px;align-items:end;border-top:1px solid var(--texto);border-bottom:1px solid var(--texto);padding:28px 0 32px;margin-top:40px;flex:none}
.big{font-family:SERIF;font-size:200px;line-height:.86;letter-spacing:-.04em}
.lado div{display:flex;justify-content:space-between;align-items:baseline;padding:12px 0;border-bottom:1px solid var(--linha)}.lado div:last-child{border:0}
.lado b{font-family:SERIF;font-weight:400;font-size:50px}.lado b.o{color:var(--ourotx)}
.sec{font-family:SERIF;font-style:italic;font-size:30px;color:var(--mudo);margin:30px 0 8px}
.ms{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:56px;font-size:24px;line-height:42px}
.ms div{display:flex;gap:10px;white-space:nowrap}.ms span{overflow:hidden;text-overflow:ellipsis}.ms i{flex:1;min-width:16px;border-bottom:1.5px dotted var(--mudo);opacity:.45;margin-bottom:12px}.ms b{font-family:SERIF;font-weight:400;font-size:28px}
.er{display:grid;grid-template-columns:56px 1fr;row-gap:14px;align-items:baseline}.er .rn{font-size:30px}
.er p{font-family:SERIF;font-size:32px;line-height:1.25}.er small{display:block;font-family:"Helvetica Neue",Helvetica,sans-serif;font-size:19px;letter-spacing:.2em;text-transform:uppercase;color:var(--mudo);margin-bottom:4px}
.orn{display:flex;align-items:center;justify-content:center;gap:18px;margin-top:36px}.orn i{width:120px;height:1px;background:var(--ouro)}.orn b{width:10px;height:10px;transform:rotate(45deg);border:1.5px solid var(--ouro)}
.slots{margin-top:56px;border-top:1px solid var(--texto);border-bottom:1px solid var(--texto)}
.slot{display:grid;grid-template-columns:110px 1fr 130px;align-items:baseline;padding:28px 0}.slot+.slot{border-top:1px solid var(--linha)}
.slot .rn{font-size:30px}.slot h2{font-size:46px;line-height:1.15}.slot em{display:block;font-family:SERIF;font-size:28px;color:var(--acao);margin-top:6px}.slot .cap{text-align:right}
.tot{margin-top:90px;display:flex;justify-content:center;align-items:baseline;gap:28px}.tot b{font-family:SERIF;font-weight:400;font-size:72px;letter-spacing:-.02em}
.cont{font-family:SERIF;font-size:280px;line-height:.9;letter-spacing:-.05em}
.sub{font-family:SERIF;font-style:italic;font-size:52px;color:var(--acao);margin-top:4px}
.meses{margin-top:44px;border-top:1px solid var(--texto);padding-top:32px;display:flex;flex-direction:column;gap:28px}
.mes{display:grid;grid-template-columns:110px 1fr;align-items:center}.mes>span{font-family:SERIF;font-style:italic;font-size:32px;color:var(--mudo)}
.dd{display:flex;flex-wrap:wrap;gap:5px}.dd i{width:18px;height:18px;border-radius:50%;border:1.5px solid var(--vem)}
.dd i.f,.leg i.f{background:var(--ouro);border-color:var(--ouro)}.dd i.h,.leg i.h{background:var(--acao);border-color:var(--acao)}.dd i.p,.leg i.p{border:3px solid var(--acao);transform:scale(1.3)}
.leg{display:flex;gap:34px;justify-content:flex-end;font-size:19px;letter-spacing:.2em;text-transform:uppercase;color:var(--mudo)}.leg span{display:flex;align-items:center;gap:10px}.leg i{width:14px;height:14px;border-radius:50%}
.fases{border-top:1px solid var(--linha);margin-top:40px;padding-top:22px}
.fases div{display:grid;grid-template-columns:1fr auto;align-items:baseline;font-size:26px;line-height:52px;color:var(--mudo)}.fases b{font-family:SERIF;font-weight:400;font-size:34px;color:var(--texto)}.fases .on b{color:var(--acao)}
.data{margin-top:auto;font-family:SERIF;font-size:30px;text-align:center}
.aspas{font-family:SERIF;font-size:180px;line-height:.5;color:var(--ouro);opacity:.75;margin-top:44px}
.frase{font-family:SERIF;font-size:70px;line-height:1.14;letter-spacing:-.015em;margin-top:8px}.frase em{color:var(--acao)}
.oc{margin:110px 80px 0;display:flex;flex-direction:column;align-items:center}.oc .pont{width:100%}.oc .pont.c2{width:70%}
.rod{display:flex;justify-content:center;align-items:center;gap:18px;font-size:21px;letter-spacing:.28em;text-transform:uppercase;color:var(--mudo);margin-top:auto}.rod i{width:60px;height:1px;background:var(--ouro)}.rod b{font-weight:400;color:var(--ourotx)}
.feed h1{font-size:76px}.feed .topo{margin-top:36px}.feed .big{font-size:170px}.feed .lista,.feed .num,.feed .slots{margin-top:30px}.feed .it,.feed .slot{padding:22px 0}.feed .sec{margin-top:22px}.feed .er,.feed .sec.e{display:none}
'''.replace('SERIF',SERIF)
SEM=['Segunda','Terça','Quarta','Quinta','Sexta','Sábado','Domingo']
MESES='janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro'.split()
ROMANOS=['i.','ii.','iii.','iv.','v.','vi.','vii.']
def folha(nome,corpo,dt,feed=True):
    """Grava e fotografa um story (1080x1920) e, se feed, a foto do feed (1080x1350) nas duas cores. corpo pode ter {arte} e {arte_g}."""
    for n,c in PAL.items():
        v=variaveis(n,c)+';--vem:'+('#C9C3B2' if n=='claro' else '#4A5590')
        for fmt,h,top,bot in [('Story',1920,262,250)]+([('Feed 2',1350,110,104)] if feed else []):
            f=f'{fmt} - {nome} ({n})'; st=fmt=='Story'
            b=corpo.replace('{arte}',f'<img class="arte" src="marca/cristal-{n}.jpg" alt="">' if st else '').replace('{arte_g}',f'<img class="arte g" src="marca/cristal-{n}.jpg" alt="">' if st else '')
            (d/(f+'.html')).write_text(f'''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>{f}</title><style>:root{{{v};--h:{h}px;--top:{top}px;--bot:{bot}px}}{FOLHA}</style>
<body><div class="mold"><i></i></div><div class="pg{'' if st else ' feed'}"><div class="cab"><span>Diário de estudos</span><span>Receita Federal</span><span>{dt:%d · %m · %y}</span></div>{b}</div></body></html>''')
            shot(f+'.html',f+'.png',1080,h)
def escada(): return '<div class="esc"><ol>'+''.join(f'<li>{x}</li>' for x in (1,2,4,7,15,30,60))+'</ol><p class="nota">dias até cada ponto voltar</p></div>'
def revisao_ontem():
    """Story-exemplo da revisão de ontem (perguntas fixas de 16/12)."""
    dt=datetime.date(2026,12,17)
    itens=[('Comércio Internacional','No GATT, a vantagem dada a um país vale para quem?','<p class="resp">Para o similar de todos os membros, de imediato e sem condições.</p><p class="marca">lembrei</p>'),
        ('Legislação Aduaneira','A linha de vigilância corta parte do Município. O que entra na zona?','<div class="pont"></div><div class="pont c2"></div>'),
        ('Legislação Aduaneira','REPEX: o prazo começa a contar de quando?','<div class="pont" style="width:72%"></div>')]
    corpo=('{arte}<div class="topo c"><p class="k">Revisão · quarta, 16/12</p><h1>O que ficou<br><em>de ontem</em></h1></div><div class="lista">'
        +''.join(f'<div class="it"><span class="rn">{ROMANOS[i]}</span><div><p class="cap">{m}</p><p class="q">{q}</p>{r}</div></div>' for i,(m,q,r) in enumerate(itens))
        +'</div>'+escada())
    folha('Revisão de ontem',corpo,dt)
def plano(dia):
    """Planejamento do dia a partir da grade RFB (matéria por slot e duração)."""
    dt=datetime.date.fromisoformat(dia); cofre=d.parent.parent
    t=(cofre/'Painel/Slots (Grade Semanal).md').read_text().split('— RFB (FGV)',1)[1].split('\n## ',1)[0]
    ls=[[c.strip() for c in l.strip().strip('|').split('|')] for l in t.splitlines() if l.startswith('|')]
    linha=next(l for l in ls[2:] if l[0]==SEM[dt.weekday()])
    slots=[]
    for cab,cel in zip(ls[0][1:],linha[1:]):
        if not cel: continue
        cod,mins=re.match(r'(S\d)\s*·\s*(\d+)',cab).groups(); mins=int(mins); sub=''
        if m:=re.search(r'\s+—\s+(\d+)h$',cel): mins=int(m.group(1))*60; cel=cel[:m.start()]
        if m:=re.search(r'\s*\(([^)]*)\)$',cel): sub=re.sub(r'\bLA\b','Aduaneira',re.sub(r'\bDT\b','Direito Tributário',m.group(1))); cel=cel[:m.start()]
        slots.append((cod,cel,sub,mins))
    tot=sum(s[3] for s in slots); e=html.escape
    blocos=['','um bloco','dois blocos','três blocos','quatro blocos','cinco blocos','seis blocos'][len(slots)]
    corpo=(f'<div class="topo c"><p class="k">{SEM[dt.weekday()]}</p><h1>Planejamento<br><em>do dia</em></h1><div class="orn"><i></i><b></b><i></i></div></div><div class="slots">'
        +''.join(f'<div class="slot"><span class="rn">{cod}</span><div><h2>{e(m)}</h2>'+(f'<em>{e(s[:1].upper()+s[1:])}</em>' if s else '')+f'</div><span class="cap">{mi} min</span></div>' for cod,m,s,mi in slots)
        +f'</div><div class="tot"><b>{tot//60}h{tot%60:02d}</b><span class="nota">em {blocos}</span></div>')
    folha('Plano do dia',corpo,dt)
    print(dia,[(s[0],s[1],s[3]) for s in slots])
def contagem(dia):
    """Dias até a prova: um ponto por dia do edital à prova e as fases da discursiva (do PY/plano-dia.py)."""
    dt=datetime.date.fromisoformat(dia); py=(d.parent.parent/'PY/plano-dia.py').read_text()
    prova=datetime.date(*map(int,re.search(r'^PROVA_RFB = date\((\d+), (\d+), (\d+)\)',py,re.M).groups()))
    fases=[(datetime.date(int(a),int(b),int(c)),n) for a,b,c,n in re.findall(r'\(date\((\d+), (\d+), (\d+)\), "([^"]+)"',py.split('NIVEIS_DISCURSIVA = [',1)[1].split(']',1)[0])]
    edital=datetime.date(2026,12,18); falta=(prova-dt).days
    meses=[]; x=edital
    while x<=prova:
        if not meses or meses[-1][0]!=x.month: meses.append((x.month,[]))
        meses[-1][1].append('f' if x<dt else 'h' if x==dt else 'p' if x==prova else ''); x+=datetime.timedelta(1)
    ini=edital; fs=''
    for fim,n in fases:
        fs+=f'<div class="{"on" if ini<=dt<=fim else ""}"><b>{n[:1].upper()+n[1:]}</b><span>até '+('a prova' if fim==prova else f'{fim:%d/%m}')+'</span></div>'; ini=fim+datetime.timedelta(1)
    corpo=(f'<div class="topo c"><p class="k">Edital de {edital:%d/%m} · FGV</p><div class="cont">{falta}</div><p class="sub">{"dia" if falta==1 else "dias"} até a prova</p></div>'
        '<div class="meses">'+''.join(f'<div class="mes"><span>{MESES[m-1][:3]}</span><div class="dd">'+''.join(f'<i class="{k}"></i>' for k in ks)+'</div></div>' for m,ks in meses)
        +'<div class="leg"><span><i class="f"></i>feito</span><span><i class="h"></i>hoje</span><span><i class="p"></i>prova</span></div></div>'
        f'<div class="fases"><p class="sec" style="margin-top:0">Discursiva, por fase</p>{fs}</div>'
        f'<p class="data">{["segunda-feira","terça-feira","quarta-feira","quinta-feira","sexta-feira","sábado","domingo"][prova.weekday()]}, {prova.day} de {MESES[prova.month-1]} de {prova.year}</p>')
    folha('Até a prova',corpo,dt,feed=False)
    print(dia,falta,'dias até',prova)
def ponto(materia,pergunta,visto='',volta=''):
    """Um ponto só, com a resposta escondida. A última frase da pergunta sai em itálico roxo."""
    e=html.escape; p=pergunta.strip(); i=p.rstrip('?.').rfind('. ')
    frase=e(p) if i<0 else e(p[:i+1])+' <em>'+e(p[i+2:])+'</em>'
    corpo=(f'{{arte_g}}<div class="topo c"><p class="k">{e(materia)}</p><div class="aspas">“</div><p class="frase">{frase}</p></div>'
        '<div class="oc"><div class="pont"></div><div class="pont c2"></div><p class="nota" style="font-size:30px;margin-top:40px">tento lembrar antes de abrir</p></div>'
        +(f'<div class="rod"><span>{e(visto)}</span><i></i><b>{e(volta)}</b></div>' if visto or volta else ''))
    folha('Um ponto',corpo,datetime.date.today(),feed=False)
NOMES={'CASP':'Contabilidade Pública','Contabilidade Avançada e de Custos':'Cont. Avançada e Custos','Legislação Tributária Federal':'Leg. Tributária Federal','Macro Economia':'Macroeconomia','Micro e Finanças Públicas':'Microeconomia','Administração e Governança Pública':'Administração Pública','Tecnologia da Informação':'TI'}
def hoje(dia):
    cofre=d.parent.parent; mat={}; ac=0; tempo=0; sem_tempo=False
    campo=lambda t,k:(m.group(1).strip().strip('"') if (m:=re.search(rf'^{k}:[ \t]*(.*)$',t,re.M)) else '')
    for a in sorted((cofre/'Questoes/Diario').glob(f'{dia}*.md')):
        x=a.read_text(); q=int(campo(x,'total') or 0)
        m=campo(x,'materia'); m='Fluência de Dados' if m.startswith('Fluência') else NOMES.get(m,m)
        mat[m]=mat.get(m,0)+q; ac+=int(campo(x,'acertos') or 0)
        if campo(x,'tempo_min'): tempo+=int(campo(x,'tempo_min'))
        else: sem_tempo=True
    if not mat: sys.exit(f'Nada no Diario em {dia}.')
    erros={}
    for a in sorted((cofre/'Erradas/Banco').glob(f'{dia}*.md')):
        x=a.read_text(); m=re.sub(r'^P\d - ','',campo(x,'nota')) or campo(x,'materia'); m=NOMES.get(m,m)
        if campo(x,'situacao')!='dominado': erros.setdefault(m,campo(x,'tema'))
    erros=sorted(erros.items(),key=lambda e:len(e[1]))[:3]
    tot=sum(mat.values()); ms=sorted(mat.items(),key=lambda e:(-e[1],e[0])); resto=len(ms)-14
    horas=f'{tempo//60}h{tempo%60:02d}' if tempo>=60 else tempo
    ns=[(tot,'questões'),(ac,'acertos'),(len(mat),'matérias')]+([] if sem_tempo else [(horas,'de treino' if tempo>=60 else 'minutos')])
    dt=datetime.date.fromisoformat(dia)
    sem=['Segunda','Terça','Quarta','Quinta','Sexta','Sábado','Domingo'][dt.weekday()]
    mes='janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro'.split()[dt.month-1]
    capa('O que estudei hoje',f'{dt.day} de {mes}'); e=html.escape; cap=lambda t:t[:1].upper()+t[1:]
    corpo=(f'<div class="topo"><p class="k">Fechamento · {sem.lower()}</p><h1>O que estudei<br><em>hoje</em></h1></div>'
        f'<div class="num"><div><div class="big">{tot}</div><p class="cap" style="margin-top:14px">questões</p></div><div class="lado">'
        +''.join(f'<div><span class="cap">{b}</span><b class="{"o" if i==0 else ""}">{a}</b></div>' for i,(a,b) in enumerate(ns[1:]))
        +'</div></div><p class="sec">Por matéria</p><div class="ms">'+''.join(f'<div><span>{e(a)}</span><i></i><b>{b}</b></div>' for a,b in ms[:14])+'</div>'
        +(f'<p class="nota">e mais {resto} matérias</p>' if resto>0 else '')
        +('<p class="sec e">O que errei e anotei</p><div class="er">'+''.join(f'<span class="rn">{ROMANOS[i]}</span><p><small>{e(m)}</small>{e(cap(x))}</p>' for i,(m,x) in enumerate(erros))+'</div>' if erros else ''))
    folha('O que estudei hoje',corpo,dt)
    print(dia,f'{ac}/{tot}',len(mat),'matérias',tempo,'min',erros)
PAINEL={'claro':dict(fundo='#FAF8F5',card='#FFFFFF',cab='#E8EEF2',col='#EEF4F7',linha='#DCE3E8',texto='#1B1F24',mudo='#5E6670',h1='#1F4E9A',h2='#D2541A',link='#0F5E6E',azul='#E2EEF2'),
'escuro':dict(fundo='#1E1F22',card='#25272B',cab='#2D3238',col='#282C31',linha='#3A3F46',texto='#E6E6E6',mudo='#A0A7B0',h1='#7FA8F0',h2='#F08A55',link='#6FC3D3',azul='#24383F')}
CSSP='''*{box-sizing:border-box;margin:0}
body{width:1080px;height:var(--h);overflow:hidden;background:var(--fundo);color:var(--texto);font-family:Inter,"SF Pro Text","Helvetica Neue",sans-serif;padding:var(--pad) 64px 0}
h1{font-size:62px;font-weight:700;color:var(--h1);padding-bottom:14px;border-bottom:3px solid var(--h1)}
.dt{font-size:28px;color:var(--mudo);margin-top:20px}
h2{font-size:42px;font-weight:700;color:var(--h2);padding-bottom:10px;border-bottom:2px solid var(--h2);margin:var(--gap) 0 26px}
table{width:100%;border-collapse:separate;border-spacing:0;border:2px solid var(--linha);border-radius:14px;overflow:hidden;background:var(--card)}
th{background:var(--cab);font-size:21px;letter-spacing:.08em;text-transform:uppercase;font-weight:600;text-align:left;padding:18px 22px;border-bottom:3px solid var(--link)}
td{font-size:28px;padding:20px 22px;border-bottom:2px solid var(--linha);vertical-align:middle}
tr:last-child td{border-bottom:0}.big td{font-size:40px;font-weight:600}
td.m{color:var(--link);font-weight:600;background:var(--col);width:300px}td.n,th.n{text-align:center;width:90px}
.p{display:inline-block;background:var(--azul);color:var(--link);font-weight:600;border-radius:10px;padding:3px 12px;font-size:26px}.big .p{font-size:36px}
ul{padding-left:26px}li{font-size:25px;line-height:1.45}
.mais{font-size:26px;color:var(--mudo);margin-top:18px}
.f{position:absolute;bottom:var(--bot);left:0;right:0;text-align:center;font-size:23px;letter-spacing:.08em;color:var(--mudo)}'''
SIGLAS={'II':'Imposto de Importação','IE':'Imposto de Exportação','IR':'Imposto de Renda','ITR':'ITR','IOF':'IOF','IPI':'IPI'}
def curto(h):
    """Nome curto de assunto a partir do heading: sem marcador, numeração, parênteses e o detalhe depois dos dois-pontos."""
    h=re.sub(r'\([^)]*\)','',re.sub(r'^(- |\d+\.\s*)','',h.strip())).strip(' ;.,')
    if ':' in h:
        a,b=h.split(':',1); a=a.strip(); h=SIGLAS.get(a,a) if len(a)>=4 or a in SIGLAS else a+': '+b.split(',')[0].split(';')[0].strip()
    if h.isupper() and ' ' in h: h=h.capitalize()
    h=h[:1].upper()+h[1:]
    return h if len(h)<=34 else h[:34].rsplit(' ',1)[0].rstrip(' ,;e')+'…'
def painel(dia):
    """Post no visual do painel Hoje: total do dia (questões, acerto, assuntos, tempo) e as 4 matérias com mais questões."""
    cofre=d.parent.parent; mat={}; assuntos=set(); tempo=0; sem_tempo=False
    campo=lambda t,k:(m.group(1).strip().strip('"') if (m:=re.search(rf'^{k}:[ \t]*(.*)$',t,re.M)) else '')
    for a in sorted((cofre/'Questoes/Diario').glob(f'{dia}*.md')):
        x=a.read_text(); fm=x.split('---')[1] if x.startswith('---') else x
        m=campo(fm,'materia'); m='Fluência de Dados' if m.startswith('Fluência') else NOMES.get(m,m)
        v=mat.setdefault(m,dict(q=0,ac=0,ls=[])); v['q']+=int(campo(fm,'total') or 0); v['ac']+=int(campo(fm,'acertos') or 0)
        ls=re.findall(r'^  - "?(.*?)"?$',fm.split('assuntos:',1)[1].split('\n',1)[1] if 'assuntos:' in fm else '',re.M)
        ls=[l for l in ls if l]; assuntos|=set(ls); v['ls']+=ls
        if campo(fm,'tempo_min'): tempo+=int(campo(fm,'tempo_min'))
        else: sem_tempo=True
    if not mat: sys.exit(f'Nada no Diario em {dia}.')
    cont={}  # questões por heading no log da /aula, para escolher os 2 assuntos de cada matéria
    log=cofre/'Questoes/Aula'/f'{dia}.md'
    if log.exists():
        for nota,h in re.findall(r'^\|[^|]*\|\s*\[\[P\d - ([^#\]]+)#([^\]|]+)',log.read_text(),re.M):
            k=NOMES.get(nota.strip(),nota.strip()); cont.setdefault(k,{}); cont[k][h]=cont[k].get(h,0)+1
    tot=sum(v['q'] for v in mat.values()); ac=sum(v['ac'] for v in mat.values())
    top=sorted(mat.items(),key=lambda e:(-e[1]['q'],e[0]))[:4]; resto=len(mat)-len(top)
    pc=lambda a,b:f'{100*a/b:.1f}'.replace('.',',').replace(',0','')+'%' if b else '—'
    linhas=''
    for m,v in top:
        hs=sorted(cont.get(m,{}).items(),key=lambda e:-e[1]); nomes=[]
        for h in [h for h,_ in hs]+v['ls']:
            c=curto(h)
            if c and c not in nomes: nomes.append(c)
            if len(nomes)==2: break
        linhas+=f'<tr><td class="m">{html.escape(m)}</td><td><ul>'+''.join(f'<li>{html.escape(x)}</li>' for x in nomes)+f'</ul></td><td class="n">{v["q"]}</td><td class="n"><span class="p">{round(100*v["ac"]/v["q"]) if v["q"] else 0}%</span></td></tr>'
    horas=(f'{tempo//60}h{tempo%60:02d}' if tempo>=60 else f'{tempo} min') if tempo else '—'
    dt=datetime.date.fromisoformat(dia)
    sem=['Segunda-feira','Terça-feira','Quarta-feira','Quinta-feira','Sexta-feira','Sábado','Domingo'][dt.weekday()]
    mes='janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro'.split()[dt.month-1]
    corpo=(f'<h1>Hoje</h1><p class="dt">{sem}, {dt.day} de {mes}</p><h2>Total do dia</h2>'
        '<table class="big"><tr><th>Questões</th><th>Acerto</th><th>Assuntos</th><th>Tempo</th></tr>'
        f'<tr><td>{tot}</td><td><span class="p">{pc(ac,tot)}</span></td><td>{len(assuntos)}</td><td>{horas}</td></tr></table>'
        f'<h2>Onde mais treinei</h2><table><tr><th>Matéria</th><th>Assuntos</th><th class="n">Q</th><th class="n">%</th></tr>{linhas}</table>'
        +(f'<p class="mais">e mais {resto} {"matéria" if resto==1 else "matérias"} em doses curtas</p>' if resto>0 else '')
        +'<p class="f">nexus · diário de estudos</p>')
    for fmt,(h,pad,gap,bot) in {'Feed':(1350,60,42,36),'Story':(1920,220,64,180)}.items():
        for n,c in PAINEL.items():
            v=';'.join(f'--{k}:{x}' for k,x in c.items())+f';--h:{h}px;--pad:{pad}px;--gap:{gap}px;--bot:{bot}px'
            f=f'{fmt} - Painel {dt:%d-%m} ({n})'
            (d/(f+'.html')).write_text(f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>{f}</title><style>:root{{{v}}}{CSSP}</style><body>{corpo}</body></html>')
            shot(f+'.html',f+'.png',1080,h)
    print(dia,f'{ac}/{tot}',len(mat),'matérias',len(assuntos),'assuntos',tempo,'min'+(' (há caderno sem tempo_min)' if sem_tempo else ''))
    for m,v in top: print(' ',m,v['q'])
REV='''
.rods{margin-top:56px;border-bottom:1px solid var(--texto)}.rd{display:flex;align-items:center;gap:12px;padding:18px 0;border-top:1px solid var(--linha)}
.rd>span{width:170px;font-family:SERIF;font-style:italic;font-size:30px;color:var(--mudo)}.rd i{width:26px;height:26px;border-radius:50%;background:var(--ouro);border:1.5px solid var(--ouro)}
.rd i.x{background:transparent;border-color:var(--mudo)}.rd b{margin-left:auto;font-family:SERIF;font-weight:400;font-size:34px}
.lead{font-family:SERIF;font-style:italic;font-size:30px;line-height:1.35;color:var(--mudo);margin-top:20px}
.tl{margin-top:8px}.tl .it{grid-template-columns:150px 1fr;align-items:baseline}.tl .rn{font-size:28px}.tl p{font-family:SERIF;font-size:34px;line-height:1.3}.tl .ok p{color:var(--acao);font-style:italic}
.term{margin-top:34px;border-top:1px solid var(--texto);border-bottom:1px solid var(--linha);padding:22px 0;font-family:Menlo,monospace;font-size:24px;line-height:1.65;color:var(--mudo)}.term b{color:var(--acao);font-weight:400}
.passos .it{grid-template-columns:64px 1fr;padding:22px 0}.passos p{font-family:SERIF;font-size:33px;line-height:1.3}
'''.replace('SERIF',SERIF)
def folha_feed(arquivo,corpo,dt):
    """Uma foto de carrossel (1080x1350) no visual de folha, nas duas cores."""
    for n,c in PAL.items():
        f=f'{arquivo} ({n})'; v=variaveis(n,c)+';--vem:'+('#C9C3B2' if n=='claro' else '#4A5590')
        (d/(f+'.html')).write_text(f'''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>{f}</title><style>:root{{{v};--h:1350px;--top:110px;--bot:104px}}{FOLHA}{REV}</style>
<body><div class="mold"><i></i></div><div class="pg feed"><div class="cab"><span>Diário de estudos</span><span>Receita Federal</span><span>{dt:%d · %m · %y}</span></div>{corpo}</div></body></html>''')
        shot(f+'.html',f+'.png',1080,1350)
def revisao(dia):
    """Carrossel da /revisao do dia: capa, placar por rodada, pontos firmes, o erro que voltou e como a revisão funciona."""
    cofre=d.parent.parent; log=cofre/'Questoes/Aula'/f'{dia}.md'
    if not log.exists(): sys.exit(f'Sem log da /aula em {dia}.')
    rows=[[c.strip() for c in l.split('|')[1:-1]] for l in log.read_text().splitlines() if re.match(r'^\| *R\d+ *\|',l)]
    if not rows: sys.exit(f'Nenhum lote R… em {dia}.')
    mat=lambda r:(lambda n:NOMES.get(n,n))(re.search(r'P\d - ([^#\]]+)',r[1]).group(1).strip())
    ok=[r for r in rows if r[7]=='certa']; tot=len(rows); seg=sum(int(r[12]) for r in rows if r[12].isdigit())
    lotes={}
    for r in rows: lotes.setdefault(r[0],[]).append(r[7]=='certa')
    cap=lambda t:t[:1].upper()+t[1:]; e=html.escape
    dt=datetime.date.fromisoformat(dia)
    capa('Revisão do dia',f'{dt.day} de {MESES[dt.month-1]}')
    rod=''.join(f'<div class="rd"><span>Rodada {i}</span>'+''.join(f'<i class="{"" if x else "x"}"></i>' for x in v)+f'<b>{sum(v)}/{len(v)}</b></div>' for i,v in enumerate(lotes.values(),1))
    s2=(f'<div class="topo"><p class="k">Revisão · {SEM[dt.weekday()].lower()}</p></div>'
        f'<div class="num" style="margin-top:0;border-top:0;padding-top:8px"><div><div class="big" style="font-size:300px">{len(ok)}<span style="font-size:.42em;color:var(--mudo)">/{tot}</span></div><p class="cap" style="margin-top:14px">acertos em pontos já estudados</p></div><div class="lado">'
        f'<div><span class="cap">rodadas</span><b>{len(lotes)}</b></div><div><span class="cap">matérias</span><b>{len({mat(r) for r in rows})}</b></div><div><span class="cap">minutos</span><b>{round(seg/60)}</b></div></div></div>'
        f'<div class="rods">{rod}</div><div class="leg" style="margin-top:auto"><span><i class="f"></i>acertei</span><span><i style="border:1.5px solid var(--mudo)"></i>errei</span></div>')
    vistos=set(); firmes=[]
    for r in sorted(ok,key=lambda r:(r[9]!='!',{'avançado':0,'intermediário':1}.get(r[10],2),len(r[2]))):
        if mat(r) in vistos: continue
        vistos.add(mat(r)); firmes.append(r)
        if len(firmes)==3: break
    s3=('<div class="topo"><h1>O que ficou<br><em>firme</em></h1><p class="lead">Três dos acertos de hoje, em matérias diferentes.</p></div><div class="lista">'
        +''.join(f'<div class="it"><span class="rn">{ROMANOS[i]}</span><div><p class="cap">{e(mat(r))}</p><p class="q">{e(cap(r[2]))}</p><p class="marca">{"com certeza" if r[9]=="!" else e(r[10])}</p></div></div>' for i,r in enumerate(firmes))+'</div>')
    volta=None
    for i,r in enumerate(rows):
        if r[7]=='errada':
            depois=[x for x in rows[i+1:] if x[2]==r[2] and x[7]=='certa']
            if depois: volta=(r,depois[0]); break
    if volta:
        a,b=volta; na,nb=list(lotes).index(a[0])+1,list(lotes).index(b[0])+1
        s4=(f'<div class="topo"><h1>O erro voltou<br><em>na mesma sessão</em></h1></div>'
            f'<div class="lista" style="margin-top:34px"><div class="it" style="grid-template-columns:1fr"><div><p class="cap">{e(mat(a))}</p><p class="q">{e(cap(a[2]))}</p></div></div></div>'
            f'<div class="tl"><div class="it"><span class="rn">Rodada {na}</span><p>Marquei {e(a[5])}; era {e(a[6])}.</p></div>'
            f'<div class="it"><span class="rn">Correção</span><p>Pela minha nota no Obsidian, com o link do tópico.</p></div>'
            f'<div class="it ok"><span class="rn">Rodada {nb}</span><p>Outra questão, mesmo ponto: acertei.</p></div></div>{escada()}')
    else: s4=None
    s5=('<div class="topo"><h1>Como a revisão<br><em>acontece</em></h1></div>'
        '<div class="term"><b>&gt; /revisao</b><br>lendo o cofre…<br>'+f'{tot} pontos vistos e ainda não fixados<br>rodada 1 · {len(lotes[next(iter(lotes))])} questões no estilo FGV</div>'
        '<div class="passos">'+''.join(f'<div class="it"><span class="rn">{ROMANOS[i]}</span><p>{t}</p></div>' for i,t in enumerate([
            'O Claude Code lê o meu cofre do Obsidian e separa o que já estudei e ainda não fixei.',
            'Rodadas curtas, misturando matérias, no estilo da banca.',
            'A correção sai da minha própria nota e da lei, nunca de memória.',
            'Cada resposta fica registrada, e o cofre decide quando o ponto volta.']))+'</div>')
    for i,corpo in enumerate([s2,s3,s4,s5],2):
        if corpo: folha_feed(f'Feed {i} - Revisão {dt:%d-%m}',corpo,dt)
    print(dia,f'{len(ok)}/{tot}',{k:f'{sum(v)}/{len(v)}' for k,v in lotes.items()},round(seg/60),'min','volta:',bool(volta))
HOJE_ISO=datetime.date.today().isoformat(); arg=lambda:sys.argv[2] if len(sys.argv)>2 else HOJE_ISO
if sys.argv[1:2]==['--revisao']: revisao(arg()); sys.exit()
if sys.argv[1:2]==['--painel']: painel(arg()); sys.exit()
if sys.argv[1:2]==['--hoje']: hoje(arg()); sys.exit()
if sys.argv[1:2]==['--plano']: plano(arg()); sys.exit()
if sys.argv[1:2]==['--contagem']: contagem(arg()); sys.exit()
if sys.argv[1:2]==['--ponto']:
    if len(sys.argv)<4: sys.exit('Uso: --ponto "Matéria" "Pergunta" ["visto ontem" "volta em 2 dias"]')
    ponto(*sys.argv[2:6]); sys.exit()
if len(sys.argv)>1:
    capa(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else 'diário de estudos'); sys.exit()
dt=datetime.date.today()
capa('Planejamento do dia',f'{dt.day} de {MESES[dt.month-1]}'); capa('Revisão de ontem','17 de dezembro')
plano(HOJE_ISO); revisao_ontem(); contagem(HOJE_ISO)
