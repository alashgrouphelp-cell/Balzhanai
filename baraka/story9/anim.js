// Deterministic animation for giveaway.html?s=N&anim=1 : window.render(t) in seconds, window.SCHED for SFX.
(function(){
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), lin=(t,a,b)=>cl((t-a)/(b-a));
const eOut=p=>1-Math.pow(1-p,3), eBk=(p,c=1.7)=>1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2);
const n=new URLSearchParams(location.search).get('s')||'1';
const st=document.getElementById('s'+n);
const SKIP=['orn','rays','glow','cf','spk'];
// ordered list of things that enter
let items=[];
for(const e of st.children){
  if(SKIP.some(c=>e.classList.contains(c)))continue;
  if(e.classList.contains('grid')){for(const k of e.children)items.push(k);continue;}
  items.push(e);
}
// products on story 1 come in back-to-front as a quick burst
const SCHED=[];let T=.35;
const plan=items.map((e,i)=>{
  const kind=e.classList.contains('p')?'prod':e.classList.contains('pr')?'prize':e.classList.contains('step')?'step':
    (e.tagName==='IMG'?'logo':(e.querySelector&&e.querySelector('.yel'))?'pill':'text');
  const gap={prod:.16,prize:.3,step:.55,logo:.4,pill:.4,text:.45}[kind];
  const p={e,t:T,kind,bt:e.style.transform||'',i};
  SCHED.push({t:T,k:kind});T+=gap;return p;
});
const TE=T;SCHED.push({t:TE+.2,k:'spark'});
window.SCHED=SCHED;window.TEND=TE;
const rays=st.querySelector('.rays'),glow=st.querySelector('.glow');
const cf=[...st.querySelectorAll('.cf')].map((e,i)=>({e,y:parseFloat(e.style.top),x:parseFloat(e.style.left),bt:e.style.transform,ph:i*1.3}));
const spk=[...st.querySelectorAll('.spk')];
window.render=function(t){
  st.style.filter=`brightness(${.4+.6*eOut(lin(t,0,.5))})`;
  if(rays)rays.style.transform=`rotate(${t*6}deg)`;
  if(glow)glow.style.transform=`scale(${1+.05*Math.sin(t*1.6)})`;
  for(const c of cf){c.e.style.top=(c.y+t*22)+'px';c.e.style.left=(c.x+Math.sin(t*1.4+c.ph)*18)+'px';c.e.style.transform=`${c.bt} rotate(${t*90+c.ph*20}deg)`;}
  for(const p of plan){
    const d=p.kind==='prod'?.55:.5,q=lin(t,p.t,p.t+d),o=lin(t,p.t,p.t+.15);
    let tr='';
    if(p.kind==='prod'){const fl=t>p.t+d?Math.sin((t-p.t)*1.5+p.i)*6:0;tr=`translateY(${(1-eOut(q))*260+fl}px) scale(${.5+.5*eBk(q,1.8)})`;}
    else if(p.kind==='prize'){tr=`translateY(${(1-eOut(q))*60}px) scale(${.6+.4*eBk(q,2)})`;}
    else if(p.kind==='step'){const dir=p.i%2?1:-1;tr=`translateX(${(1-eOut(q))*dir*700}px) rotate(${(1-eOut(q))*dir*3}deg)`;}
    else if(p.kind==='pill'){tr=`scale(${.3+.7*eBk(q,2.6)})`;}
    else if(p.kind==='logo'){tr=`scale(${.5+.5*eBk(q,2.2)})`;}
    else {tr=`translateY(${(1-eOut(q))*50}px) scale(${.85+.15*eBk(q,1.6)})`;}
    p.e.style.opacity=o;p.e.style.transform=`${tr} ${p.bt}`;
  }
  // calendar heartbeat on story 4, prize pulse after entering
  spk.forEach((s,i)=>{const k=t-TE-.2-i*.35;const v=k>0?Math.pow(Math.max(0,Math.sin(k*2.0)),2):0;s.style.opacity=v;s.style.transform=`scale(${.3+.9*v}) rotate(${t*40}deg)`;});
};
window.ready=document.fonts.ready.then(()=>Promise.all([...document.images].map(i=>i.complete?1:new Promise(z=>i.onload=z))));
})();
