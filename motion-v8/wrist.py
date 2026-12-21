exec(open('../motion-v5/pass3.py').read().split('last={}')[0])
d=np.load('v8.npz');N=d['n'].tolist();P=d['p'];M=d['m'];A=d['r']
last={}
for f in range(1,496):
 q={n:Q(v)@R[n].inverted()for n,v in zip(N,M[f-1])}
 p={n:V(v)for n,v in zip(N,P[f-1])}
 for sd in ('_R','_L'):
  w,k='Wrist'+sd,'Elbow'+sd
  r=q[w]
  if f==1:last[w]=Q(A[0,N.index(w)])
  turn=span(355,360,364,366)
  if sd=='_R':turn+=span(74,79,89,94)
  # Redistribute excessive angular steps over the surrounding half beat without changing the hand path.
  if turn:
   a=range(f-5,f+6);u=N.index(w);ref=Q(M[f-1,u])
   bias=.45*beat(362,3.5)
   z=Q(sum(np.array(M[i-1,u])*np.sign(ref.dot(Q(M[i-1,u])))*np.exp(-.5*((i-f-bias)/1.55)**2)for i in a)).normalized()
   r=r.slerp(z@R[w].inverted(),turn*.86)
  flex=0
  if sd=='_R':flex=max(span(74,79,87,91),span(194,198,212,216),span(352,358,364,366),span(449,451,454,456))
  if flex:
   fore=(p[w]-p[k]).normalized();axis=r@unit(w)
   theta=axis.angle(fore)
   amount=max(0,(theta-radians(57))/max(.01,theta))
   r=Q().slerp(axis.rotation_difference(fore),amount*flex)@r
  put(w,r,q[k])
s.frame_set(1);s.render.filepath='//finished/'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('lilac-dragon-shorts-v8-final.blend'),compress=True)

