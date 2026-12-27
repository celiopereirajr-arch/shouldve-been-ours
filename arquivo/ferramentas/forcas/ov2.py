import pickle,csv,collections,math,json,bisect
import numpy as np
from ov1 import *
ME,MT=pickle.load(open('par.pkl','rb'))
# um id da EA para um só jogador do mesmo país: fica o de nome mais parecido
def unico(M,B):
    g=collections.defaultdict(list)
    for i,k in M.items():g[k].append(i)
    for k,l in g.items():
        if len(l)>1:
            s={i:max(sim(J[i]['nome'],n) for n in B[k]['n'] if nz(n)) for i in l};m=max(s.values())
            for i in l:
                if s[i]<m-.03:M.pop(i)
unico(ME,EA);unico(MT,TM)
# lendas: nota numa edição recente sem ter estado nas anteriores, já com idade de retirado
for p in EA.values():
    r=p['r'];b=min(p['anos']) if p['anos'] else None
    if not b:continue
    for e,ant in((18,(15,14)),(19,(18,15)),(20,(19,18)),(22,(20,19)),(23,(22,20)),(26,(23,22))):
        if e in r and 2000+e-1-b>=33 and not any(q in r for q in ant):r.pop(e)
# ---------- Elo com todos os jogos de seleções até à véspera
ALN={'German DR':'East Germany','Russia':'Soviet Union','Serbia':'Yugoslavia','Czech Republic':'Czechoslovakia','DR Congo':'Zaire'}
el=collections.defaultdict(lambda:1500.);jogos=sorted(csv.DictReader(open('../pos/dl/intl/results.csv')),key=lambda r:r['date']);PRE={};dt=sorted((d,y) for y,d in DATA.items());n=collections.Counter();k0=0
def K(t):return 60 if t=='FIFA World Cup' else 50 if t in('Copa América','UEFA Euro','African Cup of Nations','AFC Asian Cup','Gold Cup','Confederations Cup') else 40 if 'qualification' in t or 'Nations League' in t else 20 if t=='Friendly' else 30
for r in jogos+[dict(date='9999')]:
    while k0<len(dt) and r['date']>=dt[k0][0]:
        y=dt[k0][1];PRE[y]={s['nome']:el[nac(ALN.get(s['nome'],s['nome']))] for s in CO[y]['selecoes']};k0+=1
    if r['date']=='9999' or r['home_score'] in('NA',''):continue
    a,b=nac(ALN.get(r['home_team'],r['home_team'])),nac(ALN.get(r['away_team'],r['away_team']));x,z=int(r['home_score']),int(r['away_score']);h=0 if r['neutral']=='TRUE' else 100
    w=.5 if x==z else float(x>z);e=1/(1+10**((el[b]-el[a]-h)/400));g=abs(x-z);g=1 if g<2 else 1.5 if g==2 else (11+g)/8;d=K(r['tournament'])*g*(w-e);el[a]+=d;el[b]-=d
# ---------- notas EA na mesma régua: por posição no ranking da edição
REF=[22,23];qs=np.concatenate([np.arange(0,50),np.arange(50,1000,25),np.arange(1000,9001,250)])
def ranks(e):return np.array(sorted((p['r'][e] for p in EA.values() if e in p['r']),reverse=True),float)
RK={e:ranks(e) for e in(7,8,9,10,11,12,13,14,15,18,19,20,22,23,26)};ref=np.mean([[RK[e][q] for q in qs] for e in REF+[18,19,26]],0)
def reg(e,v):
    a=np.array([RK[e][min(q,len(RK[e])-1)] for q in qs])+np.arange(len(qs))*-1e-6;return float(np.interp(v,a[::-1],ref[::-1])) if v<=a[0] else float(ref[0])
ED={2006:(7,),2010:(10,11),2014:(14,15),2018:(18,19),2022:(22,23),2026:(26,)}
def ea(i,y):
    k=ME.get(i)
    if not k:return None
    v=[reg(e,EA[k]['r'][e]) for e in ED[y] if e in EA[k]['r']];return sum(v)/len(v) if v else None
# ---------- valor de mercado
mv=collections.defaultdict(list)
for r in csv.DictReader(open('../pos/dl/mv.csv')):mv[r['player_id']].append((r['date_unix'][:10],float(r['value'] or 0)))
for l in mv.values():l.sort()
def val(i,y):
    k=MT.get(i)
    if not k:return None
    d=DATA[y] if y!=2026 else '2026-06-11';l=[x for x in mv.get(k,[]) if x[0]<=d and x[0]>=f'{y-2}'+d[4:] and x[1]>0];return l[-1][1] if l else None
# escala do valor por época: posição entre todos os avaliados
TOPV={}
for y in ED:
    lim=f'{y-1}-01-01';v=[]
    for l in mv.values():
        q=[x for d,x in l if lim<=d<=DATA[y] and x>0]
        if q:v.append(q[-1])
    TOPV[y]=np.log10(np.array(sorted(v,reverse=True)));print(y,'avaliados',len(v),[round(10**TOPV[y][k]/1e6,1) for k in(0,50,500,2000) if k<len(v)])
def feat(i,y):
    v=val(i,y)
    if not v:return None
    a=y-J[i]['nasc'];lv=math.log10(v)-float(np.mean(TOPV[y][100:500]));g=J[i]['linha']=='G';o=max(0,a-27);j=max(0,24-a);return[1,lv,lv*lv,o,o*o,j,g,g*o,g*lv]
X=[];Y=[];W=[]
for i in J:
    for y in ED:
        if J[i]['nasc'] and 16<=y-J[i]['nasc']<=41:
            e=ea(i,y);f=feat(i,y)
            if e and f:X.append(f);Y.append(e)
X=np.array(X,float);Y=np.array(Y);co=np.linalg.lstsq(X,Y,rcond=None)[0];res=X@co-Y;print('mercado→nota: n',len(Y),'erro',res.std().round(2),'corr',np.corrcoef(X@co,Y)[0,1].round(3))
def mercado(i,y):
    f=feat(i,y);return float(np.dot(f,co)) if f else None
def junta(i,y):
    e,m=ea(i,y),mercado(i,y)
    if e and m and abs(e-m)>9 and 21<=y-J[i]['nasc']<33:return max(e,m),1
    if e and m:w=.92 if y-J[i]['nasc']>=33 else .7 if abs(e-m)<8 else .5;return w*e+(1-w)*m,2
    if e:return e,1
    if m:return (min(m,74) if y-J[i]['nasc']>=34 and i not in ME else m),1
    return None,0
# ---------- idade: quanto muda a nota de um Cup para o outro
dif=collections.defaultdict(list);
for i,k in ME.items():
    r=EA[k]['r']
    for a,b in((10,14),(14,18),(18,22),(22,26),(11,15),(15,19)):
        if a in r and b in r and J[i]['nasc'] and r[a]>=78:dif[2000+a-J[i]['nasc']].append(reg(b,r[b])-reg(a,r[a]))
print('mudança em 4 anos por idade',{a:round(np.mean(v),1) for a,v in sorted(dif.items()) if len(v)>8})
# ---------- modelo para quem não tem fonte: Elo antes da Copa, titularidade, gols pela seleção, Copas anteriores, idade
TIT={int(y):{int(i):n for i,n in v.items()} for y,v in json.load(open('titulares.json')).items()}
NJ={y:collections.Counter(t for g in c['jogos'] for t in g['times']) for y,c in CO.items()}
GS=collections.defaultdict(list)
for r in csv.DictReader(open('../pos/dl/intl/goalscorers.csv')):
    if r['own_goal']!='TRUE' and r['scorer'] not in('NA',''):GS[nac(ALN.get(r['team'],r['team']))].append((r['date'],r['scorer']))
GC={}
def gols(i,y):
    t=J[i]['pais'];k=(t,y)
    if k not in GC:GC[k]=collections.Counter(' '.join(sorted(nz(n))) for d,n in GS[t] if d<DATA[y] and int(d[:4])>=y-10)
    a=set(nz(J[i]['nome']));return max((v for n,v in GC[k].items() if a==set(n.split()) or (len(a)>1 and (a<=set(n.split()) or set(n.split())<=a) and len(n.split())>1)),default=0)
EUAM={'Uruguay','Argentina','Brazil','Chile','Paraguay','Peru','Bolivia','Colombia','Ecuador','Venezuela','Belgium','France','Romania','Yugoslavia','Austria','Czechoslovakia','Germany','Hungary','Italy','Netherlands','Spain','Sweden','Switzerland','Norway','Poland','England','Scotland','Wales','Northern Ireland','Soviet Union','Turkey','Bulgaria','Portugal','East Germany','Denmark','Republic of Ireland','Greece','Croatia','Israel','Slovenia','Ukraine'}
for y in PRE:
    for t in PRE[y]:
        if nac(t) not in EUAM:PRE[y][t]-=170 if y<1982 else 110 if y<1994 else 50 if y<2006 else 0
def zE(y,t):
    v=np.array(sorted(PRE[y].values(),reverse=True)[:16]);return (PRE[y][t]-v.mean())/max(60,v.std())
def fm(i,y,t):
    p=J[i];a=y-(p['nasc'] or y-26);s=min(1,TIT.get(y,{}).get(i,0)/max(1,NJ[y][t]));ant=sum(1 for q in cops[i] if q<y);E=zE(y,t);l=p['linha'];g=math.log1p(gols(i,y));return[1,E,E*E,s,s*E,ant,max(0,23-a),max(0,a-32),l=='G',(l=='G')*s,g*(l=='A'),g*(l=='M')]
A=[];B=[]
for i in cops:
    for y in cops[i]:
        if y>=2006:
            v,q=junta(i,y)
            if v:A.append(fm(i,y,cops[i][y][0]));B.append(v)
A=np.array(A,float);B=np.array(B);cm=np.linalg.lstsq(A,B,rcond=None)[0];rs=A@cm-B;print('modelo: n',len(B),'erro',rs.std().round(2),'corr',np.corrcoef(A@cm,B)[0,1].round(3),cm.round(2))
def modelo(i,y,t):return float(np.dot(fm(i,y,t),cm))
if __name__=='__main__':
    for y in(1930,1954,1970,1982,1994,2002,2010,2026):print(y,[(t,round(e)) for t,e in sorted(PRE[y].items(),key=lambda q:-q[1])[:9]])
    for y,t in((2026,'Brazil'),(2026,'Argentina'),(2026,'Portugal')):
        print(t,[(J[i]['nome'],round(junta(i,y)[0] or modelo(i,y,t),1),'EA %s TM %s'%(ea(i,y) and round(ea(i,y)),mercado(i,y) and round(mercado(i,y)))) for i in cops if y in cops[i] and cops[i][y][0]==t])
    a=[];b=[]
    for i in cops:
        for y,(t,v) in cops[i].items():
            if y>=2006:a.append(junta(i,y)[0] or modelo(i,y,t));b.append(v)
    print('escala: antiga média %.1f dp %.1f | nova %.1f %.1f'%(np.mean(b),np.std(b),np.mean(a),np.std(a)))
