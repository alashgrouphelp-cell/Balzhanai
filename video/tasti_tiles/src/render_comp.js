const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const [,,html,out,...ts]=process.argv;
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+html);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
if(ts.length){ for(const t of ts){await p.evaluate(t=>frame(t),+t);await p.screenshot({path:`${out}/f_${t}.jpg`,type:'jpeg',quality:85});} await b.close();return;}
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','png','-i','-','-c:v','libx264','-preset','slow','-tune','film','-crf','14','-profile:v','high','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-pix_fmt','yuv420p','-r','30',out],{stdio:['pipe','inherit','inherit']});
for(let f=0;f<900;f++){await p.evaluate(t=>frame(t),f/30);const buf=await p.screenshot({type:'png'});
if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r)); if(f%150==0)console.log('frame',f);}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('done')})();
