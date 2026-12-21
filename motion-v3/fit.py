import numpy as np,csv
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d as filter1
F=np.loadtxt('drawing-cuts.txt',dtype=int)
P=np.load('primary.npy');A=np.load('actor.npy')
ff=np.arange(1,496)
# Preserve holds. Strong accelerations are timed to the first new drawing.
mid=F+(np.r_[F[1:],496]-F-1)*.39
mid[-1]=469
def curve(x):
 return filter1(PchipInterpolator(mid,x,axis=0)(np.clip(ff,mid[0],mid[-1])),.71,axis=0,mode='nearest')
def anim(points,sd=.85):
 return filter1(PchipInterpolator([i[0] for i in points],[i[1:] for i in points],axis=0)(ff),sd,axis=0,mode='nearest')
def get(x,y):return np.interp(ff,x,y)
curves=[]
for row in open('cues.txt'):
 f,gesture,feet,body=row.strip().split('|')
 curves.append((int(f),gesture,feet,body))
with open('cue-sheet.csv','w',newline='') as file:
 writer=csv.writer(file);writer.writerow(['first','last','time_s','hands','support_and_weight','turn_or_occlusion','tracked_wrist_R_xy','tracked_wrist_L_xy','low_arm_score'])
 for i,f in enumerate(F):
  _,g,c,d=next(o for o in reversed(curves) if o[0]<=f)
  writer.writerow([f,F[i+1]-1 if i+1<len(F) else 495,round((f-1)/30,4),g,c,d,*[str(P[i,j,:2].round().astype(int).tolist()) for j in (10,9)],bool(P[i,7:11,2].min()<3)])
shoulder=P[:,5:7,:2].mean(1)
pelvis=P[:,11:13,:2].mean(1)
# Upper alignment from screen-space master, fixed bones, depth directed by keys
limbs=curve(P[:,5:11,:2]-shoulder[:,None])
eyes=P[:,1,:2]-P[:,2,:2]
roll=curve(np.clip(np.degrees(np.arctan2(eyes[:,1],eyes[:,0])),-34,34))
hip=curve(pelvis)
chest=curve(shoulder)
head=curve(P[:,0,:2])
# Registration anchors and body comparisons. Actor is auxiliary only.
ma=np.array([1,9,18,56,90,114,141,175,216,223,244,269,275,300,311,338,353,368,389,410,439,450,455,495])
ac=np.array([1,12,24,58,90,115,144,176,216,225,248,269,277,300,313,341,360,372,390,410,439,449,455,len(A)])
actor=A[np.minimum(len(A)-1,np.round(np.interp(ff,ma,ac)-1).astype(int))]
# Limit the human contributions to lateral knee changes in visible segments.
knee=curve(P[:,13:15,0])
drift=(actor[:,13:15,0]-actor[:,15:17,0])
knee+=np.clip(filter1(drift,1.5,axis=0),-22,22)*.14*get([1,50,62,156,165,264,276,285,298,380,396,405,416,431,437,495],[0,0,1,1,0,0,1,1,0,0,1,0,1,1,0,0])[:,None]
# Heading, rib yaw, gaze, pitch and weighted pelvis roll
body=anim([(1,0,0,-3,0,0),(10,0,0,-3,-3,0),(20,0,-6,-6,1,2),(31,-2,-8,-10,1,1),(40,-26,-20,-13,8,7),(52,-26,-19,-12,8,6),(56,-11,13,4,2,-3),(66,-7,11,0,-3,-5),(76,-16,7,0,-1,-6),(93,-19,5,0,1,-7),(107,-8,0,-9,-4,1),(117,17,-4,-5,5,7),(132,8,14,8,-1,1),(142,14,10,4,-4,7),(157,12,8,4,3,4),(161,0,1,-2,12,0),(170,0,-9,-5,0,0),(180,0,-13,-8,-3,-1),(193,-5,-19,-5,7,4),(208,7,-9,-6,5,-3),(216,25,22,9,-3,-5),(222,54,37,15,2,-8),(230,52,33,10,3,-6),(241,52,39,17,1,-7),(245,30,10,4,6,-3),(252,27,36,24,8,-5),(256,32,35,22,9,-2),(260,-8,-12,-13,2,-5),(268,-5,-9,-6,3,-4),(272,-1,5,3,-6,3),(280,17,-7,-2,-5,8),(286,-1,-12,-18,-6,6),(294,-37,-39,-29,4,-6),(301,-54,-66,-48,-6,-8),(310,-62,-69,-55,-17,-7),(319,-55,-48,-18,4,-6),(327,-46,-43,-9,9,-4),(335,-32,-28,-12,6,-2),(341,1,-3,-5,-2,0),(346,2,0,3,-3,0),(354,0,1,6,21,0),(361,2,1,5,19,1),(371,16,2,1,7,8),(377,15,3,-7,1,8),(385,-7,-9,-8,-2,0),(399,-15,-16,-2,6,-8),(411,-13,-4,-9,-2,-5),(423,9,15,7,2,4),(432,20,17,14,5,9),(437,6,-3,-2,1,2),(443,3,15,9,-4,0),(449,17,23,19,3,1),(453,31,21,11,6,2),(458,34,31,12,7,3),(466,34,32,10,4,2),(495,34,32,10,4,2)])
# Manual depth in centimetres and shape ID for character R and L
# J spread, F closed, P index, H soft, T index+thumb, D drape, V face frame
codes="""1 33 P 9 P
5 33 F 6 P
9 4 J 6 J
11 4 J 5 J
14 7 J 10 F
18 14 H 21 H
33 14 H 21 H
43 14 H 21 H
53 14 H 21 H
54 26 J 18 J
56 27 F 13 F
59 18 F 10 F
61 11 F 17 F
64 17 F 12 F
66 10 F 10 F
69 17 F 12 F
71 11 F 10 F
74 18 F 11 F
76 12 F 13 F
79 11 J 10 F
81 9 H 13 F
84 7 J 19 V
89 6 H 22 V
94 7 H 22 V
99 8 J 22 V
103 9 J 22 V
106 10 J 14 F
109 28 F 11 F
111 11 F 12 F
114 12 F 17 F
116 18 F 12 F
119 11 F 17 F
121 10 F 10 F
124 11 F 24 F
126 16 F 11 F
129 11 F 13 F
131 16 J 16 H
134 32 F 10 J
136 21 F 8 H
139 21 V 8 H
141 23 V 7 H
145 21 F 8 H
149 21 F 8 H
151 23 V 8 H
154 23 V 7 H
158 17 V 11 J
161 20 J 21 D
164 10 H 17 J
168 8 H 14 P
171 8 H 6 T
175 7 H 6 T
183 7 H 6 T
186 8 H 25 T
190 8 H 39 P
194 8 H 38 P
196 8 H 33 P
199 9 H 33 P
201 9 H 29 P
204 8 H 32 P
206 9 H 34 P
209 9 H 36 P
213 9 H 36 P
216 7 H 24 P
219 6 H 21 P
223 6 H 22 P
226 6 H 21 P
230 6 H 21 P
240 6 H 20 P
244 12 H 23 J
248 10 D 21 P
251 12 D 22 P
255 23 D 24 P
258 32 P 19 D
259 29 P 13 J
260 19 P 11 J
268 23 P 10 H
269 16 J 10 H
271 13 P 10 H
273 17 P 10 H
283 18 P 12 H
285 15 P 23 D
288 18 H 31 J
290 19 F 32 D
293 17 F 32 H
296 17 F 33 H
300 17 J 34 J
303 17 J 31 J
311 17 J 31 J
319 17 J 32 J
323 17 J 32 J
326 19 F 32 D
330 33 H 19 H
334 30 H 18 H
338 17 H 17 H
341 16 P 16 P
344 12 P 12 P
346 23 J 23 J
349 28 J 28 J
353 22 J 22 J
360 22 J 22 J
364 34 H 21 H
368 34 H 20 H
375 34 H 20 H
379 34 H 20 H
381 24 J 18 H
384 16 J 19 H
386 24 P 20 H
389 28 P 18 H
393 23 P 18 H
403 20 P 18 H
406 18 P 18 J
410 15 P 16 F
414 15 P 15 F
416 16 P 15 P
426 16 P 15 P
430 34 H 20 H
433 28 H 14 H
436 8 J 8 J
439 6 J 6 J
443 5 J 5 J
446 5 J 5 J
450 7 H 8 F
453 25 J 13 F
455 39 D 23 V
458 37 D 23 V
461 36 D 23 V
468 36 D 23 V
495 36 D 23 V"""
types={'P':[0,1,0,.4],'F':[1,1,0,.7],'T':[0,1,0,0],'J':[0,0,1,0],'V':[.03,.12,.3,.12],'H':[.14,.2,.15,.15],'D':[.24,.29,.17,.17]}
rows=[]
for line in codes.splitlines():
 f,d1,r,d2,l=line.split();rows.append((int(f),int(d2),*types[l],int(d1),*types[r]))
grip=anim(rows,.55).reshape(-1,2,5)
hands=[]
for base in (91,112):
 h=P[:,base+9,:2]-P[:,base,:2]
 h/=np.maximum(np.linalg.norm(h,axis=1)[:,None],1)
 hands.append(curve(h))
np.savez('fit.npz',roll=roll,hip=hip,chest=chest,head=head,body=body,knee=knee,limbs=limbs,grip=grip,hands=np.stack(hands,axis=1))

