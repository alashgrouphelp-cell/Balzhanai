set -e
W=/tmp/claude-0/-home-user-Balzhanai/1c67eb4b-1dcd-5646-93c8-d0e7ea02736e/scratchpad/edit; D=$W/../drive; M=$W/../music
cd /tmp && node $W/render_ov.js $W/overlay.html $W/overlay.mov | tail -1; cd $W
ffmpeg -nostdin -v error -y -i $D/IMG_1352.MOV -i $D/IMG_1363.MOV -i $M/music30.wav -i base.mp4 -i overlay.mov -filter_complex "
[0:a]atrim=0:6.40,asetpts=PTS-STARTPTS,highpass=f=90,afftdn=nf=-25,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,loudnorm=I=-16:TP=-2,afade=t=out:st=6.25:d=0.15,aresample=48000[s1];
[1:a]atrim=0:6.35,asetpts=PTS-STARTPTS,highpass=f=90,afftdn=nf=-25,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,loudnorm=I=-16:TP=-2,afade=t=out:st=6.2:d=0.15,aresample=48000,adelay=21433|21433[s2];
[2:a]volume='if(lt(t,6.30),0.22, if(lt(t,6.43),0.22+0.78*(t-6.30)/0.13, if(lt(t,21.30),1, if(lt(t,21.45),1-0.78*(t-21.30)/0.15, if(lt(t,27.80),0.22, if(lt(t,27.95),0.22+0.78*(t-27.80)/0.15,1))))))':eval=frame[m];
[s1][s2][m]amix=inputs=3:normalize=0:duration=longest,atrim=0:30,loudnorm=I=-14:TP=-1.5:LRA=11,volume=2dB,alimiter=limit=0.84:level=false,aresample=48000[a];
[3:v]tpad=stop_mode=clone:stop_duration=3[bv];[bv][4:v]overlay=format=auto,trim=end_frame=900,format=yuv420p[v]" \
 -map "[v]" -map "[a]" -c:v libx264 -preset slow -crf 17 -profile:v high -pix_fmt yuv420p -r 30 -c:a aac -b:a 256k -ar 48000 -movflags +faststart tasti_tiles_30s.mp4
ffprobe -v error -show_entries format=duration,size -of compact tasti_tiles_30s.mp4
ffmpeg -nostdin -i tasti_tiles_30s.mp4 -af "loudnorm=I=-14:TP=-1.5:print_format=summary" -vn -f null - 2>&1 | grep -E "Input (Integrated|True)"
for t in 23.0 29.9; do ffmpeg -v error -y -ss $t -i tasti_tiles_30s.mp4 -frames:v 1 -vf scale=360:-1 e_$t.jpg; done; ffmpeg -v error -y -i e_23.0.jpg -i e_29.9.jpg -filter_complex hstack e.jpg
