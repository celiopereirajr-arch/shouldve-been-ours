# Último ano no banco com fonte: temporadas do Transfermarkt compiladas por salimt/football-datasets
import json,re,sys,unicodedata
def nz(s):
    s=s.replace('ß','ss')
    for a,b in('øo','đd','łl','Đd','ıi'):s=s.replace(a,b)
    return re.sub(r'[^a-z ]','',unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower().replace('-',' '))
HOM={'Bobby Brown','José Faria','Luis Suárez','António Oliveira','Dušan Uhrin','Artur Jorge','Raúl Cárdenas'} # nome igual, outra pessoa
C=[1930,1934,1938]+list(range(1950,2027,4))
L=json.load(open('/tmp/sal/m.json'));F=json.load(open('/home/claude/shouldve-been-ours/dados/treinadores/fim.json'))
mine={a:int(b) for a,b in(l.strip().split('|')[:2] for l in open('/home/claude/tec/fim.txt') if l[0]!='#')}
S={n:max(L[nz(n)])[0] for n in F if nz(n) in L and n not in HOM}
uc=lambda y:max([c for c in C if c<=min(y,2026)] or [0])
if __name__=='__main__':
    falta=[(n,y,S.get(n)) for n,y in mine.items() if uc(S.get(n,0))<uc(y)]
    up=[(n,mine[n],S[n]) for n in mine if n in S and uc(S[n])>uc(mine[n])]
    print('sobe',up);print(len(falta));print('; '.join(f'{n} {y}({s})' for n,y,s in falta))
