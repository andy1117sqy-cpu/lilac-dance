import numpy as np,sys
F=np.loadtxt('../motion-v3/drawing-cuts.txt',dtype=int)
T=np.load('../motion-v3/primary.npy')
for v in sys.argv[1:]:
 d=np.load(v+'.npz');n=d['n'].tolist();p,t,m,c=(d[k] for k in ('p','t','m','c'))
 print(v)
 for sd in ['_L','_R']:
  w=n.index('Wrist'+sd);j=n.index('Elbow'+sd);fore=p[:,w]-p[:,j];palm=t[:,w]-p[:,w]
  ang=np.degrees(np.arccos(np.clip((fore*palm).sum(1)/np.linalg.norm(fore,axis=1)/np.linalg.norm(palm,axis=1),-1,1)))
  q=m[:,w];speed=np.degrees(2*np.arccos(np.clip(abs((q[1:]*q[:-1]).sum(1)),0,1)))
  print(sd,'bend',[(int(i+1),round(ang[i]))for i in np.argsort(-ang)[:8]],'speed',[(int(i+2),round(speed[i]))for i in np.argsort(-speed)[:8]])
  idx=[n.index(f+'Finger3'+sd)for f in ('Thumb','Index','Middle','Ring','Pinky')]
  dp=t[:,idx]-p[:,w,None]
  pred=np.einsum('tij,tnj->tni',c[:,:3,:3],dp)[F-1,:,:2]*[1.,-1.]/.0043
  a=91 if sd=='_L' else 112
  h=T[:,a:a+21];mask=(h[:,4::4,2]>3.7)&(h[:,0:1,2]>3.7)
  e=np.linalg.norm(pred-(h[:,4::4,:2]-h[:,0:1,:2]),axis=2)
  for lo,hi in [(1,495),(84,105),(171,211),(213,240),(395,426),(455,495)]:
   sel=mask&(F>=lo)[:,None]&(F<=hi)[:,None]
   if sel.any():print(lo,hi,sel.sum(),np.round(e[sel].mean(),2))

