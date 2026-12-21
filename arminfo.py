import bpy,collections
from mathutils.bvhtree import BVHTree
s=bpy.context.scene
body=s.objects['body'];hair=s.objects['hair']
print('Audio',[(a.name,bool(a.packed_file)) for a in bpy.data.sounds])
print('render',s.frame_start,s.frame_end,s.render.fps)
arms=set(p.index for p in body.data.polygons if abs(p.center.x)>.19)
hands=set(p.index for p in body.data.polygons if abs(p.center.x)>.39)
torso=set(p.index for p in body.data.polygons if abs(p.center.x)<.109)
records=collections.defaultdict(list);heights=[]
for f in [252,295,325,368,374]:
 s.frame_set(f);dg=bpy.context.evaluated_depsgraph_get()
 b=BVHTree.FromObject(body,dg);h=BVHTree.FromObject(hair,dg)
 a=set(i for i,j in b.overlap(h))
 for key,faces in [('hand-hair',hands),('arm-hair',arms-hands)]:
  if a&faces:records[key].append((f,len(a&faces)))
 v=set(i for i,j in b.overlap(b) if i in arms and j in torso)
 if v:print(f,[(i,j, str(body.data.polygons[i].center),str(body.data.polygons[j].center)) for i,j in b.overlap(b) if i in arms and j in torso]);records['arm-body'].append((f,len(v)))
 heights.append(s.objects['rig'].pose.bones['Root_M'].head.z)
print('hip peaks between 0 and 5s',sum(heights[i-1]<heights[i]>heights[i+1] for i in range(1,3)))
for k,v in records.items():print(k,len(v),sorted(v,key=lambda a:-a[1])[:10])
open('arminfo.txt','w').write(str(dict(records)))

