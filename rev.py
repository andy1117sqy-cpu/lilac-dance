p=open("dance.py").read().replace("for mode in (", """if not hair:
  for v in o.data.shape_keys.key_blocks[0].data:
   x,y,z=v.co
   a=smooth((1-z)/.105)*(1-.73*smooth((.86-z)/.21))
   v.co.x+=x*.19*a;v.co.y+=(y+.022)*.22*a
  for v,bv in zip(o.data.vertices,o.data.shape_keys.key_blocks[0].data):v.co=bv.co
 for mode in (""").replace("front=smooth((.12-y)/.20)","front=smooth((.076-y)/.22)").replace(".465*min(1,u*1.25)-.145*smooth((u-.81)/.19)",".42*min(1,u*1.34)-.115*smooth((u-.74)/.26)").replace("(.34*side+.055)","(.292*side+.054)").replace("x*.24*w","x*.09*w").replace(".07+.75*lift+.925*sit",".07+.69*lift+.925*sit").replace("d+=12*sit;z+=10*sit;b+=7*sit","d+=14*sit;z+=21*sit;b+=7*sit;k+=.85*sit;j+=sit").replace("d+=5*hold", """d+=10*hold(11.16,11.27,11.39,11.47)
  x+=sg*5*hold(11.16,11.27,11.39,11.47)
  x+=sg*10*(hold(11.63,11.81,12.1,12.23)+bell(14.46,.07))
  d+=5*hold""").replace("2.09-.145","2.09+.20*bell(.27,.24)+.125*bell(14.68,.17)-.145")
open('dance.py','w').write(p)

