import cv2 as cv,numpy as np
from PIL import Image,ImageDraw,ImageFont
out=Image.new('RGB',(1664,1846),'#101321');draw=ImageDraw.Draw(out)
def label(x,y,text,size,col='#eae6f9',bold=True):
 draw.text((x,y),text,font=ImageFont.truetype('C:/Windows/Fonts/segoeui'+('b' if bold else '')+'.ttf',size),fill=col,anchor='lm')
mint='#8fedd9'
label(36,45,'LILAC DRAGON    /    Gesture study',34)
label(1162,47,'Matched frames     •     30 fps',24,mint)
for j,(f,title,x,y,w) in enumerate([(30,'Crown and chin',489,412,524),(87,'Left eye circle',467,417,355),(141,'Right eye circle',550,450,356),(223,'Chin point',654,451,391),(307,'Fan opens',427,393,492),(369,'Crossed hands',546,603,506),(417,'Thumb and pinky',712,502,300),(470,'Closing circle',589,600,405)]):
 X=36+810*(j%2);Y=95+434*(j//2)
 label(X,Y+22,f'{f:03d}    {title}',24)
 for k,root in enumerate(['../rig-v4/','']):
  source=Image.open(root+f'frames/{f:04d}.png')
  a=X+k*398
  label(a+338,Y+22,'V'+str(k+4),22,mint if k else '#bcb5d9')
  out.paste(source.crop((x-w//2,y-round(w*.475),x-w//2+w,y+round(w*.475))).resize((384,365),Image.Resampling.LANCZOS),(a,Y+52))
out.save('lilac-dragon-gestures-v5.jpg',quality=96,subsampling=0)
out.resize((998,1108),Image.Resampling.LANCZOS).save('sheet.jpg',quality=94)


