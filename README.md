# Portfolio

Portfolio de **Nermine Khadhraoui** : data analyst en alternance, étudiante en Bachelor Data & IA à HETIC.

Site statique, sans dépendance ni étape de build : HTML, CSS et JavaScript natif. En ligne sur
**https://nerminekhadhraoui.com/** (GitHub Pages, branche `main`, mise à jour une à deux minutes après chaque push).

## Ce qu'on y trouve

| Page | Contenu |
|---|---|
| `index.html` | Le hero (un MacBook en 3D qui s'ouvre et écrit ma phrase), ce que je fais aujourd'hui, les deux sites clients dans un Mac et un iPhone, les projets data et IA, le contact |
| `a-propos.html` | Le parcours, ce que je sais faire |
| `projets/*.html` | Une page par projet : aperçu visuel, le problème, ce que j'ai fait, le résultat, comment ça marche, ce que ça m'a appris, les outils |

Projets présentés : BestCall, Ô Pain Doré, BestDesk, Espace gestion Ô Pain Doré, AniData Lab,
ClimaCity Paris, Expense Agent, StoryGrow, et le stage chez TALYS (vérification d'identité).
Les anciennes pages Google Lens, KNN et Forge OptiPick redirigent vers la page qui les remplace.

## Structure

```
.
├── index.html               Accueil (écrit à la main)
├── a-propos.html            Généré par outils/generer_pages.py
├── projets/                 Une page par projet, générée
├── assets/
│   ├── css/site.css         Tout le style : jetons de couleur en haut, puis chaque bloc
│   ├── js/site.js           En-tête, ordinateur du hero, apparitions, écrans qui défilent
│   ├── fonts/               Bricolage Grotesque (variable) et Caveat, hébergées ici
│   └── img/                 Voir assets/img/README.md
└── outils/
    ├── generer_pages.py     Contenu des pages projet et de la page À propos
    ├── capturer_sites.py    Captures pleine page des sites clients
    └── captures_test.py     Captures de contrôle (ordinateur et téléphone)
```

## Modifier

| Je veux changer… | Où |
|---|---|
| Les couleurs, les polices | `assets/css/site.css`, bloc `:root` en haut |
| Le texte de l'accueil | `index.html`, chaque section porte un commentaire |
| Le texte d'une page projet ou de À propos | `outils/generer_pages.py`, puis `python3 -I outils/generer_pages.py .` |
| La phrase écrite sur l'ordinateur | `assets/js/site.js` (`PHRASE`) et `index.html` (`#typed`) |
| La version anglaise (`en/`) | Modifier le français, puis `python3 -I outils/generer_pages.py .` et `python3 -I outils/traduire.py construire`. Un texte nouveau ? `traduire.py extraire`, puis ajouter sa traduction dans `outils/i18n/en.json` |
| Les captures des sites | `outils/capturer_sites.py`, puis conversion en WebP dans `assets/img/sites/` |

Après une modification du CSS ou du JS, augmenter le numéro `?v=` dans les balises `<link>` et `<script>`
(et la constante `V` du générateur) pour que les navigateurs ne gardent pas l'ancienne version.

## Direction

La lumière de Tunis sur un carnet d'architecte : un blanc chaud, une encre prune, le rose des
bougainvilliers, le jaune du soleil et une touche de bleu Sidi Bou Said. Une seule famille de
caractères, et une écriture à la main pour les annotations, comme sur un plan.

## Accessibilité et robustesse

Le masquage des éléments dépend d'une classe posée sur `<html>` par le script d'en-tête. Sans
JavaScript, ou si le visiteur a réglé son système sur « réduire les animations », **rien n'est masqué** :
l'ordinateur est ouvert, la phrase est écrite, tous les blocs sont visibles. Si le script principal ne
se charge pas, un filet de sécurité retire le masquage au bout de quatre secondes.

## Prévisualiser en local

```bash
python3 -m http.server 8000
```

Puis ouvrir http://localhost:8000
