import numpy as np, cv2 as cv
from review import crop
d=np.load('body.npz');m=np.load('mapping.npz');v=d['v']
start=m['start'];end=m['end'];a=end-start;side=np.cross(a,[0,1,0])
xy=np.stack([(v-start)@a/(a@a),(v-start)@side/(a@a)],1)
face=m['tri'];center=xy[face].mean(1)
face=face[(center[:,0]>-.27)&(center[:,0]<1.52)&(abs(center[:,1])<.36)&(v[face,0].mean(1)>.17)]
face=face[np.argsort(v[face,1].mean(1))[::-1]]
base=(36,23,18);white=(255,248,244);mint=(224,244,145);mute=(210,190,179)
c=np.full((1540,1664,3),base,np.uint8)
def say(x,y,text,size=.64,col=white,weight=1):cv.putText(c,text,(x,y),cv.FONT_HERSHEY_SIMPLEX,size,col,weight,cv.LINE_AA)
say(56,71,'Lilac Dragon   /   Arm deformation',1.32,white,2)
say(56,114,'Left forearm in the rest pose. Colour shows the strongest bone influence on each triangle.',.72,mute)
cols={'ShoulderPart1':(111,94,95),'Elbow':(186,121,97),'Forearm25':(206,195,82),'ElbowPart1':(155,222,113),'Forearm75':(107,216,226),'ForearmRoll':(122,143,252),'Wrist':(231,158,217)}
for j,data in enumerate([d,m]):
 x0=55+814*j;w=data['w'];names=data['names']
 say(x0,177,['V3    /    One forearm helper','V4    /    Four roll helpers'][j],.85,[mute,mint][j],2)
 layer=np.full((292,740,3),(53,37,30),np.uint8)
 loc=np.round(xy*[461,-461]+[131,136]).astype('int32')
 for t in face:
  name=names[w[t].mean(0).argmax()][:-2]
  cv.fillConvexPoly(layer,loc[t],cols.get(name,(119,96,118)),cv.LINE_AA)
  cv.polylines(layer,[loc[t]],True,(68,47,54),1,cv.LINE_AA)
 cv.line(layer,(131,136),(592,136),white,2,cv.LINE_AA)
 for f in ([0,.5,1] if j==0 else [0,.246,.50,.738,.984]):
  point=(int(131+461*f),136);cv.circle(layer,point,8,base,-1,cv.LINE_AA);cv.circle(layer,point,5,white,-1,cv.LINE_AA)
 c[203:495,x0:x0+740]=layer
 for tx,label in [(92,'Elbow'),(569,'Wrist')]:say(x0+tx,478,label,.59)
 if j:
  for k,key in enumerate(list(cols.keys())[1:]):
   x=x0+[0,126,236,346,465,606][k];cv.circle(c,(x+7,535),7,cols[key],-1,cv.LINE_AA)
   say(x+24,542,['Elbow','25%','50%','75%','100%','Wrist'][k],.59)
 else:say(x0,542,'Wrist bend and forearm twist shared one helper.',.69,mute)
say(55,621,'Matched frames    /    V3 left, V4 right',.91,white,2)
for k,(n,s,p,label) in enumerate([(50,0,1,'Bent elbow'),(88,1,0,'Wrist turn'),(311,0,0,'Open palm'),(363,0,0,'Inward sweep')]):
 x=55+(k%2)*814;y=697+(k//2)*426
 say(x,y-18,f'{n:03}    /    {label}',.71,mint,1)
 pic=crop(n,s,p,'frames',370)
 c[y:y+370,x:x+740]=pic
 c[y:y+370,x+369:x+371]=base
cv.imwrite('lilac-dragon-rig-comparison-v4.png',c)
cv.imwrite('small.jpg',cv.resize(c,(832,770),interpolation=cv.INTER_AREA))

