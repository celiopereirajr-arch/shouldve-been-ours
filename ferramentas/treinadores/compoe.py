# Monta cada texto nas outras línguas a partir dos pedaços traduzidos em li/<língua>.txt
import re,sys
from corta import *
NUCM=[l for l in open('nucleos.txt').read().split('\n') if l]
PAISES='Alemanha|Angola|Argentina|Argélia|Arábia Saudita|Austrália|Bolívia|Brasil|Bulgária|Bélgica|Cabo Verde|Camarões|Canadá|Catar|Chile|China|Colômbia|Congo|Coreia|Coreia do Norte|Costa Rica|Costa do Marfim|Croácia|Curaçao|Dinamarca|Egito|El Salvador|Equador|Escócia|Eslováquia|Eslovênia|Espanha|Estados Unidos|França|Gales|Gana|Grécia|Haiti|Holanda|Honduras|Hungria|Inglaterra|Iraque|Irlanda|Irã|Islândia|Itália|Iugoslávia|Jamaica|Japão|Jordânia|Kuwait|Mali|Marrocos|México|Nigéria|Noruega|Nova Zelândia|Panamá|Paraguai|Peru|Polônia|Portugal|Romênia|Rússia|Senegal|Suécia|Suíça|Sérvia|Tchecoslováquia|Togo|Trinidad e Tobago|Tunísia|Turquia|Ucrânia|União Soviética|Uruguai|Uzbequistão|Zâmbia|África do Sul|Áustria'.split('|')
TL='|africano|africano sub-20|britânico|carioca|da Champions|da Concacaf|da Copa América|da Copa América Centenário|da Copa da Liga|da Copa da UEFA|da Europa|da Europa e do mundo|da Libertadores|da Liga Europa|da Oceania|da Recopa|da Sul-Americana|da Supercopa|da liga americana|da Ásia|do Caribe|do mundo|europeu sub-18|europeu sub-21|mundial sub-17|mundial sub-20|pan-americano|paulista|sul-americano|P'.split('|')
VL='|P|africano|da Copa América|da Europa|da Libertadores|da Ásia|do mundo|europeu sub-21|mundial sub-20'.split('|')
CL='WC EU CA AF AS GO CF SA OL GU'.split()
APEL='O Bruxo|O Galinho|O Gênio|O Imperador|O Kaiser|O Maestro|O Príncipe do Parque|O Rei Midas|O Trovão|Pequeno General|Professor|Tanque do Rapid Viena|O Bom Gigante|O Bisão Loiro|O Mago da Grande Inter'.split('|')
CID='Budapeste|Wembley|San Francisco|Melbourne|Tóquio|Roma|La Paz|Buenos Aires|Montevidéu|Varsóvia|Breslau|Barcelona|Moscou|Seul|Sydney|Leipzig|Liubliana'.split('|')
INT={'Austria Viena':'Austria Wien','Cracovia':'Cracovia','Colônia':'FC Köln','Dinamo Bucareste':'Dinamo București','Venus Bucareste':'Venus București','Dínamo de Kiev':'Dynamo Kyiv','Dínamo de Minsk':'Dinamo Minsk','Dínamo de Moscou':'Dynamo Moscow','Estrela Vermelha':'Crvena zvezda','Filadélfia':'Philadelphia','Hamburgo':'Hamburger SV','Munique':'Bayern München','Nuremberg':'FC Nürnberg','Legia Varsóvia':'Legia Warszawa','Polonia Varsóvia':'Polonia Warszawa','Rapid Viena':'Rapid Wien','Wisła Cracóvia':'Wisła Kraków','Frankfurt':'Eintracht Frankfurt','Hannover':'Hannover 96',
'Cinco Violinos do Sporting':'Sporting (Cinco Violinos)','Expresso da Vitória do Vasco':'Vasco (Expresso da Vitória)','Máquina do River':'River Plate (La Máquina)','Manchester United dos Busby Babes':'Manchester United (Busby Babes)','Feras do Saldanha':'«Feras do Saldanha»','Inter':'Inter','Marte':'Atlético Marte','Milan':'AC Milan','Gre-No-Li':'Gre-No-Li','Kleki-petra':'Kleki-petra','Penn State':'Penn State'}
def carrega(g):
    d={};s=None
    for l in open(f'linguas/{g}.txt').read().split('\n'):
        if not l:continue
        if l[0]=='[':s=l[1:-1];d[s]=[];continue
        if l[0]=='@':
            assert len(d[s])==int(l[1:])-1,(g,l,len(d[s]),d[s][-1]);continue
        d[s].append(l)
    j=lambda k:'|'.join(d[k]).split('|')
    G={'P':{}}
    pl=[x.split('/') for x in j('paises')];assert len(pl)==len(PAISES),(g,'paises',len(pl))
    G['forma']=d['formas'][0].split('/')
    for n,f in zip(PAISES,pl):G['P'][n]=dict(zip(G['forma'],f+[f[0]]*(len(G['forma'])-len(f))))
    if g=='it':
        for n,f in G['P'].items():
            v=f['n'];m=re.match(r"(il |lo |la |l'|i |gli |le )?(.+)$",v);a,b=m.groups();a=a or ''
            pr=lambda t:t.get(a,None)
            D={'il ':'del ','lo ':'dello ','la ':'della ',"l'":"dell'",'i ':'dei ','gli ':'degli ','le ':'delle '}
            A={'il ':'al ','lo ':'allo ','la ':'alla ',"l'":"all'",'i ':'ai ','gli ':'agli ','le ':'alle '}
            f['g']=D[a]+b if a else 'di '+b;f['d']=A[a]+b if a else 'a '+b
            f['s']='di '+b if a=='la ' else "d'"+b if a=="l'" else f['g']
            f['i']={'gli ':'negli '+b,'il ':'in '+b}.get(a,'in '+b if a else 'a '+b);f['l']=('da'+D[a][2:] if a else 'da ')+b
    if g=='de':
        for n,f in G['P'].items():
            v=f['n'];pl=v in('die USA','die Niederlande')
            f['d']=re.sub('^die ','den ' if pl else 'der ',v);f['d']=re.sub('^der (Irak|Iran|Senegal|Kongo)$',r'dem \1',f['d']) if v[:4]=='der ' else f['d']
            if v=='die Niederlande':f['d']='den Niederlanden'
            f['i']='im '+v[4:] if v[:4]=='der ' else ('auf ' if v in('Curaçao','Haiti','Jamaika','Island') else 'in ')+f['d']
            f['a']='den '+v[4:] if v[:4]=='der ' else v
    for k,L_,q in [('nac',NAC,'N'),('tit',TL,'T'),('vice',VL,'V'),('comp',CL,'C'),('apel',APEL,'A'),('cid',CID,'I')]:
        v=j(k);assert len(v)==len(L_),(g,k,len(v),len(L_));G[q]=dict(zip(L_,v))
    G['R']=dict(l.split('=',1) for l in d['regra'])
    assert len(d['nuc'])==len(NUCM),(g,len(d['nuc']));G['H']={k:(k if v=='=' else v) for k,v in zip(NUCM,d['nuc'])}
    return G
def nome(G,v):
    if v in INT:return INT[v]
    if v in G['A']:return G['A'][v]
    if ' e o ' in v:return G['R']['e'].join(nome(G,x) for x in v.split(' e o '))
    m=re.match(r'(Arsenal|Leeds|Feyenoord|Dukla|CSKA|Milan|West Ham|Dínamo de Moscou) de (.+)$',v)
    if m and m[2]!='Sarandí':return G['R']['de'].format(nome(G,m[1]),m[2])
    return v
def valor(G,ty,v,mk=''):
    if ty=='p':return G['P'][v][mk or G['forma'][0]]
    if ty=='y':return v
    if mk in('g','I') and mk+'_'+v in G['R']:return G['R'][mk+'_'+v]
    if mk=='i' and v in G['I']:return G['I'][v]
    return nome(G,v)
def enche(G,s,a):
    def f(m):
        ty,v=a[int(m[1])-1];return valor(G,ty,v,m[2])
    return re.sub(r'\{(\d)(\w?)\}',f,s)
def parte(G,h,cs,a):
    R=G['R'];n=len(re.findall(r'\{\w\}',h))
    if h[0]=='#':
        k,x=h[1:].split('|');k=int(k);p=None
        if x[:2]=='P:':p=x[2:];x='P'
        b=(G['V'] if k==0 else G['T'])[x]
        if x=='' and k<2 and cs and cs[0][0]=='@' and 'v@' in R:b=R['v@' if k==0 else '1@']
        if x=='da Europa' and k and 'cE' in R and any(q[0]=='W1' or q[0]=='W2' for q in cs) and a[[{'W1':1,'W2':2,'T1':1,'T2':2}.get(q[0],1) and q[0][0] for q in cs].index('W')][0]=='c':b=R['cE']
        if p:b=re.sub(r'\{(\w?)\}',lambda m:valor(G,'p',p,m[1]),b)
        if k>1:
            b=R.get('n%d'%k,R['nn'].replace('#',str(k))).replace('{}',b)
    elif h in('{c}','{n}'):b=valor(G,*a[0])
    else:
        b=enche(G,G['H'].get(h) or G['R'][h],a[:n])
    i=n;t=[]
    for k,vg,c in cs:
        q={'W1':1,'W2':2,'T1':1,'T2':2,'T3':3,'A':1,'V':1,'@':1}[k];z=a[i:i+q];i+=q
        if k=='@':s=G['C'][c].replace('{}',z[0][1])
        elif k in('W1','V'):s=R[k+z[0][0]] if k+z[0][0] in R else R[k];s=enche(G,s,z)
        elif k=='W2':s=enche(G,R['W2'+z[0][0]] if 'W2'+z[0][0] in R else R['W2'],z)
        else:s=enche(G,R[k],z)
        t.append((vg,s))
    assert i==len(a),(h,cs,a)
    if R.get('sov'):return ''.join(s+R.get('sep','') for _,s in reversed(t))+b
    return b+''.join((vg+' '+s) for vg,s in t)
def hung(x):
    def ch(n):
        n=n.split('–')[-1]
        if n[-1]!='0' :return n[-1]
        if n=='0':return '0'
        return n[-3:] if n[-2:]=='00' and n[-3:]!='000' else '000' if n[-3:]=='000' else n[-2:]
    AT={'3','6','8','20','30','60','80'}
    def f(m):
        n,s,r=m[1],m[2],m[3] or '';k=ch(n);atras=k in AT or k[-2:]=='00' and k!='000'
        if s in('ben','ban'):return n+('-ban' if atras else '-ben')
        if s in('re','ra'):return n+('-ra' if atras or k=='0' else '-re')
        return n+('-ös' if k=='5' else '-os' if k=='6' else '-as' if atras else '-es')+({'5':'ön','6':'on'}.get(k,'on' if atras else 'en') if r else '')
    x=re.sub(r'((?:\d+–)?\d+)-(ben|ban|re|ra|es|as|os|ös)(en)?\b',f,x)
    x=re.sub(r'\b([Aa])(?:z|\(z\))? (?=(\d+)(\.?))',lambda m:m[1]+('z ' if m[2][0]=='5' or len(m[2])==4 and m[2][0]=='1' or m[2]=='1' else ' '),x)
    return re.sub(r'\b([Aa])\(z\) (?=[«„]?(.))',lambda m:m[1]+('z ' if m[2] in 'aáeéiíoóöőuúüűAÁEÉIÍOÓÖŐUÚÜŰØÅ' else ' '),x)
def monta(G,t):
    R=G['R'];o=[]
    for nac,ps,f in analisa(t):
        s=R['ce'].join(parte(G,*p) for p in ps)
        if nac:
            x=G['N'][nac];s=x+(R['cv']+s if s else '')
        s=s.replace(' ,',',');s=re.sub(r'^a\(z\)','A(z)',s);s=s[0].upper()+s[1:]
        o.append(s+(R.get('pt','.') if f in '.' or not f else f))
    x=R.get('esp',' ').join(o)
    if R.get('lg')=='ro':x=re.sub(r'\b(\d+) de (ani|meciuri|ori)\b',lambda m:m[0] if int(m[1])%100>19 or int(m[1])%100==0 else m[1]+' '+m[2],x)
    if R['cv']=='، ':x=x.replace(',','،')
    x=re.sub(r'DEC(\d0)',lambda m:{'20':'العشرينيات','30':'الثلاثينيات','40':'الأربعينيات','50':'الخمسينيات','60':'الستينيات','70':'السبعينيات','80':'الثمانينيات','90':'التسعينيات'}[m[1]],x)
    if R.get('lg')=='hu':x=hung(x)
    return x
if __name__=='__main__':
    import random
    g=sys.argv[1];G=carrega(g);T=textos();v=[monta(G,t) for t in T]
    ruim=[(t,x) for t,x in zip(T,v) if '{' in x or re.findall(r'\d{4}',t) and sorted(re.findall(r'\d{4}',t))!=sorted(re.findall(r'\d{4}',x))]
    print(g,len(v),'problemas',len(ruim),ruim[:4])
    a,b,c=v[:560],v[560:len(L("textos_pt.txt"))],v[len(L("textos_pt.txt")):]
    for f,x in zip('1 2 70'.split(),(a,b,c)):open(g+f+'.txt','w').write('\n'.join(x)+'\n')
    random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 1)
    for i in random.sample(range(len(T)),45 if len(sys.argv)<4 else int(sys.argv[3])):print(v[i],'  <<',T[i][:50])
