exec(open('build.py').read().split('base=coords')[0])
rig=O['rig'];B=rig.pose.bones
from mathutils import Quaternion as Quat
start=447
if 'try.blend' in bpy.data.filepath:
 q=[]
 for f in range(start,496):
  s.frame_set(f);q.append([tuple(B[n].rotation_quaternion) for n in ('Hip_L','Knee_L','Ankle_L')])
 np.save("knee.npy",q)
else:
 for f,row in enumerate(np.load("knee.npy"),start):
  if f<455:continue
  for n,q in zip(('Hip_L','Knee_L','Ankle_L'),row):
   b=B[n];b.rotation_quaternion=Quat(q);b.keyframe_insert("rotation_quaternion",frame=f,group=n)
 old=np.load('first-export/drape.npy')
 def shell(x):
  p=x[start-1:];N=normals(p)
  return np.concatenate([p,p+.0008*N,p-.003*N],axis=1).reshape(len(p),-1)
 print("pre-landing drape max difference",np.max(abs(old[:start-1]-Q[:start-1])))
 assert np.max(abs(old[:start-1]-Q[:start-1]))<.00001
 G=shell(Q)-shell(old)
 e,L=np.linalg.eigh((G@G.T).astype('d'));L=L[:,-15:].astype('f')
 shape=L.T@G;sc=np.abs(L).max(axis=0)
 print("residual",np.max(abs(G-L@shape)));shape*=sc[:,None];L/=sc
 for i,n in enumerate(['skirt','skirt_outline']):
  o=O[n];base=coords(o.data).ravel();cut=slice(0,18720) if not i else slice(18720,None)
  for j in range(len(shape)):
   k=o.shape_key_add(name='Knee contact %02d'%(j+1),from_mix=False)
   k.data.foreach_set('co',np.ascontiguousarray(base+shape[j,cut],'f'));k.slider_min=-1
   k.value=0;k.keyframe_insert('value',frame=start-1)
   for f,w in enumerate(L[:,j],start):
    k.value=float(w);k.keyframe_insert('value',frame=f)
 s.frame_set(1)
 bpy.context.preferences.filepaths.save_version=0
 bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('grounded.blend'),compress=True)
