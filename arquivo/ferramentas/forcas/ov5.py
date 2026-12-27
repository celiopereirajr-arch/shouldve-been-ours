# junta tudo para as Copas de 1930 a 2002
from ov4 import *
R=[(i,y,junta(i,y)[0]) for y in(2006,2010,2014) for i in EMC[y] if junta(i,y)[0]]
def fx5(i,y,c=True,k=True):
    a,b=cl(i,y);q=caps(i,y);E=zE(y,cops[i][y][0]);return fm(i,y,cops[i][y][0])+([a*b,b,b*E] if c else [])+([q or 0,1] if k and q is not None else [0,0] if k else [])
def ajusta(c,k,y0=None):
    S=[r for r in R if r[1]!=y0];return np.linalg.lstsq(np.array([fx5(i,y,c,k) for i,y,_ in S],float),np.array([v for *_,v in S]),rcond=None)[0]
co5={(c,k):ajusta(c,k) for c in(0,1) for k in(0,1)}
def m5(i,y,co=None):
    c=cl(i,y)[1];k=caps(i,y) is not None;return float(np.dot(fx5(i,y,c,k),co5[c,int(k)]))
if __name__=='__main__':
    for c,k in((0,0),(1,0),(0,1),(1,1)):
        er=[]
        for f in(2006,2010,2014):
            w=ajusta(c,k,f);er+=[float(np.dot(fx5(i,y,c,k),w))-v for i,y,v in R if y==f]
        print('clube',c,'jogos',k,'erro',round(float(np.std(er)),2))
V16=dict(NEW);MB5={}
for y in CO:
    if y>=2006:continue
    T={x['nome']:np.mean([m5(i,y) for i,_,_ in x['convocados']]) for x in CO[y]['selecoes']};g=np.mean(list(T.values()));k=min(1.9,4.3/np.std(list(T.values())))
    g0=np.mean([modelo(i,y,cops[i][y][0]) for i in EMC[y]])
    for t,v in T.items():MB5[y,t]=(k-1)*(v-g)-.6+(g0-g)
PQ={}
for i in cops:
    p=J[i]
    for y,(t,v) in cops[i].items():
        if y>=2006:continue
        b=p['nasc'] or y-26;a=y-b;x=jogo(m5(i,y)+MB5[y,t]);w=['modelo']
        if i in AUG:
            s=max(AUG[i]+cur(a)*(1 if a>31 else .9),min(x,AUG[i]));x=min(AUG[i],.86*s+.14*max(x,s-8));w.append('estrela')
        f,q=fonte(i,y)
        if f:
            f=jogo(f);k={1:.62,.8:.55,.6:.48,.5:.3}[q]
            if y==2002 and i not in C2 and b>=1973 and i in CMP and not(i in ME):k*=.45
            if y==2002 and i not in CMP and i not in C2:k*=.75
            d=f-x
            if d<-7:d=-7+(d+7)*.35
            if d>9:d=9+(d-9)*.4
            if i in AUG and i not in C2 and y==2002:d*=.6
            x+=k*d;w.append('jogo da época')
        e=prova(i,y)
        if e:
            d=e-x;o=[z for z in EV.get(i,[]) if abs(z[0]-y)<=1];so=len(o)==1 and o[0][2]=='seleção'
            if d>0:x+=d*(.45 if so else .7);w.append('prémio')
            elif d<-4 and i in AUG:x+=max(-2,.2*(d+4))
        if w==['modelo'] or (w==['modelo','jogo da época'] and x>90):
            # sem estrela nem prémio conhecido não passa à frente dos craques; a Argentina de 1934 levou só amadores
            if y==1934 and t=='Argentina':x-=9
            l=84.5 if w==['modelo'] else 90
            if x>l:x=l+(x-l)*.42
        NEW[i,y]=clip(x);PQ[i,y]=w
if __name__=='__main__':
    print(collections.Counter(tuple(w) for w in PQ.values()))
    for y in CO:
        if y>2002:continue
        T=[s['nome'] for s in CO[y]['selecoes']];a={t:med(V16,y,t) for t in T};b={t:med(NEW,y,t) for t in T};L=[NEW[i,y] for i in EMC[y]];print(y,'dp %.1f→%.1f média %.1f→%.1f'%(np.std(list(a.values())),np.std(list(b.values())),np.mean(list(a.values())),np.mean(list(b.values()))),[(t,round(b[t]),round(a[t])) for t in sorted(b,key=lambda t:-b[t])[:8]],'\n   top',[(J[i]['nome'],NEW[i,y]) for i in sorted(EMC[y],key=lambda i:-NEW[i,y])[:16]])
    D=sorted((k for k in PQ),key=lambda k:-abs(NEW[k]-V16[k]));print('mudança média',np.mean([abs(NEW[k]-V16[k]) for k in PQ]).round(2));print([(J[i]['nome'],y,V16[i,y],NEW[i,y]) for i,y in D[:70]])
    for y,t in((1998,'Brazil'),(2002,'Brazil'),(2002,'Portugal'),(2002,'France'),(1966,'Portugal'),(1982,'Brazil'),(1954,'Hungary'),(1974,'Netherlands')):print(y,t,[(J[i]['nome'],V16[i,y],NEW[i,y]) for i in sorted(EMC[y],key=lambda i:-NEW[i,y]) if cops[i][y][0]==t])
