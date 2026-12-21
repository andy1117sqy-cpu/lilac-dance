from PIL import Image,ImageDraw,ImageFont
import numpy as np
out=Image.new('RGB',(1740,1460),'#12172b');d=ImageDraw.Draw(out)
mint='#92edda';pearl='#f2f1ff';soft='#bdc4e1'
def label(x,y,t,size=25,color=pearl,anchor='lm',font='segoeuib'):
 d.text((x,y),t,font=ImageFont.truetype('C:/Windows/Fonts/'+font+'.ttf',size),fill=color,anchor=anchor)
label(44,57,'Lilac Dragon    /    Movement study',43)
label(1694,58,'V7    →    V8      •      30 fps',30,mint,'rm')
d.line((44,111,1696,111),fill='#3f4564',width=2)
for i,(f,name,rect) in enumerate([(224,'Heel fold',(120,510,944,1430)),(241,'Knee hold',(120,510,944,1430)),(456,'Weight transfer',(77,301,1035,1623)),(470,'Lower hand',(227,788,889,1526))]):
 x=124+i*397
 label(x+187,155,name,27,mint,'mm')
 label(x+187,191,'F %03d    /    %.2f s'%(f,(f-1)/30),20,soft,'mm')
 for j,folder in enumerate(['../motion-v7/tailored-frames','precision']):
  img=Image.open(folder+'/%04d.png'%f)
  y=228+450*j
  if not i:label(34,y+211,'V'+str(7+j),34,mint if j else soft)
  a=img.crop(rect);w=round(427*a.width/a.height)
  out.paste(a.resize((w,427),Image.Resampling.LANCZOS),(x+(384-w)//2,y))
label(42,1188,'Closing wrist path',30,mint)
label(42,1236,'Frame 470',24,soft)
label(42,1295,'The wrist drops 6.3 cm and the fingers curl inward as the',25,pearl,font='segoeui')
label(42,1333,'arm settles beside the knee. The eye gesture stays in place.',25,pearl,font='segoeui')
for j,folder in enumerate(['../motion-v7/tailored-frames','precision']):
 a=Image.open(folder+'/0470.png').crop((230,370,920,890));x=875+j*414
 out.paste(a.resize((388,292),Image.Resampling.LANCZOS),(x,1135))
 label(x+13,1162,'V'+str(7+j),22)
out.save('lilac-dragon-shorts-study-v8-precision.jpg',quality=96,subsampling=0)
out.resize((870,730),Image.Resampling.LANCZOS).save('precision-preview.jpg',quality=92)





