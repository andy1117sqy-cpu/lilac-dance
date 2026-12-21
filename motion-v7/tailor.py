import bpy,bmesh,numpy as np,os,math
from mathutils import Vector as V
from math import pi,cos,sin
s=bpy.context.scene;O=s.objects;body=O['body'];bl=O['blouse'];rig=O['rig']
s.frame_set(1)
def hide(o):
 o.hide_render=True;o.hide_viewport=True
for ob in O:
 if ob.name.startswith(('flounce','skirt','collar','star','lace','rim','tongue','sock','bootL','bootR')):hide(ob)
def paint(name,base,shade):
 m=bpy.data.materials['tights'].copy();m.name=name
 for k,x in zip(['Color','Color.001'],[base,shade]):
  m.node_tree.nodes[k].outputs[0].default_value=(*x,1)
 m.diffuse_color=(*base,1)
 return m
short=paint('Ink twill',(.038,.034,.058),(.012,.009,.023))
trim=paint('Folded edge',(.067,.060,.087),(.023,.020,.041))
stock=paint('Charcoal knit',(.026,.029,.052),(.012,.012,.026))
band=paint('Ribbon',(.016,.015,.025),(.005,.004,.010))
shoe=paint('Espresso leather',(.061,.043,.042),(.022,.012,.016))
sole=paint('Rubber',(.017,.012,.012),(.004,.003,.006))
welt=paint('Penny strap',(.101,.074,.065),(.039,.027,.03))
white=paint('Cotton',(.96,.955,1),(.60,.59,.71))
for ob in [bl,O['placket']]:ob.data.materials[0]=white
O['waistband'].data.materials[0]=band
m=body.data
for i,mat in enumerate([stock,shoe,sole],1):m.materials[i]=mat
for a in [short,trim,band,welt]:m.materials.append(a)
bm=bmesh.new();bm.from_mesh(m)
# Cut across the skinned surface. Blender interpolates weights and corner attributes.
for z in (.086,.105,.118,.624,.645,.735,.741,.759,.765):
 bmesh.ops.bisect_plane(bm,geom=[*bm.verts,*bm.edges,*bm.faces],dist=.00001,plane_co=(0,0,z),plane_no=(0,0,1))
bm.normal_update()
for face in bm.faces:
 x,y,z=face.calc_center_median()
 if abs(x)>.18 or z>1.035:continue
 if z>.765:face.material_index=4
 elif z>.759:face.material_index=6
 elif z>.741:face.material_index=5
 elif z>.735:face.material_index=6
 elif z>.645:face.material_index=0
 elif z>.624:face.material_index=6
 elif z>.118:face.material_index=1
 elif z>.105:face.material_index=3
 elif z>.086 and y<-.012:face.material_index=7
 elif z>.022:face.material_index=2
for v in bm.verts:
 x,y,z=v.co
 if abs(x)>.18 or z>1.01:continue
 if z>.70:
  a=min(1,max(0,(z-.71)/.031))*min(1,(1.035-z)/.08)
  # Offset away from the outer thigh, keeping the inseam clear.
  n=v.normal.copy();n.z=0
  if n.x*x<0:n.x*=.1
  v.co+=n*a*(.009+.004*math.exp(-((z-.752)/.014)**2))
 elif .025<z<.117:
  v.co+=v.normal*.004
bm.to_mesh(m);bm.free();m.update()
out=O['body_outline'];old=out.data.materials[0];out.data=m.copy()
out.data.materials.clear();out.data.materials.append(old)
bm=bmesh.new();bm.from_mesh(out.data);bm.normal_update()
for v in bm.verts:v.co+=v.normal*(.0012 if abs(v.co.x)<.18 else .00075)
for face in bm.faces:face.material_index=0
bmesh.ops.reverse_faces(bm,faces=list(bm.faces));bm.to_mesh(out.data);bm.free()
print('body outline',[(md.type,md.name)for md in out.modifiers])

