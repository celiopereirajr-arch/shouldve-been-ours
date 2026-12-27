import json,re,csv,glob,collections,unicodedata,difflib,pickle
D='/home/claude/shouldve-been-ours/dados/'
def nz(s):
    s=s.lower()
    for a,b in(('ø','o'),('ı','i'),('ł','l'),('đ','d'),('ß','ss'),('æ','ae'),('ð','d'),('þ','th'),('’',"'")):s=s.replace(a,b)
    return re.findall('[a-z]+',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().replace("'",'').replace('-',' '))
def sim(a,b):
    a,b=nz(a),nz(b)
    if not a or not b:return 0
    r=difflib.SequenceMatcher(None,''.join(sorted(a)),''.join(sorted(b))).ratio()
    c=sum(1 for x in a if x in b or any(len(x)>3 and len(y)>3 and difflib.SequenceMatcher(None,x,y).ratio()>.79 for y in b))/min(len(a),len(b))
    return max(r,c*.95)
J={}
for f in glob.glob(D+'jogadores/*.json'):
    d=json.load(open(f))
    for p in d['jogadores']:J[p['id']]=p
TN={'USA':'United States','Bosnia & Herzegovina':'Bosnia and Herzegovina','Bosnia-Herzegovina':'Bosnia and Herzegovina','IR Iran':'Iran','Türkiye':'Turkey','Czechia':'Czech Republic','Korea Republic':'South Korea',"Côte d'Ivoire":'Ivory Coast','Cabo Verde':'Cape Verde','Congo DR':'DR Congo','Ireland':'Republic of Ireland','China PR':'China','Serbia & Montenegro':'Serbia and Montenegro','Trinidad & Tobago':'Trinidad and Tobago','Dutch East Indies':'Dutch East Indies','Korea DPR':'North Korea','Dutch Indies':'Dutch East Indies','FR Yugoslavia':'Yugoslavia','Curacao':'Curaçao','Bosnia':'Bosnia and Herzegovina','UAE':'United Arab Emirates'}
tn=lambda t:TN.get(t.strip(),t.strip())
ALI={'West Germany':['Germany'],'Serbia and Montenegro':['Serbia'],'Zaire':['DR Congo','Congo DR'],'Russia':[],'Soviet Union':['Russia'],'Czechoslovakia':['Czech Republic'],'Yugoslavia':['Serbia']}
MJ=collections.defaultdict(list)
for r in csv.DictReader(open('../pos/dl/intl/results.csv')):
    if r['tournament']=='FIFA World Cup':MJ[r['date'][:4]].append(r)
MG=collections.defaultdict(list)
for r in csv.DictReader(open('../pos/dl/intl/goalscorers.csv')):MG[r['date'],r['home_team'],r['away_team']].append(r)
tot=collections.Counter();log=[];TIT=collections.defaultdict(lambda:collections.Counter());NASC=[]
for f in sorted(glob.glob(D+'copas/*.json')):
    c=json.load(open(f));y=c['ano'];T={s['nome']:s for s in c['selecoes']};of=json.load(open(f'of/{y}.json'))['matches']
    # convocados
    sec=None;sq=collections.defaultdict(list)
    for l in open(f'of/{y}.sq.txt'):
        m=re.match(r'==\s*([^#=(]+)',l)
        if m:sec=tn(m.group(1));continue
        m=re.match(r'\s*(?:\(?\d+\)?|-)?[,\s]+([^,]+?),\s*(GK|DF|MF|FW)\b(?:.*?b\. ([\d/]+))?',l)
        if m and sec:sq[sec].append((m.group(1).strip(),m.group(3)))
    fal=[t for t in T if t not in sq]
    if fal:log.append((y,'seleções sem par',fal,[t for t in sq if t not in T]))
    for t in T:
        if t not in sq:continue
        A=[(i,n) for i,n,_ in T[t]['convocados']];B=list(sq[t]);par=sorted(((sim(n,b[0])+(.35 if b[1] and J[i]['nasc'] and b[1][:4]==str(J[i]['nasc']) else 0),i,k) for i,n in A for k,b in enumerate(B)),reverse=True);ui=set();uk=set()
        for s,i,k in par:
            if s<.62 or i in ui or k in uk:continue
            ui.add(i);uk.add(k);tot['conv ok']+=1
            if B[k][1] and J[i]['nasc'] and B[k][1][:4]!=str(J[i]['nasc']):NASC.append((y,t,J[i]['nome'],J[i]['nasc'],B[k][1],i))
        a=[J[i]['nome'] for i,n in A if i not in ui];b=[B[k][0] for k in range(len(B)) if k not in uk]
        if a or b:log.append((y,t,'só nossa',a,'só openfootball',b));tot['conv dif']+=len(a)
    # jogos
    def igual(a,b):return a==b or b in ALI.get(a,[]) or a in ALI.get(b,[])
    us=set();um=set()
    for g in c['jogos']:
        a,b=g['times'];z=g['placar']
        k=[i for i,m in enumerate(of) if i not in us and {tn(m['team1']),tn(m['team2'])}=={a,b} ]
        k=sorted(k,key=lambda i:abs(int(of[i]['date'][8:])-int(g['data'][3:])))
        if not k:log.append((y,'jogo sem par of',a,b));tot['jogo sem par of']+=1
        else:
            m=of[k[0]];us.add(k[0]);fl=tn(m['team1'])!=a;s=m['score'];s=s if isinstance(s,list) else (s.get('et') or s.get('ft'));s=s[::-1] if fl else s
            tot['jogo of ok' if s==z else 'jogo of DIF']+=1
            if s!=z:log.append((y,'placar of',a,b,z,s))
            G=[(tn(m['team1']),x) for x in m.get('goals1',[])]+[(tn(m['team2']),x) for x in m.get('goals2',[])]
            for q in g['gols']:
                n=J[q[2]]['nome'];mel=max(G,key=lambda x:sim(n,x[1]['name'])-abs(int(re.match(r'\d+',str(x[1]['minute'])).group())-q[0])*.004,default=None)
                if mel and sim(n,mel[1]['name'])>=.6:tot['gol of ok']+=1;G.remove(mel)
                else:tot['gol of DIF']+=1;log.append((y,'gol of',a,b,q[0],n,[(x['name'],x['minute']) for _,x in G]))
            for t,li in zip((tn(m['team1']),tn(m['team2'])),m.get('lineup',[]) or []):
                for p in li.get('starter',[]):
                    r=max(((sim(n,p['name']),i) for i,n,_ in T[t]['convocados']),default=(0,0)) if t in T else (0,0)
                    if r[0]>=.6:TIT[y][r[1]]+=1
                    else:tot['titular sem par']+=1;log.append((y,'titular?',t,p['name'],r))
        k=[i for i,m in enumerate(MJ[str(y)]) if i not in um and all(any(igual(x,w) for w in(m['home_team'],m['away_team'])) for x in(a,b))]
        k=sorted(k,key=lambda i:abs(int(MJ[str(y)][i]['date'][8:])-int(g['data'][3:])))
        if not k:tot['jogo sem par mj']+=1;log.append((y,'jogo sem par mj',a,b))
        else:
            m=MJ[str(y)][k[0]];um.add(k[0]);s=[int(m['home_score']),int(m['away_score'])];s=s if igual(a,m['home_team']) else s[::-1];tot['jogo mj ok' if s==z else 'jogo mj DIF']+=1
            if s!=z:log.append((y,'placar mj',a,b,z,s,m['date']))
            G=MG[m['date'],m['home_team'],m['away_team']][:]
            for q in g['gols']:
                n=J[q[2]]['nome'];mel=max(G,key=lambda x:sim(n,x['scorer'])-abs(int(float(x['minute']) if x['minute'] not in('NA','') else 45)-q[0])*.004,default=None)
                if mel and sim(n,mel['scorer'])>=.6:
                    G.remove(mel);tot['gol mj ok']+=1
                    if (mel['own_goal']=='TRUE')!=(q[4]==2) or (mel['penalty']=='TRUE')!=(q[4]==1):tot['tipo de gol DIF']+=1;log.append((y,'tipo gol',a,b,q,mel['own_goal'],mel['penalty']))
                else:tot['gol mj DIF']+=1;log.append((y,'gol mj',a,b,q[0],n,[(x['scorer'],x['minute']) for x in G]))
print(dict(tot));print('nascimento diferente',len(NASC))
json.dump({y:dict(v) for y,v in TIT.items()},open('titulares.json','w'));json.dump(NASC,open('nasc.json','w'),ensure_ascii=False);open('log.txt','w').write('\n'.join(map(str,log)))
print({y:(len(v),sum(v.values())) for y,v in TIT.items()});print(collections.Counter(l[1] if l[1] in('gol of','gol mj','titular?','placar of','placar mj','tipo gol','seleções sem par','jogo sem par of','jogo sem par mj') else 'conv' for l in log))
