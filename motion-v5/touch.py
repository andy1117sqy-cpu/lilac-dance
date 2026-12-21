import bpy, numpy as np
from mathutils.bvhtree import BVHTree as T
s=bpy.context.scene;O=s.objects;B=O['rig'].pose.bones
for f in [26,28,30,32]:
 s.frame_set(f);dg=bpy.context.evaluated_depsgraph_get();body=O['body'];b=T.FromObject(body,dg)
 for n in ['face','hair']:
  pp=[body.data.polygons[i].center[:] for i,j in b.overlap(T.FromObject(O[n],dg)) if abs(body.data.polygons[i].center.x)>.19]
  if pp:print(f,n,len(pp),np.mean(pp,axis=0))
 print([np.round(B[k].head,3) for k in ['Wrist_L','Wrist_R','Head_M']])
