import cv2,numpy as np
sift=cv2.SIFT_create(4000)
def rd(p): return cv2.imread(p)
CAP=np.zeros((1280,720),np.uint8); CAP[740:1000,150:600]=1
def plate(f):
    b=rd('p2/%04d.png'%f); a=rd('p1/%04d.png'%(f-2))
    gb=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY); ga=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)
    kb,db=sift.detectAndCompute(gb,(1-CAP)*255); ka,da=sift.detectAndCompute(ga,None)
    m=cv2.BFMatcher().knnMatch(db,da,k=2); g=[x for x,y in m if x.distance<0.7*y.distance]
    pb=np.float32([kb[x.queryIdx].pt for x in g]); pa=np.float32([ka[x.trainIdx].pt for x in g])
    M,_=cv2.estimateAffinePartial2D(pa,pb,ransacReprojThreshold=1.5)
    w=cv2.warpAffine(a,M,(720,1280),borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    B=b.astype(np.float32)
    # text-ish mask: bright or blue or within caption block -> exclude from color fit
    excl=np.zeros((1280,720),np.uint8); excl[760:990,150:600]=1
    wgt=(1-excl).astype(np.float32)
    r=(B-w)*wgt[...,None]
    num=cv2.GaussianBlur(r,(0,0),25); den=cv2.GaussianBlur(wgt,(0,0),25)[...,None]+1e-4
    corr=num/den
    return B,w+corr
DM=np.zeros((1280,720),np.uint8); DM[788:901,398:540]=1
DMf=cv2.GaussianBlur(DM.astype(np.float32),(0,0),2)[...,None]
B521,P521=plate(521); D4=(B521-P521)*DMf
DMn=np.zeros((1280,720),np.uint8); DMn[786:902,185:545]=1
D4n=(B521-P521)*cv2.GaussianBlur(DMn.astype(np.float32),(0,0),2)[...,None]
B540,P540=plate(540); D5=(B540-P540)*DMf
cv2.imwrite('dbg_plate540.png',np.clip(P540,0,255).astype(np.uint8))
def G(D,s): return cv2.GaussianBlur(D,(0,0),s) if s else D
import sys
for f in range(552,557):
    B,P=plate(f); Dfull=(B-P)
    if f<=551:
        o=B+(D4-D5)  # approx; refine with actual D_f
        o=B-(Dfull*DMf)+D4
    else:
        Cm=np.zeros((1280,720),np.float32); Cm[780:905,180:540]=1
        Dref=(B540-P540)*Cm[...,None]
        best=None
        for s in [0,1,2,3,4,5,6,8,10]:
          Gs=G(Dref,s)
          for dy in range(-30,3,2):
            T=np.float32([[1,0,0],[0,1,dy]]); W=cv2.warpAffine(Gs,T,(720,1280))
            sel=Cm>0
            a=(Dfull[sel]*W[sel]).sum()/((W[sel]**2).sum()+1e-6)
            e=((Dfull[sel]-a*W[sel])**2).sum()
            if best is None or e<best[0]: best=(e,s,dy,a)
        e,s,dy,a=best; a=float(np.clip(a,0,1.1))
        T=np.float32([[1,0,0],[0,1,dy]])
        k=int(2*s+5)|1
        Mk=cv2.warpAffine(cv2.dilate(DMn,np.ones((k,k),np.uint8)).astype(np.float32),T,(720,1280))
        Mk=cv2.GaussianBlur(Mk,(0,0),1.5)[...,None]
        # don't touch blue box area
        blue=((B[...,0]-B[...,2])>40).astype(np.float32); blue=cv2.dilate(blue,np.ones((5,5),np.uint8))[...,None]
        Mk=Mk*(1-blue)
        o=B*(1-Mk)+P*Mk+a*cv2.warpAffine(G(D4n,s),T,(720,1280))
        print(f,s,dy,round(a,2))
    cv2.imwrite('p2fix/%04d.png'%f,np.clip(o,0,255).astype(np.uint8))
