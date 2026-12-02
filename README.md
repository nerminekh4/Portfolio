# Portfolio

Portfolio personnel de **Nermine Khadhraoui** — data analyst en alternance, étudiante en Bachelor Data & IA à HETIC.

Site statique, sans dépendance ni build. HTML, CSS et JavaScript natif.

## Mettre le site en ligne

Le site est prêt. Il reste une seule manipulation, à faire une fois :

1. **Settings** (onglet du dépôt, tout à droite)
2. **Pages**, dans le menu de gauche
3. **Source** : choisir `Deploy from a branch`
4. **Branch** : `main`, dossier `/ (root)` → **Save**

Le site est en ligne une à deux minutes plus tard, à l'adresse :
**https://nerminekh4.github.io/Portfolio/**

Ensuite, chaque `git push` sur `main` met le site à jour automatiquement.

> Pour obtenir l'adresse courte `nerminekh4.github.io` (sans `/Portfolio`),
> il faut renommer le dépôt en `nerminekh4.github.io` dans Settings → Repository name.
> Les chemins du projet sont tous relatifs : rien ne casse.

## Structure

```
.
├── index.html              Page unique, sections commentées
├── assets/
│   ├── css/
│   │   ├── tokens.css      Couleurs, polices, rythme, reset — à modifier en premier
│   │   └── style.css       Mise en page, composants et mouvement
│   ├── js/
│   │   └── main.js         Préchargeur, curseur, révélations, copie de l'email
│   └── img/
│       ├── nermine.jpg     Portrait (4:5, fond détouré sur le papier)
│       ├── favicon.svg     Icône d'onglet
│       └── README.md       Formats attendus pour les images
├── .nojekyll               Désactive Jekyll sur GitHub Pages
└── .gitignore
```

## Personnaliser

| Je veux changer… | Fichier | Où |
|---|---|---|
| Les couleurs | `assets/css/tokens.css` | bloc `:root` en haut |
| Les polices | `assets/css/tokens.css` + `index.html` | variable `--sans` et le `<link>` Google Fonts |
| Les textes et les projets | `index.html` | chaque section porte un commentaire |
| Le mouvement | `assets/css/style.css` + `assets/js/main.js` | sections « reveal » et « curseur » |
| La photo | `assets/img/` | voir le README du dossier |

Le site est monochrome : papier chaud et encre. Seuls les liens du pied de page
portent une couleur froide. Tout est défini dans `tokens.css`.

## Accessibilité et robustesse

Le masquage des éléments dépend d'une classe posée sur `<html>` par le script
d'en-tête. Sans JavaScript, ou si le visiteur a réglé son système sur
« réduire les animations », **rien n'est masqué** : la page s'affiche complète.
Un portfolio ne doit jamais devenir illisible à cause d'un effet.

## Prévisualiser en local

```bash
python3 -m http.server 8000
```

Puis ouvrir http://localhost:8000

## À compléter

- [ ] Activer GitHub Pages (voir plus haut)
- [ ] Remplacer le lien LinkedIn dans le pied de page
- [ ] Vérifier que les dépôts liés sont bien publics
- [ ] Ajouter une section « Ce que je cherche » au moment de la recherche d'alternance
