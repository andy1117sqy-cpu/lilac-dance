import numpy as np,cv2 as cv
D=np.load('../motion-v3/primary.npy');F=np.loadtxt('../motion-v3/drawing-cuts.txt',dtype=int)
cap=cv.VideoCapture('../o2rrJ7FDi-g.webm');out=[];imgs=[]
for f in range(1,496):
 ok,img=cap.read()
 if f not in F:continue
 i=list(F).index(f);w=[]
 for j in (0,1):
  h=D[i,91+j*21:112+j*21,:];sel=h[:,2]>2.6
  x=D[i,9+j,:2]
  if sel.sum()>5 and np.linalg.norm(h[0,:2]-x)<30:x=x*.42+.58*h[sel,:2].mean(0)
  crop=cv.getRectSubPix(img,(222,222),tuple(x*10/3))
  imgs.append(crop)
  a=cv.resize(crop,(105,105),interpolation=cv.INTER_AREA)
  if j==0:cv.putText(a,str(f),(1,15),cv.FONT_HERSHEY_DUPLEX,.5,(0,0,255),1,cv.LINE_AA)
  w.append(a)
 out.append(np.hstack(w))
for k in range(3):
 rows=out[k*50:k*50+50];cv.imwrite('internal-production/digits%d.jpg'%k,np.vstack([np.hstack(rows[i:i+5])for i in range(0,50,5)]),[1,94])
np.save('internal-production/hands.npy',np.array(imgs).reshape(150,2,222,222,3))

