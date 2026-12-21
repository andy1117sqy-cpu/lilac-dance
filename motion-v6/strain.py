exec(open('support.py').read().split('np.save(')[0])
from scipy.ndimage import gaussian_filter1d as gf
for i,p in enumerate(V):
 f=i+1
 p[:,:,0]-=.009*span(f,279,283,286,290)*bump(5.1,15)*smooth((u-.07)/.38)
 p[:,:,1]-=.012*span(f,449,452,454,457)*bump(-.36,9)*smooth((u-.32)/.59)
 p[:,:,2]+=.017*span(f,450,453,455,458)*bump(-.28,9)*smooth((u-.23)/.58)
 p[:,:,2]+=.016*span(f,452,456,462,466)*bump(2.72,22)*smooth((u-.25)/.64)
 p[:,:,1]+=.046*span(f,215,221,242,246)*bump(3.50,10)*smooth((u-.42)/.57)
 p[:,:,1]+=.078*span(f,450,455)*bump(2.96,22)*smooth((u-.32)/.52)
 p[:,:,2]+=.035*span(f,451,454)*bump(-.27,13)*smooth((u-.35)/.47)
 p[:,:,1]-=.007*span(f,451,454)*bump(-.27,13)*smooth((u-.34)/.5)
 p[:,:,2]+=.014*span(f,450,453,454,456)*bump(.28,9)*smooth((u-.23)/.58)
# Constrain length along individual pleats. Keep the waist fixed.
def length(v):return np.linalg.norm(np.diff(v,axis=0),axis=-1)
L=length(D['rest']).sum(0)
for i,p in enumerate(V):
 t=np.vstack([np.zeros(240),np.cumsum(length(p),axis=0)])
 extra=np.maximum(t[-1]-L*1.087,0)
 extra=.75*extra+.25*gf(extra,2.2,mode='wrap')
 target=t-u**1.3*extra
 for j in np.where(extra>.0001)[0]:
  for k in range(3):p[:,j,k]=np.interp(target[:,j],t[:,j],p[:,j,k])
# Relax high frequency strain spikes with a short symmetric pass.
V+=((gf(V,.87,axis=0,mode='nearest')-V)*(.42*u**1.6)[None,:,:,None])
np.save('drape.npy',V)

