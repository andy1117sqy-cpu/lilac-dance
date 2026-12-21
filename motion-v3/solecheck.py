import bpy,numpy as np
s=bpy.context.scene; O=s.objects
parts=[o for o in O if o.name.startswith(('lace','rim','boot','sock','tongue')) and 'outline' not in o.name and not o.hide_render]
data=[]
for f in range(1,496):
 s.frame_set(f);dg=bpy.context.evaluated_depsgraph_get()
 z=[1.,1.]
 for o in parts:
  ob=o.evaluated_get(dg)
  m=np.array(ob.matrix_world);c=np.empty(len(ob.data.vertices)*3,dtype='f');ob.data.vertices.foreach_get('co',c)
  k=c.reshape(-1,3)@m[2,:3]+m[2,3]
  side=int(o.name[4:5]=='R' if o.name.startswith('boot') else 'R' in o.name)
  z[side]=min(z[side],np.min(k))
 data.append(z)
a=np.array(data)
print([o.name for o in parts])
print('mm',np.round(a.min(0)*1000,2),np.round(a.max(0)*1000,2))
print('airborne',np.where(a.min(1)>.01)[0]+1)
print('sample frames mm',np.round(a[[0,223,243,438,443,448,449,454,478]]*1e3,2))

