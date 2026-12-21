import numpy as np,bpy
from mathutils.bvhtree import BVHTree as T
D=np.load('measurements.npz');a=D['body'];v=D['verts'];O=bpy.context.scene.objects
q=np.load('drape.npy')
face=[tuple(p.vertices) for p in O['skirt'].data.polygons]
bp=[tuple(p.vertices) for p in O['body'].data.polygons]
cent=np.array([v[list(p)].mean(0) for p in bp])
hits=[];areas=[]
for i,pts in enumerate(q):
 b=T.FromPolygons(a[i].tolist(),bp);k=T.FromPolygons(pts.reshape(-1,3).tolist(),face)
 pairs=k.overlap(b)
 if pairs:
  for p,l in pairs:
   hits.append([i+1,p//240,p%240,l,*cent[l]])
r=np.array(hits)
np.save('hits.npy',r)
print('contact faces',len(r))
if len(r):
 for j in [(1,55),(56,158),(159,214),(215,254),(255,350),(351,380),(381,439),(440,457),(458,495)]:
  h=r[(r[:,0]>=j[0])&(r[:,0]<=j[1])]
  if len(h):
   print(j,len(h),len(np.unique(h[:,0])),h[:,1].min(),h[:,1].max(),'angle bins',np.histogram(h[:,2],np.arange(0,241,20))[0].tolist(),'body height',np.round([h[:,6].min(),h[:,6].max()],2))
for name,vs in [('old',D['base']),('new',q)]:
 t=np.linalg.norm(np.diff(vs,axis=1),axis=-1).sum(1)
 print(name,'strand percentiles',np.percentile(t,[0,5,50,95,100]),'top speed',np.linalg.norm(np.diff(vs[:,-1],axis=0),axis=2).max())

