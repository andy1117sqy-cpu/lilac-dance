import bpy,numpy as np
s=bpy.context.scene;B=s.objects['rig'].pose.bones;q=[]
for f in range(1,496):
 s.frame_set(f);c=s.camera;mat=c.matrix_world.inverted()
 q.append([[(mat@B[n+'_'+side].head)[:2] for n in ('Wrist','IndexFinger1','MiddleFinger2','PinkyFinger3','ThumbFinger3','IndexFinger3')] for side in 'LR'])
 q[-1]=np.array(q[-1])*[1728,-1728]/c.data.ortho_scale+[540,864]
np.save("focus"+("4" if 'v4.blend' in bpy.data.filepath else "5")+".npy",q)

