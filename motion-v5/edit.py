from pathlib import Path
p=Path('gesture.py').read_text()
p=p.replace("(.065,-.209,-.042)","(.096,-.209,-.104)").replace("(-1,-.08,.14),(0,-.24,1),chin*.86","(-1,-.08,.015),(0,.08,1),chin*.98").replace("(.134,-.214,.053)","(.153,-.199,-.033)").replace("(-.97,-.14,.27)","(-.97,-.14,.08)").replace('(.104+.017*(1-tap))','(.121+.013*(1-tap))').replace('.114+.025*tap','.081+.009*tap').replace('(.025,-.021,.013)','(.038,-.021,.048)')
p=p.replace('  orient((-.25,-1,.04),(-.25,0,.8),span(186,190,195,200)*.7)','  # The straight-ahead point keeps the rigged V4 palm roll through foreshortening.')
p=p.replace("crosshand=cross+(span(380,386,400,406) if sg==1 else 0)","crosshand=span(366,370,376,380)").replace("(-sg*.057,-.055,.067)","(-sg*.042,-.021 if sg==1 else -.08,.065)")
p=p.replace(" # Keep the elbow",''' if sg==-1:
  shift+=V((-.122,-.029,.03))*span(80,86,103,108)
  shift+=V((.032,.032,.02))*beat(292,3.5)
  shift+=V((-.023,-.081,.005))*span(376,380,382,385)
  shift+=V((-.015,-.045,.005))*span(387,391,401,407)
 else:
  shift+=V((.111,-.031,.035))*span(132,137,156,161)
  shift+=V((-.02,-.04,0))*beat(292,3)
  shift+=V((.025,-.062,.015))*beat(363,3)
  shift+=V((.042,.012,-.012))*span(377,381,401,407)
 # Keep the elbow''')
Path('gesture2.py').write_text(p)
p=Path('refine.py').read_text().replace("gesture.py","gesture2.py").replace(".07*beat(408,4)",".046*beat(408,4)")
Path('pass2.py').write_text(p)
