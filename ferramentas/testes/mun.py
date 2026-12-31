from playwright.sync_api import sync_playwright
import glob,collections,sys,json
import os
H=open(os.environ.get('SBOF','/home/claude/copa/g/index.html')).read().replace("\ndocument.addEventListener('visib","\nwindow.__ano=()=>Y();window.__x={tk:()=>tick(),cob:()=>cob(),passo:()=>passo(),get S(){return S},get G(){return G},A,tabela,res,lados,nod,grp,mi,campeao,pt,pool,forca,P,avanca,novaCopa,EXN:()=>COPAS,fase,sugere,VW,live,conv,desenha:()=>draw()};\ndocument.addEventListener('visib",1).replace("function draw(){","function draw(){if(window.__q)return;",1).replace("function save(){","function save(){if(window.__q)return;",1).replace("if(l.length)return arriscar(","if(l.length&&!window.__sa)return arriscar(",1)
SIM="""([nat,runs])=>{window.__q=1;const X=__x,out=[];for(let c=0;c<runs;c++){let h=[];
 window.__q=0;X.A.menu();X.A.tl('novo');document.getElementById('tm').value=nat;document.getElementById('tm').dispatchEvent(new Event('change',{bubbles:true}));X.A.new();if(!X.S)X.A.new();window.__q=1;
 for(let g=0;g<30;g++){X.A.sug();X.A.fecha();if(X.S.ph!=='prep')throw 'conv '+X.S.C.sq.length;X.A.sem('col');X.A.sem('fis');X.A.sem('fol');let n=0;
  while(X.S.ph==='copa'){if(++n>14)throw 'muitos jogos';X.VW.jogo();X.VW.copa();X.VW.elenco();X.VW.time();X.A.trn('rec');X.A.play();let k=0;while(!X.G.fim){if(++k>600)throw 'preso';const G=X.G;if(X.cob()){if(X.cob().f==='meu'){document.body.insertAdjacentHTML('beforeend','<input id=pk value='+X.G[X.G.h.mine?'h':'a'].xi.find(z=>z!=null)+'>');X.A.bate();document.getElementById('pk').remove()}else X.passo();continue}if(!G.run)X.A.pause();else{X.A.pause();X.A.pause()}}X.live();X.A.done()}
  X.VW.jogo();X.VW.copa();X.VW.hist();const s=X.S,ok=X.nod().every((q,j)=>s.C.dn[j]);if(!ok)throw 'incompleta '+X.S.hist[0].y;h.push([s.hist[0].y,s.hist[0].f,s.hist[0].ch,n,s.C.st.gp,s.C.st.gc]);const m=JSON.stringify(s).length;if(m>90000)throw 'grande '+m;const z=s.ci;if(!document.createElement('i')||s.hist[0].y===2026)break;try{X.A.prox()}catch(e){break}if(X.S.ci===z)break}
 out.push(h)}window.__q=0;return out}"""
def pagina(p,**k):
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0]);x=b.new_context(viewport={'width':390,'height':844},**k);g=x.new_page();g.add_init_script("window.__sa=1;try{for(const k of['pmundial','prancheta95'])localStorage.setItem(k+'bv','1')}catch(e){document.addEventListener('DOMContentLoaded',()=>setTimeout(()=>document.querySelector('.bv')?.remove()))}");g.on('pageerror',lambda e:print('ERR',e))
    g.route('**/*',lambda r:(r.fulfill(body=H,content_type='text/html') if r.request.url.endswith('.html') else r.continue_()) if r.request.url.startswith('file') else r.abort());g.goto('file:///home/claude/copa/g/index.html');g.wait_for_selector('.capa',timeout=12000);g.evaluate("document.querySelector('[data-a=tl][data-v=novo]')?.click()");return g
if __name__=='__main__':
  with sync_playwright() as p:
    g=pagina(p)
    for nat,n in [('Brazil',8),('Germany',2),('Mexico',2),('Soviet Union',1)]:
        o=g.evaluate(SIM,[nat,n]);f=collections.Counter(q[1] for h in o for q in h);j=sum(q[3] for h in o for q in h);print(nat,'copas',sum(map(len,o)),dict(f),'gols/jogo %.2f %.2f'%(sum(q[4] for h in o for q in h)/j,sum(q[5] for h in o for q in h)/j))
        if nat=='Brazil':print(o[0])
