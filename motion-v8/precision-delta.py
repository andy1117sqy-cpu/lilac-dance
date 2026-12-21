import numpy as np
v7=np.load('v7.npz');v8=np.load('precision.npz')
n=v7['n'].tolist()
for f in [220,224,230,241,243,455,457,459,463,470,495]:
 print(f)
 for v in [v7,v8]:
  x=v['p'][f-1];t=v['t'][f-1];k=x[n.index('Knee_R')];ank=x[n.index('Ankle_R')]
  w=x[n.index('Wrist_R')];tip=t[n.index('MiddleFinger3_R')]
  shin=(v['c'][f-1,:2,:3]@(k-ank))
  print('shin angle to horizontal',round(np.degrees(np.arctan2(shin[1],shin[0])),1),'knee',k.round(3),'wrist',w.round(3),'tip',tip.round(3))
a=np.load('../motion-v7/tailored-motion.npz');b=np.load('precision-motion.npz')
for k in ['expressions','camera']:print(k,abs(a[k]-b[k]).max())
print('sole delta outside lift',np.abs((a['feet']-b['feet'])[np.r_[0:211,245:495]]).max())
fs=np.arange(450,496)
for label,v in [('V7',v7),('V8',v8)]:
 for name in ['Wrist_R','Wrist_L','Elbow_R']:
  q=v['m'][fs-1,n.index(name)];ang=np.degrees(2*np.arccos(np.clip(abs((q[1:]*q[:-1]).sum(1)),0,1)))
  w=v['p'][fs-1,n.index(name)]
  print(label,name,'peak turn in close',round(ang.max(),2),'peak step cm',round(np.linalg.norm(np.diff(w,axis=0),axis=1).max()*100,1))




