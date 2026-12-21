import bpy,os,sys
from math import *
from mathutils import Vector as V,Quaternion as Q,Matrix
exec(open('poses.py').read());exec(open('stage.py',encoding='utf8').read())
rig=bpy.data.objects['rig'];B=rig.pose.bones
rig.animation_data_clear()
for o in s.objects:
 for mod in o.modifiers:
  if mod.type=='ARMATURE':mod.use_deform_preserve_volume=True
def sat(x):return min(1,max(0,x))
def smooth(x):x=sat(x);return x*x*(3-2*x)
def sample(seq,t):
 for (a,u),(b,w) in zip(seq,seq[1:]):
  if t<=b:return tuple(i+(j-i)*smooth((t-a)/(b-a)) for i,j in zip(u,w))
 return seq[-1][1]
def ramp(a,b):return smooth((t-a)/(b-a))
def hold(a,b,c,d):return ramp(a,b)-ramp(c,d)
def bell(a,w):return exp(-((t-a)/w)**2)
X=(1,0,0);Y=(0,1,0);Z=(0,0,1)
def rot(axis,d):return Q(axis,radians(d))
def basis(a,b):
 a=a.normalized();c=a.cross(b).normalized();return Matrix((a,c.cross(a),c)).transposed().to_quaternion()
prev={}
def put(n,q):
 b=B[n];rest=b.bone.matrix_local.to_quaternion()
 par=b.parent
 pq=world[par.name] if par else Q()
 pos[n]=pos[par.name]+pq@(b.bone.head_local-par.bone.head_local) if par else offset.copy()
 world[n]=q
 l=rest.inverted()@pq.inverted()@q@rest
 if n in prev and prev[n].dot(l)<0:l.negate()
 prev[n]=l;b.rotation_mode='QUATERNION';b.rotation_quaternion=l;b.keyframe_insert('rotation_quaternion',frame=f)
def start(n):
 b=B[n];par=b.parent;return pos[par.name]+world[par.name]@(b.bone.head_local-par.bone.head_local)
def axis(n):return (B[n].bone.tail_local-B[n].bone.head_local).normalized()
def solve(n,k,goal,pole,ref):
 o=start(n);a=B[n].bone.length;b=B[k].bone.length
 u=(goal-o).normalized();d=min(a+b-.00008,max(.078,(goal-o).length))
 h=(a*a-b*b+d*d)/(2*d);g=pole-o;side=(g-u*u.dot(g)).normalized()
 mid=o+u*h+side*sqrt(max(0,a*a-h*h))
 vec=o+u*d-mid
 for name,vv in [(n,mid-o),(k,vec)]:
  put(name,basis(vv,side)@basis(axis(name),V(ref)).inverted())
 return vec.normalized()
def key(block,v):
 block.value=v;block.keyframe_insert('value',frame=f)
waves=[]
for name in ['hair','hair_outline','skirt','skirt_outline']:
 o=bpy.data.objects.get(name)
 if not o:continue
 hair='hair' in name
 if not hair:
  o.vertex_groups.clear();o.vertex_groups.new(name='Root_M').add(list(range(len(o.data.vertices))),1,'REPLACE')
 if not o.data.shape_keys:o.shape_key_add(name='Basis')
 if hair:
  for v in o.data.shape_keys.key_blocks[0].data:
   x,y,z=v.co
   v.co.y+=smooth((1.51-z)/.245)*max(0,.224-y)*.92
   v.co.x+=x*.11*smooth((1.49-z)/.18)
  for v,bv in zip(o.data.vertices,o.data.shape_keys.key_blocks[0].data):v.co=bv.co
 if not hair:
  for v in o.data.shape_keys.key_blocks[0].data:
   x,y,z=v.co
   a=smooth((1-z)/.105)*(1-.73*smooth((.86-z)/.21))
   v.co.x+=x*.175*a;v.co.y+=(y+.022)*.22*a
  for v,bv in zip(o.data.vertices,o.data.shape_keys.key_blocks[0].data):v.co=bv.co
 for mode in (['drift','trail'] if hair else ['lift','swing','flare','ease']):
  block=o.shape_key_add(name=mode,from_mix=False);block.slider_min=-1
  for v in block.data:
   x,y,z=v.co;w=sat((1.35-z)/.55)**1.6 if hair else sat((.976-z)/.36)**1.45
   if mode=='drift':v.co.x+=.09*w
   if mode=='trail':v.co.y+=.065*w
   if mode=='lift':
    a=sat((.065-y)/.22);u=sat((1.009-z)/.4)
    front=smooth((.11-y)/.258)
    side=smooth((.18-y)/.27)
    v.co.y-=(.32*side+.042)*u-.034*smooth((y-.04)/.09)*smooth(u*4)
    v.co.z+=front*(.46*min(1,u*1.36)-.145*smooth((u-.72)/.28))
    v.co.x+=x*.09*w
   if mode=='ease':
    a=smooth((.96-z)/.20)
    v.co.x+=x*.12*a
    v.co.y-=.052*a*smooth((.1-y)/.19)
   if mode=='swing':v.co.x+=.047*w
   if mode=='flare':v.co.x+=x*.32*w;v.co.y+=(y+.02)*.35*w-.043*w
  waves.append((mode,block))
bodykeys=[(0,(0,0,0)),(.7,(0,0,0)),(1.24,(24,4,-6)),(1.75,(19,4,-6)),(2,(-9,-6,1)),(2.5,(-12,-6,-5)),(2.91,(-19,-7,-8)),(3.45,(-14,-6,-6)),(3.82,(16,7,6)),(4.25,(7,4,0)),(4.6,(16,7,6)),(5.22,(17,6,7)),(5.48,(0,0,0)),(5.84,(-6,0,-6)),(6.46,(0,0,0)),(7.05,(0,0,0)),(7.48,(34,6,-7)),(8.07,(32,6,-6)),(8.35,(18,2,5)),(8.6,(-10,-4,-4)),(9,(0,0,0)),(9.3,(8,7,-8)),(9.6,(-13,2,0)),(9.98,(-26,0,3)),(10.29,(-42,0,4)),(10.73,(-27,0,-4)),(11.22,(0,0,0)),(11.86,(0,0,0)),(12.48,(14,3,-5)),(12.94,(0,1,0)),(13.26,(-13,-5,-6)),(13.65,(-7,-5,4)),(14.13,(9,4,-3)),(14.47,(15,3,6)),(14.75,(0,0,0)),(15,(6,0,0)),(15.38,(31,-3,0))]
snap=[]
for f in range(1,496):
 t=(f-1)/30;world={};pos={}
 beat=cos(tau*2.04*(t-.12));sway=sin(tau*1.02*t)
 wide=hold(1.74,2.12,5.26,5.56)+hold(9.04,9.45,9.72,10.03)*.66+hold(12.65,13.44,14.47,14.82)
 lift=hold(7.13,7.46,8.05,8.44);sit=ramp(15.01,15.36)
 dip=bell(11.94,.24)+.51*bell(5.34,.13)+.48*bell(14.48,.11)
 hop=max(0,1-((t-14.824)/.173)**2)
 yaw,shift,lean=sample(bodykeys,t)
 depth=.048+.017*beat+.022*wide+.084*dip+.455*sit+.035*bell(15.29,.1)
 offset=V((shift*.01+.015*sway*(1-sit),.023*dip+.11*sit,.118*hop-depth))
 B['Main'].location=B['Main'].bone.matrix_local.to_quaternion().inverted()@offset;B['Main'].keyframe_insert('location',frame=f)
 put('Main',Q());base=rot(Z,yaw);put('Root_M',base@rot(Y,2*sway*(1-sit)))
 for n,a in zip(['Spine1_M','Spine2_M','Chest_M'],[.33,.67,1]):
  torso=base@rot(Y,a*(lean+1.5*sway))@rot(X,a*(6*dip+11*sit+2*sin(9*t)))
  put(n,torso)
 put('Neck_M',rot(Z,yaw*.75)@rot(Y,lean*.9))
 put('Head_M',rot(Z,yaw*.46+3*sway)@rot(Y,lean*1.32+6*sin(5*t)+6*lift)@rot(X,4*beat+7*dip-12*bell(10.29,.32)))
 arms=sample(keys,t)
 for side,sg,hand in [('_L',1,arms[12:]),('_R',-1,arms[:12])]:
  step=hold(1.76,1.9,1.9,2.11)+hold(5.26,5.4,5.4,5.58)+hold(12.79,13.05,13.05,13.42)
  ankle=V((sg*(.068+.17*wide),.031,.116+.118*hop+.044*step))
  ankle=base@ankle
  if sg==-1:ankle+=V((.086,.014,.46))*lift
  ankle+=V((.06,-.024,0))*sit
  pole=start('Hip'+side)+base@V((sg*(.06+.12*wide-.055*sit),-1,0))
  solve('Hip'+side,'Knee'+side,ankle,pole,(0,-1,0))
  put('Ankle'+side,base@rot(Z,sg*(6+6*wide))@rot(X,28*lift*(sg<0)+12*hop))
  x,d,z,a,b,c,i,j,k,curl,other,spread=hand
  if sg==-1:
   d+=14*sit;z+=34*sit;b+=7*sit;k+=.85*sit;j+=sit
  else:
   d+=5*sit;z+=4*sit
  d+=4*(hold(10.76,10.87,11.12,11.2)+hold(12.15,12.23,12.59,12.7))
  b+=5*(hold(10.76,10.87,11.12,11.2)+hold(12.15,12.23,12.59,12.7))
  d+=13*hold(11.16,11.27,11.49,11.55)
  x+=sg*5*hold(11.16,11.27,11.49,11.55)
  x+=sg*12*bell(8.22,.115)+sg*5*bell(14.44,.095)
  z+=9*bell(8.23,.096)+15*bell(14.395,.052)
  x+=sg*13*(hold(11.63,11.81,12.1,12.23)+bell(14.46,.07))
  if z < -25 and abs(x)<25:
   d+=max(0,1-abs(x)/25)*smooth((-25-z)/10)*21
  d+=5*hold(.55,.68,1.69,1.8)*(sg<0)
  shake=hold(1.91,2,2.57,2.68)+hold(3.6,3.72,4.29,4.42)+hold(13.28,13.4,14.16,14.28)
  flick=sin(tau*5.1*t)*shake
  z+=sg*2.4*flick;i+=.55*flick
  if sg==1 and 5.7<t<7.3:i+=.36*sin(30*t)
  put('Scapula'+side,torso@rot(Y,-sg*max(0,z)*.45))
  ctr=pos['Chest_M']+torso@V((0,.047,.103))
  def target(x,d,z):return ctr+torso@V((x,-d,z))*.01
  # Keep the elbows outside the ribcage when crossing to the opposite side
  a+=sg*(14+23*bell(8.37,.112)+23*hold(9.67,9.76,10.03,10.12))*smooth((10-sg*x)/9)*smooth((d-10)/9)*smooth((19-z)/16)
  weave=hold(10.75,10.855,11.13,11.23)+hold(12.065,12.18,12.68,12.82)+hold(14.18,14.265,14.36,14.435)
  if sg<0:
   d+=10*weave-3*bell(12.225,.056)+10*hold(12.82,12.9,13.32,13.43)
   b+=2*weave;c-=15*weave+16*bell(12.225,.065);a-=14*weave;x-=3*weave
   x-=4*hold(10.71,10.77,10.88,11)
  else:
   d+=6*hold(10.58,10.73,10.85,10.94)
   x+=4*weave+8*bell(14.33,.06)+7*hold(9.63,9.74,10.02,10.12)+4*hold(10.65,10.75,10.88,11)
   z-=5*hold(12.78,12.88,13.34,13.48)
  n='Elbow'+side;w='Wrist'+side
  # Bring shoulders forward when reaching across the body
  reach=.63*bell(14.33,.078)+hold(8.28,8.35,8.39,8.48)*(sg<0)+(sg>0)*hold(9.62,9.73,10.01,10.13)+hold(10.7,10.81,11.08,11.17)+hold(12.17,12.25,12.61,12.72)
  put('Scapula'+side,torso@rot(Z,-sg*18*reach)@rot(Y,-sg*max(0,z)*.45))
  fore=solve('Shoulder'+side,n,target(x,d,z),target(a,b,c),(0,1,0))
  aim=torso@V((i,-j,k)).normalized()
  q=fore.rotation_difference(aim)
  if q.angle>1.05:q=Q(q.axis,1.05)
  aim=q@fore
  palm=torso@V((-.65*sg*(1-spread),-1,-.22))
  handq=basis(aim,palm)@basis(axis(w),V((-sg,0,-1))).inverted()
  put('ElbowPart1'+side,world[n].slerp(handq,.55))
  put(w,handq)
  for digit,h in zip(['Index','Middle','Ring','Pinky','Thumb'],[-1,-.25,.45,1,0]):
   bend= curl if digit=='Index' else other
   if digit=='Thumb':bend*=.42
   finger=handq@rot((-sg,0,-1),-sg*spread*h*14)
   for seg,angle in enumerate([62,81,46],1):
    finger=finger@rot(Y,sg*angle*bend)
    put(digit+'Finger'+str(seg)+side,finger)
 for name,block in waves:
  key(block,dict(ease=wide**.5,drift=.4*sin(5*t-.6)+.18*sin(9*t)+.28*lift,trail=.29+.18*sin(6*t)+.34*sit,lift=.07+.69*lift+.925*sit+.22*dip+.045*beat*(1-sit),swing=.38*sin(6*t-.6),flare=.21+.53*wide+.2*lift+.10*sit+.12*sin(12*t-.7)+.4*hop)[name])
 for n in ['face','face_outline']:
  ks=bpy.data.objects[n].data.shape_keys.key_blocks
  key(ks['smile'],.54+.12*sway);key(ks['blink'],sum(bell(i,.059) for i in [.89,2.65,5.36,8.32,11.85,14.44,16.28]))
  key(ks['blink_L'],hold(7.49,7.61,7.75,7.88)+hold(15.51,15.65,15.91,16.03))
 zoom=hold(.55,.98,1.55,1.85)+hold(7.27,7.53,8,8.35)+hold(12.01,12.37,13.93,14.42)
 cam.data.ortho_scale=2.09+.20*bell(.27,.24)+.125*bell(14.68,.17)-.145*zoom+.19*hop-.41*sit;cam.data.keyframe_insert('ortho_scale',frame=f)
 cam.location.z=1.512+.017*zoom+.085*hop-.224*sit;cam.keyframe_insert('location',frame=f)
 snap.append(world.copy())
# Symmetric rotation smoothing, strongest only at rapid changes of direction.
def angle(a,b):
 return degrees(2*acos(min(1,abs(a.dot(b)))))
for sd in ['_L','_R']:
 for bone in ['Shoulder','Elbow','Wrist']:
  n=bone+sd
  qs=[row[n] for row in snap]
  for it in range(4):
   tmp=qs.copy()
   for i in range(1,len(qs)-1):
    left,q,right=qs[i-1:i+2]
    speed=max(angle(left,q),angle(q,right))
    alpha=.48*smooth((speed-19)/44)
    if it==0:alpha=max(alpha,.15)
    tmp[i]=q.slerp(q.slerp(left,.5).slerp(q.slerp(right,.5),.5),alpha*2)
   qs=tmp
  for row,q in zip(snap,qs):row[n]=q
prev={}
for f,world in enumerate(snap,1):
 for sd in ['_L','_R']:
  for n in ['Shoulder','Elbow','Wrist']:
   put(n+sd,world[n+sd])
  put('ElbowPart1'+sd,world['Elbow'+sd].slerp(world['Wrist'+sd],.55))
s.frame_set(1)
for name,t0 in [('Crown',.68),('Double shake',1.94),('Shade',2.9),('Point',5.83),('Lift',7.46),('Fan',10.13),('Cross',12.26),('Hop',14.82),('Wink',15.65)]:
 s.timeline_markers.new(name,frame=1+round(t0*30))
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  area.spaces.active.region_3d.view_perspective='CAMERA'
  area.spaces.active.overlay.show_overlays=False
r.filepath='//final-frames/'
r.resolution_x=1080;r.resolution_y=1728;s.eevee.taa_render_samples=12
bpy.ops.file.pack_all()
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('review/lilac-dragon-dance.blend'),compress=True)


