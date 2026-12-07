#!/bin/bash
# New voiceover (S3-S5 part): keep word tails (+0.1s pads); 18.8-19.4 is the drawn end of "плиталарының", kept and long pauses/"мм" (10.10-10.28, 15.88-16.92, 19.92-20.18).
cd "$(dirname "$0")/build"
ffmpeg -v error -y -i /root/.claude/uploads/a3ce244f-5cbf-5b08-a1a4-9f040ba02dd0/917c8992-f536c86b-3304-4ea8-a238-d3a5b6ce607c.mov -filter_complex "\
[0:a]pan=mono|c0=c0,aresample=48000,asplit=4[i1][i2][i3][i5];\
[i1]atrim=5.50:10.18,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=4.63:d=0.03[a];\
[i2]atrim=10.25:15.98,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=5.68:d=0.03,apad=pad_dur=0.12[b];\
[i3]atrim=16.90:20.02,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=3.07:d=0.05[c];\
[i5]atrim=20.15:22.60,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=2.3:d=0.1[e];\
[a][b][c][e]concat=n=4:v=0:a=1[o]" -map "[o]" voice_cut.wav
