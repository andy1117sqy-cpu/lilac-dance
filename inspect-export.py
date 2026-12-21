import subprocess as sp, numpy as np, json
path='review/lilac-dragon-dance.mp4'
def probe(*options):
 return json.loads(sp.check_output(['ffprobe','-v','error','-of','json',*options,path]))
streams=probe('-show_entries','stream=codec_name,width,height,r_frame_rate,nb_frames,start_time,duration')['streams']
print(streams)
frames=probe('-select_streams','v','-show_entries','frame=pts_time')['frames']
print('frame count',len(frames),'max PTS error',max(abs(i/30-float(v['pts_time'])) for i,v in enumerate(frames)))
p=sp.Popen(['ffmpeg','-v','error','-xerror','-i',path,'-an','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
last=None;delta=[];edges=[];n=0
while True:
 data=p.stdout.read(1080*1728*3)
 if not data:break
 im=np.frombuffer(data,np.uint8).reshape(1728,1080,3);n+=1
 edges.append(max(int(np.count_nonzero((part[:,:,0]>170)&(part[:,:,1]<191)&(part[:,:,2]<184))) for part in [im[:9],im[-9:],im[:,:9],im[:,-9:]]))
 small=im[::5,::5].astype(np.int16)
 if last is not None:delta.append((round(float(np.abs(small-last).mean()),3),n))
 last=small
print('decoded',n,'exit',p.wait(),'max warm boundary pixel count',max(edges))
print('highest mean change',sorted(delta,reverse=True)[:12],'lowest',sorted(delta)[:3])
