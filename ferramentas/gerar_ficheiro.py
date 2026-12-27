import base64
D='/home/claude/copa/g/';F='/home/claude/solo/f/node_modules/@fontsource/'
s=open(D+'index.html').read();d=open(D+'dados.js').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a));s=s.replace(a,b)
UR={'latin':'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD','latin-ext':'U+0100-0130,U+0132-0151,U+0154-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1E00-1E9F,U+1EF2-1EFF'}
css=''
for fam,k,ws in[('Hanken Grotesk','hanken-grotesk',(400,600)),('Passion One','passion-one',(700,))]:
    for w in ws:
        for u in UR:
            b=base64.b64encode(open(f'{F}{k}/files/{k}-{u}-{w}-normal.woff2','rb').read()).decode()
            css+=f'@font-face{{font-family:"{fam}";font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{b}) format("woff2");unicode-range:{UR[u]}}}\n'
i=s.index('<link rel="stylesheet"');j=s.index('\n',i);s=s[:i]+'<style>'+css+'</style>'+s[j:]
i=s.index('<meta name="claude:search"');j=s.index('\n',i);s=s[:i]+'<meta name="theme-color" content="#f3ead7">'+s[j:]
assert '</script' not in d
r('<script src="dados.js"></script>','<script>\n'+d+'\n</script>')
r('<button data-a="imp">Carregar código</button></div>','<button data-a="imp">Carregar código</button></div><div class="f" style="margin-top:8px"><button data-a="fsave">Guardar em ficheiro</button><button data-a="fopen">Abrir ficheiro</button></div>')
# abrir uma carreira guardada também a partir do ecrã inicial
r('style="margin-top:10px">Recuperar carreira</button>','style="margin-top:10px">Recuperar carreira</button><button class="q" data-a="fopen">Abrir carreira guardada em ficheiro</button>')
r("exp(){const c=$('cd')","""fsave(){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([pack()],{type:'application/json'}));a.download='carreira-shouldve-been-ours.json';document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),9e3);say('Carreira guardada nas transferências.')},
fopen(){const i=document.createElement('input');i.type='file';i.accept='.json,application/json,text/plain';i.onchange=async()=>{if(!i.files[0])return;try{const o=JSON.parse(await i.files[0].text());if(!(o.v===1||o.v===2)||!o.nat||!o.C)throw 0;entra(o)}catch(e){say('Esse ficheiro não é de uma carreira válida.')}};i.click()},
exp(){const c=$('cd')""")
r("document.addEventListener('click',e=>{dedo=0;wake();","""let guarda=true;try{localStorage.setItem(KEY+'t','1');guarda=localStorage.getItem(KEY+'t')==='1';localStorage.removeItem(KEY+'t')}catch(e){guarda=false}
if(!guarda)setTimeout(()=>say('Este navegador não guarda sozinho. Antes de sair: toca na engrenagem e em Guardar em ficheiro.'),900);
document.addEventListener('click',e=>{dedo=0;wake();""")
i=s.index('@supports not (color:light-dark');s=s[:i]+s[s.index('\n',i):]
# compatibilidade: cores claro/escuro, sintaxe e funções para navegadores mais antigos
import re,subprocess
def css(c):
    def reg(m):
        sel,b=m.group(1),m.group(2)
        if 'light-dark(' not in b:return m.group(0)
        P=r'light-dark\(([^(),]+),([^(),]+)\)';es=';'.join(re.sub(P,r'\2',d) for d in b.split(';') if 'light-dark(' in d)
        def q(c):return ','.join((a+f':where({c})') if a.startswith((':root','.e-')) else f':where({c}) '+a for a in (t.strip() for t in sel.split(',')))
        return f"{sel}{{{re.sub(P,chr(92)+'1',b)}}}@media (prefers-color-scheme:dark){{{q(':not([data-tema=claro])')}{{{es}}}}}{q('[data-tema=escuro]')}{{{es}}}"
    def ins(m):
        v=m.group(1).split();v={1:v*4,2:v*2,3:v+[v[1] if len(v)>1 else '']}[len(v)];return f'top:{v[0]};right:{v[1]};bottom:{v[2]};left:{v[3]}'
    c=re.sub(r'inset:([^;}]+)',ins,c)
    c=re.sub(r'([^{}]+)\{([^{}]*)\}',reg,c);assert 'light-dark' not in c
    return c
def esb(t,l):
    p=subprocess.run(['npx','esbuild','--loader='+l,'--target=chrome70,safari12,firefox68','--charset=utf8','--minify-whitespace','--supported:destructuring=true'],input=t,capture_output=True,text=True,cwd='/home/claude/solo/f')
    assert p.returncode==0 and 'WARNING' not in p.stderr,p.stderr[:1500]
    return p.stdout
i=s.index('<style>\n:root');j=s.index('</style>',i);s=s[:i]+'<style>'+esb(css(s[i+7:j]),'css')+s[j:]
i=s.rindex('<script>');j=s.index('</script>',i);js=esb(s[i+8:j],'js');assert '</script' not in js
PF="""[Array,String].forEach(function(T){if(!T.prototype.at)Object.defineProperty(T.prototype,'at',{value:function(i){i=Math.trunc(i)||0;return this[i<0?this.length+i:i]}})});
if(!Object.fromEntries)Object.fromEntries=function(l){var o={};for(var e of l)o[e[0]]=e[1];return o};
window.addEventListener('error',function(e){var a=document.getElementById('app');if(a&&!a.innerHTML)a.innerHTML='<p style="padding:24px;font:18px sans-serif">O jogo não arrancou neste navegador. Experimenta abri-lo no Chrome atualizado.<br><small>'+String(e.message).replace(/</g,'')+'</small></p>'});"""
s=s[:i]+'<script>'+PF+'</script>\n<script>'+js+s[j:]
s=s.replace('<div id="app"></div>','<noscript><div style="padding:28px 22px;font:18px/1.5 sans-serif;background:#ffcb1f;color:#17181d"><h1 style="margin:0 0 12px">Should\'ve Been Ours</h1><p>Estás a ver só a pré-visualização, e aqui o jogo não funciona.</p><p><b>Android:</b> guarda o ficheiro, abre a app Ficheiros, toca nele e escolhe abrir com o Chrome.</p><p><b>iPhone:</b> o iPhone não abre jogos em ficheiro. Pede o link a quem te enviou.</p></div></noscript><div id="app"></div>',1)
import base64 as _b
_i=lambda n:'data:image/png;base64,'+_b.b64encode(open('/home/claude/t/logo/'+n,'rb').read()).decode()
s=s.replace('</title>','</title><link rel="icon" href="'+_i('i64.png')+'"><link rel="apple-touch-icon" href="'+_i('i180.png')+'"><meta name="theme-color" content="#f3ead7">',1)
open('/home/claude/solo/ShouldveBeenOurs.html','w').write(s)
