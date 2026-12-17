"""Gera os stories (plano do dia e revisão de ontem) nas duas versões da marca Nexus (claro e escuro), em PNG 1080x1920.
Uso: python3 gerar-story.py                                  stories, capas e segunda foto do feed (1080x1350)
     python3 gerar-story.py "Questão que errei" "18 de dezembro"   só a capa, nas duas cores
     python3 gerar-story.py --hoje [AAAA-MM-DD]                    "O que estudei hoje": lê Questoes/Diario e Erradas/Banco do dia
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
CSS='''*{box-sizing:border-box;margin:0}
body{width:1080px;height:1920px;overflow:hidden;position:relative;background:var(--fundo);color:var(--texto);font-family:"Helvetica Neue",Helvetica,sans-serif}
.arte{position:absolute;top:96px;left:205px;width:670px;mix-blend-mode:var(--mix);-webkit-mask-image:radial-gradient(ellipse 50% 52% at 50% 50%,#000 78%,transparent)}
.txt{position:absolute;top:398px;left:60px;right:60px;text-align:center}
h1{font-family:ui-serif,"New York",Charter,serif;font-size:66px;line-height:1.14;font-weight:500;letter-spacing:-.015em}h1 em{font-style:normal;color:var(--acao)}
.plano{position:absolute;top:578px;left:60px;right:60px}
.l{display:flex;align-items:center;gap:14px}.sp{flex:1}
.dia{font-size:42px;font-weight:700}.mudo{font-size:26px;color:var(--mudo)}
.barra{margin-top:16px;font-size:25px}.barra b{font-size:28px;margin-right:4px}
.p{border:2px solid var(--linha);background:var(--card);border-radius:99px;padding:5px 17px;color:var(--mudo)}.p b{font-size:25px;color:var(--texto)}
.tr{height:8px;border-radius:8px;background:var(--linha);margin:16px 0 22px}.tr i{display:block;height:8px;width:13.3%;border-radius:8px;background:var(--ouro)}
.slot{background:var(--card);border:2px solid var(--linha);border-radius:30px;padding:26px 28px 28px}
.cod{background:var(--suave);color:var(--acao);font-weight:700;font-size:30px;border-radius:13px;padding:9px 16px}
.slot h2{font-size:40px;line-height:1.15;font-weight:700}
.parou{background:var(--neutro);border-radius:16px;padding:11px 20px;font-size:26px;color:var(--mudo);margin-top:18px}.parou b{color:var(--texto)}
.cat{margin:20px 0 10px}.cat h3{font-size:23px;letter-spacing:.07em;color:var(--mudo);font-weight:700}
.cmd{font-family:Menlo,monospace;font-size:23px;color:var(--acao);background:var(--suave);border-radius:11px;padding:7px 15px}
.it{border:2px solid var(--linha);border-left:10px solid var(--c);border-radius:18px;padding:15px 18px;display:grid;grid-template-columns:38px 1fr;gap:9px 16px}
.it+.it{margin-top:11px}.bx{width:34px;height:34px;border:3px solid var(--mudo);border-radius:8px;margin-top:3px}
.it strong{font-size:30px;line-height:1.28;font-weight:600}.it .l{grid-column:2;gap:12px}
.selo{font-size:23px;color:var(--mudo);background:var(--neutro);border-radius:9px;padding:4px 13px}.selo.o{color:var(--ourotx)}
.t{font-size:24px;color:var(--mudo)}
.fim{position:absolute;top:1640px;left:60px;right:60px;text-align:center;font-size:25px;letter-spacing:.04em;color:var(--mudo)}
.r{border:2px solid var(--linha);background:var(--card);border-radius:22px;padding:24px 28px;margin-top:16px}
.r small{display:block;font-size:24px;color:var(--mudo);margin-bottom:7px}
.r strong{display:block;font-family:ui-serif,"New York",Charter,serif;font-size:36px;line-height:1.28;font-weight:500}
.r p{font-size:30px;line-height:1.4;margin-top:13px;color:var(--mudo)}.r p b{color:var(--acao);font-weight:600}
.r .l{margin-top:16px}.m{font-size:24px;color:var(--mudo);border:2px solid var(--linha);border-radius:99px;padding:5px 18px}
.m.on{background:var(--acao);border-color:var(--acao);color:var(--card)}
.oculta{display:block;height:20px;border-radius:6px;background:var(--suave);margin-top:18px}.oculta+.oculta{margin-top:11px;width:62%}
.esc{position:absolute;top:1496px;left:60px;right:60px;text-align:center;font-size:25px;color:var(--mudo)}
.esc ol{list-style:none;padding:0;display:flex;justify-content:space-between;position:relative;margin-bottom:14px}
.esc ol::before{content:"";position:absolute;left:20px;right:20px;top:9px;height:2px;background:var(--ouro)}
.esc li{position:relative;width:60px;padding-top:30px;font-size:27px;color:var(--texto)}
.esc li::before{content:"";position:absolute;left:20px;top:0;width:20px;height:20px;border-radius:50%;background:var(--fundo);border:3px solid var(--ouro)}.esc li:first-child::before{background:var(--ouro)}'''
def it(t,selo,tempo,c,q=True,o=''):
    return f'<div class="it" style="--c:{c}"><span class="bx"></span><strong>{t}</strong><div class="l"><span class="selo {o}">{selo}</span>'+('<span class="cmd">abrir questões</span>' if q else '')+f'<span class="sp"></span><span class="t">{tempo}</span></div></div>'
def shot(html,png,w,h):
    p=subprocess.Popen(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--user-data-dir='+str(S/'cr'),'--no-first-run','--hide-scrollbars','--force-device-scale-factor=1',f'--window-size={w},{h}','--screenshot='+str(d/png),(d/html).as_uri()],stderr=subprocess.DEVNULL)
    try:p.wait(40)
    except subprocess.TimeoutExpired:p.kill()
CAPA='''*{box-sizing:border-box;margin:0}
body{width:1080px;height:1350px;overflow:hidden;position:relative;background:var(--fundo);color:var(--texto);text-align:center;font-family:"Helvetica Neue",Helvetica,sans-serif}
img{position:absolute;top:200px;left:130px;width:820px;mix-blend-mode:var(--mix);-webkit-mask-image:radial-gradient(ellipse 50% 52% at 50% 50%,#000 78%,transparent)}
h1{position:absolute;top:660px;left:130px;right:130px;font-family:ui-serif,"New York",Charter,serif;font-weight:500;font-size:104px;line-height:1.1;letter-spacing:-.02em;text-wrap:balance}
p{font-size:36px;color:var(--mudo)}
div{position:absolute;top:1010px;left:0;right:0}
i{display:block;width:360px;height:2px;margin:0 auto 46px;position:relative;background:linear-gradient(90deg,transparent,var(--ouro) 44%,transparent 44%,transparent 56%,var(--ouro) 56%,transparent)}
i::after{content:"";position:absolute;left:173px;top:-6px;width:14px;height:14px;border-radius:50%;background:var(--ouro)}'''
FEED='''body{height:1350px}.arte,.txt{display:none}.plano{top:130px}.esc{top:1048px}.fim{top:1236px}'''
def variaveis(n,c): return ';'.join(f'--{k}:{x}' for k,x in c.items())+';--mix:'+('multiply' if n=='claro' else 'lighten')
def capa(titulo,linha):
    for n,c in PAL.items():
        f=f'Capa - {titulo} ({n})'
        (d/(f+'.html')).write_text(f'''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>{f}</title><style>:root{{{variaveis(n,c)}}}{CAPA}</style>
<img src="marca/cristal-{n}.jpg" alt=""><h1>{titulo}</h1><div><i></i><p>{linha}</p></div></html>''')
        shot(f+'.html',f+'.png',1080,1350)
def feed(h,nome):
    f=d/'.feed.html'
    f.write_text(h.replace('</style>',FEED+'</style>')); shot(f.name,nome+'.png',1080,1350); f.unlink()
HOJE='''
.ns{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:16px;margin-top:20px}
.n{background:var(--card);border:2px solid var(--linha);border-radius:22px;padding:20px 24px;font-size:26px;color:var(--mudo)}
.n b{display:block;font-family:ui-serif,"New York",Charter,serif;font-weight:500;font-size:64px;line-height:1.1;color:var(--texto)}.n:first-child b{color:var(--acao)}
h3{font-size:26px;font-weight:600;color:var(--mudo);margin:28px 0 10px}
.ms{display:grid;grid-template-columns:1fr 1fr;column-gap:48px}.ms div{display:flex;justify-content:space-between;font-size:28px;line-height:47px;border-bottom:2px solid var(--linha);white-space:nowrap}.ms span{color:var(--mudo)}
.es p{border-left:6px solid var(--ouro);padding:2px 0 2px 22px;margin-top:16px;font-family:ui-serif,"New York",Charter,serif;font-size:32px;line-height:1.25}
.es small{display:block;font-family:"Helvetica Neue",sans-serif;font-size:23px;color:var(--mudo);margin-bottom:3px}'''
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
    capa('O que estudei hoje',f'{dt.day} de {mes}'); e=html.escape
    corpo=(f'<div class="l"><span class="dia">{sem}, {dt:%d/%m}</span></div><div class="ns">'+''.join(f'<div class="n"><b>{a}</b>{b}</div>' for a,b in ns)+'</div>'
        '<h3>Questões por matéria</h3><div class="ms">'+''.join(f'<div>{e(a)}<span>{b}</span></div>' for a,b in ms[:14])+'</div>'
        +(f'<h3>e mais {resto} matérias</h3>' if resto>0 else '')
        +('<h3>O que errei e anotei</h3><div class="es">'+''.join(f'<p><small>{e(m)}</small>{e(x[:1].upper()+x[1:])}</p>' for m,x in erros)+'</div>' if erros else ''))
    for n,c in PAL.items():
        h=f'''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>O que estudei hoje ({n})</title><style>:root{{{variaveis(n,c)}}}{CSS}{HOJE}</style>
<img class="arte" src="marca/cristal-{n}.jpg" alt=""><div class="txt"><h1>O que<br><em>estudei hoje</em></h1></div>
<div class="plano">{corpo}</div><p class="fim">diário de estudos</p></html>'''
        f=f'Story - O que estudei hoje ({n})'; (d/(f+'.html')).write_text(h); shot(f+'.html',f+'.png',1080,1920); feed(h,f'Feed 2 - O que estudei hoje ({n})')
    print(dia,f'{ac}/{tot}',len(mat),'matérias',tempo,'min',erros)
if sys.argv[1:2]==['--hoje']:
    hoje(sys.argv[2] if len(sys.argv)>2 else datetime.date.today().isoformat()); sys.exit()
if len(sys.argv)>1:
    capa(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else 'diário de estudos'); sys.exit()
capa('Planejamento do dia','17 de dezembro'); capa('Revisão de ontem','17 de dezembro')
for n,c in PAL.items():
    v=';'.join(f'--{k}:{x}' for k,x in c.items())+';--mix:'+('multiply' if n=='claro' else 'lighten')
    print(n,{k:cr(*x) for k,x in dict(texto=(c['texto'],c['card']),mudo=(c['mudo'],c['card']),mudo_selo=(c['mudo'],c['neutro']),acao=(c['acao'],c['suave']),ouro=(c['ourotx'],c['fundo'])).items()})
    h=f'''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>Story Plano do dia ({n})</title><style>:root{{{v}}}{CSS}</style>
<img class="arte" src="marca/cristal-{n}.jpg" alt="">
<div class="txt"><h1>Planejamento do dia<br><em>com o Nexus</em></h1></div>
<div class="plano"><div class="l"><span class="dia">Quinta, 17/12</span><span class="sp"></span><span class="mudo">semana 2</span></div>
<div class="l barra"><b>2 de 15 feitos</b><span class="p"><b>S2</b> 0/4</span><span class="p"><b>S3</b> 2/4</span><span class="p"><b>S4</b> 0/2</span><span class="p"><b>S5</b> 0/5</span></div><div class="tr"><i></i></div>
<div class="slot"><div class="l"><span class="cod">S2</span><h2>Legislação Aduaneira</h2><span class="sp"></span><span class="mudo">90 min</span></div>
<div class="parou">› <b>Onde parou</b> · Legislação Aduaneira (16/12)</div>
<div class="l cat"><h3>FAZER QUESTÕES</h3><span class="sp"></span><span class="cmd">/slot S2</span></div>
{it('Jurisdição aduaneira e controle de veículos','nunca testado','0–25 min','var(--acao)')}{it('Tributos incidentes sobre o comércio exterior','nunca testado','25–50 min','var(--acao)')}{it('II: natureza, lançamento e base de cálculo','nunca testado','50–75 min','var(--acao)')}
<div class="l cat"><h3>COMPLETAR O SLOT</h3></div>{it('REPEX (RA, arts. 463 a 470)','5 conceitos vencidos','75–85 min','var(--ouro)',False,'o')}</div></div>
<p class="fim">diário de estudos</p></html>'''
    f=f'Story - Plano do dia ({n})'; (d/(f+'.html')).write_text(h); shot(f+'.html',f+'.png',1080,1920); feed(h,f'Feed 2 - Planejamento do dia ({n})')
    marcas=lambda on:'<div class="l">'+''.join(f'<span class="m{" on" if m==on else ""}">{m}</span>' for m in ('lembrei','parcial','não lembrei'))+'</div>'
    oculta='<span class="oculta"></span><span class="oculta"></span>'
    card=lambda mat,perg,resto:f'<div class="r"><small>{mat}</small><strong>{perg}</strong>{resto}</div>'
    h=f'''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>Story Revisão de ontem ({n})</title><style>:root{{{v}}}{CSS}</style>
<img class="arte" src="marca/cristal-{n}.jpg" alt="">
<div class="txt"><h1>Revisando o que<br><em>estudei ontem</em></h1></div>
<div class="plano"><div class="l"><span class="dia">Quarta, 16/12</span><span class="sp"></span><span class="mudo">tento lembrar antes de abrir</span></div>
{card('Comércio Internacional','No GATT, a vantagem dada a um país vale para quem?','<p>Para o produto similar de <b>todos os membros</b>, de imediato e sem condições.</p>'+marcas('lembrei'))}
{card('Legislação Aduaneira','A linha de vigilância corta parte do Município. O que entra na zona?',oculta+marcas(''))}
{card('Legislação Aduaneira','REPEX: o prazo começa a contar de quando?','<span class="oculta"></span>')}</div>
<div class="esc"><ol>{''.join(f'<li>{x}</li>' for x in (1,2,4,7,15,30,60))}</ol>dias até cada ponto voltar</div>
<p class="fim">diário de estudos</p></html>'''
    f=f'Story - Revisão de ontem ({n})'; (d/(f+'.html')).write_text(h); shot(f+'.html',f+'.png',1080,1920); feed(h,f'Feed 2 - Revisão de ontem ({n})')
