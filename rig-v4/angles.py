import bpy, numpy as np
from mathutils import Quaternion,Vector
B=bpy.data.objects['rig'].pose.bones; s=bpy.context.scene
def rot(n):return (B[n].matrix@B[n].bone.matrix_local.inverted()).to_quaternion()
def axis(n):return (B[n].bone.tail_local-B[n].bone.head_local).normalized()
def tw(q,a):
 x,y,z=q.axis
 return (np.arctan2(np.dot(a,[q.x,q.y,q.z]),q.w)*2+np.pi)%(2*np.pi)-np.pi
t=[];j=[]
for f in range(1,496):
 s.frame_set(f);row=[];rr={}
 for side in ('_L','_R'):
  for n,p,ref in [('Shoulder','Scapula','Shoulder'),('Elbow','Shoulder','Shoulder'),('Wrist','Elbow','Elbow'),('Hip','Root_M','Hip')]:
   r=rot(p+side if p!='Root_M' else p).inverted()@rot(n+side)
   row.append(tw(r,axis(ref+side)))
   rr[n+side]=tuple(rot(n+side))
 t.append(row);j.append(rr)
t=np.array(t)
for i,v in enumerate(t.T):
 print(i,np.round(np.percentile(np.degrees(v),[0,5,50,95,100])), 'flips',np.where(abs(np.diff(v))>np.pi)[0]+2,'unwrapped',np.degrees([np.unwrap(v).min(),np.unwrap(v).max()]).round())
np.savez('pose.npz',tw=t,**{n:np.array([r[n] for r in j]) for n in j[0]})
