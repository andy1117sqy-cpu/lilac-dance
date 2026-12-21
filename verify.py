import bpy,numpy as np
from mathutils import Vector
s=bpy.context.scene;B=bpy.data.objects['rig'].pose.bones
mins=[1,1,1,1];bad=[];jumps=[];last={};coll=[];ank=[]
for f in range(1,496):
 s.frame_set(f)
 c=s.camera;M=c.matrix_world.inverted()
 head=B['Head_M'].head+Vector((0,0,.09))
 for side in ['_L','_R']:
  for n in ['Elbow','Wrist','IndexFinger3','MiddleFinger3','PinkyFinger3','ThumbFinger3','Knee','Ankle']:
   b=B[n+side];v=b.tail
   if n=='Knee':ank.append(v.z)
   if n+side in last:
    jumps.append((round((v-last[n+side]).length,3),f,n+side))
   last[n+side]=v.copy()
   u=M@v/c.data.ortho_scale
   margins=[.3125+u.x,.3125-u.x,.5+u.y,.5-u.y]
   mins=[min(a,b) for a,b in zip(mins,margins)]
   if min(margins)<.019:bad.append((f,n+side))
   if 'Finger' in n and (head-v).length<.134:coll.append((f,n+side))
print('margins',mins,'bad',bad[:15],'coll',len(coll),coll[:20], 'jumps',sorted(jumps,reverse=True)[:10], 'ankles',min(ank),max(ank))
