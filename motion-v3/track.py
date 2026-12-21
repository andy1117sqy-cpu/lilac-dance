import numpy as np, cv2, onnxruntime as ort
cfg=ort.SessionOptions();cfg.intra_op_num_threads=5;cfg.inter_op_num_threads=1
session=ort.InferenceSession('end2end.onnx',sess_options=cfg,providers=['CPUExecutionProvider'])
inp=session.get_inputs()[0]
print(inp.name,inp.shape,[(i.name,i.shape) for i in session.get_outputs()],flush=True)
h,w=inp.shape[-2:];h=h if type(h)==int else 384;w=w if type(w)==int else 288
def estimate(im,cx,cy,sz):
 x0=cx-sz*.375;y0=cy-.5*sz
 rgb=cv2.warpAffine(im,np.array([[h/sz,0,-x0*h/sz],[0,h/sz,-y0*h/sz]]),(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[:,:,::-1]
 ar=((rgb-[123.675,116.28,103.53])/[58.395,57.12,57.375]).astype('f')
 xx,yy=session.run(None,{inp.name:ar.transpose(2,0,1)[None].copy()})[:2]
 return np.stack([xx[0].argmax(1)*sz/xx.shape[-1]*.75+x0,yy[0].argmax(1)*sz/yy.shape[-1]+y0,np.minimum(xx[0].max(1),yy[0].max(1))],axis=1)
a=np.load('drawing.npy',mmap_mode='r')
seq=np.loadtxt('drawing-cuts.txt',dtype=int)
p=[]
for f in seq:
 x=estimate(a[f-1],162,306 if f<455 else 380,492 if f<455 else 340)
 p.append(x)
 if f==1:print(x[:23],flush=True)
np.save('primary.npy',p)
print('primary done',flush=True)
cap=cv2.VideoCapture('../oDjHoE_O5P4.webm')
arr=[]
for j in range(495):
 idx=round(((j/30+1.63)/.75)*30)
 while cap.get(1)<idx and cap.grab():pass
 ok,im=cap.read()
 if not ok:break
 im=cv2.resize(cv2.flip(im,1),(324,576),interpolation=cv2.INTER_AREA)
 arr.append(estimate(im,162,316,480))
 if j%100==0:print(j,flush=True)
np.save('actor.npy',arr)
