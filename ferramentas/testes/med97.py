# pontos por jogo e títulos de 1974 em diante, no automático. SBOF escolhe o arquivo
import sys,time
from mun import *
NAT=sys.argv[1].split(',');N=int(sys.argv[2])
S2=SIM.replace("for(let g=0;g<30;g++){","X.novaCopa(X.EXN().findIndex(c=>c[0]>=1974&&c[3].some(q=>q[0]===nat||nat==='Germany'&&/Germany/.test(q[0]))));for(let g=0;g<30;g++){",1).replace("s.C.st.gc]","s.C.st.gc,s.C.st.v,s.C.st.e]",1)
with sync_playwright() as p:
    T=time.time();tot=[]
    for n in NAT*(N//2):
        g=pagina(p);o=g.evaluate(S2,[n,2]);q=[x for h in o for x in h if x[0]>=1974];tot+=q;g.context.browser.close()
    j=sum(x[3] for x in tot);print(len(tot),'copas',j,'jogos','ppj %.3f'%(sum(3*x[6]+x[7] for x in tot)/j),'gp %.2f gc %.2f'%(sum(x[4] for x in tot)/j,sum(x[5] for x in tot)/j),'títulos',sum('ampe' in x[1] and 'Vice' not in x[1] for x in tot),round(time.time()-T),'s')
