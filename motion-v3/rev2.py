from pathlib import Path
p=Path('action1.py').read_text().replace(' pace=sin',' yaw-=18*high+16*kneel\n pace=sin').replace('(.000,.061,0)','(-.067,.023,0)').replace('+.094*kneel','+.06*kneel').replace('-.034*kneel','-.036*kneel').replace('6,2,9,19','6,2,9,10').replace('(.68,-1,.12)','(.75,-1,.12)').replace('+.30*bell(14.66,.28)','+.37*bell(14.66,.28)').replace('  target=ctr+V((x,-d,z))','''  if sg==1:
   ex+=.088*pulse(169,173,185,188)
   x+=.063*pulse(169,173,185,188)
   d+=.086*pulse(169,173,185,188)
   x+=.14*pulse(266,269,275,281)
   x+=.17*pulse(430,433,435,437)
   d+=.088*pulse(430,433,435,437)
  else:
   x-=.11*pulse(245,249,254,256)
   x+=.118*kneel
   z+=.066*kneel
   jy+=.37*kneel
  target=ctr+V((x,-d,z))''')
Path('action2.py').write_text(p)
p=Path('build.py').read_text().replace('lilac-dragon-skirt-v2','lilac-dragon-motion-v3')
Path('build.py').write_text(p)
p=Path('validate.py').read_text().replace('skirt-v2.blend','motion-v3.blend')
Path('validate.py').write_text(p)

