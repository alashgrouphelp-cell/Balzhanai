# Video 4 (KZ) base cut: model clips (own audio) + voice-over over accounting b-roll
S=/tmp/claude-0/s/123153619159/scratchpad
cd $S/uac4
Z() { python3 -c "
z=$4;fy=$5;w=round(1080/z/2)*2;h=round(1920/z/2)*2;x=(1080-w)//2;y=int(fy-fy/z)
print(f'[$1:v]trim=$2:$3,setpts=PTS-STARTPTS,crop={w}:{h}:{x}:{y},scale=1080:1920,setsar=1,format=yuv420p[$6];',end='')"; }
# b-roll: gentle sideways drift (differs from v2 push-in / v3 pull-out)
K() { echo "[$1:v]trim=$2:$3,setpts=PTS-STARTPTS$5,scale=1188:2112,crop=1080:1920:'54+40*sin(t*0.9)':96,setsar=1,format=yuv420p[$4];"; }
A() { echo "[$1:a]atrim=$2:$3,asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.02,afade=t=out:st=$(echo "$3-$2-0.03"|bc):d=0.03$5[$4];"; }
F=""
# inputs: 0 b orig(audio),1 c vo,2 a orig,3 px b,4 px a,5 b1,6 b2,7 b3,8 b4
F+=$(Z 3 2.55 5.66 1.0 620 v1)
F+=$(Z 3 5.95 8.74 1.0 620 v2)
F+=$(Z 3 8.74 10.84 1.25 620 v3)
F+=$(Z 3 10.84 12.70 1.0 620 v4)
F+=$(K 3 0.00 1.44 r1)
F+=$(K 7 0.20 2.66 r2 ",hflip")
F+=$(K 8 1.00 2.88 r3)
F+=$(K 6 0.30 2.76 r4)
F+=$(K 5 0.60 2.71 r5 ",hflip")
F+=$(Z 4 0.95 3.10 1.35 560 w1)
F+="[4:v]trim=3.05:3.09,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=2.5,setsar=1,format=yuv420p[w2];"
F+="[v1][v2][v3][v4][r1][r2][r3][r4][r5][w1][w2]concat=n=11:v=1:a=0,fps=30[vout];"
F+=$(A 0 2.55 5.66 a1)
F+=$(A 0 5.95 12.70 a2)
F+=$(A 1 1.88 7.66 a3 ",volume=1dB")
F+=$(A 1 8.05 12.62 a4 ",volume=1dB")
F+=$(A 2 0.95 3.10 a5 ",volume=1dB")
F+="anullsrc=r=48000:cl=mono,atrim=0:2.5[a6];"
F+="[a1][a2][a3][a4][a5][a6]concat=n=6:v=0:a=1,pan=stereo|c0=c0|c1=c0[aout]"
ffmpeg -v error -y -i dl/b.mov -i dl/c.mov -i dl/a.mov -i px/b.mp4 -i px/a.mp4 \
 -i $S/uac/px/b1.mp4 -i $S/uac/px/b2.mp4 -i $S/uac/px/b3.mp4 -i $S/uac/px/b4.mp4 \
 -filter_complex "$F" -map "[vout]" -map "[aout]" -c:v libx264 -crf 17 -preset fast -c:a aac -b:a 192k -ar 48000 base.mp4
