import numpy as np
d=np.load('measurements.npz');k=d['knees'];v=d['verts'];a=d['body']
print('local',k[[218,223,230,452,453,454,455,469],:,:3].round(3))
for j in [223,453,455,469]:
 print(j+1)
 for name,mask in [('arm',v[:,0]<-.39),('R',(v[:,0]<0)&(v[:,2]<.8)&(v[:,2]>.24)),('L',(v[:,0]>0)&(v[:,2]<.8)&(v[:,2]>.24))]:
  q=a[j,mask]
  print(name,'min max',q.min(0).round(2),q.max(0).round(2),'front',q[q[:,1].argmin()].round(3),'top',q[q[:,2].argmax()].round(3))
