# segundas posições da defesa: EA (2007 a 2026), CM 97/98 e lista à mão para antes disso
import csv,json,pickle,collections,glob,re
csv.field_size_limit(10**9)
CMP=pickle.load(open('cmp98.pkl','rb'))[0];ME,MT=pickle.load(open('par.pkl','rb'));CM=json.load(open('cm98.json'))
D='/home/claude/shouldve-been-ours/dados/jogadores/';J={};PA={}
for f in glob.glob(D+'*.json'):
    d=json.load(open(f))
    for p in d['jogadores']:J[p['id']]=p;PA[p['id']]=d['pais']
g=collections.defaultdict(list)
for i,k in CMP.items():g[k].append(i)
for k,l in g.items():
    if len(l)>1 and not all(J[i].get('mesmo') in l or any(J[x].get('mesmo')==i for x in l) or J[i]['nome']==J[l[0]]['nome'] for i in l):
        for i in l:CMP.pop(i)
T={'CB':'ZAG','LB':'LE','RB':'LD','LWB':'LE','RWB':'LD','CDM':'VOL','SW':'ZAG','CM':'MC','CAM':'MO','CF':'SA','ST':'CA','LM':'ME','RM':'MD','LW':'PE','RW':'PD'}
DEF=['ZAG','LE','LD','VOL'];C=collections.defaultdict(lambda:collections.defaultdict(float));N=collections.Counter()
for e in(7,8,9,10,11,12,13,14,15,18,19,20,22,26):
    f=f'bd{e:02d}.csv' if e<15 else 'fc26.csv' if e==26 else f'p{e}.csv';vis=set()
    for r in csv.DictReader(open(f,encoding='utf-8-sig',errors='replace')):
        i=r.get('sofifa_id') or r.get('player_id')
        if i in vis or not r['player_positions']:continue
        vis.add(i);N[i,e<15]+=1
        for n,q in enumerate(r['player_positions'].split(',')):
            q=T.get(q.strip())
            if q:C[i][q]+=.5 if e<15 else 1
        if r.get('club_position') in T and e>=15:C[i][T[r['club_position']]]+=.5
F=['ZAG','LE','LD','VOL','MC','MO','ME','MD','PE','PD','SA','CA'];O={};src=collections.Counter()
for i,p in J.items():
    s=p.get('posicao')
    if s not in F:continue
    o=set()
    k=ME.get(i)
    if k:
        o|={q for q,v in C[k].items() if q!=s and v>=2 or q!=s and v>=1 and N[k,False]+N[k,True]<=3}
    if i in CMP:
        q=CM[CMP[i]]['positions']
        if s not in DEF:
            L2,R2,CE=q['left']==2,q['right']==2,q['central']==2
            if q['support']==2 and CE:o.add('MO')
            if q['midfield']==2 and CE:o.add('MC')
            if q['anchor']==2:o.add('VOL')
            if q['attack']==2:
                if CE:o|={'SA'} if s=='CA' else {'SA','CA'}
                if L2:o.add('PE')
                if R2:o.add('PD')
            if max(q['midfield'],q['support'])==2:
                if L2:o.add('ME')
                if R2:o.add('MD')
            if q['defence']==2:
                if L2:o.add('LE')
                if R2:o.add('LD')
        elif q['midfield']==2 or q['support']==2:
            if s=='VOL':
                if q['midfield']==2 and q['central']==2:o.add('MC')
            if q['left']==2 and s!='VOL':o.add('ME')
            if q['right']==2 and s!='VOL':o.add('MD')
        if s in DEF and q['defence']==2:
            o|={x for x,a,m in(('LE','left',1),('LD','right',1),('ZAG','central',2)) if q[a]>=m and x!=s}
        if s in DEF and q['anchor']==2 and (s=='VOL' and q['defence']==2 and q['central'] or s!='VOL' and q['defence']==2):o.add('VOL' if s!='VOL' else 'ZAG')
    o.discard(s)
    if o:O[i]=o;src[s]+=1
# a principal que tínhamos não bate com anos seguidos de EA: troca
TROCA={7543:'LD'}
for i,p in J.items():
    k=ME.get(i);t=p.get('posicao')
    if p['linha']!='D' or not k or t not in DEF:continue
    c={a:b for a,b in C[k].items() if a in DEF};m=max(c,key=c.get) if c else None
    if m and m!=t and c.get(t,0)<.2*c[m] and c[m]>=3 and (m in('LE','LD') or m=='ZAG' and p['nasc']>=1979):TROCA[i]=m
for i,m in TROCA.items():
    a=J[i]['posicao'];o=O.setdefault(i,set());o.discard(m);o.add(a);J[i]['posicao']=m;print('troca',J[i]['nome'],PA[i],a,'->',m)
MAO='''Pelé:MO,CA;Johan Cruyff:MO,PE,CA;Alfredo Di Stéfano:MO,SA;Zico:SA;Tostão:MO,CA;Jairzinho:CA,SA;Rivellino:PE,MC;Kenny Dalglish:MO,CA;Kevin Keegan:MO,CA;Karl-Heinz Rummenigge:PD,PE,CA,SA;Roberto Baggio:MO,CA;Francesco Totti:MO,SA,CA;Alessandro Del Piero:MO,PE,CA;Dennis Bergkamp:MO,CA;Raúl:MO,CA,PE;Rivaldo:SA,PE,CA;Ronaldinho:PE,SA;Kaká:SA;Mario Kempes:MO,PE,CA;Nándor Hidegkuti:MO;Ferenc Puskás:MO,CA;Eusébio:MO,CA;Bobby Charlton:PE,SA;Michel Platini:SA,MC;Diego Maradona:SA;Lionel Messi:MO,SA,CA,PD;Wayne Rooney:MO,SA,CA,PE;Roberto Firmino:MO,SA;Harry Kane:MO,SA;Antoine Griezmann:MO,SA,PE,PD;Thomas Müller:MO,SA,CA,PD;Karim Benzema:SA;Gianfranco Zola:MO,SA;Ruud Gullit:MO,SA,CA,PD;Michael Laudrup:SA,PE;Brian Laudrup:MO,SA,PE,PD;Hristo Stoichkov:PE,SA,CA;Zizinho:SA;Leônidas da Silva:;Romário:SA;Lilian Thuram:LD;Carles Puyol:LD;Paolo Maldini:ZAG;Sergio Ramos:LD;David Alaba:LE,VOL;Eric Abidal:ZAG;Edmílson:VOL;Gabriel Heinze:ZAG;William Gallas:LD,LE;John O'Shea:LE,LD;Khalid Boulahrouz:LD;Arne Friedrich:ZAG,LD;Gianluca Zambrotta:LE;Marco Caneira:LE,LD,ZAG;Wes Brown:LD,ZAG;Samuel Kuffour:LD;Vincent Kompany:VOL;Thomas Vermaelen:LE;Jérôme Boateng:LD;Benedikt Höwedes:LE,LD;Nathan Aké:LE;Joško Gvardiol:LE;Éder Militão:LD;César Azpilicueta:LD,LE;Danilo:ZAG,LE;Branislav Ivanović:ZAG,LD;Marcel Desailly:VOL;Ricardo Rocha:LD;Carlos Mozer:;Claudio Gentile:LD,LE,ZAG;Giuseppe Bergomi:LD,ZAG;Pietro Vierchowod:LD;Tarcisio Burgnich:LD,ZAG;Giacinto Facchetti:ZAG;Ruud Krol:LE,ZAG;Wim Suurbier:LE;Wim Rijsbergen:LD;Berti Vogts:LD,ZAG;Karl-Heinz Schnellinger:LE,ZAG;Manfred Kaltz:LD,ZAG;Hans-Peter Briegel:LE,ZAG;Paul Breitner:LE;Andreas Brehme:LD;Guido Buchwald:VOL,ZAG;Franz Beckenbauer:ZAG,VOL;Maxime Bossis:LE,ZAG,LD;Manuel Amoros:LE,LD;Marius Trésor:ZAG;Oscar Ruggeri:LD;Jorge Olguín:LD,ZAG;José Antonio Camacho:LD;Edinho:LE;Rodrigues Neto:LD;Nílton Santos:ZAG;Djalma Santos:ZAG;Piazza:ZAG;Leandro:ZAG;Eric Gerets:ZAG;Orlando:VOL;Bobby Moore:VOL;Terry Cooper:;Kenny Sansom:;Jack Charlton:;Władysław Żmuda:;Antoni Szymanowski:;Héctor Chumpitaz:;Elías Figueroa:;David Luiz:VOL;Marquinhos:LD,VOL'''
nm=collections.defaultdict(list)
for i,p in J.items():nm[p['nome']].append(i)
for q in MAO.split(';'):
    n,l=q.split(':');l=[x for x in l.split(',') if x]
    if not l:continue
    c=[i for i in nm.get(n,[]) if J[i].get('posicao') in F and (J[i].get('auge') or 0)+(J[i].get('forca') or 0)>=(0 if set(l)&set(DEF) else 85)]
    if n in('Edinho','Leandro','Orlando','Danilo'):c=[i for i in c if PA[i]=='Brazil' and (n!='Edinho' or J[i]['nasc']==1955) and (n!='Leandro' or J[i]['nasc']==1959) and (n!='Orlando' or J[i]['nasc']==1935) and (n!='Danilo' or J[i]['nasc']==1991)]
    if not c:print('sem',n,[(J[i].get('posicao'),J[i]['linha'],PA[i],J[i]['nasc']) for i in nm.get(n,[])])
    for i in c:O.setdefault(i,set()).update(x for x in l if x!=J[i]['posicao'])
VIZ=dict(ZAG='LE LD VOL',LE='LD ZAG VOL ME MC PE',LD='LE ZAG VOL MD MC PD',VOL='ZAG LE LD MC MO ME MD',MC='VOL MO ME MD LE LD ZAG',MO='MC VOL SA CA PE PD ME MD',ME='MD PE PD MO MC SA CA LE VOL',MD='ME PE PD MO MC SA CA LD VOL',PE='PD ME MD MO SA CA LE',PD='PE ME MD MO SA CA LD',SA='CA MO PE PD ME MD MC',CA='SA MO PE PD ME MD')
EQ=[{'ME','PE'},{'MD','PD'}]
O={i:sorted((x for x in o if x in VIZ[J[i]['posicao']].split() and {x,J[i]['posicao']} not in EQ),key=F.index) for i,o in O.items()};O={i:o for i,o in O.items() if o}
print(len(O),collections.Counter(J[i]['posicao'] for i in O),collections.Counter(p.get('posicao') for p in J.values() if p.get('posicao') in F))
print('CA para MO',sum(J[i]['posicao']=='CA' and 'MO' in o for i,o in O.items()),'média',sum(map(len,O.values()))/len(O))
json.dump([O,TROCA],open('pos2.json','w'))
for i in O:
    if J[i].get('auge',0)>=91 or PA[i]=='Brazil' and J[i].get('posicao') in('CA','SA','MO') and J[i]['nasc']>1965:print(J[i]['nome'],J[i]['posicao'],','.join(O[i]),end=' | ')
