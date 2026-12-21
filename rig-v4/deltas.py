import numpy as np
a=np.load("fourth.npz");b=np.load("before.npz")
m=np.linalg.norm(a['poses']-b['poses'],axis=-1)*1000
assert m[:,[3,4,5,9,10,11]].max()<.001
print('max position delta in mm (L then R shoulder,elbow,wrist,hip,knee,ankle)',m.max(0).round(4))
print('max finger tip delta mm, median, p90, max',np.percentile(np.linalg.norm(a['tips']-b['tips'],axis=-1)*1000,[50,90,100]).round(3))
D=np.load('body.npz');v=D['v'];i,j=D['edges'].T
r=np.linalg.norm(v[i]-v[j],axis=-1)
x=(v[i]+v[j])/2;z=(abs(x[:,0])-.258)*.7-(x[:,2]-1.12)*.713
for region,lo,hi in [('elbow',-.055,.052),('wrist',.16,.221)]:
 mask=(z>=lo)&(z<hi)&(abs(x[:,0])>.126)&(x[:,2]>.86)&(r>.002)
 for label,q in [('V3',b['p']),('V4',a['p'])]:
  ratios=np.linalg.norm(q[:,i[mask]]-q[:,j[mask]],axis=-1)/r[mask]
  print(region,label,mask.sum(),ratios.size,'min,median,99th,max',np.round(np.percentile(ratios,[0,50,99,100]),3),'outside 0.65-1.35',np.sum((ratios<.65)|(ratios>1.35)),'99th pct absolute step',np.percentile(np.abs(np.diff(ratios,axis=0)),99))

