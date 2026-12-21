import numpy as np,cv2 as cv,sys
folder=sys.argv[1];d=np.load(sys.argv[2]);n=d['n'].tolist();F=np.loadtxt('../motion-v3/drawing-cuts.txt',dtype=int)
S=np.load('ortho.npy');ref=np.load('internal-production/hands.npy')
samples=[1,21,35,56,66,89,99,116,141,154,171,179,190,196,201,206,209,213,219,223,230,238,244,248,260,275,293,300,315,319,330,341,346,353,364,371,386,393,403,410,416,426,439,453,455,458,461,468]
out=[]
for f in samples:
 im=cv.imread(folder+'/%04d.png'%f)
 if im is None:continue
 c=d['c'][f-1];i=list(F).index(f)
 def xy(v):return np.array([540,864])+np.array([1,-1])*1728/S[f-1]*(c[:2,:3]@v+c[:2,3])
 row=[]
 for j,sd in enumerate(('_L','_R')):
  x=d['p'][f-1,n.index('Wrist'+sd)];h=np.mean(d['t'][f-1,[n.index(k+'Finger3'+sd) for k in ['Index','Middle','Pinky','Ring']]],0)
  k=round(.265*1728/S[f-1]);crop=cv.getRectSubPix(im,(k,k),tuple(xy(.52*x+.48*h)))
  row.extend([cv.resize(a,(119,119),interpolation=cv.INTER_AREA)for a in [ref[i,j],crop]])
 t=np.hstack(row);cv.putText(t,str(f),(2,17),cv.FONT_HERSHEY_DUPLEX,.48,(0,0,255),1,cv.LINE_AA)
 out.append(t)
for k in range(len(out)//24):
 seq=out[k*24:k*24+24];cv.imwrite('internal-production/'+folder+str(k)+'.jpg',np.vstack([np.hstack(seq[j:j+3])for j in range(0,24,3)]),[1,96])
