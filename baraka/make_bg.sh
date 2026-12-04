#!/bin/bash
# Builds bg.mp4: source.mov 0-14s + store montage + blank tail for the end card.
# U = folder with the original store clips (IMG_*.mov)
U=${U:-.}; mkdir -p clips
seg(){ ffmpeg -v error -y -ss $2 -i "$1" -t $3 -an -vf "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,setsar=1,format=yuv420p" -c:v libx264 -crf 14 -preset fast clips/$4.mp4; }
seg source.mov 0 14.0 s0
seg $U/*IMG_1925.mov 0.5 1.0 s1
seg $U/*IMG_1960.mov 0.3 0.8 s2
seg $U/*IMG_3842.mov 0.8 0.8 s3
seg $U/*IMG_1956.mov 0.6 0.8 s4
seg $U/*IMG_3854.mov 0.2 1.2 s5
seg $U/*IMG_3853.mov 0.3 1.2 s6
ffmpeg -v error -y -f lavfi -i color=c=0x1C2B63:s=1080x1920:r=30 -t 3.4 -pix_fmt yuv420p -c:v libx264 clips/s7.mp4
for i in 0 1 2 3 4 5 6 7; do echo "file 's$i.mp4'"; done > clips/list.txt
ffmpeg -v error -y -f concat -i clips/list.txt -c:v libx264 -crf 14 -preset fast bg.mp4
# then: node render.js baraka_v1.mp4
