import subprocess, numpy as np
def sound(path):
 data=subprocess.check_output(['ffmpeg','-v','error','-i',path,'-vn','-ar','12000','-ac','1','-f','f32le','-'])
 return np.frombuffer(data,dtype='<f4').astype(float)[:198000]
a=sound('../o2rrJ7FDi-g.webm');b=sound('lilac-dragon-shorts-v8-precision.mp4')
for k in range(3):
 sl=slice(k*66000,(k+1)*66000)
 x=a[sl];y=b[sl]
 cc=np.fft.irfft(np.fft.rfft(x)*np.fft.rfft(y).conj())
 print('section',k+1,'lag in samples',np.argmax(cc),'correlation',round(np.corrcoef(x,y)[0,1],6))











