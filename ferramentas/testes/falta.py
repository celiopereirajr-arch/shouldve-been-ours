import sys;sys.path.insert(0,'/home/claude/t')
import mun
from carr import *
# percorre o jogo em inglês e junta tudo o que ficou sem tradução; depois em português e lista o texto visto
with sync_playwright() as p:
    g=pagina(p);g.evaluate("()=>{window.__f={};window.__v={};__e('falta=c=>window.__f[c]=1')}")
    P="""()=>{const X=__x,E=__e,w=()=>{for(const t of['time','jogo','copa','elenco','hist']){E(`tab='${t}'`);if(t==='hist')for(const k of'cpavwukntqj'){E(`abaH='${k}'`);E('draw()');E('traduz')(document.body)}else{E('draw()');E('traduz')(document.body)}}E("tab='jogo'")};
      E('popTec()');E('traduz')(document.body);X.A.tec(document.querySelector('.tco').dataset.v);X.S.C.sq=X.sugere();E('draw()');E('traduz')(document.body);X.A.fecha();E('traduz')(document.body);X.A.fechaNot();w();X.A.cfg();E('traduz')(document.body);X.A.cfg();while(X.S.ph==='prep')X.A.sem('col');w();
      for(let n=0;n<8&&X.S.ph==='copa';n++){X.A.play();let k=0;while(!X.G.fim&&++k<900){clearTimeout(E('timer'));const G=X.G;if(k%4===0){E('draw()');E('traduz')(document.body)}if(G.av?.esc!=null){X.A.fica();continue}if(X.cob()){if(X.cob().f==='meu'){document.body.insertAdjacentHTML('beforeend','<input id=pk value='+E('meu')().xi.find(z=>z!=null)+'>');X.A.bate();document.getElementById('pk').remove()}else X.passo();continue}if(!G.run)X.A.pause();else E('tick')()}E('draw()');E('traduz')(document.body);X.A.done();document.querySelector('.prem')?.remove();w()}}"""
    for y in(1934,1958,1970,1994,2026):
        g.evaluate(INI,[y,'Brazil']);g.evaluate("__e('poeLingua')('en')");g.evaluate("()=>__e('falta=c=>window.__f[c]=1')");g.evaluate(P)
    g.evaluate("()=>{__e('ajuda()');__e('traduz')(document.body);__x.A.menu();__e('traduz')(document.body)}")
    r=g.evaluate("Object.keys(window.__f)");print(len(r));[print('  ',x[:110]) for x in r if any(c.isalpha() for c in x)][:0]
    print('\n'.join(x[:120] for x in r if len(x)>2)[:3500])
