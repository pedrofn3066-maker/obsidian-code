"""Cena do papel de parede vivo do MacBook. Reaproveita o desenho do wallpaper.py (mesma semente, mesma composição),
com mais profundidade: névoa discreta, estrelas de tamanhos diferentes e o NEXUS alinhado ao cristal.
Grava ../Wallpaper MacBook vivo (tema).png (fundo, serve também de papel de parede parado) e cena.json (nós e ligações
que o NexusVivo.swift acende). Uso: python3 cena.py"""
import json,re,pathlib,math,collections
_a=pathlib.Path(__file__).resolve().parent; __file__=str(_a.parent/'wallpaper.py')
exec((_a.parent/'wallpaper.py').read_text().split('\nfor tema in TEMA:')[0])
W,H,CX,CY,TAM,RR=1728,1117,640,540,330,300
g=grafo(W,H,CX,CY,RR,11,60); corpo,anel=g.split('</g><g opacity=".55">')
F=r'(-?[\d.]+)'
nos=[]; idx={}
def no(x,y,r,o,t):
    k=(x,y)
    if k not in idx: idx[k]=len(nos); nos.append([float(x),float(y),float(r),int(o),t])
    return idx[k]
for x,y,r,c in re.findall(rf'<circle cx="{F}" cy="{F}" r="{F}" fill="var\(--(\w+)\)"',corpo): no(x,y,r,c=='ouro','g')
lig=sorted({tuple(sorted((idx[(a,b)],idx[(c,e)]))) for a,b,c,e in re.findall(rf'<line x1="{F}" y1="{F}" x2="{F}" y2="{F}"',corpo)})
for x,y,r,c in re.findall(rf'<circle cx="{F}" cy="{F}" r="{F}" fill="var\(--(\w+)\)"',anel): no(x,y,r,c=='ouro','a')
s=TAM/320; T=lambda p:(f'{CX+(p[0]-204)*s:.2f}',f'{CY+(p[1]-202)*s:.2f}')
cr={k:no(*T(p),7,0,'c') for k,p in V.items()}; cr['c']=no(*T(C),11,1,'c')
lig+=[(cr[a],cr[b]) for a,b in E]
json.dump(dict(w=W,h=H,nos=nos,ligacoes=lig),open(_a/'cena.json','w'))
grau=collections.Counter(i for l in lig for i in l)
brilhos=''.join(f'<circle cx="{x}" cy="{y}" r="{r*5}" fill="url(#{"go" if o else "gl"})"/><circle cx="{x}" cy="{y}" r="{r*1.15}" fill="var(--{"ouro" if o else "no"})" opacity=".75"/>'
    for i,(x,y,r,o,t) in enumerate(nos) if t=='g' and (grau[i]>=4 or o))
for tema,nev in (('escuro',('rgba(111,59,208,.20)','rgba(191,166,250,.09)','rgba(216,182,92,.055)')),('claro',('rgba(111,59,208,.075)','rgba(191,166,250,.13)','rgba(201,164,76,.10)'))):
    TEMA[tema]['grafo']={'escuro':.32,'claro':.30}[tema]
    h=pagina(W,H,CX,CY,TAM,RR,11,60,CY+RR+44,tema)
    h=h.replace('</style>',f'p{{right:auto!important;left:0!important;width:{2*CX}px;text-indent:.6em}}.nev{{position:absolute;inset:0;background:radial-gradient(ellipse 760px 420px at 1330px 330px,{nev[0]},transparent 72%),radial-gradient(ellipse 620px 380px at 1060px 860px,{nev[1]},transparent 72%),radial-gradient(ellipse 520px 330px at 1560px 930px,{nev[2]},transparent 72%)}}</style><div class="nev"></div>',1)
    gr=lambda i,c,o:f'<radialGradient id="{i}"><stop offset="0" stop-color="{c}" stop-opacity="{o}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
    h=h.replace('</defs>',gr('gl',TEMA[tema]['no'],.34)+gr('go',TEMA[tema]['ouro'],.45)+'</defs>',1).replace('</svg><p>',brilhos+'</svg><p>',1)
    shot(h,f'Wallpaper MacBook vivo ({tema}).png',W,H)
print(len(nos),'nós',len(lig),'ligações')
