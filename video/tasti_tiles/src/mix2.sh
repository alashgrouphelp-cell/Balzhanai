ffmpeg -nostdin -v error -y -i /tmp/claude-0/-home-user-Balzhanai/1c67eb4b-1dcd-5646-93c8-d0e7ea02736e/scratchpad/edit/../drive/IMG_1365.MOV -i /tmp/claude-0/-home-user-Balzhanai/1c67eb4b-1dcd-5646-93c8-d0e7ea02736e/scratchpad/edit/../drive/IMG_1363.MOV -i ../music/music3.wav -i ../sfx/sfx2.wav -filter_complex "
[0:a]asplit=2[va][vb];
[va]atrim=1.72:11.25,asetpts=PTS-STARTPTS,highpass=f=90,afftdn=nf=-25,equalizer=f=3500:t=q:w=1.5:g=2,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,loudnorm=I=-15:TP=-2,aresample=48000,afade=t=in:d=0.03,afade=t=out:st=9.4:d=0.13,adelay=750|750[p1];
[vb]atrim=16.40:26.08,asetpts=PTS-STARTPTS,highpass=f=90,afftdn=nf=-25,equalizer=f=3500:t=q:w=1.5:g=2,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,loudnorm=I=-15:TP=-2,aresample=48000,afade=t=in:d=0.03,afade=t=out:st=9.55:d=0.13,adelay=11000|11000[p2];
[1:a]atrim=0:6.35,asetpts=PTS-STARTPTS,highpass=f=90,afftdn=nf=-25,equalizer=f=3500:t=q:w=1.5:g=2,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,loudnorm=I=-15:TP=-2,aresample=48000,volume=2.2dB,afade=t=out:st=6.2:d=0.15,adelay=21433|21433[p3];
anullsrc=r=48000:cl=stereo,atrim=0:30[sil];
[p1][p2][p3][sil]amix=inputs=4:normalize=0:duration=longest,atrim=0:30,asplit=2[voice][key];
[2:a]volume=0.9[mus];[mus][key]sidechaincompress=threshold=0.015:ratio=10:attack=25:release=350[mduck];
[3:a]volume=0.55[fx];
[voice][mduck][fx]amix=inputs=3:normalize=0:duration=longest,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=0.84:level=false,apad[a]" -map "[a]" -t 30 -c:a pcm_s16le mix2.wav
