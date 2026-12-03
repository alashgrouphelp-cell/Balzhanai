import numpy as np, wave, sys
SR=48000; N=SR*30; rng=np.random.default_rng(7)
L=np.zeros(N); R=np.zeros(N)
BAR=60/112*4; T=lambda k:k*BAR
def add(st,sig,g=1.0,pan=0.0):
    i=int(st*SR); j=min(N,i+len(sig)); 
    if j<=i: return
    L[i:j]+=sig[:j-i]*g*np.sqrt(0.5*(1-pan)); R[i:j]+=sig[:j-i]*g*np.sqrt(0.5*(1+pan))
def bandnoise(n,f0,f1,q=0.35):
    # sweep a resonant band over white noise via FFT-free state-variable filter
    x=rng.standard_normal(n); y=np.zeros(n); low=band=0.0
    fr=np.geomspace(f0,f1,n)
    for k in range(n):
        f=2*np.sin(np.pi*min(fr[k],SR/6)/SR)
        high=x[k]-low-q*band; band+=f*high; low+=f*band; y[k]=band
    return y/ (np.abs(y).max()+1e-9)
def whoosh(dur=0.45,peak=0.6,f0=300,f1=5000):
    n=int(dur*SR); t=np.linspace(0,1,n)
    e=np.where(t<peak,(t/peak)**2,np.exp(-(t-peak)/(1-peak)*4))
    return bandnoise(n,f0,f1)*e
def impact(dur=0.9,f0=70,f1=34):
    n=int(dur*SR); t=np.arange(n)/SR
    ph=2*np.pi*np.cumsum(np.geomspace(f0,f1,n))/SR
    sub=np.sin(ph)*np.exp(-t*4.5)
    click=bandnoise(int(0.05*SR),2000,800)*np.exp(-np.arange(int(0.05*SR))/SR*80)
    s=sub.copy(); s[:len(click)]+=0.5*click
    return np.tanh(1.6*s)/np.tanh(1.6)
def riser(dur):
    n=int(dur*SR); t=np.linspace(0,1,n)
    return bandnoise(n,400,7000,0.5)*(t**2.2)*np.minimum(1,(1-t)*60)
def shimmer(st):
    for i,m in enumerate([88,91,95,100,103]):
        f=440*2**((m-69)/12); n=int(1.6*SR); t=np.arange(n)/SR
        s=(np.sin(2*np.pi*f*t)+0.3*np.sin(2*np.pi*2.01*f*t))*np.exp(-t*3.2)*np.minimum(1,t/0.004)
        add(st+i*0.06,s,0.10,pan=(-0.5+i*0.25))
# opening: shimmer with the title, soft low hit
add(0.0,impact(0.9,55,32),0.35); shimmer(0.05)
# whooshes on every cut
for k,b in enumerate([1,2,3,4,5,6,7,8,9,10]):
    add(T(b)-0.27,whoosh(),0.30,pan=(0.4 if k%2 else -0.4))
# swish on block titles, soft ticks on list items
for t0 in (0.9,11.1): add(t0,whoosh(0.3,0.35,2500,9000),0.12)
def tick():
    n=int(0.06*SR); t=np.arange(n)/SR
    return (np.sin(2*np.pi*2400*t)*0.6+np.sin(2*np.pi*3600*t)*0.4)*np.exp(-t*90)
for t0 in (3.88,5.46,6.28,7.8,14.4,15.1,15.96,16.85,18.0): add(t0,tick(),0.10,pan=-0.2)
# end card: whoosh on wipe, soft impact + shimmer on logo
add(T(13)-0.45,whoosh(0.55,0.75,200,4000),0.45)
add(T(13),impact(1.2,60,30),0.6)
shimmer(T(13)+0.15)
st=np.stack([L,R],1); st=st/max(1e-9,np.abs(st).max())*0.89
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype(np.int16).tobytes()); w.close()
