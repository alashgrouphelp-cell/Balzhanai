// Deterministic HTML -> MP4: seek render(t) per frame, pipe screenshots into ffmpeg.
const {chromium}=require('playwright');
const {spawn}=require('child_process');
(async()=>{
  const [,,html,out,fpsArg,durArg]=process.argv;
  const FPS=+(fpsArg||30), DUR=+(durArg||20), NF=Math.round(FPS*DUR);
  const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-',
    '-c:v','libx264','-preset','medium','-crf','16','-pix_fmt','yuv420p','-r',String(FPS),out],{stdio:['pipe','inherit','inherit']});
  const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
  await p.goto('file://'+html);
  for(let f=0;f<NF;f++){
    await p.evaluate(t=>render(t),f/FPS);
    const buf=await p.screenshot({type:'jpeg',quality:96});
    if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r));
    if(f%60===0) process.stdout.write(`frame ${f}/${NF}\n`);
  }
  ff.stdin.end(); await new Promise(r=>ff.on('close',r)); await b.close(); console.log('done');
})();
