# Remove the burned-in caption from the source photo (OpenCV inpaint), then 4x Real-ESRGAN upscale (ONNX, 64px tiles).
import cv2,numpy as np,onnxruntime as ort,sys
im=cv2.imread('build/src.png'); H,W=im.shape[:2]
g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
roi=np.zeros_like(g,bool); roi[880:1190,100:660]=True
white=(g>185)&(hsv[...,1]<60)
blue=(hsv[...,0]>95)&(hsv[...,0]<130)&(hsv[...,1]>90)
box=np.zeros_like(g,bool); box[893:980,135:585]=True   # title pill (white box + blue text)
m=((roi&(white|blue))|box).astype(np.uint8)*255
m=cv2.dilate(m,np.ones((7,7),np.uint8),iterations=2)
cv2.imwrite('build/mask.png',m)
clean=cv2.inpaint(im,m,9,cv2.INPAINT_TELEA)
cv2.imwrite('build/clean.png',clean)
# Real-ESRGAN x4
s=ort.InferenceSession(sys.argv[1],providers=['CPUExecutionProvider'])
T=64;O=8;step=T-2*O
x=cv2.cvtColor(clean,cv2.COLOR_BGR2RGB).astype(np.float32)/255
pad=np.pad(x,((O,O+T),(O,O+T),(0,0)),mode='reflect')
out=np.zeros((H*4,W*4,3),np.float32)
for y in range(0,H,step):
    for xx in range(0,W,step):
        t=pad[y:y+T,xx:xx+T].transpose(2,0,1)[None]
        r=s.run(None,{'input.1':t})[0][0].transpose(1,2,0)
        h=min(step,H-y); w=min(step,W-xx)
        out[y*4:(y+h)*4,xx*4:(xx+w)*4]=r[O*4:(O+h)*4,O*4:(O+w)*4]
out=np.clip(out,0,1)
cv2.imwrite('build/up4.png',cv2.cvtColor((out*255).round().astype(np.uint8),cv2.COLOR_RGB2BGR))
print('ok',out.shape)
