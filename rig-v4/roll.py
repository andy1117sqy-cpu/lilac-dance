import numpy as np
from scipy.spatial.transform import Rotation as R
P=np.load('pose.npz');t=np.degrees(P['tw'])
angles={}
for side,j in (('_L',2),('_R',6)):
 def rot(n):return R.from_quat(P[n+side][:,[1,2,3,0]])
 ax=np.array([(.7 if j==2 else -.7),-.02,-.713]);ax/=np.linalg.norm(ax)
 wrist=rot('Wrist');elbow=rot('Elbow')
 base=wrist*R.from_rotvec(-np.radians(t[:,j,None])*ax)
 vel=np.degrees((base[:-1].inv()*base[1:]).as_rotvec())
 q=vel@ax
 # Choose which way to roll through an ambiguous palm, with a cost on world spin.
 A=np.arange(-166,167,2)
 delta=A[None,:]-A[:,None];dev=(A[None,:]-t[:,j,None]+180)%360-180
 err=(dev**2)*(1+99*np.exp(-((np.arange(495)-331)/3)**2))[:,None]+.38*np.maximum(0,abs(A)-130)**2
 cost=err[0];paths=[]
 for i,da in enumerate(q):
  world=delta+da
  tr=cost[:,None]+(world*.68)**2+np.maximum(abs(world)-29,0)**2*115+np.maximum(abs(delta)-46,0)**2*22
  paths.append(tr.argmin(0));cost=err[i+1]+tr.min(0)
 ix=[np.argmin(cost)]
 for path in paths[::-1]:ix.append(path[ix[-1]])
 out=A[ix[::-1]].astype(float)
 # Remove quantization in quiet passages and soften acceleration near fast rolls.
 same=abs(out-t[:,j])<=1.5;out[same]=t[same,j]
 for k in range(3):
  move=np.unwrap(out-t[:,j],period=360);initial=move.copy();w=np.clip(abs((move[1:-1]+180)%360-180)/20,0,.75)
  move[1:-1]+=w*(move[:-2]+move[2:]-2*move[1:-1])*.25
  out+=move-initial
 diff=out-t[:,j]
 final=wrist*R.from_rotvec(np.radians(diff[:,None])*ax)
 speed=np.degrees((final[:-1].inv()*final[1:]).magnitude())
 print(side,'worst',np.argmax(speed)+2,speed.max(), 'max roll step',abs(np.diff(out)).max(),'mean diff',np.abs((diff+180)%360-180).mean(),'near crossing',out[330:333])
 angles[side]=np.radians(out)
np.savez('smoothed.npz',**angles)
