exec(open('../motion-v5/pass3.py').read().split('last={}')[0])
last={}
series=[]
for f in range(445,496):
 s.frame_set(f)
 series.append(({b.name:b.head.copy() for b in B},{b.name:b.matrix.to_quaternion()@R[b.name].inverted() for b in B},{b.name:b.rotation_quaternion.copy() for b in B}))
for f,(p,q,orig) in enumerate(series,445):
 if f==445:
  last=orig.copy();continue
 # Move the rib cage over the knee. Counterrotate above the upper spine to retain gaze and face-hand alignment.
 low=ramp(451,459);breath=.48*beat(462,6)-.24*beat(480,11)
 bend=low*(14.0+breath)
 new=p['Spine1_M'].copy();parent=q['Root_M']
 for n,nextn,k in [('Spine1_M','Spine2_M',.90),('Spine2_M','Chest_M',1.36),('Chest_M','Scapula_R',.17)]:
  delta=rot(X,bend*k)
  world=delta@q[n];put(n,world,parent);parent=world
  new+=delta@(p[nextn]-p[n])
 put('Head_M',rot(X,-5*low)@q['Head_M'],delta@q['Neck_M'])
 sc='Scapula_R';n,k,w='Shoulder_R','Elbow_R','Wrist_R'
 pro=rot(X,(36+2*beat(460,6))*low)@rot(Z,55*low)
 put(sc,pro@q[sc],parent)
 pos=new+pro@(p[n]-p[sc])
 # The hand follows the landing by a few frames, then hangs over the front edge of the skirt.
 reach=ramp(452,459)
 goal=p[w].lerp(V((.135+.005*beat(460,8),-.461-.003*beat(461,5),.370+.006*beat(465,8)-.003*beat(486,7))),reach)
 pole=p[k].lerp(V((-.065,-.565,.525)),reach)
 a,b=ik(n,k,pos,p[k],goal,pole)
 put(n,a,pro@q[sc]);put(k,b,a)
 # Carry the palm down from the wrist, then allow the distal fingers to curl in.
 hand=q[w];target=V((.0,-.03,-1)).normalized()
 axis=(p['MiddleFinger1_R']-p[w]).normalized()
 orient=axis.rotation_difference(target)@hand
 end=ramp(453,461)
 r=hand.slerp(orient,end)
 r=rot(Z,10*end)@rot(Y,9*end+4*beat(459,4))@r
 put(w,r,b)
 for j,d in enumerate(['Index','Middle','Ring','Pinky']):
  for part in (1,2,3):
   bone=d+'Finger'+str(part)+'_R'
   v=orig[bone];delay=ramp(453+j*.45,461+j*.45)
   curl=[-2,-5,-4][part-1]-j*.8
   local(bone,v@rot(R[bone].inverted()@Y,-curl*delay))
s.frame_set(1);bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('action.blend'),compress=True)


