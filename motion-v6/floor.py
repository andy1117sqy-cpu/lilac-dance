import numpy as np
d=np.load('measurements.npz');v=d['verts'];k=(v[:,0]>0)&(v[:,2]>.28)&(v[:,2]<.68)
w=d['body'][:,k]@np.transpose(d['matrix'][:,:3,:3],(0,2,1))+d['matrix'][:,None,:3,3]
z=w[455:,:,2].min(1)*1e3
print('knee mm',z.round(3),'min max',z.min(),z.max())
print('knee xyz cm',np.round(np.load('joints.npy')[453:459,3]*100,2))
