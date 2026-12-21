import numpy as np
from scipy.ndimage import gaussian_filter1d as gf
V=np.load('before-fold.npy')
def smooth(q):
 u=q.clip(0,1);return u*u*(3-2*u)
u=np.arange(26)[:,None]/25;th=np.arange(240)*np.pi/120
mask=smooth((np.cos(th-3.14)-.20)/.55)*smooth((u-.35)/.27)
for i in range(451,495):
 p=V[i]
 ease=smooth(np.array((i-451)/4))
 p+=(gf(p,2.3,axis=1,mode='wrap')-p)*(.92*mask*ease)[...,None]
 p[:,:,1]+=.014*ease*mask*u*u
 p[:,:,2]-=.036*smooth(np.array((i-452)/3))*np.exp(29*(np.cos(th+.087)-1))*smooth((u-.28)/.41)
np.save('drape.npy',V)

