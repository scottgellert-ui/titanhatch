import numpy as np,json,cv2,sys
nm=sys.argv[1] if len(sys.argv)>1 else 'hero'
z=np.load('hero.npz');o=[];h={};off=0
def put(k,a):
    global off
    b=a.tobytes();b+=b'\0'*(-len(b)%4);h[k]=[a.dtype.str,a.shape[1] if a.ndim>1 else 1,off,int(a.size)];o.append(b);off+=len(b)
f=z['f'];put('p',z['p']);put('n',(np.concatenate([z['n'],z['n'][:,:1]*0],1)*32767).astype(np.int16));put('t',(z['t']*32767).astype(np.int16));put('uv',(z['uv'].clip(0,1)*65535).astype(np.uint16));put('j',z['j'])
w=(z['w']*255).round().astype(int);w[:,0]+=255-w.sum(1);put('w',w.clip(0,255).astype(np.uint8));put('f',f.astype(np.uint16).reshape(-1))
j=json.dumps(h).encode();j+=b' '*(-len(j)%4);open(f'game/{nm}.bin','wb').write(np.uint32(len(j)).tobytes()+j+b''.join(o))
for k,q in(('col',88),('nrm',87),('mix',88)):
  im=cv2.imread(k+'.png')
  if k=='mix' and im.shape[0]>1024:im=cv2.resize(im,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
  cv2.imwrite(f'game/{nm}_{k}.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,q,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,0x111111 if k!='col' else 0x221111])
