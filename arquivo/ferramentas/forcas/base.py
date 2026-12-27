import json,re,csv,glob,collections,pickle,sys,math
import numpy as np
csv.field_size_limit(10**9);sys.argv=['x']
exec(open("cruza.py").read().split("TN={")[0])
R=lambda f,e='utf-8-sig':csv.DictReader(open(f,encoding=e,errors='replace'))
EA={}
def add(i,e,ov,nome,nat,ano,pos):
    nome=nome.encode('cp1252','ignore').decode('utf-8','ignore') if 'Ã' in nome else nome;nome=re.sub(r'^\d+\s*','',nome);p=EA.setdefault(i,dict(n=set(),nat=set(),b=collections.Counter(),r={},pos=pos))
    p['n'].add(nome);p['nat'].add(nat);p['r'][e]=max(ov,p['r'].get(e,0))
    if ano:p['b'][ano]+=1
def rel(e):return 2000+e-1
for e in range(7,15):
    for r in R(f'bd{e:02d}.csv'):
        try:ov=int(float(r['bov']))
        except:continue
        slug=r['player_url'].split('/')[3].replace('-',' ') if r['player_url'].count('/')>3 else r['short_name']
        try:a=rel(e)-int(r['age'])
        except:a=None
        add(r['sofifa_id'],e,ov,slug,r['nationality'],a and a-.5,r['player_positions'])
for e in(15,18,19,20,22):
    for r in R(f'p{e}.csv'):
        if not r['overall']:continue
        m=re.search(r'(19|20)\d\d',r['dob']);add(r['sofifa_id'],e,int(r['overall']),r['long_name'],r['nationality_name'],int(m.group()) if m else None,r['player_positions']);EA[r['sofifa_id']]['n'].add(r['short_name']);EA[r['sofifa_id']]['d']=m and int(m.group())
for r in R('p23.csv'):add(r['ID'],23,int(r['Overall']),r['Name'],r['Nationality'],2022-int(r['Age'])-.5,'')
for r in R('fc26.csv'):
    add(r['player_id'],26,int(r['overall']),r['long_name'],r['nationality_name'],int(r['dob'][:4]),r['player_positions']);EA[r['player_id']]['n'].add(r['short_name']);EA[r['player_id']]['d']=int(r['dob'][:4])
print('EA jogadores',len(EA),'com ano certo',sum('d' in p for p in EA.values()),'com TM',sum(bool(p.get('tm')) for p in EA.values()))
for e in(7,10,11,14,15,18,19,22,23,26):
    v=sorted((p['r'][e] for p in EA.values() if e in p['r']),reverse=True);print(e,len(v),[v[k] for k in(0,9,49,199,499,999,1999,4999)])
pickle.dump(EA,open('ea.pkl','wb'))
