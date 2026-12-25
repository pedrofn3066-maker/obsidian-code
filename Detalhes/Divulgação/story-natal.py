"""Story de Natal (9:16, 1080x1920) sem nada escrito: o Claude e o cristal do Nexus de gorro.
  plano  — os dois sentados no cartão "Hoje" do painel (só os seis blocos do dia, sem métrica)
  arvore — a árvore de Natal é o grafo do cofre; embaixo, livros com laço de presente
Uso: python3 story-natal.py [plano|arvore]  →  "Story - Natal <cena> (claro|escuro).png" e, em 4:5 (1080x1350), "Feed - Natal <cena> (…).png"
Personagens de marca/figurinhas/claude.py. O texto o Pedro escreve no Instagram."""
import pathlib,random,math,sys
_d=pathlib.Path(__file__).resolve().parent
exec((_d/'questoes-carrossel.py').read_text().split('\nSL=')[0])
_f=(_d/'marca/figurinhas/claude.py').read_text()
exec(_f[_f.index("NAV,LIL,OU,LAR="):_f.index("\ndef selo(")]+_f[_f.index("\nV={'t'"):_f.index("\nZZ=")])
W,H=1080,1920; ROX,VER='#6F3BD0','#E5683A'
def gorro(x,y,s,cor,rot=0,esp=1):
    return f'''<g transform="translate({x} {y}) rotate({rot}) scale({s*esp} {s})" stroke="{NAV}" stroke-width="5" stroke-linejoin="round">
<path d="M-70 4 C-62 -66,-24 -122,36 -122 C82 -120,108 -84,112 -44 C94 -68,76 -76,58 -68 C68 -44,71 -20,70 4 Z" fill="{cor}"/>
<path d="M58 -68 C50 -84,38 -92,22 -94" fill="none" stroke-linecap="round" opacity=".55"/>
<circle cx="112" cy="-32" r="20" fill="#FFFFFF"/><rect x="-84" y="-14" width="168" height="36" rx="18" fill="#FFFFFF"/></g>'''
# contorno branco de adesivo e sombra, como nas figurinhas
FIL='''<defs><filter id="ad" x="-20%" y="-20%" width="140%" height="140%"><feMorphology in="SourceAlpha" operator="dilate" radius="6" result="d"/><feFlood flood-color="#fff"/><feComposite in2="d" operator="in" result="w"/>
<feGaussianBlur in="d" stdDeviation="6" result="b"/><feFlood flood-color="#101629" flood-opacity=".25"/><feComposite in2="b" operator="in" result="s"/><feMerge><feMergeNode in="s"/><feMergeNode in="w"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>'''
def claude(x,base,u,olhos='feliz'): # x = esquerda; base = pé
    y=base-8*u; return f'<g filter="url(#ad)">{masc(x,y,u,olhos)}{gorro(x+5.9*u,y-.35*u,u*7.4/164,ROX,-4)}</g>'
def nexus(x,base,s): # x = centro
    y=base-158*s; return f'<g filter="url(#ad)">{cristal(x,y,s)}{gorro(x+2*s,y-148*s,.86*s,VER,7)}</g>'
def flocos(n,seed,y0,y1,fora=()):
    r=random.Random(seed); o=''
    for _ in range(n):
        x,y,t=r.randint(20,1060),r.randint(y0,y1),r.choice((3,4,5,7))
        if any(a<x<c and b<y<e for a,b,c,e in fora): continue
        o+=f'<circle cx="{x}" cy="{y}" r="{t}" fill="var(--neve)" opacity="{r.uniform(.45,.95):.2f}"/>'
    return o
def luzes(y,amp):
    o=''; xs=(-20,346,734,1100); n=0
    for a,b in zip(xs,xs[1:]):
        o+=f'<path d="M{a} {y} Q{(a+b)/2} {y+2*amp} {b} {y}" fill="none" stroke="var(--texto)" stroke-width="3"/>'
        for k in range(1,6):
            t=k/6; px=a+(b-a)*t; py=y+4*amp*t*(1-t); c=('var(--acao)','var(--ouro)',VER)[n%3]; n+=1
            o+=f'<circle cx="{px:.0f}" cy="{py+26:.0f}" r="34" fill="{c}" opacity=".16"/><rect x="{px-6:.0f}" y="{py-2:.0f}" width="12" height="13" rx="3" fill="var(--texto)"/><path d="M{px-11:.0f} {py+11:.0f} h22 c5 16 -4 29 -11 34 c-7 -5 -16 -18 -11 -34z" fill="{c}"/>'
    return o
def chao(y): return f'<path d="M0 {y+34} C200 {y-26},420 {y-10},600 {y+18} S940 {y+30},1080 {y-14} V1920 H0Z" fill="var(--chao)"/>'
CHAO=1700
def plano():
    X,Y,w=96,850,888; s=w/1026; pad=56; h=604*s+pad
    cart=f'<div style="position:absolute;left:{X}px;top:{Y}px;width:{w}px;height:{h:.0f}px;border-radius:30px;box-shadow:0 30px 60px -14px var(--sombra);background:#fff;overflow:hidden"><div style="position:absolute;left:0;top:{pad}px;width:{w}px;height:{h-pad:.0f}px;background:url(prints/obsidian-hoje.png) {-19*s:.1f}px {-24*s:.1f}px/{1068*s:.1f}px auto no-repeat"></div></div>'
    neve=f'M{X-14} {Y+10} C{X-10} {Y-30},{X+70} {Y-26},{X+130} {Y-22} S{X+330} {Y-40},{X+460} {Y-24} S{X+700} {Y-36},{X+800} {Y-22} S{X+w+16} {Y-24},{X+w+14} {Y+12} C{X+w+10} {Y+52},{X+w-34} {Y+46},{X+w-46} {Y+22} C{X+w-90} {Y+8},{X+w-150} {Y+32},{X+w-210} {Y+14} S{X+470} {Y+30},{X+400} {Y+12} S{X+230} {Y+34},{X+170} {Y+14} S{X+70} {Y+52},{X+34} {Y+38} S{X-10} {Y+34},{X-14} {Y+10}Z'
    a=FIL+luzes(300,60)+flocos(80,4,470,1840,((X,Y-300,X+w,Y+h),))+chao(CHAO)
    b=FIL+claude(190,Y-6,23)+nexus(770,Y-4,.86)+f'<path d="{neve}" fill="#FFFFFF" stroke="var(--linhaneve)" stroke-width="2.5"/>'
    return a,cart,b
def arvore():
    r=random.Random(12); top,base=420,1160; lin=[]
    for i,n in enumerate((1,2,3,4,5,6,7)):
        y=top+(base-top)*i/6; m=320*(i/6)**.9
        lin.append([(540+(0 if n==1 else -m+2*m*k/(n-1))+(0 if n==1 or k in (0,n-1) else r.uniform(-20,20)),y+(r.uniform(-20,20) if 0<i else 0)) for k in range(n)])
    ed=[]
    for i,l in enumerate(lin):
        for k,p in enumerate(l):
            if i<6: ed+=[(p,lin[i+1][k]),(p,lin[i+1][k+1])]
            if i and k<len(l)-1 and (i in (2,4,6) or r.random()<.45): ed.append((p,l[k+1]))
    a=FIL+flocos(110,9,270,1450,((400,300,680,560),(300,560,780,860),(200,860,880,1220)))+chao(1440)+f'<path d="M512 {base+6} h56 v280 h-56z" fill="var(--texto)"/>'
    a+=''.join(f'<path d="M{p[0]:.0f} {p[1]:.0f} L{q[0]:.0f} {q[1]:.0f}" stroke="var(--acao)" stroke-width="3.5" opacity=".75"/>' for p,q in ed)
    # festão dourado
    for i in (2,4,6):
        l=lin[i]; a+=f'<path d="M{l[0][0]:.0f} {l[0][1]:.0f} Q540 {l[0][1]+70:.0f} {l[-1][0]:.0f} {l[-1][1]:.0f}" fill="none" stroke="var(--ouro)" stroke-width="4" stroke-dasharray="1 13" stroke-linecap="round"/>'
    for i,l in enumerate(lin[1:],1):
        for k,p in enumerate(l):
            c=('var(--ouro)','var(--acao)',VER,'var(--acao)')[(i*2+k)%4]; R=(15,11,17,12)[(i+k)%4]
            a+=f'<circle cx="{p[0]:.0f}" cy="{p[1]:.0f}" r="{R*2.3:.0f}" fill="{c}" opacity=".16"/><circle cx="{p[0]:.0f}" cy="{p[1]:.0f}" r="{R}" fill="{c}"/>'
    e=' '.join(f'{540+(62 if j%2==0 else 25)*math.sin(j*math.pi/5):.1f},{top-14-(62 if j%2==0 else 25)*math.cos(j*math.pi/5):.1f}' for j in range(10))
    a+=f'<radialGradient id="hl"><stop offset="0" stop-color="#D8B65C" stop-opacity=".5"/><stop offset="1" stop-color="#D8B65C" stop-opacity="0"/></radialGradient><circle cx="540" cy="{top-14}" r="170" fill="url(#hl)"/><polygon points="{e}" fill="var(--ouro)" stroke="var(--fundo)" stroke-width="4" stroke-linejoin="round"/>'
    # livros com laço
    bx,by=540,1512; liv=''
    for i,(lw,dx,c) in enumerate(((236,0,ROX),(208,-8,'#F4F3EE'),(184,8,VER))):
        y=by-(i+1)*40; liv+=f'<rect x="{bx-lw/2+dx}" y="{y}" width="{lw}" height="40" rx="7" fill="{c}" stroke="{NAV}" stroke-width="4"/><path d="M{bx+lw/2+dx-26} {y+4} v32" stroke="{NAV}" stroke-width="3" opacity=".5"/>'
    liv+=f'<rect x="{bx-13}" y="{by-120}" width="26" height="120" fill="{OU}" stroke="{NAV}" stroke-width="4"/>'
    liv+=f'<g fill="{OU}" stroke="{NAV}" stroke-width="4" stroke-linejoin="round"><path d="M{bx} {by-122} c-20 -44,-74 -46,-70 -14 c4 24,46 20,70 14z"/><path d="M{bx} {by-122} c20 -44,74 -46,70 -14 c-4 24,-46 20,-70 14z"/><circle cx="{bx}" cy="{by-124}" r="12"/></g>'
    return a+claude(120,1520,21)+nexus(880,1516,.76)+f'<g filter="url(#ad)">{liv}</g>',
SV=lambda x:f'<svg style="position:absolute;left:0;top:0" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{x}</svg>'
NEV={'claro':'--neve:#CFC8E6;--chao:#FFFFFF;--linhaneve:#DDD8EA','escuro':'--neve:#F4F3EE;--chao:#1E2748;--linhaneve:#CFC8E6'}
CENAS={'plano':plano,'arvore':arvore}
# formato: altura da imagem, quanto a cena sobe e onde começa a neve do chão na cena do plano
for fmt,(alt,sobe,CHAO) in {'Story':(1920,0,1700),'Feed':(1350,225,1478)}.items():
    for k in (sys.argv[1:] or CENAS):
        corpo=''.join(p if p.startswith('<div') else SV(p) for p in CENAS[k]())
        for n,c in PAL.items():
            f=f'{fmt} - Natal {k} ({n})'; v=';'.join(f'--{a}:{x}' for a,x in c.items())+';'+NEV[n]
            (d/(f+'.html')).write_text(f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>{f}</title><style>:root{{{v}}}{CSS}body{{height:{alt}px}}</style><body><div style="position:absolute;left:0;top:{-sobe}px;width:{W}px;height:{H}px">{corpo}</div></body></html>')
            subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--hide-scrollbars','--allow-file-access-from-files',f'--user-data-dir={S}',f'--window-size={W},{alt}','--virtual-time-budget=3000',f'--screenshot={d/(f+".png")}',(d/(f+'.html')).as_uri()],check=True,capture_output=True,timeout=90)
