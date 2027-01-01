# Casa cada jogador do jogo com a carreira real. Só para consulta: usa bases baixadas em /home/claude/dl, que não estão no Git
#  th/player_performances.csv e salimt/: github.com/salimt/football-datasets (Transfermarkt) · cm0102-reborn/: github.com/Skallerup/cm0102-reborn
#  cm9798/: github.com/baskeyx/cm9798 · worldcup/: github.com/jfjelstul/worldcup · fala-professor/: as tendências já calculadas para o outro jogo
import csv,json,glob,collections,unicodedata,re,pickle,sys
csv.field_size_limit(10**9)
D='/home/claude/dl/';T=D+'salimt/datalake/transfermarkt/';R='/home/claude/shouldve-been-ours/'
f=lambda v:float(v or 0)
SUB=str.maketrans({'ø':'o','Ø':'o','đ':'d','Đ':'d','ł':'l','Ł':'l','ß':'ss','æ':'ae','Æ':'ae','ı':'i','œ':'oe','ð':'d','þ':'th','’':' ',"'":' ','-':' ','.':' ','ə':'e'})
def nz(s):return re.sub(r'[^a-z0-9 ]','',unicodedata.normalize('NFKD',(s or '').translate(SUB)).encode('ascii','ignore').decode().lower()).strip()
# ---- jogadores do SBO
SB=[]
for q in sorted(glob.glob(R+'dados/jogadores/*.json')):
    d=json.load(open(q))
    for p in d['jogadores']:SB.append({**p,'pais':d['pais']})
NP={'Soviet Union':{'Russia','Ukraine','Belarus','Georgia','Armenia','Azerbaijan','Kazakhstan','Uzbekistan','Moldova','Lithuania','Latvia','Estonia','Tajikistan','UdSSR','CSSR','Turkmenistan','Kyrgyzstan'},'Czechoslovakia':{'Czech Republic','Slovakia','CSSR'},'Yugoslavia':{'Serbia','Croatia','Bosnia-Herzegovina','Slovenia','Montenegro','North Macedonia','Kosovo','Jugoslawien (SFR)'},'Zaire':{'DR Congo'},'West Germany':{'Germany'},'Germany':{'Germany','East Germany (GDR)'},'East Germany':{'Germany','East Germany (GDR)'},'South Korea':{'Korea, South'},'North Korea':{'Korea, North'},'Ivory Coast':{"Cote d'Ivoire"},'Republic of Ireland':{'Ireland'},'Turkey':{'Türkiye','Turkey'},'Bosnia and Herzegovina':{'Bosnia-Herzegovina'},'Cape Verde':{'Cape Verde'},'Curaçao':{'Curacao'}}
paises=lambda k:NP.get(k,{k})|{k}
# ---- Transfermarkt
P={};IX=collections.defaultdict(list)
for x in csv.DictReader(open(T+'player_profiles/player_profiles.csv')):
    b=x['date_of_birth'][:4]
    if not b.isdigit():continue
    n=nz(re.sub(r'\(\d+\)','',x['player_name']));h=nz(x['name_in_home_country']);P[x['player_id']]=dict(n=n,h=h,b=int(b),c=set(re.split(r'\s{2,}|,|/',x['citizenship']))|{x['citizenship'],x['country_of_birth']},pos=x['position'])
    for w in set((n+' '+h).split()):IX[w].append(x['player_id'])
A=collections.defaultdict(collections.Counter);JA=collections.defaultdict(collections.Counter)
def yy(s):
    m=re.match(r'(\d{4})',s)
    if m:return int(m[1])
    m=re.match(r'(\d\d)/',s);return (lambda y:y+(1900 if y>40 else 2000))(int(m[1])) if m else 0
for x in csv.DictReader(open(D+'th/player_performances.csv')):
    i=x['player_id'];a=A[i];j=f(x['nb_on_pitch']);a['j']+=j;JA[i][yy(x['season_name'])]+=j
    for k,c in(('g','goals'),('a','assists'),('r','direct_red_cards'),('r2','second_yellow_cards'),('p','penalty_goals'),('ca','yellow_cards')):a[k]+=f(x[c])
    a['gc']+=f(x['goals_conceded'])+f(x['clean_sheets'])
# Nem todo torneio tem os pênaltis registrados (no México de 1995 a 2004, quase nenhum). JP: jogos de cada um em torneios e épocas em que eles aparecem
TP=collections.defaultdict(lambda:[0,0]);JK=collections.defaultdict(list)
for x in csv.DictReader(open(D+'th/player_performances.csv')):
    k=(x['competition_id'],yy(x['season_name'])//5);TP[k][0]+=f(x['goals']);TP[k][1]+=f(x['penalty_goals']);JK[x['player_id']].append((k,f(x['nb_on_pitch'])))
JP={i:sum(j for k,j in l if TP[k][0]>=50 and TP[k][1]/TP[k][0]>=.03) for i,l in JK.items()}
NAC=collections.Counter()
for x in csv.DictReader(open(T+'player_national_performances/player_national_performances.csv')):NAC[x['player_id']]=max(NAC[x['player_id']],f(x['matches']))
PGK=lambda i:'oalkeeper' in P[i]['pos']
PO=lambda s:'G' if 'oalk' in s else {'D':'D','M':'M','A':'A'}.get(s[:1],'')
def tm(p):
    t=nz(p['nome']).split();o=[]
    if not t or not p['nasc']:return None
    c=paises(p['pais'])
    for i in set(IX.get(t[-1],[]))|(set(IX.get(t[0],[])) if len(t)>1 else set())|set(IX.get(''.join(t[:-1]),[])):
        q=P[i];d=abs(q['b']-p['nasc'])
        if d>1 or PGK(i)!=(p['linha']=='G') and q['pos']:continue
        w=set((q['n']+' '+q['h']).split())
        if not set(t)<=w:
            # Apelido ou grafia um pouco diferente: N'Golo e Ngolo, Andy e Andrew, William e Willian
            if ''.join(t)!=q['n'].replace(' ','') and not(len(t)>1 and len(q['n'].split())>1 and t[-1]==q['n'].split()[-1] and(t[0][:3]==q['n'].split()[0][:3]) and d==0 and(NAC[i]>0 or PO(q['pos'])==p['linha'])):continue
        na=any(k in c for k in q['c']) or any(z in ' '.join(q['c']) for z in c)
        if not na:continue
        ex=q['n']==' '.join(t)
        if len(t)==1 and not ex and q['n'].split()[-1]!=t[0] and q['n'].split()[0]!=t[0]:continue
        o.append((ex*2-d*1.5+(PO(q['pos'])==p['linha'])*.9+min(NAC[i],60)/20+min(A[i]['j'] if i in A else 0,400)/400,i))
    if not o:return None
    o.sort(reverse=True)
    # Dois parecidos e nada que desempate: fica sem dado
    if len(o)>1 and o[0][0]-o[1][0]<.8:return None
    return o[0][1]
# ---- CM 01/02 e 97/98
w=json.load(open(D+'cm0102-reborn/public/data/world-original.json'));CX=collections.defaultdict(list);NN={k:v for k,v in (w['nations'].items() if isinstance(w['nations'],dict) else enumerate(w['nations']))}
def nac(k):
    v=NN.get(k,NN.get(str(k)));return v if isinstance(v,str) else (v.get('name') if isinstance(v,dict) else (next((z for z in v if isinstance(z,str)),'') if v else ''))
for q in w['players']:
    at=w['ratings'].get(str(q[0]),{}).get('attrs')
    if not q[3] or not q[3][:4].isdigit() or not at or sum(1 for v in at if v)<30:continue
    n=nz((q[1] or'')+' '+(q[2] or ''))
    if n:CX[n.split()[-1]].append((n,int(q[3][:4]),nac(q[4]),q[6]=='GK',at))
def cm(p):
    t=nz(p['nome']).split();c={nz(z) for z in paises(p['pais'])};o=[q for q in CX.get(t[-1] if t else '',[]) if p['nasc'] and abs(q[1]-p['nasc'])<=1 and q[3]==(p['linha']=='G') and set(t)<=set(q[0].split())]
    if len(o)>1:o=[q for q in o if nz(q[2]) in c] or o
    return o[0][4] if len(o)==1 and (len(t)>1 or nz(o[0][2]) in c) else None
C98=collections.defaultdict(list)
for x in json.load(open(D+'cm9798/src/players.json')):
    if x['ability'] and x['attributes']['aggression']:C98[nz(x['firstName']+' '+x['secondName']).split()[-1]].append(x) if nz(x['firstName']+' '+x['secondName']) else 0
def c98(p):
    t=nz(p['nome']).split()
    if not t or not(1958<=(p['nasc'] or 0)<=1980):return None
    o=[x for x in C98.get(t[-1],[]) if set(t)<=set(nz(x['firstName']+' '+x['secondName']).split()) and nz(x['nation']) in {nz(z) for z in paises(p['pais'])} and (x['positions']['goalkeeper']>0)==(p['linha']=='G')]
    return o[0]['attributes'] if len(o)==1 else None
# ---- todas as Copas até 2022
W=D+'worldcup/data-csv/';ld=lambda n:[x for x in csv.DictReader(open(W+n+'.csv')) if "Men's" in x['tournament_name']]
BI={x['player_id']:(nz((x['given_name']+' ' if x['given_name']!='not applicable' else '')+x['family_name']),int(x['birth_date'][:4]) if x['birth_date'][:4].isdigit() else 0) for x in csv.DictReader(open(W+'players.csv')) if x['female']=='0'}
if __name__=='__main__':
    import io
    FP={}
    for p in json.load(open('/home/claude/fala-professor/dados/tendencias.json'))['jogadores']:[FP.setdefault(w,[]).append(p) for w in set(nz(p['nome']).split())]
    o=[];c=collections.Counter()
    for p in SB:
        i=tm(p);q=dict(id=p['id'],nome=p['nome'],pais=p['pais'],nasc=p['nasc'] or 0,linha=p['linha'],pos=p.get('posicao'),al=p.get('mesmo'),irmao=p.get('irmao'),forca=max([p.get('auge',0),p.get('forca',0)]+list((p.get('notas') or {}).values())),tm=i,a=dict(A[i]) if i and i in A else None,ja=dict(JA[i]) if i and i in A else None,jp=JP.get(i,0) if i else 0,cm=cm(p),c98=c98(p))
        t=set(nz(p['nome']).split());l=[z for w in t for z in FP.get(w,[]) if abs(z['nasc']-q['nasc'])<=1 and(z['linha']=='G')==(p['linha']=='G') and(set(nz(z['nome']).split())<=t or t<=set(nz(z['nome']).split()))];l=list({z['nome']+str(z['nasc']):z for z in l}.values())
        # Nome de uma palavra só no outro jogo (Ronaldo, Silva) só vale se aqui ele também for conhecido assim, ou se for o sobrenome e a linha for a mesma
        l=[z for z in l if nz(z['nome'])==nz(p['nome']) or len(nz(z['nome']).split())>1 or nz(z['nome'])==nz(p['nome']).split()[-1] and z['linha']==p['linha'] and z['nasc']==q['nasc']];q['fp']=l[0] if len(l)==1 else None
        o.append(q);c[('<60' if q['nasc']<1960 else '>=60','TM60' if q['a'] and q['a']['j']>=60 else 'TM' if i else 'nota' if q['cm'] or q['c98'] else 'FP' if q['fp'] else 'nada')]+=1
    IN=collections.defaultdict(list);ids={q['tm'] for q in o if q['tm']}
    for x in csv.DictReader(open(T+'player_injuries/player_injuries_updated_20260929.csv')):
        if x['player_id'] in ids:IN[x['player_id']].append((yy(x['season_name']),x['injury_reason'].lower(),f(x['days_missed'])))
    pickle.dump((o,dict(IN)),open(D+'casados.pkl','wb'));print(len(o),sorted(c.items()))
    print('fortes de 1960 em diante sem nada',[(q['nome'],q['pais'],q['nasc']) for q in sorted(o,key=lambda q:-q['forca']) if q['nasc']>=1960 and not q['tm'] and not q['cm']][:60])
