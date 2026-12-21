// node render_video.js N out.mp4 frames_dir sfx.wav -> 10 s, 30 fps giveaway story video
// with no wav: dumps SCHED json to stdout and exits
const {chromium}=require('playwright');const {execFileSync}=require('child_process');const fs=require('fs');
(async()=>{const [,,n,out,dir,audio]=process.argv;const FPS=30,DUR=10,NF=FPS*DUR;
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 await p.goto('file://'+__dirname+'/giveaway.html?anim=1&s='+n);await p.waitForFunction(()=>window.ready);await p.evaluate(()=>window.ready);
 if(!audio){console.log(JSON.stringify(await p.evaluate(()=>window.SCHED)));await b.close();return;}
 fs.mkdirSync(dir,{recursive:true});
 for(let f=0;f<NF;f++){await p.evaluate(t=>render(t),f/FPS);await p.screenshot({path:`${dir}/f_${String(f).padStart(4,'0')}.png`});}
 await b.close();
 execFileSync('ffmpeg',['-y','-loglevel','error','-framerate',String(FPS),'-i',`${dir}/f_%04d.png`,'-i',audio,'-map','0:v','-map','1:a',
  '-c:v','libx264','-preset','slow','-crf','15','-tune','animation','-pix_fmt','yuv420p','-r',String(FPS),'-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-t',String(DUR),out],{stdio:'inherit'});
 console.log('done',out);})();
