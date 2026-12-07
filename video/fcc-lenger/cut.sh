#!/bin/bash
# Cut each shot to 1080x1920@30, light grade, then concat.
set -e
SRC=/tmp/claude-0/s/883168474685/all
U=/root/.claude/uploads/a3ce244f-5cbf-5b08-a1a4-9f040ba02dd0
ln -sf $U/d2cef772-IMG_2788.mov $SRC/IMG_2788.mov; ln -sf $U/2ebd9681-IMG_2789.mov $SRC/IMG_2789.mov; ln -sf $U/163cd83b-IMG_2785.mov $SRC/IMG_2785.mov
cd "$(dirname "$0")/build"; rm -f list.txt; i=0
while read s e f off; do
  d=$(python3 -c "print(round($e-$s,3))"); n=$(printf "s%02d.mp4" $i)
  ffmpeg -v error -y -nostdin -ss $off -i $SRC/$f -t $d -an -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,eq=contrast=1.14:saturation=1.28:brightness=0.005:gamma_b=0.97,colorbalance=rs=0.03:bs=-0.03:rh=-0.02:bh=0.03,vignette=PI/5" -c:v libx264 -crf 16 -preset fast -pix_fmt yuv420p $n
  echo "file '$n'" >> list.txt; i=$((i+1))
done < ../shots.txt
ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy base.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 base.mp4
