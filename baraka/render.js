// overlay.html (transparent, render(t)) composited over source.mov -> MP4
const {chromium}=require('playwright');const {spawn}=require('child_process');const path=require('path');
(async()=>{
  const [,,out,from,to,stepArg]=process.argv; const FPS=30, DUR=33.0;
  const a=Math.round((+from||0)*FPS), b=Math.round((to?+to:DUR)*FPS), step=+(stepArg||1);
  const src=path.resolve('bg.mp4'), aud=path.resolve('voice_full.wav');
  const ff=spawn('ffmpeg',['-y','-loglevel','error','-i',src,'-i',aud,'-f','image2pipe','-framerate',String(FPS/step),'-c:v','png','-i','-',
   '-filter_complex',`[0:v]scale=1080:1920:flags=lanczos,fps=30,null[bg];[2:v]fps=30[ov];[bg][ov]overlay=0:0:shortest=1,format=yuv420p[v];[1:a]afade=t=out:st=32.6:d=0.4,aresample=48000[a]`,
   '-map','[v]','-map','[a]','-c:v','libx264','-preset','medium','-crf','17','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',String(DUR),out],{stdio:['pipe','inherit','inherit']});
  const br=await chromium.launch();const p=await br.newPage({viewport:{width:1080,height:1920}});
  await p.goto('file://'+path.resolve('overlay.html'));await p.evaluate(()=>document.fonts.ready);
  for(let f=a;f<b;f+=step){await p.evaluate(t=>render(t),f/FPS);
    const buf=await p.screenshot({type:'png',omitBackground:true});
    if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r));
    if(f%90===0) console.log('frame',f);}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));await br.close();console.log('done');
})();
