import bpy,numpy as np
s=bpy.context.scene;B=s.objects['rig'].pose.bones
print('rig',[(n.name,n.parent.name if n.parent else '') for n in B if 'Finger' not in n.name])
print('scale',s.unit_settings.scale_length)
p=[];r=[];m=[];h=[]
for f in range(1,496):
 s.frame_set(f); p.append([tuple(n.head) for n in B]);r.append([tuple(n.rotation_quaternion) for n in B]);m.append([tuple(n.matrix.to_quaternion()) for n in B]);h.append(tuple(B['Main'].location))
np.savez('base.npz',p=p,r=r,m=m,h=h,n=B.keys())
for f in [207,215,218,221,224,231,237,242,244,248,439,450,453,456,458,462,470,495]:
 s.frame_set(f)
 print(f,*[(np.array(B[n].head)*100).round(1).tolist() for n in ['Root_M','Knee_R','Ankle_R','Knee_L','Ankle_L','Wrist_L','Wrist_R']])

