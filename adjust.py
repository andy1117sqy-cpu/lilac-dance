p=open("dance.py").read().replace("v.co.y-=.305*w*a;v.co.z+=.26*w*a*a;v.co.x+=x*.29*w", """u=sat((1.009-z)/.4)
    front=smooth((.12-y)/.20)
    side=smooth((.18-y)/.27)
    v.co.y-=(.34*side+.055)*u
    v.co.z+=front*(.465*min(1,u*1.25)-.145*smooth((u-.81)/.19))
    v.co.x+=x*.24*w""").replace(".14+.72*lift+.81*sit+.19*dip+.06*beat",".07+.75*lift+.925*sit+.22*dip+.045*beat*(1-sit)").replace(".041,.086,.39",".086,.014,.46").replace("-.24*zoom","-.145*zoom").replace("+.086*zoom","+.017*zoom").replace("-.49*sit","-.41*sit").replace(".06,-.024,0",".06,-.024,0").replace("sg*(.06+.12*wide+.07*sit)","sg*(.06+.12*wide-.055*sit)").replace("x,d,z,a,b,c,i,j,k,curl,other,spread=hand","""x,d,z,a,b,c,i,j,k,curl,other,spread=hand
  if sg==-1:
   d+=12*sit;z+=10*sit;b+=7*sit
  else:
   d+=5*sit;z+=4*sit
  d+=5*hold(.55,.68,1.69,1.8)*(sg<0)""").replace("s.frame_set(1)","""s.frame_set(1)
bpy.ops.file.pack_all()
bpy.context.preferences.filepaths.save_version=0""")
open('dance.py','w').write(p)

