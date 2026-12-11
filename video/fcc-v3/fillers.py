# Find "ыыы/ааа"-type fillers acoustically: voiced runs whose spectrum stays steady >= MIN s
# (normal speech changes spectrum every ~0.1 s). Output build/fillers.json [(start,end),...] in source time.
import numpy as np,subprocess,json,sys
SRC='/tmp/claude-0/s/883168474685/scratchpad/dl3/v.mov'; MIN=float(sys.argv[1]) if len(sys.argv)>1 else 0.32; TH=float(sys.argv[2]) if len(sys.argv)>2 else 0.9
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',SRC,'-vn','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)/32768
hop=160;win=512;fr=np.lib.stride_tricks.sliding_window_view(x,win)[::hop]
S=np.abs(np.fft.rfft(fr*np.hanning(win),axis=1))**2;fq=np.fft.rfftfreq(win,1/16000)
edges=np.geomspace(80,6000,33);M=np.stack([S[:,(fq>=a)&(fq<b)].sum(1) for a,b in zip(edges,edges[1:])],1)
L=10*np.log10(M+1e-10);E=10*np.log10(S[:,(fq>100)&(fq<4000)].sum(1)+1e-10)
voiced=E>np.percentile(E,90)-22
Ln=L-L.mean(1,keepdims=True)
d=np.r_[np.zeros(6),np.sqrt(((Ln[6:]-Ln[:-6])**2).mean(1))]   # change over 60 ms
d=np.convolve(d,np.ones(5)/5,'same')
# low-band share: fillers are strongly voiced vowels
steady=voiced&(d<np.percentile(d[voiced],100*TH*0.25+5))
runs=[];i=0;n=len(steady)
while i<n:
    if steady[i]:
        j=i
        while j<n and steady[j]: j+=1
        if (j-i)/100>=MIN: runs.append((round(i/100,2),round(j/100,2)))
        i=j
    else: i+=1
json.dump(runs,open('build/fillers.json','w'))
print(len(runs),runs)
