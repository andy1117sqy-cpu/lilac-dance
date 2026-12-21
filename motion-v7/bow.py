import bpy,os,numpy as np
s=bpy.context.scene;s.frame_set(470);O=s.objects
for o in O:
 if not o.name.startswith(('Folded bow','Bow knot','Ribbon tail')):continue
 mod=o.modifiers.get('Facings')
 if mod:mod.show_viewport=False
 key=o.data.shape_keys.key_blocks[-1];raw=np.array([p.co[:]for p in key.data])
 def put(p):
  key.data.foreach_set('co',np.ascontiguousarray(p,'f').ravel());o.data.update();o.update_tag()
 def read():
  dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg);return np.array([(e.matrix_world@v.co)[:]for v in e.data.vertices])
 base=read();g=[]
 for ax in np.eye(3):
  put(raw+ax*.01);g.append((read()-base)/.01)
 A=np.linalg.inv(np.stack(g,axis=2))
 v=np.array([p.co[:] for p in o.data.vertices]);x,y,z=v.T
 target=np.stack([.060+.87*x,.205*-1+.53*x,.623-.20*x+.84*(z-1.288)],1)
 if o.name.startswith('Bow knot'):
  target[:,1]+=-.007+.009*np.sin(np.arange(len(x))*np.pi/10)
 elif o.name.startswith('Folded bow'):
  u=np.arange(len(x))%12/11
  target[:,1]+=.004*np.sin(u*2*np.pi)
 else:
  t=np.clip((z-1.23)/.054,0,1);t=t*t*(3-2*t)
  target[:,1]+=.005
  target=base+(target-base)*t[:,None]
 put(raw+np.einsum('ijk,ik->ij',A,target-base))
 if mod:mod.show_viewport=True
s.frame_set(1);s.render.filepath='//tailored-frames/'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('lilac-dragon-shorts-v7-tailored.blend'),compress=True)
s.render.resolution_percentage=70;s.eevee.taa_render_samples=6
