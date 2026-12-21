import bpy,math,collections
s=bpy.context.scene;rig=s.objects['rig'];B=rig.pose.bones
last={};jumps=collections.defaultdict(list)
for f in range(1,496):
 s.frame_set(f)
 for n in ('Shoulder','Elbow','Wrist','Hip','Knee','Head'):
  for sd in (['_L','_R'] if n!='Head' else ['_M']):
   b=B[n+sd];q=b.matrix.to_quaternion();v=b.tail
   if n+sd in last:
    qq,vv=last[n+sd]
    angle=math.degrees(qq.rotation_difference(q).angle);angle=min(angle,360-angle)
    jumps[n].append((round(angle),f,sd,round((v-vv).length,3)))
   last[n+sd]=q.copy(),v.copy()
for n,v in jumps.items():print(n, sum(a[0]>75 for a in v),sorted(v,reverse=True)[:12])

