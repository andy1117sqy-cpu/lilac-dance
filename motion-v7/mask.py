import numpy as np
from scipy.ndimage import maximum_filter,gaussian_filter
from pathlib import Path
H=np.load("hits.npy");a=np.zeros((495,26,240),'f')
for f,u,k,l,x,y,z,o in H:
 if abs(x)<.19:a[int(f)-1,int(u),int(k)]=1
for i,j,k in np.load("self.npy"):
 a[i-1,j//240,j%240]=1
 a[i-1,k//240,k%240]=1
mode=('nearest','nearest','wrap')
a=maximum_filter(a,size=(7,13,33),mode=mode)
a=gaussian_filter(a,sigma=(1.6,2.4,6),mode=mode)
a=np.minimum(a*1.2,1)
if Path('mask.npy').exists():a=np.maximum(a,np.load('mask.npy'))
print('attenuation',a[:,-1].mean(),a.mean());np.save('mask.npy',a)
