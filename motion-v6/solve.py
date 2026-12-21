"""Waist-space pleat guides. Units are metres at 30 fps. No file dependencies other than measurements."""
import numpy as np
D=np.load('measurements.npz');s=D['rest'].astype(float);M=D['matrix'];w=D['waistband']
kn=D['knees'];keys=np.load('../motion-v3/measurements.npz')['oldkeys'];frames=len(M)
def smooth(x):
 x=np.clip(x,0,1);return x*x*(3-2*x)
def damp(q,omega,ratio):
 # Integrate base-excited spring with substeps to avoid numerical energy gain.
 out=np.empty_like(q);out[0]=q[0];v=0.;x=q[0].copy()
 for i in range(1,len(q)):
  for j in range(1,9):
   g=q[i-1]+(q[i]-q[i-1])*j/8
   v=v+((g-x)*omega**2-2*ratio*omega*v)/240
   x=x+v/240
  out[i]=x
 return out
def blur(a):return (np.roll(a,1,0)+2*a+np.roll(a,-1,0))*.25
theta=np.arange(240)*np.pi/120;C=np.cos(theta);S=np.sin(theta)
u=np.arange(26)[:,None]/25
x,y,z=s.transpose(2,0,1);forward=-y
length=np.linalg.norm(np.diff(s,axis=0),axis=2).sum(0)
# Per-panel fold depth measured from smoothed elliptical surface.
def average(a):
 return sum(np.roll(a,i,axis=1) for i in range(-5,5))/10
def profile(a):
 return (average(a)+np.roll(average(a),-1,1))*.5
avgF=profile(forward);fold=forward-avgF
r=np.arange(240)*.4
band0=np.stack([np.interp(r,np.arange(96),w[0,96:192,j],period=96) for j in range(3)],axis=-1)
hip=M[:,:3,3].copy();hip=D['hips'][:,0]
yaw=np.unwrap(np.arctan2(M[:,1,0],M[:,0,0]))
delta=damp(hip,19,.67)-hip
dyaw=damp(yaw,21,.65)-yaw
# Direction angles from actual joint centres, R is negative X
flex=np.arctan2(-kn[:,:,1]-.028,.946-kn[:,:,2])
spread=np.maximum(abs(kn[:,:,0])-.068,0)
lag=damp(flex,21,.77)-flex
side=damp(spread,23,.76)-spread
# lower panels lag thigh withdrawal but keep clearance on approach
out=np.zeros((frames,26,240,3),'f')
exec(open('pleat.py').read())
for i in range(frames):
 a,b=flex[i];wide=keys[i,-1]
 A=np.maximum(flex[i]+.42*lag[i],flex[i]-.018)
 a,b=A
 # broaden each lifted knee's influence across adjacent pleats
 right=smooth((.87-S)/.86);left=smooth((.87+S)/.86)
 blend=np.maximum((a-.26)*right,(b-.26)*left)
 boost=smooth((max(a,b)-.4)/.7)
 front=smooth((C+.46)/1.23)
 pitch=front*(blend+.105+.065*wide)
 # bend around a leg with a convex upper panel and curling free edge
 l=.422*u
 arc=(pitch+.035*front+.085*front*boost*(1-u)) 
 arc=np.minimum(arc,1.545)
 f0=avgF[0]
 curve=.019*np.sin(np.pi*u)*boost*front
 F=f0+l*np.sin(arc)+curve*np.cos(arc)+fold*np.cos(arc)
 Z=z+(.406*u-l*np.cos(arc))+fold*np.sin(arc)+curve*np.sin(arc)
 # retain rounded waist-to-hip transition and full back drop
 g=smooth((C+.12)/.91)
 F=(1-g)*forward+g*F
 Z=(1-g)*z+g*Z
 # follow the flanks through deep kneeling, less travel opposite high knee
 F+=u*(1-g)*front*blend*.37
 Z+=u*(1-g)*front**2*blend*.125
 # lateral expansion from stance and a little centrifugal release
 width=(spread[i]+np.maximum(0,side[i]*.38))
 move=width[0]*(S<0)+width[1]*(S>=0)
 X=x+S*(.66*move*u**1.25-.03*boost*u**1.42)
 # skirt circumference, opening for forward knees
 F+=.037*u**1.15*C*(1-.82*boost)+.019*wide*u
 X+=.014*S*u**1.5
 # transport the hem in the hip frame with limited torsional lag
 local=M[i,:3,:3].T@delta[i]
 swing=.036*np.tanh(local[0]*.92/.036)
 trail=.023*np.tanh(local[1]*.72/.023)
 twist=.21*np.tanh(dyaw[i]*.54/.21)
 bob=.018*np.tanh(local[2]*.76/.018)
 fall=u**1.85
 attenuation=1-.82*boost*front
 X+=fall*swing*attenuation
 F-=fall*trail*attenuation
 Z+=fall*attenuation*(.6*bob+.34*S*swing-.2*C*trail+.005*np.sin(3*theta+.9)*np.tanh(8*twist))
 X+=fall*S*bob*.55;F+=fall*C*bob*.55*attenuation
 ang=twist*fall*(1-.82*boost)
 V=np.stack([X*np.cos(ang)+(F-.022)*np.sin(ang),-(F-.022)*np.cos(ang)+X*np.sin(ang)-.022,Z],axis=-1)
 band=np.stack([np.interp(r,np.arange(96),w[i,96:192,j],period=96) for j in range(3)],axis=-1)
 pin=band.copy();pin[:,2]+=.002
 pin[:,:2]*=.995
 V+=(pin-V[0])[None,:,:]*(1-smooth(u/.16))[...,None]
  # Add clearance over the patella, draw the side seam inward over the bent leg.
 squat=smooth((min(a,b)-.62)/.68)
 V[:,:,2]+=.035*squat*np.sin(u*np.pi*.89)*front**2
 V[:,:,1]-=.075*boost*(1-C)*u**1.6*front**.4
 V[:,:,1]-=.051*boost*(1-C)*u**1.65*.5
 V[:,:,2]-=.038*boost*fall*front**2*smooth((u-.79)/.21)
 V[:,:,1]-=.013*boost*fall*front**2
 V[:,:,2]+=.034*wide*u**1.7*S**2
 V[:,:,2]+=.009*boost*fall*np.sin(4*theta+.51)
 out[i]=retessellate(V)
exec(open('limit.py').read())
exec(open('correct.py').read())
np.save('drape.npy',out)
print('memory',out.nbytes)






