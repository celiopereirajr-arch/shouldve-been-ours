import csv,json,glob
C={}
for r in csv.DictReader(open('manager_appointments.csv')):
    if "Women" in r['tournament_name']: continue
    y=r['tournament_name'][:4]
    n=(r['given_name']+' ' if r['given_name']!='not applicable' else '')+r['family_name']
    C.setdefault((y,r['team_name']),[]).append((n,r['country_name']))
G={}
for f in sorted(glob.glob('../shouldve-been-ours/dados/copas/*.json')):
    d=json.load(open(f));k=d['selecoes'];y=f[-9:-5]
    G[y]=list(k) if isinstance(k,dict) else [x if isinstance(x,str) else x.get('nome') for x in k]
