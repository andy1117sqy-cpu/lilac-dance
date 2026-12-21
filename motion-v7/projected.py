import bpy,numpy as np
s=bpy.context.scene;B=s.objects['rig'].pose.bones
d=np.load('../motion-v6/base.npz');names=d['n'].tolist();P=np.load('../motion-v6/final.npz')['p'];M=np.load('../motion-v6/final.npz')['m'];a=[];b=[];cams=[]
for f in range(1,496):
 s.frame_set(f);cams.append(np.array(s.camera.matrix_world.inverted()));a.append([tuple(B[n].head) for n in names]);b.append([tuple(B[n].matrix.to_quaternion()) for n in names])
a=np.array(a);b=np.array(b)
np.savez('final.npz',p=a,m=b,c=cams)
F=np.loadtxt('../motion-v3/drawing-cuts.txt',dtype=int);T=np.load('../motion-v3/primary.npy')
K=np.round(F+(np.r_[F[1:],496]-F-1)*.39).astype(int)
for label,p,q in [('V6',P,M),('V7',a,b)]:
 print(label);p=np.einsum('tij,tnj->tni',np.array(cams)[:,:3,:3],p)
 w=q[:,[names.index(n) for n in ('Wrist_L','Wrist_R')]]
 flip=np.cumprod(np.where(np.sum(w[1:]*w[:-1],axis=2)<0,-1,1),axis=0);w[1:]*=flip[:,:,None]
 rot=np.degrees(2*np.arccos(np.clip((w[1:]*w[:-1]).sum(2),-1,1)))
 diff=np.linalg.norm(np.diff(w,n=2,axis=0),axis=2)
 print('wrist step p95 max',np.percentile(rot,[95,100]),'RMS second difference',np.sqrt(np.mean(diff**2)))
 print('hip heights',np.round(p[[452,454,455,456,460,469,494],names.index('Root_M'),2],4))
 for lo,hi in [(1,495),(216,244),(450,495)]:
  print(lo,hi)
  for j,n in [(4,'Wrist'),(8,'Knee'),(10,'Ankle')]:
   pivot='Shoulder' if j==4 else 'Hip'
   def pair(z):return p[K-1][:,[names.index(z+'_'+sd) for sd in 'LR']][:,:,[0,1]]*[1,-1]
   v=pair(n)-pair(pivot).mean(1,keepdims=True)
   x=T[:,5:17,:2];u=0 if j==4 else 6
   err=np.linalg.norm(v/.0043-(x[:,j:j+2]-x[:,u:u+2].mean(1,keepdims=True)),axis=2)
   mask=(T[:,5+j:7+j,2]>=3)&(K>=lo)[:,None]&(K<=hi)[:,None]
   print(n,mask.sum(),round(err[mask].mean(),2));print(np.round((v/.0043-(x[:,j:j+2]-x[:,u:u+2].mean(1,keepdims=True)))[mask].reshape(-1,2),1).tolist() if lo>1 else '')



