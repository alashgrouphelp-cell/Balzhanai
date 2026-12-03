import mido, sys
BPM=112.53; TPB=480; out=sys.argv[1]
mid=mido.MidiFile(ticks_per_beat=TPB)
mid.tracks.append(mido.MidiTrack()); mid.tracks[0].append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(BPM)))
ev={}
def track(ch,prog):
    t=mido.MidiTrack(); mid.tracks.append(t)
    if ch!=9: t.append(mido.Message('program_change',channel=ch,program=prog))
    ev[ch]=(t,[]); return ch
def note(ch,n,s,d,v): ev[ch][1].extend([(int(s*TPB),mido.Message('note_on',channel=ch,note=n,velocity=v)),(int((s+d)*TPB),mido.Message('note_off',channel=ch,note=n,velocity=0))])
def cc(ch,c,v): ev[ch][1].append((0,mido.Message('control_change',channel=ch,control=c,value=v)))
K,P,B,D,S=track(0,4),track(1,89),track(2,38),track(9,0),track(4,49)
for ch,vol,rev,pan in [(K,92,70,58),(P,70,100,64),(B,100,20,64),(D,98,30,64),(S,62,110,50)]:
    cc(ch,7,vol);cc(ch,91,rev);cc(ch,10,pan)
prog=[([53,57,60,64,67],41),([55,59,62,64,69],43),([52,55,59,62,67],40),([57,60,64,67,71],45)]
# chord segments (start beat, length): intro 0-10, groove 10-41, light 41-51, final 51
segs=[(0,5),(5,5)]+[(10+4*k,4) for k in range(7)]+[(38,2),(40,5),(45,5),(50,7)]
for i,(s,L) in enumerate(segs):
    notes,root=prog[i%4]; sec='intro' if s<10 else 'groove' if s<40 else 'light' if s<50 else 'final'
    if sec=='final': notes,root=prog[0]
    for n in notes[:4]: note(P,n-12 if n>60 else n,s,L,54 if sec=='intro' else 60)
    if sec=='groove': 
        for n in notes[1:4]: note(S,n,s,L,46)
    if sec=='final':
        for n in notes: note(K,n,s,5,78)
        note(B,root,s,4,100); note(D,36,s,0.3,112); note(D,49,s,4,96); continue
    # rhodes
    if sec=='intro': 
        for n in notes: note(K,n,s,L,60)
    else:
        for q in range(0,L,4) if L>=4 else [0]:
            for p in [0,1.5,2.5,3.5]:
                if q+p<L:
                    for n in notes: note(K,n,s+q+p,0.45,62 if p else 74 if sec=='groove' else 60)
    if sec in('groove','light'):
        for p,o,d in [(0,0,0.7),(1.5,0,0.35),(2,12,0.3),(2.75,0,0.5),(3.5,7,0.4)]:
            for q in range(0,L,4):
                if q+p<L: note(B,root+o,s+q+p,d,(96 if p==0 else 80) if sec=='groove' else 64)
    for bt in range(L):
        t=s+bt
        if sec=='groove':
            note(D,36,t,0.2,108)
            if (t-10)%2==1: note(D,39,t,0.2,84)
            if (t-10)%4==3: note(D,46,t+0.5,0.3,60)
        if sec in('groove','light'):
            note(D,42,t+0.5,0.1,70 if sec=='groove' else 55)
            note(D,70,t+0.25,0.1,40); note(D,70,t+0.75,0.1,48)
note(D,49,10,2,82)  # crash on drop
for i in range(8): note(D,38,8+i*0.25,0.1,30+i*7)   # small snare build into drop
for i in range(8): note(D,38,48+i*0.25,0.1,28+i*7)  # build into final
for ch,(tr,l) in ev.items():
    l.sort(key=lambda x:(x[0],0 if x[1].type=='note_off' else 1)); last=0
    for t,m in l: tr.append(m.copy(time=t-last)); last=t
mid.save(out)
