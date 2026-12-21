import subprocess as sp,numpy as np
raw=sp.check_output(['ffmpeg','-loglevel','error','-i','o2rrJ7FDi-g.webm','-vf','fps=30,scale=540:960,crop=540:200:0:760,format=gray','-f','rawvideo','-'])
a=np.frombuffer(raw,'uint8').reshape(-1,200,540)
def marks(im):
 rows=np.flatnonzero((im<100).sum(axis=1)>5)
 return 760+rows[-1] if len(rows) else -1
v=np.array([marks(im) for im in a])
base=int(np.median(v[:30]))
print('floor proxy',base,'frames',len(a),'missing',np.count_nonzero(v<0))
for start,end in [(56,62),(161,166),(388,400),(436,457)]:
 print(start,end,'distance above floor, pixels',list(map(int,base-v[start-1:end])))
np.savetxt('internal-production/reference-sole.csv',np.c_[np.arange(1,len(v)+1),v,base-v],fmt='%d',delimiter=',',header='frame,lowest_dark_row_960px,clearance_px',comments='')

