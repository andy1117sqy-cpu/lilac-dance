import bpy,numpy as np
from mathutils.bvhtree import BVHTree as T
s=bpy.context.scene;O=s.objects;body=O['body'];short='shorts' in bpy.data.filepath
def geo(name):
 obj=O[name].evaluated_get(dg);m=obj.data;a=np.empty(len(m.vertices)*3,'f');m.vertices.foreach_get('co',a);c=np.array(s.camera.matrix_world.inverted()@obj.matrix_world)
 return a.reshape(-1,3)@c[:2,:3].T+c[:2,3]
bounds=[];contacts=[]
for f in range(1,496):
 s.frame_set(f);dg=bpy.context.evaluated_depsgraph_get();names=['hair','body','horn1','horn-1','face']+([]if short else ['skirt'])
 pts=np.vstack([geo(n)for n in names]);bounds.append([540,864]-np.abs(pts).max(0)*1728/s.camera.data.ortho_scale)
 if short:
  hits=T.FromObject(body,dg).overlap(T.FromObject(O['blouse'],dg))
  ps=body.data.polygons;contacts.extend([ps[i].center[:]for i,j in hits if ps[i].material_index==0])
print('horizontal, vertical minimum projected margin in pixels',np.min(bounds,axis=0),'on frames',np.argmin(bounds,axis=0)+1)
if contacts:print('blouse seam skin contacts in rest coordinates',np.min(contacts,axis=0),np.max(contacts,axis=0))

