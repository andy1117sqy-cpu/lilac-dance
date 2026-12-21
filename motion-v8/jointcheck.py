import bpy,numpy as np,collections
from mathutils.bvhtree import BVHTree as T
s=bpy.context.scene;o=s.objects['body'];B=s.objects['rig'].pose.bones
P=o.data.polygons
ids={}
for p in P:
 w=collections.Counter()
 for i in p.vertices:
  for g in o.data.vertices[i].groups:w[o.vertex_groups[g.group].name]+=g.weight
 n=w.most_common(1)[0][0]
 if 'Finger' in n or 'Wrist' in n: ids[p.index]=n
q=collections.defaultdict(list)
for f in [*range(165,176),*range(205,218),*range(389,432)]:
 s.frame_set(f); b=T.FromObject(o,bpy.context.evaluated_depsgraph_get())
 flags=set()
 for i,j in b.overlap(b):
  if j<=i or i not in ids or j not in ids:continue
  a,c=ids[i],ids[j]
  if a[:-3]==c[:-3] or set(P[i].vertices)&set(P[j].vertices):continue
  if ('Wrist' in a and '1' in c) or ('Wrist' in c and '1' in a):continue
  flags.add(tuple(sorted([a,c])))
 for h in flags:q[h].append(f)
 if f in [87,141,470]:
  sd='_R' if f==141 else '_L'
  print('tip bone endpoint distance mm',f,round(1000*(B['ThumbFinger3'+sd].tail-B['IndexFinger3'+sd].tail).length,3))
for k,v in sorted(q.items(),key=lambda p:-len(p[1]))[:16]:print(k,len(v),v[:6],v[-4:])
print('pairs',len(q))


