# 10 s giveaway-story SFX (no music), synced to anim.js via the schedule JSON: python sound_story.py sched.json out.wav
import numpy as np, wave, sys
import json
SR=48000; DUR=10.0; N=int(SR*DUR); rng=np.random.default_rng(11); out=sys.argv[2]; SC=json.load(open(sys.argv[1]))
mus=np.zeros(N); sfx=np.zeros(N)
def add(b,st,sig,g=1.0):
    i=int(st*SR); j=min(N,i+len(sig))
    if 0<=i<N: b[i:j]+=sig[:j-i]*g
def midi(m): return 440*2**((m-69)/12)
def pluck(f,dur=1.0):
    n=int(dur*SR); L=int(SR/f); buf=rng.uniform(-1,1,L); y=np.zeros(n)
    for k in range(n): y[k]=buf[k%L]; buf[k%L]=0.5*(buf[k%L]+buf[(k+1)%L])*0.996
    return y
C={}
def pl(m):
    if m not in C: C[m]=pluck(midi(m))
    return C[m]
def env(n,a,d): x=np.arange(n)/SR; return np.minimum(1,x/a)*np.exp(-x*d)
tt=np.arange(N)/SR
def pop(st,g=.25):
    n=int(.18*SR);x=np.arange(n)/SR;f=900*np.exp(-x*18)+200;add(sfx,st,np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.002,28),g)
def whoosh(st,dur=.6,g=.16):
    n=int(dur*SR);x=np.arange(n)/SR;w=rng.normal(0,1,n);W=np.fft.rfft(w);fr=np.fft.rfftfreq(n,1/SR)
    W*=np.exp(-((fr-1500)/1300)**2);w=np.fft.irfft(W,n);w/=np.abs(w).max();add(sfx,st,w*np.sin(np.pi*x/dur)**2,g)
def bell(st,m,g=.1,d=3):
    n=int(1.6*SR);x=np.arange(n)/SR;f=midi(m);add(sfx,st,(np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*2.76*f*x)+.2*np.sin(2*np.pi*5.4*f*x))*env(n,.003,d),g)
def shimmer(st,dur=.7,g=.05):
    n=int(dur*SR);x=np.arange(n)/SR;f=2400+3000*x/dur
    add(sfx,st,sum(np.sin(2*np.pi*f*h*x+rng.uniform(0,6)) for h in (1,1.5,2.01))*np.sin(np.pi*x/dur)**2,g)
def thud(st,g=.35):
    n=int(.3*SR);x=np.arange(n)/SR;f=110*np.exp(-x*10)+45;add(sfx,st,np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.002,12),g)
def msg(st,g=.22):
    for k,f0 in enumerate((1250,1700)):
        n=int(.09*SR);x=np.arange(n)/SR;add(sfx,st+k*.045,np.sin(2*np.pi*(f0+2500*x)*x)*env(n,.002,40),g)
thud(.05,.25)
notes=[79,81,83,84,86,88,91]
for j,e in enumerate(SC):
    t=e['t'];k=e['k']
    if k=='pill': pop(t,.26);bell(t+.08,88,.06,5)
    elif k=='text': whoosh(t-.05,.5,.14)
    elif k=='prod': pop(t,.2);bell(t+.05,notes[j%7]+5,.035,7)
    elif k=='prize': msg(t,.18);bell(t+.06,notes[j%7]+7,.04,7)
    elif k=='step': whoosh(t-.08,.45,.15);pop(t+.25,.18)
    elif k=='logo': bell(t,91,.07,4);bell(t+.12,95,.05,5)
    elif k=='spark':
        shimmer(t,.7,.035)
        for i in range(4): bell(t+.2+i*.3,98+(i%2)*3,.03,8)
mix=sfx.copy()   # music bed removed on request (SFX only)
mix*=np.clip((DUR-tt)/0.5,0,1)
mix*=0.89/np.abs(mix).max()
s=(np.stack([mix,mix],1)*32767).astype(np.int16)
with wave.open(out,'wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(s.tobytes())
