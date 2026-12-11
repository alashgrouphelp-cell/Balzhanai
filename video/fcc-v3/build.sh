#!/bin/bash
# Jump-cut the interview by build/cuts.json, grade, freeze the last frame for the outro; mix audio with music.
set -e; cd "$(dirname "$0")"
SRC=/tmp/claude-0/s/883168474685/scratchpad/dl3/v.mov; U=/root/.claude/uploads/a3ce244f-5cbf-5b08-a1a4-9f040ba02dd0
python3 - > build/fc.txt <<'PY'
import json;c=json.load(open('build/cuts.json'));k=c['keep'];f=[]
for i,(a,b) in enumerate(k):
    f.append(f"[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={b-a-0.03:.3f}:d=0.03[a{i}]")
n=len(k);f.append(''.join(f"[v{i}][a{i}]" for i in range(n))+f"concat=n={n}:v=1:a=1[cv][ca]")
f.append("[cv]fps=30,eq=contrast=1.1:saturation=1.22:brightness=0.005,colorbalance=rs=0.02:bs=-0.02,vignette=PI/5,tpad=stop_mode=clone:stop_duration=3.2,format=yuv420p[v]")
print(';'.join(f))
PY
ffmpeg -v error -y -i $SRC -filter_complex_script build/fc.txt -map "[v]" -c:v libx264 -crf 17 -preset fast build/main.mp4 -map "[ca]" -ac 1 -ar 48000 build/speech_raw.wav
DUR=$(python3 -c "import json;print(json.load(open('build/cuts.json'))['dur'])")
ffmpeg -v error -y -i build/speech_raw.wav -af "highpass=f=110,lowpass=f=9000,afftdn=nr=18:nf=-38:tn=1,anlmdn=s=0.0008:p=0.002:r=0.006,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.2:g=3,agate=threshold=0.012:ratio=3:attack=5:release=180,loudnorm=I=-17:TP=-3,aresample=48000" -ac 1 build/st_sp.wav
ffmpeg -v error -y -ss 80 -i $U/bae2275d-v1c044g50000d57b7mvog65rqqk2gir0.mov -t $DUR -vn -af "pan=mono|c0=c0,aresample=48000,afade=t=in:d=0.5,afade=t=out:st=$(python3 -c "print($DUR-1.8)"):d=1.8" -ac 1 build/music.wav
ffmpeg -v error -y -i build/st_sp.wav -i build/music.wav -filter_complex "[0]apad=whole_dur=$DUR,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,volume=1.6,asplit=2[va][vb];[1]volume=0.22[m];[m][vb]sidechaincompress=threshold=0.03:ratio=8:attack=10:release=350[md];[va][md]amix=inputs=2:normalize=0:duration=longest,atrim=0:$DUR[o]" -map "[o]" -ac 1 build/pre.wav
ffmpeg -v error -y -i build/pre.wav -af "loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000" -ac 2 build/mix.wav
python3 broll.py
for f in base.mp4 mix.wav; do echo $f $(ffprobe -v error -show_entries format=duration -of csv=p=0 build/$f); done
