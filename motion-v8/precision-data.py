import bpy,numpy as np
s=bpy.context.scene;O=s.objects;rig=O['rig'];B=rig.pose.bones
names=[b.name for b in B];p=[];m=[];a=[];ts=[];cam=[]
for f in range(1,496):
 s.frame_set(f);p.append([v.head[:]for v in B]);m.append([v.matrix.to_quaternion()[:]for v in B]);a.append([v.rotation_quaternion[:]for v in B]);ts.append([v.tail[:]for v in B]);cam.append(np.array(s.camera.matrix_world.inverted()))
np.savez('v7.npz' if 'v7' in bpy.data.filepath else 'precision.npz',p=p,m=m,r=a,n=names,t=ts,c=cam)
print([(v.name,v.parent.name if v.parent else '',round(v.bone.length,4))for v in B if 'Finger' not in v.name and '_L' not in v.name])




