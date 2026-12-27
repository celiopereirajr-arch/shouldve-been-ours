from ov7 import *
import glob
DD='/home/claude/shouldve-been-ours/dados/';N1=50000+3617-sum(1 for _ in open('../extras2.txt'))
fx={int(i):v[3] for i,v in json.load(open('fxnasc.json')).items()}
# desvio das seleções antigas, para os extras sem nota da época
SH={}
for y in CO:
    if y<2006:
        for s in CO[y]['selecoes']:SH[nac(s['nome']),y]=med(NEW,y,s['nome'])-med(OLD,y,s['nome'])
nn=0;sem_=0;sh=0;NOT={};pz=[]
for i,p in J.items():
    d={}
    for y in ED:
        if y in cops.get(i,{}) or not p['nasc'] or not 16<=y-p['nasc']<=41:continue
        x=est(i,y) if i in ME or i in MT else None
        if x:d[str(y)]=clip(jogo(x));nn+=1
        else:
            k=p.get('forca') or p.get('auge');a=y-p['nasc']
            if k and p.get('mesmo') is None:d[str(y)]=clip(k+cur(a)-(9 if a>=32 else 7 if a<=21 else 4));sem_+=1
    for y in(1998,2002):
        if y in cops.get(i,{}) or not p['nasc'] or not 16<=y-p['nasc']<=41:continue
        f,q=fonte(i,y)
        if f and q>=.55:
            k=p.get('forca') or p.get('auge');x=jogo(f)
            if k:x=.6*x+.4*(k+cur(y-p['nasc'])-2)
            d[str(y)]=clip(x)
    for y in CO:
        if y>2002 or str(y) in d or y in cops.get(i,{}) or p.get('mesmo') is not None or not p['nasc'] or not 17<=y-p['nasc']<=38:continue
        if not any(abs(a-y)<=2 for a,_,o in EV.get(i,[]) if o!='seleção'):continue
        a=y-p['nasc'];k=p.get('forca') or p.get('auge')
        if k:bs=k+cur(a)
        elif cops.get(i):q=min(cops[i],key=lambda q:abs(q-y));bs=NEW[i,q]-cur(q-p['nasc'])+cur(a)
        else:continue
        e=prova(i,y)
        if e and e>bs+1:d[str(y)]=clip(bs+.65*(e-bs));pz.append((p['nome'],y,round(bs),d[str(y)]))
    if d:NOT[i]=dict(sorted(d.items()))
print('prémios fora dos convocados',len(pz),pz[:40]);print('notas de época fora dos convocados',nn,'jogadores',len(NOT),'fora das bases',sem_)
def grava(f,d):open(f,'w').write('{\n"pais":'+json.dumps(d['pais'],ensure_ascii=False)+',\n"jogadores":[\n'+',\n'.join(json.dumps(p,ensure_ascii=False,separators=(',',':')) for p in d['jogadores'])+'\n]\n}\n')
NG=9374
FO={p['id']:p['forca'] for f in glob.glob('dados_antes/jogadores/*.json') for p in json.load(open(f))['jogadores'] if p['id']>=50000}
J.pop(NG,None);cops.pop(NG,None)
for f in glob.glob(DD+'jogadores/*.json'):
    d=json.load(open(f))
    for p in d['jogadores']:
        i=p['id']
        if i in fx:p['nasc']=fx[i]
        p.pop('notas',None)
        if i in NOT:p['notas']=NOT[i]
        if i>=N1 and FO[i]<84:
            p['forca']=FO[i]
            v=[SH[d['pais'],y] for y in CO if y<2006 and (d['pais'],y) in SH and p.get('de',0)<=y<=(p.get('ate') or 9999)]
            if v:
                k=max(-6,min(6,sum(v)/len(v)));p['forca']=int(max(58,min(87,round(p['forca']+k))));sh+=1
        if i==6100:p['irmao']=6687
        if i==6687:p['irmao']=6100
        if i==5130:p['irmao']=5597
        if i==5597:p['irmao']=5130
    if d['pais']=='Argentina' and not any(p['id']==NG for p in d['jogadores']):
        k=max(n for n,p in enumerate(d['jogadores']) if p['id']<50000);d['jogadores'].insert(k+1,{'id':NG,'nome':'Nico González','nasc':1998,'linha':'M','posicao':'PE'})
    grava(f,d)
# Nico González: nota do FC 26 e do mercado
P=dict(nome='Nicolás González',nasc=1998,pais='Argentina',linha='M');J[NG]=P;c=cands(P,iE,EA);print('Nico',[(k,EA[k]['n'],EA[k]['r']) for k in c][:3])
b=[k for k in c if 22 in EA[k]['r'] and 26 in EA[k]['r']];ME[NG]=max(b,key=lambda k:EA[k]['r'][26]);ng=clip(jogo(junta(NG,2026)[0]));print('Nico nota',ng)
for f in glob.glob(DD+'copas/*.json'):
    c=json.load(open(f));y=c['ano'];t=open(f).read();i0=t.index('"selecoes":[')
    for s in c['selecoes']:
        for q in s['convocados']:
            if q[0]<NG:q[2]=NEW[q[0],y]
        if y==2026 and s['nome']=='Argentina' and not any(q[0]==NG for q in s['convocados']):s['convocados'].append([NG,'Nico González',ng])
    js=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
    open(f,'w').write(t[:i0]+'"selecoes":[\n'+',\n'.join('{"nome":'+js(s['nome'])+',"chegou":'+js(s['chegou'])+',"convocados":[\n'+',\n'.join(js(q) for q in s['convocados'])+'\n]}' for s in c['selecoes'])+'\n]\n}\n')
json.dump({'copas':9375,'extras':3617},open(DD+'ids.json','w'));print('extras ajustados',sh,'nascimentos',len(fx))
