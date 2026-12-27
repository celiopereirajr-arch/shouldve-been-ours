import pickle,json,re,csv,glob,collections,sys,math,datetime
import numpy as np
exec(open('cruza.py').read().split("J={}")[0])
csv.field_size_limit(10**9)
CH={'DR Congo':'Zaire','West Germany':'Germany','Russia':'Soviet Union','Czech Republic':'Czechoslovakia','Serbia and Montenegro':'Yugoslavia','Serbia':'Yugoslavia'}
N2={'USA':'United States','Bosnia Herzegovina':'Bosnia and Herzegovina','Bosnia & Herzegovina':'Bosnia and Herzegovina','Bosnia-Herzegovina':'Bosnia and Herzegovina','Korea Republic':'South Korea','Korea, South':'South Korea','Korea DPR':'North Korea','Korea, North':'North Korea',"Côte d'Ivoire":'Ivory Coast',"Cote d'Ivoire":'Ivory Coast','Cape Verde Islands':'Cape Verde','Cabo Verde':'Cape Verde','Congo DR':'DR Congo','Ireland':'Republic of Ireland','China PR':'China','Serbia & Montenegro':'Serbia and Montenegro','Trinidad & Tobago':'Trinidad and Tobago','Türkiye':'Turkey','Czechia':'Czech Republic','Curacao':'Curaçao','Iran, Islamic Rep.':'Iran'}
nac=lambda t:(lambda u:CH.get(u,u))(N2.get(t.strip(),t.strip()))
J={}
for f in glob.glob('dados_antes/jogadores/*.json'):
    d=json.load(open(f))
    for p in d['jogadores']:J[p['id']]=dict(p,pais=d['pais'])
CO={};DATA={}
for f in glob.glob('dados_antes/copas/*.json'):
    c=json.load(open(f));CO[c['ano']]=c;DATA[c['ano']]=f"{c['ano']}-{c['jogos'][0]['data']}"
J.pop(9374,None) #NGX
cops=collections.defaultdict(dict)
for y,c in CO.items():
    for s in c['selecoes']:
        for i,n,v in [q for q in s['convocados'] if q[0]!=9374]:cops[i][y]=(s['nome'],v)
EA=pickle.load(open('ea.pkl','rb'))
def ind(base):
    ix=collections.defaultdict(list)
    for k,p in base.items():
        for t in p['nat']:
            for y in p['anos']:ix[t,y].append(k)
    return ix
for k,p in EA.items():
    p['nat']={nac(t) for t in p['nat']};
    if p.get('d'):p['anos']={p['d']}
    else:
        m=np.median(list(p['b'].elements())) if p['b'] else 0;p['anos']={math.floor(m),math.ceil(m)} if m else set()
iE=ind(EA)
TM={}
for r in csv.DictReader(open('../pos/pp.csv')):
    d=r['date_of_birth'][:10]
    if d[:4].isdigit():TM[r['player_id']]=dict(n={re.sub(r'\s*\(\d+\)$','',r['player_name']),r['name_in_home_country']}-{''},nat={nac(t) for t in re.split(r'  +',r['citizenship']) if t.strip()},anos={int(d[:4])},d=d,pos=r['main_position'],mor=r['date_of_death'][:4])
iT=ind(TM)
def sim(a,b):
    a,b=nz(a),nz(b)
    if not a or not b:return 0
    r=difflib.SequenceMatcher(None,''.join(a),''.join(b)).ratio();S,G=(a,b) if len(a)<=len(b) else (b,a)
    ig=lambda x,y:x==y or len(x)>4 and len(y)>4 and difflib.SequenceMatcher(None,x,y).ratio()>.84 or (len(x)==1 or len(y)==1) and x[0]==y[0] and len(S)>1
    c=sum(any(ig(x,y) for y in G) for x in S)/len(S);u=[x for x in S if len(x)>1 and any(x==y or len(x)>4 and len(y)>4 and difflib.SequenceMatcher(None,x,y).ratio()>.84 for y in G)]
    if not u:c=0
    return max(r,c*(.9 if len(u)==1 and len(S)>1 else .95 if len(u)>1 else .86))
def cands(p,ix,B,lim=.8):
    b=p.get('nasc');c={}
    if not b:return {}
    for dy in(0,-1,1):
        for k in ix.get((p['pais'],b+dy),()):
            l=[n for n in B[k]['n'] if nz(n)]
            if not l:continue
            a=set(nz(p['nome']));s=max(sim(p['nome'],n)+(.06 if set(nz(n))==a else 0) for n in l)-(.12 if dy else 0)
            if len(a)>1 and max(len(a&set(nz(n))) for n in l)==0:s-=.1
            if s>=lim:c[k]=max(c.get(k,0),s)
    return c
from multiprocessing import Pool
def f(i):
    p=J[i]
    if (p['nasc'] or 0)<1962:return i,None,None
    return i,cands(p,iE,EA),cands(p,iT,TM)
if __name__=='__main__':
    with Pool(2) as q:r=q.map(f,sorted(J),chunksize=100)
    MVX=collections.defaultdict(float)
    for q in csv.DictReader(open('../pos/dl/mv.csv')):MVX[q['player_id']]=max(MVX[q['player_id']],float(q['value'] or 0))
    ME={};MT={}
    for i,a,b in r:
        a=a or{};b=b or{};best=None
        for k,s1 in ([(None,.86)]+list(a.items())):
            for t,s2 in ([(None,.86)]+list(b.items())):
                x=max(EA[k]['r'].values()) if k else None;v=MVX[t] if t else 0;m=61+9.3*max(0,math.log10(v/1e5)) if v else None
                nota=s1*2.5+s2*2.5-(abs(x-m)*.04 if x and m else .1)+(x or 66)*.02+(m or 66)*.02
                if best is None or nota>best[0]:best=(nota,k,t)
        if best[1]:ME[i]=best[1]
        if best[2]:MT[i]=best[2]
    print('EA',len(ME),'TM',len(MT))
    du=[k for k,v in collections.Counter(ME.values()).items() if v>1];print('EA repetido',len(du),[(k,[J[i]['nome'] for i in ME if ME[i]==k]) for k in du[:12]])
    pickle.dump((ME,MT),open('par.pkl','wb'))
    ED={2006:(7,),2010:(10,11),2014:(14,15),2018:(18,19),2022:(22,23),2026:(26,)}
    for y,e in ED.items():
        ids=[i for i in cops if y in cops[i]];print(y,len(ids),'com nota EA',sum(any(x in EA[ME[i]]['r'] for x in e) for i in ids if i in ME),'com TM',sum(i in MT for i in ids))
    mx=max(r['date_unix'] for r in csv.DictReader(open('../pos/dl/mv.csv')));print('último valor TM',mx)
