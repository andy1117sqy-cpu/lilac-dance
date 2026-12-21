from pathlib import Path
v=Path('gestures.py').read_text().replace('shorts-v8-gestures.blend','shorts-v8-precision.blend').replace('//gestures/','//precision/')
v=v.replace(" if not twists:put(w,r,q[k])",""" if left:
  r=rot(r@D,105*span(162,168,171,177)+73*span(206,209,213,217))@r
 if not twists:put(w,r,q[k])""")
v=v.replace("elif thumb=='keep':continue","""elif style=='outer':
     aim=rot(Y,sg*[29,46,58][i])@rot(N,-sg*[12,20,27][i])
    elif thumb=='keep':continue""").replace("D+Y*(.34+.03*cos(f*.39))+N*.12","D+Y*([.34,.17,.08][i]+.03*cos(f*.39))+N*.09")
Path('bake-precision.py').write_text(v)
