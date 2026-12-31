# fontes antes de 2006: CM 97/98, lista CM 01/02, clubes, Bola de Ouro, prêmios
from aplica import *
from premios import *
CLU,CS=pickle.load(open('clu.pkl','rb'))
EMC=collections.defaultdict(list)
for i in cops:
    for y in cops[i]:EMC[y].append(i)
FIX={}
def acha(n,y=None,pais=None,ano=None,lim=.84,quem=None):
    b=quem or (EMC[y] if y else [i for i in J if (not pais or J[i]['pais']==pais or nac(J[i]['pais'])==nac(pais)) and (not ano or (J[i]['nasc'] and 15<=ano-J[i]['nasc']<=42))])
    s=sorted(((sim(n,J[i]['nome'])+(.05 if nz(n)==nz(J[i]['nome']) else 0)+(.02 if i in cops else 0)+.001*len(cops.get(i,{})),i) for i in b),reverse=True)[:3]
    if not s or s[0][0]<lim:return None
    if len(s)>1 and s[1][0]>s[0][0]-.004:return None
    return s[0][1]
# ---- evidências: (ano, nota do jogo, origem)
EV=collections.defaultdict(list);falha=[]
for y,l in ALL.items():
    for n in l.split(', '):
        i=acha(n,y)
        if i is None:falha.append((y,n))
        else:EV[i].append((y,85.5,'seleção'))
for y,l in BOLA.items():
    for k,n in enumerate(l):
        i=acha(n,y)
        if i is None:falha.append(('bola',y,n))
        else:EV[i].append((y,(91,90,88.5)[k],'bola da Copa'))
for l in SA.split('\n'):
    a=int(l[:4])
    for k,q in enumerate(l[5:].split('/')):
        n,p=q.rsplit(' ',1);i=acha(n,None,p,a)
        if i is None:falha.append(('SA',a,n))
        else:EV[i].append((a,(90,88,86.5)[k],'Rei da América'))
BD=[r for r in csv.DictReader(open('bdo.csv')) if 1956<=int(r['year'])<=2003 and r['points'] not in('','0.0')];top=collections.defaultdict(float)
for r in BD:top[r['year']]=max(top[r['year']],float(r['points']))
fb=0;PN={'Soviet Union':['Soviet Union'],'West Germany':['Germany','West Germany'],'Germany':['Germany','West Germany'],'Czech Republic':['Czech Republic','Czechoslovakia'],'Northern Ireland':['Northern Ireland'],'Ireland':['Republic of Ireland']}
for r in BD:
    a=int(r['year']);i=None
    for p in PN.get(r['nationality'],[r['nationality']])+[None]:
        i=acha(r['player'],None,p,a,.9 if p else 1.0)
        if i is not None:break
    if i is None:fb+=1;continue
    s=float(r['points'])/top[r['year']];EV[i].append((a,83.5+9.5*s**.45,'Bola de Ouro'))
PICO={}
for L,b,m in((MUNDO,87.5,1705),(GUARDA,86.5,1002),(CONT,85.5,None)):
    for q in L.split(';'):
        n,p=q.rsplit(' ',1);p=float(p);g=[i for i in cops if min(cops[i])<=2002 and (L is not GUARDA or J[i]['linha']=='G') and (L is GUARDA or J[i]['linha']!='G')];i=acha(n,quem=g)
        if i is None:falha.append(('IFFHS',n));continue
        PICO[i]=max(PICO.get(i,0),b+(98-b)*(math.log(p/25)/math.log(m/25) if p>25 else 0) if m else 85.5+min(3,p/22))
print('sem par',falha,'| BdO sem par',fb,'de',len(BD))
def prova(i,y):
    b=J[i]['nasc'];v=[]
    for a,x,o in EV.get(i,[]):
        d=abs(a-y)
        if o in('seleção','bola da Copa') and d>0:x-=1
        if d<=1:v.append(x)
        elif d<=5 and b:v.append(x-.6*(d-1)+min(0,cur(y-b)-cur(a-b)) - max(0,(24-(y-b))*.6 if y<a else 0))
    if i in PICO and b:v.append(PICO[i]+cur(y-b)-1)
    return max(v) if v else None
# ---- CM 97/98
CM=json.load(open('cm98.json'));PC={'Holland':'Netherlands','Netherland':'Netherlands','Republic Of Ireland':'Republic of Ireland','Eire':'Republic of Ireland','Bielorussia':'Belarus','Bosnia':'Bosnia and Herzegovina','Macedonia':'North Macedonia','france':'France'}
bn=collections.defaultdict(list)
for k,p in enumerate(CM):bn[nac(PC.get(p['nation'],p['nation']))].append(k)
def lin(p):
    q=p['positions'];return 'G' if q['goalkeeper'] else {'sweeper':'D','defence':'D','anchor':'M','midfield':'M','support':'M','attack':'A'}[max(('sweeper','defence','anchor','midfield','support','attack'),key=lambda k:q[k])]
rk=np.array(sorted((p['ability'] for p in CM),reverse=True),float)
def regcm(v,R=rk,f=1.0):
    a=np.array([R[min(int(q*f),len(R)-1)] for q in qs])+np.arange(len(qs))*-1e-6;return float(np.interp(v,a[::-1],ref[::-1])) if v<=a[0] else float(ref[0])
def ab(k):
    p=CM[k];a,r=p['ability'],p['reputation'];return a if r<=a else .6*a+.4*r
CMP={}
for i,p in J.items():
    if not p['nasc'] or not 1956<=p['nasc']<=1983:continue
    c=CLU.get((i,1998)) or CLU.get((i,1994)) or CLU.get((i,2002));s=[]
    for k in bn.get(nac(p['pais']),[]):
        q=CM[k]
        if q['ability']<60:continue
        n=(q['firstName']+' '+q['secondName']).strip();r=max(sim(n,p['nome']),sim(q['secondName'],p['nome'])-.04 if q['secondName'] else 0)
        if r<.8 or not any(difflib.SequenceMatcher(None,a,b).ratio()>.86 for a in nz(q['secondName'] or q['firstName']) for b in nz(p['nome'])):continue
        l=lin(q)
        if (l=='G')!=(p['linha']=='G'):continue
        s.append((r+(.08 if (i,1998) in CLU and sim(q['currentClub'],CLU[i,1998][0])>.7 else 0)+(0 if l==p['linha'] else -.05 if {l,p['linha']}!={'D','A'} else -.12)+q['ability']/2500,k))
    s.sort(reverse=True)
    if s and s[0][0]>=.9 and (len(s)==1 or s[0][0]-s[1][0]>.012):CMP[i]=s[0][1]
g=collections.defaultdict(list)
for i,k in CMP.items():g[k].append(i)
for k,l in g.items():
    if len(l)>1:
        m=max(l,key=lambda i:sim(CM[k]['firstName']+' '+CM[k]['secondName'],J[i]['nome'])+.05*((i,1998) in OLD))
        for i in l:
            if i!=m and J[i].get('mesmo')!=m and J[m].get('mesmo')!=i:CMP.pop(i)
print('CM98: de',len(EMC[1998]),'em 1998',sum(i in CMP for i in EMC[1998]),'| total',len(CMP))
C2={}
for q in CM02.split(';'):
    n,p=q.rsplit(' ',1);i=acha(n,2002) or acha(n,None,None,2001,.93)
    if i is None:falha.append(('CM02',n))
    else:C2[i]=float(p)
def fonte(i,y):
    b=J[i]['nasc'] or y-26;v=[]
    if y==1998 and i in CMP:return regcm(ab(CMP[i])),1
    if y==1994 and i in CMP and 24<=y-b:return regcm(ab(CMP[i]))-deriva(1994-b,1998-b),.5
    if y==2002:
        if i in C2:return regcm(C2[i]),1
        if i in CMP:v.append((regcm(ab(CMP[i]))+deriva(1998-b,2002-b),1.))
        e=ea(i,2006) if i in ME else None
        if not e and i in ME:
            l=[(ed,reg(ed,x)) for ed,x in EA[ME[i]]['r'].items() if ed<=9]
            if l:e=min(l)[1]
        if e:v.append((e-deriva(2002-b,2006-b),1.))
        if v:return sum(a*w for a,w in v)/sum(w for _,w in v),.8 if len(v)>1 else .6
    return None,0
def cl(i,y):
    c=CLU.get((i,y))
    if not c or not c[1] or c[1] not in CS.get(y,{}):return 0,0
    t=sorted(CS[y].values(),reverse=True)[:60];return (CS[y][c[1]]-np.mean(t))/np.std(t)/2.5,1
def caps(i,y):
    c=CLU.get((i,y));return math.log1p(int(c[2])) if c and c[2].isdigit() else None
if __name__=='__main__':
    # vale a pena? erro do modelo nas Copas com notas, sem e com as fontes novas (validação por Copa)
    R=[(i,y,junta(i,y)[0]) for y in(2006,2010,2014) for i in EMC[y] if junta(i,y)[0]]
    def bdo(i,y):return max([x-83.5 for a,x,o in EV.get(i,[]) if o=='Bola de Ouro' and abs(a-y)<=1],default=0)
    for nome,fx_ in(('modelo',lambda i,y:[]),('+clube',lambda i,y:list(cl(i,y))),('+jogos',lambda i,y:[caps(i,y) or 0,caps(i,y) is not None])):
        er=[]
        for f in(2006,2010,2014):
            X=lambda F:np.array([fm(i,y,cops[i][y][0])+fx_(i,y) for i,y,_ in R if (y==f)==F],float);Y=lambda F:np.array([v for _,y,v in R if (y==f)==F])
            c=np.linalg.lstsq(X(False),Y(False),rcond=None)[0];er+=list(X(True)@c-Y(True))
        print(nome,'erro',round(float(np.std(er)),2),'n',len(er))
    print('cobertura clube',{y:round(np.mean([cl(i,y)[1] for i in EMC[y]]),2) for y in sorted(EMC) if y<=2014},'jogos',{y:round(np.mean([caps(i,y) is not None for i in EMC[y]]),2) for y in sorted(EMC) if y<=2014})
    for y in(1998,2002):
        P=[(jogo(fonte(i,y)[0]),NEW[i,y],i) for i in EMC[y] if fonte(i,y)[0]];a=np.array([p[:2] for p in P]);print(y,len(P),'de',len(EMC[y]),'corr com 1.6',np.corrcoef(a.T)[0,1].round(2),'médias',a.mean(0).round(1),'dp',a.std(0).round(1));P.sort(key=lambda p:p[0]-p[1])
        f=lambda q:[(J[i]['nome'],round(a),b,(CM[CMP[i]]['firstName']+' '+CM[CMP[i]]['secondName']+' '+CM[CMP[i]]['currentClub']) if i in CMP else '-') for a,b,i in q];print(' desce',f(P[:22]));print(' sobe',f(P[-22:]))
    D=[]
    for y in range(1930,2003,4):
        for i in EMC.get(y,[]):
            p=prova(i,y)
            if p:D.append((p-NEW[i,y],J[i]['nome'],y,round(p),NEW[i,y]))
    D.sort();print('provas',len(D),'desvio médio',np.mean([d[0] for d in D]).round(2),'\nprova<',[d[1:] for d in D[:25]],'\nprova>',[d[1:] for d in D[-60:]])
    print('à mão >=88 sem prova',[(J[i]['nome'],AUG[i],sorted(cops[i])) for i in AUG if i in cops and AUG[i]>=88 and max(cops[i])<=2002 and not EV.get(i) and i not in PICO])
