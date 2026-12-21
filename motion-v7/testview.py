import bpy,os,numpy as np
s=bpy.context.scene;O=s.objects
Q=np.load('drape.npy')
s.render.resolution_percentage=48;s.eevee.taa_render_samples=4
for name in ('skirt','skirt_outline'):O[name].shape_key_clear()
for f in [219,224,231,242,244,453,455,457,459,464,470,495]:
 s.frame_set(f);p=Q[f-1];n=np.cross(np.gradient(p,axis=0),np.roll(p,-1,1)-np.roll(p,1,1));n/=np.maximum(np.linalg.norm(n,axis=2,keepdims=True),1e-9)
 for name,co in [('skirt',p),('skirt_outline',np.vstack([p+.0008*n,p-.003*n]))]:
  o=O[name];o.data.vertices.foreach_set('co',np.ascontiguousarray(co,'f').ravel());o.data.update()
 s.render.filepath=os.path.abspath('preview/%03d.png'%f);bpy.ops.render.render(write_still=True)

