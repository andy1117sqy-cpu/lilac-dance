import numpy as np,sys
for version in sys.argv[1:]:
 d=np.load(version+'.npz');n=d['n'].tolist()
 for sd in ('_L','_R'):
  for key,group in [('r','Finger'),('m','Wrist'),('m','ForearmRoll')]:
   names=[a for a in n if group in a and a.endswith(sd)]
   q=d[key][:,[n.index(a)for a in names]]
   v=np.degrees(2*np.arccos(np.clip(abs((q[1:]*q[:-1]).sum(2)),0,1)))
   print(version,group,sd,[(int(i+2),round(v.max(1)[i]),names[np.argmax(v[i])][:9]) for i in np.argsort(-v.max(1))[:9]])
