from pathlib import Path
v=Path("outline.py").read_text().replace('outline.blend','ease.blend')
v=v.replace("0,'tuck','outer'","0,'soft','outer'").replace(" if 335<=f<=344:", """ if not left:
  palm((-.7,-.38,-.72),(.8,-.21,-.67),span(382,386,389,393)*.83)
 if left:
  palm((.3,-.44,.95),(.9,-.27,-.5),span(433,439,446,451)*.79)
 if 335<=f<=344:""")
v=v.replace("if not left and f==87:", "if False:")
start=v.index(" if not left and 77<=f<=87:")
end=v.index(' amount=.75',start)
v=v[:start]+v[end:]
v=v.replace("for planning in [True,False]:", """for planning in [True,False]:
 if not planning:
  for sd,intervals in [('_L',[(340,347),(410,417),(425,433)]),('_R',[(77,87),(340,347),(386,394),(425,433)])]:
   for lo,hi in intervals:
    for ix in range(lo+1,hi):
     t=(ix-lo)/(hi-lo)
     target[sd][ix-1]=target[sd][lo-1].slerp(target[sd][hi-1],.58*t+.42*smooth(t))""")
v=v.replace('np.clip(theta,-1.12,1.12)','sin(theta)*.81')
v=v.replace("if style=='loop':","""if 336<=f<=343 and j<4:
      u=span(336,338,341,343)
      vec=r.inverted()@V((-.15*sg,-.38,-.89))
      aim=aim.slerp(unit(name).rotation_difference(vec),u*.72)
     elif style=='loop':""")
v=v.replace("D*[.28,.32,.38][i]-Y*.88-N*(.22+.14*cos(.2*f))","D*[.39,.45,.49][i]-Y*.88-N*(.16+.11*cos(.2*f))").replace("elif style=='plane':\n     aim", "elif style=='plane':\n     aim")
Path('ease-stage.py').write_text(v)
