if($('#viewer'))(()=>{
 const host=$('#viewer'),paper=$('.paper3'),upper=$('#upper'),lower=$('#lower');
 const games=[
  {name:'Pokémon X',color:'#223bc1',accent:'#55e1f1',id:'F1C7000000000001'},
  {name:'Tomodachi Life',color:'#076258',accent:'#f2dd41',id:'F1C7000000000002'},
  {name:'Pokémon Rubis Oméga',color:'#9c1933',accent:'#ff8a48',id:'F1C7000000000003'}
 ];
 const token='DEMO_000000000000000000000000001';
 let powered=true,boot=true,target=1,selected=0,game=null,suspended=null,connected=true;
 let open=1,yaw=-.17,goal=yaw,velocity=0,anim=0,stamp=0,render=null,revision=0,bootTimer;
 const active=()=>powered&&target&&!boot&&game;
 const cream='#fff4dc',black='#16141b';
 const text=(ctx,str,x,y,s,c=cream,w=480)=>{
   ctx.fillStyle=c;ctx.font='bold '+s+'px Arial,sans-serif';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText(str,x,y,w);
 };
 function rect(ctx,x,y,w,h,c){ctx.fillStyle=c;ctx.fillRect(x,y,w,h)}
 function icon(ctx,g,x,y,w,h){
  ctx.save();ctx.translate(x,y);ctx.scale(w/112,h/96);ctx.beginPath();ctx.rect(0,0,112,96);ctx.clip();
  rect(ctx,0,0,112,96,g.color);
  if(g===games[0]){
   ctx.lineWidth=13;ctx.strokeStyle=g.accent;ctx.beginPath();ctx.moveTo(24,18);ctx.lineTo(85,77);ctx.stroke();
   ctx.strokeStyle=cream;ctx.beginPath();ctx.moveTo(82,12);ctx.lineTo(21,84);ctx.stroke();
  }else if(g===games[1]){
   for(let i=0;i<3;i++){
    const y=[39,16,30][i];rect(ctx,12+i*30,y,27,84-y,i===1?g.accent:cream);
    for(let j=y+6;j<78;j+=14)for(let k=0;k<2;k++)rect(ctx,17+i*30+k*10,j,6,6,g.color);
   }
  }else{
   const face=(c,...a)=>{ctx.beginPath();for(let i=0;i<a.length;i+=2)ctx.lineTo(a[i],a[i+1]);ctx.fillStyle=c;ctx.fill()};
   face(cream,12,38,33,13,79,13,100,38,56,86);face(g.accent,12,38,56,86,42,38,56,13,70,38,100,38);
   face('#ed3853',42,38,70,38,56,86);
  }
  ctx.restore();
 }
 const tiles=Array.from(page.querySelectorAll('[data-game]'));
 tiles.forEach((b,i)=>{icon(b.querySelector('canvas').getContext('2d'),games[i],0,0,112,96);b.onclick=()=>select(i)});
 function screens(){
  const a=upper.getContext('2d'),b=lower.getContext('2d'),g=game||games[selected];
  rect(a,0,0,512,314,black);rect(b,0,0,512,388,black);
  if(powered&&target){
   if(boot){
    text(a,'JE',199,155,108);
    a.save();a.translate(329,153);a.lineWidth=7;a.strokeStyle=getComputedStyle(root).getPropertyValue('--color').trim();
    for(let arm=0;arm<4;arm++){a.rotate(Math.PI/4);a.beginPath();a.moveTo(-39,0);a.lineTo(39,0);a.stroke()}
    a.restore();text(b,'DÉMARRAGE',256,194,44);
   }else{
    rect(a,0,0,512,314,g.color);icon(a,g,151,7,210,177);
    text(a,g.name.toUpperCase(),256,216,g===games[0]?65:50);
    text(a,game?'STATUT SIMULÉ':'SÉLECTION   0'+(selected+1)+' / 03',256,281,34);
    rect(b,0,0,512,388,cream);rect(b,0,0,512,78,black);
    text(b,game?'PARTIE': 'HOME',105,40,39);
    const signal=connected?'#86efae':'#ff9779';
    text(b,'RPC',380,40,38,signal);
    b.save();b.beginPath();
    if(connected){b.fillStyle=signal;b.arc(448,40,11,0,Math.PI*2);b.fill()}
    else{b.strokeStyle=signal;b.lineWidth=5;b.moveTo(438,30);b.lineTo(458,50);b.moveTo(458,30);b.lineTo(438,50);b.stroke()}
    b.restore();
    if(!game){
     games.forEach((title,i)=>{
      const x=24+i*160;
      if(i===selected)rect(b,x-12,106,166,146,'#ff5424');
      icon(b,title,x,118,142,122);
     });
     text(b,suspended===g?'A   REPRENDRE':'A   LANCER',256,316,52,black);
    }else{
     text(b,'A   JEU SUIVANT',256,160,50,black);
     text(b,games[(selected+1)%3].name,256,222,35,black);
     rect(b,0,280,512,108,g.color);text(b,'B   MENU',256,333,48);
    }
   }
  }
  revision++;
  tiles.forEach((el,i)=>el.setAttribute('aria-pressed',String(i===selected)));
  $('#power').textContent=powered?'Éteindre':'Allumer';
  $('#fold').textContent=target?'Fermer le capot':'Ouvrir le capot';
  $('#accept').textContent=!powered?'Allumer':!target?'Ouvrir':game?'A · Suivant':suspended===g?'Reprendre':'A · Lancer';
  $('#prompt').textContent=!powered?'Console éteinte. Appuie sur Allumer.':!target?'En veille. Ouvre le capot pour reprendre.':boot?'Démarrage…':game?g.name+' · B pour quitter.':suspended===g?'Partie en pause. A pour reprendre.':'Choisis un titre puis lance-le avec A.';
  $('#run').textContent=active()?'Relancer '+g.name:'Lancer '+g.name;
  $('#link').textContent=connected?'RPC actif':'RPC coupé';
  $('#link').setAttribute('aria-pressed',String(connected));
  $('#network').textContent=connected?'Déconnecter le client':'Reconnecter le client';
  $('#pulse').disabled=!active();
  $('#silence').disabled=!last;
  $('#viewer').setAttribute('aria-description',$('#prompt').textContent);
  move();
 }

 // Timeline events are snapshots, distinct from the state of the mock session.
 const nodes=Array.from(page.querySelectorAll('#route button'));
 const mini=Array.from(page.querySelectorAll('#mini i'));
 const events=$('#events');
 const names=['Console','Relais','Bureau','Discord'];
 let last=null,shown=null,seen=0,nextBeat=0,focus=null,cursor=0;
 let timeline=[],timers=[],latest=[],lastRun=null,busyUntil=0;
 const event=(stage,title,body,payload)=>({stage,title,body,payload});
 function inspect(e){
  if(!e)return;
  $('#stamp').textContent=names[e.stage]+' · '+(e.at||'Exemple');
  $('#step').textContent=e.title;$('#why').textContent=e.body;
  $('#payload').textContent=typeof e.payload==='string'?e.payload:JSON.stringify(e.payload,null,2);
  $('#resume').hidden=!focus;
  nodes.forEach((b,i)=>b.setAttribute('aria-pressed',String(i===e.stage)));
 }
 function record(e,replay){
  const at=new Date().toLocaleTimeString('fr-FR',{hour12:false});
  const item={...e,at:(replay?'Rejeu · ':'')+at};
  latest[e.stage]=item;timeline.unshift(item);timeline.length=Math.min(8,timeline.length);
  const li=document.createElement('li'),b=document.createElement('button');
  [item.at,names[e.stage],e.title].forEach(t=>{const el=document.createElement('span');el.textContent=t;b.append(el)});
  b.onclick=()=>{focus=item;inspect(item);revealDetails()};
  li.append(b);events.prepend(li);if(events.children.length>8)events.lastChild.remove();
  if(!focus)inspect(item);
  if(e.stage===3)presence();
  nodes.forEach((el,i)=>{
   el.classList.toggle('now',e.stage===i);mini[i].classList.toggle('now',e.stage===i);
  });
  const activeNode=nodes[e.stage];activeNode.querySelector('small').textContent=e.title;
  if(!motion.matches){
   const dot=mini[e.stage];
   dot.animate([{scale:1.75},{scale:1}],{duration:420});
   if(e.stage>0&&cursor===e.stage-1){
    const from=nodes[cursor].getBoundingClientRect(),to=activeNode.getBoundingClientRect();
    const bead=document.createElement('i');bead.className='bead';activeNode.append(bead);
    const dist='translate('+(from.x-to.x)+'px,'+(from.y-to.y)+'px)';
    bead.animate([{transform:dist,opacity:1},{transform:'translate(0,0)',opacity:1}],{duration:380,easing:'ease-in-out'}).finished.then(()=>bead.remove(),()=>bead.remove());
   }
  }
  cursor=e.stage;
 }
 function sequence(items,replay=false,keep=false){
  timers.forEach(clearTimeout);timers=[];
  if(!keep||replay)focus=null;
  if(items.length>2){cursor=items[0].stage;nodes.forEach((n,i)=>{if(items.some(e=>e.stage===i))n.querySelector('small').textContent='En attente'})}
  busyUntil=Date.now()+(motion.matches?0:items.length*620);
  if(!replay&&!keep)lastRun=items;
  items.forEach((e,i)=>{
   if(!i||motion.matches)record(e,replay);
   else timers.push(setTimeout(()=>record(e,replay),620*i));
  });
 }
 function presence(){
  $('#presence').textContent=!connected?'Client déconnecté':shown?'Joue à '+shown.name:'Aucune partie';
 }
 const auth=()=>event(2,'Session ouverte','Le client de bureau présente son jeton au relais dans sa première trame WebSocket. La démo utilise un jeton fictif.',{type:'auth',token});
 const rpc=g=>event(3,'Joue à '+g.name,'Le client Rust demande à Discord de définir une activité via IPC local. Voici les champs principaux de cette activité.',{details:g.name,state:'Nintendo 3DS',assets:{large_image:'nintendo_3ds',large_text:g.name}});
 function message(g,kind,catchup=false){
  const data={type:'presence',event:kind,titleId:g.id,name:g.name,icon:''};
  if(!catchup)data.schemaVersion=1;
  return event(2,catchup?'Rattrapage':'Trame reçue',catchup?'Dès la reconnexion, le relais renvoie le titre déjà actif à cette session.':'Le relais diffuse cette trame aux clients associés au jeton. L’identifiant suffit pour retrouver le nom. Le jeton ne figure plus dans la réponse.',data);
 }
 function send(kind){
  if(!active())return;
  const g=game,same=last===g&&kind==='heartbeat';
  last=g;seen=Date.now();nextBeat=seen+10000;
  const items=[event(0,kind,kind==='heartbeat'?'La console confirme le titre. L’envoi automatique a lieu toutes les dix secondes. La commande manuelle permet de l’avancer.':'Le plugin lit l’identifiant du jeu et envoie un datagramme UDP au relais. Ici, l’identifiant de 16 chiffres hexadécimaux est fictif, même si le titre existe.',{schemaVersion:1,event:kind,titleId:g.id,token}),
  event(1,same?'Titre inchangé':'Titre résolu',same?'Le relais actualise last_seen puis s’arrête ici. Aucun doublon ne part vers Discord.':'Le relais retrouve la session à partir du jeton et associe un nom au titre. Cette vue représente son état interne.',{last_title_id:g.id,last_seen:'maintenant',clients:connected?1:0})];
  if(!same&&connected){items.push(message(g,kind),rpc(g));shown=g}
  if(!connected)items.push(event(1,'Aucun client','La session conserve le titre. Reconnecte le client pour recevoir son état actuel.','Aucune trame WebSocket envoyée.'));
  if(same)presence();
  if(!same&&connected&&!motion.matches)$('#presence').textContent='Envoi de '+g.name+'…';
  sequence(items,false,same);screens();
 }
 function expire(manual=false){
  if(!last)return;
  if(manual&&game){suspended=game;game=null}
  last=null;seen=0;
  const items=[event(1,'Délai expiré','Au premier contrôle après au moins 25 secondes de silence, le relais oublie le titre et la date du dernier contact.',{last_seen:null,last_title_id:null})];
  if(connected){shown=null;items.push(event(2,'Effacer la présence','Le client reçoit une trame WebSocket sans titre.',{type:'clear'}),event(3,'Statut effacé','Le client retire le statut via Discord IPC.','clear_activity()'))}
  presence();screens();sequence(items);
 }
 function connect(){
  connected=!connected;shown=null;
  const items=connected?[auth()]:[event(2,'Client hors ligne','Le relais retire le client de ses destinataires. Le plugin peut toujours envoyer ses datagrammes. La démo masque le statut tant que le client est déconnecté.','WebSocket fermé')];
  if(connected&&last){shown=last;items.push(message(last,'plugin_start',true),rpc(last))}
  sequence(items);presence();screens();
 }
 function silence(reason){
  presence();sequence([event(0,reason,'La démo suspend les envois. Il n’existe pas de message UDP de fin de jeu dans ce protocole. Le relais attend le prochain contrôle.', 'Aucun datagramme')],false,true);
 }
 function revealDetails(){
  const panel=$('.inspect'),box=panel.getBoundingClientRect();
  if(box.y<74||box.bottom>innerHeight)panel.scrollIntoView({block:'start',behavior:motion.matches?'instant':'smooth'});
 }
 nodes.forEach((button,i)=>button.onclick=()=>{
  focus=latest[i]||event(i,'En attente','Lance un jeu pour observer cette étape.','Aucune trame reçue.');
  inspect(focus);revealDetails();
 });
 $('#resume').onclick=()=>{focus=null;inspect(timeline[0])};
 $('#replay').onclick=()=>sequence(lastRun||[auth()],true);
 $('.follow').addEventListener('click',()=>{
  if(lastRun&&active()&&connected&&lastRun[0].stage===0)sequence(lastRun,true);
 });
 $('#network').onclick=$('#link').onclick=connect;
 $('#pulse').onclick=()=>{focus=null;send('heartbeat')};
 $('#silence').onclick=()=>expire(true);
 $('#run').onclick=()=>start(selected,true);
 setInterval(()=>{if(active()&&Date.now()>=Math.max(nextBeat,busyUntil))send('heartbeat')},250);
 setInterval(()=>{if(last&&Date.now()-seen>=25000&&!active())expire()},5000);
 function bootUp(){
  powered=true;target=1;boot=true;game=suspended=null;goal=-.17;
  clearTimeout(bootTimer);screens();
  bootTimer=setTimeout(()=>{boot=false;screens()},motion.matches?0:600);
 }
 function start(i,force=false){
  clearTimeout(bootTimer);
  const resume=suspended===games[i]&&!force;
  selected=i;game=games[i];suspended=null;boot=false;powered=true;target=1;
  send(resume?'heartbeat':'plugin_start');
 }
 function select(i){
  if(!motion.matches)tiles[(i+3)%3].animate([{transform:'translateY(4px)'},{transform:'translateY(-5px)'},{transform:'none'}],{duration:280});
  if(game){suspended=game;game=null;silence('Pause HOME')}
  clearTimeout(bootTimer);boot=false;powered=true;target=1;
  selected=(i+games.length)%games.length;screens();
 }
 function action(k){
  if(k==='power'){
   if(!powered)return bootUp();
   clearTimeout(bootTimer);powered=false;boot=false;game=suspended=null;silence('Console éteinte');
  }else if(k==='fold'){
   target=1-target;goal=-.17;
   if(!target)silence('Veille');
   else if(active())send('heartbeat');
  }else if(!target){action('fold');return}
  else if(!powered){bootUp();return}
  else if(k==='prev'||k==='next')return select(selected+(k==='prev'?-1:1));
  else if(k==='accept'){
   return start(game?(selected+1)%games.length:selected);
  }else if(k==='home'||k==='cancel'){
   if(game){suspended=k==='home'?game:null;game=null;silence(k==='home'?'Pause HOME':'Jeu quitté')}
   else if(k==='cancel')suspended=null;
   else if(suspended)return start(games.indexOf(suspended));
   else selected=0;
  }
  screens();
 }
 function draw(){
  paper.style.setProperty('--yaw',yaw+'rad');
  paper.style.setProperty('--lid',((1-open)*180+open*18)+'deg');
  paper.style.top=(50-(1-open)*20)+'%';
  paper.classList.toggle('closed',open<.012);
  paper.classList.toggle('outside',open<.49);
  host.dataset.open=String(!!target);
  host.dataset.rotation=yaw.toFixed(2);
  if(render&&host.hasAttribute('data-3d'))render.draw(open,yaw,revision);
 }
 window.drawDevice=draw;
 function tick(time){
  const dt=Math.max(.001,Math.min(.032,(time-stamp)*.001));stamp=time;
  velocity+=(target-open)*235*dt;
  velocity*=Math.exp(-20*dt);open+=velocity*dt;
  if(open<0){open=0;velocity=0}
  yaw+=(goal-yaw)*(1-Math.exp(-14*dt));
  if(motion.matches||Math.abs(target-open)+Math.abs(velocity)+Math.abs(goal-yaw)<.003){
   open=target;velocity=0;yaw=goal;anim=0;
  }else anim=requestAnimationFrame(tick);
  draw();
 }
 function move(){
  if(!anim){stamp=performance.now();anim=requestAnimationFrame(tick)}
 }
 for(const id of ['fold','power','prev','next','accept','cancel','home'])$('#'+id).onclick=()=>action(id);
 host.onkeydown=e=>{
  if(e.ctrlKey||e.altKey||e.metaKey)return;
  const key={arrowleft:'prev',arrowup:'prev',arrowright:'next',arrowdown:'next',a:'accept',b:'cancel',escape:'cancel',enter:'accept',' ':'accept',h:'home',v:'fold'}[e.key.toLowerCase()];
  if(key){e.preventDefault();action(key)}
  if(e.key.toLowerCase()==='r'){goal=goal<0?.65:-.65;move()}
 };
 let drag;
 host.onpointerdown=e=>{
  if(!e.isPrimary||e.button!==0)return;
  drag={x:e.clientX,y:e.clientY,yaw:goal,moved:false};host.setPointerCapture(e.pointerId);
 };
 host.onpointermove=e=>{
  if(!drag||!e.isPrimary)return;
  const dx=e.clientX-drag.x,dy=e.clientY-drag.y;
  if(Math.abs(dx)+Math.abs(dy)>7)drag.moved=true;
  if(drag.moved&&Math.abs(dx)>Math.abs(dy)){goal=Math.max(-1.25,Math.min(1.25,drag.yaw+dx*4/host.clientWidth));move()}
 };
 host.onpointercancel=()=>{drag=null};
 host.onpointerup=e=>{
   if(!drag||!e.isPrimary)return;
   const moved=drag.moved;drag=null;
   if(moved)return;
   if(!target)return action('fold');
   const box=host.getBoundingClientRect(),x=(e.clientX-box.x)/box.width,y=(e.clientY-box.y)/box.height;
   let k;
   if(host.hasAttribute('data-3d'))k=render.hit(x,y);
   else{
    const r=lower.getBoundingClientRect(),u=(e.clientX-r.left)/r.width,v=(e.clientY-r.top)/r.height;
    if(u>=0&&u<=1&&v>=0&&v<=1)k=[u,v];
    else k=y<.5?'fold':u<0?(u<-.24?'prev':'next'):u>1?(v>.45?'cancel':'accept'):'home';
   }
   if(Array.isArray(k)){
    const [u,v]=k;
    if(!powered)return action('power');
    if(!game&&v<.69){const i=Math.min(2,Math.floor(u*3));if(i!==selected)return select(i)}
    k=game&&v>.72?'cancel':'accept';
   }
   if(k)action(k);
 };
 new ResizeObserver(draw).observe(host);
 sequence([auth()]);bootUp();
 async function loadModel(){
  if(!window.WebGL2RenderingContext)return;
  await new Promise((ok,no)=>{
    const script=document.createElement('script');
    script.onload=ok;script.onerror=no;
    script.src=localAsset('viewer.js');document.head.append(script);
  });
  const bytes=window.inlineFiles?Uint8Array.from(atob(window.inlineFiles.model),c=>c.charCodeAt(0)).buffer:null;
  render=await window.init3ds(host,bytes);
  if(render){host.setAttribute('data-3d','true');draw()}
 }
 loadModel().catch(()=>{host.removeAttribute('data-3d');host.querySelector('.gpu')?.remove()});
})();
