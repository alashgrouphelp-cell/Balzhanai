# subtle whooshes on scene flashes + soft pops on graphic entrances, mixed under the voice
import numpy as np,wave,subprocess,sys
SR=48000;base=sys.argv[1];out=sys.argv[2]
raw=subprocess.run(['ffmpeg','-v','error','-i',base,'-f','s16le','-ac','2','-ar','48000','-'],capture_output=True).stdout
v=np.frombuffer(raw,np.int16).reshape(-1,2).astype(np.float32)/32768;N=len(v);s=np.zeros(N)
rng=np.random.default_rng(1)
def add(t,sig,g):
    i=int(t*SR);j=min(N,i+len(sig));s[i:j]+=sig[:j-i]*g
def whoosh(d=0.45):
    n=int(d*SR);x=rng.standard_normal(n);k=np.arange(n)/n
    y=np.convolve(x,np.ones(40)/40,'same')*np.sin(np.pi*k)**2;return y/np.abs(y).max()
def pop(f=900,d=0.09):
    n=int(d*SR);tt=np.arange(n)/SR;return np.sin(2*np.pi*f*tt*(1-tt*3))*np.exp(-tt*45)
def bell(f=1320,d=0.6):
    n=int(d*SR);tt=np.arange(n)/SR;return (np.sin(2*np.pi*f*tt)+.5*np.sin(2*np.pi*f*2.76*tt)*np.exp(-tt*9))*np.exp(-tt*7)*np.minimum(1,tt/0.004)
def tick(f=2400,d=0.05):
    n=int(d*SR);tt=np.arange(n)/SR;return np.sin(2*np.pi*f*tt)*np.exp(-tt*90)
for t in [7.65,18.48,24.50]: add(t-0.25,whoosh(0.5),0.11)
for t,f in [(0.04,2000),(0.42,1600),(1.16,1800),(2.66,1800),(3.14,2000),(4.92,1500),(7.71,2200),(9.15,2200),(10.71,2200),(11.87,2200),(13.0,1600),(14.28,1800),(16.96,2400),(17.50,2400),(18.10,2400),(18.53,1800),(22.09,1600),(23.19,2000)]: add(t,tick(f),0.10)
m=v+s[:,None]
pcm=(np.clip(m,-1,1)*32767).astype(np.int16)
w=wave.open(out,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(pcm.tobytes());w.close()
