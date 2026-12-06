# Dark cinematic -> trap drop. Grid anchored so the drop lands on the hand-cover (HIT).
import numpy as np, wave, sys
SR=48000; DUR=float(sys.argv[2]) if len(sys.argv)>2 else 30.0; N=int(SR*DUR); HIT=4.94
BPM=140; B=60/BPM; rng=np.random.default_rng(11)
out=np.zeros(N)
def midi(m): return 440*2**((m-69)/12)
def add(st,sig,g=1.0):
    i=int(st*SR); j=min(N,i+len(sig))
    if 0<=i<N and j>i: out[i:j]+=sig[:j-i]*g
def lp(x,c):
    y=np.empty_like(x); s=0.0
    for k in range(len(x)): s+=c*(x[k]-s); y[k]=s
    return y
t=np.arange(N)/SR
# drone (whole piece), slightly louder build before hit
dr=sum(np.sin(2*np.pi*midi(m)*t+ph) for m,ph in ((38,0),(45,1.3),(50,2.1)))
dr*=0.05*(0.6+0.4*np.clip(t/HIT,0,1)); dr[t>HIT]*=0.6
out+=dr
# pre-hit: heartbeat kicks + ticking 8ths
def kick(g,f0=50,f1=120,d=10):
    n=int(.35*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*np.cumsum(f0+f1*np.exp(-tt*28))/SR)*np.exp(-tt*d)*g
for k in range(-12,0):
    s=HIT+k*B*2
    if s>=0: add(s,kick(.35)); add(s+.18,kick(.22))
for k in range(-24,0):
    s=HIT+k*B
    if s>=0:
        n=int(.03*SR); tt=np.arange(n)/SR; add(s,np.sin(2*np.pi*3000*tt)*np.exp(-tt*200),.05)
# riser
L=1.4; n=int(L*SR); tt=np.arange(n)/SR; nz=rng.standard_normal(n)
c=np.linspace(.02,.5,n); y=np.empty(n); s=0.0
for k in range(n): s+=c[k]*(nz[k]-s); y[k]=s
add(HIT-L,y*(tt/L)**2,.35)
add(HIT-L,np.sin(2*np.pi*np.cumsum(200+1400*(tt/L)**2)/SR)*(tt/L)**3,.05)
# impact
n=int(1.8*SR); tt=np.arange(n)/SR
add(HIT,np.sin(2*np.pi*np.cumsum(32+90*np.exp(-tt*14))/SR)*np.exp(-tt*2.5),.8)
add(HIT,lp(rng.standard_normal(n),.15)*np.exp(-tt*9),.6)
# trap section after hit
bars=int((DUR-HIT)/(4*B))+1
prog=[45,41,43,40]  # A F G E (minor feel)
for b in range(bars):
    st=HIT+b*4*B; root=prog[b%4]
    # 808 on 1 and 2.75 and 3.5
    for off in (0,1.75,2.5):
        n=int(.9*SR); tt=np.arange(n)/SR; f=midi(root-12)
        s808=np.sin(2*np.pi*np.cumsum(f*(1+1.5*np.exp(-tt*35)))/SR)*np.exp(-tt*2.2)
        add(st+off*B,np.tanh(s808*2)*.5,.35)
    # snare/clap on 3
    n=int(.25*SR); tt=np.arange(n)/SR; add(st+2*B,lp(rng.standard_normal(n),.6)*np.exp(-tt*18)+np.sin(2*np.pi*190*tt)*np.exp(-tt*25)*.6,.22)
    # hats 8ths with triplet roll at end of every 2nd bar
    hs=[i*B/2 for i in range(8)] if b%2==0 else [i*B/2 for i in range(6)]+[3*B+i*B/3 for i in range(3)]
    for h in hs:
        n=int(.04*SR); tt=np.arange(n)/SR; add(st+h,np.diff(rng.standard_normal(n),prepend=0)*np.exp(-tt*90),.05)
    # dark pad chord
    n=int(4*B*SR); tt=np.arange(n)/SR; e=np.minimum(1,tt/.3)*np.minimum(1,(4*B-tt)/.3)
    pad=sum(np.sin(2*np.pi*midi(root+12+i)*tt) for i in (0,3,7))
    add(st,pad*e,.025)
    # bell motif
    for k,iv in enumerate((12,15,19,15)):
        n=int(.5*SR); tt=np.arange(n)/SR; f=midi(root+24+iv)
        add(st+k*B,(np.sin(2*np.pi*f*tt)+.3*np.sin(2*np.pi*2.01*f*tt))*np.exp(-tt*6),.03)
out[-int(.6*SR):]*=np.linspace(1,0,int(.6*SR))
out/=np.max(np.abs(out))*1.1
pcm=(np.clip(np.stack([out,out],1),-1,1)*32767).astype(np.int16)
with wave.open(sys.argv[1],'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('ok')
