// node render_overlay.js outdir seconds fps [overlay.html] -> transparent overlay frames (t from the product-shot cut)
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [,,dir,sec,fps,html]=process.argv;fs.mkdirSync(dir,{recursive:true});const N=Math.ceil(+sec*+fps);
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 await p.goto('file://'+(html||__dirname+'/overlay.html'));await p.evaluate(()=>window.ready);await p.waitForTimeout(200);
 for(let f=0;f<N;f++){await p.evaluate(t=>render(t),f/+fps);await p.screenshot({path:`${dir}/o_${String(f).padStart(4,'0')}.png`,omitBackground:true});}
 await b.close();console.log('frames',N);})();
