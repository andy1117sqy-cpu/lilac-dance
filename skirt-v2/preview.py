import bpy
from math import radians
from mathutils import Vector,Matrix
s=bpy.context.scene;cam=s.camera
s.render.resolution_percentage=32;s.eevee.taa_render_samples=4
s.render.image_settings.color_mode='RGB'
def render(name):
 s.render.filepath='//'+name+'.png';bpy.ops.render.render(write_still=True)
for f in (1,70,219,231,248,313,359,375,432,446,457,463,477,495):
 s.frame_set(f);render('preview/front-%03d'%f)
 if f in (1,70,219,231,248,313,375,446,457,463,477,495):
  target=bpy.data.objects['rig'].pose.bones['Root_M'].head.copy()
  target.z-=.14
  # rotate view only in temporary unsaved instance
  cam.matrix_world=Matrix.Translation(target)@Matrix.Rotation(radians(-58 if f in [219,231,463,477] else 48),4,'Z')@Matrix.Translation(-target)@cam.matrix_world
  render('preview/side-%03d'%f)
  cam.rotation_euler=(radians(84),0,0)

