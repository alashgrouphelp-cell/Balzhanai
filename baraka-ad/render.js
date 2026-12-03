// usage: node render.js out.mp4 [fps] | node render.js --stills 1,5,10
const {chromium}=require('playwright');const {spawn}=require('child_process');const path=require('path');
(async()=>{
  const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
  await p.goto('file://'+path.resolve(__dirname,process.env.PAGE||'index.html'));await p.evaluate(()=>document.fonts.ready);
  if(process.argv[2]==='--stills'){for(const t of process.argv[3].split(',')){await p.evaluate(t=>seek(+t),t);await p.evaluate(()=>Promise.all([...document.images].filter(i=>i.getAttribute('src')).map(i=>i.decode().catch(()=>0))));await p.screenshot({path:`still_${t}.jpg`,quality:80,type:'jpeg'})}await b.close();return}
  const fps=+(process.argv[3]||30),dur=await p.evaluate(()=>window.DUR),out=process.argv[2];
  const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate',String(fps),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-preset','medium',out],{stdio:['pipe','inherit','inherit']});
  for(let i=0;i<fps*dur;i++){await p.evaluate(t=>seek(t),i/fps);await p.evaluate(()=>Promise.all([...document.images].filter(i=>i.getAttribute('src')).map(i=>i.decode().catch(()=>0))));const buf=await p.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r))}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();
})();
