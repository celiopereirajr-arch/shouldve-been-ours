# versão final das Copas de 1930 a 2002: clube (resultados + títulos nacionais e regionais) e 7 a 0
from ov6 import *
fp=[]
for l in PRATA.split('\n'):
    a=int(l[:4])
    for n in l[6:].split(', '):
        b=[i for i in J if J[i]['nasc'] and 16<=a-J[i]['nasc']<=41 and J[i]['pais'] in('Brazil','Argentina','Uruguay','Paraguay','Chile','Colombia')]
        i=acha(n,quem=b)
        if i is None:fp.append((a,n))
        else:EV[i].append((a,88. if n in OURO.get(a,[]) else 84.5,'Bola de Prata'))
print('Prata sem par',fp)
V17=dict(NEW);MB6={}
M5_={(i,y):m5(i,y) for i in cops for y in cops[i] if y<2006}
M6={(i,y):m6(i,y) for i in cops for y in cops[i] if y<2006}
for y in CO:
    if y>=2006:continue
    T={x['nome']:np.mean([M6[i,y] for i,_,_ in x['convocados']]) for x in CO[y]['selecoes']};g=np.mean(list(T.values()));k=min(1.9,4.3/np.std(list(T.values())));g0=np.mean([modelo(i,y,cops[i][y][0]) for i in EMC[y]])
    for t,v in T.items():MB6[y,t]=(k-1)*(v-g)-.6+(g0-g)
from antigas import *
DEST={};fa=[]
for q in P30.split(';'):
    n,p=q.rsplit(' ',1);i=acha(n,1930,lim=.9)
    if i is None:fa.append(n)
    else:DEST[i,1930]=78+12*(float(p)/41.6)**.45
for y,l in NIV.items():
    for q in l.split(';'):
        n,p=q.rsplit(' ',1);i=acha(n,y,lim=.9)
        if i is None:fa.append((y,n))
        else:DEST[i,y]=float(p)
print('antigas sem par',fa,len(DEST))
X={};W7={}
for i in cops:
    p=J[i]
    for y,(t,v) in cops[i].items():
        if y>=2006:continue
        b=p['nasc'] or y-26;a=y-b;x=jogo(.5*(M6[i,y]+MB6[y,t])+.5*(M5_[i,y]+MB5[y,t]));w=['modelo']
        if i in AUG:
            s=max(AUG[i]+cur(a)*(1 if a>31 else .9),min(x,AUG[i]));x=min(AUG[i],.86*s+.14*max(x,s-8));w.append('estrela')
        f,q=fonte(i,y)
        if f:
            f=jogo(f);k={1:.62,.8:.55,.6:.48,.5:.3}[q]
            if y==2002 and i not in C2 and b>=1973 and i in CMP and i not in ME:k*=.45
            if y==2002 and i not in CMP and i not in C2:k*=.75
            d=f-x
            if d<-7:d=-7+(d+7)*.35
            if d>9:d=9+(d-9)*.4
            if i in AUG and i not in C2 and y==2002:d*=.6
            x+=k*d;w.append('jogo da época')
        e=prova(i,y)
        if e:
            d=e-x;o=[z for z in EV.get(i,[]) if abs(z[0]-y)<=1];so=len(o)==1 and o[0][2] in('seleção','Bola de Prata')
            if d>0:x+=d*(.45 if so else .7);w.append('prémio')
            elif d<-4 and i in AUG:x+=max(-2,.2*(d+4))
        X[i,y]=x;W7[i,y]=w
B7={y:np.mean([rz(Z7[i,y])-X[i,y] for i in EMC[y] if (i,y) in Z7]) for y in CO if 1950<=y<2006}
for (i,y),x in X.items():
    w=W7[i,y];t=cops[i][y][0]
    if (i,y) in Z7:
        z=rz(Z7[i,y])-.8*B7[y];d=max(-12,min(12,z-x));x+=d*(.22 if i in AUG or 'prémio' in w else .33);w.append('7 a 0')
    u=[q for q in w if q not in('modelo',)]
    if not {'estrela','prémio'}&set(w):
        if y==1934 and t=='Argentina':x-=9
        l=90 if 'jogo da época' in w else 86.5 if (i,y) in Z7 and Z7[i,y]>=84 else 84.5
        if x>l:x=l+(x-l)*.42
    if y<=1950:
        e=DEST.get((i,y));est_=i in AUG or 'prémio' in w
        if e:
            d=e-x;x+=d*(.6 if d>0 else (.5 if y==1930 and not est_ else .25));w.append('destaque da época')
        else:
            l=83 if y==1930 else 85
            if x>l and not est_:x=l+(x-l)*.5
    if i in AUG:x=min(x,max(AUG[i]+1.4,DEST.get((i,y),0)))
    NEW[i,y]=clip(x)
if __name__=='__main__':
    print('viés 7a0',{y:round(v,1) for y,v in B7.items()});print(collections.Counter(q for w in W7.values() for q in w),'clube por títulos/resultados',sum(1 for i,y in X if cl(i,y)[1] or ts(i,y) is not None),'de',len(X))
    for y in CO:
        if y>2002:continue
        T=[s['nome'] for s in CO[y]['selecoes']];a={t:med(V17,y,t) for t in T};b={t:med(NEW,y,t) for t in T};print(y,'dp %.1f→%.1f média %.1f→%.1f'%(np.std(list(a.values())),np.std(list(b.values())),np.mean(list(a.values())),np.mean(list(b.values()))),[(t,round(b[t]),round(a[t])) for t in sorted(b,key=lambda t:-b[t])[:8]],'\n   ',[(J[i]['nome'],NEW[i,y]) for i in sorted(EMC[y],key=lambda i:-NEW[i,y])[:14]])
    print('mudança média',np.mean([abs(NEW[k]-V17[k]) for k in X]).round(2));print([(J[i]['nome'],y,V17[i,y],NEW[i,y],Z7.get((i,y))) for i,y in sorted(X,key=lambda k:-abs(NEW[k]-V17[k]))[:45]])
    for y,t in((1950,'Brazil'),(1950,'Uruguay'),(1970,'Brazil'),(1966,'Portugal'),(1954,'Hungary')):print(y,t,[(J[i]['nome'],V17[i,y],NEW[i,y]) for i in sorted(EMC[y],key=lambda i:-NEW[i,y]) if cops[i][y][0]==t])
    pickle.dump(NEW,open('new7.pkl','wb'))
    for t,y in(('Brazil',1970),('Hungary',1954),('Soviet Union',1966),('Czechoslovakia',1962),('Yugoslavia',1974)):print(t,y,[(CLU.get((i,y),('?',))[0],ts(i,y) and round(ts(i,y),2)) for i in EMC[y] if cops[i][y][0]==t])
