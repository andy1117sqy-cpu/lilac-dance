import bpy,os
from math import radians
from mathutils import Matrix,Vector
s=bpy.context.scene;cam=s.camera
s.render.resolution_percentage=39;s.eevee.taa_render_samples=4
s.render.image_settings.color_mode='RGB'
testcam=cam.copy();testcam.animation_data_clear();testcam.data=cam.data.copy();testcam.data.animation_data_clear()
s.collection.objects.link(testcam);testcam.data.ortho_scale=1.53
testcam.data.clip_start=.01
v='new' if 'motion-v7.blend' in bpy.data.filepath else 'old'
for f in (218,219,224,230,235,241,242,244,281,434,445,450,453,454,455,456,457,459,470,495):
 s.camera=cam;s.frame_set(f);target=bpy.data.objects['rig'].pose.bones['Root_M'].head.copy()
 target.z-=.135
 if f>=461:target.y-=.14
 for mode in ['oblique','straight','rear']:
  az=(-30 if f in [219,231,249,457,462,473] else 54) if mode=='oblique' else 155 if mode=='rear' else 0
  s.camera=testcam
  vec=Matrix.Rotation(radians(az),3,'Z')@Vector((0,-3,.51))
  testcam.location=target+vec;testcam.rotation_euler=(-vec).to_track_quat('-Z','Y').to_euler()
  s.render.filepath=os.path.abspath('checks/'+v+mode+'-%03d.png'%f);bpy.ops.render.render(write_still=True)




