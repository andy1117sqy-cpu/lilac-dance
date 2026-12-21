import bpy,numpy as np
s=bpy.context.scene;O=s.objects;B=O['rig'].pose.bones
def coords(m):
 a=np.empty(len(m.vertices)*3,'f');m.vertices.foreach_get('co',a);return a.reshape(-1,3)
def local(n):
 ob=O[n].evaluated_get(dg)
 return coords(ob.data)@mat[:3,:3].T+mat[:3,3]
v=coords(O['skirt'].data).reshape(26,240,3)
print('REST xy side,front,back, z')
print(np.round(v[:,60,0],3),np.round(v[:,0,1],3),np.round(v[:,120,1],3),np.round(v[:,0,2],3))
print('Pleat',np.round(np.linalg.norm(v[-1,:32,:2]-[0,-.02],axis=-1),3))
print('waist',np.round(coords(O['waistband'].data)[::24],3))
print('outline',[(np.abs(coords(O['skirt_outline'].data).reshape(2,26,240,3)[i]-v)).max() for i in range(2)])
verts=coords(O['body'].data)
arrays={n:[] for n in ['matrix','knees','body','waistband','base','hips','oldkeys']}
for f in range(1,496):
 s.frame_set(f);dg=bpy.context.evaluated_depsgraph_get()
 root=B['Root_M'];mat=np.array(root.bone.matrix_local@root.matrix.inverted())
 arrays['matrix'].append(np.linalg.inv(mat))
 arrays['knees'].append(np.array([list(B['Knee_'+sd].head)+[1] for sd in ['R','L']])@mat.T)
 arrays['hips'].append([list(B['Root_M'].head),list(B['Main'].head)])
 for n in ['body','waistband']:arrays[n].append(local(n))
 arrays['base'].append(local('skirt')[:6240].reshape(26,240,3))
 arrays['oldkeys'].append([k.value for k in O['skirt'].data.shape_keys.key_blocks])
print('keys',O['skirt'].data.shape_keys.key_blocks.keys())
print('matrix m',s.unit_settings.scale_length)
np.savez('measurements.npz',rest=v,verts=verts,**{k:np.array(a,'f') for k,a in arrays.items()})
