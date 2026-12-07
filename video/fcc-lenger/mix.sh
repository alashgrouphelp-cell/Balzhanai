#!/bin/bash
# Speech track: presenter on camera (IMG_2785 @0, IMG_2788 @8.25, IMG_2789 @11.7) + new voiceover (fillers/pauses cut) @14.3.
# Music ducked under all speech; -14 LUFS, TP -1.5.
cd "$(dirname "$0")/build"
U=/root/.claude/uploads/a3ce244f-5cbf-5b08-a1a4-9f040ba02dd0
ffmpeg -v error -y -i $U/163cd83b-IMG_2785.mov -i $U/d2cef772-IMG_2788.mov -i $U/2ebd9681-IMG_2789.mov -i voice_cut.wav -i music.wav -filter_complex "\
[0:a]atrim=0.2:5.45,asetpts=PTS-STARTPTS,aresample=48000,pan=mono|c0=c0,afade=t=in:d=0.05,afade=t=out:st=5.15:d=0.1[a0];\
[1:a]atrim=0:3.45,asetpts=PTS-STARTPTS,aresample=48000,pan=mono|c0=c0,afade=t=in:d=0.03,afade=t=out:st=3.4:d=0.05,adelay=8250[a1];\
[2:a]atrim=0.25:2.75,asetpts=PTS-STARTPTS,aresample=48000,pan=mono|c0=c0,afade=t=in:d=0.03,afade=t=out:st=2.4:d=0.1,adelay=11700[a2];\
[3:a]aresample=48000,adelay=14300[a3];\
[a0][a1][a2]amix=inputs=3:normalize=0,highpass=f=90,afftdn=nr=10,loudnorm=I=-20:TP=-3[cam];\
[a3]highpass=f=80,loudnorm=I=-20:TP=-3[vo];\
[cam][vo]amix=inputs=2:normalize=0,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,apad=whole_dur=33.0,volume=1.6,asplit[va][vb];\
[4]volume=1.0[m];[m][vb]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[md];\
[va][md]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[o]" -map "[o]" -ac 2 -t 33.0 mix.wav
