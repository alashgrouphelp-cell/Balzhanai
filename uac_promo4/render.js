// overlay.html (transparent, render(t)) over base.mp4 -> out.mp4
const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const [,,html,base,audio,out,durArg]=process.argv;const FPS=30,NF=Math.round(FPS*(+durArg));
const ff=spawn('ffmpeg',['-y','-loglevel','error','-i',base,'-f','image2pipe','-framerate','30','-c:v','png','-i','-','-i',audio,
 '-filter_complex','[0:v][1:v]overlay=format=auto,format=yuv420p[v]','-map','[v]','-map','2:a','-t',durArg,
 '-c:v','libx264','-preset','medium','-crf','17','-profile:v','high','-r','30','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+html);
await p.evaluate(async()=>{await document.fonts.load('800 50px Montserrat','Абвәғқ');await document.fonts.load('700 50px Montserrat','Абвәғқ');await document.fonts.load('300 50px Montserrat','Абвәғқ');await document.fonts.load('500 50px Montserrat','Абвәғқ');await document.fonts.load('50px "Noto Color Emoji"','🎄');await document.fonts.ready});
for(let f=0;f<NF;f++){await p.evaluate(t=>render(t),f/FPS);const buf=await p.screenshot({type:'png',omitBackground:true});
 if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(f%90===0)console.log(`frame ${f}/${NF}`)}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('done')})();
