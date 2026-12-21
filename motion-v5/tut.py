import cv2 as c,numpy as np
cap=c.VideoCapture('../W0aqB6ttkSs.webm')
rows=[];times=[]
for j in range(1278):
 ok,a=cap.read(); 
 if not ok:break
 if j%6:continue
 a=c.resize(a[:,::-1],(360,640),interpolation=c.INTER_AREA)
 red=(a[:,:,2].astype(float)-np.maximum(a[:,:,1],a[:,:,0])>115)
 scores=np.array([[red[y:y+74,x:x+78].sum() for y in range(15,420,83)] for x in (8,276)])
 times.append((j/30,'LR'[scores.argmax()//5]+str(scores.argmax()%5+1) if scores.max()>870 else '-'))
 if j>=246 and j%12==0:
  r=a[126:456].copy()
  c.putText(r,f'{j/30:.1f}',(6,29),0,.92,(20,255,255),2)
  rows.append(c.resize(r,(202,185)))
for i,t in enumerate(times):
 if i==0 or t[1]!=times[i-1][1]:print(t,end=' ')
for j in range(0,len(rows)-3,30):
 p=rows[j:j+30]
 while len(p)%5:p.append(p[-1])
 c.imwrite('hands%d.jpg'%(j//30),np.vstack([np.hstack(p[k:k+5]) for k in range(0,len(p),5)]),[c.IMWRITE_JPEG_QUALITY,93])
