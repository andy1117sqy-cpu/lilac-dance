import bpy,numpy as np,os
s=bpy.context.scene;O=s.objects;B=O['rig'].pose.bones
# Preserve crown height without forcing the elbow through the hair.
names=[x+'_R' for x in ['Shoulder','Elbow','Forearm25','ElbowPart1','Forearm75','ForearmRoll','Wrist']]
keys={}
for f in range(19,39):
 s.frame_set(f);keys[f]={n:B[n].rotation_quaternion.copy() for n in names}
for f in range(21,38):
 u=(f-20)/18;v=min(1,(f-20)/5,(38-f)/5);v=v*v*(3-2*v)
 for n in names:
  a=keys[21][n].slerp(keys[37][n],u)
  q=keys[f][n].slerp(a,v)
  if q.dot(keys[f][n])<0:q.negate()
  B[n].rotation_quaternion=q;B[n].keyframe_insert('rotation_quaternion',frame=f,group=n)
s.frame_set(1);bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(bpy.data.filepath),compress=True)
