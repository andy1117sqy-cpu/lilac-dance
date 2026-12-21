import cv2 as cv,numpy as np,os
ref=cv.VideoCapture('../o2rrJ7FDi-g.webm')
lists=[[210,214,217,220,224,230,238,241,242,243,244,247],[449,451,452,453,454,455,456,457,459,463,470,495],[30,55,85,87,141,163,192,252,284,343,435,439]]
frames={}
for f in range(1,496):
 ok,x=ref.read()
 if any(f in a for a in lists):frames[f]=x
for i,fs in enumerate(lists):
 rows=[]
 for f in fs:
  arr=[frames[f],cv.imread('../motion-v7/tailored-frames/%04d.png'%f)]
  for n in ['trial','frames']:
   path=n+'/%04d.png'%f
   if os.path.isfile(path):arr.append(cv.imread(path))
  def crop(t):
   h,w=t.shape[:2];a=max(0,int(.5*(h-w*1.62)));return cv.resize(t[a:h-a],(168,272),interpolation=cv.INTER_AREA)
  row=np.hstack([crop(x) for x in arr])
  cv.putText(row,str(f),(5,20),cv.FONT_HERSHEY_DUPLEX,.54,(0,0,0),1,cv.LINE_AA)
  rows.append(row)
 if len(set(x.shape[1] for x in rows))==1:cv.imwrite('pair%d.jpg'%i,np.vstack([np.hstack(rows[j:j+4])for j in range(0,12,4)]),[1,95])


