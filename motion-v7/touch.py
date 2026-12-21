import bpy,numpy as np
from mathutils.bvhtree import BVHTree as T
D=np.load('measurements.npz');a=D['body'];v=D['verts'];O=bpy.context.scene.objects
q=np.load('drape.npy')
face=[tuple(p.vertices) for p in O['skirt'].data.polygons]
bp=[tuple(p.vertices) for p in O['body'].data.polygons]
cent=np.array([v[list(p)].mean(0) for p in bp])
sets=[set(p) for p in face];hits=[];ss=[]
for i,pts in enumerate(q):
 b=T.FromPolygons(a[i].tolist(),bp)
 n=np.cross(np.gradient(pts,axis=0),np.roll(pts,-1,1)-np.roll(pts,1,1))
 n/=np.maximum(np.linalg.norm(n,axis=2,keepdims=True),1e-9)
 for offset in [-.005,.002,0]:
  k=T.FromPolygons((pts+offset*n).reshape(-1,3).tolist(),face)
  if not offset:
   pairs=[(i,j) for i,j in k.overlap(k) if i<j and not sets[i].intersection(sets[j])]
   ss.extend([(i+1,*pair)for pair in pairs])
  for p,l in k.overlap(b):
   hits.append([i+1,p//240,p%240,l,*cent[l],offset])
r=np.array(hits);np.save('hits.npy',r);np.save('self.npy',np.array(ss))
print('total',len(r),'self',len(ss),ss[:4])
if len(r):
 for j in [(1,210),(211,248),(249,448),(449,454),(455,461),(462,495)]:
  h=r[(r[:,0]>=j[0])&(r[:,0]<=j[1])]
  if len(h):print(j,len(h),len(np.unique(h[:,0])),np.unique(h[:,2].astype(int)//10).tolist(),'hand',sum(abs(h[:,4])>.19))

