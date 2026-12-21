import bpy
for o in bpy.context.scene.objects:
 if o.type=='ARMATURE':
  print(o.name,o.matrix_world)
  for b in o.data.bones:
   if not b.name.endswith('_R'): print(b.name,*[tuple(round(v,3) for v in o.matrix_world@p) for p in (b.head_local,b.tail_local)])
print([o.name for o in bpy.context.scene.objects if not o.hide_render and 'outline' not in o.name][:100])
print(bpy.context.scene.render.engine)
