import io,contextlib,shutil,os
with contextlib.redirect_stdout(io.StringIO()):
    from ov2 import *
import re
# estrelas à mão por id (auge), só para as Copas sem notas da época
AUG={i:p['auge'] for i,p in J.items() if p.get('auge')}
cur=lambda a:-(24-a)*1.5 if a<24 else 0 if a<=31 else -(a-31)*1.5
REFM=(76.0,1.25,77.3)
def jogo(x):return REFM[2]+(x-REFM[0])*REFM[1]
def clip(x):return int(max(58,min(98,round(x))))
def deriva(a0,a1):
    s=0
    for a in range(int(a0),int(a1)):s+=1.2 if a<21 else .4 if a<24 else 0 if a<27 else -.5 if a<29 else -.85 if a<33 else -1.25
    return s
def est(i,y):
    v,q=junta(i,y)
    if v:return v
    b=J[i]['nasc'];r=EA[ME[i]]['r'] if i in ME else {}
    l=[(2000+e-1,reg(e,x)) for e,x in r.items() if 2000+e-1<y]
    if l:a,x=max(l);return x+deriva(a-b,y-b)-(5 if y-b>=34 and y-a>=1 else 0)
    return None
OLD={}
for i in cops:
    for y,(t,v) in cops[i].items():OLD[i,y]=v
NEW={}
# o modelo encosta as equipes umas às outras; devolve a elas a distância que têm nas Copas com notas da época
MB={}
for y in CO:
    if y>=2006:continue
    T={x['nome']:np.mean([modelo(i,y,x['nome']) for i,_,_ in x['convocados']]) for x in CO[y]['selecoes']};g=np.mean(list(T.values()));k=min(1.9,4.3/np.std(list(T.values())))
    for t,v in T.items():MB[y,t]=(k-1)*(v-g)-.6
for i in cops:
    p=J[i]
    for y,(t,v) in cops[i].items():
        m=modelo(i,y,t)+MB.get((y,t),0)
        if y>=2006:
            x=junta(i,y)[0]
            if not x:
                e=est(i,y);x=.6*e+.4*m if e else m-2
            NEW[i,y]=clip(jogo(x))
        else:
            x=jogo(m)
            if i in AUG:
                a=y-(p['nasc'] or y-26);s=max(AUG[i]+cur(a)*(1 if a>31 else .9),min(x,AUG[i]));x=min(AUG[i],.88*s+.12*max(x,s-8))
            NEW[i,y]=clip(x)
def med(d,y,t):
    v=sorted((d[i,y] for i in cops if y in cops[i] and cops[i][y][0]==t),reverse=True)[:14];return sum(v)/len(v)
if __name__=='__main__':
    o=np.array([OLD[k] for k in NEW]);n=np.array([NEW[k] for k in NEW]);print('todas: antes %.1f/%.1f depois %.1f/%.1f, mudança média %.1f'%(o.mean(),o.std(),n.mean(),n.std(),abs(o-n).mean()))
    for y in CO:
        T=[s['nome'] for s in CO[y]['selecoes']];a={t:med(OLD,y,t) for t in T};b={t:med(NEW,y,t) for t in T};print(y,'dp antes %.1f depois %.1f média %.1f→%.1f'%(np.std(list(a.values())),np.std(list(b.values())),np.mean(list(a.values())),np.mean(list(b.values()))),[(t,round(b[t]),round(a[t])) for t in sorted(b,key=lambda t:-b[t])[:7]])
    print('mais mudaram',[(J[i]['nome'],y,OLD[i,y],NEW[i,y]) for i,y in sorted(NEW,key=lambda k:-abs(NEW[k]-OLD[k]))[:25]])
