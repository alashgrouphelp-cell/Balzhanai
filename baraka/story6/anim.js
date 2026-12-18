// Animation layer for story_anim.html (render(t), deterministic per frame)
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), lin=(t,a,b)=>cl((t-a)/(b-a));
const eOut=p=>1-Math.pow(1-p,3);
const eBk=(p,c=1.7)=>1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2);
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const S=$('#s');
const words=$$('#title span'),card=$('#card'),pw=$('#pw'),shadow=$('#shadow'),glow=$('#glow'),rays=$('#rays'),orn=$('.orn'),dash=$$('.dash'),spk=$$('.spk');
const bok=$$('.bok').map((e,i)=>({e,o:parseFloat(e.style.opacity),ph:i*1.7}));
window.render=function(t){
  S.style.filter=`brightness(${.35+.65*eOut(lin(t,0,.6))})`;
  orn.style.transform=`translateY(${-t*6}px)`;
  rays.style.transform=`rotate(${t*6}deg)`;rays.style.opacity=.14*lin(t,2.0,2.8);
  for(const b of bok){b.e.style.transform=`translate(${Math.sin(t*.5+b.ph)*24}px,${-t*10}px)`;b.e.style.opacity=b.o*(.7+.3*Math.sin(t*1.2+b.ph));}
  words.forEach((w,i)=>{const p=lin(t,.25+i*.3,.7+i*.3);w.style.opacity=lin(t,.25+i*.3,.35+i*.3);w.style.transform=`translateY(${(1-eOut(p))*40}px) scale(${.6+.4*eBk(p,2)})`;});
  const c=lin(t,.95,1.45);card.style.opacity=c;card.style.transform=`translateY(${(1-eOut(c))*70}px) scale(${.88+.12*eBk(c,1.6)})`;
  // packs rise from below with a soft bounce, then float
  const pp=lin(t,1.4,2.1),land=eBk(pp,1.2);
  const fl=t>2.1?Math.sin((t-2.1)*1.5)*8:0, rot=(1-eOut(pp))*5+(t>2.1?Math.sin((t-2.1)*1.1)*.5:0);
  pw.style.transformOrigin='50% 100%';
  pw.style.transform=`translateY(${(1-land)*1100+fl}px) rotate(${rot}deg)`;
  shadow.style.opacity=lin(t,1.8,2.2);shadow.style.transform=`scaleX(${1-fl/120})`;
  const g=lin(t,1.9,2.5);glow.style.opacity=g*(.9+.1*Math.sin(t*2));glow.style.transform=`scale(${.6+.4*eOut(g)})`;
  dash.forEach((d,i)=>{const p=lin(t,.6+i*.05,.95+i*.05);d.style.opacity=p>0?1:0;d.style.scale=`1 ${eBk(p,2)}`;});
  spk.forEach((s,i)=>{const k=t-2.6-i*.25;const v=k>0?Math.pow(Math.max(0,Math.sin(k*2.4)),2):0;s.style.opacity=v;s.style.transform=`scale(${.3+.9*v}) rotate(${t*40}deg)`;});
};
window.ready=document.fonts.ready;
