import cv2,numpy as np,sys
N=1560;R=N/2-6
def hexc(h):return np.array([int(h[i:i+2],16) for i in (5,3,1)],np.float32)
y,x=np.mgrid[:N,:N].astype(np.float32);X=(x-N/2)/R;Y=(N/2-y)/R;r2=X*X+Y*Y;ins=r2<1
Z=np.sqrt(np.clip(1-r2,1e-4,1))
def variante(v):
    ang,tilt,A,F,m,g=[(30,-6,.40,2.1,.17,.20),(48,4,.34,2.5,.16,.19),(20,-10,.50,1.9,.19,.17)][v-1]
    a=np.deg2rad(ang);u0=X*np.cos(a)+Y*np.sin(a);w0=-X*np.sin(a)+Y*np.cos(a)
    t=np.deg2rad(tilt);w1=w0*np.cos(t)-Z*np.sin(t);z1=w0*np.sin(t)+Z*np.cos(t)
    u=np.arctan2(u0,z1);w=np.arcsin(np.clip(w1,-1,1))
    d=w-A*np.sin(F*u)
    lab=np.where(d>=0,1,2).astype(np.uint8)
    f1=g*(1+.45*np.sin(F*u*.8));f2=g*(1-.45*np.sin(F*u*.8))
    top=d>=m+f1;bot=d<=-m-f2
    # o branco se divide em gomos curvos, nao em hexagonos
    s1=u+.30*np.sin(3.2*(w-.35))+.55*w;s2=u-.30*np.sin(3.2*(-w-.35))+.55*w
    lab[top&(s1>.20)]=10;lab[top&(s1<-.62)]=6
    lab[bot&(s2<-.20)]=11;lab[bot&(s2>.62)]=7
    lab[(np.abs(d)<m)]=3
    lab[(d>=m)&(d<m+f1)]=4;lab[(d<=-m)&(d>-m-f2)]=5
    lab[(lab==3)&(u+.8*d>.92)]=8;lab[(lab==3)&(u+.8*d<-.92)]=9
    b='#f6f4ee';return lab,{1:b,2:b,10:b,11:b,3:'#ea1c66',4:'#12adbf',5:'#ff9322',6:'#ffd02c',7:'#ffd02c',8:'#ffd02c',9:'#ffd02c'}
def render(v,p):
    lab,cor=variante(v)
    e=np.zeros((N,N),np.uint8);e[:,1:]|=lab[:,1:]!=lab[:,:-1];e[1:]|=lab[1:]!=lab[:-1]
    D=cv2.distanceTransform(1-e,cv2.DIST_L2,5)*(N/1560)
    rng=np.random.default_rng(7);n=lambda s:cv2.GaussianBlur(rng.normal(0,1,(N,N)).astype(np.float32),(0,0),s)*s*3.5
    hgt=26*(1-np.exp(-(D/26)**1.3))+n(1.6)*.16+n(5)*.25
    gx=cv2.Sobel(hgt,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(hgt,cv2.CV_32F,0,1,ksize=3)/8
    nx=X-gx*.62;ny=Y+gy*.62;nz=Z.copy();q=np.sqrt(nx*nx+ny*ny+nz*nz);nx/=q;ny/=q;nz/=q
    l=np.array([-.50,.62,.61]);l/=np.linalg.norm(l)
    dif=np.clip(nx*l[0]+ny*l[1]+nz*l[2],0,1)
    big=np.clip(X*l[0]+Y*l[1]+Z*l[2],0,1)
    sh=.70+.40*(.55*dif+.45*big)
    h=l+np.array([0,0,1]);h/=np.linalg.norm(h);sp=np.clip(nx*h[0]+ny*h[1]+nz*h[2],0,1)
    base=np.zeros((N,N,3),np.float32)
    for k,c in cor.items():base[lab==k]=hexc(c)
    base=cv2.GaussianBlur(base,(0,0),1.2)
    # desgaste: manchas suaves e riscos finos
    st=np.clip(n(38)*.5+n(12)*.25,-1.5,1.5);base*=(1+.035*st)[:,:,None]
    sc=np.zeros((N,N),np.float32)
    for i in range(110):
        a,b=rng.uniform(.12,.88,2)*N;t=rng.uniform(0,3.14);L=rng.uniform(15,90);cv2.line(sc,(int(a),int(b)),(int(a+L*np.cos(t)),int(b+L*np.sin(t))),float(rng.uniform(-.09,.08)),1,cv2.LINE_AA)
    sc=cv2.GaussianBlur(sc,(0,0),.8)
    im=base*(sh+sc)[:,:,None]
    cool=np.array([1.05,1.0,.97],np.float32);k=np.clip((.75-sh)*1.3,0,1)[:,:,None];im*=1+(cool-1)*k
    im+=(255-im)*(.30*sp**22+.16*sp**70)[:,:,None]
    ao=1-.42*np.exp(-(D/15)**1.2);im*=ao[:,:,None]
    ln=np.clip((D-4.2)/2,0,1)[:,:,None];im=im*ln+np.array([26,22,21])*(1-ln)
    # pontinhos ao lado das costuras
    rr=np.sqrt(r2);ed=np.clip((rr-.952)*R/2,0,1)[:,:,None];im=im*(1-ed)+np.array([26,22,21])*ed
    al=np.clip((1-rr)*R,0,1)*255
    o=cv2.resize(np.dstack([np.clip(im,0,255),al]).astype(np.uint8),(1040,1040),interpolation=cv2.INTER_AREA);cv2.imwrite(p,o)
for k in (1,2,3):render(k,f'logo/n3d{k}.png')
P=np.full((520,2080,3),255,np.float32)
for i,f in enumerate(['velha','n3d1','n3d2','n3d3']):
    q=cv2.resize(cv2.imread(f'logo/{f}.png',-1),(520,520),interpolation=cv2.INTER_AREA).astype(np.float32);A=q[:,:,3:]/255;P[:,i*520:i*520+520]=P[:,i*520:i*520+520]*(1-A)+q[:,:,:3]*A
cv2.imwrite('logo/bolas3d.png',P.astype(np.uint8))
