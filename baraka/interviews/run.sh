#!/bin/bash
# bash run.sh <id> <src.mp4> : needs <id>/ranges.json, <id>/cfg.json, optional <id>/fixes.json ; work files in $W/<id>
set -e;B=$(cd $(dirname $0);pwd);ID=$1;SRC=$2;W=${W:-/tmp/claude-0/s/123072612281/scratchpad/iv};PY=${PY:-/tmp/claude-0/s/123072612281/scratchpad/rv/bin/python}
T=$W/$ID;mkdir -p $T $B/out;cd $B/$ID
ffmpeg -loglevel error -y -i $SRC -ac 1 -ar 16000 $T/a.wav
$PY $B/autocut.py $T/a.wav ranges.json > keep.json
python3 $B/build_base.py $T/base.mov $SRC keep.json
ffmpeg -loglevel error -y -i $T/base.mov -ac 1 -ar 16000 $T/b16.wav
cmp -s keep.json $T/keep.prev && [ -s $T/bw.json ] || $PY - $T/b16.wav $T/bw.json <<'P'
import sys,json,wave,numpy as np
from faster_whisper import WhisperModel
w=wave.open(sys.argv[1]);a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
m=WhisperModel('large-v3',device='cpu',compute_type='int8')
segs,_=m.transcribe(a,language='ru',word_timestamps=True,beam_size=5,initial_prompt='Baraka Group. Стратегическая сессия.',condition_on_previous_text=False)
json.dump([(round(x.start,2),round(x.end,2),x.word) for s in segs for x in s.words],open(sys.argv[2],'w'),ensure_ascii=False)
P
cp keep.json $T/keep.prev
python3 $B/make_subs.py $T/bw.json subs.json $( [ -f fixes.json ] && echo fixes.json )
python3 $B/make_overlay.py cfg.json subs.json $T/overlay.html
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $T/base.mov)
rm -rf $T/ov;node $B/render_overlay.js $T/ov $DUR 30 $T/overlay.html
ffmpeg -loglevel error -y -i $T/base.mov -framerate 30 -i $T/ov/o_%04d.png -filter_complex "[1:v]format=rgba[o];[0:v][o]overlay=0:0:eof_action=pass,format=yuv420p[v]" -map "[v]" -map 0:a -c:v libx264 -preset medium -crf 18 -tune film -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest $B/out/$ID.mp4
echo done $ID $DUR
