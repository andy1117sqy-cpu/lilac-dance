import bpy,numpy as np,collections,json
from mathutils.bvhtree import BVHTree as T
s=bpy.context.scene;o=s.objects['body'];k=s.objects['skirt']
for entry in json.load(open('v7-garment.json'))['failures']:
 f=entry['frame'];s.frame_set(f);dg=bpy.context.evaluated_depsgraph_get()
 b=o.evaluated_get(dg);g=k.evaluated_get(dg);tree=T.FromObject(k,dg);body=T.FromObject(o,dg)
 labels=collections.Counter();dist=[];outside=0
 for v in b.data.vertices:
  p=g.matrix_world.inverted()@b.matrix_world@v.co;n=(g.matrix_world.inverted().to_3x3()@b.matrix_world.to_3x3().inverted().transposed()@v.normal).normalized()
  d=[tree.ray_cast(p,vec,.1)[3] for vec in (n,-n)]
  if (d[1]!=None and (d[0]==None or d[1]<d[0])) or (d[0]!=None and d[0]<.0005):
   closest=tree.find_nearest(p)
   dist.append(closest[3])
   labels[o.vertex_groups[max(v.groups,key=lambda e:e.weight).group].name]+=1
 print(f,'flags',len(dist),'skill',entry['poke_verts'],'closest mm',round(min(dist)*1000,3) if dist else None,'triangle intersections',len(body.overlap(tree)),dict(labels))


