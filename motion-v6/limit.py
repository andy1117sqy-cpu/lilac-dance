# Constraint pass. Pull the stretched lower guide back along its own arc, protecting the knee cap envelope.
for i,panel in enumerate(out):
 lengths=np.linalg.norm(np.diff(panel,axis=0),axis=-1)
 total=lengths.sum(0)
 limit=length*(1.055+.038*smooth((-panel[-1,:,1]-.295)/.13))
 excess=np.maximum(0,total-limit)
 excess=sum(np.roll(excess,k) for k in range(-5,6))/11
 t=np.cumsum(np.vstack([np.zeros(240),lengths]),axis=0)
 targets=t-excess[None,:]*u**1.3
 for j in range(240):
  for axis in range(3):panel[:,j,axis]=np.interp(targets[:,j],t[:,j],panel[:,j,axis])
 # Smooth the free return of the unsupported side when only one leg lifts.
 local=smooth((flex[i,0]-flex[i,1]-.16)/.54)
 panel[:,:,2]+=local*(.023*smooth((S+.1)/.61)+.006)*u**1.6
 # restore rim curl on sides
 panel[:,:,2]-=smooth((min(flex[i])-.86)/.5)*.022*S**2*fall
for k in range(2):
 temp=out.copy()
 out[1:-1]+=((temp[2:]+temp[:-2])*.5-temp[1:-1])*(.42*u**1.2)[None,:,:,None]



