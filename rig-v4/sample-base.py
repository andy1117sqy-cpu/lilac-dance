import bpy,numpy as np
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.wm.fbx_import(filepath=bpy.path.abspath('//sample-maid.fbx') if False else __import__('os').path.abspath('sample-maid.fbx'))
for ob in bpy.context.scene.objects:
 if ob.type=='ARMATURE':
  print('rig',ob.name,len(ob.data.bones))
  for n in ob.data.bones:
   if n.name.endswith('_L') and 'Finger' not in n.name:print(n.name,n.parent.name,round(n.length,5))
 if ob.type=='MESH' and len(ob.vertex_groups)>10:
  print('mesh',ob.name,len(ob.data.vertices))
  for g in ob.vertex_groups:
   if g.name.endswith('_L') and 'Finger' not in g.name:
    q=[(v.index,e.weight,len(v.groups)) for v in ob.data.vertices for e in v.groups if e.group==g.index and e.weight>.001]
    if q:print(g.name,len(q),sum(n>1 for i,t,n in q),round(sum(t for i,t,n in q),1))
