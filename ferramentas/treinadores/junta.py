# Junta tudo num só arquivo para o jogo: dados/treinadores/opcoes.json, textos-en.json, reais.json e fim.json
import json,re
L=lambda f:[x for x in open(f).read().split('\n') if x and x[0]!='#']
R='/home/claude/shouldve-been-ours/dados/';D=R+'treinadores/'
AP=dict(l.split('|') for l in L('apelidos.txt'));c=lambda n:AP.get(n,n)
P=json.load(open(R+'paises.json'));inv={v['nome']:k for k,v in P.items()}
g=json.load(open('1970.json'));b=json.load(open('/tmp/rascunho.json'))
pt=L('textos_pt.txt');en=L('en1.txt')+L('en2.txt')
p7=sorted({q[4] for t in g for q in g[t]}-set(pt));e7=L('en70.txt');assert len(pt)==len(en) and len(p7)==len(e7)
EN=dict(zip(pt+p7,en+e7));EN|={'Bicampeão da Europa com o Nottingham Forest.':'Two-time European champion with Nottingham Forest.','Campeão com o Bayern e com o Borussia Mönchengladbach.':'Champion with Bayern and with Borussia Mönchengladbach.','Faz milagre com time pequeno na Ucrânia.':'Works miracles with a small team in Ukraine.'}
b['1970']={inv[t]:[[q[0],q[2],re.sub(r'^desde ','',q[3]) if re.search(r'\d',q[3]) and 'anos' not in q[3] else '',q[4]] for q in l] for t,l in g.items()}
r=json.load(open(D+'reais.json'));r={y:{t:list(dict.fromkeys(c(n) for n in v)) for t,v in q.items()} for y,q in r.items()}
# outras línguas: xx1.txt + xx2.txt na ordem de textos_pt.txt e xx70.txt para 1970 e os três últimos
import os
EX=['Bicampeão da Europa com o Nottingham Forest.','Campeão com o Bayern e com o Borussia Mönchengladbach.','Faz milagre com time pequeno na Ucrânia.'];TR={'en':EN}
for g2 in 'es fr it de nl pl cs hu ro ru ar ja zh hi id'.split():
    if os.path.exists(g2+'70.txt'):
        v=L(g2+'1.txt')+L(g2+'2.txt')+L(g2+'70.txt');assert len(v)==len(pt+p7+EX),(g2,len(v));TR[g2]=dict(zip(pt+p7+EX,v))
sp=lambda t:len(re.split(r'(?<=[.!?。！？।؟])\s*(?=\S)',t))
O={};falta=set();fim={}
def ate(n,y):fim[n]=max(fim.get(n,0),y)
for y in sorted(b):
    for t in b[y]:
        s=[];o=[]
        for n,k,p,x in b[y][t]:
            n=c(n)
            if n in s:continue
            s.append(n)
            if x not in EN:falta.add(x)
            o.append({'nome':n,'periodo':p,'texto':x});ate(n,int(y))
        o.sort(key=lambda q:q['nome']);O.setdefault(y,{})[t]=o
        if len(o)<3:print('poucos',y,t,s)
        if not any(n in s for n in r[y][t]):print('sem o real',y,t,r[y][t],s)
for y in r:
    for t in r[y]:
        for n in r[y][t]:ate(n,int(y))
for l in L('listas.txt'):
    if '|' in l:
        n,a,z=l.split('|')
        if c(n) in fim:ate(c(n),int(z))
from mortes import MORTE
F=dict(l.split('|')[:2] for l in L('fim.txt'))
for n in F:
    if n not in fim:print('nome solto',n)
    else:ate(n,int(F[n]))
for n,y in MORTE.items():
    if c(n) in fim and fim[c(n)]>y:print('corta',n,fim[c(n)],y);fim[c(n)]=y
w=lambda f,o:open(D+f,'w').write(json.dumps(o,ensure_ascii=False,indent=1)+'\n')
w('opcoes.json',O);w('reais.json',dict(sorted(r.items())));w('fim.json',dict(sorted(fim.items())))
us={q['texto'] for y in O for t in O[y] for q in O[y][t]};[w(f'textos-{k}.json',{x:v[x] for x in sorted(us)}) for k,v in TR.items()]
print(len(fim),'técnicos',len(us),'textos; línguas',list(TR),'; sem inglês:',falta)
