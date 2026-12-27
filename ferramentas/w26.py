import json,csv,collections,unicodedata,difflib,sys
K='s26/k/data/csv/';C=lambda f:list(csv.DictReader(open(K+f+'.csv')))
NT={'USA':'United States','Bosnia & Herzegovina':'Bosnia and Herzegovina','IR Iran':'Iran','Türkiye':'Turkey','Czechia':'Czech Republic','Korea Republic':'South Korea',"Côte d'Ivoire":'Ivory Coast','Cabo Verde':'Cape Verde','Congo DR':'DR Congo'}
nt=lambda t:NT.get(t,t)
nz=lambda s:unicodedata.normalize('NFKD',s.lower().replace('ø','o').replace('ı','i').replace('ł','l').replace('đ','d').replace('ß','ss')).encode('ascii','ignore').decode()
CHX={'West Germany':'Germany','Russia':'Soviet Union','Czech Republic':'Czechoslovakia','DR Congo':'Zaire'}
def dados(PL,S0):
    sq=json.load(open('s26/sq.json'));m=json.load(open('s26/m.json'))['matches'];gr=json.load(open('s26/gr.json'))['groups']
    ks=C('squads_and_players');kt={r['team_id']:nt(r['team_name']) for r in C('teams')};kp=collections.defaultdict(list)
    for r in ks:kp[kt[r['team_id']]].append(r)
    old=collections.defaultdict(dict)
    for r in S0:old[CHX.get(r['team_name'],r['team_name'])][r['player_id']]=(r['given_name'].replace('not applicable','')+' '+r['family_name'].replace('not applicable','')).strip()
    TROCA={('Bosnia and Herzegovina','Nidal Čelik'):'Arjan Malić',('Haiti','Leverton Pierre'):'Garven Metusala',('Morocco','Nayef Aguerd'):'Marwane Saâdane',('Morocco','Abde Ezzalzouli'):'Amine Sbaï',('Japan','Wataru Endo'):'Shūto Machino',('New Zealand','Matthew Garbett'):'Logan Rogerson',('Uzbekistan','Jaloliddin Masharipov'):'Ruslanbek Jiyanov',('England','Tino Livramento'):'Trevoh Chalobah'}
    for t in sq:
        for p in t['players']:
            z=TROCA.get((nt(t['name']),p['name']))
            if z:
                r=[r for r in kp[nt(t['name'])] if r['player_name']==z][0];p.update(name=z,date_of_birth=r['date_of_birth'],pos={'GK':'GK','DEF':'DF','MID':'MF','FWD':'FW'}.get(r['position'],r['position']))
    rS=[];pid={};pk={};novo=0;sem=[];nomes=collections.defaultdict(list)
    for t in sq:
        T=nt(t['name'])
        for p in t['players']:
            b=p['date_of_birth'];c=[(difflib.SequenceMatcher(None,nz(n),nz(p['name'])).ratio()+(.3 if set(nz(n).split())&set(nz(p['name']).split()) else 0),i) for i,n in old[CHX.get(T,T)].items() if PL[i]['birth_date']==b]
            c2=[(difflib.SequenceMatcher(None,nz(n),nz(p['name'])).ratio(),i) for i,n in old[CHX.get(T,T)].items() if PL[i]['birth_date'][:4]==b[:4]]
            i=max(c)[1] if c and max(c)[0]>.3 else max(c2)[1] if c2 and max(c2)[0]>.85 else None
            if i is None:i=f"P26-{T}-{p['number']}";PL[i]=dict(birth_date=b);novo+=1
            g,f=('',p['name'])
            if i in old[CHX.get(T,T)]:pass
            rS.append(dict(tournament_id='WC-2026',tournament_name="2026 FIFA Men's World Cup",team_name=T,player_id=i,family_name=f,given_name='',shirt_number=str(p['number']),position_code=p['pos']))
            nomes[T].append((p['name'],i,b));l=[r for r in kp[T] if r['date_of_birth']==b] ;l=l or [r for r in kp[T] if nz(r['player_name'])==nz(p['name'])]
            if len(l)>1:l=sorted(l,key=lambda r:-difflib.SequenceMatcher(None,nz(r['player_name']),nz(p['name'])).ratio())
            if not l:l=sorted(kp[T],key=lambda r:-difflib.SequenceMatcher(None,nz(r['player_name']),nz(p['name'])).ratio())[:1];l=[r for r in l if difflib.SequenceMatcher(None,nz(r['player_name']),nz(p['name'])).ratio()>.72]
            if l:pk[l[0]['player_id']]=i
            else:sem.append((T,p['name'],b))
    print('2026 jogadores',len(rS),'novos',novo,'já conhecidos',len(rS)-novo,'sem par na 2ª base',len(sem),sem[:20],file=sys.stderr)
    print('só na 2ª base',[(kt[r['team_id']],r['player_name'],r['date_of_birth'],next((q['matches_played'] for q in C('player_stats') if q['player_id']==r['player_id']),0)) for r in ks if r['player_id'] not in pk],file=sys.stderr)
    # quem marcou
    def acha(T,n):
        l=nomes[T];x=[i for a,i,b in l if nz(a)==nz(n)]
        if len(x)==1:return x[0]
        r=sorted(((difflib.SequenceMatcher(None,nz(a),nz(n)).ratio()+(.5 if nz(a).split()[-1]==nz(n).split()[-1] else 0)+(.3 if set(nz(a).split())&set(nz(n).split()) else 0),i,a) for a,i,b in l),reverse=True)
        if r[0][0]<.8:print('marcador?',T,n,r[:2],file=sys.stderr)
        return r[0][1]
    G26={g['name']:[nt(t) for t in g['teams']] for g in gr};rM=[];rG=[];km={}
    for r in C('matches'):km[frozenset((kt[r['home_team_id']],kt[r['away_team_id']])),r['stage_id']=='1']=r
    ST={'Round of 32':'round of 32','Round of 16':'round of 16','Quarter-final':'quarter-finals','Semi-final':'semi-finals','Match for third place':'third-place match','Final':'final'};dif=0
    for k,x in enumerate(m):
        x.setdefault('goals1',[]);x.setdefault('goals2',[])
        a,b=nt(x['team1']),nt(x['team2']);s=x['score'];f=s.get('et') or s['ft'];ko='group' not in x;p=s.get('p');q=km[frozenset((a,b)),not ko];fl=kt[q['home_team_id']]!=a
        z=[int(q['home_score']),int(q['away_score'])];z=z[::-1] if fl else z
        if z!=f:dif+=1;print('placar difere',a,b,f,z,file=sys.stderr)
        if p:
            w=[int(float(q['home_penalty_score'])),int(float(q['away_penalty_score']))];w=w[::-1] if fl else w
            if w!=p:print('pênaltis diferem',a,b,p,w,file=sys.stderr)
        mid=f"M-2026-{x.get('num') or 0:03d}-{k:03d}"
        rM.append(dict(tournament_id='WC-2026',tournament_name="2026 FIFA Men's World Cup",match_id=mid,stage_name=ST[x['round']] if ko else 'group stage',knockout_stage='1' if ko else '0',replay='0',replayed='0',match_date=x['date'],home_team_name=a,away_team_name=b,home_team_score=str(f[0]),away_team_score=str(f[1]),extra_time='1' if 'et' in s else '0',penalty_shootout='1' if p else '0',home_team_score_penalties=str(p[0]) if p else '0',away_team_score_penalties=str(p[1]) if p else '0'))
        if len(x['goals1'])!=f[0] or len(x['goals2'])!=f[1]:print('gols a menos',a,b,f,len(x['goals1']),len(x['goals2']),file=sys.stderr)
        for h,gs in((1,x['goals1']),(0,x['goals2'])):
            for g in gs:
                og=g.get('owngoal');T=(b if h else a) if og else (a if h else b)
                rG.append(dict(tournament_id='WC-2026',tournament_name="2026 FIFA Men's World Cup",match_id=mid,home_team=str(h),player_id=acha(T,g['name']),family_name=g['name'],minute_regulation=str(g['minute']).split('+')[0],penalty='1' if g.get('penalty') else '0',own_goal='1' if og else '0'))
    print('2026 jogos',len(rM),'placares diferentes entre bases',dif,'gols',len(rG),file=sys.stderr)
    c1=collections.Counter(r['player_id'] for r in rG if r['own_goal']=='0');c2=collections.Counter({pk.get(r['player_id'],r['player_name']):int(r['goals'] or 0) for r in C('player_stats')})
    df=[(i,c1[i],c2[i]) for i in set(c1)|set(c2) if c1[i]!=c2[i]];nmx={i:a for l in nomes.values() for a,i,b in l};print('gols por jogador diferentes',len(df),[(nmx.get(i,i),a,b) for i,a,b in df][:20],file=sys.stderr)
    rA=[dict(tournament_id='WC-2026',tournament_name="2026 FIFA Men's World Cup",player_id=pk[r['player_id']],starter=r['is_starting_xi']) for r in C('match_lineups') if r['player_id'] in pk and (r['is_starting_xi']=='1' or float(r['minutes_played'] or 0)>0)]
    # colocações: definidas pelas chaves oficiais e conferidas com a tabela
    SL={73:('A2','B2'),74:('E1','3'),75:('F1','C2'),76:('C1','F2'),77:('I1','3'),78:('E2','I2'),79:('A1','3'),80:('L1','3'),81:('D1','3'),82:('G1','3'),83:('K2','L2'),84:('H1','J2'),85:('B1','3'),86:('J1','H2'),87:('K1','3'),88:('D2','G2')};ps={}
    go={t:g for g,l in G26.items() for t in l}
    for x in m:
        if x.get('num') in SL:
            for t,q in zip((nt(x['team1']),nt(x['team2'])),SL[x['num']]):
                if q!='3':assert go[t][-1]==q[0],(t,q)
                ps[t]=int(q[-1])
    rGS=[]
    for g,l in G26.items():
        tb={t:[0,0,0] for t in l}
        for r in rM:
            if r['stage_name']=='group stage' and r['home_team_name'] in tb:
                h,a,u,v=r['home_team_name'],r['away_team_name'],int(r['home_team_score']),int(r['away_team_score'])
                for t,gf,gc in((h,u,v),(a,v,u)):tb[t][0]+=3*(gf>gc)+(gf==gc);tb[t][1]+=gf-gc;tb[t][2]+=gf
        o=sorted(l,key=lambda t:(ps.get(t,9) if ps.get(t,9)<3 else 3,[-z for z in tb[t]]))
        if o!=sorted(l,key=lambda t:[-z for z in tb[t]]):print('grupo decidido no confronto direto',g,[(t,tb[t]) for t in o],file=sys.stderr)
        assert all(tb[o[i]][0]>=tb[o[i+1]][0] for i in range(3)),(g,tb,o)
        for i,t in enumerate(o):rGS.append(dict(tournament_id='WC-2026',tournament_name='x',stage_number='1',stage_name='group stage',group_name=g,position=str(i+1),team_name=t,advanced='1' if t in ps else '0'))
    pf={t:'group stage' for t in go}
    for r in rM:
        if r['stage_name']!='group stage':
            for t in(r['home_team_name'],r['away_team_name']):pf[t]=r['stage_name']
    rQ=[dict(tournament_id='WC-2026',tournament_name='x',team_name=t,performance=p) for t,p in pf.items()]
    rT=[dict(tournament_id='WC-2026',tournament_name='x',host_country='Mexico, United States, Canada',winner='Spain')]
    return dict(squads=rS,matches=rM,goals=rG,player_appearances=rA,group_standings=rGS,qualified_teams=rQ,tournaments=rT)
