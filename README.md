# Portfolio

Portfolio personnel de **Nermine Khadhraoui** — data analyst en alternance, étudiante en Bachelor Data & IA à HETIC.

Site statique, sans dépendance ni build. Tout est en HTML, CSS et JavaScript natif.

## Structure

```
.
├── index.html              Page unique, découpée en sections commentées
├── assets/
│   ├── css/
│   │   ├── tokens.css      Couleurs, polices, rayons, reset — à modifier en premier
│   │   └── style.css       Mise en page des panneaux et composants
│   ├── js/
│   │   └── main.js         Défilement fluide, compteurs animés, copie de l'email
│   └── img/
│       ├── nermine.jpg       Portrait du hero (4:5, fond détouré sur le crème)
│       ├── nermine-carre.jpg Portrait carré de la section Profil
│       ├── favicon.svg       Icône d'onglet
│       └── README.md       Formats attendus pour les images
├── .nojekyll               Désactive Jekyll sur GitHub Pages
└── .gitignore
```

## Personnaliser

| Je veux changer… | Fichier | Où |
|---|---|---|
| Les couleurs | `assets/css/tokens.css` | bloc `:root` en haut |
| Les polices | `assets/css/tokens.css` + `index.html` | variables `--sans` / `--script` et le `<link>` Google Fonts |
| Les textes, chiffres, projets | `index.html` | chaque section porte un commentaire |
| Les animations | `assets/css/style.css` | section `animations` en bas |
| Les compteurs animés | `assets/js/main.js` | attribut `data-count` dans le HTML |
| La photo | `assets/img/` | voir le README du dossier |

Les couleurs sont toutes définies dans `tokens.css` : changer `--accent` suffit à changer l'accent de tout le site.

## Prévisualiser en local

```bash
python3 -m http.server 8000
```

Puis ouvrir http://localhost:8000

## Mettre en ligne

Le site est publié sur GitHub Pages à l'adresse https://nerminekh4.github.io/Portfolio/

Settings → Pages → Source : `Deploy from a branch`, branche `main`, dossier `/ (root)`.
Chaque `git push` sur `main` met le site à jour en une à deux minutes.

## À compléter

- [ ] Remplacer le lien LinkedIn dans la section Contact
- [ ] Vérifier que les six dépôts liés sont bien publics sur GitHub
- [ ] Ajouter des captures des projets perso (O Pain Doré, BestCall)
