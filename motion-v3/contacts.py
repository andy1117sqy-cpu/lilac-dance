import numpy as np
from scipy.signal import find_peaks
d=np.loadtxt('internal-production/baseline-feet.csv',skiprows=1,delimiter=',')
# Only include explicitly locked intervals. No pivot, step, rise or roll.
for side,idx,windows in [('L',2,[(1,58),(65,158),(162,257),(273,291),(299,331),(339,404),(411,438),(458,495)]),('R',5,[(1,53),(58,162),(168,213),(251,271),(275,282),(290,336),(341,380),(390,438),(458,495)])]:
 for a,b in windows:
  c=d[a-1:b,idx:idx+3]
  print(side,a,b,'horizontal range mm',round(np.linalg.norm(np.ptp(c[:,:2],axis=0))*1000,2),'sole height mm',round(c[:,2].max()*1e3,2))
print('return and landing',d[[242,243,244,437,438,443,448,449,450]][:,[0,4,7]])
F=np.loadtxt("drawing-cuts.txt",dtype=int)
P=np.load("primary.npy")
for a,b in [(1,158),(1,432),(65,158)]:
 for desc,H in [('estimated reference',-np.interp(d[:,0],F,P[:,11:13,1].mean(1))*.0043),('v3',d[:,-1])]:
  r=H[a-1:b]
  p=find_peaks(r,distance=9,prominence=.009)[0]
  print(a,b,desc,'peaks, per second, span cm',len(p),round(30*len(p)/len(r),2),round(np.ptp(r)*100,1))

