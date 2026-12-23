from dataclasses import dataclass

github = "https://github.com/etsukow"

@dataclass(frozen=True)
class Project:
    slug: str
    name: str
    repo: str
    stack: str
    intro: str
    heading: str
    text: str
    steps: tuple[tuple[str,str], ...]
    limit: str
    revision: str
    path: str

projects = [
 Project("luma","Luma3DS RPC","Luma3DS-Plugin-DiscordRPC","C · Python · Rust · Svelte",
 "J’aime bien qu’on puisse voir ce que je fais sur les réseaux. Un jour, je me suis demandé comment faire apparaître sur Discord le jeu lancé sur ma 3DS.",
 "À chacun sa partie",
 "La console connaît l’identifiant du jeu. Discord tourne sur une autre machine. Et si deux consoles envoient le même identifiant au même serveur, le titre ne dit rien sur la personne qui joue. Le lien se crée dès l’installation.",
 (("3DS","L’application récupère un jeton et un plugin .3gx personnalisé à copier sur la carte SD. Le plugin envoie le jeton et l’identifiant du jeu par UDP."),
 ("Relais","Le serveur Python retrouve la session associée au jeton. Il normalise l’identifiant et cherche le nom et l’icône du titre avant de transmettre le changement par WebSocket."),
 ("Discord","Le client Tauri, avec son interface Svelte et sa partie Rust, reçoit la présence et met à jour Discord via RPC. Quand le relais signale la fin de la partie, le client efface le statut.")),
 "Le plugin est en développement. Le dépôt signale des plantages possibles sur certains titres avec UsePrivateMemory. Cette simulation illustre le chemin des messages. Elle ne permet pas de vérifier la compatibilité d’un jeu sur une console réelle.",
 "27ecd8b1871e71ef5392aa7e66225230cd61e5c8","server/main.py"),
 Project("jelly","Jellyboxd","jellyboxd","JavaScript · Manifest V3 · Seerr",
 "J’ai configuré Seerr et Jellyfin pour mes amis et moi. Je voulais qu’on puisse demander un film à l’endroit même où on vient de le découvrir, sur Letterboxd.",
 "Le film est déjà là ?",
 "Sur la fiche, je veux d’abord savoir si le film est déjà chez nous. Si oui, j’ouvre le lecteur. Sinon, je regarde si quelqu’un l’a demandé avant moi. Cette distinction change complètement le bouton dont j’ai besoin.",
 (("Letterboxd","Le script de contenu cherche l’identifiant TMDB dans la fiche. Sur une critique, il peut aller le chercher sur la page du film à partir de son adresse."),
 ("Seerr","Le script d’arrière-plan interroge le serveur configuré. Il peut aussi récupérer les profils de qualité et les serveurs de destination pour préparer une demande."),
 ("Jellyfin","Si le film est disponible, un lien ouvre le lecteur. Sans adresse Jellyfin configurée, l’extension peut reprendre le lien de lecture fourni par Seerr.")),
 "L’extension a besoin d’un identifiant TMDB exploitable. Les profils de qualité dépendent des permissions du compte Seerr. Sur macOS, la version Safari documentée n’est pas signée et demande de réactiver les extensions non signées après un redémarrage de Safari.",
 "5457652e341e7d0cd193d905e60b54307d26e482","src/content/letterboxd.js"),
 Project("particules","sae_go","sae_go","Go · Ebitengine · JSON",
 "C’était une SAÉ à l’IUT. En équipe, on devait faire bouger des particules. Pour moi, c’était surtout l’occasion de découvrir Go et une bibliothèque graphique, Ebitengine.",
 "Mon premier rebond",
 "Pour comprendre ce que change la gravité, je préfère repartir du même point. Les réglages du projet sont dans des fichiers JSON. Je peux ainsi rejouer la même expérience et changer une seule règle à la fois.",
 (("Réglages","Le préréglage Bouncing.json crée une fenêtre de 800 × 600, une particule au centre et une nouvelle à chaque clic. L’image de 10 × 10 est agrandie cinq fois."),
 ("Calcul","À chaque pas, Update choisit le déplacement classique ou l’orbite. Il gère ensuite la durée de vie et le contact avec les bords. En mode rebond, le mur touché détermine quelle vitesse inverser."),
 ("Dessin","Ebitengine affiche les particules à partir de leur position et de leur couleur. L’option ColorBounce choisit de nouvelles composantes rouge, verte et bleue à chaque choc.")),
 "Le cumul de Bounce et Gravity a un cas particulier. Quand la particule atteint le sol, UpdatePos peut mettre ses deux vitesses à zéro. Le mode Gravité de la démo montre cet arrêt. Le mode Rebond isole la collision sans gravité.",
 "85fe19f94efb8b197afa91bd6a5e903d82cb1938","particles/UpdatePos.go"),
 Project("farah","Portfolio de Farah","portfolio-farah","Next.js · React · TypeScript",
 "Comment faire un site qui ressemble à celle que j’aime ? Pour le portfolio de Farah, je suis parti de ses fleurs préférées, de ses habitudes et d’une envie de promenade.",
 "Changer de point de vue",
 "Je tenais à la traversée horizontale sur ordinateur. Sur un téléphone, je veux surtout pouvoir regarder le travail de Farah sans avoir à viser le bon geste. J’ai donc gardé les cinq étapes et changé leur disposition sur le site d’origine.",
 (("Mesurer","Garden calcule la largeur du ruban qui dépasse de la fenêtre. Un espace de défilement vertical donne au navigateur la distance nécessaire pour parcourir ce ruban."),
 ("Déplacer","À chaque image demandée, le composant traduit la progression en déplacements horizontaux. Les plans lointains glissent moins vite que le contenu et le premier plan le dépasse."),
 ("Réorganiser","Jusqu’à 768 px inclus, useIsMobile sélectionne MobileGarden. Les sections se suivent dans un conteneur vertical et le menu rejoint chacune avec scrollIntoView.")),
 "Le projet Next.js produit un export statique. Les deux parcours ont leur propre composant React. Une modification de contenu ou de navigation demande donc une vérification dans les deux mises en page, notamment autour de 768 px.",
 "8d82dc9c28eda7ec79e86ebc91d25a123a50a4ce","components/Garden.tsx")
]

projects.append(Project("jujou","Jujou","basalt","Mistral 5 · Basalt · Python",
 "J’étudie les grands modèles de langage en faisant tourner mon propre assistant. Avec Jujou, je veux pouvoir choisir où vont mes conversations et faire tenir toujours plus de contexte dans ma petite configuration.",
 "","",(),"","",""))
