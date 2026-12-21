exec(open('../motion-v5/check.py').read().split('hits=[]')[0])
hits=[]
for i,pts in enumerate(q):
 if not (210<=i<=246 or i>=448):continue
 b=T.FromPolygons(a[i].tolist(),bp)
 n=np.cross(np.gradient(pts,axis=0),np.roll(pts,-1,1)-np.roll(pts,1,1))
 n/=np.maximum(np.linalg.norm(n,axis=2,keepdims=True),1e-9)
 for offset in [-.005,.002]:
  k=T.FromPolygons((pts+offset*n).reshape(-1,3).tolist(),face)
  pairs=k.overlap(b)
  for p,l in pairs:
   hits.append([i+1,p//240,p%240,l,*cent[l],offset])
r=np.array(hits);np.save('hits.npy',r)
print('total',len(r))
if len(r):
 for j in np.unique(r[:,0]):
  h=r[r[:,0]==j]
  print(int(j),len(h),'u',int(h[:,1].min()),int(h[:,1].max()),'angle',np.unique(h[:,2].astype(int)//10).tolist(),'rest',h[:,4:7].mean(0).round(2).tolist())


