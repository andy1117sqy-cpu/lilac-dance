import numpy as np
d=np.load('measurements.npz');r=d['rest'];drape=np.load('drape.npy')
def g(q):return np.linalg.norm(np.diff(q,axis=-3),axis=-1).sum(-2)
for a in (d['base'],drape):
 x=g(a)/g(r)
 print('max ratio',x.max(),np.unravel_index(x.argmax(),x.shape),'percentiles',np.percentile(x,[1,50,99]))
 for i,j in [(1,212),(215,245),(250,434),(435,455),(456,495)]:
  y=x[i-1:j]
  print(i,round(y.max(),3),np.unravel_index(y.argmax(),y.shape),np.percentile(np.linalg.norm(np.diff(a[i-1:j,-1],axis=0),axis=-1)*100,[50,95,100]).round(2))

