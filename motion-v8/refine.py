from pathlib import Path
s=Path('arc.py').read_text()
s=s.replace('(.236-.012*beat(235,8),-.266,-.209+.019*beat(227,6))','(.252-.006*beat(235,8),-.247,-.219+.009*beat(227,6))').replace('(-.353,.223,-.048-.023*beat(232,7)+.009*beat(240,4))','(-.334,.249,-.068-.012*beat(232,7)+.009*beat(240,4))')
s=s.replace('h=span(216,223,241,244)','h=span(218,224,241,243.2)').replace('8*beat(218,3.2)','6*beat(218,3.2)')
s=s.replace('-.015,-.035,-.074','.005,-.014,-.042').replace('(.013,-.035,-.013)','(.012,-.021,-.009)')
s=s.replace('(.021,-.012,.008)','(.016,-.006,.006)').replace('(.012,0,.002)','(.008,0,.002)')
s=s.replace('-.128,-.6,.402','-.032,-.613,.522')
s=s.replace('weight=max(span(22','weight=max(span(355,359,368,375),span(22')
s=s.replace('s.frame_set(1);s.render', """# Fair the fast transition using quaternion neighborhoods, with wrist rotation independent from the elbow.
series=[]
for f in range(446,464):
 s.frame_set(f);series.append({b.name:b.matrix.to_quaternion()@R[b.name].inverted()for b in B})
last={}
for f in range(447,463):
 q=series[f-446]
 for sd in ('_R','_L'):
  prev=q['Scapula'+sd]
  for nm,sigma in [('Shoulder',1.05),('Elbow',1.0),('Wrist',.84)]:
   n=nm+sd
   samples=[(a[n],np.exp(-.5*((i-f)/sigma)**2)) for i,a in enumerate(series,446) if abs(i-f)<=3]
   ref=q[n];mean=Q(sum(np.array(z)*weight*(1 if z.dot(ref)>0 else -1)for z,weight in samples)).normalized()
   value=ref.slerp(mean,.88*span(448,452,455,458))
   put(n,value,prev);prev=value
s.frame_set(1);s.render""")
Path('flow.py').write_text(s)

