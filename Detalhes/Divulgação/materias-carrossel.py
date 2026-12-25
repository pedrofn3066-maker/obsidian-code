"""Carrosséis de feed (4:5, 1080x1350) sobre como a matéria entra e vive no cofre:
  Subsolo  — a nota em camadas: resumo em cima, callouts recolhidos embaixo
  PDF      — a absorção: o PDF é lido em blocos, comparado com a nota e só entra depois de aprovado
  Janeiro  — a lei mudou de mês: a redação antiga fica guardada ao lado da nova
  Destravar — erro repetido: parar as questões, entender por outro caminho e só então provar
  Cores    — o que cada grifo e cada callout quer dizer, e como esse sistema vem mudando
  Celular  — a mesma sessão do Mac continuada pelo celular, em rodadas curtas
Uso: python3 materias-carrossel.py [Subsolo|PDF|Janeiro|Destravar|Cores|Celular]  →  "<série> - <n> <slide> (claro|escuro).png"
Paleta, fontes, grão e janela vêm do questoes-carrossel.py (tudo menos os slides e o laço final).
Fatos: .agents/skills/absorver-pdf/SKILL.md; MATERIAS/P2 - Direito Tributário (LC 123, art. 16; Res. CGSN 140, art. 15);
cores dos grifos em .obsidian/snippets/grifos.css;
Destravar: .agents/skills/_shared/destravar.md e MATERIAS/P2 - Legislação Aduaneira (IN RFB 1.984/2020, arts. 16, 17 e 19);
Cores: P1 - Direito Administrativo (Lei 14.133/2021, arts. 147 a 150), grifos.css, foco-energia.css (cor por callout),
_shared/grifos-literal.md (8% a 20%) e as datas dos commits 0cd95fe, 577ba40, 1f6c189 e 6ffe3ce.
Celular: print de 25/12/2026 (prints/celular-revisao.jpg); a sessão roda no Mac e o celular entra pelo Remote Control."""
import sys,pathlib
_d=pathlib.Path(__file__).resolve().parent
_b=(_d/'questoes-carrossel.py').read_text()
exec(_b.split('\nSL=')[0]+'\ndef shot('+_b.split('\ndef shot(')[1].split('\nfor nome,fn')[0])
FEC=('prints/obsidian-nota-fechada.png',1034,1258); LIT=('prints/obsidian-nota-texto-literal.png',1028,1390); RED=('prints/obsidian-nota-redacao-tabela.png',1010,1480)
CSS+=f'''.fig{{position:absolute;background-size:contain;background-repeat:no-repeat;background-position:center}}
.cx{{position:absolute;background:var(--papel);border:1.5px solid var(--linha);border-radius:18px}}
.sr{{font-family:{SER}}}.mini{{font-size:19px;letter-spacing:.2em;text-transform:uppercase;color:var(--mudo)}}
.gr{{padding:3px 10px 1px;border-radius:4px 4px 0 0;color:#101629}}'''
def topo(tema,t1,t2,n,N): return f'<p class="k">Bastidores <b>· {tema}</b></p><h1>{t1}<em>{t2}</em></h1><p class="ass">NEXUS · DIÁRIO DE ESTUDOS</p><p class="pg">{n} / {N}</p>'
def capa(tema,t1,t2,y=1030): return f'<p class="k">Bastidores <b>· {tema}</b></p><h1 class="t" style="left:92px;top:{y}px">{t1}<em>{t2}</em></h1>'
def fig(nome,x,y,w,rot=0): return f'<div class="fig" style="left:{x}px;top:{y}px;width:{w}px;height:{w*500/420:.0f}px;background-image:url(\'marca/figurinhas/{nome}.png\');transform:rotate({rot}deg)"></div>'
def svg(x): return f'<svg class="art" viewBox="0 0 1080 1350">{x}</svg>'
def num(x,y,n,r=17): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="var(--ouro)"/><text x="{x}" y="{y+(7 if r>14 else 5)}" text-anchor="middle" font-family="NY,Georgia,serif" font-size="{20 if r>14 else 16}" fill="var(--fundo)">{n}</text>'
def cap(y,t,fs=34): return f'<div class="cap" style="top:{y}px"><p style="font-size:{fs}px">{t}</p></div>'
def mao(x,y,w,t,fs=34): return f'<p class="mao" style="left:{x}px;top:{y}px;width:{w}px;font-size:{fs}px">{t}</p>'
def barras(x,y,ws,h=11,g=28,op=.25,cor='var(--mudo)'): return ''.join(f'<rect x="{x}" y="{y+i*g}" width="{w}" height="{h}" rx="{h/2}" fill="{cor}" opacity="{op}"/>' for i,w in enumerate(ws))

# ---------------------------------------------------------------- Subsolo
QT,WR,IN,TP='#8A8374','#E5683A','#6E8FB5','#2E9DB5'
def sub1():
    # corte de uma casa: o resumo é o térreo, os callouts são os andares de baixo
    a=f'<path d="M96 470 H984" stroke="var(--texto)" stroke-width="3"/>'
    a+='<rect x="300" y="214" width="480" height="256" rx="6" fill="var(--papel)" stroke="var(--texto)" stroke-width="3"/>'
    a+='<path d="M270 218 L540 158 L810 218" fill="none" stroke="var(--texto)" stroke-width="3" stroke-linejoin="round"/>'
    a+=barras(340,262,(300,250,280,190))+'<rect x="340" y="290" width="150" height="13" rx="6" fill="var(--ouro)" opacity=".75"/>'
    for i,(c,_) in enumerate(((QT,0),(WR,0),(IN,0))):
        y=470+i*150
        a+=f'<rect x="300" y="{y}" width="480" height="150" fill="{c}" opacity=".13"/><path d="M300 {y} V{y+150} H780 V{y}" fill="none" stroke="var(--texto)" stroke-width="3"/><rect x="300" y="{y}" width="9" height="150" fill="{c}"/>'
    a+=f'<path d="M716 470 V920" stroke="var(--ouro)" stroke-width="2.5"/><path d="M748 470 V920" stroke="var(--ouro)" stroke-width="2.5"/>'+''.join(f'<path d="M716 {y} H748" stroke="var(--ouro)" stroke-width="2.5"/>' for y in range(488,920,24))
    # terra e raízes
    for x,y in ((150,540),(210,640),(130,760),(225,850),(850,560),(930,680),(860,800),(960,880)): a+=f'<circle cx="{x}" cy="{y}" r="4" fill="var(--mudo)" opacity=".5"/>'
    r=svg(a)
    for i,t in enumerate(('a lei, inteira','como era antes','onde mais cai')): r+=f'<p class="sr" style="position:absolute;left:338px;top:{522+i*150}px;font-size:36px">{t}</p>'
    r+=mao(96,410,200,'o resumo',38)+mao(96,490,190,'o resto',38)
    return r+fig('Claude - 13 lei',800,232,196)+capa('como é uma nota','Toda nota minha','tem subsolo.',1010)
def sub2():
    X,Y,W=96,356,888; reg=(10,455,1024,1095); s=W/(reg[2]-reg[0]); yy=lambda p:Y+34+(p-reg[1])*s
    j,h=janela(reg,X,Y,W,'Direito Tributário',FEC)
    o=topo('como é uma nota','Fechada,','cabe numa leitura.',2,4)+j
    o+=svg(''.join(num(X+W,yy(p),i+1,13) for i,p in enumerate((988,1027,1066))))
    y0=Y+h+44
    for i,(b,t) in enumerate((('Texto literal','o artigo, palavra por palavra.'),('Redação antiga','o que a lei dizia antes.'),('Ponte','onde o mesmo assunto aparece.'))):
        y=y0+i*62; o+=svg(num(114,y+20,i+1))+f'<p class="sr" style="position:absolute;left:152px;top:{y}px;font-size:33px">{b}: <span style="font-style:italic;color:var(--acao)">{t}</span></p>'
    return o
def sub3():
    X,Y,W=96,356,888
    j,h=janela((20,5,1010,429),X,Y,W,'Texto literal',LIT); o=topo('como é uma nota','Aberta,','mostra a fonte.',3,4)+j
    y2=Y+h+34; j2,h2=janela((15,15,1000,166),X,int(y2),W,'Redação antiga',RED); o+=j2
    return o+cap(int(y2+h2+44),'O resumo é para estudar. A lei embaixo é para conferir. <br><em>Se eu duvidar do resumo, a resposta está a um clique.</em>')
def sub4():
    o=topo('como é uma nota','Cada cor faz','um serviço.',4,4)
    for i,(c,t,d) in enumerate(((QT,'Texto literal','a lei, sem resumo'),(WR,'Redação antiga','o que mudou, e o que falta conferir'),(IN,'Ponte','o link para a outra matéria'),(TP,'Lupa','a explicação, só no que é difícil'))):
        y=368+i*118
        o+=f'<div class="cx" style="left:96px;top:{y}px;width:888px;height:100px;border-left:9px solid {c};border-radius:6px 18px 18px 6px;padding:0 34px;display:flex;align-items:center"><p class="sr" style="font-size:38px;width:330px">{t}</p><p style="font-size:25px;color:var(--mudo)">{d}</p></div>'
    o+='<p class="mini" style="position:absolute;left:96px;top:872px">e o marca-texto também fala</p>'
    for i,(t,bg,bd,st,d) in enumerate((('45 dias','#d8e9cf','#6f9a5e','3px solid','prazo'),('salvo se','#d3deec','#5b7fa8','3px dashed','condição'),('compete ao','#f7e2a4','#c4961a','4px dotted','competência'),('27 incisos','#e8d7ec','#9a6aa8','5px double','número'))):
        o+=f'<div style="position:absolute;left:{96+i*226}px;top:924px;width:210px"><span class="gr sr" style="font-size:32px;background:{bg};border-bottom:{st} {bd}">{t}</span><p style="font-size:23px;color:var(--mudo);margin-top:20px">{d}</p></div>'
    return o+cap(1066,'Bato o olho e já sei o que a banca <br>pode trocar: <em>o prazo, a exceção, <br>quem decide ou o número.</em>')+fig('Claude - 14 certeza',800,1030,170)

# ---------------------------------------------------------------- PDF
def pdf1():
    # o PDF entra no cristal e sai em feixes, cada um para a sua matéria
    a='<g transform="rotate(-7 230 480)"><path d="M120 330 h170 l60 60 v290 h-230z" fill="var(--papel)" stroke="var(--texto)" stroke-width="3" stroke-linejoin="round"/><path d="M290 330 v60 h60" fill="none" stroke="var(--texto)" stroke-width="3"/>'
    a+=barras(150,440,(150,165,120,160,140,165,90),10,30)+'<text x="150" y="400" font-family="Helvetica Neue" font-weight="700" font-size="30" fill="#E5683A">PDF</text></g>'
    a+='<path d="M362 505 H470" stroke="var(--texto)" stroke-width="3" stroke-dasharray="4 9" stroke-linecap="round"/>'
    m=(('Direito Tributário',250,'var(--acao)'),('Legislação Tributária',375,'var(--ouro)'),('Reforma Tributária',500,'#E5683A'),('Aduaneira',625,'var(--acao)'),('Contabilidade',750,'var(--ouro)'))
    for t,y,c in m: a+=f'<path d="M620 500 C 670 500, 680 {y}, 730 {y}" fill="none" stroke="{c}" stroke-width="4"/><circle cx="730" cy="{y}" r="8" fill="{c}"/>'
    r=svg(a)+''.join(f'<p class="sr" style="position:absolute;left:752px;top:{y-20}px;font-size:28px;white-space:nowrap">{t}</p>' for t,y,_ in m)
    r+=fig('1 nexus',412,350,262)
    return r+mao(110,760,460,'cada linha, na matéria certa.',38)+capa('como a matéria entra','Nenhum PDF','entra inteiro.',1010)
def pdf2():
    o=topo('como a matéria entra','O Claude propõe.','Eu aprovo.',2,4)
    a='<path d="M126 400 V870" stroke="var(--ouro)" stroke-width="2.5"/>'
    P=(('lê em blocos','10 a 15 páginas por vez'),('compara com a nota','novo, complementa ou já existe'),('monta a tabela','página, assunto, destino e ponte'),('para e espera','sem o meu sim, nada é escrito'))
    for i in range(4): a+=num(126,400+i*156,i+1,22)
    for i,(t,s) in enumerate(P): o+=f'<div style="position:absolute;left:176px;top:{370+i*156}px;width:420px"><p class="sr" style="font-size:40px;line-height:1.1">{t}</p><p style="font-size:24px;color:var(--mudo);margin-top:8px">{s}</p></div>'
    # a tabela de distribuição (desenho) com carimbo
    a+='<rect x="610" y="380" width="374" height="440" rx="16" fill="var(--papel)" stroke="var(--linha)" stroke-width="2"/><path d="M610 436 H984" stroke="var(--ouro)" stroke-width="3"/>'
    for x,t in ((632,'pág.'),(706,'assunto'),(868,'destino')): a+=f'<text x="{x}" y="417" font-family="Helvetica Neue" font-size="20" fill="var(--mudo)">{t}</text>'
    for i in range(6):
        y=466+i*58; a+=barras(632,y,(36,))+barras(706,y,((130,110,136,96,124,104)[i],))+f'<rect x="868" y="{y-5}" width="{(92,74,92,66,84,92)[i]}" height="21" rx="10" fill="{("var(--acao)","var(--ouro)")[i%2]}" opacity=".55"/>'
        if i<5: a+=f'<path d="M610 {y+34} H984" stroke="var(--linha)" stroke-width="1.5"/>'
    a+='<g transform="rotate(-11 800 690)"><rect x="672" y="652" width="260" height="78" rx="10" fill="var(--papel)" stroke="#E5683A" stroke-width="5"/><text x="802" y="705" text-anchor="middle" font-family="Helvetica Neue" font-weight="700" letter-spacing="3" font-size="34" fill="#E5683A">APROVADO</text></g>'
    return o+svg(a)+fig('Claude - 2 pensando',800,850,180)+cap(1050,'O que a nota já tem não entra de novo. <br><em>O cofre cresce sem virar pilha.</em>')
def pdf3():
    o=topo('como a matéria entra','Só três coisas','podem entrar.',3,4)
    D=(('Lastro','o que o PDF diz, com a página.','fato, artigo e número só daqui','<path d="M10 54h44M16 54V26M28 54V26M40 54V26M52 54V26M8 26L32 10L56 26z"/>','var(--ouro)'),
       ('Ponte','o que o cofre já sabia.','liga dois assuntos, sem fato novo','<path d="M4 46h56M12 46V20M52 46V20M12 20Q32 50 52 20M4 34L12 20M60 34L52 20M22 32v14M32 35v11M42 32v14"/>',IN),
       ('Lupa','a explicação do que é difícil.','exemplo inventado vem com etiqueta','<circle cx="27" cy="27" r="16"/><path d="M39 39l15 15M20 27h14M27 20v14"/>','var(--acao)'))
    for i,(t,s,d,p,c) in enumerate(D):
        y=366+i*216
        o+=f'<div class="cx" style="left:96px;top:{y}px;width:888px;height:194px"><svg style="position:absolute;left:40px;top:42px" width="108" height="108" viewBox="0 0 64 64" fill="none" stroke="{c}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round">{p}</svg><div style="position:absolute;left:196px;top:26px"><p class="sr" style="font-size:52px;line-height:1.05">{t}</p><p class="sr" style="font-size:30px;font-style:italic;color:var(--acao);margin-top:6px">{s}</p><p style="font-size:23px;color:var(--mudo);margin-top:8px">{d}</p></div></div>'
    return o+cap(1052,'Se uma frase não cabe em nenhuma das três, <br><em>ela não entra na nota.</em>')
def pdf4():
    X,Y,W=96,352,800; j,h=janela((15,600,995,1475),X,Y,W,'Direito Tributário',RED)
    o=topo('como a matéria entra','27 incisos.','Quatro linhas.',4,4)+j
    return o+fig('Claude - 22 cofre',806,122,182)+cap(int(Y+h+32),'A lista literal continua guardada logo abaixo. <em>Mas é por estes quatro grupos que eu lembro dela.</em>',31)

# ---------------------------------------------------------------- Janeiro
def folha(x,y,mes,rot,cor,risco=False):
    g=f'<g transform="rotate({rot} {x+190} {y+210})"><rect x="{x}" y="{y}" width="380" height="420" rx="20" fill="var(--papel)" stroke="var(--texto)" stroke-width="3"/><path d="M{x} {y+110} V{y+20} a20 20 0 0 1 20 -20 H{x+360} a20 20 0 0 1 20 20 V{y+110}z" fill="{cor}"/>'
    g+=f'<text x="{x+190}" y="{y+76}" text-anchor="middle" font-family="NY,Georgia,serif" font-size="54" fill="#FBFAF7">{mes}</text>'
    for k in (90,290): g+=f'<path d="M{x+k} {y-22} v44" stroke="var(--texto)" stroke-width="9" stroke-linecap="round"/>'
    for i in range(30):
        cx=x+52+(i%6)*55; cy=y+152+(i//6)*54; ult=i==29
        g+=f'<rect x="{cx-15}" y="{cy-15}" width="30" height="30" rx="7" fill="{cor if ult else "var(--mudo)"}" opacity="{1 if ult else .16}"/>'
    if risco: g+=f'<path d="M{x-14} {y+392} C {x+120} {y+300}, {x+240} {y+150}, {x+398} {y+34}" fill="none" stroke="#E5683A" stroke-width="9" stroke-linecap="round"/>'
    return g+'</g>'
def jan1():
    a=folha(130,270,'janeiro',-7,'#8B8FA0',True)+folha(560,400,'setembro',5,'#6F3BD0')
    a+='<path d="M430 236 C 540 170, 690 210, 742 340" fill="none" stroke="var(--ouro)" stroke-width="3"/><path d="M724 326 L744 346 L756 320" fill="none" stroke="var(--ouro)" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(a)+mao(110,770,420,'a opção pelo Simples mudou de mês.',38)+capa('quando a lei muda','A lei mudou.','A nota lembra.',1010)
def jan2():
    X,W=96,888; o=topo('quando a lei muda','Antes e depois,','na mesma nota.',2,4)
    j,h=janela((15,15,1000,166),X,430,W,'como era',RED); o+='<p class="mini" style="position:absolute;left:96px;top:384px">antes</p>'+j
    y=int(430+h+96); j2,h2=janela((20,1172,1010,1312),X,y,W,'como ficou',LIT)
    o+=f'<p class="mini" style="position:absolute;left:96px;top:{y-46}px;color:var(--ourotx)">a partir de 2027</p>'+j2
    s=W/985; yy=430+34
    o+=svg(f'<path d="M712 {yy+(84-15)*s:.0f} H826" stroke="#E5683A" stroke-width="4" stroke-linecap="round"/>')
    return o+cap(int(y+h2+50),'O § 2º do art. 16 da LC 123 mudou com a LC 214/2025, com efeitos a partir de 2027. <em>A versão velha não foi apagada: foi para a gaveta, com etiqueta.</em>')+fig('Claude - 3 corrigindo',806,1012,176)
def jan3():
    X,W=96,888; o=topo('quando a lei muda','A ponte avisa','onde mais mexer.',3,4)
    j,h=janela((15,188,1000,398),X,380,W,'Ponte',RED); o+=j
    y=380+h; s=W/985
    # dois lugares do cofre ligados
    a='<path d="M300 760 C 420 680, 660 680, 780 760" fill="none" stroke="var(--ouro)" stroke-width="3" stroke-dasharray="9 8"/>'
    for x in (300,780): a+=f'<rect x="{x-150}" y="764" width="300" height="186" rx="16" fill="var(--papel)" stroke="var(--linha)" stroke-width="2"/>'+barras(x-116,850,(230,190,214),10,26)+f'<circle cx="{x}" cy="764" r="9" fill="var(--ouro)"/>'
    a+='<rect x="184" y="874" width="110" height="14" rx="6" fill="#6F9A5E" opacity=".7"/><rect x="664" y="874" width="110" height="14" rx="6" fill="#E5683A" opacity=".7"/>'
    o+=svg(a)+'<p class="sr" style="position:absolute;left:184px;top:790px;font-size:32px">LC 123, art. 16</p><p class="sr" style="position:absolute;left:664px;top:790px;font-size:32px">Res. 140, art. 6º</p>'
    o+=mao(184,962,260,'setembro.',34)+f'<p class="mao" style="left:664px;top:962px;width:300px;font-size:34px;color:#E5683A">repetia janeiro.</p>'
    return o+cap(1056,'A mesma regra morava em outro artigo, ainda com o mês antigo. <em>Sem o link, eu decoraria as duas.</em>')
def jan4():
    o=topo('quando a lei muda','Duas questões,','duas respostas.',4,4)
    for i,(k,m,d,c) in enumerate((('questão antiga','janeiro','certa na época dela','#8B8FA0'),('a partir de 2027','setembro','a redação da LC 214/2025','var(--acao)'))):
        x=96+i*454
        o+=f'<div class="cx" style="left:{x}px;top:384px;width:434px;height:380px;padding:36px 38px;border-top:9px solid {c}"><p class="mini" style="font-size:18px">{k}</p><p class="sr" style="font-size:34px;line-height:1.25;margin-top:24px">A opção pelo Simples Nacional é feita em…</p><p class="sr" style="font-size:62px;margin-top:22px;color:{c}">{m}.</p><p style="font-size:23px;color:var(--mudo);margin-top:8px">{d}</p></div>'
    return o+fig('Claude - 19 ilusao',96,806,196)+mao(330,850,640,'se eu guardasse só a versão nova, acharia que a questão antiga errou.',38)+cap(1052,'Estudar por prova antiga sem a data da lei <br>ensina o errado com convicção. <em>A gaveta existe para isso.</em>')

# ---------------------------------------------------------------- Destravar
import math
DES=('prints/obsidian-destravar.png',1436,1464); LAR='#E5683A'; TD='quando eu travo'
def des1():
    # o fio entra, embola e sai reto
    pts=[]
    for i in range(1201):
        u=i/1200; a=math.sin(math.pi*u)**1.25*225
        pts.append((300+400*u+a*1.1*math.sin(2*math.pi*6*u),520-a*math.sin(2*math.pi*8.5*u+.4*math.sin(math.pi*u))))
    a='<path d="M0 520 H300" stroke="var(--texto)" stroke-width="4"/><path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)+'" fill="none" stroke="var(--texto)" stroke-width="4" stroke-linejoin="round"/>'
    a+='<path d="M700 520 H1080" stroke="var(--ouro)" stroke-width="6"/><circle cx="700" cy="520" r="11" fill="var(--ouro)"/>'
    return svg(a)+mao(96,452,200,'errei.',38)+mao(850,452,200,'entendi.',38)+capa(TD,'Mais questão','não destrava.',1010)+fig('Claude - 2 pensando',790,790,190)
def des2():
    o=topo(TD,'Três erros em seis.','Eu paro.',2,6); a=''
    for i,e in enumerate((1,0,1,0,0,1)):
        x=166+i*150; y=500
        a+=f'<circle cx="{x}" cy="{y}" r="54" fill="{LAR if e else "var(--papel)"}" stroke="{LAR if e else "var(--mudo)"}" stroke-width="3"/>'
        a+=(f'<path d="M{x-17} {y-17} l34 34 M{x+17} {y-17} l-34 34" stroke="#FBFAF7" stroke-width="6" stroke-linecap="round"/>' if e else f'<path d="M{x-20} {y+1} l14 15 26 -31" fill="none" stroke="var(--mudo)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    o+=svg(a)+'<p class="mini" style="position:absolute;left:96px;top:384px">as últimas seis respostas do tópico</p>'
    for i,(t,d) in enumerate((('o tópico sai da bateria','nenhuma questão nova dele até eu entender'),('o resto continua','os outros assuntos seguem normalmente'),('eu ganho outra explicação','uma página, por um caminho diferente'))):
        y=640+i*122
        o+=f'<div class="cx" style="left:96px;top:{y}px;width:888px;height:104px;border-left:9px solid var(--ouro);border-radius:6px 18px 18px 6px;padding:0 34px;display:flex;flex-direction:column;justify-content:center"><p class="sr" style="font-size:36px;line-height:1.15">{t}</p><p style="font-size:24px;color:var(--mudo);margin-top:5px">{d}</p></div>'
    return o+cap(1060,'A questão seguinte só mediria o mesmo erro. <br><em>Quem ensina é a explicação.</em>',36)
def des3():
    X,Y,W=96,352,700; reg=(10,50,1400,1464); s=W/(reg[2]-reg[0]); yy=lambda p:Y+34+(p-reg[1])*s
    j,h=janela(reg,X,Y,W,'Destravar',DES)
    o=topo(TD,'Uma página,','quatro peças.',3,6)+j
    P=((219,'Não confunda','lado a lado'),(730,'A lógica','o porquê'),(1226,'Bizu','a frase da prova'))
    o+=svg(''.join(num(X+W,yy(p),i+1,22) for i,(p,_,_) in enumerate(P)))
    for p,t,d in P: o+=f'<div style="position:absolute;left:836px;top:{yy(p)-22:.0f}px;width:200px"><p class="sr" style="font-size:31px;line-height:1.1;white-space:nowrap">{t}</p><p style="font-size:22px;color:var(--mudo);margin-top:6px">{d}</p></div>'
    return o+cap(int(Y+h+34),'A quarta fica no fim: <em>perguntas para responder sem olhar.</em>',34)
def des4():
    o=topo(TD,'A banca mistura','duas perguntas.',4,6)
    def cx(x,y,w,h,t,d,cor='var(--linha)',fs=33): return f'<div class="cx" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-top:8px solid {cor};padding:22px 28px"><p class="sr" style="font-size:{fs}px;line-height:1.15">{t}</p><p style="font-size:23px;line-height:1.35;color:var(--mudo);margin-top:10px">{d}</p></div>'
    a='<path d="M330 482 V560 M330 520 H770 V560 M770 758 V806" fill="none" stroke="var(--ouro)" stroke-width="3"/><path d="M770 806 V910 M770 890 H330 V910" fill="none" stroke="var(--ouro)" stroke-width="3"/>'
    o+=svg(a)
    q=lambda x,y,w,n,t:f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:84px;border-radius:42px;background:var(--acao);color:var(--fundo);display:flex;align-items:center;justify-content:center"><p class="sr" style="font-size:36px;font-style:italic">{n}. {t}</p></div>'
    o+=q(96,398,660,1,'preciso me habilitar?')
    o+=cx(96,560,434,198,'Não: dispensada','administração direta, autarquia <br>e fundação, entre outros','var(--ouro)')+cx(550,560,434,198,'Sim','quem não está dispensado <br>segue para a pergunta 2','var(--acao)')
    o+=q(440,788,544,2,'até quanto importo?')
    o+=cx(96,910,434,226,'Sem limite','Expressa: empresa pública, economia mista e S.A. aberta. Ilimitada: acima de US$ 150 mil','var(--ouro)')+cx(550,910,434,226,'Com limite','Limitada: até US$ 50 mil <br>ou até US$ 150 mil, por período <br>de 6 meses consecutivos','#E5683A')
    return o+f'<p class="sr" style="position:absolute;left:96px;top:1166px;font-size:32px">Autarquia e empresa pública <em style="color:var(--acao)">param em perguntas diferentes.</em></p>'
def des5():
    o=topo(TD,'O limite vigia','dinheiro saindo.',5,6)
    L=(('exportação','o dinheiro entra',-1),('sem cobertura cambial','não há pagamento ao exterior',0),('conta e ordem','quem paga é o adquirente: o limite é dele',2),('importação própria','o meu dinheiro sai: conta no limite',1))
    a=''
    for i,(t,d,m) in enumerate(L):
        y=376+i*154; c=LAR if m==1 else 'var(--ouro)'
        o+=f'<div class="cx" style="left:96px;top:{y}px;width:888px;height:136px;{"border:3px solid "+LAR if m==1 else ""}"><p class="sr" style="position:absolute;left:270px;top:26px;font-size:38px;line-height:1.1">{t}</p><p style="position:absolute;left:270px;top:80px;font-size:25px;color:var(--mudo)">{d}</p></div>'
        cy=y+68; a+=f'<circle cx="166" cy="{cy}" r="30" fill="none" stroke="{c}" stroke-width="3.5"/><text x="166" y="{cy+10}" text-anchor="middle" font-family="NY,Georgia,serif" font-size="28" fill="{c}">$</text>'
        if m==1: a+=f'<path d="M210 {cy} H318 M302 {cy-12} L318 {cy} L302 {cy+12}" stroke="{c}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        elif m==-1: a+=f'<path d="M318 {cy} H210 M226 {cy-12} L210 {cy} L226 {cy+12}" stroke="{c}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        elif m==0: a+=f'<path d="M214 {cy} H314" stroke="{c}" stroke-width="4" stroke-dasharray="3 11" stroke-linecap="round"/>'
        else: a+=f'<circle cx="290" cy="{cy-9}" r="10" fill="none" stroke="{c}" stroke-width="3.5"/><path d="M270 {cy+22} a20 20 0 0 1 40 0" fill="none" stroke="{c}" stroke-width="3.5" stroke-linecap="round"/><path d="M212 {cy} H254" stroke="{c}" stroke-width="4" stroke-linecap="round"/>'
    o=o.replace('left:270px','left:262px')
    return o+svg(f'<g transform="translate(0 0)">{a}</g>').replace('viewBox','data-v="1" viewBox')+cap(1018,'Três exceções para decorar, <br><em>ou uma ideia para entender.</em>',35)+'<p style="position:absolute;left:96px;top:1160px;width:888px;font-size:21px;line-height:1.4;color:var(--mudo)">Leitura didática, para lembrar. A IN RFB 1.984/2020 dá a lista, não o motivo.</p>'
def des6():
    o=topo(TD,'Sem olhar,','eu respondo.',6,6)
    o+='<div class="cx" style="left:96px;top:376px;width:888px;height:178px;padding:32px 40px"><p class="mini" style="font-size:18px">a pergunta</p><p class="sr" style="font-size:36px;line-height:1.25;margin-top:14px">Uma autarquia e uma empresa pública vão importar. O que muda entre elas?</p></div>'
    o+='<div class="cx" style="left:96px;top:574px;width:888px;height:178px;padding:32px 40px;border-left:9px solid var(--acao);border-radius:6px 18px 18px 6px"><p class="mini" style="font-size:18px">a resposta, de cabeça</p><p class="sr" style="font-size:36px;line-height:1.25;margin-top:14px;font-style:italic;color:var(--acao)">A autarquia é dispensada. A empresa pública se habilita, na Expressa, sem limite.</p></div>'
    a='<path d="M216 880 H570" stroke="var(--ouro)" stroke-width="3"/>'
    for x in (170,396): a+=f'<circle cx="{x}" cy="880" r="46" fill="var(--papel)" stroke="var(--ouro)" stroke-width="3.5"/><path d="M{x-17} 881 l12 13 23 -27" fill="none" stroke="var(--ouro)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
    o+=svg(a)
    for x,t in ((170,'no ponto <br>que eu errava'),(396,'por outro <br>ângulo')): o+=f'<p class="rot" style="left:{x}px;top:942px;font-size:23px">{t}</p>'
    o+=mao(580,858,240,'destravou.',44)+fig('5 acertei',796,772,206)
    return o+cap(1062,'Só então as questões voltam, e são duas. <br><em>Acertei as duas com firmeza, sigo em frente.</em>',34)

# ---------------------------------------------------------------- Cores
NUL=('prints/obsidian-grifos-nulidade.webp',2000,951); TC='as cores da nota'
AM,VM,TE='#FFF1B8','#FBC2C1','#BBE4E1'
def cor1():
    # a página em linhas mudas; só o que tem cor chama o olho
    a='<g transform="rotate(-5 540 520)"><rect x="190" y="190" width="700" height="690" rx="14" fill="#FBFAF7" stroke="var(--linha)" stroke-width="2"/>'
    L=((560,None),(590,(250,300,VM)),(540,None),(580,None),(600,(60,210,AM)),(520,None),(590,(330,230,TE)),(570,None),(600,(120,260,AM)),(540,None),(400,None))
    for i,(w,m) in enumerate(L):
        y=258+i*54; a+=f'<rect x="244" y="{y}" width="{w}" height="12" rx="6" fill="#5C6072" opacity=".2"/>'
        if m: a+=f'<rect x="{244+m[0]}" y="{y-14}" width="{m[1]}" height="40" rx="5" fill="{m[2]}"/><rect x="{252+m[0]}" y="{y}" width="{m[1]-16}" height="12" rx="6" fill="#101629" opacity=".8"/>'
    a+='</g>'
    # marca-texto
    a+='<g transform="translate(742 690) rotate(38)"><rect x="-34" y="-250" width="68" height="196" rx="12" fill="var(--acao)"/><rect x="-34" y="-84" width="68" height="16" fill="var(--ouro)"/><path d="M-34 -58 H34 L20 -20 H-20z" fill="#101629" stroke="var(--linha)" stroke-width="1.5"/><path d="M-15 -20 H15 V-2 L-15 10z" fill="#E9C94F"/></g>'
    return svg(a)+capa(TC,'A cor não enfeita.','Aponta.',1010)
def cor2():
    X,Y,W=60,372,960; j,h=janela((0,0,2000,945),X,Y,W,'Direito Administrativo',NUL)
    o=topo(TC,'Antes de ler,','eu já sei onde parar.',2,6)+j
    y=int(Y+h+66)
    o+=f'<p class="sr" style="position:absolute;left:96px;top:{y}px;width:888px;font-size:40px;line-height:1.28">Quatro artigos da Lei 14.133, sobre a nulidade do contrato. <em style="color:var(--acao)">De longe, sobram só os pontos que decidem uma questão.</em></p>'
    return o+cap(y+206,'<span style="color:var(--mudo);font-size:28px">O resto do texto continua ali, inteiro. Só não disputa atenção.</span>')
def tira(x0,y0,x1,y1,w): return crop(x0,y0,x1,y1,w,NUL)[0]
def cor3():
    o=topo(TC,'O fundo diz','por que parar.',3,6)
    for i,(c,t,d,r) in enumerate((('#E3BE3C','a regra','o núcleo: se eu lembrar só disso, já ajuda',(75,528,416,577)),('#DE6F6C','o tropeço','onde eu erro, ou onde a banca arma a troca',(1148,60,1934,113)),('#35A39B','já caiu','a frase que uma prova antiga testou',(1300,630,1938,677)))):
        y=372+i*222; s=1.0 if i else 1.12
        o+=f'<div class="jan" style="left:96px;top:{y}px;width:888px;height:200px;border-left:10px solid {c};background:#FBF9F5;color:#101629;padding:26px 34px"><div style="display:flex">{tira(*r,(r[2]-r[0])*s)}{'<i style="width:15px;height:40px;margin:4px -3px 0 -4px;background:#BBE4E1"></i>'+tira(50,681,142,728,92) if i==2 else ""}</div><p class="sr" style="font-size:42px;margin-top:20px;line-height:1.1">{t}</p><p style="font-size:24px;color:#5C6072;margin-top:6px">{d}</p></div>'
    return o+cap(1072,'Amarelo, vermelho e verde-água. <br><em>Três motivos, nenhum por gosto.</em>',38)
def cor4():
    o=topo(TC,'O traço diz','o que podem trocar.',4,6)
    G=(('6 meses','#d8e9cf','#6f9a5e','2.5px solid','o prazo','traço contínuo'),('desde que','#d3deec','#5b7fa8','3px dashed','a condição','tracejado'),('autoridade competente','#f7e2a4','#c4961a','4px dotted','quem decide','pontilhado'),('25%','#e8d7ec','#9a6aa8','6px double','o número','traço duplo'))
    for i,(t,bg,bd,st,n,d) in enumerate(G):
        x=96+(i%2)*454; y=376+(i//2)*262
        o+=f'<div class="cx" style="left:{x}px;top:{y}px;width:434px;height:240px;padding:36px 34px"><span class="gr sr" style="font-size:{31 if len(t)>12 else 36}px;white-space:nowrap;background:{bg};border-bottom:{st} {bd}">{t}</span><p class="sr" style="font-size:42px;margin-top:38px;line-height:1.1">{n}</p><p style="font-size:24px;color:var(--mudo);margin-top:6px">{d}</p></div>'
    # medida: 8% a 20% do texto
    a='<rect x="96" y="944" width="888" height="16" rx="8" fill="var(--mudo)" opacity=".2"/><rect x="167" y="944" width="107" height="16" fill="var(--ouro)"/>'
    o+=svg(a)+'<p style="position:absolute;left:96px;top:976px;font-size:24px;color:var(--mudo)"><span style="color:var(--ourotx)">8% a 20%</span> do texto da lei com cor. É a medida que o Claude segue.</p>'
    return o+cap(1072,'Se tudo estiver grifado, <br><em>nada está.</em>',42)
def cor5():
    o=topo(TC,'Fechado, o callout','já avisa o que guarda.',5,6)
    C=(('#007A94','#6CC3D3','Lupa','a explicação, quando o ponto é difícil'),('#4A6580','#A9B6C2','Ponte','onde o mesmo assunto volta, em outra nota'),('#6E685C','#BEB6A8','Texto literal','o artigo, palavra por palavra'),('#B07A10','#D9B672','Cobrado em prova','como a banca já perguntou'),('#D4521A','#EE9466','Pendência','o que ainda falta conferir'))
    for i,(c,_,t,d) in enumerate(C):
        y=376+i*128
        o+=f'<div class="jan" style="left:96px;top:{y}px;width:888px;height:110px;background:#FBF9F5;border-left:10px solid {c};border-radius:6px 16px 16px 6px"><svg style="position:absolute;left:30px;top:41px" width="28" height="28" viewBox="0 0 28 28" fill="none" stroke="{c}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"><path d="M10 5l9 9-9 9"/></svg><p class="sr" style="position:absolute;left:80px;top:17px;font-size:36px;color:{c}">{t}</p><p style="position:absolute;left:80px;top:65px;font-size:24px;color:#5C6072">{d}</p></div>'
    return o+cap(1066,'O resumo fica à vista. O resto espera, recolhido. <br><em>Abro só a cor de que preciso.</em>',36)
def cor6():
    o=topo(TC,'A nota fica.','O jeito de ler melhora.',6,6)
    P=(('setembro','os quatro traços','prazo, condição, competência e número'),('novembro','uma cor por callout','cada tipo com a sua, sempre a mesma'),('17 de dezembro','menos moldura, mais respiro','o apoio recolhido virou uma linha discreta'),('24 de dezembro','25 notas revistas','só a cor mudou, nenhuma palavra'))
    a='<path d="M118 400 V1010" stroke="var(--ouro)" stroke-width="2.5"/><path d="M118 1010 V1052" stroke="var(--ouro)" stroke-width="2.5" stroke-dasharray="3 9" stroke-linecap="round"/>'
    for i,(m,t,d) in enumerate(P):
        y=392+i*160; u=i==3
        a+=f'<circle cx="118" cy="{y+22}" r="{14 if u else 10}" fill="{"var(--acao)" if u else "var(--fundo)"}" stroke="{"var(--acao)" if u else "var(--ouro)"}" stroke-width="3"/>'
        o+=f'<div style="position:absolute;left:172px;top:{y}px;width:812px"><p class="mini">{m}</p><p class="sr" style="font-size:44px;line-height:1.1;margin-top:8px{";color:var(--acao)" if u else ""}">{t}</p><p style="font-size:25px;color:var(--mudo);margin-top:6px">{d}</p></div>'
    return o+svg(a)+fig('Claude - 18 anotando',800,560,184)+cap(1076,'Quando a leitura cansa, eu mudo a página. <br><em>O cofre não fica pronto, e isso é bom.</em>',37)

# ---------------------------------------------------------------- Celular
CEL=('prints/celular-revisao.jpg',1080,2340); TM='o estudo no celular'
def fone(x,y,w,ate=2340,rot=0):
    """Celular com o print; ate = até que linha do print mostrar (menor que 2340: o aparelho some embaixo)."""
    c,h=crop(0,0,1080,ate,w,CEL); b=w*.028; r=w*.115; corta=ate<2340
    m='-webkit-mask-image:linear-gradient(#000 82%,transparent);' if corta else ''
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w+2*b:.0f}px;height:{h+(1 if corta else 2)*b:.0f}px;transform:rotate({rot}deg);{m}'
            f'background:#0B0F1C;padding:{b:.0f}px;border-radius:{r+b:.0f}px {r+b:.0f}px {"0 0" if corta else f"{r+b:.0f}px {r+b:.0f}px"};box-shadow:0 0 0 2px #4A5478,0 40px 60px -16px var(--sombra)">'
            f'<div style="border-radius:{r:.0f}px {r:.0f}px {"0 0" if corta else f"{r:.0f}px {r:.0f}px"};overflow:hidden">{c}</div></div>')
def cel1():
    a='<path d="M-20 800 C 150 800, 210 640, 330 600 S 760 620, 860 420 S 1010 250, 1110 230" fill="none" stroke="var(--ouro)" stroke-width="3"/>'
    return svg(a)+fone(376,176,346,rot=6)+fig('Claude - 27 bolso',84,360,262,-5)+fig('1 nexus',800,560,190,6)+capa(TM,'Saí da mesa.','O estudo veio junto.',1030)
def cel2():
    X,Y,W=96,372,540; b=W*.028; s=W/1080; yy=lambda py:Y+b+py*s
    o=topo(TM,'A mesma revisão,','na palma da mão.',2,5)+fone(X,Y,W,1330)
    a=''
    N=((188,'o comando','/revisao, o mesmo <br>que uso no Mac'),(336,'a matéria','cada questão diz <br>de onde vem'),(640,'uma tela','o caso e as cinco <br>alternativas'))
    ys=(400,590,780)
    for (py,t,d),ty in zip(N,ys):
        a+=f'<path d="M{X+W-6} {yy(py):.0f} C {X+W+50} {yy(py):.0f}, {X+W+30} {ty+24}, {X+W+78} {ty+24}" fill="none" stroke="var(--ouro)" stroke-width="2.5"/><circle cx="{X+W-8}" cy="{yy(py):.0f}" r="6" fill="var(--ouro)"/>'
        o+=f'<div style="position:absolute;left:{X+W+92}px;top:{ty}px;width:290px"><p class="sr" style="font-size:42px;line-height:1.1">{t}</p><p style="font-size:25px;line-height:1.3;color:var(--mudo);margin-top:8px">{d}</p></div>'
    for x0,x1,py in ((203,358,214),(58,895,364)): a+=f'<path d="M{X+b+x0*s:.0f} {yy(py):.0f} H{X+b+x1*s:.0f}" stroke="var(--ouro)" stroke-width="3" stroke-linecap="round"/>'
    return o+svg(a)+cap(1078,'Leio, respondo com a letra e sigo. <br><em>Não preciso abrir mais nada.</em>',38)
def cel3():
    o=topo(TM,'O celular é a janela.','O cofre é o mesmo.',3,5)
    a='<path d="M340 560 H440 M640 560 H740" stroke="var(--ouro)" stroke-width="3"/>'
    for x,k in ((340,-1),(440,1),(640,-1),(740,1)): a+=f'<path d="M{x-10*k} 550 L{x} 560 L{x-10*k} 570" fill="none" stroke="var(--ouro)" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
    o+=svg(a)
    for x,f,t,d in ((210,'1 nexus','o cofre','as notas e os erros, <br>no Obsidian'),(540,'Claude - 4 revisao','o Claude Code','lê o cofre, pergunta <br>e corrige, no Mac'),(870,'Claude - 28 cofrenamao','o celular','a mesma conversa, <br>onde eu estiver')):
        o+=fig(f,x-125,400,250)+f'<div style="position:absolute;left:{x-160}px;top:716px;width:320px;text-align:center"><p class="sr" style="font-size:40px">{t}</p><p style="font-size:25px;line-height:1.35;color:var(--mudo);margin-top:10px">{d}</p></div>'
    o+='<div class="cx" style="left:96px;top:890px;width:888px;height:120px;display:flex;align-items:center;justify-content:center"><p class="sr" style="font-size:35px">O que respondo no celular fica gravado no cofre.</p></div>'
    return o+cap(1076,'A sessão continua aberta no computador. <br><em>Eu só mudo de tela.</em>',38)
def cel4():
    # ilustração, sem dado: em cima o ritmo que para; embaixo o que as rodadas curtas sustentam
    o=topo(TM,'Recomeçar do zero','é o que mais cansa.',4,5)
    a='<path d="M96 560 C 190 560, 220 440, 320 430 S 400 590, 470 592 H700 C 800 592, 840 470, 984 440" fill="none" stroke="var(--mudo)" stroke-width="4" stroke-dasharray="3 11" stroke-linecap="round" opacity=".8"/>'
    a+='<path d="M96 930 C 190 930, 220 810, 320 800 C 400 794, 430 822, 490 812 S 590 780, 660 784 S 830 720, 984 660" fill="none" stroke="var(--acao)" stroke-width="6" stroke-linecap="round"/>'
    for x,y in ((440,814),(560,795),(680,783)): a+=f'<circle cx="{x}" cy="{y}" r="13" fill="var(--ouro)" stroke="var(--fundo)" stroke-width="4"/>'
    a+='<path d="M96 650 H984" stroke="var(--linha)" stroke-width="2"/>'
    o+=svg(a)+mao(440,520,330,'<span style="color:var(--mudo)">parei. e agora?</span>',36)
    o+='<p class="mini" style="position:absolute;left:96px;top:380px">quando eu paro de vez</p><p class="mini" style="position:absolute;left:96px;top:690px">quando sigo no celular</p>'
    o+=mao(420,860,340,'três rodadas curtas.',36)+fig('Claude - 26 embalo',800,730,200)
    return o+cap(1062,'A rodada é pequena e não substitui a mesa. <br><em>Só não deixa o assunto esfriar.</em>',37)
def cel5():
    o=topo(TM,'Cada lugar','com o seu estudo.',5,5)
    for x,f,t,L,c in ((96,'Claude - 25 celular','no celular',('uma rodada de revisão','a correção de um erro','a dúvida que surgiu agora'),'var(--acao)'),(550,'Claude - 11 cafe','na mesa',('a matéria nova','a lei, artigo por artigo','a discursiva'),'var(--ouro)')):
        o+=f'<div class="cx" style="left:{x}px;top:372px;width:434px;height:640px;border-top:6px solid {c}"></div>'+fig(f,x+107,396,220)
        o+=f'<p class="sr" style="position:absolute;left:{x+36}px;top:684px;font-size:46px">{t}</p>'
        for i,l in enumerate(L): o+=f'<p style="position:absolute;left:{x+36}px;top:{770+i*70}px;width:380px;font-size:27px;color:var(--mudo)"><span style="color:{c};margin-right:12px">•</span>{l}</p>'
    return o+cap(1070,'A mesa constrói. O celular mantém. <br><em>Dez minutos também contam.</em>',40)

SERIES={'Subsolo':{'1 Capa':sub1,'2 Fechada':sub2,'3 Aberta':sub3,'4 As cores':sub4},
        'PDF':{'1 Capa':pdf1,'2 Eu aprovo':pdf2,'3 Três coisas':pdf3,'4 Quatro linhas':pdf4},
        'Janeiro':{'1 Capa':jan1,'2 Antes e agora':jan2,'3 A ponte':jan3,'4 Duas respostas':jan4},
        'Destravar':{'1 Capa':des1,'2 O sinal':des2,'3 Quatro peças':des3,'4 Duas perguntas':des4,'5 A lógica':des5,'6 Sem olhar':des6},
        'Cores':{'1 Capa':cor1,'2 De longe':cor2,'3 O fundo':cor3,'4 O traço':cor4,'5 Os callouts':cor5,'6 Melhora contínua':cor6},
        'Celular':{'1 Capa':cel1,'2 Na palma da mão':cel2,'3 A janela':cel3,'4 O embalo':cel4,'5 Cada lugar':cel5}}
for serie in (sys.argv[1:] or SERIES):
    for nome,fn in SERIES[serie].items():
        corpo=fn()
        for n,c in PAL.items():
            f=f'{serie} - {nome} ({n})'; v=';'.join(f'--{k}:{x}' for k,x in c.items())
            (d/(f+'.html')).write_text(f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>{f}</title><style>:root{{{v}}}{CSS}</style><body>{corpo}</body></html>')
            shot(f+'.html',f+'.png')
    print(serie)
