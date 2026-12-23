'use strict';
const root = document.documentElement;
const page = document.querySelector('.page');
const header = page.querySelector('header');
const toggle = document.querySelector('#theme');
const motion = matchMedia('(prefers-reduced-motion: reduce)');
const themeKey = 'je-affiche-v4';
const hero = document.querySelector('.hero');
const arts = [...document.querySelectorAll('.art')];
const links = [...header.querySelectorAll('nav a')];
const anchors = links.map(a => document.querySelector(a.hash));
let frame = 0, progress = 0;
function update() {
  frame = 0;
  header.classList.toggle('scrolled', scrollY > 24);
  let current = page.querySelector('.case') ? 0 : page.querySelector('.post') ? 2 : -1;
  anchors.forEach((s,i) => {
    if (s && s.getBoundingClientRect().top <= innerHeight * .42) current = i;
  });
  if (anchors[3] && innerHeight + scrollY >= root.scrollHeight - 3) current = 3;
  links.forEach((l,i) => i===current ? l.setAttribute('aria-current','location') : l.removeAttribute('aria-current'));
  if (!hero) return;
  progress = motion.matches ? 0 : Math.min(1,scrollY / hero.offsetHeight);
  hero.style.setProperty('--scroll', progress);
  for (const art of arts) {
    const rect = art.getBoundingClientRect();
    const offset = (innerHeight-rect.top*2-rect.height)/(innerHeight+rect.height);
    art.style.setProperty('--offset', motion.matches ? 0 : Math.min(1,Math.max(-1,offset)));
  }

}
function requestUpdate(){ if(!frame) frame=requestAnimationFrame(update) }
for(const type of ['scroll','resize','pageshow']) addEventListener(type,requestUpdate,{passive:true});
motion.addEventListener('change',requestUpdate);
document.fonts.ready.then(requestUpdate);
update();

function apply(theme) {
  root.dataset.theme=theme;
  toggle.setAttribute('aria-label','Passer au thème '+(theme==='dark'?'clair':'sombre'));

}
apply(root.dataset.theme);
let busy=false;
const afterPaint=()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve)));
function previousFrame(){
  const layer=document.createElement('div');
  layer.className='reveal '+root.className;
  layer.dataset.theme=root.dataset.theme;
  layer.inert=true;
  layer.setAttribute('aria-hidden','true');
  const copy=page.cloneNode(true);
  layer.append(copy);
  document.body.append(layer);
  layer.scrollTop=window.scrollY;
  const rail=page.querySelector('.rail');
  if(rail)copy.querySelector('.rail').scrollLeft=rail.scrollLeft;
  const originals=page.querySelectorAll('canvas');
  window.drawDevice?.();
  copy.querySelectorAll('canvas').forEach((el,i)=>{
    const source=originals[i],box=source.getBoundingClientRect();
    if(box.width&&box.bottom>0&&box.top<innerHeight)el.getContext('2d').drawImage(source,0,0);
  });
  return layer;
}
toggle.addEventListener('click',async ()=>{
  if(busy)return;
  const next=root.dataset.theme==='dark'?'light':'dark';
  try{localStorage.setItem(themeKey,next)}catch{}
  const r=toggle.getBoundingClientRect(),x=r.x+r.width/2,y=r.y+r.height/2;
  const radius=Math.ceil(Math.hypot(Math.max(x,innerWidth-x),Math.max(y,innerHeight-y)))+2;
  busy=true;
  root.classList.add('switching');
  let old,animation;
  try{
    if(motion.matches){apply(next);return}
    if(window===window.top&&document.startViewTransition&&!navigator.maxTouchPoints&&!matchMedia('(pointer:coarse), (max-width:860px)').matches){
      for(const [key,val] of Object.entries({x,y,radius}))root.style.setProperty('--'+key,val+'px');
      const transition=document.startViewTransition(()=>apply(next));
      const stop=()=>transition.skipTransition();
      if($('.farah'))window.addEventListener('resize',stop,{once:true});
      try{await transition.finished}finally{window.removeEventListener('resize',stop)}
    }else{
      // The final surface is the real page from frame one. Only the previous
      // appearance is disposable. Fixed and sticky content keeps its offset.
      old=previousFrame();
      const bounds=page.getBoundingClientRect();
      const center=' at '+(x-bounds.x)+'px '+(y-bounds.y)+'px)';
      apply(next);
      animation=page.animate([
        {clipPath:'circle(0px'+center},
        {clipPath:'circle('+radius+'px'+center}
      ],{duration:640,easing:'cubic-bezier(.3,.08,.2,1)',fill:'both'});
      const finish=()=>animation.finish();
      window.addEventListener('scroll',finish,{once:true,passive:true});
      window.addEventListener('resize',finish,{once:true});
      try{await animation.finished}finally{
        window.removeEventListener('scroll',finish);window.removeEventListener('resize',finish);
      }
    }
  }catch{
    if(root.dataset.theme!==next)apply(next);
  }finally{
    animation?.cancel();
    await afterPaint();
    old?.remove();
    root.classList.remove('switching');
    busy=false;
  }
});
const $=s=>page.querySelector(s);
const statusLine=$('.status');
function choices(id,action){
 const el=$('#'+id);
 el?.addEventListener('click',e=>{
   const button=e.target.closest('button');
   if(!button) return;
   for(const option of el.children)option.setAttribute('aria-pressed',String(option===button));
   action(+button.dataset.value);
 });
}
function change(el){
 if(!motion.matches)el.animate([{opacity:.55,translate:'0 8px'},{opacity:1,translate:'0 0'}],{duration:270,easing:'ease-out'});
}
const localAsset=name=>window.inlineFiles?.[name]||'assets/'+name;
let format=0,state=0;
function ticket(){
 const img=$('#receipt');
 $('#filmstage').textContent=['Le film est disponible. La fiche propose maintenant de le regarder.','Le film manque. Je peux le demander sans quitter la fiche.','La demande est envoyée. Je vois qu’elle est en cours.'][[1,2,0][state]];
 img.src=localAsset((format?'native':'ticket')+[2,3,1][state]+'.webp');
 img.alt='Jellyboxd, '+['film disponible','film à demander','téléchargement en cours'][[1,2,0][state]];
 change(img);
}
choices('style',n=>{format=n;ticket()});
choices('state',n=>{state=n;ticket()});
choices('screen',mobile=>{
 $('.garden').classList.toggle('phone-view',!!mobile);
 $('.desktop-preview').setAttribute('aria-hidden',String(!!mobile));
 $('.mobile-preview').setAttribute('aria-hidden',String(!mobile));
 statusLine.textContent=mobile?'Mobile · cinq sections à la verticale':'Ordinateur · cinq sections à l’horizontale';
});
const layer=$('.layers');
if(layer){
 const move=()=>layer.style.setProperty('--travel',motion.matches?.68:Math.min(1,Math.max(0,1.08-layer.getBoundingClientRect().top/innerHeight)));
 addEventListener('scroll',move,{passive:true});motion.addEventListener('change',move);move();
}
const ball=$('#ball');
if(ball){
 const ctx=ball.getContext('2d'),sprite=new Image();
 let gravity=false,raf=0;
 const draw=(u=.5,v=.48,animate=true)=>{
  cancelAnimationFrame(raf);
  const x0=Math.max(0,Math.min(750,800*u-25)),y0=Math.max(0,Math.min(550,600*v-25));
  let x=x0,y=y0,dx=5,dy=-3,trail=[];
  for(let i=0;i<241;i++){
    trail.push([x,y]);
    x+=dx;
    if(gravity)dy+=.5;
    if(gravity&&y+dy>=550){trail.push([x,550]);break}
    y+=dy;
    if(x<=0||x+dx+50>=800)dx=-dx;
    if(y<=0||y+dy+50>=600)dy=-dy;
  }
  const start=performance.now();
  function paint(now){
   const end=motion.matches||!animate?trail.length-1:Math.min(Math.floor(Math.max(0,now-start)*.06),trail.length-1);
   ctx.clearRect(0,0,800,600);
   ctx.fillStyle='#575449';
   for(let j=25;j<800;j+=50)for(let k=25;k<600;k+=50)ctx.fillRect(j,k,2,2);
   for(let i=0;i<=end;i+=3){
     const [a,b]=trail[i];ctx.fillStyle=i<71?'#ff5424':i<96?'#eddf53':'#718aff';
     ctx.fillRect(a+20,b+20,10,10);
   }
   const [a,b]=trail[end];
   ctx.imageSmoothingEnabled=false;
   if(sprite.naturalWidth)ctx.drawImage(sprite,a,b,50,50);
   else{ctx.fillStyle='#fff';ctx.fillRect(a,b,50,50)}
   if(end<trail.length-1)raf=requestAnimationFrame(paint);
   else statusLine.textContent=gravity?'Gravité · arrêt au sol':'Rebond · vitesse inversée au contact';
  }
  statusLine.textContent=gravity?'Gravité · chute en cours':'Rebond · particule lancée';
  paint(start);
 };
 sprite.onload=()=>draw(.5,.48,false);
 sprite.src=localAsset('particle.webp');
 choices('physics',n=>{gravity=!!n;draw()});
 $('#launch').onclick=()=>draw();
 ball.addEventListener('click',e=>draw(e.offsetX/ball.clientWidth,e.offsetY/ball.clientHeight));
 motion.addEventListener('change',()=>draw(.5,.48,false));
}

const comparison=$('.trace,.duo');
if(comparison){
 const advance=()=>{
  const rect=comparison.getBoundingClientRect();
  const t=(.96*innerHeight-rect.top)/(.63*innerHeight);
  comparison.style.setProperty('--phase',motion.matches?1:Math.max(0,Math.min(1,t)));
 };
 addEventListener('scroll',advance,{passive:true});
 addEventListener('resize',advance);motion.addEventListener('change',advance);advance();
}

// Les scènes suivent la position du document. La molette et le défilement tactile restent natifs.
function journey(docker){
 const section=$(docker?'#stack':'#promenade');
 if(!section)return;
 const fixed=section.firstElementChild,rail=$('.rail'),exhibits=[...section.querySelectorAll('.exhibit')];
 const buttons=[...section.querySelectorAll(docker?'[data-part]':'[data-stop]')];
 const diagrams=[...section.querySelectorAll('.blueprint')];
 const clamp=n=>Math.min(1,Math.max(0,n));
 let drag,measuredWidth=0,measuredHeight=0,measuredPin=0,position=null;
 const landmarks=docker?[]:[...page.querySelectorAll('.casehead,.recit,#promenade,.explain,.focus,.limits,.readnext,.nextcase,footer')];
 function remember(){
   if(scrollY<=1){position={top:true};return}
   const y=section.getBoundingClientRect().top-offset;
   if(pinned&&y<=1&&y>=-span-1 || !pinned&&y<=innerHeight*.32&&y+fixed.offsetHeight>innerHeight*.32){
     position={p:Math.max(0,last)};return;
   }
   const el=landmarks.find(el=>el.getBoundingClientRect().bottom>offset+2);
   if(el){
     const r=el.getBoundingClientRect();
     position={el,ratio:clamp((offset-r.top)/r.height)};
   }
 }
 let pinned=false,span=0,frame=0,current=-1,last=-1,offset=0;
 function paint(p){
   p=clamp(p);
   if(Math.abs(p-last)<.000001)return;
   last=p;
   const n=p*4,index=Math.round(n);
   fixed.style.setProperty('--pct',.2+.8*p);
   if(docker){
     diagrams.forEach((g,i)=>{
       const t=n-i,opacity=1-clamp((Math.abs(t)-.39)/.22);
       g.style.opacity=opacity;
       g.setAttribute('transform','scale('+(i===0?1+clamp(n-.1)*2.65:i===1&&n<1?1+clamp((.9-n)*2)*1.25:1+Math.min(.5,Math.max(-.4,t))*.35)+')');
     });
     const phase=clamp((n-.46)/.51);
     for(const g of section.querySelectorAll('.slab'))g.setAttribute('transform','translate(0 '+(Number(g.style.getPropertyValue('--lift'))*147*phase)+')');
     for(const wire of section.querySelectorAll('.wire'))wire.style.strokeDashoffset=-n*178;
   }else{
     const x=p*(rail.scrollWidth-rail.clientWidth);
     if(pinned)rail.scrollLeft=x;
     for(const [key,factor] of [['.sky',.32],['.hills',.62],['.hedge',1.16]])$(key).style.transform='translate3d('+(-x*factor)+'px,0,0)';
     fixed.style.setProperty('--turn',motion.matches?'0deg':p*420+'deg');
   }
   if(index===current)return;
   current=index;
   buttons.forEach((b,i)=>b.setAttribute('aria-current',String(i===index)));
   if(docker){
     section.querySelectorAll('.port').forEach(el=>{
       el.style.visibility=index===0?'visible':'hidden';
       el.setAttribute('tabindex',index===0?'0':'-1');
     });
     exhibits.forEach((el,i)=>{
       if(el.contains(document.activeElement)&&i!==index)buttons[i].focus({preventScroll:true});
       el.hidden=i!==index;
       if(!el.hidden&&!motion.matches)el.animate([{transform:'translateY(12px)',opacity:.55},{transform:'none',opacity:1}],{duration:280});
     });
   }else{
     $('#distance').textContent='0'+(index+1)+' / 05';
     $('#backward').disabled=index===0;$('#forward').disabled=index===4;
   }
 }
 function update(){
   frame=0;
   if(!docker&&(measuredWidth!==innerWidth||measuredHeight!==innerHeight))return;
   if(pinned)paint((offset-section.getBoundingClientRect().top)/span);
   else if(!docker)paint(rail.scrollLeft/Math.max(1,rail.scrollWidth-rail.clientWidth));
   if(!docker)remember();
 }
 function request(){if(!frame)frame=requestAnimationFrame(update)}
 function setup(){
   const prior=current,prev=position;
   const resize=!docker&&prev&&(innerWidth!==measuredWidth||pinned===motion.matches||measuredPin!==fixed.offsetHeight);
   if(!docker&&prev&&!resize&&pinned){
     measuredHeight=innerHeight;request();return
   }
   measuredWidth=innerWidth;measuredHeight=innerHeight;
   if(!docker){
     if(drag?.active&&rail.hasPointerCapture(drag.id))rail.releasePointerCapture(drag.id);
     drag=null;rail.classList.remove('pulling')
   }
   offset=header.offsetHeight;
   pinned=!motion.matches&&(docker?innerHeight>=610:innerHeight>=315);
   section.classList.toggle('scrub',pinned);
   if(docker){
     exhibits.forEach(el=>el.hidden=false);
     const needed=Math.max(...exhibits.map(el=>el.offsetHeight));
     exhibits.forEach((el,i)=>el.hidden=i!==Math.max(0,prior));
     $('.chapters').style.minHeight=needed+'px';
     if(fixed.scrollHeight>fixed.clientHeight+1||$('.cutaway').offsetHeight+$('.scopehead').offsetHeight+$('.selector').offsetHeight+5>fixed.offsetHeight){
       pinned=false;section.classList.remove('scrub')
     }
   }else if(pinned&&(rail.scrollHeight>rail.clientHeight+3||fixed.scrollHeight>fixed.clientHeight+3)){
     pinned=false;section.classList.remove('scrub')
   }
   span=docker?Math.round(Math.min((fixed.offsetHeight+offset)*.73,780)*4):Math.round(4*Math.max(fixed.offsetHeight*.63,Math.min(innerWidth*.86,fixed.offsetHeight*1.16)));
   section.style.height=pinned?'calc(100svh - var(--head) + '+span+'px)':'';
   measuredPin=fixed.offsetHeight;
   if(!docker){
     if(!pinned&&prior>=0)rail.scrollTo({left:prior*rail.clientWidth,behavior:'instant'});
     if(resize){
       const target=prev.el||section;
       const top=scrollY+target.getBoundingClientRect().top-offset;
       const inside=prev.el?prev.ratio*target.getBoundingClientRect().height:pinned?span*prev.p:0;
       window.scrollTo({top:prev.top?0:Math.max(0,top+inside),behavior:'instant'});
     }
   }
   last=-1;
   if(!pinned&&docker)paint(Math.max(0,prior)/4);else update();
   if(!docker)$('.walkhint').textContent=pinned?'Défile pour avancer':'Choisis une étape';
 }
 function go(i){
   const t=clamp(i/4);
   if(pinned)window.scrollTo({top:scrollY+section.getBoundingClientRect().top-offset+span*t,behavior:'smooth'});
   else if(docker)paint(t);
   else rail.scrollTo({left:rail.clientWidth*t*4,behavior:motion.matches?'instant':'smooth'});
 }
 buttons.forEach((b,i)=>b.onclick=()=>go(i));
 section.addEventListener('keydown',e=>{
   const i={ArrowLeft:current-1,ArrowRight:current+1,Home:0,End:4}[e.key];
   if(i===undefined||e.altKey||e.ctrlKey||e.metaKey)return;
   e.preventDefault();go(i);
   if(buttons.includes(e.target))buttons[Math.max(0,Math.min(4,i))].focus({preventScroll:true});
 });
 if(!docker){
   rail.addEventListener('pointerdown',e=>{
    if(!e.isPrimary||e.button!==0)return;
    drag={id:e.pointerId,x:e.clientX,y:e.clientY,start:current,p:last};
   });
   rail.addEventListener('pointermove',e=>{
    if(!drag||drag.id!==e.pointerId)return;
    const dx=e.clientX-drag.x,dy=e.clientY-drag.y;
    if(!drag.active){
      if(Math.max(Math.abs(dx),Math.abs(dy))<8)return;
      if(Math.abs(dy)>=Math.abs(dx)){drag=null;return}
      drag.active=true;rail.setPointerCapture(e.pointerId);rail.classList.add('pulling');
    }
    drag.dx=dx;
    if(pinned){
      const p=clamp(drag.p-dx/(rail.clientWidth*4));
      window.scrollTo({top:scrollY+section.getBoundingClientRect().top-offset+span*p,behavior:'instant'});
    }else if(!motion.matches)rail.scrollLeft=drag.start*rail.clientWidth-dx;
   });
   const release=e=>{
    if(!drag||drag.id!==e.pointerId)return;
    const {dx,active,start}=drag;drag=null;
    if(!active)return;
    const target=start-(e.type==='pointercancel'||Math.abs(dx)<rail.clientWidth*.14?0:Math.sign(dx));
    rail.classList.remove('pulling');go(target);
   };
   rail.addEventListener('pointerup',release);rail.addEventListener('pointercancel',release);
   rail.addEventListener('scroll',()=>{if(!pinned)request()},{passive:true});
   rail.addEventListener('lostpointercapture',e=>{if(e.target===rail)release(e)});
   $('#backward').onclick=()=>go(current-1);$('#forward').onclick=()=>go(current+1);
 }
 if(docker){
  const dialog=$('#directory');
  const services=Array.from(dialog.querySelectorAll('div'));
  section.querySelectorAll('.port').forEach(el=>{
   function open(){
    if(current!==0)return;
    services.forEach((d,i)=>d.hidden=i!==Number(el.dataset.service));
    dialog.showModal();
   }
   el.addEventListener('click',open);
   el.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();open()}});
  });
  dialog.addEventListener('keydown',e=>e.stopPropagation());
  dialog.addEventListener('click',e=>{
   const a=e.target.closest('a');
   if(e.target===dialog||a)dialog.close();
   if(a?.getAttribute('href')==='#stack'){
    e.preventDefault();e.stopPropagation();go(4);
   }
  });
 }
 addEventListener('scroll',request,{passive:true});
 addEventListener('resize',setup);motion.addEventListener('change',setup);
 setup();
 if(docker)document.fonts.ready.then(setup);
 else{
   const arriving=location.hash==='#promenade'&&performance.getEntriesByType('navigation')[0]?.type==='navigate';
   let moved=false;
   const mark=()=>{moved=true};
   const interrupts=['pointerdown','wheel','keydown','touchstart'];
   if(arriving)for(const type of interrupts)addEventListener(type,mark,{passive:true});
   const settle=async()=>{
     await document.fonts.ready;
     await afterPaint();
     setup();
     if(arriving&&!moved&&location.hash==='#promenade')section.scrollIntoView({behavior:'instant'});
     root.classList.add('garden-ready');
     for(const type of interrupts)removeEventListener(type,mark);
   };
   if(document.readyState==='complete')settle();else addEventListener('load',settle,{once:true})
 }
}
journey(true);journey(false);
if($('#depth')){
 const depth=$('#depth'),bars=[...$('.press').querySelectorAll('i')];
 const labels=['Court','Moyen','Long'];
 const explanations=['Avec un contexte court, il reste de la place pour garder davantage de copies d’experts sur la carte.','La conversation grandit. Le cache KV prend de la place et certaines copies d’experts peuvent être libérées.','La priorité passe au contexte. Les experts absents du cache doivent être sollicités ailleurs, par exemple en mémoire vive.'];
 function allocate(){
  const n=+depth.value;
  depth.setAttribute('aria-valuetext',labels[n]);
  $('#level').textContent=labels[n];$('#allocation').textContent=explanations[n];
  bars.forEach((bar,i)=>bar.classList.toggle('kv',i<4+5*n));
 }
 depth.oninput=allocate;allocate();
 const lanes=[...page.querySelectorAll('.lane')],modes=[...page.querySelectorAll('[data-rate]')];
 let mode=0;
 const micros=n=>Math.round(n).toLocaleString('fr-FR')+' µs';
 function compare(index,animate=true){
  mode=index;modes.forEach((b,i)=>b.setAttribute('aria-pressed',String(i===index)));
  const times=[1100/(mode===1?1.2:1),1000,140000/220/(mode===2?1.2:1)+(4096+65536)/12000];
  const critical=Math.max(...times);
  lanes.forEach((l,i)=>{
   const bar=l.querySelector('i');l.classList.toggle('hot',times[i]===critical);
   bar.getAnimations().forEach(a=>a.cancel());
   bar.style.width=times[i]/11+'%';l.querySelector('output').textContent=micros(times[i]);
   if(animate&&!motion.matches)bar.animate([{transform:'scaleX(0)'},{transform:'scaleX(1)'}],{duration:times[i],easing:'linear'});
  });
  $('#total').textContent=micros(435+critical);
  $('#diagnostic').textContent=['Le CPU termine en dernier. Les deux cartes attendent son résultat.','Le GPU 1 fixe maintenant le temps total. Le CPU a fini avant lui.','Le GPU 2 finit plus tôt. Le CPU détermine toujours le temps total.'][mode];
 }
 modes.forEach((b,i)=>b.onclick=()=>compare(i));$('#playback').onclick=()=>compare(mode);compare(0,false);
 const rig=$('.rig');
 const fill=()=>rig.style.setProperty('--fill',motion.matches?1:Math.max(0,Math.min(1,(innerHeight-rig.getBoundingClientRect().top)/(.68*innerHeight))));
 addEventListener('scroll',fill,{passive:true});motion.addEventListener('change',fill);fill();
 new IntersectionObserver(([entry],obs)=>{if(entry.isIntersecting){compare(mode);obs.disconnect()}},{threshold:.45}).observe($('.timeline'));
}

// Aligner le lien direct après le chargement des polices et la mesure des scènes.
if(location.hash==='#lemerpax'&&window===window.top&&performance.getEntriesByType('navigation')[0]?.type==='navigate'){
 let touched=false;
 for(const type of ['pointerdown','wheel','keydown'])addEventListener(type,()=>{touched=true},{once:true,passive:true});
 addEventListener('load',()=>document.fonts.ready.then(()=>requestAnimationFrame(()=>{
   if(!touched&&location.hash==='#lemerpax')$('#lemerpax')?.scrollIntoView({behavior:'instant'});
 })),{once:true});
}
