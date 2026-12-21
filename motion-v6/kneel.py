# Raise a fan of pleats over the shin as the left leg folds back under the seat.
for i in range(450,len(out)):
 V=out[i]
 press=smooth((i-451)/5)
 arc=np.exp(-((theta-2.48)/.57)**4)
 t=press*arc*smooth((u-.14)/.86)
 V[:,:,2]+=.139*t
 V[:,:,0]+=.081*t
 V[:,:,1]+=.050*t
 V[:,:,2]+=.023*smooth((i-451)/5)*np.exp(12*(np.cos(theta+.30)-1))*smooth((u-.24)/.52)
for i in range(261,277):
 out[i,:,:,2]+=.012*smooth((i-261)/7)*smooth((277-i)/6)*np.exp(11*(np.cos(theta-.9)-1))*smooth((u-.21)/.44)
for i in range(212,249):
 t=smooth((i-214)/8)*smooth((247-i)/6)
 g=t*np.exp(8*(np.cos(theta-4.15)-1))*smooth((u-.16)/.69)
 out[i,:,:,0]-=.083*g
 out[i,:,:,2]+=.044*g
 out[i,:,:,2]+=.017*t*np.exp(16*(np.cos(theta+.27)-1))*smooth((u-.18)/.48)
# Allow room at the stepping knee and inner calf in the late lateral flick.
for i in range(261,278):
 t=smooth((i-262)/6)*smooth((277-i)/6)
 g=t*np.exp(15*(np.cos(theta-1.02)-1))*smooth((u-.37)/.42)
 out[i,:,:,0]+=.015*g
 out[i,:,:,1]-=.009*g
for i in range(400,417):
 t=smooth((i-400)/6)*smooth((415-i)/6)
 g=t*np.exp(12*(np.cos(theta-1.23)-1))*smooth((u-.11)/.51)
 out[i,:,:,0]+=.039*g
 out[i,:,:,1]-=.018*g
 out[i,:,:,2]+=.016*g

