# Corta cada texto em: frase -> partes ligadas por "e" -> núcleo + complementos (ano, clube...), para traduzir cada pedaço uma vez só
import re,json,collections
from molde import L,JUNTA,MANTEM
from molde2 import RP,PA,NAC,SO,textos
AP=re.compile(r'(?:\b(com|por|de|em|a|contra|sobre) )?(?:\b(da|do|dos|das|na|no|nas|nos|à|ao|às|aos|pela|pelo|a|o|os|as) )?$')
PREP={'da':'de','do':'de','dos':'de','das':'de','na':'em','no':'em','nas':'em','nos':'em','à':'a','ao':'a','às':'a','aos':'a','pela':'por','pelo':'por'}
def slots(s):
    s=re.sub(r'(com o|do|Azul e o) América\b',r'\1 Américaₓ',s)
    out=[];a=[];i=0
    ms=[(m.start(2),m.end(2),'p') for m in RP.finditer(s)]
    dentro=lambda x,y:any(p<y and x<q for p,q,_ in ms)
    for m in JUNTA.finditer(s):
        x=m.group(0)
        if dentro(m.start(),m.end()):
            continue
        if m.start()==0 and (' ' not in x and '-' not in x or re.match('(Ex|Vice)-',x)):continue
        if any(w.strip('.') in MANTEM for w in x.split(' ')) and 'ₓ' not in x:continue
        ms.append((m.start(),m.end(),'n'))
    for m in re.finditer(r'(?<![\w-])\d+(?!\w)',s):
        if not dentro(m.start(),m.end()):ms.append((m.start(),m.end(),'y'))
    ms.sort();q='';i=0
    for x,y,t in ms:
        q+=s[i:x]
        if t!='y':
            m=AP.search(q);pr,ar=m.groups()
            if ar in PREP:base=PREP[ar]+' '
            elif ar:base=(pr+' ' if pr else '')
            else:base=None
            if ar:
                q=q[:m.start()]+base
                if t=='n':t='c'
        a.append((t,s[x:y].replace('ₓ','')));q+='{%s}'%t;i=y
    return q+s[i:],a
HE=r'(?:vice|campeão|bicampeão|tricampeão|tetracampeão|bi inglês|tri carioca|capitão|terceiro|quarto|quartas|técnico|ídolo|venceu|ganhou|dirigiu|classificou|treinou|ouro olímpico|prata olímpica|bronze olímpico|terminou|dono|autor|passou|reserva|formador|é|foi|craque|norueguês|italiano|marroquino)'
COMP={'Copa':'WC','Eurocopa':'EU','Copa América':'CA','Copa Africana':'AF','Copa da Ásia':'AS','Copa Ouro':'GO','Copa das Confederações':'CF','Sul-Americano':'SA','Olimpíadas':'OL','Copa do Golfo':'GU'}
CR='|'.join(sorted(COMP,key=len,reverse=True))
CAU=[(k,re.compile(r+'$')) for k,r in [
 ('T3',r'(,?) em \{y\}, \{y\} e \{y\}'),('T2',r'(,?) em \{y\} e \{y\}'),('T1',r'(,?) em \{y\}'),
 ('W2',r'(,?) com \{(p(?=\} e \{p)|[nc](?=\} e \{[nc]))\} e \{([pnc])\}'),('W1',r'(,?) com \{([pnc])\}'),
 ('A',r'(,?) depois de \{y\} anos'),('@',r'(,?) (?:na|da|nas|do|no) ('+CR+r') de \{y\}'),('V',r'(,?) contra \{([pnc])\}')]]
NUM={'bicampeão':2,'tricampeão':3,'tetracampeão':4,'duas vezes campeão':2,'três vezes campeão':3,'quatro vezes campeão':4,'cinco vezes campeão':5,'seis vezes campeão':6,'oito vezes campeão':8,'nove vezes campeão':9,'treze vezes campeão':13,'campeão':1,'vice':0}
PAIS={'alemão':'Alemanha','argelino':'Argélia','argentino':'Argentina','australiano':'Austrália','austríaco':'Áustria','belga':'Bélgica','brasileiro':'Brasil','búlgaro':'Bulgária','chileno':'Chile','colombiano':'Colômbia','coreano':'Coreia','costarriquenho':'Costa Rica','croata':'Croácia','dinamarquês':'Dinamarca','escocês':'Escócia','esloveno':'Eslovênia','espanhol':'Espanha','francês':'França','grego':'Grécia','holandês':'Holanda','húngaro':'Hungria','inglês':'Inglaterra','iraniano':'Irã','islandês':'Islândia','italiano':'Itália','iugoslavo':'Iugoslávia','japonês':'Japão','marroquino':'Marrocos','mexicano':'México','norueguês':'Noruega','paraguaio':'Paraguai','polonês':'Polônia','português':'Portugal','romeno':'Romênia','russo':'Rússia','salvadorenho':'El Salvador','saudita':'Arábia Saudita','soviético':'União Soviética','sueco':'Suécia','sul-africano':'África do Sul','suíço':'Suíça','tcheco':'Tchecoslováquia','turco':'Turquia','uruguaio':'Uruguai'}
def norma(q):
    q=re.sub(r'\b(a|ao) (?=\{p\})',lambda m:'' if m[1]=='a' else m[0],q)
    q=re.sub(r'\be (em|de|com|por|a) (?=\{)','e ',q)
    q=q.replace(' da Euro de ',' da Eurocopa de ').replace('para a Euro de','para a Eurocopa de').replace('nas Eliminatórias da Euro','nas Eliminatórias da Eurocopa')
    for x,y in [('terceiro na ','terceiro lugar na '),('quarto na ','quarto lugar na '),('quarto colocado','quarto lugar'),('na Olimpíada de','nas Olimpíadas de'),('primeira vaga','vaga'),('à sua primeira','à primeira'),('a sua primeira','a primeira'),('foi vice','vice'),('foi campeão','campeão'),('bi inglês','bicampeão inglês'),('tri carioca','tricampeão carioca'),('vice-campeão do mundo','vice do mundo'),('vice-campeão ','vice '),('título mundial de','título de'),('O pai','pai'),('O primeiro','primeiro'),('O professor','professor'),('quartas da','quartas na'),('quartas de final','quartas'),('campeão asiático','campeão da Ásia'),('multicampeão da Europa','multicampeão')]:q=q.replace(x,y)
    q=re.sub(r'^ganhou a (Copa América|Copa Ouro) de (\{y\})(?=$|,)',r'campeão da \1 de \2',q)
    q=re.sub(r'(da|na) (Copa América|Copa Ouro|Copa Africana) em \{y\}',r'\1 \2 de {y}',q)
    return q
def nucleo(q):
    t=[]
    while 1:
        for k,r in CAU:
            m=r.search(q)
            if m and m.start()>0 and not(k=='@' and not re.match(r'(vice|campeão|terceiro lugar|quarto lugar|quinto lugar|semifinalista|quartas|(levou \{\w\}|levou) (às?|ao) |capitão de|goleiro|zagueiro de|artilheiro|craque|venceu|ganhou de|eliminou|tirou|jogador|herói|bronze|semifinal|vice|fez|marcou|dirigiu|dois gols|foi|já|auxiliar|bi|três gols|ganhou o grupo)',q)):
                g=m.groups();t.insert(0,(k,g[0],COMP[g[1]] if k=='@' else ''));q=q[:m.start()];break
        else:break
    m=re.match('('+'|'.join(sorted(NUM,key=len,reverse=True))+r')(?: (.*))?$',q)
    if m:
        n=NUM[m[1]];r={'mundial':'do mundo','africano de nações':'africano','da África':'africano'}.get(m[2],m[2] or '')
        if r in PAIS:q='#%d|P:%s'%(n,PAIS[r])
        elif not re.search(r'\{|,| e |como|vários|clubes|países|quatro grandes|invicto|sauditas|de tudo|em duas|que ',r) or r in('da Europa e do mundo',):q='#%d|%s'%(n,r)
    return q,t
def frase(s):
    q,a=slots(s)
    q=norma(q)
    ps=re.split(r' e (?='+HE+r'\b)',q);r=[];i=0
    for p in ps:
        if i and re.match('(norueguês|italiano|marroquino)( com|$)',p):p='campeão '+p
        n=len(re.findall(r'\{\w\}',p));h,t=nucleo(p);r.append((h,t,a[i:i+n]));i+=n
    return r
def analisa(t):
    r=[]
    for s in re.split(r'(?<=[.!?]) ',t):
        f=s[-1] if s[-1] in '.!?' else '';s=s[:-1] if f else s
        nac=None
        m=re.match(r'(\w+)(, |$)',s)
        if m and m.group(1).lower() in NAC:
            nac=m.group(1).lower();s=s[m.end():]
        elif re.match(r'[A-ZÁÉÍÓÚ][a-zà-ú]+ ',s) and not re.match(r'(Big|El|La|Chelato|Jomo) ',s) or re.match(r'[ÉA] ',s) or re.match('(Ex|Vice)-',s) or re.match(r'O (?!Rei M|Gên|Bru|Gal|Imp|Kai|Mae|Mag|Prí|Tro|Bis|Bom)',s):s=s[0].lower()+s[1:]
        r.append((nac,frase(s) if s else [],f))
    return r
if __name__=='__main__':
    K=collections.Counter();N=collections.defaultdict(set);ex={}
    for t in textos():
        for nac,ps,f in analisa(t):
            for h,c,a in ps:
                K[h]+=1;ex.setdefault(h,t)
                for ty,v in a:N[ty].add(v)
    M=sorted(k for k in K if k[0]!='#' and k not in('{c}','{n}','E foi'));print(sorted({k.split('|')[1] for k in K if k[0]=='#'}));open('nucleos.txt','w').write('\n'.join(M)+'\n')
    print(len(M),sum(map(len,M)))
    for i,m in enumerate(M,1):print(i,m)
    print(collections.Counter((k,c) for t in textos() for _,p,_ in analisa(t) for h,l,a in p for k,_,c in l))
    print('N',sorted(N['n']));print('C',sorted(N['c']))
