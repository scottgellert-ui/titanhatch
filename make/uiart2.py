"""paper, tape, marker strokes and film for the field notes"""
import numpy as np,cv2
def noise(h,w,fs,seed=0):
    r=np.random.default_rng(seed);o=np.zeros((h,w),np.float32);a=1;t=0
    for f in fs:
        g=r.random((max(2,int(h/f)+2),max(2,int(w/f)+2))).astype(np.float32);o+=a*cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC);t+=a;a*=.6
    return o/t
def save(n,rgb,a):cv2.imwrite('game/'+n+'.png',(np.dstack([rgb[...,2],rgb[...,1],rgb[...,0],np.clip(a,0,1)]).clip(0,1)*255).astype(np.uint8))
def fibre(h,w,base,seed,k=.05):
    n=noise(h,w,[90,30],seed)-.5;f=noise(h,w,[3,1.5],seed+1)-.5;c=np.array(base)[None,None]*(1+n*k*2+f*k*1.6)[...,None];r=np.random.default_rng(seed)
    im=c.astype(np.float32).copy()
    for _ in range(int(h*w/2600)):
        x,y=r.random()*w,r.random()*h;a=r.random()*6.28;l=4+r.random()*12;cv2.line(im,(int(x),int(y)),(int(x+np.cos(a)*l),int(y+np.sin(a)*l)),tuple(float(v)*(.86+.2*r.random()) for v in base),1,cv2.LINE_AA)
    return im
def torn(w,h,m,seed,amp=5,fr=(26,9,4,2)):
    y,x=np.mgrid[0:h,0:w].astype(np.float32);d=np.minimum(np.minimum(x,w-1-x),np.minimum(y,h-1-y))-m;return d+(noise(h,w,fr,seed)-.5)*amp*2
# torn page: white torn core shows at the edge, soft shadow under it
def page(n,w,h,base,seed,lines=None,shadow=.5):
    d=torn(w,h,11,seed,6);d2=torn(w,h,13.5,seed+4,7);a=np.clip(d+.5,0,1);im=fibre(h,w,base,seed)
    if lines is not None:
        for yy in range(46,h,30):im[yy:yy+1]=im[yy:yy+1]*.55+np.array(lines)*.45
    core=np.clip(1-d2/1.5,0,1)*np.clip(d+1,0,1);im=im*(1-core[...,None])+np.array([.985,.98,.965])*(.94+.06*noise(h,w,[4,2],9))[...,None]*core[...,None]
    sh=cv2.GaussianBlur(np.roll(a,4,0),(0,0),4)*shadow;A=a+(1-a)*sh;c=im*a[...,None]/np.maximum(A,1e-3)[...,None];save(n,c,A)
page('n_page',420,300,[.93,.915,.86],3,[.45,.62,.78]);page('n_scrap',300,200,[.955,.94,.895],21);page('n_yellow',240,240,[.98,.86,.36],33,None,.45)
# masking tape: thin, slightly see-through, ripped short ends
def tape(n,w,h,base,seed,al=.86):
    y,x=np.mgrid[0:h,0:w].astype(np.float32);r=(noise(h,w,[7,3,1.6],seed)-.5)*9;dx=np.minimum(x,w-1-x)-6+r;dy=np.minimum(y,h-1-y)-3;a=np.clip(np.minimum(dx,dy)+.5,0,1);cr=noise(h,w,[2.2],seed+1)-.5;wr=np.clip(1-abs(noise(h,w,[40,14],seed+2)-.5)/.02,0,1);im=np.array(base)[None,None]*(1+cr*.10-.0+wr*.07)[...,None]*np.ones((h,w,1));sh=cv2.GaussianBlur(np.roll(a,2,0),(0,0),2)*.3;A=a*al+(1-a)*sh;save(n,im*(a*al)[...,None]/np.maximum(A,1e-3)[...,None],A)
tape('n_tape',300,64,[.90,.82,.62],5);tape('n_tapew',150,44,[.93,.92,.87],8,.72)
# a fat marker stroke with dry streaks, white so it can be tinted as a mask
def stroke(n,w,h,seed,dry=.5):
    y,x=np.mgrid[0:h,0:w].astype(np.float32);u=x/w;c=h/2+(noise(1,w,[90,30],seed)-.5)*h*.16;hw=h*.40*(1+(noise(1,w,[26,8],seed+1)-.5)*.16);ends=np.clip(x/10,0,1)*np.clip((w-x)/14,0,1);d=hw*ends**.35-abs(y-c)+(noise(h,w,[5,2],seed+2)-.5)*2.4;a=np.clip(d,0,1);st=cv2.resize(np.random.default_rng(seed).random((h//2,4)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC);gap=np.clip((st*.55+noise(h,w,[60,3],seed+3)*.45-(.72-.22*u*dry))/.05,0,1);a=a*(1-gap*.62*np.clip((u-.45)*2.2,0,1));a*=.93+.07*noise(h,w,[30,6],seed+5);save(n,np.ones((h,w,3)),a)
stroke('n_mark',512,48,2);stroke('n_mark2',512,30,7,.8)
# kraft tag
w,h=320,170;y,x=np.mgrid[0:h,0:w].astype(np.float32);d=np.minimum(np.minimum(x-5,w-6-x),np.minimum(y-5,h-10-y));cut=((x-5)+np.minimum(y-5,h-10-y)-34)*.707;d=np.minimum(d,cut);hole=np.hypot(x-36,y-(h-5)/2)-8;a=np.clip(np.minimum(d,hole)+.5,0,1);im=fibre(h,w,[.76,.60,.42],44,.09);ring=np.clip(1.5-abs(hole-6)/4,0,1);im=im*(1-ring[...,None])+np.array([.62,.28,.20])*(.9+.2*noise(h,w,[5,2],3))[...,None]*ring[...,None];sh=cv2.GaussianBlur(np.roll(a,5,0),(0,0),5)*.55;A=a+(1-a)*sh;save('n_tag',im*a[...,None]/np.maximum(A,1e-3)[...,None],A)
# the desk: a scratched green cutting mat, dark, printed grid
w,h=1400,1000;im=np.ones((h,w,3),np.float32)*np.array([.075,.135,.12]);im*=(1+(noise(h,w,[300,90,3,1.5],50)-.5)*.5)[...,None]
for i in range(0,w,50):im[:,i:i+(2 if i%250==0 else 1)]*=1.55 if i%250==0 else 1.25
for i in range(0,h,50):im[i:i+(2 if i%250==0 else 1)]*=1.55 if i%250==0 else 1.25
r=np.random.default_rng(4)
for _ in range(90):
    x0,y0=r.random()*w,r.random()*h;an=r.normal(0,.25)+(r.random()<.5)*1.57;l=40+r.random()*420;cv2.line(im,(int(x0),int(y0)),(int(x0+np.cos(an)*l),int(y0+np.sin(an)*l)),(.05,.095,.085) if r.random()<.6 else (.15,.23,.21),1,cv2.LINE_AA)
yy,xx=np.mgrid[0:h,0:w];g=1.5-.95*np.clip(np.hypot((xx/w-.38)/.8,(yy/h-.25)/.9),0,1.2);im*=g[...,None];cv2.imwrite('game/n_desk.jpg',(im[...,::-1].clip(0,1)*255).astype(np.uint8),[1,86])
