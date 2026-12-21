import cv2 as cv,numpy as np
def tile(f,k):
 x=cv.imread('checks/v8%s-%03d.png'%(k,f));return cv.resize(x,(190,304),interpolation=cv.INTER_AREA)
def pair(f):
 return np.hstack([tile(f,m)for m in ('straight','oblique')])
cv.imwrite('angles.jpg',np.vstack([np.hstack([pair(f)for f in fs]) for fs in [[87,224,230,243],[453,455,456,457],[459,470,479,495]]]),[1,95])
