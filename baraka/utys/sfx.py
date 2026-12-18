# SFX layer for the giveaway reel from the overlay cue JSON. usage: python sfx.py cues.json dur out.wav
import numpy as np,json,sys,wave
C=json.load(open(sys.argv[1]));DUR=float(sys.argv[2]);SR=48000;N=int(SR*DUR)+SR;rng=np.random.default_rng(5);s=np.zeros(N)
def add(st,x,g):
    i=int(st*SR);j=min(N,i+len(x))
    if 0<=i<N:s[i:j]+=x[:j-i]*g
def env(n,a,d):x=np.arange(n)/SR;return np.minimum(1,x/a)*np.exp(-x*d)
def whoosh(st,dur=.5,g=.3,f0=1400):
    n=int(dur*SR);x=np.arange(n)/SR;w=rng.normal(0,1,n);W=np.fft.rfft(w);fr=np.fft.rfftfreq(n,1/SR)
    W*=np.exp(-((fr-f0)/1200)**2);w=np.fft.irfft(W,n);w/=np.abs(w).max();add(st,w*np.sin(np.pi*x/dur)**2,g)
def pop(st,g=.2,f=900):
    n=int(.15*SR);x=np.arange(n)/SR;fr=f*np.exp(-x*20)+200;add(st,np.sin(2*np.pi*np.cumsum(fr)/SR)*env(n,.002,30),g)
def bell(st,m,g=.15,d=4):
    n=int(1.4*SR);x=np.arange(n)/SR;f=440*2**((m-69)/12);add(st,(np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*2.76*f*x))*env(n,.003,d),g)
def impact(st,g=.5):
    n=int(.5*SR);x=np.arange(n)/SR;f=120*np.exp(-x*8)+40;add(st,np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.002,7),g)
def riser(st,dur=.6,g=.18):
    n=int(dur*SR);x=np.arange(n)/SR;w=rng.normal(0,1,n);W=np.fft.rfft(w);fr=np.fft.rfftfreq(n,1/SR);W*=np.exp(-((fr-3000)/2500)**2)
    w=np.fft.irfft(W,n);w/=np.abs(w).max();add(st-dur,w*(x/dur)**2,g)
def shimmer(st,dur=.8,g=.06):
    n=int(dur*SR);x=np.arange(n)/SR;f=2400+3000*x/dur;add(st,sum(np.sin(2*np.pi*f*h*x+rng.uniform(0,6)) for h in (1,1.5,2.01))*np.sin(np.pi*x/dur)**2,g)
for gr in C['groups']:
    for t,k in gr:
        if k in('wb','bb'):pop(t,.12,1100)
        elif k=='B':pop(t,.08,700)
whoosh(C['cuts'][1]-.25,.5,.32)            # face -> products
ci,co=C['card'];whoosh(ci-.1,.45,.35);pop(ci+.15,.25);bell(ci+.2,84,.12);whoosh(co-.05,.4,.3,1800)
li,lo=C['list'];whoosh(li-.05,.4,.22,2000);whoosh(lo-.05,.35,.15)
R=C['rows'];ticks=[R[i+1]-.25 for i in range(len(R)-1)]+[lo-.85]
for i,t in enumerate(ticks):bell(t,88+i*2,.12,7);pop(t,.1,1300)
n28=[g for g in C['groups'] if g[0][1]=='N'][0][0][0];riser(n28,.7,.16);impact(n28+.05,.45);bell(n28+.08,81,.08)
last=C['groups'][-1];shimmer(last[1][0],.9,.06);bell(last[1][0]+.05,91,.08);bell(last[1][0]+.2,96,.06)
s=s[:int(DUR*SR)];s/=max(1e-9,np.abs(s).max());s*=0.5
w=wave.open(sys.argv[3],'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((s*32767).astype(np.int16).tobytes());w.close()
