import bpy,numpy as np
from mathutils.bvhtree import BVHTree as T
s=bpy.context.scene;O=s.objects;B=O['rig'].pose.bones
def xyz(n):return np.round(np.array(B[n].head,dtype=float)*100,1).tolist()
for f in [450,453,455,457,459,462,470,495]:
 s.frame_set(f);d=bpy.context.evaluated_depsgraph_get()
 tr=T.FromObject(O['body'],d);print(f,'collisions',len(tr.overlap(T.FromObject(O['skirt'],d))),*[xyz(n) for n in ['Shoulder_R','Elbow_R','Wrist_R','MiddleFinger3_R','Head_M']])

