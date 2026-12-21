# Fair the knuckle transitions along mesh edges. Merge only coincident UV splits.
from collections import defaultdict
neighbors=defaultdict(set)
coord=[tuple(p) for p in np.round(v,6)]
for i,j in D['edges']:
 neighbors[coord[i]].add(j)
 neighbors[coord[j]].add(i)
for sd in series:
 groups=[names.index(x) for x in names if x.endswith(sd) and ('Finger' in x or x.startswith('Wrist'))]
 wp=w[:,groups];digit=wp.sum(1)
 changes={}
 for i in np.where(digit>.9999)[0]:
  ns=[j for j in neighbors[coord[i]] if digit[j]>.9999]
  if not ns:continue
  inv=1/np.maximum(.002,np.linalg.norm(v[ns]-v[i],axis=1))**1.5
  average=np.average(wp[ns],axis=0,weights=inv)
  blend=.49 if any('Thumb' in names[groups[j]] for j in np.where(wp[i]>.001)[0]) else .29
  wt=wp[i]*(1-blend)+average*blend
  wt[wt<.006]=0;wt[wt.argsort()[:-4]]=0
  wt/=wt.sum()
  if abs(wt-wp[i]).max()>.0001:changes[i]=wt
 for name in ['body','body_outline']:
  G=O[name].vertex_groups
  for j,g in enumerate(groups):
   grp=G[names[g]];grp.remove([int(i) for i in changes])
   for i,weights in changes.items():
    if weights[j]>0:grp.add([int(i)],float(weights[j]),'REPLACE')
 print('knuckles',sd,len(changes))

