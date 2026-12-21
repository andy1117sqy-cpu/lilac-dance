import bpy,math,os
from mathutils import Vector as V,Quaternion as Q
s=bpy.context.scene;B=s.objects['rig'].pose.bones
def ramp(a,b):
 u=max(0,min(1,(f-a)/(b-a)));return u*u*(3-2*u)
def span(a,b,c,d):return ramp(a,b)-ramp(c,d)
for f in range(1,496):
 s.frame_set(f)
 for sd,sg in [('_L',1),('_R',-1)]:
  power=span(53,56,78,81)+span(104,107,130,133)+span(290,293,298,301)+span(322,325,331,334)
  power+=span(388,392,429,433) if sg==-1 else span(404,409,428,432)
  if power:
   n=B['ThumbFinger1'+sd];R=n.bone.matrix_local.to_quaternion()
   q=Q(R.inverted()@V((-sg*.716,0,-.698)),math.radians(sg*power*19))@n.rotation_quaternion
   n.rotation_quaternion=q;n.keyframe_insert('rotation_quaternion',frame=f,group=n.name)
s.frame_set(1);bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('aligned.blend'),compress=True)
