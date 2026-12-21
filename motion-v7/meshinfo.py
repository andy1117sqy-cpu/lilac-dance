import bpy,numpy as np
s=bpy.context.scene;O=s.objects;ob=O['body']
for n in ('body','blouse','waistband','collar','placket','bootL','sockL'):
 o=O[n];x=np.array([v.co[:] for v in o.data.vertices]);p=o.data.polygons
 np.savez('mesh-'+n+'.npz',v=x,f=np.array([list(t.vertices)+[-1]*(6-len(t.vertices))for t in p]),mat=[t.material_index for t in p])
 print(n,[(m.name,m.use_deform_preserve_volume) for m in o.modifiers if m.type=='ARMATURE'])
 for v in list(o.data.vertices)[::max(1,len(x)//6)]:print(v.index,np.array(v.co[:]).round(3), [(o.vertex_groups[e.group].name,round(e.weight,3)) for e in v.groups])
print([o.name for o in O if o.type=='MESH' and not o.hide_render and not 'outline' in o.name and not o.name.startswith(('lace','rim','cord','bead'))])
for m in ob.data.materials:
 print(m.name,[(n.name,n.outputs[0].default_value[:])for n in m.node_tree.nodes if n.type=='RGB'])
print([(a.name,a.domain,a.data_type)for a in ob.data.attributes])


