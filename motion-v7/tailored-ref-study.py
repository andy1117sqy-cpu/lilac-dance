import cv2 as c,numpy as n
from pathlib import Path
a=c.VideoCapture('../o2rrJ7FDi-g.webm');print(a.get(c.CAP_PROP_FPS),a.get(c.CAP_PROP_FRAME_COUNT))
def resize(im):
 h,w=im.shape[:2];r=round(w*.96);j=round((w-r)*.5);u=round((h-r*1.6)*.5)
 return c.resize(im[max(0,u):min(h,h-u),j:j+r],(222,355),interpolation=c.INTER_AREA)
out=[]
for i in range(495):
 ok,p=a.read()
 if i+1 not in [30,87,224,244,455,470]:continue
 out.append(n.hstack([resize(j) for j in [p]+[c.imread(k+'/%04d.png'%(i+1)) for k in ['../motion-v6/frames','frames','tailored-frames' if Path('tailored-frames/0495.png').exists() else 'look']]]))
c.imwrite('reference-final.jpg',n.vstack([n.hstack(out[i:i+2]) for i in range(0,len(out),2)]))

