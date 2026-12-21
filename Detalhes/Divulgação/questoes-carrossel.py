"""Carrossel "Questões no Claude" (feed 4:5, 1080x1350, sete slides): como o cofre vira questão, como respondo
com a marca de confiança, como o Python arquiva o lote e como o erro decide a próxima questão.
Mesmo visual da série Bastidores (paleta, fontes e grão do bastidores.py). Ícones desenhados aqui, em traço.
Uso: python3 questoes-carrossel.py   →  "Questões - <n> <slide> (claro|escuro).png"
Fatos: .agents/skills/_shared/questao-nucleo.md (lastro, marca de confiança, níveis), PY/aula-registrar.py
(o que um registro grava) e PY/espacamento.py (escada 1/2/4/7/15/30/60; ? com acerto não conta para a sequência)."""
import os,subprocess,tempfile,pathlib
d=pathlib.Path(__file__).resolve().parent; os.chdir(d); S=pathlib.Path(tempfile.mkdtemp())
PAL={
'claro':dict(fundo='#F4F3EE',linha='#E2DFD6',texto='#101629',mudo='#5C6072',acao='#6F3BD0',ouro='#C9A44C',ourotx='#7A5C14',grao='multiply',graoop='.10',sombra='rgba(16,22,41,.28)',papel='#FBFAF7'),
'escuro':dict(fundo='#101629',linha='#2E3862',texto='#F4F3EE',mudo='#AEB4CC',acao='#BFA6FA',ouro='#D8B65C',ourotx='#E8CB7A',grao='screen',graoop='.06',sombra='rgba(0,0,0,.6)',papel='#1A2240')}
NY='@font-face{font-family:NY;src:url(file:///System/Library/Fonts/NewYork.ttf)}@font-face{font-family:NY;font-style:italic;src:url(file:///System/Library/Fonts/NewYorkItalic.ttf)}'
SER='NY,Georgia,serif'
GRAO="url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='400' height='400'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 .5 0 0 0 0 .45 0 0 0 0 .38 0 0 0 1 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>\")"
MASC='prints/claude-mascote.png'; IMG,IW,IH='prints/claude-questoes-lote.png',1210,1602
CSS=NY+f'''*{{box-sizing:border-box;margin:0}}
body{{width:1080px;height:1350px;overflow:hidden;position:relative;background:var(--fundo);color:var(--texto);font-family:"Helvetica Neue",Helvetica,sans-serif}}
body::after{{content:"";position:absolute;inset:0;background-image:{GRAO};mix-blend-mode:var(--grao);opacity:var(--graoop);pointer-events:none}}
.k{{position:absolute;left:96px;top:96px;font-size:19px;letter-spacing:.3em;text-transform:uppercase;color:var(--ourotx)}}.k b{{font-weight:400;color:var(--mudo)}}
h1{{position:absolute;left:92px;top:140px;font-family:{SER};font-weight:400;font-size:80px;line-height:1.02;letter-spacing:-.025em}}
h1 em{{display:block;color:var(--acao);margin-left:52px}}
.t{{position:absolute;font-family:{SER};font-weight:400;font-size:92px;line-height:1.0;letter-spacing:-.025em}}.t em{{display:block;color:var(--acao)}}
.art,.fio{{position:absolute;left:0;top:0;width:1080px;height:1350px;overflow:visible}}
.jan{{position:absolute;background:#FBFAF7;border-radius:14px;overflow:hidden;box-shadow:0 0 0 1px rgba(16,22,41,.10),0 30px 50px -10px var(--sombra)}}
.bar{{height:34px;background:#ECEBE6;display:flex;align-items:center;gap:9px;padding:0 16px;border-bottom:1px solid #DEDCD5}}
.bar i{{width:12px;height:12px;border-radius:50%;background:#D5D3CC}}.bar span{{margin-left:auto;margin-right:auto;font-size:15px;color:#7B7E8A;transform:translateX(-30px)}}
.masc{{position:absolute;background:url({MASC}) 0 100%/contain no-repeat;image-rendering:pixelated}}
.mao{{position:absolute;font-family:{SER};font-style:italic;font-size:36px;line-height:1.1;color:var(--acao)}}
.cap{{position:absolute;left:96px;right:96px}}.cap p{{font-family:{SER};font-size:34px;line-height:1.3}}.cap em{{color:var(--acao)}}
.rot{{position:absolute;width:210px;margin-left:-105px;text-align:center;font-size:21px;line-height:1.25;color:var(--mudo)}}.rot b{{display:block;font-weight:500;color:var(--texto);font-size:23px}}
.ass{{position:absolute;left:96px;top:1250px;font-size:17px;letter-spacing:.3em;color:var(--mudo)}}
.pg{{position:absolute;right:96px;top:1250px;font-family:{SER};font-style:italic;font-size:24px;color:var(--mudo)}}
.mono{{font-family:"SF Mono",Menlo,monospace}}
'''
def crop(x0,y0,x1,y1,w,img=(IMG,IW,IH)):
    im,iw,ih=img; s=w/(x1-x0); return (f'<div style="width:{w:.0f}px;height:{(y1-y0)*s:.0f}px;background:url({im}) {-x0*s:.1f}px {-y0*s:.1f}px/{iw*s:.1f}px {ih*s:.1f}px no-repeat"></div>',(y1-y0)*s)
def janela(reg,x,y,w,titulo,img=(IMG,IW,IH)):
    c,h=crop(*reg,w,img); return f'<div class="jan" style="left:{x}px;top:{y}px;width:{w}px"><div class="bar"><i></i><i></i><i></i><span>{titulo}</span></div>{c}</div>',h+34
def topo(tema,t1,t2,n): return f'<p class="k">Bastidores <b>· {tema}</b></p><h1>{t1}<em>{t2}</em></h1><p class="ass">NEXUS · DIÁRIO DE ESTUDOS</p><p class="pg">{n} / 7</p>'
# ícones em traço, 64x64, centrados em (x,y)
def ic(nome,x,y,cor='var(--texto)',esc=1.3):
    P={'notas':'<rect x="14" y="10" width="34" height="44" rx="4"/><path d="M20 4h30a4 4 0 0 1 4 4v40"/><path d="M21 22h20M21 30h20M21 38h12"/>',
       'lupa':'<circle cx="27" cy="27" r="15"/><path d="M38 38l14 14"/><path d="M20 24h14M20 31h9"/>',
       'card':'<rect x="10" y="8" width="44" height="48" rx="5"/><path d="M18 18h28M18 25h20"/><circle cx="21" cy="36" r="3"/><circle cx="21" cy="46" r="3"/><path d="M29 36h16M29 46h12"/>',
       'py':'<path d="M16 6h22l12 12v40H16z"/><path d="M38 6v12h12"/><path d="M24 34l-5 5 5 5M34 34l5 5-5 5"/>',
       'cal':'<rect x="8" y="12" width="48" height="42" rx="5"/><path d="M8 24h48M20 6v12M44 6v12"/><path d="M18 34h8M30 34h8M18 44h8"/>',
       'alvo':'<circle cx="32" cy="32" r="22"/><circle cx="32" cy="32" r="12"/><circle cx="32" cy="32" r="3"/>',
       'barras':'<path d="M10 54h44"/><rect x="14" y="34" width="8" height="20"/><rect x="28" y="22" width="8" height="32"/><rect x="42" y="12" width="8" height="42"/>',
       'cartas':'<rect x="18" y="14" width="30" height="40" rx="4" transform="rotate(10 33 34)"/><rect x="12" y="12" width="30" height="40" rx="4"/><path d="M20 24h14M20 31h10"/>',
       'grifo':'<path d="M8 50h48" stroke-width="7" opacity=".45"/><path d="M8 26h40M8 38h30"/>',
       'agenda':'<rect x="10" y="8" width="44" height="48" rx="5"/><path d="M20 22l4 4 8-8M20 38l4 4 8-8M38 22h8M38 38h8"/>'}[nome]
    s=64*esc; return f'<svg style="position:absolute;left:{x-s/2:.0f}px;top:{y-s/2:.0f}px" width="{s:.0f}" height="{s:.0f}" viewBox="0 0 64 64" fill="none" stroke="{cor}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">{P}</svg>'
def seta(x1,y1,x2,y2,c=0):
    mx,my=(x1+x2)/2,(y1+y2)/2-c
    return f'<path d="M{x1} {y1} Q {mx} {my}, {x2} {y2}" fill="none" stroke="var(--ouro)" stroke-width="2.5"/><circle cx="{x2}" cy="{y2}" r="4.5" fill="var(--ouro)"/>'

def s1():
    # capa: o cartão da questão, B marcada com certeza, E com dúvida, e o fio que leva ao cofre
    a='<svg class="art" viewBox="0 0 1080 1350"><g transform="rotate(-4 600 470)">'
    a+='<rect x="330" y="200" width="560" height="560" rx="22" fill="var(--papel)" stroke="var(--linha)" stroke-width="2"/>'
    for i,w in enumerate((420,360,300)): a+=f'<rect x="384" y="{262+i*34}" width="{w}" height="12" rx="6" fill="var(--mudo)" opacity=".35"/>'
    for i,l in enumerate('ABCDE'):
        y=420+i*62; on=l=='B'
        a+=(f'<circle cx="406" cy="{y}" r="20" fill="{"var(--acao)" if on else "none"}" stroke="{"var(--acao)" if on else "var(--mudo)"}" stroke-width="2.5"/>'
            f'<text x="406" y="{y+8}" text-anchor="middle" font-family="Helvetica Neue" font-size="20" fill="{"var(--fundo)" if on else "var(--mudo)"}">{l}</text>'
            f'<rect x="446" y="{y-6}" width="{(330,380,300,350,280)[i]}" height="12" rx="6" fill="var(--mudo)" opacity=".22"/>')
    a+='<circle cx="406" cy="668" r="30" fill="none" stroke="var(--ouro)" stroke-width="3" stroke-dasharray="6 7"/></g>'
    a+='<path d="M880 760 C 960 860, 900 960, 760 990" fill="none" stroke="var(--ouro)" stroke-width="2.5"/></svg>'
    return (a+'<p class="k">Bastidores <b>· questões no Claude</b></p>'
        +'<p class="mao" style="left:120px;top:300px;font-size:78px;color:var(--ouro)">!</p><p class="mao" style="left:110px;top:400px;width:210px">tenho certeza.</p>'
        +'<p class="mao" style="left:120px;top:560px;font-size:78px;color:var(--ouro)">?</p><p class="mao" style="left:110px;top:660px;width:210px">chutei.</p>'
        +'<div class="masc" style="left:780px;top:126px;width:120px;height:80px"></div>'
        +ic('notas',700,990,'var(--ourotx)',1.1)
        +'<h1 class="t" style="left:92px;top:1040px">Eu respondo.<em>O cofre lembra.</em></h1>')
def s2():
    # RAG: notas → trecho → Claude → questão, e o print do item que saiu
    xs=(170,410,650,890); y=430
    o=topo('questões no Claude','A questão nasce','das minhas notas.',3)+'<svg class="fio" viewBox="0 0 1080 1350">'
    for a,b in zip(xs,xs[1:]): o+=seta(a+62,y,b-62,y,18)
    o+='</svg>'+ic('notas',xs[0],y)+ic('lupa',xs[1],y)+f'<div class="masc" style="left:{xs[2]-48}px;top:{y-34}px;width:96px;height:64px"></div>'+ic('card',xs[3],y,'var(--acao)')
    for x,t,sub in zip(xs,('minhas notas','o trecho certo','o Claude','a questão'),('o cofre inteiro','e a lei por trás','escreve no estilo FGV','com lastro')):
        o+=f'<p class="rot" style="left:{x}px;top:{y+58}px"><b>{t}</b>{sub}</p>'
    j,h=janela((20,668,1190,1036),96,600,888,'Claude Code')
    o+=j+f'<p class="mao" style="left:560px;top:{600+h+18:.0f}px;width:440px">e se a nota não sustenta, a questão não sai.</p>'
    return o+f'<div class="cap" style="top:1060px"><p>Cada alternativa aponta para uma linha da nota e do artigo. <em>Questão que não se ancora no cofre não chega até mim.</em></p></div>'
def s3():
    # a marca de confiança e o que cada combinação significa
    o=topo('questões no Claude','Respondo com','a certeza junto.',4)
    c,h=crop(1040,1532,1198,1592,300)
    o+=f'<div style="position:absolute;left:96px;top:380px;border-radius:26px;overflow:hidden;box-shadow:0 20px 40px -12px var(--sombra)">{c}</div>'
    o+='<p class="mao" style="left:430px;top:382px;width:560px">o ? no 3: entre duas, fiquei com a E.</p>'
    cel=[('!','acertei','sei mesmo.','sobe um degrau',0),('!','errei','ilusão de saber.','o erro mais caro',1),
         ('?','acertei','acerto frágil.','volta em outro ângulo',0),('?','errei','não sabia.','volta amanhã',0)]
    for i,(m,r,t,sub,dest) in enumerate(cel):
        x=96+(i%2)*450; y=560+(i//2)*250
        bd='3px solid var(--ouro)' if dest else '1.5px solid var(--linha)'
        o+=(f'<div style="position:absolute;left:{x}px;top:{y}px;width:430px;height:226px;border:{bd};border-radius:18px;padding:26px 30px;background:var(--papel)">'
            f'<p style="font-size:19px;letter-spacing:.2em;text-transform:uppercase;color:var(--mudo)"><span style="font-family:{SER};font-size:40px;letter-spacing:0;color:var(--ouro);margin-right:14px;vertical-align:-6px">{m}</span>{r}</p>'
            f'<p style="font-family:{SER};font-size:44px;margin-top:22px;{"color:var(--acao);" if dest else ""}">{t}</p><p style="font-size:22px;color:var(--mudo);margin-top:10px">{sub}</p></div>')
    return o+f'<div class="cap" style="top:1090px"><p>Sem marca, vale como resposta comum. <em>A certeza errada é a que eu levaria para a prova, por isso é a que mais volta.</em></p></div>'
def s4():
    # Python: um comando registra o lote em vários lugares
    o=topo('questões no Claude','Um comando.','Tudo arquivado.',6)
    j,h=janela((20,1262,1196,1462),96,360,888,'Claude Code'); o+=j
    py=420+h; o+=(f'<div style="position:absolute;left:50%;top:{py:.0f}px;transform:translateX(-50%);display:flex;align-items:center;gap:16px;padding:14px 28px;border:2px solid var(--ouro);border-radius:40px;background:var(--papel)">'
        f'<span class="mono" style="font-size:24px;color:var(--ourotx)">python3</span><span class="mono" style="font-size:24px">aula-registrar.py</span></div>')
    xs=(150,345,540,735,930); y=py+250
    dest=(('cal','log do dia','acertos e tempo'),('alvo','caderno de erros','o erro explicado'),('barras','diário','números da semana'),('cartas','baralho','flashcards de erro'),('grifo','a nota','grifo no trecho'))
    o+='<svg class="fio" viewBox="0 0 1080 1350">'+''.join(seta(540,py+60,x,y-50,-20 if x!=540 else 0) for x in xs)+'</svg>'
    for x,(i,t,sub) in zip(xs,dest): o+=ic(i,x,y,esc=1.0)+f'<p class="rot" style="left:{x}px;top:{y+44}px;width:190px;margin-left:-95px"><b>{t}</b>{sub}</p>'
    o+=f'<p class="mao" style="left:620px;top:{py-62:.0f}px;width:400px;font-size:32px">sete arquivos, zero digitação.</p>'
    return o+f'<div class="cap" style="top:1080px"><p>O Python faz a parte chata: contar, datar e arquivar. <em>O Claude fica com a parte de pensar.</em></p></div>'
def s5():
    # a escada de revisão e o erro que derruba para o primeiro degrau
    o=topo('questões no Claude','Errei? Volta.','Por outro ângulo.',7)+'<svg class="art" viewBox="0 0 1080 1350">'
    x0,base,w,hh=150,960,112,62
    for i,dd in enumerate((1,2,4,7,15,30,60)):
        x=x0+i*w; top=base-(i+1)*hh
        o+=f'<path d="M{x} {top} h{w} v{(i+1)*hh}" fill="none" stroke="var(--texto)" stroke-width="2.5"/><path d="M{x} {top} v{(i+1)*hh}" stroke="var(--texto)" stroke-width="2.5"/>'
        o+=f'<text x="{x+w/2}" y="{top+40}" text-anchor="middle" font-family="NY,Georgia,serif" font-size="28" fill="var(--mudo)">{dd}d</text>'
    o+=f'<path d="M{x0} {base} h{7*w}" stroke="var(--texto)" stroke-width="2.5"/>'
    sx=x0+3*w+w/2; sy=base-4*hh
    o+=f'<path d="M{sx-20} {sy-6} C {sx-120} {sy-130}, {x0+60} {base-200}, {x0+w/2} {base-hh-14}" fill="none" stroke="var(--ouro)" stroke-width="3" stroke-dasharray="9 8"/><circle cx="{x0+w/2}" cy="{base-hh-14}" r="6" fill="var(--ouro)"/>'
    o+=f'<path d="M{x0+6*w+w/2} {base-7*hh-20} l0 -40" stroke="var(--ouro)" stroke-width="2.5"/></svg>'
    o+=f'<div class="masc" style="left:{sx-40:.0f}px;top:{sy-56:.0f}px;width:80px;height:54px"></div>'
    o+=f'<p class="mao" style="left:100px;top:{base-hh-250}px;width:330px">errei no 7º dia: volto ao primeiro degrau.</p>'
    o+=f'<p class="mao" style="left:740px;top:{base-7*hh-170}px;width:290px;font-size:30px">dominado: dois dias certos, ângulos diferentes.</p>'
    o+=f'<p style="position:absolute;left:96px;top:{base+30}px;font-size:22px;color:var(--mudo)">dias até a próxima vez · acerto com ? não sobe degrau</p>'
    return o+f'<div class="cap" style="top:1060px"><p>A próxima questão mira o que errei, com outra redação. <em>Amanhã cedo ela já está no Revisar hoje.</em></p></div>'
RODADA=('prints/claude-rodadas-R4.webp',2000,458); CORR=('prints/claude-correcao-R3.webp',2000,411)
def s_rodada():
    # o roteiro da sessão que o Claude monta antes da primeira questão
    o=topo('questões no Claude','Antes da questão,','a sessão tem roteiro.',2)
    reg=(20,20,1000,430); X,Y,W=96,420,640
    j,h=janela(reg,X,Y,W,'Claude Code',RODADA); s=W/(reg[2]-reg[0])
    yy=lambda py:Y+34+(py-reg[1])*s
    o+=j+'<svg class="fio" viewBox="0 0 1080 1350">'
    notas=((208,'o que errei ontem.'),(266,'o que está vencendo.'),(384,'a ficha do dia.'))
    for py,_ in notas: o+=f'<path d="M{X+W+28} {yy(py):.0f} L {X+W-6} {yy(py):.0f}" stroke="var(--ouro)" stroke-width="2.5"/><circle cx="{X+W-10}" cy="{yy(py):.0f}" r="5" fill="var(--ouro)"/>'
    o+='</svg>'
    for py,t in notas: o+=f'<p class="mao" style="left:{X+W+34}px;top:{yy(py)-20:.0f}px;width:240px;font-size:30px">{t}</p>'
    return o+f'<div class="cap" style="top:{Y+h+90:.0f}px"><p>Primeiro a revisão do que errei ontem, depois a fila do que está vencendo, uma rodada curta por vez. <em>No fim, a ficha do dia sai atualizada.</em></p></div>'
def s_correcao():
    # a correção lembra do histórico: ontem errei, hoje acertei; chute certo volta. Marcas numeradas, notas embaixo
    o=topo('questões no Claude','A correção vem','com memória.',5)
    reg=(40,10,1990,395); X,Y,W=60,420,960
    j,h=janela(reg,X,Y,W,'Claude Code',CORR); s=W/(reg[2]-reg[0])
    P=lambda px,py:(X+(px-reg[0])*s, Y+34+(py-reg[1])*s)
    o+=j+'<svg class="fio" viewBox="0 0 1080 1350">'
    def grifo(x0,x1,y): (a,b),(c,_)=P(x0,y),P(x1,y); return f'<path d="M{a:.0f} {b:.0f} Q {(a+c)/2:.0f} {b+5:.0f}, {c:.0f} {b-1:.0f}" fill="none" stroke="var(--ouro)" stroke-width="3"/>'
    def marca(px,py,n): x,y=P(px,py); return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="15" fill="var(--ouro)"/><text x="{x:.0f}" y="{y+6:.0f}" text-anchor="middle" font-family="NY,Georgia,serif" font-size="18" fill="var(--fundo)">{n}</text>'
    o+=grifo(128,515,176)+marca(560,158,1)+grifo(718,1505,378)+marca(1550,360,2)+'</svg>'
    yb=Y+h+60
    for i,(n,t) in enumerate(((1,'ontem errei este ponto. hoje ele voltou, e acertei.'),(2,'acertei no chute: não conta. volta em outro ângulo.'))):
        y=yb+i*96
        o+=(f'<svg style="position:absolute;left:96px;top:{y+6}px" width="34" height="34"><circle cx="17" cy="17" r="16" fill="var(--ouro)"/><text x="17" y="24" text-anchor="middle" font-family="NY,Georgia,serif" font-size="19" fill="var(--fundo)">{n}</text></svg>'
            f'<p class="mao" style="left:150px;top:{y}px;width:840px">{t}</p>')
    return o+f'<div class="cap" style="top:1060px"><p>O Claude corrige olhando o meu histórico, não só o gabarito. <em>O chute certo volta até virar certeza.</em></p></div>'
SL={'1 Capa':s1,'2 Roteiro':s_rodada,'3 Das notas':s2,'4 A certeza':s3,'5 A correção':s_correcao,'6 Um comando':s4,'7 Volta':s5}
def shot(html,png):
    p=subprocess.Popen(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--user-data-dir='+str(S/'cr'),'--no-first-run','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1080,1350','--screenshot='+str(d/png),(d/html).as_uri()],stderr=subprocess.DEVNULL)
    try:p.wait(40)
    except subprocess.TimeoutExpired:p.kill()
for nome,fn in SL.items():
    corpo=fn()
    for n,c in PAL.items():
        f=f'Questões - {nome} ({n})'; v=';'.join(f'--{k}:{x}' for k,x in c.items())
        (d/(f+'.html')).write_text(f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>{f}</title><style>:root{{{v}}}{CSS}</style><body>{corpo}</body></html>')
        shot(f+'.html',f+'.png'); print(f)
