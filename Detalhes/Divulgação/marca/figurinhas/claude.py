"""Figurinhas do Claude Code para os stories (512x512, transparentes, recorte branco), no padrão das do Nexus.
O mascote é redesenhado em pixel art vetorial (grade 12x8, a partir de prints/claude-mascote.png), porque o recorte do print é borrado.
O mascote é da Anthropic: uso em post próprio sobre a ferramenta, sem parecer material oficial.
Uso: python3 claude.py → Claude - <n> <nome>.png e .webp e Claude - prévia.png."""
import subprocess,tempfile,pathlib,os,math
from PIL import Image
d=pathlib.Path(__file__).resolve().parent; os.chdir(d); S=pathlib.Path(tempfile.mkdtemp())
NY='@font-face{font-family:NY;src:url(file:///System/Library/Fonts/NewYork.ttf)}@font-face{font-family:NY;font-style:italic;src:url(file:///System/Library/Fonts/NewYorkItalic.ttf)}'
NAV,LIL,OU,LAR='#101629','#BFA6FA','#D8B65C','#D97757'
def masc(x,y,u=22,olhos='normal',braco=None):
    """Mascote na grade 12x8 (u = lado do pixel). olhos: normal | feliz | fechado | lado. braco: None | 'acena' (braço direito para cima)."""
    px=set()
    for c in range(2,10):
        for r in range(0,6): px.add((c,r))
    for c in (0,1): px|={(c,2),(c,3)}
    if braco=='acena': px|={(10,2),(11,2),(11,1),(11,0)}
    else: px|={(10,2),(10,3),(11,2),(11,3)}
    for c in (2,4,7,9): px|={(c,6),(c,7)}
    o=''.join(f'<rect x="{x+c*u}" y="{y+r*u}" width="{u+.5}" height="{u+.5}" fill="{LAR}" shape-rendering="crispEdges"/>' for c,r in px)
    k=NAV
    if olhos=='normal': o+=f'<rect x="{x+3*u}" y="{y+u}" width="{u}" height="{u}" fill="{k}"/><rect x="{x+8*u}" y="{y+u}" width="{u}" height="{u}" fill="{k}"/>'
    elif olhos=='lado': o+=f'<rect x="{x+3.5*u}" y="{y+u}" width="{u}" height="{u}" fill="{k}"/><rect x="{x+8.5*u}" y="{y+u}" width="{u}" height="{u}" fill="{k}"/>'
    elif olhos=='fechado': o+=f'<rect x="{x+3*u}" y="{y+1.6*u}" width="{u}" height="{u*.4}" fill="{k}"/><rect x="{x+8*u}" y="{y+1.6*u}" width="{u}" height="{u*.4}" fill="{k}"/>'
    elif olhos=='feliz':
        for cx in (3,8): o+=f'<path d="M{x+(cx-.3)*u} {y+2*u} L{x+(cx+.5)*u} {y+1.1*u} L{x+(cx+1.3)*u} {y+2*u}" fill="none" stroke="{k}" stroke-width="{u*.42}" stroke-linejoin="miter"/>'
    return o
def selo(x,y,dentro,r=48): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{OU}" stroke="{NAV}" stroke-width="8"/>{dentro}'
CHECK=lambda x,y:selo(x,y,f'<path d="M{x-24} {y} l16 17 32 -34" fill="none" stroke="{NAV}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>')
SETA=lambda x,y:selo(x,y,f'<path d="M{x+22} {y-8} a24 24 0 1 0 -6 26" fill="none" stroke="{NAV}" stroke-width="9" stroke-linecap="round"/><path d="M{x+26} {y-26} l-2 22 -20 -6" fill="none" stroke="{NAV}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>')
PENS=lambda x,y:(f'<rect x="{x-70}" y="{y-38}" width="140" height="76" rx="38" fill="#fff" stroke="{NAV}" stroke-width="7"/>'
                 +''.join(f'<circle cx="{x+dx}" cy="{y}" r="11" fill="{OU}"/>' for dx in (-36,0,36))+f'<circle cx="{x-60}" cy="{y+56}" r="12" fill="#fff" stroke="{NAV}" stroke-width="6"/>')
PILULA=lambda x,y,t,w=230:(f'<rect x="{x-w/2}" y="{y-34}" width="{w}" height="68" rx="34" fill="{NAV}"/>'
                 f'<text x="{x}" y="{y+13}" text-anchor="middle" font-family="SF Mono,Menlo,monospace" font-size="36" fill="{LIL}"><tspan fill="{OU}">/</tspan>{t}</text>')
# cristal do Nexus, versão compacta (mesma geometria do símbolo)
V={'t':(200,52),'ul':(128,140),'ur':(282,126),'l':(104,262),'r':(300,250),'b':(194,352)}; C=(208,196)
EC=[('t','ul'),('t','ur'),('ul','l'),('ur','r'),('l','b'),('r','b'),('t','c'),('ul','c'),('c','r'),('c','b'),('ur','c'),('l','c')]
def cristal(x,y,s):
    P=lambda k:C if k=='c' else V[k]; casco=' '.join(f'{a},{b}' for a,b in (V[k] for k in ('t','ur','r','b','l','ul')))
    o=f'<polygon points="{casco}" fill="{NAV}" stroke="{NAV}" stroke-width="30" stroke-linejoin="round"/>'
    o+=''.join(f'<line x1="{P(a)[0]}" y1="{P(a)[1]}" x2="{P(b)[0]}" y2="{P(b)[1]}" stroke="{LIL}" stroke-width="12" stroke-linecap="round"/>' for a,b in EC)
    o+=''.join(f'<circle cx="{a}" cy="{b}" r="17" fill="{LIL}"/>' for a,b in V.values())+f'<circle cx="{C[0]}" cy="{C[1]}" r="24" fill="{OU}"/>'
    return f'<g transform="translate({x} {y}) scale({s}) translate(-200 -206)">{o}</g>'
ZZ=f'<text x="318" y="96" font-family="NY,Georgia,serif" font-style="italic" font-size="70" fill="{OU}">z</text><text x="362" y="52" font-family="NY,Georgia,serif" font-style="italic" font-size="48" fill="{OU}">z</text>'
F=[('oi','oi.',masc(78,150,22,'feliz','acena')),
   ('pensando','pensando…',masc(78,180,22,'lado')+PENS(300,90)),
   ('corrigindo','corrigindo.',masc(60,180,22)+CHECK(330,110)),
   ('revisao','',masc(78,120,22)+PILULA(210,370,'revisao',260)),
   ('dupla','dupla.',masc(30,210,17)+cristal(320,240,.42)),
   ('gravado','lote gravado.',masc(60,180,22,'feliz')+CHECK(330,110)[:0]+selo(330,110,f'<text x="330" y="124" text-anchor="middle" font-family="SF Mono,Menlo,monospace" font-weight="700" font-size="34" fill="{NAV}">.py</text>')),
   ('volta','errou: volta.',masc(60,180,22)+SETA(330,110)),
   ('fim','fim do dia.',masc(78,180,22,'fechado')+ZZ)]
CR='#F4F3EE'; COR='#E07A6A'
CRONO=(f'<rect x="318" y="44" width="24" height="18" rx="4" fill="{NAV}"/><circle cx="330" cy="114" r="52" fill="{OU}" stroke="{NAV}" stroke-width="8"/>'
       f'<circle cx="330" cy="114" r="36" fill="{CR}"/><path d="M330 114 L330 88 M330 114 L350 124" stroke="{NAV}" stroke-width="8" stroke-linecap="round"/><circle cx="330" cy="114" r="6" fill="{NAV}"/>')
CADERNO=(f'<g transform="rotate(10 330 110)"><rect x="276" y="40" width="110" height="140" rx="10" fill="{NAV}"/><rect x="290" y="52" width="86" height="116" rx="4" fill="{CR}"/>'
         +''.join(f'<path d="M302 {y} h56" stroke="#C9C5D6" stroke-width="6" stroke-linecap="round"/>' for y in (76,98,120,142))
         +f'<path d="M334 86 l26 26 M360 86 l-26 26" stroke="{COR}" stroke-width="9" stroke-linecap="round"/></g>')
CAFE=(f'<path d="M282 96 h92 l-10 84 a14 14 0 0 1 -14 12 h-44 a14 14 0 0 1 -14 -12z" fill="{NAV}"/><path d="M372 112 q34 4 24 34 q-8 16 -30 12" fill="none" stroke="{NAV}" stroke-width="10"/>'
      f'<rect x="300" y="130" width="56" height="6" rx="3" fill="{OU}"/>'
      +''.join(f'<path d="M{x} 82 q-12 -16 0 -30 q12 -14 0 -30" fill="none" stroke="{OU}" stroke-width="7" stroke-linecap="round"/>' for x in (306,328,350)))
def escada():
    o=''; deg=((1,56),(2,100),(4,144),(7,188)); x0,base,w=40,390,86
    for i,(dd,h) in enumerate(deg):
        x=x0+i*w; o+=f'<rect x="{x}" y="{base-h}" width="{w}" height="{h}" fill="{OU}" stroke="{NAV}" stroke-width="6"/>'
        o+=f'<text x="{x+w/2}" y="{base-h+40}" text-anchor="middle" font-family="NY,Georgia,serif" font-size="30" fill="{NAV}">{dd}d</text>'
    return o+masc(x0+3*w-14,base-188-8*13,13)
LIVRO=(f'<path d="M244 70 q48 -20 86 6 q38 -26 86 -6 v112 q-48 -18 -86 6 q-38 -24 -86 -6z" fill="{NAV}"/>'
       f'<path d="M254 78 q40 -14 70 6 v96 q-30 -18 -70 -6z M406 78 q-40 -14 -70 6 v96 q30 -18 70 -6z" fill="{CR}"/>'
       +''.join(f'<path d="M266 {y} q24 -6 46 2 M348 {y+2} q24 -8 46 -2" fill="none" stroke="#C9C5D6" stroke-width="5" stroke-linecap="round"/>' for y in (104,126,148))
       +f'<path d="M372 70 v52 l10 -10 10 10 v-56" fill="{OU}"/>')
EXCL=selo(330,110,f'<text x="330" y="134" text-anchor="middle" font-family="NY,Georgia,serif" font-weight="700" font-size="68" fill="{NAV}">!</text>')
AMPULHETA=(f'<path d="M296 50 h70 M296 176 h70" stroke="{NAV}" stroke-width="12" stroke-linecap="round"/>'
           f'<path d="M304 56 q0 40 27 57 q-27 17 -27 57 h54 q0 -40 -27 -57 q27 -17 27 -57z" fill="{CR}" stroke="{NAV}" stroke-width="7" stroke-linejoin="round"/>'
           f'<path d="M314 70 q4 28 17 38 q13 -10 17 -38z M331 150 l-20 18 h40z" fill="{OU}"/>')
BANDEIRA=(f'<path d="M318 380 V40" stroke="{NAV}" stroke-width="10" stroke-linecap="round"/><path d="M322 46 q40 -14 70 6 q-26 24 0 52 q-32 -18 -70 -4z" fill="{OU}" stroke="{NAV}" stroke-width="6" stroke-linejoin="round"/>'
          f'<rect x="300" y="374" width="36" height="12" rx="6" fill="{NAV}"/>')
F2=[('simulado','simulado.',masc(60,180,22,'lado')+CRONO),
    ('caderno','caderno de erros.',masc(40,200,20)+CADERNO),
    ('cafe','café primeiro.',masc(40,200,20,'feliz')+CAFE),
    ('escada','subindo a escada.',escada()),
    ('lei','lendo a lei.',masc(40,210,19,'lado')+LIVRO),
    ('certeza','certeza.',masc(60,180,22)+EXCL),
    ('foco','foco.',masc(40,200,20)+AMPULHETA),
    ('prova','rumo à prova.',masc(30,214,18,'feliz','acena')+BANDEIRA)]
SOL=(f'<circle cx="330" cy="118" r="46" fill="{OU}" stroke="{NAV}" stroke-width="7"/>'
     +''.join(f'<path d="M{330+62*math.cos(t):.0f} {118+62*math.sin(t):.0f} L{330+86*math.cos(t):.0f} {118+86*math.sin(t):.0f}" stroke="{OU}" stroke-width="9" stroke-linecap="round"/>' for t in [math.radians(g) for g in range(-180,1,30)]))
LAPIS=(f'<g transform="rotate(35 330 110)"><rect x="312" y="30" width="36" height="130" rx="4" fill="{OU}" stroke="{NAV}" stroke-width="7"/>'
       f'<rect x="312" y="30" width="36" height="24" fill="{COR}" stroke="{NAV}" stroke-width="7"/><path d="M312 160 L330 196 L348 160z" fill="{CR}" stroke="{NAV}" stroke-width="7" stroke-linejoin="round"/>'
       f'<path d="M324 184 L330 196 L336 184z" fill="{NAV}"/></g>')
TRINCA=selo(330,110,f'<text x="330" y="134" text-anchor="middle" font-family="NY,Georgia,serif" font-weight="700" font-size="68" fill="{NAV}">!</text>'
            f'<path d="M296 70 l18 22 -10 14 22 18 -8 16 24 20" fill="none" stroke="{COR}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>')
INTERROG=selo(330,110,f'<text x="330" y="134" text-anchor="middle" font-family="Helvetica Neue,Arial,sans-serif" font-weight="700" font-size="64" fill="{NAV}">?</text>')
PASTA=(f'<path d="M268 74 h46 l12 14 h68 a8 8 0 0 1 8 8 v80 a8 8 0 0 1 -8 8 h-118 a8 8 0 0 1 -8 -8z" fill="{NAV}"/>'
       f'<rect x="268" y="98" width="134" height="86" rx="8" fill="{OU}" stroke="{NAV}" stroke-width="7"/>'
       f'<path d="M310 140 l14 15 30 -32" fill="none" stroke="{NAV}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>')
COFRE=(f'<rect x="262" y="46" width="140" height="140" rx="16" fill="{NAV}"/><rect x="274" y="58" width="116" height="116" rx="10" fill="none" stroke="#3A4470" stroke-width="5"/>'
       f'<circle cx="332" cy="116" r="36" fill="{OU}" stroke="{NAV}" stroke-width="5"/>'
       +''.join(f'<path d="M{332+27*math.cos(t):.0f} {116+27*math.sin(t):.0f} L{332+33*math.cos(t):.0f} {116+33*math.sin(t):.0f}" stroke="{NAV}" stroke-width="4"/>' for t in [math.radians(g) for g in range(0,360,30)])
       +f'<path d="M332 116 L332 92" stroke="{NAV}" stroke-width="7" stroke-linecap="round"/><rect x="276" y="186" width="20" height="10" rx="3" fill="{NAV}"/><rect x="368" y="186" width="20" height="10" rx="3" fill="{NAV}"/>')
def calendario():
    o=f'<rect x="262" y="50" width="140" height="132" rx="12" fill="{CR}" stroke="{NAV}" stroke-width="7"/><path d="M262 62 a12 12 0 0 1 12 -12 h116 a12 12 0 0 1 12 12 v24 h-140z" fill="{NAV}"/>'
    o+=f'<path d="M290 40 v22 M374 40 v22" stroke="{NAV}" stroke-width="9" stroke-linecap="round"/>'
    for i in range(9):
        x=284+(i%3)*42; y=104+(i//3)*26
        o+=(f'<path d="M{x} {y+4} l7 8 14 -15" fill="none" stroke="{OU}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>' if i<8 else f'<rect x="{x}" y="{y-4}" width="20" height="18" rx="3" fill="none" stroke="#C9C5D6" stroke-width="4"/>')
    return o
LUA=(f'<path d="M356 52 a58 58 0 1 0 22 98 a46 46 0 1 1 -22 -98z" fill="{OU}" stroke="{NAV}" stroke-width="7" stroke-linejoin="round"/>'
     +''.join(f'<path transform="translate({x} {y}) scale({k})" d="M0 -14 L4 -4 14 0 4 4 0 14 -4 4 -14 0 -4 -4z" fill="{OU}"/>' for x,y,k in ((392,92,1),(250,70,.8),(274,150,.6))))
F3=[('bomdia','bom dia.',masc(60,190,22,'feliz')+SOL),
    ('anotando','anotando.',masc(50,196,21,'lado')+LAPIS),
    ('ilusao','ilusão de saber.',masc(60,180,22)+TRINCA),
    ('chutei','chutei.',masc(60,180,22,'lado')+INTERROG),
    ('fila','fila zerada.',masc(44,200,20,'feliz')+PASTA),
    ('cofre','tudo no cofre.',masc(40,210,19)+COFRE),
    ('diacheio','dia cheio.',masc(40,210,19,'feliz')+calendario()),
    ('boanoite','boa noite.',masc(60,190,22,'fechado')+LUA)]
def fone(x,y,w=92,h=160,dentro=''):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{NAV}"/><rect x="{x+8}" y="{y+8}" width="{w-16}" height="{h-16}" rx="9" fill="{CR}"/>'
            f'<rect x="{x+w/2-12}" y="{y+14}" width="24" height="6" rx="3" fill="{NAV}"/>{dentro}')
def linhas(x,y): return ''.join(f'<path d="M{x} {y+i*20} h{w}" stroke="#C9C5D6" stroke-width="7" stroke-linecap="round"/>' for i,w in enumerate((48,36)))+''.join(f'<circle cx="{x+4}" cy="{y+50+i*22}" r="7" fill="{OU if i==1 else "#C9C5D6"}"/><path d="M{x+20} {y+50+i*22} h28" stroke="#C9C5D6" stroke-width="6" stroke-linecap="round"/>' for i in range(3))
MOVE=''.join(f'<path d="M{x} {y} h{w}" stroke="{OU}" stroke-width="10" stroke-linecap="round"/>' for x,y,w in ((22,190,66),(6,232,72),(30,274,52)))
BOLSO=(f'<path d="M96 236 h228 v96 q0 62 -114 84 q-114 -22 -114 -84z" fill="{NAV}" stroke="{NAV}" stroke-width="8" stroke-linejoin="round"/>'
       f'<path d="M96 262 h228" stroke="{OU}" stroke-width="6" stroke-dasharray="14 9"/><path d="M112 280 v50 q0 48 98 68 q98 -20 98 -68 v-50" fill="none" stroke="{OU}" stroke-width="5" stroke-dasharray="14 9"/>')
F4=[('celular','na mão.',masc(30,200,20,'feliz')+fone(290,40,dentro=linhas(312,82))),
    ('embalo','no embalo.',f'<g transform="rotate(-7 250 230)">{masc(122,150,22,"feliz")}</g>'+MOVE),
    ('bolso','no bolso.',f'<g transform="translate(0 -26)">{masc(78,96,22,"feliz","acena")}{BOLSO}</g>'),
    ('cofrenamao','o cofre inteiro.',fone(120,24,180,350,cristal(210,206,.5)))]
F5=[('integral','entendi.',masc(60,180,22,'feliz')+selo(330,110,f'<text x="330" y="134" text-anchor="middle" font-family="STIX Two Math,Georgia,serif" font-size="62" fill="{NAV}">∫</text>')),
    ('umterco','sei o porquê.',cristal(196,214,.98)+selo(318,92,f'<text x="318" y="86" text-anchor="middle" font-family="NY,Georgia,serif" font-weight="700" font-size="34" fill="{NAV}">1</text><path d="M298 94 h40" stroke="{NAV}" stroke-width="5"/><text x="318" y="124" text-anchor="middle" font-family="NY,Georgia,serif" font-weight="700" font-size="34" fill="{NAV}">3</text>'))]
PLANTA=(f'<path d="M296 142 h72 l-10 50 h-52z" fill="{OU}" stroke="{NAV}" stroke-width="7" stroke-linejoin="round"/><path d="M332 140 V66" stroke="{NAV}" stroke-width="7" stroke-linecap="round"/>'
        f'<path d="M332 104 q-44 4 -50 -36 q44 -4 50 36z" fill="{LIL}" stroke="{NAV}" stroke-width="6" stroke-linejoin="round"/><path d="M332 80 q0 -46 48 -48 q4 46 -48 48z" fill="{LIL}" stroke="{NAV}" stroke-width="6" stroke-linejoin="round"/>')
PILHA=''.join(f'<rect x="{x}" y="{y}" width="{w}" height="26" rx="5" fill="{c}" stroke="{NAV}" stroke-width="6"/><path d="M{x+18} {y+3} v20 M{x+w-18} {y+3} v20" stroke="{NAV}" stroke-width="4"/>' for x,y,w,c in ((120,150,180,OU),(136,124,160,CR),(112,98,176,LIL),(132,72,150,COR),(124,46,170,OU)))
F6=[('processo','um pouco por dia.',masc(40,200,20,'feliz')+PLANTA),
    ('pilha','quinze matérias.',masc(78,182,22)+PILHA),
    ('crescendo','crescendo.',cristal(180,250,.8)+f'<path d="M184 122 L300 74 M246 180 L300 74 M300 74 L356 130 M250 190 L356 130" stroke="{OU}" stroke-width="9" stroke-linecap="round"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="15" fill="{OU}" stroke="{NAV}" stroke-width="6"/>' for x,y in ((300,74),(356,130))))]
FILTRO='''<filter id="b" x="-20%" y="-20%" width="140%" height="140%"><feMorphology in="SourceAlpha" operator="dilate" radius="11" result="d"/>
<feFlood flood-color="#fff"/><feComposite in2="d" operator="in" result="w"/><feGaussianBlur in="d" stdDeviation="6" result="s"/>
<feFlood flood-color="#101629" flood-opacity=".28"/><feComposite in2="s" operator="in" result="sh"/><feOffset in="sh" dy="5" result="sh2"/>
<feMerge><feMergeNode in="sh2"/><feMergeNode in="w"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'''
def svg(desenho,txt):
    t=(f'<text x="210" y="468" text-anchor="middle" font-family="NY,Georgia,serif" font-style="italic" font-size="{62 if len(txt)<12 else 50}" fill="{NAV}" stroke="{NAV}" stroke-width="1">{txt}</text>') if txt else ''
    return f'<svg viewBox="0 0 420 500" width="512" height="512" preserveAspectRatio="xMidYMid meet"><defs>{FILTRO}</defs><g filter="url(#b)">{desenho}{t}</g></svg>'
def shot(h,png):
    (S/'x.html').write_text(h)
    subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--user-data-dir='+str(S/'cr'),'--hide-scrollbars','--force-device-scale-factor=1','--window-size=512,512','--default-background-color=00000000','--screenshot='+str(d/png),(S/'x.html').as_uri()],stderr=subprocess.DEVNULL,timeout=60)
import sys
RODADAS={1:(F,1),2:(F2,9),3:(F3,17),4:(F4,25),5:(F5,29),6:(F6,31)}
for rod in ([int(x) for x in sys.argv[1:]] or [1,2,3,4,5,6]):
    lista,ini=RODADAS[rod]
    for i,(k,txt,desenho) in enumerate(lista,ini):
        nome=f'Claude - {i} {k}'
        shot(f'<!doctype html><meta charset="utf-8"><style>{NY}*{{margin:0}}body{{background:transparent;width:512px;height:512px}}</style>{svg(desenho,txt)}',nome+'.png')
        Image.open(nome+'.png').save(nome+'.webp','WEBP',quality=90,method=6)
    pv=Image.new('RGB',(1300,720 if len(lista)>4 else 370),'#E7DED3')
    for j,(k,_,_) in enumerate(lista):
        im=Image.open(f'Claude - {ini+j} {k}.png').convert('RGBA').resize((270,270),Image.LANCZOS)
        pv.paste(im,(50+(j%4)*300,50+(j//4)*320),im)
    pv.save(f'Claude - prévia {rod}.png')
print('ok')
