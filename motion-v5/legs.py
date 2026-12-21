exec(open('../clearance.py').read().split('for f in range')[0])
import numpy as np
for f in range(1,496):
 s.frame_set(f);dg=bpy.context.evaluated_depsgraph_get()
 b=T.FromObject(body,dg)
 pairs=[(i,j) for i,j in b.overlap(b) if i in L and j in R]
 if pairs:
  z=np.array([[body.data.polygons[i].center.z for i in pair]for pair in pairs])
  print('hit',f,len(pairs),round(z.min(),3),round(z.max(),3))

