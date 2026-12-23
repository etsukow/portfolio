"""Article et graphiques. Chiffres des campagnes du 23 décembre 2026."""
from .icons import pointer

title="Peut-on simuler l’inférence d’un LLM sans utiliser ses GPU ?"
chapters=[('idee','La question'),('rejeu','Le simulateur'),('calibrage','La calibration'),('essais','Les essais écartés'),('up16','La piste UP16'),('ecart','La surprise'),('qualification','La qualification')]

# Petits bancs isolés, durée médiane en microsecondes.
batches=[(5,712,534),(6,864,660),(16,2397,1831)]
# Qualification indépendante • débit de bout en bout et intervalle descriptif du gain.
results=[
 ('Solo','193,36','196,86','1,81','0,35','3,28','Quand je discute seul avec Jujou, le décodage reste stable. Le délai médian avant le premier fragment diminue.'),
 ('Simultanées','291,20','359,75','23,54','19,20','29,01','Quatre demandes partent ensemble. Le chiffre additionne les jetons livrés à ces quatre demandes pendant la même vague.'),
 ('Échelonnées','291,65','345,77','18,55','17,15','20,56','Les quatre demandes arrivent en décalé. Leur temps de traitement se chevauche seulement sur une partie de la vague.')
]
def art():
    pins=''.join(f'<path d="M{x} 117 V63 h15 v54 Z" fill="#fff2d6" stroke="#181714" stroke-width="4"/>' for x in range(160,436,36))
    needles=''.join(f'<path transform="rotate({k*6})" d="M0 -154v{25 if k%5==0 else 11}" stroke="#161411" stroke-width="{6 if k%5==0 else 2.8}"/>' for k in range(60))
    holes=''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="#161411"/><path d="M{x-4} {y}h8" stroke="#fff4dd" stroke-width="2"/>' for x in (132,468) for y in (132,468))
    marks=''.join(f'<path d="M{x-10} {y}h20m-10 -10v20" stroke="#171512" stroke-width="3"/>' for x,y in [(28,28),(572,28),(28,572),(572,572)])
    return f'''<div class="chrono" aria-hidden="true"><svg viewBox="0 0 600 600" focusable="false">{marks}
    <g class="caseclock"><g transform="rotate(-13 300 300)">
    <path d="M96 105H490V504 H96Z" transform="translate(-13 10)" fill="#171512"/>
    {''.join(f'<g transform="rotate({d} 300 300)">{pins}</g>' for d in (0,90,180,270))}
    <rect x="102" y="106" width="396" height="396" fill="#171512" stroke="#171512" stroke-width="6"/>
    <rect x="102" y="96" width="396" height="396" fill="#2138cb" stroke="#171512" stroke-width="6"/>
    {holes}
    <g transform="translate(300 295)">
    <circle cy="8" r="177" fill="#171512"/><circle r="177" fill="#fff3d8" stroke="#171512" stroke-width="5"/>
    <path d="M0 0V-174 A174 174 0 0 1 173 18Z" fill="#a2e8c1"/>
    <path d="M0 0L173 18A174 174 0 0 1 91 148Z" fill="#ff5326"/>
    {needles}
    <text x="0" y="95" text-anchor="middle" fill="#171512" font-family="anton,sans-serif" font-size="54">UP16</text>
    <g class="hand"><path d="M-11 38L0 -156L11 38Z" fill="#ff5326" stroke="#171512" stroke-width="4"/><circle r="17" fill="#171512"/><circle r="7" fill="#fff3d8"/></g>
    </g></g></g></svg></div>'''

def feature(arrow):
    return f'''<section id="blog" class="journal7"><div class="journal"><h2>Le blog</h2><span class="mono">23 déc. 2026</span></div>
    <a class="une" href="basalt-sim.html"><div><div class="mono">Jujou / Basalt-Sim</div><h3>{title}</h3>
    <p>J’ai simulé le travail de mes deux cartes graphiques. En mesurant le résultat sur mon PC, j’ai découvert ce que j’avais oublié de simuler.</p>
    <span class="ouvrir">Lire l’article {arrow()}</span></div>{art()}</a></section>'''

def fmt(n):
    return f'{n:,}'.replace(',',' ')

def chart(key,heads,rows,active,unit):
    buttons=''.join(f'<button type="button" aria-pressed="{str(i==active).lower()}" data-pick="{i}">{r[0]}</button>' for i,r in enumerate(rows))
    table=''.join('<tr><th scope="row">'+r[0]+'</th>'+''.join(f'<td>{x}</td>' for x in r[1:-1])+'</tr>' for r in rows)
    choices=''
    for i,(tag,a,b,gain,comment) in enumerate(rows):
        choices+=f'''<div class="reading7" data-a="{a}" data-b="{b}" data-gain="{gain}" data-label="{tag}" hidden>{comment}</div>'''
    tag,a,b,gain,comment=rows[active]
    return f'''<figure class="bench7 {key}" data-limit="{2500 if key=='isolated' else 400}">
    <figcaption>{heads[0]}</figcaption>
    <div role="group" aria-label="{heads[0]}" class="picks">{buttons}</div>
    {choices}<div class="gain7"><strong>{gain}</strong><span>{heads[1]}</span></div>
    <div class="bars7">{''.join(f'<div><div class="bar-title"><b>{name}</b><span><span class="measure">{x}</span> {unit}</span></div><div class="track7"><i style="--width:{float(x.replace(" ","").replace(",", "."))/(25 if key=="isolated" else 4):.4f}%"></i></div></div>' for name,x in [('Témoin',a),('UP16',b)])}</div>
    <p class="annotation7" role="status">{comment}</p>
    <details><summary>Toutes les mesures en {unit}</summary><table><thead><tr>{''.join(f'<th scope="col">{h}</th>' for h in heads[2:])}</tr></thead><tbody>{table}</tbody></table></details></figure>'''

def article(arrow):
    def begin(i,name):
        slug,label=chapters[i-1]
        return f'<section id="{slug}" class="part7"><div class="mono">0{i} / {label}</div><h2>{name}</h2>'
    toc=''.join(f'<a href="#{slug}"><span>0{i+1}</span>{name}</a>' for i,(slug,name) in enumerate(chapters))
    isolated=[(str(n)+' lignes',fmt(a),fmt(b),'−'+fmt(a-b)+' µs',f'Sur le banc isolé de {n} lignes, la médiane passe de {fmt(a)} à {fmt(b)} microsecondes. Le reste du moteur n’est pas chronométré ici.') for n,a,b in batches]
    end=[(name,a,b,'+'+gain+' %',comment) for name,a,b,gain,lo,hi,comment in results]
    limits=''.join(f'<li><b>{label}</b><span>+{lo} à +{hi} %</span></li>' for label,a,b,gain,lo,hi,comment in results)
    return f'''<article class="post dossier">
    <div class="progress7" aria-hidden="true"></div>
    <div class="folio mono"><a href="index.html#blog">{pointer(180)} Blog</a><time datetime="2026-12-23">23 décembre 2026</time></div>
    <div class="cover7"><div><div class="mono">Jujou / Basalt-Sim</div>
    <h1>{title}</h1>
    <p>J’ai demandé à mon simulateur combien de temps je gagnerais en confiant plus de travail à ma RTX 4060. La réponse m’a donné envie de faire le test. Le résultat m’a obligé à revoir la question.</p>
    <a class="ouvrir" href="#idee">Julien Evrard {arrow(90)}</a></div>{art()}</div>
    <div class="paper7">
    <aside class="sommaire7" aria-label="Sommaire"><div class="mono">Dans cet article</div>{toc}</aside>
    <div class="copy7">
    {begin(1,'J’ai deux cartes. Laquelle attend ?')}
    <p>Quand j’écris à Jujou, je regarde les mots arriver les uns après les autres. Si je veux qu’ils arrivent plus vite, mon premier réflexe est de regarder laquelle de mes deux cartes graphiques travaille le moins. Et avec une RTX 5070 Ti de 16 Go à côté d’une RTX 4060 de 8 Go, la tentation est assez évidente. Pourquoi laisser de la puissance de calcul disponible ?</p>
    <p>Seulement, le jour où je donne un morceau du calcul à la 4060, il faut lui envoyer des données, attendre son résultat et le ramener. Pendant ce temps, mon Ryzen peut avancer sur autre chose. Si les deux finissent avant la 5070 Ti, je peux encore accélérer la petite carte autant que je veux, le prochain mot arrivera à la même heure.</p>
    <p>Je voulais pouvoir poser cette question <em>avant</em> de modifier le moteur. En particulier quand j’avais plusieurs idées et une seule machine sur laquelle les départager. C’est comme ça que j’en suis venu à construire Basalt-Sim.</p>
    <p>Jujou, c’est mon assistant local. J’utilise Basalt pour faire tourner Mistral 5 Nano, un modèle de Mistral AI. Si tu veux d’abord voir comment un morceau de phrase traverse le modèle, j’ai dessiné <a href="jujou.html#depart">le trajet d’un token</a>. Ici, je vais suivre le temps que ce trajet prend.</p>
    </section>
    {begin(2,'Rejouer les attentes')}
    <p>Pour ma première version, j’ai enlevé ce qui paraît le plus indispensable à un moteur de langage. Le simulateur peut fonctionner sans charger les poids du modèle. Je peux lancer le rejeu sur une machine sans GPU. Il faut en revanche que j’aie pris des mesures sur le matériel que je veux représenter.</p>
    <p>Je pars d’une exécution de Basalt. À chaque tour de décodage, le moteur travaille sur un groupe de positions. J’appelle ça une fenêtre. Pour chaque fenêtre, j’ai besoin de savoir quelles opérations démarrent, sur quelle ressource elles tournent et à quel moment une autre opération attend leur résultat.</p>
    <figure class="path7"><figcaption>Une fenêtre de décodage</figcaption>
    <div class="schema7"><div class="fork7">Entrée</div><div class="lanes7"><b>RTX 5070 Ti</b><b>Ryzen</b><b>RTX 4060</b></div><div class="join7">Fusion</div></div>
    <p>Schéma de dépendances simplifié. La fusion attend les résultats dont elle a besoin. Les distances ne représentent pas des durées.</p></figure>
    <p>Dans le rejeu, chaque ressource a sa propre horloge. Une opération commence quand ses entrées sont prêtes et que la ressource qui va s’en charger est libre. J’ajoute son coût et je passe à la suite. C’est la raison pour laquelle additionner toutes les durées des cartes me donnerait une réponse absurde. Elles peuvent avoir passé la même milliseconde à travailler ensemble.</p>
    <p>Ça me donne une façon assez simple de tester une idée. Je garde la même suite de fenêtres, je change le coût d’une opération, puis je regarde si la fin de la réponse a bougé. Tu peux faire l’expérience sur <a href="jujou.html#simulateur">trois branches de calcul</a> avec des durées fictives.</p>
    </section>
    {begin(3,'Comment je règle les horloges')}
    <p>Au début, j’avais des moyennes. Mais faire la moyenne de deux fenêtres très différentes revient à inventer une troisième fenêtre que mon PC n’a peut-être jamais vue. J’ai donc commencé à enregistrer les événements individuellement.</p>
    <p>Sur une série de seize générations, j’ai relevé 102 420 événements côté GPU et 97 130 interventions côté hôte. J’ai vérifié leur ordre et retiré la lecture initiale du texte pour étudier le décodage. Pour les opérations déléguées à la 4060, je pouvais distinguer l’envoi, le calcul et le retour.</p>
    <p>J’ai pris les douze premières captures pour régler cette version. Quand le simulateur rencontre une projection, il cherche le groupe mesuré le plus proche par le nombre de paires expert-token. Il reprend le temps médian de ce groupe. Je compare aussi la durée interne des fenêtres au temps total du moteur habituel, pour tenir compte de ce que mes sondes ne couvrent pas.</p>
    <p>Le piège, à ce stade, c’est de me féliciter parce que je retombe sur le chiffre qui m’a servi à régler le simulateur. J’ai donc refait seize réponses, avec de nouveaux tirages sur les mêmes quatre tâches.</p>
    <figure class="calib7"><figcaption>Débit de décodage · Contrôle de la version 0.2</figcaption>
    <div><div><span>Simulation</span><strong>207,22</strong></div><div><span>Mesure</span><strong>208,51</strong></div></div>
    <p>Jetons par seconde, premier jeton exclu. Biais global de −0,62 %. L’erreur absolue moyenne par réponse atteint 2,48 %.</p></figure>
    <p>Un écart de moins de 1 % sur le total, c’était encourageant. Puis j’ai repris vingt-quatre réponses d’autres tâches, dont du contexte long. En forçant le simulateur à utiliser sa moyenne générale là où il manquait des mesures, l’erreur moyenne est montée à <b>9,99 %</b>. J’avais surtout appris à reconnaître des charges proches de celles que j’avais déjà vues.</p>
    <p>J’ai ensuite travaillé à l’échelle des fonctions exécutées sur les GPU, les <i>kernels</i>. Dans une campagne de calibration ultérieure, j’avais un temps pour 906 des 1 117 fonctions CUDA recensées dans le moteur. Une seule configuration chronométrée suffisait pour entrer dans ces 906. Il restait beaucoup de tailles de calcul à explorer.</p>
    </section>
    {begin(4,'Les idées que j’ai laissées de côté')}
    <p>J’ai d’abord essayé d’accélérer une partie du travail du Ryzen. Basalt-Sim estimait le gain à 0,58 %. Sur le moteur, je suis passé de 183,40 à 183,63 jetons par seconde. L’intervalle estimé allait d’une petite perte à un petit gain. Difficile de justifier une modification du code avec ça.</p>
    <p>Je me suis aussi attaqué au premier token proposé à l’avance. Basalt utilise un mécanisme appelé <a href="jujou.html#mtp">MTP</a>. Un petit bloc prépare une suite de tokens, puis le modèle principal les vérifie ensemble. Plus il en accepte d’un coup, moins il doit faire de tours pour écrire la même quantité de texte.</p>
    <p>Une idée consistait à changer les tokens parmi lesquels le brouillon pouvait choisir, en faisant davantage de place au français et à l’anglais, à taille de liste constante. Dans cet essai, la nouvelle liste a donné 222,84 jetons/s contre 225,04 pour l’originale. J’ai gardé la liste de départ.</p>
    <p>Je ne compare pas ces 225 jetons/s aux 183 de l’expérience précédente. Les tâches et les conditions du banc ont changé entre les deux. Ce qui compte pour chaque essai, c’est la différence avec son propre témoin.</p>
    </section>
    {begin(5,'Pourquoi seize lignes ?')}
    <p>En regardant ce qui se passait quand quatre demandes arrivaient en même temps, un détail m’a intéressé. Les fenêtres s’élargissaient. Et justement, les lots de cinq à seize lignes demandaient beaucoup de travail au processeur sur la première projection des experts.</p>
    <p>Un expert est un petit réseau à l’intérieur du modèle. Sa projection d’entrée, <b>UP</b>, multiplie les données reçues par une matrice de poids. Après une transformation des valeurs, la projection <b>DOWN</b> ramène le résultat à la taille attendue. La 4060 avait déjà en mémoire les poids UP de certains experts.</p>
    <p>J’ai élargi la requête pour qu’elle puisse traiter ses experts résidents jusqu’à <b>seize lignes à la fois</b>, sans couper un groupe en deux. D’où le nom UP16. Le Ryzen termine l’activation et le calcul DOWN. Le 16 désigne la largeur maximale du lot. Quatre conversations peuvent suffire à l’atteindre, puisque chacune peut avoir plusieurs positions à vérifier.</p>
    {chart('isolated',['Combien coûte un lot isolé ?','sur la durée médiane','Lot','Témoin','UP16','Écart'],isolated,2,'µs')}
    <p>J’ai vérifié les produits UP et les sorties DOWN face au calcul de référence sur 65 lots. Les valeurs testées étaient identiques bit à bit. Je pouvais maintenant poser une autre question. Est-ce que le temps gagné sur ces calculs isolés allait se retrouver dans la conversation ?</p>
    </section>
    {begin(6,'Le moteur a changé le scénario')}
    <p>En rejouant les mêmes lots, la simulation donnait entre <b>8,33 et 8,98 % de temps économisé</b>. J’ai comparé le moteur habituel, A, et UP16, B, dans l’ordre A, B, B, A. Après échauffement, j’ai apparié seize vagues de quatre demandes. Chaque réponse devait produire 320 jetons.</p>
    <p>J’attendais un écart assez modeste. Une vague a pris en moyenne <b>3,61 secondes au lieu de 4,42</b>. Sur les seize vagues, ça représente 12,89 secondes économisées, en utilisant les durées avant arrondi.</p>
    <figure class="gap7"><figcaption>Temps économisé pour la même quantité de texte</figcaption>
    <div class="ruler7"><div><b>Lots figés</b><strong>8,33 à 8,98 %</strong></div><div class="line7"><i></i></div>
    <div><b>Moteur réel</b><strong>18,24 %</strong></div><div class="line7 real7"><i></i></div>
    <div class="scale7"><span>0 %</span><span>5 %</span><span>10 %</span><span>15 %</span><span>20 %</span></div></div>
    <p>Première campagne à quatre clients. Le trait court représente la plage prévue par la simulation à lots constants.</p></figure>
    <p>Sur ce même banc, le débit augmente de 22,31 %. Les deux pourcentages décrivent la même observation. Quand je divise une quantité fixe de jetons par une durée plus courte, le débit augmente. Une économie de 18,24 % laisse environ 81,76 % du temps de départ. Le rapport inverse donne environ 1,223.</p>
    <p>Pour comprendre pourquoi mon estimation était en dessous, j’ai regardé le nombre de positions proposées par le brouillon. Mon premier réflexe a été de lire le taux d’acceptation. Il avait chuté.</p>
    <figure class="offers7"><figcaption>Ce que le modèle a accepté à quatre clients</figcaption>
    {''.join(f'<div class="offer7"><div><b>{label}</b><b>{ratio} % acceptées</b></div><div class="stack7" style="--all:{100*total/10060:.4f}%;--yes:{100*yes/total:.4f}%"><i></i></div><div><strong>{fmt(yes)}</strong><span>sur {fmt(total)} propositions</span></div></div>' for label,ratio,yes,total in [('Témoin','85,79',3265,3806),('UP16','70,56',7098,10060)])}
    <p>En bleu, les positions acceptées. La zone hachurée complète le nombre de positions proposées. Échelle commune aux deux passages.</p></figure>
    <p>Le moteur avait accepté <b>2,17 fois plus de propositions</b>. J’avais fixé la suite des lots dans mon simulateur. Dans Basalt, le planificateur réévalue le coût de la vérification au fil de la génération. Si vérifier un lot large devient moins cher, il peut être intéressant de tenter davantage de propositions, même au risque d’en refuser une plus grande part.</p>
    <p>Je n’avais pas touché au code qui fait ce choix. En modifiant le coût d’une opération, j’avais aussi changé les conditions de sa décision. Les compteurs vont dans le sens de cette explication. Pour chiffrer séparément l’effet direct de la 4060 et celui des décisions du planificateur, il aurait fallu une autre expérience.</p>
    </section>
    {begin(7,'Et si je suis seul à écrire ?')}
    <p>Quatre demandes lancées ensemble, c’est pratique pour mesurer. Chez moi, il m’arrive surtout d’ouvrir une conversation et d’attendre la réponse. Avant d’adopter UP16, j’ai donc refait une qualification indépendante avec trois rythmes d’arrivée.</p>
    {chart('qualification7',['Une demande ou quatre ?','de débit de bout en bout','Arrivée','Témoin','UP16','Gain'],end,1,'jetons/s')}
    <details class="interval7"><summary>Intervalles descriptifs à 95 %</summary><ul>{limits}</ul><p>Les intervalles portent sur les essais de qualification. Ils ne donnent pas la plage de gains à attendre pour n’importe quelle conversation.</p></details>
    <p>En solo, le gain de bout en bout est de <b>1,81 %</b>. À quatre, il atteint <b>23,54 %</b> quand les demandes partent ensemble et <b>18,55 %</b> quand elles sont échelonnées. À plusieurs, je mesure le débit agrégé de la vague. Le chiffre de 359,75 jetons/s ne permet donc pas de déduire la vitesse d’une réponse individuelle.</p>
    <p>Si tu as vu le compteur de la fiche Jujou, tu te demandes peut-être où sont passés les 210 jetons/s. Pour ce compteur, j’ai arrondi les 211,45 jetons/s du témoin en solo lors de ma première campagne. Je chronométrais le décodage. Ici, je compte aussi le temps passé à attendre le premier jeton.</p>
    <p>J’ai aussi regardé ce qu’un graphique de débit ne me dirait jamais. Les deux versions ont passé onze contrôles de texte, d’outils et de JSON, ainsi que seize cas visuels. À température nulle, quatre générations sur huit étaient identiques. Je ne peux donc pas promettre que chaque réponse restera la même.</p>
    <p>Le cache de contexte a atteint 514 065 jetons pendant les essais. Sur l’unique test de reprise de longs historiques, UP16 a même été un peu plus lent. Il faudrait répéter cette mesure avant d’en tirer une conclusion.</p>
    <p>Le 23 décembre 2026, j’ai mis UP16 en production sur Jujou. Ce que je retiens de Basalt-Sim, c’est la limite exacte de la question que je lui avais posée. Il m’a aidé à choisir quel calcul accélérer et à estimer ce que je gagnerais <em>si le moteur continuait à travailler de la même façon</em>.</p>
    <p class="last7">La prochaine fois que je simule une opération plus rapide, je veux aussi laisser le moteur changer d’avis.</p>
    </section>
    <div class="sources7"><h2>Repères de lecture</h2><p>Mesures personnelles du 23 décembre 2026 sur un Ryzen 7 9800X3D, une RTX 5070 Ti et une RTX 4060. Les contrôles de calibration, les essais isolés, la première campagne à quatre et la qualification finale ont chacun leur propre protocole. Les graphiques rejouent les résultats enregistrés.</p>
    <p>Le simulateur estime des durées. La pertinence d’une réponse doit être évaluée sur le modèle lui-même. Les chiffres ci-dessus proviennent de mes essais locaux. La <a href="https://github.com/jesdga95/basalt/blob/main/docs/models/mistral5.md">documentation de Mistral 5 dans Basalt</a> décrit l’architecture utilisée.</p></div>
    <a class="cta return-demo" href="jujou.html#simulateur">Tester l’exemple de Jujou {arrow()}</a>
    <a class="ouvrir" href="index.html#blog">Retour au blog {arrow(180)}</a></div></div></article>'''
