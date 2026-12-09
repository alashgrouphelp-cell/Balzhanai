const {chromium}=require('playwright');
(async()=>{const [,,html,dir,...ts]=process.argv;
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+html);await p.evaluate(async()=>{await document.fonts.load('800 50px Montserrat','Абвәғқ');await document.fonts.load('700 50px Montserrat','Абвәғқ');await document.fonts.load('300 50px Montserrat','Абвәғқ');await document.fonts.load('500 50px Montserrat','Абвәғқ');await document.fonts.load('50px "Noto Color Emoji"','🎄');await document.fonts.ready});
for(const t of ts){await p.evaluate(t=>render(t),+t);await p.screenshot({path:`${dir}/o_${t}.png`,omitBackground:true});}
await b.close();})();
