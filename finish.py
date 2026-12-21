p=open('dance.py').read().replace("11.39,11.47","11.49,11.55").replace("d+=10*hold","d+=13*hold").replace("x*.19*a","x*.175*a").replace("x*.29*w","x*.32*w").replace("v.co.y+=(y+.02)*.30*w","v.co.y+=(y+.02)*.35*w-.043*w").replace(".21+.3*wide",".21+.53*wide").replace("d+=14*sit;z+=21*sit","d+=14*sit;z+=24*sit").replace("d+=5*sit;z+=4*sit","d+=5*sit;z+=4*sit").replace("d+=5*hold(.55", """if z < -25 and abs(x)<25:
   d+=max(0,1-abs(x)/25)*smooth((-25-z)/10)*21
  d+=5*hold(.55""").replace("x+=sg*10*","x+=sg*13*").replace(".24*lift+.25*sit",".2*lift+.10*sit").replace(".42*min(1,u*1.34)-.115*smooth((u-.74)/.26)",".46*min(1,u*1.36)-.164*smooth((u-.72)/.28)").replace("front=smooth((.076-y)/.22)","front=smooth((.11-y)/.258)").replace("(.292*side+.054)","(.29*side+.042)").replace("*.19*dip","*.19*dip")
p=p.replace("s.frame_set(1)","""s.frame_set(1)
for name,t0 in [('Crown',.68),('Double shake',1.94),('Shade',2.9),('Point',5.83),('Lift',7.46),('Fan',10.13),('Cross',12.26),('Hop',14.82),('Wink',15.65)]:
 s.timeline_markers.new(name,frame=1+round(t0*30))
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  area.spaces.active.region_3d.view_perspective='CAMERA'
  area.spaces.active.overlay.show_overlays=False
r.filepath='//frames/'""")
open("dance.py","w").write(p)
