# junta posições de várias fontes; a chave é data (ou ano) de nascimento + nome
import csv,collections,unicodedata,re,glob,difflib,os
B='/home/claude/copa/pos/'
def nz(s):
    s=unicodedata.normalize('NFKD',s.replace('ø','o').replace('Ø','O').replace('ł','l').replace('Ł','L').replace('đ','d').replace('Đ','D').replace('ı','i').replace('ß','ss').replace('æ','ae'));s=''.join(c for c in s if not unicodedata.combining(c)).lower();return re.sub(r'[^a-z ]',' ',re.sub(r"\(.*?\)|['’\-]",lambda m:' ' if m.group(0)[0] in'(-' else '',s)).split()
T={'Centre-Back':'CB','Sweeper':'SW','Left-Back':'LB','Right-Back':'RB','Defensive Midfield':'DM','Central Midfield':'CM','Attacking Midfield':'AM','Left Midfield':'LM','Right Midfield':'RM','Left Winger':'LW','Right Winger':'RW','Centre-Forward':'CF','Second Striker':'SS','centre-back':'CB','stopper':'CB','sweeper':'SW','libero':'SW','left back':'LB','left-back':'LB','right-back':'RB','defensive midfielder':'DM','central midfielder':'CM','attacking midfielder':'AM','playmaker':'AM','centre-forward':'CF','left winger':'LW','right winger':'RW','left midfielder':'LM','right midfielder':'RM'}
def sim(a,b):
    a,b=set(a),set(b)
    if not a or not b:return 0
    q=sum(1 for x in a if x in b or any(len(x)>4 and len(y)>4 and difflib.SequenceMatcher(None,x,y).ratio()>.8 for y in b))
    return q/min(len(a),len(b))
def carrega():
    d=collections.defaultdict(list)
    for r in csv.DictReader(open(B+'pp.csv')):
        k=T.get(r['position'].split(' - ')[-1])
        if k and r['date_of_birth']:d[r['date_of_birth'][:10]].append((nz(r['player_name'])+nz(r['name_in_home_country']),k,1))
    for r in csv.DictReader(open(B+'people.csv')):
        if len(r['date_of_birth'])<10:continue
        k=T.get(r['position_detail']) or T.get(r['position'])
        if k:d[r['date_of_birth'][:10]].append((nz(r['name'])+nz(r['full_name']),k,2))
    t=collections.defaultdict(collections.Counter)
    for f in glob.glob(B+'tr/*.csv'):
        for r in csv.DictReader(open(f)):
            k=T.get(r['position'])
            try:b=int(float(r['year']))-int(float(r['age']))
            except:continue
            if k:t[' '.join(nz(r['player_name']))][b,k]+=1
    return d,t
def acha(d,t,nomes,data):
    a=[x for n in nomes for x in nz(n)]
    if len(data)==10:
        c=sorted([(-sim(a,n),p,k) for n,k,p in d.get(data,[]) if sim(a,n)>=.5])
        if c:return c[0][2]
        y,m,dd=data.split('-')
        if int(dd)<=12:
            c=sorted([(-sim(a,n),p,k) for n,k,p in d.get(f'{y}-{dd}-{m}',[]) if sim(a,n)>=.99])
            if c:return c[0][2]
    if data[:4].isdigit():
        for n in nomes:
            q=t.get(' '.join(nz(n)));c=collections.Counter()
            if q:
                for (b,k),v in q.items():
                    if abs(b-int(data[:4]))<=1:c[k]+=v
                if c:return c.most_common(1)[0][0]
        # nome igual e só um ano de diferença na data
        if len(data)==10 and len(set(a))>1:
            pass
