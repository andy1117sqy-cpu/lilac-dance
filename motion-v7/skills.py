import sys,bpy,json,os,pathlib
s=bpy.context.scene
for mod,folder in [('rig_check','character-rigging'),('qa_check','asset-qa'),('garment','clothing')]:
 sys.path.insert(0,str(pathlib.Path.home()/'.codex'/'skills'/('blender-'+folder)/'scripts'))
 prefix='v7' if 'v7.blend' in bpy.data.filepath else 'v5'
 try:
  fn=__import__(mod).run
  kwargs=dict(rig_check=dict(armature='rig',meshes=['body','body_outline'],profile='game'),qa_check=dict(objects=['body','skirt'],profile='render'),garment=dict(body='body',check='skirt',frames='1,87,219,224,230,241,244,305,441,450,454,456,459,470,495'))[mod]
  q=fn(**kwargs)
  open(prefix+'-'+mod+'.json','w').write(json.dumps(q,indent=2,default=str))
  print(mod,[(k,str(v)[:400]) for k,v in q.items() if k in ['pass','ok','warnings','skipped','failed_count','errors','worst']])
 except Exception as err: print(mod,'ERROR',repr(err))

