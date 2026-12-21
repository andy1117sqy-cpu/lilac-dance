p=open("encore.py").read().replace("encore.blend","review/lilac-dragon.blend").replace("z+=31*sit","z+=34*sit").replace("z+=9*bell(8.23,.096)","z+=9*bell(8.23,.096)+15*bell(14.395,.052)").replace("v.co.y-=(.32*side+.042)*u","v.co.y-=(.32*side+.042)*u-.034*smooth((y-.04)/.09)*smooth(u*4)").replace("lean+5*sin(5*t)","lean*1.32+6*sin(5*t)")
open('final.py','w').write(p)
