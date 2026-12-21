import bpy,numpy as np,os
from mathutils.bvhtree import BVHTree as T
from collections import defaultdict
s=bpy.context.scene;O=s.objects;D=np.load('measurements.npz');rest=D['rest']
target=np.load('drape.npy') if 'motion-v6.blend' in bpy.data.filepath else None
def geo(name):
 ob=O[name].evaluated_get(dg);m=ob.data
 a=np.empty(len(m.vertices)*3,'f');m.vertices.foreach_get('co',a)
 return a.reshape(-1,3)
def tree(n):return T.FromObject(O[n],dg)
def pairs(t,b):return len(t.overlap(b))
def strand(q):return np.linalg.norm(np.diff(q,axis=-3),axis=-1).sum(-2)
def report(n,a):
 print(n,np.round(np.percentile(a,[0,50,95,99,100]),5))
def snap():
 vals=[]
 for pb in O['rig'].pose.bones:vals.extend(np.array(pb.matrix).ravel())
 for ob in s.objects:
  if ob.type in ('CAMERA','LIGHT'):
   vals.extend(np.array(ob.matrix_world).ravel())
   if ob.type=='CAMERA':vals.extend([ob.data.ortho_scale,ob.data.lens])
   else:vals.extend([ob.data.energy,*ob.data.color])
  if ob.name not in ('skirt','skirt_outline') and ob.type=='MESH' and ob.data.shape_keys:
   vals.extend([k.value for k in ob.data.shape_keys.key_blocks])
 return vals
initial='motion-v6.blend' not in bpy.data.filepath
sigs=[];waist=[];contacts=defaultdict(list);sims=[];floor=[];tolerance=[]
for f in range(1,496):
 s.frame_set(f);sigs.append(snap())
 if initial:continue
 dg=bpy.context.evaluated_depsgraph_get()
 rm=O['rig'].pose.bones['Root_M'];m=np.array(rm.bone.matrix_local@rm.matrix.inverted())
 b=tree('body');c=tree('skirt');o=tree('skirt_outline')
 for n,t in [('skirt',c),('outline',o)]:
  issues=t.overlap(b)
  if issues:contacts[n].append((f,len(issues),issues[0]))
 for name in ('bootL','bootR','sockL','sockR','tongueL','tongueR'):
  if pairs(c,tree(name)):contacts[name].append(f)
 base=geo('skirt');band=geo('waistband')[96:192]
 floor.append(min(base[:,2].min(),geo('skirt_outline')[:,2].min()))
 ring=base[:240]
 g=np.arange(240)*.4
 p=np.stack([np.interp(g,np.arange(96),band[:,j],period=96) for j in range(3)],axis=-1)
 waist.append(np.linalg.norm(ring-p,axis=1))
 pts=(base[:6240]@m[:3,:3].T+m[:3,3]).reshape(26,240,3)
 sims.append(pts)
 # Non-adjacent panel self-contacts on the single cloth mid-surface.
 if f==1:
  fs=[tuple(p.vertices) for p in O['skirt'].data.polygons]
  sets=[set(p) for p in fs]
 k=T.FromPolygons(pts.reshape(-1,3).tolist(),fs)
 collisions=[(i,j) for i,j in k.overlap(k) if i<j and not sets[i].intersection(sets[j])]
 if collisions:contacts['self'].append((f,len(collisions),collisions[0]))
if initial:
 np.save('original-motion.npy',sigs)
else:
 a=np.array(sims);np.save('verified.npy',a)
 diff=abs(np.array(sigs)-np.load('original-motion.npy')); print('Pre-correction delta',diff[:445].max(),'Drape delta',np.max(abs(a[:445]-np.load('first-export/verified.npy')[:445])));print('Changed bones',[(pb.name,round(float(diff[:,16*i:16*(i+1)].max()),6)) for i,pb in enumerate(O['rig'].pose.bones) if diff[:,16*i:16*(i+1)].max()>1e-6]);print('Camera, lighting and face delta',diff[:,16*len(O['rig'].pose.bones):].max())
 print('collision counts',[(k,len(v),v[:5]) for k,v in contacts.items()])
 open('contacts.txt','w').write(str(dict(contacts)))
 report('waist distance mm',np.array(waist)*1000);report('floor clearance cm',np.array(floor)*100)
 report('bake error mm',np.linalg.norm(a-target,axis=3)*1000)
 for name,q in [('original',D['base']),('v2',a)]:
  print(name)
  report('strand ratio',strand(q)/strand(rest))
  report('hem circumference m',np.linalg.norm(np.roll(q[:,-1],1,1)-q[:,-1],axis=-1).sum(1))
  report('frame displacement cm',np.linalg.norm(np.diff(q[:,-1],axis=0),axis=-1)*100)
  report('second difference cm',np.linalg.norm(np.diff(q[:,-1],n=2,axis=0),axis=-1)*100)
  report('last 15 hem step mm',np.linalg.norm(np.diff(q[-15:,-1],axis=0),axis=-1)*1000)
  print('peak change frame',np.unravel_index(np.linalg.norm(np.diff(q[:,-1],axis=0),axis=-1).argmax(),(494,240))[0]+2)
 print('audio',[(o.name, bool(o.packed_file)) for o in bpy.data.sounds])



