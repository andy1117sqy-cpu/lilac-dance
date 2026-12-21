import bpy,numpy as np,os
s=bpy.context.scene;O=s.objects;body=O['body'];m=body.data
idx=len(m.materials);m.materials.append(bpy.data.materials['Cotton'])
for p in m.polygons:
 x,y,z=p.center
 if 1.119<z<1.334+.018*min(1,abs(x)/.075) and abs(x)<.104 and p.material_index==0:p.material_index=idx
# Spread the collar trim with the forward shoulder and keep the bow clear of the fold.
for o in O:
 if not o.name.startswith(('Folded bow','Bow knot','Ribbon tail','Point collar')):continue
 for v in o.data.vertices:
  x,y,z=v.co
  if o.name.startswith('Point collar'):v.co.y-=.004
  else:
   v.co.y-=.010*min(1,max(0,(z-1.19)/.075))
   if o.name.startswith('Folded bow'):v.co.z=1.288+(z-1.288)*1.18
 k=o.shape_key_add(name='Basis')
 key=o.shape_key_add(name='Crouch ease')
 for v in key.data:
  x,y,z=v.co
  t=min(1,max(0,-x/.03))*min(1,max(0,(z-1.19)/.065))
  v.co.y-=t*(.024 if o.name.startswith('Point collar')else .043)
  v.co.z+=t*.007
 for f,val in [(1,0),(450,0),(454,.25),(457,.9),(460,1),(495,1)]:
  key.value=val;key.keyframe_insert('value',frame=f)
s.frame_set(1);s.render.filepath='//fit-frames/'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('lilac-dragon-shorts-v7-fit.blend'),compress=True)
s.render.resolution_percentage=70;s.eevee.taa_render_samples=5
