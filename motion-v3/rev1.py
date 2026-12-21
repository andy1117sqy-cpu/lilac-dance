from pathlib import Path
p=Path('action.py').read_text().replace('half(288,294)','half(286,290)').replace('(288,-14,0,-12,0),(294','(286,-14,0,-12,0),(290').replace('half(289,299)','half(291,299)').replace('(289,18,2,17,0)','(291,18,2,17,0)').replace('.379','.336').replace('(.005,-.137,0)','(.000,.061,0)').replace('6,28,25,46','7,53,25,46').replace('.574*switch','.543*switch').replace('dev=np.clip','dev=np.clip').replace('+.06*sg','+(.075+.17*pulse(30,35,49,54)+.14*pulse(316,323,333,337))*sg').replace('(.80,-1,.3)','(.68,-1,.12)').replace('-.022*kneel','-.034*kneel').replace('*.19','*.19')
p=p.replace('  n=\'Elbow\'',"""  if sg==1:
   d+=.122*pulse(167,172,184,188)
   x+=.032*pulse(167,172,184,188)
   ex+=.055*pulse(167,172,184,188)
   x+=.10*pulse(427,430,432,435)
   x+=.04*(pulse(324,330,334,338)+pulse(360,364,366,368))
  else:
   x-=.045*pulse(452,457,496,497)
   z+=.125*kneel
   jz+=.47*kneel
   jy+=.84*kneel
   x-=.07*pulse(427,430,432,435)
   d+=.045*pulse(328,331,334,337)
  ed+=.10*pulse(334,338,343,346)
  ex+=sg*.076*pulse(334,338,343,346)
  n='Elbow'""")
p=p.replace('  fore=solve',"""  # Work in the animated chest space, enforcing lateral clearance of the arm.
  inv=torso.inverted()
  loc=inv@(target-ctr);el=inv@(pole-ctr)
  fac=smooth((.11-loc.z)/.15)*smooth((.26-sg*loc.x)/.18)
  el.x+=sg*(.145*fac+.045)
  if loc.z<.07 and sg*loc.x<.145:loc.y=min(loc.y,-.18)
  pole=ctr+torso@el
  target=ctr+torso@loc
  fore=solve""")
p=p.replace('2.09+.23','2.125+.23').replace('+.20*bell(14.79,.24)','+.30*bell(14.66,.28)+.085*bell(2.73,.15)')
p=p.replace('2.125+.23','2.125+.23')
Path('action1.py').write_text(p)
p=Path('riglib.py').read_text().replace(' vec=o+u*d-mid',""" if n.startswith('Shoulder'):
  # Keep upper arms off the rib cage, preserving the projected hand target when reachable.
  local=torso.inverted()@(mid-ctr)
  minimum=.163-.095*smooth((local.z+.07)/.16)
  bias=max(0,minimum-sg*local.x)*smooth((.13-local.z)/.09)
  if bias:
   for _ in range(4):
    mid+=torso@V((sg*bias,0,0))
    mid=o+(mid-o).normalized()*a
    local=torso.inverted()@(mid-ctr)
    bias=max(0,minimum-sg*local.x)*smooth((.13-local.z)/.09)
 vec=o+u*d-mid""")
Path('riglib.py').write_text(p)

