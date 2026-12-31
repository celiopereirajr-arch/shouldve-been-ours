from mun import *
with sync_playwright() as p:
    g=pagina(p)
    r=g.evaluate("""()=>{const X=__x,o=[];let n=0;for(const c of X.EXN()){for(const t of c[3]){}}
     const sel=[...document.getElementById('tm').options].map(o=>o.value);for(const nat of sel){if(!X.S){const e=document.getElementById('tm');X.A.new();if(!X.S)X.A.new()}X.S.nat=nat;X.S.hist=[];
      for(let i=0;i<X.EXN().length;i++){X.novaCopa(i);if(!X.EXN()[i][3].some(t=>X.mi()>=0)||X.mi()<0)continue;X.A.tecp();const b=[...document.querySelectorAll('.tco')];n++;if(b.length<3)o.push([nat,i,b.length]);b.forEach(q=>{if(!q.querySelector('b').textContent||q.children.length<2)o.push([nat,i,q.innerText])})}}return[n,o]}""");print(r)
    # língua: tudo traduzido
    for l in['en','ja','ar','de']:
        x=g.evaluate("""l=>{const X=__x;let s=document.getElementById('lg');X.A.menu();X.A.tl('novo');return !!document.querySelector('#lg')}""",l)
    g.evaluate("""()=>{const X=__x;X.A.tl('novo');const e=document.getElementById('tm');e.value='France';e.dispatchEvent(new Event('change',{bubbles:true}));document.getElementById('yy').value='1978';X.A.new();if(!X.S)X.A.new()}""");g.wait_for_selector('.ptec');g.keyboard.press('Escape');print('esc',g.locator('.ptec').count())
    g.click('.ptec summary');g.fill('#tcn','Albert Batteux 9');g.click('[data-a=tecn]');print(g.inner_text('#msg'));g.fill('#tcn','Lucien Leduc');g.click('[data-a=tecn]');g.wait_for_timeout(100);print(g.inner_text('#msg'),g.evaluate('()=>__x.S.C.tc'))
    g.click('[data-a=tecp]');print(g.inner_text('.ptec')[:600])
