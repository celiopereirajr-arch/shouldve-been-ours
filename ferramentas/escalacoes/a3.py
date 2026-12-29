from casa import *
out=json.load(open('out.json'));AN=json.load(open(D+'anos.json'));ESQ=json.load(open(D+'esquemas.json'))['esquemas']
G2={'ZAG':'z','LE':'e','LD':'d','VOL':'v','MC':'c','MO':'o','ME':'l','MD':'r','PE':'p','PD':'q','SA':'s','CA':'a'}
RC={'RB':'d','LB':'e','CB':'z','SW':'z','RWB':'F','LWB':'E','DM':'v','CM':'c','AM':'o','RM':'r','LM':'l','RW':'q','LW':'p','RF':'q','LF':'p','CF':'a','SS':'s'}
LN={**{k:'D' for k in 'DF RB LB CB SW RWB LWB DEF'.split()},**{k:'M' for k in 'MF CM DM AM RM LM MID'.split()},**{k:'A' for k in 'FW CF SS RF LF RW LW FWD'.split()},'GK':'G'}
# esquemas de época com nome próprio: só para adversários
REAL={'2-3-2-3':['zz','cccoo','paq'],'1-3-3-3':['zzzz','ccc','paq'],'3-2-1-4':['zzz','cco','psaq']}
WM='3-2-5'
T30={1934:{'Italy':'2-3-2-3','Germany':WM},1938:{'Italy':'2-3-2-3','Germany':WM,'Switzerland':'1-3-3-3'},
 1950:{'England':WM,'Sweden':WM,'Brazil':WM,'Italy':WM,'Spain':WM,'Yugoslavia':WM,'Switzerland':'1-3-3-3','Uruguay':'1-3-3-3'},
 1954:{'Hungary':'3-2-1-4','Switzerland':'1-3-3-3'}}
LIB={(1970,'Italy'):'Pierluigi Cera',(1974,'West Germany'):'Franz Beckenbauer'}
def gera(y,d,m,a):
    al=y>=1986;w=al and d==3 and m>3
    df=['','z','zz','zzz','ezzd','EzzzF' if al else 'ezzzd'][d]
    md=('EvcF' if m==4 else ('vvc' if m>5 else 'vv')+'EoF') if w else ['','c','vc','vcc','lccr','vlccr','vvlccr'][m] if m<7 else 'c'*m
    return df,md,['','a','sa','paq','psaq','psasq'][a]
SIDE=lambda c:-1 if c in 'elpE' else 1 if c in 'drqF' else 0
def forma(y,t,k,v):
    P=[(i,p,NJ[i]) for i,p in v];ko=k[0]=='d' or CO[y]['jogos'][int(k.strip('r'))].get('grupo') is None
    if y<1970:
        f=T30.get(y,{}).get(t)
        if f:return f
        if y==1958:return '4-2-4' if t=='Brazil' else WM
        if y==1962 and t=='Brazil':
            n=[q for q in range(len(CO[y]['jogos'])) if 'Brazil' in CO[y]['jogos'][q]['times']].index(int(k));return '4-2-4' if n<2 else '4-3-3'
        if y==1966 and t in('England','Argentina'):return '4-1-3-2' if t=='Argentina' or ko else '4-3-3'
        if y>=1962:
            c=[sum(q['linha']==o for _,_,q in P) for o in 'DMA'];s='-'.join(map(str,c))
            return s if s in('4-2-4','4-3-3') else AN[str(y)]['esquema']
        return AN[str(y)]['esquema']
    l=[LN[p] for _,p,_ in P];cd=[p for _,p,_ in P]
    n=lambda o:l.count(o)
    def muda(de,pa,ch):
        c=[x for x in range(11) if l[x]==de]
        if c:x=max(c,key=ch);l[x]=pa
    pos=lambda x:P[x][2].get('posicao') or ''
    if y>=1986:
        for x in range(11):
            if cd[x] in('RWB','LWB') and n('M')<5 and n('D')>=4 :l[x]='M'
        if n('D')<3:pass
    while n('D')>5:muda('D','M',lambda x:(P[x][2]['linha']=='M')*2+(cd[x] in('RWB','LWB'))+(pos(x) in('LD','LE')))
    while n('D')<3:muda('M','D',lambda x:(P[x][2]['linha']=='D')*3+(cd[x]=='DM')+(pos(x)=='VOL'))
    while n('A')<1:muda('M','A',lambda x:(P[x][2]['linha']=='A')*3+(cd[x]=='AM')+(pos(x) in('MO','SA')))
    mx=4 if y<=1974 and n('D')==4 else 3
    if y>1974 and n('A')>3:
        # pontas marcados como atacantes, com dois centroavantes: são os homens de lado do meio
        muda('A','M',lambda x:(cd[x] in('LW','RW'))*3+(pos(x) in('PE','PD','ME','MD','MO'))*2+(P[x][2]['linha']=='M'))
        if n('A')==3 and n('D')+n('A')<=7 and n('M')<4 :muda('A','M',lambda x:(cd[x] in('LW','RW'))*3+(pos(x) in('PE','PD','ME','MD','MO'))*2+(P[x][2]['linha']=='M'))
    while n('A')>mx:muda('A','M',lambda x:(cd[x] in('LW','RW'))*3+(pos(x) in('PE','PD','ME','MD','MO'))*2+(P[x][2]['linha']=='M'))
    s='-'.join(str(n(o)) for o in 'DMA')
    mo=[x for x in range(11) if l[x]=='M' and (cd[x]=='AM' or cd[x] in('MF','MID') and pos(x)=='MO')];vo=[x for x in range(11) if l[x]=='M' and (cd[x]=='DM' or cd[x] in('MF','MID') and pos(x)=='VOL')]
    if s=='4-3-3' and y>=1998 and mo:s='4-2-3-1'
    elif s=='4-3-3' and mo and y>=1970:s='4-3-3 com MO'
    elif s=='4-4-2' and mo and not any(cd[x] in('LM','RM') for x in range(11)):s='4-4-2 quadrado' if len(mo)>=2 else '4-4-2 losango' if vo else s
    elif s=='4-5-1' and y>=1998 and mo and any(cd[x] in('LM','RM') or pos(x) in('PE','PD','ME','MD') for x in range(11) if l[x]=='M'):s='4-2-3-1'
    return s
def linhas(y,s):
    if s in REAL:return REAL[s]
    e=ESQ.get(s)
    if e and e.get('defesa'):return [''.join({**G2,'ALE':'E','ALD':'F'}[q] for q in x) for x in (e['defesa'],sum(e['meio'],[]),e['ataque'])]
    d,m,a=map(int,s.split('-'))
    return gera(y,d,m,a) if y>=1958 else ('z'*d,'c'*m,'a'*a)
def poe(y,s,v):
    L=linhas(y,s);sl=[('G','G')]+[('D',c) for c in L[0]]+[('M',c) for c in L[1]]+[('A',c) for c in L[2]]
    ord_=[]
    # antes de 58 as linhas não têm funções: o lado de cada lugar sai da ordem
    lado=[0]
    for lin in L:
        n=len(lin)
        for q,c in enumerate(lin):lado.append(SIDE(c) if SIDE(c) else (0 if n<2 else (-1 if q<(n-1)/2 else 1 if q>(n-1)/2 else 0)*.5))
    C=np.zeros((11,11))
    for a,(o,c) in enumerate(sl):
        for b,(i,p) in enumerate(v):
            j=NJ[i];r=RC.get(p);g=G2.get(j.get('posicao'));lj=LN.get(p) or j['linha']
            if (o=='G')!=((p or j['linha'])in('GK','G')):C[a,b]=-1000;continue
            x=0
            if not LN.get(p) and (j['linha'],o) in(('A','D'),('D','A')):x-=9
            x+=12 if lj==o else 0
            if not LN.get(p) and j['linha']==o:x+=4
            if r:x+=8*(r==c)+4*(SIDE(r)==SIDE(c) and SIDE(r)!=0)-5*(SIDE(r)*SIDE(c)<0)
            if g:x+=3*(g==c)+2*(SIDE(g)*lado[a]>0)-2*(SIDE(g)*lado[a]<0)
            if j['linha']==o:x+=2
            if o=='D' and (r in('v',) or g=='v'):x+=3
            if o=='M' and (g in('p','q','s','o') and lj=='A'):x+=4
            if p=='SW' and c=='z' and lado[a]==0:x+=2
            C[a,b]=x
    r,c=LSA(-C);return [v[b][0] for b in c]
for n,l in(('Zózimo','D'),('Andrej Kvašňák','M'),('Sigge Parling','M'),('Nils Liedholm','A')):
    for p in NJ.values():
        if p['nome']==n:p['linha']=l;break
    else:print('sem',n)
if __name__=='__main__':
    cont={y:collections.Counter() for y in YS}
    for y in YS:
        f=D+f'copas/{y}.json';c=CO[y]
        for g in c['jogos']+c['desempates']:g.pop('escalacoes',None);g.pop('escalacoes_repeticao',None)
        for k,d in out[str(y)].items():
            g=c['desempates'][int(k[1:])] if k[0]=='d' else c['jogos'][int(k.strip('r'))];z={}
            for t in g['times']:
                v=d[t];assert len({i for i,_ in v})==11
                s=forma(y,t,k,v);w=[None]*0
                cont[y][s]+=1
                on=poe(y,s,v);assert NJ[on[0]]['linha']=='G' or print('gol?',y,t,NJ[on[0]]['nome'])or 1
                q={'esquema':s,'onze':on}
                sw=[i for i,p in v if p=='SW' or LIB.get((y,t))==NJ[i]['nome']]
                if sw and sw[0] in on[1:6]:q['libero']=sw[0]
                z[t]=q
            g['escalacoes_repeticao' if k[0]=='r' else 'escalacoes']=z
    for y in YS:print(y,dict(cont[y].most_common()))
    import os
    J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'));os.makedirs(D+'escalacoes',exist_ok=True)
    for y in YS:
        l=[]
        for lista,nome in((CO[y]['jogos'],'jogo'),(CO[y]['desempates'],'desempate')):
            for k,g in enumerate(lista):
                for c,e in(('escalacoes',nome),('escalacoes_repeticao','repeticao')):
                    if c in g:l.append(J({e:k+1,'times':g['times'],'esquemas':[g[c][t]['esquema'] for t in g['times']],'liberos':[g[c][t].get('libero',0) for t in g['times']],'onzes':[[[i,NJ[i]['nome']] for i in g[c][t]['onze']] for t in g['times']]}))
        open(D+f'escalacoes/{y}.json','w').write('{\n"ano":%d,\n"jogos":[\n'%y+',\n'.join(l)+'\n]\n}\n')
