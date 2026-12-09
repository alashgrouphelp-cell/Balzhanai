# Video 2 base cut: model clips (own audio) + voice-over over accounting b-roll
S=/tmp/claude-0/s/123153619159/scratchpad
U=/root/.claude/uploads/ed69123a-33fe-5686-8626-960d2913c385
cd $S/uac2
Z() { python3 -c "
z=$4;fy=$5;w=round(1080/z/2)*2;h=round(1920/z/2)*2;x=(1080-w)//2;y=int(fy-fy/z)
print(f'[$1:v]trim=$2:$3,setpts=PTS-STARTPTS,crop={w}:{h}:{x}:{y},scale=1080:1920,setsar=1,format=yuv420p[$6];',end='')"; }
# b-roll: slow push-in (Ken Burns)
K() { echo "[$1:v]trim=$2:$3,setpts=PTS-STARTPTS,scale=w='trunc(1080*(1.02+0.06*t)/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1,format=yuv420p[$6];"; }
A() { echo "[$1:a]atrim=$2:$3,asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.02,afade=t=out:st=$(echo "$3-$2-0.03"|bc):d=0.03$5[$4];"; }
F=""
# inputs: 0 m1 orig,1 m2 orig,2 vo,3 px m1,4 px m2,5 b1,6 b2,7 b3,8 b4
F+=$(Z 3 0.90 3.70 1.0 640 v1)
F+=$(Z 3 3.92 5.48 1.0 640 v2)
F+=$(Z 3 5.48 7.54 1.3 640 v3)
F+=$(Z 3 7.54 9.75 1.0 640 v4)
F+=$(K 6 3.60 5.14 1.0 960 r1)
F+=$(K 8 4.60 6.20 1.0 960 r2)
F+=$(K 7 0.00 2.12 1.0 960 r3)
F+=$(K 5 2.90 3.54 1.0 960 r4)
F+=$(K 5 0.00 1.08 1.0 960 r5)
F+=$(K 6 0.00 1.12 1.0 960 r6)
F+=$(K 8 2.80 3.62 1.0 960 r7)
F+=$(Z 4 0.85 2.52 1.0 700 w1)
F+=$(Z 4 2.80 4.70 1.3 660 w2)
F+="[4:v]trim=4.60:4.64,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=2.5,setsar=1,format=yuv420p[w3];"
F+="[v1][v2][v3][v4][r1][r2][r3][r4][r5][r6][r7][w1][w2][w3]concat=n=14:v=1:a=0,fps=30[vout];"
F+=$(A 0 0.90 3.70 a1)
F+=$(A 0 3.92 9.75 a2)
F+=$(A 2 1.58 8.56 a3 ",volume=1.5dB")
F+=$(A 2 8.78 10.72 a4 ",volume=1.5dB")
F+=$(A 1 0.85 2.52 a5)
F+=$(A 1 2.80 4.70 a6)
F+="anullsrc=r=48000:cl=mono,atrim=0:2.5[a7];"
F+="[a1][a2][a3][a4][a5][a6][a7]concat=n=7:v=0:a=1,pan=stereo|c0=c0|c1=c0[aout]"
ffmpeg -v error -y -i $U/0b8b755c-IMG_1781.mov -i $U/be00111e-IMG_1784.mov -i dl/vo.mov -i px/m1.mp4 -i px/m2.mp4 \
 -i $S/uac/px/b1.mp4 -i $S/uac/px/b2.mp4 -i $S/uac/px/b3.mp4 -i $S/uac/px/b4.mp4 \
 -filter_complex "$F" -map "[vout]" -map "[aout]" -c:v libx264 -crf 17 -preset fast -c:a aac -b:a 192k -ar 48000 base.mp4
