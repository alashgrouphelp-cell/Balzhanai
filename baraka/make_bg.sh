#!/bin/bash
# v2: timeline fitted to the voice-over (voice.wav, trimmed by 0.7s).
# bird 0-12.6 (source 0-14 at 1.11x) | store montage 12.6-20.05 | grab+basket 20.05-23.0 | end card 23.0-29.14
# U = folder with the original store clips (IMG_*.mov)
U=${U:-.}; mkdir -p clips
VF="scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,setsar=1,format=yuv420p"
seg(){ ffmpeg -v error -y -ss $2 -i "$1" -t $3 -an -vf "$VF" -c:v libx264 -crf 14 -preset fast clips/$4.mp4; }
ffmpeg -v error -y -t 14.0 -i source.mov -an -vf "setpts=0.9*PTS,$VF" -c:v libx264 -crf 14 -preset fast clips/v00.mp4
seg $U/*IMG_1925.mov 0.4 1.2  v01
seg $U/*IMG_1960.mov 0.2 1.0  v02
seg $U/*IMG_3842.mov 0.6 1.0  v03
seg $U/*IMG_1956.mov 0.5 1.0  v04
seg $U/*IMG_3848.mov 0.8 1.1  v05
seg $U/*IMG_3845.mov 0.3 0.95 v06
seg $U/*IMG_3844.mov 0.5 1.2  v07
seg $U/*IMG_3854.mov 0.2 1.5  v08
seg $U/*IMG_3853.mov 0.3 1.45 v09
ffmpeg -v error -y -f lavfi -i color=c=0x1C2B63:s=1080x1920:r=30 -t 6.1 -pix_fmt yuv420p -c:v libx264 clips/v10.mp4
# meme: the closing meme of the original reference video (source.mov 19.3s-end), with its own sound
ffmpeg -v error -y -ss 19.3 -i source.mov -t 3.866 -an -vf "$VF" -c:v libx264 -crf 14 -preset fast clips/v11.mp4
for i in 00 01 02 03 04 05 06 07 08 09 10 11; do echo "file 'v$i.mp4'"; done > clips/list.txt
ffmpeg -v error -y -f concat -i clips/list.txt -c:v libx264 -crf 14 -preset fast bg.mp4
# voice: trim leading silence 0.7s, loudness-normalise
ffmpeg -v error -y -ss 0.7 -i voice.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,atrim=0:29.133" voice_n.wav
# meme sound appended after the voice
ffmpeg -v error -y -ss 19.3 -i source.mov -t 3.866 -vn -af "loudnorm=I=-15:TP=-1.5,aresample=48000" -ac 1 meme.wav
ffmpeg -v error -y -i voice_n.wav -i meme.wav -filter_complex "[0:a]apad=whole_dur=29.133[v0];[v0][1:a]concat=n=2:v=0:a=1[a]" -map "[a]" -ar 48000 voice_full.wav
