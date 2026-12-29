import sys;sys.path.insert(0,'/home/claude/copa/cx')
import io,contextlib,pickle,csv
BUF_=io.StringIO()
with contextlib.redirect_stdout(BUF_):
    from aplica import *
csv.field_size_limit(10**9)
GR={}
for e in range(7,15):
    for r in csv.DictReader(open(f'bd{e:02d}.csv',encoding='utf-8-sig',errors='replace')):
        try:GR[r['sofifa_id'],e]=(int(float(r['bov'])),int(float(r['growth'])))
        except:pass
for e in(15,18,19,20,22):
    for r in csv.DictReader(open(f'p{e}.csv',encoding='utf-8-sig',errors='replace')):
        try:GR[r['sofifa_id'],e]=(int(r['overall']),int(r['potential'])-int(r['overall']))
        except:pass
for r in csv.DictReader(open('p23.csv',encoding='utf-8-sig',errors='replace')):
    try:GR[r['ID'],23]=(int(r['Overall']),int(r['Potential'])-int(r['Overall']))
    except:pass
for r in csv.DictReader(open('fc26.csv',encoding='utf-8-sig',errors='replace')):GR[r['player_id'],26]=(int(r['overall']),int(r['potential'])-int(r['overall']))
def GAME(i,y):
    if y in cops.get(i,{}):return NEW[i,y]
    return NOTJ.get(i,{}).get(str(y))
NOTJ={}
for f in glob.glob('/home/claude/shouldve-been-ours/dados/jogadores/*.json'):
    for p in json.load(open(f))['jogadores']:NOTJ[p['id']]=p.get('notas',{})


exec(open('/tmp/p6.py').read().split("for i in(50153")[0])
def gr(i,y):
    k=ME.get(i);v=[GR[k,e][1] for e in ED[y] if (k,e) in GR];return sum(v)/len(v) if v else None
C5=(50153,50168,50277,9074,50210);nm=0
for f in glob.glob(G+'jogadores/*.json'):
    d=json.load(open(f));raw=open(f).read()
    assert raw=='{\n"pais":'+json.dumps(d['pais'],ensure_ascii=False)+',\n"jogadores":[\n'+',\n'.join(json.dumps(p,ensure_ascii=False,separators=(',',':')) for p in d['jogadores'])+'\n]\n}\n',f
    for p in d['jogadores']:
        i=p['id']
        if i in C5:
            for y in ED:
                if y in cops.get(i,{}):continue
                v=atual(i,y) if 16<=y-J[i]['nasc']<=41 else None
                if v:p.setdefault('notas',{})[str(y)]=v
            p['notas']=dict(sorted(p['notas'].items()))
        p.pop('margem',None)
        if i in ME and p.get('nasc'):
            m={}
            for y in ED:
                a=y-p['nasc'];g=gr(i,y) if 16<=a<=24 else None
                b=(p.get('notas') or {}).get(str(y)) or (NEW[i,y] if y in cops.get(i,{}) else None)
                if g is not None and b and b>=68:m[str(y)]=max(1,round(g*.8))
            if m:p['margem']=m;nm+=1
    open(f,'w').write('{\n"pais":'+json.dumps(d['pais'],ensure_ascii=False)+',\n"jogadores":[\n'+',\n'.join(json.dumps(p,ensure_ascii=False,separators=(',',':')) for p in d['jogadores'])+'\n]\n}\n')
f=G+'copas/2026.json';t=open(f).read();import re
print(re.findall(r'\[9074,[^\]]*\]',t)[:3]);t=t.replace('[9074,"Manu Koné",84]','[9074,"Manu Koné",%d]'%atual(9074,2026));open(f,'w').write(t);print(re.findall(r'\[9074,[^\]]*\]',t)[:3],'margens',nm)
