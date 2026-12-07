#!/bin/bash
# Voice (pauses cut, starts at 3.0s) + procedural music ducked under it; -14 LUFS, TP -1.5
cd "$(dirname "$0")/build"
ffmpeg -v error -y -i voice_cut.wav -i music.wav -filter_complex "\
[0]highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,adelay=3000,apad=whole_dur=24,volume=1.6,asplit[v1][v2];\
[1]volume=1.0[m];[m][v2]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[md];\
[v1][md]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[o]" -map "[o]" -ac 2 -t 24 mix.wav
