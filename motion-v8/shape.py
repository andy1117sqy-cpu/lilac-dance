from pathlib import Path
v=Path('revision.py').read_text().replace('revision.blend','outline.blend')
v=v.replace(" if planning:", """ if planning:""").replace(" amount=.75",""" if not left and 77<=f<=87:
  t=(f-77)/10
  target[sd][f-1]=target[sd][76].slerp(target[sd][86],.55*t+.45*smooth(t))
 amount=.75""")
# Plan the whole interval ahead of filtering.
v=v.replace('  target[sd].append(r.copy())','''  target[sd].append(r.copy())
  if not left and f==87:
   for ix in range(78,87):
    t=(ix-77)/10
    target[sd][ix-1]=target[sd][76].slerp(target[sd][86],.55*t+.45*smooth(t))''')
v=v.replace('slope=.44+.16*sin(.4*f) if f<160 else .35+.2*sin(.28*f)','slope=.18+.13*sin(.4*f) if f<160 else .21+.16*sin(.28*f)').replace("sg,-.6-.43*z,slant-.035","sg,-.8-.39*z,slant+.055").replace("],.94,'wide','plane'", "],.68,'wide','plane'").replace("-.045,-.12,-.21","-.03,-.08,-.16").replace("Y*.88-N*.17","Y*.88-N*(.22+.14*cos(.2*f))")
v=v.replace("def point(u,free=False):","def pinky(u):pose(u,[.93,.95,1,0],0,'tuck','outer')\ndef point(u,free=False):")
v=v.replace("point(span(389,393,427,431))","pinky(span(389,393,427,431))").replace("point(span(411,416,427,431))","pinky(span(411,416,427,431))")
v=v.replace("bend=beat(403,5)+beat(426,5)","bend=span(393,400,405,418) if not left else 0").replace("sg*(.08-.92*bend),-.13,.98),(sg*.94,.21,0),cue*.94","sg*(.12+.59*bend+.84*beat(426,4)),-.23,.98),(-sg*.9,.24,0),cue")
v=v.replace("elif style=='chin' and j==0:","""elif style=='outer' and j==3:
      aim=unit(name).rotation_difference(D+Y*(.14+.08*cos(f*.39))+N*.05)
     elif style=='chin' and j==0:""")
v=v.replace("  point(span(165,168,171,175))","  pose(span(165,168,171,175),[0,.96,.98,1],0,'tuck','down')").replace("  point(span(191,194,214,217))","""  point(span(191,194,214,217))
  pose(span(206,209,213,216),[0,.88,.95,.98],0,'wide','down')""").replace("elif style=='outer' and j==3:", """elif style=='down' and j==0:
      direction=V((.85,-.42,-.54)) if f<180 else V((.12-(f-209)*.11,-.49,-1))
      base=r@D
      vec=base.slerp(direction.normalized(),min(1,radians(54)/max(.01,base.angle(direction))))
      aim=unit(name).rotation_difference(r.inverted()@vec)
     elif style=='outer' and j==3:""")
v=v.replace(" if planning:", """ if 335<=f<=344:
  palm((sg*.1,-.56,-.9),(-sg*.85,.22,0),span(335,338,341,344)*.85)
 if planning:""")
v=v.replace("],.035,'edge'", "],-.12,'edge'").replace("span(273,275,281,285)","span(271,275,281,285)").replace("span(267,269,273,275)","span(266,269,271,275)")
Path('outline.py').write_text(v)
