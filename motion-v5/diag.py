import bpy,numpy as np
from mathutils.bvhtree import BVHTree as T
s=bpy.context.scene;O=s.objects;B=O['rig'].pose.bones;body=O['body'];p=body.data.polygons
def label(i):
 v=body.data.vertices[p[i].vertices[0]]
 return body.vertex_groups[max(v.groups,key=lambda e:e.weight).group].name
for f in [87,141,190,223,292,366,380,381,391,395,398,401,470]:
 s.frame_set(f);dg=bpy.context.evaluated_depsgraph_get()
 b=T.FromObject(body,dg);hits={(label(i),label(j)) for i,j in b.overlap(b) if abs(p[i].center.x)>.19 and ((abs(p[j].center.x)>.19 and p[i].center.x*p[j].center.x<0) or abs(p[j].center.x)<.109)}
 print(f,hits,'tip dist',np.round([(B['IndexFinger3_'+sd].tail-B['ThumbFinger3_'+sd].tail).length*1000 for sd in 'LR'],1))

