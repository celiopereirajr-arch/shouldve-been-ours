// Recebe o nome de um jogador ou técnico que alguém adicionou na carreira e junta à lista de sugestões (Vercel Blob, privado).
// Não guarda quem mandou. Quem lê e limpa a lista é ferramentas/sugestoes.mjs, a cada montagem do site.
import {get,put} from '@vercel/blob';
import fs from 'node:fs';
import crypto from 'node:crypto';
const le=f=>JSON.parse(fs.readFileSync(new URL('../dados/'+f,import.meta.url),'utf8'));
const PAISES=le('paises.json'),ANOS=le('anos.json'),POS=new Set('GDMAzedvcolrpqsa');
const visto=new Map(); // travão simples, só na memória desta instância
const r=(c,o={})=>Response.json(o,{status:c,headers:{'cache-control':'no-store'}});
export const chave=(s,n,b)=>{const l=n.normalize('NFD').replace(/\p{M}/gu,'').toLowerCase().replace(/[^\p{L}\p{N}]+/gu,'-');return`sugestoes/${s.toLowerCase().replace(/[^a-z]+/g,'-')}/${l.replace(/[^a-z0-9-]/g,'')||'nome'}-${b}-${crypto.createHash('sha1').update(l).digest('hex').slice(0,6)}.json`};
export async function POST(q){
  const o=q.headers.get('origin'),h=q.headers.get('host');if(!o||new URL(o).host!==h)return r(403);
  const ip=q.headers.get('x-forwarded-for')||'',t=Date.now(),l=(visto.get(ip)||[]).filter(x=>t-x<36e5);if(l.length>=12)return r(429);visto.set(ip,[...l,t]);if(visto.size>5000)visto.clear();
  let d;try{const x=await q.text();if(x.length>400)return r(413);d=JSON.parse(x)}catch{return r(400)}
  const n=typeof d?.nome==='string'?d.nome.trim().replace(/\s+/g,' '):'',b=d?.nasc,s=d?.selecao,y=d?.copa;
  const tc=d?.tipo==='tecnico',NOME=/^[\p{L}\p{M}][\p{L}\p{M}' .’-]{1,27}$/u;
  if(!NOME.test(n)||!Object.hasOwn(PAISES,s)||!Object.hasOwn(ANOS,String(y))||!tc&&(!Number.isInteger(b)||y-b<16||y-b>41||!POS.has(d.pos)))return r(400);
  const k=tc?chave(s,n,'tecnico'):chave(s,n,b);let a=null;
  try{const g=await get(k,{access:'private',useCache:false});if(g?.statusCode===200)a=await new Response(g.stream).json()}catch(e){if(e?.name!=='BlobNotFoundError'){console.error(e.message);return r(503)}}
  const v={...(tc?{tipo:'tecnico',nome:a?.nome||n,selecao:s}:{nome:a?.nome||n,selecao:s,nasc:b,posicoes:[...new Set([...(a?.posicoes||[]),d.pos])]}),copas:[...new Set([...(a?.copas||[]),y])].sort(),votos:(a?.votos||0)+1};
  try{await put(k,JSON.stringify(v),{access:'private',addRandomSuffix:false,allowOverwrite:true,contentType:'application/json'})}catch(e){console.error(e.message);return r(503)}
  return r(200,{ok:1})}
