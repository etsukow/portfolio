"""Public routes, search metadata and social cards."""
from html import escape
import json

ORIGIN = "https://etsukow.com"
DESCRIPTIONS = {
    "index": "Julien Evrard, élève ingénieur en informatique, Data et IA. Mes projets open source, mon parcours à Polytech Nantes et mon blog technique.",
    "luma": "Comment afficher sur Discord le jeu lancé sur ma 3DS ? Une console interactive et une simulation du trajet du statut avec Luma3DS RPC.",
    "jelly": "J’ai créé Jellyboxd pour demander un film depuis Letterboxd avec Seerr et Jellyfin. Découvre les deux interfaces de l’extension.",
    "particules": "Ma découverte de Go à l’IUT. Lance une particule et observe ce que changent la gravité et les collisions.",
    "farah": "Comment j’ai construit le portfolio de Farah, une promenade horizontale dans un jardin qui s’adapte à la taille de l’écran.",
    "jujou": "Jujou, mon assistant local. Suis une phrase en sept illustrations pour comprendre comment mon PC calcule la suite d’un texte.",
    "basalt-sim": "Retour sur Basalt-Sim et UP16. Comment j’ai simulé l’inférence de Jujou, puis comparé mes prévisions aux temps mesurés sur ma machine.",
}

def url(key):
    return ORIGIN + ("/" if key == "index" else f"/{key}.html")

def head(key, title):
    link = url(key)
    desc = DESCRIPTIONS[key]
    author = {"@type": "Person", "name": "Julien Evrard", "url": ORIGIN + "/",
              "sameAs": ["https://github.com/etsukow"]}
    post = key == "basalt-sim"
    schema = {"@context": "https://schema.org", "url": link, "name": title,
              "@type": "BlogPosting" if post else "WebPage", "author": author,
              "description": desc, "inLanguage": "fr", "image": ORIGIN + "/assets/affiche.png"}
    if post:
        schema.update(headline=title, datePublished="2026-12-23", mainEntityOfPage=link)
    meta = {
        "og:type": "article" if post else "website", "og:locale": "fr_FR",
        "og:site_name": "Julien Evrard", "og:url": link, "og:title": title,
        "og:description": desc, "og:image": schema["image"],
        "og:image:width": "2400", "og:image:height": "1260",
        "og:image:alt": "Julien Evrard · Portfolio et blog · Data et IA",
        "twitter:card": "summary_large_image", "twitter:title": title,
        "twitter:description": desc, "twitter:image": schema["image"],
        "author": author["name"], "description": desc, "robots": "index,follow,max-image-preview:large"
    }
    tags = [f'<title>{escape(title)}</title>', f'<link rel="canonical" href="{link}">',
            '<link rel="icon" type="image/svg+xml" href="/assets/icon.svg">']
    for name,value in meta.items():
        attr = "property" if name.startswith("og:") else "name"
        tags.append(f'<meta {attr}="{name}" content="{escape(value)}">')
    data = json.dumps(schema, ensure_ascii=False).replace("<", r"\u003c")
    tags.append(f'<script type="application/ld+json">{data}</script>')
    return "\n".join(tags)

def sitemap(out):
    (out/"robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {ORIGIN}/sitemap.xml\n")
    items = "".join(f"  <url><loc>{url(k)}</loc></url>\n" for k in DESCRIPTIONS)
    (out/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + items + '</urlset>\n')
