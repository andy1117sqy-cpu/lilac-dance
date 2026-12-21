import bpy,hashlib,numpy as np
s=bpy.context.scene
def h(v):return hashlib.sha256(repr(v).encode('utf8')).hexdigest()[:20]
def mesh(o):return h(([list(v.co)for v in o.data.vertices],[list(p.vertices)for p in o.data.polygons],[[tuple(uv.uv) for uv in m.data]for m in o.data.uv_layers],[[tuple([g.group,g.weight])for g in v.groups]for v in o.data.vertices],[g.name for g in o.vertex_groups],[m.name if m else None for m in o.data.materials]))
def sockets(sl):
 return [(x.name,tuple(x.default_value)if hasattr(x.default_value,'__len__')else x.default_value)for x in sl if hasattr(x,'default_value')and x.type in ['FLOAT','VALUE','RGBA','VECTOR']]
def mats(m):
 g=m.node_tree
 if not g:return ''
 return h(([(n.name,n.type,sockets(n.inputs),sockets(n.outputs))for n in g.nodes],[(e.from_node.name,e.from_socket.name,e.to_node.name,e.to_socket.name)for e in g.links]))
ref={}
for k in ('gestures','v7'):
 if k=='v7':bpy.ops.wm.open_mainfile(filepath=bpy.path.abspath('//../motion-v7/lilac-dragon-shorts-v7-tailored.blend'),load_ui=False,use_scripts=False)
 s=bpy.context.scene
 rig=s.objects['rig']
 ref[k]={'mesh':{o.name:mesh(o)for o in s.objects if o.type=='MESH'},'materials':{m.name:mats(m)for m in bpy.data.materials},'bones':{b.name:h(([list(r) for r in b.matrix_local],b.length,b.parent.name if b.parent else None))for b in rig.data.bones}}
for t in ref['v7']:
 a=ref['v7'][t];b=ref['gestures'][t];print(t,len(a),len(b),'changed',[k for k in a.keys()|b.keys() if a.get(k)!=b.get(k)])
