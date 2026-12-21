import cv2 as cv, numpy as np
from pathlib import Path
base='lilac-dragon-motion-'
movies=['../o2rrJ7FDi-g.webm','../skirt-v2/lilac-dragon-skirt-v2.mp4',base+'v3.mp4']
review=[(18,'Crown and chin'),(74,'Fist change'),(141,'Eye cover'),(175,'High point'),(225,'Lift'),(244,'Toe return'),(311,'Fan'),(370,'Cross'),(439,'Takeoff'),(445,'Open V'),(450,'Landing'),(470,'Hold')]
pics={}; small=[];speed=[]
for movie in movies:
 cap=cv.VideoCapture(movie)
 for i in range(1,496):
  ok,frame=cap.read();assert ok
  if i in dict(review):
   img=cv.resize(frame,(round(416*frame.shape[1]/frame.shape[0]),416),interpolation=cv.INTER_AREA)
   if img.shape[1]==234: img=cv.copyMakeBorder(img,0,0,13,13,cv.BORDER_CONSTANT,value=(42,27,25))
   pics.setdefault(i,[]).append(img)
 cap.release()
def label(canvas,t,x,y,size=.64,color=(248,244,243)):
 cv.putText(canvas,t,(x,y),cv.FONT_HERSHEY_SIMPLEX,size,color,1,cv.LINE_AA)
for j,suffix in enumerate(['gestures','contacts']):
 c=np.full((1576,1632,3),(43,27,24),np.uint8)
 for h,(i,title) in enumerate(review[j*6:j*6+6]):
  x=24+804*(h%2);y=97+493*(h//2)
  if h<2:
   for q,n in enumerate(['SOURCE','PREVIOUS CUT','MOTION V3']):label(c,n,x+q*260,48,.71,(233,235,158) if q==2 else (243,231,217))
  label(c,f'{i:03}    /    {(i-1)/30:05.2f} s      {title}',x,y,.69)
  c[y+18:y+434,x:x+780]=np.hstack(pics[i])
 cv.imwrite(base+suffix+'-v3.jpg',c,[cv.IMWRITE_JPEG_QUALITY,96])
cap=cv.VideoCapture(base+'comparison-v3.mp4')
for i in range(1,496):
 ok,img=cap.read();assert ok
 if (i-1)%6==0:small.append(cv.resize(img[64:],(300,160),interpolation=cv.INTER_AREA))
 if any(a<=i<=b for a,b in [(5,15),(55,78),(112,132),(216,245),(336,346),(362,370),(432,459)]):
  speed.append(cv.resize(img[64:],(300,160),interpolation=cv.INTER_AREA))
def output(a,p):
 for j in range(0,len(a),24):
  v=a[j:j+24];v+=[np.zeros_like(v[0])]*((-len(v))%4)
  cv.imwrite(f'{p}{j//24}.jpg',np.vstack([np.hstack(v[h:h+4]) for h in range(0,len(v),4)]),[cv.IMWRITE_JPEG_QUALITY,91])
output(small,'all-motion');output(speed,'fast-motion')

