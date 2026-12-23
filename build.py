"""Static portfolio generator. Run with Python 3.10+."""
from pathlib import Path
import sys
import shutil
sys.dont_write_bytecode = True
from src.metadata import head, sitemap
from src.lab import lab
from src.recits import recit
from src.icons import star, play, pointer
from src.edition import garden,stack,job,jujou,stripes,docker
from src.content import projects, github
from src.article import title as headline, article, feature

base = Path(__file__).resolve().parent
root = base / 'out'
concepts = {'affiche': 'Affiche'}
def svg(path,extra=""):
    return f'<svg {extra} focusable="false" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{path}</svg>'
def arrow(deg=0):
    return svg('<path d="M3 12h17m-7-7 7 7-7 7"/>',f'class="arrow" style="--r:{deg}deg"')
sun=svg('<circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5"/>','class="sun"')
moon=svg('<path d="M21 13A9 9 0 1 1 11 3a7 7 0 0 0 10 10Z"/>','class="moon"')
logos = [f'<b class="brand">JE<span>{star}</span></b>']
def shell(c, key, title, main, post=False):
    code=list(concepts).index(c)
    home='/' if post else ''
    default='dark' if code==1 else 'light'
    return f"""<!doctype html>
<html lang="fr" data-theme="{default}" class="{c}">
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{head(key,title+' · Julien Evrard')}
<script>try{{const theme=localStorage.getItem('je-affiche-v4');if(['dark','light'].includes(theme))document.documentElement.dataset.theme=theme}}catch{{}}</script>
<link rel="stylesheet" href="assets/site.css"><script defer src="assets/site.js"></script>
<body id="top"><div class="page">
<a class="skip" href="#main">Aller au contenu</a>
<header><a class="logo" aria-label="Julien Evrard, accueil" href="{home}#top">{logos[code]}</a>
<nav aria-label="Navigation principale">
<a href="{home}#projets">Projets</a><a href="{home}#stack">Stack</a><a href="{home}#blog">Blog</a><a href="{home}#profil">Profil</a>
</nav>
<div class="tools"><a class="github" href="{github}">GitHub {arrow(-45)}</a>
<button id="theme" aria-label="Changer de thème">{moon}{sun}</button></div></header>
<main id="main" tabindex="-1">{main}</main>
<footer><a href="index.html#projets">{arrow(180)} Projets</a><a href="{github}">GitHub {arrow(-45)}</a><a aria-label="Retour en haut" href="#top">{arrow(-90)}</a></footer>
</div></body></html>"""
def hero(c):
    if c=='affiche':
        return f"""<section class="hero poster">
<div class="folio mono"><span>Portfolio personnel</span><span>Open source &nbsp; / &nbsp; @etsukow</span></div>
<div class="composition">
<h1>Julien<br>Evrard</h1>
<a class="sticker" aria-label="Découvrir le plugin Luma3DS" href="luma.html">
<svg class="burst" viewBox="-100 -100 200 200" aria-hidden="true">{''.join(f'<path d="M-15 0 -7 -98 7 -98 15 0Z" transform="rotate({i*15})"/>' for i in range(24))}</svg>
<div class="handheld"><img src="assets/console.webp" alt=""><i class="face"></i><b class="rpc">Discord<br>RPC</b></div>
<svg class="doodle" viewBox="0 0 140 140" aria-hidden="true"><path d="M7 64 132 22 58 128 65 6 115 106 9 63 77 41"/></svg></a>
</div>
<div class="caption"><p>Élève ingénieur en informatique<br><strong>Data & intelligence artificielle</strong></p><span class="code" aria-hidden="true"></span>
<a class="cta" href="#projets">Voir les projets {arrow(90)}</a></div></section>"""
def artwork(i):
    if i==4: return stripes()
    if i==0:
        return '<div class="device"><i>3DS</i><b></b><i>RPC</i></div>'
    if i==1:
        return f'<div class="ticket">Jellyboxd <span>{play}</span></div>'
    return '<svg class="rings" viewBox="-150 -120 300 240">'+''.join(f'<ellipse rx="120" ry="48" transform="rotate({i*5})"/>' for i in range(36))+'</svg>'

def source(p):
    if p.slug=="jujou":return "https://github.com/jesdga95/basalt/blob/main/docs/models/mistral5.md"
    return f"{github}/{p.repo}/blob/{p.revision}/{p.path}"

def home():
    rows=""
    for i,p in enumerate(projects):
        printart=artwork(i) if i!=3 else f'<div class="farahmark"><span>{star}</span>Farah</div>'
        rows+=f"""<article id="p{i}"><a aria-label="Explorer {p.name}" href="{p.slug}.html" class="art art{i}"><div>{printart}</div></a>
<div class="detail"><div class="mono">0{i+1} &nbsp; / &nbsp; {p.stack}</div><h3>{p.name}</h3>
<p>{p.intro}</p><a class="source case-link" href="{p.slug}.html">Voir le projet {arrow()}</a></div></article>"""
    return hero('affiche')+f"""<section id="projets"><h2>Projets</h2><div class="rows">{rows}</div></section>
{docker()}{stack(arrow)}{feature(arrow)}
<section id="profil"><h2>À propos</h2><div><p>Je m’appelle Julien Evrard. Je suis en alternance chez Lemerpax depuis janvier 2025, en parallèle de ma formation à Polytech Nantes.</p><p>Ce qui m’intéresse dans l’inférence locale, c’est de comprendre ce qu’une machine peut faire avec la mémoire dont elle dispose. J’aime aussi les consoles portables, les webtoons et les disques qui tournent pendant la compilation.</p><a class="cta" href="#lemerpax">Mon alternance {pointer(90)}</a> <a class="cta" href="{github}">Mon GitHub {arrow(-45)}</a></div></section>{job()}"""

def group(key,labels,caption):
    buttons=''.join(f'<button data-value="{i}" aria-pressed="{str(i==0).lower()}">{label}</button>' for i,label in enumerate(labels))
    return f'<div role="group" class="options" aria-label="{caption}" id="{key}">{buttons}</div>'

def demo(p):
    if p.slug=='jelly':
        return f"""<div class="stage">{group('style',['Ticket','Natif'],'Style du module')}
<div class="stub"><img id="receipt" width="564" height="560" src="assets/ticket2.webp" alt="Jellyboxd, demande possible pour un film fictif"></div>
{group('state',['Absent','En cours','Disponible'],'État du film')}<p id="filmstage" role="status">Le film manque. Je peux le demander sans quitter la fiche.</p></div>"""
    if p.slug=='particules':
        return f"""<div class="stage"><div class="field"><canvas id="ball" width="800" height="600" aria-label="Trajectoire d’une particule. Activer le bouton Lancer pour la rejouer."></canvas></div>
<div class="experiments">{group("physics",["Rebond","Gravité"],"Règle de mouvement")}<button id="launch">Lancer</button></div>
<div class="status" role="status">Rebond · trajectoire initiale</div></div>"""
    return f"""<div class="stage">{group("screen",["Ordinateur","Mobile"],"Format de la navigation")}
<div class="garden"><div class="display desktop-preview"><img width="470" height="76" id="navigation" src="assets/nav.webp" alt="Navigation horizontale du site de Farah"><div class="panels" aria-hidden="true">{''.join(f'<i>{s}</i>' for s in ['Garden','About','Work','Café','Contact'])}</div></div><div class="display mobile-preview" aria-hidden="true"><img width="390" height="740" src="assets/menu.webp" alt="Menu vertical du site de Farah"></div></div>
<div class="status" role="status">Ordinateur · cinq sections à l’horizontale</div></div>"""

tips = [
"Fais glisser la console de gauche à droite. Touche l’écran du bas ou les boutons de jeu pour simuler une partie. Touche l’écran du haut pour refermer la console.",
"Démo locale · Captures du vrai module sur une fiche fictive. Choisis une étape pour revoir le parcours, sans envoyer de demande.",
"Lance une particule, puis change la règle. Tu peux aussi toucher le terrain pour choisir son point de départ. Le tracé garde la mémoire de chaque choc.",
"Les deux menus viennent du site de Farah. Plus bas, fais défiler la page pour traverser le jardin de gauche à droite."]
extra=[
("La console se tait","Le capot peut être fermé, la batterie vide ou le réseau coupé. Le relais n’a pas à deviner la cause. Il surveille les derniers signes de vie, session par session. Après 25 secondes de silence par défaut, le prochain contrôle peut déclencher l’effacement du statut."),
("Une place sous la fiche","J’aime bien le billet de cinéma. Il me laisse un endroit évident pour mettre l’action, sur le talon. Mais quand je veux que le bouton se fasse oublier parmi ceux de Letterboxd, je choisis le style Natif. Dans les deux cas, je lis le même état du film."),
("Ce que je peux changer","Dans le projet de l’IUT, on pouvait aussi dessiner, mettre les particules en orbite ou déplacer le point d’émission au clavier. Ici, j’ai gardé le petit carré d’origine et une seule trajectoire. Je vois beaucoup mieux où le mouvement change."),
("Le premier plan prend de l’avance","Je trouve que l’effet se comprend mieux si on enlève les fleurs un instant. Ces quatre repères reprennent les vitesses du jardin de Farah. Regarde celui du premier plan dépasser celui du texte.")
]
def special(i):
    if i==0:return """<div class="trace mono"><b>plugin_start</b><span>Statut affiché</span><b>heartbeat</b><span>Partie en cours</span><b>clear</b><span>Statut effacé</span></div>"""
    if i==1:return '<div class="duo">'+''.join(f'<img src="assets/{s}2.webp" alt="Demande de film, style {name}">' for s,name in [('ticket','Ticket'),('native','Natif')])+'</div>'
    if i==2:return '<pre>Extension/Bouncing.json\n\n"SpawnPerClick" : 1,\n"Gravity" : false,\n"Bounce" : true,\n"ColorBounce" : true</pre>'
    return '<div class="layers mono">'+''.join(f'<div>{label} × {str(k).replace(".",",")}<span><b style="--speed:{k}"></b></span></div>' for label,k in [('Fond',.32),('Milieu',.62),('Texte',1),('Avant',1.16)])+'</div>'

def case(i,p):
    if p.slug=="jujou":return jujou(arrow)
    following=projects[(i+1)%len(projects)]
    live='<a class="source" href="https://farah.etsukow.com/">Visiter le site '+arrow(-45)+'</a>' if i==3 else ''
    credit="""<p class="credit">Modèle articulé adapté de <a href="https://sketchfab.com/3d-models/new-nintendo-3ds-34538d22dab54bf787246e03e32384b1">New Nintendo 3DS de VossaDova</a> · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. Écrans, cadrage et mouvement adaptés pour cette démo locale, sans connexion à Discord.</p>""" if not i else ''
    steps=''.join(f'<li><span class="mono">0{k+1}</span><h3>{title}</h3><p>{body}</p></li>' for k,(title,body) in enumerate(p.steps))
    result=f"""<article class="case {p.slug}"><div class="casehead hero">
<div class="folio mono"><a href="index.html#p{i}">{arrow(180)} Projets</a><span>Projet 0{i+1} / 05</span></div>
<div class="cover"><div class="name"><div class="mono">{p.stack}</div><h1>{p.name}</h1></div>
<div class="synopsis"><p>{p.intro}</p><a class="source" href="{'#promenade' if i==3 else '#mecanique'}">{"Parcourir le jardin" if i==3 else "Comment ça marche"} {arrow(90)}</a></div>
<div class="demo">{demo(p)}</div><p class="hint">{tips[i]}</p></div></div>
{recit(i)}{garden() if i==3 else ""}<section class="explain" id="mecanique"><h2>{p.heading}</h2><p>{p.text}</p>
<ol>{steps}</ol></section>
<section class="focus"><div><h2>{extra[i][0]}</h2><p>{extra[i][1]}</p></div>{special(i)}</section>
<section class="limits"><h2>{['Compatibilité','Installation','Le cas du sol','Maintenance'][i]}</h2><div><p>{p.limit}</p>
<div class="outlinks"><a class="source" href="{github}/{p.repo}">Dépôt GitHub {arrow(-45)}</a><a class="source" href="{source(p)}">Lire le code {arrow(-45)}</a>{live}</div>{credit}</div></section>
<a class="nextcase" href="{following.slug}.html"><span class="mono">Projet suivant</span><strong>{following.name}</strong>{arrow()}</a></article>"""

    if i==0:
        result=lab().replace('<section id="protocole">',recit(0)+'<section id="protocole">')+result[result.index('<section class="limits"'):]
    return result

def write(key,title,html):
    page=shell('affiche',key,title,html,key!='index')
    if key in ['index','basalt-sim']:
        page=page.replace('<body id="top">','<link rel="stylesheet" href="assets/article.css"><body id="top">')
    if key=='basalt-sim':
        page=page.replace('</body>', '<script defer src="assets/article.js"></script></body>')
    if key=='jujou':
        page=page.replace('<body id="top">','<link rel="stylesheet" href="assets/token.css"><body id="top">').replace('</body>', '<script defer src="assets/token.js"></script></body>')
    if key=='luma':
        page=page.replace('</body>', '<script defer src="assets/console.js"></script></body>')
    if key=='index':
        page=page.replace('</body>', '<script src="assets/legacy.js"></script></body>')
    (root/(key+'.html')).write_text(page.replace('href="index.html#','href="/#'))

if __name__=='__main__':
    root.mkdir(exist_ok=True)
    shutil.copytree(base / 'assets',root / 'assets',dirs_exist_ok=True)
    sitemap(root)
    write('index','Portfolio et blog',home())
    for i,p in enumerate(projects):
        write(p.slug,p.name,case(i,p))
    write('basalt-sim',headline,article(arrow))
