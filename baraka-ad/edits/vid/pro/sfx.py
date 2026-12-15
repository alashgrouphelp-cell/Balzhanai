# Soft key-word sounds: airy swoosh+tick for boxes, low thump for big numbers
import numpy as np, wave, re
html=open('captions.html').read()
keys=[(float(t),s) for t,s in re.findall(r'\[(\d+\.\d+),"[^"]*","(C|H|BIG)"\]',html)]
SR=48000; D=69.43; N=int(SR*D); out=np.zeros(N); rng=np.random.default_rng(1)
def bp(x,lo,hi):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X[(f<lo)|(f>hi)]=0; return np.fft.irfft(X,len(x))
def swoosh():
    n=int(.22*SR); t=np.arange(n)/SR; e=np.sin(np.pi*np.clip(t/.22,0,1))**2
    s=bp(rng.standard_normal(n),1800,7000)*e*.22
    m=int(.012*SR); tk=np.sin(2*np.pi*2400*np.arange(m)/SR)*np.exp(-np.arange(m)/SR/.003)*.25
    s[int(.17*SR):int(.17*SR)+m]+=tk; return s
def thump():
    n=int(.35*SR); t=np.arange(n)/SR; f=110*np.exp(-t/.08)+48
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.11)*np.minimum(1,t/.003)*.8
for t,s in keys:
    x=thump() if s=='BIG' else swoosh(); i=int(max(0,t-(0 if s=='BIG' else .15))*SR)
    out[i:i+len(x)]+=x[:max(0,N-i)]
with wave.open('sfx.wav','wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out/max(1,np.abs(out).max()/0.9)*32767).astype('<i2').tobytes())
print(len(keys),'sounds')
