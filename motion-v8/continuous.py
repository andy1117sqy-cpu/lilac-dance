from pathlib import Path
v=Path('ease-stage.py').read_text().replace('ease.blend','continuous.blend').replace('(410,417),(425,433)','(410,417),(425,433),(433,440),(445,452)')
v=v.replace(" put(w,r,q[k])"," if not twists:put(w,r,q[k])")
v=v.replace(' for z,fac in',""" if twists:
  roll[sd].append(sin(theta)*.81)
  return
 t=roll[sd]
 total=sum((4-abs(ix))*t[max(0,min(494,f-1+ix))] for ix in range(-3,4))/16
 for z,fac in""").replace("float(sin(theta)*.81)","float(total)")
v=v.replace("for planning in [True,False]:","roll={'_L':[],'_R':[]}\nfor planning,twists in [(True,False),(False,True),(False,False)]:")
Path('continuous-stage.py').write_text(v)
