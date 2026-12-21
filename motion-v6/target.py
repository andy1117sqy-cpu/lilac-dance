from pathlib import Path
s=Path("tune.py").read_text()
s=s.replace('-.017*low','+.048*low').replace('goal.y-=.066*low if sg>0 else 0','goal.y-=.182*low if sg>0 else 0;goal.x-=.027*low if sg>0 else 0')
s=s.replace('-.024*low','-.024*low').replace('.045*low,0,-.024*low','.030*low,0,-.024*low')
s=s.replace('path.y-=.048*span(218,222,240,244);path.x-=.019*span(222,230,240,243)','path.y+=.106*span(218,222,240,244);path.x-=.036*span(218,222,240,243);path.z-=.018*span(218,222,240,244)')
s=s.replace('.732+.025*beat(225,7)-.012*beat(241,4)),.47*span(218,222,240,243)', '.717+.017*beat(225,7)-.012*beat(241,4)),.83*span(218,222,240,243)')
s=s.replace('rot(Y,7*lift)@a;b=rot(Y,5*lift)','rot(Y,-5*lift)@a;b=rot(Y,-8*lift)').replace('23*lift+7','17*lift+7')
s=s.replace('+.048*low','+.048*low').replace('(.048,-.13,-.102)','(.09,-.12,-.133)')
Path('try.py').write_text(s.replace("'action.blend'","'try.blend'"))
