from mun import *
with sync_playwright() as p:
    g=pagina(p)
    g.evaluate("""()=>{const X=__x;document.getElementById('tm').value='Brazil';document.getElementById('tm').dispatchEvent(new Event('change',{bubbles:true}));document.getElementById('yy').value='1974';X.A.new();if(!X.S)X.A.new();X.S.hist=[{y:1970,f:'Campeão',ok:true,ch:'Brasil',tc:'Mário Zagallo'}]}""")
    g.wait_for_timeout(200);g.click('.ptec .tco');g.wait_for_timeout(100)
    for l in sys.argv[1:] or ('pt','es','en','ja'):
        g.evaluate("()=>__x.A.cfg()");g.select_option('#lg',l);g.evaluate("()=>{__x.A.cfg();__x.A.tecp()}");g.wait_for_timeout(200);print(l,g.inner_text('.ptec').replace('\n',' | ')[:520]);g.evaluate("()=>document.querySelector('.ptec').remove()")
