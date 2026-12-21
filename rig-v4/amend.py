p=open("bind.py").read()
p=p[:p.index("def field")]+"series=dict(np.load('smoothed.npz'))\n"+p[p.index('# Collect'):]
p=p.replace("def pweights(side):",'''# Use a wider transition across elbow loops and carry roll distal to the bend.
def pweights(side):''').replace('ids=np.where((total>1e-6)&(z<.239))[0]','''upper=weight('ShoulderPart1')
 hinge=(abs(z)<.067)&((upper+total)>.25)
 mix=smooth((z+.068)/.136)
 mix=.80*(.50*ramp((z+.051)/.102)+.5*mix)+.20*total/np.maximum(1e-9,upper+total)
 top=upper.copy()
 top[hinge]=((upper+total)*(1-mix))[hinge]
 total[hinge]=((upper+total)*mix)[hinge]
 ids=np.where(((total>1e-6)|hinge)&(z<.239))[0]''').replace('total*bend],','total*bend,top],').replace("labels+['Wrist']","labels+['Wrist','ShoulderPart1']").replace('.020)/.15','.039)/.131').replace('bend*.80+.20','bend*.96+.04')
open("bind2.py","w").write(p)
