exec(open('../motion-v5/pass3.py').read().split('last={}')[0])
d=np.load('base.npz');names=d['n'].tolist();P=d['p'];M=d['m'];H=d['h'];A=d['r']
last={}
def sample(x,t):
 t=max(0,min(493.999999,t-1));j=int(t)
 return x[j]+(x[j+1]-x[j])*(t-j)
def stabilize(x):
 sign=np.ones(x.shape[:2]);sign[1:]=np.cumprod(np.where((x[1:]*x[:-1]).sum(2)<0,-1,1),axis=0)
 return x*sign[:,:,None]
A=stabilize(A);M=stabilize(M)
def filt(a,sigma,delay=0):
 w=np.exp(-.5*((np.arange(-5,6)+delay)/sigma)**2);w/=w.sum()
 out=sum(k*np.roll(a,-j,axis=0) for k,j in zip(w,range(-5,6)))
 out[:5]=a[:5];out[-5:]=a[-5:];return out
hips=filt(H,.82);near=filt(M,.86);hands=filt(M,1.24,.36);rolls=filt(A,1.05,.18)
def nr(a):return Q(a).normalized()
def get(n,array,t):return nr(sample(array[:,names.index(n)],t))
def arc(t,vals):return V(tuple(np.interp(t,[k[0] for k in vals],[k[j] for k in vals]) for j in range(1,4)))
def ground(n,k,ank,o,h,goal,pole,foot):
 a,b=ik(n,k,o,h,goal,pole)
 put(n,a);put(k,b,a);put(ank,foot,b)
def bendpole(o,ank,pole,n,k,height):
 axis=ank-o;dist=axis.length;axis.normalize()
 L=B[n].bone.length;l=B[k].bone.length
 mid=o+axis*((L**2-l**2+dist**2)/(2*dist));rad=sqrt(max(0,L**2-(mid-o).length_squared))
 up=(Z-axis*axis.z).normalized();across=axis.cross(up)
 v=max(-.999,min(.999,(height-mid.z)/max(rad*up.z,.0001)))
 a=mid+rad*(up*v+across*sqrt(1-v*v));b=mid+rad*(up*v-across*sqrt(1-v*v))
 return min([a,b],key=lambda u:(pole-u).length)
for f in range(1,496):
 # Advance the knee-down accent while retaining the planted frame on the jump.
 t=f+1.67*span(450,456,457,464)
 p={n:V(el) for n,el in zip(names,sample(P,t))}
 q={n:nr(el)@R[n].inverted() for n,el in zip(names,sample(M,t))}
 original={n:nr(el) for n,el in zip(names,sample(A,t))}
 lift=span(211,220,241,246);low=ramp(451,456)
 pinch=beat(456.7,3.7);relax=beat(462,5.7)
 off=V((-.026*lift+.014*beat(236,7)+.048*low,.012*lift+-.037*low,
  -.023*beat(212,5)-.016*beat(224,5)+.009*beat(232,7)-.016*beat(242,4)-.049*low-.010*pinch+.005*relax+.003*low*sin((f-466)*.22)))
 off+=R['Main']@V(sample(hips-H,t))*.56*(1-span(432,439,459,464))
 B['Main'].location=V(sample(H,t))+R['Main'].inverted()@off
 B['Main'].keyframe_insert('location',frame=f,group='Main')
 local('Root_M',original['Root_M'])
 # Preserve support ankles even as the centre of gravity leads the next phrase.
 for sd,sg in [('_L',1),('_R',-1)]:
  hip,knee,ank=['Hip'+sd,'Knee'+sd,'Ankle'+sd]
  o=p[hip]+off;goal=p[ank].copy();goal.z+=.002*beat(451,1.25);goal.y-=.182*low if sg>0 else 0;goal.x-=.027*low if sg>0 else 0;pole=p[knee].copy();foot=q[ank]
  if sg<0 and 213<=f<=244:
   g=span(213,218,242,244)
   # Heel folds first. Recoil and release follow the drawn shin.
   path=arc(f,[(213,-.05,.01,.119),(215,-.058,-.022,.16),(217,-.069,-.069,.279),(219,-.083,-.121,.453),(221,-.070,-.139,.563),(224,-.052,-.147,.621),(228,-.033,-.15,.609),(234,-.017,-.148,.594),(239,-.024,-.147,.608),(241,-.047,-.142,.585),(242,-.064,-.11,.485),(243,-.066,-.053,.286),(244,-.061,-.016,.146)])
   path.y+=.106*span(218,222,240,244);path.x-=.036*span(218,222,240,243);path.z-=.018*span(218,222,240,244);goal=goal.lerp(path,g)
   pole=pole.lerp(V((.24,-.30,.685+.025*beat(225,6))),span(215,221,241,245))
   pole=pole.lerp(bendpole(o,goal,pole,hip,knee,.717+.017*beat(225,7)-.012*beat(241,4)),.83*span(218,222,240,243))
   lock=span(218,222,241,243.6)
   cap=o+V((.26-.012*beat(226,5),-.257,-.17+.024*beat(225,5)-.016*beat(240,4))).normalized()*B[hip].bone.length
   toe=cap+V((-.33,.217+.025*beat(234,6),-.139+.013*beat(225,6))).normalized()*B[knee].bone.length
   goal=goal.lerp(toe,lock);pole=pole.lerp(cap,lock)
   foot=foot@rot(X,10*span(218,223,241,244))
  if sg>0 and low:
   target=bendpole(o,goal,pole,hip,knee,.03708+.00032*beat(456,2.1))
   pole=pole.lerp(target,ramp(454.6,456))
  if sg<0 and low:
   pole+=V((.030*low,0,-.024*low))
  if off.length>.00001 or low or lift or f==451 or 213<=f<=244:
   ground(hip,knee,ank,o,p[knee],goal,pole,foot)
  else:
   for n in (hip,knee,ank):local(n,original[n])
  local('Toes'+sd,original['Toes'+sd])
 # Compression/rebound propagates from hips through upper spine.
 angle=-6*lift+3*beat(218,5)+3.7*beat(242,4)+8*low+1.7*pinch
 lean=-4*lift+4.5*beat(236,8)-4*low
 body=rot(X,angle)@rot(Y,lean)@rot(Z,5*lift-3*low)
 parent=q['Root_M'];centre=p['Spine1_M'].copy()
 shift=V((0,0,0));prev=Q()
 for n,k in [('Spine1_M',.33),('Spine2_M',.64),('Chest_M',1)]:
  shift+=prev@(p[n]-centre)-(p[n]-centre);centre=p[n]
  prev=Q().slerp(body,k);tar=prev@q[n];put(n,tar,parent);parent=tar
 head=rot(X,-3.5*beat(224,5)+4*beat(235,6)+3*beat(458,4))@rot(Z,-4*beat(215,6)+3.5*beat(239,6))
 put('Head_M',head@body@q['Head_M'],body@q['Neck_M'])
 for sd,sg in [('_L',1),('_R',-1)]:
  n,k,w=['Shoulder'+sd,'Elbow'+sd,'Wrist'+sd]
  def filtered(n,arr,amount):
   return q[n].slerp(get(n,arr,t)@R[n].inverted(),amount)
  avoid=max(span(16,21,39,55),span(80,85,103,108),span(134,138,157,162),span(216,222,239,245),span(452,458,495,496))
  a=filtered(n,near,.84-.68*avoid);b=filtered(k,near,.86-.69*avoid)
  r=filtered(w,hands,.95-.76*avoid)
  if sg<0:
   if low or f>=448:
    # Lay the hand in front of the supporting knee instead of suspending it at the waist.
    g=span(449,456,496,497)
    pos=centre+shift+body@(p[n]-centre)
    wrist=p[w]+V((.09,-.12,-.133))*g+V((-.03,-.03,.05))*beat(452,3.1)
    pole=p[k]+V((-.066,-.040,-.023))*g
    a,b=ik(n,k,pos,p[k],wrist,pole)
    a=body.inverted()@a;b=body.inverted()@b
    r=rot(Y,-10*g)@rot(X,9*g)@r
   if lift:
    a=rot(Y,-5*lift)@a;b=rot(Y,-8*lift)@b
    r=rot(Y,17*lift+7*beat(235,7))@r
  if sg>0 and lift:
   # Let the back of the hand turn away as the elbow recovers.
   r=rot(Y,7*beat(220,4)-8*beat(241,4))@r
  put(n,body@a,body@q['Scapula'+sd]);put(k,body@b,body@a);put(w,body@r,body@b)
  for part in ('ElbowPart1','Forearm25','Forearm75','ForearmRoll'):
   z=part+sd;local(z,original[z].slerp(get(z,rolls,t),.85-.61*avoid))
  if f>=450:
   for z in names:
    if 'Finger' in z and z.endswith(sd):local(z,original[z])
s.frame_set(1);bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('try.blend'),compress=True)




