p=open('action2.py').read().replace("240,244)*.336","240,244)*.446").replace("(-.067,.023,0)","(-.117,-.018,0)").replace("(.75,-1,.12)","(.98,-1,.12)")
p=p.replace("  target=ctr+V",'''  ears=pulse(333,338,343,347)
  z+=ears*.088
  ex+=sg*ears*.096;ez+=.13*ears
  jz-=.59*ears
  # Closed hands fall inward below the chin.
  cross=pulse(363,368,378,382)
  x-=sg*.062*cross
  z+=cross*(.049 if sg==-1 else .019)
  if sg==1:
   z+=.091*(1-switch(5,9))
   jz+=.8*(1-switch(5,9))
   z+=.05*high;x-=.038*high
   jx=jx*(1-kneel)-kneel*.95;jz=jz*(1-kneel)+.03*kneel
   x+=.012*kneel;z-=.033*kneel
   z+=.046*pulse(439,442,446,449)
  else:
   z+=.065*high;x-=.089*high
   ed-=.077*high
   x=x*(1-kneel)+.087*kneel;d=d*(1-kneel)+.50*kneel
   z=z*(1-kneel)-.324*kneel
   jz=jz*(1-kneel)-kneel;jx=jx*(1-kneel)+.06*kneel
   jy=jy*(1-kneel)
   z+=.055*pulse(439,442,446,449)
  target=ctr+V''')
p=p.replace("jz+=.47*kneel","jz-=.34*kneel").replace("jy+=.84*kneel","jy+=.02*kneel")
p=p.replace(".23*bell(.28,.23)",".23*bell(.28,.23)+.14*(1-switch(4,10))")
open('action3.py','w').write(p)
