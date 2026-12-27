import csv,collections,json,re,sys
R=lambda f:[r for r in csv.DictReader(open('src/'+f+'.csv')) if "Women" not in r.get('tournament_name','')]
PL={r['player_id']:r for r in csv.DictReader(open('src/players.csv'))}
_R=R
import w26
X26=w26.dados(PL,_R('squads'))
R=lambda f:_R(f)+X26.get(f,[])
CH={'DR Congo':'Zaire','West Germany':'Germany','Russia':'Soviet Union','Czech Republic':'Czechoslovakia','Serbia and Montenegro':'Yugoslavia','Serbia':'Yugoslavia'}
ch=lambda t:CH.get(t,t)
SAME={}
FL={'South Korea','North Korea','China'}
FIX={('Brazil','Caju'):'Paulo Cézar Caju',('Brazil','Roberto','44'):'Roberto Miranda',('Brazil','Silva','40'):'Silva Batuta',('Brazil','César','45'):'César Maluco',('Brazil','Joel','46'):'Joel Camargo',('Brazil','Dario','46'):'Dadá Maravilha',('Brazil','Jair','21'):'Jair Rosa Pinto',('Brazil','Oscar','54'):'Oscar Bernardi',('Brazil','Toninho','48'):'Toninho Baiano',('Brazil','Serginho','53'):'Serginho Chulapa',('Brazil','Carlos José Castilho'):'Castilho',('Brazil','Hilderaldo Bellini'):'Bellini',('Brazil','Mário Zagallo'):'Zagallo',('Brazil','José Altafini'):'Mazzola',('Brazil','Cláudio Taffarel'):'Taffarel',('Brazil','Paulo Silas'):'Silas',('Brazil','Carlos Mozer'):'Mozer',('Brazil','Juliano Belletti'):'Belletti',('Brazil','Júnior','54'):'Júnior Capacete',('Brazil','Dida','34'):'Dida',('Brazil','Ademir'):'Ademir de Menezes',('Brazil','Danilo','20'):'Danilo Alvim',('Brazil','Joel Antônio Martins'):'Joel Martins',('Brazil','Rui','22'):'Rui Campos'}
S=R('squads')
_m={}
for r in S:
    if r['team_name']=='Brazil' and r['family_name']=='Martim':SAME.setdefault(r['player_id'],_m.setdefault('M',r['player_id']))
for r in S:r['player_id']=SAME.get(r['player_id'],r['player_id'])
nm={};full=collections.defaultdict(list)
def name(r):
    g,f=r['given_name'].replace('not applicable',''),r['family_name'].replace('not applicable','');b=PL[r['player_id']]['birth_date'][2:4]
    n=(f+' '+g if r['team_name'] in FL and not('-' in f and '-' not in g) else g+' '+f).strip()
    return n,b
for r in S:
    n,b=name(r);nm.setdefault(r['player_id'],(n,b,ch(r['team_name'])))
# forças de estrelas
star={};bad=[]
ix=collections.defaultdict(set)
for r in S:n,b=name(r);ix[(ch(r['team_name']),n)].add(r['player_id'])
norm=lambda s:s.replace(' ','').lower()
ix2=collections.defaultdict(set)
for (t,n),v in ix.items():ix2[(t,norm(n))]|=v
for l in open('estrelas.txt'):
    if ':' not in l:continue
    t,x=l.split(':',1)
    for z in x.split(','):
        z=z.strip();n,p=z.rsplit(' ',1);b=None
        if '/' in n:n,b=n.split('/')
        c=[i for i in ix2.get((ch(t),norm(n)),()) if b is None or PL[i]['birth_date'][2:4]==b]
        if len(c)!=1:bad.append((t,z,[(nm[i][1]) for i in c]));continue
        star[c[0]]=int(p)
print('sem par',len(bad),bad,file=sys.stderr)
# Elo
M=R('matches');E0={'Uruguay':1720,'Argentina':1700,'Brazil':1620,'Italy':1690,'England':1720,'Austria':1690,'Hungary':1680,'Czechoslovakia':1670,'Spain':1660,'Germany':1640,'Netherlands':1560,'Soviet Union':1690,'Yugoslavia':1600,'Portugal':1610,'France':1560,'Sweden':1560,'Belgium':1520,'Scotland':1600,'Poland':1560,'Croatia':1650,'Denmark':1620,'Colombia':1520,'Nigeria':1520,'Cameroon':1440,'Turkey':1510}
elo={};pre={};post={}
BUMP={('Hungary',1954):150,('Netherlands',1974):130,('Italy',1970):40,('Brazil',1950):60,('Germany',1950):0,('Portugal',2002):90,('Germany',1954):0,('Denmark',1986):0}
ys=sorted({int(r['tournament_id'][3:]) for r in M})
teams=collections.defaultdict(set)
for r in S:teams[int(r['tournament_id'][3:])].add(r['team_name'])
for y in ys:
    for t in teams[y]:elo.setdefault(ch(t),E0.get(ch(t),1410));elo[ch(t)]+=BUMP.get((ch(t),y),0);pre[y,t]=elo[ch(t)]
    for r in [r for r in M if r['tournament_id']==f'WC-{y}']:
        a,b=ch(r['home_team_name']),ch(r['away_team_name']);x,z=int(r['home_team_score']),int(r['away_team_score']);w=.5 if x==z else float(x>z)
        e=1/(1+10**((elo[b]-elo[a])/400));d=38*(1+min(3,abs(x-z))*.2)*(w-e);elo[a]+=d;elo[b]-=d
    for t in teams[y]:post[y,t]=elo[ch(t)];elo[ch(t)]=elo[ch(t)]*.9+165
base=lambda y,t:max(68,min(88.5,77+((pre[y,t]*.5+post[y,t]*.5)-1540)/22))
AP=collections.Counter();ST=collections.Counter();GL=collections.Counter()
for r in R('player_appearances'):
    k=(int(r['tournament_id'][3:]),r['player_id']);AP[k]+=1;ST[k]+=r['starter']=='1'
G=R('goals')
for r in G:
    if r['own_goal']=='0':GL[int(r['tournament_id'][3:]),r['player_id']]+=1
nc=collections.Counter(r['player_id'] for r in S)
cur=lambda a:-(24-a)*1.5 if a<24 else 0 if a<=31 else -(a-31)*1.5
POS={'GK':'G','DF':'D','MF':'M','FW':'A'};PF={}
def st(y,r):
    i=r['player_id'];b=PL[i]['birth_date'];a=y-int(b[:4]) if b[:4].isdigit() else 26
    s=base(y,r['team_name'])-2;mx=max([v for (yy,j),v in ST.items() if yy==y] or [0]) if 0 else 0
    if y>=1970:s+=[-4,-2,0,1,2,2,3,3][min(7,ST[y,i]+(AP[y,i]>0))] if ST[y,i]<=6 else 3
    else:s+=1 if (r['shirt_number'] not in('0','') and int(r['shirt_number'])<=11) else 0 if r['shirt_number']=='0' else -2
    s+=min(3,GL[y,i]*.8)+(nc[i]-1)*.8+(sum(map(ord,i))%5-2)*.6
    if i in star:s=max(star[i]+cur(a)*(1 if a>31 else .9),min(s,star[i]))
    return max(62,min(98,round(s)))
ids={};pl=[];sq={}
pos=collections.defaultdict(collections.Counter)
for r in S:pos[r['player_id']][POS[r['position_code']]]+=1
from collections import OrderedDict
def fixn(i):
    n,b,t=nm[i];return FIX.get((t,n,b)) or FIX.get((t,n)) or n
for y in ys:
    sq[y]=OrderedDict()
    for r in [r for r in S if r['tournament_id']==f'WC-{y}']:
        i=r['player_id']
        if i not in ids:
            b=PL[i]['birth_date'][:4];ids[i]=len(pl);o=pos[i].most_common(1)[0][0];pl.append([fixn(i),int(b) if b.isdigit() else 0,o])
        l=sq[y].setdefault(r['team_name'],[]);e=(ids[i],st(y,r))
        if e[0] not in [q[0] for q in l]:l.append(e)
# jogos
QT=R('qualified_teams');GS=R('group_standings');out=[]
for r in GS:
    if r['stage_name'] in('first round','first group stage'):r['stage_name']='group stage'
gl=collections.defaultdict(list)
for r in G:
    mn=int(r['minute_regulation'] or 0);side=0 if r['home_team']=='1' else 1
    n=fixn(r['player_id']) if r['player_id'] in nm else r['family_name']
    gl[r['match_id']].append([mn,side,(ids.get(r['player_id'],n)),1 if r['penalty']=='1' else 2 if r['own_goal']=='1' else 0])
T=R('tournaments')
for y in ys:
    tl=list(sq[y]);ti={t:k for k,t in enumerate(tl)};ms=[r for r in M if r['tournament_id']==f'WC-{y}'];ms.sort(key=lambda r:(r['match_date'],r['match_id']))
    gs=[r for r in GS if r['tournament_id']==f'WC-{y}'];posn={(r['stage_name'],r['team_name']):(r['group_name'],int(r['position'])) for r in gs}
    gn=[];groups=[]
    for r in gs:
        k=(r['stage_name'],r['group_name'])
        if k not in gn:gn.append(k);groups.append([int(r['stage_number']),r['group_name'],[]])
        groups[gn.index(k)][2].append(ti[r['team_name']])
    adv={}
    for r in gs:
        if r['advanced']=='1':adv.setdefault((r['stage_name'],r['group_name']),[]).append(int(r['position']))
    nodes=[];po=[];last={};pairs=set();byko={}
    for r in ms:
        h,a=r['home_team_name'],r['away_team_name'];x,z=int(r['home_team_score']),int(r['away_team_score']);pn=[int(r['home_team_score_penalties']),int(r['away_team_score_penalties'])] if r['penalty_shootout']=='1' else 0
        ko=r['knockout_stage']=='1' and 'group' not in r['stage_name'] and r['stage_name']!='final round';stg=r['stage_name']
        w=0 if (x,(pn or [0])[0])>(z,(pn or [0,0])[1]) else 1
        g=sorted(gl[r['match_id']])
        if r['replay']=='1':
            k=byko[frozenset((h,a)),stg];n=nodes[k];flip=n['T']!=[ti[h],ti[a]];sc=[z,x] if flip else [x,z]
            n['rp']=n['s'][:];n['g0']=n['g'];n['s']=sc;n['et']=0;n['g']=[[q[0],1-q[1] if flip else q[1],q[2],q[3]] for q in g];n['d2']=r['match_date'][5:]
            continue
        if not ko:
            sg=stg;k=(sg,frozenset((h,a)))
            if k in pairs:po.append([ti[h],ti[a],x,z,int(r['extra_time']=='1'),g]);continue
            pairs.add(k)
            def slot(t):
                l=last.get(t)
                if l is None or l[1]==sg:
                    # mesma fase
                    for q in range(len(nodes)-1,-1,-1):
                        if nodes[q]['k']==gn.index((sg,posn[sg,t][0])):
                            for j in(0,1):
                                if nodes[q]['T'][j]==ti[t]:return nodes[q]['q'][j]
                    return ['t',ti[t]]
                return ['g',gn.index((l[1],posn[l[1],t][0])),posn[l[1],t][1]]
            q=[slot(h),slot(a)];nodes.append(dict(d=r['match_date'][5:],k=gn.index((sg,posn[sg,h][0])),T=[ti[h],ti[a]],s=[x,z],et=0,p=0,g=g,q=q,st=''))
            last[h]=('g',sg);last[a]=('g',sg)
        else:
            def slot(t):
                l=last.get(t)
                if l is None:return ['t',ti[t]]
                if l[0]=='g':return ['g',gn.index((l[1],posn[l[1],t][0])),posn[l[1],t][1]]
                n=nodes[l[1]];wi=n['w'];return ['w' if n['T'][wi]==ti[t] else 'l',l[1]]
            q=[slot(h),slot(a)];nodes.append(dict(d=r['match_date'][5:],k=-1,T=[ti[h],ti[a]],s=[x,z],et=int(r['extra_time']=='1'),p=pn,g=g,q=q,st=stg,w=w));byko[frozenset((h,a)),stg]=len(nodes)-1
            last[h]=last[a]=('k',len(nodes)-1)
        if r['replayed']=='1':
            rr=[q for q in ms if q['replay']=='1' and {q['home_team_name'],q['away_team_name']}=={h,a}][0]
            hs=int(rr['home_team_score']) if rr['home_team_name']==h else int(rr['away_team_score']);as_=int(rr['away_team_score']) if rr['home_team_name']==h else int(rr['home_team_score'])
            nodes[-1]['w']=0 if hs>as_ else 1
    # quem avança por grupo
    used=collections.defaultdict(set)
    for n in nodes:
        for q in n['q']:
            if q[0]=='g':used[q[1]].add(q[2])
    tr=[r for r in T if r['tournament_id']==f'WC-{y}'][0]
    SC={'round of 32':'D','round of 16':'R','quarter-finals':'Q','semi-finals':'S','third-place match':'T','final':'F','':''}
    perf={r['team_name']:r['performance'] for r in QT if r['tournament_id']==f'WC-{y}'}
    out.append([y,[tl.index(tr['host_country'])] if tr['host_country'] in tl else [tl.index(h.strip()) for h in re.split(',| and ',tr['host_country'].replace('Korea, Japan','South Korea, Japan')) if h.strip() in tl],ti[tr['winner']],[[t,','.join(f'{i}.{s}' for i,s in sq[y][t]),perf[t]] for t in tl],
      [[g[0],g[1],g[2],sorted(used[k])] for k,g in enumerate(groups)],
      [[n['d'],n['k'],n['T'],n['s'],n['et'],n['p'],n['g'],n['q'],SC[n['st']]]+([n['rp'],n['d2'],n['g0']] if 'rp' in n else []) for n in nodes],po])
    exp=len(ms);print(y,len(nodes),len(po),exp,out[-1][1],'grupos',[len(g[2]) for g in groups],'av',[g[3] for g in out[-1][4]][:8],'força',sorted([(round(base(y,t)),t) for t in tl],reverse=True)[:6],file=sys.stderr)
ex=[]
for l in open('extras.txt'):
    if ':' not in l:continue
    t,x=l.split(':',1)
    for z in x.strip().split(','):
        m=re.match(r'\s*(.+) (\d{4}) ([GDMF]) (\d+)(?: (\d\d)-(\d\d))?$',z);assert m,z
        n,b,o,p,f,u=m.groups();Y=lambda v:int(v)+(1900 if int(v)>=30 else 2000)
        same=[q for i,k in ids.items() for q in [pl[k]] if nm[i][2]==ch(t) and q[0]==n and abs(q[1]-int(b))<4]
        al=pl.index(same[0]) if same else -1
        ex.append([ch(t),n,int(b),'A' if o=='F' else o,int(p)]+([Y(f),Y(u)] if f else [0,0])+[al])
n1=len(ex);lx=[]
# gerado por pos/gera.py; só acrescentar linhas no fim, os jogos guardados usam a posição
for l in open('extras2.txt'):
    t,n,bb,o,d,p,f,u=l.rstrip('\n').split('|')
    same=[q for i,k in ids.items() for q in [pl[k]] if nm[i][2]==t and q[0]==n and abs(q[1]-int(bb))<4]
    ex.append([t,n,int(bb),o,int(p),int(f),int(u),pl.index(same[0]) if same else -1]);lx.append(d)
stars={ids[i]:p for i,p in star.items()}
js='const PJ='+json.dumps('\n'.join(f'{a}|{b}|{c}' for a,b,c in pl),ensure_ascii=False)+';\nconst COPAS='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\nconst EXTRA='+json.dumps(ex,ensure_ascii=False,separators=(',',':'))+';\nconst ESTR='+json.dumps(stars,separators=(',',':'))+';\n'
open('g/dados.js','w').write(js);print(len(js),len(pl),len(ex),len(stars),file=sys.stderr)
# posição detalhada: Copas de 1970 em diante vêm da fonte (quem foi titular); Brasil e extras, à mão em posicoes.txt
GR={'D':'zed','M':'vcolr','A':'pqas','G':''}
MP={'D':dict(CB='z',SW='z',DM='z',LB='e',LWB='e',LM='e',RB='d',RWB='d',RM='d'),'M':dict(DM='v',CM='c',AM='o',SS='o',LM='l',LW='l',LWB='l',RM='r',RW='r',RWB='r'),'A':dict(LW='p',LM='p',RW='q',RM='q',CF='a',LF='a',RF='a',SS='s',AM='s'),'G':{}}
cp=collections.defaultdict(collections.Counter)
for r in R('player_appearances'):
    k=ids.get(SAME.get(r['player_id'],r['player_id']))
    if k is not None:
        v=MP[pl[k][2]].get(r.get('position_code'))
        if v:cp[k][v]+=1
import fontes
D_,T_=fontes.carrega()
MP['D'].update(CM='z',LW='e',RW='d');MP['M'].update(CB='v',SW='v',LB='l',RB='r',CF='o',LF='o',RF='o');MP['A'].update(CM='s',DM='s')
def fonte(i,k):
    r=PL[i];n=[nm[i][0],pl[k][0],(r.get('given_name','')+' '+r.get('family_name','')).replace('not applicable','')];return MP[pl[k][2]].get(fontes.acha(D_,T_,n,r['birth_date']),'.') if pl[k][2]!='G' else '.'
FO={k:fonte(i,k) for i,k in ids.items()}
sb=[(FO[k] if FO.get(k,'.')!='.' else cp[k].most_common(1)[0][0] if cp[k] else '.') for k in range(len(pl))]
ig=[(cp[k].most_common(1)[0][0],FO[k]) for k in FO if cp[k] and FO[k]!='.'];print('concordância',sum(a==b for a,b in ig),len(ig),file=sys.stderr);sx=['.']*n1+lx;sec=None;ruim=[]
for l in open('posicoes.txt'):
    l=l.strip()
    if l[:1]=='@':sec=l;continue
    if sec=='@BR':
        y,l=l.split(': ',1);el=[ids_ for ids_,_ in sq[int(y)]['Brazil']]
    if sec=='@MUNDO':te,l=l.split(': ',1);el=list({k for v in sq.values() for t,q in v.items() if t==te for k,_ in q})
    for z in l.split(', '):
        n,c=z.rsplit(' ',1);n,_,b=n.partition('/')
        if sec in('@BR','@MUNDO'):
            q=[k for k in el if pl[k][0]==n];ok=len(q)==1 and c in GR[pl[q[0]][2]]
            if ok:sb[q[0]]=c
        else:
            q=[k for k,e in enumerate(ex[:n1]) if e[1]==n and (not b or str(e[2])==b)];ok=len(q)==1 and c in GR[ex[q[0]][3]]
            if ok:sx[q[0]]=c
        if not ok:ruim.append(z)
print('posições sem par',ruim,'extras sem posição',[e[1] for e,c in zip(ex,sx) if c=='.' and e[3]!='G'],'cobertura',sum(c!='.' for c in sb),'de',len(sb),file=sys.stderr)
for y in(1958,1970,1978,1982,1986,1990,1994,1998,2002,2006,2010,2014,2018,2022,2026):
    a=[k for t in sq[y].values() for k,_ in t if pl[k][2]!='G'];print(y,round(100*sum(sb[k]!='.' for k in a)/len(a)),'%',end=' ',file=sys.stderr)
print([pl[k][0] for t in [sq[y].get('Brazil',[]) for y in sq] for k,_ in t if sb[k]=='.' and pl[k][2]!='G'],file=sys.stderr)
open('g/dados.js','a').write("const SBP='"+''.join(sb)+"',SBX='"+''.join(sx)+"';\n")

if '-v' in sys.argv:
    seen=set()
    for y in(1994,1998,2002,2006,2010,2014,2018,2022,2026):
        print('##',y)
        for t,l in sq[y].items():
            m=[f"{pl[k][0]} {pl[k][2]}" for k,_ in l if sb[k]=='.' and pl[k][2]!='G' and k not in seen];seen|={k for k,_ in l}
            if m:print(t+': '+', '.join(m))
# alas: quem fez lateral e meio pela beirada (fonte: jogos de Copa; Brasil também à mão)
ALA=set()
for r in R('player_appearances'):
    k=ids.get(SAME.get(r['player_id'],r['player_id']));c=r.get('position_code')
    if k is None or int(r['tournament_id'][3:])<1986:continue
    if pl[k][2]=='D' and sb[k] in'ed' and c in('LM','RM','LWB','RWB','LW','RW') or pl[k][2]=='M' and c in('LB','RB','LWB','RWB'):ALA.add(k)
br={k for v in sq.values() for k,_ in v.get('Brazil',[])}
MAO='Júnior_Capacete Josimar Branco Jorginho Mazinho Cafu Leonardo Zé_Roberto Roberto_Carlos Júnior Belletti Cicinho Gilberto Maicon Michel_Bastos Dani_Alves Marcelo Maxwell'.split()
for n in MAO:
    q=[k for k in br if pl[k][0]==n.replace('_',' ') and pl[k][2] in'DM'];print('ala?',n,len(q),file=sys.stderr) if len(q)!=1 else ALA.add(q[0])
AX=[k for k,e in enumerate(ex) if e[1] in('Athirson','Serginho','Léo','Fábio Aurélio','André Santos','Caio Henrique','Renan Lodi','Dedê') and e[3]=='D']
print('alas',len(ALA),len(AX),sorted(pl[k][0] for k in ALA&br),[pl[k][0] for k in sorted(ALA)][::9],file=sys.stderr)
open('g/dados.js','a').write('const ALAS='+json.dumps(sorted(ALA)+[50000+k for k in AX],separators=(',',':'))+';\n')
