import numpy as np, wave
SR=48000; D=35; N=SR*D; rng=np.random.default_rng(1)
out=np.zeros((N,2))
def add(sig,t,g=1.0,pan=0.0):
    i=int(t*SR); s=sig[:max(0,N-i)]
    out[i:i+len(s),0]+=s*g*(1-pan); out[i:i+len(s),1]+=s*g*(1+pan)
def env(n,a=.005,r=.2):
    t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t/r)
def kick():
    n=int(.35*SR); t=np.arange(n)/SR; f=50+90*np.exp(-t*30); return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.002,.12)
def hat():
    n=int(.08*SR); return rng.standard_normal(n)*env(n,.001,.02)*.3
def clap():
    n=int(.2*SR); return rng.standard_normal(n)*env(n,.002,.06)*.5
def pluck(f,dur=.4):
    n=int(dur*SR); t=np.arange(n)/SR; return (np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)+.2*np.sin(6*np.pi*f*t))*env(n,.003,.18)*.35
def whoosh(dur=.7):
    n=int(dur*SR); x=rng.standard_normal(n); x=np.convolve(x,np.ones(30)/30,'same'); t=np.linspace(0,1,n); return x*np.sin(np.pi*t)**2*1.2
def pop():
    n=int(.12*SR); t=np.arange(n)/SR; f=900-600*t/t[-1]; return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.001,.03)*.5
bpm=120; beat=60/bpm
# A minor pentatonic-ish bassline/arp
notes=[220,261.6,329.6,392,329.6,261.6,293.7,329.6]
for k in range(int(D/beat)):
    t=k*beat
    if t>34: break
    if t>=.5: add(kick(),t,.9)
    add(hat(),t+beat/2,.6,.3*((k%2)*2-1))
    if k%2==1 and t>4: add(clap(),t,.5)
    add(pluck(notes[k%8]*(.5 if k%4==0 else 1)),t,.5,-.2)
    add(pluck(notes[(k+2)%8]*2,.25),t+beat/2,.18,.3)
for b in [4.2,30.6]: add(whoosh(),b-.45,.5)
for b in [8.4,12,15.8,19.6,23.2,27,28.8]: add(whoosh(.4),b-.3,.45); add(kick(),b,.6)
for t in [.15,.4,1.6,2.2,4.5,4.75,8.7,9.0,12.3,12.8,13.5,16.1,16.7,19.9,20.5,23.5,23.9,24.6,27.2,29.0,30.8,31.9]: add(pop(),t,.6)
for i in range(17): add(pop()*.4,16.1+i*1.1/17,.3)  # counter ticks
add(pluck(523.3,1.2)+pluck(659.3,1.2)+pluck(784,1.2),30.8,.7)  # logo chord
fade=np.ones(N); fade[-SR:]=np.linspace(1,0,SR); out*=fade[:,None]
out/=np.abs(out).max()/0.85
with wave.open('music.wav','wb') as w:
    w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype('<i2').tobytes())
print('peak ok')
