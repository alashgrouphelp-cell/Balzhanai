#!/bin/bash
# New voiceover (S3-S5 part): drop "ыы" (18.78-19.38) and long pauses/"мм" (10.10-10.28, 15.88-16.92, 19.92-20.18).
cd "$(dirname "$0")/build"
ffmpeg -v error -y -i /root/.claude/uploads/a3ce244f-5cbf-5b08-a1a4-9f040ba02dd0/917c8992-f536c86b-3304-4ea8-a238-d3a5b6ce607c.mov -filter_complex "\
[0:a]pan=mono|c0=c0,aresample=48000,asplit=5[i1][i2][i3][i4][i5];\
[i1]atrim=5.55:10.10,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=4.52:d=0.03[a];\
[i2]atrim=10.28:15.88,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=5.57:d=0.03,apad=pad_dur=0.12[b];\
[i3]atrim=16.92:18.78,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=1.83:d=0.03[c];\
[i4]atrim=19.38:19.92,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=0.51:d=0.03[d];\
[i5]atrim=20.18:22.50,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=2.2:d=0.1[e];\
[a][b][c][d][e]concat=n=5:v=0:a=1[o]" -map "[o]" voice_cut.wav
