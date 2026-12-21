import cv2 as c,numpy as np
from pathlib import Path
A=[]
for f in [*range(77,89),*range(128,140),*range(214,226),*range(237,249),*range(291,303),*range(425,437),*range(452,464)]:
 img=c.imread(f'frames/{f:04d}.png')
 if f<160: x,y,w=(230,240,480) if f<100 else (290,240,480)
 elif f<250: x,y,w=360,235,554
 elif f<310:x,y,w=150,110,583
 else: x,y,w=5,0,1070
 crop=c.resize(img[y:y+w,x:x+w],(118,118),interpolation=c.INTER_AREA)
 c.putText(crop,str(f),(3,114),0,.39,(161,250,209),1,c.LINE_AA);A.append(crop)
c.imwrite('window.jpg',np.vstack([np.hstack(A[i:i+12]) for i in range(0,len(A),12)]),[1,94])
