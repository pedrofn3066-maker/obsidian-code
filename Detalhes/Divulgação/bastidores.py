"""Série "Bastidores": prints reais da tela (Obsidian e Claude) como peça central, num layout limpo e assimétrico.
Sem moldura: papel com grão leve, título alinhado à esquerda com a 2ª linha recuada em itálico, a tela num notebook
ou numa janela que vaza a borda, lupa ou marca em traço de ouro sobre o detalhe. Humor no título, sem perder a elegância.
Uso: python3 bastidores.py [peça ...]   (sem argumento, gera todas; peças em PECAS, prints em prints/)
Cada peça gera o story (Story - <peça>), a versão 4:5 para o 2º slide do carrossel (Feed 2 - <peça>) e a capa do feed (Capa - <peça>, 1080x1350, em CAPAS), a 1ª foto do post.
Precisa do Chrome. Paleta da marca em PAL (mesma do gerar-story.py)."""
import os,sys,subprocess,tempfile,pathlib
d=pathlib.Path(__file__).resolve().parent; os.chdir(d); S=pathlib.Path(tempfile.mkdtemp())
PAL={
'claro':dict(fundo='#F4F3EE',linha='#E2DFD6',texto='#101629',mudo='#5C6072',acao='#6F3BD0',ouro='#C9A44C',ourotx='#7A5C14',grao='multiply',graoop='.10',sombra='rgba(16,22,41,.28)'),
'escuro':dict(fundo='#101629',linha='#2E3862',texto='#F4F3EE',mudo='#AEB4CC',acao='#BFA6FA',ouro='#D8B65C',ourotx='#E8CB7A',grao='screen',graoop='.06',sombra='rgba(0,0,0,.6)')}
NY='@font-face{font-family:NY;src:url(file:///System/Library/Fonts/NewYork.ttf)}@font-face{font-family:NY;font-style:italic;src:url(file:///System/Library/Fonts/NewYorkItalic.ttf)}'
SERIF='NY,ui-serif,"New York",Charter,Georgia,serif'
GRAO="url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='400' height='400'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 .5 0 0 0 0 .45 0 0 0 0 .38 0 0 0 1 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>\")"
MASCOTE='prints/claude-mascote.png'   # recortado do print da nova sessão do Claude (fundo transparente, 150x100)
CSS=NY+f'''*{{box-sizing:border-box;margin:0}}
body{{width:1080px;height:1920px;overflow:hidden;position:relative;background:var(--fundo);color:var(--texto);font-family:"Helvetica Neue",Helvetica,sans-serif}}
body::after{{content:"";position:absolute;inset:0;background-image:{GRAO};mix-blend-mode:var(--grao);opacity:var(--graoop);pointer-events:none}}
.k{{position:absolute;left:96px;top:268px;font-size:21px;letter-spacing:.3em;text-transform:uppercase;color:var(--ourotx)}}.k b{{font-weight:400;color:var(--mudo)}}
h1{{position:absolute;left:92px;top:318px;font-family:{SERIF};font-weight:400;font-size:100px;line-height:1.0;letter-spacing:-.025em}}
h1 em{{display:block;color:var(--acao);margin-left:64px}}
.note{{position:absolute;filter:drop-shadow(0 30px 40px var(--sombra))}}
.scr{{background:#16181D;border-radius:26px 26px 6px 6px;padding:22px;position:relative;box-shadow:inset 0 0 0 2px #3A3F4B}}
.scr::before{{content:"";position:absolute;top:8px;left:50%;width:8px;height:8px;margin-left:-4px;border-radius:50%;background:#2A2D35}}
.scr div{{border-radius:4px}}
.base{{height:26px;margin:0 -40px;background:linear-gradient(#D9D9DE,#A9AAB2);border-radius:0 0 22px 22px;position:relative}}
.base::after{{content:"";position:absolute;left:50%;top:0;width:160px;height:9px;margin-left:-80px;background:#9A9BA3;border-radius:0 0 10px 10px}}
.jan{{position:absolute;background:#FBFAF7;border-radius:14px;overflow:hidden;box-shadow:0 0 0 1px rgba(16,22,41,.10),0 30px 50px -10px var(--sombra)}}
.bar{{height:34px;background:#ECEBE6;display:flex;align-items:center;gap:9px;padding:0 16px;border-bottom:1px solid #DEDCD5}}
.bar i{{width:12px;height:12px;border-radius:50%;background:#D5D3CC}}.bar span{{margin-left:auto;margin-right:auto;font-size:15px;color:#7B7E8A;transform:translateX(-30px)}}
.masc{{position:absolute;background:url({MASCOTE}) 0 100%/contain no-repeat;image-rendering:pixelated}}
.lupa{{position:absolute;border-radius:50%;box-shadow:0 0 0 10px #FBFAF6,0 0 0 12px var(--ouro),0 30px 50px var(--sombra)}}
.fio{{position:absolute;inset:0;pointer-events:none}}
.cap{{position:absolute}}.cap p{{font-family:{SERIF};font-size:36px;line-height:1.28}}.cap p em{{color:var(--acao)}}
.cap small{{display:block;margin-top:22px;font-size:19px;letter-spacing:.22em;text-transform:uppercase;color:var(--mudo);line-height:1.6}}
.mao{{position:absolute;font-family:{SERIF};font-style:italic;font-size:46px;color:var(--acao)}}
.ass{{position:absolute;left:96px;top:1652px;font-size:19px;letter-spacing:.3em;text-transform:uppercase;color:var(--mudo)}}
'''
def recorte(img,iw,ih,x0,y0,x1,y1,w):
    """Estilo de um div que mostra a região (x0,y0)-(x1,y1) do print com largura w. Devolve (estilo, escala, altura)."""
    s=w/(x1-x0); h=round((y1-y0)*s)
    return f'width:{w}px;height:{h}px;background:url({img}) {-x0*s:.0f}px {-y0*s:.0f}px/{iw*s:.0f}px {ih*s:.0f}px no-repeat',s,h
def janela(img,iw,ih,reg,x,y,w,titulo=''):
    st,s,h=recorte(img,iw,ih,*reg,w)
    return f'<div class="jan" style="left:{x}px;top:{y}px;width:{w}px"><div class="bar"><i></i><i></i><i></i><span>{titulo}</span></div><div style="{st}"></div></div>',s,h
def lupa(img,iw,cx,cy,z,D,x,y):
    return f'<div class="lupa" aria-hidden="true" style="left:{x}px;top:{y}px;width:{D}px;height:{D}px;background:#FBFAF6 url({img}) {-(cx*z-D/2):.0f}px {-(cy*z-D/2):.0f}px/{iw*z:.0f}px auto no-repeat"></div>'
def fio(x1,y1,x2,y2,curva=(60,-70,-60,40),alvo=True):
    a,b,c,e=curva
    return (f'<svg class="fio" viewBox="0 0 1080 1920" aria-hidden="true"><path d="M{x1:.0f} {y1:.0f} C {x1+a:.0f} {y1+b:.0f}, {x2+c:.0f} {y2+e:.0f}, {x2:.0f} {y2:.0f}" fill="none" stroke="var(--ouro)" stroke-width="2.5"/>'
        +(f'<circle cx="{x2:.0f}" cy="{y2:.0f}" r="9" fill="none" stroke="var(--ouro)" stroke-width="2.5"/>' if alvo else '')+'</svg>')
ASS='<p class="ass">nexus · diário de estudos</p>'
def mahalanobis():
    tela='prints/obsidian-claudian-mahalanobis.webp'; NX,NY_,NW=84,610,1100; SW=NW-44; SH=round(SW*1080/1920)
    LX,LY,LZ,LD=968,850,1.15,400; fx,fy=NX+22+LX*SW/1920,NY_+22+LY*SH/1080; lx,ly=52+LD/2+LD/2*.62,1150+LD/2-LD/2*.78
    return (f'<p class="k">Bastidores <b>· Fluência de Dados</b></p><h1>Errei Mahalanobis.<em>Ganhei um desenho.</em></h1>'
        f'<div class="masc" aria-hidden="true" style="left:880px;top:{NY_-96}px;width:150px;height:106px"></div>'
        f'<div class="note" style="left:{NX}px;top:{NY_}px;width:{NW}px"><div class="scr"><div style="width:{SW}px;height:{SH}px;background:url({tela}) 0 0/100% 100%"></div></div><div class="base"></div></div>'
        +fio(lx,ly,fx-8,fy+6)+lupa(tela,1920,LX,LY,LZ,LD,52,1150)
        +'<div class="cap" style="left:520px;right:84px;top:1360px"><p>Pedi uma figura ao Claude. Ela entrou <em>direto na nota</em>, dentro do callout de Outliers.</p><small>Obsidian à esquerda<br>Claude Code à direita</small></div>'+ASS)
def grifos():
    img='prints/obsidian-nota-credito-tributario.webp'; reg=(260,100,1740,1100)
    jan,s,h=janela(img,2000,1250,reg,-40,600,940,'P2 - Direito Tributário')
    gx,gy=1035,486; tx,ty=-40+(gx-reg[0])*s, 600+34+(gy-reg[1])*s
    D=360; lx,ly=640,1140
    return (f'<p class="k">Bastidores <b>· Direito Tributário</b></p><h1>148 mil palavras.<em>Um grifo por vez.</em></h1>'
        +jan+fio(lx+40,ly+60,tx,ty+14,(-10,-60,40,40))+lupa(img,2000,gx,gy,1.55,D,lx,ly)
        +'<div class="cap" style="left:96px;width:500px;top:1330px"><p>Os grifos marcam o que a banca costuma trocar: <em>o prazo, a condição, a exceção.</em></p><small>Uma nota por matéria<br>no Obsidian</small></div>'+ASS)
def erro():
    img='prints/obsidian-erro-simples-icms.png'; reg=(0,0,1456,760)
    jan,s,h=janela(img,1456,1524,reg,200,620,960,'ERRO · Legislação Tributária')
    x0,x1,yy=200+24*s,200+400*s,620+34+498*s
    return (f'<p class="k">Bastidores <b>· caderno de erros</b></p><h1>Marquei C.<em>Era B.</em></h1>'
        +jan+f'<svg class="fio" viewBox="0 0 1080 1920" aria-hidden="true"><ellipse cx="{(x0+x1)/2:.0f}" cy="{yy:.0f}" rx="{(x1-x0)/2+26:.0f}" ry="34" fill="none" stroke="var(--ouro)" stroke-width="3" transform="rotate(-2 {(x0+x1)/2:.0f} {yy:.0f})"/>'
        f'<path d="M150 1236 C 120 1150, 150 1060, {x0-10:.0f} {yy+30:.0f}" fill="none" stroke="var(--ouro)" stroke-width="2.5"/><path d="M{x0-30:.0f} {yy+22:.0f} L {x0-10:.0f} {yy+30:.0f} L {x0-22:.0f} {yy+50:.0f}" fill="none" stroke="var(--ouro)" stroke-width="2.5"/></svg>'
        '<p class="mao" style="left:96px;top:1250px">foi aqui.</p>'
        '<div class="cap" style="left:470px;right:84px;top:1330px"><p>Cada erro vira uma entrada: <em>a resposta, um quadro e a pegadinha da banca.</em></p><small>Caderno de erros<br>no Obsidian</small></div>'+ASS)
def revisao():
    img='prints/claude-nova-sessao-revisao.webp'
    jan,s,h=janela(img,2000,1575,(40,1150,1120,1520),96,840,900,'Claude Code · nexus')
    return (f'<p class="k">Bastidores <b>· /revisao</b></p><h1>Toda manhã<em>começa assim.</em></h1>'
        f'<div class="masc" aria-hidden="true" style="left:760px;top:694px;width:220px;height:146px"></div>'+jan
        +'<div class="cap" style="left:96px;width:720px;top:1290px"><p>Primeiro, o que errei ontem. Depois, rodadas mistas <em>só no que ainda não fixei.</em></p><small>Claude Code<br>dentro do cofre do Obsidian</small></div>'+ASS)
FEED_S=.85; FEED_T=(40,round(84-268*FEED_S))   # do topo do kicker (268) até a assinatura cabe em 1350
PECAS={'Errei Mahalanobis':mahalanobis,'148 mil palavras':grifos,'Marquei C, era B':erro,'Toda manhã':revisao}
def shot(html,png,w,h):
    p=subprocess.Popen(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--user-data-dir='+str(S/'cr'),'--no-first-run','--hide-scrollbars','--force-device-scale-factor=1',f'--window-size={w},{h}','--screenshot='+str(d/png),(d/html).as_uri()],stderr=subprocess.DEVNULL)
    try:p.wait(40)
    except subprocess.TimeoutExpired:p.kill()
# ---- Capas do feed (1080x1350): uma imagem só, quase sem texto; o story da peça vem como 2º slide ----
import math,random
CAPA_CSS=NY+f"""*{{box-sizing:border-box;margin:0}}
body{{width:1080px;height:1350px;overflow:hidden;position:relative;background:var(--fundo);color:var(--texto);font-family:"Helvetica Neue",Helvetica,sans-serif}}
body::after{{content:"";position:absolute;inset:0;background-image:{GRAO};mix-blend-mode:var(--grao);opacity:var(--graoop);pointer-events:none}}
.art{{position:absolute;inset:0}}
.t{{position:absolute;font-family:{SERIF};font-weight:400;font-size:92px;line-height:1.0;letter-spacing:-.025em}}
.t em{{display:block;color:var(--acao)}}
.kk{{position:absolute;font-size:19px;letter-spacing:.3em;text-transform:uppercase;color:var(--ourotx)}}
.kk b{{font-weight:400;color:var(--mudo)}}
.masc{{position:absolute;background:url({MASCOTE}) 0 100%/contain no-repeat;image-rendering:pixelated}}
.mono{{position:absolute;font-family:"SF Mono",Menlo,monospace;color:var(--texto)}}
"""
def kk(x,y,tema): return f'<p class="kk" style="left:{x}px;top:{y}px">Bastidores <b>· {tema}</b></p>'
def capa_mahalanobis():
    r=random.Random(7); pts=[]
    cx,cy,a,b,ang=640,560,330,120,math.radians(-28)
    for _ in range(90):
        u,v=r.gauss(0,.42),r.gauss(0,.42)
        x,y=u*a,v*b; pts.append((cx+x*math.cos(ang)-y*math.sin(ang), cy+x*math.sin(ang)+y*math.cos(ang)))
    dots=''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="var(--mudo)" opacity=".55"/>' for x,y in pts)
    ox,oy=500,300
    svg=(f'<svg class="art" viewBox="0 0 1080 1350"><ellipse cx="{cx}" cy="{cy}" rx="{a*1.1:.0f}" ry="{b*1.25:.0f}" transform="rotate(-28 {cx} {cy})" fill="none" stroke="var(--ouro)" stroke-width="2" stroke-dasharray="2 12" stroke-linecap="round"/>'
        f'{dots}<line x1="{cx}" y1="{cy}" x2="{ox}" y2="{oy}" stroke="var(--ouro)" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="9" fill="var(--texto)"/>'
        f'<circle cx="{ox}" cy="{oy}" r="16" fill="var(--acao)"/><circle cx="{ox}" cy="{oy}" r="30" fill="none" stroke="var(--acao)" stroke-width="2" opacity=".5"/></svg>')
    return (svg+f'<div class="masc" style="left:{ox-190}px;top:{oy-62}px;width:120px;height:80px;transform:scaleX(-1)"></div>'
        +kk(96,96,'Fluência de Dados')+'<h1 class="t" style="left:92px;top:1010px">Errei<em>Mahalanobis.</em></h1>')
def capa_grifos():
    r=random.Random(3); ls=''; y=200
    while y<1000:
        x=420; 
        while x<1080:
            w=r.randint(40,190); ls+=f'<rect x="{x}" y="{y}" width="{w}" height="12" rx="6" fill="var(--linha)"/>'; x+=w+22
        y+=46
    hy=200+46*8
    ls+=f'<rect x="560" y="{hy-14}" width="330" height="40" rx="4" fill="var(--ouro)" opacity=".45" transform="rotate(-1.2 725 {hy})"/><rect x="590" y="{hy}" width="270" height="12" rx="6" fill="var(--texto)"/>'
    return (f'<svg class="art" viewBox="0 0 1080 1350">{ls}</svg>'+kk(96,96,'Direito Tributário')
        +'<h1 class="t" style="left:92px;top:1030px;font-size:104px">148 mil<em>palavras.</em></h1>')
def capa_erro():
    return (kk(96,96,'caderno de erros')
        +f'<p style="position:absolute;left:40px;top:150px;font-family:NY,Georgia,serif;font-size:760px;line-height:1;color:transparent;-webkit-text-stroke:2px var(--mudo);opacity:.7">C</p>'
        +'<svg class="art" viewBox="0 0 1080 1350"><path d="M60 740 C 260 700, 420 640, 600 560" fill="none" stroke="var(--ouro)" stroke-width="3" stroke-linecap="round"/></svg>'
        +f'<p style="position:absolute;left:520px;top:360px;font-family:NY,Georgia,serif;font-style:italic;font-size:760px;line-height:1;color:var(--acao)">B</p>'
        +'<h1 class="t" style="left:92px;top:1080px;font-size:64px;line-height:1.1">Marquei C.<em>Era B.</em></h1>')
def capa_revisao():
    cx,cy=760,1010; arcs=''.join(f'<path d="M{cx-R} {cy} A {R} {R} 0 0 1 {cx+R} {cy}" fill="none" stroke="var(--ouro)" stroke-width="2" opacity="{1-k*.15:.2f}"/>' for k,R in enumerate(range(90,600,85)))
    return (f'<svg class="art" viewBox="0 0 1080 1350">{arcs}<line x1="0" y1="{cy}" x2="1080" y2="{cy}" stroke="var(--linha)" stroke-width="2"/></svg>'
        +f'<div class="masc" style="left:{cx-75}px;top:{cy-100}px;width:150px;height:100px"></div>'
        +kk(96,96,'/revisao')+'<h1 class="t" style="left:92px;top:200px">Toda<em>manhã.</em></h1>'
        +f'<p class="mono" style="left:96px;top:{cy+80}px;font-size:40px">/revisao<span style="display:inline-block;width:22px;height:42px;background:var(--acao);vertical-align:-6px;margin-left:8px"></span></p>')
CAPAS={'Errei Mahalanobis':capa_mahalanobis,'148 mil palavras':capa_grifos,'Marquei C, era B':capa_erro,'Toda manhã':capa_revisao}
for nome,fn in PECAS.items():
    if sys.argv[1:] and nome not in sys.argv[1:]: continue
    corpo=fn()
    for n,c in PAL.items():
        f=f'Story - {nome} ({n})'; v=';'.join(f'--{k}:{x}' for k,x in c.items())
        (d/(f+'.html')).write_text(f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>{f}</title><style>:root{{{v}}}{CSS}</style><body>{corpo}</body></html>')
        shot(f+'.html',f+'.png',1080,1920); print(f)
        # 4:5 para o 2º slide do carrossel: o mesmo story reduzido (FEED_S) e subido para caber em 1350
        f=f'Feed 2 - {nome} ({n})'; tx,ty=FEED_T
        (d/(f+'.html')).write_text(f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>{f}</title><style>:root{{{v}}}{CSS}body{{height:1350px}}</style><body><div style="position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:0 0;transform:translate({tx}px,{ty}px) scale({FEED_S})">{corpo}</div></body></html>')
        shot(f+'.html',f+'.png',1080,1350); print(f)
    corpo=CAPAS[nome]()
    for n,c in PAL.items():
        f=f'Capa - {nome} ({n})'; v=';'.join(f'--{k}:{x}' for k,x in c.items())
        (d/(f+'.html')).write_text(f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>{f}</title><style>:root{{{v}}}{CAPA_CSS}</style><body>{corpo}</body></html>')
        shot(f+'.html',f+'.png',1080,1350); print(f)
