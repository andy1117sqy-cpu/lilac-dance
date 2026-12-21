# The straighter wrist and changed knuckle volumes need clearance on the skirt passes.
for side,center,amp,spread,axis0 in [('_L',149.5,-3.5,4.9,(0,1,0)),('_R',255,-3.6,1.9,(1,0,0)),('_L',284.65,-6.8,1.94,(1,0,0))]:
 n='Shoulder'+side;pb=B[n]
 for f in range(int(center-spread*2.5),int(center+spread*2.5)+1):
  s.frame_set(f)
  rest=pb.bone.matrix_local.to_quaternion()
  parent=pb.parent.matrix.to_quaternion()@pb.parent.bone.matrix_local.to_quaternion().inverted()
  axis=(parent@rest).inverted()@Vector(axis0)
  q=Quaternion(axis,float(np.radians(amp)*np.exp(-((f-center)/spread)**2)))@pb.rotation_quaternion
  pb.rotation_quaternion=q;pb.keyframe_insert('rotation_quaternion',frame=f,group=n)

