from pathlib import Path
v=Path('digits.py').read_text()
v=v.replace("digits.blend","revision.blend").replace(" pose(chin,"," if left:pose(chin,").replace(" closed(fist)","").replace("0,'tuck')\ndef narrow","0,'tuck' if 255<f<284 else 'keep')\ndef narrow").replace("+.064*(1.5-j)","+.028*(j-1.5)").replace("[.015,.12,.22][i]","[.015,.12,.22][i]+.038*(j-1.5)")
v=v.replace("span(80,86,103,107)","span(77,87,101,108)").replace("palm((sg,-.07,slant),(.03,.98,-.22),flat*.93)", """z=span(180,187,239,245)
  slope=.44+.16*sin(.4*f) if f<160 else .35+.2*sin(.28*f)
  palm((sg,-.6-.43*z,slant-.035),(0,1,-slope),flat*.96)""").replace("],.77,'wide'", "],.94,'wide'")
v=v.replace("elif thumb=='keep':continue","""elif style=='plane':
     aim=unit(name).rotation_difference(D*[.28,.32,.38][i]-Y*.88-N*.17)
    elif thumb=='keep':continue""")
v=v.replace("  point(u,True)","""  point(u,True)
  point(span(165,168,171,175))
  palm((.48,-.28,-.79),(-.66,.2,-.8),span(165,168,171,175)*.84)""").replace("192,195,213,216","191,194,214,217").replace("210,3,(.1,-.48,-1)","210,3,(.1,-.32,-1)").replace(".66*weight","(.87 if center==210 else .56)*weight").replace("  palm((sg*.08,-.13,.98),(sg*.94,.21,0),cue*.85)","""  bend=beat(403,5)+beat(426,5)
  palm((sg*(.08-.92*bend),-.13,.98),(sg*.94,.21,0),cue*.94)
 if left:
  palm((-.15,-.29,-.95),(.84,.4,.05),beat(410,3)*.78)""")
v=v.replace(" put(w,r,q[k])",""" if planning:
  target[sd].append(r.copy())
  return
 amount=.75 if ((not left and 77<=f<=108) or (left and 163<=f<=216) or 388<=f<=432 or 252<=f<=286) else .34
 if (not left and 17<=f<=55) or (left and 452<=f) or ring>.6: amount=0.
 a,b,c,d,e=[target[sd][min(494,max(0,f-1+i))]for i in range(-2,3)]
 r=c.slerp(b.slerp(d,.5).slerp(a.slerp(e,.5),.18),amount)
 axis=q[k]@unit(k)
 bend=(r@D).angle(axis)
 if bend>radians(78) and amount:r=Q().slerp((r@D).rotation_difference(axis),1-radians(78)/bend)@r
 put(w,r,q[k])""")
t=v.index('for f in range');j=v.index('s.frame_set(1)')
v=v[:t]+"target={'_L':[],'_R':[]}\nfor planning in [True,False]:\n"+''.join(' '+a+'\n' for a in v[t:j].splitlines())+v[j:]
Path('revision.py').write_text(v)

