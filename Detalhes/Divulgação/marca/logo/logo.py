"""Conceitos de logo do Nexus em SVG (paleta da marca). Uso: python3 logo.py → Logo - conceitos.png e um PNG 1080 por conceito e tema."""
import math,random,subprocess,tempfile,pathlib,os
d=pathlib.Path(__file__).resolve().parent; os.chdir(d); S=pathlib.Path(tempfile.mkdtemp())
PAL={'claro':dict(fundo='#F4F3EE',texto='#101629',mudo='#5C6072',acao='#6F3BD0',ouro='#C9A44C',fraco='#C9C5D6'),
     'escuro':dict(fundo='#101629',texto='#F4F3EE',mudo='#AEB4CC',acao='#BFA6FA',ouro='#D8B65C',fraco='#3A4470')}
NY='@font-face{font-family:NY;src:url(file:///System/Library/Fonts/NewYork.ttf)}'
def no(x,y,r=6,cor='var(--acao)'): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{cor}"/>'
def ln(a,b,w=2.6,cor='var(--acao)',op=1): return f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{cor}" stroke-width="{w}" stroke-linecap="round" opacity="{op}"/>'
def poeira(seed,n,raio,cx=200,cy=200,ligar=None):
    r=random.Random(seed); o=''; pts=[]
    for _ in range(n):
        a=r.uniform(0,2*math.pi); rr=raio*math.sqrt(r.uniform(.55,1)); p=(cx+rr*math.cos(a),cy+rr*math.sin(a)); pts.append(p)
        o+=no(round(p[0],1),round(p[1],1),r.choice((2.2,2.8,3.4)),'var(--fraco)')
    if ligar:
        for p in pts[:len(ligar)]:
            alvo=min(ligar,key=lambda q:(q[0]-p[0])**2+(q[1]-p[1])**2); o=ln(p,alvo,1.2,'var(--fraco)')+o
    return o
def cristal():
    # o grafo traça uma pedra facetada genérica (lasca vertical), nós nos vértices e o nó central em ouro
    V={'t':(200,52),'ul':(128,140),'ur':(282,126),'l':(104,262),'r':(300,250),'b':(194,352),'c':(208,196),'d':(168,262)}
    E=[('t','ul'),('t','ur'),('ul','l'),('ur','r'),('l','b'),('r','b'),('t','c'),('ul','c'),('ur','c'),('c','r'),('c','d'),('ul','d'),('l','d'),('d','b'),('c','b')]
    o=poeira(3,46,190,ligar=list(V.values()))
    o+=''.join(ln(V[a],V[b]) for a,b in E)+''.join(no(*p,7) for k,p in V.items() if k!='c')+no(*V['c'],10,'var(--ouro)')
    return o
def constelacao_n():
    # a letra N desenhada por notas ligadas
    A,B,C,D=(122,330),(122,78),(278,330),(278,78); m1,m2=(174,162),(226,246)
    o=poeira(9,40,195,ligar=[A,B,C,D])
    o+=ln(A,B)+ln(B,m1)+ln(m1,m2)+ln(m2,C)+ln(C,D)+ln(A,m1,1.4,'var(--acao)',.45)+ln(m2,D,1.4,'var(--acao)',.45)
    return o+''.join(no(*p,8) for p in (A,B,C,D))+no(*m1,6)+no(*m2,10,'var(--ouro)')
def hub():
    # nexus = ponto de conexão: um anel de notas, algumas ligadas ao centro
    o=''; n=28; R=150
    for k in range(n):
        a=-math.pi/2+k*2*math.pi/n; p=(round(200+R*math.cos(a),1),round(200+R*math.sin(a),1))
        lig=k%4==0
        if lig: o=ln(p,(200,200),2.4)+o
        o+=no(*p,7 if lig else 3.6,'var(--acao)' if lig else 'var(--fraco)')
    for k in range(0,n,4):
        a=-math.pi/2+(k+2)*2*math.pi/n; q=(round(200+R*.55*math.cos(a),1),round(200+R*.55*math.sin(a),1))
        o=ln(q,(200,200),1.4,'var(--acao)',.5)+o; o+=no(*q,4,'var(--acao)')
    return o+no(200,200,15,'var(--ouro)')
def orbita():
    # o grafo real do cofre: o anel de notas soltas por fora e um núcleo denso, com uma rota em destaque até o centro
    r=random.Random(21); o=''
    for k in range(70):
        a=k*2*math.pi/70+r.uniform(-.03,.03); R=170+r.uniform(-8,8)
        o+=no(round(200+R*math.cos(a),1),round(200+R*math.sin(a),1),2.6,'var(--ouro)' if k%3==0 else 'var(--fraco)')
    core=[(200+r.gauss(0,42),200+r.gauss(0,42)) for _ in range(34)]
    for p in core:
        q=min((c for c in core if c!=p),key=lambda c:(c[0]-p[0])**2+(c[1]-p[1])**2); o=ln(p,q,1.3,'var(--acao)',.55)+o
    o+=''.join(no(round(x,1),round(y,1),3.4,'var(--acao)') for x,y in core)
    rota=[(352,128),(290,150),(246,180),(208,198)]
    o+=''.join(ln(a,b,2.8,'var(--ouro)') for a,b in zip(rota,rota[1:]))+''.join(no(*p,5,'var(--ouro)') for p in rota[:-1])+no(208,198,11,'var(--ouro)')
    return o
C=[('A · o grafo vira cristal','sua ideia: as notas traçam a pedra',cristal),('B · a constelação N','o nome desenhado por notas ligadas',constelacao_n),
   ('C · o ponto de conexão','nexus é isso: onde tudo se liga',hub),('D · o meu grafo','anel de notas soltas, núcleo e uma rota',orbita)]
def marca(fn,tema,lema=True):
    return (f'<svg viewBox="0 0 400 400" width="300" height="300">{fn()}</svg><p class="w">NEXUS</p>'+('<p class="l">APRENDIZAGEM ATIVA</p>' if lema else ''))
CSS=NY+'''*{margin:0;box-sizing:border-box}body{background:#E9E7E0;font-family:"Helvetica Neue",sans-serif}
.g{display:grid;grid-template-columns:repeat(4,520px)}.c{height:640px;display:flex;flex-direction:column;align-items:center;justify-content:center;background:var(--fundo);position:relative}
.w{font-family:NY,Georgia,serif;font-size:50px;letter-spacing:.24em;margin:18px 0 0 .24em;color:var(--texto)}.l{font-size:13px;letter-spacing:.5em;margin:12px 0 0 .5em;color:var(--mudo)}
.t{position:absolute;left:28px;top:24px;font-size:15px;letter-spacing:.12em;text-transform:uppercase;color:var(--mudo)}.t i{display:block;font-family:NY,Georgia,serif;font-style:italic;text-transform:none;letter-spacing:0;font-size:17px;margin-top:6px}'''
var=lambda c:';'.join(f'--{k}:{v}' for k,v in c.items())
def shot(h,png,w,hh):
    (S/'x.html').write_text(h)
    subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--user-data-dir='+str(S/'cr'),'--hide-scrollbars','--force-device-scale-factor=1',f'--window-size={w},{hh}','--screenshot='+str(d/png),(S/'x.html').as_uri()],stderr=subprocess.DEVNULL,timeout=60)
cels=''.join(f'<div class="c" style="{var(c)}"><p class="t">{t}<i>{s}</i></p>{marca(fn,n)}</div>' for n,c in PAL.items() for t,s,fn in C)
shot(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><div class="g">{cels}</div>','Logo - conceitos.png',2080,1280)
for n,c in PAL.items():
    for t,s,fn in C:
        k=t.split(' ·')[0]
        shot(f'<!doctype html><meta charset="utf-8"><style>{CSS}.c{{width:1080px;height:1080px}}.c svg{{width:560px;height:560px}}.w{{font-size:84px}}.l{{font-size:22px}}</style><div class="c" style="{var(c)}">{marca(fn,n)}</div>',f'Logo {k} ({n}).png',1080,1080)
print('ok')
