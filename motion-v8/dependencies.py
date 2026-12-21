import bpy
for prop in bpy.data.bl_rna.properties:
 if prop.type=='COLLECTION':
  for item in getattr(bpy.data,prop.identifier):
   if getattr(item,'library_weak_reference',None):print('weak',item.name,item.library_weak_reference.filepath)
print('images',[(a.name,bool(a.packed_file))for a in bpy.data.images if a.source=='FILE'],'libraries',list(bpy.data.libraries))
print('sounds',[(a.name,bool(a.packed_file))for a in bpy.data.sounds])
print('rig',bpy.context.scene.objects['rig'].animation_data.action.name)

