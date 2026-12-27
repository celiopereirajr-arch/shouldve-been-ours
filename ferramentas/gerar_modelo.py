# pasta pronta para o Vercel, a partir do ficheiro solto
# gera fonte/modelo.html e fonte/estatico/ do repositório; quem monta o site é ferramentas/montar.mjs
import re,hashlib,os,shutil,json,sys
URL=sys.argv[1] if len(sys.argv)>1 else 'https://shouldvebeenours.vercel.app'
O='/home/claude/site/shouldvebeenours/';shutil.rmtree(O,ignore_errors=True);os.makedirs(O)
s=open('/home/claude/solo/ShouldveBeenOurs.html').read()
i=s.index('<script>\nconst PJ=');j=s.index('</script>',i);d=s[i+9:j];n='dados.'+hashlib.sha1(d.encode()).hexdigest()[:8]+'.js';open(O+n,'w').write(d)
s=s[:i]+f'<script src="/{n}"></script>'+s[j+9:]
s=re.sub(r'<link rel="icon" href="data[^>]*>|<link rel="apple-touch-icon" href="data[^>]*>','',s)
s,k=re.subn(r'<meta name="theme-color"[^>]*>','',s);assert k==2
D='Um jogo de futebol que percorre todas as Copas do Mundo, de 1930 a 2026. Convoca, treina e muda a história. Do jeito que devia ter sido.'
H=f'''<meta name="description" content="{D}"><link rel="canonical" href="{URL}/"><meta property="og:type" content="website"><meta property="og:title" content="Should've Been Ours"><meta property="og:description" content="Todas as Copas, de 1930 a 2026. Do jeito que devia ter sido."><meta property="og:url" content="{URL}/"><meta property="og:image" content="{URL}/partilha.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="pt_PT"><meta name="twitter:card" content="summary_large_image"><link rel="icon" type="image/png" href="/icone-64.png"><link rel="apple-touch-icon" href="/icone-180.png"><link rel="manifest" href="/manifest.webmanifest"><meta name="apple-mobile-web-app-title" content="Been Ours"><meta name="mobile-web-app-capable" content="yes"><meta name="theme-color" content="#f3ead7">'''
s=s.replace('</title>','</title>'+H,1)
i=s.index('<noscript>');j=s.index('</noscript>',i);s=s[:i]+'<noscript><p style="padding:28px 22px;font:18px/1.5 sans-serif">O jogo precisa de JavaScript ligado no navegador.</p>'+s[j:]
i=s.rindex('</script>');s=s[:i]+"\nif('serviceWorker'in navigator)addEventListener('load',function(){navigator.serviceWorker.register('/sw.js').catch(function(){})});try{navigator.storage&&navigator.storage.persist&&navigator.storage.persist()}catch(e){}"+s[i:]
if not re.match(r'\s*<!doctype',s,re.I):s='<!DOCTYPE html>\n'+s
if 'lang=' not in s[:400]:print('AVISO sem lang',s[:200])
if 'charset' not in s[:1500]:print('AVISO sem charset')
if 'name="viewport"' not in s:print('AVISO sem viewport')
open(O+'index.html','w').write(s)
v=hashlib.sha1(s.encode()).hexdigest()[:8]
open(O+'manifest.webmanifest','w').write(json.dumps({'name':"Should've Been Ours",'short_name':'Been Ours','description':D,'lang':'pt','id':'/','start_url':'/','scope':'/','display':'standalone','background_color':'#f3ead7','theme_color':'#f3ead7','icons':[{'src':'/icone-192.png','sizes':'192x192','type':'image/png'},{'src':'/icone-512.png','sizes':'512x512','type':'image/png'},{'src':'/icone-512-cheio.png','sizes':'512x512','type':'image/png','purpose':'maskable'}]},ensure_ascii=False,indent=1))
open(O+'sw.js','w').write('''// jogo sem internet: a pagina vem sempre da rede quando ha rede; os dados ficam guardados
const V="sbo-%s",F=["/","/%s","/icone-64.png","/icone-180.png","/manifest.webmanifest"];
self.addEventListener("install",e=>e.waitUntil(caches.open(V).then(c=>c.addAll(F)).then(()=>self.skipWaiting())));
self.addEventListener("activate",e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith("sbo-")&&n!==V).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
self.addEventListener("fetch",e=>{const r=e.request,u=new URL(r.url);if(r.method!=="GET"||u.origin!==location.origin)return;
 if(r.mode==="navigate")return e.respondWith(fetch(r).then(x=>{if(x.ok&&u.pathname==="/"){const c=x.clone();e.waitUntil(caches.open(V).then(k=>k.put("/",c)))}return x}).catch(()=>caches.match("/")));
 e.respondWith(caches.match(r).then(m=>m||fetch(r)))});
'''%(v,n))
from PIL import Image
L='/home/claude/logo/';a=Image.open(L+'Icone final.png').convert('RGBA');q=Image.open(L+'Icone final quadrado.png').convert('RGB')
a.resize((64,64),Image.LANCZOS).save(O+'icone-64.png');q.resize((180,180),Image.LANCZOS).save(O+'icone-180.png')
for z in(192,512):a.resize((z,z),Image.LANCZOS).save(O+f'icone-{z}.png')
m=Image.new('RGB',(512,512),(23,24,29));m.paste(q.resize((440,440),Image.LANCZOS),(36,36));m.save(O+'icone-512-cheio.png')
from playwright.sync_api import sync_playwright
import glob
g_=re.search(r'<svg aria-hidden="true" xmlns.*?</svg>',s,re.S).group(0)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0]);g=b.new_page(viewport={'width':1200,'height':630})
    g.set_content(f'<style>@font-face{{font-family:HG;font-weight:600;src:url(data:font/woff2;base64,'+__import__("base64").b64encode(open("/home/claude/solo/f/node_modules/@fontsource/hanken-grotesk/files/hanken-grotesk-latin-600-normal.woff2","rb").read()).decode()+f')}}body{{margin:0;background:#f3ead7;height:630px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;font:600 31px HG,sans-serif;color:#17181d;text-align:center}}svg{{width:640px;height:auto}}.lt{{fill:#17181d}}.ln{{stroke:#f3ead7}}</style>{g_}<div>Todas as Copas, de 1930 a 2026. Do jeito que devia ter sido.</div>')
    g.wait_for_timeout(500);g.screenshot(path=O+'partilha.jpg',type='jpeg',quality=88)
shutil.make_archive('/home/claude/site/shouldvebeenours','zip',O)
print(sorted((f,os.path.getsize(O+f)//1024) for f in os.listdir(O)))

RP='/home/claude/shouldve-been-ours/';E=RP+'fonte/estatico/';shutil.rmtree(E,ignore_errors=True);os.makedirs(E)
for f in os.listdir(O):
    if f.endswith(('.png','.jpg','.webmanifest')):shutil.copy(O+f,E)
w=open(O+'sw.js').read().replace(v,'%V%').replace(n,'%DADOS%');assert w.count('%V%')==1 and w.count('%DADOS%')==1;open(E+'sw.js','w').write(w)
assert s.count(n)==1;open(RP+'fonte/modelo.html','w').write(s.replace(n,'%DADOS%'))
import subprocess;print(subprocess.run(['node',RP+'ferramentas/montar.mjs'],capture_output=True,text=True))
shutil.rmtree(O);shutil.copytree(RP+'publico',O)
