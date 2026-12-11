// Render overlay frames [f0,f1) over build/base.mp4 -> build/part_<k>.mp4 (for parallel rendering)
const {chromium}=require('playwright');const {spawn}=require('child_process');const path=require('path');
const DIR=__dirname,FPS=30;const [,,k,f0,f1]=process.argv.map((x,i)=>i>1?Number(x):x);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.join(DIR,'overlay.html'));await p.evaluate(()=>document.fonts.ready);
const ff=spawn('ffmpeg',['-y','-loglevel','error','-ss',String(f0/FPS),'-i',path.join(DIR,'build/base.mp4'),'-f','image2pipe','-framerate',String(FPS),'-c:v','png','-i','-',
 '-filter_complex','[0:v][1:v]overlay=shortest=1,format=yuv420p','-frames:v',String(f1-f0),'-c:v','libx264','-preset','fast','-crf','17','-r',String(FPS),'-an',path.join(DIR,`build/part_${k}.mp4`)],{stdio:['pipe','inherit','inherit']});
for(let f=f0;f<f1;f++){await p.evaluate(t=>render(t),f/FPS);const buf=await p.screenshot({type:'png',omitBackground:true});
 if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('part',k,'done')})();
