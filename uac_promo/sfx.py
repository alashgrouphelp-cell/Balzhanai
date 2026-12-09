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
for t in [3.33,8.60,15.50,20.35,24.50]: add(t-0.25,whoosh(),0.10)
for t,f in [(0.2,700),(1.72,800),(3.40,800),(5.28,800),(7.16,650),(8.70,900),(9.98,900),(11.27,900),(12.2,1000),(12.38,1060),(12.56,1120),(12.74,1180),(14.35,700),(15.55,700),(18.0,800),(20.42,800),(23.85,950)]: add(t,pop(f),0.12)
m=v+s[:,None]
pcm=(np.clip(m,-1,1)*32767).astype(np.int16)
w=wave.open(out,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(pcm.tobytes());w.close()
