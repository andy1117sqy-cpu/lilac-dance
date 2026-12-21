from PIL import Image,ImageDraw,ImageFont
import numpy as np
scales=np.load('ortho.npy')
def tile(data,folder,f,side):
 n=data['n'].tolist();i=f-1
 w=data['p'][i,n.index('Wrist_'+side)]
 t=data['t'][i,[n.index(fg+'Finger3_'+side)for fg in ['Index','Middle','Ring','Pinky','Thumb']]]
 c=data['c'][i]
 v=.52*w+.36*t.mean(axis=0)+.12*t[np.linalg.norm(t-w,axis=-1).argmax()]
 pos=np.array([540,864])+np.array([1,-1])*1728/scales[i]*(c[:2,:3]@v+c[:2,3])
 a=Image.open(folder+'/%04d.png'%f)
 r=int(.142*1728/scales[i])
 x,y=np.clip(pos,[r,r],[1080-r,1728-r]).astype(int)
 return a.crop((x-r,y-r,x+r,y+r)).resize((310,310),Image.Resampling.LANCZOS)
out=Image.new('RGB',(1790,1640),'#12172b')
draw=ImageDraw.Draw(out)
mint='#92edda';pearl='#f2f1ff';soft='#bdc4e1'
def title(x,y,t,size=25,color=pearl,anchor='lm'):
 draw.text((x,y),t,font=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',size),fill=color,anchor=anchor)
title(50,59,'Lilac Dragon    /    Hand movements',44)
title(1743,62,'Matched frames     •     30 fps',27,mint,'rm')
draw.line((48,111,1741,111),fill='#3f4564',width=2)
rows=[[(1,'L','Opening palm'),(89,'L','Eye loop'),(171,'L','Wrist turn'),(190,'L','Thumb extension'),(209,'L','Downward point')],[(223,'L','Chin gesture'),(223,'R','Free hand'),(319,'L','Open fingers'),(416,'R','Little finger'),(470,'R','Closing drape')]]
for i,row in enumerate(rows):
 y=158+743*i
 for j,(f,side,label) in enumerate(row):
  x=126+326*j
  title(x+155,y,label,27,mint,'mm')
  title(x+155,y+35,'F %03d    /    %.2f s'%(f,(f-1)/30),21,soft,'mm')
  for k,(file,folder) in enumerate([('v7','../motion-v7/tailored-frames'),('precision','precision')]):
   ty=y+66+319*k
   if j==0:title(36,ty+155,['V7','V8'][k],33,[soft,mint][k])
   with np.load(file+'.npz')as data:out.paste(tile(data,folder,f,side),(x,ty))
out.save('lilac-dragon-finger-study-v8-precision.jpg',quality=97,subsampling=0)
out.resize((895,820),Image.Resampling.LANCZOS).save('precision-detail.jpg',quality=95)


