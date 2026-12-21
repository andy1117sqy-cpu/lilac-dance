import bpy,numpy as np,collections
s=bpy.context.scene
for o in s.objects:
 if o.type!='MESH' or o.hide_render or 'outline' in o.name or o.name.startswith(('lace','rim','tongue')):continue
 print(o.name,len(o.data.vertices),[x.name for x in o.data.materials], 'parent',o.parent.name if o.parent else '',o.parent_bone,[(m.type,m.name) for m in o.modifiers],np.round(o.dimensions,2))
 if o.name not in ('body','blouse','sockL','bootL','waistband','collar'):continue
 v=np.array([v.co[:]for v in o.data.vertices])
 print('bounds',v.min(0),v.max(0),'material',collections.Counter(p.material_index for p in o.data.polygons))
 if o.name=='body':
  for i in range(len(o.data.materials)):
   f=[p.center[:] for p in o.data.polygons if p.material_index==i]
   if f:print(i,np.round(np.min(f,0),3),np.round(np.max(f,0),3))
  print('leg rings',np.unique(np.round(v[(v[:,0]>0)&(v[:,2]<1.10),2],3)))
 if o.name=='blouse':
  print('blouse rings',np.unique(np.round(v[:,2],3)))
for m in s.objects['blouse'].data.materials:
 print(m.name, [(n.name,n.type) for n in m.node_tree.nodes])
