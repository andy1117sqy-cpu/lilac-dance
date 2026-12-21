import random
random.seed(89)
s=bpy.context.scene
s.frame_start=1;s.frame_end=495
r=s.render;r.fps=30;r.fps_base=1;r.resolution_x=900;r.resolution_y=1440;r.resolution_percentage=100
s.eevee.taa_render_samples=6
r.film_transparent=False;r.image_settings.file_format='PNG';r.image_settings.color_mode='RGB';r.image_settings.compression=10
cam=s.camera;cam.rotation_euler=(radians(84),0,0);cam.data.type='ORTHO';cam.data.ortho_scale=2.09
cam.location=(0,-6,1.51)
def mesh(n,vs,fs,cs):
 me=bpy.data.meshes.new(n);me.from_pydata(vs,[],fs);me.update()
 ob=bpy.data.objects.new(n,me);s.collection.objects.link(ob)
 col=me.color_attributes.new(name='Light',type='FLOAT_COLOR',domain='POINT')
 for v,c in zip(col.data,cs):v.color=(*c,1)
 mat=bpy.data.materials.new(n);mat.use_nodes=True;nt=mat.node_tree
 a=nt.nodes.new('ShaderNodeVertexColor');a.layer_name='Light'
 e=nt.nodes.new('ShaderNodeEmission');nt.links.new(a.outputs[0],e.inputs[0]);nt.links.new(e.outputs[0],nt.nodes.get('Material Output').inputs[0])
 me.materials.append(mat)
vs=[];fs=[];cs=[]
def strip(a,b,c,d):
 j=len(vs);vs.extend([a,b]);cs.extend([c,d])
 if j and loop:fs.append((j-2,j-1,j+1,j))
for loop,(z,c) in enumerate([(-1,(.02,.03,.12)),(0,(.28,.14,.46)),(.58,(.058,.052,.24)),(1.25,(.018,.023,.1)),(2.5,(.003,.004,.034))]):
 strip((-4,4,z),(4,4,z),c,c)
for radius,width,c,d in [(0,3,(.074,.072,.19),(.006,.012,.056)),(.62,.009,(.6,1,2),(.3,.6,1)),(.66,.003,(.4,.3,1),(.5,.4,1)),(1.26,.02,(.22,.35,.85),(.5,.2,.7)),(1.36,.007,(1,.6,1),(.9,.5,1)),(2.5,.025,(.3,.4,.9),(.3,.4,.9))]:
 for loop in range(193):
  t=tau*loop/192
  def pt(rad):return (rad*cos(t),rad*sin(t),-.002 if radius else -.004)
  strip(pt(radius),pt(radius+width),c,d)
def dot(x,y,z,size,col,star=False):
 j=len(vs);vs.append((x,y,z));cs.append(col)
 for i in range(12):
  t=tau*i/12;rad=size*(.24 if star and i%3 else 1)
  vs.append((x+rad*cos(t),y,z+rad*sin(t)));cs.append(col);fs.append((j,j+i+1,j+(i+1)%12+1))
for i in range(430):
 dot(random.uniform(-1,1),3.8,random.uniform(.02,1.95),random.uniform(.0009,.004) if i%14 else .013,random.choice([(.23,.32,.65),(.8,.65,1),(.3,.7,1)]),i%14==0)
for i in range(96):
 t=tau*i/96
 dot(.89*cos(t),2.4,.57+.21*sin(t),.008 if i%3 else .013,(1.4,.64,1.5) if i%3 else (.62,1.3,2))
for i in range(49):
 x=(i-24)*.033
 dot(x,2,.055+.014*cos(11*x),.005,(.52,.6,1.4))
mesh('Lyra • starlight',vs,fs,cs)
s.sequence_editor_create().strips.new_sound('IRIS OUT',os.path.abspath('music.wav'),1,1)
r.use_sequencer=False

vs=[];cs=[];fs=[]
for loop in range(97):
 t=tau*loop/96
 strip((0,0,-.001),(.43*cos(t),.28*sin(t),-.001),(.008,.005,.032),(.065,.064,.171))
mesh('Pool of light',vs,fs,cs)

