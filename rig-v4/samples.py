from pathlib import Path
import zipfile,io,numpy as np,collections,struct,sys
sys.stdout.reconfigure(encoding="utf-8")
assets=Path.home()/'Desktop/Codex Output/Asset/models/Characters'
src=Path('../../character-study/inspect-pmx.py').read_text('utf-8')
src=src[src.index('from collections'):src.index(' morphs=[]')].replace("f=p.open('rb')","f=io.BytesIO(p)").replace("bn=[];ik=0","bn=[];ik=0;parent=[];share=[]").replace("skip(12+b+4)","skip(12);parent.append(idx(b));skip(4)").replace("if flags&768:skip(b+4)","if flags&768:share.append((j,idx(b),round(get('f')[0],3)))")
exec(src+' return bn,parent,share,ws,mode,ik,mats\n')
for pattern in ['29DY*.zip','Iz7*.zip']:
 with zipfile.ZipFile(next(assets.glob(pattern))) as z:
  path=max((q for q in z.infolist() if q.filename.endswith('.pmx')),key=lambda q:q.file_size)
  bn,parent,share,ws,mode,ik,mats=inspect(z.read(path))
  print(pattern,len(bn),len(ws),mode,ik)
  print('rotations',[(bn[j],bn[k],r) for j,k,r in share][:20])
  for i,n in enumerate(bn):
   if n.startswith('左') and any(c in n for c in ('肩','腕','ひじ','手首','捩','ひざ','足首','足D')):
    x=[w for w in ws if any(j==i for j,a in w)]
    print(n,bn[parent[i]],len(x),sum(len(w)>1 for w in x),collections.Counter(bn[j] for w in x for j,a in w if j!=i).most_common(3))
  print('other',bn[:34])
