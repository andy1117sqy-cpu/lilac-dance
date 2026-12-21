import cv2,numpy as np
cap=cv2.VideoCapture('../o2rrJ7FDi-g.webm')
frames=[];data=[];diff=[];last=None;seq=[]
while True:
 ok,im=cap.read()
 if not ok:break
 im=cv2.resize(im,(324,576),interpolation=cv2.INTER_AREA)
 g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
 fd=0 if last is None else abs(g.astype(float)-last).mean()
 if last is None or fd>.45:seq.append(len(frames)+1)
 diff.append(fd); last=g.copy()
 # Extract animated head and skirt silhouettes from dark components
 _,labels,st,cent=cv2.connectedComponentsWithStats((g<110).astype('uint8'))
 active=sorted([(y,x,w,h,s) for x,y,w,h,s in st[1:] if s>300])
 frames.append(im)
 data.append(active)
print(len(frames),np.percentile(diff,[0,25,50,65,75,85,100]),len(seq))
for n in [1,28,75,132,185,222,245,310,330,368,400,445,471]:
 print(n,data[n-1][:5])
np.save('drawing.npy',frames);np.savetxt('drawing-cuts.txt',seq,fmt='%d')
for start in range(0,len(frames),99):
 sheet=np.zeros((9*160,11*90,3),np.uint8)
 for i,im in enumerate(frames[start:start+99]):
  tile=cv2.resize(im,(90,160),interpolation=cv2.INTER_AREA)
  cv2.putText(tile,str(start+i+1),(1,156),0,.31,(0,0,0),1,cv2.LINE_AA)
  sheet[i//11*160:(i//11+1)*160,i%11*90:(i%11+1)*90]=tile
 cv2.imwrite('all-%d.jpg'%(1+start//99),sheet)

