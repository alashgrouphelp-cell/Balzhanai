cd /tmp/claude-0/s/123153619159/scratchpad/uac
U=/root/.claude/uploads/ed69123a-33fe-5686-8626-960d2913c385
V() { echo "[$1:v]trim=$2:$3,setpts=PTS-STARTPTS,setsar=1,format=yuv420p[$4];"; }
Z() { python3 -c "
z=$4;fy=$5;w=round(1080/z/2)*2;h=round(1920/z/2)*2;x=(1080-w)//2;y=int(fy-fy/z)
print(f'[$1:v]trim=$2:$3,setpts=PTS-STARTPTS,crop={w}:{h}:{x}:{y},scale=1080:1920,setsar=1,format=yuv420p[$6];',end='')"; }
F=""
F+=$(Z 8 1.00 2.70 1.0 600 v1a)
F+=$(Z 8 2.70 4.33 1.2 600 v1b)
F+=$(Z 9 0.95 2.87 1.0 700 v2a)
F+=$(Z 9 2.87 4.72 1.22 700 v2b)
F+=$(Z 9 4.72 6.22 1.0 700 v2c)
F+=$(V 4 0.50 1.85 r1)
F+=$(V 5 0.50 1.80 r2)
F+=$(V 3 0.30 1.15 r3)
F+=$(V 6 0.50 2.70 r4)
# 2x2 grid 1.20s
F+="[3:v]trim=1.5:2.7,setpts=PTS-STARTPTS,scale=540:960[g1];[4:v]trim=2.0:3.2,setpts=PTS-STARTPTS,scale=540:960[g2];[5:v]trim=2.0:3.2,setpts=PTS-STARTPTS,scale=540:960[g3];[6:v]trim=3.0:4.2,setpts=PTS-STARTPTS,scale=540:960[g4];[g1][g2][g3][g4]xstack=inputs=4:layout=0_0|w0_0|0_h0|w0_h0,setsar=1,format=yuv420p[r5];"
F+=$(V 4 2.60 5.10 r6)
F+=$(V 5 2.90 4.00 r7)
F+=$(V 6 3.30 4.55 r8)
F+=$(Z 10 1.55 3.85 1.0 600 v3a)
F+=$(Z 10 3.85 5.76 1.2 600 v3b)
F+="[10:v]trim=5.70:5.74,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=2.5,setsar=1,format=yuv420p[v4];"
F+="[v1a][v1b][v2a][v2b][v2c][r1][r2][r3][r4][r5][r6][r7][r8][v3a][v3b][v4]concat=n=16:v=1:a=0,fps=30[vout];"
A() { echo "[$1:a]atrim=$2:$3,asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.02,afade=t=out:st=$(echo "$3-$2-0.03"|bc):d=0.03$5[$4];"; }
F+=$(A 0 1.00 4.33 a1)
F+=$(A 1 0.95 6.22 a2)
F+=$(A 7 3.10 8.68 a3 ",volume=1.5dB")
F+=$(A 7 8.88 10.20 a4 ",volume=1.5dB")
F+=$(A 7 10.40 15.25 a5 ",volume=1.5dB")
F+=$(A 2 1.55 5.76 a6)
F+="anullsrc=r=48000:cl=mono,atrim=0:2.5[a7];"
F+="[a1][a2][a3][a4][a5][a6][a7]concat=n=7:v=0:a=1,pan=stereo|c0=c0|c1=c0[aout]"
ffmpeg -v error -y -i $U/8767f5ba-IMG_1777.mov -i $U/0cd68bfb-IMG_1778.mov -i $U/1a81c1d8-IMG_1780.mov \
 -i px/b1.mp4 -i px/b2.mp4 -i px/b3.mp4 -i px/b4.mp4 -i dl/voice.mov -i px/c1.mp4 -i px/c2.mp4 -i px/c3.mp4 \
 -filter_complex "$F" -map "[vout]" -map "[aout]" -s 1080x1920 -c:v libx264 -crf 17 -preset fast -c:a aac -b:a 192k -ar 48000 base.mp4
