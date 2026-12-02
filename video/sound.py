import numpy as np, wave, sys
SR=48000; DUR=20.0; N=int(SR*DUR)
rng=np.random.default_rng(3)
mus=np.zeros(N); sfx=np.zeros(N)
t_all=np.arange(N)/SR
def midi(m): return 440*2**((m-69)/12)
def add(buf,start,sig,gain=1.0):
    i=int(start*SR); j=min(N,i+len(sig))
    if i<N and j>i: buf[i:j]+=sig[:j-i]*gain
def env(n,a,d_rate=None,rel=None):
    t=np.arange(n)/SR; e=np.minimum(1,t/max(a,1e-4))
    if d_rate: e*=np.exp(-t*d_rate)
    if rel: e*=np.clip((n/SR-t)/rel,0,1)
    return e
def onepole(x,c):
    y=np.empty_like(x); s=0.0
    for k in range(len(x)): s+=c*(x[k]-s); y[k]=s
    return y

BEAT=0.5
chords=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]  # Am F C G
# --- pad (whole piece)
for bar in range(10):
    st=bar*4*BEAT; ch=chords[bar%4] if bar<9 else chords[0]
    L=4*BEAT+0.6 if bar<9 else 20-st
    n=int(L*SR); tt=np.arange(n)/SR
    e=np.minimum(1,tt/0.5)*np.clip((L-tt)/0.6,0,1)
    sig=np.zeros(n)
    for m in ch:
        for det in (-0.12,0.12):
            f=midi(m+12+det)
            sig+=np.sin(2*np.pi*f*tt)+0.25*np.sin(2*np.pi*2*f*tt)
    add(mus,st,sig*e,0.035)
    # bass
    root=ch[0]-12
    for b in range(8):
        bs=st+b*BEAT/2
        if bs<3.0 and b%2: continue
        if bs>=20-0.25: break
        n2=int(0.24*SR); tt2=np.arange(n2)/SR
        s2=np.sin(2*np.pi*midi(root)*tt2)+0.3*np.sin(2*np.pi*midi(root)*2*tt2)
        add(mus,bs,s2*env(n2,0.005,9),0.16 if bs>=3 else 0.09)
# --- arp plucks (8ths) from 3.0
for k in range(int((19.0-3.0)/0.25)):
    s=3.0+k*0.25; bar=int(s/2); ch=chords[bar%4]
    m=ch[[0,1,2,1,2,0,1,2][k%8]]+24
    n=int(0.3*SR); tt=np.arange(n)/SR; f=midi(m)
    sig=(np.sin(2*np.pi*f*tt)+0.4*np.sin(2*np.pi*2*f*tt)+0.15*np.sin(2*np.pi*3*f*tt))*env(n,0.002,14)
    add(mus,s,sig,0.05)
# --- kick on beats 3.0..17.0, hats offbeats 6.5..17
def kick(g=0.5):
    n=int(0.28*SR); tt=np.arange(n)/SR
    f=45+90*np.exp(-tt*30); ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*np.exp(-tt*11)*g
for b in np.arange(3.0,17.0,BEAT): add(mus,b,kick(0.42))
hat_n=int(0.05*SR)
for b in np.arange(6.75,17.0,BEAT):
    nz=rng.standard_normal(hat_n); nz=np.diff(nz,prepend=0)
    add(mus,b,nz*env(hat_n,0.001,80),0.05)

# ---------- SFX ----------
def whoosh(start,L=0.6,g=0.25,up=True):
    n=int(L*SR); nz=rng.standard_normal(n); tt=np.arange(n)/SR
    c=np.linspace(0.02,0.35,n) if up else np.linspace(0.35,0.02,n)
    y=np.empty(n); s=0.0
    for k in range(n): s+=c[k]*(nz[k]-s); y[k]=s
    e=np.sin(np.pi*tt/L)**2
    add(sfx,start,y*e,g)
def tick(start,g=0.12,f=3200):
    n=int(0.03*SR); tt=np.arange(n)/SR
    add(sfx,start,np.sin(2*np.pi*f*tt)*np.exp(-tt*180)+0.3*rng.standard_normal(n)*np.exp(-tt*300),g)
def pop(start,f,g=0.18):
    n=int(0.16*SR); tt=np.arange(n)/SR
    ff=f*(1+0.6*np.exp(-tt*40)); ph=2*np.pi*np.cumsum(ff)/SR
    add(sfx,start,np.sin(ph)*np.exp(-tt*22),g)
def impact(start,g=0.6):
    n=int(0.9*SR); tt=np.arange(n)/SR
    f=38+70*np.exp(-tt*18); ph=2*np.pi*np.cumsum(f)/SR
    body=np.sin(ph)*np.exp(-tt*5)
    nz=onepole(rng.standard_normal(n),0.08)*np.exp(-tt*14)
    add(sfx,start,body*g+nz*g*1.2)
def ding(start,g=0.2):
    n=int(1.6*SR); tt=np.arange(n)/SR; s=np.zeros(n)
    for m,a in ((81,1),(88,0.5),(93,0.25)): s+=a*np.sin(2*np.pi*midi(m)*tt)
    add(sfx,start,s*np.exp(-tt*3)*np.minimum(1,tt/0.003),g)

# hook: riser into the frame drop, impact on landing (~0.95s)
whoosh(0.3,0.65,0.22,True); impact(0.93,0.55)
# '?' appears
pop(1.05,330,0.10)
# transitions (whoosh centred on each boundary)
for b in (3.0,6.5,10.0,13.5,17.0): whoosh(b-0.35,0.6,0.22, b!=17.0)
# S1 script typing: 6 line reveals
for i in range(6):
    st=3.25+i*0.34
    for j in range(4): tick(st+j*0.07,0.07,2600+300*j)
# S2 scan sweep + tag pops
n=int(1.6*SR); tt=np.arange(n)/SR; f=500+900*tt/1.6
add(sfx,7.15,np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*tt/1.6)**2,0.04)
def ioC(p): return 4*p**3 if p<.5 else 1-(-2*p+2)**3/2
def scanX(t): p=min(1,max(0,(t-7.15)/1.6)); return 110+860*ioC(p)
for i in range(6):
    cx=132+(i%3)*280+128; lo,hi=7.15,8.75
    for _ in range(30):
        m=(lo+hi)/2
        if scanX(m)<cx: lo=m
        else: hi=m
    pop(lo,520+80*i,0.13)
pop(8.9,700,0.10)
# S3: cut, snap, chips, code typing
tick(10.6,0.25,1800); tick(10.63,0.18,1400)
impact(11.3,0.12); tick(11.32,0.2,2200)
for s in (10.75,11.35,11.95): pop(s,880,0.08)
for k in range(14): tick(12.1+k*0.057,0.05,3000+(k%3)*400)
# S4 bars grow (rising pitches) + line draw
for i in range(6): pop(13.95+i*0.09,300*2**(i/5),0.14)
n=int(1.0*SR); tt=np.arange(n)/SR
add(sfx,14.8,np.sin(2*np.pi*np.cumsum(600+600*tt)/SR)*np.sin(np.pi*tt)**2,0.03)
# final: word slams on beats, play button, ding
for s in (17.45,17.95,18.45): impact(s,0.28); tick(s,0.15,1500)
pop(17.4,440,0.1)
ding(18.9,0.16)

mix=mus*0.9+sfx
mix[-int(0.4*SR):]*=np.linspace(1,0,int(0.4*SR))**1.5
mix[:int(0.01*SR)]*=np.linspace(0,1,int(0.01*SR))
mix/=np.max(np.abs(mix))*1.12
st=np.stack([mix,mix],1)
# subtle stereo width on pad: tiny delay right
st[:,1]=np.roll(mix,int(0.012*SR))*0.25+mix*0.75
pcm=(np.clip(st,-1,1)*32767).astype(np.int16)
with wave.open(sys.argv[1],'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('ok')
