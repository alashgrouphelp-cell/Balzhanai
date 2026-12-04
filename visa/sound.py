# Music + SFX generated in numpy, mixed under the voice with sidechain ducking.
import numpy as np, wave, json, sys
TL=json.load(open("timeline.json")); SR=48000; DUR=TL["dur"]; N=int(SR*DUR)
rng=np.random.default_rng(7)
def rd(p):
    w=wave.open(p); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768
    return x.reshape(-1,w.getnchannels()).mean(1)
voice=rd("voice.wav")[:N]; voice=np.pad(voice,(0,N-len(voice)))
mus=np.zeros(N); sfx=np.zeros(N)
def midi(m): return 440*2**((m-69)/12)
def add(buf,st,sig,g=1.0):
    i=int(st*SR); j=min(N,i+len(sig))
    if 0<=i<N and j>i: buf[i:j]+=sig[:j-i]*g
def env(n,a,dr): t=np.arange(n)/SR; return np.minimum(1,t/max(a,1e-4))*np.exp(-t*dr)
def lp(x,c):
    y=np.empty_like(x); s=0.0
    for k in range(len(x)): s+=c*(x[k]-s); y[k]=s
    return y
BPM=100; B=60/BPM; OFF=4.05%B      # beat grid anchored so the first big cut (4.05) lands on a beat
chords=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]   # Am F C G
t0=OFF-4*B
bar=0; st=t0
while st<DUR:
    ch=chords[bar%4]; L=4*B; n=int((L+0.5)*SR); tt=np.arange(n)/SR
    e=np.minimum(1,tt/0.4)*np.clip((L+0.5-tt)/0.5,0,1); sig=np.zeros(n)
    for m in ch:
        for d in (-.1,.1): f=midi(m+12+d); sig+=np.sin(2*np.pi*f*tt)+.2*np.sin(4*np.pi*f*tt)
    add(mus,st,sig*e,0.03)
    for k in range(8):   # 8th plucks
        s=st+k*B/2; m=ch[[0,1,2,1,2,0,1,2][k]]+24; n2=int(.3*SR); t2=np.arange(n2)/SR; f=midi(m)
        add(mus,s,(np.sin(2*np.pi*f*t2)+.35*np.sin(4*np.pi*f*t2))*env(n2,.002,13),0.045)
    for k in range(4):   # kick + bass
        s=st+k*B; n3=int(.3*SR); t3=np.arange(n3)/SR
        add(mus,s,np.sin(2*np.pi*np.cumsum(45+90*np.exp(-t3*30))/SR)*np.exp(-t3*10),0.38)
        add(mus,s+B/2,np.sin(2*np.pi*midi(ch[0]-24)*t3)*env(n3,.005,8),0.18)
        hn=int(.05*SR); hz=np.diff(rng.standard_normal(hn),prepend=0)*env(hn,.001,70); add(mus,s+B/2,hz,0.05)
    bar+=1; st+=4*B
def whoosh(s,L=.5,g=.2):
    n=int(L*SR); y=lp(rng.standard_normal(n),.12); tt=np.arange(n)/SR; add(sfx,s-L*.7,y*np.sin(np.pi*tt/L)**2,g)
def hit(s,g=.35):
    n=int(.6*SR); tt=np.arange(n)/SR
    add(sfx,s,np.sin(2*np.pi*np.cumsum(40+80*np.exp(-tt*20))/SR)*np.exp(-tt*7)*g+lp(rng.standard_normal(n),.1)*np.exp(-tt*25)*g)
def pop(s,f=700,g=.1):
    n=int(.12*SR); tt=np.arange(n)/SR; add(sfx,s,np.sin(2*np.pi*np.cumsum(f*(1+.6*np.exp(-tt*40)))/SR)*np.exp(-tt*25),g)
hit(0.0,.3)
for b in TL["broll"]: whoosh(b[1]); hit(b[1],.22)
for c in TL["cuts"]:
    if not any(abs(c-b[1])<.05 for b in TL["broll"]): whoosh(c,.4,.14)
for w in TL["words"]:
    if w["s"]<4.05 and w["s"]>1.6: pop(w["s"],600,.05)
hit(20.0,.3); pop(20.05,880,.12)
n=int(1.4*SR); tt=np.arange(n)/SR; add(sfx,TL["aEnd"]+.05,sum(a*np.sin(2*np.pi*midi(m)*tt) for m,a in((84,1),(91,.4)))*np.exp(-tt*3),.12)
# sidechain: duck music under voice (~ -11 dB when speaking)
ve=lp(np.abs(voice),0.0015); ve=ve/ (ve.max()+1e-9)
duck=1-0.72*np.clip(ve*4,0,1); duck=lp(duck,0.0008)
mix=voice*1.0+mus*duck*0.85+sfx*0.8
mix[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))
mix=mix/np.max(np.abs(mix))*0.89
st=np.stack([mix,mix],1); pcm=(np.clip(st,-1,1)*32767).astype(np.int16)
with wave.open(sys.argv[1],'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print("ok beat",round(B,3),"off",round(OFF,3))
