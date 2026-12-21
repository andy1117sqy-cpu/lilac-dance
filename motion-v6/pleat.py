# Resample an unpleated guide along its circumference. Reinstate 24 folds on surface normals.
def soften(v):
 return sum(np.roll(v,k,axis=1)*(.05 if abs(k)==5 else .10) for k in range(-5,6))
def retessellate(V):
 G=soften(V)
 step=np.linalg.norm(np.diff(np.concatenate([G,G[:,0:1]],1),axis=1),axis=-1)
 total=step.sum(1)
 # graded angular redistribution using curvature-sensitive arc length
 H=np.zeros_like(G)
 for j in range(26):
  cum=np.r_[0,np.cumsum(step[j])]
  dist=np.arange(240)/240
  rw=.74*smooth(u[j,0]/.65)
  ii=np.interp(dist,cum/cum[-1],np.arange(241))
  ix=rw*ii+(1-rw)*np.arange(240)
  ids=ix.astype(int)
  H[j]=G[j,ids%240]+(G[j,(ids+1)%240]-G[j,ids%240])*(ix-ids)[:,None]
 tang=np.roll(H,-1,1)-np.roll(H,1,1)
 norm=np.cross(np.gradient(H,axis=0),tang)
 norm/=np.maximum(np.linalg.norm(norm,axis=2,keepdims=True),1e-8)
 residual=s-soften(s)
 dd=residual[:,:,0]*S-residual[:,:,1]*C
 scale=1-.26*smooth((total/np.maximum(total0,.1)-1)/.32)
 drape=H+norm*dd[...,None]*scale[:,None,None]
 return V+(drape-V)*smooth(u/.2)[...,None]
total0=np.linalg.norm(np.roll(soften(s),1,1)-soften(s),axis=2).sum(1)


