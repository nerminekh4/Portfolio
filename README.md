# Portfolio

Portfolio personnel de **Nermine Khadhraoui** — data analyst en alternance, étudiante en Bachelor Data & IA à HETIC.

Site statique, sans dépendance ni build. HTML, CSS et JavaScript natif.

## Mise en ligne

GitHub Pages construit le site depuis la branche `main`. Chaque `git push`
le met à jour une à deux minutes plus tard.

Le site est en ligne : **https://nerminekh4.github.io/Portfolio/**

### Domaine personnalisé (optionnel)

Pour utiliser un nom de domaine, il faut d'abord l'acheter, puis créer ces
enregistrements chez le registrar :

   | Type | Nom | Valeur |
   |---|---|---|
   | `A` | `@` | `185.199.108.153` |
   | `A` | `@` | `185.199.109.153` |
   | `A` | `@` | `185.199.110.153` |
   | `A` | `@` | `185.199.111.153` |
   | `CNAME` | `www` | `nerminekh4.github.io` |

Seulement ensuite : **Settings → Pages → Custom domain**, puis **Enforce HTTPS**
une fois le certificat émis. Renseigner le domaine avant que le DNS ne pointe
vers GitHub rend le site inaccessible, y compris à l'adresse `github.io`.

## Structure

```
.
├── index.html              Page d'accueil
├── projets/                Une page par projet (10)
├── assets/
│   ├── css/
│   │   ├── tokens.css      Couleurs, polices, rythme, reset — à modifier en premier
│   │   └── style.css       Mise en page, composants et mouvement
│   ├── js/
│   │   └── main.js         Ouverture, curseur, révélations au défilement
│   └── img/
│       ├── nermine.jpg         Portrait (4:5, fond détouré sur le papier)
│       ├── avatar.png          Illustration, au centre des dossiers de projets
│       ├── logo-mybestpro.png  Logo de l'entreprise (alternance)
│       ├── logo-bestcall*.png  Logo du client, version sombre et version claire
│       ├── logo-opaindore.png  Logo du client boulangerie
│       ├── projets/            Captures réelles et visuels des projets
│       ├── favicon.svg         Icône d'onglet
│       └── README.md           Formats attendus pour les images
├── .nojekyll               Désactive Jekyll sur GitHub Pages
└── .gitignore
```

Les pages de projet sont générées depuis un gabarit commun : même en-tête,
même récit en trois temps (le problème, ce que j'ai fait, ce que ça m'a appris),
même tableau de pile technique.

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

- [ ] Vérifier les années affichées sur les pages de projet
- [ ] Ajouter une section « Ce que je cherche » au moment de la recherche d'alternance
