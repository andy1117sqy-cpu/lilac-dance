import bpy,numpy as np
s=bpy.context.scene;O=s.objects
for n in ('skirt','skirt_outline','waistband','body'):
 o=O[n];m=o.data;v=np.array([tuple(p.co) for p in m.vertices])
 print(n,len(v),len(m.polygons),[(a.type,getattr(a,'thickness',0)) for a in o.modifiers],o.matrix_world, o.hide_render)
 if n.startswith('skirt'):
  print(np.round(v[:5],4),np.round(v[::240][:5],4))
  print([tuple(p.vertices) for p in m.polygons[:3]],'groups',list(o.vertex_groups.keys()),'z', np.unique(v[:,2].round(3),return_counts=True)[0][:50])
  print('minmax',v.min(0),v.max(0),'mats',list(m.materials.keys()))
 if n=='waistband':print(v.min(0),v.max(0),list(o.vertex_groups.keys()))
for f in [1,70,225,248,310,359,446,457,465,485]:
 s.frame_set(f);B=O['rig'].pose.bones;M=B['Root_M'].bone.matrix_local@B['Root_M'].matrix.inverted()
 print(f,[(n,tuple(round(v,3) for v in M@B[n].head)) for n in ('Hip_R','Knee_R','Knee_L','Ankle_R','Wrist_R')])
