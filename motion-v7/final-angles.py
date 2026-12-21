import cv2 as c,numpy as n
def tile(v,k,f):
 a=c.imread(f'checks/{v}{k}-{f:03d}.png')
 return c.resize(a,(180,288),interpolation=c.INTER_AREA)
for label,fs in [('flags',[230,456,459,470,495]),('other',[224,229,231,455,457])]:
 sheet=n.vstack([n.hstack([tile(v,k,f) for k in ['straight','oblique','rear'] for v in ['old','new','best']])for f in fs])
 sheet=c.resize(sheet,(972,864),interpolation=c.INTER_AREA);c.imwrite('final-angles-'+label+'.jpg',sheet,[c.IMWRITE_JPEG_QUALITY,94])

