"""Une phrase en sept planches. Le texte fonctionne sans les dessins."""
from .icons import pointer

chapters=[
('depart','La page blanche','Jujou',
 "Jujou, c’est l’assistant que je fais tourner sur mon PC. Je voulais pouvoir lui écrire sans envoyer mes conversations ailleurs.",
 "« Le soleil se… »",
 "Quel mot ajouterais-tu ? Pour te montrer comment mon PC écrit la suite, j’ai dessiné un livre qui se compose sous tes yeux.",
 "J’utilise <b>Mistral 5 Nano</b>, un modèle de langage créé par Mistral AI. C’est un programme entraîné à prévoir la suite d’un texte. Le faire fonctionner une fois entraîné, c’est ce qu’on appelle l’<b>inférence</b>. Basalt est le moteur libre que j’utilise pour exécuter ces calculs. La phrase, sa découpe et les choix du livre sont inventés pour cette visite."),
('vecteur','Les découpes','Trois bouts de papier',
 "Je découpe ma phrase comme une bande de papier. Je garde « Le », « soleil » et <em>se</em>. Suis la pastille orange.",
 "Chaque petit bout s’appelle un <b>token</b>. Ça peut être un mot, une partie de mot ou même un signe de ponctuation.",
 "Sur le bureau, chaque morceau a sa fiche. Dans mon PC, cette fiche contient une série de nombres, un peu comme les coordonnées d’un point sur une carte.",
 "Le découpage est simplifié. Un espace peut aussi faire partie d’un token. Le découpeur Tekken attribue un numéro au morceau. Ce numéro donne la ligne à lire dans une table en mémoire vive. Les nombres de cette ligne, appris à l’entraînement, forment son <b>vecteur de départ</b>, aussi appelé <i>embedding</i>."),
('attention','Les indices','Un indice au début',
 "Avec « se » tout seul, difficile de deviner la suite. Relis « Le <em>soleil</em> se… ». Ça change déjà les possibilités.",
 "Dans la marge du livre, je surligne « soleil ». Le modèle fait un calcul appelé <b>attention</b> qui donne plus ou moins de poids aux morceaux précédents.",
 "Au fil du texte, il garde des notes chiffrées pour éviter de refaire le même travail. Plus la discussion dure, plus ces notes prennent de place.",
 "Le <b>cache KV</b> conserve des clés et des valeurs. Les clés servent à mesurer les liens avec le morceau en cours, les valeurs apportent l’information à combiner. Ici, une attention éparse peut consulter jusqu’à 2 048 positions retenues par un index. Le surlignage du livre illustre un lien possible. Il ne provient pas d’une mesure."),
('routeur','Les tampons','Dix tampons parmi 512',
 "Imagine une boîte de tampons. Chaque empreinte change un peu la fiche de « se ». Selon ce qu’elle contient déjà, la machine en sélectionne dix et superpose leurs effets.",
 "Ces tampons représentent des <b>experts</b>. Ici, un expert est une petite partie du programme qui applique des règles chiffrées apprises pendant l’entraînement.",
 "Le choix se répète à différents endroits du calcul. Les dix tampons peuvent donc changer en chemin.",
 "C’est le mélange d’experts, ou <b>MoE</b>. Dans la couche illustrée, le routeur choisit dix réseaux parmi 512 à partir de l’état précédant l’attention. Cette branche peut avancer en parallèle de l’attention. L’expert partagé reçoit ensuite l’état actualisé. Le livre sépare ces opérations pour les expliquer. Les poids sont des nombres utilisés dans des multiplications et des additions. Par exemple, avec des valeurs fictives, 2 × 3 + (−1) × 1 + 1 × (−1) donne 4. Chaque réseau transforme ses entrées, puis le moteur combine les résultats avec des coefficients différents."),
('machine','Mon bureau','Tout faire tenir chez moi',
 "C’est là que j’interviens. Je voudrais avoir tous les tampons sous la main. Sur mon bureau, il manque de la place.",
 "Mes deux cartes graphiques peuvent faire beaucoup de calculs à la fois. Chacune a sa propre petite étagère. Le processeur peut aussi travailler avec la grande réserve de mon PC, sa mémoire vive.",
 "J’ai fait évoluer ce même PC au fil de mes essais. Mon défi, c’est de gagner plus de temps en partageant le calcul que je n’en perds en transferts.",
 "Mon PC est passé d’un Ryzen 5 3600 avec une RTX 4060 de 8 Go à une étape avec une RX 9060 XT de 16 Go. Aujourd’hui, il tourne avec un Ryzen 7 9800X3D, 64 Go de mémoire vive (RAM), une RTX 5070 Ti de 16 Go et une RTX 4060 de 8 Go. Le processeur central est le <b>CPU</b>, celui d’une carte graphique le <b>GPU</b>. Les deux cartes ont des mémoires séparées. Avec UP16, en production depuis le 23 décembre 2026, la 4060 peut calculer l’entrée de certains experts sur des lots allant jusqu’à seize lignes. Le Ryzen termine la transformation et la sortie."),
('sortie','Les suites possibles','« Lève » ou « couche » ?',
 "Les deux vont bien après « Le soleil se ». Sur ma page, je les écris au crayon. Il faut maintenant en choisir un.",
 "Le modèle donne un score à chacun des morceaux qui pourraient suivre. Dans mon exemple, <em>lève</em> arrive en tête. Je garde cette proposition.",
 "La phrase devient « Le soleil se lève ». Pour continuer, le dernier morceau à suivre est maintenant « lève ».",
 "Un score brut s’appelle un <b>logit</b>. En pratique, le modèle produit un score par token du vocabulaire. Ici, je garde le score maximal. D’autres réglages convertissent les scores en probabilités et permettent un tirage. Les exemples et leur ordre sont fictifs. Même un score élevé ne garantit pas qu’une affirmation est vraie."),
('mtp','Le brouillon','Une rature et la suite',
 "Pour gagner du temps, une petite partie du modèle esquisse la suite au crayon. Ici, le brouillon dit « sur la mer ».",
 "Le modèle principal vérifie la proposition en une passe. Il garde « sur » et « la ». Au lieu de « mer », il donne <em>ville</em>. Je repars de cette correction.",
 "« Le soleil se lève sur la ville. »",
 "Cette technique s’appelle la prédiction de plusieurs tokens, ou <b>MTP</b>. Le bloc de proposition part de « lève » et de l’état du modèle. Ici il propose jusqu’à trois tokens successifs. Le modèle principal les vérifie ensemble sur la 5070 Ti. Chaque position n’a accès qu’à ce qui la précède. À la première divergence, toute la fin provisoire est abandonnée. Avec le choix du score maximal dans cet exemple, on retrouve la même suite que sans brouillon. Ce contrôle porte sur les choix du modèle, pas sur la véracité du texte.")
]

def journey(arrow,stripes):
    options=steps=''
    for i,(slug,label,title,lead,second,third,more) in enumerate(chapters):
        n=f'{i+1:02}'
        options+=f'<option value="{slug}">{n} / {label}</option>'
        tag='h1' if not i else 'h2'
        titleline='Mon assistant à la maison' if not i else n+' / '+label
        text=''.join(f'<p class="{"phrase" if para.startswith("«") else "copy"}">{para}</p>' for para in (lead,second,third))
        if not i:
            text+=f'<a class="source" href="#vecteur">Suivre la phrase {arrow(90)}</a>'
        if slug=='mtp':
            text+='<button type="button" class="draft" aria-pressed="false">Revoir le brouillon</button>'
        bonus=''
        if slug=='attention':
            bonus=f'''<div class="press rig"><div class="mono"><label for="depth">Contexte</label><output id="level" for="depth">Court</output></div>
            <input id="depth" type="range" min="0" max="2" value="0" step="1">{stripes()}
            <div class="legend"><span>Cache KV</span><span>Experts en cache</span></div>
            <p id="allocation" role="status"></p><small>Schéma de principe · Sans échelle</small></div>'''
        if slug=='mtp':
            text=text.replace('class="phrase"', 'class="phrase" aria-live="polite"')
        text+=f'<details class="deeper"><summary>Sous le capot<span class="sr8"> · {label}</span></summary><p>{more}</p>{bonus}</details>'
        steps+=f'<section class="passage" id="{slug}" aria-labelledby="titre-{slug}"><div><div class="mono">{titleline}</div><{tag} id="titre-{slug}">{title}</{tag}>{text}</div></section>'
    return f'''<article class="case jujou"><div class="hero casehead"><div class="folio mono"><a href="index.html#p4">{pointer(180)} Projets</a><span>05 / 05 · Jujou</span></div></div>
    <div class="traversee">
      <div class="planche" role="group" aria-label="Le livre de Jujou">
        <div class="reglette">
         <button type="button" id="amont" aria-label="Étape précédente">{pointer(180)}</button>
         <label class="chapitre"><select id="chapitre" aria-label="Aller à une étape">{options}</select>{pointer(90)}</label>
         <button type="button" id="aval" aria-label="Étape suivante">{pointer()}</button>
        </div>
        <div class="dessin"><canvas width="640" height="424" id="token" aria-hidden="true"></canvas></div>
        <div class="graduation" aria-hidden="true"><i></i></div>
        <div class="tirage mono"><span>Le livre de Jujou</span><span>Exemple inventé</span></div>
      </div>
      <div class="passages">{steps}</div>
    </div>'''
