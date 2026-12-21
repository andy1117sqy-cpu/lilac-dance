import numpy as np,bpy,sys
s=bpy.context.scene;O=s.objects;B=O['rig'].pose.bones
name=sys.argv[-1];d=np.load("body.npz");v=d['v'];edges=d['edges'];ws=d['w'];names=d['names'].tolist()
def length(x):return np.linalg.norm(x,axis=-1)
a,b=edges.T
m=(v[a]+v[b])/2
def segment(x):return (abs(x[:,0])-.258)*.7-(x[:,2]-1.12)*.713
z=segment(m)
rest=length(v[a]-v[b]);uses=(rest>.002)&(abs(m[:,0])>.126)&(m[:,2]>.86)
area={'top':(-.21,-.055),'elbow':(-.055,.052),'forearm':(.052,.16),'wrist':(.16,.221),'palm':(.221,.25),'finger':(.25,.34)}
allv=[];poses=[];tips=[]
for f in range(1,496):
 s.frame_set(f);dg=bpy.context.evaluated_depsgraph_get()
 ob=O['body'].evaluated_get(dg);p=np.empty(v.shape,'f');ob.data.vertices.foreach_get('co',p.ravel());allv.append(p)
 poses.append([tuple(B[n+'_'+side].head) for side in 'LR' for n in ['Shoulder','Elbow','Wrist','Hip','Knee','Ankle','Head'] if n+'_'+side in B])
 tips.append([tuple(B[n+'Finger3_'+side].tail) for side in 'LR' for n in ['Index','Middle','Thumb','Ring','Pinky']])
p=np.array(allv);np.savez(name+'.npz',p=p,poses=poses,tips=tips)
for n,(l,r) in area.items():
 mask=uses&(z>=l)&(z<r)
 rat=length(p[:,a[mask]]-p[:,b[mask]])/rest[mask]
 print(n,mask.sum(),'ratio',np.percentile(rat,[0,1,5,50,95,99,100]).round(3),'outliers',((rat<.65)|(rat>1.35)).sum(),'worst',np.argmax(rat.max(1))+1)
for n in [o for o in O['rig'].pose.bones if 'ElbowPart1' in o.name]:print(n.name,n.parent.name)

