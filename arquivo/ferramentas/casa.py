# lê maos.txt, confere nome+ano com as bases e com quem já está no jogo
import csv,collections,re,sys,json
sys.path.insert(0,'/home/claude/copa')
from fontes import nz
B='/home/claude/copa/pos/'
def linhas(f):
    for l in open(f):
        if ':' not in l:continue
        t,x=l.strip().split(':',1)
        for z in x.split(','):
            m=re.match(r'\s*(.+) (\d{4}) ([GDMF]) (\d+)(?: (\d\d)-(\d\d))?$',z)
            if not m:print('FORMATO',z);continue
            yield (t,)+m.groups()
if __name__=='__main__':
    ix=collections.defaultdict(list)
    for r in csv.DictReader(open(B+'people.csv')):
        d=r['date_of_birth']
        if r['type'] in('player','coach','manager') and d[:4].isdigit():
            for n in{' '.join(nz(r['name'])),' '.join(nz(r['full_name']))}:
                if n:ix[n].append((d,r['nationality'],r['position'] or r['position_detail'],r['name']))
    for r in csv.DictReader(open(B+'pp.csv')):
        if r['date_of_birth']:ix[' '.join(nz(r['player_name']))].append((r['date_of_birth'][:10],r['citizenship'],r['position'],r['player_name']))
    ok=0
    for t,n,b,o,p,f,u in linhas('/home/claude/copa/maos.txt'):
        if p=='1':continue
        c=ix.get(' '.join(nz(n)),[]);g=[q for q in c if abs(int(q[0][:4])-int(b))<=0]
        if g:ok+=1;continue
        print(t,'|',n,b,'|',sorted({(q[0][:4],q[1][:22],q[2][:12]) for q in c if abs(int(q[0][:4])-int(b))<13})[:5])
    print('ok',ok)
