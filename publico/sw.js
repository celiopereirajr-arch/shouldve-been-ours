// jogo sem internet: a pagina vem sempre da rede quando ha rede; os dados ficam guardados
const V="sbo-ef257dae",F=["/","/dados.9d92793a.js","/icone-64.png","/icone-180.png","/manifest.webmanifest"];
self.addEventListener("install",e=>e.waitUntil(caches.open(V).then(c=>c.addAll(F)).then(()=>self.skipWaiting())));
self.addEventListener("activate",e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith("sbo-")&&n!==V).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
self.addEventListener("fetch",e=>{const r=e.request,u=new URL(r.url);if(r.method!=="GET"||u.origin!==location.origin)return;
 if(r.mode==="navigate")return e.respondWith(fetch(r).then(x=>{if(x.ok&&u.pathname==="/"){const c=x.clone();e.waitUntil(caches.open(V).then(k=>k.put("/",c)))}return x}).catch(()=>caches.match("/")));
 e.respondWith(caches.match(r).then(m=>m||fetch(r)))});
