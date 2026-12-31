import sys;sys.path.insert(0,'/home/claude/t')
import mun;from mun import *
from PIL import Image
mun.H=mun.H.replace("window.__x={","window.__e=x=>eval(x);window.__x={",1)
INI="([y,q])=>{const X=__x;X.A.menu();X.A.tl('novo');document.getElementById('tm').value=q||'Brazil';document.getElementById('tm').dispatchEvent(new Event('change',{bubbles:true}));X.A.new();if(!X.S)X.A.new();X.novaCopa(COPAS.findIndex(c=>c[0]===y));X.S.ph='conv'}"
JOGA="""()=>{window.__q=1;const X=__x;let n=0;X.A.sem('col');X.A.sem('fis');X.A.sem('fol');while(X.S.ph==='copa'&&++n<14){X.A.play();let k=0;while(!X.G.fim&&++k<900){const G=X.G;if(G.av?.esc!=null){X.A.fica();clearTimeout(__e('timer'));continue}if(X.cob()){if(X.cob().f==='meu'){document.body.insertAdjacentHTML('beforeend','<input id=pk value='+X.G[X.G.h.mine?'h':'a'].xi.find(z=>z!=null)+'>');X.A.bate();document.getElementById('pk').remove()}else X.passo();continue}if(!G.run)X.A.pause();else{X.A.pause();X.A.pause()}}X.A.done()}window.__q=0;__e('draw()');return n}"""
I=[]
if __name__=='__main__':
  with sync_playwright() as p:
    def foto():
        g.wait_for_timeout(250);f=f'/tmp/k{len(I)}.png';g.screenshot(path=f);I.append(f)
    g=pagina(p);g.evaluate(INI,[2010,'']);g.evaluate("()=>{const c=__x.S.C;c.sq=__x.sugere();const id=n=>__x.pool('Brazil',2010).find(i=>__x.P(i).n===n);for(const n of['Paulo Henrique Ganso','Neymar']){const i=id(n);if(!c.sq.includes(i)){const k=c.sq.findLastIndex(z=>__x.P(z).o===(n==='Neymar'?'A':'M'));c.sq[k]=i}}__e(\"cf='M'\");__e('draw()');[...document.querySelectorAll('.row')].find(r=>/Ganso/.test(r.textContent)).scrollIntoView({block:'center'})}");foto()
    print(g.evaluate("[...document.querySelectorAll('.row')].filter(r=>/promessa/.test(r.textContent)).map(r=>r.innerText.replace(/\\n/g,' '))"))
    g.evaluate("__x.A.fecha()");print('aposta',g.evaluate("Object.entries(__x.S.C.pr||{}).map(([i,v])=>[__x.P(+i).n,__x.forca(+i,2010),v])"))
    print('jogos',g.evaluate(JOGA));print('mudou',g.evaluate("[__x.S.hist[0].f,Object.entries(__x.S.ev||{}).map(([i,q])=>[__x.P(+i).n,__x.S.C.ap[i]||0,...q[0]])]"))
    g.evaluate("scrollTo(0,300)");foto()
    g.evaluate("__x.A.prox()");print('2014',g.evaluate("Object.keys(__x.S.ev||{}).map(i=>[__x.P(+i).n,__x.forca(+i,2014),__e('mudou')(+i,2014)])"))
    g.evaluate("()=>{__x.A.sug();__x.A.fecha()}");g.evaluate(JOGA);g.evaluate("()=>{__x.A.tab('hist');__x.A.abah('k')}");foto();print(g.evaluate("document.documentElement.scrollWidth"))
    m=[Image.open(f) for f in I];o=Image.new('RGB',(len(m)*390,844))
    for i,z in enumerate(m):o.paste(z,(i*390,0))
    o.save('/tmp/carr.png')
