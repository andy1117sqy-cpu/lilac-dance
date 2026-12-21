import numpy as np
exec(open('riglib.py').read())
data=dict(np.load('fit.npz'))
def pulse(a,b,c,d):return smooth((f-a)/(b-a))-smooth((f-c)/(d-c))
def switch(a,b):return smooth((f-a)/(b-a))
def curve1(*rows):
 return sample([(x[0],x[1:]) for x in rows],f)
def half(a,b):
 return sin(pi*sat((f-a)/(b-a)))**2
def feet(sg):
 # x, y in cm, Z rotation, pitch about forefoot. Independent contact schedules.
 if sg<0:
  x,y,turn,tip=curve1((1,-5,2,-6,0),(31,-5,2,-6,0),(39,-5,2,-6,0),(53,-5,2,-6,0),(58,-19,2,-13,0),(162,-19,2,-13,0),(168,-5,3,-4,0),(213,-5,3,-4,0),(217,-5,3,10,22),(222,-4,5,36,59),(240,-4,5,36,59),(244,-7,1,18,12),(251,-14,0,14,0),(267,-14,0,14,0),(271,-14,0,14,0),(275,-14,0,14,8),(282,-14,0,14,8),(285,-14,0,-12,0),(286,-14,0,-12,0),(290,-4,3,-27,0),(336,-4,3,-27,0),(341,-4,3,-3,0),(380,-4,3,-3,0),(390,-20,1,-10,0),(438,-20,1,-10,0),(446,-6,2,9,13),(450,-6,2,9,0),(452,-6,2,9,0),(458,-6,2,9,10),(495,-6,2,9,10))
  lift=half(53,58)*.038+half(162,168)*.043+half(244,251)*.024+half(282,285)*.025+half(286,290)*.036+half(336,341)*.026+half(380,390)*.043
  lift+=pulse(217,223,240,244)*.446
 else:
  x,y,turn,tip=curve1((1,5,4,6,0),(58,5,4,6,0),(65,19,4,10,0),(158,19,4,10,0),(162,5,4,3,0),(212,5,4,3,0),(218,5,4,3,0),(257,5,4,3,0),(264,1,5,5,0),(267,1,5,5,0),(273,18,2,17,0),(291,18,2,17,0),(299,6,8,-23,19),(331,6,8,-23,19),(339,6,4,5,0),(404,6,4,5,0),(411,21,4,12,0),(438,21,4,12,0),(446,6,6,17,10),(450,6,6,23,0),(452,6,6,23,0),(458,7,53,25,46),(495,7,53,25,46))
  lift=half(58,65)*.045+half(158,162)*.033+half(257,264)*.021+half(267,273)*.080+half(291,299)*.028+half(331,339)*.029+half(404,411)*.047+half(452,458)*.014
 yaw=rot(Z,turn);pitch=rot(X,tip)
 pivot=V((0,-.156,-.116))
 goal=V((.01*x,.01*y,.1165))+yaw@(pivot-pitch@pivot)
 if sg<0:
  goal+=V((-.117,-.018,0))*pulse(217,223,240,244)
 goal.z+=lift+hop
 return goal,yaw@pitch
snap=[]
for f in range(1,496):
 t=(f-1)/30;world={};pos={};i=f-1
 yaw,turn,gaze,nod,bank=data['body'][i]
 px,py=data['hip'][i];cx,cy=data['chest'][i];nx,ny=data['head'][i]
 high=pulse(214,222,241,246);fan=pulse(288,302,323,339);kneel=switch(451,458)
 dip=pulse(345,353,362,383);wide=pulse(53,66,158,168)+pulse(268,274,288,298)*.56+pulse(381,413,438,446)
 hop=max(0,1-((f-444)/6)**2)*.067
 feetmap={sg:feet(sg) for sg in (-1,1)}
 # Planar fit plus the small weight pulses that the drawing holds omit.
 yaw-=18*high+16*kneel
 pace=sin(tau*2.04*t-.32)
 hx=(px-163)*.00435+.032*high+.025*fan+.017*pulse(271,275,283,287)
 hx-=.018*pulse(57,65,100,110)
 hx=hx*(1-kneel)-.036*kneel
 hy=.010+.03*wide+.075*dip+.043*fan+.035*high+.06*kneel
 depth=.036+np.clip((py-289)*.0033,-.021,.155)+.014*pace+.017*wide+.017*fan+.032*dip
 depth=depth*(1-switch(434,439))+.025*switch(434,439)
 depth+=.028*half(431,438)
 depth=depth*(1-switch(449,458))+.543*switch(449,458)
 top=.946-depth+hop
 base=rot(Z,yaw);pelvis=base@rot(Y,-bank)
 for sg,(anchor,footq) in feetmap.items():
  off=pelvis@V((sg*.068,0,0))
  horiz=(anchor.x-hx-off.x)**2+(anchor.y-hy-off.y)**2
  top=min(top,anchor.z-off.z+sqrt(max(.08,.828**2-horiz)))
 offset=V((hx,.03+hy,top-.946))
 B['Main'].location=B['Main'].bone.matrix_local.to_quaternion().inverted()@offset;B['Main'].keyframe_insert('location',frame=f)
 put('Main',Q());put('Root_M',pelvis)
 lean=np.clip((cx-px)*.61+(nx-cx)*.28,-17,17)
 lean=lean*(1-kneel)-4*kneel
 bend=np.clip((93-(py-cy))*.64,-6,15)+3*dip+16*kneel
 for n,h in zip(['Spine1_M','Spine2_M','Chest_M'],[.43,.78,1.]):
  torso=rot(Y,float(lean)*h)@rot(Z,yaw+(turn-yaw)*h)@rot(X,bend*h)
  put(n,torso)
 tilt=float(data['roll'][i])*.81
 put('Neck_M',rot(Y,tilt*.58+lean*.3)@rot(Z,.5*(gaze+turn))@rot(X,nod*.56))
 put('Head_M',rot(Y,tilt)@rot(Z,gaze)@rot(X,nod))
 for j,(side,sg) in enumerate([('_L',1),('_R',-1)]):
  ankle,footq=feetmap[sg]
  dx=float(data['knee'][i,j]-163)*.00415
  o=start('Hip'+side)
  dev=np.clip((dx-.5*(o.x+ankle.x))*5,-.74,.74)
  pole=o+V((float(dev)+.48*sin(radians(yaw))+(.075+.17*pulse(30,35,49,54)+.14*pulse(316,323,333,337))*sg,-1,0))
  if sg==-1:pole=pole.lerp(o+V((.98,-1,.12)),high)
  pole=pole.lerp(o+(V((.46,-1,-.94)) if sg==1 else V((.29,-1,.1))),kneel)
  solve('Hip'+side,'Knee'+side,ankle,pole,(0,-1,0))
  put('Ankle'+side,footq)
  armdata=data['limbs'][i]
  x,z=armdata[4+j]*[.0043,-.0043];ex,ez=armdata[2+j]*[.0042,-.0042]
  d,curl,other,spread,thumb=data['grip'][i,j];d*=.01
  jx,jz=data['hands'][i,j]*[1,-1];jy=.04
  up=smooth((z-.02)/.34);across=smooth((.145-sg*x)/.14)
  reach=across*smooth((d-.08)/.15)
  put('Scapula'+side,torso@rot(Z,-sg*reach*23)@rot(Y,-sg*up*21))
  ctr=.5*(pos['Scapula_L']+pos['Scapula_R']) if False else pos['Chest_M']+torso@V((0,.047,.103))
  origin=start('Shoulder'+side)
  # Manually separate the layers where the drawing hides depth.
  ed=.066+.37*d
  if z<-.20:
   x+=sg*.055*smooth((.28-sg*x)/.1)*smooth((-.20-z)/.11)
   ed=.04
  if sg==-1:
   x-=.035*pulse(15,18,52,55)
   z+=.039*pulse(15,18,52,55)
   jx+=.45*pulse(15,18,52,55)
   jy+=.95*pulse(132,134,135,137)
   ed-=.05*fan
   x+=.055*fan
   z+=.055*fan
   x-=.034*pulse(363,368,379,382)
   ed+=.046*pulse(363,368,379,382)
   z-=.058*pulse(364,368,379,382)
   x-=.045*pulse(430,433,435,436)
   x=x*(1-kneel)+.084*kneel;z=z*(1-kneel)-.241*kneel
   d=d*(1-kneel)+.39*kneel
   jz=jz*(1-kneel)-kneel;jx=jx*(1-kneel)+.15*kneel
  else:
   x+=.023*pulse(16,19,52,55)
   z+=.024*pulse(16,19,52,55)
   jy+=1.6*pulse(186,190,195,200)+1.5*pulse(209,212,214,216)
   z+=.03*pulse(218,222,242,245)
   x-=.045*high
   x-=.046*fan;z+=.033*fan
   x+=.026*pulse(364,368,379,382)
   x+=.045*pulse(430,433,435,436)
   x+=.025*kneel;z+=.025*kneel
  if min(abs(f-338),abs(f-341))<6:
   x+=sg*.075*pulse(333,338,341,346);d+=.065*pulse(333,338,341,346)
  if 53<=f<=80 or 105<=f<=133 or 385<=f<=430:
   jx+=.39*sin(2*pi*5.7*t)*sg
  if 171<=f<=187 and j==0:jx+=.29*sin(2*pi*4*t)
  ex+=sg*.072*across;ez-=.05*across
  if sg==1:
   ex+=.088*pulse(169,173,185,188)
   x+=.063*pulse(169,173,185,188)
   d+=.086*pulse(169,173,185,188)
   x+=.14*pulse(266,269,275,281)
   x+=.17*pulse(430,433,435,437)
   d+=.088*pulse(430,433,435,437)
  else:
   x-=.11*pulse(245,249,254,256)
   x+=.118*kneel
   z+=.066*kneel
   jy+=.37*kneel
  ears=pulse(333,338,343,347)
  z+=ears*.088
  ex+=sg*ears*.096;ez+=.13*ears
  jz-=.59*ears
  # Closed hands fall inward below the chin.
  cross=pulse(363,368,378,382)
  x-=sg*.037*cross*switch(365,370)
  z+=cross*switch(365,370)*(.049 if sg==-1 else .019)
  if sg==1:
   z+=.091*(1-switch(5,9))
   jz+=.8*(1-switch(5,9))
   z+=.05*high;x-=.038*high
   jx=jx*(1-kneel)-kneel*.95;jz=jz*(1-kneel)+.03*kneel
   x+=.012*kneel;z-=.033*kneel
   z+=.046*pulse(439,442,446,449)
  else:
   z+=.065*high;x-=.089*high
   ed-=.077*high
   x=x*(1-kneel)+.095*kneel;d=d*(1-kneel)+.56*kneel
   z=z*(1-kneel)-.242*kneel
   jz=jz*(1-kneel)-kneel;jx=jx*(1-kneel)+.06*kneel
   jy=jy*(1-kneel)
   z+=.055*pulse(439,442,446,449)
  target=ctr+V((x,-d,z));pole=ctr+V((ex,-ed,ez))
  if sg==1:
   d+=.122*pulse(167,172,184,188)
   x+=.032*pulse(167,172,184,188)
   ex+=.055*pulse(167,172,184,188)
   x+=.10*pulse(427,430,432,435)
   x+=.04*(pulse(324,330,334,338)+pulse(360,364,366,368))
  else:
   x-=.045*pulse(452,457,496,497)
   z+=.125*kneel
   jz-=.34*kneel
   jy+=.42*kneel
   x-=.07*pulse(427,430,432,435)
   d+=.045*pulse(328,331,334,337)
  ed+=.10*pulse(334,338,343,346)
  ex+=sg*.076*pulse(334,338,343,346)
  n='Elbow'+side;wrist='Wrist'+side
  # Work in the animated chest space, enforcing lateral clearance of the arm.
  inv=torso.inverted()
  loc=inv@(target-ctr);el=inv@(pole-ctr)
  fac=smooth((.11-loc.z)/.15)*smooth((.26-sg*loc.x)/.18)
  el.x+=sg*(.145*fac+.045)
  if loc.z<.07 and sg*loc.x<.145:loc.y=min(loc.y,-.18)
  pole=ctr+torso@el
  target=ctr+torso@loc
  fore=solve('Shoulder'+side,n,target,pole,(0,1,0))
  aim=V((jx,-jy,jz)).normalized()
  if curl>.5:aim=aim.lerp(fore,curl*.8).normalized()
  q=fore.rotation_difference(aim)
  if q.angle>.99:q=Q(q.axis,.99)
  aim=q@fore
  palm=V((-.54*sg*(1-spread),-1,-.14))
  handq=basis(aim,palm)@basis(axis(wrist),V((-sg,0,-1))).inverted()
  put('ElbowPart1'+side,world[n].slerp(handq,.52));put(wrist,handq)
  for digit,h in zip(['Index','Middle','Ring','Pinky','Thumb'],[-1,-.28,.4,1,0]):
   amount=thumb*.5 if digit=='Thumb' else curl if digit=='Index' else other
   finger=handq@rot((-sg,0,-1),-sg*spread*h*16)
   for seg,angle in enumerate([64,81,49],1):
    finger=finger@rot(Y,sg*angle*amount);put(digit+'Finger'+str(seg)+side,finger)
 lag=data['body'][max(0,i-4),1]-turn
 for name,block in waves:
  key(block,dict(ease=wide**.5,drift=.36*sin(5*t-.6)+lag*.008+.18*sin(9*t),trail=.32+.16*sin(6*t)+.3*kneel,lift=.12+.57*high+.69*kneel+.22*dip,swing=.25*sin(6*t),flare=.17+.42*wide+.22*high+.15*kneel+.38*hop)[name])
 for n in ['face','face_outline']:
  ks=bpy.data.objects[n].data.shape_keys.key_blocks
  key(ks['smile'],.49+.10*sin(5*t)+.16*kneel);key(ks['blink'],sum(bell(u,.062) for u in [.81,2.76,5.32,8.5,11.82,14.37,16.26]))
  key(ks['blink_L'],pulse(221,226,231,235)+pulse(460,465,475,479))
 zoom=pulse(16,29,47,56)+pulse(216,224,240,254)+pulse(362,376,416,431)
 cam.data.ortho_scale=2.125+.23*bell(.28,.23)+.14*(1-switch(4,10))+.37*bell(14.66,.28)+.085*bell(2.73,.15)-.11*zoom-.46*switch(452,465);cam.data.keyframe_insert('ortho_scale',frame=f)
 cam.location.z=1.512+.012*zoom+.066*bell(14.79,.2)-.28*switch(451,464);cam.keyframe_insert('location',frame=f)
 snap.append(world.copy())
exec(open('bake.py').read())

