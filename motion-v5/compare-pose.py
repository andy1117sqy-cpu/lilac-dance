import bpy,numpy as np
s=bpy.context.scene;r=s.objects['rig'];B=r.pose.bones
F=np.loadtxt("../motion-v3/drawing-cuts.txt",dtype=int)
P=np.load("../motion-v3/primary.npy")
frames=np.round(F+(np.r_[F[1:],496]-F-1)*.39).astype(int)
a=[]
for f in frames:
 s.frame_set(int(f))
 mat=s.camera.matrix_world.inverted()@r.matrix_world
 a.append([tuple(mat@B[bone+'_'+side].head) for bone in ('Shoulder','Elbow','Wrist','Hip','Knee','Ankle') for side in 'LR'])
a=np.array(a)[:,:,:2]*[1,-1]
target=P[:,5:17,:2]*.0043
for j,name in [(2,'elbows'),(4,'wrists'),(8,'knees'),(10,'ankles')]:
 k=0 if j<6 else 6
 def delta(v):return v[:,j:j+2]-v[:,k:k+2].mean(1,keepdims=True)
 err=np.linalg.norm(delta(a)-delta(target),axis=-1)/.0043
 mask=(P[:,j+5:j+7,2]>=3)
 print(name,'sample size',mask.sum(),'px mean, median, p90',np.round([err[mask].mean(),*np.percentile(err[mask],[50,90])],2),'worst frames',frames[np.argsort((err*mask).max(axis=1))[-8:]])


