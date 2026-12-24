"""Story (9:16, 1080x1920) sem nada escrito: um navio de contêineres no horizonte, sozinho ou com o print da nota
(II: fato gerador e seu momento). O texto e a hora o Pedro põe no Instagram; a metade de baixo fica livre.
Uso: python3 story-hora.py  →  "Story - Navio <com nota|sozinho> (claro|escuro).png"
"""
import pathlib
_d=pathlib.Path(__file__).resolve().parent
exec((_d/'questoes-carrossel.py').read_text().split('\nSL=')[0])
W,H=1080,1920
def cena(HZ):
    T='var(--texto)'; a=''
    # sol no horizonte, com o reflexo na água
    a+=f'<path d="M640 {HZ} a120 120 0 0 1 240 0 Z" fill="var(--ouro)"/>'
    a+=f'<path d="M0 {HZ} H1080" stroke="{T}" stroke-width="3"/>'
    for i,(w,o) in enumerate(((176,.8),(130,.62),(150,.46),(84,.34),(104,.22),(46,.14))): a+=f'<path d="M{760-w/2} {HZ+26+i*24} h{w}" stroke="var(--ouro)" stroke-width="5" stroke-linecap="round" opacity="{o}"/>'
    # navio de carga em traço
    a+=f'<g stroke="{T}" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round" fill="var(--fundo)"><path d="M150 {HZ-62} H610 L574 {HZ} H186 Z"/>'
    a+=f'<path d="M186 {HZ-62} v-104 h74 v104"/><path d="M174 {HZ-166} h98"/><path d="M206 {HZ-166} v-36 h28 v36"/><path d="M200 {HZ-140} h46"/>'
    cor={(1,1):'var(--acao)',(3,0):'#E5683A',(2,2):'var(--ouro)'}
    for c,alt in enumerate((2,3,3,2)):
        for l in range(alt): a+=f'<rect x="{284+c*72}" y="{HZ-62-(l+1)*36}" width="72" height="36" fill="{cor.get((c,l),"var(--fundo)")}"/>'
    a+='</g>'
    for x,y,w in ((96,34,120),(300,52,170),(180,86,90),(470,96,120)): a+=f'<path d="M{x} {HZ+y} h{w}" stroke="{T}" stroke-width="2.5" stroke-linecap="round" opacity=".28"/>'
    return f'<svg style="position:absolute;left:0;top:0" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{a}</svg>'
CSS+=f'body{{height:{H}px}}'
NOTA=('prints/obsidian-fato-gerador.png',1189,873)
for nome,corpo in (('com nota',cena(1090)+janela((56,196,1141,607),96,300,888,'',NOTA)[0]),('sozinho',cena(960))):
    for n,c in PAL.items():
        f=f'Story - Navio {nome} ({n})'; v=';'.join(f'--{k}:{x}' for k,x in c.items())
        (d/(f+'.html')).write_text(f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>{f}</title><style>:root{{{v}}}{CSS}</style><body>{corpo}</body></html>')
        subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files',f'--user-data-dir={S}',f'--window-size={W},{H}','--virtual-time-budget=3000',f'--screenshot={d/(f+".png")}',(d/(f+'.html')).as_uri()],check=True,capture_output=True,timeout=90)
