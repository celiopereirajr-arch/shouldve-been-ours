import base64,glob
from shapely.geometry import LineString,Polygon,box
from shapely.ops import unary_union
T=24
def st(*p):return LineString(p).buffer(T/2,cap_style=2,join_style=2,mitre_limit=1.6)
def L(ch,w=64):
    a=T/2;b=w-a;t=a;d=100-a;m=50;c=11
    top=lambda x:(x,0);bot=lambda x:(x,100)
    if ch=='S':g=st((b,33),(b,t+c),(b-c,t),(a+c,t),(a,t+c),(a,m-c),(a+c,m),(b-c,m),(b,m+c),(b,d-c),(b-c,d),(a+c,d),(a,d-c),(a,67))
    elif ch=='H':g=unary_union([st((a,0),(a,100)),st((b,0),(b,100)),st((a,m),(b,m))])
    elif ch=='U':g=st((a,0),(a,d-c),(a+c,d),(b-c,d),(b,d-c),(b,0))
    elif ch=='L':g=unary_union([st((a,0),(a,100)),st((0,d),(w-3,d))])
    elif ch=='E':g=unary_union([st((a,0),(a,100)),st((0,d),(w-3,d)),st((0,t),(w-3,t)),st((0,m),(w-9,m))])
    elif ch=='D':g=unary_union([st((a,0),(a,100)),st((0,t),(b-c,t),(b,t+c),(b,d-c),(b-c,d),(0,d))])
    elif ch=='B':g=unary_union([st((a,0),(a,100)),st((0,t),(b-c-2,t),(b-2,t+c),(b-2,m-9),(b-c,m),(0,m)),st((0,m),(b-c,m),(b,m+c),(b,d-c),(b-c,d),(0,d))])
    elif ch=='R':g=unary_union([st((a,0),(a,100)),st((0,t),(b-c,t),(b,t+c),(b,57-c),(b-c,57),(0,57)),st((w*.5,50),(w-a+1,104))]).intersection(box(0,0,w+6,100))
    elif ch=='N':g=unary_union([st((a,0),(a,100)),st((b,0),(b,100)),st((a,2),(b,98))]).intersection(box(0,0,w,100))
    elif ch=='V':g=unary_union([st((9,-10),(w/2,100)),st((w-9,-10),(w/2,100))]).intersection(box(-9,0,w+9,100))
    elif ch=="'":w=22;g=Polygon([(1,0),(22,0),(22,18),(10,36),(1,36),(6,20),(1,20)])
    return g
W={"'":22,'O':100,'V':70}
def path(g):
    ps=g.geoms if hasattr(g,'geoms') else [g];o=''
    for p in ps:
        if p.is_empty:continue
        for r in [p.exterior,*p.interiors]:o+='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in r.coords[:-1])+'Z'
    return o
from shapely.affinity import affine_transform
GAP=13
def linha(txt,x0,y0,H,larg=None):
    k=H/100;ws=[W.get(c,64) for c in txt];tot=sum(ws)+GAP*(len(txt)-1)
    x=0;r=[]
    for c,w in zip(txt,ws):r.append((c,x,w));x+=w+GAP
    return [(c,x0+x*k,y0,w*k,H,k) for c,x,w in r],tot*k
def b64w(f,n=300):
    import cv2
    q=cv2.resize(cv2.imread(f,-1),(n,n),interpolation=cv2.INTER_AREA);return 'data:image/webp;base64,'+base64.b64encode(cv2.imencode('.webp',q,[cv2.IMWRITE_WEBP_QUALITY,86])[1].tobytes()).decode()
def b64(f):return 'data:image/png;base64,'+base64.b64encode(open(f,'rb').read()).decode()
COR=dict(g=[('#f6f6f6','#dedede'),('#e2e2e2','#cfcfcf'),None,('#d2d2d2','#c4c2bd'),('#c8c5be','#c2b9aa'),('#c6bca9','#c2ab8a'),('#c4b08f','#c2a67c'),('#c4aa80','#c19a62'),('#c39e67','#bf9152'),
 ('#c4965a','#c98d49'),('#cc8f49','#d78e3d'),('#da903d','#e88f2d'),('#ea9130','#f98d1c'),None,('#fb8c1a','#ec1e66'),('#ec1e66','#1ab0c2'),('#12aec2','#ffcf2e')])
def logo(modo,velha,nova,b64=b64):
    esc=modo=='b';anel='#17181d' if esc else '#15161a'
    n=0;defs='';A='';B=''
    l1,w1=linha("SHOULD'VE",0,0,100);k=1000/w1;l1,_=linha("SHOULD'VE",0,0,100*k);h1=100*k
    _,w3=linha("OURS",0,0,100);h3=100*1000/w3;y2=h1+34;h2=h1*1.42
    _,w2=linha("BEEN",0,0,h2);y3=y2+h2+34
    l2,_=linha("BEEN",(1000-w2)/2,y2,h2);l3,_=linha("OURS",0,y3,h3)
    first=True
    for c,x,y,w,H,k in l1+l2+l3:
        if c=='O':
            r=H*.55;cx=x+w/2;cy=y+H/2
            B+=f'<image href="{b64(velha if first else nova)}" x="{cx-r:.1f}" y="{cy-r:.1f}" width="{2*r:.1f}" height="{2*r:.1f}"/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r-3:.1f}" fill="none" stroke="{anel}" stroke-width="{7 if esc else 8}"/>';first=False;n+=1;continue
        g=affine_transform(L(c,W.get(c,64)),[k,0,0,k,x,y]);o=g.buffer(8,join_style=2,mitre_limit=1.5)
        if modo=='g':
            c1,c2=COR['g'][n];defs+=f'<linearGradient id="q{n}" gradientUnits="userSpaceOnUse" x1="{x:.0f}" y1="{y+H*.3:.0f}" x2="{x+w:.0f}" y2="{y+H*.7:.0f}"><stop offset=".1" stop-color="{c1}"/><stop offset=".9" stop-color="{c2}"/></linearGradient>'
            i=g.buffer(-2,join_style=2);A+=f'<path fill="#15161a" d="{path(o)}"/><path fill="url(#q{n})" fill-rule="evenodd" d="{path(i)}"/>'
            hi=g.buffer(-7,join_style=2);A+=f'<path fill="none" stroke="#fff" stroke-opacity=".38" stroke-width="2.5" d="{path(hi)}"/>'
        elif esc:
            A+=f'<path fill="#fff" fill-rule="evenodd" d="{path(g.buffer(6,join_style=2,mitre_limit=1.5))}"/>'
        else:
            A+=f'<path fill="#15161a" fill-rule="evenodd" d="{path(o)}"/><path fill="none" stroke="#fff" stroke-width="{4 if y<y2 else 6}" d="{path(g.buffer(-3,join_style=2))}"/>'
        n+=1
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-26 -18 1052 {y3+h3+48:.0f}"><defs>{defs}</defs>{A}{B}</svg>'
def icone(bg):
    S="M330 0C300 150 180 190 235 285C285 365 215 420 190 520"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 640"><defs><clipPath id="ce"><path d="{S}L-20 520L-20 0Z"/></clipPath><clipPath id="cc"><circle cx="260" cy="260" r="252"/></clipPath></defs><rect width="640" height="640" rx="140" fill="{bg}"/><g transform="translate(60 60)"><g clip-path="url(#cc)"><image href="{b64('logo/n3d1.png')}" width="520" height="520"/><image href="{b64('logo/velha_pb.png')}" width="520" height="520" clip-path="url(#ce)"/><path d="{S}" fill="none" stroke="#15161a" stroke-width="13"/></g><circle cx="260" cy="260" r="250" fill="none" stroke="#15161a" stroke-width="20"/></g></svg>'''
if __name__=='__main__':
    d=logo('g','logo/velha_pb.png','logo/n3d1.png');p=logo('p','logo/velha.png','logo/n3d1.png');ic=icone('#ffcb1f')
    for f,x in (('degrade',d),('pretas',p),('icone',ic)):open(f'logo/{f}.svg','w').write(x)
    from playwright.sync_api import sync_playwright
    cel=lambda bg,s,w,sp='':f'<div style="background:{bg};padding:34px;display:flex;gap:26px;align-items:center;justify-content:center;{sp}">'+''.join(f'<div style="width:{k}px">{s}</div>' for k in w)+'</div>'
    d2=d.replace('id="q','id="dq').replace('url(#q','url(#dq')
    h='<style>svg{display:block;width:100%;height:auto}</style><body style="margin:0;display:grid;grid-template-columns:repeat(2,640px)">'+cel('#fff',d2,[560])+cel('#fff',p,[560])+cel('#f45ca4',d2,[330])+cel('#f45ca4',p,[330])+cel('#17181d',d2,[150,90])+cel('#ffcb1f',p,[150,90])+cel('#fff',ic,[180,96,48],'grid-column:1/3')+'</body>'
    with sync_playwright() as q:
        b=q.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0]);g=b.new_page(viewport={'width':1280,'height':800});g.set_content(h);g.wait_for_timeout(300);g.screenshot(path='logo/Logo comparacao.png',full_page=True)
        for f,x in (('Logo degrade',d),('Logo letras pretas',p),('Icone',ic)):
            g=b.new_page(viewport={'width':1600 if 'Logo' in f else 1024,'height':800});g.set_content('<style>body{margin:0;background:transparent}svg{display:block;width:100%;height:auto}</style>'+x);g.wait_for_timeout(300);g.screenshot(path=f'logo/{f}.png',full_page='Logo' not in f,omit_background=True) if 'Logo' not in f else g.locator('svg').screenshot(path=f'logo/{f}.png',omit_background=True)
