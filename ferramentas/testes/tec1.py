from mun import *
J="""(nat,y,ok)=>0"""
with sync_playwright() as p:
    g=pagina(p)
    g.evaluate("""()=>{const X=__x;document.getElementById('tm').value='Brazil';document.getElementById('tm').dispatchEvent(new Event('change',{bubbles:true}));document.getElementById('yy').value='1970';X.A.new();if(!X.S)X.A.new()}""")
    g.wait_for_selector('.ptec');g.wait_for_timeout(300);g.screenshot(path='/tmp/t1.png');print(g.inner_text('.ptec'))
    g.click('.ptec .tco:has-text("Zagallo")');g.wait_for_timeout(200);print('popup',g.locator('.ptec').count());g.screenshot(path='/tmp/t2.png')
    R="""()=>{const X=__x;X.A.sug();X.A.fecha();document.querySelector('.popn')&&0;const nt=document.querySelector('.popn')?.innerText;X.A.fechaNot();for(;X.S.ph==='prep';)X.A.sem('col');let n=0;while(X.S.ph==='copa'){if(++n>14)throw 1;X.A.play();let k=0;while(!X.G.fim){if(++k>900)throw 2;if(X.cob()){if(X.cob().f==='meu'){document.body.insertAdjacentHTML('beforeend','<input id=pk value='+X.G[X.G.h.mine?'h':'a'].xi.find(z=>z!=null)+'>');X.A.bate();document.getElementById('pk').remove()}else X.passo();continue}if(!X.G.run)X.A.pause();else{X.A.pause();X.A.pause()}}X.A.done()}return nt}"""
    nt=g.evaluate(R);print('NOT',nt[:500]);print(g.evaluate("()=>[__x.S.hist[0].y,__x.S.hist[0].f,__x.S.hist[0].tc]"))
    g.evaluate("()=>{__x.S.hist[0].ok=true;__x.S.hist[0].f='Campeão';__x.S.hist[0].ch='Brasil';document.querySelectorAll('.bv').forEach(b=>b.remove());__x.A.tab?.('hist')}")
    print([b for b in g.evaluate("()=>[...document.querySelectorAll('nav button,[data-a=tab]')].map(b=>b.outerHTML.slice(0,80))")][:6])
    g.click('[data-a=tab][data-v=hist]');g.evaluate("()=>__x.A.abah('w')");g.wait_for_timeout(200);print(g.inner_text('main')[:900]);g.screenshot(path='/tmp/t3.png')
    g.evaluate("()=>{__x.A.abah('c')}");print(g.inner_text('main')[:300])
    seen=[]
    for c in range(9):
        g.evaluate("()=>__x.A.prox()");g.wait_for_timeout(150)
        t=g.inner_text('.ptec');y=g.evaluate('()=>__ano()');z=t[t.find('Mário Zagallo'):][:330] if 'Zagallo' in t else '-';print('==',y,z.replace('\n',' | '))
        if y==1978:g.screenshot(path='/tmp/t4.png')
        g.evaluate("()=>{const b=[...document.querySelectorAll('.tco')].find(b=>b.dataset.v==='Mário Zagallo')||document.querySelector('.tco');b.click()}");g.evaluate(R);g.evaluate("()=>document.querySelectorAll('.bv').forEach(b=>b.remove())")
        if y>=2002:break
