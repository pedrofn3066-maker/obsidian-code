"""Símbolo do Nexus sem rosto: o grafo de notas do Obsidian com cara de neurônio, na silhueta de um cristal.
Duas variantes (rede e selo), cada uma com versão compacta para 64 px ou menos, testadas em tamanhos pequenos. Uso: python3 simbolo.py
→ Símbolo - prancha.png e um PNG 512 transparente por variante e tema."""
import math,random,subprocess,tempfile,pathlib,os
d=pathlib.Path(__file__).resolve().parent; os.chdir(d); S=pathlib.Path(tempfile.mkdtemp())
PAL={'claro':dict(fundo='#F4F3EE',texto='#101629',mudo='#5C6072',acao='#6F3BD0',ouro='#C9A44C',fraco='#C9C5D6',selo='#101629',selot='#BFA6FA',selofr='#4A4F7A'),
     'escuro':dict(fundo='#101629',texto='#F4F3EE',mudo='#AEB4CC',acao='#BFA6FA',ouro='#D8B65C',fraco='#3A4470',selo='#F4F3EE',selot='#6F3BD0',selofr='#C9C5D6')}
# o conceito A refinado: pedra assimétrica traçada por linhas retas, poeira de notas em volta, núcleo de ouro
V={'t':(200,52),'ul':(128,140),'ur':(282,126),'l':(104,262),'r':(300,250),'b':(194,352),'d':(168,262)}; C=(208,196)
E=[('t','ul'),('t','ur'),('ul','l'),('ur','r'),('l','b'),('r','b'),('t','c'),('ul','c'),('ur','c'),('c','r'),('c','d'),('ul','d'),('l','d'),('d','b'),('c','b')]
P=lambda k:C if k=='c' else V[k]
no=lambda p,r,cor:f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{cor}"/>'
ln=lambda a,b,w,cor,op=1:f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{cor}" stroke-width="{w}" stroke-linecap="round" opacity="{op}"/>'
def dentro(p):
    poly=[V[k] for k in ('t','ur','r','b','l','ul')]; x,y=p; c=False
    for (x1,y1),(x2,y2) in zip(poly,poly[1:]+poly[:1]):
        if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1)+x1: c=not c
    return c
def poeira(fr,n=44,rmax=192):
    r=random.Random(3); pts=[]
    while len(pts)<n:
        a=r.uniform(0,2*math.pi); rr=rmax*math.sqrt(r.uniform(.42,1)); q=(200+rr*math.cos(a),206+rr*math.sin(a))
        if not dentro(q) and all(math.dist(q,o)>18 for o in pts) and all(math.dist(q,v)>22 for v in V.values()): pts.append(q)
    o=''
    for q in pts[:9]:
        alvo=min(V.values(),key=lambda v:math.dist(q,v)); o+=ln(q,alvo,1.3,fr,.8)
    return o+''.join(no(q,r.choice((2.4,3,3.6)),fr) for q in pts)
def rede(ac='var(--acao)',ou='var(--ouro)',fr='var(--fraco)',compacta=False,po=True):
    if compacta:
        EC=[('t','ul'),('t','ur'),('ul','l'),('ur','r'),('l','b'),('r','b'),('t','c'),('ul','c'),('c','r'),('c','b')]
        return ''.join(ln(P(a),P(b),17,ac) for a,b in EC)+''.join(no(V[k],24,ac) for k in ('t','ul','ur','l','r','b'))+no(C,32,ou)
    o=poeira(fr) if po else ''
    return o+''.join(ln(P(a),P(b),3.4,ac) for a,b in E)+''.join(no(v,8.5,ac) for v in V.values())+no(C,12,ou)
def selo(compacta=False):
    esc=.74 if not compacta else .80
    return (f'<circle cx="200" cy="205" r="196" fill="var(--selo)"/>'
            +('' if compacta else '<circle cx="200" cy="205" r="180" fill="none" stroke="var(--ouro)" stroke-width="2.5" opacity=".7"/>')
            +f'<g transform="translate(200 205) scale({esc}) translate(-200 -205)">{rede("var(--selot)","var(--ouro)","var(--selofr)",compacta)}</g>')
VAR=[('Cristal','o conceito A, refinado',rede),('Selo','perfil, figurinha e emoji',selo)]
NY='@font-face{font-family:NY;src:url(file:///System/Library/Fonts/NewYork.ttf)}'
svg=lambda fn,w:f'<svg viewBox="0 0 400 410" width="{w}" height="{w*410/400:.0f}">{fn()}</svg>'
CSS=NY+'''*{margin:0;box-sizing:border-box}body{width:2000px;font-family:"Helvetica Neue",sans-serif}
.r{display:flex;align-items:center;gap:70px;padding:50px 70px;background:var(--fundo);color:var(--mudo)}
.t{width:300px}.t b{display:block;font-family:NY,Georgia,serif;font-weight:400;font-size:44px;color:var(--texto)}.t i{font-family:NY,Georgia,serif;font-size:20px}
.s{display:flex;flex-direction:column;align-items:center;gap:10px;font-size:15px}
.lk{display:flex;align-items:center;gap:36px;margin-left:auto}.lk b{font-family:NY,Georgia,serif;font-weight:400;font-size:64px;letter-spacing:.2em;color:var(--texto)}.lk i{display:block;font-style:normal;font-size:12px;letter-spacing:.5em;margin-top:6px}'''
var=lambda c:';'.join(f'--{k}:{v}' for k,v in c.items())
def linha(t,sub,fn,c):
    peq=lambda w:fn(compacta=True) if w<=64 else fn()
    return (f'<div class="r" style="{var(c)}"><div class="t"><b>{t}</b><i>{sub}</i></div>'
        +''.join(f'<div class="s"><svg viewBox="0 0 400 410" width="{w}" height="{w*410/400:.0f}">{peq(w)}</svg><span>{w}px</span></div>' for w in (300,120,64,40,24))
        +f'<div class="lk">{svg(fn,130)}<div><b>NEXUS</b><i>APRENDIZAGEM ATIVA</i></div></div></div>')
linhas=''.join(linha(t,s_,fn,c) for t,s_,fn in VAR for n,c in PAL.items())
def shot(h,png,w,hh,transp=False):
    (S/'x.html').write_text(h)
    a=['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--user-data-dir='+str(S/'cr'),'--hide-scrollbars','--force-device-scale-factor=1',f'--window-size={w},{hh}','--screenshot='+str(d/png)]
    if transp: a.append('--default-background-color=00000000')
    subprocess.run(a+[(S/'x.html').as_uri()],stderr=subprocess.DEVNULL,timeout=60)
shot(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style>{linhas}','Símbolo - prancha.png',2000,4*440)
for t,s,fn in VAR:
    for n,c in PAL.items():
        shot(f'<!doctype html><meta charset="utf-8"><style>*{{margin:0}}body{{{var(c)};background:transparent;width:512px;height:512px;display:flex;align-items:center;justify-content:center}}</style>{svg(fn,470)}',f'Símbolo - {t} ({n}).png',512,512,True)
print('ok')
# foto de perfil (1080x1080): o Selo preenchendo o quadrado, que o Instagram recorta em círculo
PERFIL=d.parent.parent
for n,c in PAL.items():
    corpo=(f'<svg viewBox="0 0 400 400" width="1080" height="1080"><rect width="400" height="400" fill="var(--selo)"/>'
           f'<circle cx="200" cy="200" r="184" fill="none" stroke="var(--ouro)" stroke-width="2.2" opacity=".75"/>'
           f'<g transform="translate(200 200) scale(.74) translate(-200 -206)">{rede("var(--selot)","var(--ouro)","var(--selofr)")}</g></svg>')
    shot(f'<!doctype html><meta charset="utf-8"><style>*{{margin:0}}body{{{var(c)};width:1080px;height:1080px}}</style>{corpo}',f'../../Perfil - Nexus ({n}).png',1080,1080)
print('perfil ok')
