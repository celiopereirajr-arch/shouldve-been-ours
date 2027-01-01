# Dá a cada jogador quatro níveis, de -2 a 2: cartões, gols, lesões e pênaltis. Grava dados/tendencias.json com -g. Só para consulta: precisa do casar.py e das bases dele
# Cada um é comparado com os da mesma posição nascidos na mesma época. Sem dado, fica 0
import pickle,json,collections,math,sys,glob
import numpy as np
sys.argv,ARG=[sys.argv[0]],sys.argv[1:]
import unicodedata,re
R='/home/claude/shouldve-been-ours/'
L,IN=pickle.load(open('/home/claude/dl/casados.pkl','rb'));I={z['id']:z for z in L}
SUB=str.maketrans({'ø':'o','đ':'d','Đ':'d','ł':'l','Ł':'l','ß':'ss','ı':'i','’':' ',"'":' ','-':' ','.':' '})
nz=lambda s:re.sub(r'[^a-z0-9 ]','',unicodedata.normalize('NFKD',s.translate(SUB)).encode('ascii','ignore').decode().lower()).strip()
GP=lambda z:'G' if z['linha']=='G' else {'ZAG':'Z','LE':'L','LD':'L','ALE':'L','ALD':'L','VOL':'V','MC':'C','MO':'O','ME':'O','MD':'O','PE':'P','PD':'P','SA':'P','CA':'A'}.get(z['pos'],{'D':'Z','M':'C','A':'A'}[z['linha']])
EP=lambda b:0 if b<1970 else 1 if b<1980 else 2 if b<1990 else 3
for z in L:z['g']=GP(z);z['e']=EP(z['nasc'])
M=lambda z:z['a'] and z['a']['j']>=60
def pct(v):
    s=np.sort(np.array(v,float));return lambda x:(np.searchsorted(s,x,'left')+np.searchsorted(s,x,'right'))/2/len(s) if len(s) else .5
def lv(p,a=(.05,.22,.80,.95)):return -2 if p<a[0] else -1 if p<a[1] else 0 if p<a[2] else 1 if p<a[3] else 2
NOTA=(.04,.15,.86,.965)
# 1. cartões: vermelhos por jogo; os amarelos ajudam a estimar quem jogou pouco
OUT=[z for z in L if z['g']!='G']
for g in 'ZLVCOPA':
    q=[z for z in L if z['g']==g and M(z)];X=np.array([z['a']['ca']/z['a']['j'] for z in q]);Y=np.array([(z['a']['r']+z['a']['r2'])/z['a']['j'] for z in q]);b=np.polyfit(X,Y,1,w=np.sqrt([z['a']['j'] for z in q]))
    for z in q:a=z['a'];z['vr']=(a['r']+a['r2']+160*max(.001,np.polyval(b,a['ca']/a['j'])))/(a['j']+160)
    for e in range(4):
        r=[z for z in q if z['e']==e];
        if len(r)<40:r=q
        p=pct([z['vr'] for z in r])
        for z in q:
            if z['e']==e:z['c_']=lv(p(z['vr']));z['cs']='T'
pc=pct([z['cm'][39]*.65+z['cm'][14]*.35 for z in OUT if z['cm'] and z['cm'][39] and z['cm'][14]]);p9=pct([z['c98']['aggression'] for z in OUT if z['c98']])
for z in OUT:
    if 'c_' in z:continue
    o=([pc(z['cm'][39]*.65+z['cm'][14]*.35)] if z['cm'] and z['cm'][39] and z['cm'][14] else [])+([p9(z['c98']['aggression'])] if z['c98'] else [])
    if o:z['c_']=lv(np.mean(o),NOTA);z['cs']='N'
# 2. gols e assistências por jogo, com 60 jogos típicos da posição para segurar quem jogou pouco
for g in 'ZLVCOPA':
    q=[z for z in L if z['g']==g and M(z)]
    for e in range(4):
        r=[z for z in q if z['e']==e]
        if len(r)<40:r=q
        mu=np.mean([(z['a']['g']+z['a']['a'])/z['a']['j'] for z in r]);h=lambda z:(z['a']['g']+.6*z['a']['a']+60*mu*.85)/(z['a']['j']+60);p=pct([h(z) for z in r])
        for z in q:
            if z['e']==e:z['g_']=lv(p(h(z)));z['gs']='T'
    fi=lambda z:z['cm'][2]*.7+z['cm'][6]*.3;u=[z for z in L if z['g']==g];a1=pct([fi(z) for z in u if z['cm'] and z['cm'][2]]);a2=pct([z['c98']['shooting'] for z in u if z['c98'] and z['c98']['shooting']])
    for z in u:
        if 'g_' in z:continue
        o=([a1(fi(z))] if z['cm'] and z['cm'][2] else [])+([a2(z['c98']['shooting'])] if z['c98'] and z['c98']['shooting'] else [])
        if o:z['g_']=lv(np.mean(o),NOTA);z['gs']='N'
for z in L:
    if z['g']=='G' and z['a'] and z['a']['g']>=6:z['g_']=1;z['gs']='T'
# 3. lesões por jogo disputado, de 2005 em diante, quando o registro é completo. Doença e descanso não contam
RUIM=('corona','ill','flu','quarant','rest','cold','covid','fever','virus','angina','infection','bronch','appendi','food','tooth','dental','kidney','malaria','heart','family')
for z in L:
    if not M(z) or not IN.get(z['tm']):continue
    i=[q for q in IN[z['tm']] if q[0]>=2005 and not any(w in q[1] for w in RUIM)];j=sum(v for y,v in z['ja'].items() if y>=2005)
    if j>=80:z['lr']=(len(i),sum(min(q[2],250) for q in i),j)
q=[z for z in L if 'lr' in z];J=sum(z['lr'][2] for z in q);ml=sum(z['lr'][0] for z in q)/J;md=sum(z['lr'][1] for z in q)/J
for z in q:n,d,j=z['lr'];z['li']=.65*(n+40*ml)/(j+40)/ml+.35*(d+40*md)/(j+40)/md
ci=pct([z['cm'][38] for z in OUT if z['cm'] and z['cm'][38]])
for g in(('G',),('Z','L'),('V','C','O'),('P','A')):
    u=[z for z in q if z['g'] in g];p=pct([z['li'] for z in u])
    for z in u:
        v=p(z['li'])
        if z['lr'][2]<300 and z['cm'] and z['cm'][38]:v=(v+ci(z['cm'][38]))/2
        z['l_']=lv(v);z['ls']='T'
for z in L:
    if 'l_' not in z and z['cm'] and z['cm'][38]:z['l_']=lv(ci(z['cm'][38]),(.05,.18,.84,.955));z['ls']='N'
# 4. pênaltis: a nota do CM e quantos converteu. A posição não conta
pq=pct([z['cm'][8] for z in OUT if z['cm'] and z['cm'][8]])
for z in L:
    cv=z['a']['p'] if z['a'] else 0
    if z['g']=='G':
        if cv>=3:z['p_']=2 if cv>=15 else 1;z['ps']='T'
        continue
    if z['cm'] and z['cm'][8]:z['p_']=lv(pq(z['cm'][8]));z['ps']='N'
    if cv>=30:z['p_']=min(2,max(z.get('p_',0)+1,1));z['ps']='T'
    elif cv>=12:z['p_']=max(z.get('p_',1),0 if 'p_' in z else 1);z['ps']='T'
# 5. o que já foi calculado para o Fala, Professor! vale para os pênaltis (notas do FIFA) e para quem não tem carreira achada aqui
c=collections.Counter((z['fp']['nome'],z['fp']['nasc'],z['fp']['linha']) for z in L if z['fp'] and z['al'] is None)
for z in L:
    f=z['fp']
    if not f or c[(f['nome'],f['nasc'],f['linha'])]>1:continue
    if 'penaltis' in f:z['p_']=f['penaltis'];z['ps']='F'
    for k,n in(('c_','cartoes'),('g_','gols'),('l_','lesoes')):
        if k not in z and n in f:z[k]=f[n];z[k[0]+'s']='F'
# Nota alta no FIFA ou no CM não basta: quem nunca converteu um pênalti em muitos jogos não é batedor, e quem converteu poucos não é dos melhores. Só contam jogos em torneios que têm os pênaltis registrados
for z in L:
    if z['g']!='G' and z.get('ps') in('F','N') and z['a'] and z['jp']>=150 and z['p_']>0:z['p_']=min(z['p_'],2 if z['a']['p']>=5 else 1 if z['a']['p']>=1 else 0)
# 6. Sem carreira achada: o que fizeram nas Copas de verdade, com exigência estatística. Quatro jogos não fazem um artilheiro nem um sarrafeiro
ap=collections.Counter();gl=collections.Counter();ve=collections.Counter();am=collections.Counter();aj=collections.Counter();aE=collections.Counter()
jog=collections.defaultdict(list)
for f in sorted(glob.glob(R+'dados/copas/*.json')):
    y=int(f[-9:-5]);C=json.load(open(f));E=json.load(open(R+f'dados/escalacoes/{y}.json'))
    G1=[g for j in C['jogos'] for g in j['gols']+((j.get('repeticao') or [0,0,[]])[2] or [])]+[g for d in C['desempates'] for g in d['gols']]
    for g in G1:
        if g[4]!=2:jog[(y,g[2])].append(1);gl[g[2]]+=1
    n=collections.Counter(i for g in E['jogos'] for l in g['onzes'] for i,_ in l)
    for k,v in n.items():ap[(y,k)]+=v
    if y>=1970:
        for j in C['jogos']:
            for i,k,*_ in j.get('advertidos') or []:
                if k:ve[i]+=1
                else:am[i]+=1
        for k,v in n.items():aj[k]+=v
mu=collections.defaultdict(lambda:[0,0]);AM=[0,0]
for(y,i),n in ap.items():
    q=mu[(I[i]['g'],y//16)];q[0]+=min(len(jog.get((y,i),[])),n*2);q[1]+=n
AM=sum(am.values())/sum(aj.values())
pois=lambda k,e:sum(math.exp(-e)*e**x/math.factorial(x) for x in range(k+1)) if k>=0 else 0
T=collections.defaultdict(lambda:[0,0.])
for(y,i),n in ap.items():
    q=mu[(I[i]['g'],y//16)];T[i][0]+=n;T[i][1]+=n*q[0]/q[1]
for i,(n,e) in T.items():
    z=I[i]
    if z['g']=='G':continue
    if 'g_' not in z and n>=3:
        k=gl[i];hi=1-pois(k-1,e);lo=pois(k,e);z['g_']=2 if hi<.02 and k>=5 else 1 if hi<.1 and k>=2 else -2 if lo<.03 else -1 if lo<.1 else 0;z['gs']='C'
    if 'c_' not in z and aj[i]>=3:
        e=aj[i]*AM;k=am[i];hi=1-pois(k-1,e);lo=pois(k,e);z['c_']=2 if ve[i]>1 or ve[i] and hi<.02 else 1 if hi<.05 or ve[i] and hi<.25 else -1 if lo<.06 and not ve[i] else 0;z['cs']='C'
# 7. famosos com fonte. Gols por jogo na carreira: lista de 500 gols da RSSSF na Wikipédia. Defensores e goleiros: IFFHS. Pênaltis: Sports Illustrated e FourFourTwo (convertidos e perdidos)
MAO='''Josef Bican g2|Ferenc Puskás g2 p2|Abe Lenstra g2|Pelé g2|Tommy Lawton g2|Gerd Müller g2|Ernst Wilimowski g2|Ferenc Bene g1|Eusébio g2|Stan Mortensen g1|Gyula Zsengellér g2|Jimmy Greaves g1|Uwe Seeler g2|Fritz Walter g2|Franz Binder g2|Isidro Lángara g2|Hugo Sánchez g2 p2|José Torres g2|Sándor Kocsis g2|Zico g2|Joseph Mermans g2|Alfredo Di Stéfano g2|Nándor Hidegkuti g2|Hans Krankl g2|Gunnar Nordahl g2|Roberto Dinamite g1|Giorgio Chinaglia g1|György Sárosi g2|István Avar g2|Willy van der Kuijlen g1|Delio Onnis g1|Lajos Tichy g2|John Aldridge g1|Romário g2 p2
Ronald Koeman g2 p2|Daniel Passarella g2|Fernando Hierro g2|Sergio Ramos g2 p2|Roberto Carlos g2|Laurent Blanc g2|Edgardo Bauza g2|Manfred Kaltz g2 p1|Siniša Mihajlović g2|Bruno Pezzey g2|Hans-Jürgen Dörner g2|Marcus Tulio Tanaka g2|Paul Breitner g1 p1|Franz Beckenbauer g2
Rogério Ceni g2 p2|José Luis Chilavert g1 p2|Jorge Campos g1|René Higuita g1|Hans-Jörg Butt g1 p2|Dragan Pantelić g1 p1
Matt Le Tissier p2|Cuauhtémoc Blanco p2|Davor Šuker p2|Marco van Basten p2|Michel Platini p2|Mario Balotelli p2|Diego Maradona p1|Harry Kane p2|Ronaldo p2|Antonín Panenka p1|Robert Lewandowski p2|Roberto Baggio p2|Gary McAllister p2|Ivan Toney p2|Zlatan Ibrahimović p1|David Villa p1|Alan Shearer p1|Michael Ballack p2|Frank Lampard p1|Raúl Jiménez p2|Alessandro Del Piero p1|Eric Cantona p2|Cole Palmer p2|Yaya Touré p2|Rickie Lambert p2|Jari Litmanen p2|Leighton Baines p2|Bruno Fernandes p2|Lothar Matthäus p2|Gaizka Mendieta p2|Francesco Totti p0|Lionel Messi p0|Jorginho p1|Sejad Salihović p1|Cristiano Ronaldo p2|Erling Haaland p2'''
TOP={'Ronaldo':'Brazil','Jorginho':'Italy','Raúl Jiménez':'Mexico','Jorge Campos':'Mexico','José Torres':'Portugal','Bruno Fernandes':'Portugal','Roberto Carlos':'Brazil'};falta=[]
for x in MAO.replace('\n','|').split('|'):
    m=re.match(r'(.+?)((?: [gp]\d)+)$',x);n=m[1];r=[z for z in L if nz(z['nome'])==nz(n) and(n not in TOP or z['pais']==TOP[n])]
    if not r:
        r=[z for z in L if nz(z['nome']).split()[-1:]==nz(n).split()[-1:] and nz(z['nome'])[0]==nz(n)[0] and z['forca']>=82]
        falta.append((n,[(z['nome'],z['pais'],z['nasc']) for z in r]))
        if len(r)!=1:continue
    if len(r)>1:r=[max(r,key=lambda z:z['forca'])] if len({z['pais'] for z in r})>1 and n not in('Alfredo Di Stéfano','Ferenc Puskás') else r
    for z in r:
        for k,v in re.findall(r'([gp])(\d)',m[2]):z[k+'_']=int(v);z[k+'s']='M'
for z in L:
    for k in('c_','g_','l_','p_'):z.setdefault(k,0)
if __name__=='__main__':
    print('nao achei direto',falta)
    for k in('c_','g_','l_','p_'):print(k,sorted(collections.Counter(z[k] for z in L).items()),'fontes',dict(collections.Counter(z.get(k[0]+'s','-') for z in L)))
    f=lambda a,b:[z for z in L if a<=z['nasc']<b and z['id']<50000]
    for a,b in((0,1930),(1930,1950),(1950,1960),(1960,1975),(1975,2015)):
        q=f(a,b);print(a,b,len(q),'com dado: cartões %d%%, gols %d%%, lesões %d%%, pênaltis %d%%'%tuple(100*sum(k in z for z in q)/len(q) for k in('cs','gs','ls','ps')))
    for k,nm in(('c_','cartoes'),('g_','gols'),('l_','lesoes'),('p_','penaltis')):
        for v in(2,-2):print(nm,v,[z['nome']+'/'+z['g'] for z in sorted(L,key=lambda z:-z['forca']) if z[k]==v][:60])
    for n in['Pelé','Garrincha','Just Fontaine','Dunga','Edgar Davids','Neymar','Zinedine Zidane','Obdulio Varela','Sócrates','Rogério Ceni','Felipe Melo','Ronaldo','Marco Materazzi','Claudio Gentile','Kaká','Arjen Robben','Carlos Alberto Torres','Didi','Vavá','Rivellino','Tostão','Jairzinho','Geoff Hurst','Gary Lineker','Diego Maradona','Leônidas','Ademir','Guillermo Stábile']:
        for z in L:
            if z['nome']==n:print(n,z['pais'],z['nasc'],z['g'],*(f"{k}{z[k+'_']}{z.get(k+'s','-')}" for k in 'cglp'),'copa',T.get(z['id']),gl[z['id']])
    if '-g' in ARG:
        o=[]
        for z in sorted(L,key=lambda z:z['id']):
            d={n:int(z[k]) for k,n in(('c_','cartoes'),('g_','gols'),('l_','lesoes'),('p_','penaltis')) if z[k]}
            if d:o.append({'id':z['id'],'nome':z['nome'],**d})
        open(R+'dados/tendencias.json','w').write('{\n "jogadores": [\n'+',\n'.join('  '+json.dumps(x,ensure_ascii=False) for x in o)+'\n ]\n}\n');print('gravado',len(o))
