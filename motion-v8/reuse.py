import numpy as np,shutil
from pathlib import Path
p=np.load("precision-motion.npz");g=np.load("gestures-motion.npz")
for k in ('camera','expressions','feet'):
 print(k,np.abs(p[k]-g[k]).max())
 assert np.array_equal(p[k],g[k])
delta=np.max(np.abs(p['rig']-g['rig']),axis=(1,2,3))
print('Changed frames',np.nonzero(delta>0)[0]+1)
edit=set(range(156,183))|set(range(201,223))|set(range(386,436))
assert set(np.nonzero(delta>0)[0]+1)<=edit
for f in range(1,496):
 path=Path('precision/%04d.png'%f)
 if f in edit:assert path.exists()
 else:
  src=Path('gestures')/path.name
  if not path.exists():shutil.copyfile(src,path)
  assert path.read_bytes()==src.read_bytes()
print('Exact frame reuse outside three rendered windows verified.',495-len(edit),'reused.',len(edit),'new.')
