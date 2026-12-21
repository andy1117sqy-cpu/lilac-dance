import bpy
for n in ['body','hair','face','skirt','skirt_outline','bootL','tassel']:
 o=bpy.data.objects[n];print(n,len(o.data.vertices),o.location,o.scale, [tuple(round(x,3) for x in v) for v in o.bound_box][::6],[(m.type,m.name) for m in o.modifiers], [g.name for g in o.vertex_groups][:15],o.parent)
print([k.name for k in bpy.data.shape_keys][:30])
s=bpy.context.scene; print(s.view_settings.view_transform,s.camera.data.type,s.render.resolution_x, s.render.resolution_y, s.world.node_tree.nodes.keys())
