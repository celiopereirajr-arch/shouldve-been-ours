import json,re,os
J='jornais/';D='/home/claude/shouldve-been-ours/dados/'
CH=['Convocação','Edição da manhã','Foto do nosso enviado especial','Telegrammas','Notícias','agora mesmo','voltam da Copa de {1}','volta da Copa de {1}','vão à primeira Copa','vai à primeira Copa','estão de volta, depois de ficarem fora em {1}','está de volta, depois de ficar fora em {1}','já foram à Copa por outra seleção','já foi à Copa por outra seleção','{n1} vai para a {2}ª Copa.','Os convocados','A seleção não ia a uma Copa desde {1}.','O treinador trocou o grupo inteiro.','{1}: a primeira Copa','Os players']
s=open('/home/claude/copa/g/index.html').read()
V=json.loads(re.sub(r'([{,])(\d{4}):',r'\1"\2":',re.search(r'const VESP=(\{.*?\]\})',s).group(1)))
MAR={'fr':['Quinze dias de mar até Montevidéo','A delegação atravessa o Atlantico no «Conte Verde», e os players fazem gymnastica no convés.'],'sh':['O seleccionado embarca em Marselha','Segue no vapor «Florida», longe das outras delegações da Europa.']}
TELE=['Italia, Hespanha, Allemanha e Inglaterra não mandam quadros ao certamen.','A FIFA offerece uma taça ao vencedor.']
P={};mk=lambda t:sorted(re.findall(r'\{\w+\}',t))
BASE={'fr':'fr','esC':'es','esM':'es','esE':'es','enG':'en','enU':'en','deD':'de'}
TAG={'esE':'es-ES','es':'es-AR','esC':'es-CL','esM':'es-MX','enG':'en-GB','enU':'en-US','deD':'de','ptP':'pt-PT','ptA':'pt-AO','sh':'sr-Latn','sr':'sr-Cyrl','no':'nb','zh':'zh-Hans','bs':'bs'}
IDI={f[:2] for f in os.listdir('idiomas') if re.fullmatch(r'..\.txt',f)}
for arq in 'ab':
  cur=None
  for l in open(J+arq+'.txt').read().split('\n'):
    if not l:continue
    if l[0]=='=':
        c=l[1:];b=BASE.get(c) or (c if arq=='a' else None);assert not b or b in IDI,(c,b);cur=P[c]=dict(t=TAG.get(c,c),f={},e=[]);
        if b:cur['b']=b
        continue
    x=l.split('|');k=x[0];x=x[1:]
    if k=='M':cur['m']=x[0]
    elif k=='C':
        assert len(x)==20,(c,len(x))
        for a,b_ in zip(CH,x):
            if b_=='-':continue
            assert set(mk(b_))<=set(mk(a)),(c,a,b_);cur['f'][a]=b_
    elif k=='W':
        o=MAR[c] if x[0]=='1930' else V[x[0]];assert len(x)==3,(c,x);cur['f'][o[0]]=x[1];cur['f'][o[1]]=x[2]
    elif k=='R':cur['f'].update(zip(['{n1}: recorde de Copas','{n1} chega à {2}ª Copa. Ninguém foi a tantas pelo país.'],x))
    elif k=='G':cur['f'].update({a:b for a,b in zip(['Doze anos sem Copa', 'A guerra levou os torneios de 1942 e 1946, e uma geração inteira ficou sem jogar.', 'De volta depois de {1} anos'],x) if b!='--'})
    elif k=='S':cur['f'][x[0]]=x[1]
    elif k=='A':cur['A']=x
    elif k=='I':cur['f']['Inglaterra']=x[0]
    elif k=='T':cur['f'].update(zip(TELE,x))
    elif k=='E':
        assert len(x) in(4,10),(c,len(x),x[:2]);r=x[2:4];q=[x[2:4],x[4:6],x[6:8],x[8:10]] if len(x)==10 else [r]*4
        cur['e'].append([int(x[0]),x[1],*q])
for q in P.values():
    if 'A' in q:q['f'].update(zip(CH[1:4],q.pop('A')))
    for a in CH[6:15]+['Convocação']:q['f'].pop(a,None)
L=dict(zip(*[iter('аaбbвvгgдdђđеeжžзzиiјjкkлlмmнnоoпpрrсsтtћćуuфfхhцcчčшš')]*2));L={v:k for k,v in L.items()}
def cir(t):
    if isinstance(t,list):return[cir(x) if not isinstance(x,int) else x for x in t]
    def w(m):
        z=m.group(0)
        if z[0]=='{' or z in('VAR','FIFA'):return z
        for a,b in(('lj','љ'),('nj','њ'),('dž','џ')):z=z.replace(a,b).replace(a.capitalize(),b.upper())
        return''.join(L.get(q) or (L[q.lower()].upper() if q.lower() in L else q) for q in z)
    return re.sub(r'\{\w+\}|\w+',w,t)
a=P['sh'];P['sr']=dict(t='sr-Cyrl',m=cir(a['m']),f={k:cir(v) for k,v in a['f'].items()},e=cir([e for e in a['e'] if e[0]>1998]))
# americano: o resto do inglês com game e roster
en=json.load(open(D+'idiomas/en.json'));KS=CH[1:6]+CH[15:]+[t for v in V.values() for t in v]
for k in KS:
    if k in en:
        t=en[k];n=re.sub(r'\bmatches\b','games',re.sub(r'\bmatch\b','game',t)).replace('The squad','The roster')
        if n!=t:P['enU']['f'][k]=n
# indonésio de 1938: a ortografia de van Ophuijsen
VO={'ny':'nj','sy':'sj','kh':'ch','c':'tj','j':'dj','y':'j','u':'oe'}
def velho(t):
    if isinstance(t,list):return[velho(x) if not isinstance(x,int) else x for x in t]
    def w(m):
        z=m.group(0)
        if z[0]=='{' or z in('Conte','Verde','Biancamano','Gagliano','Netto','Arlanza','FIFA','Montevideo','Soeara'):return z
        return re.sub('ny|sy|kh|c|j|y|u',lambda q:(lambda v:v.capitalize() if q[0][0].isupper() else v)(VO[q[0].lower()]),z,flags=re.I)
    return re.sub(r'\{\w+\}|\w+',w,t)
idd=json.load(open(D+'idiomas/id.json'));W38=CH[1:6]+CH[15:]+V['1938']
P['id']['f']={k:velho(idd[k]) for k in W38 if k in idd};P['id']['e']=[velho(e) for e in P['id']['e']]
PA={'Brazil':[[1930,'pt','Brasil']]}
for l in open(J+'nomes.txt').read().strip().split('\n'):
    n,c,nm=l.split('|');cs=[x.split(':') if ':' in x else['1930',x] for x in c.split(';')];ns=[x.split(':') if ':' in x else['1930',x] for x in nm.split(';')]
    PA[n]=[[int(a),b,cir(q) if b=='sr' else velho(q) if b=='id' else q] for(a,b),(_,q) in zip(cs,ns)]
    for _,b in cs:assert b in P,b
LO={}
for l in open(J+'locais.txt').read().strip().split('\n'):
    x=l.split('|');LO.setdefault(x[0],{})[x[1]]=x[2:]
# cada seleção tem que ter a notícia de cada Copa que jogou, na língua dela
import glob
part={}
for f in glob.glob(D+'copas/*.json'):
    y=int(os.path.basename(f)[:4])
    for g in json.load(open(f))['grupos']+[{'times':[t for j in json.load(open(f))['jogos'] for t in j['times']]}]:
        for t in g['times']:part.setdefault(t,set()).add(y)
for n,ys in sorted(part.items()):
    if n=='Brazil':continue
    if n not in PA:print('SEM PAIS',n);continue
    for y in sorted(ys):
        c=[q for q in PA[n] if q[0]<=y][-1][1];p=P[c]
        if y>1930 and 'b' not in p and V[str(y)][0] not in p['f'] and not LO.get(n,{}).get(str(y)):print('falta',n,y,c)
        if y>1930 and 'b' not in p and V[str(y)][1] not in p['f'] and not LO.get(n,{}).get(str(y)):print('falta t',n,y)
        if y<2018 and 'm' not in p:print('sem nome de jornal',n,y,c)
        if y<2014 and 'Edição da manhã' not in p['f'] and 'b' not in p:print('falta papel',n,y,c)
        if not[e for e in p['e'] if e[0]>=y]:print('sem voz',n,y)
json.dump({'q':P,'p':PA,'l':LO},open(D+'jornais.json','w'),ensure_ascii=False,indent=0)
print(len(P),'edições',len(PA),'países',P['id']['e'][0][2],PA['Dutch East Indies'],P['sr']['e'][-1][1],PA['Serbia'])
