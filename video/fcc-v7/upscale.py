# 4x Real-ESRGAN upscale (ONNX, 64px tiles) of the caption-free top part of the source photo.
import cv2,numpy as np,onnxruntime as ort,sys
im=cv2.imread('build/src.png')[:1000]; H,W=im.shape[:2]
s=ort.InferenceSession(sys.argv[1],providers=['CPUExecutionProvider'])
T=64;O=8;step=T-2*O
x=cv2.cvtColor(im,cv2.COLOR_BGR2RGB).astype(np.float32)/255
pad=np.pad(x,((O,O+T),(O,O+T),(0,0)),mode='reflect')
out=np.zeros((H*4,W*4,3),np.float32)
for y in range(0,H,step):
    for xx in range(0,W,step):
        r=s.run(None,{'input.1':pad[y:y+T,xx:xx+T].transpose(2,0,1)[None]})[0][0].transpose(1,2,0)
        h=min(step,H-y); w=min(step,W-xx)
        out[y*4:(y+h)*4,xx*4:(xx+w)*4]=r[O*4:(O+h)*4,O*4:(O+w)*4]
cv2.imwrite('build/up4.png',cv2.cvtColor((np.clip(out,0,1)*255).round().astype(np.uint8),cv2.COLOR_RGB2BGR))
