import bpy
from mathutils.bvhtree import BVHTree as Tree
s=bpy.context.scene
def tree(n):return Tree.FromObject(bpy.data.objects[n],bpy.context.evaluated_depsgraph_get())
out=[]
for f in [59,63,99,123,145,248,290,404,434,463,485]:
 s.frame_set(f);sk=tree('skirt');body=tree('body')
 ob=bpy.data.objects['body'].evaluated_get(bpy.context.evaluated_depsgraph_get())
 h=bpy.data.objects['rig'].pose.bones['Root_M'].head.z
 pairs=sk.overlap(body)
 hits=[ob.data.polygons[i].center for i in set(i for a,i in pairs)]
 hits=[v for v in hits if v.z<h-.048 or v.y<-.155]
 if hits:print(f, [[round(v,3) for v in ob.data.polygons[i].center]+[round(bpy.data.objects['body'].data.polygons[i].center.z,2)] for i in sorted(set(i for a,i in pairs))[::max(1,len(set(i for a,i in pairs))//4)]]);out.append((f,len(hits),tuple(round(x,2) for x in hits[0])))
print('intersections',len(out),sorted(out,key=lambda x:-x[1])[:10])
open('sample.txt','w').write(str(out))

