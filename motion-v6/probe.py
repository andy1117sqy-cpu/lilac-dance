import bpy,numpy as np
from mathutils.bvhtree import BVHTree as T
s=bpy.context.scene;O=s.objects;B=O['rig'].pose.bones
d=np.load('measurements.npz');v=d['verts'];P=d['body'];M=d['matrix']
bp=[tuple(p.vertices) for p in O['body'].data.polygons];cent=np.array([v[list(p)].mean(0) for p in bp])
L={i for i,c in enumerate(cent) if 0<c[0]<.26 and c[2]<.81};R={i for i,c in enumerate(cent) if -.26<c[0]<0 and c[2]<.81}
m=[];leg=[];low=[]
for i,a in enumerate(P):
 s.frame_set(i+1);b=T.FromPolygons(a.tolist(),bp)
 if any(j in L and k in R for j,k in b.overlap(b)):leg.append(i+1)
 w=a@M[i,:3,:3].T+M[i,:3,3]
 low.append(w[:,2].min())
 m.append([tuple(B[n].head) for n in ('Root_M','Knee_R','Ankle_R','Knee_L','Ankle_L','Wrist_R','Wrist_L','Head_M')])
 if (215<=i+1<=246 or i+1>=450) and (i+1 in (219,224,230,237,241,242,243,244,470) or 450<=i+1<=461):
  print(i+1,'minZ',round(1000*low[-1],2),np.round(np.array(m[-1])[[0,1,2,3,5]][:,[0,2]]*100,1).tolist())
print('leg',leg,'floor min',min(low),'negative',np.where(np.array(low)<0)[0]+1)
np.save('joints.npy',m)
