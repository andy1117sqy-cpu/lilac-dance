from pathlib import Path
import json,subprocess as sp
def ff(*args):
 return sp.check_output(args)
a='../motion-v6/lilac-dragon-motion-v6.mp4';b='lilac-dragon-motion-v7.mp4';c='lilac-dragon-motion-comparison-v7.mp4'
def info(n):
 return json.loads(ff('ffprobe','-v','error','-show_entries','stream=codec_name,width,height,duration,start_time,nb_frames,r_frame_rate','-of','json',n))['streams']
def audio(n):
 return ff('ffmpeg','-loglevel','error','-i',n,'-map','0:a:0','-c:a','copy','-f','adts','-')
for name in [b,c,'lilac-dragon-shorts-v7-tailored.mp4']:
 data=info(name);print(name,data)
 assert int(data[0]['nb_frames'])==495 and data[0]['r_frame_rate']=='30/1' and float(data[0]['duration'])==16.5
 ts=json.loads(ff('ffprobe','-v','error','-select_streams','v:0','-show_entries','frame=pts_time','-of','json',name))['frames']
 assert len(ts)==495 and max(abs(float(f['pts_time'])-i/30) for i,f in enumerate(ts))<.00001
 ff('ffmpeg','-v','error','-xerror','-i',name,'-f','null','-')
 print('Full decode and timing OK')
assert info(a)==info(b)
assert audio(a)==audio(b)==audio(c)==audio('lilac-dragon-shorts-v7-tailored.mp4')
print('Identical encoded audio, bytes',len(audio(a)))





