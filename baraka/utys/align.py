# CTC forced alignment of spoken.txt to the raw voice (MMS-300m forced aligner, ONNX).
# spoken.txt: one chunk per line, 'start end | text', chunk edges at clear pauses in the voice.
# usage: python align.py audio16k.wav model.onnx vocab.json out.json  -> [[word, start_s, end_s], ...] in source seconds
import sys,json,wave,numpy as np,onnxruntime as ort
wav,mdl,voc,out=sys.argv[1:5]
TR=dict(zip('абвгғдеёжзийкқлмнңоөпрстуұүфхһцчшщъыіьэюя',
 ['a','a','b','v','g','g','d','e','yo','j','z','i','y','k','q','l','m','n','ng','o','o','p','r','s','t','u','u','u','f','h','h','ts','ch','sh','sh','','y','i','','e','yu','ya']))
TR['ә']='a'
CHUNKS=[]
for ln in open(__file__.rsplit('/',1)[0]+'/spoken.txt'):
    if '|' in ln:
        t,x=ln.split('|');t0,t1=map(float,t.split());CHUNKS.append((t0,t1,x.split()))
V=json.load(open(voc))
def roman(w):return ''.join(TR.get(c,c if c in V else '') for c in w.lower())
w=wave.open(wav);a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
s=ort.InferenceSession(mdl,providers=['CPUExecutionProvider']);inp=s.get_inputs()[0].name
# chunked inference (30 s windows, 2 s overlap) to keep memory low
CH,OV=30*16000,2*16000;lp=[];hop=320;i=0
while i<len(a):
    seg=a[max(0,i-OV):i+CH+OV];seg=(seg-seg.mean())/(seg.std()+1e-7)
    lg=s.run(None,{inp:seg[None]})[0][0];lg=lg-np.log(np.exp(lg-lg.max(1,keepdims=True)).sum(1,keepdims=True))-lg.max(1,keepdims=True)
    o=(i-max(0,i-OV))//hop;lp.append(lg[o:o+CH//hop]);i+=CH
lp=np.concatenate(lp)[:len(a)//hop];T=len(lp);fs=len(a)/16000/T
def viterbi(L,rom):
    tok=[];wid=[]
    for k,r in enumerate(rom):
        for c in r:tok.append(V[c]);wid.append(k)
    T=len(L);S=2*len(tok)+1;lab=np.zeros(S,int);lab[1::2]=tok
    NEG=-1e18;dp=np.full(S,NEG);dp[0]=L[0,0];dp[1]=L[0,lab[1]];bp=np.zeros((T,S),np.int8)
    for t in range(1,T):
        a1=np.r_[NEG,dp[:-1]];a2=np.r_[NEG,NEG,dp[:-2]];a2[::2]=NEG;a2[1::2][np.r_[False,lab[3::2]==lab[1:-2:2]]]=NEG
        st=np.stack([dp,a1,a2]);bp[t]=st.argmax(0);dp=st.max(0)+L[t,lab]
    s_=S-1 if dp[S-1]>dp[S-2] else S-2;path=[0]*T
    for t in range(T-1,-1,-1):path[t]=int(s_);s_=int(s_)-int(bp[t,s_])
    first={};last={}
    for t,q in enumerate(path):
        if q%2:k=wid[q//2];first.setdefault(k,t);last[k]=t
    return first,last
res=[]
for t0,t1,ws in CHUNKS:
    f0=max(0,int(t0/fs)-3);f1=min(T,int(t1/fs)+3);first,last=viterbi(lp[f0:f1],[roman(w) for w in ws])
    res+=[[w,round((f0+first[k])*fs,3),round((f0+last[k]+1)*fs,3)] for k,w in enumerate(ws)]
json.dump(res,open(out,'w'),ensure_ascii=False);print('frames',T,'fs',fs)
for r in res:print('%-16s %.2f %.2f'%tuple(r))
