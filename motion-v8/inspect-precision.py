import cv2 as cv,numpy as np,sys
d=np.load('precision.npz');n=d['n'].tolist();scale=np.load('ortho.npy')
for name,side,fs in [('turn','R',[*range(76,92)]),('point','L',[163,165,167,168,170,171,172,174,175,176,206,208,209,211,213,216]),('raise','R',[386,387,388,389,391,393,396,400,403,406,410,414,416,419,423,426]),('jump','L',list(range(433,449))),('drop','R',[450,451,452,453,454,455,456,457,458,459,460,461,463,468,479,495])]:
 if name not in ['point','raise']:continue
 if max(fs)>int(sys.argv[1]):continue
 rows=[]
 for f in fs:
  im=cv.imread('precision/%04d.png'%f)
  k=f-1;c=d['c'][k]
  w=d['p'][k,n.index('Wrist_'+side)];p=d['t'][k,n.index('Wrist_'+side)]
  xy=np.array([540,864])+np.array([1,-1])*1728/scale[k]*(c[:2,:3]@(.65*w+.35*p)+c[:2,3])
  a=int(.21*1728/scale[k]);t=cv.getRectSubPix(im,(a*2,a*2),tuple(np.clip(xy,[a,a],[1080-a,1728-a])))
  x=cv.resize(t,(203,203),interpolation=cv.INTER_AREA)
  cv.putText(x,str(f),(5,23),cv.FONT_HERSHEY_DUPLEX,.57,(70,50,20),3,cv.LINE_AA);cv.putText(x,str(f),(5,23),cv.FONT_HERSHEY_DUPLEX,.57,(198,255,235),1,cv.LINE_AA)
  rows.append(x)
 cv.imwrite('internal-production/precision-'+name+'.jpg',np.vstack([np.hstack(rows[i:i+4])for i in range(0,16,4)]),[1,96])


