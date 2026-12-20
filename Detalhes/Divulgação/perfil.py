"""Foto de perfil do Instagram do Nexus (1080x1080, pensada para o recorte redondo).
O cristal da marca (marca/cristal-*.jpg, com a rede em ouro) em cima, o nome NEXUS em serifa com espaçamento largo,
"APRENDIZAGEM ATIVA" em letras pequenas embaixo, os ícones do método orbitando como planetas e uma órbita pontilhada no limite do círculo, sobre o papel com grão.
Uso: ARREMATE=nos|lema|nenhum python3 perfil.py   (gera Perfil - Nexus e Perfil - Nexus sem ícones, claro e escuro, e a prévia redonda)"""
import os,subprocess,tempfile,pathlib
d=pathlib.Path(__file__).resolve().parent; os.chdir(d); S=pathlib.Path(tempfile.mkdtemp())
PAL={'claro':dict(fundo='#F4F3EE',texto='#101629',ouro='#B8933A',grao='multiply',graoop='.10',img='marca/cristal-claro.jpg',mix='multiply'),
     'escuro':dict(fundo='#101629',texto='#F4F3EE',ouro='#D8B65C',grao='screen',graoop='.06',img='marca/cristal-escuro.jpg',mix='normal')}
NY='@font-face{font-family:NY;src:url(file:///System/Library/Fonts/NewYork.ttf)}'
GRAO="url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='400' height='400'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 .5 0 0 0 0 .45 0 0 0 0 .38 0 0 0 1 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>\")"
W=1000; H=round(W*575/1320)   # largura do cristal com a rede
# arremate embaixo do nome: 'nos' (três nós da rede ligados), 'lema' (DIÁRIO DE ESTUDOS) ou 'nenhum'
ARR=os.environ.get('ARREMATE','lema')
ARREMATE={'nenhum':'','lema':'',
 'nos':'<polyline points="470,846 540,826 610,846" fill="none" stroke="var(--ouro)" stroke-width="2" opacity=".8"/>'
       +''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="var(--ouro)"/>' for x,y,r in ((470,846,6),(540,826,9),(610,846,6)))}
FRASE=os.environ.get('FRASE','APRENDIZAGEM ATIVA')   # a frase embaixo do nome
LEMA=f'<p style="position:absolute;left:0;right:0;top:830px;text-align:center;font-family:Helvetica Neue,sans-serif;font-size:26px;letter-spacing:.5em;text-indent:.5em;color:var(--ouro);opacity:.85">{FRASE}</p>' 
# ícones do método, em traço de ouro, orbitando na órbita pontilhada como planetas (centro 0,0, caixa de ±16 px)
IC={
 'notas':  '<path d="M-16 -10 Q-8 -14 0 -9 Q8 -14 16 -10 V12 Q8 8 0 13 Q-8 8 -16 12 Z M0 -9 V13"/>',
 'revisao':'<path d="M13 -4 A13 13 0 1 0 12 7"/><path d="M14 -13 V-3 H4"/>',
 'questoes':'<rect x="-14" y="-14" width="28" height="28" rx="4"/><path d="M-7 0 L-2 6 L8 -6"/>',
 'erros':  '<circle r="14"/><circle r="7"/><circle r="1.5" fill="var(--ouro)"/>',
 'escada': '<path d="M-15 14 H-7 V5 H1 V-4 H9 V-13 H15"/>',
 'ia':     '<path d="M0 -15 Q2 -2 15 0 Q2 2 0 15 Q-2 2 -15 0 Q-2 -2 0 -15 Z"/>'}
ORBITA=['revisao','questoes','erros','escada','ia','notas']   # de cima, no sentido do relógio
ICONES=True   # o laço do fim gera as duas versões
def planetas():
    import math
    s=''
    for k,nome in enumerate(ORBITA):
        a=math.radians(-90+k*360/len(ORBITA)); x,y=540+486*math.cos(a),540+486*math.sin(a)
        s+=(f'<g transform="translate({x:.0f} {y:.0f})"><circle r="38" fill="var(--fundo)" stroke="var(--ouro)" stroke-width="2"/>'
            f'<g fill="none" stroke="var(--ouro)" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">{IC[nome]}</g></g>')
    return s
def pagina(c):
    return f'''<style>{NY}*{{margin:0}}
body{{width:1080px;height:1080px;overflow:hidden;position:relative;background:var(--fundo)}}
body::after{{content:"";position:absolute;inset:0;background-image:{GRAO};mix-blend-mode:var(--grao);opacity:var(--graoop)}}
.cr{{position:absolute;left:{(1080-W)//2}px;top:200px;width:{W}px;height:{H}px;background:url({c["img"]}) 0 0/100% 100%;mix-blend-mode:{c["mix"]};
-webkit-mask-image:radial-gradient(ellipse 50% 50% at 50% 50%,#000 62%,transparent 100%)}}
.nm{{position:absolute;left:0;right:0;top:668px;text-align:center;font-family:NY,Georgia,serif;font-size:132px;line-height:1;letter-spacing:.24em;text-indent:.24em;color:var(--ouro)}}
svg{{position:absolute;inset:0}}</style>
<body><svg viewBox="0 0 1080 1080" aria-hidden="true">
<circle cx="540" cy="540" r="486" fill="none" stroke="var(--ouro)" stroke-width="2" stroke-dasharray="1 12" stroke-linecap="round" opacity=".7"/>
{ARREMATE[ARR]}{planetas() if ICONES else ''}</svg>
<div class="cr" role="img" aria-label="Cristal"></div><p class="nm">NEXUS</p>{LEMA if ARR=='lema' else ''}</body>'''
def shot(html,png):
    p=subprocess.Popen(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--user-data-dir='+str(S/'cr'),'--no-first-run','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1080,1080','--screenshot='+str(d/png),(d/html).as_uri()],stderr=subprocess.DEVNULL)
    try:p.wait(40)
    except subprocess.TimeoutExpired:p.kill()
for ICONES in (True,False):   # gera as duas: com os ícones do método e sem eles
  for n,c in PAL.items():
    f=f'Perfil - Nexus ({n})' if ICONES else f'Perfil - Nexus sem ícones ({n})'; v=';'.join(f'--{k}:{x}' for k,x in c.items() if k not in ('img','mix'))
    (d/(f+'.html')).write_text(f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>{f}</title><style>:root{{{v}}}</style>{pagina(c)}</html>')
    shot(f+'.html',f+'.png'); print(f)
try:
    from PIL import Image,ImageDraw
    P=Image.new('RGB',(1060,440),'#888')
    for i,n in enumerate(PAL):
        im=Image.open(f'Perfil - Nexus ({n}).png').convert('RGB')
        for j,sz in enumerate([400,110]):
            t=im.resize((sz,sz),Image.LANCZOS); m=Image.new('L',(sz,sz),0); ImageDraw.Draw(m).ellipse((0,0,sz,sz),fill=255)
            P.paste(t,(20+i*520+(0 if j==0 else 410),20 if j==0 else 160),m)
    P.save('Perfil - prévia redonda.png')
except ImportError: pass
