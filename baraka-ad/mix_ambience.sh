#!/bin/bash
# Mixes factory sound from the source clips under music.wav -> final_audio.wav
set -e
F="afade=t=in:d=0.3,afade=t=out:st=%s:d=0.4,volume=0.32"
ffmpeg -v error -y -i music.wav -i media/src/production.mov -i media/src/packaging.mov -filter_complex "\
[1:a]atrim=0.3:4.5,asetpts=N/SR/TB,aresample=48000,aformat=channel_layouts=stereo,$(printf "$F" 3.8),adelay=4200|4200[a];\
[1:a]atrim=8.0:11.6,asetpts=N/SR/TB,aresample=48000,aformat=channel_layouts=stereo,$(printf "$F" 3.2),adelay=8400|8400[b];\
[2:a]atrim=0:3.6,asetpts=N/SR/TB,aresample=48000,aformat=channel_layouts=stereo,$(printf "$F" 3.2),adelay=19600|19600[c];\
[0:a]volume='if(between(t,4.2,12)+between(t,19.6,23.2),0.7,1)':eval=frame[m];\
[m][a][b][c]amix=inputs=4:normalize=0:duration=first,alimiter=limit=0.9[out]" -map "[out]" -ar 48000 final_audio.wav
