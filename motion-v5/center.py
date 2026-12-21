exec(open('pass3.py').read().split('last={}')[0])
last={}
for f in range(1,496):
 sd,sg=('_R',-1) if 130<=f<=170 else ('_L',1)
 eye=span(81,86,103,107)+span(134,138,157,161)
 finish=span(451,460,496,497)
 if eye+finish<1e-6:continue
 s.frame_set(f)
 p={b.name:b.head.copy() for b in B};q={b.name:b.matrix.to_quaternion()@R[b.name].inverted() for b in B}
 n,k,wr='Shoulder'+sd,'Elbow'+sd,'Wrist'+sd
 o,h,w=p[n],p[k],p[wr]
 tap=(beat(87,5)+beat(101,5)) if sg==1 else (beat(140,5)+beat(153,5))
 dx=-sg*(37-7*tap)*eye+18*finish
 dy=(19-5*tap)*eye-24*finish
 cam=s.camera;v=cam.matrix_world.to_quaternion()@V((dx,dy,0))*cam.data.ortho_scale/1728
 a,b=ik(n,k,o,h,w+v,h)
 for z in [n,k,wr]: last[z]=B[z].rotation_quaternion.copy()
 put(n,a,q['Scapula'+sd]);put(k,b,a);put(wr,q[wr],b)
s.frame_set(1);bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('polished.blend'),compress=True)

