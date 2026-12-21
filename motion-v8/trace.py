import bpy,numpy as np,collections
from mathutils.bvhtree import BVHTree as T
s=bpy.context.scene;O=s.objects;ob=O['body'];B=O['rig'].pose.bones
P=ob.data.polygons;verts=np.array([x.co[:] for x in ob.data.vertices])
leg={q.index for q in P if q.center.z<.82}
arm={q.index for q in P if abs(q.center.x)>.19}
err=collections.defaultdict(list)
for f in [224,230,455,458,470,495]:
 s.frame_set(f);dg=bpy.context.evaluated_depsgraph_get()
 tr=T.FromObject(ob,dg)
 for name in ('hair','face','blouse','horn1','horn-1','Ribbon tail','Ribbon tail.001','Bow knot'):
  if any(i in arm for i,j in tr.overlap(T.FromObject(O[name],dg))):err[name].append(f)
 flags=set()
 for i,j in tr.overlap(tr):
  if i in arm and (abs(P[j].center.x)<.127 or P[j].center.x*P[i].center.x<0):flags.add('arm-body')
  if i in leg and j in leg and P[i].center.x*P[j].center.x<0:flags.add('legs')
 for i,j in tr.overlap(tr):
  if i in arm and abs(P[j].center.x)<.127:print(f,'limbs',np.array(P[i].center).round(3),np.array(P[j].center).round(3));break
 for h in flags:err[h].append(f)
 if f in [455,456,457,458,459,460,463,470,479,495]:
  a=np.array([x.co[:] for x in ob.evaluated_get(dg).data.vertices]);k=T.FromPolygons(a.tolist(),[tuple(P[i].vertices)for i in leg])
  dist=1000*min(k.find_nearest(x)[3]for x in a[verts[:,0]<-.375])
  print('f',f,'dist',round(dist,2),'wrist',np.round(B['Wrist_R'].head[:],3),'tip',np.round(B['MiddleFinger3_R'].tail[:],3))
print('errors',dict(err))

