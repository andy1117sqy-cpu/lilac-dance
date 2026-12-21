from pathlib import Path
s=Path('motion.py').read_text()
s=s[:s.index('  hip=p[n]')]+'''  h=span(216,223,241,244)
  def aim(n,v,alpha):
   return Q().slerp((q[n]@unit(n)).rotation_difference(v),alpha)@q[n]
  # Independent femur and tibia arcs allow a flatter shin while the lifted foot is free.
  a=aim(n,V((.236-.012*beat(235,8),-.266,-.209+.019*beat(227,6))),h)
  b=aim(k,V((-.353,.223,-.048-.023*beat(232,7)+.009*beat(240,4))),h)
  a=rot(Y,8*beat(218,3.2))@a
  b=rot(Y,-6*beat(219,3.4))@b
  put(n,a);put(k,b,a);put(w,rot(Y,6*h-4*beat(241,3))@rot(X,3*h)@q[w],b)
''' +s[s.index(' # Closing'):]
s=s.replace('-.035,-.07,-.13','-.015,-.035,-.074').replace('(.006,-.020,-.017)','(.013,-.035,-.013)').replace('(.018,-.005,.026)','(.002,-.005,.004)').replace('-.085,-.54,.452','-.128,-.6,.402')
s=s.replace('goal=p[w].lerp(goal,blend)','goal=p[w].lerp(goal,blend)+V((.021,-.012,.008))*ramp(454,459)').replace('(.023,0,.002)','(.012,0,.002)').replace('12*drop+7','17*drop+6')
s=s.replace('(.049,-.466,.455)','(.049,-.466,.455)').replace('455,.049,-.466,.455','455,.036,-.461,.479').replace('454,-.050,-.455,.692','454,-.066,-.425,.691')
s=s.replace('s.frame_set(1);s.render',"""s.frame_set(1);s.render""")
Path('arc.py').write_text(s)

