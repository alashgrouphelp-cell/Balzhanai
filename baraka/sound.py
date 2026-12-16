# Mix: original voice + soft dombra-like pluck bed + SFX synced to the overlay. Output 48 kHz stereo WAV.
import numpy as np, subprocess, wave, sys
SR=48000; DUR=32.75; N=int(SR*DUR); rng=np.random.default_rng(7)
out=sys.argv[1]; src=sys.argv[2]
v=subprocess.run(['ffmpeg','-v','error','-i',src,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
voice=np.zeros(N); vv=np.frombuffer(v,dtype=np.float32).astype(float); voice[:len(vv)]=vv[:N]
mus=np.zeros(N); sfx=np.zeros(N)
def add(buf,st,sig,g=1.0):
    i=int(st*SR); j=min(N,i+len(sig))
    if 0<=i<N: buf[i:j]+=sig[:j-i]*g
def midi(m): return 440*2**((m-69)/12)
def pluck(f,dur=1.2,bright=0.5):           # Karplus-Strong, dombra-ish
    n=int(dur*SR); L=int(SR/f); buf=rng.uniform(-1,1,L); y=np.zeros(n)
    for k in range(n):
        y[k]=buf[k%L]; buf[k%L]=0.5*(buf[k%L]+buf[(k+1)%L])*(0.996 if bright>0.4 else 0.99)
    return y*np.minimum(1,np.arange(n)/(0.002*SR))
cache={}
def pl(m,dur=1.0):
    if m not in cache: cache[m]=pluck(midi(m),dur)
    return cache[m]
# --- bed: D minor pentatonic dombra-style figure, 100 bpm, quiet under the voice
beat=0.6; pat=[62,69,67,69, 62,69,65,67, 60,67,65,67, 57,64,62,64]
t=0.0;k=0
while t<29.6:
    add(mus,t,pl(pat[k%16]),0.16 if k%2==0 else 0.10)
    if k%4==0: add(mus,t,pl(pat[k%16]-12,1.4),0.12)
    t+=beat/2;k+=1
tt=np.arange(N)/SR
pad=sum(np.sin(2*np.pi*midi(m)*tt)*(0.5+0.5*np.sin(2*np.pi*0.07*tt+m)) for m in (50,57,62,65))
mus+=pad*0.006*np.clip(tt/2,0,1)
# end card: resolve chord + bell
for i,m in enumerate([62,69,74,77,81]): add(mus,29.8+i*0.07,pl(m,2.5),0.18)
fade=np.clip((32.75-tt)/1.2,0,1)**1.5; mus*=fade
# --- sfx
def env(n,a,d): x=np.arange(n)/SR; return np.minimum(1,x/a)*np.exp(-x*d)
def shimmer(st,dur=0.7,g=0.05):            # light-sweep reveal
    n=int(dur*SR); x=np.arange(n)/SR; f=2400+3000*x/dur
    s=sum(np.sin(2*np.pi*f*h*x+rng.uniform(0,6)) for h in (1,1.5,2.01))*np.sin(np.pi*x/dur)**2
    add(sfx,st,s,g)
def pop(st,g=0.25):
    n=int(0.18*SR); x=np.arange(n)/SR; f=900*np.exp(-x*18)+180
    add(sfx,st,np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,0.002,28),g)
def bell(st,m,g=0.12,d=3.0):
    n=int(1.5*SR); x=np.arange(n)/SR; f=midi(m)
    add(sfx,st,(np.sin(2*np.pi*f*x)+0.4*np.sin(2*np.pi*2.76*f*x)+0.2*np.sin(2*np.pi*5.4*f*x))*env(n,0.003,d),g)
def whoosh(st,dur=0.6,g=0.12):
    n=int(dur*SR); x=np.arange(n)/SR; w=rng.normal(0,1,n)
    from numpy.fft import rfft,irfft
    W=rfft(w); fr=np.fft.rfftfreq(n,1/SR); W*=np.exp(-((fr-1800)/1500)**2); w=irfft(W,n); w/=np.abs(w).max()
    add(sfx,st,w*np.sin(np.pi*x/dur)**2,g)
for st in [0.08,3.78,6.08,8.78,12.18,14.98,17.88,21.28,27.58]: shimmer(st)
for st in [7.45,8.05,9.65,13.2,15.85,19.95]: pop(st)
bell(21.35,84,0.10,6); bell(21.55,84,0.10,6)          # warning double ding
whoosh(25.75,0.6); bell(25.9,86,0.10); bell(26.0,93,0.07)   # logo
whoosh(29.6,0.8,0.14); bell(30.15,86,0.09); bell(30.3,90,0.07); bell(30.45,93,0.06)
# chip intro: boing in, stamp thud on «Жоқ!», whoosh + crunch on the flick
def boing(st,g=0.10):
    n=int(0.35*SR); x=np.arange(n)/SR; f=220+180*np.sin(2*np.pi*9*x)*np.exp(-x*6)+260*x
    add(sfx,st,np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,0.004,9),g)
def thud(st,g=0.35):
    n=int(0.3*SR); x=np.arange(n)/SR; f=120*np.exp(-x*10)+50
    add(sfx,st,(np.sin(2*np.pi*np.cumsum(f)/SR)+0.3*rng.normal(0,1,n)*np.exp(-x*60))*env(n,0.002,14),g)
def crunch(st,g=0.22):
    n=int(0.35*SR); w=np.zeros(n)
    for k in range(40):
        i=int(rng.uniform(0,0.28)*SR); L=int(0.006*SR); w[i:i+L]+=rng.normal(0,1,L)*np.exp(-np.arange(L)/60)*rng.uniform(.3,1)
    add(sfx,st,w*np.exp(-np.arange(n)/SR*6),g)
boing(0.02); thud(1.0); whoosh(1.42,0.5,0.16); crunch(1.45)
# --- mix: duck bed under voice
ve=np.abs(voice); k=int(0.15*SR); ve=np.convolve(ve,np.ones(k)/k,'same'); duck=1-0.45*np.clip(ve/0.05,0,1)
mix=voice*1.0+mus*duck*0.55+sfx*0.9
L=mix+0.0; R=mix.copy()
peak=np.abs(np.stack([L,R])).max(); g=0.89/peak if peak>0.89 else 1.0
st=(np.stack([L,R],1)*g*32767).astype(np.int16)
with wave.open(out,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
print('peak gain',g)
