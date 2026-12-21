# Allow for the solidified inner wall and the outline shell. Corrections taper to zero at the seam.
back=smooth((-C+.26)/.70)
upper=.0065*back*smooth(u/.052)*(1-smooth((u-.08)/.17))
out[:,:,:,1]+=upper*(-C)
out[:,:,:,0]+=upper*S
for i,V in enumerate(out):
 avg=soften(V)
 n=np.cross(np.gradient(avg,axis=0),np.roll(avg,-1,axis=1)-np.roll(avg,1,axis=1))
 n/=np.maximum(np.linalg.norm(n,axis=2,keepdims=True),1e-9)
 ease=.0065*smooth((C+.15)/.62)*smooth((u-.02)/.21)*(1-smooth((u-.45)/.4))
 V+=n*ease[...,None]
# In a held crouch the hem rests on the knees. Damp the free modes around a supported envelope.
settled=out[465:].mean(axis=0)
settled[:,:,2]+=.010*front**2*smooth(u/.51)
for i in range(461,len(out)):
 w=smooth((i-461)/17)*.91*smooth((u-.04)/.44)
 out[i]+=(settled-out[i])*w[...,None]

exec(open('kneel.py').read())

