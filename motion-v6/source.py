import numpy as np,cv2 as c,sys
fr=[211,216,219,221,224,229,236,240,242,244,246,250,437,444,450,453,455,457,459,461,464,470,482,495]
films=['../o2rrJ7FDi-g.webm','../motion-v5/lilac-dragon-motion-v5.mp4']+sys.argv[1:]
a={f:[] for f in fr}
for path in films:
 cap=c.VideoCapture(path)
 for f in range(1,496):
  ok,b=cap.read()
  if f not in fr:continue
  q=c.resize(b,(int(320*b.shape[1]/b.shape[0]),320),interpolation=c.INTER_AREA)
  c.putText(q,str(f),(2,18),0,.5,(33,216,235),1,c.LINE_AA)
  a[f].append(q)
 cap.release()
for j in (0,1):
 r=[np.hstack(a[f]) for f in fr[j*12:j*12+12]]
 c.imwrite('match%d-%d.jpg'%(j,len(films)),np.vstack([np.hstack(r[i:i+3])for i in range(0,12,3)]))

