import bpy,numpy as np
s=bpy.context.scene;O=s.objects;B=O['rig'].pose.bones
for n in B:
 if not n.name.endswith('_R') and 'Finger' not in n.name:print(n.name,n.parent and n.parent.name,np.round(n.bone.head_local,4),np.round(n.bone.tail_local,4),n.bone.use_deform)
for name in ('body','body_outline','blouse','hair','skirt'):
 ob=O[name];G=ob.vertex_groups
 w=np.array([[next((e.weight for e in v.groups if e.group==g.index),0) for g in G] for v in ob.data.vertices])
 print(name,len(w),len(G),np.bincount((w>.001).sum(1)),np.round(w.sum(1).min(),5),np.round(w.sum(1).max(),5),[(m.type,getattr(m,'use_deform_preserve_volume',None)) for m in ob.modifiers])
 print([(g.name,round(w[:,g.index].sum(),1)) for g in G if w[:,g.index].max()>.01 and not g.name.endswith('_R') and 'Finger' not in g.name])
 if name=='body':
  v=np.array([v.co for v in ob.data.vertices])
  for n in ['Shoulder','ShoulderPart1','Elbow','ElbowPart1','Wrist','Hip','HipPart1','Knee']:
   if n+'_L' not in G:continue
   a=w[:,G[n+'_L'].index];p=v[a>.001]
   if len(p):print(n,len(p),p.min(0).round(3),p.max(0).round(3))
  np.savez('body.npz',v=v,w=w,names=[g.name for g in G],edges=[e.vertices[:] for e in ob.data.edges])

