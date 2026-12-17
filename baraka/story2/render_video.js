// story_anim.html -> PNG frames -> MP4 with audio. usage: node render_video.js out.mp4 audio.wav frames_dir
const {chromium}=require('playwright');const {execFileSync}=require('child_process');const fs=require('fs');
(async()=>{const [,,out,audio,dir]=process.argv;const FPS=30,DUR=8,NF=FPS*DUR;fs.mkdirSync(dir,{recursive:true});
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 await p.goto('file://'+__dirname+'/story_anim.html');await p.evaluate(()=>window.ready);await p.waitForTimeout(300);
 for(let f=0;f<NF;f++){await p.evaluate(t=>render(t),f/FPS);await p.screenshot({path:`${dir}/f_${String(f).padStart(4,'0')}.png`});}
 await b.close();
 execFileSync('ffmpeg',['-y','-loglevel','error','-framerate',String(FPS),'-i',`${dir}/f_%04d.png`,'-i',audio,'-map','0:v','-map','1:a',
  '-c:v','libx264','-preset','slow','-crf','17','-pix_fmt','yuv420p','-r',String(FPS),'-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-t',String(DUR),out],{stdio:'inherit'});
 console.log('done');})();
