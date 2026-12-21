import bpy,numpy as np,os
from mathutils import Quaternion,Vector
s=bpy.context.scene;O=s.objects;rig=O['rig'];B=rig.pose.bones
D=np.load('body.npz');v=D['v'];w=D['w'];names=D['names'].tolist()
angles=np.load('pose.npz')['tw']
def axis(n):return (B[n].bone.tail_local-B[n].bone.head_local).normalized()
def smooth(x):return np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
def ramp(x):return np.clip(x,0,1)
series=dict(np.load('smoothed.npz'))
# Collect original wrist rotations before touching action data.
old={sd:[] for sd in series}
for f in range(1,496):
 s.frame_set(f)
 for sd in old:old[sd].append(B['Wrist'+sd].rotation_quaternion.copy())
bpy.context.view_layer.objects.active=rig;rig.select_set(True)
bpy.ops.object.mode_set(mode='EDIT')
eb=rig.data.edit_bones
labels=['Elbow','Forearm25','ElbowPart1','Forearm75','ForearmRoll']
for sd in series:
 parent=eb['Elbow'+sd]
 for j in (1,3,4):
  bone=eb.new(labels[j]+sd)
  bone.parent=parent;bone.head=parent.head+parent.vector*(.246*j)
  bone.tail=bone.head+parent.vector*.137;bone.roll=parent.roll
  bone.use_deform=True
bpy.ops.object.mode_set(mode='OBJECT')
coll=rig.data.collections.new('Forearm twist')
for sd in series:
 for label in labels[1:]:coll.assign(rig.data.bones[label+sd])
# Preserve helper hierarchy and distribute roll along rest-space forearm. Transfer the original bend mix to the wrist joint.
# Use a wider transition across elbow loops and carry roll distal to the bend.
def pweights(side):
 n='Elbow'+side;start=B[n].bone.head_local
 z=(v-np.array(start))@np.array(axis(n))
 def weight(label):return w[:,names.index(label+side)]
 low,mid,high=weight('Elbow'),weight('ElbowPart1'),weight('Wrist')
 roll=low+mid;total=roll+high
 upper=weight('ShoulderPart1')
 hinge=(abs(z)<.067)&((upper+total)>.25)
 mix=smooth((z+.068)/.136)
 mix=.80*(.50*ramp((z+.051)/.102)+.5*mix)+.20*total/np.maximum(1e-9,upper+total)
 top=upper.copy()
 top[hinge]=((upper+total)*(1-mix))[hinge]
 total[hinge]=((upper+total)*mix)[hinge]
 ids=np.where(((total>1e-6)|hinge)&(z<.239))[0]
 # No changes to phalanx groups. Wrist flexion blends over an anatomical cuff.
 bend=smooth((z-.155)/.071)
 bend=bend*.96+.04*high/np.maximum(total,1e-8)
 bend=np.where(z>.218,1.,bend)
 twist=ramp((z-.039)/.131)*4
 u=(1-bend)*total
 vals=np.stack([u*ramp(1-abs(twist-j)) for j in range(5)]+[total*bend,top],axis=1)
 return ids,vals
for sd in series:
 ids,vals=pweights(sd)
 for on in ['body','body_outline']:
  ob=O[on];G=ob.vertex_groups
  for j,label in enumerate(labels+['Wrist','ShoulderPart1']):
   g=G.get(label+sd) or G.new(name=label+sd)
   g.remove(ids.tolist())
   for i in ids:
    if vals[i,j]>1e-7:g.add([int(i)],float(vals[i,j]),'REPLACE')
 print('rebound',sd,len(ids))
exec(open('digits.py').read())
# Parent-relative, local-Y twist. Preserve the hand swing by postmultiplying in rest space.
prev={}
def key(n,q,f):
 if n in prev and prev[n].dot(q)<0:q.negate()
 prev[n]=q.copy()
 pb=B[n];pb.rotation_mode='QUATERNION';pb.rotation_quaternion=q;pb.keyframe_insert('rotation_quaternion',frame=f,group=n)
for sd,j in [('_L',2),('_R',6)]:
 n='Wrist'+sd;ax=axis('Elbow'+sd)
 def loc(label):return B[label+sd].bone.matrix_local.to_quaternion().inverted()@ax
 axes=[loc(label) for label in labels];wax=loc('Wrist')
 for i,t in enumerate(series[sd]):
  for h in range(1,5):key(labels[h]+sd,Quaternion(axes[h],float(t*h/4)),i+1)
  q=old[sd][i]@Quaternion(wax,float(t-angles[i,j]))
  if sd=='_L' and abs(i-331)<=3:q=q@Quaternion((0,0,1),float(np.radians(5)*np.exp(-((i-331)/1.6)**2)))
  key(n,q,i+1)
s.frame_set(1)
exec(open('clear.py').read())
s.frame_set(1)
rig['Forearm skinning']='Axial twist at 25 / 50 / 75 / 100 percent. ElbowPart1 holds the midpoint. Mirrored left and right, keys at 30 fps.'
s.render.filepath='//frames/'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('candidate.blend'),compress=True)


