import bpy,numpy as np
s=bpy.context.scene;O=s.objects;rig=O['rig'];ob=O['body'];m=ob.data
m.calc_loop_triangles()
w=np.zeros((len(m.vertices),len(ob.vertex_groups)))
for v in m.vertices:
 for g in v.groups:w[v.index,g.group]=g.weight
B=rig.data.bones
np.savez('mapping.npz',w=w,names=[g.name for g in ob.vertex_groups],tri=[t.vertices[:] for t in m.loop_triangles],start=B['Elbow_L'].head_local,end=B['Wrist_L'].head_local)
for label in ['Forearm25','ElbowPart1','Forearm75','ForearmRoll']:
 print(label,[(sd,int((w[:,ob.vertex_groups[label+sd].index]>.001).sum())) for sd in ['_L','_R']])
print('armature',len(B),len([b for b in B if b.use_deform]),'frames',s.frame_start,s.frame_end,'packed',[(p.name, bool(p.packed_file)) for p in bpy.data.sounds])

