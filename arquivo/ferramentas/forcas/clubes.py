import csv,collections,re,difflib,pickle,json
exec(open('cruza.py').read().split("J={}")[0])
CO_={'england':'ENG','spain':'ESP','italy':'ITA','germany':'GER','holland':'NED','france':'FRA','portugal':'POR','scotland':'SCO','belgium':'BEL','turkey':'TUR','greece':'GRE'}
M=[];nac={}
for f,c in CO_.items():
    for r in csv.DictReader(open(f'eng_{f}.csv')):
        try:a,b=int(float(r['hgoal'])),int(float(r['vgoal']))
        except:continue
        t=r.get('tier') or '1'
        d=r['Date'] if re.match(r'\d{4}-',r['Date'] or '') else f"{r['Season']}-12-01"
        M.append((d,r['home'],r['visitor'],a,b,t,'L'));nac.setdefault(r['home'],c);nac.setdefault(r['visitor'],c)
CN=collections.Counter()
norm=lambda s:' '.join(w for w in nz(s) if w not in('fc','cf','ac','as','ss','sc','sv','vfb','vfl','fk','cd','rc','ud','us','afc','calcio','club','de','sport','sporting','real','united','city') ) or ' '.join(nz(s))
JUN={'Feijenoord':'Feyenoord','Bayern Munchen':'Bayern Munich','Inter Milan':'Internazionale'}
M=[(d,JUN.get(a,a),JUN.get(b,b),*r) for d,a,b,*r in M];nac={JUN.get(k,k):v for k,v in nac.items()}
ix=collections.defaultdict(list)
for n in nac:ix[norm(n)].append(n)
def liga(n):
    k=norm(n);return ix[k][0] if len(ix.get(k,[]))==1 else n if n in nac else next((q for q in ix.get(k,[]) if set(nz(q))==set(nz(n))),n)
for r in csv.DictReader(open('eng_champs.csv')):
    try:a,b=int(float(r['hgoal'])),int(float(r['vgoal']))
    except:continue
    M.append((r['Date'] if re.match(r'\d{4}-',r['Date'] or '') else f"{r['Season']}-11-01",liga(r['home']),liga(r['visitor']),a,b,'1','C'))
M.sort(key=lambda x:x[0]);E={};DT=json.load(open('datas.json'));dt=sorted((d,int(y)) for y,d in DT.items());S={};k=0
for d,h,v,a,b,t,q in M+[('9999',)*7]:
    while k<len(dt) and d>=dt[k][0]:S[dt[k][1]]=dict(E);k+=1
    if d=='9999':break
    for x in(h,v):
        if x not in E:E[x]=1500-120*(int(t)-1 if str(t).isdigit() else 0)
    e=1/(1+10**((E[v]-E[h]-65)/400));w=.5 if a==b else float(a>b);g=1+.4*min(3,abs(a-b)-1) if a!=b else 1;K=(40 if q=='C' else 20)*g;E[h]+=K*(w-e);E[v]-=K*(w-e)
for y in(1958,1974,1998,2014):print(y,sorted(((round(v),n) for n,v in S[y].items()),reverse=True)[:9])
# clube de cada convocado
J={};C2={}
for f in glob.glob('dados_antes/jogadores/*.json'):
    for p in json.load(open(f))['jogadores']:J[p['id']]=p
CLU={};hit=collections.Counter();un=collections.Counter()
AL={'internazionale':'Inter Milan','inter':'Inter Milan','milan':'AC Milan','sporting cp':'Sporting Lisbon','bayern munich':'Bayern Munich','atletico madrid':'Atletico Madrid','psv':'PSV Eindhoven','ajax':'AFC Ajax'}
AP={'psv':'PSV Eindhoven','lyon':'Olympique Lyon','marseille':'Olympique Marseille','rennes':'Stade Rennes','monaco':'AS Monaco','inter':'Internazionale','inter milan':'Internazionale','milan':'AC Milan'}
def clube(n,p):
    m=re.search(r'\(([A-Z]{3})\)',n);c=m and m.group(1);n=re.sub(r'\s*\(.*','',n).strip()
    if n.lower() in AP and AP[n.lower()] in E:return AP[n.lower()]
    a_=set(nz(n));w=[q for q in E if a_ and a_<=set(nz(q)) and (nac.get(q)==c if c else True)]
    if len(n)>3 and len(w)==1:return w[0]
    b=[q for q in E if (not c or nac.get(q,c)==c)]
    s=[(max(difflib.SequenceMatcher(None,' '.join(nz(n)),' '.join(nz(q))).ratio(),difflib.SequenceMatcher(None,norm(n),norm(q)).ratio()-.03),q) for q in b]
    s=max(s,default=(0,None));return s[1] if s[0]>=.86 else None
cache={}
for y in(1930,1934,1938,1950,1954,1958,1962,1966,1970,1974,1978,1982,1986,1990,1994,1998,2002,2006,2010,2014):
    c=json.load(open(f'dados_antes/copas/{y}.json'));T={s['nome']:s['convocados'] for s in c['selecoes']};t=None
    if y==2014:T={'*':[q for v in T.values() for q in v]};t='*'
    for l in open(f'of/{y}.cl.txt'):
        m=re.match(r'==\s*([^#=(]+)',l)
        if m:t=m.group(1).strip();t={'USA':'United States','Serbia & Montenegro':'Serbia and Montenegro','Bosnia-Herzegovina':'Bosnia and Herzegovina',"Côte d'Ivoire":'Ivory Coast','Ireland':'Republic of Ireland'}.get(t,t);continue
        m=re.match(r'\s*(?:\(.*?\)|-)\s+(GK|DF|MF|FW)\s+(.+?)\s+##\s+(\S+),\s*(.+?)\s*$',l)
        if m and t in T:
            r=max(((sim(n,m.group(2)),i) for i,n,_ in T[t]),default=(0,0))
            if r[0]>=(.9 if y==2014 else .62):
                q=m.group(4);key=q
                if key not in cache:cache[key]=clube(q,'' if t=='*' else t)
                CLU[r[1],y]=(q,cache[key],m.group(3));hit[y]+=1;un[y]+=cache[key] is not None
print('clube conhecido',dict(hit));print('na base de ligas',dict(un));print(collections.Counter(v[0] for k,v in CLU.items() if not v[1] and k[1]>=1990).most_common(40))
pickle.dump((CLU,S),open('clu.pkl','wb'))
