import bpy,numpy as np
s=bpy.context.scene;o=s.objects['body'];v=np.array([v.co[:] for v in o.data.vertices]);i,j=np.array([e.vertices[:] for e in o.data.edges]).T
r=np.linalg.norm(v[i]-v[j],axis=-1);x=(v[i]+v[j])/2;z=(abs(x[:,0])-.258)*.7-(x[:,2]-1.12)*.713
A=[]
for f in range(1,496):
 s.frame_set(f);ev=o.evaluated_get(bpy.context.evaluated_depsgraph_get())
 pts=np.empty(len(v)*3,'f');ev.data.vertices.foreach_get('co',pts);A.append(pts.reshape(-1,3))
a=np.array(A)
for region,lo,hi in [('elbow',-.055,.052),('wrist',.16,.221),('fingers',.23,.42)]:
 mask=(z>=lo)&(z<hi)&(abs(x[:,0])>.126)&(x[:,2]>.86)&(r>.002)
 ratios=np.linalg.norm(a[:,i[mask]]-a[:,j[mask]],axis=-1)/r[mask]
 print(region,mask.sum(),np.percentile(ratios,[0,50,99,100]),'peak frame',np.argmax(ratios.max(1))+1,'peak at chin',ratios[213:245].max())

