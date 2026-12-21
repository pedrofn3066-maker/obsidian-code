"""Wallpapers do Nexus: o cristal do símbolo aceso no centro de um grafo de notas bem suave (como o grafo do Obsidian),
com o anel de notas soltas em volta. Calmo, de baixo contraste, sem texto além de um NEXUS discreto.
iPhone 1290x2796 e MacBook 3456x2234 (2x), em escuro e claro. Uso: python3 wallpaper.py"""
import math,random,subprocess,tempfile,pathlib,os
d=pathlib.Path(__file__).resolve().parent; os.chdir(d); S=pathlib.Path(tempfile.mkdtemp())
NY='@font-face{font-family:NY;src:url(file:///System/Library/Fonts/NewYork.ttf)}'
TEMA={'escuro':dict(bg0='#1B2252',bg1='#0A0E1F',no='#BFA6FA',fio='#8C78D8',ouro='#E2C06A',txt='#AEB4CC',grafo=.22,cris='#C9B4FF',grao='screen',gop='.05'),
      'claro':dict(bg0='#FBFAF6',bg1='#E6E2D6',no='#6F3BD0',fio='#8C78D8',ouro='#C9A44C',txt='#5C6072',grafo=.20,cris='#5B2FC0',grao='multiply',gop='.09')}
GRAO="url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 .5 0 0 0 0 .47 0 0 0 0 .42 0 0 0 1 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>\")"
V={'t':(200,52),'ul':(128,140),'ur':(282,126),'l':(104,262),'r':(300,250),'b':(194,352),'d':(168,262)}; C=(208,196)
E=[('t','ul'),('t','ur'),('ul','l'),('ur','r'),('l','b'),('r','b'),('t','c'),('ul','c'),('ur','c'),('c','r'),('c','d'),('ul','d'),('l','d'),('d','b'),('c','b')]
def grafo(W,H,cx,cy,rr,seed,n_cl):
    """Aglomerados de notas ligados aos vizinhos, mais rarefeitos perto do cristal; anel de notas soltas em volta."""
    r=random.Random(seed); pts=[]
    centros=[(r.uniform(0,W),r.uniform(0,H)) for _ in range(n_cl)]
    for (x0,y0) in centros:
        k=r.randint(14,40); sd=r.uniform(30,80)
        for _ in range(k):
            p=(r.gauss(x0,sd),r.gauss(y0,sd))
            if 0<p[0]<W and 0<p[1]<H and math.dist(p,(cx,cy))>rr*1.25: pts.append(p)
    o=''
    for i,p in enumerate(pts):
        viz=sorted(pts,key=lambda q:math.dist(p,q))[1:3]
        for q in viz:
            if math.dist(p,q)<90: o+=f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="var(--fio)" stroke-width=".6"/>'
    for i,p in enumerate(pts):
        o+=f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r.choice((1,1.3,1.6,2.2))}" fill="{"var(--ouro)" if r.random()<.04 else "var(--no)"}"/>'
    anel=''
    for k in range(150):
        a=k*2*math.pi/150+r.uniform(-.01,.01); R=rr*(1+r.uniform(-.025,.025))
        anel+=f'<circle cx="{cx+R*math.cos(a):.1f}" cy="{cy+R*math.sin(a):.1f}" r="{r.choice((1,1.4,1.8))}" fill="{"var(--ouro)" if k%5==0 else "var(--no)"}"/>'
    return f'<g opacity="var(--grafo)">{o}</g><g opacity=".55">{anel}</g>'
def cristal(cx,cy,tam):
    s=tam/320; P=lambda k:C if k=='c' else V[k]
    linhas=''.join(f'<line x1="{P(a)[0]}" y1="{P(a)[1]}" x2="{P(b)[0]}" y2="{P(b)[1]}" stroke="var(--cris)" stroke-width="2.4" stroke-linecap="round"/>' for a,b in E)
    nos=''.join(f'<circle cx="{x}" cy="{y}" r="6.5" fill="var(--cris)"/>' for x,y in V.values())
    g=f'translate({cx} {cy}) scale({s}) translate(-204 -202)'
    return (f'<g transform="{g}" filter="url(#brilho)">{linhas}{nos}</g>'
            f'<g transform="{g}"><circle cx="{C[0]}" cy="{C[1]}" r="40" fill="var(--ouro)" opacity=".18" filter="url(#halo)"/>'
            f'<circle cx="{C[0]}" cy="{C[1]}" r="10" fill="var(--ouro)"/></g>')
DEFS='''<defs><filter id="brilho" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur in="SourceGraphic" stdDeviation="5" result="b"/>
<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter><filter id="halo" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="14"/></filter></defs>'''
def pagina(W,H,cx,cy,tam,rr,seed,ncl,marca_y,tema):
    v=';'.join(f'--{k}:{x}' for k,x in TEMA[tema].items())
    return (f'<!doctype html><meta charset="utf-8"><style>{NY}*{{margin:0}}body{{{v};width:{W}px;height:{H}px;overflow:hidden;position:relative;'
            f'background:radial-gradient(circle at {cx}px {cy}px,var(--bg0) 0,var(--bg1) {max(W,H)*.75:.0f}px)}}'
            f'body::after{{content:"";position:absolute;inset:0;background-image:{GRAO};mix-blend-mode:var(--grao);opacity:var(--gop)}}'
            f'p{{position:absolute;left:0;right:0;text-align:center;top:{marca_y}px;font-family:NY,Georgia,serif;font-size:13px;letter-spacing:.6em;color:var(--txt);opacity:.55}}</style>'
            f'<svg width="{W}" height="{H}" style="position:absolute;inset:0">{DEFS}{grafo(W,H,cx,cy,rr,seed,ncl)}{cristal(cx,cy,tam)}</svg><p>NEXUS</p>')
def shot(h,png,w,hh):
    (S/'x.html').write_text(h)
    subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--user-data-dir='+str(S/'cr'),'--hide-scrollbars','--force-device-scale-factor=2',f'--window-size={w},{hh}','--screenshot='+str(d/png),(S/'x.html').as_uri()],stderr=subprocess.DEVNULL,timeout=120)
for tema in TEMA:
    # iPhone (645x1398 pt, 2x = 1290x2796): cristal abaixo do relógio, livre dos widgets e do dock
    shot(pagina(645,1398,322,840,250,225,5,34,1286,tema),f'Wallpaper iPhone ({tema}).png',645,1398)
    # MacBook (1728x1117 pt, 2x = 3456x2234): cristal no terço esquerdo, longe dos ícones da mesa (à direita)
    shot(pagina(1728,1117,640,540,330,300,11,60,1052,tema),f'Wallpaper MacBook ({tema}).png',1728,1117)
print('ok')
