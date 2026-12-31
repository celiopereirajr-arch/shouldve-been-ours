# Parte cada texto em pedaços e troca anos e nomes próprios por marcas, para traduzir cada pedaço uma vez só
import re,json
L=lambda f:[x for x in open(f).read().split('\n') if x]
C=r"[A-ZÁÉÍÓÚÂÊÔÃÕÇŠŽČĆÖØÅÄÜĐȘŚŁÎ]"
MANTEM=set('''Copa Copas Eurocopa Eurocopas Euro Europa Champions Recopa Supercopa Libertadores Sul-Americana Sul-Americano América Ásia África Mundial Mundialito Olimpíada Olimpíadas Jogos Olímpicos Bola Ouro Chuteira Confederações Concacaf Oceania Caribe Golfo Eliminatórias Liga Nações UEFA Fifa FIFA Feiras Centenário Pan Pan-Americano Internacional Campeonato Inglês Alemão Espanhol Iugoslavo Dinamáquina Futebol Total Milagre Berna Grupo Morte Ártico Wunderteam WM Série A B VAR Roca Rio Branco Pan-Americanos Premier League Central Unidos'''.split())
P=json.load(open('/home/claude/shouldve-been-ours/dados/paises.json'));PS=set()
for v in P.values():PS|=set(re.findall(r'[\w-]+',v['nome']))
PS|=set('Bélgica Grécia Venezuela Nigéria Zâmbia Mali Congo Catar Marrocos Gales Escócia Irlanda Holanda Coreia Sul Norte Costa Rica Marfim Arábia Saudita Unidos Estados Nova Zelândia Soviética União Trinidad Tobago Verde Cabo Benin Moçambique Uzbequistão Angola Curaçao Bósnia'.split())-{'e','da','do'}
W=rf"(?:33 )?{C}[\w’'/\-\.]*[\w’'/]|{C}"
JUNTA=re.compile(rf"(?:{W})(?: (?:(?:de|da|do|del|la|dos|e o|of|y) (?={C}))?(?:{W}|60))*")
def pecas(t):
    out=[]
    for i,s in enumerate(re.split(r'(?<=[.!?:]) ',t)):
        fim=s[-1] if s[-1] in '.!?:' else '';s=s[:-1] if fim else s
        ps=re.split(r', (?=(?!e |que |com |de |em |na |no |o |a |um |uma |onde |quem |ouro)[\w])',s,maxsplit=1) if re.match(r'^[A-ZÁÉÍÓÚÂ][a-zà-ú]+(ês|ano|ão|leiro|ense|uaio|tino|biano|ês|ro|co|vo|no|ega|glês|ego|óvio|aco|ês|io|ga|iu|lgo|eu),',s) else [s]
        for k,p in enumerate(ps):out.append((p,k==0 and i>0,k>0,fim if k==len(ps)-1 else ','))
    return out
def molde(p,inicio=True):
    a=[]
    def f(m):
        g=m.group(0)
        ws=g.split(' ')
        if m.start()==0 and len(ws)==1:return g
        if any(w.strip('.') in MANTEM or w in PS for w in ws):
            return g
        a.append(g);return '{%d}'%len(a)
    q=JUNTA.sub(f,p)
    def y(m):a.append(m.group(0));return '{%d}'%len(a)
    q=re.sub(r'\b(1[89]|20)\d\d\b',y,q)
    return q,a
if __name__=='__main__':
    import collections
    T=L('textos_pt.txt')
    g=json.load(open('1970.json'));T+=sorted({q[4] for t in g for q in g[t]}-set(T))+['Bicampeão da Europa com o Nottingham Forest.','Campeão com o Bayern e com o Borussia Mönchengladbach.','Faz milagre com time pequeno na Ucrânia.']
    K=collections.Counter()
    for t in T:
        for p,_,meio,fim in pecas(t):
            q,a=molde(p);q=q[0].lower()+q[1:] if not re.match(r'(Copa|Bola|Liga|Mundial|Pan|[A-Z]\w+ [A-Z])',q) else q
            K[q]+=1
    print(len(T),len(K),sum(map(len,K)));open('/tmp/moldes.txt','w').write('\n'.join(sorted(K)))
