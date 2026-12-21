import bpy, numpy as np,collections
from mathutils.bvhtree import BVHTree as T
s=bpy.context.scene;O=s.objects;body=O['body'];p=body.data.polygons;B=O['rig'].pose.bones;tailored='tailored' in bpy.data.filepath
ifs=sorted(set(k for f in (85,87,141,224,230,244,437,441,450,453,456,459,470,495) for k in range(f-2,min(496,f+3))))
def mesh(name):
 obj=O[name].evaluated_get(dg)
 xyz=np.empty(len(obj.data.vertices)*3,'f');obj.data.vertices.foreach_get('co',xyz)
 a=np.array(obj.matrix_world)
 return xyz.reshape(-1,3)@a[:3,:3].T+a[:3,3]
def tree(name):
 return T.FromPolygons(mesh(name).tolist(),[tuple(face.vertices) for face in O[name].evaluated_get(dg).data.polygons])
v=np.array([p.co[:]for p in body.data.vertices])
knee=(v[:,0]>0)&(v[:,2]>.28)&(v[:,2]<.68)
hand=(v[:,0]<-.37)
stats=collections.defaultdict(list)
for f in ifs:
 s.frame_set(f);dg=bpy.context.evaluated_depsgraph_get();b=tree('body')
 def log(k,l):
  if l:stats[k].append((f,len(l)))
 for name in (['Bow knot','Folded bow','Folded bow.001','Ribbon tail','Ribbon tail.001','Point collar','Point collar.001','High rise yoke','blouse'] if tailored else ['skirt','skirt_outline']):
  g=tree(name);h=b.overlap(g)
  log(name+' any',h)
  log(name+' skin or limb',[(i,j)for i,j in h if (p[i].material_index==0 or abs(p[i].center.x)>.19)])
  if name=='skirt' and f in [230,453,456,459,470,495]:
   print(f,'R hand closest mm',min(g.find_nearest(x)[3] for x in mesh('body')[hand])*1e3)
 if f in [456,459,470,495]:print(f,'knee mm',mesh('body')[knee,2].min()*1000)
print(len(ifs),'samples')
for k,h in stats.items():print(k,len(h),h[:2],h[-2:])

