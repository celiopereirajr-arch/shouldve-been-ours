// A cada montagem no Vercel: apaga as sugestões já decididas (dados/sugestoes.json) e escreve as que faltam decidir no log da montagem.
// Nunca impede o site de sair.
import fs from 'node:fs';
const R=new URL('../dados/',import.meta.url),le=f=>JSON.parse(fs.readFileSync(new URL(f,R),'utf8'));
try{const{list,get,del}=await import('@vercel/blob'),ja=new Map(le('sugestoes.json').decididas.map(d=>[d.chave,d.decisao])),b=[];let c;
  do{const l=await list({prefix:'sugestoes/',cursor:c,limit:1000});b.push(...l.blobs);c=l.hasMore?l.cursor:null}while(c&&b.length<5000);
  const fora=b.filter(x=>ja.has(x.pathname));if(fora.length)await del(fora.map(x=>x.url));
  const f=b.filter(x=>!ja.has(x.pathname)),nomes=new Map();for(const q of fs.readdirSync(new URL('jogadores/',R))){const d=le('jogadores/'+q);for(const p of d.jogadores)nomes.set(d.pais+'/'+p.nome.normalize('NFD').replace(/\p{M}/gu,'').toLowerCase(),p.id)}
  console.log(`SUGESTOES por decidir: ${f.length}; apagadas agora: ${fora.length}`);
  for(const x of f.slice(0,200)){const g=await get(x.pathname,{access:'private',useCache:false}),d=await new Response(g.stream).json(),id=d.tipo==='tecnico'?null:nomes.get(d.selecao+'/'+d.nome.normalize('NFD').replace(/\p{M}/gu,'').toLowerCase());console.log('SUGESTAO '+JSON.stringify({...d,chave:x.pathname,...(id!=null?{ja_existe:id}:{})}))}
}catch(e){console.log('SUGESTOES não lidas: '+e.message)}
