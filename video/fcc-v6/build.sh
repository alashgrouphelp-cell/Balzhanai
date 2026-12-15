#!/bin/bash
# Base: denoise, lanczos upscale to 1180 wide, crop 1080x1920 (burned-in caption falls under the navy panel), sharpen, light grade.
ffmpeg -v error -y -i "/root/.claude/uploads/a3ce244f-5cbf-5b08-a1a4-9f040ba02dd0/7e924b73-5fe078ac4c034516a5d54c45b1144a7f.mov" -an \
 -vf "hqdn3d=1.5:1.5:3:3,scale=1180:-2:flags=lanczos,crop=1080:1920:50:0,unsharp=5:5:0.7:5:5:0,eq=contrast=1.05:saturation=1.08,format=yuv420p" \
 -c:v libx264 -preset slow -crf 14 -r 30 build/base.mp4
