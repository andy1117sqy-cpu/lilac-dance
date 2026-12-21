import bpy,numpy as np,os,time,sys
s=bpy.context.scene
s.render.fps=30;s.frame_start=1;s.frame_end=511
t0=time.perf_counter()
for ob in list(s.objects):s.collection.objects.unlink(ob) if ob.name in s.collection.objects else ob.users_collection[0].objects.unlink(ob)
D=np.load('../motion-v6/measurements.npz')
M=D['matrix'];d=np.load('../motion-v6/final.npz');N=np.load('../motion-v6/base.npz')['n'].tolist();P=d['p']
def unit(v):return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-10)
def mesh(n,v,fs):
 m=bpy.data.meshes.new(n);m.from_pydata(v.reshape(-1,3).tolist(),[],fs);m.update()
 o=bpy.data.objects.new(n,m);s.collection.objects.link(o);return o
def animate(o,a,rank):
 # Animated pin/guide surface stored as editable action and shape keys.
 g=a.astype('f').reshape(len(a),-1)
 orig=g[0].copy();g-=orig
 eig,L=np.linalg.eigh((g@g.T).astype(float))
 L=L[:,-rank:][:,::-1].astype('f')
 w=L.T@g;sc=abs(L).max(0);w*=sc[:,None];L/=sc
 print(o.name,'max guide error',abs(L@w-g).max(),flush=True)
 o.shape_key_add(name="Basis",from_mix=False)
 for j in range(rank):
  k=o.shape_key_add(name='Guide %02d'%(j+1),from_mix=False)
  k.data.foreach_set('co',np.ascontiguousarray(orig+w[j],'f'));k.slider_min=-1
  k.value=0;k.keyframe_insert('value',frame=1)
  for f,v in enumerate(L[:,j],17):
   k.value=float(v);k.keyframe_insert('value',frame=f)
def quad(count,rows):
 return [(r*count+j,(r+1)*count+j,(r+1)*count+(j+1)%count,r*count+(j+1)%count) for r in range(rows-1) for j in range(count)]
def collider(o):
 o.modifiers.new("Collision","COLLISION");o.collision.thickness_outer=.004;o.collision.thickness_inner=.003;o.collision.cloth_friction=4
def capsule(n,a,b,r1,r2):
 n0=12;t=np.arange(n0)*2*np.pi/n0
 w=unit(b-a);x=unit(np.cross(w,[1,0,0]));y=np.cross(w,x)
 ring=x[:,None]*np.cos(t)[None,:,None]+y[:,None]*np.sin(t)[None,:,None]
 seq=[]
 for center,rad,fac,dh in [(a,r1,.06,-1),(a,r1,.72,-.7),(a,r1,1,0),((a+b)/2,(r1+r2)/2,1,0),(b,r2,1,0),(b,r2,.72,.7),(b,r2,.06,1)]:
  seq.append((center+rad*dh*w)[:,None]+fac*rad*ring)
 v=np.stack(seq,axis=1)
 o=mesh(n,v[0],[f[::-1] for f in quad(n0,len(seq))]+[tuple(reversed(range(n0))),tuple(range(n0*6,n0*7))])
 animate(o,v,12);collider(o)
for sd in ['_L','_R']:
 a,b,c,e=[P[:,N.index(n+sd)] for n in ('Hip','Knee','Ankle','Toes')]
 capsule('Thigh'+sd,a+(b-a)*.13,b,.072,.047)
 capsule('Shin'+sd,b,c,.046,.035)
 capsule('Foot'+sd,c,e,.047,.039)
floor=mesh('Floor',np.array([[-4,-4,0],[4,-4,0],[4,4,0],[-4,4,0]]),[(0,1,2,3)]);collider(floor)
# Seamless 80 x 14 proxy. Reduce pleat depth before dynamics, restore the fine pleats on transfer.
A=np.load('../motion-v6/verified.npy')
avg=sum(np.roll(A,k,axis=2) for k in range(-4,5))/9
rows=np.r_[np.arange(0,25,2),25]
V=(.78*avg+.22*A)[:,rows,::3].astype(float)
world=np.einsum('fij,frkj->frki',M[:,:3,:3],V)+M[:,None,None,:3,3]
np.save('guide.npy',V)
o=mesh('Silk | solver cage',world[0],quad(80,len(rows)));animate(o,world,66)
g=o.vertex_groups.new(name="Waist and guide falloff")
for i,r in enumerate(rows):
 u=r/25
 weight=np.interp(u,[0,.08,.24,.48,.72,.91,1],[1,1,.87,.66,.48,.28,.12])
 g.add(list(range(i*80,(i+1)*80)),float(weight),'REPLACE')
mod=o.modifiers.new('Cloth | animated rest and pinned waist','CLOTH')
cfg=mod.settings;cfg.quality=8;cfg.mass=.19;cfg.air_damping=3.0
cfg.vertex_group_mass=g.name;cfg.pin_stiffness=1.;cfg.use_dynamic_mesh=True
cfg.bending_model='ANGULAR';cfg.tension_stiffness=32;cfg.compression_stiffness=29;cfg.shear_stiffness=16;cfg.bending_stiffness=.22
cfg.tension_damping=6;cfg.compression_damping=6;cfg.shear_damping=5;cfg.bending_damping=.6
coll=mod.collision_settings;coll.use_collision=True;coll.collision_quality=3;coll.distance_min=.005;coll.use_self_collision=True;coll.self_distance_min=.004;coll.self_friction=4
mod.point_cache.frame_start=1;mod.point_cache.frame_end=511
s.frame_set(1);bpy.context.view_layer.objects.active=o;o.select_set(True)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('lilac-dragon-cloth-solver-v7.blend'),compress=True)
print('solver start',time.perf_counter()-t0,flush=True)
out=[]
for f in range(1,512):
 s.frame_set(f);ev=o.evaluated_get(bpy.context.evaluated_depsgraph_get())
 pts=np.empty(80*len(rows)*3,'f');ev.data.vertices.foreach_get('co',pts)
 q=pts.reshape(len(rows),80,3)
 i=max(f-17,0)
 q=(q-M[i,:3,3])@M[i,:3,:3]
 if not np.isfinite(q).all():raise RuntimeError('diverged')
 if f>=17:out.append(q)
 if f%25==0 or f in (1,17,18,19,20,240,471,511):
  dx=np.linalg.norm(q-V[i],axis=2)
  print(f,'time',round(time.perf_counter()-t0,1),'waist',round(dx[0].max(),5),'hem p50 p95 max',np.percentile(dx[-1],[50,95,100]).round(4),'z',round(q[-1,:,2].min(),3),flush=True)
  if len(out):np.save('cloth.npy',np.array(out))
print('complete',len(out),flush=True)
