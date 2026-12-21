exec(open('../motion-v5/pass3.py').read().split('last={}')[0])
data=np.load('final.npz');names=data['n'].tolist();A=data['r'];M=data['m'];P=data['p'];last={}
digits=['Index','Middle','Ring','Pinky','Thumb']
def palm(target,side,w):
 global r
 r=r.slerp(basis(V(target),V(side))@basis(D,Y).inverted(),w)
def pose(u,amounts,fan=.0,thumb='soft',style=''):
 if u>.00001:poses.append((min(1,u),amounts,fan,thumb,style))
def fan(u,a):pose(u,[.01,.01,.01,.035],a,'wide')
def closed(u):pose(u,[.92,.98,1,1],0,'tuck' if 255<f<284 else 'keep')
def narrow(u):pose(u,[.045,.055,.075,.09],.035,'edge')
def point(u,free=False):pose(u,[0,.92,.96,.99],.04,'wide' if free else 'tuck')
def sidepass(sd,sg):
 global D,r
 D=unit('Wrist'+sd);N=V((-sg*.716,0,-.698)).normalized()
 w='Wrist'+sd;k='Elbow'+sd;r=q[w].copy()
 left=sg==1;poses=[]
 globals()['poses']=poses
 a=1-ramp(6,12)
 if a:
  palm((.18*sg,-.06,sg),(.93*sg,-.27,0),a*.78)
  narrow(a)
 # Crown arch and the hand cupped under the chin.
 chin=span(14,19,51,55)
 if left:pose(chin,[.025,.06,.09,.12] if left else [.04,.065,.085,.105],.02,'wide')
 fist=span(53,56,76,81)+span(105,109,127,131)

 ring=span(81,86,103,106) if left else span(134,139,156,161)
 if left:ring+=ramp(452,456)
 pose(ring,[0,.2,.23,.26],0,'keep','loop')
 flat=span(129,136,154,162)+span(256,261,281,285) if left else span(77,87,101,108)+span(163,169,241,250)
 if flat:
  slant=0.03+.16*sin((f-169)*.15)
  if not left and f>210:slant=-.07+.04*sin((f-216)*.45)
  z=span(180,187,239,245)
  slope=.44+.16*sin(.4*f) if f<160 else .35+.2*sin(.28*f)
  palm((sg,-.6-.43*z,slant-.035),(0,1,-slope),flat*.96)
  pose(flat,[0,.015,.025,.045],.94,'wide','plane')
 if left:
  u=span(169,174,192,196)
  point(u,True)
  point(span(165,168,171,175))
  palm((.48,-.28,-.79),(-.66,.2,-.8),span(165,168,171,175)*.84)
  palm((0,-.18,1),(.93,-.25,-.04),span(173,177,187,191)*.78)
  point(span(191,194,214,217))
  # Straight pointing finger sweeps down, across and up on the corresponding drawing changes.
  for center,wide,direction in [(196,3,(.50,-.56,-.91)),(201,3,(-.95,-.28,-.08)),(206,2,(.06,-.36,.98)),(210,3,(.1,-.32,-1))]:
   weight=beat(center,wide)
   if weight:r=Q().slerp((r@D).rotation_difference(V(direction)),(.87 if center==210 else .56)*weight)@r
  mouth=span(213,218,240,244)
  pose(mouth,[0,.93,.96,1],.0,'tuck','chin')
  fan(span(240,246,251,255),.98)
 else:
  narrow(span(243,248,254,258))
  closed(span(257,260,266,269))
  point(span(267,269,273,275))
  closed(span(273,275,281,285))
 narrow(span(284,287,290,293))
 closed(span(290,293,296,300))
 fan(span(297,300,314,320),1)
 fan(span(315,319,323,327),.49)
 closed(span(325,330,334,338))
 pose(span(334,338,344,346),[.21,.23,.25,.29],.015,'edge')
 narrow(span(343,346,347,350))
 pose(span(347,349,350,353),[.1,.12,.13,.16],.18,'soft')
 fan(span(350,353,360,364),1)
 narrow(span(364,368,375,380) if not left else span(364,368,400,405))
 if not left:
  pose(span(378,382,389,393),[.13,.87,.91,.98],0,'tuck')
  point(span(389,393,427,431))
 else:
  fan(span(401,405,406,410),.65)
  narrow(span(407,410,411,414))
  point(span(411,416,427,431))
 cue=span(411,416,427,431)if left else span(389,393,427,431)
 if cue:
  bend=beat(403,5)+beat(426,5)
  palm((sg*(.08-.92*bend),-.13,.98),(sg*.94,.21,0),cue*.94)
 if left:
  palm((-.15,-.29,-.95),(.84,.4,.05),beat(410,3)*.78)
 narrow(span(428,431,433,436))
 fan(span(435,439,446,451),.53)
 if not left:
  narrow(span(449,453,454,456))
  low=ramp(453,457)
  # The four visible digits descend together. The last phalanges turn back toward the shoe.
  palm((.075-.045*beat(460,5),-.08,-1),(.82,.53,.01),low)
  pose(ramp(453,456),[0]*4,0,'edge','drape')
 if planning:
  target[sd].append(r.copy())
  return
 amount=.75 if ((not left and 77<=f<=108) or (left and 163<=f<=216) or 388<=f<=432 or 252<=f<=286) else .34
 if (not left and 17<=f<=55) or (left and 452<=f) or ring>.6: amount=0.
 a,b,c,d,e=[target[sd][min(494,max(0,f-1+i))]for i in range(-2,3)]
 r=c.slerp(b.slerp(d,.5).slerp(a.slerp(e,.5),.18),amount)
 axis=q[k]@unit(k)
 bend=(r@D).angle(axis)
 if bend>radians(78) and amount:r=Q().slerp((r@D).rotation_difference(axis),1-radians(78)/bend)@r
 put(w,r,q[k])
 # Distribute the change in wrist twist through the existing helper chain.
 dv=(q[k].inverted()@r)@(q[k].inverted()@q[w]).inverted()
 ax=unit(k);theta=(2*np.arctan2(V((dv.x,dv.y,dv.z)).dot(ax),dv.w)+pi)%(2*pi)-pi
 for z,fac in [('Forearm25',.25),('ElbowPart1',.5),('Forearm75',.75),('ForearmRoll',1.)]:
  nm=z+sd
  local(nm,orig[nm]@Q(R[nm].inverted()@ax,float(np.clip(theta,-1.12,1.12))*fac))
 for j,digit in enumerate(digits):
  prev=[Q() for _ in poses]
  for seg in (1,2,3):
   name=digit+'Finger'+str(seg)+sd
   v=orig[name];i=seg-1
   for h,(amount,curve,fanout,thumb,style) in enumerate(poses):
    if style=='loop' and j in [0,4]:continue
    if j<4:
     sweep=[-1,-.3,.38,1][j]*fanout
     aim=rot(N,-sg*sweep*16)@rot(Y,sg*[61,139,184][i]*curve[j])
     if style=='loop':
      alpha=radians(([6,59,116],[10,61,113],[14,59,108])[j-1][i])
      vec=D*cos(alpha)+N*sin(alpha)+Y*(.017*j)
      aim=unit(name).rotation_difference(vec)
     elif style=='plane':
      aim=unit(name).rotation_difference(D+Y*sweep*.36+N*([-.045,-.12,-.21][i]+.025*j))
     elif style=='chin' and j==0:
      aim=unit(name).rotation_difference(D+Y*.015+N*.085)
     elif style=='drape':
      delay=beat(458+j*.45,3.8)
      vec=V(([-.12,-.39,-.68][i]+.028*(j-1.5)+.075*delay, [.015,.12,.22][i]+.038*(j-1.5),-1))
      aim=unit(name).rotation_difference(r.inverted()@vec)
    elif style=='plane':
     aim=unit(name).rotation_difference(D*[.28,.32,.38][i]-Y*.88-N*.17)
    elif thumb=='keep':continue
    elif thumb=='tuck':
     aim=rot(Y,sg*[28,42,57][i])@rot(N,-sg*[24,38,48][i])
    elif thumb=='edge':
     aim=unit(name).rotation_difference(D+N*[.35,.43,.45][i]+Y*[-.19,-.085,.06][i])
    elif thumb=='wide':
     aim=unit(name).rotation_difference(D*[.54,.64,.69][i]-Y*[.71,.62,.52][i]+N*.17)
    else:aim=rot(Y,sg*9)
    z=R[name].inverted()@prev[h].inverted()@aim@R[name]
    prev[h]=aim;v=v.slerp(z,amount)
   local(name,v)
target={'_L':[],'_R':[]}
for planning in [True,False]:
 for f in range(1,496):
  q={n:Q(v)@R[n].inverted()for n,v in zip(names,M[f-1])}
  orig={n:Q(v)for n,v in zip(names,A[f-1])}
  if f==1:last=orig.copy()
  for sd,sg in [('_L',1),('_R',-1)]:sidepass(sd,sg)
s.frame_set(1);s.render.filepath='//fingers/'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('revision.blend'),compress=True)
