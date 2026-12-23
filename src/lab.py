from .icons import pointer, replay

def lab():
    return f"""<article class="case luma"><div class="casehead hero" id="console">
<div class="folio mono"><a href="index.html#p0">{pointer(180)} Projets</a><span>01 / 05 · Simulation locale</span></div>
<div class="labgrid">
<div class="labtitle"><div class="mono">Plugin 3DS + Discord</div><h1>Luma3DS RPC</h1></div>
<div class="stage">
<div class="powerrow"><button id="power">Éteindre</button><button id="fold">Fermer le capot</button></div>
<div id="viewer" role="group" tabindex="0" aria-label="Console interactive. Flèches pour naviguer, A pour valider, B pour revenir, H pour le menu, V pour la veille et R pour tourner.">
<div class="paper3" aria-hidden="true">
<div class="base3"><canvas id="lower" width="512" height="388"></canvas></div><div class="lid"><div class="front"><canvas id="upper" width="512" height="314"></canvas></div><div class="back"></div></div></div>
</div>
<div class="padrow"><button id="prev" aria-label="Précédent">{pointer(180)}</button><button id="next" aria-label="Suivant">{pointer()}</button><button id="home">Home</button><button id="cancel" aria-label="B, retour">B</button><button id="accept">A · Lancer</button></div>
</div>
<div class="picker">
<p class="instruction" id="prompt" aria-live="polite">Choisis un titre puis lance-le avec A.</p>
<div class="games" role="group" aria-label="Titres pour le statut simulé">
<button data-game="0"><canvas width="112" height="96"></canvas>Pokémon X</button>
<button data-game="1"><canvas width="112" height="96"></canvas>Tomodachi Life</button>
<button data-game="2"><canvas width="112" height="96"></canvas>Pokémon Rubis Oméga</button>
</div>
<div class="live"><div class="mono"><span>Discord</span><button id="link">RPC actif</button></div>
<strong id="presence" role="status">Aucune partie</strong>
<a class="follow" href="#protocole"><span>Suivre le paquet {pointer(90)}</span><span id="mini" aria-hidden="true"><i></i><i></i><i></i><i></i></span></a>
</div></div>
</div>
<details class="manual"><summary>Comment changer de jeu et manipuler la console ?</summary><p>Glisse horizontalement pour tourner la console. Touche une icône sur l’écran du bas puis touche-la à nouveau pour lancer le titre. La croix et les flèches changent de sélection. A lance le titre sélectionné. Une fois le statut affiché, A passe au jeu suivant. B revient au menu. HOME met la partie en pause. Touche le capot pour le fermer ou le rouvrir.</p><p>Au clavier, place le focus sur la console. Utilise les flèches, A ou Entrée, B ou Échap, H pour HOME, V pour le capot et R pour la rotation. Tous les boutons extérieurs fonctionnent aussi au clavier.</p><p>Les trois noms de jeux sont réels. Les icônes sont originales et les identifiants de démonstration sont fictifs. Aucun jeu n’est exécuté. La démo fonctionne dans ton navigateur, sans connexion à Discord, à une console ou à un serveur de jeu.</p></details>
</div>
<section id="protocole">
<div class="protocol-title"><h2>Le trajet du paquet</h2><button id="replay">{replay} Rejouer</button></div>
<p class="exintro">Le plugin envoie le titre par UDP. Le relais le transmet au client de bureau, qui met à jour Discord. Touche une étape pour lire les données.</p>
<div class="ops"><button id="run">Lancer Pokémon X</button><button id="pulse">Envoyer un heartbeat</button><button id="silence">Simuler 25 s de silence</button><button id="network">Déconnecter le client</button></div>
<div id="route" aria-label="Étapes de la présence simulée">
<button><span class="mono">01 / Plugin</span><b>Console</b><small>Au repos</small></button>
<button><span class="mono">02 / UDP · 5005</span><b>Relais</b><small>En attente</small></button>
<button><span class="mono">03 / WebSocket</span><b>Bureau</b><small>Authentifié</small></button>
<button><span class="mono">04 / IPC local</span><b>Discord</b><small>Sans activité</small></button>
</div>
<div class="inspect"><div><div class="mono" id="stamp"></div><h3 id="step"></h3><p id="why"></p><button id="resume">Suivre en direct</button></div><pre id="payload" aria-label="Exemple de données"></pre></div>
<div class="log"><h3>Chronologie</h3><ol id="events"></ol></div>
<div class="bottomnav"><a href="#console">{pointer(-90)} Revenir à la console</a><span class="mono">Simulation · Données fictives</span></div>
</section>
<section class="explain" id="mecanique"><h2>À chacun sa partie</h2><p>Deux personnes peuvent jouer au même jeu. L’identifiant du titre ne suffit donc pas pour trouver le bon ordinateur. C’est le jeton de la session qui fait le lien.</p>
<ol><li><span class="mono">01 / Installation</span><h3>Le jeton</h3><p>Au premier lancement, l’application obtient un jeton via HTTP. Le serveur l’intègre au plugin .3gx personnalisé, à copier sur la carte SD. La simulation commence après cette étape.</p></li>
<li><span class="mono">02 / Connexion</span><h3>La session</h3><p>Le client Tauri envoie auth et ce même jeton dans sa première trame WebSocket. Si la console joue déjà, le relais peut renvoyer le titre en cours dès la connexion.</p></li>
<li><span class="mono">03 / Activité</span><h3>La présence</h3><p>Le relais Python normalise l’identifiant et résout le titre. Le client Rust reçoit le nom, conserve l’heure de début de partie et demande à Discord de mettre à jour l’activité.</p></li></ol></section>
<section class="focus"><div><h2>Quand la console se tait</h2><p>Le plugin envoie un heartbeat toutes les 10 secondes. Le serveur note l’heure, mais ne rediffuse pas deux fois le même jeu. Il vérifie les sessions toutes les 5 secondes. À partir de 25 secondes sans nouvelles, il envoie clear au client connecté.</p></div>
<div><p>Dans cette démo, HOME ou la fermeture du capot simule une interruption des paquets. Le statut persiste jusqu’au contrôle. Reprends la partie pour voir la différence entre un titre encore connu du relais et un titre oublié.</p><p>Les animations ralentissent le trajet pour rendre chaque étape lisible. Le bouton de silence avance directement au contrôle d’expiration. Le rejeu montre la séquence sans modifier la session.</p></div></section>
"""
