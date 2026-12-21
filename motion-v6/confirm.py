exec(open('validate.py').read().split('initial=')[0])
rig=O['rig'];sigs=[];z=[];o=O['body']
idx=[v.index for v in o.data.vertices if 0<v.co.x and .28<v.co.z<.68]
for f in range(1,496):
 s.frame_set(f);sigs.append(snap())
 if f>=456:
  dg=bpy.context.evaluated_depsgraph_get();z.append(geo('body')[idx,2].min()*1000)
diff=abs(np.array(sigs)-np.load('first-export/original-motion.npy'))
print('compare to full V6 first render before f446',diff[:445].max(),'camera lights face',diff[:,16*len(rig.pose.bones):].max())
print('changed bones',[(pb.name,round(float(diff[:,16*i:16*(i+1)].max()),6)) for i,pb in enumerate(rig.pose.bones) if diff[:,16*i:16*(i+1)].max()>1e-6])
print('knee min max mm',min(z),max(z))
