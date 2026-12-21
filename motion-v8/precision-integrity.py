import cv2 as cv,numpy as np
cap=cv.VideoCapture('lilac-dragon-shorts-v8-precision.mp4')
prev=None;errors=[];motion=[]
for i in range(1,496):
 ok,img=cap.read();assert ok and img.shape==(1728,1080,3)
 src=cv.imread(f'precision/{i:04}.png')
 errors.append(sum(cv.mean(cv.absdiff(src,img))[:3])/3)
 if prev is not None:motion.append(sum(cv.mean(cv.absdiff(img,prev))[:3])/3)
 prev=img
assert not cap.read()[0]
print('Frame absolute RGB differences, min median max',np.percentile(errors,[0,50,100]),'largest',np.argmax(errors)+1)
print('Motion, min median max',np.percentile(motion,[0,50,100]),'largest',np.argmax(motion)+2,'identical pairs',np.where(np.array(motion)==0)[0]+2)
assert max(errors)<5











