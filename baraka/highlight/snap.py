# python3 snap.py segs.json : move every cut to the quietest 10 ms in a window around it (no clipped word endings/starts)
import json,subprocess,numpy as np,sys
S=json.load(open(sys.argv[1]));A={}
def aud(k):
    if k not in A:
        r=subprocess.run(['ffmpeg','-loglevel','error','-i',f'../all/nosub/{k}.mp4','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True,check=True).stdout
        a=np.frombuffer(r,np.int16).astype(float);A[k]=np.sqrt((a[:len(a)//160*160].reshape(-1,160)**2).mean(1))
    return A[k]
def q(k,lo,hi):
    e=aud(k);l=max(0,int(lo*100));h=min(len(e)-1,int(hi*100))
    if h<=l: return lo
    sm=np.convolve(e,np.ones(5)/5,'same');return (l+int(np.argmin(sm[l:h+1])))/100
for s in S:
    k=s[0];s[1]=round(q(k,s[1]-0.03,s[1]+0.12),2);s[2]=round(q(k,s[2]-0.12,s[2]+0.35),2)
json.dump(S,open(sys.argv[1],'w'),ensure_ascii=False,indent=0)
for s in S: print(s[0],s[1],s[2],end='; ')
