#!/bin/bash
# Drop false start (2.3-3.4s) and pauses >0.3s from the voiceover.
cd "$(dirname "$0")/build"
ffmpeg -v error -y -i /root/.claude/uploads/a3ce244f-5cbf-5b08-a1a4-9f040ba02dd0/735b294b-___.m4a -filter_complex "\
[0]atrim=3.72:14.22,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=10.47:d=0.03[b];\
[0]atrim=14.45:16.76,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=2.28:d=0.03[c];\
[0]atrim=16.90:20.45,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=3.45:d=0.1[d];\
[b][c][d]concat=n=3:v=0:a=1,aresample=48000[o]" -map "[o]" -ac 1 voice_cut.wav
