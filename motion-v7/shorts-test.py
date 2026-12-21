import bpy,numpy as np,collections
from mathutils.bvhtree import BVHTree as T
s=bpy.context.scene;O=s.objects;rig=O['rig'];body=O['body'];B=rig.pose.bones
def weights(ob):
 W=np.zeros((len(ob.data.vertices),len(B)))
 for v in ob.data.vertices:
  for e in v.groups:W[v.index,B.find(ob.vertex_groups[e.group].name)]=e.weight
 return W
W=weights(body);print('bones',len(B),'influences',np.bincount((W>.001).sum(1)),'max norm error',abs(W.sum(1)-1).max(),'outline diff',abs(W-weights(O['body_outline'])).max())
print('sound',[(o.name,bool(o.packed_file)) for o in bpy.data.sounds])
p=body.data.polygons;arm={q.index for q in p if abs(q.center.x)>.19};torso={q.index for q in p if abs(q.center.x)<.109}
errors=collections.defaultdict(list);margins=[];prev={};jumps=collections.defaultdict(list);maxroll=[];gap=[]
for f in range(1,496):
 s.frame_set(f);dg=bpy.context.evaluated_depsgraph_get();cam=s.camera
 b=T.FromObject(body,dg)
 for n in ['hair','blouse','face','horn1','horn-1','High rise yoke','waistband','Neck band','Bow knot','Folded bow','Folded bow.001','Ribbon tail','Ribbon tail.001','Point collar','Point collar.001']:
  q=b.overlap(T.FromObject(O[n],dg))
  if any(i in arm or n.startswith('skirt') for i,j in q):errors[n].append(f)
 for i,j in b.overlap(b):
  if i in arm and ((j in arm and p[i].center.x*p[j].center.x<0) or j in torso):errors['arm'].append(f);break
 mat=cam.matrix_world.inverted()
 for sd in ['_L','_R']:
  gap.append((B['Wrist'+sd].head-B['Elbow'+sd].tail).length)
  for n in ['Index','Middle','Ring','Pinky','Thumb']:
   pt=mat@B[n+'Finger3'+sd].tail/cam.data.ortho_scale
   margins.append(min(.3125-abs(pt.x),.50-abs(pt.y))*1728)
  for n in ['Wrist','ForearmRoll','ElbowPart1','Elbow','Shoulder']:
   q=B[n+sd].matrix.to_quaternion()
   if n+sd in prev:
    angle=np.degrees(q.rotation_difference(prev[n+sd]).angle);jumps[n].append((min(angle,360-angle),f))
   prev[n+sd]=q
print('contacts',dict(errors))
print('margin',min(margins),'wrist gap',max(gap))
print('max angular steps',[(n,round(max(a)[0],1),max(a)[1]) for n,a in jumps.items()])


