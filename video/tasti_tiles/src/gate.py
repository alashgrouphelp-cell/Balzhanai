import numpy as np, wave, sys
from scipy.ndimage import maximum_filter1d, uniform_filter1d
inp,outp,thr=sys.argv[1],sys.argv[2],float(sys.argv[3])
w=wave.open(inp); sr=w.getframerate(); ch=w.getnchannels()
x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,ch).astype(np.float64)/32768
mono=np.abs(x).mean(1)
env=np.sqrt(uniform_filter1d(mono**2,int(0.02*sr)))
db=20*np.log10(env+1e-9)
o=(db>thr).astype(float)
o=maximum_filter1d(o,int(0.14*sr),origin=-int(0.04*sr))   # hold after speech
o=np.roll(o,-int(0.015*sr))                               # open 15 ms early
floor=10**(-32/20); g=floor+(1-floor)*o
hop=int(0.002*sr); gd=g[::hop]; out=np.empty_like(gd); y=floor
aa=np.exp(-1/(0.004*sr/hop)); ar=np.exp(-1/(0.07*sr/hop))
for i,v in enumerate(gd):
    a=aa if v>y else ar; y=a*y+(1-a)*v; out[i]=y
g=np.interp(np.arange(len(g)),np.arange(len(gd))*hop,out)
yy=x*g[:,None]
w2=wave.open(outp,'wb'); w2.setnchannels(ch); w2.setsampwidth(2); w2.setframerate(sr); w2.writeframes((np.clip(yy,-1,1)*32767).astype(np.int16).tobytes()); w2.close()
for f,s in (('in',x),('out',yy)):
    m=np.abs(s).mean(1); win=int(0.05*sr); n=len(m)//win
    d=20*np.log10(np.sqrt((m[:n*win].reshape(n,win)**2).mean(1))+1e-9)[:int(27/0.05)]
    print(f,'quiet p5 %.1f p20 %.1f p30 %.1f speech p80 %.1f'%tuple(np.percentile(d,[5,20,30,80])))
