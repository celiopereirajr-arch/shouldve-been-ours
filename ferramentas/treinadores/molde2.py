import re,json,collections
from molde import L,JUNTA,MANTEM
P=json.load(open('/home/claude/shouldve-been-ours/dados/paises.json'))
AL={'Coreia':'Coreia do Sul','Holanda':'Holanda','Catar':'Catar','Irlanda':'Irlanda','Arábia Saudita':'Arábia Saudita','os Estados Unidos':'Estados Unidos'}
PA=sorted({v['nome'] for v in P.values()}|{'Coreia','Catar','Venezuela','Curaçao','Grécia','Mali','Zâmbia','Congo','Gales','Irlanda','Sérvia','Iugoslávia','União Soviética','Uzbequistão','Jordânia','Togo','Angola','Holanda','Tunísia','Escócia'},key=len,reverse=True)
NAC='alemão americano argentino australiano austríaco belga brasileiro bósnio colombiano croata dinamarquês escocês eslovaco esloveno espanhol francês galês grego holandês húngaro inglês iraniano iraquiano irlandês israelense italiano iugoslavo marroquino nigeriano norueguês paraguaio polonês português romeno soviético sueco sérvio tcheco tchecoslovaco uruguaio'.split()
SO=set('baba bolillo bumbes caimán drillo laban machillo maño piksi piojo pipo récord åby'.split())
RP=re.compile(r'(?:(?<=\s)|^)(?:(da|do|na|no|à|ao|pela|pelo|a|o|os|dos|nos|às|aos) )?('+'|'.join(map(re.escape,PA))+r')(?![\w-])')
def partes(t):
    r=[]
    for s in re.split(r'(?<=[.!?]) ',t):
        f=s[-1] if s[-1] in '.!?' else '';s=s[:-1] if f else s
        m=re.match(r'(\w+)(, |$)',s)
        if m and m.group(1).lower() in NAC:
            r.append(('N:'+m.group(1).lower(),[],', ' if m.group(2)==', ' else f));s=s[m.end():]
            if not s:continue
        s=re.sub(r'(com o|do|Azul e o) América\b',r'\1 Américaₓ',s)
        if not re.match(r'(Big|El|La|Chelato|Jomo)\b',s) and not re.match(r'\w+ [A-ZÁÉ]',s):s=s[0].lower()+s[1:]
        a=[]
        def g(m):a.append('P:'+m.group(2));return (m.group(1)+' ' if m.group(1) else '')+'{p%d}'%len(a)
        q=RP.sub(g,s)
        def h(m):
            x=m.group(0)
            if m.start()==0 and ' ' not in x and '-' not in x or any(w.strip('.') in MANTEM for w in x.split(' ')) and 'ₓ' not in x:return x
            a.append(x);return '{n%d}'%len(a)
        q=JUNTA.sub(h,q)
        q=re.sub(r'\b(1[89]|20)\d\d\b',lambda m:(a.append(m.group(0)),'{y%d}'%len(a))[1],q)
        q=re.sub(r'(?<![\w{-])\d+(?!\w*\})',lambda m:(a.append(m.group(0)),'{y%d}'%len(a))[1],q)
        q=re.sub(r'\b(da|do|na|no|à|ao|pela|pelo|a|o|os|dos|nos|às|aos) (?=\{[pn])',lambda m:{'da':'de ','do':'de ','dos':'de ','na':'em ','no':'em ','nos':'em ','à':'a ','ao':'a ','aos':'a ','às':'a ','pela':'por ','pelo':'por ','a':'','o':'','os':''}[m[1]],q)
        q=re.sub(r' e (com|em|de|por) (?=\{)',' e ',q)
        o=[int(x) for x in re.findall(r'\{\w(\d+)\}',q)];q=re.sub(r'\{\w(\d+)\}',lambda m:'{%d}'%(o.index(int(m[1]))+1),q);a=[a[i-1].replace('ₓ','') for i in o]
        r.append((q[0].lower()+q[1:],a,f))
    return r
def textos():
    T=L('textos_pt.txt');g=json.load(open('1970.json'))
    return T+sorted({q[4] for t in g for q in g[t]}-set(T))+['Bicampeão da Europa com o Nottingham Forest.','Campeão com o Bayern e com o Borussia Mönchengladbach.','Faz milagre com time pequeno na Ucrânia.']
if __name__=='__main__':
    K=collections.Counter();pn=collections.Counter()
    for t in textos():
        for q,a,_ in partes(t):
            K[q]+=1
            for x in a:
                if x[:2]=='P:':pn[x[2:]]+=1
    M=[k.replace('terceiro na ','terceiro na ') for k in sorted(k for k in K if k[:2]!='N:' and k not in SO)];open('moldes.txt','w').write('\n'.join(M)+'\n')
    print(len(M),sum(map(len,M)),len([k for k in K if k[:2]=='N:']),len(pn));print(sorted(pn))
