# Remove old text/stickers from story sources: mask -> inpaint -> soft blur inside mask
import cv2, numpy as np, sys
def run(src, dst, rects, textzones, thr=200):
    im=cv2.imread(src); h,w=im.shape[:2]; sx=w/1125; m=np.zeros((h,w),np.uint8)
    S=lambda r:[int(v*sx) for v in r]
    for r in rects: x0,y0,x1,y1=S(r); cv2.rectangle(m,(x0,y0),(x1,y1),255,-1)
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
    for r in textzones:
        x0,y0,x1,y1=S(r); z=np.zeros_like(m); z[y0:y1,x0:x1]=255
        t=((hsv[...,2]>thr)&(hsv[...,1]<60)).astype(np.uint8)*255
        m|=cv2.dilate(t&z,np.ones((9,9),np.uint8))
    m=cv2.dilate(m,np.ones((7,7),np.uint8))
    sm=cv2.resize(im,(w//4,h//4),interpolation=cv2.INTER_AREA); mm=cv2.resize(m,(w//4,h//4))
    f=cv2.inpaint(sm,(mm>0).astype(np.uint8)*255,15,cv2.INPAINT_TELEA)
    f=cv2.GaussianBlur(f,(0,0),6); f=cv2.resize(f,(w,h),interpolation=cv2.INTER_CUBIC)
    # add a bit of grain so the filled area matches the photo
    f=np.clip(f.astype(np.float32)+np.random.default_rng(0).normal(0,2.2,f.shape),0,255)
    a=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),10)[...,None]; a=np.clip(a*1.6,0,1)
    cv2.imwrite(dst,(im*(1-a)+f*a).astype(np.uint8))
# coordinates in 1125-wide display units
run('s1_src.jpg','s1_clean.png',[],[(130,225,1040,740)],190)
