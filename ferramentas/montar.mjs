// Monta o jogo a partir dos JSON de dados/. Roda sozinho no Vercel a cada envio: node ferramentas/montar.mjs
// Se algum dado estiver errado, para aqui com uma explicação, e o site fica na versão anterior.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const R=path.resolve(path.dirname(new URL(import.meta.url).pathname),'..')+'/',erros=[],avisos=[];
const mal=t=>erros.push(t);
const le=f=>{const t=fs.readFileSync(R+'dados/'+f,'utf8');try{return JSON.parse(t)}catch(e){const m=/line (\d+)/.exec(e.message),p=/position (\d+)/.exec(e.message),l=m?m[1]:p?t.slice(0,+p[1]).split('\n').length:null;console.error(`ERRO em dados/${f}${l?', perto da linha '+l:''}: falta ou sobra uma vírgula, aspa ou chaveta.\n${e.message}`);process.exit(1)}};
const L={ZAG:'z',LE:'e',LD:'d',VOL:'v',MC:'c',MO:'o',ME:'l',MD:'r',PE:'p',PD:'q',SA:'s',CA:'a',ALE:'E',ALD:'F'},LINHA={D:['ZAG','LE','LD'],M:['VOL','MC','MO','ME','MD','PE','PD'],A:['PE','PD','SA','CA'],G:[]};
const EX0=50000;

// ---------- países e anos
const paises=le('paises.json'),anos=le('anos.json'),CH={};
for(const k in paises){const p=paises[k];if(!p.nome||p.cores?.length!==2||p.cores.some(c=>!/^#([0-9a-f]{3}|[0-9a-f]{6})$/i.test(c)))mal(`paises.json: ${k} precisa de nome e de duas cores, como "#c8102e"`);if(p.historia)CH[k]=p.historia}
const ch=t=>CH[t]||t;

// ---------- jogadores
const J=new Map(),campos=new Set(['id','nome','nasc','linha','posicao','ala','tambem','auge','indisponivel','forca','de','ate','mesmo','irmao','notas','margem','boneco','pe']),PE={direito:'D',esquerdo:'E','os dois':'A'};
for(const f of fs.readdirSync(R+'dados/jogadores').filter(f=>f.endsWith('.json')).sort()){
  const d=le('jogadores/'+f);if(!paises[d.pais])mal(`jogadores/${f}: o país "${d.pais}" não está em paises.json`);
  for(const p of d.jogadores){const q=`jogadores/${f}: ${p.nome||'jogador sem nome'} (id ${p.id})`;
    if(!Number.isInteger(p.id))mal(q+' precisa de um id');else if(J.has(p.id))mal(q+` repete o id de ${J.get(p.id).nome}`);
    if(!p.nome||/[|"\\\n<>]/.test(p.nome))mal(q+' tem um nome inválido');
    if(!(p.linha in LINHA))mal(q+' tem linha errada: usa G, D, M ou A');else if(p.posicao!=null&&!LINHA[p.linha].includes(p.posicao))mal(q+`: posição ${p.posicao} não combina com a linha ${p.linha} (${LINHA[p.linha].join(', ')||'goleiro não leva posição'})`);
    if(p.nasc!=null&&!(p.nasc>1880&&p.nasc<2015))mal(q+' tem ano de nascimento estranho');
    for(const k of['auge','forca'])if(p[k]!=null&&!(p[k]>=50&&p[k]<=99))mal(q+`: ${k} tem de ficar entre 50 e 99`);
    for(const y in p.margem||{})if(!anos[y]||!(p.margem[y]>=1&&p.margem[y]<=25))mal(q+`: a margem de ${y} tem de ser de um ano de Copa e ficar entre 1 e 25`);
    for(const y in p.notas||{})if(!anos[y]||!(p.notas[y]>=50&&p.notas[y]<=99))mal(q+`: a nota de ${y} tem de ser de um ano de Copa e ficar entre 50 e 99`);
    if(p.id>=EX0&&p.forca==null)mal(q+' é convocável extra e precisa de forca');
    if(p.tambem!=null&&(!Array.isArray(p.tambem)||!p.posicao||p.tambem.some(s=>!L[s]||s===p.posicao||s[0]==='A')))mal(q+': "tambem" tem de ser uma lista de outras funções, como ["LD"]');
    if(p.pe!=null&&!PE[p.pe])mal(q+': pe tem de ser "direito", "esquerdo" ou "os dois". Se não se sabe, apague o campo');
    for(const k in p)if(!campos.has(k))mal(q+`: não conheço o campo "${k}"`);
    J.set(p.id,{...p,pais:d.pais})}}
const ids=[...J.keys()].sort((a,b)=>a-b),pl=ids.filter(i=>i<EX0),ex=ids.filter(i=>i>=EX0);
pl.forEach((i,k)=>{if(i!==k)mal(`Falta o id ${k}. Os números nunca se apagam nem se reaproveitam: as carreiras guardadas dependem deles.`)});
ex.forEach((i,k)=>{if(i!==EX0+k)mal(`Falta o id ${EX0+k}. Um jogador novo leva o número logo depois do último.`)});
if(erros.length>40)erros.length=40;
const marco=le('ids.json');if(pl.length!==marco.copas)mal(`Os jogadores de Copa são ${marco.copas} e apareceram ${pl.length}. Jogadores novos entram com id a partir de ${EX0+ex.length}.`);
if(ex.length<marco.extras)mal(`Desapareceram jogadores extra: eram ${marco.extras}, agora são ${ex.length}.`);
const letra=i=>{const p=J.get(i),s=p.posicao;if(!s)return'.';if(p.linha==='M'&&s==='PE')return'l';if(p.linha==='M'&&s==='PD')return'r';return L[s]};
const pares=(k,l=ids)=>l.filter(i=>J.get(i)[k]!=null&&J.get(i)[k]!==false);
const NANOS=[...new Set(pares('notas').flatMap(i=>Object.keys(J.get(i).notas).map(Number)))].sort((a,b)=>a-b);
const FORA={};for(const i of pares('indisponivel'))FORA[J.get(i).nome]=J.get(i).indisponivel;

// ---------- Copas
const COPAS=[];
for(const f of fs.readdirSync(R+'dados/copas').filter(f=>f.endsWith('.json')).sort()){
  const c=le('copas/'+f),T=c.selecoes.map(s=>s.nome),t=(n,o)=>{const i=T.indexOf(n);if(i<0)mal(`copas/${f}: a seleção "${n}" (${o}) não está nesta Copa`);return i};
  if(!anos[c.ano])mal(`anos.json: falta o ano ${c.ano}`);
  for(const s of c.selecoes){if(!paises[s.nome])mal(`copas/${f}: ${s.nome} não está em paises.json`);for(const[i,n,v]of s.convocados){const p=J.get(i);if(!p)mal(`copas/${f}: ${n} tem o id ${i}, que não existe`);else if(p.nome!==n)avisos.push(`copas/${f}: o id ${i} é ${p.nome}, e aqui está ${n}`);if(!(v>=50&&v<=99))mal(`copas/${f}: força de ${n} fora de 50 a 99`)}}
  const gols=(l,a,b,o)=>l.map(([m,q,i,n,k])=>{if(q!==a&&q!==b)mal(`copas/${f}: gol de ${n} numa seleção que não joga (${o})`);if(!J.has(i))mal(`copas/${f}: gol do id ${i}, que não existe`);return[m,q===a?0:1,i,k]});
  const jogos=c.jogos.map(g=>{const[a,b]=g.times,o=`${a} x ${b}`,r=[g.data,g.grupo??-1,[t(a,o),t(b,o)],g.placar,g.prorrogacao||0,g.penaltis||0,gols(g.gols,a,b,o),g.vem.map(q=>q[0]==='t'?['t',t(q[1],o)]:q),g.fase||''];
    if(g.repeticao)r.push(...g.repeticao.map((x,i)=>i===2&&Array.isArray(x)?gols(x,a,b,o):x));return r});
  COPAS.push([c.ano,c.sedes.map(s=>t(s,'sede')),t(c.campeao,'campeão'),c.selecoes.map(s=>[s.nome,s.convocados.map(([i,,v])=>i+'.'+v).join(','),s.chegou]),c.grupos.map(g=>[g.fase,g.nome,g.times.map(x=>t(x,g.nome)),g.passam]),jogos,c.desempates.map(d=>[t(d.times[0],'desempate'),t(d.times[1],'desempate'),...d.placar,d.prorrogacao||0,gols(d.gols,...d.times,'desempate')])]);
  // cartões reais de cada jogo: [amarelos, expulsões por segundo amarelo, expulsões diretas]
  if(c.jogos.some(g=>g.cartoes)){if(!c.jogos.every(g=>g.cartoes?.length===3&&g.cartoes.every(n=>n>=0)))mal(`copas/${f}: ou todos os jogos têm cartoes [amarelos, segundos amarelos, diretas], ou nenhum tem`);COPAS.at(-1)[7]=c.jogos.map(g=>g.cartoes)}
  // quem levou cartão em cada jogo: [id, 0 amarelo, 1 expulso, n expulso com n jogos de suspensão]
  if(c.jogos.some(g=>g.advertidos)){const q=COPAS.at(-1);q[7]??=0;q[8]=c.jogos.map((g,j)=>(g.advertidos||[]).map(([i,k,min])=>{if(k&&!(min>0&&min<=120))mal(`copas/${f}: a expulsão do id ${i} no jogo ${j+1} precisa do minuto (1 a 120)`);if(!c.selecoes.some(s=>g.times.includes(s.nome)&&s.convocados.some(v=>v[0]===i)))mal(`copas/${f}: o id ${i} levou cartão no jogo ${j+1} sem ser de nenhuma das seleções`);return k?[i,k,min]:[i,k]}))}
  // disciplina de cada seleção: [jogos, amarelos (null antes de 1970), expulsões]. As médias do arquivo têm que bater com os jogos
  {const D=c.disciplina,q=COPAS.at(-1),n=c.jogos.length,x=c.jogos.flatMap(g=>(g.advertidos||[]).filter(a=>a[1])).length;if(!D||T.some(k=>!D.times[k]))mal(`copas/${f}: falta a disciplina de alguma seleção`);if(Object.values(D.times).reduce((a,v)=>a+v[2],0)!==x||Math.abs(D.por_jogo.expulsoes-x/n)>.001)mal(`copas/${f}: as expulsões da disciplina não batem com as dos jogos (${x})`);q[7]??=0;q[8]??=0;q[9]??=0;q[10]=T.map(k=>D.times[k])}
  // lesões e suspensões históricas: jogo é a data em que aconteceu ("antes" = chegou assim à Copa), fora é quantos jogos falha (99 = o resto da Copa), conta é a história em português, sem o nome (opcional). por: "cartao" só junta a história a um cartão que já está em advertidos
  if(c.desfalques){const q=COPAS.at(-1);q[9]=c.desfalques.map(d=>{const s=c.selecoes.find(s=>s.nome===d.selecao),j=d.jogo==='antes'?-1:c.jogos.findIndex(g=>g.data===d.jogo&&g.times.includes(d.selecao));if(!s?.convocados.some(v=>v[0]===d.id&&v[1]===d.nome))mal(`copas/${f}: desfalque ${d.nome} não está nos convocados de ${d.selecao}`);if(j<0&&d.jogo!=='antes')mal(`copas/${f}: ${d.selecao} não jogou a ${d.jogo} (desfalque ${d.nome})`);if(!(d.fora>0||d.por==='cartao'&&d.conta)||!['suspensao','lesao','afastado','cartao'].includes(d.por))mal(`copas/${f}: o desfalque ${d.nome} precisa de fora (jogos) e por (lesao, suspensao ou afastado)`);return[j,d.id,d.fora,['suspensao','lesao','afastado','cartao'].indexOf(d.por),...(d.conta?[d.conta]:[])]})}}

// ---------- esquemas
const E=le('esquemas.json'),ESQ={},APT={},cod=(l,o)=>l.map(s=>{if(!L[s])mal(`esquemas.json: ${o} usa a função "${s}", que não existe`);return L[s]}).join('');
for(const k in E.esquemas){const e=E.esquemas[k],d=+(Object.keys(anos).find(y=>anos[y].abre?.includes(k))||0);if(!e.defesa){ESQ[k]=[d];continue}ESQ[k]=[d,cod(e.defesa,k),e.meio.map(l=>cod(l,k)),cod(e.ataque,k)];if(e.defesa.length+e.meio.flat().length+e.ataque.length!==10)mal(`esquemas.json: ${k} não tem 10 jogadores de linha`)}
for(const k in E.rendimento){APT[cod([k],'rendimento')]=Object.fromEntries(Object.entries(E.rendimento[k]).map(([a,v])=>{if(!(v>0&&v<=1))mal(`esquemas.json: ${a} jogando de ${k} tem de ficar entre 0 e 1`);return[cod([a],k),v]}))}
for(const y in anos){const a=anos[y];if(!ESQ[a.esquema])mal(`anos.json: o esquema de ${y} (${a.esquema}) não existe`);for(const k of a.abre||[])if(!ESQ[k])mal(`anos.json: ${y} abre um esquema que não existe (${k})`);for(const k of['sede','cor','visual','convocados','trocas','cansaco','penaltis','gols','nota'])if(a[k]==null)mal(`anos.json: falta "${k}" em ${y}`);if(!(a.avisos>0&&a.expulsoes>=0&&(+y<1970||a.diretas>=0)))mal(`anos.json: ${y} precisa de avisos e expulsoes por jogo e, de 1970 em diante, também de diretas`)}

// "epoca": esquemas que só os adversários usam, tal como na vida real
const ESQR={};for(const k in E.epoca||{}){const e=E.epoca[k];ESQR[k]=[0,cod(e.defesa,k),e.meio.map(l=>cod(l,k)),cod(e.ataque,k)]}

// ---------- escalações reais: dados/escalacoes/<ano>.json. Quem começou cada jogo, na ordem do esquema: goleiro, defesa, meio e ataque, sempre da esquerda para a direita
for(const c of COPAS){const f=`escalacoes/${c[0]}.json`,d=le(f),q=c[11]={},nt=c[3].map(t=>t[0]),sq=c[3].map(t=>t[1].split(',').map(x=>+x.split('.')[0]));
  for(const g of d.jogos){const e=g.jogo?'jogo':g.desempate?'desempate':'repeticao',o=`${f}: ${e} ${g[e]}`,k=(e==='jogo'?'':e[0])+(g[e]-1),r=e==='desempate'?c[6][g[e]-1]:c[5][g[e]-1]?.[2];
    if(!r){mal(o+' não existe nesta Copa');continue}
    q[k]=g.onzes.map((l,i)=>{const t=nt.indexOf(g.times[i]);if(t<0||t!==r[i]){mal(`${o}: ${g.times[i]} não joga aqui, ou os times estão trocados`);return''}
      if(l.length!==11||new Set(l.map(x=>x[0])).size!==11)mal(`${o}: ${g.times[i]} precisa de 11 jogadores diferentes`);
      const s=g.esquemas[i];if(!ESQ[s]&&!ESQR[s]&&!(/^\d-\d-\d$/.test(s)&&s.split('-').reduce((a,b)=>a+ +b,0)===10))mal(`${o}: não conheço o esquema ${s}`);
      const z=l.map(([j,n])=>{const p=sq[t].indexOf(j);if(p<0)mal(`${o}: ${n} (${j}) não está nos convocados de ${g.times[i]}`);else if(J.get(j).nome!==n)avisos.push(`${o}: o id ${j} é ${J.get(j).nome}, e aqui está ${n}`);return p.toString(36)}).join('');
      return s+'|'+z+(g.liberos?.[i]?'|'+l.findIndex(x=>x[0]===g.liberos[i]):'')})}
  c[5].forEach((_,k)=>{if(!q[k])mal(`${f}: falta o jogo ${k+1}`)})}

// ---------- línguas: dados/idiomas/<língua>.json liga cada frase em português à tradução
const frases=le('idiomas/pt.json'),IDIOMAS={pt:frases},marcas=s=>(s.match(/\{n?\d\}/g)||[]).sort().join();
for(const f of fs.readdirSync(R+'dados/idiomas').filter(f=>f.endsWith('.json')&&f!=='pt.json')){const t=le('idiomas/'+f);
  for(const k in t)if(!frases.includes(k))avisos.push(`idiomas/${f}: a frase "${k.slice(0,60)}" já não existe no jogo`);
  IDIOMAS[f.slice(0,-5)]=frases.map(k=>{if(!t[k]){avisos.push(`idiomas/${f}: falta traduzir "${k.slice(0,60)}"`);return''}if(t[k].split('¦').some(x=>marcas(k)!==marcas(x)))mal(`idiomas/${f}: "${k.slice(0,60)}" tem de manter as mesmas marcas {1}, {n1}…`);return t[k]})}

avisos.slice(0,20).forEach(a=>console.warn('aviso:',a));
if(erros.length){console.error(`\n${erros.length} erro(s). O site não foi alterado.\n- `+erros.join('\n- '));process.exit(1)}

// ---------- tendências: dados/tendencias.json. De -2 a 2 em cada uma; quem não aparece é neutro. Cada jogador vira um número só, em base 5
const TEND={};for(const p of le('tendencias.json').jogadores){const q=`tendencias.json: ${p.nome} (${p.id})`;if(!J.has(p.id))mal(q+' não existe');else if(J.get(p.id).nome!==p.nome)avisos.push(`${q}: o id é de ${J.get(p.id).nome}`);if(TEND[p.id]!=null)mal(q+' aparece duas vezes');
  for(const k in p)if(!['id','nome','cartoes','gols','lesoes','penaltis'].includes(k))mal(`${q}: não conheço o campo "${k}"`);TEND[p.id]=['cartoes','gols','lesoes','penaltis'].reduce((a,k,n)=>{const v=p[k]??0;if(!(Number.isInteger(v)&&v>=-2&&v<=2))mal(`${q}: ${k} tem de ser um número inteiro de -2 a 2`);return a+(v+2)*5**n},0)}
if(erros.length){console.error(`\n${erros.length} erro(s). O site não foi alterado.\n- `+erros.slice(0,40).join('\n- '));process.exit(1)}

// ---------- técnicos: dados/treinadores/. opcoes.json (quem pode ser escolhido em cada Copa), reais.json (quem dirigiu de verdade), fim.json (último ano no banco) e textos-<língua>.json (as traduções; a língua que ainda não tem usa o inglês)
const TL=fs.readdirSync(R+'dados/treinadores').map(f=>/^textos-(\w\w(?:-\w\w)?)\.json$/.exec(f)?.[1]).filter(Boolean),TEC={t:[],x:Object.fromEntries(TL.map(g=>[g,[]])),l:{},r:le('treinadores/reais.json'),f:le('treinadores/fim.json')};
{const O=le('treinadores/opcoes.json'),E=Object.fromEntries(TL.map(g=>[g,le(`treinadores/textos-${g}.json`)])),k=new Map();if(!E.en)mal('treinadores: falta textos-en.json');for(const c of COPAS){const y=c[0],o=TEC.l[y]={};for(const[s]of c[3]){const l=O[y]?.[s];if(!l||l.length<3){mal(`treinadores/opcoes.json: ${s} em ${y} precisa de pelo menos 3 técnicos`);continue}if(!TEC.r[y]?.[s]?.length)mal(`treinadores/reais.json: falta o técnico de ${s} em ${y}`);
  o[s]=l.map(q=>{if(!q.nome||!q.texto||/[<>]/.test(q.nome+q.texto))mal(`treinadores/opcoes.json: ${s} em ${y}, ${q.nome}: falta o nome ou o texto`);if(!(TEC.f[q.nome]>=y))mal(`treinadores/fim.json: ${q.nome} aparece em ${y}, depois do último ano dele`);if(!k.has(q.texto)){k.set(q.texto,TEC.t.length);TEC.t.push(q.texto);for(const g of TL){if(!E[g][q.texto])avisos.push(`treinadores/textos-${g}.json: falta traduzir "${q.texto}"`);TEC.x[g].push(E[g][q.texto]||'')}}return[q.nome,q.periodo||'',k.get(q.texto)]})}}}

// ---------- dados.js compacto, o que o jogo lê
const j=JSON.stringify,cj=(n,v)=>`const ${n}=${j(v)};\n`;
const dados=cj('PJ',pl.map(i=>{const p=J.get(i);return`${p.nome}|${p.nasc||0}|${p.linha}`}).join('\n'))+cj('COPAS',COPAS)
  +cj('EXTRA',ex.map(i=>{const p=J.get(i);return[p.pais,p.nome,p.nasc||0,p.linha,p.forca,p.de||0,p.ate||0,p.mesmo??-1]}))
  +cj('ESTR',Object.fromEntries(pares('auge',pl).map(i=>[i,J.get(i).auge])))+cj('TB',Object.fromEntries(pares('tambem').map(i=>{const p=J.get(i);return[i,p.tambem.map(s=>L[s]).join('')]})))+cj('SBP',pl.map(letra).join(''))+cj('SBX',ex.map(letra).join(''))+cj('PEP',pl.map(i=>PE[J.get(i).pe]||'.').join(''))+cj('PEX',ex.map(i=>PE[J.get(i).pe]||'.').join(''))
  +cj('TEND',TEND)+cj('ALAS',pares('ala'))+cj('PONT',ids.filter(i=>{const p=J.get(i);return p.linha==='M'&&(p.posicao==='PE'||p.posicao==='PD')}))
  +cj('NOT',{...Object.fromEntries(['papel','fone'].map(n=>[n,'data:image/webp;base64,'+fs.readFileSync(R+`arte/noticia/${n}.webp`).toString('base64')])),letra:'data:font/woff2;base64,'+fs.readFileSync(R+'arte/noticia/gazeta.woff2').toString('base64')})
  +cj('PENS',Object.fromEntries(['gol','parado','alto','raso','salto','agarra','caido','bola'].map(n=>[n,'data:image/webp;base64,'+fs.readFileSync(R+`arte/penaltis/${n}.webp`).toString('base64')])))
  +cj('PENSB',Object.fromEntries(['parado','alto','raso','salto','agarra','caido'].map(n=>[n,'data:image/webp;base64,'+fs.readFileSync(R+`arte/penaltisb/${n}.webp`).toString('base64')])))
  +cj('PENS70B',Object.fromEntries(['parado','alto','raso','salto','agarra','caido'].map(n=>[n,'data:image/webp;base64,'+fs.readFileSync(R+`arte/penaltis70b/${n}.webp`).toString('base64')])))
  +cj('PENS98B',Object.fromEntries(['parado','alto','raso','salto','agarra','agarra10','caido'].map(n=>[n,'data:image/webp;base64,'+fs.readFileSync(R+`arte/penaltis98b/${n}.webp`).toString('base64')])))
  +cj('PENS98C',Object.fromEntries(['parado','alto','raso','salto','agarra','agarra10','caido'].map(n=>[n,'data:image/webp;base64,'+fs.readFileSync(R+`arte/penaltis98c/${n}.webp`).toString('base64')])))
  +cj('ARB',Object.fromEntries([...['ouve','corre','monitor','sinal','aponta'].flatMap(n=>[0,1,2,3].map(k=>n+k))].map(n=>[n,'data:image/webp;base64,'+fs.readFileSync(R+`arte/arbitros/${n}.webp`).toString('base64')])))
  +cj('BANDS',Object.fromEntries(['a0','b0','c0','c1','c2','c3','d0','d1','d2','d3'].map(n=>[n,'data:image/webp;base64,'+fs.readFileSync(R+`arte/bandeirinhas/${n}.webp`).toString('base64')])))
  +cj('VERM',Object.fromEntries(fs.readdirSync(R+'arte/vermelho').filter(f=>f.endsWith('.webp')).sort().map(f=>[f.slice(0,-5),'data:image/webp;base64,'+fs.readFileSync(R+'arte/vermelho/'+f).toString('base64')])))
  +cj('VERMT',JSON.parse(fs.readFileSync(R+'arte/vermelho/medidas.json','utf8')))
  +cj('BON',Object.fromEntries(pares('boneco').map(i=>[i,J.get(i).boneco])))
  +cj('PENS98',Object.fromEntries(['gol','gol10','bola10','agarra10','parado','alto','raso','salto','agarra','caido','bola'].map(n=>[n,'data:image/webp;base64,'+fs.readFileSync(R+`arte/penaltis98/${n}.webp`).toString('base64')])))
  +cj('PENS70',Object.fromEntries(['gol','parado','alto','raso','salto','agarra','caido','bola'].map(n=>[n,'data:image/webp;base64,'+fs.readFileSync(R+`arte/penaltis70/${n}.webp`).toString('base64')])))
  +cj('IRMAO',Object.fromEntries(pares('irmao').map(i=>[i,J.get(i).irmao])))+cj('NANOS',NANOS)+cj('NOTAS',Object.fromEntries(pares('notas').map(i=>[i,NANOS.map(y=>String(J.get(i).notas[y]||0).padStart(2,'0')).join('')])))+cj('MARG',Object.fromEntries(pares('margem').map(i=>[i,NANOS.map(y=>String(J.get(i).margem[y]||0).padStart(2,'0')).join('').replace(/(00)+$/,'')])))+cj('FORA',FORA)+cj('CH',CH)+cj('PAISES',Object.fromEntries(Object.entries(paises).map(([k,p])=>[k,[p.nome,...p.cores]])))+cj('ANOS',anos)+cj('TEC',TEC)+cj('ESQ',ESQ)+cj('ESQR',ESQR)+cj('APT',APT)+cj('IDIOMAS',IDIOMAS)+cj('BDL',Object.fromEntries(['pt',...Object.keys(IDIOMAS).filter(k=>k!=='pt')].map(k=>[k,'data:image/webp;base64,'+fs.readFileSync(R+`arte/linguas/${k}.webp`).toString('base64')])))+cj('JN',le('jornais.json'));
if(dados.includes('</script'))throw new Error('texto proibido nos dados');
if(process.argv[2]){fs.writeFileSync(process.argv[2],dados);console.log('dados escritos em',process.argv[2]);process.exit(0)}

// ---------- pasta publico/
const O=R+'publico/',sha=t=>crypto.createHash('sha1').update(t).digest('hex').slice(0,8);
const ver=f=>/VERSAO=['"]([^'"]+)/.exec(fs.readFileSync(R+'fonte/'+f,'utf8'))?.[1];if(ver('index.html')!==ver('modelo.html')){console.error(`fonte/modelo.html está na versão ${ver('modelo.html')} e fonte/index.html na ${ver('index.html')}. Gera o modelo de novo.`);process.exit(1)}
fs.rmSync(O,{recursive:true,force:true});fs.cpSync(R+'fonte/estatico',O,{recursive:true});
const nome=`dados.${sha(dados)}.js`,html=fs.readFileSync(R+'fonte/modelo.html','utf8').replaceAll('%DADOS%',nome);
if(!html.includes(nome))throw new Error('fonte/modelo.html não tem %DADOS%');
fs.writeFileSync(O+nome,dados);fs.writeFileSync(O+'versao.json',j({v:ver('index.html')}));fs.writeFileSync(O+'index.html',html);
fs.writeFileSync(O+'sw.js',fs.readFileSync(R+'fonte/estatico/sw.js','utf8').replaceAll('%DADOS%',nome).replaceAll('%V%',sha(html)));
console.log(`Pronto: ${pl.length} jogadores de Copa, ${ex.length} extras, ${COPAS.length} Copas, ${Object.keys(ESQ).length} esquemas. ${nome}`);
