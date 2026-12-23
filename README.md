# Julien Evrard · Affiche

[Portfolio et blog](https://etsukow.com/) en français. Le générateur produit sept pages statiques, toutes les illustrations et les interactions sont locales. Aucun compte ni service externe n’est nécessaire pour essayer les démos.

## Construire et vérifier

Avec Python 3.10 ou plus récent, sans paquet supplémentaire, depuis la racine du dépôt.

```sh
python3 build.py
python3 check.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory out
```

Ouvrir [le site local](http://127.0.0.1:8000/). Le dossier de sortie est `out/`. Le contrôle vérifie les pages, les liens locaux, les ancres, les métadonnées et le plan du site. Les alias HTTP sont pris en charge par Nginx dans l’image de production.

```sh
docker build -t portfolio .
docker run --rm -p 127.0.0.1:8000:80 portfolio
```

La branche `main` alimente le workflow GitHub Actions de construction et de déploiement. Seul le contenu de `out/` est copié dans la racine web de l’image finale.

## Modifier le site

- `build.py` assemble les pages. `src/content.py`, `src/edition.py` et `src/recits.py` contiennent les projets et le parcours. `src/metadata.py` décrit les routes publiques.
- [Luma3DS RPC](https://etsukow.com/luma.html) utilise `src/lab.py`, `assets/console.js` et `src/viewer.js`. Les jeux, les messages et l’activité Discord sont simulés. Le rendu de secours fonctionne sans WebGL.
- [Jellyboxd](https://etsukow.com/jelly.html) présente l’interface de l’extension avec un film inventé et des réponses de test. [Particules](https://etsukow.com/particules.html) et [Farah](https://etsukow.com/farah.html) ont leurs interactions dans `assets/site.js`.
- [Jujou](https://etsukow.com/jujou.html) utilise `src/token.py` et `assets/token.*`. Le livre illustre un exemple inventé. Le compteur estime un nombre de tokens à débit constant. Aucun appel au modèle.
- [L’article Basalt-Sim](https://etsukow.com/basalt-sim.html) et ses graphiques sont dans `src/article.py` et `assets/article.*`. Le site ne contient que les explications, les résultats présentés et les exemples pédagogiques.
- Le thème, le clavier et la réduction des animations sont gérés par les styles et les scripts dans `assets/`. Vérifier en particulier les deux thèmes, les volets au clavier, la console, le changement de format dans le jardin et le livre, puis les comparateurs du blog.

Le lecteur 3D précompilé est fourni pour garder la construction hors ligne. Pour le reconstruire après une modification de `src/viewer.js`, utiliser Three.js 0.180.0 et esbuild 0.25.9.

```sh
npm install --no-save --package-lock=false three@0.180.0 esbuild@0.25.9
npx --no-install esbuild src/viewer.js --bundle --minify --outfile=assets/viewer.js
python3 build.py
python3 check.py
```

## Crédits

- [New Nintendo 3DS, VossaDova](https://sketchfab.com/3d-models/new-nintendo-3ds-34538d22dab54bf787246e03e32384b1), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Modèle GLB original, cadrage, éclairage, articulation et écrans adaptés dans le navigateur. Le visuel fixe de la console est issu de [la version précédente du portfolio](https://github.com/etsukow/portfolio/blob/6ecf4eafe2ccb4641abd9b2afb397aff9331c70d/public/3ds-open.webp).
- [Three.js](assets/three-LICENSE.txt) sous licence MIT. [Anton](assets/anton-LICENSE.txt), [DM Sans](assets/dm-sans-LICENSE.txt) et [IBM Plex Mono](assets/ibm-plex-mono-LICENSE.txt) sous SIL Open Font License 1.1.
- Menus du [portfolio de Farah](https://github.com/etsukow/portfolio-farah), captures de démonstration de [Jellyboxd](https://github.com/etsukow/jellyboxd) et particule du [projet d’IUT](https://github.com/etsukow/sae_go). Les créations présentées dans le portfolio de Farah lui appartiennent.
