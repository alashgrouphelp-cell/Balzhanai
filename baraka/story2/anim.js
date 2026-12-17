// Animation layer for story.html -> story_anim.html (render(t), deterministic per frame)
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), lin=(t,a,b)=>cl((t-a)/(b-a));
const eOut=p=>1-Math.pow(1-p,3);
const eBk=(p,c=1.7)=>1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2);
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const S=$('#s');
$('#title').innerHTML='<span>КОПЧЕННЫЙ</span> <span>КУРТ</span>';
const words=$$('#title span'),card=$('#card'),pw=$('#pw'),glow=$('#glow'),rays=$('#rays'),orn=$('.orn'),dash=$$('.dash'),spk=$$('.spk');
const bok=$$('.bok').map((e,i)=>({e,o:parseFloat(e.style.opacity),ph:i*1.7}));
// smoke puffs rising over the pack window
const SM=Array.from({length:0},(_,i)=>{const e=document.createElement('div');e.className='smoke';const z=190+(i*53)%140;
  e.style.width=e.style.height=z+'px';S.insertBefore(e,pw);return {e,z,x:(i%2?190:250)+(i*113)%640,t0:2.5+i*0.45,dx:((i*31)%40)-20};});
window.render=function(t){
  S.style.filter=`brightness(${.35+.65*eOut(lin(t,0,.6))})`;
  orn.style.transform=`translateY(${-t*6}px)`;
  rays.style.transform=`rotate(${t*6}deg)`;rays.style.opacity=.14*lin(t,2.0,2.8);
  for(const b of bok){b.e.style.transform=`translate(${Math.sin(t*.5+b.ph)*24}px,${-t*10}px)`;b.e.style.opacity=b.o*(.7+.3*Math.sin(t*1.2+b.ph));}
  // title words pop
  words.forEach((w,i)=>{const p=lin(t,.25+i*.3,.7+i*.3);w.style.opacity=lin(t,.25+i*.3,.35+i*.3);w.style.transform=`translateY(${(1-eOut(p))*40}px) scale(${.6+.4*eBk(p,2)})`;});
  // card rises
  const cp=lin(t,.9,1.45);card.style.opacity=lin(t,.9,1.05);card.style.transform=`translateY(${(1-eOut(cp))*80}px) scale(${.92+.08*eBk(cp)})`;
  // pack + hand slide in from the right edge, then float
  const pp=lin(t,1.55,2.3),land=eBk(pp,1.0);
  const fl=t>2.3?Math.sin((t-2.3)*1.5)*8:0, rot=(1-eOut(pp))*6+(t>2.3?Math.sin((t-2.3)*1.1)*.6:0);
  pw.style.transformOrigin='100% 60%';
  pw.style.transform=`translateX(${(1-land)*1000}px) translateY(${fl}px) rotate(${rot}deg)`;
  const g=lin(t,2.1,2.7);glow.style.opacity=g*(.9+.1*Math.sin(t*2));glow.style.transform=`scale(${.6+.4*eOut(g)})`;
  dash.forEach((d,i)=>{const p=lin(t,2.3+i*.05,2.65+i*.05);d.style.opacity=p>0?1:0;d.style.scale=`1 ${eBk(p,2)}`;});
  // smoke: rises from the window, drifts, fades (loops)
  for(const s of SM){const k=t-s.t0; if(k<0){s.e.style.opacity=0;continue;}
    const life=3.2, u=(k%life)/life, cyc=Math.floor(k/life);
    const y=1500-u*800+fl, x=s.x+s.dx*u*3+Math.sin(u*6+cyc)*20;
    s.e.style.left=(x-s.z/2)+'px';s.e.style.top=(y-s.z/2)+'px';
    s.e.style.opacity=(Math.sin(Math.PI*u)*.85).toFixed(3);s.e.style.transform=`scale(${.6+u*1.1})`;}
  spk.forEach((s,i)=>{const k=t-2.6-i*.25;const v=k>0?Math.pow(Math.max(0,Math.sin(k*2.4)),2):0;s.style.opacity=v;s.style.transform=`scale(${.3+.9*v}) rotate(${t*40}deg)`;});
};
window.ready=document.fonts.ready;
