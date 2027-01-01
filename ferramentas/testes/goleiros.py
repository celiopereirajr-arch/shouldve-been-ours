# Goleiro machucado ou expulso: o jogo segue em cada situação, o gol nunca fica vazio e dá tempo de pôr o reserva antes da cobrança
from carr import *
# Cada caso entra pela mesma função que o relógio usa
CASO="""([tipo,meuL,sub,troca])=>{const E=__e,X=__x,G=X.G,m=E('meu()'),o=E('seu()'),s=meuL?m:o,a=meuL?o:m;clearTimeout(E('timer'));G.m=30;G.run=true;G.vr=G.av=null;G.pen=false;s.sub=sub;const P=X.P,nm=i=>i==null?'NINGUÉM':P(i).n+' '+P(i).o,n0=E('camp')(s).length,g0=s.xi[0],er=[];
 if(tipo==='lesao')window.__lesG=s===G.h?0:1;else{if(tipo==='penalti')G.pf=a===G.h?0:1;window.__s=s;E('expulsa(window.__s,0,window.__s.xi[0],1,'+(tipo==='penalti'?1:0)+')')}
 E('draw')();let av='',pen='',t=0,noPen=null,fez=0;
 while(G.m<62&&!G.fim&&t++<3000){if(G.av&&!av)av=G.av.tx+' | '+G.av.sb;
  if(G.vr)E('passoVar')();
  else if(G.pen){if(!pen){pen='sim';noPen=nm(a.mine?o.xi[0]:m.xi[0])}if(G.pen.f==='meu'){G.pen.b=E('camp')(m).find(i=>P(i).o!=='G');G.pen.f='corre'}E('passo')()}
  else if(G.av?.esc!=null)X.A.tira();
  else if(!G.run){if(troca&&!fez&&s.mine&&s.sub){const b=E('banco(meu())').find(i=>P(i).o==='G');if(b!=null){fez=1;G.pa1=0;G.pb=b;X.A.sub();clearTimeout(E('timer'))}}G.pa1=null;X.A.pause()}
  else{if(window.__lesG!=null){s.e[s.xi[0]]=100}E('tick')();if(s.xi[0]==null&&G.run)er.push('VAZIO '+G.m)}
  clearTimeout(E('timer'))}
 delete window.__lesG;const r=[tipo,s.mine?'meu':'outro',sub+' trocas',troca?'troca':'sem mexer',av,pen?'pênalti com '+noPen+' no gol':'',n0+'>'+E('camp')(s).length,'no gol: '+nm(s.xi[0]),[...G.ev].reverse().filter(x=>/^3[01]'/.test(x)).join(' / '),er.join()];
 // e a disputa por pênaltis, com quem ficou
 E('G.ko=true;G.pen=false;G.vr=null;G.av=null;G.i={...G.i,po:null};G.m=120;G.et=1;G.h.g=G.a.g=1');if(E('Y()')>=1978){E('semVencedor()');let k=0;while(!G.fim&&++k<200){clearTimeout(E('timer'));const c=X.cob();if(!c)break;if(c.f==='meu'){document.body.insertAdjacentHTML('beforeend','<input id=pk value='+E('camp')(m)[k%E('camp')(m).length]+'>');X.A.bate();document.getElementById('pk')?.remove()}else X.passo()}r.push('disputa '+(G.fim?'ok':'TRAVOU'))}return r}"""
# A lesão do goleiro entra pelo próprio sorteio: no minuto 31 ele é o sorteado
mun.H=mun.H.replace("{const k=ri(0,10),id=s.xi[k];if(id!=null&&!G.pen&&!s.mc?.[id]&&!(s.mine&&G.av)&&R()<","{const fL=window.__lesG===(s===G.h?0:1)&&!G.pen&&!G.av,k=fL?0:ri(0,10),id=s.xi[k];if(fL)delete window.__lesG;if(id!=null&&!G.pen&&!s.mc?.[id]&&!(s.mine&&G.av)&&(fL||R()<",1).replace("medT().l*divide(k,GLE)){","medT().l*divide(k,GLE))){",1)
if __name__=='__main__':
  with sync_playwright() as p:
    for y in(1966,1998,2018):
      for t in('lesao','vermelho','penalti'):
        for eu in(1,0):
          for sub,tr in(((0,0),) if y<1970 else ((2,1),(2,0),(0,0))):
            if not eu and tr:continue
            g=pagina(p);er=[];g.on('pageerror',lambda e:er.append(str(e)))
            g.evaluate(INI,[y,'Brazil']);g.evaluate("()=>{__x.A.sug();__x.A.fecha();document.querySelector('.popn')?.remove();while(__x.S.ph==='prep')__x.A.sem('col');__x.A.play();clearTimeout(__e('timer'));document.querySelector('.ris')?.remove()}")
            try:print(y,*g.evaluate(CASO,[t,eu,sub,tr]),er or '',sep=' | ')
            except Exception as e:print(y,t,eu,sub,tr,'ERRO',str(e)[:400])
            g.context.browser.close()
