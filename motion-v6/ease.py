exec(open('../motion-v5/pass3.py').read().split('last={}')[0])
last={};series=[]
for f in range(1,496):
 s.frame_set(f);series.append(({b.name:b.matrix.to_quaternion()@R[b.name].inverted() for b in B},{b.name:b.rotation_quaternion.copy() for b in B}))
def arcmean(n,index,spread,delay):
 qs=[series[i][index][n] for i in range(f-5,f+4)]
 ref=qs[4]
 weights=np.exp(-.5*((np.arange(-4,5)+delay)/spread)**2)
 a=np.sum([np.array(q)*k*(1 if ref.dot(q)>0 else -1) for q,k in zip(qs,weights)],axis=0)
 return Q(a).normalized()
for f in range(6,491):
 q,orig=series[f-1]
 w=max(span(428,434,439,443),span(447,451,453,456),span(278,282,288,291),span(155,159,165,170),span(244,247,254,258))
 for sd in ['_L','_R']:
  n,k,z='Shoulder'+sd,'Elbow'+sd,'Wrist'+sd
  a=q[n].slerp(arcmean(n,0,1.22,0),.83*w)
  b=q[k].slerp(arcmean(k,0,1.18,.12),.84*w)
  h=q[z].slerp(arcmean(z,0,1.45,.24),.96*w)
  put(n,a,q['Scapula'+sd]);put(k,b,a);put(z,h,b)
  for part in ('Forearm25','ElbowPart1','Forearm75','ForearmRoll'):
   n=part+sd;local(n,orig[n].slerp(arcmean(n,1,1.19,.15),.8*w))
s.frame_set(1);bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('fluid.blend'),compress=True)
