p=open("dance.py").read().replace("['lift','swing','flare']","['lift','swing','flare','ease']").replace("if mode=='swing':","""if mode=='ease':
    a=smooth((.96-z)/.20)
    v.co.x+=x*.12*a
    v.co.y-=.052*a*smooth((.1-y)/.19)
   if mode=='swing':""").replace("dict(drift=","dict(ease=wide**.5,drift=").replace("z+=24*sit","z+=31*sit").replace("d+=14*sit","d+=14*sit").replace("x+=sg*13*","""x+=sg*12*bell(8.22,.115)+sg*5*bell(14.44,.095)
  z+=9*bell(8.23,.096)
  x+=sg*13*""").replace("-.164*smooth","-.145*smooth").replace("(.29*side+.042)","(.32*side+.042)").replace("lilac-dance.blend","encore.blend")
open('encore.py','w').write(p)
