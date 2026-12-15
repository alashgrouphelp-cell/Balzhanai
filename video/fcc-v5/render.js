// node render.js stills 1,4,9 | node render.js full out.mp4
const {chromium}=require('playwright');const {spawn}=require('child_process');const path=require('path');
const DIR=__dirname,FPS=30,DUR=20;
(async()=>{const [,,mode,arg]=process.argv;const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.join(DIR,'overlay.html'));await p.evaluate(()=>document.fonts.ready);
if(mode==='stills'){for(const t of arg.split(',').map(Number)){await p.evaluate(t=>render(t),t);await p.screenshot({path:path.join(DIR,'build',`still_${t}.png`)});}}
else{const NF=FPS*DUR;const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-c:v','png','-i','-',
'-i',path.join(DIR,'build/music.wav'),'-c:v','libx264','-preset','slow','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',arg],{stdio:['pipe','inherit','inherit']});
for(let f=0;f<NF;f++){await p.evaluate(t=>render(t),f/FPS);const buf=await p.screenshot({type:'png'});
if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(f%90===0)console.log('frame',f);}
ff.stdin.end();await new Promise(r=>ff.on('close',r));}
await b.close();console.log('done')})();
