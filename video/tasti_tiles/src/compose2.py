import mido, sys
BPM=112; TPB=480; out=sys.argv[1]
mid=mido.MidiFile(ticks_per_beat=TPB)
def track(ch,prog,name):
    t=mido.MidiTrack(); mid.tracks.append(t)
    t.append(mido.MetaMessage('track_name',name=name))
    if ch!=9: t.append(mido.Message('program_change',channel=ch,program=prog))
    return t
ev={}  # track -> list of (tick, msg)
def note(tr,ch,n,start,dur,vel):
    ev.setdefault(id(tr),(tr,[]))[1].extend([(int(start*TPB),mido.Message('note_on',channel=ch,note=n,velocity=vel)),(int((start+dur)*TPB),mido.Message('note_off',channel=ch,note=n,velocity=0))])
def cc(tr,ch,c,v,start):
    ev.setdefault(id(tr),(tr,[]))[1].append((int(start*TPB),mido.Message('control_change',channel=ch,control=c,value=v)))
tempo=mid.tracks.append(mido.MidiTrack()) 
mid.tracks[0].append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(BPM)))
keys=track(0,4,'rhodes'); pad=track(1,89,'pad'); bass=track(2,38,'bass'); bell=track(3,11,'vibes'); dr=track(9,0,'drums'); strg=track(4,49,'strings')
for tr,ch,vol,rev,pan in [(keys,0,92,70,58),(pad,1,70,100,64),(bass,2,100,20,64),(bell,3,72,90,74),(dr,9,98,30,64),(strg,4,62,110,50)]:
    cc(tr,ch,7,vol,0); cc(tr,ch,91,rev,0); cc(tr,ch,10,pan,0)
# progression (2 bars? no: 1 bar each), 4-chord loop: Fmaj9, G6/9-ish, Em7, Am9
prog=[([53,57,60,64,67],41),([55,59,62,64,69],43),([52,55,59,62,66-0],40),([57,60,64,67,71],45)]
prog[2]=([52,55,59,62,67],40)
BARS=14
for b in range(BARS):
    ch_notes,root=prog[b%4]; s=b*4
    last=b==BARS-1
    # pad: whole bar, everywhere
    for n in ch_notes[:4]: note(pad,1,n-12 if n>60 else n,s,4 if not last else 6,52 if b<3 else 60)
    # strings from bar 6
    if 5<=b<10:
        for n in ch_notes[1:4]: note(strg,4,n,s,4,48)
    # rhodes: stabs on offbeat syncopation from bar 0
    pat=[0,1.5,2.5,3.5] if b>=3 else [0,2]
    for p in pat:
        if last and p>0: continue
        for n in ch_notes: note(keys,0,n,s+p,0.45 if not (last or b<2) else 4,62 if p else 74)
    # bass from bar 2
    if 3<=b<BARS-1:
        for p,o,d in [(0,0,0.7),(1.5,0,0.35),(2,12,0.3),(2.75,0,0.5),(3.5,7,0.4)]:
            note(bass,2,root+o,s+p,d,96 if p==0 else 80)
    if last: note(bass,2,root,s,3,96)
    # drums
    if 3<=b<BARS-1:
        brk = b>=10  # breakdown bar: no kick
        for q in range(4):
            if not brk: note(dr,9,36,s+q,0.2,108)
            note(dr,9,42,s+q+0.5,0.1,70)             # offbeat hat
            note(dr,9,70,s+q+0.25,0.1,40); note(dr,9,70,s+q+0.75,0.1,48)  # shaker
        note(dr,9,39,s+1,0.2,82); note(dr,9,39,s+3,0.2,86)   # clap
        if 5<=b<10: note(dr,9,46,s+3.5,0.3,60)
    if b==3: note(dr,9,49,s,2,90)   # crash on drop
    if b==BARS-1: note(dr,9,36,s,0.3,110); note(dr,9,49,s,3,95)
    if b==2:  # snare roll build
        for i in range(8): note(dr,9,38,s+2+i*0.25,0.1,40+i*8)
# vibes motif (bars 4-7, 10-13), elegant 2-bar phrase answered
motif=[(0,76,1),(1,74,0.5),(1.5,72,0.5),(2,74,1.5),(4,71,1),(5,72,0.5),(5.5,74,0.5),(6,76,2)]
motif2=[(0,79,1),(1,77,0.5),(1.5,76,0.5),(2,74,1.5),(4,72,1),(5,74,0.5),(5.5,71,0.5),(6,69,2)]
for start in (20,28):
    for off,n,d in (motif if start==20 else motif2):
        note(bell,3,n,start+off,d,70)
for key,(tr,lst) in ev.items():
    lst.sort(key=lambda x:(x[0],0 if x[1].type=='note_off' else 1))
    last=0
    for t,m in lst:
        tr.append(m.copy(time=t-last)); last=t
mid.save(out)
print("len sec", BARS*4*60/BPM)
