"""Mascote do Nexus: o cristal do conceito A virado personagem, para figurinha e emoji (traço grosso, poucas facetas,
cara na faceta da frente, nós de ouro nos vértices lembrando o grafo). Uso: python3 mascote.py
→ Mascote - prancha.png, um PNG 512 transparente por expressão (Mascote - <expressão>.png) e o lockup com o nome."""
import subprocess,tempfile,pathlib,os
d=pathlib.Path(__file__).resolve().parent; os.chdir(d); S=pathlib.Path(tempfile.mkdtemp())
NY='@font-face{font-family:NY;src:url(file:///System/Library/Fonts/NewYork.ttf)}'
O={'t':(200,34),'ul':(92,122),'ur':(308,112),'l':(78,256),'r':(322,250),'b':(198,382)}
F={'f1':(148,140),'f2':(258,132),'f3':(282,252),'f4':(200,334),'f5':(118,258)}
pts=lambda *ks:' '.join(f'{(O|F)[k][0]},{(O|F)[k][1]}' for k in ks)
ROXO=('#7C66D6','#4A33A8','#33227E','#24185E','#3D2A92','#5B43BE')   # topo, direita, baixo-dir., baixo-esq., esquerda, frente (sóbrio)
TR='#101629'
def corpo():
    o=f'<polygon points="{pts("t","ur","r","b","l","ul")}" fill="#fff" stroke="#fff" stroke-width="24" stroke-linejoin="round"/>'
    for cor,ks in zip(ROXO,(('t','ur','f2','f1','ul'),('ur','r','f3','f2'),('r','b','f4','f3'),('b','l','f5','f4'),('l','ul','f1','f5'),('f1','f2','f3','f4','f5'))):
        o+=f'<polygon points="{pts(*ks)}" fill="{cor}" stroke="{TR}" stroke-width="4" stroke-linejoin="round"/>'
    o+=f'<polygon points="{pts("t","ur","r","b","l","ul")}" fill="none" stroke="{TR}" stroke-width="7" stroke-linejoin="round"/>'
    o+=f'<path d="M{F["f1"][0]+8} {F["f1"][1]+8} L {F["f2"][0]-10} {F["f2"][1]+6}" stroke="#fff" stroke-width="4" opacity=".35" stroke-linecap="round"/>'
    o+=''.join(f'<circle cx="{x}" cy="{y}" r="8" fill="#D8B65C" stroke="{TR}" stroke-width="4"/>' for x,y in O.values())
    return o
OLHO=lambda x,y,ry=12:f'<ellipse cx="{x}" cy="{y}" rx="9" ry="{ry}" fill="#F4F3EE"/><circle cx="{x+1}" cy="{y+1}" r="6" fill="{TR}"/>'
TX=f'stroke="#F4F3EE" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"'
SOB=lambda d1=0,d2=0:f'<path d="M154 {200+d1} L 184 {198+d1}" {TX}/><path d="M220 {196+d2} L 250 {196+d2}" {TX}/>'
OCULOS=f'<circle cx="170" cy="222" r="25" fill="none" stroke="#D8B65C" stroke-width="5"/><circle cx="236" cy="218" r="25" fill="none" stroke="#D8B65C" stroke-width="5"/><path d="M195 220 Q 203 212, 211 219" fill="none" stroke="#D8B65C" stroke-width="5"/>'
def balao(sim,x=336,y=74):
    return (f'<circle cx="{x}" cy="{y}" r="38" fill="{TR}" stroke="#fff" stroke-width="6"/>'
            f'<text x="{x}" y="{y+19}" text-anchor="middle" font-family="NY,Georgia,serif" font-size="54" fill="#D8B65C">{sim}</text>')
BASE=SOB()+OLHO(169,222)+OLHO(235,218)
EXP={
 'oi':      ('o Nexus',         BASE+f'<path d="M188 266 Q 204 274, 220 264" {TX}/>'),
 'estudioso':('com óculos',     BASE+OCULOS+f'<path d="M188 268 Q 204 274, 220 266" {TX}/>'),
 'certeza': ('! tenho certeza', SOB(4,-4)+OLHO(169,224,10)+OLHO(235,218)+f'<path d="M186 266 Q 206 274, 224 260" {TX}/>'+balao('!')),
 'chute':   ('? chutei',        SOB(0,-10)+OLHO(169,222)+OLHO(235,218)+f'<path d="M188 268 L 222 262" {TX}/>'+balao('?')),
 'ops':     ('errei',           f'<path d="M154 206 L 184 200" {TX}/><path d="M220 198 L 250 204" {TX}/><path d="M158 224 L 182 224 M224 220 L 248 220" {TX}/><path d="M190 270 Q 204 262, 218 270" {TX}/>'),
 'acertei': ('acertei',         SOB(-4,-4)+f'<path d="M158 226 Q 170 214, 182 226 M224 222 Q 236 210, 248 222" {TX}/><path d="M184 260 Q 204 278, 224 258" {TX}/>'+'<path d="M300 140 l5 14 14 5 -14 5 -5 14 -5 -14 -14 -5 14 -5z" fill="#D8B65C"/>'),
 'revisao': ('revisão amanhã',  f'<path d="M156 224 Q 170 232, 184 224 M222 220 Q 236 228, 250 220" {TX}/><path d="M194 266 L 214 266" {TX}/>'+'<text x="292" y="118" font-family="NY,Georgia,serif" font-style="italic" font-size="46" fill="#D8B65C">z</text><text x="326" y="80" font-family="NY,Georgia,serif" font-style="italic" font-size="32" fill="#D8B65C">z</text>'),
}
svg=lambda k,w=240:f'<svg viewBox="40 0 340 410" width="{w}" height="{w*410/340:.0f}" style="overflow:visible;filter:drop-shadow(0 5px 8px rgba(16,22,41,.22))">{corpo()}{EXP[k][1]}</svg>'
CSS=NY+'''*{margin:0;box-sizing:border-box}body{font-family:"Helvetica Neue",sans-serif;width:2000px}
.f{display:flex;align-items:flex-end;justify-content:space-around;padding:70px 40px 40px}.c{display:flex;flex-direction:column;align-items:center;gap:18px}
.c p{font-family:NY,Georgia,serif;font-style:italic;font-size:26px}.cl{background:#F4F3EE;color:#5C6072}.es{background:#101629;color:#AEB4CC}
.h{font-size:16px;letter-spacing:.3em;text-transform:uppercase;padding:40px 60px 0}
.lk{display:flex;align-items:center;gap:40px;padding:60px 120px}.lk b{font-family:NY,Georgia,serif;font-weight:400;font-size:120px;letter-spacing:.2em}
.lk i{display:block;font-style:normal;font-size:20px;letter-spacing:.5em;margin-top:8px}'''
def linha(cls):
    return f'<div class="f {cls}">'+''.join(f'<div class="c">{svg(k)}<p>{EXP[k][0]}</p></div>' for k in EXP)+'</div>'
tam=lambda cls:f'<div class="f {cls}" style="align-items:center;justify-content:flex-start;gap:60px;padding:40px 60px">'+''.join(f'<div class="c">{svg("estudioso",w)}<p style="font-size:18px">{w}px</p></div>' for w in (160,96,64,40,24))+'</div>'
lock=lambda cls,cor:f'<div class="lk {cls}">{svg("estudioso",200)}<div><b style="color:{cor}">NEXUS</b><i>APRENDIZAGEM ATIVA</i></div></div>'
html=f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><p class="h cl">Mascote · figurinhas e emoji</p>{linha("cl")}{linha("es")}<p class="h cl">Tamanhos</p>{tam("cl")}{tam("es")}{lock("cl","#101629")}{lock("es","#F4F3EE")}'
def shot(h,png,w,hh,transp=False):
    (S/'x.html').write_text(h)
    a=['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--user-data-dir='+str(S/'cr'),'--hide-scrollbars','--force-device-scale-factor=1',f'--window-size={w},{hh}','--screenshot='+str(d/png)]
    if transp: a.append('--default-background-color=00000000')
    subprocess.run(a+[(S/'x.html').as_uri()],stderr=subprocess.DEVNULL,timeout=60)
shot(html,'Mascote - prancha.png',2000,2000)
for k in EXP:
    shot(f'<!doctype html><meta charset="utf-8"><style>{NY}*{{margin:0}}body{{background:transparent;display:flex;align-items:center;justify-content:center;width:512px;height:512px}}</style>{svg(k,380)}',f'Mascote - {k}.png',512,512,True)
print('ok')
