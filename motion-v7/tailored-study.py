from PIL import Image,ImageFont,ImageDraw
canvas=Image.new('RGB',(1600,1600),'#101328')
d=ImageDraw.Draw(canvas)
def text(x,y,t,size,fill='#efeafb',anchor='lm'):
 d.text((x,y),t,font=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',size),fill=fill,anchor=anchor)
mint='#9be8df'
text(42,53,'Lilac Dragon   /   Motion study',42)
text(1556,53,'495 FRAMES     •     30 FPS',23,mint,'rm')
for j,(f,label,rect) in enumerate([(224,'Knee lift',(64,510,1024,1470)),(453,'Landing',(40,310,1040,1310)),(459,'Hand release',(144,726,1004,1586)),(470,'Closing gesture',(248,370,928,1050))]):
 x=150+j*357
 text(x+168,119,label,25,mint,'mm')
 text(x+168,152,'F %03d    /    %.2f s'%(f,(f-1)/30),19,'#aeb4cd','mm')
 for k,(folder,title) in enumerate([('../motion-v6/frames','V6'),('frames','V7'),('tailored-frames','V7')]):
  y=185+354*k
  tile=Image.open(folder+'/%04d.png'%f).crop(rect).resize((344,344),Image.Resampling.LANCZOS)
  canvas.paste(tile,(x,y))
  if j==0:
   text(30,y+152,title,35,mint if k else '#cac6dc')
   text(30,y+195,['Original','Cloth','Shorts'][k],22)
text(44,1306,'Full pose   /   Frame 470',27,mint)
text(44,1354,'Same camera, performance and timing in both V7 cuts.',22)
text(44,1401,'The simulated pleats settle around the knee.',22)
text(44,1436,'The fitted shorts reveal the crossed leg and foot placement.',22)
for i,folder in enumerate(['../motion-v6/frames','frames','tailored-frames']):
 a=Image.open(folder+'/0470.png').crop((0,182,1080,1660)).resize((231,316),Image.Resampling.LANCZOS)
 canvas.paste(a,(844+i*241,1264))
canvas.save('lilac-dragon-motion-study-v7-final.jpg',quality=96,subsampling=0)
canvas.resize((880,880),Image.Resampling.LANCZOS).save('panel-final.jpg',quality=93)

