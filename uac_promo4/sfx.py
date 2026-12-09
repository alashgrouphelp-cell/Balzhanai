# v4 (serious): soft low swells into each dip, quiet low "thud" on key numbers, very light clicks on line reveals
import numpy as np,wave,subprocess,sys
SR=48000;base=sys.argv[1];out=sys.argv[2]
raw=subprocess.run(['ffmpeg','-v','error','-i',base,'-f','s16le','-ac','2','-ar','48000','-'],capture_output=True).stdout
v=np.frombuffer(raw,np.int16).reshape(-1,2).astype(np.float32)/32768;N=len(v);s=np.zeros(N)
rng=np.random.default_rng(4)
def add(t,sig,g):
    i=max(0,int(t*SR));j=min(N,i+len(sig));s[i:j]+=sig[:j-i]*g
def swell(d=0.6):  # low-passed noise swelling up to the cut and dropping off
    n=int(d*SR);x=rng.standard_normal(n);k=np.arange(n)/n
    y=np.convolve(x,np.ones(160)/160,'same')*(k**2)*np.exp(-np.maximum(0,k-.8)*25);return y/np.abs(y).max()
def thud(f=70,d=0.5):
    n=int(d*SR);tt=np.arange(n)/SR;return np.sin(2*np.pi*f*tt*(1-tt*.6))*np.exp(-tt*9)*np.minimum(1,tt/0.003)
def click(f=3000,d=0.03):
    n=int(d*SR);tt=np.arange(n)/SR;return np.sin(2*np.pi*f*tt)*np.exp(-tt*160)
for c in [9.86,20.21,22.24]: add(c-0.5,swell(0.6),0.14)
for t in [8.00,15.69,22.75]: add(t,thud(),0.45)
for t in [0.07,0.91,1.99,3.28,4.92,5.90,9.92,11.32,14.30,18.15,20.29,21.56]: add(t,click(),0.06)
m=v+s[:,None]
pcm=(np.clip(m,-1,1)*32767).astype(np.int16)
w=wave.open(out,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(pcm.tobytes());w.close()
