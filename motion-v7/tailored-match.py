import numpy as np
a,b,c=[np.load(n+'-motion.npz') for n in ['previous','pleats','tailored']]
for name in b.files:
 print('V7 vs shorts',name,np.max(abs(b[name]-c[name])))
 if name in ['camera','expressions']:
  print('V6 vs V7',name,np.max(abs(a[name]-b[name])))
d=np.load('measurements.npz')['base']
e=np.load('verified.npy')
for l,h in [(1,495),(215,246),(450,495)]:
 k=np.linalg.norm(d[l-1:h,-1]-e[l-1:h,-1],axis=-1)
 print('V6 to V7 hem delta mm',l,h,np.round(np.percentile(k,[50,90,100])*1000,2))
print('pinned edge maximum change mm',np.linalg.norm(d[:,0]-e[:,0],axis=-1).max()*1e3)
print('height changes V6-V7 at 470',np.round((b['rig'][469,:,2,3]-a['rig'][469,:,2,3]).min(),5))
print('dynamic expression ranges',[(i,b['expressions'][:,i].min(),b['expressions'][:,i].max(),np.argmax(b['expressions'][:,i])+1)for i in np.where(np.ptp(b['expressions'],axis=0)>.001)[0]])

