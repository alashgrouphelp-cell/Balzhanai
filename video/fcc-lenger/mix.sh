#!/bin/bash
# Speech: presenter on camera (IMG_2785, S1) @0 + voiceover S2-S5 (pauses/"мм" cut) @8.25. Music ducked under speech; -14 LUFS.
cd "$(dirname "$0")/build"
U=/root/.claude/uploads/a3ce244f-5cbf-5b08-a1a4-9f040ba02dd0
ffmpeg -v error -y -i $U/163cd83b-IMG_2785.mov -i voice_cut.wav -i music.wav -filter_complex "\
[0:a]atrim=0:5.5,asetpts=PTS-STARTPTS,aresample=48000,pan=mono|c0=c0,afade=t=out:st=5.35:d=0.15,highpass=f=90,loudnorm=I=-20:TP=-3[cam];\
[1:a]aresample=48000,highpass=f=80,loudnorm=I=-20:TP=-3,adelay=8250[vo];\
[cam][vo]amix=inputs=2:normalize=0,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,apad=whole_dur=33.31,volume=1.6,asplit=3[va][vb][vs];[vs]asetpts=PTS-STARTPTS[spk];\
[2]volume=1.0[m];[m][vb]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[md];\
[va][md]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[o]" -map "[o]" -ac 2 -t 33.31 mix.wav -map "[spk]" -ac 1 -t 33.31 speech.wav
