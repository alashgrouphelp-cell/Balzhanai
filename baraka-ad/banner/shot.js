const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [f,w,h,out] of [['',1080,1350,'baraka_16dec_post.png'],['#story',1080,1920,'baraka_16dec_story.png']]){
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:1});
 await p.goto('file://'+__dirname+'/banner.html'+f);await p.evaluate(()=>document.fonts.ready);
 await p.evaluate(()=>Promise.all([...document.images].map(i=>i.decode())));await p.waitForTimeout(300);
 await p.screenshot({path:__dirname+'/'+out});}
await b.close()})();
