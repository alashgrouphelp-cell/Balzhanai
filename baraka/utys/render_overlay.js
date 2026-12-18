// node render_overlay.js outdir nframes  -> transparent PNGs (30 fps) of overlay.html
const {chromium}=require('playwright');const path=require('path'),fs=require('fs');
(async()=>{const [out,nf]=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});const b=await chromium.launch();
 const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+path.resolve(__dirname,'overlay.html'));await p.evaluate(()=>window.ready);
 if(process.env.CUES)fs.writeFileSync(process.env.CUES,JSON.stringify(await p.evaluate(()=>window.CUES)));
 const only=process.env.ONLY?process.env.ONLY.split(',').map(Number):null;
 for(let f=0;f<+nf;f++){if(only&&!only.includes(f))continue;await p.evaluate(t=>render(t),f/30);
  await p.screenshot({path:path.join(out,String(f).padStart(5,'0')+'.png'),omitBackground:true});}
 await b.close();})();
