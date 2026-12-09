# Video 3 (RU) base cut: model clips (own audio) + voice-over over accounting b-roll
S=/tmp/claude-0/s/123153619159/scratchpad
U=/root/.claude/uploads/ed69123a-33fe-5686-8626-960d2913c385
cd $S/uac3
Z() { python3 -c "
z=$4;fy=$5;w=round(1080/z/2)*2;h=round(1920/z/2)*2;x=(1080-w)//2;y=int(fy-fy/z)
print(f'[$1:v]trim=$2:$3,setpts=PTS-STARTPTS,crop={w}:{h}:{x}:{y},scale=1080:1920,setsar=1,format=yuv420p[$6];',end='')"; }
# b-roll: slow pull-out (opposite of video 2's push-in), optional mirror
K() { echo "[$1:v]trim=$2:$3,setpts=PTS-STARTPTS$5,scale=w='trunc(1080*(1.12-0.05*t)/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1,format=yuv420p[$4];"; }
A() { echo "[$1:a]atrim=$2:$3,asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.02,afade=t=out:st=$(echo "$3-$2-0.03"|bc):d=0.03$5[$4];"; }
F=""
# inputs: 0 m1 orig,1 m2 orig,2 vo,3 px m1,4 px m2,5 b1,6 b2,7 b3,8 b4
F+=$(Z 3 0.60 3.70 1.0 640 v1)
F+=$(Z 3 3.70 5.00 1.25 640 v2)
F+=$(Z 3 5.00 8.25 1.0 640 v3)
F+=$(K 8 0.20 1.70 r1)
F+=$(K 7 2.40 3.96 r2 ",hflip")
F+=$(K 5 1.00 2.16 r3)
F+=$(K 8 3.90 4.98 r4)
F+=$(K 6 1.20 2.43 r5)
F+=$(K 6 2.60 4.62 r6 ",hflip")
F+=$(K 5 0.30 2.58 r7 ",hflip")
F+=$(Z 4 1.05 3.90 1.0 640 w1)
F+=$(Z 4 4.18 7.35 1.25 640 w2)
F+="[4:v]trim=7.30:7.34,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=2.5,setsar=1,format=yuv420p[w3];"
F+="[v1][v2][v3][r1][r2][r3][r4][r5][r6][r7][w1][w2][w3]concat=n=13:v=1:a=0,fps=30[vout];"
F+=$(A 0 0.60 8.25 a1)
F+=$(A 2 1.00 6.20 a2 ",volume=1dB")
F+=$(A 2 6.43 7.76 a3 ",volume=1dB")
F+=$(A 2 8.00 12.30 a4 ",volume=1dB")
F+=$(A 1 1.05 3.90 a5 ",volume=1.5dB")
F+=$(A 1 4.18 7.35 a6 ",volume=1.5dB")
F+="anullsrc=r=48000:cl=mono,atrim=0:2.5[a7];"
F+="[a1][a2][a3][a4][a5][a6][a7]concat=n=7:v=0:a=1,pan=stereo|c0=c0|c1=c0[aout]"
ffmpeg -v error -y -i $U/4e312af1-IMG_1791.mov -i $U/09228006-IMG_1793.mov -i dl/vo.mov -i px/m1.mp4 -i px/m2.mp4 \
 -i $S/uac/px/b1.mp4 -i $S/uac/px/b2.mp4 -i $S/uac/px/b3.mp4 -i $S/uac/px/b4.mp4 \
 -filter_complex "$F" -map "[vout]" -map "[aout]" -c:v libx264 -crf 17 -preset fast -c:a aac -b:a 192k -ar 48000 base.mp4
