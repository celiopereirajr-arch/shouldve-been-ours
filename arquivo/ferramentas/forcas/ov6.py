# ligas regionais (títulos) e 7 a 0 como segunda opinião
from ov5 import *
from ligas import *
NAC2={'West Germany':'Germany','Russia':'Soviet Union','Czech Republic':'Czechoslovakia','Serbia':'Yugoslavia'}
SIN={'racing':'Racing Club','rapid wien':'Rapid Vienna','sk rapid wien':'Rapid Vienna','sc rapid wien':'Rapid Vienna','austria wien':'Austria Vienna','fk austria wien':'Austria Vienna','uda praha':'Dukla Prague','sk rostov':'SKA Rostov-on-Don','uda prague':'Dukla Prague','ch bratislava':'Inter Bratislava','cervena hviezda bratislava':'Inter Bratislava','spartak praha sokolovo':'Sparta Prague','spartak sokolovo praha':'Sparta Prague','palestra italia':'Palmeiras','bsk':'OFK Belgrade','bsk beograd':'OFK Belgrade','bsk belgrade':'OFK Belgrade','estudiantes':'Estudiantes de La Plata','independiente':'Independiente','hamburg':'Hamburg','america':'América','wacker wien':'Wacker Wien','mtk hungaria fc':'MTK','hungaria fc':'MTK','colo colo':'Colo-Colo','sporting':'Sporting CP','athletico':'','hungaria':'MTK'}
PAL={'kiev':'kyiv','tiflis':'tbilisi','dynamo':'dinamo','praha':'prague','beograd':'belgrade','vienna':'wien','voros':'mtk','lobogo':'mtk','bastya':'mtk','textiles':'mtk','dozsa':'ujpest','kinizsi':'ferencvaros','ferencvarosi':'ferencvaros','edosz':'ferencvaros','hungaria':'mtk','warszawa':'warsaw','crvena':'red','zvezda':'star','cska':'cska','rostov':'rostov','cdna':'cska','chzjd':'bratislava','austria':'austria','sokolovo':'sparta','boldklubben':'','csepeli':'csepel','gyori':'gyor','tatabanyai':'tatabanya','salgotarjani':'salgotarjan','antwerp':'antwerp'}
ST={'fc','cf','sk','sc','ac','fk','tj','club','cd','de','the','se','cr','ca','bk','budapest','budapesti','hnk','nk','ff'}
def nk(s):
    a=' '.join(nz(s))
    if a in SIN:s=SIN[a]
    return frozenset(PAL.get(w,w) for w in nz(s) if w not in ST and PAL.get(w,w)) or frozenset(nz(s))
PT=collections.defaultdict(lambda:collections.defaultdict(float));LG=collections.defaultdict(set);NOMES=collections.defaultdict(dict)
for (p,l),v in A.items():
    for y,c in v:
        for k,n in enumerate(c):
            if n=='-':continue
            PT[p,nk(n)][y]=max(PT[p,nk(n)][y],(1,.62,.4)[k]*(.8 if l in('Mineiro','Gaúcho') else 1));NOMES[p][nk(n)]=n
        LG[p].add(y)
for r in LIB.split(';'):
    y,q=r.split(' ',1)
    for k,n in enumerate(q.split('/')):
        for p in('Brazil','Uruguay','Argentina'):
            if nk(n) in NOMES[p] or (n in('Cruzeiro','Grêmio','Internacional') and p=='Brazil'):PT[p,nk(n)][int(y)]=max(PT[p,nk(n)][int(y)],(1.25,.95)[k]);NOMES[p][nk(n)]=n;break
        else:PT['*',nk(n)][int(y)]=(1.25,.95)[k];NOMES['*'][nk(n)]=n
# títulos calculados também nas ligas com resultados, para medir o peso
def tabela():
    T=collections.defaultdict(lambda:collections.Counter())
    for f,c in(('england','ENG'),('spain','ESP'),('italy','ITA'),('germany','GER'),('holland','NED'),('france','FRA'),('portugal','POR'),('scotland','SCO'),('belgium','BEL'),('turkey','TUR'),('greece','GRE')):
        for r in csv.DictReader(open(f'eng_{f}.csv')):
            if str(r.get('tier') or '1')!='1':continue
            try:a,b=int(float(r['hgoal'])),int(float(r['vgoal']));s=int(float(r['Season']))
            except:continue
            w=2 if s<1990 else 3;J_={'Feijenoord':'Feyenoord','Bayern Munchen':'Bayern Munich','Inter Milan':'Internazionale'};h,v=J_.get(r['home'],r['home']),J_.get(r['visitor'],r['visitor']);T[f,s][h]+=(w if a>b else 1 if a==b else 0)+a*1e-4;T[f,s][v]+=(w if b>a else 1 if a==b else 0)+b*1e-4
    return T
TB=tabela();PE=collections.defaultdict(lambda:collections.defaultdict(float));CL_=set()
for (f,s),c in TB.items():
    for k,(n,_) in enumerate(c.most_common(3)):PE[n][s+1]=(1,.62,.4)[k]
    CL_|=set((n,s+1) for n in c)
def soma(d,y):return sum(d.get(y-k,0)*w for k,w in((0,1),(1,1),(2,.8),(3,.6),(4,.45)))/3.85
def ts(i,y):
    c=CLU.get((i,y))
    if not c or not c[0].strip():return None
    if c[1] and any((c[1],y-k) in CL_ for k in(0,1,2)):return soma(PE[c[1]],y)
    if y>=2006:return None
    p=NAC2.get(cops[i][y][0],cops[i][y][0]);k=nk(re.sub(r'\s*\(.*','',c[0]))
    # épocas de ano civil: conta o ano da Copa só nas ligas que acabam em junho
    def q(pp):
        yy=y-1 if pp in('Brazil','Argentina','Uruguay','Soviet Union','*') else y;m=k if k in NOMES[pp] else next((z for z in NOMES[pp] if (z<=k or (k<=z and max(map(len,k),default=0)>5)) and max(map(len,z))>2 and z&k-{'dinamo','spartak','sport','sporting','atletico','wien','prague','moscow','belgrade','bratislava','zagreb'}),None);return soma(PT[pp,m],yy) if m else None
    v=q(p)
    if v is not None:return v
    if p in LG and any(y-j in LG[p] for j in range(1,5)) and '(' not in c[0]:return 0.
    if '(' not in c[0]:
        v=q('*')
        if v:return v
    return None
def fx6(i,y,modo):
    b=fm(i,y,cops[i][y][0]);E=zE(y,cops[i][y][0]);q=caps(i,y);r=b+([q or 0,1] if q is not None else [0,0])
    if 'c' in modo:a,k=cl(i,y);r+=[a*k,k,k*E]
    if 't' in modo:t=ts(i,y);r+=[t or 0,t is not None,(t or 0)*E]
    return r
def aj6(m,y0=None):
    S=[r for r in R if r[1]!=y0];return np.linalg.lstsq(np.array([fx6(i,y,m) for i,y,_ in S],float),np.array([v for *_,v in S]),rcond=None)[0]
C6={m:aj6(m) for m in('','c','t','ct')}
def m6(i,y):
    m=('c' if cl(i,y)[1] else '')+('t' if ts(i,y) is not None else '');return float(np.dot(fx6(i,y,m),C6[m]))
# ---- 7 a 0
SZ=json.load(open('sz.json'))
PP={'Alemanha':['West Germany','Germany'],'Argentina':['Argentina'],'Argélia':['Algeria'],'Austrália':['Australia'],'Brasil':['Brazil']}
pj=json.load(open('/home/claude/shouldve-been-ours/dados/paises.json'));inv={v['nome']:k for k,v in pj.items()}
EXT={'Holanda':'Netherlands','Coreia do Sul':'South Korea','EUA':'United States','Estados Unidos':'United States','União Soviética':'Soviet Union','Iugoslávia':'Yugoslavia','Tchecoslováquia':'Czechoslovakia','Alemanha Oriental':'East Germany'}
PG={'GOL':'G','ZAG':'D','LE':'D','LD':'D','VOL':'M','MC':'M','MD':'M','ME':'M','MEI':'M','PD':'A','PE':'A','CA':'A','SA':'A'}
Z7={};fal=collections.Counter()
for s,an in SZ.items():
    for y,l in an.items():
        y=int(y);T={cops[i][y][0] for i in EMC[y]};t=next((t for t in PP.get(s,[])+[inv.get(s),EXT.get(s)] if t in T),None)
        if not t:fal[s,y]+=1;continue
        E_=[i for i in EMC[y] if cops[i][y][0]==t];par=[]
        for k,p in enumerate(l):
            n=nz(p['nome']);ini=[w for w in n if len(w)==1];sob=[w for w in n if len(w)>1]
            for i in E_:
                m=nz(J[i]['nome']);u=sum(max(difflib.SequenceMatcher(None,w,x).ratio() for x in m) for w in sob)/max(1,len(sob))
                if u<.82:continue
                par.append((u+(.1 if ini and any(x[0]==ini[0] for x in m[:1]) else 0)+(.06 if sob and difflib.SequenceMatcher(None,sob[-1],m[-1]).ratio()>.85 else 0)+(.08 if PG.get(p['posicao'])==J[i]['linha'] else -.2 if 'GOL'==p['posicao'] or J[i]['linha']=='G' else 0),k,i))
        ui=set();uk=set()
        for u,k,i in sorted(par,reverse=True):
            if k in uk or i in ui:continue
            ui.add(i);uk.add(k);Z7[i,y]=l[k]['overall']
Q=[(Z7[k],jogo(junta(*k)[0]),k) for k in Z7 if 2006<=k[1] and junta(*k)[0]]
a_=np.array([q[:2] for q in Q],float)
# régua: 7a0 → jogo, por posição no ranking das Copas com notas
qa=np.sort(a_[:,0])+np.arange(len(a_))*1e-7;qb=np.sort(a_[:,1])
def rz(v):return float(np.interp(v,qa,qb))
# por seleção-ano, a diferença média diz se o 7a0 sabe quem é melhor dentro da equipa
if __name__=='__main__':
    print('sem seleção',dict(fal),'7a0 ligados',len(Z7),'de',sum(len(l) for a in SZ.values() for l in a.values()))
    print('7a0 vs notas reais 2006+: n',len(Q),'corr',np.corrcoef(a_.T)[0,1].round(3),'erro',np.std([rz(q[0])-q[1] for q in Q]).round(2),{y:(np.corrcoef(np.array([q[:2] for q in Q if q[2][1]==y],float).T)[0,1].round(2)) for y in(2006,2010,2014,2018,2022,2026)})
    print('7a0 vs 1.7 antes de 2006',{y:(sum(1 for k in Z7 if k[1]==y),np.corrcoef(np.array([(Z7[k],NEW[k]) for k in Z7 if k[1]==y],float).T)[0,1].round(2)) for y in range(1950,2003,4)})
    for m in('','c','t','ct'):
        er=[]
        for f in(2006,2010,2014):
            w=aj6(m,f);er+=[float(np.dot(fx6(i,y,m),w))-v for i,y,v in R if y==f]
        print(repr(m),'erro',round(float(np.std(er)),2),C6[m][-3:].round(2))
    # erro combinado modelo + 7a0
    for w in(0,.2,.3,.4,.5,.6,.7):
        er=[]
        for f in(2006,2010,2014):
            c=aj6('ct',f)
            for i,y,v in R:
                if y==f and (i,y) in Z7:er.append((1-w)*jogo(float(np.dot(fx6(i,y,'ct'),c)))+w*rz(Z7[i,y])-jogo(v))
        print('peso 7a0',w,'erro no jogo',round(float(np.std(er)),2),len(er))
    print('títulos: cobertura',{y:round(float(np.mean([ts(i,y) is not None for i in EMC[y]])),2) for y in sorted(EMC) if y<=2002})
    for t,y in(('Brazil',1950),('Brazil',1970),('Uruguay',1950),('Hungary',1954),('Argentina',1958),('Soviet Union',1966)):print(t,y,[(J[i]['nome'],CLU.get((i,y),('?',))[0],ts(i,y) and round(ts(i,y),2)) for i in EMC[y] if cops[i][y][0]==t])
