exec(open('../motion-v5/pass3.py').read().split('last={}')[0])
last={};series=[]
for f in range(446,496):
 s.frame_set(f)
 series.append(({b.name:b.head.copy() for b in B},{b.name:b.matrix.to_quaternion()@R[b.name].inverted() for b in B},{b.name:b.rotation_quaternion.copy() for b in B}))
for f,(p,q,orig) in enumerate(series,446):
 if f==446:last=orig.copy();continue
 n,k,w='Shoulder_L','Elbow_L','Wrist_L'
 u=ramp(448,458)
 goal=p[w]+u*V((.009,.022,.030+.002*beat(460,6)))
 a,b=ik(n,k,p[n],p[k],goal,p[k]+u*V((.025,0,-.015)))
 put(n,a);put(k,b,a)
 turn=rot(Y,9*u)@rot(X,-23*u)
 put(w,turn@q[w],b)
 for j,d in enumerate(['Middle','Ring','Pinky']):
  par=turn@q[w]
  for part in (1,2,3):
   name=d+'Finger'+str(part)+'_L'
   angle=([10,1,-2][part-1]+j*3)*u
   tgt=turn@rot(Y,angle)@q[name]
   put(name,tgt,par);par=tgt
s.frame_set(1);bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('pose7.blend'),compress=True)

