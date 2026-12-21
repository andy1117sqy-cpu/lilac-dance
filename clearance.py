import bpy,collections
from mathutils.bvhtree import BVHTree as T
s=bpy.context.scene
body=s.objects['body'];B=s.objects['rig'].pose.bones
arms={p.index for p in body.data.polygons if abs(p.center.x)>.19}
legs={p.index for p in body.data.polygons if p.center.z<.81 and abs(p.center.x)<.26}
L={i for i in legs if body.data.polygons[i].center.x>0};R=legs-L
records=collections.defaultdict(list)
bounds=[];gaps=[]
for f in range(1,496):
 s.frame_set(f);dg=bpy.context.evaluated_depsgraph_get()
 b=T.FromObject(body,dg)
 if any(i in L and j in R for i,j in b.overlap(b)):records['leg-leg'].append(f)
 for n in ('face','horn1','horn-1'):
  if any(i in arms for i,j in b.overlap(T.FromObject(s.objects[n],dg))):records[n].append(f)
 mat=s.camera.matrix_world.inverted()
 for sd in ['_L','_R']:
  for finger in ['Index','Middle','Pinky','Ring','Thumb']:
   for joint in range(1,4):
    p=mat@B[finger+'Finger'+str(joint)+sd].tail/s.camera.data.ortho_scale
    bounds.append((round(min(.3125-abs(p.x),.5-abs(p.y))*1728,1),f))
  gaps.append((round((B['Wrist'+sd].head-B['Elbow'+sd].tail).length,5),f))
print('min finger margin px',min(bounds),'max wrist gap in m',max(gaps))
for n,a in records.items():print(n,len(a),a[:20])
print('contacts',len(records))
