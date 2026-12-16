// Render chosen times of overlay.html composited over the matching source frame, for review.
const {chromium}=require('playwright');const {execSync}=require('child_process');
(async()=>{const times=process.argv.slice(3),out=process.argv[2];
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 await p.goto('file://'+__dirname+'/overlay.html');await p.evaluate(()=>window.ready);
 for(const t of times){await p.evaluate(t=>render(+t),t);
   await p.screenshot({path:`${out}/ov_${t}.png`,omitBackground:true});
   const st=Math.min(+t,29.70);
   execSync(`ffmpeg -v error -y -ss ${st} -i ${__dirname}/assets/baraka_v1_raw.mp4 -i ${out}/ov_${t}.png -filter_complex "[0:v][1:v]overlay,scale=360:-1" -frames:v 1 ${out}/c_${t}.jpg`);}
 await b.close();})();
