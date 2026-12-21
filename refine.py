p=open("release.py").read().replace("a+=sg*14*", "a+=sg*(14+23*bell(8.37,.112)+23*hold(9.67,9.76,10.03,10.12))*").replace("s.eevee.taa_render_samples=6","s.eevee.taa_render_samples=12").replace("r.filepath='//frames/'","r.filepath='//final-frames/'\nr.resolution_x=1080;r.resolution_y=1728;s.eevee.taa_render_samples=12")
open("production.py","w").write(p)
p=open('audit.py').read().replace(" a=set(i for i,j in b.overlap(h))",""" a=set(i for i,j in b.overlap(h))
 a1=set(i for i,j in b.overlap(BVHTree.FromObject(s.objects['blouse'],dg))) & arms
 if a1:records['blouse'].append((f,len(a1)))
 a2=set(i for i,j in b.overlap(b) if i in arms and j in arms and body.data.polygons[i].center.x*body.data.polygons[j].center.x<0)
 if a2:records['arm-arm'].append((f,len(a2)))""")
open('deepcheck.py','w').write(p)
