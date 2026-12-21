import numpy as np
from scipy.ndimage import gaussian_filter1d as blur
D=np.load("measurements.npz");M=D['matrix'].astype('d');P=D['hips'][:,0];kn=D['knees']
V=np.load('shell.npy')
def smooth(x):
 x=np.clip(x,0,1);return x*x*(3-2*x)
u=np.arange(26)[:,None]/25;th=np.arange(240)*np.pi/120;C=np.cos(th);S=np.sin(th)
def bump(t,k):return np.exp(k*(np.cos(th-t)-1))
def span(f,a,b,c=496,d=497):return smooth((f-a)/(b-a))-smooth((f-c)/(d-c))
# 48 free hem guides in world space, acceleration-driven, coupled by neighboring panels
A=blur(V[:,-1],4,axis=1,mode='wrap')[:,::5]
W=np.einsum('tij,tkj->tki',M[:,:3,:3],A)+M[:,None,:3,3]
W=blur(W,.82,axis=0,mode='nearest')
acc=blur(np.gradient(np.gradient(W,axis=0),axis=0)*900,.7,axis=0)
acc=17*np.tanh(acc/17)
x=np.zeros((48,3));vel=x.copy();out=[]
for i in range(495):
 for j in range(8):
  lap=np.roll(x,1,0)+np.roll(x,-1,0)-2*x
  force=-(.79*acc[i])-(13.0**2)*x-12.5*vel+1800*lap
  vel+=force/240;x+=vel/240
 out.append(x@M[i,:3,:3])
out=np.array(out)
q=np.arange(240)/5;j=q.astype(int);a=q-j
motion=out[:,j]+(out[:,(j+1)%48]-out[:,j])*a[None,:,None]
motion=.061*np.tanh(motion/.061)
for i,p in enumerate(V):
 f=i+1
 lift=span(f,213,220,242,246);low=span(f,451,456)
 # Gravity closes the flare on the unsupported side. Motion dies away at pinned waist.
 free=1-(lift+low)*.94*smooth((C+.6)/1.17)
 root=motion[i]; mid=motion[min(i+1,494)]
 flow=mid[None]+u[...,None]*(root-mid)[None]
 bend=flow*u[...,None]**2.0
 bend[:,:,2]*=.48
 bend[:,:,2]+=.41*(bend[:,:,0]*S-bend[:,:,1]*C)
 bend[:,:,0]+=.36*S*bend[:,:,2]
 bend[:,:,1]-=.36*C*bend[:,:,2]
 p+=bend*free[None,:,None]
 # weight at outer hem, asymmetric pleat opening linked to turn velocity
 swing=np.mean(root[:,0]);speed=np.mean(root[:,2])
 curl=(.0048*np.sin(th*5+.38)+.003*np.sin(th*8-1.3))*np.tanh(38*(swing+.7*speed))
 p[:,:,2]+=u**3*(curl-.012)*free
 p[:,:,0]-=.012*S*u**1.5*free
 p[:,:,1]+=.011*C*u**1.5*free
 # Raised knee support and transition
 p[:,:,2]+=.044*span(f,214,219,242,245)*bump(.27,6)*smooth((u-.08)/.60)
 p[:,:,2]+=.028*low*bump(-.06,10)*smooth((u-.10)/.48)
 # Ease material around the outer shin during the kneel
 p[:,:,0]+=.071*low*bump(1.58,6)*smooth((u-.15)/.71)
 p[:,:,2]+=.046*low*bump(1.64,5)*smooth((u-.18)/.72)
 # Keep the rear hem off the stage
 z=p@M[i,2,:3]+M[i,2,3];p+=np.maximum(0,.028-z)[:,:,None]*M[i,2,:3]
np.save('flow.npy',V)
np.save('drape.npy',V)
