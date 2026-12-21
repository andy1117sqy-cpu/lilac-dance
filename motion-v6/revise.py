from pathlib import Path
s=Path('motion.py').read_text().replace('.036*low','-.037*low').replace('.058*low','.049*low').replace('-5*low+1.7','+8*low+1.7').replace('-.056,-.120','-.13,-.102').replace("pole=pole.lerp(target,low)","pole=pole.lerp(target,ramp(454.6,456))").replace('goal=p[ank].copy();','goal=p[ank].copy();goal.z+=.001*beat(451,1.25);goal.y-=.066*low if sg>0 else 0;').replace('foot=foot@rot(X,10*span','pole=pole.lerp(bendpole(o,goal,pole,hip,knee,.732+.025*beat(225,7)-.012*beat(241,4)),span(218,222,240,243))\n   foot=foot@rot(X,10*span')
Path('tune.py').write_text(s)
