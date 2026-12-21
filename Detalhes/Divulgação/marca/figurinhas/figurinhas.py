"""Figurinhas do Nexus (512x512, fundo transparente, recorte branco de adesivo): o cristal do símbolo, sem rosto,
em cada estado do método. Uso: python3 figurinhas.py → <n> <nome>.png e .webp (WhatsApp) e Figurinhas - prévia.png."""
import subprocess,tempfile,pathlib,os
from PIL import Image
d=pathlib.Path(__file__).resolve().parent; os.chdir(d); S=pathlib.Path(tempfile.mkdtemp())
NY='@font-face{font-family:NY;src:url(file:///System/Library/Fonts/NewYork.ttf)}@font-face{font-family:NY;font-style:italic;src:url(file:///System/Library/Fonts/NewYorkItalic.ttf)}'
NAV,LIL,ROX,OU,CR='#101629','#BFA6FA','#6F3BD0','#D8B65C','#F4F3EE'
V={'t':(200,52),'ul':(128,140),'ur':(282,126),'l':(104,262),'r':(300,250),'b':(194,352),'d':(168,262)}; C=(208,196)
E=[('t','ul'),('t','ur'),('ul','l'),('ur','r'),('l','b'),('r','b'),('t','c'),('ul','c'),('ur','c'),('c','r'),('c','d'),('ul','d'),('l','d'),('d','b'),('c','b')]
P=lambda k:C if k=='c' else V[k]
CASCO=' '.join(f'{x},{y}' for x,y in (V[k] for k in ('t','ur','r','b','l','ul')))
ln=lambda a,b,cor,w=8,extra='':f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{cor}" stroke-width="{w}" stroke-linecap="round" {extra}/>'
no=lambda p,r,cor:f'<circle cx="{p[0]}" cy="{p[1]}" r="{r}" fill="{cor}"/>'
def cristal(linha=LIL,nucleo=OU,nos=LIL,quebra=None,todos_ouro=False):
    o=f'<polygon points="{CASCO}" fill="{NAV}" stroke="{NAV}" stroke-width="30" stroke-linejoin="round"/>'
    for a,b in E:
        o+=ln(P(a),P(b),linha,8,'stroke-dasharray="4 16" opacity=".55"' if (a,b)==quebra else '')
    o+=''.join(no(v,14,OU if todos_ouro else nos) for v in V.values())
    return o+no(C,19,nucleo)
def selo_txt(sim,x=300,y=92,r=50):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{OU}" stroke="{NAV}" stroke-width="8"/><text x="{x}" y="{y+25}" text-anchor="middle" font-family="NY,Georgia,serif" font-weight="700" font-size="72" fill="{NAV}">{sim}</text>'
ESTRELA=lambda x,y,s=1:f'<path transform="translate({x} {y}) scale({s})" d="M0 -30 L8 -8 30 0 8 8 0 30 -8 8 -30 0 -8 -8z" fill="{OU}" stroke="{NAV}" stroke-width="5" stroke-linejoin="round"/>'
CHECK=f'<circle cx="300" cy="92" r="50" fill="{OU}" stroke="{NAV}" stroke-width="8"/><path d="M276 92 l16 17 32 -34" fill="none" stroke="{NAV}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
SETA=f'<circle cx="300" cy="92" r="50" fill="{OU}" stroke="{NAV}" stroke-width="8"/><path d="M322 84 a24 24 0 1 0 -6 26" fill="none" stroke="{NAV}" stroke-width="9" stroke-linecap="round"/><path d="M326 66 l-2 22 -20 -6" fill="none" stroke="{NAV}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
ORB=f'<ellipse cx="204" cy="206" rx="178" ry="62" transform="rotate(-24 204 206)" fill="none" stroke="{OU}" stroke-width="9"/><circle cx="356" cy="126" r="14" fill="{OU}" stroke="{NAV}" stroke-width="5"/>'
F=[('nexus','',cristal()),
   ('certeza','certeza!',cristal()+selo_txt('!')),
   ('chutei','chutei?',cristal()+selo_txt('?')),
   ('errei','errei.',cristal(quebra=('c','b'),nucleo='#E07A6A')),
   ('acertei','acertei.',cristal(todos_ouro=True)+ESTRELA(318,86)+ESTRELA(80,120,.6)),
   ('amanha','amanhã de novo.',cristal()+SETA),
   ('revisado','revisado.',cristal()+CHECK),
   ('foco','foco.',ORB[:0]+cristal()+ORB)]
FILTRO='''<filter id="b" x="-20%" y="-20%" width="140%" height="140%"><feMorphology in="SourceAlpha" operator="dilate" radius="11" result="d"/>
<feFlood flood-color="#fff"/><feComposite in2="d" operator="in" result="w"/><feGaussianBlur in="d" stdDeviation="6" result="s"/>
<feFlood flood-color="#101629" flood-opacity=".28"/><feComposite in2="s" operator="in" result="sh"/><feOffset in="sh" dy="5" result="sh2"/>
<feMerge><feMergeNode in="sh2"/><feMergeNode in="w"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'''
def svg(desenho,txt):
    dy=-22 if txt else 0
    t=(f'<text x="210" y="456" text-anchor="middle" font-family="NY,Georgia,serif" font-style="italic" font-size="{64 if len(txt)<12 else 50}" fill="{NAV}" '
       f'stroke="{NAV}" stroke-width="1">{txt}</text>') if txt else ''
    return (f'<svg viewBox="0 0 420 490" width="512" height="512" preserveAspectRatio="xMidYMid meet"><defs>{FILTRO}</defs>'
            f'<g filter="url(#b)"><g transform="translate(0 {dy+30})">{desenho}</g>{t}</g></svg>')
def shot(h,png):
    (S/'x.html').write_text(h)
    subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--user-data-dir='+str(S/'cr'),'--hide-scrollbars','--force-device-scale-factor=1','--window-size=512,512','--default-background-color=00000000','--screenshot='+str(d/png),(S/'x.html').as_uri()],stderr=subprocess.DEVNULL,timeout=60)
for i,(k,txt,desenho) in enumerate(F,1):
    nome=f'{i} {k}'
    shot(f'<!doctype html><meta charset="utf-8"><style>{NY}*{{margin:0}}body{{background:transparent;width:512px;height:512px}}</style>{svg(desenho,txt)}',nome+'.png')
    Image.open(nome+'.png').save(nome+'.webp','WEBP',quality=90,method=6)
# prévia: as figurinhas sobre um fundo de conversa
pv=Image.new('RGB',(4*300+100,2*320+80),'#E7DED3'); 
for i,(k,_,_) in enumerate(F,1):
    im=Image.open(f'{i} {k}.png').convert('RGBA').resize((270,270),Image.LANCZOS)
    pv.paste(im,(50+((i-1)%4)*300,50+((i-1)//4)*320),im)
pv.save('Figurinhas - prévia.png'); print('ok')
