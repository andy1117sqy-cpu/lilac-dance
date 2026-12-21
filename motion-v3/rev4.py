p=open('action3.py').read().replace("+3*kneel","+16*kneel").replace(".087*kneel",".095*kneel").replace(".50*kneel",".56*kneel").replace(".324*kneel",".242*kneel").replace("jy+=.02*kneel","jy+=.42*kneel").replace("sg*.062*cross","sg*.037*cross*switch(365,370)").replace("z+=cross*","z+=cross*switch(365,370)*")
p=p.replace("  ed+=.10*","  ed+=.10*")
open('action4.py','w').write(p)
