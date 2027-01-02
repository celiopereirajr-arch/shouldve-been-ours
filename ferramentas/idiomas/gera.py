import json,os,sys,glob,re
D='/home/claude/shouldve-been-ours/dados/idiomas/';os.makedirs(D,exist_ok=True)
L=lambda f:[x for x in open(f).read().split('\n') if x.strip() and x[0]!='#']
pt=L('pt.txt')+['D (derrotas)'];assert len(set(pt))==len(pt),[x for x in pt if pt.count(x)>1]
w=lambda f,o:open(D+f,'w').write(json.dumps(o,ensure_ascii=False,indent=1)+'\n')
w('pt.json',pt)
def sec(f):
    o={};k=None
    for x in open(f).read().split('\n'):
        if x.startswith('#'):k=x.strip();o[k]=[]
        elif x.strip():o[k].append(x)
    return o
P=sec('pt.txt');mk=lambda s:sorted(re.findall(r'\{n?\d\}',s))
for f in sorted(glob.glob('??.txt')+['pt-PT.txt']):
    g=f[:-4]
    if g=='pt':continue
    S=sec(f);out={};bad=0
    for k in P:
        a,b=P[k],S.get(k,[])
        if len(a)!=len(b):
            print(g,k,len(a),len(b));bad=1
            for i,(x,y) in enumerate(zip(a,b)):
                if any(mk(x)!=mk(z) for z in y.split('¦')):print('   ',i,x,'=>',y);break
            continue
        for x,y in zip(a,b):
            if any(mk(x)!=mk(z) for z in y.split('¦')):print(g,'marca',x,'=>',y);bad=1
            out[x]=y
    out['D (derrotas)']=S['#derrotas'][0] if '#derrotas' in S else 'D'
    if not bad:w(g+'.json',out)
    print(g,'ok' if not bad else 'ERRO',len(out))
