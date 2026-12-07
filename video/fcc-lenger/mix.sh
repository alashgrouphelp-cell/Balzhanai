#!/bin/bash
# Speech: presenter IMG_2785 (S1) @0 + voiceover S2-S5 @8.25 + presenter IMG_2788 (slogan) @TL.end.
# Each stem is levelled to its own file first (loudnorm inside a multi-input graph dropped stream tails).
# Music (from the user's clip) ducked under speech; master -14 LUFS.
cd "$(dirname "$0")/build"
U=/root/.claude/uploads/a3ce244f-5cbf-5b08-a1a4-9f040ba02dd0
END=$(python3 -c "import json;print(json.load(open('tl.json'))['end'])")
ffmpeg -v error -y -i $U/163cd83b-IMG_2785.mov -af "atrim=0:5.5,asetpts=PTS-STARTPTS,pan=mono|c0=c0,highpass=f=90,loudnorm=I=-18:TP=-3,aresample=48000,afade=t=out:st=5.35:d=0.15" -ac 1 st_cam.wav
ffmpeg -v error -y -i voice_cut.wav -af "highpass=f=80,loudnorm=I=-18:TP=-3,aresample=48000" -ac 1 st_vo.wav
ffmpeg -v error -y -i $U/d2cef772-IMG_2788.mov -af "atrim=0:4.1,asetpts=PTS-STARTPTS,pan=mono|c0=c0,highpass=f=90,loudnorm=I=-18:TP=-3,aresample=48000,afade=t=out:st=3.95:d=0.15" -ac 1 st_out.wav
ffmpeg -v error -y -i st_cam.wav -i st_vo.wav -i st_out.wav -i music.wav -filter_complex "\
[1]adelay=8250[vo];[2]adelay=$(python3 -c "print(int($END*1000))")[out];\
[0][vo][out]amix=inputs=3:normalize=0:duration=longest,apad=whole_dur=33.31,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,volume=1.6,asplit=3[va][vb][vs];[vs]anull[spk];\
[3]volume=0.55[m];[m][vb]sidechaincompress=threshold=0.02:ratio=10:attack=10:release=300[md];\
[va][md]amix=inputs=2:normalize=0:duration=longest,atrim=0:33.31[pre]" -map "[pre]" -ac 1 -t 33.31 pre.wav -map "[spk]" -ac 1 -t 33.31 speech.wav
ffmpeg -v error -y -i pre.wav -af "loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000" -ac 2 mix.wav
