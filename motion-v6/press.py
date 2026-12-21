exec(open("foldtest.py").read().split("for i in range")[0])
th=np.arange(240)*np.pi/120;u=np.arange(26)[:,None]/25
field=np.exp(29*(np.cos(th+.087)-1))*np.clip((u-.28)/.41,0,1)
for i in [454,456,460,470,490]:
 b=T.FromPolygons(a[i].tolist(),bp)
 def measure(p):
  k=T.FromPolygons(p.reshape(-1,3).tolist(),face)
  pairs=k.overlap(b)
  return len(pairs),sum(abs(cent[j][0])>.2 for _,j in pairs)
 print(i+1,[(v,measure(q[i]+field[:,:,None]*np.array(v)))for v in [(0,0,-.024),(0,0,-.045),(0,0,-.06),(0,.016,-.028),(0,.02,-.046),(0,.035,-.025)]])
