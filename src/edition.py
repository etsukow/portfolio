from .icons import pointer, replay, star, close

def stack(arrow):
    rows=[
      ("Inférence locale","Basalt · Python","Tester une répartition du calcul entre deux GPU.","jujou.html","Jujou"),
      ("Systèmes","C · Python · Rust","Du titre lu sur la console au statut Discord.","luma.html","Luma3DS RPC"),
      ("Interfaces web","React · TypeScript · Next.js","Adapter une promenade à la largeur de l’écran.","farah.html#promenade","Farah"),
      ("Extensions","JavaScript · CSS","Afficher la disponibilité d’un film sur sa fiche.","jelly.html","Jellyboxd"),
      ("Simulation","Go · Ebitengine","Repérer l’instant où une particule change de direction.","particules.html","sae_go"),
      ("Logiciel industriel","C# · .NET · WPF","Faire évoluer une application et vérifier ses usages.","#lemerpax","Lemerpax")]
    items=''.join(f'<a href="{href}"><span class="mono">0{i} / {field}</span><b>{tools}</b><span>{detail}</span><strong>{name} {arrow(-45)}</strong></a>' for i,(field,tools,detail,href,name) in enumerate(rows,1))
    return f"""<section id="outils"><div class="stacktitle"><h2>Mes outils</h2><span class="mono">Outils par usage / 06</span></div><div class="indexstack">{items}</div></section>"""

def job():
    return """<section id="lemerpax"><div class="worktitle"><div class="mono">Depuis janvier 2025 · Alternance</div>
<h2>Lemerpax</h2><p>Je prépare mon diplôme d’ingénieur en informatique à Polytech Nantes, en spécialité Data et IA. En entreprise, je travaille surtout sur des applications de bureau en environnement industriel.</p></div>
<div class="worknotes"><div class="mono">Carnet d’alternance</div>
<h3>Reprendre l’existant</h3><p>Avant de modifier un écran, j’essaie de comprendre le geste que la personne a l’habitude de faire. C’est mon point de départ pour moderniser une interface WPF et son code C# sur .NET.</p>
<h3>Rendre le test utile</h3><p>Je travaille en cycle en V. Dès que je précise un besoin, je réfléchis à la façon dont je pourrai en vérifier le respect. Un cas de test oblige à préciser le point de départ, l’action et le résultat attendu.</p>
<h3>Partager la vérification</h3><p>Je travaille aussi sur l’outillage CI/CD. Ce que j’apprends en automatisant une vérification, c’est à rendre son résultat compréhensible pour la prochaine personne qui devra corriger le code.</p>
</div></section>"""

def garden():
    slides=[
      ('Garden','Entrer au jardin','Le paysage part vers la gauche. Le menu reste à portée de main pendant toute la traversée.'),
      ('About','Planter le décor','Le fond parcourt 32 pixels quand le texte en parcourt 100. Ce léger retard donne de la profondeur à la scène.'),
      ('Work','Étendre la galerie','Sur le site, la galerie occupe plus de place que les autres étapes. Le navigateur mesure la largeur réelle de l’ensemble.'),
      ('Café','Ralentir le regard','Les fleurs du premier plan filent plus vite que le texte. Le regard peut rester sur la page qui passe derrière elles.'),
      ('Contact','Sortir du jardin','Le dernier repère marque la fin du ruban. Sur le site mobile de Farah, les cinq étapes se lisent de haut en bas.')]
    buttons=''.join(f'<button aria-label="{i+1} · {name}" data-stop="{i}"><span class="stop-label" data-label="{name}"><span>{name}</span></span></button>' for i,(name,_,_) in enumerate(slides))
    pages=''.join(f'<div class="leaf"><div><span class="mono">0{i+1} / 05 · {name}</span><h2>{title}</h2><p>{body}</p></div><div class="print print{i}" aria-hidden="true"><i></i><b></b><em>{star if i==2 else ""}</em><s></s></div></div>' for i,(name,title,body) in enumerate(slides))
    return f"""<section id="promenade" aria-label="Le jardin en cinq étapes"><div class="pin">
<div class="wander"><div class="mono">Farah / La promenade</div><a href="#mecanique">Passer {pointer(90)}</a></div>
<div class="stops" role="group" aria-label="Choisir une étape">{buttons}</div>
<div class="panorama"><div class="sky" aria-hidden="true"></div><div class="hills" aria-hidden="true"></div>
<div class="rail" tabindex="0" role="region" aria-label="Cinq étapes du jardin. Utilise les flèches gauche et droite.">{pages}</div>
<div class="hedge" aria-hidden="true"></div></div>
<div class="walkbar"><button id="backward" aria-label="Étape précédente">{pointer(180)}</button><span class="walkhint">Défile pour avancer</span><output id="distance">01 / 05</output><button id="forward" aria-label="Étape suivante">{pointer()}</button></div><div class="walkmeter"></div>
</div></section>"""

def stripes():
    return '<div class="stripes" aria-hidden="true">'+''.join(f'<i style="--i:{i}"></i>' for i in range(18))+'</div>'

from .token import journey
from .article import title as headline

def jujou(arrow):
    return journey(arrow,stripes)+f"""<section id="simulateur"><div class="simtitle"><div class="mono">Pour aller plus loin · Basalt-Sim</div><h2>Qui finit en dernier&nbsp;?</h2>
<p>Pour finir la page du livre, il faut toutes les empreintes. Que se passe-t-il si j’accélère un tampon qui finit déjà en avance ?</p><p>Essaie avec le processeur (CPU) ou la deuxième carte graphique (GPU 2). Les durées sont en millionièmes de seconde, notés µs.</p></div>
<div class="sim"><div class="speed" role="group" aria-label="Variante du scénario"><button data-rate="0">Référence</button><button data-rate="1">CPU +20 %</button><button data-rate="2">GPU 2 +20 %</button></div>
<div class="timeline"><div class="mono">Départ · 250 µs</div>
{''.join(f'<div class="lane"><b>{name}</b><div><i></i></div><output></output></div>' for name in ['CPU','GPU 1','GPU 2'])}
<div class="mono">Sortie · 185 µs</div></div>
<div class="simresult" role="status"><strong id="total"></strong><p id="diagnostic"></p></div>
<button id="playback">{replay} Rejouer le calcul</button></div>
<p class="caveat">Cette adaptation de l’exemple hors ligne de Basalt-Sim utilise des durées synthétiques. Les variantes sont indépendantes. Les résultats ne mesurent ni le débit de Jujou ni un gain en production.</p></section>
<section class="limits"><h2>Et dans la vraie vie ?</h2><div><p>C’est ce qui me plaît avec Jujou. Je peux tester une idée sur mon propre PC et vérifier si ma réponse arrive plus vite. Je raconte dans le blog pourquoi le résultat m’a surpris.</p>
<div class="outlinks"><a class="source" href="https://github.com/jesdga95/basalt/blob/main/docs/models/mistral5.md">Mistral 5 dans Basalt {arrow(-45)}</a><a class="source" href="https://github.com/etsukow/basalt">Mon fork de Basalt {arrow(-45)}</a></div></div></section>
<section id="estimation" aria-labelledby="titre-compte">
<div class="mono"><span>Jujou / En solo</span><span>Environ 210 tokens/s</span></div>
<h2 id="titre-compte">Depuis que tu es sur cette page, Jujou aurait pu générer</h2>
<div class="compte"><span id="nombre" aria-live="off">0</span><span>tokens.</span></div>
<div class="preuve"><p>Estimation à débit constant. Mon banc du 23 décembre 2026 a mesuré 211,45 tokens par seconde pendant l’écriture d’une seule réponse. La vitesse dépend notamment du contexte et de la demande. Ici, seul le temps passe. Aucun modèle ne tourne dans la page.</p>
<button type="button" id="figer">Figer le compteur</button></div></section>
<a class="readnext" href="basalt-sim.html"><span class="mono">Sur le blog · Basalt-Sim</span><strong>{headline}</strong>{arrow()}</a>
<a class="nextcase" href="luma.html"><span class="mono">Projet suivant</span><strong>Luma3DS RPC</strong>{arrow()}</a></article>"""

def docker():
    steps=[
      ('Vue d’ensemble','Ma stack','Je sépare les rôles avec Docker. Chaque conteneur isole un processus avec ses fichiers et ses dépendances. Les conteneurs Linux d’une même machine partagent son noyau.','Schéma pédagogique · Touche une boîte pour l’explorer.',''),
      ('Image','Dans la boîte','Pour le site de Farah, Node construit les pages Next.js. Seuls les fichiers exportés passent dans l’image finale avec Nginx. Démarrer un conteneur à partir de cette image lance le serveur web.','Voir le jardin','farah.html#promenade'),
      ('Exécution','Deux métiers','Le projet 3DS contient aussi de quoi fabriquer le plugin. Les outils de compilation produisent le fichier pour la console. Le serveur Python reste à l’écoute des messages.','Voir le projet 3DS','luma.html'),
      ('Réseau','Du jeu au statut','Sur un réseau Docker dédié, les services se trouvent par leur nom. Ici, le relais reçoit aussi les messages UDP de la 3DS et répond au client de bureau par WebSocket.','Suivre un paquet','luma.html#protocole'),
      ('Volume','Ce qui reste','Pour garder le catalogue d’une bibliothèque vidéo, on peut le placer dans un volume. À la mise à jour du service, le nouveau conteneur retrouve les données en montant le même volume.','Voir Jellyboxd','jelly.html')]
    controls=''.join(f'<button data-part="{i}" aria-label="{i+1} · {step[0]}">0{i+1}</button>' for i,step in enumerate(steps))
    copy=''.join(f'<div class="exhibit"><div class="mono">0{i+1} / 05 · {tag}</div><h2>{name}</h2><p>{blurb}</p>'+ (f'<a class="source" href="{link}">{cta} {pointer(-45)}</a>' if link else f'<small>{cta}</small>')+'</div>' for i,(tag,name,blurb,cta,link) in enumerate(steps))
    def box(x,y,title,clr,sub=''):
        return f"""<g transform="translate({x} {y})"><path d="M-94 -24 0 -66 94 -24 0 18Z" fill="{clr}"/><path d="M-94 -24 0 18 94 -24V22L0 64 -94 22Z" fill="#f7eedc"/><path d="M0 18 94 -24V22L0 64Z" fill="{clr}"/><path d="M-82 -8v21m12-16v21m12-16v21m12-16v21m12-16v21m12-16v21"/><text y="-18">{title}</text><text class="sub" y="-1">{sub}</text></g>"""
    mint='#a2e8c1'
    boxes=[('LibreChat','Dialogue'),('Jellyfin','Vidéos'),('Seerr','Demandes'),('Audio','Livres'),('Farah','Site web'),('3DS','Relais'),('Portfolio','Site web'),('Recherche','Index'),('Données','Stockage')]
    city=''.join(box((i%3-1)*191+(i//3-1)*-48,(i//3-1)*146+(i%3-1)*24,n,'#ff542e' if i==4 else mint if i in (0,5,6) else '#f7eedc',s) for i,(n,s) in enumerate(boxes) if i!=4)+box(0,0,'Farah','#ff542e','Site web')
    city+=''.join(f'<g class="port" role="button" tabindex="0" data-service="{i}" aria-label="Explorer {n} · {sub}" transform="translate({(i%3-1)*191+(i//3-1)*-48} {(i//3-1)*146+(i%3-1)*24})"><path d="M-94 -24 0 -66 94 -24V22L0 64 -94 22Z"/></g>' for i,(n,sub) in enumerate(boxes))
    cut=''.join(f'<g class="slab" style="--lift:{i}">{box(0,0,title,clr,sub)}</g>' for i,(title,clr,sub) in enumerate([('Nginx','#ff542e','Processus'),('Pages',mint,'HTML · CSS · JS'),('Alpine','#f7eedc','Base Linux')],-1))
    build=box(-161,20,'devkitARM',mint,'Compiler')+box(161,20,'Python','#ff542e','Relayer')+'<text y="-107">Plugin 3DS</text><path d="M-161 -54V-114H-84 M84 -114H161V-54" class="wire"/><text y="143">Construction / Exécution</text>'
    net=box(-214,0,'3DS','#f7eedc','Plugin')+box(0,0,'Python','#ff542e','Relais')+box(214,0,'Bureau',mint,'Tauri')+'<path class="wire" d="M-214 -78V-142H0V-78 M0 78V142H214V78"/><text x="-105" y="-161">UDP</text><text x="109" y="177">WebSocket</text><path d="M-10 -90L0 -78 10 -90M204 90L214 78 224 90" stroke="#fff2d6" stroke-width="5"/>'
    vol=box(-163,-74,'Avant','#f7eedc','Conteneur')+box(163,-74,'Après','#ff542e','Conteneur')+box(0,119,'Volume',mint,'Catalogue')+'<path class="wire" d="M-163 0V98H-104 M104 98H163V0"/>'
    diagrams=''.join(f'<g class="blueprint">{d}</g>' for d in [city,cut,build,net,vol])
    return f"""<section id="stack" aria-label="Ma stack et Docker"><div class="scope">
<div class="scopehead"><span class="mono">Docker / Vue en coupe</span><a href="#outils">Accéder aux outils {pointer(90)}</a></div>
<div class="cutaway"><div class="scene">
<svg viewBox="-355 -257 710 514" role="group" aria-label="Conteneurs et composants">{diagrams}</svg></div>
<div class="chapters">{copy}</div></div>{directory()}
<div class="selector" role="group" aria-label="Étapes de la visite Docker">{controls}<div><i></i></div></div>
</div></section>"""

def directory():
    items=[
    ('LibreChat','Interface de conversation','La conversation se déroule dans l’interface web. La génération du texte est un autre métier, celui du moteur d’inférence. Cette séparation permet de travailler sur Jujou indépendamment de l’interface.','Jujou','jujou.html'),
    ('Jellyfin','Bibliothèque vidéo','Jellyfin organise les médias. L’extension Jellyboxd accède à la disponibilité d’un titre depuis la fiche du film. Le navigateur, l’extension et le serveur jouent chacun un rôle différent.','Jellyboxd','jelly.html'),
    ('Seerr','Demandes de films','Quand un titre manque à la bibliothèque, Seerr prend en charge les demandes. La démo de Jellyboxd reproduit les états à partir de captures, sans transmettre de demande.','Voir les états','jelly.html'),
    ('Audio','Livres audio','Un serveur de livres audio organise les fichiers pour la lecture. Le catalogue et la progression sont de bons exemples de données que l’on veut retrouver après avoir remplacé le conteneur.','Comprendre les volumes','#stack'),
    ('Farah','Next.js · Nginx','Node.js sert à construire le site. Le navigateur reçoit ensuite les pages statiques et le JavaScript qui anime la promenade. Nginx peut les servir sans exécuter Next.js à chaque visite.','Parcourir le jardin','farah.html#promenade'),
    ('3DS','Python · devkitARM','Dans le projet Luma3DS RPC, le relais associe les consoles aux clients de bureau. Un environnement de compilation permet aussi de construire le plugin destiné à la console.','Suivre le paquet','luma.html#protocole'),
    ('Portfolio','Python · Nginx','Le Dockerfile du portfolio sépare la construction avec Python et la diffusion des fichiers par Nginx. Le navigateur reçoit les pages statiques, le CSS et le JavaScript.','Dockerfile public','https://github.com/etsukow/portfolio/blob/main/Dockerfile'),
    ('Recherche','Indexation','Un index de recherche prépare des données pour retrouver rapidement un contenu. Il peut être reconstruit à partir de la source. C’est une raison de distinguer le service de recherche du stockage principal.','Voir les outils','#outils'),
    ('Données','Persistance','Un conteneur a sa propre couche de fichiers modifiable. Si on le supprime, cette couche disparaît. Un volume distinct garde les données que le prochain conteneur devra retrouver.','Comprendre les volumes','#stack')]
    return f'<dialog id="directory" aria-label="Rôles des services"><form method="dialog"><button aria-label="Fermer">{close}</button></form>'+''.join(f'<div hidden><span class="mono">0{i+1} / 09 · {tag}</span><h2>{title}</h2><p>{body}</p><a class="source" href="{link}">{label} {pointer(-45)}</a></div>' for i,(title,tag,body,label,link) in enumerate(items))+'</dialog>'
