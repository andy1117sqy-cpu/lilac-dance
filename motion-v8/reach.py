from pathlib import Path
s=Path("flow.py").read_text()
s=s.replace("(-.334,.249,-.068-.012*beat(232,7)+.009*beat(240,4))","(-.323,.267,-.069-.016*beat(232,7)+.004*beat(240,4))")
s=s.replace("a=rot(Y,6*beat(218,3.2))","a=rot(Y,6*beat(218,3.2)+2*beat(220,2.4))")
s=s.replace('  put(n,a);put(k,b,a);put(w,rot(Y,6*h','''  if f in (242,243):
   pull=.215 if f==242 else .035
   a=a.slerp(Q(M[f,names.index(n)])@R[n].inverted(),pull)
   b=b.slerp(Q(M[f,names.index(k)])@R[k].inverted(),pull)
  put(n,a);put(k,b,a);put(w,rot(Y,6*h''')
s=s.replace(" for sd in ['_R','_L']:", """ # Carry the ribcage over the support. Preserve gaze and keep the eye loop centered.
 if f>=449:
  u=ramp(452,458)
  delta=rot(X,(7+.9*beat(459,6))*u)@rot(Y,-5.0*u)
  anchor=p['Spine1_M']
  put('Spine1_M',delta@q['Spine1_M'])
  put('Head_M',q['Head_M'],delta@q['Neck_M'])
  shift=anchor+delta@(p['Head_M']-anchor)-p['Head_M']
  for z in ['Scapula_R','Scapula_L']:q[z]=delta@q[z]
 for sd in ['_R','_L']:""")
s=s.replace("(.016,-.006,.006)","(.019,.001,-.002)").replace("-.032,-.613,.522","-.083,-.615,.482")
s=s.replace('a,b=ik(n,k,p[n],p[k],goal,pole)\n    r=r.slerp','''start=anchor+delta@(p[n]-anchor) if f>=449 else p[n]
    a,b=ik(n,k,start,p[k],goal,pole)
    r=r.slerp''')
s=s.replace('17*drop+6*beat','9*drop+4*beat').replace('14*drop','6*drop').replace('10+2*j,23+2*j','14+2*j,27+2*j')
s=s.replace('a,b=ik(n,k,p[n],p[k],goal,p[k]+V((.04,.006,.015))*u)','''start=anchor+delta@(p[n]-anchor) if f>=449 else p[n]
    if f>=449:goal+=shift
    a,b=ik(n,k,start,p[k],goal,p[k]+V((.04,.006,.015))*u)''')
s=s.replace('(.012,-.021,-.009)','(.009,-.017,-.008)').replace('(.026,0,.034)','(.014,0,.018)')
s=s.replace('15*u-6*beat(238,6)','27*u-6*beat(238,6)').replace('rot(X,-42*free)','rot(X,-52*free)').replace('17+4*sin','12+4*sin')
s=s.replace('test.blend','reach.blend')
Path('pro.py').write_text(s)
