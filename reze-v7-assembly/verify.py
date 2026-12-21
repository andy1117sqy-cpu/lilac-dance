import sys,json,subprocess as sp,numpy as np,cv2 as cv
from pathlib import Path
root=Path(sys.argv[1])
file=sys.argv[2]
def probe(*args):return json.loads(sp.check_output(['ffprobe','-v','error',*args,'-of','json',file]))
v,a=probe('-show_streams')['streams']
print(v['width'],v['height'],v['r_frame_rate'],v['nb_frames'],v['duration'],a['codec_name'],a['channels'],a['duration'])
assert (v['width'],v['height'],v['r_frame_rate'],v['nb_frames'])==(1080,1920,'30/1','495')
assert a['channels']==2 and all(float(x['duration'])==16.5 and float(x['start_time'])==0 for x in (v,a))
t=probe('-select_streams','v','-show_entries','frame=pts_time')['frames']
assert len(t)==495 and max(abs(float(x['pts_time'])-i/30) for i,x in enumerate(t))<1e-6
sp.run(['ffmpeg','-v','error','-xerror','-i',file,'-f','null','-'],check=True)
def sound(name):return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(name),'-vn','-ar','12000','-ac','1','-f','f32le','-']),dtype='<f4')
src=sound(root/'reze_music.wav');dst=sound(file)[:len(src)]
for x,y in zip(np.array_split(src,3),np.array_split(dst,3)):
 lag=int(np.argmax(np.fft.irfft(np.fft.rfft(x)*np.fft.rfft(y).conj(),n=len(x))))
 corr=np.corrcoef(x,y)[0,1]
 print('lag samples, correlation',lag,round(corr,6))
 assert lag==0 and corr>.98
assert v['color_space']=='bt709'
cap=sp.Popen(['ffmpeg','-v','error','-xerror','-i',file,'-an','-vf','scale=in_color_matrix=bt709:in_range=tv:out_range=pc:flags=accurate_rnd+full_chroma_int','-pix_fmt','bgr24','-f','rawvideo','-'],stdout=sp.PIPE)
errs=[];stills=[];prev=None;repeats=[]
for i in range(495):
 x=np.frombuffer(cap.stdout.read(1920*1080*3),np.uint8).reshape(1920,1080,3)
 y=cv.imread(str(root/'frames9_v7cos'/f'f{i:04}.png'))
 assert x.shape==y.shape==(1920,1080,3)
 errs.append(np.mean(cv.mean(cv.absdiff(x,y))[:3]))
 if prev is not None and np.array_equal(x,prev):repeats.append(i)
 prev=x
 if i in [0,85,171,223,311,415,444,494]:stills.append(cv.resize(x,(198,352),interpolation=cv.INTER_AREA))
assert not cap.stdout.read(1) and cap.wait()==0
print('verified frames',len(errs),'mean and max frame channel error',np.mean(errs),max(errs),'adjacent repeats',repeats)
assert max(errs)<4
cv.imwrite('preview.jpg',np.vstack([np.hstack(stills[:4]),np.hstack(stills[4:])]),[1,96])
