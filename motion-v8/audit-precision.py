import bpy,os,numpy as np,sys,pathlib,collections,json,hashlib
from mathutils.bvhtree import BVHTree as T
s=bpy.context.scene;O=s.objects;B=O['rig'].pose.bones
short='shorts' in bpy.data.filepath;v='precision' if short else 'pleats' if 'v7.blend' in bpy.data.filepath else 'previous'
print('file',bpy.data.filepath,'Blender',bpy.app.version_string,'frames',s.frame_start,s.frame_end,s.render.fps,'engine',s.render.engine,'view',s.view_settings.view_transform,'resolution',s.render.resolution_x,s.render.resolution_y,'camera',s.camera.name)
print('links',len(bpy.data.libraries),'missing',[(p,os.path.exists(p))for p in bpy.utils.blend_paths(absolute=True,packed=False) if not os.path.exists(p)],'audio',[(o.name,bool(o.packed_file))for o in bpy.data.sounds])
sys.path.insert(0,str(pathlib.Path.home()/'.codex'/'skills'/'blender-facial-shapekeys'/'scripts'))
import shapekeys
report=shapekeys.run(mesh='face',report=True);print('face report',str(report)[:280])
open(v+'-face.json','w').write(json.dumps(report,default=str))
def digest(ob):
 data=[tuple(v.co) for v in ob.data.vertices]
 return hashlib.sha256(np.array(data).tobytes()).hexdigest()[:16]
def mhash(m):
 if not m.node_tree:return ''
 q=[(n.type,n.name,[str(tuple(p.default_value))if hasattr(p.default_value,'__len__') else str(p.default_value)for p in (*n.inputs,*n.outputs)if hasattr(p,'default_value') and p.type in ['FLOAT','VALUE','RGBA','VECTOR']]) for n in m.node_tree.nodes]
 return hashlib.sha256(str(q).encode()).hexdigest()[:16]
print('protected geometry and materials',[(x,digest(O[x]),mhash(O[x].data.materials[0]))for x in ['hair','face','horn1','horn-1','scalp']])
F=['open_mouth','grin','lid1','lid-1','closed_eye1','closed_eye-1','face','hair']
for name in F:
 o=O[name];w=[sum(g.weight for g in p.groups if o.vertex_groups[g.group].name in B)for p in o.data.vertices]
 print(name,'v',len(w),'range',np.round([min(w),max(w)],6),'keys',([b.name for b in o.data.shape_keys.key_blocks][:8]if o.data.shape_keys else None),'parent',o.parent.name if o.parent else '-')
def tree(n):return T.FromObject(O[n],dg)
sigs=[];cams=[];curves=[];stats=collections.defaultdict(list);floors=[];bounds=[];cap=[];r=[]
for f in range(1,496):
 s.frame_set(f);dg=bpy.context.evaluated_depsgraph_get()
 sigs.append(np.array([np.array(b.matrix)for b in B]))
 cam=[]
 for o in sorted([o for o in s.objects if o.type in ('CAMERA','LIGHT')],key=lambda o:o.name):
  cam.extend(np.array(o.matrix_world).ravel())
  cam.extend([o.data.lens,o.data.ortho_scale] if o.type=='CAMERA' else [o.data.energy,*o.data.color])
 cams.append(cam)
 a=[]
 for name in F:
  o=O[name];a.extend([o.hide_render,*o.scale])
  if o.data.shape_keys:a.extend([p.value for p in o.data.shape_keys.key_blocks])
 curves.append(a)
 if v=='previous':continue
 body=tree('body');hair=tree('hair');bp=O['body'].data.polygons
 def log(n,h):
  if len(h):stats[n].append((f,len(h)))
 if short:
  yoke=tree('High rise yoke')
  hits=body.overlap(yoke)
  log('yoke x body',hits)
  log('yoke x non-twill',[(i,j)for i,j in hits if bp[i].material_index!=4])
  log('hair x yoke',hair.overlap(yoke))
  log('yoke x waist',yoke.overlap(tree('waistband')))
 else:log('hair x skirt',hair.overlap(tree('skirt')))
 log('hair x blouse',hair.overlap(tree('blouse')))
 log('hair x eye',[(i,j)for i,j in tree('face').overlap(hair) if O['face'].data.polygons[i].material_index in [4,5,6,7,8,9]])
 log('hair x arm',[(i,j) for i,j in body.overlap(hair) if abs(bp[i].center.x)>.19])
 o=O['body'].evaluated_get(dg);p=np.empty(len(o.data.vertices)*3,'f');o.data.vertices.foreach_get('co',p)
 p=p.reshape(-1,3)
 if f==1:
  rest=np.array([x.co[:]for x in O['body'].data.vertices])
  sel=[(rest[:,2]<.07)&(k*rest[:,0]>0)for k in [1,-1]]
 floors.append([p[k,2].min() for k in sel])
 if f in (230,456,459,470,495):print('frame',f,'wrist R / L',np.round([B['Wrist_R'].head[:],B['Wrist_L'].head[:]],4).tolist(),'shoe heights',floors[-1])
for n,k in stats.items():print(n,'#frames',len(k),'first,last',k[:2],k[-2:])
np.savez(v+'-motion.npz',rig=sigs,camera=cams,expressions=curves,feet=floors)
print('expressions varying channels',np.nonzero(np.ptp(curves,axis=0)>.0001)[0])
if floors:print('both airborne >10mm',np.nonzero(np.min(floors,axis=1)>.010)[0]+1,'lowest',np.min(floors))
open(v+'-overlap.json','w').write(json.dumps(stats))





