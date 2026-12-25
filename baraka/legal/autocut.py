# python autocut.py a16.wav ranges.json -> keep segments: inside each content range, drop silences >0.35 s and sustained "ээ/мм" fillers >=0.35 s
import sys,json,wave,numpy as np
wav,rng=sys.argv[1:3];R=json.load(open(rng))
w=wave.open(wav);a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768
hop=320;win=640;n=(len(a)-win)//hop
F=np.stack([np.abs(np.fft.rfft(a[i*hop:i*hop+win]*np.hanning(win))) for i in range(n)])
edges=np.unique(np.geomspace(3,320,30).astype(int))
B=np.log(np.stack([F[:,edges[k]:edges[k+1]].sum(1) for k in range(len(edges)-1)],1)+1e-6)
E=20*np.log10(np.sqrt((F**2).sum(1))+1e-9)
fl=np.convolve(np.r_[0,np.sqrt(((np.diff(B,axis=0))**2).mean(1))],np.ones(5)/5,'same')
quiet=E<np.percentile(E,20)+9
loud=~quiet
steady=(fl<np.percentile(fl[loud],22))&loud
def runs(mask,minlen):
    out=[];st=None
    for i,s in enumerate(np.r_[mask,False]):
        if s and st is None: st=i
        if not s and st is not None:
            if i-st>=minlen: out.append((st*.02,i*.02))
            st=None
    return out
drop=[(s+.12,e-.10) for s,e in runs(quiet,25)]+[(s,e) for s,e in runs(steady,20)]
drop.sort()
keep=[]
for r0,r1 in R:
    cur=r0
    for s,e in drop:
        if e<=cur or s>=r1: continue
        if s-cur>0.25: keep.append([round(cur,2),round(s,2)])
        cur=max(cur,e)
    if r1-cur>0.25: keep.append([round(cur,2),round(r1,2)])
print(json.dumps(keep));print('kept %.1f of %.1f s'%(sum(b-a for a,b in keep),sum(b-a for a,b in R)),file=sys.stderr)
