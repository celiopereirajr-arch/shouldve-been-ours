from casa import *
bad=[];out={}  # out[y][idx jogo or 'd0'] = {time:[(id,code)]}
AL={('Brazil','GILMAR (Gilmar Dos Santos Neves)'):'Gilmar',('Brazil','PEL (Edson Arantes do Nascimento)'):'Pelé',('Brazil','Jose ALTAFINI'):'Mazzola',('Italy','Jose ALTAFINI'):'Mazzola',('Brazil','RUY'):'Rui Campos',('Egypt','Mostafa Kamel MANSOUR'):'Mustafa Mansour',('Egypt','Mustafa MANSOUR'):'Mustafa Mansour',('Egypt','Kamel MASOUD'):'Kamel Mosaoud',('Egypt','Abdel SHARLI'):'Hamidu',('Spain','GONZALVO II'):'Josep Gonzalvo',('Spain','GONZALVO III'):'Marià Gonzalvo',('Cape Verde','Pico'):'Roberto Lopes'}
def liga(y,t,nomes,tag,cod=None,nasc=None):
    q=SQ[y,t];C=np.array([[-sim(AL.get((t,a),a),n)-(.4 if nasc and nasc[k]==str(NJ[i].get('nasc')) else 0)+(.8 if cod and cod[k] and (cod[k]=='GK')!=(NJ[i]['linha']=='G') else 0) for i,n,_ in q] for k,a in enumerate(nomes)]);r,c=LSA(C);o=[]
    for i,j in zip(r,c):
        o.append(q[j][0])
        s=-C[i,j]
        if s<.72:bad.append((y,t,nomes[i],q[j][1],round(s,2)))
    return o
# 1970-2022
rows=collections.defaultdict(list);BD={r['player_id']:r['birth_date'] for r in csv.DictReader(open('../src/players.csv'))}
PM={r['match_id']:r for r in csv.DictReader(open('../src/matches.csv'))}
for r in csv.DictReader(open('../src/player_appearances.csv')):
    if 'Women' in r['tournament_name'] or r['starter']!='1':continue
    rows[r['match_id'],r['team_name']].append(((r['given_name']+' '+r['family_name']).replace('not applicable','').strip(),r['position_code'],BD[r['player_id']][:4]))
faltou=[]
for y in YS:
    out[y]={}
    if not 1970<=y<=2022:continue
    M=[m for m in PM.values() if m['tournament_id']==f'WC-{y}']
    for j,g in enumerate(CO[y]['jogos']):
        a,b=g['times'];m=[m for m in M if {m['home_team_name'],m['away_team_name']}=={a,b} and m['match_date'][5:]==g['data']]
        if len(m)!=1:faltou.append((y,a,b,len(m)));continue
        out[y][j]={t:list(zip(liga(y,t,[q[0] for q in rows[m[0]['match_id'],t]],j,[q[1] for q in rows[m[0]['match_id'],t]],[q[2] for q in rows[m[0]['match_id'],t]]),[q[1] for q in rows[m[0]['match_id'],t]])) for t in(a,b)}
# 1930-66
wm={r['MatchID']:r for r in csv.DictReader(open('wm.csv',encoding='utf-8-sig')) if r['Year'] and int(r['Year'])<1970}
W=collections.defaultdict(dict)
for r in csv.DictReader(open('wp.csv',encoding='utf-8-sig')):
    if r['MatchID'] in wm and r['Line-up']=='S':W[r['MatchID'],r['Team Initials']][r['Player Name'],r['Shirt Number']]=r['Position']
WN={'Germany FR':'West Germany','USA':'United States','Soviet Union':'Soviet Union','Korea Republic':'South Korea','Korea DPR':'North Korea','Dutch East Indies':'Dutch East Indies','rn">Republic of Ireland':'Republic of Ireland'}
MES=dict(May='05',Jun='06',Jul='07')
def tn(n,y):
    n=WN.get(n,n);T=[s['nome'] for s in CO[y]['selecoes']]
    return n if n in T else max(T,key=lambda t:difflib.SequenceMatcher(None,t,n).ratio())
for r in wm.values():
    y=int(r['Year']);h,a=tn(r['Home Team Name'],y),tn(r['Away Team Name'],y);dd=r['Datetime'].split();data=MES[dd[1][:3]]+'-'+dd[0].zfill(2);pl=(int(r['Home Team Goals']),int(r['Away Team Goals']))
    q=[(k,g) for k,g in [(i,g) for i,g in enumerate(CO[y]['jogos'])]+[('d%d'%i,g) for i,g in enumerate(CO[y]['desempates'])] if set(g['times'])=={h,a}]
    c=[k for k,g in q if tuple(g['placar'] if g['times'][0]==h else g['placar'][::-1])==pl and (g.get('data') in(None,data) or len(q)==1)] or [k for k,g in q if tuple(g['placar'] if g['times'][0]==h else g['placar'][::-1])==pl]
    if len(c)!=1:
        c=['r%d'%k for k,g in q if g.get('repeticao')] or c
    if len(c)!=1:faltou.append((y,h,a,data,pl,c));continue
    k=c[0];z={}
    for t,i in((h,r['Home Team Initials']),(a,r['Away Team Initials'])):
        l=list(W[r['MatchID'],i].items());ids=liga(y,t,[n.replace('\ufffd','') for (n,s),p in l],k,['GK' if p.startswith('GK') else '' for _,p in l]);z[t]=list(zip(ids,['GK' if p.startswith('GK') else '' for _,p in l]))
    out[y][k]=z
# 2026
K='../s26/k/data/csv/';C=lambda f:list(csv.DictReader(open(K+f+'.csv')))
sys.path.insert(0,'..')
NT={'USA':'United States','Bosnia & Herzegovina':'Bosnia and Herzegovina','IR Iran':'Iran','Türkiye':'Turkey','Czechia':'Czech Republic','Korea Republic':'South Korea',"Côte d'Ivoire":'Ivory Coast','Cabo Verde':'Cape Verde','Congo DR':'DR Congo'}
kt={r['team_id']:NT.get(r['team_name'],r['team_name']) for r in C('teams')};kn={r['player_id']:r for r in C('squads_and_players')};kl=collections.defaultdict(list)
for r in C('match_lineups'):
    if r['is_starting_xi']=='1':kl[r['match_id'],kt[r['team_id']]].append((kn[r['player_id']]['player_name'],r['tactical_position'],kn[r['player_id']]['date_of_birth'][:4]))
km=C('matches')
print('2026 posições',collections.Counter(p for v in kl.values() for _,p,_ in v),collections.Counter(len(v) for v in kl.values()))
for j,g in enumerate(CO[2026]['jogos']):
    a,b=g['times'];m=[m for m in km if {kt[m['home_team_id']],kt[m['away_team_id']]}=={a,b}]
    if len(m)>1:m=[x for x in m if abs(int(x['date'][8:])-int(g['data'][3:]))<=1 and x['date'][5:7]==g['data'][:2]] or m
    if len(m)!=1:faltou.append((2026,a,b,g['data'],len(m)));continue
    out[2026][j]={t:list(zip(liga(2026,t,[q[0] for q in kl[m[0]['match_id'],t]],j,[q[1] for q in kl[m[0]['match_id'],t]],[q[2] for q in kl[m[0]['match_id'],t]]),[q[1] for q in kl[m[0]['match_id'],t]])) for t in(a,b)}
json.dump({str(y):{str(k):v for k,v in d.items()} for y,d in out.items()},open('out.json','w'),ensure_ascii=False)
print('faltou',faltou)
for y in YS:print(y,len(CO[y]['jogos']),len(CO[y]['desempates']),len(out[y]),collections.Counter(len(v) for d in out[y].values() for v in d.values()),sum(1 for g in CO[y]['jogos'] if g.get('repeticao')))
u=sorted(set(bad));print(len(u));open('bad.txt','w').write('\n'.join(map(str,u)))
