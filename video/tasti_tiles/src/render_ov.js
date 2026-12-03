const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const [,,html,out]=process.argv;const FPS=30,NF=900;
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','png','-i','-','-c:v','qtrle','-pix_fmt','argb',out],{stdio:['pipe','inherit','inherit']});
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+html);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
for(let f=0;f<NF;f++){await p.evaluate(t=>render(t),f/FPS);const buf=await p.screenshot({type:'png',omitBackground:true});
if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r)); if(f%150==0)console.log('frame',f);}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('done')})();
