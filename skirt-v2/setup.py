p=open('solve.py').read().replace('for i in range(frames):',"exec(open('pleat.py').read())\nfor i in range(frames):").replace('out[i]=V','out[i]=retessellate(V)').replace('*(1-C)*u*front**.4','*(1-C)*u**1.6*front**.4').replace('*(1-C)*u*.5','*(1-C)*u**1.65*.5').replace('-.03*boost*u','-.03*boost*u**1.42')
open('solve.py','w').write(p)
