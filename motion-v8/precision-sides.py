import cv2 as cv,numpy as np
def tile(f,k):
 x=cv.imread('checks/precision%s-%03d.png'%(k,f));return cv.resize(x,(190,304),interpolation=cv.INTER_AREA)
def pair(f):
 return np.hstack([tile(f,m)for m in ('straight','oblique')])
cv.imwrite('precision-angles.jpg',np.vstack([np.hstack([pair(f)for f in fs]) for fs in [[85,224,230,243],[244,364,366,479],[453,455,456,457],[459,470,479,495]]]),[1,95])




