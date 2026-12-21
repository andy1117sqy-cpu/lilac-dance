import numpy as np
from scipy.ndimage import gaussian_filter1d as gf,maximum_filter,gaussian_filter
from pathlib import Path
D=np.load('measurements.npz');V=D['base'];M=D['matrix'];rest=D['rest']
guide=np.load('guide.npy')
C=np.load('cloth.npy');F=np.load('free.npy')
u=np.arange(26)[:,None]/25;th=np.arange(240)*np.pi/120;rows=np.r_[np.arange(0,25,2),25]
def smooth(x):
 x=np.clip(x,0,1);return x*x*(3-2*x)
def ramp(x,a,b):return smooth((x-a)/(b-a))
def arc(t,k):return np.exp(k*(np.cos(th-t)-1))
frames=np.arange(1,496)
# Favor loose folds on supported beats and the stronger solve during fast contact transitions.
loose=.68-.25*ramp(frames,448,456)-.14*(ramp(frames,214,221)-ramp(frames,242,249))
dr=C-guide+(F-C)*loose[:,None,None,None]
dr=gf(gf(dr,.77,axis=0,mode='nearest'),1.48,axis=2,mode='wrap')
dr=gf(dr,.42,axis=1,mode='nearest')
# Limit solver outliers, leave small displacements intact.
d=np.linalg.norm(dr,axis=-1,keepdims=True)
dr*=np.minimum(1,.085/np.maximum(d,.0001))
y=np.interp(np.arange(26),rows,np.arange(len(rows)));x=np.arange(240)/3
j=y.astype(int);k=x.astype(int)
dr=dr[:,j]+(dr[:,np.minimum(j+1,13)]-dr[:,j])*(y-j)[None,:,None,None]
dr=dr[:,:,k]+(dr[:,:,(k+1)%80]-dr[:,:,k])*(x-k)[None,None,:,None]
dr*=smooth((u-.05)/.32)[None,:,:,None]
# Suppress inward offsets in a smooth neighborhood of measured body contacts.
if Path('mask.npy').exists():
 w=np.load('mask.npy')
 dr*=1-w[:,:,:,None]
ease=ramp(frames,464,482)[:,None,None,None]
dr+=ease*(dr[479:489].mean(0)-dr)
p=V.copy()
for i in range(495):
 f=i+1
 low=ramp(f,450,457);high=ramp(f,210,220)-ramp(f,242,247)
 # local palm load, fade the correction where the wrist is still arriving
 palm=ramp(f,452,457)*arc(-.08,11)
 w=smooth((u-.22)/.52)*(1-.83*smooth((u-.76)/.22))
 press=np.zeros_like(p[i]);press[:,:,2]-=.042*palm*w;press[:,:,1]+=.002*palm*w
 a=dr[i].copy()
 a*=1-.75*(palm*w)[...,None]
 p[i]+=press+a
 z=p[i]@M[i,2,:3]+M[i,2,3]
 p[i]+=np.maximum(0,.009-z)[:,:,None]*M[i,2,:3]
np.save('drape.npy',p)
for lo,hi in [(1,495),(215,246),(450,495)]:
 d=np.linalg.norm(p[lo-1:hi,-1]-V[lo-1:hi,-1],axis=-1)*1000
 print('hem delta mm',lo,hi,np.percentile(d,[25,50,90,100]).round(2))




