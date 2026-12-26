"""Carrossel "Evolução" (feed 4:5, 1080x1350, sete slides): a média caiu em dezembro porque entraram cinco matérias; nas antigas, subiu.
Uso: python3 evolucao-carrossel.py [números dos slides]  →  "Evolução - <n> <slide> (claro|escuro).png"
Paleta, fontes, figurinhas e fotografia vêm do exatas-carrossel.py.
Fatos: Questoes/Diario/*.md até 25/12/2026 (total e acertos). Set 2577 a 71,6%; out 1789 a 75,0%; nov 4124 a 78,1%; dez 3002 a 74,9%.
Dezembro: matérias novas (LTF, Aduaneira, Comércio Internacional, Previdenciário e Inglês, todas a partir de 07/12) 802/1182 = 67,9%; as demais 1447/1820 = 79,5%.
Foco na RFB desde 05/12/2026 (RFB/RFB.md). Disciplinas: RFB, Edital 1/2026, item 9.6.4 (15); PF, Edital 1/2025, Cargo 1, Delegado (13);
TRF1, Edital 1/2024, Analista Judiciário, Área Judiciária, Anexo de conteúdo (12). As famílias são agrupamento nosso."""
import pathlib
_v=pathlib.Path(__file__).resolve().parent
_x=(_v/'exatas-carrossel.py').read_text()
exec(_x.split('\nTM=')[0])
TM='a evolução'; N=7
def tp(t1,t2,n): return topo(TM,t1,t2,n,N)
def tx(x,y,t,fs=30,c='var(--texto)',a='middle',it=False): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="NY,Georgia,serif" {"font-style=\'italic\'" if it else ""} font-size="{fs}" fill="{c}">{t}</text>'
def pt(x,y,c,r=10): return f'<circle cx="{x}" cy="{y:.0f}" r="{r}" fill="{c}" stroke="var(--fundo)" stroke-width="4"/>'
MES=(('setembro',2577,71.6),('outubro',1789,75.0),('novembro',4124,78.1),('dezembro',3002,74.9))
def pc(v): return f'{v:.1f}'.replace('.',',')+'%'
def e1():
    X=(110,390,670,950); Y=lambda v:830-(v-71.6)*66
    P=[(x,Y(v)) for x,(_,_,v) in zip(X,MES)]
    a=f'<path d="M{P[2][0]} {P[2][1]:.0f} L{P[3][0]} {P[3][1]:.0f}" stroke="var(--lar)" stroke-width="4" stroke-dasharray="3 12" stroke-linecap="round"/>'+pt(*P[3],'var(--lar)',12)
    a+='<path d="'+' '.join(f'{"M" if i==0 else "L"}{x} {y:.0f}' for i,(x,y) in enumerate(P[:3]+[(950,Y(79.5))]))+'" fill="none" stroke="var(--acao)" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    a+=''.join(pt(x,y,'var(--ouro)',13) for x,y in P[:3]+[(950,Y(79.5))])
    return svg(a)+fig('Claude - 33 crescendo',150,270,250,-4)+capa(TM,'A média caiu.','O conhecimento, não.',1010)
def e2():
    o=tp('Três meses subindo.','Dezembro desceu.',2); a=''; pts=[]
    for i,(m,q,v) in enumerate(MES):
        x=204+i*224; h=q/4124*300; y=960-h
        a+=f'<rect x="{x-74}" y="{y:.0f}" width="148" height="{h:.0f}" rx="8" fill="var(--mudo)" opacity=".16"/>'+tx(x,944,f'{q:,}'.replace(',','.'),28,'var(--mudo)')+tx(x,1004,m,28,'var(--mudo)')
        pts.append((x,620-(v-71.6)*28))
    a+='<path d="M96 960 H984" stroke="var(--linha)" stroke-width="2"/><path d="'+' '.join(f'{"M" if i==0 else "L"}{x} {y:.0f}' for i,(x,y) in enumerate(pts))+'" fill="none" stroke="var(--acao)" stroke-width="5" stroke-linejoin="round"/>'
    for i,((x,y),(_,_,v)) in enumerate(zip(pts,MES)): a+=pt(x,y,'var(--lar)' if i==3 else 'var(--ouro)',12)+tx(x,y-30,pc(v),40,'var(--lar)' if i==3 else 'var(--texto)')
    return o+svg(a)+'<p class="mini" style="position:absolute;left:96px;top:350px">acerto por mês · barras: questões</p>'+cap(1064,'São 11.492 questões desde setembro. <br><em>Olhar só a última linha contaria a história errada.</em>',37)
NOVAS=('Comércio Internacional','Legislação Aduaneira','Legislação Tributária Federal','Direito Previdenciário','Língua Inglesa')
def e3():
    o=tp('Troquei de prova.','Entraram cinco matérias.',3)
    o+='<p class="sr" style="position:absolute;left:96px;top:352px;width:888px;font-size:33px;line-height:1.34;color:var(--mudo)">Em 5 de dezembro, o foco saiu da SEFAZ-RS e foi para a Receita Federal. Abri a média do mês em duas partes:</p>'
    for x,w,c,v,t,q in ((96,534,'var(--acao)','79,5%','o que eu já estudava','1.820 questões'),(642,342,'var(--lar)','67,9%','o que chegou agora','1.182 questões')):
        o+=f'<div class="cx" style="left:{x}px;top:478px;width:{w}px;height:264px;border-top:7px solid {c};padding:34px 30px"><p class="sr" style="font-size:78px;line-height:1;color:{c}">{v}</p><p class="sr" style="font-size:31px;margin-top:22px;white-space:nowrap">{t}</p><p style="font-size:25px;color:var(--mudo);margin-top:8px">{q}</p></div>'
    o+='<p class="mini" style="position:absolute;left:96px;top:784px">as cinco novas</p><div style="position:absolute;left:96px;top:822px;width:888px;display:flex;flex-wrap:wrap;gap:14px">'+''.join(f'<span class="sr" style="font-size:30px;padding:11px 24px 13px;border:1.5px solid var(--lar);border-radius:40px;white-space:nowrap">{n}</span>' for n in NOVAS)+'</div>'
    return o+cap(1068,'No que eu já conhecia, subi: em novembro era 78,1%. <br><em>A média desceu porque a prova ficou maior.</em>',35)
def e4():
    o=tp('Cada ponto novo','custa mais que o anterior.',4)
    V=(('setembro',71.6),('outubro',75.0),('novembro',78.1),('dezembro',79.5)); k=50; base=900; a=''
    for i,(m,v) in enumerate(V):
        x=96+i*222; y=base-60-(v-71.6)*k
        a+=f'<rect x="{x}" y="{y:.0f}" width="222" height="{base-y:.0f}" fill="var(--acao)" opacity="{.10+i*.05}"/><path d="M{x} {y:.0f} h222" stroke="var(--acao)" stroke-width="5"/>'
        a+=tx(x+111,base+42,m,27,'var(--mudo)')+tx(x+111,y+44,pc(v),34)
        if i:
            py=base-60-(V[i-1][1]-71.6)*k; a+=f'<path d="M{x} {py:.0f} V{y:.0f}" stroke="var(--ouro)" stroke-width="7"/>'+tx(x-16,(py+y)/2+(11 if i<3 else -12),'+'+f'{v-V[i-1][1]:.1f}'.replace('.',','),42,'var(--ourotx)','end',True)
    o+=svg(a)+'<p class="mini" style="position:absolute;left:96px;top:352px">só as matérias que eu já estudava</p>'+fig('Claude - 31 processo',112,420,214,-3)
    return o+f'<p class="sr" style="position:absolute;left:96px;top:982px;width:888px;font-size:34px;line-height:1.34">É o ganho marginal. No começo, uma regra aprendida resolve muita questão. Depois sobra a exceção, e ela aparece menos.</p>'+cap(1130,'<em>O passo encolhe porque o chão já subiu.</em>',38)
FAM=(('direito','var(--acao)',('Constitucional','Administrativo','Tributário','Previdenciário','Legislação Tributária','Legislação Aduaneira')),
     ('contas','var(--lar)',('Contabilidade Geral e Avançada','Auditoria')),
     ('números e dados','var(--ouro)',('Raciocínio Lógico e Estatística','Fluência em Dados')),
     ('economia e gestão','var(--azul)',('Economia e Finanças Públicas','Comércio Internacional','Administração Geral e Pública')),
     ('línguas','var(--mudo)',('Português','Inglês')))
PAL['claro']['azul']='#2E7F92'; PAL['escuro']['azul']='#6CC3D3'
def e5():
    o=tp('Quinze disciplinas.','Uma prova só.',5); y=356
    for n,c,L in FAM:
        o+=f'<div style="position:absolute;left:96px;top:{y}px;width:888px;display:flex"><p class="sr" style="width:200px;flex:none;font-size:27px;font-style:italic;color:{c.replace('--ouro)','--ourotx)')};padding-top:8px">{n}</p><div style="display:flex;flex-wrap:wrap;gap:12px 10px">'+''.join(f'<span style="font-size:24px;padding:11px 18px;border:1.5px solid {c};border-radius:12px;background:var(--papel);white-space:nowrap">{l}</span>' for l in L)+'</div></div>'
        y+={6:222,2:88,3:152}[len(L)]
    return o+fig('Claude - 32 pilha',766,812,212,3)+cap(1076,'De manhã, crase e estatística. <br><em>À tarde, balanço, tributo e alfândega.</em>',40)
def e6():
    o=tp('Todo concurso é difícil.','O fiscal muda de idioma.',6)
    C={'d':'var(--acao)','c':'var(--lar)','n':'var(--ouro)','e':'var(--azul)','l':'var(--mudo)','o':'none'}
    R=(('Delegado da Polícia Federal','edital de 2025','13 disciplinas','d'*12+'o'),('Analista Judiciário, TRF1','área judiciária, edital de 2024','12 disciplinas','d'*9+'lno'),('Auditor-Fiscal da Receita','edital de 2026','15 disciplinas','d'*6+'cc'+'nn'+'eee'+'ll'))
    a=''
    for i,(t,s,q,b) in enumerate(R):
        y=366+i*206; u=i==2
        if u: o+=f'<div class="cx" style="left:72px;top:{y-22}px;width:936px;height:196px;border:2px solid var(--ouro)"></div>'
        o+=f'<p class="sr" style="position:absolute;left:96px;top:{y}px;font-size:38px">{t}</p><p style="position:absolute;left:96px;top:{y+50}px;font-size:23px;color:var(--mudo)">{s}</p><p class="sr" style="position:absolute;right:96px;top:{y+4}px;font-size:32px;color:var(--mudo)">{q}</p>'
        for j,k in enumerate(b): a+=f'<rect x="{96+j*59.6:.0f}" y="{y+98}" width="50" height="50" rx="11" fill="{C[k]}" {"stroke=\'var(--mudo)\' stroke-width=\'2.5\'" if k=="o" else ""}/>'
    o+=svg(a).replace('class="art"','class="art" style="z-index:2"')
    L=(('direito','d'),('contas','c'),('números e dados','n'),('economia e gestão','e'),('línguas','l'),('outra','o'))
    o+='<div style="position:absolute;left:96px;top:984px;width:888px;display:flex;justify-content:space-between">'+''.join(f'<span style="font-size:22px;color:var(--mudo);white-space:nowrap"><i style="display:inline-block;width:17px;height:17px;border-radius:5px;margin-right:9px;vertical-align:-2px;{"border:2px solid var(--mudo)" if k=="o" else f"background:{C[k]}"}"></i>{n}</span>' for n,k in L)+'</div>'
    return o+cap(1060,'Lá, uma matéria costuma ajudar a outra. Aqui, saio de uma lei e entro num balanço, numa regressão, num câmbio. <em>O cansaço está na troca.</em>',34)
def e7():
    o=tp('Confiar no processo','não é fechar os olhos.',7)
    a='<path d="M118 420 V880" stroke="var(--ouro)" stroke-width="2.5"/>'
    for i,(t,d) in enumerate((('Medir.','cada questão entra no cofre, com acerto e erro'),('Separar.','o que caiu, e o que só acabou de chegar'),('Voltar amanhã.','a fila da revisão já sabe por onde'))):
        y=392+i*184; a+=pt(118,y+34,'var(--acao)' if i==2 else 'var(--ouro)',14)
        o+=f'<p class="sr" style="position:absolute;left:172px;top:{y}px;font-size:58px;line-height:1.1{";color:var(--acao)" if i==2 else ""}">{t}</p><p style="position:absolute;left:172px;top:{y+76}px;font-size:28px;color:var(--mudo)">{d}</p>'
    return o+svg(a)+fig('Claude - 12 escada',778,350,214)+fig('8 foco',790,690,200)+cap(972,'Em setembro, eu errava 28 em cada 100. Hoje, no que já estudava, erro 20. As cinco novas começam agora a subir a mesma escada.',36)+'<p class="mao" style="left:96px;top:1136px;width:888px;font-size:40px">Um pouco por dia.</p>'
SL={'1 Capa':e1,'2 Quatro meses':e2,'3 O que entrou':e3,'4 Ganho marginal':e4,'5 Quinze':e5,'6 Outras carreiras':e6,'7 O processo':e7}
exec('def foto('+_x.split('\ndef foto(')[1].replace('Um terço - ','Evolução - ').replace("a[0] in sys.argv[1]","a[0] in ''.join(sys.argv[1:])"))
