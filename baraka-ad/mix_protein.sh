#!/bin/bash
# Mixes factory sound from the source clips under music_protein.wav -> final_audio_protein.wav
set -e
F="afade=t=in:d=0.3,afade=t=out:st=%s:d=0.4,volume=0.32"
ffmpeg -v error -y -i music_protein.wav -i media/src/production.mov -i media/src/packaging.mov -filter_complex "\
[1:a]atrim=0.3:3.8,asetpts=N/SR/TB,aresample=48000,aformat=channel_layouts=stereo,$(printf "$F" 3.1),adelay=5500|5500[a];\
[1:a]atrim=4.6:6.3,asetpts=N/SR/TB,aresample=48000,aformat=channel_layouts=stereo,$(printf "$F" 1.3),adelay=13700|13700[b];\
[2:a]atrim=0:3.6,asetpts=N/SR/TB,aresample=48000,aformat=channel_layouts=stereo,$(printf "$F" 3.2),adelay=35600|35600[c];\
[0:a]volume='if(between(t,5.5,9)+between(t,13.7,15.4)+between(t,35.6,39.2),0.7,1)':eval=frame[m];\
[m][a][b][c]amix=inputs=4:normalize=0:duration=first,alimiter=limit=0.9[out]" -map "[out]" -ar 48000 final_audio_protein.wav
