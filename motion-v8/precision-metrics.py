import numpy as np
for ver in ['v7','precision']:
 d=np.load(ver+'.npz');n=d['n'].tolist();p=d['p'];m=d['m'];cam=d['c']
 print(ver)
 for key in ('Shoulder','Wrist','Elbow','ForearmRoll','Knee','Hip','Ankle'):
  q=m[:,[n.index(key+'_'+sd) for sd in 'LR']]
  v=np.degrees(2*np.arccos(np.clip(abs((q[1:]*q[:-1]).sum(2)),0,1)))
  x=np.linalg.norm(np.diff(p[:,[n.index(key+'_'+sd) for sd in 'LR']],n=2,axis=0),axis=-1)*1000
  print(key,'angle p95 max',np.percentile(v,[95,100]).round(2),np.argmax(v.max(1))+2,'p95/max acceleration',np.percentile(x,[95,100]).round(2))
 F=np.loadtxt('../motion-v3/drawing-cuts.txt',dtype=int);T=np.load('../motion-v3/primary.npy')
 K=np.round(F+(np.r_[F[1:],496]-F-1)*.39).astype(int)
 p=np.einsum('tij,tnj->tni',cam[:,:3,:3],p)
 for lo,hi in [(1,495),(216,244),(450,495),(455,495)]:
  print(lo,hi,end=' ')
  for j,key in [(2,'Elbow'),(4,'Wrist'),(8,'Knee'),(10,'Ankle')]:
   def pair(z):return p[K-1][:,[n.index(z+'_'+sd) for sd in 'LR']][:,:,[0,1]]*[1,-1]
   v=pair(key)-pair('Shoulder' if j<6 else 'Hip').mean(1,keepdims=True)
   x=T[:,5:17,:2];u=0 if j<6 else 6
   err=np.linalg.norm(v/.0043-(x[:,j:j+2]-x[:,u:u+2].mean(1,keepdims=True)),axis=2)
   mask=(T[:,5+j:7+j,2]>=3)&(K>=lo)[:,None]&(K<=hi)[:,None]
   print(key,round(err[mask].mean(),2),(round(err[mask[:,1],1].mean(),2) if mask[:,1].any() else '-'),end=' ')
  print()
 print('L,R wrist trajectory from 450',np.round(p[449:459,[n.index('Wrist_R')],:2].reshape(-1,2)*100,1).T)
 if ver=='v8':
  a=np.load('v7.npz');print('ankle L',abs(d['p'][:,n.index('Ankle_L')]-a['p'][:,n.index('Ankle_L')]).max(),'camera',abs(a['c']-cam).max())






