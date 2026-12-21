import bpy,numpy as np
from mathutils.bvhtree import BVHTree as T
from mathutils import Quaternion,Vector
s=bpy.context.scene;O=s.objects;ob=O['body'];b=ob.data;B=O['rig'].pose.bones
for f,sd in [(149,'_L'),(255,'_R'),(284,'_L'),(285,'_L')]:
 s.frame_set(f);dg=bpy.context.evaluated_depsgraph_get()
 skirt=T.FromObject(O['skirt_outline'],dg)
 def hit():return T.FromObject(ob,dg).overlap(skirt)
 print(f,len(hit()),np.mean([b.polygons[i].center[:] for i,j in hit()],0))
 w=B['Wrist'+sd];old=w.rotation_quaternion.copy()
 for axis in [(1,0,0),(0,1,0),(0,0,1)]:
  a=[]
  for r in [-36,-24,-15,-9,-5,5,9,15,24,36]:
   w.rotation_quaternion=old@Quaternion(Vector(axis),np.radians(r));bpy.context.view_layer.update()
   a.append(len(hit()))
  print(axis,a)
 w.rotation_quaternion=old;bpy.context.view_layer.update()
