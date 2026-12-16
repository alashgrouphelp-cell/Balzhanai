// overlay.html -> transparent PNG frames -> composited over the source clip (+3 s frozen end card) -> MP4
// usage: node render.js out.mp4 audio.wav frames_dir
const {chromium}=require('playwright');const {execFileSync}=require('child_process');const fs=require('fs');
(async()=>{
  const [,,out,audio,dir]=process.argv;const FPS=24,DUR=32.75,NF=Math.round(FPS*DUR);
  fs.mkdirSync(dir,{recursive:true});
  const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
  await p.goto('file://'+__dirname+'/overlay.html');await p.evaluate(()=>window.ready);
  for(let f=0;f<NF;f++){
    await p.evaluate(t=>render(t),f/FPS);
    await p.screenshot({path:`${dir}/f_${String(f).padStart(4,'0')}.png`,omitBackground:true});
    if(f%120===0) console.log(`frame ${f}/${NF}`);
  }
  await b.close();
  const base=`${dir}/base_ext.mp4`;   // source + 3.2 s frozen last frame (overlay in one pass stops at source end)
  execFileSync('ffmpeg',['-y','-loglevel','error','-i',__dirname+'/assets/baraka_v1_raw.mp4','-vf','fps=24,tpad=stop_mode=clone:stop_duration=3.2','-an','-c:v','libx264','-preset','fast','-crf','12',base],{stdio:'inherit'});
  execFileSync('ffmpeg',['-y','-loglevel','error','-i',base,'-framerate',String(FPS),'-i',`${dir}/f_%04d.png`,'-i',audio,
    '-filter_complex','[0:v][1:v]overlay=format=auto[v]','-map','[v]','-map','2:a','-c:v','libx264','-preset','slow','-crf','17','-pix_fmt','yuv420p','-r',String(FPS),
    '-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-t',String(DUR),out],{stdio:'inherit'});
  console.log('done');
})();
