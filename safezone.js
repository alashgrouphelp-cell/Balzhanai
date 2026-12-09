// Instagram Reels safe zone (from the user's template, 720x1280 scaled x1.5 to 1080x1920):
// inside x 77..999, y 222..1542; below y 1194 the right limit is 891.
const {chromium}=require('playwright');
const SKIP=process.argv[5]?process.argv[5].split(','):[];
(async()=>{const [,,html,durS,fontSpec]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+html);
await p.evaluate(async(fs)=>{for(const f of fs.split('|'))await document.fonts.load(f,'ӘҒҚҢ');await document.fonts.ready},fontSpec);
const g={};
for(let f=0;f<(+durS)*10;f++){const t=f/10;const r=await p.evaluate(([t,SKIP])=>{render(t);const o=[];
 document.querySelectorAll('body *').forEach(e=>{if(SKIP.includes(e.id)||e.closest(SKIP.map(s=>'#'+s).join(',')||'#__none'))return;
  if(e.children.length&&!e.textContent.trim())return; // containers w/o text (windows, bars)
  if(!e.textContent.trim()&&e.className!=='st')return;
  let op=1,n=e;while(n&&n!==document.body){op*=+getComputedStyle(n).opacity;n=n.parentElement}if(op<.3)return;
  const r=e.getBoundingClientRect();if(r.width<2||r.width>=1070||r.height>=1500)return;
  const rl=r.bottom>1194?891:999;
  if(r.left<77||r.right>rl||r.top<222||r.bottom>1542)o.push((e.id||e.className||e.tagName)+(e.className.startsWith?.('w')?'«'+e.textContent+'»':'')+' ['+Math.round(r.left)+','+Math.round(r.top)+'-'+Math.round(r.right)+','+Math.round(r.bottom)+']')});return o},[t,SKIP]);
 r.forEach(x=>{const k=x.split(' [')[0];(g[k]=g[k]||[]).push(t.toFixed(1)+' '+x.split(' ')[1])})}
for(const [k,v] of Object.entries(g))console.log(k.padEnd(10),v.length,'frames',v[0],'..',v[v.length-1]);
if(!Object.keys(g).length)console.log('ALL INSIDE');await b.close()})();
