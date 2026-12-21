exec(open('../motion-v5/check.py').read().split('hits=[]')[0])
sets=[set(p) for p in face]
for i in range(450,495):
 P=q[i];k=T.FromPolygons(P.reshape(-1,3).tolist(),face)
 b=T.FromPolygons(a[i].tolist(),bp)
 x=k.overlap(b);z=[(i,j) for i,j in k.overlap(k) if i<j and not sets[i].intersection(sets[j])]
 if x or z:print(i+1,len(x),x[:1],len(z),z[:4])
