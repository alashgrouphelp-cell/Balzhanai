#!/bin/bash
# Voiceover cut (pauses >0.3 s removed, first sentence dropped: the presenter says it on camera),
# levelled speech stems, music (user's track) ducked under speech, master -14 LUFS.
cd "$(dirname "$0")/build"; U=/root/.claude/uploads/a3ce244f-5cbf-5b08-a1a4-9f040ba02dd0; DUR=37.1
ffmpeg -v error -y -i $U/9e0382e2-a267efed-3804-4a27-aadc-52ce030f4f01.mov -filter_complex "[0:a]pan=mono|c0=c0,aresample=48000,asplit=5[i1][i2][i3][i4][i5];\
[i1]atrim=2.38:9.45,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=7.02:d=0.05[a];\
[i2]atrim=9.98:14.35,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=4.32:d=0.05[b];\
[i3]atrim=14.65:18.25,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=3.55:d=0.05[c];\
[i4]atrim=18.50:19.45,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=0.90:d=0.05[d];\
[i5]atrim=19.98:28.35,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=8.2:d=0.17[e];\
[a][b][c][d][e]concat=n=5:v=0:a=1,highpass=f=80,loudnorm=I=-18:TP=-3,aresample=48000" -ac 1 st_vo.wav
ffmpeg -v error -y -i $U/7386b2a8-IMG_2794.mov -af "atrim=0:6.1,asetpts=PTS-STARTPTS,pan=mono|c0=c0,highpass=f=90,loudnorm=I=-18:TP=-3,aresample=48000,afade=t=out:st=5.95:d=0.15" -ac 1 st_cam.wav
ffmpeg -v error -y -i $U/c23e0aa9-IMG_2797.mov -af "atrim=0:3.9,asetpts=PTS-STARTPTS,pan=mono|c0=c0,highpass=f=90,loudnorm=I=-18:TP=-3,aresample=48000,afade=t=out:st=3.7:d=0.2" -ac 1 st_out.wav
ffmpeg -v error -y -ss 40 -i $U/bae2275d-v1c044g50000d57b7mvog65rqqk2gir0.mov -t $DUR -vn -af "pan=mono|c0=c0,aresample=48000,afade=t=in:d=0.3,afade=t=out:st=35.6:d=1.5" -ac 1 music.wav
ffmpeg -v error -y -i st_cam.wav -i st_vo.wav -i st_out.wav -i music.wav -filter_complex "\
[1]adelay=8600[vo];[2]adelay=33100[out];\
[0][vo][out]amix=inputs=3:normalize=0:duration=longest,apad=whole_dur=$DUR,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,volume=1.6,asplit=3[va][vb][vs];[vs]anull[spk];\
[3]volume=0.4[m];[m][vb]sidechaincompress=threshold=0.02:ratio=10:attack=10:release=300[md];\
[va][md]amix=inputs=2:normalize=0:duration=longest,atrim=0:$DUR[pre]" -map "[pre]" -ac 1 -t $DUR pre.wav -map "[spk]" -ac 1 -t $DUR speech.wav
ffmpeg -v error -y -i pre.wav -af "loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000" -ac 2 mix.wav
ffprobe -v error -show_entries format=duration -of csv=p=0 mix.wav
