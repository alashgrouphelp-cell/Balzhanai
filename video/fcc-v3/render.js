// Overlay renderer: transparent HTML graphics composited over build/base.mp4.
// node render.js stills 1.2,5,8   -> build/still_<t>.png (graphics over base frame)
// node render.js full out.mp4     -> overlay video (no audio) over base
const {chromium}=require('playwright');
const {spawn,execFileSync}=require('child_process');
const path=require('path');
const DIR=__dirname, FPS=30, DUR=111.08;
(async()=>{
  const [,,mode,arg]=process.argv;
  const b=await chromium.launch();
  const p=await b.newPage({viewport:{width:1080,height:1920}});
  await p.goto('file://'+path.join(DIR,'overlay.html'));
  await p.evaluate(()=>document.fonts.ready);
  if(mode==='stills'){
    for(const t of arg.split(',').map(Number)){
      await p.evaluate(t=>render(t),t);
      const ov=path.join(DIR,'build',`ov_${t}.png`);
      await p.screenshot({path:ov,omitBackground:true});
      execFileSync('ffmpeg',['-v','error','-y','-ss',String(t),'-i',path.join(DIR,'build/base.mp4'),'-i',ov,
        '-filter_complex','[0][1]overlay','-frames:v','1',path.join(DIR,'build',`still_${t}.png`)]);
    }
  } else {
    const NF=Math.round(FPS*DUR);
    const ff=spawn('ffmpeg',['-y','-loglevel','error','-i',path.join(DIR,'build/base.mp4'),
      '-f','image2pipe','-framerate',String(FPS),'-c:v','png','-i','-',
      '-filter_complex','[0:v][1:v]overlay=shortest=1,format=yuv420p','-c:v','libx264','-preset','medium','-crf','17','-r',String(FPS),'-an',arg],
      {stdio:['pipe','inherit','inherit']});
    for(let f=0;f<NF;f++){
      await p.evaluate(t=>render(t),f/FPS);
      const buf=await p.screenshot({type:'png',omitBackground:true});
      if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r));
      if(f%90===0) console.log(`frame ${f}/${NF}`);
    }
    ff.stdin.end(); await new Promise(r=>ff.on('close',r));
  }
  await b.close(); console.log('done');
})();
