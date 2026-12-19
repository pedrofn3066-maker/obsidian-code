"""Série "Bastidores": prints reais do cofre (Obsidian) e do Claude Code montados como fotos impressas sobre papel.
Visual clássico e orgânico: papel com grão, fotos com borda branca e fita, legenda de museu, cristal em traço de ouro.
Uso: python3 bastidores.py   (gera Story - Bastidores do fechamento (claro|escuro).png a partir de prints/)
Precisa do Chrome. Paleta da marca em PAL (mesma do gerar-story.py)."""
import os,subprocess,tempfile,pathlib
d=pathlib.Path(__file__).resolve().parent; os.chdir(d); S=pathlib.Path(tempfile.mkdtemp())
PAL={
'claro':dict(fundo='#F4F3EE',linha='#E2DFD6',texto='#101629',mudo='#5C6072',acao='#6F3BD0',ouro='#C9A44C',ourotx='#7A5C14',grao='multiply',graoop='.10',sombra='rgba(16,22,41,.22)'),
'escuro':dict(fundo='#101629',linha='#2E3862',texto='#F4F3EE',mudo='#AEB4CC',acao='#BFA6FA',ouro='#D8B65C',ourotx='#E8CB7A',grao='screen',graoop='.06',sombra='rgba(0,0,0,.55)')}
NY='@font-face{font-family:NY;src:url(file:///System/Library/Fonts/NewYork.ttf)}@font-face{font-family:NY;font-style:italic;src:url(file:///System/Library/Fonts/NewYorkItalic.ttf)}'
SERIF='NY,ui-serif,"New York",Charter,Georgia,serif'
GRAO="url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='400' height='400'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 .5 0 0 0 0 .45 0 0 0 0 .38 0 0 0 1 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>\")"
CRISTAL='''<svg viewBox="0 0 120 160" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true">
<path d="M60 4 L98 38 L108 96 L74 154 L30 146 L10 92 L24 36 Z"/><path d="M60 4 L52 62 L24 36"/><path d="M52 62 L98 38"/><path d="M52 62 L66 104 L108 96"/>
<path d="M66 104 L74 154"/><path d="M52 62 L10 92 L66 104"/><path d="M10 92 L30 146 L66 104"/></svg>'''
CSS=NY+'''*{box-sizing:border-box;margin:0}
body{width:1080px;height:1920px;overflow:hidden;position:relative;background:var(--fundo);color:var(--texto);font-family:"Helvetica Neue",Helvetica,sans-serif}
body::after{content:"";position:absolute;inset:0;background-image:GRAO;mix-blend-mode:var(--grao);opacity:var(--graoop);pointer-events:none}
.mold{position:absolute;inset:56px;border:1.5px solid var(--ouro);opacity:.6}.mold i{position:absolute;inset:9px;border:1px solid var(--linha)}
.cab{position:absolute;left:120px;right:120px;top:262px;display:flex;justify-content:space-between;font-size:20px;letter-spacing:.32em;text-transform:uppercase;color:var(--mudo);padding-bottom:18px;border-bottom:1px solid var(--texto)}
.topo{position:absolute;left:120px;right:120px;top:356px}
.k{font-size:22px;letter-spacing:.3em;text-transform:uppercase;color:var(--ourotx);margin-bottom:16px}
h1{font-family:SERIF;font-weight:400;font-size:84px;line-height:1.03;letter-spacing:-.02em}h1 em{color:var(--acao)}
.cr{position:absolute;right:130px;top:350px;width:120px;color:var(--ouro);opacity:.9}
.foto{position:absolute;background:#FDFCF8;padding:14px 14px 16px;box-shadow:0 2px 3px var(--sombra),0 26px 50px -12px var(--sombra)}
.foto img{display:block;width:100%}
.fita{position:absolute;top:-22px;width:170px;height:44px;background:rgba(216,182,92,.42);box-shadow:0 1px 2px rgba(0,0,0,.08)}
.marca{position:absolute;font-family:SERIF;font-style:italic;font-size:30px;color:var(--ouro)}
.leg{position:absolute;left:120px;right:120px;top:1608px;border-top:1px solid var(--texto);padding-top:22px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:48px}
.leg p{display:grid;grid-template-columns:44px 1fr;font-family:SERIF;font-size:28px;line-height:1.3}
.leg p span{font-style:italic;color:var(--ouro)}.leg small{display:block;font-family:"Helvetica Neue",Helvetica,sans-serif;font-size:18px;letter-spacing:.2em;text-transform:uppercase;color:var(--mudo);margin-top:8px}
'''.replace('SERIF',SERIF).replace('GRAO',GRAO)
CORPO=f'''<div class="mold"><i></i></div>
<div class="cab"><span>Diário de estudos</span><span>Receita Federal</span><span>19 · 12 · 26</span></div>
<div class="topo"><p class="k">Bastidores</p><h1>Onde o estudo<br><em>fica registrado</em></h1></div>
<div class="cr">{CRISTAL}</div>
<div class="foto" style="left:92px;top:640px;width:888px;transform:rotate(-2.2deg)"><span class="fita" style="left:360px;transform:rotate(3deg)"></span><img src="prints/obsidian-fechamento-semana.webp" alt=""></div>
<div class="foto" style="left:150px;top:1150px;width:820px;transform:rotate(1.8deg)"><span class="fita" style="left:60px;transform:rotate(-8deg)"></span><span class="fita" style="right:60px;transform:rotate(7deg)"></span><img src="prints/claude-code-correcao-P3.webp" alt=""></div>
<div class="leg"><p><span>i.</span><span style="font-style:normal;color:inherit">O cofre no Obsidian<small>fechamento da semana</small></span></p><p><span>ii.</span><span style="font-style:normal;color:inherit">A correção no Claude Code<small>lote P3 · 8 de 10</small></span></p></div>'''
def shot(html,png,w,h):
    p=subprocess.Popen(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--user-data-dir='+str(S/'cr'),'--no-first-run','--hide-scrollbars','--force-device-scale-factor=1',f'--window-size={w},{h}','--screenshot='+str(d/png),(d/html).as_uri()],stderr=subprocess.DEVNULL)
    try:p.wait(40)
    except subprocess.TimeoutExpired:p.kill()
for n,c in PAL.items():
    f=f'Story - Bastidores do fechamento ({n})'
    v=';'.join(f'--{k}:{x}' for k,x in c.items())
    (d/(f+'.html')).write_text(f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>{f}</title><style>:root{{{v}}}{CSS}</style><body>{CORPO}</body></html>')
    shot(f+'.html',f+'.png',1080,1920); print(f)
