from motor import *
import os
D='../shouldve-been-ours/dados/treinadores/'
C26=dict(x.split('=') for x in '''Czech Republic=Miroslav Koubek;Mexico=Javier Aguirre;South Africa=Hugo Broos;South Korea=Hong Myung-bo;Bosnia and Herzegovina=Sergej Barbarez;Canada=Jesse Marsch;Qatar=Julen Lopetegui;Switzerland=Murat Yakin;Brazil=Carlo Ancelotti;Haiti=Sébastien Migné;Morocco=Mohamed Ouahbi;Scotland=Steve Clarke;Australia=Tony Popovic;Paraguay=Gustavo Alfaro;Turkey=Vincenzo Montella;United States=Mauricio Pochettino;Curaçao=Dick Advocaat;Ecuador=Sebastián Beccacece;Germany=Julian Nagelsmann;Ivory Coast=Emerse Faé;Japan=Hajime Moriyasu;Netherlands=Ronald Koeman;Sweden=Graham Potter;Tunisia=Sabri Lamouchi/Hervé Renard;Belgium=Rudi Garcia;Egypt=Hossam Hassan;Iran=Amir Ghalenoei;New Zealand=Darren Bazeley;Cape Verde=Bubista;Saudi Arabia=Georgios Donis;Spain=Luis de la Fuente;Uruguay=Marcelo Bielsa;France=Didier Deschamps;Iraq=Graham Arnold;Norway=Ståle Solbakken;Senegal=Pape Thiaw;Algeria=Vladimir Petković;Argentina=Lionel Scaloni;Austria=Ralf Rangnick;Jordan=Jamal Sellami;Colombia=Néstor Lorenzo;DR Congo=Sébastien Desabre;Portugal=Roberto Martínez;Uzbekistan=Fabio Cannavaro;Croatia=Zlatko Dalić;England=Thomas Tuchel;Ghana=Carlos Queiroz;Panama=Thomas Christiansen'''.split(';'))
R={y:{t:(C26[t].split('/') if y=='2026' else [n for n,_ in C[(y,t)]]) for t in G[y]} for y in G}
json.dump(R,open(D+'reais.json','w'),ensure_ascii=False,indent=1)
P={};done=0;pend=[]
for t in L:
    for y in G:
        if t not in G[y] or y=='1970':continue
        c=[[n,k,per(t,n,int(y)),texto(n,int(y),t)] for n,k in cand(t,int(y))]
        reais=[n.split()[-1].lower() for n in R[y][t]]
        ok=[q for q in c if q[3] or q[0].split()[-1].lower() in reais]
        if len(ok)>=3:c=ok
        else:
            tem=[q[0] for q in ok]
            for n,z in GR.get((t,y),[]):
                if len(ok)<3 and n not in tem and n not in [q[0] for q in c]:ok.append([n,'m','',z]);c.append([n,'m','',z])
            if len(ok)>=3:c=ok
        P.setdefault(y,{})[t]=c
        if len(c)>=3 and all(x[3] for x in c):done+=1
        else:pend.append((y,t,[x[0] for x in c if not x[3]],len(c)))
json.dump(dict(sorted(P.items())),open(D+'rascunho.json','w'),ensure_ascii=False,indent=1)
print(sum(len(v) for v in R.values()),all(all(v.values()) for v in R.values()),'prontas',done,'pendentes',len(pend));print(pend)
from collections import Counter
print(json.dumps(P['1998']['Brazil'],ensure_ascii=False),json.dumps(P['2006']['Italy'],ensure_ascii=False))

s=lambda x:x.split()[-1].lower()
for y in P:
    for t in P[y]:
        for n in R[y][t]:
            if s(n) not in [s(q[0]) for q in P[y][t]]:print('REAL FORA',y,t,n)
