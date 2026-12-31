from motor import *
import os
D='../shouldve-been-ours/dados/treinadores/'
C26=dict(x.split('=') for x in '''Czech Republic=Miroslav Koubek;Mexico=Javier Aguirre;South Africa=Hugo Broos;South Korea=Hong Myung-bo;Bosnia and Herzegovina=Sergej Barbarez;Canada=Jesse Marsch;Qatar=Julen Lopetegui;Switzerland=Murat Yakin;Brazil=Carlo Ancelotti;Haiti=Sébastien Migné;Morocco=Mohamed Ouahbi;Scotland=Steve Clarke;Australia=Tony Popovic;Paraguay=Gustavo Alfaro;Turkey=Vincenzo Montella;United States=Mauricio Pochettino;Curaçao=Dick Advocaat;Ecuador=Sebastián Beccacece;Germany=Julian Nagelsmann;Ivory Coast=Emerse Faé;Japan=Hajime Moriyasu;Netherlands=Ronald Koeman;Sweden=Graham Potter;Tunisia=Sabri Lamouchi/Hervé Renard;Belgium=Rudi Garcia;Egypt=Hossam Hassan;Iran=Amir Ghalenoei;New Zealand=Darren Bazeley;Cape Verde=Bubista;Saudi Arabia=Georgios Donis;Spain=Luis de la Fuente;Uruguay=Marcelo Bielsa;France=Didier Deschamps;Iraq=Graham Arnold;Norway=Ståle Solbakken;Senegal=Pape Thiaw;Algeria=Vladimir Petković;Argentina=Lionel Scaloni;Austria=Ralf Rangnick;Jordan=Jamal Sellami;Colombia=Néstor Lorenzo;DR Congo=Sébastien Desabre;Portugal=Roberto Martínez;Uzbekistan=Fabio Cannavaro;Croatia=Zlatko Dalić;England=Thomas Tuchel;Ghana=Carlos Queiroz;Panama=Thomas Christiansen'''.split(';'))
COMUM={'josef','jose','juan','carlos','luis','jorge','karl','francisco'}
R={y:{t:(C26[t].split('/') if y=='2026' else [n for n,_ in C[(y,t)]]) for t in G[y]} for y in G}
R['1958']['Austria']=['Josef Argauer']
json.dump(R,open(D+'reais.json','w'),ensure_ascii=False,indent=1)
import unicodedata as U
def norm(x):
    x=U.normalize('NFD',x);x=''.join(c for c in x if not U.combining(c)).lower().replace('-','')
    x=x.replace('trellez','trelles').replace('lobanovsky ','lobanovskyi ').replace('algohari','elgohary')
    return {w for w in x.split() if w not in COMUM and (len(w)>3 or len(x.split())<3)}
W={};usos={}
for l in open('mundo.txt'):
    y,n,z=l.strip().split('|');W.setdefault(y,[]).append((n,z))
P={};done=0;pend=[]
for t in L:
    for y in G:
        if t not in G[y] or y=='1970':continue
        c=[[n,k,per(t,n,int(y)),texto(n,int(y),t)] for n,k in cand(t,int(y))]
        reais=[w for n in R[y][t] for w in norm(n)]
        ok=[q for q in c if q[3] or norm(q[0])&set(reais)]
        if len(ok)>=3:c=ok
        else:
            tem=[q[0] for q in ok]
            for n,z in GR.get((t,y),[]):
                if len(ok)<3 and n not in tem and n not in [q[0] for q in c]:ok.append([n,'m','',z]);c.append([n,'m','',z])
            real_y={n.split()[-1].lower() for t2 in R[y] for n in R[y][t2]}
            for n,z in sorted(W[y],key=lambda q:usos.get((y,q[0]),0)):
                if len(ok)<3 and n not in [q[0] for q in ok] and n.split()[-1].lower() not in real_y:
                    ok.append([n,'m','',z]);usos[y,n]=usos.get((y,n),0)+1
            c=ok
        P.setdefault(y,{})[t]=c
        if len(c)>=3 and all(x[3] for x in c):done+=1
        else:pend.append((y,t,[x[0] for x in c if not x[3]],len(c)))
json.dump(dict(sorted(P.items())),open(D+'rascunho.json','w'),ensure_ascii=False,indent=1)
print(sum(len(v) for v in R.values()),all(all(v.values()) for v in R.values()),'prontas',done,'pendentes',len(pend));print(pend)
from collections import Counter
print(json.dumps(P['1998']['Brazil'],ensure_ascii=False),json.dumps(P['2006']['Italy'],ensure_ascii=False))

for y in P:
    for t in P[y]:
        if not any(norm(n)&norm(q[0]) for n in R[y][t] for q in P[y][t]):print('REAL FORA',y,t,R[y][t])
