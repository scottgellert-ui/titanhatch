import numpy as np,cv2
W,H=1500,1050;r=np.random.default_rng(7)
def noise(w,h,f,o=5,p=.5):
    s=np.zeros((h,w),np.float32);a=1;t=0
    for i in range(o):
        g=r.random((max(2,int(h/f))+3,max(2,int(w/f))+3)).astype(np.float32);s+=a*cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC);t+=a;a*=p;f=max(1,f/2)
    return s/t
# broken outline: straight snaps between points round an oval
n=46;P=[]
for i in range(n):
    a=i/n*2*np.pi;k=1+r.uniform(-.055,.05)+(.05 if i%5==0 else 0)
    P.append([W/2+np.cos(a)*W*.468*k*(1-.03*np.sin(3*a)),H/2+np.sin(a)*H*.455*k])
P=np.array(P)
Q=[]
for i in range(n):
    A,B=P[i],P[(i+1)%n]
    for t in np.linspace(0,1,7)[:-1]:Q.append(A+(B-A)*t+r.normal(0,2.2,2))
Q=np.array(Q,np.int32)
m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[Q],255,cv2.LINE_AA)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);u=(xx-W/2)/(W/2);v=(yy-H/2)/(H/2);R=np.sqrt(u*u+v*v)
n1=noise(W,H,260);n2=noise(W,H,46);n3=noise(W,H,7,3);n4=r.random((H,W)).astype(np.float32)
col=np.stack([np.full((H,W),c,np.float32) for c in(228,211,180)],-1)/255
lit=1.03-.26*R**2+.13*(-u*.55-v*.8);lit*=.86+.28*n1+.12*(n2-.5)+.09*(n3-.5)+.03*(n4-.5)
col*=lit[...,None]
st=np.clip((n1-.52)*4,0,1)*np.clip((n2-.42)*4,0,1);col=col*(1-st[...,None]*.42)+np.array([.62,.42,.26])*st[...,None]*.42*lit[...,None]
# pores
for _ in range(2600):
    x,y=r.integers(0,W),r.integers(0,H);q=r.random();cv2.circle(col,(int(x),int(y)),1 if q<.85 else 2,tuple(float(c) for c in col[y,x]*(.72 if q<.93 else 1.14)),-1,cv2.LINE_AA)
# hairline cracks from the edge
def crack(p,a,l,w):
    if w<.4 or l<20:return
    for i in range(int(l/14)):
        a+=r.normal(0,.33);q=p+np.array([np.cos(a),np.sin(a)])*14
        cv2.line(col,tuple((p+1.4).astype(int).tolist()),tuple((q+1.4).astype(int).tolist()),(1,.95,.85),max(1,int(w)),cv2.LINE_AA)
        cv2.line(col,tuple(p.astype(int).tolist()),tuple(q.astype(int).tolist()),(.22,.13,.08),max(1,int(round(w))),cv2.LINE_AA);p=q
        if r.random()<.09:crack(p,a+r.choice([-1,1])*r.uniform(.5,1.1),l*.45,w*.7)
for i in[3,9,16,22,28,34,41]:
    p=P[i];crack(p.copy(),np.arctan2(H/2-p[1],W/2-p[0])+r.normal(0,.35),r.uniform(130,300),2.4)
# thickness of the broken edge: chalky, bright on the far side
d=cv2.distanceTransform((m>127).astype(np.uint8),cv2.DIST_L2,5);nx=cv2.Sobel(cv2.GaussianBlur(d,(0,0),6),cv2.CV_32F,1,0,ksize=5);ny=cv2.Sobel(cv2.GaussianBlur(d,(0,0),6),cv2.CV_32F,0,1,ksize=5);l=np.sqrt(nx*nx+ny*ny)+1e-4;f=(nx*.5+ny*.85)/l
th=13+7*n2+5*np.clip(-f,0,1)*1.6
e=np.clip((th-d)/2.5,0,1);ec=np.array([.93,.90,.84])*(.80+.24*f+.35*(n3-.5))[...,None];col=col*(1-e[...,None])+ec*e[...,None]
sh=np.exp(-np.clip(d-th,0,None)/16)*.36*np.clip(.55+f*.6,0,1);col*=(1-sh*(1-e))[...,None]
out=np.dstack([np.clip(col[...,::-1],0,1)*255,m.astype(np.float32)]).astype(np.uint8)
cv2.imwrite('/home/claude/th/n_shell.webp',out,[cv2.IMWRITE_WEBP_QUALITY,86])
