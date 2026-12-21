src=open('center.py').read().replace('18*finish','(18-6*ramp(465,477))*finish').replace('-24*finish','-(24-18*ramp(465,477))*finish')
src=src.replace('if eye+finish','high=span(215,223,239,245)\n if eye+finish+high').replace('dx=-sg','dx=-8*high-sg').replace('dy=(19','dy=-17*high+(19')
src=src.replace('put(wr,q[wr],b)',"""r=q[wr]
 if high:
  D=V((.698,0,-.716));N=V((-.716,0,-.698));tar=basis(V((-1,-.05,.10)),V((0,.97,-.21)))@basis(D,N).inverted()
  r=r.slerp(tar,high)
  thumb='ThumbFinger1_L'
  local(thumb,Q(R[thumb].inverted()@N,radians(high*24))@B[thumb].rotation_quaternion)
  ax=unit(k)
  delta=(b.inverted()@r)@(q[k].inverted()@q[wr]).inverted()
  ang=2*np.arctan2(V((delta.x,delta.y,delta.z)).dot(ax),delta.w)
  angle=(ang+pi)%(2*pi)-pi
  for label,frac in [('Forearm25',.25),('ElbowPart1',.5),('Forearm75',.75),('ForearmRoll',1.)]:
   bone=label+sd
   local(bone,B[bone].rotation_quaternion@Q(R[bone].inverted()@ax,angle*frac))
 put(wr,r,b)""")
exec(src)

