ffmpeg -nostdin -v error -y -i /tmp/claude-0/-home-user-Balzhanai/1c67eb4b-1dcd-5646-93c8-d0e7ea02736e/scratchpad/edit/../drive/IMG_1352.MOV -i /tmp/claude-0/-home-user-Balzhanai/1c67eb4b-1dcd-5646-93c8-d0e7ea02736e/scratchpad/edit/../drive/IMG_1365.MOV -i /tmp/claude-0/-home-user-Balzhanai/1c67eb4b-1dcd-5646-93c8-d0e7ea02736e/scratchpad/edit/../drive/IMG_1363.MOV -filter_complex "
[0:a]atrim=0.95:6.35,asetpts=PTS-STARTPTS,highpass=f=100,anlmdn=s=3,afftdn=nr=20:nf=-50,equalizer=f=3500:t=q:w=1.5:g=2,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,loudnorm=I=-15:TP=-2,aresample=48000,afade=t=out:st=5.3:d=0.1[s1];
[1:a]asplit=4[a1][a2][a3][a4];
[a1]atrim=2.383:11.20,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=8.767:d=0.05[p1];
[a2]atrim=16.48:18.42,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=1.90:d=0.04[q1];
[a3]atrim=18.68:22.22,asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st=3.50:d=0.04[q2];
[a4]atrim=25.02:25.98,asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st=0.90:d=0.06[q3];
[q1][q2][q3]concat=n=3:v=0:a=1[p2];
[p1]highpass=f=100,anlmdn=s=3,afftdn=nr=20:nf=-50,equalizer=f=3500:t=q:w=1.5:g=2,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,loudnorm=I=-15:TP=-2,aresample=48000[s2];[p2]highpass=f=100,anlmdn=s=3,afftdn=nr=20:nf=-50,equalizer=f=3500:t=q:w=1.5:g=2,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,loudnorm=I=-15:TP=-2,aresample=48000[s3];
[2:a]atrim=0.89:5.90,asetpts=PTS-STARTPTS,highpass=f=100,anlmdn=s=3,afftdn=nr=20:nf=-50,equalizer=f=3500:t=q:w=1.5:g=2,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,loudnorm=I=-15:TP=-2,aresample=48000,volume=1.5dB,afade=t=out:st=4.91:d=0.1[s4];
[s2]adelay=5600|5600[d2];[s3]adelay=14637|14637[d3];[s4]adelay=21327|21327[d4];
anullsrc=r=48000:cl=stereo,atrim=0:30[sil];
[s1][d2][d3][d4][sil]amix=inputs=5:normalize=0:duration=longest[v]" -map "[v]" -t 30 -c:a pcm_s16le voice5_raw.wav
