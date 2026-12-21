import bpy
s=bpy.context.scene
for f in [366,367,368,369,370,371]:
 s.frame_set(f)
 B=s.objects['rig'].pose.bones
 print(f,[tuple(round(v*100) for v in (B['Chest_M'].matrix.to_quaternion()@B['Chest_M'].bone.matrix_local.to_quaternion().inverted()).inverted()@(B[a+sd].head-B['Chest_M'].head)) for sd in ['_R','_L'] for a in ['Elbow','Wrist','MiddleFinger1']])

