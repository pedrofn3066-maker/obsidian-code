"""Carrossel de exatas (feed 4:5, 1080x1350): a matemática é a estrela, o método aparece no fim.
  Um terço — questão da FGV (TCE-SP 2023, Auxiliar Técnico da Fiscalização - TI): igualar cilindro e cone; decorar o 1/3 ou entender de onde ele sai
Uso: python3 exatas-carrossel.py   →  "Um terço - <n> <slide> (claro|escuro).png"
Paleta, fontes, grão e figurinhas vêm do materias-carrossel.py. Fórmulas em MathML (o Chrome desenha) com STIX Two Math.
Fatos: Questoes/Cadernos/Raciocínio Lógico/Estratégia RFB - 21. Geometria Espacial.md (Q21, gab. C) e
MATERIAS/P1 - Raciocínio Lógico (Geometria Plana e Espacial, callout "volume do cone por integral tripla").
Sem o 1/3, a conta dá 60 = 4H, H = 15 cm: a letra A."""
import pathlib
from concurrent.futures import ThreadPoolExecutor
_e=pathlib.Path(__file__).resolve().parent
exec((_e/'materias-carrossel.py').read_text().split('\nSERIES=')[0])
PAL['claro']['lar']='#C4562F'; PAL['escuro']['lar']='#EE9466'
CSS+='''@font-face{font-family:Mat;src:url(file:///System/Library/Fonts/Supplemental/STIXTwoMath.otf)}
math{font-family:Mat,"STIX Two Math",math}.eq{position:absolute;white-space:nowrap}.eq.c{left:0;width:1080px;text-align:center}
.r{color:var(--acao)}.o{color:var(--ourotx)}.l{color:var(--lar)}.m{color:var(--mudo)}'''
TM='exatas'; N=8
# ---- MathML
def M(x): return f'<math display="block" style="display:inline-block math">{x}</math>'
def mi(x): return f'<mi>{x}</mi>'
def mn(x): return f'<mn>{x}</mn>'
def mo(x): return f'<mo>{x}</mo>'
def fr(a,b): return f'<mfrac><mrow>{a}</mrow><mrow>{b}</mrow></mfrac>'
def sup(a,b='<mn>2</mn>'): return f'<msup><mrow>{a}</mrow><mrow>{b}</mrow></msup>'
def cor(c,x): return f'<mrow class="{c}">{x}</mrow>'
def I(a,b): return f'<msubsup><mo stretchy="false">∫</mo><mrow>{a}</mrow><mrow>{b}</mrow></msubsup>'
def D(v): return f'<mspace width=".17em"/><mi>d</mi><mi>{v}</mi>'
R,H,h,z,r,pi,th,V,EQ=mi('R'),mi('H'),mi('h'),mi('z'),mi('r'),mi('π'),mi('θ'),mi('V'),mo('=')
T=fr(mn(1),mn(3))+'<mspace width=".12em"/>'; PAR=fr(R+z,h)
def eq(y,x,fs=60,cls='c',left=None): return f'<div class="eq {cls}" style="top:{y}px;font-size:{fs}px;{f"left:{left}px;" if left is not None else ""}">{M(x)}</div>'
def topo8(t1,t2,n): return topo(TM,t1,t2,n,N)
def tx(x,y,t,fs=30,c='var(--texto)',a='middle',it=True): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="NY,Georgia,serif" {"font-style=\'italic\'" if it else ""} font-size="{fs}" fill="{c}">{t}</text>'
def cone(cx,y0,alt,raio,n=26,ach=.2,op=.16,sw=2):
    """Cone como pilha de n discos: do roxo (base) ao ouro (vértice)."""
    o=''
    for i in range(n,0,-1):
        k=i/n; mix=f'color-mix(in srgb,var(--acao) {k*100:.0f}%,var(--ouro))'
        o+=f'<ellipse cx="{cx}" cy="{y0+alt*k:.1f}" rx="{raio*k:.1f}" ry="{raio*k*ach:.1f}" fill="{mix}" fill-opacity="{op}" stroke="{mix}" stroke-width="{sw}"/>'
    return o+f'<circle cx="{cx}" cy="{y0}" r="5" fill="var(--ouro)"/>'

def s1():
    return (svg(cone(540,178,520,300,30))+eq(812,V+EQ+cor('r',T)+pi+sup(R)+h,98)
        +fig('Claude - 2 pensando',806,300,190,5)+capa(TM,'De onde sai','este um terço?',1040))
def s2():
    o=topo8('Um cilindro. Um cone.','O mesmo volume.',2)
    a='<path d="M170 420 V640 A100 22 0 0 0 370 640 V420" fill="var(--lar)" fill-opacity=".10" stroke="var(--texto)" stroke-width="2.5"/><ellipse cx="270" cy="420" rx="100" ry="22" fill="var(--fundo)" stroke="var(--texto)" stroke-width="2.5"/>'
    a+='<path d="M270 420 H370" stroke="var(--lar)" stroke-width="3"/>'+tx(320,388,'R',28,'var(--lar)')
    a+='<path d="M134 420 V640 M126 420 h16 M126 640 h16" stroke="var(--mudo)" stroke-width="2"/>'+tx(100,540,'60',30,'var(--mudo)',it=False)
    a+=tx(480,560,'=',64,'var(--ourotx)',it=False)
    a+='<path d="M760 475 L560 640 A200 34 0 0 0 960 640 Z" fill="var(--acao)" fill-opacity=".10" stroke="var(--texto)" stroke-width="2.5" stroke-linejoin="round"/><path d="M560 640 A200 34 0 0 1 960 640" fill="none" stroke="var(--texto)" stroke-width="2" stroke-dasharray="6 8" opacity=".5"/>'
    a+='<path d="M760 475 V640" stroke="var(--mudo)" stroke-width="2" stroke-dasharray="6 7"/><path d="M760 640 H960" stroke="var(--acao)" stroke-width="3"/>'+tx(862,630,'2R',28,'var(--acao)')+tx(738,590,'H = ?',30,'var(--ourotx)','end')
    o+=svg(a)
    o+=f'<p class="mini" style="position:absolute;left:96px;top:738px">FGV · TCE-SP 2023</p><p class="sr" style="position:absolute;left:96px;top:778px;width:888px;font-size:38px;line-height:1.34">Um cilindro e um cone têm o mesmo volume. O cilindro tem 60 cm de altura e o raio da base do cone é o dobro do raio da base do cilindro. A altura do cone mede:</p>'
    for i,(l,v) in enumerate(zip('ABCDE',(15,30,45,60,75))):
        x=96+i*180; o+=f'<div class="cx" style="left:{x}px;top:1030px;width:168px;height:92px;display:flex;align-items:center;justify-content:center;gap:12px"><span style="font-size:22px;color:var(--mudo)">{l}</span><span class="sr" style="font-size:36px;white-space:nowrap">{v} cm</span></div>'
    return o+'<p class="mao" style="left:96px;top:1158px;width:888px;font-size:34px">Tente antes de passar.</p>'
def s3():
    o=topo8('Quem decorou','resolve em três linhas.',3)
    o+=eq(372,pi+sup(R)+mo('·')+mn(60)+EQ+cor('r',T)+pi+sup(''.join(('<mo stretchy="false" lspace="0" rspace="0">(</mo>',mn(2),R,'<mo stretchy="false" lspace="0" rspace="0">)</mo>')))+H,64)
    o+=eq(516,mn(60)+EQ+fr(mn(4)+H,mn(3)),64)+eq(686,H+EQ+mn(45)+'<mspace width=".25em"/><mtext>cm</mtext>',84)
    o+='<p class="mini" style="position:absolute;left:0;width:1080px;text-align:center;top:806px">letra C</p>'
    o+='<div class="cx" style="left:96px;top:868px;width:888px;height:168px;border-left:8px solid var(--lar)"></div><p class="sr" style="position:absolute;left:140px;top:896px;font-size:32px;color:var(--mudo)">E se o um terço fugir da memória?</p>'
    o+=eq(952,mn(60)+EQ+mn(4)+H+'<mspace width=".6em"/><mo>⟹</mo><mspace width=".6em"/>'+cor('l',H+EQ+mn(15)+'<mspace width=".25em"/><mtext>cm</mtext>'),44,'',140)
    o+='<p class="sr" style="position:absolute;left:712px;top:946px;font-size:38px">É a letra A.</p>'
    return o+cap(1082,'A banca deixou o esquecimento entre as alternativas. <br><em>Decorar funciona, até o dia em que falha.</em>',36)
def s4():
    o=topo8('O cone é uma','pilha de discos.',4)
    cx,y0,A,RR=384,380,520,232; k=.58; yz=y0+A*k; rz=RR*k
    a=cone(cx,y0,A,RR,26,.2,.05,1.2)
    a+=f'<path d="M{cx-RR} {y0+A} L{cx} {y0} L{cx+RR} {y0+A}" fill="none" stroke="var(--texto)" stroke-width="2.5" stroke-linejoin="round"/>'
    a+=f'<ellipse cx="{cx}" cy="{yz}" rx="{rz}" ry="{rz*.2}" fill="var(--acao)" fill-opacity=".35" stroke="var(--acao)" stroke-width="3.5"/><path d="M{cx} {yz} H{cx+rz}" stroke="var(--texto)" stroke-width="3"/>'+tx(cx+rz/2,yz-10,'r',34)
    a+=f'<path d="M{cx} {y0+A} H{cx+RR}" stroke="var(--texto)" stroke-width="3"/>'+tx(cx+RR/2,y0+A-10,'R',34)
    a+=f'<path d="M{cx} {y0} V{yz}" stroke="var(--lar)" stroke-width="3" stroke-dasharray="7 7"/>'+tx(cx-16,y0+A*.42,'z',36,'var(--lar)','end')
    a+=f'<path d="M128 {y0} V{y0+A} M118 {y0} h20 M118 {y0+A} h20" stroke="var(--mudo)" stroke-width="2"/>'+tx(112,y0+A/2,'h',34,'var(--mudo)','end')
    o+=svg(a)
    o+='<p class="sr" style="position:absolute;left:690px;top:400px;width:300px;font-size:32px;line-height:1.32">Desço uma distância <i class="l">z</i> a partir do vértice e corto. O corte é um disco.</p>'
    o+='<p class="sr" style="position:absolute;left:690px;top:588px;width:300px;font-size:32px;line-height:1.32">Os triângulos são semelhantes:</p>'
    o+=eq(714,fr(r,cor('l',z))+EQ+fr(R,h),58,'',690)+eq(872,cor('r',r+EQ+fr(R+z,h)),66,'',690)
    return o+cap(1062,'Na ponta, o disco é quase nada. Na base, é inteiro. <br><em>Somar todos eles é o volume.</em>',36)
def s5():
    o=topo8('Três movimentos,','uma linha.',5)
    o+=eq(384,V+EQ+cor('l',I(mn(0),h))+cor('o',I(mn(0),mn(2)+pi))+cor('r',I(mn(0),PAR))+r+cor('r',D('r'))+cor('o',D('θ'))+cor('l',D('z')),70)
    G=(('r','ando','do eixo até a parede do cone','<path d="M12 45 H76" /><path d="M64 33 L76 45 L64 57"/><path d="M12 30 V60"/>'),('o','dou a volta','e o raio varre um disco inteiro','<path d="M74 34 A32 32 0 1 0 77 50"/><path d="M78 20 L75 36 L59 33"/>'),('l','empilho','os discos, do vértice até a base','<ellipse cx="45" cy="20" rx="12" ry="4"/><ellipse cx="45" cy="42" rx="23" ry="7"/><ellipse cx="45" cy="66" rx="35" ry="10"/>'))
    C={'r':'var(--acao)','o':'var(--ourotx)','l':'var(--lar)'}
    for i,((c,t,d,p),v) in enumerate(zip(G,'rθz')):
        y=652+i*132
        o+=f'<svg style="position:absolute;left:96px;top:{y}px" width="90" height="90" viewBox="0 0 90 90" fill="none" stroke="{C[c]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'
        o+=f'<div class="eq {c}" style="left:226px;top:{y+14}px;font-size:56px">{M(mi("d")+mi(v))}</div><p class="sr" style="position:absolute;left:350px;top:{y+2}px;font-size:44px;line-height:1.1">{t}</p><p style="position:absolute;left:350px;top:{y+56}px;font-size:27px;color:var(--mudo)">{d}</p>'
    return o+cap(1082,'Parece difícil porque está escrito de uma vez. <br><em>De dentro para fora, é um passeio pelo cone.</em>',36)
def s6():
    o=topo8('De dentro','para fora.',6)
    f2=fr(sup(R)+sup(z),mn(2)+sup(h))
    L=(('r','o raio',I(mn(0),PAR)+r+D('r')+EQ+cor('r',f2)),
       ('o','o disco',I(mn(0),mn(2)+pi)+f2+D('θ')+EQ+cor('o',fr(pi+sup(R)+sup(z),sup(h)))),
       ('l','a pilha',fr(pi+sup(R),sup(h))+I(mn(0),h)+sup(z)+D('z')+EQ+fr(pi+sup(R),sup(h))+mo('·')+cor('l',fr(sup(h,mn(3)),mn(3)))))
    for i,(c,t,x) in enumerate(L):
        y=356+i*186
        o+=f'<p class="mao {c}" style="left:96px;top:{y+56}px;width:200px;font-size:40px;color:{dict(r="var(--acao)",o="var(--ourotx)",l="var(--lar)")[c]}">{t}</p>'+eq(y+14,x,58,'',300)
    o+='<svg class="art" viewBox="0 0 1080 1350"><path d="M96 934 H984" stroke="var(--ouro)" stroke-width="2"/></svg>'
    o+=eq(960,V+EQ+cor('r',T)+pi+sup(R)+h,82)
    return o+cap(1160,'<em>Aí está ele. Ninguém precisou inventar.</em>',38)
def s7():
    o=topo8('A diferença','cabe em um quadrado.',7)
    a=''.join(f'<ellipse cx="300" cy="{640-i*26}" rx="130" ry="26" fill="var(--lar)" fill-opacity=".12" stroke="var(--lar)" stroke-width="2"/>' for i in range(10))
    a+=cone(780,406,234,130,10,.2,.16,2)+'<path d="M540 380 V1060" stroke="var(--linha)" stroke-width="2"/>'
    o+=svg(a)
    for x,t,d,e,f in ((96,'o cilindro','o disco nunca muda',I(mn(0),h)+D('z')+EQ+cor('l',h),pi+sup(R)+h),(576,'o cone','o disco cresce com z²',I(mn(0),h)+sup(z)+D('z')+EQ+cor('r',fr(sup(h,mn(3)),mn(3))),cor('r',T)+pi+sup(R)+h)):
        o+=f'<div style="position:absolute;left:{x}px;top:690px;width:408px;text-align:center"><p class="sr" style="font-size:42px">{t}</p><p style="font-size:26px;color:var(--mudo);margin:6px 0 14px">{d}</p><div style="font-size:44px;white-space:nowrap;height:142px">{M(e)}</div><div style="font-size:54px;white-space:nowrap;height:130px;display:flex;align-items:center;justify-content:center">{M(f)}</div></div>'
    return o+cap(1098,'O um terço é o que sobra quando somo quadrados. <br><em>Depois de ver isso, eu não preciso mais lembrar.</em>',37)
CN=('prints/obsidian-cone-integral.png',998,1452)
def s8():
    o=topo8('Decorar serve à prova.','Entender serve a mim.',8)
    j,hh=janela((14,4,990,604),96,366,640,'Raciocínio Lógico',CN)
    o+=j+fig('Claude - 29 integral',772,356,220,4)+fig('Claude - 30 umterco',778,600,204,-4)
    y=int(366+hh+44)
    o+=f'<p class="sr" style="position:absolute;left:96px;top:{y+14}px;width:888px;font-size:40px;line-height:1.34">O Claude Code montou a demonstração e desenhou o cone. O Obsidian guarda tudo recolhido, logo abaixo da fórmula.</p>'
    return o+cap(y+218,'Na prova, uso a linha. <br><em>No estudo, abro o porquê.</em>',39)
SL={'1 Capa':s1,'2 A questão':s2,'3 Decorado':s3,'4 Os discos':s4,'5 A integral':s5,'6 A conta':s6,'7 A beleza':s7,'8 O método':s8}
def foto(t):
    nome,fn,n=t; f=f'Um terço - {nome} ({n})'; v=';'.join(f'--{k}:{x}' for k,x in PAL[n].items())
    (d/(f+'.html')).write_text(f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>{f}</title><style>:root{{{v}}}{CSS}</style><body>{fn()}</body></html>')
    p=subprocess.Popen(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--user-data-dir='+str(S/f'{nome}{n}'),'--no-first-run','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1080,1350','--screenshot='+str(d/(f+'.png')),(d/(f+'.html')).as_uri()],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL)
    try:p.wait(40)
    except subprocess.TimeoutExpired:p.kill()
with ThreadPoolExecutor(4) as ex: list(ex.map(foto,[(a,b,n) for a,b in SL.items() for n in PAL if not sys.argv[1:] or a[0] in sys.argv[1]]))
print('ok')
