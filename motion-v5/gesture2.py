# Gesture keys are on the character's anatomical sides, after reversing the mirrored tutorials.
digits=['Index','Middle','Ring','Pinky','Thumb']
def gesture(sd,sg):
 n,k,wr='Shoulder'+sd,'Elbow'+sd,'Wrist'+sd
 o=p[n];h=p[k];w=p[wr];head=p['Head_M']
 D=V((sg*.698,0,-.716)).normalized();N=V((-sg*.716,0,-.698)).normalized()
 eye=(span(81,86,103,107) if sg==1 else span(134,138,157,161))
 final=finish if sg==1 else 0
 ring=eye+final
 fist=span(54,57,77,81)+span(105,109,129,132)
 index=span(169,174,240,244) if sg==1 else span(258,262,267,271)
 cue=span(390,395,427,432) if sg==-1 else span(406,412,427,431)
 fans=span(297,301,314,321)
 pinch=span(314,318,323,327)
 crosshand=span(366,370,376,380)
 crosshand=min(1,crosshand)
 chin=span(16,20,51,55)
 wide=span(436,439,447,451)
 bowhand=span(346,350,359,364)
 alt=(sin((f-58.5)*pi/2.55) if f<95 else -sin((f-108)*pi/2.55))*sg
 shift=V((0,0,0));el=V((0,0,0))
 r=q[wr].copy()
 def orient(a,b,weight):
  nonlocal r
  if weight>0:
   tar=basis(V(a),V(b))@basis(D,N).inverted()
   r=r.slerp(tar,min(weight,1))
 if sg==1:
  shift+=(head+V((.096,-.209,-.104))-w)*chin*.87
  orient((-1,-.08,.015),(0,.08,1),chin*.98)
  shift+=(head+V((.153,-.199,-.033))-w)*high*.88
  orient((-.97,-.14,.08),(0,-.8,.4),high*.78)
  shift.z+=.047*span(184,189,202,207)
  shift.y-=.055*span(184,188,199,206)
  orient((.02,-.1,1),(-1,0,0),span(171,175,181,186)*.8)
  # The straight-ahead point keeps the rigged V4 palm roll through foreshortening.
 else:
  orient((.99,-.02,-.24),(0,.15,-1),chin*.79)
  shift+=V((.038,-.021,.048))*chin
  shift+=V((-.012,-.017,.027))*high
  orient((-.9,.1,-.3),(0,0,-1),high*.48)
  shift.x+=.028*span(268,273,281,286)
 if ring:
  # Place the hollow formed by thumb and index over the eye in projection.
  tap=(beat(87,5)+beat(101,5)) if sg==1 else (beat(140,5)+beat(153,5))
  target=head+V((sg*(.121+.013*(1-tap)),-.217,.081+.009*tap))
  shift+=(target-w)*ring*.95
  el+=V((sg*.045,-.042,.035))*ring
  orient((-sg,-.04,.29),(0,.01,-1),ring)
 if fist:
  shift+=V((sg*(.014+.023*alt),-.045+.027*alt,.055+.037*alt))*fist
  el+=V((sg*.04,-.016,.043+.048*alt))*fist
 if crosshand:
  shift+=V((-sg*.042,-.021 if sg==1 else -.08,.065))*crosshand
  orient((-sg,-.08,.38),(0,.8,-.4),.72*crosshand)
 if fans:
  shift+=V((-.026 if sg==-1 else .031,-.023,.037))*fans
  orient((-.28,-.09,1) if sg==-1 else (-.88,-.18,.44),(.2,-1,0),fans*.48)
 if cue:
  shift+=V((sg*.031,-.029,.062+(.026 if sg==1 else -.026)*sin((f-408)*.5)))*cue
  orient((sg*.39,-.07,1),(-sg,-.18,0),cue*.72)
 if bowhand:
  shift+=V((sg*.028,-.08,.038))*bowhand
  orient((sg*.82,-.55,-.54),(0,-1,.84),bowhand*.75)
 shift+=V((sg*.06,-.034,.042))*wide
 if sg==-1:
  shift+=V((-.122,-.029,.03))*span(80,86,103,108)
  shift+=V((.032,.032,.02))*beat(292,3.5)
  shift+=V((-.023,-.081,.005))*span(376,380,382,385)
  shift+=V((-.015,-.045,.005))*span(387,391,401,407)
 else:
  shift+=V((.111,-.031,.035))*span(132,137,156,161)
  shift+=V((-.02,-.04,0))*beat(292,3)
  shift+=V((.025,-.062,.015))*beat(363,3)
  shift+=V((.042,.012,-.012))*span(377,381,401,407)
 # Keep the elbow plane stable close to full extension.
 if shift.length>.00001:
  delta=(w-o).normalized()
  oldpole=h-o-delta*(h-o).dot(delta)
  a,b=ik(n,k,o,h,w+shift,o+oldpole.normalized()*.26+el)
  put(n,a,q['Scapula'+sd]);put(k,b,a)
  follow=(b@q[k].inverted())@q[wr]
  r=follow.slerp(r,.8)
 else:
  a,b=q[n],q[k];local(n,original[n]);local(k,original[k])
 put(wr,r,b)
 # Redistribute just the axial change across the V4 helper chain.
 ax=unit(k)
 delta=(b.inverted()@r)@(q[k].inverted()@q[wr]).inverted()
 angle=2*np.arctan2(V((delta.x,delta.y,delta.z)).dot(ax),delta.w)
 angle=(angle+pi)%(2*pi)-pi
 twist=float(np.clip(angle,-1.22,1.22))
 for label,frac in [('Forearm25',.25),('ElbowPart1',.5),('Forearm75',.75),('ForearmRoll',1.)]:
  bone=label+sd
  local(bone,original[bone]@Q(R[bone].inverted()@ax,twist*frac))
 # Distinct curls, spread and thumb opposition. Segment angles are cumulative in the palm frame.
 profiles=[]
 def add(weight,curls,spread=0,style=''):
  if weight>.0001:profiles.append((min(1,weight),curls,spread,style))
 add(span(1,2,6,9),[.04,.03,.035,.07,.15],.08)
 add(chin,[.02,.06,.09,.13,.06] if sg==1 else [.08,.13,.16,.19,.18],.12)
 add(fist,[.92,.98,1,1,.51],0,'fist')
 add(ring,[0,.21,.26,.31,0],.22,'circle')
 add(index,[.02,.91,.98,1,.03],.08)
 add(span(241,244,250,255) if sg==1 else 0,[.02,.03,.09,.12,.1],.94)
 add(span(271,275,281,286) if sg==-1 else 0,[.93,1,1,1,.48],0,'fist')
 add(span(286,289,292,295),[.02,.03,.09,.12,.04],.22)
 add(span(291,294,297,300),[.95,1,1,1,.48],0,'fist')
 add(fans,[.025,.01,.02,.045,.05],1)
 add(pinch,[.03,.94,1,.97,.06],.03)
 add(span(323,327,330,334),[.95,.98,1,1,.5],0,'fist')
 add(bowhand,[.09,.07,.11,.15,.13],.67)
 add(crosshand,[.06,.05,.08,.1,.1],.29)
 add(cue,[.94,1,1,.025,.075],.12,'pinky')
 add(wide,[.01,.015,.02,.025,.045],1)
 for j,digit in enumerate(digits):
  prevs=[Q() for _ in profiles]
  for seg in range(1,4):
   name=digit+'Finger'+str(seg)+sd
   v=original[name].copy()
   for ci,(weight,curls,spread,style) in enumerate(profiles):
    sweep=[-1,-.26,.4,1,0][j]*spread
    aim=rot(N,-sg*sweep*16)@rot(Y,sg*[61,139,184][seg-1]*curls[j])
    if style=='circle' and j in (0,4):
     z=([13,81,143] if j==0 else [41,20,-5])[seg-1]
     b0=B[name].bone;rest=unit(name)
     to=D*cos(radians(z))+N*sin(radians(z))+Y*([-.028,-.022,-.01] if j==0 else [-.115,.065,.065])[seg-1]
     aim=rest.rotation_difference(to.normalized())
    if j==4 and style in ('fist','pinky'):
     aim=rot(Y,sg*[28,42,57][seg-1])@rot(N,-sg*[24,38,48][seg-1])
    a=R[name].inverted()@prevs[ci].inverted()@aim@R[name]
    prevs[ci]=aim;v=v.slerp(a,weight)
   local(name,v)

