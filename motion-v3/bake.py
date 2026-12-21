# Symmetric rotation smoothing, strongest only at rapid changes of direction.
def angle(a,b):
 return degrees(2*acos(min(1,abs(a.dot(b)))))
for sd in ['_L','_R']:
 for bone in ['Shoulder','Elbow','Wrist']:
  n=bone+sd
  qs=[row[n] for row in snap]
  for it in range(4):
   tmp=qs.copy()
   for i in range(1,len(qs)-1):
    left,q,right=qs[i-1:i+2]
    speed=max(angle(left,q),angle(q,right))
    alpha=.48*smooth((speed-22)/44)
    if it==0:alpha=max(alpha,.15)
    tmp[i]=q.slerp(q.slerp(left,.5).slerp(q.slerp(right,.5),.5),alpha*2)
   qs=tmp
  for row,q in zip(snap,qs):row[n]=q
prev={}
for f,world in enumerate(snap,1):
 for sd in ['_L','_R']:
  for n in ['Shoulder','Elbow','Wrist']:
   put(n+sd,world[n+sd])
  put('ElbowPart1'+sd,world['Elbow'+sd].slerp(world['Wrist'+sd],.55))
s.frame_set(1)
for name,fr in [('Sweep',9),('Crown',18),('Shake',61),('Shade',89),('Answer',114),('Point',175),('Reach',190),('Lift',219),('Touch',244),('Salute',273),('Fan',300),('Cross',368),('V',443),('Land',450),('Finish',458)]:s.timeline_markers.new(name,frame=fr)
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  area.spaces.active.region_3d.view_perspective='CAMERA'
  area.spaces.active.overlay.show_overlays=False
r.filepath='//frames/'
r.resolution_x=1080;r.resolution_y=1728;s.eevee.taa_render_samples=12
bpy.ops.file.pack_all()
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('action.blend'),compress=True)


