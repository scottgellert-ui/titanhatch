import numpy as np,subprocess
sr=44100;rng=np.random.default_rng(3)
def bus(sec):return np.zeros((int(sec*sr)+sr*5,2),np.float32)
def put(b,t,x,pan=0,g=1):
    i=int(t*sr);n=min(len(x),len(b)-i);b[i:i+n,0]+=x[:n]*g*np.sqrt(.5-pan/2);b[i:i+n,1]+=x[:n]*g*np.sqrt(.5+pan/2)
f=lambda m:440*2**((m-69)/12)
def ens(m,d,bright=.5,att=.5,rel=.9,voices=6,trem=0):
    n=int((d+rel)*sr);t=np.arange(n)/sr;o=np.zeros(n);
    env=np.minimum(1,t/att)*np.minimum(1,np.maximum(0,(d+rel-t)/rel));env=env**1.3
    for v in range(voices):
        det=2**(rng.normal(0,6)/1200);vib=.0025*np.sin(2*np.pi*(4.6+rng.random())*t+rng.random()*6)*np.minimum(1,t/1.2);ph=2*np.pi*np.cumsum(f(m)*det*(1+vib))/sr+rng.random()*6
        k=1
        while f(m)*k<7000 and k<=22:
            o+=np.sin(k*ph+k*.3*v)/k**(1.0+.75*(1-bright))*np.exp(-(f(m)*k/ (900+3800*bright))**1.3);k+=1
    if trem:o*=.62+.38*np.abs(np.sin(np.pi*trem*t))
    return (o/voices*env).astype(np.float32)
def brass(m,d,g=1,att=.12):
    n=int((d+.5)*sr);t=np.arange(n)/sr;env=np.minimum(1,t/att)*np.minimum(1,np.maximum(0,(d+.5-t)/.5));sw=env*(.65+.35*np.minimum(1,t/d));o=np.zeros(n)
    for v in range(3):
        ph=2*np.pi*f(m)*2**(rng.normal(0,5)/1200)*t+rng.random()*6
        for k in range(1,18):o+=np.sin(k*ph)*np.exp(-k/(1.3+7*sw))
    return (np.tanh(o*.35)*env*g).astype(np.float32)
def taiko(p=1,g=1):
    n=int(1.1*sr);t=np.arange(n)/sr;fr=(58+62*np.exp(-t*26))*p;x=np.sin(2*np.pi*np.cumsum(fr)/sr)*np.exp(-t*5.2);nz=rng.normal(0,1,n);nz=np.convolve(nz,np.ones(14)/14,'same')*np.exp(-t*38)*1.7;return ((np.tanh(x*2.2)+nz)*g).astype(np.float32)
def choir(m,d):
    n=int((d+1.4)*sr);t=np.arange(n)/sr;env=np.minimum(1,t/1.1)*np.minimum(1,np.maximum(0,(d+1.4-t)/1.4));o=np.zeros(n)
    for v in range(5):
        ph=2*np.pi*np.cumsum(f(m)*2**(rng.normal(0,9)/1200)*(1+.004*np.sin(2*np.pi*5.1*t+v)))/sr
        for k in range(1,26):
            q=f(m)*k;a=np.exp(-((q-620)/190)**2)+.6*np.exp(-((q-1080)/220)**2)+.18*np.exp(-((q-2600)/400)**2)+.25*(k==1);o+=np.sin(k*ph+v*k)*a
    return (o/5*env).astype(np.float32)
def rev(b,wet):
    from numpy.fft import rfft,irfft
    n=int(3.2*sr);o=b.copy()
    for c in range(2):
        h=rng.normal(0,1,n)*np.exp(-np.arange(n)/sr*1.9);h=np.convolve(h,np.ones(9)/9,'same');h[:int(.02*sr)]*=.1;N=len(b)+n;y=irfft(rfft(b[:,c],N)*rfft(h,N),N)[:len(b)];o[:,c]+=y/np.abs(y).max()*np.abs(b).max()*wet
    return o
def done(b,sec,name,wet):
    b=rev(b,wet);L=int(sec*sr);o=b[:L].copy();tail=b[L:];o[:len(tail)]+=tail# seamless loop
    o=np.tanh(o/np.abs(o).max()*1.7)*.86;(o*32000).astype(np.int16).tofile('/tmp/m.raw');subprocess.check_call(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(sr),'-ac','2','-i','/tmp/m.raw','-b:a','112k',f'game/{name}.mp3'])
# exploring: slow, wide, a little sad. 72 bpm, 16 bars of 4
B=60/72;bar=4*B;prog=[(38,[50,57,62,65]),(34,[50,53,58,65]),(41,[48,57,60,65]),(36,[48,55,60,64]),(38,[50,57,62,65]),(43,[50,55,58,62]),(34,[50,53,58,62]),(33,[49,52,57,64])]*2
s=16*bar;b=bus(s);mel=[(0,69,3),(3,65,1),(4,65,3),(7,62,1),(8,69,2),(10,72,2),(12,67,4),(16,74,3),(19,72,1),(20,70,3),(23,69,1),(24,65,3),(27,67,1),(28,64,4)]
for i,(r,ch) in enumerate(prog):
    t=i*bar;put(b,t,ens(r,bar,.35,.4),0,.55);put(b,t,ens(r-12+12*(r<36),bar,.2,.6),0,.4)
    for j,m in enumerate(ch):put(b,t,ens(m,bar,.45+.1*(i>7),.7),(-.6,-.2,.2,.6)[j],.16)
    if i>=8:put(b,t,choir(ch[2],bar),-.3,.17);put(b,t,choir(ch[3],bar),.3,.15)
    put(b,t,taiko(.8,1),0,.42);
    if i%2:put(b,t+3*B,taiko(1.05,1),.2,.2);put(b,t+3.5*B,taiko(1.05,1),-.2,.24)
for t,m,d in mel:put(b,(t+32)*B,brass(m-12,d*B*.95,1,.2),.15,.11);put(b,t*B+0*B,ens(m,d*B,.6,.35),.25,.12)
done(b,s,'city',.5)
# battle: 132 bpm drums, low strings hammering
B=60/132;bar=4*B;s=24*bar;b=bus(s);roots=[38,38,41,36,38,38,34,33]*3;ost=[0,0,12,0,0,10,0,7]
st={}
for i,r in enumerate(roots):
    t=i*bar
    for k,o in enumerate(ost):
        m=r+o
        if m not in st:st[m]=ens(m,B*.32,.8,.012,.09)
        put(b,t+k*B/2,st[m],-.3 if k%2 else .3,.42 if k%4==0 else .3)
    for k,g in((0,1),(1.5,.6),(2,.45),(3,.8),(3.5,.5)):put(b,t+k*B,taiko(.85 if k in(0,3) else 1.25,1),.25*(k%1*2-0),.62*g)
    if i%8==7:
        for k in range(8):put(b,t+k*B/2,taiko(1.1+.05*k,1),(k%2-.5),.2+.05*k)
    ch={38:[50,57,62,65],41:[53,57,60,65],36:[52,55,60,64],34:[53,58,62,65],33:[52,57,61,64]}[r]
    if i>=8:
        for j,m in enumerate(ch):put(b,t,ens(m,bar,.7,.08,.3,5,132/60*2),(-.7,-.25,.25,.7)[j],.13)
    if i>=16:put(b,t,choir(ch[3],bar*.95),0,.2);put(b,t,choir(ch[1],bar*.95),0,.16)
    if i%4==0:put(b,t,brass(r+12,bar*1.6,1,.05),-.2,.2);put(b,t,brass(r+19,bar*1.6,1,.05),.2,.15)
for q in(8,16):
    for t,m,d in[(0,62,3),(3,65,1),(4,69,3),(7,67,1),(8,65,2),(10,64,2),(12,60,4),(16,62,3),(19,65,1),(20,74,3),(23,72,1),(24,70,3),(27,69,1),(28,69,4)]:put(b,q*bar+t*B,brass(m,d*B*.92,1,.05),.1,.17)
done(b,s,'battle',.32)
