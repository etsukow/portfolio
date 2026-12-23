// Planche imprimée à la demande. Toutes les valeurs dessinées sont pédagogiques.
if (document.getElementById('token')) (()=>{
 const canvas=document.getElementById('token'), ctx=canvas.getContext('2d');
 const sheet=$('.planche'), steps=[...page.querySelectorAll('.passage')], select=$('#chapitre');
 const ink='#151613', orange='#ff5026', mint='#a2e8c1', blue='#253bcc', paper='#fff4d8', yellow='#f7df47';
 const clamp=(t)=>Math.max(0,Math.min(1,t)), lerp=(a,b,t)=>a+(b-a)*t;
 const ease=t=>clamp(t)**2*(3-2*clamp(t));
 const wave=(t,i,n)=>ease((t-i/n*.58)*2.2);
 function shape(path,fill,stroke=ink,w=3){
   if(fill){ctx.fillStyle=fill;ctx.fill(path)}
   if(stroke){ctx.strokeStyle=stroke;ctx.lineWidth=w;ctx.stroke(path)}
 }
 function box(x,y,w,h,fill,stroke=ink,b=3){
   const p=new Path2D();p.rect(x,y,w,h);shape(p,fill,stroke,b);
 }
 function disc(x,y,r,fill,stroke=ink,w=3){
   const p=new Path2D();p.arc(x,y,r,0,Math.PI*2);shape(p,fill,stroke,w);
 }
 function poly(coords,fill,stroke=ink,w=3){
   const p=new Path2D();p.moveTo(...coords[0]);for(const pt of coords.slice(1))p.lineTo(...pt);
   if(fill)p.closePath();shape(p,fill,stroke,w)
 }
 function line(x,y,x1,y1,color=ink,w=3){poly([[x,y],[x1,y1]],null,color,w)}
 function text(s,x,y,size=26,color=ink,font='mono',align='center',max=620){
   ctx.font=(font==='poster'?size+'px anton':font==='sans'?'bold '+size+'px dm-sans':size+'px ibm-plex-mono')+', sans-serif';
   ctx.fillStyle=color;ctx.textBaseline='middle';ctx.textAlign=align;ctx.fillText(s,x,y,max);
 }
 function tag(s,x,y,w,h,fill=paper,size=29){
   box(x+5,y+6,w,h,ink);box(x,y,w,h,fill);text(s,x+w/2,y+h/2+2,size,fill===ink||fill===blue?paper:ink,'sans','center',w-10)
 }
 function sphere(x,y,r,word){
   disc(x+5,y+7,r,ink);disc(x,y,r,orange,ink,3.6);
   ctx.save();ctx.translate(x,y);ctx.rotate(-.16);
   if(word)text(word,0,1,word==='se'?r*1.12:r*.76,ink,'poster','center',r*1.58);
   else if(r>14)disc(-r*.25,-r*.25,r*.29,paper,null);
   ctx.restore()
 }
 // Les décors sont des découpes de papier. La pastille est dessinée en dernier.
 const sky='#8cbaff',snow='#fff9ed',rose='#ffacc8';
 function place(x,y,a,s,draw){
   ctx.save();ctx.translate(x,y);ctx.rotate(a);ctx.scale(s,s);draw();ctx.restore()
 }
 function path(d,c,edge=ink,w=3){shape(new Path2D(d),c,edge,w)}
 function shine(x,y,r,c=ink){
   place(x,y,0,r/20,()=>path('M0 -25 Q1 -1 18 0 Q1 1 0 25 Q-1 1 -18 0 Q-1 -1 0 -25',c,null))
 }
 function paperStack(x,y,w,h,angle,fill=paper){
   place(x,y,angle,1,()=>{
    box(11,14,w,h,ink);box(5,7,w,h,snow);box(0,0,w,h,fill)
   })
 }
 function hatch(x,y,w,h,gap=8){
   for(let j=0;j<h;j+=gap)for(let k=0;k<w;k+=gap)disc(x+k+(j/gap%2)*gap/2,y+j,1.55,ink,null)
 }
 function pencil(x,y,theta,s=1){
   place(x,y,theta,s,()=>{
    path('M0 0 L58 -17 H271 V17 H58Z',paper);
    box(58,-17,172,34,yellow);box(231,-17,15,34,sky);box(246,-17,25,34,rose);
    line(59,6,230,6);line(59,11,230,11);
    path('M0 0 L23 -7 L23 7Z',ink)
   })
 }
 function cloud(x,y,s){
   place(x,y,0,s,()=>path('M-65 0Q-69 -20 -45 -19Q-20 -66 11 -29 Q33 -32 40 -16 Q71 -19 71 0Z',snow))
 }
 function bird(x,y,s){
   place(x,y,-.15,s,()=>path('M-28 0 Q-7 -4 0 10 Q5 -8 30 -9 Q11 -2 1 20 Q-7 6 -28 0',ink,null))
 }
 function skyline(t,y=270){
   const heights=[64,98,140,80,54,93,66,79,119,101,62];
   heights.forEach((v,i)=>{
    const x=45+i*49,h=v*(.8+.2*t),c=[snow,yellow,blue,paper][i%4];
    box(x+3,y-h-15,12,24,c);
    box(x,y-h,49,h,c);
    if(i%3!==0)poly([[x-4,y-h],[x+23,y-h-29],[x+54,y-h]],i%2?blue:ink);
    for(let n=0;n<Math.floor((h-6)/28);n++)for(let j=0;j<2;j++)
      box(x+9+20*j,y-h+10+26*n,10,14,c===blue?paper:ink,null);
   })
 }
 function openBook(t){
   // La ligne de pli reste fixe tandis que les immeubles se déploient.
   place(320,218,0,1,()=>{
    path('M-224 -8 Q-80 -45 0 -5 Q72 -47 224 -8 L292 136 Q88 110 0 176 Q-100 110 -292 136Z',blue,ink,5);
    for(let i=3;i>=0;i--){
     place(0,8*i,0,1,()=>path('M-210 -21 Q-80 -44 0 -6 Q80 -44 210 -21 L272 98 Q85 70 0 141 Q-85 70 -272 98Z',paper))
    }
    line(0,-6,0,140);
    path('M124 92 L155 91 L186 159 L163 148 L150 173Z',orange)
   });
   skyline(t,260);
   place(320,316,-.07,1,()=>{
    box(-216,-34,443,77,ink);box(-224,-40,443,77,snow);
    text('LE SOLEIL SE…',-3,3,58,ink,'poster');
   })
 }
 function stamp(x,y,r,c){
   place(x,y,0,r,()=>{
    box(-43,-14,86,22,c);box(-36,8,72,8,ink);
    path('M-21 -14 Q-5 -32 -23 -54 C-39 -87 39 -87 23 -54 Q5 -32 21 -14Z',c);
    path('M-13 -67Q-24 -57 -13 -50',null,snow,4)
   })
 }
 function cut(x,y,a){
  place(x,y,a,.83,()=>{
   for(const side of [-1,1]){
    place(0,0,side*.26,1,()=>{
     path('M-72 0 L-8 -6 L113 0 L20 9 L-72 7Z',snow);
     disc(-84,4,25,blue);disc(-84,4,13,mint)
    })
   }
   disc(0,0,6,yellow)
  })
 }
 function shelf(x,y,n,c,tag){
   box(x+8,y+10,n*34+33,116,ink);box(x,y,n*34+33,116,c);
   box(x+12,y+10,n*34+9,69,ink);
   for(let i=0;i<n;i++){
     const w=30,h=48+i*7%18,z=x+18+34*i;
     box(z,y+78-h,w,h,[paper,sky,rose,yellow][(i+1)%4]);
     line(z+4,y+69,z+26,y+69);
     disc(z+15,y+78-h+11,4,ink,null)
   }
   text(tag,x+17+n*17,y+99,25,c===blue?paper:ink,'sans','center',n*34+18)
 }
 const scenes=[
  t=>{
    cloud(123-42*t,98,.94);cloud(508+41*t,72,.72);
    bird(180+t*45,35,1);bird(440+65*t,112-t*32,.72);
    shine(75,35,15);shine(575,135,18);shine(223,115,12);
    openBook(t)
  },
  t=>{
    paperStack(175,172,346,180,-.065);
    place(175,172,-.065,1,()=>{
     text('FICHE',76,40,44,ink,'poster');line(27,75,316,75);
     for(let i=0;i<3;i++)line(27,99+i*23,133-i*13,99+i*23);
     line(212,154,212,15);line(185,127,318,127);
     ctx.setLineDash([6,5]);line(212,51,284,51);line(284,51,284,127);ctx.setLineDash([]);
     disc(284,51,10,blue);
    });
    place(62,49,-.105*t,1,()=>tag('Le',0,0,112,81,yellow,47));
    place(194,45,.038*t,1,()=>tag('soleil',0,0,210,81,snow,47));
    cut(111,225+80*t,-.88+.20*t);
    shine(556,221,24);shine(581,178,12)
  },
  t=>{
    const v=+$('#depth').value;
    for(let j=v;j>=0;j--)paperStack(98-j*14,71+j*18,449,277,-.05-j*.041);
    place(98,71,-.05,1,()=>{
     for(let i=0;i<4;i++)line(17,71+55*i,425,71+55*i,sky,2);
     text('Le',58,42,45,ink,'sans');box(107,16,153,53,yellow,null);
     text('soleil',184,42,51,ink,'sans');
     for(let j=0;j<3;j++){
       box(39,97+j*54,134+j*23,9,ink,null);
       box(188+j*23,97+j*54,70+j*25,9,ink,null)
     }
     path('M398 78 Q354 116 262 82 L275 101 M262 82 L286 79',null,blue,5)
    });
    for(let j=0;j<3;j++)box(68,130+j*64,41,26,[yellow,blue,rose][j]);
    pencil(278-56*t,208+95*t,.49-.66*t,1.06);
    shine(585,67,23);shine(46,283,15)
  },
  t=>{
    paperStack(55,84,241,269,-.07,blue);
    place(55,84,-.07,1,()=>{
     for(let j=0;j<2;j++)for(let i=0;i<5;i++){
       box(12+i*44,18+j*91,41,85,paper);
       stamp(32+i*44,80+j*91,.4,[sky,rose,yellow,mint][(i+j)%4])
     }
     text('10 / 512',120,237,45,paper,'poster')
    });
    paperStack(360,169,201,187,.074);
    place(360,169,.074,1,()=>{
     for(let i=0;i<10;i++){
       const a=Math.PI*i/5;place(109+Math.sin(a)*58,92-Math.cos(a)*58,a,1,()=>box(-12,-19,24,38,i%2?blue:yellow,ink,2))
     }
    });
    stamp(452,120+45*Math.sin(t*Math.PI),1.25,rose);
    shine(546,67,17);shine(326,118,20)
  },
  t=>{
    paperStack(54,44,516,328,0,paper);
    hatch(63,57,501,296);
    shelf(87,73,5,blue,'Carte 1');shelf(362,73,4,blue,'Carte 2');
    shelf(105,225,12,yellow,'Mémoire vive');
    line(61,205,565,205,ink,7)
  },
  t=>{
    cloud(133-t*25,104,1);bird(168+20*t,37,.9);
    disc(491,95,58,blue);disc(514,75,49,paper, null);
    shine(572,125,18);shine(418,43,12);
    skyline(t,290);
    place(310,220,-.06,1,()=>tag('Le soleil se…',-166,-52,332,87,snow,45));
    place(53,306,-.04,1,()=>tag('lève',0,0,230,78,yellow,44));
    place(356,299,.05,1,()=>tag('couche',0,0,231,78,paper,44));
    path('M256 319l16 16 32 -40',null,blue,10)
  },
  t=>{
    cloud(135-28*t,70,.85);bird(196,123,.85);bird(220,95,.58);
    skyline(t,272);
    const button=$('.draft'),draft=button.getAttribute('aria-pressed')==='true';
    const progress=draft?0:button.dataset.manual||motion.matches?1:ease((t-.05)/.32);
    place(63,216,-.035,1,()=>{
     box(9,10,516,164,ink);box(0,0,516,164,paper);
     text('Le soleil se lève',254,47,50,ink,'sans');
     text('sur la',99,117,49,ink,'sans');
     text('mer',245,117,49,ink,'sans');
     if(!draft){
       if(progress>0)line(186,134,186+117*clamp(progress*2),134-33*clamp(progress*2),orange,8);
       ctx.save();ctx.beginPath();ctx.rect(319,75,184*clamp((progress-.5)*2),81);ctx.clip();
       text('ville.',406,115,53,blue,'sans');ctx.restore()
     }
    });
    pencil(479+45*progress,314-12*progress,-.99-.24*progress,.74)
  }
 ];
 const routes=[
  [[324,101,75],[322,96,70],[325,92,65],[373,83,56]],
  [[489,84,53],[505,92,55],[497,113,51],[508,119,48]],
  [[451,94,49],[421,93,48],[417,91,47],[441,82,45]],
  [[328,218,43],[352,234,43],[461,270,43],[459,267,43]],
  [[324,206,46],[270,209,46],[320,212,45],[396,207,45]],
  [[317,94,65],[319,93,64],[313,94,63],[322,87,63]],
  [[364,99,69],[348,98,70],[342,98,70],[347,95,68]]
 ];
 const mix=(a,b,t)=>a.map((v,k)=>lerp(v,b[k],t));
 function cursor(i,t){
   const p=routes[i],pos=clamp(t)*(p.length-1),k=Math.min(p.length-2,Math.floor(pos));
   return mix(p[k],p[k+1],ease(pos-k))
 }
 function render(i,u){
   const reduced=motion.matches;
   const t=reduced?.83:clamp(u/.8),fade=reduced||i===steps.length-1?0:ease((u-.8)/.2);
   ctx.setTransform(canvas.width/640,0,0,canvas.height/424,0,0);
   ctx.lineJoin='round';ctx.lineCap='round';
   ctx.clearRect(0,0,640,424);
   const draw=(j,v,a,y)=>{
    if(a<=0)return;ctx.save();ctx.globalAlpha=a;ctx.translate(0,y);
    scenes[j](v);ctx.restore()
   };
   draw(i,t,1-fade,-70*fade);
   let pos=cursor(i,t);
   if(fade){
    draw(i+1,0,fade,70*(1-fade));
    pos=mix(pos,cursor(i+1,0),fade)
   }
   const [x,y,r]=pos;
   if(i===0||i>4){
    for(let k=0;k<16;k++)place(x,y,Math.PI*k/8+t*.34,r/70,()=>line(0,-78,0,-88,ink,4))
   }
   sphere(x,y,r,i>=5?'lève':'se');
   sheet.style.setProperty('--spot',100*clamp((i+u)/(steps.length-1))+'%');
 }
 const back=$('#amont'),next=$('#aval');
 let tops=[],active=-1,tick=0,dirty=true,last=-1,previous=-1;
 let lastWidth=innerWidth,anchor=null;
 const phone=matchMedia('(max-width:900px)');
 function measure(){
   const w=Math.min(1800,Math.max(640,Math.round(canvas.clientWidth*Math.min(devicePixelRatio,2))));
   if(canvas.width!==w){canvas.width=w;canvas.height=Math.round(w*424/640)}
   const offset=header.offsetHeight+(getComputedStyle(sheet.parentElement).display==='flex'&&getComputedStyle(sheet).position==='sticky'?sheet.offsetHeight:0);
   const lead=Math.max(0,innerHeight-offset)*.23;
   tops=steps.map((el,i)=>i===0?0:el.getBoundingClientRect().top+scrollY-offset-lead);
   last=-1;dirty=false
 }
 function paint(){
   tick=0;
   if(dirty)measure();
   if(lastWidth!==innerWidth){
     lastWidth=innerWidth;
     if(anchor&&steps[anchor.i]){
       const el=steps[anchor.i],stacked=getComputedStyle(sheet.parentElement).display==='flex';
       const offset=header.offsetHeight+(stacked?sheet.offsetHeight:0);
       const pos=el.getBoundingClientRect().top+scrollY+anchor.f*el.offsetHeight-offset-(innerHeight-offset)*.23;
       scrollTo({top:Math.max(0,pos+1),behavior:'instant'})
     }
   }
   const y=scrollY;
   let i=0;
   while(i+1<tops.length&&y>=tops[i+1])i++;
   const p=i===tops.length-1?clamp((y-tops[i])/Math.max(1,steps[i].offsetHeight*.62)):
           clamp((y-tops[i])/(tops[i+1]-tops[i]));
   const pane=steps[i],offset=header.offsetHeight+(getComputedStyle(sheet.parentElement).display==='flex'?sheet.offsetHeight:0);
   const ratio=(offset+(innerHeight-offset)*.23-pane.getBoundingClientRect().top)/pane.offsetHeight;
   anchor=ratio<=1?{i,f:ratio}:null;
   if(i!==active){
    active=i;sheet.dataset.stage=steps[i].id;select.selectedIndex=i;
    back.disabled=i===0;next.disabled=i===steps.length-1;
   }
   const index=motion.matches?i:i+p;
   if(index!==last||previous!==i){
    render(i,p);last=index;previous=i
   }
 }
 function updateChart(){if(!tick)tick=requestAnimationFrame(paint)}
 const reflow=()=>{dirty=true;updateChart()};
 const ro=new ResizeObserver(reflow);
 ro.observe(sheet);ro.observe($('.passages'));ro.observe(header);
 for(const type of ['resize','pageshow'])addEventListener(type,reflow);
 addEventListener('scroll',updateChart,{passive:true});
 motion.addEventListener('change',reflow);
 function go(i){
   const el=steps[i];if(!el)return;
   el.scrollIntoView({block:'start',behavior:motion.matches?'instant':'smooth'});
 }
 back.onclick=()=>go(active-1);next.onclick=()=>go(active+1);
 select.onchange=()=>go(select.selectedIndex);
 paint();
 let intervened=false;
 for(const type of ['pointerdown','wheel','keydown'])addEventListener(type,()=>{intervened=true},{once:true,passive:true});
 const draft=$('.draft');
 draft.onclick=()=>{
  const show=draft.getAttribute('aria-pressed')!=='true';
  draft.dataset.manual='yes';draft.setAttribute('aria-pressed',String(show));draft.textContent=show?'Voir la correction':'Revoir le brouillon';
  $('#mtp .phrase').textContent=show?'« Le soleil se lève sur la mer… »':'« Le soleil se lève sur la ville. »';
  reflow()
 };
 $('#depth').addEventListener('input',reflow);
 const initialHash=location.hash;
 async function settle(){
   await document.fonts.ready;
   await afterPaint();
   reflow();
   if(window===window.top&&!intervened&&location.hash===initialHash&&performance.getEntriesByType('navigation')[0]?.type==='navigate'){
     const id=initialHash.slice(1);
     if(steps.some(el=>el.id===id)||['simulateur','estimation'].includes(id)){
       document.getElementById(id).scrollIntoView({behavior:'instant'})
     }
   }
   root.classList.add('token-ready');
 }
 if(document.readyState==='complete')settle();else addEventListener('load',settle,{once:true});

 // Le temps de navigation appartient au document, y compris à chaque
 // nouveau srcdoc du fichier autonome. Un retour bfcache ouvre une visite.
 const number=$('#nombre'),freeze=$('#figer'),rate=210;
 const fmt=new Intl.NumberFormat('fr-FR');
 let origin=0,timer=0,visible=false,paused=false;
 function count(){
   clearTimeout(timer);
   if(document.hidden||paused||!visible)return;
   const elapsed=Math.max(0,performance.now()-origin);
   const value=Math.floor(elapsed*rate/1000);
   const formatted=fmt.format(value);
   if(number.children.length!==formatted.length){
     number.replaceChildren(...Array.from(formatted,digit=>{
       const unit=document.createElement('span');
       unit.className=digit.trim()?'digit':'space';
       return unit
     }))
   }
   for(let i=0;i<formatted.length;i++){
     const unit=number.children[i];if(unit.textContent!==formatted[i])unit.textContent=formatted[i]
   }
   number.style.setProperty('--digits',Math.min(phone.matches?30:16,(phone.matches?119:86)/(String(value).length+.65))+'vw');
   timer=setTimeout(count,motion.matches?1000:75);
 }
 const observe=new IntersectionObserver(([entry])=>{visible=entry.isIntersecting;count()},{rootMargin:'500px 0px'});
 observe.observe($('#estimation'));
 freeze.onclick=()=>{paused=!paused;freeze.textContent=paused?'Actualiser et reprendre':'Figer le compteur';count()};
 document.addEventListener('visibilitychange',count);
 addEventListener('pagehide',()=>clearTimeout(timer));
 addEventListener('pageshow',e=>{
   if(e.persisted){origin=performance.now();paused=false;freeze.textContent='Figer le compteur';number.textContent='0'}
   count()
 });
 motion.addEventListener('change',count);
})();
