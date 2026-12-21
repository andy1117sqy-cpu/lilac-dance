import bpy,numpy as np,os
from pathlib import Path
s=bpy.context.scene;O=s.objects
Q=np.load('drape.npy');D=np.load('measurements.npz');rest=D['rest']
def normals(P):
 ns=np.cross(np.gradient(P,axis=1),np.roll(P,-1,2)-np.roll(P,1,2))
 return ns/np.maximum(np.linalg.norm(ns,axis=-1,keepdims=True),1e-8)
def coords(m):
 a=np.empty(len(m.vertices)*3,'f');m.vertices.foreach_get('co',a);return a.reshape(-1,3)
base=coords(O['skirt_outline'].data).reshape(2,26,240,3)
n0=normals(rest[None])[0]
N=normals(Q)
# Approximate offset along local normals to maintain graphic rim
print('offsets',np.percentile(((base-rest)*n0).sum(-1),[1,50,99],axis=(1,2)))
G=np.concatenate([Q,Q+.0008*N,Q-.003*N],axis=1).reshape(len(Q),-1)
mu=G.mean(0,dtype='d').astype('f');G-=mu
e,L=np.linalg.eigh((G@G.T).astype('d'))
# small basis of editable blend shapes with sampled coefficient curves
n=100
L=L[:,-n:][:,::-1].copy().astype('f')
shape=L.T@G
sc=np.abs(L).max(axis=0)
print('eig residual',np.max(abs(L@shape-G)),np.sqrt(np.mean((L@shape-G)**2)))
shape*=sc[:,None];L/=sc
for name,idx in [('skirt',0),('skirt_outline',1)]:
 ob=O[name];ob.shape_key_clear()
 cut=slice(0,18720) if idx==0 else slice(18720,None)
 orig=coords(ob.data).ravel()
 mean=mu[cut]
 root=ob.shape_key_add(name='Basis',from_mix=False)
 def add(label,v):
  k=ob.shape_key_add(name=label,from_mix=False);k.data.foreach_set('co',np.ascontiguousarray(v,'f'));k.slider_min=-1;return k
 mean_key=add('Fitted drape',mean);mean_key.value=1
 for j in range(n):
  k=add('Drape %02d'%(j+1),orig+shape[j,cut])
  for f,value in enumerate(L[:,j],1):
   k.value=float(value);k.keyframe_insert('value',frame=f)
 ob['Drape']='24 pleats | pinned to animated waistband | 30 fps baked Cloth transfer | channels paired with '+('skirt' if idx else 'skirt_outline')
O['skirt'].modifiers[0].use_even_offset=False
s.frame_set(1)
s.render.filepath='//frames/'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('lilac-dragon-motion-v7.blend'),compress=True)




