exec(open('tailor.py').read())
from collections import defaultdict
ref=np.load('mesh-blouse.npz')['v'].reshape(34,96,3)
def front(x,z):
 f=np.clip((1.325-z)/.305*33,0,32.999);j=int(f);r=(1-f+j)*ref[j]+(f-j)*ref[j+1]
 return np.interp(abs(x),r[:23,0],r[:23,1])
def garment(name,verts,faces,mat,group='cloth',thick=.0018):
 mesh=bpy.data.meshes.new(name);mesh.from_pydata(verts,[],faces);mesh.materials.append(mat);mesh.update()
 for p in mesh.polygons:p.use_smooth=True
 o=bpy.data.objects.new(name,mesh);s.collection.objects.link(o);o.parent=rig
 groups={}
 for i,(x,y,z) in enumerate(verts):
  weights=defaultdict(float)
  if group=='cloth':
   d=np.sum((ref.reshape(-1,3)-[x,y,z])**2*[1,.09,1],axis=1)
   sel=np.argsort(d)[:6];w=1/(d[sel]+.000016);w/=w.sum()
   for j,b in zip(sel,w):
    for g in bl.data.vertices[int(j)].groups:weights[bl.vertex_groups[g.group].name]+=b*g.weight
  elif group=='belt':
   t=float(np.clip((z-.948)/.085,0,1))*.55
   weights={'Root_M':1-t,'Spine1_M':t}
  else:weights[group]=1
  nearest=sorted(weights.items(),key=lambda e:-e[1])[:4];total=sum(v for k,v in nearest)
  for n,t in nearest:
   if n not in groups:groups[n]=o.vertex_groups.new(name=n)
   groups[n].add([i],t/total,'REPLACE')
 mod=o.modifiers.new('Character','ARMATURE');mod.object=rig;mod.use_deform_preserve_volume=True
 if thick:
  t=o.modifiers.new('Facings','SOLIDIFY');t.thickness=thick;t.offset=0
 return o
def grid(name,n,h,fn,mat,group='cloth',closed=False,thick=.0018):
 v=[fn(i/n if closed else i/(n-1),j/(h-1))for j in range(h)for i in range(n)]
 f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i)for j in range(h-1)for i in range(n if closed else n-1)]
 return garment(name,v,f,mat,group,thick)
def yoke(a,t):
 z=.923+.109*t
 r=np.interp(t,[0,.27,.55,.9,1],[.127,.141,.127,.108,.106])
 y=np.interp(t,[0,.27,.55,.9,1],[.076,.091,.09,.081,.076])
 return r*sin(2*pi*a),-.01-t*.018-y*cos(2*pi*a),z
grid('High rise yoke',80,20,yoke,short,'belt',True)
def bandpos(a,t):
 return .035*sin(2*pi*a),.011-.036*cos(2*pi*a),1.332+.028*t
grid('Neck band',64,4,bandpos,band,'Neck_M',True)
for side in [-1,1]:
 def flap(a,t):
  x=side*((1-t)*(.005+.038*a)+t*(.044+.036*a))
  z=(1-t)*(1.31+.014*a)+t*(1.256+.04*a)
  return x,front(x,z)-.008-.003*sin(a*pi),z
 grid('Point collar',14,18,flap,white,thick=.004)
 def tail(a,t):
  z=1.284-t*(.102+side*.01)+.006*abs(2*a-1)*t
  x=side*(.004+.019*t+.006*sin(t*pi)+(.012+.005*t)*(a-.5))
  return x,front(x,z)-.013-.005*sin(pi*t)-.002*sin(a*pi),z
 grid('Ribbon tail',7,23,tail,band)
 def loop(a,t):
  z=1.288+.005*t+(.014+.016*t)*(a-.5)
  x=side*(.004+.036*t-.003*(2*a-1)**2*t)
  return x,front(x,z)-.019-.008*sin(t*pi)-.004*sin(a*pi*2),z
 grid('Folded bow',12,10,loop,stock,thick=.004)
def knot(a,t):
 x=.013*cos(2*pi*a)*sin(.02+3.1*t);z=1.288+.012*cos(.02+3.1*t)
 return x,front(x,z)-.025+.009*sin(2*pi*a)*sin(.02+3.1*t),z
grid('Bow knot',20,13,knot,trim,closed=True,thick=0)
s.frame_set(1);s.render.filepath='//shorts-frames/'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('lilac-dragon-shorts-v7.blend'),compress=True)
s.render.resolution_percentage=48;s.eevee.taa_render_samples=5

