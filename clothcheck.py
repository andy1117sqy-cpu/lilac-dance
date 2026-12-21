import bpy
from mathutils.bvhtree import BVHTree as Tree
s=bpy.context.scene
def tree(n):return Tree.FromObject(bpy.data.objects[n],bpy.context.evaluated_depsgraph_get())
out=[]
for f in range(1,496):
 s.frame_set(f);sk=tree('skirt');body=tree('body')
 ob=bpy.data.objects['body'].evaluated_get(bpy.context.evaluated_depsgraph_get())
 h=bpy.data.objects['rig'].pose.bones['Root_M'].head.z
 pairs=sk.overlap(body)
 hits=[ob.data.polygons[i].center for i in set(i for a,i in pairs)]
 hits=[v for v in hits if v.z<h-.048 or v.y<-.155]
 if hits:out.append((f,len(hits),tuple(round(x,2) for x in hits[0])))
print('intersections',len(out),sorted(out,key=lambda x:-x[1])[:10])
open('cloth.txt','w').write(str(out))
