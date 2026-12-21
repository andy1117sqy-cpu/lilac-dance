import bpy,os,numpy as np
from mathutils import Vector as V,Quaternion as Q,Matrix
from math import radians,sin,cos,pi,sqrt
s=bpy.context.scene;O=s.objects;B=O['rig'].pose.bones
R={b.name:b.bone.matrix_local.to_quaternion() for b in B}
X,Y,Z=V((1,0,0)),V((0,1,0)),V((0,0,1))
def rot(a,d):return Q(a,radians(d))
def unit(n):return (B[n].bone.tail_local-B[n].bone.head_local).normalized()
def clamp(x):return min(1,max(0,x))
def smooth(u):u=clamp(u);return u*u*(3-2*u)
def ramp(a,b):return smooth((f-a)/(b-a))
def span(a,b,c,d):return ramp(a,b)-ramp(c,d)
def beat(center,w):return .5-.5*cos(pi*2*clamp((f-center+w)/(2*w)))
def basis(a,b):
 a=a.normalized();n=a.cross(b).normalized();return Matrix((a,n.cross(a),n)).transposed().to_quaternion()
def put(n,world,parent=None):
 if parent is None:parent=q[B[n].parent.name]
 local(n,R[n].inverted()@parent.inverted()@world@R[n])
def local(n,r):
 pb=B[n]
 if n in last and last[n].dot(r)<0:r.negate()
 pb.rotation_mode='QUATERNION';pb.rotation_quaternion=r;pb.keyframe_insert('rotation_quaternion',frame=f,group=n);last[n]=r.copy()
def ik(n,k,o,h,g,pole):
 u=(g-o).normalized();l1=B[n].bone.length;l2=B[k].bone.length
 dist=max(.061,min(l1+l2-.00004,(g-o).length));d=(l1*l1-l2*l2+dist**2)/(2*dist)
 a=pole-o;orth=(a-u*a.dot(u)).normalized()
 m=o+u*d+orth*sqrt(max(0,l1*l1-d*d))
 ra=(h-p[n]).rotation_difference(m-o)@q[n]
 rb=(q[k]@unit(k)).rotation_difference(o+dist*u-m)@q[k]
 return ra,rb
last={};series=[]
for f in range(1,496):
 s.frame_set(f)
 series.append(({b.name:b.head.copy() for b in B},{b.name:b.matrix.to_quaternion()@R[b.name].inverted() for b in B},{b.name:b.rotation_quaternion.copy() for b in B},B['Main'].location.copy()))
exec(open('gesture2.py').read())
for f,(p,q,original,location) in enumerate(series,1):
 # Explicit timing of hip accents and knee compression. Retain world contacts from the previous bake.
 crown=span(17,27,50,57);shake=span(52,61,76,84)+span(105,112,129,135)
 shade=span(79,87,103,110);answer=span(130,139,155,162)
 high=span(215,223,239,245);fan=span(288,300,326,338)
 bow=span(344,352,360,371);cross=span(362,369,377,386)
 turn=span(381,390,402,411);finish=span(451,460,496,497)
 lateral=-.034*crown-.027*span(56,64,75,82)+.047*shade-.023*span(105,111,123,130)+.056*answer
 lateral+=.033*span(182,190,205,215)-.011*high-.022*span(258,265,270,275)+.023*span(273,279,282,286)
 lateral+=.03*fan+.036*cross-.056*turn+.049*span(409,416,428,436)
 # A distinct second compression under the arch, fan and chest cross. Quick recovery beats.
 sink=.032*crown+.034*beat(45,8)+.025*beat(61,6)+.019*beat(74,6)+.018*beat(91,7)+.022*beat(113,6)+.02*beat(126,6)+.021*beat(142,7)
 sink+=.027*beat(161,6)+.023*beat(191,7)+.030*beat(207,7)+.022*beat(260,5)+.02*beat(275,6)
 sink+=.039*fan+.036*beat(307,8)+.024*beat(322,7)+.034*beat(331,6)+.018*bow-.047*cross
 sink+=.023*beat(388,6)+.026*beat(406,6)+.023*beat(420,6)+.039*beat(435,5)+.025*beat(451,4)
 offset=V((lateral,.018*crown+.021*fan,-sink))
 B['Main'].location=location+R['Main'].inverted()@offset;B['Main'].keyframe_insert('location',frame=f,group='Main')
 # Upper spine counterbalances the hips. Head turn leads the pointing hand.
 tilt=4.5*crown-8*shade+6*answer-4*span(186,194,206,212)-4*high+6*bow-6*cross+6*turn-5*span(408,416,428,433)
 pitch=4*crown+3.8*shade+3.5*answer+6*span(185,190,209,214)-4.2*high-7*fan+8*bow-4*cross
 yaw=-7*crown+5*high-8*fan-14*turn+9*span(411,421,429,436)
 torso=rot(Z,yaw)@rot(Y,tilt)@rot(X,pitch)
 parent=q['Root_M']
 for n,h in [('Spine1_M',.31),('Spine2_M',.65),('Chest_M',1)]:
  r=Q().slerp(torso,h)@q[n];put(n,r,parent);parent=r
 glance=rot(Z,-9*turn+6*high+6*beat(277,10)-6*beat(315,11))@rot(Y,3*crown-6*shade+5*answer+7*high-9*bow+5*cross)@rot(X,-5*beat(310,12)+4*beat(355,9)-4*beat(396,9))
 put('Head_M',glance@torso@q['Head_M'],torso@q['Neck_M'])
 for sd,sg in [('_L',1),('_R',-1)]:
  hip,knee,ankle=['Hip'+sd,'Knee'+sd,'Ankle'+sd]
  toe= (16*crown+9*span(58,61,63,66)+6*beat(411,5)) if sg==1 else 0
  foot=q[ankle]@rot(X,toe);goal=p[ankle]+(q[ankle]@V((0,-.156,-.116))-foot@V((0,-.156,-.116)))
  if sg==1:goal.z+=.046*beat(408,4)
  if sg==-1:goal.z+=.044*beat(386,5)
  pole=p[knee]+V((sg*(.010*crown+.006*bow+.006*cross)-.045*crown-.035*fan+.015*shake*sin((f-56)*pi/6),0,0))
  if offset.length>1e-6 or toe or (goal-p[ankle]).length>1e-6:
   a,b=ik(hip,knee,p[hip]+offset,p[knee],goal,pole)
   put(hip,a);put(knee,b,a);put(ankle,foot,b)
  else:
   for n in [hip,knee,ankle]:local(n,original[n])
  gesture(sd,sg)
 for on in ('face','face_outline'):
  ks=O[on].data.shape_keys.key_blocks
  for name,val in [('blink_L',span(218,224,232,238)+span(457,463,475,482)),('smile',.5+.14*crown+.18*high+.14*fan+.19*turn+.18*finish+.035*sin(f*.28))]:
   ks[name].value=val;ks[name].keyframe_insert('value',frame=f)
s.frame_set(1);bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('action.blend'),compress=True)


