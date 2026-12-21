exec(open('../motion-v5/pass3.py').read().split('last={}')[0])
d=np.load('v7.npz');names=d['n'].tolist();P=d['p'];M=d['m'];A=d['r'];last={}
def smoothq(n,t,sigma,localq=False):
 v=(A if localq else M)[:,names.index(n)];k=int(t)-1
 j=np.arange(max(0,k-5),min(495,k+7))
 z=np.exp(-.5*((j+1-t)/sigma)**2)*np.sign(v[j]@v[k])
 r=Q(z@v[j]).normalized();return r if localq else r@R[n].inverted()
def path(t,keys):
 x=np.array(keys);return V([np.interp(t,x[:,0],u) for u in x[:,1:].T])
for f in range(1,496):
 p={n:V(a)for n,a in zip(names,P[f-1])}
 q={n:Q(v)@R[n].inverted()for n,v in zip(names,M[f-1])}
 orig={n:Q(v)for n,v in zip(names,A[f-1])}
 if f==1:last=orig.copy()
 lift=span(214,223,241,244)
 # Fold the heel in a shallow arc, preserving the grounded ankle on each side of the lift.
 if 212<=f<=245:
  n,k,w='Hip_R','Knee_R','Ankle_R'
  h=span(218,224,241,243.2)
  def aim(n,v,alpha):
   return Q().slerp((q[n]@unit(n)).rotation_difference(v),alpha)@q[n]
  # Independent femur and tibia arcs allow a flatter shin while the lifted foot is free.
  a=aim(n,V((.252-.006*beat(235,8),-.247,-.219+.009*beat(227,6))),h)
  b=aim(k,V((-.323,.267,-.069-.016*beat(232,7)+.004*beat(240,4))),h)
  a=rot(Y,6*beat(218,3.2)+2*beat(220,2.4))@a
  b=rot(Y,-6*beat(219,3.4))@b
  if f in (242,243):
   pull=.215 if f==242 else .035
   a=a.slerp(Q(M[f,names.index(n)])@R[n].inverted(),pull)
   b=b.slerp(Q(M[f,names.index(k)])@R[k].inverted(),pull)
  put(n,a);put(k,b,a);put(w,rot(Y,6*h-4*beat(241,3))@rot(X,3*h)@q[w],b)
 # Closing knee shifts just across the planted ankle as weight passes to the other leg.
 if f>=451:
  n,k,w='Hip_R','Knee_R','Ankle_R'
  a,b=ik(n,k,p[n],p[k],p[w],p[k]+V((.008,0,.002))*ramp(452,458))
  put(n,a);put(k,b,a);put(w,q[w],b)
 # Carry the ribcage over the support. Preserve gaze and keep the eye loop centered.
 if f>=449:
  u=ramp(452,458)
  delta=rot(X,(7+.9*beat(459,6))*u)@rot(Y,-5.0*u)
  anchor=p['Spine1_M']
  put('Spine1_M',delta@q['Spine1_M'])
  put('Head_M',q['Head_M'],delta@q['Neck_M'])
  shift=anchor+delta@(p['Head_M']-anchor)-p['Head_M']
  for z in ['Scapula_R','Scapula_L']:q[z]=delta@q[z]
 for sd in ['_R','_L']:
  n,k,w='Shoulder'+sd,'Elbow'+sd,'Wrist'+sd
  # Filter the short, harsh reversals. Preserve the held finger-to-eye contact.
  weight=max(span(355,359,362,365),span(22,29,38,47),span(50,54,66,74),span(78,81,86,90),span(105,112,125,132),span(153,158,172,176),span(187,191,200,206),span(239,243,258,265),span(275,279,292,297),span(332,340,357,366),span(423,430,441,445))
  a=q[n];b=q[k];r=q[w]
  if weight:
   a=a.slerp(smoothq(n,f,1.18),.64*weight)
   b=b.slerp(smoothq(k,f-.10,1.13),.71*weight)
   r=r.slerp(smoothq(w,f-.32,1.33),.81*weight)
  if sd=='_R':
   free=span(82,89,104,112)+span(186,194,239,248)
   r=rot(Y,(12+4*sin(.28*f))*free)@rot(X,-52*free)@r
   if lift:
    u=lift
    goal=p[w]+V((.002,-.005,.004))*u+V((-.01,0,.012))*beat(232,6)
    a,b=ik(n,k,p[n],p[k],goal,p[k]+V((.01,-.02,.008))*u)
    r=rot(Y,7*beat(223,5)-6*beat(237,6))@r
   if f>=447:
    # Lag the descent after landing. Trace the patella, then release the hand toward the shoe.
    blend=ramp(449,455)
    goal=path(f,[(449,-.37,.0,1.42),(451,-.342,-.201,1.315),(452,-.252,-.31,1.169),(453,-.168,-.397,.962),(454,-.066,-.425,.691),(455,.036,-.461,.479),(456,.093,-.466,.355),(457,.103,-.463,.315),(459,.105,-.46,.308),(463,.103,-.459,.319),(471,.101,-.458,.312),(479,.10,-.458,.309),(495,.099,-.458,.311)])
    goal=p[w].lerp(goal,blend)+V((.010,.013,-.004))*ramp(454,459)
    pole=p[k].lerp(V((-.083,-.615,.482)),ramp(451,457))
    start=anchor+delta@(p[n]-anchor) if f>=449 else p[n]
    a,b=ik(n,k,start,p[k],goal,pole)
    r=r.slerp(smoothq(w,f-.69,1.12),.93*span(447,451,456,460))
    drop=ramp(454,460)
    r=rot(Y,11*drop+3*beat(462,5))@rot(X,19*drop-5*beat(456,3))@rot(Z,6*drop)@r
    for j,name in enumerate(['Index','Middle','Ring','Pinky']):
     prev=r
     for i in (1,2,3):
      z=name+'Finger'+str(i)+sd
      u=ramp(455+j*.41,461+j*.41)
      bend=[-3+2*j,14+2*j,27+2*j][i-1]*u+beat(462+j*.36,4)*4
      g=r@q[w].inverted()@rot(Y,bend)@q[z]
      put(z,g,prev);prev=g
  else:
   if 213<=f<=246:
    # Bring the elbow under the wrist for the cheek phrase.
    u=span(215,222,241,246)
    goal=p[w]+V((.009,-.017,-.008))*u+V((.014,0,.018))*beat(241,5)
    pole=p[k]+V((.005,-.014,-.042))*u
    a,b=ik(n,k,p[n],p[k],goal,pole)
    r=rot(Y,27*u-6*beat(238,6))@rot(Z,14*u)@r
   if f>=448:
    u=span(451,455,456,463)
    goal=p[w]+V((-.014,.002,.09))*u
    start=anchor+delta@(p[n]-anchor) if f>=449 else p[n]
    if f>=449:goal+=shift
    a,b=ik(n,k,start,p[k],goal,p[k]+V((.04,.006,.015))*u)
    r=rot(Y,8*u)@r
  put(n,a);put(k,b,a);put(w,r,b)
  for nm in ['ForearmRoll','Forearm75','Forearm25','ElbowPart1']:
   z=nm+sd;v=max(weight,span(448,451,455,460))
   if v or z in last:local(z,orig[z].slerp(smoothq(z,f-.18,1.17,True),.81*v))
# Fair the fast transition using quaternion neighborhoods, with wrist rotation independent from the elbow.
series=[]
for f in range(446,464):
 s.frame_set(f);series.append({b.name:b.matrix.to_quaternion()@R[b.name].inverted()for b in B})
last={}
for f in range(447,463):
 q=series[f-446]
 for sd in ('_R','_L'):
  prev=q['Scapula'+sd]
  for nm,sigma in [('Shoulder',1.05),('Elbow',1.0),('Wrist',.84)]:
   n=nm+sd
   samples=[(a[n],np.exp(-.5*((i-f)/sigma)**2)) for i,a in enumerate(series,446) if abs(i-f)<=3]
   ref=q[n];mean=Q(sum(np.array(z)*weight*(1 if z.dot(ref)>0 else -1)for z,weight in samples)).normalized()
   value=ref.slerp(mean,.88*span(448,452,455,458))
   put(n,value,prev);prev=value
s.frame_set(1);s.render.filepath='//frames/'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('lilac-dragon-shorts-v8-review.blend'),compress=True)


