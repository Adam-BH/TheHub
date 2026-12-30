# The Hub

Portail de révision statique fait par **Adam Bhouri** pour ses cours à l'INSAT : résumés interactifs, DS et examens corrigés, rangés par matière.

**Site :** https://adam-bh.github.io/TheHub/ · **Liste complète :** [INDEX.md](INDEX.md)

**Agents IA :** lisez [AGENTS.md](AGENTS.md) avant toute modification.

## Rangement

```text
pages/<niveau>/<semestre>/
├── <matiere>.html          ← résumé principal
└── <matiere>/
    ├── cours/              ← autres résumés (ex. la suite du cours après le DS)
    ├── ds/                 ← DS corrigés, simulateurs d'exercices de DS
    ├── examen/             ← examens corrigés, examens blancs
    └── extra/              ← cartes mentales, simulateurs, le reste
```

Chaque doc porte un badge : **DS** (chapitres vus avant le DS) ou **Examen** (chapitres vus après). Les docs pas encore publiés apparaissent grisés, « À venir ».

## Ajouter une page

1. Place le fichier dans le bon dossier.
2. Ajoute une ligne dans [`assets/catalog.js`](assets/catalog.js) : type (`resume`, `ds`, `examen`, `extra`), `pour` (`ds` ou `examen`), chemin, titre avec les chapitres (« Ch. 1–3 · … »), description, mots-clés de recherche.
3. Avant `</head>`, charge la barre de navigation commune (adapte le nombre de `../`) :

```html
<script src="../../../../../assets/catalog.js"></script>
<script src="../../../../../assets/page-nav.js"></script>
```

4. S'il y avait une carte « À venir » (`avenir: true`) pour ce contenu, retire-la.
5. Lance `node tools/check.js --write` : il régénère `INDEX.md` et vérifie le rangement.

Une page poussée sans passer par le catalogue apparaît quand même sur l'accueil, avec un titre tiré du nom de fichier.

## Fichiers communs

| Fichier | Rôle |
|---|---|
| `assets/catalog.js` | la liste des matières et des documents |
| `assets/hub.js` | l'accueil : recherche, filtres, cartes |
| `assets/page-nav.js` | la barre en haut de chaque page, avec les autres docs de la matière |
| `assets/design-system.css` | le style de l'accueil (`design-system.html` pour l'aperçu) |
| `assets/prompt.md` | les règles de style pour créer un résumé |
| `AGENTS.md` | les règles de rangement et de publication pour les agents IA |
| `tools/check.js` | vérifie le rangement, les liens et `INDEX.md` |
| `404.html` | redirige les anciennes adresses vers les nouvelles |

Si tu déplaces une page, ajoute son ancienne adresse dans `404.html`.

## Aperçu local

```bash
python -m http.server 4173
```

Puis http://127.0.0.1:4173/
