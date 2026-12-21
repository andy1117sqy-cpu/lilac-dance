p=open("final.py").read().replace("review/lilac-dragon.blend","review/lilac-starlight.blend").replace("if not hair:\n  for v in o.data.shape_keys", """if hair:
  for v in o.data.shape_keys.key_blocks[0].data:
   x,y,z=v.co
   v.co.y+=smooth((1.51-z)/.245)*max(0,.224-y)*.92
   v.co.x+=x*.11*smooth((1.49-z)/.18)
  for v,bv in zip(o.data.vertices,o.data.shape_keys.key_blocks[0].data):v.co=bv.co
 if not hair:
  for v in o.data.shape_keys""").replace("d+=13*hold", """d+=4*(hold(10.76,10.87,11.12,11.2)+hold(12.15,12.23,12.59,12.7))
  b+=5*(hold(10.76,10.87,11.12,11.2)+hold(12.15,12.23,12.59,12.7))
  d+=13*hold""")
open('starlight.py','w').write(p)
