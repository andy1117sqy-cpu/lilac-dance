import cv2 as cv,numpy as np
from pathlib import Path
sets=[[79,82,85,87,89,141,192,208,252,358,362,364,365,366,367,369],[214,216,217,218,219,220,222,224,230,236,239,241,242,243,244,247],[449,451,452,453,454,455,456,457,458,459,460,463,469,470,478,495]]
ref=cv.VideoCapture('../o2rrJ7FDi-g.webm')
refs={}
for f in range(1,496):
 ok,img=ref.read()
 if any(f in a for a in sets):refs[f]=img
for label,fs in zip(('wrist','lift','close'),sets):
 if not Path('precision/%04d.png'%max(fs)).exists():continue
 imgs=[]
 for f in fs:
  def tile(x):
   h,w=x.shape[:2];v=max(0,round(.5*(h-w*1.6)))
   return cv.resize(x[v:h-v],(127,204),interpolation=cv.INTER_AREA)
  row=np.hstack([tile(refs[f])]+[tile(cv.imread(folder+'/%04d.png'%f))for folder in ['../motion-v7/tailored-frames','precision']])
  cv.putText(row,str(f),(4,16),cv.FONT_HERSHEY_DUPLEX,.45,(0,0,0),1,cv.LINE_AA)
  imgs.append(row)
 cv.imwrite('internal-production/precision-'+label+'.jpg',np.vstack([np.hstack(imgs[k:k+4])for k in range(0,16,4)]),[1,95])




