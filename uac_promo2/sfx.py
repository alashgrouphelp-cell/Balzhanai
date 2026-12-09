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
for t in [2.80,8.63,17.55,21.05]: add(t-0.25,whoosh(),0.10)
for t,f in [(0.05,1568),(1.85,1760),(2.95,1320),(4.36,1175),(5.56,1320),(7.6,1760),(8.72,1175),(10.17,1320),(12.0,1568),(14.53,1175),(15.61,1320),(16.73,1568),(17.62,1175),(19.34,1568),(21.3,1760)]: add(t,bell(f),0.06)
m=v+s[:,None]
pcm=(np.clip(m,-1,1)*32767).astype(np.int16)
w=wave.open(out,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(pcm.tobytes());w.close()
