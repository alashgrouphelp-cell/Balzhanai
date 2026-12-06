# Mix: cleaned voice + generated dark/trap bed (music.wav, drop on the hand hit) + light SFX, music ducked under voice.
import numpy as np, wave, json, sys, re
TL=json.load(open("timeline.json")); SR=48000; DUR=TL["dur"]; N=int(SR*DUR)
rng=np.random.default_rng(7)
def rd(p):
    w=wave.open(p); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768
    x=x.reshape(-1,w.getnchannels()).mean(1); return np.pad(x[:N],(0,max(0,N-len(x))))
voice=rd("voice_c.wav"); mus=rd("music.wav"); sfx=np.zeros(N)
# background: the user's New York song instead of the generated bed, matched to the same loudness
_g=np.sqrt(np.mean(mus**2)); w0=wave.open("ny_inst.wav"); L=w0.getnframes()/w0.getframerate()
ny=rd("ny_inst.wav"); f=int(1.2*SR); e=int(min(L,DUR)*SR); ny[e-f:e]*=np.linspace(1,0,f); ny[e:]=0
fi=int(.3*SR); ny[:fi]*=np.linspace(0,1,fi)
mus=ny/(np.sqrt(np.mean(ny[:e]**2))+1e-9)*_g*0.6   # softer, per user
def midi(m): return 440*2**((m-69)/12)
def add(buf,st,sig,g=1.0):
    i=int(st*SR); j=min(N,i+len(sig))
    if 0<=i<N and j>i: buf[i:j]+=sig[:j-i]*g
def lp(x,c):
    y=np.empty_like(x); s=0.0
    for k in range(len(x)): s+=c*(x[k]-s); y[k]=s
    return y
def whoosh(s,L=.5,g=.2):
    n=int(L*SR); y=lp(rng.standard_normal(n),.12); tt=np.arange(n)/SR; add(sfx,s-L*.7,y*np.sin(np.pi*tt/L)**2,g)
def hit(s,g=.3):
    n=int(.6*SR); tt=np.arange(n)/SR
    add(sfx,s,np.sin(2*np.pi*np.cumsum(40+80*np.exp(-tt*20))/SR)*np.exp(-tt*7)*g+lp(rng.standard_normal(n),.1)*np.exp(-tt*25)*g)
def pop(s,f=700,g=.1):
    n=int(.12*SR); tt=np.arange(n)/SR; add(sfx,s,np.sin(2*np.pi*np.cumsum(f*(1+.6*np.exp(-tt*40)))/SR)*np.exp(-tt*25),g)
def tick2(s,g=.05,f=2400):
    n=int(.025*SR); tt=np.arange(n)/SR; add(sfx,s,np.sin(2*np.pi*f*tt)*np.exp(-tt*220)+.25*rng.standard_normal(n)*np.exp(-tt*350),g)
H=TL["hookEnd"]
whoosh(H,.5,.22); hit(H,.2)                              # hook -> interview
for b in TL["broll"][:-1]: whoosh(b[1],.4,.12); tick2(b[1]+.1,.08,1800)
for q in TL["qblocks"][1:]: whoosh(q["s"],.45,.15)

KEY=re.compile(r"^(нью|pace|манхэттен|америка|мувинг|доставка|такси|интернет|файбер|студент|қымбат|қолайлы|work|study|ts|visas|виза|аэропорт|жұмыс|үй|хабарласыңыздар|жазыңыздар|тәжірибем|дайынбыз|шетелге|критерийлер|тік|5$)",re.I)
for w in TL["words"]:
    if KEY.match(w["w"]): pop(w["s"],620,.05)
A=TL["aEnd"]; whoosh(A+.1,.45,.18); hit(A-.03,.2)
for k in range(2): pop(A+.4+k*.9,700,.05)
# bed: louder in the hook (it is the hook's soundtrack), quiet under the interview
t=np.arange(N)/SR; bed=np.where(t<H,0.55,0.32); bed=lp(bed,0.0004)
ve=lp(np.abs(voice),0.0015); ve=ve/(np.percentile(ve,99.5)+1e-9)
duck=1-0.75*np.clip(ve*3,0,1); duck=lp(duck,0.0008)
mix=voice*1.0+mus*bed*duck+sfx*0.6
mix[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))
mix=mix/np.max(np.abs(mix))*0.89
pcm=(np.clip(np.stack([mix,mix],1),-1,1)*32767).astype(np.int16)
with wave.open(sys.argv[1],'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print("ok")
