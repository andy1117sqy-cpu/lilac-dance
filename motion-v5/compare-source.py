import cv2 as c,numpy as np
frames=[30,63,87,115,141,175,191,223,239,244,277,295,307,329,355,369,399,417,435,444,450,454,470,495]
pages={f:[] for f in frames}
for path in ['../o2rrJ7FDi-g.webm','../rig-v4/lilac-dragon-rig-v4.mp4','lilac-dragon-motion-v5.mp4']:
 cap=c.VideoCapture(path)
 for f in range(1,496):
  ok,a=cap.read();assert ok
  if f in pages:
   b=c.resize(a,(round(306*a.shape[1]/a.shape[0]),306),interpolation=c.INTER_AREA)
   pages[f].append(b)
 cap.release()
for j in range(3):
 li=[]
 for f in frames[j*8:j*8+8]:
  a=np.hstack(pages[f]);c.putText(a,str(f),(4,22),0,.59,(165,248,231),1,c.LINE_AA);li.append(a)
 c.imwrite(f'internal-production/motion-{j}.jpg',np.vstack([np.hstack(li[i:i+2]) for i in range(0,8,2)]),[1,93])
