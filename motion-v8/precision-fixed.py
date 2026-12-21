import numpy as np
from scipy.signal import find_peaks
d=np.loadtxt('internal-production/precision-feet.csv',skiprows=1,delimiter=',')
# Only include explicitly locked intervals. No pivot, step, rise or roll.
for side,idx,windows in [('L',2,[(1,17),(66,158),(162,257),(273,291),(299,331),(339,404),(417,438),(458,495)]),('R',5,[(1,53),(58,162),(168,213),(251,271),(275,282),(290,336),(341,380),(390,438),(458,495)])]:
 for a,b in windows:
  c=d[a-1:b,idx:idx+3]
  print(side,a,b,'horizontal range mm',round(np.linalg.norm(np.ptp(c[:,:2],axis=0))*1000,2),'sole height mm',round(c[:,2].max()*1e3,2))
print('return and landing',d[[242,243,244,437,438,443,448,449,450]][:,[0,4,7]])








