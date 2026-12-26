import numpy as np,subprocess,sys,cv2
R=int(sys.argv[1]);z=np.load('low.npz');p,n,uv,f=z['p'],z['n'],z['uv'],z['f'].astype(np.int64)
uv=uv.copy();uv/=max(uv.max(),1)
# tangents per vertex
a,b,c=p[f[:,0]],p[f[:,1]],p[f[:,2]];ua,ub,uc=uv[f[:,0]],uv[f[:,1]],uv[f[:,2]]
e1,e2=b-a,c-a;d1,d2=ub-ua,uc-ua;r=d1[:,0]*d2[:,1]-d2[:,0]*d1[:,1];r=np.where(abs(r)<1e-12,1e-12,r)
T=(e1*d2[:,1:2]-e2*d1[:,1:2])/r[:,None];B=(e2*d1[:,:1]-e1*d2[:,:1])/r[:,None]
area=np.linalg.norm(np.cross(e1,e2),axis=1)[:,None];nz=lambda x:x/np.maximum(np.linalg.norm(x,axis=-1,keepdims=True),1e-9)
T=nz(T)*area;B=nz(B)*area;t=np.zeros_like(p,dtype=np.float64);bt=t.copy()
for i in range(3):np.add.at(t,f[:,i],T);np.add.at(bt,f[:,i],B)
t=nz(t-n*(t*n).sum(1,keepdims=True));w=np.where((np.cross(n,t)*bt).sum(1)<0,-1.,1.)
# rasterise
buf=np.zeros((R,R,10),np.float32);at=np.concatenate([p,n,t,w[:,None]],1);px=uv*R
for q in range(len(f)):
    P=px[f[q]];lo=np.floor(P.min(0)-1).astype(int).clip(0,R-1);hi=np.ceil(P.max(0)+1).astype(int).clip(0,R-1)
    X,Y=np.meshgrid(np.arange(lo[0],hi[0]+1)+.5,np.arange(lo[1],hi[1]+1)+.5)
    D=(P[1,0]-P[0,0])*(P[2,1]-P[0,1])-(P[2,0]-P[0,0])*(P[1,1]-P[0,1])
    if abs(D)<1e-9:continue
    v=((X-P[0,0])*(P[2,1]-P[0,1])-(P[2,0]-P[0,0])*(Y-P[0,1]))/D;w2=((P[1,0]-P[0,0])*(Y-P[0,1])-(X-P[0,0])*(P[1,1]-P[0,1]))/D;u=1-v-w2
    e=1e-4;m=(u>=-e)&(v>=-e)&(w2>=-e)
    if not m.any():continue
    A=at[f[q]];buf[Y[m].astype(int),X[m].astype(int)]=u[m][:,None]*A[0]+v[m][:,None]*A[1]+w2[m][:,None]*A[2]
buf[:,:,:6].astype(np.float32).tofile('b.in');subprocess.check_call(['./sculpt','bake',str(R),'b.in'])
C=np.fromfile('b.c',np.uint8).reshape(R,R,3);M=np.fromfile('b.m',np.uint8).reshape(R,R,3);W=np.fromfile('b.n',np.float32).reshape(R,R,3)
mask=(abs(buf[:,:,3:6]).sum(2)>0)
N=nz(buf[:,:,3:6]);Tt=buf[:,:,6:9];Tt=nz(Tt-N*(Tt*N).sum(2,keepdims=True));Bb=np.cross(N,Tt)*np.sign(buf[:,:,9:10])
tn=np.stack([(W*Tt).sum(2),(W*Bb).sum(2),(W*N).sum(2)],2);tn[:,:,2]=np.maximum(tn[:,:,2],.05);tn=nz(tn);NM=((tn*.5+.5)*255+.5).clip(0,255).astype(np.uint8);NM[~mask]=(128,128,255)
def pad(im,mask):
    im=im.copy();m=mask.copy().astype(np.uint8);k=np.ones((3,3),np.uint8)
    for i in range(10):
        s=cv2.blur(im.astype(np.float32)*m[...,None],(3,3));c=cv2.blur(m.astype(np.float32),(3,3));g=(m==0)&(c>0);im[g]=(s[g]/c[g][:,None]);m[g]=1
    im[m==0]=im[mask].mean(0);return im
for nm,im in(('col',C),('nrm',NM),('mix',M)):cv2.imwrite(nm+'.png',pad(im,mask)[:,:,::-1])
# skinning
p.astype(np.float32).tofile('p.bin');subprocess.check_call(['./sculpt','skin','p.bin','w.bin']);bd=np.fromfile('w.bin',np.float32).reshape(len(p),-1)
s=np.exp(-np.maximum(bd-bd.min(1,keepdims=True),0)/.13);
i=np.argsort(-s,1)[:,:4];ww=np.take_along_axis(s,i,1);ww/=ww.sum(1,keepdims=True)
np.savez('hero.npz',p=p,n=n,t=np.concatenate([t,w[:,None]],1).astype(np.float32),uv=uv.astype(np.float32),f=f.astype(np.uint16 if len(p)<65536 else np.uint32),j=i.astype(np.uint8),w=ww.astype(np.float32))
