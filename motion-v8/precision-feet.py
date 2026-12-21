"""Read the saved action. Run from the lilac-dance directory in Blender background mode."""
import bpy, numpy as np, csv
from pathlib import Path
s=bpy.context.scene
o=s.objects['body']
out=Path('internal-production')
v=np.array([tuple(p.co) for p in o.data.vertices])
assert s.frame_start==1 and s.frame_end==495 and s.render.fps==30
m={}
for sd,sign in [('L',1),('R',-1)]:
 ids=np.where((v[:,0]*sign>0)&(v[:,2]<.009))[0]
 print(sd, len(ids),v[ids].min(0),v[ids].max(0))
 assert len(ids)>4
 m[sd]=ids
samples=[]
for f in range(1,496):
 s.frame_set(f)
 ev=o.evaluated_get(bpy.context.evaluated_depsgraph_get())
 co=np.empty(len(ev.data.vertices)*3,'f')
 ev.data.vertices.foreach_get('co',co)
 assert len(v)*3==len(co)
 mat=np.array(ev.matrix_world)
 pts=co.reshape((-1,3))@mat[:3,:3].T+mat[:3,3]
 row=[f,(f-1)/30]
 for sd,ids in m.items():
  p=pts[ids]
  row.extend([p[:,0].mean(),p[:,1].mean(),p[:,2].min()])
 row.append(s.objects['rig'].pose.bones['Root_M'].head.z)
 samples.append(row)
a=np.asarray(samples)
np.savetxt(out/'precision-feet.csv',a,delimiter=',',header='frame,seconds,L_x_m,L_y_m,L_min_z_m,R_x_m,R_y_m,R_min_z_m,hip_z_m',comments='',fmt='%.6f')
def spans(mask):
 edges=np.diff(np.r_[0,mask.astype(int),0])
 return list(zip((np.where(edges==1)[0]+1).tolist(),np.where(edges==-1)[0].tolist()))
print('Both soles over 10 mm:',spans((a[:,4]>.01)&(a[:,7]>.01)))
for i in [4,7]:print('min Z',i,a[:,i].min(),'raised',spans(a[:,i]>.01))
for start,end in [(1,51),(65,158),(169,214),(221,243),(246,264),(271,290),(291,330),(340,380),(403,433),(465,495)]:
 w=a[start-1:end]
 print(start,end,'max distance from first xy cm / max lowest z cm',[(round(float(np.linalg.norm(w[:,i:i+2]-w[0,i:i+2],axis=1).max()*100),2),round(float(w[:,i+2].max()*100),2)) for i in [2,5]],'hip excursion cm',round(float(np.ptp(w[:,-1])*100),1))






