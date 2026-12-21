import bpy,numpy as np
s=bpy.context.scene;B=s.objects['rig'].pose.bones
for n in B:
 if 'Finger' in n.name and n.name.endswith('_L') or n.name=='Wrist_L':print(n.name,*[np.round(p,4) for p in [n.bone.head_local,n.bone.tail_local]])
for f in [18,40,61,88,96,141,175,191,223,273,304,343,355,370,390,418,444,469]:
 s.frame_set(f)
 V=lambda n: np.array(B[n].head)
 print(f,'face',V('Head_M').round(2),'hip',V('Root_M').round(2),'wrists',*[V('Wrist_'+sd).round(2) for sd in 'LR'],'knuckles',*[V('IndexFinger1_'+sd).round(2) for sd in 'LR'])

