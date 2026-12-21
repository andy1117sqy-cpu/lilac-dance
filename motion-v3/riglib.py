import bpy,os,sys
from math import *
from mathutils import Vector as V,Quaternion as Q,Matrix
exec(open('../stage.py',encoding='utf8').read().replace("'music.wav'","'../music.wav'"))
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
 if n.startswith('Shoulder'):
  # Keep upper arms off the rib cage, preserving the projected hand target when reachable.
  local=torso.inverted()@(mid-ctr)
  minimum=.163-.095*smooth((local.z+.07)/.16)
  bias=max(0,minimum-sg*local.x)*smooth((.13-local.z)/.09)
  if bias:
   for _ in range(4):
    mid+=torso@V((sg*bias,0,0))
    mid=o+(mid-o).normalized()*a
    local=torso.inverted()@(mid-ctr)
    bias=max(0,minimum-sg*local.x)*smooth((.13-local.z)/.09)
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
