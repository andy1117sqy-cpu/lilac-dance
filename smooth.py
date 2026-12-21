p=open('starlight.py').read().replace("review/lilac-starlight.blend","review/lilac-dragon-dance.blend").replace("for f in range(1,496):","snap=[]\nfor f in range(1,496):").replace("  n='Elbow'+side", """  # Keep the elbows outside the ribcage when crossing to the opposite side
  a+=sg*14*smooth((10-sg*x)/9)*smooth((d-10)/9)*smooth((19-z)/16)
  n='Elbow'+side""").replace("s.frame_set(1)", """ snap.append(world.copy())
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
    alpha=.48*smooth((speed-19)/44)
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
s.frame_set(1)""")
open("release.py","w").write(p)
