from pathlib import Path
import cv2 as cv,numpy as np
q=np.load('focus.npy')
def crop(n,side=0,part=0,folder='preview',size=316):
 x,y=np.clip(q[n-1,side,part].round().astype(int)-size//2,0,[1080-size,1728-size])
 return np.hstack([cv.imread(f'{p}/{n:04}.png')[y:y+size,x:x+size] for p in ['../motion-v3/frames',folder]])
if __name__=='__main__':
 rows=[]
 for n,s,p in [(13,0,0),(50,0,1),(68,0,0),(88,1,0),(133,0,0),(175,0,0),(286,0,0),(311,0,0),(332,0,0),(363,0,0),(437,1,0),(470,1,0)]:
  im=crop(n,s,p)
  cv.putText(im,str(n),(7,22),0,.6,(100,235,253),2);rows.append(cv.resize(im,(396,198)))
 cv.imwrite('look.jpg',np.vstack([np.hstack(rows[i:i+3]) for i in range(0,len(rows),3)]),[cv.IMWRITE_JPEG_QUALITY,95])
