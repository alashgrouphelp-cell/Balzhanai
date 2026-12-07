# Procedural corporate beat, 120 BPM, 24 s, + SFX (whoosh/impacts) on edit accents.
import numpy as np, wave
SR=48000; DUR=33.31; N=int(SR*DUR); B=0.5  # beat
rng=np.random.default_rng(7)
mus=np.zeros(N); sfx=np.zeros(N)
def add(buf,t,sig,g=1.0):
    i=int(t*SR); j=min(N,i+len(sig))
    if 0<=i<N: buf[i:j]+=sig[:j-i]*g
def tt(d): return np.arange(int(d*SR))/SR
def midi(m): return 440*2**((m-69)/12)
def lp(x,k): return np.convolve(x,np.ones(k)/k,'same')
def kick():
    t=tt(.4); f=50+90*np.exp(-t*30); ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*np.exp(-t*9)+0.3*np.sin(ph*2)*np.exp(-t*40)
def clap():
    t=tt(.25); n=rng.standard_normal(len(t)); n=n-lp(n,6)
    return n*np.exp(-t*22)*0.5
def hat(o=False):
    t=tt(.12 if not o else .3); n=rng.standard_normal(len(t)); n=n-lp(n,3)
    return n*np.exp(-t*(60 if not o else 14))*0.18
def pluck(m,d=.24):
    t=tt(d); f=midi(m)
    s=np.sign(np.sin(2*np.pi*f*t))*0.3+np.sin(2*np.pi*f*t)
    return lp(s,4)*np.exp(-t*12)*0.16
def bass(m,d):
    t=tt(d); f=midi(m)
    s=np.sin(2*np.pi*f*t)+0.35*np.sin(4*np.pi*f*t)
    e=np.minimum(1,t/.01)*np.clip((d-t)/.04,0,1)*np.exp(-t*1.5)
    return s*e*0.38
def pad(ms,d):
    t=tt(d); s=sum(np.sin(2*np.pi*midi(m)*(1+dt)*t) for m in ms for dt in(-.003,.003))
    e=np.minimum(1,t/.3)*np.clip((d-t)/.4,0,1)
    return s*e*0.035
chords=[([57,60,64],45),([53,57,60],41),([48,52,55],36),([55,59,62],43)]  # Am F C G
arp=[0,1,2,1]
for bar in range(20):  # 2 s per bar
    t0=bar*4*B; ch,root=chords[bar%4]
    if t0>=DUR: break
    add(mus,t0,pad([m+12 for m in ch],4*B+.4))
    intro = t0<5.0
    for b in range(4):
        tb=t0+b*B
        if tb>=31.71: break
        if not intro or b>=2: add(mus,tb,kick(),0.9)
        if b in(1,3) and not intro: add(mus,tb,clap(),0.8)
        add(mus,tb+B/2,hat(),1.0); add(mus,tb,hat(),0.5)
        if not intro: add(mus,tb,bass(root,B*0.9)); add(mus,tb+B/2,bass(root+12,B*0.4),0.6)
        for k in range(2):
            add(mus,tb+k*B/2,pluck(ch[arp[(b*2+k)%4]]+12),1.0 if not intro else 0.7)
# riser into 3.0 and into outro 20.5
def riser(d):
    t=tt(d); n=rng.standard_normal(len(t)); n=n-lp(n,int(2+20*0)+2)
    return n*(t/d)**2*0.25
def impact():
    t=tt(1.6); f=45+60*np.exp(-t*8); ph=2*np.pi*np.cumsum(f)/SR
    n=rng.standard_normal(len(t)); return (np.sin(ph)*np.exp(-t*3)+lp(n,8)*np.exp(-t*6)*0.6)*0.9
def whoosh(d=.45):
    t=tt(d); n=rng.standard_normal(len(t)); n=lp(n,3)-lp(n,30)
    e=np.sin(np.pi*t/d)**2; return n*e*0.5
add(sfx,3.85,riser(1.4)); add(sfx,5.25,impact(),0.8)
add(sfx,27.91,riser(1.3)); add(sfx,29.21,impact(),0.9)
for t in [6.25,7.25,8.25,12.97,18.5,20.4,23.44,27.18]: add(sfx,t-.15,whoosh(),0.6)
# final sting: hold pad + kick at 22
add(mus,31.71,kick(),1.0); add(mus,31.71,pad([57,60,64,69],2.0),2.0)
fade=np.clip((DUR-np.arange(N)/SR)/1.2,0,1)
out=(mus+sfx)*fade
out=out/np.max(np.abs(out))*0.8
with wave.open('build/music.wav','wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((out*32767).astype(np.int16).tobytes())
print('ok')
