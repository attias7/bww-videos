import sys,cv2,numpy as np,glob,os
from batch2 import *
T={'d3':[0,1.9,4.2,7.6,8.9,11.2,13.4],'d1':[0,1.9,4.2,7.6,8.9,11.4,12.3],'t':[0,2.2,3.4,6.9,8.3,8.9,10.6]}
rows=[]
for i in map(int,sys.argv[1:]):
    n,d,f,e,_=ALL2[i](); k='t' if i in(1,4,6) else('d1' if i==5 else 'd3')
    ims=[]
    for t in T[k]:
        still(n,t,f); ims.append(cv2.resize(cv2.imread(f"stills/{n}_{t:05.2f}.png")[60:1500],(330,440),interpolation=cv2.INTER_AREA))
    rows.append(np.hstack(ims)); print(n,d)
cv2.imwrite('s2.jpg',np.vstack(rows),[cv2.IMWRITE_JPEG_QUALITY,88])
