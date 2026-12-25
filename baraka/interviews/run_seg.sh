#!/bin/bash
# bash run_seg.sh <id> <src.mp4> : like run.sh, but subtitles come from <id>/segs.json (translation), no transcription
set -e;B=$(cd $(dirname $0);pwd);ID=$1;SRC=$2;W=${W:-/tmp/claude-0/s/123072612281/scratchpad/iv};PY=${PY:-/tmp/claude-0/s/123072612281/scratchpad/rv/bin/python}
T=$W/$ID;mkdir -p $T $B/out;cd $B/$ID
ffmpeg -loglevel error -y -i $SRC -ac 1 -ar 16000 $T/a.wav
$PY $B/autocut.py $T/a.wav ranges.json > keep.json
python3 $B/build_base.py $T/base.mov $SRC keep.json
python3 $B/make_subs_seg.py segs.json keep.json subs.json
python3 $B/make_overlay.py cfg.json subs.json $T/overlay.html
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $T/base.mov)
rm -rf $T/ov;node $B/render_overlay.js $T/ov $DUR 30 $T/overlay.html
ffmpeg -loglevel error -y -i $T/base.mov -framerate 30 -i $T/ov/o_%04d.png -filter_complex "[1:v]format=rgba[o];[0:v][o]overlay=0:0:eof_action=pass,format=yuv420p[v]" -map "[v]" -map 0:a -c:v libx264 -preset medium -crf 18 -tune film -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest $B/out/$ID.mp4
echo done $ID $DUR
