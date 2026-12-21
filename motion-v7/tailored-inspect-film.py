import cv2 as c, numpy as np
cuts=[c.VideoCapture(path) for path in ['lilac-dragon-motion-v7.mp4','lilac-dragon-shorts-v7-tailored.mp4']]
crit=sorted(set([*range(85,88),141,*range(230,260),*range(437,451),*range(453,496),228,229]))
a=[];b=[]
for f in range(1,496):
 im=[q.read()[1]for q in cuts]
 if f in crit:
  tile=c.resize(im[1],(92,147),interpolation=c.INTER_AREA)
  c.putText(tile,str(f),(3,13),c.FONT_HERSHEY_DUPLEX,.4,(255,255,255),1,c.LINE_AA)
  a.append(tile)
 if any(abs(f-h)<=2 for h in [230,453,456,459,470,495]):
  b.append(c.resize(im[0][550:1590],(140,135),interpolation=c.INTER_AREA))
def make(seq,width,name):
 while len(seq)%width:seq.append(np.zeros_like(seq[0]))
 c.imwrite(name+'.jpg',np.vstack([np.hstack(seq[i:i+width]) for i in range(0,len(seq),width)]),[c.IMWRITE_JPEG_QUALITY,93])
make(a,12,'transitions-final');make(b,8,'cloth-final')
make([c.resize(c.imread('orbit/%s-%03d.png'%(label,k)),(120,192),interpolation=c.INTER_AREA) for label in ['pleats','tailored']for k in [0,6,12,18,24,30,36,42,48,54,60,66]],12,'rotation-final')
c.imwrite('other-final.jpg',c.resize(c.imread('angles-other.jpg'),(900,800),interpolation=c.INTER_AREA))


