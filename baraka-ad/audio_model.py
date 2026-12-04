# Music + SFX + Kazakh voiceover (Piper, ISSAI KazakhTTS voice, CC-BY-4.0) -> final_audio_vo.wav
import numpy as np, wave
SR=48000
MAP=[[-4,0],[0,8.0],[5.5,8.0],[9,10.0],[11.5,12.9],[12.5,14.5],[13.7,16.0],[15.4,17.0],[16.45,18.9],[17.4,19.5],[19.4,21.9],[21,23.5],[21.7,25.3],[26,28.2],[28.2,29.6],[28.6,33.1],[32,35.0],[32.6,36.0],[35.6,37.2],[39.2,37.2],[40.0,38.2],[40.4,38.9],[44,42.0]]
DES=[m[0] for m in MAP]; ACT=[m[1] for m in MAP]
def act(T):
    for i in range(len(DES)-1):
        if DES[i+1]>DES[i] and (T<=DES[i+1] or i==len(DES)-2): return ACT[i]+(T-DES[i])*(ACT[i+1]-ACT[i])/(DES[i+1]-DES[i])
GAPS=[[7.65,7.98],[8.52,8.90],[9.71,10.09],[16.93,17.22],[21.12,21.99],[27.97,28.25],[34.97,35.35]]; GL=0.13
def fwd(t):
    o=0
    for s,e in GAPS:
        if t>=e: o+=e-s-GL
        elif t>s: return s-o+(t-s)*GL/(e-s)
    return t-o
D=fwd(ACT[-1]); N=int(SR*D); rng=np.random.default_rng(1)
mus=np.zeros((N,2)); sfx=np.zeros((N,2)); vo=np.zeros(N)
def add(buf,sig,t,g=1.0,pan=0.0):
    i=int(t*SR); s=sig[:max(0,N-i)]
    if buf.ndim==1: buf[i:i+len(s)]+=s*g
    else: buf[i:i+len(s),0]+=s*g*(1-pan); buf[i:i+len(s),1]+=s*g*(1+pan)
def env(n,a=.005,r=.2): t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t/r)
def kick(): n=int(.35*SR); t=np.arange(n)/SR; f=50+90*np.exp(-t*30); return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.002,.12)
def hat(): n=int(.08*SR); return rng.standard_normal(n)*env(n,.001,.02)*.3
def clap(): n=int(.2*SR); return rng.standard_normal(n)*env(n,.002,.06)*.5
def pluck(f,d=.4): n=int(d*SR); t=np.arange(n)/SR; return (np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)+.2*np.sin(6*np.pi*f*t))*env(n,.003,.18)*.35
def whoosh(d=.7): n=int(d*SR); x=np.convolve(rng.standard_normal(n),np.ones(30)/30,'same'); t=np.linspace(0,1,n); return x*np.sin(np.pi*t)**2*1.2
def pop(): n=int(.12*SR); t=np.arange(n)/SR; f=900-600*t/t[-1]; return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.001,.03)*.5
beat=0.5; notes=[220,261.6,329.6,392,329.6,261.6,293.7,329.6]
for k in range(int(D/beat)):
    t=k*beat
    if t>D-1: break
    if t>=.5: add(mus,kick(),t,.9)
    add(mus,hat(),t+beat/2,.6,.3*((k%2)*2-1))
    if k%2==1 and t>4: add(mus,clap(),t,.5)
    add(mus,pluck(notes[k%8]*(.5 if k%4==0 else 1)),t,.5,-.2)
    add(mus,pluck(notes[(k+2)%8]*2,.25),t+beat/2,.18,.3)
for b in [8.0,10.0,17.0,23.5,28.2,35.0,37.2]: b=fwd(b); add(sfx,whoosh(.4),b-.3,.45); add(sfx,kick(),b,.5)
for T in [5.8,6.05,9.2,9.3,11.5,12.5,13.7,15.6,16.5,17.5,19.5,21.3,21.7,26.2,28.2,28.6,32.3,32.6,35.9,40.0,40.4]: add(sfx,pop(),fwd(act(T)),.45)
for tt in [.2,.5,1.6,3.9,4.4,5.9,6.6]: add(sfx,pop(),fwd(tt),.45)
add(sfx,whoosh(.35),fwd(6.6),.4); add(sfx,pluck(784,.6)+pluck(988,.6),fwd(7.0),.6)  # choice chime
add(mus,pluck(523.3,1.2)+pluck(659.3,1.2)+pluck(784,1.2),fwd(act(39.4)),.7)
# voiceover: model's own recording (trimmed 1.2 s, cleaned)
w=wave.open('vo/voice_tight.wav'); x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768
add(vo,x,0.0)
env_=np.abs(vo); k0=int(.05*SR); env_=np.convolve(env_,np.ones(k0)/k0,'same'); mask=(env_>0.02).astype(float)
# smooth ducking: music down to 30% under voice
k=int(.15*SR); duck=np.convolve(mask,np.ones(k)/k,'same'); g=1-0.7*duck
mus*=g[:,None]
vo/=np.abs(vo).max(); vo*=0.95
out=mus*0.55+sfx*0.5+vo[:,None]*1.0
fade=np.ones(N); fade[-SR:]=np.linspace(1,0,SR); out*=fade[:,None]
out/=max(1,np.abs(out).max()/0.95)
with wave.open('final_audio_model.wav','wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype('<i2').tobytes())
print('ok',D)
