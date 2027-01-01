# Equilíbrio das tendências. Repete o mesmo jogo de Copa muitas vezes, mudando só a tendência dos seus onze: o saldo de pontos tem que ficar igual e os gols, cartões e lesões, mudar
# uso: tendencias.py jogos [anos] [bônus de defesa dos sarrafeiros, só para medir] [seleções] ; SBOF escolhe o arquivo
import sys,mun
from mun import *
N=int(sys.argv[1]) if len(sys.argv)>1 else 1500;AN=[int(a) for a in (sys.argv[2] if len(sys.argv)>2 else '1970,1998,2014').split(',')];PG=sys.argv[3] if len(sys.argv)>3 else None
import math
mun.H=mun.H.replace("window.__x={","window.__e=x=>eval(x);window.__x={",1).replace("const TD=(i,k)=>{","const TD=(i,k)=>{if(window.__td){const r=window.__td(i,k);if(r!=null)return r}",1)
if PG:mun.H=mun.H.replace("const PAGA=.2,","const PAGA=%s,"%PG,1)
JOGO="""([y,nat,N,casos])=>{window.__q=0;const X=__x,E=__e;window.__td=null;X.A.menu();X.A.tl('novo');const t=document.getElementById('tm');t.value=nat;t.dispatchEvent(new Event('change',{bubbles:true}));X.A.new();if(!X.S)X.A.new();X.novaCopa(COPAS.findIndex(c=>c[0]===y));window.__q=1;X.A.sug();X.A.fecha();while(X.S.ph==='prep')X.A.sem('col');
 const base=JSON.stringify({...X.S,G:null}),out=[];
 for(const[nome,ki,v]of casos){const a=[0,0,0,0,0,0,0,0,0,0];
  for(let n=0;n<N;n++){E('S=JSON.parse('+JSON.stringify(base)+');G=null;forca.m={}');const sq=new Set(X.S.C.sq);window.__td=ki==null?null:(i,k)=>k===ki?(sq.has(i)&&X.P(i).o!=='G'?(X.S.C.xi.includes(i)||1?v:0):0):null;
   E('vai(false)');document.querySelector('.ris')?.remove();let k=0;const eu=X.G.h.mine?0:1;
   while(!X.G.fim&&++k<900){clearTimeout(E('timer'));const G=X.G;if(G.av?.esc!=null){X.A.fica();continue}if(X.cob()){if(X.cob().f==='meu'){const s=eu?G.a:G.h,b=s.xi.filter(z=>z!=null).sort((p,q)=>E('bat')(q)-E('bat')(p))[0];document.body.insertAdjacentHTML('beforeend','<input id=pk value='+b+'>');X.A.bate();document.getElementById('pk').remove()}else X.passo();continue}if(!G.run){G.av=null;G.run=true}E('tick()')}
   clearTimeout(E('timer'));const G=X.G,s=eu?G.a:G.h,o=eu?G.h:G.a;a[0]+=s.g>o.g?3:s.g===o.g?1:0;a[1]+=s.g;a[2]+=o.g;const my=i=>s.ids.includes(+i);a[3]+=Object.keys(G.yc).filter(my).length;a[4]+=Object.keys(G.rd).filter(my).length;a[5]+=(G.ls||[]).length;a[6]+=Object.keys(G.yc).filter(i=>!my(i)).length;a[7]+=Object.keys(G.rd).filter(i=>!my(i)).length;a[8]+=(s.g>o.g?3:s.g===o.g?1:0)**2}
  out.push([nome,...a.map(z=>z/N)])}window.__td=null;window.__q=0;return out}"""
if __name__=='__main__':
  with sync_playwright() as p:
    for y in AN:
      for nat in (sys.argv[4].split(',') if len(sys.argv)>4 else ['Brazil','Belgium']):
        g=pagina(p)
        try:o=g.evaluate(JOGO,[y,nat,N,[['neutro',9,0],['artilheiros +2',1,2],['quase não marcam -2',1,-2],['sarrafeiros +2',0,2],['leais -2',0,-2],['frágeis +2',2,2]]])
        except Exception as e:print(y,nat,'não deu:',str(e)[:160]);g.context.browser.close();continue
        for q in o:print(y,nat.ljust(8),q[0].ljust(20),'pts %.3f ±%.3f'%(q[1],math.sqrt((q[9]-q[1]**2)/N)),'faz %.2f toma %.2f'%(q[2],q[3]),'am %.2f verm %.3f les %.3f | deles am %.2f verm %.3f'%(q[4],q[5],q[6],q[7],q[8]))
        g.context.browser.close()
