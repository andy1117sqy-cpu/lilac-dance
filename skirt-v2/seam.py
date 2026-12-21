import bpy,numpy as np
from mathutils.bvhtree import BVHTree as T
s=bpy.context.scene;O=s.objects
shoes=[o for o in O if o.name.startswith(('lace','rim','boot','sock','tongue')) and 'outline' not in o.name and not o.hide_render]
print('footwear',len(shoes))
seam=[];shoe=[];hits=[]
for f in range(1,496):
 s.frame_set(f);dg=bpy.context.evaluated_depsgraph_get()
 belt=T.FromObject(O['waistband'],dg)
 cloth=O['skirt'].evaluated_get(dg)
 seam.append([belt.find_nearest(v.co)[3] for v in cloth.data.vertices[:240]])
 k=T.FromObject(O['skirt'],dg)
 minz=min(v.co.z for v in cloth.data.vertices)
 for o in shoes:
  ev=o.evaluated_get(dg)
  if max(v[2] for v in ev.bound_box)<minz-.005:continue
  if k.overlap(T.FromObject(o,dg)):shoe.append((f,o.name))
  if T.FromObject(O['skirt_outline'],dg).overlap(T.FromObject(o,dg)):hits.append((f,o.name))
print('nearest waistband surface mm',np.percentile(np.array(seam)*1000,[0,50,99,100]))
print('footwear hits solid and outline',len(shoe),len(hits),shoe[:3],hits[:3])

