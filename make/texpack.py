import numpy as np,cv2
for k,n in[('f%d'%i,1024) for i in range(6)]+[('blk',2048),('roof',512),('rub',1024)]:
    a=np.fromfile(f'tx/{k}.raw',np.uint8).reshape(3,n,n,3)[:,::-1,:,::-1]
    # rows flipped so v runs up with flipY=true loading
    for q,(s,l) in enumerate((('c',88),('n',88),('m',84))):
        im=a[q]
        if q==2 and n>=1024:im=cv2.resize(im,(n//2,n//2),interpolation=cv2.INTER_AREA)
        cv2.imwrite(f'game/{k}{s}.jpg',im,[1,l])
