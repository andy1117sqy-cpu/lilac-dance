import bpy,os
from mathutils import Vector,Matrix
from math import radians
s=bpy.context.scene;O=s.objects;cam=s.camera;who='tailored' if 'shorts' in bpy.data.filepath else 'pleats'
for prop in bpy.data.bl_rna.properties:
 objects=getattr(bpy.data,prop.identifier,None)
 if prop.type!='COLLECTION':continue
 for ob in objects:
  if getattr(ob,'library_weak_reference',None):print('weak',ob.name,ob.library_weak_reference.filepath)
print('images',[(a.name,a.source,bool(a.packed_file))for a in bpy.data.images if a.source=='FILE'],'linked',list(bpy.data.libraries))
s.frame_set(470);t=O['rig'].pose.bones['Root_M'].head.copy();t.z+=.15;t.y-=.15
c=cam.copy();c.animation_data_clear();c.data=cam.data.copy();c.data.animation_data_clear()
s.collection.objects.link(c);s.camera=c;c.data.ortho_scale=1.69;c.data.clip_start=.01
s.render.resolution_percentage=33;s.eevee.taa_render_samples=4
for i in range(72):
 d=Matrix.Rotation(radians(i*5),3,'Z')@Vector((0,-3,.38))
 c.location=t+d;c.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=os.path.abspath('orbit/'+who+'-%03d.png'%i);bpy.ops.render.render(write_still=True)


