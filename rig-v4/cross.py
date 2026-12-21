import bpy,numpy as np
from mathutils.bvhtree import BVHTree as T
s=bpy.context.scene;O=s.objects;ob=O['body'];b=ob.data
def hit():
 dg=bpy.context.evaluated_depsgraph_get()
 tr=T.FromObject(ob,dg)
 return [(i,j) for i,j in tr.overlap(tr) if b.polygons[i].center.x>.19 and b.polygons[j].center.x<-.19]
s.frame_set(332)
def group(i):
 p=b.polygons[i];v=b.vertices[p.vertices[0]]
 return ob.vertex_groups[max(v.groups,key=lambda e:e.weight).group].name
print([(group(i),group(j)) for i,j in hit()])
from mathutils import Quaternion,Vector
B=O['rig'].pose.bones
for side in ['_L','_R']:
 w=B['Wrist'+side];old=w.rotation_quaternion.copy()
 for axis in [(1,0,0),(0,1,0),(0,0,1)]:
  a=[]
  for r in [-12,-8,-4,-2,0,2,4,8,12]:
   w.rotation_quaternion=old@Quaternion(Vector(axis),np.radians(r));bpy.context.view_layer.update()
   a.append(len(hit()))
  print(side,axis,a)
 w.rotation_quaternion=old;bpy.context.view_layer.update()

