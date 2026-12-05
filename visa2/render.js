const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{
  const [,,out]=process.argv; const TL=require('./timeline.json'); const FPS=TL.fps, NF=Math.round(TL.dur*FPS);
  const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-',
    '-c:v','libx264','-preset','medium','-crf','12','-pix_fmt','yuv420p',out],{stdio:['pipe','inherit','inherit']});
  const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
  await p.goto('file://'+__dirname+'/index.html'); await p.evaluate(()=>document.fonts.ready);
  for(let f=0;f<NF;f++){ await p.evaluate(t=>render(t),f/FPS);
    const buf=await p.screenshot({type:'jpeg',quality:100}); if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r));
    if(f%90===0) console.log('frame',f,'/',NF); }
  ff.stdin.end(); await new Promise(r=>ff.on('close',r)); await b.close(); console.log('done');
})();
