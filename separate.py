p=open('production.py').read().replace("  n='Elbow'+side", """  weave=hold(10.75,10.855,11.13,11.23)+hold(12.065,12.18,12.68,12.82)+hold(14.18,14.265,14.36,14.435)
  if sg<0:
   d+=10*weave-3*bell(12.225,.056)+10*hold(12.82,12.9,13.32,13.43)
   b+=2*weave;c-=15*weave+16*bell(12.225,.065);a-=14*weave;x-=3*weave
   x-=4*hold(10.71,10.77,10.88,11)
  else:
   d+=6*hold(10.58,10.73,10.85,10.94)
   x+=4*weave+8*bell(14.33,.06)+7*hold(9.63,9.74,10.02,10.12)+4*hold(10.65,10.75,10.88,11)
   z-=5*hold(12.78,12.88,13.34,13.48)
  n='Elbow'+side""")
p=p.replace("  fore=solve", """  # Bring shoulders forward when reaching across the body
  reach=.63*bell(14.33,.078)+hold(8.28,8.35,8.39,8.48)*(sg<0)+(sg>0)*hold(9.62,9.73,10.01,10.13)+hold(10.7,10.81,11.08,11.17)+hold(12.17,12.25,12.61,12.72)
  put('Scapula'+side,torso@rot(Z,-sg*18*reach)@rot(Y,-sg*max(0,z)*.45))
  fore=solve""")
open('take.py','w').write(p)
p=open('deepcheck.py').read().replace('range(1,496)','list(range(248,256))+list(range(290,337))+list(range(364,404))+list(range(426,435))').replace('range(1,150)','range(1,3)').replace("if a2:records","if a2 and f in (397,370,328):print(f,[str(body.data.polygons[i].center) for i in list(a2)[:3]])\n if a2:records")
open('targeted.py','w').write(p)



