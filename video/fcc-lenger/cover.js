// Reels cover: frame at 12.6s + Lenger title, subtitles hidden.
const {chromium}=require('playwright');const {execFileSync}=require('child_process');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.join(__dirname,'overlay.html'));await p.evaluate(()=>document.fonts.ready);
await p.evaluate(()=>{render(10.5);document.querySelector('.sub').style.visibility='hidden'});
await p.screenshot({path:path.join(__dirname,'build/cov_ov.png'),omitBackground:true});
execFileSync('ffmpeg',['-v','error','-y','-ss','10.5','-i',path.join(__dirname,'build/base.mp4'),'-i',path.join(__dirname,'build/cov_ov.png'),'-filter_complex','[0][1]overlay','-frames:v','1',path.join(__dirname,'FCC_Lenger_cover.png')]);
await b.close();})();
