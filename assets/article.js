if(document.querySelector('.dossier'))(()=>{
 const article=$('.dossier');
 const chapters=[...article.querySelectorAll('.part7')],toc=[...article.querySelectorAll('.sommaire7 a')];
 const cover=$('.cover7'),meter=$('.progress7');
 const clamp=n=>Math.min(1,Math.max(0,n));
 let pending=0,active=-1;
 function paint(){
   pending=0;
   const start=header.offsetHeight;
   const y=scrollY,limit=article.offsetHeight-innerHeight;
   const shift=motion.matches?0:clamp(y/cover.offsetHeight);
   let focus=-1;
   chapters.forEach((section,i)=>{if(section.getBoundingClientRect().top<=start+innerHeight*.28)focus=i});
   meter.style.setProperty('--part',clamp(y/Math.max(1,limit)));
   cover.style.setProperty('--read',shift);
   if(active===focus)return;
   active=focus;
   toc.forEach((el,i)=>i===active?el.setAttribute('aria-current','location'):el.removeAttribute('aria-current'))
 }
 function request(){if(!pending)pending=requestAnimationFrame(paint)}
 addEventListener('scroll',request,{passive:true});
 addEventListener('resize',request);addEventListener('pageshow',request);
 new ResizeObserver(request).observe(article);
 motion.addEventListener('change',request);
 paint();
 const launches=new IntersectionObserver(entries=>{
   for(const e of entries){
     if(!e.isIntersecting)continue;
     launches.unobserve(e.target);
     if(motion.matches)continue;
     e.target.querySelectorAll('.stack7,.real7 i,.lanes7 b,.track7 i').forEach((el,i)=>{
       const chip=el.tagName==='B';
       el.animate(chip?[{opacity:.5,transform:'translateX(-15px)'},{opacity:1,transform:'none'}]:[{transformOrigin:'left',transform:'scaleX(.04)'},{transformOrigin:'left',transform:'scaleX(1)'}],{duration:500,delay:i*65,easing:'cubic-bezier(.17,.65,.23,1)',fill:'backwards'})
     });
   }
 },{threshold:.12});
 article.querySelectorAll('figure').forEach(el=>launches.observe(el));
 for(const chart of article.querySelectorAll('.bench7')){
   const buttons=[...chart.querySelectorAll('[data-pick]')],rows=chart.querySelectorAll('.reading7');
   const label=chart.querySelector('.gain7 strong'),note=chart.querySelector('.annotation7');
   const nums=chart.querySelectorAll('.measure'),bars=chart.querySelectorAll('.track7 i');
   const selectRow=i=>{
     if(buttons[i].getAttribute('aria-pressed')==='true')return;
     buttons.forEach((b,k)=>b.setAttribute('aria-pressed',String(i===k)));
     const {a,b,gain}=rows[i].dataset;
     [a,b].forEach((value,k)=>{
       nums[k].textContent=value;
       bars[k].style.setProperty('--width',Number(value.replace(/\s/g,'').replace(',','.'))*100/chart.dataset.limit+'%');
     });
     label.textContent=gain;
     note.textContent=rows[i].textContent.trim();
     label.getAnimations().forEach(a=>a.cancel());
     if(!motion.matches)label.animate([{transform:'translateY(8px)',opacity:.46},{transform:'none',opacity:1}],{duration:235,easing:'ease-out'})
   };
   buttons.forEach((button,i)=>{
     button.addEventListener('click',()=>selectRow(i));
     button.addEventListener('keydown',e=>{
       const next={ArrowLeft:(i+2)%3,ArrowRight:(i+1)%3,Home:0,End:2}[e.key];
       if(next===undefined||e.altKey||e.ctrlKey||e.metaKey)return;
       e.preventDefault();buttons[next].focus({preventScroll:true});selectRow(next)
     })
   });
 }
 const initial=location.hash;
 let busyReading=false;
 const mark=()=>{busyReading=true};
 const watch=['wheel','keydown','pointerdown','touchstart'];
 for(const ev of watch)addEventListener(ev,mark,{passive:true});
 async function settle(){
   await document.fonts.ready;await afterPaint();
   if(window===window.top&&initial&&!busyReading&&initial===location.hash&&performance.getEntriesByType('navigation')[0]?.type==='navigate')
     document.getElementById(initial.slice(1))?.scrollIntoView({behavior:'instant'});
   for(const ev of watch)removeEventListener(ev,mark);
   root.classList.add('reading-ready');request()
 }
 if(document.readyState==='complete')settle();else addEventListener('load',settle,{once:true});
})();
