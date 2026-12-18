// node sched.js N -> prints the animation's SFX schedule as JSON
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 await p.goto('file://'+__dirname+'/review.html#'+process.argv[2]);await p.evaluate(()=>window.ready);
 console.log(JSON.stringify(await p.evaluate(()=>window.SCHED)));await b.close();})();
