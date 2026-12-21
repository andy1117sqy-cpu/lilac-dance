exec(open("flow.py").read().split("# 48 free")[0])
from scipy.ndimage import gaussian_filter,maximum_filter
V=np.load('flow.npy');q=np.load('shell.npy')
h=np.load('cold.npy')
# Soften the free simulation toward the original support at measured contact.
w=np.zeros((495,240))
for f,j,a,*_ in h:
 if f<214 or 246<=f<=449:w[int(f)-1,int(a)]=1
w=gaussian_filter(maximum_filter(w,(7,37),mode=('nearest','wrap')),(1.8,8),mode=('nearest','wrap'))
V+=(q-V)*w[:,None,:,None]
for i,p in enumerate(V):
 f=i+1
 g=span(f,213,219,241,245)
 low=span(f,451,456)
 # Shift the ridge to the knee instead of lifting the whole front.
 y=-p[:,:,1]-.014;x=p[:,:,0].copy()
 turn=(.13-.065*span(f,219,225,239,243))*g*smooth((u-.02)/.66)*smooth((C+.5)/.95)
 p[:,:,0]=x*np.cos(turn)+y*np.sin(turn)
 p[:,:,1]=x*np.sin(turn)-y*np.cos(turn)-.014
 p[:,:,2]+=.038*span(f,214,218,242,245)*bump(.04,6)*smooth((u-.12)/.55)
 p[:,:,2]-=.027*g*bump(4.55,4)*u**2
 p[:,:,2]+=.079*low*bump(2.76,22)*smooth((u-.33)/.54)
 # Turn under the hem at the resting hand.
 press=low*bump(-.14,9)
 p[:,:,1]+=.065*press*smooth((u-.78)/.23)
 p[:,:,2]-=.006*press*smooth((u-.84)/.18)
 p[:,:,2]+=.016*span(f,452,455)*bump(0,12)*smooth((u-.18)/.45)
 p[:,:,0]+=.030*low*bump(1.55,11)*smooth((u-.15)/.45)
np.save('drape.npy',V)


