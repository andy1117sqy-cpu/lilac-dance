import bpy,numpy as np,collections
from mathutils import Vector
s=bpy.context.scene;s.frame_set(470);dg=bpy.context.evaluated_depsgraph_get();O=s.objects;cam=s.camera
b=O['body'];m=b.data
for y in range(744,895,20):
 z=[]
 for x in range(462,660,10):
  co=cam.matrix_world@Vector(((x-540)*cam.data.ortho_scale/1728,(864-y)*cam.data.ortho_scale/1728,0))
  hit,loc,nn,idx,o,mx=s.ray_cast(dg,co,cam.matrix_world.to_quaternion()@Vector((0,0,-1)))
  if o and o.name.startswith('body'):
   p=m.polygons[idx].center;z.append('%d/%d'%(p.x*100,p.z*100))
  else:z.append(o.name[:3]if o else ' ')
 print(y,' '.join(z))
for n in ['Folded bow','Folded bow.001','Bow knot','Point collar','Point collar.001','Ribbon tail','Ribbon tail.001','blouse']:
 from mathutils.bvhtree import BVHTree as T
 hits=T.FromObject(b,dg).overlap(T.FromObject(O[n],dg));print(n,len(hits))
 if hits:
  a=np.array([m.polygons[i].center[:]for i,j in hits]);print(a.min(0),a.max(0))


