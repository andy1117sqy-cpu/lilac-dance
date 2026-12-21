from PIL import Image,ImageDraw,ImageFont
out=Image.new('RGB',(1760,1876),'#111325')
draw=ImageDraw.Draw(out)
def label(x,y,t,size,color='#ebe8fa',anchor='lm'):
 draw.text((x,y),t,font=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',size),fill=color,anchor=anchor)
accent='#99f2d9'
label(38,52,'LILAC DRAGON    /    Motion study',40)
label(1722,52,'V5   +   V6      •      30 fps',27,accent,'rm')
for j,(title,frames,crop) in enumerate([('Knee lift and return',[219,224,236,242,244],(160,630,960,1430)),('Wrist and hand transitions',[191,220,239,286,454],(138,120,938,920)),('Landing and crouch',[450,453,455,458,470],(38,164,1054,1622))]):
 y=108+j*546
 label(36,y+15,title,28,accent)
 for k,f in enumerate(frames):
  x=128+321*k
  label(x+155,y+57,'F %03d     /     %.2f s'%(f,(f-1)/30),21,'#c2bfdc','mm')
  for v,path in enumerate(['../motion-v5/','']):
   a=Image.open(path+'frames/%04d.png'%f)
   if j==2:
    x0,y0,w,h=38,145,1016,1530;ht=294
   elif j==0:
    x0,y0,w,h=26,509,1028,1120;ht=217
   else:
    x0,y0,w,h=[(140,324,762,505),(283,300,662,447),(282,302,674,455),(192,293,719,482),(65,384,949,655)][k];ht=217
   h=max(h,round(w*ht/300));ww=round(ht*w/h);X=x+(310-ww)//2;Y=y+86+v*(ht+9)
   if k==0:label(44,Y+ht//2,'V'+str(v+5),32,accent if v else '#c2bfdc')
   tile=a.crop((x0,y0,x0+w,y0+h)).resize((ww,ht),Image.Resampling.LANCZOS)
   out.paste(tile,(X,Y))
out.save('lilac-dragon-motion-study-v6.jpg',quality=96,subsampling=0)
out.resize((1056,1126),Image.Resampling.LANCZOS).save('panel.jpg',quality=94)


