"""Récits personnels pour les quatre premières fiches."""
from html import escape

recits=[
("Une ligne sous mon pseudo",
 "J’aime bien laisser des traces de ce que je fais sur les réseaux. Voir qu’un ami a lancé un jeu auquel j’ai passé des heures, ça me donne tout de suite quelque chose à lui dire. J’avais envie que ma 3DS puisse faire ça aussi.",
 "Si j’ouvre Pokémon X, la console sait très bien quel jeu elle vient de lancer. Mon ordinateur, lui, n’a rien vu passer. Et c’est pourtant sur cet ordinateur que Discord attend qu’une application lui décrive ma partie.",
 "Je me suis amusé à faire voyager le minimum nécessaire. Le plugin lit un identifiant. Le relais retrouve le nom du jeu et la bonne session. L’application sur le bureau peut enfin écrire « Joue à Pokémon X ». Le morceau que je préfère, c’est tout ce qui doit continuer à fonctionner quand je ne touche plus à rien.",
 "Essaie de fermer la console. La ligne reste là un moment. C’est volontaire. Je veux pouvoir rater un message sans faire croire à tout le monde que j’ai arrêté de jouer."),
("Encore une recherche",
 "J’ai configuré un serveur Seerr et Jellyfin que je partage avec mes amis. Ajouter un film était déjà possible. Ce qui me gênait, c’était le moment où il fallait quitter Letterboxd pour le faire.",
 "Je suis sur la fiche. J’ai le titre, l’année, la critique qui m’a donné envie de le voir. Et là, pour savoir si on peut le regarder, je dois ouvrir un autre onglet et retaper le titre que j’ai sous les yeux. S’il manque, je dois encore vérifier qu’une demande n’est pas déjà partie.",
 "J’ai voulu garder cette décision au même endroit. Dans la démo, « La Dernière Bobine » est un film inventé. Au début, le billet propose de le demander. Après le clic, le message de confirmation prend la place du formulaire. Quand le film devient disponible, le talon ouvre la lecture.",
 "Ces trois vues viennent du module de l’extension exécuté localement. Les réponses sont simulées, pour pouvoir montrer tout le parcours sans ouvrir notre bibliothèque."),
("Un carré de dix pixels",
 "À l’IUT, on avait une situation d’apprentissage et d’évaluation autour des particules. Je découvrais Go et Ebitengine. J’avais surtout besoin de comprendre ce qu’on demandait exactement à la bibliothèque de faire à chaque image.",
 "Le plus simple, pour moi, c’est de partir d’un seul carré. Je le place au milieu de la fenêtre. J’ajoute la vitesse à sa position. Quand il arrive à droite, j’inverse le signe de sa vitesse horizontale. Je peux suivre ce petit calcul du doigt sur l’écran.",
 "Avec plusieurs particules, on obtient vite quelque chose de joli. Avec une seule, je vois aussi ce que j’ai oublié de prendre en compte, comme la largeur du dessin quand il arrive contre un mur.",
 "La démo du portfolio reprend cette idée dans le navigateur. Touche le terrain près d’un angle et relance avec la gravité. La différence se lit dans la trace."),
("Un jardin pour Farah",
 "Pour le portfolio de Farah, je me suis posé une question un peu déraisonnable. Comment réussir à capturer la beauté de celle que j’aime dans une page web ?",
 "Je pouvais commencer par les projets qu’elle voulait montrer. Mais ça me disait très peu de choses sur la façon dont on devait arriver jusqu’à eux. J’ai pensé à ses fleurs préférées, à ses habitudes, à ces petits détails qui font que je reconnaîtrais quelque chose d’elle même si son prénom n’était écrit nulle part.",
 "Le jardin m’a donné une direction. J’avais envie qu’on puisse y entrer, prendre le temps de regarder, s’arrêter à la galerie puis repartir. En faisant glisser le paysage sur le côté, je pouvais laisser un bout du décor précédent dans le champ pendant que le suivant apparaissait.",
 "C’est ce passage que j’ai voulu refaire ici avec les couleurs d’Affiche. Sur le site de Farah, les travaux sont les siens. Mon rôle a été de développer la promenade qui permet de les découvrir."),
]

def recit(i):
    titre,lead,*suite=recits[i]
    return ('<section class="recit"><div><span class="mono">Carnet de projet / 0'+str(i+1)+'</span><h2>'+escape(titre)+'</h2></div><div><p>'+escape(lead)+'</p>'+''.join('<p>'+escape(body)+'</p>' for body in suite)+'</div></section>')
