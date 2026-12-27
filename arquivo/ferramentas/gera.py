import csv,collections,re,sys,json,math,subprocess,difflib,random
sys.path[:0]=['/home/claude/copa','/home/claude/copa/pos']
import os;os.chdir('/home/claude/copa')
from fontes import nz,sim,T
from casa import linhas
B='pos/'
D=json.loads(subprocess.run(['node','-e','eval(require("fs").readFileSync("g/dados.js","utf8").replace(/const /g,"var "));console.log(JSON.stringify([COPAS.map(c=>[c[0],c[3].map(t=>[t[0],t[1]])]),PJ.split("\\n").map(l=>l.split("|")),EXTRA]))'],capture_output=True,text=True).stdout)
COP,PJ,EX=D;EX=[e for e in EX if not e[5] or True]
CH={'DR Congo':'Zaire','West Germany':'Germany','Russia':'Soviet Union','Czech Republic':'Czechoslovakia','Serbia and Montenegro':'Yugoslavia','Serbia':'Yugoslavia'};ch=lambda t:CH.get(t,t)
SQ={(y,ch(t)):[tuple(map(int,z.split('.'))) for z in l.split(',')] for y,ts in COP for t,l in ts}
YS=collections.defaultdict(list)
for y,n in SQ:YS[n].append(y)
base={k:sum(sorted([s for _,s in v],reverse=True)[:16])/16 for k,v in SQ.items()}
cur=lambda a:-(24-a)*1.5 if a<24 else 0 if a<=31 else -(a-31)*1.5
# quem já está: por nação, com data exata da fonte
from collections import defaultdict
jS=defaultdict(list);jg=defaultdict(set)
for r in csv.DictReader(open('src/players.csv')):pass
PLs={r['player_id']:r for r in csv.DictReader(open('src/players.csv'))}
sqs=list(csv.DictReader(open('src/squads.csv')))
import w26
X26=w26.dados(PLs,[r for r in sqs if 'Women' not in r['tournament_name']])
wc_dob=defaultdict(list)
for r in [r for r in sqs if 'Women' not in r['tournament_name']]+X26.get('squads',[]):
    p=PLs[r['player_id']];n=(p.get('given_name','')+' '+p.get('family_name','')).replace('not applicable','');jS[ch(r['team_name'])].append((nz(n),p['birth_date']));wc_dob[p['birth_date']].append(nz(n))
for (y,n),v in SQ.items():
    for i,_ in v:jS[n].append((nz(PJ[i][0]),PJ[i][1]))
for e in EX:jS[e[0]].append((nz(e[1]),str(e[2])))
for n in jS:jS[n]=[(a,d) for a,d in {(tuple(a),d) for a,d in jS[n]}]
def ja(nac,nomes,d):
    for a,dd in jS[nac]:
        if len(d)==10 and dd==d:return True
        if not dd[:4].isdigit():dy=0
        else:dy=abs(int(dd[:4])-int(d[:4]))
        if dy>3:continue
        for n in nomes:
            if not n or not a:continue
            if sim(a,n)>=.99 and (min(len(a),len(n))>1 or dy<=1):return True
            if difflib.SequenceMatcher(None,''.join(sorted(a)),''.join(sorted(n))).ratio()>.86:return True
            if a[-1]==n[-1] and dy<=1 and a[0][:1]==n[0][:1]:return True
    return False
POS={'G':'G','D':'D','M':'M','A':'A','F':'A'}
MP={'D':dict(CB='z',SW='z',DM='z',LB='e',LM='e',RB='d',RM='d',CM='z',LW='e',RW='d'),'M':dict(DM='v',CM='c',AM='o',SS='o',LM='l',LW='l',RM='r',RW='r',CB='v',SW='v',LB='l',RB='r',CF='o'),'A':dict(LW='p',LM='p',RW='q',RM='q',CF='a',SS='s',AM='s',CM='s',DM='s'),'G':{}}
out=[];C=defaultdict(list) # candidatos por nação
# 1) à mão
ALIAS={'Cavém':'Domiciano Cavém','Santana':'Joaquim Santana','Hernâni':'Hernâni Ferreira da Silva','Rudolf Hiden':'Rudi Hiden','Friedrich Gschweidl':'Fritz Gschweidl','Jef Jurion':'Armand Jurion','Jef Vliers':'Joseph Vliers','Beto Alonso':'Norberto Alonso','Andy Egli':'André Egli','Bata':'Agustín Sauto Arana','Ivan Hitrec':'Ico Hitrec','Walenty Kisieliński':'Walerian Kisieliński','Albert De Hert':'Albert Dehert','Pedro Areso':'Pedro Pablo Areso Aramburu'}
EXATO={'Rudolf Hiden','Friedrich Gschweidl','Jef Jurion','Hernâni','Santana'}
pes=[r for r in csv.DictReader(open(B+'people.csv')) if r['type'] in('player','coach','manager') and r['date_of_birth'][:4].isdigit()]
MORTE={'Diogo Jota':2025,'Samuel Okwaraji':1989,'Július Schubert':1949,'Sándor Szűcs':1951,'Marco Angulo':2024,'Robert Enke':2009,'Valerio Bacigalupo':1949,'Aldo Ballarin':1949,'Dino Ballarin':1949,'Mario Rigamonti':1949,'Ezio Loik':1949,'Giuseppe Grezar':1949,'Virgilio Maroso':1949,'Guglielmo Gabetto':1949,'Franco Ossola':1949,'Eusebio Castigliano':1949,'Valentino Mazzola':1949,'Romeo Menti':1949,'Danilo Martelli':1949,'Ruggero Grava':1949,'Émile Bongiorni':1949,'Roger Grava':1949,'Piero Operto':1949,'Rubens Fadini':1949,'Matthias Sindelar':1939,'Karl Gall':1943,'Bruno Neri':1944,'Christian Atsu':2023,'Raphael Dwamena':2023,'Cheick Tioté':2017,'Luciano Re Cecconi':1977,'David Arellano':1927,'Isabelino Gradín':1944,'Tommy Taylor':1958,'Roger Byrne':1958,'Lutz Eigendorf':1983,'Jimmy Davis':2003,'Davide Astori':2018,'Antonio Puerta':2007,'Dani Jarque':2009,'Joe Gaetjens':1964,'Milutin Ivković':1943,'Miklós Fehér':2004,'Emiliano Sala':2019,'José Antonio Reyes':2019,'Senzo Meyiwa':2014,'Hrvoje Ćustić':2008,'Shai Kahila':2000}
MORTE={' '.join(nz(k)):v for k,v in MORTE.items()}
FEROE={'Jóannes Jakobsen','Mikkjal Danielsen','Abraham Løkin'}
NOMN={'Wales':['United Kingdom'],'Northern Ireland':['United Kingdom','Ireland'],'Scotland':['United Kingdom'],'England':['United Kingdom'],'Germany':['Germany','West Germany'],'East Germany':['German Democratic','Germany'],'Yugoslavia':['Yugoslavia','Serbia','Croatia','Bosnia','Montenegro','Slovenia','Macedonia','Kingdom of Serbs'],'Republic of Ireland':['Ireland'],'Czechoslovakia':['Czech','Slovak'],'Soviet Union':['Soviet','Russia','Ukraine'],'Zaire':['Congo'],'Dutch East Indies':['Indonesia','Dutch East','Netherlands'],'United States':['United States'],'Netherlands':['Netherlands'],'Turkey':['Turkey','Ottoman'],'Curaçao':['Curaçao','Netherlands'],'Ivory Coast':['Ivory'],'China':['China']}
def daq(n,x):return any(k in x for k in NOMN.get(n,[n]))
gol=defaultdict(collections.Counter);ga=defaultdict(list)
for r in csv.DictReader(open(B+'dl/intl/goalscorers.csv')):
    if r['own_goal']!='TRUE':t={'Germany':'Germany','German DR':'East Germany'}.get(r['team'],ch(r['team']));k=' '.join(nz(r['scorer']));gol[t][k]+=1;ga[t,k].append(int(r['date'][:4]))
porano=defaultdict(list);pp=[r for r in csv.DictReader(open(B+'pp.csv')) if r['date_of_birth']]
for r in pes:porano[int(r['date_of_birth'][:4])].append((nz(r['name']),nz(r['full_name']),r['date_of_birth'][:10],r['nationality'],r['position_detail'] or r['position']))
for r in pp:porano[int(r['date_of_birth'][:4])].append((nz(r['player_name']),nz(r['name_in_home_country']),r['date_of_birth'][:10],r['citizenship'],r['position'].split(' - ')[-1]))
nao=[];feitos=0
for t,n,b,o,p,f,u in linhas('maos.txt'):
    if p=='1':continue
    n0=nz(ALIAS.get(n,n));b=int(b);t=ch(t);best=None
    for dy in(0,1,-1,2,-2,3,-3,5,-5,7,-7):
        for a,fn,d,na,ps in porano[b+dy]:
            s=max(sim(n0,a) if len(a)>1 or dy==0 else 0,.0);ex=(a==n0)+.0
            s2=s if min(len(n0),len(a))>1 else (1 if a==n0 else .0)
            if fn and s2<.99 and sim(n0,fn)>=.99 and len(n0)>1:s2=1
            if abs(dy)>1 and a!=n0:continue
            if s2>=.99 and (daq(t,na) or n in EXATO or (a==n0 and dy==0)):
                q=(a!=n0,abs(dy));
                if best is None or q<best[0]:best=(q,d,ps)
    if not best:
        k=[y for y in ga.get((t,' '.join(n0)),[]) if 17<=y-b<=37]
        if len(k)>=1:best=((1,0),str(b),'')
    if not best:nao.append((t,n,b));continue
    d=best[1]
    if ja(t,[n0],d):continue
    Yf=lambda v:int(v)+(1900 if int(v)>=30 else 2000)
    o=POS[o];feitos+=1;C[t].append(dict(n=n,b=int(d[:4]),o=o,p=int(p),f=Yf(f) if f else int(d[:4])+18,u=Yf(u) if u else int(d[:4])+(38 if o=='G' else 35),l=MP[o].get(T.get(best[2]),'.'),src='mão',d=d));jS[t].append((tuple(n0),d))
print('mão',feitos,'não confirmados',len(nao),nao)
# 2) Transfermarkt
nome2t={'United States':'United States','South Korea':'Korea, South','North Korea':'Korea, North','Ivory Coast':"Cote d'Ivoire",'Republic of Ireland':'Ireland','Bosnia and Herzegovina':'Bosnia-Herzegovina','Turkey':'Türkiye','Soviet Union':'Russia','Yugoslavia':'Serbia','Czechoslovakia':'Czech Republic','Zaire':'DR Congo','Curaçao':'Curacao'}
P={r['player_id']:r for r in pp};NTM={r['key_transfermarkt']:r['name'] for r in pes if r['key_transfermarkt']};nat=defaultdict(list)
for r in csv.DictReader(open(B+'dl/nat.csv')):
    if r['player_id'] in P:nat[r['team_id']].append((r['player_id'],int(float(r['matches'] or 0)),int(float(r['goals'] or 0))))
top={}
for t,v in nat.items():
    c=collections.Counter(P[i]['citizenship'].split('  ')[0].strip() for i,_,_ in v).most_common(1)[0][0];m=sorted((x[1] for x in v),reverse=True)[:5];top.setdefault(c,[]).append((sum(m),len(v),t))
mv=defaultdict(list)
for r in csv.DictReader(open(B+'dl/mv.csv')):mv[r['player_id']].append((r['date_unix'][:10],float(r['value'] or 0)))
INF=lambda y:1.09**(2020-max(2004,min(2026,y)))
tid={}
for n in YS:
    c=nome2t.get(n,n);
    if c in top:tid[n]=max(top[c])[2]
    else:print('sem equipa TM',n)
def pico(i):
    v=[(x*INF(int(d[:4])),d) for d,x in mv.get(i,[]) if x>0];return max(v)[0] if v else 0
# calibragem com quem já tem força
dob=defaultdict(list)
for t,i in tid.items():
    for pid,m,g in nat[i]:dob[t,P[pid]['date_of_birth'][:10]].append((pid,m,g))
import numpy as np
XA=[];YA=[];XB=[];YB=[];vis={}
PB={}
for r in [r for r in sqs if 'Women' not in r['tournament_name']]+X26.get('squads',[]):
    PB[(int(r['tournament_id'][3:]),ch(r['team_name']),r['player_id'])]=PLs[r['player_id']]['birth_date']
nomeid=defaultdict(list)
for (y,t),v in SQ.items():
    for i,s in v:nomeid[y,t].append((nz(PJ[i][0]),PJ[i][1],s))
for (y,t,_),d in PB.items():
    if y<1994:continue
    q=dob.get((t,d))
    if not q or len(q)>1:continue
    pid,m,g=q[0];a=nz(P[pid]['player_name']);w=[s for n,b,s in nomeid[y,t] if b==d[:4] and sim(a,n)>=.5]
    if len(w)!=1:continue
    s=w[0]-cur(y-int(d[:4]));z=pico(pid);lc=math.log10(max(1,m))
    if z>1e5 and int(d[:4])>1974:XA.append([1,base[y,t],math.log10(z),lc]);YA.append(s)
    XB.append([1,base[y,t],lc]);YB.append(s)
ka=np.linalg.lstsq(np.array(XA),np.array(YA),rcond=None)[0];kb=np.linalg.lstsq(np.array(XB),np.array(YB),rcond=None)[0]
print('calibragem',len(XA),ka.round(2),'erro',np.std(np.array(XA)@ka-YA).round(2),len(XB),kb.round(2),np.std(np.array(XB)@kb-YB).round(2))
MO={'Goalkeeper':'G','Defender':'D','Midfield':'M','Attack':'A'}
FLIP={'South Korea','North Korea','China'}
for t,i in tid.items():
    if t=='Brazil':continue
    for pid,m,g in nat[i]:
        r=P[pid];d=r['date_of_birth'][:10];o=MO.get(r['main_position']) or MO.get(r['position'].split(' - ')[0])
        if m<2 or not o or int(d[:4])<1940:continue
        nm=re.sub(r'\s*\(\d+\)$','',r['player_name']).strip();nw=NTM.get(pid,'');usa=bool(nw) and (not nm or len(nz(nw))<=len(nz(nm)) and sim(nz(nw),nz(nm))>=.99);nm=nw if usa else nm
        if not nm:continue
        N=[nz(nm),nz(r['name_in_home_country'])]
        if any(sim(a,N[0])>=.5 for a in wc_dob.get(d,[])) or ja(t,N,d):continue
        if t in FLIP and not usa and ' ' in nm:q=nm.split(' ');nm=' '.join(q[1:]+q[:1])
        z=pico(pid);b=int(d[:4]);f=b+19;u=b+(38 if o=='G' else 34);v=[x for x in mv.get(pid,[]) if x[1]>0]
        at=v and max(v)[0]>='2024-06'
        if v and b>=1985:f=max(f,int(min(v)[0][:4]));u=min(u,2027 if at else int(max(v)[0][:4]))
        elif v:u=min(u,max(int(max(v)[0][:4]),b+31))
        if b>=1985 and not v:continue
        if r['date_of_death'][:4].isdigit():u=min(u,int(r['date_of_death'][:4])-1)
        el=[y for y in YS[t] if f<=y<=u]
        if not el:continue
        bb=sum(base[y,t] for y in el)/len(el);lc=math.log10(max(1,m))
        s=(ka@[1,bb,math.log10(z),lc] if z>1e5 and b>1974 else kb@[1,bb,lc])-1
        s=min(s,max(base[y,t] for y in el)+3,89);C[t].append(dict(n=nm,b=b,o=o,p=round(max(62,s)),f=f,u=u,l=MP[o].get(T.get(r['position'].split(' - ')[-1]),'.'),src='tm',d=d,m=m,el=el));jS[t].append((tuple(N[0]),d))
# 3) antigos, da Wikidata
kn=lambda r:r['key_national_football_teams'] or r['key_eu_football_info']
MW=lambda s:next((v for k,v in(('goal','G'),('back','D'),('defend','D'),('sweep','D'),('stopper','D'),('libero','D'),('half','M'),('midf','M'),('play','M'),('wing','A'),('forw','A'),('strik','A'),('attack','A')) if k in s.lower()),None)
for r in pes:
    b=int(r['date_of_birth'][:4])
    if b>1972 or r['type']!='player':continue
    a=nz(r['name']);k=' '.join(a);o=MW(r['position'] or '') or MW(r['position_detail'] or '')
    if r['name'] in FEROE or a[-1:]==['kubala']:continue
    if not o or len(a)<1:continue
    for t in YS:
        if t in('Brazil','England','Wales','Scotland','Northern Ireland') or not daq(t,r['nationality']):continue
        if t=='East Germany' and 'Democratic' not in r['nationality']:continue
        if t=='Germany' and 'Democratic' in r['nationality']:continue
        if t in('Curaçao','Dutch East Indies') and 'Curaçao' not in r['nationality'] and 'Indones' not in r['nationality'] and 'Dutch East' not in r['nationality']:continue
        gs=sum(1 for y in ga.get((t,k),[]) if 17<=y-b<=37)
        if not kn(r) and not gs:continue
        d=r['date_of_birth'][:10];f,u=b+20,b+(36 if o=='G' else 33);el=[y for y in YS[t] if f<=y<=u and y<=1994]
        if not el or ja(t,[a,nz(r['full_name'])],d) or any(sim(x,a)>=.5 for x in wc_dob.get(d,[])):continue
        bb=sum(base[y,t] for y in el)/len(el);C[t].append(dict(n=re.sub(r'\s*["“”].*?["“”]\s*',' ',r['name']).strip(),b=b,o=o,p=round(max(62,min(84,bb-7+min(6,2*math.log2(1+gs))))),f=f,u=u,l='.',src='wd',d=d,el=el,m=gs));jS[t].append((tuple(a),d))
for l in open('pesq.txt'):
    k,x=l.strip().split(':',1);t,y=k.rsplit(' ',1);y=int(y)
    for z in x.split(', '):
        m=re.match(r'\s*(.+) (\d{4}) ([GDMF])$',z);n,b,o=m.groups();a=nz(n);b=int(b);o=POS[o]
        if b and ja(t,[a],str(b)):continue
        if not b and any(sim(q,a)>=.99 and min(len(q),len(a))>1 for q,_ in jS[t]):continue
        yy=[q for q in YS[t] if abs(q-y)<=4]
        C[t].append(dict(n=n,b=b,o=o,p=round(max(62,base[y,t]-4)),f=min(yy) if not b else max(b+18,y-4),u=max(yy) if not b else min(b+36,y+8),l='.',src='wd',d=str(b),m=0));jS[t].append((tuple(a),str(b)))
# escolha por seleção e Copa
alt=json.loads(subprocess.run(['node','buraco.js','-j'],capture_output=True,text=True).stdout)
esc=[];rel=[]
for t,L in alt.items():
    sel=[c for c in C[t] if c['src']=='mão'];ids_={id(c) for c in sel}
    for y,n,g,dd,mm,aa,sz in L:
        el=[c for c in C[t] if c['f']<=y<=c['u']];key=lambda c:(-(c['p']+cur(y-c['b'])),c['n'])
        have={'G':g,'D':dd,'M':mm,'A':aa}
        for c in sel:
            if c['f']<=y<=c['u'] :have[c['o']]+=1
        auto=sorted([c for c in el if c['src']=='tm'],key=key)
        for c in auto[:10]:
            if id(c) not in ids_:sel.append(c);ids_.add(id(c));have[c['o']]+=1
        for o,need in(('G',3),('D',8),('M',8),('A',7)):
            for src in('tm','wd'):
                for c in sorted([c for c in el if c['src']==src and c['o']==o and id(c) not in ids_],key=key):
                    if have[o]>=need:break
                    sel.append(c);ids_.add(id(c));have[o]+=1
        rel.append((sum(have.values()),t,y,n,dict(have)))
    esc+=[(t,c) for c in sel]
rel.sort(key=lambda r:r[0]);print('novos',len(esc),collections.Counter(c['src'] for _,c in esc));print('pobres',[(r[1],r[2],r[0]) for r in rel if r[0]<12])
for t,c in esc:
    c['n']=c['n'].replace(',','').strip()
for t,c in esc:
    m=MORTE.get(' '.join(nz(c['n'])))
    if m:c['u']=min(c['u'],m-(0 if m==2014 else 1))
esc=[(t,c) for t,c in esc if any(c['f']<=y<=c['u'] for y in YS[t])]
json.dump([(t,{k:v for k,v in c.items() if k in('n','b','o','p','f','u','l','src','d','m')}) for t,c in esc],open('pos/novos.json','w'),ensure_ascii=False)

seen=set()
with open('extras2.txt','w') as f:
    for t,c in esc:
        k=(t,c['n'],c['b'])
        if k in seen:continue
        seen.add(k);f.write('|'.join(map(str,(t,c['n'],c['b'],c['o'],c['l'],c['p'],c['f'],c['u'])))+'\n')
print('gravados',len(seen))
